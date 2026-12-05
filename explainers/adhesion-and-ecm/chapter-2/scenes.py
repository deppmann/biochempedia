"""Chapter 2 of Adhesion and the Extracellular Matrix.

COLOR MAP (from Chapter 1)
YELLOW calcium, BLUE cadherin, PURPLE integrin, TEAL adaptors,
GREEN actin, PINK keratin, ORANGE matrix, GOLD pull, GREY cells.
CORAL myosin II is new in Chapter 2. All protein shapes are schematic.
"""

from pathlib import Path
from runpy import run_path

from bp_parts import *
from bp_style import EndCard


CHAPTER_ONE = run_path(str(Path(__file__).resolve().parents[1] / "scenes.py"))
PURPLE = CHAPTER_ONE["PURPLE"]
ORANGE = CHAPTER_ONE["ORANGE"]
PINK = CHAPTER_ONE["PINK"]
CORAL = "#F4877B"
rope = CHAPTER_ONE["rope"]
beaded_cable = CHAPTER_ONE["beaded_cable"]

LESSON_TITLE = "Adhesion and the Extracellular Matrix"
HOOK = "Can pull change a link?"
PREDICTION = "Stretch talin: hidden sites?"
EXAMPLES = (2, 6, 10)


def point(x, y):
    return np.array([x, y, 0.0])


def label(words, x, y, color=TEXT, size=32):
    return T(words, size=size, color=color).move_to(point(x, y))


def block(x, y, width, height, color=TEAL, opacity=.36, stroke=3):
    return RoundedRectangle(
        corner_radius=min(.16, width / 4, height / 4), width=width, height=height,
        stroke_color=color, stroke_width=stroke, fill_color=color, fill_opacity=opacity,
    ).move_to(point(x, y))


def cable(color, *points, width=5):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        [point(x, y) for x, y in points]
    )


def pull_arrow(x0, y0, x1, y1):
    return Arrow(point(x0, y0), point(x1, y1), buff=0, color=GOLD, stroke_width=7)


def load_trace(*points, time=1.8, tail=.37, width=15):
    return ShowPassingFlash(cable(GOLD, *points, width=width), time_width=tail,
                            run_time=time, rate_func=linear)


def switch(scene, old, new, time=.7):
    scene.play(FadeOut(old), FadeIn(new), run_time=time)


def tissue():
    """Keep Chapter 1's cell, nucleus, basement membrane, rope and calcium landmarks."""
    landscape = CHAPTER_ONE["world"](False, with_label=False)
    calcium = landscape[4]
    for dot in calcium:
        dot.clear_updaters()
        if dot.get_x() > 5.9:
            dot.set_y(2.75)
    integrin, cadherin, keratin, motors = (VGroup() for _ in range(4))
    for x in (-4.5, -1.5, 1.5, 4.5):
        integrin.add(
            cable(GREEN, (x - .67, .15), (x + .28, -.20), (x + .52, -.61), width=6),
            block(x + .52, -.74, .24, .30),
            block(x + .52, -1.10, .23, .40, PURPLE, .55),
            cable(ORANGE, (x + .52, -1.30), (x + .52, -1.55), (x + .52, -1.94), (x + .73, -2.10)),
        )
        motors.add(block(x - .34, .02, .42, .16, CORAL, .75))
        keratin.add(cable(PINK, (x - .74, -.19), (x - .59, -.70), (x - .31, -1.07)),
                    block(x - .31, -1.17, .19, .31, PURPLE, .45))
    for x in (-3, 0, 3):
        cadherin.add(
            cable(BLUE, (x - .31, 1.62), (x, 1.62), (x + .31, 1.62), width=6),
            Dot(point(x, 1.62), radius=.057, color=YELLOW),
            cable(TEAL, (x - .57, 1.62), (x - .31, 1.62), width=6),
            cable(TEAL, (x + .31, 1.62), (x + .57, 1.62), width=6),
            cable(GREEN, (x - 1.02, 1.22), (x - .57, 1.62), width=6),
            cable(GREEN, (x + .57, 1.62), (x + 1.02, 1.22), width=6),
            cable(PINK, (x - .57, .32), (x - .24, .60), (x + .24, .60), (x + .57, .32)),
        )
    rails = VGroup(*[cable(GREEN, (left, 1.22), (right, 1.22), width=6)
                     for left, right in ((-5.44, -4.02), (-1.98, -1.02),
                                         (1.02, 1.98), (4.02, 5.44))])
    world = VGroup(landscape, integrin, cadherin, keratin, motors, rails)
    world.integrin = integrin
    world.calcium = calcium
    return world


def tissue_ties():
    base = VGroup(*[
        cable(TEAL, (x + .52, -.88), (x + .86, -.80), (x + .69, -.44), (x + .43, -.46))
        for x in (-4.5, -1.5, 1.5, 4.5)
    ])
    sides = VGroup(*[
        cable(TEAL, (x + .36, 1.62), (x + .55, 1.97), (x + .83, 1.42))
        for x in (-3, 0, 3)
    ])
    return base, sides


def tissue_load(time=3.2):
    path = [(-5.44, 1.22)]
    for x in (-3, 0, 3):
        path.extend(((x - 1.02, 1.22), (x - .57, 1.62),
                     (x + .57, 1.62), (x + 1.02, 1.22)))
    path.append((5.44, 1.22))
    across_cells = load_trace(*path, time=time, tail=.34, width=24)
    first_rope = [(x, -2.05 + .16 * np.sin(1.55 * x))
                  for x in np.linspace(-.76, 2.6, 28)]
    down_to_matrix = load_trace((-2.17, .15), (-1.22, -.20), (-.98, -.61),
                                (-.98, -1.94), *first_rope, time=time * .79, tail=.35, width=21)
    return AnimationGroup(across_cells, down_to_matrix, lag_ratio=.24)


