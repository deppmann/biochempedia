"""Who Selects the Breeders? | Natural Selection in Action, chapter 2.

Chapter-one colour map
    CREAM: pale moths and quiet plant forms
    BLUE_BLACK: dark moths and selected plant forms
    GREEN: survival and successful reproduction
    RED: predation and removal
    TEAL: deliberate human choice and defined boundaries

Rows show schematic populations. Their proportions are illustrative.
"""

from bp_parts import *
from bp_style import EndCard

CREAM = "#E8DDB5"
BLUE_BLACK = "#23364D"
DARK_EDGE = "#78A6D0"
BARK_PALE = "#8A775F"
BARK_DARK = "#332D2A"
LEAF = "#687A58"
PALE_EDGE = "#FFF1C5"
WOODLAND = "#172018"
BED = "#304254"

START = ("less", "strong", "less", "strong", "less")
NEXT = ("strong", "strong", "less", "strong", "less")
LATER = ("strong", "strong", "strong", "strong", "less")
MOTHS = ("pale", "dark", "pale", "dark", "pale")
MOTH_NEXT = ("dark", "dark", "pale", "dark", "pale")
ROW_X = (-4.8, -2.4, 0, 2.4, 4.8)
PARENT_Y = 1.65
CHILD_Y = -1.52
GATE_Y = 0
QUESTION = "What becomes more common?"
CARD = {"y": -3.33, "size": 36}


def point(x, y):
    return np.array([x, y, 0.0])


# These silhouettes are from the chapter-one woodland.
def moth(kind="pale", scale=1.0):
    fill, edge = (CREAM, PALE_EDGE) if kind == "pale" else (BLUE_BLACK, DARK_EDGE)
    left = Ellipse(0.72, 0.44, fill_color=fill, fill_opacity=1, stroke_color=edge,
                   stroke_width=3).rotate(0.48).shift(LEFT * 0.29 + UP * 0.03)
    right = Ellipse(0.72, 0.44, fill_color=fill, fill_opacity=1, stroke_color=edge,
                    stroke_width=3).rotate(-0.48).shift(RIGHT * 0.29 + UP * 0.03)
    body = Ellipse(0.16, 0.55, fill_color=fill, fill_opacity=1, stroke_color=edge,
                   stroke_width=2)
    return VGroup(left, right, body).scale(scale)


def bird(scale=1.0):
    body = Ellipse(1.25, 0.72, fill_color=BLUE, fill_opacity=1,
                   stroke_color=DARK_EDGE, stroke_width=2)
    head = Circle(0.27, fill_color=BLUE, fill_opacity=1,
                  stroke_color=DARK_EDGE, stroke_width=2).shift(LEFT * 0.62 + UP * 0.2)
    beak = Triangle(fill_color=GOLD, fill_opacity=1, stroke_width=0).scale(0.13)
    beak.rotate(PI / 2).shift(LEFT * 0.96 + UP * 0.19)
    tail = Triangle(fill_color=BLUE, fill_opacity=1, stroke_width=0).scale(0.22)
    tail.rotate(-PI / 2).shift(RIGHT * 0.72 + DOWN * 0.04)
    eye = Dot(head.get_center() + LEFT * 0.07 + UP * 0.06, radius=0.035, color=TEXT)
    return VGroup(body, head, beak, tail, eye).scale(scale)


def plant(kind, scale=1.0):
    """The two forms have the same stem and different inherited blossoms."""
    strong = kind == "strong"
    fill, edge = (BLUE_BLACK, DARK_EDGE) if strong else (CREAM, PALE_EDGE)
    stem = Line(DOWN * 0.60, UP * 0.45, color=LEAF, stroke_width=10)
    leaves = VGroup(*[
        Ellipse(0.66, 0.28, fill_color=LEAF, fill_opacity=1, stroke_width=0)
        .rotate(angle).move_to(point(x, y))
        for angle, x, y in ((0.57, -0.26, -0.27), (-0.54, 0.27, -0.06))
    ])
    if strong:
        petals = VGroup(*[
            Ellipse(0.24, 0.47, color=edge, stroke_width=2.8, fill_color=fill, fill_opacity=1)
            .shift(UP * 0.20).rotate(i * TAU / 5, about_point=ORIGIN)
            for i in range(5)
        ])
        flower = VGroup(petals, Circle(0.13, color=edge, fill_color=fill,
                                       fill_opacity=1, stroke_width=2)).shift(UP * 0.44)
    else:
        flower = Ellipse(0.49, 0.45, color=edge, stroke_width=3,
                         fill_color=fill, fill_opacity=1).shift(UP * 0.44)
    result = VGroup(stem, leaves, flower).scale(scale)
    result.flower = flower
    return result


def seed(kind):
    fill, edge = (BLUE_BLACK, DARK_EDGE) if kind == "strong" else (CREAM, PALE_EDGE)
    return Ellipse(0.23, 0.36, color=edge, fill_color=fill, fill_opacity=1,
                   stroke_width=2.5).rotate(-0.33)


def organism_row(kinds, y, scale, xs=ROW_X, make=plant):
    return VGroup(*[make(kind, scale).move_to(point(x, y)) for x, kind in zip(xs, kinds)])


