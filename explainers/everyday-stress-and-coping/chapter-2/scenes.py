"""How Scientists Test a Calming Habit.

Colour map carried from chapter 1: ORANGE for alarm or anxiety, TEAL for
calming breaths, BLUE for practical steps, PURPLE for daily buffers and RED
for limits on what to conclude. Here BLUE also marks experimental assignment,
PURPLE marks mindfulness and sleep, and GOLD marks positive mood.
"""

from bp_parts import (
    BG, BLUE, GOLD, GREY, RED, TEAL, TEXT, EndCard, NarratedScene, SpokenScene,
    T, TitleCard, boxed_label, caption, place_label, question_card, scope_tag, swap,
)
from manim import (
    Arc, Arrow, Circle, Create, Dot, DrawBorderThenFill, FadeIn, FadeOut,
    GrowArrow, GrowFromCenter, Indicate, Line, ORANGE, Polygon, Rectangle,
    ReplacementTransform, RoundedRectangle, Succession, Transform, UP, DOWN,
    LEFT, RIGHT, VGroup, VMobject, linear,
)
import numpy as np


PURPLE = "#A888E0"
BOX_BLUE = "#69B8CB"
AMBER = "#EEBB68"
BOARD = "#242D3B"
BODY_FILL = "#273343"
DARK_TEAL = "#285960"
DARK_BLUE = "#2D536B"
DARK_PURPLE = "#483B64"
DARK_ORANGE = "#624636"
DARK_GOLD = "#5C4E31"
DARK_RED = "#603C45"
SLEEP_FOCUS = "#544475"
TORSO_X = -4.75
RIGHT_X = 2.35
ROUTINE_NAMES = (
    "cyclic sighing", "box breathing", "cyclic hyperventilation", "mindfulness meditation",
)
ROUTINE_COLORS = (TEAL, BOX_BLUE, AMBER, PURPLE)
ROUTINE_Y = (1.22, 0.25, -0.72, -1.69)
QUESTION = "A clear change in both?"
OPTIONS = ("Yes", "No")


def at_xy(x, y):
    return np.array([x, y, 0.0])


def label(words, x, y, size=31, color=TEXT):
    return T(words, size, color).move_to(at_xy(x, y))


def badge(words, x, y, color=TEXT, size=30, pad=0.17):
    return boxed_label(words, color, size=size, pad=pad).move_to(at_xy(x, y))


def panel(x, y, w, h, color=GREY, fill=BOARD):
    return RoundedRectangle(
        width=w, height=h, corner_radius=0.22, stroke_color=color,
        stroke_width=2.3, fill_color=fill, fill_opacity=1,
    ).move_to(at_xy(x, y))


def path(first, segments, color, width=4, fill=None):
    drawing = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0)
    drawing.start_new_path(at_xy(*first))
    for a, b, end in segments:
        drawing.add_cubic_bezier_curve_to(at_xy(*a), at_xy(*b), at_xy(*end))
    if fill is not None:
        drawing.close_path()
        drawing.set_fill(fill, opacity=1)
    return drawing


def heart_icon(color=ORANGE, fill=None):
    return path((0, -0.54), [
        ((-0.45, -0.16), (-0.75, 0.10), (-0.56, 0.41)),
        ((-0.42, 0.64), (-0.14, 0.61), (0, 0.37)),
        ((0.14, 0.61), (0.42, 0.64), (0.56, 0.41)),
        ((0.75, 0.10), (0.45, -0.16), (0, -0.54)),
    ], color, fill=fill)


def lungs_icon(color=TEAL, fill=None):
    lobe = path((-0.12, 0.52), [
        ((-0.32, 0.70), (-0.65, 0.34), (-0.76, -0.02)),
        ((-0.92, -0.43), (-0.79, -0.62), (-0.37, -0.51)),
        ((-0.03, -0.45), (-0.10, 0.13), (-0.12, 0.52)),
    ], color, fill=fill)
    other = lobe.copy().stretch(-1, 0, about_point=at_xy(0, 0))
    stem = Line(at_xy(0, 0.64), at_xy(0, 0.16), color=color, stroke_width=4)
    return VGroup(lobe, other, stem)


def brain_icon(color=GREY, fill=None):
    outline = path((-0.53, -0.09), [
        ((-0.73, 0.11), (-0.61, 0.40), (-0.38, 0.45)),
        ((-0.28, 0.63), (-0.04, 0.64), (0.11, 0.52)),
        ((0.38, 0.61), (0.62, 0.37), (0.54, 0.20)),
        ((0.69, -0.06), (0.49, -0.32), (0.25, -0.28)),
        ((0.07, -0.47), (-0.15, -0.37), (-0.20, -0.30)),
        ((-0.34, -0.37), (-0.60, -0.30), (-0.53, -0.09)),
    ], color, fill=fill)
    folds = path((-0.36, 0.07), [
        ((-0.20, 0.30), (-0.03, 0.20), (-0.05, 0.06)),
        ((-0.08, -0.04), (0.05, -0.17), (0.19, -0.08)),
        ((0.23, 0.04), (0.21, 0.26), (0.39, 0.27)),
    ], color, width=2.5)
    return VGroup(outline, folds)


