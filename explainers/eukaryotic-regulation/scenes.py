"""Access, Then Assembly.

Color map: blue DNA, gold nucleosomes, white promoter and polymerase, teal
enhancer DNA, green regulators, pale grey RNA. Magenta is reserved for DNA
methylation in the chapter series.
"""
from bp_parts import *  # noqa: F403,F401
from bp_style import EndCard, TitleCard

RNA = "#D5DEE9"
NUCLEUS = "#293B52"
NUCLEAR_EDGE = "#4B6582"
DNA_SHADOW = "#32758E"
CORE_FILL = "#745827"
GREEN_FILL = "#304E32"
TEAL_FILL = "#236068"
PROM_X, ENH_X = 3.65, -4.4
DNA_Y = -0.58
PARK_X = 5.30
LEFT_CORE = -1.92
LESSON_TITLE = "Eukaryotic Gene Regulation and Epigenetics"
QUESTION = "Strong transcription guaranteed?"


def p(x, y):
    return np.array([x, y, 0.0])


def outline(width, height, color, fill, radius=0.15):
    return RoundedRectangle(width=width, height=height, corner_radius=radius,
                            stroke_color=color, stroke_width=2.8,
                            fill_color=fill, fill_opacity=1)


def nucleus(width, height, x=0, y=0):
    return Ellipse(width=width, height=height, stroke_width=0, fill_color=NUCLEUS,
                   fill_opacity=1).move_to(p(x, y)).set_z_index(-3)


def focus(width, height, x, y, color):
    """A brief emphasis behind the feature being discussed."""
    return RoundedRectangle(width=width, height=height, corner_radius=0.24,
                            stroke_width=0, fill_color=color,
                            fill_opacity=0.64).move_to(p(x, y)).set_z_index(-1)


def dna_path(points):
    path = VMobject().set_points_smoothly([p(x, y) for x, y in points])
    return VGroup(
        path.copy().set_stroke(DNA_SHADOW, 15),
        path.set_stroke(BLUE, 8),
    )


def wrapped_points(x, y=DNA_Y):
    # A schematic turn around a featureless histone block.
    return [(x - 1.02, y), (x - 0.79, y + 0.43), (x - 0.38, y + 0.78),
            (x + 0.34, y + 0.76), (x + 0.77, y + 0.28),
            (x + 0.58, y - 0.40), (x + 0.02, y - 0.62),
            (x - 0.54, y - 0.34), (x - 0.43, y + 0.05),
            (x + 0.18, y + 0.15), (x + 1.00, y)]


def ribbon(*, left=None, right=None, arc=False, short=False):
    points = [(-3.15 if short else -6.1, DNA_Y)]
    if arc:
        points.extend([(-3.35, DNA_Y), (-2.15, 0.98), (-0.05, 2.18),
                       (1.85, 1.01), (2.60, DNA_Y)])
    if left is not None:
        points.extend(wrapped_points(left))
    if right is not None:
        points.extend(wrapped_points(right)[:-1])
    points.append((6.57, DNA_Y))
    return dna_path(points)


def promoter(x=PROM_X, y=DNA_Y, scale=1):
    key = outline(1.48 * scale, 0.38 * scale, TEXT, "#677587", radius=0.09 * scale)
    return key.move_to(p(x, y))


def enhancer(x=ENH_X, y=DNA_Y, scale=1):
    site = outline(2.72 * scale, 0.42 * scale, TEAL, TEAL_FILL, radius=0.08 * scale)
    return site.move_to(p(x, y))


def nucleosome(x, y=DNA_Y, scale=1):
    return outline(1.48 * scale, 1.57 * scale, GOLD, CORE_FILL,
                   radius=0.32 * scale).move_to(p(x, y + 0.10 * scale))


def regulator(kind, x, y, scale=1, *, socket=False, ghost=False):
    color = TEAL if socket else GREEN
    fill = TEAL_FILL if socket else GREEN_FILL
    if kind == "round":
        shape = Circle(radius=0.41)
    elif kind == "triangle":
        shape = RegularPolygon(3, radius=0.56).rotate(PI)
    else:
        shape = RoundedRectangle(width=0.84, height=0.78, corner_radius=0.12)
    return shape.set_stroke(color, width=3.6).set_fill(fill, opacity=0 if ghost else 1).scale(scale).move_to(p(x, y))


def polymerase(x=PROM_X, y=0.20):
    block = outline(1.24, 0.87, TEXT, "#586975", radius=0.19).move_to(p(x, y))
    jaw = outline(0.75, 0.37, TEXT, "#586975", radius=0.09).move_to(p(x, y - 0.35))
    body = VGroup(jaw, block)
    label = T("RNA polymerase II", 28, TEXT).move_to(p(x + 0.04, y + 0.82))
    assembly = VGroup(body, label).set_z_index(3)
    assembly.body = body
    return assembly


def engage(assembly):
    return assembly.animate.shift(p(PROM_X, 0.20) - assembly.body[1].get_center())


def remodeller(x, y):
    shell = outline(1.04, 0.66, GREEN, GREEN_FILL, radius=0.13)
    prongs = VGroup(*[
        Line(p(0.37, h), p(0.69, h), color=GREEN, stroke_width=5)
        for h in (-0.15, 0.15)
    ])
    return VGroup(shell, prongs).move_to(p(x, y))