def backing(width, height, color, center=ORIGIN):
    return RoundedRectangle(corner_radius=0.22, width=width, height=height,
                            fill_color=color, fill_opacity=1, stroke_width=0).move_to(center).set_z_index(-4)


def bed(y, width=11.85, height=0.68, x=0):
    return backing(width, height, BED, point(x, y)).set_z_index(-3)


def schematic():
    return scope_tag(size=28)


def plant_field(kinds=START, offspring=None, marked=False, forecasts=0, use_moths=False):
    """One fixed teaching field, with room for the selection gate between rows."""
    board = backing(12.6, 5.84, WOODLAND, DOWN * 0.08)
    parents = (organism_row(MOTHS, PARENT_Y, 1.18, make=moth) if use_moths
               else organism_row(kinds, PARENT_Y, 0.96))
    parent_bed = bed(1.03, height=0.67)
    children = VGroup() if offspring is None else organism_row(offspring, CHILD_Y, 0.84)
    child_bed = bed(-1.94, height=0.84)
    parent_label = T("Parents", 30, TEXT).move_to(point(-4.82, 3.05))
    child_label = T("Offspring", 30, TEXT).move_to(point(-4.8, -2.68))
    outline = marks(parents, kinds) if marked else VGroup()
    extra = VGroup(*[bed(y, width=7.0, height=0.22, x=1.28)
                     for y in (-2.50, -2.79)[:forecasts]])
    world = VGroup(board, parent_bed, child_bed, extra, parents, children,
                   parent_label, child_label, outline)
    world.parents, world.children, world.marks = parents, children, outline
    world.extra, world.child_bed = extra, child_bed
    return world


def marks(parents, kinds):
    return VGroup(*[
        Circle(0.54, color=TEAL, stroke_width=5).move_to(p.flower)
        for p, kind in zip(parents, kinds) if kind == "strong"
    ])


def gate(x=0, y=GATE_Y, width=11.50, openings=(-2.4, 2.4)):
    """A teal barrier with openings under the chosen breeders."""
    ends = (-width / 2, *[edge for a in openings for edge in (a - 0.35, a + 0.35)], width / 2)
    return VGroup(*[
        RoundedRectangle(corner_radius=0.10, width=b - a, height=0.21, color=TEAL,
                         stroke_width=2.5, fill_color=TEAL, fill_opacity=0.36)
        .move_to(point(x + (a + b) / 2, y))
        for a, b in zip(ends[::2], ends[1::2])
    ])


def marking_hand():
    """A simple hand silhouette with one extended fingertip."""
    return Polygon(
        point(-0.19, 0.32), point(0.27, 0.10), point(0.49, 0.24),
        point(0.66, 0.14), point(0.73, 0.32), point(0.92, 0.28),
        point(1.02, 0.52), point(1.19, 0.42), point(1.45, 0.80),
        point(1.63, 0.68), point(1.32, 0.05), point(1.49, -0.24),
        point(1.20, -0.49), point(0.79, -0.34), point(0.49, -0.14),
        point(-0.24, 0.12),
        color=CREAM, stroke_width=2.5, fill_color=BED, fill_opacity=1,
    ).scale(0.67)


def travel(mob, end, arc=0):
    path = ArcBetweenPoints(mob.get_center(), end, angle=arc) if arc else Line(mob.get_center(), end)
    return MoveAlongPath(mob, path, rate_func=linear)


def seed_paths(xs, top, bottom, width=0.54):
    return VGroup(*[
        backing(width, top - bottom, "#32575A", point(x, (top + bottom) / 2)).set_z_index(-2)
        for x in xs
    ])


def legend(y=-3.31):
    items = []
    for kind, name in (("strong", "Wanted form"), ("less", "Less of it")):
        icon = plant(kind, 0.60).flower
        items.append(VGroup(icon, T(name, 30, TEXT)).arrange(RIGHT, buff=0.22))
    return VGroup(*items).arrange(RIGHT, buff=0.72).move_to(point(0, y))


def emphasis(mob, color=TEAL, duration=1.15, buff=0.14):
    """Light the space around the named object without tinting its inherited form."""
    focus = RoundedRectangle(corner_radius=0.16, width=max(1.64, mob.width + 2 * buff),
                             height=max(1.20, mob.height + 2 * buff),
                             color=color, stroke_width=0, fill_color=color, fill_opacity=0.64)
    focus.move_to(mob).set_z_index(-2)
    return Succession(FadeIn(focus, run_time=duration * 0.43),
                      FadeOut(focus, run_time=duration * 0.57))


def arrow(start, end, color=GREEN):
    return Arrow(start, end, buff=0, color=color, stroke_width=4, tip_length=0.16)


def branch(center, width, height, bark=BARK_DARK):
    x, y = center[:2]
    surface = backing(width, height, bark, center)
    grain = VGroup(*[
        CubicBezier(point(x + width * p, y - height * 0.43),
                    point(x + width * (p - 0.12), y - height * 0.15),
                    point(x + width * (p + 0.11), y + height * 0.17),
                    point(x + width * p, y + height * 0.43),
                    color=CREAM, stroke_width=2).set_stroke(opacity=0.17)
        for p in (-0.36, -0.17, 0.12, 0.30, 0.41)
    ]).set_z_index(-3)
    return VGroup(surface, grain)