def torso(alert=False, x=TORSO_X):
    """The chapter's shared head, shoulders and organs, always built at the same scale."""
    shell = path((-1.55, -2.62), [
        ((-1.51, -1.39), (-1.89, 0.49), (-1.37, 0.88)),
        ((-1.15, 1.03), (-0.70, 1.08), (-0.48, 1.34)),
        ((-0.49, 1.51), (-0.80, 1.81), (-0.77, 2.26)),
        ((-0.78, 2.70), (-0.47, 3.06), (0, 3.06)),
        ((0.47, 3.06), (0.78, 2.70), (0.77, 2.26)),
        ((0.80, 1.81), (0.49, 1.51), (0.48, 1.34)),
        ((0.70, 1.08), (1.15, 1.03), (1.37, 0.88)),
        ((1.89, 0.49), (1.51, -1.39), (1.55, -2.62)),
        ((0.82, -2.94), (-0.82, -2.94), (-1.55, -2.62)),
    ], GREY, width=3.2, fill=BODY_FILL)
    brain = brain_icon(ORANGE if alert else GREY, "#544039" if alert else "#38475D")
    brain.set_width(1.16).move_to(at_xy(0, 2.25))
    lungs = lungs_icon(ORANGE if alert else TEAL, "#59423A" if alert else "#27545F")
    lungs.set_width(2.45).move_to(at_xy(0, -0.46))
    heart = heart_icon(ORANGE if alert else TEAL, "#B66743" if alert else "#346F78")
    heart.set_width(0.78).move_to(at_xy(0.15, -1.14))
    world = VGroup(shell, brain, lungs, heart).shift(RIGHT * x)
    world.brain, world.lungs, world.heart = brain, lungs, heart
    return world


def breathing_trace(phases, color, width, height):
    """Draw an icon from specified breath phases, with no numerical time or volume scale."""
    t, level = 0.0, 0.0
    segments = []
    span = sum(duration for duration, target in phases)
    x = lambda time: width * (time / span - 0.5)
    for duration, target in phases:
        segments.append(((x(t + 0.38 * duration), height * level),
                         (x(t + 0.62 * duration), height * target),
                         (x(t + duration), height * target)))
        t += duration
        level = target
    return path((x(0), 0), segments, color, width=5).center()


SIGH = ((1.0, 0.62), (0.60, 1.0), (2.2, 0.0))
FAST_HOLD = ((0.5, 1.0), (0.5, 0.0)) * 3 + ((1.5, 0.0),)
NATURAL = ((1, 0.85), (1.2, 0), (1.1, 1), (1.3, 0))
GENTLE = ((1.8, 1.0), (2.4, 0.0))


def square_pattern(color):
    return Polygon(
        at_xy(-0.26, -0.26), at_xy(-0.26, 0.26), at_xy(0.26, 0.26),
        at_xy(0.26, -0.26), color=color, stroke_width=5,
    )


def routine_lanes():
    rows = VGroup()
    for i, (name, color, y) in enumerate(zip(ROUTINE_NAMES, ROUTINE_COLORS, ROUTINE_Y)):
        frame = panel(RIGHT_X, y, 7.37, 0.82, color)
        if i == 1:
            symbol = square_pattern(color)
        else:
            phases = (SIGH, (), FAST_HOLD, NATURAL)[i]
            symbol = breathing_trace(phases, color, 1.66, 0.40)
        symbol.move_to(at_xy(-0.17, y))
        name_text = label(name, 3.09, y, 30, color)
        row = VGroup(frame, symbol, name_text)
        row.frame, row.symbol, row.name_text = frame, symbol, name_text
        rows.add(row)
    return rows


def focus_icon():
    ring = Circle(radius=0.45, color=PURPLE, stroke_width=4)
    inner = Dot(radius=0.12, color=PURPLE)
    return VGroup(ring, inner).move_to(at_xy(0.17, -0.77))


def hook_world(calm=False):
    body = torso(alert=not calm)
    board = panel(RIGHT_X, -0.30, 7.55, 4.50)
    wave = breathing_trace(SIGH, TEAL, 2.15, 0.66).move_to(at_xy(0.19, 0.73))
    focus = focus_icon()
    baseline = Line(at_xy(-0.91, -1.98), at_xy(5.56, -1.98), color=GREY, stroke_width=6)
    end = 1.05 if calm else 5.56
    color = TEAL if calm else ORANGE
    level = RoundedRectangle(width=end + 0.91, height=0.35, corner_radius=0.14,
                             fill_color=color, fill_opacity=1, color=color, stroke_width=0)
    level.move_to(at_xy((end - 0.91) / 2, -1.98))
    indicator = Dot(at_xy(end, -1.98), radius=0.13, color=color)
    alarm = VGroup(level, indicator)
    return body, board, wave, focus, baseline, alarm


