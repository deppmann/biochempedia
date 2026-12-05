"""Chapter 2 of Checking Health and Brain Claims."""

from bp_parts import *
from bp_style import EndCard

# RED unchecked claims and warning flags; GOLD expectations and survey agreement;
# BLUE tested items; TEAL controls; GREEN fair-test checks; WHITE the check card.
# GREY the carried testing bench, on the shared dark slate background.
config.background_color = BG

BENCH_TOP = "#3D4758"
BENCH_FRONT = "#29323F"
PANEL = "#242E3B"
PAPER = "#EFF3F3"
CHECK_INK = "#182A22"
CHECK_LIGHT = "#DBECCC"
CHECK_ACTIVE = "#A9D391"
BRAIN_BLUE = "#305E75"
BRAIN_TEAL = "#286471"


def point(x, y):
    return np.array([x, y, 0.0])


def plate(width, height, x, y, color, radius=0.18):
    return RoundedRectangle(
        width=width, height=height, corner_radius=radius,
        stroke_width=0, fill_color=color, fill_opacity=1,
    ).move_to(point(x, y))


def bench():
    """Same work surface and scale at every cut."""
    top = Polygon(
        point(-5.86, -1.87), point(5.86, -1.87),
        point(6.77, -3.19), point(-6.77, -3.19),
        stroke_width=0, fill_color=BENCH_TOP, fill_opacity=1,
    )
    front = Rectangle(
        width=13.54, height=0.59, stroke_width=0,
        fill_color=BENCH_FRONT, fill_opacity=1,
    ).move_to(point(0, -3.485))
    lip = Line(point(-6.77, -3.19), point(6.77, -3.19), color=GREY, stroke_width=2)
    return VGroup(top, front, lip).set_z_index(-5)


def schematic():
    return scope_tag("schematic", size=28, color=TEXT).shift(DOWN * 0.09 + LEFT * 0.08)


def desk_lamp(zoom=False):
    """Blue lamp with a separate beam for the experiment being examined."""
    base = plate(2.61, 0.31, -2.62, -2.08, BLUE, radius=0.14)
    joint = point(-3.16, 0.43)
    arm = VMobject(color=BLUE, stroke_width=20)
    arm.set_points_as_corners([point(-3.09, -1.98), joint, point(-1.87, 1.74)])
    hinge = Dot(joint, radius=0.20, color=BLUE)
    shade = Polygon(
        point(-2.43, 1.58), point(-2.12, 2.39), point(-1.46, 2.39),
        point(-0.67, 1.46), point(-0.65, 1.29), point(-2.56, 1.29),
        color=BLUE, stroke_width=3, fill_color=BRAIN_BLUE, fill_opacity=1,
    )
    rim = Line(point(-2.49, 1.27), point(-0.72, 1.27), color=BLUE, stroke_width=8)
    beam = Polygon(
        point(-2.41, 1.22), point(-0.78, 1.22),
        point(0.70, -1.84), point(-2.90, -1.84),
        stroke_width=0, fill_color=BLUE, fill_opacity=0.12,
    )
    lamp = VGroup(beam, base, arm, hinge, shade, rim)
    if zoom:
        lamp.scale(1.08, about_point=base.get_center())
        beam.set_fill(BLUE, opacity=0.24)
    return lamp, beam


def coded_cups():
    def cup(x):
        body = Polygon(
            point(x - 0.42, -1.00), point(x + 0.42, -1.00),
            point(x + 0.29, -1.99), point(x - 0.29, -1.99),
            color=GREEN, stroke_width=3, fill_color=GREEN, fill_opacity=0.72,
        )
        lid = plate(0.94, 0.18, x, -0.99, GREEN, radius=0.07)
        stripe = plate(0.46, 0.14, x, -1.50, PAPER, radius=0.06)
        return VGroup(body, lid, stripe)

    return VGroup(cup(-5.25), cup(-4.20))


def study_ad(on=False):
    banner = boxed_label("Paid study?", RED, size=46, pad=0.32, stroke=4)
    banner.move_to(point(3.30, -0.48))
    if on:
        banner.box.set_fill(RED, opacity=0.30).set_stroke(RED, width=7)
    return banner


