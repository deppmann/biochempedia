"""Reading a PCR as It Grows.

Chapter 1 colour map: grey is original material and outlines, yellow is
primer placement, blue is new DNA and measured signal, green is evidence
under the stated assumptions, and red marks unresolved comparisons.
"""
from math import exp, log, log2
from types import SimpleNamespace

from bp_parts import *
from bp_style import EndCard


LESSON_TITLE = "Recombinant DNA, Cloning and PCR"
FILM_TITLE = "Reading a PCR as It Grows"
QUESTION = "Which reaction began with more target?"

N_HI, N_LO = 0.060, 0.0075
STARTS = (N_HI, N_LO)
THRESHOLD = 0.48
JOIN_AMOUNT = 0.62
PLATEAUS = (0.975, 0.920)
LAST_CYCLE = 14
CROSSINGS = tuple(log2(THRESHOLD / n0) for n0 in STARTS)

FULL = (-5.70, 5.75, -2.02, 2.50)
RIGHT_PLOT = (0.74, 6.17, -2.02, 2.32)
CONTROL_PLOT = (1.06, 6.13, -2.02, 2.18)
RECAP_PLOT = (-5.70, 3.25, -2.02, 2.50)
PLOT_FILL = "#354D60"


def lab_stage():
    return RoundedRectangle(
        width=13.2, height=6.35, corner_radius=0.32, stroke_width=0,
        fill_color="#1D2B36", fill_opacity=0.94,
    ).move_to([0, 0.10, 0]).set_z_index(-10)


class PCRScene(SpokenScene):
    def setup(self):
        super().setup()
        self.add(lab_stage())


def bar(left, right, y, color=GREY, height=0.29):
    return Rectangle(width=right - left, height=height, stroke_width=0,
                     fill_color=color, fill_opacity=1).move_to([(left + right) / 2, y, 0])


def primer(tip, y, direction):
    base = tip - direction * 1.55
    shoulder = tip - direction * 0.32
    return Polygon(
        [base, y - 0.12, 0], [shoulder, y - 0.12, 0],
        [shoulder, y - 0.23, 0], [tip, y, 0],
        [shoulder, y + 0.23, 0], [shoulder, y + 0.12, 0],
        [base, y + 0.12, 0], fill_color=YELLOW, fill_opacity=1, stroke_width=0,
    )


def duplex():
    """Build both template tracks with the primer tips on the candidate boundaries."""
    templates = VGroup(bar(-5.65, 5.65, 1.38), bar(-5.65, 5.65, -1.38))
    primers = VGroup(primer(2.28, 1.05, -1), primer(-2.28, -1.05, 1))
    copies = VGroup(bar(-2.28, 2.28, 1.05, BLUE, 0.23), bar(-2.28, 2.28, -1.05, BLUE, 0.23))
    window = Polygon(
        [-2.28, -1.82, 0], [2.28, -1.82, 0], [2.28, 1.82, 0], [-2.28, 1.82, 0],
        stroke_color=YELLOW, stroke_width=2, stroke_opacity=0.65,
        fill_color=YELLOW, fill_opacity=0.13,
    ).set_z_index(-1)
    ends = VGroup(T("3′", 33, YELLOW).move_to([1.85, 0.57, 0]),
                  T("3′", 33, YELLOW).move_to([-1.85, -0.57, 0]))
    return SimpleNamespace(templates=templates, primers=primers, copies=copies,
                           window=window, ends=ends)


def enzyme_block(width=0.9, height=0.48):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.12, stroke_color=BLUE,
        stroke_width=3, fill_color="#246076", fill_opacity=1,
    )


def cycle_track(center=ORIGIN, width=9.2, height=5.0):
    arrows = VGroup()
    for angle in (22, 142, 262):
        arc = Arc(radius=1, start_angle=angle * DEGREES, angle=-110 * DEGREES,
                  color=GREY, stroke_width=4)
        arc.stretch(width / 2, 0, about_point=ORIGIN)
        arc.stretch(height / 2, 1, about_point=ORIGIN)
        end = arc.get_end()
        head = Arrow(arc.point_from_proportion(0.91), end, buff=0, tip_length=0.16,
                     color=GREY, stroke_width=4)
        arrows.add(VGroup(arc, head))
    return arrows.shift(center)


def target_copy(center=ORIGIN, width=2.30):
    return VGroup(bar(-width / 2, width / 2, 0.12, BLUE, 0.15),
                  bar(-width / 2, width / 2, -0.12, BLUE, 0.15)).move_to(center)


