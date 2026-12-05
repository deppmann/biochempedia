"""A pinboard for comparing developmental timetables.

GOLD marks rewards and sensation seeking, TEAL marks neural and behavioral
abilities that develop over time, and VIOLET marks social roles and reasoning.
Paper, pencil and tissue use neutral tones. The age rail is schematic.
"""

import os

from bp_parts import *
from bp_style import EndCard


BOARD = "#29282F"
PAPER = "#F4E7CB"
PAPER_BACK = "#E1CFAF"
INK = "#302931"
PENCIL = "#746367"
TISSUE = "#BF9D91"
TISSUE_LIGHT = "#E4C9B8"
VIOLET = "#A888E0"
VIOLET_PAPER = "#D7C0EE"
VIOLET_INK = "#503272"
GOLD_INK = "#715216"
TEAL_INK = "#155960"
HAND = "#A66F59"
RAIL_Y = -2.74
AGE_MIN, AGE_MAX = 10, 30
PEAK_AGE = 19
PLATEAU_START, PLATEAU_END = 23, 26
CARD_X, CARD_Y = 0.92, 0.42
CARD_W, CARD_H = 9.96, 5.44


def point(x, y):
    return np.array([x, y, 0.0])


def paper(w, h, x, y, color=PAPER, corner=0.12):
    return RoundedRectangle(
        width=w, height=h, corner_radius=corner, stroke_width=0,
        fill_color=color, fill_opacity=1,
    ).move_to(point(x, y))


def words(text, x, y, size=34, color=INK, weight=SEMIBOLD):
    return T(text, size, color, weight=weight).move_to(point(x, y))


def clip(x, y):
    jaw = paper(0.64, 0.23, x, y, "#4F4650", corner=0.06)
    grip = paper(0.24, 0.11, x, y + 0.145, "#8E7883", corner=0.04)
    return VGroup(jaw, grip).set_z_index(2)


def pinboard():
    surface = paper(13.45, 7.28, 0, 0, BOARD, corner=0.2)
    rail = Line(point(-6.36, RAIL_Y), point(5.98, RAIL_Y), color=PAPER_BACK, stroke_width=3)
    tag = scope_tag("schematic", size=28, color=TEXT).set_x(-5.37)
    return VGroup(surface, rail, tag)


def height_strip(mark=True, dimmed=False):
    strip = paper(1.72, 5.44, -5.37, CARD_Y)
    ruler = VGroup(*[
        Line(point(-6.11, y), point(-5.90 if i % 3 == 0 else -6.01, y),
             color=PENCIL, stroke_width=2)
        for i, y in enumerate(np.linspace(-1.37, 2.63, 18))
    ])
    older = Line(point(-5.60, 1.43), point(-5.25, 1.43), color=INK, stroke_width=4)
    last = Line(point(-5.19, 1.43), point(-4.82, 1.43), color=INK, stroke_width=4)
    may = words("May", older.get_x(), 2.05, 28)
    november = words("Nov", last.get_x(), 0.69, 28)
    group = VGroup(strip, ruler, older, may, clip(-5.37, 3.06), words("Height", -5.37, -1.83, 30))
    if mark:
        group.add(last, november)
    if dimmed:
        group.fade(0.8)
    return group, last, november


def backing(color=PAPER):
    return paper(CARD_W, CARD_H, CARD_X, CARD_Y, color)


def card_clips():
    return VGroup(clip(-2.68, 3.06), clip(4.51, 3.06))


def height_comparison():
    """A short straightedge aligns the two pencil marks across the strip."""
    return VGroup(
        paper(1.30, 0.75, -5.40, 1.45, INK, corner=0.06),
        Line(point(-5.91, 1.43), point(-4.87, 1.43), stroke_width=5, color=PAPER),
    )


def outline(vertices, fill, stroke=None, width=3):
    shape = VMobject(fill_color=fill, fill_opacity=1, stroke_color=stroke or fill, stroke_width=width)
    shape.set_points_smoothly([point(*vertex) for vertex in (*vertices, vertices[0])])
    return shape


def brain():
    """A side view with the front at right. Internal shapes are tissue regions."""
    return outline([
        (-2.83, 0.17), (-2.78, 0.97), (-2.03, 1.64), (-1.12, 2.19),
        (0.02, 2.09), (1.15, 2.27), (2.29, 1.99), (3.45, 1.97),
        (4.38, 1.43), (4.77, 0.72), (4.63, -0.07), (3.89, -0.67),
        (2.95, -0.95), (2.09, -0.75), (1.52, -1.34), (1.30, -1.85),
        (0.74, -1.69), (0.37, -1.17), (-0.56, -1.31), (-1.48, -1.17),
        (-2.15, -0.72),
    ], TISSUE, PENCIL)


