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
CH_X = (0.5, 1.75, 3.0)     # the three header chips after the strip is compacted
CH_Y = 3.0


def header_chips(lit=None):
    cs = VGroup(*[boxed_label(t, TEXT, size=26, box=(1.0, 0.52), fill_opacity=0.0) for t in ("G1", "S", "G2")])
    for c, x in zip(cs, CH_X):
        c.move_to([x, CH_Y, 0])
    cs.set_z_index(20)
    return cs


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


class S06HsUses(Sc):
    def construct(self):
        sp = Spine(mg=1.0, lines=1.0)
        sp.L.ring.set_value(1.0)
        badge = Badge(1)
        self.add(*sp.mobs(), badge)
        self.play(*sp.duo.go(x=-4.85, y=-0.5, sc=0.3), run_time=0.45)
        LX = 2.3
        # row 1: a cell pinching into two (neck angle computed from pi/2 down to 0)
        self.at("cell biologists")
        pc = Duo(x=0.0, y=1.8, sc=0.4)
        pc.na.set_value(np.pi / 2)
        l1 = T("cell biologist", 32, TEXT).move_to([LX, 1.8, 0], aligned_edge=LEFT)
        self.add(*pc.mobs())
        self.play(FadeIn(l1, shift=LEFT * 0.15), run_time=0.4)
        self.play(pc.na.animate.set_value(0.0), run_time=1.5, rate_func=smooth)
        self.play(pc.gap.animate.set_value(0.5), run_time=0.5)
        # row 2: tumour dish, normal dish, fused cell between
        self.at("cancer biologists")
        dish1 = Circle(radius=0.78, color=TEXT, stroke_width=3).move_to([-2.4, -0.4, 0])
        dish2 = Circle(radius=0.78, color=TEXT, stroke_width=3).move_to([0.7, -0.4, 0])
        rng = np.random.default_rng(5)
        cells = VGroup()
        for dsh in (dish1, dish2):
            for _ in range(5):
                a = rng.uniform(0, 2 * np.pi)
                rr = rng.uniform(0.0, 0.42)
                cells.add(Circle(radius=0.13, color=CYAN, stroke_width=3).move_to(dsh.get_center() + [rr * np.cos(a), rr * np.sin(a), 0]))
        tum = T("tumor", 30, TEXT).move_to([-2.4, 0.72, 0])
        nor = T("normal", 30, TEXT).move_to([0.7, 0.72, 0])
        l2 = T("cancer biologist", 32, TEXT).move_to([LX, -0.4, 0], aligned_edge=LEFT)
        self.play(FadeIn(l2, shift=LEFT * 0.15), FadeIn(VGroup(dish1, dish2, cells), scale=0.7), run_time=0.6)
        self.at("tumor and normal")
        self.play(FadeIn(tum), FadeIn(nor), run_time=0.4)
        fc = Duo(x=-0.85, y=-0.4, sc=0.13, mg=0.0)
        self.add(*fc.mobs())
        self.play(fc.mg.animate.set_value(1.0), run_time=1.4, rate_func=linear)
        # row 3: chromosome pair with one band
        self.at("geneticists")
        c1 = RoundedRectangle(corner_radius=0.22, width=0.55, height=1.7, color=TEXT, stroke_width=4).move_to([-1.6, -2.55, 0])
        c2 = RoundedRectangle(corner_radius=0.22, width=0.55, height=1.7, color=TEXT, stroke_width=4).move_to([-0.6, -2.55, 0])
        l3 = T("geneticist", 32, TEXT).move_to([LX, -2.55, 0], aligned_edge=LEFT)
        self.play(FadeIn(VGroup(c1, c2), scale=0.7), FadeIn(l3, shift=LEFT * 0.15), run_time=0.6)
        self.at("map genes")
        band2 = Rectangle(width=0.55, height=0.32, color=MAGENTA, stroke_width=0, fill_color=MAGENTA, fill_opacity=1).move_to([-1.6, -2.35, 0])
        self.play(GrowFromCenter(band2), run_time=0.8)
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
        badge = Badge(2)
        xs, boxes, arrows, ns, tags = strip_state_end()
        self.add(badge, *boxes, *arrows, *[n.mob() for n in ns], *tags)
        sp = Spine(mg=0.0, vis=0.0, lines=1.0)
        sp.L.dup.set_value(0.5)
        sp.L.ring.set_value(1.0)
        gold = sp.specks(12, GOLD, 7, init=lambda p: p[0] < -0.6, ymin=-1.0, ymax=1.0, sigma=0.5, vis=1.0)
        gold.advance(2.0)
        self.add(*sp.mobs())
        chips = header_chips()
        self.play(sp.duo.vis.animate.set_value(1), *[ReplacementTransform(b, c) for b, c in zip(boxes, chips)],
                  *[FadeOut(a) for a in arrows], *[FadeOut(t) for t in tags],
                  *[n.vis.animate.set_value(0) for n in ns], run_time=0.9)
        tg = [ftag(sp.duo, "S", -sp.d, -1.35, 32), ftag(sp.duo, "G1", sp.d, -1.35, 32)]
        self.play(*[FadeIn(t, shift=UP * 0.1) for t in tg], run_time=0.4)
        self.at("fused cells")
        orng = Specks(sp.duo, 8, ORANGE, 11, region=None, r=0.13, sigma=0.3, par=sp.duo)
        for i in range(8):
            orng.p[i] = np.array([(i % 4 - 1.5) * 0.25, 2.5 if i < 4 else -2.5])
        orng.set_goal_point(0.0, 0.0, 0.0)
        orng.goal[:, 1] = np.linspace(-0.6, 0.6, 8)
        orng.pull = 1.2
        self.add(orng)
        self.play(sp.duo.mg.animate.set_value(1.0), run_time=1.5, rate_func=linear)
        self.play(orng.vis.animate.set_value(0), run_time=0.4)
        self.at("a tagged dna building block")
        rain = sp.specks(16, GREEN, 21, ymin=-1.05, ymax=1.5, sigma=0.4)
        rain.region = lambda p: sp.duo.inside(p, 0.15) and -1.05 <= p[1] <= 1.5 or (1.4 < p[1] < 2.9 and abs(p[0]) < 2.4)
        for i in range(16):
            rain.p[i] = np.array([rain.rng.uniform(-2.3, 2.3), 2.3 + rain.rng.uniform(0, 0.4)])
        rain.start = rain.t + np.linspace(0, 1.6, 16)
        rain.drift = np.array([0.0, -0.8])
        self.add(rain)
        tl = T("tag", 34, GREEN).move_to([3.3, 2.3, 0])
        self.play(FadeIn(tl, shift=DOWN * 0.1), run_time=0.4)
        self.at("any nucleus copying dna")
        rain.drift = np.zeros(2)
        self.play(*[FadeOut(t) for t in tg], FadeOut(tl), run_time=0.3)
        ov = Rectangle(width=14.0, height=6.15, fill_color=BG, fill_opacity=0.92, stroke_width=0).move_to([0, -0.4, 0])
        ov.layout_ok = True
        k1 = Solo(-3.0, -0.35, R=1.75)
        k2 = Solo(3.0, -0.35, R=1.75)
        ks = Nuc(k1, 0, 0, r=0.62, lines=1.0, dup=0.5)
        kg = Nuc(k2, 0, 0, r=0.62, lines=1.0)
        sS = Specks(k1, 12, GREEN, 31, region=k1.inside, r=0.13, sigma=0.45)
        sG = Specks(k2, 12, GREEN, 32, region=k2.inside, r=0.13, sigma=0.45)
        sS.excl = []
        sG.excl = [(0.0, 0.0, 0.78)]
        for s_ in (sS, sG):
            s_.place(lambda p, s_=s_: np.hypot(*p) > 0.9)
        sS.sinks = [(0.0, 0.0, 0.7)]
        ks.fillfn = lambda: sS.frac()
        tS = T("S", 34, TEXT).move_to([-3.0, 1.75, 0])
        tG = T("G1", 34, TEXT).move_to([3.0, 1.75, 0])
        self.add(ov)
        self.add(*k1.mobs(), *k2.mobs(), ks.mob(), kg.mob(), sS, sG, tS, tG)
        ov.set_opacity(0)
        self.play(ov.animate.set_fill(BG, 0.92), FadeIn(VGroup(tS, tG)), run_time=0.5)
        self.at("copying dna")
        sS.set_goal_point(0.0, 0.0, 0.2)
        sS.pull = 1.1
        sS.start = sS.t + np.linspace(0, 1.4, 12)
        sG.drift = np.array([0.7, 0.0])
        self.at("takes it in")
        self.wait(1.0)
        self.play(FadeOut(VGroup(ov, tS, tG)), run_time=0.5)
        self.remove(*k1.mobs(), *k2.mobs(), ks.mob(), kg.mob(), sS, sG)
        self.finish()


