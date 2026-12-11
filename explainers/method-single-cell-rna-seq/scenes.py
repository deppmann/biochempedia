"""Single-cell RNA sequencing, timed to the supplied word alignment."""

from bp_parts import *
from bp_style import EndCard

# Color map: slate for structure, blue for sequencing, yellow for attention,
# gold for questions and study dates, red for QC exclusions. Blue, orange and
# green distinguish cell origins in the workflow. In expression plots only,
# pale gray is zero detected signal and orange is high detected signal.
ORANGE = "#F29E4C"
ORIGINS = (BLUE, ORANGE, GREEN)
ZERO = "#CFD7E2"
SLATE = "#2A3648"
EDGE = "#53647D"
INK_BLUE = "#86ADCC"
TALLY = ((2, 0, 0), (1, 1, 0), (0, 2, 1), (0, 0, 2))
PREDICTION = "More Gene 1 signal per cell, or twice as many orange dots?"


def xy(x, y):
    return np.array((x, y, 0.0))


def label(text, x, y, size=30, color=TEXT):
    return T(text, size, color).move_to(xy(x, y))


def schematic():
    return scope_tag("Schematic", size=28, color=TEXT)


def panel(x, y, w, h, color=EDGE, fill=SLATE):
    return RoundedRectangle(width=w, height=h, corner_radius=.19,
                            stroke_color=color, stroke_width=2,
                            fill_color=fill, fill_opacity=1).move_to(xy(x, y))


def organic(points, color, fill):
    return VMobject(stroke_color=color, stroke_width=3, fill_color=fill,
                    fill_opacity=1).set_points_smoothly([*points, points[0]])


def cell(kind, at, radius):
    color = ORIGINS[kind]
    fill = interpolate_color(ManimColor(SLATE), ManimColor(color), .23)
    if kind == 0:
        silhouette = Circle(radius=radius, color=color, stroke_width=3,
                            fill_color=fill, fill_opacity=1)
    elif kind == 1:
        silhouette = Ellipse(width=2.15 * radius, height=1.58 * radius,
                             color=color, stroke_width=3, fill_color=fill,
                             fill_opacity=1).rotate(-.22)
    else:
        contour = ((-1, -.22), (-.63, .24), (-.76, .77), (-.22, .53),
                   (.18, .92), (.37, .39), (.91, .37), (.59, -.04),
                   (.83, -.60), (.27, -.48), (-.16, -.85), (-.44, -.44))
        silhouette = organic([radius * xy(*p) for p in contour], color, fill)
    return silhouette.move_to(at)


def rna(center, width=.9, count=3):
    # Abstract transcript marks. The wave is a glyph for RNA, not a data curve.
    marks = []
    for i in range(count):
        y = (i - (count - 1) / 2) * .18
        span = width * (1 - .15 * i)
        points = [center + xy(t * span, y + .05 * np.sin(t * TAU * 1.35 + i))
                  for t in np.linspace(-.5, .5, 17)]
        marks.append(VMobject(stroke_color=TEXT, stroke_width=2.8)
                     .set_points_smoothly(points))
    return VGroup(*marks)


TISSUE_SITES = ((-4.3, .62), (-2.25, 1.32), (.02, .8), (2.27, 1.28),
                (4.45, .54), (-3.34, -1.12), (-1.04, -.95), (1.32, -.99),
                (3.68, -1.05))
TISSUE_KINDS = (0, 1, 2, 0, 1, 2, 1, 0, 2)
SAMPLED = (0, 1, 2)


def tissue():
    contour = ((-5.9, .8), (-4.95, 2.05), (-2.4, 2.48), (0, 2.24),
               (2.46, 2.5), (5.05, 1.98), (5.8, .85), (5.55, -1.3),
               (4.14, -2.13), (1.21, -2.25), (-1.56, -2.28),
               (-4.34, -2.12), (-5.68, -1.1))
    section = organic([xy(*p) for p in contour], EDGE, SLATE)
    cells = VGroup(*(cell(k, xy(*p), .83) for k, p in zip(TISSUE_KINDS, TISSUE_SITES)))
    marks = VGroup(*(rna(c.get_center(), .84) for c in cells))
    ring = Circle(radius=1.0, color=YELLOW, stroke_width=4).move_to(cells[0])
    return section, cells, marks, ring


HOOK_QUESTION = "Which cells make up a tissue?"