def funding_diagram():
    seller = boxed_label("Seller", RED, size=36, pad=0.26).move_to(point(1.52, 1.65))
    funder = boxed_label("Funder", RED, size=36, pad=0.26).move_to(point(4.65, 1.65))
    x0 = seller.get_right()[0] + 0.17
    x1 = funder.get_left()[0] - 0.17
    link = Polygon(
        point(x0, 1.45), point(x1 - 0.29, 1.45), point(x1 - 0.29, 1.27),
        point(x1, 1.65), point(x1 - 0.29, 2.03), point(x1 - 0.29, 1.85),
        point(x0, 1.85), stroke_width=0, fill_color=RED, fill_opacity=1,
    )
    pole = Line(point(0.31, -1.65), point(0.31, 0.81), color=RED, stroke_width=7)
    cloth = Polygon(
        point(0.42, 0.81), point(6.27, 0.81), point(5.95, 0.17),
        point(6.27, -0.47), point(0.42, -0.47),
        color=RED, stroke_width=3, fill_color="#562C32", fill_opacity=1,
    )
    conflict = T("Conflict of interest", 37, TEXT).move_to(point(3.17, 0.17))
    method = boxed_label("Strong methods possible", GREEN, size=31, pad=0.25)
    method.move_to(point(3.57, -1.36))
    return seller, funder, link, VGroup(pole, cloth), cloth, conflict, method


def volunteer_ring(x, y, radius, color, phase=0):
    return VGroup(*[
        Dot(point(x + radius * np.cos(angle), y + radius * np.sin(angle)),
            radius=0.092, color=color)
        for angle in np.linspace(0, TAU, 15, endpoint=False) + phase
    ])


def team_stations(checked=False):
    stations, rings = VGroup(), VGroup()
    for i, x in enumerate((-3.9, 0.0, 3.9)):
        stations.add(plate(3.32, 3.18, x, -0.19, "#305247" if checked else PANEL))
        rings.add(volunteer_ring(x, 0.02, 0.88, GREEN, phase=i * 0.13))
    title = T("Independent teams", 45, GREEN).move_to(point(0, 2.46))
    path = DashedLine(point(-3.9, -1.30), point(3.9, -1.30), color=GREEN, stroke_width=4)
    marks = VGroup(*[
        check_mark(x, -1.30, color=TEXT, scale=0.47).set_z_index(1)
        for x in (-3.9, 0.0, 3.9)
    ])
    return stations.set_z_index(-1), rings, title, path, marks


def check_mark(x, y, color, scale=1):
    mark = VMobject(color=color, stroke_width=5)
    mark.set_points_as_corners([point(-0.21, 0), point(-0.06, -0.15), point(0.24, 0.19)])
    return mark.scale(scale, about_point=ORIGIN).shift(point(x, y))


def grow_bar(bar, axis):
    full = bar.copy()
    bar.stretch(0.001, axis, about_edge=DOWN if axis == 1 else LEFT)
    return Transform(bar, full)


def music_comparison():
    # Standardized contrasts from Pietschnig et al. (2010), doi:10.1016/j.intell.2010.03.001.
    # The baseline represents the review's silence/nonmusic controls.
    floor_y, unit = -1.75, 5.2
    panel = plate(11.01, 5.68, 0, 0.21, PANEL, radius=0.26).set_z_index(-1)
    base = Line(point(-5.00, floor_y), point(5.00, floor_y), color=GREY, stroke_width=4)
    silence = T("Silence", 31, TEXT).move_to(point(0, -2.22))
    blues = (-2.65, BLUE, 0.37, "Mozart")
    teals = (2.65, TEAL, 0.38, "Other music")
    bars, labels = VGroup(), VGroup()
    for x, color, gain, name in (blues, teals):
        height = gain * unit
        bars.add(Rectangle(width=3.42, height=height, stroke_width=0,
                           fill_color=color, fill_opacity=0.85).move_to(point(x, floor_y + height / 2)))
        labels.add(T(name, 36, color).move_to(point(x, 0.70)))
    review = T("39 studies, 3,000+ people", 45, TEXT).move_to(point(0, 2.49))
    evidence = boxed_label("Little evidence for a Mozart-specific gain", GREEN, size=31, pad=0.25)
    evidence.move_to(point(0, 1.48))
    return panel, base, silence, bars, labels, review, evidence


CHECKS = (
    "Fair test?",
    "Placebo and hidden labels?",
    "Funding and limits?",
    "Independent repeats?",
)


