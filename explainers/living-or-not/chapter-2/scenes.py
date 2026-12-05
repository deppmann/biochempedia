"""Parts Reveal the Difference — Living or Not? Viruses and Bacteria, chapter 2.

Chapter 1 colors: green bacterium, blue virus, pink host, purple genes,
gold energy and carbon, and white neutral labels and workbenches.
"""
from bp_parts import *


PINK = "#F06C9B"
PURPLE = "#B58CD9"
WALL = "#DDB891"
SPRING = "#294052"

OVERVIEW_CELL = (-3.45, 0.15, 0)
OVERVIEW_VIRUS = (3.25, 0.15, 0)
DETAIL_CELL = (0.65, 0.15, 0)
DETAIL_WIDTH = 9.7
DETAIL_HEIGHT = 4.75
COMPARE_CELL = (-4.10, 0.15, 0)
COMPARE_VIRUS = (2.75, 0.15, 0)
INPUT_CELL = (1.55, 0.20, 0)
INPUT_WIDTH = 8.7
INPUT_HEIGHT = 4.35
LANE_Y = (1.05, -0.65)
QUESTION = "Which name fits, and which input tells you?"
OPTIONS = ("heterotroph", "photoautotroph", "chemoautotroph")


def label(text, x, y, color=TEXT, size=32):
    return T(text, size, color).move_to([x, y, 0])


def capsule(at, width, height, color, fill=0.0, stroke=6):
    return RoundedRectangle(
        corner_radius=min(width, height) / 2 - 0.03, width=width, height=height,
        stroke_color=color, stroke_width=stroke, fill_color=color, fill_opacity=fill,
    ).move_to(at)


def gene(at, scale=1.0):
    return RoundedRectangle(
        corner_radius=0.08, width=1.15, height=0.52, stroke_color=PURPLE, stroke_width=3,
        fill_color=PURPLE, fill_opacity=0.68,
    ).scale(scale).move_to(at)


def ribosome(at, scale=1.0):
    top = RoundedRectangle(
        corner_radius=0.12, width=0.82, height=0.34, stroke_color=TEXT,
        stroke_width=3, fill_color=TEXT, fill_opacity=0.20,
    )
    base = RoundedRectangle(
        corner_radius=0.10, width=1.05, height=0.28, stroke_color=TEXT,
        stroke_width=3, fill_color=TEXT, fill_opacity=0.10,
    ).next_to(top, DOWN, buff=0.02)
    return VGroup(top, base).scale(scale).move_to(at)


def bacterium(at, width, height, contents="working"):
    origin = np.array(at)
    membrane = capsule(at, width, height, GREEN, fill=0.27)
    instructions = gene(origin + LEFT * (0.21 * width), min(1.30, width / 4.2))
    ribs = VGroup(
        ribosome(origin + [width * x, height * y, 0], min(1.05, width / 5.9))
        for x, y in ((0.06, 0.06), (0.20, -0.20), (0.23, 0.21))
    )
    details = {"working": (instructions, ribs), "genes": (instructions,), "empty": ()}
    cell = VGroup(membrane, *details[contents])
    cell.membrane, cell.instructions, cell.ribs = membrane, instructions, ribs
    return cell


def virus(at, radius):
    shell = Circle(radius, stroke_color=BLUE, stroke_width=6, fill_color=BLUE, fill_opacity=0.24)
    ridges = VGroup(
        Line(shell.point_at_angle(a), shell.point_at_angle(a) + 0.13 * np.array([np.cos(a), np.sin(a), 0]),
             color=BLUE, stroke_width=5)
        for a in np.linspace(0, TAU, 8, endpoint=False)
    )
    core = gene(ORIGIN, min(radius * 0.83, 1.65))
    particle = VGroup(shell, ridges, core).move_to(at)
    particle.shell, particle.ridges, particle.core = shell, ridges, core
    return particle


def capsid_halves(at, radius):
    halves = VGroup()
    for start in (PI / 2, 3 * PI / 2):
        half = Arc(radius, start_angle=start, angle=PI, arc_center=at, color=BLUE, stroke_width=6)
        half.set_fill(BLUE, opacity=0.24)
        halves.add(half)
    return halves


def host_cell(at, width, height):
    membrane = RoundedRectangle(
        corner_radius=min(0.9, height / 3), width=width, height=height, color=PINK,
        stroke_width=6, fill_color=PINK, fill_opacity=0.22,
    ).move_to(at)
    ribs = VGroup(
        ribosome(np.array(at) + [x * width, y * height, 0], min(1.1, width / 4.5))
        for x, y in ((-0.20, 0.25), (0.21, 0.24), (-0.07, -0.26), (0.26, -0.20))
    )
    host = VGroup(membrane, ribs)
    host.membrane, host.ribs = membrane, ribs
    return host


def arrow(start, end, color=TEXT, width=5):
    return Arrow(start, end, buff=0, color=color, stroke_width=width, tip_length=0.20)


def route(points, color=GOLD, width=4, opacity=1):
    path = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
    return path.set_points_smoothly([np.array([x, y, 0]) for x, y in points])


def material(at, scale=1.0, color=GOLD):
    return Square(0.27, color=color, fill_color=color, fill_opacity=0.9).scale(scale).move_to(at)


def products(at, color=TEXT):
    chain = VGroup(material(ORIGIN, 0.70, color), material(ORIGIN, 0.70, color),
                   material(ORIGIN, 0.70, color))
    return chain.arrange(RIGHT, buff=0.045).move_to(at)


