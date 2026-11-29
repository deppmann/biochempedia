"""Plus, Minus, Zero — carried schematic habitats and word-timed evidence.

The label/stamp/Plot helpers follow ap-chi-square/scenes.py. Isle Royale
polylines connect ONLY the supplied NPS observations; no interpolated samples
or fitted predator-prey model are used. Axis limits are computed from counts.
Shared concept colours are the immutable map in ../CHAPTERS.md.
"""
from math import ceil
from bp_style import *

# PURPLE is Manim's shared PURPLE, also used by chapter 1.
ORANGE = "#F29E4C"
WHITE = "#FFFFFF"
LX, RX = -3.9, 2.75
COUNTS = ((1980, 50, 664), (1995, 16, 2400), (1997, 24, 500),
          (1998, 14, 700), (2010, 19, 510), (2016, 2, 1300),
          (2017, 2, 1600), (2019, 15, 2060), (2024, 30, 840),
          (2026, 37, 524))


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, max(26, size), color) if mono else T(s, max(26, size), color)).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width+.45, height=t.height+.34,
                         corner_radius=.12, stroke_color=color, stroke_width=2,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


def sign(s, x, y, r=.4):
    c = {"+": GREEN, "−": RED, "0": GREY}[s]
    return VGroup(Circle(r, color=c, fill_color=BG, fill_opacity=1, stroke_width=2),
                  T(s, 38 if r >= .4 else 28, c)).move_to([x, y, 0])


def key():
    return VGroup(*[sign(s, 4.55+i*.7, 3.35, .27)
                    for i, s in enumerate(("+", "−", "0"))])


def divider():
    return Line([-1.05, -3.3, 0], [-1.05, 3.2, 0], color=TEXT,
                stroke_width=1, stroke_opacity=.17)


def fir(x=0, y=0, h=3.7, w=2.5):
    g = VGroup(Line([0, -h/2, 0], [0, h/2, 0], color=GREEN, stroke_width=7))
    for j in range(3):
        top = h/2-j*h*.20
        bot = top-h*.50
        ww = w*(.45+j*.25)
        g.add(Polygon([-ww/2, bot, 0], [0, top, 0], [ww/2, bot, 0],
                      color=GREEN, fill_color=GREEN, fill_opacity=.24, stroke_width=2))
    return g.move_to([x, y, 0])


def animal(name, color, x, y, width=2.0):
    body = RoundedRectangle(width=width, height=.75, corner_radius=.25,
                            color=color, fill_color=color, fill_opacity=.17)
    legs = VGroup(*[Line([a, -.36, 0], [a, -.65, 0], color=color, stroke_width=4)
                    for a in (-width*.3, width*.3)])
    return VGroup(body, legs, T(name, 28, color).move_to(body)).move_to([x, y, 0])


def forest(motion=False):
    ground = Rectangle(width=5.1, height=.35, stroke_width=0,
                       fill_color=GREEN, fill_opacity=.08).move_to([LX, -2.55, 0])
    ridge = Line([-6.45, -2.35, 0], [-1.35, -2.35, 0], color=TEXT, stroke_opacity=.4)
    trees = VGroup(fir(-5.55, .85, 2.1, 1.55), fir(-2.5, .85, 2.1, 1.8))
    wolf = animal("wolves", PURPLE, -5.1, -1.35, 2.0)
    moose = animal("moose", BLUE, -2.65, -1.35, 2.1)
    names = VGroup(label("balsam fir", LX, 1.5, 28, GREEN),
                   Line([-2.95, 1.5, 0], [-2.7, 1.35, 0], color=GREEN, stroke_width=2),
                   label("schematic", LX, -3.2, 26))
    g = VGroup(ground, ridge, trees, wolf, moose, names)
    if motion:
        snow = VGroup()
        for i in range(9):
            d = Dot([-6.25+(i*1.63)%4.7, 2.4-(i*.71)%4.6, 0],
                    radius=.022, color=TEXT).set_opacity(.4)
            def drift(m, dt):
                m.shift(DOWN*dt*.12+RIGHT*dt*.025)
                if m.get_y() < -2.35:
                    m.shift(UP*4.7)
                if m.get_x() > -1.5:
                    m.shift(LEFT*4.7)
            d.add_updater(drift)
            snow.add(d)
        # Atmospheric marks intentionally pass behind the schematic drawing.
        snow.layout_ok = "covered"
        g.add(snow)
    return g


def forest_title():
    pin = VGroup(Circle(.12, color=GOLD),
                 Line([-.08, -.09, 0], [0, -.25, 0], color=GOLD),
                 Line([.08, -.09, 0], [0, -.25, 0], color=GOLD)).move_to([-5.8, 2.9, 0])
    return VGroup(pin, label("Isle Royale", -3.7, 3.0, 34),
                  label("Lake Superior", -3.7, 2.48, 26))


def opening_question(small=False):
    return label("Why haven't wolves\neaten every moose?", RX,
                 2.65 if small else .55, 28 if small else 38)


class Plot:
    """Reference film's explicit affine data-to-scene mapping."""
    def __init__(self, box, xr, yr, xticks=(), yticks=()):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr
        self.parts = VGroup(
            Line(self.pt(xr[0], yr[0]), self.pt(xr[1], yr[0]), color=GREY, stroke_width=2),
            Line(self.pt(xr[0], yr[0]), self.pt(xr[0], yr[1]), color=GREY, stroke_width=2))
        for v, s in xticks:
            p = self.pt(v, yr[0])
            self.parts.add(Line(p, p+DOWN*.1, color=GREY),
                           T(s, 26).next_to(p, DOWN, buff=.24))
        for v, s in yticks:
            p = self.pt(xr[0], v)
            self.parts.add(Line(p, p+LEFT*.1, color=GREY),
                           T(s, 26).next_to(p, LEFT, buff=.13))

    def pt(self, x, y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0), 0.])