def gene_world(*, arc=False, cover=False, packed=False, short=False, occupied=False):
    """The same nucleus, ribbon landmarks and docking positions in every close-up."""
    w = VGroup()
    w.nucleus = nucleus(13.58, 6.58, y=-0.06)
    w.core = nucleosome(PROM_X if cover else PARK_X)
    w.left_core = nucleosome(LEFT_CORE)
    w.dna = ribbon(left=LEFT_CORE if packed else None,
                   right=PROM_X if cover else PARK_X, arc=arc, short=short)
    w.promoter = promoter().set_z_index(2)
    hidden_slot = promoter().set_fill(opacity=0).set_stroke(width=3.5)
    w.covered_slot = DashedVMobject(hidden_slot, num_dashes=14, dashed_ratio=0.58).set_z_index(0.5)
    w.enhancer = enhancer().set_z_index(1)
    w.factors = VGroup(regulator("round", ENH_X - 0.63, 0.11),
                       regulator("triangle", ENH_X + 0.63, 0.11)).set_z_index(3)
    w.add(w.nucleus, w.core)
    if packed:
        w.add(w.left_core)
    w.add(w.dna)
    w.add(w.covered_slot if cover else w.promoter)
    if not short:
        w.add(w.enhancer)
    if occupied:
        w.add(w.factors)
    return w


def slide_core(scene, world, dest, *, packed=False, arc=False, short=False,
               companion=None, left_dest=None, rate_func=smooth, run_time=2.4):
    """Slide the nucleosomes with their blue wraps while the promoter stays fixed."""
    start = world.core.get_x()
    left_start = world.left_core.get_x() if packed else None

    def move(group, alpha):
        x = interpolate(start, dest, alpha)
        left = left_start
        if left_dest is not None:
            left = interpolate(left_start, left_dest, alpha)
            world.left_core.set_x(left)
        world.core.set_x(x)
        world.dna.become(ribbon(left=left, right=x, arc=arc, short=short))
        if companion is not None:
            companion.set_x(x - 1.33)

    scene.play(UpdateFromAlphaFunc(world, move, rate_func=rate_func), run_time=run_time)


def rna_stream(start, end, count, *, size=1, period=2.45, initial=1.0):
    """New schematic RNA strokes leave the promoter and spread downstream."""
    start, end = np.array(start), np.array(end)
    strength = ValueTracker(initial)
    stream = VGroup()
    for i in range(count):
        stroke = VMobject().set_points_smoothly([
            p(-0.52, -0.10), p(-0.24, 0.10), p(0.11, -0.09), p(0.42, 0.085),
        ]).scale(size).set_stroke(RNA, 13.5 * size)
        phase = i / count
        lane = ((i % 3) - 1) * 0.52 * size

        def flow(mob, dt, *, phase=phase, lane=lane):
            mob.age += dt
            t = (mob.age / period + phase) % 1
            pos = interpolate(start, end, t) + p(lane * (0.3 + t), abs(lane) * t * 0.28)
            mob.move_to(pos)
            visible = min(1.0, t * 6, (1 - t) * 5)
            mob.set_stroke(opacity=visible * strength.get_value())

        stroke.age = 0.0
        stroke.add_updater(flow, call_updater=True)
        stream.add(stroke)
    stream.set_z_index(2)
    return stream, strength


def split_cells(*, left_count=9, right_count=1, output=1.0):
    """The matching genes and their two nuclei, reused at opening and return."""
    panels = TwoPanel("liver cell", "kidney cell", colors=(TEXT, TEXT),
                      top=3.37, bottom=-2.94, gap=0.43, width=13.02, size=32)
    panels.remove(panels.left_frame, panels.right_frame)
    w = VGroup(panels)
    w.cells = []
    for cx, count in ((panels.left_head.get_x(), left_count), (panels.right_head.get_x(), right_count)):
        cy, core_x = 0.69, cx - 0.05
        left, right = (cx - 2.43, cy), (cx + 2.42, cy)
        path = dna_path([left, *wrapped_points(core_x, cy), right])
        base = nucleus(5.75, 5.19, cx, -0.26)
        e = enhancer(cx - 1.53, cy, scale=0.53)
        pr = promoter(cx + 1.61, cy, scale=0.74)
        core = nucleosome(core_x, cy, scale=0.94)
        gene = VGroup(core, path, e, pr)
        stream, level = rna_stream(p(cx + 1.61, cy - 0.42), p(cx + 0.14, -2.43),
                                   count, size=0.94, period=2.15, initial=output)
        cell = VGroup(base, gene, stream)
        cell.gene, cell.rna, cell.level = gene, stream, level
        cell.factors = VGroup(regulator("round", cx - 1.86, 1.22, 0.67),
                              regulator("triangle", cx - 1.20, 1.22, 0.67))
        w.cells.append(cell)
        w.add(cell)
    return w


def schematic():
    return scope_tag("schematic", size=28, color=RNA)


def mediator_contact(left_start=None):
    # Without a coactivator the bridge meets the sloping edge of the triangle.
    if left_start is None:
        left_start = p(ENH_X + 0.99, 0.33)
    hub = outline(1.62, 0.40, GREEN, GREEN_FILL).move_to(p(-0.45, 0.29))
    left = CubicBezier(left_start, left_start + RIGHT * 0.64, p(-2.00, 0.29), p(-1.26, 0.29),
                       color=GREEN, stroke_width=4)
    right = CubicBezier(p(0.36, 0.29), p(1.05, 0.29), p(2.17, 0.20), p(3.04, 0.20),
                        color=GREEN, stroke_width=4)
    return VGroup(left, hub, right)


