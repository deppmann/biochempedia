"""Patterns, Links, and What Watching Cannot Prove.

BLUE: descriptive observation. GOLD: measured scores and correlation.
TEAL: experimental manipulation. GREEN: controls. RED: error and bias.
The study stage, method lanes, plot and question are rebuilt at fixed coordinates.
"""
from bp_parts import *
from bp_style import EndCard

SLATE = "#263347"
OBSERVATION_SURFACE = "#204254"
CORRELATION_SURFACE = "#483923"
EXPERIMENT_SURFACE = "#1C454A"
ERROR_SURFACE = "#492D37"
TEXT_MUTED = "#B8C4D2"
ACTIVE_OBSERVATION = "#326579"
ACTIVE_CORRELATION = "#76582F"
ACTIVE_EXPERIMENT = "#306971"
ACTIVE_ERROR = "#754350"
CHOICE_SURFACE = "#596987"
METHODS = ("Record pattern", "Measure link", "Test cause")
METHOD_COLORS = (BLUE, GOLD, TEAL)
SURFACES = (OBSERVATION_SURFACE, CORRELATION_SURFACE, EXPERIMENT_SURFACE)


def p(x, y):
    return np.array([x, y, 0.0])


def heading(words, color=TEXT):
    return fit_text(words, max_w=10, size=41, min_size=32, color=color, weight=BOLD).move_to(p(-0.45, 3.24))


def surface(w, h, x, y, fill=SLATE, edge=None):
    return RoundedRectangle(
        width=w, height=h, corner_radius=0.19,
        fill_color=fill, fill_opacity=1,
        stroke_color=edge or fill, stroke_width=2 if edge else 0,
    ).move_to(p(x, y))


def schematic():
    return scope_tag(size=28, color=TEXT_MUTED)


def punching_bag():
    x = -3.75
    straps = VGroup(
        Line(p(x, 1.86), p(x - 0.63, 1.01), stroke_width=4, color=TEXT_MUTED),
        Line(p(x, 1.86), p(x + 0.63, 1.01), stroke_width=4, color=TEXT_MUTED),
    )
    body = surface(1.53, 2.83, x, -0.38, ERROR_SURFACE, RED)
    bands = VGroup(*[
        surface(1.49, 0.23, x, y, RED) for y in (0.69, -1.42)
    ])
    seam = Line(p(x + 0.46, 0.46), p(x + 0.46, -1.16), color=RED, stroke_width=2).set_opacity(0.55)
    return VGroup(straps, body, bands, seam)


def cake():
    x = 2.57
    platter = Ellipse(width=3.45, height=0.51, color=GOLD, fill_opacity=1, stroke_width=0).move_to(p(x, -1.24))
    base = surface(2.85, 1.62, x, -0.48, "#9E6845", GOLD)
    icing = surface(2.71, 0.34, x, 0.12, "#E9C88D")
    filling = Line(p(x - 1.34, -0.60), p(x + 1.34, -0.60), color="#E9C88D", stroke_width=5)
    candles = VGroup()
    for dx, height in [(-0.69, 0.53), (0.0, 0.77), (0.69, 0.53)]:
        stick = surface(0.14, height, x + dx, 0.40 + height / 2, TEXT)
        flame = Ellipse(width=0.14, height=0.27, color=GOLD, fill_opacity=1, stroke_width=0)
        flame.next_to(stick, UP, buff=0.07)
        candles.add(stick, flame)
    return VGroup(platter, base, icing, filling, candles)


def hook_picture(active=False):
    left = surface(6.0, 4.95, -3.17, -0.48, ACTIVE_ERROR if active else ERROR_SURFACE)
    right = surface(6.0, 4.95, 3.17, -0.48, ACTIVE_CORRELATION if active else CORRELATION_SURFACE)
    bag = punching_bag()
    meter = VGroup(*[
        surface(0.58, 0.27, -1.69, y, RED if i < 3 else ERROR_SURFACE, RED)
        for i, y in enumerate((-1.25, -0.86, -0.47, -0.08, 0.31))
    ])
    dessert = cake()
    energy = VGroup(*[
        Dot(p(x, y), radius=r, color=GOLD)
        for x, y, r in [(4.22, -0.61, 0.11), (4.53, -0.20, 0.13),
                        (4.87, 0.15, 0.14), (5.25, 0.42, 0.16)]
    ])
    return left, right, bag, meter, dessert, energy


def hook_questions():
    return VGroup(*[
        T("?", 53, "#FFB2A8", weight=BOLD).move_to(p(x, 1.27))
        for x in (-1.69, 5.34)
    ])


def energy_burst(energy):
    return LaggedStart(*[
        AnimationGroup(
            dot.animate(rate_func=there_and_back).shift(p(0.55 + i * 0.07, 0.28 + i * 0.08)),
        )
        for i, dot in enumerate(energy)
    ], lag_ratio=0.18)


def bag_hit(bag):
    # The bag swings in direct response to the narrated strike.
    return Succession(
        Rotate(bag, -0.19, about_point=p(-3.75, 1.86), run_time=0.34),
        Rotate(bag, 0.27, about_point=p(-3.75, 1.86), run_time=0.62),
        Rotate(bag, -0.11, about_point=p(-3.75, 1.86), run_time=0.48),
        Rotate(bag, 0.03, about_point=p(-3.75, 1.86), run_time=0.36),
    )


def phone(color=TEXT_MUTED):
    shell = surface(0.61, 1.03, 0, 0, BG, color)
    screen = surface(0.41, 0.62, 0, 0.06, color)
    button = Dot(p(0, -0.37), radius=0.042, color=color)
    return VGroup(shell, screen, button)


def eye_icon():
    left, right = p(-1.37, 0), p(1.37, 0)
    eye = VGroup(
        ArcBetweenPoints(left, right, angle=-1.22, color=BLUE, stroke_width=5),
        ArcBetweenPoints(left, right, angle=1.22, color=BLUE, stroke_width=5),
        Circle(radius=0.37, color=BLUE, fill_opacity=1, stroke_width=0),
        Circle(radius=0.14, color=OBSERVATION_SURFACE, fill_opacity=1, stroke_width=0),
    )
    return eye


