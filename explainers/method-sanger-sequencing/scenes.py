"""Sanger sequencing, drawn as a workbench of schematic tracks and readouts."""
from bp_parts import *
from bp_style import EndCard

# COLOR MAP
# BLUE: glass apparatus and untinted copies; GREY: template and guides.
# PURPLE: polymerase; RED: stop/missing connector; GOLD: dates and direction.
# GREEN / TEAL / YELLOW / ORANGE: A / C / G / T, including detector signals.
PURPLE = "#B58CD9"
ORANGE = "#F29E4C"
BASE = dict(A=GREEN, C=TEAL, G=YELLOW, T=ORANGE)
COPY = "ACGTCA"
COMPLEMENT = str.maketrans("ACGT", "TGCA")
LEFT_EDGE = -5.85
STEP = 1.43
PRIMER_END = LEFT_EDGE + STEP * 2
TEMPLATE_Y = 2.35
COPY_Y = 1.23
LADDER_Y = (1.08, 0.29, -0.50, -1.29, -2.08, -2.87)


def xyz(x, y):
    return np.array([x, y, 0.0])


def slab(w, h, color, x, y, fill=0.30, radius=0.12, stroke=2):
    return RoundedRectangle(
        width=w, height=h, corner_radius=min(radius, w / 2, h / 2),
        stroke_color=color, stroke_width=stroke, fill_color=color, fill_opacity=fill,
    ).move_to(xyz(x, y))


def label(text, x, y, size=30, color=TEXT):
    return T(text, size, color).move_to(xyz(x, y))


def badge(text, x, y, color=TEXT, size=30):
    return boxed_label(text, color=color, size=size, min_size=28).move_to(xyz(x, y))


def template_track():
    cells = VGroup()
    for i in range(8):
        x = LEFT_EDGE + STEP * (i + 0.5)
        cells.add(VGroup(slab(1.30, 0.86, GREY, x, TEMPLATE_Y, fill=0.59),
                         label("?", x, TEMPLATE_Y, 34)))
    return cells


def primer(y=COPY_Y):
    return slab(2 * STEP - 0.13, 0.73, BLUE, (LEFT_EDGE + PRIMER_END) / 2, y, fill=0.72)


def primer_pairing():
    return VGroup(*(Line(xyz(LEFT_EDGE + STEP * (i + 0.5), COPY_Y + 0.39),
                         xyz(LEFT_EDGE + STEP * (i + 0.5), TEMPLATE_Y - 0.46),
                         color=GREY, stroke_width=3) for i in range(2)))


def copy_bar(n, y, stopped=True):
    end = PRIMER_END + STEP * n
    width = end - LEFT_EDGE - 0.13
    bar = slab(width, 0.63, BLUE, LEFT_EDGE + width / 2, y, fill=0.77)
    if not stopped:
        return VGroup(bar)
    color = BASE[COPY[n - 1]]
    cap = slab(0.64, 0.57, color, end - 0.46, y, fill=0.88, stroke=0)
    cap.set_z_index(1)
    return VGroup(bar, cap)


def ladder():
    return VGroup(*(copy_bar(i, y) for i, y in enumerate(LADDER_Y, 1)))


def nucleotide(base, x, y, stop=False, large=False):
    color = BASE[base]
    w, h = (1.36, 0.97) if large else (1.14, 0.75)
    left = x - w / 2
    # The side tabs are cartoon connectors. The next tile can dock only
    # when the preceding tile has an open right edge.
    tab = slab(0.19, h * 0.44, color, left - 0.04, y, fill=0.85, stroke=0)
    right = x + w / 2
    edge = (
        Line(xyz(right, y - h * .37), xyz(right, y + h * .37), color=RED, stroke_width=6)
        if stop else
        ArcBetweenPoints(xyz(right - .02, y + h * .15), xyz(right - .02, y - h * .15),
                         angle=PI, color=color, stroke_width=3)
    )
    return VGroup(slab(w, h, color, x, y, fill=0.68 if stop else 0.37), tab, edge,
                  label(base + ("★" if stop else ""), x, y, 34 if large else 28,
                        BG if stop else TEXT))


def stopped_track():
    x = PRIMER_END + STEP / 2
    return template_track(), primer(), primer_pairing(), nucleotide("A", x, COPY_Y, True, True), enzyme_block(x)


def enzyme_block(x):
    body = slab(2.44, 1.02, PURPLE, x, -0.19, fill=0.66)
    contact = slab(0.25, 0.55, PURPLE, x + 0.62, 0.58, fill=0.65, stroke=0)
    return VGroup(body, contact)


def trace_peaks(plot, bases, rough=0):
    """Gaussian pulses evaluated from the illustrated detector calls, in arrival order."""
    peaks = VGroup()
    for i, base in enumerate(bases):
        center = i + 0.5
        width = 0.22 if i >= rough else 0.29
        height = (0.94, 0.79, 0.88, 0.73)[i % 4]
        if i < rough:
            height *= (0.47, 0.62, 0.40)[i % 3]
        def signal(t):
            peak = height * np.exp(-0.5 * ((t - center) / width) ** 2)
            if i < rough:
                peak *= 0.77 + 0.23 * np.cos(30 * (t - center))
            return peak
        a, b = max(0, center - 0.45), min(plot.xr[1], center + 0.45)
        color = BASE[base]
        area = Polygon(plot.pt(a, 0), *(plot.pt(t, signal(t)) for t in np.linspace(a, b, 65)),
                       plot.pt(b, 0), stroke_width=0, fill_color=color, fill_opacity=0.64)
        peaks.add(VGroup(area, plot.curve(signal, a, b, color=color, width=4.5, n=85)))
    return peaks


