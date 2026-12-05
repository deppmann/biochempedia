"""Planting Past the Edge, chapter two of Distributions, Niches and Tolerances.

COLOUR MAP (chapter one): teal niche, sand coastline and soil, pale blue sea,
dark green occurrence dots, green dune rosettes, orange neighbours, gold λ.
The map, treatments and example λ heights are schematic.
"""
import importlib.util
from pathlib import Path

from bp_parts import *
from bp_style import EndCard

# Load the sibling by path because both Manim entry points are named scenes.py.
spec = importlib.util.spec_from_file_location(
    "niches_chapter_one", Path(__file__).resolve().parents[1] / "scenes.py"
)
chapter_one = importlib.util.module_from_spec(spec)
spec.loader.exec_module(chapter_one)

SAND, SEA = chapter_one.SAND, chapter_one.SEA
DKG, ORANGE, LAMC = chapter_one.DKG, chapter_one.ORANGE, chapter_one.LAMC
rosette, tuft = chapter_one.rosette, chapter_one.tuft
MAP = chapter_one.View(sc=0.92, cs=(-3.9, 0.12))
SITES = ((3.12, -2.2), (5.50, -2.05), (3.98, -0.85),
         (5.65, chapter_one.EDGE_Y), (3.12, 1.58), (5.23, 1.85))
INSIDE, EDGE, BEYOND = (0, 1, 2), (3,), (4, 5)
BEYOND_X = 4.98
QUESTION = "What is implicated?"
QUESTION_CARD = {"size": 34, "y": -3.23}
LAYOUT = (0.12, 6.35, -1.94, 2.38)
BAR_X = (0.56, 1.57, 2.58, 3.63, 4.79, 5.85)
NEUTRAL = (0,) * 12
DISPERSAL = (1.30, 1.45, 1.20, 1.40, 1.28, 1.53, 1.19, 1.38, 1.28, 1.52, 1.19, 1.42)
BIOTIC = DISPERSAL[:8] + (0.55, 1.48, 0.68, 1.38)
CONDITIONS = DISPERSAL[:6] + (0.91, 1.10, 0.51, 0.62, 0.61, 0.73)
FAILURE = (0.55, 0.66, 0.48, 0.70, 0.61, 0.74, 0.45, 0.60, 0.41, 0.55, 0.49, 0.58)


def pos(x, y):
    return np.array([x, y, 0])


def label(words, x, y, color=TEXT, size=30, weight=NORMAL):
    return T(words, size, color, weight=weight).move_to(pos(x, y))


def map_scope():
    return scope_tag(size=28, color=TEXT).move_to(pos(-3.90, -3.27))


def coastline():
    world = chapter_one.map_base(MAP, label=False)
    edge = world["edge"][0]
    edge.set_z_index(1)
    edge_label = label("range edge", -4.18, 0.89, size=28).set_z_index(3)
    dots = chapter_one.found_dots(MAP, r=0.08).set_z_index(2)
    return world["base"], edge, edge_label, dots


def map_picture(occurrences=False):
    base, edge, edge_label, dots = coastline()
    return VGroup(base, edge, edge_label, dots if occurrences else VGroup(), map_scope())


def panel(width, height, color=GREY, opacity=0.16):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.16,
        stroke_color=color, stroke_width=2.5, fill_color=color, fill_opacity=opacity,
    )


def seed(size=0.7, color=SAND):
    return Ellipse(width=size * 0.52, height=size, stroke_width=2,
                   stroke_color=TEXT, fill_color=color, fill_opacity=1).rotate(-PI / 5)


def thermometer():
    tube = RoundedRectangle(width=0.27, height=1.05, corner_radius=0.13,
                            color=BLUE, stroke_width=4, fill_color=BG, fill_opacity=1).shift(UP * 0.13)
    bulb = Circle(radius=0.24, stroke_width=3, color=BLUE, fill_color=BLUE,
                  fill_opacity=1).shift(DOWN * 0.49)
    stem = Line(DOWN * 0.49, UP * 0.16, color=BLUE, stroke_width=7)
    ticks = VGroup(*[Line(pos(0.23, y), pos(0.37, y), color=BLUE, stroke_width=2)
                     for y in (0.05, 0.27, 0.49)])
    return VGroup(tube, bulb, stem, ticks).move_to(ORIGIN)


def stop_seed():
    mark = RegularPolygon(n=8, radius=0.30, color=RED, stroke_width=4,
                          fill_color=BG, fill_opacity=1).move_to(pos(0.34, 0.1))
    stop = Line(LEFT * 0.13, RIGHT * 0.13, color=RED, stroke_width=5).move_to(mark)
    return VGroup(seed(1).shift(LEFT * 0.28), mark, stop).move_to(ORIGIN)


def hypothesis_cards(terms=False):
    words = ("abiotic limit", "biotic limit", "dispersal limit") if terms else (
        "conditions", "neighbours", "never arrived"
    )
    result = []
    for y, color, icon, word in zip(
        (1.95, 0.10, -1.75), (BLUE, ORANGE, SAND),
        (thermometer(), tuft(1.15), stop_seed()), words,
    ):
        plate = panel(5.9, 1.52, color).move_to(pos(3.18, y))
        icon.move_to(pos(1.18, y))
        name = label(word, 3.89, y, color, size=32, weight=BOLD)
        result.append((plate, icon, name))
    return result