def claim_card(active=()):
    paper = plate(10.45, 5.42, 0, 0.17, PAPER, radius=0.28).set_z_index(-1)
    title = T("Claim-Check Card", 43, CHECK_INK, weight=BOLD).move_to(point(0, 2.27))
    rows = VGroup()
    for i, text in enumerate(CHECKS):
        y = 1.27 - i * 1.02
        row = plate(9.46, 0.78, 0, y, CHECK_ACTIVE if i in active else CHECK_LIGHT, radius=0.13)
        label = T(f"{i + 1}.  {text}", 36, CHECK_INK).move_to(point(-4.28, y), aligned_edge=LEFT)
        tick = check_mark(4.14, y, CHECK_INK, scale=0.86)
        rows.add(VGroup(row, label, tick))
    return paper, title, rows


def contour(start, segments, color, fill=None, width=3):
    path = VMobject(stroke_color=color, stroke_width=width)
    path.start_new_path(point(*start))
    for a, b, end in segments:
        path.add_cubic_bezier_curve_to(point(*a), point(*b), point(*end))
    if fill is not None:
        path.close_path()
        path.set_fill(fill, opacity=1)
    return path


def brain(split=False):
    """Top-down schematic. Both hemisphere outlines share the same midline."""
    left = contour((0, 2.56), [
        ((-0.38, 2.94), (-1.14, 3.04), (-1.67, 2.62)),
        ((-2.25, 2.63), (-2.65, 2.05), (-2.56, 1.50)),
        ((-2.94, 1.11), (-2.86, 0.47), (-2.62, 0.02)),
        ((-2.89, -0.54), (-2.56, -1.20), (-2.16, -1.38)),
        ((-2.04, -1.94), (-1.53, -2.12), (-1.11, -1.95)),
        ((-0.63, -2.17), (-0.21, -1.99), (0, -1.62)),
        ((-0.11, -0.91), (-0.07, 1.65), (0, 2.56)),
    ], BLUE, BRAIN_BLUE)
    grooves = VGroup(
        contour((-2.55, 1.50), [((-2.33, 1.41), (-2.18, 1.85), (-1.92, 1.81)),
                                 ((-1.54, 1.74), (-1.32, 1.01), (-0.66, 1.20))], BLUE),
        contour((-1.52, 2.42), [((-1.23, 2.06), (-0.95, 2.22), (-0.71, 1.91))], BLUE),
        contour((-2.42, 0.16), [((-2.07, 0.54), (-1.84, 0.28), (-1.55, 0.48)),
                                 ((-1.33, 0.69), (-1.14, 0.73), (-0.89, 0.58))], BLUE),
        contour((-2.18, -1.35), [((-2.04, -0.87), (-1.63, -0.93), (-1.45, -0.63)),
                                  ((-1.16, -0.16), (-0.84, -0.23), (-0.59, -0.11))], BLUE),
        contour((-1.14, -1.88), [((-1.06, -1.43), (-0.67, -1.51), (-0.55, -1.20))], BLUE),
    ).set_stroke(opacity=0.65)
    right = VGroup(left.copy(), grooves.copy()).flip(UP, about_point=ORIGIN)
    if split:
        right[0].set_fill(BRAIN_TEAL).set_stroke(TEAL)
        right[1].set_stroke(TEAL, opacity=0.65)
    return VGroup(left, grooves, right[0], right[1]).shift(LEFT * 2.82)


def brain_region(x, y, width, height, angle):
    return Ellipse(
        width=width, height=height, stroke_color=GREEN, stroke_width=4,
        fill_color=GREEN, fill_opacity=0.74,
    ).rotate(angle).move_to(point(x, y))


def active_brain_regions():
    return VGroup(
        brain_region(-4.16, 1.50, 1.54, 0.91, 0.48),
        brain_region(-1.79, 0.75, 1.38, 0.88, -0.61),
        brain_region(-4.32, -0.75, 1.61, 0.92, 0.51),
    )


def ten_percent_finding():
    return T("Far more\nthan 10%", 48, GREEN).move_to(point(3.18, 0.84))


def language_network():
    nodes = [point(-4.62, 0.84), point(-4.02, 1.08), point(-4.12, 0.35), point(-4.85, 0.32)]
    links = VGroup(*[
        Line(nodes[a], nodes[b], color=GREEN, stroke_width=5)
        for a, b in [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]
    ])
    dots = VGroup(*[Dot(x, radius=0.115, color=GREEN) for x in nodes])
    return VGroup(links, dots)


