"""Cell Fusion, From Merged Bubbles to Controls  (ladder film, 4 levels)

COLOUR MAP (one colour per concept, the same in every scene)
  CYAN    membranes (cell outlines, the wall between two cells)
  pale TEAL fill (CYTO)  cytoplasm
  PURPLE  nuclei and their DNA lines (single set = not yet copied, doubled = copied)
  GOLD    the contents of the left cell's cytoplasm, later the S-phase start-copying signal
  ORANGE  fusion treatment particles
  YELLOW  (bright, RING) the dye ring on one nucleus
  GREEN   the tag specks and a nucleus that is copying DNA
  RED     a control that failed (dashed panels)
  MAGENTA / BLUE   the two halves of the membrane proteins (s16 only);  WHITE dots = released antibodies (s16 only)
  TEXT    all labels; GOLD bold = the level name in the badge

THE ONE PICTURE the film carries: the hook's two round cells side by side, centre of frame (cell pair "Spine").
It fuses (s02-s04), is dyed (s05), shrinks aside for the example objects (s06), is tagged S + G1 (s08-s12),
is redone as controls (s13-s14), and is the fused cell again in s15-s17. Everything in it is computed:
membrane outlines from circle arcs, random walks with a fixed seed for the dots and specks, absorbed specks
set the fill of a nucleus.

WHAT CHANGES, scene by scene (and what it is computed from)
  s00 hook      cells grow into view; nuclei pulse in turn; GOLD dots random-walk in the left cell; a dashed
                arrow is drawn from the dots to the touching membranes and stops with a ? chip.
  s01 title     standard TitleCard.
  s02 bubbles   cells slide left and shrink; two soap bubbles drift together (gap shrinks), the wall between
                them thins and opens, they round off into one; then the cells do the same (membrane arcs join,
                wall gap opens), GOLD dots spread by random walk, nuclei pulse, a count builds.
  s03 merge     badge hops to High school; rewind to separate cells; membranes brighten; ORANGE particles walk to
                the contact patch; a pore opens in the wall and the outer outline becomes one.
  s04 share     fused cell grows; DNA lines appear in both nuclei; cytoplasm brightens; GOLD dots random-walk
                across the old midline to the right nucleus; heterokaryon labels.
  s05 mark      rewind; YELLOW ring forms on the left nucleus; cells fuse again; dashed lines trace each nucleus
                back to its parent cell.
  s06 uses      fused cell shrinks left; a cell pinches into two (neck angle computed), a tumour and a normal
                cell fuse between two dishes, a band grows on a chromosome.
  s07 phases    badge hops to College; strip G1 | S | G2; the S nucleus's lines double (copy offset 0 to 1); boxes
                light as named.
  s08 readout   strip shrinks to chips; S cell and G1 cell fuse; GREEN specks rain in; key: S nucleus absorbs specks
                and its fill rises with the count absorbed, the G1 nucleus lets them drift past.
  s09 predict   specks drift, GOLD dots wander, a pointer settles on the G1 nucleus, question appears.
  s10 pause     the same picture held still (static copy) with the question and the 4.5 s ring.
  s11 answer    specks flow into the G1 nucleus, its fill = fraction absorbed; a clock hand runs beside an unfused
                G1 cell that stays purple; GOLD dots pulse, arrow from the S chip.
  s12 g2        second fused cell: specks and dots ring the G2 nucleus, then drift past; tags appear.
  s13 g1+g1     badge hops to Graduate; control panel: ORANGE fades, specks drift past (expected); red dashed panel
                where specks flow in and both nuclei fill GREEN.
  s14 s+s       S+S panel fills GREEN (expected), swaps to red dashed panel where specks drift past; slide strip of
                unfused G1, S, G2 cells builds.
  s15 limit     three candidate cells: only the dyed + undyed one in one outline is scored; then the GOLD dots blur
                into a haze (blur 0 to 1) beside an empty dashed 'molecule?' box.
  s16 enabled   three small objects: surface dots diffusing around an outline, a cycle wheel with a spark that
                orbits, a cell releasing dots outward.
  s17 close     the badge grows into the full hop ladder; rungs fill on the cues; the fused cell with GREEN nuclei.
  s18 end       standard EndCard.
"""
from bp_parts import *
from bp_ladder import HopLadder

CYAN = "#3CC8F0"
CYTO = "#2FB5A5"
PURPLE = "#A978FF"
LINEC = "#E2D4FF"
ORANGE = "#FF8A3D"
RING = "#FFE838"
MAGENTA = "#F062C0"
BLUE2 = "#4C8DFF"
WHITE_ = "#FFFFFF"
WY = -0.4          # centre height of the carried cell pair
LEV = ["Grade 7", "High school", "College", "Graduate"]


def clip01(x):
    return float(min(1.0, max(0.0, x)))


def smooth01(t):
    t = clip01(t)
    return t * t * (3 - 2 * t)


def mix(a, b, t):
    return interpolate_color(ManimColor(a), ManimColor(b), clip01(t))


# ======================================================================= frames, cells, nuclei, specks
class Frame:
    """A placed, scalable local coordinate system: everything on it is a function of x, y, s."""

    def __init__(self, x=0.0, y=WY, sc=1.0):
        self.x, self.y, self.s = ValueTracker(x), ValueTracker(y), ValueTracker(sc)

    def P(self, lx, ly):
        s = self.s.get_value()
        return np.array([self.x.get_value() + s * lx, self.y.get_value() + s * ly, 0.0])

    def go(self, x=None, y=None, sc=None):
        a = []
        if x is not None:
            a.append(self.x.animate.set_value(x))
        if y is not None:
            a.append(self.y.animate.set_value(y))
        if sc is not None:
            a.append(self.s.animate.set_value(sc))
        return a


def peanut_pts(d, R, a, n=44):
    ph = np.linspace(a, 2 * np.pi - a, n)
    L = [(-d + R * np.cos(p), R * np.sin(p)) for p in ph]
    ph2 = np.linspace(2 * np.pi - a, a, n)
    Rt = [(d - R * np.cos(p), R * np.sin(p)) for p in ph2]
    return L + Rt


class Duo(Frame):
    """Two cells side by side that can fuse. mg: 0 separate, 0..0.5 a pore opens in the wall, 0.5..1 the outline
    widens to one cell. gap: extra distance (soap bubbles drifting together). na >= 0: neck angle (a cell pinching)."""

    def __init__(self, x=0.0, y=WY, sc=1.0, R=2.15, a0=0.35, mg=0.0, gap=0.0, rd=0.0, vis=1.0, edge=CYAN,
                 fill=CYTO, fo=0.22, dashed=False, bubble=False, sw=5.0):
        super().__init__(x, y, sc)
        self.R, self.a0 = R, a0
        self.mg, self.gap, self.rd = ValueTracker(mg), ValueTracker(gap), ValueTracker(rd)
        self.na = ValueTracker(-1.0)
        self.vis, self.glow, self.fg = ValueTracker(vis), ValueTracker(0.0), ValueTracker(0.0)
        self.edge, self.fill, self.fo, self.dashed, self.bubble, self.sw = edge, fill, fo, dashed, bubble, sw

    def d_touch(self):
        return self.R * np.cos(self.a0) + 0.04

    def _geo(self):
        R, mg, rd = self.R, self.mg.get_value(), self.rd.get_value()
        na = self.na.get_value()
        if na >= 0:
            return R * np.cos(na) + 0.04 + self.gap.get_value(), R, na, na
        d = self.d_touch() + self.gap.get_value()
        ab = float(np.arccos(np.clip((d - 0.04) / R, -1, 1)))
        t = smooth01((mg - 0.5) / 0.5)
        a = ab + (np.pi / 2 - ab) * t
        d = d * (1 - 0.55 * rd)
        return d, R * (1 + 0.2 * rd), a, ab

    def inside(self, p, margin=0.15):
        d, R, a, ab = self._geo()
        R = R - margin
        x, y = p[0], p[1]
        if np.hypot(x + d, y) < R or np.hypot(x - d, y) < R:
            return True
        if self.mg.get_value() > 0.4 and abs(x) <= d and abs(y) < (R + margin) * np.sin(max(a, ab)) - margin:
            return True
        return False

    def _style(self, m, v, gl):
        col = mix(self.edge, "#FFFFFF", 0.45 * gl)
        m.set_stroke(col, self.sw + 4 * gl, opacity=v)
        m.set_fill(self.fill, opacity=(self.fo + 0.28 * self.fg.get_value()) * v)
        return m

    def body_mob(self):
        v = self.vis.get_value()
        s = self.s.get_value()
        if v < 0.01:
            return VGroup(Dot(self.P(0, 0), radius=0.001).set_opacity(0))
        gl = self.glow.get_value()
        d, R, a, ab = self._geo()
        g = VGroup()
        if (d - 0.04) >= R * 0.999:
            for sx in (-1, 1):
                c = Circle(radius=R * s).move_to(self.P(sx * d, 0))
                g.add(self._style(c, v, gl))
        else:
            pts = [self.P(x, y) for x, y in peanut_pts(d, R, a)]
            m = VMobject()
            m.set_points_as_corners(pts + [pts[0]])
            self._style(m, v, gl)
            if self.dashed:
                m = DashedVMobject(m, num_dashes=90, dashed_ratio=0.55)
                m.set_fill(self.fill, opacity=0)
                fm = VMobject()
                fm.set_points_as_corners(pts + [pts[0]])
                fm.set_stroke(opacity=0).set_fill(self.fill, opacity=self.fo * v)
                g.add(fm)
            g.add(m)
        if self.bubble:
            for sx in (-1, 1):
                for rad, st, an, col in ((0.74, 2.0, 0.8, "#BFE6FF"), (0.62, 2.35, 0.55, "#F6C4FF")):
                    g.add(Arc(radius=R * rad * s, start_angle=st, angle=an, arc_center=self.P(sx * d, 0),
                              stroke_color=col, stroke_width=4, stroke_opacity=0.7 * v))
        return g

    def wall_mob(self):
        v = self.vis.get_value()
        g = VGroup(Dot(self.P(0, 0), radius=0.001).set_opacity(0))
        if v < 0.01 or self.na.get_value() >= 0:
            return g
        d, R, a, ab = self._geo()
        mg = self.mg.get_value()
        h0 = R * np.sin(ab)
        gp = h0 * clip01(mg / 0.5)
        if h0 < 0.05 or gp >= h0 - 0.02 or (d - 0.04) >= R * 0.999:
            return g
        gl = self.glow.get_value()
        col = mix(self.edge, "#FFFFFF", 0.45 * gl)
        w = (self.sw - 1.0 + 3 * gl) * (1 - 0.7 * clip01(mg / 0.5)) if self.bubble else self.sw - 1.0 + 3 * gl
        for sx in (-1, 1):
            for sy in (-1, 1):
                g.add(Line(self.P(sx * 0.04, sy * gp), self.P(sx * 0.04, sy * h0), color=col, stroke_width=w,
                           stroke_opacity=v))
        if gp > 0.01:
            # fusion pore: the two cut ends on each side of the gap join in one smooth rounded rim
            # (no free ends; both cytoplasms connect through the gap between the two rims)
            dep = min(0.2, 0.9 * gp)
            for sy in (-1, 1):
                tt = np.linspace(0, 1, 16)
                bz = [(-0.04 * (1 - u) ** 3 + -0.04 * 3 * (1 - u) ** 2 * u + 0.04 * 3 * (1 - u) * u ** 2 + 0.04 * u ** 3,
                       sy * (gp * (1 - u) ** 3 + (gp - dep * 1.33) * 3 * (1 - u) ** 2 * u
                             + (gp - dep * 1.33) * 3 * (1 - u) * u ** 2 + gp * u ** 3)) for u in tt]
                rim = VMobject()
                rim.set_points_smoothly([self.P(x, y) for x, y in bz])
                rim.set_stroke(col, w, opacity=v).set_fill(opacity=0)
                g.add(rim)
        return g

    def mobs(self):
        if not hasattr(self, "_m"):
            self._m = [always_redraw(self.body_mob), always_redraw(self.wall_mob)]
        return self._m


