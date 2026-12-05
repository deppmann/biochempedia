"""How Evidence Guides Care, staged as an overhead clinic desk.

Color map from the paired film brief and the shared palette: BLUE active care,
PURPLE comparison, TEAL participants, GOLD evidence and scores, GREY structure,
TEXT labels. RED signals harm. The score strip uses the lesson's 0–30 scale.
"""

import os

from bp_parts import *
from bp_style import EndCard as _StandardEndCard


PURPLE = "#A888E0"
DESK, DESK_EDGE = "#171E2A", "#344257"
BLUE_PAPER = "#254557"
FOCUSED_BLUE = "#355C6C"
PURPLE_PAPER = "#3A2C52"
TEAL_PAPER = "#245155"
GOLD_PAPER = "#5C482D"
NEUTRAL_PAPER = "#344256"
SKIN, HAIR, TABLE = "#E2B494", "#292439", "#536780"
COLORS = {BLUE: BLUE_PAPER, PURPLE: PURPLE_PAPER, TEAL: TEAL_PAPER, GOLD: GOLD_PAPER}
LESSON_TITLE = "Evidence-Based Therapies and Biomedical Treatments"
QUESTION = "What goes with therapy?"
START, FINISH, SPREAD = 19.4, 7.4, 6.0
DROP = START - FINISH
GROUPS = ("CBT", "Sertraline", "CBT and\nsertraline", "Pill placebo")
LANES = (-4.55, -1.55, 1.45, 4.45)


def point(x, y):
    return np.array([x, y, 0.0])


def label(text, x, y, size=34, color=TEXT, width=11):
    return fit_text(text, max_w=width, size=size, color=color, min_size=28,
                    max_lines=2, weight=MEDIUM).move_to(point(x, y))


def paper(x, y, w, h, color=BLUE, fill=None, radius=0.20):
    return RoundedRectangle(width=w, height=h, corner_radius=radius,
                            stroke_color=color, stroke_width=2.4,
                            fill_color=fill or COLORS.get(color, NEUTRAL_PAPER),
                            fill_opacity=1).move_to(point(x, y))


def desk():
    """The same overhead desk and palette as How We Test Therapy."""
    return paper(0, 0, 13.22, 7.14, DESK_EDGE, fill=DESK, radius=0.28).set_stroke(width=2)


def schematic():
    return scope_tag(size=28, color=TEXT).move_to(point(5.46, -3.18))


def folder(x=0, y=-0.08, w=10.9, h=5.4, color=BLUE):
    # The tab and pocket are part of the folder silhouette, with no text behind a seam.
    tab = paper(x - w / 2 + 0.91, y + h / 2 - 0.03, 1.46, 0.52, color, radius=0.12)
    front = paper(x, y, w, h, color)
    return VGroup(tab, front)


def badge(text, x, y, color=BLUE, size=30):
    return boxed_label(text, color=color, size=size, min_size=28,
                       pad=0.27, fill_opacity=0.18).move_to(point(x, y))


def participant(x, y, scale=1):
    card = paper(0, 0, 1.50, 1.83, TEAL, radius=0.17)
    # The overhead portrait uses the same clothing, seat, and face palette as the paired film.
    seat = paper(0.0, 0.10, 1.18, 0.83, NEUTRAL_PAPER, fill=NEUTRAL_PAPER, radius=0.22)
    seat.set_stroke(width=0)
    torso = Ellipse(width=1.34, height=0.91, stroke_width=0,
                    fill_color=TEAL, fill_opacity=1).move_to(point(0, -0.10))
    arms = VGroup(*(VMobject(stroke_color=TEAL, stroke_width=7).set_points_as_corners(
        [point(side * 0.49, -0.09), point(side * 0.54, -0.40), point(side * 0.39, -0.61)])
        for side in (-1, 1)))
    hands = VGroup(*(Dot(point(side * 0.39, -0.61), radius=0.105, color=SKIN) for side in (-1, 1)))
    hair = Dot(point(0, 0.25), radius=0.35, color=HAIR, stroke_width=0)
    face = Dot(point(0, 0.16), radius=0.275, color=SKIN, stroke_width=0)
    fringe = Arc(radius=0.27, start_angle=0.22, angle=2.42, arc_center=point(0, 0.22),
                 color=HAIR, stroke_width=7)
    portrait = VGroup(seat, torso, arms, hands, hair, face, fringe).scale(0.79)
    return VGroup(card, portrait).scale(scale).move_to(point(x, y))


def pill(x, y, scale=1, color=TEXT):
    outer = RoundedRectangle(width=1.22, height=0.48, corner_radius=0.23,
                             stroke_width=0, fill_color=color, fill_opacity=1)
    seam = Line(DOWN * 0.23, UP * 0.23, color=TABLE, stroke_width=2.5)
    return VGroup(outer, seam).rotate(-0.24).scale(scale).move_to(point(x, y))


def therapy(x, y, scale=1):
    box = RoundedRectangle(width=1.06, height=0.68, corner_radius=0.17,
                           stroke_color=BLUE, stroke_width=3.0, fill_color=BLUE, fill_opacity=0.16)
    tail = VMobject(stroke_color=BLUE, stroke_width=3.0).set_points_as_corners(
        [point(-0.32, -0.33), point(-0.32, -0.52), point(-0.10, -0.33)])
    dots = VGroup(*(Dot(point(dx, 0), radius=0.042, color=BLUE) for dx in (-0.24, 0, 0.24)))
    return VGroup(box, tail, dots).scale(scale).move_to(point(x, y))


def calendar(x, y, scale=1):
    sheet = paper(0, 0, 1.95, 1.65, BLUE)
    rule = Line(point(-0.96, 0.36), point(0.96, 0.36), color=BLUE, stroke_width=2.5)
    rings = VGroup(*(Line(point(dx, 0.66), point(dx, 0.97), color=TEXT, stroke_width=4)
                     for dx in (-0.48, 0.48)))
    cells = VGroup(*(Square(side_length=0.17, color=BLUE, stroke_width=0, fill_opacity=0.62)
                     .move_to(point(dx, dy)) for dy in (-0.35, 0.04) for dx in (-0.53, 0, 0.53)))
    return VGroup(sheet, rule, rings, cells).scale(scale).move_to(point(x, y))