def detector_readout():
    plot = Plot(box=(-2.40, 5.87, 0.35, 3.05), xr=(0, 6), yr=(0, 1), color=GREY)
    return plot, trace_peaks(plot, COPY)


def capillary():
    tube = slab(1.64, 5.47, BLUE, -4.40, 0.09, fill=0.53)
    beam = Line(xyz(-5.61, -1.55), xyz(-3.19, -1.55), color=GOLD, stroke_width=5)
    sensor = slab(0.55, 0.67, GOLD, -2.91, -1.55, fill=0.35)
    return VGroup(tube, beam, sensor)


def call_slots(plot):
    return VGroup(*(badge(base, plot.pt(i + 0.5, 0)[0], -0.28, BASE[base], 34)
                    for i, base in enumerate("ACG")))


def stagger(*animations, lag=0.22):
    return LaggedStart(*animations, lag_ratio=lag)


def grow_rows(rows):
    return stagger(*(GrowFromEdge(row, LEFT) for row in rows))


class S01Hook(SpokenScene):
    def construct(self):
        track = template_track()
        rows = ladder()
        self.add(track)
        self.at("read the order")
        self.play(stagger(*(cell[0].animate.set_fill(GREY, 0.84) for cell in track), lag=0.5),
                  run_time=3.25)
        self.at("turns that challenge")
        offsets = (0.49, 0.41, 0.33, 0.25, 0.17, 0.09)
        for row, offset in zip(rows, offsets):
            row.shift(UP * offset)
        self.play(grow_rows([row[0] for row in rows]), run_time=3.45)
        self.at("copies the strand")
        self.play(stagger(*(row[0].animate.set_fill(BLUE, 0.88) for row in rows)), run_time=1.45)
        self.at("stopping different copies")
        self.play(stagger(*(FadeIn(row[1], scale=0.68) for row in rows)), run_time=1.06)
        self.add(rows)
        self.play(*(row.animate.shift(DOWN * offset).set_fill(opacity=0.77)
                    for row, offset in zip(rows, offsets)), run_time=1.32)
        self.finish()


class S02Title(TitleCard):
    TITLE = "Reading DNA by Stopping the Copy"
    LESSON = "Sanger Sequencing"

    def construct(self):
        track, rows = template_track(), ladder()
        # The underlying ladder is a deliberate dimmed backdrop to the title.
        backdrop = VGroup(track, rows).set_opacity(0.18).set_z_index(-1)
        for cell in track:
            cell[1].set_opacity(0)
        self.add(backdrop)
        plate = slab(11.9, 1.96, BLUE, 0, 0, fill=0.75)
        plate.set_fill(BG, 1)
        title = fit_text(self.TITLE, max_w=10.8, size=48, min_size=40, font=TITLE_FONT)
        title.move_to(xyz(0, -0.17))
        lesson = label(self.LESSON, 0, 0.62, 30, BLUE)
        rule = Line(xyz(-0.95, -0.73), xyz(0.95, -0.73), color=GOLD, stroke_width=4)
        self.add(plate)
        for i, row in enumerate(rows):
            row[1].stretch_to_fit_height(0.37)
            bob(row[1], amp=0.045, speed=1.8, seed=i)
        title.set_opacity(0.52)
        self.add(title, lesson)
        self.play(title.animate.set_opacity(1), GrowFromCenter(rule), run_time=0.38)
        self.wait(1.62, frozen_frame=False)