def language_patch():
    return Ellipse(
        width=2.14, height=1.96, stroke_width=0, fill_color="#35644C", fill_opacity=1,
    ).move_to(point(-4.29, 0.69))


def prediction_card():
    card = question_card(
        "Overall left or\nright pattern?", ("Yes", "No"),
        y=1.55, size=41, chip_size=34, max_w=5.15, left=0.80,
        chips_at=point(3.02, -0.48),
    )
    for chip in card.chips:
        chip[0].stretch_to_fit_width(2.05).stretch_to_fit_height(0.89)
        chip[0].set_fill(PANEL, opacity=1)
    card.chips.arrange(RIGHT, buff=0.33).move_to(point(3.20, -0.40))
    return card


def scan_limit():
    limit = boxed_label("Limit: resting scans only", TEXT, size=29, pad=0.28)
    limit.box.stretch_to_fit_height(0.78).set_fill("#264653", opacity=1)
    return limit.move_to(point(-3.38, -2.72))


def scan_finding():
    return T("No overall\npattern found", 43, GREEN).move_to(point(3.04, 0.42))


SURVEY = (
    ("Brain side explains learning", 64),
    ("Classical music improves\nreasoning", 59),
    ("Sugar reduces attention", 59),
    ("Only 10% of brain", 36),
)


def survey_chart():
    panel = plate(12.32, 5.98, 0, 0.13, PANEL, radius=0.27)
    title = T("Survey: general public group", 41, TEXT).move_to(point(0, 2.56))
    plot = Plot(box=(-0.35, 5.60, -2.06, 2.03), xr=(0, 100), yr=(0, 4),
                xticks=[(x, f"{x}%") for x in (0, 25, 50, 75, 100)],
                size=28, color=TEXT, stroke=2)
    rows = []
    for i, (name, percent) in enumerate(SURVEY):
        y = 1.57 - i * 0.96
        start = point(plot.pt(0, 0)[0], y)
        end = point(plot.pt(percent, 0)[0], y)
        bar = Rectangle(
            width=end[0] - start[0], height=0.52, stroke_width=0,
            fill_color=GOLD, fill_opacity=1,
        ).move_to((start + end) / 2)
        label = T(name, 28, TEXT).move_to(point(-5.75, y), aligned_edge=LEFT)
        value = M(f"{percent}%", 32, GOLD).next_to(bar, RIGHT, buff=0.23)
        rows.append((label, bar, value))
    return panel, title, plot, rows


class S00LinkAndQuestion(SpokenScene):
    def construct(self):
        lamp, beam = desk_lamp()
        cups = coded_cups()
        ad = study_ad()
        self.add(bench(), lamp, cups, ad, schematic())

        self.at("should you trust")
        self.play(ad.box.animate.set_stroke(RED, width=7).set_fill(RED, opacity=0.30), run_time=1.85)
        self.at("fair blind tests")
        self.play(cups.animate.shift(LEFT * 0.35), run_time=1.40)
        self.at("real effects")
        self.play(FadeOut(cups, shift=LEFT * 0.25), run_time=1.10)
        self.at("lamp company advertises")
        self.play(beam.animate.set_fill(BLUE, opacity=0.24), run_time=2.60)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Checking Health and Brain Claims"
    TITLE = "Red Flags, Repeats, and Brain Myths"

    def construct(self):
        lamp, beam = desk_lamp()
        beam.set_fill(BLUE, opacity=0.24)
        ad = study_ad(on=True)
        self.add(bench(), lamp, ad, schematic())
        lesson = T(self.LESSON, 28, TEXT).move_to(point(2.87, 2.56))
        title = T(self.TITLE.replace(" and ", "\nand "), 48, TEXT, font=TITLE_FONT).move_to(point(2.87, 1.44))
        self.play(FadeIn(lesson), FadeIn(title), run_time=0.40)
        self.wait(1.15)
        self.play(FadeOut(lesson), FadeOut(title), run_time=0.40)
        self.finish()