def s09_world(animated=True, advance=0.0):
    sp = Spine(mg=1.0, lines=1.0)
    sp.L.ring.set_value(1.0)
    sp.L.fill.set_value(1.0)
    sp.L.dup.set_value(0.5)
    gold = sp.specks(12, GOLD, 7, init=lambda p: True, ymin=-0.95, ymax=1.0, sigma=0.5)
    green = sp.specks(14, GREEN, 21, init=lambda p: True, ymin=-1.05, ymax=1.5, sigma=0.45)
    if advance:
        gold.advance(advance)
        green.advance(advance)
    return sp, gold, green


class S09ColPredict(Sc):
    def construct(self):
        badge = Badge(2)
        sp, gold, green = s09_world()
        chips = header_chips()
        tg = [ftag(sp.duo, "S", -sp.d, -1.35, 32), ftag(sp.duo, "G1", sp.d, -1.35, 32)]
        self.add(badge, chips, *sp.mobs(), *tg)
        self.at("does the g1 nucleus")
        ptr = Arrow(sp.duo.P(sp.d, 2.6), sp.duo.P(sp.d, 1.05), buff=0, color=TEXT, stroke_width=7,
                    max_tip_length_to_length_ratio=0.4)
        ptr.shift(UP * 0.7)
        self.add(ptr)
        self.play(ptr.animate.shift(DOWN * 0.7), run_time=0.6, rate_func=rush_from)
        q = question_card(question_text(), **CARD)
        self.play(FadeIn(q.question), run_time=0.6)
        self.finish()


