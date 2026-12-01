"""Build the Classification Path — Domains and Kingdoms, chapter 2.

Chapter-one palette: gold = Eukarya, blue = Bacteria, teal = Archaea,
white = trait evidence, red = limits. Green identifies the green cell cartoon;
its classification path stays gold.
"""
from bp_parts import *


RULE = "Ask traits in order; stop where your evidence runs out."
QUESTION = "Which traits separate them better than movement?"
OPTIONS = ("Movement", "Wall material", "Feeding")
CARD = dict(y=3.27, color=TEXT, size=34, chip_size=30)
CHOICES_AT = (.40, .38, 0)
LEFT_ORGANISM = (-3.5, 0.68)
RIGHT_ORGANISM = (3.5, 0.68)


def p(x, y):
    return np.array([x, y, 0.0])


def label(text, x, y, size=34, color=TEXT, **style):
    return T(text, size, color, **style).move_to(p(x, y))


def gate(text, x, y, color=TEXT, size=31):
    return boxed_label(text, color, size, pad=0.24).move_to(p(x, y))


def track(*points, color=GOLD, width=12):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners([p(*q) for q in points])


def route():
    """Eukarya's decision rail, shared by the title and the kingdom comparisons."""
    rail = track((-6.25, -1.35), (-4.95, -1.35), (-4.25, -1.95), (4.25, -1.95),
                 (4.95, -1.35), (6.25, -1.35), width=49)
    return rail.set_stroke(opacity=.57)


def shape(points, color=GOLD, fill=.56, stroke=5):
    return Polygon(*[p(*q) for q in points], color=color, stroke_width=stroke,
                   fill_color=color, fill_opacity=fill)


def oval(x, y, w, h, color=GOLD, fill=.52, angle=0, stroke=5):
    return Ellipse(width=w, height=h, color=color, stroke_width=stroke,
                   fill_color=color, fill_opacity=fill).rotate(angle).move_to(p(x, y))


def cartoon(parts, at, height):
    return VGroup(*parts).scale_to_fit_height(height).move_to(p(*at))


def cell(at=(0, 0), radius=1, color=GOLD, nucleus=True):
    """The same concentric membrane and nucleus used in chapter one."""
    center = p(*at)
    rim = Circle(radius=radius, color=color, stroke_width=7,
                 fill_color=color, fill_opacity=.40).move_to(center)
    specks = VGroup(*[Dot(center + radius * p(x, y), radius=s, color=TEXT).set_opacity(.65)
                      for x, y, s in [(-.42, .36, .07), (.42, .25, .06), (-.25, -.45, .055)]])
    inner = Circle(radius=.61 * radius, color=color, stroke_width=6,
                   fill_color=color, fill_opacity=.30).move_to(center)
    return VGroup(rim, specks, inner) if nucleus else VGroup(rim, specks)


def pond():
    """Chapter one's pond drop and five cells at their original landmarks."""
    drop = Circle(radius=3, color=TEXT, stroke_width=6,
                  fill_color=BLUE, fill_opacity=.18).move_to(p(-1.3, -.25))
    cells = VGroup(*[cell((x, y), r, color, nucleus=False) for x, y, r, color in [
        (-2.55, .65, .55, GOLD), (-.35, .65, .48, BLUE), (-1.55, -1.45, .58, TEAL),
        (-3.05, -1.35, .34, BLUE), (.05, -1.35, .31, TEAL)
    ]])
    for specimen in cells:
        specimen[0].set_fill(opacity=.24)
    return drop, cells


def pine(at=RIGHT_ORGANISM, height=3.7):
    trunk = shape([(-.17, -1.7), (.17, -1.7), (.17, .25), (-.17, .25)], fill=.8)
    tiers = [shape([(-w, y), (0, y + 1.34), (w, y), (0, y + .11)], fill=.68)
             for w, y in [(1.52, -1.34), (1.24, -.67), (.91, .01), (.62, .64)]]
    return cartoon([trunk, *tiers], at, height)


def mushroom(at=LEFT_ORGANISM, height=3.2):
    stalk = shape([(-.72, -1.5), (.09, -1.5), (.82, .5), (.15, .44), (-.5, -.27)], fill=.55)
    lower = oval(-.47, -.24, 2.42, .91, angle=.22, fill=.42)
    rim = oval(.25, .54, 3.62, 1.54, angle=.21, fill=.72)
    gills = VGroup(*[Line(p(.21, .23), p(x, y), color=TEXT, stroke_width=2.3)
                     for x, y in [(-1.12, .20), (-.88, -.01), (-.55, -.10),
                                  (-.16, -.13), (.32, -.13), (.8, -.09), (1.25, .04)]])
    crest = ArcBetweenPoints(p(-1.39, .69), p(1.96, 1.0), angle=-1.08, color=GOLD, stroke_width=5)
    return cartoon([stalk, lower, rim, gills, crest], at, height)


def crab(at=(0, .45), height=3.35):
    legs = VGroup()
    claws = VGroup()
    for side in (-1, 1):
        for j in range(3):
            legs.add(track((side * .77, .16 - .25 * j), (side * (1.7 - .17 * j), -.16 - j * .27),
                           (side * (1.9 - .17 * j), -.55 - j * .33), width=8))
        claws.add(track((side * .95, .34), (side * 1.53, .76), (side * 1.72, 1.34), width=11))
        claws.add(shape([(side * 1.62, 1.84), (side * 1.23, 1.51), (side * 1.48, 1.08),
                         (side * 2.06, 1.09), (side * 2.29, 1.53), (side * 2.02, 1.91),
                         (side * 1.89, 1.41), (side * 1.62, 1.44)], fill=.67))
    shell = shape([(-1.61, .27), (-1.05, .58), (1.05, .58), (1.61, .27),
                   (.76, -.66), (-.76, -.66)], fill=.68)
    eyes = [Dot(p(x, .52), radius=.10, color=TEXT) for x in (-.49, .49)]
    return cartoon([legs, claws, shell, *eyes], at, height)


