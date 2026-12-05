"""Chapter 2 of Research Designs: Describing, Correlating and Experimenting."""

from bp_parts import *
from bp_style import EndCard

# BLUE: observation and people. GOLD: measured outcomes. TEAL: experiment.
# GREEN: controls and safeguards. RED: confounds and bias. GREY: structure.
SLATE = "#263347"
ERROR_PANEL = "#492D37"
TEXT_MUTED = "#B8C4D2"
BLUE_PANEL = "#204254"
TEAL_PANEL = "#1C454A"
GREEN_PANEL = "#324235"
GOLD_PANEL = "#483923"
CHAMBER_X = (-4.625, 0.125)
OUTCOME_X = (4.05, 5.46)
RADII = (0.14, 0.28, 0.21, 0.32, 0.19, 0.25, 0.16, 0.29)
SPLITS = ((0, 3, 4, 7), (1, 3, 4, 6), (0, 3, 5, 6), (0, 2, 5, 7))
CAPSULE_Y = -1.05


def point(x, y):
    return np.array([x, y, 0.0])


def label(words, x, y, color=TEXT, size=30):
    return T(words, size, color).move_to(point(x, y))


def frame(w, h, x, y, color, fill):
    return RoundedRectangle(width=w, height=h, corner_radius=0.22,
                            stroke_color=color, stroke_width=2.5,
                            fill_color=fill, fill_opacity=1).move_to(point(x, y))


def arrow(a, b, color):
    return Arrow(a, b, buff=0, color=color, stroke_width=4, max_tip_length_to_length_ratio=0.2)


def person(x, y, color=BLUE, height=2.2):
    head = Circle(radius=0.25, stroke_color=color, stroke_width=3.5,
                  fill_color=color, fill_opacity=0.32).move_to(UP * 0.48)
    shoulders = RoundedRectangle(width=1.14, height=0.76, corner_radius=0.33,
                                 stroke_color=color, stroke_width=3.5,
                                 fill_color=color, fill_opacity=0.24).move_to(DOWN * 0.31)
    return VGroup(shoulders, head).set_height(height).move_to(point(x, y))


def switch(x, y, width=2.55, height=1.22):
    housing = RoundedRectangle(width=width, height=height, corner_radius=height * 0.48,
                               stroke_color=TEAL, stroke_width=5,
                               fill_color=BG, fill_opacity=1).move_to(point(x, y))
    button = Dot(point(x - (width - height) / 2, y), radius=height * 0.34, color=TEAL).set_z_index(1)
    return housing, button, point(x + (width - height) / 2, y)


def experiment_switch():
    return switch(CHAMBER_X[0], -1.05, width=2.35, height=0.95)


def capsule(x, y, width=1.65):
    # Both treatments use the same visible shell. The condition colors live on the chamber frames.
    shell = RoundedRectangle(width=width, height=0.62, corner_radius=0.29, stroke_color=TEXT,
                             stroke_width=3, fill_color=TEXT, fill_opacity=0.88).move_to(point(x, y))
    seam = Line(point(x, y - 0.28), point(x, y + 0.28), stroke_color=GREY, stroke_width=3)
    return VGroup(shell, seam)


def open_hand(x, y):
    return Polygon(*[point(x + dx, y + 0.70 * dy) for dx, dy in (
        (-0.94, -0.24), (-0.53, -0.24), (0.07, -0.40), (0.83, -0.03),
        (0.93, 0.16), (0.77, 0.25), (0.24, 0.04), (-0.12, 0.20),
        (-0.49, 0.16), (-0.94, 0.08))],
        stroke_color=GREEN, stroke_width=3, fill_color=GREEN, fill_opacity=0.45)


def chambers():
    panels = TwoPanel("Experimental group", "Control group", colors=(TEAL, GREEN),
                      width=8.6, gap=0.9, top=2.2, bottom=-2.8, size=30).shift(LEFT * 2.25)
    panels.left_frame.set_fill(TEAL_PANEL, 1)
    panels.right_frame.set_fill(GREEN_PANEL, 1)
    return panels


def participants():
    return VGroup(*(person(x, 0.62, height=1.55) for x in CHAMBER_X))


def outcomes(title, heights):
    if title == "Dependent variable":
        title = "Dependent\nvariable"
    board = frame(2.83, 5.0, 4.845, -0.3, GOLD, GOLD_PANEL)
    head = label(title, 4.72, 1.65, GOLD, 28)
    tracks = VGroup(*(frame(0.84, 2.7, x, -0.68, GOLD, BG) for x in OUTCOME_X))
    bars = VGroup(*(
        RoundedRectangle(width=0.63, height=h, corner_radius=min(0.12, h / 2),
                         stroke_width=0, fill_color=GOLD, fill_opacity=1)
        .move_to(point(x, -1.89 + h / 2))
        for x, h in zip(OUTCOME_X, heights)
    ))
    baseline = frame(2.56, 0.57, 4.72, -2.40, GREEN, GREEN_PANEL)
    baseline = VGroup(baseline, label("Fair baseline", 4.72, -2.40, GREEN, 28))
    return board, head, tracks, bars, baseline


def filled_outcome(title, heights):
    return VGroup(*outcomes(title, heights)[:4])


def clock_face(x, y, hour):
    center = point(x, y)
    color = RED if hour == 8 else "#DF847B"
    dial = Circle(radius=0.48, color=color, stroke_width=4,
                  fill_color="#643E45", fill_opacity=1).move_to(center)
    marks = VGroup(*(Line(center + 0.36 * rotate_vector(UP, i * PI / 2),
                          center + 0.41 * rotate_vector(UP, i * PI / 2), color=color, stroke_width=2)
                     for i in range(4)))
    hands = VGroup(Line(center, center + UP * 0.30, color=color, stroke_width=4),
                   Line(center, center + 0.24 * rotate_vector(UP, -hour * TAU / 12),
                        color=color, stroke_width=5))
    return VGroup(dial, marks, hands, Dot(center, radius=0.04, color=color))


