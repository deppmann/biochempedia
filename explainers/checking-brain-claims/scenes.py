"""Checking Brain Claims, chapter one, on a single comparison bench.

Colour map: GREY for the bench and neutral fixtures, RED for unchecked claims,
GOLD for expectations and confounds, BLUE for the tested item, TEAL for the
placebo, and GREEN for blinding and evidence that the comparison supports.
"""

import os

import numpy as np

from bp_parts import *


LANES = (-3.25, 3.25)
CUP_Y = -0.01
BENCH_Y = -1.94
QUESTION = 'Did sugar change behavior?'
OPTIONS = ('Changed', 'About the same')


def point(x, y):
    return np.array([x, y, 0.0])


def plate(w, h, at, color, *, fill=0.18, stroke=2.5, radius=0.16):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, stroke_color=color,
        stroke_width=stroke, fill_color=color, fill_opacity=fill,
    ).move_to(at)


def silhouette(points, color, fill=0.3, stroke=3):
    return Polygon(*(point(*p) for p in points), color=color, fill_opacity=fill, stroke_width=stroke)


def bench():
    """The work surface stays fixed while the props on it change."""
    top = silhouette([(-6.0, BENCH_Y), (6.0, BENCH_Y), (6.45, -2.22), (-6.45, -2.22)],
                     GREY, fill=0.51, stroke=0)
    face = silhouette([(-6.45, -2.22), (6.45, -2.22), (6.45, -3.19), (-6.45, -3.19)],
                      GREY, fill=0.31, stroke=0)
    edge = Line(point(-6.44, -2.22), point(6.44, -2.22), stroke_width=2.5, color=GREY)
    return VGroup(top, face, edge, scope_tag(size=28).shift(DOWN * 0.11))


def heading(text, color=TEXT, x=0, y=3.17, size=42):
    return T(text, size, color, weight=MEDIUM).move_to(point(x, y))


def bottle():
    """The same blue focus drink that appears in the ad and the anecdote."""
    halo = Ellipse(width=4.18, height=4.48, stroke_width=0, fill_color=BLUE, fill_opacity=0.11)
    halo.move_to(point(0, 0.34))
    body = VMobject(stroke_color=BLUE, stroke_width=5, fill_color=BLUE, fill_opacity=0.34)
    body.set_points_as_corners([point(-0.53, 1.86), point(0.53, 1.86), point(0.53, 1.43)])
    body.add_cubic_bezier_curve_to(point(0.54, 1.08), point(1.04, 1.15), point(1.06, 0.62))
    body.add_line_to(point(1.06, -1.48))
    body.add_cubic_bezier_curve_to(point(1.06, -1.72), point(0.91, -1.85), point(0.69, -1.85))
    body.add_line_to(point(-0.69, -1.85))
    body.add_cubic_bezier_curve_to(point(-0.91, -1.85), point(-1.06, -1.72), point(-1.06, -1.48))
    body.add_line_to(point(-1.06, 0.62))
    body.add_cubic_bezier_curve_to(point(-1.04, 1.15), point(-0.54, 1.08), point(-0.53, 1.43))
    body.close_path()
    cap = plate(1.33, 0.42, point(0, 1.97), BLUE, fill=0.78, radius=0.10)
    wrap = plate(1.55, 1.12, point(0, -0.33), BLUE, fill=0.30, stroke=0)
    drop = VMobject(fill_opacity=0.88, fill_color=BLUE, stroke_width=0)
    drop.start_new_path(point(0, -0.02))
    drop.add_cubic_bezier_curve_to(point(0.15, -0.24), point(0.29, -0.36), point(0.25, -0.49))
    drop.add_cubic_bezier_curve_to(point(0.22, -0.78), point(-0.22, -0.78), point(-0.25, -0.49))
    drop.add_cubic_bezier_curve_to(point(-0.29, -0.36), point(-0.15, -0.24), point(0, -0.02))
    return halo, VGroup(body, cap, wrap, drop)


def star_row():
    stars = [Star(n=5, outer_radius=0.18, inner_radius=0.08,
                  color=RED, stroke_width=0, fill_opacity=0.95) for _ in range(5)]
    return VGroup(*stars).arrange(RIGHT, buff=0.073)


def review(at):
    return VGroup(plate(2.55, 0.72, at, RED, fill=0.15, radius=0.15), star_row().move_to(at))


def reviews():
    return VGroup(*(review(point(x, y)) for x, y in ((-4.31, -0.81), (-3.55, 0.19), (-4.31, 1.20))))


def expectation_cloud(x, y, scale=1):
    cloud = VMobject(stroke_color=GOLD, stroke_width=3.5, fill_color=GOLD, fill_opacity=0.20)
    cloud.start_new_path(point(-0.93, -0.27))
    segments = [((-1.55, -0.27), (-1.55, 0.46), (-0.80, 0.47)),
                ((-0.63, 1.03), (0.45, 1.04), (0.60, 0.47)),
                ((1.47, 0.51), (1.59, -0.27), (0.99, -0.27)),
                ((0.48, -0.34), (-0.49, -0.34), (-0.93, -0.27))]
    for segment in segments:
        cloud.add_cubic_bezier_curve_to(*(point(*p) for p in segment))
    cloud.close_path()
    return cloud.scale(scale).move_to(point(x, y))