class S10Pause(PredictPause):
    QUESTION = question_text()
    CARD = CARD
    RING_AT = (5.75, -3.0, 0)
    SECONDS = 4.5

    def backdrop(self):
        sp, gold, green = s09_world(advance=3.0)
        chips = header_chips()
        tg = [ftag(sp.duo, "S", -sp.d, -1.35, 32), ftag(sp.duo, "G1", sp.d, -1.35, 32)]
        ptr = Arrow(sp.duo.P(sp.d, 2.6), sp.duo.P(sp.d, 1.05), buff=0, color=TEXT, stroke_width=7,
                    max_tip_length_to_length_ratio=0.4)
        return VGroup(Badge(2), chips, sp.snap(), *tg, ptr)


class S11ColAnswer(Sc):
    def construct(self):
        badge = Badge(2)
        sp, gold, green = s09_world(advance=3.0)
        chips = header_chips()
        tg = [ftag(sp.duo, "S", -sp.d, -1.35, 32), ftag(sp.duo, "G1", sp.d, -1.35, 32)]
        ptr = Arrow(sp.duo.P(sp.d, 2.6), sp.duo.P(sp.d, 1.05), buff=0, color=TEXT, stroke_width=7,
                    max_tip_length_to_length_ratio=0.4)
        self.add(badge, chips, *sp.mobs(), *tg, ptr)
        green.excl = sp.excl(which="L")
        sp.R.fillfn = lambda: green.frac()
        self.at("both nuclei took in the tag")
        green.sinks = [(sp.d, 0.0, 0.82)]
        green.set_goal_point(sp.d, 0.0, 0.2)
        green.pull = 0.9
        green.start = green.t + np.linspace(0, 1.2, green.n)
        self.play(FadeOut(ptr), *sp.duo.go(x=-1.0, sc=0.85), run_time=1.2)
        self.at("on its own")
        un = Solo(4.75, -0.7, R=1.1)
        un_n = Nuc(un, 0, 0, r=0.42, lines=1.0)
        clock_c = np.array([4.75, 1.45, 0.0])
        ct = ValueTracker(0.0)
        face = Circle(radius=0.42, color=TEXT, stroke_width=4).move_to(clock_c)
        hand = always_redraw(lambda: Line(clock_c, clock_c + 0.34 * np.array([np.sin(ct.get_value()), np.cos(ct.get_value()), 0]),
                                          color=TEXT, stroke_width=5))
        own = T("on its own", 30, TEXT).move_to([4.75, -2.3, 0])
        un_n.par = un
        un.vis.set_value(0)
        self.add(*un.mobs(), un_n.mob())
        self.play(un.vis.animate.set_value(1), FadeIn(face), FadeIn(own), run_time=0.6)
        self.add(hand)
        self.at("the g1 nucleus would still be waiting")
        self.play(ct.animate.set_value(2 * np.pi), run_time=2.6, rate_func=linear)
        self.at("s phase cytoplasm")
        gold.set_goal_ring(sp.d, 0.0, 0.95, 1.2)
        gold.pull = 0.5
        gold.excl = sp.excl()
        self.at("start copying signal")
        S_chip = chips[1]
        tgt = sp.duo.P(sp.d, 0.95)
        arr = Arrow(S_chip.get_bottom() + DOWN * 0.08, tgt + UP * 0.2, buff=0, color=GOLD, stroke_width=6)
        lab = T("start-copying signal (schematic)", 30, GOLD).move_to([-1.0, -2.95, 0])
        self.play(gold.pulse.animate.set_value(1), Create(arr), FadeIn(lab, shift=UP * 0.1), run_time=0.9)
        gold.pulse.set_value(0)
        self.finish()