def paramecium(at=(-2.85, .58), height=3.4):
    body = oval(0, 0, 2.02, 3.5, angle=-.34, fill=.65)
    hairs = VGroup()
    for a in np.linspace(0, TAU, 30, endpoint=False):
        point = p(1.01 * np.cos(a), 1.75 * np.sin(a))
        hair = Line(point, 1.12 * point + p(.045, .025), color=GOLD, stroke_width=2.5)
        hairs.add(hair.rotate(-.34, about_point=ORIGIN))
    nucleus = oval(-.13, .10, .71, 1.08, fill=.84, angle=-.34)
    vacuoles = [oval(.46, .84, .31, .31, fill=.28, stroke=2), oval(-.51, -.90, .39, .38, fill=.28, stroke=2)]
    return cartoon([hairs, body, nucleus, *vacuoles], at, height)


def kelp(at=(3.0, .54), height=3.7):
    blades = [oval(x, y, .52, 1.72, angle=a, fill=.64) for x, y, a in
              [(-.83, .05, .57), (.78, .42, -.51), (-.67, 1.04, .46), (.36, 1.23, -.30), (0, 1.56, .13)]]
    stem = track((-.09, -1.44), (.03, -.66), (-.10, .15), (.06, 1.81), width=8)
    holdfast = shape([(-.97, -1.57), (-.16, -1.22), (.17, -1.27), (.89, -1.57)], fill=.55)
    return cartoon([stem, *blades, holdfast], at, height)


def sponge(at=(0, .65), height=3.0):
    tubes = VGroup()
    for x, y, w, h in [(-.88, -.1, .78, 1.9), (.79, -.05, .94, 2.05), (-.08, .30, 1.0, 2.77)]:
        tubes.add(oval(x, y, w, h, fill=.58), oval(x, y + h * .42, w * .72, .25, BG, 1, stroke=0))
    return cartoon([tubes], at, height)


def wall_cells(at, walls=True):
    """An inset of several cells, with white material outside each membrane."""
    x, y = at
    membranes = VGroup()
    bands = VGroup()
    for dx, dy in [(-.67, .38), (0, .38), (.67, .38), (-.34, -.28), (.34, -.28)]:
        bands.add(RoundedRectangle(width=.65, height=.62, corner_radius=.13, color=TEXT,
                                   stroke_width=4).move_to(p(x + dx, y + dy)))
        membranes.add(oval(x + dx, y + dy, .47, .44, fill=.54, stroke=2),
                      Dot(p(x + dx, y + dy), radius=.063, color=GOLD))
    return VGroup(membranes, bands) if walls else VGroup(membranes)


def pair_world():
    return route(), mushroom(), pine()


def predict_card():
    q = question_card(QUESTION, OPTIONS, chips_at=CHOICES_AT, **CARD)
    for choice in q.chips:
        choice[0].set_fill(opacity=.28)
    return q


def rank_gate(text, x, y):
    return gate(text, x, y, GOLD, 34)


def passing(mob, color=TEXT, stroke=18):
    return ShowPassingFlash(mob.copy().set_stroke(color, width=stroke), time_width=.65)


def stop_marker(at):
    octagon = RegularPolygon(n=8, radius=.53, color=RED, stroke_width=6,
                             fill_color=RED, fill_opacity=.32).rotate(PI / 8).move_to(p(*at))
    mark = Line(p(at[0], at[1] + .22), p(at[0], at[1] - .08), color=RED, stroke_width=8)
    dot = Dot(p(at[0], at[1] - .23), radius=.059, color=RED)
    return VGroup(octagon, mark, dot)


class S00Hook(SpokenScene):
    def construct(self):
        drop, cells = pond()
        self.add(drop, cells)
        blue = track((.19, .65), (2.62, 1.62), (4.53, 1.62), color=BLUE)
        teal = track((-.93, -1.45), (2.42, .02), (4.53, .02), color=TEAL)
        gold = track((-2, .52), (.62, -.81), (2.62, -1.60), (4.53, -1.60))
        paths = VGroup(blue, teal, gold)
        self.at("split life")
        self.play(LaggedStart(*[Create(branch) for branch in paths], lag_ratio=.32), run_time=2.65)
        self.at("Which traits")
        q = label("Which traits finish\nthe Eukarya path?", 3.07, 2.63, 38, weight=BOLD)
        self.play(Write(q), run_time=1.45)
        self.at("follow the gold")
        subject = cell(radius=2.17, nucleus=False, at=(0, .74))
        self.play(FadeOut(blue, shift=UP * .6), FadeOut(teal, shift=RIGHT * .6),
                  FadeOut(VGroup(drop, *cells[1:])), FadeOut(q),
                  ReplacementTransform(cells[0], subject), ReplacementTransform(gold, rail := route()),
                  run_time=1.95)
        self.at("cells have nuclei")
        nucleus = cell(radius=2.17, at=(0, .74))[2]
        self.play(GrowFromCenter(nucleus), run_time=1.05)
        self.at("does not reveal")
        unknown = label("Kingdom?", 4.1, .68, 43, weight=BOLD)
        self.play(Write(unknown), passing(rail), run_time=1.85)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Domains and Kingdoms"
    TITLE = "Build the Classification Path"

    def construct(self):
        rail = route()
        title = T(self.TITLE, 55, TEXT, font=TITLE_FONT).move_to(p(0, .45))
        self.add(rail)
        flow = passing(rail, GOLD, 25)
        flow.run_time = 1.65
        self.play(FadeIn(title, run_time=.37), flow)
        self.wait(self.narration_s - 1.65)