def stomach(x, y):
    m = VMobject(stroke_color=BLUE, stroke_width=4, fill_color=BLUE, fill_opacity=0.20)
    m.start_new_path(point(0.04, 0.96))
    m.add_cubic_bezier_curve_to(point(-0.36, 0.48), point(0.46, 0.52), point(0.42, 0.06))
    m.add_cubic_bezier_curve_to(point(1.10, 0.25), point(1.28, -0.65), point(0.48, -0.74))
    m.add_cubic_bezier_curve_to(point(-0.12, -1.13), point(-0.23, -0.49), point(-0.82, -0.74))
    m.add_cubic_bezier_curve_to(point(-0.67, -0.33), point(-0.38, -0.46), point(-0.19, -0.37))
    m.add_cubic_bezier_curve_to(point(0.23, -0.22), point(-0.48, 0.32), point(-0.26, 0.96))
    m.close_path()
    return m.move_to(point(x, y))


def test_tube(x, y):
    glass = RoundedRectangle(width=0.67, height=1.75, corner_radius=0.23, color=TEXT, stroke_width=3)
    blood = paper(0, -0.33, 0.50, 0.81, RED, fill="#88423E", radius=0.15).set_stroke(width=0)
    cap = paper(0, 0.74, 0.83, 0.32, BLUE, radius=0.09)
    return VGroup(glass, blood, cap).move_to(point(x, y))


def head_profile(x, y):
    silhouette = VMobject(stroke_color=TEAL, stroke_width=3.2, fill_color=TEAL, fill_opacity=0.58)
    silhouette.start_new_path(point(-0.82, -1.36))
    silhouette.add_cubic_bezier_curve_to(point(-0.45, -0.72), point(-1.18, -0.25), point(-1.03, 0.51))
    silhouette.add_cubic_bezier_curve_to(point(-0.89, 1.51), point(0.73, 1.63), point(1.03, 0.62))
    silhouette.add_points_as_corners([point(1.00, 0.28), point(1.30, -0.20), point(1.02, -0.32),
                                      point(0.99, -0.80), point(0.42, -0.87), point(0.35, -1.36)])
    silhouette.close_path()
    return silhouette.shift(point(x, y))


def icon_memory(x, y):
    return VGroup(paper(x, y, 1.33, 1.65, BLUE),
                  *(Line(point(x - 0.38, y + dy), point(x + 0.38, y + dy), color=BLUE, stroke_width=3)
                    for dy in (-0.36, 0, 0.36)))


def prescription():
    card = paper(0, -0.36, 7.6, 3.55, BLUE)
    mark = pill(-2.25, -0.44, 1.33, BLUE)
    rule = VGroup(*(Line(point(-0.80, dy), point(2.53, dy), color=BLUE, stroke_width=3.0,
                         stroke_opacity=0.70) for dy in (-0.90, -0.41)))
    return VGroup(card, mark, rule)


def hook_folders():
    return folder(0.73, -0.02, 10.68, 5.64, PURPLE), folder(-0.42, -0.16, 10.28, 5.22)


def hook_strip():
    plate = paper(0, 0.25, 8.60, 1.77, GOLD)
    rail = Line(point(-3.71, 0.27), point(3.71, 0.27), color=GOLD, stroke_width=4)
    ticks = VGroup(*(Line(point(x, 0.15), point(x, 0.39), color=GOLD, stroke_width=2)
                     for x in np.linspace(-3.71, 3.71, 9)))
    return VGroup(plate, rail, ticks)


def hook_final():
    cards = VGroup(*(participant(x, -1.70, 0.93) for x in (-2.65, 0, 2.65)))
    scores = VGroup(*(Dot(point(x, 0.27), radius=0.117, color=GOLD)
                     for x in (-2.65, 0, 2.65)))
    return cards, scores


def trial_lanes(y=0.38, h=4.44):
    colors = (BLUE, BLUE, BLUE, PURPLE)
    panels = [folder(x, y, 2.64, h, c) for x, c in zip(LANES, colors)]
    titles = [label(name, x, y + 1.40, 30, c, 2.32)
              for name, x, c in zip(GROUPS, LANES, colors)]
    people = [participant(x, y + 0.16, 0.86) for x in LANES]
    icons = [therapy(LANES[0], y - 1.32), pill(LANES[1], y - 1.32),
             VGroup(therapy(LANES[2] - 0.52, y - 1.32, 0.69), pill(LANES[2] + 0.52, y - 1.32, 0.71)),
             pill(LANES[3], y - 1.32)]
    return panels, titles, people, icons


def trial_deck():
    return VGroup(*(participant(-0.37 + i * 0.25, -0.56 + i * 0.10, 0.93) for i in range(4)))


def score_strip():
    """A shared linear axis, sized and placed identically for the drop and spread."""
    panel = paper(0, -0.50, 9.92, 2.04, GOLD)
    plot = Plot(box=(-4.23, 4.23, -0.52, 0.0), xr=(0, 30), yr=(0, 1),
                xticks=range(0, 31, 5), size=28, color=GOLD)
    plot.axes[1].set_stroke(opacity=0)
    return VGroup(panel, plot), plot


def response_chart():
    frame = paper(0, -0.16, 10.06, 5.12, GOLD)
    heading = label("Response rate", 0, 1.99, 37, GOLD)
    plot = Plot(box=(-4.57, 4.57, -1.35, 1.76), xr=(0, 4), yr=(0, 100), color=GOLD)
    baseline = plot.axes[0]
    bars, names, values = VGroup(), VGroup(), VGroup()
    # Week-12 Clinical Global Impression–Improvement response, Walkup et al. (2008), table 2.
    for i, (name, rate, color) in enumerate((
        ("CBT", 59.7, BLUE), ("Sertraline", 54.9, BLUE),
        ("Combined", 80.7, GOLD), ("Placebo", 23.7, PURPLE),
    )):
        bottom = plot.pt(i + 0.5, 0)
        top = plot.pt(i + 0.5, rate)
        bar = Rectangle(width=1.33, height=top[1] - bottom[1], stroke_width=0,
                        fill_color=color, fill_opacity=0.66 if color == BLUE else 1)
        bars.add(bar.move_to((top + bottom) / 2))
        names.add(label(name, bottom[0], -1.68, 28, width=2.0))
        values.add(M(f"{rate:.1f}%", 30, TEXT).move_to(top + UP * 0.25))
    meaning = VGroup(paper(0, -2.28, 9.20, 0.68, GOLD, fill="#2D251B", radius=0.12),
                     label("Much or very much improved", 0, -2.28, 32, GOLD))
    return VGroup(frame, heading, baseline), bars, VGroup(names, values), meaning


