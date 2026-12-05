"""Short-read sequencing on one schematic stage, timed to the supplied Kokoro audio.

Color map: blue DNA, yellow focused fragments, green supported matches, red
blocked ends and differences. A/C/G/T imaging markers inherit the reference
film's teal/blue/yellow/orange palette. Gold denotes dates and the prediction.
"""
from bp_parts import *
from bp_style import EndCard

ORANGE = "#F29E4C"
BASE_COLORS = {"A": TEAL, "C": BLUE, "G": YELLOW, "T": ORANGE}
SURFACE = "#233644"
TILE_BLUE = "#205368"
TILE_GREEN = "#335742"
TILE_FOCUS = "#64512A"
TITLE = "How Short-Read DNA Sequencing Works"
LESSON = "Short-read (next-generation) sequencing"
TRACK_Y = 1.70
QUESTION = "Would more reads help?"
LEFT_LOCUS = "TACAGTCGA"
RIGHT_LOCUS = "GGCAGTCTG"


def point(x, y):
    return np.array([x, y, 0.0])


def plate(w, h, x, y, color, opacity=1, edge=0):
    return RoundedRectangle(
        width=w, height=h, corner_radius=min(0.15, h / 3),
        fill_color=color, fill_opacity=opacity, stroke_color=color,
        stroke_width=edge,
    ).move_to(point(x, y))


def heading(text, color=TEXT, size=36):
    return fit_text(text, max_w=11.9, size=size, min_size=28).move_to(point(0, HEAD_Y))


def stage():
    return plate(12.35, 4.95, 0, -0.36, SURFACE).set_z_index(-5)


def tag():
    return scope_tag(size=28, color=TEXT)


def segment(x, y, w=1.7, h=0.32, color=BLUE):
    """A DNA strip. Internal ticks are schematic, with no length scale."""
    body = plate(w, h, x, y, color, 0.82)
    ticks = VGroup(*(plate(0.045, h * 0.54, x + w * f, y, BG, 0.52)
                     for f in (-0.32, -0.12, 0.11, 0.32)))
    return VGroup(body, ticks)


def chromosome(y=TRACK_Y, height=0.84, gap=True, gap_color=GREEN, gap_x=0):
    """Stable outer coordinates, with a schematic gap at the chosen locus."""
    bed = plate(11.8, height + 0.17, 0, y, "#3B5163")
    left = segment(-3.33 + gap_x / 2, y, 5.10 + gap_x, height, BLUE)
    right = segment(3.33 + gap_x / 2, y, 5.10 - gap_x, height, BLUE)
    bridge = (segment(gap_x, y, 1.56, height, gap_color) if not gap
              else plate(1.56, height, gap_x, y, BG))
    return VGroup(bed, left, right, bridge)


def draft_tracks():
    return VGroup(chromosome(1.55, 1.12), chromosome(-1.64, 1.12))


def reading_window():
    return plate(2.2, 0.85, 0, -0.03, "#516B80").set_fill("#172934")


def draft_reads():
    return VGroup(*(segment(x, y, 1.60, 0.27, color) for x, y, color in (
        (-3.8, 0.68, BLUE), (3.4, 0.68, YELLOW),
        (-3.4, -0.80, YELLOW), (3.8, -0.80, BLUE),
    )))


def sweep_in(mobjects, duration, shift=UP * 0.5):
    return LaggedStart(*(FadeIn(m, shift=shift) for m in mobjects),
                       lag_ratio=0.31, run_time=duration)


def tile(base, x, y, step=0.55, fill=TILE_BLUE, color=TEXT, *, height=0.60, size=30):
    body = plate(step - 0.045, height, x, y, fill)
    letter = M(base, size, color, weight=BOLD).move_to(point(x, y)).set_z_index(2)
    return VGroup(body, letter)


def letters(sequence, x, y, step=0.55, fill=TILE_BLUE, highlights=(), ink=TEXT, *, height=0.60, size=30):
    return VGroup(*(tile(base, x + (i - (len(sequence) - 1) / 2) * step, y, step,
                         TILE_GREEN if i in highlights else fill, ink, height=height, size=size)
                    for i, base in enumerate(sequence)))


def recolor_tiles(row, indices, color):
    return AnimationGroup(*(row[i][0].animate.set_fill(color) for i in indices))


def bracket(left, right, y, color=YELLOW):
    return VMobject(color=color, stroke_width=3.4).set_points_as_corners(
        [point(left, y + 0.13), point(left, y), point(right, y), point(right, y + 0.13)]
    )


def cell_library():
    cells, strands = VGroup(), VGroup()
    for i, x in enumerate((-4.0, 0.0, 4.0)):
        y = 0.58 if i == 1 else 0.17
        cells.add(Ellipse(width=3.25, height=3.48, stroke_color="#6CA1B2",
                          stroke_width=3, fill_color="#315265", fill_opacity=1).move_to(point(x, y)))
        strands.add(segment(x, y, 2.35, 0.38))
    return cells, strands


SITE_XY = ((-4.2, 0.51), (-2.05, -0.91), (0, 0.12), (2.05, -0.91), (4.2, 0.51))