class RoyalePlot:
    def __init__(self):
        xr = (min(r[0] for r in COUNTS), max(r[0] for r in COUNTS))
        self.ps, self.axes = [], VGroup()
        for k, (lo, hi, name, color, step) in enumerate(
                ((.55, 2.9, "wolves", PURPLE, 5),
                 (-2.7, -.35, "moose (estimated)", BLUE, 100)), 1):
            ymax = ceil(max(r[k] for r in COUNTS)*1.08/step)*step
            p = Plot((.15, 6.15, lo, hi), xr, (0, ymax),
                     xticks=[(v, str(v)) for v in (1980, 2000, 2026)] if k == 2 else (),
                     yticks=[(0, "0"), (ymax, f"{ymax:,}")])
            self.ps.append(p)
            self.axes.add(p.parts, label(name, 2.2, hi+.32, 28, color))
        self.axes.add(label("computed · NPS winter counts", 3, -3.5, 26))

    def series(self, start=0, stop=6):
        out = VGroup()
        for k, (p, c) in enumerate(zip(self.ps, (PURPLE, BLUE)), 1):
            pts = [p.pt(r[0], r[k]) for r in COUNTS[start:stop]]
            # No intermediate years are invented. The early-1980s disease
            # crash is a separately labelled, undated event, not a fitted trace.
            trace_pts = pts[1:] if k == 1 and start == 0 else pts
            line = VMobject(color=c, stroke_width=3).set_points_as_corners(trace_pts)
            out.add(VGroup(line, *[Dot(q, radius=.055, color=c) for q in pts]))
        return out

    def marker(self, year):
        return VGroup(*[DashedLine(p.pt(year, p.yr[0]), p.pt(year, p.yr[1]),
                                  color=GOLD, dash_length=.09, stroke_width=2)
                        for p in self.ps])


def frond(x, h):
    # Schematic kelp silhouette, not a quantitative biological curve.
    y = -2.3
    return Polygon([x-.12, y, 0], [x-.32, y+h*.4, 0], [x-.12, y+h*.7, 0],
                   [x+.05, y+h, 0], [x+.26, y+h*.68, 0], [x+.1, y+h*.35, 0],
                   [x+.15, y, 0], color=GREEN, fill_color=GREEN, fill_opacity=.35,
                   stroke_width=2)


def urchin(x, y):
    g = VGroup(Circle(.14, color=BLUE, fill_color=BLUE, fill_opacity=.6))
    for a in np.linspace(0, TAU, 8, endpoint=False):
        v = np.array([np.cos(a), np.sin(a), 0])
        g.add(Line(v*.13, v*.25, color=BLUE, stroke_width=2))
    return g.move_to([x, y, 0])


def ocean(barren=False, no_otters=False, motion=False):
    water = Rectangle(width=5.1, height=4.6, stroke_width=0,
                      fill_color=BLUE, fill_opacity=.055).move_to([LX, 0, 0])
    surface = Line([-6.45, 2.3, 0], [-1.35, 2.3, 0], color=BLUE, stroke_width=2)
    bottom = Line([-6.45, -2.3, 0], [-1.35, -2.3, 0], color=TEXT, stroke_width=3)
    kelp = VGroup(*[frond(x, .35 if barren else h)
                   for x, h in zip((-5.9, -4.7, -3.45, -1.95), (2.8, 2.5, 2.7, 2.65))])
    us = VGroup(*[urchin(x, -2.03) for x in
                 ((-6.1, -5.25, -4.35, -3.5, -2.65, -1.6) if barren else (-5.2, -2.65))])
    otter = (stamp("no otters", LX, 1.8, PURPLE, 28) if no_otters
             else animal("sea otters", PURPLE, LX, 1.65, 2.7))
    if no_otters:
        otter[0] = DashedVMobject(otter[0], num_dashes=25)
    names = VGroup(label("sea urchins", LX, -2.8, 28, BLUE),
                   label("kelp", -5.7, -1.35 if barren else .85, 28, GREEN),
                   Line([-5.7, -1.62 if barren else .57, 0], [-5.85, -1.95 if barren else .1, 0], color=GREEN),
                   label("schematic · North Pacific", LX, -3.35, 22))
    g = VGroup(water, surface, bottom, kelp, us, otter, names)
    if motion:
        for k in kelp:
            base, anchor = k.copy(), k.get_bottom()
            k.clock = 0
            def sway(m, dt, base=base, anchor=anchor):
                m.clock += dt
                m.become(base.copy().rotate(.035*np.sin(m.clock*.9), about_point=anchor))
            k.add_updater(sway)
        surface.time = 0
        def shimmer(m, dt):
            m.time += dt
            m.set_stroke(opacity=.7+.25*np.sin(m.time*.8))
        surface.clear_updaters().add_updater(shimmer)
    return g


def predict_panel():
    gauges = VGroup(label("urchins", 1.35, 1.65, 32, BLUE),
                    label("kelp", 4.35, 1.65, 32, GREEN),
                    label("?", 1.35, .65, 72, GOLD), label("?", 4.35, .65, 72, GOLD))
    q = label("Predict: otters vanish.\nWhat happens to\nurchins and kelp?", RX, -1.55, 34)
    return VGroup(gauges, q)


