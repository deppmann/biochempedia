"""Filtering the World: Thresholds and Adaptation.

Gold is light or an added comparison amount. Green is mechanical input, purple
is chemical input, blue is the sensory gate, teal is neural activity, and grey
is anatomy or background noise. Every scene reuses the same sensory world.
"""

from bp_parts import *
from bp_style import EndCard
from scipy.interpolate import PchipInterpolator


PURPLE = "#A888E0"
DARK_FIELD = "#303744"
SUN_FIELD = "#87723F"
NEURAL_FIELD = "#293540"
PANEL_Y = -0.15
GATE_X = -0.15
LEFT_X = -3.50
RIGHT_X = 3.49
PORT_IN = -0.52
PORT_OUT = 0.22
PATH_END = 3.89
RICE_X = (-4.96, -2.31)
WEBER_FRACTION = 2 / 100

# Observer S.S.'s six dark-adapted flash levels, from the lesson's Hecht table.
# Rescale the energy axis for the schematic. Monotone interpolation keeps
# the trace between the measured detection percentages.
FLASH_ENERGY = np.array([24.1, 37.6, 58.6, 91.0, 141.9, 221.3])
RELATIVE_ENERGY = (FLASH_ENERGY - FLASH_ENERGY[0]) / np.ptp(FLASH_ENERGY)
FLASH_DETECTION = PchipInterpolator(RELATIVE_ENERGY, [0, 4, 18, 54, 94, 100])
ABSOLUTE = float(FLASH_DETECTION.solve(50, extrapolate=False)[0])


def xy(x, y):
    return np.array([x, y, 0.0])


def title(text, color=TEXT, size=37):
    return T(text, size, color, weight=BOLD).move_to(xy(-0.35, 3.26))


def plate(width, height, x, y, color, fill=None, opacity=1, stroke=2, radius=0.22):
    return RoundedRectangle(
        width=width, height=height, corner_radius=radius, stroke_width=stroke,
        stroke_color=color, fill_color=fill or color, fill_opacity=opacity,
    ).move_to(xy(x, y))


def brain():
    """Outline and folds of the same schematic brain at the end of the pathway."""
    def lobe(pts, fill_opacity=0):
        shape = VMobject(stroke_color=GREY, stroke_width=3.4,
                         fill_color=GREY, fill_opacity=fill_opacity)
        return shape.set_points_smoothly([xy(4.85 + x, PANEL_Y + y) for x, y in pts])

    outline = lobe([
        (-0.75, -0.62), (-0.98, -0.18), (-1.09, 0.26), (-0.92, 0.67),
        (-0.61, 1.03), (-0.15, 1.15), (0.28, 1.09), (0.70, 0.96),
        (1.00, 0.62), (1.12, 0.23), (1.13, -0.13), (0.95, -0.46),
        (0.62, -0.65), (0.23, -0.63), (0.03, -0.98), (-0.28, -1.03),
        (-0.23, -0.68), (-0.75, -0.62),
    ], 0.22)
    folds = VGroup(
        lobe([(-0.99, 0.17), (-0.63, 0.24), (-0.47, 0.58), (-0.68, 0.85)]),
        lobe([(-0.28, 1.11), (-0.11, 0.79), (0.26, 0.68), (0.50, 0.91)]),
        lobe([(-0.72, -0.50), (-0.49, -0.15), (-0.12, -0.13), (0.17, 0.16)]),
        lobe([(1.05, 0.35), (0.65, 0.41), (0.48, 0.15), (0.66, -0.12),
              (0.92, -0.18)]),
        lobe([(0.17, -0.61), (0.20, -0.33), (0.44, -0.35), (0.58, -0.57)]),
    ).set_stroke(opacity=0.66)
    return VGroup(outline, folds)


def receptor():
    body = plate(0.98, 4.56, GATE_X, PANEL_Y, BLUE, "#24566B", radius=0.26)
    slit = plate(0.84, 0.76, GATE_X, PANEL_Y, BLUE, "#173240", stroke=3, radius=0.22)
    return VGroup(body, slit)


def world(with_path=True, daylight=False):
    """Fixed sensory stage. Its background, gate and pathway retain their landmarks."""
    outside = plate(5.99, 5.49, -3.33, PANEL_Y, "#586678",
                    SUN_FIELD if daylight else DARK_FIELD)
    inside = plate(6.34, 5.49, 3.18, PANEL_Y, "#4D6373", NEURAL_FIELD)
    gate = receptor()
    axon = VGroup(
        plate(3.95, 0.67, 2.075, PANEL_Y, "#55838B", "#173139", radius=0.27),
        Circle(radius=0.37, color=GREY, stroke_width=2.5, fill_color="#23424B",
               fill_opacity=1).move_to(xy(2.04, PANEL_Y)),
    )
    center = brain()
    stage = VGroup(outside, inside, axon, center, gate) if with_path else VGroup(outside, inside, gate)
    stage.outside, stage.inside, stage.gate = outside, inside, gate
    stage.axon, stage.brain = axon, center
    return stage


def phone():
    """The screen has exactly the same fill, outline, size and position in both lights."""
    body = plate(2.13, 3.8, LEFT_X, PANEL_Y, "#B4A888", "#191B20", stroke=3, radius=0.29)
    screen = plate(1.82, 3.22, LEFT_X, PANEL_Y + 0.04, GOLD, "#E4BB61", radius=0.16)
    speaker = plate(0.45, 0.06, LEFT_X, PANEL_Y + 1.74, "#B4A888", stroke=0, radius=0.028)
    return VGroup(body, screen, speaker)


def pressure(level):
    """Constant pressure stays flush with the receptor; its height changes only for a new input."""
    height = 1.41 + 0.92 * level
    return plate(5.22, height, PORT_IN - 2.61, PANEL_Y, GREEN, "#437540",
                 stroke=2.6, radius=0.15)


