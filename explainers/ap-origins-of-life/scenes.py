"""Chapter 1: A Window, Not a Date (AP Topic 7.12, How Life May Have Begun).

One early-Earth cross-section (sea, volcanic land, hazy sky) and one 24-hour clock dial of Earth's history
are carried through the chapter. The dial becomes a badge during the Miller section and returns for the close.
Colour map (CHAPTERS.md): Earth/dial/DNA TEXT; "habitable" edge GOLD dashed; oldest fossil ORANGE; the window
TEAL; monomers GREEN beads; water BLUE; energy YELLOW. Clock positions are computed from 4.6 billion years =
24 hours (3.9 -> 03:39, 3.5 -> 05:44, fossil mark to today = 3.5 / 4.6). Everything else is a schematic cartoon.
No molecular structures, no LaTeX.
"""
from bp_style import *

_T0 = T


def T(text, size=30, color=TEXT, **kw):
    if "\n" in text:
        kw.setdefault("line_spacing", .9)
    return _T0(text, size, color, **kw)


TOTAL_GYR = 4.6
H_GOLD = (TOTAL_GYR - 3.9) / TOTAL_GYR * 24     # 3.652 h = 03:39
H_FOS = (TOTAL_GYR - 3.5) / TOTAL_GYR * 24      # 5.739 h = 05:44
H_TODAY = 23.85
CX, CY, R = 0.45, -0.1, 2.55
PX = -4.6          # centre of the left panel
FDX = 1.6          # Miller apparatus offset (centre-right)
FDX_L = -3.9       # apparatus offset when it sits at the left
FULL = (-6.8, 6.8, -3.5, 3.7)
HALF = (-6.8, -2.4, -3.2, 3.2)
LAVA = "#C2412D"
ROCK = "#4d3b30"


def theta(h):
    return 2 * PI * h / 24


def dpt(h, rr, cx=CX, cy=CY):
    th = theta(h)
    return np.array([cx + rr * np.sin(th), cy + rr * np.cos(th), 0.])


def ramp(t, a, b):
    return float(min(1.0, max(0.0, (t - a) / (b - a))))


class Clock(Mobject):
    """Invisible time source: every ambient motion reads clk.t, so motion never stops during waits."""
    def __init__(self):
        super().__init__()
        self.t = 0.0
        self.add_updater(lambda m, dt: setattr(m, "t", m.t + dt))


def lab(s, x, y, size=26, color=TEXT, mono=False, anchor=None):
    m = (M(s, size, color) if mono else T(s, size, color))
    if anchor == "l":
        m.move_to([x + m.width / 2, y, 0])
    elif anchor == "r":
        m.move_to([x - m.width / 2, y, 0])
    else:
        m.move_to([x, y, 0])
    return m


def backing(mob, pad=.18, op=.85):
    return RoundedRectangle(width=mob.width + 2 * pad, height=mob.height + 2 * pad, corner_radius=.12,
                            stroke_width=0, fill_color=BG, fill_opacity=op).move_to(mob)


# ----------------------------------------------------------------------------------------------
# Early-Earth cross-section
# ----------------------------------------------------------------------------------------------
class Earth:
    def __init__(self, clk, box, dim=1.0, sea_alpha=.5, ambient=True):
        self.clk, self.dim, self.box = clk, dim, box
        x0, x1, y0, y1 = box
        p = lambda u, v: np.array([x0 + u * (x1 - x0), y0 + v * (y1 - y0), 0.])
        W, H = x1 - x0, y1 - y0
        self.sky = Rectangle(width=W, height=H, stroke_width=0, fill_color="#2f2640", fill_opacity=dim).move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])
        h1 = Rectangle(width=W, height=H * .16, stroke_width=0, fill_color="#5a4560", fill_opacity=.30 * dim).move_to(p(.5, .52))
        h2 = Rectangle(width=W, height=H * .12, stroke_width=0, fill_color="#7a5f70", fill_opacity=.20 * dim).move_to(p(.5, .62))
        self.sea = Polygon(p(0, 0), p(0, .44), p(.6, .44), p(.6, 0), stroke_width=0, fill_color=BLUE, fill_opacity=sea_alpha * dim)
        self.deep = Polygon(p(0, 0), p(0, .2), p(.6, .2), p(.6, 0), stroke_width=0, fill_color="#143a52", fill_opacity=.35 * dim)
        self.seaedge = Line(p(0, .44), p(.63, .44), color=BLUE, stroke_width=4).set_stroke(opacity=dim)
        self.land = Polygon(p(.52, 0), p(.52, .28), p(.60, .38), p(.68, .46), p(.75, .56), p(.81, .67), p(.85, .76),
                            p(.89, .76), p(.93, .62), p(.97, .54), p(1, .50), p(1, 0),
                            stroke_color="#7a5c47", stroke_width=2.5, fill_color=ROCK, fill_opacity=dim).set_stroke(opacity=dim)
        self.glow = Ellipse(width=.07 * W, height=.04 * H, stroke_width=0, fill_color=LAVA, fill_opacity=.8 * dim).move_to(p(.87, .77))
        streaks = VGroup(Line(p(.855, .75), p(.80, .62), color=LAVA, stroke_width=3), Line(p(.895, .75), p(.94, .60), color=LAVA, stroke_width=3)).set_stroke(opacity=.8 * dim)
        self.G = VGroup(self.sky, h1, h2, self.sea, self.deep, self.seaedge, self.land, streaks, self.glow)
        self.glint_spec = [(.07, .42, 0.), (.17, .38, 1.3), (.27, .41, 2.1), (.36, .34, .6), (.45, .40, 3.0), (.12, .29, 4.0), (.31, .24, 1.9), (.5, .42, 2.6)]
        self.glints = VGroup(*[Line(LEFT * .17, RIGHT * .17, color=TEXT, stroke_width=2.5) for _ in self.glint_spec])
        bolt = [(0, 0), (-.12, -.3), (.10, -.34), (-.10, -.68), (.06, -.72), (-.04, -.98)]
        self.bolts = VGroup(*[VMobject(stroke_color=YELLOW, stroke_width=4).set_points_as_corners([[a, b, 0] for a, b in bolt]) for _ in range(2)])
        self.bolt_spec = [(.18, .80, 3.1, .5), (.70, .86, 4.7, 2.0)]
        self.hazes = VGroup(*[Ellipse(width=.55 * W, height=.11 * H, stroke_width=0, fill_color="#8a7390", fill_opacity=.12) for _ in range(2)])
        self.ash = VGroup(*[Dot(radius=.05, color="#c9bccf") for _ in range(7)])
        self.vis = ValueTracker(1.0)
        self.amb = VGroup(self.glints, self.bolts, self.hazes, self.ash)
        for m in self.amb.family_members_with_points():
            m.set_z_index(1)
        self.driver = Mobject()
        self.driver.add_updater(self._upd)
        self.ambient = ambient
        self._upd(None, 0)

    def P(self, u, v):
        x0, x1 = self.sky.get_left()[0], self.sky.get_right()[0]
        y0, y1 = self.sky.get_bottom()[1], self.sky.get_top()[1]
        return np.array([x0 + u * (x1 - x0), y0 + v * (y1 - y0), 0.])

    def _upd(self, m, dt):
        t = self.clk.t if self.ambient else 0.0
        vis = self.vis.get_value() * self.dim
        for g, (u, v, ph) in zip(self.glints, self.glint_spec):
            g.move_to(self.P(u + .012 * np.sin(t * .8 + ph), v + .004 * np.sin(t * 1.3 + ph)))
            g.set_stroke(opacity=vis * (.12 + .38 * abs(np.sin(t * 1.2 + ph))))
        for b, (u, v, per, off) in zip(self.bolts, self.bolt_spec):
            b.move_to(self.P(u, v))
            on = ((t + off) % per) < .22
            b.set_stroke(opacity=vis * (1.0 if int(t * 30) % 2 == 0 else .55) * (1 if on else 0))
        for i, d in enumerate(self.ash):
            a = (t * .22 + i / 7.0) % 1
            d.move_to(self.P(.87 + .05 * np.sin(a * 6 + i) * a + .04 * a, .78 + .22 * a))
            d.set_opacity(.55 * vis * (1 - a))
        wnow = self.sky.width
        for i, h in enumerate(self.hazes):
            h.stretch_to_fit_width(.55 * wnow)
            h.move_to(self.P(.5 + .22 * np.sin(t * .14 + i * 2.2), .60 + .05 * i))
            h.set_fill(opacity=.12 * vis)
        self.glow.set_fill(opacity=min(1, (.65 + .3 * np.sin(t * 2.1)) * vis))

    def add(self, scene):
        scene.add(self.G, self.amb)
        if self.ambient:
            scene.add(self.driver)
        return self

    def out(self):
        return [FadeOut(self.G), self.vis.animate.set_value(0)]

    def to_box(self, box):
        x0, x1, y0, y1 = box
        return self.G.animate.stretch_to_fit_width(x1 - x0).stretch_to_fit_height(y1 - y0).move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])