class S00LinkAndHook(SpokenScene):
    def construct(self):
        body, board, wave, focus, baseline, alarm = hook_world()
        quiet = hook_world(calm=True)
        question = label("Does breathing pattern matter?", RIGHT_X, 2.65, 37)
        pattern = label("breathing pattern", 3.23, 0.73, 32)
        focus_name = label("quiet breath focus", 3.24, -0.77, 32)
        pattern_lane = panel(RIGHT_X, 0.73, 6.59, 1.22, TEAL, DARK_TEAL)
        focus_lane = panel(RIGHT_X, -0.77, 6.59, 1.22, PURPLE, DARK_PURPLE)
        tag = scope_tag(size=28)
        self.add(body, board, baseline, alarm, question, tag)

        self.at("the exact")
        self.play(FadeIn(pattern_lane), Create(wave), run_time=0.88)
        self.at("pattern actually")
        self.play(FadeIn(pattern), run_time=0.5)
        self.at("matching calming habits")
        self.play(Transform(alarm, quiet[-1]), run_time=3.15)
        self.at("your body settle")
        self.play(Transform(body.brain, quiet[0].brain), Transform(body.heart, quiet[0].heart),
                  Transform(body.lungs, quiet[0].lungs), run_time=1.45)
        self.at("could quietly watching")
        self.play(FadeIn(focus_lane), Create(focus), run_time=1.05)
        self.at("your breath work")
        self.play(FadeIn(focus_name), run_time=0.70)
        self.at("researchers put that")
        self.play(FadeOut(question), board.animate.set_stroke(BLUE, width=3), run_time=1.25)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Everyday Stressors and Evidence-Based Coping"
    TITLE = "How Scientists Test a Calming Habit"

    def construct(self):
        body, board, wave, focus, baseline, alarm = hook_world(calm=True)
        wave.move_to(at_xy(0.71, -1.35)).set_stroke(opacity=0.30)
        focus.scale(0.60).move_to(at_xy(4.64, -1.48))
        focus[0].set_stroke(opacity=0.30)
        focus[1].set_opacity(0.30)
        for item in (board, baseline, alarm):
            item.set_opacity(0.30)
        self.add(body, board, wave, focus, baseline, alarm, scope_tag(size=28))
        title = T(self.TITLE.replace("Test a", "Test\na"), 45, font="Georgia",
                  line_spacing=0.95).move_to(at_xy(RIGHT_X, 1.05))
        lesson = label(self.LESSON.replace(" and ", " and\n"), RIGHT_X, -0.62, 28)
        rule = Line(at_xy(1.39, -0.03), at_xy(3.31, -0.03), color=GOLD, stroke_width=4)
        self.play(FadeIn(title), GrowFromCenter(rule), FadeIn(lesson), run_time=0.60)
        self.wait(1.40)


def household(x, y):
    house = Polygon(at_xy(-0.48, -0.34), at_xy(-0.48, 0.06), at_xy(0, 0.42),
                    at_xy(0.48, 0.06), at_xy(0.48, -0.34), color=BLUE,
                    stroke_width=3, fill_color=BOARD, fill_opacity=1)
    residents = VGroup(*[Dot(at_xy(dx, -0.12), radius=0.085, color=BLUE)
                         for dx in (-0.14, 0.14)])
    return VGroup(house, residents).shift(at_xy(x, y))


def draw_icon(x, y):
    outline = RoundedRectangle(width=0.89, height=0.76, corner_radius=0.16, color=BLUE,
                               stroke_width=3, fill_color=BOARD, fill_opacity=1)
    lots = VGroup(*[Rectangle(width=0.16, height=0.32, color=BLUE, stroke_width=2)
                     .rotate(angle).move_to(at_xy(dx, 0.01))
                     for dx, angle in ((-0.19, -0.24), (0, 0.14), (0.19, -0.14))])
    return VGroup(outline, lots).move_to(at_xy(x, y))


class S02TrialSetup(SpokenScene):
    def construct(self):
        body = torso()
        lanes = routine_lanes()
        home = household(-2.51, 0.07)
        draw = draw_icon(-2.50, 0.07)
        assignment = label("random\ndraw", -2.51, 1.20, 28, BLUE)
        branch = VGroup(*[Line(at_xy(-2.03, 0.07), at_xy(-1.45, y),
                                color=BLUE, stroke_width=3) for y in ROUTINE_Y])
        board = panel(RIGHT_X, -0.49, 7.78, 5.23)
        summary = badge("108 adults · 28 days", RIGHT_X, 2.63, BLUE, 34)
        daily = badge("5 min daily", RIGHT_X, -2.57, TEXT, 31)
        self.add(body, scope_tag(size=28).shift(DOWN * 0.12))

        self.at("researchers tested")
        self.play(FadeIn(board), DrawBorderThenFill(home[0]), run_time=1.35)
        self.at("healthy adults")
        self.play(FadeIn(home[1]), run_time=0.90)
        self.at("for 28 days")
        self.play(FadeIn(summary), run_time=1.35)
        self.at("random draw made")
        self.play(ReplacementTransform(home, draw), FadeIn(assignment), run_time=0.88)
        self.at("four groups")
        self.play(Create(branch), *[FadeIn(lane.frame) for lane in lanes], run_time=0.74)
        self.at("keeping housemates together")
        together = household(-2.51, -0.98)
        self.play(FadeIn(together, shift=UP * 0.65), run_time=1.45)
        self.at("each group practiced")
        self.play(FadeIn(daily), run_time=1.80)
        self.at("three used breathing")
        self.play(FadeOut(assignment), FadeOut(draw), FadeOut(together), FadeOut(branch), run_time=0.72)
        self.at("double inhale")
        self.play(Create(lanes[0].symbol), run_time=0.82)
        self.play(FadeIn(lanes[0].name_text), run_time=0.45)
        self.at("equal count box")
        self.play(Create(lanes[1].symbol), run_time=0.70)
        self.play(FadeIn(lanes[1].name_text), run_time=0.40)
        self.at("faster breaths with")
        self.play(Create(lanes[2].symbol), run_time=0.90)
        self.play(FadeIn(lanes[2].name_text), run_time=0.52)
        self.at("the fourth was")
        self.play(Create(lanes[3].symbol), run_time=0.65)
        self.at("mindfulness meditation")
        self.play(FadeIn(lanes[3].name_text), run_time=1.0)
        self.at("naturally with focus")
        self.play(Indicate(lanes[3].symbol, color=PURPLE, scale_factor=1.06), run_time=1.15)
        self.finish()


SCALE_X = -1.73
SCALE_BOTTOM, SCALE_TOP = -2.40, 2.36
BEFORE_Y, AFTER_Y = 0.85, 0.15


