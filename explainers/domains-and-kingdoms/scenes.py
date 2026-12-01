"""The First Split, a diagram of the evidence used to place a cell in a domain.

Color map: gold for Eukarya, blue for Bacteria, teal for Archaea,
white for trait evidence, and red for limits.
"""
from bp_parts import *
from bp_style import EndCard


SLATE = "#334456"
POND = "#23465C"


def point(x, y):
    return np.array([x, y, 0.0])


def cell(color, x, y, radius, *, round_cell=False):
    """A cell cartoon with a white DNA bar that can be carried between views."""
    outline = (
        Circle(radius=radius) if round_cell
        else RoundedRectangle(width=2 * radius, height=1.37 * radius, corner_radius=0.64 * radius)
    )
    outline.set_stroke(color, width=5).set_fill(color, opacity=0.48)
    bar = RoundedRectangle(
        width=0.88 * radius, height=0.14 * radius, corner_radius=0.05 * radius,
        stroke_width=0, fill_color=TEXT, fill_opacity=0.95,
    ).set_z_index(1)
    picture = VGroup(outline, bar).move_to(point(x, y))
    picture.outline, picture.bar = outline, bar
    return picture


def pond(stage="hook"):
    outline = VMobject(stroke_color=BLUE, stroke_width=6, fill_color=POND, fill_opacity=1)
    tip = point(-1.95, 3.28)
    outline.start_new_path(tip)
    outline.add_cubic_bezier_curve_to(point(-2.86, 1.98), point(-5.1, 0.68), point(-5.08, -0.83))
    outline.add_cubic_bezier_curve_to(point(-5.12, -2.46), point(-3.76, -3.33), point(-1.95, -3.33))
    outline.add_cubic_bezier_curve_to(point(-0.14, -3.33), point(1.22, -2.46), point(1.18, -0.83))
    outline.add_cubic_bezier_curve_to(point(1.20, 0.68), point(-1.04, 1.98), tip)
    cells = VGroup(
        cell(GOLD, -2.25, 0.90, 0.61, round_cell=True),
        cell(BLUE, -3.77, -0.42, 0.51).rotate(0.37),
        cell(TEAL, -1.60, -1.60, 0.65).rotate(-0.33),
        cell(BLUE, -0.03, -0.45, 0.51).rotate(-0.28),
        cell(TEAL, -3.35, -2.03, 0.40).rotate(0.57),
    )
    cells[0].add(Circle(radius=0.30, stroke_color=GOLD, stroke_width=2).move_to(cells[0]))
    if stage != "hook":
        shifts = TITLE_SHIFTS if stage == "after_title" else POND_SHIFTS
        for cartoon, shift in zip(cells, shifts):
            cartoon.shift(shift)
    return outline, cells


POND_SHIFTS = (
    point(-0.065, 0.035), point(0.06, 0.038), point(0.065, 0.025),
    point(-0.06, -0.045), point(0.055, -0.045),
)
TITLE_SHIFTS = tuple(shift * 0.57 for shift in POND_SHIFTS)


def route(*coords, color=TEXT, width=12):
    return VMobject(stroke_color=color, stroke_width=width).set_points_smoothly(
        [point(x, y) for x, y in coords]
    )


def hook_path():
    branch = route((1.10, -1.32), (2.10, -1.12), (3.16, -0.42), (3.90, -0.42))
    upper = route((3.90, -0.42), (4.58, -0.18), (5.11, 0.58))
    lower = route((3.90, -0.42), (4.62, -0.73), (5.12, -1.35))
    return branch, upper, lower


def lens(wide=False):
    width, height, y = (12.2, 5.90, 0.38) if wide else (8.6, 4.44, 1.05)
    return Ellipse(width=width, height=height, color=TEXT, stroke_width=4,
                   fill_color=SLATE, fill_opacity=1).move_to(point(0, y))


def nucleus_free():
    return cell(TEAL, 0, 1.05, 1.87)


def nucleus_key():
    question = boxed_label("Nucleus?", TEXT, size=32).move_to(point(0, -1.72))
    yes = boxed_label("Eukarya", GOLD, size=32).move_to(point(-3.75, -2.96))
    no = boxed_label("Prokaryote", TEXT, size=32).move_to(point(3.75, -2.96))
    left = route((-1.03, -1.86), (-2.42, -2.05), (-3.75, -2.50), color=GOLD, width=7)
    right = route((1.03, -1.86), (2.42, -2.05), (3.75, -2.50), width=7)
    return question, left, yes, right, no


def microscope_cells(stage="pair"):
    radius = 1.67 if stage != "pair" else 1.45
    pair = VGroup(cell(BLUE, -3.25, 0.68, radius), cell(TEAL, 3.25, 0.68, radius))
    if stage == "turned":
        pair[0].rotate(0.22)
        pair[1].rotate(0.22)
    return pair