def basal_context(straight=False):
    """The same membrane, integrin and fibronectin at every basal close-up."""
    cytoplasm = Rectangle(width=12.8, height=4.9, stroke_width=0,
                          fill_color=GREY, fill_opacity=.26).move_to(point(0, .62))
    matrix = Rectangle(width=12.8, height=1.61, stroke_width=0,
                       fill_color=ORANGE, fill_opacity=.13).move_to(point(0, -2.58))
    floor = block(0, -1.82, 12.8, .23, GREY, .42)
    integrin = VGroup(block(3.39, -1.79, .60, 1.52, PURPLE, .43),
                      block(4.01, -1.79, .60, 1.52, PURPLE, .43))
    strand = rope(-2.76, .02 if straight else .23, -5.9, 5.9, -.12, ORANGE, 7)
    tether = cable(ORANGE, (3.7, -2.48), (3.7, -2.76), width=6)
    base = VGroup(cytoplasm, matrix, floor, strand, tether, integrin)
    base.floor, base.strand, base.integrin = floor, strand, integrin
    return base


def actin_with_polarity(x0, x1, y, direction):
    actin = beaded_cable(point(x0, y), point(x1, y), GREEN, 19)
    for x in np.linspace(x0 + .35, x1 - .35, 6):
        actin.add(cable(GREEN, (x - .11 * direction, y + .15),
                        (x + .08 * direction, y),
                        (x - .11 * direction, y - .15), width=4))
    return actin


def motor_diagram(loaded=False):
    base = basal_context(straight=loaded)
    upper = actin_with_polarity(-4.85 if loaded else -5.55, 3.7, 1.87, -1)
    lower = actin_with_polarity(-6.05, .70 if loaded else 1.40, .17, 1)
    talin = block(3.7, .36, .48, 2.65, TEAL, .42)
    motor = VGroup(block(-1.45, 1.02, 2.45, .33, CORAL, .78),
                   cable(CORAL, (-2.47, 1.02), (-2.70, 1.46), (-2.96, 1.73), width=8),
                   cable(CORAL, (-.43, 1.02), (-.19, .57), (.07, .31), width=8),
                   Dot(point(-2.96, 1.73), radius=.16, color=CORAL),
                   Dot(point(.07, .31), radius=.16, color=CORAL))
    return base, upper, lower, talin, motor


def rod(state="folded"):
    """Return the same 13-block cartoon in the cell and in the pulling assay."""
    if state == "unfolded":
        widths = [1.4 if i in EXAMPLES else .46 for i in range(13)]
        left = -5.18
        centers = []
        for width in widths:
            centers.append(left + width / 2)
            left += width + .13
    else:
        centers = np.linspace(-4.86, 4.91, 13) if state == "stretched" else np.linspace(-4.86, 4.40, 13)
        widths = [.65 if state == "stretched" else .68] * 13

    y = .20
    route = cable(TEAL, (centers[0], y), (centers[-1], y), width=6)
    bundles, sites = VGroup(), VGroup()
    for i, (x, width) in enumerate(zip(centers, widths)):
        is_open = state == "unfolded" and i in EXAMPLES
        b = block(x, y, width, .63 if is_open else 1.67, opacity=.14 if is_open else .44)
        if is_open:
            b.set_stroke(width=0)
        bundles.add(b)
        if i in EXAMPLES:
            sites.add(Dot(point(x, y - .40 if is_open else y), radius=.099, color=TEXT))
    return VGroup(route, bundles), bundles, sites


def rod_context():
    interior = RoundedRectangle(corner_radius=.26, width=12.8, height=4.76,
                                stroke_width=0, fill_color=GREY, fill_opacity=.26).move_to(point(0, .16))
    actin = beaded_cable(point(-6.25, 1.97), point(6.25, 1.97), GREEN, 23)
    upper_tie = cable(TEAL, (-4.86, .99), (-4.86, 1.97), width=5)
    lower_tie = cable(TEAL, (4.40, -.62), (4.40, -1.32), width=5)
    floor = block(0, -1.91, 12.8, .22, GREY, .49)
    tail = VGroup(block(4.16, -1.91, .43, 1.13, PURPLE, .5),
                  block(4.64, -1.91, .43, 1.13, PURPLE, .5))
    return VGroup(interior, actin, upper_tie, lower_tie, floor, tail)


def clamp(end):
    return VGroup(block(end - .34, .20, .26, 3.06, GREY, .50),
                  block(end - .15, .20, .35, .53, GREY, .72))


def vinculin_heads():
    return VGroup(block(-2.40, -1.95, 1.18, .72, opacity=.65),
                  block(2.05, -1.95, 1.18, .72, opacity=.65))


def experiment_labels():
    return VGroup(label("purified talin rod piece", -.20, 1.88, TEAL, 34),
                  label("vinculin head (test piece)", -.15, -2.91, TEAL, 30))


def predict_card():
    return question_card(PREDICTION, y=3.13, size=43, color=TEXT)


def predict_emphasis():
    question = predict_card().question
    return RoundedRectangle(corner_radius=.14, width=question.width + .83, height=.83,
                            stroke_width=0, fill_color=TEAL, fill_opacity=.31).move_to(question).set_z_index(-1)


def predict_underline():
    question = predict_card().question
    return cable(GOLD, (question.get_left()[0], 2.57), (question.get_right()[0], 2.57), width=5)


def stretched_experiment():
    model, _, _ = rod("stretched")
    return VGroup(model, clamp(-5.13), pull_arrow(5.25, .2, 6.43, .2),
                  vinculin_heads(), experiment_labels(), predict_card(), predict_underline(), predict_emphasis())


