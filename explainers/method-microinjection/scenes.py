"""Microinjection: One Molecule, One Cell  (ladder film: Grade 7 -> High school -> College -> Graduate)

COLOUR MAP (one colour per concept, kept in every scene)
  CYAN    cell membrane outline            pale TEAL (CYTO)  cytoplasm        PURPLE  nucleus / chromosomes
  ORANGE  the injected protein (Rho)       SKY (blue)        Rac               PINK    RNA strands
  GREY    other / inactive proteins        TAN               antibody (Y)      YELLOW  dye / lineage tint / marker dye
  GREEN   stained actin (only after the stain)             RED   problem / stress / flood warning
  GLASS   pale white needle outline        BROWN             the hair (comparison bar)
  GOLD    level badge and ladder only      TEXT / white      labels, signal dots, '?' chips

THE ONE PICTURE: one living cell (cyan skin, teal inside, purple nucleus) and the glass needle that goes into it.
Scenes zoom in on its edge, put four things into it, then flatten it into a cultured cell and test it.

WHAT CHANGES, scene by scene (and what it is computed from)
 s00 hook      ~70 grey dots of varied shapes random-walk inside the cell (seeded OU walk); one turns ORANGE, the rest dim.
 s02 g7_shot   syringe slides and morphs into the thin glass needle; hair bar vs tip; needle advances; ORANGE puff of
               dots diffuses (random walk confined to the cell); needle withdraws, objective lens appears.
 s03 membrane  the whole cell zooms (x6, exact ellipse) to its edge; sheen runs along it once; proteins and RNA
               random-walk down, hit the membrane (reflecting wall) and bounce back; nothing crosses.
 s04 inject    needle driven by one tracker (advance); membrane dimples by that advance, snaps round the glass, a gap opens
               on withdrawal and closes; puffed dots diffuse; zoom back out to the whole cell.
 s05 cargo     four needles step in one at a time: dots walk to a switch that flips; a Y clamps a grey dot that dims;
               RNA strands each followed by a new dot; dye dots diffuse while the cell fill turns yellow.
 s06 uses      three small objects pop in per clause: embryo ball whose yellow lineage grows, nerve cell with needle,
               dividing cell whose chromosome sets move apart.
 s07 actin     the round cell spreads into a flat cultured cell (shape tracker); actin rim and threads grow; clock hands
               run for 'later'; green stain dots bind to the threads and the threads glow.
 s08 setup     stained cell un-stains to a faint rim; it becomes two identical starved cells; switches appear; a needle
               puffs ORANGE dots into the left cell, then a needle puffs SKY dots into the right cell.
 s09 predict   '=' between cells and needles, labels pulse once, question card; dots keep diffusing.
 s10 pause     same picture held, question on screen, ring runs.
 s11 answer    stain dots wash and bind; cables grow straight across the Rho cell; frilled band grows on the Rac cell;
               '=' marks, dots pulse, arrows 'Rho -> cables', 'Rac -> ruffles'.
 s12 controls  Rho cell turns into the first of a row; a bare needle pokes a plain cell and 'stress?' flickers; liquid-only,
               inactive-Rho and neighbour cells are built; their rims stain faint green and '=' appears.
 s13 dye       liquid-only cell sprouts cables (failure case) and reverts; needles tint yellow, three cells glow yellow,
               check marks appear over the three injected cells only.
 s14 flood     dots pour from the needle (count tracker), the gauge bar is computed from the dot count and shoots past 'normal';
               red '?' over the cables.
 s15 block     blocking-Rac dots injected into the right cell; white signal dots arrive at both; stain reveals a ruffled
               edge on the left and a smooth edge on the right; highlight runs along the smooth edge.
 s16 enabled   three objects pop in: dot passes the nuclear pore; oocyte nucleus breaks into chromosomes;
               chromosomes align at a checkpoint gate.
 s17 close     needle withdraws from the opening cell with its one ORANGE dot; the corner badge grows into the full hop
               ladder; each rung line is written on its cue.
Level badge: one helper, level_badge(i); Hex hops on the first words of s03, s07, s12.
"""
from bp_parts import *
from bp_ladder import HopLadder
import numpy as np

# ------------------------------------------------------------------ colours
CYAN = "#19E3F5"
CYTO = "#7FD6CC"
PURPLE = "#9B6BD6"
ORANGE = "#FF9F1C"
PINK = "#FF7EB6"
TAN = "#D2B48C"
SKY = "#4D8DFF"
GREEN = "#6EEB83"
BROWN = "#A9713A"
GLASS = "#E6F0F7"
DOTGREY = "#8B93A1"
WHITE_ = "#FFFFFF"
LEVELS = ["Grade 7", "High school", "College", "Graduate"]


def P3(p):
    return np.array([float(p[0]), float(p[1]), 0.0])


def uvec(deg):
    return np.array([np.cos(np.radians(deg)), np.sin(np.radians(deg)), 0.0])


def poly(pts, color=TEXT, w=4, closed=False, op=1.0, fill=None, fop=0.0):
    pts = [P3(p) for p in pts]
    if closed:
        m = Polygon(*pts)
    else:
        m = VMobject()
        m.set_points_as_corners(pts)
    m.set_stroke(color, w, opacity=op)
    m.set_fill(fill or color, opacity=fop)
    return m


def tag():
    return scope_tag("schematic", size=28, color=TEXT)


def blob(th, amp, ph=0.0):
    return 1 + amp * (0.55 * np.sin(3 * th + ph) + 0.35 * np.sin(5 * th + 1.7 + ph) + 0.25 * np.sin(2 * th + 0.6))


# ------------------------------------------------------------------ the cell
class Cell:
    """A cell in unit coordinates (u, v) mapped to the world by centre, radii, rotation. Threads are drawn in unit
    coordinates so they follow the cell when it is resized or turned."""

    def __init__(s, cx, cy, a, b, amp=0.0, rot=0.0, ph=0.5):
        s.c = np.array([cx, cy], float)
        s.a, s.b, s.amp, s.rot, s.ph = a, b, amp, rot, ph

    def R(s):
        c, sn = np.cos(s.rot), np.sin(s.rot)
        return np.array([[c, -sn], [sn, c]])

    def world(s, uv):
        uv = np.asarray(uv, float)
        return s.c + (uv * np.array([s.a, s.b])) @ s.R().T

    def unit(s, xy):
        xy = np.asarray(xy, float)
        return ((xy - s.c) @ s.R()) / np.array([s.a, s.b])

    def edge(s, th):
        return blob(th, s.amp, s.ph)

    def ring(s, k=1.0, n=240):
        th = np.linspace(0, 2 * np.pi, n, endpoint=False)
        r = s.edge(th) * k
        return s.world(np.stack([r * np.cos(th), r * np.sin(th)], -1))

    def inside_uv(s, uv, k=0.9, nuc=True):
        uv = np.asarray(uv, float)
        r = np.hypot(uv[..., 0], uv[..., 1])
        th = np.arctan2(uv[..., 1], uv[..., 0])
        ok = r < s.edge(th) * k
        if nuc:
            ok = ok & (((uv[..., 0] / 0.36) ** 2 + (uv[..., 1] / 0.40) ** 2) > 1)
        return ok

    def inside(s, xy, k=0.9, nuc=True):
        return s.inside_uv(s.unit(xy), k, nuc)

    def sample(s, n, rng, k=0.85):
        out = []
        while len(out) < n:
            xy = s.c + (rng.uniform(-1, 1, 2) * np.array([s.a, s.b])) @ s.R().T
            if s.inside(xy, k):
                out.append(xy)
        return np.array(out)

    def build(s, fill_op=0.22, sw=6, nucleus=True):
        pts = [P3(p) for p in s.ring()]
        body = Polygon(*pts)
        body.set_stroke(width=0).set_fill(CYTO, opacity=fill_op)
        mem = Polygon(*pts)
        mem.set_stroke(CYAN, sw).set_fill(CYAN, opacity=0)
        th = np.linspace(0, 2 * np.pi, 48, endpoint=False)
        npts = [P3(p) for p in s.world(np.stack([0.26 * np.cos(th), 0.30 * np.sin(th)], -1))]
        nuc = Polygon(*npts)
        nuc.set_stroke(PURPLE, 4).set_fill(PURPLE, opacity=0.55 if nucleus else 0)
        if not nucleus:
            nuc.set_stroke(opacity=0)
        g = VGroup(body, mem, nuc)
        g.body, g.mem, g.nuc = body, mem, nuc
        return g

    def uvline(s, uvs, color=TEXT, w=4, op=1.0, closed=False):
        return poly(s.world(np.asarray(uvs, float)), color, w, closed=closed, op=op)

    def chord(s, v0, slope=0.0, k=0.93):
        us = np.linspace(-1.5, 1.5, 800)
        uv = np.stack([us, v0 + slope * us], -1)
        ok = s.inside_uv(uv, k, nuc=False)
        return us[ok].min(), us[ok].max()

    def rim(s, color=GREY, w=3, op=0.9):
        m = Polygon(*[P3(p) for p in s.ring(0.9)])
        m.set_stroke(color, w, opacity=op).set_fill(color, opacity=0)
        return m

    def loose(s, color=GREY, w=3, op=0.9):
        """a few loose actin threads (quadratic curves in unit coordinates, clear of the nucleus)"""
        specs = [((-0.80, 0.35), (-0.45, 0.78), (-0.05, 0.62)), ((0.15, 0.66), (0.5, 0.82), (0.82, 0.32)),
                 ((-0.78, -0.38), (-0.4, -0.8), (-0.05, -0.65)), ((0.12, -0.64), (0.55, -0.78), (0.8, -0.3))]
        out = VGroup()
        for p0, p1, p2 in specs:
            t = np.linspace(0, 1, 24)[:, None]
            pts = (1 - t) ** 2 * np.array(p0) + 2 * (1 - t) * t * np.array(p1) + t ** 2 * np.array(p2)
            out.add(s.uvline(pts, color, w, op))
        return out

    def cables(s, color=GREEN, w=7, vs=(-0.78, -0.6, -0.46, 0.46, 0.6, 0.78), slope=0.08):
        lines, ends = VGroup(), VGroup()
        for v0 in vs:
            u0, u1 = s.chord(v0, slope)
            a = np.array([u0, v0 + slope * u0])
            b = np.array([u1, v0 + slope * u1])
            lines.add(s.uvline([a, b], color, w))
            for q in (a, b):
                ends.add(Dot(P3(s.world(q)), radius=0.07, color="#D7FFDF"))
        return lines, ends

    def frill(s, color=GREEN, w=2.5, n=90, seed=3):
        """dense fine frilled mesh in a band just inside the edge: one path with many short wavy strokes"""
        rng = np.random.default_rng(seed)
        m = VMobject()
        first = True
        for k in range(n):
            th = 2 * np.pi * k / n + rng.uniform(-0.03, 0.03)
            r0, r1 = rng.uniform(0.74, 0.8), rng.uniform(0.93, 0.99)
            rr = np.linspace(r0, r1, 9)
            wig = 0.045 * np.sin(rr * 40 + k)
            pts = np.stack([rr * np.cos(th + wig / rr) * s.edge(th), rr * np.sin(th + wig / rr) * s.edge(th)], -1)
            wp = [P3(p) for p in s.world(pts)]
            if first:
                m.start_new_path(wp[0])
                first = False
            else:
                m.start_new_path(wp[0])
            m.add_points_as_corners(wp[1:])
        m.set_stroke(color, w, opacity=0.95)
        m.set_fill(color, opacity=0)
        return m