class Solo(Frame):
    """One round cell."""

    def __init__(self, x, y, sc=1.0, R=1.7, vis=1.0, edge=CYAN, fo=0.22):
        super().__init__(x, y, sc)
        self.R, self.vis, self.edge, self.fo = R, ValueTracker(vis), edge, fo
        self.glow = ValueTracker(0.0)

    def inside(self, p, margin=0.15):
        return np.hypot(p[0], p[1]) < self.R - margin

    def body_mob(self):
        v = self.vis.get_value()
        c = Circle(radius=self.R * self.s.get_value()).move_to(self.P(0, 0))
        c.set_stroke(self.edge, 5, opacity=v).set_fill(CYTO, opacity=self.fo * v)
        return c

    def mobs(self):
        if not hasattr(self, "_m"):
            self._m = [always_redraw(self.body_mob)]
        return self._m


class Nuc:
    """A nucleus on a frame: outline, DNA lines (one set, doubling to two), GREEN fill, YELLOW dye ring."""

    def __init__(self, f, lx, ly, r=0.62, lines=0.0, dup=0.0, fill=0.0, ring=0.0, vis=1.0, par=None):
        self.f, self.lx, self.ly, self.r, self.par = f, lx, ly, r, par
        self.lines, self.dup, self.fill = ValueTracker(lines), ValueTracker(dup), ValueTracker(fill)
        self.ring, self.vis, self.pulse = ValueTracker(ring), ValueTracker(vis), ValueTracker(0.0)
        self.fillfn = None

    def c(self):
        return self.f.P(self.lx, self.ly)

    def v(self):
        return self.vis.get_value() * (self.par.vis.get_value() if self.par is not None else 1.0)

    def build(self):
        v = self.v()
        c = self.c()
        if v < 0.01:
            return VGroup(Dot(c, radius=0.001).set_opacity(0))
        s = self.f.s.get_value()
        fl = self.fillfn() if self.fillfn else self.fill.get_value()
        k = 1 + 0.28 * np.sin(np.pi * clip01(self.pulse.get_value()))
        r = self.r * s * k
        col = mix(PURPLE, GREEN, fl)
        circ = Circle(radius=r).move_to(c)
        circ.set_stroke(col, 5, opacity=v).set_fill(col, opacity=(0.2 + 0.62 * fl) * v)
        g = VGroup(circ)
        lo = self.lines.get_value() * v * (1 - 0.55 * fl)
        if lo > 0.02:
            u = r / 0.62
            dp = clip01(self.dup.get_value())
            for xo, ln in ((-0.26, 0.30), (0.0, 0.38), (0.26, 0.27)):
                g.add(Line(c + np.array([xo * u, -ln * u, 0]), c + np.array([xo * u, ln * u, 0]),
                           color=LINEC, stroke_width=4, stroke_opacity=lo))
                if dp > 0.02:
                    off = 0.11 * dp * u
                    g.add(Line(c + np.array([xo * u + off, -ln * u, 0]), c + np.array([xo * u + off, ln * u, 0]),
                               color=LINEC, stroke_width=4, stroke_opacity=lo * dp))
        rg = self.ring.get_value() * v
        if rg > 0.02:
            g.add(Circle(radius=r * (1.24 + 0.7 * (1 - self.ring.get_value()))).move_to(c)
                  .set_stroke(RING, 7, opacity=rg).set_fill(opacity=0))
        return g

    def mob(self):
        if not hasattr(self, "_m"):
            self._m = always_redraw(self.build)
        return self._m


class Specks(VGroup):
    """Dots that really random-walk (fixed seed) inside a region, with optional goal pull, drift, sinks that absorb
    them, exclusion circles (nuclei), staggered start times, and a blur used for the s15 haze."""

    def __init__(self, f, n, color, seed, region=None, r=0.15, sigma=0.5, init=None, par=None, vis=1.0, bound=None):
        super().__init__()
        self.f, self.n, self.region, self.sigma, self.par = f, n, region, sigma, par
        self.rng = np.random.default_rng(seed)
        self.drift, self.pull, self.goal = np.zeros(2), 0.0, None
        self.excl, self.sinks = [], []
        self.vis, self.pulse, self.blur = ValueTracker(vis), ValueTracker(0.0), ValueTracker(0.0)
        self.t, self.r = 0.0, r
        self.start = np.zeros(n)
        self.done = np.zeros(n, bool)
        self.sink_of = np.full(n, -1)
        self.bound = bound
        self.color = color
        self.p = np.zeros((n, 2))
        self.dots = [Dot(radius=r, color=color, stroke_width=0) for _ in range(n)]
        self.add(*self.dots)
        if init is not None:
            self.place(init)
        self.add_updater(self._upd)

    def sample(self, cond=None):
        for _ in range(4000):
            q = np.array([self.rng.uniform(-5.2, 5.2), self.rng.uniform(-2.6, 2.6)])
            if self.region is not None and not self.region(q):
                continue
            if any(np.hypot(q[0] - cx, q[1] - cy) < rr for cx, cy, rr in self.excl):
                continue
            if cond is not None and not cond(q):
                continue
            return q
        return np.array([0.0, 0.0])

    def place(self, cond):
        for i in range(self.n):
            self.p[i] = self.sample(cond)
        self._draw()

    def set_goal_ring(self, cx, cy, r0, r1):
        ang = self.rng.uniform(0, 2 * np.pi, self.n)
        rad = self.rng.uniform(r0, r1, self.n)
        self.goal = np.stack([cx + rad * np.cos(ang), cy + rad * np.sin(ang)], 1)

    def set_goal_point(self, cx, cy, spread=0.0):
        self.goal = np.array([[cx, cy]] * self.n, float) + self.rng.normal(0, spread, (self.n, 2))

    def frac(self):
        return float(self.done.sum()) / self.n

    def frac_of(self, k, total):
        return float((self.sink_of == k).sum()) / total

    def _step(self, dt):
        dt = min(dt, 0.1)
        self.t += dt
        for i in range(self.n):
            if self.done[i] or self.t < self.start[i]:
                continue
            p = self.p[i]
            v = self.drift.copy()
            if self.goal is not None and self.pull > 0:
                v = v + self.pull * (self.goal[i] - p)
            q = p + v * dt + self.sigma * np.sqrt(dt) * self.rng.normal(0, 1, 2)
            hit = -1
            for k, (cx, cy, rr) in enumerate(self.sinks):
                if np.hypot(q[0] - cx, q[1] - cy) < rr:
                    hit = k
            if hit >= 0:
                self.done[i] = True
                self.sink_of[i] = hit
                self.p[i] = q
                continue
            for cx, cy, rr in self.excl:
                w = q - np.array([cx, cy])
                nn = np.hypot(w[0], w[1])
                if nn < rr:
                    q = np.array([cx, cy]) + (w / nn if nn > 1e-6 else np.array([1.0, 0.0])) * rr
            if self.region is not None and not self.region(q):
                if self.region(p):
                    q = p.copy()
            if self.bound is not None:
                q = np.array([np.clip(q[0], self.bound[0], self.bound[1]), np.clip(q[1], self.bound[2], self.bound[3])])
            self.p[i] = q

    def _draw(self):
        s = self.f.s.get_value()
        vis = self.vis.get_value() * (self.par.vis.get_value() if self.par is not None else 1.0)
        pk = 1 + 0.9 * np.sin(np.pi * clip01(self.pulse.get_value()))
        bl = self.blur.get_value()
        for i, d in enumerate(self.dots):
            on = vis > 0.01 and self.t >= self.start[i] and not self.done[i]
            if on:
                w = 2 * self.r * max(s, 0.5) ** 0.6 * pk * (1 + 7 * bl)
                d.set_width(w)
                d.move_to(self.f.P(self.p[i][0], self.p[i][1]))
                d.set_fill(self.color, opacity=vis * (1 - 0.82 * bl))
            else:
                d.set_fill(self.color, opacity=0)
        return self

    def _upd(self, m, dt):
        if dt > 0:
            self._step(dt)
        self._draw()

    def advance(self, sec, h=1 / 15):
        k = int(sec / h)
        for _ in range(k):
            self._step(h)
        self._draw()
        return self

    def snapshot(self):
        g = VGroup()
        s = self.f.s.get_value()
        for i in range(self.n):
            if not self.done[i]:
                g.add(Dot(self.f.P(self.p[i][0], self.p[i][1]), radius=self.r * max(s, 0.5) ** 0.6, color=self.color,
                          stroke_width=0))
        return g


class Spine:
    """The carried picture: two cells, two nuclei, optional dots and specks."""

    def __init__(self, x=0.0, y=WY, sc=1.0, mg=0.0, vis=1.0, lines=0.0, **dk):
        self.duo = Duo(x, y, sc, mg=mg, vis=vis, **dk)
        self.d = self.duo.d_touch()
        self.L = Nuc(self.duo, -self.d, 0.0, lines=lines, par=self.duo)
        self.R = Nuc(self.duo, self.d, 0.0, lines=lines, par=self.duo)
        self.sp = []

    def region(self, ymin=-1.0, ymax=1.0, margin=0.15):
        return lambda p: self.duo.inside(p, margin) and ymin <= p[1] <= ymax

    def excl(self, both=True, which=None):
        e = [(-self.d, 0.0, 0.76), (self.d, 0.0, 0.76)]
        if which == "L":
            return e[:1]
        if which == "R":
            return e[1:]
        return e

    def specks(self, n, color, seed, init=None, ymin=-1.0, ymax=1.0, excl=True, **kw):
        sp = Specks(self.duo, n, color, seed, self.region(ymin, ymax), par=self.duo, **kw)
        if excl:
            sp.excl = self.excl()
        if init is not None:
            sp.place(init)
        self.sp.append(sp)
        return sp

    def mobs(self):
        return self.duo.mobs() + [self.L.mob(), self.R.mob()] + self.sp

    def snap(self):
        return VGroup(self.duo.body_mob(), self.duo.wall_mob(), self.L.build(), self.R.build(),
                      *[s.snapshot() for s in self.sp])