class S02Questions(SpokenScene):
    def construct(self):
        rail = route()
        self.add(rail)
        self.at("kingdom is")
        ranks = VGroup(rank_gate("Domain", -2.3, .8), rank_gate("Kingdom", 2.3, .1))
        arrow = Arrow(ranks[0].get_right(), ranks[1].get_left(), buff=.20, color=TEXT, stroke_width=5)
        self.play(FadeIn(ranks[0], shift=DOWN * .22), GrowArrow(arrow),
                  FadeIn(ranks[1], shift=DOWN * .35), run_time=2.0)
        self.at("in this course")
        self.play(FadeOut(ranks), FadeOut(arrow), run_time=.60)
        icons = VGroup(paramecium((-4.62, .48), 2.8), mushroom((-1.62, .48), 2.7),
                       pine((1.53, .48), 2.92), crab((4.65, .48), 2.42))
        titles = VGroup(*[label(t, icon.get_x(), 2.47, 30, GOLD, weight=BOLD) for t, icon in
                          zip(("Protists", "Fungi", "Plants", "Animals"), icons)])
        self.at("eukarya holds")
        self.play(LaggedStart(*[FadeIn(i, shift=UP * .4) for i in icons], lag_ratio=.26), run_time=.68)
        for phrase, heading in zip(("protists", "fungi", "plants", "animals"), titles):
            self.at(phrase)
            self.play(FadeIn(heading), run_time=.35)
        self.at("ask about")
        self.play(FadeOut(titles), icons.animate.scale(.86).shift(LEFT * .35 + UP * .49), run_time=.42)
        previous = None
        for phrase, text in (("cell number", "Cells"), ("wall material", "Wall"),
                             ("tissues", "Tissues"), ("and feeding", "Feeding")):
            self.at(phrase)
            current = gate(text, 0, -2.91)
            self.play(FadeIn(current) if previous is None else swap(previous, current, .45),
                      icons.animate.shift(RIGHT * .21), run_time=.51)
            previous = current
        self.at("answers work together")
        pattern = gate("Use the whole pattern", 0, -2.91)
        self.play(swap(previous, pattern), passing(rail), run_time=1.85)
        self.at("familiar appearances")
        pair = VGroup(mushroom(), pine())
        self.play(FadeOut(VGroup(icons[0], icons[3], pattern)), run_time=.38)
        self.play(*[icon.animate.scale_to_fit_height(target.height).move_to(target)
                    for icon, target in zip(icons[1:3], pair)], run_time=1.48)
        self.finish()


class S03PlantsFungi(SpokenScene):
    def construct(self):
        rail, fungus, plant = pair_world()
        badge = cell(at=(0, -.16), radius=.76)
        self.add(rail, badge)
        self.at("begin with")
        self.play(GrowFromPoint(plant, badge.get_center()), run_time=1.65)
        inset = wall_cells((0, .39))
        self.at("many cells")
        self.play(FadeOut(badge), FadeIn(inset[0], scale=.7), run_time=.73)
        self.at("cellulose walls")
        walls = gate("Cellulose", 3.5, -2.91)
        self.play(Create(inset[1]), FadeIn(walls), run_time=.72)
        self.at("and tissues")
        tissue = label("Tissues", 0, 1.95, 31)
        tissue_group = SurroundingRectangle(inset, color=GOLD, buff=.16, corner_radius=.15, stroke_width=4)
        self.play(Create(tissue_group), FadeIn(tissue), run_time=.88)
        self.at("most photosynthesize")
        photos = gate("Most photosynthesize", 3.5, -2.91)
        light = Arrow(p(.85, 2.65), p(2.4, 1.5), buff=.08, tip_length=.27, color=TEXT, stroke_width=6)
        self.play(FadeOut(VGroup(inset, tissue, tissue_group)), GrowArrow(light), swap(walls, photos), run_time=1.22)
        self.at("fungi can")
        self.play(FadeOut(VGroup(light, photos)), GrowFromPoint(fungus, badge.get_center()), run_time=1.22)
        self.at("cells and walls")
        fungal_cells = wall_cells((0, .39))
        self.play(FadeIn(fungal_cells[0]), Create(fungal_cells[1]), run_time=1.12)
        self.at("contain chitin")
        chitin = gate("Chitin", -3.5, -2.91)
        self.play(FadeIn(chitin), fungal_cells[1].animate.set_stroke(width=7), run_time=1.16)
        self.at("digest food outside")
        digestion = gate("Digests outside", -3.5, -2.91)
        food = VGroup(*[Dot(p(x, y), radius=.13, color=TEXT) for x, y in
                        [(-.89, -.32), (-.55, -.42), (-.66, -.09)]])
        self.play(FadeOut(fungal_cells), swap(chitin, digestion), FadeIn(food, scale=1.6), run_time=1.30)
        self.at("absorb it")
        absorption = gate("Absorbs", -3.5, -2.91)
        inward = Arrow(p(-1.06, -.32), p(-2.65, -.51), buff=.08, color=TEXT, stroke_width=5)
        self.play(GrowArrow(inward), swap(digestion, absorption),
                  food.animate.shift(LEFT * 1.65).scale(.52), run_time=.77)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        rail, fungus, plant = pair_world()
        self.add(rail, fungus, plant)
        self.at("oyster mushroom")
        names = VGroup(label("Oyster mushroom", -3.5, 2.96, 33, GOLD),
                       label("Green plant", 3.5, 2.96, 33, GOLD))
        self.play(LaggedStart(*[FadeIn(n, shift=UP * .18) for n in names], lag_ratio=.60), run_time=1.70)
        self.at("both have nuclei")
        example = cell(at=(0, .66), radius=.81)
        self.play(GrowFromCenter(example), run_time=.82)
        self.at("many cells and walls")
        inset = wall_cells((0, .66))
        self.play(ReplacementTransform(example, inset[0]), Create(inset[1]), run_time=1.50)
        self.at("which traits")
        q = predict_card()
        self.play(FadeOut(VGroup(inset, names)), run_time=.45)
        self.play(FadeIn(q.question), run_time=.83)
        self.at("better than movement")
        outlines = VGroup(*[choice[0].copy().set_fill(opacity=.06) for choice in q.chips])
        self.play(LaggedStart(*[Create(outline) for outline in outlines], lag_ratio=.42), run_time=1.8)
        self.at("choose before")
        self.remove(*outlines)
        self.play(LaggedStart(*[FadeIn(choice, shift=DOWN * .29) for choice in q.chips],
                              lag_ratio=.45), run_time=2.80)
        self.finish()


