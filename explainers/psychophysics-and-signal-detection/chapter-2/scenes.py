"""Signal Detection Theory, on a single sensory test bench.

Colour map: GOLD = tone or signal-plus-noise, BLUE = noise alone,
TEAL = neural evidence, WHITE = decisions and cutoffs. Grey is apparatus.
All distribution curves use the lesson's equal-spread Gaussian model.
"""

from statistics import NormalDist

from bp_parts import *
from bp_style import EndCard

LESSON = "Psychophysics and Signal Detection Theory"
PANEL_X = 1.93
TRAY_X = -4.79
SLATE = "#253B50"
PANEL_FILL = "#1C2938"
BEZEL = "#49647C"
SLOT_FILL = "#141D2B"
GLASS = "#263044"
PAPER = "#A1BDC9"
NORMAL_BELL = NormalDist()
SPREAD = 1
NOISE_PEAK = -1
SIGNAL_PEAK = 1
READING = 0
SOCKETS = (-0.65, 0.65)
QUESTION = "Same evidence, different answer?"
PLOT_BOX = (-2.04, 5.95, -2.30, 2.55)


def at_point(x, y):
    return np.array([x, y, 0.0])


def surface(x, y, width, height, fill=PANEL_FILL, edge=BEZEL, radius=0.22):
    return RoundedRectangle(
        width=width, height=height, corner_radius=radius, stroke_color=edge,
        stroke_width=2.7, fill_color=fill, fill_opacity=1,
    ).move_to(at_point(x, y))


def bench():
    """The same stimulus well and upright display in every shot."""
    well = surface(TRAY_X, -0.12, 3.35, 6.15, PANEL_FILL)
    bezel = surface(PANEL_X, 0, 9.32, 6.94, SLATE)
    display = surface(PANEL_X, 0, 9.04, 6.66, GLASS, BEZEL, radius=0.14)
    base = surface(0, -3.57, 13.25, 0.23, SLATE, BEZEL, radius=0.08)
    return VGroup(base, well, bezel, display)


def heading(words, size=38, y=2.93):
    return fit_text(words, max_w=8.1, size=size, min_size=28).move_to(at_point(PANEL_X, y))


def schematic():
    return scope_tag("schematic", size=28, color=TEXT).move_to(at_point(5.19, -2.92))


def phone():
    body = surface(TRAY_X, -0.05, 2.55, 4.70, SLATE, "#7899B0", radius=0.38)
    glass = surface(TRAY_X, -0.12, 2.25, 4.12, GLASS, BEZEL, radius=0.25)
    speaker = Line(at_point(TRAY_X - 0.22, 2.14), at_point(TRAY_X + 0.22, 2.14), color=PAPER, stroke_width=4)
    home = Line(at_point(TRAY_X - 0.28, -2.29), at_point(TRAY_X + 0.28, -2.29), color=PAPER, stroke_width=4)
    return VGroup(body, glass, speaker, home), speaker


def noise_trace(x0, x1, y, phase=0, amp=0.21):
    samples = np.linspace(0, 1, 105)
    ys = y + amp * (0.57 * np.sin(41 * samples + phase)
                    + 0.26 * np.sin(73 * samples - phase)
                    + 0.17 * np.sin(117 * samples + phase))
    return VMobject(stroke_color=BLUE, stroke_width=3.8).set_points_as_corners(
        [at_point(x0 + s * (x1 - x0), v) for s, v in zip(samples, ys)]
    )


def tone_trace(x0, x1, y):
    samples = np.linspace(0, 1, 120)
    ys = y + 0.47 * np.exp(-((samples - 0.52) / 0.16) ** 2) * np.sin(65 * samples)
    return VMobject(stroke_color=GOLD, stroke_width=4.4).set_points_as_corners(
        [at_point(x0 + s * (x1 - x0), v) for s, v in zip(samples, ys)]
    )


def listener(x, y, scale=1):
    head = Circle(radius=0.40, color=GREY, fill_color=SLOT_FILL, fill_opacity=1, stroke_width=4)
    shoulders = Arc(radius=0.76, start_angle=0.16 * PI, angle=0.68 * PI, color=GREY, stroke_width=5)
    shoulders.shift(DOWN * 1.18)
    ring = Circle(radius=0.37, color=TEXT, stroke_width=3.5).shift(DOWN * 1.18)
    group = VGroup(head, shoulders, ring).scale(scale).move_to(at_point(x, y))
    return group, ring


def flash_lamp(scene, ring, seconds=0.62):
    light = Dot(ring.get_center(), radius=ring.width * 0.46, color=WHITE)
    scene.play(FadeIn(light), run_time=seconds * 0.4)
    scene.play(FadeOut(light), run_time=seconds * 0.6)


def trial(color, radius=0.15):
    return Dot(radius=radius, color=color, stroke_color=SLOT_FILL, stroke_width=1.4)


def outcome_board():
    switch = surface(PANEL_X, 2.52, 2.0, 0.78, SLOT_FILL, GREY, radius=0.14)
    labels, lanes, trays = [], [], []
    for y, col, name, outcomes, top_padding in (
        (1.0, GOLD, "Tone + noise", ("Hit", "Miss"), 0),
        (-1.60, BLUE, "Noise only", ("False alarm", "Correct rejection"), 0.16),
    ):
        row = surface(PANEL_X, y + top_padding / 2, 8.25, 2.23 + top_padding, SLOT_FILL)
        row_name = T(name, 29, col).move_to(at_point(-0.64, y + 0.53))
        track = VGroup(*[trial(col, 0.115).move_to(at_point(-1.59 + i * 0.38, y - 0.21)) for i in range(6)])
        lanes.append(VGroup(row, row_name, track))
        for x, outcome in zip((2.26, 4.63), outcomes):
            text = "Correct\nrejection" if outcome == "Correct rejection" else outcome
            text_y = y + (0.58 if "\n" in text else 0.48)
            labels.append(T(text, 28, line_spacing=0.72).move_to(at_point(x, text_y)))
            trays.append(surface(x, y - 0.31, 1.93, 0.71, PANEL_FILL, BEZEL, radius=0.12))
    return switch, lanes, trays, labels


def evidence_plot():
    return Plot(PLOT_BOX, (-4.6, 4.6), (0, 0.435), color=GREY, stroke=2.7)


def bell(x, mean=0):
    return NORMAL_BELL.pdf((x - mean) / SPREAD) / SPREAD