C0 = (-0.5, -0.35)
A0, B0 = 3.7, 2.8


def std_cell():
    return Cell(C0[0], C0[1], A0, B0)


# the flat cultured cell (s07) and the pair / row / big cell that follow it
F1 = Cell(0.3, -0.4, 4.3, 2.6, amp=0.07, ph=0.5)
S8 = 0.62
CL = Cell(-3.1, -0.2, 4.3 * S8, 2.6 * S8, amp=0.07, ph=0.5)
CR = Cell(3.1, -0.2, 4.3 * S8, 2.6 * S8, amp=0.07, ph=0.5)
SLOTX = [-4.7, -1.55, 1.55, 4.7]
ROWY = -0.35


def slot_cell(i):
    return Cell(SLOTX[i], ROWY, 4.3 * 0.43, 2.6 * 0.43, amp=0.07, rot=np.pi / 2, ph=0.5)


F3 = Cell(-1.5, -0.5, 4.3 * 0.86, 2.6 * 0.86, amp=0.07, ph=0.5)


# ------------------------------------------------------------------ moving things
class Swarm(VGroup):
    """Dots that really random-walk (Ornstein-Uhlenbeck velocity, seeded) inside a region; reflecting walls.
    count: optional ValueTracker, dots with index >= count are held at their start point (not yet poured)."""

    def __init__(s, mobs, pos, inside, speed=0.5, seed=0, bias=None, v0=None, damp=2.0, count=None, alpha=1.0):
        super().__init__(*mobs)
        s.P = np.array(pos, float).reshape(-1, 2)
        n = len(s.P)
        s.rng = np.random.default_rng(seed)
        s.V = np.zeros((n, 2)) if v0 is None else np.array(v0, float).reshape(n, 2)
        s.inside, s.speed, s.bias, s.damp, s.count = inside, speed, bias, damp, count
        s.alpha = ValueTracker(alpha)
        s.dimk = ValueTracker(0.0)
        s.pulse = ValueTracker(0.0)
        s.dimmask = np.zeros(n, bool)
        s.keep = np.ones(n, bool)
        s._k = np.ones(n)
        for m, p in zip(mobs, s.P):
            m.move_to(P3(p))
        s.add_updater(s._step)

    def _step(s, mob, dt):
        n = len(s.P)
        if dt > 0:
            act = np.arange(n) < s.count.get_value() if s.count is not None else np.ones(n, bool)
            sig = s.speed * np.sqrt(2 * s.damp)
            V = s.V + (-s.damp * s.V * dt + sig * np.sqrt(dt) * s.rng.normal(size=(n, 2)))
            if s.bias is not None:
                V = V + s.bias(s.P) * dt
            newP = s.P + V * dt
            ok = s.inside(newP) | ~act
            V = np.where(ok[:, None], V, -s.V)
            newP = np.where(ok[:, None], newP, s.P)
            s.V = np.where(act[:, None], V, 0.0)
            s.P = np.where(act[:, None], newP, s.P)
        a = s.alpha.get_value()
        d = s.dimk.get_value()
        pk = 1 + 0.7 * s.pulse.get_value()
        for i, m in enumerate(s.submobjects):
            vis = 1.0 if (s.count is None or i < s.count.get_value()) else 0.0
            o = a * vis * s.keep[i] * ((1 - 0.8 * d) if s.dimmask[i] else 1.0)
            m.set_opacity(o)
            m.move_to(P3(s.P[i]))
            if abs(pk / s._k[i] - 1) > 1e-3:
                m.scale(pk / s._k[i])
                s._k[i] = pk


class Binder(VGroup):
    """Stain dots: start at random places, converge onto target points (the threads) as lam goes 0 -> 1."""

    def __init__(s, mobs, start, end, lam, wob=0.14, seed=0):
        super().__init__(*mobs)
        rng = np.random.default_rng(seed)
        s.S, s.E, s.lam = np.array(start, float), np.array(end, float), lam
        s.ph = rng.uniform(0, 6.3, (len(mobs), 2))
        s.alpha = ValueTracker(1.0)
        s.wob, s.t = wob, 0.0
        s.add_updater(s._u)

    def _u(s, mob, dt):
        s.t += dt
        l = s.lam.get_value()
        a = s.alpha.get_value()
        for i, m in enumerate(s.submobjects):
            p = s.S[i] * (1 - l) + s.E[i] * l + s.wob * (1 - l) * np.array([np.sin(2.1 * s.t + s.ph[i, 0]), np.cos(1.7 * s.t + s.ph[i, 1])])
            m.move_to(P3(p))
            m.set_opacity(a)


def dots(n, r, color, shapes=False, rng=None):
    out = []
    for i in range(n):
        if shapes:
            k = i % 4
            rr = r * rng.uniform(0.8, 1.3)
            if k == 0:
                m = Circle(radius=rr)
            elif k == 1:
                m = Square(side_length=rr * 1.7)
            elif k == 2:
                m = Triangle().scale(rr * 1.2)
            else:
                m = Square(side_length=rr * 1.5).rotate(np.pi / 4)
            m.set_fill(color, 1).set_stroke(width=0)
        else:
            m = Dot(radius=r, color=color)
        out.append(m)
    return out


# ------------------------------------------------------------------ needle, syringe, small icons
def needle(tip, deg, L=3.2, w=0.3, taper=1.0, ndots=4, dotr=0.045, dcolor=ORANGE, arrow=False, sw=3.5):
    u = uvec(deg)
    n = np.array([-u[1], u[0], 0.0])
    P = lambda s_, t_: P3(tip) + u * s_ + n * t_
    pts = [P(0, 0.03), P(taper, w / 2), P(L, w / 2), P(L, -w / 2), P(taper, -w / 2), P(0, -0.03)]
    fill = Polygon(*pts)
    fill.set_fill(BG, 1).set_stroke(width=0)
    line = VMobject()
    line.set_points_as_corners(pts)
    line.set_stroke(GLASS, sw).set_fill(opacity=0)
    ds = VGroup(*[Dot(P(taper + 0.12 + k * (L - taper - 0.4) / max(ndots - 1, 1), 0), radius=dotr, color=dcolor) for k in range(ndots)])
    tipd = Dot(P3(tip), radius=0.01).set_opacity(0)
    g = VGroup(fill, line, ds, tipd)
    if arrow:
        ar = Arrow(P(taper + 1.3, 0), P(taper + 0.6, 0), buff=0, color=WHITE_, stroke_width=5, max_tip_length_to_length_ratio=0.5)
        g.add(ar)
        g.arrow = ar
    g.u, g.n = u, n
    return g


def syringe(tip, deg):
    u = uvec(deg)
    n = np.array([-u[1], u[0], 0.0])
    P = lambda s_, t_: P3(tip) + u * s_ + n * t_
    body = [P(0, 0), P(0.5, 0), P(0.5, 0.24), P(1.6, 0.24), P(1.6, -0.24), P(0.5, -0.24), P(0.5, 0)]
    fill = Polygon(P(0.5, 0.24), P(1.6, 0.24), P(1.6, -0.24), P(0.5, -0.24)).set_fill(BG, 1).set_stroke(width=0)
    line = VMobject()
    line.set_points_as_corners(body)
    line.set_stroke(GLASS, 3.5)
    pl = VGroup(Line(P(1.6, 0.4), P(1.6, -0.4)), Line(P(1.6, 0), P(2.1, 0)), Line(P(2.1, 0.28), P(2.1, -0.28))).set_stroke(GLASS, 3.5)
    tipd = Dot(P3(tip), radius=0.01).set_opacity(0)
    return VGroup(fill, line, pl, tipd)


def toggle(on, color):
    track = RoundedRectangle(corner_radius=0.23, width=0.9, height=0.46)
    track.set_stroke(TEXT, 2.5).set_fill(color if on else DOTGREY, 0.9 if on else 0.7)
    knob = Circle(radius=0.17).set_fill(TEXT, 1).set_stroke(width=0)
    knob.move_to(track.get_center() + RIGHT * (0.22 if on else -0.22))
    g = VGroup(track, knob)
    g.track, g.knob = track, knob
    return g


def y_shape(J, d_deg, open_deg, color=TAN, w=6):
    d = uvec(d_deg)
    J = P3(J)
    st = Line(J - d * 0.7, J)
    arms = [Line(J, J + uvec(d_deg + sgn * open_deg / 2) * 0.62) for sgn in (1, -1)]
    return VGroup(st, *arms).set_stroke(color, w)


def strand(rng, color=PINK, length=0.5):
    k = 4
    xs = np.linspace(-length / 2, length / 2, k + 1)
    ys = 0.06 * np.array([1, -1, 1, -1, 1][:k + 1])
    m = poly([(x, y) for x, y in zip(xs, ys)], color, 5)
    m.rotate(rng.uniform(0, np.pi))
    return m


def check_mark(at, color=GREEN):
    x, y = at
    return poly([(x - 0.2, y), (x - 0.05, y - 0.17), (x + 0.22, y + 0.2)], color, 8)


def eq(at, size=48):
    return T("=", size, TEXT, weight=BOLD).move_to(P3(at))


# ------------------------------------------------------------------ the level badge
class Badge(VGroup):
    X, Y0, DY, HH = -5.95, 1.88, 0.33, 0.52

    def __init__(s, i):
        super().__init__()
        s.i = i
        X, Y0, DY = s.X, s.Y0, s.DY
        s.rails = VGroup(*[Line([X + d * 0.24, 1.74, 0], [X + d * 0.24, Y0 + 3 * DY + 0.2, 0], color=TEXT, stroke_width=3) for d in (-1, 1)])
        s.rungs = VGroup(*[Line([X - 0.24, s.rung_y(k), 0], [X + 0.24, s.rung_y(k), 0], color=TEXT, stroke_width=4) for k in range(4)])
        s.gold = Line([X - 0.2, 0, 0], [X + 0.2, 0, 0], color=GOLD, stroke_width=4).move_to([X, s.rung_y(i), 0])
        s.hex = hex_mascot(s.HH)
        s.hex.move_to(s.stand(i))
        s.hex.layout_ok = True
        s.gold.layout_ok = True
        for m in (*s.rails, *s.rungs):
            m.set_cap_style(CapStyleType.ROUND)
        s.add(s.rails, s.rungs, s.gold, s.hex)
        s.name = s.mk_name(i)

    def rung_y(s, k):
        return s.Y0 + k * s.DY

    def stand(s, k):
        return np.array([s.X, s.rung_y(k) + 0.04 + s.HH / 2, 0])

    def mk_name(s, k):
        t = T(LEVELS[k], size=32, color=GOLD, weight=BOLD)
        return t.move_to([-5.45 + t.width / 2, 2.55, 0])

    def hop(s, new):
        """animations for Hex hopping up to rung `new` (one arc, ~0.6 s) with the level name swapped"""
        nn = s.mk_name(new)
        anims = [s.hex.animate(path_arc=-1.1, run_time=0.7).move_to(s.stand(new)), s.gold.animate(run_time=0.7).move_to([s.X, s.rung_y(new), 0]),
                 swap(s.name, nn, run_time=0.6)]
        s.name, s.i = nn, new
        return anims