def cell_filament(x, color, count):
    return VGroup(*(
        cell(color, x + (i - (count - 1) / 2) * 0.68, -1.31 + 0.10 * (i % 2), 0.34)
        for i in range(count)
    ))


QUESTION = "Can looks\ndecide?"
OPTIONS = ("YES", "NO")
PREDICT_CARD = dict(y=0.97, color=TEXT, size=32, chip_size=32, left=-1.05, max_w=2.1)
CHOICES_AT = (0, -0.80, 0)


def prediction_card():
    card = question_card(QUESTION, OPTIONS, chips_at=CHOICES_AT, **PREDICT_CARD)
    for choice in card.chips:
        choice.set_x(0)
        choice[0].stretch_to_fit_width(2.12).set_stroke(TEXT, 3).set_fill("#748394", 1)
    return card


class S00Hook(SpokenScene):
    def construct(self):
        drop, cells = pond()
        self.add(drop)
        self.at("may hold cells", lead=0.64)
        self.play(LaggedStart(*(FadeIn(c, scale=0.88) for c in cells), lag_ratio=0.18), run_time=2.25)
        branch, upper, lower = hook_path()
        question = T("?", 86, TEXT, weight=BOLD).move_to(point(5.77, 1.07))
        self.at("Which question", lead=0.64)
        self.play(Create(branch), run_time=1.68)
        self.play(LaggedStart(Create(upper), FadeIn(question), lag_ratio=0.56), run_time=1.35)
        self.at("cells drift together")
        self.play(*(c.animate.shift(s) for c, s in zip(cells, POND_SHIFTS)), run_time=1.5)
        self.at("useful key needs")
        self.play(Create(lower), run_time=1.95)
        mystery = cells[2]
        marker = Circle(radius=0.91, color=TEXT, stroke_width=15).move_to(mystery)
        self.at("follow one mystery")
        self.play(Create(marker), mystery.outline.animate.set_fill(TEAL, 0.89), run_time=1.36)
        self.at("each answer open")
        self.play(LaggedStart(*(ShowPassingFlash(segment.copy().set_stroke(TEXT, 36), time_width=0.52)
                               for segment in (branch, upper)), lag_ratio=0.52), run_time=1.51)
        self.play(Uncreate(marker), mystery.outline.animate.set_fill(TEAL, 0.48), run_time=0.58)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Domains and Kingdoms"
    TITLE = "The First Split"

    def construct(self):
        drop, cells = pond("title")
        title = T(self.TITLE, 58, TEXT, font=TITLE_FONT).move_to(point(3.67, 0.68))
        self.add(drop, cells)
        drift = AnimationGroup(*(c.animate.shift(b - a) for c, a, b in zip(cells, POND_SHIFTS, TITLE_SHIFTS)),
                               rate_func=linear, run_time=2.0)
        self.play(drift, FadeIn(title, run_time=0.28))


class S02Nucleus(SpokenScene):
    def construct(self):
        drop, cells = pond("after_title")
        mystery = cells[2]
        other_cells = VGroup(*(c for c in cells if c is not mystery))
        field = lens().set_z_index(-1)
        self.add(drop, other_cells, mystery)
        self.at("Start with what")
        self.play(FadeOut(drop), FadeOut(other_cells), Transform(mystery, nucleus_free()), run_time=1.36)
        self.play(FadeIn(field), run_time=0.85)
        gold_example = cell(GOLD, 0, 1.05, 1.91, round_cell=True)
        nucleus = Circle(radius=1.22, color=GOLD, stroke_width=7, fill_color=GOLD,
                         fill_opacity=0.20).move_to(gold_example).set_z_index(1)
        self.at("show about cell", lead=0.12)
        self.play(Transform(mystery, gold_example), run_time=1.38)
        self.play(GrowFromCenter(nucleus), run_time=1.15)
        mystery.bar.set_z_index(2)
        self.at("A nucleus is", lead=0)
        nuc_label = T("Nucleus", 30, TEXT).move_to(point(0, 1.55)).set_z_index(3)
        self.play(FadeIn(nuc_label), run_time=0.55)
        self.at("a membrane", lead=0.26)
        self.play(nucleus.animate.set_stroke(GOLD, 12).set_fill("#735423", 0.85), run_time=1.15)
        self.at("holding the DNA", lead=0.27)
        dna_label = T("DNA", 28, TEXT).move_to(point(0, 0.59)).set_z_index(3)
        self.play(FadeIn(dna_label), mystery.bar.animate.stretch(1.62, dim=1), run_time=1.1)
        q, left, yes, right, no = nucleus_key()
        self.at("If the cell has", lead=0.46)
        self.play(FadeIn(q), run_time=0.62)
        self.play(Create(left), run_time=1.10)
        self.at("belongs in Eukarya")
        self.play(FadeIn(yes), run_time=0.61)
        self.at("If it does not", lead=0.40)
        self.play(FadeOut(nuc_label), FadeOut(dna_label), FadeOut(nucleus), run_time=0.47)
        fresh = nucleus_free()
        self.play(FadeOut(mystery), FadeIn(fresh), run_time=0.62)
        self.play(Create(right), run_time=0.95)
        self.at("is a prokaryote")
        self.play(FadeIn(no), run_time=0.68)
        self.at("Its DNA sits", lead=0.4)
        self.play(fresh.outline.animate(rate_func=there_and_back).set_fill(TEAL, opacity=0.84),
                  run_time=2.48)
        self.finish()


