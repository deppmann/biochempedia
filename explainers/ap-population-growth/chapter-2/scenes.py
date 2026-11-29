"""Chapter 2 - The Brake.

COLOUR MAP (shared with chapter 1, see CHAPTERS.md):
WHITE N / animals / population curves; GREEN births; RED deaths; ORANGE #F29E4C total growth dN/dt;
TEAL #3FB8C0 per-capita rate; GOLD #D4A843 K and the unused fraction (K - N)/K;
BLUE density-independent factors; PURPLE #9A72D6 density-dependent factors. TEXT labels.
Look and helpers follow chapter 1 (and the ap-chi-square house look). All curves are computed from
r_max = 0.2 per year, K = 1,000, N0 = 50, one-year steps N_next = N + dN/dt. Meadow, animals and icons are
schematic; vole, frost and disease numbers are the lesson's invented teaching numbers.
"""
import numpy as np
from bp_style import *

ORANGE = "#F29E4C"
PURPLE = "#9A72D6"
R, K, N0 = 0.2, 1000.0, 50.0
config.background_color = "#0D1421"
PLOT_BOX = (-1.6, 6.75, -2.95, 2.0)


def rate(n, s=0.0):
    return R * (1 - s * n / K)


def yearly_steps(n0=N0, years=30, logistic=False):
    ns = [float(n0)]
    for _ in range(years):
        ns.append(ns[-1] + rate(ns[-1], float(logistic)) * ns[-1])
    return np.array(ns)


NS = yearly_steps()                    # exponential (the J), chapter 1
NL = yearly_steps(logistic=True)       # logistic (the S)
RET = [1200.0]
for _ in range(10):
    RET.append(RET[-1] + R * RET[-1] * (1 - RET[-1] / K))   # return from 1,200


class Plot:
    """Hand-built plain-text axes with a data -> screen map."""
    def __init__(self, box, xr, yr, xticks, yticks, xlabel, ylabel, ysize=24, ytop=.38):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr
        self.parts = VGroup(
            Line([self.x0, self.y0, 0], [self.x1, self.y0, 0], color=TEXT, stroke_width=2),
            Line([self.x0, self.y0, 0], [self.x0, self.y1, 0], color=TEXT, stroke_width=2))
        for val, lab in xticks:
            p = self.pt(val, yr[0])
            self.parts.add(Line(p, p + DOWN * .08, color=TEXT))
            if val != 0 or not any(v == 0 for v, _ in yticks):
                self.parts.add(T(lab, 22).next_to(p, DOWN, buff=.12))
        for val, lab in yticks:
            p = self.pt(xr[0], val)
            self.parts.add(Line(p, p + LEFT * .08, color=TEXT), T(lab, 22).next_to(p, LEFT, buff=.12))
        self.parts.add(T(xlabel, 24).move_to([(self.x0 + self.x1) / 2, self.y0 - .62, 0]),
                       T(ylabel, ysize).move_to([(self.x0 + self.x1) / 2, self.y1 + ytop, 0]))

    def pt(self, x, y):
        return np.array([self.x0 + (x - self.xr[0]) / (self.xr[1] - self.xr[0]) * (self.x1 - self.x0),
                         self.y0 + (y - self.yr[0]) / (self.yr[1] - self.yr[0]) * (self.y1 - self.y0), 0.])


def tplot(xmax=30, box=PLOT_BOX, ylabel="N (individuals)", ytop=.38, ysize=24):
    return Plot(box, (0, xmax), (0, 1200), [(v, str(v)) for v in range(0, xmax + 1, 10)],
                [(v, f"{v:,}") for v in (0, 600, 1200)], "time (years)", ylabel, ysize, ytop)


def pc_plot(box=(-1.6, 6.35, -2.95, 2.0), small=False):
    ys = [(0, "0"), (.1, "0.10"), (.2, "0.20")]
    return Plot(box, (0, 1200), (-.06, .25), [(0, "0"), (600, "600"), (1200, "1,200")], ys,
                "N", "per-capita rate (per year)" if not small else "share per year", 24 if not small else 22)


def hump_plot(box):
    return Plot(box, (0, 1000), (0, 55), [(0, "0"), (500, "500"), (1000, "1,000")],
                [(0, "0"), (25, "25"), (50, "50")], "N", "dN/dt (per year)", 22)


def rmax(size=36, color=TEAL):
    r = M("r", size, color)
    sub = T("max", max(22, size * .58), color)
    sub.next_to(r, RIGHT, buff=.07).shift(DOWN * .14)
    return VGroup(r, sub)


def eq3(size=34):
    frac = M("(K − N)/K", size, GOLD)
    g = VGroup(M("dN/dt", size, ORANGE), M("=", size), rmax(size), M("N", size, WHITE), frac).arrange(RIGHT, buff=.16)
    g.frac = frac
    return g


def animal(r=.11, color=WHITE):
    body = Ellipse(width=r * 2.6, height=r * 1.5, fill_color=color, fill_opacity=1, stroke_width=0)
    head = Dot([r * 1.05, r * .24, 0], radius=r * .65, color=color)
    ear = Dot([r * .65, r * .8, 0], radius=r * .36, color=color)
    tail = Line([-r * 1.1, 0, 0], [-r * 1.9, r * .25, 0], color=color, stroke_width=2)
    eye = Dot([r * 1.35, r * .42, 0], radius=r * .12, color=BG)
    return VGroup(tail, body, head, ear, eye)


def seed(x, y, large=False):
    s = 1.5 if large else 1
    stem = Line([x, y - .25 * s, 0], [x + .04, y + .24 * s, 0], color=GREEN, stroke_width=2)
    heads = VGroup(*[Ellipse(width=.11 * s, height=.18 * s, fill_color=GOLD, fill_opacity=.85,
                             stroke_width=0).move_to([x + .04 + (i % 2) * .09, y + i * .08 * s, 0]) for i in range(3)])
    return VGroup(stem, heads)


def panel(lines, color=TEXT, size=32, width=7.4, fill=.055):
    labels = VGroup(*[T(line, size, color) for line in lines]).arrange(DOWN, buff=.2)
    box = RoundedRectangle(width=width, height=labels.height + .6, corner_radius=.18,
                           color=color, stroke_width=2, fill_color=color, fill_opacity=fill)
    return VGroup(box, labels.move_to(box))