def predict_frame():
    return VGroup(divider(), key(), ocean(no_otters=True, motion=True), predict_panel())


def roots():
    soil = Rectangle(width=5.1, height=3.5, stroke_width=0,
                     fill_color=GOLD, fill_opacity=.06).move_to([LX, -.8, 0])
    plant = VGroup(Line([-4.8, -.3, 0], [-4.8, 1.9, 0], color=GREEN, stroke_width=8),
                   Ellipse(width=.95, height=.4, color=GREEN, fill_opacity=.35)
                   .rotate(.45).move_to([-5.2, 1.1, 0]),
                   Ellipse(width=.95, height=.4, color=GREEN, fill_opacity=.35)
                   .rotate(-.45).move_to([-4.4, 1.85, 0]))
    for leaf in plant[1:]:
        leaf.clock, leaf.last_angle = 0, 0
        def breathe(m, dt):
            m.clock += dt
            angle = .025*np.sin(m.clock*.8)
            m.rotate(angle-m.last_angle)
            m.last_angle = angle
        leaf.add_updater(breathe)
    for dx in (-.75, -.3, .4, .8):
        plant.add(Line([-4.8, -.2, 0], [-4.8+dx, -1.4, 0], color=GREEN, stroke_width=3))
    fungus = VGroup(*[Line([-2.5, -.55, 0], [-2.5+dx, -1.7, 0],
                          color=TEXT, stroke_width=3) for dx in (-.6, 0, .6)])
    fungus.add(Line([-4.4, -1.4, 0], [-3.65, -1.65, 0], color=TEXT, stroke_width=3),
               Line([-3.65, -1.65, 0], [-2.5, -.55, 0], color=TEXT, stroke_width=3))
    g = VGroup(soil, plant, fungus, label("plant", -5.05, 2.6, 28, GREEN),
               label("root fungi", -2.45, -2.3, 28), label("schematic", LX, -3.2, 22))
    return g


def spruce_world():
    tree = fir(LX, -.1, 5.0, 4.5)
    tree.clock = 0
    tree.last_sway = 0
    def sway(m, dt):
        m.clock += dt
        offset = .025*np.sin(m.clock*.8)
        m.shift(RIGHT*(offset-m.last_sway))
        m.last_sway = offset
    tree.add_updater(sway)
    return VGroup(tree, label("spruce · schematic", LX, -3.5, 26))


def zones():
    # Five distinct illustrated foraging zones; not measured areas or abundance.
    specs = ((-3.9, 1.85, .9, .7, GOLD), (-3.75, .15, 2.25, .75, TEAL),
             (-5.0, -.55, .8, .85, WHITE), (-2.65, -.8, .75, 1, WHITE),
             (-3.95, -1.65, 1.2, .55, WHITE))
    return VGroup(*[Ellipse(width=w, height=h, color=c, fill_color=c,
                            fill_opacity=.22 if c != WHITE else .03, stroke_width=3)
                    .move_to([x, y, 0]) for x, y, w, h, c in specs])


def enclosure(x, spider=False, sealed=False, fear=False):
    box = RoundedRectangle(width=1.55, height=4.0, corner_radius=.08,
                           color=TEXT, stroke_width=1.5).move_to([x, .05, 0])
    plants = VGroup()
    for dx in (-.43, -.2):
        h = 1.25 if fear else .62
        plants.add(Line([x+dx, -1.7, 0], [x+dx, -1.7+h, 0], color=GREEN, stroke_width=6))
        if not fear:
            plants.add(Line([x+dx-.09, -1.3, 0], [x+dx+.08, -1.2, 0], color=BG, stroke_width=5))
    for dx in (.23, .48):
        stem = Line([x+dx, -1.7, 0], [x+dx, -.6, 0], color=YELLOW, stroke_width=3)
        leaf = Ellipse(width=.28, height=.6, color=YELLOW, fill_color=YELLOW,
                       fill_opacity=.4).move_to([x+dx, -.9, 0])
        plants.add(stem, leaf)
        if fear:
            plants.add(Circle(.07, color=BG, fill_color=BG, fill_opacity=1,
                              stroke_width=0).move_to([x+dx+.05, -.82, 0]))
    hopper_x = x+.32 if fear else x-.3
    hopper = VGroup(Ellipse(width=.46, height=.22, color=BLUE, fill_opacity=.6),
                     Line([-.2, -.1, 0], [-.33, -.28, 0], color=BLUE),
                     Line([.1, -.1, 0], [.26, -.28, 0], color=BLUE)).move_to([hopper_x, -.38, 0])
    hopper.clock, hopper.last_bob = 0, 0
    def bob(m, dt):
        m.clock += dt
        offset = .025*np.sin(m.clock*1.2)
        m.shift(UP*(offset-m.last_bob))
        m.last_bob = offset
    hopper.add_updater(bob)
    sp = VGroup()
    if spider:
        sp.add(Ellipse(width=.42, height=.5, color=PURPLE, fill_color=PURPLE, fill_opacity=.5))
        for dy in (-.16, .02, .18):
            for side in (-1, 1):
                sp.add(Line([side*.15, dy, 0], [side*.45, dy-.13, 0], color=PURPLE, stroke_width=2))
        if sealed:
            sp.add(Line([-.18, -.27, 0], [.18, -.27, 0], color=GOLD, stroke_width=6))
        sp.move_to([x, .85, 0])
    title = "glued-jaw\nspiders" if sealed else ("hunting\nspiders" if spider else "no\nspiders")
    return VGroup(box, plants, hopper, sp, label(title, x, 2.7, 26))