def reinforced_base():
    base, upper, _, talin, _ = motor_diagram(loaded=True)
    adaptor = block(2.25, .68, .80, .70, opacity=.70)
    lower = cable(TEAL, (3.45, -.34), (2.25, .04), (2.25, .34), width=6)
    tie = cable(TEAL, (2.25, 1.04), (2.25, 1.87), width=7)
    return VGroup(base, upper, talin), VGroup(lower, adaptor), tie


class S00Link(SpokenScene):
    def construct(self):
        world = tissue()
        self.add(world)
        self.at("pull running through", lead=.7)
        self.play(tissue_load(3.65))
        self.at("Can that pull")
        question = question_card(HOOK, y=3.46, size=38, color=TEXT)
        self.play(FadeIn(question), run_time=.60)
        self.at("change a link")
        self.play(load_trace((-2.25, .13), (-.98, -.61), (-.98, -2.03), time=1.85))
        self.at("start where the pull")
        focus = Circle(radius=.52, color=GOLD, stroke_width=4).move_to(point(-.98, -.79))
        self.play(Create(focus), run_time=.72)
        self.at("inside the cell")
        base, upper, lower, talin, _ = motor_diagram()
        zoom_target = world.integrin[5].copy()
        self.add(zoom_target)
        self.play(FadeOut(world), FadeOut(question), FadeOut(focus),
                  ReplacementTransform(zoom_target, talin), FadeIn(VGroup(base, upper, lower)),
                  run_time=1.38)
        self.finish()


class S01Title(TitleCard):
    LESSON = LESSON_TITLE
    TITLE = "Links That Feel the Pull"

    def construct(self):
        base, upper, lower, talin, _ = motor_diagram()
        closeup = VGroup(base, upper, lower, talin)
        dim = Rectangle(width=12.8, height=2.65, stroke_width=0, fill_color=BG,
                        fill_opacity=1).move_to(point(0, .14)).set_z_index(1)
        lesson = label(self.LESSON, 0, .94, GREY, 28)
        title = T(self.TITLE, size=58, font=TITLE_FONT).move_to(point(0, -.03))
        rule = cable(GOLD, (-1.30, -.82), (1.30, -.82), width=4)
        overlay = VGroup(lesson, title, rule).set_z_index(2)
        trace = load_trace((.4, 1.87), (3.7, 1.87), (3.7, -2.75), time=1.78)
        self.add(closeup, dim)
        self.play(AnimationGroup(trace, Succession(FadeIn(overlay, run_time=.43),
                  Wait(.93), FadeOut(overlay, run_time=.44)), lag_ratio=0))
        self.remove(dim)
        self.wait(.20)


class S02Myosin(SpokenScene):
    def construct(self):
        base, upper, lower, talin, motor = motor_diagram()
        self.add(base, upper, lower, talin)
        self.at("a motor protein")
        self.play(GrowFromCenter(motor[0]), LaggedStart(*[Create(m) for m in motor[1:]],
                                                       lag_ratio=.11), run_time=1.70)
        self.at("grips the actin")
        name = label("myosin II", -.68, 2.67, CORAL, 38)
        self.play(FadeIn(name), run_time=.58)
        self.at("slides them past")
        actin_label = label("antiparallel actin", -3.54, -1.02, GREEN, 31)
        _, top_target, bottom_target, _, _ = motor_diagram(loaded=True)
        top_arm = cable(CORAL, (-2.47, 1.02), (-2.94, 1.46), (-3.38, 1.73), width=8)
        bottom_arm = cable(CORAL, (-.43, 1.02), (.04, .57), (.49, .31), width=8)
        self.play(Transform(upper, top_target), Transform(lower, bottom_target),
                  Transform(motor[1], top_arm), motor[3].animate.shift(LEFT * .42),
                  Transform(motor[2], bottom_arm), motor[4].animate.shift(RIGHT * .42),
                  FadeIn(actin_label), run_time=2.77)
        self.at("its own chains")
        arrows = VGroup(pull_arrow(-3.34, 1.16, -5.61, 1.16), pull_arrow(.76, .91, 3.02, .91))
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=.2), run_time=1.45)
        self.at("That pull reaches")
        trace = load_trace((-3.38, 1.87), (3.7, 1.87), (3.7, -2.76), (5.66, -2.76), time=2.42)
        target_strand = basal_context(straight=True).strand
        pull = label("cell-generated pull", -.62, -3.28, GOLD, 34)
        self.play(trace, Transform(base.strand, target_strand), FadeIn(pull, shift=UP * .13),
                  run_time=2.42)
        self.finish()


class S03Rod(SpokenScene):
    def construct(self):
        base, upper, _, talin, _ = motor_diagram(loaded=True)
        old = VGroup(base, upper, talin)
        self.add(old)
        context = rod_context()
        model, bundles, _ = rod()
        self.at("Look closer")
        self.play(old.animate.set_opacity(.36), talin.animate.set_stroke(TEAL, 7), run_time=.82)
        self.remove(old)
        self.play(FadeIn(context), GrowFromCenter(model), run_time=1.28)
        self.at("TALIN")
        name = label("talin rod", -.26, 3.19, TEAL, 38)
        tag = scope_tag("schematic", size=28).shift(LEFT * .32)
        self.play(FadeIn(name), FadeIn(tag), run_time=.80)
        self.at("Its long rod", lead=.2)
        n = ValueTracker(0)
        count = counter("{:.0f}", n, at=point(-.23, -1.05), size=38)
        self.add(count, n)
        highlights = [AnimationGroup(b.animate.set_fill(TEAL, opacity=.78), n.animate.set_value(i))
                      for i, b in enumerate(bundles, start=1)]
        self.play(Succession(*highlights), run_time=1.50)
        self.at("alpha helices")
        fuller = label("talin rod: 13 helix bundles", -.26, 3.19, TEAL, 36)
        self.play(swap(name, fuller, run_time=.72), FadeOut(count), run_time=.72)
        self.at("Each bundle is")
        self.play(LaggedStart(*[b.animate.set_fill(TEAL, opacity=.44) for b in bundles],
                              lag_ratio=.46), run_time=1.45)
        self.finish()


