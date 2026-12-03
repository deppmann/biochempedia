"""Bulk RNA sequencing, from a population of cells to counts and splice junctions."""
from bp_parts import *
from bp_style import EndCard

config.background_color = BG

# GREY: genome and cell structure. BLUE: sequencing and active transcription.
# YELLOW: RNA. PURPLE: cDNA and mapped reads. TEAL / ORANGE: cell of origin.
# GREEN: translation. RED: RNA loss or inhibition. GOLD: the prediction.
PURPLE = "#B58CD9"
ORANGE = "#F29E4C"
STAGES = ("Transcription", "Accumulated RNA", "Translation")
STAGE_COLORS = (BLUE, YELLOW, GREEN)
STAGE_X = (-4.26, 0, 4.26)
TRACK_Y = -2.32
GENES = ((-2.65, -1.23, 0.19), (2.30, 3.72, 5.14))
COUNTS = (4, 2)
DETAIL_EXONS = (-5.1, -2.93, -0.76)
QUESTION = "Does more RNA prove faster transcription?"
QUESTION_STYLE = dict(y=-3.15, size=39, max_w=10.1)


def pt(x, y):
    return np.array([x, y, 0.0])


def label(text, x, y, size=31, color=TEXT, **kwargs):
    return T(text, size, color, **kwargs).move_to(pt(x, y))


def capsule(w, h, color, fill=0.30, stroke=2):
    return RoundedRectangle(
        width=w, height=h, corner_radius=min(0.26, h * 0.43),
        stroke_color=color, stroke_width=stroke, fill_color=color, fill_opacity=fill,
    )


def schematic():
    return scope_tag(size=28, color=TEXT)


def stage_plate(x, color, active):
    return capsule(3.86, 0.7, color if active else GREY,
                   0.27 if active else 0.10, 2.7 if active else 1.4).move_to(pt(x, 3.10))


def pipeline(*active):
    return VGroup(*[
        VGroup(stage_plate(x, color, i in active), label(name, x, 3.10, 30))
        for i, (name, x, color) in enumerate(zip(STAGES, STAGE_X, STAGE_COLORS))
    ])


def show_stage(scene, stages, *active, seconds=0.7):
    scene.play(*[
        Transform(group[0], stage_plate(x, color, i in active))
        for i, (group, x, color) in enumerate(zip(stages, STAGE_X, STAGE_COLORS))
    ], run_time=seconds)


def cell(x, y, color, i):
    outline = Ellipse(width=1.75, height=1.20, color=color, fill_opacity=0.47,
                      stroke_width=2.5).rotate((-1) ** i * 0.15)
    nucleus = Ellipse(width=0.72, height=0.51, color=color, fill_opacity=0.56,
                      stroke_width=1.6).rotate((-1) ** i * 0.13)
    return VGroup(outline, nucleus).move_to(pt(x, y))


def population():
    """Two tissue cell groups. The same silhouettes carry the hook into library preparation."""
    return VGroup(*[
        VGroup(*[cell(x, y, color, i) for i, (x, y) in enumerate(spots)])
        for color, spots in (
            (TEAL, ((-5.45, 1.60), (-3.74, 1.59), (-4.60, 0.64))),
            (ORANGE, ((-5.48, -0.29), (-3.76, -0.29), (-4.62, -1.21))),
        )
    ])


def exon_row(xs, y, width, height, colors, fill=0.9):
    return VGroup(*[
        capsule(width, height, color, fill, 1.8).move_to(pt(x, y))
        for x, color in zip(xs, colors)
    ])


def genome():
    """Full genome view. Exon centers and the read-pileup baseline are shared across scenes."""
    backbone = Line(pt(-6.27, TRACK_Y), pt(6.27, TRACK_Y), color=GREY, stroke_width=4)
    exons = exon_row(sum(GENES, ()), TRACK_Y, 0.88, 0.48, (BLUE,) * 3 + (TEAL,) * 3, 0.67)
    return VGroup(backbone, exons)


def lane(x, y, width, height, color=PURPLE):
    return capsule(width, height, color, 0.20, 1.9).move_to(pt(x, y))


def count_lanes():
    return VGroup(lane(GENES[0][1], -0.05, 2.42, 3.58),
                  lane(GENES[1][1], -0.05, 2.42, 3.58))


def ribbon(x, y, width=1.5, color=YELLOW, height=0.28):
    return capsule(width, height, color, 0.92, 0).move_to(pt(x, y))


def mature_message(x, y, widths=(0.70, 0.42, 0.68)):
    blocks = VGroup(*[ribbon(0, 0, width, height=0.30) for width in widths])
    return blocks.arrange(RIGHT, buff=0.06).move_to(pt(x, y))


def hook_messages():
    records = ((-1.30, 1.11, (0.68, 0.40, 0.66)), (-0.94, 0.48, (0.68, 0.66)),
               (-1.26, -0.17, (0.68, 0.40, 0.66)), (3.73, 0.70, (0.65, 0.54, 0.61)))
    return VGroup(*[mature_message(x, y, widths) for x, y, widths in records])


def read_pile(x, n, *, bottom=TRACK_Y + 0.56, width=2.04, step=0.405):
    return VGroup(*[
        ribbon(x + (i % 3 - 1) * 0.07, bottom + (i + 0.5) * step,
               width - 0.16 * (i % 3), PURPLE, height=step * 0.72)
        for i in range(n)
    ])


def mapped_piles():
    return VGroup(*[read_pile(xs[1], n) for xs, n in zip(GENES, COUNTS)])