def niche_inset():
    plot = Plot((0.85, 5.85, -1.66, 2.26), (0, 1), (0, 1),
                xlabel="temperature", label_size=28, color=TEXT)
    low = plot.pt(chapter_one.BOX_T[0], chapter_one.BOX_M[0])
    high = plot.pt(chapter_one.BOX_T[1], chapter_one.BOX_M[1])
    box = Rectangle(width=high[0] - low[0], height=high[1] - low[1],
                    color=TEAL, stroke_width=5, fill_color=TEAL, fill_opacity=0.26)
    box.move_to((low + high) / 2)
    moisture = label("soil moisture", 2.02, 2.59, size=28)
    rule = label("λ ≥ 1 without immigrants", 3.15, -2.87, TEAL, 32)
    return VGroup(plot, moisture), box, rule


def plot_tiles(paired=False, cleared=False, plants=True):
    """Identical site centres in every scene, including the site on the range edge."""
    result = []
    for i, (x, y) in enumerate(SITES):
        centre = MAP.P(x, y)
        soil = Square(side_length=0.79, stroke_color=TEXT, stroke_width=2.2,
                      fill_color=SAND, fill_opacity=0.98).move_to(centre)
        split = Line(centre + DOWN * 0.37, centre + UP * 0.37, color=BG, stroke_width=2.5)
        left = -1 if i % 2 else 1
        neighbours = VGroup(*[
            tuft(0.22).move_to(centre + pos(dx, 0.23))
            for dx in ((0.21 * left,) if cleared else (-0.21, 0.21))
        ])
        crop = VGroup(*[
            rosette(0.31, DKG).move_to(centre + pos(dx, -0.12 if paired else 0))
            for dx in ((-0.20, 0.20) if paired else (0,))
        ]) if plants else VGroup()
        result.append(VGroup(soil, split if paired else VGroup(),
                             neighbours if paired else VGroup(), crop).set_z_index(2))
    return result


def controls_label():
    return label("inside controls", -3.84, -2.43, size=28).set_z_index(3)


def glove():
    hand = Polygon(
        pos(-0.75, -0.66), pos(-0.72, -0.20), pos(-0.27, -0.01),
        pos(-0.50, 0.45), pos(-0.41, 0.61), pos(-0.23, 0.59),
        pos(0.12, 0.27), pos(0.56, 0.49), pos(0.71, 0.38),
        pos(0.67, 0.22), pos(0.88, 0.26), pos(1.00, 0.1),
        pos(0.91, -0.07), pos(0.38, -0.40), pos(0.12, -0.65),
        color=TEXT, stroke_width=3, fill_color=BLUE, fill_opacity=1,
    )
    cuff = RoundedRectangle(width=0.47, height=0.42, corner_radius=0.07, color=TEXT,
                            stroke_width=2.5, fill_color=SEA, fill_opacity=1)
    cuff.move_to(pos(-0.74, -0.49))
    return VGroup(hand, cuff).move_to(ORIGIN)


def storm():
    cloud = VGroup(*[Circle(radius=r, stroke_width=0, fill_color=GREY, fill_opacity=1)
                     .move_to(pos(x, y)) for x, y, r in
                     ((-0.36, 0.05, 0.32), (0.02, 0.2, 0.40), (0.40, 0.04, 0.31))])
    rain = VGroup(*[Line(pos(x, -0.32), pos(x - 0.14, -0.62), color=BLUE, stroke_width=4)
                    for x in (-0.22, 0.13, 0.48)])
    return VGroup(cloud, rain).move_to(ORIGIN)


def calendar():
    page = RoundedRectangle(width=1.24, height=1.1, corner_radius=0.11,
                            stroke_color=TEXT, stroke_width=3, fill_color=SEA, fill_opacity=0.65)
    grid = VGroup(*[Dot(pos(x, y), radius=0.055, color=TEXT)
                    for x in (-0.30, 0, 0.30) for y in (-0.22, 0.03)])
    rule = Line(pos(-0.52, 0.22), pos(0.52, 0.22), color=TEXT, stroke_width=3)
    rings = VGroup(*[Line(pos(x, 0.45), pos(x, 0.68), color=TEXT, stroke_width=3)
                     for x in (-0.35, 0.35)])
    return VGroup(page, grid, rule, rings).move_to(ORIGIN)


def demonstration_soil(width, height, x, y):
    return panel(width, height, SAND, 0.36).move_to(pos(x, y))


def die():
    plate = RoundedRectangle(width=0.64, height=0.64, corner_radius=0.11,
                             color=TEXT, fill_color=BG, fill_opacity=1, stroke_width=3)
    pips = VGroup(*[Dot(pos(x, y), radius=0.049, color=TEXT)
                    for x, y in ((-0.15, 0.15), (0, 0), (0.15, -0.15))])
    return VGroup(plate, pips)


def treatment_demo(split=True):
    if not split:
        soil = demonstration_soil(5.95, 3.45, 3.18, 0.32)
        plants = VGroup(rosette(1.0).move_to(pos(3.18, -0.25)))
        neighbours = VGroup(*[tuft(0.90).move_to(pos(x, 0.80)) for x in (1.65, 3.18, 4.69)])
        return soil, plants, neighbours
    halves = []
    for x in (1.66, 4.70):
        soil = demonstration_soil(2.82, 3.45, x, 0.32)
        plant = rosette(0.9).move_to(pos(x, -0.45))
        neighbours = VGroup(*[tuft(0.84).move_to(pos(x + dx, 0.72)) for dx in (-0.58, 0.58)])
        halves.append((soil, plant, neighbours))
    return halves