class S04Hidden(SpokenScene):
    def construct(self):
        context = rod_context()
        model, bundles, sites = rod()
        title = label("talin rod: 13 helix bundles", -.26, 3.19, TEAL, 36)
        tag = scope_tag("schematic", size=28).shift(LEFT * .32)
        self.add(context, model, title, tag)
        self.at("Some of these")
        self.play(LaggedStart(*[bundles[i].animate.set_fill(TEAL, opacity=.17) for i in EXAMPLES],
                              lag_ratio=.55), LaggedStart(*[FadeIn(site) for site in sites],
                              lag_ratio=.55), run_time=1.58)
        self.at("binding sites for")
        hidden = label("hidden vinculin site", -.26, 3.19, TEXT, 36)
        examples = scope_tag("examples, not a count", size=28).shift(LEFT * .32)
        self.play(swap(title, hidden), swap(tag, examples), run_time=.83)
        self.at("second adapter you")
        heads = VGroup(block(-3.65, 1.48, 1.35, .68, opacity=.82),
                       block(4.60, 1.48, 1.35, .68, opacity=.82))
        v_label = label("vinculin", 0, 1.48, TEAL, 30)
        self.play(FadeIn(heads), FadeIn(v_label), run_time=.73)
        self.at("you met in")
        self.play(heads[0].animate.shift(RIGHT * .80), heads[1].animate.shift(LEFT * 2.32),
                  run_time=1.7)
        self.at("a bundle stays folded")
        self.play(FadeOut(sites), *[bundles[i].animate.set_fill(TEAL, opacity=.44)
                                   for i in EXAMPLES], run_time=.82)
        self.play(heads.animate.shift(DOWN * .08), run_time=.59)
        self.at("tucked away inside")
        self.play(heads[0].animate.shift(UP * .08 + LEFT * .60),
                  heads[1].animate.shift(UP * .08 + RIGHT * 1.10), run_time=1.23)
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        context = rod_context()
        model, _, _ = rod()
        labels = experiment_labels()
        self.add(context, model)
        self.at("take a purified")
        grip = clamp(-5.13)
        self.play(FadeOut(context), FadeIn(grip), run_time=1.50)
        self.play(FadeIn(labels[0]), run_time=.61)
        self.at("stretch it")
        target, _, _ = rod("stretched")
        arrow = pull_arrow(4.75, .2, 5.92, .2)
        self.play(GrowArrow(arrow), run_time=.38)
        self.play(Transform(model, target),
                  Transform(arrow, pull_arrow(5.25, .2, 6.43, .2)), run_time=1.55)
        self.at("test piece from")
        self.play(LaggedStart(*[FadeIn(h, shift=UP * .26) for h in vinculin_heads()],
                              lag_ratio=.37), run_time=1.24)
        self.play(FadeIn(labels[1]), run_time=.72)
        self.at("What happens to")
        self.play(FadeIn(predict_card(), shift=UP * .12), run_time=.65)
        self.at("Make a guess")
        self.play(GrowFromEdge(predict_emphasis(), LEFT), Create(predict_underline()),
                  run_time=1.89, rate_func=linear)
        self.finish()


class S06Pause(NarratedScene):
    def construct(self):
        self.add(stretched_experiment())
        self.wait(self.narration_s)


class S07Reveal(SpokenScene):
    def construct(self):
        model, grip, arrow, heads, labels, question, underline, emphasis = stretched_experiment()
        self.add(model, grip, arrow, heads, labels, question, underline, emphasis)
        opened, bundles, sites = rod("unfolded")
        outlines = VGroup(*[DashedVMobject(bundles[i].copy().set_stroke(TEAL, 3), num_dashes=11)
                            for i in EXAMPLES])
        self.at("The bundles unfold")
        self.play(Transform(model, opened, run_time=1.55),
                  FadeOut(VGroup(question, underline, emphasis), run_time=.44, rate_func=linear))
        self.at("hidden sites open")
        state = label("unfolded", -.24, 3.12, TEAL, 34)
        self.play(FadeIn(outlines), FadeIn(state),
                  LaggedStart(*[FadeIn(site, shift=DOWN * .29) for site in sites], lag_ratio=.48),
                  run_time=1.42)
        self.at("vinculin test pieces")
        sites_for_heads = (sites[0], sites[-1])
        self.play(LaggedStart(*[head.animate.move_to(site.get_center() + DOWN * .46)
                                for head, site in zip(heads, sites_for_heads)], lag_ratio=.21),
                  run_time=1.65)
        self.at("bind to them")
        self.play(*[Flash(s, color=TEXT, flash_radius=.31, line_length=.12) for s in sites_for_heads],
                  run_time=.72)
        self.at("Back in a cell")
        old = VGroup(model, grip, arrow, heads, sites, outlines)
        body, extra, tie = reinforced_base()
        self.play(FadeOut(labels), FadeOut(state), run_time=.24)
        switch(self, old, body, .65)
        self.at("activated vinculin")
        v_label = label("activated vinculin", -.37, .70, TEAL, 33)
        self.play(FadeIn(extra), run_time=.61)
        self.play(FadeIn(v_label), run_time=.55)
        self.at("add another tie")
        self.play(Create(tie), run_time=1.88)
        self.at("So pulling can")
        result = label("pull can recruit reinforcements", -.20, 2.77, TEXT, 36)
        traces = AnimationGroup(
            load_trace((-.9, 1.87), (3.7, 1.87), (3.7, -2.76), time=2.15),
            load_trace((-.9, 1.87), (2.25, 1.87), (2.25, .04), (3.7, -.34), time=2.0),
        )
        self.play(traces, FadeIn(result), run_time=2.16)
        self.finish()