def junction(x0, x1, y, rise, color=PURPLE, width=7):
    """Schematic bridge computed from the donor and acceptor positions."""
    points = [pt(x0 + (x1 - x0) * f, y + 4 * rise * f * (1 - f))
              for f in np.linspace(0, 1, 25)]
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(points)


def gene_view():
    return lane(-2.93, -0.41, 6.78, 4.76, BLUE)


def detailed_gene(xs=DETAIL_EXONS, y=TRACK_Y, colors=(BLUE, BLUE, BLUE)):
    baseline = Line(pt(xs[0] - 1.03, y), pt(xs[-1] + 1.03, y), color=GREY, stroke_width=4)
    return VGroup(baseline, exon_row(xs, y, 1.18, 0.58, colors, 0.75))


def launch_reads(scene, reads, start, seconds):
    scene.play(LaggedStart(*[
        FadeIn(read, target_position=start) for read in reads
    ], lag_ratio=0.30), run_time=seconds)


class S01Hook(SpokenScene):
    def construct(self):
        stages, cells, track = pipeline(), population(), genome()
        lanes = count_lanes()
        self.add(stages, cells, schematic())

        self.at("how do biologists")
        self.play(Create(track[0]), LaggedStart(*[GrowFromCenter(exon) for exon in track[1]],
                                              lag_ratio=0.12), run_time=1.53)
        self.at("a whole cell")
        self.play(FadeIn(lanes), run_time=1.08)
        marks = VGroup(*[
            VGroup(*[ribbon(c.get_x() + dx, c.get_y(), 0.17, TEXT, 0.11)
                     for dx in (-0.20, 0, 0.20)]) for tissue in cells for c in tissue
        ])
        self.at("cells share one", lead=1.48)
        self.play(LaggedStart(*[
            FadeIn(mark, target_position=pt(GENES[0][1], TRACK_Y + 0.27))
            for mark in marks
        ], lag_ratio=0.21), *[
            exon.animate.set_fill(TEXT, opacity=0.86).set_stroke(TEXT, width=2)
            for exon in track[1]
        ], run_time=2.04)
        self.at("tissues turn on")
        self.play(LaggedStart(*[
            exon.animate.set_fill(color, opacity=opacity).set_stroke(color, width=1.8)
            for exon, color, opacity in zip(track[1], (BLUE,) * 3 + (TEAL,) * 3,
                                            (1.0, 0.94, 0.70, 0.75, 0.91, 0.58))
        ], lag_ratio=0.28), run_time=1.67)
        messages = hook_messages()
        launch_reads(self, messages[:3], pt(GENES[0][1], TRACK_Y + 0.37), 1.48)

        self.at("sequencing their RNA")
        launch_reads(self, messages[3:], pt(GENES[1][1], TRACK_Y + 0.37), 1.35)
        self.at("have messages")
        self.play(FadeOut(marks), run_time=0.42)
        self.at("and which versions")
        self.play(Indicate(messages[1], color=YELLOW, scale_factor=1.12), run_time=0.85)
        self.finish()


class S02Title(TitleCard):
    LESSON = "Bulk RNA sequencing"
    TITLE = "Reading Which Genes a Cell Population Uses"

    def construct(self):
        stages, cells, track = pipeline(), population(), genome()
        self.add(stages, cells, track, schematic())
        title = T(self.TITLE.replace(" a Cell", "\na Cell"), 49, font=TITLE_FONT, line_spacing=0.86)
        title.move_to(pt(1.98, 0.35))
        rule = Line(pt(0.99, -0.72), pt(2.97, -0.72), color=GOLD, stroke_width=4)
        self.play(FadeIn(title), Create(rule), run_time=0.53)
        self.wait(1.04)
        self.play(FadeOut(title), FadeOut(rule), run_time=0.43)


class S03Rnaseq(SpokenScene):
    def construct(self):
        cells, track, stages, lanes = population(), genome(), pipeline(), count_lanes()
        self.add(cells, track, stages, schematic())

        self.at("bulk RNA sequencing")
        self.play(FadeIn(lanes), run_time=1.15)
        self.at("a cell population")
        population_brace = Brace(cells, LEFT, buff=0.14, color=TEAL, stroke_width=2)
        self.play(GrowFromCenter(population_brace), LaggedStart(*[
            cell_body[0].animate.set_fill(color, opacity=0.73)
            for group, color in zip(cells, (TEAL, ORANGE)) for cell_body in group
        ], lag_ratio=0.23), run_time=1.64)

        self.at("collect mature messenger", lead=0.55)
        messages = VGroup(*[
            mature_message(x, y, widths)
            for x, y, widths in ((-1.23, 1.02, (0.68, 0.44, 0.68)), (-1.23, 0.32, (0.68, 0.68)),
                                 (3.72, 1.02, (0.62, 0.47, 0.59)), (3.72, 0.32, (0.62, 0.59)))
        ])
        self.play(FadeOut(population_brace), LaggedStart(*[
            FadeIn(msg, target_position=pt(-3.76, 1.59 if i % 2 == 0 else -0.29))
            for i, msg in enumerate(messages)
        ], lag_ratio=0.24), run_time=2.1)
        mrna = label("mRNA", -1.23, 2.10, color=YELLOW)
        self.at("or mRNA")
        self.play(FadeIn(mrna), run_time=0.43)

        self.at("copy it into", lead=0.43)
        copies = VGroup(*[
            ribbon(m.get_x(), m.get_y() - 0.34, m.width, PURPLE, 0.18) for m in messages
        ])
        self.play(LaggedStart(*[GrowFromCenter(c) for c in copies], lag_ratio=0.35), run_time=2.0)
        cdna = label("cDNA", -1.23, 2.10, color=PURPLE)
        self.at("or cDNA")
        self.play(swap(mrna, cdna, run_time=0.65), FadeOut(messages), run_time=0.65)

        self.at("sequence short")
        fragments = VGroup(*[
            ribbon(c.get_x() + dx, c.get_y(), 0.41, PURPLE, 0.18)
            for c, offsets in zip(copies, ((-0.65, 0.0, 0.65), (-0.34,), (-0.45, 0.45), ()))
            for dx in offsets
        ])
        self.play(FadeOut(copies), LaggedStart(*[GrowFromCenter(f) for f in fragments],
                                             lag_ratio=0.24), run_time=1.65)
        self.at("map each read", lead=0.42)
        piles = mapped_piles()
        destinations = VGroup(*piles[0], *piles[1])
        self.play(FadeOut(cdna), LaggedStart(*[
            Transform(f, dest) for f, dest in zip(fragments, destinations)
        ], lag_ratio=0.33), run_time=3.0)
        self.remove(*fragments)
        self.add(piles)

        self.at("stacked on a gene")
        self.play(FadeOut(cells), run_time=0.65)
        show_stage(self, stages, 1, seconds=1.0)
        self.finish()