def vital_rates():
    icons = (
        rosette(1.16),
        VGroup(rosette(0.57).shift(LEFT * 0.48 + DOWN * 0.2),
               Arrow(LEFT * 0.15, RIGHT * 0.22, buff=0, color=GREEN, stroke_width=4),
               rosette(0.95).shift(RIGHT * 0.66)).scale(0.78),
        VGroup(*[seed(0.43).move_to(pos(x, y)) for x, y in ((-0.36, -0.17), (0, 0.20), (0.37, -0.17))]),
    )
    result = []
    for x, name, icon in zip((1.03, 3.19, 5.33), ("survival", "growth", "seed production"), icons):
        plate = panel(2.13 if name == "seed production" else 1.95, 2.84).move_to(pos(x, 0.61))
        icon.move_to(pos(x, 0.95))
        name = label(name.replace(" ", "\n"), x, -0.12, size=28)
        result.append((plate, icon, name))
    return result


def data_bar(plot, x, value, width, color=LAMC, opacity=0.95):
    floor, top = plot.pt(x, 0), plot.pt(x, max(value, 0.005))
    return Rectangle(width=width, height=top[1] - floor[1], stroke_width=0,
                     fill_color=color, fill_opacity=opacity).move_to((floor + top) / 2)


def chart(values=NEUTRAL):
    """Chart track positions and threshold remain fixed for every outcome."""
    x0, x1, y0, y1 = LAYOUT
    plot = Plot(LAYOUT, (x0, x1), (0, 1.8), color=GREY)
    full = 0.25
    tracks, columns = VGroup(), VGroup()
    for i, x in enumerate(BAR_X):
        for j, dx in enumerate((-0.16, 0.16)):
            opacity = (0.96, 0.59)[j]
            track = data_bar(plot, x + dx, 1.68, full, SAND, (0.15, 0.09)[j])
            bar = data_bar(plot, x + dx, values[2 * i + j], full, opacity=opacity)
            columns.add(bar)
            tracks.add(track)
    threshold = plot.hline(1, color=TEXT)
    threshold.set_z_index(3)
    limit = label("λ = 1", -0.60, plot.pt(x0, 1)[1], size=28)
    heads = VGroup(label("λ (schematic)", 3.21, 3.26, LAMC),
                   label("inside", 1.55, 2.60, SAND),
                   label("edge", 3.62, 2.60, TEXT),
                   label("beyond", BEYOND_X + 0.22, 2.60, SAND))
    legends = VGroup()
    for x, color, opacity, word in (
        (1.16, LAMC, 0.96, "neighbours left"), (4.75, LAMC, 0.59, "neighbours cleared"),
    ):
        name = label(word, x, -2.42, size=28)
        swatch = Square(side_length=0.19, stroke_width=0, fill_color=color,
                        fill_opacity=opacity).next_to(name, LEFT, buff=0.11)
        legends.add(VGroup(swatch, name))
    frame = VGroup(plot, tracks, heads, legends, threshold, limit)
    frame.legends = legends
    return plot, frame, columns


def change_bars(bars, plot, values, sites):
    anims = []
    for i in sites:
        for j, dx in enumerate((-0.16, 0.16)):
            index = 2 * i + j
            target = data_bar(plot, BAR_X[i] + dx, values[index], 0.25,
                              opacity=(0.96, 0.59)[j])
            anims.append(Transform(bars[index], target))
    return AnimationGroup(*anims, lag_ratio=0.10)


def study_map(controls=False):
    base = map_picture()
    base.add(*plot_tiles(paired=True, cleared=True))
    if controls:
        base.add(controls_label())
    return base


def result_title(words, color=LAMC):
    return fit_text(words, max_w=6.85, size=32, min_size=28, color=color).move_to(pos(3.16, -3.14))


def dispersal_summary():
    plate, icon, _ = hypothesis_cards()[2]
    plate.stretch(2.25, 1).move_to(pos(3.19, 0.57))
    icon.scale(1.17).move_to(pos(1.32, 0.57))
    words = label("Seeds may not\nhave arrived", 4.07, 0.57, SAND, 34)
    return VGroup(plate, icon, words)


def result_outline(sites, y_top=2.25, y_bottom=-1.99, color=LAMC):
    left, right = BAR_X[sites[0]] - 0.38, BAR_X[sites[-1]] + 0.38
    return RoundedRectangle(width=right - left, height=y_top - y_bottom,
                            corner_radius=0.11, stroke_color=color,
                            stroke_width=3, fill_opacity=0).move_to(
        pos((left + right) / 2, (y_top + y_bottom) / 2)
    )


def finished_prediction():
    _, frame, bars = chart(CONDITIONS)
    return VGroup(study_map(), frame, bars, result_outline(BEYOND))


def field_icon(kind):
    if kind == "grazer":
        body = Ellipse(width=0.70, height=0.34, fill_color=SAND, fill_opacity=1,
                       stroke_width=0).shift(LEFT * 0.12)
        head = Circle(radius=0.18, stroke_width=0, fill_color=SAND, fill_opacity=1).shift(pos(0.29, 0.15))
        legs = VGroup(*[Line(pos(x, -0.10), pos(x - 0.06, -0.36), color=SAND, stroke_width=4)
                        for x in (-0.32, 0.11)])
        ears = VGroup(*[Line(pos(x, 0.23), pos(x + 0.01, 0.43), color=SAND, stroke_width=4)
                        for x in (0.24, 0.37)])
        return VGroup(body, head, legs, ears)
    if kind == "pathogens":
        leaf = Ellipse(width=0.54, height=0.88, stroke_width=0,
                       fill_color=GREEN, fill_opacity=0.92).rotate(-PI / 4)
        spots = VGroup(*[Dot(pos(x, y), radius=0.075, color=BG)
                         for x, y in ((-0.10, -0.16), (0.12, 0.06), (-0.09, 0.20))])
        return VGroup(leaf, spots)
    roots = VGroup(Line(pos(0, 0.29), pos(0, -0.36), color=SAND, stroke_width=4))
    for side in (-1, 1):
        for y in (0.10, -0.07, -0.22):
            roots.add(Line(pos(0, y), pos(side * 0.28, y - 0.14), color=SAND, stroke_width=3))
            roots.add(Dot(pos(side * 0.31, y - 0.13), radius=0.052, color=TEAL))
    return roots