def tissue_map(stage):
    outer_region = outline([
        (-2.31, 0.50), (-1.73, 1.36), (-0.61, 1.66), (0.30, 1.36),
        (1.28, 1.87), (2.55, 1.54), (3.53, 1.46), (4.16, 0.80),
        (4.02, 0.12), (3.12, -0.42), (2.25, -0.21), (1.17, -0.56),
        (0.35, -0.80), (-0.58, -0.41), (-1.62, -0.65), (-2.28, -0.27),
    ], TISSUE_LIGHT, PENCIL, 2.5)
    regions = [
        [(-1.83, 0.44), (-1.05, 1.05), (0.37, 0.91), (1.18, 1.14),
         (2.06, 0.92), (2.38, 0.38), (1.76, 0.03), (0.62, 0.18),
         (-0.29, -0.29), (-1.08, 0.03), (-1.67, -0.10)],
        [(-1.83, 0.44), (-1.05, 1.05), (0.37, 0.91), (1.43, 1.25),
         (2.61, 1.05), (3.07, 0.43), (2.45, 0.02), (1.20, 0.18),
         (0.00, -0.33), (-1.08, 0.03), (-1.67, -0.10)],
        [(-1.83, 0.44), (-1.05, 1.05), (0.37, 0.91), (1.61, 1.38),
         (2.99, 1.18), (3.54, 0.53), (3.03, 0.02), (1.61, 0.24),
         (0.16, -0.39), (-1.08, 0.03), (-1.67, -0.10)],
    ]
    inner_region = outline(regions[stage], ("#C09286", "#AF7C70", "#996458")[stage], PENCIL, 2.5)
    return outer_region, inner_region


def hand():
    """A paper-cut hand and cuff, oriented toward the right."""
    palm = outline([
        (-0.93, -0.37), (-0.77, 0.31), (-0.44, 0.48), (-0.07, 0.50),
        (0.23, 0.38), (0.64, 0.33), (0.72, 0.21), (0.31, 0.11),
        (0.20, 0.09), (0.31, -0.04), (0.24, -0.18), (0.10, -0.26),
        (-0.07, -0.37), (-0.31, -0.44), (-0.67, -0.40),
    ], HAND, "#754B40", 2)
    cuff = paper(0.43, 0.79, -0.77, 0.01, "#595260")
    return VGroup(palm, cuff).set_z_index(3)


def pencil_hand():
    pencil = VGroup(
        Polygon(point(-0.24, 0.89), point(0.57, 0.39), point(0.48, 0.24),
                point(-0.34, 0.73), fill_color="#D8B57E", fill_opacity=1, stroke_width=0),
        Polygon(point(0.57, 0.39), point(0.48, 0.24), point(0.72, 0.21),
                fill_color=INK, fill_opacity=1, stroke_width=0),
    )
    return VGroup(hand(), pencil).set_z_index(3)


def age_position(age):
    return -3.52 + (age - AGE_MIN) / (AGE_MAX - AGE_MIN) * 8.92


def age_ticks(*ages):
    marks = VGroup()
    for age in ages:
        x = age_position(age)
        marks.add(VGroup(
            Line(point(x, RAIL_Y), point(x, RAIL_Y - 0.15), stroke_width=3, color=PAPER_BACK),
            words(str(age), x, -3.24, 28, TEXT),
        ))
    return marks


class S00Hook(SpokenScene):
    def construct(self):
        strip, last, date = height_strip(mark=False)
        writer = pencil_hand().scale(0.66).shift(point(-5.64, 1.29))
        card = backing()
        silhouette = brain()
        outer, inner = tissue_map(0)
        _, revised = tissue_map(1)
        self.add(pinboard(), strip, writer)

        self.at("can your brain")
        self.play(Create(last), writer.animate.shift(RIGHT * 0.34), run_time=0.72)
        self.play(FadeOut(writer, shift=LEFT * 0.42 + DOWN * 0.12, run_time=0.73),
                  FadeIn(date, run_time=0.66), FadeIn(VGroup(card, silhouette), shift=UP * 0.62),
                  FadeIn(card_clips()), run_time=1.45)

        self.at("by the late teens")
        comparison = height_comparison()
        self.play(FadeIn(comparison, shift=LEFT * 0.36), run_time=0.82)
        self.play(FadeOut(comparison, shift=DOWN * 0.39), run_time=0.83)

        self.at("brain scans")
        self.play(FadeIn(outer, shift=RIGHT * 0.41), run_time=1.55)
        self.play(FadeIn(inner, shift=RIGHT * 0.24), run_time=1.80)

        self.at("those scans track")
        self.play(Transform(inner, revised), run_time=2.35)
        self.finish()


def title_insert(title, lesson):
    card = paper(8.48, 3.23, CARD_X, 0.45)
    first, last_word = title.rsplit(" ", 1)
    lines = VGroup(*[
        T(line, size=48, color=INK, font=TITLE_FONT).move_to(point(CARD_X, y))
        for line, y in ((first, 1.14), (last_word, 0.37))
    ])
    subtitle = words(lesson, CARD_X, -0.76, 28, PENCIL, NORMAL)
    return VGroup(card, lines, subtitle).set_z_index(1)


class S01Title(TitleCard):
    LESSON = "Adolescence, Adulthood and Aging"
    TITLE = "Growing on Different Timetables"

    def construct(self):
        strip, _, _ = height_strip()
        outer, inner = tissue_map(1)
        _, revised = tissue_map(2)
        title = title_insert(self.TITLE, self.LESSON)
        self.add(pinboard(), strip, backing(), brain(), outer, inner, card_clips())
        self.play(FadeIn(title, shift=DOWN * 0.50),
                  Transform(inner, revised), run_time=0.65)
        self.wait(0.98)


def x_signal(x1, x2, y):
    signal = Dot(point(x1, y), radius=0.32, color="#17434B", stroke_color=PAPER, stroke_width=4)
    return Succession(
        FadeIn(signal, run_time=0.12),
        signal.animate(rate_func=linear, run_time=0.74).move_to(point(x2, y)),
        FadeOut(signal, run_time=0.14),
    )


def wrapped_fiber():
    line = Line(point(-3.19, 0.28), point(5.12, 0.28), stroke_width=27, color=TEAL_INK)
    sleeves = VGroup(*[
        VGroup(paper(1.12, 1.47, x, 0.28, PAPER_BACK, corner=0.23),
               Line(point(x - 0.34, 0.68), point(x + 0.35, 0.68), color=PAPER, stroke_width=3))
        for x in (-2.21, -0.68, 0.85, 2.38, 3.91)
    ])
    return line, sleeves


