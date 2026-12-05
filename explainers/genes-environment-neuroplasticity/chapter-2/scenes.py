"""Wiring That Keeps Changing, chapter 2 of Genetics, Environment and Neuroplasticity."""

from bp_parts import *

# COLOR MAP: GOLD genetic draft and DNA; BLUE shared setting, structure and controls;
# TEAL experience and activity; GREEN retained connections and growth; RED pruning,
# loss and limits; PURPLE epigenetic tags; GREY brain and twin outlines.
PURPLE = "#A888E0"
ADULT_CENTER = (0, -0.35, 0)
SCAN_CENTER = (-2.45, -0.25, 0)


def p(x, y):
    return np.array((x, y, 0.0))


def linework(points, color, width=4, closed=False, fill=0):
    path = VMobject(stroke_color=color, stroke_width=width, fill_color=color, fill_opacity=fill)
    anchors = [p(x, y) for x, y in points]
    path.set_points_smoothly(anchors + anchors[:1] if closed else anchors)
    return path


def round_panel(w, h, center, color=BLUE, fill=0.20):
    return RoundedRectangle(width=w, height=h, corner_radius=0.25, stroke_color=color,
                            stroke_width=2, fill_color=color, fill_opacity=fill).move_to(center)


def heading(words, color=TEXT, x=0, y=3.17, size=36):
    return T(words, size, color, weight=SEMIBOLD).move_to(p(x, y))


def tag(words, at, color=TEXT):
    return boxed_label(words, color, size=29, pad=0.17).move_to(at)


def schematic():
    return scope_tag(size=28, color=TEXT)


def brain_slice(center=ADULT_CENTER, width=8.3, scan=False, cord=False):
    """One lateral section. The posterior landmarks are always on the right."""
    tissue = BLUE if scan else GREY
    outer = linework([
        (-3.98, -0.46), (-4.16, 0.36), (-3.85, 1.25), (-3.10, 1.91),
        (-2.05, 2.28), (-0.95, 2.49), (0.08, 2.47), (1.17, 2.38),
        (2.30, 2.09), (3.18, 1.57), (3.80, 0.93), (4.03, 0.17),
        (3.82, -0.58), (3.25, -1.08), (2.47, -1.32), (1.71, -1.41),
        (1.15, -1.75), (0.48, -1.85), (-0.19, -1.51), (-1.22, -1.42),
        (-2.06, -1.63), (-2.88, -1.49), (-3.56, -1.10),
    ], GREY, 4.5, True, 0.40)
    mantle = linework([
        (-3.73, -0.32), (-3.52, 0.90), (-2.56, 1.63), (-1.12, 1.98),
        (0.33, 1.96), (1.93, 1.69), (3.12, 0.97), (3.59, 0.12),
        (3.18, -0.61), (2.10, -0.78), (1.28, -0.46), (0.67, 0.14),
        (-0.36, 0.62), (-1.53, 0.55), (-2.50, -0.49), (-3.29, -0.91),
    ], tissue, 2.5, True, 0.34 if scan else 0.15)
    sulci = VGroup(*[
        linework(points, tissue, 2.5).set_stroke(opacity=0.78)
        for points in [
            [(-3.65, 1.01), (-3.22, 0.72), (-3.05, 0.22), (-3.24, -0.12)],
            [(-2.78, 1.78), (-2.50, 1.42), (-2.01, 1.20), (-1.94, 0.87)],
            [(-1.42, 2.28), (-1.19, 1.73), (-0.69, 1.42), (-0.56, 1.17)],
            [(0.35, 2.33), (0.04, 1.84), (0.15, 1.46), (0.67, 1.19)],
            [(1.67, 2.16), (1.49, 1.69), (1.77, 1.25), (2.18, 1.05)],
            [(3.15, 1.54), (2.85, 1.11), (2.88, 0.55), (3.30, 0.28)],
            [(3.44, -0.75), (2.96, -0.56), (2.58, -0.72), (2.42, -1.06)],
            [(-2.73, -1.25), (-2.42, -0.86), (-1.99, -0.87), (-1.70, -1.10)],
        ]
    ])
    stem = linework([(0.55, -1.30), (0.65, -1.86), (0.58, -2.22),
                     (0.79, -2.66 if cord else -2.33), (1.17, -2.59 if cord else -2.27),
                     (1.17, -1.85), (1.58, -1.34), (1.07, -1.19)], GREY, 3, True, 0.5)
    hip = linework([(0.31, -0.91), (0.72, -0.51), (1.35, -0.40), (1.79, -0.64),
                    (2.01, -1.04), (1.75, -1.18), (1.45, -0.91),
                    (0.93, -0.80), (0.58, -1.09)], GREEN, 3, True, 0.65)
    visual = linework([(2.39, 0.09), (2.65, 0.52), (3.19, 0.61), (3.54, 0.27),
                       (3.36, -0.09), (2.87, -0.18), (2.47, -0.24)], GREEN, 3, True, 0.61)
    base = VGroup(stem, outer, mantle, sulci)
    entire = VGroup(base, hip, visual)
    entire.scale(width / base.width, about_point=ORIGIN)
    entire.shift(np.array(center) - base.get_center())
    return base, hip, visual


NETWORK_POINTS = [
    (-3.65, 0.15), (-2.50, 0.53), (-1.14, 0.23), (0.13, 0.85),
    (1.46, 0.59), (2.91, 0.94), (-2.33, -0.78), (-0.83, -0.63),
    (0.48, -0.37), (1.62, -0.62), (2.98, -0.30), (-1.85, 1.49),
    (-0.35, 1.73), (1.13, 1.79), (2.52, 1.83), (-2.66, -1.67),
    (-1.18, -1.81), (0.31, -1.61), (1.47, -1.73), (2.76, -1.32),
]
MAIN_ROUTES = [(0, 1, 2, 3, 4, 5), (1, 6, 7, 8, 9, 10), (3, 12, 13, 14)]
EXTRA_ROUTES = [(6, 15, 16, 7), (7, 17, 18, 9), (9, 19, 10), (1, 11, 12), (2, 11), (4, 13)]