def microbe(size=.17):
    body = Ellipse(width=size * 2.2, height=size * 1.4, stroke_color=TEXT, stroke_width=3, fill_color=TEXT, fill_opacity=.18)
    return VGroup(body, Dot(radius=size * .22, color=TEXT).shift(RIGHT * size * .3), Line(LEFT * size * 1.1, LEFT * size * 1.7, color=TEXT, stroke_width=2))


# ----------------------------------------------------------------------------------------------
# The 24-hour dial and its cards
# ----------------------------------------------------------------------------------------------
def sector(h1, h2, cx, cy, rr, op, color=TEAL):
    return Sector(radius=rr, angle=theta(h2) - theta(h1), start_angle=PI / 2 - theta(h2), arc_center=[cx, cy, 0],
                  stroke_width=0, fill_color=color, fill_opacity=op)


class Dial:
    def __init__(self, cx=CX, cy=CY, r=R, hand=0.0, gold=False, orange=False, wedge=False, wedge_op=.38, small=False):
        self.cx, self.cy, self.r = cx, cy, r
        c = np.array([cx, cy, 0.])
        self.c = c
        sw = 2.2 if small else 4
        self.face = Circle(r, stroke_color=TEXT, stroke_width=sw, fill_color=BG, fill_opacity=1).move_to(c)
        self.ticks = VGroup(*[Line(self.pt(h, r * (.8 if h % 6 == 0 else .9)), self.pt(h, r * .98),
                                   color=TEXT if h % 6 == 0 else GREY,
                                   stroke_width=(1.2 if small else (3 if h % 6 == 0 else 2))) for h in range(24)])
        self.wedge = sector(H_GOLD, H_FOS, cx, cy, r * .98, wedge_op)
        self.gold = DashedLine(self.pt(H_GOLD, r * .78), self.pt(H_GOLD, r * 1.1), color=GOLD, stroke_width=2.5 if small else 6, dash_length=r * .08)
        self.orange = Line(self.pt(H_FOS, r * .78), self.pt(H_FOS, r * 1.1), color=ORANGE, stroke_width=2.5 if small else 7)
        self.h = ValueTracker(hand)
        self.hand = Line(c, self.pt(hand, r * .78), color=TEXT, stroke_width=1.8 if small else 5)
        self.hand.add_updater(lambda m: m.put_start_and_end_on(self.c, self.pt(self.h.get_value(), self.r * .78)))
        self.hub = Dot(c, radius=r * .045, color=TEXT)
        for m, z in ((self.face, 1), (self.wedge, 2), (self.ticks, 3), (self.gold, 4), (self.orange, 4), (self.hand, 5), (self.hub, 5)):
            m.set_z_index(z)
        parts = [self.face]
        if wedge:
            parts.append(self.wedge)
        parts.append(self.ticks)
        if gold:
            parts.append(self.gold)
        if orange:
            parts.append(self.orange)
        parts += [self.hand, self.hub]
        self.group = VGroup(*parts)

    def pt(self, h, rr):
        return dpt(h, rr, self.cx, self.cy)

    def trail(self, h0, color=TEXT, op=.4, width=8, rr=.93):
        a = max(self.h.get_value(), h0 + .01)
        return Arc(radius=self.r * rr, start_angle=PI / 2 - theta(a), angle=theta(a) - theta(h0), arc_center=self.c,
                   stroke_color=color, stroke_width=width).set_stroke(opacity=op).set_z_index(4)

    def bar(self):
        return Line(self.pt(H_FOS, self.r * .84), self.pt(H_FOS, self.r * 1.12), color=ORANGE, stroke_width=20).set_z_index(6)


def chip2(text, color, size, pad=.15, fill_opacity=.16):
    """bp_style.chip with the same line spacing as the other two-line labels."""
    label = T(text, size, color)
    box = RoundedRectangle(corner_radius=.14, width=label.width + 2 * pad, height=label.height + 2 * pad,
                           stroke_color=color, stroke_width=2.5, fill_color=color, fill_opacity=fill_opacity)
    return VGroup(box, label.move_to(box))


class Cards:
    """The right-hand column of tags, chips and leaders. All parts exist (for layout); scenes add what they need."""
    X0 = 3.3

    def __init__(self):
        self.F_t = T("Earth formed: about\n4.6 billion years ago", 24, TEXT)
        self.F_chip_lit = chip("meteorites and lead", TEXT, 22, pad=.15)
        self.F_chip_dim = chip("meteorites and lead", GREY, 22, pad=.15, fill_opacity=.05)
        self.G_t = T("habitable: about 3.9\nbillion years ago", 24, GOLD)
        self.G_m = M("03:39 (computed)", 22, GOLD)
        self.G_d = T("timing debated", 24, TEXT)
        self.G_chip_lit = chip2("geology and\nMoon rocks", TEXT, 22, pad=.15)
        self.G_chip_dim = chip2("geology and\nMoon rocks", GREY, 22, pad=.15, fill_opacity=.05)
        self.O_t = T("oldest fossil evidence:\nabout 3.5 billion\nyears ago", 24, ORANGE)
        self.O_m = M("05:44 (computed)", 22, ORANGE)
        self.O_chip_lit = chip("fossils", TEXT, 22, pad=.15)
        self.O_chip_dim = chip("fossils", GREY, 22, pad=.15, fill_opacity=.05)
        stacks = []
        for parts in ([self.F_t, self.F_chip_lit], [self.G_t, self.G_m, self.G_d, self.G_chip_lit], [self.O_t, self.O_m, self.O_chip_lit]):
            stacks.append(VGroup(*parts).arrange(DOWN, aligned_edge=LEFT, buff=.13))
        col = VGroup(*stacks).arrange(DOWN, aligned_edge=LEFT, buff=.3)
        col.move_to([self.X0 + col.width / 2, 3.72 - col.height / 2, 0])
        for dim, lit in ((self.F_chip_dim, self.F_chip_lit), (self.G_chip_dim, self.G_chip_lit), (self.O_chip_dim, self.O_chip_lit)):
            dim.move_to(lit)
        d = Dial()
        self.L_F = Line(dpt(0, R * 1.1), [self.X0 - .08, self.F_t.get_center()[1] - .1, 0], color=TEXT, stroke_width=2).set_stroke(opacity=.7)
        self.L_G = Line(d.pt(H_GOLD, R * 1.12), [self.X0 - .08, self.G_t.get_center()[1], 0], color=GOLD, stroke_width=2).set_stroke(opacity=.8)
        self.L_O = Line(d.pt(H_FOS, R * 1.12), [self.X0 - .08, self.O_t.get_center()[1] + .1, 0], color=ORANGE, stroke_width=2).set_stroke(opacity=.8)
        self.under = T("4.6 billion years =\n24 hours (computed)", 24, TEXT).move_to([CX, CY - R - .66, 0])
        self.dotF = Dot(dpt(0, R), radius=.1, color=TEXT).set_z_index(6)


# ----------------------------------------------------------------------------------------------
# Miller apparatus (schematic)
# ----------------------------------------------------------------------------------------------
def tube(corners, w=9):
    outer = VMobject(stroke_color=GREY, stroke_width=w).set_points_as_corners([np.array([a, b, 0.]) for a, b in corners])
    inner = VMobject(stroke_color=BG, stroke_width=w - 4).set_points_as_corners([np.array([a, b, 0.]) for a, b in corners])
    return VGroup(outer, inner)