def tweezers_sample(pull, opening_a, opening_b):
    """One rod, with two representative changes in length."""
    x = -3.33
    bottom = -2.21
    widths = (.34, .34 + .38 * opening_a, .34, .34 + .45 * opening_b, .34)
    magnet = block(x, 2.05, 2.4, .36, GREY, .75)
    anchor = block(x, bottom - .06, 2.92, .26, GREY, .61)
    bundle_base = bottom + .22
    samples = VGroup()
    for i, span in enumerate(widths):
        fraction = opening_a if i == 1 else opening_b if i == 3 else 0
        samples.add(block(x, bundle_base + span / 2, .72 - .39 * fraction,
                          span, opacity=.63 - .34 * fraction))
        bundle_base += span + .09
    bead_y = bundle_base + .27 + .35 * pull
    bead = Circle(radius=.33, stroke_color=GREY, stroke_width=3,
                  fill_color=GREY, fill_opacity=.80).move_to(point(x, bead_y))
    link = cable(TEAL, (x, bottom + .076), (x, bead_y - .29), width=4)
    return VGroup(anchor, magnet, link, samples, bead)


def force_meter(force):
    x0, x1, y = .95, 5.76, .23
    to_x = lambda f: x0 + (x1 - x0) * f / 30
    track = block((x0 + x1) / 2, y, x1 - x0, .64, GREY, .21)
    band = Rectangle(width=to_x(25) - to_x(5), height=.54, stroke_width=0,
                     fill_color=GOLD, fill_opacity=.31).move_to(point(to_x(15), y))

    def level():
        width = max(.012, (x1 - x0 - .10) * force.get_value() / 30)
        return Rectangle(width=width, height=.23, stroke_width=0, fill_color=GOLD,
                         fill_opacity=1).move_to(point(x0 + .05 + width / 2, y - .08))

    ticks = VGroup()
    for f in (0, 5, 25, 30):
        x = to_x(f)
        ticks.add(cable(GREY, (x, -.27), (x, -.43), width=3), label(str(f), x, -.82, TEXT, 28))
    title = label("unfolding events (about)", 3.35, .98, GOLD, 29)
    return VGroup(track, band, always_redraw(level), ticks), title


class S08Numbers(SpokenScene):
    def construct(self):
        panels = TwoPanel("Magnetic tweezers", "Force (pN)", colors=(GREY, GOLD),
                          top=3.02, bottom=-2.72, size=32)
        force, a, b = ValueTracker(0), ValueTracker(0), ValueTracker(0)
        sample = always_redraw(lambda: tweezers_sample(force.get_value() / 30,
                                                       a.get_value(), b.get_value()))
        self.add(panels.left_frame, panels.left_head, sample, force, a, b)
        self.at("pulled a bead")
        self.play(force.animate.set_value(4), run_time=1.70)
        molecule = label("single mouse talin rod", -3.32, -3.27, TEAL, 29)
        self.at("single mouse")
        self.play(FadeIn(molecule), run_time=.60)
        meter, band_label = force_meter(force)
        self.play(FadeIn(panels.right_frame), FadeIn(panels.right_head), FadeIn(meter),
                  FadeIn(scope_tag("schematic, not data", size=28).shift(LEFT * .32)),
                  run_time=1.15)
        self.at("Bundles unfolded")
        self.play(FadeIn(band_label), force.animate.set_value(12), a.animate.set_value(.92),
                  run_time=1.08)
        self.at("25 piconewtons", lead=1.1)
        self.play(force.animate.set_value(24), b.animate.set_value(.90), run_time=1.20)
        self.at("trillionths of a")
        units = label("1 pN = a trillionth of a newton", 3.30, -1.56, TEXT, 28)
        self.play(FadeIn(units), run_time=.7)
        self.at("They refolded")
        self.play(force.animate.set_value(4),
                  LaggedStart(b.animate.set_value(0), a.animate.set_value(0), lag_ratio=.4),
                  run_time=2.38)
        self.at("model using those rates")
        buffer = label("model suggests force buffering", 3.27, -1.56, TEXT, 28)
        self.play(swap(units, buffer, run_time=.85),
                  force.animate.set_value(16), a.animate.set_value(.72), run_time=1.70)
        self.at("can buffer force")
        self.play(force.animate.set_value(8), a.animate.set_value(.28), run_time=1.35)
        self.finish()


def adherens(opened=False):
    """Chapter 1's adherens landmarks, with an enlarged alpha-catenin block."""
    y = .45
    from_chapter = CHAPTER_ONE["chain_parts"](y=y)
    fields = from_chapter["cell_fields"]
    for field in fields:
        field.set_fill(GREY, opacity=.25)
    geometry = VGroup(fields, from_chapter["membranes"], from_chapter["arms"],
                      from_chapter["calcium"], from_chapter["tails"])
    base_adaptors = VGroup(block(-2.29, y, 1.40, .70), block(2.29, y, 1.40, .70),
                           block(-4.18, y, 1.59, .93, opacity=.55))
    alpha = block(4.18, y, 2.05 if opened else 1.59, .60 if opened else 1.26,
                  opacity=.24 if opened else .59)
    site = Dot(point(4.23, .045 if opened else .43), radius=.105, color=TEXT)
    links = VGroup(cable(TEAL, (3.00, y), (3.15 if opened else 3.385, y)),
                   cable(TEAL, (-3.00, y), (-3.385, y)))
    actin = VGroup(beaded_cable(point(-6.42, y), point(-4.975, y), GREEN, 11),
                   beaded_cable(point(5.20 if opened else 4.975, y), point(6.42, y), GREEN, 11))
    return VGroup(geometry, base_adaptors), links, actin, alpha, site