def link_icon():
    a, b = p(-0.91, -0.65), p(0.91, 0.65)
    return VGroup(Line(a, b, color=GOLD, stroke_width=7),
                  Dot(a, radius=0.31, color=GOLD),
                  Dot(b, radius=0.31, color=GOLD))


def switch_icon():
    track = surface(2.28, 1.13, 0, 0, BG, TEAL)
    knob = Dot(p(-0.55, 0), radius=0.37, color=TEAL)
    return VGroup(track, knob)


def method_lanes(experiment_on=False):
    lanes = []
    for x, name, color, fill, icon in zip((-4.17, 0, 4.17), METHODS, METHOD_COLORS,
                                         SURFACES, (eye_icon(), link_icon(), switch_icon())):
        card = surface(3.91, 5.56, x, -0.23, fill)
        label = T(name, 33, color, weight=BOLD).move_to(p(x, 1.9))
        icon.move_to(p(x, 0.18))
        lanes.append(VGroup(card, label, icon))
    if experiment_on:
        lanes[2][0].set_fill(ACTIVE_EXPERIMENT, 1)
        lanes[2][2][1].shift(RIGHT * 1.10)
    return lanes


def lane_outline(lane, color):
    return surface(3.91, 5.56, lane.get_x(), -0.23, SLATE, color).set_fill(opacity=0)


def pedestrian():
    limbs = VGroup(
        Line(p(0, 0.53), p(0, -0.08)),
        Line(p(-0.25, 0.05), p(0, 0.42)),
        Line(p(0, 0.42), p(0.31, 0.18)),
        Line(p(0, -0.08), p(-0.27, -0.51)),
        Line(p(0, -0.08), p(0.30, -0.44)),
    ).set_stroke(BLUE, 6)
    return VGroup(limbs, Dot(p(0, 0.78), radius=0.18, color=BLUE))


def observation_header():
    title = T(METHODS[0], 37, BLUE, weight=BOLD).move_to(p(-3.96, 3.17))
    other_methods = VGroup(
        boxed_label(METHODS[1], GOLD, size=28, fill_opacity=0.08).move_to(p(1.93, 3.17)),
        boxed_label(METHODS[2], TEAL, size=28, fill_opacity=0.08).move_to(p(4.65, 3.17)),
    )
    return VGroup(title, other_methods)


def observation_panel():
    return surface(12.18, 5.51, 0, -0.26, OBSERVATION_SURFACE)


def observation_street():
    road = surface(11.32, 2.06, 0, -0.02, "#2B3B4D")
    stripes = VGroup(*[
        surface(0.13, 1.71, x, -0.02, "#54667A") for x in np.linspace(-2.08, 2.08, 9)
    ])
    people = VGroup(*[
        pedestrian().move_to(p(x, y)) for x, y in [(-4.55, -0.23), (-2.82, 0.12), (-1.15, -0.19)]
    ])
    return road, stripes, people


def checklist():
    page = surface(4.55, 3.48, 0, -0.38, SLATE, BLUE)
    rows, checks = VGroup(), VGroup()
    for y in (0.48, -0.36, -1.20):
        box = Square(side_length=0.39, color=BLUE, stroke_width=3).move_to(p(-1.38, y))
        line = Line(p(-0.92, y), p(1.41, y), color=TEXT_MUTED, stroke_width=4)
        rows.add(VGroup(box, line))
        mark = VMobject(color=BLUE, stroke_width=5)
        mark.set_points_as_corners([p(-1.51, y), p(-1.40, y - 0.1), p(-1.21, y + 0.13)])
        checks.add(mark)
    return page, rows, checks


def observation_results(count):
    count_panel = surface(4.9, 3.49, -3.0, -0.37, SLATE)
    numerical = counter("{:.0f}", count, p(-3.02, -0.18), size=79, color=BLUE)
    quantitative = VGroup(
        T("Quantitative", 33, BLUE).move_to(p(-3, 0.85)),
        T("Numbers", 28).move_to(p(-3, -1.45)),
    )
    note_panel = surface(4.9, 3.49, 3.0, -0.37, SLATE)
    note = VGroup(*[
        Line(p(1.65, y), p(x, y), color=BLUE, stroke_width=5)
        for x, y in [(4.38, 0.15), (4.00, -0.20), (3.48, -0.55)]
    ])
    qualitative = VGroup(
        T("Qualitative", 33, BLUE).move_to(p(3, 0.85)),
        T("Words", 28).move_to(p(3, -1.45)),
    )
    return count_panel, numerical, quantitative, note_panel, note, qualitative


READING_Y = 0.90
TRUE_WEIGHT_Y = -0.95


def measurement_board():
    card = surface(12.2, 5.5, 0, -0.25, SLATE)
    track = surface(0.74, 4.37, -3.9, -0.26, BG, BLUE)
    graduations = VGroup(*[
        Line(p(-4.18, y), p(-4.03 if i % 2 else -3.91, y), color=BLUE, stroke_width=3)
        for i, y in enumerate(np.linspace(-2.18, 1.67, 13))
    ])
    readings = VGroup(*[
        surface(0.92, 3.62, x, -0.26, "#283E52")
        for x in (-2.68, -1.40, -0.12)
    ])
    marks = VGroup(*[
        surface(0.73, 0.16, reading.get_x(), READING_Y, BLUE)
        for reading in readings
    ])
    offsets = VGroup(*[
        surface(0.62, READING_Y - TRUE_WEIGHT_Y - 0.19, reading.get_x(),
                (TRUE_WEIGHT_Y + READING_Y) / 2 - 0.02, "#A2645F")
        for reading in readings
    ])
    true_weight = T("True weight", 31).move_to(p(0.59, -2.48))
    leader = DashedLine(p(true_weight.get_x(), TRUE_WEIGHT_Y), true_weight.get_top() + UP * 0.18,
                        color=TEXT, stroke_width=4)
    reference = VGroup(
        DashedLine(p(-3.39, TRUE_WEIGHT_Y), p(1.64, TRUE_WEIGHT_Y), color=TEXT, stroke_width=4),
        VGroup(leader, true_weight),
    )
    scale = VGroup(track, graduations, readings, offsets, marks, reference)
    return card, scale