class S04Junctions(SpokenScene):
    def construct(self):
        stages, track, lanes, piles = pipeline(1), genome(), count_lanes(), mapped_piles()
        self.add(stages, track, lanes, piles, schematic())
        detail, view = detailed_gene(), gene_view()

        self.at("mapped reads also")
        self.play(FadeOut(lanes), FadeOut(piles), run_time=0.61)
        self.play(FadeIn(view), ReplacementTransform(track, detail), run_time=2.13)

        self.at("exons are the kept")
        exon_label = place_label(T("Exons", 32, BLUE), detail[1], dirs=(DOWN,), buff=0.25)
        self.play(LaggedStart(*[exon.animate.set_fill(opacity=1) for exon in detail[1]],
                             lag_ratio=0.31), run_time=1.1)
        self.play(FadeIn(exon_label), run_time=0.37)
        self.at("joined into mature")
        joined = mature_message(-2.93, 1.46, (1.13, 1.13, 1.13))
        self.play(LaggedStart(*[
            FadeIn(block, target_position=exon.get_center())
            for exon, block in zip(detail[1], joined)
        ], lag_ratio=0.32), run_time=1.8)

        self.at("reads bridging two", lead=0.48)
        self.play(FadeOut(exon_label), FadeOut(joined), run_time=0.43)
        a, b, c = DETAIL_EXONS
        y = TRACK_Y + 0.29
        bridges = VGroup(junction(a - 0.17, b - 0.17, y, 1.43),
                         junction(a + 0.19, b + 0.20, y, 1.94),
                         junction(a + 0.35, c, y, 3.33, ORANGE))
        self.play(LaggedStart(*[Create(read) for read in bridges], lag_ratio=0.56), run_time=3.14)

        self.at("comparing those junction", lead=0.53)
        head = label("Middle exon inclusion", 3.31, 1.31, 32, YELLOW)
        count = label("2 of 3 junction reads", 3.31, -0.85, 29)
        well = lane(3.31, 0.29, 4.70, 0.69)
        fill = VGroup(*[
            capsule(1.38, 0.43, color, 0.9, 0).move_to(well.get_center() + RIGHT * dx)
            for dx, color in ((-1.48, PURPLE), (0, PURPLE), (1.48, ORANGE))
        ])
        self.play(FadeIn(well), FadeIn(head), run_time=0.59)
        self.play(LaggedStart(*[
            GrowFromCenter(block) for block in fill
        ], lag_ratio=0.43), run_time=1.20)
        self.play(FadeIn(count), run_time=0.45)
        self.at("an exon", lead=-0.88)
        self.play(FadeOut(VGroup(bridges, head, count, well, fill)), run_time=0.24)
        self.play(FadeOut(view), ReplacementTransform(detail, track), FadeIn(piles), run_time=0.46)
        self.finish()


def flow_arrow(x0, x1, color, thickness=0.16):
    y, shoulder = -0.14, x1 - 0.52
    return Polygon(pt(x0, y + thickness), pt(shoulder, y + thickness),
                   pt(shoulder, y + thickness * 1.8), pt(x1, y),
                   pt(shoulder, y - thickness * 1.8), pt(shoulder, y - thickness),
                   pt(x0, y - thickness), color=color, fill_opacity=0.95, stroke_width=0)


def flow_arrows():
    return VGroup(flow_arrow(-5.83, -2.77, BLUE), flow_arrow(0.38, 4.45, RED, 0.23))


def question_marks():
    return VGroup(label("?", -4.22, 0.57, 47, BLUE), label("?", 2.04, 0.57, 47, RED))


def prediction():
    return question_card(QUESTION, **QUESTION_STYLE)


def prediction_picture(n=8, marks=True):
    """This builder is also the held prediction frame."""
    stages, track, well = pipeline(1), genome(), lane(GENES[0][1], -0.05, 2.42, 3.58)
    pile, arrows = read_pile(GENES[0][1], n), flow_arrows()
    parts = VGroup(stages, track, well, pile, arrows, schematic())
    if marks:
        well.set_fill(PURPLE, opacity=0.48)
        parts.add(question_marks())
    return parts