class S03Setup(SpokenScene):
    def construct(self):
        track = template_track()
        p = primer()
        end_x = PRIMER_END + STEP / 2
        enzyme = enzyme_block(end_x)
        template_name = label("Single-stranded template", -2.5, 3.22, 31)
        primer_name = label("Primer", p.get_x(), 0.39, 31, BLUE)
        enzyme_name = label("Polymerase", end_x, -0.19, 30)
        end_mark = Dot(xyz(PRIMER_END - 0.08, COPY_Y), radius=0.09, color=GOLD)
        end_name = label("3′", PRIMER_END + 0.16, 0.59, 33, GOLD)
        self.at("start with")
        self.play(FadeIn(track, shift=UP * 0.24), run_time=0.73)
        self.play(FadeIn(template_name), run_time=0.43)
        self.at("and a primer", lead=0.42)
        self.play(FadeIn(p, shift=UP * 0.75), run_time=1.30)
        self.play(FadeIn(primer_name), run_time=0.39)
        self.at("paired to it")
        pairing = primer_pairing()
        self.play(Create(pairing), p.animate.set_fill(BLUE, 0.92), run_time=1.25)
        self.at("the primer gives")
        self.play(FadeIn(enzyme, shift=UP * 0.87), run_time=1.52)
        self.at("polymerase")
        self.play(FadeIn(enzyme_name), run_time=0.42)
        self.at("three -prime end")
        self.play(GrowFromCenter(end_mark), FadeIn(end_name), run_time=0.78)
        self.at("new nucleotides join")
        preview = slab(1.15, 0.67, BLUE, end_x, COPY_Y, fill=0.68)
        self.play(FadeIn(preview, shift=LEFT * 0.38), run_time=1.10)
        self.play(FadeOut(preview), FadeOut(VGroup(template_name, primer_name, end_name, end_mark)),
                  run_time=0.56)
        ordinary = VGroup(*(nucleotide(base, -5.28 + 1.55 * i, -2.34)
                            for i, base in enumerate(BASE)))
        stoppers = VGroup(nucleotide("A", 2.57, -2.34, True), nucleotide("T", 4.12, -2.34, True))
        ordinary_name = label("Ordinary nucleotides", -3.0, -1.38)
        stopper_name = label("Dideoxynucleotides", 3.35, -1.38)
        self.at("add ordinary", lead=0.35)
        self.play(stagger(*(FadeIn(tile, shift=UP * 0.45) for tile in ordinary)), run_time=1.26)
        self.play(FadeIn(ordinary_name), run_time=0.38)
        self.at("plus a little")
        self.play(stagger(*(FadeIn(tile, shift=UP * 0.44) for tile in stoppers)), run_time=1.36)
        self.play(FadeIn(stopper_name), run_time=0.39)
        self.at("dideoxynucleotide")
        self.play(*(tile[0].animate.set_fill(BASE[base], 0.89)
                    for tile, base in zip(stoppers, "AT")), run_time=1.82)
        self.at("keeps a normal base")
        self.play(FadeOut(VGroup(ordinary_name, stopper_name)), run_time=0.32)
        self.play(*(tile[0].animate.set_stroke(GREEN, 5) for tile in (ordinary[0], stoppers[0])),
                  run_time=0.82)
        self.at("five -prime triphosphate")
        tabs = label("5′ triphosphate tabs", -1.25, -3.23, 30, GOLD)
        self.play(FadeIn(tabs), *(tile[1].animate.set_fill(GOLD, 1).stretch_to_fit_width(0.25)
                                  for tile in (ordinary[0], stoppers[0])), run_time=1.26)
        self.at("so polymerase adds")
        self.play(FadeOut(VGroup(ordinary, stoppers[1], tabs, enzyme_name)), run_time=0.35)
        self.play(stoppers[0].animate.set_y(COPY_Y), run_time=0.60)
        self.play(ReplacementTransform(stoppers[0], nucleotide("A", end_x, COPY_Y, True, True)),
                  run_time=0.90)
        self.finish()


class S04StopAndLadder(SpokenScene):
    def construct(self):
        track, p, pairing, stop, enzyme = stopped_track()
        self.add(track, p, pairing, stop, enzyme)
        end = stop[2].get_x()
        incoming = nucleotide("C", 1.7, COPY_Y, large=True)
        bend = incoming.get_left()[0] - end
        self.at("a dideoxynucleotide")
        self.play(FadeIn(incoming, shift=LEFT * 0.42), run_time=1.16)
        self.at("stops a copy")
        self.play(incoming.animate.shift(LEFT * (bend - 0.54)),
                  stop[0].animate.set_fill(GREEN, 0.66), run_time=1.90)
        self.at("it lacks the")
        no_oh = badge("No 3′-OH", 0.10, 0.30, RED)
        self.play(FadeIn(no_oh), stop[2].animate.set_stroke(width=9), run_time=1.22)
        self.at("next nucleotide must bond")
        self.play(incoming.animate.shift(LEFT * 0.48), run_time=0.88)
        self.play(incoming.animate.shift(RIGHT * 1.22), enzyme.animate.shift(DOWN * 0.78),
                  run_time=0.76)
        self.play(FadeOut(VGroup(incoming, enzyme, no_oh)), run_time=0.52)
        self.at("at each site")
        rows = ladder()
        live = VGroup(*(copy_bar(1, y, stopped=False)[0] for y in LADDER_Y))
        self.play(FadeOut(VGroup(p, pairing, stop)), run_time=0.38)
        self.play(grow_rows(live), run_time=0.68)
        self.at("most copies take")
        self.play(stagger(*(Transform(live[i], copy_bar(i + 1, LADDER_Y[i], False)[0])
                            for i in range(1, 6)), lag=0.29), run_time=2.45)
        self.at("a few take a stopper")
        self.play(stagger(*(AnimationGroup(FadeIn(rows[i][1], scale=0.55),
                                            live[i].animate.set_fill(BLUE, 0.43))
                            for i in range(2)), lag=0.48), run_time=1.85)
        self.at("stops fall at every position")
        self.play(stagger(*(AnimationGroup(FadeIn(rows[i][1], scale=0.55),
                                            live[i].animate.set_fill(BLUE, 0.43))
                            for i in range(2, len(rows))), lag=0.53), run_time=2.64)
        self.at("stopping copies at known bases")
        self.play(stagger(*(bar.animate.set_fill(BLUE, 0.95) for bar in live), lag=0.67),
                  run_time=3.30)
        self.at("ladder of fragment lengths")
        self.play(stagger(*(bar.animate.set_fill(BLUE, 0.77) for bar in live), lag=0.4),
                  run_time=1.54)
        self.finish()


def gel():
    centers = (-4.17, -1.39, 1.39, 4.17)
    lanes = VGroup(*(slab(2.08, 5.04, BLUE, x, -0.52, fill=0.43) for x in centers))
    names = VGroup(*(badge("dd" + b, x, 2.72, BASE[b]) for b, x in zip(BASE, centers)))
    bands = VGroup(*(slab(1.56, 0.25, BASE[b], centers[list(BASE).index(b)],
                          -2.67 + i * 0.78, fill=0.96, stroke=0)
                     for i, b in enumerate(COPY)))
    return lanes, names, bands