class S12ColG2(Sc):
    def construct(self):
        badge = Badge(2)
        sp1, gold1, green1 = s09_world(advance=3.0)
        sp1.R.fill.set_value(1.0)
        for s_ in (gold1, green1):
            s_.excl = sp1.excl()
        sp1.duo.x.set_value(-1.0)
        sp1.duo.s.set_value(0.85)
        green1.vis.set_value(0)
        chips = header_chips()
        self.add(badge, chips, *sp1.mobs())
        # second cell
        sp2 = Spine(x=2.1, mg=1.0, sc=0.8, vis=0.0, lines=1.0)
        sp2.L.ring.set_value(1.0)
        sp2.L.fill.set_value(1.0)
        sp2.L.dup.set_value(0.5)
        sp2.R.dup.set_value(1.0)
        gold = sp2.specks(9, GOLD, 41, init=lambda p: True, ymin=-1.0, ymax=0.5, sigma=0.45, vis=0.0)
        green = sp2.specks(12, GREEN, 42, init=lambda p: True, ymin=-1.0, ymax=0.5, sigma=0.45, vis=0.0)
        for s_ in (gold, green):
            s_.excl = sp2.excl(which="R")
            s_.set_goal_ring(sp2.d, 0.0, 0.95, 1.25)
            s_.pull = 0.6
            s_.advance(2.0)
        self.add(*sp2.mobs())
        self.play(*sp1.duo.go(x=-4.85, y=-0.4, sc=0.3), *sp2.duo.go(sc=1.0),
                  sp2.duo.vis.animate.set_value(1), gold.vis.animate.set_value(1), green.vis.animate.set_value(1),
                  run_time=1.2)
        tg2 = [ftag(sp2.duo, "S", -sp2.d, -1.35, 32), ftag(sp2.duo, "G2", sp2.d, -1.35, 32)]
        self.play(*[FadeIn(t, shift=UP * 0.1) for t in tg2], run_time=0.4)
        self.at("did not copy again")
        for s_ in (gold, green):
            s_.goal = None
            s_.pull = 0.0
            s_.drift = np.array([1.4, 0.0])
        self.at("under these conditions")
        for s_ in (gold, green):
            s_.drift = np.zeros(2)
            s_.set_goal_ring(sp2.d, 0.0, 1.0, 1.9)
            s_.pull = 0.3
        uc = T("under these conditions", 32, TEXT).move_to([2.1, -3.05, 0])
        self.play(FadeIn(uc, shift=UP * 0.1), run_time=0.5)
        self.at("already copied")
        ac = ftag(sp2.duo, "already copied", sp2.d, 1.42, 28)
        self.play(chips[2][0].animate.scale(1.25), FadeIn(ac, shift=UP * 0.1), run_time=0.35)
        self.play(chips[2][0].animate.scale(0.8), run_time=0.3)
        self.at("ready to respond")
        nr = ftag(sp2.duo, "not ready", sp2.d, 0.88, 28)
        self.play(FadeIn(nr, shift=UP * 0.1), run_time=0.5)
        self.finish()