def ftag(f, text, lx, ly, size=30, color=TEXT, weight=NORMAL):
    t = T(text, size, color, weight=weight)
    t.move_to(f.P(lx, ly))
    t.add_updater(lambda m: m.move_to(f.P(lx, ly)))
    return t


def check_mark(at, size=0.34, color=GREEN):
    a, b, c = at + np.array([-0.5, 0.05, 0]) * size * 2, at + np.array([-0.15, -0.38, 0]) * size * 2, at + np.array([0.55, 0.45, 0]) * size * 2
    m = VMobject()
    m.set_points_as_corners([a, b, c])
    m.set_stroke(color, 8).set_fill(opacity=0)
    return m


# ======================================================================= level badge
def solid_hex(h):
    hm = hex_mascot(h)
    back = hm[4].copy().set_fill(BG, 1).set_stroke(width=0)
    g = VGroup(back, hm)
    g.layout_ok = True
    return g


class Badge(VGroup):
    X, Y0, DY, HH = -5.95, 1.88, 0.33, 0.52
    LP = np.array([-5.45, 2.55, 0.0])

    def __init__(self, idx):
        super().__init__()
        self.idx = idx
        X, top = self.X, self.Y0 + 3 * self.DY
        self.rails = VGroup(*[Line([X + s * 0.24, self.Y0 - 0.1, 0], [X + s * 0.24, top + 0.1, 0], color=TEXT, stroke_width=3)
                              for s in (-1, 1)])
        self.rungs = VGroup(*[Line([X - 0.24, self.ry(i), 0], [X + 0.24, self.ry(i), 0], color=TEXT, stroke_width=4)
                              for i in range(4)])
        self.gold = Line([X - 0.2, 0, 0], [X + 0.2, 0, 0], color=GOLD, stroke_width=5).move_to([X, self.ry(idx), 0])
        self.gold.layout_ok = True
        self.hex = solid_hex(self.HH).move_to(self.stand(idx))
        self.label = T(LEV[idx], 32, GOLD, weight=BOLD).move_to(self.LP, aligned_edge=LEFT)
        self.add(self.rails, self.rungs, self.gold, self.hex, self.label)
        self.set_z_index(20)

    def ry(self, i):
        return self.Y0 + i * self.DY

    def stand(self, i):
        return np.array([self.X, self.ry(i) + self.HH / 2 + 0.04, 0.0])

    def hop(self, scene, to, extra=(), run=0.65):
        new = T(LEV[to], 32, GOLD, weight=BOLD).move_to(self.LP, aligned_edge=LEFT)
        new.set_z_index(20)
        scene.play(self.hex.animate(path_arc=-1.1).move_to(self.stand(to)),
                   self.gold.animate.move_to([self.X, self.ry(to), 0]),
                   swap(self.label, new, run_time=run), *extra, run_time=run)
        self.label = new
        self.idx = to
        scene.play(self.hex.animate.shift(DOWN * 0.04), rate_func=there_and_back, run_time=0.15)


class Sc(SpokenScene):
    def until(self, t):
        r = t - self.elapsed()
        if r > 0.02:
            self.wait(r)

    def pulse_nuc(self, n, run=0.6):
        self.play(n.pulse.animate.set_value(1), run_time=run)
        n.pulse.set_value(0)


def stage_box(text, w=2.2, h=0.72, size=34, lit=0.0):
    b = boxed_label(text, TEXT, size=size, box=(w, h), fill_opacity=0.0)
    b.box.set_fill(TEXT, opacity=0.35 * lit).set_stroke(TEXT, 2.5 + 3 * lit)
    return b


def question_text():
    return "In a G1 + S-phase cell, does the G1 nucleus copy early, or wait its turn?"


CARD = dict(y=-3.1, size=28, max_w=11.0, left=-6.2, color=TEXT)
CH_X = (-1.15, 0.05, 1.25)     # the three header chips after the strip is compacted
CH_Y = 3.02


def header_chips(lit=None):
    cs = VGroup(*[boxed_label(t, TEXT, size=26, box=(1.0, 0.50), fill_opacity=0.0) for t in ("G1", "S", "G2")])
    for c, x in zip(cs, CH_X):
        c.move_to([x, CH_Y, 0])
    cs.set_z_index(20)
    return cs


# ======================================================================= schematic fluorescence helpers (s08-s15)
FLUOR_BG = "#06080C"
UNLIT_FILL = "#1F1430"
UNLIT_RIM = "#B08BFF"       # visible lavender-purple rim on near-black ground for phone contrast
FL_GREEN = "#39FF6A"
FL_DIM_TEXT = "#AEB8C4"     # legible muted gray for excluded distractor tags


def _blur2d(arr, k=5):
    """Fast box-blur approximation of a Gaussian blur using pure numpy."""
    out = arr.copy()
    for _ in range(3):
        p = np.pad(out, ((k, k), (k, k)), mode="edge")
        c = np.cumsum(np.cumsum(p, axis=0), axis=1)
        out = (c[2 * k:, 2 * k:] - c[:-2 * k, 2 * k:] - c[2 * k:, :-2 * k] + c[:-2 * k, :-2 * k]) / ((2 * k) ** 2)
    return out


_FLUOR_BG_CACHE = {}


def make_fluor_backdrop(seed=108, w=480, h=270, extra_bg_cells=True):
    """Near-black fluorescence microscope ground: radial vignette, faint sensor grain, dim blurred corner cells."""
    key = (seed, w, h, extra_bg_cells)
    if key not in _FLUOR_BG_CACHE:
        rng = np.random.default_rng(seed)
        yy, xx = np.mgrid[0:h, 0:w]
        nx = (xx - w * 0.5) / (w * 0.5)
        ny = (yy - h * 0.5) / (h * 0.5)
        r2 = nx * nx + ny * ny
        vig = np.clip(1.0 - 0.58 * r2, 0.22, 1.0)
        img = np.zeros((h, w, 3), dtype=np.float32)
        img[..., 0] = 5.0 + 7.0 * vig
        img[..., 1] = 7.0 + 11.0 * vig
        img[..., 2] = 11.0 + 16.0 * vig

        if extra_bg_cells:
            # 3 dim out-of-focus background cells near the outer corners
            specs = [
                (0.11 * w, 0.80 * h, 0.085 * h),
                (0.90 * w, 0.78 * h, 0.095 * h),
                (0.88 * w, 0.20 * h, 0.072 * h),
            ]
            c_layer = np.zeros((h, w), dtype=np.float32)
            n_layer = np.zeros((h, w), dtype=np.float32)
            for cx, cy, rad in specs:
                dist = np.hypot(xx - cx, yy - cy)
                c_layer += np.clip(1.0 - np.abs(dist - rad) / (rad * 0.16), 0.0, 1.0) * 0.65
                c_layer += (dist < rad).astype(np.float32) * 0.18
                n_layer += (dist < rad * 0.42).astype(np.float32) * 0.55
            c_blur = _blur2d(c_layer, k=7)
            n_blur = _blur2d(n_layer, k=7)
            img[..., 0] += c_blur * 14.0 + n_blur * 28.0
            img[..., 1] += c_blur * 42.0 + n_blur * 18.0
            img[..., 2] += c_blur * 50.0 + n_blur * 46.0

        # Faint sensor grain / speckle noise (static, deterministic)
        grain = rng.normal(0.0, 2.6, (h, w, 1)).astype(np.float32)
        img = np.clip(img + grain, 0, 255).astype(np.uint8)
        _FLUOR_BG_CACHE[key] = img
    mob = ImageMobject(_FLUOR_BG_CACHE[key])
    mob.width = config.frame_width
    mob.height = config.frame_height
    mob.move_to(ORIGIN)
    mob.set_z_index(-50)
    mob.layout_ok = True
    return mob


_GLOW_CACHE = {}


def make_green_glow_img(radius, seed=42, px=160):
    """RGBA ImageMobject: bright fluorescent green nucleus with smooth Gaussian halo and subtle granular texture."""
    key = (seed, px)
    if key not in _GLOW_CACHE:
        rng = np.random.default_rng(seed)
        yy, xx = np.mgrid[0:px, 0:px]
        c = (px - 1) * 0.5
        r = np.hypot(xx - c, yy - c) / (px * 0.5)   # 0 at center, 1 at edge
        r_nuc = 0.36
        # Soft Gaussian outer halo
        halo = np.exp(-((np.maximum(r - r_nuc * 0.65, 0.0)) / 0.30) ** 2) * 0.68
        # Crisp bright nucleus interior with feathered edge
        core = 1.0 / (1.0 + np.exp((r - r_nuc) * 26.0))
        # Granular fluorescence speckle inside nucleus
        noise = rng.normal(0.0, 0.16, (px, px)).astype(np.float32)
        speck = np.clip(0.86 + _blur2d(noise, k=1) * 1.4 + noise * 0.55, 0.55, 1.15)
        alpha = np.clip(core * 0.96 + halo * (1.0 - core * 0.45), 0.0, 1.0)
        alpha *= np.clip(1.0 - (r - 0.85) / 0.15, 0.0, 1.0)
        img = np.zeros((px, px, 4), dtype=np.uint8)
        R = np.clip((core * (38.0 * speck) + halo * 22.0), 0, 255)
        G = np.clip((core * (242.0 * speck) + halo * 205.0), 0, 255)
        B = np.clip((core * (98.0 * speck) + halo * 78.0), 0, 255)
        img[..., 0] = R.astype(np.uint8)
        img[..., 1] = G.astype(np.uint8)
        img[..., 2] = B.astype(np.uint8)
        img[..., 3] = (alpha * 255.0).astype(np.uint8)
        _GLOW_CACHE[key] = img
    mob = ImageMobject(_GLOW_CACHE[key])
    mob.width = radius / 0.36 * 2.0
    mob.height = mob.width
    mob.layout_ok = True
    return mob


def fluor_tag(text="schematic fluorescence", size=22):
    """Top-right tag placed just left of the encode-time Hex mark corner."""
    t = T(text, size, FL_DIM_TEXT)
    t.move_to([5.45, 3.06, 0], aligned_edge=RIGHT)
    t.set_z_index(20)
    return t