def trace_panel(plot):
    return slab(plot.x1 - plot.x0 + 0.25, plot.y1 - plot.y0 + 0.24, GREY,
                (plot.x0 + plot.x1) / 2, (plot.y0 + plot.y1) / 2, fill=0.23, stroke=0)


def trace_note():
    return label("Schematic trace", 1.5, 3.29, 28)


class S05Sorting(SpokenScene):
    def construct(self):
        track, rows = template_track(), ladder()
        self.add(track, rows)
        self.at("sort the stopped copies")
        self.play(stagger(*(row.animate.shift(RIGHT * 0.53) for row in rows), lag=0.49),
                  run_time=2.50)
        self.at("classically")
        lanes, names, bands = gel()
        tubes = VGroup(*(slab(1.48, 2.85, BLUE, lane.get_x(), -0.35, fill=0.64) for lane in lanes))
        reservoirs = VGroup(*(slab(1.23, 1.05, BASE[b], tube.get_x(), -1.10, fill=0.66, stroke=0)
                              for b, tube in zip(BASE, tubes)))
        self.play(FadeOut(VGroup(track, rows)), FadeIn(tubes, shift=UP * 0.4), run_time=1.01)
        self.play(stagger(*(FadeIn(pool, shift=UP * 0.18) for pool in reservoirs)), run_time=1.09)
        self.at("one stopper type")
        self.play(stagger(*(FadeIn(name, shift=UP * 0.16) for name in names), lag=0.55),
                  run_time=1.92)
        self.at("four -gel lanes")
        self.play(ReplacementTransform(tubes, lanes), FadeOut(reservoirs), run_time=0.81)
        self.play(stagger(*(FadeIn(band, shift=UP * (1.48 - band.get_y()))
                            for band in reversed(bands)), lag=0.26), run_time=3.99, rate_func=smooth)
        self.at("each terminator got")
        dyes = VGroup(*(Dot(xyz(lane.get_x(), 1.51), radius=0.24, color=BASE[b])
                        for b, lane in zip(BASE, lanes)))
        self.play(stagger(*(GrowFromCenter(dye) for dye in dyes), lag=0.54), run_time=2.45)
        self.at("one reaction holds")
        cap = capillary()
        self.play(FadeOut(VGroup(names, bands)), run_time=0.46)
        self.play(ReplacementTransform(lanes, cap[0]),
                  dyes.animate.arrange(DOWN, buff=0.13).move_to(xyz(-4.40, 0.64)), run_time=1.38)
        packets = VGroup(*(slab(0.48 + i * 0.075, 0.18, BASE[b], -4.4, -0.46 + i * 0.55,
                                fill=1, stroke=0) for i, b in enumerate(COPY)))
        self.play(ReplacementTransform(dyes, packets), run_time=0.83)
        self.at("a capillary sorts")
        plot, peaks = detector_readout()
        panel, note = trace_panel(plot), trace_note()
        self.play(FadeIn(panel), Create(plot), run_time=0.58)
        self.play(packets.animate.shift(DOWN * 0.96), FadeIn(cap[1:]), run_time=1.23, rate_func=linear)
        self.at("a detector reads", lead=0.84)
        self.play(FadeIn(note), run_time=0.34)
        for i, (packet, peak) in enumerate(zip(packets, peaks)):
            if i:
                self.play(*(p.animate.shift(DOWN * 0.55) for p in packets[i:]),
                          run_time=0.14, rate_func=linear)
            self.play(FadeOut(packet, shift=DOWN * 0.24), FadeIn(peak), run_time=0.20)
        self.at("each color", lead=-0.48)
        self.play(FadeOut(peaks), run_time=0.39)
        self.finish()


PROMPTS = ("New strand (5′→3′): ?", "Template (5′→3′): ?")
CARD = dict(y=-2.93, size=34, chip_size=30)


def direction_question():
    card = question_card("Write both strands 5′ → 3′.", PROMPTS, **CARD)
    card.chips.set_x(2.06)
    card.question.set_x(2.06)
    return card


def puzzle_picture():
    plot, peaks = detector_readout()
    return trace_panel(plot), plot, peaks, call_slots(plot), capillary(), trace_note()


class S06Predict(SpokenScene):
    def construct(self):
        panel, plot, peaks, slots, cap, note = puzzle_picture()
        self.add(panel, plot, cap, note)
        packets = VGroup(*(slab(0.55 + 0.17 * i, 0.20, BASE[b], -4.4, -0.12 + 0.55 * i,
                                fill=1, stroke=0) for i, b in enumerate("ACG")))
        self.at("suppose a detector")
        self.play(FadeIn(packets, shift=UP * 0.40), run_time=0.49)
        self.play(packets.animate.shift(DOWN * 0.88), run_time=1.95, rate_func=linear)
        self.at("order as a")
        for i, (packet, peak, slot) in enumerate(zip(packets, peaks, slots)):
            peak[0].set_fill(opacity=0.84)
            self.play(FadeOut(packet, shift=DOWN * (0.48 + 0.55 * i)),
                      FadeIn(peak),
                      FadeIn(slot, shift=DOWN * 0.15), run_time=0.66)
        q = direction_question()
        self.at("what are the new strand", lead=0.4)
        self.play(stagger(*(FadeIn(chip, shift=UP * 0.22) for chip in q.chips), lag=0.66),
                  run_time=1.65)
        self.at("each written")
        self.play(FadeIn(q.question, shift=UP * 0.18), run_time=0.68)
        self.finish()