def filled_curve(plot, fn, lo, hi, color, opacity):
    """Close the sampled probability density against the axis."""
    xs = np.linspace(lo, hi, 122)
    points = [plot.pt(x, fn(x)) for x in xs]
    points += [plot.pt(hi, 0), plot.pt(lo, 0), points[0]]
    return VMobject(stroke_width=0, fill_color=color, fill_opacity=opacity).set_points_as_corners(points)


def distribution(plot, mean, color):
    fn = lambda x: bell(x, mean)
    return VGroup(
        filled_curve(plot, fn, *plot.xr, color, 0.23),
        plot.curve(fn, color=color, width=5.1),
    )


def evidence_world():
    """Fixed axes, legend, scope tag and the two density distributions."""
    plot = evidence_plot()
    axis_name = T("Internal evidence", 30).move_to(at_point(PANEL_X, -2.91))
    legend = VGroup(
        T("Noise only", 29, BLUE).move_to(at_point(-0.34, 2.77)),
        T("Tone + noise", 29, GOLD).move_to(at_point(4.25, 2.77)),
    )
    curves = VGroup(distribution(plot, NOISE_PEAK, BLUE), distribution(plot, SIGNAL_PEAK, GOLD))
    return plot, VGroup(axis_name, schematic()), legend, curves


def evidence_marker(plot, color=WHITE, y=0.245):
    return Dot(plot.pt(READING, y), color=color, radius=0.135, stroke_color=PANEL_FILL, stroke_width=2.8)


def cutoff(plot, value):
    return Line(plot.pt(value, 0.03), plot.pt(value, 0.408), color=WHITE, stroke_width=7.1)


def predict_objects(plot):
    marker = evidence_marker(plot)
    post = cutoff(plot, -0.9).stretch_to_fit_height(2.30).move_to(at_point(TRAY_X, 0.0))
    handle = surface(TRAY_X, 0.98, 0.42, 0.34, PAPER, WHITE, radius=0.10)
    gate = VGroup(post, handle)
    sockets = VGroup(*[
        surface(plot.pt(x, 0)[0], -1.98, 0.53, 0.42, SLATE, PAPER, radius=0.11)
        for x in SOCKETS
    ])
    bezel = surface(TRAY_X, -2.27, 2.05, 0.91, "#516478", PAPER, radius=0.16)
    neutral = Circle(radius=0.28, color=WHITE, stroke_width=3.5, fill_color=SLOT_FILL, fill_opacity=1)
    neutral.move_to(bezel)
    cutoff_label = T("Response\ncriterion", 31).move_to(at_point(TRAY_X, 2.24))
    question = question_card(QUESTION, color=TEXT, y=2.96, size=36, max_w=7.8).move_to(at_point(PANEL_X, 2.97))
    guide = DashedLine(plot.pt(READING, 0.015), marker.get_bottom() + DOWN * 0.10,
                       color=WHITE, stroke_width=4, dash_length=0.15)
    return marker, gate, sockets, bezel, neutral, cutoff_label, question, guide


def peak_bracket(plot):
    a, b = plot.pt(NOISE_PEAK, 0.416), plot.pt(SIGNAL_PEAK, 0.416)
    beam = Line(a, b, color=WHITE, stroke_width=3)
    ends = VGroup(*[Line(p + DOWN * 0.10, p + UP * 0.07, color=WHITE, stroke_width=3) for p in (a, b)])
    label = T("Sensitivity", 30).move_to(at_point(TRAY_X, 2.32))
    return VGroup(beam, ends), label


def standard_world():
    plot = evidence_plot()
    curve = plot.curve(bell, color=WHITE, width=5.4)
    return plot, VGroup(curve, heading("Standard bell curve", 34, 2.88), schematic())


def standard_locator(plot, tracker):
    return always_redraw(lambda: Line(
        plot.pt(tracker.get_value(), 0), plot.pt(tracker.get_value(), bell(tracker.get_value())),
        color=WHITE, stroke_width=4.6,
    ))


def standard_share(plot, tracker, color):
    return always_redraw(lambda: filled_curve(plot, bell, plot.xr[0], tracker.get_value(), color, 0.68))


def trial_share(color, yes=4, total=6):
    return VGroup(*[
        Circle(radius=0.145, stroke_color=color, stroke_width=2.8, fill_color=color,
               fill_opacity=1 if i < yes else 0)
        for i in range(total)
    ]).arrange(RIGHT, buff=0.16).move_to(at_point(TRAY_X, -0.45))


def baggage_scan():
    plate = surface(TRAY_X, -0.15, 2.63, 2.64, GLASS, BLUE, radius=0.13)
    handle = Arc(radius=0.32, start_angle=0, angle=PI, color=BLUE, stroke_width=4).move_to(at_point(TRAY_X, 0.75))
    bag = surface(TRAY_X, -0.10, 1.96, 1.58, "#365560", BLUE)
    seams = VGroup(*[
        Line(at_point(x, -0.73), at_point(x, 0.52), color=BLUE, stroke_opacity=0.65, stroke_width=3)
        for x in (TRAY_X - 0.57, TRAY_X + 0.57)
    ])
    return VGroup(plate, handle, bag, seams)


def rule_label(text):
    return fit_text(text, max_w=3.00, size=30, min_size=28, weight=BOLD).move_to(at_point(TRAY_X, 2.11))


def score_tile(text, color, x, y):
    return boxed_label(text, color, size=31, pad=0.25, min_size=28, fill_opacity=0.12).move_to(at_point(x, y))


def score_slot(text, color, x):
    """Fit the panel chips in the strip between the plot axis and inner frame."""
    tile = score_tile(text, color, x, -2.68)
    tile.box.stretch_to_fit_height(0.56)
    return tile


def math_rows(words, y, x=PANEL_X, size=48):
    return M(words, size, WHITE).move_to(at_point(x, y))


def equation_terms(terms, y=0, center=PANEL_X, size=46):
    return VGroup(*[M(value, size, color) for value, color in terms]).arrange(RIGHT, buff=0.23).move_to(at_point(center, y))


def roc_rate(false_alarm, sensitivity):
    if false_alarm in (0, 1):
        return false_alarm
    return NORMAL_BELL.cdf(NORMAL_BELL.inv_cdf(false_alarm) + sensitivity)


def roc_trace(plot, sensitivity, color):
    # Sampling in z-space gives more resolution at the steep left edge.
    probabilities = [0, *[NORMAL_BELL.cdf(z) for z in np.linspace(-7, 7, 360)], 1]
    return VMobject(stroke_color=color, stroke_width=5.4).set_points_as_corners(
        [plot.pt(p, roc_rate(p, sensitivity)) for p in probabilities]
    )


