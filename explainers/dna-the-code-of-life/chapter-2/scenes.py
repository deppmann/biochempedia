"""Does More DNA Mean More Complex?

Chapter 1 color map: DNA sides BLUE, A/T YELLOW, C/G GREEN, genes TEAL,
proteins RED, traits GOLD, and amounts, axes and supporting marks GREY/WHITE.
"""
from runpy import run_path

from bp_parts import *
from bp_style import EndCard


# Reuse the actual chapter 1 drawings so the recap and return match.
_chapter_one = run_path(str(Path(__file__).resolve().parents[1] / "scenes.py"))
arrow = _chapter_one["arrow"]
chromosome_icon = _chapter_one["chromosome_icon"]
dna_ladder = _chapter_one["dna_ladder"]
person = _chapter_one["person"]
protein_block = _chapter_one["protein_block"]
sequence_strip = _chapter_one["sequence_strip"]
strawberry = _chapter_one["strawberry"]

LESSON_TITLE = "DNA: The Code of Life"
CHAPTER_TITLE = "Does More DNA Mean More Complex?"
HOOK = "Does more DNA have to mean a more complex organism?"
PREDICTION = ("If amount ranked complexity,\n"
              "where should the human bar end compared with the onion bar?")
AMOUNT_LABEL = "base pairs in one set (millions)"

# Base pairs in one chromosome set, in millions, from the lesson table.
DATA = (
    ("E. coli", 4.6, False),
    ("Baker’s yeast", 12.1, False),
    ("Thale cress", 157, True),
    ("Fruit fly", 175, True),
    ("Woodland strawberry", 240, True),
    ("Rice", 389, True),
    ("Human", 3055, False),
    ("Onion", 16400, True),
)
HUMAN, ONION = DATA[-2:]
FULL_MAX = 18000
ZOOM_MAX = 420
PLOT_LEFT, PLOT_RIGHT = -1.95, 3.88
ROW_LEFT, ROW_RIGHT = -6.47, 6.46
ROW_FILL = "#303745"
ROW_FOCUS = "#455165"


def heading(text, y=3.18, size=31, color=TEXT):
    return fit_text(text, max_w=11.7, size=size, min_size=28, color=color,
                    weight=BOLD, max_lines=2).move_to([-.32, y, 0])


def band(y, height, left=ROW_LEFT, right=ROW_RIGHT, color=ROW_FILL):
    return Rectangle(width=right - left, height=height, stroke_width=0,
                     fill_color=color, fill_opacity=1).move_to([(left + right) / 2, y, 0])


def gene_path(y):
    gene = chip("gene", TEAL, 30, fill_opacity=.27).move_to([-4.45, y, 0])
    protein = protein_block("protein", [-1.1, y, 0])
    protein[0].set_fill(opacity=.26)
    trait = chip("trait", GOLD, 30, fill_opacity=.27).move_to([2.25, y, 0])
    return VGroup(gene, arrow(gene.get_right(), protein.get_left()), protein,
                  arrow(protein.get_right(), trait.get_left()), trait)


def surroundings(y):
    sun = Circle(radius=.16, color=YELLOW, fill_color=YELLOW, fill_opacity=.8)
    rays = VGroup(*[Line(RIGHT * .23, RIGHT * .32, color=YELLOW, stroke_width=3)
                    .rotate(i * TAU / 8, about_point=ORIGIN) for i in range(8)])
    mark = VGroup(sun, rays).move_to([4.8, y + .21, 0])
    label = T("surroundings", 28, GOLD).move_to([4.8, y - .31, 0])
    return VGroup(mark, label)


def onion_icon(height, center):
    bulb = Ellipse(width=1.03, height=.92, color=GREY, stroke_width=3,
                   fill_color=TEXT, fill_opacity=.34)
    shoots = VGroup(*[ArcBetweenPoints([dx * .28, .37, 0], [dx, .95, 0],
                                      angle=dx, color=GREEN, stroke_width=5)
                      for dx in (-.31, .0, .31)])
    roots = VGroup(*[Line([dx * .7, -.40, 0], [dx, -.60, 0], color=GREY, stroke_width=3)
                     for dx in (-.22, 0, .22)])
    return VGroup(bulb, shoots, roots).set_height(height).move_to(center)


def plot_axis(bottom=-2.55, top=2.65, maximum=FULL_MAX, compact=False, right=PLOT_RIGHT):
    values = (0, 100, 200, 300, 400) if maximum == ZOOM_MAX else (0, 6000, 12000, 18000)
    labels = [(v, f"{v:,}") for v in values]
    axis = Plot((PLOT_LEFT, right, bottom, top), (0, maximum), (0, 1),
                xticks=labels, size=28, stroke=2.5)
    label_y = -3.43 if compact else bottom - .79
    unit = T(AMOUNT_LABEL, 28, TEXT).move_to([(PLOT_LEFT + right) / 2, label_y, 0])
    axis.add(unit)
    return axis


