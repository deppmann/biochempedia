"""Word-synced schematics for How Long-Read DNA Sequencing Works.

Blue is DNA, yellow is the read in focus, and green is a supported match.
Red marks read errors, orange marks variants, and purple marks the paternal
allele. PacBio flashes use the reference palette.
"""
from bp_parts import *
from bp_style import EndCard

TITLE = "How Long-Read DNA Sequencing Works"
LESSON = "Sequencing and Genomes"
SURFACE = "#233644"
TILE_BLUE = "#205368"
TILE_REPEAT = "#31677E"
TILE_FOCUS = "#64512A"
TILE_GREEN = "#335742"
TILE_RED = "#783B41"
TILE_VARIANT = "#955A25"
VARIANT = "#F3AE53"
TILE_PATERNAL = "#7151A0"
INSTRUMENT = "#466579"
BASE_COLORS = {"A": TEAL, "C": BLUE, "G": YELLOW, "T": "#F29E4C"}

GENOME = "TTGCAGATCTGCAGTACGT"
STEP = 0.62
TRACK_Y = 1.18
SHORT_Y, LONG_Y = -0.40, -1.90
QUESTION = "Which read places the repeat?"


def point(x, y):
    return np.array([x, y, 0.0])


def plate(w, h, x, y, fill, *, opacity=1.0, edge=None):
    return RoundedRectangle(
        width=w, height=h, corner_radius=min(0.16, h / 3),
        fill_color=fill, fill_opacity=opacity, stroke_color=edge or fill,
        stroke_width=2.5 if edge else 0,
    ).move_to(point(x, y))


def workbench():
    return VGroup(
        plate(12.55, 5.63, 0, -0.26, SURFACE).set_z_index(-5),
        scope_tag(size=28, color=TEXT),
    )


def label(text, x=0, y=3.19, size=36, color=TEXT, max_w=11.5):
    return fit_text(text, max_w=max_w, size=size, min_size=28).move_to(point(x, y))


def tile(base, x, y, step=STEP, h=0.72, fill=TILE_BLUE):
    return VGroup(
        plate(step - 0.065, h, x, y, fill),
        M(base, 31, TEXT, weight=BOLD).move_to(point(x, y)).set_z_index(3),
    )


def strip(sequence, x, y, step=STEP, h=0.72, fill=TILE_BLUE):
    """x is the centre of the first tile, shared by every read covering that coordinate."""
    return VGroup(*(tile(base, x + i * step, y, step, h, fill)
                    for i, base in enumerate(sequence)))


def locus(i, step=STEP):
    return (i - 9) * step


def read(start, end, y, fill=TILE_FOCUS, sequence=GENOME, step=STEP):
    return strip(sequence[start:end], locus(start, step), y, step, fill=fill)


def track(y=TRACK_Y, sequence=GENOME, missing=(), step=STEP, repeats=((2, 6), (10, 14))):
    bed = plate(19 * step + 0.25, 1.06, 0, y, "#365063")
    slots = VGroup(*(tile(base, locus(i, step), y, step, fill=
                          TILE_REPEAT if any(a <= i < b for a, b in repeats) else TILE_BLUE)
                     if i not in missing else plate(step - 0.065, 0.72, locus(i, step), y, BG)
                     for i, base in enumerate(sequence)))
    return bed, slots


def repeat_labels():
    return VGroup(
        label("Repeat copy", locus(3.5), 2.18, 30, BLUE),
        label("Repeat copy", locus(11.5), 2.18, 30, BLUE),
    )


def opening_frame():
    bed, slots = track()
    letters = read(3, 6, -1.28).move_to(point(0, -1.28))
    edge = plate(2.08, 1.10, 0, -1.28, TILE_FOCUS, edge=YELLOW)
    focus = VGroup(edge, letters)
    return VGroup(bed, slots), focus


def grow_tiles(row, duration, shift=DOWN * 0.22):
    return LaggedStart(*(FadeIn(t, shift=shift) for t in row), lag_ratio=0.22,
                       run_time=duration)


def color_tiles(row, indices, fill):
    return AnimationGroup(*(row[i][0].animate.set_fill(fill) for i in indices))


def prediction_frame():
    bed, tiles = track()
    short = read(11, 14, SHORT_Y)
    long = read(11, 19, LONG_Y)
    return VGroup(bed, tiles), candidate(short), candidate(long)


def candidate(letters, border=False):
    edge = plate(letters.width + 0.24, 1.04, letters.get_x(), letters.get_y(),
                 "#987942", edge=YELLOW if border else None)
    return VGroup(edge, letters)


def prediction_prompt():
    return question_card(QUESTION, y=3.16, size=42, color=YELLOW).move_to(point(0, 3.16))


class S01Hook(SpokenScene, TitleCard):
    TITLE = TITLE
    LESSON = LESSON

    def construct(self):
        genome, focus = opening_frame()
        self.add(workbench(), genome, focus)
        self.at("Which copy")
        self.play(focus.animate.move_to(point(locus(4), -0.91)), run_time=2.5)
        self.at("A read gives")
        self.play(focus.animate.move_to(point(locus(12), -0.91)), run_time=3.2)
        self.at("This read is")
        self.play(focus.animate.move_to(point(locus(4), -0.29)), run_time=2.45)
        self.at("fits equally well")
        copies = repeat_labels()
        self.play(FadeIn(copies), focus.animate.move_to(point(locus(12), -0.29)), run_time=2.0)
        self.play(focus.animate.move_to(point(0, -1.28)), run_time=1.2)
        self.finish()


