"""Chapter 1 — Births, Deaths and the J.

COLOUR MAP: shared with chapter-2, recorded in CHAPTERS.md.
WHITE: N / animals / population curves; GREEN: births; RED: deaths;
ORANGE #F29E4C: total growth; TEAL #3FB8C0: per-capita rate;
GOLD #D4A843: K / unused fraction; BLUE: density-independent factors;
PURPLE #9A72D6: density-dependent factors. TEXT: labels and operators.

Plot.pt, animal, and the rate model adapt the earlier population-growth/scenes.py.
The new film uses Euler's one-year steps, not the earlier film's solved curves.
All meadow/animal/food art is schematic; the vole examples use invented numbers.
Geometry within the meadow is deliberately layered (terrain, tunnels, animals).
"""
import numpy as np
from bp_style import *

ORANGE = "#F29E4C"
PURPLE = "#9A72D6"
R, K, N0 = 0.2, 1000.0, 50.0
config.background_color = "#0D1421"


def P(x, y):
    """Right-hand stage: spread the old coordinates to fill the frame (2026-11-28 layout fix)."""
    return np.array([x, max(-3.65, min(3.65, y * 1.2)), 0.])


def rate(n, s=0.0):
    return R * (1 - s * n / K)


def yearly_steps(n0=N0, years=30, logistic=False):
    ns = [float(n0)]
    for _ in range(years):
        ns.append(ns[-1] + rate(ns[-1], float(logistic)) * ns[-1])
    return np.array(ns)


NS = yearly_steps()
# Axes and this coordinate map are stable across the two chapters.
PLOT_BOX = (-1.6, 6.4, -2.6, 1.8)