class S05PredictQ(SpokenScene):
    def construct(self):
        stages, track, well, pile, arrows, tag = prediction_picture(n=4, marks=False)
        second = read_pile(GENES[1][1], COUNTS[1])
        self.add(stages, track, pile, second, tag)
        self.at("test what an RNA")
        self.play(FadeOut(second), FadeIn(well), run_time=0.90)

        self.at("reads for one gene")
        added = read_pile(GENES[0][1], 8)[4:]
        self.play(LaggedStart(*[GrowFromCenter(read) for read in added], lag_ratio=0.44), run_time=2.14)
        self.at("does that prove")
        question, marks = prediction(), question_marks()
        self.play(FadeIn(question), GrowFromEdge(arrows[0], LEFT), run_time=1.08)
        self.at("being transcribed faster")
        self.play(FadeIn(marks[0]), run_time=0.50)
        self.at("could another step")
        self.play(GrowFromEdge(arrows[1], LEFT),
                  Succession(Wait(1.27), FadeIn(marks[1], run_time=0.81)),
                  run_time=2.30, rate_func=linear)
        self.at("raise its level", lead=-1.43)
        self.play(well.animate.set_fill(PURPLE, opacity=0.48), run_time=0.41)
        self.finish()


class S06PredictPause(PredictPause):
    QUESTION = QUESTION
    CARD = QUESTION_STYLE

    def backdrop(self):
        return prediction_picture()

    def construct(self):
        # The supplied 4.5-second WAV holds the question and the exact preceding picture.
        self.add(self.backdrop(), prediction())
        self.wait(self.narration_s)


def assay_nucleus():
    shell = Ellipse(width=3.28, height=3.18, color=BLUE, stroke_width=3,
                    fill_color=BLUE, fill_opacity=0.27).move_to(pt(-4.41, -0.18))
    dna = VGroup(*[
        ribbon(-4.41, -0.71 + i * 0.55, width, PURPLE, 0.17)
        for i, width in enumerate((1.56, 2.38, 1.91))
    ])
    return VGroup(shell, dna)


def assay_rows():
    rows = VGroup()
    for y in (0.03, -1.20):
        bed = lane(1.95, y, 6.42, 0.90, BLUE)
        dna = Line(pt(-0.92, y), pt(4.82, y), color=PURPLE, stroke_width=5)
        enzyme = capsule(0.75, 0.64, BLUE, 0.88, 2).move_to(pt(0.54, y))
        rows.add(VGroup(bed, dna, enzyme))
    return rows


class S07Runon(SpokenScene):
    def construct(self):
        stages, track, well, pile, arrows, tag = prediction_picture(marks=False)
        self.add(stages, track, well, pile, arrows, tag)
        self.at("now")
        self.play(*[FadeOut(read) for read in pile[4:]], run_time=0.59)

        self.at("slower breakdown")
        slows = flow_arrow(0.38, 2.24, RED, 0.13)
        self.play(Transform(arrows[1], slows), run_time=0.78)
        rate_labels = VGroup(label("Same transcription", -4.43, 0.60, 29, BLUE),
                             label("Slower breakdown", 2.48, 0.60, 30, RED))
        self.play(FadeIn(rate_labels), run_time=0.37)
        self.at("also raise the level")
        self.play(LaggedStart(*[GrowFromCenter(read) for read in pile[4:]], lag_ratio=0.45), run_time=1.88)

        self.at("accumulated message", lead=0.49)
        self.play(FadeOut(rate_labels[1]), FadeOut(arrows[1]), run_time=0.6)
        self.play(well.animate.set_fill(YELLOW, opacity=0.32).set_stroke(YELLOW, width=2.1),
                  run_time=1.17)
        self.at("not how fast")
        self.play(FadeOut(VGroup(rate_labels[0], arrows[0])), run_time=0.85)

        self.at("measure active transcription")
        self.play(FadeOut(VGroup(well, pile, track)), run_time=0.55)
        show_stage(self, stages, 0)
        cells = population()
        self.play(FadeIn(cells), run_time=0.73)
        assay = label("Nuclear run-on", 2.0, 1.83, 40, BLUE)
        self.at("run a nuclear")
        self.play(FadeIn(assay), run_time=0.60)

        self.at("isolated nuclei", lead=0.43)
        nucleus = assay_nucleus()
        self.play(ReplacementTransform(cells, nucleus), run_time=1.12)
        feed = VGroup(*[
            Dot(pt(x, y), radius=0.105, color=YELLOW)
            for x, y in ((-5.03, 0.61), (-4.33, 0.88), (-3.70, 0.54), (-4.08, 0.37))
        ])
        self.at("labeled nucleotides")
        self.play(LaggedStart(*[FadeIn(dot, shift=DOWN * 0.9) for dot in feed],
                             lag_ratio=0.39), run_time=1.47)
        self.at("polymerases already")
        rows = assay_rows()
        self.play(FadeIn(rows), run_time=0.77)
        progress = ValueTracker(0)
        wells = lane(-4.41, -2.24, 3.90, 0.45, BLUE)
        gauge = always_redraw(lambda: ribbon(
            wells.get_left()[0] + 0.14 + 1.80 * progress.get_value(), -2.24,
            max(0.01, 3.60 * progress.get_value()), BLUE, 0.24
        ))
        gauge_label = label("Active transcription", -4.41, -2.91, 28, BLUE)
        self.at("extend RNAs", lead=0.42)
        tails = VGroup(*[ribbon(1.80, row.get_y() + 0.21, 1.83, YELLOW, 0.21) for row in rows])
        self.play(FadeIn(wells), FadeIn(gauge_label), run_time=0.35)
        self.add(gauge)
        self.play(*[GrowFromEdge(tail, LEFT) for tail in tails],
                  *[row[2].animate.shift(RIGHT * 1.94) for row in rows],
                  progress.animate.set_value(0.72), run_time=1.88)

        self.at("the inhibitor")
        drop = Dot(pt(0.73, 1.06), radius=0.18, color=RED)
        inhibitor = label("α-amanitin", 2.05, 1.06, 30, RED)
        self.play(FadeIn(drop, shift=DOWN * 0.38), FadeIn(inhibitor), run_time=0.68)
        self.at("with controls", lead=0.31)
        stopped = label("Sensitive", 4.24, 0.77, 28, RED)
        resistant = label("Resistant", 4.12, -1.92, 28, BLUE)
        self.play(FadeOut(drop), rows[0][2].animate.set_fill(RED, 0.90).set_stroke(RED, 2),
                  FadeIn(stopped), run_time=0.63)
        self.play(FadeIn(resistant), rows[1][2].animate.shift(RIGHT * 1.0),
                  Transform(tails[1], ribbon(2.37, rows[1].get_y() + 0.21, 2.96, YELLOW, 0.21)),
                  run_time=1.58)
        self.finish()


