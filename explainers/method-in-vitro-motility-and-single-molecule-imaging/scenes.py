"""Microscope schematics for In Vitro Motility and Single-Molecule Imaging.

Colour map: blue glass and anchors, teal fluid, grey population and links,
yellow filaments, purple motors, orange ATP, green fluorescence, red loss
of contact and trypsin, gold questions and study names.
"""

import os

from bp_parts import *
from bp_style import EndCard


PURPLE = "#B58CD9"
ORANGE = "#F29E4C"
LIQUID = "#203440"
GLASS = "#355873"
DARK_FIELD = "#17232D"
TRACK_WIDTH = 9.6
ACTIN_Y = 0.32
TUBE_Y = -1.75
PREDICT_UPPER = 1.20
PREDICT_LOWER = -1.93
QUESTION = "Could one myosin II molecule carry a vesicle along actin?"
TITLE = "In Vitro Motility and Single-Molecule Imaging"
LESSON = "In vitro motility and single-molecule fluorescence"


def point(x, y):
    return np.array([x, y, 0.0])


def label(text, x=0, y=2.65, color=TEXT, size=34):
    return T(text, size, color).move_to(point(x, y))


def bar(width, height, color, opacity=1):
    return RoundedRectangle(
        width=width, height=height, corner_radius=min(height / 2, .16),
        stroke_width=0, fill_color=color, fill_opacity=opacity,
    )


def chamber():
    """Shared glass field, with a visible bottom edge and no moving background."""
    pane = RoundedRectangle(
        width=12.88, height=6.78, corner_radius=.30, stroke_color=TEAL,
        stroke_width=2, stroke_opacity=.57, fill_color=LIQUID, fill_opacity=1,
    )
    edge = bar(12.60, .27, GLASS).move_to(point(0, -3.16))
    rim = Line(point(-6.11, -3.07), point(6.11, -3.07),
               color=BLUE, stroke_opacity=.4, stroke_width=2)
    return VGroup(pane, edge, rim)


def actin(y=ACTIN_Y, x=0, width=TRACK_WIDTH):
    # Chevrons encode polarity across the entire actin track.
    core = bar(width, .32, YELLOW, .86).move_to(point(x, y))
    marks = VGroup(*[
        VMobject(stroke_color=LIQUID, stroke_width=2.7).set_points_as_corners(
            [point(cx - .09, y - .085), point(cx + .03, y), point(cx - .09, y + .085)])
        for cx in np.linspace(x - width / 2 + .32, x + width / 2 - .27, max(2, int(width * 2.35)))
    ])
    return VGroup(core, marks)


def microtubule(y=TUBE_Y, x=0, width=TRACK_WIDTH, height=.44):
    left, right = x - width / 2, x + width / 2
    body = bar(width, height, YELLOW, .25).move_to(point(x, y))
    rails = VGroup(*[
        Line(point(left + .07, y + sign * height / 2),
             point(right, y + sign * height / 2), color=YELLOW, stroke_width=4)
        for sign in (-1, 1)
    ])
    tip = Ellipse(width=height * .65, height=height, stroke_width=3,
                  stroke_color=YELLOW, fill_color=LIQUID, fill_opacity=1).move_to(point(right, y))
    return VGroup(body, rails, tip)


def ends(y, tube, below=True):
    dy = -.53 if below else .60
    minus, plus = ("−", "+") if tube else ("− pointed", "+ barbed")
    return VGroup(label(minus, -4.45, y + dy, YELLOW, 29),
                  label(plus, 4.45, y + dy, YELLOW, 29))


def motor(x, y, size=1, *, hip=0, feet=(-.61, .61), lifts=(0, 0), cargo=False):
    """Two pads and a stalk. A planted pad stays at the same place on the track."""
    pivot = point(x + size * hip, y + 1.03 * size)
    body = bar(.94 * size, .49 * size, PURPLE).move_to(pivot)
    legs = VGroup()
    for sign, offset, lift in zip((-1, 1), feet, lifts):
        toe = point(x + size * offset, y + size * (.12 + lift))
        bend = (pivot + toe) / 2 + point(sign * .10 * size, .12 * size)
        leg = VMobject(stroke_color=PURPLE, stroke_width=7 * size)
        leg.set_points_as_corners([pivot, bend, toe])
        colour = PURPLE if lift > .06 else "#DFC8F2"
        pad = Ellipse(width=.41 * size, height=.24 * size, stroke_width=0,
                      fill_color=colour, fill_opacity=1).move_to(toe)
        legs.add(leg, pad)
    picture = VGroup(legs, body)
    if cargo:
        center = pivot + UP * .87 * size
        tether = Line(pivot, center, color=PURPLE, stroke_width=5)
        vesicle = Circle(radius=.51 * size, color=BLUE, stroke_width=3.4,
                         fill_color=GLASS, fill_opacity=.95).move_to(center)
        picture.add_to_back(tether)
        picture.add(vesicle)
    return picture