def copy_family():
    parents = VGroup(target_copy([-4.10, 0, 0]),
                     target_copy([-1.25, 1.12, 0], 1.38),
                     target_copy([-1.25, -1.12, 0], 1.38))
    groups = VGroup(*[target_copy([3.38, y, 0], 2.38) for y in (2.02, 0.75, -0.75, -2.02)])
    links = VGroup(*[
        Line(parents[0].get_right() + RIGHT * 0.08, row.get_left() + LEFT * 0.08,
             color=GREY, stroke_width=3) for row in parents[1:]
    ], *[
        Line(parents[1 + i // 2].get_right() + RIGHT * 0.08, row.get_left() + LEFT * 0.08,
             color=GREY, stroke_width=3) for i, row in enumerate(groups)
    ])
    stack = VGroup(*[target_copy(row.get_center() + UP * 0.17 + RIGHT * 0.16, 2.38)
                     .set_opacity(0.62).set_z_index(-1) for row in groups])
    return VGroup(links, parents, stack, groups)


def early(cycle, n0):
    return n0 * 2 ** cycle


def join_cycle(n0):
    return log2(JOIN_AMOUNT / n0)


def late(cycle, n0, plateau):
    """Schematic saturation joined to the ideal model at the same value and slope."""
    rise = JOIN_AMOUNT * log(2) / (plateau - JOIN_AMOUNT)
    return plateau - (plateau - JOIN_AMOUNT) * exp(-rise * (cycle - join_cycle(n0)))


def signal(cycle, n0, plateau):
    return early(cycle, n0) if cycle <= join_cycle(n0) else late(cycle, n0, plateau)


def graph(box=FULL, limit=LAST_CYCLE, ylabel="Fluorescence"):
    """Build the same qPCR landmarks for every carried graph."""
    x0, x1, y0, y1 = box
    ticks = (0, 3, 6, 9, 12, 14) if limit == LAST_CYCLE else (0, 3, 6, 8)
    p = Plot(box=box, xr=(0, limit), yr=(0, 1.04), xticks=ticks,
             ylabel=ylabel, size=28, label_size=30)
    p.ylabel.align_to([x0, 0, 0], LEFT)
    cycle_label = T("Cycle", 28, GREY).set_y(-2.79).align_to([x0, 0, 0], LEFT)
    p.add(cycle_label)
    # Keep the field at scene level so Cairo caches it beneath moving regions.
    field = Rectangle(
        width=x1 - x0, height=y1 - y0, stroke_width=0,
        fill_color=PLOT_FILL, fill_opacity=1,
    ).move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0]).set_z_index(-3)
    grid = VGroup(*[
        Line(p.pt(0, level), p.pt(limit, level), stroke_color=GREY,
             stroke_width=1.5, stroke_opacity=0.35)
        for level in (0.24, 0.72, 0.96)
    ]).set_z_index(-1)
    solids = VGroup(*[
        p.curve(lambda c: early(c, n0), x1=join_cycle(n0), color=BLUE, width=7)
        for n0 in STARTS
    ])
    dashes = VGroup(*[
        DashedVMobject(p.curve(lambda c: late(c, n0, k), x0=join_cycle(n0), x1=limit,
                               color=RED, width=5), num_dashes=max(4, int(1.7 * (limit - join_cycle(n0)))))
        for n0, k in zip(STARTS, PLATEAUS)
    ])
    endpoints = VGroup(*[
        Dot(p.pt(limit, late(limit, n0, k)), radius=0.10, color=BLUE).set_z_index(2)
        for n0, k in zip(STARTS, PLATEAUS)
    ])
    threshold = p.hline(THRESHOLD, color=GREEN, dashed=False)
    guides = VGroup(*[
        DashedLine(p.pt(c, 0), p.pt(c, THRESHOLD), color=GREY, stroke_width=4, dash_length=0.16)
        for c in CROSSINGS
    ])
    tag = scope_tag("Dashed: schematic", size=28)
    tag.align_to([x1, 0, 0], RIGHT).set_y(-2.79)
    return SimpleNamespace(p=p, field=field, frame=VGroup(grid, p), solids=solids,
                           dashes=dashes, endpoints=endpoints, threshold=threshold,
                           guides=guides, tag=tag)


def graph_layers(g):
    return VGroup(g.frame, g.solids, g.dashes, g.endpoints, g.tag)


def prediction():
    q = question_card(QUESTION, y=-3.50, size=32, color=YELLOW).set_x(0)
    card = RoundedRectangle(
        width=q.width + 0.70, height=0.58, corner_radius=0.11,
        stroke_color=YELLOW, stroke_width=2, fill_color="#3C3828", fill_opacity=1,
    ).move_to(q)
    return VGroup(card, q)


def plot_region(g, start, end, low=0, high=1.04, color=BLUE, opacity=0.35):
    """A filled interval between the plot field and the grid."""
    lo, hi = g.p.pt(start, low), g.p.pt(end, high)
    return Polygon(lo, [hi[0], lo[1], 0], hi, [lo[0], hi[1], 0],
                   stroke_width=0, fill_color=color, fill_opacity=opacity).set_z_index(-2)


def sample_band(g, cycle, color=BLUE, high=1.04):
    """The selected cycle is the same for the band and the fluorescence markers."""
    span = g.p.xr[1] * 0.068
    def band():
        x = cycle.get_value()
        return plot_region(g, max(0, x - span), min(g.p.xr[1], x + span),
                           high=high, color=color, opacity=0.48)
    return always_redraw(band)


def crossing_dot(g, index, color=BLUE, radius=0.14):
    return Dot(g.p.pt(CROSSINGS[index], THRESHOLD), radius=radius, color=color).set_z_index(3)


def tracer(g, index, color=BLUE, radius=0.19, cycle=None):
    n0 = STARTS[index]
    plateau = PLATEAUS[index]
    if cycle is None:
        cycle = ValueTracker(0)
    dot = g.p.dot(lambda: cycle.get_value(), lambda: signal(cycle.get_value(), n0, plateau),
                  color=color, ring=TEXT, radius=radius).set_z_index(3)
    return cycle, dot


def tube(center, width, height, bright=False):
    x, y, _ = center
    top, bottom = y + height / 2, y - height / 2
    wall = Polygon(
        [x - width / 2, top, 0], [x + width / 2, top, 0],
        [x + width / 2, bottom + 0.63, 0], [x + width * 0.18, bottom, 0],
        [x - width * 0.18, bottom, 0], [x - width / 2, bottom + 0.63, 0],
        color=GREY, stroke_width=4, fill_color="#3D5264", fill_opacity=1,
    )
    rim = Line([x - width * 0.55, top, 0], [x + width * 0.55, top, 0],
               color=GREY, stroke_width=6)
    level = bottom + height * 0.57
    liquid = Polygon(
        [x - width * 0.44, level, 0], [x + width * 0.44, level, 0],
        [x + width * 0.44, bottom + 0.72, 0], [x + width * 0.15, bottom + 0.12, 0],
        [x - width * 0.15, bottom + 0.12, 0], [x - width * 0.44, bottom + 0.72, 0],
        stroke_width=0, fill_color=BLUE, fill_opacity=0.78 if bright else 0.0,
    )
    return VGroup(wall, rim, liquid)