def natural_filter(x=-3.24, completed=False):
    """Bark, bird and moth populations with fixed landmarks for both comparisons."""
    panel = branch(point(x, -0.3), 6.0, 4.54)
    xs = [x + v for v in (-2.02, -1.02, 0, 1.02, 2.02)]
    parents = organism_row(MOTHS, 1.33, 0.70, xs, moth)
    child_bed = bed(-1.82, 5.2, 0.78, x)
    children = organism_row(MOTH_NEXT, -1.82, 0.70, xs, moth)
    predator = bird(0.91).move_to(point(x - 1.54, 0.04))
    removed = arrow(point(xs[0], 0.97), point(x - 1.78, 0.45), RED)
    survivors = VGroup(*[
        Ellipse(0.99, 0.66, color=GREEN, stroke_width=3.2).move_to(parents[i])
        for i in (1, 3)
    ])
    down = arrow(point(x, -0.59), point(x, -1.25))
    group = VGroup(panel, child_bed, parents, predator)
    if completed:
        group.add(removed, survivors, down, children)
    group.panel, group.parents, group.predator = panel, parents, predator
    group.removed, group.survivors, group.down, group.children = removed, survivors, down, children
    group.child_bed = child_bed
    return group


def artificial_filter(x=3.24, completed=False, unknown=False):
    panel = RoundedRectangle(corner_radius=0.22, width=6.0, height=4.54,
                             color=TEAL, stroke_width=2.5, fill_color="#234148",
                             fill_opacity=1).move_to(point(x, -0.3)).set_z_index(-4)
    group = VGroup(panel)
    if unknown:
        group.add(T("?", 94, TEAL, weight=BOLD).move_to(point(x, -0.27)))
        return group
    xs = [x + v for v in (-2.02, -1.02, 0, 1.02, 2.02)]
    parents = organism_row(START, 1.32, 0.53, xs)
    children = organism_row(NEXT, -1.82, 0.53, xs)
    child_bed = bed(-1.82, 5.2, 0.78, x)
    choice = gate(x, -0.27, 5.1, (-1.02, 1.02))
    chosen = VGroup(*[Circle(0.33, color=TEAL, stroke_width=3).move_to(parents[i].flower)
                      for i in (1, 3)])
    down = arrow(point(x, -0.64), point(x, -1.25))
    group.add(child_bed, parents, choice)
    if completed:
        group.add(chosen, down, children)
    group.parents, group.choice, group.chosen = parents, choice, chosen
    group.down, group.children = down, children
    return group


def hook_filters():
    return VGroup(natural_filter(completed=True), artificial_filter(unknown=True))


def predict_backdrop():
    return VGroup(plant_field(marked=True, forecasts=2), gate(), legend(y=3.25))


def population_strip(kinds, x, y, width=2.62, height=0.67):
    """Chapter-one style frequency strip, sized by the illustrative composition."""
    pale_width = width * sum(k in ("pale", "less") for k in kinds) / len(kinds)
    dark_width = width - pale_width
    origin = x - width / 2
    fills = [
        Rectangle(width=segment_width - 0.035, height=height - 0.075, stroke_width=0,
                  fill_color=color, fill_opacity=1).move_to(point(left + segment_width / 2, y))
        for segment_width, color, left in (
            (pale_width, CREAM, origin), (dark_width, BLUE_BLACK, origin + pale_width)
        )
        if segment_width > 0.035
    ]
    frame = RoundedRectangle(corner_radius=0.08, width=width, height=height,
                             color=DARK_EDGE, stroke_width=2.3).move_to(point(x, y))
    return VGroup(*fills, frame)


def timeline(count=3):
    """The same two schematic tracks in the time and evolution beats."""
    names = VGroup(T("Natural selection", 33, GREEN).move_to(point(-4.43, 1.93)),
                   T("Artificial selection", 33, TEAL).move_to(point(-4.43, -0.69)))
    panel_backs = VGroup(branch(point(0, 1.12), 12.6, 2.34),
                         backing(12.6, 2.34, "#234148", point(0, -1.50)))
    cols = (-4.76, -1.59, 1.59, 4.76)
    stages = (START, NEXT, LATER, ("strong",) * len(LATER))
    rows = []
    joins = []
    for y, color, make in ((0.76, GREEN, moth), (-1.86, TEAL, plant)):
        tiles = VGroup()
        for kinds, x in zip(stages, cols):
            band = population_strip(kinds, x, y)
            forms = kinds if make is plant else tuple("dark" if k == "strong" else "pale" for k in kinds)
            xs = [x + dx for dx in (-0.97, -0.48, 0, 0.48, 0.97)]
            sample = organism_row(forms, y + 0.57, 0.28, xs, make)
            tiles.add(VGroup(band, sample))
        rows.append(tiles)
        joins.append(VGroup(*[
            arrow(a[0].get_right() + RIGHT * 0.08, b[0].get_left() + LEFT * 0.08, color)
            for a, b in zip(tiles, tiles[1:])
        ]))
    table = VGroup(panel_backs, names,
                   *[VGroup(*r[:count], *j[:count-1]) for r, j in zip(rows, joins)])
    table.rows, table.joins, table.backs = rows, joins, panel_backs
    return table