class S02ConflictOfInterest(SpokenScene):
    def construct(self):
        lamp, beam = desk_lamp()
        beam.set_fill(BLUE, opacity=0.24)
        zoom, _ = desk_lamp(zoom=True)
        ad = study_ad(on=True)
        seller, funder, link, flag, cloth, conflict, method = funding_diagram()
        self.add(bench(), lamp, ad, schematic())

        self.at("first ask who paid")
        self.play(Transform(lamp, zoom), FadeOut(ad), run_time=1.05)
        self.play(FadeIn(seller), run_time=0.52)
        self.at("a conflict of interest")
        self.play(GrowFromEdge(flag, DOWN), run_time=0.70)
        self.play(FadeIn(conflict), run_time=0.55)
        self.at("when the funder")
        self.play(FadeIn(funder), run_time=0.55)
        self.play(GrowFromEdge(link, LEFT), run_time=1.38)
        self.at("the claim looks true")
        self.play(cloth.animate.set_fill("#903C3F"), run_time=1.42)
        self.at("seller funding does")
        self.play(cloth.animate.set_fill("#562C32"), run_time=1.42)
        self.at("funded tests use")
        self.play(FadeIn(method, shift=UP * 0.12), run_time=1.28)
        self.at("still it is")
        self.play(cloth.animate.set_fill("#903C3F").set_stroke(RED, width=6), run_time=1.50)
        self.finish()


class S03Replication(SpokenScene):
    def construct(self):
        lamp, beam = desk_lamp(zoom=True)
        seller, funder, link, flag, cloth, conflict, method = funding_diagram()
        start_ring = volunteer_ring(2.75, 0.09, 1.27, BLUE)
        sample_mat = plate(3.19, 3.21, 2.75, 0.07, PANEL).set_z_index(-1)
        sample = T("15 students", 43, BLUE).move_to(point(2.75, 2.14))
        stations, rings, team_title, path, marks = team_stations()
        cloth.set_fill("#903C3F").set_stroke(RED, width=6)
        self.add(bench(), lamp, seller, funder, link, flag, conflict, method, schematic())

        self.at("check the study's limits")
        self.play(FadeOut(VGroup(seller, funder, link, flag, conflict, method)), run_time=0.63)
        self.play(GrowFromCenter(sample_mat), run_time=0.73)
        self.play(LaggedStart(*(GrowFromCenter(dot) for dot in start_ring), lag_ratio=0.12), run_time=1.42)
        self.at("from 15 students")
        self.play(FadeIn(sample), run_time=0.62)
        self.at("a lucky fluke")
        self.play(sample_mat.animate.set_fill("#654F2A"), start_ring.animate.set_color(GOLD), run_time=1.55)
        self.at("scientists repeat studies")
        self.play(FadeOut(sample), FadeOut(lamp), FadeOut(sample_mat), run_time=0.53)
        self.play(Transform(start_ring, rings[0].copy().set_color(BLUE)),
                  LaggedStart(*(GrowFromEdge(station, DOWN) for station in stations), lag_ratio=0.18),
                  run_time=2.45)
        self.at("that's replication")
        self.play(LaggedStart(*(GrowFromCenter(ring) for ring in rings[1:]), lag_ratio=0.54), run_time=2.40)
        self.at("outside the original study")
        self.play(FadeIn(team_title, shift=UP * 0.12), run_time=0.89)
        self.at("outside repeats test")
        self.play(Create(path), LaggedStart(*(
            AnimationGroup(station.animate.set_fill("#305247"), Create(mark))
            for station, mark in zip(stations, marks)
        ), lag_ratio=0.65), run_time=2.65)
        self.finish()