def signals(phase, strength=lambda: 1.0, dim_with_response=True):
    """A packet train moving down the axon. A lower response means fewer arrivals."""
    def draw():
        amount = float(np.clip(strength(), 0, 1))
        interval = 0.66 + 1.45 * (1 - amount)
        start = PORT_OUT + 0.09
        length = PATH_END - start - 0.10
        offset = phase.get_value() % interval
        marks = VGroup()
        opacity = 0.52 + 0.48 * amount if dim_with_response else 1
        for distance in np.arange(offset, length, interval):
            edge = min(1, distance / 0.22, (length - distance) / 0.35)
            marks.add(plate(
                0.53, 0.35, start + distance, PANEL_Y, TEAL, "#75E4E6",
                opacity=edge * opacity, stroke=0, radius=0.15,
            ))
        return marks
    return always_redraw(draw)


def stimulus(kind):
    """The incoming energy is a cartoon. The light and sound use schematic sinusoids."""
    if kind == "chemical":
        return Dot(xy(-5.38, PANEL_Y), radius=0.28, color=PURPLE)
    if kind == "pressure":
        return plate(1.03, 0.70, -5.38, PANEL_Y, GREEN, "#467944", radius=0.22)
    color = GOLD if kind == "light" else GREEN
    frequency = 3.4 if kind == "light" else 2.15
    return ParametricFunction(
        lambda x: xy(x - 5.85, PANEL_Y + 0.44 * np.sin(TAU * frequency * x)),
        t_range=[0, 1.30, 0.015], color=color, stroke_width=5,
    )


def impulse():
    return plate(0.48, 0.31, PORT_OUT + 0.41, PANEL_Y, TEAL, "#75E4E6", stroke=0, radius=0.135)


def mug():
    handle = Ellipse(width=0.83, height=1.07, color=GOLD, stroke_width=5).move_to(xy(-2.62, PANEL_Y))
    body = plate(1.59, 1.46, LEFT_X, PANEL_Y, GOLD, "#7E612E", radius=0.22)
    top = Ellipse(width=1.57, height=0.30, color=GOLD, stroke_width=2.5,
                  fill_color="#B6873A", fill_opacity=1).move_to(body.get_top())
    return VGroup(handle, body, top).scale(1.43).shift(LEFT * 0.55)


def detection_plot():
    return Plot(
        box=(1.53, 6.12, -1.82, 1.83), xr=(0, 1), yr=(0, 100),
        yticks=[(0, "0"), (50, "50"), (100, "100")],
        xlabel="stimulus energy", ylabel="detected (%)", size=28, label_size=28, color=TEXT,
    )


def threshold_marker(plot):
    return VGroup(
        DashedLine(plot.pt(0, 50), plot.pt(ABSOLUTE, 50), color=GOLD, dash_length=0.10),
        DashedLine(plot.pt(ABSOLUTE, 50), plot.pt(ABSOLUTE, 0), color=GOLD, dash_length=0.10),
    )


def neural_noise(phase):
    def draw():
        return ParametricFunction(
            lambda x: xy(x, -2.55 + 0.10 * np.sin(9 * x + phase.get_value())
                         + 0.046 * np.cos(23 * x - 2 * phase.get_value())),
            t_range=[-5.93, -1.02, 0.035], color=GREY, stroke_width=3.0,
        )
    return always_redraw(draw)


def hearing_trials():
    return VGroup(*[
        Circle(radius=0.44, stroke_color=TEAL, stroke_width=4, fill_color="#79E8E8")
        .move_to(xy(x, -1.70))
        for x in (-5.17, -4.06, -2.95, -1.84)
    ])


def watch_face():
    center = xy(LEFT_X, 0.32)
    face = Circle(radius=1.03, color=GREY, stroke_width=4, fill_color="#536475")
    face.set_fill(opacity=1).move_to(center)
    hand = Line(center, center + UP * 0.72, color=YELLOW, stroke_width=6)
    marks = VGroup(*[
        Line(center + 0.80 * direction, center + 0.92 * direction,
             color=TEXT, stroke_width=3)
        for direction in (UP, RIGHT, DOWN, LEFT)
    ])
    return VGroup(face, marks, hand), hand


def energy_slice():
    bands = VGroup(*[
        plate(4.90, 0.46, -3.43, PANEL_Y + dy, GREY, "#67717D",
              opacity=0.52, stroke=0, radius=0.16)
        for dy in (1.51, 0.91, -0.91, -1.51)
    ])
    light = plate(4.9, 0.56, -3.43, PANEL_Y, GOLD, GOLD,
                  opacity=0.90, stroke=0, radius=0.20)
    return bands, light


def filled_column(x, bottom, height, color=GOLD, width=1.05):
    return Rectangle(width=width, height=height, stroke_width=0, fill_color=color,
                     fill_opacity=1).move_to(xy(x, bottom + height / 2))


def jnd_columns():
    baseline = 2.32
    cols = VGroup(filled_column(2.35, -1.92, baseline),
                  filled_column(4.44, -1.92, baseline))
    # Schematic comparison of two levels, before assigning numeric weights.
    extra = filled_column(4.44, -1.92 + baseline, 0.44, YELLOW)
    return cols, extra


BASELINE_MUTED = "#977638"


def jnd_labels(extra):
    baseline_label = T("starting level", 28, TEXT).move_to(xy(2.12, -2.38))
    changed_label = T("changed level", 28, TEXT).move_to(xy(4.85, -2.38))
    brace_x = 5.23
    top_y, bottom_y = extra.get_top()[1], extra.get_bottom()[1]
    bracket = VGroup(
        Line(xy(brace_x, bottom_y), xy(brace_x, top_y), color=YELLOW, stroke_width=3),
        Line(xy(5.07, bottom_y), xy(brace_x, bottom_y), color=YELLOW, stroke_width=3),
        Line(xy(5.07, top_y), xy(brace_x, top_y), color=YELLOW, stroke_width=3),
    )
    difference = T("difference threshold", 31, YELLOW).move_to(xy(RIGHT_X, 1.34))
    detection = boxed_label("50% detection", TEAL, 30).move_to(xy(RIGHT_X, 2.02))
    return baseline_label, changed_label, bracket, difference, detection