SCALE_FILL = "#456680"
READING_FILL = "#37778F"
QUESTION_FOCUS = "#745831"


def measurement_checks():
    reliable_panel = surface(4.18, 1.72, 3.85, 1.41, OBSERVATION_SURFACE)
    reliable = T("Reliability", 38, BLUE, weight=BOLD).move_to(p(3.85, 1.69))
    repeated = T("Consistent readings", 30).move_to(p(3.85, 1.09))
    validity_panel = surface(4.18, 2.20, 3.85, -0.82, "#435065")
    valid = T("Validity", 38, weight=BOLD).move_to(p(3.85, -0.36))
    low_validity = T("Low validity", 38, weight=BOLD).move_to(valid)
    offset = T("+5 kg offset", 31).move_to(p(3.85, -1.18))
    bracket = VGroup(
        Line(p(1.32, TRUE_WEIGHT_Y), p(1.32, READING_Y), color=RED, stroke_width=4),
        Line(p(1.14, TRUE_WEIGHT_Y), p(1.50, TRUE_WEIGHT_Y), color=RED, stroke_width=4),
        Line(p(1.14, READING_Y), p(1.50, READING_Y), color=RED, stroke_width=4),
    )
    return reliable_panel, reliable, repeated, validity_panel, valid, low_validity, offset, bracket


STUDY = ("Study hours", "Quiz scores")
COATS = ("Outdoor temperature", "Winter coat sales")
SCORES = ("First score", "Second score")
SLEEP = ("Late-night phone use", "Sleep hours")

# Schematic pairs. An orthogonal residual gives the standardized scores the
# requested Pearson r, so the dots and marker describe exactly the same sample.
_X = np.array([-1.68, -1.43, -1.22, -0.96, -0.75, -0.49, -0.22, -0.03,
               0.15, 0.36, 0.62, 0.85, 1.04, 1.29, 1.5, 1.68])
_X = (_X - _X.mean()) / _X.std()
_NOISE = np.array([0.2, 1.0, -1.2, 0.5, 1.6, -0.6, -1.0, 0.85,
                   -0.38, -1.52, 0.35, 1.2, -0.75, 1.1, -0.9, 0.3])
_NOISE -= _NOISE.mean() + np.mean(_NOISE * _X) * _X
_NOISE /= _NOISE.std()
_STUDY_X = 0.5 + 0.25 * _X


def sample_y(r):
    return 0.52 + 0.212 * (r * _X + np.sqrt(max(0, 1 - r * r)) * _NOISE)


def scatter(labels):
    x_label, y_label = labels
    plot = Plot(box=(-5.57, 4.15, -1.42, 2.18), xr=(0, 1), yr=(0, 1),
                xlabel=x_label, ylabel=y_label, color=TEXT_MUTED, label_size=30)
    plot.xlabel.set_color(TEXT)
    plot.ylabel.set_color(TEXT)
    field = surface(10.25, 3.87, -0.73, 0.365, CORRELATION_SURFACE)
    plot.xlabel.shift(DOWN * 0.06)
    plot.ylabel.shift(UP * 0.06)
    grid = VGroup(*[
        Line(plot.pt(0, y), plot.pt(1, y), color="#6E593A", stroke_width=1.8)
        for y in (0.25, 0.5, 0.75, 1)
    ], *[
        Line(plot.pt(x, 0), plot.pt(x, 1), color="#6E593A", stroke_width=1.8)
        for x in (0.25, 0.5, 0.75, 1)
    ])
    return plot, VGroup(field, grid)


def point_cloud(plot, tracker):
    dots = VGroup(*[Dot(radius=0.096, color=GOLD) for _ in _STUDY_X])

    def place_points(group):
        for dot, x, y in zip(group, _STUDY_X, sample_y(tracker.get_value())):
            dot.move_to(plot.pt(x, y))

    return dots.add_updater(place_points, call_updater=True)


def fitted_line(plot, r):
    slope, intercept = np.polyfit(_STUDY_X, sample_y(r), 1)
    ends = np.array([_STUDY_X.min(), _STUDY_X.max()])
    return Line(*(plot.pt(x, slope * x + intercept) for x in ends),
                color="#F2CE83", stroke_width=9)


def correlation_rail(tracker):
    def location(value):
        return p(-0.67 + 4.13 * value, -2.8)
    band = surface(9.70, 1.30, -0.67, -2.79, SLATE)
    base = Line(location(-1), location(1), color=GOLD, stroke_width=4)
    marks = VGroup(*[
        Line(location(v) + UP * 0.085, location(v) + DOWN * 0.09, color=GOLD, stroke_width=3)
        for v in (-1, 0, 1)
    ])
    values = VGroup(*[
        M(label, 28, TEXT_MUTED).move_to(location(v) + DOWN * 0.32)
        for v, label in [(-1, "−1.0"), (0, "0"), (1, "+1.0")]
    ])
    title = T("Correlation r", 28, GOLD, weight=BOLD).move_to(p(-0.67, -2.32))
    marker = Triangle(color="#FFE0A1", fill_opacity=1, stroke_width=0).scale(0.105).rotate(PI)
    marker.add_updater(lambda m: m.move_to(location(tracker.get_value()) + UP * 0.14), call_updater=True)
    return VGroup(band, base, marks, values, title), marker, location