def mixed_causes():
    return VGroup(*(Ellipse(width=w, height=h, color=GOLD, stroke_width=0,
                            fill_opacity=alpha).move_to(point(x, y))
                    for w, h, alpha, x, y in ((4.94, 3.92, 0.16, 0, 0.26),
                                               (3.65, 3.45, 0.12, -0.65, -0.09),
                                               (3.40, 3.04, 0.13, 0.53, 0.31))))


def cupcake():
    case = silhouette([(-1.45, -0.35), (1.45, -0.35), (0.99, -1.84), (-0.99, -1.84)], BLUE, 0.38, 4)
    ridges = VGroup(*(Line(point(x, -0.62), point(x * 0.75, -1.65), color=BLUE, stroke_width=2.5)
                      for x in (-0.9, -0.44, 0, 0.44, 0.9)))
    frosting = VMobject(stroke_color=BLUE, stroke_width=4, fill_color=BLUE, fill_opacity=0.54)
    frosting.start_new_path(point(-1.32, -0.43))
    segments = [((-1.91, -0.40), (-1.91, 0.43), (-1.27, 0.48)),
                ((-1.47, 0.88), (-0.94, 1.29), (-0.57, 1.17)),
                ((-0.64, 1.61), (-0.21, 1.96), (0.35, 2.13)),
                ((0.17, 1.66), (0.69, 1.70), (0.82, 1.13)),
                ((1.46, 1.12), (1.39, 0.62), (1.36, 0.47)),
                ((1.96, 0.33), (1.84, -0.40), (1.28, -0.43))]
    for segment in segments:
        frosting.add_cubic_bezier_curve_to(*(point(*p) for p in segment))
    frosting.close_path()
    return VGroup(case, ridges, frosting)


def party_bursts():
    return VGroup(*(Star(n=n, outer_radius=r, inner_radius=r * 0.47, color=GOLD,
                        stroke_width=2.7, fill_opacity=0.28).move_to(point(x, y))
                    for x, y, r, n in ((-4.78, 1.16, 0.53, 7), (-3.36, 1.83, 0.70, 8),
                                         (3.52, 1.52, 0.68, 8), (4.83, 0.92, 0.43, 6))))


def tangled_link():
    """A routed gold tangle between the snack and energy callouts."""
    link = VMobject(stroke_color=GOLD, stroke_width=6)
    link.start_new_path(point(-3.15, -0.61))
    segments = [((-2.58, -0.61), (-1.71, -1.13), (-0.35, -1.19)),
                ((1.76, -1.35), (1.84, 0.74), (0.34, 0.70)),
                ((-1.25, 0.62), (-1.52, -1.49), (0.43, -1.25)),
                ((1.59, -1.13), (2.23, -0.61), (3.12, -0.61))]
    for segment in segments:
        link.add_cubic_bezier_curve_to(*(point(*p) for p in segment))
    return link


def test_lanes():
    return TwoPanel('real item', 'placebo', colors=(BLUE, TEAL), top=2.61, bottom=-1.77,
                    gap=0.32, width=12.68, size=32)


def lane_expectations():
    return VGroup(*(expectation_cloud(x, 1.93, 0.68) for x in LANES))


def cup(x, y=CUP_Y, scale=1):
    """Identical cups. Their covers and codes are added independently."""
    body = silhouette([(-1.09, 1.14), (1.09, 1.14), (0.77, -1.33), (-0.77, -1.33)],
                      GREY, fill=0.46, stroke=3.5)
    lid = plate(2.43, 0.35, point(0, 1.26), GREY, fill=0.76, radius=0.11)
    rim = plate(2.10, 0.15, point(0, 1.48), GREY, fill=0.50, radius=0.055)
    return VGroup(body, lid, rim).scale(scale).move_to(point(x, y))


def sleeve(x, y=CUP_Y, scale=1, color=GREY):
    at = point(x, y - 0.34 * scale)
    if color == GREEN:
        return plate(1.86 * scale, 1.04 * scale, at, GREEN, fill=0.85, radius=0.14)
    return plate(1.88 * scale, 1.05 * scale, at, GREY, fill=0.59, radius=0.14)


def cup_code(x, code, y=CUP_Y, scale=1):
    return T(code, 31, BG, weight=BOLD).move_to(point(x, y - 0.34 * scale))


def pair_cups(y=CUP_Y, scale=1):
    return VGroup(*(VGroup(cup(x, y, scale), sleeve(x, y, scale)) for x in LANES))


def coded_cups(y=CUP_Y, scale=1):
    return VGroup(*(VGroup(cup(x, y, scale), sleeve(x, y, scale, GREEN), cup_code(x, code, y, scale))
                    for x, code in zip(LANES, ('Cup A', 'Cup B'))))


def person(color):
    head = Dot(point(0, 0.23), radius=0.13, color=color)
    torso = plate(0.38, 0.31, point(0, -0.09), color, fill=0.85, stroke=0, radius=0.11)
    return VGroup(head, torso)