def scale_card(color, name, high, low):
    board = panel(0, -0.03, 10.36, 5.62)
    track = RoundedRectangle(width=0.60, height=SCALE_TOP - SCALE_BOTTOM,
                             corner_radius=0.26, stroke_color=color, stroke_width=4,
                             fill_color=color, fill_opacity=0.54)
    track.move_to(at_xy(SCALE_X, (SCALE_TOP + SCALE_BOTTOM) / 2))
    high_label = label(high, -3.30, 2.22, 30, color)
    low_label = label(low, -3.30, -2.20, 30, color)
    header = label(name, -0.92, 3.12, 34, color)
    return board, track, high_label, low_label, header


def marker(y, which):
    line = Line(at_xy(-2.05, y), at_xy(-2.49, y), color=TEXT, stroke_width=3)
    mark = Dot(at_xy(SCALE_X, y), radius=0.088, color=TEXT)
    text_label = place_label(T(which, 30), line, dirs=(LEFT,), buff=0.19)
    return VGroup(mark, line), text_label


def scale_fill(y):
    bottom = SCALE_BOTTOM + 0.12
    bar = RoundedRectangle(width=0.36, height=y - bottom, corner_radius=0.13,
                           fill_color=ORANGE, fill_opacity=1, stroke_width=0)
    return bar.move_to(at_xy(SCALE_X, (y + bottom) / 2))


class S03ScalesAndMath(SpokenScene):
    def construct(self):
        board, track, high, low, heading = scale_card(ORANGE, "state-anxiety scale", "80 uneasy", "20 calmer")
        before, before_name = marker(BEFORE_Y, "before")
        after, after_name = marker(AFTER_Y, "after")
        prompts = VGroup(badge("before", 0.85, 0.85, TEXT, 34, pad=0.31),
                         badge("after", 3.31, 0.85, TEXT, 34, pad=0.31))
        for prompt in prompts:
            prompt.box.set_fill(DARK_ORANGE, opacity=1)
        first = badge("change = after − before", 1.72, 1.65, TEXT, 34)
        first.box.set_fill(DARK_BLUE, opacity=1)
        role = label("box breathing", 2.35, -0.34, 32, BOX_BLUE)
        gap = VGroup(Line(at_xy(-1.30, BEFORE_Y), at_xy(-1.06, BEFORE_Y), color=ORANGE, stroke_width=4),
                     Line(at_xy(-1.06, BEFORE_Y), at_xy(-1.06, AFTER_Y), color=ORANGE, stroke_width=4),
                     Line(at_xy(-1.30, AFTER_Y), at_xy(-1.06, AFTER_Y), color=ORANGE, stroke_width=4))
        points = T("3.8 points lower", 31, ORANGE).next_to(gap, RIGHT, buff=0.24)
        result = boxed_label("−3.8", TEXT, size=44, box=(3.6, 1.05)).move_to(at_xy(2.35, -1.29))
        result.box.set_fill(DARK_ORANGE, opacity=1)
        arrow = Arrow(at_xy(-1.04, -0.16), at_xy(-1.04, -1.91), buff=0, color=TEAL,
                      stroke_width=8, max_tip_length_to_length_ratio=0.20)
        calmer = label("minus means calmer", 2.35, -2.20, 32, TEAL)
        track.set_fill(BOARD, opacity=1)
        self.add(board, track, scope_tag("schematic example", size=28))

        self.at("before and after")
        self.play(FadeIn(prompts[0]), run_time=0.78)
        self.at("after each session")
        self.play(FadeIn(prompts[1]), run_time=0.68)
        self.at("people rated momentary")
        self.play(FadeIn(high), FadeIn(low), run_time=1.0)
        self.at("state anxiety scale")
        self.play(FadeIn(heading), track.animate.set_fill("#A47556"), run_time=1.44)
        self.at("lower numbers mean")
        self.play(GrowArrow(arrow), track.animate.set_fill(DARK_ORANGE, opacity=1), run_time=1.60)
        self.at("daily change equals")
        self.play(swap(prompts, first, run_time=1.55))
        self.at("in box breathing")
        box = square_pattern(BOX_BLUE).scale(1.6).move_to(at_xy(2.35, 0.37))
        fill = scale_fill(BEFORE_Y)
        self.play(Create(box), FadeIn(role), Create(before), FadeIn(before_name), FadeIn(fill),
                  run_time=1.22)
        self.at("after scores averaged")
        self.play(Create(after), FadeIn(after_name), Transform(fill, scale_fill(AFTER_Y)), run_time=0.92)
        self.at("points lower")
        self.play(FadeOut(box), Create(gap), run_time=0.46)
        self.play(FadeIn(points), run_time=0.86)
        self.at("so after minus")
        self.play(first.box.animate.set_fill("#3C667A"), run_time=1.22)
        self.at("averaged minus 3")
        self.play(FadeIn(result), run_time=1.10)
        self.at("the minus sign")
        self.play(FadeIn(calmer), result.box.animate.set_fill("#39767D").set_stroke(TEAL, width=4),
                  arrow.animate.set_stroke(width=11), run_time=1.48)
        self.finish()