def bar(axis, y, value, height=.32):
    end = axis.pt(value, 0)[0]
    return band(y, height, left=PLOT_LEFT, right=end, color=TEXT)


def count_label(value, estimated, x, y):
    prefix = "about " if estimated else ""
    return T(f"{prefix}{value:,}", 28, TEXT).move_to([x, y, 0], aligned_edge=RIGHT)


def chart_parts(maximum=FULL_MAX, compact=False):
    """The overview and its explicitly rescaled low end, built from the same data."""
    entries = DATA[:6] if maximum == ZOOM_MAX else DATA
    top = .95 if compact else 2.36
    bottom = -2.25
    ys = np.linspace(top, bottom, len(entries))
    axis = plot_axis(bottom=-2.60, top=top + .25, maximum=maximum, compact=compact)
    rows, values, bars = VGroup(), VGroup(), VGroup()
    for (name, value, estimated), y in zip(entries, ys):
        row = band(y, .44 if compact else (.59 if len(entries) == 8 else .76)).set_z_index(-2)
        name_label = T(name, 28).move_to([-6.24, y, 0], aligned_edge=LEFT)
        rows.add(VGroup(row, name_label))
        values.add(count_label(value, estimated, 6.25, y))
        bars.add(bar(axis, y, value, .29 if compact else .41))
    return axis, rows, values, bars


def pair_parts():
    ys = (1.28, -.83)
    right = 3.62
    axis = plot_axis(bottom=-2.30, top=2.10, right=right)
    world, badges, bars = VGroup(), VGroup(), VGroup()
    for index, ((name, value, estimated), y) in enumerate(zip((HUMAN, ONION), ys)):
        icon = person(1.1).move_to([-5.28, y + .16, 0]) if index == 0 else onion_icon(1.07, [-5.28, y + .16, 0])
        track = band(y, 1.65).set_z_index(-2)
        label = T(name, 31, weight=BOLD).move_to([-3.37, y, 0])
        bracket = VGroup(Line([-4.43, y - .38, 0], [-4.43, y + .38, 0], color=GREY),
                         *[Line([-4.58, y + dy, 0], [-4.43, y + dy, 0], color=GREY)
                           for dy in (-.38, .38)])
        scope = T("one set", 28, TEXT).move_to([-5.28, y - .57, 0])
        lane = band(y, .84, PLOT_LEFT, right, "#202632").set_z_index(-1)
        world.add(VGroup(VGroup(track, lane), icon, label, VGroup(bracket, scope)))
        badges.add(count_label(value, estimated, 6.25, y))
        bars.add(bar(axis, y, value, .84))
    return axis, world, badges, bars


def prediction_question():
    return question_card(PREDICTION, y=3.10, size=29, max_w=12)


def pair_backdrop():
    axis, rows, _, _ = pair_parts()
    return VGroup(rows, axis.axes[1])


def miniature_ladder(x):
    y = .65
    rails = VGroup(*[Line([x + dx, y - .97, 0], [x + dx, y + .97, 0], color=BLUE,
                          stroke_width=8) for dx in (-.85, .85)])
    rungs = VGroup(*[band(y + dy, .21, x - .75, x + .75, color)
                     for dy, color in zip((.65, .22, -.22, -.65), (YELLOW, GREEN, GREEN, YELLOW))])
    return VGroup(rails, rungs)


def measurement_examples():
    return VGroup(*[miniature_ladder(x) for x in (-4.15, 0, 4.15)])


def row_mark(row, color=GOLD):
    target = row[0]
    return Line(target.get_corner(UL) + RIGHT * .04, target.get_corner(DL) + RIGHT * .04,
                stroke_width=5, color=color)


def group_icon(group, y):
    if group == "Bacterium":
        icon = RoundedRectangle(corner_radius=.30, width=.96, height=.6, color=GREEN,
                                fill_color=GREEN, fill_opacity=.48, stroke_width=4).rotate(.25)
    elif group == "Fungus":
        cap = Arc(radius=.48, angle=PI, color=GREY, stroke_width=3,
                  fill_color=GREY, fill_opacity=.85)
        cap.close_path()
        stem = RoundedRectangle(corner_radius=.08, width=.24, height=.51, color=TEXT,
                                stroke_width=3, fill_color=TEXT, fill_opacity=.38).shift(DOWN * .255)
        icon = VGroup(stem, cap).set_height(.76)
    elif group == "Plant":
        icon = onion_icon(1.08, ORIGIN)
    else:
        icon = person(.92)
    return icon.move_to([-5.79, y, 0])