def scan_stack(x, y, scale=1):
    """Identical schematic test films for both settings, with no depicted findings."""
    sheets = VGroup(*[
        surface(x + dx, y + dy, 2.40, 2.90, fill, GREY, radius=0.13)
        for dx, dy, fill in ((0.18, 0.18, "#263C47"), (0.09, 0.09, "#30505A"), (0, 0, "#162A36"))
    ])
    panel = surface(x, y - 0.12, 1.93, 2.23, "#466371", BLUE, radius=0.12)
    fields = VGroup(*[
        Ellipse(width=0.53, height=1.31, stroke_width=0, fill_color="#718893", fill_opacity=0.92)
        .move_to(at_point(x + dx, y - 0.12))
        for dx in (-0.46, 0.46)
    ])
    notch = Line(at_point(x - 0.89, y + 1.19), at_point(x - 0.50, y + 1.19), color=GREY, stroke_width=3)
    return VGroup(sheets, panel, fields, notch).scale(scale, about_point=at_point(x, y))


def setting_board():
    panels = TwoPanel("Routine screening", "Laboratory session", colors=(TEXT, TEXT),
                      top=2.29, bottom=-2.45, width=8.35, gap=0.35, size=29)
    panels.shift(RIGHT * PANEL_X)
    return panels


class S00Hook(SpokenScene):
    def construct(self):
        handset, speaker = phone()
        left, left_lamp = listener(0.10, 0.02, 1.65)
        right, right_lamp = listener(4.03, 0.02, 1.65)
        opening = question_card("More yeses, sharper ears?", color=TEXT, y=2.70, size=41)
        opening.move_to(at_point(PANEL_X, 2.72))
        local_noise = noise_trace(-5.58, -4.00, -0.10)
        noise = noise_trace(-1.76, 5.78, -1.95, amp=0.32)
        tone = tone_trace(-1.76, 5.78, -1.95)
        self.add(bench(), handset, opening, local_noise, schematic())

        self.at("Signals compete")
        self.play(Create(noise), speaker.animate.set_color(GOLD), run_time=1.37)
        self.play(Create(tone), run_time=1.26)
        self.at("Do more yeses")
        self.play(Transform(local_noise, noise_trace(-5.58, -4.00, -0.10, phase=1.5)), run_time=1.30)
        self.at("Two listeners")
        self.play(FadeIn(left, shift=UP * 0.22), FadeIn(right, shift=UP * 0.22), run_time=0.77)
        flash_lamp(self, left_lamp, 0.76)
        flash_lamp(self, right_lamp, 0.68)
        self.at("One says yes")
        flash_lamp(self, left_lamp, 0.82)
        flash_lamp(self, left_lamp, 0.82)
        self.at("Watch trials without")
        self.play(FadeOut(tone), FadeOut(opening), speaker.animate.set_color(PAPER), run_time=0.75)
        flash_lamp(self, left_lamp, 0.65)
        self.finish()


class S01Title(TitleCard):
    LESSON = LESSON
    TITLE = "Signal Detection Theory"

    def construct(self):
        handset, _ = phone()
        left, _ = listener(0.10, 0.02, 1.65)
        right, _ = listener(4.03, 0.02, 1.65)
        noise = noise_trace(-1.76, 5.78, -1.95, amp=0.32)
        local_noise = noise_trace(-5.58, -4.00, -0.10, phase=1.5)
        title = T(self.TITLE, 56, font=TITLE_FONT).move_to(at_point(PANEL_X, 0.68))
        rule = Line(at_point(PANEL_X - 1.10, 0.00), at_point(PANEL_X + 1.10, 0.00), color=GOLD, stroke_width=4)
        self.add(bench(), handset, left, right, noise, local_noise, schematic())
        self.play(FadeOut(left, shift=DOWN * 0.24), FadeOut(right, shift=DOWN * 0.24), run_time=0.40)
        self.play(FadeIn(title, shift=UP * 0.13), GrowFromCenter(rule),
                  Transform(noise, noise_trace(-1.76, 5.78, -1.95, phase=2.1, amp=0.32)),
                  Transform(local_noise, noise_trace(-5.58, -4.00, -0.10, phase=2.1)), run_time=1.14)
        self.wait(0.46)


class S02Outcomes(SpokenScene):
    def construct(self):
        handset, _ = phone()
        switch, lanes, trays, labels = outcome_board()
        yes = T("Yes", 32).move_to(switch)
        no = T("No", 32).move_to(switch)
        self.add(bench(), handset)
        self.at("Signal detection theory")
        self.play(FadeIn(lanes[0], shift=RIGHT * 0.25), run_time=1.30)
        self.play(FadeIn(lanes[1], shift=RIGHT * 0.25), run_time=1.26)
        self.play(FadeIn(switch), FadeIn(VGroup(*trays)), FadeOut(handset), run_time=1.00)
        self.play(FadeIn(yes), run_time=0.42)

        for cue, share_cue, lane, slot, color, count, name in (
            ("hit rate is", "share of tone", 0, 0, GOLD, 4, "Hit rate"),
            ("false alarm rate", "share of noise", 1, 2, BLUE, 2, "False-alarm rate"),
        ):
            self.at(cue)
            token = trial(color, 0.20).move_to(lanes[lane][2][-1])
            path = VMobject().set_points_as_corners([
                token.get_center(), at_point(0.75, trays[slot].get_y()), trays[slot].get_center(),
            ])
            self.add(token)
            self.play(MoveAlongPath(token, path), run_time=0.85)
            self.play(FadeIn(labels[slot]), trays[slot].animate.set_fill(color, 0.37), run_time=0.44)

            self.at(share_cue, lead=-0.28)
            name_label = T(name, 30, color).move_to(at_point(TRAY_X, 1.48))
            discs = VGroup(*[
                Circle(radius=0.34, stroke_color=color, stroke_width=3.5)
                for _ in range(6)
            ]).arrange_in_grid(rows=3, cols=2, buff=0.31).move_to(at_point(TRAY_X, -0.37))
            self.play(FadeIn(discs), FadeIn(name_label), run_time=0.50)
            self.play(LaggedStart(*[d.animate.set_fill(color, 1) for d in discs[:count]], lag_ratio=0.28),
                      run_time=1.10)
            self.play(FadeOut(VGroup(discs, name_label)), run_time=0.40)

        self.at("A no misses")
        self.play(swap(yes, no), run_time=0.43)
        gold = trial(GOLD, 0.20).move_to(lanes[0][2][-1])
        blue = trial(BLUE, 0.20).move_to(lanes[1][2][-1])
        self.play(gold.animate.move_to(trays[1]), run_time=0.62)
        self.play(FadeIn(labels[1]), trays[1].animate.set_fill(GOLD, 0.25), run_time=0.35)
        self.at("correctly rejects")
        self.play(blue.animate.move_to(trays[3]), run_time=0.84)
        self.play(FadeIn(labels[3]), trays[3].animate.set_fill(BLUE, 0.25), run_time=0.54)
        self.finish()