class S01Hook(SpokenScene):
    def construct(self):
        section, cells, marks, ring = tissue()
        self.add(section, cells, schematic())
        self.at("which cells make")
        self.play(FadeIn(label(HOOK_QUESTION, 0, 3.19, 39, GOLD)), run_time=.75)
        self.at("which genes does", lead=.55)
        self.play(LaggedStart(*(c.animate.set_fill(
            interpolate_color(ManimColor(SLATE), ManimColor(ORIGINS[k]), .39))
            for c, k in zip(cells, TISSUE_KINDS)), lag_ratio=.15), run_time=2.7)
        self.at("cells make rna", lead=.55)
        self.play(LaggedStart(*(Create(m) for m in marks), lag_ratio=.24), run_time=3.15)
        self.at("single -cell rna sequencing", lead=.28)
        self.play(Create(ring), cells[0].animate.set_fill("#406B82"), run_time=1.05)
        self.at("rna captured from", lead=.36)
        tag = label("Sampled cell", -4.24, -2.84, 32, YELLOW)
        self.play(FadeIn(tag, shift=UP * .14), run_time=.5)
        self.play(marks[0].animate.set_stroke(width=5),
                  cells[0].animate.set_fill("#78A7BE"), section.animate.set_fill("#202A3A"),
                  ring.animate.scale(1.14).set_stroke(width=6), run_time=2.7)
        self.finish()


class S02Title(TitleCard):
    TITLE = "Single-Cell RNA Sequencing"
    LESSON = "Single-Cell RNA Sequencing"

    def construct(self):
        section, cells, marks, ring = tissue()
        backdrop = VGroup(section, cells, marks, ring).set_opacity(.14)
        self.add(backdrop)
        title = T(self.TITLE, size=54, font=TITLE_FONT)
        fit(title, max_w=11.5)
        rule = Line(LEFT * 1.15, RIGHT * 1.15, color=GOLD, stroke_width=3)
        title_group = VGroup(title, rule).arrange(DOWN, buff=.3)
        self.play(FadeIn(title_group), run_time=.4)
        self.wait(1.2)
        self.play(FadeOut(title_group), run_time=.4)


LANES = (1.66, 0, -1.66)


def dna_bar(at, color):
    body = RoundedRectangle(width=.93, height=.13, corner_radius=.05,
                            stroke_width=0, fill_color=TEXT, fill_opacity=1).move_to(at)
    cap = Rectangle(width=.24, height=.13, stroke_width=0,
                    fill_color=color, fill_opacity=1).align_to(body, RIGHT).set_y(at[1])
    return VGroup(body, cap)


def pipeline_lanes():
    frames = VGroup(*(panel(-3.86, y, 4.8, 1.46, col)
                      for y, col in zip(LANES, ORIGINS)))
    cells = VGroup(*(cell(i, xy(-5.27, y), .56) for i, y in enumerate(LANES)))
    rnas = VGroup(*(rna(c.get_center(), .67) for c in cells))
    copies = VGroup(*(VGroup(*(dna_bar(xy(-2.65, y + j * .25), col)
                              for j in (-1, 0, 1)))
                      for y, col in zip(LANES, ORIGINS)))
    arrows = VGroup(*(Arrow(xy(-4.49, y), xy(-3.52, y), buff=0, color=GREY,
                            stroke_width=3, max_tip_length_to_length_ratio=.2)
                      for y in LANES))
    headers = VGroup(label("Captured RNA", -5.10, 3.0), label("DNA copies", -2.40, 3.24))
    barcode = boxed_label("Cell barcode", size=30, color=BLUE).move_to(xy(.26, 2.62))
    leader = Line(xy(-2.26, 2.00), barcode.get_bottom() + DOWN * .10,
                  color=BLUE, stroke_width=2.3)
    return frames, cells, rnas, copies, arrows, headers, barcode, leader


class S03SeparateBarcode(SpokenScene):
    def construct(self):
        section, old_cells, old_marks, ring = tissue()
        frames, cells, rnas, copies, arrows, headers, barcode, leader = pipeline_lanes()
        tagged_bars = VGroup(*(bar[1] for group in copies for bar in group))
        bare_bars = [[bar[0] for bar in group] for group in copies]
        self.add(section, old_cells, old_marks, ring, schematic())
        self.at("we separate tissue", lead=.60)
        self.play(FadeOut(ring), FadeOut(section), FadeOut(old_cells[3:]), FadeOut(old_marks[3:]),
                  LaggedStart(*(AnimationGroup(ReplacementTransform(old_cells[i], cells[i]),
                                               ReplacementTransform(old_marks[i], rnas[i]))
                                for i in SAMPLED), lag_ratio=.19), run_time=2.65)
        self.play(FadeIn(frames.set_z_index(-1)), FadeIn(headers[0]), run_time=.72)
        self.at("we copy each", lead=.45)
        self.play(LaggedStart(*(AnimationGroup(Create(a), f.animate.set_fill("#3C4E66"))
                                for a, f in zip(arrows, frames)), lag_ratio=.45), run_time=1.57)
        self.play(LaggedStart(*(AnimationGroup(*(TransformFromCopy(mark, bar)
                                                for mark, bar in zip(row, bars)))
                               for row, bars in zip(rnas, bare_bars)), lag_ratio=.48),
                  frames.animate.set_fill(SLATE), run_time=2.65)
        self.play(FadeIn(headers[1]), run_time=.55)
        self.at("each cell's dna copies", lead=.48)
        self.play(LaggedStart(*(GrowFromEdge(cap, LEFT) for cap in tagged_bars),
                              lag_ratio=.18),
                  LaggedStart(*(f.animate.set_fill(interpolate_color(ManimColor(SLATE), ManimColor(c), .25))
                                for f, c in zip(frames, ORIGINS)), lag_ratio=.35), run_time=2.6)
        self.at("cell barcode", lead=.45)
        self.play(Create(leader), FadeIn(barcode), run_time=.60)
        self.finish()