class S02Remodeling(SpokenScene):
    def construct(self):
        strip, _, _ = height_strip()
        outer, inner = tissue_map(2)
        prior = VGroup(brain(), outer, inner, title_insert(S01Title.TITLE, S01Title.LESSON))
        path = Line(point(-2.94, 0.42), point(4.94, 0.42), color=TEAL_INK, stroke_width=14)
        branch = CubicBezier(point(-0.63, 0.42), point(0.43, 0.42), point(0.20, -1.38),
                             point(2.57, -1.38), color=PENCIL, stroke_width=18)
        side_node = Ellipse(width=1.53, height=1.08, stroke_width=0,
                            fill_color=PENCIL, fill_opacity=1).move_to(point(2.57, -1.38))
        cells = VGroup(*[
            VGroup(
                Ellipse(width=1.50, height=1.91, stroke_width=0, fill_color=TEAL,
                        fill_opacity=1).move_to(point(x, 0.42)),
                Dot(point(x, 0.42), radius=0.30, color=TEAL_INK),
            )
            for x in (-3.12, 4.87)
        ])
        pruning = words("Synaptic pruning", CARD_X, 1.74, 39, TEAL_INK)
        fiber, sleeves = wrapped_fiber()
        myelin = words("Myelination", CARD_X, -1.47, 41, TEAL_INK)
        self.add(pinboard(), strip, backing(), prior, card_clips())

        self.at("what is changing")
        self.play(FadeOut(prior[3], shift=UP * 0.26), run_time=0.32)
        self.play(FadeOut(VGroup(*prior[:3])), FadeIn(cells), run_time=0.63)
        self.play(Create(path), Create(branch), FadeIn(side_node), run_time=0.83)

        self.at("one process removes")
        self.play(x_signal(-2.27, 4.17, 0.42), run_time=0.83)
        self.play(FadeIn(pruning), Uncreate(branch),
                  FadeOut(side_node, shift=UP * 0.47, scale=0.35), run_time=1.85)
        self.at("active circuits")
        self.play(x_signal(-2.27, 4.17, 0.42),
                  cells[1][0].animate.set_fill(TEAL_INK), run_time=1.30)
        self.play(cells[1][0].animate.set_fill(TEAL), run_time=0.54)

        self.at("another process", lead=0.12)
        self.play(FadeOut(pruning), FadeOut(cells), ReplacementTransform(path, fiber), run_time=0.40)
        self.play(x_signal(-3.1, 5.02, 0.28), run_time=0.90)

        self.at("myelination", lead=0.10)
        self.play(LaggedStart(*[FadeIn(s, shift=DOWN * 0.56) for s in sleeves],
                              lag_ratio=0.27), run_time=1.92)
        self.at("fatty insulation")
        self.play(FadeIn(myelin), run_time=0.67)

        self.at("electrical signals travel")
        self.play(x_signal(-3.1, 5.02, 0.28), run_time=0.65)
        self.finish()


def prefrontal_patch():
    return outline([
        (2.05, 0.68), (2.42, 1.41), (3.13, 1.64), (4.00, 1.49),
        (4.50, 0.86), (4.47, 0.22), (3.94, -0.35), (3.01, -0.66), (2.40, -0.27),
    ], "#9ACFC5", "#629C94", 2).set_z_index(0.2)


PREFRONTAL_TINT = "#529A8D"

def model_card():
    reward = VGroup(
        paper(3.8, 0.80, -0.78, 1.41, GOLD, corner=0.09),
        words("Reward sensitivity", -0.78, 1.41, 30, INK),
    )
    root = point(2.52, 0.42)
    ends = [point(3.09, 1.04), point(3.63, 0.91), point(4.15, 0.64),
            point(3.91, 0.15), point(3.42, -0.28), point(3.12, -0.50)]
    network = VGroup(*[
        VGroup(Line(root, end, stroke_width=12, color=TEAL_INK), Dot(end, radius=0.17, color=TEAL_INK))
        for end in ends
    ], Dot(root, radius=0.165, color=TEAL_INK)).set_z_index(0.3)
    header = words("Developmental model", CARD_X, 2.55, 36)
    front_label = place_label(T("Prefrontal cortex", 30, PAPER, weight=SEMIBOLD), network,
                              dirs=(DOWN,), buff=0.96)
    region = VGroup(paper(front_label.width + 0.49, 0.76, front_label.get_x(),
                          front_label.get_y(), TEAL_INK), front_label)
    def ability(label):
        return VGroup(paper(3.95, 0.76, -1.67, -1.80, TEAL_INK),
                      words(label, -1.67, -1.80, 29, PAPER))

    controls = ability("Impulse control")
    planning = ability("Planning ahead")
    return header, reward, network, region, controls, planning