def adapter_tabs(x, y, width, h=0.28):
    return VGroup(*(plate(0.22, h, x + side * (width / 2 + 0.125), y, TEAL)
                    for side in (-1, 1)))


def library_row(attached=True):
    row, tabs = VGroup(), VGroup()
    for i, (x, y) in enumerate(SITE_XY):
        row.add(segment(x, y, 1.42, 0.37, YELLOW if i == 2 else BLUE))
        tabs.add(adapter_tabs(x, y, 1.42))
    return (row, tabs) if attached else row


def flow_glass():
    pane = plate(12.35, 5.65, 0, 0, "#2C4757")
    rim = plate(12.07, 5.38, 0, 0, "#466D81", 0.0, 2.5)
    return VGroup(pane, rim).set_z_index(-5)


def small_sites():
    return VGroup(*(VGroup(*(segment(x + dx, y + dy, 1.02, 0.17)
                             for dx, dy in ((-0.20, 0.23), (0, 0), (0.20, -0.23))))
                    for x, y in ((-4.83, 1.00), (-4.83, -1.30), (4.72, 1.00), (4.72, -1.30))))


COPY_YS = (1.45, 0.49, -0.47, -1.43)


def cluster():
    return VGroup(*(VGroup(segment(-0.83, y, 3.60, 0.47, YELLOW),
                           adapter_tabs(-0.83, y, 3.60, 0.30)[0])
                    for y in COPY_YS))


def attached_base(base, x, with_marker=True):
    bases, markers = VGroup(), VGroup()
    for y in COPY_YS:
        bases.add(tile(base, x, y, 0.62, TILE_FOCUS))
        marks = VGroup(Dot(point(x - 0.13, y + 0.38), radius=0.072, color=BASE_COLORS[base]),
                       plate(0.18, 0.25, x + 0.39, y + 0.04, RED))
        if with_marker:
            markers.add(marks)
    return bases, markers


def paired_reference():
    blocks = VGroup(letters("GACT", -4.15, TRACK_Y), letters("GACT", -0.85, TRACK_Y),
                    letters("TGCA", 3.85, TRACK_Y))
    links = VGroup(*(segment(x, TRACK_Y, w, 0.38) for x, w in ((-2.5, 0.95), (1.5, 2.40))))
    return VGroup(links, blocks)


def placed_pair():
    return VGroup(letters("GACT", -0.85, 0.52, fill=TILE_GREEN),
                  letters("TGCA", 3.85, 0.52, fill=TILE_GREEN))


def repeat_picture():
    track = VGroup(segment(0, TRACK_Y, 12.0, 0.38),
                   letters(LEFT_LOCUS, -3.25, TRACK_Y, fill=TILE_BLUE, highlights=range(2, 7)),
                   letters(RIGHT_LOCUS, 3.25, TRACK_Y, fill=TILE_BLUE, highlights=range(2, 7)))
    read = letters("AGT", 0, 0.24, fill=TILE_FOCUS)
    extras = VGroup(letters("AGT", -3.22, -1.23, fill=TILE_FOCUS),
                    letters("AGT", 3.22, -1.23, fill=TILE_FOCUS))
    question = question_card(QUESTION, y=-3.30, size=40, color=YELLOW)
    return track, read, extras, question


def spanning_read(x=3.25, y=0.48, matched=False):
    return letters(RIGHT_LOCUS, x, y, fill=TILE_FOCUS,
                   highlights=range(9) if matched else ())


def completed_track():
    return chromosome(gap=False)


def whole_genome_track():
    return chromosome(gap=False, gap_color=BLUE)


def site_reference():
    return letters("TCGAGGTACCT", 0, TRACK_Y, step=0.67)


def coverage_row(y, start, stop, changes=None, *, height=0.60, size=30):
    """A distinct schematic molecule, sharing reference columns with other rows."""
    ref = "TCGAGGTACCT"
    changes = changes or {}
    seq = "".join(changes.get(i, ref[i]) for i in range(start, stop))
    x = ((start + stop - 1) / 2 - (len(ref) - 1) / 2) * 0.67
    return letters(seq, x, y, 0.67, height=height, size=size)


class S01Hook(SpokenScene, TitleCard):
    TITLE = TITLE
    LESSON = LESSON

    def construct(self):
        track = chromosome(0.30, 1.52)
        floating = segment(-1.83, -1.02, 1.84, 0.47, YELLOW)
        self.add(stage(), track, floating, tag())
        self.at("Why did the")
        self.play(floating.animate.move_to(point(-0.67, -0.76)), run_time=2.55)
        self.at("Both drafts appeared")
        drafts = draft_tracks()
        second = track.copy()
        self.add(second)
        self.play(Transform(track, drafts[0]), Transform(second, drafts[1]),
                  FadeOut(floating), run_time=1.10)
        window = reading_window()
        reads = draft_reads()
        self.play(FadeIn(window), run_time=0.42)
        date = heading("February 2001", GOLD)
        self.at("February 2001")
        self.play(FadeIn(date), LaggedStart(*(FadeIn(r, shift=-r.get_center() * 0.78)
                  for r in reads), lag_ratio=0.20), run_time=2.52)
        self.at("Sanger sequencing")
        sanger = caption("Sanger sequencing", size=31, y=-3.30)
        self.play(FadeIn(sanger), run_time=0.54)
        self.play(FadeOut(sanger), FadeOut(date), run_time=0.55)
        self.finish()