def rice_container(kind, x):
    """One of the paired weights, with its bottom aligned in either form."""
    if kind == "cup":
        body = Polygon(
            xy(x - 0.87, 0.85), xy(x + 0.87, 0.85),
            xy(x + 0.66, -1.56), xy(x - 0.66, -1.56),
            color=GREEN, stroke_width=3, fill_color="#4D7A4C", fill_opacity=1,
        )
        rim = Ellipse(width=1.77, height=0.35, stroke_color=GREEN, stroke_width=3,
                      fill_color="#79A858", fill_opacity=1).move_to(xy(x, 0.85))
    else:
        body = Polygon(
            xy(x - 0.63, 1.14), xy(x + 0.63, 1.14), xy(x + 1.02, 0.60),
            xy(x + 1.05, -1.20), xy(x + 0.76, -1.56), xy(x - 0.76, -1.56),
            xy(x - 1.05, -1.20), xy(x - 1.02, 0.60),
            color=GREEN, stroke_width=3, fill_color="#5B9251", fill_opacity=1,
        )
        rim = plate(1.28, 0.18, x, 1.16, GREEN, "#79A858", radius=0.08)

    mark = T("100 g" if kind == "cup" else "500 g", 35, TEXT, weight=BOLD)
    mark.move_to(xy(x, -0.23))
    return VGroup(VGroup(body, rim), mark)


def rice_pair(kind):
    return VGroup(*[rice_container(kind, x) for x in RICE_X])


def scoop(x, y):
    return ArcPolygonFromArcs(
        ArcBetweenPoints(xy(x - 0.27, y + 0.07), xy(x + 0.27, y + 0.07), angle=0.03),
        ArcBetweenPoints(xy(x + 0.27, y + 0.07), xy(x - 0.27, y + 0.07), angle=-2.4),
        color=GOLD, fill_color=GOLD, fill_opacity=1, stroke_width=2,
    )


def scoop_label(mass, x, y):
    return M(f"+{mass} g", 30, YELLOW).move_to(xy(x, y))


def comparison_card():
    q = question_card(
        "Notice two extra grams?", ("notice", "need more"),
        y=3.26, size=42, chip_size=34, chips_at=xy(RIGHT_X + 0.22, 0.22),
    )
    q.chips.set_x(RIGHT_X + 0.39)
    for choice in q.chips:
        choice[0].stretch_to_fit_width(3.17)
        choice[0].set_fill("#B6CDD5", 1)
        choice[1].set_color(BG)
        choice.set_x(RIGHT_X + 0.39)
    markers = VGroup(*[
        Circle(radius=0.13, color=TEXT, stroke_width=2.6)
        .next_to(c, LEFT, buff=0.22)
        for c in q.chips
    ])
    q.add(markers)
    q.markers = markers
    return q


def prediction_stage():
    stage = world(with_path=False)
    bags = rice_pair("bag")
    added = scoop(RICE_X[1], 1.43)
    amount = scoop_label(2, RICE_X[1], 2.20)
    return stage, bags, added, amount


def equation_terms(terms, y=0.55, size=33):
    """Lay out all terms to their final positions before revealing them."""
    return VGroup(*[M(term, size, color) for term, color in terms]).arrange(RIGHT, buff=0.15).move_to(xy(RIGHT_X, y))


def phone_levels(background):
    baseline = -1.91
    phone_increment = 0.72

    def drawing():
        h = background.get_value()
        return VGroup(
            filled_column(RIGHT_X, baseline, h, "#B58B3C", width=1.36),
            filled_column(RIGHT_X, baseline + h, phone_increment, "#F4D17A", width=1.36),
        )

    return always_redraw(drawing)


def response_meter(tracker, x, response):
    """Vertical fill shows the same changing response as the packet train."""
    y, h = 1.28, 1.70
    frame = plate(0.74, h, x, y, TEAL, "#192E35", radius=0.12)

    def fill():
        height = (h - 0.16) * response(tracker.get_value())
        return filled_column(x, y - h / 2 + 0.08, height, "#73DBDF", width=0.57)

    return VGroup(frame, always_redraw(fill))


def sensory_icons():
    """Eye, ear, skin/balance and tongue/nose, in the gate's four receptor slots."""
    x = GATE_X
    eye = VGroup(
        ArcBetweenPoints(xy(x - 0.47, 1.66), xy(x + 0.47, 1.66), angle=-1.42),
        ArcBetweenPoints(xy(x + 0.47, 1.66), xy(x - 0.47, 1.66), angle=-1.42),
        Circle(radius=0.14, color=BLUE, fill_opacity=0.74).move_to(xy(x, 1.66)),
    ).set_stroke(BLUE, 3.4)
    ear = VMobject(stroke_color=BLUE, stroke_width=4).set_points_smoothly([
        xy(x - 0.30, 0.49), xy(x - 0.27, 0.76), xy(x + 0.01, 0.91),
        xy(x + 0.26, 0.75), xy(x + 0.28, 0.50), xy(x + 0.12, 0.33),
        xy(x + 0.02, 0.12), xy(x - 0.14, 0.07), xy(x - 0.24, 0.22),
    ])
    skin = VGroup(
        plate(0.47, 0.30, x - 0.48, -0.61, GREEN, "#396B48", radius=0.075),
        *[Line(xy(x + dx, -0.57), xy(x + dx, -0.42), color=GREEN, stroke_width=2.7)
          for dx in (-0.63, -0.51, -0.39)],
        *[Ellipse(width=0.25, height=0.49, color=GREEN, stroke_width=2.6)
          .rotate(theta).move_to(xy(x + 0.42, -0.55)) for theta in (-0.55, 0.55)],
    )
    taste_smell = VGroup(
        plate(0.35, 0.50, x - 0.43, -1.71, PURPLE, "#604685", radius=0.16),
        Line(xy(x - 0.43, -1.54), xy(x - 0.43, -1.73), color=PURPLE, stroke_width=2.5),
        VMobject(stroke_color=PURPLE, stroke_width=3.4).set_points_as_corners([
            xy(x + 0.19, -1.47), xy(x + 0.39, -1.80),
            xy(x + 0.12, -1.85), xy(x + 0.10, -1.70),
        ]),
    )
    return VGroup(eye, ear, skin, taste_smell)