class Flask:
    LC = (-1.2, -1.95)
    UC = (-1.2, 1.4)

    def __init__(self, clk, dx=FDX, tint=0.0, beads=0, live=1.0, sparks=1.0):
        self.clk, self.dx = clk, dx
        S = np.array([dx, 0, 0.])
        lc = np.array([*self.LC, 0.]) + S
        uc = np.array([*self.UC, 0.]) + S
        self.lc, self.uc = lc, uc
        self.L = Circle(.8, stroke_color=TEXT, stroke_width=4, fill_color=BG, fill_opacity=1).move_to(lc)
        a0 = np.arcsin(.15 / .8)
        angs = np.linspace(PI - a0, 2 * PI + a0, 50)
        wp = [lc + np.array([.78 * np.cos(a), .78 * np.sin(a), 0.]) for a in angs]
        self.water = Polygon(*wp, stroke_width=0, fill_color=BLUE, fill_opacity=.5)
        self.tint_spec = (tint, tint, 0, 1)
        self.water.add_updater(self._tint)
        self.U = Circle(1.2, stroke_color=TEXT, stroke_width=4, fill_color=BG, fill_opacity=1).move_to(uc)
        self.pipe = tube([(-.4 + dx, -1.95), (1.0 + dx, -1.95), (1.0 + dx, 1.4), (0.0 + dx, 1.4)])
        self.cond = tube([(-1.2 + dx, .2), (-1.2 + dx, -1.15)])
        self.jacket = Rectangle(width=.62, height=.8, stroke_color=GREY, stroke_width=2.5, fill_color=BLUE, fill_opacity=.15).move_to([-1.2 + dx, -.55, 0])
        self.e1 = Line([-2.5 + dx, 1.95, 0], [-1.3 + dx, 1.66, 0], color=TEXT, stroke_width=5)
        self.e2 = Line([-2.5 + dx, .85, 0], [-1.3 + dx, 1.14, 0], color=TEXT, stroke_width=5)
        self.burner = Rectangle(width=.55, height=.16, stroke_color=GREY, stroke_width=2.5, fill_color=GREY, fill_opacity=.5).move_to([-1.2 + dx, -3.4, 0])
        self.flame = Ellipse(width=.36, height=.56, stroke_width=0, fill_color=YELLOW, fill_opacity=.9).move_to([-1.2 + dx, -3.02, 0])
        self.flame.add_updater(lambda m: m.stretch_to_fit_height(.5 + .1 * np.sin(self.clk.t * 9)).move_to([-1.2 + self.shift()[0], -3.0 + .03 * np.sin(self.clk.t * 9), 0]))
        self.sch = T("schematic", 22, TEXT).move_to([.75 + dx, -3.0, 0])
        self.loop = VMobject().set_points_as_corners([np.array([a + dx, b, 0.]) for a, b in
                                                      [(-.4, -1.95), (1.0, -1.95), (1.0, 1.4), (-.5, 1.4), (-1.2, .5), (-1.2, -1.1)]])
        self.vap_on, self.bub_on, self.spark_on = ValueTracker(live), ValueTracker(live), ValueTracker(sparks)
        self.dots = VGroup(*[Dot(radius=.055, color=TEXT) for _ in range(11)])
        self.dots.add_updater(self._dots)
        self.bubbles = VGroup(*[Dot(radius=.05, color=TEXT) for _ in range(6)])
        self.bubbles.add_updater(self._bubbles)
        self.spark = VMobject(stroke_color=YELLOW, stroke_width=5)
        self.spark.set_points_as_corners([np.array([-1.3 + dx, 1.66, 0.]), np.array([-1.3 + dx, 1.14, 0.])])
        self.spark.add_updater(self._spark)
        self.sglow = Dot(radius=.2, color=YELLOW).set_opacity(.0)
        rng = np.random.RandomState(7)
        offs = []
        while len(offs) < 26:
            x, y = rng.uniform(-.6, .6), rng.uniform(-.68, .0)
            if x * x + y * y < .62 ** 2 and all((x - a) ** 2 + (y - b) ** 2 > .13 ** 2 for a, b in offs):
                offs.append((x, y))
        self.bead_offs = offs
        self.beads = VGroup(*[Dot(radius=.075, color=GREEN).move_to(lc + np.array([x, y, 0.])) for x, y in offs])
        for i, b in enumerate(self.beads):
            b.set_opacity(1 if i < beads else 0)
        self.static = VGroup(self.pipe, self.cond, self.jacket, self.e1, self.e2, self.L, self.water, self.U, self.burner, self.flame, self.sch)
        self.dyn = VGroup(self.dots, self.bubbles, self.spark, self.sglow)
        self.all = VGroup(self.static, self.beads, self.dyn)
        for m in (self.dots, self.bubbles, self.spark, self.sglow, self.beads, self.sch):
            m.set_z_index(3)
        self.e1.set_z_index(2)
        self.e2.set_z_index(2)

    def shift(self):
        return self.U.get_center() - np.array([*self.UC, 0.])

    def tint_ramp(self, t0, t1, a0, a1):
        self.tint_spec = (a0, a1, t0, t1)

    def _tint(self, m):
        a0, a1, t0, t1 = self.tint_spec
        k = a0 + (a1 - a0) * ramp(self.clk.t, t0, t1)
        m.set_fill(interpolate_color(ManimColor(BLUE), ManimColor("#9ED07A"), k), opacity=.5)

    def _dots(self, m):
        S = self.shift()
        on = self.vap_on.get_value()
        for i, d in enumerate(m):
            d.move_to(self.loop.point_from_proportion((self.clk.t * .075 + i / len(m)) % 1) - np.array([self.dx, 0, 0]) + S)
            d.set_opacity(.85 * on)

    def _bubbles(self, m):
        S = self.shift()
        on = self.bub_on.get_value()
        for i, d in enumerate(m):
            ph = (self.clk.t * .55 + i * .17) % 1
            d.move_to(np.array([-1.2 + .45 * np.sin(i * 2.1 + ph * 3) * (.4 + .6 * ph), -2.55 + ph * .75, 0.]) + S)
            d.set_opacity(.8 * on * (1 - .6 * ph))

    def _spark(self, m):
        S = self.shift()
        n = int(self.clk.t * 18)
        rs = np.random.RandomState(n % 1000)
        on = self.spark_on.get_value()
        a, b = np.array([-1.3, 1.66, 0.]), np.array([-1.3, 1.14, 0.])
        pts = [a + S]
        for k in range(1, 5):
            pts.append(a + (b - a) * (k / 5) + np.array([rs.uniform(-.17, .17), 0, 0.]) + S)
        pts.append(b + S)
        m.set_points_as_corners(pts)
        flick = 1.0 if (n % 3) else 0.15
        m.set_stroke(opacity=on * flick)
        self.sglow.move_to((a + b) / 2 + S).set_opacity(.35 * on * flick)

    def add(self, scene):
        scene.add(self.static, self.beads, self.dyn)
        return self

    def bead_pos(self, i):
        return self.beads[i].get_center()


GAS = ["methane", "ammonia", "hydrogen", "water vapour"]
GAS_Y = [2.35, 1.75, 1.15, .55]


def gas_labels(names=GAS, x=-2.95 + FDX):
    return VGroup(*[lab(n, x, y, 26, TEXT, anchor="r") for n, y in zip(names, GAS_Y)])


def water_world():
    return Rectangle(width=13.6, height=7.3, stroke_width=0, fill_color="#10303f", fill_opacity=1).move_to([0, -.1, 0])


def badge_dial(hand=H_FOS):
    b = Dial(cx=6.1, cy=3.05, r=.62, hand=hand, gold=True, orange=True, wedge=True, wedge_op=.6, small=True)
    b.group.set_z_index(30)
    return b


# ----------------------------------------------------------------------------------------------
# Scenes
# ----------------------------------------------------------------------------------------------
class S00Title(TitleCard):
    TITLE = "A Window, Not a Date"
    LESSON = "How Life May Have Begun"

    def construct(self):
        clk = Clock()
        self.add(clk)
        Earth(clk, FULL).add(self)
        title = T(self.TITLE, 54, font=TITLE_FONT).move_to([0, .3, 0])
        lesson = T(self.LESSON.upper(), 24, GREY).move_to([0, 1.15, 0])
        rule = Line([-1.2, -.4, 0], [1.2, -.4, 0], color=GOLD, stroke_width=4)
        card = backing(VGroup(title, lesson, rule), pad=.45, op=.78)
        card.layout_ok = True
        title.layout_ok = True
        for m in (card, title, lesson, rule):
            m.set_z_index(8)
        self.play(FadeIn(card), FadeIn(title), FadeIn(lesson), GrowFromCenter(rule), run_time=.6)
        self.wait(.8)
        self.play(FadeOut(VGroup(card, title, lesson, rule)), run_time=.5)