def result_tick(at, color, gene):
    trace = VGroup(*(Rectangle(width=.055, height=h, stroke_width=0,
                               fill_color=TEXT, fill_opacity=1).move_to(at + xy(i * .087, 0))
                     for i, h in enumerate(np.roll((.13, .24, .17, .27), gene))))
    tag = Square(side_length=.115, stroke_width=0, fill_color=color,
                 fill_opacity=1).move_to(at + xy(-.14, 0))
    return VGroup(trace, tag)


def tally_world():
    xcols = (1.30, 3.13, 4.96)
    rows = (1.10, .19, -.72, -1.63)
    board = panel(-.04, -.22, 12.35, 5.25)
    cols = VGroup(*(panel(x, -.23, 1.55, 4.52, col,
                           interpolate_color(ManimColor(SLATE), ManimColor(col), .13))
                    for x, col in zip(xcols, ORIGINS)))
    genes = Ledger([(f"Gene {i}", "—", TEXT) for i in range(1, 5)],
                   top_left=(-2.80, rows[0]), row_h=.91, key_w=2.15, width=2.75)
    row_labels = VGroup(*(row[0] for row in genes.rows))
    dividers = VGroup(*(Line(xy(-2.93, y), xy(5.72, y), color=EDGE, stroke_width=1.5)
                        for y in (1.60, .65, -.26, -1.17)))
    counts = VGroup(*(VGroup(*(label(str(TALLY[i][j]), x, y, 38,
                                    ORIGINS[j] if TALLY[i][j] else ZERO)
                               for i, y in enumerate(rows))) for j, x in enumerate(xcols)))
    cell_labels = VGroup(*(label(f"Cell {j + 1}", x, 1.82, 28, col)
                          for j, (x, col) in enumerate(zip(xcols, ORIGINS))))
    rows_label = fit_text("One row\nper gene", max_w=2.3, size=30, min_size=28).move_to(xy(-4.64, -.22))
    cols_label = label("One column per cell", 2.92, 3.11, 34, GOLD)
    return board, cols, row_labels, dividers, counts, cell_labels, rows_label, cols_label