def wheel(x, y, radius=0.75):
    center = point(x, y)
    sectors = VGroup(*(
        Sector(radius=radius, start_angle=i * PI / 3, angle=PI / 3,
               arc_center=center, stroke_color=GREEN, stroke_width=1.5,
               fill_color=color, fill_opacity=1)
        for i, color in enumerate((GREEN_PANEL, GREEN, GREEN_PANEL, GREEN, GREEN_PANEL, GREEN))
    ))
    pointer = Triangle(stroke_width=0, fill_color=TEXT, fill_opacity=1).set_height(0.22)
    pointer.rotate(PI / 2).move_to(center + RIGHT * (radius + 0.10))
    return sectors, pointer


def assignment_wheel():
    return wheel(4.72, -1.85, 0.58)


def volunteers(locations, radii=RADII):
    return VGroup(*(Dot(point(x, y), radius=r, color=BLUE) for (x, y), r in zip(locations, radii)))


def assigned_locations(left_indices):
    lanes = (
        [point(CHAMBER_X[0] + dx, y) for dx, y in ((-0.6, 0.6), (0.6, 0.6), (-0.6, -0.6), (0.6, -0.6))],
        [point(CHAMBER_X[1] + dx, y) for dx, y in ((-0.6, 0.6), (0.6, 0.6), (-0.6, -0.6), (0.6, -0.6))],
    )
    sides = tuple(iter(lane) for lane in lanes)
    return [next(sides[i not in left_indices]) for i in range(len(RADII))]


def prediction():
    q = question_card("Did caffeine alone help?", ["○  Yes", "○  No"], y=3.22,
                      color=TEXT, size=38, chip_size=28, chips_at=point(0, 0))
    for option in q.chips:
        option[0].stretch_to_fit_width(2.35).set_fill("#6D8092", 1)
    q.chips.arrange(RIGHT, buff=0.32).move_to(point(-2.25, -3.33))
    q.question.move_to(point(-0.2, 3.22))
    return q


def caffeine_stage(placebo=False):
    stage = chambers()
    people = participants()
    treatment = capsule(CHAMBER_X[0], CAPSULE_Y)
    hand = open_hand(CHAMBER_X[1], -1.59)
    control = (capsule(CHAMBER_X[1], CAPSULE_Y) if placebo else
               label("No capsule", CHAMBER_X[1], -2.17, GREEN))
    result = filled_outcome("Felt alertness", (2.13, 1.18))
    return stage, people, treatment, hand, control, result


def envelope(x, y, width=1.6):
    h = 0.80
    body = frame(width, h, x, y, GREEN, GREEN_PANEL)
    folds = VMobject(stroke_color=GREEN, stroke_width=3)
    folds.set_points_as_corners([point(x - width * 0.46, y + h * 0.40),
                                 point(x, y - h * 0.08),
                                 point(x + width * 0.46, y + h * 0.40)])
    seal = Dot(point(x, y - h * 0.08), radius=0.09, color=GREEN)
    return VGroup(body, folds, seal)


def cake(x, y, height=2.65):
    """The birthday cake from Chapter 1's opening question."""
    platter = Ellipse(width=3.45, height=0.51, color=GOLD, fill_opacity=1,
                      stroke_width=0).move_to(point(0, -1.24))
    base = frame(2.85, 1.62, 0, -0.48, GOLD, "#9E6845")
    icing = frame(2.83, 0.40, 0, 0.11, "#E9C88D", "#E9C88D")
    filling = Line(point(-1.34, -0.60), point(1.34, -0.60), color="#E9C88D", stroke_width=5)
    candles = VGroup()
    for dx, h in ((-0.69, 0.53), (0, 0.77), (0.69, 0.53)):
        stick = Rectangle(width=0.14, height=h, fill_color=TEXT, fill_opacity=1,
                          stroke_width=0).move_to(point(dx, 0.40 + h / 2))
        flame = Ellipse(width=0.14, height=0.27, color=GOLD, fill_opacity=1,
                        stroke_width=0).next_to(stick, UP, buff=0.07)
        candles.add(stick, flame)
    return VGroup(platter, base, icing, filling, candles).set_height(height).move_to(point(x, y))


def punching_bag(x, y, height=2.2):
    """Chapter 1's red punching bag, reused in the experimental conditions."""
    straps = VMobject(stroke_color=TEXT_MUTED, stroke_width=4)
    straps.set_points_as_corners([point(-0.63, 1.01), point(0, 1.86), point(0.63, 1.01)])
    bag = frame(1.53, 2.83, 0, -0.38, RED, ERROR_PANEL)
    bands = VGroup(*(frame(1.49, 0.23, 0, h, RED, RED) for h in (0.69, -1.42)))
    seam = Line(point(0.46, 0.46), point(0.46, -1.16), color=RED, stroke_width=2).set_opacity(0.55)
    return VGroup(straps, bag, bands, seam).set_height(height).move_to(point(x, y))


def safeguard_row(y, offset=0):
    chips = VGroup(*(boxed_label(words, GREEN, size=28, pad=0.14)
                     for words in ("Random assignment", "Matched placebos", "Double-blinding")))
    return chips.arrange(RIGHT, buff=0.25).move_to(point(offset, y))