def measure(plot, a, b, y=0.78):
    left, right = sorted((plot.pt(a, 0)[0], plot.pt(b, 0)[0]))
    return VGroup(Line(point(left, y), point(right, y), color=GOLD, stroke_width=3.8),
                  *(Line(point(x, y - 0.13), point(x, y + 0.13), color=GOLD, stroke_width=3.8)
                    for x in (left, right)))


def score_band(plot, a, b):
    left, right = sorted((plot.pt(a, 0)[0], plot.pt(b, 0)[0]))
    band = RoundedRectangle(width=right - left, height=0.76, corner_radius=0.10,
                            stroke_width=0, fill_color="#8C6B33", fill_opacity=1)
    return band.move_to(point((left + right) / 2, -0.10))


def pill_slot(x):
    return paper(x, -1.26, 2.90, 1.10, GREY, fill=NEUTRAL_PAPER, radius=0.15)


def pill_envelope(x):
    y = -1.26
    body = paper(x, y, 2.55, 0.94, GREY, fill="#4B5261", radius=0.12)
    fold = VMobject(stroke_color=TEXT, stroke_width=2, stroke_opacity=0.75).set_points_as_corners(
        [point(x - 1.08, y + 0.34), point(x, y - 0.16), point(x + 1.08, y + 0.34)])
    return VGroup(body, fold)


def matched_folders():
    """Shared picture across the question, the still pause and the reveal."""
    folders = [folder(x, 0.16, 4.98, 4.96, c) for x, c in ((-2.75, BLUE), (2.75, PURPLE))]
    titles = [label("Combination care", -2.75, 1.83, 32, BLUE),
              label("Comparison group", 2.75, 1.83, 32, PURPLE)]
    therapy_cards = [badge("Same therapy", x, 0.49, BLUE) for x in (-2.75, 2.75)]
    slots = [pill_slot(x) for x in (-2.75, 2.75)]
    active = pill(-3.63, -1.26, 0.72)
    name = label("Sertraline", -2.30, -1.26, 28)
    cover = VGroup(paper(2.75, -1.26, 2.90, 1.10, PURPLE, fill="#594477", radius=0.15),
                   label("?", 2.75, -1.26, 44, TEXT))
    question = question_card(QUESTION, y=-3.02, size=39).set_x(0)
    return folders, titles, therapy_cards, slots, active, name, cover, question


class Hook(SpokenScene):
    def construct(self):
        self.add(desk())
        control, active = hook_folders()
        strip = hook_strip()
        scope = schematic()
        person = participant(-1.82, -1.66, 1.04)
        mark = Dot(point(0, 0.27), radius=0.19, color=GOLD)
        question = question_card("Can averages pick care?", y=1.92, size=42).set_x(0)
        self.add(control)
        self.at("fair comparisons")
        self.play(FadeIn(active, shift=RIGHT * 0.66), run_time=1.05)
        self.play(FadeIn(strip, shift=UP * 0.46), FadeIn(scope), run_time=1.25)
        self.at("can an average")
        self.play(FadeIn(mark, shift=LEFT * 1.12), run_time=0.65)
        self.play(FadeIn(question), FadeIn(person, shift=UP * 0.45), run_time=0.85)
        self.at("on a study chart")
        self.play(person.animate.move_to(point(0, -1.65)).rotate(-0.14), run_time=1.18)
        self.at("a single dot")
        self.play(mark.animate.scale(1.37).set_stroke(TEXT, width=4), run_time=0.87)
        self.at("each person still")
        cards, scores = hook_final()
        self.play(Transform(person, cards[1]),
                  FadeIn(cards[0], shift=LEFT * 2.25), FadeIn(cards[2], shift=RIGHT * 2.25), run_time=1.34)
        self.play(FadeOut(mark), FadeIn(scores), run_time=0.68)
        self.finish()


class Title(TitleCard):
    LESSON = LESSON_TITLE
    TITLE = "How Evidence Guides Care"

    def construct(self):
        self.add(desk())
        control, active = hook_folders()
        cards, scores = hook_final()
        strip = VGroup(hook_strip(), scores)
        title = fit_text(self.TITLE, max_w=9.25, size=48, min_size=40, font=TITLE_FONT).move_to(point(0, 1.92))
        question = question_card("Can averages pick care?", y=1.92, size=42).set_x(0)
        scope = schematic()
        self.add(control, active, strip, cards, question, scope)
        self.play(FadeOut(question), FadeOut(scope), run_time=0.27)
        self.play(FadeOut(strip, shift=DOWN * 0.58), FadeOut(cards[0]), FadeOut(cards[2]),
                  FadeIn(title), cards[1].animate.move_to(point(4.00, -1.54)), run_time=0.62)
        self.wait(0.49)
        self.play(FadeOut(title), run_time=0.36)