class S04PoolSort(SpokenScene):
    def construct(self):
        frames, cells, rnas, copies, arrows, headers, barcode, leader = pipeline_lanes()
        for f, col in zip(frames, ORIGINS):
            f.set_fill(interpolate_color(ManimColor(SLATE), ManimColor(col), .25))
        self.add(frames.set_z_index(-1), cells, rnas, copies, arrows, headers, barcode, leader, schematic())
        self.at("tag tells us", lead=.40)
        self.play(LaggedStart(*(AnimationGroup(row.animate.shift(RIGHT * .30),
                                               f.animate.set_fill("#43556D"))
                                for row, f in zip(copies, frames)),
                              lag_ratio=.38), run_time=2.2)
        self.at("we pool tagged", lead=.75)
        self.play(FadeOut(barcode), FadeOut(leader), run_time=.45)
        block = boxed_label("Sequencing", color=BLUE, size=30, box=(2.15, 1.21),
                            fill_opacity=.35).move_to(xy(1.35, 0))
        instrument = panel(1.25, 0, 3.24, 4.78, EDGE).set_z_index(-2)
        routes = VGroup(*(VMobject(stroke_color=col, stroke_width=3).set_points_as_corners(
            [xy(-1.38, y), xy(-.86, y), xy(-.20, 0), xy(.12, 0)])
                          for y, col in zip(LANES, ORIGINS)))
        self.play(FadeIn(instrument), FadeIn(block), LaggedStart(*(Create(route) for route in routes),
                                             lag_ratio=.22), run_time=1.5)
        reads = [(i, j) for j in range(3) for i in range(4) for _ in range(TALLY[i][j])]
        self.play(LaggedStart(*(row.animate.scale(.43).move_to(xy(.02, .27-j*.27))
                               for j, row in enumerate(copies)), lag_ratio=.29), run_time=2.2)
        self.at("code of that pooled", lead=.15)
        self.play(FadeOut(copies, shift=RIGHT * .35),
                  instrument.animate.set_fill("#395771"),
                  block.box.animate.set_fill(BLUE, opacity=.45),
                  block.label.animate.set_color(TEXT), run_time=2.4)
        pool_order = sorted(reads, key=lambda item: (item[0] + item[1]) % 3)
        ticks = VGroup(*(result_tick(xy(3.18 + (n % 5) * .62, 1.10 - (n // 5) * .62),
                                     ORIGINS[j], i)
                         for n, (i, j) in enumerate(pool_order)))
        self.at("resulting sequences", lead=.85)
        self.play(LaggedStart(*(FadeIn(tick, shift=RIGHT * .38) for tick in ticks),
                              lag_ratio=.11), instrument.animate.set_fill(SLATE), run_time=2.6)
        self.at("group results by", lead=.38)
        board, cols, genes, dividers, counts, cells_head, rows_note, cols_note = tally_world()
        self.play(FadeOut(frames), FadeOut(cells), FadeOut(rnas), FadeOut(arrows),
                  FadeOut(headers), FadeOut(block), FadeOut(routes), FadeOut(instrument), run_time=.53)
        self.play(FadeIn(board.set_z_index(-2)), FadeIn(cols.set_z_index(-1)), run_time=.50)
        offsets = np.zeros((4, 3), dtype=int)
        moves = []
        for tick, (i, j) in zip(ticks, pool_order):
            n = offsets[i, j]
            offsets[i, j] += 1
            moves.append(tick.animate.move_to(counts[j][i].get_center() + xy((n - (TALLY[i][j] - 1) / 2) * .43, 0)))
        self.play(LaggedStart(*moves, lag_ratio=.06), run_time=2.12)
        self.at("we tally what", lead=.42)
        self.play(FadeOut(ticks), FadeIn(counts), run_time=.6)
        self.at("one row per", lead=.48)
        self.play(FadeIn(dividers), FadeIn(genes), FadeIn(rows_note), run_time=.77)
        self.at("one column per", lead=.48)
        self.play(FadeIn(cells_head), FadeIn(cols_note), run_time=.76)
        self.finish()


def color_scale(x, bottom, height, title, size=28):
    steps = 16
    ramp = VGroup(*(Rectangle(width=.24, height=height / steps + .006, stroke_width=0,
                              fill_opacity=1, fill_color=interpolate_color(
                                  ManimColor(ZERO), ManimColor(ORANGE), i / (steps - 1)))
                    .move_to(xy(x, bottom + height * (i + .5) / steps))
                    for i in range(steps)))
    high = label("High", x, bottom + height + .32, 28, ORANGE)
    none = label("None", x, bottom - .26, 28, ZERO)
    name = T(title, size, line_spacing=.82).move_to(xy(x, bottom + height + 1.05))
    return VGroup(ramp, high, none, name)


CLOUD_SPECS = ((-.55, .45, .25, .27, 112), (.49, .46, .24, .22, 72),
               (.20, -.46, .32, .22, 55))


def cloud_positions():
    rng = np.random.default_rng(456)
    for x, y, sx, sy, count in CLOUD_SPECS:
        theta = rng.uniform(0, TAU, count)
        r = np.sqrt(rng.uniform(0, 1, count))
        yield [(x + sx * a * np.cos(t), y + sy * a * np.sin(t)) for a, t in zip(r, theta)]


def cloud_world(bounds=(-6.08, 3.20, -2.56, 2.52), radius=.085):
    x0, x1, y0, y1 = bounds
    board = panel((x0 + x1) / 2, (y0 + y1) / 2, x1 - x0 + .20, y1 - y0 + .20)
    plot = Plot((x0 + .23, x1 - .22, y0 + .20, y1 - .24), (-1, 1), (-1, 1),
                color=EDGE, stroke=2)
    groups = VGroup(*(VGroup(*(Dot(plot.pt(x, y), radius=radius, color=INK_BLUE)
                                for x, y in positions)) for positions in cloud_positions()))
    return board, plot, groups


class S05Readout(SpokenScene):
    def construct(self):
        _, cols, _, _, counts, cells_head, _, _ = tally_world()
        col = VGroup(cols[0], counts[0], cells_head[0])
        board, plot, groups = cloud_world()
        focus = groups[0][0]
        ring = Circle(.21, color=YELLOW, stroke_width=3).move_to(focus)
        self.add(col.set_z_index(1), schematic())
        self.at("on this plot")
        self.play(FadeIn(board.set_z_index(-2)), Create(plot), run_time=.83)
        self.at("each dot represents", lead=.45)
        self.play(ReplacementTransform(col, focus), Create(ring), run_time=1.1)
        one = label("One dot = one cell", -1.34, 3.15, 34, YELLOW)
        self.play(FadeIn(one), run_time=.5)
        self.at("similar measured rna", lead=.55)
        self.play(FadeOut(ring), FadeOut(one), run_time=.40)
        rng = np.random.default_rng(60)
        scattered = VGroup(*(VGroup(*(Dot(plot.pt(*rng.uniform(-.89, .89, 2)),
                                            radius=.085, color=INK_BLUE) for _ in group))
                             for group in groups))
        self.play(LaggedStart(*(FadeIn(g) for g in scattered), lag_ratio=.28), run_time=1.1)
        self.remove(focus)
        self.play(ReplacementTransform(scattered, groups), run_time=2.75)
        clusters = label("Clusters", -1.30, 3.13, 35)
        self.at("called a cluster", lead=.12)
        self.play(FadeIn(clusters), run_time=.48)
        self.at("number of dots shows", lead=.24)
        large = groups[0]
        ellipse = Ellipse(width=large.width + .35, height=large.height + .29,
                          color=YELLOW, stroke_width=3).move_to(large)
        most = label("Most cells", large.get_x(), -1.64, 32, YELLOW)
        pointer = Arrow(most.get_top() + UP * .12, ellipse.get_bottom() + DOWN * .12,
                        buff=0, color=YELLOW, stroke_width=2.7, tip_length=.18)
        region = ellipse.copy().set_fill("#556979", opacity=.90).set_stroke(width=0).set_z_index(-1)
        self.play(Create(ellipse), FadeIn(region), run_time=1.20)
        self.play(Create(pointer), FadeIn(most), run_time=1.15)
        self.at("color shows how", lead=.57)
        self.play(FadeOut(ellipse), FadeOut(region), FadeOut(pointer), FadeOut(most), run_time=.58)
        scale = color_scale(5.02, -1.50, 2.50, "Detected RNA\none gene")
        scale_back = panel(5.03, .10, 2.96, 5.40)
        self.play(FadeIn(scale_back), FadeIn(scale[0]), FadeIn(scale[3]), run_time=1.8)
        self.at("pale gray means", lead=.58)
        self.play(LaggedStart(groups[0].animate.set_color(ZERO), groups[2].animate.set_color(ZERO),
                              lag_ratio=.43), FadeIn(scale[2]), scale_back.animate.set_fill("#3B4759"), run_time=2.5)
        self.at("bright orange means", lead=.66)
        high = groups[1]
        area = Ellipse(width=high.width+.30, height=high.height+.28,
                       stroke_width=0, fill_color="#634E3B", fill_opacity=.95).move_to(high)
        area.set_z_index(-1)
        self.play(high.animate.set_color(ORANGE), FadeIn(scale[1]), FadeIn(area), run_time=2.95)
        self.finish()


def sample_world():
    panels = TwoPanel("Sample 1: 100 cells", "Sample 2: 100 cells", colors=(ZERO, ZERO),
                      width=12.70, gap=3.22, top=2.48, bottom=-2.82, size=32)
    for frame in (panels.left_frame, panels.right_frame):
        frame.set_fill(SLATE, opacity=1).set_z_index(-2)
    heads = VGroup(panels.left_head, panels.right_head)
    avg = label("Average: Gene 1", 0, 1.58, 28)
    sampled = label("Same sampling", 0, 2.20, 28)
    scale = color_scale(0, -2.10, .92, "Detected RNA\nGene 1")
    # Highest-signal dots are nearest the shared scale in both panels.
    lights, grays, plots, bars, folds = (VGroup() for _ in range(5))
    for i, (x, sign, orange_count) in enumerate(((-3.98, 1, 10), (3.98, -1, 20))):
        chart = Plot((x - 2.06, x + 2.06, .08, 1.48), (0, 1), (0, 2.2),
                     color=EDGE, stroke=2)
        baseline = chart.pt(.5, 0)
        height = chart.pt(.5, i + 1)[1] - baseline[1]
        bar = RoundedRectangle(width=1.25, height=height, corner_radius=.065,
                               stroke_width=0, fill_color=ORANGE, fill_opacity=.86)
        bar.move_to(baseline + UP * height / 2)
        fold = label(f"{i + 1}x", x + 1.23, .71, 34, TEXT)
        plots.add(chart)
        bars.add(bar)
        folds.add(fold)
        positive = VGroup()
        gray = VGroup()
        for n in range(100):
            row, column = divmod(n, 5)
            if n < orange_count:
                px = x + sign * (.73 + column * .21)
                py = -.52 - row * .292
                positive.add(Dot(xy(px, py), radius=.080, color=ORANGE))
            else:
                r, c = divmod(n - orange_count, 15)
                px = x - sign * (1.87 - c * .168)
                py = -.52 - r * .292
                gray.add(Dot(xy(px, py), radius=.050, color=ZERO))
        lights.add(positive)
        grays.add(gray)
    return (VGroup(panels.left_frame, panels.right_frame), heads, avg, sampled,
            scale, lights, grays, plots, bars, folds)


def sample_question():
    words = question_card(PREDICTION.replace(", or", ",\nor"), y=3.17, size=30,
                          color=TEXT, max_w=11.7).move_to(xy(0, 3.17))
    backdrop = panel(0, 3.17, 11.78, 1.09, "#8A6D36", "#664A24")
    return VGroup(backdrop, words)


class S06Predict(SpokenScene):
    def construct(self):
        frames, heads, avg, sampled, scale, lights, grays, plots, bars, folds = sample_world()
        self.add(frames, plots, schematic())
        self.at("bar averages all", lead=.65)
        self.play(FadeIn(avg), GrowFromEdge(bars[0], DOWN), run_time=1.42)
        self.at("some cells show", lead=.4)
        self.play(LaggedStart(*(FadeIn(d, shift=DOWN*.12) for d in grays), lag_ratio=.3),
                  run_time=2.0)
        self.at("changing the mix", lead=.47)
        self.play(LaggedStart(*(FadeIn(d, shift=UP * .12) for d in lights), lag_ratio=.45),
                  FadeIn(scale), run_time=2.1)
        self.at("collected 100 cells", lead=.55)
        self.play(LaggedStart(*(FadeIn(h, shift=DOWN * .17) for h in heads), lag_ratio=.65),
                  run_time=1.7)
        self.at("same way for", lead=.15)
        self.play(FadeIn(sampled), run_time=.78)
        self.at("bar sets the baseline", lead=.49)
        self.play(bars[0].animate.set_fill("#FFC084", opacity=.86), frames[0].animate.set_fill("#35445C"), run_time=1.52)
        self.play(FadeIn(folds[0]), run_time=.49)
        self.at("bar doubles it", lead=.57)
        self.play(GrowFromEdge(bars[1], DOWN), frames[1].animate.set_fill("#35445C"),
                  run_time=1.40)
        self.play(frames.animate.set_fill(SLATE, opacity=1),
                  bars[0].animate.set_fill(ORANGE, opacity=.86), run_time=.45)
        self.play(FadeIn(folds[1]), run_time=.49)
        self.at("do the orange", lead=.10)
        question = sample_question()
        question[0].set_fill("#282C36")
        self.play(FadeIn(question), run_time=1.06)
        self.play(question[0].animate.set_fill("#664A24"), run_time=4.00, rate_func=linear)
        self.finish()


class S07Pause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*sample_world(), schematic(), sample_question())
        self.wait(4.5)


class S08Answer(SpokenScene):
    def construct(self):
        frames, heads, avg, sampled, scale, lights, grays, plots, bars, folds = sample_world()
        question = sample_question()
        self.add(frames, heads, avg, sampled, scale, lights, grays, plots, bars, folds,
                 schematic(), question)
        self.at("if you guessed")
        self.play(FadeOut(question), frames.animate.set_fill("#35445C"), run_time=.62)
        bar_rings = VGroup(*(SurroundingRectangle(b, buff=.10, color=YELLOW,
                                                 stroke_width=3, corner_radius=.08) for b in bars))
        self.play(LaggedStart(*(Create(r) for r in bar_rings), lag_ratio=.48), run_time=2.75)
        self.at("blending all cells", lead=.50)
        self.play(FadeOut(bar_rings), bars.animate.set_opacity(.40),
                  frames.animate.set_fill(SLATE), run_time=2.2)
        self.at("you matched the shade", lead=.70)
        tick = scale[0][-1].get_center()
        paths = VGroup(*(Line(xy(g.get_x() + s*.60, -.54), tick + xy(-s*.16, .0),
                               color=ORANGE, stroke_width=3)
                         for s, g in ((1, lights[0]), (-1, lights[1]))))
        self.play(LaggedStart(*(Create(p) for p in paths), lag_ratio=.57),
                  lights.animate.set_stroke(ORANGE, width=2), run_time=2.25)
        brackets = VGroup(*(SurroundingRectangle(g, buff=.13, color=ORANGE,
                                                  stroke_width=2.6, corner_radius=.09) for g in lights))
        count_labels = VGroup(label("10 orange dots", -3.98, -2.50, 29, ORANGE),
                              label("20 orange dots", 3.98, -2.50, 29, ORANGE))
        self.at("counted 10 versus", lead=-.20)
        self.play(LaggedStart(*(AnimationGroup(Create(b), FadeIn(t, shift=UP * .10),
                                               f.animate.set_fill("#403A39"))
                                for b, t, f in zip(brackets, count_labels, frames)),
                              lag_ratio=.55), run_time=2.2)
        self.at("show the same", lead=.38)
        same = label("Same signal per orange dot", 0, 3.18, 34, GOLD)
        self.play(FadeIn(same), scale[0][-1].animate.set_stroke(YELLOW, width=3),
                  frames.animate.set_fill("#524238"), run_time=1.75)
        self.at("the second sample has", lead=.55)
        self.play(bars.animate.set_opacity(.86), frames.animate.set_fill(SLATE),
                  brackets[1].animate.set_stroke(YELLOW, width=4), run_time=2.1)
        self.finish()


def qc_world():
    panels = TwoPanel("Most cells kept", "Few cells kept", colors=(BLUE, BLUE), top=2.86,
                      bottom=-3.0, gap=.44, width=12.5)
    for frame in (panels.left_frame, panels.right_frame):
        frame.set_fill(SLATE, opacity=1)
    positions = [(x, y) for group in cloud_positions() for x, y in group[::3]]
    full, upper, retained = [], [], []
    for side, x in enumerate((-3.24, 3.24)):
        kept = {3, 39, 58, 70, 79} if side else set(range(len(positions))) - set(range(4, len(positions), 8))
        bounds = ((x - 2.62, x + 2.62, -2.66, 2.49),
                  (x - 2.62, x + 2.62, .37, 1.89),
                  (x - 1.06, x + 2.68, -2.74, -1.22))
        for stage, box in zip((full, upper, retained), bounds):
            plot = Plot(box, (-1, 1), (-1, 1), color=EDGE, stroke=2)
            included, excluded = VGroup(), VGroup()
            for i, (u, v) in enumerate(positions):
                if i in kept:
                    included.add(Dot(plot.pt(u, v), radius=.061,
                                     color=BLUE if stage is retained else INK_BLUE))
                elif stage is not retained:
                    dot = Dot(plot.pt(u, v), radius=.061, color=INK_BLUE)
                    if stage is upper:
                        dot.set_color(ZERO).set_opacity(.34)
                    excluded.add(dot)
            stage.append(VGroup(plot, included, excluded))
    return panels, full, upper, retained


class S09Qc(SpokenScene):
    def construct(self):
        panels, full, upper, retained = qc_world()
        self.add(panels.left_frame, panels.right_frame, *full, schematic())
        after = VGroup(*(label("Cells\nwe kept", x, -1.99, 28) for x in (-5.25, 1.23)))
        self.at("set aside some", lead=.6)
        self.play(LaggedStart(*(plot[2].animate.set_color(ZERO) for plot in full), lag_ratio=.72),
                  panels.left_frame.animate.set_fill("#384A61"),
                  panels.right_frame.animate.set_fill("#384A61"), run_time=2.85)
        self.at("quality control", lead=0)
        self.play(FadeIn(label("Quality control", 0, 3.27, 34, GOLD)),
                  *(plot[2].animate.set_opacity(.34) for plot in full), run_time=1.45)
        self.at("plots below show", lead=.62)
        self.play(*(Transform(a, b) for a, b in zip(full, upper)), run_time=1.25)
        self.play(*(Create(b[0]) for b in retained), FadeIn(after),
                  *(TransformFromCopy(a[1], b[1]) for a, b in zip(full, retained)), run_time=1.85)
        self.at("run on the left", lead=.63)
        self.play(FadeIn(panels.left_head),
                  retained[0][1].animate.set_color(INK_BLUE),
                  panels.left_frame.animate.set_fill("#394E63"), run_time=3.7)
        self.at("run on the right", lead=.67)
        self.play(FadeIn(panels.right_head), retained[0][1].animate.set_color(BLUE),
                  panels.left_frame.animate.set_fill(SLATE), run_time=1.5)
        self.play(retained[1][1].animate.set_color(INK_BLUE),
                  panels.right_frame.animate.set_fill("#394E63"), run_time=2.6)
        self.finish()


def receptor_cards():
    panels = TwoPanel("Many immature cells", "Most mature cells", colors=(BLUE, ORANGE),
                      top=2.56, bottom=-2.65, width=12.1, gap=.56, size=33)
    for frame in (panels.left_frame, panels.right_frame):
        frame.set_fill(SLATE, opacity=1)
    cards, plots, diagrams, bars = (VGroup() for _ in range(4))
    for side, x in enumerate((-3.16, 3.16)):
        for i, y in enumerate((.79, -1.17)):
            cards.add(panel(x, y, 5.07, 1.66, EDGE, "#35445B"))
            mark = cell(0, xy(x - 1.76, y), .47)
            mark.set_stroke(ORIGINS[0] if not side else ORANGE)
            diagrams.add(mark)
            plot = Plot((x - .97, x + 2.23, y - .52, y + .59), (0, 5), (0, 1),
                        color=ZERO, stroke=1.7)
            plots.add(plot)
            heights = ((.25, .19, .30, .16), (.16, .30, .23, .19))[i] if not side else (1.0,)
            slots = (1, 2, 3, 4) if not side else ((1,) if i == 0 else (4,))
            bars.add(VGroup(*(Rectangle(width=.35, height=h * 1.0, stroke_width=0,
                                         fill_color=ORANGE if side else INK_BLUE, fill_opacity=1)
                              .move_to(plot.pt(j, 0) + UP * h / 2)
                              for j, h in zip(slots, heights))))
    return panels, cards, plots, diagrams, bars


class S10Example(SpokenScene):
    def construct(self):
        panels, cards, plots, diagrams, bars = receptor_cards()
        diagrams.set_z_index(1)
        chart_positions = diagrams.copy()
        for card, diagram in zip(cards, diagrams):
            diagram.scale(1.42).set_x(card.get_x())
        self.add(panels.left_frame, panels.right_frame, cards, diagrams)
        self.at("mouse smell sensing")
        self.play(LaggedStart(*(card.animate.set_fill("#43536B") for card in cards),
                              lag_ratio=.37), run_time=2.32)
        self.at("genes that make", lead=.27)
        self.play(FadeIn(label("Smell-sensor gene RNA", 0, -3.10, 32)), run_time=1.75)
        self.at("in 2015 han", lead=.27)
        self.play(FadeIn(label("Hanchate et al., 2015 · Schematic", 0, 3.24, 36, GOLD)),
                  run_time=1.2)
        self.at("used single -cell", lead=.55)
        self.play(LaggedStart(*(diagram.animate.set_stroke(width=4) for diagram in diagrams),
                              lag_ratio=.46), run_time=3.0)
        self.at("schematic charts sketch", lead=.48)
        self.play(LaggedStart(*(Succession(Transform(diagram, target), Create(plot))
                                for diagram, target, plot in zip(diagrams[:2], chart_positions[:2], plots[:2])),
                              lag_ratio=.5),
                  *(card.animate.set_fill("#35445B") for card in cards[:2]),
                  run_time=3.2)
        self.at("many immature cells", lead=.6)
        self.play(FadeIn(panels.left_head), LaggedStart(
            *(GrowFromEdge(bar, DOWN) for group in bars[:2] for bar in group),
            lag_ratio=.52), panels.left_frame.animate.set_fill("#3B5873"), run_time=4.3)
        self.at("in most mature", lead=.55)
        self.play(FadeIn(panels.right_head),
                  *(Transform(diagram, target) for diagram, target in zip(diagrams[2:], chart_positions[2:])),
                  *(card.animate.set_fill("#35445B") for card in cards[2:]),
                  panels.right_frame.animate.set_fill("#604A37"), run_time=1.4)
        self.play(LaggedStart(*(AnimationGroup(Create(plot), GrowFromEdge(group[0], DOWN))
                                for plot, group in zip(plots[2:], bars[2:])),
                              lag_ratio=.55), run_time=2.4)
        self.at("the contrast suggests", lead=.42)
        picks = VGroup(*(SurroundingRectangle(g, buff=.10, corner_radius=.08,
                                              color=YELLOW, stroke_width=3) for g in bars[2:]))
        self.play(LaggedStart(*(Create(p) for p in picks), lag_ratio=.69),
                  panels.left_frame.animate.set_fill(SLATE),
                  panels.right_frame.animate.set_fill("#795739"), run_time=3.7)
        self.finish()


class S11Limit(SpokenScene):
    def construct(self):
        board, plot, groups = cloud_world(bounds=(-6.05, .72, -2.49, 2.33), radius=.060)
        clusters = label("Clusters", -2.66, 3.12, 35)
        self.add(board, plot, groups, clusters, schematic())
        self.at("cluster group cells", lead=.60)
        focus = groups[0]
        ring = Ellipse(width=focus.width+.37, height=focus.height+.31,
                       stroke_width=3.4, color=YELLOW).move_to(focus)
        shade = ring.copy().set_fill("#655737", opacity=1).set_stroke(width=0)
        board.set_z_index(-2)
        shade.set_z_index(-1)
        self.play(Create(ring), FadeIn(shade), focus.animate.set_color(YELLOW), run_time=2.9)
        boundary = boxed_label("Similar RNA,\nnot measured function", size=29, color=YELLOW,
                               pad=.28).move_to(xy(3.72, 2.24))
        self.at("not measured function", lead=.60)
        self.play(FadeIn(boundary), run_time=.85)
        self.at("may mark real", lead=.45)
        self.play(groups[1:].animate.set_opacity(.48),
                  board.animate.set_fill("#3A4E66"), run_time=2.52)
        self.at("other measurements can", lead=.43)
        header = label("Other measurements", 3.72, .85, 34)
        choices = VGroup(*(boxed_label(t, color=ZERO, size=29, box=(4.56, .72),
                                       fill_opacity=.12).move_to(xy(3.72, y))
                           for y, t in zip((-.04, -1.12, -2.20),
                                           ("Where they are", "What they look like", "How they respond"))))
        self.play(FadeIn(header, run_time=.65),
                  LaggedStart(*(FadeIn(c, shift=UP * .12) for c in choices),
                              lag_ratio=.75, run_time=4.8))
        self.at("where the cells are", lead=.32)
        self.play(choices[0].box.animate.set_stroke(YELLOW, width=4).set_fill("#62502E", opacity=1), run_time=.58)
        self.at("what they look", lead=.24)
        self.play(choices[0].box.animate.set_stroke(ZERO, width=2.5).set_fill(ZERO, opacity=.12),
                  choices[1].box.animate.set_stroke(YELLOW, width=4).set_fill("#62502E", opacity=1), run_time=.62)
        self.at("how they respond", lead=.25)
        self.play(choices[1].box.animate.set_stroke(ZERO, width=2.5).set_fill(ZERO, opacity=.12),
                  choices[2].box.animate.set_stroke(YELLOW, width=4).set_fill("#62502E", opacity=1), run_time=.65)
        self.finish()


class S12End(EndCard):
    LINE = "Tag DNA copies to group counts by cell. Check proposed types."