def result_panel():
    board = panel(0, -0.03, 10.36, 5.62)
    heading = badge("all four routines", 0, 2.27, TEXT, 33)
    split = Line(at_xy(0, 1.50), at_xy(0, -2.35), color=GREY, stroke_width=2.5)
    state = label("state anxiety", -2.56, 0.97, 34, ORANGE)
    mood = label("positive mood", 2.56, 0.97, 34, GOLD)
    down = Arrow(at_xy(-2.56, 0.38), at_xy(-2.56, -2.00), buff=0, color=ORANGE,
                 stroke_width=29, max_tip_length_to_length_ratio=0.20,
                 max_stroke_width_to_length_ratio=8)
    up = Arrow(at_xy(2.56, -2.00), at_xy(2.56, 0.38), buff=0, color=GOLD,
               stroke_width=29, max_tip_length_to_length_ratio=0.20,
               max_stroke_width_to_length_ratio=8)
    return board, heading, split, state, mood, down, up


class S04MoodAndResults(SpokenScene):
    def construct(self):
        board, track, high, low, heading = scale_card(GOLD, "positive-affect scale", "50 brighter", "10 mood")
        _, all_four, split, state, mood, down, up = result_panel()
        tag = scope_tag(size=28)
        scale_span = label("10 to 50 mood", 2.03, 1.16, 36, GOLD)
        hi_means = label("higher means brighter", 2.03, 0.02, 32, GOLD)
        rising = Arrow(at_xy(SCALE_X, -1.82), at_xy(SCALE_X, 1.80), buff=0, color=GOLD,
                       stroke_width=8, max_tip_length_to_length_ratio=0.10)
        self.add(board, track.set_fill(GOLD, opacity=0.12), tag)

        self.at("they also rated")
        self.play(track.animate.set_fill(GOLD, opacity=0.54), run_time=0.93)
        self.at("upbeat mood")
        self.play(FadeIn(high), FadeIn(low), FadeIn(scale_span), run_time=1.16)
        self.at("positive affect scale")
        self.play(FadeIn(heading), run_time=1.04)
        self.at("higher means brighter")
        self.play(GrowArrow(rising), FadeIn(hi_means), track.animate.set_fill(DARK_GOLD, 1),
                  run_time=1.64)
        self.at("right after five")
        self.play(FadeOut(VGroup(track, high, low, scale_span, heading, rising, hi_means)),
                  run_time=0.65)
        self.play(Create(split), run_time=0.79)
        self.at("all four groups")
        self.play(FadeIn(all_four), FadeIn(state), FadeIn(mood), run_time=0.92)
        self.at("lower state anxiety")
        self.play(GrowArrow(down), run_time=1.10)
        self.at("brighter mood")
        self.play(GrowArrow(up), run_time=1.52)
        self.at("controlled trials compare")
        self.play(all_four.box.animate.set_stroke(BLUE, width=4.5),
                  board.animate.set_fill(DARK_BLUE), run_time=1.52)
        self.at("clear scores")
        self.play(down.animate.set_stroke(width=34), up.animate.set_stroke(width=34), run_time=0.95)
        self.at("yet every study")
        self.play(board.animate.set_stroke(RED, width=3).set_fill(DARK_RED), run_time=1.43)
        self.finish()


def comparison_groups():
    left = panel(-2.51, 1.53, 4.65, 1.90, TEAL)
    right = panel(2.51, 1.53, 4.65, 1.90, PURPLE)
    bracket = VGroup(Line(at_xy(-4.12, 1.78), at_xy(-4.12, 1.96), color=TEAL, stroke_width=4),
                     Line(at_xy(-4.12, 1.96), at_xy(-0.90, 1.96), color=TEAL, stroke_width=4),
                     Line(at_xy(-0.90, 1.96), at_xy(-0.90, 1.78), color=TEAL, stroke_width=4))
    sigh = breathing_trace(SIGH, TEAL, 0.83, 0.25).move_to(at_xy(-3.65, 1.57))
    box = square_pattern(BOX_BLUE).scale(0.55).move_to(at_xy(-2.50, 1.57))
    fast = breathing_trace(FAST_HOLD, AMBER, 0.83, 0.25).move_to(at_xy(-1.35, 1.57))
    natural = breathing_trace(NATURAL, PURPLE, 1.70, 0.32).move_to(at_xy(2.51, 1.63))
    lh = label("three breathing routines", -2.51, 1.10, 28)
    rh = label("mindfulness", 2.51, 1.01, 31)
    return left, right, VGroup(sigh, box, fast), bracket, natural, lh, rh


class S05GroupDifferences(SpokenScene):
    def construct(self):
        board, all_four, split, state, mood, down, up = result_panel()
        board.set_stroke(RED, width=3).set_fill(DARK_RED)
        all_four.box.set_stroke(BLUE, width=4.5)
        down.set_stroke(width=34)
        up.set_stroke(width=34)
        left, right, patterns, bracket, natural, lh, rh = comparison_groups()
        anxiety = badge("no clear anxiety difference", 0, -0.31, ORANGE, 34)
        mood_result = badge("larger lift across 28 days", -2.50, -2.14, GOLD, 29)
        mood_from = label("positive mood", 0, -1.34, 30, GOLD)
        anxiety.box.set_fill(DARK_ORANGE, opacity=1)
        anxiety.label.set_color(TEXT)
        mood_result.box.set_fill(DARK_GOLD, opacity=1)
        mood_result.label.set_color(TEXT)
        self.add(board, all_four, split, state, mood, down, up, scope_tag(size=28))

        self.at("comparing the groups")
        self.play(FadeOut(VGroup(all_four, split, state, mood, down, up)),
                  board.animate.set_fill(BOARD).set_stroke(GREY, width=2.3), run_time=0.56)
        self.play(DrawBorderThenFill(left), DrawBorderThenFill(right), run_time=1.36)
        self.at("on state anxiety")
        divider = Line(at_xy(-4.65, 0.25), at_xy(4.65, 0.25), color=ORANGE, stroke_width=3)
        self.play(Create(divider), Create(patterns), Create(natural), run_time=1.16)
        self.at("three breathing routines")
        self.play(Create(bracket), FadeIn(lh), left.animate.set_fill(DARK_TEAL),
                  run_time=1.46)
        self.at("not clearly differ")
        self.play(FadeIn(anxiety), run_time=0.72)
        self.at("from mindfulness")
        self.play(FadeIn(rh), right.animate.set_fill(DARK_PURPLE), run_time=1.20)
        self.at("over 28 days")
        mood_line = Line(at_xy(-4.65, -0.88), at_xy(4.65, -0.88), color=GOLD, stroke_width=3)
        self.play(Create(mood_line), run_time=1.52)
        self.at("those breathing routines")
        self.play(bracket.animate.set_stroke(width=8), left.animate.set_fill("#28666E"),
                  run_time=1.36)
        self.at("positive mood more")
        self.play(FadeIn(mood_from), FadeIn(mood_result), run_time=1.69)
        self.at("daily survey scores")
        self.play(FadeOut(VGroup(mood_from, mood_line, divider, anxiety, mood_result)),
                  left.animate.set_fill(BOARD), right.animate.set_fill(BOARD),
                  run_time=1.40)
        self.finish()