class S01Question(SpokenScene):
    def construct(self):
        clk = Clock()
        self.add(clk)
        E = Earth(clk, FULL).add(self)
        E.bolt_spec = [(.18, .80, 3.1, .5), (.38, .62, 4.7, 2.0)]   # keep the second bolt out of the question text
        sch = lab("schematic", -5.8, -3.35, 22).set_z_index(5)
        self.add(sch)
        q1 = T("When did life begin?", 48, TEXT).move_to([0, 3.0, 0]).set_z_index(6)
        q2 = T("How could anyone know?", 40, TEXT).move_to([0, 2.28, 0]).set_z_index(6)
        self.at("When did life begin")
        self.play(FadeIn(q1, shift=UP * .1), run_time=.5)
        self.at("first cells")
        cell = VGroup(Circle(.2, stroke_color=TEXT, stroke_width=3, fill_color=TEXT, fill_opacity=.2), Dot(radius=.05, color=TEXT)).move_to(E.P(.54, .36)).set_z_index(5)
        self.play(FadeIn(cell, scale=.5), run_time=.35)
        self.play(cell.animate.scale(1.3), rate_func=there_and_back, run_time=.6)
        self.play(FadeOut(cell), run_time=.7)
        self.at("how could anyone know")
        self.play(FadeIn(q2, shift=UP * .1), run_time=.5)
        self.finish()


class S02Clock(SpokenScene):
    def construct(self):
        clk = Clock()
        self.add(clk)
        E = Earth(clk, FULL).add(self)
        q1 = T("When did life begin?", 48, TEXT).move_to([0, 3.0, 0]).set_z_index(6)
        q2 = T("How could anyone know?", 40, TEXT).move_to([0, 2.28, 0]).set_z_index(6)
        sch = lab("schematic", -5.8, -3.35, 22).set_z_index(5)
        self.add(q1, q2, sch)
        D = Dial()
        C = Cards()
        self.at("Squeeze all of Earth's history")
        sch2 = lab("schematic", PX, -3.55, 22).set_z_index(5)
        self.play(E.to_box(HALF), FadeOut(q1), FadeOut(q2), Transform(sch, sch2), run_time=.85)
        self.play(Create(D.face), run_time=.55)
        self.play(FadeIn(D.ticks), FadeIn(D.hand), FadeIn(D.hub), run_time=.3)
        self.at("one day")
        self.play(FadeIn(C.under), run_time=.5)
        self.at("Earth forms at midnight")
        self.play(FadeIn(C.dotF, scale=2), Indicate(D.hand, color=TEXT, scale_factor=1.15), run_time=.8)
        self.at("last tick")
        self.play(D.h.animate.set_value(H_TODAY), run_time=.9, rate_func=smooth)
        today = lab("today", CX - .75, CY + R + .36, 28, TEXT)
        self.play(FadeIn(today), run_time=.25)
        self.at("next midnight")
        self.play(FadeOut(today), run_time=.35)
        self.play(D.h.animate.set_value(0.0), run_time=.8)
        self.finish()


def dial_scene_base(sc, clk, hand=0.0, box=HALF, dim=1.0, sea_alpha=.5, **dkw):
    E = Earth(clk, box, dim=dim, sea_alpha=sea_alpha).add(sc)
    sch = lab("schematic", PX, -3.55, 22).set_z_index(5)
    D = Dial(hand=hand, **dkw)
    C = Cards()
    sc.add(sch, D.group, C.under, C.dotF)
    return E, D, C, sch


class S03Formation(SpokenScene):
    def construct(self):
        clk = Clock()
        self.add(clk)
        E, D, C, sch = dial_scene_base(self, clk)
        cols = ["#8b6b4e", "#a3825f", "#7a5c43", "#94754f"]
        layers = VGroup(*[Rectangle(width=1.3, height=.22, stroke_color="#d8c7a8", stroke_width=1.5, fill_color=c, fill_opacity=1) for c in cols]).arrange(DOWN, buff=0).move_to(E.P(.76, .2)).set_z_index(5)
        self.at("Earth's oldest rocks")
        self.play(LaggedStart(*[FadeIn(l, shift=UP * .1) for l in layers], lag_ratio=.3), run_time=1.0)
        self.at("melted")
        self.play(*[l.animate.set_fill(LAVA, opacity=.9).shift(RIGHT * .08 * ((-1) ** i)) for i, l in enumerate(layers)],
                  E.glow.animate.scale(1.6), run_time=.9)
        self.play(layers.animate.stretch_to_fit_height(.12).shift(DOWN * .35).set_opacity(0), run_time=1.4)
        self.at("meteorites")
        start, land_pt = E.P(.12, .98), E.P(.72, .52)
        rock = VGroup(Circle(.2, stroke_color="#9aa0a8", stroke_width=3, fill_color="#6b7078", fill_opacity=1),
                      Dot(radius=.045, color="#4a4f57").shift(LEFT * .06 + UP * .05), Dot(radius=.035, color="#4a4f57").shift(RIGHT * .07 + DOWN * .06)).move_to(start).set_z_index(5)
        trail = Line(start, start + RIGHT * .01, color=TEXT, stroke_width=4).set_stroke(opacity=.6).set_z_index(4)
        trail.add_updater(lambda m: m.put_start_and_end_on(start, rock.get_center() + RIGHT * .001))
        self.add(trail, rock)
        self.play(rock.animate.move_to(land_pt), run_time=1.1, rate_func=rush_into)
        trail.clear_updaters()
        self.play(Flash(land_pt, color=YELLOW, line_length=.25, flash_radius=.35, run_time=.6), FadeOut(trail, run_time=.6))
        self.at("about 4 6")
        self.play(FadeIn(C.F_t, shift=LEFT * .15), Create(C.L_F), run_time=.6)
        self.at("billion years")
        self.play(FadeIn(C.F_chip_lit, shift=LEFT * .15), run_time=.5)
        self.finish()


class S04Hostile(SpokenScene):
    def construct(self):
        clk = Clock()
        self.add(clk)
        E, D, C, sch = dial_scene_base(self, clk)
        self.add(C.F_t, C.L_F, C.F_chip_lit)
        D.h.add_updater(lambda m: m.set_value(H_GOLD * ramp(clk.t, 0.0, 8.0)))
        trail = D.trail(0.0)
        trail.add_updater(lambda m: m.become(D.trail(0.0)) if D.h.get_value() > .05 else None)
        self.add(D.h, trail)
        E.sea.add_updater(lambda m: m.set_fill(BLUE, opacity=(.5 - .33 * ramp(clk.t, 0.5, 7.5)) * E.dim))
        self.add(E.sea)
        rng = np.random.RandomState(4)
        times = list(np.linspace(.4, 5.6, 8)) + list(np.linspace(5.9, 8.0, 9))
        flashes = VGroup()
        for t0 in times:
            u = rng.uniform(.05, .98)
            v = rng.uniform(.5, .95) if u < .5 else rng.uniform(.6, .95)
            s = rng.uniform(.28, .5)
            f = Star(n=8, outer_radius=s, inner_radius=s * .42, stroke_color=TEXT, stroke_width=2, fill_color=YELLOW, fill_opacity=1).move_to(E.P(u, v)).set_z_index(4)
            f.add_updater(lambda m, t0=t0: m.set_opacity(max(0.0, 1 - (clk.t - t0) / .45) if 0 <= clk.t - t0 <= .45 else 0.0))
            flashes.add(f)
        steam = VGroup()
        for i in range(12):
            t0 = .6 + i * .62
            p0 = E.P(.06 + (i * .137) % .5, .45)
            c = Circle(.2, stroke_width=0, fill_color=TEXT, fill_opacity=0).move_to(p0).set_z_index(4)

            def sup(m, t0=t0, p0=p0):
                a = (clk.t - t0) / 1.8
                if 0 <= a <= 1:
                    m.move_to(p0 + np.array([.12 * np.sin(a * 5), .9 * a, 0.]))
                    m.set_width(.35 + .5 * a)
                    m.set_fill(TEXT, opacity=.45 * (1 - a))
                else:
                    m.set_fill(TEXT, opacity=0)
            c.add_updater(sup)
            steam.add(c)
        self.add(flashes, steam)
        self.finish()