def build_protein(bench, product, distance):
    return Succession(
        AnimationGroup(bench.animate.set_fill(TEXT, opacity=0.48),
                       LaggedStart(*[GrowFromCenter(block) for block in product], lag_ratio=0.36),
                       lag_ratio=0.18),
        product.animate.shift(RIGHT * distance),
    )


def overview():
    cell = bacterium(OVERVIEW_CELL, 5.7, 3.8, "genes")
    particle = virus(OVERVIEW_VIRUS, 1.73)
    return cell, particle


def split_membrane():
    angle = np.linspace(0, PI / 2, 35)
    right = np.column_stack((0.95 + 1.90 * np.cos(angle), 1.90 * np.sin(angle), np.zeros(len(angle))))
    left = right[::-1] * np.array([-1, 1, 1])
    top = np.vstack((right, left))
    return VGroup(
        VMobject(stroke_color=GREEN, stroke_width=6, fill_color=GREEN, fill_opacity=0.27)
        .set_points_as_corners(top * [1, sign, 1] + np.array(OVERVIEW_CELL))
        for sign in (1, -1)
    )


def detailed_cell(at=DETAIL_CELL, stage="working"):
    cell = bacterium(at, DETAIL_WIDTH, DETAIL_HEIGHT, "empty")
    at = np.array(at)
    instructions = Circle(0.50, color=PURPLE, stroke_width=8).stretch(1.42, 0)
    instructions.move_to(at + [-1.65, 0.13, 0])
    # A soft patch marks a region of cytoplasm. It has no bounding stroke.
    region = Ellipse(width=2.54, height=1.68, stroke_width=0,
                     fill_color=PURPLE, fill_opacity=0.17).move_to(instructions)
    cell.instructions = instructions
    cell.region = region
    cell.ribs = VGroup(ribosome(at + offset, scale) for offset, scale in (
        ([0.00, 0.13, 0], 1.20), ([1.70, -0.77, 0], 1.04), ([2.05, 0.86, 0], 0.94),
    ))
    if stage == "working":
        cell.add(region, instructions, cell.ribs)
    return cell


def comparison():
    return bacterium(COMPARE_CELL, 5.05, 3.55), virus(COMPARE_VIRUS, 1.78)


def input_world():
    cell = bacterium(INPUT_CELL, INPUT_WIDTH, INPUT_HEIGHT)
    rails = VGroup(
        arrow([-5.85, y, 0], [-1.38, y, 0], GOLD, width=5) for y in LANE_Y
    ).set_opacity(0.67)
    headings = VGroup(
        label("Energy", -4.76, 2.16, GOLD, 35),
        label("Carbon", -4.76, -1.75, GOLD, 35),
    )
    return cell, rails, headings


def input_names(energy, carbon):
    return VGroup(
        label(energy, -4.76, 1.60, TEXT, 29),
        label(carbon, -4.76, -1.22, TEXT, 29),
    )


def feed_lane(y, style, end=-1.72):
    if style == "light":
        pieces = VGroup(
            RoundedRectangle(corner_radius=0.05, width=0.55, height=0.14, stroke_width=0,
                             fill_color=GOLD, fill_opacity=0.95).move_to([x, y + offset, 0])
            for x in (-6.05, -5.38, -4.71) for offset in (-0.14, 0.14)
        )
    else:
        pieces = VGroup()
        for index, x in enumerate((-6.05, -5.38, -4.71)):
            block = material([x, y, 0], 1.85 if index != 1 else 1.64)
            if style == "chemical":
                block.rotate(PI / 4)
            pieces.add(block)
    span = pieces.get_right()[0]
    return Succession(
        FadeIn(pieces, run_time=0.24),
        pieces.animate(run_time=2.75, rate_func=linear).shift(RIGHT * (end - span)),
        FadeOut(pieces, run_time=0.32),
    )


def spring_bank():
    points = [(-6.4, 2.67), (-4.6, 2.49), (-2.8, 2.66), (-0.25, 2.57),
              (2.8, 2.69), (6.4, 2.51)]
    rim = route(points, SPRING, width=4)
    basin = rim.copy().set_stroke(width=0)
    basin.add_line_to(np.array([6.4, -1.98, 0]))
    basin.add_line_to(np.array([-6.4, -1.98, 0]))
    basin.close_path()
    basin.set_fill(SPRING, opacity=0.35)
    return VGroup(basin, rim).set_z_index(-2)


def spring_world():
    cell, rails, headings = input_world()
    return VGroup(spring_bank(), cell, rails, headings)


def input_highlights():
    return VGroup(
        RoundedRectangle(corner_radius=0.16, width=4.47, height=0.39, stroke_width=0,
                         fill_color=GOLD, fill_opacity=0.38).move_to([-3.62, y, 0])
        for y in LANE_Y
    ).set_z_index(-1)


def predict_card():
    return question_card(QUESTION, OPTIONS, y=-3.52, size=34, chip_size=30)


def flagellum(root, angle):
    # Orthographic projection of a rotating helix. Its axis stays fixed at the pole.
    t = np.linspace(0, 1, 125)
    amplitude = 0.30 * np.minimum(t * 7, 1) * (1 - 0.38 * t)
    points = [root + [1.67 * u, a * np.sin(TAU * 2.35 * u + angle), 0]
              for u, a in zip(t, amplitude)]
    return VMobject(stroke_color=GREEN, stroke_width=6).set_points_smoothly(points)