def neural_network(center=ADULT_CENTER, scale=0.84, colors=(GOLD, GOLD, GOLD)):
    coordinates = [p(x, y) * scale + np.array(center) for x, y in NETWORK_POINTS]
    nodes = [Dot(q, radius=0.116 * scale, color=GOLD) for q in coordinates]

    def route(indices, color, width):
        path = VMobject(stroke_color=color, stroke_width=width)
        path.set_points_smoothly([coordinates[i] for i in indices])
        return path

    main = VGroup(*(route(r, color, 7 * scale) for r, color in zip(MAIN_ROUTES, colors)))
    core = {i for r in MAIN_ROUTES for i in r}
    main_nodes = VGroup(*(nodes[i].set_color(colors[0]) for i in sorted(core)))
    extra = VGroup(*(route(r, GOLD, 4 * scale) for r in EXTRA_ROUTES),
                   *(nodes[i] for i in range(len(nodes)) if i not in core))
    return main, main_nodes, extra


def travel(scene, route, seconds, color=TEAL, size=0.17):
    """An activity signal runs along the connection under discussion."""
    signal = Dot(route.get_start(), radius=size, color=color, stroke_color=TEXT, stroke_width=2)
    halo = Dot(route.get_start(), radius=2 * size, color=color, fill_opacity=0.24, stroke_width=0)
    packet = VGroup(halo, signal)
    scene.add(packet)
    trace = route.copy().set_stroke(color, width=26, opacity=0.88)
    scene.play(MoveAlongPath(packet, route, rate_func=linear),
               ShowPassingFlash(trace, time_width=0.68, rate_func=linear), run_time=seconds)
    scene.remove(packet)


def adult_world(colors=(GOLD, GOLD, GOLD), limits=False):
    brain, _, _ = brain_slice()
    paths, nodes, _ = neural_network(colors=colors)
    ring = Ellipse(width=9.2, height=5.65, stroke_color=RED, stroke_width=4).move_to(brain)
    if not limits:
        ring.set_stroke(opacity=0)
    return brain, paths, nodes, ring


def violin():
    body = linework([(-0.42, -0.48), (-0.37, -0.18), (-0.30, -0.03), (-0.40, 0.22),
                     (-0.19, 0.38), (0.15, 0.38), (0.36, 0.23), (0.26, -0.02),
                     (0.39, -0.25), (0.32, -0.50), (0.03, -0.59)], TEAL, 3, True, 0.45)
    neck = Line(p(0, -0.44), p(0, 0.92), color=TEAL, stroke_width=6)
    bow = Line(p(0.65, -0.52), p(0.77, 0.73), color=TEAL, stroke_width=3)
    return VGroup(body, neck, bow).rotate(-0.34)


def team_field():
    ball = Circle(radius=0.32, color=TEAL, fill_color=TEAL, fill_opacity=0.30)
    seams = VGroup(ArcBetweenPoints(p(-0.21, 0.24), p(0.21, -0.24), angle=-0.85, color=TEAL),
                   ArcBetweenPoints(p(0.23, 0.22), p(-0.23, -0.22), angle=1.0, color=TEAL))
    field = VGroup(*[Arc(radius=r, start_angle=PI / 8, angle=3 * PI / 4,
                         color=TEAL, stroke_width=2).shift(DOWN * 0.80) for r in (0.44, 0.75)])
    return VGroup(field, ball, seams)


def twin_world(tags=False, active=False):
    roof = Polygon(p(-5.65, 1.78), p(0, 2.77), p(5.65, 1.78), p(4.75, 1.68),
                   p(0, 2.45), p(-4.75, 1.68), stroke_color=BLUE, stroke_width=3,
                   fill_color=BLUE, fill_opacity=0.32)
    figures, brains, patterns = VGroup(), VGroup(), VGroup()
    for i, x in enumerate((-2.65, 2.65)):
        head = Circle(radius=0.79, stroke_color=GREY, stroke_width=4,
                      fill_color=GREY, fill_opacity=0.30).move_to(p(x, 0.83))
        torso = linework([(x - 1.20, -1.80), (x - 0.92, -0.57), (x - 0.49, -0.18),
                          (x, -0.10), (x + 0.49, -0.18), (x + 0.92, -0.57),
                          (x + 1.20, -1.80), (x, -1.95)], GREY, 4, True, 0.36)
        figures.add(VGroup(head, torso))
        b, _, _ = brain_slice(p(x, 0.85), width=1.28)
        paths, nodes, _ = neural_network(p(x, 0.85), scale=0.142,
                                        colors=(GREEN, GOLD, GREEN) if i == 0 else (GOLD, GREEN, GREEN))
        bound = Ellipse(width=1.4, height=0.96, color=RED, stroke_width=2).move_to(b)
        brains.add(VGroup(b, bound) if active else b)
        patterns.add(VGroup(paths, nodes))
    ribbon = round_panel(10.4, 0.47, p(0, -2.48), GOLD, 0.29)
    sequence = VGroup(*(Rectangle(width=0.24, height=0.21, stroke_width=0, fill_color=GOLD,
                                  fill_opacity=0.82 if j % 5 in (0, 3) else 0.37)
                        .move_to(p(x + j * 0.37 - 1.67, -2.48))
                        for x in (-2.65, 2.65) for j in range(10)))
    marks = VGroup(*(RoundedRectangle(width=0.23, height=0.50, corner_radius=0.07,
                                      stroke_color=PURPLE, fill_color=PURPLE, fill_opacity=0.70)
                     .move_to(p(x, -2.29)) for x in (-3.71, -2.24, 1.96, 3.43)))
    experiences = VGroup(violin().move_to(p(-4.95, -0.42)), team_field().move_to(p(4.95, -0.42)))
    paths = VGroup(linework([(-4.62, -0.24), (-4.26, 0.12), (-3.84, 0.57), (-3.34, 0.82)], TEAL, 4),
                   linework([(4.62, -0.24), (4.20, 0.20), (3.83, 0.53), (3.34, 0.82)], TEAL, 4))
    return roof, figures, VGroup(ribbon, sequence), marks if tags else VGroup(), brains, experiences, paths, patterns