def volunteers(in_lanes=False, y=-1.42):
    xs = (-0.88, -0.53, -0.18, 0.18, 0.53, 0.88)
    if in_lanes:
        xs = tuple(x + off for x in LANES for off in (-0.57, 0, 0.57))
    colors = (TEXT, GREY, TEXT, GREY, TEXT, GREY)
    return VGroup(*(person(color).move_to(point(x, y)) for x, color in zip(xs, colors)))


def matched_conditions():
    clocks, rooms = VGroup(), VGroup()
    for x in LANES:
        c = point(x - 0.83, 0.67)
        clocks.add(VGroup(Circle(radius=0.61, color=GREY, fill_opacity=0.28, stroke_width=4).move_to(c),
                          Line(c + UP * 0.37, c, color=TEXT, stroke_width=4),
                          Line(c, c + RIGHT * 0.28, color=TEXT, stroke_width=4)))
        c = point(x + 0.74, 0.67)
        rooms.add(VGroup(plate(1.3, 1.22, c, GREY, fill=0.28, stroke=4, radius=0.11),
                         plate(0.45, 0.78, c + DOWN * 0.15, TEXT, fill=0.19, stroke=2.5, radius=0.06),
                         Dot(c + point(0.11, -0.19), radius=0.035, color=TEXT)))
    return clocks, rooms


def score_bar(x, height, color):
    base = -1.52
    bar = plate(1.38, height, point(x, base + height / 2), color, fill=0.53, stroke=3.2, radius=0.11)
    top = Line(point(x - 0.53, base + height - 0.13), point(x + 0.53, base + height - 0.13),
               color=color, stroke_width=5)
    return VGroup(bar, top)


def scores():
    # No numerical values or scale: these bars are an illustration of subtraction.
    tested, placebo = score_bar(LANES[0], 3.43, BLUE), score_bar(LANES[1], 2.27, TEAL)
    labels = VGroup(T('Tested score', 31, BLUE).move_to(point(LANES[0], 2.22)),
                    T('Placebo score', 31, TEAL).move_to(point(LANES[1], 1.06)))
    return tested, placebo, labels


def the_difference():
    x, bottom, top = 0.0, 0.75, 1.91
    bracket = VGroup(Line(point(x, bottom), point(x, top)),
                     Line(point(x - 0.23, top), point(x + 0.23, top)),
                     Line(point(x - 0.23, bottom), point(x + 0.23, bottom))).set_stroke(GREEN, 5)
    guides = VGroup(DashedLine(point(-2.42, top), point(-0.34, top), dash_length=0.13),
                    DashedLine(point(0.34, bottom), point(2.42, bottom), dash_length=0.13)).set_stroke(GREY, 2.5)
    note = T('estimated\nadded effect', 31, GREEN, line_spacing=0.9).move_to(point(0, -0.12))
    return guides, bracket, note


def scorer_board():
    body = plate(2.64, 3.14, point(0, 0.20), GREY, fill=0.29, stroke=4, radius=0.23)
    paper = plate(2.22, 2.69, point(0, 0.18), TEXT, fill=0.16, stroke=0, radius=0.13)
    clasp = plate(1.01, 0.37, point(0, 1.75), GREY, fill=0.90, radius=0.11)
    bar = silhouette([(-0.42, -0.92), (0.42, -0.92), (0.42, 1.00), (-0.42, 1.00)], BLUE, 0.57, 4)
    return VGroup(body, paper, clasp), bar


def biased_board():
    board, bar = scorer_board()
    board.rotate(0.29, about_point=point(0, 0.20))
    bar.apply_function(lambda p: p + RIGHT * (p[1] - 0.04) * 0.47)
    bar.set_stroke(GOLD, 6).set_fill(GOLD, 0.58)
    return board, bar


def real_label():
    band = plate(1.86, 1.13, point(LANES[0], -0.35), BLUE, fill=0.72)
    return VGroup(band, T('real', 37, BG, weight=BOLD).move_to(band))


def score_bias():
    return Arrow(point(-2.14, 0.00), point(-1.39, 0.00), buff=0, color=GOLD,
                 stroke_width=9, max_tip_length_to_length_ratio=0.41)


def key_shape():
    ring = Annulus(inner_radius=0.25, outer_radius=0.46, color=GREEN, stroke_width=0, fill_opacity=0.92)
    stem = plate(1.23, 0.23, point(0.92, 0), GREEN, fill=0.92, stroke=0, radius=0.07)
    teeth = VGroup(*(plate(0.19, 0.29, point(x, -0.15), GREEN, fill=0.92, stroke=0, radius=0.045)
                     for x in (1.03, 1.37)))
    return VGroup(ring, stem, teeth).rotate(-0.30).move_to(point(0, -0.31))


def blank_gauges():
    """An outline with no reading. A zero or a filled needle would reveal a result."""
    dials, labels = VGroup(), VGroup()
    for x, color, text in zip(LANES, (BLUE, TEAL), ('sugar', 'placebo')):
        center = point(x, -1.25)
        arc = dial(ValueTracker(0), center, radius=1.23, color=color)[0]
        arc.set_stroke(color, width=6, opacity=0.85).set_fill(color, opacity=0.28)
        ticks = VGroup()
        for angle in np.linspace(0, PI, 5):
            normal = point(np.cos(angle), np.sin(angle))
            ticks.add(Line(center + 0.95 * normal, center + 1.12 * normal, color=color, stroke_width=2.5))
        dials.add(VGroup(arc, ticks))
        labels.add(T(text, 31, color).move_to(point(x, -1.62)))
    return dials, labels