class S03Prokaryotes(SpokenScene):
    def construct(self):
        field, mystery = lens(), nucleus_free()
        q, left, yes, right, no = nucleus_key()
        self.add(field, mystery, q, left, yes, right, no)
        self.at("has no nucleus", lead=0.35)
        open_interior = mystery.outline.copy().set_fill(opacity=0).set_stroke(TEXT, 10)
        self.play(ShowPassingFlash(open_interior, time_width=0.53),
                  mystery.outline.animate(rate_func=there_and_back).set_fill(TEAL, opacity=0.82),
                  run_time=1.76)
        self.at("That rules out", lead=0.28)
        self.play(FadeOut(yes), run_time=0.43)
        self.play(Uncreate(left), run_time=0.95)
        pair = microscope_cells()
        self.at("but bacteria and", lead=0.33)
        self.play(FadeOut(VGroup(q, right, no)), run_time=0.38)
        self.play(Transform(field, lens(wide=True)),
                  ReplacementTransform(mystery, pair[1]), TransformFromCopy(mystery, pair[0]),
                  run_time=1.57)
        labels = VGroup(T("Bacteria", 32, BLUE), T("Archaea", 32, TEAL))
        for label, cartoon in zip(labels, pair):
            place_label(label, cartoon, dirs=(UP,), buff=0.27)
        self.play(FadeIn(labels), run_time=0.7)
        self.at("Both domains are")
        prokaryotes = boxed_label("Prokaryotes", TEXT, size=32).move_to(point(0, -3.08))
        self.play(FadeIn(prokaryotes), run_time=1.36)
        self.at("Most are single")
        self.play(FadeOut(prokaryotes), FadeOut(labels), run_time=0.72)
        self.at("some grow in")
        blue_chain = cell_filament(-3.25, BLUE, 3)
        teal_filament = cell_filament(2.55, TEAL, 5)
        self.play(LaggedStart(*(TransformFromCopy(pair[0], c) for c in blue_chain),
                              *(TransformFromCopy(pair[1], c) for c in teal_filament),
                              lag_ratio=0.18), run_time=2.2)
        self.at("Under a classroom")
        self.play(FadeOut(blue_chain, shift=DOWN * 0.20), FadeOut(teal_filament, shift=DOWN * 0.20),
                  run_time=1.06)
        self.at("can look alike", lead=1.32)
        self.play(*(ShowPassingFlash(c.outline.copy().set_fill(opacity=0).set_stroke(TEXT, 10),
                                    time_width=0.45) for c in pair), run_time=2.65)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        pair = microscope_cells()
        self.add(lens(wide=True), *pair)
        self.at("Look at these")
        large = microscope_cells("large")
        self.play(*(Transform(old, new) for old, new in zip(pair, large)), run_time=2.15)
        self.at("Their shapes and sizes")
        self.play(*(Rotate(c, angle=0.22, about_point=c.get_center()) for c in pair), run_time=2.52)
        q = prediction_card()
        self.at("Can the microscope", lead=0.6)
        self.play(FadeIn(q.question), run_time=1.1)
        self.at("place one in", lead=0.5)
        self.play(LaggedStart(*(c.outline.animate(rate_func=there_and_back).set_fill(color, 0.85)
                               for c, color in zip(pair, (BLUE, TEAL))), lag_ratio=0.57),
                  run_time=3.60)
        self.at("Choose yes or no")
        self.play(LaggedStart(*(FadeIn(c) for c in q.chips), lag_ratio=0.55), run_time=2.04)
        self.finish()


class S05Pause(PredictPause):
    QUESTION = QUESTION
    OPTIONS = OPTIONS
    CHIPS_AT = CHOICES_AT
    CARD = PREDICT_CARD
    RING_AT = (5.58, -2.90, 0)
    SECONDS = 4.5

    def backdrop(self):
        return VGroup(lens(wide=True), microscope_cells("turned"))

    def construct(self):
        self.add(self.backdrop())
        self.add(prediction_card())
        ring, run = countdown(self.SECONDS, center=self.RING_AT, radius=0.62, color=TEXT)
        self.add(ring)
        self.play(run)