class S05Habitable(SpokenScene):
    def construct(self):
        clk = Clock()
        self.add(clk)
        E, D, C, sch = dial_scene_base(self, clk, hand=H_GOLD, sea_alpha=.17)
        self.add(C.F_t, C.L_F, C.F_chip_lit, D.trail(0.0))
        E.sea.add_updater(lambda m: m.set_fill(BLUE, opacity=(.17 + .33 * ramp(clk.t, 0.2, 5.0)) * E.dim))
        self.add(E.sea)
        for t0, u, v in ((.8, .30, .9), (3.4, .78, .85), (8.0, .12, .75)):
            f = Star(n=8, outer_radius=.22, inner_radius=.09, stroke_color=TEXT, stroke_width=1.5, fill_color=YELLOW, fill_opacity=.35).move_to(E.P(u, v)).set_z_index(4)
            f.add_updater(lambda m, t0=t0: m.set_opacity(.3 * max(0.0, 1 - (clk.t - t0) / .5) if 0 <= clk.t - t0 <= .5 else 0.0))
            self.add(f)
        self.at("about 3 9")
        self.play(Create(D.gold), FadeIn(C.G_t, shift=LEFT * .15), Create(C.L_G), run_time=.8)
        self.at("On the clock")
        self.play(FadeIn(C.G_m, shift=LEFT * .15), run_time=.5)
        self.at("not quite 4")
        self.play(Indicate(D.hand, color=TEXT, scale_factor=1.12), run_time=.8)
        self.at("The timing of those impacts")
        self.play(FadeIn(C.G_chip_lit, shift=LEFT * .15), run_time=.5)
        self.at("debated")
        self.play(FadeIn(C.G_d, shift=LEFT * .15), run_time=.5)
        self.finish()


def stromatolite(cx, base_y, sx=1.0, sy=1.0):
    bands = VGroup()
    cols = ["#8a6d4b", "#a8895f", "#6f573c", "#947653", "#7d6244", "#b39a74"]
    for i in range(6):
        w, h = (3.0 - .46 * i) * sx, (1.55 - .24 * i) * sy
        pts = [[cx + (w / 2) * np.cos(a), base_y + .12 * i * sy + h * np.sin(a) + .035 * np.sin(8 * a + i), 0] for a in np.linspace(0, PI, 46)]
        bands.add(Polygon(*pts, stroke_color="#d8c7a8", stroke_width=1.5, fill_color=cols[i], fill_opacity=1))
    return bands


class S06Fossil(SpokenScene):
    def construct(self):
        clk = Clock()
        self.add(clk)
        E, D, C, sch = dial_scene_base(self, clk, hand=H_GOLD, gold=True)
        self.add(C.F_t, C.L_F, C.F_chip_lit, C.G_t, C.L_G, C.G_m, C.G_chip_lit, C.G_d)
        pan = RoundedRectangle(width=4.4, height=6.4, corner_radius=.15, stroke_color=GREY, stroke_width=2.5, fill_color="#33281f", fill_opacity=1).move_to([PX, 0, 0]).set_z_index(20)
        ground = Rectangle(width=4.3, height=.5, stroke_width=0, fill_color="#5a4636", fill_opacity=1).move_to([PX, -2.95, 0]).set_z_index(21)
        self.at("Now look in the rock")
        self.play(GrowFromPoint(pan, E.P(.8, .5)), run_time=1.0)
        self.add(ground)
        pin = VGroup(Circle(.15, stroke_width=0, fill_color=TEXT, fill_opacity=1), Triangle(stroke_width=0, fill_color=TEXT, fill_opacity=1).scale(.13).rotate(PI).shift(DOWN * .2)).move_to([-6.3, 2.6, 0]).set_z_index(22)
        ptxt = lab("Pilbara,\nWestern Australia", -4.35, 2.55, 24, TEXT).set_z_index(22)
        self.at("Pilbara")
        self.play(FadeIn(pin, shift=DOWN * .2), FadeIn(ptxt), run_time=.6)
        bands = stromatolite(PX, -2.7, 1.1, 2.0)
        for b in bands:
            b.set_z_index(22)
        self.at("layered mounds")
        self.play(LaggedStart(*[FadeIn(b, shift=UP * .12) for b in bands], lag_ratio=.35), run_time=2.2)
        self.at("about 3 5")
        self.play(Create(D.orange), FadeIn(C.O_t, shift=LEFT * .15), Create(C.L_O), D.h.animate.set_value(H_FOS), run_time=1.1)
        self.at("years old")
        self.play(FadeIn(C.O_m, shift=LEFT * .15), run_time=.5)
        self.play(FadeIn(C.O_chip_lit, shift=LEFT * .15), run_time=.5)
        self.finish()


def window_state(sc, clk, hand=H_FOS, dim=.3, wedge_op=.38, chips="lit", ambient=True):
    E = Earth(clk, HALF, dim=dim, ambient=ambient).add(sc)
    D = Dial(hand=hand, gold=True, orange=True, wedge=True, wedge_op=wedge_op)
    C = Cards()
    sc.add(D.group, C.under, C.dotF, C.F_t, C.L_F, C.G_t, C.L_G, C.G_m, C.G_d, C.O_t, C.L_O, C.O_m)
    if chips == "lit":
        sc.add(C.F_chip_lit, C.G_chip_lit, C.O_chip_lit)
    else:
        sc.add(C.F_chip_dim, C.G_chip_dim, C.O_chip_dim)
    return E, D, C


class S07Window(SpokenScene):
    def construct(self):
        clk = Clock()
        self.add(clk)
        E = Earth(clk, HALF, dim=.3).add(self)
        D = Dial(hand=H_FOS, gold=True, orange=True)
        C = Cards()
        self.add(D.group, C.under, C.dotF, C.F_t, C.L_F, C.G_t, C.L_G, C.G_m, C.G_d, C.O_t, C.L_O, C.O_m,
                 C.F_chip_dim, C.G_chip_dim, C.O_chip_dim)
        wedge = sector(H_GOLD, H_GOLD + .01, CX, CY, R * .98, .38).set_z_index(2)
        wedge.add_updater(lambda m: m.become(sector(H_GOLD, H_GOLD + (H_FOS - H_GOLD) * max(ramp(clk.t, .1, 1.9), .01), CX, CY, R * .98, .38).set_z_index(2)))
        self.add(wedge)
        win = lab("the window", CX - .1, CY + .55, 28, TEAL).set_z_index(6)
        self.at("three dates")
        self.wait(1.7)
        self.play(FadeIn(win), run_time=.4)
        self.at("Meteorites date")
        self.play(Transform(C.F_chip_dim, C.F_chip_lit), Indicate(C.F_chip_dim, color=TEXT, scale_factor=1.08), run_time=.6)
        self.at("Geology says")
        self.play(Transform(C.G_chip_dim, C.G_chip_lit), Indicate(C.G_chip_dim, color=TEXT, scale_factor=1.08), run_time=.6)
        self.at("Fossils show")
        self.play(Transform(C.O_chip_dim, C.O_chip_lit), Indicate(C.O_chip_dim, color=TEXT, scale_factor=1.08), run_time=.6)
        self.finish()


def life_tag():
    tag = T("life: at least\n3/4 of Earth's\nhistory (computed)", 28, ORANGE).move_to([PX, .3, 0]).set_z_index(9)
    bk = backing(tag, .2, .88).set_z_index(8)
    return bk, tag


class S08Threequarters(SpokenScene):
    def construct(self):
        clk = Clock()
        self.add(clk)
        E, D, C = window_state(self, clk)
        D.h.add_updater(lambda m: m.set_value(H_FOS + (H_TODAY - H_FOS) * ramp(clk.t, 1.3, 4.6)))
        arc = D.trail(H_FOS, ORANGE, .55, 10, .7)
        arc.add_updater(lambda m: m.become(D.trail(H_FOS, ORANGE, .55, 10, .7)) if D.h.get_value() > H_FOS + .2 else None)
        self.add(D.h, arc)
        bk, tag = life_tag()
        self.at("at least three quarters")
        self.play(FadeIn(bk), FadeIn(tag), run_time=.6)
        self.finish()


def question_card():
    t = T("Did life begin\nwhen the oldest\nfossils formed?", 34, TEXT).move_to([PX, .5, 0]).set_z_index(9)
    bk = backing(t, .25, .92).set_z_index(8)
    return bk, t


class S09Predict(SpokenScene):
    def construct(self):
        clk = Clock()
        self.add(clk)
        E, D, C = window_state(self, clk, hand=H_TODAY, dim=.25)
        arc = D.trail(H_FOS, ORANGE, .55, 10, .7)
        bk0, tag = life_tag()
        self.add(arc, bk0, tag)
        self.play(FadeOut(arc), FadeOut(bk0), FadeOut(tag), D.h.animate.set_value(H_FOS), run_time=.9)
        bk, t = question_card()
        self.at("Did life begin")
        self.play(FadeIn(bk), FadeIn(t), run_time=.6)
        self.at("those oldest fossils")
        self.play(Indicate(D.orange, color=ORANGE, scale_factor=1.5), Indicate(C.O_t, color=ORANGE, scale_factor=1.05), run_time=.9)
        self.finish()