def walking(progress, start, y, size, direction=1):
    """Advance one contact at a time, with continuous positions at the handoff."""
    index = int(progress)
    fraction = progress - index
    stride = .92
    planted = index * stride
    swinging = interpolate(planted - stride, planted + stride, smooth(fraction))
    arch = .58 * np.sin(np.pi * fraction)
    feet = (swinging, planted) if index % 2 == 0 else (planted, swinging)
    lifts = (arch, 0) if index % 2 == 0 else (0, arch)
    return motor(start, y, size, hip=direction * (planted + stride * (fraction - .5)),
                 feet=tuple(direction * f for f in feet), lifts=lifts)


def hook_cell():
    cell = Ellipse(width=12.18, height=6.40, color=GREY, stroke_width=2.8,
                   fill_color="#2D4451", fill_opacity=1)
    crowd = VGroup()
    rng = np.random.default_rng(11)
    for i in range(33):
        theta = i * 2.39996
        r = np.sqrt((i + .35) / 34)
        x, y = 4.95 * r * np.cos(theta), 2.44 * r * np.sin(theta)
        length = rng.uniform(1.08, 2.34)
        rod = bar(length, rng.uniform(.12, .20), GREY, rng.uniform(.30, .73)).move_to(point(x, y))
        walker = motor(x, y, .40).set_color(GREY).set_opacity(.56)
        crowd.add(VGroup(rod, walker).rotate(rng.uniform(-1, 1), about_point=point(x, y)))
    cell.stretch_to_fit_width(10.74).shift(LEFT * .80)
    crowd.stretch_to_fit_width(crowd.width * .88).shift(LEFT * .80)
    return cell, crowd


class S01Hook(SpokenScene, TitleCard):
    TITLE = TITLE
    LESSON = LESSON

    def construct(self):
        cell, crowd = hook_cell()
        mark = label("?", 5.48, .13, GOLD, 136)
        backing = Circle(radius=.86, color=GOLD, stroke_width=2,
                         fill_color="#5C4C29", fill_opacity=1).move_to(mark)
        prompt = VGroup(backing, mark)
        self.at("how do you watch")
        self.add(cell, crowd, prompt)

        self.at("act at once", lead=.10)
        self.play(FadeOut(prompt), run_time=.64)
        self.at("blurs individual steps")
        average = bar(9.18, .15, GREY).move_to(point(-.80, 0))
        self.play(crowd.animate.set_opacity(.26), GrowFromCenter(average), run_time=1.27)

        self.at("to see one machine")
        glass = chamber()
        self.play(FadeOut(VGroup(cell, crowd, average)), FadeIn(glass), run_time=.66)
        track = actin()
        isolated = motor(-.6, ACTIN_Y + .12, 1.46)
        self.at("put its purified parts")
        self.play(GrowFromCenter(track), run_time=.67)
        self.play(FadeIn(isolated, shift=DOWN * .44), run_time=.74)
        self.finish()


class S02Title(TitleCard):
    TITLE = TITLE
    LESSON = LESSON

    def construct(self):
        title = T(self.TITLE.replace(" and ", "\nand "), 53, font=TITLE_FONT, line_spacing=.95)
        self.add(chamber(), title)
        self.wait(self.narration_s)