def group_rows():
    specs = (
        ("Bacterium", 2.16, .91, ((0, -1.74, 0),)),
        ("Fungus", 1.01, .91, ((1, -1.74, 0),)),
        ("Plant", -.48, 1.63, ((2, -1.74, .34), (4, 1.15, .34),
                              (5, -1.74, -.34), (7, 1.15, -.34))),
        ("Animal", -2.04, .96, ((3, -1.74, 0), (6, 1.15, 0))),
    )
    objects = []
    for group, y, height, entries in specs:
        labels = VGroup(*[T(DATA[index][0], 28).move_to([x, y + dy, 0], aligned_edge=LEFT)
                          for index, x, dy in entries])
        objects.append((band(y, height, right=5.78).set_z_index(-2), group_icon(group, y),
                        T(group, 31, weight=BOLD).move_to([-4.84, y, 0], aligned_edge=LEFT), labels))
    return objects


def sequence_cell(label, x, color):
    # Same DNA layout and strip length in each cell. The panels depict cells schematically.
    backdrop = RoundedRectangle(width=5.74, height=3.25, corner_radius=1.10,
                                stroke_color=color, stroke_width=3,
                                fill_color=ROW_FILL, fill_opacity=1).move_to([x, -.18, 0]).set_z_index(-2)
    name = T(label, 30, weight=BOLD).move_to([x, 1.22, 0])
    strip = sequence_strip(center=[x, -.15, 0], width=.69)
    for block in strip:
        block[0].set_fill(opacity=.23)
    return VGroup(backdrop, name), strip


def gene_bracket(strip, start, stop):
    return Brace(VGroup(*strip[start:stop]), DOWN, color=TEAL, buff=.12)


def guide_rule():
    return VGroup(heading("DNA sequence helps shape traits;", 2.15, 30, TEAL),
                  heading("DNA amount does not rank organism complexity.", 1.65, 30))


class S00Hook(SpokenScene):
    def construct(self):
        path = gene_path(2.95)
        ladder = dna_ladder(center=[0, -.04, 0], width=2.8, height=4.9, block_width=.97)
        for rung in ladder.pairs:
            for block in rung[1:]:
                block[0].set_fill(opacity=.24)
        self.add(ladder)
        self.at("sequence to proteins", lead=.72)
        self.play(FadeIn(path[0]), run_time=.45)
        self.play(LaggedStart(GrowArrow(path[1]), FadeIn(path[2]), GrowArrow(path[3]),
                              FadeIn(path[4]), lag_ratio=.58), run_time=2.0)
        self.at("Does more", lead=1.25)
        self.play(FadeOut(path), run_time=.33)
        self.play(FadeIn(heading(HOOK, size=31, color=GOLD)), run_time=.60)
        drawings = VGroup(person(2.4).move_to([-4.65, -.22, 0]), onion_icon(2.4, [4.65, -.22, 0]))
        self.play(LaggedStart(*[FadeIn(item) for item in drawings], lag_ratio=.7), run_time=1.75)
        self.at("test that idea")
        world = pair_backdrop()
        self.play(FadeOut(ladder.pairs), FadeIn(VGroup(*[row[0] for row in world[0]])),
                  run_time=.52)
        self.play(FadeOut(drawings), ReplacementTransform(ladder.rails, world[1]),
                  run_time=1.20)
        self.play(LaggedStart(*[FadeIn(VGroup(row[1], row[2])) for row in world[0]],
                              lag_ratio=.7), run_time=1.65)
        self.finish()


class S01Title(TitleCard):
    LESSON = LESSON_TITLE
    TITLE = CHAPTER_TITLE

    def construct(self):
        world = pair_backdrop()
        self.add(world[1], *[VGroup(*row[:3]) for row in world[0]])
        title = T(self.TITLE, 43, font=TITLE_FONT).move_to([-.32, 3.18, 0])
        lesson = T(self.LESSON, 28, GREY).move_to([-.32, 2.56, 0])
        question = heading(HOOK, size=31, color=GOLD)
        self.play(FadeIn(title), FadeIn(lesson), run_time=.35)
        self.wait(1.02)
        self.play(FadeOut(lesson), swap(title, question, .57), run_time=.57)