class S00LinkAndQuestion(SpokenScene):
    def construct(self):
        roof, people, dna, tags, heads, arts, paths, _ = twin_world(tags=True)
        question = heading("Can adult brains rewire?", GOLD)
        scope = schematic()
        self.add(roof, people, dna, tags, heads, question, scope)
        self.at("range of possibilities")
        self.play(dna[0].animate.set_fill(GOLD, 0.46), run_time=0.85)
        self.at("surroundings guide which")
        self.play(FadeIn(arts), Create(paths), run_time=1.4)
        self.at("stay active")
        self.play(tags.animate.set_fill(PURPLE, 0.93), run_time=0.65)
        self.at("Experience also shapes", lead=0.65)
        brain, wires, nodes, _ = adult_world()
        self.play(FadeOut(VGroup(roof, people, dna, tags, heads[1], arts, paths)),
                  ReplacementTransform(heads[0], brain), run_time=1.65)
        self.play(Create(wires), LaggedStart(*[GrowFromCenter(n) for n in nodes], lag_ratio=0.07),
                  run_time=1.65)
        self.at("Once childhood ends")
        badge = tag("Adult", p(5.25, -0.40), BLUE)
        self.play(FadeIn(badge), run_time=0.55)
        self.at("lock that wiring")
        mark = T("?", 82, GOLD, weight=BOLD).move_to(p(5.25, 1.05))
        self.play(GrowFromCenter(mark), run_time=0.68)
        self.at("keep reshaping it")
        travel(self, wires[0], 1.2)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Genetics, Environment and Neuroplasticity"
    TITLE = "Wiring That Keeps Changing"

    def construct(self):
        brain, wires, nodes, _ = adult_world()
        self.add(brain, wires, nodes, schematic())
        title = T(self.TITLE, 47, TEXT, font=TITLE_FONT).move_to(p(0, 3.12))
        self.play(FadeIn(title), run_time=0.36)
        travel(self, wires[1], 1.55)


def development_world(pruned=False):
    plate = round_panel(11.9, 5.54, p(0, -0.23), GREY, 0.24)
    active = (GREEN, GREEN, GREEN) if pruned else (GOLD, GOLD, GOLD)
    main, nodes, extras = neural_network(p(0.20, -0.13), scale=1.33, colors=active)
    return plate, main, nodes, extras


class S02NeuroplasticityPruning(SpokenScene):
    def construct(self):
        brain, draft, initial_nodes, _ = adult_world()
        plate, main, nodes, extras = development_world()
        self.add(brain, draft, initial_nodes, schematic())
        self.at("Genes build draft")
        self.play(FadeOut(brain, scale=1.16), FadeIn(plate), ReplacementTransform(draft, main),
                  ReplacementTransform(initial_nodes, nodes), run_time=1.65)
        self.at("Learning or injury", lead=0.35)
        original = main[2].copy()
        new = VMobject(stroke_color=GREEN, stroke_width=8)
        new_anchors = (p(1.60, 0.87), p(2.50, 1.24))
        original_anchors = (nodes[11].get_center(), nodes[12].get_center())
        new.set_points_smoothly([main[2].get_start(), *new_anchors, main[2].get_end()])
        self.play(Transform(main[2], new),
                  *(node.animate.move_to(q) for node, q in zip(nodes[11:13], new_anchors)), run_time=2.3)
        plasticity = heading("Neuroplasticity", GREEN)
        self.at("that ability neuroplasticity", lead=0.50)
        self.play(FadeIn(plasticity), run_time=0.75)
        self.at("Early on young", lead=0.45)
        self.play(FadeOut(plasticity), Transform(main[2], original),
                  *(node.animate.move_to(q) for node, q in zip(nodes[11:13], original_anchors)),
                  LaggedStart(*[Create(item) for item in extras], lag_ratio=0.18), run_time=1.78)
        synapses = heading("Synapses", GOLD)
        self.at("more synapses", lead=0.38)
        self.play(FadeIn(synapses), run_time=0.55)
        self.at("between nerve cells")
        travel(self, main[0], 1.48)
        travel(self, main[1], 1.45)
        self.at("During synaptic pruning")
        pruning = heading("Synaptic pruning", RED)
        self.play(swap(synapses, pruning), extras.animate.set_color(RED), run_time=1.0)
        self.at("extra junctions disappear")
        self.play(LaggedStart(*[FadeOut(item) for item in extras], lag_ratio=0.12),
                  main.animate.set_color(GREEN), nodes.animate.set_color(GREEN), run_time=1.9)
        self.finish()


# Schematic normalized anchors based on the lesson's trajectory and Petanjek et al.
# (2011), fig. 2, layer IIIc basal dendrites: doi:10.1073/pnas.1105108108.
# The anchors represent the growth/decline shape and approximate childhood-to-adult
# ratio, rather than raw data points. Cosine interpolation keeps the curve smooth.
AGE_DENSITY = [(0, 0.78), (2, 1.70), (6, 2.40), (12, 2.35), (19, 1.62), (30, 1.0)]


def synapse_density(age):
    for (start_age, start_density), (end_age, end_density) in zip(AGE_DENSITY, AGE_DENSITY[1:]):
        if age <= end_age:
            blend = (1 - np.cos(PI * (age - start_age) / (end_age - start_age))) / 2
            return interpolate(start_density, end_density, blend)
    return AGE_DENSITY[-1][1]


def pruning_plot():
    plot = Plot(box=(-5.12, 5.35, -2.03, 2.24), xr=(0, 31), yr=(0, 2.65),
                xticks=[(3, "Childhood"), (15, "Adolescence"), (26.5, "Adulthood")],
                xlabel="Age", ylabel="Synapse density", color=TEXT, size=28, label_size=30)
    backing = round_panel(12.0, 6.20, p(0, 0.00), GREY, 0.24)
    # Shaded data region is kept inside the axes. The dashed continuation is distinct.
    solid = plot.curve(synapse_density, 0, 20, GREEN, width=8)
    area = Polygon(plot.pt(0, 0), *[plot.pt(x, synapse_density(x)) for x in np.linspace(0, 20, 100)],
                   plot.pt(20, 0), stroke_width=0, fill_color=GREEN, fill_opacity=0.26)
    uncertain = DashedVMobject(plot.curve(synapse_density, 20, 30, GREEN, width=6),
                               num_dashes=12, dashed_ratio=0.55).set_stroke(opacity=0.75)
    return plot, backing, solid, area, uncertain


def pruning_annotations(plot):
    ticks = VGroup(*(Line(plot.pt(x, synapse_density(x)) + UP * 0.14,
                         plot.pt(x, synapse_density(x)) + DOWN * 0.11,
                         stroke_width=4, color=RED) for x in (12.7, 14.2, 15.6, 17.0, 18.4)))
    front = T("Front of the brain", 30, GREEN).move_to(p(1.0, 2.29))
    limit = tag("Front: maybe into 20s", p(3.58, 1.08), RED)
    uncertainty = T("?", 38, RED).move_to(p(5.21, 0.29))
    return ticks, front, limit, uncertainty