class S10Pause(Scene):
    def construct(self):
        self.camera.background_color = BG
        clk = Clock()
        Earth(clk, HALF, dim=.25, ambient=False).add(self)
        D = Dial(hand=H_FOS, gold=True, orange=True, wedge=True)
        D.hand.clear_updaters()
        C = Cards()
        self.add(D.group, C.under, C.dotF, C.F_t, C.L_F, C.G_t, C.L_G, C.G_m, C.G_d, C.O_t, C.L_O, C.O_m, C.F_chip_lit, C.G_chip_lit, C.O_chip_lit)
        bk, t = question_card()
        t2 = T("Predict", 24, GOLD).move_to([PX, 1.9, 0]).set_z_index(9)
        self.add(bk, t, t2)
        ring0 = Circle(.42, stroke_color=GREY, stroke_width=4).move_to([PX, -1.9, 0]).set_z_index(9)
        ring = Arc(radius=.42, start_angle=PI / 2, angle=2 * PI - .001, arc_center=[PX, -1.9, 0], stroke_color=TEXT, stroke_width=7).set_z_index(10)
        self.add(ring0, ring)
        self.play(UpdateFromAlphaFunc(ring, lambda m, a: m.become(Arc(radius=.42, start_angle=PI / 2, angle=max(.001, 2 * PI * (1 - a)), arc_center=[PX, -1.9, 0], stroke_color=TEXT, stroke_width=7).set_z_index(10))),
                  run_time=5.0, rate_func=linear)


class S11Reveal(SpokenScene):
    def construct(self):
        clk = Clock()
        self.add(clk)
        E, D, C = window_state(self, clk, dim=.25)
        bk, t = question_card()
        t2 = T("Predict", 24, GOLD).move_to([PX, 1.9, 0]).set_z_index(9)
        self.add(bk, t, t2)
        self.play(FadeOut(bk), FadeOut(t), FadeOut(t2), run_time=.6)
        self.at("life existed by")
        arrow = Arc(radius=R * .88, start_angle=PI / 2 - theta(5.6), angle=theta(5.6) - theta(3.85), arc_center=[CX, CY, 0], stroke_color=TEXT, stroke_width=7).set_z_index(6)
        arrow.add_tip(tip_length=.26, tip_width=.3)
        txt = T("life was here\nby then", 28, TEAL).move_to([CX - .5, CY + 1.15, 0]).set_z_index(6)
        self.play(Create(arrow), FadeIn(txt), run_time=1.2)
        self.at("minimum age")
        bar = D.bar()
        fl = T("floor: minimum age", 28, ORANGE).move_to([CX - .1, CY - 1.0, 0]).set_z_index(6)
        self.play(ReplacementTransform(D.orange, bar), FadeIn(fl, shift=UP * .1), run_time=.8)
        self.finish()


class S12Lost(SpokenScene):
    def construct(self):
        clk = Clock()
        self.add(clk)
        E, D, C = window_state(self, clk, dim=1.0)
        sch = lab("schematic", PX, -3.55, 22).set_z_index(5)
        self.add(sch)
        bar = D.bar()
        self.add(bar)
        ms = VGroup(*[microbe().move_to(E.P(u, v)).set_z_index(5) for u, v in ((.30, .32), (.42, .22), (.17, .17))])
        self.at("early microbes")
        self.play(LaggedStart(*[FadeIn(m, scale=.5) for m in ms], lag_ratio=.25), run_time=.9)
        self.at("left nothing")
        self.play(FadeOut(ms), run_time=1.2)
        cols = ["#8b6b4e", "#a3825f", "#7a5c43", "#94754f"]
        layers = VGroup(*[Rectangle(width=1.25, height=.2, stroke_color="#d8c7a8", stroke_width=1.5, fill_color=c, fill_opacity=1) for c in cols]).arrange(DOWN, buff=0).move_to(E.P(.76, .28)).set_z_index(5)
        self.at("Most of Earth's oldest rock")
        self.play(FadeIn(layers), run_time=.6)
        self.at("melted")
        self.play(*[l.animate.set_fill(LAVA, opacity=.9).shift(RIGHT * .08 * ((-1) ** i)) for i, l in enumerate(layers)], run_time=.9)
        self.at("crushed")
        self.play(layers.animate.stretch_to_fit_height(.45).stretch_to_fit_width(1.5), run_time=.8)
        self.at("worn away")
        self.play(layers.animate.scale(.15).set_opacity(0), run_time=1.3)
        q = T("?", 52, TEXT).set_z_index(6)
        q.add_updater(lambda m: m.move_to(D.pt(H_GOLD + (H_FOS - H_GOLD) * (.42 + .1 * np.sin(clk.t * 1.6)), R * .62)))
        self.at("So the dates give")
        self.play(D.wedge.animate.set_fill(TEAL, opacity=.72), FadeIn(q), run_time=.7)
        big = T("a window,\nnot a moment", 38, TEXT).move_to([PX, 1.6, 0]).set_z_index(9)
        bkb = backing(big, .22, .9).set_z_index(8)
        self.at("a window")
        self.play(FadeIn(bkb), FadeIn(big), run_time=.5)
        self.finish()


def water_beads(clk, n=7):
    rng = np.random.RandomState(3)
    grp = VGroup()
    spots = [(-4.8, 1.2), (-2.6, -1.6), (-0.8, 1.5), (1.2, -.6), (3.4, 1.4), (4.6, -1.9), (-3.6, -2.7)]
    for i in range(n):
        base = np.array([spots[i][0], spots[i][1], 0.])
        ph = rng.uniform(0, 6)
        g = VGroup(Circle(.42, stroke_color=GREEN, stroke_width=5, fill_opacity=0), T("?", 40, GREEN)).move_to(base)
        g.add_updater(lambda m, base=base, ph=ph: m.move_to(base + np.array([.25 * np.sin(clk.t * .6 + ph), .2 * np.cos(clk.t * .5 + ph), 0.])))
        grp.add(g)
    return grp


def bubbles_bg(clk, n=14):
    rng = np.random.RandomState(9)
    grp = VGroup()
    for i in range(n):
        x, ph, sp = rng.uniform(-6.4, 6.4), rng.uniform(0, 1), rng.uniform(.04, .1)
        d = Dot(radius=rng.uniform(.04, .09), color=TEXT).set_opacity(.3)
        d.add_updater(lambda m, x=x, ph=ph, sp=sp: m.move_to([x + .1 * np.sin(clk.t + ph * 6), -3.5 + ((clk.t * sp + ph) % 1) * 7.2, 0]))
        grp.add(d)
    return grp


class S13How(SpokenScene):
    def construct(self):
        clk = Clock()
        self.add(clk)
        E, D, C = window_state(self, clk, dim=1.0, wedge_op=.72)
        sch = lab("schematic", PX, -3.55, 22).set_z_index(5)
        self.add(sch)
        bar = D.bar()
        self.add(bar)
        badge = badge_dial()
        cards = VGroup(C.under, C.dotF, C.F_t, C.L_F, C.G_t, C.L_G, C.G_m, C.G_d, C.O_t, C.L_O, C.O_m, C.F_chip_lit, C.G_chip_lit, C.O_chip_lit, bar)
        self.at("The rocks bracket")
        sch_f = lab("schematic", -5.8, -3.35, 22).set_z_index(5)
        self.play(FadeOut(cards), ReplacementTransform(D.group, badge.group), E.to_box(FULL), Transform(sch, sch_f), run_time=1.6)
        self.at("Chemistry asks how")
        ww = water_world().set_z_index(2)
        bub = bubbles_bg(clk).set_z_index(3)
        self.play(FadeIn(ww), FadeIn(bub), FadeOut(sch), run_time=1.3)
        self.remove(E.G, E.amb, E.driver)
        self.at("Could life's building blocks")
        beads = water_beads(clk).set_z_index(4)
        self.play(LaggedStart(*[FadeIn(b, scale=.6) for b in beads], lag_ratio=.18), run_time=1.8)
        self.finish()