class S05Pause(PredictPause):
    QUESTION = QUESTION
    OPTIONS = OPTIONS
    CARD = CARD
    CHIPS_AT = CHOICES_AT
    SECONDS = 4.5
    RING_AT = (5.93, -3.03, 0)

    def backdrop(self):
        return VGroup(*pair_world())

    def construct(self):
        self.add(self.backdrop(), predict_card())
        ring, advance = countdown(self.SECONDS, center=self.RING_AT, radius=.64, color=TEXT)
        ring[1].add_updater(lambda arc: arc.set_stroke(width=13))
        self.add(ring)
        self.play(advance)


class S06Reveal(SpokenScene):
    def construct(self):
        rail, fungus, plant = pair_world()
        q = predict_card()
        self.add(rail, fungus, plant, q)
        movement, wall, feeding = q.chips
        self.at("movement is unreliable")
        self.play(FadeOut(movement, shift=LEFT * .24), run_time=.87)
        self.at("stay in place")
        self.play(FadeOut(q.question), FadeOut(wall), FadeOut(feeding), run_time=1.27)
        self.at("mushroom follows")
        left = track((-1.0, -1.95), (-3.48, -1.95), (-4.62, -1.31), (-5.47, .06), width=16)
        right = track((1.0, -1.95), (3.48, -1.95), (4.62, -1.31), (5.47, .06), width=16)
        self.play(Create(left), fungus.animate.shift(LEFT * 1.00), run_time=.71)
        fungal_traits = VGroup(gate("Chitin", 0, 0), gate("Absorption", 0, 0))
        fungal_traits.arrange(RIGHT, buff=.32).move_to(p(-4.10, -2.92))
        chitin, absorb = fungal_traits
        self.at("chitin")
        self.play(FadeIn(chitin, shift=UP * .15), run_time=.49)
        self.at("and absorption")
        self.play(FadeIn(absorb), passing(left), run_time=.56)
        self.at("toward fungi")
        fungi = rank_gate("Fungi", -4.50, 3.12)
        self.play(FadeIn(fungi, shift=UP * .18), run_time=1.12)
        self.at("plant follows")
        self.play(Create(right), plant.animate.shift(RIGHT * 1.17), run_time=.75)
        plant_traits = VGroup(gate("Cellulose", 0, 0), gate("Tissues", 0, 0), gate("Photosynthesis", 0, 0))
        plant_traits.arrange(RIGHT, buff=.32).move_to(p(2.55, -2.92))
        cellulose, tissues, photos = plant_traits
        self.at("cellulose")
        self.play(FadeIn(cellulose, shift=UP * .15), run_time=.75)
        self.at("tissues")
        self.play(FadeIn(tissues), run_time=.57)
        self.at("and photosynthesis")
        self.play(FadeIn(photos), passing(right), run_time=.84)
        self.at("toward plants")
        plants = rank_gate("Plants", 4.67, 3.18)
        self.play(FadeIn(plants), run_time=1.08)
        self.at("familiar trait fails")
        walls = gate("Compare wall material", 0, -2.92)
        self.play(FadeOut(fungal_traits), FadeOut(plant_traits), run_time=.62)
        self.at("ask a better")
        self.play(FadeIn(walls, shift=UP * .26), run_time=1.18)
        self.at("and feeding settle")
        feed = gate("Compare feeding", 0, -2.92)
        self.play(swap(walls, feed), AnimationGroup(passing(left), passing(right)), run_time=1.62)
        self.finish()


class S07AnimalsProtists(SpokenScene):
    def construct(self):
        rail = route()
        animal = crab((-3.35, .52))
        self.add(rail)
        self.at("animals have")
        self.play(FadeIn(animal, shift=RIGHT * 1.5), run_time=1.18)
        self.at("no cell walls")
        specimen = wall_cells((1.7, .63), walls=False)
        no_wall = gate("No cell walls", 1.7, -.64)
        self.play(FadeIn(specimen, scale=.57), FadeIn(no_wall, shift=UP * .18), run_time=1.44)
        self.at("ingest food")
        self.play(FadeOut(VGroup(specimen, no_wall)), animal.animate.move_to(p(0, .55)), run_time=.65)
        food = Dot(p(.03, -.99), radius=.16, color=TEXT)
        self.add(food)
        self.play(food.animate.move_to(p(.03, -.38)).scale(.55), run_time=.54)
        self.at("usually form tissues")
        animals = rank_gate("Animals", 0, 2.83)
        usually = gate("Usually form tissues", 0, -2.92)
        self.play(FadeOut(food), FadeIn(animals), FadeIn(usually, shift=UP * .18), run_time=1.33)
        self.at("sponges are")
        exception = gate("Tissue exception", 0, -2.92)
        porous = sponge()
        self.play(ReplacementTransform(animal, porous), swap(usually, exception), run_time=1.65)
        self.at("in this scheme")
        tag = scope_tag("Six-kingdom scheme", 28, TEXT)
        self.play(FadeIn(tag), FadeOut(exception), run_time=.9)
        self.at("other eukaryotes")
        tiny = paramecium()
        self.play(FadeOut(VGroup(porous, animals), shift=RIGHT * 1.2),
                  FadeIn(tiny, shift=RIGHT * 1.0), passing(rail), run_time=1.22)
        self.at("with protists")
        protists = rank_gate("Protists", 0, 2.88)
        self.play(FadeIn(protists), run_time=1.2)
        self.at("most are one cell")
        one = label("Mostly single-celled", -2.85, -2.92, 31)
        self.play(FadeIn(one), Indicate(tiny, color=GOLD, scale_factor=1.04), run_time=1.0)
        self.at("some are multicellular")
        alga = kelp()
        many = label("Some multicellular algae", 3.0, 2.82, 29)
        self.play(FadeOut(protists), FadeIn(alga, shift=LEFT * .8), run_time=1.27)
        self.play(FadeIn(many), run_time=.51)
        self.finish()