def field_tests(x=(0.97, 3.20, 5.43), y=-0.62, compact=False):
    cards = []
    for at, kind, words in zip(x, ("grazer", "pathogens", "partners"),
                               ("herbivores", "pathogens", "soil partners")):
        icon = field_icon(kind).move_to(pos(at, y))
        if compact:
            cards.append(icon)
        else:
            plate = panel(2.07, 2.02).move_to(pos(at, y - 0.42))
            words = words.replace(" ", "\n")
            cards.append(VGroup(plate, icon, label(words, at, y - 0.76, size=28)))
    return cards


def comparison(values=(1.24, 1.16, 1.40, 1.34)):
    """A two-by-two comparison at fixed positions for the rule and its applications."""
    xs, bottoms = (3.33, 5.49), (0.78, -1.14)
    heads = VGroup(label("inside", xs[0], 2.72, SAND), label("beyond", xs[1], 2.72, SAND))
    rows = VGroup(label("neighbours\nleft", 0.41, 1.53, ORANGE, 28),
                  label("neighbours\ncleared", 0.41, -0.39, SAND, 28))
    cells, bars = VGroup(), VGroup()
    for r, bottom in enumerate(bottoms):
        for c, x in enumerate(xs):
            p = Plot((x - 0.91, x + 0.91, bottom + 0.12, bottom + 1.43),
                     (0, 1), (0, 1.8))
            frame = panel(1.98, 1.60, SAND, 0.13).move_to(pos(x, bottom + 0.78))
            line = p.hline(1, color=TEXT).set_z_index(3)
            cells.add(VGroup(frame, line))
            bars.add(data_bar(p, 0.5, values[2 * r + c], 0.47, opacity=(0.96, 0.59)[r]))
    unit = label("Dashed line: λ = 1", 0.63, 2.72, size=28)
    return heads, rows, cells, bars, unit


def highlight_row(cells, row):
    color, opacity = ((ORANGE, 0.31), (SAND, 0.28))[row]
    return [cell[0].animate.set_fill(color, opacity) for cell in cells[2 * row:2 * row + 2]]


class S00Title(TitleCard):
    LESSON = "Distributions, Niches and Tolerances"
    TITLE = "Planting Past the Edge"

    def construct(self):
        base, edge, name, _ = coastline()
        self.add(base, edge, name, map_scope())
        lesson = fit_text(self.LESSON, max_w=6.8, size=28, min_size=28).move_to(pos(3.14, 1.00))
        title = T(self.TITLE.replace(" the ", "\nthe "), 54, TEXT, font=TITLE_FONT).move_to(pos(3.14, -0.08))
        rule = Line(LEFT * 1.16, RIGHT * 1.16, color=GOLD, stroke_width=4).move_to(pos(3.14, -1.22))
        self.play(FadeIn(lesson), Write(title), GrowFromCenter(rule), run_time=self.beat(0.49))
        self.finish()


class S01Hook(SpokenScene):
    def construct(self):
        base, edge, name, dots = coastline()
        self.add(base, edge, name, map_scope())
        self.at("a plant's range")
        self.play(LaggedStart(*[GrowFromCenter(dot) for dot in sorted(dots, key=lambda m: m.get_y())],
                              lag_ratio=0.09), run_time=1.9)
        self.at("why does it stop")
        question = boxed_label("Why does it stop there?", color=GOLD, size=36).move_to(pos(3.16, 0.40))
        self.play(edge.animate.set_stroke(LAMC, 6), FadeIn(question), run_time=0.75)
        self.play(edge.animate.set_stroke(TEXT, 5), run_time=0.48)
        self.at("is it the cold", lead=0.76)
        self.play(FadeOut(question), run_time=0.32)
        cards = hypothesis_cards()
        for cue, timing, (plate, icon, name) in zip(
            ("the cold", "the neighbors", "or seeds never"), (0.65, 0.63, 1.15), cards,
        ):
            self.at(cue, lead=0.45)
            self.play(Succession(FadeIn(VGroup(plate, icon)), FadeIn(name)), run_time=timing)
        self.finish()


class S02Link(SpokenScene):
    def construct(self):
        base, edge, name, dots = coastline()
        old = VGroup(*[VGroup(*card) for card in hypothesis_cards()])
        self.add(base, edge, name, dots, map_scope(), old)
        self.at("the first film")
        self.play(FadeOut(old), run_time=0.46)
        axes, box, rule = niche_inset()
        self.at("drew a niche", lead=0.75)
        self.play(Create(axes), run_time=0.7)
        self.play(DrawBorderThenFill(box), run_time=1.05)
        self.at("where lambda stays")
        self.play(FadeIn(rule), run_time=0.62)
        self.at("above one without immigrants")
        self.play(box.animate.set_fill(TEAL, 0.54), run_time=1.25)
        self.at("now we test")
        self.play(FadeOut(VGroup(axes, box, rule), shift=RIGHT * 0.40),
                  edge.animate.set_stroke(LAMC, 7), run_time=0.83)
        target = Circle(radius=0.36, color=LAMC, stroke_width=4).move_to(MAP.P(*SITES[3]))
        self.play(Create(target), run_time=0.62)
        self.play(FadeOut(target), edge.animate.set_stroke(TEXT, 5), run_time=0.48)
        self.finish()