class S03PruningCurve(SpokenScene):
    def construct(self):
        plate, main, nodes, _ = development_world(pruned=True)
        self.add(plate, main, nodes, schematic())
        self.at("Trimming extra branches")
        travel(self, main[0], 2.75)
        self.at("specialized around repeated")
        travel(self, main[1], 2.65)
        self.at("Donated brain tissue", lead=1.20)
        plot, backing, solid, area, uncertain = pruning_plot()
        rise = plot.curve(synapse_density, 0, 6, GREEN, width=8)
        fall = plot.curve(synapse_density, 6, 20, GREEN, width=8)
        self.play(ReplacementTransform(plate, backing), FadeOut(nodes), FadeOut(main), run_time=0.85)
        self.play(FadeIn(plot), run_time=0.40)
        self.play(Create(rise), run_time=1.55)
        self.at("shows fewer connections", lead=0.40)
        self.play(Create(fall), FadeIn(area), run_time=2.15)
        ticks, front, limit, uncertainty = pruning_annotations(plot)
        self.play(LaggedStart(*[Create(tick) for tick in ticks], lag_ratio=0.25), run_time=0.9)
        self.at("One study suggests")
        self.play(FadeIn(front), run_time=0.65)
        self.at("may continue into", lead=0.40)
        self.play(Create(uncertain), run_time=1.25)
        self.play(FadeIn(limit), GrowFromCenter(uncertainty), run_time=0.58)
        self.finish()


def scan_frames():
    brain, hip, visual = brain_slice(SCAN_CENTER, width=7.7, scan=True)
    return brain, hip, visual


def comparison_bars():
    base_y = -1.74
    axis = Line(p(1.65, base_y), p(6.40, base_y), stroke_color=GREY, stroke_width=3)
    heights = (2.62, 1.65)
    bars = VGroup(*(round_panel(1.26, h, p(x, base_y + h / 2 + 0.06), color, 0.60)
                    for x, h, color in zip((2.82, 5.20), heights, (GREEN, BLUE))))
    labels = VGroup(T("Taxi\ndrivers", 28, GREEN, line_spacing=0.82).move_to(p(2.82, -2.32)),
                    T("People who didn’t\ndrive taxis", 28, BLUE, line_spacing=0.82).move_to(p(5.20, -2.32)))
    return axis, bars, labels


class S04TaxiPuzzle(SpokenScene):
    def construct(self):
        plot, backing, solid, area, uncertain = pruning_plot()
        brain, hip, _ = scan_frames()
        scope = schematic()
        annotations = VGroup(*pruning_annotations(plot))
        self.add(backing, plot, solid, area, uncertain, annotations, scope)
        self.at("Does structural change")
        adult, _, _ = brain_slice()
        self.play(FadeOut(VGroup(plot, solid, area, uncertain, annotations)), run_time=0.40)
        self.play(FadeOut(backing), FadeIn(adult, scale=0.90), run_time=1.25)
        self.at("Magnetic Resonance Imaging", lead=0.55)
        self.play(ReplacementTransform(adult, brain), run_time=1.45)
        mri = heading("Structural MRI", BLUE, x=-2.45)
        self.play(FadeIn(mri), run_time=0.5)
        # One scan pass makes the structural slice legible before the comparison.
        sweep = round_panel(1.18, 2.53, p(-5.13, 0.02), BLUE, 0.48)
        self.at("maps brain tissue")
        self.play(FadeIn(sweep), run_time=0.20)
        self.play(sweep.animate.shift(RIGHT * 4.62), run_time=1.38)
        self.play(FadeOut(sweep), run_time=0.27)
        self.at("Scans found a")
        hip_label = place_label(T("Posterior hippocampus", 30, GREEN), brain, dirs=(DOWN,), buff=0.22)
        self.play(FadeIn(hip), run_time=0.58)
        self.at("posterior hippocampus", lead=0.15)
        self.play(FadeIn(hip_label), run_time=0.55)
        axis, bars, labels = comparison_bars()
        self.at("licensed London taxi", lead=0.46)
        self.play(FadeIn(axis), GrowFromEdge(bars[0], DOWN), Flash(p(2.82, 1.62), color=TEXT,
                  line_length=0.19, flash_radius=0.34), run_time=0.95)
        self.play(FadeIn(labels[0]), run_time=0.36)
        self.at("people who didn't", lead=0.42)
        self.play(GrowFromEdge(bars[1], DOWN), run_time=0.75)
        self.play(FadeIn(labels[1]), run_time=0.45)
        self.at("This back part")
        self.play(brain[2].animate.set_fill(BLUE, 0.13),
                  hip.animate.set_fill(GREEN, 0.94), run_time=1.27)
        self.at("could have been")
        question = T("?", 59, GOLD).move_to(p(3.80, 2.90))
        forks = VGroup(Arrow(p(3.53, 2.47), p(2.78, 1.89), buff=0, color=GOLD, stroke_width=3),
                       Arrow(p(4.08, 2.47), p(4.99, 1.89), buff=0, color=GOLD, stroke_width=3))
        options = VGroup(T("Training?", 29, GOLD).move_to(p(2.52, 1.63)),
                         T("Earlier\ndifference?", 29, GOLD, line_spacing=0.8).move_to(p(5.16, 1.48)))
        self.play(GrowFromCenter(question), bars.animate.set_fill(opacity=0.27), run_time=0.68)
        self.play(LaggedStart(*(GrowArrow(arrow) for arrow in forks), lag_ratio=0.11), run_time=0.55)
        self.play(FadeIn(options), run_time=0.48)
        self.finish()


START_X = -4.35
END_X = 4.08
TRAINEE_Y = 0.65
QUALIFIED_Y = 1.28
NONQUALIFIED_Y = 0.12
MISSING_Y = -1.02
CONTROL_Y = -2.14


def cohort(name, x, y, color=BLUE):
    return tag(name, p(x, y), color)


def cohort_line(start, end, color):
    a = start.get_right() + RIGHT * 0.10
    b = end.get_left() + LEFT * 0.12
    return CubicBezier(a, a + RIGHT * 1.95, b + LEFT * 1.45, b,
                       stroke_color=color, stroke_width=8)


def timeline_world():
    panel = round_panel(12.4, 4.78, p(0, -0.37), BLUE, 0.21)
    labels = VGroup(heading("Starting scan", BLUE, START_X, 2.81, 32),
                    heading("3–4 years later", BLUE, END_X, 2.81, 32))
    left = VGroup(cohort("79 trainees", START_X, TRAINEE_Y),
                  cohort("31 controls", START_X, CONTROL_Y))
    right = VGroup(cohort("39 qualified", END_X, QUALIFIED_Y),
                   cohort("20 nonqualified", END_X, NONQUALIFIED_Y),
                   cohort("20 not returned", END_X, MISSING_Y, GREY),
                   cohort("31 controls", END_X, CONTROL_Y))
    routes = VGroup(*(cohort_line(left[0], right[i], TEAL if i < 2 else GREY) for i in range(3)),
                    cohort_line(left[1], right[3], BLUE))
    routes[2].set_stroke(opacity=0.54)
    return panel, labels, left, right, routes