class S03Evidence(SpokenScene):
    def construct(self):
        plot, labels, legend, curves = evidence_world()
        _, lanes, _, _ = outcome_board()
        self.add(bench(), *lanes)

        self.at("Background clutter")
        self.play(FadeOut(VGroup(lanes[0][0], lanes[0][1], lanes[1][0], lanes[1][1])), Create(plot),
                  run_time=1.06)
        blue, gold = lanes[1][2], lanes[0][2]
        neural = noise_trace(-5.93, -3.64, 0.75, amp=0.54).set_color(TEAL)
        neural_name = T("Neural firing", 30, TEAL).move_to(at_point(TRAY_X, 1.73))
        self.at("neural firing")
        self.play(Create(neural), run_time=0.82)
        self.play(FadeIn(neural_name), run_time=0.34)
        self.at("evidence fluctuate")
        self.play(
            *[dot.animate.move_to(plot.pt(NOISE_PEAK + dx, 0.025)) for dot, dx in zip(blue, (-1.9, -1.0, -0.4, 0.1, 0.6, 1.25))],
            *[dot.animate.move_to(plot.pt(SIGNAL_PEAK + dx, 0.067)) for dot, dx in zip(gold, (-1.45, -0.65, -0.1, 0.4, 1.0, 1.7))],
            FadeIn(labels), run_time=1.78,
        )
        self.at("Noise only trials")
        self.play(FadeIn(curves[0][0]), Create(curves[0][1]), FadeOut(blue), run_time=1.64)
        self.play(FadeIn(legend[0]), run_time=0.43)
        self.at("Tone trials form")
        self.play(FadeIn(curves[1][0]), Create(curves[1][1]), FadeOut(gold),
                  FadeOut(neural), FadeOut(neural_name), run_time=1.62)
        self.play(FadeIn(legend[1]), run_time=0.41)
        self.at("Where they overlap")
        overlap = filled_curve(plot, lambda x: min(bell(x, NOISE_PEAK), bell(x, SIGNAL_PEAK)),
                               *plot.xr, TEAL, 0.66)
        self.play(FadeIn(overlap), run_time=0.63)
        n = trial(BLUE, 0.14).move_to(plot.pt(-2.12, 0.19))
        s = trial(GOLD, 0.14).move_to(plot.pt(2.05, 0.30))
        self.add(n, s)
        self.play(n.animate.move_to(plot.pt(READING, 0.201)), s.animate.move_to(plot.pt(READING, 0.289)), run_time=1.25)
        self.at("same reading", lead=0.36)
        marker = evidence_marker(plot)
        self.play(n.animate.move_to(marker), s.animate.move_to(marker), run_time=0.44)
        self.remove(n, s)
        self.add(marker)
        self.play(FadeOut(overlap), run_time=0.66)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        plot, labels, legend, curves = evidence_world()
        marker, gate, sockets, bezel, lamp, name, question, guide = predict_objects(plot)
        self.add(bench(), plot, curves, labels, marker)

        parked = gate.copy()
        gate.shift(RIGHT * 0.57)
        self.at("A response criterion")
        self.play(Create(gate), run_time=1.30)
        self.play(FadeIn(name), run_time=0.55)
        self.at("for saying yes", lead=0.05)
        self.play(FadeIn(bezel, shift=UP * 0.38), FadeIn(lamp), run_time=0.86)
        self.at("Hold one reading")
        self.play(Create(guide), run_time=1.01)
        self.at("Could it get")
        self.play(FadeIn(question, shift=UP * 0.12), run_time=0.68)
        self.at("under one cutoff", lead=0.25)
        self.play(FadeIn(sockets[0], shift=UP * 0.18), run_time=0.64)
        self.at("under another", lead=-0.05)
        self.play(FadeIn(sockets[1], shift=UP * 0.18), run_time=0.51)
        self.play(Transform(gate, parked), run_time=0.99)
        self.finish()


class S05Think(Scene):
    def construct(self):
        self.camera.background_color = ManimColor(BG)
        plot, labels, _, curves = evidence_world()
        self.add(bench(), plot, curves, labels, *predict_objects(plot))
        self.wait(4.5)


class S06Reveal(SpokenScene):
    def construct(self):
        plot, labels, legend, curves = evidence_world()
        marker, gate, sockets, bezel, lamp, name, question, guide = predict_objects(plot)
        yes = T("Yes", 39).move_to(at_point(TRAY_X, -1.54))
        no = T("No", 39).move_to(yes)
        bracket, sensitivity = peak_bracket(plot)
        self.add(bench(), plot, curves, labels, marker, gate, sockets, bezel, lamp, name, question, guide)
        self.at("Yes")
        first_cutoff = cutoff(plot, SOCKETS[0])
        self.play(ReplacementTransform(gate, first_cutoff), FadeOut(question), run_time=0.64)
        gate = first_cutoff
        self.play(FadeIn(yes), FadeIn(legend), lamp.animate.set_fill(WHITE, opacity=1), run_time=0.54)
        self.at("A stricter cutoff")
        self.play(Transform(gate, cutoff(plot, SOCKETS[1])), FadeOut(yes),
                  lamp.animate.set_fill(SLOT_FILL, opacity=1), run_time=1.66)
        self.play(FadeIn(no), run_time=0.42)
        self.at("Sensitivity is")
        self.play(FadeOut(VGroup(sockets, bezel, lamp, no, name, marker, guide)), Create(bracket), run_time=1.08)
        self.play(FadeIn(sensitivity), run_time=0.47)
        self.at("measured in units")
        ruler = DoubleArrow(plot.pt(NOISE_PEAK, 0.151), plot.pt(NOISE_PEAK + SPREAD, 0.151), buff=0,
                            color=WHITE, stroke_width=3.3, max_tip_length_to_length_ratio=0.19)
        unit = T("One shared\nspread", 29).move_to(at_point(TRAY_X, 1.38))
        spread = filled_curve(plot, lambda x: bell(x, NOISE_PEAK), NOISE_PEAK, NOISE_PEAK + SPREAD,
                              BLUE, 0.72)
        self.play(GrowFromCenter(ruler), FadeIn(spread), run_time=1.24)
        self.play(FadeIn(unit), run_time=0.47)
        self.at("Detecting a weak signal")
        self.play(FadeOut(VGroup(ruler, unit, spread)), run_time=0.71)
        c = ValueTracker(SOCKETS[1])
        self.remove(gate)
        gate = always_redraw(lambda: cutoff(plot, c.get_value()))
        left_tail = always_redraw(lambda: filled_curve(plot, lambda x: bell(x, NOISE_PEAK),
                                                       c.get_value(), plot.xr[1], BLUE, 0.54))
        right_tail = always_redraw(lambda: filled_curve(plot, lambda x: bell(x, SIGNAL_PEAK),
                                                        c.get_value(), plot.xr[1], GOLD, 0.54))
        self.add(gate)
        self.at("both peak separation")
        self.play(bracket.animate.set_stroke(width=5.0), run_time=0.53)
        self.add(left_tail, right_tail)
        self.bring_to_front(gate)
        self.at("how much evidence")
        self.play(c.animate.set_value(-0.28), run_time=1.62)
        self.finish()