def pair_panel():
    return TwoPanel("Natural selection", "Artificial selection", colors=(GREEN, TEAL),
                    top=3.29, bottom=-2.65, width=12.75, gap=0.34, size=34)


class S00Hook(SpokenScene):
    def construct(self):
        wild = natural_filter(0)
        self.add(wild, schematic())
        self.at("birds and bark")
        self.play(wild.predator.animate.shift(LEFT * 0.28 + UP * 0.12), run_time=0.65)
        self.at("sorting inherited moth")
        self.play(Create(wild.removed), run_time=0.54)
        self.play(LaggedStart(*[Create(r) for r in wild.survivors], lag_ratio=0.24),
                  run_time=0.79)
        self.play(GrowArrow(wild.down), LaggedStart(*[FadeIn(m) for m in wild.children],
                                                    lag_ratio=0.14), run_time=1.10)
        wild.add(wild.removed, wild.survivors, wild.down, wild.children)
        self.at("Can people shift")
        self.play(Transform(wild, natural_filter(completed=True)), run_time=0.86)
        unknown = artificial_filter(unknown=True)
        self.play(FadeIn(unknown[0]), run_time=0.64)
        self.at("choosing who reproduces")
        self.play(GrowFromCenter(unknown[1]), run_time=0.71)
        self.at("Keep the parent row")
        self.play(emphasis(wild.parents, CREAM), run_time=1.10)
        self.at("offspring row and")
        self.play(emphasis(wild.children, GREEN), run_time=1.03)
        self.at("changing trait frequency")
        mix = population_strip(START, 3.24, -1.64, 4.45, 0.84)
        self.play(FadeIn(mix), run_time=0.58)
        self.at("population picture still")
        self.play(Transform(mix, population_strip(NEXT, 3.24, -1.64, 4.45, 0.84)),
                  run_time=1.43)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Natural Selection in Action"
    TITLE = "Who Selects the Breeders?"

    def construct(self):
        filters = hook_filters()
        mix = population_strip(NEXT, 3.24, -1.64, 4.45, 0.84)
        self.add(filters, mix, schematic())
        lesson = T(self.LESSON.upper(), 28, TEXT).move_to(point(0, 3.43))
        title = fit_text(self.TITLE, max_w=10.6, size=48, font=TITLE_FONT).move_to(point(0, 2.77))
        self.play(FadeIn(lesson), FadeIn(title), run_time=0.32)
        self.wait(0.94)
        self.play(FadeOut(lesson), FadeOut(title, shift=RIGHT * 1.50, scale=0.62),
                  run_time=0.42)
        tab = backing(1.35, 0.16, TEAL, point(1.5, 2.77)).set_z_index(1)
        self.play(FadeIn(tab), run_time=0.09)
        self.play(FadeOut(tab, shift=point(1.74, -2.46), scale=0.45), run_time=0.37)
        self.finish()


class S02NewPopulation(SpokenScene):
    def construct(self):
        field = plant_field(use_moths=True)
        plants = plant_field().parents
        self.add(field, schematic())
        self.at("Replace the moths")
        self.play(LaggedStart(*[ReplacementTransform(m, p) for m, p in zip(field.parents, plants)],
                              lag_ratio=0.18), run_time=2.63)
        self.at("vary in an")
        inherited = T("Inherited variation", 35, TEAL, weight=BOLD).move_to(point(1.45, 3.05))
        self.play(FadeIn(inherited), run_time=0.70)
        self.at("Some show the wanted")
        self.play(LaggedStart(*[emphasis(p.flower, DARK_EDGE, 1.30)
                               for p, k in zip(plants, START) if k == "strong"],
                              lag_ratio=0.4), run_time=2.02)
        self.at("Others show it less")
        self.play(LaggedStart(*[emphasis(p.flower, CREAM, 1.10)
                               for p, k in zip(plants, START) if k == "less"],
                              lag_ratio=0.39), run_time=1.71)
        self.at("Their colors match")
        key = legend()
        self.play(FadeIn(key[0]), run_time=0.50)
        self.play(FadeIn(key[1]), run_time=0.50)
        self.at("Each plant keeps")
        self.play(LaggedStart(*[emphasis(p.flower, DARK_EDGE if k == "strong" else CREAM)
                               for p, k in zip(plants, START)], lag_ratio=0.32),
                  run_time=2.63)
        self.finish()