def prediction_card():
    q = question_card(QUESTION, OPTIONS, y=3.15, size=40, chip_size=32, color=TEXT)
    q.question.set_x(0)
    for option, x in zip(q.chips, (-2.20, 2.20)):
        option[0].become(plate(4.22, 0.79, point(x, -2.72), BG, fill=1, stroke=0, radius=0.15))
        option[1].move_to(point(x + 0.27, -2.72))
        outline = plate(4.22, 0.79, point(x, -2.72), GREY, fill=0, stroke=2.5, radius=0.15)
        option.add(outline, Circle(radius=0.12, color=TEXT, stroke_width=2.5).move_to(point(x - 1.70, -2.72)))
    return q


def prediction_cups():
    return coded_cups(1.35, 0.76)


def prediction_world():
    return VGroup(bench(), prediction_cups(), *blank_gauges())


def lamp():
    shade = silhouette([(-0.66, 1.06), (0.66, 1.06), (1.28, -0.24), (-1.28, -0.24)], BLUE, 0.28, 4)
    stem = Line(point(0, -0.27), point(0, -1.10), color=BLUE, stroke_width=8)
    foot = plate(1.60, 0.22, point(0, -1.20), BLUE, fill=0.40, radius=0.09)
    return VGroup(shade, stem, foot).move_to(point(3.29, -0.50))


class S00Hook(SpokenScene):
    def construct(self):
        halo, drink = bottle()
        cards = reviews()
        proof = boxed_label('Proof?', RED, size=41, pad=0.30).move_to(point(3.83, 0.66))
        claim = boxed_label('“Unlocks the\nunused 90%”', RED, size=32, pad=0.33).move_to(point(3.98, 0.76))
        count = boxed_label('500 reviews', RED, size=38, pad=0.32).move_to(point(3.83, 0.66))
        self.add(bench(), halo, drink, cards[0])
        self.at('glowing reviews', lead=0.45)
        self.play(FadeIn(cards[1], shift=UP * 0.66), run_time=0.86)
        self.at('prove the drink', lead=0.23)
        self.play(FadeIn(proof, shift=UP * 0.24), run_time=0.69)
        self.at('viral ad promises')
        self.play(FadeOut(proof), FadeIn(cards[2], shift=UP * 0.42), run_time=0.92)
        self.at('blue focused drink', lead=0.24)
        self.play(halo.animate.set_fill(opacity=0.21), run_time=1.12)
        self.at('the unused 90', lead=0.43)
        self.play(FadeIn(claim, shift=UP * 0.12), run_time=1.06)
        self.at('five hundred commenters', lead=0.35)
        self.play(swap(claim, count, run_time=1.10))
        self.at('give it 5 stars', lead=0.12)
        self.play(cards.animate.set_stroke(opacity=1), cards[2][1].animate.shift(UP * 0.07), run_time=0.82)
        self.at('those stories sound')
        self.play(FadeOut(count), halo.animate.set_fill(opacity=0.11), run_time=0.78)
        self.finish()


class S01Title(TitleCard):
    LESSON = 'Checking Health and Brain Claims'
    TITLE = 'Fair Tests Beat Personal Stories'

    def construct(self):
        halo, drink = bottle()
        cards = reviews()
        title = fit_text(self.TITLE, max_w=11.8, size=53, min_size=39, font=TITLE_FONT).move_to(point(0, 3.16))
        self.add(bench(), halo, drink, cards)
        self.play(FadeIn(title, shift=UP * 0.13), run_time=0.48)
        self.wait(0.96)
        self.play(FadeOut(title), run_time=0.46)
        self.wait(0.16)