def streets(at):
    frame = round_panel(1.29, 0.97, ORIGIN, TEAL, 0.31)
    grid = VGroup(*(VMobject(stroke_color=TEAL, stroke_width=3).set_points_as_corners(
                    [p(*q) for q in points]) for points in [
        [(-0.51, -0.28), (-0.20, -0.27), (0.03, -0.16), (0.45, -0.19)],
        [(-0.48, 0.11), (-0.12, 0.08), (0.00, 0.24), (0.50, 0.21)],
        [(-0.27, -0.34), (-0.20, 0.08), (-0.21, 0.35)],
        [(0.29, -0.35), (0.21, -0.18), (0.24, 0.32)],
    ]))
    return VGroup(frame, grid).move_to(at)


class S05TaxiLongitudinal(SpokenScene):
    def construct(self):
        brain, hip, _ = scan_frames()
        panel, labels, left, right, routes = timeline_world()
        scope = schematic()
        self.add(brain, hip, scope)
        self.at("A longitudinal study")
        icon, _, _ = brain_slice(p(START_X, -0.66), width=2.18, scan=True)
        self.play(FadeIn(panel), run_time=0.65)
        self.bring_to_front(brain, hip)
        self.play(ReplacementTransform(brain, icon), FadeOut(hip), run_time=1.60)
        self.at("same people over")
        time_arrow = Arrow(p(-2.45, 2.81), p(2.30, 2.81), buff=0, color=BLUE, stroke_width=5)
        self.play(FadeIn(labels[0]), GrowArrow(time_arrow), run_time=1.4)
        self.at("Starting scans covered")
        self.play(FadeOut(icon), run_time=0.55)
        self.at("79 male trainees", lead=0.4)
        self.play(FadeIn(left[0]), run_time=0.65)
        self.at("31 other men", lead=0.42)
        self.play(FadeIn(left[1]), run_time=0.65)
        practice = streets(p(-1.89, 0.92))
        practice_label = T("London streets", 30, TEAL).move_to(p(-0.28, 1.72))
        self.play(FadeIn(practice), FadeIn(practice_label), run_time=1.1)
        self.at("Three to four years", lead=0.25)
        self.play(FadeIn(labels[1]), practice.animate.move_to(p(0.88, 0.92)), run_time=1.44)
        self.at("39 qualified trainees", lead=0.42)
        self.play(FadeOut(VGroup(practice, practice_label)), Create(routes[0]), run_time=0.65)
        self.play(FadeIn(right[0]), run_time=0.48)
        self.at("20 non qualifiers", lead=0.45)
        self.play(Create(routes[1]), run_time=0.53)
        self.play(FadeIn(right[1]), run_time=0.46)
        self.at("all controls returned", lead=0.40)
        self.play(Create(routes[3]), run_time=0.90)
        self.play(FadeIn(right[3]), run_time=0.45)
        self.at("trainees did not return", lead=0.65)
        self.play(Create(routes[2]), run_time=0.82)
        self.play(FadeIn(right[2]), run_time=0.62)
        self.finish()


def scan_results():
    names = (("39 qualified", QUALIFIED_Y), ("20 nonqualified", NONQUALIFIED_Y), ("31 controls", CONTROL_Y))
    lhs = VGroup(*(cohort(name, START_X, y) for name, y in names))
    rhs = VGroup(*(cohort(name, END_X, y) for name, y in names))
    links = VGroup(*(cohort_line(a, b, BLUE).set_stroke(width=5, opacity=0.72) for a, b in zip(lhs, rhs)))
    return lhs, rhs, links


class S06TaxiFindingGuidingIdea(SpokenScene):
    def construct(self):
        panel, labels, left, right, routes = timeline_world()
        time_arrow = Arrow(p(-2.45, 2.81), p(2.30, 2.81), buff=0, color=BLUE, stroke_width=5)
        self.add(panel, labels, left, right, routes, time_arrow, schematic())
        self.at("Gray matter holds")
        brain, hip, _ = brain_slice(p(0, 0.05), width=4.2, scan=True)
        self.play(FadeOut(VGroup(routes, right[2])), FadeIn(brain), run_time=1.18)
        cell_positions = [(0.27, -0.10), (0.55, 0.12), (0.87, 0.04), (1.26, -0.13), (1.40, -0.28)]
        bodies = VGroup(*(Dot(p(x, y), radius=0.095, color=TEXT) for x, y in cell_positions))
        self.play(LaggedStart(*(GrowFromCenter(cell) for cell in bodies), lag_ratio=0.24), run_time=1.55)
        self.at("Starting hippocampal gray", lead=0.45)
        self.play(FadeOut(bodies), FadeIn(hip), run_time=0.55)
        baseline = caption("No significant group differences", 30, BLUE, y=-3.21).move_to(p(-3.61, -3.19))
        lhs, rhs, links = scan_results()
        self.play(FadeOut(left), run_time=0.43)
        self.play(FadeIn(lhs), FadeIn(baseline), run_time=0.75)
        self.at("significant group differences")
        self.play(Indicate(hip, color=GREEN, scale_factor=1.13), run_time=1.20)
        self.at("Only qualified trainees", lead=0.33)
        self.play(FadeOut(VGroup(brain, hip)), run_time=0.55)
        self.play(LaggedStart(*(Create(link) for link in links), lag_ratio=0.22), run_time=1.33)
        up = Arrow(p(5.79, QUALIFIED_Y - 0.37), p(5.79, QUALIFIED_Y + 0.43), buff=0,
                   color=GREEN, stroke_width=7, max_tip_length_to_length_ratio=0.32)
        self.at("significant increase in", lead=0.48)
        green_name = cohort("39 qualified", END_X, QUALIFIED_Y, GREEN)
        unchanged = fit_text("No significant\nchange detected", max_w=3.28, size=28,
                             min_size=28, color=BLUE).move_to(p(3.98, -0.92))
        self.play(GrowArrow(up), swap(right[0], green_name), run_time=0.85)
        self.play(FadeIn(unchanged), run_time=0.66)
        self.at("Without random assignment")
        caveat = heading("Training was not randomized", GOLD, x=0, y=3.38, size=30)
        self.play(FadeIn(caveat), run_time=0.85)
        self.at("could explain the change")
        self.play(FadeOut(VGroup(lhs, right[1], right[3], green_name, links, up, baseline,
                                  unchanged, labels, time_arrow)), run_time=1.15)
        self.at("Experience keeps reshaping", lead=0.65)
        adult, paths, nodes, ring = adult_world(limits=True)
        self.play(FadeOut(caveat), run_time=0.32)
        self.play(FadeOut(panel), FadeIn(adult, scale=0.90), run_time=0.96)
        self.play(Create(paths), FadeIn(nodes), run_time=0.93)
        travel(self, paths[0], 1.22)
        self.at("change stays within", lead=0.35)
        self.play(paths.animate.set_color(GREEN), nodes.animate.set_color(GREEN), Create(ring),
                  run_time=1.58)
        self.finish()