def fluor_nucleus_group(pos, radius, state="dark", yellow_ring=False, dna_sets=0, seed=42, rim_w=4.5):
    """Build a fluorescence-view nucleus: 'green', 'dark', or 'question'. Returns a Group (supports ImageMobject)."""
    g = Group()
    if state == "green":
        gl = make_green_glow_img(radius, seed=seed)
        gl.move_to(pos)
        g.add(gl)
        rim = Circle(radius=radius, stroke_color="#A8FFC0", stroke_width=2.6, stroke_opacity=0.85, fill_opacity=0).move_to(pos)
        rim.layout_ok = True
        g.add(rim)
    elif state == "dark":
        circ = Circle(radius=radius, stroke_color=UNLIT_RIM, stroke_width=rim_w, stroke_opacity=0.95,
                      fill_color=UNLIT_FILL, fill_opacity=0.92).move_to(pos)
        g.add(circ)
    elif state == "question":
        bg_c = Circle(radius=radius, stroke_opacity=0, fill_color="#121822", fill_opacity=0.88).move_to(pos)
        dash = DashedVMobject(Circle(radius=radius, stroke_color=WHITE_, stroke_width=4.5), num_dashes=20,
                              dashed_ratio=0.58).move_to(pos)
        qm = T("?", max(28, int(round(radius * 78))), WHITE_, weight=BOLD).move_to(pos)
        qm.layout_ok = True
        bg_c.layout_ok = True
        dash.layout_ok = True
        g.add(bg_c, dash, qm)
    if dna_sets > 0 and state in ("dark",):
        u = radius / 0.62
        for xo, ln in ((-0.26, 0.28), (0.0, 0.36), (0.26, 0.25)):
            g.add(Line(pos + np.array([xo * u, -ln * u, 0]), pos + np.array([xo * u, ln * u, 0]),
                       color=LINEC, stroke_width=3.2, stroke_opacity=0.62))
            if dna_sets >= 2:
                off = 0.11 * u
                g.add(Line(pos + np.array([xo * u + off, -ln * u, 0]), pos + np.array([xo * u + off, ln * u, 0]),
                           color=LINEC, stroke_width=3.2, stroke_opacity=0.62))
    if yellow_ring:
        yr = Circle(radius=radius * 1.24, stroke_color=RING, stroke_width=6.0, fill_opacity=0).move_to(pos)
        yr.layout_ok = True
        g.add(yr)
    return g


def fused_outline_mob(center, R=2.15, a0=0.35, sc=1.0, edge=CYAN, sw=4.0, fo=0.10, dashed=False):
    """One continuous fused heterokaryon membrane outline using peanut_pts."""
    d = R * np.cos(a0) + 0.04
    pts = [np.array([center[0] + sc * x, center[1] + sc * y, 0.0]) for x, y in peanut_pts(d, R, np.pi / 2, 48)]
    g = VGroup()
    fill_m = VMobject()
    fill_m.set_points_as_corners(pts + [pts[0]])
    fill_m.set_stroke(opacity=0).set_fill(CYTO, opacity=fo)
    fill_m.layout_ok = True
    g.add(fill_m)
    out = VMobject()
    out.set_points_as_corners(pts + [pts[0]])
    out.set_stroke(edge, sw, opacity=0.92).set_fill(opacity=0)
    if dashed:
        out = DashedVMobject(out, num_dashes=72, dashed_ratio=0.55)
        out.set_stroke(edge, sw, opacity=0.95)
    out.layout_ok = True
    g.add(out)
    return g, d * sc


def build_fluor_heterokaryon(center, sc=1.0, left_state="green", right_state="dark",
                               left_ring=True, right_ring=False, left_dna=0, right_dna=0,
                               edge=CYAN, sw=4.0, fo=0.09, dashed=False, seed=42,
                               with_gold=False, gold_n=10, gold_seed=7, gold_drift=True,
                               nuc_r=0.64, R=2.15, a0=0.35):
    """Build a static/drifting fluorescence heterokaryon Group and return (group, d_sc, nL_pos, nR_pos, gold_group)."""
    center = np.array([center[0], center[1], 0.0])
    body, d_sc = fused_outline_mob(center, R=R, a0=a0, sc=sc, edge=edge, sw=sw, fo=fo, dashed=dashed)
    nL_pos = center + np.array([-d_sc, 0.0, 0.0])
    nR_pos = center + np.array([d_sc, 0.0, 0.0])
    r_sc = nuc_r * sc
    nL = fluor_nucleus_group(nL_pos, r_sc, state=left_state, yellow_ring=left_ring, dna_sets=left_dna, seed=seed)
    nR = fluor_nucleus_group(nR_pos, r_sc, state=right_state, yellow_ring=right_ring, dna_sets=right_dna, seed=seed + 13)
    gold_g = VGroup()
    if with_gold:
        rng = np.random.default_rng(gold_seed)
        d_raw = R * np.cos(a0) + 0.04
        pts_raw = []
        tries = 0
        while len(pts_raw) < gold_n and tries < 2000:
            tries += 1
            lx = rng.uniform(-(d_raw + R * 0.78), d_raw + R * 0.78)
            ly = rng.uniform(-R * 0.78, R * 0.78)
            if not (np.hypot(lx + d_raw, ly) < R - 0.25 or np.hypot(lx - d_raw, ly) < R - 0.25 or (abs(lx) < d_raw and abs(ly) < R - 0.25)):
                continue
            if np.hypot(lx + d_raw, ly) < nuc_r + 0.32 or np.hypot(lx - d_raw, ly) < nuc_r + 0.32:
                continue
            pts_raw.append((lx, ly))
        for k, (lx, ly) in enumerate(pts_raw):
            dot = Dot(center + np.array([sc * lx, sc * ly, 0.0]), radius=max(0.055, 0.095 * sc),
                      color=GOLD, stroke_width=0).set_fill(GOLD, opacity=0.78)
            dot.layout_ok = True
            if gold_drift:
                base = dot.get_center().copy()
                ph = k * 1.37
                amp = 0.09 * sc
                dot.t_acc = 0.0
                dot.prev_off = np.zeros(3)
                def _dr(m, dt, ph=ph, amp=amp):
                    m.t_acc += min(dt, 0.1)
                    off = np.array([amp * np.cos(0.9 * m.t_acc + ph), amp * 0.7 * np.sin(0.75 * m.t_acc + ph), 0.0])
                    m.shift(off - m.prev_off)
                    m.prev_off = off
                dot.add_updater(_dr)
            gold_g.add(dot)
    g = Group(body, gold_g, nL, nR)
    return g, d_sc, nL_pos, nR_pos, gold_g


def build_fluor_solo(center, R=1.65, nuc_r=0.66, state="dark", yellow_ring=False, dna_sets=0, seed=31,
                     edge=CYAN, sw=4.0, fo=0.09, rim_w=4.5):
    center = np.array([center[0], center[1], 0.0])
    body = Circle(radius=R, stroke_color=edge, stroke_width=sw, stroke_opacity=0.88,
                  fill_color=CYTO, fill_opacity=fo).move_to(center)
    body.layout_ok = True
    nuc = fluor_nucleus_group(center, nuc_r, state=state, yellow_ring=yellow_ring, dna_sets=dna_sets,
                              seed=seed, rim_w=rim_w)
    return Group(body, nuc)


def red_x_mark(at, size=0.30, color=RED, sw=7):
    d = np.array([size, size, 0.0])
    e = np.array([size, -size, 0.0])
    return VGroup(Line(at - d, at + d, color=color, stroke_width=sw),
                  Line(at - e, at + e, color=color, stroke_width=sw))


def panel_frame(center, w, h, edge=WHITE_, sw=2.5, dashed=False, dash_n=60):
    rect = RoundedRectangle(corner_radius=0.14, width=w, height=h, stroke_color=edge, stroke_width=sw,
                            fill_color=FLUOR_BG, fill_opacity=0.0).move_to(center)
    if dashed:
        rect = DashedVMobject(rect, num_dashes=dash_n, dashed_ratio=0.58)
        rect.set_stroke(edge, sw, opacity=0.95)
    rect.layout_ok = True
    return rect


# ======================================================================= scenes
class S00Hook(Sc):
    def construct(self):
        sp = Spine(sc=0.6, vis=0.0)
        gold = sp.specks(12, GOLD, 7, init=lambda p: np.hypot(p[0] + 1.45, p[1] + 0.75) < 0.33, ymin=-1.6, ymax=1.6,
                         vis=0.0, sigma=0.45)
        gold.set_goal_point(-1.45, -0.75)
        gold.pull = 0.9
        self.add(*sp.mobs())
        self.add(scope_tag("schematic", color=TEXT))
        self.play(sp.duo.vis.animate.set_value(1), sp.duo.s.animate.set_value(1.0), run_time=1.0)
        self.at("each with a nucleus")
        self.pulse_nuc(sp.L, 0.55)
        self.pulse_nuc(sp.R, 0.55)
        self.at("something in one cell")
        self.play(gold.vis.animate.set_value(1), run_time=0.6)
        self.at("the other cell's nucleus")
        P = sp.duo.P
        arrow = DashedLine(P(-1.0, -0.62), P(-0.1, -0.62), dash_length=0.13, color=GOLD, stroke_width=6)
        arrow.add_tip(tip_length=0.24)
        qc = chip("?", TEXT, 30).move_to(P(0.7, -0.62))
        self.play(Create(arrow), run_time=0.7)
        self.play(FadeIn(qc, scale=0.5), run_time=0.4)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Cell Fusion, From Merged Bubbles to Controls"