class S03Three(SpokenScene):
    def construct(self):
        self.add(map_picture(occurrences=True))
        cards = hypothesis_cards()
        terms = hypothesis_cards(terms=True)
        self.at("each answer")
        self.play(LaggedStart(*[FadeIn(VGroup(*card)) for card in cards], lag_ratio=0.27), run_time=2.15)
        for begin, named, card, term in zip(
            ("conditions make", "other species", "never arriving"),
            ("an abiotic limit", "a biotic limit", "a dispersal limit"), cards, terms,
        ):
            plate, icon, old = card
            self.at(begin)
            color = plate.get_stroke_color()
            self.play(plate.animate.set_fill(color, 0.40).set_stroke(color, width=4), run_time=0.61)
            self.at(named)
            self.play(swap(old, term[2], run_time=0.70),
                      plate.animate.set_fill(color, 0.22), run_time=0.70)
        self.finish()


class S04Plant(SpokenScene):
    def construct(self):
        base, edge, name, dots = coastline()
        self.add(base, edge, name, dots, map_scope())
        tiles = plot_tiles(plants=False)
        plants = [tile[3] for tile in plot_tiles()]
        demo = demonstration_soil(5.95, 3.42, 3.20, 0.29)
        hand = glove().move_to(pos(3.72, 0.72))
        planted = rosette(1.03).move_to(pos(2.88, -0.47))
        name = label("the dune plant", 3.2, -2.22, GREEN, 32)
        self.at("the direct test")
        self.play(FadeOut(dots), FadeIn(demo), FadeIn(hand), run_time=1.13)
        self.at("plant the species", lead=0.62)
        self.play(hand.animate.shift(LEFT * 0.44 + DOWN * 0.69),
                  LaggedStart(*[FadeIn(tiles[i]) for i in (*BEYOND, *EDGE)], lag_ratio=0.34), run_time=1.0)
        self.play(hand.animate.shift(RIGHT * 0.44 + UP * 0.69),
                  GrowFromCenter(planted),
                  LaggedStart(*[GrowFromCenter(plants[i]) for i in (*BEYOND, *EDGE)], lag_ratio=0.24), run_time=0.94)
        self.play(FadeIn(name), run_time=0.35)
        self.at("follow it for years")
        pages = VGroup(*[calendar().move_to(pos(x, 2.52)) for x in (1.57, 3.20, 4.82)])
        self.play(LaggedStart(*[FadeIn(page, shift=UP * 0.10) for page in pages], lag_ratio=0.48), run_time=1.45)
        self.at("plant the same way", lead=0.6)
        self.play(FadeOut(pages), hand.animate.shift(LEFT * 0.44 + DOWN * 0.69),
                  LaggedStart(*[FadeIn(tiles[i]) for i in INSIDE], lag_ratio=0.40), run_time=1.12)
        self.play(hand.animate.shift(RIGHT * 0.44 + UP * 0.69),
                  LaggedStart(*[GrowFromCenter(plants[i]) for i in INSIDE], lag_ratio=0.28), run_time=1.05)
        self.play(FadeIn(controls_label()), run_time=0.5)
        self.at("transplanting itself")
        self.play(planted.animate.scale(0.70).stretch(0.72, 1),
                  hand.animate.shift(UP * 0.15 + RIGHT * 0.40), run_time=1.2)
        self.at("a bad year")
        cloud = storm().move_to(pos(1.61, 1.15))
        self.play(FadeIn(cloud), run_time=0.45)
        self.play(planted.animate.set_opacity(0.28), FadeOut(hand), run_time=1.05)
        self.finish()


class S05Neighbours(SpokenScene):
    def construct(self):
        self.add(map_picture(), controls_label())
        whole = plot_tiles()
        divided = plot_tiles(paired=True)
        cleared = plot_tiles(paired=True, cleared=True)
        soil, plants, neighbours = treatment_demo(split=False)
        self.add(*whole, soil, plants, neighbours)
        left, right = treatment_demo()
        self.at("then split every site")
        self.play(FadeOut(VGroup(soil, plants, neighbours)),
                  LaggedStart(*[ReplacementTransform(a, b) for a, b in zip(whole, divided)], lag_ratio=0.06),
                  run_time=0.65)
        self.play(LaggedStart(*[FadeIn(VGroup(*half)) for half in (left, right)], lag_ratio=0.12),
                  run_time=1.35)
        self.at("randomly chosen plots")
        random_die = die().move_to(pos(2.5, 2.66))
        random_label = label("random", 3.61, 2.66, size=28)
        self.play(GrowFromCenter(random_die), run_time=0.46)
        self.play(Rotate(random_die, PI / 2), FadeIn(random_label), run_time=0.87)
        self.at("clear away the neighboring plants")
        clear_label = label("neighbours cleared", 4.82, -1.86, SAND, 28)
        self.play(FadeOut(right[2], shift=UP * 0.58),
                  LaggedStart(*[ReplacementTransform(a[2], b[2]) for a, b in zip(divided, cleared)],
                              lag_ratio=0.11), run_time=1.33)
        self.play(FadeIn(clear_label), run_time=0.54)
        self.at("on the others")
        left_label = label("neighbours left", 1.54, -1.86, ORANGE, 28)
        self.play(left[0].animate.set_stroke(ORANGE, 5), FadeIn(left_label), run_time=1.00)
        self.finish()