class S02Measure(SpokenScene):
    def construct(self):
        ladder = dna_ladder(center=[-.7, 0, 0], width=3.5, height=5.0,
                            block_width=1.25, block_height=.54)
        for rung in ladder.pairs:
            for block in rung[1:]:
                block[0].set_fill(opacity=.24)
        self.add(scope_tag(size=28), ladder.rails)
        self.at("amount means total", lead=.65)
        self.play(LaggedStart(*[FadeIn(rung) for rung in ladder.pairs], lag_ratio=.23), run_time=1.4)
        chromosomes = VGroup(chromosome_icon([3.65, 1.27, 0], .65),
                             chromosome_icon([5.04, 1.27, 0], .53))
        self.at("full chromosome set", lead=.45)
        self.play(FadeIn(chromosomes), run_time=.58)
        bundle = VGroup(chromosome_icon([3.79, 1.27, 0], .52), chromosome_icon([4.91, 1.27, 0], .38))
        self.play(Transform(chromosomes, bundle), run_time=.85)
        set_label = fit_text("one full\nchromosome set", max_w=3.5, size=29, min_size=28,
                             max_lines=2).move_to([4.35, -.12, 0])
        self.play(FadeIn(set_label), run_time=.55)
        self.at("base pair is")
        n = ValueTracker(0)
        number = counter("{:.0f} rungs", n, [-4.42, -.7, 0], size=32)
        label = T("base pair", 30, TEXT).move_to([-4.42, .32, 0])
        pointer = Triangle(color=TEXT, fill_color=TEXT, fill_opacity=1, stroke_width=0)
        pointer.scale(.11).rotate(-PI / 2).move_to([-2.85, ladder.pairs[0].get_y(), 0])
        self.play(FadeIn(VGroup(number, label, pointer)), run_time=.35)
        for i, rung in enumerate(ladder.pairs, start=1):
            self.play(pointer.animate.set_y(rung.get_y()), n.animate.set_value(i),
                      rung[1][0].animate.set_fill(opacity=.44), rung[2][0].animate.set_fill(opacity=.44),
                      run_time=.36)
        sequenced = chip("sequenced", TEXT, 29).move_to([4.34, -1.36, 0])
        estimated = chip("estimated", TEXT, 29).move_to([4.34, -2.42, 0])
        self.at("Scientists sequenced")
        summary_bar = VGroup(*[band(.15, .78, -5.25 + i * .73, -4.58 + i * .73, GREY)
                              for i in range(len(ladder.pairs))])
        letters = VGroup(*[block[1] for rung in ladder.pairs for block in rung[1:]])
        silhouette = VGroup(ladder.rails, *[rung[0] for rung in ladder.pairs],
                            *[block[0] for rung in ladder.pairs for block in rung[1:]])
        self.play(FadeOut(VGroup(pointer, number, label, letters)), run_time=.34)
        self.play(ReplacementTransform(silhouette, summary_bar), run_time=.70)
        self.play(FadeIn(sequenced, shift=UP * .15), run_time=.70)
        self.at("estimated others")
        self.play(FadeIn(estimated, shift=DOWN * .15), run_time=.70)
        self.at("These methods count")
        examples = measurement_examples()
        self.play(FadeOut(VGroup(summary_bar, chromosomes, set_label, sequenced, estimated)),
                  run_time=.65)
        self.play(LaggedStart(*[FadeIn(ladder) for ladder in examples], lag_ratio=.5), run_time=1.55)
        self.finish()


class S03Chart(SpokenScene):
    def construct(self):
        ladders = measurement_examples()
        schematic = scope_tag(size=28)
        self.add(ladders, schematic)
        # The preview uses other rows so it leaves the human/onion prediction open.
        axis, rows, values, bars = chart_parts(ZOOM_MAX)
        indices = (1, 2, 5)
        counters = VGroup(*[values[i].copy().move_to([ladder.get_x(), 2.18, 0])
                            for i, ladder in zip(indices, ladders)])
        short_bars = VGroup(*[band(ladder.get_y(), .23, ladder.get_x() - .55,
                                   ladder.get_x() + .55, TEXT) for ladder in ladders])
        self.at("Watch each ladder", lead=0)
        self.play(LaggedStart(*[FadeIn(label) for label in counters], lag_ratio=.27), run_time=.73)
        self.at("then a bar", lead=.06)
        self.play(*[ReplacementTransform(ladder, short) for ladder, short in zip(ladders, short_bars)],
                  run_time=.60)
        self.play(FadeOut(counters), FadeOut(schematic), run_time=.27)
        self.play(FadeIn(VGroup(*[row[0] for row in rows])),
                  *[Transform(short, bars[i].copy().stretch(.35, 0, about_edge=LEFT))
                    for i, short in zip(indices, short_bars)], run_time=.69)
        self.play(FadeIn(axis), *[FadeIn(row[1]) for row in rows],
                  *[FadeIn(values[i]) for i in indices], run_time=.46)
        heading_label = heading("Computed from lesson table")
        self.play(LaggedStart(*[ReplacementTransform(short, bars[i])
                                for i, short in zip(indices, short_bars)], lag_ratio=.36),
                  FadeIn(heading_label), run_time=1.65)
        self.at("Every estimated value")
        estimated = (2, 5)
        self.play(LaggedStart(*[Create(row_mark(rows[i])) for i in estimated], lag_ratio=.45),
                  *[rows[i][0].animate.set_fill(ROW_FOCUS) for i in estimated], run_time=1.50)
        self.play(*[rows[i][0].animate.set_fill(ROW_FILL) for i in estimated], run_time=.78)
        self.finish()