class S04MozartExample(SpokenScene):
    def construct(self):
        stations, rings, team_title, check_path, marks = team_stations(checked=True)
        rings[0].set_color(BLUE)
        panel, base, silence, bars, labels, review, evidence = music_comparison()
        early_label = T("Early report", 41, TEXT).move_to(point(0, 2.46))
        mozart = T("Mozart", 42, BLUE).move_to(point(-3.9, -1.11))
        task = VGroup(
            Square(side_length=0.83, color=BLUE, stroke_width=4, fill_opacity=0.46).rotate(PI / 6),
            Triangle(color=BLUE, stroke_width=4, fill_opacity=0.46).scale(0.50).rotate(-PI / 6),
            Square(side_length=0.83, color=BLUE, stroke_width=4, fill_opacity=0.46).rotate(PI / 3),
        ).arrange(RIGHT, buff=0.30).move_to(point(2.72, 0.24))
        task_label = T("Short spatial task", 39, BLUE).move_to(point(2.72, -1.11))
        note = T("♪", 122, BLUE).move_to(point(-3.9, 0.30))
        connection = Arrow(point(-2.33, 0.25), point(-0.01, 0.25), color=BLUE, stroke_width=5)
        illustration = VGroup(note, mozart, connection, task, task_label)
        self.add(bench(), stations, rings, team_title, check_path, marks, schematic())

        self.at("studies tested")
        self.play(FadeOut(VGroup(rings, team_title, check_path, marks)), run_time=0.45)
        self.play(Transform(stations, VGroup(
            plate(3.10, 3.18, -3.90, -0.19, PANEL),
            plate(2.10, 3.18, -1.10, -0.19, PANEL),
            plate(5.04, 3.18, 2.72, -0.19, PANEL),
        )), run_time=1.52)
        self.play(FadeIn(note), FadeIn(mozart), run_time=0.66)
        self.at("an early report")
        self.play(FadeIn(early_label), run_time=0.64)
        self.at("linked mozart")
        self.play(GrowArrow(connection), run_time=1.22)
        self.at("short task about shapes")
        self.play(
            LaggedStart(*(DrawBorderThenFill(shape) for shape in task), lag_ratio=0.32, run_time=1.65),
            FadeIn(task_label, run_time=0.50),
        )
        self.at("a review combined")
        self.play(FadeOut(early_label), FadeOut(illustration), run_time=0.42)
        self.play(ReplacementTransform(stations, panel), Create(base), run_time=0.50)
        self.at("39 studies")
        self.play(FadeIn(review, shift=UP * 0.16), run_time=1.22)
        self.at("people")
        self.play(FadeIn(silence), FadeIn(labels), run_time=1.13)
        self.at("mozart and other")
        self.play(*(grow_bar(bar, 1) for bar in bars), run_time=3.02)
        self.at("little evidence")
        self.play(FadeIn(evidence, shift=UP * 0.14), run_time=1.39)
        self.finish()


class S05FourChecks(SpokenScene):
    def construct(self):
        panel, base, silence, bars, labels, review, evidence = music_comparison()
        paper, title, rows = claim_card()
        self.add(bench(), panel, base, silence, bars, labels, review, evidence, schematic())

        self.at("turn those checks")
        self.play(FadeOut(VGroup(base, silence, labels, review, evidence)), run_time=0.48)
        self.play(ReplacementTransform(bars, paper), FadeOut(panel), run_time=1.44)
        self.play(FadeIn(title), run_time=0.56)

        for i, cue in enumerate(("story or fair test", "can they hide labels", "who paid", "did independent teams")):
            self.at(cue)
            row, label, tick = rows[i]
            self.play(GrowFromEdge(row, LEFT), run_time=0.51)
            self.play(FadeIn(label), run_time=0.44)
            self.play(Create(tick), run_time=0.63)

        self.at("trust a brain claim")
        self.play(rows[0][0].animate.set_fill(CHECK_ACTIVE), run_time=1.25)
        self.at("repeated tests")
        self.play(rows[3][0].animate.set_fill(CHECK_ACTIVE), run_time=1.35)
        self.at("funding or popularity")
        self.play(rows[2][0].animate.set_fill("#E8EEE6"), run_time=1.03)
        self.finish()


class S06NeuromythsTenPercent(SpokenScene):
    def construct(self):
        paper, title, rows = claim_card(active=(0, 3))
        rows[2][0].set_fill("#E8EEE6")
        card = VGroup(paper, title, rows)
        outline = brain()
        definition = T("Neuromyth", 49, RED).move_to(point(3.20, 1.03))
        false_belief = T("Widespread\nfalse belief", 35, TEXT).move_to(point(3.20, -0.14))
        myth = boxed_label("10% myth", RED, size=45, pad=0.30).move_to(point(3.18, 0.90))
        finding = ten_percent_finding()
        regions = active_brain_regions()
        self.add(bench(), card, schematic())

        self.at("many claims fail")
        self.play(FadeOut(card, shift=LEFT * 0.72), run_time=0.69)
        self.play(FadeIn(outline, shift=RIGHT * 0.47), run_time=1.85)
        self.at("a neuromyth is")
        self.play(Write(definition), run_time=1.03)
        self.at("widespread false belief")
        self.play(FadeIn(false_belief, shift=UP * 0.16), run_time=1.35)
        self.at("take the claim")
        self.play(FadeOut(definition), FadeOut(false_belief), run_time=0.48)
        self.at("use only 10")
        self.play(FadeIn(myth), run_time=1.16)
        self.at("brain scans and injury")
        self.play(swap(myth, finding, run_time=1.26), FadeIn(regions[0]), run_time=1.27)
        self.play(regions[0].animate.set_fill(opacity=0.34), FadeIn(regions[1]), run_time=0.68)
        self.at("people use far more")
        self.play(regions[1].animate.set_fill(opacity=0.34), FadeIn(regions[2]), run_time=0.85)
        self.finish()