class S14Flask(SpokenScene):
    def construct(self):
        clk = Clock()
        self.add(clk)
        badge = badge_dial()
        self.add(badge.group)
        ww = water_world().set_z_index(2)
        bub = bubbles_bg(clk).set_z_index(3)
        beads0 = water_beads(clk).set_z_index(4)
        self.add(ww, bub, beads0)
        F = Flask(clk, live=0.0, sparks=0.0)
        self.add(F.dots, F.bubbles, F.spark, F.sglow)
        name = T("Miller, 1953", 32, TEXT).move_to([PX, 3.2, 0])
        seq = [Create(F.L), FadeIn(F.water), FadeIn(F.burner), FadeIn(F.flame), Create(F.pipe), Create(F.U), Create(F.e1), Create(F.e2), Create(F.cond), FadeIn(F.jacket), FadeIn(F.sch)]
        self.play(AnimationGroup(FadeOut(ww), FadeOut(bub), FadeOut(beads0),
                                 LaggedStart(*seq, lag_ratio=.33),
                                 Succession(Wait(1.7), FadeIn(name, shift=DOWN * .1))), run_time=2.7)
        self.add(F.static)
        labs = gas_labels()
        for key, i in (("methane", 0), ("ammonia", 1), ("hydrogen", 2), ("water vapor", 3)):
            self.at(key)
            self.play(FadeIn(labs[i], shift=RIGHT * .15), run_time=.4)
        self.at("Boiling water")
        self.play(F.bub_on.animate.set_value(1), F.vap_on.animate.set_value(1), run_time=.8)
        self.at("sparks")
        self.play(F.spark_on.animate.set_value(1), run_time=.2)
        self.finish()


def flask_scene_base(sc, clk, dx=FDX, tint=0.5, beads=0, labels=True, name=True, badge=True):
    if badge:
        sc.add(badge_dial().group)
    F = Flask(clk, dx=dx, tint=tint, beads=beads)
    F.add(sc)
    out = {"F": F}
    if labels:
        out["labs"] = gas_labels()
        sc.add(out["labs"])
    if name:
        nm = T("Miller, 1953", 32, TEXT).move_to([PX, 3.2, 0])
        sc.add(nm)
        out["name"] = nm
    return out


class S15Week(SpokenScene):
    def construct(self):
        clk = Clock()
        self.add(clk)
        S = flask_scene_base(self, clk, tint=0.0)
        S["F"].tint_ramp(0.0, 5.0, 0.0, .5)
        day = M("day 1", 40, TEXT).move_to([5.0, 1.2, 0])
        self.at("Let it run")
        self.play(FadeIn(day), run_time=.4)
        for k in range(2, 8):
            self.wait(.42)
            self.play(Transform(day, M(f"day {k}", 40, TEXT).move_to(day)), run_time=.12)
        self.finish()


def glyc_tags(F):
    gly = lab("glycine", -4.1 + FDX, -1.65, 28, GREEN, anchor="r")
    ala = lab("alanine", -4.1 + FDX, -2.3, 28, GREEN, anchor="r")
    lg = Line(gly.get_right() + RIGHT * .1, F.bead_pos(3), color=GREEN, stroke_width=2).set_stroke(opacity=.8)
    la = Line(ala.get_right() + RIGHT * .1, F.bead_pos(11), color=GREEN, stroke_width=2).set_stroke(opacity=.8)
    tag = T("amino acids: building blocks", 28, GREEN).move_to([-4.5 + FDX, -.65, 0])
    return gly, ala, lg, la, tag


class S16Result(SpokenScene):
    def construct(self):
        clk = Clock()
        self.add(clk)
        S = flask_scene_base(self, clk, tint=.5)
        F = S["F"]
        gly, ala, lg, la, tag = glyc_tags(F)
        self.at("Amino acids collect")
        self.play(LaggedStart(*[b.animate.set_opacity(1) for b in F.beads], lag_ratio=.12), run_time=2.0)
        self.at("glycine")
        self.play(FadeIn(gly), Create(lg), run_time=.5)
        self.at("alanine")
        self.play(FadeIn(ala), Create(la), run_time=.5)
        self.at("Building blocks")
        self.play(FadeIn(tag, shift=UP * .1), run_time=.6)
        self.finish()


def ghost_row(kind, y):
    x = 3.7
    if kind == "protein":
        icon = VGroup(*[Dot(radius=.11, color=GREEN).move_to([x - .45 + .225 * i, y, 0]) for i in range(5)],
                      *[Line([x - .45 + .225 * i, y, 0], [x - .45 + .225 * (i + 1), y, 0], color=GREEN, stroke_width=3) for i in range(4)])
        txt = "proteins: none"
    elif kind == "nuc":
        icon = VGroup(Line([x - .45, y + .16, 0], [x + .45, y + .16, 0], color=TEXT, stroke_width=4), Line([x - .45, y - .16, 0], [x + .45, y - .16, 0], color=TEXT, stroke_width=4),
                      *[Line([x - .38 + .19 * i, y + .16, 0], [x - .38 + .19 * i, y - .16, 0], color=TEXT, stroke_width=3) for i in range(5)])
        txt = "nucleic acids:\nnone"
    else:
        icon = VGroup(Circle(.32, stroke_color=TEXT, stroke_width=4).move_to([x, y, 0]))
        txt = "life: none"
    icon.set_stroke(opacity=.55)
    for d in icon:
        if isinstance(d, Dot):
            d.set_fill(opacity=.55)
    label = lab(txt, 4.5, y, 24, TEXT, anchor="l")
    cross = Cross(icon, stroke_color=TEXT, stroke_width=6, scale_factor=1.1)
    return icon, label, cross


class S17Notlife(SpokenScene):
    def construct(self):
        clk = Clock()
        self.add(clk)
        S = flask_scene_base(self, clk, tint=.5, beads=26)
        self.add(*glyc_tags(S["F"]))
        rows = [ghost_row("protein", 1.7), ghost_row("nuc", .2), ghost_row("cell", -1.3)]
        for key, (icon, label, cross) in zip(("No proteins", "no nucleic acids", "nothing alive"), rows):
            self.at(key)
            self.play(FadeIn(icon), FadeIn(label), run_time=.45)
            self.play(Create(cross), run_time=.4)
        end = T("monomers, not life", 30, TEXT).move_to([-2.4, -3.55, 0])
        self.at("Miller made monomers")
        self.play(FadeIn(end, shift=UP * .1), run_time=.6)
        self.finish()


def beaker_panel(cx, clk):
    pan = RoundedRectangle(width=4.0, height=5.5, corner_radius=.15, stroke_color=GREY, stroke_width=2.5).move_to([cx, -.5, 0])
    head = T("ammonium cyanide,\nheated (Oró, 1960)", 24, TEXT).move_to([cx, 1.75, 0])
    glass = Rectangle(width=1.7, height=1.9, stroke_color=TEXT, stroke_width=4).move_to([cx, -.55, 0])
    liquid = Rectangle(width=1.62, height=1.0, stroke_width=0, fill_color=BLUE, fill_opacity=.5).move_to([cx, -.95, 0])
    flame = Ellipse(width=.4, height=.6, stroke_width=0, fill_color=YELLOW, fill_opacity=.9).move_to([cx, -1.85, 0])
    flame.add_updater(lambda m: m.stretch_to_fit_height(.55 + .12 * np.sin(clk.t * 9)).move_to([cx, -1.85 + .03 * np.sin(clk.t * 9), 0]))
    burner = Rectangle(width=.7, height=.16, stroke_color=GREY, stroke_width=2.5, fill_color=GREY, fill_opacity=.5).move_to([cx, -2.25, 0])
    sch = lab("schematic", cx, -3.0, 22)
    bubs = VGroup(*[Dot(radius=.045, color=TEXT) for _ in range(5)])
    bubs.add_updater(lambda m: [d.move_to([cx - .55 + .27 * i + .05 * np.sin(clk.t * 3 + i), -1.4 + ((clk.t * .5 + i * .21) % 1) * .9, 0]).set_opacity(.7) for i, d in enumerate(m)] and None)
    return VGroup(pan, head, glass, liquid, flame, burner, sch, bubs)