class S03RewardAndControl(SpokenScene):
    def construct(self):
        strip, _, _ = height_strip()
        fiber, sleeves = wrapped_fiber()
        myelin = words("Myelination", CARD_X, -1.47, 41, TEAL_INK)
        header, reward, network, region, controls, planning = model_card()
        silhouette = brain()
        self.add(pinboard(), strip, backing(), card_clips(), fiber, sleeves, myelin)

        self.at("that remodeling")
        self.play(FadeOut(VGroup(fiber, sleeves, myelin), shift=DOWN * 0.38), run_time=0.65)
        self.play(FadeIn(silhouette, shift=UP * 0.49), run_time=1.25)

        self.at("models suggest")
        self.play(FadeIn(header), run_time=0.46)
        self.at("sensitivity to rewards")
        self.play(FadeIn(reward[0], shift=UP * 0.66), run_time=0.90)
        self.play(FadeIn(reward[1]), run_time=0.55)

        self.at("brain networks")
        self.play(LaggedStart(*[Create(piece) for piece in network[:3]], lag_ratio=0.35),
                  GrowFromCenter(network[-1]), run_time=1.64)
        self.at("still maturing", lead=0.68)
        self.play(FadeIn(controls), Create(network[3]), run_time=1.30)

        self.at("those networks")
        self.play(Create(network[4]), run_time=1.35)
        self.at("planning ahead")
        self.play(swap(controls, planning, run_time=0.76))

        self.at("prefrontal cortex", lead=0.60)
        patch = prefrontal_patch()
        self.play(FadeIn(region), FadeIn(patch), run_time=0.90)
        self.at("where remodeling")
        self.play(Create(network[5]), patch.animate.set_fill(PREFRONTAL_TINT), run_time=2.42)
        self.finish()


def survey_card():
    check_box = RoundedRectangle(width=1.42, height=1.42, corner_radius=0.17,
                                 stroke_width=5, color=INK).move_to(point(-1.10, 0.52))
    check = VMobject(color=TEAL_INK, stroke_width=10).set_points_as_corners([
        point(-1.53, 0.47), point(-1.19, 0.16), point(-0.64, 0.90),
    ])
    task = VGroup(
        paper(1.74, 1.46, 2.57, 0.52, PAPER_BACK),
        *[Line(point(2.12, y), point(3.04, y), color=PENCIL, stroke_width=5)
          for y in (0.86, 0.52, 0.18)],
    )
    sheet = paper(5.79, 2.75, 0.73, 0.53, PAPER_BACK)
    return VGroup(sheet, check_box, task), check


def behavior_leaves():
    gold_leaf = paper(4.53, 3.92, -1.52, 0.38, "#EAC978")
    teal_leaf = paper(4.53, 3.92, 3.36, 0.38, "#A2D4CE")
    labels = VGroup(words("Sensation seeking", -1.52, 1.52, 34, GOLD_INK),
                    words("Self-regulation", 3.36, 1.52, 34, TEAL_INK))
    thrill = Polygon(
        point(-1.22, 1.0), point(-2.18, -0.14), point(-1.59, -0.14),
        point(-1.82, -1.07), point(-0.83, 0.17), point(-1.41, 0.17),
        stroke_width=0, fill_color=GOLD_INK, fill_opacity=1,
    )
    pause = VGroup(*[paper(0.17, 0.86, x, -0.12, TEAL_INK, corner=0.04)
                     for x in (2.10, 2.48)])
    plan = VGroup(*[
        VGroup(Dot(point(3.21, y), radius=0.069, color=TEAL_INK),
               Line(point(3.45, y), point(4.46, y), color=TEAL_INK, stroke_width=5))
        for y in (0.35, -0.12, -0.59)
    ])
    return gold_leaf, teal_leaf, labels, thrill, pause, plan


class S04MeasuringBehavior(SpokenScene):
    def construct(self):
        strip, _, _ = height_strip(dimmed=True)
        header, reward, network, region, _, planning = model_card()
        previous = VGroup(brain(), header, reward, network, region, planning,
                          prefrontal_patch().set_fill(PREFRONTAL_TINT))
        survey, check = survey_card()
        survey.shift(LEFT * 1.74)
        check.shift(LEFT * 1.74)
        country = VGroup(paper(3.97, 0.84, CARD_X, -1.66, INK),
                         words("11 countries", CARD_X, -1.66, 37, PAPER))
        ages = age_ticks(AGE_MIN, AGE_MAX)
        sample = paper(0.40, 0.50, age_position(AGE_MIN), RAIL_Y + 0.21, PAPER)
        gold, teal, names, thrill, pause, plan = behavior_leaves()
        self.add(pinboard(), strip, backing(), previous, card_clips())

        self.at("how does that timing")
        self.play(FadeOut(previous), run_time=0.61)
        self.play(FadeIn(survey, shift=RIGHT * 0.42), run_time=1.33)

        self.at("researchers tested")
        self.play(FadeIn(ages), FadeIn(sample), Create(check), run_time=0.69)
        self.at("10 to 30")
        self.play(sample.animate.move_to(point(age_position(AGE_MAX), RAIL_Y + 0.21)),
                  survey.animate.shift(RIGHT * 3.48), check.animate.shift(RIGHT * 3.48),
                  run_time=2.30, rate_func=linear)

        self.at("11 countries")
        self.play(FadeIn(country, shift=UP * 0.25), FadeOut(sample), run_time=0.77)

        self.at("they measured")
        self.play(FadeOut(VGroup(survey, check, country)), run_time=0.44)
        self.play(FadeIn(gold, shift=RIGHT * 0.54), run_time=0.64)
        self.play(FadeIn(names[0]), run_time=0.53)
        self.at("chasing new thrills")
        self.play(DrawBorderThenFill(thrill), run_time=0.83)

        self.at("and self regulation")
        self.play(FadeIn(teal, shift=LEFT * 0.51), run_time=0.62)
        self.play(FadeIn(names[1]), run_time=0.52)
        self.at("control impulses")
        self.play(FadeIn(pause, shift=UP * 0.19), run_time=0.62)
        self.at("plan ahead")
        self.play(LaggedStart(*[FadeIn(item, shift=RIGHT * 0.17) for item in plan],
                              lag_ratio=0.4), run_time=0.77)
        self.finish()