RIBOSOME_ROWS = (0.70, -0.68)


def message_rows():
    return VGroup(*[ribbon(-0.15, y, 8.35, YELLOW, 0.33) for y in RIBOSOME_ROWS])


def ribosome(x, y):
    body = Ellipse(width=1.18, height=0.67, color=GREEN, fill_opacity=0.92,
                   stroke_width=2.5).move_to(pt(x, y + 0.25))
    small = Ellipse(width=0.82, height=0.36, color=GREEN, fill_opacity=0.47,
                    stroke_width=1.7).move_to(pt(x, y - 0.18))
    return VGroup(body, small)


def translation_lanes():
    return VGroup(*[lane(-0.12, y + 0.08, 11.82, 1.22, GREEN) for y in RIBOSOME_ROWS])


def translation_picture():
    return message_rows(), VGroup(*[
        VGroup(*[ribosome(x, y) for x in xs])
        for y, xs in zip(RIBOSOME_ROWS, ((-2.82, -0.39, 2.16), (-1.71, 1.02)))
    ])


class S08Limits(SpokenScene):
    def construct(self):
        stages, track = pipeline(0), genome()
        self.add(stages, track, schematic())
        self.at("two more limits")
        whole = ribbon(0.03, 0.48, 8.54, YELLOW, 0.45)
        start_bed = lane(0.03, 0.48, 10.2, 1.48, BLUE)
        self.play(FadeIn(start_bed), GrowFromEdge(whole, RIGHT), run_time=1.36)

        self.at("ordinary RNA sequencing")
        show_stage(self, stages, 1)
        body = ribbon(0.62, 0.48, 7.36, YELLOW, 0.45)
        fuzzy = VGroup(*[
            capsule(w, 0.42, YELLOW, opacity, 0).move_to(pt(-3.12 - w / 2, 0.48))
            for w, opacity in ((1.30, 0.13), (1.04, 0.20), (0.76, 0.34), (0.43, 0.49))
        ])
        self.play(ReplacementTransform(whole, body), LaggedStart(*[FadeIn(f) for f in fuzzy],
                                                                 lag_ratio=0.26), run_time=1.60)
        self.at("map where a", lead=0.45)
        trim = DashedLine(pt(-3.83, 0.09), pt(-3.83, 0.97), color=RED, stroke_width=4, dash_length=0.11)
        start_label = label("5′ end imprecise", -3.65, 1.58, 33, YELLOW)
        self.play(Create(trim), run_time=0.56)
        self.play(FadeIn(start_label), run_time=0.47)

        self.at("second having", lead=0.32)
        self.play(FadeOut(VGroup(fuzzy, trim, start_label, start_bed)), run_time=0.55)
        messages, ribosomes = translation_picture()
        self.play(ReplacementTransform(body, messages[0]), GrowFromEdge(messages[1], LEFT),
                  run_time=1.35)
        self.at("makes protein")
        beds = translation_lanes()
        self.play(FadeIn(beds.set_z_index(-1)), run_time=0.42)
        show_stage(self, stages, 2, seconds=1.05)

        self.at("pair mRNA sequencing")
        show_stage(self, stages, 1, 2)
        self.at("ribosome profiling", lead=0.45)
        title = label("Ribosome profiling", -0.15, 1.85, 35, GREEN)
        self.play(LaggedStart(*[
            FadeIn(r, shift=RIGHT * 0.83) for row in ribosomes for r in row
        ], lag_ratio=0.20), run_time=1.37)
        self.play(FadeIn(title), run_time=0.45)
        totals = [ValueTracker(0), ValueTracker(0)]
        self.at("counting ribosomes", lead=0.34)
        tallies = VGroup(*[
            counter("{:.0f}", tracker, pt(5.20, y), 36, GREEN)
            for tracker, y in zip(totals, RIBOSOME_ROWS)
        ])
        self.add(tallies)
        self.play(*[r.animate.shift(RIGHT * 0.46) for row in ribosomes for r in row],
                  *[tracker.animate.set_value(len(row)) for tracker, row in zip(totals, ribosomes)],
                  run_time=1.72)
        self.play(FadeOut(title), run_time=0.49)
        self.finish()


CHART_X = (0.66, 1.92, 3.22)
CHART_COLORS = (YELLOW, GREEN, BLUE)
CHART_VALUES = (0.60, 0.95)


def chart_bar(plot, x, value, color):
    base, top = plot.pt(x, 0), plot.pt(x, value)
    h = max(0.008, top[1] - base[1])
    return capsule(2.53, h, color, 0.72, 2.4).move_to(base + UP * h / 2)


