"""Paired-cell animation and worked LC3-II blot for the autophagic flux assay."""

from bp_parts import *

# Color map from the earlier film: blue carriers, gray cargo, orange lysosomes,
# purple LC3-II, red bafilomycin / breakdown block, yellow extra accumulation.
SLATE = "#29303C"
CYTO = "#495B70"
ORANGE = "#F08C4B"
PURPLE = "#B589F5"
MUTED = "#ABB5C4"
PAPER = "#DCE2EB"
INK = "#253043"
CELL_FOCUS = "#526F89"
BREAKDOWN_FILL = "#CF966F"
BLOCKED_FILL = "#A65E60"
GROUPS = ("Control", "Starved", "Drug D")
LEVELS = ((1.0, 2.0), (1.5, 4.5), (3.0, 3.2))
COLUMNS = (-3.05, 0.62, 4.29)
CELL_X = (-3.23, 3.23)
RULE = "Flux estimate = (+ Baf) − (− Baf)"
QUESTION = "Which has higher flux: Starved or Drug D?"
QUESTION_STYLE = dict(y=3.38, size=34, color=TEXT, max_w=11.6)


def point(x, y):
    return np.array([x, y, 0.0])


def label(words, x, y, size=30, color=TEXT):
    return T(words, size, color, weight=MEDIUM).move_to(point(x, y))


def slate(scene):
    scene.camera.background_color = SLATE
    scene.camera.init_background()


def tag():
    return scope_tag(color=MUTED)


def rule():
    return caption(RULE, size=32, y=-3.22)


def prediction_card():
    question = question_card(QUESTION, **QUESTION_STYLE)
    banner = panel(question.width + .55, .63, question.get_x(), question.get_y(),
                   fill="#445A72", edge="#8EA5BF")
    return VGroup(banner, question)


def legend(y=2.78):
    return T("Baf = bafilomycin", 26, MUTED).move_to(point(-6.35, y), aligned_edge=LEFT)


def panel(w, h, x, y, fill=CYTO, edge="#8294A9"):
    return RoundedRectangle(
        width=w, height=h, corner_radius=0.18, stroke_color=edge, stroke_width=2,
        fill_color=fill, fill_opacity=1,
    ).move_to(point(x, y))


def frame(target, color=YELLOW, buff=0.13):
    return SurroundingRectangle(
        target, buff=buff, stroke_color=color, stroke_width=3, corner_radius=0.10,
    ).set_z_index(4)


def bracket(x, bottom, top, color=YELLOW, tip=0.13):
    return VMobject(stroke_color=color, stroke_width=4).set_points_as_corners([
        point(x - tip, bottom), point(x, bottom), point(x, top), point(x - tip, top),
    ])


def clock(x, y, radius=0.5):
    center = point(x, y)
    rim = Circle(radius, color=MUTED, stroke_width=3).move_to(center)
    ticks = VGroup(*[
        Line(center + unit * radius * 0.76, center + unit * radius * 0.90, color=MUTED, stroke_width=2)
        for unit in (UP, RIGHT, DOWN, LEFT)
    ])
    hand = Line(center, center + UP * radius * 0.65, color=TEXT, stroke_width=3)
    return VGroup(rim, ticks), hand


def drop(x, y, size=0.22):
    outline = VMobject(fill_color=RED, fill_opacity=1, stroke_width=0)
    outline.start_new_path(point(0, 1))
    outline.add_cubic_bezier_curve_to(point(.2, .48), point(.73, .02), point(.7, -.39))
    outline.add_cubic_bezier_curve_to(point(.68, -1.18), point(-.68, -1.18), point(-.7, -.39))
    outline.add_cubic_bezier_curve_to(point(-.73, .02), point(-.2, .48), point(0, 1))
    return outline.set_height(size * 2).move_to(point(x, y))


def block(center, size=0.30):
    return VGroup(
        Line(UL * size, DR * size, color=RED, stroke_width=6),
        Line(DL * size, UR * size, color=RED, stroke_width=6),
    ).move_to(center)


def carrier(radius=0.32, marked=False, fill="#2D5268"):
    outer = Circle(radius, color=BLUE, stroke_width=3.5, fill_color=fill, fill_opacity=1)
    inner = Circle(radius * 0.72, color=BLUE, stroke_width=2)
    cargo = RoundedRectangle(
        width=radius * 0.77, height=radius * 0.52, corner_radius=radius * 0.15,
        stroke_width=0, fill_color=GREY, fill_opacity=1,
    ).rotate(0.28)
    membranes = VGroup(outer, inner)
    marks = VGroup()
    for ring, angles in ((1, (0.3, 2.3, 4.4)), (0.72, (1.05, 3.35, 5.35))):
        for angle in angles:
            marks.add(Dot(radius * ring * point(np.cos(angle), np.sin(angle)), radius=radius * 0.105, color=PURPLE))
    return VGroup(membranes, cargo, marks if marked else VGroup())


def lysosome(x, y, radius=0.58):
    return VGroup(
        Circle(radius, color=ORANGE, stroke_width=4, fill_color="#764D44", fill_opacity=1),
        Circle(radius * 0.76, color=ORANGE, stroke_width=1.5, stroke_opacity=0.60),
    ).move_to(point(x, y))