def hook_picture():
    panel = frame(8.5, 4.95, 2.0, -0.3, TEAL, TEAL_PANEL)
    housing, button, active = switch(2.0, -0.35, width=3.5, height=1.65)
    button.move_to(active)
    people = VGroup(person(-5.38, -0.23, height=1.91), person(-3.57, -0.23, height=1.91))
    wisps = VGroup(
        CubicBezier(point(-5.82, -1.55), point(-6.87, -0.90), point(-6.82, 0.95), point(-5.64, 1.42),
                    color=RED, stroke_width=5),
        CubicBezier(point(-3.23, -1.51), point(-2.25, -0.98), point(-2.16, 0.75), point(-3.19, 1.43),
                    color=RED, stroke_width=5),
    )
    return panel, VGroup(housing, button), label("Test cause", 2.0, 1.32, TEAL, 38), people, wisps


class S00LinkAndHook(SpokenScene):
    def construct(self):
        self.add(scope_tag(size=28, color=TEXT_MUTED), label("How to block bias?", 0, 3.18, TEXT, 43))
        pattern_panel = frame(3.91, 5.56, -4.17, -0.23, BLUE, BLUE_PANEL)
        scatter_panel = frame(3.91, 5.56, 0, -0.23, GOLD, GOLD_PANEL)
        cause_lane = frame(3.91, 5.56, 4.17, -0.23, TEAL, TEAL_PANEL)
        cause_lane_label = label("Test cause", 4.17, 1.9, TEAL, 33)
        pattern = volunteers([(-5.47, 0.47), (-4.76, 0.47), (-4.05, 0.47), (-3.34, 0.47),
                              (-5.47, -0.34), (-4.76, -0.34), (-4.05, -0.34), (-3.34, -0.34)],
                             (0.15, 0.23, 0.15, 0.23) * 2)
        plot = Plot(box=(-1.57, 1.43, -1.66, 0.91), xr=(0, 1), yr=(0, 1), color=GOLD)
        # A schematic negative association, using the lesson's made-up phone-alert example.
        rng = np.random.default_rng(23)
        x = np.linspace(0.10, 0.94, 40)
        y = np.clip(0.85 - 0.73 * x + rng.normal(0.0, 0.125, x.size), 0.08, 0.92)
        dots = VGroup(*(Dot(plot.pt(a, b), radius=0.043, color=GOLD) for a, b in zip(x, y)))
        record = label("Record pattern", -4.17, 1.9, BLUE, 33)
        link = label("Measure link", 0, 1.9, GOLD, 33)
        observed = VGroup(pattern_panel, pattern, record, scatter_panel, plot, dots, link)
        panel, toggle, test, people, wisps = hook_picture()
        toggle[1].move_to(point(2.0 - (3.5 - 1.65) / 2, -0.35))
        start = VGroup(*switch(4.17, 0.18, width=2.28, height=1.13)[:2])
        self.add(pattern_panel, scatter_panel, plot, cause_lane, cause_lane_label, start)
        self.at("watching")
        self.play(LaggedStart(*(FadeIn(d) for d in pattern), lag_ratio=0.13), run_time=2.0)
        self.at("patterns")
        self.play(FadeIn(record), LaggedStart(*(FadeIn(d) for d in dots), lag_ratio=0.04), run_time=1.42)
        self.at("neither proves cause")
        self.play(FadeIn(link), run_time=0.60)
        self.at("to test cause")
        self.play(FadeOut(observed, shift=LEFT * 0.65), FadeOut(cause_lane_label), run_time=0.82)
        self.play(Transform(cause_lane, panel), Transform(start, toggle), run_time=1.12)
        self.at("on purpose")
        self.play(start[1].animate.move_to(point(2.0 + (3.5 - 1.65) / 2, -0.35)),
                  FadeIn(test), run_time=1.10)
        self.at("even then")
        self.play(FadeIn(people), run_time=1.0)
        self.at("habits and beliefs")
        self.play(LaggedStart(*(Create(wisp) for wisp in wisps), lag_ratio=0.42), run_time=2.60)
        self.at("how do researchers")
        self.play(FadeIn(label("Human bias?", -4.02, -2.38, RED, 34)), run_time=0.65)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Research Designs: Describing, Correlating and Experimenting"
    TITLE = "Keeping Human Bias Out of the Test"

    def construct(self):
        panel, toggle, test, people, wisps = hook_picture()
        self.add(panel, toggle, people, wisps, scope_tag(size=28, color=TEXT_MUTED))
        lesson = fit_text(self.LESSON, max_w=11.5, size=29, min_size=28, color=TEXT)
        title = fit_text(self.TITLE, max_w=11.5, size=51, min_size=40, font=TITLE_FONT)
        title.move_to(point(-0.27, 3.23))
        lesson.set_color(TEXT_MUTED).move_to(point(-0.27, 2.58))
        self.add(title, lesson)
        self.wait(self.narration_s)