def plot_world(labels, r):
    tracker = ValueTracker(r)
    plot, field = scatter(labels)
    dots = point_cloud(plot, tracker)
    rail, marker, location = correlation_rail(tracker)
    return tracker, plot, field, dots, rail, marker, location


def axis_names(labels):
    other, _ = scatter(labels)
    return other.xlabel, other.ylabel


def prediction_card():
    card = question_card("Strong link proves cause?", y=3.29, size=38, max_w=9.3)
    card.add_to_back(surface(7.7, 0.82, -0.50, 3.29, CORRELATION_SURFACE))
    choices = VGroup()
    for answer, y in [("Yes", 1.27), ("No", 0.28)]:
        marker = Circle(radius=0.14, color=TEXT_MUTED, stroke_width=3).move_to(p(4.99, y))
        label = T(answer, 31).next_to(marker, RIGHT, buff=0.23)
        choices.add(VGroup(marker, label).set_z_index(2))
    plate = surface(2.12, 2.91, 5.67, 0.77, SLATE)
    return card, choices, plate


def causal_panel():
    return surface(12.22, 5.56, 0, -0.24, "#222630")


def causal_blocks(labels):
    blocks = VGroup()
    for x, label in zip((-3.65, 3.65), labels):
        block = boxed_label(label, GOLD, size=33, min_size=30, box=(4.36, 1.65))
        block.box.set_fill(CORRELATION_SURFACE, opacity=1)
        blocks.add(block.move_to(p(x, -0.55)))
    return blocks


def causal_arrow(start, end, dashed=True):
    start, end = np.asarray(start), np.asarray(end)
    direction = (end - start) / np.linalg.norm(end - start)
    tip = ArrowTriangleFilledTip(length=0.34, width=0.32, color=RED)
    tip.rotate(np.arctan2(direction[1], direction[0]) - tip.tip_angle)
    tip.shift(end - tip.tip_point)
    line_class = DashedLine if dashed else Line
    return VGroup(line_class(start, end - 0.24 * direction, color=RED, stroke_width=7), tip)


def weather_sun():
    center = p(0, 1.72)
    disk = Dot(center, radius=0.43, color=RED)
    rays = VGroup(*[
        Line(center + 0.55 * d, center + 0.74 * d, color=RED, stroke_width=4)
        for d in (p(np.cos(v), np.sin(v)) for v in np.arange(8) * TAU / 8)
    ])
    return VGroup(disk, rays)


class S00Hook(SpokenScene):
    def construct(self):
        left, right, bag, meter, dessert, energy = hook_picture()
        self.add(left, right, bag, meter, dessert, energy, heading("Cause or coincidence?"), schematic())
        self.at("hits a punching")
        self.play(bag_hit(bag), left.animate.set_fill(ACTIVE_ERROR, 1))
        self.at("birthday cake")
        self.play(left.animate.set_fill(ERROR_SURFACE, 1), right.animate.set_fill(ACTIVE_CORRELATION, 1),
                  run_time=0.83)
        self.at("sprint around the yard")
        self.play(energy_burst(energy), run_time=1.72)
        self.at("bag calm anger")
        self.play(left.animate.set_fill(ACTIVE_ERROR, 1), right.animate.set_fill(CORRELATION_SURFACE, 1),
                  run_time=1.15)
        self.at("sugar spark sprinting")
        self.play(energy_burst(energy), left.animate.set_fill(ERROR_SURFACE, 1),
                  right.animate.set_fill(ACTIVE_CORRELATION, 1), run_time=1.67)
        self.at("real cause from coincidence")
        self.play(left.animate.set_fill(ACTIVE_ERROR, 1),
                  LaggedStart(*[FadeIn(mark) for mark in hook_questions()], lag_ratio=0.44),
                  run_time=1.25)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Patterns, Links, and What Watching Cannot Prove"
    LESSON = "Research Designs: Describing, Correlating and Experimenting"

    @classmethod
    def labels(cls):
        title = fit_text(cls.TITLE, max_w=11.2, size=43, min_size=34, font=TITLE_FONT)
        title.move_to(p(-0.27, 3.22))
        lesson = T(cls.LESSON, 28, TEXT_MUTED).move_to(p(-0.27, 2.53))
        return title, lesson

    def construct(self):
        self.add(*hook_picture(active=True), hook_questions(), schematic(), *self.labels())
        self.wait(self.narration_s)


class S02ThreeQuestions(SpokenScene):
    def construct(self):
        previous = VGroup(*hook_picture(active=True), hook_questions())
        lanes = method_lanes()
        frames = [lane_outline(lane, color) for lane, color in zip(lanes, METHOD_COLORS)]
        title, lesson = S01Title.labels()
        self.add(previous, title, lesson, schematic())
        self.at("matching the research design")
        self.play(FadeOut(previous, title, lesson), run_time=0.48)
        self.play(LaggedStart(*[FadeIn(lane) for lane in lanes], lag_ratio=0.23), run_time=1.74)

        self.at("asking how often")
        photo_phone = phone(BLUE).move_to(p(-5.40, -1.77))
        self.play(Create(frames[0]), FadeIn(photo_phone),
                  lanes[0][0].animate.set_fill(ACTIVE_OBSERVATION, 1), run_time=0.86)
        self.at("check phones at lunch")
        self.play(photo_phone.animate.move_to(p(-4.17, -1.69)), run_time=1.12)
        self.at("calls for a snapshot")
        corners = SurroundingRectangle(photo_phone, color=BLUE, buff=0.15, stroke_width=3)
        self.play(Create(corners), run_time=0.68)

        self.at("do study hall")
        link_phone = phone(GOLD).move_to(p(-0.97, -1.76))
        score = VGroup(surface(1.19, 1.39, 1.00, -1.72, CORRELATION_SURFACE, GOLD), *[
            Line(p(0.72, y), p(1.28, y), color=GOLD, stroke_width=4)
            for y in (-1.40, -1.70, -2.0)
        ])
        self.play(FadeOut(frames[0], corners, photo_phone), Create(frames[1]), FadeIn(link_phone),
                  lanes[0][0].animate.set_fill(OBSERVATION_SURFACE, 1),
                  lanes[1][0].animate.set_fill(ACTIVE_CORRELATION, 1), run_time=0.99)
        self.at("track quiz scores")
        self.play(FadeIn(score), run_time=0.68)
        self.at("asks about a link")
        link_line = Line(p(-0.54, -1.76), p(0.31, -1.76), color=GOLD, stroke_width=7)
        self.play(Create(link_line),
                  lanes[1][0].animate.set_fill("#8C6839", 1),
                  lanes[1][1].animate.set_color(TEXT),
                  score[0].animate.set_fill("#594226", 1), run_time=1.12)

        self.at("controlled experiment")
        self.play(FadeOut(frames[1], link_phone, score, link_line), Create(frames[2]),
                  lanes[1][0].animate.set_fill(CORRELATION_SURFACE, 1),
                  lanes[1][1].animate.set_color(GOLD),
                  lanes[2][0].animate.set_fill(ACTIVE_EXPERIMENT, 1), run_time=0.72)
        self.at("changes phone access")
        self.play(lanes[2][2][1].animate.shift(RIGHT * 1.10), run_time=1.16)
        self.finish()