class S02Anecdote(SpokenScene):
    def construct(self):
        halo, drink = bottle()
        cards = reviews()
        self.add(bench(), halo, drink, cards)
        stack = VGroup(*(review(point(-4.13 + i * 0.18, 0.91 - i * 0.18)) for i in range(3)))
        for back_card in stack[:2]:
            back_card[0].set_fill(BG, opacity=1)
            back_card[1].set_opacity(0)
        stack[2][0].set_fill(RED, opacity=0.36)
        backing = stack[2][0].copy().set_fill(BG, opacity=1).set_stroke(width=0)
        stack[2].add_to_back(backing)
        cards[2].add_to_back(backing.copy().move_to(cards[2]).set_fill(opacity=0))
        term = T('anecdote', 38, RED, weight=BOLD).move_to(point(-3.88, -0.72))
        self.at('each review', lead=0)
        self.play(Transform(cards, stack), run_time=0.76)
        self.at('is an anecdote', lead=0.20)
        self.play(FadeIn(term), run_time=0.55)
        self.at('personal story used')
        self.play(cards[2].animate.scale(1.29).move_to(point(-4.00, 0.10)), run_time=1.40)
        amount = T('500 anecdotes', 38, RED, weight=BOLD).move_to(term)
        self.at('500 glowing comments', lead=0.36)
        self.play(Transform(cards[2], stack[2]), run_time=1.30)
        self.at('still just 500', lead=0.38)
        self.play(swap(term, amount, run_time=0.95),
                  cards[0].animate.shift(LEFT * 0.35 + UP * 0.55),
                  cards[1].animate.shift(LEFT * 0.18 + UP * 0.29))
        factors = [(word, point(x, y), Circle(radius=0.52, color=GOLD, fill_opacity=0.39,
                                              stroke_width=3.5).move_to(point(x, y)))
                   for word, x, y in (('study', -4.02, 1.04), ('sleep', 4.02, 1.04),
                                      ('easier quiz', -4.02, -0.82), ('expectations', 4.02, -0.82))]
        self.at('maybe the student', lead=0.23)
        self.play(FadeOut(cards), FadeOut(amount), FadeIn(factors[0][2], shift=UP * 0.21), run_time=0.72)
        labels = VGroup()
        cues = (('studied hard', 0.10), ('slept well', 0.75),
                ('easier quiz', 0.75), ('expecting a boost', 0.99))
        for (cue, lead), (word, _, orb) in zip(cues, factors):
            self.at(cue, lead=lead)
            if word != 'study':
                self.play(FadeIn(orb, shift=UP * 0.20), run_time=0.40)
            lab = place_label(T(word, 32, GOLD), orb, dirs=(UP,), buff=0.22)
            labels.add(lab)
            self.play(FadeIn(lab), run_time=0.30)
        self.at('raise effort', lead=0.10)
        self.play(FadeOut(labels), run_time=0.36)
        haze = mixed_causes()
        self.bring_to_front(drink)
        self.play(*(FadeOut(orb, shift=point(-0.65 * at[0], -0.4 * at[1])) for _, at, orb in factors),
                  FadeIn(haze), run_time=1.16)
        self.bring_to_front(drink)
        self.finish()


class S03PartyContext(SpokenScene):
    def construct(self):
        halo, drink = bottle()
        haze, cake, bursts = mixed_causes(), cupcake(), party_bursts()
        self.add(bench(), halo, haze, drink)
        self.at('scenes mix causes', lead=0.53)
        self.play(haze.animate.set_fill(opacity=0.22), run_time=1.06)
        self.at('at a birthday', lead=0.40)
        self.play(ReplacementTransform(drink, cake), FadeOut(halo), run_time=1.53)
        self.at('frosted cupcakes', lead=0.44)
        self.play(LaggedStart(*(FadeIn(b, scale=0.72) for b in bursts), lag_ratio=0.22), run_time=2.18)
        loud = heading('loud party', GOLD, y=2.95, size=37)
        self.at('already loud and exciting', lead=0.53)
        self.play(FadeIn(loud), *(b.animate.set_fill(opacity=0.49) for b in bursts), run_time=0.81)
        snack = boxed_label('sweet snack', BLUE, 31, pad=0.24).move_to(point(-4.75, -0.61))
        energy = boxed_label('high energy', GOLD, 31, pad=0.24).move_to(point(4.66, -0.61))
        self.at('so sweet snacks', lead=0.30)
        self.play(FadeIn(snack), run_time=0.62)
        self.at('high energy happen', lead=0.34)
        self.play(FadeIn(energy), run_time=0.53)
        path = tangled_link()
        self.at('happen together', lead=0.19)
        self.play(Create(path), run_time=1.57)
        self.at('watching alone cannot', lead=0.32)
        self.play(path.animate.set_stroke(width=8), haze.animate.set_fill(opacity=0.29), run_time=1.05)
        self.at('separate them')
        self.play(FadeOut(VGroup(snack, energy, loud)), run_time=0.55)
        self.finish()