class Meadow(VGroup):
    """The carried world: a meadow cross-section (schematic). Same geometry as chapter 1; the voles' and the
    grass's resting positions are read when they first move, so a meadow can be scaled and moved first."""
    def __init__(self, n=400, closed=False, motion=True, food=6, ws=1.0, cap=72, **kwargs):
        super().__init__(**kwargs)
        self.ws, self.cap = ws, cap
        X = lambda x: -4.65 + (x + 4.65) * ws
        shell = RoundedRectangle(width=3.65 * ws, height=5.35, corner_radius=.3, color="#64768B",
                                 fill_color="#17293A", fill_opacity=1, stroke_width=2).move_to([-4.65, -.05, 0])
        earth = Rectangle(width=3.59 * ws, height=2.8, stroke_width=0, fill_color="#302B30", fill_opacity=1).move_to([-4.65, -1.27, 0])
        self.turf = Rectangle(width=3.59 * ws, height=.52, stroke_width=0, fill_color="#365440", fill_opacity=1).move_to([-4.65, .27, 0])
        self.land = VGroup(shell, earth, self.turf)
        self.land.layout_ok = True
        self.land.set_z_index(-4)
        tunnels = VGroup()
        for x, y in [(-5.55, -.95), (-3.75, -1.5), (-4.65, -2.05)]:
            tunnels.add(RoundedRectangle(width=1.2, height=.55, corner_radius=.25, stroke_color="#6B5B58",
                                         stroke_width=4, fill_color="#111A26", fill_opacity=1).move_to([X(x), y, 0]))
        tunnels.layout_ok = True
        tunnels.set_z_index(-3)
        self.tunnels = tunnels
        self.grass = VGroup()
        for i in range(int(22 * ws)):
            x = X(-6.32) + i * .155
            self.grass.add(Line([x, .5, 0], [x + .07, .8 + (i % 3) * .07, 0], color="#698C67", stroke_width=2))
        self.grass.layout_ok = True
        self.grass.set_z_index(-2)
        self.food = VGroup(*[seed(X(-6.05) + i * .54 * ws, 1.63 + (i % 2) * .16) for i in range(food)])
        self.food.layout_ok = True
        self.food.set_z_index(-1)
        self.voles = self.make_voles(n, motion, ws, cap)
        if motion:
            self.grass.age = 0
            self.grass.bases = None

            def sway(g, dt):
                if g.bases is None:
                    g.bases = [b.get_end().copy() for b in g]
                g.age += dt
                for i, blade in enumerate(g):
                    blade.put_start_and_end_on(blade.get_start(), g.bases[i] + RIGHT * .025 * np.sin(g.age * .9 + i * .3))
            self.grass.add_updater(sway)
        self.counter = T(f"N = {n:,} voles", 29, WHITE).move_to([-4.65, 3.15, 0])
        self.tag = T("schematic", 22).move_to([-4.65, -3.12, 0])
        self.invented = T("invented numbers", 22).move_to([-4.65, -3.53, 0])
        self.add(self.land, tunnels, self.grass, self.food, self.voles, self.counter, self.tag, self.invented)
        self.ring = RoundedRectangle(width=3.95 * ws, height=5.65, corner_radius=.45, color=WHITE, stroke_width=1.7).move_to([-4.65, -.05, 0])
        self.ring.layout_ok = True
        self.closed_label = T("closed population", 22).move_to([-4.65, -2.53, 0])
        for label in (self.counter, self.tag, self.invented, self.closed_label):
            label.set_z_index(3)
        if closed:
            self.add(self.ring, self.closed_label)

    @staticmethod
    def make_voles(n, motion=True, ws=1.0, cap=72):
        voles = VGroup()
        count = max(5, min(cap, int(n / 10)))
        cols = 12 if count > 48 else 8
        dx = 2.9 * ws / (cols - 1)
        for i in range(count):
            col, row = i % cols, i // cols
            y = 1.18 - row * .44 if row < 3 else -.65 - (row - 3) * .48
            v = animal(.092).move_to([-4.65 + (-6.03 + 4.65) * ws + col * dx, y + (i % 3) * .025, 0])
            voles.add(v)
            if motion:
                v.age = 0
                v.base = None

                def scurry(m, dt, phase=i * .9):
                    if m.base is None:
                        m.base = m.get_center().copy()
                    m.age += dt
                    m.move_to(m.base + RIGHT * .035 * np.sin(m.age * 1.3 + phase))
                v.add_updater(scurry)
        voles.layout_ok = True
        voles.set_z_index(1)
        return voles

    def change_n(self, n, suffix="voles"):
        return T(f"N = {n:,} {suffix}", 29, WHITE).move_to(self.counter)

    def restock(self, n):
        """Animations that swap the crowd for one of n voles (and update the counter)."""
        new = self.make_voles(n, True, self.ws, self.cap)
        old = self.voles
        self.voles = new
        return [FadeOut(old), FadeIn(new), Transform(self.counter, self.change_n(n))]


# ---------------------------------------------------------------- pieces shared by several scenes
def j_group(p, opacity=1.0):
    n = 17
    line = VMobject(stroke_color=WHITE, stroke_width=4, fill_opacity=0)
    line.set_points_as_corners([p.pt(i, NS[i]) for i in range(n + 1)])
    dots = VGroup(*[Dot(p.pt(i, NS[i]), radius=.045, color=WHITE) for i in range(n + 1)])
    t = 17 + (1200 - NS[17]) / (NS[18] - NS[17])
    out = Line(p.pt(17, NS[17]), p.pt(t, 1200), color=WHITE, stroke_width=4)
    line.set_stroke(opacity=opacity)
    out.set_stroke(opacity=opacity)
    dots.set_fill(opacity=opacity)
    return VGroup(line, dots, out)


def s_group(p, upto=30, dot_r=.045):
    line = VMobject(stroke_color=WHITE, stroke_width=4, fill_opacity=0)
    line.set_points_as_corners([p.pt(i, NL[i]) for i in range(upto + 1)])
    dots = VGroup(*[Dot(p.pt(i, NL[i]), radius=dot_r, color=WHITE) for i in range(upto + 1)])
    return VGroup(line, dots)


def k_hline(p, xmax):
    return DashedLine(p.pt(0, 1000), p.pt(xmax, 1000), color=GOLD, stroke_width=4, dash_length=.16)


def computed_tag(lines=("computed: yearly steps", "(an approximation)")):
    g = VGroup(*[T(s, 22) for s in lines])
    return g.arrange(DOWN, aligned_edge=LEFT, buff=.08)


def params_tag():
    a = VGroup(rmax(24), T("= 0.2 per year", 22, TEAL)).arrange(RIGHT, buff=.1)
    return VGroup(T("computed: yearly steps", 22), T("(an approximation)", 22), a,
                  T("K = 1,000, N0 = 50", 22)).arrange(DOWN, aligned_edge=LEFT, buff=.07)


def percap_state():
    pc = pc_plot()
    tilt = Line(pc.pt(0, .2), pc.pt(1200, -.04), color=TEAL, stroke_width=6)
    zero = DashedLine(pc.pt(0, 0), pc.pt(1200, 0), color=TEXT, stroke_width=1.5, dash_length=.12).set_opacity(.5)
    kline = DashedLine(pc.pt(1000, -.06), pc.pt(1000, .25), color=GOLD, stroke_width=4, dash_length=.16)
    klab = VGroup(T("K = 1,000", 26, GOLD), T("carrying capacity", 24, GOLD)).arrange(DOWN, aligned_edge=RIGHT, buff=.08)
    klab.move_to([pc.pt(1000, 0)[0] - .2 - klab.width / 2, 1.5, 0])
    return pc, tilt, zero, kline, klab


def strip(nv, x0=-1.5, w=6.0, y=3.15, h=.42, over_color=WHITE):
    """K as a GOLD outline bar; N fills it from the left (WHITE); what is unused glows GOLD at low opacity."""
    nv = max(nv, 1.0)
    fill_w = min(nv, K) / K * w
    unused_w = max(w - fill_w, .001)
    over_w = max((nv - K) / K * w, .001)
    fill = Rectangle(width=fill_w, height=h, stroke_width=0, fill_color=WHITE, fill_opacity=.9).move_to([x0 + fill_w / 2, y, 0])
    unused = Rectangle(width=unused_w, height=h, stroke_width=0, fill_color=GOLD, fill_opacity=.28).move_to([x0 + fill_w + unused_w / 2, y, 0])
    over = Rectangle(width=over_w, height=h, stroke_width=0, fill_color=over_color, fill_opacity=.9 if nv > K else 0).move_to([x0 + w + over_w / 2, y, 0])
    outline = Rectangle(width=w, height=h, stroke_color=GOLD, stroke_width=3, fill_opacity=0).move_to([x0 + w / 2, y, 0])
    g = VGroup(unused, fill, over, outline)
    g.layout_ok = True
    return g


def countdown(x, y, tracker, secs=5):
    ring = always_redraw(lambda: Arc(radius=.42, start_angle=PI / 2, angle=-TAU * max(.001, 1 - tracker.get_value() / secs),
                                     color=TEXT, stroke_width=6).move_to([x, y, 0]))
    base = Circle(radius=.42, color=TEXT, stroke_width=1.5).set_opacity(.3).move_to([x, y, 0])
    return VGroup(base, ring)


# ---------------------------------------------------------------- two meadows (frost and disease scenes)
PCX = 3.6


def pair(nl=200, nr=800, motion=True, cx=PCX):
    ms = []
    for n, x in ((nl, -cx), (nr, cx)):
        m = Meadow(n, motion=motion, food=3, ws=1.35, cap=90)
        m.remove(m.tag, m.invented, m.counter)
        m.scale(.95).move_to([x, .6, 0])
        c = T(f"N = {n:,}", 36, WHITE).move_to([x, 3.5, 0])
        ms.append((m, c))
    return ms