class S02Title(TitleCard):
    TITLE = TITLE
    LESSON = LESSON

    def construct(self):
        reads = draft_reads()
        self.add(stage(), draft_tracks(), reading_window(), reads, tag())
        title = fit_text(self.TITLE, max_w=11.4, size=62, min_size=36, font=TITLE_FONT)
        card = VGroup(plate(title.width + 0.65, 0.92, 0, 0, BG), title)
        self.add(card)
        self.play(reads.animate.shift(RIGHT * 0.12), run_time=1.94, rate_func=linear)
        self.play(FadeOut(card), reads.animate.shift(LEFT * 0.12), run_time=0.24)
        self.finish()


class S03DraftStrategies(SpokenScene):
    def construct(self):
        draft, reads, window = draft_tracks(), draft_reads(), reading_window()
        self.add(stage(), draft, window, reads, tag())
        self.at("The public consortium")
        clone_xs = (-4.30, -2.24, 2.63, 4.67)
        sites = VGroup(*(plate(1.53, 0.45, x, 1.55, TILE_GREEN) for x in clone_xs))
        clones = VGroup(*(segment(x, 1.55, 1.38, 0.32, YELLOW) for x in clone_xs))
        self.play(FadeOut(reads), FadeOut(window), FadeIn(sites), run_time=0.70)
        public = heading("Public consortium")
        self.play(FadeIn(public), sweep_in(clones, 2.10, shift=DOWN * 0.89), run_time=2.10)
        self.at("before sequencing")
        close = segment(-2.24, -0.07, 4.20, 0.58, YELLOW)
        self.play(TransformFromCopy(clones[1], close), run_time=0.77)
        pieces = VGroup(*(segment(x, -0.07, 1.19, 0.39, YELLOW) for x in (-3.68, -2.24, -0.80)))
        self.play(ReplacementTransform(close, pieces), run_time=0.74)
        returned = VGroup(*(segment(x, 1.55, 0.43, 0.25, GREEN)
                            for x in (-2.72, -2.24, -1.76)))
        self.play(ReplacementTransform(pieces, returned), FadeOut(clones[1]), run_time=1.54)
        self.at("Celera genomics")
        celera = heading("Celera Genomics")
        self.play(swap(public, celera, 0.76), FadeOut(clones), FadeOut(sites), FadeOut(returned))
        left = letters("ACTG", -3.8, -0.22, fill=TILE_FOCUS)
        right = letters("TGAC", 2.3, 0.72)
        self.at("sequenced fragments across")
        self.play(FadeIn(left, shift=DOWN * 1.10), run_time=1.15)
        self.play(FadeIn(right, shift=DOWN * 1.95), run_time=1.35)
        self.at("then assembled them")
        self.play(left.animate.set_x(-0.55), right.animate.set_x(0.55), run_time=1.10)
        self.play(recolor_tiles(left, (2, 3), TILE_GREEN),
                  recolor_tiles(right, (0, 1), TILE_GREEN), run_time=0.54)
        self.at("That's whole genome")
        shotgun = caption("Whole-genome shotgun sequencing", size=33, y=-3.30)
        stitched = segment(2.95, -1.64, 2.72, 0.40, GREEN)
        self.play(FadeIn(shotgun), run_time=0.55)
        self.play(FadeOut(left), FadeOut(right), FadeIn(stitched, shift=UP * 0.56), run_time=1.48)
        self.finish()


class S04Library(SpokenScene):
    def construct(self):
        board, drafts = stage(), draft_tracks()
        early = VGroup(*(segment(x, y, 1.44, 0.34, YELLOW if i == 2 else BLUE)
                         for i, (x, y) in enumerate(SITE_XY)))
        self.add(board, drafts, tag())
        self.at("One high")
        self.play(FadeOut(drafts), sweep_in(early, 2.05, shift=DOWN * 0.68),
                  run_time=2.05)
        method = heading("Illumina sequencing by synthesis")
        self.at("Illumina sequencing by")
        self.play(FadeIn(method), run_time=0.66)
        self.at("reads fragments in parallel")
        self.play(early.animate.shift(RIGHT * 0.88 + UP * 0.87),
                  run_time=2.55, rate_func=linear)
        self.at("A run can produce")
        scale = caption("Hundreds of millions of reads", size=32, y=-3.30)
        self.play(early.animate.shift(LEFT * 1.7 + DOWN * 0.62), FadeIn(scale),
                  run_time=2.30, rate_func=linear)
        cells, strands = cell_library()
        self.play(FadeOut(early), FadeOut(scale), FadeOut(method),
                  FadeIn(cells), FadeIn(strands), run_time=1.70)
        self.at("many cells is pooled")
        pool = VGroup(*(segment(0, y, 4.53, 0.39) for y in (0.91, 0.13, -0.65)))
        self.play(FadeOut(cells), ReplacementTransform(strands, pool), run_time=1.05)
        self.at("cut into fragments")
        fragments, tabs = library_row()
        self.play(ReplacementTransform(pool, fragments), run_time=1.19)
        self.at("fitted with DNA tags")
        self.play(LaggedStart(*(FadeIn(pair, shift=DOWN * 0.34) for pair in tabs),
                              lag_ratio=0.19), run_time=1.30)
        label = place_label(T("Adapter", 32, TEXT), tabs[2][1], avoid=[fragments], dirs=(UP,), buff=0.32)
        self.play(FadeIn(label), run_time=0.46)
        self.finish()