def paused_readout():
    panel, plot, peaks, slots, cap, note = puzzle_picture()
    for peak in peaks[:3]:
        peak[0].set_fill(opacity=0.84)
    return panel, plot, peaks[:3], slots, cap, note


class S07Pause(PredictPause):
    SECONDS = 4.5

    def construct(self):
        self.add(*paused_readout(), direction_question())
        groove = slab(9.35, 0.15, GREY, 0, -3.54, fill=0.28, stroke=1.4)
        progress = slab(9.24, 0.075, GOLD, 0, -3.54, fill=0.93, stroke=0)
        self.add(groove)
        self.play(GrowFromEdge(progress, LEFT), run_time=self.SECONDS, rate_func=linear)


STRAND_X = (-2.95, 0, 2.95)
COPY_ROW = -1.62
TEMPLATE_ROW = 0.30


def strand_picture(bases, y, reverse=False):
    tiles = VGroup(*(boxed_label(base, BASE[base], size=46, box=(2.36, 1.19),
                                 min_size=32, fill_opacity=0.80).move_to(xyz(x, y))
                     for x, base in zip(STRAND_X, bases)))
    for tile in tiles:
        tile.label.set_color(BG)
    ends = VGroup(label("3′" if reverse else "5′", -5.10, y, 38, GOLD),
                  label("5′" if reverse else "3′", 5.10, y, 38, GOLD))
    bed = slab(11.70, 1.46, GREY if y == TEMPLATE_ROW else BLUE, 0, y, fill=0.32, stroke=0)
    return bed, tiles, ends


def resolved_strands():
    copy = strand_picture("ACG", COPY_ROW)
    template = strand_picture("ACG".translate(COMPLEMENT)[::-1], TEMPLATE_ROW)
    direction = Arrow(xyz(-5.08, 1.48), xyz(5.08, 1.48), buff=0, color=GOLD, stroke_width=5)
    return copy, template, direction


class S08Reveal(SpokenScene):
    def construct(self):
        panel, plot, peaks, slots, cap, note = paused_readout()
        q = direction_question()
        self.add(panel, plot, peaks, slots, cap, note, q)
        self.at("the copy grows")
        self.play(FadeOut(q), FadeOut(cap), run_time=0.40)
        p = slab(1.85, 0.78, BLUE, -5.27, COPY_ROW, fill=0.68)
        end = label("3′", -4.38, -2.39, 32, GOLD)
        arrow = Arrow(xyz(-4.20, COPY_ROW), xyz(-3.13, COPY_ROW), buff=0, color=GOLD, stroke_width=5)
        self.play(GrowFromEdge(p, LEFT), run_time=0.73)
        self.play(GrowArrow(arrow), run_time=0.70)
        self.at("3' end")
        self.play(FadeIn(end), run_time=0.44)
        self.at("the shortest fragment")
        self.play(peaks[0][0].animate.set_fill(opacity=1), run_time=1.02)
        copy, final_template, direction = resolved_strands()
        bed, tiles, ends = copy
        self.at("first new base")
        self.play(FadeOut(arrow), run_time=0.26)
        self.play(FadeOut(slots[0]), FadeIn(tiles[0], shift=UP * 0.21), run_time=1.03)
        self.at("the new strand reads", lead=0.35)
        self.play(FadeOut(VGroup(p, end)), run_time=0.36)
        self.play(FadeIn(bed), FadeIn(ends), run_time=0.71)
        bed.set_z_index(-1)
        self.at("c g")
        self.play(stagger(*(AnimationGroup(FadeOut(slot), FadeIn(tile, shift=UP * 0.17))
                            for slot, tile in zip(slots[1:], tiles[1:])), lag=0.45),
                  run_time=1.34)
        self.at("its anti -parallel")
        self.play(FadeOut(VGroup(panel, plot, peaks, note)), run_time=0.63)
        top_bed, top_tiles, top_ends = strand_picture("ACG".translate(COMPLEMENT), TEMPLATE_ROW, True)
        links = VGroup(*(Line(xyz(x, -0.55), xyz(x, -0.78), color=GREY, stroke_width=4)
                         for x in STRAND_X))
        self.play(GrowFromEdge(top_bed, RIGHT), run_time=1.14)
        top_bed.set_z_index(-1)
        self.at("pairs opposite")
        self.play(FadeIn(top_ends), run_time=0.53)
        self.play(stagger(*(AnimationGroup(FadeIn(tile, shift=UP * 0.23), Create(link))
                            for tile, link in zip(top_tiles, links)), lag=0.66),
                  run_time=2.39)
        self.at("written 5' to")
        self.play(FadeOut(VGroup(links, top_bed, top_ends)),
                  FadeOut(VGroup(bed, tiles, ends), shift=DOWN * 0.60), run_time=0.37)
        left, _, right = top_tiles
        self.play(left.animate.set_y(1.65), right.animate.set_y(2.98), run_time=0.48)
        self.play(left.animate.set_x(STRAND_X[2]), right.animate.set_x(STRAND_X[0]), run_time=0.74)
        final_bed, _, final_ends = final_template
        final_bed.set_z_index(-1)
        self.play(left.animate.set_y(TEMPLATE_ROW), right.animate.set_y(TEMPLATE_ROW), run_time=0.49)
        template_label = label("Template", 0, 2.49, 34)
        self.play(FadeIn(final_bed), FadeIn(final_ends), FadeIn(template_label),
                  GrowArrow(direction), run_time=0.67)
        self.at("complementing without reversing")
        warning = label("Not TGC", 0, -2.96, 36, RED)
        slash = Line(warning.get_left() + LEFT * 0.04, warning.get_right() + RIGHT * 0.04,
                     color=RED, stroke_width=4).set_z_index(3)
        slash.layout_ok = "covered"  # The line deliberately strikes through this warning.
        backwards = Arrow(direction.get_end(), direction.get_start(), buff=0,
                          color=RED, stroke_width=5)
        self.play(FadeOut(direction), FadeIn(warning), run_time=0.40)
        self.play(GrowArrow(backwards), Create(slash), run_time=1.29)
        self.at("template backwards")
        self.play(FadeOut(VGroup(warning, slash, backwards)), run_time=0.54)
        self.play(GrowArrow(direction), run_time=0.82)
        self.finish()