def predict_picture():
    world = gene_world(arc=True, cover=True, occupied=True)
    card = question_card(QUESTION, y=-1.62, size=42, color=TEXT)
    card.question.set_x(0)
    choices = VGroup(
        boxed_label("regulators present", GREEN, size=30, box=(3.85, 0.66), pad=0.20),
        boxed_label("promoter covered", GOLD, size=30, box=(3.85, 0.66), pad=0.20),
    ).arrange(RIGHT, buff=0.62).move_to(p(0, -2.53))
    card.prompt = focus(9.15, 0.95, 0, -1.62, "#718DAA")
    return world, card, choices


class S00Hook(SpokenScene):
    def construct(self):
        world = split_cells(output=0)
        liver, kidney = world.cells
        self.add(world, schematic())
        self.at("Two cells")
        self.play(*[Indicate(c.gene, color=BLUE, scale_factor=1.035) for c in world.cells],
                  run_time=1.8)
        self.at("Why can they")
        question = T("Why different output?", 34, TEXT, weight=BOLD).move_to(p(0, 3.47))
        self.play(FadeIn(question), run_time=0.65)
        self.at("Watch one gene")
        stripes = [focus(4.94, 1.07, c.gene[1].get_x(), 0.69, BLUE) for c in world.cells]
        self.play(*[GrowFromCenter(spot) for spot in stripes], run_time=1.07)
        self.play(*[FadeOut(spot) for spot in stripes], run_time=1.12)
        self.at("sequence matches")
        same = T("Same DNA sequence", 34, BLUE, weight=BOLD).move_to(question)
        self.play(swap(question, same), run_time=0.85)
        self.at("Yet one cell")
        self.play(liver.level.animate.set_value(1), run_time=2.2)
        self.at("other makes almost")
        self.play(kidney.level.animate.set_value(1), run_time=1.25)
        self.at("puzzle is not")
        self.play(FadeOut(same), run_time=0.55)
        self.at("selective use")
        takeaway = caption("Selective gene use", 33, y=-3.40).set_x(0)
        self.play(FadeIn(takeaway), run_time=0.55)
        self.play(FadeOut(takeaway), run_time=0.55)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Access, Then Assembly"
    LESSON = LESSON_TITLE

    def construct(self):
        self.add(split_cells(), schematic())
        title = T(self.TITLE, 49, TEXT, font=TITLE_FONT)
        overlay = title.move_to(p(0, 2.10)).set_z_index(5)
        self.play(FadeIn(overlay), run_time=0.40)
        self.wait(1.18)
        self.play(FadeOut(overlay), run_time=0.40)


class S02Packed(SpokenScene):
    def construct(self):
        split = split_cells(output=0)
        world = gene_world(cover=True, packed=True, short=True)
        bare = ribbon(short=True)
        self.at("Eukaryotic")
        # The camera moves from two cells into one nucleus, then stays on its DNA.
        self.add(split)
        self.play(FadeOut(split[0], split.cells[1], split.cells[0].gene),
                  ReplacementTransform(split.cells[0][0], world.nucleus),
                  run_time=1.00)
        self.play(Create(bare), run_time=1.65)
        self.at("Blue DN")
        self.play(FadeIn(world.left_core, scale=0.90), FadeIn(world.core, scale=0.90),
                  run_time=0.65)
        self.remove(bare)
        self.play(Create(world.dna), run_time=2.65)
        nuc_label = place_label(T("nucleosome", 30, GOLD), world.left_core, buff=0.36)
        self.play(FadeIn(nuc_label), run_time=0.48)
        self.at("Packing does not")
        toggle = boxed_label("Open or shut?", TEXT, size=33).move_to(p(0, 2.55))
        self.play(FadeIn(toggle), run_time=0.75)
        self.at("permanently silent")
        packing = focus(2.65, 2.20, PROM_X, DNA_Y, GOLD)
        self.play(FadeIn(packing), run_time=0.78)
        self.play(FadeOut(packing), run_time=0.83)
        self.at("access conditional")
        condition = boxed_label("Conditional access", GOLD, size=33).move_to(p(-0.68, 2.55))
        self.play(swap(toggle, condition), run_time=0.88)
        pol = polymerase(y=1.98)
        self.at("Proteins must reach")
        self.play(FadeIn(world.covered_slot), FadeIn(pol, shift=DOWN * 0.18), run_time=0.60)
        self.play(pol.animate.shift(DOWN * 1.08), run_time=1.60)
        promoter_label = T("covered promoter", 30, TEXT).move_to(p(PROM_X, -1.78))
        self.at("transcription can begin")
        self.play(FadeIn(promoter_label), run_time=0.48)
        self.at("is harder")
        self.play(FadeOut(condition, nuc_label),
                  pol.animate.shift(UP * 0.16), run_time=0.65)
        barrier = focus(2.65, 2.20, PROM_X, DNA_Y, GOLD)
        self.play(FadeIn(barrier), run_time=0.75)
        self.play(FadeOut(barrier, promoter_label), run_time=1.24)
        self.finish()