def watch_icon():
    band = RoundedRectangle(width=0.64, height=2.10, corner_radius=0.24,
                            fill_color=DARK_BLUE, fill_opacity=1, color=BLUE, stroke_width=3)
    case = RoundedRectangle(width=1.04, height=0.94, corner_radius=0.22,
                            fill_color="#447489", fill_opacity=1, color=BLUE, stroke_width=4)
    face = Circle(radius=0.21, color=BLUE, stroke_width=3)
    return VGroup(band, case, face).move_to(at_xy(-2.42, 0.42))


SENSOR_FOOTER_Y = -2.78


def sensor_world():
    body = torso()
    board = panel(2.42, 0.14, 7.27, 4.80)
    watch = watch_icon()
    summary = badge("28 days · 100 adults", 2.42, 3.08, BLUE, 33)
    moon = Arc(radius=0.37, start_angle=0.59, angle=4.67, stroke_width=4, color=PURPLE)
    moon.add(path((0.30, 0.21), [((-0.08, 0.27), (-0.13, -0.11), (0.19, -0.32))],
                  PURPLE, width=4))
    rows = VGroup()
    for words, y, color, icon in (
        ("resting breathing", 1.51, TEAL, lungs_icon()),
        ("resting heart rate", 0.37, ORANGE, heart_icon()),
        ("sleep", -0.77, PURPLE, moon),
    ):
        frame = panel(2.42, y, 6.52, 0.91, color)
        icon.set_height(0.52).move_to(at_xy(0.23, y))
        name_text = label(words, 2.34, y, 31)
        scale = Line(at_xy(4.51, y - 0.27), at_xy(4.51, y + 0.27), color=color, stroke_width=4)
        ticks = VGroup(*[Line(at_xy(4.51, y + dy), at_xy(4.76, y + dy),
                              color=color, stroke_width=2.4) for dy in (-0.25, 0, 0.25)])
        meter = VGroup(scale, ticks)
        row = VGroup(frame, icon, name_text, meter)
        row.frame, row.icon, row.name_text, row.meter = frame, icon, name_text, meter
        rows.add(row)
    lines = VGroup(*[Line(at_xy(-1.88, 0.42), at_xy(-0.98, y), color=BLUE, stroke_width=3)
                     for y in (1.51, 0.37, -0.77)])
    tag = scope_tag(size=28).shift(DOWN * 0.18)
    return body, board, watch, summary, rows, lines, tag


QUESTION_STYLE = dict(y=SENSOR_FOOTER_Y, left=-1.60, max_w=6.2, size=35, chip_size=29)


def predict_card():
    q = question_card(QUESTION, OPTIONS, **QUESTION_STYLE)
    q.chips.move_to(at_xy(5.02, SENSOR_FOOTER_Y))
    return q


def prediction_highlights(rows):
    rows[1].frame.set_fill(DARK_ORANGE)
    rows[2].frame.set_fill(SLEEP_FOCUS)


def outcome_bracket(color=GREY):
    return VGroup(Line(at_xy(5.76, 0.79), at_xy(5.89, 0.79), color=color, stroke_width=4),
                  Line(at_xy(5.89, 0.79), at_xy(5.89, -1.18), color=color, stroke_width=4),
                  Line(at_xy(5.89, -1.18), at_xy(5.76, -1.18), color=color, stroke_width=4))


class S06Predict(SpokenScene):
    def construct(self):
        body, board, watch, summary, rows, lines, tag = sensor_world()
        q = predict_card()
        self.add(body, board, tag)

        self.at("100 of the adults")
        self.play(FadeIn(summary), run_time=1.48)
        self.at("wore wrist straps")
        self.play(DrawBorderThenFill(watch), run_time=1.62)
        self.at("estimated sleep")
        self.play(Create(lines[2]), FadeIn(rows[2].frame), Create(rows[2].icon), run_time=1.0)
        self.play(FadeIn(rows[2].name_text), Create(rows[2].meter), run_time=0.55)
        self.at("people breathed")
        rows[0].frame.set_fill(DARK_TEAL)
        self.play(Create(lines[0]), FadeIn(rows[0].frame), Create(rows[0].icon), run_time=0.75)
        self.play(FadeIn(rows[0].name_text), Create(rows[0].meter), run_time=0.40)
        self.at("their hearts beat")
        rows[1].frame.set_fill(DARK_ORANGE)
        self.play(Create(lines[1]), FadeIn(rows[1].frame), Create(rows[1].icon), run_time=0.90)
        self.play(FadeIn(rows[1].name_text), Create(rows[1].meter), run_time=0.60)
        self.at("after 28 days")
        self.play(Create(outcome_bracket()), run_time=1.28)
        self.at("did the study find")
        self.play(FadeIn(q.question), run_time=0.80)
        self.at("resting heart rate")
        self.play(FadeIn(q.chips), rows[0].frame.animate.set_fill(BOARD), run_time=1.04)
        self.at("and sleep", lead=0.05)
        self.play(rows[2].frame.animate.set_fill(SLEEP_FOCUS), run_time=1.53,
                  rate_func=lambda alpha: alpha ** 3)
        self.finish()