class S00Title(TitleCard):
    TITLE = "Plus, Minus, Zero"
    LESSON = "Communities: Interactions and Diversity"

    def construct(self):
        self.add(divider(), forest(motion=True), forest_title())
        self.add(label(self.TITLE, RX, .4, 44),
                 label("Communities:\nInteractions and Diversity", RX, 1.9, 28),
                 Line([1.5, -.3, 0], [4, -.3, 0], color=GOLD, stroke_width=4))
        self.wait(2)


class S01Question(SpokenScene):
    def construct(self):
        f = forest(motion=True)
        intro = VGroup(label("Wolves · moose · balsam fir", RX, 1.9, 30),
                       animal("wolves", PURPLE, 1.1, .4),
                       animal("moose", BLUE, 4.45, .4),
                       Arrow([2.25, .55, 0], [3.25, .55, 0], color=TEXT, buff=0),
                       label("One island · decades together", RX, -1.3, 28))
        self.add(divider(), f, forest_title(), intro)
        self.at("Wolves hunt moose")
        self.play(f[3].animate.shift(RIGHT*.10), run_time=.5)
        self.at("They have shared")
        self.play(Indicate(f[4], color=BLUE, scale_factor=1.04),
                  Indicate(f[2], color=GREEN, scale_factor=1.02), run_time=.7)
        self.at("Why haven't", lead=0)
        self.play(FadeOut(intro[1:4]), run_time=.15)
        self.play(FadeIn(opening_question()), run_time=.2)
        self.play(FadeOut(intro[0]), FadeOut(intro[4]), run_time=.15)
        self.finish()


class S02SignsIntro(SpokenScene):
    def construct(self):
        self.add(divider(), forest(motion=True), forest_title(), opening_question(True))
        badges = VGroup(*[sign(s, x, .65, .55) for s, x in zip(("+", "−", "0"), (.3, 2.75, 5.2))])
        self.at("score what species do")
        self.play(LaggedStart(*[FadeIn(b) for b in badges], lag_ratio=.2), run_time=.8)
        flow = VGroup(*[Arrow([a, .65, 0], [b, .65, 0], buff=0, color=TEXT,
                              stroke_width=2, stroke_opacity=.3)
                        for a, b in ((.9, 2.1), (3.4, 4.55))])
        flow.set_z_index(-1)
        flow.clock = 0
        def pulse(m, dt):
            m.clock += dt
            m.set_stroke(opacity=.3+.12*np.sin(m.clock*2))
        flow.add_updater(pulse)
        self.at("Every interaction controls")
        self.play(FadeIn(flow), FadeIn(label("energy & matter", RX, -1.25, 30)), run_time=.4)
        self.at("Ecologists score")
        self.play(FadeIn(label("average net effect", RX, -2.1, 30)),
                  FadeIn(label("survival · growth · reproduction", RX, -2.9, 26)),
                  FadeIn(label("benefit", .3, -.45, 28, GREEN)),
                  FadeIn(label("harm", 2.75, -.45, 28, RED)),
                  FadeIn(label("no net\nchange", 5.2, -.6, 28, TEXT)), run_time=.4)
        self.finish()


class S03SignsTable(SpokenScene):
    def construct(self):
        self.add(divider(), forest(motion=True), forest_title(), label("average net effects", RX, 3.2, 30))
        rows = (("−", "−", "Competition", "shared resource"),
                ("+", "−", "Predation", "kills prey"),
                ("+", "−", "Parasitism", "living host"),
                ("+", "+", "Mutualism", "both gain"),
                ("+", "0", "Commensalism", "no net change"))
        def row(i):
            a, b, name, note = rows[i]
            y = 2.25-i*1.15
            return VGroup(sign(a, -.35, y, .3), sign(b, .4, y, .3),
                          label(name, 2.45, y+.15, 30), label(note, 2.45, y-.33, 26))
        self.add(row(0)[:2])
        self.at("that is competition")
        self.play(FadeIn(row(0)[2:]), run_time=.25)
        self.at("In predation and parasitism")
        self.play(FadeIn(row(1)), FadeIn(row(2)), run_time=.4)
        self.at("Mutualism helps both")
        self.play(FadeIn(row(3)), run_time=.3)
        self.at("Commensalism helps one")
        bracket = VGroup(Line([4.3, .55, 0], [4.3, -2.85, 0], color=WHITE),
                         Line([4.05, .55, 0], [4.3, .55, 0], color=WHITE),
                         Line([4.05, -2.85, 0], [4.3, -2.85, 0], color=WHITE),
                         label("symbiosis:\nclose,\nlong-term", 5.55, -1.15, 26))
        self.play(FadeIn(row(4)), FadeIn(bracket), run_time=.4)
        self.finish()