def age_pattern_card():
    """Relative shapes use the lesson's reported peak and plateau ages.

    Easing is illustrative geometry. Each ribbon has its own plotting area
    and there is no common ordinate or numerical score.
    """
    x0, x1 = age_position(AGE_MIN), age_position(AGE_MAX)
    gold_lane = Plot((x0, x1, 0.55, 1.60), (AGE_MIN, AGE_MAX), (0, 1))
    teal_lane = Plot((x0, x1, -1.96, -0.76), (AGE_MIN, AGE_MAX), (0, 1))

    def seeking(age):
        span = PEAK_AGE - AGE_MIN if age < PEAK_AGE else AGE_MAX - PEAK_AGE
        return 1 - 0.79 * ((age - PEAK_AGE) / span) ** 2

    def regulation(age):
        progress = min(1.0, (age - AGE_MIN) / (PLATEAU_START - AGE_MIN))
        return 0.15 + 0.82 * (1 - (1 - progress) ** 2)

    rise = gold_lane.curve(seeking, x1=PEAK_AGE, color=GOLD, width=18).set_z_index(0.2)
    dip = gold_lane.curve(seeking, x0=PEAK_AGE, color=GOLD, width=18).set_z_index(0.2)
    control = teal_lane.curve(regulation, color=TEAL, width=18).set_z_index(0.2)
    headline = words("Combined age-group averages", CARD_X, 2.57, 37)
    gold_label = words("Sensation seeking", -1.89, 1.93, 30, GOLD_INK)
    teal_label = words("Self-regulation", -2.02, -0.02, 30, TEAL_INK)
    peak_x = age_position(PEAK_AGE)
    peak = VGroup(
        Dot(gold_lane.pt(PEAK_AGE, seeking(PEAK_AGE)), radius=0.10, color=GOLD_INK),
        words("Around 19", peak_x + 1.69, 1.93, 29, GOLD_INK),
    ).set_z_index(1)
    lo, hi = age_position(PLATEAU_START), age_position(PLATEAU_END)
    plateau = VGroup(
        Line(point(lo, -1.13), point(hi, -1.13), color=TEAL_INK, stroke_width=2.5),
        *[Line(point(x, -1.22), point(x, -1.04), color=TEAL_INK, stroke_width=2.5)
          for x in (lo, hi)],
        words("23 to 26", (lo + hi) / 2, -1.66, 30, TEAL_INK),
    )
    country_heading = words("Patterns across countries", CARD_X, 2.57, 37)
    countries = VGroup()
    # Variations around the schematic means, including a flat self-regulation
    # trace for the samples in which the study found no systematic age trend.
    for lane, mean, color, variants in (
        (gold_lane, seeking, GOLD_INK, ((0.93, 0.12), (0.90, -0.13), (0.66, -0.27))),
        (teal_lane, regulation, TEAL_INK, ((0.95, 0.23), (0.85, -0.12), (0.0, 0.37))),
    ):
        for scale, offset in variants:
            trace = lane.curve(lambda age: scale * mean(age), color=color, width=5, opacity=0.48)
            countries.add(trace.shift(UP * offset).set_z_index(0.1))
    return headline, gold_label, teal_label, rise, dip, control, peak, plateau, country_heading, countries


def age_groups():
    """Separate paper records at the same horizontal positions in both lanes."""
    gold = VGroup()
    teal = VGroup()
    for x in np.linspace(age_position(AGE_MIN) + 0.17, age_position(AGE_MAX) - 0.17, 7):
        for group, y, color, dark in ((gold, 0.99, "#EAC978", GOLD_INK),
                                      (teal, -1.38, "#A2D4CE", TEAL_INK)):
            slip = paper(0.74, 1.12, x, y, color)
            person = VGroup(Dot(point(x, y + 0.19), radius=0.12, color=dark),
                            paper(0.34, 0.30, x, y - 0.13, dark))
            group.add(VGroup(slip, person))
    return gold, teal


class S05AgePatterns(SpokenScene):
    def construct(self):
        strip, _, _ = height_strip(dimmed=True)
        gold, teal, labels, thrill, pause, plan = behavior_leaves()
        (headline, gold_label, teal_label, rise, dip, control, peak, plateau,
         country_heading, countries) = age_pattern_card()
        gold_groups, teal_groups = age_groups()
        self.add(pinboard(), strip, backing(), age_ticks(AGE_MIN, AGE_MAX),
                 gold, teal, labels, thrill, pause, plan, card_clips())

        self.at("across the samples")
        self.play(FadeOut(VGroup(labels, thrill, pause, plan)), FadeIn(headline), run_time=0.59)
        self.play(gold.animate.stretch_to_fit_height(0.47).set_y(0.84),
                  teal.animate.stretch_to_fit_height(0.47).set_y(-1.27), run_time=1.02)

        self.at("sensation seeking", lead=0.39)
        self.play(FadeOut(gold), FadeIn(gold_label), Create(rise), run_time=1.65)
        self.at("around 19")
        self.play(FadeIn(peak), Create(dip), run_time=1.38)

        self.at("self regulation")
        self.play(FadeIn(teal_label), FadeOut(teal), run_time=0.40)
        self.play(Create(control), run_time=2.29)
        self.at("23 and 26", lead=0.32)
        self.play(FadeIn(plateau), run_time=1.0)

        self.at("was tested once", lead=0.44)
        self.play(FadeOut(VGroup(peak, plateau, rise, dip, control)), run_time=0.43)
        self.play(LaggedStart(*[FadeIn(group, shift=UP * 0.18) for group in gold_groups],
                              lag_ratio=0.32), run_time=2.30)
        self.at("across age groups")
        self.play(LaggedStart(*[FadeIn(group, shift=UP * 0.18) for group in teal_groups],
                              lag_ratio=0.34), run_time=2.13)

        self.at("patterns were largely", lead=0.60)
        self.play(FadeOut(VGroup(gold_groups, teal_groups)),
                  swap(headline, country_heading, run_time=0.53), run_time=0.53)
        pairs = zip(countries[:3], countries[3:])
        self.play(FadeIn(VGroup(rise, dip, control)),
                  LaggedStart(*[AnimationGroup(Create(gold), Create(teal)) for gold, teal in pairs],
                              lag_ratio=0.54), run_time=2.94)
        self.finish()