class S02Title(TitleCard):
    TITLE = TITLE
    LESSON = LESSON

    def construct(self):
        genome, focus = opening_frame()
        title = fit_text(self.TITLE, max_w=11.45, size=57, min_size=36,
                         font=TITLE_FONT).move_to(point(0, 3.20))
        self.add(workbench(), genome, repeat_labels(), focus, title)
        self.play(focus.animate.move_to(point(-1.75, -1.12)), run_time=0.86)
        self.play(focus.animate.move_to(point(0, -1.28)), run_time=1.14)


class S03Assembly(SpokenScene):
    def construct(self):
        genome, focus = opening_frame()
        copies = repeat_labels()
        self.add(workbench(), genome, copies, focus)
        self.at("Assembling a genome")
        left_a, left_b = read(0, 5, -1.24), read(3, 8, -2.52)
        right_a, right_b = read(11, 16, -2.52), read(14, 19, -1.24)
        self.play(FadeIn(left_a, shift=UP * 0.7), FadeIn(right_b, shift=UP * 0.7),
                  focus.animate.shift(UP * 0.64), run_time=0.9)
        self.play(FadeIn(left_b, shift=UP * 0.3), FadeIn(right_a, shift=UP * 0.3), run_time=0.7)
        self.at("fitting reads together")
        self.play(left_b.animate.shift(UP * 0.42), right_a.animate.shift(UP * 0.42), run_time=1.08)
        joined_left, joined_right = read(0, 8, -2.06), read(11, 19, -2.06)
        self.play(*(FadeOut(piece) for piece in (left_a, left_b, right_a, right_b)), run_time=0.25)
        self.play(FadeIn(joined_left), FadeIn(joined_right),
                  focus.animate.move_to(point(locus(4), -0.12)), run_time=1.3)
        self.at("both placements")
        self.play(focus.animate.move_to(point(locus(12), -0.12)), run_time=1.65)
        self.at("the assembly stops")
        gap = label("Assembly gap", locus(9), -2.10, 28, TEXT, max_w=2.2)
        self.play(FadeIn(gap), focus.animate.move_to(point(0, -0.31)), run_time=1.3)
        self.play(FadeOut(copies), focus.animate.shift(UP * 0.14), run_time=0.7)
        self.finish()


# Nanopore: the illustrative current samples are derived from the identities
# of three successive visible bases. They use a dimensionless teaching model.
PORE_X = -3.2
PORE_STEP = 0.50
MOLECULE = "CTAGTACGAGTCCGTACAGTCGTAAGCT"
# These bases contribute to the current trace and stay visible as the call completes.
CALLED_BASES = slice(10, 17)
CURRENT_LEVEL = {"A": 0.23, "C": 0.43, "G": 0.72, "T": 0.95}
TRACE_LIMIT = 10.0


def pore_picture(travel, show_calls=False):
    membrane = VGroup(
        plate(2.03, 0.55, -5.20, 0, INSTRUMENT),
        plate(1.80, 0.55, -1.32, 0, INSTRUMENT),
    )
    protein = VGroup(*(plate(0.86, 1.44, PORE_X + offset, 0, "#427C8D")
                       for offset in (-0.89, 0.89)))
    motor = VGroup(
        plate(1.84, 0.77, PORE_X, 1.22, "#4D887C"),
        plate(0.64, 0.77, PORE_X, 1.22, SURFACE),
    )
    strand = VGroup(*(tile(base, PORE_X, 0, 0.68, 0.43) for base in MOLECULE))
    if show_calls:
        for base in strand[CALLED_BASES]:
            base[0].set_fill(TILE_FOCUS)

    def feed(row):
        for i, base in enumerate(row):
            y = (i - 5 - travel.get_value()) * PORE_STEP
            # Leave room for the whole tile at each edge of the workbench.
            bottom, top = -2.76, 2.24
            fade = np.clip(min(y - bottom, top - y) / 0.25, 0.0, 1.0)
            base.move_to(point(PORE_X, np.clip(y, bottom, top))).set_opacity(fade)
    strand.add_updater(feed, call_updater=True)
    ions = VGroup(*(Dot(radius=0.046, color=TEAL) for _ in range(8)))

    def flow(dots):
        for i, dot in enumerate(dots):
            y = 0.84 - ((0.42 * i + 0.86 * travel.get_value()) % 1.68)
            dot.move_to(point(PORE_X + 0.385 * (-1) ** i, y))
    ions.add_updater(flow, call_updater=True)
    return membrane, protein, motor, strand, ions


def measured_current(position):
    sample = min(int(position), len(MOLECULE) - 7)
    bases = MOLECULE[4 + sample: 7 + sample]
    return sum(CURRENT_LEVEL[base] * weight for base, weight in zip(bases, (0.25, 0.45, 0.30)))


def trace_picture(travel):
    plot = Plot((0.40, 5.68, -0.77, 1.61), (0, TRACE_LIMIT), (0.0, 1.0),
                color="#88A7B8", stroke=2)
    trace = always_redraw(lambda: plot.curve(measured_current, x1=min(TRACE_LIMIT, max(
        0.045, travel.get_value())), color=YELLOW, width=6, n=180))
    title = label("Ion current", 3.03, 2.13, 32)
    return VGroup(plot, trace, title)