def size_example(at, length_nm, kind):
    # At the small end of the lesson's typical ranges, 1 µm maps to four scene units.
    width = 0.004 * length_nm
    if kind == "cell":
        return bacterium(at, width, 1.0 if length_nm == 1000 else 1.52, "empty")
    radius = width / 2 if kind == "virus" else 0.72
    particle = virus(at, radius)
    if kind == "giant":
        # The entire cartoon represents measured length, not the shape of a named species.
        particle.stretch_to_fit_width(width)
    else:
        particle.scale_to_fit_width(width)
    return particle


class S01Hook(SpokenScene):
    def construct(self):
        cell, particle = overview()
        question = question_card("Same genes, different lives?", y=-2.95, size=44)
        self.at("The first film")
        self.add(cell, particle)
        self.play(
            FadeIn(question), cell.membrane.animate.set_stroke(width=8).set_fill(GREEN, opacity=0.35),
            run_time=0.96,
        )
        left = label("Bacterium", -3.45, 2.55, GREEN, 37)
        right = label("Virus", 3.25, 2.55, BLUE, 37)
        self.at("classified bacteria", lead=0.0)
        self.play(FadeIn(left), FadeIn(right), run_time=0.65)
        self.at("by what they")
        self.play(cell.membrane.animate.set_stroke(width=6).set_fill(GREEN, opacity=0.27), run_time=1.25)
        self.at("both carry genes")
        self.play(Indicate(cell.instructions, color=PURPLE), Indicate(particle.core, color=PURPLE),
                  run_time=1.35)
        self.at("bacterium grow")
        self.play(cell.membrane.animate.stretch(1.09, 0).set_fill(GREEN, opacity=0.32),
                  run_time=1.65)
        self.at("Open them")
        self.play(FadeOut(left), FadeOut(right), FadeOut(question),
                  cell.membrane.animate.stretch(1 / 1.09, 0).set_fill(GREEN, opacity=0.27),
                  run_time=1.20)
        self.finish()


class S02Title(TitleCard):
    TITLE = "Parts Reveal the Difference"
    LESSON = "Living or Not? Viruses and Bacteria"

    def construct(self):
        cell, particle = overview()
        membrane, shell = split_membrane(), capsid_halves(OVERVIEW_VIRUS, 1.73)
        self.add(membrane, cell.instructions, shell, particle.ridges, particle.core)
        title = fit_text(self.TITLE, max_w=11.5, size=52, min_size=32, font=TITLE_FONT)
        title.move_to([0, 2.89, 0])
        lesson = label(self.LESSON.upper(), 0, -2.92, TEAL, 28)
        rule = Line([-1.15, 2.46, 0], [1.15, 2.46, 0], color=GOLD, stroke_width=4)
        self.play(
            FadeIn(title), GrowFromCenter(rule), FadeIn(lesson), FadeOut(particle.ridges),
            membrane[0].animate.shift(UP * 0.15), membrane[1].animate.shift(DOWN * 0.15),
            shell[0].animate.shift(LEFT * 0.19), shell[1].animate.shift(RIGHT * 0.19),
            run_time=1.73,
        )
        self.wait(0.27)