class S06Lambda(SpokenScene):
    def construct(self):
        self.add(study_map())
        measures = vital_rates()
        for cue, (plate, icon, name), timing in zip(
            ("count survival", "growth and seed", "seed production"),
            measures, (0.98, 0.52, 1.00),
        ):
            self.at(cue, lead=0.30)
            self.play(ShowPassingFlash(plate.copy().set_stroke(LAMC, 4)),
                      FadeIn(VGroup(plate, icon)), run_time=timing * 0.7)
            self.play(FadeIn(name), run_time=timing * 0.3)
        self.at("the whole life cycle")
        self.play(LaggedStart(*[plate.animate.set_stroke(TEAL, 4) for plate, _, _ in measures],
                              lag_ratio=0.40), run_time=1.38)
        self.at("from those")
        _, frame, bars = chart()
        self.play(FadeOut(VGroup(*[item for plate, _, name in measures for item in (plate, name)])),
                  LaggedStart(*[FadeOut(icon, target_position=pos(3.18, 0.66), scale=0.25)
                                for _, icon, _ in measures], lag_ratio=0.15), run_time=0.80)
        self.at("estimate lambda", lead=0.65)
        self.play(FadeIn(frame), run_time=1.22)
        self.add(bars)
        self.at("one season's survival")
        plate = panel(5.87, 3.69, SAND, 0.20).move_to(pos(3.19, 0.30))
        neg = label("First-year survival", 3.19, -0.81, size=34)
        first_year = rosette(1.57).move_to(pos(3.19, 0.78))
        slash = Line(pos(2.56, 0.15), pos(3.82, 1.41), color=RED, stroke_width=7)
        back = Line(pos(2.56, 1.41), pos(3.82, 0.15), color=RED, stroke_width=7)
        self.play(FadeOut(VGroup(frame, bars)), run_time=0.36)
        self.play(FadeIn(plate), GrowFromCenter(first_year), run_time=0.55)
        self.play(FadeIn(neg), run_time=0.33)
        self.at("is not enough")
        self.play(Create(slash), Create(back), run_time=0.73)
        self.finish()


class S07Dispersal(SpokenScene):
    def construct(self):
        plot, frame, bars = chart()
        self.add(study_map(), frame, bars)
        self.at("first possible result")
        self.play(change_bars(bars, plot, DISPERSAL, (*INSIDE, *EDGE)), run_time=1.85)
        self.at("lambda beyond the edge")
        self.play(change_bars(bars, plot, DISPERSAL, BEYOND), run_time=2.50)
        self.at("with or without neighbors")
        outline = result_outline(BEYOND)
        self.play(Create(outline), run_time=1.26)
        self.at("the species can live there")
        beyond_sites = VGroup(*[
            SurroundingRectangle(plot_tiles(paired=True, cleared=True)[i], buff=0.055,
                                 color=GREEN, stroke_width=4).set_z_index(3) for i in BEYOND
        ])
        survives = result_title("Transplants can persist here", GREEN)
        self.play(Create(beyond_sites), FadeIn(survives), run_time=1.34)
        self.at("seeds have not arrived")
        cap = result_title("Result 1: dispersal limit (likely)")
        self.play(swap(survives, cap, run_time=0.94),
                  FadeOut(VGroup(frame, bars, outline, beyond_sites)), run_time=0.94)
        self.play(FadeIn(dispersal_summary()), run_time=0.72)
        self.finish()


class S08Dune(SpokenScene):
    def construct(self):
        land = map_picture()
        experiment = VGroup(*plot_tiles(paired=True, cleared=True))
        previous = VGroup(dispersal_summary(), result_title("Result 1: dispersal limit (likely)"))
        self.add(land, experiment, previous)
        plot = demonstration_soil(5.88, 3.83, 3.20, 0.33)
        heads = label("Cross and Eckert", 3.20, 2.63, SAND, 32)
        scope = result_title("Neighbours not tested", TEXT)
        pop = VGroup(*[
            rosette(0.55).move_to(pos(x, y))
            for x, y in (
                (1.25, -0.65), (2.54, 0.39), (4.57, -0.31), (1.48, 0.75),
                (3.94, 1.33), (3.70, -0.80), (5.12, 0.92), (1.85, 1.43),
                (3.49, 0.26), (2.71, -0.89), (4.97, -0.90), (4.23, 0.50),
            )
        ])
        self.at("the dune plant")
        self.play(FadeOut(previous), FadeOut(experiment), run_time=0.43)
        self.play(FadeIn(plot), FadeIn(heads), run_time=0.7)
        self.at("its neighbors were never cleared")
        self.play(FadeIn(scope),
                  LaggedStart(*[GrowFromCenter(tuft(0.59).move_to(pos(x, y)))
                                for x, y in ((1.07, 0.12), (2.8, 1.34), (5.4, 1.48), (5.56, -0.38))],
                              lag_ratio=0.23), run_time=1.03)
        self.at("planted beyond its northern edge")
        site = plot_tiles()[5]
        beyond = SurroundingRectangle(site, color=GREEN, stroke_width=4, buff=0.06).set_z_index(3)
        self.play(FadeIn(site), Create(beyond),
                  LaggedStart(*[GrowFromCenter(p) for p in pop[:3]], lag_ratio=0.23), run_time=1.7)
        self.at("the population")
        time = ValueTracker(0)
        elapsed = counter("{:.0f} years", time, at=pos(1.38, -2.13), size=28, mono=False)
        self.add(elapsed)
        self.play(LaggedStart(*[GrowFromCenter(p) for p in pop[3:]], lag_ratio=0.31),
                  time.animate.set_value(12), rate_func=linear, run_time=1.47)
        self.at("12 to 14 years")
        elapsed.clear_updaters()
        years = label("12 to 14 years", 1.50, -2.13, TEXT, 28)
        tripled = label("More than tripled", 4.93, -2.13, GREEN, 30, BOLD)
        self.play(swap(elapsed, years, run_time=0.66), FadeIn(tripled), run_time=0.72)
        self.finish()