class S02ControlledExperiment(SpokenScene):
    def construct(self):
        panels = chambers()
        people = participants()
        housing, button, active = experiment_switch()
        initial, initial_toggle, _, _, _ = hook_picture()
        board, heading, tracks, bars, baseline = outcomes("Dependent variable", (2.0, 1.47))
        self.add(scope_tag(size=28, color=TEXT_MUTED), initial, initial_toggle)
        self.at("to test cause")
        self.play(FadeOut(initial), Transform(initial_toggle, VGroup(housing, button)), run_time=1.15)
        self.remove(initial_toggle)
        self.add(housing, button)
        self.bring_to_back(panels.left_frame, panels.right_frame)
        panels.left_frame.set_opacity(0)
        panels.right_frame.set_opacity(0)
        self.play(panels.left_frame.animate.set_fill(TEAL_PANEL, 1).set_stroke(TEAL, 2.5, 1),
                  panels.right_frame.animate.set_fill(GREEN_PANEL, 1).set_stroke(GREEN, 2.5, 1), run_time=0.75)
        self.play(FadeIn(panels.left_head), FadeIn(people), run_time=1.0)
        self.at("change one factor")
        self.play(button.animate.move_to(active),
                  panels.left_frame.animate.set_fill("#306971", 1), run_time=1.0)
        independent = label("Independent\nvariable", CHAMBER_X[0], -2.04, TEAL, 28)
        self.at("independent variable")
        self.play(FadeIn(independent), panels.left_frame.animate.set_fill(TEAL_PANEL, 1), run_time=0.55)
        self.at("measure an outcome")
        self.play(FadeIn(board), FadeIn(tracks), run_time=0.56)
        self.play(GrowFromEdge(bars[0], DOWN), GrowFromEdge(bars[1], DOWN), run_time=0.80)
        self.at("dependent variable")
        self.play(FadeIn(heading), run_time=0.62)
        self.at("a control group")
        self.play(FadeIn(panels.right_head), panels.right_frame.animate.set_stroke(GREEN, 5), run_time=1.35)
        self.at("skips that factor")
        self.play(panels.right_frame.animate.set_stroke(GREEN, 2.5),
                  Indicate(housing, color=TEAL, scale_factor=1.10), run_time=1.15)
        self.at("fair baseline")
        self.play(FadeIn(baseline), panels.right_frame.animate.set_fill("#3E5941", 1), run_time=1.20)
        self.finish()


class S03ConfoundingVariable(SpokenScene):
    def construct(self):
        panels = chambers()
        people = participants()
        housing, button, active = experiment_switch()
        button.move_to(active)
        result = filled_outcome("Dependent variable", (2.0, 1.47))
        base = outcomes("Dependent variable", (2.0, 1.47))[-1]
        indep = label("Independent\nvariable", CHAMBER_X[0], -2.04, TEAL, 28)
        panels.right_frame.set_fill("#3E5941", 1)
        self.add(scope_tag(size=28, color=TEXT_MUTED), panels, people, housing, button, indep, result, base)
        problem = label("Confounding variable", 0, 3.16, RED, 38)
        knot = VGroup(*(
            ArcBetweenPoints(point(-2.95, y), point(-1.56, z), angle=a, color=RED, stroke_width=4)
            for y, z, a in ((-0.83, -1.23, 1.3), (-1.23, -0.83, -1.15), (-0.62, -0.66, 1.4))
        ))
        self.at("human tests")
        self.play(FadeOut(indep), FadeOut(base),
                  panels.right_frame.animate.set_fill(GREEN_PANEL, 1), run_time=1.1)
        self.at("unintended factors")
        self.play(Create(knot), panels.left_frame.animate.set_fill(ERROR_PANEL, 1), run_time=2.65)
        self.at("a confounding variable")
        self.play(FadeIn(problem), run_time=0.72)
        unsure = VGroup(*(label("?", x, -0.55, GOLD, 52) for x in OUTCOME_X))
        self.at("hard to tell")
        self.play(FadeOut(result[3]), run_time=0.60)
        self.play(FadeIn(unsure), run_time=1.1)
        morning = clock_face(-3.35, 0.39, 8)
        afternoon = clock_face(1.40, 0.39, 3)
        self.at("testing one tool")
        self.play(FadeIn(morning, scale=0.75), panels.left_frame.animate.set_fill("#673841", 1), run_time=0.82)
        self.play(FadeIn(label("8 a.m.", -3.40, 1.20, RED, 30)), run_time=0.63)
        self.at("another at 3 PM")
        self.play(FadeIn(afternoon, scale=0.75), panels.right_frame.animate.set_fill(ERROR_PANEL, 1), run_time=0.75)
        self.play(FadeIn(label("3 p.m.", 1.36, 1.20, RED, 30)), run_time=0.55)
        self.at("mixes tool")
        self.play(Indicate(knot, color=RED, scale_factor=1.14), run_time=1.1)
        self.finish()


class S04RandomAssignment(SpokenScene):
    def construct(self):
        stage = chambers()
        people = participants()
        start = [(3.88, 1.00), (4.70, 1.00), (5.52, 1.00), (3.88, 0.22),
                 (4.70, 0.22), (5.52, 0.22), (4.29, -0.52), (5.11, -0.52)]
        pool = frame(3.08, 5.0, 4.72, -0.3, BLUE, BLUE_PANEL)
        dots = volunteers(start)
        group = label("Volunteers", 4.72, 1.71, BLUE)
        rotor, pointer = assignment_wheel()
        title = label("Random assignment", 0, 3.18, GREEN, 38)
        self.add(scope_tag(size=28, color=TEXT_MUTED), stage, people)
        self.at("volunteers also arrive")
        self.play(FadeIn(pool), FadeOut(people), run_time=0.70)
        self.play(LaggedStart(*(GrowFromCenter(dot) for dot in dots), lag_ratio=0.18), run_time=2.37)
        self.play(FadeIn(group), run_time=0.64)
        self.at("to stop those differences")
        self.play(GrowFromCenter(rotor), FadeIn(pointer),
                  pool.animate.set_fill(GREEN_PANEL, 1), run_time=2.0)
        self.at("use random assignment")
        self.play(FadeIn(title), run_time=0.74)
        self.at("a coin flip")
        first = assigned_locations(SPLITS[0])
        self.play(Rotate(rotor, angle=TAU + PI / 3, about_point=rotor.get_center()),
                  LaggedStart(*(MoveAlongPath(dot, ArcBetweenPoints(dot.get_center(), dest,
                                                                   angle=(-1 if i % 2 else 1) * 0.34))
                                for i, (dot, dest) in enumerate(zip(dots, first))), lag_ratio=0.22),
                  run_time=3.45)
        self.at("cannot make people identical")
        self.play(Indicate(dots[3], color=BLUE, scale_factor=1.23),
                  Indicate(dots[4], color=BLUE, scale_factor=1.23), run_time=1.05)
        self.at("it balances groups")
        replay = assigned_locations(SPLITS[-1])
        balanced = caption("Balanced on average", size=31, y=-3.33, color=GREEN)
        self.play(Rotate(rotor, angle=PI, about_point=rotor.get_center()),
                  *(dot.animate.move_to(dest) for dot, dest in zip(dots, replay)),
                  FadeIn(balanced, run_time=0.52))
        self.finish()