class S00Hook(SpokenScene):
    def construct(self):
        stage = world()
        device = phone()
        phase = ValueTracker(0)
        response = ValueTracker(0.90)
        neural = signals(phase, response.get_value)
        self.add(stage, device, neural, scope_tag())
        self.at("why does your")
        self.play(phase.animate.set_value(2.50), run_time=2.20, rate_func=linear)

        self.at("step from a dark theater")
        self.play(stage.outside.animate.set_fill(SUN_FIELD, 1), phase.animate.increment_value(4.3),
                  run_time=3.78, rate_func=linear)

        self.at("screen suddenly looks dim")
        self.play(phase.animate.increment_value(2.0), run_time=2.40, rate_func=linear)

        pad = pressure(0.42)
        self.at("minutes after putting")
        self.play(FadeOut(device), stage.outside.animate.set_fill(DARK_FIELD, 1), run_time=0.42)
        self.play(GrowFromEdge(pad, LEFT), phase.animate.increment_value(0.95), run_time=0.73)

        self.at("stop feeling them")
        self.play(response.animate.set_value(0.20), phase.animate.increment_value(2.10),
                  run_time=1.40, rate_func=linear)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Sensation: Thresholds and Sensory Systems"
    TITLE = "Filtering the World: Thresholds and Adaptation"

    def construct(self):
        phase = ValueTracker(11.45)
        self.add(world(), pressure(0.42), scope_tag(), signals(phase, lambda: 0.20))
        heading = fit_text(self.TITLE, max_w=12.0, size=43, min_size=34, max_lines=1,
                           font=TITLE_FONT).move_to(xy(-0.20, 3.26))
        self.play(FadeIn(heading), phase.animate.increment_value(0.42), run_time=0.22)
        self.play(phase.animate.increment_value(2.18), run_time=1.78, rate_func=linear)


class S02SensationTransduction(SpokenScene):
    def construct(self):
        stage = world()
        phase = ValueTracker(14.05)
        neural = signals(phase)
        pad = pressure(0.42)
        carry = signals(phase, lambda: 0.20)
        self.add(stage, pad, scope_tag(), carry)
        wide_gate = receptor().stretch(1.24, dim=0, about_point=xy(GATE_X, PANEL_Y))
        self.at("first sensation")
        self.play(FadeOut(pad), FadeOut(carry), Transform(stage.gate, wide_gate), run_time=0.65)
        warm = mug()
        self.play(FadeIn(warm), run_time=0.36)
        sensation = title("Sensation", BLUE)
        self.at("detects physical")
        self.play(FadeIn(sensation), run_time=0.36)
        self.at("like feeling a warm mug")
        self.play(warm.animate.shift(RIGHT * 1.16), run_time=1.62)

        self.at("perception is your brain")
        self.play(FadeOut(warm), FadeOut(sensation), run_time=0.34)
        self.add(neural)
        self.play(phase.animate.increment_value(1.7), run_time=0.66, rate_func=linear)
        perception = title("Perception", TEXT)
        self.at("interpreting sensory signals")
        self.play(FadeIn(perception), stage.brain[0].animate.set_fill(TEAL, opacity=0.35),
                  phase.animate.increment_value(2.2), run_time=1.36, rate_func=linear)
        self.at("recognizing a friend's voice")
        voice = stimulus("sound")
        self.play(FadeIn(voice), run_time=0.35)
        self.play(voice.animate.shift(RIGHT * 3.85), phase.animate.increment_value(2.8),
                  run_time=1.55, rate_func=linear)
        self.play(FadeOut(voice), FadeOut(neural), stage.brain[0].animate.set_fill(GREY, opacity=0.22),
                  run_time=0.30)

        self.at("every sense starts")
        light = stimulus("light")
        self.play(FadeOut(perception), FadeIn(light), run_time=0.44)
        self.play(light.animate.shift(RIGHT * 2.10), run_time=0.54)
        transduction = title("Transduction", BLUE)
        self.at("with transduction")
        self.play(FadeIn(transduction), light.animate.shift(RIGHT * 0.80), run_time=0.60)

        self.at("specialized receptors turn")
        # Each input finishes at the receptor before the corresponding signal leaves it.
        green, chemical = stimulus("pressure"), stimulus("chemical")
        self.play(light.animate.shift(RIGHT * 1.04), run_time=0.45, rate_func=linear)
        first, second = impulse(), impulse()
        self.play(FadeOut(light), FadeIn(green), FadeIn(first),
                  stage.gate[1].animate.set_fill(GOLD, opacity=0.28), run_time=0.29)
        self.play(green.animate.move_to(xy(-1.06, PANEL_Y)),
                  first.animate.set_x(3.76), run_time=0.83, rate_func=linear)
        self.at("stimulus energy into")
        self.play(FadeOut(green), FadeOut(first), FadeIn(chemical), FadeIn(second),
                  stage.gate[1].animate.set_fill(GREEN, opacity=0.37), run_time=0.31)
        self.play(chemical.animate.move_to(xy(-0.79, PANEL_Y)), second.animate.set_x(3.76),
                  run_time=0.93, rate_func=linear)
        self.at("electrical signals")
        self.play(FadeOut(chemical), FadeOut(second),
                  stage.gate[1].animate.set_fill(TEAL, opacity=0.39), run_time=0.34)
        phase.set_value(0.03)
        self.add(neural)
        self.play(phase.animate.set_value(5.36), run_time=2.62, rate_func=linear)
        self.play(Transform(stage.gate, receptor()), FadeOut(transduction), run_time=0.52)
        self.finish()