def level_badge(i):
    return Badge(i)


def add_badge(scene, i):
    b = level_badge(i)
    scene.add(b, b.name)
    return b


class Base(SpokenScene):
    def go(self, phrase, *anims, rt=0.6, nth=0, lead=0.2):
        self.at(phrase, lead=lead, nth=nth)
        if anims:
            self.play(*anims, run_time=rt)

    def hop_to(self, badge, new):
        self.play(*badge.hop(new))
        self.play(badge.hex.animate.shift(DOWN * 0.04), rate_func=there_and_back, run_time=0.15)


# ------------------------------------------------------------------ zoomed membrane stage (s03, s04)
ZF = P3((C0[0], C0[1] + B0))
ZT = P3((0.0, -0.9))
Z = 6.0
ZCY = ZT[1] + (C0[1] - ZF[1]) * Z


def ybase(x):
    return ZCY + B0 * Z * np.sqrt(np.clip(1 - (np.asarray(x, float) / (A0 * Z)) ** 2, 0, 1))


def zoom_group(g):
    return g.scale(Z, about_point=ZF).shift(ZT - ZF)


def unzoom_anim(g):
    return g.animate.shift(ZF - ZT).scale(1 / Z, about_point=ZF)


def zoom_to_world(p):
    return (np.asarray(p, float) - ZT[:2]) / Z + ZF[:2]


def mem_curve(xs, ys, w, color=CYAN):
    return poly(list(zip(xs, ys)), color, w)


# =================================================================== s00 hook
class S00Hook(Base):
    def construct(self):
        cell = std_cell()
        g = cell.build()
        rng = np.random.default_rng(7)
        pos = cell.sample(70, rng)
        sw = Swarm(dots(70, 0.09, DOTGREY, True, rng), pos, lambda P: cell.inside(P, 0.9), speed=0.35, seed=7, alpha=0.0)
        sw.dimmask[:] = True
        sw.dimmask[4] = False
        t = tag()
        self.add(t)
        self.play(Create(g.mem), FadeIn(g.body), FadeIn(g.nuc), run_time=1.0)
        self.add(sw)
        self.go("thousands of different", sw.alpha.animate.set_value(1.0), rt=1.2)
        self.at("just one of")
        sw[4].set_color(ORANGE)
        sw[4].scale(1.5)
        q = chip("?", WHITE_, 40)
        q.add_updater(lambda m: m.move_to(P3(sw.P[4]) + P3((0.6, 0.45))))
        self.play(sw.dimk.animate.set_value(1.0), run_time=0.8)
        self.at("does")
        self.add(q)
        self.play(FadeIn(q), run_time=0.3)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Microinjection: One Molecule, One Cell"


# =================================================================== s02 g7_shot
PM = np.array([C0[0] + A0 * np.cos(np.radians(50)), C0[1] + B0 * np.sin(np.radians(50))])  # needle contact on the cell
NDEG = 25


class S02G7Shot(Base):
    def construct(self):
        cell = std_cell()
        g = cell.build()
        self.add(g, tag())
        badge = level_badge(0)
        self.play(FadeIn(badge), FadeIn(badge.name), run_time=0.6)
        u = uvec(NDEG)
        self.at("microinjection")
        lab = T("microinjection", 32, TEXT).move_to([-2.0, 3.15, 0])
        self.play(FadeIn(lab), run_time=0.5)
        syr = syringe(P3(PM) + u * 0.9, NDEG)
        shot = T("shot", 32, TEXT).move_to([5.1, 1.7, 0])
        self.go("a shot at", FadeIn(syr, shift=LEFT * 0.4), FadeIn(shot), rt=0.7)
        nd = needle(PM, NDEG, L=3.2, w=0.3, taper=1.0, ndots=4, dotr=0.05)
        self.at("but for one cell")
        self.play(ReplacementTransform(syr, nd), FadeOut(shot), run_time=1.8)
        n = np.array([-u[1], u[0]])
        hc = PM + u[:2] * 0.9 - n * 0.62
        hair = RoundedRectangle(corner_radius=0.2, width=1.3, height=0.42).set_fill(BROWN, 1).set_stroke(BROWN, 2)
        hair.rotate(np.radians(NDEG)).move_to(P3(hc))
        hl = T("hair (schematic)", 28, TEXT)
        hl.move_to([4.55, 0.85, 0])
        self.go("tip far thinner", FadeIn(hair), FadeIn(hl), rt=0.5)
        self.at("pushes a molecule")
        self.play(FadeOut(hair), FadeOut(hl), run_time=0.3)
        inside = lambda P: cell.inside(P, 0.9)
        tipin = PM - u[:2] * 0.9
        rng = np.random.default_rng(11)
        cnt = ValueTracker(0)
        puff = Swarm(dots(16, 0.07, ORANGE), np.tile(tipin, (16, 1)), inside, speed=0.7, seed=11, v0=-u[:2] * 0.8 + rng.normal(size=(16, 2)) * 0.3,
                     count=cnt)
        self.add(puff)
        self.play(nd.animate.shift(-u * 0.9), run_time=0.5)
        self.play(cnt.animate.set_value(16), nd[2].animate.set_opacity(0), run_time=1.2, rate_func=linear)
        self.at("then scientists watch")
        lens = poly([(0.35, 3.45), (1.45, 3.45), (1.2, 2.7), (0.6, 2.7)], GLASS, 4, closed=True)
        lens.set_fill(BG, 1)
        lens2 = poly([(0.8, 2.7), (1.0, 2.7), (1.0, 2.55), (0.8, 2.55)], GLASS, 4, closed=True)
        lg = VGroup(lens, lens2)
        wl = T("watch", 32, TEXT).move_to([2.55, 3.0, 0])
        self.play(FadeIn(lg, shift=DOWN * 0.3), FadeIn(wl), nd.animate.shift(u * 1.6), run_time=0.9)
        self.play(FadeOut(nd), run_time=0.4)
        self.finish()


# =================================================================== s03 membrane
class S03HsMembrane(Base):
    def construct(self):
        cell = std_cell()
        g = cell.build()
        badge = add_badge(self, 0)
        self.add(g, tag())
        self.at("why a needle")
        self.hop_to(badge, 1)
        self.play(g.animate.scale(Z, about_point=ZF).shift(ZT - ZF), run_time=1.5)
        g.mem.set_stroke(opacity=0)
        sw = ValueTracker(6.0)
        xs = np.linspace(-7.4, 7.4, 320)
        mem = always_redraw(lambda: mem_curve(xs, ybase(xs), sw.get_value()))
        self.add(mem)
        sh = ValueTracker(-1.0)

        def mk_sheen():
            s = sh.get_value()
            if s <= 0 or s >= 1:
                return Line(ORIGIN, ORIGIN).set_opacity(0)
            x0 = -7.0 + 14.0 * s
            xx = np.linspace(x0 - 0.6, x0 + 0.6, 30)
            return mem_curve(xx, ybase(xx) + 0.03, 10, WHITE_).set_stroke(opacity=0.65)
        sheen = always_redraw(mk_sheen)
        self.add(sheen)
        lab = T("membrane", 32, CYAN).move_to([-4.6, -0.55, 0])
        self.at("membrane")
        self.play(sw.animate.set_value(10.0), FadeIn(lab), run_time=0.6)
        self.at("thin oily skin")
        self.play(sh.animate.set_value(1.05), run_time=1.8, rate_func=linear)
        # large molecules: random walk with downward drift, reflecting off the membrane
        rng = np.random.default_rng(5)
        n1, n2 = 7, 6
        pos = np.stack([rng.uniform(-3.0, 3.9, n1 + n2), rng.uniform(0.6, 3.0, n1 + n2)], -1)
        mobs = dots(n1, 0.13, ORANGE) + [strand(rng) for _ in range(n2)]
        for m in mobs[n1:]:
            m.set_stroke(PINK, 6)

        def ins(P):
            return (P[:, 1] > ybase(P[:, 0]) + 0.22) & (P[:, 1] < 3.2) & (P[:, 0] > -3.1) & (P[:, 0] < 4.0)
        mol = Swarm(mobs, pos, ins, speed=0.45, seed=5, bias=lambda P: np.tile([0.0, -1.1], (len(P), 1)), alpha=0.0)
        self.add(mol)
        self.at("large molecules like proteins")
        self.play(mol.alpha.animate.set_value(1.0), run_time=0.5)
        lp = T("protein", 32, ORANGE).move_to([4.95, 2.85, 0])
        self.at("and rna")
        lr = T("RNA", 32, PINK).move_to([4.95, 2.3, 0])
        self.play(FadeIn(lp), FadeIn(lr), run_time=0.4)
        self.finish()