BLUE_ROW, TEAL_ROW = "ACGUACG", "ACUUACC"
DIFFERENCES = tuple(i for i, (b, a) in enumerate(zip(BLUE_ROW, TEAL_ROW)) if b != a)


def sequence_strips(highlight=False):
    rows, labels = VGroup(), VGroup()
    for letters, y, color, name in ((BLUE_ROW, 1.12, BLUE, "Bacteria"), (TEAL_ROW, -1.12, TEAL, "Archaea")):
        blocks = VGroup()
        for i, letter in enumerate(letters):
            evidence_color = color if i in DIFFERENCES else TEXT
            block = boxed_label(letter, size=40, min_size=40, box=(1.13, 1.12), pad=0.12,
                                stroke=3, fill_opacity=0.24)
            block.box.set_stroke(evidence_color, 5 if highlight and i in DIFFERENCES else 3)
            block.box.set_fill(evidence_color, 0.47 if highlight and i in DIFFERENCES else 0.24)
            blocks.add(block)
        blocks.arrange(RIGHT, buff=0.15).move_to(point(1.30, y))
        rows.add(blocks)
        labels.add(VGroup(T(name, 33, color, weight=BOLD), T("schematic", 28, TEXT))
                   .arrange(DOWN, buff=0.16).move_to(point(-4.71, y)))
    title = T("Ribosomal RNA", 40, TEXT, weight=BOLD).move_to(point(0.35, 2.79))
    return rows, labels, title


def protein_blocks():
    blocks = VGroup(*(RoundedRectangle(width=1.15, height=0.79, corner_radius=0.13,
                                       stroke_color=TEXT, stroke_width=4, fill_color=TEXT,
                                       fill_opacity=0.52) for _ in range(3)))
    return blocks.arrange(RIGHT, buff=0.05).move_to(point(1.50, -2.85))


class S06Sequence(SpokenScene):
    def construct(self):
        field = lens(wide=True)
        pair = microscope_cells("turned")
        card = prediction_card()
        self.add(field, pair, card)
        stop = RoundedRectangle(width=3.1, height=4.90, corner_radius=0.25,
                                color=RED, stroke_width=7, fill_color=RED, fill_opacity=0.29)
        self.play(FadeOut(card), FadeOut(pair), run_time=0.56)
        self.at("appearance has reached", lead=1.14)
        self.play(ReplacementTransform(field, stop), run_time=1.13)
        looks = T("Looks", 42, TEXT, weight=BOLD).move_to(stop)
        self.play(FadeIn(looks), run_time=0.65)
        self.at("key must change")
        self.play(FadeOut(looks), run_time=0.37)
        self.play(stop.animate.shift(LEFT * 4.8), run_time=1.12)
        self.play(FadeOut(stop, shift=LEFT * 0.12), run_time=0.55)
        rows, labels, title = sequence_strips()
        self.at("RNA offers", lead=0.86)
        self.play(FadeIn(rows[0], shift=RIGHT * 0.38), FadeIn(rows[1], shift=LEFT * 0.38),
                  run_time=1.5)
        self.play(FadeIn(title), run_time=0.58)
        self.play(FadeIn(labels), run_time=0.68)
        self.at("Every cell uses")
        blocks = protein_blocks()
        label = T("Protein", 30, TEXT).next_to(blocks, LEFT, buff=0.33)
        self.play(LaggedStart(*(GrowFromCenter(c) for c in blocks), lag_ratio=0.7), run_time=2.36)
        self.at("build proteins")
        self.play(FadeIn(label), run_time=0.61)
        self.play(FadeOut(VGroup(blocks, label)), run_time=0.56)
        self.at("sequence patterns differ")
        for i in DIFFERENCES:
            self.play(*(rows[j][i].box.animate.set_stroke(color, 5).set_fill(color, 0.47)
                        for j, color in enumerate((BLUE, TEAL))), run_time=1.05)
        self.finish()


def chemistry_cells():
    return VGroup(cell(BLUE, -3.2, 1.14, 1.48), cell(TEAL, 3.2, 1.14, 1.48))


def comparison_branches():
    return VGroup(
        route((0, -2.13), (-1.57, -1.22), (-3.20, -0.05), color=BLUE, width=14),
        route((0, -2.13), (1.57, -1.22), (3.20, -0.05), color=TEAL, width=14),
    )