class S03BacteriumParts(SpokenScene):
    def construct(self):
        cell, particle = overview()
        membrane, shell = split_membrane(), capsid_halves(OVERVIEW_VIRUS, 1.73)
        membrane[0].shift(UP * 0.15)
        membrane[1].shift(DOWN * 0.15)
        shell[0].shift(LEFT * 0.19)
        shell[1].shift(RIGHT * 0.19)
        detail = detailed_cell(stage="empty")
        self.add(membrane, cell.instructions, shell, particle.core)
        self.at("Start with the bacterium")
        self.play(membrane[0].animate.shift(DOWN * 0.15), membrane[1].animate.shift(UP * 0.15),
                  FadeOut(shell), FadeOut(particle.core), run_time=0.42)
        self.remove(membrane)
        self.add(cell.membrane, cell.instructions)
        self.play(ReplacementTransform(cell.membrane, detail.membrane),
                  FadeOut(cell.instructions), run_time=1.05)
        schematic = scope_tag("schematic", 28, TEXT)
        part = label("Prokaryotic cell", 0.65, 3.03, GREEN, 38)
        self.at("a prokaryotic cell")
        self.play(FadeIn(part), FadeIn(schematic), run_time=0.65)

        membrane = label("Cell membrane", 0.65, 3.03, GREEN, 38)
        y = DETAIL_CELL[1]
        x = detail.membrane.get_left()[0]
        gate = VGroup(
            Line([x, y + 0.27, 0], [x + 0.25, y + 0.27, 0], color=GREEN, stroke_width=8),
            Line([x, y - 0.27, 0], [x + 0.25, y - 0.27, 0], color=GREEN, stroke_width=8),
        )
        opening = Line([x, y - 0.21, 0], [x, y + 0.21, 0], color=BG, stroke_width=9)
        self.at("Its membrane controls")
        self.play(swap(part, membrane), FadeIn(opening), FadeIn(gate),
                  detail.membrane.animate.set_stroke(width=9), run_time=0.80)
        incoming = material([x - 1.47, y, 0])
        outgoing = material([x + 1.50, y, 0])
        self.at("what enters and leaves")
        self.play(Succession(
            FadeIn(incoming, run_time=0.24),
            incoming.animate(run_time=0.83).shift(RIGHT * 3.08),
            FadeOut(incoming, run_time=0.23),
            FadeIn(outgoing, run_time=0.20),
            outgoing.animate(run_time=0.90).shift(LEFT * 2.94),
        ))
        self.at("Cytoplasm fills")
        interior = label("Cytoplasm", 0.65, 3.03, TEXT, 38)
        self.play(swap(membrane, interior), FadeOut(gate), FadeOut(opening), FadeOut(outgoing),
                  detail.membrane.animate.set_fill(GREEN, opacity=0.38), run_time=1.45)

        rib_label = label("Ribosomes", 0.65, 3.03, TEXT, 38)
        workbench = detail.ribs[0]
        protein = products([1.15, 0.28, 0])
        self.at("Ribosomes build proteins", lead=0.65)
        self.play(LaggedStart(*[FadeIn(rib, shift=RIGHT * 0.38) for rib in detail.ribs], lag_ratio=0.18),
                  swap(interior, rib_label), run_time=0.86)
        self.at("build proteins")
        self.play(Create(detail.instructions), workbench.animate.shift(LEFT * 0.25), run_time=0.92)
        self.at("from instructions in DNA")
        self.play(build_protein(workbench, protein, 0.45), run_time=1.83)
        self.at("That DNA sits")
        nucleoid = label("Nucleoid", 0.65, 3.03, PURPLE, 38)
        # Keep the soft region above the membrane's fill and below the DNA.
        self.add(detail.region.set_z_index(1))
        detail.instructions.set_z_index(2)
        detail.region.set_fill(opacity=0)
        self.play(detail.region.animate.set_fill(opacity=0.23), swap(rib_label, nucleoid),
                  FadeOut(protein), workbench.animate.shift(RIGHT * 0.25),
                  run_time=1.46)
        self.at("a region without")
        note = label("No membrane around the DNA", 0.65, -2.89, TEXT, 32)
        self.play(FadeIn(note), detail.membrane.animate.set_stroke(width=6).set_fill(GREEN, opacity=0.27),
                  detail.region.animate.set_fill(opacity=0.17), workbench.animate.set_fill(opacity=0.20),
                  run_time=1.25)
        self.finish()


class S04MoreParts(SpokenScene):
    def construct(self):
        cell = detailed_cell()
        self.add(cell, scope_tag("schematic", 28, TEXT))
        wall = capsule(DETAIL_CELL, DETAIL_WIDTH + 0.24, DETAIL_HEIGHT + 0.24, WALL, stroke=7)
        wall_label = label("Cell wall · often", 0.65, 3.17, WALL, 38)
        self.at("Many bacteria")
        self.play(Create(wall), run_time=1.5)
        self.at("a cell wall")
        self.play(FadeIn(wall_label), run_time=0.55)
        self.at("helps prevent bursting")
        water = VGroup(
            arrow([x, -3.22, 0], [x, -2.51, 0], TEXT)
            for x in (-2.46, -0.9, 0.65, 2.20, 3.76)
        )
        water_label = label("Water", -4.88, -3.16, TEXT, 29)
        self.play(LaggedStart(*[GrowArrow(a) for a in water], lag_ratio=0.19),
                  FadeIn(water_label), run_time=2.15)
        self.play(wall.animate.set_stroke(width=10), run_time=0.65)

        outer = capsule(DETAIL_CELL, DETAIL_WIDTH + 0.63, DETAIL_HEIGHT + 0.63, GREEN, fill=0.10, stroke=4)
        self.at("Some have a capsule")
        self.add(outer.set_z_index(-1).set_opacity(0))
        self.play(outer.animate.set_stroke(opacity=0.72).set_fill(opacity=0.12),
                  FadeOut(water), FadeOut(water_label), run_time=0.9)
        capsule_label = label("Capsule · sometimes", 0.65, 3.24, TEXT, 38)
        self.play(swap(wall_label, capsule_label), run_time=0.75)
        self.at("Some have flagella")
        compact = detailed_cell((-1.27, 0.15, 0))
        compact.scale(0.78, about_point=[-1.27, 0.15, 0])
        end = compact.membrane.get_right()
        tail = flagellum(end, 0)
        self.play(FadeOut(outer), FadeOut(wall), FadeOut(capsule_label),
                  ReplacementTransform(cell, compact), run_time=0.87)
        self.play(Create(tail), run_time=0.42)
        flag_label = label("Flagellum · sometimes", 0, 3.04, GREEN, 38)
        self.at("spin to push them", lead=0.17)
        start = compact.get_center().copy()
        turn = ValueTracker(0)
        tail.add_updater(lambda mob: mob.become(flagellum(compact.membrane.get_right(), turn.get_value())))
        field = VGroup(*[
            route([(x, y), (x + 0.44, y + 0.08), (x + 0.89, y)], SPRING, width=3)
            for y in (-2.26, 2.42) for x in (-5.76, -3.04, -0.32, 2.40, 5.12)
        ])
        self.play(FadeIn(flag_label), FadeIn(field),
                  turn.animate(rate_func=linear).set_value(TAU * 4),
                  compact.animate(rate_func=linear).move_to(start + LEFT * 1.22), run_time=2.38)
        tail.clear_updaters()
        self.at("These parts vary")
        cell, _ = comparison()
        cell.shift(RIGHT * 0.32)
        self.play(FadeOut(tail), FadeOut(field), FadeOut(flag_label), ReplacementTransform(compact, cell),
                  run_time=1.46)
        self.at("the working cell remains")
        self.play(Indicate(cell.ribs, color=TEXT, scale_factor=1.08), run_time=1.35)
        self.finish()