class S07ZScore(SpokenScene):
    def construct(self):
        previous, labels, legend, curves = evidence_world()
        bracket, sensitivity = peak_bracket(previous)
        bracket.set_stroke(width=5)
        gate = cutoff(previous, -0.28)
        plot, standard = standard_world()
        z = ValueTracker(-2.6)
        share = standard_share(plot, z, GOLD)
        locator = standard_locator(plot, z)
        lane = trial_share(GOLD)
        tag = T("z score", 33).move_to(at_point(TRAY_X, 1.97))
        share_tag = T("Share to the left", 30).move_to(at_point(TRAY_X, 0.44))
        tails = VGroup(
            filled_curve(previous, lambda x: bell(x, NOISE_PEAK), -0.28, previous.xr[1], BLUE, 0.54),
            filled_curve(previous, lambda x: bell(x, SIGNAL_PEAK), -0.28, previous.xr[1], GOLD, 0.54),
        )
        spread_blue = DoubleArrow(
            previous.pt(NOISE_PEAK, 0.242), previous.pt(NOISE_PEAK + SPREAD, 0.242),
            buff=0, color=BLUE, stroke_width=3.5, max_tip_length_to_length_ratio=0.18,
        )
        spread_gold = DoubleArrow(
            previous.pt(SIGNAL_PEAK, 0.242), previous.pt(SIGNAL_PEAK + SPREAD, 0.242),
            buff=0, color=GOLD, stroke_width=3.5, max_tip_length_to_length_ratio=0.18,
        )
        same_spread_label = T("Same spread", 30).move_to(at_point(TRAY_X, 1.38))
        spread_ticks = VGroup(*[
            Line(previous.pt(k, 0), previous.pt(k, 0) + DOWN * 0.16, color=WHITE, stroke_width=3.2)
            for k in range(-4, 5)
        ])
        scale_label = T("Shared spread scale", 30).move_to(at_point(PANEL_X, -2.91))
        self.add(bench(), previous, curves, tails, labels, legend, bracket, sensitivity, gate)

        self.at("Assume both curves")
        self.play(FadeOut(VGroup(bracket, sensitivity, gate, tails)), run_time=0.45)
        self.play(GrowFromCenter(spread_blue), GrowFromCenter(spread_gold), FadeIn(same_spread_label), run_time=0.90)

        self.at("put both rates")
        self.play(Create(spread_ticks), swap(labels[0], scale_label), run_time=0.80)

        self.at("a z score")
        self.play(
            FadeOut(VGroup(legend, spread_blue, spread_gold, same_spread_label, spread_ticks, scale_label,
                           curves[0][0], curves[1])),
            run_time=0.45,
        )
        self.play(
            Transform(curves[0][1], standard[0]),
            FadeIn(standard[1]),
            run_time=0.95,
        )
        self.remove(previous, labels[1], curves[0][1], standard[1])
        self.add(plot, share, *standard, locator)
        self.play(FadeIn(tag), run_time=0.35)

        self.at("A z score", nth=1)
        self.play(FadeIn(lane, shift=RIGHT * 0.23), run_time=0.55)

        self.at("standard bell")
        self.play(z.animate.set_value(NORMAL_BELL.inv_cdf(4 / 6)), run_time=1.05)

        self.at("that share to its left")
        share_dots = lane[:4].copy()
        self.add(share_dots)
        self.play(ReplacementTransform(share_dots, share), FadeIn(share_tag), run_time=0.90)
        self.finish()


class S08BalancedRates(SpokenScene):
    def construct(self):
        plot, standard = standard_world()
        z = ValueTracker(NORMAL_BELL.inv_cdf(4 / 6))
        share = standard_share(plot, z, GOLD)
        locator = standard_locator(plot, z)
        lane = trial_share(GOLD)
        tag = T("z score", 33).move_to(at_point(TRAY_X, 1.97))
        share_tag = T("Share to the left", 30).move_to(at_point(TRAY_X, 0.44))
        scan = baggage_scan()
        rule = rule_label("Balanced\nerror costs")
        rate_hit = score_tile("Hits 84.1%", GOLD, TRAY_X, -2.28)
        rate_fa = score_tile("False alarms\n15.9%", BLUE, TRAY_X, -2.35)
        hit_slot = score_slot("z(H)   +1", GOLD, -0.42)
        fa_slot = score_slot("z(FA)   −1", BLUE, 2.77)
        self.add(bench(), plot, share, *standard, locator, lane, tag, share_tag)

        self.at("In a made up")
        self.play(FadeOut(VGroup(lane, tag, share_tag)), run_time=0.34)
        self.play(FadeIn(scan, shift=DOWN * 0.58), run_time=1.10)
        self.at("error costs start")
        self.play(FadeIn(rule), run_time=0.68)
        self.at("Hits at 84")
        self.play(z.animate.set_value(1), run_time=1.37)
        self.play(FadeIn(rate_hit), run_time=0.34)
        self.at("plus one")
        self.play(swap(rate_hit, hit_slot), run_time=0.91)
        self.at("False alarms at")
        self.remove(share, locator)
        z.set_value(-2.9)
        blue_share = standard_share(plot, z, BLUE)
        self.add(blue_share, *standard, locator)
        self.play(z.animate.set_value(-1), run_time=1.48)
        self.play(FadeIn(rate_fa), run_time=0.37)
        self.at("minus one")
        self.play(swap(rate_fa, fa_slot), run_time=0.87)
        self.finish()