class Medication(SpokenScene):
    def construct(self):
        self.add(desk())
        base = folder()
        person = participant(4.00, -1.54, 0.93)
        rx = prescription()
        rx_title = label("Psychotropic medications", 0, 1.90, 40, BLUE)
        old = hook_folders()
        self.add(*old, person)
        self.at("prescription drugs")
        self.play(*(FadeOut(m) for m in old), FadeOut(person, shift=RIGHT * 0.30), FadeIn(base),
                  run_time=0.78)
        self.play(FadeIn(rx, shift=UP * 0.60), run_time=1.25)
        self.at("brain activity to ease symptoms")
        self.play(rx[1].animate.shift(RIGHT * 0.56), run_time=1.00)
        self.at("are called psychotropic")
        self.play(FadeIn(rx_title), run_time=0.66)

        left_cell = paper(-3.27, -0.22, 3.09, 3.48, BLUE, fill=FOCUSED_BLUE, radius=0.38)
        right_cell = paper(3.27, -0.22, 3.09, 3.48, BLUE, fill=FOCUSED_BLUE, radius=0.38)
        levels = (-1.30, -0.75, -0.20, 0.35, 0.90)
        ports = VGroup(*(paper(-1.72, y, 0.44, 0.41, TEXT, fill=BG, radius=0.11)
                         for y in levels))
        cells = VGroup(left_cell, right_cell, ports)
        scope = schematic()
        serotonin = label("Serotonin", 0, 1.91, 36, GOLD)
        self.at("some antidepressants slow")
        self.play(FadeOut(rx), FadeOut(rx_title), run_time=0.33)
        self.play(FadeIn(cells), FadeIn(scope), run_time=0.58)

        dots = VGroup(*(Dot(point(-1.40, y), radius=0.18, color=GOLD) for y in levels))
        self.at("clearing of serotonin")
        self.play(FadeIn(dots, shift=RIGHT * 0.72), run_time=0.55)
        self.play(FadeIn(serotonin), run_time=0.38)
        self.at("a chemical messenger")
        self.play(*[dot.animate.move_to(point(x, y)) for dot, x, y in
                    zip(dots, (1.14, 0.67, 1.34, 1.01, 0.56), levels)], run_time=1.28)
        self.at("gaps between brain cells")
        self.play(*[dot.animate.set_x(x) for dot, x in zip(dots, (-0.86, -0.50, 0.16, -0.22, 0.06))],
                  run_time=2.18, rate_func=linear)
        reuptake = label("Reuptake", -0.75, -2.02, 31, BLUE)
        self.at("that clearing is called")
        self.play(dots[0].animate.set_x(-2.15), dots[1].animate.set_x(-1.18),
                  dots[3].animate.set_x(-0.60), run_time=1.0, rate_func=linear)
        self.at("reuptake")
        self.play(FadeIn(reuptake), dots[1].animate.set_x(-2.06),
                  dots[2].animate.set_x(-0.94), dots[4].animate.set_x(-0.68), run_time=0.92)
        self.at("antidepressants can take weeks")
        self.play(FadeOut(cells), FadeOut(serotonin), FadeOut(dots), FadeOut(reuptake),
                  FadeOut(scope), run_time=0.37)
        weeks = calendar(-2.37, 0.03, 1.20)
        belly = stomach(2.47, 0.03)
        self.play(FadeIn(weeks, shift=UP * 0.36), run_time=0.44)
        turned = weeks.copy().rotate(-0.12)
        self.at("take weeks to work")
        self.play(Transform(weeks, turned),
                  FadeIn(label("Can take weeks", -2.37, -1.78, 31, BLUE)), run_time=0.75)
        self.at("may upset the stomach")
        self.play(FadeIn(belly, shift=UP * 0.28), run_time=0.38)
        self.play(FadeIn(label("May upset stomach", 2.47, -1.78, 31, BLUE)), run_time=0.38)
        self.finish()


class DrugTradeoffs(SpokenScene):
    def construct(self):
        self.add(desk())
        base = folder()
        anxiety = paper(0, -0.32, 8.82, 4.30, BLUE)
        heading = label("Anxiety medication", 0, 1.19, 41, BLUE)
        body = participant(1.75, -0.42, 1.23)
        capsule = pill(-2.56, -0.42, 1.52)
        risk = label("Dependence risk", 0, -1.87, 33, TEXT)
        self.add(base)
        self.at("other drugs bring")
        self.play(FadeIn(anxiety, shift=LEFT * 0.55), run_time=0.72)
        self.play(FadeIn(heading), run_time=0.54)
        self.at("the body can")
        self.play(FadeIn(body, shift=UP * 0.45), FadeIn(capsule), run_time=0.60)
        self.at("come to depend", lead=-0.55)
        self.play(FadeIn(risk), capsule.animate.set_x(-0.78), run_time=0.62)
        self.at("lithium used", lead=0.56)
        self.play(FadeOut(VGroup(anxiety, heading, body, capsule, risk), shift=LEFT * 0.35), run_time=0.38)
        lithium = paper(0, -0.32, 8.82, 4.30, BLUE)
        self.play(FadeIn(lithium, shift=LEFT * 0.35), run_time=0.34)
        self.play(FadeIn(label("Lithium", 0, 1.25, 44, BLUE)), run_time=0.45)
        self.at("used for bipolar disorder")
        self.play(FadeIn(label("Bipolar disorder", 0, 0.58, 30, TEXT)), run_time=0.55)
        self.at("requires regular blood")
        checks = calendar(2.05, -0.61, 0.92)
        self.play(FadeIn(test_tube(-2.05, -0.61), shift=RIGHT * 0.55), run_time=0.65)
        self.play(FadeIn(checks, shift=LEFT * 0.50), run_time=0.53)
        self.play(FadeIn(label("Blood tests", -2.05, -1.91, 29)),
                  FadeIn(label("Organ checks", 2.05, -1.91, 29)), run_time=0.46)
        self.finish()