class CellDiagram:
    """The same landmarks and six-carrier starting pool in every cell scene."""

    def __init__(self, x, fast=True, marked=False):
        self.x = x
        self.fast = fast
        self.compartment = lysosome(x + 1.68, 0.18)
        self.shell = RoundedRectangle(
            width=5.95, height=4.83, corner_radius=0.80, stroke_color="#A9BACB",
            stroke_width=2.8, fill_color=CYTO, fill_opacity=1,
        ).move_to(point(x, -0.08))
        width = 9 if fast else 4
        self.inlet = Arrow(point(x - 2.62, .18), point(x - 1.45, .18), buff=0, color=BLUE, stroke_width=width,
                           max_stroke_width_to_length_ratio=20)
        self.outlet = Arrow(point(x + 2.29, .18), point(x + 2.74, .18), buff=0, color=ORANGE, stroke_width=width,
                            max_stroke_width_to_length_ratio=20)
        self.hardware = VGroup(self.shell, self.inlet, self.compartment, self.outlet)
        self.bags = VGroup(*[
            carrier(marked=marked).move_to(point(x + dx, y))
            for dx, y in ((-1.00, .64), (-.24, .64), (.52, .64), (-1.00, -.24), (-.24, -.24), (.52, -.24))
        ])
        self.world = VGroup(self.hardware, self.bags)

    def route_trace(self, arrow, color, rounds):
        """Only the narrated inlet or outlet moves, at the cell's original rate."""
        start, end = arrow.get_start(), arrow.get_end()
        dot = Dot(start, radius=0.105 if self.fast else 0.075, color=color)
        dot.set_z_index(2)

        def travel(mob, alpha):
            phase = (alpha * rounds) % 1
            mob.move_to(interpolate(start, end, phase))
            mob.set_opacity(min(1, phase * 9, (1 - phase) * 9))

        return dot, UpdateFromAlphaFunc(dot, travel, rate_func=linear, remover=True)

    def flow_labels(self):
        speed = "Fast" if self.fast else "Slow"
        return VGroup(
            label(f"{speed} arrival", self.x - 1.51, 1.62, 28, BLUE),
            label(f"{speed} clearance", self.x + 1.43, 1.62, 28, "#FFCFAC"),
        )


def paired_cells(marked=False):
    return [CellDiagram(x, fast=(i == 0), marked=marked) for i, x in enumerate(CELL_X)]


def finish_beat(scene, cue, *animations, lead=0.2):
    """Use the time before the next word cue for an in-progress process."""
    duration = max(0.20, scene.t_of(cue) - lead - scene.elapsed())
    scene.play(*animations, run_time=duration, rate_func=linear)


def delivery(scene, traveler, cell, *, marked=False, run_time=1.75):
    """Merge the outer membrane into the rim, then pass the inner bag into the lumen."""
    rim = cell.compartment.get_center()
    outer, inner = traveler[0]
    inner_contents = VGroup(inner, traveler[1])
    if marked:
        inner_contents.add(*traveler[2][3:])
    start = traveler.get_center()
    control = start + RIGHT * (.74 * (rim[0] - start[0]))
    path = CubicBezier(start, control, rim + DOWN * 1.56, rim + DOWN * .58)
    scene.play(MoveAlongPath(traveler, path), run_time=run_time)
    outer_contents = VGroup(outer, *traveler[2][:3])
    scene.remove(traveler)
    scene.add(inner_contents, outer_contents)
    scene.play(
        FadeOut(outer_contents, scale=1.32), inner_contents.animate.move_to(rim).scale(0.80),
        run_time=0.75,
    )
    return inner_contents


class AssayScene(SpokenScene):
    def setup(self):
        super().setup()
        slate(self)
        self.add(tag())


class S01Hook(AssayScene):
    def construct(self):
        self.at("two cells hold")
        cells = paired_cells()
        self.add(*(cell.hardware for cell in cells))
        traces = []
        for cell in cells:
            for arrow, color in ((cell.inlet, TEXT), (cell.outlet, ORANGE)):
                dot, move = cell.route_trace(arrow, color, 7 if cell.fast else 2)
                self.add(dot)
                traces.append(move)
        growth = [
            LaggedStart(*(FadeIn(bag, shift=RIGHT * .28) for bag in cell.bags), lag_ratio=.36)
            for cell in cells
        ]
        finish_beat(self, "is one making", *growth, *traces, lead=.38)
        self.at("is one making")
        question = label("?", 0, .21, 56)
        badge = RoundedRectangle(width=.48, height=1.56, corner_radius=.21, color=TEXT, stroke_width=0,
                                 fill_color="#BDD8EB", fill_opacity=1).move_to(question)
        self.play(GrowFromCenter(badge), FadeIn(question.set_color(INK)), run_time=1.12)
        self.at("the autophagic flux")
        assay = boxed_label("Autophagic flux assay", color=TEXT, size=42, pad=.24, fill_opacity=.18,
                            stroke=2).move_to(point(0, 3.03))
        self.play(FadeIn(assay), run_time=1.30)
        self.finish()


class S01bTitle(TitleCard):
    LESSON = "Protein Quality Control and Organelle Turnover"
    TITLE = "Autophagic Flux Assay: Follow the Flow, Not the Pile"

    def setup(self):
        super().setup()
        slate(self)

    def construct(self):
        brand = T(SITE_NAME, 24, TEAL, weight=BOLD)
        film_title = fit(T(self.TITLE, 54, font=TITLE_FONT), max_w=11.5)
        self.add(VGroup(brand, film_title).arrange(DOWN, buff=.38))
        self.wait(self.narration_s)