def club_slip(x=-1.46, y=-0.56, height=1.11):
    slip = paper(3.11, height, x, y, VIOLET)
    return VGroup(slip, words("School club", x, y, 33, INK))


def role_book():
    left = paper(4.61, 3.92, -1.53, 0.07, VIOLET_PAPER)
    right = paper(4.61, 3.92, 3.37, 0.07, VIOLET_PAPER)
    left_name = words("Explore roles", -1.53, 1.20, 35, VIOLET_INK)
    right_name = words("Make commitments", 3.37, 1.20, 30, VIOLET_INK)
    heading = words("Identity formation", CARD_X, 2.57, 37)
    slot = paper(3.04, 1.03, 3.37, -0.56, "#C5A6E3")
    return left, right, left_name, right_name, heading, slot


class S06Identity(SpokenScene):
    def construct(self):
        strip, _, _ = height_strip(dimmed=True)
        ages = age_ticks(AGE_MIN, AGE_MAX)
        left, right, left_name, right_name, heading, slot = role_book()
        club = club_slip()
        hand_in = hand().scale(0.85).move_to(point(-3.26, -0.71))
        (_, gold_label, teal_label, rise, dip, control, _, _, country_heading, countries) = age_pattern_card()
        previous = VGroup(country_heading, gold_label, teal_label, rise, dip, control, countries)
        schedule_heading = words("Different schedules", CARD_X, 2.57, 37)
        schedule = VGroup()
        for label, y, start, end, tint, ink in (
            ("Brain", 1.18, -1.48, 3.76, "#A2D4CE", TEAL_INK),
            ("Behavior", 0.12, -0.86, 2.65, "#EAC978", GOLD_INK),
            ("Roles", -0.94, -0.15, 4.93, VIOLET, VIOLET_INK),
        ):
            bar = paper(end - start, 0.51, (start + end) / 2, y, tint)
            name = words(label, -2.67, y, 33, ink)
            schedule.add(VGroup(bar, name))
        self.add(pinboard(), strip, backing(), ages, card_clips(), previous)

        self.at("different parts of development")
        self.play(FadeOut(previous), FadeOut(ages), run_time=0.48)
        self.play(FadeIn(schedule_heading, run_time=0.44),
                  LaggedStart(*[
                      AnimationGroup(GrowFromEdge(bar, LEFT), FadeIn(name, run_time=0.36))
                      for bar, name in schedule[:2]
                  ], lag_ratio=0.32, run_time=1.36))

        self.at("the roles people try")
        role_bar, role_name = schedule[2]
        self.play(GrowFromEdge(role_bar, LEFT), FadeIn(role_name), run_time=1.32)

        self.at("exploring what matters", lead=0.44)
        self.play(FadeOut(VGroup(*schedule[:2], role_name, schedule_heading)), run_time=0.46)
        self.play(ReplacementTransform(role_bar, left), run_time=0.78)
        self.play(FadeIn(left_name), run_time=0.52)
        self.at("committing to choices")
        self.play(FadeIn(VGroup(right, slot), shift=LEFT * 0.44), run_time=0.85)
        self.play(FadeIn(right_name), run_time=0.56)
        self.at("identity formation")
        self.play(FadeIn(heading), run_time=0.80)

        self.at("a school club")
        self.play(FadeIn(club[0], shift=RIGHT * 0.61),
                  FadeIn(hand_in, shift=RIGHT * 0.61), run_time=0.85)
        self.play(FadeOut(hand_in, shift=LEFT * 0.59), FadeIn(club[1]), run_time=1.12)
        self.finish()


QUESTION = "Same action, same reason?"
def predict_question():
    return question_card(QUESTION, y=2.47, color=INK, size=43).set_x(CARD_X)


def report_slips():
    reports = VGroup()
    flaps = VGroup()
    for x in (-1.52, 3.36):
        face = paper(4.27, 1.83, x, 0.64, VIOLET_PAPER)
        label = words("Reported cheating", x, 0.72, 33, VIOLET_INK)
        reports.add(VGroup(face, label))
        flaps.add(VGroup(
            paper(4.27, 1.15, x, -0.90, "#CBADE6"),
            Polygon(point(x + 1.53, -1.47), point(x + 2.13, -1.47), point(x + 2.13, -0.98),
                    fill_color=VIOLET_PAPER, fill_opacity=1, stroke_width=0),
        ))
    return reports, flaps