class S03Choice(SpokenScene):
    def construct(self):
        field = plant_field()
        key = legend()
        inherited = T("Inherited variation", 35, TEAL, weight=BOLD).move_to(point(1.45, 3.05))
        rings = marks(field.parents, START)
        hand = marking_hand().move_to(point(-1.58, 2.46)).set_z_index(2)
        self.add(field, key, inherited, schematic())
        self.at("A farmer marks")
        self.play(FadeOut(inherited), FadeOut(key), run_time=0.35)
        self.play(FadeIn(hand, shift=DOWN * 0.18), run_time=0.40)
        self.play(Create(rings[0]), emphasis(field.parents[1], TEAL, 0.65), run_time=0.65)
        self.play(hand.animate.shift(RIGHT * 4.80), run_time=0.79)
        self.play(Create(rings[1]), FadeOut(hand),
                  emphasis(field.parents[3], TEAL, 0.62), run_time=0.62)
        self.at("saves seeds from")
        kept = VGroup(*[seed("strong").move_to(point(x, 0.63)) for x in (-2.4, 2.4)])
        self.play(LaggedStart(*[FadeIn(s, shift=DOWN * 0.32) for s in kept],
                              lag_ratio=0.40), run_time=1.62)
        self.at("choice is deliberate")
        barrier = gate()
        self.play(LaggedStart(*[GrowFromCenter(g) for g in barrier], lag_ratio=0.2), run_time=1.30)
        self.at("choice changes who")
        open_paths = VGroup(*[arrow(point(x, 0.46), point(x, -1.11), TEAL) for x in (-2.4, 2.4)])
        channels = seed_paths((-2.4, 2.4), 0.65, -1.37)
        self.play(*[GrowFromEdge(path, UP) for path in channels],
                  *[GrowArrow(a) for a in open_paths], run_time=0.89)
        self.play(LaggedStart(*[travel(s, point(s.get_x(), -1.44)) for s in kept],
                              lag_ratio=0.15), run_time=1.56)
        self.at("Plants without the mark")
        self.play(LaggedStart(*[emphasis(field.parents[i].flower, CREAM)
                               for i in (0, 2, 4)], lag_ratio=0.22), run_time=1.46)
        self.at("their seeds are not")
        unused = VGroup(*[seed("less").move_to(point(x, 0.63)) for x in (-4.8, 0, 4.8)])
        stops = VGroup(*[Line(point(x, 0.80), point(x, 0.16), color=RED, stroke_width=8)
                         for x in (-4.8, 0, 4.8)])
        self.play(FadeIn(unused), run_time=0.30)
        self.play(*[travel(s, point(s.get_x(), 0.32)) for s in unused],
                  *[Create(path) for path in stops], run_time=1.10)
        self.play(FadeOut(unused), FadeOut(kept), FadeOut(open_paths),
                  FadeOut(channels), FadeOut(stops), run_time=0.55)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        field = plant_field(marked=True)
        self.add(field, gate(), schematic())
        self.at("farmer repeats that")
        self.play(LaggedStart(*[emphasis(r, TEAL, 1.35) for r in field.marks],
                              lag_ratio=0.30), run_time=1.75)
        self.at("what should happen")
        question = question_card(QUESTION, **CARD)
        self.play(FadeIn(question), run_time=0.79)
        self.at("wanted inherited trait")
        key = legend(y=3.25)
        self.play(FadeIn(key), run_time=0.61)
        self.play(LaggedStart(*[emphasis(k[0], col, 0.75, buff=0.09)
                               for k, col in zip(key, (DARK_EDGE, CREAM))],
                              lag_ratio=0.25), run_time=0.93)
        self.at("Watch the empty offspring")
        extra = plant_field(forecasts=2).extra
        self.play(LaggedStart(*[GrowFromCenter(b) for b in extra], lag_ratio=0.52), run_time=1.35)
        self.play(*[Indicate(row, color=DARK_EDGE, scale_factor=1)
                    for row in (field.child_bed, *extra)], run_time=1.27)
        self.finish()


class S05Pause(PredictPause):
    QUESTION = QUESTION
    CARD = CARD
    SECONDS = 4.5
    RING_AT = (-5.20, -0.78, 0)

    def construct(self):
        self.add(predict_backdrop(), schematic(), question_card(self.QUESTION, **self.CARD))
        ring, timer = countdown(self.SECONDS, center=self.RING_AT)
        self.add(ring)
        self.play(timer)


class S06Reveal(SpokenScene):
    def construct(self):
        field, barrier, key = predict_backdrop()
        q = question_card(QUESTION, **CARD)
        self.add(field, barrier, key, q, schematic())
        self.at("The next row")
        self.play(FadeOut(q), FadeOut(field.extra), FadeOut(key), run_time=0.38)
        children = plant_field(offspring=NEXT).children
        sources = (-2.4, -2.4, -2.4, 2.4, 2.4)
        starts = (0.61, 1.03, 0.21, 0.84, 0.37)
        tokens = VGroup(*[seed(kind).move_to(point(x, y)) for kind, x, y in zip(NEXT, sources, starts)])
        self.play(FadeIn(tokens), run_time=0.22)
        self.play(LaggedStart(*[
            Succession(travel(s, point(x, -0.36)),
                       s.animate(rate_func=linear).move_to(child.get_center()))
            for s, x, child in zip(tokens, sources, children)
        ], lag_ratio=0.18), run_time=1.22)
        self.play(LaggedStart(*[ReplacementTransform(s, child) for s, child in zip(tokens, children)],
                              lag_ratio=0.16), run_time=1.18)
        self.at("selected form came")
        self.play(LaggedStart(*[emphasis(r, DARK_EDGE, 1.18) for r in field.marks],
                              lag_ratio=0.35), run_time=1.55)
        self.at("starting variation")
        self.play(emphasis(field.parents, CREAM, 1.41))
        self.at("No plant changed")
        self.play(LaggedStart(*[emphasis(p.flower, DARK_EDGE if k == "strong" else CREAM)
                               for p, k in zip(field.parents, START)], lag_ratio=0.32),
                  run_time=2.56)
        self.at("The population changed")
        measure = population_strip(NEXT, 0, -2.36, 5.9, 0.47)
        base = population_strip(START, 0, -2.36, 5.9, 0.47)
        # The colour strip records the whole row, so its spatial order is independent of the plant positions.
        brace = Brace(measure[1], DOWN, color=DARK_EDGE)
        base_brace = Brace(base[1], DOWN, color=DARK_EDGE)
        freq = T("Trait frequency", 32, DARK_EDGE, weight=BOLD).move_to(point(0.70, -3.39))
        self.play(FadeIn(base), GrowFromCenter(base_brace), run_time=1.18)
        self.at("selected plants contributed")
        self.play(Transform(base, measure), Transform(base_brace, brace), run_time=2.33)
        self.at("the next generation")
        self.play(FadeIn(freq), run_time=0.61)
        self.finish()