class S02SnapshotLimit(AssayScene):
    def construct(self):
        left, right = paired_cells()
        self.add(left.world, right.world)
        # A separate wrapping example runs beneath the six-bag snapshot.
        center = point(left.x - 1.03, -1.35)
        built = carrier(fill="#B1CFE0").move_to(center)
        built[1].set_fill(GREY).set_z_index(2)
        self.at("a cell recycles")
        self.play(FadeIn(built[1], shift=RIGHT * .84), left.shell.animate.set_fill(CELL_FOCUS), run_time=1.6)
        self.at("a membrane wraps")
        outer, inner = built[0]
        outer.set_fill(opacity=0)
        inner.set_z_index(2)
        self.play(LaggedStart(Create(outer), Create(inner), lag_ratio=.20),
                  left.shell.animate.set_fill(CYTO), run_time=2.25)
        wrap_name = label("Autophagosome", left.x + 1.33, -1.52, 28, BLUE)
        self.at("called an autophagosome")
        self.play(FadeIn(wrap_name), outer.animate.set_fill(opacity=.94),
                  left.shell.animate.set_fill(CELL_FOCUS), run_time=1.10)
        self.at("the bag reaches")
        self.play(FadeOut(wrap_name), run_time=.25)
        self.remove(built[0], built[1], *built[0])
        self.add(built)
        lumen = delivery(self, built, left, run_time=1.50)
        name = label("Lysosome", left.x + 1.64, -.95, 28)
        self.at("a lysosome")
        self.play(FadeIn(name), left.compartment[0].animate.set_fill(BREAKDOWN_FILL),
                  left.shell.animate.set_fill(CYTO), run_time=1.02)
        self.at("its contents break")
        self.play(FadeOut(lumen, scale=.25), left.compartment[0].animate.set_fill("#764D44"), run_time=1.5)
        self.at("one snapshot cannot")
        span = VMobject(stroke_color=TEXT, stroke_width=3).set_points_as_corners([
            point(-4.56, 2.42), point(-4.56, 2.60), point(4.08, 2.60), point(4.08, 2.42),
        ])
        self.play(FadeOut(name), Create(span),
                  *(cell.shell.animate.set_fill(CELL_FOCUS) for cell in (left, right)), run_time=1.25)
        self.play(FadeIn(label("Same pile", 0, 3.10, 38)), run_time=.75)
        self.play(*(cell.shell.animate.set_fill(CYTO) for cell in (left, right)), run_time=.70)
        self.finish()


class S03Trick(AssayScene):
    def construct(self):
        left, right = cells = paired_cells()
        flows = VGroup(*(cell.flow_labels() for cell in cells))
        self.add(*(cell.world for cell in cells))
        self.at("track the bags")
        markers = VGroup(*[
            carrier(marked=True).move_to(bag)[2] for cell in cells for bag in cell.bags
        ])
        membranes = [bag[0][0] for cell in cells for bag in cell.bags]
        self.play(FadeIn(markers), *(ring.animate.set_fill("#547D9A") for ring in membranes), run_time=1.24)
        marker_name = T("LC3-II", 32, "#E5D3FF", weight=MEDIUM).next_to(left.bags[3], DOWN, buff=.17)
        self.play(FadeIn(marker_name), run_time=.75)
        self.play(FadeIn(flows), run_time=1.25)
        self.at("marks carried into")
        moving = carrier(marked=True, fill="#7EABC6").move_to(point(left.x + .20, -1.25))
        self.play(FadeIn(moving, shift=RIGHT * .30), left.shell.animate.set_fill(CELL_FOCUS), run_time=.65)
        lumen = delivery(self, moving, left, marked=True, run_time=.88)
        self.play(FadeOut(lumen, scale=.28), left.compartment[0].animate.set_fill(BREAKDOWN_FILL),
                  left.shell.animate.set_fill(CYTO), run_time=1.10)
        self.at("the drug baphylomycin")
        drops = VGroup(*(drop(cell.x + 1.69, -.91, size=.30) for cell in cells))
        drug = label("Bafilomycin A1", 3.55, 2.83, 30, RED)
        rim, hand = clock(0, 2.83, radius=.40)
        # This common level is the matched, no-inhibitor endpoint. The marks above
        # the line are whole-cell signal, separate from either lysosome's lumen.
        baseline_y = -1.91
        baseline = DashedLine(point(-5.92, baseline_y), point(5.92, baseline_y),
                              color=MUTED, dash_length=.16, stroke_width=2.5)
        baseline_label = VGroup(
            T("LC3-II level", 28, PURPLE, weight=MEDIUM),
            T("Same time without bafilomycin", 28, TEXT, weight=MEDIUM),
        ).arrange(RIGHT, buff=.45).move_to(point(0, -2.80))
        clock_name = label("Same time window", -2.72, 2.83, 30)
        self.play(FadeOut(marker_name), FadeIn(drops, shift=DOWN * .24), FadeIn(drug),
                  left.compartment[0].animate.set_fill("#764D44"),
                  *(ring.animate.set_fill("#2D5268") for ring in membranes), run_time=1.32)
        pools = VGroup(*[
            RoundedRectangle(width=1.38, height=.14, corner_radius=.04, stroke_width=0,
                             fill_color=PURPLE, fill_opacity=.53)
            .move_to(point(cell.x + .15, baseline_y - gap))
            for cell in cells for gap in (.13, .30)
        ])
        self.play(Create(baseline), FadeIn(pools), FadeIn(baseline_label), FadeIn(rim), FadeIn(hand), run_time=1.0)
        self.play(FadeIn(clock_name), run_time=.65)
        self.at("assume breakdown stops")
        blocks = VGroup(*(block(cell.compartment.get_center(), .24) for cell in cells))
        assumption = label("Assume breakdown stops and bag making stays the same", -1.28, -3.43, 28)
        self.play(FadeIn(blocks, scale=.75), FadeOut(drops),
                  *(FadeOut(cell.outlet) for cell in cells),
                  *(cell.compartment[0].animate.set_fill(BLOCKED_FILL) for cell in cells), run_time=1.15)
        self.play(FadeIn(assumption), run_time=1.13)
        self.at("then lc32 builds")
        stacks, brackets, traces = [], [], []
        for cell, count in zip(cells, (5, 1)):
            x = cell.x + .15
            marks = VGroup(*[
                RoundedRectangle(width=1.38, height=.14, corner_radius=.04, stroke_width=0,
                                 fill_color="#C7A5FA", fill_opacity=1).move_to(point(x, baseline_y + .13 + .17 * i))
                for i in range(count)
            ])
            stacks.append(LaggedStart(*(FadeIn(mark, shift=UP * .10) for mark in marks), lag_ratio=.85))
            side = -1 if cell.fast else 1
            brackets.append(bracket(x + side * .88, baseline_y + .06,
                                    marks.get_top()[1], tip=side * .12))
            dot, movement = cell.route_trace(cell.inlet, TEXT, 8 if cell.fast else 2)
            self.add(dot)
            traces.append(movement)
        extra = T("Extra LC3-II", 28, YELLOW, weight=MEDIUM).next_to(brackets[0], LEFT, buff=.16)
        finish_beat(
            self, "in the slow cell",
            Rotate(hand, -TAU, about_point=rim.get_center(), rate_func=linear), *stacks, *traces,
            AnimationGroup(*(Create(b) for b in brackets), FadeIn(extra), lag_ratio=0),
            lead=.25,
        )
        self.at("in the slow cell")
        self.play(brackets[1].animate.set_stroke(width=6),
                  right.shell.animate.set_fill(CELL_FOCUS), run_time=1.10)
        self.finish()