class S03AbsoluteThreshold(SpokenScene):
    def construct(self):
        stage = world()
        phase = ValueTracker(5.36)
        train = signals(phase)
        tag = scope_tag()
        self.add(stage, train, tag)
        plot = detection_plot()
        self.at("how faint can")
        self.play(FadeOut(stage.axon), FadeOut(stage.brain), FadeOut(train), run_time=0.38)
        self.play(FadeIn(plot), run_time=0.71)
        step = VMobject(stroke_color=GREY, stroke_width=9).set_points_as_corners([
            plot.pt(0, 0), plot.pt(ABSOLUTE, 0), plot.pt(ABSOLUTE, 100), plot.pt(1, 100),
        ])
        self.at("still register")
        self.play(Create(step), run_time=0.65)
        cross = Cross(Dot(plot.pt(ABSOLUTE, 65), radius=0.40),
                      stroke_color=RED, stroke_width=8)
        self.at("under set conditions")
        self.play(Create(cross), run_time=0.40)
        self.play(FadeOut(cross), FadeOut(step), run_time=0.40)

        trace = ValueTracker(0.034)
        curve = plot.live_curve(FLASH_DETECTION, trace, color=TEAL, width=9)
        marker = threshold_marker(plot)
        trace_dot = plot.dot(trace.get_value, lambda: float(FLASH_DETECTION(trace.get_value())),
                             color=YELLOW, radius=0.15)
        threshold = T("absolute threshold", 30, YELLOW, weight=BOLD).move_to(xy(3.83, -2.62))
        heading = title("Schematic detection curve")
        self.at("absolute threshold is")
        self.add(curve, trace_dot)
        self.play(FadeIn(heading), trace.animate.set_value(ABSOLUTE), run_time=2.58, rate_func=linear)
        self.at("detected half the time")
        point = Dot(plot.pt(ABSOLUTE, 50), radius=0.11, color=YELLOW)
        self.play(Create(marker), FadeIn(threshold), FadeOut(trace_dot), FadeIn(point), run_time=0.67)

        self.at("picture hearing a faint")
        trials = hearing_trials()
        watch, hand = watch_face()
        self.play(FadeOut(threshold), FadeIn(trials), FadeIn(watch), run_time=0.57)
        tick = T("faint watch tick", 30, TEXT).move_to(xy(LEFT_X, 1.93))
        self.at("watch tick on")
        heard = "#79E8E8"
        self.play(FadeIn(tick), trials[0].animate.set_fill(heard, opacity=1),
                  Rotate(hand, -PI / 2, about_point=hand.get_start()), run_time=0.47)
        self.play(Rotate(hand, -PI / 2, about_point=hand.get_start()), run_time=0.44)
        self.at("half the trials")
        self.play(trials[2].animate.set_fill(heard, opacity=1),
                  Rotate(hand, -PI / 2, about_point=hand.get_start()), run_time=0.51)
        self.play(Rotate(hand, -PI / 2, about_point=hand.get_start()), run_time=0.47)

        self.at("detection rises smoothly")
        self.add(trace_dot)
        self.play(trace.animate.set_value(1), FadeOut(trials), FadeOut(tick), FadeOut(watch),
                  run_time=2.43, rate_func=linear)
        self.remove(trace_dot)
        noise_phase = ValueTracker(0)
        noise = neural_noise(noise_phase)
        self.at("random activity in nerve cells")
        self.add(noise)
        noise_label = T("background neural noise", 28, TEXT).move_to(xy(-3.45, -1.73))
        self.play(FadeIn(noise_label), noise_phase.animate.increment_value(10), run_time=2.80,
                  rate_func=linear)
        self.finish()


class S04GuidingIdeaAndJnd(SpokenScene):
    def construct(self):
        stage = world(with_path=False)
        plot = detection_plot()
        curve = plot.curve(FLASH_DETECTION, color=TEAL, width=9)
        top = title("Schematic detection curve")
        guides = VGroup(threshold_marker(plot), Dot(plot.pt(ABSOLUTE, 50), radius=0.11, color=YELLOW))
        noise = neural_noise(ValueTracker(10))
        noise_label = T("background neural noise", 28, TEXT).move_to(xy(-3.45, -1.73))
        self.add(stage, plot, curve, top, guides, noise, noise_label, scope_tag())
        bands, light = energy_slice()
        self.at("your senses translate")
        self.play(FadeIn(bands), FadeOut(noise), FadeOut(noise_label),
                  FadeOut(top), FadeOut(plot), FadeOut(curve), FadeOut(guides), run_time=0.60)
        self.play(GrowFromEdge(light, LEFT), run_time=1.01)

        self.at("narrow energy bands")
        self.play(light.animate.stretch_to_fit_width(5.18, about_edge=LEFT),
                  bands.animate.set_opacity(0.26), run_time=1.22)
        self.at("into nerve signals")
        phase = ValueTracker(0)
        train = signals(phase)
        stage.gate.set_z_index(2)
        self.play(FadeIn(stage.axon), FadeIn(stage.brain), run_time=0.35)
        self.add(train)
        self.play(phase.animate.set_value(1.28), run_time=0.88, rate_func=linear)

        self.at("filtering the world")
        narrow = T("narrow filtered slice", 31, YELLOW).move_to(xy(-3.48, 2.26))
        self.play(FadeOut(bands), FadeIn(narrow),
                  phase.animate.set_value(5.43), run_time=2.64, rate_func=linear)

        self.at("once you can detect")
        cols, extra = jnd_columns()
        self.play(FadeOut(stage.axon), FadeOut(stage.brain), FadeOut(train),
                  GrowFromEdge(cols, DOWN), run_time=1.12)
        baseline, changed, bracket, difference, detection = jnd_labels(extra)
        self.play(FadeIn(baseline), run_time=0.42)

        self.at("spotting a change")
        self.play(GrowFromEdge(extra, DOWN), FadeIn(changed), run_time=0.93)
        self.play(Create(bracket), run_time=0.58)
        self.at("the difference threshold")
        self.play(FadeIn(difference), FadeOut(narrow), run_time=0.61)
        self.at("the smallest change")
        self.play(cols.animate.set_fill(BASELINE_MUTED, 1), run_time=0.87)
        self.at("you detect half")
        self.play(FadeIn(detection), run_time=0.75)
        self.finish()