class S07Compare(SpokenScene):
    def construct(self):
        rows, labels, title = sequence_strips(highlight=True)
        self.add(rows, labels, title)
        self.at("a labeled strip", lead=0.43)
        strips = VGroup(*(RoundedRectangle(width=9.31, height=1.48, corner_radius=0.19,
                                           color=color, stroke_width=3).move_to(point(1.30, y))
                           for color, y in ((BLUE, 1.12), (TEAL, -1.12))))
        self.play(LaggedStart(*(Create(strip.set_stroke(width=12)) for strip in strips), lag_ratio=0.33),
                  run_time=2.65)
        self.at("Matching positions line", lead=0.6)
        matches = VGroup()
        for i, block in enumerate(rows[0]):
            if i not in DIFFERENCES:
                lower = rows[1][i]
                middle = (block.get_bottom() + lower.get_top()) / 2
                matches.add(RoundedRectangle(width=0.40, height=0.71, corner_radius=0.12,
                                             color=TEXT, stroke_width=2, fill_color=TEXT,
                                             fill_opacity=0.43).move_to(middle))
        self.play(LaggedStart(*(GrowFromCenter(link) for link in matches), lag_ratio=0.26), run_time=1.65)
        self.at("differences flash", lead=0.1)
        contrasts = [rows[j][i].box for i in DIFFERENCES for j in range(2)]
        self.play(LaggedStart(*(box.animate(rate_func=there_and_back)
                               .set_stroke(width=14).set_fill(opacity=0.70)
                               for box in contrasts), lag_ratio=0.22), run_time=1.96)
        self.at("compare these patterns")
        relatedness = T("Relatedness", 34, TEXT).move_to(point(0.30, -2.77))
        self.play(LaggedStart(*(link.animate(rate_func=there_and_back).set_fill(TEXT, 0.95)
                               for link in matches), lag_ratio=0.22), run_time=1.48)
        self.at("judge relatedness", lead=0.42)
        self.play(FadeIn(relatedness), run_time=0.72)
        self.at("Early comparisons separated")
        tracks = comparison_branches()
        segments = VGroup(*(Line(strip.get_corner(DL) + RIGHT * 0.11, strip.get_corner(DR) + LEFT * 0.11,
                                 color=color, stroke_width=12)
                            for strip, color in zip(strips, (BLUE, TEAL))))
        self.play(FadeOut(VGroup(rows, labels, title, matches, relatedness, strips)),
                  FadeIn(segments), run_time=0.64)
        self.play(*(ReplacementTransform(segment, track) for segment, track in zip(segments, tracks)),
                  run_time=1.43)
        cells = chemistry_cells()
        self.play(LaggedStart(*(GrowFromCenter(c) for c in cells), lag_ratio=0.34), run_time=1.26)
        early = VGroup(T("Typical bacteria", 30, BLUE), T("Methane-making microbes", 30, TEAL))
        for label, cartoon in zip(early, cells):
            place_label(label, cartoon, dirs=(UP,), buff=0.28)
        self.play(FadeIn(early[1]), run_time=0.58)
        self.at("typical bacteria")
        self.play(FadeIn(early[0]), run_time=0.65)
        self.at("Where looks failed", lead=0.25)
        self.play(*(c.outline.animate(rate_func=there_and_back).set_fill(color, 0.84)
                    for c, color in zip(cells, (BLUE, TEAL))), run_time=1.55)
        self.at("molecules still differed", lead=0.20)
        self.play(*(ShowPassingFlash(t.copy().set_stroke(width=35), time_width=0.64) for t in tracks),
                  run_time=1.60)
        self.play(FadeOut(early), run_time=0.42)
        self.finish()


def chemistry_diagrams():
    diagrams = VGroup()
    for center, color in ((-3.2, BLUE), (3.2, TEAL)):
        def block(x, y, width, height, ink):
            return RoundedRectangle(width=width, height=height, corner_radius=0.09, color=ink,
                                    stroke_width=4, fill_color=ink, fill_opacity=0.38).move_to(point(x, y))
        head = block(center - 1.43, -1.77, 0.86, 0.9, color)
        link = block(center - 0.595, -1.77, 0.81, 0.70, TEXT)
        tails = VGroup(block(center + 0.81, -1.57, 2.00, 0.21, color),
                       block(center + 0.81, -1.97, 2.00, 0.21, color))
        diagram = VGroup(head, link, tails)
        diagram.head, diagram.link, diagram.tails = head, link, tails
        diagrams.add(diagram)
    return diagrams


def chemistry_evidence():
    walls = VGroup(
        boxed_label("Peptidoglycan in most", BLUE, size=29, pad=0.19).move_to(point(-3.2, -0.52)),
        boxed_label("No peptidoglycan", TEAL, size=29, pad=0.19).move_to(point(3.2, -0.52)),
    )
    links = VGroup(T("Typical ester links", 30, BLUE), T("Typical ether links", 30, TEAL))
    for label, x in zip(links, (-3.2, 3.2)):
        label.move_to(point(x, -2.60))
    return walls, links


def chemistry_panels():
    return TwoPanel("Bacteria", "Archaea", colors=(BLUE, TEAL),
                    top=3.29, bottom=-3.05, gap=0.4, width=12.4)