BLOT_BOTTOM = -2.67
BAR_SCALE = .49


def assay_band(value, x, y, width=1.02):
    # Illustrative grayscale on a light membrane. Positions and bar heights
    # below use the lesson's measured values; band shades do not form a scale.
    darkness = min(.90, value / 5.1)
    shade = interpolate_color(ManimColor("#BABFCB"), ManimColor("#1D2636"), darkness)
    return RoundedRectangle(
        width=width, height=.19, corner_radius=.07, stroke_width=0,
        fill_color=shade, fill_opacity=1,
    ).move_to(point(x, y))


def difference_bar(index, x):
    before, after = LEVELS[index]
    delta = after - before
    height = delta * BAR_SCALE
    bar = Rectangle(width=.97, height=height, stroke_width=0, fill_color=PURPLE, fill_opacity=1)
    bar.move_to(point(x, BLOT_BOTTOM + height / 2))
    math = M(f"{after:.1f} − {before:.1f} = {delta:.1f}", 28, TEXT)
    math.move_to(point(x, BLOT_BOTTOM + height + .29))
    return VGroup(bar, math)


class BlotPair:
    """One condition and its two lanes, reusable in centered and comparison views."""

    def __init__(self, index, x):
        self.x = x
        self.xs = (x - .74, x + .74)
        self.title = label(GROUPS[index], x, 2.10, 35)
        self.seam = VGroup(*[
            panel(1.27, 1.45, lane_x, .56, fill=PAPER, edge="#AEBBCD").set_z_index(1)
            for lane_x in self.xs
        ])
        self.base = VGroup(self.title, self.seam)
        self.conditions = VGroup(*[
            label(flag, lane_x, 1.60, 28, color)
            for flag, lane_x, color in zip(("− Baf", "+ Baf"), self.xs, (TEXT, RED))
        ])
        self.bands = VGroup(*[
            assay_band(value, lane_x, .91).set_z_index(2)
            for value, lane_x in zip(LEVELS[index], self.xs)
        ])
        self.values = VGroup(*[
            label(f"{value:.1f}", lane_x, .54, 32, INK).set_z_index(3)
            for value, lane_x in zip(LEVELS[index], self.xs)
        ])
        self.actin = VGroup(*(assay_band(2.5, lane_x, .055).set_z_index(2) for lane_x in self.xs))
        self.result = difference_bar(index, x)

    def measured(self):
        return VGroup(self.base, self.conditions, self.bands, self.values, self.actin)

    def lane_highlight(self, index):
        return frame(self.seam[index], color=TEXT, buff=.065).set_stroke(width=6.5)


def blot_mount(three=True):
    if three:
        return panel(13.23, 2.91, -.15, .995, fill="#454F60", edge="#73859B")
    return panel(5.55, 2.91, -1.18, .995, fill="#454F60", edge="#73859B")