def control_panel(x, sc, red=False, seed=51, n=12):
    sp = Spine(x=x, y=-0.5, sc=sc, mg=1.0, lines=1.0, edge=RED if red else CYAN, dashed=red)
    green = sp.specks(n, GREEN, seed, init=lambda p: True, ymin=-1.05, ymax=1.3, sigma=0.5)
    return sp, green


class S13GradG1g1(Sc):
    def construct(self):
        badge = Badge(2)
        sp1, gold1, green1 = s09_world(advance=3.0)
        sp1.duo.x.set_value(-1.0)
        sp1.duo.s.set_value(0.85)
        chips = header_chips()
        self.add(badge, chips, *sp1.mobs())
        sp, green = control_panel(0.0, 1.0)
        sp.duo.vis.set_value(0.0)
        green.advance(2.0)
        orng = Specks(sp.duo, 8, ORANGE, 11, region=None, r=0.13, sigma=0.3, par=sp.duo)
        for i in range(8):
            orng.p[i] = np.array([(i % 4 - 1.5) * 0.15, 0.7 - 1.4 * (i % 2) * 0.5 + 0.1 * i])
        orng.p[:, 0] = np.linspace(-0.4, 0.4, 8)
        orng.p[:, 1] = np.linspace(-0.8, 0.8, 8)
        orng.sigma = 0.3
        orng.goal = orng.p.copy()
        orng.pull = 0.8
        self.add(*sp.mobs(), orng)
        self.at("what could fool")
        badge.hop(self, 3, extra=[FadeOut(chips), sp1.duo.vis.animate.set_value(0), gold1.vis.animate.set_value(0),
                                  green1.vis.animate.set_value(0), sp1.L.vis.animate.set_value(0),
                                  sp1.R.vis.animate.set_value(0)], run=0.7)
        self.remove(*sp1.mobs())
        tg = [ftag(sp.duo, "G1", -sp.d, -1.35, 32), ftag(sp.duo, "G1", sp.d, -1.35, 32)]
        self.play(sp.duo.vis.animate.set_value(1), run_time=0.7)
        self.play(*[FadeIn(t, shift=UP * 0.1) for t in tg], run_time=0.3)
        self.at("fusion itself might")
        self.play(orng.vis.animate.set_value(0), run_time=1.4)
        self.at("so fuse g1 with g1")
        self.at("neither nucleus should start early")
        exp = ftag(sp.duo, "expected", 0, 2.55, 34, TEXT)
        green.drift = np.array([1.3, 0.0])
        self.play(FadeIn(exp, shift=DOWN * 0.1), run_time=0.5)
        self.wait(1.0)
        green.drift = np.zeros(2)
        self.at("if they do")
        ck = check_mark(np.array([0.0, 0.0, 0.0]))
        # panel 1 moves left and shrinks; the red panel builds on the right
        sp2, green2 = control_panel(3.2, 0.66, red=True, seed=52)
        sp2.duo.vis.set_value(0.0)
        green2.excl = sp2.excl()
        green2.drift = np.zeros(2)
        green2.advance(1.0)
        self.add(*sp2.mobs())
        exp.clear_updaters()
        self.play(*sp.duo.go(x=-3.2, y=-0.5, sc=0.66), exp.animate.move_to([-3.2, 1.5, 0]),
                  sp2.duo.vis.animate.set_value(1), run_time=0.9)
        exp.add_updater(lambda m: m.move_to([-3.2, 1.5, 0]))
        ck.move_to([-1.55, 1.5, 0])
        self.play(Create(ck), run_time=0.4)
        tg2 = [ftag(sp2.duo, "G1", -sp2.d, -1.35, 32), ftag(sp2.duo, "G1", sp2.d, -1.35, 32)]
        self.add(*tg2)
        green2.sinks = [(-sp2.d, 0.0, 0.82), (sp2.d, 0.0, 0.82)]
        green2.excl = []
        green2.start = green2.t + np.linspace(0, 0.8, 12)
        green2.goal = np.array([[(-sp2.d if i % 2 == 0 else sp2.d), 0.0] for i in range(12)])
        green2.pull = 1.6
        sp2.L.fillfn = lambda: green2.frac_of(0, 6)
        sp2.R.fillfn = lambda: green2.frac_of(1, 6)
        self.at("fusion itself started it")
        fe = ftag(sp2.duo, "fusion effect", 0, 2.55, 34, RED)
        self.play(FadeIn(fe, shift=DOWN * 0.1), run_time=0.5)
        self.finish()