class S05Clusters(SpokenScene):
    def construct(self):
        fragments, tabs = library_row()
        self.add(stage(), fragments, tabs, tag())
        self.at("Fragments a few")
        glass = flow_glass()
        self.play(FadeIn(glass), run_time=1.15)
        sites = VGroup(*(VGroup(segment(x, y - 0.29, 1.42, 0.37, YELLOW if i == 2 else BLUE),
                                adapter_tabs(x, y - 0.29, 1.42))
                         for i, (x, y) in enumerate(SITE_XY)))
        self.play(VGroup(fragments, tabs).animate.shift(DOWN * 0.29), run_time=1.20)
        self.remove(fragments, tabs)
        self.add(sites)
        self.at("copied in place")
        copies = cluster()
        close = sites[2].copy()
        self.add(close)
        self.play(FadeOut(sites), Transform(close, copies[1]), run_time=1.50)
        self.remove(close)
        self.add(copies[1])
        self.at("glass surface called")
        name = heading("Flow cell")
        self.play(FadeIn(name), TransformFromCopy(copies[1], copies[0]), run_time=1.35)
        self.at("The identical copies")
        self.play(LaggedStart(*(TransformFromCopy(copies[1], r) for r in copies[2:]),
                              lag_ratio=0.60), run_time=1.28)
        self.at("from one fragment")
        neighbors = small_sites()
        self.play(sweep_in(neighbors, 0.83, shift=UP * 0.22), run_time=0.83)
        name_cluster = heading("Cluster", YELLOW)
        self.at("form a cluster")
        self.play(swap(name, name_cluster, 0.62))
        self.finish()


class S06ReadingCycle(SpokenScene):
    def construct(self):
        copies, sites = cluster(), small_sites()
        self.add(flow_glass(), sites, copies, tag())
        self.at("A removable block")
        g_bases, g_markers = attached_base("G", 1.30)
        tagged_bases = VGroup(g_bases, g_markers)
        tagged_bases.shift(RIGHT * 0.93)
        self.play(FadeIn(tagged_bases, shift=RIGHT * 0.42), run_time=1.45)
        term = heading("Reversible terminator", YELLOW)
        self.at("reversible terminator")
        self.play(FadeIn(term), run_time=0.48)
        self.at("stops copying after")
        self.play(tagged_bases.animate.shift(LEFT * 0.93), run_time=1.31)
        next_base = tile("A", 2.20, COPY_YS[1], 0.62, TILE_BLUE)
        self.play(FadeIn(next_base, shift=RIGHT * 0.40), run_time=0.60)
        self.play(next_base.animate.shift(LEFT * 0.13), run_time=0.60, rate_func=there_and_back)
        self.play(FadeOut(next_base, shift=RIGHT * 0.29), FadeOut(term), run_time=0.55)
        self.at("Images of the")
        field = plate(2.66, 4.32, 0, 0.01, "#81CCDD", 0.30)
        corners = VGroup(*(VMobject(color=TEAL, stroke_width=4).set_points_as_corners(
            [point(x, y - sy * 0.20), point(x, y), point(x - sx * 0.26, y)])
            for sx in (-1, 1) for sy in (-1, 1)
            for x, y in ((sx * 1.32, 0.01 + sy * 2.15),)))
        window = VGroup(field, corners).set_x(-4.48).set_z_index(-2)
        self.play(FadeIn(window), run_time=0.33)
        self.play(window.animate.set_x(0.88), run_time=1.46, rate_func=linear)
        self.play(FadeOut(window), run_time=0.36)
        self.at("identify that base")
        called = heading("Base recorded")
        recorded = tile("G", 2.89, -0.99, 0.62, TILE_GREEN)
        self.play(FadeIn(recorded, shift=RIGHT * 0.21), FadeIn(called), run_time=0.66)
        output_slot = plate(1.35, 0.89, 2.89, -0.99, TILE_GREEN, 0.65).set_z_index(-1)
        self.play(FadeIn(output_slot), run_time=0.56)
        self.at("Removing the die")
        self.play(FadeOut(g_markers, shift=UP * 0.23), FadeOut(called), FadeOut(output_slot),
                  VGroup(copies, g_bases).animate.shift(LEFT * 0.32), run_time=1.26)
        self.at("the next base join")
        a_bases, a_markers = attached_base("A", 1.96)
        self.play(sweep_in(a_bases, 1.22, shift=RIGHT * 0.12),
                  VGroup(copies, g_bases).animate.shift(RIGHT * 0.32), run_time=1.22)
        self.play(FadeIn(a_markers), run_time=0.35)
        self.finish()