def blot_labels(three=True):
    x = -5.50 if three else -2.68
    return VGroup(
        label("LC3-II", x, .90, 30, PURPLE),
        label("Actin\n(reference)", x, .06, 28),
    )


def baseline(three=True):
    start, end = (-4.84, 6.04) if three else (-1.64, 1.64)
    return VGroup(
        Line(point(start, BLOT_BOTTOM), point(end, BLOT_BOTTOM), color=MUTED, stroke_width=2.5),
        label("0", start - .24, BLOT_BOTTOM, 24, MUTED),
    )


def comparison():
    return [BlotPair(i, x) for i, x in enumerate(COLUMNS)]


def comparison_context():
    return VGroup(
        blot_mount(), legend(), label("Adjusted LC3-II level", .78, 2.78, 28),
        blot_labels(), baseline(), rule(),
    )


def comparison_banner(words, size=34, color=TEXT):
    title = label(words, 0, 3.46, size, color)
    backing = panel(max(5.6, title.width + .50), .57, 0, title.get_y(),
                    fill="#4C627A", edge="#8EA5BF")
    return VGroup(backing, title)


def predict_picture():
    pairs = comparison()
    return VGroup(tag(), comparison_context(), *(pair.measured() for pair in pairs), pairs[0].result)


def dish(x, y):
    rim = Ellipse(width=1.62, height=.63, color=BLUE, stroke_width=3,
                  fill_color=CYTO, fill_opacity=1).move_to(point(x, y))
    edge = Arc(radius=.65, angle=PI, start_angle=PI, color=BLUE, stroke_width=2)
    edge.stretch_to_fit_height(.17).stretch_to_fit_width(1.3).move_to(point(x, y - .08))
    return VGroup(rim, edge)


class S04SetupBlot(AssayScene):
    def construct(self):
        self.at("split each group")
        headings = VGroup(
            label("Without bafilomycin", -.64, 2.66, 30),
            label("With bafilomycin", 3.57, 2.66, 30, RED),
        )
        rows = []
        for name, y in zip(("Control\n(reference)", "Starved", "Drug D"), (1.48, .12, -1.24)):
            title = label(name, -5.23, y, 28)
            origin = dish(-3.16, y)
            before, after = dish(-.64, y), dish(3.57, y)
            rows.append((title, origin, before, after))
        self.play(FadeIn(headings), *(FadeIn(row[1], shift=RIGHT * .23) for row in rows), run_time=1.0)
        forks = VGroup()
        for index, cue in enumerate(("control as our", "starved and drug", "drug d")):
            name, origin, before, after = rows[index]
            y = origin.get_y()
            direct = Arrow(point(-2.24, y), point(-1.58, y), buff=0, color=MUTED, stroke_width=2.2)
            split = VMobject(stroke_color=MUTED, stroke_width=2.2).set_points_as_corners([
                point(-2.24, y), point(-1.97, y - .49), point(2.18, y - .49), point(2.61, y - .03),
            ])
            tip = Triangle(stroke_width=0, fill_color=MUTED, fill_opacity=1).set_height(.12).rotate(-PI / 4)
            tip.move_to(split.get_end())
            fork = VGroup(direct, split, tip)
            forks.add(fork)
            self.at(cue)
            self.play(FadeIn(name), Create(fork), TransformFromCopy(origin, before),
                      TransformFromCopy(origin, after), run_time=.38 if index == 1 else .86)
        self.at("add baphylomycin")
        additions = VGroup(*(drop(3.57, row[3].get_y() + .45, size=.16) for row in rows))
        drug_name = label("Bafilomycin A1", 2.64, -2.36, 30, RED)
        self.play(LaggedStart(*(FadeIn(d, shift=DOWN * .35) for d in additions), lag_ratio=.35),
                  FadeIn(drug_name), run_time=1.55)
        self.at("last few hours")
        rim, hand = clock(5.60, .39, .62)
        wedge = Sector(radius=.61, start_angle=PI / 5, angle=3 * PI / 10,
                       color=YELLOW, fill_opacity=.55, stroke_width=0).shift(rim.get_center())
        clock_note = label("Last few\nhours", 5.60, -.66, 28)
        self.play(FadeIn(rim), FadeIn(hand), FadeIn(clock_note), run_time=.50)
        self.play(GrowFromPoint(wedge, rim.get_center()), run_time=.70)
        self.at("assuming it stops")
        note = label("Assume a complete block", 0, -3.13, 30)
        self.play(FadeIn(note), run_time=1.33)
        self.at("collect both dishes")
        selected = VGroup(rows[0][2], rows[0][3])
        collection = Line(point(-1.72, -1.70), point(-1.72, 1.97), color=TEXT, stroke_width=3)
        collected = label("Collected together", 0, -2.78, 32)
        self.play(FadeOut(note), FadeOut(drug_name), run_time=.32)
        self.play(FadeIn(collected), Create(collection), run_time=.36)
        self.play(collection.animate.shift(RIGHT * 5.72), run_time=1.1)
        clearing = VGroup(headings, *rows[0][:2], *rows[1], *rows[2], additions, rim, hand, wedge,
                          clock_note, collection, collected, forks)
        pair = BlotPair(0, 0)
        headers = blot_labels(three=False)
        self.at("run a protein")
        self.play(FadeOut(clearing), FadeOut(selected), run_time=.55)
        mount = blot_mount(three=False).set_z_index(-1)
        self.play(FadeIn(mount), FadeIn(pair.seam), FadeIn(pair.title), run_time=1.05)
        self.at("each sample gets")
        lane_note = label("One lane per sample", 0, 3.07, 36)
        ghost_pairs = VGroup(*[
            VGroup(label(GROUPS[i], x, 2.10, 30, MUTED), *[
                RoundedRectangle(width=1.0, height=1.45, corner_radius=.18, stroke_width=2,
                                 stroke_color="#748296").move_to(point(x + dx, .56))
                for dx in (-.58, .58)
            ]) for i, x in ((1, 3.42), (2, 5.67))
        ])
        self.play(FadeIn(lane_note), FadeIn(ghost_pairs), run_time=1.10)
        self.at("measured for lc32")
        self.play(FadeIn(headers[0]), run_time=.65)
        self.at("for actin the")
        self.play(FadeIn(headers[1]), GrowFromCenter(pair.actin[0]), GrowFromCenter(pair.actin[1]), run_time=1.02)
        guides = VGroup(*[
            DashedLine(point(x, .20), point(x, .79), dash_length=.09, color="#607087", stroke_width=2)
            for x in pair.xs
        ])
        self.play(Create(guides), run_time=.52)
        self.play(FadeOut(guides), run_time=.46)
        self.finish()