# =================================================================== s04 inject
class S04HsInject(Base):
    def construct(self):
        cell = std_cell()
        g = zoom_group(cell.build())
        g.mem.set_stroke(opacity=0)
        badge = add_badge(self, 1)
        self.add(g, tag())
        Q = P3((0.4, float(ybase(0.4))))
        U = uvec(40)
        adv = ValueTracker(-1.8)
        snap = ValueTracker(0.0)
        gap = ValueTracker(0.0)
        xs = np.linspace(-7.4, 7.4, 360)
        xc = Q[0]

        def mk_mem():
            a, sn, gp = adv.get_value(), snap.get_value(), gap.get_value()
            dpre = 0.8 * np.clip(a, 0, 0.55)
            dpost = 0.3 * np.clip(a / 0.55, 0, 1)
            D = (1 - sn) * dpre + sn * dpost
            wd = 0.45 * (1 - sn) + 0.28 * sn
            ys = ybase(xs) - D * np.exp(-((xs - xc) / wd) ** 2)
            if gp < 0.02:
                return mem_curve(xs, ys, 9)
            m = VMobject()
            left = xs < xc - gp / 2
            right = xs > xc + gp / 2
            for msk in (left, right):
                pts = [P3(p) for p in zip(xs[msk], ys[msk])]
                m.start_new_path(pts[0])
                m.add_points_as_corners(pts[1:])
            m.set_stroke(CYAN, 9).set_fill(opacity=0)
            return m
        mem = always_redraw(mk_mem)
        self.add(mem)
        nd = needle(Q + U * 1.8, 40, L=3.8, w=0.55, taper=1.8, ndots=4, dotr=0.07, arrow=True, sw=4)
        nd.add_updater(lambda m: m.shift(Q - U * adv.get_value() - m[3].get_center()))
        self.add(nd)
        self.at("hollow glass tip")
        self.play(adv.animate.set_value(0.0), run_time=0.9, rate_func=smooth)
        self.at("pierces")
        self.play(adv.animate(rate_func=linear).set_value(0.9), snap.animate(rate_func=lambda t: float(np.clip((t - 0.58) / 0.12, 0, 1))).set_value(1.0),
                  run_time=1.3)
        # a puff of pressure
        tip = (Q - U * 0.9)[:2]
        cnt = ValueTracker(0)
        rng = np.random.default_rng(21)
        ins = lambda P: (P[:, 1] < ybase(P[:, 0]) - 0.2) & (P[:, 1] > -3.3) & (np.abs(P[:, 0]) < 5.9)
        puff = Swarm(dots(18, 0.12, ORANGE), np.tile(tip, (18, 1)), ins, speed=0.8, seed=21, v0=-U[:2] * 0.8 + rng.normal(size=(18, 2)) * 0.3, count=cnt)
        self.add(puff)
        self.at("a puff of pressure")
        self.play(nd.arrow.animate.scale(1.5), rate_func=there_and_back, run_time=0.5)
        self.play(cnt.animate.set_value(18), nd[2].animate.set_opacity(0.15), run_time=1.3, rate_func=linear)
        self.at("as the needle leaves")
        self.play(adv.animate(rate_func=linear).set_value(-1.8), gap.animate(rate_func=lambda t: float(np.clip((t - 0.36) / 0.1, 0, 1))).set_value(0.4),
                  run_time=1.7)
        self.at("reseals")
        self.play(gap.animate.set_value(0.0), run_time=0.8)
        self.at("so the cell lives")
        # zoom back out: the dots at their true place in the whole cell
        mem.clear_updaters()
        self.remove(mem, nd)
        g.mem.set_stroke(CYAN, 6, opacity=1)
        newcell = std_cell()
        wp = np.array([zoom_to_world(p) for p in puff.P])
        for i in range(len(wp)):
            while not newcell.inside(wp[i], 0.85):
                wp[i] = newcell.c + 0.9 * (wp[i] - newcell.c)
        sp = Swarm(dots(18, 0.07, ORANGE), wp, lambda P: newcell.inside(P, 0.9), speed=0.5, seed=22, alpha=0.0)
        self.add(sp)
        self.play(unzoom_anim(g), puff.alpha.animate.set_value(0.0), sp.alpha.animate.set_value(1.0), run_time=1.4)
        self.remove(puff)
        self.finish()


# =================================================================== s05 cargo
NYS = [1.85, 0.7, -0.45, -1.6]


def edge_x(y):
    return C0[0] + A0 * np.sqrt(max(0.0, 1 - ((y + 0.35) / B0) ** 2))


class S05HsCargo(Base):
    def construct(self):
        cell = std_cell()
        g = cell.build()
        badge = add_badge(self, 1)
        self.add(g, tag())
        inside = lambda P: cell.inside(P, 0.9)
        names = [("protein", ORANGE), ("antibody", TAN), ("RNA", PINK), ("dye", YELLOW)]
        needles, labels = [], []
        for k, (nm, col) in enumerate(names):
            nd = needle((3.5, NYS[k]), 0, L=2.7, w=0.3, taper=0.9, ndots=4, dotr=0.05, dcolor=col)
            lb = T(nm, 30, col).move_to([5.35, NYS[k] + 0.5, 0])
            needles.append(nd)
            labels.append(lb)
        self.play(*[FadeIn(n, shift=LEFT * 0.5) for n in needles], *[FadeIn(l) for l in labels], run_time=1.0)
        dx = lambda k: 3.5 - (edge_x(NYS[k]) - 0.7)

        def deliver(k, rng_seed, n, color, **kw):
            tip = np.array([edge_x(NYS[k]) - 0.7, NYS[k]])
            return tip

        # ---- protein switches something on
        self.at("a protein can")
        tip0 = np.array([edge_x(NYS[0]) - 0.7, NYS[0]])
        sw_pos = np.array([1.4, -1.0])
        sw = toggle(False, ORANGE).move_to(P3(sw_pos))
        on_lab = T("on", 30, ORANGE).move_to(P3(sw_pos + np.array([0.95, 0])))
        cnt = ValueTracker(0)
        rng = np.random.default_rng(31)
        d1 = Swarm(dots(10, 0.1, ORANGE), np.tile(tip0, (10, 1)), inside, speed=0.5, seed=31, count=cnt,
                   v0=rng.normal(size=(10, 2)) * 0.4,
                   bias=lambda P: 1.6 * (sw_pos + np.array([0, 0.55]) - P) / (np.linalg.norm(sw_pos + np.array([0, 0.55]) - P, axis=1, keepdims=True) + 0.4))
        self.add(d1)
        needles[0][2].set_opacity(0.1)
        self.play(needles[0].animate(run_time=0.6).shift(LEFT * dx(0)), FadeIn(sw, run_time=0.6), cnt.animate(run_time=1.0, rate_func=linear).set_value(10))
        self.at("on")
        self.play(sw.track.animate.set_fill(ORANGE, 0.9), sw.knob.animate.shift(RIGHT * 0.44), FadeIn(on_lab), run_time=0.4)
        # ---- antibody grabs one protein and blocks it
        self.at("an antibody")
        gd = np.array([1.35, -0.8])
        gdot = Dot(P3(gd), radius=0.2, color=DOTGREY)
        tip1 = np.array([edge_x(NYS[1]) - 0.7, NYS[1]])
        Jf = gd - uvec(-150)[:2] * 0.7
        ap = ValueTracker(0.0)
        op = ValueTracker(80.0)

        def mk_y():
            a = ap.get_value()
            J = tip1 * (1 - a) + Jf * a + np.array([np.sin(6 * a) * 0.2, 0.0]) * (1 - a)
            return y_shape(J, -150, op.get_value())
        yy = always_redraw(mk_y)
        needles[1][2].set_opacity(0.1)
        self.play(d1.alpha.animate.set_value(0.0), FadeOut(sw), FadeOut(on_lab), needles[0].animate.shift(RIGHT * dx(0)),
                  needles[1].animate.shift(LEFT * dx(1)), FadeIn(gdot), run_time=0.5)
        self.remove(d1)
        needles[0][2].set_opacity(1.0)
        self.add(yy)
        self.play(ap.animate.set_value(1.0), run_time=0.9)
        self.at("grabs one protein")
        self.play(op.animate.set_value(28.0), run_time=0.4)
        self.at("block it")
        self.play(gdot.animate.set_opacity(0.3), run_time=0.5)
        # ---- RNA is made into protein
        self.at("rna is made")
        yy.clear_updaters()
        tip2 = np.array([edge_x(NYS[2]) - 0.7, NYS[2]])
        rng = np.random.default_rng(41)
        spos = np.array([[1.2, -0.6], [1.9, -1.3], [0.9, -1.5]])
        cnt3 = ValueTracker(0)
        strands = Swarm([strand(rng) for _ in range(3)], np.tile(tip2, (3, 1)), inside, speed=0.25, seed=41, count=cnt3,
                        bias=lambda P: 1.0 * (spos - P) / (np.linalg.norm(spos - P, axis=1, keepdims=True) + 0.3))
        self.add(strands)
        pop = ValueTracker(0.0)
        newd = [Dot(radius=0.12, color=ORANGE) for _ in range(3)]
        for i, d in enumerate(newd):
            d.add_updater(lambda m, i=i: (m.move_to(P3(strands.P[i]) + P3((0.45, 0.25))), m.set_opacity(float(np.clip(pop.get_value() * 3 - i, 0, 1)))))
            self.add(d)
        needles[2][2].set_opacity(0.1)
        self.play(FadeOut(yy, run_time=0.4), FadeOut(gdot, run_time=0.4), needles[1].animate(run_time=0.5).shift(RIGHT * dx(1)),
                  needles[2].animate(run_time=0.5).shift(LEFT * dx(2)), cnt3.animate(run_time=0.6, rate_func=linear).set_value(3))
        self.remove(yy)
        needles[1][2].set_opacity(1.0)
        self.at("made into protein")
        self.play(pop.animate(run_time=0.9, rate_func=linear).set_value(1.0))
        # ---- dye marks the cell
        self.at("dye marks the cell")
        tip3 = np.array([edge_x(NYS[3]) - 0.7, NYS[3]])
        cnt4 = ValueTracker(0)
        rng = np.random.default_rng(51)
        dye = Swarm(dots(40, 0.07, YELLOW), np.tile(tip3, (40, 1)), inside, speed=0.9, seed=51, count=cnt4, v0=rng.normal(size=(40, 2)) * 0.5)
        self.add(dye)
        needles[3][2].set_opacity(0.1)
        strands.alpha.animate.set_value(0.0)
        self.play(strands.alpha.animate(run_time=0.4).set_value(0.0), *[d.animate(run_time=0.4).set_opacity(0.0) for d in []],
                  pop.animate(run_time=0.4).set_value(0.0), needles[2].animate(run_time=0.4).shift(RIGHT * dx(2)),
                  needles[3].animate(run_time=0.5).shift(LEFT * dx(3)),
                  cnt4.animate(run_time=1.5, rate_func=linear).set_value(40), g.body.animate(run_time=1.6).set_fill(YELLOW, 0.4))
        needles[2][2].set_opacity(1.0)
        self.finish()