class S14GradSs(Sc):
    def construct(self):
        badge = Badge(3)
        spA, greenA = control_panel(-3.2, 0.66, seed=61)
        goldA = spA.specks(8, GOLD, 62, init=lambda p: True, ymin=-1.0, ymax=1.0, sigma=0.45)
        spA.L.lines.set_value(0)
        spA.R.lines.set_value(0)
        spB, greenB = control_panel(-3.2, 0.66, red=True, seed=63)
        goldB = spB.specks(8, GOLD, 64, init=lambda p: True, ymin=-1.0, ymax=1.0, sigma=0.45)
        spB.duo.vis.set_value(0.0)
        spB.L.lines.set_value(0)
        spB.R.lines.set_value(0)
        greenB.excl = spB.excl()
        greenB.drift = np.array([1.2, 0.0])
        greenB.advance(1.0)
        greenA.excl = []
        greenA.sinks = [(-spA.d, 0.0, 0.82), (spA.d, 0.0, 0.82)]
        greenA.goal = np.array([[(-spA.d if i % 2 == 0 else spA.d), 0.0] for i in range(12)])
        greenA.pull = 0.0
        spA.L.fillfn = lambda: greenA.frac_of(0, 6)
        spA.R.fillfn = lambda: greenA.frac_of(1, 6)
        tgA = [ftag(spA.duo, "S", -spA.d, -1.35, 32), ftag(spA.duo, "S", spA.d, -1.35, 32)]
        self.add(badge, *spA.mobs(), *tgA)
        self.add(*spB.mobs())
        self.at("both should keep copying")
        greenA.pull = 1.6
        greenA.start = greenA.t + np.linspace(0, 0.8, 12)
        self.wait(1.1)
        ck = check_mark(np.array([-3.2, 1.45, 0.0]))
        self.play(Create(ck), run_time=0.4)
        self.at("is blocking it")
        blk = T("fusion blocks copying", 30, RED).move_to([-3.2, -2.55, 0])
        # swap panel A for the red dashed version
        self.play(FadeOut(VGroup(ck)), spA.duo.vis.animate.set_value(0), spA.L.vis.animate.set_value(0),
                  spA.R.vis.animate.set_value(0), goldA.vis.animate.set_value(0), greenA.vis.animate.set_value(0),
                  spB.duo.vis.animate.set_value(1), run_time=0.6)
        self.remove(*spA.mobs())
        self.play(FadeIn(blk, shift=UP * 0.1), run_time=0.5)
        self.at("unfused neighbors")
        greenB.drift = np.zeros(2)
        slide = RoundedRectangle(corner_radius=0.16, width=5.6, height=2.9, color=TEXT, stroke_width=3).move_to([3.45, -0.45, 0])
        un = T("unfused neighbors", 32, TEXT).move_to([3.45, 1.4, 0])
        cx = (1.75, 3.45, 5.15)
        cells = []
        for x, nm in zip(cx, ("G1", "S", "G2")):
            c = Solo(x, -0.1, R=0.78, vis=0.0)
            n = Nuc(c, 0, 0, par=c, r=0.3, lines=1.0, dup=(1.0 if nm == "G2" else 0.0), fill=(1.0 if nm == "S" else 0.0))
            cells.append((c, n))
        goldC = Specks(cells[1][0], 5, GOLD, 71, region=lambda p: cells[1][0].inside(p, 0.12), r=0.09, sigma=0.35,
                       par=cells[1][0])
        goldC.excl = [(0.0, 0.0, 0.4)]
        goldC.place(lambda p: True)
        for c, n in cells:
            self.add(*c.mobs(), n.mob())
        self.add(goldC)
        for k, ((c, n), nm, x) in enumerate(zip(cells, ("G1", "S", "G2"), cx)):
            tg = T(nm, 30, TEXT).move_to([x, -1.3, 0])
            extra = [FadeIn(slide), FadeIn(un, shift=DOWN * 0.1)] if k == 0 else []
            self.play(c.vis.animate.set_value(1), FadeIn(tg, shift=UP * 0.1), *extra, run_time=0.5)
        self.at("normal timing")
        self.finish()