class S07Repeat(SpokenScene):
    def construct(self):
        field = plant_field(offspring=NEXT, marked=True)
        barrier = gate()
        mix = population_strip(NEXT, 0, -2.36, 5.9, 0.47)
        brace = Brace(mix[1], DOWN, color=DARK_EDGE)
        freq = T("Trait frequency", 32, DARK_EDGE, weight=BOLD).move_to(point(0.70, -3.39))
        self.add(field, barrier, mix, brace, freq, schematic())
        self.at("Repeat the cycle")
        self.play(FadeOut(field.parents), FadeOut(field.marks), FadeOut(brace), FadeOut(freq),
                  run_time=0.60)
        promoted = plant_field(NEXT, marked=True)
        self.play(Transform(field.children, promoted.parents), run_time=1.02)
        self.at("inherited variation")
        self.play(emphasis(field.children, CREAM, 1.03))
        self.at("chosen breeders")
        picked_gate = gate(openings=(-4.8, -2.4, 2.4))
        self.play(FadeIn(promoted.marks), ReplacementTransform(barrier, picked_gate), run_time=0.79)
        self.at("then offspring")
        children = plant_field(offspring=LATER).children
        seeds = VGroup(*[seed("strong").move_to(point(x, 0.69)) for x in (-4.8, -2.4, 2.4)])
        self.play(FadeIn(seeds), run_time=0.29)
        self.play(LaggedStart(*[travel(s, point(s.get_x(), -1.38)) for s in seeds], lag_ratio=0.2),
                  run_time=1.56)
        self.at("Across generations")
        self.play(LaggedStart(*[GrowFromCenter(p) for p in children], lag_ratio=0.2),
                  FadeOut(seeds), run_time=1.40)
        self.at("the wanted trait becomes")
        self.play(Transform(mix, population_strip(LATER, 0, -2.36, 5.9, 0.47)),
                  run_time=2.10)
        self.at("The trait shifts without")
        self.play(LaggedStart(*[emphasis(p.flower, DARK_EDGE if k == "strong" else CREAM)
                               for p, k in zip(field.children, NEXT)], lag_ratio=0.30),
                  run_time=2.56)
        self.at("This is artificial")
        route = CurvedArrow(point(6.02, -0.78), point(6.02, 1.04),
                            angle=PI / 4, color=TEAL, stroke_width=4, tip_length=0.18)
        name = T("Artificial selection", 39, TEAL, weight=BOLD).move_to(point(1.48, 3.05))
        self.play(Create(route), run_time=0.91)
        self.play(FadeIn(name), run_time=0.56)
        self.at("plants or animals")
        icons = VGroup(plant("strong", 0.45), T("Plants or animals", 30, TEXT),
                       bird(0.49)).arrange(RIGHT, buff=0.30)
        icons.move_to(point(0, -3.34))
        self.play(LaggedStart(*[FadeIn(i, shift=UP*0.10) for i in icons], lag_ratio=0.40),
                  run_time=1.22)
        self.finish()


class S08Compare(SpokenScene):
    def construct(self):
        panels = pair_panel()
        wild, farm = natural_filter(), artificial_filter()
        self.add(panels.left_frame, panels.right_frame, farm, schematic())
        self.at("Bring back the")
        self.play(FadeIn(wild, shift=RIGHT * 0.48), run_time=1.31)
        self.at("In natural selection")
        self.play(FadeIn(panels.left_head), run_time=0.55)
        self.at("conditions such as")
        conditions = T("Conditions affect success", 28, TEXT).move_to(point(-3.24, 2.28))
        self.play(wild.predator.animate.shift(LEFT * 0.16 + UP * 0.10), FadeIn(conditions),
                  run_time=0.88)
        self.at("predators affect which")
        self.play(GrowArrow(wild.removed), run_time=0.80)
        self.play(LaggedStart(*[Create(r) for r in wild.survivors], lag_ratio=0.25),
                  run_time=1.07)
        self.at("help organisms reproduce")
        self.play(GrowArrow(wild.down), run_time=0.71)
        self.play(LaggedStart(*[FadeIn(p) for p in wild.children], lag_ratio=0.16), run_time=1.19)
        self.at("In artificial selection")
        self.play(FadeIn(panels.right_head), run_time=0.57)
        self.at("people choose the breeders")
        choices = T("People choose breeders", 28, TEXT).move_to(point(3.24, 2.28))
        self.play(LaggedStart(*[Create(r) for r in farm.chosen], lag_ratio=0.26),
                  FadeIn(choices), run_time=0.99)
        self.play(GrowArrow(farm.down), LaggedStart(*[FadeIn(p) for p in farm.children],
                                                    lag_ratio=0.16), run_time=1.11)
        self.at("Both can shift")
        label = caption("Inherited variation → shifted population", 35, TEXT)
        self.play(FadeIn(label), run_time=0.59)
        self.play(LaggedStart(emphasis(wild.children, GREEN, 1.12),
                             emphasis(farm.children, TEAL, 1.12), lag_ratio=0.54), run_time=2.00)
        self.at("Neither process changes")
        self.play(LaggedStart(*[emphasis(row, CREAM, 1.46) for row in (wild.parents, farm.parents)],
                              lag_ratio=0.60), run_time=2.51)
        self.finish()