class S08Feeding(SpokenScene):
    def construct(self):
        rail = route()
        tiny, alga = paramecium(), kelp()
        one = label("Mostly single-celled", -2.85, -2.92, 31)
        many = label("Some multicellular algae", 3.0, 2.82, 29)
        tag = scope_tag("Six-kingdom scheme", 28, TEXT)
        self.add(rail, tiny, alga, one, many, tag)
        self.at("vary in feeding")
        green = cell(at=(0, .65), radius=1.76, color=GREEN)
        green[2].set_color(GOLD)
        self.play(FadeOut(VGroup(alga, one, many, tag, tiny[0], tiny[1], *tiny[3:])),
                  GrowFromPoint(green[0], tiny.get_center()), FadeIn(green[1]),
                  ReplacementTransform(tiny[2], green[2]), run_time=1.68)
        self.remove(*green)
        self.add(green)
        light = Arrow(p(-4.97, 1.78), p(-1.47, 1.3), buff=.07, color=TEXT, stroke_width=6, tip_length=.28)
        intake = Arrow(p(4.95, 1.66), p(1.52, 1.16), buff=.08, color=TEXT, stroke_width=6, tip_length=.28)
        self.at("some make food")
        left = label("Makes food", -3.94, 2.45, 31)
        self.play(GrowArrow(light), FadeIn(left), run_time=.87)
        self.at("some take it in")
        right = label("Takes food in", 3.98, 2.45, 31)
        self.play(GrowArrow(intake), FadeIn(right), run_time=.74)
        self.at("some do both")
        particles = VGroup(Dot(p(-4.7, 1.74), radius=.13, color=TEXT), Dot(p(4.7, 1.63), radius=.16, color=TEXT))
        self.add(particles)
        self.play(particles[0].animate.move_to(p(-1.24, 1.26)),
                  particles[1].animate.move_to(p(1.25, 1.12)), run_time=1.43)
        self.at("a green")
        self.play(FadeOut(VGroup(light, intake, left, right, particles)), green.animate.shift(LEFT * 1.28), run_time=.97)
        plant = pine((4.6, .54), 3.15)
        token = gate("Photosynthesis", 0, -2.93, GREEN)
        self.at("photosynthesizing cell")
        self.play(FadeIn(plant, shift=LEFT * .27), FadeIn(token, shift=LEFT * .75), run_time=1.64)
        self.at("automatically a plant")
        self.play(token.animate.shift(RIGHT * 2.9), run_time=1.25)
        self.at("the full pattern")
        traits = VGroup(gate("Nucleus", -4.65, -2.92), gate("One cell", -1.9, -2.92),
                        gate("Mixed feeding", 1.13, -2.92))
        protist = rank_gate("Protists", -2.63, 2.96)
        self.play(FadeOut(token), green.animate.shift(LEFT * 1.35),
                  LaggedStart(*[FadeIn(t, shift=UP * .21) for t in traits], lag_ratio=.34), run_time=1.28)
        self.at("more than 1 trait")
        self.play(FadeIn(protist, shift=UP * .15), passing(rail), run_time=1.6)
        self.finish()


def moss(at=(0, .59), height=3.35):
    cushion = VGroup(*[oval(x, -.81 + .12 * np.cos(x * 2), .83, .60, fill=.62)
                       for x in (-1.42, -.94, -.46, .02, .50, .98, 1.46)])
    stems = VGroup(*[track((x, -.64), (x + dx * .5, (y - .64) / 2), (x + dx, y), width=5)
                     for x, dx, y in [(-1.05, -.34, .56), (-.57, -.23, 1.09), (0, .13, 1.32),
                                       (.5, .2, .76), (1.03, .31, .45)]])
    capsules = [oval(*stem.get_end()[:2], .46, .24, fill=.78, angle=-.26) for stem in stems]
    return cartoon([cushion, stems, *capsules], at, height)


def fern(at=(0, .59), height=4.03):
    leaves = VGroup()
    for i in range(7):
        y = -.84 + .36 * i
        reach = 1.07 * (1 - .12 * i)
        for side in (-1, 1):
            leaf = shape([(0, y), (side * reach * .64, y + .03),
                          (side * reach, y + .40), (side * reach * .37, y + .34)], fill=.68, stroke=3)
            leaves.add(leaf)
    midrib = track((-.18, -1.65), (0, -.82), (0, 1.70), width=7)
    return cartoon([leaves, midrib], at, height)


def cone(at=(0, .59), height=3.5):
    husk = oval(0, 0, 2.20, 3.16, fill=.54)
    scales = VGroup(*[shape([(x - .40, y + .16), (x + .40, y + .16),
                             (x + .25, y - .10), (x, y - .23), (x - .24, y - .10)],
                            fill=.71, stroke=2.8)
                      for y, xs in [(-1.04, [-.32, .32]), (-.59, [-.57, 0, .57]),
                                    (-.12, [-.62, 0, .62]), (.35, [-.58, 0, .58]),
                                    (.80, [-.41, .34]), (1.19, [0])] for x in xs])
    return cartoon([husk, scales], at, height)


def dogwood(at=(0, .59), height=3.7):
    branch = track((-1.45, -1.62), (-.62, -.88), (.10, .04), (.92, 1.34), width=8)
    twig = track((-.62, -.88), (.45, -.61), (1.15, -.69), width=5)
    leaves = [oval(x, y, 1.23, .56, fill=.58, angle=a) for x, y, a in
              [(-.9, -.4, -.7), (.61, .0, .4), (-.16, .52, -.88)]]
    petals = [oval(.89 + dx, 1.12 + dy, .62, .42, TEXT, .70, angle=a, stroke=3) for dx, dy, a in
              [(-.34, 0, 0), (.34, 0, 0), (0, -.30, PI / 2), (0, .30, PI / 2)]]
    flower = VGroup(*petals, Dot(p(.89, 1.12), radius=.14, color=GOLD))
    berries = VGroup(*[oval(x, y, .37, .48, fill=.85, angle=.25, stroke=3) for x, y in
                       [(.96, -.93), (1.31, -.97), (1.15, -1.21)]])
    return cartoon([branch, twig, *leaves, flower, berries], at, height)