class S03Remodel(SpokenScene):
    def construct(self):
        world = gene_world(cover=True, packed=True, short=True)
        pol = polymerase(y=1.06)
        self.add(world, pol)
        motor = remodeller(0.25, 0.85).set_z_index(1)
        label = T("remodeller", 30, GREEN).move_to(p(0.25, 1.92))
        self.at("Remodeling complexes")
        self.play(FadeIn(motor, shift=RIGHT * 0.25), run_time=0.65)
        motor_spot = focus(2.22, 1.40, 0.25, 0.85, GREEN)
        self.play(FadeIn(label, motor_spot), run_time=0.55)
        self.play(FadeOut(motor_spot), motor.animate.shift(p(2.07, -1.43)), run_time=1.90)
        self.at("gold block slides")
        self.play(FadeOut(label), run_time=0.45)
        slide_core(self, world, PARK_X, packed=True, short=True, companion=motor, run_time=1.65)
        self.at("white promoter becomes")
        self.play(FadeIn(world.promoter), FadeOut(motor, world.covered_slot), run_time=0.52)
        opening = focus(1.75, 2.03, PROM_X, -0.16, TEXT)
        self.play(engage(pol), FadeIn(opening), run_time=1.02)
        self.play(FadeOut(opening), run_time=0.70)
        self.at("Some pioneer factors")
        pioneer = regulator("square", LEFT_CORE - 0.78, 1.76).set_z_index(2)
        pioneer_label = T("pioneer factor", 30, GREEN).move_to(p(-2.70, 2.48))
        self.play(FadeIn(pioneer), run_time=0.55)
        binding_spot = focus(2.64, 1.35, LEFT_CORE - 0.48, 0.56, GREEN)
        self.play(FadeIn(pioneer_label), pioneer.animate.move_to(p(LEFT_CORE - 0.52, 0.58)),
                  FadeIn(binding_spot), run_time=1.67)
        self.play(FadeOut(binding_spot), run_time=0.63)
        self.at("access and regulator")
        access = T("access", 32, TEXT).move_to(p(-1.67, -2.15))
        binding = T("binding", 32, TEXT).move_to(p(1.67, -2.15))
        links = VGroup(
            CurvedArrow(p(-0.86, -1.98), p(0.80, -1.98), angle=-0.46, color=GOLD, stroke_width=4),
            CurvedArrow(p(0.80, -2.35), p(-0.86, -2.35), angle=-0.46, color=GREEN, stroke_width=4),
        )
        self.play(FadeIn(access, binding), run_time=0.55)
        comparison = focus(5.60, 1.15, 0, -2.16, TEAL)
        self.play(FadeIn(comparison), LaggedStart(*[Create(a) for a in links], lag_ratio=0.23),
                  run_time=1.60)
        self.at("promoter stays fixed")
        self.play(Indicate(world.promoter, color=TEXT, scale_factor=1.05),
                  FadeOut(pioneer_label, pioneer, links, access, binding, comparison), run_time=1.15)
        self.at("nucleosomes shift around")
        slide_core(self, world, PARK_X + 0.42, packed=True, short=True,
                   left_dest=LEFT_CORE + 0.46, rate_func=there_and_back, run_time=2.20)
        self.finish()