class S05WeberMath(SpokenScene):
    def construct(self):
        stage = world(with_path=False)
        cols, extra = jnd_columns()
        _, light = energy_slice()
        tag = scope_tag()
        rule = title("Weber’s law", GREEN)
        jnd_notes = VGroup(*jnd_labels(extra))
        light.stretch_to_fit_width(5.18, about_edge=LEFT)
        cols.set_fill(BASELINE_MUTED, 1)
        self.add(stage, cols, extra, light, jnd_notes, tag)
        self.at("across the middle range")
        range_label = T("Middle range", 31, TEXT).move_to(xy(-3.48, 1.68))
        self.play(FadeIn(range_label), FadeOut(jnd_notes), run_time=0.56)
        self.at("weber's law says")
        self.play(FadeIn(rule), run_time=0.43)
        # Compare two starting levels while keeping the added fraction fixed.
        smaller_level = cols[1].height / 2
        smaller_step = filled_column(cols[0].get_x(), cols[0].get_bottom()[1] + smaller_level,
                                     extra.height / 2, YELLOW)
        self.play(cols[0].animate.stretch_to_fit_height(smaller_level, about_edge=DOWN),
                  run_time=0.74)
        self.at("noticeable step stays")
        self.play(GrowFromEdge(smaller_step, DOWN), run_time=0.55)
        fraction = T("constant fraction", 34, YELLOW).move_to(xy(3.28, 1.92))
        self.at("stays a constant fraction")
        self.play(FadeIn(fraction), run_time=0.65)
        self.at("of the starting level")
        self.play(cols.animate.set_fill(GOLD, 1), run_time=0.65)

        self.at("divide noticeable change")
        formula = T("change ÷ starting weight = fraction", 37, TEXT, weight=BOLD).move_to(xy(-0.35, 3.26))
        self.play(FadeOut(fraction), FadeOut(range_label), FadeOut(light),
                  cols.animate.set_fill(BASELINE_MUTED, 1), swap(rule, formula, 0.60), run_time=0.68)
        self.at("starting weight")
        self.play(cols.animate.set_fill(GOLD, 1), run_time=0.76)

        cups = rice_pair("cup")
        self.at("say both cups weigh")
        self.play(FadeOut(cols), FadeOut(extra), FadeOut(smaller_step),
                  FadeIn(cups[0][0]), run_time=0.36)
        self.play(FadeIn(cups[1][0]), run_time=0.36)
        self.at("100 grams")
        self.play(FadeIn(cups[0][1]), FadeIn(cups[1][1]), run_time=0.32)
        rice = T("rice", 31, GREEN).move_to(xy(LEFT_X, -2.18))
        self.play(FadeIn(rice), *[c.animate.shift(UP * 0.34) for c in cups], run_time=0.57)
        self.play(*[c.animate.shift(DOWN * 0.34) for c in cups], run_time=0.68)

        self.at("add 2 grams")
        added = scoop(RICE_X[1], 2.60)
        self.play(FadeIn(added), run_time=0.25)
        self.play(added.animate.move_to(scoop(RICE_X[1], 1.10)), run_time=0.83)
        self.play(FadeIn(scoop_label(2, RICE_X[1], 1.87)), run_time=0.39)

        terms = equation_terms([("2 g", YELLOW), ("÷", TEXT), ("100 g", TEXT), ("=", TEXT), ("2%", GREEN)])
        example = T("made-up 2% example", 31, TEXT).move_to(xy(RIGHT_X, 1.57))
        detection = boxed_label("50% detection", TEAL, 30).move_to(example)
        self.at("2 grams divided by")
        self.play(FadeIn(terms[0]), FadeIn(terms[1]), FadeIn(example), run_time=0.49)
        self.at("100 grams equals")
        self.play(FadeIn(terms[2]), FadeIn(terms[3]), run_time=0.46)
        self.at("equals 2 percent")
        self.play(FadeIn(terms[4]), swap(example, detection, 0.59), run_time=0.59)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        stage, bags, added, amount = prediction_stage()
        cups = rice_pair("cup")
        previous_scoop = scoop(RICE_X[1], 1.10)
        previous_amount = scoop_label(2, RICE_X[1], 1.87)
        formula = T(f"change ÷ starting weight = {WEBER_FRACTION:.0%}", 37, TEXT, weight=BOLD).move_to(xy(-0.35, 3.26))
        tag = scope_tag()
        self.add(stage, cups, previous_scoop, previous_amount, formula, tag)
        self.at("now trade the cups")
        self.play(FadeOut(previous_amount), FadeOut(previous_scoop), run_time=0.32)
        self.play(*[ReplacementTransform(c[0], b[0]) for c, b in zip(cups, bags)], run_time=1.32)
        self.at("500 gram bags of rice")
        self.play(*[swap(c[1], b[1], 0.65) for c, b in zip(cups, bags)],
                  *[b[0][0].animate.set_fill("#34593B", 1) for b in bags], run_time=0.70)
        self.play(*[b[0][0].animate.set_fill("#5B9251", 1) for b in bags], run_time=0.52)

        self.at("drop the exact same")
        closeup = added.copy().scale(3.4).move_to(xy(RIGHT_X, 1.58))
        self.play(GrowFromCenter(closeup), run_time=0.66)
        self.play(Transform(closeup, added.copy().set_y(2.45)),
                  run_time=0.93, rate_func=linear)
        self.play(closeup.animate.move_to(added), run_time=0.62, rate_func=rate_functions.ease_in_quad)
        self.play(FadeIn(amount), run_time=0.43)

        self.at("under that steady")
        self.play(Indicate(formula, color=YELLOW, scale_factor=1), run_time=1.31)
        question = comparison_card()
        self.at("will you notice")
        self.play(swap(formula, question.question, 0.52))
        self.play(FadeIn(question.chips[0], shift=DOWN * 0.22), Create(question.markers[0]), run_time=0.59)
        self.at("or need more")
        self.play(FadeIn(question.chips[1], shift=UP * 0.23), Create(question.markers[1]),
                  run_time=1.91, rate_func=linear)
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*prediction_stage(), scope_tag(), comparison_card())
        self.wait(4.5)