class S04Placebo(SpokenScene):
    def construct(self):
        lanes, pair = test_lanes(), pair_cups()
        cake, bursts, path = cupcake(), party_bursts(), tangled_link().set_stroke(width=8)
        bursts.set_fill(opacity=0.49)
        haze = mixed_causes().set_fill(opacity=0.29)
        self.add(bench(), haze, cake, bursts, path)
        self.at('to separate a', lead=0)
        self.play(FadeOut(VGroup(haze, cake, bursts, path)), run_time=0.89)
        self.at('tested item from expectations', lead=0.12)
        self.play(Create(lanes.left_frame), Create(lanes.right_frame), run_time=1.40)
        self.at('researchers use a lookalike', lead=0.54)
        self.play(FadeIn(pair[0], shift=RIGHT * 1.55 + UP * 0.55),
                  FadeIn(pair[1], shift=LEFT * 1.55 + UP * 0.55), run_time=1.69)
        self.at('a placebo is', lead=0.24)
        self.play(FadeIn(lanes.right_head), lanes.right_frame.animate.set_fill(TEAL, opacity=0.13), run_time=0.88)
        self.at('inactive lookalike', lead=0.22)
        self.play(lanes.right_frame.animate.set_fill(opacity=0), run_time=0.77)
        self.at('matching the real item', lead=0.32)
        self.play(FadeIn(lanes.left_head), run_time=0.70)
        self.at('taste color and packaging', lead=0.40)
        outlines = VGroup(*(plate(2.79, 3.08, point(x, 0.14), TEXT, fill=0.10, stroke=4)
                            for x in LANES))
        self.play(*(Create(outline) for outline in outlines), run_time=1.24)
        self.play(FadeOut(outlines), *(p.animate.scale(0.86).shift(UP * 0.42) for p in pair), run_time=0.96)
        self.at('volunteers are assigned', lead=0.43)
        people = volunteers(y=-2.70).scale(1.20).space_out_submobjects(1.24)
        destinations = volunteers(True, y=-1.32)
        self.play(FadeIn(people), run_time=0.58)
        self.at('either group by chance', lead=0.43)
        self.play(*(people[i].animate.move_to(destinations[j]) for i, j in enumerate((1, 5, 4, 0, 2, 3))),
                  run_time=1.58)
        self.at('a convincing match', lead=0.19)
        self.play(FadeOut(VGroup(lanes.left_head, lanes.right_head, people)),
                  *(p.animate.scale(1 / 0.86).shift(DOWN * 0.42) for p in pair), run_time=0.84)
        clouds = lane_expectations()
        self.at('both groups expect', lead=0.35)
        self.play(FadeIn(clouds, shift=UP * 0.24), run_time=1.38)
        self.finish()


class S05FairComparison(SpokenScene):
    def construct(self):
        lanes, pair = test_lanes(), pair_cups()
        frames = VGroup(lanes.left_frame, lanes.right_frame)
        clouds = lane_expectations()
        self.add(bench(), frames, pair, clouds)
        alike = heading('Treated alike', y=3.16, size=40)
        clocks, rooms = matched_conditions()
        self.at('researchers treat both', lead=1.05)
        self.play(FadeOut(clouds), FadeOut(pair), run_time=0.82)
        self.at('treat both groups alike', lead=0.47)
        self.play(FadeIn(alike), FadeIn(clocks), run_time=0.78)
        self.at('except for the tested')
        self.play(FadeIn(rooms), *(c[1].animate.rotate(-PI / 3, about_point=c[0].get_center()) for c in clocks),
                  run_time=1.10)
        self.at('assigning people by', lead=0.41)
        people = volunteers(y=-2.70).space_out_submobjects(1.24)
        destinations = volunteers(True, y=-0.96)
        self.play(FadeOut(VGroup(clocks, rooms)), FadeIn(people), run_time=0.75)
        self.at('by chance helps', lead=0.21)
        self.play(*(people[i].animate.move_to(destinations[j]) for i, j in enumerate((1, 5, 4, 0, 2, 3))),
                  run_time=1.81)
        self.at('similar from the start', lead=0.19)
        self.play(FadeOut(alike), run_time=0.39)
        tested, placebo, labels = scores()
        formula = caption('Tested score − placebo score', size=35, y=-2.77, color=TEXT).set_x(0)
        guides, bracket, effect = the_difference()
        self.at('subtract the placebo', lead=0.92)
        self.play(FadeOut(people), FadeOut(frames), run_time=0.50)
        self.at('placebo group score', lead=0.90)
        self.play(GrowFromEdge(placebo, DOWN), run_time=0.64)
        self.play(FadeIn(labels[1]), run_time=0.34)
        self.at('tested group score', lead=0.54)
        self.play(GrowFromEdge(tested, DOWN), run_time=0.72)
        self.play(FadeIn(labels[0]), run_time=0.31)
        self.at('to estimate what', lead=0.40)
        self.play(FadeIn(formula), Create(guides), run_time=0.60)
        self.play(Create(bracket), FadeIn(effect), run_time=0.85)
        self.finish()


class S06ScorerBias(SpokenScene):
    def construct(self):
        bench_top = bench()
        tested, placebo, labels = scores()
        formula = caption('Tested score − placebo score', size=35, y=-2.77, color=TEXT).set_x(0)
        guides, bracket, effect = the_difference()
        before = VGroup(tested, placebo, labels, formula, guides, bracket, effect)
        pair = pair_cups()
        self.add(bench_top, before)
        self.at('even with a matching', lead=0)
        self.play(FadeOut(before), run_time=0.47)
        self.play(FadeIn(pair, shift=UP * 0.17), run_time=0.83)
        paper, bar = scorer_board()
        scorer = T('scorer', 36, TEXT).move_to(point(0, 2.43))
        self.at('expectations can enter', lead=0.18)
        self.play(FadeIn(paper, shift=DOWN * 0.46), run_time=1.38)
        self.at('someone recording scores', lead=0.38)
        self.play(FadeIn(scorer), GrowFromEdge(bar, DOWN), run_time=1.07)
        self.at('same performance differently', lead=0.46)
        tilted, skewed = biased_board()
        self.play(FadeOut(pair[0][1], shift=UP * 0.63), run_time=1.17)
        real = real_label()
        self.at('after seeing a cup label', lead=0.46)
        self.play(FadeIn(real), run_time=0.52)
        bias = score_bias()
        self.at('seeing a cup label', lead=0.04)
        self.play(Create(bias), Transform(paper, tilted), Transform(bar, skewed), run_time=1.72)
        self.at('hiding labels from volunteers', lead=0.19)
        self.play(pair[1][1].animate.set_fill(opacity=0.92), run_time=0.85)
        self.at('is not enough', lead=0.37)
        self.play(pair[1][1].animate.set_fill(opacity=0.59), run_time=0.85)
        self.finish()