class S04SignsShift(SpokenScene):
    def construct(self):
        root = roots()
        self.add(divider(), root, label("Signs can shift\nwith conditions", RX, 1.9, 36),
                 label("plant ↔ fungus", RX, .8, 30))
        trade = VGroup(Arrow([-2.9, .8, 0], [-4.2, .8, 0], color=TEXT, buff=0),
                       label("minerals", -3.55, 1.17, 26),
                       Arrow([-4.2, .15, 0], [-2.9, .15, 0], color=TEXT, buff=0),
                       label("carbon", -3.55, -.25, 26))
        soil = stamp("poor soil", RX, -.05, size=32)
        self.at("Root fungi trade minerals")
        self.play(FadeIn(trade), FadeIn(soil), run_time=.4)
        a, b = sign("+", 1.5, -1.3, .5), sign("+", 4.0, -1.3, .5)
        self.at("plus plus")
        self.play(FadeIn(a), FadeIn(b), FadeIn(label("plant", 1.5, -2.1, 28)),
                  FadeIn(label("fungus", 4, -2.1, 28)), run_time=.3)
        self.at("In rich soil")
        self.play(Transform(soil, stamp("rich soil", RX, -.05, size=32)),
                  root[0].animate.set_fill(opacity=.16), run_time=.4)
        self.at("that carbon cost")
        self.play(ReplacementTransform(a, sign("−", 1.5, -1.3, .5)),
                  FadeIn(label("may flip to − / +", RX, -2.95, 28, GOLD)), FadeIn(key()), run_time=.4)
        self.finish()


class S05IsleRoyale(SpokenScene):
    def construct(self):
        f, p = forest(motion=True), RoyalePlot()
        self.add(divider(), f, forest_title(), key(), p.axes,
                 sign("+", -5.15, -.45, .27), sign("−", -2.65, -.45, .27))
        lines = p.series()
        self.at("National Park Service winter counts")
        self.play(Create(lines[0]), run_time=1.1)
        self.play(Create(lines[1]), run_time=1.1)
        # The highlighted interval lives INSIDE its plot, away from the baseline.
        lag = VGroup(label("lag: 1995 → 1997", 4.15, 2.65, 26, GOLD),
                     label("1997 wolf rise", 4.35, 1.95, 26, GOLD),
                     label("1995 moose peak", 4.25, -1.05, 26, GOLD),
                     Line(p.ps[0].pt(1997, 24), [3.05, 1.95, 0], color=GOLD, stroke_width=1.5),
                     Line(p.ps[1].pt(1995, 2400), [2.75, -1.05, 0], color=GOLD, stroke_width=1.5),
                     Line([6.05, -1.05, 0], [6.6, -1.05, 0], color=GOLD, stroke_width=2),
                     Line([6.6, -1.05, 0], [6.6, 1.95, 0], color=GOLD, stroke_width=2),
                     Arrow([6.6, 1.95, 0], [5.95, 1.95, 0], color=GOLD, buff=0, stroke_width=2))
        self.at("with lags")
        self.play(FadeIn(lag), run_time=.3)
        guide = VGroup(DashedLine(p.ps[1].pt(1980, 0), p.ps[1].pt(2026, 0),
                                  color=GOLD, dash_length=.12, stroke_width=2),
                       label("zero floor", 4.85, -2.36, 26, GOLD))
        self.at("Moose never neared zero")
        self.play(FadeIn(guide), run_time=.3)
        self.finish()


class S06IsleRoyaleMessy(SpokenScene):
    def construct(self):
        p = RoyalePlot()
        f = VGroup(fir(-5.65, 2.15, 1.4, 1.25), fir(-2.3, 2.15, 1.4, 1.25),
                   animal("wolves", PURPLE, -5.15, .85, 1.9),
                   animal("moose", BLUE, -2.65, .85, 1.9),
                   label("balsam fir", -3.95, 2.25, 26, GREEN),
                   label("schematic", LX, -.2, 26))
        self.add(divider(), f, key(), p.axes, p.series(),
                 label("Isle Royale", LX, 3.25, 30))
        early = VGroup(label("early 1980s · parvovirus", LX, -.9, 26, GOLD),
                       label("50 → 14 wolves", LX, -1.5, 32, PURPLE),
                       label("reported event\nexact year unspecified", LX, -2.2, 26),
                       Line([-1.4, -.8, 0], [-1.22, -.8, 0], color=GOLD),
                       Line([-1.22, -.8, 0], [-1.22, 2.68, 0], color=GOLD),
                       Line([-1.22, 2.68, 0], p.ps[0].pt(1980, 50), color=GOLD))
        self.add(early)
        self.at("Disease")
        winter = VGroup(label("1996: harsh winter\n& ticks", LX, -1.3, 28, GOLD), p.marker(1996),
                        label("1996", 3.5, 2.55, 26, GOLD),
                        Line(p.ps[0].pt(1996, 47), [2.95, 2.55, 0], color=GOLD))
        self.at("harsh winters ticks")
        self.play(FadeOut(early), run_time=.15)
        self.play(FadeIn(winter), run_time=.2)
        low = p.marker(2016)
        event = label("2016 low: 2 wolves\n1,300 moose · inbreeding", LX, -1.25, 28, GOLD)
        self.at("When inbreeding left")
        self.play(FadeOut(winter), run_time=.15)
        self.play(FadeIn(event), Create(low),
                  FadeIn(label("2016", 4.7, .22, 26, GOLD)), run_time=.25)
        mid = p.series(5, 8)
        self.at("moose climbed rapidly")
        self.play(Create(mid[1]), run_time=.7)
        relocated = label("2018–2019\n19 wolves relocated", LX, -1.25, 28, GOLD)
        self.at("After park staff relocated")
        self.play(FadeOut(event), run_time=.15)
        self.play(FadeIn(relocated), Create(p.marker(2018.5)),
                  FadeIn(label("2018–19", 6.0, -.03, 26, GOLD)),
                  FadeIn(Line([5.17, .55, 0], [5.7, .17, 0], color=GOLD, stroke_width=1.5)), Create(mid[0]), run_time=.5)
        self.play(FadeIn(label("weather, ticks, disease\n& inbreeding also act", LX, -2.95, 27, TEXT)), run_time=.3)
        self.at("moose dropped again")
        self.play(Create(p.series(7, 10)), run_time=.6)
        self.finish()