class S15GradLimit(Sc):
    def construct(self):
        badge = Badge(3)
        sc = 0.5
        A = Spine(x=-3.3, y=0.55, sc=sc, mg=1.0, vis=0.0, lines=1.0)
        A.L.ring.set_value(1.0)
        B = Spine(x=3.3, y=0.55, sc=sc, mg=0.0, vis=0.0, lines=1.0)
        C = Spine(x=0.0, y=-2.1, sc=sc, mg=1.0, vis=0.0, lines=1.0)
        self.add(badge, *A.mobs(), *B.mobs(), *C.mobs())
        self.at("score only cells")
        self.play(*[s_.duo.vis.animate.set_value(1) for s_ in (A, B, C)], run_time=0.9)
        self.at("a dyed and an undyed nucleus")
        self.play(A.duo.glow.animate.set_value(1), run_time=0.5)
        self.at("in one membrane")
        ck = check_mark(np.array([-3.3, -0.95, 0.0]))
        self.play(Create(ck), run_time=0.4)
        self.at("proof the partners fused")
        t1 = T("not fused", 30, TEXT).move_to([3.3, -0.95, 0])
        t2 = T("partner unknown", 30, TEXT).move_to([4.3, -2.1, 0])
        self.play(FadeIn(t1, shift=UP * 0.1), FadeIn(t2, shift=UP * 0.1), run_time=0.5)
        # zoom on a G1 + S fused cell
        Z = Spine(x=-1.8, y=-0.5, sc=0.78, mg=1.0, vis=0.0, lines=1.0)
        Z.L.ring.set_value(1.0)
        Z.L.fill.set_value(1.0)
        Z.L.dup.set_value(0.5)
        zg = Z.specks(12, GOLD, 81, init=lambda p: True, ymin=-1.0, ymax=1.0, sigma=0.5, vis=0.0)
        zg.advance(1.0)
        self.add(*Z.mobs())
        self.wait(0.4)
        self.play(*[s_.duo.vis.animate.set_value(0) for s_ in (A, B, C)], *[s_.L.vis.animate.set_value(0) for s_ in (A, B, C)],
                  *[s_.R.vis.animate.set_value(0) for s_ in (A, B, C)], FadeOut(VGroup(ck, t1, t2)),
                  Z.duo.vis.animate.set_value(1), zg.vis.animate.set_value(1), run_time=0.8)
        self.remove(*A.mobs(), *B.mobs(), *C.mobs())
        self.at("a signal exists")
        self.play(zg.blur.animate.set_value(1.0), run_time=1.2)
        sg = T("signal", 36, GOLD).move_to([-1.8, 2.15, 0])
        self.play(FadeIn(sg, shift=DOWN * 0.1), run_time=0.4)
        self.at("not which molecule")
        box = DashedVMobject(Rectangle(width=2.5, height=2.5, color=TEXT, stroke_width=4), num_dashes=40).move_to([4.5, -0.5, 0])
        ml = T("molecule?", 34, TEXT).move_to([4.5, 1.2, 0])
        self.play(Create(box), FadeIn(ml, shift=DOWN * 0.1), run_time=0.8)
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