class S07PredictPause(NarratedScene):
    def construct(self):
        body, board, watch, summary, rows, lines, tag = sensor_world()
        prediction_highlights(rows)
        self.add(body, board, watch, summary, rows, lines, tag, outcome_bracket(), predict_card())
        self.wait(self.narration_s)


class S08Reveal(SpokenScene):
    def construct(self):
        body, board, watch, summary, rows, lines, tag = sensor_world()
        prediction_highlights(rows)
        q = predict_card()
        bracket = outcome_bracket()
        outcome = badge("no clear change found", 2.4, -1.68, TEAL, 30, pad=0.15)
        outcome.box.set_fill(DARK_TEAL, opacity=1)
        outcome.label.set_color(TEXT)
        breath_pointer = Polygon(at_xy(4.16, 1.66), at_xy(4.38, 1.76), at_xy(4.16, 1.86),
                                 color=TEAL, fill_color=TEAL, fill_opacity=1, stroke_width=2)
        pattern_card = panel(2.41, SENSOR_FOOTER_Y, 7.24, 0.80, TEAL, DARK_TEAL)
        breath = breathing_trace(SIGH, TEAL, 2.34, 0.46).move_to(at_xy(0.29, SENSOR_FOOTER_Y))
        sighing = label("cyclic sighing", 3.49, SENSOR_FOOTER_Y, 32)
        self.add(body, board, watch, summary, rows, lines, tag, bracket, q)

        self.at("the study found")
        self.play(rows[1].frame.animate.set_fill(BOARD), rows[2].frame.animate.set_fill(BOARD),
                  run_time=0.27, rate_func=linear)
        self.at("no clear change")
        self.play(q.chips[1][0].animate.set_fill(TEAL, 0.31).set_stroke(TEAL, width=4),
                  q.chips[1][1].animate.set_color(TEAL), run_time=0.80)
        self.at("in either")
        self.play(FadeIn(outcome), bracket.animate.set_stroke(TEAL, width=5), run_time=0.95)
        self.at("resting breathing rate")
        self.play(FadeOut(q), FadeIn(breath_pointer), run_time=0.64)
        self.at("dropped the most")
        self.play(breath_pointer.animate.shift(DOWN * 0.50), rows[0].frame.animate.set_fill(DARK_TEAL),
                  run_time=1.23)
        self.at("cyclic sighing")
        self.play(FadeIn(pattern_card), run_time=0.38)
        self.play(FadeIn(sighing), run_time=0.50)
        self.at("double inhale")
        relaxed = body.lungs.copy()
        first_inhale = relaxed.copy().stretch(1.035, 0)
        second_inhale = relaxed.copy().stretch(1.06, 0)
        for lobe in first_inhale[:2]:
            lobe.set_fill("#388D92")
        for lobe in second_inhale[:2]:
            lobe.set_fill("#4AA5A9")
        self.play(
            Create(breath, run_time=2.30, rate_func=linear),
            Succession(Transform(body.lungs, first_inhale, run_time=0.57),
                       Transform(body.lungs, second_inhale, run_time=0.34),
                       Transform(body.lungs, relaxed, run_time=1.39)),
        )
        self.at("smaller changes could")
        subtle = badge("smaller changes may go undetected", 2.53, SENSOR_FOOTER_Y, RED, 29, pad=0.19)
        subtle.box.set_fill(DARK_RED, opacity=1)
        subtle.label.set_color(TEXT)
        self.play(FadeOut(breath), FadeOut(sighing), run_time=0.20)
        self.play(FadeOut(pattern_card), run_time=0.24)
        self.play(FadeIn(subtle), run_time=1.36)
        self.at("a real gain")
        self.play(rows[0].frame.animate.set_stroke(TEAL, width=5).set_fill("#286970"), run_time=1.06)
        self.at("every body measure")
        self.play(rows[1].frame.animate.set_stroke(ORANGE, width=4.5).set_fill(DARK_ORANGE),
                  rows[2].frame.animate.set_stroke(PURPLE, width=4.5).set_fill(DARK_PURPLE),
                  run_time=1.51)
        self.finish()