class S09Plants(SpokenScene):
    def construct(self):
        rail = route()
        tree = pine((4.6, .54), 3.15)
        self.add(rail, tree)
        self.at("plant branch can")
        self.play(tree.animate.move_to(p(0, .59)).scale(1.19), passing(rail), run_time=1.83)
        self.at("mosses lack")
        mossy = moss()
        heading = rank_gate("Mosses", 0, 3.03)
        tissue = gate("No vascular tissue", -3.16, -2.92)
        no_seeds = gate("No seeds", 3.16, -2.92)
        self.play(Succession(FadeOut(tree), GrowFromCenter(mossy)), FadeIn(heading), run_time=.81)
        self.play(FadeIn(tissue, shift=UP * .2), run_time=.52)
        self.at("and seeds")
        self.play(FadeIn(no_seeds, shift=UP * .24), run_time=.98)
        self.at("ferns have")
        frond = fern()
        fern_label = rank_gate("Ferns", 0, 3.15)
        vascular = gate("Vascular tissue", -3.16, -2.92)
        tube = Line(frond[1].get_end() + DOWN * .13, frond[1].get_start() + UP * .12,
                    color=TEXT, stroke_width=5)
        self.play(Succession(FadeOut(mossy), GrowFromCenter(frond)), swap(heading, fern_label),
                  swap(tissue, vascular), run_time=1.0)
        self.at("but no seeds")
        self.play(Create(tube), run_time=1.30)
        self.at("both spread")
        spore_label = gate("Both spread by spores", 0, -2.92)
        mossy = moss((-2.35, .59), 3.35)
        self.play(FadeOut(VGroup(tube, vascular, no_seeds, fern_label)), run_time=.30)
        self.play(frond.animate.shift(RIGHT * 2.35), FadeIn(mossy, shift=LEFT * .24),
                  FadeIn(spore_label), run_time=.91)
        spores = [
            VGroup(*[Dot(p(x + dx, y + dy), radius=.075, color=TEXT)
                     for dx, dy in [(-.12, .07), (.10, .03), (0, .21), (-.08, -.10)]])
            for x, y in [(-2.32, 2.04), (2.71, .55)]
        ]
        self.play(*[FadeIn(group, scale=.65) for group in spores], run_time=.32)
        self.play(spores[0].animate.shift(LEFT * .80 + UP * .55).scale(1.32),
                  spores[1].animate.shift(RIGHT * 1.23 + UP * .42).scale(1.32), run_time=.93)
        self.at("conifers carry")
        fruiting_cone = cone()
        conifers = rank_gate("Conifers", 0, 3.06)
        seeds_cone = gate("Seeds in cones", 0, -2.92)
        self.play(FadeOut(VGroup(mossy, *spores)), Succession(FadeOut(frond), GrowFromCenter(fruiting_cone)),
                  FadeIn(conifers), swap(spore_label, seeds_cone), run_time=1.02)
        self.at("and cones")
        seeds = VGroup(*[oval(x, y, .15, .28, TEXT, .93, angle=-.32, stroke=1.5)
                         for x, y in [(-.32, 1.18), (.08, .78), (.37, .44)]])
        self.play(fruiting_cone[1][7:10].animate.set_fill(TEXT, opacity=.65),
                  FadeIn(seeds, shift=RIGHT * .30), run_time=1.04)
        self.at("flowering plants")
        flower = dogwood()
        flowers = rank_gate("Flowering plants", 0, 3.12)
        seeds_fruit = gate("Seeds inside fruits", 0, -2.92)
        self.play(FadeOut(seeds), Succession(FadeOut(fruiting_cone), GrowFromCenter(flower)),
                  swap(conifers, flowers), swap(seeds_cone, seeds_fruit), run_time=1.15)
        self.at("inside fruits")
        berries = flower[-1]
        self.play(berries.animate.set_fill(opacity=1).set_stroke(width=7), run_time=.88)
        self.finish()


def key_world():
    """Two evidence decisions and three endpoints in the carried plant branch."""
    root = track((-6.10, 0), (-3.94, 0), width=15)
    seedless = track((-1.90, .06), (-1.3, 1.39), (-1.01, 1.39), width=14)
    seeded = track((-1.89, -.06), (-1.02, -1.47), (1.14, -1.47), width=14)
    mosses = track((2.79, 1.39), (3.29, 2.52), (3.86, 2.52), width=14)
    ferns = track((2.79, 1.39), (3.29, .37), (4.12, .37), width=14)
    first = gate("Seeds?", -2.97, 0, TEXT, 33)
    second = gate("Vascular tissue?", .87, 1.39, TEXT, 31)
    leaves = VGroup(rank_gate("Mosses", 5.0, 2.52), rank_gate("Ferns", 5.0, .37),
                    rank_gate("Seed plants", 2.79, -1.47))
    return VGroup(root, seedless, seeded, mosses, ferns), VGroup(first, second), leaves


def key_answers():
    return VGroup(label("No", -2.14, 1.26, 29), label("Yes", -2.02, -1.36, 29),
                  label("No", 2.65, 2.52, 29), label("Yes", 2.48, .48, 29))