class S16GradEnabled(Sc):
    def construct(self):
        badge = Badge(3)
        sp = Spine(mg=1.0, lines=1.0)
        sp.L.ring.set_value(1.0)
        sp.L.fill.set_value(1.0)
        sp.L.dup.set_value(0.5)
        sp.R.fill.set_value(1.0)
        sp.duo.x.set_value(-4.85)
        sp.duo.y.set_value(-0.4)
        sp.duo.s.set_value(0.32)
        self.add(badge, *sp.mobs())
        self.at("helped show")
        # row 1: membrane proteins drift
        f1 = Duo(x=-1.3, y=2.0, sc=0.36, mg=1.0, vis=0.0)
        rim = Rim(f1, 16, 91)
        l1 = T("membrane proteins drift", 28, TEXT).move_to([1.2, 2.0, 0], aligned_edge=LEFT)
        self.add(*f1.mobs())
        self.play(f1.vis.animate.set_value(1), FadeIn(l1, shift=LEFT * 0.15), run_time=0.5)
        self.add(rim)
        # row 2: cycle wheel with a spark
        self.at("find cell cycle signals")
        cc = np.array([-1.3, -0.1, 0.0])
        arcs = VGroup()
        for k, (nm, a0) in enumerate((("G1", 90), ("S", -30), ("G2", 210))):
            ar = Arc(radius=0.55, start_angle=np.radians(a0 - 5), angle=-np.radians(110), arc_center=cc, stroke_color=TEXT, stroke_width=6)
            arcs.add(ar)
        wl = VGroup()
        for nm, ang in (("G1", 35), ("S", -85), ("G2", 155)):
            wl.add(T(nm, 28, TEXT).move_to(cc + 1.05 * np.array([np.cos(np.radians(ang)), np.sin(np.radians(ang)), 0])))
        th = ValueTracker(0.0)
        th.add_updater(lambda m, dt: m.increment_value(2.3 * dt))
        self.add(th)
        spark = always_redraw(lambda: Dot(cc + 0.55 * np.array([np.cos(np.pi / 2 - th.get_value()), np.sin(np.pi / 2 - th.get_value()), 0]),
                                          radius=0.12, color=GOLD))
        l2 = T("cell-cycle signals", 28, TEXT).move_to([1.2, -0.1, 0], aligned_edge=LEFT)
        self.add(spark)
        self.play(FadeIn(VGroup(arcs, wl), scale=0.7), FadeIn(l2, shift=LEFT * 0.15), run_time=0.5)
        self.wait(0.8)
        # row 3: hybrid cell releasing antibodies
        self.at("and make antibody")
        f3 = Duo(x=-1.3, y=-2.3, sc=0.36, mg=1.0, vis=0.0)
        wd = Emit(f3, 10, 95)
        l3 = T("antibody-producing hybrid cells", 28, TEXT).move_to([1.2, -2.3, 0], aligned_edge=LEFT)
        self.add(*f3.mobs(), wd)
        self.play(f3.vis.animate.set_value(1), FadeIn(l3, shift=LEFT * 0.15), run_time=0.5)
        self.finish()


class S17Close(Sc):
    def construct(self):
        badge = Badge(3)
        sp = Spine(x=3.5, y=-0.4, sc=0.55, mg=1.0, lines=1.0)
        sp.L.ring.set_value(1.0)
        sp.L.fill.set_value(1.0)
        sp.L.dup.set_value(0.5)
        sp.R.fill.set_value(1.0)
        gold = sp.specks(8, GOLD, 7, init=lambda p: True, ymin=-1.0, ymax=1.0, sigma=0.5)
        gold.advance(2.0)
        self.add(*sp.mobs(), badge)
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