class S07Reads(SpokenScene):
    def construct(self):
        glass, copies, sites = flow_glass(), cluster(), small_sites()
        g_bases, _ = attached_base("G", 1.30, False)
        a_bases, a_markers = attached_base("A", 1.96)
        recorded = tile("G", 2.89, -0.99, 0.62, TILE_GREEN)
        self.add(glass, copies, sites, g_bases, a_bases, a_markers, recorded, tag())
        self.at("Repeated cycles record")
        dna = segment(0, 0.68, 9.96, 0.76)
        first = letters("GACT", -3.78, -0.44, fill=TILE_FOCUS)
        self.play(FadeOut(VGroup(copies, sites, g_bases, a_bases, a_markers, recorded)),
                  FadeIn(dna), run_time=1.20)
        self.play(sweep_in(first, 1.54, shift=UP * 0.23), run_time=1.54)
        name = heading("Read", YELLOW)
        self.at("from one end")
        self.play(FadeIn(name), dna.animate.shift(DOWN * 0.35), run_time=1.44)
        second = letters("TGCA", 3.78, -0.44)
        self.at("Pared -end sequencing")
        self.play(sweep_in(second, 1.45, shift=UP * 0.23),
                  dna.animate.shift(UP * 0.35), run_time=1.45)
        pair_name = heading("Paired-end sequencing")
        self.at("both ends of")
        self.play(swap(name, pair_name, 0.77))
        self.at("using their approximate")
        ref = paired_reference()
        self.play(FadeOut(dna), FadeIn(ref),
                  first.animate.move_to(point(-4.15, 0.52)),
                  second.animate.move_to(point(3.85, 0.52)), run_time=1.19)
        gap = bracket(-0.85, 3.85, -0.55)
        self.at("help place ambiguous")
        self.play(first.animate.set_x(-0.85), Create(gap), run_time=1.12)
        self.play(recolor_tiles(first, range(4), TILE_GREEN),
                  recolor_tiles(second, range(4), TILE_GREEN), run_time=0.75)
        self.finish()


class S08AlignmentAssembly(SpokenScene):
    def construct(self):
        ref, pair = paired_reference(), placed_pair()
        gap_bracket = bracket(-0.85, 3.85, -0.55)
        name = heading("Paired-end sequencing")
        self.add(flow_glass(), ref, pair, gap_bracket, name, tag())
        self.at("Alignment places reads")
        alignment = heading("Alignment")
        self.play(swap(name, alignment, 0.75), FadeOut(gap_bracket), run_time=0.75)
        # Keep the paired placements fixed as the gap in the reference comes into view.
        track = chromosome(gap_x=1.5).set_z_index(-1)
        self.play(FadeOut(ref[0]), FadeIn(track), run_time=1.46)
        missing = letters("CTGA", 1.5, -1.13, fill=TILE_FOCUS)
        self.at("existing reference sequence")
        self.play(FadeIn(missing, shift=DOWN * 0.46), run_time=1.43)
        self.at("Reference gaps limit")
        reference = VGroup(track, ref[1])
        self.play(missing.animate.set_y(0.29), reference.animate.shift(DOWN * 0.40),
                  pair.animate.shift(DOWN * 0.40), run_time=1.40)
        self.play(missing.animate.set_y(-0.55), run_time=0.98)
        self.at("Denovo assembly builds")
        denovo = heading("De novo assembly")
        self.play(FadeOut(reference, shift=UP * 0.65), FadeOut(pair[1]),
                  swap(alignment, denovo, 0.78), run_time=0.82)
        self.play(pair[0].animate.move_to(point(-0.55, 0.73)),
                  missing.animate.move_to(point(0.55, -0.35)), run_time=1.10)
        self.at("read overlaps without")
        # GACT and CTGA share CT at their adjoining ends.
        self.play(recolor_tiles(pair[0], (0, 1), TILE_BLUE),
                  recolor_tiles(missing, (0, 1), TILE_GREEN),
                  recolor_tiles(missing, (2, 3), TILE_BLUE), run_time=0.55)
        built = letters("GACTGA", 0, 0.19, highlights=(2, 3))
        self.play(FadeOut(pair[0]), FadeOut(missing), run_time=0.40)
        self.play(FadeIn(built), run_time=0.53)
        self.finish()