class Stimulation(SpokenScene):
    def construct(self):
        self.add(desk())
        base = folder()
        therapy_icon = therapy(-2.3, -0.14, 1.75)
        medication_icon = pill(2.3, -0.14, 1.52)
        self.add(base)
        self.at("when therapy and medication")
        self.play(FadeIn(therapy_icon, shift=RIGHT * 0.52), run_time=0.68)
        self.play(FadeIn(medication_icon, shift=LEFT * 0.52), run_time=0.70)
        self.at("too little relief")
        self.play(therapy_icon.animate.set_opacity(0.43), medication_icon.animate.set_opacity(0.43), run_time=0.86)
        self.at("clinicians may consider")
        self.play(FadeOut(therapy_icon), FadeOut(medication_icon), run_time=0.36)
        heading = label("Brain stimulation", 0, 1.81, 42, BLUE)
        self.play(FadeIn(heading), run_time=0.65)
        bolt = Polygon(*[point(x - 2.43, y - 0.40) for x, y in
                         [(-0.1, 1.02), (-0.68, -0.12), (-0.05, -0.12), (-0.37, -1.00),
                          (0.68, 0.32), (0.14, 0.32), (0.51, 1.02)]],
                       fill_color=BLUE, fill_opacity=0.90, stroke_width=0)
        magnet = Arc(radius=0.67, start_angle=PI, angle=PI, arc_center=point(2.43, -0.23),
                     color=BLUE, stroke_width=18)
        poles = VGroup(*(Line(point(x, -0.26), point(x, 0.49), color=BLUE, stroke_width=18)
                         for x in (1.76, 3.10)))
        magnetic = VGroup(magnet, poles)
        self.at("it uses controlled")
        self.play(FadeIn(bolt, shift=UP * 0.24), run_time=0.65)
        electric_label = label("Controlled electricity", -2.43, -1.80, 29, TEXT)
        self.at("controlled electricity", lead=-0.52)
        self.play(FadeIn(electric_label), run_time=0.48)
        self.play(Create(magnet), FadeIn(poles), run_time=0.61)
        field_label = label("Magnetic fields", 2.43, -1.80, 29, TEXT)
        self.at("magnetic fields")
        self.play(FadeIn(field_label), run_time=0.48)

        self.at("electroconvulsive therapy", lead=0.55)
        self.play(FadeOut(VGroup(heading, bolt, electric_label, magnetic, field_label)), run_time=0.34)
        ect = label("Electroconvulsive therapy", 0, 1.81, 38, BLUE)
        head = head_profile(-2.43, -0.20)
        electrode = Dot(point(-1.49, 0.18), radius=0.12, color=BLUE)
        self.play(FadeIn(head), FadeIn(electrode), run_time=0.41)
        self.play(FadeIn(ect), run_time=0.43)
        anesthesia = badge("Under anesthesia", -2.43, -2.15, BLUE, 28)
        self.at("given under anesthesia")
        self.play(FadeIn(anesthesia), run_time=0.62)
        memory = icon_memory(2.35, -0.30)
        self.at("can affect memory")
        self.play(FadeIn(memory, shift=LEFT * 0.39), run_time=0.53)
        memory_label = label("Possible memory loss", 2.35, -1.82, 29)
        self.play(FadeIn(memory_label), run_time=0.54)

        self.at("with transcranial magnetic", lead=0.52)
        self.play(FadeOut(VGroup(ect, electrode, anesthesia, memory, memory_label)), run_time=0.36)
        tms = label("Transcranial magnetic stimulation", 0, 1.91, 39, BLUE)
        self.play(head.animate.shift(RIGHT * 1.53 + DOWN * 0.16).scale(1.27),
                  FadeIn(tms), run_time=0.82)
        handle = RoundedRectangle(width=1.72, height=0.40, corner_radius=0.12,
                                  color=BLUE, stroke_width=3, fill_color=BLUE, fill_opacity=0.78)
        handle.rotate(0.49).move_to(point(1.76, 0.86))
        outer = Ellipse(width=0.98, height=1.65, color=BLUE, stroke_width=8,
                        fill_color="#467E8D", fill_opacity=1).rotate(-0.41).move_to(point(0.78, 0.51))
        opening = Ellipse(width=0.48, height=1.14, stroke_width=2, stroke_color=BLUE,
                          fill_color=BLUE_PAPER, fill_opacity=1).rotate(-0.41).move_to(point(0.78, 0.51))
        coil = VGroup(handle, outer, opening)
        self.at("a coil sends")
        self.play(FadeIn(coil, shift=LEFT * 1.24), run_time=0.66)
        arcs = VGroup(*(Arc(radius=r, start_angle=0.72 * PI, angle=0.55 * PI,
                            arc_center=point(0.45, 0.42), color=BLUE, stroke_width=5.0)
                        for r in (0.31, 0.57, 0.87)))
        self.at("sends pulses to")
        self.play(LaggedStart(*(Create(arc) for arc in arcs), lag_ratio=0.29), run_time=1.04)
        target = Ellipse(width=0.39, height=0.29, stroke_width=0, fill_color=BLUE, fill_opacity=0.85)
        target.move_to(point(-0.55, 0.32))
        self.at("outer brain regions")
        self.play(FadeIn(target), run_time=0.56)
        self.at("involved in mood")
        self.play(FadeOut(arcs), FadeIn(label("Outer brain region", 3.03, -1.03, 30, BLUE)), run_time=0.69)
        self.finish()


class WhyTest(SpokenScene):
    def construct(self):
        self.add(desk())
        base = folder()
        evidence = badge("Controlled evidence", -2.37, 0.03, GOLD, 32)
        person = participant(2.70, -0.06, 1.63)
        judgment = label("Clinical judgment", 0, 1.85, 36)
        needs = label("Individual needs", 2.70, -1.94, 30, TEAL)
        self.add(base)
        self.at("care combines controlled evidence")
        self.play(FadeIn(evidence, shift=RIGHT * 0.80), run_time=1.01)
        self.at("with clinical judgment")
        self.play(FadeIn(judgment), run_time=0.63)
        self.at("each person's needs")
        self.play(FadeIn(person, shift=LEFT * 0.61), run_time=0.70)
        self.play(FadeIn(needs), run_time=0.46)

        archive = paper(0, -0.18, 8.74, 4.86, GREY)
        lobotomy = label("Lobotomy", 0, 1.50, 42)
        head = head_profile(0, -0.46).scale(1.10)
        pathway = VGroup(Line(point(-0.74, -0.20), point(0.22, -0.20), color=TEXT, stroke_width=6),
                         Line(point(0.22, -0.20), point(0.74, -0.20), color=TEXT, stroke_width=6))
        scope = schematic()
        self.at("lobotomy surgery that", lead=0.65)
        self.play(FadeOut(VGroup(evidence, person, judgment, needs)), run_time=0.31)
        self.play(FadeIn(archive, shift=UP * 0.65), run_time=0.53)
        self.play(FadeIn(lobotomy), run_time=0.42)
        self.at("severed frontal brain pathways", lead=0.51)
        self.play(FadeIn(head), Create(pathway), FadeIn(scope), run_time=0.60)
        self.play(pathway[0].animate.shift(LEFT * 0.12).set_color(RED),
                  pathway[1].animate.shift(RIGHT * 0.21).set_color(RED), run_time=1.12)
        history = VGroup(paper(2.93, -0.32, 2.41, 1.48, GOLD),
                         label("Before\nmodern trials", 2.93, -0.32, 30, TEXT, width=2.08))
        self.at("before modern trials")
        self.play(FadeIn(history, shift=UP * 0.36), run_time=0.72)
        self.at("caused severe lasting harm")
        harm = label("Lasting harm", 0, -0.43, 44, RED)
        self.play(FadeOut(VGroup(head, pathway, scope, history)), run_time=0.44)
        self.play(FadeIn(harm), run_time=0.61)

        self.at("12 -week trial")
        self.play(FadeOut(VGroup(archive, lobotomy, harm), shift=DOWN * 0.64), run_time=0.56)
        youth = label("Youth anxiety trial", 0, 1.88, 42, BLUE)
        deck = trial_deck()
        self.play(FadeIn(youth), FadeIn(deck, shift=UP * 0.53), run_time=0.92)
        self.at("in youths with anxiety", lead=-0.70)
        self.play(FadeIn(label("12 weeks", 0, -2.14, 32, GOLD)), run_time=0.61)
        self.at("controlled comparison can add")
        self.play(deck.animate.shift(UP * 0.22), run_time=0.98)
        self.finish()