def pore_labels():
    return VGroup(
        label("Oxford Nanopore", size=44),
        label("Membrane", -5.16, -0.70, 28, max_w=1.98),
        label("Protein pore", -1.59, -1.13, 28, max_w=2.09),
        label("Motor enzyme", -4.99, 1.88, 28, max_w=2.25),
    )


class S04Nanopore(SpokenScene):
    def construct(self):
        travel = ValueTracker(0)
        membrane, protein, motor, strand, ions = pore_picture(travel)
        head, membrane_lab, pore_lab, motor_lab = pore_labels()
        trace = trace_picture(travel)
        self.add(workbench(), strand)
        self.at("Oxford nanopore")
        self.play(FadeIn(membrane), FadeIn(protein), run_time=0.8)
        self.play(FadeIn(head), run_time=0.56)
        self.at("one DNA strand")
        self.play(travel.animate.set_value(1.4), run_time=2.05, rate_func=linear)
        self.at("protein pore")
        self.play(FadeIn(pore_lab), run_time=0.45)
        self.at("a membrane")
        self.play(FadeIn(membrane_lab), travel.animate.set_value(1.8), run_time=0.82)
        self.at("A motor enzyme")
        self.play(FadeIn(motor), run_time=0.52)
        self.play(FadeIn(motor_lab), travel.animate.set_value(2.25), run_time=0.55)
        self.at("pulls the strand")
        self.play(travel.animate.set_value(3.72), run_time=2.05, rate_func=linear)
        self.at("The ion current")
        self.add(ions, trace)
        self.play(travel.animate.set_value(5.1), run_time=1.25, rate_func=linear)
        self.at("several bases")
        self.play(travel.animate.set_value(7.35), run_time=2.95, rate_func=linear)
        self.finish()


class S05Basecalling(SpokenScene):
    def construct(self):
        travel = ValueTracker(7.35)
        membrane, protein, motor, strand, ions = pore_picture(travel, show_calls=True)
        trace = trace_picture(travel)
        labels = pore_labels()
        self.add(workbench(), membrane, protein, motor, strand, ions, trace, labels)
        self.at("Software turns")
        calls = strip(MOLECULE[CALLED_BASES], 0.61, -1.73, step=0.69, fill=TILE_FOCUS)
        self.play(grow_tiles(calls[:3], 1.6), travel.animate.set_value(8.6), run_time=1.6)
        self.at("into a sequence")
        self.play(grow_tiles(calls[3:], 1.60), travel.animate.set_value(9.65), run_time=1.6)
        self.at("base calling")
        name = label("Basecalling", 2.68, -2.68, 31, YELLOW)
        self.play(FadeIn(name), travel.animate.set_value(10.0), run_time=1.05)

        self.at("These reads commonly")
        self.play(FadeOut(VGroup(membrane, protein, motor, strand, ions, trace, labels, name)),
                  run_time=0.57)
        long = strip(MOLECULE[1:18], -5.16, -0.55, step=0.64, h=1.0, fill=TILE_FOCUS)
        # Keep the called bases visible as the frame widens around them.
        first_call, after_calls = CALLED_BASES.start - 1, CALLED_BASES.stop - 1
        flanks = VGroup(*long[:first_call], *long[after_calls:])
        self.play(Transform(calls, long[first_call:after_calls]), run_time=0.78)
        amount = label("Tens of thousands of bases", 0, 1.16, 42)
        self.play(grow_tiles(flanks, 1.44), FadeIn(amount), run_time=1.44)

        self.at("Ultralong reads")
        # At the wider scale the unlettered parts are the same schematic strip.
        overview = VGroup(
            plate(12.05, 1.32, 0, -0.55, TILE_FOCUS, edge=YELLOW),
            VGroup(*(plate(0.052, 0.73, x, -0.55, "#B49A53")
                     for x in np.linspace(-5.72, 5.72, 59))),
        )
        wider = label("Hundreds of thousands", 0, 1.16, 43, YELLOW)
        self.play(FadeOut(VGroup(calls, *flanks)), FadeOut(amount), run_time=0.33)
        self.play(FadeIn(overview, shift=DOWN * 0.33), FadeIn(wider), run_time=0.86)
        self.play(overview.animate.stretch(0.88, 0), run_time=1.52)
        self.finish()


# PacBio: the same base order is recorded repeatedly. The flash row records the
# base being added to the copy, which is complementary to the template.
COPY = "ACGTC"
TEMPLATE = COPY.translate(str.maketrans("ACGT", "TGCA"))
POL_X = -1.55
TEMPLATE_Y, COPY_Y = -1.38, -2.30
PAC_STEP = 0.65


def pacbio_well():
    walls = VGroup(
        Polygon(point(-5.71, 1.03), point(-5.24, 1.03), point(-4.79, -2.78),
                point(-5.71, -2.78), fill_color=INSTRUMENT, fill_opacity=1, stroke_width=0),
        Polygon(point(1.73, 1.03), point(2.35, 1.03), point(2.35, -2.78),
                point(1.28, -2.78), fill_color=INSTRUMENT, fill_opacity=1, stroke_width=0),
    ).set_z_index(-2)
    floor_y = -2.66
    bottom = plate(6.1, 0.30, -1.76, floor_y - 0.15, "#5B7F8E").set_z_index(-2)
    enzyme = Ellipse(width=2.00, height=1.14, color="#89C6B7", fill_color="#3C776F",
                     fill_opacity=1, stroke_width=0).move_to(point(POL_X + 0.82, floor_y + 0.57))
    camera = plate(1.92, 0.68, POL_X, 1.75, "#527083")
    camera_lens = plate(0.71, 0.22, POL_X, 1.32, "#85ACBD")
    return VGroup(walls, bottom), enzyme, VGroup(camera, camera_lens)