def adherens_labels():
    return VGroup(label("cadherin", 0, 1.32, BLUE, 30),
                  label("β-catenin", 2.2, 1.34, TEAL, 30),
                  label("α-catenin", 4.22, 1.44, TEAL, 30),
                  label("actin", 5.83, 1.38, GREEN, 29))


class S09Catenin(SpokenScene):
    def construct(self):
        anatomy, links, actin, alpha, site = adherens()
        self.add(anatomy, links)
        self.at("chain has a", lead=.9)
        self.play(FadeIn(alpha), GrowFromCenter(actin), run_time=1.04)
        self.play(LaggedStart(*[FadeIn(l) for l in adherens_labels()], lag_ratio=.34),
                  run_time=1.59)
        self.at("Alpha catenin")
        self.play(alpha.animate.set_stroke(TEAL, 5).set_fill(TEAL, opacity=.91), run_time=.82)
        self.at("hidden vinculin site")
        hidden = label("hidden vinculin site", 3.70, -1.66, TEXT, 31)
        self.play(alpha.animate.set_fill(TEAL, opacity=.17), FadeIn(site), FadeIn(hidden), run_time=1.02)
        self.at("tension opens it")
        _, new_links, new_actin, new_alpha, new_site = adherens(opened=True)
        load = VGroup(pull_arrow(-4.52, 2.06, -6.55, 2.06), pull_arrow(4.52, 2.06, 6.55, 2.06))
        self.play(*[GrowArrow(a) for a in load], Transform(alpha, new_alpha), Transform(links, new_links),
                  Transform(actin, new_actin), Transform(site, new_site), FadeOut(hidden), run_time=.71)
        adaptor = block(4.23, -.46, .94, .59, opacity=.73)
        tie = cable(TEAL, (4.71, -.48), (5.52, -.48), (5.88, .45), width=7)
        active = label("activated vinculin", 4.11, -1.43, TEAL, 30)
        self.play(FadeIn(adaptor, shift=UP * .24), Create(tie), FadeIn(active), run_time=.60)
        self.at("reinforce")
        self.clear()
        world = tissue()
        base_ties, side_ties = tissue_ties()
        result = label("both chains can reinforce", -.28, 3.40, TEXT, 36)
        self.add(world, side_ties)
        self.play(LaggedStart(*[Create(t) for t in base_ties], lag_ratio=.28),
                  FadeIn(result), run_time=1.25)
        self.play(tissue_load(1.13))
        self.finish()


def latch(x, y, *, unlocked=False, scale=1):
    """An abstract latch. The cover closes over a single binding-site mark."""
    body = block(x, y, 2.23 * scale, 1.22 * scale, opacity=.42)
    dot = Dot(point(x + .33 * scale, y), radius=.135 * scale, color=TEXT)
    cover = block(x + .11 * scale, y, 1.12 * scale, .31 * scale, TEAL, 1)
    pivot = point(x - .43 * scale, y)
    if unlocked:
        cover.rotate(.94, about_point=pivot)
    return VGroup(body, dot, cover), cover, pivot


class S10Autoinhibition(SpokenScene):
    def construct(self):
        base = basal_context(straight=True)
        self.add(base)
        question = question_card("Is force the only key?", y=3.50, size=38, color=TEXT)
        self.at("the only key", lead=.54)
        self.play(FadeIn(question), run_time=.62)
        self.at("and vinculin", lead=.42)
        talin, talin_lid, p = latch(-2.75, .43, unlocked=True, scale=1.38)
        vinculin, vinc_lid, q = latch(2.55, .43, unlocked=True, scale=1.38)
        names = VGroup(label("talin", -2.75, 2.25, TEAL, 37),
                       label("vinculin", 2.55, 2.25, TEAL, 37))
        self.play(FadeIn(talin), FadeIn(vinculin), FadeIn(names), run_time=.73)
        self.at("fold shut on")
        self.play(LaggedStart(Rotate(talin_lid, -.94, about_point=p),
                              Rotate(vinc_lid, -.94, about_point=q), lag_ratio=.4), run_time=1.61)
        self.at("hiding their binding")
        self.play(talin[0].animate.set_stroke(TEAL, 5), vinculin[0].animate.set_stroke(TEAL, 5),
                  run_time=1.05)
        self.at("is called autoinhibition", lead=.45)
        word = label("Autoinhibition masks binding sites", -1.10, -.89, TEXT, 33)
        tag = scope_tag("schematic", size=28).shift(LEFT * .32)
        self.play(FadeIn(word), FadeIn(tag), run_time=.75)
        self.finish()


def mitochondrion(x):
    body = Ellipse(width=4.63, height=1.48, stroke_color=GREY, stroke_width=3,
                   fill_color=GREY, fill_opacity=.37).move_to(point(x, -1.57))
    folds = VMobject(stroke_color=GREY, stroke_width=3)
    folds.set_points_smoothly([point(x + t, -1.98 + .13 * np.sin(t * 6.6))
                               for t in np.linspace(-1.44, 1.44, 40)])
    return VGroup(body, folds)


def mitochondrial_pair(x, wild_type):
    chip_x = x - 1.16
    v, _, _ = latch(chip_x, -.58, scale=.59)
    t, lid, pivot = latch(chip_x, .91, scale=.59)
    name_prefix = "Wild-type " if wild_type else ""
    vinculin_name = T(name_prefix + "vinculin", size=28, color=TEAL).next_to(v, RIGHT, buff=.24)
    names = VGroup(label(name_prefix + "talin", chip_x, 1.77, TEAL, 28), vinculin_name)
    return t, v, lid, pivot, names