class S05VirusParts(SpokenScene):
    def construct(self):
        cell, particle = comparison()
        schematic = scope_tag("schematic", 28, TEXT)
        cell.shift(RIGHT * 0.32)
        self.add(cell, schematic)
        small = virus((4.32, 0.15, 0), 0.91)
        self.at("Now open the virus")
        self.play(FadeIn(small), run_time=0.55)
        self.play(ReplacementTransform(small, particle), cell.animate.shift(LEFT * 0.32), run_time=1.45)
        center = np.array(COMPARE_VIRUS)
        halves = capsid_halves(center, 1.78)
        self.at("Its DNA or RNA", lead=0.42)
        self.remove(particle.shell)
        halves.set_z_index(-1)
        self.add(halves)
        self.play(halves[0].animate.shift(LEFT * 0.47), halves[1].animate.shift(RIGHT * 0.47),
                  FadeOut(particle.ridges), run_time=1.40)
        core_label = label("DNA or RNA", center[0], 0.85, PURPLE, 32)
        self.play(FadeIn(core_label), run_time=0.58)
        self.at("a protein capsid")
        capsid_label = label("Protein capsid", center[0], 2.68, BLUE, 38)
        self.play(FadeIn(capsid_label), Indicate(halves, color=BLUE, scale_factor=1.06), run_time=1.42)
        self.at("Some viruses add")
        envelope = Circle(2.46, stroke_color=PINK, stroke_width=5, fill_color=PINK, fill_opacity=0.045)
        envelope.move_to(center).set_z_index(-1)
        self.play(FadeOut(capsid_label), run_time=0.27)
        self.play(Create(envelope), run_time=0.99)
        envelope_label = label("Envelope · some viruses", center[0], 2.99, PINK, 32)
        self.at("lipid envelope")
        self.play(FadeIn(envelope_label), run_time=0.65)

        self.at("There is no cytoplasm")
        no_cytoplasm = label("No cytoplasm", center[0], 1.03, TEXT, 30)
        self.play(FadeOut(envelope), FadeOut(envelope_label), swap(core_label, no_cytoplasm),
                  halves[0].animate.shift(LEFT * 0.15), halves[1].animate.shift(RIGHT * 0.15), run_time=1.35)
        self.at("no ribosome workbench")
        no_ribs = label("No ribosomes", center[0], -0.91, TEXT, 30)
        self.play(FadeIn(no_ribs), halves[0].animate.shift(LEFT * 0.18),
                  halves[1].animate.shift(RIGHT * 0.18), run_time=1.18)
        self.at("A host cell must build")
        closing = virus(COMPARE_VIRUS, 1.78)
        note = caption("The host builds viral proteins", size=35, color=PINK)
        self.play(FadeOut(no_cytoplasm), FadeOut(no_ribs), run_time=0.49)
        self.play(halves[0].animate.shift(RIGHT * 0.80), halves[1].animate.shift(LEFT * 0.80),
                  FadeIn(note), run_time=1.17)
        self.remove(halves)
        self.add(closing.shell.set_z_index(-1))
        self.play(FadeIn(closing.ridges), run_time=0.31)
        self.finish()


class S06SharedGenes(SpokenScene):
    def construct(self):
        cell, particle = comparison()
        self.add(cell, particle)
        self.at("Genes are the shared")
        left = gene((-5.20, 0.31, 0), 1.18)
        right = gene((2.75, 0.31, 0), 1.18)
        self.play(ReplacementTransform(cell.instructions, left), ReplacementTransform(particle.core, right),
                  run_time=1.28)
        shared = label("Shared part · genes", -0.6, 2.96, PURPLE, 38)
        self.play(FadeIn(shared), run_time=0.7)
        self.at("both are cells")
        self.play(Indicate(cell.membrane, color=GREEN, scale_factor=1.03), run_time=1.14)
        self.at("The bacterium reads")
        bench = cell.ribs[0]
        track = arrow(left.get_right() + RIGHT * 0.10, [-4.02, 0.31, 0], PURPLE)
        protein = products([-3.03, 0.02, 0])
        self.play(FadeOut(shared), GrowArrow(track), bench.animate.move_to([-3.49, 0.31, 0]),
                  run_time=1.12)
        self.at("its own ribosomes")
        owned = label("Own ribosomes", -3.9, 2.53, TEXT, 34)
        self.play(build_protein(bench, protein, 0.42), FadeIn(owned), run_time=1.83)
        self.at("Viral genes can be read")
        host = host_cell((1.73, -2.35, 0), 4.6, 2.45)
        host.ribs[0].shift(LEFT * 0.60 + DOWN * 0.35)
        host.ribs[1].shift(RIGHT * 0.33)
        entry = np.array([2.75, -0.38, 0])
        destination = np.array([1.55, -1.76, 0])
        path = DashedLine(entry, destination + UP * (right.height / 2 + 0.08),
                          dash_length=0.15, color=PURPLE, stroke_width=5)
        path.add_tip(tip_length=0.20)
        stop = Line([2.51, -0.35, 0], [2.99, -0.35, 0], color=BLUE, stroke_width=6)
        lift = UP * 0.72
        self.play(particle.shell.animate.shift(lift), particle.ridges.animate.shift(lift),
                  right.animate.shift(lift), FadeOut(protein), run_time=0.64)
        first = arrow(right.get_bottom() + DOWN * 0.10, [2.75, -0.26, 0], PURPLE)
        self.play(GrowArrow(first), Create(stop), FadeIn(host), run_time=1.03)
        self.at("after they reach")
        host_label = label("Suitable host", 5.47, -2.61, PINK, 32)
        self.play(Create(path), FadeOut(stop), FadeIn(host_label), run_time=0.86)
        copy = right.copy()
        transfer = VMobject().set_points_as_corners([right.get_center(), entry, destination])
        self.play(MoveAlongPath(copy, transfer), run_time=1.25)
        self.finish()