def pacbio_labels():
    return label("Polymerase", -0.70, -0.71, 31), label("Camera", 0.68, 1.75, 30)


def pacbio_rows(incorporated=0):
    start = POL_X
    template = strip(TEMPLATE, start - max(0, incorporated - 1) * PAC_STEP, TEMPLATE_Y, PAC_STEP)
    copy = strip(COPY[:incorporated], start - (incorporated - 1) * PAC_STEP, COPY_Y,
                 PAC_STEP, fill=TILE_FOCUS)
    flashes = VGroup(*(plate(0.52, 0.76, 2.66 + 0.63 * i, 0.43, BASE_COLORS[base])
                      for i, base in enumerate(COPY[:incorporated])))
    return template, copy, flashes


class S06Pacbio(SpokenScene):
    def construct(self):
        well, polymerase, camera = pacbio_well()
        template, _, _ = pacbio_rows()
        head = label("PacBio", size=44)
        enzyme_label, camera_label = pacbio_labels()
        self.add(workbench(), template)
        self.at("PacBio watches")
        self.play(FadeIn(well), run_time=0.75)
        self.play(FadeIn(head), FadeIn(polymerase), run_time=0.8)
        self.at("polymerase at")
        self.play(FadeIn(enzyme_label), run_time=0.65)
        self.at("bottom of a tiny well")
        self.play(FadeIn(camera), run_time=0.95)
        self.at("As it copies")
        copy, recorded = VGroup(), VGroup()
        flash_label = label("Recorded flashes", 3.90, 1.32, 31)
        steps = (1.07, 1.01, 1.02, 0.76, 0.64)
        for i, (base, seconds) in enumerate(zip(COPY, steps)):
            if i == 2:
                self.at("each added base")
            if i == 3:
                self.at("a camera records")
                self.play(FadeIn(camera_label), run_time=0.25)
            new = tile(base, POL_X, COPY_Y, PAC_STEP, fill=TILE_FOCUS)
            shift = [template.animate.shift(LEFT * PAC_STEP)]
            if copy:
                shift.append(copy.animate.shift(LEFT * PAC_STEP))
            if i == 0:
                self.play(FadeIn(new), run_time=seconds * 0.24)
            else:
                self.play(*shift, FadeIn(new), run_time=seconds * 0.24)
            copy.add(new)
            glow = Dot(point(POL_X, COPY_Y + 0.47), radius=0.13, color=BASE_COLORS[base])
            record = plate(0.52, 0.76, 2.66 + 0.63 * i, 0.43, BASE_COLORS[base])
            self.play(FadeIn(glow), run_time=seconds * 0.14)
            self.play(glow.animate.move_to(point(POL_X, 1.12)), run_time=seconds * 0.36)
            animations = [FadeOut(glow), FadeIn(record, shift=LEFT * 0.16)]
            if i == 0:
                animations.append(FadeIn(flash_label))
            self.play(*animations, run_time=seconds * 0.26)
            recorded.add(record)
        self.finish()


def consensus_rows():
    calls = (COPY, COPY[:2] + "A" + COPY[3:], COPY)
    ys = (1.60, 0.50, -0.60)
    rows = VGroup(*(strip(seq, -1.42, y, step=0.81, h=0.70) for seq, y in zip(calls, ys)))
    rows[1][2][0].set_fill(TILE_RED)
    return rows


class S07Hifi(SpokenScene):
    def construct(self):
        well, polymerase, camera = pacbio_well()
        template, copied, flashes = pacbio_rows(5)
        head = label("PacBio", size=44)
        enzyme_label, camera_label = pacbio_labels()
        prior = VGroup(well, camera, copied, flashes, head, camera_label,
                       label("Recorded flashes", 3.90, 1.32, 31), enzyme_label)
        self.add(workbench(), polymerase, prior, template)
        self.at("With a circular template")
        loop = Ellipse(width=2.75, height=1.59, color=BLUE, stroke_width=5).move_to(point(-3.75, 0.98))
        marker = Dot(loop.point_from_proportion(0), radius=0.11, color=YELLOW)
        loop_label = label("Circular template", -3.77, 2.27, 31, BLUE)
        start_mark = plate(0.13, 0.73, -5.67, -0.11, YELLOW)
        second_mark = start_mark.copy().shift(RIGHT * 5 * PAC_STEP)
        twice = strip(TEMPLATE * 2, -5.27, -0.11, PAC_STEP)
        self.play(FadeOut(prior), FadeOut(template), FadeIn(loop),
                  polymerase.animate.move_to(point(-1.95, -0.99)), run_time=0.65)
        self.play(FadeIn(loop_label), FadeIn(twice), FadeIn(start_mark),
                  FadeIn(second_mark), FadeIn(marker), run_time=0.5)
        self.at("the polymerase copies")
        self.play(MoveAlongPath(marker, loop), VGroup(twice, start_mark, second_mark).animate.shift(RIGHT * 1.1),
                  run_time=2.15, rate_func=linear)
        self.at("over and over")
        self.play(MoveAlongPath(marker, loop), VGroup(twice, start_mark, second_mark).animate.shift(RIGHT * 2.85),
                  run_time=1.62, rate_func=linear)

        self.at("Averaging the passes")
        self.play(FadeOut(VGroup(twice, start_mark, second_mark, loop, loop_label, marker, polymerase)),
                  run_time=0.32)
        rows = consensus_rows()
        passes = VGroup(*(label(f"Pass {i + 1}", -3.65, y, 31, BLUE)
                          for i, y in enumerate((1.60, 0.50, -0.60))))
        self.play(LaggedStart(*(FadeIn(VGroup(row, name), shift=RIGHT * 0.62)
                                for row, name in zip(rows, passes)), lag_ratio=0.28),
                  run_time=0.91)
        self.at("reduces errors")
        agreeing = (rows[0][2], rows[2][2])
        self.play(*(c[0].animate.set_fill(TILE_GREEN) for c in agreeing), run_time=0.62)
        self.play(FadeOut(rows[1][2], shift=RIGHT * 0.32), run_time=0.54)
        consensus = strip(COPY, -1.42, -2.05, step=0.81, h=0.83, fill=TILE_FOCUS)
        self.play(grow_tiles(consensus, 1.77, shift=UP * 0.36))
        self.at("The result is")
        self.play(FadeOut(VGroup(rows[0], rows[1][:2], rows[1][3:], rows[2], passes)),
                  consensus.animate.shift(UP * 0.94), run_time=1.23)
        name = label("HiFi read", 0.20, 0.47, 44, YELLOW)
        self.play(FadeIn(name), run_time=0.63)
        self.at("both long and")
        self.play(consensus.animate.shift(UP * 0.40), run_time=1.29)
        self.finish()