def fibroblast(many=False):
    """Fibroblast with the same orange substrate and grey cell styling."""
    body = Ellipse(width=12.38, height=4.78, stroke_color=GREY, stroke_width=3,
                   fill_color=GREY, fill_opacity=.28).move_to(point(0, .46))
    nucleus = Ellipse(width=2.85, height=1.16, stroke_color=GREY, stroke_width=2,
                      fill_color=GREY, fill_opacity=.25).move_to(point(0, 1.40))
    landscape = Rectangle(width=12.8, height=1.58, stroke_width=0,
                          fill_color=ORANGE, fill_opacity=.16).move_to(point(0, -2.83))
    matrix = VGroup(landscape, *[rope(y, .17, -6.38, 6.38, phase=i * .75, width=5)
                                  for i, y in enumerate((-2.15, -2.76, -3.40))])
    cell = VGroup(matrix, body, nucleus)
    if many:
        anchors = VGroup(*[block(x, -1.87 + .039 * x * x, .18, .49, PURPLE, .61)
                           for x in np.linspace(-4.9, 4.9, 29)])
        return cell, anchors
    motors = VGroup(*[block(x, .33, .97, .36, CORAL, .76) for x in (-3.4, 0, 3.4)])
    adhesions = VGroup()
    for x, bend in ((-4.15, .38), (-2.67, -.44), (-.56, .41),
                    (1.41, .23), (2.58, -.47), (4.39, .35)):
        top = .60 - 2.39 * np.sqrt(1 - (x / 6.19) ** 2)
        substrate = -2.15 + .17 * np.sin(1.55 * (x + bend - .21))
        middle = (top + substrate) / 2
        adhesions.add(VGroup(
            cable(TEAL, (x, top), (x + bend, middle), (x + bend - .21, substrate), width=9),
            block(x + bend * .52, (top + middle) / 2, .40, .28, opacity=.69),
        ))
    return cell, motors, adhesions


class S11Mitochondria(SpokenScene):
    def construct(self):
        header = label("Mitochondrial test: no force", -.35, 3.43, TEXT, 35)
        panels = TwoPanel("Normal forms", "Autoinhibition released", colors=(GREY, TEAL),
                          top=2.82, bottom=-2.88, size=31)
        left, right = -3.3, 3.3
        l_mito, r_mito = mitochondrion(left), mitochondrion(right)
        self.add(panels.left_frame, l_mito)
        self.at("Researchers tested")
        self.play(FadeIn(panels.right_frame), GrowFromCenter(r_mito), run_time=1.55)
        self.at("mouse fibroblasts")
        self.play(FadeIn(header), run_time=.75)
        self.at("Normal auto inhibited")
        l_t, l_v, _, _, l_names = mitochondrial_pair(left, wild_type=True)
        self.play(FadeIn(panels.left_head), FadeIn(l_v), FadeIn(l_t), run_time=1.01)
        self.play(FadeIn(l_names), run_time=.69)
        self.at("did not bind")
        self.play(l_t.animate.shift(DOWN * .23),
                  run_time=.65)
        unbound_label = label("no binding", left, -2.58, TEXT, 29)
        self.play(l_t.animate.shift(UP * .23),
                  FadeIn(unbound_label), run_time=.85)
        self.at("at mitochondria")
        mito_names = VGroup(*[label("mitochondrion", x, -1.47, GREY, 28) for x in (left, right)])
        self.play(l_mito[0].animate.set_stroke(GREY, 5), FadeIn(mito_names), run_time=1.00)
        self.at("Releasing either")
        r_t, r_v, lid, pivot, r_names = mitochondrial_pair(right, wild_type=False)
        self.play(FadeIn(panels.right_head), FadeIn(r_t), FadeIn(r_v), FadeIn(r_names),
                  run_time=1.04)
        self.at("auto inhibition", lead=.42)
        self.play(Rotate(lid, .94, about_point=pivot), run_time=.73)
        self.at("enabled binding")
        self.play(r_t.animate.shift(DOWN * .77),
                  run_time=1.02)
        self.at("without force")
        bound_label = label("binding without force", right, -2.58, TEXT, 29)
        self.play(Flash(r_v.get_top() + RIGHT * .29, color=TEXT, flash_radius=.28,
                        line_length=.10), FadeIn(bound_label), run_time=.74)
        self.at("Those active forms")
        self.clear()
        cell, motors, adhesions = fibroblast()
        self.play(FadeIn(cell), FadeIn(motors), run_time=1.07)
        self.at("supported disorganized")
        self.play(LaggedStart(*[Create(streak) for streak in adhesions], lag_ratio=.31),
                  run_time=1.78)
        self.at("when myosin 2")
        blocked = label("myosin II blocked", 0, -.46, TEXT, 34)
        persists = label("adhesions persist, not fully mature", -.22, 3.33, TEXT, 34)
        self.play(*[m.animate.set_fill(GREY, opacity=.47).set_stroke(GREY, 3) for m in motors],
                  FadeIn(blocked), run_time=.78)
        self.play(FadeIn(persists), run_time=.77)
        self.finish()


def bypass_pair(x, y, scale):
    talin, cover, pivot = latch(x - 1.47 * scale, y, scale=scale)
    vinculin, _, _ = latch(x + 1.47 * scale, y, scale=scale)
    return talin, vinculin, cover, pivot