class S05SamplingVsAssignment(SpokenScene):
    def construct(self):
        old_stage = chambers()
        old_positions = assigned_locations(SPLITS[-1])
        old_dots = volunteers([(p[0], p[1]) for p in old_positions])
        old_rotor, old_pointer = assignment_wheel()
        carried_title = label("Random assignment", 0, 3.18, GREEN, 38)
        old_pool = frame(3.08, 5.0, 4.72, -0.3, BLUE, GREEN_PANEL)
        old_group = label("Volunteers", 4.72, 1.71, BLUE)
        old_caption = caption("Balanced on average", size=31, y=-3.33, color=GREEN)
        old = VGroup(old_stage, old_pool, old_dots, old_rotor, old_pointer, old_group,
                     carried_title, old_caption)
        self.add(scope_tag(size=28, color=TEXT_MUTED), old)
        population = Circle(radius=2.39, stroke_color=BLUE, stroke_width=4,
                            fill_color=BLUE_PANEL, fill_opacity=1).move_to(point(-4.13, -0.05))
        population_label = label("Wider population", -4.13, 2.82, BLUE, 32)
        locations = [(-4.13, 1.48), (-5.05, 0.72), (-4.13, 0.67), (-3.12, 0.68),
                     (-5.57, -0.12), (-4.68, -0.18), (-3.70, -0.14), (-2.78, -0.14),
                     (-5.11, -0.97), (-4.14, -0.94), (-3.15, -0.99), (-4.15, -1.68)]
        dots = volunteers(locations, (0.20,) * len(locations))
        funnel = Polygon(point(-2.01, 0.70), point(-1.24, 0.25), point(-0.63, 0.25),
                         point(-0.63, -0.25), point(-1.24, -0.25), point(-2.01, -0.70),
                         stroke_color=GREEN, stroke_width=3.5, fill_color=GREEN_PANEL, fill_opacity=1)
        sample = frame(1.96, 1.95, 0.34, 0, BLUE, BLUE_PANEL)
        sample_title = label("Sample", 0.34, -1.45, BLUE, 29)
        sampling = label("Random sampling", -2.86, -2.76, GREEN, 32)
        rotor, pointer = wheel(2.30, 0, 0.58)
        assignment = label("Random\nassignment", 2.48, -1.48, GREEN, 30)
        groups = VGroup(frame(2.64, 1.72, 5.03, 1.27, TEAL, TEAL_PANEL),
                        frame(2.64, 1.72, 5.03, -1.28, GREEN, GREEN_PANEL))
        branches = VGroup(arrow(point(2.98, 0.28), point(3.57, 1.26), TEAL),
                          arrow(point(2.98, -0.28), point(3.57, -1.26), GREEN))
        group_titles = VGroup(label("Experimental", 5.03, 1.78, TEAL, 28),
                              label("Control", 5.03, -0.77, GREEN, 28))
        self.at("do not mix up")
        self.play(FadeOut(old), run_time=0.70)
        self.play(GrowFromCenter(population), FadeIn(groups), run_time=1.05)
        self.play(FadeIn(population_label), FadeIn(dots), FadeIn(rotor), FadeIn(pointer), run_time=1.1)
        self.at("random sampling gives")
        self.play(Create(funnel), FadeIn(sample), population.animate.set_fill("#234E62", 1), run_time=1.07)
        self.play(FadeIn(sampling), run_time=0.66)
        chosen = [dots[i].copy() for i in (3, 5, 8, 10)]
        slots = [point(x, y) for x, y in ((0.01, 0.33), (0.67, 0.33), (0.01, -0.33), (0.67, -0.33))]
        self.at("equal chance")
        self.add(*chosen)
        self.play(LaggedStart(*(MoveAlongPath(dot, ArcBetweenPoints(dot.get_center(), dest, angle=0.30))
                                for dot, dest in zip(chosen, slots)), lag_ratio=0.19), run_time=2.95)
        self.play(FadeIn(sample_title), sample.animate.set_fill("#306074", 1), run_time=0.62)
        self.at("sampling governs")
        representation = label("Sampling: whom it represents", -3.85, -3.31, TEXT, 28)
        self.play(FadeIn(representation), population.animate.set_stroke(BLUE, 6).set_fill(BLUE_PANEL, 1),
                  run_time=1.6)
        self.at("random assignment governs")
        self.play(FadeIn(assignment), Create(branches), run_time=0.75)
        target = [point(x, y) for x, y in ((4.64, 0.99), (5.42, -1.56), (5.42, 0.99), (4.64, -1.56))]
        self.play(Rotate(rotor, angle=TAU, about_point=rotor.get_center()),
                  LaggedStart(*(MoveAlongPath(dot, ArcBetweenPoints(dot.get_center(), dest, angle=0.19))
                                for dot, dest in zip(chosen, target)), lag_ratio=0.12), run_time=2.32)
        self.play(FadeIn(group_titles), run_time=0.46)
        self.at("campus volunteers")
        comparison = label("Assignment: fair comparison", 2.05, -3.31, TEXT, 28)
        self.play(FadeIn(comparison), population.animate.set_stroke(BLUE, 3.5), run_time=0.84)
        self.play(groups[0].animate.set_stroke(TEAL, 5), groups[1].animate.set_stroke(GREEN, 5), run_time=1.4)
        self.finish()