class S04Enhancer(SpokenScene):
    def construct(self):
        world = gene_world(packed=True, short=True)
        pol = polymerase()
        self.add(world, pol)
        self.at("Access is only")
        reach = focus(2.60, 2.14, PROM_X, -0.35, "#758BA3")
        self.play(FadeIn(reach), run_time=0.83)
        self.play(FadeOut(reach), run_time=0.85)
        self.at("teal enhancer")
        segment = focus(3.10, 1.30, ENH_X, DNA_Y, TEAL)
        self.play(Transform(world.dna, ribbon(left=LEFT_CORE, right=PARK_X)),
                  GrowFromEdge(segment, RIGHT), run_time=1.47)
        self.play(FadeIn(world.enhancer), FadeOut(segment), run_time=0.75)
        enh_label = T("enhancer", 30, TEAL).move_to(p(ENH_X, -1.37))
        prom_label = T("promoter", 30, TEXT).move_to(p(PROM_X - 0.25, -1.55))
        self.play(FadeIn(enh_label, prom_label), run_time=0.64)
        self.at("transcription factors")
        factors = T("factor binding sites", 30, GREEN).move_to(p(ENH_X, 1.20))
        docks = focus(2.80, 1.40, ENH_X, -0.18, GREEN)
        self.play(FadeIn(docks), LaggedStart(*[FadeIn(f, shift=DOWN * 1.05) for f in world.factors],
                                            lag_ratio=0.50), run_time=1.57)
        self.play(FadeIn(factors), FadeOut(docks), run_time=0.67)
        self.at("and recruit")
        coact = regulator("square", -3.64, 0.85, scale=0.78)
        coact_label = T("coactivator", 30, GREEN).move_to(p(-4.15, 1.66))
        support = focus(2.70, 1.22, -4.10, 0.65, GREEN)
        self.play(FadeOut(factors), run_time=0.27)
        self.play(FadeIn(coact, shift=DOWN * 0.82), FadeIn(support), run_time=0.75)
        self.play(FadeIn(coact_label), FadeOut(support), run_time=0.71)
        self.at("Mediator helps")
        bridge = mediator_contact(coact.get_right())
        self.play(Transform(world.dna, ribbon(arc=True, right=PARK_X)),
                  FadeOut(world.left_core, coact_label),
                  run_time=1.42)
        self.play(LaggedStart(*[Create(part) for part in bridge], lag_ratio=0.27), run_time=1.22)
        med_label = T("Mediator", 30, GREEN).move_to(p(-0.45, -0.32))
        self.play(FadeIn(med_label), run_time=0.57)
        self.at("at the promoter")
        qualifier = caption("Usual picture; directness debated", 30, color=RNA, y=-2.58).set_x(0)
        contact = focus(3.40, 1.24, 2.45, 0.13, GREEN)
        self.play(FadeIn(qualifier, contact), run_time=0.77)
        self.play(FadeOut(contact), run_time=0.84)
        self.at("enhancer itself")
        cis = focus(3.22, 0.90, ENH_X, DNA_Y, TEAL)
        self.play(GrowFromCenter(cis), run_time=1.23)
        self.play(FadeOut(enh_label, prom_label, qualifier, med_label, cis), run_time=0.75)
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        world, card, choices = predict_picture()
        open_world = gene_world(arc=True, occupied=True)
        pol = polymerase()
        coact = regulator("square", -3.64, 0.85, scale=0.78)
        bridge = mediator_contact(coact.get_right())
        self.add(open_world, bridge, pol, coact)
        self.at("Now predict")
        self.play(FadeOut(bridge, coact), pol.animate.shift(UP * 0.87), run_time=1.25)
        self.play(FadeOut(pol), run_time=0.49)
        self.at("Matching enhancer factors")
        match = focus(2.75, 1.40, ENH_X, -0.18, GREEN)
        self.play(FadeIn(match), run_time=0.74)
        self.play(FadeOut(match), run_time=1.03)
        self.at("a nucleosome still")
        self.play(FadeOut(open_world.promoter), run_time=0.45)
        slide_core(self, open_world, PROM_X, arc=True, run_time=2.65)
        self.clear()
        self.add(world)
        self.at("Is strong transcription")
        self.play(FadeIn(card, shift=UP * 0.13), run_time=0.80)
        self.at("Hold both requirements")
        self.play(FadeIn(choices), run_time=0.70)
        self.at("regulatory assembly")
        factors = focus(2.83, 1.34, ENH_X, -0.18, GREEN)
        cover = focus(2.34, 1.99, PROM_X, DNA_Y, GOLD)
        self.play(FadeIn(factors), run_time=0.80)
        self.at("and access")
        self.play(FadeOut(factors), FadeIn(cover), run_time=0.80)
        self.play(FadeOut(cover), run_time=0.68)
        self.at("Decide before")
        self.play(GrowFromCenter(card.prompt), run_time=2.77,
                  rate_func=rate_functions.ease_in_cubic)
        self.finish()


class S06Pause(Scene):
    def __init__(self, *args, **kwargs):
        config.background_color = BG
        super().__init__(*args, **kwargs)

    def construct(self):
        world, card, choices = predict_picture()
        self.add(world, card, choices, card.prompt)
        self.wait(4.5)


class S07Reveal(SpokenScene):
    def construct(self):
        world, card, choices = predict_picture()
        self.add(world, card, choices, card.prompt)
        answer = T("Not yet", 43, TEXT, weight=BOLD).move_to(card)
        case = scope_tag("simplified case", size=28, color=RNA).align_to(schematic(), RIGHT)
        case.shift(UP * 0.40)
        self.at("No not in")
        panel = focus(3.15, 1.17, 0, -1.62, GOLD)
        self.play(FadeOut(card.prompt), run_time=0.20)
        self.play(FadeOut(choices), swap(card, answer), FadeIn(panel), run_time=0.86)
        self.play(FadeIn(case), run_time=0.52)
        self.at("matching factors supply")
        factors = focus(2.82, 1.46, ENH_X, -0.16, GREEN)
        self.play(FadeOut(panel), FadeIn(factors), run_time=0.92)
        self.play(FadeOut(factors), run_time=1.01)
        self.at("covered promoter remains")
        covered = focus(2.40, 2.04, PROM_X, DNA_Y, GOLD)
        self.play(FadeOut(answer), FadeIn(covered), run_time=0.95)
        self.at("Bound factors")
        motor = remodeller(-4.45, 1.65).set_z_index(3)
        motor_label = T("remodeller", 30, GREEN).move_to(p(-2.98, 2.35)).set_z_index(4)
        recruitment = focus(1.72, 0.92, -4.28, 1.63, GREEN)
        self.play(FadeOut(covered), FadeIn(motor, motor_label, recruitment), run_time=0.49)
        self.wait(0.87)
        self.play(FadeOut(recruitment), motor.animate.move_to(p(-3.35, 0.28)), run_time=0.77)
        self.play(FadeOut(motor_label), motor.animate.move_to(p(PROM_X - 1.33, DNA_Y)),
                  run_time=0.96)
        self.at("Once it shifts")
        slide_core(self, world, PARK_X, arc=True, companion=motor, run_time=1.70)
        self.play(FadeOut(motor, world.covered_slot), FadeIn(world.promoter), run_time=0.48)
        self.at("assembled regulators")
        bridge = mediator_contact()
        pol = polymerase()
        self.play(FadeIn(pol, shift=DOWN * 0.16), Create(bridge), run_time=1.25)
        self.at("raise transcription")
        stream, level = rna_stream(p(3.66, -0.97), p(5.05, -2.39), 7, initial=0)
        self.add(stream, schematic())
        self.play(level.animate.set_value(1), run_time=1.08)
        self.finish()