class S03Setup(SpokenScene):
    def construct(self):
        track = actin().shift(UP * .54)
        self.add(chamber(), track)
        glass_label = label("In vitro chamber", y=2.63, color=BLUE, size=37)
        self.at("build an")
        self.play(FadeIn(glass_label), run_time=.72)
        self.at("on glass outside")
        self.play(FadeIn(label("Glass", y=-2.70, x=-4.95, color=BLUE, size=29)), run_time=.64)

        self.at("lay down purified")
        self.play(track.animate.shift(DOWN * .54), run_time=1.49)
        self.at("with two different ends")
        e1 = ends(ACTIN_Y, tube=False, below=False)
        self.play(FadeIn(e1[0]), FadeIn(e1[1]), run_time=.58)

        self.at("actin has")
        actin_name = boxed_label("Actin", YELLOW, size=36, pad=.28, fill_opacity=.37)
        actin_name.move_to(point(0, 1.09))
        self.play(FadeIn(actin_name), run_time=.62)
        self.at("pointed minus ends")
        tube = microtubule()
        self.wait(.65)
        self.play(FadeIn(tube, shift=DOWN * .45), run_time=1.03)
        self.at("microtubules also")
        tube_name = label("Microtubule", y=-1.10, color=YELLOW)
        self.play(FadeIn(tube_name), run_time=.62)
        self.at("plus and minus")
        self.play(FadeIn(ends(TUBE_Y, tube=True)), run_time=.60)
        self.finish()


class S04Cycle(SpokenScene):
    def construct(self):
        self.add(chamber(), microtubule())
        x, y, size = -1.50, TUBE_Y + .22, 2.56
        pose = motor(x, y, size, lifts=(0, .35))
        self.at("add a purified")
        self.play(FadeIn(pose, shift=DOWN * .33), run_time=1.12)
        self.at("and a tp")
        fuel = boxed_label("ATP", color=ORANGE, size=34)
        fuel.move_to(point(4.66, 1.87))
        self.play(FadeIn(fuel), run_time=.60)

        self.at("each foot")
        stage = label("One foot’s cycle", y=2.78, color=PURPLE, size=36)
        self.play(FadeIn(stage), run_time=.88)

        self.at("grip the track")
        phase = label("Grip", 3.80, .18, size=36)
        self.play(Transform(pose, motor(x, y, size)), FadeIn(phase), run_time=.68)
        self.at("swing while gripping")
        swing = label("Swing", 3.80, .18, size=36)
        self.play(Transform(pose, motor(x, y, size, hip=.43)),
                  swap(phase, swing, .52), run_time=.78)

        self.at("let go")
        release = label("Let go", 3.80, .18, size=36)
        self.play(Transform(pose, motor(x, y, size, hip=.43, lifts=(.35, 0))),
                  swap(swing, release, .38), run_time=.43)
        self.at("re cock", lead=0)
        reset = label("Re-cock", 3.80, .18, size=36)
        self.play(Transform(pose, motor(x, y, size, hip=.75, feet=(1.43, .61), lifts=(.54, 0))),
                  swap(release, reset, .54), run_time=.80)

        self.at("one steps work")
        formula = label("work = force × step", y=2.78, size=41)
        self.play(swap(stage, formula, .75), FadeOut(reset), run_time=.75)
        self.at("force times step")
        self.play(Transform(pose, motor(x, y, size, hip=1.02, feet=(1.68, .61))),
                  run_time=1.15)

        self.at("at low load")
        context = label("1 ATP · kinesin at low load", y=-2.67, color=ORANGE, size=30)
        self.play(FadeIn(context), run_time=.77)
        self.at("one atp caps")
        self.play(FadeOut(fuel), run_time=.60)
        self.at("about 80 to 100")
        cap = label("≤ ~80–100 pN·nm", y=2.78, color=ORANGE, size=43)
        self.play(swap(formula, cap, .82))
        self.finish()


def predict_lower():
    line = actin(PREDICT_LOWER)
    lone = motor(-.95, PREDICT_LOWER + .16, .91, lifts=(0, .23), cargo=True)
    name = label("Muscle myosin II", 3.13, -.77, PURPLE, 31)
    return line, lone, name


def predict_question():
    return question_card(QUESTION, y=-2.62, size=33, max_w=11.45, left=-5.45)