class S06PredictPlacebo(SpokenScene):
    def construct(self):
        stage, people, treatment, hand, no_capsule, result = caffeine_stage()
        question = prediction()
        self.add(scope_tag(size=28, color=TEXT_MUTED), stage)
        self.at("randomly assign volunteers")
        self.play(LaggedStart(*(FadeIn(p, shift=DOWN * 0.28) for p in people), lag_ratio=0.28), run_time=1.75)
        self.at("a caffeine capsule")
        self.play(FadeIn(treatment, shift=UP * 0.35), run_time=1.33)
        self.at("one group swallows")
        caffeine = label("Caffeine", CHAMBER_X[0], -2.17, TEAL)
        self.play(treatment.animate.scale(0.68).move_to(point(CHAMBER_X[0], -0.57)), run_time=0.76)
        self.play(treatment.animate.scale(1 / 0.68).move_to(point(CHAMBER_X[0], CAPSULE_Y)),
                  FadeIn(caffeine), run_time=0.96)
        self.at("the control group swallows")
        self.play(FadeIn(hand, shift=UP * 0.29),
                  stage.right_frame.animate.set_fill("#3E5941", 1), run_time=1.42)
        self.play(FadeIn(no_capsule), run_time=0.54)
        self.at("feels sharper")
        self.play(FadeIn(result[0]), FadeIn(result[2]),
                  stage.right_frame.animate.set_fill(GREEN_PANEL, 1), run_time=0.52)
        self.play(*(GrowFromEdge(bar, DOWN) for bar in result[3]), FadeIn(result[1]), run_time=0.68)
        self.at("can we tell")
        self.play(FadeIn(question.question), run_time=0.70)
        self.at("caffeine alone helped")
        self.play(FadeIn(question.chips[0]), run_time=1.20)
        self.play(FadeIn(question.chips[1], rate_func=linear), run_time=0.91)
        self.finish()


def predict_backdrop():
    return VGroup(*caffeine_stage(), label("Caffeine", CHAMBER_X[0], -2.17, TEAL), scope_tag(size=28, color=TEXT_MUTED))


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(predict_backdrop(), prediction())
        self.wait(4.5)


class S08RevealPlacebo(SpokenScene):
    def construct(self):
        stage, people, treatment, hand, no_capsule, result = caffeine_stage()
        caffeine = label("Caffeine", CHAMBER_X[0], -2.17, TEAL)
        q = prediction()
        self.add(scope_tag(size=28, color=TEXT_MUTED), stage, people, treatment, hand, no_capsule, result, caffeine, q.question)
        no = boxed_label("●  No", TEXT, size=28, fill_opacity=1).move_to(q.chips[1])
        no.box.stretch_to_fit_width(2.35).set_fill("#802934", 1).set_stroke(RED)
        answer = label("Caffeine alone?", -0.2, 3.22, RED, 38)
        halo = Circle(radius=0.95, color=RED, stroke_width=5, fill_color=RED,
                      fill_opacity=0.24).move_to(point(CHAMBER_X[0], 0.48))
        unknown = label("?", 4.75, -0.62, RED, 43)
        expectation = label("Placebo effect", 0, 3.22, RED, 38)
        control_capsule = capsule(CHAMBER_X[1], CAPSULE_Y)
        inactive = label("Inactive placebo", CHAMBER_X[1], -2.17, GREEN, 29)
        # The aligner merges the opening "No. Just" into its first word, "Now".
        self.at("now")
        self.add(no)
        self.play(swap(q.question, answer, run_time=0.65))
        self.at("knowing you took")
        self.play(GrowFromCenter(halo), stage.left_frame.animate.set_fill("#57303A", 1), run_time=2.05)
        self.at("expect to feel sharper")
        self.play(FadeOut(answer), FadeOut(no), FadeIn(unknown),
                  result[0].animate.set_fill("#694334", 1), run_time=1.05)
        self.at("improve from expectations")
        self.play(halo.animate.set_fill(RED, 0.32),
                  result[2][0].animate.set_stroke(RED, width=4).set_fill("#713843", 1), run_time=1.63)
        self.at("the placebo effect")
        self.play(FadeIn(expectation), result[3][0].animate.set_fill("#F2CE83", 1), run_time=0.90)
        self.at("a placebo gives")
        self.play(FadeOut(halo), FadeOut(unknown), FadeOut(expectation), FadeOut(no_capsule),
                  stage.left_frame.animate.set_fill(TEAL_PANEL, 1), result[0].animate.set_fill(GOLD_PANEL, 1),
                  result[2][0].animate.set_stroke(GOLD, width=2.5).set_fill(BG, 1),
                  result[3][0].animate.set_fill(GOLD, 1), run_time=0.83)
        self.play(FadeIn(control_capsule, shift=DOWN * 0.35), run_time=0.86)
        self.at("inactive capsule")
        self.play(FadeIn(inactive), run_time=0.65)
        self.at("matched in look")
        self.play(stage.left_frame.animate.set_fill("#306971", 1),
                  stage.right_frame.animate.set_fill("#3E5941", 1),
                  Indicate(treatment, color=TEXT, scale_factor=1.13),
                  Indicate(control_capsule, color=TEXT, scale_factor=1.13), run_time=0.92)
        self.at("and routine")
        self.play(treatment.animate(rate_func=there_and_back).scale(0.68).set_y(-0.57),
                  control_capsule.animate(rate_func=there_and_back).scale(0.68).set_y(-0.57),
                  stage.left_frame.animate.set_fill(TEAL_PANEL, 1),
                  stage.right_frame.animate.set_fill(GREEN_PANEL, 1),
                  FadeOut(caffeine), FadeOut(inactive), run_time=1.05)
        self.finish()