class S07Predict(SpokenScene):
    def construct(self):
        strip, _, _ = height_strip(dimmed=True)
        leaves = VGroup(*role_book())
        club = club_slip()
        assignment = VGroup(
            paper(3.60, 2.52, CARD_X, 0.28, VIOLET_PAPER),
            *[Line(point(-0.10, y), point(1.92, y), stroke_width=4, color=VIOLET_INK)
              for y in (-0.25, 0.27, 0.79)],
        )
        reports, flaps = report_slips()
        left_hand = hand().scale(0.75).move_to(point(-3.66, 0.34))
        right_hand = hand().scale(0.75).flip(UP).move_to(point(5.53, 0.34))
        q = predict_question()
        self.add(pinboard(), strip, backing(), leaves, club, card_clips())

        self.at("as roles change")
        self.play(FadeOut(leaves, shift=DOWN * 0.24), FadeOut(club[1]), run_time=0.78)
        self.at("face choices")
        self.play(ReplacementTransform(club[0], assignment), run_time=1.55)

        self.at("two students")
        self.play(FadeOut(assignment), run_time=0.33)
        self.play(FadeIn(reports[0][0], shift=RIGHT * 0.52),
                  FadeIn(left_hand, shift=RIGHT * 0.52), run_time=0.67)
        self.play(FadeOut(left_hand, shift=LEFT * 0.68), FadeIn(reports[0][1]),
                  FadeIn(reports[1][0], shift=LEFT * 0.52),
                  FadeIn(right_hand, shift=LEFT * 0.52), run_time=0.72)
        self.play(FadeOut(right_hand, shift=RIGHT * 0.68), FadeIn(reports[1][1]), run_time=0.64)

        self.at("hear neither student")
        self.play(LaggedStart(*[FadeIn(flap, shift=UP * 0.29) for flap in flaps],
                              lag_ratio=0.28), run_time=1.51)

        self.at("can you tell whether")
        self.play(Write(q.question, stroke_color=INK), run_time=3.29)
        self.finish()


class S08PredictPause(Scene):
    def construct(self):
        strip, _, _ = height_strip(dimmed=True)
        reports, flaps = report_slips()
        self.add(pinboard(), strip, backing(), card_clips(), reports, flaps,
                 predict_question())
        self.wait(float(os.environ["KX_DURATION"]))


def reason_levels():
    step_data = [
        (-1.33, -1.31, "Personal consequences"),
        (0.84, 0.12, "Shared rules"),
        (2.98, 1.55, "Broader ethical principles"),
    ]
    return VGroup(*[
        VGroup(paper(5.25, 1.19, x, y, VIOLET_PAPER),
               words(label, x, y, 28, VIOLET_INK))
        for x, y, label in step_data
    ])


def model_label():
    return words("Moral reasoning model", CARD_X, 2.61, 34)


class S09MoralReasoning(SpokenScene):
    def construct(self):
        strip, _, _ = height_strip(dimmed=True)
        reports, flaps = report_slips()
        q = predict_question()
        reasons = VGroup(words("Avoid trouble", -1.52, -0.90, 33, VIOLET_INK),
                         words("Follow a shared rule", 3.36, -0.90, 29, VIOLET_INK))
        notes = VGroup(*[paper(4.27, 1.15, x, -0.90, "#E7D3F5") for x in (-1.52, 3.36)])
        heading = words("Moral reasoning", CARD_X, 2.47, 43)
        steps = reason_levels()
        human_rights = VGroup(paper(3.52, 1.02, 3.84, -1.17, VIOLET),
                              words("Human rights", 3.84, -1.17, 34, INK))
        self.add(pinboard(), strip, backing(), card_clips(), reports, flaps, q)

        self.at("the action alone")
        self.play(FadeOut(q.question, shift=UP * 0.25), run_time=0.41)
        for flap, note, reason in zip(flaps, notes, reasons):
            self.play(flap.animate.stretch(0.08, 1, about_edge=UP), run_time=0.38)
            self.remove(flap)
            self.play(FadeIn(note, shift=UP * 0.23), run_time=0.40)
            self.play(FadeIn(reason), run_time=0.30)

        self.at("moral reasoning")
        self.play(FadeIn(heading), run_time=0.78)
        self.at("justify choices")
        self.play(notes[0].animate.set_fill("#D9BBEF"), run_time=1.02)
        self.play(notes[1].animate.set_fill("#D9BBEF"), run_time=1.02)

        self.at("one model sorts")
        self.play(swap(heading, model_label(), run_time=0.81),
                  FadeOut(VGroup(reports, reasons), shift=UP * 0.30), run_time=0.81)
        self.play(notes[0].animate.move_to(point(-2.0, -1.31)),
                  notes[1].animate.move_to(point(2.65, 0.12)), run_time=1.20)

        self.at("personal consequences", lead=0.55)
        self.play(ReplacementTransform(notes[0], steps[0][0]), run_time=0.52)
        self.play(FadeIn(steps[0][1]), run_time=0.50)
        self.at("shared rules", lead=0.46)
        self.play(ReplacementTransform(notes[1], steps[1][0]), run_time=0.50)
        self.play(FadeIn(steps[1][1]), run_time=0.49)
        self.at("broader ethical")
        self.play(FadeIn(steps[2][0], shift=UP * 0.49), run_time=0.65)
        self.play(FadeIn(steps[2][1]), run_time=0.56)

        self.at("a broader principle")
        link = Arrow(point(4.52, 0.87), point(4.52, -0.54), buff=0,
                     color=VIOLET_INK, stroke_width=4, max_tip_length_to_length_ratio=0.20)
        self.play(GrowArrow(link), run_time=0.86)
        self.at("like human rights")
        self.play(FadeIn(human_rights, shift=DOWN * 0.13), run_time=0.72)
        self.at("beyond one group's", lead=-0.66)
        self.play(FadeOut(human_rights, shift=RIGHT * 0.48), FadeOut(link), run_time=0.75)
        self.finish()