class S02G7Bubbles(Sc):
    def construct(self):
        sp = Spine()
        gold = sp.specks(12, GOLD, 7, init=lambda p: np.hypot(p[0] + 1.45, p[1] + 0.75) < 0.33, ymin=-1.6, ymax=1.6,
                         sigma=0.45)
        gold.set_goal_point(-1.45, -0.75)
        gold.pull = 0.9
        gold.advance(4.0)
        P = sp.duo.P
        arrow = DashedLine(P(-1.0, -0.62), P(-0.1, -0.62), dash_length=0.13, color=GOLD, stroke_width=6)
        arrow.add_tip(tip_length=0.24)
        qc = chip("?", TEXT, 30).move_to(P(0.7, -0.62))
        badge = Badge(0)
        self.add(*sp.mobs(), arrow, qc)
        self.play(FadeIn(badge), FadeOut(arrow), FadeOut(qc), *sp.duo.go(x=-4.0, y=-1.35, sc=0.42), run_time=1.1)
        self.at("cell fusion")
        lab = T("cell fusion", 34, TEXT).move_to([-4.0, 0.15, 0])
        self.play(FadeIn(lab, shift=UP * 0.1), run_time=0.5)
        # soap bubbles
        self.at("merging two cells")
        B = Duo(x=2.3, y=-0.45, R=1.55, a0=0.35, gap=0.95, vis=0.0, bubble=True, sw=3.5, fill="#BFE6FF", fo=0.07,
                edge=CYAN)
        self.add(*B.mobs())
        self.play(B.vis.animate.set_value(1), run_time=0.7)
        self.at("soap bubbles")
        self.play(B.gap.animate.set_value(0.0), run_time=0.95, rate_func=smooth)
        self.at("touch and become one")
        self.play(B.mg.animate.set_value(1.0), run_time=1.0, rate_func=linear)
        self.play(B.rd.animate.set_value(1.0), run_time=0.5)
        # the cells do the same
        self.play(B.vis.animate.set_value(0.0), FadeOut(lab), *sp.duo.go(x=0.0, y=WY, sc=1.0), run_time=0.8)
        self.remove(*B.mobs())
        self.at("one cell holds")
        c1 = T("2 cells", 32, TEXT)
        c2 = T("→ 1 cell,", 32, TEXT)
        c3 = T("2 nuclei", 32, TEXT)
        row = VGroup(c1, c2, c3).arrange(RIGHT, buff=0.22).move_to([0, -3.1, 0])
        self.play(sp.duo.mg.animate.set_value(1.0), FadeIn(c1, shift=UP * 0.1), run_time=0.7, rate_func=linear)
        gold.pull = 0.0
        gold.goal = None
        gold.drift = np.array([0.5, 0.0])
        gold.region = sp.region(-1.0, 1.0)
        self.at("two nuclei")
        self.play(sp.L.pulse.animate.set_value(1), sp.R.pulse.animate.set_value(1), FadeIn(VGroup(c2, c3), shift=UP * 0.1), run_time=0.7)
        sp.L.pulse.set_value(0)
        sp.R.pulse.set_value(0)
        self.finish()


class S03HsMerge(Sc):
    def construct(self):
        sp = Spine(mg=1.0)
        gold = sp.specks(12, GOLD, 7, init=lambda p: p[0] < -0.6, ymin=-1.0, ymax=1.0, sigma=0.5)
        gold.bound = (-5, -0.15, -3, 3)
        gold.advance(3.0)
        badge = Badge(0)
        self.add(*sp.mobs(), badge)
        self.at("each cell's membrane")
        badge.hop(self, 1, extra=[sp.duo.mg.animate.set_value(0.0)], run=0.8)
        self.at("membrane")
        lab = T("membrane", 30, TEXT).move_to(sp.duo.P(-2.06, 2.55))
        lead = Line(sp.duo.P(-2.06, 2.28), sp.duo.P(-2.06, 2.16), color=TEXT, stroke_width=3)
        self.play(sp.duo.glow.animate.set_value(1), FadeIn(lab, shift=UP * 0.1), FadeIn(lead), run_time=0.6)
        self.at("keeps it apart")
        self.at("a treatment")
        self.play(sp.duo.glow.animate.set_value(0), FadeOut(lab), FadeOut(lead), run_time=0.5)
        # orange particles
        orng = Specks(sp.duo, 9, ORANGE, 11, region=None, r=0.13, sigma=0.3, par=sp.duo)
        for i in range(9):
            orng.p[i] = np.array([0.1 + 0.25 * i % 1.4 - 0.4, 2.7 + 0.12 * (i % 3)])
        orng.start = np.linspace(0, 1.4, 9) + orng.t
        orng.set_goal_point(0.0, 0.0, 0.0)
        orng.goal[:, 1] = np.linspace(-0.6, 0.6, 9)
        orng.pull = 0.9
        self.add(orng)
        self.at("a certain virus or chemical")
        ft = T("fusion treatment", 30, ORANGE).move_to([1.9, 2.85, 0])
        self.play(FadeIn(ft, shift=DOWN * 0.1), run_time=0.5)
        self.at("makes touching membranes")
        self.at("merge")
        gold.bound = None
        self.play(sp.duo.mg.animate.set_value(0.55), run_time=0.9, rate_func=linear)
        self.play(sp.duo.mg.animate.set_value(1.0), orng.vis.animate.set_value(0), FadeOut(ft), run_time=0.8, rate_func=linear)
        self.finish()


class S04HsShare(Sc):
    def construct(self):
        sp = Spine(mg=1.0)
        gold = sp.specks(12, GOLD, 7, init=lambda p: p[0] < -0.6, ymin=-1.0, ymax=1.0, sigma=0.5)
        gold.bound = (-5, -0.15, -3, 3)
        gold.advance(2.0)
        gold.bound = None
        badge = Badge(1)
        self.add(*sp.mobs(), badge)
        self.play(*sp.duo.go(sc=1.1, y=-0.3), run_time=1.0)
        self.at("their own dna")
        self.play(sp.L.lines.animate.set_value(1), sp.R.lines.animate.set_value(1), run_time=0.7)
        self.at("cytoplasm")
        cy = ftag(sp.duo, "cytoplasm", 0, 1.62, 32)
        self.play(sp.duo.fg.animate.set_value(1), FadeIn(cy), run_time=0.6)
        self.at("the fluid around them")
        self.play(sp.duo.fg.animate.set_value(0), FadeOut(cy), run_time=0.6)
        self.at("molecules from either cell")
        gold.set_goal_ring(sp.d, 0.0, 1.0, 1.25)
        gold.pull = 0.5
        gold.sigma = 0.4
        self.at("reach both nuclei")
        self.at("two different nuclei")
        n1 = ftag(sp.duo, "nucleus 1", -sp.d, -1.35, 28)
        n2 = ftag(sp.duo, "nucleus 2", sp.d, -1.35, 28)
        self.play(FadeIn(n1, shift=UP * 0.1), FadeIn(n2, shift=UP * 0.1), run_time=0.5)
        self.at("heterokaryon")
        het = T("heterokaryon", 38, TEXT, weight=BOLD).move_to([0, -3.15, 0])
        self.play(FadeIn(het, shift=UP * 0.12), run_time=0.6)
        self.finish()


class S05HsMark(Sc):
    def construct(self):
        sp = Spine(mg=1.0, y=-0.3, sc=1.1, lines=1.0)
        badge = Badge(1)
        self.add(*sp.mobs(), badge)
        self.play(sp.duo.mg.animate.set_value(0.0), *sp.duo.go(sc=1.0, y=WY), run_time=0.45)
        self.at("a dye marks")
        dye = ftag(sp.duo, "dye", -sp.d, 1.45, 32, RING)
        self.play(sp.L.ring.animate.set_value(1), FadeIn(dye, shift=DOWN * 0.1), run_time=0.7)
        self.at("before fusing")
        self.play(sp.duo.mg.animate.set_value(1.0), FadeOut(dye), run_time=1.5, rate_func=linear)
        self.at("traced to its parent cell")
        gl = Solo(-5.25, WY, R=0.5, sc=1.0)
        gr = Solo(5.25, WY, R=0.5, sc=1.0)
        gnl = Nuc(gl, 0, 0, r=0.2, ring=1.0, lines=0.0)
        gnr = Nuc(gr, 0, 0, r=0.2)
        ghosts = []
        for g in (gl, gr):
            g.edge = CYAN
            ghosts.extend(g.mobs())
        ghosts += [gnl.mob(), gnr.mob()]
        ln1 = DashedLine(sp.duo.P(-sp.d - 0.95, 0), [-5.8 + 0.7, WY, 0], dash_length=0.12, color=TEXT, stroke_width=3)
        ln2 = DashedLine(sp.duo.P(sp.d + 0.95, 0), [5.8 - 0.7, WY, 0], dash_length=0.12, color=TEXT, stroke_width=3)
        ln1 = DashedLine([-3.0, WY, 0], [-4.7, WY, 0], dash_length=0.12, color=TEXT, stroke_width=3)
        ln2 = DashedLine([3.0, WY, 0], [4.7, WY, 0], dash_length=0.12, color=TEXT, stroke_width=3)
        gs = VGroup(*ghosts)
        self.play(FadeIn(gs), Create(ln1), Create(ln2), run_time=1.0)
        self.at("parent cell")
        pl = T("parent cell", 28, TEXT).move_to([-5.25, WY - 1.0, 0])
        pr = T("parent cell", 28, TEXT).move_to([5.25, WY - 1.0, 0])
        self.play(FadeIn(pl), FadeIn(pr), run_time=0.5)
        self.finish()


class S07ColPhases(Sc):
    def construct(self):
        badge = Badge(1)
        self.add(badge)
        xs = (-1.5, 1.75, 5.0)
        boxes = [stage_box(t).move_to([x, 2.85, 0]) for t, x in zip(("G1", "S", "G2"), xs)]
        arrows = [Arrow([xs[i] + 1.15, 2.85, 0], [xs[i + 1] - 1.15, 2.85, 0], buff=0, color=TEXT, stroke_width=4,
                        max_tip_length_to_length_ratio=0.35) for i in range(2)]
        strip = VGroup(*boxes, *arrows)
        self.at("a cell copies")
        badge.hop(self, 2, extra=[FadeIn(strip)], run=0.65)
        fr = [Frame(x, 0.6, 1.0) for x in xs]
        ns = [Nuc(f, 0, 0, r=1.05, lines=1.0, dup=d) for f, d in zip(fr, (0.0, 0.0, 1.0))]
        self.add(*[n.mob() for n in ns])
        for n in ns:
            n.vis.set_value(0.0)
        self.play(*[n.vis.animate.set_value(1.0) for n in ns], run_time=0.5)
        self.add(scope_tag("schematic", color=TEXT))
        self.at("in one stage")
        cop = T("copying", 30, TEXT).move_to([xs[1], -1.0, 0])
        self.play(ns[1].dup.animate.set_value(1.0), FadeIn(cop, shift=UP * 0.1), run_time=1.2, rate_func=linear)
        self.at("s phase")
        self.play(boxes[1].box.animate.set_fill(TEXT, 0.35).set_stroke(TEXT, 5.5), run_time=0.4)
        self.at("comes g1")
        self.play(boxes[0].box.animate.set_fill(TEXT, 0.35).set_stroke(TEXT, 5.5), run_time=0.4)
        self.at("not yet copied")
        t1 = T("not yet copied", 30, TEXT).move_to([xs[0], -1.0, 0])
        self.play(FadeIn(t1, shift=UP * 0.1), run_time=0.5)
        self.at("after it comes g2")
        self.play(boxes[2].box.animate.set_fill(TEXT, 0.35).set_stroke(TEXT, 5.5), run_time=0.4)
        self.at("already copied")
        t3 = T("already copied", 30, TEXT).move_to([xs[2], -1.0, 0])
        self.play(FadeIn(t3, shift=UP * 0.1), run_time=0.5)
        self.finish()