class S12Hedge(SpokenScene):
    def construct(self):
        base = basal_context(straight=True)
        context = VGroup(base.floor, base.strand, base.integrin).shift(DOWN * .68)
        self.add(context)
        panels = TwoPanel("Force can expose a site", "Engineered fibroblast test",
                          colors=(GOLD, TEAL), top=3.30, bottom=-1.07, size=31)
        self.at("force can expose")
        bundle = block(-3.64, .76, 1.89, 1.53, opacity=.55)
        pull = pull_arrow(-2.50, .76, -1.04, .76)
        word_pull = label("pull", -1.62, .13, GOLD, 29)
        self.add(panels.left_frame, panels.left_head, bundle)
        self.play(GrowArrow(pull), FadeIn(word_pull), run_time=.58)
        exposed = Dot(point(-3.43, .25), radius=.13, color=TEXT)
        self.play(Transform(bundle, block(-3.70, .76, 2.40, .72, opacity=.27)),
                  FadeIn(exposed, shift=DOWN * .31), run_time=1.32)
        self.at("while engineered")
        talin, vinculin, lid, pivot = bypass_pair(3.30, .75, .86)
        site_names = VGroup(label("talin", 2.03, 1.94, TEAL, 28),
                            label("vinculin", 4.57, 1.94, TEAL, 28))
        self.play(FadeIn(panels.right_frame), FadeIn(panels.right_head),
                  FadeIn(talin), FadeIn(vinculin), run_time=.73)
        self.play(FadeIn(site_names), run_time=.52)
        self.at("auto inhibition can")
        explanation = label("autoinhibition released", 3.3, -.42, TEXT, 28)
        self.play(Rotate(lid, .94, about_point=pivot), FadeIn(explanation), run_time=.74)
        self.at("bypass force")
        self.play(vinculin.animate.shift(LEFT * .60), site_names[1].animate.shift(LEFT * .60),
                  run_time=1.46)
        self.at("Whether a cell's")
        mark = label("?", -5.68, -1.72, TEXT, 45)
        self.play(FadeIn(mark, shift=UP * .20), run_time=.77)
        self.at("at the same steps")
        unknown = caption("Normal tissue signals: unknown", size=34, y=-1.72).shift(LEFT * .15)
        self.play(FadeIn(unknown, shift=UP * .14), run_time=1.49)
        self.finish()


class S13Scale(SpokenScene):
    def construct(self):
        model, _, _ = rod()
        scene_a = VGroup(model, clamp(-5.13), pull_arrow(4.75, .20, 6.42, .20))
        self.add(scene_a)
        molecule = label("one molecule: a few pN", -.23, 2.60, TEXT, 35)
        self.at("a few pico newtons")
        self.play(FadeIn(molecule), run_time=.77)
        self.at("on one molecule")
        callout = SurroundingRectangle(model, buff=.16, stroke_color=TEAL, stroke_width=3,
                                       corner_radius=.17)
        self.play(Create(callout), run_time=1.23)
        self.at("not the pull", lead=.29)
        cell, anchors = fibroblast(many=True)
        representative = anchors[len(anchors) // 2]
        anchors.remove(representative)
        self.play(FadeOut(molecule), FadeOut(callout), run_time=.24)
        self.play(FadeIn(cell), ReplacementTransform(scene_a, representative), run_time=.68)
        cell_title = label("whole cell: many chains", 0, 3.36, TEXT, 36)
        self.play(LaggedStart(*[GrowFromCenter(a) for a in anchors], lag_ratio=.14, run_time=.75),
                  FadeIn(cell_title, run_time=.38))
        self.at("One more link", lead=0)
        anatomy, links, actin, alpha, _ = adherens()
        chart = VGroup(anatomy, links, actin, alpha)
        switch(self, VGroup(cell, anchors, representative, cell_title), chart, .70)
        self.at("where the catenins")
        names = adherens_labels()
        self.play(FadeIn(names), run_time=.63)
        self.at("behaves oddly")
        joint = Circle(radius=.66, color=TEXT, stroke_width=4, fill_color=GREEN,
                       fill_opacity=.30).move_to(point(5.04, .45)).set_z_index(-1)
        mark = label("?", 5.04, -.86, TEXT, 51)
        pull = pull_arrow(4.60, 2.03, 6.55, 2.03)
        self.play(GrowArrow(pull), GrowFromCenter(joint), FadeIn(mark, shift=DOWN * .17),
                  run_time=1.70)
        self.at("text picks that")
        coming = caption("Catenin to actin: next", size=36, y=-3.10)
        self.play(FadeIn(coming), run_time=.83)
        self.finish()


class S14Return(SpokenScene):
    def construct(self):
        world = tissue()
        question = question_card(HOOK, y=3.55, size=35, color=TEXT)
        self.add(world)
        self.at("a chain is more")
        self.play(tissue_load(2.60))
        self.at("Some links do not")
        self.play(FadeIn(question), run_time=.8)
        self.at("they respond to pull")
        self.play(tissue_load(1.9))
        self.at("Pulling can open")
        base, sides = tissue_ties()
        self.play(tissue_load(2.35),
                  LaggedStart(*[Create(t) for t in VGroup(*base, *sides)], lag_ratio=.34),
                  run_time=2.50)
        self.at("Engineered release")
        inset = RoundedRectangle(corner_radius=.17, width=6.0, height=2.15,
                                 stroke_color=GREY, stroke_width=3, fill_color=BG,
                                 fill_opacity=1).move_to(point(3.55, -2.51)).set_z_index(3)
        inset_title = label("Engineered test: no force", 3.55, -1.85, TEXT, 30).set_z_index(4)
        talin, vinculin, lid, pivot = bypass_pair(3.55, -2.95, .84)
        talin.set_z_index(4)
        vinculin.set_z_index(4)
        self.add(inset)
        self.play(FadeIn(inset_title), FadeIn(talin), FadeIn(vinculin), FadeOut(world.calcium),
                  run_time=.51)
        self.at("release from auto")
        self.play(Rotate(lid, .94, about_point=pivot), run_time=.71)
        self.at("can bypass force")
        answer = label("Sometimes; engineered release bypasses force.", -.32, 2.95, TEXT, 32)
        self.play(vinculin.animate.shift(LEFT * .60), FadeIn(answer),
                  run_time=1.32)
        self.finish()


class S15End(EndCard):
    LINE = "Pull can expose hidden sites; releasing autoinhibition can bypass force."