def review_folder():
    left = paper(4.96, 4.63, -1.17, 0.19, "#EBD8BD")
    right = paper(4.03, 4.63, 3.47, 0.19, "#F8EFD9")
    return VGroup(left, right)


class S10Culture(SpokenScene):
    def construct(self):
        strip, _, _ = height_strip(dimmed=True)
        steps = reason_levels()
        heading = words("Review across cultures", CARD_X, 2.61, 34).set_z_index(1)
        folder = review_folder().set_z_index(0.1)
        steps.set_z_index(1)
        shared = words("Widely observed shift", -0.91, -0.36, 29, VIOLET_INK).set_z_index(1)
        shift_arrow = Arrow(point(-3.13, -0.67), point(-3.13, -0.08), buff=0,
                            color=VIOLET_INK, stroke_width=4).set_z_index(1)
        broad_x, broad_y = folder[1].get_x(), -0.30
        broad = VGroup(
            paper(3.76, 1.56, broad_x, broad_y, VIOLET_INK),
            words("Mostly urbanized,\nindustrialized\nsettings", broad_x, broad_y, 30, PAPER),
        ).set_z_index(1)
        rare = words("Rare overall", 3.49, -1.89, 30, VIOLET_INK).set_z_index(1)
        self.add(pinboard(), strip, backing(), card_clips(), steps, heading)

        self.at("do people use")
        self.play(FadeIn(folder[0], shift=RIGHT * 0.37), run_time=1.26)
        self.play(FadeIn(folder[1], shift=LEFT * 0.37), run_time=1.26)

        self.at("in a review")
        lower = steps[0].copy().move_to(point(-1.46, -1.33))
        middle = steps[1].copy().set_x(-1.60)
        lower[0].stretch_to_fit_width(4.59)
        middle[0].stretch_to_fit_width(3.36)
        self.play(Transform(steps[0], lower), Transform(steps[1], middle), run_time=1.26)
        # Lift Shared rules only once it has cleared the broader-principles tab.
        self.play(steps[1].animate.set_y(0.59), run_time=0.89)

        self.at("the shift from")
        self.play(FadeIn(shared), run_time=0.65)
        self.at("personal consequences")
        self.play(steps[0][0].animate.set_fill("#CEB2E8"),
                  GrowArrow(shift_arrow, rate_func=linear), run_time=1.55)
        self.at("to shared rules")
        self.play(steps[1][0].animate.set_fill("#C3A1E4"), run_time=1.05)

        self.at("model's broadest level")
        upper = steps[2].copy().move_to(point(3.31, 1.44))
        upper[0].stretch_to_fit_width(4.92)
        self.play(Transform(steps[2], upper), run_time=1.39)
        self.at("rare overall")
        self.play(FadeIn(rare), run_time=0.88)
        self.at("appeared mostly in")
        self.play(FadeIn(broad[0], shift=DOWN * 0.16), run_time=0.87)
        self.play(FadeIn(broad[1]), run_time=0.62)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        strip, _, _ = height_strip(dimmed=True)
        restored_strip, _, _ = height_strip()
        silhouette = brain()
        outer, inner = tissue_map(1)
        _, revised = tissue_map(2)
        role_y = -1.87
        community_x = 3.66
        new_club = club_slip(x=-1.89, y=role_y, height=0.62)
        expanded = paper(3.79, 0.62, community_x, role_y, VIOLET)
        community = words("Community role", community_x, role_y, 32, INK)
        commitments = VGroup(paper(4.06, 0.62, community_x, role_y, VIOLET_PAPER),
                             words("Make commitments", community_x, role_y, 28, VIOLET_INK))
        choices = VGroup(paper(4.02, 0.62, -1.83, role_y, VIOLET_PAPER),
                         words("Explore roles", -1.83, role_y, 32, VIOLET_INK))
        # Reserve the lower edge of the card for the roles. The brain uses its
        # same silhouette and registration as the opening scene.
        self.add(pinboard(), strip, backing(), silhouette, outer, inner, card_clips())

        self.at("the height mark")
        self.play(Transform(strip, restored_strip), run_time=0.69)
        self.at("brain keeps remodeling")
        self.play(Transform(inner, revised), run_time=1.65)

        self.at("new roles bring")
        self.play(FadeIn(new_club[0]), run_time=0.80)
        self.at("student trying")
        self.play(FadeIn(new_club[1]), run_time=0.65)

        self.at("can become an adult", lead=0.42)
        self.play(FadeOut(new_club[1]), run_time=0.29)
        # Fold the slip to travel beneath the brain outline along the rail.
        self.play(new_club[0].animate.stretch_to_fit_height(0.20).set_y(-2.08), run_time=0.32)
        self.play(new_club[0].animate.set_x(community_x), run_time=0.87)
        self.play(ReplacementTransform(new_club[0], expanded), run_time=0.52)
        self.at("contributing", lead=0)
        self.play(FadeIn(community), run_time=0.58)

        self.at("no birthday automatically")
        self.play(FadeOut(community), run_time=0.34)
        self.play(ReplacementTransform(expanded, commitments[0]), run_time=0.89)
        self.play(FadeIn(commitments[1]), run_time=0.46)
        self.at("deciding what matters")
        self.play(FadeIn(choices[0]), run_time=0.90)
        self.play(FadeIn(choices[1]), run_time=0.48)
        self.finish()


class S12End(EndCard):
    LINE = "Brain and social development follow different timetables."