class S09BalancedMath(SpokenScene):
    def construct(self):
        plot, standard = standard_world()
        z = ValueTracker(-1)
        share, locator = standard_share(plot, z, BLUE), standard_locator(plot, z)
        hits = score_slot("z(H)   +1", GOLD, -0.42)
        false_alarms = score_slot("z(FA)   −1", BLUE, 2.77)
        d_formula = math_rows("d′ = z(H) − z(FA)", 1.21)
        d_terms = equation_terms([("1", GOLD), ("−", WHITE), ("(−1)", BLUE), ("=", WHITE), ("2", WHITE)], y=-0.10)
        c_formula = math_rows("c = −0.5 × [z(H) + z(FA)]", 1.21, size=37)
        c_terms = equation_terms([("−0.5 × [", WHITE), ("1", GOLD), ("+", WHITE), ("(−1)", BLUE),
                                  ("]", WHITE)], y=-0.10, size=41)
        c_zero = math_rows("c = 0", -1.15, size=42)
        working = surface(PANEL_X, -0.52, 7.88, 2.49, SLATE, BEZEL)
        evidence, labels, legend, curves = evidence_world()
        gate = cutoff(evidence, 0)
        d_result = math_rows("d′ = 2", -1.95, x=TRAY_X, size=36)
        c_result = math_rows("c = 0", -2.55, x=TRAY_X, size=36)
        self.add(bench(), baggage_scan(), rule_label("Balanced\nerror costs"), plot, share, *standard, locator,
                 hits, false_alarms)

        self.at("Those two z")
        self.remove(share, locator)
        self.play(FadeOut(VGroup(plot, standard)), run_time=0.40)
        self.play(ReplacementTransform(VGroup(hits, false_alarms), d_formula), run_time=0.65)
        self.play(FadeIn(working), run_time=0.25)

        self.at("sensitivity")
        self.play(FadeIn(d_terms[0]), FadeIn(d_terms[1]), run_time=0.50)
        self.play(FadeIn(d_terms[2]), run_time=0.60)

        self.at("of 2", lead=0.05)
        self.play(FadeIn(VGroup(d_terms[3], d_terms[4])), FadeIn(d_result), run_time=0.42)

        self.at("a criterion", lead=0.10)
        self.play(FadeOut(d_terms), working.animate.set_fill(PANEL_FILL, 1), run_time=0.35)
        self.play(swap(d_formula, c_formula), run_time=0.45)
        self.play(FadeIn(VGroup(*c_terms[1:4])), run_time=0.35)
        self.play(FadeIn(c_terms[0]), FadeIn(c_terms[4]), run_time=0.35)

        self.at("0", lead=0.05)
        self.play(FadeIn(c_zero), FadeIn(c_result), run_time=0.40)

        self.at("unbiased cutoff", lead=-0.12)
        self.play(FadeOut(VGroup(working, c_formula, c_terms, c_zero)), run_time=0.40)
        self.play(FadeIn(VGroup(evidence, curves, labels, legend)), run_time=0.40)

        self.at("halfway between")
        self.play(Create(gate), run_time=0.90)
        self.finish()


class S10StrictMath(SpokenScene):
    def construct(self):
        plot, labels, legend, curves = evidence_world()
        gate = cutoff(plot, 0)
        old_rule = rule_label("Balanced\nerror costs")
        strict_rule = rule_label("Strict false-alarm\npenalty")
        d_old = math_rows("d′ = 2", -1.95, x=TRAY_X, size=36)
        c_old = math_rows("c = 0", -2.55, x=TRAY_X, size=36)
        hits = score_slot("Hits 50%", GOLD, -0.42)
        false_alarms = score_slot("False alarms 2.3%", BLUE, 2.77)
        hz = score_slot("z(H)    0", GOLD, -0.42)
        faz = score_slot("z(FA)   −2", BLUE, 2.77)
        d_formula = math_rows("d′ = z(H) − z(FA)", 0.90, size=42)
        sensitivity = equation_terms([("0", GOLD), ("−", WHITE), ("(−2)", BLUE), ("=", WHITE), ("2", WHITE)], y=-0.35)
        c_formula = math_rows("c = −0.5 × [z(H) + z(FA)]", 0.90, size=37)
        criterion = equation_terms([("−0.5 × [", WHITE), ("0", GOLD), ("+", WHITE), ("(−2)", BLUE),
                                     ("]", WHITE), ("=", WHITE), ("+1", WHITE)], y=-0.35, size=38)
        new_result = math_rows("c = +1", -2.18, x=TRAY_X, size=38)
        label = heading("Sensitivity", 34, y=2.15)
        criterion_label = heading("Criterion", 34, y=2.15)
        working = surface(PANEL_X, -0.10, 7.8, 3.10, PANEL_FILL, BEZEL)
        self.add(bench(), baggage_scan(), old_rule, d_old, c_old, plot, curves, labels, legend, gate)

        self.at("Penalize false alarms")
        self.play(FadeOut(VGroup(d_old, c_old, gate)), swap(old_rule, strict_rule), run_time=0.90)
        self.at("on the same scans")
        self.play(FadeOut(labels), run_time=0.45)

        self.at("50", lead=0.05)
        self.play(FadeIn(hits), run_time=0.35)
        self.at("0", lead=0.05)
        self.play(swap(hits, hz), run_time=0.55)

        self.at("2", lead=0.05)
        self.play(FadeIn(false_alarms), run_time=0.35)
        self.at("minus 2", lead=0.05)
        self.play(swap(false_alarms, faz), run_time=0.50)

        self.at("Sensitivity stays")
        self.play(FadeOut(VGroup(plot, curves, legend)), run_time=0.40)
        self.play(FadeIn(working), FadeIn(label), FadeIn(d_formula), run_time=0.45)
        self.play(FadeIn(sensitivity[0]), FadeIn(sensitivity[1]), run_time=0.45)
        self.play(FadeIn(sensitivity[2]), run_time=0.55)

        self.at("still 2", lead=0.0)
        self.play(FadeIn(VGroup(sensitivity[3], sensitivity[4])), run_time=0.35)

        self.at("moves", lead=0.0)
        self.play(
            swap(label, criterion_label),
            swap(d_formula, c_formula),
            FadeOut(sensitivity),
            working.animate.set_fill(SLATE, 1),
            run_time=0.55,
        )
        self.play(FadeIn(VGroup(*criterion[:5])), run_time=0.60)

        self.at("plus 1", lead=0.0)
        self.play(FadeIn(VGroup(criterion[5], criterion[6])), FadeIn(new_result), run_time=0.40)

        self.at("means", lead=0.15)
        self.play(FadeOut(VGroup(working, criterion_label, c_formula, criterion, hz, faz)), run_time=0.30)
        self.play(FadeIn(VGroup(plot, curves, labels, legend, gate)), run_time=0.35)
        self.play(Transform(gate, cutoff(plot, 1)), run_time=0.85)
        self.finish()