def guo_chart():
    plot = Plot(box=(-5.63, 6.21, -2.25, 1.40), xr=(0, 3.88), yr=(0, 1),
                yticks=[(0, "0%"), (1, "100%")], size=28)
    names = VGroup(*[
        T(name, 28, color).move_to(plot.pt(x, 0) + DOWN * 0.41)
        for x, name, color in zip(CHART_X, ("mRNA amount", "Ribosomes per mRNA", "Protein synthesis"), CHART_COLORS)
    ])
    vals = [ValueTracker(initial) for initial in (1, 1, 0)]
    bars = VGroup(*[
        always_redraw(lambda x=x, v=v, col=col: chart_bar(plot, x, v.get_value(), col))
        for x, v, col in zip(CHART_X, vals, CHART_COLORS)
    ])
    nums = VGroup(*[
        counter("{:.0%}", v, plot.pt(x, 1) + UP * 0.34, 32, col)
        for x, v, col in zip(CHART_X, vals, CHART_COLORS)
    ])
    return plot, names, vals, bars, nums


class S09UnlockedGuo(SpokenScene):
    def construct(self):
        stages, track = pipeline(1, 2), genome()
        messages, ribosomes = translation_picture()
        ribosomes.shift(RIGHT * 0.46)
        beds = translation_lanes()
        tag = schematic()
        tallies = VGroup(*[
            M(str(len(row)), 36, GREEN).move_to(pt(5.20, y))
            for row, y in zip(ribosomes, RIBOSOME_ROWS)
        ])
        self.add(beds, stages, track, messages, ribosomes, tag, tallies)

        self.at("with both")
        citation = label("Guo and colleagues", -0.15, 2.32, 37)
        self.play(FadeIn(citation), run_time=0.71)
        self.at("studied targets", lead=0.45)
        small_rna = ribbon(0.19, 1.62, 0.79, YELLOW, 0.19)
        self.play(FadeOut(tallies), beds[0].animate.set_fill(YELLOW, opacity=0.29),
                  FadeIn(small_rna, target_position=pt(3.28, 1.82)), run_time=1.88)
        name = label("microRNA", 1.60, 1.73, 29, YELLOW)
        self.at("small RNAs")
        self.play(FadeIn(name), run_time=0.46)
        self.at("lower a message's")
        self.play(small_rna.animate.move_to(pt(1.30, RIBOSOME_ROWS[0])),
                  messages[0].animate.set_fill(YELLOW, 0.39),
                  ribosomes[0].animate.set_opacity(0.47), run_time=1.32)
        models = label("HeLa cells & mouse neutrophils", -0.15, -1.57, 34)
        self.at("they worked in")
        self.play(FadeIn(models), run_time=0.60)
        self.at("mouse neutrophils")
        self.play(FadeOut(VGroup(beds, messages, ribosomes, small_rna, name)), run_time=1.05)

        formula = caption("Protein synthesis = mRNA amount × ribosomes per mRNA",
                          size=33, y=-3.25).move_to(pt(0, -3.21))
        self.at("protein synthesis equals", lead=0.45)
        self.play(FadeOut(VGroup(citation, models, track, tag)), run_time=0.62)
        self.play(FadeIn(formula), run_time=0.62)
        plot, names, vals, bars, nums = guo_chart()
        self.at("mRNA amount", lead=0.30)
        self.play(Create(plot.axes), FadeIn(plot.ticks), FadeIn(plot.tick_labels),
                  FadeIn(names[0]), FadeIn(bars[0]), FadeIn(nums[0]), run_time=0.97)
        self.at("times ribosomes")
        self.play(FadeIn(names[1]), FadeIn(bars[1]), FadeIn(nums[1]), run_time=0.81)

        self.at("take a worked")
        example = label("Worked example (schematic numbers)", 0.29, 2.18, 34)
        self.play(FadeIn(example), run_time=0.61)
        self.play(FadeIn(names[2]), run_time=0.86)

        self.at("target mRNA falls")
        self.play(vals[0].animate.set_value(CHART_VALUES[0]), run_time=1.69)
        self.at("ribosomes per copy", lead=0.30)
        self.play(vals[1].animate.set_value(CHART_VALUES[1]), run_time=1.76)

        product = np.prod(CHART_VALUES)
        left = M(f"{CHART_VALUES[0]:.2f}", 38)
        right = M(f"× {CHART_VALUES[1]:.2f}", 38)
        result = M(f"≈ {product:.2f}", 38)
        VGroup(left, right, result).arrange(RIGHT, buff=0.23).move_to(formula)
        self.at("0 .6", lead=0.42)
        self.play(FadeOut(formula), run_time=0.38)
        self.play(FadeIn(left), run_time=0.43)
        self.at("times 0 .95")
        self.play(FadeIn(right), run_time=0.54)
        self.at("is about")
        self.add(bars[2])
        self.play(FadeIn(result), vals[2].animate.set_value(product), run_time=1.54)
        final_percent = M(f"{product:.0%}", 32, CHART_COLORS[2]).move_to(nums[2])
        self.play(FadeIn(final_percent), run_time=0.31)

        self.at("team found")
        self.play(FadeOut(example), run_time=0.53)
        self.at("losing mRNA")
        x0 = plot.pt(CHART_X[0], 0)[0]
        goal = plot.pt(CHART_X[0], CHART_VALUES[0])[1]
        loss = Arrow(pt(x0, 1.36), pt(x0, goal + 0.06), buff=0, color=RED, stroke_width=8)
        result = label("Most of the drop comes from mRNA", 0.29, 2.29, 32, YELLOW)
        self.play(GrowArrow(loss), run_time=0.83)
        self.play(FadeIn(result), run_time=0.55)
        self.finish()