class S07GuidingIdea(SpokenScene):
    def construct(self):
        self.add(divider(), forest(motion=True), forest_title(), key())
        boxes = VGroup(*[stamp(s, 2.2, y, c, 32) for s, y, c in
                         (("predator", 2.15, PURPLE), ("herbivore", 0, BLUE), ("producer", -2.15, GREEN))])
        arrows = VGroup(*[Arrow([2.2, y-.5, 0], [2.2, y-1.6, 0], color=TEXT, buff=.08) for y in (2.15, 0)])
        self.add(boxes, arrows)
        pairs = VGroup(*[VGroup(sign("+", .2, y, .3), sign("−", .95, y, .3)) for y in (1.07, -1.08)])
        self.at("scored by their signs")
        self.play(FadeIn(pairs), run_time=.3)
        self.at("Changing one species")
        self.play(Indicate(boxes[0], color=PURPLE, scale_factor=1.07), run_time=.6)
        self.at("ripple across levels")
        self.play(LaggedStart(*[Circumscribe(b, color=GOLD) for b in boxes], lag_ratio=.35),
                  FadeIn(label("trophic\ncascade", 5.15, 0, 30, GOLD)), run_time=1)
        self.finish()


def food_chain():
    chain = VGroup(*[stamp(s, RX, y, c, 30) for s, y, c in
                     (("sea otters", 2.05, PURPLE), ("sea urchins", .2, BLUE), ("kelp", -1.65, GREEN))])
    chain.add(Arrow([RX, 1.5, 0], [RX, .75, 0], color=TEXT, buff=0),
              Arrow([RX, -.35, 0], [RX, -1.1, 0], color=TEXT, buff=0))
    return chain


class S08OtterQuestion(SpokenScene):
    def construct(self):
        o, chain = ocean(motion=True), food_chain()
        self.add(divider(), o, key(), chain)
        self.at("Sea otters eat sea urchins")
        self.play(Circumscribe(chain[:2], color=PURPLE), run_time=.7)
        self.at("urchins graze kelp forests")
        self.play(Circumscribe(chain[2], color=GREEN), run_time=.7)
        self.at("vanish")
        # Cross-fade complete groups: never morph letter paths into other words.
        bridge = label("Predict: otters vanish.", RX, 2.75, 30, GOLD)
        self.play(FadeOut(o[5]), FadeOut(chain), FadeIn(bridge), run_time=.2)
        self.play(FadeIn(ocean(no_otters=True)[5]), FadeIn(predict_panel()),
                  FadeOut(bridge), run_time=.25)
        self.finish()