def wall_ring(cartoon):
    return cartoon.outline.copy().scale(1.10).set_fill(opacity=0).set_stroke(BLUE, 10)


class S08Chemistry(SpokenScene):
    def construct(self):
        cells, branches, panels = chemistry_cells(), comparison_branches(), chemistry_panels()
        walls, links = chemistry_evidence()
        self.add(branches, cells)
        self.at("Cell chemistry adds")
        self.play(FadeOut(branches), FadeIn(panels), run_time=1.32)
        extra_wall = wall_ring(cells[0])
        self.at("Most bacteria have")
        self.play(Create(extra_wall), run_time=1.42)
        self.at("peptidoglycan in their", lead=0.15)
        self.play(FadeIn(walls[0]), run_time=0.83)
        self.at("Archaeal walls have")
        self.play(ShowPassingFlash(cells[1].outline.copy().set_fill(opacity=0).set_stroke(TEAL, 11),
                                  time_width=0.56), run_time=1.05)
        self.play(FadeIn(walls[1]), run_time=0.66)
        diagrams = chemistry_diagrams()
        self.at("In a membrane", lead=0.14)
        self.play(*(GrowFromCenter(d.head) for d in diagrams), run_time=1.12)
        self.at("a chemical link", lead=0.14)
        self.play(*(GrowFromCenter(d.link) for d in diagrams), run_time=0.76)
        self.at("the fatty tails", lead=0.31)
        self.play(*(GrowFromEdge(d.tails, LEFT) for d in diagrams), run_time=1.54)
        self.at("bacteria use ester", lead=0.55)
        self.play(diagrams[0].link.animate.set_stroke(BLUE, 6).set_fill(BLUE, 0.67),
                  diagrams[0].head.animate.set_fill(BLUE, 0.75),
                  diagrams[0].tails.animate.set_fill(BLUE, 0.75), run_time=0.83)
        self.play(FadeIn(links[0]), run_time=0.79)
        self.at("archaea use ether", lead=0.55)
        self.play(diagrams[1].link.animate.set_stroke(TEAL, 6).set_fill(TEAL, 0.67),
                  diagrams[1].head.animate.set_fill(TEAL, 0.75),
                  diagrams[1].tails.animate.set_fill(TEAL, 0.75), run_time=0.83)
        self.play(FadeIn(links[1]), run_time=0.85)
        self.at("No single sketch", lead=0.24)
        self.play(*(d.head.animate.set_fill(color, 0.38) for d, color in zip(diagrams, (BLUE, TEAL))),
                  *(d.tails.animate.set_fill(color, 0.38) for d, color in zip(diagrams, (BLUE, TEAL))),
                  run_time=1.38)
        self.at("full pattern of evidence", lead=0.80)
        self.play(LaggedStart(*(c.outline.animate(rate_func=there_and_back).set_fill(color, 0.84)
                               for c, color in zip(cells, (BLUE, TEAL))), lag_ratio=0.47),
                  run_time=2.30)
        self.finish()


def placement_gate(open_gate=False):
    frame = RoundedRectangle(width=3.34, height=4.22, corner_radius=0.14, stroke_color=TEAL,
                             stroke_width=6, fill_color="#193339", fill_opacity=1).move_to(point(3.46, 0.42))
    leaves = VGroup(*(Rectangle(width=1.44, height=3.89, stroke_color=TEAL, stroke_width=3,
                                fill_color=TEAL, fill_opacity=0.41).move_to(point(x, 0.42))
                     for x in (2.71, 4.21)))
    if open_gate:
        for leaf, x in zip(leaves, (1.98, 4.94)):
            leaf.stretch_to_fit_width(0.22).move_to(point(x, 0.42))
    title = T("Archaea", 37, TEAL, weight=BOLD).move_to(point(3.46, 2.88))
    return frame, leaves, title


def placement_tiles(slotted=False):
    labels = ("Archaeal sequence", "No peptidoglycan", "Typical ether links")
    x = -0.18 if slotted else -0.60
    return VGroup(*(boxed_label(name, TEXT, size=29, pad=0.20, box=(3.35, 0.68),
                                 min_size=29, fill_opacity=0.20).move_to(point(x, y))
                    for name, y in zip(labels, (1.65, 0.47, -0.71))))


def placement_tracks():
    return VGroup(
        route((1.68, 0.47), (1.77, 0.47), (1.88, 0.47), color=TEAL, width=8),
        route((0.38, -1.38), (1.74, -2.38), (3.01, -2.71), (5.14, -2.71), color=BLUE, width=8),
    )


def placed_cell():
    return cell(TEAL, 3.46, 0.42, 1.21)