def strip_state_end():
    """The s07 end picture, rebuilt for the start of s08 (boxes lit as at the end, nuclei, tags)."""
    xs = (-1.5, 1.75, 5.0)
    boxes = [stage_box(t, lit=1.0).move_to([x, 2.85, 0]) for t, x in zip(("G1", "S", "G2"), xs)]
    arrows = [Arrow([xs[i] + 1.15, 2.85, 0], [xs[i + 1] - 1.15, 2.85, 0], buff=0, color=TEXT, stroke_width=4,
                    max_tip_length_to_length_ratio=0.35) for i in range(2)]
    fr = [Frame(x, 0.6, 1.0) for x in xs]
    ns = [Nuc(f, 0, 0, r=1.05, lines=1.0, dup=d) for f, d in zip(fr, (0.0, 1.0, 1.0))]
    tags = [T(t, 30, TEXT).move_to([x, -1.0, 0]) for t, x in zip(("not yet copied", "copying", "already copied"), xs)]
    return xs, boxes, arrows, ns, tags


class S08ColReadout(Sc):
    def construct(self):
        # Beat 1: compact s07 strip to chips; fuse S + G1 on near-black ground; brief GREEN DNA tag wash
        bg = make_fluor_backdrop(seed=108, extra_bg_cells=False)
        self.add(bg)
        badge = Badge(2)
        xs, boxes, arrows, ns, tags = strip_state_end()
        self.add(badge, *boxes, *arrows, *[n.mob() for n in ns], *tags)

        sp = Spine(y=-0.35, mg=0.0, vis=0.0, lines=1.0)
        sp.L.dup.set_value(0.5)
        sp.L.ring.set_value(1.0)
        gold = sp.specks(10, GOLD, 7, init=lambda p: p[0] < -0.6, ymin=-1.0, ymax=1.0, sigma=0.45, vis=1.0, r=0.11)
        gold.advance(1.5)
        self.add(*sp.mobs())
        chips = header_chips()
        self.play(sp.duo.vis.animate.set_value(1),
                  *[ReplacementTransform(b, c) for b, c in zip(boxes, chips)],
                  *[FadeOut(a) for a in arrows], *[FadeOut(t) for t in tags],
                  *[n.vis.animate.set_value(0) for n in ns], run_time=0.85)
        tg = [ftag(sp.duo, "S", -sp.d, -1.42, 32), ftag(sp.duo, "G1", sp.d, -1.42, 32)]
        self.play(*[FadeIn(t, shift=UP * 0.08) for t in tg], run_time=0.35)

        self.at("fused cells")
        orng = Specks(sp.duo, 10, ORANGE, 11, region=None, r=0.11, sigma=0.25, par=sp.duo)
        for i in range(10):
            orng.p[i] = np.array([(i % 5 - 2.0) * 0.22, 2.2 if i < 5 else -2.2])
        orng.set_goal_point(0.0, 0.0, 0.0)
        orng.goal[:, 1] = np.linspace(-0.7, 0.7, 10)
        orng.pull = 1.4
        self.add(orng)
        self.play(sp.duo.mg.animate.set_value(1.0), run_time=1.35, rate_func=linear)
        self.play(orng.vis.animate.set_value(0), run_time=0.35)

        self.at("added a tagged dna building block")
        rng = np.random.default_rng(21)
        wash = VGroup(*[
            Dot(np.array([rng.uniform(-5.8, 5.8), rng.uniform(-2.6, 2.3), 0.0]),
                radius=rng.uniform(0.05, 0.095), color="#9DFFB2", stroke_width=0).set_fill("#9DFFB2", opacity=0.62)
            for _ in range(36)
        ])
        for d in wash:
            d.layout_ok = True
        tag_lab = T("DNA tag", 32, FL_GREEN, weight=BOLD).move_to([3.55, 2.05, 0])
        self.play(FadeIn(wash, shift=DOWN * 0.25), FadeIn(tag_lab, shift=DOWN * 0.08), run_time=0.7)
        self.play(FadeOut(wash, shift=DOWN * 0.35), FadeOut(tag_lab), run_time=0.8)

        # Beat 2: clear Beat 1 completely first, then bring in schematic fluorescence microscope readout key
        self.at("shown here as a fluorescence view")
        bg_fluor = make_fluor_backdrop(seed=108, extra_bg_cells=True)
        ftag_lbl = fluor_tag("schematic fluorescence")
        kL = build_fluor_solo([-3.15, -0.35, 0], R=1.68, nuc_r=0.68, state="green", yellow_ring=True, seed=31, sw=3.5)
        kR = build_fluor_solo([3.15, -0.35, 0], R=1.68, nuc_r=0.68, state="dark", yellow_ring=False, seed=32, sw=3.5, rim_w=4.5)
        hL = T("S (copying)", 32, TEXT, weight=BOLD).move_to([-3.15, 1.75, 0])
        hR = T("G1 (not copying)", 32, TEXT, weight=BOLD).move_to([3.15, 1.75, 0])
        cL = T("copied DNA: bright glow", 28, FL_GREEN).move_to([-3.15, -2.55, 0])
        cR = T("no copying: dark", 28, UNLIT_RIM).move_to([3.15, -2.55, 0])

        self.play(
            FadeOut(VGroup(*tg)),
            sp.duo.vis.animate.set_value(0),
            sp.L.vis.animate.set_value(0),
            sp.R.vis.animate.set_value(0),
            gold.vis.animate.set_value(0),
            run_time=0.35,
        )
        self.remove(*sp.mobs(), *tg)
        self.play(
            FadeIn(bg_fluor),
            FadeIn(ftag_lbl),
            FadeIn(kL), FadeIn(kR),
            FadeIn(hL), FadeIn(hR),
            run_time=0.6,
        )
        self.remove(bg)

        self.at("glows bright green")
        self.play(FadeIn(cL, shift=UP * 0.08), run_time=0.5)
        self.at("dark means")
        self.play(FadeIn(cR, shift=UP * 0.08), run_time=0.5)
        self.finish()


def s09_fluor_scene(gold_drift=True):
    """Exact shared dark schematic fluorescence frame for s09_col_predict and s10_pause."""
    bg = make_fluor_backdrop(seed=108, extra_bg_cells=True)
    badge = Badge(2)
    chips = header_chips()
    ft = fluor_tag("schematic fluorescence")
    het, d_sc, nL_pos, nR_pos, gold_g = build_fluor_heterokaryon(
        [0.0, -0.25, 0.0], sc=1.05,
        left_state="green", right_state="question",
        left_ring=True, right_ring=False,
        edge=CYAN, sw=4.2, fo=0.09, seed=42,
        with_gold=True, gold_n=12, gold_seed=7, gold_drift=gold_drift,
    )
    tgS = T("S", 30, TEXT, weight=BOLD).move_to([nL_pos[0], nL_pos[1] - 1.38, 0])
    tgG = T("G1", 30, TEXT, weight=BOLD).move_to([nR_pos[0], nR_pos[1] - 1.38, 0])
    ptr = Arrow(nR_pos + np.array([0.0, 2.05, 0.0]), nR_pos + np.array([0.0, 0.90, 0.0]),
                buff=0, color=WHITE_, stroke_width=6.5, max_tip_length_to_length_ratio=0.40)
    ptr.layout_ok = True
    return bg, badge, chips, ft, het, tgS, tgG, ptr, gold_g, nR_pos


class S09ColPredict(Sc):
    def construct(self):
        bg, badge, chips, ft, het, tgS, tgG, ptr, gold_g, nR_pos = s09_fluor_scene(gold_drift=True)
        self.add(bg, badge, chips, ft, het, tgS, tgG)
        self.at("does the g1 nucleus")
        ptr.shift(UP * 0.55)
        self.add(ptr)
        self.play(ptr.animate.shift(DOWN * 0.55), run_time=0.55, rate_func=rush_from)
        q = question_card(question_text(), **CARD)
        self.play(FadeIn(q.question), run_time=0.55)
        self.finish()


class S10Pause(PredictPause):
    QUESTION = question_text()
    CARD = CARD
    RING_AT = (5.75, -3.0, 0)
    SECONDS = 4.5

    def backdrop(self):
        bg, badge, chips, ft, het, tgS, tgG, ptr, gold_g, nR_pos = s09_fluor_scene(gold_drift=False)
        return Group(bg, badge, chips, ft, het, tgS, tgG, ptr)


class S11ColAnswer(Sc):
    def construct(self):
        # Start from the exact s09/s10 fluorescence frame
        bg, badge, chips, ft, het, tgS, tgG, ptr, gold_g, nR_pos = s09_fluor_scene(gold_drift=True)
        self.add(bg, badge, chips, ft, het, tgS, tgG, ptr)

        # Build main heterokaryon in center-left target position (dark G1 first, then lights up green)
        sc_t = 0.86
        cx_t, cy_t = -1.65, -0.15
        het_dark, d_t, nL_t, nR_t, gold_t = build_fluor_heterokaryon(
            [cx_t, cy_t, 0.0], sc=sc_t,
            left_state="green", right_state="dark",
            left_ring=True, right_ring=False,
            edge=CYAN, sw=4.2, fo=0.09, seed=42,
            with_gold=True, gold_n=12, gold_seed=7, gold_drift=True,
        )
        nR_green = fluor_nucleus_group(nR_t, 0.64 * sc_t, state="green", yellow_ring=False, seed=55)
        lbl_both = T("G1 + S: both glow", 30, FL_GREEN, weight=BOLD).move_to([cx_t, -2.42, 0])

        self.at("early")
        for d in gold_g:
            d.clear_updaters()
        self.play(
            FadeOut(ptr), FadeOut(tgS), FadeOut(tgG),
            het.animate.scale(sc_t / 1.05).move_to([cx_t, cy_t, 0.0]),
            run_time=0.55,
        )
        # Replace aligned body/gold/S-nucleus seamlessly; swap G1 nucleus sequentially from '?' to dark purple
        self.remove(het[0], het[1], het[2])
        self.add(het_dark[0], het_dark[1], het_dark[2])
        self.play(FadeOut(het[3]), run_time=0.15)
        self.remove(het)
        self.play(FadeIn(het_dark[3]), run_time=0.15)

        self.at("both nuclei glow bright green")
        # Smoothly light up G1 nucleus from dark PURPLE to bright GREEN fluorescent glow
        self.play(FadeIn(nR_green), FadeIn(lbl_both, shift=UP * 0.08), run_time=0.95)

        # Right third: crisp smaller square fluorescence inset of unfused G1 cell staying dark PURPLE + clock
        self.at("on its own")
        ix, iy = 4.35, -0.35
        inset_box = panel_frame([ix, iy, 0.0], 3.15, 3.15, edge="#7C8D9E", sw=2.6)
        unfused = build_fluor_solo([ix, iy + 0.05, 0.0], R=0.98, nuc_r=0.40, state="dark", seed=61, sw=3.2, rim_w=4.0)
        clock_c = np.array([ix + 1.02, iy + 1.02, 0.0])
        ct = ValueTracker(0.0)
        face = Circle(radius=0.28, color=TEXT, stroke_width=3.2).move_to(clock_c)
        hand = always_redraw(lambda: Line(
            clock_c,
            clock_c + 0.21 * np.array([np.sin(ct.get_value()), np.cos(ct.get_value()), 0.0]),
            color=TEXT, stroke_width=3.5,
        ))
        unfused_lbl = T("unfused G1: dark", 26, UNLIT_RIM, weight=BOLD).move_to([ix, iy - 1.98, 0])
        self.play(FadeIn(inset_box), FadeIn(unfused), FadeIn(face), FadeIn(hand),
                  FadeIn(unfused_lbl, shift=UP * 0.08), run_time=0.65)
        self.play(ct.animate.set_value(2 * np.pi), run_time=2.4, rate_func=linear)

        # Pulse GOLD dots with warm glow + 'start-copying signal (schematic)' + thin arrow from 'S' chip to gold dots
        self.at("s phase cytoplasm")
        gold_pulse = VGroup(*[
            Dot(d.get_center(), radius=0.14, color=GOLD, stroke_width=0).set_fill(GOLD, opacity=0.85)
            for d in gold_t
        ])
        for d in gold_pulse:
            d.layout_ok = True
        sig_lbl = T("start-copying signal (schematic)", 26, GOLD, weight=BOLD).move_to([cx_t, -3.14, 0])
        target_dot = gold_t[3].get_center()
        s_arrow = Arrow(chips[1].get_bottom() + DOWN * 0.06,
                        target_dot + np.array([0.16, 0.16, 0.0]),
                        buff=0, color=GOLD, stroke_width=4.5, tip_length=0.28, max_tip_length_to_length_ratio=0.35)
        s_arrow.layout_ok = True
        self.play(FadeIn(gold_pulse), Create(s_arrow), FadeIn(sig_lbl, shift=UP * 0.08), run_time=0.65)
        self.play(FadeOut(gold_pulse), run_time=0.6)
        self.finish()