class S05ControlCheck(AssayScene):
    def construct(self):
        pair = BlotPair(0, 0)
        mount = blot_mount(three=False)
        self.add(mount, pair.base, pair.actin, blot_labels(three=False))
        self.at("the left lane")
        first, second = (pair.lane_highlight(i) for i in range(2))
        self.play(FadeIn(pair.conditions[0]), Create(first), run_time=1.12)
        self.at("the right lane")
        self.play(FadeIn(pair.conditions[1]), FadeIn(legend()), swap(first, second, run_time=1.24),
                  run_time=1.24)
        self.at("darker bands mean")
        self.play(LaggedStart(*(GrowFromCenter(band) for band in pair.bands), lag_ratio=.35),
                  FadeOut(second), mount.animate.set_fill("#303B4C"), run_time=1.65)
        self.at("divide each")
        steps = Ledger(
            [("1", "Divide LC3-II by actin", PURPLE),
             ("2", "Scale to Control − Baf", BLUE)],
            top_left=(2.28, .89), width=4.35, key_w=.45, row_h=.66, size=28,
        )
        active_steps = VGroup(*[
            panel(4.60, .59, 4.40, row.get_y(), fill="#4A6079", edge="#8294A9").set_z_index(-1)
            for row in steps.rows
        ])
        self.play(Create(first), steps.reveal(0), FadeIn(active_steps[0]), run_time=1.14)
        self.at("the actin band")
        self.play(swap(first, second, run_time=1.18))
        self.at("then divide every")
        first = pair.lane_highlight(0)
        self.play(steps.reveal(1), swap(active_steps[0], active_steps[1], run_time=1.50),
                  swap(second, first, run_time=1.50), run_time=1.50)
        under = Line(point(-1.14, -.43), point(-.34, -.43), color=BLUE, stroke_width=4)
        self.at("control without baphylomycin")
        self.play(Create(under), mount.animate.set_fill("#454F60"), run_time=1.05)
        self.at("that sets control")
        self.play(FadeOut(first), FadeOut(active_steps[1]), run_time=.86)
        self.at("1 .0 and")
        self.play(FadeIn(pair.values[0], shift=UP * .10), run_time=.90)
        self.at("matched dish with")
        second = pair.lane_highlight(1)
        self.play(Create(second), FadeOut(under), run_time=1.25)
        self.at("2 .0")
        self.play(FadeIn(pair.values[1], shift=UP * .10), run_time=.85)
        matched = label("Matched dishes, same collection time", 0, 3.25, 32)
        self.play(FadeOut(second), FadeIn(matched), run_time=.80)
        self.at("2 minus 1")
        base = baseline(three=False)
        formula = rule()
        self.play(FadeOut(steps.everything()), FadeIn(formula), Create(base), run_time=.75)
        self.play(GrowFromEdge(pair.result[0], DOWN), Write(pair.result[1]), run_time=1.10)
        self.at("reference jump")
        ref = T("Reference jump", 28, TEXT, weight=MEDIUM).next_to(pair.result[1], RIGHT, buff=.33)
        self.play(FadeIn(ref), run_time=.65)
        self.at("subtract the same")
        self.play(Create(frame(formula, buff=.14)), run_time=.85)
        self.finish()