class S07EnergyCarbon(SpokenScene):
    def construct(self):
        cell, rails, headings = input_world()
        self.add(cell)
        self.at("A working cell")
        self.play(Indicate(cell.ribs, color=TEXT, scale_factor=1.06), run_time=1.12)
        self.at("needs energy and carbon")
        self.play(LaggedStart(GrowArrow(rails[0]), GrowArrow(rails[1]), lag_ratio=0.30), run_time=1.75)
        bench = cell.ribs[0]
        self.at("Energy powers the work")
        self.play(FadeIn(headings[0]), feed_lane(LANE_Y[0], "compound"),
                  bench[0].animate.set_fill(opacity=0.40), run_time=2.65)
        self.at("Carbon supplies material")
        new_part = products([1.08, -0.42, 0])
        self.play(FadeIn(headings[1]), feed_lane(LANE_Y[1], "compound"), run_time=1.87)
        self.play(LaggedStart(*[GrowFromCenter(block) for block in new_part], lag_ratio=0.32),
                  run_time=0.89)
        top = label("Three common patterns", 0.16, 3.15, TEXT, 40)
        branches = VGroup(*[
            route([(-6.12, y + delta), (-4.7, y + delta), (-3.76, y + delta * 0.68),
                   (-2.96, y)], GOLD, opacity=0.75)
            for y in LANE_Y for delta in (-0.39, 0, 0.39)
        ])
        self.at("For a useful first model")
        self.play(FadeOut(rails), FadeOut(new_part), bench[0].animate.set_fill(opacity=0.20),
                  LaggedStart(*[Create(branch) for branch in branches], lag_ratio=0.28),
                  run_time=2.45)
        self.at("common patterns")
        self.play(FadeIn(top), run_time=0.78)
        self.at("where those inputs")
        self.play(FadeOut(branches), FadeIn(rails), run_time=1.50)
        self.finish()


class S08Patterns(SpokenScene):
    def construct(self):
        cell, rails, headings = input_world()
        self.add(cell, rails, headings)
        kinds = [label(name, 0.16, 3.15, TEXT, 43)
                 for name in ("Heterotroph", "Photoautotroph", "Chemoautotroph")]
        food = input_names("Carbon compounds", "Carbon compounds")
        light = input_names("Light", "Carbon dioxide")
        chemicals = input_names("Sulfur compounds", "Carbon dioxide")
        self.at("Heterotrophs take")
        self.play(FadeIn(kinds[0]), run_time=0.68)
        self.at("carbon compounds")
        self.play(FadeIn(food[0]), FadeIn(food[1]),
                  feed_lane(LANE_Y[0], "compound"), feed_lane(LANE_Y[1], "compound"))
        self.at("Phototrophs use")
        self.play(FadeOut(food), swap(kinds[0], kinds[1]), run_time=0.75)
        self.at("light for energy")
        self.play(FadeIn(light[0]), feed_lane(LANE_Y[0], "light"), run_time=1.44)
        self.at("carbon dioxide for carbon", lead=0.17)
        self.play(FadeIn(light[1]), feed_lane(LANE_Y[1], "compound"), run_time=1.85)
        self.at("Chemoautotrophs use")
        self.play(FadeOut(light[0]), swap(kinds[1], kinds[2]), run_time=0.78)
        self.at("chemicals for energy and")
        self.play(LaggedStart(
            AnimationGroup(FadeIn(chemicals[0]), feed_lane(LANE_Y[0], "chemical"), run_time=2.30),
            feed_lane(LANE_Y[1], "compound"),
            lag_ratio=0.74, run_time=3.72,
        ))
        self.finish()


class S09Predict(SpokenScene):
    def construct(self):
        spring = spring_world()
        inputs = input_names("Sulfur compounds", "Carbon dioxide")
        header = label("PREDICT", 0.16, 3.17, GOLD, 44)
        prompt = predict_card()
        self.add(*spring[1:], inputs)
        self.at("Predict the pattern")
        self.play(Create(spring[0]), FadeIn(header), run_time=1.61)
        self.at("The bacterium uses")
        self.play(feed_lane(LANE_Y[0], "chemical"), run_time=2.92)
        self.at("carbon dioxide for carbon")
        self.play(feed_lane(LANE_Y[1], "compound"), run_time=2.31)
        self.at("Which name fits")
        self.play(FadeIn(prompt.question), run_time=0.66)
        self.at("and which input")
        self.play(LaggedStart(*[FadeIn(chip, shift=UP * 0.19) for chip in prompt.chips[:2]],
                              lag_ratio=0.76), run_time=1.60)
        self.wait(0.58)
        self.play(FadeIn(prompt.chips[2], shift=UP * 0.19), FadeIn(input_highlights()), run_time=0.27)
        self.finish()