class S04Groups(SpokenScene):
    def construct(self):
        groups = group_rows()
        self.add(*[group[0] for group in groups])
        for cue, group in zip(("include a bacterium", "and fungus", "then plant", "and animal"), groups):
            self.at(cue, lead=.32)
            self.play(FadeIn(group[1]), run_time=.30)
            self.play(FadeIn(group[2]), FadeIn(group[3], shift=LEFT * .23), run_time=.48)
        self.at("Every group represented")
        boundary = VGroup(Line([6.15, -2.52, 0], [6.15, 2.62, 0], color=GREY),
                          *[Line([5.95, y, 0], [6.15, y, 0], color=GREY) for y in (-2.52, 2.62)])
        self.play(Create(boundary), run_time=1.45)
        self.play(FadeIn(heading("Groups represented in this table")), run_time=.80)
        self.at("supports a careful claim")
        self.play(LaggedStart(*[group[0].animate.set_fill(ROW_FOCUS) for group in groups],
                              lag_ratio=.30), run_time=1.75)
        dna_note = T("All four groups include organisms with DNA", 31, TEXT).move_to([-.23, -3.2, 0])
        self.play(FadeIn(dna_note), run_time=.60)
        self.at("this small set")
        limit = T("Eight examples", 31, TEXT).move_to([-.23, -3.2, 0])
        self.play(swap(dna_note, limit, 1.05),
                  LaggedStart(*[group[0].animate.set_fill(ROW_FILL) for group in groups],
                              lag_ratio=.25), run_time=1.65)
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        world = pair_backdrop()
        q = prediction_question()
        self.add(world[1])
        self.at("ranked complexity")
        self.play(LaggedStart(*[FadeIn(VGroup(*row[:3])) for row in world[0]], lag_ratio=.65),
                  run_time=1.55)
        self.at("where should the human", lead=.45)
        self.play(FadeIn(q), run_time=.7)
        self.at("onion bar")
        self.play(world[0][1][0][0].animate.set_fill(ROW_FOCUS), run_time=.85)
        self.at("Make your prediction")
        self.play(world[0][1][0][0].animate.set_fill(ROW_FILL), run_time=.85)
        self.at("before either bar")
        self.play(world[0][0][0][0].animate.set_fill(ROW_FOCUS),
                  world[0][1][0][0].animate.set_fill(ROW_FOCUS), run_time=.75)
        self.at("this test compares")
        self.play(world[0][0][0][0].animate.set_fill(ROW_FILL), FadeIn(world[0][0][3]), run_time=1.0)
        self.at("with a full")
        second = world[0][1][3]
        self.play(Create(second[0]), run_time=.85)
        self.play(FadeIn(second[1]), run_time=1.02)
        self.play(world[0][1][0][0].animate.set_fill(ROW_FILL), run_time=.74, rate_func=linear)
        self.finish()


class S06Pause(NarratedScene):
    def construct(self):
        self.add(pair_backdrop(), prediction_question())
        self.wait(self.narration_s)


class S07Reveal(SpokenScene):
    def construct(self):
        axis, rows, values, bars = pair_parts()
        question = prediction_question()
        rows[0][0][0].set_fill(ROW_FOCUS)
        self.add(rows, axis.axes[1], question)
        self.at("human bar grows", lead=.45)
        self.play(GrowFromEdge(bars[0], LEFT), FadeIn(VGroup(axis.axes[0], axis.ticks,
                  axis.tick_labels, axis[-1])), run_time=1.35)
        self.play(FadeIn(values[0]), run_time=.45)
        self.at("the onion bar")
        estimate = T("estimated", 28, TEXT).move_to([6.25, rows[1].get_y(), 0], aligned_edge=RIGHT)
        self.play(FadeIn(estimate), rows[0][0][0].animate.set_fill(ROW_FILL), run_time=.35)
        self.play(GrowFromEdge(bars[1], LEFT), run_time=2.2)
        self.play(swap(estimate, values[1], .65), FadeOut(question), run_time=.65)
        self.at("table's division")
        ratio = ONION[1] / HUMAN[1]
        division = M(f"{ONION[1]:,} ÷ {HUMAN[1]:,}", 33).move_to([-2.30, 2.95, 0])
        quotient = M(f"= {ratio:.2f}", 33).next_to(division, RIGHT, buff=.26)
        result = M(f"≈ {ratio:.0f} times", 33, GOLD).next_to(quotient, RIGHT, buff=.26)
        equation_backing = band(2.95, 1.13, -5.35, 5.15).set_z_index(-2)
        self.play(FadeIn(equation_backing), FadeIn(division), run_time=.75)
        self.play(FadeIn(quotient), run_time=.95)
        self.at("onion chromosome set")
        self.play(rows[1][0][0].animate.set_fill(ROW_FOCUS), run_time=1.22)
        self.at("several times")
        self.play(FadeIn(result), run_time=.95)
        self.at("A larger", lead=.25)
        self.play(FadeOut(VGroup(equation_backing, division, quotient, result)),
                  rows[1][0][0].animate.set_fill(ROW_FILL), run_time=.65)
        self.at("rank organism complexity")
        self.play(FadeIn(heading("DNA amount does not rank complexity", y=2.96, color=GOLD)),
                  run_time=.9)
        self.finish()