class S12ColG2(Sc):
    def construct(self):
        bg = make_fluor_backdrop(seed=108, extra_bg_cells=True)
        badge = Badge(2)
        chips = header_chips()
        ft = fluor_tag("schematic fluorescence")
        self.add(bg, badge, chips, ft)

        # Start left panel from s11 position, then slide smoothly to left half
        sc_p = 0.64
        lx, rx, py = -3.15, 3.15, -0.10
        het_s11, _, _, _, _ = build_fluor_heterokaryon(
            [-1.65, -0.35, 0.0], sc=0.88,
            left_state="green", right_state="green",
            left_ring=True, right_ring=False,
            edge=CYAN, sw=4.0, fo=0.09, seed=42,
            with_gold=True, gold_n=10, gold_seed=7, gold_drift=True,
        )
        het_L, _, _, _, _ = build_fluor_heterokaryon(
            [lx, py, 0.0], sc=sc_p,
            left_state="green", right_state="green",
            left_ring=True, right_ring=False,
            edge=CYAN, sw=3.8, fo=0.09, seed=42,
            with_gold=True, gold_n=8, gold_seed=7, gold_drift=True,
        )
        hL = T("G1 + S", 32, TEXT, weight=BOLD).move_to([lx, 1.58, 0])
        subL = T("both glow", 28, FL_GREEN).move_to([lx, -2.46, 0])
        self.add(het_s11)

        # Right panel: G2 + S heterokaryon (double purple lines in G2 nucleus matching s07)
        het_R, dR, nLR, nRR, _ = build_fluor_heterokaryon(
            [rx, py, 0.0], sc=sc_p,
            left_state="green", right_state="dark",
            left_ring=True, right_ring=False, right_dna=2,
            edge=CYAN, sw=3.8, fo=0.09, seed=72,
            with_gold=True, gold_n=8, gold_seed=41, gold_drift=True,
        )
        hR = T("G2 + S", 32, TEXT, weight=BOLD).move_to([rx, 1.58, 0])
        subR = T("only S glows", 28, TEXT).move_to([rx, -2.46, 0])

        self.at("in a g2")
        self.play(het_s11.animate.scale(sc_p / 0.88).move_to([lx, py, 0]), FadeIn(hL), FadeIn(subL), run_time=0.8)
        self.play(FadeIn(het_R), FadeIn(hR), run_time=0.75)

        self.at("stayed dark")
        self.play(FadeIn(subR, shift=UP * 0.08), run_time=0.45)

        self.at("under these conditions")
        uc = T("under these conditions", 22, FL_DIM_TEXT).move_to([5.95, -3.14, 0], aligned_edge=RIGHT)
        self.play(FadeIn(uc, shift=UP * 0.08), run_time=0.45)

        self.at("already copied")
        ac = T("already copied", 24, UNLIT_RIM, weight=BOLD).move_to([nRR[0], -1.90, 0])
        self.play(chips[2][0].animate.scale(1.22), FadeIn(ac, shift=UP * 0.08), run_time=0.35)
        self.play(chips[2][0].animate.scale(1.0 / 1.22), run_time=0.3)
        self.finish()


class S13GradG1g1(Sc):
    def construct(self):
        bg = make_fluor_backdrop(seed=108, extra_bg_cells=True)
        badge = Badge(2)
        chips = header_chips()
        ft = fluor_tag("schematic fluorescence")
        self.add(bg, badge, chips, ft)

        # Carry s12 two panels briefly, then shift into clean 3-panel row on Beat 1
        sc_2, py_2 = 0.68, -0.35
        het_L2, _, _, _, _ = build_fluor_heterokaryon(
            [-3.15, py_2, 0.0], sc=sc_2, left_state="green", right_state="green",
            left_ring=True, right_ring=False, edge=CYAN, sw=3.6, seed=42, with_gold=True, gold_n=8, gold_seed=7,
        )
        het_R2, _, _, _, _ = build_fluor_heterokaryon(
            [3.15, py_2, 0.0], sc=sc_2, left_state="green", right_state="dark",
            left_ring=True, right_ring=False, right_dna=2, edge=CYAN, sw=3.6, seed=72, with_gold=True, gold_n=8, gold_seed=41,
        )
        self.add(het_L2, het_R2)

        # BEAT 1: Three equal panels side by side
        sc_3, py_3 = 0.43, -0.35
        xs_3 = (-4.3, 0.0, 4.3)
        p3, _, _, _, _ = build_fluor_heterokaryon(
            [xs_3[2], py_3, 0.0], sc=sc_3, left_state="dark", right_state="dark",
            left_ring=True, right_ring=False, left_dna=1, right_dna=1, edge=CYAN, sw=3.5, seed=82, with_gold=False,
        )
        t1 = T("G1 + S", 28, TEXT, weight=BOLD).move_to([xs_3[0], 1.15, 0])
        s1 = T("both glow", 24, FL_GREEN).move_to([xs_3[0], -1.85, 0])
        t2 = T("G2 + S", 28, TEXT, weight=BOLD).move_to([xs_3[1], 1.15, 0])
        s2 = T("only S glows", 24, TEXT).move_to([xs_3[1], -1.85, 0])
        t3 = T("G1 + G1", 28, TEXT, weight=BOLD).move_to([xs_3[2], 1.15, 0])
        s3 = T("both dark: none early", 22, UNLIT_RIM).move_to([xs_3[2], -1.85, 0])

        self.at("what could fool")
        badge.hop(self, 3, extra=[
            FadeOut(chips),
            het_L2.animate.scale(sc_3 / sc_2).move_to([xs_3[0], py_3, 0]),
            het_R2.animate.scale(sc_3 / sc_2).move_to([xs_3[1], py_3, 0]),
            FadeIn(VGroup(t1, s1, t2, s2)),
        ], run=0.75)

        self.at("fuse g1")
        orng_rng = np.random.default_rng(13)
        orng = VGroup(*[
            Dot([xs_3[2] + orng_rng.normal(0.0, 0.14), py_3 + orng_rng.uniform(-0.62, 0.62), 0.0],
                radius=orng_rng.uniform(0.045, 0.072), color=ORANGE, stroke_width=0)
            .set_fill(ORANGE, opacity=orng_rng.uniform(0.45, 0.78))
            for _ in range(8)
        ])
        for d in orng:
            d.layout_ok = True
        self.play(FadeIn(p3), FadeIn(orng), FadeIn(t3), FadeIn(s3), run_time=0.7)
        self.play(FadeOut(orng, scale=1.18), run_time=0.9)

        # BEAT 2: Two large G1 + G1 panels side by side (EXPECTED vs FAILURE)
        self.at("expected")
        lx, rx, py_b = -3.15, 3.15, -0.32
        fw, fh = 5.65, 3.65
        sc_b = 0.60
        exp_box = panel_frame([lx, py_b, 0.0], fw, fh, edge=GREEN, sw=3.2, dashed=False)
        exp_het, _, _, _, _ = build_fluor_heterokaryon(
            [lx, py_b, 0.0], sc=sc_b, left_state="dark", right_state="dark",
            left_ring=True, right_ring=False, left_dna=1, right_dna=1, edge=CYAN, sw=3.8, seed=85, with_gold=False,
        )
        exp_hdr = T("EXPECTED", 30, GREEN, weight=BOLD).move_to([lx - 0.35, py_b + 2.18, 0])
        exp_ck = check_mark(np.array([lx + 1.25, py_b + 2.18, 0.0]), size=0.22, color=GREEN)
        exp_sub = T("both dark: none early", 26, TEXT).move_to([lx, -2.48, 0])

        self.play(
            FadeOut(het_L2), FadeOut(het_R2), FadeOut(p3),
            FadeOut(VGroup(t1, s1, t2, s2, t3, s3)),
            FadeIn(exp_box), FadeIn(exp_het), FadeIn(exp_hdr), Create(exp_ck), FadeIn(exp_sub),
            run_time=0.85,
        )

        self.at("if both glow early")
        fail_box = panel_frame([rx, py_b, 0.0], fw, fh, edge=RED, sw=4.0, dashed=True, dash_n=48)
        fail_het, _, _, _, _ = build_fluor_heterokaryon(
            [rx, py_b, 0.0], sc=sc_b, left_state="green", right_state="green",
            left_ring=True, right_ring=False, edge=RED, sw=3.6, dashed=True, seed=91, with_gold=False,
        )
        fail_hdr = T("FAILURE", 30, RED, weight=BOLD).move_to([rx - 0.35, py_b + 2.18, 0])
        fail_x = red_x_mark(np.array([rx + 1.15, py_b + 2.18, 0.0]), size=0.20, color=RED, sw=6)
        fail_sub = T("both glow early", 26, FL_GREEN).move_to([rx, -2.48, 0])
        self.play(FadeIn(fail_box), FadeIn(fail_het), FadeIn(fail_hdr), Create(fail_x), FadeIn(fail_sub), run_time=0.85)

        self.at("not s")
        chip_sp = boxed_label("S-phase cytoplasm", TEXT, size=22, box=(3.4, 0.46), fill_opacity=0.0).move_to([rx, -3.18, 0])
        qmark = T("?", 60, TEXT, weight=BOLD).next_to(chip_sp, RIGHT, buff=0.2).set_y(-3.05)
        self.play(FadeIn(chip_sp), run_time=0.3)
        self.play(FadeIn(qmark, scale=1.3), run_time=0.45)
        self.finish()