def docking_sites():
    return VGroup(*[
        regulator(kind, x, DNA_Y, scale=1.26, socket=True).set_z_index(2)
        for kind, x in (("round", -5.25), ("triangle", -4.12), ("square", -3.00))
    ])


def docking_pair():
    first = regulator("round", -5.25, 0.36, scale=1.04).set_z_index(3)
    second = regulator("triangle", -4.12, 0.38, scale=1.04).set_z_index(3)
    joint = CubicBezier(p(-4.89, 0.47), p(-4.82, 0.94), p(-4.55, 0.94), p(-4.39, 0.49),
                       stroke_width=6, color=GREEN).set_z_index(3)
    return VGroup(first, second), joint


def pair_output(initial=1.0):
    return rna_stream(p(3.66, -0.97), p(5.12, -2.56), 10, size=1.08, initial=initial)


class S08Combinations(SpokenScene):
    def construct(self):
        world = gene_world(arc=True, occupied=True)
        pol, bridge = polymerase(), mediator_contact()
        stream, _ = rna_stream(p(3.66, -0.97), p(5.05, -2.39), 7)
        case = scope_tag("simplified case", size=28, color=RNA).shift(UP * 0.40)
        self.add(world, pol, bridge, stream, case, schematic())
        self.at("Enhancers often")
        self.play(FadeOut(world.factors, bridge, pol, stream, case), run_time=0.70)
        sites = docking_sites()
        self.play(ReplacementTransform(world.enhancer, sites), run_time=1.45)
        self.at("Picture a committee")
        probes = [focus(1.18, 1.58, x, DNA_Y, TEAL) for x in (-5.25, -4.12, -3.00)]
        self.play(LaggedStart(*[GrowFromCenter(spot) for spot in probes],
                              lag_ratio=0.61), run_time=1.49)
        self.play(*[FadeOut(spot) for spot in probes], run_time=0.75)
        pair, coupled = docking_pair()
        first, second = pair
        self.at("which members arrive")
        first_slot = focus(1.50, 1.72, -5.25, -0.10, GREEN)
        second_slot = focus(1.50, 1.72, -4.12, -0.10, GREEN)
        self.play(FadeIn(first, shift=DOWN * 0.65), FadeIn(first_slot), run_time=0.82)
        trickle, _ = rna_stream(p(3.66, -0.97), p(4.94, -2.20), 2, size=0.91, period=1.38)
        self.at("One factor alone")
        self.add(trickle)
        self.wait(0.60)
        self.play(FadeOut(first, first_slot, trickle), run_time=0.28)
        trickle2, _ = rna_stream(p(3.66, -0.97), p(4.94, -2.20), 2, size=0.91, period=1.38)
        self.play(FadeIn(second, shift=DOWN * 0.16), FadeIn(second_slot), run_time=0.36)
        self.add(trickle2)
        self.wait(0.64)
        self.play(FadeOut(second, second_slot, trickle2), run_time=0.25)
        self.at("Two together")
        both = focus(2.53, 1.66, -4.69, -0.10, GREEN)
        self.play(FadeIn(both), LaggedStart(*[FadeIn(f, shift=DOWN * 0.57) for f in pair],
                                           lag_ratio=0.35), run_time=0.90)
        self.at("recruit machinery")
        self.play(Create(coupled), FadeIn(pol, shift=DOWN * 0.24), FadeOut(both),
                  run_time=0.85)
        large, strength = pair_output(initial=0)
        self.add(large)
        self.play(strength.animate.set_value(1), run_time=1.05)
        self.at("Different cells supply")
        self.play(Indicate(pair, color=GREEN, scale_factor=1.07), run_time=1.25)
        self.finish()