def splice_pattern(index):
    """Comparable splice diagrams share track, exon centers and RNA baseline."""
    xs, y = DETAIL_EXONS, TRACK_Y
    a, b, c = xs
    track = detailed_gene(xs, y)
    endpoints = ((a, c), (b, c), (a, b), (a + 0.59, b - 0.59))
    heights = (2.32, 1.28, 1.43, 1.54)
    # The default sites in case 3 connect to the rounded sides of the exon blocks.
    anchor_y = y + (0.03 if index == 3 else 0.29)
    arcs = VGroup(junction(*endpoints[index], anchor_y, heights[index]))
    if index == 2:
        arcs.add(junction(a + 0.11, c, y + 0.29, 2.20, ORANGE))
    if index == 3:
        # Each alternative site removes another 0.38 units from its neighboring exon.
        donor, acceptor = endpoints[index]
        arcs.add(junction(donor - 0.38, acceptor + 0.38, y + 0.29, 1.95, ORANGE))

    # Two flat transcript alternatives show which segments survive into the mature RNA.
    variants = (
        ((1.18, 1.18, 1.18), (1.18, 1.18)),
        ((1.18, 1.18, 1.18), (1.18, 0.76, 1.18, 1.18)),
        ((1.18, 1.18, 1.18), (1.18, 1.18, 1.18)),
        ((1.18, 1.18, 1.18), (0.80, 0.80, 1.18)),
    )
    transcripts = VGroup(*[
        mature_message(-2.93, level, widths)
        for level, widths in zip((1.26, 0.60), variants[index])
    ])
    if index == 1:
        transcripts[1][1].set_fill(ORANGE, opacity=0.94)
        retained = Line(pt(a + 0.59, y + 0.02), pt(b - 0.59, y + 0.02), color=ORANGE, stroke_width=13)
        track.add(retained)
    elif index == 2:
        # This case has two alternative middle exons, so the four blocks share the same track span.
        xs = (a, -3.64, -2.16, c)
        track = VGroup(track[0], exon_row(xs, y, 0.91, 0.58, (BLUE, TEAL, ORANGE, BLUE), 0.76))
        arcs = VGroup(junction(xs[0], xs[1], y + 0.29, 0.97),
                      junction(xs[1], xs[3], y + 0.29, 1.55),
                      junction(xs[0], xs[2], y + 0.29, 1.70, ORANGE),
                      junction(xs[2], xs[3], y + 0.29, 0.87, ORANGE))
        transcripts[0][1].set_fill(TEAL, opacity=0.94)
        transcripts[1][1].set_fill(ORANGE, opacity=0.94)
    elif index == 3:
        transcripts[1][1].set_fill(ORANGE, opacity=0.94)
    return track, arcs, transcripts


class S10UnlockedWang(SpokenScene):
    def construct(self):
        stages, track = pipeline(1), genome()
        self.add(stages, track, schematic())
        current, reads, messages = splice_pattern(0)
        self.at("splice junction reads")
        self.play(FadeIn(gene_view()), ReplacementTransform(track, current), run_time=1.47)
        self.play(Create(reads[0]), run_time=1.39)

        self.at("in 2008")
        citation = label("Wang and colleagues, 2008", 3.57, 2.31, 31)
        self.play(FadeIn(citation), run_time=0.66)
        self.at("mapped human transcriptomes")
        self.play(GrowFromEdge(messages[0], LEFT), run_time=1.24)
        self.at("tissues make")
        self.play(Indicate(messages[0], color=YELLOW, scale_factor=1.07), run_time=1.07)

        self.at("skipped exons", lead=0.65)
        names = ("Skipped exon", "Retained intron", "Mutually exclusive exons", "Alternative 5′ or 3′ splice sites")
        name = label(names[0], -2.93, 2.32, 33)
        self.play(GrowFromEdge(messages[1], LEFT), FadeIn(name), run_time=0.65)
        cues = (("retained introns", 0.28), ("mutually exclusive", -0.25),
                ("also mapped alternative", 0.28))
        for i, (cue, lead) in enumerate(cues, start=1):
            self.at(cue, lead=lead)
            drawn, bridges, transcripts = splice_pattern(i)
            next_name = label(names[i], -2.93, 2.32, 31)
            self.play(FadeOut(VGroup(reads, messages, name)), run_time=0.10)
            self.play(ReplacementTransform(current, drawn),
                      LaggedStart(*[Create(arc) for arc in bridges], lag_ratio=0.20),
                      LaggedStart(*[GrowFromEdge(msg, LEFT) for msg in transcripts], lag_ratio=0.29),
                      FadeIn(next_name), run_time=0.35)
            current, reads, messages, name = drawn, bridges, transcripts, next_name

        self.at("they estimated")
        share = ValueTracker(0)
        center = pt(3.22, -0.76)
        gauge = dial(share, center, radius=2.19, label="of human genes", color=YELLOW,
                     fmt="92–94%", size=40)
        number = gauge[3]
        gauge.remove(number)
        self.play(FadeIn(gauge), run_time=0.82)
        sector = always_redraw(lambda: Sector(
            radius=2.14, start_angle=PI * (1 - share.get_value()),
            angle=PI * max(share.get_value(), 0.001), arc_center=center,
            stroke_width=0, fill_color=YELLOW, fill_opacity=0.24,
        ).set_z_index(-1))
        self.add(sector)
        self.at("92 to 94", lead=0.45)
        self.play(share.animate.set_value(0.92), run_time=1.85)
        band = Arc(radius=2.19, start_angle=PI * (1 - 0.92), angle=-PI * (0.94 - 0.92),
                   arc_center=center, color=TEXT, stroke_width=10)
        self.play(Create(band), FadeIn(number), share.animate.set_value(0.94), run_time=0.60)
        self.at("undergo alternative")
        summary = label("Alternative splicing", 3.22, 1.76, 30, YELLOW)
        self.play(FadeIn(summary), run_time=0.66)
        self.finish()