class S09Place(SpokenScene):
    def construct(self):
        cells, panels = chemistry_cells(), chemistry_panels()
        walls, links = chemistry_evidence()
        diagrams = chemistry_diagrams()
        for d, color in zip(diagrams, (BLUE, TEAL)):
            d.link.set_stroke(color, 6).set_fill(color, 0.67)
        old = VGroup(panels, walls, links, diagrams, wall_ring(cells[0]), cells[0])
        mystery = cells[1]
        self.add(old, mystery)
        self.at("Now the mystery cell")
        self.play(FadeOut(old), run_time=0.47)
        self.play(Transform(mystery, cell(TEAL, -4.65, 0.42, 1.75)), run_time=1.18)
        tiles = placement_tiles()
        for phrase, tile in zip(("archaeal sequence pattern", "no peptidoglycan", "typical ether"),
                                tiles):
            self.at(phrase, lead=0.46)
            self.play(FadeIn(tile, shift=RIGHT * 0.15), run_time=1.22)
        frame, leaves, title = placement_gate()
        self.at("Together those traits", lead=0.52)
        self.play(FadeIn(frame), FadeIn(leaves), run_time=0.92)
        self.at("support archaea")
        self.play(FadeIn(title), run_time=0.69)
        teal_path, blue_path = placement_tracks()
        blue = T("Bacteria", 31, BLUE).move_to(point(4.02, -3.21))
        self.at("A different pattern", lead=0.26)
        self.play(Create(blue_path), run_time=1.36)
        self.at("support bacteria")
        self.play(FadeIn(blue), run_time=0.66)
        self.at("The gate opens", lead=0.64)
        target = placement_tiles(slotted=True)
        self.play(*(Transform(t, s) for t, s in zip(tiles, target)), Create(teal_path), run_time=1.25)
        opened = placement_gate(open_gate=True)[1]
        self.play(*(Transform(leaf, pos) for leaf, pos in zip(leaves, opened)), run_time=1.04)
        self.play(FadeOut(tiles), run_time=0.42)
        self.bring_to_front(mystery)
        self.play(ReplacementTransform(mystery, placed_cell()), run_time=1.48)
        self.finish()


def tree():
    root = point(0, -2.72)
    first, second = point(0, -1.68), point(2.18, -0.48)
    tips = (-4.18, 0.86, 4.32)
    blue = route((0, -1.68), (-2.59, -0.58), (-4.18, 0.98), color=BLUE, width=21)
    teal = route((2.18, -0.48), (1.34, 0.17), (0.86, 0.98), color=TEAL, width=21)
    gold = route((2.18, -0.48), (3.49, 0.02), (4.32, 0.67), color=GOLD, width=21)
    common = VGroup(Line(root, first, color=TEXT, stroke_width=23),
                    Line(first, second, color=TEXT, stroke_width=19))
    root_marker = Dot(root, radius=0.26, color=TEXT)
    cells = VGroup(*(cell(color, x, 1.72, 1.05, round_cell=color == GOLD)
                     for x, color in zip(tips, (BLUE, TEAL, GOLD))))
    nucleus = Circle(radius=0.51, color=GOLD, stroke_width=4).move_to(cells[2])
    cells[2].add(nucleus)
    labels = VGroup(*(T(name, 34, color, weight=BOLD).move_to(point(x, 3.18))
                      for x, name, color in zip(tips, ("Bacteria", "Archaea", "Eukarya"), (BLUE, TEAL, GOLD))))
    root_label = T("Shared root", 31, TEXT).move_to(point(0, -3.22))
    root_group = VGroup(root_marker, root_label)
    return VGroup(blue, teal, gold), common, cells, labels, root_group, scope_tag("schematic", size=28, color=TEXT)