PRACTICE_BASE = 1.0
PRACTICE_PEAK = 2.06
FOLLOW_UP = 1.43


def gain_meter(value, x=4.30, width=1.70):
    """Qualitative gray-matter change. The fill and the peak dot share one value."""
    bottom = -1.86
    frame = round_panel(width, 3.62, p(x, bottom + 1.81), BLUE, 0.24)
    maximum = 2.20

    def y(h):
        return bottom + 0.22 + 3.12 * h / maximum

    level = always_redraw(lambda: Rectangle(width=width - 0.32, height=y(value.get_value()) - y(0),
                                            stroke_width=0, fill_color=GREEN, fill_opacity=0.64)
                          .move_to(p(x, (y(0) + y(value.get_value())) / 2)))
    baseline = Line(p(x - width / 2 - 0.24, y(PRACTICE_BASE)), p(x + width / 2 + 0.22, y(PRACTICE_BASE)),
                    color=BLUE, stroke_width=4)
    peak = always_redraw(lambda: Dot(p(x, y(value.get_value())), color=GREEN, radius=0.11,
                                      stroke_color=TEXT, stroke_width=2))
    return VGroup(frame, level, baseline, peak)


def juggling_ball(at):
    shade = Circle(radius=0.21, color=TEXT, stroke_width=1.5, fill_color=TEAL, fill_opacity=0.95)
    glint = Dot(p(-0.068, 0.069), radius=0.046, color=TEXT)
    return VGroup(shade, glint).move_to(at)


def juggling_toss(scene, balls, count=2, duration=1.46):
    slots = [p(-5.37, 1.62), p(-2.70, 2.52), p(-0.06, 1.62)]
    for cycle in range(count):
        paths = []
        for idx in range(3):
            start = (idx + cycle) % 3
            end = (start + 1) % 3
            mid = (slots[start] + slots[end]) / 2 + (UP * 0.43 if end else DOWN * 0.31)
            path = VMobject().set_points_smoothly([slots[start], mid, slots[end]])
            paths.append(MoveAlongPath(balls[idx], path, rate_func=linear))
        scene.play(*paths, run_time=duration)


def juggling_question():
    question = question_card("Did gains hold or shrink?", y=3.27, size=34, color=GOLD)
    question.question.set_x(0)
    labels = VGroup()
    for x, words in ((2.41, "Hold"), (5.24, "Shrink")):
        marker = Circle(radius=0.13, color=TEXT, stroke_width=2.5)
        answer = VGroup(marker, T(words, 30, TEXT)).arrange(RIGHT, buff=0.17).move_to(p(x, 2.42))
        frame = round_panel(2.60, 0.88, p(x, 2.42), BLUE, 0.60)
        labels.add(VGroup(frame, *answer))
    return question, labels


def practice_trace(value, peak=None):
    """Connect the study's two scans schematically, without intermediate measurements."""
    plot = Plot((1.66, 3.24, -1.64, 1.48), xr=(0, 3), yr=(0, 2.20))
    def trace():
        end = value.get_value() if peak is None else peak
        start, stop = plot.pt(0, PRACTICE_BASE), plot.pt(3, end)
        return DashedLine(start, stop, color=GREEN, stroke_width=4, dash_length=0.14)
    return always_redraw(trace)


def juggling_world(value, peak=None):
    brain, _, visual = scan_frames()
    gauge = VGroup(gain_meter(value), practice_trace(value, peak))
    balls = VGroup(*(juggling_ball(q) for q in [p(-5.48, -2.34), p(-4.94, -2.34), p(-4.40, -2.34)]))
    balls.set_opacity(0.52)
    return brain, visual, gauge, balls


class S07PredictJuggling(SpokenScene):
    def construct(self):
        adult, wires, nodes, ring = adult_world(colors=(GREEN, GREEN, GREEN), limits=True)
        self.add(adult, wires, nodes, ring, schematic())
        self.at("taxi study awaits")
        replication = heading("Direct replication pending", BLUE)
        self.play(FadeIn(replication), run_time=0.65)
        self.at("A different study", lead=0.64)
        value = ValueTracker(PRACTICE_BASE)
        brain, visual, gauge, rest_balls = juggling_world(value)
        self.play(ReplacementTransform(adult, brain), FadeOut(VGroup(wires, nodes, ring, replication)),
                  run_time=1.32)
        balls = VGroup(*(juggling_ball(q) for q in [p(-5.37, 1.62), p(-2.70, 2.52), p(-0.06, 1.62)]))
        self.at("adults learning to")
        self.play(LaggedStart(*(GrowFromCenter(b) for b in balls), lag_ratio=0.24), run_time=0.7)
        juggling_toss(self, balls, count=1, duration=1.58)
        self.at("three months of practice", lead=0.40)
        practice = heading("3 months practice", TEAL, x=3.95, y=2.69, size=32)
        self.play(FadeIn(practice), FadeIn(gauge), run_time=0.65)
        juggling_toss(self, balls, count=1, duration=1.03)
        self.at("scans showed gray", lead=0.38)
        self.play(FadeIn(visual), value.animate.set_value(PRACTICE_PEAK), run_time=1.75)
        self.at("track visual motion")
        motion_label = place_label(T("Visual motion", 30, GREEN), brain, dirs=(DOWN,), buff=0.23)
        self.play(FadeIn(motion_label), run_time=0.68)
        self.at("Then they stopped", lead=0.27)
        stop = heading("3 months no practice", TEAL, x=3.95, y=2.69, size=31)
        self.play(swap(practice, stop), FadeOut(balls), FadeOut(motion_label), run_time=0.88)
        self.play(FadeIn(rest_balls), run_time=0.37)
        self.at("Did the gains hold", lead=0.56)
        question, choices = juggling_question()
        self.play(FadeOut(stop), run_time=0.31)
        self.play(FadeIn(question), run_time=0.51)
        self.at("or shrink", lead=-1.13)
        self.play(FadeIn(choices, rate_func=linear), run_time=0.49)
        self.finish()