class S05Predict(SpokenScene):
    def construct(self):
        glass = chamber()
        rail = bar(TRACK_WIDTH, .32, YELLOW, .86).move_to(point(0, PREDICT_UPPER))
        divider = Line(point(-5.86, .60), point(5.86, .60), color=TEAL,
                       stroke_opacity=.45, stroke_width=2)
        progress = ValueTracker(0)
        walker = always_redraw(lambda: walking(progress.get_value(), -3.7, PREDICT_UPPER + .16, .93))
        self.add(glass, rail, divider, walker)
        self.at("if one foot")
        self.play(progress.animate.set_value(1.2), run_time=2.04, rate_func=linear)
        self.at("or myosin 5", lead=.53)
        processive = label("Kinesin-1 / myosin V", 2.10, 2.76, PURPLE, 34)
        self.play(FadeIn(processive), progress.animate.set_value(2.0), run_time=1.1, rate_func=linear)
        self.at("walks alone")
        self.play(progress.animate.set_value(4.0), run_time=1.78, rate_func=linear)

        self.at("muscle myosin 2")
        track, lone, name = predict_lower()
        self.play(GrowFromCenter(track), run_time=.75)
        self.play(FadeIn(lone), run_time=.57)
        self.at("yet spends most")
        self.play(FadeIn(name), run_time=.65)
        self.at("could one myosin")
        self.play(FadeIn(predict_question()), run_time=.76)
        self.at("along actin", lead=0)
        walker.clear_updaters()
        self.play(FadeOut(VGroup(rail, divider, processive, walker)),
                  run_time=1.92, rate_func=linear)
        self.finish()


class S06Pause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(chamber(), *predict_lower(), predict_question())
        self.wait(float(os.environ.get("KX_DURATION", "4.5")))


class S07Controls(SpokenScene):
    def construct(self):
        rail, lone, name = predict_lower()
        question = predict_question()
        self.add(chamber(), rail, lone, name, question)

        self.at("now")
        answer = caption("No", color=RED, y=-2.62, size=36)
        self.play(swap(question, answer, .52), lone.animate.shift(UP * .69),
                  run_time=.48, rate_func=linear)
        self.at("with feet mostly")
        self.play(lone.animate.shift(UP * .70), run_time=1.58)
        self.at("lets go")
        self.play(FadeOut(lone), run_time=.73)

        self.at("must work in", lead=.45)
        crowd = VGroup(*[
            motor(x, PREDICT_LOWER + .16, .91, lifts=lifts)
            for x, lifts in zip((-3.72, -1.86, 0, 1.86, 3.72),
                                ((0, .49), (.31, .12), (.17, 0), (.36, .36), (0, .29)))
        ])
        self.play(FadeOut(answer), FadeOut(name), run_time=.25)
        self.play(LaggedStart(*[FadeIn(m, shift=DOWN * .46) for m in crowd], lag_ratio=.12),
                  run_time=.85)

        self.at("direction belongs")
        self.play(FadeOut(crowd), FadeOut(rail), run_time=.43)
        a_y, t_y = .66, -1.80
        a_track, t_track = actin(a_y), microtubule(t_y)
        self.play(GrowFromCenter(a_track), run_time=.66)
        self.play(GrowFromCenter(t_track), run_time=.68)
        self.at("measured motor by")
        a_ends = ends(a_y, False)
        t_ends = ends(t_y, True)
        self.play(FadeIn(a_ends), FadeIn(t_ends), run_time=.74)

        self.at("unlike most myosins")
        normal_a = label("Most myosins → + barbed", y=.10, color=TEXT, size=28)
        self.play(FadeIn(normal_a), run_time=.57)
        a_step = ValueTracker(0)
        a_motor = always_redraw(lambda: walking(a_step.get_value(), 2.05, a_y + .16, 1.02, -1))
        self.play(FadeIn(a_motor), run_time=.52)
        self.at("purified myosin 6")
        a_name = label("Myosin VI", x=2.87, y=2.35, color=PURPLE)
        self.play(FadeIn(a_name), a_step.animate.set_value(5.6),
                  run_time=3.34, rate_func=linear)

        self.at("fruit fly", lead=2.55)
        normal_t = label("Most kinesins → +", y=-2.40, color=TEXT, size=28)
        self.play(FadeIn(normal_t), run_time=.59)
        t_step = ValueTracker(0)
        t_motor = always_redraw(lambda: walking(t_step.get_value(), 2.05, t_y + .23, 1.12, -1))
        self.play(FadeIn(t_motor), run_time=.70)
        self.at("ncd moves to")
        t_name = boxed_label("ncd", PURPLE, size=34, pad=.25, fill_opacity=.38)
        t_name.move_to(point(3.67, -.76))
        self.play(FadeIn(t_name), t_step.animate.set_value(2.3),
                  run_time=1.95, rate_func=linear)
        self.at("minus ends in")
        toward_minus = Arrow(point(-.72, -2.80), point(-4.62, -2.80), buff=0,
                             color=PURPLE, stroke_width=10, tip_length=.32)
        self.play(GrowArrow(toward_minus), run_time=.48)
        self.play(t_step.animate.set_value(5.4), run_time=1.61, rate_func=linear)
        self.finish()