class S08Reveal(SpokenScene):
    def construct(self):
        stage, bags, added, amount = prediction_stage()
        question = comparison_card()
        self.add(stage, bags, added, amount, scope_tag(), question)
        goal = boxed_label("2% threshold", GOLD, 35, box=(3.50, 0.72),
                           fill_opacity=1).move_to(xy(RIGHT_X, -1.82))
        goal.label.set_color(BG)
        self.at("to reach the threshold")
        self.add(goal)
        self.at("you need more")
        self.play(question.chips[1][0].animate.set_stroke(GOLD).set_fill(GOLD, opacity=1),
                  question.markers[1].animate.set_fill(GOLD, 1).set_stroke(GOLD), run_time=0.53)
        self.at("2 grams divided", lead=0)
        self.play(FadeOut(question), FadeOut(goal), run_time=0.48)

        threshold = boxed_label("2% threshold", GOLD, 33).move_to(xy(RIGHT_X, 1.63))
        result_color = TEXT
        first = equation_terms([("2 g", YELLOW), ("÷", TEXT), ("500 g", TEXT), ("=", TEXT),
                                ("0.4%", result_color)])
        math_plate = plate(5.13, 0.96, RIGHT_X, 0.55, "#698593", "#415966", radius=0.16)
        self.play(FadeIn(math_plate), FadeIn(first[0]), FadeIn(first[1]), run_time=0.51)
        self.at("500 grams is")
        self.play(FadeIn(first[2]), FadeIn(first[3]), run_time=0.54)
        bar_edge = 1.23
        target_length = 4.43
        ratio = (2 / 500) / WEBER_FRACTION
        actual = plate(target_length * ratio, 0.53, bar_edge + target_length * ratio / 2,
                       -0.65, result_color, stroke=0, radius=0.12)
        target = plate(target_length, 0.53, bar_edge + target_length / 2,
                       -1.51, GOLD, stroke=0, radius=0.12)
        self.at("0 4")
        self.play(FadeIn(first[4]), GrowFromEdge(actual, LEFT), run_time=0.65)
        self.at("far below")
        self.play(FadeIn(threshold), GrowFromEdge(target, LEFT), run_time=0.92)

        second = equation_terms([("500 g", TEXT), ("×", TEXT), ("2%", GOLD), ("=", TEXT), ("10 g", YELLOW)])
        self.at("multiplying")
        self.play(FadeOut(first), FadeOut(actual), FadeOut(target), run_time=0.56)
        self.at("500 grams by")
        self.play(FadeIn(second[0]), FadeIn(second[1]), run_time=0.52)
        self.at("2 gives 10 grams")
        self.play(FadeIn(second[2]), FadeIn(second[3]), run_time=0.43)

        extras = VGroup(*[scoop(RICE_X[1] + dx, y) for dx, y in [
            (-0.56, 1.43), (0.56, 1.43), (-0.28, 1.76), (0.28, 1.76),
        ]])
        for marker in extras:
            marker.shift(UP * 0.35)
        ten = scoop_label(10, RICE_X[1], 2.29)
        detected = boxed_label("50% detection", TEAL, 33).move_to(threshold)
        self.at("gives 10 grams")
        self.play(FadeIn(second[4]), FadeOut(amount), run_time=0.34)
        self.play(LaggedStart(*[FadeIn(marker, shift=UP * 0.35) for marker in extras],
                              lag_ratio=0.19), swap(threshold, detected, 0.54), run_time=0.56)
        self.play(extras.animate.shift(DOWN * 0.35), run_time=0.42)
        self.play(FadeIn(ten), run_time=0.28)

        self.at("times the starting weight")
        small = rice_container("cup", RICE_X[0])
        self.play(FadeOut(second), FadeOut(math_plate), FadeOut(detected), FadeOut(bags[0][1]),
                  ReplacementTransform(bags[0][0], small[0]), run_time=0.56)
        self.play(FadeIn(small[1]), FadeIn(scoop(RICE_X[0], 1.10)), run_time=0.45)
        small_mark = M("100 g + 2 g", 35, TEXT).move_to(xy(RIGHT_X, 0.96))
        large_mark = M("500 g + 10 g", 35, YELLOW).move_to(xy(RIGHT_X, -0.36))
        self.play(FadeIn(small_mark), run_time=0.45)
        self.at("times the extra weight")
        self.play(FadeIn(large_mark), run_time=0.55)
        self.finish()


class S09ReturnToPhone(SpokenScene):
    def construct(self):
        stage = world(with_path=False)
        left = rice_container("cup", RICE_X[0])
        right = rice_container("bag", RICE_X[1])
        device = phone()
        rice = VGroup(left, right)
        self.add(stage, rice, scope_tag())
        self.at("lab averages are near")
        self.play(FadeOut(rice), run_time=0.43)
        self.play(FadeIn(device), run_time=0.62)
        weight = boxed_label("weight ~2%", GREEN, 29).move_to(xy(-4.75, 3.25))
        loudness = boxed_label("loudness ~5%", GREEN, 29).move_to(xy(-0.58, 3.25))
        brightness = boxed_label("brightness ~8%", GOLD, 29).move_to(xy(3.73, 3.25))
        self.at("2 for lifted weight")
        self.play(FadeIn(weight), run_time=0.55)
        self.at("5 for loudness")
        self.play(FadeIn(loudness), run_time=0.55)
        self.at("8 for brightness")
        self.play(FadeIn(brightness), run_time=0.48)
        larger = boxed_label("brightness ~8%", GOLD, 39).move_to(xy(-0.35, 3.25))
        self.play(FadeOut(weight), FadeOut(loudness), FadeOut(brightness), run_time=0.38)
        self.play(FadeIn(larger), run_time=0.49)

        background = ValueTracker(0.38)
        bars = phone_levels(background)
        theater = title("Dark theater", TEXT)
        self.at("in a dark theater")
        self.play(swap(larger, theater, 0.50))
        self.play(FadeIn(bars), run_time=0.56)
        phone_label = T("phone", 31, YELLOW).move_to(xy(5.48, -1.18))
        base_label = T("background", 29, TEXT).move_to(xy(RIGHT_X, -2.40))
        self.at("your phone screen")
        self.play(FadeIn(phone_label), FadeIn(base_label), run_time=0.53)
        self.at("huge relative jump")
        self.play(Indicate(phone_label, color=YELLOW, scale_factor=1.07), run_time=1.0)

        self.at("on a sunny sidewalk")
        sidewalk = title("Sunny sidewalk", TEXT)
        self.play(swap(theater, sidewalk, 0.48))
        self.play(stage.outside.animate.set_fill(SUN_FIELD, 1), background.animate.set_value(2.88),
                  phone_label.animate.set_y(1.33), run_time=2.11, rate_func=linear)
        self.at("tiny fraction")
        self.play(Indicate(phone_label, color=YELLOW, scale_factor=1.07), run_time=0.72)
        self.finish()