class S08Order(SpokenScene):
    def construct(self):
        axis, rows, values, bars = chart_parts()
        full = heading("DNA amount across eight organisms")
        self.add(rows, values, axis, full)
        self.at("reveal every bar", lead=.45)
        self.play(LaggedStart(*[GrowFromEdge(b, LEFT) for b in bars], lag_ratio=.29), run_time=1.80)
        self.wait(.50)
        zoom_axis, zoom_rows, zoom_values, zoom_bars = chart_parts(ZOOM_MAX)
        zoom = heading("Zoom in · 0–420 million base pairs")
        self.play(FadeOut(VGroup(axis, *rows[6:], *values[6:], *bars[6:])), FadeOut(full),
                  run_time=.27)
        self.play(*[Transform(old[i], new[i]) for old, new in
                    ((rows, zoom_rows), (values, zoom_values), (bars, zoom_bars))
                    for i in range(6)], FadeIn(zoom_axis), FadeIn(zoom), run_time=.78)
        self.at("Rice extends")
        self.play(rows[5][0].animate.set_fill(ROW_FOCUS), run_time=.50)
        self.at("beyond fruit fly")
        self.play(rows[3][0].animate.set_fill(ROW_FOCUS), run_time=.7)
        self.at("and onion", lead=.45)
        self.play(FadeOut(VGroup(*rows[:6], *values[:6], *bars[:6], zoom_axis, zoom)), run_time=.20)
        axis, rows, values, bars = chart_parts()
        full = heading("DNA amount across eight organisms")
        self.play(FadeIn(VGroup(rows, values, axis, full, bars)), run_time=.30)
        self.at("onion extends", lead=0)
        self.play(rows[7][0].animate.set_fill(ROW_FOCUS), run_time=.50)
        self.at("beyond human")
        self.play(rows[6][0].animate.set_fill(ROW_FOCUS), run_time=.80)
        self.at("The pattern")
        self.play(rows[6][0].animate.set_fill(ROW_FILL), rows[7][0].animate.set_fill(ROW_FILL),
                  run_time=.8)
        self.play(LaggedStart(*[Create(row_mark(rows[i], GREY)) for i in (3, 5, 6, 7)],
                              lag_ratio=.48), run_time=1.35)
        self.at("Total base count")
        self.play(swap(full, heading("Base count and complexity are different questions", color=GOLD),
                       1.25), run_time=1.25)
        self.finish()