class S03DescriptiveMethods(SpokenScene):
    def construct(self):
        lanes = method_lanes(experiment_on=True)
        experiment_frame = lane_outline(lanes[2], TEAL)
        stage = observation_panel()
        road, stripes, people = observation_street()
        self.add(*lanes, experiment_frame, schematic())
        self.at("descriptive research")
        self.play(FadeOut(lanes[0][1], lanes[0][2], *lanes[1:], experiment_frame),
                  ReplacementTransform(lanes[0][0], stage), run_time=0.52)
        self.play(FadeIn(road, stripes), FadeIn(observation_header()), run_time=0.64)
        self.at("records natural behavior")
        self.play(LaggedStart(*[FadeIn(walker) for walker in people], lag_ratio=0.25), run_time=0.74)
        self.play(LaggedStart(*[walker.animate.shift(p(2.90, 0)) for walker in people],
                              lag_ratio=0.13), run_time=2.9, rate_func=linear)

        observe = T("Naturalistic observation", 33, BLUE).move_to(p(0, 1.65))
        lens = Ellipse(width=7.6, height=2.5, color=BLUE, stroke_width=3).move_to(p(0.03, -0.09))
        self.at("naturalistic observation")
        self.play(Create(lens), run_time=0.87)
        self.at("watches everyday actions")
        walk = RIGHT * 0.95
        self.play(FadeIn(observe), people.animate.shift(walk), lens.animate.shift(walk), run_time=1.28)

        focus = people[1]
        spotlight = Ellipse(width=1.43, height=1.64, color=BLUE, stroke_width=4).move_to(focus)
        study = T("Case study", 34, BLUE).move_to(observe)
        self.at("case study examines")
        self.play(Transform(lens, spotlight), people[0].animate.set_opacity(0.27),
                  people[2].animate.set_opacity(0.27), run_time=1.25)
        self.at("individuals or small groups")
        self.play(swap(observe, study), run_time=0.68)
        self.play(Indicate(focus[1], color=TEXT, scale_factor=1.16), run_time=0.75)

        page, rows, checks = checklist()
        survey = T("Survey", 34, BLUE).move_to(observe)
        self.at("surveys ask structured")
        self.play(FadeOut(lens, people, study, road, stripes), run_time=0.53)
        self.play(FadeIn(page), LaggedStart(*[Create(row) for row in rows], lag_ratio=0.20),
                  run_time=0.62)
        self.at("questions of many")
        self.play(FadeIn(survey), LaggedStart(*[Create(mark) for mark in checks],
                                            lag_ratio=0.34), run_time=1.28)

        self.at("counting actions gives")
        n = ValueTracker(0)
        count_panel, numerical, quantitative, note_panel, note, qualitative = observation_results(n)
        self.play(FadeOut(page, rows, checks, survey), run_time=0.42)
        self.play(FadeIn(count_panel, quantitative), run_time=0.55)
        self.add(numerical)
        self.play(n.animate.set_value(3), run_time=1.24, rate_func=linear)
        self.at("while open notes")
        self.play(FadeIn(note_panel), LaggedStart(*[Create(line) for line in note], lag_ratio=0.18),
                  run_time=0.90)
        self.at("add qualitative context")
        self.play(FadeIn(qualitative), run_time=0.62)
        self.finish()


class S04ReliabilityValidity(SpokenScene):
    def construct(self):
        stage, header = observation_panel(), observation_header()
        results = observation_results(ValueTracker(3))
        self.add(stage, header, *results, schematic())
        card, scale = measurement_board()
        track, graduations, readings, offsets, marks, reference = scale
        reliable_panel, reliable, repeated, validity_panel, valid, low_validity, offset, bracket = measurement_checks()
        self.at("before trusting any count")
        self.play(Indicate(results[1], color=TEXT, scale_factor=1.09), run_time=0.85)
        self.at("check the measuring tool")
        self.play(FadeOut(header, *results), ReplacementTransform(stage, card), run_time=0.50)
        self.play(FadeIn(track, readings), run_time=0.50)
        self.play(LaggedStart(*[Create(mark) for mark in graduations], lag_ratio=0.11), run_time=0.95)

        self.at("reliability means")
        self.play(FadeIn(reliable_panel, reliable), run_time=0.67)
        self.at("readings stay consistent")
        self.play(LaggedStart(*[
            AnimationGroup(FadeIn(mark, shift=UP * 0.6), reading.animate.set_fill(READING_FILL, 1))
            for mark, reading in zip(marks, readings)
        ], lag_ratio=0.89), run_time=1.93)
        self.at("repeated checks")
        self.play(FadeIn(repeated), run_time=0.66)

        self.at("validity means")
        self.play(FadeIn(validity_panel, valid), run_time=0.65)
        self.at("actually measures")
        self.play(Create(reference[0]), track.animate.set_fill(SCALE_FILL, 1), run_time=0.86)
        self.at("what it claims")
        self.play(FadeIn(reference[1]), run_time=0.73)

        self.at("reading 5 kg")
        self.play(Create(bracket), *[GrowFromEdge(band, DOWN) for band in offsets], run_time=1.05)
        self.play(FadeIn(offset), run_time=0.61)
        self.at("so it is reliable")
        self.play(reliable_panel.animate.set_fill(ACTIVE_OBSERVATION, 1), run_time=0.96)
        self.at("yet not valid")
        self.play(swap(valid, low_validity),
                  validity_panel.animate.set_fill(ACTIVE_ERROR, 1), run_time=0.74)
        self.finish()