class S09StudyLimits(SpokenScene):
    def construct(self):
        body = torso()
        lanes = routine_lanes()
        all_practiced = badge("all followed a routine", RIGHT_X, 2.18, BLUE, 33)
        adult = badge("early test: adults only", 0.19, -2.66, RED, 29)
        repeat = badge("awaits direct repeat", 4.38, -2.66, RED, 29)
        adult.box.set_fill(DARK_RED, opacity=1)
        repeat.box.set_fill(DARK_RED, opacity=1)
        adult.label.set_color(TEXT)
        repeat.label.set_color(TEXT)
        self.add(body, scope_tag(size=28))

        self.at("this trial also")
        self.play(*[FadeIn(row, shift=RIGHT * 0.16) for row in lanes],
                  run_time=1.85)
        self.at("everyone in the study")
        self.play(FadeIn(all_practiced), run_time=1.83)
        self.at("an early test")
        self.play(DrawBorderThenFill(adult.box), run_time=1.15)
        self.at("healthy adults")
        self.play(FadeIn(adult.label), run_time=0.66)
        self.at("cannot predict middle")
        self.play(adult.box.animate.set_stroke(width=4.4).set_fill("#A6535B"), run_time=1.62)
        self.at("its month -long mood")
        self.play(DrawBorderThenFill(repeat.box), run_time=1.63)
        self.at("awaits a direct repeat")
        self.play(FadeIn(repeat.label), run_time=1.24)
        self.finish()


def sitting_icon():
    head = Circle(radius=0.13, color=BLUE, stroke_width=3).move_to(at_xy(-0.10, 0.44))
    body = VMobject(stroke_color=BLUE, stroke_width=4).set_points_as_corners([
        at_xy(-0.10, 0.24), at_xy(-0.11, -0.12), at_xy(0.23, -0.12), at_xy(0.36, -0.42),
    ])
    arm = Line(at_xy(-0.10, 0.08), at_xy(0.14, -0.01), color=BLUE, stroke_width=4)
    seat = VMobject(stroke_color=BLUE, stroke_width=3).set_points_as_corners([
        at_xy(-0.39, 0.19), at_xy(-0.39, -0.19), at_xy(0.14, -0.19),
    ])
    leg = Line(at_xy(-0.26, -0.20), at_xy(-0.26, -0.43), color=BLUE, stroke_width=3)
    return VGroup(head, body, arm, seat, leg)


def new_test():
    frame_a = panel(RIGHT_X, 0.81, 7.48, 1.36, BLUE)
    frame_b = panel(RIGHT_X, -0.83, 7.48, 1.36, TEAL)
    still_icon = sitting_icon().move_to(at_xy(-0.04, 0.81))
    slow_icon = breathing_trace(GENTLE, TEAL, 1.70, 0.55).move_to(at_xy(-0.04, -0.83))
    quiet = label("quiet comparison group", 3.20, 0.81, 33)
    breathing = label("gentle slow breathing", 3.20, -0.83, 33)
    timer = badge("5-min timer", 0.60, 2.12, TEXT, 30)
    same = badge("same conditions", 3.95, 2.12, BLUE, 30)
    shared = Line(at_xy(-0.92, 1.70), at_xy(5.62, 1.70), color=BLUE, stroke_width=3)
    return frame_a, frame_b, still_icon, slow_icon, quiet, breathing, timer, same, shared


class S10FairTestHandoff(SpokenScene):
    def construct(self):
        body = torso()
        lanes = routine_lanes()
        old = VGroup(badge("all followed a routine", RIGHT_X, 2.18, BLUE, 33),
                     badge("early test: adults only", 0.19, -2.66, RED, 29),
                     badge("awaits direct repeat", 4.38, -2.66, RED, 29))
        old[1].box.set_stroke(width=4.4)
        old[1].box.set_fill("#A6535B", opacity=1)
        old[2].box.set_fill(DARK_RED, opacity=1)
        old[1].label.set_color(TEXT)
        old[2].label.set_color(TEXT)
        a, b, seated, slow, control, practice, timer, same, shared = new_test()
        self.add(body, lanes, old, scope_tag(size=28))

        self.at("to test a calming habit")
        self.play(FadeOut(old), *[FadeOut(VGroup(row.symbol, row.name_text)) for row in lanes],
                  run_time=0.63)
        self.play(ReplacementTransform(VGroup(lanes[0].frame, lanes[1].frame), a),
                  ReplacementTransform(VGroup(lanes[2].frame, lanes[3].frame), b), run_time=1.42)
        self.at("hold conditions steady")
        self.play(Create(shared), FadeIn(timer), FadeIn(same), run_time=1.31)
        self.at("include a quiet")
        self.play(Create(seated), a.animate.set_fill(DARK_BLUE), run_time=1.06)
        self.play(FadeIn(control), run_time=0.62)
        self.at("try slow breathing")
        self.play(Create(slow), FadeIn(practice), b.animate.set_fill(DARK_TEAL), run_time=1.22)
        self.at("keep it gentle")
        expanded = body.lungs.copy().stretch(1.06, 0)
        for lobe in expanded[:2]:
            lobe.set_fill("#388D92")
        relaxed = body.lungs.copy()
        self.play(Transform(body.lungs, expanded), run_time=0.92)
        self.play(Transform(body.lungs, relaxed), run_time=1.57)
        self.at("compares habits fairly")
        self.play(a.animate.set_stroke(width=5).set_fill(BOARD),
                  b.animate.set_stroke(width=5).set_fill(BOARD),
                  same.box.animate.set_stroke(width=4), run_time=1.67)
        self.at("clear scores")
        score = caption("use clear scores", size=32, color=BLUE, y=-2.46)
        score.move_to(at_xy(RIGHT_X, -2.37))
        self.play(FadeIn(score), a.animate.set_fill(DARK_BLUE), b.animate.set_fill(DARK_TEAL),
                  run_time=1.00)
        self.at("each study's limits")
        limits = label("every study has limits", RIGHT_X, -2.37, 32, RED)
        self.play(swap(score, limits, run_time=1.32))
        self.finish()


class S11End(EndCard):
    LINE = "Controlled trials compare calming habits fairly, yet every study has limits."