class S08PredictPause(Scene):
    def construct(self):
        value = ValueTracker(PRACTICE_PEAK)
        brain, visual, gauge, balls = juggling_world(value)
        question, choices = juggling_question()
        self.camera.background_color = BG
        self.add(brain, visual, gauge, balls, question, choices, schematic())
        self.wait(4.5)


def white_matter_paths():
    return VGroup(*[linework(points, TEXT, 4.5) for points in [
        [(-5.35, -0.22), (-4.68, 0.11), (-3.70, 0.68), (-2.60, 0.85), (-1.63, 0.60), (-0.32, 0.10)],
        [(-5.27, -0.51), (-4.46, -0.24), (-3.72, 0.39), (-2.53, 0.55), (-1.53, 0.24), (-0.37, -0.21)],
        [(-4.58, -0.79), (-3.65, -0.38), (-2.69, 0.03), (-1.67, -0.14), (-0.75, -0.56)],
    ]])


class S09RevealJuggling(SpokenScene):
    def construct(self):
        value = ValueTracker(PRACTICE_PEAK)
        brain, visual, gauge, balls = juggling_world(value, peak=PRACTICE_PEAK)
        question, choices = juggling_question()
        self.add(brain, visual, gauge, balls, question, choices, schematic())
        self.at("They partially shrank")
        choices[1][0].set_fill(RED, 0.36).set_stroke(RED)
        choices[1][1].set_fill(RED, 1).set_stroke(RED)
        shrink = heading("Partially shrank", RED, x=3.88, y=2.45, size=31)
        self.play(FadeOut(VGroup(question, choices), run_time=0.30),
                  Succession(Wait(0.66), FadeIn(shrink, run_time=0.44)),
                  value.animate(run_time=1.48, rate_func=linear).set_value(FOLLOW_UP))
        self.at("Follow up studies")
        older_value = ValueTracker(PRACTICE_BASE)
        older_gauge = gain_meter(older_value)
        self.play(FadeOut(VGroup(shrink, balls, gauge)), run_time=0.38)
        self.play(FadeIn(older_gauge), run_time=0.45)
        self.at("gray matter gains", lead=0.38)
        self.play(older_value.animate.set_value(PRACTICE_PEAK), run_time=1.83)
        self.at("adults aged 50", lead=0.32)
        age = heading("Adults aged 50–67", GREEN, x=older_gauge[0].get_x(), y=2.40, size=31)
        self.play(FadeIn(age), run_time=0.55)
        self.at("Another study scanned", lead=0.50)
        fibers = white_matter_paths()
        self.play(FadeOut(VGroup(visual, older_gauge, age)), run_time=0.58)
        self.play(LaggedStart(*(Create(path) for path in fibers), lag_ratio=0.30), run_time=1.8)
        self.at("fibers connecting brain", lead=0.32)
        white_matter = heading("White matter", TEXT, x=-2.38, y=2.76, size=34)
        self.play(FadeIn(white_matter), run_time=0.48)
        travel(self, fibers[0], 1.78, color=TEXT, size=0.135)
        self.at("Those changes were")
        milestone = p(5.16, -0.21)
        timeline = Arrow(p(1.61, -0.21), milestone + RIGHT * 0.16, buff=0, color=BLUE, stroke_width=5)
        marker = Dot(milestone, radius=0.15, color=GREEN)
        timing = T("4-week follow-up", 29, TEXT).move_to(p(4.18, -0.83))
        detected = T("Change still detected", 29, GREEN).move_to(p(4.02, 0.43))
        followup_panel = round_panel(4.60, 1.90, p(3.94, -0.15), BLUE, 0.27)
        self.play(FadeIn(followup_panel), GrowArrow(timeline), run_time=1.19)
        self.at("still visible four", lead=0.28)
        self.play(GrowFromCenter(marker), FadeIn(detected), run_time=0.69)
        self.play(FadeIn(timing), run_time=0.60)
        self.finish()


def shutter(label, y):
    center = p(-3.78, y)
    panel = round_panel(4.82, 1.55, center, BLUE, 0.21)
    opening = Rectangle(width=4.24, height=1.02, color=TEAL, stroke_width=2,
                        fill_color=TEAL, fill_opacity=0.57).move_to(center)
    side_left = Rectangle(width=0.25, height=1.02, color=RED, stroke_width=2.5,
                          fill_color=RED, fill_opacity=0.71).move_to(center + LEFT * 2.00)
    side_right = side_left.copy().move_to(center + RIGHT * 2.00)
    text = T(label, 29, TEXT).next_to(panel, UP, buff=0.15)
    return panel, opening, side_left, side_right, text


def close_shutter(shutters, aperture):
    _, opening, left, right, _ = shutters
    width = (4.24 - aperture) / 2
    left_edge = left.get_left()
    right_edge = right.get_right()
    return AnimationGroup(opening.animate.stretch_to_fit_width(aperture),
                          left.animate.stretch_to_fit_width(width).move_to(left_edge + RIGHT * width / 2),
                          right.animate.stretch_to_fit_width(width).move_to(right_edge + LEFT * width / 2))