class S06Predict(AssayScene):
    def construct(self):
        control, starved, drug = comparison()
        centered = BlotPair(0, 0)
        mount, baf_legend, adjusted, labels, zero_line, formula = comparison_context()
        moving = VGroup(centered.measured(), centered.result)
        opening_mount, opening_labels = blot_mount(three=False), blot_labels(three=False)
        opening_base = baseline(three=False)
        self.add(opening_mount, moving, opening_labels, baf_legend, opening_base, formula)
        self.at("in the starved cells")
        self.play(FadeOut(opening_labels), run_time=.24)
        self.play(Transform(opening_mount, mount), Transform(opening_base, zero_line),
                  moving.animate.shift(LEFT * abs(COLUMNS[0])), run_time=.63)
        self.remove(moving)
        self.add(control.measured(), control.result)
        self.play(FadeIn(labels), FadeIn(adjusted), FadeIn(starved.base),
                  FadeIn(starved.conditions), FadeIn(starved.actin), run_time=.60)
        active = frame(starved.base, buff=.12)
        self.play(Create(active), run_time=.42)
        self.at("1 .5 without")
        self.play(GrowFromCenter(starved.bands[0]), FadeIn(starved.values[0]), run_time=1.12)
        self.at("and 4")
        self.play(GrowFromCenter(starved.bands[1]), FadeIn(starved.values[1]), run_time=1.24)
        self.at("drug d has")
        self.play(FadeOut(active), run_time=.36)
        self.play(FadeIn(drug.base), FadeIn(drug.conditions), FadeIn(drug.actin), run_time=.80)
        active = frame(drug.base, buff=.12)
        self.play(Create(active), run_time=.55)
        self.at("at 3 .0")
        self.play(GrowFromCenter(drug.bands[0]), FadeIn(drug.values[0]), run_time=.69)
        self.at("and 3 .2")
        self.play(GrowFromCenter(drug.bands[1]), FadeIn(drug.values[1]), run_time=1.21)
        self.at("which has higher")
        self.play(FadeOut(active), run_time=.35)
        self.play(FadeIn(prediction_card()), run_time=1.45)
        self.finish()


class S07Pause(PredictPause):
    QUESTION = QUESTION
    CARD = QUESTION_STYLE
    SECONDS = 4.5

    def setup(self):
        super().setup()
        slate(self)

    def backdrop(self):
        return predict_picture()

    def construct(self):
        self.add(self.backdrop(), prediction_card())
        progress = Line(point(-6.45, -3.69), point(6.45, -3.69), color=YELLOW, stroke_width=7.0)
        self.play(Create(progress, rate_func=linear), run_time=self.SECONDS)


class S08RevealDrug(AssayScene):
    def construct(self):
        control, starved, drug = comparison()
        self.add(comparison_context(), *(p.measured() for p in (control, starved, drug)), control.result)
        self.at("that high level")
        high = frame(drug.values[0], color="#996B00", buff=.11)
        self.play(Create(high), run_time=1.14)
        self.at("3 .2 minus")
        line = comparison_banner("Compare the matched lanes")
        self.play(FadeIn(line), run_time=1.05)
        self.at("equals 0")
        self.play(GrowFromEdge(drug.result[0], DOWN), Write(drug.result[1]), run_time=1.36)
        self.at("one fifth of")
        control_jump, drug_jump = (
            bracket(p.x + .65, BLOT_BOTTOM, p.result[0].get_top()[1]) for p in (control, drug)
        )
        self.play(Create(control_jump), Create(drug_jump), run_time=1.10)
        self.at("that fits slow")
        caution = comparison_banner("Fits slow clearance", size=35, color=YELLOW)
        self.play(swap(line, caution, run_time=1.4))
        self.at("at delivery or")
        delivery_or_breakdown = comparison_banner("Slow clearance: delivery or breakdown", size=35, color=YELLOW)
        self.play(FadeOut(control_jump), swap(caution, delivery_or_breakdown, run_time=1.30), run_time=1.30)
        self.finish()


class S09RevealStarved(AssayScene):
    def construct(self):
        control, starved, drug = comparison()
        self.add(comparison_context(), *(p.measured() for p in (control, starved, drug)),
                 control.result, drug.result)
        self.at("if you pick starved")
        active = frame(starved.seam, buff=.105)
        self.play(Create(active), run_time=1.65)
        self.at("compare the jump")
        line = comparison_banner("Compare the jump")
        self.play(FadeIn(line), run_time=1.39)
        self.at("equals 3")
        self.play(GrowFromEdge(starved.result[0], DOWN), Write(starved.result[1]), run_time=1.50)
        self.at("that fits more")
        interpretation = comparison_banner("Fits faster formation", size=35, color=YELLOW)
        self.play(swap(line, interpretation, run_time=1.22), FadeOut(active), run_time=1.22)
        self.at("without baphylomycin")
        self.play(FadeOut(interpretation), run_time=.60)
        self.at("starved measures lower")
        comparison_marks = [frame(p.values[0], color="#996B00", buff=.11) for p in (starved, drug)]
        self.play(LaggedStart(*(Create(mark) for mark in comparison_marks), lag_ratio=.55), run_time=1.50)
        self.finish()