class S11Roc(SpokenScene):
    def construct(self):
        evidence, labels, legend, curves = evidence_world()
        gate = cutoff(evidence, 1)
        scan = baggage_scan()
        strict_rule = rule_label("Strict false-alarm\npenalty")
        result = math_rows("c = +1", -2.18, x=TRAY_X, size=38)
        plot = Plot((-1.62, 5.91, -2.30, 2.61), (0, 1), (0, 1), color=GREY)
        x_axis = T("False-alarm rate", 32).move_to(at_point(PANEL_X, -2.90))
        y_axis = T("Hit rate", 32).rotate(PI / 2).move_to(at_point(-2.19, 0.15))
        standard = roc_trace(plot, 2, TEAL)
        higher = roc_trace(plot, 2.8, TEXT)
        p_balanced, p_strict = NORMAL_BELL.cdf(-1), NORMAL_BELL.cdf(-2)
        p = ValueTracker(p_balanced)
        dot = plot.dot(p.get_value, lambda: roc_rate(p.get_value(), 2), color=WHITE, ring=PANEL_FILL, radius=0.124)
        balanced_pin = Dot(plot.pt(p_balanced, roc_rate(p_balanced, 2)), radius=0.092, color=TEAL,
                           stroke_color=WHITE, stroke_width=2)
        strict_pin = Dot(plot.pt(p_strict, roc_rate(p_strict, 2)), radius=0.092, color=TEAL,
                         stroke_color=WHITE, stroke_width=2)
        pairs = Ledger([("Balanced", "15.9%, 84.1%", TEXT), ("Strict", "2.3%, 50%", TEXT)],
                       top_left=(-6.30, 0.05), width=3.03, row_h=1.12, key_w=2.7, size=29)
        for row in pairs.rows:
            row[1].become(T("15.9%, 84.1%" if row is pairs.rows[0] else "2.3%, 50%", 29)
                          .move_to(row[0], aligned_edge=LEFT).shift(DOWN * 0.47))
        roc_name = heading("Receiver Operating Characteristic", 35, y=2.92)
        schematic_label = schematic()
        self.add(bench(), evidence, labels, legend, curves, gate, scan, strict_rule, result)

        self.at("Plot false alarm")
        self.play(FadeOut(VGroup(evidence, labels, legend, curves, gate, scan, strict_rule, result)), run_time=0.52)
        self.play(Create(plot.axes[0]), FadeIn(x_axis), run_time=1.00)
        self.at("hit rate up")
        self.play(Create(plot.axes[1]), FadeIn(y_axis), run_time=0.90)
        self.at("The cutoff shifts")
        self.play(Create(standard), run_time=1.27)
        self.add(dot)
        self.play(pairs.reveal(0), FadeIn(balanced_pin), run_time=0.62)
        self.at("receiver operating characteristic")
        self.play(FadeIn(roc_name), run_time=0.62)
        self.play(p.animate.set_value(p_strict), run_time=1.67)
        self.play(pairs.reveal(1), FadeIn(strict_pin), run_time=0.59)
        self.at("Higher sensitivity")
        self.play(Create(higher), FadeIn(schematic_label), run_time=1.67)
        self.at("more hits at the same")
        shared_p = 0.32
        low = plot.pt(shared_p, roc_rate(shared_p, 2))
        high = plot.pt(shared_p, roc_rate(shared_p, 2.8))
        guide = Arrow(low, high, buff=0, color=WHITE, stroke_width=6,
                      max_tip_length_to_length_ratio=0.32)
        guides = VGroup(
            DashedLine(plot.pt(shared_p, 0), low, color=WHITE, stroke_width=3.6, dash_length=0.16),
            DashedLine(plot.pt(0, roc_rate(shared_p, 2.8)), high, color=WHITE, stroke_width=3.6, dash_length=0.16),
        )
        self.play(GrowArrow(guide), Create(guides), run_time=1.38)
        self.finish()


class S12Mammograms(SpokenScene):
    def construct(self):
        scans = scan_stack(TRAY_X, -0.22)
        routine = heading("Routine screening", 43, y=2.77)
        about = T("About 1% of cases", 43).move_to(at_point(PANEL_X, 0.4))
        lab = heading("Laboratory session", 43, y=2.77)
        six = T("6 radiologists", 36).move_to(at_point(PANEL_X, -2.46))
        half = T("50% of cases", 38).move_to(at_point(PANEL_X, 1.87))
        lab_center = at_point(PANEL_X, -0.17)
        self.add(bench())

        self.at("Rarity can matter")
        clinic_tray = surface(PANEL_X, 0.18, 7.25, 3.36, PANEL_FILL, BEZEL)
        self.play(FadeIn(clinic_tray), FadeIn(scans, shift=DOWN * 1.35), run_time=1.46)
        self.at("In routine screening")
        self.play(FadeIn(routine, shift=UP * 0.14), run_time=0.91)
        self.at("about 1 of cases")
        self.play(FadeIn(about, shift=UP * 0.15), run_time=1.27)
        self.at("radiologists read")
        self.play(scans.animate.shift(UP * 0.31), run_time=1.65)
        self.at("Six reread")
        self.play(FadeOut(about), swap(routine, lab), run_time=0.51)
        self.remove(clinic_tray)
        self.play(scans.animate.move_to(lab_center), FadeIn(six), run_time=1.14)
        self.at("where half showed")
        self.play(FadeIn(half), run_time=0.65)
        self.finish()


def _setting_card(title, subtitle):
    label = Paragraph(title, subtitle, font=FONT, font_size=30, color=TEXT, alignment="center", line_spacing=0.8)
    box = RoundedRectangle(
        corner_radius=0.14, width=4.15, height=1.55,
        stroke_color=TEXT, stroke_width=2.5, fill_color=TEXT, fill_opacity=0.14,
    )
    label.move_to(box)
    card = VGroup(box, label)
    card.box = box
    return card