def tube_history(center, index):
    x, y, _ = center
    p = Plot(box=(x - 1.13, x + 1.13, y - 1.20, y + 1.64), xr=(0, LAST_CYCLE), yr=(0, 1.04))
    return p.curve(lambda c: signal(c, STARTS[index], PLATEAUS[index]), color=BLUE, width=7)


HOOK_CENTERS = ([-3.35, -0.1, 0], [3.35, -0.1, 0])


def hook_tubes():
    return VGroup(*[tube(center, 3.20, 4.92, bright=True) for center in HOOK_CENTERS])


def hook_preview():
    p = Plot(box=(-1.30, 1.30, -1.00, 1.28), xr=(0, LAST_CYCLE), yr=(0, 1.04))
    return p.curve(lambda c: signal(c, N_HI, PLATEAUS[0]), color=BLUE, width=7)


class S00Hook(PCRScene, TitleCard):
    LESSON = LESSON_TITLE
    TITLE = FILM_TITLE

    def construct(self):
        tubes = hook_tubes()
        for vessel in tubes:
            vessel[2].set_fill(opacity=0.14)
        self.at("the first film")
        self.play(FadeIn(tubes[0], shift=UP * 0.55), run_time=1.45)
        self.at("now two PCR tubes", lead=0.75)
        self.play(FadeIn(tubes[1], shift=UP * 0.55), run_time=0.95)
        self.at("end equally bright", lead=0.38)
        self.play(*[vessel[2].animate.set_fill(opacity=0.78) for vessel in tubes], run_time=1.70)
        marks = VGroup(T("?", 73, RED, weight=BOLD).move_to([-0.43, 0.54, 0]),
                       T("?", 54, RED, weight=BOLD).move_to([0.47, -0.58, 0]))
        self.at("did they start")
        self.play(FadeIn(marks[0], shift=UP * 0.05), FadeIn(marks[1], shift=DOWN * 0.05),
                  run_time=0.75)
        self.at("the answer hides")
        histories = VGroup(*[tube_history(center, i) for i, center in enumerate(HOOK_CENTERS)])
        self.play(*[vessel[2].animate.set_fill(opacity=0.16) for vessel in tubes],
                  Create(histories[0]), Create(histories[1]), run_time=2.45)
        self.at("watch a bounded target")
        target = VGroup(bar(-1.14, 1.14, 0, BLUE, 0.30), *[
            Line([x, -0.42, 0], [x, 0.42, 0], stroke_color=YELLOW, stroke_width=5)
            for x in (-1.2, 1.2)
        ])
        self.play(FadeOut(marks), run_time=0.35)
        self.play(FadeIn(target), run_time=0.63)
        self.at("become a curve")
        self.play(ReplacementTransform(target, hook_preview()), run_time=1.35)
        self.finish()


class S01Title(TitleCard):
    LESSON = LESSON_TITLE
    TITLE = FILM_TITLE

    def construct(self):
        tubes = hook_tubes()
        histories = VGroup(*[tube_history(center, i) for i, center in enumerate(HOOK_CENTERS)])
        for vessel in tubes:
            vessel[2].set_fill(opacity=0.16)
        preview = hook_preview()
        self.add(lab_stage(), tubes, histories, preview)
        lesson = T(self.LESSON.upper(), 28, GREY).move_to([0, 1.12, 0])
        title = fit(T(self.TITLE, 58, font=TITLE_FONT), max_w=11.5)
        rule = Line(LEFT * 1.2, RIGHT * 1.2, color=GOLD, stroke_width=4).shift(DOWN * 0.91)
        tail = Plot(box=(-5.0, 5.0, -2.38, -1.40), xr=(0, 8), yr=(0, 1.04))
        tail = tail.curve(lambda c: early(c, 2 ** -8), color=BLUE, width=6, opacity=0.50)
        self.play(FadeOut(tubes), FadeOut(histories), ReplacementTransform(preview, tail),
                  run_time=0.52)
        self.play(FadeIn(lesson), FadeIn(title), GrowFromCenter(rule), run_time=0.56)
        self.finish()


class S02Boundaries(PCRScene):
    def construct(self):
        d = duplex()
        paired = VGroup(bar(-5.65, 5.65, 0.18), bar(-5.65, 5.65, -0.18))
        self.add(paired)
        self.at("PCR starts")
        self.play(ReplacementTransform(paired, d.templates), run_time=1.30)
        template = T("Template DNA", 30, TEXT).move_to([-4.45, 2.50, 0])
        self.at("template DNA")
        self.play(FadeIn(template), run_time=0.55)
        primer_stock = VGroup(primer(-1.35, 1.97, 1), primer(-1.05, 1.97, -1))
        primer_label = T("Primers", 30, YELLOW).move_to([-1.20, 2.50, 0])
        self.at("primers", lead=0.45)
        self.play(FadeIn(primer_stock), run_time=0.35)
        self.play(FadeIn(primer_label), run_time=0.36)
        bases = VGroup(*[Square(side_length=0.19, stroke_width=0, fill_color=GREY, fill_opacity=1)
                         for _ in range(3)]).arrange(RIGHT, buff=0.10).move_to([2.18, 1.97, 0])
        base_label = T("Nucleotides", 29, TEXT).move_to([2.18, 2.53, 0])
        self.at("nucleotides", lead=0.47)
        self.play(FadeIn(bases), run_time=0.35)
        self.play(FadeIn(base_label), run_time=0.36)
        enzyme = enzyme_block(height=0.40).move_to([5.10, 1.82, 0])
        enzyme_label = T("Heat-stable\npolymerase", 29, BLUE, line_spacing=0.8).move_to([5.10, 2.58, 0])
        self.at("heat stable polymerase", lead=0.50)
        self.play(FadeIn(enzyme, shift=UP * 0.05), run_time=0.42)
        self.play(FadeIn(enzyme_label), run_time=0.57)
        self.at("a yellow primer", lead=0.62)
        self.play(ReplacementTransform(primer_stock, d.primers),
                  FadeOut(template), FadeOut(primer_label), FadeOut(bases), FadeOut(base_label),
                  run_time=1.85)
        self.at("their three prime ends", lead=0.44)
        self.play(FadeIn(d.ends), run_time=0.55)
        self.at("point into the target", lead=0.32)
        self.play(FadeIn(d.window), run_time=1.38)
        top = enzyme_block().move_to([2.19, 0.76, 0]).set_z_index(2)
        bottom = enzyme_block().move_to([-2.19, -0.76, 0]).set_z_index(2)
        self.at("polymerase extends", lead=0.77)
        self.play(FadeOut(d.ends), FadeOut(enzyme_label), run_time=0.24)
        self.play(ReplacementTransform(enzyme, top), FadeIn(bottom), run_time=0.64)
        self.play(top.animate.shift(LEFT * 4.26), bottom.animate.shift(RIGHT * 4.26),
                  GrowFromEdge(d.copies[0], RIGHT), GrowFromEdge(d.copies[1], LEFT),
                  run_time=2.00, rate_func=linear)
        self.at("placement sets")
        self.play(FadeOut(top), FadeOut(bottom), d.window.animate.set_fill(YELLOW, opacity=0.26),
                  run_time=0.85)
        self.at("candidate boundaries")
        self.play(d.window.animate.set_fill(YELLOW, opacity=0.13), run_time=1.17)
        self.finish()