def long_trace(rough=0, emphasis=False):
    plot = Plot(box=(-5.85, 5.85, 0.19, 2.96), xr=(0, 12), yr=(0, 1), color=GREY)
    peaks = trace_peaks(plot, COPY + "GTACGT", rough=rough)
    if emphasis:
        for peak in peaks[:rough]:
            peak[0].set_fill(opacity=0.87)
    return trace_panel(plot), plot, peaks


def span_bracket(x0, x1, y, color):
    return VGroup(Line(xyz(x0, y), xyz(x1, y), color=color, stroke_width=3),
                  Line(xyz(x0, y), xyz(x0, y + 0.15), color=color, stroke_width=3),
                  Line(xyz(x1, y), xyz(x1, y + 0.15), color=color, stroke_width=3))


def repeated_genome():
    genome = slab(11.7, 1.15, GREY, 0, -2.50, fill=0.55)
    repeats = VGroup(*(boxed_label("?", TEAL, size=34, box=(2.20, 0.84),
                                   fill_opacity=0.77).move_to(xyz(x, -2.50))
                       for x in (-3.85, 3.85)))
    for repeat in repeats:
        repeat.label.set_color(BG)
    return genome, repeats


def ambiguous_read():
    return slab(2.11, 0.55, BLUE, -3.85, -1.33, fill=0.87, stroke=0)


class S09Limits(SpokenScene):
    def construct(self):
        copy, template, direction = resolved_strands()
        for bed, _, _ in (copy, template):
            bed.set_z_index(-1)
        self.add(*copy, *template, direction)
        panel, plot, clean = long_trace()
        self.at("reads are accurate")
        self.play(FadeOut(VGroup(*copy, *template, direction)), run_time=0.53)
        self.play(FadeIn(panel), Create(plot), run_time=0.55)
        self.play(stagger(*(FadeIn(peak) for peak in clean), lag=0.20), run_time=2.56)
        self.at("reads one region")
        length = span_bracket(-5.85, 5.85, -0.29, BLUE)
        self.play(Create(length), run_time=0.95)
        self.at("commonly up to about")
        length_label = label("Schematic: 800 to 1,000 bases", 0, -0.85, 33)
        self.play(FadeIn(length_label), run_time=0.53)
        self.play(stagger(*(peak[0].animate.set_fill(opacity=0.82) for peak in clean), lag=0.25),
                  run_time=2.56)
        self.at("the first few dozen")
        _, _, noisy = long_trace(rough=3)
        start = span_bracket(-5.85, -3.03, -1.43, RED)
        self.play(stagger(*(ReplacementTransform(a, b) for a, b in zip(clean[:3], noisy[:3])),
                          lag=0.51), Create(start), run_time=1.98)
        self.at("often poor")
        poor = label("Poor first few dozen bases", -3.36, -1.94, 30, RED)
        self.play(FadeIn(poor), run_time=0.43)
        self.at("cannot rely on the start")
        self.play(stagger(*(peak[0].animate.set_fill(opacity=0.87) for peak in noisy[:3]), lag=0.52),
                  run_time=1.86)
        self.at("reporting bases")
        self.play(FadeOut(VGroup(length, length_label, start, poor)), run_time=0.31)
        genome, repeats = repeated_genome()
        read = ambiguous_read()
        self.play(GrowFromEdge(genome, LEFT), run_time=0.70)
        self.play(FadeIn(repeats), FadeIn(read, shift=DOWN * 0.37), run_time=0.60)
        self.at("across repeated genome")
        self.play(read.animate.set_x(3.85), run_time=1.14)
        self.play(read.animate.set_x(-3.85), run_time=1.21)
        self.finish()


def genome_span():
    rail = slab(11.70, 1.16, GREY, 0, 0.46, fill=0.60)
    contigs = VGroup(*(slab(1.17, 0.76, BLUE, -5.12 + 1.28 * i, 0.46,
                            fill=0.61 if i % 2 == 0 else 0.46, stroke=0)
                       for i in range(9)))
    return VGroup(rail, contigs)


def genome_scale():
    span = genome_span()
    genome_label = label("Human genome · 3 billion bases", 0, 1.53, 33)
    read = slab(1.38, 0.52, BLUE, -4.42, -0.87, fill=0.88)
    read_label = label("Up to about 1,000 bases per Sanger reaction", 0, -1.80, 32)
    return span, genome_label, read, read_label