def stage_tag():
    return T("schematic · invented numbers", 22).move_to([0, -3.62, 0])


def crystals(cx, cy=.5, w=2.9, h=4.4, n=12, seed_=1):
    rng = np.random.RandomState(seed_)
    g = VGroup()
    for _ in range(n):
        s = rng.uniform(.09, .15)
        c = VGroup(*[Line(np.array([np.cos(a), np.sin(a), 0]) * s, -np.array([np.cos(a), np.sin(a), 0]) * s,
                          color=BLUE, stroke_width=2.5) for a in (0, PI / 3, 2 * PI / 3)])
        c.move_to([cx + rng.uniform(-w / 2, w / 2), cy + rng.uniform(-h / 2, h / 2), 0])
        c.v = rng.uniform(.25, .5)
        c.ph = rng.uniform(0, 6)
        c.age = 0

        def drift(m, dt, cy=cy, h=h):
            m.age += dt
            m.shift(DOWN * m.v * dt + RIGHT * .12 * dt * np.sin(m.age + m.ph))
            if m.get_y() < cy - h / 2:
                m.shift(UP * h)
        c.add_updater(drift)
        g.add(c)
    g.layout_ok = True
    g.set_z_index(2)
    return g


def dying(m, frac, idx_offset=0):
    """Return the animation that fades `frac` of a meadow's voles (they died)."""
    k = int(round(len(m.voles) * frac))
    chosen = [m.voles[(i * len(m.voles)) // max(k, 1) % len(m.voles)] for i in range(k)]
    uniq = list(dict.fromkeys(chosen))
    return [v.animate.set_opacity(.1) for v in uniq]


def tally_text(txt, color=RED, x=0.0, y=-2.6, size=36):
    return T(txt, size, color).move_to([x, y, 0])


# ================================================================= scenes
class S00Title(TitleCard):
    TITLE = "The Brake"
    LESSON = "Population Growth with the Formula Sheet"

    def construct(self):
        self.add(Meadow(1000, closed=True))
        lesson = T(self.LESSON, 31).move_to([2.3, 1.6, 0])
        title = T("The Brake", 84, font=TITLE_FONT).move_to([2.3, 0.15, 0])
        self.add(lesson, title, Line([.5, -1.0, 0], [4.1, -1.0, 0], color=GOLD, stroke_width=4))
        self.wait(2)


class S01Question(SpokenScene):
    def construct(self):
        w = Meadow(900, closed=True)
        p = tplot()
        self.add(w)
        self.at("Last time")
        self.play(FadeIn(p.parts), run_time=.5)
        j = j_group(p)
        tag = computed_tag().move_to([.6, 1.0, 0])
        self.play(Create(j[0]), FadeIn(j[1]), Create(j[2]), FadeIn(tag), run_time=2.2)
        self.at("No real population")
        self.play(Indicate(w.voles, color=WHITE, scale_factor=1.03), run_time=.9)
        self.at("What could bend")
        q = panel(["What bends the J?"], TEXT, 40, 6.6).move_to([2.4, 3.15, 0])
        self.play(FadeIn(q, shift=DOWN * .2), run_time=.6)
        self.finish()


class S02Crowding(SpokenScene):
    def construct(self):
        w = Meadow(300, closed=True)
        self.add(w)
        self.at("As the meadow fills")
        self.play(*w.restock(900), run_time=1.2)
        hero = animal(1.05).move_to([2.6, 1.0, 0])
        self.at("each vole gets less")
        self.play(FadeIn(hero, shift=UP * .2), FadeOut(w.food[3:]), run_time=.9)
        self.at("space")
        self.play(Indicate(w.voles, color=WHITE, scale_factor=1.02), run_time=.8)
        g0 = Arrow([.2, -.7, 0], [.2, 2.0, 0], color=GREEN, buff=0, stroke_width=9, max_tip_length_to_length_ratio=.25)
        gl = T("births per vole", 28, GREEN).move_to([.3, -1.2, 0])
        r0 = Arrow([5.2, -.7, 0], [5.2, -.1, 0], color=RED, buff=0, stroke_width=9, max_tip_length_to_length_ratio=.4)
        rl = T("deaths per vole", 28, RED).move_to([5.1, -1.2, 0])
        self.at("Births per vole")
        self.play(GrowArrow(g0), FadeIn(gl), run_time=.45)
        self.play(Transform(g0, Arrow([.2, -.7, 0], [.2, .1, 0], color=GREEN, buff=0, stroke_width=9, max_tip_length_to_length_ratio=.4)), run_time=.8)
        self.at("deaths per vole")
        self.play(GrowArrow(r0), FadeIn(rl), run_time=.4)
        self.play(Transform(r0, Arrow([5.2, -.7, 0], [5.2, 2.0, 0], color=RED, buff=0, stroke_width=9, max_tip_length_to_length_ratio=.25)), run_time=.8)
        self.at("or both")
        self.play(Indicate(g0, color=GREEN), Indicate(r0, color=RED), run_time=.8)
        self.finish()


class S03Tilt(SpokenScene):
    def construct(self):
        w = Meadow(900, closed=True, food=3)
        p = tplot()
        j = j_group(p)
        self.add(w, p.parts, j, computed_tag().move_to([.6, 1.0, 0]))
        self.play(j.animate.set_opacity(.18), run_time=.6)
        pc, tilt, zero, kline, klab = percap_state()
        flat = Line(pc.pt(0, .2), pc.pt(1200, .2), color=TEAL, stroke_width=6)
        self.at("each")
        self.play(FadeOut(p.parts), FadeOut(j), FadeOut(self.mobjects[-1]), FadeIn(pc.parts), FadeIn(zero), run_time=.6)
        self.play(Create(flat), run_time=.8)
        self.at("tilts")
        self.play(Transform(flat, tilt), run_time=1.4)
        tag = VGroup(T("the logistic model", 26), T("assumes a", 26), T("straight line", 26)).arrange(DOWN, buff=.06).move_to([3.2, .35, 0])
        self.at("straight line")
        self.play(FadeIn(tag), run_time=.5)
        self.at("to zero")
        dot = Dot(pc.pt(1000, 0), radius=.13, color=GOLD)
        self.play(FadeIn(dot, scale=2), run_time=.5)
        self.at("called")
        self.play(Create(kline), FadeIn(klab[0]), run_time=.8)
        self.at("carrying capacity")
        self.play(FadeIn(klab[1]), run_time=.5)
        self.at("meadows resources")
        self.play(Indicate(w.food, color=GOLD, scale_factor=1.15), run_time=.9)
        self.finish()


class S04Fraction(SpokenScene):
    def construct(self):
        w = Meadow(900, closed=True, food=3)
        w.remove(w.counter)
        pc, tilt, zero, kline, klab = percap_state()
        old = VGroup(pc.parts, tilt, zero, kline, klab)
        self.add(w, old)
        nt = ValueTracker(1)
        X0, W, Y, H = -1.5, 7.6, .55, 1.3
        bar = always_redraw(lambda: strip(nt.get_value(), X0, W, Y, H))
        klabel = T("K = 1,000", 36, GOLD).move_to([X0 + W / 2, 1.65 + .35, 0])
        e = eq3(36).move_to([2.3, 3.15, 0])
        nlab = always_redraw(lambda: T(f"N = {nt.get_value():.0f}", 40, WHITE).move_to([X0 + 1.1, -.55, 0]))
        flab = T("(K − N)/K: unused fraction", 32, GOLD).move_to([X0 + W / 2, -1.45, 0])
        val = always_redraw(lambda: M(f"{(K - nt.get_value()) / K:.2f}", 72, GOLD).move_to([X0 + W / 2, -2.55, 0]))
        self.add(bar)
        self.play(FadeOut(old), FadeIn(klabel), run_time=.9)
        self.at("one fraction")
        self.play(Write(e), run_time=1.0)
        self.at("minus n over")
        self.play(Create(SurroundingRectangle(e.frac, color=GOLD, buff=.1)), nt.animate.set_value(100), run_time=1.0)
        self.add(nlab)
        self.at("part of the")
        self.add(val)
        self.play(FadeIn(flab), run_time=.6)
        self.at("carrying capacity")
        self.play(nt.animate.set_value(500), run_time=.9)
        self.at("still unused")
        self.play(nt.animate.set_value(900), run_time=.9)
        self.finish()


class S05Share(SpokenScene):
    def construct(self):
        w = Meadow(900, closed=True, food=3)
        w.remove(w.counter)
        pc, tilt, zero, kline, klab = percap_state()
        self.add(w, pc.parts, tilt, zero, kline)
        nt = ValueTracker(500)
        bar = always_redraw(lambda: strip(nt.get_value(), -1.5, 6.0, 3.15, .42))
        kk = T("K", 28, GOLD).move_to([4.5, 3.62, 0])
        nn = T("N", 28, WHITE).move_to([-1.5 + .12, 3.62, 0])
        dot = always_redraw(lambda: Dot(pc.pt(nt.get_value(), rate(nt.get_value(), 1)), radius=.15, color=TEAL).set_z_index(5))
        formula = VGroup(rmax(28), M("×", 28), M("(K − N)/K", 28, GOLD), M("=", 28), T("share", 28, TEAL)).arrange(RIGHT, buff=.14).move_to([1.5, 1.7, 0])

        def readout():
            n = nt.get_value()
            lines = [M(f"unused  {(K - n) / K:.2f}", 28, GOLD), M(f"share   {rate(n, 1):.2f}", 28, TEAL)]
            if n <= 100:
                lines.append(VGroup(T("nearly", 26, TEAL), rmax(26)).arrange(RIGHT, buff=.16))
            elif n >= 999:
                lines.append(T("no growth per vole", 26, TEAL))
            return VGroup(*lines).arrange(DOWN, aligned_edge=LEFT, buff=.12).move_to([2.9, .5, 0])
        ro = always_redraw(readout)
        self.at("Multiply")
        self.add(bar, dot)
        self.play(FadeIn(kk), FadeIn(nn), FadeIn(formula), run_time=.8)
        self.at("by that unused")
        self.play(Indicate(formula[2], color=GOLD, scale_factor=1.1), run_time=.7)
        self.at("each voles share")
        self.add(ro)
        self.play(Indicate(formula[4], color=TEAL, scale_factor=1.2), run_time=.8)
        self.at("With few voles")
        self.play(nt.animate.set_value(50), run_time=1.4)
        self.at("At K")
        self.play(nt.animate.set_value(1000), run_time=1.2)
        self.finish()


class S06Scurve(SpokenScene):
    def construct(self):
        w = Meadow(50, closed=True, food=3)
        p = tplot()
        j = j_group(p, .15)
        kl = k_hline(p, 30)
        klab = T("K = 1,000", 26, GOLD).move_to(p.pt(3.5, 1000) + UP * .32)
        tag = params_tag().move_to([.7, -.1, 0])
        self.add(w, p.parts, j, kl, klab, tag)
        self.add(Dot(p.pt(0, NL[0]), radius=.06, color=WHITE))
        self.at("one year at a time")
        self.steps(p, w, 1, 5, 1.7)
        self.at("climbs")
        self.steps(p, w, 6, 11, .8)
        self.at("steepens")
        self.steps(p, w, 12, 17, .8)
        self.at("then bends")
        self.steps(p, w, 18, 30, 1.3)
        self.at("That is the")
        lab = T("S-curve: logistic", 40).move_to([4.3, -1.9, 0])
        lab.layout_ok = True
        self.play(FadeIn(lab, shift=UP * .15), run_time=.6)
        self.finish()

    def steps(self, p, w, a, b, total):
        anims = []
        for i in range(a, b + 1):
            seg = Line(p.pt(i - 1, NL[i - 1]), p.pt(i, NL[i]), color=WHITE, stroke_width=4)
            parts = [Create(seg), FadeIn(Dot(p.pt(i, NL[i]), radius=.05, color=WHITE))]
            anims.append(AnimationGroup(*parts))
        self.play(LaggedStart(*anims, lag_ratio=1.0), Transform(w.counter, w.change_n(round(NL[b]))), run_time=total)
        for y in (5, 10, 15, 20, 25, 30):
            if a <= y <= b:
                pos = DL if y == 30 else (DOWN if y == 25 else DR)
                self.add(T(f"{NL[y]:,.0f}", 24, WHITE).next_to(p.pt(y, NL[y]), pos, buff=.1).shift((DOWN * .15 + LEFT * .1) if y == 30 else (DOWN * .1 if y == 25 else ORIGIN)))


class S07Hump(SpokenScene):
    def construct(self):
        w = Meadow(956, closed=True, food=3)
        pa = tplot(30, (-1.5, 2.2, -2.95, 2.0))
        s = s_group(pa)
        kl = k_hline(pa, 30)
        e = eq3(32).move_to([2.3, 3.4, 0])
        ktag = T("K", 24, GOLD).move_to(pa.pt(30, 1000) + RIGHT * .22)
        ctag = T("computed", 22).move_to([-.55, 1.55, 0])
        self.add(w, pa.parts, s, kl, e, ktag, ctag)
        ph = hump_plot((3.7, 6.7, -2.95, 2.0))
        self.at("Now plot")
        self.play(FadeIn(ph.parts), run_time=.8)
        c1 = VMobject(stroke_color=ORANGE, stroke_width=6, fill_opacity=0)
        c1.set_points_as_corners([ph.pt(n, R * n * (1000 - n) / 1000) for n in np.linspace(0, 500, 41)])
        c2 = VMobject(stroke_color=ORANGE, stroke_width=6, fill_opacity=0)
        c2.set_points_as_corners([ph.pt(n, R * n * (1000 - n) / 1000) for n in np.linspace(500, 1000, 41)])
        kv = DashedLine(ph.pt(1000, 0), ph.pt(1000, 55), color=GOLD, stroke_width=4, dash_length=.14)
        self.at("It rises")
        self.play(Create(c1, rate_func=linear), run_time=1.0)
        peak = Dot(ph.pt(500, 50), radius=.1, color=ORANGE)
        self.at("half of")
        link = DashedLine(ph.pt(500, 50), pa.pt(15.5, 498), color=ORANGE, stroke_width=3, dash_length=.1)
        spot = Dot(pa.pt(15.5, 498), radius=.11, color=ORANGE)
        self.play(FadeIn(peak, scale=2), Create(link), FadeIn(spot), run_time=.9)
        tags = VGroup(T("K/2 = 500", 22, ORANGE), VGroup(T("peak:", 22, ORANGE), T("50 per year", 22, ORANGE)).arrange(DOWN, buff=.04)).arrange(DOWN, buff=.35).move_to(ph.pt(500, 15))
        self.at("falls back")
        self.play(Create(c2, rate_func=linear), run_time=1.0)
        self.play(Create(kv), FadeIn(tags), run_time=.6)
        self.finish()


class S08Why(SpokenScene):
    def construct(self):
        w = Meadow(956, closed=True, food=3)
        pa = tplot(30, (-1.5, 2.2, -2.95, 2.0))
        s = s_group(pa)
        ph = hump_plot((3.7, 6.7, -2.95, 2.0))
        pts = [ph.pt(n, R * n * (1000 - n) / 1000) for n in np.linspace(0, 1000, 81)]
        curve = VMobject(stroke_color=ORANGE, stroke_width=6, fill_opacity=0)
        curve.set_points_as_corners(pts)
        kv = DashedLine(ph.pt(1000, 0), ph.pt(1000, 55), color=GOLD, stroke_width=4, dash_length=.14)
        e = eq3(32).move_to([2.3, 3.4, 0])
        ktag = T("K", 24, GOLD).move_to(pa.pt(30, 1000) + RIGHT * .22)
        ctag = T("computed", 22).move_to([-.55, 1.55, 0])
        self.add(w, pa.parts, s, k_hline(pa, 30), e, ph.parts, curve, kv, ktag, ctag)
        old = VGroup(pa.parts, s, self.mobjects[3], ktag, ctag)
        d1 = Dot(ph.pt(100, 18), radius=.12, color=ORANGE)
        d2 = Dot(ph.pt(900, 18), radius=.12, color=ORANGE)
        l1 = T("N = 100", 22, WHITE)
        l1.move_to([4.12 + l1.width / 2, -1.6, 0])
        l2 = T("N = 900", 22, WHITE)
        l2.move_to([6.36 - l2.width / 2, -2.15, 0])
        both = T("18 per year", 22, ORANGE).move_to([ph.pt(500, 0)[0], -1.05, 0])

        def group(nv, title, share, hs, step, x, y):
            voles = VGroup(*[animal(.1).move_to([x + (i - (nv - 1) / 2) * step, y, 0]) for i in range(nv)])
            bars = VGroup(*[Rectangle(width=.2 if nv > 5 else .34, height=hs, stroke_width=0, fill_color=TEAL, fill_opacity=.95)
                            .move_to([x + (i - (nv - 1) / 2) * step, y + .25 + hs / 2, 0]) for i in range(nv)])
            lab = T(title, 26, TEXT).move_to([x, y - .5, 0])
            sh = T(f"each vole's share: {share}", 24, TEAL).move_to([x, y + .25 + hs + .32, 0])
            g = VGroup(voles, bars, lab, sh)
            g.layout_ok = True
            return g
        gA = group(3, "few voles", "0.18", 1.4, .9, 0.5, .25)
        gB = group(9, "many voles", "0.02", .16, .36, 0.5, -1.7)
        self.at("Few voles")
        self.play(FadeOut(old), FadeIn(gA), FadeIn(d1), FadeIn(l1), run_time=.9)
        self.at("many voles")
        self.play(FadeIn(gB), FadeIn(d2), FadeIn(l2), run_time=.9)
        self.at("the same small total")
        self.play(Create(DashedLine(ph.pt(100, 18), ph.pt(900, 18), color=ORANGE, stroke_width=3, dash_length=.1)),
                  FadeIn(both), Indicate(d1, color=ORANGE), Indicate(d2, color=ORANGE), run_time=.9)
        self.finish()


# ---- N above K: the shared state of scenes 9-11 (time axis 0-40 so the return to K fits on the plot)
def wave_world(motion=True, nt_val=956):
    w = Meadow(1200 if nt_val > 1000 else 900, closed=True, motion=motion, food=3)
    p = tplot(40)
    s = s_group(p)
    kl = k_hline(p, 40)
    klab = T("K = 1,000", 24, GOLD).move_to(p.pt(36.5, 1000) + DOWN * .42)
    return w, p, s, kl, klab


class S09Question(SpokenScene):
    def construct(self):
        w, p, s, kl, klab = wave_world(nt_val=956)
        nt = ValueTracker(956)
        bar = always_redraw(lambda: strip(nt.get_value()))
        kk = T("K", 28, GOLD).move_to([4.5, 3.62, 0])
        w.counter.add_updater(lambda m: m.become(w.change_n(int(round(nt.get_value())))))
        self.add(w, p.parts, s, kl, klab, bar, kk)
        self.at("one time wave")
        self.play(w.ring.animate.set_stroke(opacity=.2), run_time=.4)
        incoming = VGroup(*[animal(.1).move_to([-6.45, 1.0 - (i % 4) * .5, 0]).shift(RIGHT * (i // 4) * .3) for i in range(8)])
        lab = T("wave of newcomers", 22).move_to([-4.65, -2.53, 0])
        self.play(FadeIn(incoming), FadeOut(w.closed_label), FadeIn(lab), run_time=.5)
        self.play(incoming.animate.shift(RIGHT * 2.0).set_opacity(.0), run_time=.7)
        self.at("pushes the meadow above")
        jump = Dot(p.pt(30, 1200), radius=.1, color=WHITE)
        seg = DashedLine(p.pt(30, NL[30]), p.pt(30, 1200), color=WHITE, stroke_width=3, dash_length=.1)
        self.play(nt.animate.set_value(1200), Create(seg), FadeIn(jump, scale=2), run_time=1.0)
        self.at("Then no more arrive")
        self.play(w.ring.animate.set_stroke(opacity=1), run_time=.6)
        self.at("What does the equation")
        q = panel(["Predict: N = 1,200,", "above K. What next?"], TEXT, 28, 4.8).move_to([4.2, -2.0, 0])
        self.play(FadeIn(q, shift=UP * .2), run_time=.6)
        self.finish()


def wave_hold(motion=True):
    w, p, s, kl, klab = wave_world(motion=motion, nt_val=1200)
    seg = DashedLine(p.pt(30, NL[30]), p.pt(30, 1200), color=WHITE, stroke_width=3, dash_length=.1)
    jump = Dot(p.pt(30, 1200), radius=.1, color=WHITE)
    bar = strip(1200)
    kk = T("K", 28, GOLD).move_to([4.5, 3.62, 0])
    lab = T("wave of newcomers", 22).move_to([-4.65, -2.53, 0])
    q = panel(["Predict: N = 1,200,", "above K. What next?"], TEXT, 28, 4.8).move_to([4.2, -2.0, 0])
    w.remove(w.closed_label)
    return w, p, s, kl, klab, seg, jump, bar, kk, lab, q


class S10Predict(Scene):
    def construct(self):
        self.camera.background_color = BG
        w, p, s, kl, klab, seg, jump, bar, kk, lab, q = wave_hold()
        self.add(w, p.parts, s, kl, klab, seg, jump, bar, kk, lab, q)
        t = ValueTracker(0)
        ring = countdown(0.0, .6, t)
        self.add(ring)
        self.play(t.animate.set_value(5), run_time=5, rate_func=linear)


class S11Reveal(SpokenScene):
    def construct(self):
        w, p, s, kl, klab, seg, jump, _, kk, lab, q = wave_hold()
        nt = ValueTracker(1200)
        bar = always_redraw(lambda: strip(nt.get_value()))
        w.remove(w.counter)
        counter = always_redraw(lambda: w.change_n(int(round(nt.get_value()))))
        self.add(w, counter, p.parts, s, kl, klab, seg, jump, bar, kk, lab, q)
        over = DashedLine([4.5, 2.85, 0], [4.5, 3.4, 0], color=GOLD, stroke_width=4, dash_length=.08)
        neg = M("(K − N)/K = −0.2", 28, GOLD).move_to([4.4, -.5, 0])
        grow = VGroup(M("dN/dt = −48", 30, ORANGE), T("per year", 28, ORANGE)).arrange(RIGHT, buff=.15).move_to([4.4, -1.25, 0])
        self.at("The unused fraction")
        self.play(FadeOut(q), FadeOut(lab), Create(over), FadeIn(neg), run_time=.8)
        self.at("so growth turns")
        self.play(FadeIn(grow), run_time=.5)
        self.play(Indicate(grow, color=ORANGE, scale_factor=1.05), run_time=.4)
        self.at("Deaths outnumber")
        db = VGroup(M("D", 44, RED), M(">", 44), M("B", 44, GREEN)).arrange(RIGHT, buff=.2).move_to([4.4, -2.0, 0])
        self.play(FadeIn(db), run_time=.5)
        tag = VGroup(T("one-year steps:", 22), T("an approximation", 22)).arrange(DOWN, buff=.05).move_to([-.3, .25, 0])
        self.at("the population falls")
        self.play(FadeIn(tag), run_time=.4)
        for i in range(1, 9):
            seg_i = Line(p.pt(29 + i, RET[i - 1]) if i > 1 else p.pt(30, 1200), p.pt(30 + i, RET[i]), color=WHITE, stroke_width=4)
            self.play(nt.animate.set_value(RET[i]), Create(seg_i), FadeIn(Dot(p.pt(30 + i, RET[i]), radius=.06, color=WHITE)),
                      run_time=.27, rate_func=linear)
            if i == 3:
                self.play(FadeOut(neg), FadeOut(grow), FadeOut(db), run_time=.01)
        self.at("K is a level")
        final = VGroup(T("K is a level,", 44), T("not a ceiling", 44)).arrange(DOWN, buff=.15).move_to([4.4, -1.4, 0])
        self.play(FadeIn(final, shift=UP * .15), Indicate(kl, color=GOLD), run_time=.8)
        self.at("not a ceiling")
        self.play(Indicate(final[1], color=GOLD, scale_factor=1.08), run_time=.8)
        self.finish()


def frost_fields():
    return crystals(-PCX, .6, 4.4, 5.0, 14, 1), crystals(PCX, .6, 4.4, 5.0, 14, 2)


def die_now(m):
    k = int(round(len(m.voles) * .3))
    seen = []
    for i in range(k):
        v = m.voles[(i * len(m.voles)) // max(k, 1) % len(m.voles)]
        if v not in seen:
            v.set_opacity(.1)
            seen.append(v)


def frost_card():
    return panel(["Predict: did crowding make the frost deadlier?"], TEXT, 28, 10.2).move_to([0, -3.2, 0])


class S12Frost(SpokenScene):
    def construct(self):
        (ma, ca), (mb, cb) = pair()
        tag = stage_tag()
        self.add(ma, mb, ca, cb)
        self.at("puts on the")
        self.play(FadeIn(tag), run_time=.4)
        fa, fb = frost_fields()
        self.at("A late frost")
        self.play(FadeIn(fa), FadeIn(fb), run_time=1.0)
        ta = tally_text("60 of 200 died", RED, -PCX, -2.3, 34)
        tb = tally_text("240 of 800 died", RED, PCX, -2.3, 34)
        self.at("More voles die")
        self.play(*dying(ma, .3), *dying(mb, .3), FadeIn(ta), FadeIn(tb), run_time=1.6)
        self.at("Did crowding make")
        self.play(FadeIn(frost_card(), shift=UP * .15), FadeOut(tag), run_time=.6)
        self.finish()


class S13Predict(Scene):
    def construct(self):
        self.camera.background_color = BG
        (ma, ca), (mb, cb) = pair()
        die_now(ma)
        die_now(mb)
        ta = tally_text("60 of 200 died", RED, -PCX, -2.3, 34)
        tb = tally_text("240 of 800 died", RED, PCX, -2.3, 34)
        fa, fb = frost_fields()
        t = ValueTracker(0)
        ring = countdown(6.2, -3.2, t)
        self.add(ma, mb, ca, cb, ta, tb, frost_card(), fa, fb, ring)
        self.play(t.animate.set_value(5), run_time=5, rate_func=linear)


class S14Independent(SpokenScene):
    def construct(self):
        (ma, ca), (mb, cb) = pair()
        die_now(ma)
        die_now(mb)
        ta = tally_text("60 of 200 died", RED, -PCX, -2.3, 34)
        tb = tally_text("240 of 800 died", RED, PCX, -2.3, 34)
        fa, fb = frost_fields()
        q = frost_card()
        self.add(ma, mb, ca, cb, ta, tb, q, fa, fb)
        pa = tally_text("30%", TEAL, -PCX, -2.3, 54)
        pb = tally_text("30%", TEAL, PCX, -2.3, 54)
        self.play(FadeOut(q), Transform(ta, pa), Transform(tb, pb), run_time=1.1)
        self.at("the same fraction")
        self.play(Indicate(ta, color=TEAL, scale_factor=1.15), Indicate(tb, color=TEAL, scale_factor=1.15), run_time=.9)
        self.at("density independent")
        stamp = panel(["density-independent: same fraction at any density"], BLUE, 28, 10.4, fill=.12).move_to([0, -3.2, 0])
        stamp.set_z_index(6)
        self.play(FadeIn(stamp, scale=1.05), run_time=.7)
        self.at("Frost, flood")
        flake = VGroup(*[Line(np.array([np.cos(a), np.sin(a), 0]) * .3, -np.array([np.cos(a), np.sin(a), 0]) * .3, color=BLUE, stroke_width=4) for a in (0, PI / 3, 2 * PI / 3)])
        frost = VGroup(flake, T("frost", 26, BLUE)).arrange(RIGHT, buff=.2)
        wave = VGroup(*[FunctionGraph(lambda x: .08 * np.sin(8 * x), x_range=[-.3, .3], color=BLUE, stroke_width=4).shift(UP * dy) for dy in (-.12, .12)])
        flood = VGroup(wave, T("flood", 26, BLUE)).arrange(RIGHT, buff=.2)
        flame = Polygon([0, .38, 0], [.18, .07, 0], [.15, -.2, 0], [0, -.3, 0], [-.15, -.2, 0], [-.2, .05, 0],
                        stroke_color=BLUE, stroke_width=4, fill_color=BLUE, fill_opacity=.25).round_corners(.08)
        fire = VGroup(flame, T("fire", 26, BLUE)).arrange(RIGHT, buff=.2)
        icons = VGroup(frost, flood, fire).arrange(DOWN, aligned_edge=LEFT, buff=.5).move_to([0, .9, 0])
        usually = T("usually", 26, BLUE).move_to([0, 2.5, 0])
        icons.set_z_index(6)
        usually.set_z_index(6)
        self.play(FadeIn(icons[0]), run_time=.4)
        self.play(FadeIn(icons[1]), run_time=.4)
        self.play(FadeIn(icons[2]), FadeIn(usually), run_time=.5)
        self.finish()


class S15Dependent(SpokenScene):
    def construct(self):
        (ma, ca), (mb, cb) = pair()
        tag = stage_tag()
        self.add(ma, mb, ca, cb, tag)
        rng = np.random.RandomState(7)

        def specks(cx, n):
            g = VGroup()
            for _ in range(n):
                d = Dot([cx + rng.uniform(-2.1, 2.1), .6 + rng.uniform(-1.8, 2.1), 0], radius=.07, color=PURPLE)
                d.base = d.get_center().copy()
                d.age = 0
                d.ph = rng.uniform(0, 6)
                d.add_updater(lambda m, dt: (setattr(m, "age", m.age + dt), m.move_to(m.base + np.array([.06 * np.sin(m.age * 2 + m.ph), .06 * np.cos(m.age * 1.7 + m.ph), 0]))))
                g.add(d)
            g.layout_ok = True
            g.set_z_index(2)
            return g
        sa, sb = specks(-PCX, 6), specks(PCX, 40)
        self.at("invented disease")
        self.play(FadeIn(sa, lag_ratio=.2), FadeIn(sb, lag_ratio=.05), run_time=1.6)
        self.at("where voles are")
        self.play(Indicate(sb, color=PURPLE, scale_factor=1.03), run_time=.8)
        ra = VGroup(T("8 deaths", 24, RED), T("0.04 deaths per vole per year", 24, TEAL)).arrange(DOWN, buff=.05).move_to([-PCX, -2.37, 0])
        rb = VGroup(T("128 deaths", 24, RED), T("0.16 deaths per vole per year", 24, TEAL)).arrange(DOWN, buff=.05).move_to([PCX, -2.37, 0])
        self.at("The fraction it kills")
        self.play(FadeIn(ra), FadeIn(rb), run_time=.8)
        box = (-.55, .7, -.6, 1.9)
        mp = Plot(box, (0, 1000), (0, .2), [(0, "0"), (1000, "1,000")], [(0, "0"), (.2, "0.2")], "N", "deaths per vole", 22, .32)
        mp_line = Line(mp.pt(0, 0), mp.pt(900, .18), color=TEAL, stroke_width=5)
        self.at("rises with density")
        self.play(FadeIn(mp.parts), Create(mp_line), run_time=1.2)
        st = panel(["density-dependent: fraction killed rises with density"], PURPLE, 28, 10.6, fill=.12).move_to([0, -3.3, 0])
        st.set_z_index(6)
        self.at("That is density")
        self.play(FadeOut(tag), FadeIn(st, shift=UP * .1), run_time=.6)
        self.at("makes the")
        pc2 = Plot(box, (0, 1200), (-.06, .25), [(0, "0"), (1000, "1,000")], [(0, "0"), (.2, "0.2")], "N", "share per year", 22, .32)
        tl = Line(pc2.pt(0, .2), pc2.pt(1200, -.04), color=TEAL, stroke_width=5)
        self.play(FadeOut(mp.parts), FadeOut(mp_line), FadeIn(pc2.parts), Create(tl), run_time=.9)
        self.finish()


class S16Energy(SpokenScene):
    def construct(self):
        w = Meadow(700, closed=True, food=4)
        self.add(w)
        hero = animal(.8).move_to([.4, 2.15, 0])
        food = VGroup(*[seed(2.0 + i * .5, 2.1, True) for i in range(3)])
        burrow = RoundedRectangle(width=1.5, height=.75, corner_radius=.3, stroke_color="#6B5B58", stroke_width=4,
                                  fill_color="#111A26", fill_opacity=1).move_to([3.9, 1.55, 0])
        thin = animal(.8).scale([1, .55, 1]).move_to([5.8, 2.0, 0])
        for m in (hero, food, burrow, thin):
            m.layout_ok = True
        p = Plot((-0.8, 6.5, -2.95, -.45), (0, 30), (0, 1200), [(0, "0"), (30, "30")], [(0, "0"), (600, "600"), (1200, "1,200")],
                 "time (schematic)", "N", 22, .3)
        kl = DashedLine(p.pt(0, 1000), p.pt(30, 1000), color=GOLD, stroke_width=5, dash_length=.16)
        klab = T("K", 30, GOLD).move_to(p.pt(27, 1000) + UP * .3)
        e1 = T("energy and matter set B and D", 28).move_to([2.7, 3.45, 0])
        e2 = T("resources set K", 28, GOLD).move_to([2.7, .35, 0])
        self.add(p.parts, kl)
        self.at("Births and deaths")
        self.play(FadeIn(e1), FadeIn(hero), FadeIn(food), w.turf.animate.set_fill("#4E8F59"), run_time=.9)
        self.at("energy and matter")
        self.play(food.animate.shift(LEFT * .9), run_time=.8)
        self.at("well fed vole")
        self.play(FadeIn(burrow), run_time=.4)
        young = T("+ young", 32, GREEN).move_to([3.9, 2.55, 0])
        self.at("raises more young")
        pup = animal(.3).move_to([3.9, 1.6, 0])
        self.play(FadeIn(young, shift=UP * .4), FadeIn(pup), run_time=.8)
        starve = T("starve", 30, RED).move_to([5.8, 2.9, 0])
        self.at("less likely to starve")
        self.play(FadeIn(thin), FadeIn(starve), run_time=.5)
        self.play(FadeOut(thin), FadeOut(starve), run_time=.9)
        self.at("Because K is set")
        self.play(FadeOut(VGroup(hero, food, burrow, young, e1, pup)), FadeIn(klab), FadeIn(e2), run_time=1.0)
        self.at("K can move too")
        self.play(Indicate(kl, color=GOLD), run_time=.7)
        lab_up = T("wet year", 32).move_to([2.7, 2.2, 0])
        self.at("A wet year")
        self.play(kl.animate.shift(UP * .3), klab.animate.shift(UP * .3), FadeIn(lab_up), *[sd.animate.set_opacity(1) for sd in w.food], run_time=1.2)
        lab_dn = T("habitat lost", 32).move_to([2.7, 2.2, 0])
        self.at("losing habitat")
        self.play(FadeOut(lab_up), kl.animate.shift(DOWN * 1.1), klab.animate.shift(DOWN * 1.1), FadeIn(lab_dn),
                  w.turf.animate.set_fill("#365440"), run_time=1.2)
        self.finish()


def block(cx, cy, w=3.7, h=2.1, label=None, fenced=False, food=False, nh=4, seed_=1, lab_size=22, motion=True):
    rng = np.random.RandomState(seed_)
    rect = RoundedRectangle(width=w, height=h, corner_radius=.12, stroke_color="#4E7A5A", stroke_width=2,
                            fill_color="#1B3A2B", fill_opacity=1).move_to([cx, cy, 0])
    trees = VGroup(*[Triangle(fill_color="#2C5A3E", fill_opacity=1, stroke_width=0).scale(.2).move_to(
        [cx + rng.uniform(-w / 2 + .25, w / 2 - .25), cy + rng.uniform(-h / 2 + .25, h / 2 - .25), 0]) for _ in range(10)])
    g = VGroup(rect, trees)
    hares = VGroup()
    for i in range(nh):
        hr = animal(.1).move_to([cx - w / 2 + .5 + i * (w - 1.0) / max(nh - 1, 1), cy - h / 2 + .33 + (i % 2) * .12, 0])
        if motion:
            hr.base, hr.age = None, 0
            hr.add_updater(lambda m, dt, ph=i * 1.3: (setattr(m, "base", m.get_center().copy() if m.base is None else m.base),
                                                      setattr(m, "age", m.age + dt),
                                                      m.move_to(m.base + RIGHT * .05 * np.sin(m.age * 1.2 + ph))))
        hares.add(hr)
    g.add(hares)
    if food:
        fd = VGroup(*[seed(cx - .6 + i * .6, cy + .05).scale(.8) for i in range(3)])
        g.add(fd)
    if fenced:
        fence = DashedVMobject(Rectangle(width=w + .14, height=h + .14, stroke_color=TEXT, stroke_width=4).move_to([cx, cy, 0]), num_dashes=46, dashed_ratio=.6)
        g.add(fence)
    if label:
        lines = label if isinstance(label, (list, tuple)) else [label]
        lab = VGroup(*[T(s, lab_size) for s in lines]).arrange(DOWN, buff=.04).move_to([cx, cy + h / 2 - .1 - (len(lines) * .13), 0])
        lab.set_z_index(5)
        g.add(lab)
    g.layout_ok = True
    g.hares = hares
    return g


class S17Kluane(SpokenScene):
    def construct(self):
        w = Meadow(700, closed=True, food=4)
        self.add(w)
        W, H = 3.7, 2.1
        cx = [0.3, 4.5]
        cy = [1.45, -1.6]
        b = {
            "control": block(cx[0], cy[0], W, H, None, nh=4, seed_=1),
            "food": block(cx[1], cy[0], W, H, None, food=True, nh=4, seed_=2),
            "pred": block(cx[0], cy[1], W, H, None, fenced=True, nh=4, seed_=3),
            "both": block(cx[1], cy[1], W, H, None, fenced=True, food=True, nh=4, seed_=4),
        }
        shells = VGroup(*[VGroup(*bb[:2]) for bb in b.values()])
        hares = [bb.hares for bb in b.values()]
        pin = VGroup(Dot([0, .14, 0], radius=.16, color=TEXT), Triangle(color=TEXT, fill_color=TEXT, fill_opacity=1).scale(.13).rotate(PI).move_to([0, -.06, 0])).move_to([-4.4, 2.75, 0])
        pinlab = VGroup(T("Kluane Lake,", 28), T("Yukon", 28)).arrange(DOWN, buff=.04).move_to([-4.4, 1.95, 0])
        cyc = Arc(radius=.7, start_angle=.6, angle=5.1, color=TEXT, stroke_width=5).add_tip(tip_length=.2).move_to([-4.4, -.35, 0])
        cyclab = VGroup(T("hare cycle:", 26), T("roughly 10 years", 26)).arrange(DOWN, buff=.04).move_to([-4.4, -1.75, 0])
        lynx = VGroup(animal(.17, GREY), T("lynx", 22)).arrange(RIGHT, buff=.15).move_to([cx[0], -.08, 0])
        coy = VGroup(animal(.17, GREY), T("coyote", 22)).arrange(RIGHT, buff=.15).move_to([cx[1], -.08, 0])
        tag = T("schematic · blocks about 1 km²", 22).move_to([2.4, -3.45, 0])
        # dissolve: the meadow fades as the forest blocks come in
        self.play(FadeOut(w), FadeIn(shells), run_time=1.4)
        self.at("Snowshoe hares")
        self.play(*[FadeIn(h_) for h_ in hares], run_time=1.0)
        self.at("near")
        self.play(FadeIn(pin, shift=DOWN * .2), FadeIn(pinlab), run_time=.8)
        self.at("rise and fall")
        self.play(Create(cyc), FadeIn(cyclab), run_time=1.0)
        for h_ in hares:
            self.play(*[hh.animate.scale(1.25) for hh in h_], run_time=.3)
            break
        self.at("fed some hares")
        lab_f = VGroup(T("food added", 24)).move_to([cx[1], cy[0] + H / 2 - .25, 0])
        self.play(FadeIn(b["food"][2:]), FadeIn(lab_f), FadeIn(tag), run_time=.8)
        self.at("fenced out")
        self.play(FadeIn(b["pred"][2:]), FadeIn(lynx), FadeIn(coy), run_time=1.0)
        lab_p = VGroup(T("mammal predators", 24), T("fenced out", 24)).arrange(DOWN, buff=.03).move_to([cx[0], cy[1] + H / 2 - .4, 0])
        self.play(FadeIn(lab_p), run_time=.5)
        self.at("or did both")
        lab_b = T("both", 24).move_to([cx[1], cy[1] + H / 2 - .25, 0])
        self.play(FadeIn(b["both"][2:]), FadeIn(lab_b), run_time=.8)
        self.at("Untouched control")
        lab_c = T("control", 24).move_to([cx[0], cy[0] + H / 2 - .25, 0])
        self.play(FadeIn(lab_c), Indicate(shells[0], color=WHITE, scale_factor=1.03), run_time=.8)
        self.finish()


class S18KluaneResult(SpokenScene):
    def construct(self):
        xs = [-4.8, -1.6, 1.6, 4.8]
        names = [["control"], ["food added"], ["mammal predators", "fenced out"], ["both"]]
        cfg = [dict(), dict(food=True), dict(fenced=True), dict(fenced=True, food=True)]
        blocks = [block(x, -1.6, 2.9, 1.4, nm, nh=4, seed_=i + 1, **c) for i, (x, nm, c) in enumerate(zip(xs, names, cfg))]
        base_y, unit = -.85, .31
        vals = [1, 3, 2, 11]
        outs = ["control = 1", "about 3×", "about 2×", "about 11×"]
        self.add(*blocks)
        head1 = T("Krebs et al., Science, 1995", 24).move_to([-4.3, 3.55, 0])
        head2 = T("hare numbers relative to control = 1", 24).move_to([2.9, 3.55, 0])

        def bar(i):
            hgt = vals[i] * unit
            return Rectangle(width=1.0, height=hgt, stroke_width=0, fill_color=WHITE, fill_opacity=.92).move_to([xs[i], base_y + hgt / 2, 0])

        def val(i):
            return T(outs[i], 28 if i else 24, WHITE).move_to([xs[i], base_y + vals[i] * unit + .35, 0])
        bars = [bar(i) for i in range(4)]
        self.at("Extra food")
        self.play(FadeIn(head1), FadeIn(head2), GrowFromEdge(bars[0], DOWN), FadeIn(val(0)), GrowFromEdge(bars[1], DOWN), FadeIn(val(1)), run_time=1.2)
        d1 = Arrow([-.5, .8, 0], [-.5, -.05, 0], color=WHITE, buff=0, stroke_width=7)
        self.at("still declined")
        self.play(GrowArrow(d1), run_time=.6)
        self.at("Fencing out predators")
        self.play(GrowFromEdge(bars[2], DOWN), FadeIn(val(2)), run_time=1.2)
        d2 = Arrow([2.75, .6, 0], [2.75, -.25, 0], color=WHITE, buff=0, stroke_width=7)
        self.at("did not stop the cycle")
        self.play(GrowArrow(d2), run_time=.6)
        self.at("Neither alone")
        self.play(Indicate(bars[1], color=WHITE, scale_factor=1.05), Indicate(bars[2], color=WHITE, scale_factor=1.05), run_time=1.0)
        self.at("the two together")
        self.play(GrowFromEdge(bars[3], DOWN), FadeIn(val(3)), run_time=1.6)
        c1 = T("hares crossed the fences; birds of prey flew over", 24).move_to([0, -3.15, 0])
        c2 = T("fenced treatments not repeated", 24).move_to([0, -3.55, 0])
        self.at("Birds of prey")
        self.play(FadeIn(c1), run_time=.6)
        self.at("not repeated")
        self.play(FadeIn(c2), run_time=.6)
        self.finish()


class S19Idea(SpokenScene):
    def construct(self):
        w = Meadow(900, closed=True, food=3)
        box_c = (-1.5, 2.2, -2.7, 1.5)
        pc = Plot(box_c, (0, 1200), (-.06, .25), [(0, "0"), (600, "600"), (1200, "1,200")], [(0, "0"), (.2, "0.20")],
                  "N", "share per year", 22, .38)
        tilt = Line(pc.pt(0, .2), pc.pt(1200, -.04), color=TEAL, stroke_width=6)
        kv = DashedLine(pc.pt(1000, -.06), pc.pt(1000, .25), color=GOLD, stroke_width=4, dash_length=.14)
        kk = T("K", 26, GOLD).move_to(pc.pt(1000, .25) + UP * .2 + RIGHT * .02)
        pt = tplot(30, (3.7, 6.7, -2.7, 1.5), ylabel="N", ytop=.38)
        # S-curve as chapter 2 computed it; frost removes 30 percent at year 20, then the same steps resume
        ys = list(NL[:21])
        n = ys[-1] * .7
        ys.append(n)
        for _ in range(10):
            n = n + R * n * (1 - n / K)
            ys.append(n)
        line = VMobject(stroke_color=WHITE, stroke_width=4, fill_opacity=0)
        line.set_points_as_corners([pt.pt(i, ys[i if i <= 20 else i]) for i in range(0, 21)] )
        full = VMobject(stroke_color=WHITE, stroke_width=4, fill_opacity=0)
        full.set_points_as_corners([pt.pt(i, NL[i]) for i in range(21)])
        post = VMobject(stroke_color=WHITE, stroke_width=4, fill_opacity=0)
        post.set_points_as_corners([pt.pt(20, NL[20])] + [pt.pt(20, ys[21])] + [pt.pt(20 + j, ys[21 + j]) for j in range(1, 11)])
        kl = k_hline(pt, 30)
        l1 = VGroup(T("density-dependent:", 26, PURPLE), T("makes the brake", 26, PURPLE)).arrange(DOWN, buff=.05).move_to([.35, 3.0, 0])
        l2 = VGroup(T("density-independent:", 24, BLUE), T("same fraction at", 24, BLUE), T("any density", 24, BLUE)).arrange(DOWN, buff=.04).move_to([5.1, 3.0, 0])
        frost = VGroup(*[Line(np.array([np.cos(a), np.sin(a), 0]) * .22, -np.array([np.cos(a), np.sin(a), 0]) * .22, color=BLUE, stroke_width=4) for a in (0, PI / 3, 2 * PI / 3)])
        self.add(w, pc.parts, pt.parts)
        self.at("comes from density")
        self.play(Create(tilt), Create(kv), FadeIn(kk), run_time=1.0)
        self.play(FadeIn(l1), run_time=.5)
        self.at("which shrink each")
        self.play(Indicate(tilt, color=TEAL, scale_factor=1.03), run_time=.9)
        self.add(kl)
        self.play(Create(full), FadeIn(kl), run_time=1.0)
        self.at("Density independent")
        frost.move_to(pt.pt(20, NL[20]) + UP * 1.2)
        self.play(FadeIn(frost), FadeIn(l2), run_time=.5)
        self.play(frost.animate.move_to(pt.pt(20, ys[21]) + UP * .55), Create(post), run_time=1.5)
        self.finish()


class S20End(EndCard):
    LINE = "Crowding shrinks each individual's share: that brake makes the S."

    def finish(self):
        if self.narration_s > self.elapsed():
            self.wait(self.narration_s - self.elapsed())