class S09Predict(SpokenScene):
    def construct(self):
        track, read, extras, question = repeat_picture()
        result = letters("GACTGA", 0, 0.19, highlights=(2, 3))
        assembly_label = heading("De novo assembly")
        self.add(flow_glass(), result, assembly_label, tag())
        self.at("Suppose two regions")
        track.shift(DOWN * 0.42)
        self.play(FadeOut(result), FadeOut(assembly_label), FadeIn(track[0]), FadeIn(question),
                  run_time=0.56)
        self.play(sweep_in(track[1:], 2.03, shift=UP * 0.30), run_time=2.03)
        self.at("a short read lies")
        self.play(FadeIn(read, shift=DOWN * 0.58), run_time=1.43)
        self.play(read.animate.shift(UP * 0.46), track.animate.shift(UP * 1.02), run_time=2.32)
        self.play(read.animate.shift(DOWN * 0.46), run_time=0.54)
        self.at("Would collecting more")
        self.play(read.animate.shift(UP * 0.12), run_time=0.68, rate_func=there_and_back)
        self.play(sweep_in(extras, 1.41, shift=DOWN * 0.62), run_time=1.41)
        self.play(track.animate.shift(DOWN * 0.60), run_time=1.89, rate_func=linear)
        self.finish()


class S10Think(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(flow_glass(), *repeat_picture(), tag())
        self.wait(4.5)


class S11RepeatAnswer(SpokenScene):
    def construct(self):
        track, read, extras, question = repeat_picture()
        self.add(flow_glass(), track, read, extras, question, tag())
        self.at("Extra reads still fit")
        self.play(FadeOut(question), read.animate.move_to(point(-3.25, 0.53)),
                  track.animate.shift(DOWN * 0.40), run_time=0.95, rate_func=linear)
        self.play(extras[1].animate.move_to(point(3.25, 0.53)), run_time=1.25)
        self.play(recolor_tiles(read, range(3), TILE_GREEN),
                  recolor_tiles(extras[1], range(3), TILE_GREEN), run_time=0.78)
        self.at("a reads partner")
        partner = letters("TC", -2.425, -0.55, fill=TILE_FOCUS)
        self.play(FadeOut(extras[0]), FadeIn(partner, shift=DOWN * 0.43), run_time=0.84)
        self.play(recolor_tiles(partner, range(2), TILE_GREEN),
                  extras[1].animate.set_y(-1.63), run_time=0.81)
        # AGT and its overlapping partner TC still fit wholly inside CAGTC.
        self.at("A long read can")
        spanning = spanning_read(-3.25)
        self.play(FadeOut(partner), FadeOut(read), FadeOut(extras[1]),
                  track.animate.shift(UP * 0.40), run_time=0.41)
        self.play(FadeIn(spanning, shift=DOWN * 0.52), run_time=0.55)
        self.play(recolor_tiles(spanning, range(2, 7), TILE_GREEN), run_time=0.52)
        self.play(spanning.animate.set_x(3.25), track.animate.shift(DOWN * 0.29),
                  run_time=1.15, rate_func=linear)
        self.at("match just one position")
        self.play(recolor_tiles(spanning, (0, 1, 7, 8), TILE_GREEN),
                  track.animate.shift(UP * 0.29), run_time=0.58)
        edges = VGroup(bracket(0.83, 2.04, -0.15), bracket(4.46, 5.67, -0.15))
        self.play(Create(edges), run_time=0.40)
        self.play(FadeOut(edges), run_time=0.32)
        self.finish()


class S12LongReads(SpokenScene):
    def construct(self):
        repeat_track, _, _, _ = repeat_picture()
        long_read = spanning_read(matched=True)
        self.add(flow_glass(), repeat_track, long_read, tag())
        self.at("The 2022 Telomere")
        year = heading("2022 · Telomere-to-telomere", GOLD)
        track = chromosome()
        self.play(FadeOut(repeat_track), FadeIn(track), FadeIn(year), run_time=1.06)
        carry = segment(0.0, 0.54, 5.18, 0.44, YELLOW)
        shorts = VGroup(*(segment(x, -2.20, 1.48, 0.32)
                          for x in (-4.48, -1.61, 1.43, 4.27)))
        self.play(FadeOut(long_read), FadeIn(carry), run_time=0.62)
        self.play(sweep_in(shorts, 1.66, shift=DOWN * 0.34), run_time=1.66)
        caps = VGroup(*(plate(0.12, 0.74, x, TRACK_Y, YELLOW) for x in (-5.71, 5.71)))
        self.at("end -to -end")
        self.play(sweep_in(caps, 1.18, shift=DOWN * 0.11), run_time=1.18)
        self.at("Long read sequencing")
        method = heading("Long-read sequencing", YELLOW)
        self.play(swap(year, method, 0.82), carry.animate.shift(LEFT * 1.0), run_time=0.82)
        self.play(carry.animate.shift(RIGHT * 2.0), run_time=1.65, rate_func=linear)
        self.at("closed the last gaps")
        self.play(carry.animate.move_to(point(0, 0.54)), run_time=1.35)
        self.at("Accurate PacBio")
        hifi = segment(-2.0, -0.25, 5.65, 0.45)
        self.play(FadeIn(hifi, shift=LEFT * 0.89), run_time=0.75)
        hifi_label = heading("PacBio HiFi")
        self.play(swap(method, hifi_label, 0.76))
        self.at("UltraLong Oxford Nanopore")
        nanopore = segment(0.75, -1.10, 9.40, 0.47)
        self.play(FadeIn(nanopore, shift=RIGHT * 0.68), run_time=0.78)
        nano_label = heading("Ultra-long Oxford Nanopore")
        self.play(swap(hifi_label, nano_label, 0.79))
        self.at("guided software through")
        path = segment(0, TRACK_Y, 1.56, 0.84, GREEN)
        supports = VGroup(segment(-0.74, 0.54, 2.35, 0.20, GREEN),
                          segment(-0.50, -0.25, 2.45, 0.20, GREEN),
                          segment(0.40, -1.10, 4.25, 0.20, GREEN))
        self.play(sweep_in(supports, 1.09, shift=LEFT * 0.42), run_time=1.09)
        self.play(TransformFromCopy(supports[0], path), FadeOut(caps), run_time=1.25)
        self.at("Short reads helped")
        check = heading("Short reads polish and check")
        self.play(swap(nano_label, check, 0.76), FadeOut(VGroup(carry, hifi, nanopore, supports)),
                  run_time=0.83)
        self.play(LaggedStart(*(s.animate.set_y(0.52) for s in shorts), lag_ratio=0.20),
                  run_time=1.35)
        self.finish()


class S13FinishedChromosomes(SpokenScene):
    def construct(self):
        track = completed_track()
        shorts = VGroup(*(segment(x, 0.52, 1.48, 0.32) for x in (-4.48, -1.61, 1.43, 4.27)))
        check = heading("Short reads polish and check")
        self.add(flow_glass(), track, shorts, check, tag())
        self.at("That assembly finished")
        sample = heading("2022 sample", GOLD)
        self.play(swap(check, sample, 0.67), FadeOut(shorts), run_time=0.67)
        autosomes = VGroup(*(segment(0, y, w, 0.29, BLUE)
                             for y, w in ((1.36, 8.80), (0.91, 8.15), (0.46, 7.36))))
        self.play(ReplacementTransform(track, autosomes), run_time=0.76)
        autosomes_label = T("Autosomes", 32).move_to(point(0, 2.10))
        self.play(FadeIn(autosomes_label), run_time=0.50)
        self.at("including the X")
        x_track = segment(0, -0.97, 8.25, 0.44)
        x_label = T("X", 34).move_to(point(0, -0.31))
        self.play(GrowFromCenter(x_track), run_time=0.74)
        self.play(FadeIn(x_label), run_time=0.54)
        self.at("sample had no")
        no_y = caption("No Y in sample", size=34, y=-3.30)
        self.play(FadeIn(no_y), run_time=0.66)
        self.at("A different sample")
        sample_2023 = heading("2023 sample", GOLD)
        y_track = segment(0, -0.15, 11.40, 1.42)
        y_label = T("Y", 42).move_to(point(0, 1.21))
        self.play(FadeOut(VGroup(sample, no_y, autosomes_label, x_label, autosomes, x_track)),
                  run_time=0.40)
        self.play(FadeIn(sample_2023), FadeIn(y_label), FadeIn(y_track, shift=DOWN * 0.53),
                  run_time=0.57)
        self.play(y_track.animate.stretch(1.04, 0), run_time=0.71)
        self.finish()


def unresolved_site():
    sparse = VGroup(coverage_row(0.64, 0, 5), coverage_row(-0.24, 8, 11))
    marks = bracket(0.98, 1.74, 2.29)
    return sparse, marks, heading("Unresolved", YELLOW)


class S14Depth(SpokenScene):
    def construct(self):
        ref = site_reference()
        marker = bracket(-0.36, 0.36, 2.29)
        rows = VGroup(*(coverage_row(y, a, b) for y, a, b in
                        ((0.66, 1, 9), (-0.18, 2, 10), (-1.02, 0, 8), (-1.86, 3, 11))))
        self.add(flow_glass(), ref, marker, tag())
        self.at("Depth counts reads")
        self.play(sweep_in(rows, 2.18, shift=LEFT * 0.42), run_time=2.18)
        depth = heading("Depth")
        self.play(FadeIn(depth), run_time=0.66)
        self.at("Any read can contain")
        wrong_read = coverage_row(0.66, 1, 9, {3: "T"})
        wrong_read[2][0].set_fill("#713F43")
        self.play(FadeOut(rows[0]), run_time=0.30)
        self.play(FadeIn(wrong_read), run_time=0.47)
        self.play(wrong_read[2][0].animate.set_fill("#853F48"), run_time=1.08, rate_func=there_and_back)
        self.at("A variant gains support")
        # The read with a one-off error remains blue at the site until its
        # independent evidence is revealed alongside the other molecules.
        variant_rows = VGroup(*(coverage_row(y, a, b, {5: "A"}) for y, a, b in
                                ((0.66, 1, 9), (-0.18, 2, 10), (-1.02, 0, 8), (-1.86, 3, 11))))
        self.play(FadeOut(wrong_read), *(FadeOut(row) for row in rows[1:]), run_time=0.52)
        self.play(sweep_in(variant_rows, 2.43, shift=LEFT * 0.56), run_time=2.43)
        self.at("show the same difference")
        offsets = (4, 3, 5, 2)
        self.play(LaggedStart(*(r[i][0].animate.set_fill(TILE_FOCUS)
                                for r, i in zip(variant_rows, offsets)), lag_ratio=0.48), run_time=2.35)
        self.at("Too few reads leave")
        sparse, new_marker, unresolved = unresolved_site()
        self.play(FadeOut(variant_rows), FadeOut(depth), ReplacementTransform(marker, new_marker), run_time=0.46)
        self.play(sweep_in(sparse, 1.09, shift=DOWN * 0.32), run_time=1.09)
        self.play(FadeIn(unresolved), run_time=0.67)
        self.finish()


GENOME_SITES = (-4.72, -2.81, -0.92, 1.00, 2.88, 4.75)


def genome_coverage():
    return VGroup(*(VGroup(*(segment(x + dx, y, 1.48, 0.29)
                             for dx, y in ((-0.15, 0.77), (0.12, 0.30), (-0.08, -0.17))))
                    for x in GENOME_SITES))


class S15HumanGenome(SpokenScene):
    def construct(self):
        sparse, marker, unresolved = unresolved_site()
        ref = site_reference()
        self.add(flow_glass(), ref, sparse, marker, unresolved, tag())
        self.at("Short reads in parallel")
        whole = whole_genome_track()
        self.play(FadeOut(sparse), FadeOut(marker), FadeOut(unresolved), FadeOut(ref), run_time=0.38)
        self.play(FadeIn(whole), run_time=0.58)
        source = VGroup(*(segment(x, -1.87 + (j % 2) * 0.29, 1.28, 0.27, BLUE)
                          for j, x in enumerate(GENOME_SITES)))
        self.play(sweep_in(source, 0.85, shift=DOWN * 0.28), run_time=0.85)
        stacks = genome_coverage()
        self.play(LaggedStart(*(TransformFromCopy(r, s[0]) for r, s in zip(source, stacks)),
                              lag_ratio=0.27), run_time=2.43)
        self.at("2008 David Bentley")
        author = heading("Bentley and colleagues, 2008", GOLD)
        self.play(FadeIn(author), run_time=0.58)
        self.at("used this method")
        self.play(LaggedStart(*(TransformFromCopy(r, s[1:]) for r, s in zip(source, stacks)),
                              lag_ratio=0.29), FadeOut(source), run_time=2.92)
        self.finish()


class S16Mosaicism(SpokenScene):
    def construct(self):
        track, stacks = whole_genome_track(), genome_coverage()
        author = heading("Bentley and colleagues, 2008", GOLD)
        self.add(flow_glass(), track, stacks, author, tag())
        self.at("Finding a variant")
        ref = site_reference()
        marker = bracket(-0.36, 0.36, 2.29)
        self.play(FadeOut(stacks), FadeOut(author), FadeOut(track),
                  FadeIn(ref), Create(marker), run_time=0.93)
        spans = ((1, 9), (2, 10), (0, 8), (3, 11), (2, 8), (1, 10),
                 (0, 7), (3, 10), (2, 11), (0, 9), (4, 11), (1, 8))
        variant_row = 5
        site = 5
        rows = VGroup(*(coverage_row(1.14 - i * 0.31, start, stop,
                                     {site: "A"} if i == variant_row else None, height=0.26, size=24)
                        for i, (start, stop) in enumerate(spans)))
        alternate = rows[variant_row][site - spans[variant_row][0]][0]
        self.play(sweep_in(rows[:5], 2.10, shift=LEFT * 0.62), run_time=2.10)
        self.at("In pooled DNA")
        pool = heading("One parent's pooled DNA")
        self.play(FadeIn(pool), sweep_in(rows[5:10], 1.47, shift=LEFT * 0.55), run_time=1.47)
        self.at("a small share of")
        self.play(alternate.animate.set_fill(TILE_FOCUS), run_time=0.52)
        self.play(rows[:10].animate.shift(DOWN * 0.14), run_time=1.95, rate_func=linear)
        self.at("Deep sequencing of parental")
        families = heading("58 families", GOLD)
        new_rows = rows[10:].shift(DOWN * 0.14)
        self.play(swap(pool, families, 0.80), sweep_in(new_rows, 1.58, shift=LEFT * 0.55))
        self.at("the child's variant in")
        self.play(rows.animate.shift(UP * 0.14), run_time=1.37)
        self.at("three fathers", lead=-0.65)
        result = heading("Variant in sperm DNA from 3 fathers", YELLOW, size=34)
        self.play(swap(families, result, 0.70))
        self.at("When that minority")
        self.play(alternate.animate.set_fill("#806435"), run_time=1.63, rate_func=there_and_back)
        self.at("it's germline mosaicism")
        meaning = heading("Germline mosaicism", YELLOW)
        self.play(swap(result, meaning, 0.70))
        self.play(FadeOut(rows, shift=UP * 0.35), FadeOut(ref), FadeOut(marker),
                  FadeIn(whole_genome_track()), FadeIn(genome_coverage()), run_time=1.09)
        self.finish()


class S17End(EndCard):
    LINE = "Read DNA fragments in parallel, then find where their sequences fit."