class S07PredictLeftRight(SpokenScene):
    def construct(self):
        outline = brain()
        split = brain(split=True)
        finding = ten_percent_finding()
        regions = active_brain_regions()
        for region in regions[:2]:
            region.set_fill(opacity=0.34)
        claim = T("Left-brained\nor right-brained?", 41, RED).move_to(point(3.22, 1.12))
        scans = T("1,011 resting scans", 40, TEXT).move_to(point(3.23, 1.70))
        ages = T("Ages 7 to 29", 34, TEXT).move_to(point(3.23, 0.87))
        language = T("Language areas", 38, GREEN).move_to(point(3.23, 0.59))
        left = T("Stronger on the left", 32, TEXT).move_to(point(3.23, -0.18))
        network = language_network()
        patch = language_patch()
        card = prediction_card()
        self.add(bench(), outline, regions, finding, schematic())

        self.at("another claim labels")
        self.play(FadeOut(regions), swap(finding, claim, run_time=1.15), run_time=1.15)
        self.at("left")
        self.play(Transform(outline, split), run_time=1.66)
        self.at("researchers analyzed")
        self.play(FadeOut(claim), run_time=0.65)
        self.at("resting brain scans")
        self.play(Write(scans), run_time=2.4)
        self.at("people ages")
        self.play(FadeIn(ages, shift=UP * 0.13), run_time=1.70)
        self.at("some areas including")
        self.play(FadeOut(scans), FadeOut(ages), run_time=0.43)
        self.play(FadeIn(patch), run_time=0.68)
        self.at("language areas")
        self.play(FadeIn(language),
                  LaggedStart(*(GrowFromCenter(dot) for dot in network[1]), lag_ratio=0.22),
                  run_time=1.08)
        self.at("stronger connections")
        self.play(Create(network[0]), patch.animate.set_fill("#69955E"), run_time=1.18)
        self.play(FadeIn(left), run_time=0.67)
        self.at("did scans show")
        self.play(FadeOut(language), FadeOut(left), patch.animate.set_fill("#35644C"), run_time=0.46)
        self.play(FadeIn(card.question), run_time=0.85)
        self.play(FadeIn(card.chips, shift=UP * 0.44), run_time=2.03, rate_func=linear)
        self.finish()


class S08PredictPause(Scene):
    def construct(self):
        self.add(bench(), brain(split=True), language_patch(), language_network(), prediction_card(), schematic())
        self.wait(float(os.environ.get("KX_DURATION", "4.5")))


class S09RevealLeftRight(SpokenScene):
    def construct(self):
        outline = brain(split=True)
        network = language_network()
        patch = language_patch()
        card = prediction_card()
        no = card.chips[1]
        finding, limit = scan_finding(), scan_limit()
        self.add(bench(), outline, patch, network, card, schematic())

        self.at("some networks lean")
        self.play(patch.animate.set_fill("#78A36D"), network[0].animate.set_stroke(GREEN, width=10), run_time=0.37)
        self.play(patch.animate.set_fill("#35644C"), network[0].animate.set_stroke(GREEN, width=5), run_time=1.50)
        self.at("found no evidence")
        self.play(no[0].animate.set_fill(GREEN).set_stroke(GREEN),
                  no[1].animate.set_color(CHECK_INK), run_time=0.50)
        self.at("favoring either side")
        self.play(FadeOut(card), run_time=0.56)
        self.play(FadeIn(finding, shift=UP * 0.13), run_time=1.73)
        self.at("keep the studies limit")
        self.play(GrowFromEdge(limit.box, LEFT), run_time=0.89)
        self.play(FadeIn(limit.label), run_time=0.54)
        self.at("measured resting brain")
        self.play(patch.animate.set_fill("#78A36D"), network[0].animate.set_stroke(GREEN, width=9), run_time=1.42)
        self.at("not personality traits")
        self.play(limit.box.animate.set_stroke(TEAL, width=5).set_fill("#367885"),
                  patch.animate.set_fill("#35644C"),
                  network[0].animate.set_stroke(GREEN, width=5), run_time=2.14)
        self.finish()