class S10Pause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(spring_world(), input_names("Sulfur compounds", "Carbon dioxide"), input_highlights(),
                 label("PREDICT", 0.16, 3.17, GOLD, 44), predict_card())
        self.wait(4.5)


class S11Reveal(SpokenScene):
    def construct(self):
        spring = spring_world()
        inputs = input_names("Sulfur compounds", "Carbon dioxide")
        prompt = predict_card()
        prediction = label("PREDICT", 0.16, 3.17, GOLD, 44)
        highlights = input_highlights()
        self.add(spring, inputs, highlights, prompt, prediction)
        answer = label("Chemoautotroph", 0.16, 3.17, GOLD, 44)
        self.at("Chemo autotrope fits")
        self.play(FadeOut(prompt), FadeOut(highlights), swap(prediction, answer), run_time=1.04)
        self.play(Indicate(answer, color=GOLD, scale_factor=1.06), run_time=1.25)

        chemo = label("CHEMO", 0.45, 1.13, GOLD, 38)
        auto = label("AUTOTROPH", 0.45, -0.93, GOLD, 38)
        self.at("Chemical energy selects chemo")
        self.play(FadeOut(answer), run_time=0.30)
        self.play(FadeIn(chemo), feed_lane(LANE_Y[0], "chemical"), run_time=1.60)
        self.at("and carbon dioxide")
        self.play(FadeIn(auto), feed_lane(LANE_Y[1], "compound"), run_time=2.82)

        self.at("The model is a simplification")
        note = label("Useful simplification", 0.16, 3.17, TEXT, 39)
        rails = spring[2]
        new_y = (1.05, -1.10)
        separated_carbon = arrow([-5.85, new_y[1], 0], [-1.38, new_y[1], 0], GOLD, width=6)
        headings = spring[3]
        self.play(FadeOut(chemo), FadeOut(auto), FadeOut(inputs), FadeOut(spring[0]), run_time=0.60)
        self.play(FadeIn(note), run_time=0.72)
        self.at("Energy source and carbon source")
        energy = label("Energy source", -4.74, 2.16, GOLD, 32)
        carbon = label("Carbon source", -4.74, -2.20, GOLD, 32)
        self.play(Uncreate(rails[1]), rails[0].animate.set_stroke(width=6, opacity=1),
                  swap(headings[0], energy), swap(headings[1], carbon), run_time=1.03)
        self.play(GrowArrow(separated_carbon), run_time=1.54)
        self.at("a few bacteria mix")
        crossed = VGroup(
            route([(-5.55, new_y[0]), (-4.07, 0.76), (-3.16, -0.59), (-1.56, new_y[1])],
                  GOLD, width=5, opacity=0.58),
            route([(-5.55, new_y[1]), (-4.07, -0.58), (-3.16, 0.73), (-1.56, new_y[0])],
                  GOLD, width=5, opacity=0.58),
        )
        self.play(LaggedStart(*[Create(branch) for branch in crossed], lag_ratio=0.22), run_time=2.03)
        self.finish()


class S12Dependence(SpokenScene):
    def construct(self):
        host = host_cell((1.60, 0.12, 0), 8.45, 5.02)
        host.ribs[2].shift(DOWN * 0.25)
        cell = bacterium((-4.58, 1.24, 0), 3.39, 1.79)
        bacterium_label = label("Dependent cell", -2.86, 3.05, GREEN, 36)
        host_label = label("Host cell", 3.45, 3.05, PINK, 36)
        self.at("Dependence alone")
        self.add(cell)
        self.play(FadeIn(host), run_time=1.82)
        self.play(FadeIn(host_label), Indicate(cell.membrane, color=GREEN, scale_factor=1.04), run_time=1.23)
        self.at("Some bacteria grow")
        self.play(cell.animate.move_to([-0.45, -0.05, 0]), run_time=2.42)
        self.play(FadeIn(bacterium_label), run_time=0.48)
        self.at("yet keep ribosomes")
        bench = cell.ribs[2]
        protein = products([0.29, 0.64, 0]).scale(0.60)
        self.play(Indicate(bench, color=TEXT, scale_factor=1.10), run_time=0.75)
        self.play(build_protein(bench, protein, 0.22), run_time=1.61)
        self.at("Viruses remain different")
        particle = virus((-4.87, -1.11, 0), 1.16)
        virus_label = label("Noncellular virus", -4.66, -2.83, BLUE, 34)
        self.play(FadeIn(particle), FadeOut(protein), run_time=0.88)
        self.play(FadeIn(virus_label), run_time=0.58)
        self.at("they are not cells")
        destination = host.ribs[2].get_left() + LEFT * 0.73 + DOWN * 0.09
        incoming = particle.core.copy()
        path = DashedLine([-3.43, -1.11, 0], destination + LEFT * (incoming.width / 2 + 0.08),
                          dash_length=0.16, color=PURPLE, stroke_width=5)
        self.play(Create(path), run_time=0.63)
        self.play(incoming.animate.move_to(destination), run_time=1.23)
        self.at("ribosomes of their own")
        self.play(Indicate(host.ribs[2], color=TEXT, scale_factor=1.13), run_time=0.91)
        self.finish()