class S08Predict(SpokenScene):
    def construct(self):
        genome, short, long = prediction_frame()
        prompt = prediction_prompt()
        self.add(workbench(), genome, repeat_labels())
        self.at("Imagine two reads")
        short.shift(DOWN * 0.63)
        long.shift(DOWN * 0.63)
        near = VGroup(short[1][0], long[1][0])
        starts = VGroup(*(candidate(VGroup(t.copy()))[0] for t in near))
        self.play(FadeIn(starts, shift=RIGHT * 0.66), FadeIn(near, shift=RIGHT * 0.66), run_time=1.20)
        self.play(*(edge.animate.stretch(1.72, 0, about_edge=LEFT) for edge in starts),
                  FadeIn(VGroup(short[1][1], long[1][1])), run_time=1.40)
        self.at("One stays entirely")
        self.play(*(Transform(edge, candidate(row[1][:3])[0]) for edge, row in zip(starts, (short, long))),
                  FadeIn(VGroup(short[1][2], long[1][2])), run_time=1.27)
        self.at("the other reaches")
        self.play(Transform(starts[1], long[0]), grow_tiles(long[1][3:], 3.92), run_time=3.92)
        self.remove(starts, near, *short[1], *long[1])
        self.add(short, long)
        self.at("Which red tells", lead=0.05)
        self.play(FadeIn(prompt), run_time=0.4)
        self.play(short.animate.shift(UP * 0.63), long.animate.shift(UP * 0.63),
                  run_time=2.53, rate_func=rush_into)

        self.finish()