class S09Information(SpokenScene):
    def construct(self):
        axis, rows, values, bars = chart_parts()
        source = bars[-1]
        self.add(rows, values, axis, bars)
        self.at("counts all")
        strip = sequence_strip(center=[0, .75, 0], width=.69)
        for block in strip:
            block[0].set_fill(opacity=.25)
        body = VGroup(*[block[0] for block in strip])
        letters = VGroup(*[block[1] for block in strip])
        schematic = scope_tag("schematic · not to scale", size=28)
        self.play(FadeOut(VGroup(rows, values, axis, *bars[:-1])),
                  ReplacementTransform(source, body), run_time=1.39)
        self.play(FadeIn(letters), FadeIn(schematic), run_time=.56)
        self.at("genes carrying protein")
        strip_backing = band(.51, 1.97, -2.95, 2.95).set_z_index(-2)
        gene = gene_bracket(strip, 1, 4)
        gene_label = T("gene", 29, TEAL).next_to(gene, DOWN, buff=.18)
        self.play(FadeIn(strip_backing), GrowFromCenter(gene), run_time=.72)
        self.play(FadeIn(gene_label), run_time=.58)
        self.at("tell which genes")
        skin, skin_strip = sequence_cell("Skin cell", -3.23, GOLD)
        muscle, muscle_strip = sequence_cell("Muscle cell", 3.23, RED)
        skin_body = VGroup(*[block[0] for block in skin_strip])
        muscle_body = VGroup(*[block[0] for block in muscle_strip])
        cell_letters = VGroup(*[block[1] for block in (*skin_strip, *muscle_strip)])
        self.play(FadeOut(VGroup(strip_backing, letters, gene, gene_label)), run_time=.32)
        self.play(ReplacementTransform(body, skin_body), FadeIn(skin[0]), run_time=.65)
        self.play(TransformFromCopy(skin_body, muscle_body), FadeIn(muscle[0]), run_time=.67)
        self.play(FadeIn(cell_letters), FadeIn(VGroup(skin[1], muscle[1])), run_time=.46)
        self.at("Sequence and gene use")
        skin_gene = gene_bracket(skin_strip, 0, 2)
        muscle_gene = gene_bracket(muscle_strip, 3, 5)
        self.play(GrowFromCenter(skin_gene),
                  *[block[0].animate.set_stroke(TEAL, width=5) for block in skin_strip[:2]],
                  run_time=.85)
        self.play(GrowFromCenter(muscle_gene),
                  *[block[0].animate.set_stroke(TEAL, width=5) for block in muscle_strip[3:5]],
                  run_time=.85)
        self.play(FadeIn(heading("Different genes in use", size=31, color=TEAL)), run_time=.65)
        self.at("total length")
        ends = VGroup(*[Brace(s, UP, color=GREY, buff=.14) for s in (skin_strip, muscle_strip)])
        self.play(LaggedStart(*[GrowFromCenter(ending) for ending in ends], lag_ratio=.35),
                  run_time=1.15)
        self.play(FadeIn(heading("Same DNA length", y=-2.56, size=30)), run_time=.65)
        self.finish()


class S10Rule(SpokenScene):
    def construct(self):
        axis, rows, values, bars = chart_parts(compact=True)
        rule = guide_rule()
        path = gene_path(3.10)
        self.at("both halves meet")
        self.play(FadeIn(VGroup(rows, axis, bars, values)), FadeIn(VGroup(path[0], path[2], path[4])),
                  run_time=1.40)
        self.at("sequence helps")
        self.play(FadeIn(rule[0]), LaggedStart(GrowArrow(path[1]), GrowArrow(path[3]), lag_ratio=.45),
                  run_time=1.45)
        self.at("does not rank", lead=.55)
        self.play(FadeIn(rule[1]), run_time=.90)
        self.play(rows[7][0].animate.set_fill(ROW_FOCUS), run_time=1.45)
        self.at("The rule has scope")
        self.play(rows[7][0].animate.set_fill(ROW_FILL), run_time=.82)
        self.at("base pairs in")
        bracket = BraceBetweenPoints([PLOT_LEFT, -2.60, 0], [PLOT_RIGHT, -2.60, 0],
                                     direction=DOWN, color=GREY)
        self.play(FadeOut(VGroup(axis.ticks, axis.tick_labels, axis[-1])), run_time=.42)
        self.play(GrowFromCenter(bracket), run_time=.77)
        self.play(FadeIn(T("one chromosome set", 28).next_to(bracket, DOWN, buff=.16)),
                  LaggedStart(*[row[0].animate.set_fill("#394655") for row in rows],
                              lag_ratio=.2), run_time=1.18)
        gene_focus = band(3.10, .87, -5.78, -3.11, "#334855").set_z_index(-2)
        protein_focus = band(3.10, .87, -2.43, .23, "#48383D").set_z_index(-2)
        self.at("through genes")
        self.play(GrowFromEdge(gene_focus, LEFT), run_time=.88)
        self.at("proteins and")
        self.play(FadeOut(gene_focus), GrowFromEdge(protein_focus, LEFT), run_time=.68)
        self.at("gene use")
        self.play(FadeOut(protein_focus), FadeIn(gene_focus), run_time=.92)
        self.at("depend on the")
        env = surroundings(2.89)
        connector = arrow(env.get_left() + LEFT * .07, path[4].get_right(), GREY, width=3.5, tip=.15)
        self.play(FadeIn(env), GrowArrow(connector), FadeOut(gene_focus), run_time=.95)
        self.finish()