class S09Biotic(SpokenScene):
    def construct(self):
        plot, frame, bars = chart(DISPERSAL)
        self.add(study_map(), frame, bars)
        self.at("second result")
        self.play(change_bars(bars, plot, NEUTRAL, (*INSIDE, *EDGE, *BEYOND)), run_time=1.7)
        self.at("beyond the edge")
        outline = result_outline(BEYOND)
        self.play(Create(outline),
                  change_bars(bars, plot, BIOTIC, (*INSIDE, *EDGE)), run_time=1.35)
        self.at("lambda falls below one")
        targets = [data_bar(plot, BAR_X[i] - 0.16, BIOTIC[2 * i], 0.25) for i in BEYOND]
        self.play(LaggedStart(*[Transform(bars[2 * i], target) for i, target in zip(BEYOND, targets)],
                              lag_ratio=0.35), run_time=2.18)
        self.at("cleared plots do fine")
        targets = [data_bar(plot, BAR_X[i] + 0.16, BIOTIC[2 * i + 1], 0.25, opacity=0.59)
                   for i in BEYOND]
        self.play(LaggedStart(*[Transform(bars[2 * i + 1], target) for i, target in zip(BEYOND, targets)],
                              lag_ratio=0.35), run_time=1.72)
        self.at("other species are setting")
        self.play(outline.animate.set_stroke(ORANGE, 4),
                  FadeIn(result_title("Result 2: biotic limit", ORANGE)), run_time=0.94)
        self.finish()


class S10Predict(SpokenScene):
    def construct(self):
        plot, frame, bars = chart(BIOTIC)
        self.add(study_map(), frame, bars)
        self.at("third result")
        self.play(change_bars(bars, plot, NEUTRAL, (*INSIDE, *EDGE, *BEYOND)), run_time=1.57)
        self.at("plots inside the range")
        self.play(change_bars(bars, plot, CONDITIONS, (*INSIDE, *EDGE)), run_time=2.24)
        self.at("beyond the edge")
        outline = result_outline(BEYOND)
        self.play(Create(outline), run_time=0.74)
        self.at("plots shrink whether")
        self.play(change_bars(bars, plot, CONDITIONS, BEYOND), run_time=1.88)
        self.at("what does that implicate")
        self.play(FadeIn(question_card(QUESTION, **QUESTION_CARD)), run_time=0.65)
        self.finish()


class S11Pause(PredictPause):
    QUESTION = QUESTION
    CARD = QUESTION_CARD

    def backdrop(self):
        return finished_prediction()

    def construct(self):
        ring, run = countdown(self.SECONDS, center=pos(6.02, -3.23), radius=0.40)
        ring[1].add_updater(lambda arc: arc.set_stroke(width=24))
        self.add(self.backdrop(), question_card(self.QUESTION, **self.CARD), ring)
        self.play(run)


class S12Reveal(SpokenScene):
    def construct(self):
        picture = finished_prediction()
        question = question_card(QUESTION, **QUESTION_CARD)
        self.add(picture, question)
        title = result_title("Result 3: conditions beyond the edge", BLUE)
        self.at("the conditions beyond")
        self.play(swap(question, title, run_time=0.82))
        self.play(FadeOut(VGroup(*picture[1:])), run_time=0.71)
        plate = panel(5.91, 2.13, BLUE).move_to(pos(3.17, 1.44))
        icon = thermometer().move_to(pos(1.23, 1.44))
        candidate = label("Climate", 3.79, 1.71, BLUE, 34, BOLD)
        caveat = label("Candidate, not proved", 3.79, 1.15, TEXT, 28)
        self.at("climate is a strong candidate", lead=0.67)
        self.play(FadeIn(plate), Create(icon), run_time=0.63)
        self.play(FadeIn(candidate), plate.animate.set_fill(BLUE, 0.27), run_time=0.76)
        self.play(FadeIn(caveat), run_time=0.52)
        for cue, card in zip(("but herbivores", "pathogens", "missing soil partners"), field_tests()):
            self.at(cue)
            self.play(FadeIn(card, shift=UP * 0.10), run_time=0.72)
        self.at("need their own tests")
        self.play(FadeIn(label("Test these too", 3.20, -2.33, size=30)), run_time=0.69)
        self.finish()


class S13Fail(SpokenScene):
    def construct(self):
        plot, frame, bars = chart(CONDITIONS)
        self.add(study_map(controls=True), frame, bars)
        self.at("one more result")
        self.play(change_bars(bars, plot, NEUTRAL, (*INSIDE, *EDGE, *BEYOND)), run_time=1.64)
        self.at("every plot fails")
        self.play(change_bars(bars, plot, FAILURE, INSIDE), run_time=1.85)
        self.at("as well as beyond")
        self.play(change_bars(bars, plot, FAILURE, (*EDGE, *BEYOND)), run_time=1.45)
        self.at("cannot single out the edge")
        title = result_title("The edge cannot be singled out")
        failed = result_outline((*INSIDE, *EDGE, *BEYOND), color=RED)
        self.play(Create(failed), FadeIn(title), run_time=1.05)
        self.at("handling the seed", lead=0.72)
        self.play(FadeOut(VGroup(frame, bars, failed)), run_time=0.34)
        for i, (x, icon, words) in enumerate(zip(
            (1.02, 3.20, 5.38), (glove(), seed(), storm()), ("handling?", "seed?", "bad year?"),
        )):
            if i == 2:
                self.at("a bad year")
            card = panel(1.97, 2.65).move_to(pos(x, 0.68))
            icon.set_width(min(1.30, icon.width)).move_to(pos(x, 1.00))
            self.play(FadeIn(card), GrowFromCenter(icon), run_time=0.35)
            self.play(FadeIn(label(words, x, -0.13, size=28)), run_time=0.23)
        self.at("check them")
        loop = CurvedArrow(pos(2.59, -1.38), pos(2.52, -2.32), angle=-4.55,
                           stroke_width=5, color=LAMC)
        self.play(Create(loop), run_time=1.03)
        self.play(FadeIn(label("repeat", 5.03, -1.86, LAMC, 32)), run_time=0.60)
        self.finish()