class S15GradLimit(Sc):
    def construct(self):
        bg = make_fluor_backdrop(seed=115, extra_bg_cells=True)
        badge = Badge(3)
        ft = fluor_tag("schematic fluorescence field")
        self.add(bg, badge, ft)

        # Wide field of cells seen from above
        sc_f = 0.42
        # True heterokaryon 1 (G1 + S: both green)
        h1, _, _, _, _ = build_fluor_heterokaryon(
            [-2.9, 0.85, 0.0], sc=sc_f, left_state="green", right_state="green",
            left_ring=True, right_ring=False, edge=CYAN, sw=3.6, seed=42, with_gold=False,
        )
        # True heterokaryon 2 (G2 + S: S green, G2 dark)
        h2, _, _, _, _ = build_fluor_heterokaryon(
            [-2.3, -1.95, 0.0], sc=sc_f, left_state="green", right_state="dark",
            left_ring=True, right_ring=False, right_dna=2, edge=CYAN, sw=3.6, seed=72, with_gold=False,
        )
        # Distractor 1: two touching SEPARATE cells (dyed + plain, NOT fused)
        d1_L = build_fluor_solo([2.25, 0.85, 0.0], R=0.82, nuc_r=0.31, state="green", yellow_ring=True, seed=51, sw=3.2)
        d1_R = build_fluor_solo([3.92, 0.85, 0.0], R=0.82, nuc_r=0.31, state="dark", yellow_ring=False, seed=52, sw=3.2)
        d1 = Group(d1_L, d1_R)
        # Distractor 2: one continuous outline around two PLAIN nuclei (no yellow ring)
        d2, _, _, _, _ = build_fluor_heterokaryon(
            [2.95, -1.95, 0.0], sc=sc_f, left_state="dark", right_state="dark",
            left_ring=False, right_ring=False, edge=CYAN, sw=3.4, seed=63, with_gold=False,
        )

        field = Group(h1, h2, d1, d2)
        self.at("score")
        self.play(FadeIn(field), run_time=0.8)

        self.at("a dyed and an undyed nucleus in one membrane")
        ck1 = check_mark(np.array([-0.75, 0.85, 0.0]), size=0.25, color=GREEN)
        sc_t1 = T("score", 26, GREEN, weight=BOLD).move_to([-2.9, -0.45, 0])
        ck2 = check_mark(np.array([-0.15, -1.95, 0.0]), size=0.25, color=GREEN)
        sc_t2 = T("score", 26, GREEN, weight=BOLD).move_to([-2.3, -3.14, 0])
        nf = T("not fused", 26, FL_DIM_TEXT, weight=BOLD).move_to([3.08, -0.45, 0])
        pu = T("partner unknown", 26, FL_DIM_TEXT, weight=BOLD).move_to([2.95, -3.14, 0])
        # Semi-transparent dark dim masks reliably fade the two distractors (handles nested ImageMobject too)
        dim1 = RoundedRectangle(corner_radius=0.2, width=3.55, height=1.85, stroke_opacity=0,
                                fill_color=FLUOR_BG, fill_opacity=0.68).move_to([3.08, 0.85, 0])
        dim2 = RoundedRectangle(corner_radius=0.2, width=3.75, height=2.0, stroke_opacity=0,
                                fill_color=FLUOR_BG, fill_opacity=0.68).move_to([2.95, -1.95, 0])
        dim1.layout_ok = True
        dim2.layout_ok = True
        self.play(
            FadeIn(dim1), FadeIn(dim2),
            Create(ck1), Create(ck2),
            FadeIn(sc_t1), FadeIn(sc_t2),
            FadeIn(nf), FadeIn(pu),
            run_time=0.75,
        )

        # Smoothly zoom into shared cytoplasm of G1 + S heterokaryon: GOLD dots blur to soft warm haze + empty molecule? box
        self.at("a signal exists")
        Z, _, _, _, z_gold = build_fluor_heterokaryon(
            [-1.75, -0.40, 0.0], sc=0.82, left_state="green", right_state="green",
            left_ring=True, right_ring=False, edge=CYAN, sw=4.0, fo=0.10, seed=42,
            with_gold=True, gold_n=12, gold_seed=81, gold_drift=True,
        )
        self.play(
            FadeOut(field), FadeOut(dim1), FadeOut(dim2),
            FadeOut(VGroup(ck1, ck2, sc_t1, sc_t2, nf, pu)),
            FadeIn(Z),
            run_time=0.7,
        )
        # Soft warm GOLD haze over shared cytoplasm
        haze = VGroup(*[
            Circle(radius=rr, stroke_opacity=0, fill_color=GOLD, fill_opacity=op).move_to([-1.75, -0.40, 0.0])
            for rr, op in ((1.75, 0.08), (1.35, 0.12), (0.95, 0.16), (0.58, 0.18))
        ])
        for c in haze:
            c.layout_ok = True
        sig_lbl = T("signal", 34, GOLD, weight=BOLD).move_to([-1.75, 2.05, 0.0])
        self.play(FadeIn(haze), z_gold.animate.set_opacity(0.28), FadeIn(sig_lbl, shift=DOWN * 0.08), run_time=0.85)

        self.at("not which molecule")
        box = DashedVMobject(RoundedRectangle(corner_radius=0.14, width=2.8, height=2.6, stroke_color=TEXT, stroke_width=4),
                             num_dashes=42).move_to([4.15, -0.40, 0.0])
        ml = T("molecule?", 32, TEXT, weight=BOLD).move_to([4.15, 1.35, 0.0])
        self.play(Create(box), FadeIn(ml, shift=DOWN * 0.08), run_time=0.75)
        self.finish()


class Rim(VGroup):
    """Membrane proteins as dots that random-walk along a stadium outline (1-D diffusion in arc length)."""

    def __init__(self, f, n, seed, sigma=0.22):
        super().__init__()
        self.f, self.n, self.sigma = f, n, sigma
        self.rng = np.random.default_rng(seed)
        pts = np.array(peanut_pts(2.15 * 0.0 + 0.04 + 2.15 * np.cos(0.35), 2.15, np.pi / 2, 120))
        pts = np.vstack([pts, pts[:1]])
        seg = np.hypot(*(pts[1:] - pts[:-1]).T)
        self.cum = np.concatenate([[0], np.cumsum(seg)])
        self.pts, self.tot = pts, self.cum[-1]
        self.u = (np.arange(n) + 0.5) / n
        self.dots = [Dot(radius=0.08, color=(MAGENTA if k < n // 2 else BLUE2), stroke_width=0) for k in range(n)]
        self.cols = [(MAGENTA if k < n // 2 else BLUE2) for k in range(n)]
        self.add(*self.dots)
        self.add_updater(self._upd)
        self._place()

    def at(self, u):
        s = (u % 1.0) * self.tot
        i = int(np.searchsorted(self.cum, s) - 1)
        i = max(0, min(i, len(self.pts) - 2))
        w = (s - self.cum[i]) / max(self.cum[i + 1] - self.cum[i], 1e-9)
        return self.pts[i] * (1 - w) + self.pts[i + 1] * w

    def _place(self):
        for u, d in zip(self.u, self.dots):
            q = self.at(u)
            d.move_to(self.f.P(q[0], q[1]))
            d.set_width(0.16)

    def _upd(self, m, dt):
        if dt > 0:
            self.u = self.u + self.sigma * np.sqrt(min(dt, 0.1)) * self.rng.normal(0, 1, self.n)
        self._place()


class Emit(VGroup):
    """A cell releasing dots outward: dot i leaves the outline at angle th_i, travels outward, fades, and repeats."""

    def __init__(self, f, n, seed, period=2.4, reach=1.5, r=0.09):
        super().__init__()
        rng = np.random.default_rng(seed)
        self.f, self.n, self.T, self.L, self.t = f, n, period, reach, 0.0
        self.th = np.where(rng.random(n) < 0.5, rng.uniform(-0.6, 0.6, n), np.pi + rng.uniform(-0.6, 0.6, n))
        self.ph = np.linspace(0, period, n, endpoint=False)
        self.dots = [Dot(radius=r, color=WHITE_, stroke_width=0) for _ in range(n)]
        self.add(*self.dots)
        self.add_updater(self._upd)
        self._place()

    def _place(self):
        for i, d in enumerate(self.dots):
            age = ((self.t + self.ph[i]) % self.T) / self.T
            c, s_ = np.cos(self.th[i]), np.sin(self.th[i])
            q = np.array([4.1 * c + age * self.L * c, 2.1 * s_ + age * self.L * s_])
            d.move_to(self.f.P(q[0], q[1]))
            d.set_fill(WHITE_, opacity=1 - age)
            d.set_width(0.18)

    def _upd(self, m, dt):
        self.t += min(dt, 0.1)
        self._place()


class S17Close(Sc):
    def construct(self):
        badge = Badge(3)
        het, _, _, _, _ = build_fluor_heterokaryon(
            [3.5, -0.4, 0.0], sc=0.58,
            left_state="green", right_state="green",
            left_ring=True, right_ring=False,
            edge=CYAN, sw=4.0, fo=0.14, seed=42,
            with_gold=True, gold_n=8, gold_seed=7, gold_drift=True,
        )
        self.add(het, badge)
        lad = HopLadder([dict(level=l) for l in LEV], here=3, x=-5.75, y_bottom=-2.6, spacing=1.45, text_w=5.4,
                        hex_h=0.9, title_size=24, note_size=22)
        titles = ["Two cells merge into one", "Two nuclei share one cytoplasm", "S-phase cytoplasm starts copying",
                  "Same-phase fusions test fusion itself"]
        t0 = lad.fill(0, titles[0])
        words = VGroup(lad.levels, lad.deeper, lad.simpler)
        lad.remove(lad.levels, lad.deeper, lad.simpler)
        self.at("cellfusion")
        self.play(FadeOut(badge), GrowFromPoint(lad, np.array([-5.9, 1.9, 0.0])), run_time=0.5)
        self.play(FadeIn(words), FadeIn(t0, shift=RIGHT * 0.2), run_time=0.4)
        for i, cue in ((1, "two"), (2, "to"), (3, "what")):
            self.at(cue)
            self.play(FadeIn(lad.fill(i, titles[i]), shift=RIGHT * 0.2), run_time=0.45)
        self.finish()


class S18End(EndCard):
    LINE = "Cell fusion merges two cells to show what one cell's contents can change in another."