class S07DoubleBlind(SpokenScene):
    def construct(self):
        pair = pair_cups()
        paper, skewed = biased_board()
        upright, score = scorer_board()
        bias = score_bias()
        scorer = T('scorer', 36, TEXT).move_to(point(0, 2.43))
        real = real_label()
        self.add(bench(), pair[0][0], pair[1], paper, skewed, bias, scorer, real)
        sleeves = [sleeve(x, color=GREEN) for x in LANES]
        self.at('researchers reduced the influence', lead=0)
        self.play(FadeOut(real), FadeOut(pair[1][1]), run_time=0.75)
        self.at('of expectations on both sides', lead=0.36)
        self.play(LaggedStart(*(FadeIn(s, shift=DOWN * 0.42) for s in sleeves), lag_ratio=0.2),
                  FadeOut(bias), Transform(paper, upright), Transform(skewed, score), run_time=1.51)
        title = heading('Double-blind test', GREEN)
        self.at('with a double blind test', lead=0.31)
        self.play(FadeIn(title), run_time=0.85)
        self.at('coated cups hide', lead=0.53)
        codes = VGroup(*(cup_code(x, code) for x, code in zip(LANES, ('Cup A', 'Cup B'))))
        self.play(FadeIn(codes), run_time=0.66)
        self.at('who got which item')
        self.play(*(s.animate.set_fill(opacity=0.98) for s in sleeves), run_time=0.93)
        self.at('both volunteers and scorers', lead=0.21)
        self.play(*(s.animate.set_fill(opacity=0.85) for s in sleeves),
                  paper[2].animate.set_fill(color=GREEN, opacity=0.80), run_time=1.20)
        self.at('until scoring ends', lead=0.30)
        self.play(FadeOut(VGroup(paper, skewed, scorer)), run_time=0.59)
        key = key_shape()
        release = T('after scoring', 31, GREEN).move_to(point(0, -1.22))
        self.play(FadeIn(key, shift=UP * 0.24), FadeIn(release), run_time=0.88)
        self.at('a fair comparison', lead=0.18)
        self.play(Rotate(key, angle=PI / 5), run_time=1.43)
        self.at('separate a real effect', lead=0.34)
        self.play(FadeOut(VGroup(key, release)), run_time=0.81)
        self.at('chance and expectations', lead=0.25)
        self.play(FadeOut(title), run_time=0.94)
        self.finish()


class S08PredictSugar(SpokenScene):
    def construct(self):
        small_cups = prediction_cups()
        cups = coded_cups()
        self.add(bench(), cups)
        self.at('test the birthday party claim', lead=0.49)
        echo = party_bursts().set_opacity(0.31)
        self.play(FadeIn(echo), run_time=0.67)
        self.play(FadeOut(echo), run_time=0.67)
        self.at('1995 review combined', lead=0.23)
        self.play(Transform(cups, small_cups), run_time=1.37)
        studies = heading('23 double-blind studies', BLUE, size=39)
        self.at('23 double blind', lead=0.35)
        self.play(FadeIn(studies), run_time=0.88)
        tracks, labels = blank_gauges()
        self.at('placebo studies in children', lead=0.15)
        self.play(LaggedStart(*(FadeIn(track, shift=UP * 0.48) for track in tracks), lag_ratio=0.12), run_time=1.68)
        audience_lanes = VGroup(*(plate(4.23, 2.38, point(x, 1.36), color, fill=0.22, stroke=2.7)
                                  .set_z_index(-1) for x, color in zip(LANES, (BLUE, TEAL))))
        self.at('picture a sugary drink', lead=0.42)
        self.play(FadeIn(audience_lanes[0]), FadeIn(labels[0]), run_time=0.95)
        self.at('a matching sugar free', lead=0.43)
        self.play(FadeIn(audience_lanes[1]), FadeIn(labels[1]), run_time=1.07)
        q = prediction_card()
        self.at('overall did sugar', lead=0.38)
        self.play(swap(studies, q.question, run_time=0.88), FadeOut(audience_lanes))
        self.at('change their behavior', lead=0.15)
        self.play(FadeIn(q.chips[0], shift=UP * 0.19), run_time=0.75)
        self.at('both groups look about', lead=0)
        self.play(FadeIn(q.chips[1], shift=LEFT * 1.05), run_time=2.43, rate_func=linear)
        self.finish()


class S09PredictPause(Scene):
    def __init__(self, *args, **kwargs):
        config.background_color = BG
        super().__init__(*args, **kwargs)

    def construct(self):
        self.add(prediction_world(), prediction_card())
        self.wait(float(os.environ['KX_DURATION']))