class S10BiologicalLimits(SpokenScene):
    def construct(self):
        scan, _, _ = scan_frames()
        fibers = white_matter_paths()
        self.add(scan, fibers, schematic())
        self.at("Adult circuits can")
        brain, _, _ = brain_slice(p(2.80, -0.14), width=6.8, cord=True)
        ring = Ellipse(width=7.40, height=5.62, stroke_color=RED, stroke_width=4).move_to(brain)
        self.play(ReplacementTransform(scan, brain), FadeOut(fibers), run_time=1.70)
        self.at("still faces firm", lead=0.42)
        self.play(Create(ring), run_time=1.24)
        limits = heading("Biological limits", RED, x=2.76, y=3.20)
        self.at("biological limits", lead=0.14)
        self.play(FadeIn(limits), run_time=0.50)
        vision = shutter("Early vision", 1.12)
        language = shutter("First-language sounds", -1.12)
        self.at("Early vision", lead=0.62)
        self.play(FadeIn(VGroup(*vision[:4])), run_time=0.58)
        self.play(FadeIn(vision[4]), run_time=0.38)
        self.at("first language sounds", lead=0.44)
        self.play(FadeIn(VGroup(*language[:4])), run_time=0.58)
        self.play(FadeIn(language[4]), run_time=0.38)
        childhood = tag("Childhood", p(-3.75, -2.62), TEAL)
        self.at("depend on early", lead=0.30)
        self.play(FadeIn(childhood), run_time=0.48)
        self.at("when those circuits")
        self.play(close_shutter(vision, 1.25), close_shutter(language, 1.60), run_time=2.43)
        adulthood = tag("Adulthood", p(-3.75, -2.62), BLUE)
        self.play(swap(childhood, adulthood, 0.65))
        self.at("Also axons", lead=0.24)
        axon = linework([(1.3, 1.17), (2.27, 0.93), (3.10, 0.21), (3.46, -0.60),
                         (3.39, -1.26), (3.59, -1.98)], TEAL, 8)
        self.play(Create(axon), run_time=1.48)
        axon_label = T("Adult axon", 30, TEAL).move_to(p(-3.78, 1.46))
        self.play(FadeOut(VGroup(*vision, *language, adulthood)), run_time=0.55)
        self.play(FadeIn(axon_label), run_time=0.52)
        self.at("adult brain and")
        travel(self, axon, 1.16, size=0.147)
        first = axon.copy().pointwise_become_partial(axon, 0, 0.59)
        last = axon.copy().pointwise_become_partial(axon, 0.77, 1)
        start, end = first.get_end(), last.get_start()
        buds = VGroup(linework([tuple(start[:2]), tuple((start + p(0.17, -0.15))[:2]),
                                tuple((start + p(0.10, -0.29))[:2])], RED, 6),
                      linework([tuple(end[:2]), tuple((end + p(-0.08, 0.13))[:2])], RED, 6))
        inset = round_panel(4.84, 2.58, p(-3.78, -0.25), BLUE, 0.26)
        proximal = linework([(-5.70, -0.62), (-4.97, -0.28), (-4.45, -0.24)], TEAL, 13)
        distal = linework([(-2.97, -0.24), (-2.51, -0.32), (-1.88, -0.69)], TEAL, 13)
        stubs = VGroup(linework([(-4.45, -0.24), (-4.26, -0.14), (-4.15, -0.21)], RED, 8),
                       linework([(-2.97, -0.24), (-3.13, -0.21)], RED, 8))
        poor = heading("Poor axon repair", RED, x=-3.78, y=-2.04, size=34)
        self.at("grow back poorly", lead=1.12)
        self.remove(axon)
        self.add(first, last)
        self.play(Create(buds), FadeIn(inset), Create(proximal), Create(distal), run_time=0.60)
        self.play(Create(stubs), FadeIn(poor), run_time=0.64)
        self.finish()


def preview_card(words, at):
    card = round_panel(3.24, 1.44, at, BLUE, 0.18)
    x, y, _ = card.get_center()
    axes = Plot(box=(x - 1.20, x + 1.20, y - 0.52, y - 0.24), xr=(0, 1), yr=(0, 1),
                color=BLUE, stroke=2.5)
    label = VGroup(*(T(line, 28, TEXT) for line in words.splitlines()))
    label.arrange(DOWN, buff=0.08).move_to(p(x, y + 0.23))
    return VGroup(card, axes, label)


class S11ReturnHandoff(SpokenScene):
    def construct(self):
        adult, _, _ = brain_slice(p(2.80, -0.14), width=6.8, cord=True)
        ring = Ellipse(width=7.40, height=5.62, stroke_color=RED, stroke_width=4).move_to(adult)
        self.add(adult, ring, schematic())
        roof, people, dna, _, brains, arts, paths, patterns = twin_world(active=True)
        self.at("Zoom back out")
        self.play(ReplacementTransform(adult, brains[1][0]), FadeOut(ring),
                  FadeIn(VGroup(roof, people, dna, brains[0][0])), run_time=2.55)
        self.bring_to_front(brains[0][0], brains[1][0])
        self.at("early trimming to", lead=0.32)
        self.play(FadeIn(arts), Create(paths), run_time=1.30)
        self.at("adult practice")
        self.play(MoveAlongPath(Dot(paths[0].get_start(), radius=0.13, color=TEAL), paths[0], remover=True),
                  MoveAlongPath(Dot(paths[1].get_start(), radius=0.13, color=TEAL), paths[1], remover=True),
                  run_time=1.30)
        self.at("experience sculpts'", lead=0.36)
        centers = [p(-2.65, 0.85), p(2.65, 0.85)]
        zoom = 2.0
        people.save_state()
        self.play(*(brain[0].animate.scale(zoom, about_point=center)
                    for brain, center in zip(brains, centers)),
                  people.animate.set_fill(opacity=0.11).set_stroke(opacity=0.32), run_time=1.22)
        for brain, network, center in zip(brains, patterns, centers):
            brain[1].scale(zoom, about_point=center)
            network.scale(zoom, about_point=center)
            network[0].set_stroke(width=3)
        self.play(LaggedStart(*(Create(item) for pair in patterns for item in pair), lag_ratio=0.22),
                  run_time=1.15)
        self.at("within real biological", lead=0.33)
        self.play(Create(brains[0][1]), Create(brains[1][1]), run_time=1.16)
        self.at("Next you will", lead=0.44)
        self.play(*(VGroup(brain, network).animate.scale(1 / zoom, about_point=center)
                    for brain, network, center in zip(brains, patterns, centers)),
                  Restore(people), run_time=0.73)
        # Pull the shared baseline up only for this handoff, to open a preview band.
        tableau = VGroup(roof, people, dna, brains, arts, paths, patterns)
        self.play(tableau.animate.shift(UP * 0.79), run_time=0.60)
        longitudinal = preview_card("Longitudinal test", p(-0.62, -2.77))
        twins = preview_card("Fifty-year twin\nstudy review", p(2.78, -2.77))
        self.at("repeated scans test", lead=0.28)
        self.play(FadeIn(longitudinal[0]), Create(longitudinal[1]), run_time=1.03)
        self.play(FadeIn(longitudinal[2]), run_time=0.40)
        self.at("read 50 years", lead=0.32)
        self.play(FadeIn(twins[0]), Create(twins[1]), run_time=1.04)
        self.play(FadeIn(twins[2]), run_time=0.43)
        self.finish()


class S12End(EndCard):
    LINE = "Experience reshapes brain wiring across life, within biological limits."