class S10SurveyPublic(SpokenScene):
    def construct(self):
        outline = brain(split=True)
        patch = language_patch()
        network, finding, limit = language_network(), scan_finding(), scan_limit()
        limit.box.set_stroke(TEAL, width=5).set_fill("#367885")
        panel, title, plot, rows = survey_chart()
        self.add(bench(), outline, patch, network, finding, limit, schematic())

        self.at("even when tests disagree")
        self.play(FadeOut(patch), FadeOut(network), FadeOut(finding), FadeOut(limit), run_time=0.48)
        self.play(FadeOut(outline, shift=LEFT * 0.50), run_time=0.65)
        self.play(GrowFromEdge(panel, DOWN), run_time=1.53)
        self.at("survey's general public group")
        self.play(FadeIn(title), Create(plot.axes), run_time=0.77)
        self.play(Create(plot.ticks), FadeIn(plot.tick_labels), run_time=0.83)

        def reveal_row(row, cue, *alongside):
            label, bar, value = row
            self.at(cue, lead=0.67)
            self.play(grow_bar(bar, 0), FadeIn(label), FadeIn(value), *alongside, run_time=0.60)

        reveal_row(rows[0], "64 % backed")
        reveal_row(rows[1], "59 % agreed")
        music_label, music_bar, _ = rows[1]
        self.at("listening to classical music")
        self.play(music_label.animate.set_color(GOLD), music_bar.animate.set_fill("#FFE5A0"), run_time=0.65)
        reveal_row(rows[2], "the same share", music_label.animate.set_color(TEXT), music_bar.animate.set_fill(GOLD))
        reveal_row(rows[3], "36 % backed")
        self.finish()


class S11ReturnScopeHandoff(SpokenScene):
    def construct(self):
        panel, chart_title, plot, chart_rows = survey_chart()
        paper, title, rows = claim_card(active=(0, 3))
        count = T("3,877 U.S. online volunteers", 50, TEXT).move_to(point(0, 0.96))
        college = T("Some college experience", 42, TEXT).move_to(point(0, -0.37))
        question_back = Dot(point(0, 0.34), radius=1.30, color=GOLD)
        question = T("?", 191, "#2D2519", weight=BOLD).move_to(question_back)
        scope = boxed_label("Educational tool only", "#215760", size=42, pad=0.33)
        scope.move_to(point(0, 0.16))
        self.add(bench(), panel, chart_title, plot, *(m for row in chart_rows for m in row), schematic())

        self.at("survey included")
        self.play(FadeOut(VGroup(chart_title, plot, *(m for row in chart_rows for m in row))), run_time=0.61)
        self.at("3 ,877 online")
        self.play(FadeIn(count, shift=UP * 0.14), run_time=1.44)
        self.at("some college experience")
        self.play(FadeIn(college, shift=UP * 0.17), run_time=1.50)
        self.at("predict how often")
        self.play(FadeOut(count), FadeOut(college), run_time=0.52)
        self.play(GrowFromCenter(question_back), run_time=0.77)
        self.play(FadeIn(question), run_time=0.54)
        self.at("then check the table")
        self.play(question_back.animate.set_fill(PAPER), run_time=1.38)
        self.at("popularity never replaces")
        self.play(FadeOut(VGroup(question_back, question)), run_time=0.31)
        self.play(ReplacementTransform(panel, paper), run_time=0.71)
        self.play(FadeIn(title), run_time=0.47)
        self.at("fair repeated tests")
        self.play(LaggedStart(*(FadeIn(row) for row in rows), lag_ratio=0.22), run_time=1.55)
        self.at("for personal health choices")
        self.play(FadeOut(rows), run_time=0.46)
        self.play(GrowFromCenter(scope.box), run_time=0.61)
        self.play(FadeIn(scope.label), run_time=0.52)
        self.at("trusted adult or health")
        self.play(scope.box.animate.set_fill("#C5E7E7", opacity=1).set_stroke("#215760", width=5), run_time=1.58)
        self.finish()


class S12End(EndCard):
    LINE = "Trust claims backed by fair tests that independent teams have repeated."