class S09DoubleBlind(SpokenScene):
    def construct(self):
        stage, people, treatment, hand, control, result = caffeine_stage(placebo=True)
        self.add(scope_tag(size=28, color=TEXT_MUTED), stage, people, treatment, hand, control, result)
        nurse = person(2.74, 0.53, color=GREEN, height=1.12)
        board = frame(0.82, 0.72, 2.74, -0.55, GREY, SLATE)
        clip = VGroup(board, Line(point(2.56, -0.36), point(2.92, -0.36), color=TEXT, stroke_width=3),
                      Line(point(2.58, -0.54), point(2.90, -0.54), color=GREY, stroke_width=2))
        # Each rating route starts at the clipboard and terminates at its own track.
        experimental = CubicBezier(point(3.15, -0.68), point(3.36, -0.68), point(3.41, -1.16),
                                   point(result[2][0].get_left()[0], -1.16), color=TEAL, stroke_width=4)
        comparison = VMobject(stroke_color=GREEN, stroke_width=4)
        comparison.start_new_path(point(3.15, -0.42))
        comparison.add_cubic_bezier_curve_to(point(3.67, -0.42), point(3.35, 1.02), point(3.93, 1.02))
        comparison.add_cubic_bezier_curve_to(point(4.38, 1.02), point(5.46, 1.18), result[2][1].get_top())
        clean = VGroup(experimental, comparison)
        red_paths = clean.copy().set_stroke(RED, width=5)
        knows = label("Knows group", 2.17, 3.12, RED, 36)
        blind = label("Double-blind codes", 0.15, 3.12, GREEN, 38)
        codes = VGroup(envelope(CHAMBER_X[0], CAPSULE_Y, 1.85), envelope(CHAMBER_X[1], CAPSULE_Y, 1.85),
                       envelope(2.74, -0.55, 0.82))
        self.at("researchers", lead=0.55)
        self.play(FadeIn(nurse, shift=DOWN * 0.86), FadeIn(clip, shift=DOWN * 0.86), run_time=0.90)
        self.at("know group assignments")
        self.play(FadeIn(knows), run_time=0.55)
        self.at("nudge ratings")
        self.play(LaggedStart(*(Create(path) for path in red_paths), lag_ratio=0.55),
                  result[0].animate.set_fill("#703D3F", 1), run_time=2.37)
        self.at("double -blind procedure")
        self.play(swap(knows, blind, run_time=0.83))
        self.at("hides group codes")
        self.play(FadeOut(treatment), FadeOut(control), FadeOut(hand), FadeOut(clip), run_time=0.43)
        self.play(LaggedStart(*(FadeIn(code, shift=DOWN * 0.30) for code in codes), lag_ratio=0.26),
                  run_time=1.92)
        self.at("and nurses")
        self.play(FadeOut(red_paths), result[0].animate.set_fill(GOLD_PANEL, 1), run_time=0.58)
        self.play(Create(clean), run_time=0.62)
        self.at("scoring ends")
        self.play(LaggedStart(*(code[-1].animate.shift(UP * 0.20).set_opacity(0)
                                for code in codes), lag_ratio=0.19), run_time=0.70)
        self.play(FadeOut(codes), FadeIn(treatment), FadeIn(control), FadeIn(hand), FadeIn(clip), run_time=0.76)
        self.at("fair human experiments")
        recap = safeguard_row(-3.32, offset=-0.89)
        self.play(FadeOut(blind), run_time=0.65)
        self.at("random assignment")
        self.play(FadeIn(recap[0]), run_time=0.76)
        self.at("matched placebos")
        self.play(FadeIn(recap[1]), run_time=0.76)
        self.at("and double -blinding")
        self.play(FadeIn(recap[2]), run_time=0.69)
        self.finish()


def cup(x, y):
    glass = Polygon(point(x - 0.48, y + 0.47), point(x + 0.48, y + 0.47),
                    point(x + 0.32, y - 0.53), point(x - 0.32, y - 0.53),
                    stroke_color=TEXT, stroke_width=3, fill_color=SLATE, fill_opacity=1)
    drink = Polygon(point(x - 0.38, y + 0.20), point(x + 0.38, y + 0.20),
                    point(x + 0.27, y - 0.44), point(x - 0.27, y - 0.44),
                    stroke_width=0, fill_color=GOLD, fill_opacity=0.73)
    return VGroup(glass, drink)


class S10SugarEvidence(SpokenScene):
    def construct(self):
        self.add(scope_tag(size=28, color=TEXT_MUTED))
        trial = frame(12.4, 5.35, 0, -0.13, GREEN, GREEN_PANEL)
        cake_icon = cake(-4.14, 0.28, 2.7)
        cups = VGroup(cup(-1.75, 0.56), cup(0.25, 0.56))
        sugar = label("Sugar", -1.75, 1.57, TEAL)
        placebo = label("Placebo", 0.25, 1.57, GREEN)
        code = VGroup(envelope(-1.75, -0.71, 1.05), envelope(0.25, -0.71, 1.05))
        header = label("23 placebo-controlled studies", 0, 3.13, GREEN, 40)
        results = frame(4.55, 4.0, 3.49, -0.22, GOLD, GOLD_PANEL)
        finding = label("No detectable\noverall effect", 3.49, 0.69, GOLD, 39)
        measures = label("14 kinds of measures", 3.49, -0.64, TEXT, 28)
        small = label("Small effects\nmay remain", 3.49, -1.60, BG, 28)
        self.at("double -blind trials")
        self.play(FadeIn(trial), GrowFromCenter(cake_icon), run_time=1.38)
        self.at("tested sugar")
        self.play(FadeIn(cups), run_time=0.85)
        self.play(FadeIn(sugar), FadeIn(placebo), FadeIn(code), run_time=1.03)
        self.at("across 23")
        self.play(FadeIn(header), run_time=1.1)
        self.play(FadeIn(results), run_time=1.2)
        self.at("no detectable overall effect")
        self.play(FadeIn(finding), run_time=1.38)
        self.at("14 kinds of behavior")
        self.play(FadeIn(measures), results.animate.set_fill("#5D492E", 1), run_time=1.38)
        self.at("small effects")
        caveat = frame(4.17, 1.02, 3.49, -1.60, GOLD, "#A4844D")
        self.play(GrowFromCenter(caveat), run_time=0.82)
        self.play(FadeIn(small), run_time=0.83)
        self.at("could not be ruled out")
        self.play(caveat.animate.set_fill("#C0A26A", 1), run_time=1.25)
        parent = person(-1.59, -0.14, color=BLUE, height=2.05)
        belief = label("Expected rush?", -2.68, -2.10, RED, 30)
        link = ArcBetweenPoints(point(-2.44, 0.49), point(-3.12, 0.91), angle=-0.70,
                                color=RED, stroke_width=4)
        self.at("parents may expect")
        self.play(FadeOut(cups), FadeOut(sugar), FadeOut(placebo), FadeOut(code), run_time=0.56)
        self.play(FadeIn(parent), FadeIn(belief), run_time=0.83)
        self.at("link cake")
        self.play(Create(link), run_time=1.10)
        self.finish()