class S09CellTypes(SpokenScene):
    def construct(self):
        split = split_cells(output=0)
        liver, kidney = split.cells
        world = gene_world(arc=True)
        sites = docking_sites()
        pair, coupled = docking_pair()
        large, _ = pair_output()
        world.remove(world.enhancer)
        pol = polymerase()
        transition = VGroup(world, sites, pol, pair, coupled, large)
        self.add(transition, schematic())
        self.at("Return to the")
        self.play(FadeOut(transition, scale=0.86), run_time=0.67)
        self.play(FadeIn(split, scale=1.10), run_time=0.83)
        self.at("DNA still matches")
        stripes = [focus(4.94, 1.07, c.gene[1].get_x(), 0.69, BLUE) for c in split.cells]
        self.play(*[GrowFromCenter(spot) for spot in stripes], run_time=0.87)
        self.play(*[FadeOut(spot) for spot in stripes], run_time=0.86)
        self.at("In the liver")
        liver_docks = focus(2.00, 1.62, liver.factors.get_x(), 0.94, GREEN)
        self.play(FadeIn(liver_docks), LaggedStart(*[FadeIn(f, shift=DOWN * 0.65) for f in liver.factors],
                                                 lag_ratio=0.43), run_time=1.15)
        self.at("and accessible promoter")
        open_site = focus(1.70, 1.30, *liver.gene[3].get_center()[:2], TEXT)
        self.play(FadeIn(open_site), FadeOut(liver_docks), run_time=0.78)
        self.play(FadeOut(open_site), liver.level.animate.set_value(1), run_time=1.52)
        self.at("In the kidney")
        position = kidney.factors[1].get_center()
        outline_factor = regulator("triangle", position[0], position[1], scale=0.67, ghost=True)
        missing = T("?", 31, TEXT, weight=BOLD).move_to(position + p(-0.08, 0.57))
        miss_label = T("may be missing", 28, GREEN).move_to(p(2.26, -0.32))
        self.play(FadeIn(kidney.factors[0], shift=DOWN * 0.48), Create(outline_factor), run_time=0.90)
        self.at("factor may be")
        empty_site = focus(1.65, 1.45, position[0], position[1], GREEN)
        self.play(FadeIn(missing, miss_label, empty_site), kidney.level.animate.set_value(1),
                  run_time=0.97)
        self.play(FadeOut(empty_site), run_time=0.68)
        self.at("repressor could also")
        repressor = boxed_label("repressor?", GREEN, size=30, pad=0.09,
                                fill_opacity=0.10).move_to(p(3.42, 1.84))
        also = T("also fits", 28, RNA).move_to(p(4.85, 1.30))
        alternatives = focus(2.20, 0.62, *repressor.get_center()[:2], GREEN)
        self.play(DrawBorderThenFill(repressor.box), FadeIn(alternatives), run_time=0.78)
        self.play(FadeIn(repressor.label, also), FadeOut(alternatives), run_time=0.91)
        self.finish()


def reporter_piece(x, *, width=1.35, height=0.73, kind="round"):
    piece = outline(width, height, TEAL, TEAL_FILL, radius=0.14).move_to(p(x, -0.46))
    if kind == "round":
        mark = Circle(radius=0.17, color=TEAL, fill_opacity=0.75).move_to(piece)
    elif kind == "triangle":
        mark = Triangle(color=TEAL, fill_opacity=0.75).scale(0.25).rotate(-PI / 2).move_to(piece)
    else:
        mark = Square(side_length=0.28, color=TEAL, fill_opacity=0.75).move_to(piece)
    return VGroup(piece, mark)


def reporter_construct():
    """A qualitative lamp shares the strand with the tested DNA pieces."""
    w = VGroup()
    w.dna = dna_path([(-5.85, -0.46), (3.99, -0.46)])
    w.pieces = VGroup(*[reporter_piece(x, kind=kind) for x, kind in
                       ((-4.55, "round"), (-2.91, "triangle"), (-1.27, "square"))])
    w.promoter = promoter(0.56, -0.46, 1.04)
    w.halo = Circle(radius=1.41, fill_color=RNA, fill_opacity=0.07, stroke_width=0).move_to(p(4.03, 0.26))
    w.bulb = Circle(radius=0.92, fill_color=RNA, fill_opacity=0.64, color=RNA,
                    stroke_width=4).move_to(w.halo)
    w.base = outline(0.75, 0.38, RNA, "#596777").move_to(p(4.03, -0.79))
    w.add(w.dna, w.pieces, w.promoter, w.halo, w.base, w.bulb)
    return w


def brightness(world, level):
    return (world.bulb.animate.set_fill(RNA, opacity=level),
            world.halo.animate.set_fill(RNA, opacity=0.14 * level))


def chromosome():
    arms = VGroup(
        CubicBezier(p(-4.46, 1.79), p(-4.32, 0.40), p(-2.66, -0.65), p(-2.29, -2.11)),
        CubicBezier(p(-2.29, 1.79), p(-2.66, 0.48), p(-4.27, -0.63), p(-4.46, -2.11)),
    )
    arms.set_stroke(NUCLEAR_EDGE, width=41)
    return arms