class S06HsUses(Base):
    def construct(self):
        cell = std_cell()
        g = cell.build()
        badge = add_badge(self, 1)
        names = [("protein", ORANGE), ("antibody", TAN), ("RNA", PINK), ("dye", YELLOW)]
        ns, ls = VGroup(), VGroup()
        for k, (nm, col) in enumerate(names):
            ns.add(needle((3.5, NYS[k]), 0, L=2.7, w=0.3, taper=0.9, ndots=4, dotr=0.05, dcolor=col))
            ls.add(T(nm, 30, col).move_to([5.35, NYS[k] + 0.5, 0]))
        g.body.set_fill(YELLOW, 0.4)
        self.add(g, ns, ls, tag())
        cx = [-4.2, -0.4, 3.3]
        cy = -0.3
        rng = np.random.default_rng(61)
        # --- embryo ball
        pos = [(0, 0)] + [(0.8 * np.cos(a), 0.8 * np.sin(a)) for a in np.arange(6) * np.pi / 3] + \
              [(1.4 * np.cos(a), 1.4 * np.sin(a)) for a in np.arange(6) * np.pi / 3 + np.pi / 6]
        ecells = VGroup()
        for p in pos:
            c = Circle(radius=0.36).set_stroke(CYAN, 3).set_fill(CYTO, 0.22).move_to(P3((cx[0] + p[0], cy + p[1])))
            ecells.add(c)
        lin = [7, 1, 8]  # one cell, then descendants
        ecells[lin[0]].set_fill(YELLOW, 0.8)
        l1 = T("developmental\nbiologist", 28, TEXT, line_spacing=0.8).move_to([cx[0], -2.85, 0])
        # --- nerve cell
        soma = Circle(radius=0.55).set_stroke(CYAN, 4).set_fill(CYTO, 0.22).move_to(P3((cx[1] - 0.9, cy + 0.9)))
        snuc = Circle(radius=0.2).set_stroke(PURPLE, 3).set_fill(PURPLE, 0.55).move_to(soma)
        tt = np.linspace(0, 1, 40)[:, None]
        axon = poly(np.stack([cx[1] - 0.5 + 2.1 * tt[:, 0], cy + 0.5 - 1.5 * tt[:, 0] + 0.18 * np.sin(8 * tt[:, 0])], -1), CYAN, 4)
        br = VGroup(poly([(cx[1] + 1.1, cy - 0.5), (cx[1] + 1.5, cy - 0.2)], CYAN, 4), poly([(cx[1] + 1.2, cy - 0.7), (cx[1] + 1.6, cy - 1.0)], CYAN, 4))
        nn = VGroup(soma, snuc, axon, br)
        ntip = needle((cx[1] - 0.2, cy + 1.8), 60, L=1.4, w=0.25, taper=0.7, ndots=2, dotr=0.04)
        ntip.rotate(0)
        l2 = T("neuroscientist", 28, TEXT).move_to([cx[1], -2.85, 0])
        # --- dividing cell
        dc = Circle(radius=1.3).set_stroke(CYAN, 4).set_fill(CYTO, 0.22).move_to(P3((cx[2], cy)))
        sep = ValueTracker(0.0)

        def chroms():
            gg = VGroup()
            d = 0.25 + 0.75 * sep.get_value()
            for sgn in (1, -1):
                for k in range(3):
                    gg.add(RoundedRectangle(corner_radius=0.05, width=0.12, height=0.5).set_fill(PURPLE, 1).set_stroke(width=0)
                           .move_to(P3((cx[2] + (k - 1) * 0.28, cy + sgn * d))))
            return gg
        chr_ = always_redraw(chroms)
        yb = y_shape((cx[2] + 1.6, cy + 1.45), 200, 60)
        l3 = T("cell\nbiologist", 28, TEXT, line_spacing=0.8).move_to([cx[2], -2.85, 0])
        # needles and the cell shrink away; objects pop on their clauses
        self.at("developmental biologists")
        self.play(FadeOut(ls), FadeOut(g), run_time=0.25)
        self.play(ns.animate.scale(0.05), run_time=0.4)
        self.remove(ns)
        self.play(LaggedStart(*[GrowFromCenter(c) for c in ecells], lag_ratio=0.06), FadeIn(l1), run_time=1.0)
        self.at("trace embryo")
        self.play(LaggedStart(*[ecells[i].animate.set_fill(YELLOW, 0.8) for i in lin[1:]], lag_ratio=0.5), run_time=1.6)
        self.at("neuroscientists test")
        self.play(GrowFromCenter(nn), FadeIn(l2), run_time=0.8)
        self.play(FadeIn(ntip, shift=DOWN * 0.3), run_time=0.5)
        self.play(ntip.animate.shift(-uvec(60) * 0.5), run_time=1.0)
        self.at("cell biologists")
        self.add(chr_)
        self.play(GrowFromCenter(dc, run_time=0.8), FadeIn(l3, run_time=0.8), FadeIn(yb, run_time=0.8),
                  sep.animate(run_time=2.0, rate_func=linear).set_value(1.0))
        newcell = std_cell().build()
        allobj = VGroup(ecells, nn, ntip, dc, yb, l1, l2, l3)
        chr_.clear_updaters()
        allobj.add(chr_)
        self.play(AnimationGroup(FadeOut(allobj, run_time=0.4), Succession(Wait(0.35), FadeIn(newcell, run_time=0.4))))
        self.finish()


# =================================================================== s07 actin
def lerp_cell(c0, c1, t):
    f = lambda a, b: a + (b - a) * t
    return Cell(f(c0.c[0], c1.c[0]), f(c0.c[1], c1.c[1]), f(c0.a, c1.a), f(c0.b, c1.b), amp=f(c0.amp, c1.amp), ph=c1.ph)


def clock(at, tr):
    face = Circle(radius=0.38).set_stroke(TEXT, 3).set_fill(BG, 1).move_to(P3(at))
    hand = always_redraw(lambda: Line(P3(at), P3(at) + 0.3 * np.array([np.sin(tr.get_value()), np.cos(tr.get_value()), 0])).set_stroke(TEXT, 4))
    hand2 = always_redraw(lambda: Line(P3(at), P3(at) + 0.2 * np.array([np.sin(tr.get_value() / 12), np.cos(tr.get_value() / 12), 0])).set_stroke(TEXT, 4))
    return face, hand, hand2


def stained_state(cell, dark=True):
    """threads in the stained (green) state: rim + loose threads, with glow"""
    rim = cell.rim(GREEN, 5, 1.0)
    lo = cell.loose(GREEN, 5, 1.0)
    thr = VGroup(rim, lo)
    glow = thr.copy().set_stroke(GREEN, 13, opacity=0.25)
    return thr, glow