class S09Time(SpokenScene):
    def construct(self):
        tracks = timeline(1)
        self.add(tracks, schematic())
        self.at("Both processes can")
        self.play(*[GrowArrow(j[0]) for j in tracks.joins],
                  *[FadeIn(r[1], shift=RIGHT * 0.20) for r in tracks.rows], run_time=1.65)
        self.at("few generations")
        self.play(*[emphasis(r[1], DARK_EDGE, 1.11) for r in tracks.rows], run_time=1.11)
        self.at("big changes usually")
        self.play(*[GrowArrow(j[1]) for j in tracks.joins],
                  *[FadeIn(r[2], shift=RIGHT * 0.20) for r in tracks.rows], run_time=2.13)
        self.at("Inherited variation must")
        variation = T("Variation first", 34, CREAM, weight=BOLD).move_to(point(-3.23, -3.34))
        self.play(FadeIn(variation), run_time=0.56)
        self.play(LaggedStart(*[emphasis(r[0], CREAM, 1.04) for r in tracks.rows],
                              lag_ratio=0.47), run_time=1.38)
        self.at("first appear by chance")
        variants = VGroup(moth("dark", 0.38).move_to(point(-3.40, 1.55)),
                          plant("strong", 0.30).move_to(point(-3.40, -1.20)))
        sparks = VGroup(*[
            Star(n=4, outer_radius=0.12, inner_radius=0.04, color=TEXT,
                 fill_color=TEXT, fill_opacity=0.8, stroke_width=1.6).move_to(variant)
            for variant in variants
        ])
        self.play(*[GrowFromCenter(s) for s in sparks], run_time=0.38)
        self.play(*[FadeIn(v, scale=0.52) for v in variants], FadeOut(sparks), run_time=0.63)
        self.at("before selection can")
        sorts = T("Selection sorts it", 34, TEAL, weight=BOLD).move_to(point(1.70, -3.34))
        lead = arrow(variation.get_right() + RIGHT * 0.18, sorts.get_left() + LEFT * 0.18, TEAL)
        self.play(FadeIn(sorts), GrowArrow(lead),
                  *[travel(v, v.get_center() + RIGHT * 0.35) for v in variants], run_time=1.48)
        self.finish()


def adaptation_world(pale=False):
    field = branch(point(-3.12, 0.29), 6.35, 5.36, BARK_PALE if pale else BARK_DARK)
    subject = moth("dark", 3.20).move_to(point(-3.12, 0.26))
    ring = Ellipse(4.5, 2.87, color=GREEN, stroke_width=7).move_to(subject)
    return field, subject, ring


class S10Adaptation(SpokenScene):
    def construct(self):
        field, subject, benefit = adaptation_world()
        definitions = backing(6.05, 5.36, WOODLAND, point(3.22, 0.29))
        self.add(field, definitions, subject, schematic())
        self.at("Natural selection also")
        self.play(Create(benefit), run_time=1.67)
        self.at("produces adaptations")
        term = T("Adaptation", 44, GREEN, weight=BOLD).move_to(point(2.88, 1.96))
        self.play(FadeIn(term), emphasis(subject, GREEN, duration=1.33, buff=0.44), run_time=1.33)
        self.at("is a structure")
        forms = VGroup(*[T(f, 33, TEXT) for f in ("Structure", "Function", "Behaviour")])
        forms.arrange(DOWN, buff=0.38, aligned_edge=LEFT).move_to(point(2.87, 0.34))
        self.play(FadeIn(forms[0], shift=LEFT * 0.23),
                  emphasis(subject[0], DARK_EDGE, 1.37), run_time=1.37)
        self.at("function or behavior")
        self.play(FadeIn(forms[1], shift=LEFT * 0.23), run_time=0.62)
        self.play(FadeIn(forms[2], shift=LEFT * 0.23), run_time=0.57)
        self.at("by natural selection")
        definition = T("Shaped by\nnatural selection", 33, TEXT, line_spacing=0.95).move_to(point(2.88, -1.35))
        self.play(FadeIn(definition), run_time=1.15)
        self.at("helps survival and")
        self.play(emphasis(subject, GREEN, 1.48, buff=0.34))
        self.at("Its value depends")
        pale, _, _ = adaptation_world(pale=True)
        self.play(Transform(field, pale), FadeOut(benefit), run_time=1.44)
        self.at("environment around the")
        self.play(swap(definition, T("Depends on the\nenvironment", 33, TEXT, line_spacing=0.95)
                       .move_to(definition), run_time=0.94))
        self.finish()