class S13Interpret(SpokenScene):
    def construct(self):
        scans = scan_stack(TRAY_X, -0.22).move_to(at_point(PANEL_X, -0.17))
        lab = heading("Laboratory session", 43, y=2.77)
        six = T("6 radiologists", 36).move_to(at_point(PANEL_X, -2.46))
        half = T("50% of cases", 38).move_to(at_point(PANEL_X, 1.87))
        left_setting = _setting_card("Routine screening:", "about 1%")
        right_setting = _setting_card("Laboratory session:", "50%")
        VGroup(left_setting, right_setting).arrange(RIGHT, buff=0.45).move_to(at_point(PANEL_X, 1.05))
        question = question_card("Which way should the cutoff move?", color=TEXT, y=-1.35, size=38, max_w=7.8)
        question.move_to(at_point(PANEL_X, -1.35))
        self.add(bench(), scans, lab, six, half)

        self.at("Same scans")
        self.play(FadeOut(VGroup(lab, six, half)), scans.animate.move_to(at_point(TRAY_X, -0.22)), run_time=0.85)
        self.at("different odds")
        self.play(FadeIn(left_setting, shift=UP * 0.14), FadeIn(right_setting, shift=UP * 0.14), run_time=0.75)

        self.at("identical between clinic")
        self.play(
            left_setting.box.animate.set_fill(TEXT, opacity=0.24),
            right_setting.box.animate.set_fill(TEXT, opacity=0.24),
            run_time=0.75,
        )
        self.play(
            left_setting.box.animate.set_fill(TEXT, opacity=0.14),
            right_setting.box.animate.set_fill(TEXT, opacity=0.14),
            run_time=0.75,
        )

        self.at("targets are rare")
        self.play(left_setting.box.animate.set_stroke(GOLD, width=3.5), run_time=0.55)
        self.play(left_setting.box.animate.set_stroke(TEXT, width=2.5), run_time=0.55)

        self.at("which way should")
        self.play(FadeIn(question, shift=UP * 0.12), run_time=0.70)
        self.finish()


class S14Return(SpokenScene):
    def construct(self):
        scans = scan_stack(TRAY_X, -0.22)
        left_setting = _setting_card("Routine screening:", "about 1%")
        right_setting = _setting_card("Laboratory session:", "50%")
        VGroup(left_setting, right_setting).arrange(RIGHT, buff=0.45).move_to(at_point(PANEL_X, 1.05))
        question = question_card("Which way should the cutoff move?", color=TEXT, y=-1.35, size=38, max_w=7.8)
        question.move_to(at_point(PANEL_X, -1.35))

        plot, labels, legend, curves = evidence_world()
        handset, _ = phone()
        handset.set_height(2.56).move_to(at_point(TRAY_X, 0.63))
        listeners = VGroup(listener(-5.58, -1.55, 0.78)[0], listener(-4.01, -1.55, 0.78)[0])
        c = ValueTracker(0.90)
        gate = always_redraw(lambda: cutoff(plot, c.get_value()))
        noise = lambda x: bell(x, NOISE_PEAK)
        tone = lambda x: bell(x, SIGNAL_PEAK)
        tails = VGroup(
            always_redraw(lambda: filled_curve(plot, noise, c.get_value(), plot.xr[1], BLUE, 0.51)),
            always_redraw(lambda: filled_curve(plot, tone, c.get_value(), plot.xr[1], GOLD, 0.51)),
        )
        self.add(bench(), scans, left_setting, right_setting, question)

        self.at("Hold that question")
        self.play(
            FadeOut(VGroup(scans, left_setting, right_setting, question)),
            Create(plot),
            FadeIn(curves),
            FadeIn(labels),
            FadeIn(legend),
            run_time=1.10,
        )

        self.at("Back to the two")
        self.play(FadeIn(handset, shift=DOWN * 0.16), FadeIn(listeners, shift=UP * 0.16), run_time=0.95)

        self.at("More yeses can")
        self.play(Create(gate), run_time=0.75)
        self.add(tails)
        self.bring_to_front(gate)

        self.at("lower bar")
        self.play(c.animate.set_value(-0.70), run_time=1.80)

        self.at("Compare hits with")
        self.play(FadeOut(VGroup(handset, listeners, legend)), run_time=0.45)
        hit = T("Hit rate", 31, GOLD).move_to(at_point(TRAY_X, 1.47))
        false_alarm = T("False-alarm rate", 31, BLUE).move_to(at_point(TRAY_X, -0.67))
        hi_track = surface(TRAY_X, 0.82, 2.56, 0.32, PANEL_FILL, BEZEL, radius=0.09)
        fa_track = surface(TRAY_X, -1.31, 2.56, 0.32, PANEL_FILL, BEZEL, radius=0.09)
        boxes = VGroup(hi_track, fa_track)

        def bar(track, mean, color):
            fraction = NORMAL_BELL.cdf((mean - c.get_value()) / SPREAD)
            left_edge = track.get_left() + RIGHT * 0.07
            return Rectangle(width=2.42 * fraction, height=0.18, stroke_width=0, color=color, fill_opacity=1
                             ).next_to(left_edge, RIGHT, buff=0)

        rates = VGroup(always_redraw(lambda: bar(hi_track, SIGNAL_PEAK, GOLD)),
                       always_redraw(lambda: bar(fa_track, NOISE_PEAK, BLUE)))
        gold_dots = VGroup(
            trial(GOLD, 0.13).move_to(plot.pt(1.05, 0.18)),
            trial(GOLD, 0.13).move_to(plot.pt(1.75, 0.12)),
        )
        blue_dots = VGroup(
            trial(BLUE, 0.13).move_to(plot.pt(-0.42, 0.11)),
            trial(BLUE, 0.13).move_to(plot.pt(0.20, 0.06)),
        )
        self.play(FadeIn(boxes), FadeIn(hit), FadeIn(false_alarm), run_time=0.55)
        self.play(
            gold_dots[0].animate.move_to(hi_track),
            gold_dots[1].animate.move_to(hi_track),
            blue_dots[0].animate.move_to(fa_track),
            blue_dots[1].animate.move_to(fa_track),
            run_time=0.85,
        )
        self.remove(*gold_dots, *blue_dots)
        self.add(rates)

        self.at("how clearly the signal")
        self.play(c.animate.set_value(-1.15), run_time=1.20)
        self.remove(tails, rates, gate)
        self.play(FadeOut(VGroup(hit, false_alarm, boxes, labels)), run_time=0.50)
        self.finish()


class S15End(EndCard):
    LINE = "Pair hits with false alarms to separate sensitivity from caution."