class S10RevealSugar(SpokenScene):
    def construct(self):
        workbench, cups, gauges, labels = prediction_world()
        q = prediction_card()
        self.add(workbench, cups, gauges, labels, q)
        right = q.chips[1]
        self.at('about the same', lead=0)
        self.play(right[0].animate.set_fill(GREEN, opacity=0.41), right[1].animate.set_color(TEXT),
                  right[2].animate.set_stroke(GREEN, width=3.5),
                  right[3].animate.set_stroke(GREEN).set_fill(GREEN, opacity=1), run_time=0.56)
        self.at('the review found', lead=0.24)
        self.play(FadeOut(VGroup(gauges, labels, q.chips[0])), run_time=0.81)
        outcome = heading('No overall change', GREEN)
        self.at('no overall change', lead=0.25)
        self.play(swap(q.question, outcome, run_time=1.10))
        self.at('behavior or thinking', lead=0.20)
        self.play(FadeOut(right), Transform(cups, coded_cups()), run_time=1.33)
        self.at('the authors suggested', lead=0.22)
        cloud = expectation_cloud(0, 0.88, 1.0)
        self.play(FadeOut(outcome), FadeIn(cloud, shift=UP * 0.19), run_time=0.92)
        self.at('expect a sugar rush', lead=0.32)
        expect = T('Expectations', 34, GOLD).move_to(point(0, -0.28))
        self.play(FadeIn(expect), cloud.animate.set_fill(opacity=0.36), run_time=0.92)
        self.at("link the party's energy", lead=0.26)
        bursts = party_bursts().set_opacity(0.37)
        for burst, y in zip(bursts, (2.10, 2.63, 2.54, 2.03)):
            burst.set_y(y)
        self.play(LaggedStart(*(FadeIn(b, scale=0.73) for b in bursts), lag_ratio=0.2), run_time=1.76)
        self.at('one limit remained', lead=0.23)
        self.play(FadeOut(VGroup(cloud, expect, bursts)), run_time=0.86)
        note = boxed_label('Small effects not ruled out', GREEN, 30, pad=0.22).move_to(point(-3.17, -2.77))
        self.at('a small effect', lead=0.45)
        self.play(FadeIn(note), run_time=1.04)
        self.at('some groups of children', lead=0.28)
        groups = volunteers(y=2.05).scale(1.24)
        self.play(FadeIn(groups, shift=DOWN * 0.12), run_time=0.96)
        self.at('could not be ruled out', lead=0.28)
        self.play(FadeOut(groups), note[0].animate.set_stroke(width=4.2), run_time=1.23)
        self.finish()


class S11ReturnHandoff(SpokenScene):
    def construct(self):
        cups = coded_cups()
        note = boxed_label('Small effects not ruled out', GREEN, 30, pad=0.22).move_to(point(-3.17, -2.77))
        note[0].set_stroke(width=4.2)
        self.add(bench(), cups, note)
        cards = VGroup(*(review(point(x, y)) for x, y in ((-3.62, 2.43), (-0.29, 2.72), (3.02, 2.43))))
        self.at('personal stories blend', lead=0)
        self.play(FadeOut(note), LaggedStart(*(FadeIn(c, shift=UP * 0.28) for c in cards), lag_ratio=0.19),
                  run_time=1.56)
        self.at('luck timing and belief', lead=0.25)
        self.play(LaggedStart(*(FadeOut(c, shift=LEFT * 1.38) for c in cards), lag_ratio=0.23), run_time=2.30)
        self.at('matching placebo and', lead=0.27)
        seams = VGroup(*(p[1] for p in cups))
        self.play(*(s.animate.set_fill(opacity=1) for s in seams), run_time=1.34)
        self.at('blind scoring help', lead=0.21)
        rule = heading('Matching placebo + blind scoring', GREEN, size=37)
        self.play(FadeIn(rule), *(s.animate.set_fill(opacity=0.85) for s in seams), run_time=0.90)
        self.at('what an ingredient adds', lead=0.18)
        self.play(rule.animate.set_color(TEXT), run_time=1.22)
        self.at('yet what if an ad', lead=0.33)
        self.play(FadeOut(rule), FadeOut(cups), run_time=0.79)
        study_lamp = lamp()
        banner = boxed_label('Paid study?', RED, 43, pad=0.32).move_to(point(-2.43, 0.66))
        self.at('points to a study', lead=0.30)
        self.play(FadeIn(study_lamp, shift=LEFT * 0.46), run_time=0.99)
        self.at('instead of reviews', lead=0.25)
        self.play(FadeIn(banner, shift=LEFT * 0.85), run_time=1.20)
        self.at('check who paid', lead=0.25)
        self.play(banner[0].animate.set_fill(opacity=0.30), run_time=0.94)
        repeats = T('Independent repeats', 32, GREEN).move_to(point(-2.43, -0.59))
        self.at('independent repeats', lead=0.23)
        self.play(FadeIn(repeats, shift=UP * 0.13), run_time=0.73)
        myths = T('Common brain myths', 32, RED).move_to(point(-2.43, -1.15))
        self.at('common brain myths', lead=0.20)
        self.play(FadeIn(myths, shift=UP * 0.13), run_time=0.90)
        self.finish()


class S12End(EndCard):
    LINE = 'Use fair, blind comparisons to check what an ingredient adds.'