class TrialGroups(SpokenScene):
    def construct(self):
        self.add(desk())
        base = folder()
        deck = trial_deck().shift(UP * 0.22)
        youth = label("Youth anxiety trial", 0, 1.88, 42, BLUE)
        weeks = label("12 weeks", 0, -2.14, 32, GOLD)
        panels, titles, people, icons = trial_lanes()
        self.add(base, deck, youth, weeks)
        self.at("chance assigned youths")
        self.play(FadeOut(VGroup(base, youth, weeks)), run_time=0.31)
        self.play(LaggedStart(*(FadeIn(p) for p in panels), lag_ratio=0.15), run_time=0.67)
        # An illustrative deal, not a representation of the trial's arm sizes.
        order = (2, 0, 3, 1)
        self.play(LaggedStart(*(Transform(card, people[i]) for card, i in zip(reversed(deck), order)),
                              lag_ratio=0.20), run_time=1.52)
        self.at("one got cognitive")
        self.play(FadeIn(icons[0], shift=UP * 0.42),
                  panels[0][1].animate.set_fill(FOCUSED_BLUE), run_time=0.65)
        self.play(FadeIn(titles[0]), run_time=0.47)
        self.at("works on thoughts and actions")
        cbt_note = paper(-2.66, -2.57, 5.40, 0.91, BLUE, fill=FOCUSED_BLUE)
        cbt_words = label("Thoughts and actions", -2.66, -2.57, 31)
        self.play(FadeIn(cbt_note, shift=UP * 0.43), run_time=0.54)
        self.play(FadeIn(cbt_words), run_time=0.48)
        self.at("another got the medication")
        self.play(FadeIn(icons[1], shift=UP * 0.42), FadeOut(VGroup(cbt_note, cbt_words)),
                  panels[0][1].animate.set_fill(BLUE_PAPER),
                  panels[1][1].animate.set_fill(FOCUSED_BLUE), run_time=0.79)
        self.play(FadeIn(titles[1]), run_time=0.54)
        self.at("got both treatments")
        self.play(FadeIn(icons[2][0], shift=UP * 0.42), panels[1][1].animate.set_fill(BLUE_PAPER),
                  panels[2][1].animate.set_fill(FOCUSED_BLUE), run_time=0.44)
        self.play(FadeIn(icons[2][1], shift=UP * 0.42), run_time=0.44)
        self.play(FadeIn(titles[2]), run_time=0.48)
        self.at("inactive pill called")
        self.play(FadeIn(icons[3], shift=UP * 0.42),
                  panels[2][1].animate.set_fill(BLUE_PAPER), run_time=0.55)
        self.play(FadeIn(titles[3]), run_time=0.55)
        self.at("lower anxiety scores")
        strip = paper(0, -2.51, 11.60, 0.78, GOLD)
        self.play(FadeIn(strip, shift=UP * 0.40), run_time=0.65)
        self.play(FadeIn(label("Lower means milder", 0, -2.51, 33, GOLD)), run_time=0.61)
        self.finish()