class S10Key(SpokenScene):
    def construct(self):
        rail = route()
        flower = dogwood()
        flowers = rank_gate("Flowering plants", 0, 3.12)
        seeds_fruit = gate("Seeds inside fruits", 0, -2.92)
        flower[-1].set_fill(opacity=1).set_stroke(width=7)
        self.add(rail, flower, flowers, seeds_fruit)
        lines, nodes, ends = key_world()
        self.at("these paired choices")
        self.play(FadeOut(VGroup(flower, flowers, seeds_fruit)),
                  ReplacementTransform(rail, lines[0]), run_time=.68)
        self.play(FadeIn(nodes[0]), run_time=.45)
        self.at("dichotomous key")
        head = label("Dichotomous key", -2.74, 2.79, 44, weight=BOLD)
        answers = key_answers()
        self.play(FadeIn(head, shift=DOWN * .14), Create(lines[1]), Create(lines[2]),
                  FadeIn(VGroup(*answers[:2])), run_time=1.38)
        self.at("another question")
        self.play(FadeIn(nodes[1]), LaggedStart(Create(lines[3]), Create(lines[4]), lag_ratio=.30), run_time=1.02)
        self.at("or a group")
        self.play(LaggedStart(*[FadeIn(end, shift=UP * .15) for end in ends], lag_ratio=.24),
                  FadeIn(VGroup(*answers[2:])), run_time=1.18)
        self.at("works only")
        scope = caption("For the organisms and traits in this key", 32, TEXT, -2.96).set_x(0)
        self.play(FadeIn(scope), passing(lines[0]), run_time=1.56)
        self.at("organisms and traits")
        self.play(AnimationGroup(passing(lines[1]), passing(lines[2])), run_time=1.32)
        self.at("if evidence")
        stop = stop_marker((.87, 1.39))
        self.play(FadeOut(VGroup(nodes[1], *lines[3:], *ends[:2], *answers[2:])), FadeOut(scope), run_time=.88)
        self.at("rather than guess")
        self.play(GrowFromCenter(stop), passing(lines[2]), run_time=1.65)
        self.finish()


RANKS = ("Kingdom", "Phylum", "Class", "Order", "Family", "Genus", "Species")


def nested_ranks():
    """Each successive rank sits inside the earlier rank."""
    boxes = VGroup()
    names = VGroup()
    bottom = -3.02
    for i, rank in enumerate(RANKS):
        top = 3.01 - .75 * i
        left, right = -5.9 + .48 * i, 5.9 - .48 * i
        box = RoundedRectangle(width=right - left, height=top - bottom - .095 * i,
                               corner_radius=.15, color=GOLD, stroke_width=3,
                               fill_color=GOLD, fill_opacity=.13)
        box.move_to(p(0, (top + bottom + .095 * i) / 2))
        name = label(rank, left + .25, top - .35, 30, TEXT, weight=BOLD)
        name.move_to(p(left + .25, top - .35), aligned_edge=LEFT)
        boxes.add(box)
        names.add(name)
    return boxes, names


class S11Names(SpokenScene):
    def construct(self):
        lines, nodes, ends = key_world()
        head = label("Dichotomous key", -2.74, 2.79, 44, weight=BOLD)
        self.add(head, *lines[:3], nodes[0], ends[2], *key_answers()[:2], stop_marker((.87, 1.39)))
        self.at("classification continues")
        key = Group(*self.mobjects)
        self.play(FadeOut(key), run_time=1.24)
        boxes, names = nested_ranks()
        for phrase, box, name in zip(("below kingdom", "through phylum", "class", "order", "family",
                                      "genus and", "and species"), boxes, names):
            self.at(phrase)
            self.play(FadeIn(box), FadeIn(name, shift=RIGHT * .13), run_time=.51)
        self.at("a species name")
        animal = crab((0, .86), 3.15)
        genus = T("Callinectes", 54, TEXT, font=TITLE_FONT)
        epithet = T("sapidus", 54, TEXT, font=TITLE_FONT)
        pair = VGroup(genus, epithet).arrange(RIGHT, buff=.34).move_to(p(0, -1.38))
        self.play(FadeOut(VGroup(boxes, names)), FadeIn(animal, shift=UP * .21), run_time=1.08)
        self.at("capitalized genus")
        genus_note = label("Genus", genus.get_x(), -2.62, 31)
        self.play(FadeIn(genus, shift=UP * .26), FadeIn(genus_note), run_time=1.33)
        self.at("lowercase")
        epithet_note = label("Specific epithet", epithet.get_x() + .26, -2.62, 31)
        self.play(FadeIn(epithet, shift=DOWN * .26), FadeIn(epithet_note), run_time=1.38)
        self.at("both words")
        italic = T("Callinectes sapidus", 54, TEXT, font=TITLE_FONT, slant=ITALIC).move_to(p(0, -1.38))
        self.play(swap(pair, italic, 1.43), FadeOut(VGroup(genus_note, epithet_note)), run_time=1.43)
        self.at("naming records")
        result = gate("Name recorded", 0, -2.87)
        self.play(FadeIn(result, shift=UP * .28), run_time=1.0)
        self.at("does not supply")
        self.play(FadeOut(result), Circumscribe(italic, color=GOLD, buff=.22), run_time=1.45)
        self.finish()


EXAMPLES = (
    ("Archaeon", "Archaea", "archaebacteria", TEAL),
    ("Bacterium", "Bacteria", "eubacteria", BLUE),
    ("Paramecium", "Eukarya", "protists", GOLD),
    ("Mushroom", "Eukarya", "fungi", GOLD),
    ("Pine & dogwood", "Eukarya", "plants", GOLD),
    ("Blue crab", "Eukarya", "animals", GOLD),
)


def evidence_table():
    rows = [(name, domain, color) for name, domain, _, color in EXAMPLES]
    table = Ledger(rows, top_left=(-5.24, 1.66), row_h=.81, key_w=4.13, width=8.93, size=30)
    top = VGroup(label("Organism", -4.45, 2.55, 32, weight=BOLD),
                 label("Domain", -.51, 2.55, 32, weight=BOLD),
                 label("Kingdom", 3.08, 2.55, 32, weight=BOLD))
    rules = VGroup(*[Line(p(-6.03, y), p(5.55, y), color=GOLD, stroke_width=2, stroke_opacity=.57)
                     for y in (2.15, 1.25, .44, -.37, -1.18, -1.99, -2.80)])
    archaeon = VGroup(*[oval(x, y, .42, .41, TEAL, .56, stroke=3) for x, y in
                        [(-.19, -.11), (.15, -.09), (-.08, .19), (.24, .22)]])
    bacterium = oval(0, 0, .86, .39, BLUE, .64, angle=.48, stroke=3)
    icons = [archaeon, bacterium, paramecium(height=.5), mushroom(height=.5), pine(height=.5), crab(height=.5)]
    for row, icon, (_, _, kingdom, color) in zip(table.rows, icons, EXAMPLES):
        row[1].set_color(color)
        row.add(label(kingdom, 0, row.get_y(), 30).move_to(p(2.12, row.get_y()), aligned_edge=LEFT))
        row.add(icon.scale_to_fit_height(.49).move_to(p(-5.72, row.get_y())))
    return table, VGroup(top, rules), scope_tag("schematic", 28, TEXT)