class S09Predict(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(predict_frame())
        timer = ValueTracker(5)
        ring = always_redraw(lambda: Arc(radius=.3, start_angle=PI/2,
                                         angle=TAU*max(.001, timer.get_value()/5), color=GOLD,
                                         stroke_width=5).move_arc_center_to([6.3, -3.2, 0]))
        digit = always_redraw(lambda: label(str(max(1, ceil(timer.get_value()))), 6.3, -3.2, 26, GOLD))
        self.add(ring, digit)
        self.play(timer.animate.set_value(0), run_time=5, rate_func=linear)


class S10OtterReveal(SpokenScene):
    def construct(self):
        o, panel = ocean(no_otters=True, motion=True), predict_panel()
        self.add(divider(), key(), o, panel)
        self.at("Without otters")
        reveal = VGroup(label("urchins", 1.35, 1.65, 32, BLUE), label("kelp", 4.35, 1.65, 32, GREEN),
                        Arrow([1.35, -.1, 0], [1.35, 1.0, 0], color=BLUE, buff=0),
                        Arrow([4.35, 1.0, 0], [4.35, -.1, 0], color=GREEN, buff=0),
                        label("urchins rise · kelp falls", RX, -1.55, 32))
        bridge = label("Otters absent", RX, 2.7, 30, PURPLE)
        self.play(FadeOut(panel), FadeIn(bridge), run_time=.15)
        self.play(FadeIn(reveal), FadeOut(bridge), run_time=.25)
        self.at("urchins surge")
        o.clear_updaters(recursive=True)
        self.play(Transform(o, ocean(barren=True, no_otters=True)), run_time=1.2)
        cards = VGroup()
        for x, name, lines in ((.85, "Amchitka", ("otters", "scarce urchins", "dense kelp")),
                               (4.65, "Shemya", ("no otters", "many urchins", "little kelp"))):
            cards.add(VGroup(RoundedRectangle(width=3.25, height=2.75, corner_radius=.15,
                                               color=TEXT, stroke_width=1).move_to([x, .75, 0]),
                             label(name, x, 1.65, 30), label(lines[0], x, .95, 28, PURPLE),
                             label(lines[1], x, .3, 27, BLUE), label(lines[2], x, -.3, 28, GREEN)))
        self.at("On two Alaskan islands")
        self.play(FadeOut(reveal),
                  FadeIn(label("Aleutian Islands · Alaska", RX, 2.7, 26)), run_time=.2)
        self.play(FadeIn(cards), run_time=.25)
        self.at("Because no one removed otters")
        self.play(FadeIn(label("observational contrast\nsupports; does not prove", RX, -1.45, 30, GOLD)),
                  FadeIn(label("later 1990s otter decline\nsaw the same shift", RX, -2.55, 26)),
                  FadeIn(label("Estes & Palmisano · Science, 1974", RX, -3.4, 26)), run_time=.4)
        self.finish()


def spider_stage(fear=False):
    return VGroup(enclosure(-5.7), enclosure(-3.85, True, False, fear), enclosure(-2.0, True, True, fear),
                  label("schematic · Connecticut old field", LX, -3.35, 26))


def plant_key():
    return VGroup(*[VGroup(Dot([x-.7, -2.5, 0], radius=.09, color=c), label(t, x, -2.5, 26, c))
                     for x, t, c in ((-5.4, "grasses", GREEN), (-3.55, "herbs", YELLOW))],
                  Dot([-5.25, -2.95, 0], radius=.09, color=BLUE), label("grasshoppers", -3.8, -2.95, 26, BLUE))


class S11SpiderCascade(SpokenScene):
    def construct(self):
        stage = spider_stage()
        idea = label("A cascade\nwithout killing", RX, 1.9, 36)
        self.add(divider(), key(), stage, plant_key(), idea,
                 label("Beckerman, Uriarte & Schmitz\nPNAS, 1997", RX, -3.1, 26))
        self.at("glued spiders' mouthparts")
        self.play(Circumscribe(stage[2][3], color=GOLD), run_time=.7)
        self.at("Grasshopper counts stayed similar")
        self.play(FadeIn(label("grasshopper counts: similar", RX, -.85, 27, BLUE)),
                  FadeIn(label("all three treatments", RX, -1.45, 28)), run_time=.4)
        self.at("fear shifted their diet")
        self.play(FadeOut(idea), run_time=.18)
        self.play(Transform(stage, spider_stage(True)),
                  FadeIn(stamp("density-mediated\nkilling", RX, 2.1, size=30)),
                  FadeIn(stamp("trait-mediated\nfear", RX, .65, GOLD, 30)), run_time=.7)
        self.at("Grasses took less damage")
        self.play(Circumscribe(stage[1][1], color=GREEN), Circumscribe(stage[2][1], color=GREEN), run_time=.8)
        self.finish()


class S12Warblers(SpokenScene):
    def construct(self):
        z = zones()
        # Zones are visible before their species labels; neutral leaders do not
        # imply measured zone boundaries or experimental removal.
        self.add(divider(), key(), spruce_world(), z,
                 label("Sharing a spruce", RX, 2.8, 34),
                 label("5 species · different zones", RX, 2.05, 28),
                 label("observed · MacArthur, Ecology, 1958\nMaine & Vermont", RX, -3.15, 26))
        flock = VGroup(*[Ellipse(width=.5, height=.7, color=c, fill_color=c, fill_opacity=.18)
                         .move_to([1.15+i*.8, .55, 0])
                         for i, c in enumerate((GOLD, TEAL, WHITE, WHITE, WHITE))],
                       label("insect-hunting warblers", RX, -.5, 28))
        self.add(flock)
        others = VGroup(label("other 3 species", -4.0, -2.95, 26),
                        *[Line(z[i].get_bottom(), [-4.0+(i-3)*.45, -2.7, 0], color=WHITE, stroke_width=1.5)
                          for i in (2, 3, 4)])
        self.at("five warbler species")
        self.play(FadeIn(others), run_time=.4)
        top = label("Cape May warbler\ntreetops", 2.65, .8, 30, GOLD)
        middle = label("black-throated green\nmiddle branches", 2.65, -.65, 29, TEAL)
        self.at("One favors the treetops")
        leader = VMobject(color=GOLD, stroke_width=2).set_points_as_corners(
            [z[0].get_right(), [-1.35, 1.85, 0], [-.7, .8, 0], top.get_left()+LEFT*.15])
        self.play(FadeOut(flock), run_time=.18)
        self.play(FadeIn(top), Create(leader), run_time=.22)
        self.at("another works dense middle branches")
        leader2 = VMobject(color=TEAL, stroke_width=2).set_points_as_corners(
            [z[1].get_right(), [-1.35, .15, 0], [-.7, -.65, 0], middle.get_left()+LEFT*.15])
        self.play(FadeIn(middle), Create(leader2), run_time=.4)
        self.at("Ecologists call this")
        self.play(FadeIn(stamp("niche partitioning", RX, -2.05, size=30)), run_time=.25)
        self.finish()


def barnacles():
    rock, results = VGroup(), VGroup()
    for x, title, cleared in ((-5.25, "removal", True), (-2.55, "control", False)):
        outline = RoundedRectangle(width=2.1, height=3, corner_radius=.2,
                                   color=TEXT, fill_color=TEXT, fill_opacity=.035).move_to([x, .35, 0])
        triangles, circles = VGroup(), VGroup()
        # Lower organisms share positions, making overgrowth visually explicit.
        for i in range(6):
            xx, yy = x-.5+(i%2), 1.25-(i//2)*.8
            triangles.add(Triangle(color=TEXT, fill_color=TEXT, fill_opacity=.7)
                          .scale(.15).move_to([xx, yy, 0]))
        for i in range(4):
            circles.add(Circle(.25, color=GREY, fill_color=GREY, fill_opacity=.75)
                        .move_to([x-.5+(i%2), .45-(i//2)*.8, 0]))
        rock.add(VGroup(outline, triangles, circles, label(title, x, 2.2, 28)))
        results.add(label("survives\nlower down" if cleared else "smothered\nlower down", x, -1.85, 27))
    return rock, results


class S13RemovalVsWatch(SpokenScene):
    def construct(self):
        tree = VGroup(spruce_world(), zones())
        heading = label("Design sets what\na study can show", 2.4, 2.75, 30, GOLD)
        top = RoundedRectangle(width=6.05, height=2.6, corner_radius=.15, color=TEXT, stroke_width=1.5).move_to([3, .9, 0])
        bottom = top.copy().move_to([3, -1.95, 0])
        eye = VGroup(Ellipse(width=.55, height=.28, color=WHITE), Dot(radius=.07, color=WHITE)).move_to([.45, 1.55, 0])
        obs = VGroup(label("observational", 3, 1.55, 28),
                     label("MacArthur · Ecology, 1958", 3, 1.02, 26),
                     label("describes partitioning", 3, .47, 29))
        rem_title = label("randomised removal", 3, -1.25, 30)
        bracket = VGroup(Line([-.5, 1.95, 0], [-.5, -3.0, 0], color=GOLD),
                         Line([-.5, 1.95, 0], [-.2, 1.95, 0], color=GOLD),
                         Line([-.5, -3, 0], [-.2, -3, 0], color=GOLD))
        self.add(divider(), key(), tree, heading, top, bottom, bracket, eye, obs, rem_title,
                 label("Connell · Ecology, 1961\nMillport, Scotland", 3, -2.55, 26))
        self.at("leaves the cause untested")
        self.play(FadeIn(label("cause untested", 3, -.08, 28, GOLD)), run_time=.3)
        rock, results = barnacles()
        self.at("Clearing one barnacle species")
        self.play(FadeOut(tree), run_time=.18)
        self.play(FadeIn(rock),
                  FadeIn(label("Balanus · circles", LX, 3.3, 26)),
                  FadeIn(label("Chthamalus · triangles", LX, 2.8, 26)),
                  FadeIn(label("same height & weather", LX, -2.7, 26)),
                  FadeIn(label("schematic", LX, -3.3, 26)), run_time=.45)
        self.at("random half")
        self.play(FadeOut(rock[0][2]), FadeIn(results),
                  *[t.animate.scale(.15).set_opacity(.12) for t in rock[1][1][2:]],
                  FadeIn(label("tests competition directly", 3, -1.9, 28)), run_time=.5)
        self.at("untouched matched controls")
        self.play(Circumscribe(rock[1][0], color=GOLD), run_time=.7)
        self.finish()


class S14Return(SpokenScene):
    def construct(self):
        parked = key()
        self.add(divider(), parked, label("signs link species", RX, 2.1, 36))
        rows = VGroup()
        for y, kind in zip((2.3, .8, -.7, -2.2), ("forest", "kelp", "spiders", "spruce")):
            if kind == "forest":
                drawing = VGroup(fir(0, 0, .9, .75), Circle(.18, color=PURPLE).shift(LEFT*.65),
                                 Circle(.18, color=BLUE).shift(RIGHT*.65))
                name = "Isle Royale"
            elif kind == "kelp":
                drawing = VGroup(*[frond(x, 2.4) for x in (-5, -4, -3)]).scale(.3)
                drawing.add(Circle(.14, color=BLUE).next_to(drawing, RIGHT, buff=.1))
                name = "kelp forest"
            elif kind == "spiders":
                drawing = VGroup(Circle(.15, color=PURPLE), Line([-.55, -.3, 0], [-.55, .4, 0], color=GREEN, stroke_width=5),
                                 Ellipse(width=.25, height=.45, color=YELLOW).shift(RIGHT*.55))
                name = "spider enclosures"
            else:
                drawing = fir(0, 0, 1.1, 1.1)
                drawing.add(Ellipse(width=.6, height=.2, color=GOLD).shift(UP*.35), Ellipse(width=.8, height=.2, color=TEAL))
                name = "spruce"
            drawing.move_to([-5.6, y, 0])
            rows.add(VGroup(drawing, label(name, -2.9, y, 26)))
        self.add(rows, label("schematic", LX, -3.3, 26))
        collector = VGroup(Line([.05, -.2, 0], [.05, 1.3, 0], color=TEXT, stroke_width=2),
                           *[Arrow([-.7, y, 0], [.05, yy, 0], color=TEXT, stroke_width=1.5, buff=.04)
                             for y, yy in zip((2.3, .8, -.7, -2.2), (1.3, .8, .3, -.2))],
                           Arrow([.05, .55, 0], [.65, .55, 0], color=TEXT, buff=0))
        self.at("every population feels")
        self.play(FadeIn(label("interactions shape\nthe community", RX, -1.15, 34)), run_time=.4)
        self.at("Score each link")
        self.play(parked.animate.shift(RIGHT*.35), run_time=.15)
        self.play(parked.animate.shift(DOWN*2.8), run_time=.3)
        self.play(Create(collector),
                  Transform(parked, VGroup(*[sign(s, x, .55, .45) for s, x in zip(("+", "−", "0"), (1.4, 3, 4.6))])), run_time=.35)
        self.at("and match every claim")
        self.play(FadeIn(label("Match claims to studies.", RX, -2.75, 28, GOLD)), run_time=.3)
        self.finish()


class S15End(EndCard):
    LINE = "Interactions help shape\nwho lives in a community."

    def construct(self):
        mascot = hex_mascot(1.5)
        line = T(self.LINE, size=40, font=TITLE_FONT)
        sub = T(SITE_HOST, size=26, color=TEAL)
        VGroup(mascot, line, sub).arrange(DOWN, buff=.4)
        self.play(FadeIn(mascot), FadeIn(line), run_time=.45)
        self.play(FadeIn(sub), run_time=.3)
        self.play(Rotate(mascot.arm, angle=-.55, about_point=mascot.arm.get_start()),
                  rate_func=there_and_back, run_time=.5)
        self.finish()