class S10Tree(SpokenScene):
    def construct(self):
        frame, leaves, archaea = placement_gate(open_gate=True)
        tracks = placement_tracks()
        blue_label = T("Bacteria", 31, BLUE).move_to(point(4.02, -3.21))
        mystery = placed_cell()
        self.add(frame, leaves, archaea, tracks[0], tracks[1], blue_label, mystery)
        branches, common, cells, labels, root_group, tag = tree()
        self.at("Place the domains")
        self.play(FadeOut(VGroup(frame, leaves, archaea, blue_label, mystery)), run_time=0.42)
        self.play(ReplacementTransform(tracks[1], branches[0]),
                  ReplacementTransform(tracks[0], branches[1]),
                  run_time=1.29)
        self.play(Create(branches[2]), run_time=0.59)
        stair = VMobject(stroke_color=GREY, stroke_width=5).set_points_as_corners(
            [point(x, y) for x, y in [(-5.7, -2.9), (-4.8, -2.9), (-4.8, -2.28),
                                     (-3.86, -2.28), (-3.86, -1.68), (-3.13, -1.68)]]
        )
        self.at("not steps", lead=0)
        self.play(Create(stair), run_time=0.68)
        self.play(FadeOut(stair), run_time=0.66)
        self.at("Sequence comparisons show")
        self.play(Create(common[1]), run_time=1.15)
        self.play(LaggedStart(*(GrowFromCenter(c) for c in cells), lag_ratio=0.49), run_time=2.56)
        self.at("All branches share", lead=0.35)
        self.play(Create(common[0]), GrowFromCenter(root_group[0]), run_time=1.02)
        trace = VGroup(*branches, common[1]).copy().set_stroke(TEXT, 42)
        for path in trace:
            path.reverse_points()
        self.play(FadeIn(root_group[1]),
                  LaggedStart(*(ShowPassingFlash(path, time_width=0.55) for path in trace), lag_ratio=0.20),
                  run_time=1.75)
        self.at("course drawing is simplified", lead=0.23)
        self.play(FadeIn(tag), run_time=0.74)
        self.at("Archaea and Eukarya", lead=0.45)
        self.play(FadeIn(labels[1]), FadeIn(labels[2]), run_time=0.78)
        self.at("more closely related", lead=0.13)
        self.play(ShowPassingFlash(common[1].copy().set_stroke(WHITE, 43), time_width=0.60),
                  *(cells[i].outline.animate(rate_func=there_and_back).set_fill(color, 0.85)
                    for i, color in ((1, TEAL), (2, GOLD))), run_time=2.0)
        self.at("either is to bacteria", lead=0.26)
        self.play(FadeIn(labels[0]), run_time=0.90)
        self.finish()


def ordered_path():
    specimen = cell(TEAL, -4.61, 1.14, 1.70)
    nucleus = boxed_label("Nucleus?", TEXT, size=32).move_to(point(-0.97, 1.14))
    molecular = boxed_label("Molecular evidence", TEXT, size=32).move_to(point(1.07, -0.84))
    domain = boxed_label("Archaea", TEAL, size=33).move_to(point(4.78, -0.84))
    links = VGroup(
        route((-2.81, 1.14), (-2.50, 1.14), (-2.18, 1.14)),
        route((-0.97, 0.66), (-0.79, 0.18), (-0.25, -0.40)),
        route((molecular.get_right()[0] + 0.14, -0.84), (3.56, -0.84),
              (domain.get_left()[0] - 0.14, -0.84), color=TEAL),
    )
    return specimen, nucleus, molecular, domain, links


class S11Limit(SpokenScene):
    def construct(self):
        branches, shared, cells, labels, root_label, tag = tree()
        self.add(branches, shared, cells, labels, root_label, tag)
        specimen, nucleus, molecular, domain, links = ordered_path()
        self.at("This path has")
        self.play(FadeOut(VGroup(cells[0], cells[2], labels, root_label, tag, shared)),
                  ReplacementTransform(cells[1], specimen),
                  *(ReplacementTransform(b, link) for b, link in zip(branches, links)),
                  run_time=1.96)
        self.at("places an unknown", lead=0.31)
        self.play(LaggedStart(FadeIn(nucleus), FadeIn(molecular), FadeIn(domain), lag_ratio=0.48),
                  run_time=2.37)
        stop = boxed_label("Species", TEXT, size=37, box=(2.72, 0.95), fill_opacity=0.25)
        stop.box.set_stroke(RED, 8).set_fill("#632B31", 1)
        stop.move_to(point(4.78, -2.42))
        stop_line = Line(point(4.78, -1.28), point(4.78, -1.80), color=RED, stroke_width=20)
        self.at("does not identify", lead=0.38)
        self.play(Create(stop_line), run_time=0.83)
        self.at("every species")
        self.play(FadeIn(stop), run_time=0.9)
        self.at("Keep the method")
        self.play(FadeOut(VGroup(stop, stop_line)), run_time=0.81)
        self.play(ShowPassingFlash(links[0].copy().set_stroke(TEXT, 20), time_width=0.55),
                  specimen.outline.animate(rate_func=there_and_back).set_fill(TEAL, 0.85), run_time=1.48)
        self.at("Classify by ordered")
        takeaway = caption("Classify by ordered traits", size=34, y=-2.78)
        self.play(FadeIn(takeaway), nucleus.box.animate.set_fill("#536471", 1),
                  ShowPassingFlash(links[1].copy().set_stroke(TEXT, 19), time_width=0.54), run_time=1.63)
        self.at("use molecular evidence", lead=0.8)
        self.play(swap(takeaway, caption("Where looks fail, use molecular evidence", size=34, y=-2.78),
                       run_time=1.15),
                  nucleus.box.animate.set_fill(TEXT, 0.16),
                  molecular.box.animate.set_fill("#536471", 1),
                  ShowPassingFlash(links[2].copy().set_stroke(TEAL, 18), time_width=0.59), run_time=1.75)
        self.finish()


class S12End(EndCard):
    LINE = "Classify by ordered traits; where looks fail, use molecular evidence."