class S08Limits(SpokenScene):
    def construct(self):
        self.add(chamber())
        comparison = TwoPanel("In vitro", "In cells", colors=(BLUE, TEXT),
                              top=3.03, bottom=-2.78, width=11.96, size=36)
        self.at("still an in")
        self.play(Create(comparison.left_frame), run_time=.80)
        left = microtubule(y=.25, x=-3.09, width=4.24, height=.66)
        self.at("chamber has limits")
        self.play(GrowFromCenter(left), run_time=1.23)
        self.play(FadeIn(comparison.left_head), run_time=.48)

        self.at("single motor rules")
        walker = motor(-3.25, .58, 1.22)
        self.play(FadeIn(walker, shift=DOWN * .34), run_time=.79)
        self.at("at low load")
        free = boxed_label("Low load, free ends", BLUE, 32, pad=.28, fill_opacity=.34)
        free.move_to(point(-3.09, -1.30))
        end_marks = VGroup(label("−", -5.04, -.37, YELLOW, 32),
                           label("+", -1.14, -.37, YELLOW, 32))
        self.play(FadeIn(free), FadeIn(end_marks), run_time=1.01)

        self.at("in cells")
        boundary = RoundedRectangle(width=5.07, height=4.10, corner_radius=.78,
                                    color=GREY, stroke_width=2.5, fill_color=GLASS,
                                    fill_opacity=.30).move_to(point(3.09, -.43))
        self.play(Create(comparison.right_frame), FadeIn(boundary), run_time=.74)
        self.play(FadeIn(comparison.right_head), run_time=.34)

        self.at("minus ends are")
        capped = microtubule(y=.60, x=3.36, width=3.12)
        center = Dot(point(1.69, .60), radius=.29, color=BLUE)
        self.play(GrowFromCenter(capped), run_time=.58)
        self.play(GrowFromCenter(center), run_time=.43)
        self.at("the centrosome")
        self.play(FadeIn(label("Centrosome", 2.49, 1.21, BLUE, 28)), run_time=.55)

        self.at("intact bundles")
        bundle = VGroup(*[
            bar(3.90, .20, YELLOW, .78).move_to(point(3.07, y))
            for y in (-.65, -1.04, -1.43)
        ])
        self.play(LaggedStart(*[GrowFromCenter(rod) for rod in bundle], lag_ratio=.28), run_time=1.65)
        self.at("structures resisting")
        links = VGroup(*[
            Line(point(x, -.65), point(x, -1.43), color=GREY, stroke_width=4)
            for x in (1.59, 2.25, 2.91, 3.57, 4.23, 4.66)
        ])
        resisting = label("Resisting structures", 3.09, -1.97, size=28)
        self.play(LaggedStart(*[Create(link) for link in links], lag_ratio=.21, run_time=.83),
                  FadeIn(resisting, run_time=.45))
        self.finish()


def purified_tube(length, x=-5.13, y=-.24):
    """Magnified isolated tube with a visible end face and wall markings."""
    height = .94
    tube = microtubule(y, x + length / 2, length, height)
    ribs = VGroup(*[
        Line(point(i, y - .39), point(i, y + .39), color=YELLOW,
             stroke_width=2.45, stroke_opacity=.42)
        for i in np.arange(x + .37, x + length - .22, .39)
    ])
    return VGroup(*tube[:2], ribs, tube[2])