class S11Limits(SpokenScene):
    def construct(self):
        axis, rows, values, bars = chart_parts()
        self.add(rows, axis, bars, values)
        marks = VGroup(*[row_mark(row, GREY) for row in rows])
        lab = heading("Published lab studies")
        scope = T("Most rows: one strain/sample", 28).move_to([-2.9, 3.12, 0])
        self.at("published lab studies")
        self.play(FadeIn(lab), LaggedStart(*[Create(m) for m in marks], lag_ratio=.23), run_time=1.75)
        self.at("Most rows come from")
        self.play(swap(lab, scope, 1.15), run_time=1.15)
        self.at("values are estimates")
        estimate_rows = [i for i, row in enumerate(DATA) if row[2]]
        estimated = T("about = estimated", 28).move_to([4.07, 3.12, 0])
        self.play(FadeIn(estimated),
                  LaggedStart(*[rows[i][0].animate.set_fill(ROW_FOCUS) for i in estimate_rows],
                              lag_ratio=.40), run_time=1.48)
        self.at("human row is")
        human_tag = T("22 chromosomes + X; rounded", 28).move_to([-.68, rows[6].get_y(), 0],
                                                               aligned_edge=LEFT)
        self.play(FadeOut(values[6]), rows[6][0].animate.set_fill(ROW_FOCUS), run_time=.48)
        self.play(FadeIn(human_tag, shift=LEFT * .18), run_time=.88)
        self.at("onion uses an")
        onion_tag = T("earlier estimate", 28).move_to([6.30, rows[7].get_y(), 0], aligned_edge=RIGHT)
        self.play(FadeOut(values[7]), run_time=.45)
        self.play(FadeIn(onion_tag, shift=LEFT * .12), run_time=.85)
        self.at("evidence keeps limits")
        self.play(LaggedStart(*[rows[i][0].animate.set_fill(ROW_FILL) for i in estimate_rows[:-1]],
                              lag_ratio=.35), run_time=1.25)
        self.finish()


class S13Answer(SpokenScene):
    def construct(self):
        berry = strawberry(3.60).move_to([-3.8, 0, 0])
        student = person(3.60).move_to([3.8, 0, 0])
        shared = dna_ladder(center=[0, .35, 0], width=2.5, height=4.65, block_width=.9,
                            block_height=.49)
        for rung in shared.pairs:
            for block in rung[1:]:
                block[0].set_fill(opacity=.26)
        schematic = scope_tag(size=28)
        self.add(berry)
        self.at("films began with")
        self.play(FadeIn(student, shift=LEFT * .25), run_time=1.8)
        self.at("sharing D")
        self.play(FadeIn(shared.rails), LaggedStart(*[FadeIn(r) for r in shared.pairs], lag_ratio=.2),
                  FadeIn(schematic), run_time=1.6)
        self.at("bigger ladder")
        left = sequence_strip(center=[-3.63, .55, 0], width=.69)
        right = sequence_strip(center=[3.63, .55, 0], width=.69)
        for block in VGroup(*left, *right):
            block[0].set_fill(opacity=.24)
        self.play(FadeOut(shared), berry.animate.move_to([-3.63, 2.36, 0]).set_height(1.7),
                  student.animate.move_to([3.63, 2.36, 0]).set_height(1.7), run_time=1.0)
        self.play(FadeIn(left), FadeIn(right), run_time=.65)
        self.at("Different base orders")
        self.play(Swap(right[0], right[1], path_arc=PI), Swap(right[3], right[4], path_arc=PI),
                  run_time=1.03)
        self.at("different gene use")
        left_gene = gene_bracket(left, 0, 2)
        right_gene = gene_bracket(right, 3, 5)
        self.play(GrowFromCenter(left_gene), GrowFromCenter(right_gene),
                  *[block[0].animate.set_stroke(TEAL, width=5)
                    for block in (*left[:2], *right[3:5])], run_time=.95)
        self.at("different proteins")
        p1 = protein_block("protein", [-3.63, -.89, 0])
        p2 = protein_block("protein", [3.63, -.89, 0])
        p2[0].become(Ellipse(width=p2[0].width + .5, height=p2[0].height + .19,
                             color=RED, fill_color=RED, fill_opacity=.37).move_to(p2[1]))
        self.play(FadeIn(p1, shift=DOWN * .2), FadeIn(p2, shift=DOWN * .2), run_time=.85)
        self.at("amount does", lead=.9)
        # The schematic bars are deliberately separate from the organism cartoons.
        self.play(FadeOut(VGroup(berry, student, left, right, left_gene, right_gene, p1, p2)),
                  run_time=.56)
        amount_bars = VGroup(band(-1.0, .60, -3.35, -.75, GREY),
                             band(-1.86, .60, -3.35, 3.05, GREY))
        self.play(*[GrowFromEdge(b, LEFT) for b in amount_bars], run_time=.85)
        self.play(FadeIn(guide_rule()), run_time=.75)
        self.at("rank organism complexity", lead=.22)
        self.play(FadeOut(VGroup(amount_bars, schematic)), run_time=.90)
        self.finish()


class S14End(EndCard):
    LINE = "DNA sequence helps shape traits; DNA amount does not rank organism complexity."