class S05CorrelationR(SpokenScene):
    def construct(self):
        card, scale = measurement_board()
        scale[0].set_fill(SCALE_FILL, 1)
        scale[2].set_fill(READING_FILL, 1)
        reliable_panel, reliable, repeated, validity_panel, _, low_validity, offset, bracket = measurement_checks()
        reliable_panel.set_fill(ACTIVE_OBSERVATION, 1)
        validity_panel.set_fill(ACTIVE_ERROR, 1)
        checks = VGroup(reliable_panel, reliable, repeated, validity_panel, low_validity, offset, bracket)
        self.add(card, scale, checks, schematic())
        tracker, plot, field, dots, rail, marker, location = plot_world(STUDY, 0.58)
        self.at("next")
        self.play(FadeOut(scale, checks), run_time=0.34)
        self.play(ReplacementTransform(card, field[0]), FadeIn(field[1]), Create(plot.axes),
                  run_time=0.61)
        self.at("measures two things")
        self.play(FadeIn(plot.xlabel), FadeIn(plot.ylabel), run_time=0.78)
        sources = VGroup(*[
            Dot(p(4.82 + (i % 3) * 0.59, 1.82 - (i // 3) * 0.56), radius=0.19, color=BLUE)
            for i in range(len(dots))
        ])
        self.at("in the same people")
        self.play(LaggedStart(*[FadeIn(source) for source in sources], lag_ratio=0.11), run_time=1.44)

        self.at("a scatterplot graphs")
        self.play(LaggedStart(*[
            Transform(source, dot.copy().clear_updaters()) for source, dot in zip(sources, dots)
        ], lag_ratio=0.070), run_time=2.48)
        self.remove(*sources)
        self.add(dots)
        person = T("Each dot =\none person", 28, GOLD).move_to(p(5.56, 0.17))
        self.at("as one dot")
        self.play(FadeIn(person), run_time=0.70)

        self.at("correlation coefficient")
        self.play(FadeOut(person), FadeIn(rail[0]), Create(rail[1]), FadeIn(rail[4]), run_time=1.39)
        neg_span, pos_span = [
            surface(4.10, 0.37, location(v)[0], location(v)[1], ACTIVE_CORRELATION)
            for v in (-0.5, 0.5)
        ]
        for part in rail[1:]:
            part.set_z_index(2)
        marker.set_z_index(2)
        self.at("negative one")
        self.play(GrowFromEdge(neg_span, RIGHT), FadeIn(rail[3][0]), Create(rail[2][0]),
                  run_time=0.65)
        self.at("positive one")
        self.play(GrowFromEdge(pos_span, LEFT), FadeIn(rail[3][2]), Create(rail[2][2]),
                  run_time=0.63)
        self.play(FadeIn(rail[3][1]), Create(rail[2][1]), run_time=0.48)

        self.at("it summarizes")
        self.play(FadeIn(marker), FadeOut(neg_span, pos_span), run_time=0.52)
        path = fitted_line(plot, tracker.get_value())
        self.at("straight line link")
        self.play(Create(path), run_time=1.13)
        self.at("direction and strength")
        self.play(FadeIn(heading("Direction and strength", GOLD)), run_time=0.67)
        self.finish()


class S06DirectionStrength(SpokenScene):
    def construct(self):
        tracker, plot, field, dots, rail, marker, location = plot_world(STUDY, 0.58)
        path = fitted_line(plot, tracker.get_value())
        previous = heading("Direction and strength", GOLD)
        self.add(field, plot, dots, rail, marker, path, previous, schematic())
        self.at("a positive sign")
        self.play(FadeOut(path, previous), tracker.animate.set_value(0.96), run_time=2.14)
        self.at("rise together")
        headline = heading("Positive · rise together", GOLD)
        self.play(FadeIn(headline), run_time=0.75)

        self.at("a negative sign")
        coat_x, coat_y = axis_names(COATS)
        self.play(FadeOut(headline), swap(plot.xlabel, coat_x), swap(plot.ylabel, coat_y),
                  tracker.animate.set_value(-0.96), run_time=2.08)
        self.at("move oppositely")
        negative = heading("Negative · move oppositely", GOLD)
        self.play(FadeIn(negative), run_time=0.78)

        self.at("strength is distance")
        strength = heading("Distance from zero = strength", GOLD)
        self.play(swap(negative, strength), run_time=0.82)
        branches = VGroup(*[
            Line(location(0.055 * value), location(value), color="#FFE0A1", stroke_width=7)
            for value in (-1, 1)
        ])
        self.play(*[Create(branch) for branch in branches], run_time=1.63)

        self.at("near either end")
        path = fitted_line(plot, tracker.get_value())
        self.play(Create(path), run_time=1.50)

        self.at("temperature and coat")
        self.play(coat_x.animate.set_color(GOLD), coat_y.animate.set_color(GOLD),
                  FadeOut(branches), run_time=0.88)
        self.at("tight downward link")
        self.play(ShowPassingFlash(path.copy().set_stroke(TEXT, 6), time_width=0.37),
                  run_time=1.17)

        self.at("near zero means")
        loose = heading("Little straight-line link", GOLD)
        first_score, second_score = axis_names(SCORES)
        self.play(FadeOut(path), swap(strength, loose), tracker.animate.set_value(0),
                  swap(coat_x, first_score), swap(coat_y, second_score),
                  run_time=1.85)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        tracker, plot, field, dots, rail, marker, _ = plot_world(SCORES, 0)
        previous = heading("Little straight-line link", GOLD)
        self.add(field, plot, dots, rail, marker, previous, schematic())
        self.at("picture a scatterplot")
        phone_use, sleep_hours = axis_names(SLEEP)
        self.play(FadeOut(previous), swap(plot.xlabel, phone_use), swap(plot.ylabel, sleep_hours),
                  field[0].animate.set_fill("#57472F", 1), run_time=1.18)

        self.at("suppose the dots")
        self.play(tracker.animate.set_value(-0.96), run_time=2.03)
        line = fitted_line(plot, -0.96)
        self.at("one score predicts")
        self.play(Create(line), run_time=1.55)
        card, choices, plate = prediction_card()
        self.at("does that strong correlation")
        self.play(FadeIn(card), run_time=0.67)
        self.at("prove scrolling causes")
        self.play(FadeIn(plate), LaggedStart(*[FadeIn(choice) for choice in choices], lag_ratio=0.55),
                  run_time=1.45)
        self.at("shorter sleep")
        self.play(plate.animate.set_fill(CHOICE_SURFACE, 1), card[0].animate.set_fill(QUESTION_FOCUS, 1),
                  run_time=1.82, rate_func=linear)
        self.finish()


def held_prediction():
    tracker, plot, field, dots, rail, marker, _ = plot_world(SLEEP, -0.96)
    line = fitted_line(plot, tracker.get_value())
    field[0].set_fill("#57472F", 1)
    card, choices, plate = prediction_card()
    card[0].set_fill(QUESTION_FOCUS, 1)
    plate.set_fill(CHOICE_SURFACE, 1)
    return field, plot, dots, rail, marker, line, card, plate, choices


class S08PredictPause(Scene):
    def construct(self):
        config.background_color = BG
        self.camera.background_color = BG
        self.add(*held_prediction(), schematic())
        self.wait(4.5)


class S09RevealDirectionality(SpokenScene):
    def construct(self):
        field, plot, dots, rail, marker, trend, card, plate, choices = held_prediction()
        _, no = choices
        # The aligner transcribes the spoken "No" as "Now," at the first onset.
        self.at("now")
        plate.set_fill(ERROR_SURFACE, 1)
        no[0].set_fill(RED, 1).set_stroke(RED)
        no[1].set_color("#FFAA9D")
        self.add(field, plot, dots, rail, marker, trend, card, plate, no, schematic())

        self.at("descriptive studies record")
        record = boxed_label(METHODS[0], BLUE, size=28).move_to(p(-2.30, 3.32))
        measure = boxed_label(METHODS[1], GOLD, size=28).move_to(p(2.24, 3.32))
        self.play(FadeOut(card), field[0].animate.set_fill("#4D452F", 1), run_time=0.46)
        self.play(FadeIn(record), run_time=0.77)
        self.at("and correlations measure")
        self.play(FadeIn(measure), field[0].animate.set_fill("#665435", 1), run_time=0.76)
        self.at("neither design proves")
        rule = heading("Neither proves cause", RED)
        self.play(FadeOut(record, measure), field[0].animate.set_fill("#453C2C", 1), run_time=0.54)
        self.play(FadeIn(rule), run_time=0.85)

        self.at("the directionality problem")
        blocks = causal_blocks(("Phone use", "Sleep hours"))
        recenter = RIGHT * 0.73
        # The point updater uses the original plot coordinates, which stay fixed.
        dots.clear_updaters()
        self.play(FadeOut(no, plate, rule, rail, marker, plot.xlabel, plot.ylabel, field[1]),
                  Transform(field[0], causal_panel()),
                  plot.axes.animate.shift(recenter).set_opacity(0.15),
                  dots.animate.shift(recenter).set_opacity(0.15), FadeOut(trend), run_time=0.84)
        self.play(FadeIn(blocks, shift=UP * 0.20),
                  FadeIn(heading("Directionality problem", RED)), run_time=0.91)

        self.at("which way cause might run")
        question = T("?", 44, RED, weight=BOLD).move_to(p(0, 0.25))
        self.play(FadeIn(question), run_time=0.78)
        forward = causal_arrow(p(-1.27, -0.56), p(1.27, -0.56))
        backward = causal_arrow(p(1.27, -0.56), p(-1.27, -0.56))
        self.at("scrolling may cut")
        self.play(Create(forward), blocks[1].box.animate.set_fill(ACTIVE_CORRELATION, 1), run_time=1.13)
        self.at("trouble sleeping may")
        self.play(FadeOut(forward), run_time=0.36)
        self.play(Create(backward), blocks[0].box.animate.set_fill(ACTIVE_CORRELATION, 1),
                  blocks[1].box.animate.set_fill(CORRELATION_SURFACE, 1), run_time=1.13)
        self.at("a tight line cannot")
        self.play(FadeOut(backward),
                  blocks[0].box.animate.set_fill(CORRELATION_SURFACE, 1),
                  Indicate(question, color="#FFA898", scale_factor=1.12), run_time=0.96)
        self.finish()


class S10ThirdVariable(SpokenScene):
    def construct(self):
        plate = causal_panel()
        original = causal_blocks(("Phone use", "Sleep hours"))
        blocks = causal_blocks(("Ice-cream sales", "Swimming accidents"))
        self.add(plate, original, schematic())
        self.at("third variable problem")
        self.play(FadeIn(heading("Third-variable problem", RED)),
                  plate.animate.set_fill(SLATE, 1), run_time=0.84)

        self.at("an unmeasured factor")
        mystery = surface(3.25, 1.92, 0, 1.40, ERROR_SURFACE)
        mark = T("?", 62, RED, weight=BOLD).move_to(mystery)
        self.play(FadeIn(mystery), FadeIn(mark), run_time=0.94)
        left = causal_arrow(p(-1.73, 0.88), p(-2.70, 0.42))
        right = causal_arrow(p(1.73, 0.88), p(2.70, 0.42))
        self.at("drives both scores")
        self.play(Create(left), Create(right),
                  mystery.animate.set_fill("#5B3543", 1), run_time=1.28)

        self.at("warm weather boosts")
        sun = weather_sun().scale(0.80).shift(DOWN * 0.04)
        self.play(FadeOut(mark, *original, left, right),
                  mystery.animate.set_fill(ACTIVE_ERROR, 1), run_time=0.30)
        self.play(FadeIn(sun), FadeIn(T("Warm weather", 29).move_to(p(0, 0.72))),
                  run_time=0.61)
        self.at("ice cream sales")
        blocks[0].box.set_fill(ACTIVE_CORRELATION, 1)
        weather_left = causal_arrow(p(-1.73, 0.88), p(-2.70, 0.42), dashed=False)
        self.play(FadeIn(blocks[0]), Create(weather_left), run_time=0.70)
        self.at("swimming accidents")
        blocks[1].box.set_fill(ACTIVE_CORRELATION, 1)
        weather_right = causal_arrow(p(1.73, 0.88), p(2.70, 0.42), dashed=False)
        self.play(FadeIn(blocks[1]), Create(weather_right), run_time=0.74)

        self.at("yet ice cream does")
        direct = causal_arrow(p(-1.27, -0.55), p(1.27, -0.55)).set_opacity(0.55)
        cross = VGroup(*[
            Line(p(-0.21, -0.55 + dy), p(0.21, -0.55 - dy), color=RED, stroke_width=7)
            for dy in (-0.22, 0.22)
        ])
        self.play(FadeIn(VGroup(direct, cross)), blocks[0].box.animate.set_fill("#634B2C", 1),
                  blocks[1].box.animate.set_fill("#634B2C", 1), run_time=0.81)

        self.at("surveying more people")
        points = VGroup(*[
            Dot(p(x + 0.12 * (j % 2), y), radius=0.105, color=GOLD)
            for j, y in enumerate((-1.74, -2.05, -2.36))
            for x in np.linspace(-4.84, 4.61, 27)
        ])
        self.play(LaggedStart(*[FadeIn(points[i::6]) for i in range(6)], lag_ratio=0.31),
                  run_time=2.21)
        self.at("without isolating cause")
        self.play(Indicate(cross, color="#FF9C90", scale_factor=1.16), run_time=1.05)
        self.finish()


class S11Handoff(SpokenScene):
    def construct(self):
        lanes = method_lanes()
        frames = [lane_outline(lane, color) for lane, color in zip(lanes, METHOD_COLORS)]
        self.add(*lanes, schematic())
        self.at("watching records patterns")
        self.play(Create(frames[0]), lanes[0][0].animate.set_fill(ACTIVE_OBSERVATION, 1),
                  run_time=1.19)
        self.at("and correlating shows")
        self.play(FadeOut(frames[0]), Create(frames[1]),
                  lanes[0][0].animate.set_fill(OBSERVATION_SURFACE, 1),
                  lanes[1][0].animate.set_fill(ACTIVE_CORRELATION, 1), run_time=1.41)

        self.at("neither tells you why")
        unknown = heading("Why?", RED)
        self.play(FadeIn(unknown), FadeOut(frames[1]),
                  lanes[1][0].animate.set_fill(CORRELATION_SURFACE, 1), run_time=0.86)
        self.at("reliable valid measures")
        measurements = VGroup(*[
            surface(0.58, 1.35, -4.17 + x, -1.45, BLUE) for x in (-0.84, 0, 0.84)
        ])
        self.play(LaggedStart(*[
            GrowFromEdge(bar, DOWN) for bar in measurements
        ], lag_ratio=0.38), lanes[0][0].animate.set_fill(ACTIVE_OBSERVATION, 1), run_time=1.71)

        self.at("hidden factors stay open")
        self.play(FadeOut(unknown, *measurements, *lanes), run_time=0.72)
        left, right, bag, meter, dessert, energy = hook_picture()
        hook_heading = heading("Cause or coincidence?")
        questions = hook_questions()
        self.play(FadeIn(left, right, bag, meter, dessert, energy),
                  FadeIn(hook_heading, questions), run_time=1.12)
        self.at("cake spark sprinting")
        self.play(energy_burst(energy), right.animate.set_fill(ACTIVE_CORRELATION, 1), run_time=1.36)
        self.at("bag cool anger")
        self.play(left.animate.set_fill(ACTIVE_ERROR, 1), right.animate.set_fill(CORRELATION_SURFACE, 1),
                  Indicate(questions[0], color=TEXT, scale_factor=1.13),
                  run_time=1.16)

        self.at("answering that requires")
        self.play(FadeOut(left, right, bag, meter, dessert, energy, hook_heading, questions), run_time=0.56)
        lanes[0][0].set_fill(OBSERVATION_SURFACE, 1)
        for lane, fill in zip(lanes[:2], SURFACES):
            lane[0].set_fill(interpolate_color(ManimColor(fill), ManimColor(BG), 0.28), 1)
        self.play(FadeIn(*lanes), run_time=0.62)
        self.at("controlled experiment")
        self.play(Create(frames[2]), lanes[2][2][1].animate.shift(RIGHT * 1.10),
                  lanes[2][0].animate.set_fill(ACTIVE_EXPERIMENT, 1), run_time=1.20)
        self.play(lanes[2][2].animate.scale(1.30), run_time=0.75)
        self.finish()


class S12End(EndCard):
    LINE = "Descriptions record patterns, correlations measure links, and neither proves cause."