class S14Rule(SpokenScene):
    def construct(self):
        self.add(study_map(controls=True))
        heads, rows, cells, bars, unit = comparison()
        self.at("the reading rule")
        self.play(LaggedStart(*[Create(cell) for cell in cells], lag_ratio=0.20), run_time=1.73)
        self.at("compare lambda beyond")
        self.play(FadeIn(heads[1]), FadeIn(unit),
                  LaggedStart(GrowFromEdge(bars[1], DOWN), GrowFromEdge(bars[3], DOWN), lag_ratio=0.20), run_time=1.27)
        self.at("lambda inside the range")
        self.play(FadeIn(heads[0]),
                  LaggedStart(GrowFromEdge(bars[0], DOWN), GrowFromEdge(bars[2], DOWN), lag_ratio=0.20), run_time=1.07)
        self.at("on plots with and without")
        self.play(FadeIn(rows[0]), *highlight_row(cells, 0), run_time=0.70)
        self.at("and without neighbors")
        self.play(FadeIn(rows[1]), *highlight_row(cells, 1), run_time=0.72)
        self.finish()


class S15Why(SpokenScene):
    def construct(self):
        land = study_map(controls=True)
        heads, rows, cells, bars, unit = comparison()
        for cell, (color, opacity) in zip(cells, ((ORANGE, 0.31),) * 2 + ((SAND, 0.28),) * 2):
            cell[0].set_fill(color, opacity)
        self.add(land, heads, rows, cells, bars, unit)
        outcomes = (
            ("separates access", 0.35, "Access", SAND, (1.24, 1.36, 1.40, 1.40)),
            ("neighbors and", 0.35, "Neighbours", ORANGE, (1.24, 0.51, 1.40, 1.38)),
            ("conditions beyond the edge", 0, "Conditions", BLUE, (1.24, 0.51, 1.40, 0.62)),
        )
        chips = VGroup(*[boxed_label(word, color=color, size=30, pad=0.14)
                         for _, _, word, color, _ in outcomes])
        chips.arrange(RIGHT, buff=0.23).move_to(pos(3.14, -1.70))
        for (cue, lead, _, _, vals), chip in zip(outcomes, chips):
            self.at(cue, lead=lead)
            _, _, _, target, _ = comparison(vals)
            self.play(*[Transform(a, b) for a, b in zip(bars, target)], FadeIn(chip), run_time=0.40)
        icons = field_tests(x=(2.81, 4.39, 5.96), y=-2.63, compact=True)
        reminder = label("Need their own tests", 4.39, -3.35, size=28)
        self.play(LaggedStart(*[GrowFromCenter(ic) for ic in icons], lag_ratio=0.17),
                  FadeIn(reminder), run_time=1.05)
        self.at("a map of where")
        occurrence_map = map_picture(occurrences=True)
        self.remove(land)
        self.add(occurrence_map)
        self.play(occurrence_map[0].animate.set_opacity(0.36),
                  occurrence_map[3].animate.set_color(GREY), run_time=1.22)
        self.at("cannot do it on its own")
        self.play(swap(occurrence_map[4], label("Map alone: cannot tell", -3.90, -3.27, size=30)),
                  run_time=0.91)
        self.finish()


class S16Takehome(SpokenScene):
    def construct(self):
        map_view = study_map(controls=True)
        plot, frame, bars = chart()
        self.add(map_view)
        outside = plot_tiles(paired=True, cleared=True)
        out_box = VGroup(*[SurroundingRectangle(outside[i], color=GREEN, stroke_width=4,
                                                buff=0.055).set_z_index(3) for i in BEYOND])
        inside_box = VGroup(*[SurroundingRectangle(outside[i], color=TEXT, stroke_width=3,
                                                   buff=0.055).set_z_index(3) for i in INSIDE])
        self.at("plant beyond the edge")
        self.play(Create(out_box), run_time=1.05)
        self.at("the same planting inside")
        self.play(Create(inside_box), run_time=1.13)
        self.at("measure lambda")
        self.play(FadeIn(frame), run_time=1.16)
        self.add(bars)
        self.at("where it replaces itself")
        self.play(change_bars(bars, plot, DISPERSAL, (*INSIDE, *EDGE, *BEYOND)), run_time=1.73)
        self.at("the range stops short")
        focus = result_outline(BEYOND)
        self.play(Create(focus), run_time=0.52)
        picture = VGroup(map_view, frame, bars, out_box, inside_box, focus)
        smaller = picture.copy().scale(0.92, about_point=pos(0, 1.70))
        for item in smaller.get_family():
            if isinstance(item, Text) and item.font_size < 28:
                item.font_size = 28
        for swatch, name in smaller[1].legends:
            swatch.next_to(name, LEFT, buff=0.11)
        smaller[1].legends.arrange(RIGHT, buff=0.42).move_to(pos(3.05, -2.18))
        smaller[0][2].shift(RIGHT * 0.10)  # range edge label
        self.play(Transform(picture, smaller),
                  FadeIn(result_title("The range stops short of the niche", TEAL)), run_time=1.04)
        self.finish()


class S17End(EndCard):
    LINE = "Transplants with inside controls tell conditions, neighbours and access apart."