class S10Unlocked1977(SpokenScene):
    def construct(self):
        panel, plot, peaks = long_trace(rough=3, emphasis=True)
        for peak in peaks[3:]:
            peak[0].set_fill(opacity=0.82)
        genome, repeats = repeated_genome()
        read = ambiguous_read()
        self.add(panel, plot, peaks, genome, repeats, read)
        self.at("stopped copies reveal")
        self.play(read.animate.move_to(xyz(0, -1.32)), run_time=1.25)
        self.at("in 1977", lead=0.78)
        year = badge("1977", -4.85, 2.83, GOLD, 34)
        phage = label("Phage φX174 · schematic", 2.32, 2.82, 30)
        phage_track = VGroup(*(slab(1.50, 1.32, GREY, -4.20 + i * 1.68, 0.58, fill=0.66)
                               for i in range(6)))
        self.play(FadeOut(VGroup(panel, plot, peaks, repeats, read)), run_time=0.34)
        self.play(ReplacementTransform(genome, phage_track), FadeIn(year), FadeIn(phage), run_time=0.56)
        self.at("published their method", lead=1.44)
        names = label("Sanger, Nicklen & Coulson", -1.95, 1.73, 33)
        copies = VGroup(*(slab(1.21 + i * 1.47, 0.33, BLUE, -5.55 + (1.21 + i * 1.47) / 2,
                               -0.45 - i * 0.46, fill=0.7, stroke=0)
                          for i in range(6)))
        self.play(FadeIn(names), *(GrowFromEdge(copy, LEFT) for copy in copies), run_time=1.35)
        self.at("using phage")
        stamps = VGroup(*(boxed_label(base, BASE[base], size=35, box=(1.00, 0.79),
                                      fill_opacity=0.75).move_to(cell)
                          for base, cell in zip(COPY, phage_track)))
        for stamp in stamps:
            stamp.label.set_color(BG)
        self.play(stagger(*(FadeIn(stamp, shift=DOWN * 0.38) for stamp in stamps), lag=0.37),
                  run_time=2.67)
        self.at("shared half the")
        self.play(FadeOut(copies), run_time=0.34)
        award = slab(10.25, 1.96, GOLD, 0, -1.70, fill=0.30)
        medal = Circle(radius=0.57, stroke_color=GOLD, stroke_width=3,
                       fill_color=GOLD, fill_opacity=0.83).move_to(xyz(-3.93, -1.70))
        self.play(GrowFromCenter(award), GrowFromCenter(medal), run_time=0.62)
        prize = label("1980 Chemistry Nobel", 0.60, -1.30, 34, GOLD)
        self.play(FadeIn(prize), run_time=0.48)
        self.at("his second")
        second = label("Second for Sanger", 0.60, -2.04, 28)
        self.play(FadeIn(second, shift=UP * 0.16), medal.animate.set_fill(opacity=1), run_time=0.45)
        self.at("walter gilbert")
        shared = label("Half shared by Sanger & Gilbert", 0.60, -3.11, 29)
        self.play(FadeIn(shared), run_time=0.55)
        self.at("a human genome")
        span, genome_label, read_tile, read_label = genome_scale()
        self.play(FadeOut(VGroup(year, names, phage, stamps, award, medal, prize, shared, second)),
                  run_time=0.54)
        self.play(ReplacementTransform(phage_track, span), run_time=0.71)
        self.play(FadeIn(genome_label), run_time=0.56)
        self.at("bases from")
        self.play(FadeIn(read_tile, shift=DOWN * 0.62), run_time=0.91)
        self.at("up to about a thousand")
        self.play(FadeIn(read_label), run_time=0.71)
        self.finish()


def horizontal_capillary():
    return slab(5.57, 0.58, BLUE, -3.02, 1.97, fill=0.36)


def fragment_tiles(data, height=0.23):
    return VGroup(*(slab(w, height, BASE[b], x, y, fill=0.83, stroke=0)
                    for b, w, x, y in data))


def shotgun_fragments():
    fragments = VGroup()
    widths = (1.83, 1.76, 1.75, 1.54)
    positions = ((1.98, -0.33), (4.84, -0.52), (2.22, -1.33), (4.96, -1.44))
    for i, (w, (x, y)) in enumerate(zip(widths, positions)):
        body = slab(w, 0.33, BLUE, x, y, fill=0.47, stroke=0)
        ends = fragment_tiles([(base, 0.29, x + side * w * 0.34, y)
                               for base, side in zip("ACGTA"[i:i + 2], (-1, 1))])
        fragments.add(VGroup(body, ends))
    centers = [1.58]
    for left, right in zip(widths, widths[1:]):
        centers.append(centers[-1] + (left + right) * 0.34)
    return fragments, centers


def assembly_monitor():
    bezel = slab(1.41, 0.69, GREY, 3.26, -2.07, fill=0.76)
    glass = slab(1.18, 0.47, BG, 3.26, -2.06, fill=1, stroke=0)
    reads = fragment_tiles([("A", 0.35, 3.06, -2.00), ("C", 0.38, 3.39, -2.13)], height=0.07)
    neck = slab(0.18, 0.16, GREY, 3.26, -2.45, fill=0.84, stroke=0)
    foot = slab(0.67, 0.08, GREY, 3.26, -2.55, fill=0.84, stroke=0)
    return VGroup(neck, foot, bezel, glass, reads)


def finished_genome():
    rail = slab(11.7, 1.36, GREY, 0, -0.48, fill=0.42)
    boundaries = (-5.68, -3.30, -2.64, -0.73, -0.07, 1.27, 1.93, 3.70, 4.36, 5.68)
    sequence = VGroup(*(slab(right - left, 0.97, BLUE, (left + right) / 2, -0.48,
                             fill=0.81, stroke=0)
                        for left, right in zip(boundaries[::2], boundaries[1::2])))
    gaps = VGroup(*(span_bracket(left, right, -1.47, RED)
                    for left, right in zip(boundaries[1:-1:2], boundaries[2::2])))
    return rail, sequence, gaps


