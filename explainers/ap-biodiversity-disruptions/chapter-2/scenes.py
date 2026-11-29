"""Chapter 2: one carried coast and a large, word-timed mechanism stage.

Reported bars use the lesson's measurements; the genotype example uses its
explicitly invented relative-survival values. Colony coordinates and food-chain
intermediates are schematic, with no invented intermediate concentrations.
"""
from bp_style import *

ORANGE = '#F29E4C'
CX = 1.9


def label(s, x, y, size=28, color=TEXT, mono=False):
    size = max(26, size)
    if '\n' in s:
        t = Paragraph(*s.split('\n'), alignment='center', font=MONO if mono else FONT,
                      font_size=size, color=color, line_spacing=.7)
    else:
        t = (M(s, size, color) if mono else T(s, size, color))
    return t.move_to([x, y, 0])


def badge(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    b = RoundedRectangle(width=t.width+.4, height=t.height+.3,
                         corner_radius=.12, color=color, fill_color=BG,
                         fill_opacity=1, stroke_width=2).move_to(t)
    return VGroup(b, t)


def heading(s):
    return label(s, CX, 3.4, 32)


def gull():
    return VGroup(ArcBetweenPoints([-.65, 0, 0], [0, -.08, 0], angle=-.7),
                  ArcBetweenPoints([0, -.08, 0], [.65, 0, 0], angle=-.7),
                  Ellipse(width=.35, height=.15, color=TEAL, fill_opacity=.5).shift(DOWN*.08)).set_color(TEAL)


def mussel(color=ORANGE):
    return VGroup(Ellipse(width=.5, height=.72, color=color, fill_color=color, fill_opacity=.5),
                  Line([-.08, -.27, 0], [.08, .27, 0], color=BG, stroke_width=3)).rotate(-.5)


def plankton():
    return VGroup(Ellipse(width=.5, height=.3, color=GREEN, fill_color=GREEN, fill_opacity=.6),
                  Line([-.35, 0, 0], [.35, 0, 0], color=GREEN))


def predator():
    return VGroup(Polygon([-.4, 0, 0], [.2, .19, 0], [.4, 0, 0], [.2, -.19, 0],
                          color=TEAL, fill_color=TEAL, fill_opacity=.7),
                  Polygon([-.35, 0, 0], [-.6, .2, 0], [-.6, -.2, 0],
                          color=TEAL, fill_color=TEAL, fill_opacity=.7))


def crab_icon():
    body = Ellipse(width=.52, height=.32, color=TEAL, fill_color=TEAL, fill_opacity=.8)
    legs = VGroup(*[Line([side*.15, -.03, 0], [side*.42, y, 0], color=TEAL, stroke_width=3)
                    for side in (-1, 1) for y in (-.22, -.05, .12)])
    claws = VGroup(*[VMobject(color=TEAL, stroke_width=3).set_points_as_corners(
        [[side*.2, .08, 0], [side*.4, .32, 0], [side*.52, .27, 0],
         [side*.4, .32, 0], [side*.35, .44, 0]]) for side in (-1, 1)])
    eyes = VGroup(*[Dot([x, .19, 0], radius=.035, color=TEXT) for x in (-.12, .12)])
    return VGroup(legs, claws, body, eyes)


class Watershed(VGroup):
    """DDT is opt-in, so other environments cannot inherit toxin specks."""
    def __init__(self, place='Long Island', alive=True, poison=False, invaded=False, bloom=False):
        super().__init__()
        sky = RoundedRectangle(width=3.3, height=5.8, corner_radius=.2,
                               color=BLUE, fill_color=BLUE, fill_opacity=.045,
                               stroke_width=1.5).move_to([-4.8, .1, 0])
        water = Rectangle(width=3.25, height=3.05, stroke_width=0,
                          fill_color=BLUE, fill_opacity=.18).move_to([-4.8, -.8, 0])
        bed = Polygon([-6.42, -.95, 0], [-5.9, -1.4, 0], [-3.18, -1.9, 0],
                      [-3.18, -2.75, 0], [-6.42, -2.75, 0],
                      color=BLUE, fill_color=BLUE, fill_opacity=.2, stroke_width=2)
        self.clock = 0
        self.ripples = VGroup(*[Line([-6.25, y, 0], [-3.35, y, 0], color=BLUE,
                                    stroke_width=2, stroke_opacity=.4) for y in (.65, .35)])
        if alive:
            self.add_updater(lambda m, dt: setattr(m, 'clock', m.clock+dt))
            for j, line in enumerate(self.ripples):
                line.add_updater(lambda m, dt, j=j: m.set_stroke(opacity=.4+.15*np.sin(self.clock+j)))
        self.life = VGroup(*[plankton().scale(.65).move_to([x, y, 0])
                            for x, y in [(-5.8, -.2), (-4.7, -.7), (-3.7, -.35)]])
        if alive:
            for j, p in enumerate(self.life):
                home = p.get_center().copy()
                p.add_updater(lambda m, dt, j=j, home=home: m.move_to(home +
                    np.array([.1*np.sin(self.clock*.65+j), .06*np.sin(self.clock*.8+j), 0])))
        self.bird = gull().move_to([-4.7, 1.8, 0])
        if alive:
            self.bird.add_updater(lambda m, dt: m.move_to(
                [-4.7+.22*np.sin(self.clock*.6), 1.8+.05*np.sin(self.clock), 0]))
        reeds = VGroup(*[Line([x, -1.2, 0], [x+.1, -.25, 0], color=GREEN, stroke_width=3)
                         for x in (-6.25, -6.05, -5.85)])
        self.poison = VGroup(*[Dot([x, y, 0], radius=.045, color=RED)
                              for x, y in [(-5.9, -.7), (-4.8, -1.1), (-3.7, -1.4)]])
        self.add(sky, water, bed, self.ripples, reeds, self.life, self.bird,
                 label(place, -4.8, 3.35, 27), label('schematic', -4.8, -3.2, 26))
        if poison:
            self.add(self.poison)
        self.shells = VGroup(*[mussel().scale(.7).move_to([x, -1.7, 0]) for x in (-5.7, -4.85, -4)])
        if invaded:
            self.add(self.shells)
            self.life.set_opacity(.16)
        self.surface = Rectangle(width=2.8, height=.25, fill_color=GREEN, fill_opacity=.85,
                                 color=GREEN).move_to([-4.65, .58, 0])
        self.hypoxia = Rectangle(width=2.9, height=.75, stroke_width=0, fill_color=RED,
                                 fill_opacity=.3).move_to([-4.8, -1.5, 0])
        if bloom:
            self.add(self.surface, self.hypoxia)


def endpoints():
    low = VGroup(plankton().scale(1.5).move_to([-1.25, -1.85, 0]),
                 Dot([-.45, -1.85, 0], radius=.055, color=RED))
    high = VGroup(gull().scale(1.5).move_to([-1.05, 1.85, 0]),
                  RoundedRectangle(width=4.7, height=.75, corner_radius=.12,
                                   color=RED, fill_color=RED, fill_opacity=.65).move_to([3.5, 1.85, 0]))
    labs = VGroup(label('plankton: 0.04 ppm', 2.45, -1.85, 30),
                  label('ring-billed gull: 75 ppm', 2.1, 2.65, 30),
                  label('reported · Long Island survey, 1967', CX, -3.35, 26))
    return low, high, labs


def question_ddt():
    return label('How did DDT\nclimb so high?', CX, 0, 38)


def staircase():
    xs, ys = [-1.3, .8, 2.9, 5.0], [-1.2, -.2, .8, 1.8]
    steps, names, links = VGroup(), VGroup(), VGroup()
    for i, (x, y, name) in enumerate(zip(xs, ys, ['plankton', 'small prey', 'fish', 'gull'])):
        c = GREEN if i == 0 else TEAL
        box = RoundedRectangle(width=1.5, height=1., corner_radius=.1,
                               color=c, fill_color=c, fill_opacity=.12).move_to([x, y, 0])
        dots = VGroup(*[Dot([x-.5+(k%5)*.24, y-.25+(k//5)*.23, 0], radius=.045, color=RED)
                        for k in range((1, 3, 7, 12)[i])])
        steps.add(VGroup(box, dots))
        names.add(label(name, x, y-.8, 26))
        if i:
            # Endpoints are outside the actual rectangular borders, not inside them.
            links.add(Arrow([xs[i-1]+.86, ys[i-1]+.15, 0], [x-.9, y-.15, 0],
                            buff=0, color=TEXT, stroke_width=3, max_tip_length_to_length_ratio=.2))
    return steps, names, links


class S00Title(TitleCard):
    TITLE = 'Disruptions People Add'
    LESSON = 'Keystones, Invaders and Ecosystem Disruption'

    def construct(self):
        self.add(Watershed(poison=True))
        lesson = label('Keystones, Invaders\nand Ecosystem Disruption', CX, 1.5, 28)
        title = label('Disruptions\nPeople Add', CX, -.05, 46)
        rule = Line([.7, -1.5, 0], [3.1, -1.5, 0], color=GOLD, stroke_width=4)
        self.play(FadeIn(lesson), FadeIn(title), Create(rule), run_time=.55)
        self.wait(1.45)


class S01Question(SpokenScene):
    def construct(self):
        self.add(Watershed(poison=True), label('1967', -4.8, 2.6, 26))
        lo, hi, labs = endpoints()
        self.add(lo)
        self.at('Plankton held')
        self.play(FadeIn(labs[0]), run_time=.25)
        self.at('Yet')
        self.play(FadeIn(hi), FadeIn(labs[1]), FadeIn(labs[2]), run_time=.35)
        self.at('How did one poison')
        self.play(FadeIn(question_ddt()), run_time=.25)
        self.finish()


class S02Biomagnify(SpokenScene):
    def construct(self):
        self.add(Watershed(poison=True))
        store = badge('persistent + fat-soluble', CX, 3.25, RED)
        organism = RoundedRectangle(width=6.3, height=3.6, corner_radius=.7,
            color=TEAL, fill_color=TEAL, fill_opacity=.09).move_to([CX, .1, 0])
        stored = VGroup(*[Dot([CX-.8+k*.4, .1, 0], radius=.12, color=RED) for k in range(5)])
        tissue = label('organism / fatty tissue', CX, 1.25, 30, TEAL)
        ddt = label('DDT', CX, -.85, 30, RED)
        leader = Line([CX, -.55, 0], [CX, -.1, 0], color=RED, stroke_width=2)
        self.add(organism, stored, tissue, ddt, leader)
        self.at('persistent')
        self.play(FadeIn(store), run_time=.25)
        self.at('Organisms store it')
        storage = label('stored faster than removed', CX, -2.35, 28)
        self.play(FadeIn(storage), run_time=.3)
        self.at('Each consumer eats many prey')
        steps, names, links = staircase()
        self.play(FadeOut(VGroup(tissue, ddt, leader, storage)),
                  ReplacementTransform(organism, steps[0][0]),
                  ReplacementTransform(stored, steps[0][1]), FadeIn(names[0]), run_time=.3)
        for i in range(1, 4):
            prey = VGroup(*[plankton().scale(.28).move_to(
                steps[i-1].get_center()+UP*(.7+k*.2)) for k in range(3)])
            self.add(prey)
            self.play(prey.animate.move_to(steps[i].get_center()).scale(.1),
                      Create(links[i-1]), FadeIn(steps[i]), FadeIn(names[i]), run_time=.5)
            self.remove(prey)
        # Settle the calculation several seconds before the final spoken term.
        ratio = 75/.04
        readout = VGroup(label(f'computed: 75 ÷ 0.04 = {ratio:,.0f}-fold', CX, -2.65, 28, RED),
                         label('schematic steps · reported endpoints', CX, -3.15, 26),
                         label('Long Island survey, 1967', CX, -3.6, 26),
                         label('0.04 ppm', -1.3, -.38, 26, RED),
                         label('75 ppm', 5., 2.65, 26, RED))
        self.play(FadeIn(readout), run_time=.25)
        self.at('a process called')
        self.play(ReplacementTransform(store, heading('biomagnification').set_color(RED)), run_time=.25)
        self.finish()


class S03Eggshells(SpokenScene):
    def construct(self):
        self.add(Watershed(poison=True))
        self.add(badge('same chemical builds up; not more toxic', CX, 3.4, TEXT, 28))
        eggs = VGroup(Ellipse(width=.8, height=1.25, color=TEXT, stroke_width=7).move_to([-1.25, -.15, 0]),
                      Ellipse(width=.8, height=1.25, color=TEXT, stroke_width=2).move_to([.35, -.15, 0]))
        nest = Arc(radius=1.65, start_angle=PI, angle=PI, color=BLUE, stroke_width=7).stretch(.32, 1).move_to([-.45, -1., 0])
        self.add(eggs, nest, label('thick\nshell', -1.25, 1.15, 26),
                 label('thin\nshell', .45, 1.15, 26), label('schematic nest', -.45, 2.05, 26))
        self.at('a breakdown product')
        thin = label('thin, cracked\nDDE from DDT', -.25, -1.9, 26, RED)
        pointer = Line([.4, -1.35, 0], [.4, -.83, 0], color=RED, stroke_width=2)
        self.play(FadeIn(thin), Create(pointer), run_time=.25)
        self.at('until eggs cracked')
        crack = VMobject(color=RED, stroke_width=4).set_points_as_corners(
            [[.4, .3, 0], [.2, .05, 0], [.5, -.2, 0], [.3, -.65, 0]])
        self.play(Create(crack), run_time=.25)
        self.at('After most uses')
        H, bottom = 3., -1.25
        bars = VGroup(*[Rectangle(width=1., height=H*v/1000, color=GOLD,
            fill_color=GOLD, fill_opacity=.75).move_to([x, bottom+H*v/2000, 0])
            for x, v in [(2.7, 33), (5.2, 1000)]])
        base = Line([1.9, bottom, 0], [6.1, bottom, 0], color=WHITE)
        chart_labs = VGroup(label('Virginia surveyed\neagle pairs', 4.05, 2.45, 27),
            label('1977:\n33 pairs', 2.7, -1.85, 26, GOLD),
            label('2016:\n>1,000 pairs', 5.2, -1.85, 26, GOLD),
            label('most U.S. DDT banned: 1972 · nests protected', CX, -2.95, 26),
            label('reported survey counts · >1,000 is a lower bound', CX, -3.55, 26))
        # Animate the two filled bars individually from their shared baseline.
        self.add(base, chart_labs)
        self.play(*[GrowFromEdge(b, DOWN) for b in bars], run_time=.55)
        self.finish()


def habitat(x, native=False):
    box = RoundedRectangle(width=3.7, height=4.5, corner_radius=.18,
                           color=BLUE, fill_color=BLUE, fill_opacity=.06).move_to([x, .25, 0])
    natives = VGroup(*[Triangle(color=TEAL, fill_color=TEAL, fill_opacity=.7).scale(.2)
                       .move_to([x+d, -1.15, 0]) for d in (-.85, 0, .85)])
    return VGroup(box, natives, label('native range' if native else 'new habitat', x, 2.15, 28),
                  label('natives', x, -1.7, 26, TEAL))


class S04Invaders(SpokenScene):
    def construct(self):
        self.add(Watershed())
        a, b = habitat(-.2, True), habitat(4.15)
        predators = VGroup(*[predator().scale(.6).move_to([x, 1.1, 0]) for x in (-.85, .45)])
        source = mussel().scale(.8).move_to([-.2, .05, 0])
        barrier = DashedLine([1.95, -2.1, 0], [1.95, 2.7, 0], color=WHITE, dash_length=.12)
        self.add(a, b, predators, source, barrier, label('barrier', 1.95, 3.05, 26),
                 label('predators', -.2, 1.65, 26, TEAL), label('source species', -.2, -.6, 26, ORANGE))
        self.at('moving species')
        inv, other = source.copy(), source.copy()
        self.add(inv, other)
        self.play(inv.animate.move_to([3.45, .3, 0]), other.animate.move_to([5.05, .3, 0]), run_time=.7)
        self.add(label('non-native', 4.15, .95, 26, ORANGE))
        self.at('clearing land')
        tag = label('land-use change:\ntop land driver', 4.15, 3.25, 26)
        self.play(FadeIn(tag), run_time=.25)
        self.at('Not every')
        self.play(FadeOut(other), FadeIn(label('alien ≠ always invasive', CX, -2.5, 28)), run_time=.5)
        self.remove(other)
        self.at('An invasive species')
        self.play(FadeOut(tag), FadeIn(label('invasive: establishes, spreads,\nharms natives', CX, -3.25, 28, ORANGE)), run_time=.3)
        self.at('establishes')
        self.play(Indicate(inv, color=ORANGE), run_time=.3)
        self.at('spreads')
        extra = VGroup(*[mussel().scale(.75).move_to([x, y, 0])
                         for x, y in [(4.35, .3), (5.25, .3), (3.45, -.4), (4.35, -.4), (5.25, -.4)]])
        self.play(FadeIn(extra), run_time=.4)
        self.at('harms natives')
        self.play(b[1].animate.set_opacity(.2), run_time=.3)
        self.at('exploiting an enemy free niche')
        self.play(FadeIn(label('enemy-free niche', 4.15, 1.6, 26, ORANGE)), run_time=.25)
        self.at('outcompeting locals')
        self.play(FadeIn(label('outcompetes locals', 4.15, 3.25, 26, ORANGE)), run_time=.25)
        self.finish()


class S05Hudson(SpokenScene):
    def construct(self):
        coast = Watershed('Hudson River', invaded=True)
        self.add(coast, heading('Zebra mussels'), label('May 1991 → Sept 1992', CX, 2.85, 28, ORANGE))
        H, bottom = 3.1, -1.25
        outlines = VGroup(*[Rectangle(width=1.65, height=H, color=WHITE, stroke_width=2)
                             .move_to([x, bottom+H/2, 0]) for x in (0, 4)])
        bars = VGroup(*[Rectangle(width=1.65, height=H, color=c, fill_color=c, fill_opacity=.65)
                         .move_to([x, bottom+H/2, 0]) for x, c in [(0, GREEN), (4, TEAL)]])
        self.add(outlines, bars, label('100% baseline', CX, 2.25, 26),
                 label('phytoplankton', 0, -1.75, 28, GREEN), label('zooplankton', 4, -1.75, 28, TEAL),
                 label('reported changes · Hudson River survey', CX, -3.55, 26))
        self.at('In summer')
        loop = Ellipse(width=2.25, height=1.55, color=BLUE, stroke_width=3).move_to([-4.7, -.5, 0])
        bead = Dot(loop.point_from_proportion(0), radius=.08, color=BLUE)
        filtering = label('filtered estuary volume\nevery 1–4 days (summer)', CX, -2.65, 28, BLUE)
        self.play(Create(loop), FadeIn(bead), FadeIn(filtering), run_time=.35)
        self.at('they filtered')
        self.play(MoveAlongPath(bead, loop), run_time=1.6, rate_func=linear)
        self.at('Floating algae')
        targets = VGroup(*[Rectangle(width=1.65, height=H*f, color=c, fill_color=c, fill_opacity=.65)
                            .move_to([x, bottom+H*f/2, 0]) for x, c, f in [(0, GREEN, .2), (4, TEAL, .3)]])
        self.play(FadeOut(filtering), Transform(bars, targets), coast.life.animate.set_opacity(.1),
                  FadeIn(label('about\n−80%', 1.9, -.05, 28, GREEN)), FadeIn(label('−70%', 5.7, -.25, 28, TEAL)), run_time=.5)
        self.add(Line([.95, -.63, 0], [1.4, -.2, 0], color=GREEN, stroke_width=2))
        self.at('native pearly mussels')
        self.play(FadeOut(bead), FadeOut(loop),
                  FadeIn(label('native pearly mussels: appear close to vanishing', CX, -2.45, 26, TEAL)), run_time=.25)
        self.at('fish shifted', lead=1.8)
        self.play(FadeIn(label('open-water fish ↓ · near-shore sunfish ↑', CX, -3., 26, TEAL)), run_time=.25)
        self.finish()


class S06Eutrophication(SpokenScene):
    def construct(self):
        coast = Watershed('Chesapeake Bay')
        self.add(coast, heading('Eutrophication'))
        centers = [(-.9, .55), (1.9, .55), (4.7, .55), (4.7, -1.2), (1.9, -1.2)]
        texts = ['extra\nnutrients', 'algal\nbloom', 'algae die\n& sink', 'bacteria\nuse O2', 'hypoxic\nwater']
        colors = [RED, GREEN, TEXT, TEXT, RED]
        cards = VGroup(*[badge(t, x, y, c, 28) for (x, y), t, c in zip(centers, texts, colors)])
        arrows = VGroup(*[Arrow(cards[i].get_right() if i in (0, 1) else cards[i].get_bottom() if i == 2 else cards[i].get_left(),
                                cards[i+1].get_left() if i in (0, 1) else cards[i+1].get_top() if i == 2 else cards[i+1].get_right(),
                                buff=.14, color=TEXT, stroke_width=2) for i in range(4)])
        inlet = Arrow([-2.1, 2.5, 0], [-.9, 1.3, 0], color=RED, buff=0, stroke_width=5)
        self.add(cards[0], inlet)
        self.at('Fertilizer')
        sources = label('fertiliser · manure · sewage', 2.5, 2.65, 28, RED)
        runoff = Arrow([-6.15, 1., 0], [-5.1, .3, 0], buff=0, color=RED, stroke_width=5)
        self.play(FadeIn(sources), Create(runoff), run_time=.25)
        self.at('nitrogen and phosphorus')
        self.play(FadeIn(label('nitrogen + phosphorus (N & P)', 2.5, 1.95, 27, RED)), run_time=.25)
        self.at('Surface algae')
        self.play(FadeIn(coast.surface), Create(arrows[0]), FadeIn(cards[1]), run_time=.3)
        self.at('dye and sink')
        dead = VGroup(*[Dot([-5.9+i*.8, .25, 0], radius=.08, color=GREEN) for i in range(3)])
        self.add(dead)
        self.play(dead.animate.shift(DOWN*1.5), Create(arrows[1]), FadeIn(cards[2]), run_time=.45)
        self.at('Bacteria decompose')
        self.play(Create(arrows[2]), FadeIn(cards[3]), run_time=.25)
        # Bring the causal outcome in before its spoken description, leaving a reading hold.
        crab = crab_icon().move_to([-3.7, -1.3, 0])
        self.add(crab)
        self.play(FadeIn(coast.hypoxia), Create(arrows[3]), FadeIn(cards[4]),
                  FadeIn(label('hypoxic\nbottom water', -4.8, -2.25, 26, RED)),
                  FadeIn(label('summer layering\nslows O2 refill', -.75, -1.55, 26, BLUE)), run_time=.3)
        self.play(crab.animate.shift(UP*1.3),
                  FadeIn(label('reported · one Minnesota prairie experiment', CX, -2.8, 26)),
                  FadeIn(label('+10 kg N/ha/yr → 17% fewer plant species', CX, -3.4, 26)), run_time=.4)
        self.finish()


# All replicas, crosshairs and result traces derive from these shared coordinates.
COLONIES = [(-.55, .35), (.35, .5), (.55, -.4), (-.4, -.5), (0, 0), (.7, .1), (-.05, -.7)]
RESISTANT = (0, 2, 4)
DISH_X = (-.9, 2.25, 5.3)
DISH_Y = .45


def dish(x, color, selective=False, show_question=False):
    rim = Circle(radius=1.15, color=color, stroke_width=3, fill_color=color,
                 fill_opacity=.055).move_to([x, DISH_Y, 0])
    notch = Line([x, 1.6, 0], [x, 1.8, 0], color=WHITE, stroke_width=3)
    dots = VGroup(*[Dot([x+dx, DISH_Y+dy, 0], radius=.09, color=TEAL) for dx, dy in COLONIES])
    g = VGroup(rim, notch, dots)
    if show_question:
        dots.set_opacity(0)
        g.add(label('?', x, DISH_Y, 48))
    return g


def replica_world(question=False, revealed=False):
    master = dish(DISH_X[0], TEAL)
    prints = VGroup(*[dish(x, RED, True, question) for x in DISH_X[1:]])
    labs = VGroup(label('master dish', DISH_X[0], 2.15, 28, TEAL),
                  label('no drug or phage', DISH_X[0], -1.15, 26),
                  label('Print 1', DISH_X[1], 2.15, 28), label('Print 2', DISH_X[2], 2.15, 28),
                  label('streptomycin', DISH_X[1], -1.15, 26, RED), label('streptomycin', DISH_X[2], -1.15, 26, RED),
                  label('replica plating · 1952', CX, 3.4, 30),
                  label('schematic · phage: a separate run', CX, -3.5, 26),
                  label('E. coli colonies', DISH_X[0], -1.7, 26, TEAL))
    crosses = VGroup(*[VGroup(
        DashedLine([x-1, .45, 0], [x-.42, .45, 0], color=WHITE, stroke_opacity=.3, dash_length=.08),
        DashedLine([x+.42, .45, 0], [x+1, .45, 0], color=WHITE, stroke_opacity=.3, dash_length=.08),
        DashedLine([x, -.55, 0], [x, .02, 0], color=WHITE, stroke_opacity=.3, dash_length=.08),
        DashedLine([x, .88, 0], [x, 1.45, 0], color=WHITE, stroke_opacity=.3, dash_length=.08)) for x in DISH_X])
    q = badge('Predict: matching spots\nor random spots?', CX, -2.55, TEXT, 34)
    if revealed:
        for d in [master, *prints]:
            for j in RESISTANT:
                d[2][j].set_color(GOLD)
        for p in prints:
            for j, c in enumerate(p[2]):
                c.set_opacity(1 if j in RESISTANT else 0)
    return master, prints, labs, crosses, q


class S07ReplicaSetup(SpokenScene):
    def construct(self):
        self.add(Watershed('Changing conditions'))
        master, prints, labs, cross, q = replica_world()
        ask = label('Mutate on demand?\nOr variants already there?', CX, 2.45, 34)
        change = Arrow([-1.5, .9, 0], [5.3, .9, 0], color=RED, buff=0, stroke_width=4)
        cells = VGroup(*[Circle(radius=.65, color=TEAL, fill_color=TEAL, fill_opacity=.08)
                          .move_to([x, -.6, 0]) for x in (-.2, 4.)])
        options = VGroup(label('?', -.2, -.6, 44), label('?', 4., -.6, 44),
                         label('new mutation?', -.2, -1.75, 28),
                         label('variant present?', 4., -1.75, 28),
                         label('conditions change', CX, .3, 26, RED))
        opening = VGroup(ask, change, cells, options)
        self.add(opening)
        self.at('already exist', lead=-.6)
        self.play(FadeOut(opening), run_time=.3)
        self.at('Joshua and Esther', lead=.4)
        self.play(FadeIn(master), FadeIn(VGroup(labs[0], labs[1], labs[6], labs[8])), run_time=.3)
        self.at('They stamped')
        # Pad fits inside the dish and never crosses the orientation tick.
        pad = RoundedRectangle(width=1.75, height=1.75, corner_radius=.12,
            color=TEXT, fill_color=TEXT, fill_opacity=.12).move_to(master[0])
        stamp_text = label('sterile\nvelvet', 1.05, DISH_Y, 26)
        stamp_lab = VGroup(Line(pad.get_right(), stamp_text.get_left()+LEFT*.1,
                                color=TEXT, stroke_width=1.5), stamp_text)
        self.play(FadeIn(pad), FadeIn(stamp_lab), run_time=.25)
        self.at('sterile velvet')
        self.play(pad.animate.scale(.92), run_time=.2)
        self.play(pad.animate.scale(1/.92), run_time=.2)
        self.at('onto two fresh')
        self.play(FadeOut(stamp_lab), run_time=.15)
        self.remove(stamp_lab)
        self.add(prints[0][0], prints[1][0], prints[0][1], prints[1][1], *labs[2:6], labs[7])
        for p in prints:
            self.play(pad.animate.move_to(p[0].get_center()), run_time=.3)
            self.play(FadeIn(p[2]), run_time=.15)
        self.play(FadeOut(pad), run_time=.2)
        self.remove(pad)
        self.finish()


class S08ReplicaQuestion(SpokenScene):
    def construct(self):
        self.add(Watershed('Changing conditions'))
        master, prints, labs, cross, q = replica_world()
        self.add(master, prints, VGroup(*labs[:8]))
        self.at('Every colony')
        self.play(Create(cross), run_time=.4)
        self.at('If resistant mutants')
        qs = VGroup(*[label('?', x, DISH_Y, 48) for x in DISH_X[1:]])
        self.play(*[p[2].animate.set_opacity(0) for p in prints], FadeIn(qs), run_time=.35)
        self.at('predict the pattern')
        self.play(FadeIn(q), run_time=.3)
        self.at('Will survivors grow')
        self.play(Indicate(q, color=TEXT, scale_factor=1.015), run_time=.4)
        self.finish()


class S09Predict(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(Watershed('Changing conditions'))
        master, prints, labs, cross, q = replica_world(question=True)
        self.add(master, prints, VGroup(*labs[:8]), cross, q)
        remaining = ValueTracker(5.)
        ring = always_redraw(lambda: Arc(radius=.36, start_angle=PI/2,
            angle=-TAU*max(.001, remaining.get_value()/5), color=GOLD, stroke_width=5)
            .move_arc_center_to([5.95, 3.3, 0]))
        seconds = always_redraw(lambda: label(str(max(0, int(np.ceil(remaining.get_value())))), 5.95, 3.3, 26, GOLD))
        self.add(ring, seconds)
        for j, d in enumerate([master, *prints]):
            d[0].add_updater(lambda m, dt, j=j: m.set_fill(opacity=.07+.035*np.sin((5-remaining.get_value())*2+j)))
        self.play(remaining.animate.set_value(0), run_time=5, rate_func=linear)


class S10ReplicaReveal(SpokenScene):
    def construct(self):
        self.add(Watershed('Changing conditions'))
        master, prints, labs, cross, q = replica_world(question=True)
        source = label('schematic: colony count not historical\nmethod: Lederberg & Lederberg, 1952', CX, -3.3, 26)
        self.add(master, prints, VGroup(*labs[:7]), cross, q)
        self.at('at matching spots')
        self.play(*[FadeOut(p[3]) for p in prints], FadeOut(q), run_time=.25)
        self.add(source)
        for p in prints:
            for j in RESISTANT:
                p[2][j].set_color(GOLD).set_opacity(1)
        self.play(*[FadeIn(p[2][j]) for p in prints for j in RESISTANT], run_time=.35)
        self.at('Sampling those exact coordinates')
        traces = VGroup(*[DashedLine(p[2][j].get_center(), master[2][j].get_center(), color=GOLD,
                                     stroke_width=2, dash_length=.1) for p in prints for j in RESISTANT])
        self.play(Create(traces), run_time=.6)
        self.at('untouched master dish')
        self.play(*[master[2][j].animate.set_color(GOLD).scale(1.2) for j in RESISTANT], run_time=.35)
        self.at('yielded resistant cultures')
        self.play(FadeOut(traces), FadeIn(label('preexisting resistant colonies', CX, -1.7, 28, GOLD)), run_time=.35)
        self.at('Mutations are not directed')
        takeaway = badge('mutations are undirected', CX, -2.4, GOLD, 28)
        self.play(FadeIn(takeaway), run_time=.3)
        self.at('Selection acts only')
        self.play(Transform(takeaway, badge('variation comes first', CX, -2.4, GOLD, 30)), run_time=.3)
        self.finish()


# Relative survival in the lesson's explicitly invented teaching example.
SURVIVAL_COMMON = (.84, 1., .20)
SURVIVAL_ABSENT = (1., .98, .20)
GENOTYPE_X = (-.7, 2., 4.7)
GENOTYPE_BASE = -.65
GENOTYPE_H = 2.65


def genotype_bars(values):
    return VGroup(*[Rectangle(width=1.65, height=GENOTYPE_H*v, color=c,
                              fill_color=c, fill_opacity=.45).move_to([x, GENOTYPE_BASE+GENOTYPE_H*v/2, 0])
                    for x, c, v in zip(GENOTYPE_X, [TEAL, GOLD, RED], values)])


class S11Heterozygote(SpokenScene):
    def construct(self):
        self.add(Watershed('Local environment'))
        bars = genotype_bars(SURVIVAL_COMMON)
        names = VGroup(*[label(t, x, -1.05, 34, c) for x, t, c in zip(GENOTYPE_X, ['AA', 'AS', 'SS'], [TEAL, GOLD, RED])])
        base = Line([-1.85, GENOTYPE_BASE, 0], [5.85, GENOTYPE_BASE, 0], color=WHITE)
        ranks = VGroup(label('lower', -.7, .65, 28, TEAL), label('highest', 2., .65, 28, GOLD),
                       label('low survival', 4.7, .3, 26, RED))
        header = heading('Local conditions matter')
        note = label('schematic relative survival\ninvented lesson values', CX, 2.7, 26)
        self.add(bars, names, base, ranks, header, note)
        shield = Polygon([1.5, 1.65, 0], [2.5, 1.65, 0], [2.45, 1.15, 0], [2., .95, 0], [1.55, 1.15, 0],
                         color=GOLD, fill_color=GOLD, fill_opacity=.1, stroke_width=3)
        common = label('heterozygote advantage: both alleles kept', CX, -1.8, 28, GOLD)
        self.at('Where severe malaria')
        self.play(Transform(header, heading('malaria common')), FadeIn(common), run_time=.3)
        self.at('heterozygotes avoid')
        self.play(Create(shield), run_time=.3)
        self.at('gain strong malaria protection')
        stats = label('reported · two Kenyan coast cohorts\nAS associated with malaria protection:\n~50% mild · 75% admission · almost 90% severe', CX, -2.95, 26)
        self.play(FadeIn(stats), run_time=.3)
        self.at('Selection therefore keeps')
        self.play(Transform(note, label('schematic · invented survival values\nnot one dominant allele winning', CX, 2.7, 26)), run_time=.25)
        self.at('Without malaria', lead=.6)
        self.play(Transform(header, heading('malaria absent')), Transform(bars, genotype_bars(SURVIVAL_ABSENT)),
                  Transform(ranks[0], label('highest', -.7, .65, 28, TEAL)),
                  Transform(ranks[1], label('lower', 2., .65, 28, GOLD)),
                  Transform(note, label('schematic relative survival\ninvented lesson values', CX, 2.7, 26)),
                  FadeOut(stats), FadeOut(shield), Transform(common, label('S selected against', CX, -1.8, 32)), run_time=.45)
        self.finish()


class S12Earth(SpokenScene):
    def construct(self):
        world = Watershed(alive=False)
        # Dim the illustration; keep its identifying labels fully readable.
        for part in world.submobjects[:-2]:
            for m in part.family_members_with_points():
                m.set_fill(opacity=m.get_fill_opacity()*.25)
                m.set_stroke(opacity=m.get_stroke_opacity()*.25)
        self.add(world, heading('Biogeography: Earth & weather'))
        xs = [-.85, 1.95, 4.75]
        panels = VGroup(*[RoundedRectangle(width=2.65, height=6., corner_radius=.15, color=BLUE,
                           fill_color=BLUE, fill_opacity=.05).move_to([x, -.3, 0]) for x in xs])
        continents = VGroup(Polygon([-.6, -.6, 0], [-.8, .4, 0], [-.2, .8, 0], [.1, .2, 0], [-.1, -.5, 0],
                                    color=BLUE, fill_color=BLUE, fill_opacity=.5),
                            Polygon([.15, -.5, 0], [.1, .3, 0], [.5, .6, 0], [.85, -.1, 0], [.6, -.65, 0],
                                    color=BLUE, fill_color=BLUE, fill_opacity=.5)).move_to([xs[0], .1, 0])
        ground = Arc(radius=1., start_angle=.3, angle=PI-.6, color=BLUE, stroke_width=5).move_to([xs[1], -.75, 0])
        meteor = Dot([xs[1]-.65, .9, 0], radius=.14, color=RED)
        path = DashedLine(meteor.get_center()+DOWN*.2, [xs[1], -.45, 0], color=RED, dash_length=.1)
        H, bottom, bx = 2.1, -.8, 4.45
        outline = Rectangle(width=.75, height=H, color=WHITE, stroke_width=2).move_to([bx, bottom+H/2, 0])
        bar = Rectangle(width=.75, height=H*.2, color=GREEN, fill_color=GREEN, fill_opacity=.75).move_to([bx, bottom+H*.1, 0])
        percent = label('20%', xs[2], -1.35, 28, GREEN)
        self.add(panels, continents, ground, meteor, path, outline, bar, percent,
                 label('100%', 5.5, 1.3, 26), label('0%', 5.5, -.8, 26),
                 label('small seeds', xs[2], 2.15, 26),
                 label('reported · small seeds as share of total seed biomass', CX, -3.55, 26))
        self.at('Drifting continents')
        self.add(label('continental\ndrift', xs[0], 2.05, 28), label('millions\nof years', xs[0], -2.4, 26))
        self.play(continents[0].animate.shift(LEFT*.2), continents[1].animate.shift(RIGHT*.2), run_time=1.2)
        self.at('An ancient meteor')
        self.add(label('Chicxulub', xs[1], 2.15, 27), label('~66 Myr ago', xs[1], -2.8, 26))
        self.play(meteor.animate.move_to([xs[1], -.5, 0]), run_time=.6)
        dust = Ellipse(width=2.05, height=.35, color=RED, fill_color=RED, fill_opacity=.3).move_to([xs[1], .4, 0])
        self.play(FadeOut(meteor), FadeOut(path), FadeIn(dust),
                  FadeIn(label('impact & dust\nmass extinction', xs[1], -1.65, 26)), run_time=.2)
        self.at('while', lead=.3)
        self.add(label('1982–83\nEl Niño', xs[2], -2.25, 26), label('Daphne Major', xs[2], -3., 26))
        target = Rectangle(width=.75, height=H*.8, color=GREEN, fill_color=GREEN, fill_opacity=.75).move_to([bx, bottom+H*.4, 0])
        self.play(Transform(bar, target), Transform(percent, label('20% → >80%', xs[2], -1.35, 26, GREEN)), run_time=.45)
        self.finish()


class S13Idea(SpokenScene):
    def construct(self):
        coast = Watershed('Human disruptions')
        coast.life.set_opacity(.15)
        coast.poison.arrange(RIGHT, buff=.12).move_to([-5.7, 1., 0])
        coast.shells.move_to([-4.8, -.45, 0])
        self.add(coast)
        tags = VGroup(label('DDT', -4.5, 1., 28, RED), label('invaders', -4.8, .15, 28, ORANGE),
                      label('hypoxia', -4.8, -2.3, 28, RED))
        # A visual recap fills the stage until selection is actually named.
        toxin = VGroup(plankton().scale(1.3).move_to([-.9, 2., 0]),
                       Arrow([-.15, 2., 0], [1.4, 2., 0], color=RED, buff=.1),
                       gull().move_to([2.2, 2., 0]), label('DDT builds up', 4.6, 2., 28, RED))
        invaders = VGroup(*[mussel().move_to([x, 0, 0]) for x in (-.8, .1, 1.)],
                          label('invaders spread', 4., 0, 28, ORANGE))
        nutrients = VGroup(Arrow([-.8, -1.5, 0], [1., -2.3, 0], color=RED, buff=.05),
                           label('oxygen falls', 4., -2., 28, RED))
        recap = VGroup(toxin, invaders, nutrients)
        self.add(toxin, coast.poison, tags[0])
        self.at('invasive species')
        self.play(FadeIn(invaders), FadeIn(coast.shells), FadeIn(tags[1]), run_time=.3)
        self.at('nutrient floods')
        self.play(FadeIn(nutrients), FadeIn(coast.hypoxia), FadeIn(tags[2]), run_time=.3)
        self.at('Yet natural selection')
        self.play(FadeOut(recap), run_time=.25)
        master = dish(CX, TEAL).scale(1.5).move_to([CX, .15, 0])
        self.add(heading('Selection cannot invent on demand'),
                 label('untouched master dish', CX, 2.6, 28, TEAL))
        self.play(FadeIn(master), run_time=.3)
        self.at('A population copes only', lead=.4)
        self.play(*[master[2][j].animate.set_color(GOLD) for j in RESISTANT],
                  FadeIn(label('selection sorts\npreexisting variation', CX, -2.55, 36)),
                  FadeIn(label('schematic', CX, -3.5, 26)), run_time=.35)
        self.finish()


class S14End(EndCard):
    LINE = 'People can change ecosystems fast;\nselection acts only on variation already there.'

    def construct(self):
        mascot = hex_mascot(1.6).move_to([0, 1.55, 0])
        line = Paragraph(*self.LINE.split('\n'), alignment='center', font=TITLE_FONT,
                         font_size=36, color=TEXT, line_spacing=.8).move_to([0, -.45, 0])
        host = label(SITE_HOST, 0, -1.9, 28, TEXT)
        self.play(FadeIn(mascot), FadeIn(line), FadeIn(host), run_time=.4)
        shoulder = mascot.arm.get_start()
        self.play(Rotate(mascot.arm, angle=-.5, about_point=shoulder), rate_func=there_and_back, run_time=.6)
        self.finish()