class S13Size(SpokenScene):
    def construct(self):
        test = label("Size test", 0, 3.08, GOLD, 43)
        track = arrow([-5.93, -2.25, 0], [5.93, -2.25, 0], TEXT, width=4)
        smaller = label("Shorter", -4.98, -2.84, TEXT, 30)
        larger = label("Longer", 4.98, -2.84, TEXT, 30)
        scope = scope_tag("schematic", 28, TEXT)
        typical = size_example((0.3, 0.57, 0), 2000, "cell").stretch(1.25, 1)
        usual = size_example((0.3, -1.10, 0), 200, "virus")
        self.at("Size does not decide")
        self.add(typical, usual)
        self.play(GrowArrow(track), FadeIn(test), run_time=1.39)
        self.play(FadeIn(smaller), FadeIn(larger), FadeIn(scope), run_time=0.78)
        self.at("Most viruses are smaller")
        self.play(usual.animate.move_to([-4.53, -1.1, 0]), typical.animate.shift(RIGHT * 1.35), run_time=1.62)
        usual_label = label("Typical virus", -4.53, -0.38, BLUE, 31)
        typical_label = label("Typical bacterium", 1.65, 1.88, GREEN, 32)
        self.play(FadeIn(usual_label), FadeIn(typical_label), run_time=0.77)

        self.at("some giant viruses")
        small = size_example((0.42, 0.57, 0), 1000, "cell")
        giant = size_example((-2.83, -1.02, 0), 1200, "giant")
        self.play(FadeOut(typical_label), FadeOut(usual_label), run_time=0.28)
        self.play(ReplacementTransform(typical, small), ReplacementTransform(usual, giant), run_time=1.23)
        self.at("longer than small bacteria")
        # Common left edge makes the length comparison legible as the blue tip passes the green.
        self.play(giant.animate.align_to(small, LEFT), run_time=1.35)
        giant_label = label("Giant virus", 4.85, -1.02, BLUE, 32)
        small_label = label("Small bacterium", 0.42, 1.49, GREEN, 32)
        self.play(FadeIn(giant_label), FadeIn(small_label), run_time=0.55)
        self.at("that shortcut breaks")
        split = VGroup(label("Size", -0.96, 3.08, GREY, 43), label("test", 0.95, 3.08, GREY, 43))
        self.play(swap(test, split), run_time=0.77)
        self.play(split[0].animate.shift(LEFT * 0.25).rotate(0.15),
                  split[1].animate.shift(RIGHT * 0.25).rotate(-0.15), run_time=0.65)
        self.at("Parts in work matter")
        cell, particle = overview()
        self.play(FadeOut(split), FadeOut(track), FadeOut(smaller), FadeOut(larger), FadeOut(scope),
                  FadeOut(giant_label), FadeOut(small_label), run_time=0.30)
        self.play(ReplacementTransform(small, cell), ReplacementTransform(giant, particle),
                  run_time=1.34)
        self.play(FadeIn(caption("Parts + work", size=38, color=GOLD)), run_time=0.7)
        self.finish()


class S14Rule(SpokenScene):
    def construct(self):
        cell, particle = overview()
        parts = caption("Parts + work", size=38, color=GOLD)
        self.add(cell, particle, parts)
        working = bacterium(OVERVIEW_CELL, 5.7, 3.8)
        self.at("The comparison now")
        self.play(FadeIn(working.ribs), FadeOut(parts),
                  cell.membrane.animate.set_fill(GREEN, opacity=0.36), run_time=1.46)
        self.at("Bacterial parts let")
        building = products([-2.35, 0.38, 0])
        bench = working.ribs[0]
        incoming = VGroup(material([-6.47, y, 0], 1.81) for y in (-1.16, -0.60, 0.88))
        self.play(FadeIn(incoming), run_time=0.37)
        self.at("obtain inputs")
        self.play(incoming.animate.shift(RIGHT * 1.67), run_time=1.35)
        self.at("build proteins")
        self.play(build_protein(bench, building, 0.42), FadeOut(incoming), run_time=1.69)

        self.at("Viral parts carry genes")
        host = host_cell((5.05, 0.49, 0), 3.25, 4.32)
        self.play(particle.animate.scale(0.64).move_to([0.80, 0.3, 0]), FadeOut(building), run_time=1.08)
        self.at("between hosts")
        self.play(FadeIn(host), particle.animate.move_to([1.85, 0.30, 0]), run_time=1.48)

        verdict = caption("Parts explain the difference", size=39, color=GOLD, y=-2.97).shift(RIGHT * 0.9)
        green_arrow = arrow([-3.45, -1.93, 0], [-1.58, -2.53, 0], GREEN)
        blue_arrow = arrow(particle.shell.get_bottom() + RIGHT * 0.29 + DOWN * 0.20,
                           [1.58, -2.53, 0], BLUE)
        living = label("Living cell", -3.45, 2.65, GREEN, 36)
        nonliving = label("Noncellular · nonliving", 2.0, 3.18, BLUE, 34)
        self.at("Bacteria are living cells")
        self.play(FadeIn(living), GrowArrow(green_arrow), run_time=1.58)
        self.at("Viruses are not cells")
        self.play(FadeIn(nonliving), GrowArrow(blue_arrow), run_time=1.05)
        self.at("are classed")
        self.play(FadeIn(verdict), run_time=1.03)
        self.finish()


class S15End(EndCard):
    LINE = "Bacteria are living cells; viruses are not cells and are classed nonliving."