class S11Evolution(SpokenScene):
    def construct(self):
        tracks = timeline()
        self.add(tracks, schematic())
        self.at("Evolution is change")
        span = BraceBetweenPoints(point(-6.07, 2.38), point(-0.28, 2.38), direction=UP, color=DARK_EDGE)
        term = T("Evolution", 39, DARK_EDGE, weight=BOLD).next_to(span, UP, buff=0.10)
        self.play(GrowFromCenter(span), run_time=1.06)
        self.play(FadeIn(term), run_time=0.57)
        self.at("population's inherited traits")
        self.play(LaggedStart(*[emphasis(r[0], CREAM, 1.0) for r in tracks.rows],
                              lag_ratio=0.36), run_time=1.35)
        self.at("from one generation")
        self.play(LaggedStart(*[emphasis(r[1], DARK_EDGE, 1.25) for r in tracks.rows],
                              lag_ratio=0.43), run_time=1.84)
        self.at("Natural selection is one")
        self.play(LaggedStart(*[emphasis(s, GREEN, 1.24) for s in tracks.rows[0][:3]],
                              lag_ratio=0.35), run_time=2.58)
        self.at("produces adaptations")
        adapt = boxed_label("Adaptations", GREEN, size=33, fill_opacity=0.31).move_to(point(4.15, 2.87))
        echo = moth("dark", 0.65).move_to(point(4.15, 0.74))
        edge = arrow(point(0.52, 1.94), adapt.get_left() + LEFT * 0.19, GREEN)
        self.play(GrowArrow(edge), run_time=0.66)
        self.play(FadeIn(adapt), GrowFromCenter(echo), run_time=0.81)
        self.at("Big changes usually")
        self.play(FadeOut(echo), run_time=0.30)
        self.play(*[GrowArrow(j[2]) for j in tracks.joins],
                  *[FadeIn(r[3], shift=RIGHT * 0.18) for r in tracks.rows], run_time=1.36)
        extension = VGroup(*[
            VGroup(*[Dot(point(x, y), radius=0.058, color=col)
                     for x in (6.26, 6.47, 6.68)])
            for y, col in ((0.76, GREEN), (-1.86, TEAL))
        ])
        generations = caption("Generations", 37, TEXT)
        self.play(LaggedStart(*[FadeIn(VGroup(a, b)) for a, b in zip(*extension)],
                              lag_ratio=0.58), run_time=0.80)
        self.play(FadeIn(generations), run_time=0.63)
        self.finish()


class S12Rule(SpokenScene):
    def construct(self):
        wild, farm = natural_filter(completed=True), artificial_filter(completed=True)
        self.add(wild, farm, schematic().move_to(point(5.09, -2.89)))
        self.at("shared pattern is")
        common = T("Unequal reproduction", 32, TEXT).move_to(point(-3.87, -3.43))
        outcome = T("Inherited population change", 32, TEXT).move_to(point(2.52, -3.43))
        link = arrow(common.get_right() + RIGHT * 0.17, outcome.get_left() + LEFT * 0.17, GREEN)
        self.play(LaggedStart(emphasis(wild.children, GREEN), emphasis(farm.children, TEAL),
                             lag_ratio=0.38), run_time=1.34)
        self.play(FadeIn(common), run_time=0.55)
        self.at("followed by inherited")
        self.play(GrowArrow(link), run_time=0.71)
        self.play(FadeIn(outcome), run_time=0.66)
        self.at("important difference is")
        env = T("Environmental conditions", 32, GREEN, weight=BOLD).move_to(point(-3.24, 2.65))
        people = T("People’s choices", 32, TEAL, weight=BOLD).move_to(point(3.24, 2.65))
        self.play(emphasis(wild.predator, GREEN, 1.17))
        self.play(FadeIn(env), run_time=0.48)
        self.at("causes that unequal")
        self.play(emphasis(farm.choice, TEAL, 1.40))
        self.play(FadeIn(people), run_time=0.54)
        self.at("In artificial selection")
        self.play(emphasis(farm.parents, TEAL, 1.38))
        self.at("a person's choice")
        self.play(LaggedStart(*[emphasis(r, TEAL, 1.20) for r in farm.chosen], lag_ratio=0.35),
                  run_time=1.71)
        self.at("People shift inherited")
        self.play(FadeOut(farm.children), FadeOut(farm.down), run_time=0.41)
        saved = VGroup(*[seed("strong").move_to(point(x, 0.56)) for x in (2.22, 4.26)])
        self.play(FadeIn(saved), run_time=0.35)
        self.at("by choosing which")
        paths = seed_paths((2.22, 4.26), 0.59, -1.63)
        self.play(*[travel(s, point(s.get_x(), -1.63)) for s in saved],
                  *[GrowFromEdge(path, UP) for path in paths], run_time=1.41)
        self.play(FadeOut(saved), FadeOut(paths),
                  LaggedStart(*[GrowFromCenter(m) for m in farm.children], lag_ratio=0.17),
                  run_time=1.08)
        self.play(emphasis(farm.children, GREEN, 1.41))
        self.finish()


class S13End(EndCard):
    LINE = "People shift inherited traits by choosing which organisms reproduce."