class S11VentingHandoff(SpokenScene):
    def construct(self):
        left, middle, right = -4.25, 0.0, 4.25
        bands = ((left, TEAL, TEAL_PANEL), (middle, TEAL, TEAL_PANEL), (right, GREEN, GREEN_PANEL))
        rooms = VGroup(*(frame(3.82, 3.38, x, -0.72, c, f) for x, c, f in bands))
        amounts = VGroup(*(label("200", x, 0.65, TEXT, 35) for x, _, _ in bands))
        tasks = VGroup(label("Punch: think of critic", left, -1.84, TEXT, 28),
                       label("Punch: for fitness", middle, -1.84, TEXT, 28),
                       label("Sit quietly", right, -1.84, TEXT, 28))
        icons = VGroup(punching_bag(left, -0.51, 1.58), punching_bag(middle, -0.51, 1.58),
                       person(right, -0.51, BLUE, height=1.48))
        blanks = VGroup(*(frame(3.54, 0.39, x, -2.81, GOLD, BG) for x, _, _ in bands))
        question = label("Anger & aggression?", 0, -3.39, GOLD, 31)
        sample = boxed_label("600 angered\nundergraduates", BLUE, size=31).move_to(point(-4.20, 2.25))
        lottery = label("Random assignment", 2.78, 2.87, GREEN, 29)
        rotor, pointer = wheel(-0.16, 2.25, 0.51)
        incoming = arrow(sample.box.get_right() + RIGHT * 0.05, rotor.get_left() + LEFT * 0.05, BLUE)
        branches = VGroup(*(Arrow(rotor.get_center() + 0.55 * rotate_vector(DOWN, angle),
                                  room.get_top() + UP * 0.06, buff=0, color=color, stroke_width=4,
                                  tip_length=0.22, max_tip_length_to_length_ratio=0.4,
                                  max_stroke_width_to_length_ratio=6)
                            for angle, room, (_, color, _) in zip((-PI / 4, 0, PI / 4), rooms, bands)))
        self.add(scope_tag(size=28, color=TEXT_MUTED))
        recap = safeguard_row(3.16)
        old_trial = frame(12.4, 5.35, 0, -0.13, GREEN, GREEN_PANEL)
        old_cake = cake(-4.14, 0.28, 2.7)
        bag = punching_bag(0, -0.27, 3.65)
        self.add(old_trial, old_cake)
        self.at("chance sorting")
        self.play(FadeIn(recap[0]), run_time=0.65)
        self.at("match placebos")
        self.play(FadeIn(recap[1]), run_time=0.67)
        self.at("hidden codes")
        self.play(FadeIn(recap[2]), run_time=0.69)
        self.at("next check")
        self.play(FadeOut(recap), FadeOut(old_cake), FadeOut(old_trial), run_time=0.64)
        self.play(GrowFromCenter(bag), run_time=1.43)
        self.at("harsh criticism")
        anger = label("Harsh criticism", -4.20, 2.25, RED, 34)
        self.play(FadeIn(anger), run_time=0.73)
        self.at("600 undergraduates")
        self.play(swap(anger, sample, run_time=1.05), bag.animate.scale(1.58 / 3.65).move_to(icons[0]),
                  run_time=1.14)
        self.at("chance sorted them")
        self.play(FadeIn(rotor), FadeIn(pointer), FadeIn(lottery), Create(incoming), run_time=0.74)
        self.play(Rotate(rotor, angle=TAU, about_point=rotor.get_center()),
                  LaggedStart(*(FadeIn(room) for room in rooms), lag_ratio=0.22),
                  LaggedStart(*(Create(route) for route in branches), lag_ratio=0.30), run_time=1.13)
        self.bring_to_front(bag)
        self.at("groups of 200")
        self.play(FadeIn(amounts), run_time=0.93)
        self.at("while thinking of the critic")
        self.play(FadeIn(tasks[0]), rooms[0].animate.set_fill("#306971", 1), run_time=1.03)
        self.at("one punched for fitness")
        self.play(FadeIn(icons[1]), run_time=0.55)
        self.play(FadeIn(tasks[1]), run_time=0.5)
        self.at("one sat quietly")
        self.play(FadeIn(icons[2]), FadeIn(tasks[2]), FadeIn(blanks), FadeIn(question), run_time=0.56)
        self.finish()


class S12End(EndCard):
    LINE = "Random assignment, matched placebos, and double-blinding help isolate cause."