class S10FailedRun(AssayScene):
    def construct(self):
        self.at("lc32 marks")
        bag = carrier(radius=1.35, marked=True).move_to(point(-3.59, .25))
        self.add(bag)
        bag_note = label("Mark on the bag", -3.59, 2.11, 32, PURPLE)
        self.play(FadeIn(bag_note), run_time=1.18)
        self.at("its cargo so")
        cargo_note = label("Cargo", -3.59, -1.56, 32)
        self.play(FadeIn(cargo_note), bag[1].animate.set_fill(TEXT), run_time=1.15)
        self.at("check the interpretation")
        lane_x = (1.97, 4.47)
        blot = VGroup(
            label("Check with cargo", 3.10, 2.83, 38),
            *(label(name, x, 1.99, 31) for name, x in zip(("Control", "Drug D"), lane_x)),
            *(panel(1.85, 2.76, x, .22, fill=PAPER, edge="#AEBBCD") for x in lane_x),
            label("Actin\n(reference)", -.27, -.55, 28),
            *(assay_band(2.5, x, -.55, width=1.46) for x in lane_x),
        )
        self.play(FadeIn(blot, shift=UP * .20), run_time=1.42)
        self.at("p62 is a receptor")
        receptor_color = "#83E4DF"
        receptor = RoundedRectangle(width=.33, height=.22, corner_radius=.07,
                                    stroke_color=receptor_color, fill_color=receptor_color, fill_opacity=1).rotate(.28)
        receptor.next_to(bag[1], UR, buff=-.11)
        receptor_name = label("p62", -1.63, 1.28, 30, receptor_color)
        leader = Line(receptor.get_right() + RIGHT * .06, receptor_name.get_left() + LEFT * .12,
                      color=receptor_color, stroke_width=2.2)
        p62_name = label("p62", -.27, .88, 32, receptor_color)
        control_band, drug_band = (assay_band(1.1, x, .88, width=1.46) for x in lane_x)
        self.play(FadeIn(receptor), Create(leader), FadeIn(receptor_name), FadeIn(p62_name), run_time=1.38)
        self.at("destroyed along with")
        complex_ = VGroup(bag[1], receptor)
        self.play(complex_.animate.set_opacity(.27), FadeOut(leader), FadeOut(receptor_name), run_time=1.32)
        self.at("it should build up")
        self.play(FadeIn(control_band), FadeIn(drug_band), run_time=.48)
        self.play(Transform(drug_band, assay_band(4.35, lane_x[1], .88, width=1.46)), run_time=1.72)
        self.at("its level also")
        caveat = label("p62 also depends on how much is made", 0, -2.63, 34)
        self.play(Write(caveat), run_time=1.72)
        self.at("read it beside")
        marker_rim = Arc(radius=1.51, start_angle=.17, angle=TAU - .28, arc_center=bag.get_center(),
                         color=PURPLE, stroke_width=3)
        self.play(Create(marker_rim), swap(bag_note, label("LC3-II", -3.59, 2.11, 32, PURPLE)),
                  run_time=1.4)
        self.finish()


class S11Limit(AssayScene):
    def construct(self):
        self.at("one limit")
        plates = TwoPanel("Short window", "Blocked lysosome", top=2.88, bottom=-2.56,
                          colors=(YELLOW, ORANGE), size=34)
        rim, hand = clock(-3.29, .24, radius=1.25)
        chamber = lysosome(4.71, .30, radius=.92)
        stop = block(chamber.get_center(), .42)
        arrow = Arrow(point(.75, .30), point(2.61, .30), color=BLUE, buff=0, stroke_width=10)
        making = label("Bag making", 1.74, .97, 31, BLUE)
        self.add(plates, rim, hand, chamber, stop, arrow, making)
        wedge = Sector(radius=1.14, start_angle=PI / 3, angle=PI / 6,
                       color=YELLOW, fill_opacity=.60, stroke_width=0).shift(rim.get_center())
        self.at("a short window")
        self.play(GrowFromPoint(wedge, rim.get_center()), plates.left_frame.animate.set_fill(CYTO, opacity=.78),
                  Rotate(hand, -PI / 6, about_point=rim.get_center()), run_time=1.52)
        self.at("limit other effects")
        self.play(FadeIn(label("Short window helps\nlimit other effects", -3.29, -1.54, 30)), run_time=1.05)
        self.at("the estimate also")
        warning_path = DashedVMobject(
            ArcBetweenPoints(point(4.20, -.61), point(1.76, -.07), angle=-PI / 2.4,
                             color=GOLD, stroke_width=4), num_dashes=13, dashed_ratio=.56,
        )
        tip = Triangle(fill_color=GOLD, fill_opacity=1, stroke_width=0).scale(.13).rotate(-25 * DEGREES)
        tip.move_to(point(1.76, -.12))
        self.play(Create(warning_path), FadeIn(tip), plates.right_frame.animate.set_fill(CYTO, opacity=.78), run_time=1.95)
        self.at("bag making unchanged")
        self.play(FadeIn(label("Blocking may alter\nbag making", 3.29, -1.56, 30, YELLOW)), run_time=1.45)
        self.finish()


class S12Takeaway(AssayScene):
    def construct(self):
        self.at("one snapshot can")
        cell = CellDiagram(0)
        self.add(cell.hardware)
        self.play(LaggedStart(*(FadeIn(bag) for bag in cell.bags), lag_ratio=.20), run_time=1.7)
        self.at("block breakdown briefly")
        stop = block(cell.compartment.get_center(), .27)
        self.play(GrowFromCenter(stop), FadeOut(cell.outlet),
                  cell.compartment[0].animate.set_fill(BLOCKED_FILL),
                  cell.shell.animate.set_fill(CELL_FOCUS), run_time=.95)
        self.at("compare each jump")
        formula = rule()
        self.play(FadeIn(formula), FadeIn(legend(2.85)), run_time=1.10)
        highlight = frame(formula, buff=.15).set_fill("#625B3B", opacity=1).set_z_index(-1)
        self.play(FadeIn(highlight), run_time=.91)
        self.finish()


class S13End(EndCard):
    LINE = "Block the exit briefly: read the jump, not the pile."

    def setup(self):
        super().setup()
        slate(self)