class S10Adaptation(SpokenScene):
    def construct(self):
        stage = world()
        phase = ValueTracker(0)
        load = ValueTracker(0.42)
        response = ValueTracker(1.0)
        pad = always_redraw(lambda: pressure(load.get_value()))
        neural = signals(phase, lambda: 0.15 + 0.85 * response.get_value() ** 0.79,
                         dim_with_response=False)
        self.add(stage, scope_tag())
        self.at("what about your socks")
        initial_pressure = pressure(0.42)
        self.play(GrowFromEdge(initial_pressure, LEFT), run_time=0.75)
        self.remove(initial_pressure)
        self.add(pad, neural)
        steady = T("steady input", 32, GREEN).move_to(xy(LEFT_X, -2.05))
        self.play(FadeIn(steady), phase.animate.increment_value(1.7), run_time=1.15)

        gate_meter = response_meter(response, 1.36, lambda v: 0.12 + 0.88 * v)
        relay_meter = response_meter(response, 3.43, lambda v: 0.15 + 0.85 * v ** 0.79)
        receptors = T("receptors", 28, TEXT).move_to(xy(1.36, -1.25))
        later = T("later stages", 28, TEXT).move_to(xy(3.62, -1.57))
        self.at("at receptors and")
        self.play(FadeIn(gate_meter), FadeIn(receptors), phase.animate.increment_value(0.85), run_time=0.70)
        self.at("later neural stages")
        self.play(FadeIn(relay_meter), FadeIn(later), phase.animate.increment_value(1.2), run_time=0.74)

        adaptation = title("Sensory adaptation", TEAL)
        self.at("sensory adaptation lowers")
        self.play(FadeIn(adaptation), response.animate.set_value(0.80), phase.animate.increment_value(1.22),
                  run_time=1.09, rate_func=linear)
        self.at("lowers responsiveness")
        self.play(response.animate.set_value(0.52), phase.animate.increment_value(2.53),
                  run_time=1.88, rate_func=linear)
        self.at("prolonged exposure")
        self.play(response.animate.set_value(0.16), phase.animate.increment_value(3.82),
                  run_time=4.15, rate_func=linear)

        self.at("quieting steady signals")
        self.play(response.animate.set_value(0.01), phase.animate.increment_value(3.60),
                  stage.brain[0].animate.set_fill(GREY, opacity=0.07), run_time=2.87,
                  rate_func=linear)
        self.at("frees your nervous system")
        self.play(FadeOut(gate_meter), FadeOut(relay_meter), FadeOut(receptors),
                  FadeOut(later), FadeOut(adaptation), phase.animate.increment_value(1.55), run_time=1.52)
        change = T("pressure increases", 32, GREEN).move_to(steady)
        self.at("catch sudden new changes")
        self.play(load.animate.set_value(1.0), response.animate.set_value(1.0),
                  stage.brain[0].animate.set_fill(GREY, opacity=0.22),
                  swap(steady, change, 0.53), run_time=0.55)
        self.play(phase.animate.increment_value(4.1), run_time=1.65, rate_func=linear)
        self.finish()


class S11Handoff(SpokenScene):
    def construct(self):
        stage = world()
        phase = ValueTracker(0.3)
        train = signals(phase)
        pad = pressure(1.0)
        self.add(stage, pad, train, scope_tag())
        beam = plate(5.22, 0.52, PORT_IN - 2.61, PANEL_Y, GOLD, GOLD, stroke=0, radius=0.17)
        shades, _ = energy_slice()
        self.at("together transduction")
        self.play(ReplacementTransform(pad, beam), phase.animate.increment_value(1.53),
                  run_time=1.27, rate_func=linear)
        self.at("thresholds steady ratios")
        self.play(FadeIn(shades), phase.animate.increment_value(2.22), run_time=1.89, rate_func=linear)

        self.at("adaptation filter incoming")
        self.play(shades.animate.set_opacity(0.27), phase.animate.increment_value(2.43),
                  run_time=2.22, rate_func=linear)
        self.at("meaningful changes stand out")
        self.play(FadeOut(shades), stage.brain[0].animate.set_fill(TEAL, opacity=0.35),
                  phase.animate.increment_value(3.72), run_time=3.11, rate_func=linear)

        self.at("next see how")
        tile_x = -0.45
        icons = sensory_icons()
        for icon in icons:
            fit(icon, max_w=1.16, max_h=0.72).set_x(tile_x).set_z_index(2)
        tiles = VGroup(*[plate(1.38, 0.91, tile_x, icon.get_y(), BLUE, "#20475B", radius=0.20)
                         for icon in icons]).set_z_index(1)
        stage.gate.set_z_index(1)
        self.play(FadeOut(beam), ReplacementTransform(stage.gate, tiles), run_time=0.62)
        self.at("eyes ears body senses")
        self.play(FadeIn(icons[0]), phase.animate.increment_value(0.7), run_time=0.54)
        self.at("ears body senses")
        self.play(FadeIn(icons[1]), phase.animate.increment_value(0.7), run_time=0.49)
        self.at("body senses and")
        self.play(FadeIn(icons[2]), phase.animate.increment_value(0.95), run_time=0.66)
        self.at("chemical senses each")
        self.play(FadeIn(icons[3]), phase.animate.increment_value(0.80), run_time=0.60)

        self.at("capture their own narrow slice")
        inputs = VGroup(*[
            plate(4.66, 0.16, -3.29, icon.get_y(), color, stroke=0, radius=0.07)
            for icon, color in zip(icons, (GOLD, GREEN, GREEN, PURPLE))
        ])
        self.play(LaggedStart(*[GrowFromEdge(line, LEFT) for line in inputs], lag_ratio=0.21),
                  phase.animate.increment_value(2.4), run_time=1.5, rate_func=linear)
        self.finish()


class S12End(EndCard):
    LINE = "Senses filter energy into nerve signals, tracking change against background."