class S10ReporterScope(SpokenScene):
    def construct(self):
        split = split_cells()
        liver = split.cells[0]
        world = reporter_construct()
        field = nucleus(12.85, 6.50, y=-0.06)
        lab = T("reporter", 32, RNA).move_to(p(4.03, -1.51))
        promoter_lab = T("promoter", 30, TEXT).move_to(p(0.56, -1.15))
        self.add(liver, liver.factors)
        self.at("A reporter assay")
        self.play(ReplacementTransform(liver[0], field),
                  FadeOut(liver.rna, liver.factors), liver.gene.animate.set_x(-1.78),
                  run_time=1.0)
        self.play(ReplacementTransform(liver.gene, world.dna), FadeIn(world.pieces, world.promoter),
                  run_time=0.85)
        self.play(FadeIn(world.halo, world.base, world.bulb), run_time=0.62)
        self.play(FadeIn(lab, promoter_lab, schematic()), run_time=0.60)
        first, second, third = world.pieces
        self.at("deleting a piece")
        self.play(second.animate.shift(UP * 1.70), *brightness(world, 0.14), run_time=1.18)
        necessity = T("necessity", 36, TEAL, weight=BOLD).move_to(p(0, 2.53))
        self.play(FadeIn(necessity), run_time=0.46)
        self.at("testing it alone")
        sufficiency = T("sufficiency", 36, TEAL, weight=BOLD).move_to(necessity)
        self.play(FadeOut(first, third), second.animate.move_to(p(-2.81, -0.46)),
                  run_time=0.93)
        self.play(swap(necessity, sufficiency), *brightness(world, 0.24), run_time=0.82)
        self.at("combining pieces")
        cooperation = T("cooperation", 36, TEAL, weight=BOLD).move_to(necessity)
        self.play(FadeIn(third, shift=RIGHT * 0.48), run_time=0.60)
        self.play(swap(sufficiency, cooperation), *brightness(world, 0.77), run_time=0.90)
        self.at("reversing one")
        orientation = T("orientation", 36, TEAL, weight=BOLD).move_to(necessity)
        self.play(Rotate(second, angle=PI), run_time=1.03)
        self.play(swap(cooperation, orientation), *brightness(world, 0.69), run_time=0.80)
        self.at("the assay moves")
        native = chromosome()
        native_label = T("Outside native setting", 33, RNA, weight=BOLD).move_to(p(0, 2.50))
        # Assemble the currently visible parts once so they scale as a single construct.
        visible = VGroup(world.dna, second, third, world.promoter, world.halo, world.base, world.bulb)
        self.play(FadeOut(lab, promoter_lab, orientation),
                  visible.animate.scale(0.48).move_to(p(2.73, -0.07)), run_time=1.38)
        self.play(Create(native), FadeIn(native_label), run_time=1.00)
        self.at("genomic deletion")
        target = Line(p(-3.84, 0.43), p(-3.46, 0.03), color=TEAL, stroke_width=22)
        delete = boxed_label("delete here", TEAL, size=31).move_to(p(-0.62, -1.35))
        arrow = Arrow(p(-1.26, -0.93), p(-3.29, -0.09), buff=0, color=TEAL, stroke_width=4)
        deletion = focus(1.78, 1.32, -3.58, 0.17, TEAL)
        self.play(Create(target), FadeIn(deletion), run_time=0.84)
        self.play(FadeIn(delete), GrowArrow(arrow), run_time=1.31)
        self.finish()


class S11Rule(SpokenScene):
    def construct(self):
        world = gene_world(arc=True, cover=True)
        world.core.set_z_index(-0.25)
        self.add(world)
        self.at("The same genome")
        same_dna = focus(5.4, 2.40, -0.34, 0.95, BLUE)
        self.play(FadeIn(same_dna), run_time=1.28)
        self.play(FadeOut(same_dna), run_time=1.56)
        self.at("Chromatin changes")
        access = T("access", 34, GOLD, weight=BOLD).move_to(p(2.09, -2.18))
        closed = focus(2.55, 2.08, PROM_X, DNA_Y, GOLD)
        self.play(FadeIn(closed), run_time=1.0)
        self.play(FadeIn(access), FadeOut(closed), run_time=1.05)
        self.at("regulators change")
        assembly = T("assembly", 34, GREEN, weight=BOLD).move_to(p(-2.34, -2.18))
        recruitment = focus(2.80, 1.47, ENH_X, -0.16, GREEN)
        self.play(FadeIn(recruitment), LaggedStart(*[FadeIn(f, shift=DOWN * 0.80) for f in world.factors],
                                                 lag_ratio=0.52), run_time=1.55)
        self.play(FadeIn(assembly), FadeOut(recruitment), run_time=0.55)
        self.at("including recruitment")
        motor = remodeller(-4.43, 1.33).set_z_index(3)
        self.play(FadeIn(motor, shift=DOWN * 0.38), run_time=0.52)
        self.play(motor.animate.move_to(p(-3.35, 0.28)), run_time=0.53)
        self.play(motor.animate.move_to(p(PROM_X - 1.33, DNA_Y)), run_time=0.72)
        feedback = CurvedArrow(p(-1.13, -2.06), p(1.32, -2.06), angle=-0.34,
                               color=GREEN, stroke_width=4)
        bridge = mediator_contact()
        pol = polymerase()
        self.at("change reachability")
        slide_core(self, world, PARK_X, arc=True, companion=motor, run_time=1.37)
        self.play(FadeOut(motor, world.covered_slot), FadeIn(world.promoter), Create(feedback), run_time=0.67)
        self.at("Neither layer works")
        self.play(FadeIn(pol), Create(bridge), run_time=0.65)
        links = VGroup(
            CurvedArrow(p(-1.05, -2.61), p(4.17, -2.20), angle=0.31,
                        color=GREEN, stroke_width=4),
            CurvedArrow(p(3.01, -2.10), p(4.11, -1.91), angle=-0.11,
                        color=GOLD, stroke_width=4),
        )
        self.play(LaggedStart(*[Create(a) for a in links], lag_ratio=0.25), run_time=1.25)
        stream, strength = rna_stream(p(3.66, -0.97), p(5.17, -2.39), 9, initial=0)
        tag = schematic()
        self.add(stream, tag)
        self.play(strength.animate.set_value(1), run_time=0.75)
        self.at("Together they make")
        split = split_cells()
        self.play(FadeOut(world, world.promoter, pol, bridge, stream, feedback, links,
                          access, assembly, *world.factors), run_time=0.52)
        self.play(FadeIn(split, scale=1.06), run_time=0.70)
        self.finish()


class S12End(EndCard):
    LINE = "Gene output depends on accessible DNA and the regulators present."