class S09UnlockedMt(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(32)
        population = VGroup(*[
            bar(width, .11, GREY, rng.uniform(.26, .50)).move_to(point(x, y))
            for y in np.linspace(-1.85, 1.43, 21)
            for width, x in [(rng.uniform(4.0, 8.80), rng.uniform(-.92, .92))]
        ])
        self.add(chamber(), population)
        self.at("removing the crowd")
        summary = VGroup(*[
            bar(9.70 - i * .17, .76 - i * .055, GREY, .12).move_to(point(0, -.24))
            for i in range(9)
        ])
        self.play(ReplacementTransform(population, summary), run_time=2.48)
        self.at("single filaments behave")
        bulk_label = label("Microtubule population", y=-1.24, size=29)
        self.play(FadeIn(bulk_label), run_time=.65)
        self.at("in 1984")
        author = label("Mitchison & Kirschner, 1984", y=2.53, color=GOLD, size=36)
        self.play(FadeIn(author), run_time=.65)
        self.at("inferred from populations")
        self.play(FadeOut(summary), FadeOut(bulk_label), run_time=.48)
        length = ValueTracker(4.65)
        specimen = always_redraw(lambda: purified_tube(length.get_value()))
        self.play(FadeIn(specimen), run_time=.75)

        self.at("switch between steady")
        growth = label("Steady growth", y=1.22, color=YELLOW, size=36)
        self.play(FadeIn(growth), length.animate.set_value(9.12),
                  run_time=1.94, rate_func=linear)
        self.at("rapid shortening", lead=0)
        shorter = label("Rapid shortening", y=1.22, color=YELLOW, size=36)
        self.play(swap(growth, shorter, .54), length.animate.set_value(4.3),
                  run_time=.63, rate_func=linear)

        self.at("microscopy of single")
        title = label("Dynamic instability", y=2.53, size=38)
        self.play(swap(author, title, .85), FadeOut(shorter), run_time=.85)
        self.at("purified ends")
        self.play(FadeIn(growth), length.animate.set_value(9.65),
                  run_time=3.38, rate_func=linear)
        self.at("instability directly")
        self.play(swap(growth, shorter, .54), length.animate.set_value(5.0),
                  run_time=.65, rate_func=linear)
        self.play(swap(shorter, growth, .65), length.animate.set_value(6.65),
                  run_time=1.18, rate_func=linear)
        self.finish()


def axoneme(x=-2.0, y=-.16, width=6.15, scale=1):
    """Paired rods and removable bridges, with independent lengthwise translation."""
    lanes = [y + scale * dy for dy in (-1.48, -.74, 0, .74, 1.48)]
    doublets = VGroup()
    for lane in lanes:
        doublets.add(VGroup(*[
            bar(width, .14 * scale, TEXT, .98).move_to(point(x, lane + dy * scale))
            for dy in (-.10, .10)
        ]))
    bridges = VGroup(*[
        VGroup(*[
            bar(.18 * scale, b - a - .29 * scale, GREY)
            .move_to(point(x + dx * width, (a + b) / 2))
            for a, b in zip(lanes, lanes[1:])
        ])
        for dx in (-.41, -.27, -.13, .01, .15, .29, .43)
    ])
    return doublets, bridges


class S10UnlockedAxoneme(SpokenScene):
    def construct(self):
        glass = chamber()
        end = purified_tube(6.65)
        self.add(glass, end)
        self.at("earlier it had")
        pairs, bridges = axoneme()
        self.play(ReplacementTransform(end, pairs[2]), glass[0].animate.set_fill(DARK_FIELD),
                  run_time=1.02)
        self.play(LaggedStart(*[GrowFromCenter(pairs[i]) for i in (1, 3, 0, 4)], lag_ratio=.24),
                  run_time=1.54)
        self.at("does dienene shorten")
        self.play(FadeIn(bridges), run_time=.49)
        puzzle = boxed_label("Shorten?", GOLD, 34, pad=.30, fill_opacity=.36)
        puzzle.move_to(point(3.78, .70))
        self.play(FadeIn(puzzle), run_time=.53)
        self.at("or slide them")
        slide = boxed_label("Slide?", GOLD, 34, pad=.30, fill_opacity=.36)
        slide.move_to(point(3.78, -.48))
        self.play(FadeIn(slide), run_time=.62)

        self.at("summers and gibbons")
        credit = label("Summers & Gibbons", y=2.62, color=GOLD, size=36)
        self.play(FadeOut(puzzle), FadeOut(slide), FadeIn(credit), run_time=.74)
        self.at("sea urchin sperm")
        sample = boxed_label("Sea-urchin sperm axoneme", TEXT, 30, pad=.22, fill_opacity=.22)
        sample.move_to(point(0, -2.35))
        self.play(FadeIn(sample), run_time=.67)
        self.at("bundles of microtubule")
        focus = pairs[2]
        self.play(*(pair.animate.set_opacity(.48) for pair in pairs if pair is not focus),
                  run_time=.61)
        self.play(*(pair.animate.set_opacity(1) for pair in pairs if pair is not focus),
                  run_time=.77)

        self.at("with trypsin")
        enzyme = boxed_label("Trypsin", RED, size=32).move_to(point(3.67, .26))
        self.play(FadeIn(enzyme), FadeOut(sample), run_time=.72)
        self.at("protein cutting enzyme")
        self.play(bridges.animate.set_color(RED), run_time=.56)
        self.play(LaggedStart(*[FadeOut(bridge) for bridge in bridges], lag_ratio=.51),
                  run_time=2.72)
        self.remove(bridges, *bridges)
        self.at("resisting sliding")
        self.play(FadeOut(enzyme), run_time=.53)

        self.at("with 0")
        fuel = boxed_label("0.1 mM ATP", ORANGE, size=32, fill_opacity=.36)
        fuel.move_to(point(3.6, .26))
        self.play(FadeIn(fuel), run_time=.93)
        self.at("darkfield microscopy")
        dark = label("Dark-field microscopy", y=2.62, color=GOLD, size=35)
        self.play(swap(credit, dark, .78), FadeOut(fuel), run_time=.78)
        self.at("groups of doublets")
        self.play(*[pair.animate.shift(RIGHT * dx) for pair, dx in zip(pairs, (0, 0, 1.60, 2.85, 2.85))],
                  run_time=2.37, rate_func=linear)
        self.at("slides doublets")
        result = caption("Dynein slides doublets", y=-2.63, size=34)
        self.play(FadeIn(result), pairs[2].animate.shift(RIGHT * .89),
                  pairs[3].animate.shift(RIGHT * 1.58), pairs[4].animate.shift(RIGHT * 1.58),
                  run_time=2.13, rate_func=linear)
        self.finish()


ROTOR = point(-2.63, -.19)
TURN = TAU / 3
ARM_LENGTH = 2.45


def fixed_head(center=ROTOR):
    base = RoundedRectangle(width=3.04, height=2.18, corner_radius=.30,
                            color=BLUE, stroke_width=3, fill_color="#457390",
                            fill_opacity=.90).move_to(center)
    bolts = VGroup(*[
        Dot(center + point(dx, dy), radius=.094, color=BLUE)
        for dx in (-1.24, 1.24) for dy in (-.83, .83)
    ])
    head = bar(1.84, 1.44, PURPLE).move_to(center)
    return VGroup(base, bolts, head)


def pointer(angle=0, center=ROTOR):
    shaft = Dot(center, radius=.23, color=GREEN)
    end = center + ARM_LENGTH * point(np.cos(angle), np.sin(angle))
    glow = bar(ARM_LENGTH + .13, .49, GREEN, .30)
    rod = bar(ARM_LENGTH, .29, "#B3F093")
    for part in (glow, rod):
        part.rotate(angle).move_to((center + end) / 2)
    tip = Dot(end, radius=.145, color="#B3F093")
    return VGroup(glow, rod, tip, shaft)


def turn_arc(index):
    return Arc(radius=2.58, start_angle=(index - 1) * TURN + .055,
               angle=TURN - .11, arc_center=ROTOR, color=GREEN,
               stroke_opacity=.55, stroke_width=3.4)


class S11UnlockedAtp(SpokenScene):
    def construct(self):
        glass = chamber()
        glass[0].set_fill("#243D4B")
        self.add(glass)
        head = fixed_head()
        head[0].set_fill(GLASS)
        self.at("for one spinning")
        self.play(FadeIn(head[0]), run_time=1.25)
        self.at("noji and")
        credit = label("Noji & Yoshida", y=2.72, color=GOLD, size=38)
        self.play(FadeIn(credit), run_time=.64)
        self.at("used fluorescence")
        self.play(LaggedStart(*[GrowFromCenter(bolt) for bolt in head[1]], lag_ratio=.27),
                  run_time=1.11)
        self.at("they fixed")
        self.play(FadeIn(head[2]), run_time=1.02)
        self.at("alpha 3 beta")
        fixed = boxed_label("Fixed to glass\nα₃β₃γ head", PURPLE, size=34, pad=.25, fill_opacity=.33)
        fixed.move_to(point(3.22, 1.40))
        fixed.label.set_color(TEXT)
        self.play(FadeIn(fixed), run_time=.78)
        self.at("synthase to glass")
        enzyme = label("ATP synthase", y=2.72, color=PURPLE, size=38)
        self.play(swap(credit, enzyme, .82), head[0].animate.set_fill("#457390"),
                  run_time=.82)

        self.at("they attached")
        rod = pointer()
        self.play(GrowFromPoint(rod, ROTOR), run_time=2.48, rate_func=linear)
        self.at("rotating gamma shaft")
        turns = boxed_label("Turns with γ\nFluorescent actin", GREEN, size=34, pad=.25, fill_opacity=.30)
        turns.move_to(point(3.22, -.22))
        turns.label.set_color(TEXT)
        self.play(FadeIn(turns), run_time=.78)

        self.at("with no proton")
        fuel_text = boxed_label("No proton gradient", TEXT, size=30, pad=.25, fill_opacity=.23)
        fuel_text.move_to(point(3.22, -2.16))
        self.play(FadeIn(fuel_text), run_time=.74)
        self.at("splitting a t p")
        hydrolysis = boxed_label("ATP hydrolysis", ORANGE, size=32, pad=.28, fill_opacity=.35)
        hydrolysis.move_to(point(3.22, -2.16))
        self.play(swap(fuel_text, hydrolysis, .76))
        fuel = Dot(point(.69, .57), radius=.191, color=ORANGE)
        self.play(FadeIn(fuel), run_time=.28)
        self.play(fuel.animate.move_to(ROTOR + point(.31, .20)), run_time=1.20, rate_func=linear)

        self.at("gamma spins the")
        for index, arrival, lead in ((1, None, 0), (2, "one per", .2), (3, "three steps", .6)):
            if arrival:
                self.at(arrival, lead=lead)
                fuel = Dot(point(.69, .57), radius=.191, color=ORANGE)
                self.play(FadeIn(fuel), run_time=.21)
                self.play(fuel.animate.move_to(ROTOR + point(.31, .20)), run_time=.55, rate_func=linear)
            self.play(Rotate(rod, angle=TURN, about_point=ROTOR),
                      FadeOut(fuel), Create(turn_arc(index)), run_time=.39, rate_func=linear)
            if index == 1:
                self.at("in discrete 120")
                per = label("120° per ATP", 3.17, -2.25, ORANGE, 34)
                self.play(swap(hydrolysis, per, .65))

        self.at("make one full", lead=.6)
        total = label("3 × 120° = 360°\nOne full turn", 3.17, -2.20, ORANGE, 34)
        self.play(swap(per, total, .45))
        self.finish()


class S12Return(SpokenScene):
    def construct(self):
        glass = chamber()
        glass[0].set_fill("#243D4B")
        self.add(glass)
        head, rod = fixed_head(), pointer()
        rotary = VGroup(head, rod)
        rotary.add(*[turn_arc(i) for i in (1, 2, 3)])
        self.add(rotary)
        self.at("escape the cellular")
        self.play(rotary.animate.scale(.58).move_to(point(4.03, .29)), run_time=1.38)

        self.at("purify the parts")
        filament = purified_tube(3.32, x=-5.63, y=.24)
        self.play(FadeIn(filament, shift=DOWN * .22), run_time=.91)
        self.at("anchor one piece")
        doublets, _ = axoneme(x=-.34, y=.26, width=2.37, scale=.63)
        for pair, dx in zip(doublets, (0, 0, .27, .62, .62)):
            pair.shift(RIGHT * dx)
        self.play(FadeIn(doublets, shift=DOWN * .28), run_time=.94)
        self.at("and add fuel")
        badge = boxed_label("ATP", ORANGE, size=28).move_to(point(4.00, 2.36))
        self.play(FadeIn(badge), run_time=.72)

        self.at("under the microscope")
        names = VGroup(label("Microtubule end", -4.0, -1.67, YELLOW, 28),
                       label("Axoneme doublets", 0, -1.67, TEXT, 28),
                       label("ATP synthase", 4.0, -1.67, PURPLE, 28))
        self.play(LaggedStart(*[FadeIn(name) for name in names], lag_ratio=.57), run_time=1.72)
        self.at("single steps")
        close = caption("Single steps you can watch", size=34, y=-2.50)
        self.play(FadeOut(badge), FadeIn(close), run_time=.78)
        self.finish()


class S13End(EndCard):
    LINE = "Purify filaments and motors on glass to watch single molecules work."