class S09Think(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(workbench(), *prediction_frame(), repeat_labels(), prediction_prompt())
        self.wait(4.5)


def placed_frame():
    genome = VGroup(*track())
    long = read(11, 19, 0.02)
    for i in range(3, 8):
        long[i][0].set_fill(TILE_GREEN)
    for i in range(11, 14):
        genome[1][i][0].set_fill(TILE_GREEN)
    return genome, long


class S10Place(SpokenScene):
    def construct(self):
        genome, short, long = prediction_frame()
        prompt, copies = prediction_prompt(), repeat_labels()
        self.add(workbench(), genome, short, long, copies, prompt)
        self.at("The read that reaches")
        self.play(FadeOut(prompt), FadeOut(short), long.animate.shift(LEFT * 1.30), run_time=0.40)
        self.play(long.animate.shift(LEFT * (8 * STEP - 1.30)), run_time=1.09)
        self.play(long.animate.shift(UP * 1.03), run_time=0.54)
        self.play(long.animate.shift(RIGHT * 8 * STEP), run_time=1.74)
        unique_lab = label("Unique DNA", locus(16), 2.18, 31, GREEN)
        self.at("Because the repeat")
        self.play(color_tiles(long[1], range(3, 8), TILE_GREEN), FadeIn(unique_lab), run_time=0.62)
        self.play(long.animate.shift(UP * 0.85), run_time=0.74)
        # The matching flank stays fixed as its adjacent repeat joins the assembly.
        slots = genome[1]
        gap = VGroup(*(plate(STEP - 0.065, 0.72, locus(i), TRACK_Y, BG) for i in range(11, 14)))
        self.play(FadeOut(slots[11:14]), FadeIn(gap), run_time=0.49)
        self.at("it gets placed")
        joined = read(11, 14, TRACK_Y, fill=TILE_GREEN)
        self.play(FadeOut(gap), grow_tiles(joined, 1.62, shift=DOWN * 0.32), run_time=1.62)
        self.play(FadeOut(VGroup(copies, unique_lab, long[0])), run_time=0.46)
        self.finish()


class S12Polish(SpokenScene):
    def construct(self):
        genome, long = placed_frame()
        self.add(workbench(), genome, long)
        self.at("Long reads typically")
        self.play(long.animate.shift(DOWN * 1.79), run_time=0.73)
        cost = label("Typically higher cost per base", 0, 3.13, 37)
        self.at("cost more per base")
        self.play(FadeIn(cost), run_time=0.54)
        short = read(12, 15, -0.42)
        self.play(FadeIn(short, shift=LEFT * 0.5), run_time=1.03)
        self.play(long.animate.shift(LEFT * 1.2), run_time=1.60)
        self.at("nanopore reads typically")
        error_index = 13
        erroneous = GENOME[:error_index] + "C" + GENOME[error_index + 1:]
        bad_read = read(11, 19, -1.77, sequence=erroneous).shift(LEFT * 1.2)
        bad_read[2][0].set_fill(TILE_RED)
        self.play(FadeOut(long), FadeOut(short), run_time=0.35)
        single_pass = label("Single-pass nanopore", size=39)
        self.play(FadeIn(bad_read), swap(cost, single_pass, 0.8), run_time=0.8)
        self.at("carry more errors")
        self.play(bad_read.animate.shift(RIGHT * 1.20), run_time=2.1)
        self.at("Assemblies often use")
        long_left = read(0, 10, -1.77)
        long_middle = read(6, 14, -0.64, sequence=erroneous)
        self.play(FadeOut(single_pass), FadeIn(long_left, shift=LEFT * 0.65),
                  FadeIn(long_middle, shift=UP * 0.3),
                  run_time=1.7)
        self.at("lay out the genome")
        disputed = genome[1][error_index]
        wrong = tile("C", locus(error_index), TRACK_Y, fill=TILE_RED)
        self.play(FadeOut(disputed), run_time=0.32)
        self.play(FadeIn(wrong), run_time=0.38)
        self.at("then accurate reads")
        correct_a = read(11, 15, -0.64)
        correct_b = read(12, 16, -1.62)
        self.play(FadeOut(VGroup(bad_read, long_left, long_middle)), run_time=0.30)
        self.play(FadeIn(correct_a, shift=RIGHT * 0.5), FadeIn(correct_b, shift=RIGHT * 0.7),
                  run_time=0.71)
        self.at("correct individual bases")
        self.play(color_tiles(correct_a, [2], TILE_GREEN), color_tiles(correct_b, [1], TILE_GREEN),
                  FadeOut(wrong), run_time=0.45)
        corrected = tile(GENOME[error_index], locus(error_index), TRACK_Y, fill=TILE_GREEN)
        self.play(FadeIn(corrected, shift=UP * 0.23), run_time=0.89)
        self.finish()


WIDE_GENOME = "ACTGCCAGTCAGTCAGAGT"
WIDE_GAP = tuple(range(7, 13))
WIDE_STEP = 0.59
WIDE_Y = 1.16
WIDE_REPEATS = ((4, 15),)


def wide_frame(joined=False):
    return VGroup(*track(y=WIDE_Y, sequence=WIDE_GENOME, step=WIDE_STEP, repeats=WIDE_REPEATS,
                         missing=() if joined else WIDE_GAP))


def wide_reads():
    hifi = read(3, 10, -0.44, sequence=WIDE_GENOME, step=WIDE_STEP)
    nanopore = read(1, 19, -1.92, sequence=WIDE_GENOME, step=WIDE_STEP)
    return hifi, nanopore


def wide_read_labels():
    return label("PacBio HiFi", -1.77, 0.32, 31), label("Ultra-long nanopore", 0.29, -2.75, 31)


class S13Genome(SpokenScene):
    def construct(self):
        wide = wide_frame()
        hifi, nanopore = wide_reads()
        region = label("Repeat region", 0.0, 2.14, 31, BLUE)
        self.add(workbench(), wide)
        self.at("To close gaps")
        self.play(FadeIn(region), wide.animate.shift(UP * 0.06), run_time=0.72)
        self.at("enough length")
        self.play(grow_tiles(nanopore[:11], 1.14))
        self.play(grow_tiles(nanopore[11:], 0.80))
        self.at("accuracy to distinguish")
        self.play(grow_tiles(hifi, 1.04))
        self.play(color_tiles(hifi, [1, 2, 5], TILE_GREEN), run_time=0.73)
        self.at("In 2022")
        year = label("2022", 0, 3.16, 48, YELLOW)
        self.play(FadeIn(year), wide.animate.shift(DOWN * 0.06), run_time=0.87)
        self.play(hifi.animate.shift(DOWN * 0.27), nanopore.animate.shift(DOWN * 0.25), run_time=1.78)
        hifi_label, nanopore_label = wide_read_labels()
        self.at("accurate PacBio")
        self.play(hifi.animate.shift(UP * 0.27), FadeIn(hifi_label), run_time=1.1)
        self.at("ultra")
        self.play(nanopore.animate.shift(UP * 0.25), FadeIn(nanopore_label), run_time=2.07)
        self.finish()


class S14Gapless(SpokenScene):
    def construct(self):
        wide = wide_frame()
        hifi, nanopore = wide_reads()
        for i in (1, 2, 5):
            hifi[i][0].set_fill(TILE_GREEN)
        labels = VGroup(label("2022", 0, 3.16, 48, YELLOW), label("Repeat region", 0, 2.14, 31, BLUE),
                        *wide_read_labels())
        self.add(workbench(), wide, hifi, nanopore, labels)
        self.at("Software followed paths")
        self.play(FadeOut(labels), run_time=0.58)
        bridge = read(7, 13, WIDE_Y, TILE_GREEN, WIDE_GENOME, WIDE_STEP)
        self.play(grow_tiles(bridge, 2.60, shift=DOWN * 0.25))
        self.play(FadeOut(VGroup(hifi, nanopore)), run_time=0.65)

        self.at("Nearly identical chromosome")
        other_seq = WIDE_GENOME[:13] + "A" + WIDE_GENOME[14:]
        other = VGroup(*track(y=-0.83, sequence=other_seq, step=WIDE_STEP, repeats=WIDE_REPEATS))
        self.play(FadeIn(other, shift=UP * 0.55), run_time=1.35)
        similar = label("Nearly identical copies", 0, 2.10, 38)
        self.play(FadeIn(similar), other[1][13][0].animate.set_fill(TILE_VARIANT), run_time=0.78)
        self.at("made assembly easier")
        self.play(other.animate.shift(DOWN * 0.45), run_time=1.19)

        self.at("Every chromosome ran")
        complete = wide_frame(joined=True)
        full = VGroup(complete, other.copy()).stretch(0.83, 0).move_to(point(0, -0.07))
        tips = VGroup(*(
            plate(0.31, 0.72, x, row.get_center()[1], BLUE)
            for row in full for x in (-4.86, 4.86)
        ))
        self.play(FadeOut(VGroup(wide, bridge, other, similar)), run_time=0.44)
        self.play(FadeIn(full), FadeIn(tips), run_time=1.15)
        ends = label("End to end", 0, 2.10, 39, BLUE)
        self.play(FadeIn(ends), VGroup(full, tips).animate.scale(1.035), run_time=1.1)
        self.at("The sample had")
        self.play(FadeIn(label("Sample lacked Y", 0, -2.43, 40)), run_time=0.7)
        self.finish()


MATERNAL = "TTGCAGATCTGCAGTACGT"
PATERNAL = MATERNAL[:4] + "T" + MATERNAL[5:]
CHILD = MATERNAL[:14] + "G" + MATERNAL[15:]
MARKER_I, VARIANT_I = 4, 14
MOTHER_Y, FATHER_Y = 1.15, -1.97
PHASE_Y = -0.10


def pedigree():
    mother = VGroup(*track(y=MOTHER_Y, sequence=MATERNAL, repeats=()))
    father = VGroup(*track(y=FATHER_Y, sequence=PATERNAL, repeats=()))
    mother[1][MARKER_I][0].set_fill(TILE_GREEN)
    father[1][MARKER_I][0].set_fill(TILE_PATERNAL)
    names = VGroup(label("From mother", -4.65, 2.14, 30, BLUE),
                   label("From father", -4.65, -2.83, 30, BLUE))
    return mother, father, names


def child_read(y=PHASE_Y, matched=False):
    row = read(3, 16, y, sequence=CHILD)
    row[MARKER_I - 3][0].set_fill(TILE_GREEN if matched else TILE_VARIANT)
    row[VARIANT_I - 3][0].set_fill(TILE_VARIANT)
    return row


class S11Link(SpokenScene):
    def construct(self):
        mother, father, names = pedigree()
        readout = child_read(y=-0.50)
        for i in (MARKER_I, VARIANT_I):
            readout[i - 3][0].set_fill(TILE_FOCUS)
        self.add(workbench(), mother)
        self.at("An accurate long read")
        self.play(FadeIn(father, shift=UP * 0.6), run_time=0.76)
        self.play(FadeIn(names), run_time=0.69)
        self.play(grow_tiles(readout, 2.1))
        self.at("called variants")
        self.play(color_tiles(readout, [MARKER_I - 3, VARIANT_I - 3], TILE_VARIANT),
                  run_time=0.62)
        self.at("on one inherited")
        read_edge = candidate(readout, border=True)[0]
        read_edge.stretch(1.55, 1)
        self.play(FadeIn(read_edge), run_time=0.8)
        self.play(VGroup(read_edge, readout).animate.shift(UP * 0.31), run_time=1.50)
        self.at("That's phasing")
        phasing = label("Phasing", size=46)
        self.play(FadeIn(phasing), read_edge.animate.stretch(0.78, 1), run_time=1.45)
        self.at("The read must cover")
        link_marker = label("Parental\nmarker", -5.20, -0.38, 30, GREEN)
        self.play(FadeIn(link_marker), VGroup(read_edge, readout).animate.shift(DOWN * 0.29),
                  run_time=1.7)
        self.at("differs between parents")
        self.play(color_tiles(readout, [MARKER_I - 3], TILE_GREEN), run_time=0.6)
        self.play(VGroup(read_edge, readout).animate.shift(UP * 0.38), run_time=0.9)
        self.at("assign a new variant")
        child_variant = label("Child’s variant", locus(VARIANT_I), -0.99, 31, TEXT)
        self.play(FadeOut(VGroup(phasing, link_marker, read_edge)), run_time=0.4)
        self.play(FadeIn(child_variant), run_time=0.66)
        self.finish()


def parental_detail():
    details = VGroup()
    for y, sequence, accent in (
        (MOTHER_Y, MATERNAL, TILE_GREEN), (FATHER_Y, PATERNAL, TILE_PATERNAL),
    ):
        bed = plate(5.70, 1.06, -3.09, y, "#365063")
        tiles = strip(sequence[1:10], -5.59, y)
        tiles[MARKER_I - 1][0].set_fill(accent)
        details.add(VGroup(bed, tiles))
    return details


def sample_stack(tissue, x, y):
    card = plate(1.40, 1.37, x, y, "#365063")
    reads = VGroup(*(plate(0.17, 0.11, x + 0.20 * (i - 2) + shift,
                           y + 0.40 - 0.16 * j, TILE_REPEAT)
                     for j, shift in enumerate((0, 0.09, -0.06, 0.05))
                     for i in range(5)))
    return VGroup(card, reads, label(tissue, x, y - 0.34, 29, max_w=1.20))


def cell(x, y):
    body = Ellipse(width=0.93, height=1.17, fill_color="#365B70", fill_opacity=1,
                   stroke_color="#75A6B7", stroke_width=2.7).move_to(point(x, y))
    dna = plate(0.58, 0.26, x, y, TILE_BLUE)
    return VGroup(body, dna)


class S16Pregcare(SpokenScene):
    def construct(self):
        mother, father, names = pedigree()
        focus = child_read(matched=True)
        variant = label("Child’s variant", locus(VARIANT_I), -0.99, 31)
        study = label("PREGCARE study", size=43)
        self.add(workbench(), mother, father, names, focus, variant)
        self.at("Pregcare deeply sequenced")
        self.play(FadeIn(study), run_time=0.62)
        # Show a detail of each parental track beside the independent
        # deep-sequencing records while retaining the original letter sizes.
        picture = VGroup(mother, father, names, focus, variant)
        detail = parental_detail()
        self.play(FadeOut(VGroup(focus, variant, mother, father)), run_time=0.41)
        self.play(FadeIn(detail, shift=LEFT * 0.33), run_time=0.84)
        deep = label("Deep sequencing", 2.98, 2.14, 34)
        shared_tissues = ("Blood", "Cheek", "Saliva")
        sample_xs = (0.67, 2.19, 3.71)
        maternal_samples, paternal_samples = (
            VGroup(*(sample_stack(tissue, x, y) for tissue, x in zip(shared_tissues, sample_xs)))
            for y in (MOTHER_Y, FATHER_Y)
        )
        self.play(grow_tiles(maternal_samples, 1.36, shift=UP * 0.23),
                  grow_tiles(paternal_samples, 1.36, shift=UP * 0.23), FadeIn(deep), run_time=1.36)
        self.at("including sperm")
        sperm = sample_stack("Sperm", 5.23, FATHER_Y)
        self.play(FadeIn(sperm, shift=UP * 0.23), run_time=0.88)
        self.at("long -read sequencing")
        self.play(FadeOut(VGroup(deep, maternal_samples, paternal_samples, sperm)), run_time=0.42)
        self.play(FadeOut(detail), run_time=0.24)
        self.play(FadeIn(mother), FadeIn(father), run_time=0.52)
        self.play(FadeIn(focus), FadeIn(variant), run_time=0.57)
        self.at("which parent")
        marker = Dot(point(locus(VARIANT_I), 0.48), radius=0.095, color=YELLOW)
        self.play(FadeIn(marker), run_time=0.28)
        self.play(marker.animate.move_to(point(locus(MARKER_I), 0.48)), run_time=1.19)
        origin = label("Parent of origin: mother", -1.0, -1.01, 34)
        maternal_link = Arrow(focus[MARKER_I - 3].get_top() + UP * 0.03,
                              mother[1][MARKER_I].get_bottom() + DOWN * 0.03,
                              buff=0, color="#A5D7A4", stroke_width=4, tip_length=0.15)
        self.play(FadeOut(variant), run_time=0.25)
        self.play(FadeIn(origin), FadeIn(maternal_link), FadeOut(marker), run_time=0.54)

        self.at("35 of 58 families")
        self.play(FadeOut(picture), FadeOut(VGroup(origin, maternal_link)), run_time=0.49)
        family_count = label("35 of 58 families", 0, 1.32, 52)
        risk_label = label("Estimated recurrence risk", 0, -0.03, 37)
        risk = label("Below 0.1%", 0, -1.46, 61, GREEN)
        self.play(FadeIn(family_count, shift=UP * 0.32), run_time=1.13)
        self.at("the estimated chance")
        self.play(FadeIn(risk_label), run_time=0.85)
        self.at("another affected child")
        self.play(family_count.animate.shift(UP * 0.38), run_time=1.05)
        self.at("was below")
        self.play(FadeIn(risk, shift=DOWN * 0.34), run_time=1.20)

        self.at("Five families")
        count = VGroup(plate(4.50, 1.35, -3.67, -0.22, "#365063"),
                       label("5 of 58 families", -3.67, -0.22, 42, max_w=4.05))
        self.play(FadeOut(VGroup(risk, risk_label)), swap(family_count, count, 0.78), run_time=0.78)
        mosaic = label("Parental mosaicism", size=44)
        self.at("parental mosaicism")
        self.play(swap(study, mosaic, 0.62))
        xs = (-0.24, 1.05, 2.34, 3.63, 4.92)
        cells = VGroup(*(cell(x, y) for y in (0.24, -1.23) for x in xs))
        cell_panel = VGroup(plate(6.90, 3.87, 2.34, -0.22, "#2B4253"),
                            label("One parent’s cells", 2.34, 1.25, 37))
        self.play(FadeIn(cell_panel), grow_tiles(cells, 1.03, shift=UP * 0.21), run_time=1.03)
        self.at("only some")
        self.play(cells[2][1].animate.set_fill(TILE_VARIANT), cells[8][1].animate.set_fill(TILE_VARIANT),
                  run_time=0.9)
        self.at("carried the variant")
        self.play(cells[2][1].animate.set_fill(VARIANT), cells[8][1].animate.set_fill(VARIANT), run_time=0.66)
        self.finish()


class S15End(EndCard):
    LINE = "A long read places a repeat by reaching unique DNA."