class S03Cycle(PCRScene):
    def construct(self):
        d = duplex()
        self.add(d.window, d.templates, d.primers, d.copies)
        track = cycle_track()
        denature = T("Denature", 32, TEXT).move_to([-4.65, 2.67, 0])
        anneal = T("Anneal", 32, YELLOW).move_to([4.65, 2.67, 0])
        extend = T("Extend", 32, BLUE).move_to([4.65, -2.67, 0])
        diagram = VGroup(d.templates, d.primers, d.copies)
        diagram_scale = 0.56
        self.at("heating separates")
        self.play(FadeOut(d.window), diagram.animate.scale(diagram_scale), run_time=0.46)
        self.play(Create(track), run_time=0.46)
        self.play(diagram[0][0].animate.shift(UP * 0.44), diagram[0][1].animate.shift(DOWN * 0.44),
                  VGroup(d.primers[0], d.copies[0]).animate.shift(DOWN * 0.38),
                  VGroup(d.primers[1], d.copies[1]).animate.shift(UP * 0.38), run_time=1.42)
        self.play(FadeOut(d.primers), FadeOut(d.copies), FadeIn(denature), run_time=0.59)
        self.at("cooling lets", lead=0.45)
        d = duplex()
        primers = d.primers.scale(diagram_scale, about_point=ORIGIN)
        primers[0].shift(UP * 0.44)
        primers[1].shift(DOWN * 0.44)
        sites = VGroup(*[
            SurroundingRectangle(arrow, buff=0.22, corner_radius=0.10, stroke_width=0,
                                 fill_color=YELLOW, fill_opacity=0.40).set_z_index(-1)
            for arrow in primers
        ])
        self.play(FadeIn(sites), run_time=0.40)
        self.play(FadeIn(primers[0], shift=LEFT * 0.58), FadeIn(primers[1], shift=RIGHT * 0.58),
                  run_time=1.15)
        self.play(FadeIn(anneal), run_time=0.60)
        self.at("polymerase extends", lead=0.50)
        copies = d.copies.scale(diagram_scale, about_point=ORIGIN)
        copies[0].shift(UP * 0.44)
        copies[1].shift(DOWN * 0.44)
        self.play(GrowFromEdge(copies[0], RIGHT, run_time=2.78),
                  GrowFromEdge(copies[1], LEFT, run_time=2.78), FadeOut(sites, run_time=0.54))
        self.at("blue DNA")
        self.play(FadeIn(extend), run_time=0.67)
        family = copy_family()
        links, parents, stacks, rows = family
        self.at("repeat the cycle", lead=0.45)
        first_product = VGroup(diagram[0][0], primers[0], copies[0])
        second_product = VGroup(diagram[0][1], primers[1], copies[1])
        self.play(first_product.animate.scale(0.66), FadeOut(second_product), run_time=0.49)
        route = ArcBetweenPoints(first_product.get_center(), parents[0].get_center(),
                                 angle=PI / 2.5)
        self.play(MoveAlongPath(first_product, route, run_time=0.73), FadeOut(track, run_time=0.32))
        self.play(ReplacementTransform(first_product, parents[0]),
                  FadeOut(denature), FadeOut(anneal), FadeOut(extend), run_time=0.51)
        self.at("earlier products become templates")
        self.play(Create(links[0]), Create(links[1]),
                  TransformFromCopy(parents[0], parents[1]), TransformFromCopy(parents[0], parents[2]),
                  run_time=1.49)
        self.at("whose copies can be copied", lead=0.38)
        self.play(LaggedStart(*[
            AnimationGroup(Create(links[i + 2]), TransformFromCopy(parents[1 + i // 2], row))
            for i, row in enumerate(rows)
        ], lag_ratio=0.20), run_time=2.25)
        self.at("a growing family", lead=0.51)
        self.play(LaggedStart(*[TransformFromCopy(row, stack) for row, stack in zip(rows, stacks)],
                              lag_ratio=0.12), run_time=1.30)
        self.finish()


class S04Growth(PCRScene):
    def construct(self):
        family = copy_family()
        self.add(family)
        g = graph(ylabel="Product")
        n, dot = tracer(g, 0)
        band = sample_band(g, n)
        live = g.p.live_curve(lambda c: early(c, N_HI), n, color=BLUE, width=7)
        self.at("during ideal early cycles")
        self.play(Indicate(family[3], color=BLUE, scale_factor=1.04), run_time=1.17)
        self.at("each completed target")
        self.play(FadeOut(family[0]), FadeOut(family[2]),
                  ReplacementTransform(VGroup(family[1], family[3]), dot),
                  FadeIn(g.field), FadeIn(g.frame), run_time=1.70)
        self.add(live, band)
        self.at("product can double", lead=0.52)
        self.play(n.animate.set_value(2.10), run_time=3.21, rate_func=linear)
        self.at("the blue curve")
        formula = M("N = N₀ × 2ⁿ", 44, TEXT).move_to([1.60, 0.46, 0])
        backing = RoundedRectangle(
            width=formula.width + 0.66, height=0.67, corner_radius=0.12,
            stroke_color=GREY, stroke_width=2, fill_color="#192734", fill_opacity=1,
        ).move_to(formula)
        equation = VGroup(backing, formula)
        self.play(FadeIn(equation), run_time=0.71)
        self.at("starting amount")
        self.play(n.animate.set_value(join_cycle(N_HI)), run_time=3.12, rate_func=linear)
        self.remove(live, band)
        self.add(g.solids[0])
        self.at("real reactions", lead=0.55)
        model = T("Ideal early model", 32, BLUE).move_to([1.60, 1.64, 0])
        early_cycles = plot_region(g, 0, join_cycle(N_HI), opacity=0.38)
        self.play(FadeIn(model), FadeIn(early_cycles), FadeOut(dot), run_time=0.65)
        self.at("only early", lead=-0.65)
        self.play(FadeOut(equation), FadeOut(model), FadeOut(early_cycles), run_time=0.65)
        self.finish()


class S05Plateau(PCRScene):
    def construct(self):
        g = graph(ylabel="Product")
        self.add(g.field, g.frame, g.solids[0])
        self.at("as product accumulates")
        cycle, tip = tracer(g, 0)
        cycle.set_value(join_cycle(N_HI))
        band = sample_band(g, cycle, color=RED)
        self.add(band, tip)
        self.play(Create(g.dashes[0]), cycle.animate.set_value(LAST_CYCLE), run_time=3.87, rate_func=linear)
        self.remove(band, tip)
        self.at("different starting amounts", lead=0.48)
        cycle, tip = tracer(g, 1)
        band = sample_band(g, cycle)
        self.add(band, tip)
        self.play(Create(g.solids[1]), cycle.animate.set_value(join_cycle(N_LO)), run_time=1.41,
                  rate_func=linear)
        self.at("can finish", lead=0.35)
        self.play(Create(g.dashes[1]), cycle.animate.set_value(LAST_CYCLE), run_time=2.20,
                  rate_func=linear)
        self.remove(band, tip)
        self.play(FadeIn(g.tag), GrowFromCenter(g.endpoints[0]), GrowFromCenter(g.endpoints[1]),
                  run_time=0.68)
        self.at("endpoint brightness")
        endpoint_region = plot_region(g, 11.2, LAST_CYCLE, color=BLUE, opacity=0.47)
        self.play(Indicate(g.endpoints, color=TEXT, scale_factor=1.5),
                  FadeIn(endpoint_region), g.solids.animate.set_stroke(opacity=0.26), run_time=1.28)
        self.at("how each reaction")
        self.play(FadeOut(endpoint_region), g.solids.animate.set_stroke(opacity=1), run_time=1.36)
        self.at("real time PCR", lead=0.36)
        fluorescence = T("Fluorescence", 30, GREY).next_to([g.p.x0, g.p.y1, 0], UP, buff=0.18)
        fluorescence.align_to([g.p.x0, 0, 0], LEFT)
        self.play(swap(g.p.ylabel, fluorescence), run_time=0.61)
        cycle, first_dot = tracer(g, 0, radius=0.16)
        _, dot = tracer(g, 1, radius=0.16, cycle=cycle)
        band = sample_band(g, cycle)
        self.at("measuring fluorescence", lead=0.6)
        self.add(first_dot, dot, band)
        self.play(cycle.animate.set_value(LAST_CYCLE), run_time=3.0, rate_func=linear)
        self.remove(first_dot, dot, band)
        self.at("early curves remain separated", lead=0.45)
        early_cycles = plot_region(g, 0, join_cycle(N_LO), opacity=0.35)
        self.play(FadeIn(early_cycles), run_time=0.61)
        self.play(FadeOut(early_cycles), run_time=0.70)
        self.finish()


class S06Predict(PCRScene):
    def construct(self):
        g = graph()
        self.add(g.field, graph_layers(g))
        self.at("a green threshold")
        threshold_region = plot_region(g, 0, LAST_CYCLE, low=0.40, high=0.56,
                                       color=GREEN, opacity=0.41)
        self.play(Create(g.threshold), GrowFromEdge(threshold_region, LEFT), run_time=2.00)
        self.at("one curve reaches", lead=0.45)
        self.play(FadeOut(threshold_region),
                  LaggedStart(*[Create(guide) for guide in g.guides], lag_ratio=0.45), run_time=2.18)
        self.at("both endpoints look alike", lead=0.26)
        endpoint_region = plot_region(g, 11.2, LAST_CYCLE, color=BLUE, opacity=0.47)
        self.play(Indicate(g.endpoints, color=TEXT, scale_factor=1.42), FadeIn(endpoint_region),
                  run_time=1.40)
        self.at("which reaction began", lead=0.40)
        self.play(FadeIn(prediction()), FadeOut(endpoint_region), run_time=1.05)
        self.at("how many rounds", lead=0.65)
        cycle = ValueTracker(0)
        measure = sample_band(g, cycle, color=YELLOW, high=THRESHOLD)
        self.add(measure)
        self.play(cycle.animate.set_value(CROSSINGS[0]), run_time=2.42, rate_func=linear)
        self.at("same fluorescence")
        self.play(Indicate(g.threshold, color=TEXT, scale_factor=1), run_time=0.87)
        self.finish()


class S07Pause(NarratedScene):
    def construct(self):
        g = graph()
        cycle = ValueTracker(CROSSINGS[0])
        measure = sample_band(g, cycle, color=YELLOW, high=THRESHOLD)
        self.add(lab_stage(), g.field, graph_layers(g), g.threshold, g.guides, prediction(), measure)
        self.play(cycle.animate.set_value(CROSSINGS[1]), run_time=1.45, rate_func=linear)
        self.wait(max(0.07, self.narration_s - self.elapsed()))


def crossing_labels(g):
    return VGroup(*[T("Ct", 32, color).move_to(g.p.pt(c, 0) + DOWN * 1.38)
                    for c, color in zip(CROSSINGS, (GREEN, GREY))])


def resolved_graph(g):
    """Rebuild the answered threshold comparison, including its starting markers."""
    g.guides[0].set_color(GREEN).set_stroke(width=6)
    labels = crossing_labels(g)
    starts = VGroup(*[Dot(g.p.pt(0, n0), radius=radius, color=BLUE).set_z_index(3)
                      for n0, radius in zip(STARTS, (0.16, 0.08))])
    crossings = VGroup(crossing_dot(g, 0, GREEN), crossing_dot(g, 1, GREY))
    return VGroup(graph_layers(g), g.threshold, g.guides, crossings, starts, labels)


class S08Threshold(PCRScene):
    def construct(self):
        g = graph()
        question = prediction()
        measure = plot_region(g, CROSSINGS[1] - LAST_CYCLE * 0.068,
                              CROSSINGS[1] + LAST_CYCLE * 0.068,
                              high=THRESHOLD, color=YELLOW, opacity=0.48)
        layers = graph_layers(g)
        self.add(g.field, layers, g.threshold, g.guides, question, measure)
        self.at("the earlier crossing")
        earlier = crossing_dot(g, 0, GREEN)
        interval = plot_region(g, 0, CROSSINGS[0], high=THRESHOLD, color=GREEN, opacity=0.46)
        self.play(FadeOut(question), FadeOut(measure), GrowFromCenter(earlier),
                  FadeIn(interval), g.guides[0].animate.set_color(GREEN).set_stroke(width=6),
                  run_time=0.77)
        cycle, tip = tracer(g, 0, color=BLUE, radius=0.22)
        band = sample_band(g, cycle, color=BLUE)
        cycle.set_value(CROSSINGS[0])
        self.at("came from more", lead=0.40)
        self.add(tip, band)
        self.play(cycle.animate.set_value(0), run_time=2.85, rate_func=linear)
        low_start = Dot(g.p.pt(0, N_LO), radius=0.08, color=BLUE).set_z_index(3)
        self.at("needed fewer rounds", lead=0.80)
        self.play(FadeIn(low_start), run_time=0.42)
        self.play(cycle.animate.set_value(CROSSINGS[0]), run_time=2.93, rate_func=linear)
        self.remove(tip, band)
        high_start = Dot(g.p.pt(0, N_HI), radius=0.16, color=BLUE).set_z_index(3)
        self.add(high_start)
        self.at("the threshold cycle")
        labels = crossing_labels(g)
        later = crossing_dot(g, 1, GREY)
        later_interval = plot_region(g, CROSSINGS[0], CROSSINGS[1], high=THRESHOLD,
                                     color=GREY, opacity=0.55)
        self.play(FadeIn(labels), GrowFromCenter(later), GrowFromEdge(later_interval, LEFT),
                  run_time=1.12)
        self.at("with matched", lead=0.35)
        assumption = boxed_label("Matched, near-perfect efficiency", GREEN, size=30,
                                 pad=0.1, fill_opacity=0.3).move_to([2.46, 2.89, 0])
        assumption.box.set_fill("#193227", opacity=1)
        self.play(FadeIn(assumption), run_time=0.62)
        self.at("an earlier threshold cycle", lead=0.46)
        self.play(Indicate(earlier, color=TEXT, scale_factor=1.62),
                  FadeOut(later_interval), interval.animate.set_fill(opacity=0.66), run_time=1.54)
        self.play(FadeOut(assumption), FadeOut(interval), run_time=0.43)
        self.at("the plateau cannot")
        far = plot_region(g, 7.0, LAST_CYCLE, color=BG, opacity=0.69)
        self.play(g.endpoints.animate.set_color(GREY).set_opacity(0.42),
                  g.dashes.animate.set_color(GREY).set_stroke(opacity=0.40),
                  FadeIn(far), FadeOut(g.tag), FadeOut(g.p.ticks), FadeOut(g.p.tick_labels),
                  run_time=1.03)
        zoom = graph(limit=8)
        zoom.dashes.set_color(GREY).set_stroke(opacity=0.40)
        zoom.endpoints.set_opacity(0)
        layers.remove(g.tag)
        g.p.remove(g.p.ticks, g.p.tick_labels)
        zoom.p.remove(zoom.p.ticks, zoom.p.tick_labels)
        current = VGroup(layers, g.threshold, g.guides, VGroup(earlier, later),
                         VGroup(high_start, low_start), labels)
        zoomed = resolved_graph(zoom)
        zoomed[0].remove(zoom.tag)
        self.play(ReplacementTransform(g.field, zoom.field), ReplacementTransform(current, zoomed),
                  FadeOut(far), run_time=1.29)
        self.play(FadeIn(zoom.tag), FadeIn(zoom.p.ticks), FadeIn(zoom.p.tick_labels),
                  run_time=0.43)
        self.finish()


def rna_ribbon(center, width=1.24):
    ribbon = CubicBezier([-0.62, -0.12, 0], [-0.22, 0.83, 0],
                         [0.22, -0.83, 0], [0.62, 0.12, 0])
    return ribbon.set_stroke(GREY, width=18).scale(width / 1.24).move_to(center)


class S09Names(PCRScene):
    def construct(self):
        g = graph(limit=8)
        g.dashes.set_color(GREY).set_stroke(opacity=0.40)
        g.endpoints.set_opacity(0)
        answered = resolved_graph(g)
        self.add(g.field, answered)
        compact = graph(RIGHT_PLOT)
        self.at("real time quantitative")
        self.play(FadeOut(answered[1:]), FadeOut(g.p.ticks), FadeOut(g.p.tick_labels), run_time=0.38)
        g.p.remove(g.p.ticks, g.p.tick_labels)
        compact.p.remove(compact.p.ticks, compact.p.tick_labels)
        self.play(ReplacementTransform(g.field, compact.field),
                  ReplacementTransform(answered[0], graph_layers(compact)), run_time=0.94)
        self.play(FadeIn(compact.p.ticks), FadeIn(compact.p.tick_labels), run_time=0.36)
        cycle, dot = tracer(compact, 0)
        band = sample_band(compact, cycle)
        self.add(dot, band)
        self.at("watches DNA", lead=0.30)
        self.play(cycle.animate.set_value(LAST_CYCLE), run_time=2.52, rate_func=linear)
        self.remove(dot, band)
        rna = rna_ribbon([-5.68, 1.32, 0], width=0.94)
        rt = boxed_label("Reverse\ntranscriptase", GREY, size=29, pad=0.31)
        rt.move_to([-3.38, 1.30, 0])
        rt.box.set_fill("#42617A", opacity=1)
        rt.label.set_color(TEXT)
        self.at("reverse transcription", lead=0.45)
        self.play(Create(rna), run_time=1.00)
        self.play(FadeIn(rt.box), run_time=0.76)
        self.at("reverse transcriptase copies", lead=0.52)
        self.play(FadeIn(rt.label), run_time=0.62)
        path = Line(rna.get_center(), rt.get_left() + LEFT * (rna.width / 2 + 0.12))
        self.play(MoveAlongPath(rna, path), run_time=1.25)
        self.at("into complementary DNA", lead=0.44)
        cdna = bar(-2.08, -0.65, 1.30, BLUE, 0.34)
        self.play(GrowFromEdge(cdna, LEFT), rt.box.animate.set_fill("#263A4C", opacity=1),
                  run_time=1.65)
        self.at("which PCR can amplify", lead=0.36)
        track = cycle_track([-2.75, -0.67, 0], width=3.30, height=1.63)
        copy = target_copy([-2.75, -0.67, 0], width=1.28)
        self.play(Create(track), cdna.animate.move_to(copy), run_time=1.84)
        self.play(ReplacementTransform(cdna, copy), run_time=0.66)
        self.at("combining the steps", lead=0.42)
        route = boxed_label("RNA → cDNA → amplified DNA", TEXT, size=28,
                            pad=0.20, fill_opacity=0.13).move_to([-3.12, -2.35, 0])
        route.box.set_fill("#203B4D", opacity=1)
        self.play(FadeIn(route), run_time=0.58)
        connector = Arrow(track.get_right() + RIGHT * 0.13,
                          compact.p.pt(0, N_HI) + LEFT * 0.15,
                          buff=0, color=BLUE, stroke_width=5, tip_length=0.19)
        self.play(GrowArrow(connector), run_time=1.53)
        self.at("the fluorescence still reports", lead=0.45)
        cycle, dot = tracer(compact, 0, radius=0.20)
        band = sample_band(compact, cycle)
        self.add(dot, band)
        self.play(cycle.animate.set_value(LAST_CYCLE), run_time=3.30, rate_func=linear)
        self.remove(dot, band)
        self.at("RNA directly")
        self.play(rna.animate.set_stroke(opacity=0.50), run_time=0.63)
        self.finish()


def control(center, text, positive=False, width=1.66, height=2.76):
    vessel = tube(center, width, height)
    x, y, _ = center
    title = T(text, 29, TEXT, line_spacing=0.8).move_to([x, y - height / 2 - 0.56, 0])
    left, right = x - width * 0.34, x + width * 0.34
    bottom = y - height * 0.15
    if positive:
        p = Plot(box=(left, right, bottom, y + height * 0.28), xr=(0, LAST_CYCLE), yr=(0, 1.04))
        response = p.curve(lambda c: signal(c, N_HI, PLATEAUS[0]), color=BLUE, width=6)
    else:
        response = Line([left, bottom, 0], [right, bottom, 0], color=GREY, stroke_width=4)
    return SimpleNamespace(vessel=vessel, title=title, response=response)


def pass_outline(c):
    c.vessel[0].set_stroke(GREEN, width=5)
    c.vessel[1].set_color(GREEN)


class S10Controls(PCRScene):
    def construct(self):
        initial = graph(RIGHT_PLOT)
        g = graph(CONTROL_PLOT)
        self.add(initial.field, graph_layers(initial))
        blank = control([-5.47, 0.12, 0], "No\ntemplate")
        no_rt = control([-3.20, 0.12, 0], "No RT")
        positive = control([-0.93, 0.12, 0], "Known\npositive", positive=True)
        self.at("a curve is evidence")
        self.play(ReplacementTransform(initial.field, g.field),
                  ReplacementTransform(graph_layers(initial), graph_layers(g)), run_time=1.05)
        self.at("a controlled comparison", lead=0.68)
        heading = T("Controls", 33, TEXT).move_to([-4.91, 2.78, 0])
        self.play(FadeIn(heading), FadeIn(blank.vessel, shift=DOWN * 0.78), run_time=1.09)
        self.at("with no template", lead=0.40)
        self.play(FadeIn(blank.title), Create(blank.response), run_time=1.00)
        self.at("expose contamination")
        self.play(blank.vessel[0].animate.set_stroke(GREEN, width=5),
                  blank.vessel[1].animate.set_color(GREEN), run_time=1.11)
        self.at("for RNA", lead=0.48)
        rna = rna_ribbon([-3.20, 2.57, 0], width=1.20).set_z_index(2)
        no_rt.vessel.shift(UP * 0.75)
        self.play(Create(rna), FadeIn(no_rt.vessel, shift=DOWN * 0.55), run_time=1.04)
        self.at("without reverse transcriptase", lead=0.50)
        self.play(FadeIn(no_rt.title), no_rt.vessel.animate.shift(DOWN * 0.75),
                  rna.animate.move_to([-3.20, 0.80, 0]), run_time=1.25)
        self.at("expose genomic DNA", lead=0.38)
        self.play(Create(no_rt.response), no_rt.vessel[0].animate.set_stroke(GREEN, width=5),
                  no_rt.vessel[1].animate.set_color(GREEN), run_time=1.31)
        self.at("a known positive", lead=0.67)
        self.play(FadeIn(positive.vessel, shift=DOWN * 0.66), run_time=0.80)
        self.play(FadeIn(positive.title), run_time=0.47)
        self.at("shows the assay works", lead=0.52)
        self.play(Create(positive.response), positive.vessel[2].animate.set_fill(opacity=0.33),
                  run_time=1.56)
        self.play(positive.vessel[0].animate.set_stroke(GREEN, width=5),
                  positive.vessel[1].animate.set_color(GREEN), run_time=0.64)
        self.at("controls turn", lead=0.39)
        cycle, dot = tracer(g, 0, radius=0.21)
        band = sample_band(g, cycle)
        self.add(dot, band)
        self.play(cycle.animate.set_value(LAST_CYCLE), run_time=2.84, rate_func=linear)
        self.remove(dot, band)
        self.finish()


def finished_control(c, opacity):
    pass_outline(c)
    c.vessel[2].set_fill(opacity=opacity)
    return VGroup(c.vessel, c.response, c.title)


class S11Close(PCRScene):
    def construct(self):
        initial = graph(CONTROL_PLOT)
        g = graph(RECAP_PLOT)
        blank = finished_control(control([-5.47, 0.12, 0], "No\ntemplate"), 0)
        no_rt = finished_control(control([-3.20, 0.12, 0], "No RT"), 0)
        positive = finished_control(control([-0.93, 0.12, 0], "Known\npositive", positive=True), 0.33)
        heading = T("Controls", 33, TEXT).move_to([-4.91, 2.78, 0])
        rna = rna_ribbon([-3.20, 0.80, 0], width=1.20).set_z_index(2)
        left_controls = VGroup(blank, no_rt, positive, heading, rna)
        self.add(initial.field, graph_layers(initial), left_controls)
        self.at("the early rising curve")
        self.play(FadeOut(left_controls), run_time=0.52)
        self.play(ReplacementTransform(initial.field, g.field),
                  ReplacementTransform(graph_layers(initial), graph_layers(g)), run_time=1.20)
        c0, tip0 = tracer(g, 0, color=GREEN)
        c1, tip1 = tracer(g, 1, color=GREEN)
        band0 = sample_band(g, c0, color=GREEN)
        band1 = sample_band(g, c1, color=GREEN)
        self.add(band0, band1, tip0, tip1)
        self.play(c0.animate.set_value(CROSSINGS[0]), c1.animate.set_value(CROSSINGS[1]),
                  run_time=2.46, rate_func=linear)
        self.remove(band0, band1, tip0, tip1)
        self.at("the end point", lead=0.43)
        endpoint_region = plot_region(g, 10.8, LAST_CYCLE, opacity=0.52)
        self.play(Indicate(g.endpoints, color=TEXT, scale_factor=1.5), FadeIn(endpoint_region),
                  run_time=1.11)
        far = plot_region(g, 7.0, LAST_CYCLE, color=BG, opacity=0.63)
        self.play(g.endpoints.animate.set_color(GREY).set_opacity(0.45),
                  g.dashes.animate.set_color(GREY).set_stroke(opacity=0.45),
                  FadeOut(endpoint_region), FadeIn(far), run_time=1.49)
        self.at("read the crossing", lead=0.43)
        threshold_region = plot_region(g, 0, LAST_CYCLE, low=0.41, high=0.55,
                                       color=GREEN, opacity=0.46)
        self.play(Create(g.threshold), Create(g.guides),
                  GrowFromEdge(threshold_region, LEFT), run_time=1.14)
        crossings = VGroup(crossing_dot(g, 0, GREEN), crossing_dot(g, 1, GREEN))
        assumption = T("Matched, near-perfect efficiency", 29, GREEN).move_to([-0.77, -3.42, 0])
        self.play(FadeIn(crossings), FadeIn(assumption), run_time=0.63)
        self.at("challenge the signal", lead=0.71)
        blank = finished_control(control([4.95, 1.30, 0], "No template", width=1.62, height=1.55), 0)
        positive = finished_control(
            control([4.95, -1.34, 0], "Known positive", positive=True, width=1.62, height=1.55), 0.33,
        )
        self.play(FadeIn(blank, shift=LEFT * 0.24), FadeIn(positive, shift=LEFT * 0.24),
                  FadeOut(threshold_region), run_time=1.28)
        self.at("the useful measurement", lead=0.50)
        arrows = VGroup(*[
            Arrow(g.p.pt(0, n0), g.p.pt(c, THRESHOLD), color=GREEN,
                  stroke_width=4, tip_length=0.16, buff=0.18)
            for n0, c in zip(STARTS, CROSSINGS)
        ])
        reach = plot_region(g, 0, CROSSINGS[1], high=THRESHOLD, color=GREEN, opacity=0.40)
        self.play(LaggedStart(*[GrowArrow(arrow) for arrow in arrows], lag_ratio=0.43),
                  GrowFromEdge(reach, LEFT), run_time=2.03)
        self.at("not how bright")
        self.play(g.endpoints.animate.set_opacity(0.20), g.dashes.animate.set_stroke(opacity=0.26),
                  run_time=0.89)
        self.finish()


class S12End(EndCard):
    LINE = "Copy timing estimates input; endpoint abundance does not."