class Plot:
    """Reference film's hand-built, plain-text axes and data coordinate map."""
    def __init__(self, box, xr, yr, xticks, yticks, xlabel, ylabel):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr
        self.parts = VGroup(
            Line([self.x0, self.y0, 0], [self.x1, self.y0, 0], color=TEXT, stroke_width=2),
            Line([self.x0, self.y0, 0], [self.x0, self.y1, 0], color=TEXT, stroke_width=2))
        for val, lab in xticks:
            p = self.pt(val, yr[0])
            self.parts.add(Line(p, p + DOWN * .08, color=TEXT))
            # One shared zero at the origin keeps the labels separated.
            if val != 0 or not any(v == 0 for v, _ in yticks):
                self.parts.add(T(lab, 22).next_to(p, DOWN, buff=.12))
        for val, lab in yticks:
            p = self.pt(xr[0], val)
            self.parts.add(Line(p, p + LEFT * .08, color=TEXT),
                           T(lab, 22).next_to(p, LEFT, buff=.12))
        self.parts.add(T(xlabel, 24).move_to([(self.x0 + self.x1) / 2, self.y0 - .62, 0]),
                       T(ylabel, 24).move_to([(self.x0 + self.x1) / 2, self.y1 + .38, 0]))

    def pt(self, x, y):
        return np.array([self.x0 + (x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0 + (y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0), 0.])


def population_plot():
    return Plot(PLOT_BOX, (0, 30), (0, 1200), [(v, str(v)) for v in (0, 10, 20, 30)],
                [(v, f"{v:,}") for v in (0, 600, 1200)], "time (years)", "N (individuals)")


def rmax(size=36):
    r = M("r", size, TEAL)
    sub = T("max", max(22, size * .58), TEAL)
    sub.next_to(r, RIGHT, buff=.07).shift(DOWN * .14)
    return VGroup(r, sub)


def equation(kind=1, size=32):
    bits = [M("dN/dt", size, ORANGE), M("=", size)]
    if kind == 1:
        bits += [M("B", size, GREEN), M("−", size), M("D", size, RED)]
    else:
        bits += [rmax(size), M("N", size, WHITE)]
    return VGroup(*bits).arrange(RIGHT, buff=.16)


def rules(second=False):
    eq1 = equation(1, 38).move_to([2.4, 3.6, 0])
    g = VGroup(eq1)
    if second:
        g.add(equation(2, 38).move_to([2.4, 2.85, 0]))
    return g


def animal(r=.11, ears=True):
    # A simple silhouette, adapted from the reference's animal helper.
    body = Ellipse(width=r*2.6, height=r*1.5, fill_color=WHITE, fill_opacity=1, stroke_width=0)
    head = Dot([r*1.05, r*.24, 0], radius=r*.65, color=WHITE)
    ear = Dot([r*.65, r*.8, 0], radius=r*.36, color=WHITE)
    tail = Line([-r*1.1, 0, 0], [-r*1.9, r*.25, 0], color=WHITE, stroke_width=2)
    eye = Dot([r*1.35, r*.42, 0], radius=r*.12, color=BG)
    return VGroup(tail, body, head, ear, eye)


def seed(x, y, large=False):
    s = 1.5 if large else 1
    stem = Line([x, y-.25*s, 0], [x+.04, y+.24*s, 0], color=GREEN, stroke_width=2)
    heads = VGroup(*[Ellipse(width=.11*s, height=.18*s, fill_color=GOLD,
                             fill_opacity=.85, stroke_width=0).move_to([x+.04+(i%2)*.09, y+i*.08*s, 0]) for i in range(3)])
    return VGroup(stem, heads)


class Meadow(VGroup):
    def __init__(self, n=400, closed=False, motion=True, food=6, unlimited=False, **kwargs):
        super().__init__(**kwargs)
        shell = RoundedRectangle(width=3.65, height=5.35, corner_radius=.3, color="#64768B",
                                 fill_color="#17293A", fill_opacity=1, stroke_width=2).move_to([-4.65, -.05, 0])
        earth = Rectangle(width=3.59, height=2.8, stroke_width=0, fill_color="#302B30", fill_opacity=1).move_to([-4.65, -1.27, 0])
        turf = Rectangle(width=3.59, height=.52, stroke_width=0, fill_color="#365440", fill_opacity=1).move_to([-4.65, .27, 0])
        # Schematic geometry is contained by and intentionally overlays the terrain.
        self.land = VGroup(shell, earth, turf)
        self.land.layout_ok = True
        self.land.set_z_index(-4)
        tunnels = VGroup()
        for x, y in [(-5.55, -.95), (-3.75, -1.5), (-4.65, -2.05)]:
            tunnel = RoundedRectangle(width=1.2, height=.55, corner_radius=.25,
                                       stroke_color="#6B5B58", stroke_width=4,
                                       fill_color="#111A26", fill_opacity=1).move_to([x, y, 0])
            tunnels.add(tunnel)
        tunnels.layout_ok = True
        tunnels.set_z_index(-3)
        self.grass = VGroup()
        for i in range(22):
            x = -6.32 + i * .155
            blade = Line([x, .5, 0], [x+.07, .8+(i%3)*.07, 0], color="#698C67", stroke_width=2)
            self.grass.add(blade)
        self.grass.layout_ok = True
        self.grass.set_z_index(-2)
        self.food = VGroup(*[seed(-6.05+i*.54, 1.63+(i%2)*.16) for i in range(food)])
        if unlimited and food:
            self.food.add(*[seed(x, 2.12) for x in (-5.8, -4.7, -3.6)])
        self.food.layout_ok = True
        self.food.set_z_index(-1)
        self.voles = VGroup()
        count = max(5, min(72, int(n/10)))
        cols = 12 if count > 48 else 8
        dx = 2.9 / (cols-1)
        for i in range(count):
            col, row = i % cols, i // cols
            y = 1.18-row*.44 if row < 3 else -.65-(row-3)*.48
            v = animal(.092).move_to([-6.03+col*dx, y+(i%3)*.025, 0])
            self.voles.add(v)
            if motion:
                base = v.get_center().copy()
                def scurry(m, dt, base=base, phase=i*.9):
                    m.age += dt
                    m.move_to(base + RIGHT*.035*np.sin(m.age*1.3+phase))
                v.age = 0
                v.add_updater(scurry)
        self.voles.layout_ok = True
        self.voles.set_z_index(1)
        if motion:
            self.grass.age = 0
            bases = [v.get_end().copy() for v in self.grass]
            def sway(g, dt):
                g.age += dt
                for i, blade in enumerate(g):
                    blade.put_start_and_end_on(blade.get_start(), bases[i]+RIGHT*.025*np.sin(g.age*.9+i*.3))
            self.grass.add_updater(sway)
        self.counter = T(f"N = {n:,} voles", 29, WHITE).move_to([-4.65, 3.15, 0])
        self.tag = T("schematic", 22).move_to([-4.65, -3.12, 0])
        self.invented = T("invented numbers", 22).move_to([-4.65, -3.53, 0])
        self.add(self.land, tunnels, self.grass, self.food, self.voles, self.counter, self.tag, self.invented)
        self.ring = RoundedRectangle(width=4.12 if unlimited else 3.95, height=5.65, corner_radius=.45,
                                     color=WHITE, stroke_width=1.7).move_to([-4.65, -.05, 0])
        self.ring.layout_ok = True
        self.closed_label = T("closed population", 22).move_to([-4.65, -2.53, 0])
        for label in (self.counter, self.tag, self.invented, self.closed_label):
            label.set_z_index(3)
        if closed:
            self.add(self.ring, self.closed_label)

    def change_n(self, n, suffix="voles"):
        return T(f"N = {n:,} {suffix}", 29, WHITE).move_to(self.counter)


def panel(lines, color=TEXT, size=32, width=7.4, pad=.6):
    labels = VGroup(*[T(line, size, color) for line in lines]).arrange(DOWN, buff=.2)
    # All authored lines fit at their original type size.
    box = RoundedRectangle(width=width, height=labels.height+pad, corner_radius=.18,
                           color=color, stroke_width=2, fill_color=color, fill_opacity=.055)
    return VGroup(box, labels.move_to(box))


def growth_readout():
    return panel(["growth: 80 voles per year"], ORANGE, 32).move_to(P(2.45, -0.15))


def tally(birth=True, value=True):
    name, col, val = ("births", GREEN, "140") if birth else ("deaths", RED, "60")
    rows = [f"{name} this year", val] if value else [name]
    return panel(rows, col, 34, 6.9).move_to([2.55, .8 if birth else -1.15, 0])


def rate_plot():
    return Plot((-1.6, 6.4, -2.6, 1.8), (0, 1200), (0, .25),
                [(v, f"{v:,}") for v in (0, 600, 1200)],
                [(0, "0"), (.2, "0.20"), (.25, "0.25")], "N", "per-capita rate (per year)")


def flat_line(p):
    return Line(p.pt(0, rate(0)), p.pt(1200, rate(1200)), color=TEAL, stroke_width=6)


def r_label(size=30):
    return VGroup(rmax(size), M("= 0.2 per year", size, TEAL)).arrange(RIGHT, buff=.14)


def prediction_question():
    return panel(["Predict: N doubles.", "What happens to dN/dt?"], TEXT, 28, 7.8, pad=.36).move_to([2.5, -3.15, 0])


def comparison_column(n, x, unknown=False):
    # Both quantities share a linear scale; their units remain explicitly different.
    bottom = -1.4
    height = n / 800 * 3.3
    h_growth = R*n / 800 * 3.3
    white = Rectangle(width=.9, height=height, stroke_color=WHITE,
                      fill_color=WHITE, fill_opacity=.9).move_to([x-.55, bottom+height/2, 0])
    orange = Rectangle(width=.9, height=h_growth, stroke_color=ORANGE, stroke_width=3,
                       fill_color=ORANGE, fill_opacity=0 if unknown else .9).move_to([x+.55, bottom+h_growth/2, 0])
    title = T(f"N = {n}", 34, WHITE).move_to([x, -1.7, 0])
    val = T("?" if unknown else str(int(R*n)), 36, ORANGE).next_to(orange, UP, buff=.15)
    return VGroup(white, orange, title, val)


def comparison_state(motion=True):
    world = Meadow(400, closed=True, motion=motion, unlimited=True)
    rr = rules(True)
    rate_tag = r_label(26).move_to([2.3, 2.15, 0])
    c1 = comparison_column(200, -.1)
    c2 = comparison_column(400, 2.5, True)
    units = T("orange: dN/dt (voles per year)", 30, ORANGE).move_to([2.55, -2.2, 0])
    q = prediction_question()
    return world, rr, rate_tag, c1, c2, units, q


def computed_tag():
    return VGroup(T("computed: yearly steps (approximation)", 23).move_to([2.55, -3.6, 0]),
                  r_label(26).move_to(P(4.35, -1.4)))


def curve_parts(p, last=17, bars=False):
    line = VMobject(stroke_color=WHITE, stroke_width=4)
    line.set_points_as_corners([p.pt(i, NS[i]) for i in range(last+1)])
    dots = VGroup(*[Dot(p.pt(i, NS[i]), radius=.045, color=WHITE) for i in range(last+1)])
    gains = VGroup()
    if bars:
        for i in range(last):
            gains.add(Line(p.pt(i+1, NS[i]), p.pt(i+1, NS[i+1]), color=ORANGE, stroke_width=4))
    return line, dots, gains


def clipped_exit(p):
    t = 17 + (1200-NS[17])/(NS[18]-NS[17])
    return Line(p.pt(17, NS[17]), p.pt(t, 1200), color=WHITE, stroke_width=4)


def table_tags(p):
    g = VGroup()
    for year in (5, 10, 15):
        label = T(f"{NS[year]:.0f}", 24, WHITE).next_to(p.pt(year, NS[year]), LEFT, buff=.18)
        label.shift(UP*(.4 if year == 5 else .3))
        g.add(label)
    return g


def j_label():
    return VGroup(T("J-curve:", 44), T("exponential", 44)).arrange(DOWN, buff=.13).move_to(P(4.95, 0.2))


class S00Title(TitleCard):
    TITLE = "Births, Deaths and the J"
    LESSON = "Population Growth with the Formula Sheet"

    def construct(self):
        self.add(Meadow(400))
        lesson = T(self.LESSON, 31).move_to(P(2.2, 1.65))
        title = VGroup(T("Births, Deaths", 49, font=TITLE_FONT),
                       T("and the J", 64, font=TITLE_FONT)).arrange(DOWN, buff=.25).move_to(P(2.3, 0.15))
        self.add(lesson, title, Line(P(0.5, -1.15), P(4.1, -1.15), color=GOLD, stroke_width=4))
        self.wait(2)


class S01Question(SpokenScene):
    def construct(self):
        w = Meadow()
        self.add(w)
        self.at("Here is a meadow")
        outline = SurroundingRectangle(w.voles, color=WHITE, buff=.08, stroke_width=1.5)
        self.play(Create(outline), run_time=.55)
        self.play(FadeOut(outline), run_time=.35)
        self.at("Next year")
        year = T("next year", 49).move_to(P(2.5, 1.4))
        big = T("N = ?", 94, WHITE).move_to(P(2.5, -0.2))
        self.play(FadeIn(year), FadeIn(big), run_time=.65)
        self.at("different number")
        self.play(Transform(w.counter, T("N = ? voles", 29, WHITE).move_to(w.counter)), run_time=.3)
        self.at("Maybe more")
        self.play(Transform(big, T("N = ? ↑", 72).move_to(big)), run_time=.28)
        self.at("maybe fewer")
        self.play(Transform(big, T("N = ? ↓", 72).move_to(big)), run_time=.28)
        self.at("What can change it")
        q = panel(["What can change N?"], TEXT, 40, 7.8).move_to(P(2.5, 0.2))
        self.play(FadeOut(year), ReplacementTransform(big, q), run_time=.55)
        self.finish()


class S02Inout(SpokenScene):
    def construct(self):
        w = Meadow()
        q = panel(["What can change N?"], TEXT, 40, 7.8).move_to(P(2.5, 0.2))
        self.add(w, q)
        self.at("If no vole moves")
        smallq = T("What can change N?", 36).move_to(P(3.9, 2.85))
        self.play(Create(w.ring), ReplacementTransform(q, smallq), run_time=.7)
        self.at("only two things")
        no_move = T("no one moves in or out", 32).move_to(P(2.55, 1.85))
        self.play(FadeIn(no_move), run_time=.45)
        self.at("New voles are born")
        pup = animal(.17).move_to([-5.45, -.85, 0])
        arrow = Arrow([-5.45, -.65, 0], [-5.45, .75, 0], color=GREEN, buff=0, stroke_width=5)
        self.add(pup)
        self.play(GrowArrow(arrow), pup.animate.move_to([-5.45, .95, 0]), run_time=.65)
        b = tally(True, False)
        self.play(FadeIn(b), FadeOut(arrow), run_time=.3)
        self.at("and voles die")
        gone = animal(.17).move_to([-3.55, .9, 0])
        out = Arrow([-3.55, .65, 0], [-3.55, -.75, 0], color=RED, buff=0, stroke_width=5)
        self.add(gone)
        self.play(GrowArrow(out), gone.animate.shift(DOWN*1.7).set_opacity(.1), FadeIn(tally(False, False)), run_time=.65)
        self.play(FadeOut(out), FadeOut(gone), run_time=.2)
        self.at("closed population")
        self.play(FadeIn(w.closed_label), run_time=.35)
        self.finish()


class S03Equation(SpokenScene):
    def construct(self):
        w = Meadow(closed=True)
        b, d = tally(True, False), tally(False, False)
        self.add(w, b, d)
        self.at("Count both")
        self.play(Transform(b, tally(True)), Transform(d, tally(False)), run_time=.65)
        self.at("Births add voles")
        self.play(Indicate(b, color=GREEN, scale_factor=1.025), run_time=.5)
        self.at("deaths take them away")
        self.play(Indicate(d, color=RED, scale_factor=1.025), run_time=.5)
        self.at("The difference")
        growth = growth_readout()
        self.play(b.animate.move_to(P(2.55, -0.05)).set_opacity(0),
                  d.animate.move_to(P(2.55, -0.05)).set_opacity(0), run_time=.5)
        self.remove(b, d)
        self.play(FadeIn(growth), Transform(w.counter, T("N: 400 now, 480 next year", 27).move_to(w.counter)), run_time=.55)
        self.at("This is the first equation")
        eq = equation(1, 44).move_to(P(2.55, 1.4))
        self.play(Write(eq), run_time=.8)
        self.at("formula sheet")
        self.play(Transform(eq, rules()[0]), run_time=.55)
        self.finish()


class S04Units(SpokenScene):
    def construct(self):
        w = Meadow(400, closed=True)
        w.counter.become(T("N: 400 now, 480 next year", 27).move_to(w.counter))
        growth = growth_readout()
        self.add(w, rules(), growth)
        self.at("Notice the units")
        # Growth carries over; the tags give the two counts their units.
        self.at("Both numbers count")
        b = panel(["B: births per year", "whole meadow"], GREEN, 31, 7.3).move_to(P(2.55, 1.75))
        d = panel(["D: deaths per year", "whole meadow"], RED, 31, 7.3).move_to(P(2.55, -0.05))
        self.play(FadeOut(growth), run_time=.2)
        self.play(FadeIn(b, shift=DOWN*.2), run_time=.3)
        self.at("whole meadow per year")
        self.play(FadeIn(d, shift=DOWN*.2), run_time=.5)
        self.at("not a rate for each")
        one = animal(.45).move_to(P(.35, -1.9))
        slash = Line([-.2, -2.5, 0], [.9, -1.6, 0], color=TEXT, stroke_width=3)
        label = T("not per vole", 42).move_to(P(3.7, -1.9))
        self.play(FadeIn(one), Create(slash), FadeIn(label), run_time=.5)
        self.finish()


class S05Percapita(SpokenScene):
    def construct(self):
        w = Meadow(400, closed=True)
        growth = growth_readout().move_to(P(2.55, 1.55))
        self.add(w, rules(), growth)
        self.at("Share the growth")
        flecks = VGroup()
        destinations = []
        for i in range(400):
            target = w.voles[i//10].get_center() + np.array([((i%10)%5-2)*.035, ((i%10)//5)*.035, 0])
            f = Dot([1.05+(i%25)*.12, 1.28+(i//25)*.035, 0], radius=.014, color=ORANGE)
            flecks.add(f)
            destinations.append(target)
        flecks.layout_ok = True
        self.add(flecks)
        self.play(FadeOut(growth), *[f.animate.move_to(p) for f, p in zip(flecks, destinations)], run_time=1.7)
        self.at("each voles share")
        hero = animal(.9).move_to(P(2.55, .35))
        share = Dot(P(2.55, -.55), radius=.17, color=TEAL)
        share_label = T("each vole’s share", 44, TEAL).move_to(P(2.55, 1.65))
        self.play(flecks.animate.set_color(TEAL), FadeIn(hero), FadeIn(share), FadeIn(share_label), run_time=.5)
        self.at("That is the per capita rate")
        badge = panel(["per-capita rate", "0.20 more voles", "per vole per year"], TEAL, 34, 7.5).move_to(P(2.55, 0.8))
        self.play(FadeOut(hero), FadeOut(share), FadeOut(share_label), FadeOut(flecks), run_time=.2)
        self.play(FadeIn(badge), run_time=.45)
        self.at("If a question gives")
        prompt = T("given a rate per individual?", 39, TEAL).move_to(P(2.55, -1.1))
        self.play(FadeIn(prompt), run_time=.45)
        self.at("multiply by")
        mult = T("multiply by N first", 44, TEAL).move_to(P(2.55, -1.8))
        self.play(FadeIn(mult), run_time=.45)
        self.at("easy slip")
        rows = panel(["B and D: whole-population", "counts per year", "per-capita rate? × N first"], TEXT, 30, 7.7).move_to(P(2.55, -1.7))
        rows[1][-1].set_color(TEAL)
        self.play(FadeOut(prompt), FadeOut(mult), FadeIn(rows), run_time=.4)
        self.finish()


class S07Unlimited(SpokenScene):
    def construct(self):
        w = Meadow(closed=True)
        p = rate_plot()
        self.add(w, rules())
        self.at("unlimited food and space")
        # Expand the boundary; keep all terrain layers behind the burrows and animals.
        self.play(w.ring.animate.stretch(4.12/3.95, 0), run_time=.65)
        extra_food = VGroup(*[seed(x, 2.12) for x in (-5.8, -4.7, -3.6)])
        extra_food.layout_ok = True
        self.play(FadeIn(extra_food), run_time=.4)
        thought = panel(["unlimited food and space", "a thought experiment"], TEXT, 28, 7.8).move_to(P(2.55, 0.1))
        self.play(FadeIn(thought), run_time=.5)
        self.at("Each")
        self.play(FadeOut(thought), FadeIn(p.parts), run_time=.7)
        self.at("stays fixed")
        ln = flat_line(p)
        self.play(Create(ln), run_time=.85)
        self.at("The sheet calls it")
        label = r_label(31).move_to(P(2.55, -0.15))
        self.play(FadeIn(label), run_time=.5)
        self.at("maximum per capita")
        self.play(FadeIn(T("computed", 30).move_to([2.55, -3.6, 0])), run_time=.4)
        self.finish()


class S08ExpEq(SpokenScene):
    def construct(self):
        w = Meadow(closed=True, unlimited=True)
        p = rate_plot()
        ln = flat_line(p)
        lab = r_label(31).move_to(P(2.55, -0.15))
        computed = T("computed", 30).move_to([2.55, -3.6, 0])
        self.add(w, rules(), p.parts, ln, lab, computed)
        self.at("Growth is then")
        self.play(Indicate(ln, color=TEAL, scale_factor=1.02), run_time=.65)
        self.at("times the number")
        ncopy = M("N", 44, WHITE).move_to([-4.65, 2.5, 0])
        self.play(FadeIn(ncopy), run_time=.4)
        self.at("R max times N")
        large = equation(2, 44).move_to(P(2.55, -0.1))
        self.play(ReplacementTransform(lab, large), ncopy.animate.move_to(P(4.7, -0.1)).set_opacity(0), run_time=.8)
        self.remove(ncopy)
        self.at("second equation")
        self.play(Transform(large, rules(True)[1]), run_time=.65)
        self.at("Its units come out")
        unit = panel(["dN/dt: voles per year"], ORANGE, 32, 6.6).move_to(P(2.55, -0.3))
        self.play(FadeOut(p.parts), FadeOut(ln), FadeOut(computed), run_time=.35)
        self.play(FadeIn(unit), run_time=.45)
        self.finish()


class S09Question(SpokenScene):
    def construct(self):
        _, rr, rt, c1, c2, units, q = comparison_state()
        w = Meadow(200, closed=True, unlimited=True)
        self.add(w, rr, rt, c1, units)
        self.at("Here is a meadow")
        self.play(Indicate(c1[0], color=WHITE, scale_factor=1.03), run_time=.55)
        self.at("yearly growth")
        self.play(Indicate(c1[1], color=ORANGE, scale_factor=1.03), run_time=.55)
        self.at("double the voles")
        expanded = Meadow(400, closed=True, unlimited=True).voles
        self.play(GrowFromEdge(c2[0], DOWN), FadeIn(c2[2]),
                  FadeOut(w.voles), FadeIn(expanded),
                  Transform(w.counter, w.change_n(400)), run_time=.7)
        self.at("same share each")
        self.play(Create(c2[1]), FadeIn(c2[3]), run_time=.5)
        self.at("What happens to the growth")
        self.play(FadeIn(q), run_time=.5)
        self.finish()


class S10Predict(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*comparison_state())
        clock = Circle(radius=.45, color=TEAL, stroke_width=6).move_to([6.0, .4, 0]).rotate(PI/2)
        self.add(clock)
        self.play(Uncreate(clock), run_time=5, rate_func=linear)


class S11Reveal(SpokenScene):
    def construct(self):
        w, rr, rt, c1, c2, units, q = comparison_state()
        self.add(w, rr, rt, c1, c2, units, q)
        self.at("It doubles")
        answer = comparison_column(400, 2.5)
        self.play(Transform(c2[1], answer[1]), Transform(c2[3], answer[3]), run_time=.7)
        self.at("Each vole adds")
        explanation = panel(["same share each", "twice as many voles"], TEAL, 28, 7.8, pad=.36).move_to(q)
        self.play(ReplacementTransform(q, explanation), run_time=.6)
        self.at("twice as many")
        self.play(Indicate(c2[0], color=WHITE, scale_factor=1.04), run_time=.6)
        self.at("Double the voles again")
        c3 = comparison_column(800, 5.1)
        expanded = Meadow(800, closed=True, unlimited=True).voles
        self.play(GrowFromEdge(c3[0], DOWN), FadeIn(c3[2]),
                  FadeOut(w.voles), FadeIn(expanded),
                  Transform(w.counter, w.change_n(800)), run_time=.7)
        self.at("the growth doubles again")
        self.play(GrowFromEdge(c3[1], DOWN), FadeIn(c3[3]), run_time=.55)
        self.play(ReplacementTransform(explanation, panel(["growth scales with N"], TEXT, 34, 7.8).move_to(P(2.55, -2.65))), run_time=.4)
        self.finish()


class S12Build(SpokenScene):
    def construct(self):
        w = Meadow(50, closed=True, unlimited=True)
        p = population_plot()
        dot = Dot(p.pt(0, NS[0]), radius=.065, color=WHITE)
        read = T("year 0: N = 50", 39, WHITE).move_to([0.8, 1.4, 0])
        self.add(w, rules(True), p.parts, dot, read, computed_tag())
        self.at("Now start with a few")
        self.play(Indicate(dot, color=WHITE, scale_factor=1.2), run_time=.5)
        self.at("one year at a time")
        for i in range(1, 3):
            self.step(p, i, read, w, .5)
        self.at("Each year's growth joins")
        for i in range(3, 5):
            self.step(p, i, read, w, .55)
        self.at("next year's growth")
        self.step(p, 5, read, w, .6)
        self.finish()

    def step(self, p, i, read, w, duration):
        # At x=i, the vertical bar is precisely R*N[i-1], then the next dot lands.
        bar = Line(p.pt(i, NS[i-1]), p.pt(i, NS[i]), color=ORANGE, stroke_width=5)
        horizontal = Line(p.pt(i-1, NS[i-1]), p.pt(i, NS[i-1]), color=WHITE, stroke_width=2)
        self.play(Create(horizontal), Create(bar), run_time=duration*.55)
        self.play(FadeIn(Dot(p.pt(i, NS[i]), radius=.055, color=WHITE)),
                  Transform(read, T(f"year {i}: N = {NS[i]:.0f}", 30, WHITE).move_to(read)),
                  Transform(w.counter, w.change_n(round(NS[i]))), run_time=duration*.45)
        if i == 5:
            extra = VGroup(*[animal(.092).move_to([-5.9+j*.4, -.7, 0]) for j in range(7)])
            extra.layout_ok = True
            self.add(extra)


class S13Jcurve(SpokenScene):
    def construct(self):
        w = Meadow(round(NS[5]), closed=True, unlimited=True)
        p = population_plot()
        start_line, dots, bars = curve_parts(p, 5, True)
        read = T("year 5: N = 124", 30, WHITE).move_to([0.8, 1.4, 0])
        self.add(w, rules(True), p.parts, start_line, dots, bars, read, computed_tag())
        self.at("The steps get steeper")
        # Continue the actual yearly samples, with no interpolation of N values.
        for i in range(6, 16):
            bar = Line(p.pt(i, NS[i-1]), p.pt(i, NS[i]), color=ORANGE, stroke_width=4)
            segment = Line(p.pt(i-1, NS[i-1]), p.pt(i, NS[i]), color=WHITE, stroke_width=4)
            self.play(Create(bar), Create(segment), FadeIn(Dot(p.pt(i, NS[i]), radius=.045, color=WHITE)),
                      Transform(read, T(f"year {i}: N = {NS[i]:.0f}", 30, WHITE).move_to([0.8, 1.4, 0])),
                      Transform(w.counter, w.change_n(round(NS[i]))), run_time=.3)
        self.at("Soon this population")
        line16 = Line(p.pt(15, NS[15]), p.pt(16, NS[16]), color=WHITE, stroke_width=4)
        line17 = Line(p.pt(16, NS[16]), p.pt(17, NS[17]), color=WHITE, stroke_width=4)
        self.play(Create(line16), Transform(w.counter, w.change_n(round(NS[16]))), run_time=.35)
        self.play(Create(line17), FadeIn(Dot(p.pt(17, NS[17]), radius=.055, color=WHITE)),
                  Transform(w.counter, w.change_n(round(NS[17]))),
                  Transform(read, T("year 17: N = 1,109", 30, WHITE).move_to([0.8, 1.4, 0])), run_time=.4)
        self.at("runs off the top")
        self.play(Create(clipped_exit(p)), Transform(w.counter, w.change_n(1331)),
                  Transform(read, T("year 18: N = 1,331", 30, WHITE).move_to([0.8, 1.4, 0])), run_time=.65)
        self.at("That is the")
        title = j_label()
        self.play(FadeOut(read), FadeIn(title), FadeIn(table_tags(p)), run_time=.65)
        self.finish()


class S14Cannotlast(SpokenScene):
    def construct(self):
        w = Meadow(1331, closed=True, unlimited=True)
        p = population_plot()
        line, dots, _ = curve_parts(p)
        self.add(w, rules(True), p.parts, line, dots, clipped_exit(p), table_tags(p), computed_tag(),
                 j_label())
        self.at("No real meadow")
        self.play(w.voles.animate.set_opacity(1), run_time=.5)
        self.at("Food runs short")
        self.play(FadeOut(w.food), run_time=.65)
        self.at("burrows fill up")
        crowded = VGroup(*[animal(.12).move_to([-6+j*.38, -1.05-(j%3)*.25, 0]) for j in range(8)])
        crowded.layout_ok = True
        self.play(FadeIn(crowded), run_time=.5)
        self.at("disease spreads")
        disease = VGroup(*[Circle(radius=.2, color=PURPLE, stroke_width=3).move_to(w.voles[j].get_center()) for j in (4, 13, 22)])
        disease.layout_ok = True
        self.play(LaggedStart(*[Create(c) for c in disease], lag_ratio=.2), run_time=.75)
        self.at("The J cannot last")
        q = T("?", 62, WHITE).move_to(P(3.95, 1.2))
        self.play(FadeIn(q), run_time=.5)
        self.finish()


class S15Idea(SpokenScene):
    def construct(self):
        w = Meadow(1331, closed=True, food=0)
        p = population_plot()
        line, dots, gains = curve_parts(p, bars=True)
        tag = computed_tag()
        self.add(w, rules(True), p.parts, line, dots, clipped_exit(p), gains, tag)
        self.at("So here is the idea")
        self.play(FadeIn(T("J-curve", 44).move_to(P(4.9, 0.45))), run_time=.45)
        self.at("A closed population changes")
        self.play(Indicate(self.mobjects[1][0], color=TEXT, scale_factor=1.05), run_time=.65)
        self.at("Without limits")
        mini = Plot((-.65, 1.35, .05, .75), (0, 1200), (0, .25), [], [], "N", "per-capita rate")
        small_line = flat_line(mini)
        self.play(FadeIn(mini.parts), Create(small_line), run_time=.6)
        self.at("every individual adds")
        # A steady line carries the fixed share; it has settled before the phrase names it.
        self.play(FadeIn(rmax(28).next_to(small_line, RIGHT, buff=.14)), run_time=.45)
        self.at("so growth scales")
        phrase = T("same share each → growth scales with N", 31).move_to([2.55, -3.6, 0])
        self.play(ReplacementTransform(tag, phrase), run_time=.6)
        self.finish()


class S16End(EndCard):
    LINE = "Without limits, growth scales with N: a J-curve."

    def finish(self):
        if self.narration_s > self.elapsed():
            self.wait(self.narration_s - self.elapsed())