def filled_table():
    table, frame, tag = evidence_table()
    return VGroup(frame, *table.rows, tag)


def plant_pair():
    rail = route()
    tree, flower = pine((-3.25, .47), 3.65), dogwood((3.25, .47), 3.55)
    traits = gate("Nuclei · many cells · cellulose · tissues · photosynthesis", 0, 3.05)
    return rail, tree, flower, traits


class S12Apply(SpokenScene):
    def construct(self):
        animal = crab((0, .86), 3.15)
        name = T("Callinectes sapidus", 54, TEXT, font=TITLE_FONT, slant=ITALIC).move_to(p(0, -1.38))
        self.add(animal, name)
        table, frame, tag = evidence_table()
        self.at("path can sort")
        self.play(FadeOut(VGroup(animal, name)), run_time=.65)
        self.play(LaggedStart(FadeIn(frame[0]), Create(frame[1]), FadeIn(tag), lag_ratio=.22), run_time=1.84)
        for i, phrase in enumerate(("the archaeon", "bacterium", "paramecium", "mushroom", "plants and", "and crab")):
            self.at(phrase)
            self.play(table.reveal(i, shift=RIGHT * .36), run_time=.55)
        self.at("plants still match")
        rail, tree, flower, traits = plant_pair()
        self.play(table.mark(4), run_time=.68)
        self.at("the main traits")
        self.clear()
        self.add(rail, tree, flower)
        self.play(FadeIn(traits), passing(rail), run_time=1.28)
        self.at("division evidence")
        a = gate("Seeds in cones", -3.7, -2.92)
        b = gate("Seeds inside fruits", 3.7, -2.92)
        self.play(tree.animate.shift(LEFT * .45), FadeIn(a, shift=UP * .25), run_time=1.02)
        self.play(flower.animate.shift(RIGHT * .45), FadeIn(b, shift=UP * .25), run_time=1.19)
        self.finish()


def decision_path():
    """Chapter one's four decision landmarks, with the three domain exits."""
    xyz = [(-5.2, 1.55), (-1.8, 1.55), (1.8, -.05), (5.2, 1.55)]
    titles = ("Mystery cell", "Nucleus?", "Looks reach\nlimit", "Molecular\nevidence")
    colors = (TEXT, GOLD, RED, TEAL)
    nodes = VGroup(*[gate(t, x, y, c, 30) for (x, y), t, c in zip(xyz, titles, colors)])
    arrows = VGroup(*[Arrow(a.get_right(), b.get_left(), color=TEXT, buff=.14, stroke_width=5,
                            tip_length=.23) for a, b in zip(nodes, nodes[1:])])
    exits = VGroup(label("Eukarya", -3.05, -1.28, 33, GOLD, weight=BOLD),
                   label("Bacteria", 3.43, -1.28, 33, BLUE, weight=BOLD),
                   label("Archaea", 5.58, -1.28, 33, TEAL, weight=BOLD))
    paths = VGroup(track((-1.8, 1.02), (-1.8, .55), (-3.05, -.19), (-3.05, -.92)),
                   track((5.05, .79), (5.05, .47), (3.43, -.32), (3.43, -.92), color=BLUE),
                   track((5.25, .79), (5.25, .47), (5.58, .13), (5.58, -.92), color=TEAL))
    return nodes, arrows, exits, paths


class S13Limit(SpokenScene):
    def construct(self):
        rail, tree, flower, traits = plant_pair()
        tree.shift(LEFT * .45)
        flower.shift(RIGHT * .45)
        a = gate("Seeds in cones", -3.7, -2.92)
        b = gate("Seeds inside fruits", 3.7, -2.92)
        self.add(rail, tree, flower, traits, a, b)
        self.at("scheme is simplified")
        table = filled_table()
        self.play(FadeOut(VGroup(rail, tree, flower, traits, a, b)), run_time=.48)
        self.play(*[FadeIn(item) for item in table], run_time=.56)
        self.at("especially for protists")
        nodes, arrows, exits, paths = decision_path()
        self.play(FadeOut(table), run_time=.37)
        self.play(LaggedStart(*[FadeIn(n, shift=UP * .25) for n in nodes], lag_ratio=.20), run_time=.96)
        self.at("the deepest branches")
        self.play(LaggedStart(*[GrowArrow(arrow) for arrow in arrows], lag_ratio=.35), run_time=1.42)
        self.at("strength is the method")
        self.play(Create(paths[0]), FadeIn(exits[0]), run_time=1.32)
        self.at("ask useful questions")
        self.play(LaggedStart(Create(paths[1]), Create(paths[2]), lag_ratio=.34), run_time=1.44)
        self.at("follow the evidence")
        self.play(FadeIn(exits[1]), FadeIn(exits[2]),
                  *[passing(path, color, 23) for path, color in zip(paths, (GOLD, BLUE, TEAL))],
                  run_time=1.74)
        self.at("ask traits in order")
        takeaway = caption(RULE, 35, TEXT, -3.11).set_x(0)
        self.play(Write(takeaway), run_time=1.16)
        self.at("stop where")
        empty = gate("Evidence?", 1.06, -1.79)
        stop = stop_marker((-.85, -1.79))
        self.play(FadeIn(empty, shift=UP * .13), GrowFromCenter(stop), run_time=1.65)
        self.finish()


class S14End(EndCard):
    LINE = "Ask traits in order; stop where your evidence runs out."