def crispr_track():
    base = genome()[0]
    outside = capsule(1.11, 0.48, BLUE, 0.66, 2).move_to(pt(-2.49, TRACK_Y))
    array = exon_row((1.28, 2.27, 3.26, 4.25, 5.24), TRACK_Y, 0.76, 0.48,
                     (TEAL, BLUE, TEAL, BLUE, TEAL), 0.73)
    return VGroup(base, outside, array)


class S11UnlockedTracr(SpokenScene):
    def construct(self):
        stages, track = pipeline(1), genome()
        self.add(stages, track, schematic())
        specimen = crispr_track()
        self.at("differential RNA sequencing")
        self.play(ReplacementTransform(track, specimen), run_time=1.59)
        self.at("uncovered a hidden", lead=0.51)
        found = read_pile(-2.49, 5, bottom=TRACK_Y + 0.48, width=1.82, step=0.38)
        well = lane(-2.49, -0.82, 2.34, 2.38)
        self.play(FadeIn(well), LaggedStart(*[GrowFromCenter(read) for read in found], lag_ratio=0.35),
                  run_time=1.78)
        citation = label("Deltcheva & colleagues, 2011", 0, 2.19, 34)
        self.at("in 2011")
        self.play(FadeIn(citation), run_time=0.46)
        self.at("streptococcus pyogenes")
        species = label("Streptococcus pyogenes", 0, 1.44, 33, slant=ITALIC)
        self.play(FadeIn(species), run_time=0.67)
        self.at("charpentier's laboratory")
        self.play(Indicate(found, color=PURPLE, scale_factor=1.08), run_time=1.08)

        self.at("tracker RNA", lead=0.24)
        name = label("tracrRNA", -2.49, 0.72, 32, YELLOW)
        self.play(FadeIn(name), run_time=0.48)
        self.at("outside the crispr", lead=0.18)
        array_name = label("CRISPR array", 3.25, -1.50, 32, TEAL)
        self.play(Indicate(specimen[2], scale_factor=1.06, color=TEAL), run_time=0.75)
        self.play(FadeIn(array_name), run_time=0.46)

        self.at("with RNase", lead=0.40)
        tracr = ribbon(-3.60, 0.70, 2.91)
        array_rna = mature_message(-3.60, -0.31, (0.58, 0.78, 0.58, 0.76))
        ro = boxed_label("RNase III", BLUE, size=31).move_to(pt(0.14, 1.08))
        cas = boxed_label("Csn1", BLUE, size=31).move_to(pt(0.14, -0.78))
        self.play(FadeOut(VGroup(citation, species, name, array_name, well)), run_time=0.45)
        self.play(ReplacementTransform(found, tracr), GrowFromEdge(array_rna, LEFT), run_time=0.85)
        self.play(FadeIn(ro), run_time=0.47)
        self.at("protein CSN1", lead=0.24)
        self.play(FadeIn(cas), run_time=0.46)
        self.play(tracr.animate.shift(RIGHT * 1.35 + DOWN * 0.25),
                  array_rna.animate.shift(RIGHT * 1.35 + UP * 0.32), run_time=0.90)

        self.at("makes mature", lead=0.44)
        arrow = Arrow(pt(0.95, 0.10), pt(2.32, 0.10), buff=0, color=GREEN, stroke_width=5)
        cr_rna = mature_message(3.74, 0.10, (0.48, 0.83))
        product = label("Mature crRNA", 3.74, 0.91, 31, YELLOW)
        self.play(GrowArrow(arrow), run_time=0.37)
        self.play(GrowFromEdge(cr_rna, LEFT), run_time=0.46)
        self.play(FadeIn(product), run_time=0.35)

        self.at("sequencing maps", lead=-0.55)
        backdrop = genome()
        self.play(FadeOut(VGroup(tracr, array_rna, ro, cas, arrow, cr_rna, product)),
                  ReplacementTransform(specimen, backdrop), run_time=1.09)
        piles = mapped_piles()
        self.at("maps messages", lead=0.29)
        self.play(LaggedStart(*[GrowFromCenter(read) for read in piles[1]], lag_ratio=0.30), run_time=0.62)
        self.at("and splicing")
        first = GENES[0]
        arcs = VGroup(junction(first[0], first[1], TRACK_Y + 0.24, 1.38),
                      junction(first[0], first[2], TRACK_Y + 0.24, 2.37, ORANGE))
        self.play(LaggedStart(*[Create(arc) for arc in arcs], lag_ratio=0.39), run_time=1.04)
        self.at("companion assays")
        center_reads = VGroup(*[ribbon(0, y, width, PURPLE) for y, width in
                                ((0.18, 2.13), (0.62, 1.82), (1.06, 2.05))])
        self.play(FadeOut(arcs), ReplacementTransform(piles[1], center_reads), run_time=0.71)
        self.at("transcription and translation", lead=0.27)
        polymerase = VGroup(
            ribbon(-4.26, 0.50, 2.56, PURPLE, 0.17),
            capsule(0.76, 0.67, BLUE, 0.86, 2).move_to(pt(-3.83, 0.50)),
            ribbon(-4.30, 0.76, 1.13, YELLOW, 0.18),
        )
        translated = VGroup(ribbon(4.26, 0.50, 2.62), ribosome(4.26, 0.50))
        self.play(FadeIn(polymerase), Transform(stages[0][0], stage_plate(STAGE_X[0], BLUE, True)),
                  run_time=0.61)
        self.play(FadeIn(translated), Transform(stages[2][0], stage_plate(STAGE_X[2], GREEN, True)),
                  run_time=0.70)
        self.finish()


class S12End(EndCard):
    LINE = "RNA sequencing counts messages and splicing, not transcription rate or translation."