def meteor_panel(cx, clk):
    pan = RoundedRectangle(width=4.0, height=5.5, corner_radius=.15, stroke_color=GREY, stroke_width=2.5).move_to([cx, -.5, 0])
    head = T("Murchison,\nAustralia, 1969", 24, TEXT).move_to([cx, 1.75, 0])
    pts = [[cx + (.95 + .09 * np.sin(5 * a + 1) + .05 * np.sin(9 * a)) * np.cos(a), -1.0 + (.8 + .07 * np.sin(6 * a)) * np.sin(a), 0] for a in np.linspace(0, 2 * PI, 40)]
    rock = Polygon(*pts, stroke_color="#9aa0a8", stroke_width=3, fill_color="#6b7078", fill_opacity=1)
    craters = VGroup(Dot(radius=.09, color="#4a4f57").move_to([cx - .3, -.8, 0]), Dot(radius=.07, color="#4a4f57").move_to([cx + .35, -1.2, 0]), Dot(radius=.06, color="#4a4f57").move_to([cx + .1, -.6, 0]))
    rk = VGroup(rock, craters)
    rk.add_updater(lambda m: m.move_to([cx, -1.0 + .05 * np.sin(clk.t * 1.2), 0]))
    sch = lab("schematic", cx, -3.0, 22)
    return VGroup(pan, head, rk, sch)


def meteor_beads():
    return VGroup(*[Dot(radius=.13, color=GREEN).move_to([4.4 + dx, -.05 + dy, 0]) for dx, dy in ((-.45, .2), (-.15, .5), (.2, .3), (.5, .55), (.05, .85))])


class S18More(SpokenScene):
    def construct(self):
        clk = Clock()
        self.add(clk)
        S = flask_scene_base(self, clk, tint=.5, beads=26)
        F = S["F"]
        parts = glyc_tags(F)
        end = T("monomers, not life", 30, TEXT).move_to([-2.4, -3.55, 0])
        self.add(*parts, end)
        self.at("Other roots agree")
        self.play(FadeOut(VGroup(S["labs"], S["name"], *parts, end)), run_time=.5)
        self.play(F.all.animate.shift(LEFT * (FDX - FDX_L)), run_time=.8)
        p1 = beaker_panel(-0.1, clk)
        p2 = meteor_panel(4.4, clk)
        self.at("Heating a cyanide")
        self.play(FadeIn(p1, shift=UP * .15), run_time=.8)
        ade = Dot(radius=.14, color=GREEN).move_to([-.1, -.6, 0]).set_z_index(5)
        adl = lab("adenine", .2, .95, 26, GREEN, anchor="l")
        self.at("made adenine")
        self.add(ade)
        self.play(ade.animate.move_to([-.1, .95, 0]), run_time=.9)
        self.play(FadeIn(adl, shift=RIGHT * .1), run_time=.4)
        self.at("a meteorite that fell")
        self.play(FadeIn(p2, shift=UP * .15), run_time=.8)
        bs = meteor_beads()
        tg = T("amino acids:\nnot from Earth", 26, GREEN).move_to([4.4, -2.35, 0])
        self.at("amino acids that did not")
        self.play(LaggedStart(*[FadeIn(b, shift=UP * .3) for b in bs], lag_ratio=.2), run_time=1.0)
        self.play(FadeIn(tg, shift=UP * .1), run_time=.5)
        self.finish()


class S19Catch(SpokenScene):
    def construct(self):
        clk = Clock()
        self.add(clk)
        S = flask_scene_base(self, clk, dx=FDX_L, tint=.5, beads=26, labels=False, name=False)
        F = S["F"]
        p1 = beaker_panel(-0.1, clk)
        p2 = meteor_panel(4.4, clk)
        ade = Dot(radius=.14, color=GREEN).move_to([-.1, .95, 0]).set_z_index(5)
        adl = lab("adenine", .2, .95, 26, GREEN, anchor="l")
        bs = meteor_beads()
        tg = T("amino acids:\nnot from Earth", 26, GREEN).move_to([4.4, -2.35, 0])
        panels = VGroup(p1, p2, ade, adl, bs, tg)
        self.add(panels)
        labs = gas_labels()
        nm = T("Miller, 1953", 32, TEXT).move_to([PX, 3.2, 0])
        self.at("The catch is the air")
        self.play(FadeOut(panels), run_time=.5)
        self.play(F.all.animate.shift(RIGHT * (FDX - FDX_L)), run_time=.8)
        self.play(FadeIn(labs), FadeIn(nm), run_time=.5)
        new = gas_labels(["carbon dioxide", "nitrogen"])
        self.at("mostly carbon dioxide")
        self.play(Transform(labs[0], new[0]), Transform(labs[1], new[1]), FadeOut(labs[2]), FadeOut(labs[3]), run_time=.8)
        self.at("far fewer")
        self.play(LaggedStart(*[b.animate.set_opacity(0) for b in F.beads[8:]], lag_ratio=.05), run_time=1.0)
        later = T("later experiments: more", 28, GREEN).move_to([-4.4 + FDX, -.7, 0])
        self.at("Later experiments")
        self.play(FadeIn(later, shift=UP * .1), LaggedStart(*[b.animate.set_opacity(1) for b in F.beads[8:16]], lag_ratio=.12), run_time=1.5)
        st = T("debated", 44, TEXT)
        sbox = RoundedRectangle(width=st.width + .5, height=st.height + .4, corner_radius=.12, stroke_color=TEXT, stroke_width=4, fill_opacity=0)
        stamp = VGroup(sbox, st).rotate(.12).move_to([1.1, .25, 0])
        stamp.layout_ok = True
        self.at("not settled")
        self.play(FadeIn(stamp, scale=1.6), run_time=.45)
        self.finish()


class S20Close(SpokenScene):
    def construct(self):
        clk = Clock()
        self.add(clk)
        F = Flask(clk, tint=.5, beads=16).add(self)
        labs = gas_labels(["carbon dioxide", "nitrogen"])
        later = T("later experiments: more", 28, GREEN).move_to([-4.4 + FDX, -.7, 0])
        nm = T("Miller, 1953", 32, TEXT).move_to([PX, 3.2, 0])
        st = T("debated", 44, TEXT)
        sbox = RoundedRectangle(width=st.width + .5, height=st.height + .4, corner_radius=.12, stroke_color=TEXT, stroke_width=4, fill_opacity=0)
        stamp = VGroup(sbox, st).rotate(.12).move_to([1.1, .25, 0])
        stamp.layout_ok = True
        badge = badge_dial()
        old = VGroup(labs, later, nm, stamp)
        self.add(old, badge.group)
        D = Dial(cx=1.6, cy=-.1, r=R, hand=H_FOS, gold=True, orange=True, wedge=True, wedge_op=.5)
        self.play(FadeOut(old), F.all.animate.shift(LEFT * (FDX - FDX_L)), ReplacementTransform(badge.group, D.group), run_time=.45)
        gl = T("earliest start", 28, GOLD).move_to([5.45, 1.5, 0])
        ll = T("latest start", 28, ORANGE).move_to([5.45, -.45, 0])
        self.at("livable planet")
        self.play(FadeIn(gl, shift=LEFT * .15), run_time=.5)
        self.at("fossils set the latest")
        self.play(FadeIn(ll, shift=LEFT * .15), run_time=.5)
        q = T("?", 52, TEXT).set_z_index(6)
        q.add_updater(lambda m: m.move_to(D.pt(H_GOLD + (H_FOS - H_GOLD) * (.42 + .1 * np.sin(clk.t * 1.6)), R * .62)))
        self.at("Life began somewhere")
        self.play(FadeIn(q), run_time=.4)
        self.at("Chemistry can make")
        self.play(Indicate(F.beads, color=GREEN, scale_factor=1.25), run_time=1.0)
        c1 = Dot(radius=.17, color=GREEN).move_to([6.0, -1.6, 0])
        c2 = Dot(radius=.17, color=GREEN).move_to([6.3, -2.4, 0])
        c3 = Dot(radius=.17, color=GREEN).move_to([5.7, -3.1, 0])
        self.at("how blocks became")
        self.play(FadeIn(VGroup(c1, c2, c3), shift=LEFT * .2), run_time=.4)
        self.at("chains")
        self.play(c1.animate.move_to([5.45, -2.5, 0]), c2.animate.move_to([6.0, -2.5, 0]), c3.animate.move_to([6.55, -2.5, 0]), run_time=.8)
        self.play(Create(Line([5.45, -2.5, 0], [6.0, -2.5, 0], color=GREEN, stroke_width=5)), Create(Line([6.0, -2.5, 0], [6.55, -2.5, 0], color=GREEN, stroke_width=5)), run_time=.4)
        self.finish()


class S21End(EndCard):
    LINE = "Rocks bracket when life began; chemistry can make its building blocks."