class GroupResults(SpokenScene):
    def construct(self):
        self.add(desk())
        panels, titles, people, icons = trial_lanes()
        lanes = VGroup(*panels, *titles, *people, *icons)
        old_score = VGroup(paper(0, -2.51, 11.60, 0.78, GOLD),
                           label("Lower means milder", 0, -2.51, 33, GOLD))
        self.add(lanes, old_score)
        base = folder()
        strip, plot = score_strip()
        scale_title = label("Average anxiety score", 0, 1.83, 37, GOLD)
        equation = paper(0, -2.17, 8.62, 0.86, GOLD)
        start = label("Start", -3.26, -2.17, 38)
        finish = label("Finish", 0, -2.17, 38)
        drop = label("Drop", 3.26, -2.17, 38, GOLD)
        minus, equals = (M(s, 39).move_to(point(x, -2.17)) for s, x in (("−", -1.65), ("=", 1.65)))
        self.at("to find the average drop")
        self.play(FadeOut(lanes), FadeOut(old_score), run_time=0.37)
        self.play(FadeIn(base), run_time=0.35)
        self.play(FadeIn(strip, shift=UP * 0.43), FadeIn(scale_title), run_time=0.76)
        self.at("subtract the final average")
        self.play(FadeIn(equation), FadeIn(VGroup(minus, finish)), run_time=0.60)
        self.at("the starting average")
        start.set_color(GOLD)
        self.play(FadeIn(VGroup(start, equals, drop)), run_time=0.52)
        combination = label("CBT and sertraline", 0, 2.96, 32, BLUE)
        self.at("for combined care", lead=0.56)
        self.play(FadeIn(combination), base[1].animate.set_fill(FOCUSED_BLUE), run_time=0.54)
        marker = Dot(plot.pt(START, 0) + UP * 0.13, radius=0.15, color=GOLD, stroke_color=TEXT, stroke_width=2.4)
        start_value = M(f"{START:.1f}", 43).move_to(start)
        finish_value = M(f"{FINISH:.1f}", 43).move_to(finish)
        drop_plate = paper(3.26, -2.17, 1.84, 0.62, GOLD, fill=GOLD, radius=0.12).set_stroke(width=0)
        drop_value = M(f"{DROP:.1f}", 43, BG).move_to(drop)
        self.at("19 .4 minus", lead=1.50)
        self.play(swap(start, start_value, 0.52), FadeIn(marker, run_time=0.52))
        self.at("7 .4 gives", lead=1.55)
        span = measure(plot, FINISH, START)
        self.play(swap(finish, finish_value, 0.52),
                  marker.animate(run_time=1.24).move_to(plot.pt(FINISH, 0) + UP * 0.13),
                  Create(span, run_time=1.24))
        self.at("12 -point drop", lead=1.84)
        self.play(FadeOut(drop), run_time=0.17)
        self.play(FadeIn(drop_plate), FadeIn(drop_value), run_time=0.32)
        self.at("that group also had")
        self.play(FadeOut(VGroup(strip, marker, span, equation, start_value, finish_value, drop_plate,
                                 drop_value, minus, equals, scale_title, combination)), run_time=0.38)
        chart, bars, labels, meaning = response_chart()
        self.play(FadeIn(chart), base[1].animate.set_fill(BLUE_PAPER), run_time=0.42)
        self.at("highest response rate", lead=0.78)
        self.play(*(GrowFromEdge(bar, DOWN) for bar in bars), FadeIn(labels[0]), run_time=0.80)
        self.play(FadeIn(labels[1]), run_time=0.37)
        self.at("the share rated much")
        self.play(FadeIn(meaning), run_time=0.48)
        self.finish()


class AddedBenefitQuestion(SpokenScene):
    def construct(self):
        self.add(desk())
        chart, bars, labels, meaning = response_chart()
        comparison = VGroup(folder(), chart, bars, labels, meaning)
        self.add(comparison)
        self.at("three active treatments")
        self.play(bars[0].animate.set_fill(opacity=1), bars[1].animate.set_fill(opacity=1), run_time=0.65)
        folders, titles, cards, slots, drug, name, cover, question = matched_folders()
        family = participant(-2.75, 0.40, 0.78)
        known_therapy = therapy(-1.50, 0.43, 0.8)
        self.at("combination care included", lead=0.62)
        self.play(FadeOut(comparison), run_time=0.42)
        self.play(FadeIn(folders[0], shift=RIGHT * 0.44), FadeIn(family), run_time=0.62)
        self.play(FadeIn(titles[0]), FadeIn(known_therapy), run_time=0.50)
        self.at("included real medication")
        self.play(FadeIn(slots[0]), run_time=0.38)
        self.play(FadeIn(drug, shift=RIGHT * 0.37), FadeIn(name), run_time=0.80)
        self.at("to test what the medication adds")
        self.play(FadeOut(VGroup(family, known_therapy)), FadeIn(folders[1], shift=LEFT * 0.62), run_time=1.06)
        self.play(FadeIn(titles[1]), FadeIn(slots[1]), run_time=0.63)
        self.at("give everyone the same therapy")
        self.play(LaggedStart(*(FadeIn(c, shift=DOWN * 0.50) for c in cards), lag_ratio=0.22),
                  run_time=1.04)
        self.at("what could the comparison")
        self.play(FadeIn(question), run_time=0.53)
        self.at("with it", lead=-0.68)
        self.play(FadeIn(cover, shift=LEFT * 1.53), run_time=0.58, rate_func=linear)
        self.finish()


class AddedBenefitPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(desk())
        folders, titles, cards, slots, active, name, cover, question = matched_folders()
        self.add(*folders, *titles, *cards, *slots, active, name, cover, question)
        self.wait(float(os.environ.get("KX_DURATION", "4.5")))


class AddedBenefitReveal(SpokenScene):
    def construct(self):
        self.add(desk())
        folders, titles, cards, slots, active, name, cover, question = matched_folders()
        inactive = pill(2.75, -1.26, 0.72)
        self.add(*folders, *titles, *cards, *slots, active, name, cover, question)
        self.at("a lookalike inactive pill")
        self.remove(cover, question, name)
        self.add(inactive)
        self.play(active.animate.set_x(-2.75), run_time=0.69)
        self.at("a later trial hid")
        left, right = [pill_envelope(x) for x in (-2.75, 2.75)]
        self.play(FadeIn(left, shift=DOWN * 0.42), FadeIn(right, shift=DOWN * 0.42), run_time=0.97)
        self.remove(active, inactive)
        hidden = caption("Pill assignments hidden", size=36, color=GOLD, y=-3.02).set_x(0)
        self.at("hid pill assignments")
        self.play(FadeIn(hidden), run_time=0.69)
        self.at("tested that comparison")
        masked = [label("Therapy + hidden pill", x, 1.83, 31, c)
                  for x, c in ((-2.75, BLUE), (2.75, PURPLE))]
        self.play(*(swap(t, m, 0.86) for t, m in zip(titles, masked)))
        self.at("it found no clear")
        result = caption("Added benefit unclear", size=41, color=GOLD, y=-3.02).set_x(0)
        self.play(swap(hidden, result, 1.00))
        self.at("from sertraline")
        self.play(left[0].animate.set_fill("#404653"), right[0].animate.set_fill("#404653"), run_time=0.70)
        self.at("of combining therapy and sertraline")
        self.play(FadeOut(VGroup(left, right, *slots)), run_time=0.80)
        self.at("is still debated")
        debated = caption("Combined advantage still debated", size=38, color=GOLD, y=-3.02).set_x(0)
        self.play(swap(result, debated, 0.94))
        self.finish()