class S07ColActin(Base):
    def construct(self):
        cell = std_cell()
        g = cell.build()
        badge = add_badge(self, 1)
        self.add(g, tag())
        m = ValueTracker(0.0)
        morph = always_redraw(lambda: lerp_cell(std_cell(), F1, m.get_value()).build())
        self.remove(g)
        self.add(morph)
        self.at("what does one")
        self.hop_to(badge, 2)
        self.play(m.animate.set_value(1.0), run_time=3.2, rate_func=smooth)
        morph.clear_updaters()
        fin = F1.build()
        self.remove(morph)
        self.add(fin)
        rim = F1.rim(GREY, 4, 0.95)
        lo = F1.loose(GREY, 4, 0.95)
        lab = T("actin", 32, TEXT).move_to([-3.4, -2.35, 0])
        self.at("actin")
        self.play(Create(rim), run_time=0.9)
        self.play(LaggedStart(*[Create(l) for l in lo], lag_ratio=0.3), FadeIn(lab), run_time=1.2)
        self.at("inner skeleton")
        self.play(rim.animate.set_stroke(WHITE_, 5), lo.animate.set_stroke(WHITE_, 5), run_time=0.8)
        self.at("afterward")
        tr = ValueTracker(0.0)
        face, h1, h2 = clock((5.4, -1.7), tr)
        later = T("later", 32, TEXT).move_to([5.4, -0.95, 0])
        tr.add_updater(lambda m, dt: m.set_value(m.get_value() + 2.2 * dt))
        self.add(tr)
        self.play(FadeIn(face), FadeIn(h1), FadeIn(h2), FadeIn(later), FadeOut(lab), run_time=0.5)
        self.at("a stain that sticks")
        rng = np.random.default_rng(71)
        start = F1.sample(70, rng, 0.9)
        # targets: points on the rim and the loose threads
        tg = []
        ring = F1.ring(0.9, 300)
        for i in range(70):
            if i % 3 < 2:
                tg.append(ring[(i * 37) % 300])
            else:
                l = lo[(i // 3) % 4]
                pts = l.points[::3]
                tg.append(pts[(i * 5) % len(pts)][:2])
        lam = ValueTracker(0.0)
        st = Binder(dots(70, 0.06, GREEN), start, np.array(tg), lam, seed=71)
        st.alpha.set_value(0.0)
        self.add(st)
        self.play(st.alpha.animate.set_value(1.0), run_time=0.4)
        self.play(lam.animate.set_value(1.0), run_time=1.1)
        self.at("makes them glow")
        glow = VGroup(rim, lo).copy().set_stroke(GREEN, 14, opacity=0.28)
        self.play(rim.animate.set_stroke(GREEN, 5), lo.animate.set_stroke(GREEN, 5), FadeIn(glow), st.alpha.animate.set_value(0.0),
                  fin.body.animate.set_fill(CYTO, 0.07), fin.nuc.animate.set_fill(PURPLE, 0.15).set_stroke(PURPLE, 4, opacity=0.4),
                  fin.mem.animate.set_stroke(CYAN, 6, opacity=0.4), run_time=0.9)
        self.remove(st)
        self.finish()


# =================================================================== s08 setup, s09 predict, s10 pause
def pair_state(starved=True):
    """both starved cells: body, rim, one tiny thread; returned as dict (used by s08, s09, s10, s11, s15)"""
    d = {}
    for nm, c in (("L", CL), ("R", CR)):
        g = c.build()
        rim = c.rim(GREY, 3, 0.9)
        lo = c.loose(GREY, 3, 0.0)
        d[nm] = VGroup(g, rim)
        d[nm].g, d[nm].rim, d[nm].cell = g, rim, c
    return d


def label_under(text, x, color=TEXT, y=-2.35, size=28):
    return T(text, size, color).move_to([x, y, 0])


def injected_dots(cell, color, seed, n=14, ox=0.0):
    rng = np.random.default_rng(seed)
    return Swarm(dots(n, 0.09, color), cell.sample(n, rng, 0.7), lambda P: cell.inside(P, 0.88), speed=0.45, seed=seed)


class S08ColSetup(Base):
    def construct(self):
        badge = add_badge(self, 2)
        fin = F1.build()
        thr, glow = stained_state(F1)
        fin.body.set_fill(CYTO, 0.07)
        fin.nuc.set_fill(PURPLE, 0.15).set_stroke(PURPLE, 4, opacity=0.4)
        fin.mem.set_stroke(CYAN, 6, opacity=0.4)
        self.add(fin, thr, glow, tag())
        yr = T("1992", 36, TEXT, weight=BOLD).move_to([-2.9, 3.1, 0])
        self.at("1992")
        # the stained cell goes back to an unstained, starved one
        self.play(FadeIn(yr), FadeOut(glow), thr[0].animate.set_stroke(GREY, 3, opacity=0.9), thr[1][1:].animate.set_stroke(opacity=0.0), thr[1][0].animate.set_stroke(GREY, 3, opacity=0.6),
                  fin.body.animate.set_fill(CYTO, 0.22), fin.nuc.animate.set_fill(PURPLE, 0.55).set_stroke(PURPLE, 4, opacity=1.0),
                  fin.mem.animate.set_stroke(CYAN, 6, opacity=1.0), run_time=1.4)
        self.at("starved cells")
        left = VGroup(fin, thr)
        right = left.copy()
        c1 = np.array(F1.c)
        right.scale(S8, about_point=P3(c1)).shift(P3(CR.c - c1))
        self.play(left.animate.scale(S8, about_point=P3(c1)).shift(P3(CL.c - c1)), FadeIn(right, shift=LEFT * 2.0), run_time=1.2)
        t1 = label_under("starved: few actin cables", CL.c[0])
        t2 = label_under("starved: few actin cables", CR.c[0])
        self.at("leaving few actin cables")
        self.play(FadeIn(t1), FadeIn(t2), run_time=0.5)
        self.at("two switch proteins")
        swL = toggle(True, ORANGE).move_to([-2.4, 2.1, 0])
        swR = toggle(True, SKY).move_to([3.0, 2.1, 0])
        self.play(FadeIn(swL, scale=0.6), FadeIn(swR, scale=0.6), run_time=0.5)
        # needle into the left cell: Rho
        uL = uvec(78)
        tipL = np.array([-1.9, 0.9])
        self.at("row into some cells")
        ndL = needle(P3(tipL) + uL * 0.8, 78, L=1.2, w=0.3, taper=0.9, ndots=3, dotr=0.05)
        self.add(ndL)
        self.play(ndL.animate.shift(-uL * 0.8), run_time=0.5)
        cnt = ValueTracker(0)
        rng = np.random.default_rng(81)
        dL = Swarm(dots(14, 0.09, ORANGE), np.tile(tipL, (14, 1)), lambda P: CL.inside(P, 0.88), speed=0.45, seed=81, count=cnt,
                   v0=rng.normal(size=(14, 2)) * 0.4)
        self.add(dL)
        labL = T("active Rho", 28, ORANGE).move_to([CL.c[0], -2.35, 0])
        self.play(cnt.animate.set_value(14), ndL[2].animate.set_opacity(0.1), swap(t1, labL, run_time=0.7), run_time=0.7, rate_func=linear)
        tipR = np.array([3.9, 0.9])
        ndR = needle(P3(tipR) + uL * 0.8, 78, L=1.2, w=0.3, taper=0.9, ndots=3, dotr=0.05, dcolor=SKY)
        self.add(ndR)
        self.at("rack into others")
        self.play(ndL.animate.shift(uL * 1.0), ndR.animate.shift(-uL * 0.8), run_time=0.5)
        cnt2 = ValueTracker(0)
        rng = np.random.default_rng(82)
        dR = Swarm(dots(14, 0.09, SKY), np.tile(tipR, (14, 1)), lambda P: CR.inside(P, 0.88), speed=0.45, seed=82, count=cnt2,
                   v0=rng.normal(size=(14, 2)) * 0.4)
        self.add(dR)
        labR = T("active Rac", 28, SKY).move_to([CR.c[0], -2.35, 0])
        self.remove(ndL)
        self.play(cnt2.animate.set_value(14), ndR[2].animate.set_opacity(0.1), swap(t2, labR, run_time=0.7), run_time=0.7, rate_func=linear)
        self.play(ndR.animate.shift(uL * 1.0), run_time=0.5)
        self.finish()


def pair_world(badge_level=2):
    """The two injected cells (as at the end of s08): returns dict of mobjects, no animation."""
    d = pair_state()
    Ls, Rs = d["L"], d["R"]
    labL = T("active Rho", 28, ORANGE).move_to([CL.c[0], -2.35, 0])
    labR = T("active Rac", 28, SKY).move_to([CR.c[0], -2.35, 0])
    dL = injected_dots(CL, ORANGE, 91)
    dR = injected_dots(CR, SKY, 92)
    return dict(L=Ls, R=Rs, labL=labL, labR=labR, dL=dL, dR=dR)


def tiny_needle(at):
    return needle(P3(at) + RIGHT * 0.0, 0, L=0.9, w=0.14, taper=0.4, ndots=0, sw=3).shift(LEFT * 0.0)


class S09ColPredict(Base):
    def construct(self):
        badge = add_badge(self, 2)
        w = pair_world()
        swL = toggle(True, ORANGE).move_to([-2.4, 2.1, 0])
        swR = toggle(True, SKY).move_to([3.0, 2.1, 0])
        self.add(w["L"], w["R"], w["labL"], w["labR"], w["dL"], w["dR"], swL, swR)
        e1 = eq((0.1, -0.2))
        self.at("same cells")
        self.play(FadeIn(e1, scale=0.6), run_time=0.5)
        nL = needle(P3((-1.95, 2.85)), 0, L=0.9, w=0.14, taper=0.4, ndots=0, sw=3)
        nR = needle(P3((1.05, 2.85)), 0, L=0.9, w=0.14, taper=0.4, ndots=0, sw=3)
        e2 = eq((0.0, 2.85))
        self.at("same needle")
        self.play(FadeIn(nL), FadeIn(nR), FadeIn(e2, scale=0.6), run_time=0.5)
        self.at("a different switch")
        self.play(w["labL"].animate.scale(1.18), w["labR"].animate.scale(1.18), rate_func=there_and_back, run_time=0.8)
        self.at("will the stained")
        q = question_card("Will the stained actin look the same in both?")
        self.play(FadeOut(e1), FadeOut(e2), FadeOut(nL), FadeOut(nR), FadeOut(swL), FadeOut(swR), FadeIn(q), run_time=0.7)
        self.finish()


class S10Pause(PredictPause):
    QUESTION = "Will the stained actin look the same in both?"

    def backdrop(self):
        badge = level_badge(2)
        w = pair_world()
        return VGroup(badge, badge.name, w["L"], w["R"], w["labL"], w["labR"], w["dL"], w["dR"])


# =================================================================== s11 answer
class S11ColAnswer(Base):
    def construct(self):
        badge = add_badge(self, 2)
        w = pair_world()
        self.add(w["L"], w["R"], w["labL"], w["labR"], w["dL"], w["dR"], tag())
        # stain washes over both cells, binds to the rim, the rest goes dark
        rng = np.random.default_rng(101)
        sL, sR = CL.sample(40, rng, 0.9), CR.sample(40, rng, 0.9)
        eL, eR = CL.ring(0.9, 400)[::10], CR.ring(0.9, 400)[::10]
        lam = ValueTracker(0.0)
        st = Binder(dots(80, 0.06, GREEN), np.vstack([sL, sR]), np.vstack([eL, eR]), lam, seed=101)
        st.alpha.set_value(0.0)
        self.add(st)
        self.play(st.alpha.animate.set_value(1.0), run_time=0.4)
        self.play(lam.animate.set_value(1.0), run_time=1.1)
        self.play(w["L"].rim.animate.set_stroke(GREEN, 5, 1.0), w["R"].rim.animate.set_stroke(GREEN, 5, 1.0), st.alpha.animate.set_value(0.0),
                  *[w[k].g.body.animate.set_fill(CYTO, 0.07) for k in "LR"], *[w[k].g.nuc.animate.set_fill(PURPLE, 0.2) for k in "LR"],
                  *[w[k].g.mem.animate.set_stroke(CYAN, 6, opacity=0.5) for k in "LR"], run_time=0.6)
        self.remove(st)
        lines, ends = CL.cables()
        self.at("thick straight")
        self.play(LaggedStart(*[Create(l) for l in lines], lag_ratio=0.1), FadeIn(ends), run_time=0.8)
        l1 = T("actin cables", 32, GREEN).move_to([-1.9, 2.15, 0])
        self.at("actin cables")
        self.play(FadeIn(l1), run_time=0.4)
        fr = CR.frill()
        self.at("the edges ruffle")
        self.play(Create(fr), run_time=1.0)
        l2 = T("ruffles", 32, GREEN).move_to([CR.c[0], 2.05, 0])
        self.play(FadeIn(l2), fr.animate.set_stroke(WHITE_, 3.5), rate_func=there_and_back, run_time=0.6)
        fr.set_stroke(GREEN, 2.5)
        self.at("only the protein")
        e1, e2 = eq((0.1, 0.3)), eq((0.1, -0.9))
        w["dL"].pulse.set_value(0.0)
        self.play(FadeOut(l1), FadeOut(l2), FadeIn(e1, scale=0.6), FadeIn(e2, scale=0.6),
                  w["dL"].pulse.animate.set_value(1.0), w["dR"].pulse.animate.set_value(1.0), run_time=0.5)
        self.play(w["dL"].pulse.animate.set_value(0.0), w["dR"].pulse.animate.set_value(0.0), run_time=0.5)
        self.at("its own actin")
        a1 = T("Rho → cables", 32, ORANGE).move_to([-1.8, 2.15, 0])
        a2 = T("Rac → ruffles", 32, SKY).move_to([CR.c[0], 2.05, 0])
        self.play(FadeOut(e1), FadeOut(e2), FadeIn(a1), FadeIn(a2), run_time=0.7)
        self.finish()


# =================================================================== s12 controls
def row_cell(i, rim_col=GREY, rim_op=0.9):
    c = slot_cell(i)
    g = c.build()
    rim = c.rim(rim_col, 3, rim_op)
    gg = VGroup(g, rim)
    gg.g, gg.rim, gg.cell = g, rim, c
    return gg


ROW_LAB_Y = -3.0


def row_label(text, i, color=TEXT):
    return T(text, 28, color, line_spacing=0.8).move_to([SLOTX[i], ROW_LAB_Y, 0])


def poke(scene, cx, seed, color=ORANGE, n=0, cell=None, hold=0.3):
    """a needle pokes a cell from the upper right and leaves; returns nothing"""
    u = uvec(30)
    tip = np.array([cx + 0.35, 0.7])
    nd = needle(P3(tip) + u * 1.2, 30, L=1.8, w=0.28, taper=0.8, ndots=3, dotr=0.045, dcolor=color)
    scene.add(nd)
    scene.play(nd.animate.shift(-u * 1.2), run_time=0.4)
    scene.wait(hold)
    scene.play(nd.animate.shift(u * 1.5), run_time=0.4)
    scene.remove(nd)


class S12GradControls(Base):
    def construct(self):
        badge = add_badge(self, 2)
        w = pair_world()
        lines, ends = CL.cables()
        # the end state of s11 (stained cells), rebuilt
        for k in "LR":
            w[k].rim.set_stroke(GREEN, 5, 1.0)
            w[k].g.body.set_fill(CYTO, 0.07)
            w[k].g.nuc.set_fill(PURPLE, 0.2)
            w[k].g.mem.set_stroke(CYAN, 6, opacity=0.5)
        fr = CR.frill()
        a1 = T("Rho → cables", 32, ORANGE).move_to([-1.8, 2.15, 0])
        a2 = T("Rac → ruffles", 32, SKY).move_to([CR.c[0], 2.05, 0])
        left = VGroup(w["L"], lines, ends)
        tg = tag()
        self.add(left, w["R"], fr, w["labL"], w["labR"], w["dL"], w["dR"], a1, a2, tg)
        self.at("what could fool")
        # Hex hops; the Rac side clears; the Rho cell turns and shrinks into the first slot of the row
        slot0 = slot_cell(0)
        sc = slot0.a / CL.a
        self.hop_to(badge, 3)
        self.play(FadeOut(w["R"]), FadeOut(fr), FadeOut(w["labR"]), w["dR"].alpha.animate.set_value(0.0),
                  FadeOut(a1), FadeOut(a2), w["dL"].alpha.animate.set_value(0.0), FadeOut(tg),
                  left.animate.rotate(np.pi / 2, about_point=P3(CL.c)).scale(sc, about_point=P3(CL.c)).shift(P3(slot0.c - CL.c)),
                  w["labL"].animate.move_to([SLOTX[0], ROW_LAB_Y, 0]), run_time=1.3)
        self.remove(w["R"], fr, w["dR"], w["dL"])
        sw0 = ROW_LAB_Y
        dLn = Swarm(dots(10, 0.08, ORANGE), slot0.sample(10, np.random.default_rng(111), 0.7), lambda P: slot0.inside(P, 0.85), speed=0.4, seed=111)
        self.add(dLn)
        # a bare needle pokes a plain cell; the stress tag flickers
        plain = row_cell(2)
        self.at("the needle itself")
        self.play(FadeIn(plain), run_time=0.5)
        u = uvec(30)
        tip = np.array([SLOTX[2] + 0.35, 0.7])
        nd = needle(P3(tip) + u * 1.2, 30, L=1.8, w=0.28, taper=0.8, ndots=0)
        self.add(nd)
        self.play(nd.animate.shift(-u * 1.2), run_time=0.6)
        st = T("stress?", 32, RED).move_to([SLOTX[2], 2.0, 0])
        self.at("stress")
        self.play(Succession(FadeIn(st, run_time=0.15), FadeOut(st, run_time=0.15), FadeIn(st, run_time=0.15), FadeOut(st, run_time=0.15),
                             FadeIn(st, run_time=0.15), FadeOut(st, run_time=0.15)), run_time=0.9)
        self.play(nd.animate.shift(u * 1.5), run_time=0.5)
        self.remove(nd)
        self.at("so inject the liquid")
        self.play(FadeOut(plain), run_time=0.4)
        # liquid only
        liq = row_cell(1)
        liq_l = row_label("liquid only", 1)
        self.at("liquid alone")
        self.play(FadeIn(liq), FadeIn(liq_l), run_time=0.4)
        poke(self, SLOTX[1], 0, GLASS, hold=0.1)
        # inactive Rho: grey dots
        ina = row_cell(2)
        ina_l = row_label("inactive Rho", 2)
        gd = Swarm(dots(10, 0.08, DOTGREY), slot_cell(2).sample(10, np.random.default_rng(112), 0.7), lambda P: slot_cell(2).inside(P, 0.85), speed=0.4,
                   seed=112, alpha=0.0)
        self.add(gd)
        self.at("in an active")
        self.play(FadeIn(ina), FadeIn(ina_l), run_time=0.4)
        poke(self, SLOTX[2], 0, DOTGREY, hold=0.1)
        self.play(gd.alpha.animate.set_value(1.0), run_time=0.3)
        # neighbour and expected outcome
        nb = row_cell(3)
        nb_l = row_label("uninjected\nneighbor", 3)
        self.at("those cells should")
        self.play(FadeIn(nb), FadeIn(nb_l), run_time=0.6)
        self.at("match uninjected")
        e1, e2 = eq(((SLOTX[1] + SLOTX[2]) / 2, ROWY), 44), eq(((SLOTX[2] + SLOTX[3]) / 2, ROWY), 44)
        self.play(*[m.rim.animate.set_stroke(GREEN, 4, 0.8) for m in (liq, ina, nb)], FadeIn(e1, scale=0.6), FadeIn(e2, scale=0.6), run_time=0.8)
        self.finish()


# =================================================================== s13 dye
def row_world():
    """the row as at the end of s12; returns dict"""
    d = {}
    c0 = slot_cell(0)
    g0 = c0.build()
    lines, ends = c0.cables()
    rim0 = c0.rim(GREEN, 5, 1.0)
    g0.body.set_fill(CYTO, 0.07)
    g0.nuc.set_fill(PURPLE, 0.2)
    g0.mem.set_stroke(CYAN, 6, opacity=0.5)
    d["c0"] = VGroup(g0, rim0, lines, ends)
    d["g0"] = g0
    d["cells"] = [d["c0"]]
    d["gs"] = [g0]
    for i in (1, 2, 3):
        r = row_cell(i, GREEN, 0.8)
        d["cells"].append(r)
        d["gs"].append(r.g)
    d["labs"] = VGroup(row_label("active Rho", 0, ORANGE), row_label("liquid only", 1), row_label("inactive Rho", 2), row_label("uninjected\nneighbor", 3))
    d["d0"] = Swarm(dots(10, 0.08, ORANGE), c0.sample(10, np.random.default_rng(121), 0.7), lambda P: c0.inside(P, 0.85), speed=0.4, seed=121)
    c2 = slot_cell(2)
    d["d2"] = Swarm(dots(10, 0.08, DOTGREY), c2.sample(10, np.random.default_rng(122), 0.7), lambda P: c2.inside(P, 0.85), speed=0.4, seed=122)
    return d


class S13GradDye(Base):
    def construct(self):
        badge = add_badge(self, 3)
        d = row_world()
        e1, e2 = eq(((SLOTX[1] + SLOTX[2]) / 2, ROWY), 44), eq(((SLOTX[2] + SLOTX[3]) / 2, ROWY), 44)
        self.add(*d["cells"], d["labs"], d["d0"], d["d2"], e1, e2)
        # failure case: the liquid-only cell sprouts cables of its own
        c1 = slot_cell(1)
        lines, ends = c1.cables(vs=(-0.7, 0.55, 0.75), slope=0.08)
        frame = DashedVMobject(Polygon(*[P3(p) for p in c1.ring(1.12)]).set_stroke(RED, 4), num_dashes=40)
        bad = T("not the protein", 28, RED).move_to([SLOTX[1], 2.4, 0])
        self.at("if they change")
        self.play(FadeOut(e1), FadeOut(e2), LaggedStart(*[Create(l) for l in lines], lag_ratio=0.2), FadeIn(ends), Create(frame), FadeIn(bad), run_time=1.0)
        self.at("credit")
        self.play(FadeOut(lines), FadeOut(ends), FadeOut(frame), FadeOut(bad), run_time=0.8)
        # marker dye in every needle
        needles = []
        for i in (0, 1, 2):
            tip = np.array([SLOTX[i] + 0.85, 1.2])
            needles.append(needle(P3(tip), 30, L=2.4, w=0.28, taper=0.8, ndots=3, dotr=0.045, dcolor=YELLOW))
        md = T("marker dye", 32, YELLOW).move_to([0.5, 3.05, 0])
        self.at("mark or dye")
        self.play(*[FadeIn(n, shift=DR * 0.4) for n in needles], FadeIn(md), run_time=0.7)
        self.at("in every needle")
        self.play(*[n[0].animate.set_fill(YELLOW, 0.45) for n in needles], run_time=0.5)
        self.at("which cells were")
        self.play(*[d["gs"][i].body.animate.set_fill(YELLOW, 0.3) for i in (0, 1, 2)], run_time=0.8)
        self.at("only those are scored")
        cm = [check_mark((SLOTX[i] - 0.25, 1.85)) for i in (0, 1, 2)]
        self.play(LaggedStart(*[GrowFromCenter(c) for c in cm], lag_ratio=0.35), run_time=1.2)
        self.finish()


# =================================================================== s14 flood
class S14GradFlood(Base):
    def construct(self):
        badge = add_badge(self, 3)
        d = row_world()
        # the single Rho cell: the first row cell grows back to a flat cell, the others clear
        grp = VGroup(d["c0"])
        self.add(*d["cells"], d["labs"], d["d0"], d["d2"])
        sc = F3.a / slot_cell(0).a
        self.play(*[FadeOut(d["cells"][i]) for i in (1, 2, 3)], FadeOut(d["labs"]), d["d0"].alpha.animate.set_value(0.0), d["d2"].alpha.animate.set_value(0.0),
                  grp.animate.rotate(-np.pi / 2, about_point=P3(slot_cell(0).c)).scale(sc, about_point=P3(slot_cell(0).c)).shift(P3(F3.c - slot_cell(0).c)),
                  run_time=1.2)
        for k in (1, 2, 3):
            self.remove(d["cells"][k])
        self.add(tag())
        # gauge
        gx, gb, gh = 5.2, -2.6, 4.8
        N0, NMAX = 12, 130
        cnt = ValueTracker(N0)
        lev = lambda n: 0.25 + 0.72 * (1 - np.exp(-max(n - N0, 0) / 28.0)) if n > N0 else 0.25 * n / N0
        frame = Rectangle(width=0.6, height=gh).set_stroke(TEXT, 3).move_to([gx, gb + gh / 2, 0])
        bar = always_redraw(lambda: Rectangle(width=0.5, height=max(0.02, gh * lev(cnt.get_value()))).set_fill(ORANGE, 1).set_stroke(width=0)
                            .move_to([gx, gb + max(0.02, gh * lev(cnt.get_value())) / 2, 0]))
        mark = Line([gx - 0.55, gb + gh * 0.25, 0], [gx + 0.55, gb + gh * 0.25, 0]).set_stroke(DOTGREY, 6)
        nl = T("normal", 28, TEXT).move_to([gx - 1.45, gb + gh * 0.25, 0])
        self.add(frame, bar, mark, nl)
        # needle and dots
        cell = F3
        u = uvec(20)
        tipN = np.array([1.3, 0.6])
        nd = needle(P3(tipN) + u * 1.0, 20, L=2.6, w=0.3, taper=0.9, ndots=4, dotr=0.05)
        self.add(nd)
        rng = np.random.default_rng(131)
        pos = np.tile(tipN, (NMAX, 1)).astype(float)
        pos[:N0] = cell.sample(N0, rng, 0.8)
        dd = Swarm(dots(NMAX, 0.08, ORANGE), pos, lambda P: cell.inside(P, 0.9), speed=1.3, seed=131, count=cnt,
                   v0=rng.normal(size=(NMAX, 2)) * 0.5)
        self.add(dd)
        self.play(nd.animate.shift(-u * 1.0), run_time=0.6)
        self.at("flood a cell")
        self.play(cnt.animate.set_value(NMAX), nd[2].animate.set_opacity(0.1), run_time=2.9, rate_func=linear)
        q = T("?", 120, RED, weight=BOLD).move_to(P3(F3.c))
        q.layout_ok = True
        self.at("unnatural effects")
        self.play(FadeIn(q), run_time=0.4)
        self.wait(0.7)
        self.play(FadeOut(q), run_time=0.5)
        self.finish()


# =================================================================== s15 block
class S15GradBlock(Base):
    def construct(self):
        badge = add_badge(self, 3)
        w = pair_state()
        self.add(w["L"], w["R"], tag())
        # blocking-Rac dots with an X on each
        uR = uvec(78)
        tipR = np.array([3.9, 0.9])
        ndR = needle(P3(tipR) + uR * 1.0, 78, L=1.2, w=0.3, taper=0.9, ndots=3, dotr=0.05, dcolor=SKY)
        self.at("so test the reverse")
        self.add(ndR)
        self.play(FadeIn(ndR, shift=uR * 0.5), run_time=0.8)
        self.at("blocking form")
        self.play(ndR.animate.shift(-uR * 1.0), run_time=0.5)
        cnt = ValueTracker(0)
        rng = np.random.default_rng(141)
        xs_ = []
        for _ in range(8):
            d_ = Dot(radius=0.14, color=SKY)
            x_ = VGroup(Line(P3((-0.07, -0.07)), P3((0.07, 0.07))), Line(P3((-0.07, 0.07)), P3((0.07, -0.07)))).set_stroke(BG, 3)
            xs_.append(VGroup(d_, x_))
        dR = Swarm(xs_, np.tile(tipR, (8, 1)), lambda P: CR.inside(P, 0.88), speed=0.4, seed=141, count=cnt, v0=rng.normal(size=(8, 2)) * 0.4)
        self.add(dR)
        lb = T("blocking Rac", 28, SKY).move_to([CR.c[0], -2.35, 0])
        self.play(cnt.animate.set_value(8), ndR[2].animate.set_opacity(0.1), FadeIn(lb), run_time=0.7, rate_func=linear)
        self.play(ndR.animate.shift(uR * 1.0), run_time=0.4)
        # growth signals arrive from outside at both
        self.at("growth signals")
        lam = ValueTracker(0.0)
        S, E = [], []
        for c in (CL, CR):
            th = np.linspace(np.radians(20), np.radians(85), 7)
            for t_ in th:
                p = c.world([[1.06 * np.cos(t_), 1.06 * np.sin(t_)]])[0]
                E.append(p)
                S.append(p + np.array([0.3 * np.cos(t_), 1.5]))
        sig = Binder([Dot(radius=0.09, color=WHITE_) for _ in E], S, E, lam, wob=0.0)
        self.add(sig)
        self.play(lam.animate.set_value(1.0), run_time=0.7, rate_func=linear)
        # the stain reveals the result
        fr = CL.frill()
        self.at("from making ruffles")
        sL = T("signals alone", 28, TEXT).move_to([CL.c[0], -2.35, 0])
        sR = T("signals + blocked Rac", 28, TEXT).move_to([CR.c[0], -2.35, 0])
        self.play(Create(fr), w["L"].rim.animate.set_stroke(GREEN, 5, 1.0), w["R"].rim.animate.set_stroke(GREEN, 3, 0.6),
                  FadeIn(sL), swap(lb, sR, run_time=0.8), run_time=1.2)
        self.at("the cells own")
        s = ValueTracker(0.0)

        def mk_hl():
            v = s.get_value()
            if v <= 0 or v >= 1:
                return VMobject()
            th = np.linspace(2 * np.pi * v - 0.5, 2 * np.pi * v + 0.5, 30)
            pts = CR.world(np.stack([1.0 * np.cos(th) * CR.edge(th), 1.0 * np.sin(th) * CR.edge(th)], -1))
            return poly(pts, WHITE_, 9)
        hl = always_redraw(mk_hl)
        self.add(hl)
        self.play(s.animate.set_value(1.0), run_time=1.4, rate_func=linear)
        self.finish()


# =================================================================== s16 enabled
class S16GradEnabled(Base):
    def construct(self):
        badge = add_badge(self, 3)
        w = pair_state()
        for k in "LR":
            w[k].rim.set_stroke(GREEN, 3, 0.6)
        fr = CL.frill()
        w["L"].rim.set_stroke(GREEN, 5, 1.0)
        sL = T("signals alone", 28, TEXT).move_to([CL.c[0], -2.35, 0])
        sR = T("signals + blocked Rac", 28, TEXT).move_to([CR.c[0], -2.35, 0])
        old = VGroup(w["L"], w["R"], fr, sL, sR)
        self.add(old)
        cx = [-4.2, -0.4, 3.3]
        cy = -0.3
        # 1. a protein passes through the nuclear pore
        ring = Circle(radius=1.2).set_stroke(PURPLE, 6).set_fill(PURPLE, 0.35).move_to(P3((cx[0], cy)))
        pore = Rectangle(width=0.22, height=0.4).set_fill(BG, 1).set_stroke(PURPLE, 3).move_to(P3((cx[0] - 1.2, cy)))
        pr = ValueTracker(0.0)
        pdot = always_redraw(lambda: Dot(P3((cx[0] - 2.4 + 1.9 * pr.get_value(), cy)), radius=0.14, color=ORANGE))
        o1 = VGroup(ring, pore)
        l1 = T("nuclear\nentry", 28, TEXT, line_spacing=0.8).move_to([cx[0], -2.85, 0])
        self.at("also helped")
        self.play(AnimationGroup(FadeOut(old, run_time=0.4), Succession(Wait(0.4), AnimationGroup(GrowFromCenter(o1), FadeIn(l1), run_time=0.6))))
        self.add(pdot)
        self.at("enter the nucleus")
        self.play(pr.animate.set_value(1.0), run_time=1.4, rate_func=linear)
        # 2. oocyte whose nucleus breaks down into chromosomes
        oo = Circle(radius=1.6).set_stroke(CYAN, 5).set_fill(CYTO, 0.22).move_to(P3((cx[1], cy)))
        bn = Circle(radius=0.75).set_stroke(PURPLE, 5).set_fill(PURPLE, 0.45).move_to(P3((cx[1] + 0.1, cy + 0.1)))
        nd2 = needle(P3((cx[1] + 1.1, cy + 0.9)), 30, L=1.6, w=0.25, taper=0.7, ndots=0)
        rng = np.random.default_rng(151)
        chs = VGroup(*[RoundedRectangle(corner_radius=0.05, width=0.1, height=0.4).set_fill(PURPLE, 1).set_stroke(width=0)
                       .rotate(rng.uniform(0, np.pi)).move_to(P3((cx[1] + 0.1, cy + 0.1))) for _ in range(8)])
        tgt = [(cx[1] + 0.1 + 0.55 * np.cos(a), cy + 0.1 + 0.55 * np.sin(a)) for a in rng.uniform(0, 2 * np.pi, 8)]
        l2 = T("division\ntrigger", 28, TEXT, line_spacing=0.8).move_to([cx[1], -2.85, 0])
        self.at("a trigger for")
        self.play(GrowFromCenter(VGroup(oo, bn)), FadeIn(nd2), FadeIn(l2), run_time=0.8)
        self.at("division")
        chs.set_opacity(0)
        self.add(chs)
        self.play(bn.animate.set_fill(PURPLE, 0.0).set_stroke(PURPLE, 2, opacity=0.0),
                  *[c.animate.set_opacity(1.0).move_to(P3(t_)) for c, t_ in zip(chs, tgt)], run_time=0.8)
        # 3. checkpoint: chromosomes line up at the middle, a gate beside them
        dc = Circle(radius=1.3).set_stroke(CYAN, 4).set_fill(CYTO, 0.22).move_to(P3((cx[2], cy)))
        al = ValueTracker(0.0)
        rng2 = np.random.default_rng(152)
        sc0 = [(cx[2] + rng2.uniform(-0.8, 0.8), cy + rng2.uniform(-0.8, 0.8)) for _ in range(6)]
        ch3 = always_redraw(lambda: VGroup(*[RoundedRectangle(corner_radius=0.05, width=0.5, height=0.12).set_fill(PURPLE, 1).set_stroke(width=0)
                                            .move_to(P3((sc0[k][0] * (1 - al.get_value()) + cx[2] * al.get_value(),
                                                         sc0[k][1] * (1 - al.get_value()) + (cy + (k - 2.5) * 0.28) * al.get_value()))) for k in range(6)]))
        gate = VGroup(Line(P3((cx[2] + 1.9, cy - 0.5)), P3((cx[2] + 1.9, cy + 0.6))), Line(P3((cx[2] + 2.3, cy - 0.5)), P3((cx[2] + 2.3, cy + 0.6))),
                      Line(P3((cx[2] + 1.9, cy + 0.6)), P3((cx[2] + 2.3, cy + 0.6)))).set_stroke(TEXT, 5)
        l3 = T("checkpoint", 28, TEXT).move_to([cx[2], -2.85, 0])
        self.at("and a checkpoint")
        self.play(GrowFromCenter(dc), FadeIn(ch3), FadeIn(gate), FadeIn(l3), run_time=0.8)
        self.at("chromosome sorting")
        self.play(al.animate.set_value(1.0), run_time=1.2, rate_func=linear)
        pdot.clear_updaters()
        ch3.clear_updaters()
        rest = VGroup(o1, pdot, l1, oo, bn, chs, nd2, l2, dc, ch3, gate, l3)
        self.play(AnimationGroup(FadeOut(rest, run_time=0.4), Succession(Wait(0.3), FadeIn(std_cell().build(), run_time=0.4))))
        self.finish()


# =================================================================== s17 close
class S17Close(Base):
    def construct(self):
        k = ValueTracker(0.0)

        def cd():
            kk, sc = k.get_value(), 1 - 0.22 * k.get_value()
            return Cell(C0[0] + (3.4 - C0[0]) * kk, C0[1], A0 * sc, B0 * sc)
        cellm = always_redraw(lambda: cd().build())
        one = Swarm([Dot(radius=0.11, color=ORANGE)], [[1.8, -0.35]], lambda P: cd().inside(P, 0.9), speed=0.4, seed=161)
        u = uvec(NDEG)
        nd = needle(P3(PM - u[:2] * 0.9), NDEG, L=3.2, w=0.3, taper=1.0, ndots=0)
        badge = add_badge(self, 3)
        self.add(cellm, one, nd)
        lad = HopLadder([dict(level=l, title=t) for l, t in zip(LEVELS, ["A shot for one cell", "A needle crosses the membrane",
                                                                         "Rho builds cables, Rac ruffles", "Controls and dose keep it honest"])],
                        here=3, x=-5.7, y_bottom=-2.9, spacing=1.55, text_w=5.1)
        for t_ in lad.texts:
            t_.set_opacity(0)
        lad.save_state()
        lad.scale(0.38, about_point=lad.get_corner(UL))
        lad.shift(P3((-6.2, 3.45)) - lad.get_corner(UL))
        lad.set_opacity(0)
        tg = tag()
        self.add(tg)
        self.at("microinjection")
        self.remove(badge, badge.name)
        self.add(lad)
        self.play(nd.animate.shift(u * 2.0), lad.animate.restore(), k.animate.set_value(1.0), run_time=1.1)
        self.remove(nd)
        self.play(lad.texts[0].animate.set_opacity(1.0), run_time=0.3)
        self.at("what")
        self.play(lad.texts[1].animate.set_opacity(1.0), run_time=0.4)
        self.at("does")
        self.play(lad.texts[2].animate.set_opacity(1.0), run_time=0.4)
        self.at("putting")
        self.play(lad.texts[3].animate.set_opacity(1.0), run_time=0.4)
        self.finish()


class S18End(EndCard):
    LINE = "Microinjection tests what a molecule does\nby putting it inside one living cell and watching."