class S11UnlockedGenome(SpokenScene):
    def construct(self):
        span, genome_label, read, read_label = genome_scale()
        self.add(span, genome_label, read, read_label)
        self.at("both february 2001")
        self.play(FadeOut(VGroup(genome_label, read_label)), run_time=0.43)
        year = badge("February 2001", 0, 3.05, GOLD, 33)
        self.play(FadeIn(year), run_time=0.63)
        self.at("mostly fluorescent capillary")
        cap = horizontal_capillary()
        trace = Plot(box=(0.10, 5.82, 1.58, 2.40), xr=(0, 6), yr=(0, 1), color=GREY)
        peaks = trace_peaks(trace, COPY)
        packets = fragment_tiles([(b, 0.25 + i * 0.03, -2.86 - i * 0.48, 1.97)
                                  for i, b in enumerate(COPY)])
        self.play(FadeIn(cap), FadeIn(packets), Create(trace), run_time=0.56)
        self.play(packets.animate.shift(RIGHT * 1.92), run_time=1.06, rate_func=linear)
        self.play(stagger(*(AnimationGroup(FadeOut(packet, shift=RIGHT * 0.35), FadeIn(peak))
                            for packet, peak in zip(packets, peaks)), lag=0.50), run_time=1.38)
        self.at("international human genome")
        comparison = TwoPanel("Public consortium", "Celera Genomics", top=1.15,
                              bottom=-2.70, width=12.6, size=32)
        comparison.left_frame.set_fill(BLUE, 0.14)
        comparison.right_frame.set_fill(GOLD, 0.16)
        mapping = slab(5.21, 0.49, GREY, -3.26, -0.48, fill=0.65)
        map_first = label("Map the clones first", -3.26, 0.12, 29)
        clones = VGroup(*(slab(1.60, 0.46, BLUE, x, -1.18, fill=0.72)
                          for x in (-5.05, -3.26, -1.47)))
        self.play(FadeOut(VGroup(span, read)), FadeIn(comparison.left_frame), run_time=0.65)
        self.play(FadeIn(comparison.left_head), GrowFromEdge(mapping, LEFT), run_time=1.22)
        self.at("mapped large clones", lead=0.37)
        self.play(FadeIn(clones, shift=UP * 0.21), FadeIn(map_first), run_time=0.49)
        self.at("sequenced their fragments")
        clone_reads = fragment_tiles([("A", 0.76, -3.47, -1.77), ("C", 0.62, -3.03, -2.03),
                                      ("G", 0.65, -3.29, -2.28)], height=0.19)
        self.play(clones[1].animate.stretch_to_fit_height(1.51).set_y(-1.67).set_fill(BLUE, 0.24),
                  run_time=0.53)
        self.play(stagger(*(GrowFromEdge(tile, LEFT) for tile in clone_reads), lag=0.47),
                  run_time=1.22)
        self.at("celera genomics", lead=0.54)
        scattered, centers = shotgun_fragments()
        self.play(FadeIn(comparison.right_frame), run_time=0.42)
        self.play(FadeIn(comparison.right_head), run_time=0.42)
        self.play(stagger(*(FadeIn(tile, shift=DOWN * 0.24) for tile in scattered)),
                  run_time=0.77)
        self.at("whole genome shotgun")
        shotgun = caption("Whole-genome shotgun sequencing", size=30, y=-3.27).set_x(2.20)
        self.play(FadeIn(shotgun), run_time=0.58)
        monitor = assembly_monitor()
        self.play(GrowFromCenter(monitor), run_time=0.75)
        self.at("assembling fragments")
        self.play(stagger(*(tile.animate.move_to(xyz(x, -0.56 - 0.40 * (i % 2)))
                            for i, (tile, x) in enumerate(zip(scattered, centers))),
                          lag=0.22), run_time=2.22)
        assembly = slab(4.86, 0.24, BLUE, 3.25, -1.48, fill=0.76, stroke=0)
        self.play(GrowFromEdge(assembly, LEFT), run_time=1.04)
        self.at("consortium's 2004")
        self.play(FadeOut(VGroup(comparison.right_frame, comparison.right_head,
                                 scattered, assembly, monitor, shotgun, cap, trace, peaks)),
                  FadeOut(map_first), run_time=0.54)
        self.play(swap(year, badge("2004", 0, 3.05, GOLD, 33), run_time=0.72))
        rail, sequence, gaps = finished_genome()
        self.play(FadeOut(VGroup(comparison.left_frame, comparison.left_head, clones, clone_reads)),
                  ReplacementTransform(mapping, rail), run_time=0.86)
        self.at("covered about 99")
        self.play(stagger(*(GrowFromEdge(block, LEFT) for block in sequence), lag=0.30),
                  run_time=1.44)
        coverage = label("About 99% covered", 0, 0.97, 33, BLUE)
        euchromatin = label("Gene-rich euchromatin", 0, 1.68, 32)
        self.play(FadeIn(coverage), FadeIn(scope_tag()), run_time=0.44)
        self.at("gene -rich euchromatin")
        self.play(FadeIn(euchromatin), run_time=0.57)
        self.at("with gaps")
        self.play(Create(gaps), FadeIn(label("Gaps remain", 0, -2.08, 32, RED)), run_time=0.55)
        self.finish()


class S12End(EndCard):
    LINE = "Stopping copies at known bases turns DNA order into fragment length."