class IndividualSpread(SpokenScene):
    def construct(self):
        self.add(desk())
        base = folder()
        strip, plot = score_strip()
        mean = Dot(plot.pt(FINISH, 0), radius=0.14, color=GOLD, stroke_color=TEXT, stroke_width=2.1).set_z_index(1)
        title = label("Average anxiety score", 0, 1.83, 37, GOLD)
        tab = label("CBT and sertraline", 0, 2.96, 32, BLUE)
        mean_label = M(f"{FINISH:.1f}", 32, TEXT).move_to(point(plot.pt(FINISH, 0)[0], -1.86))
        self.add(base, strip, mean, title, tab, mean_label)
        high = measure(plot, FINISH, FINISH + SPREAD, y=0.75)
        low = measure(plot, FINISH - SPREAD, FINISH, y=0.75)
        # Each side shows one SD about the mean, not the observed range of individual scores.
        self.at("anxiety scores varied widely", lead=0.72)
        right_band = score_band(plot, FINISH, FINISH + SPREAD)
        left_band = score_band(plot, FINISH - SPREAD, FINISH)
        self.play(Create(high), GrowFromEdge(right_band, LEFT), run_time=1.20)
        self.play(Create(low), GrowFromEdge(left_band, RIGHT), run_time=1.00)
        sd = label("Standard deviation", 2.55, -1.89, 34, TEXT)
        self.at("standard deviation describes")
        self.play(FadeIn(sd), run_time=0.72)
        self.at("how spread out")
        self.play(high.animate.set_stroke(width=5.3), low.animate.set_stroke(width=5.3),
                  right_band.animate.set_fill("#9A7532"), left_band.animate.set_fill("#9A7532"),
                  run_time=0.92)
        left = label("6 points", plot.pt(FINISH - SPREAD / 2, 0)[0] - 0.28, 1.22, 28, GOLD)
        right = label("6 points", plot.pt(FINISH + SPREAD / 2, 0)[0] + 0.23, 1.22, 28, GOLD)
        week = label("Week 12", 3.30, 0.77, 29, TEXT)
        self.at("in the combination group")
        self.play(tab.animate.set_color(TEXT), FadeIn(left), FadeIn(right), FadeIn(week),
                  right_band.animate.set_fill(GOLD), left_band.animate.set_fill(GOLD), run_time=0.58)
        self.at("therapy alone also brought")
        self.play(FadeOut(VGroup(base, strip, mean, title, tab, mean_label, high, low, sd, left, right,
                                 right_band, left_band, week)), run_time=0.42)
        cbt, sertraline = [folder(x, 0.06, 4.88, 4.98) for x in (-2.71, 2.71)]
        cbt_title = label("CBT alone", -2.71, 1.83, 34, BLUE)
        rx_title = label("Sertraline alone", 2.71, 1.83, 34, BLUE)
        self.play(FadeIn(cbt, shift=RIGHT * 0.40), FadeIn(therapy(-2.71, 0.35, 1.38)), run_time=0.62)
        self.play(FadeIn(cbt_title), run_time=0.47)
        self.at("less insomnia and fatigue")
        self.play(FadeIn(label("Less insomnia\nand fatigue", -2.71, -1.40, 31)), run_time=0.67)
        self.at("than medication alone", lead=0.60)
        self.play(FadeIn(sertraline, shift=LEFT * 0.40), FadeIn(pill(2.71, 0.35, 1.30)), run_time=0.65)
        self.play(FadeIn(rx_title), FadeIn(label("More insomnia\nand fatigue", 2.71, -1.40, 31)), run_time=0.49)
        self.finish()


class FitThePerson(SpokenScene):
    def construct(self):
        self.add(desk())
        blue = folder(-2.71, 0.06, 4.88, 4.98)
        person = participant(2.60, -0.01, 1.78)
        result = badge("Trial results", -2.71, 0.20, GOLD, 34)
        judgment = label("Clinical judgment", 0, 2.98, 34)
        preferences = label("Preferences", 2.60, -2.05, 34, TEAL)
        self.add(blue, person)
        self.at("combine trial results")
        self.play(FadeIn(result, shift=RIGHT * 0.82), run_time=1.0)
        self.at("with clinical judgment")
        self.play(result.animate.set_x(-1.85), FadeIn(judgment), run_time=1.19)
        self.at("make room for preferences")
        self.play(FadeIn(preferences), run_time=0.81)

        schedule = paper(1.24, 0.10, 8.66, 5.38, TEAL)
        title = label("Teen’s daily routine", 1.24, 1.98, 39, TEAL)
        timing = [label(name, x, 0.90, 30) for name, x in
                  (("Morning", -1.46), ("After school", 1.24), ("Evening", 3.94))]
        tracks = VGroup(*(paper(x, -0.04, 2.32, 0.58, TEAL, fill="#2B6162", radius=0.12)
                          for x in (-1.46, 1.24, 3.94)))
        self.at("they might adapt", lead=0.56)
        self.play(FadeOut(preferences), FadeOut(judgment), run_time=0.25)
        self.remove(blue, person)
        self.play(result.animate.move_to(point(-4.77, 0.50)), run_time=0.40)
        self.play(FadeIn(schedule, shift=UP * 0.25), run_time=0.41)
        self.play(FadeIn(title), Create(tracks), FadeIn(VGroup(*timing)), run_time=0.48)
        practice = badge("Fear therapy practice", 0, -1.04, BLUE, 32)
        practice.move_to(point(2.71, -1.06))
        self.at("fear therapy to fit", lead=0.02)
        self.play(FadeIn(practice, shift=UP * 0.40), run_time=0.56)
        self.at("fit a teen's daily routine")
        self.play(practice.animate.move_to(point(1.24, -1.03)), run_time=1.63)
        factors = label("Age, language, culture", 1.24, -1.98, 35, TEAL)
        self.at("age language and culture", lead=0.62)
        self.play(FadeIn(factors, shift=UP * 0.24), run_time=0.58)
        self.at("shape how proven care fits")
        self.play(result.animate.move_to(point(-4.73, -1.02)), run_time=1.03)
        self.finish()


class EndCard(_StandardEndCard):
    LINE = "Use group evidence to guide individual care."
