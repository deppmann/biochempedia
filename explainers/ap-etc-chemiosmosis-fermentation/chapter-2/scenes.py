"""Chapter 2: When Oxygen Runs Out.

COLOUR MAP (CHAPTERS.md, shared with chapter 1): YELLOW electrons; BLUE protons; GREEN the chain's carriers
(unlabelled blocks); TEAL ATP synthase and ATP; PURPLE NAD+/NADH tokens; ORANGE oxygen; RED blocks and
"jammed"; GREY membranes, cytosol outline, CO2 bubbles; GOLD title rule and the predict card; TEXT neutral
labels and products.

One world: a cytosol with a glycolysis wheel on the left, the chapter 1 membrane strip small on the right,
PURPLE tokens looping between them. Every cartoon, gauge and counter is schematic and labelled so where it
carries a claim. The only numbers are the lesson's own: about 30 and 2 ATP per glucose, 30 / 2 = 15.
No molecular structures, no LaTeX.
"""
from bp_style import *
from bp_parts import countdown, fit_text

ORANGE = "#F2A154"
PURPLE = "#B58CD9"

WX, WY, WR = -4.9, 0.35, 1.35                                   # glycolysis wheel
LOOP_L = dict(xa=-3.25, xb=0.05, ytop=1.9, ybot=-1.65, ymid=WY)  # long loop: wheel <-> chain
LOOP_S = dict(xa=-3.25, xb=-2.1, ytop=0.85, ybot=-0.15, ymid=WY)  # short loop: wheel <-> pyruvate
STRIP_X = 3.75
MUD = ["#3a2f26", "#2f2720", "#251f1a"]


def label(s, x, y, size=28, color=TEXT):
    return T(s, size, color).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28, z=30):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width + .45, height=t.height + .30, corner_radius=.12, stroke_color=color,
                         stroke_width=2.5, fill_color=BG, fill_opacity=1).move_to(t)
    g = VGroup(r, t)
    g.set_z_index(z)
    return g


def chip_op(c, o, fill=.16):
    c[0].set_stroke(opacity=o)
    c[0].set_fill(opacity=fill * o)
    c[1].set_opacity(o)


# ---------------------------------------------------------------- motion helpers
def drift(dots, amp=.045):
    for i, d in enumerate(dots):
        d.home = d.get_center().copy()
        d.phase = i * 1.7
        d.clock = 0.0

        def move(m, dt):
            m.clock += dt
            m.move_to(m.home + np.array([amp * np.sin(m.clock * .8 + m.phase), .8 * amp * np.sin(m.clock * .65 + m.phase), 0]))
        d.add_updater(move)
    return dots


def path_dots(pts, n, color, speed, gate, radius=.09):
    P = [np.array([x, y, 0.]) for x, y in pts]
    L = [np.linalg.norm(P[i + 1] - P[i]) for i in range(len(P) - 1)]
    tot = sum(L)
    g = VGroup()
    for k in range(n):
        d = Dot(radius=radius, color=color)
        d.u = k / n

        def f(m, dt):
            q = gate()
            m.u = (m.u + dt * speed * q / tot) % 1.0
            dd = m.u * tot
            for i in range(len(L)):
                if dd <= L[i]:
                    m.move_to(P[i] + (P[i + 1] - P[i]) * dd / max(L[i], 1e-6))
                    break
                dd -= L[i]
            m.set_opacity(q)
        d.add_updater(f)
        f(d, 0)
        g.add(d)
    return g


class Spawner(VGroup):
    """ATP chips that drift out of a source and fade, gated by a tracker (rate 0 = none)."""
    def __init__(self, spots, rate, drop=(0, -.3), text="ATP", color=TEAL, size=24):
        super().__init__()
        self.rate = rate
        for k, (x, y) in enumerate(spots):
            c = chip(text, color, size, pad=.12)
            c.p0 = np.array([x, y, 0.])
            c.t = k / len(spots)
            c.add_updater(lambda m, dt, drop=drop: self._upd(m, dt, drop))
            chip_op(c, 0)
            self.add(c)

    def _upd(self, m, dt, drop):
        r = self.rate.get_value()
        m.t = (m.t + dt * .35 * r) % 1.0
        m.move_to(m.p0 + np.array([drop[0], drop[1], 0.]) * m.t)
        chip_op(m, r * float(np.sin(np.pi * m.t)))


# ---------------------------------------------------------------- loop of tokens
def rect_pts(r):
    return [(r['xa'], r['ymid']), (r['xa'], r['ytop']), (r['xb'], r['ytop']), (r['xb'], r['ybot']),
            (r['xa'], r['ybot']), (r['xa'], r['ymid'])]


def _segs(r):
    P = [np.array([x, y, 0.]) for x, y in rect_pts(r)]
    L = [np.linalg.norm(P[i + 1] - P[i]) for i in range(5)]
    return P, L


def pos(r, u):
    P, L = _segs(r)
    tot = sum(L)
    d0 = (u % 1.0) * tot
    d = d0
    p = P[0]
    for i in range(5):
        if d <= L[i]:
            p = P[i] + (P[i + 1] - P[i]) * d / L[i]
            break
        d -= L[i]
    loaded = (.5 * L[0] <= d0 < L[0] + L[1])
    return p, loaded


def u_at(r, idx):
    _, L = _segs(r)
    return sum(L[:idx]) / sum(L)


class Token(VGroup):
    def __init__(self):
        ring = Circle(radius=.21, color=PURPLE, stroke_width=5, fill_color=PURPLE, fill_opacity=.18)
        d = VGroup(Dot(radius=.065, color=YELLOW).shift(LEFT * .08), Dot(radius=.065, color=YELLOW).shift(RIGHT * .08))
        super().__init__(ring, d)
        self.ring, self.d = ring, d
        self.show = ValueTracker(1.0)
        self.ovr = ValueTracker(-1.0)
        self.u = ValueTracker(0.0)
        self.clock = 0.0
        self.k = 0
        self.loaded = 0.0

    def refresh(self, vis):
        s = self.show.get_value() * vis
        self.ring.set_stroke(opacity=s)
        self.ring.set_fill(opacity=.18 * s)
        self.d.set_fill(opacity=self.loaded * s)


class Loop:
    def __init__(self, n=5, speed=0.11, offset=0.0):
        self.speed = ValueTracker(speed)
        self.morph = ValueTracker(0.0)
        self.jam = ValueTracker(0.0)
        self.jit = ValueTracker(0.0)
        self.vis = ValueTracker(1.0)
        self.toks = VGroup(*[Token() for _ in range(n)])
        for k, t in enumerate(self.toks):
            t.k = k
            t.u.set_value((k / n + offset) % 1.0)
            t.add_updater(self._upd)
            self._upd(t, 0)
        self.toks.set_z_index(10)

    def _upd(self, t, dt):
        t.clock += dt
        sp = self.speed.get_value()
        if sp and dt:
            t.u.set_value((t.u.get_value() + dt * sp) % 1.0)
        u = t.u.get_value()
        m = self.morph.get_value()
        pl, fl = pos(LOOP_L, u)
        ps, _ = pos(LOOP_S, u)
        p = (1 - m) * pl + m * ps
        j = self.jam.get_value()
        if j > 0:
            slot = np.array([LOOP_L['xb'] - .6 * t.k, LOOP_L['ytop'], 0.])
            p = (1 - j) * p + j * slot
        jt = self.jit.get_value()
        if jt:
            p = p + jt * np.array([np.sin(7 * t.clock + t.k), np.cos(6 * t.clock + 2 * t.k), 0.])
        t.move_to(p)
        ld = 1.0 if fl else 0.0
        o = t.ovr.get_value()
        if o >= 0:
            ld = o
        t.loaded = max(ld, min(1.0, 2 * j))
        t.refresh(self.vis.get_value())


# ---------------------------------------------------------------- wheel
class Wheel:
    """Glycolysis: one straight path, glucose at the top to two pyruvates below. `spin` is its speed; each molecule
    runs down once and parts in two halfway. `ring` is the arrow."""
    X = WX - 1.05
    Y0, Y1 = 1.72, -.28

    def __init__(self):
        self.spin = ValueTracker(1.0)
        self.ring = Arrow([self.X, self.Y0, 0], [self.X, self.Y1, 0], buff=0, color=GREY, stroke_width=6,
                          tip_length=.24, max_tip_length_to_length_ratio=.3)
        self.ends = VGroup(label("glucose", self.X + .12, self.Y0 + .3, 24), label("2 pyruvate", self.X + .3, self.Y1 - .3, 24))
        self.dots = VGroup(*[VGroup(Dot(radius=.1, color=TEXT), Dot(radius=.1, color=TEXT)) for _ in range(3)])
        self.dots.clock = 0.0

        def run(m, dt):
            m.clock += dt * .2 * self.spin.get_value()
            for k, g in enumerate(m):
                u = (m.clock + k / 3) % 1.0
                y = self.Y0 - .05 + (self.Y1 + .3 - self.Y0) * u
                d = .15 * smooth(max(0.0, min(1.0, (u - .42) / .16)))
                op = min(1.0, u * 9, (1 - u) * 9)
                g[0].move_to([self.X - d, y, 0]).set_opacity(op)
                g[1].move_to([self.X + d, y, 0]).set_opacity(op)
        self.dots.add_updater(run)
        run(self.dots, 0)
        self.name = label("glycolysis", WX + .42, WY + .42, 28)
        self.all = VGroup(self.ring, self.ends, self.dots, self.name)


# ---------------------------------------------------------------- the membrane strip
class Strip:
    def __init__(self, cx=STRIP_X, cy=0.0, s=1.0, acceptor="oxygen", labels=False, chip_dy=1.9,
                 rows=(.72, 1.25, 1.78), run=1.0, n_cols=8, below=True):
        bs = min(s, 1.3)
        self.cx, self.cy, self.s = cx, cy, s
        self.run = ValueTracker(run)
        g = lambda: self.run.get_value()
        self.band = Rectangle(width=5.6 * s, height=.5, color=GREY, stroke_width=2, fill_color=GREY,
                              fill_opacity=.18).move_to([cx, cy, 0])
        self.bx = [cx + d * s for d in (-1.85, -.75, .35)]
        self.blocks = VGroup(*[RoundedRectangle(width=.8 * bs, height=.85 * bs, corner_radius=.12, color=GREEN,
                                                fill_color=GREEN, fill_opacity=.65, stroke_width=3).move_to([x, cy, 0])
                               for x in self.bx])
        self.sx = cx + 1.75 * s
        ch = RoundedRectangle(width=.55, height=.9, corner_radius=.15, color=TEAL, fill_color=TEAL, fill_opacity=.38)
        slit = Rectangle(width=.18, height=.9, stroke_width=0, fill_color=BG, fill_opacity=1)
        head = Ellipse(width=1.5, height=.8, color=TEAL, fill_color=TEAL, fill_opacity=.48).move_to([self.sx, cy - .9, 0])
        ch.move_to([self.sx, cy, 0])
        slit.move_to(ch)
        self.synth = VGroup(ch, slit, head)
        self.chip_pos = np.array([cx - .3 * s, cy - chip_dy, 0.])
        self.acc = chip(acceptor, ORANGE if acceptor == "oxygen" else TEXT, 28).move_to(self.chip_pos)
        xs = cx + np.linspace(-2.25, 2.25, n_cols) * s
        self.crowd = VGroup(*[Dot([x, cy + r, 0], radius=.09, color=BLUE) for r in rows for x in xs])
        drift(self.crowd)
        self.few = VGroup(*[Dot([cx + a * s, cy + b, 0], radius=.09, color=BLUE)
                            for a, b in ((-2.4, -1.1), (-2.1, -2.2), (-1.3, -2.6))]) if below else VGroup()
        drift(self.few)
        self.labels = VGroup()
        if labels:
            self.labels.add(label("intermembrane space", cx, cy + 2.72, 24), label("matrix", cx, cy - 2.85, 24),
                            label("ATP synthase", self.sx, cy - 1.62, 24, TEAL))
        top = cy + rows[-1] - .2
        self.elec = path_dots([(self.bx[0], cy), (self.bx[1], cy), (self.bx[2], cy), (cx + .1 * s, cy - .9),
                               (self.chip_pos[0], self.chip_pos[1] + .45)], 3, YELLOW, 1.8, g, .08)
        self.pump = VGroup(path_dots([(self.bx[0], cy - .3), (self.bx[0], top)], 2, BLUE, 1.2, g),
                           path_dots([(self.bx[2], cy - .3), (self.bx[2], top)], 2, BLUE, 1.2, g))
        self.back = path_dots([(self.sx, top), (self.sx, cy - .75)], 3, BLUE, 1.1, g)
        self.flows = VGroup(self.elec, self.pump, self.back)
        self.static = VGroup(self.band, self.blocks, self.synth)

    def all_static(self):
        return VGroup(self.band, self.blocks, self.synth, self.acc, self.crowd, self.few, self.labels)


def pile_dots(strip, scale=1.0):
    """Yellow dots stuck on the blocks (the jam)."""
    g = VGroup()
    for x in strip.bx:
        for dx, dy in ((-.16, .1), (.16, -.1)):
            g.add(Dot([x + dx, strip.cy + dy, 0], radius=.08, color=YELLOW))
    return g


# ---------------------------------------------------------------- the carried world
class Counter:
    def __init__(self, nad=1.0):
        self.nad = ValueTracker(nad)
        self.name = T("empty NAD+\n(schematic)", 24, PURPLE).move_to([-5.0, -2.3, 0])
        self.frame = Rectangle(width=2.6, height=.3, color=PURPLE, stroke_width=2).move_to([-5.0, -2.85, 0])
        self.fill = Rectangle(width=2.5, height=.22, stroke_width=0, fill_color=PURPLE, fill_opacity=.9)

        def upd(m):
            m.stretch_to_fit_width(max(.001, 2.5 * self.nad.get_value()))
            m.align_to(self.frame.get_left() + RIGHT * .05, LEFT)
            m.set_y(self.frame.get_y())
        self.fill.add_updater(upd)
        upd(self.fill)
        self.all = VGroup(self.name, self.frame, self.fill)


DROP = [(LOOP_L['xb'], LOOP_L['ytop'] - .1), (.66, 1.0), (.66, -.75), (1.46, -.3)]


def drop_line():
    v = VMobject(color=YELLOW, stroke_width=3).set_points_as_corners([[x, y, 0] for x, y in DROP])
    return DashedVMobject(v, num_dashes=22).set_opacity(.75).set_fill(opacity=0)


class World:
    def __init__(self, strip_labels=False, loop_speed=.11, run=1.0, oxygen=True, atp=True, counter=False,
                 veil=0.0, drop=True, n=5):
        self.cyto = VGroup(RoundedRectangle(width=7.1, height=5.8, corner_radius=.5, color=GREY, stroke_width=3,
                                            fill_color=GREY, fill_opacity=.04).move_to([-3.2, -.25, 0]),
                           label("cytosol", -1.3, -2.75, 24))
        self.wheel = Wheel()
        self.strip = Strip(labels=strip_labels, run=run)
        self.loop = Loop(n=n, speed=loop_speed)
        self.oxygen = oxygen
        self.veil = Rectangle(width=6.2, height=6.6, stroke_width=0, fill_color=BG, fill_opacity=veil).move_to([STRIP_X, 0, 0])
        self.veil.set_z_index(20)
        self.veil.layout_ok = True
        # 26 Dec: the chain sits in a mitochondrion's inner membrane; only electrons cross, by a shuttle
        self.mito = VGroup(
            RoundedRectangle(width=5.6, height=5.7, corner_radius=.9, color=GREY, stroke_width=3,
                             fill_color=GREY, fill_opacity=.05).move_to([3.75, -.4, 0]),
            label("mitochondrion", 5.2, 2.78, 24),
            label("intermembrane space", 3.75, 2.12, 24, GREY),
            label("matrix", 5.5, -2.85, 24, GREY),
            label("inner membrane", 2.45, -.66, 24),
            T("shuttle carries\nelectrons in", 24, YELLOW, line_spacing=.8).move_to([-1.4, -.4, 0]) if drop else VGroup())
        self.shuttle = T("shuttle carries\nelectrons in", 24, YELLOW, line_spacing=.8).move_to([-1.4, -.4, 0])
        self.counter = Counter()
        self.counter_on = counter
        rate = ValueTracker(1.0)
        self.atp = Spawner([(WX - .55, -1.25), (WX + .55, -1.25)], rate, drop=(0, -.3))
        rate.add_updater(lambda m: m.set_value(self.wheel.spin.get_value()))
        self.atp_rate = rate
        self.use_atp = atp
        self.drop = drop_line() if drop else VGroup()
        self.hop = path_dots(DROP, 2, YELLOW, 1.8,
                             lambda: min(1.0, self.loop.speed.get_value() * 12), .07) if drop else VGroup()

    def left(self):
        return [self.cyto, self.wheel.all]

    def right(self):
        s = self.strip
        parts = [self.mito, s.band, s.blocks, s.synth, s.crowd, s.few, s.labels]
        if self.oxygen:
            parts.append(s.acc)
        return parts

    def add_to(self, scene, loop=True):
        for m in self.left() + self.right():
            scene.add(m)
        scene.add(self.strip.flows, self.veil, self.atp, self.atp_rate)
        if self.use_atp is False:
            self.atp_rate.suspend_updating()
        if loop:
            scene.add(self.loop.toks)
        if self.counter_on:
            scene.add(self.counter.all)
        if self.drop:
            scene.add(self.drop, self.hop)


def question_box(z=40):
    t = T("Pyruvate takes the electrons back. What does the cell gain?", 30, GOLD).move_to([0, 3.3, 0])
    r = RoundedRectangle(width=t.width + .5, height=t.height + .3, corner_radius=.15, stroke_color=GOLD, stroke_width=2.5,
                         fill_color=BG, fill_opacity=1).move_to(t)
    g = VGroup(r, t)
    g.set_z_index(z)
    return g


def pyruvate_stack(op=1.0):
    g = VGroup(chip("pyruvate", TEXT, 24).move_to([-.75, .85, 0]), chip("pyruvate", TEXT, 24).move_to([-.75, -.15, 0]))
    return g


def jam_world(scene):
    """The held frame of the jammed muscle (end of s06 / s07 / s08): returns the pieces."""
    w = World(counter=True, run=0.0, oxygen=False, loop_speed=0.0, veil=.62, drop=False)
    w.loop.jam.set_value(1.0)
    w.wheel.spin.set_value(0.0)
    w.counter.nad.set_value(0.0)
    w.add_to(scene)
    pile = pile_dots(w.strip)
    pile.set_z_index(25)
    jam = stamp("jammed", w.strip.chip_pos[0], w.strip.chip_pos[1], RED, 28, z=30)
    scene.add(pile, jam)
    return w, pile, jam


# ---------------------------------------------------------------- scenes
class S00Title(TitleCard):
    TITLE = "When Oxygen Runs Out"
    LESSON = "The Electron Transport Chain, Chemiosmosis and Fermentation"

    def construct(self):
        brand = T(SITE_NAME, size=22, color=TEAL, weight=BOLD).move_to([0, 1.7, 0])
        brand.layout_ok = True
        lesson = T("The Electron Transport Chain,\nChemiosmosis and Fermentation", 22, GREY).move_to([0, .8, 0])
        title = T(self.TITLE, size=54, font=TITLE_FONT).move_to([0, -.35, 0])
        rule = Line([-1.2, -1.15, 0], [1.2, -1.15, 0], color=GOLD, stroke_width=4)
        self.play(FadeIn(brand), FadeIn(lesson), run_time=.25)
        self.play(FadeIn(title, shift=UP * .1), Create(rule), run_time=.5)
        self.wait(.75)
        self.play(FadeOut(VGroup(brand, lesson, title, rule)), run_time=.4)
        self.finish()


class S01Question(SpokenScene):
    def construct(self):
        H, K, A, Tt = [-4.7, 2.9, 0], [-3.0, .5, 0], [-5.0, -2.2, 0], [-3.9, -3.2, 0]
        leg = VGroup(Line(H, K, stroke_width=52, color=GREY), Line(K, A, stroke_width=40, color=GREY),
                     Line(A, Tt, stroke_width=28, color=GREY))
        for m in leg:
            m.set_cap_style(CapStyleType.ROUND)
            m.set_opacity(.55)
        muscle = Ellipse(width=1.5, height=3.2, color=TEXT, stroke_width=4, fill_color=TEXT, fill_opacity=.18)
        muscle.rotate(29 * DEGREES).move_to([-3.85, 1.7, 0])
        mname = label("leg muscle", -1.35, 2.25, 28)
        sch = label("(schematic)", -1.35, 1.82, 22, GREY)
        self.clock = 0.0

        def pulse(m, dt):
            self.clock += dt
            m.set_stroke(opacity=.55 + .45 * abs(np.sin(self.clock * 2.2)))
        muscle.add_updater(pulse)
        gl = label("oxygen (schematic)", 4.4, 3.35, 28, ORANGE)
        gframe = Rectangle(width=3.4, height=.36, color=ORANGE, stroke_width=3).move_to([4.4, 2.8, 0])
        gfill = Rectangle(width=3.3, height=.26, stroke_width=0, fill_color=ORANGE, fill_opacity=.85)
        gfill.align_to(gframe.get_left() + RIGHT * .05, LEFT).set_y(2.8)
        self.play(FadeIn(leg), FadeIn(gl), FadeIn(gframe), FadeIn(gfill), run_time=.8)
        self.at("leg muscle")
        self.add(muscle)
        self.play(FadeIn(mname), FadeIn(sch), run_time=.4)
        self.at("short of oxygen")
        low = Rectangle(width=.45, height=.26, stroke_width=0, fill_color=ORANGE, fill_opacity=.85)
        low.align_to(gframe.get_left() + RIGHT * .05, LEFT).set_y(2.8)
        self.play(Transform(gfill, low), run_time=1.3)
        self.at("turns pyruvate")
        pyr = chip("pyruvate", TEXT, 34).move_to([-.3, .3, 0])
        self.play(FadeIn(pyr, shift=RIGHT * .3), run_time=.5)
        self.at("into lactic acid")
        arrow = Arrow([1.15, .3, 0], [2.55, .3, 0], buff=0, color=TEXT, stroke_width=5)
        lac = chip("lactic acid", TEXT, 34).move_to([4.5, .3, 0])
        self.play(GrowArrow(arrow), FadeIn(lac, shift=RIGHT * .3), run_time=.8)
        self.at("makes no")
        tag = stamp("ATP made: none", 1.85, 1.55, TEAL, 30, z=5)
        self.play(FadeIn(tag, shift=DOWN * .15), run_time=.4)
        self.at("why does the cell bother")
        q = T("?", 170, GOLD, weight=BOLD).move_to([1.9, -1.9, 0])
        self.play(FadeIn(q, scale=.6), run_time=.5)
        bob0 = q.get_y()
        self.clock2 = 0.0

        def bobq(m, dt):
            self.clock2 += dt
            m.set_y(bob0 + .1 * np.sin(self.clock2 * 3))
        q.add_updater(bobq)
        self.finish()


class S02Shuttle(SpokenScene):
    def construct(self):
        w = World(loop_speed=0.0, run=0.0, drop=False, strip_labels=False)
        for t in w.loop.toks[1:]:
            t.show.set_value(0)
        tok = w.loop.toks[0]
        tok.u.set_value(0.0)
        tok.ovr.set_value(0.0)
        w.atp_rate.suspend_updating()
        w.atp_rate.set_value(0)
        self.add(w.strip.flows, w.veil, w.loop.toks)
        self.play(FadeIn(w.cyto), FadeIn(VGroup(w.wheel.ring, w.wheel.ends, w.wheel.name)), *[FadeIn(m) for m in w.right()], run_time=.8)
        self.add(w.wheel.dots)
        self.at("small shuttle")

        def lab_pos():
            x = tok.get_x()
            return tok.get_center() + np.array([.45 - (x + 3.25) / 3.3 * 1.05, .52, 0])
        lab = T("NAD+", 28, PURPLE).move_to(lab_pos())
        lab.add_updater(lambda m: m.move_to(lab_pos()))
        self.add(lab)
        self.wait(.2)
        self.at("picks up electrons")
        self.play(tok.ovr.animate.set_value(1.0), run_time=.7)
        self.at("becomes nadh")
        self.play(Transform(lab, T("NADH", 28, PURPLE).move_to(lab.get_center())), run_time=.5)
        self.at("a shuttle carries")
        drop = drop_line()
        self.play(tok.u.animate.set_value(u_at(LOOP_L, 2)), FadeIn(drop), FadeIn(w.shuttle), run_time=1.5, rate_func=smooth)
        self.at("at the chain")
        chain = label("chain", w.strip.bx[1], -1.1, 28, GREEN)
        self.play(FadeIn(chain), run_time=.5)
        self.at("drops them off")
        e1, e2 = Dot(radius=.075, color=YELLOW), Dot(radius=.075, color=YELLOW)
        e1.move_to(tok.get_center() + LEFT * .08)
        e2.move_to(tok.get_center() + RIGHT * .08)
        tgt = np.array([w.strip.bx[0] - .1, .1, 0.])
        self.play(tok.ovr.animate.set_value(0.0), *[MoveAlongPath(e, VMobject().set_points_as_corners([e.get_center()] + [np.array([x, y, 0.]) for x, y in DROP[1:]] + [tgt + d])) for e, d in ((e1, LEFT * .08), (e2, RIGHT * .08))], run_time=.9)
        self.play(Indicate(w.strip.blocks[0], color=YELLOW, scale_factor=1.06), FadeOut(e1), FadeOut(e2),
                  w.strip.run.animate.set_value(1.0), run_time=.5)
        self.at("leaves as")
        self.play(Transform(lab, T("NAD+", 28, PURPLE).move_to(lab.get_center())), run_time=.4)
        rt = max(.8, self.t_of("ready to go again") - .35 - self.elapsed())
        self.play(tok.u.animate.set_value(1.0), run_time=rt, rate_func=linear)
        tok.u.set_value(0.0)
        tok.ovr.set_value(-1.0)
        self.at("ready to go again")
        w.loop.speed.set_value(0.0)
        self.play(*[t.show.animate.set_value(1.0) for t in w.loop.toks[1:]], FadeOut(lab), FadeOut(chain),
                  w.loop.speed.animate.set_value(.11), run_time=.8)
        self.add(drop, w.hop)
        self.finish()


class S03Glycolysis(SpokenScene):
    def construct(self):
        w = World(loop_speed=.0, atp=True)
        w.atp_rate.suspend_updating()
        w.atp_rate.set_value(0)
        # two empty tokens waiting at the wheel's mouth
        toks = w.loop.toks
        toks[0].u.set_value(.045)
        toks[1].u.set_value(.975)
        for k, t in enumerate(toks[2:], 2):
            t.u.set_value(.2 + .22 * (k - 2))
        w.add_to(self)
        self.add(w.loop.toks)
        self.at("empty nad")
        need = T("needs NAD+", 23, PURPLE).move_to([WX + .36, WY - .08, 0])
        self.play(w.veil.animate.set_fill(opacity=.55), FadeIn(need), Indicate(toks[0], color=PURPLE), run_time=1.0)
        self.at("every glucose")
        self.play(Indicate(w.wheel.ends[0], color=TEXT, scale_factor=1.25), run_time=1.1)
        self.at("hands electrons to nad")
        toks[0].ovr.set_value(0.0)
        toks[1].ovr.set_value(0.0)
        self.play(toks[0].ovr.animate.set_value(1.0), toks[1].ovr.animate.set_value(1.0), run_time=.7)
        w.loop.speed.set_value(.07)
        self.wait(1.5)
        toks[0].ovr.set_value(-1.0)
        toks[1].ovr.set_value(-1.0)
        self.at("makes 2")
        a1 = chip("ATP", TEAL, 28).move_to([WX - .6, -1.45, 0])
        a2 = chip("ATP", TEAL, 28).move_to([WX + .6, -1.45, 0])
        self.play(FadeIn(a1, shift=DOWN * .2), FadeIn(a2, shift=DOWN * .2), run_time=.6)
        self.at("no empty shuttles")
        self.play(Indicate(need, color=PURPLE), run_time=1.0)
        self.at("no glycolysis")
        self.play(w.wheel.spin.animate.set_value(.12), FadeOut(a1), FadeOut(a2), run_time=1.2)
        self.finish()


def bacterium(cx=0.0, band_y=.95, s=1.3, acceptor="nitrate", labels=True):
    cell = RoundedRectangle(width=9.4, height=4.8, corner_radius=1.0, color=GREY, stroke_width=4, fill_color="#171a23",
                            fill_opacity=1).move_to([cx, band_y + .25 - 2.4, 0])
    cell.layout_ok = True   # the chain's blocks span the membrane on purpose
    st = Strip(cx=cx, cy=band_y, s=s, acceptor=acceptor, chip_dy=2.6, rows=(.6, 1.15, 1.7), run=0.0, below=False)
    for m in list(st.blocks.family_members_with_points()) + list(st.synth.family_members_with_points()):
        m.layout_ok = True   # membrane parts span the membrane on purpose
    return cell, st


def mud_layers():
    g = VGroup()
    for i, c in enumerate(MUD):
        r = Rectangle(width=13.8, height=1.05, stroke_width=0, fill_color=c, fill_opacity=1)
        r.move_to([0, -3.3 + 1.05 * (2 - i) - .0, 0]).shift(UP * (.0))
        g.add(r)
    g = VGroup(*[Rectangle(width=13.8, height=1.0, stroke_width=0, fill_color=c, fill_opacity=1)
                 .move_to([0, -3.3 + k * 1.0, 0]) for k, c in enumerate(reversed(MUD))])
    g.set_z_index(-5)
    return g


class S04Mud(SpokenScene):
    def construct(self):
        w = World(loop_speed=.11, drop=True)
        w.add_to(self)
        self.at("final acceptor")
        fa = label("final acceptor", w.strip.chip_pos[0], -2.85, 28, ORANGE)
        self.play(FadeIn(fa), Indicate(w.strip.acc, color=ORANGE), run_time=1.0)
        self.at("some bacteria")
        everything = [m for m in self.mobjects]
        cell, st = bacterium()
        bname = label("bacterium (schematic)", 2.3, -3.1, 24)
        self.remove(*[m for m in self.mobjects if m not in everything])
        w.wheel.dots.clear_updaters()
        self.play(*[FadeOut(m) for m in everything], run_time=.7)
        self.add(st.elec)
        self.play(FadeIn(cell), FadeIn(bname), run_time=.8)
        self.at("without oxygen")
        noo = stamp("no oxygen", -4.2, 2.75, TEXT, 28, z=30)
        self.play(FadeIn(noo), run_time=.5)
        self.at("pass electrons down a chain")
        self.bring_to_front(st.elec)
        self.play(FadeIn(st.band), FadeIn(st.blocks), st.run.animate.set_value(1.0), run_time=1.2)
        self.bring_to_front(st.elec)
        st.acc.become(chip("nitrate", TEXT, 28).move_to(st.chip_pos))
        self.at("to nitrate")
        self.play(FadeIn(st.acc, shift=UP * .2), run_time=.6)
        self.at("others in mud")
        mud = mud_layers()
        mlab = label("mud", -5.8, -3.3, 24, TEXT)
        mlab.set_z_index(-4)
        self.play(FadeIn(mud), FadeIn(mlab), run_time=1.2)
        self.at("use sulfate")
        self.play(Transform(st.acc, chip("sulfate", TEXT, 28).move_to(st.chip_pos)), run_time=.7)
        self.at("hydrogen sulfide")
        gate = ValueTracker(0.0)
        bub = VGroup()
        for x, sp in ((-5.7, .9), (-6.4, 1.1), (5.2, 1.0), (5.9, .8)):
            b = path_dots([(x, -1.1), (x + .15, 3.3)], 2, GREY, sp, lambda: gate.get_value(), .13)
            bub.add(b)
        self.add(bub)
        self.play(gate.animate.set_value(1.0), run_time=.8)
        self.at("rotten egg smell")
        hs = label("hydrogen sulfide:\nrotten-egg smell", 0, 3.2, 28)
        hs = T("hydrogen sulfide: rotten-egg smell", 28, TEXT).move_to([0, 3.35, 0])
        self.play(FadeIn(hs), run_time=.6)
        self.finish()


class S05Anaerobic(SpokenScene):
    def construct(self):
        cell, st = bacterium(acceptor="sulfate")
        mud = mud_layers()
        mlab = label("mud", -5.8, -3.3, 24, TEXT)
        mlab.set_z_index(-4)
        noo = stamp("no oxygen", -4.2, 2.75, TEXT, 28, z=30)
        self.add(mud, mlab, cell, st.band, st.blocks, st.acc, st.elec, noo)
        st.run.set_value(1.0)
        # protons only for the pumped / returning dots until the crowd is built
        self.at("plasma membrane")
        pm = label("plasma membrane", -2.1, 1.8, 28)
        self.play(FadeIn(pm), FadeOut(noo), run_time=.6)
        self.at("pumps protons")
        self.add(st.pump)
        self.play(FadeOut(pm), FadeIn(st.crowd), run_time=1.2)
        self.at("out of the cell")
        out = label("outside the cell: more protons", 0, 3.4, 28, BLUE)
        self.play(FadeIn(out), run_time=.6)
        self.at("synthase")
        self.add(st.back)
        self.play(FadeIn(st.synth), run_time=.6)
        self.at("spends that gradient")
        sp = Spawner([(st.sx + .95, -.4), (st.sx + .95, -.4)], ValueTracker(0.0), drop=(0, -.9))
        sp.rate.set_value(0.0)
        self.add(sp)
        ins = label("ATP made inside", 1.6, -2.3, 28, TEAL)
        self.play(sp.rate.animate.set_value(1.0), FadeIn(ins), run_time=1.0)
        self.at("anaerobic respiration")
        tag = stamp("anaerobic respiration: a real chain", 0, -3.0, GOLD, 26, z=30)
        self.play(FadeIn(tag), run_time=.6)
        self.at("same electrons")
        old = [m for m in self.mobjects]
        self.play(*[FadeOut(m) for m in old], run_time=.8)
        # the schematic fall
        xo, xn = -2.9, 2.5
        top = 2.55
        e_o = VGroup(Dot([xo - .1, top + .35, 0], radius=.09, color=YELLOW), Dot([xo + .1, top + .35, 0], radius=.09, color=YELLOW))
        e_n = VGroup(Dot([xn - .1, top + .35, 0], radius=.09, color=YELLOW), Dot([xn + .1, top + .35, 0], radius=.09, color=YELLOW))
        el = label("the same electrons", 0, 3.35, 28, YELLOW)
        base = DashedLine([-5.6, top, 0], [5.6, top, 0], color=GREY, stroke_width=2)
        self.play(FadeIn(e_o), FadeIn(e_n), FadeIn(el), Create(base), run_time=.8)
        self.at("releases less energy")
        a_n = Arrow([xn, top, 0], [xn, top - 2.4, 0], buff=0, color=YELLOW, stroke_width=9, max_tip_length_to_length_ratio=.18)
        c_n = chip("nitrate or sulfate", TEXT, 28).move_to([xn, top - 2.4 - .5, 0])
        self.play(GrowArrow(a_n), run_time=1.0)
        self.play(FadeIn(c_n), run_time=.4)
        self.at("than one ending at oxygen")
        a_o = Arrow([xo, top, 0], [xo, top - 4.9, 0], buff=0, color=YELLOW, stroke_width=9, max_tip_length_to_length_ratio=.1)
        c_o = chip("oxygen", ORANGE, 28).move_to([xo, top - 4.9 - .45, 0])
        self.play(GrowArrow(a_o), run_time=1.3)
        self.play(FadeIn(c_o), run_time=.4)
        foot = label("energy released (schematic)", 2.6, -3.45, 24)
        self.play(FadeIn(foot), run_time=.4)
        self.at("so the cell makes less")
        less = stamp("less ATP", xn + .1, top - 3.75, TEAL, 30, z=5)
        self.play(FadeIn(less, shift=DOWN * .15), run_time=.6)
        self.finish()


class S06Jam(SpokenScene):
    def construct(self):
        w = World(loop_speed=.11, counter=False, drop=True)
        w.add_to(self)
        self.at("take the oxygen away")
        self.play(w.strip.acc.animate.shift(DOWN * .6).set_opacity(0), run_time=1.0)
        self.at("nowhere to go")
        pile = pile_dots(w.strip)
        pile.set_z_index(25)
        self.play(w.strip.run.animate.set_value(0.0), FadeIn(pile), run_time=1.2)
        self.at("chain jams")
        jam = stamp("jammed", w.strip.chip_pos[0], w.strip.chip_pos[1], RED, 28)
        self.play(FadeIn(jam), run_time=.5)
        self.at("cannot unload")
        w.counter_on = True
        self.play(FadeIn(w.counter.all), w.loop.jam.animate.set_value(1.0), w.loop.speed.animate.set_value(0.0),
                  FadeOut(w.drop), FadeOut(w.hop), w.veil.animate.set_fill(opacity=.62), run_time=1.5)
        self.at("soon every shuttle")
        rt = max(1.0, self.t_of("without nad") - .2 - self.elapsed())
        self.play(w.counter.nad.animate.set_value(0.0), run_time=rt, rate_func=linear)
        self.at("glycolysis stops")
        self.play(w.wheel.spin.animate.set_value(0.0), run_time=1.2)
        self.at("steady")
        self.play(Indicate(w.counter.frame, color=PURPLE), run_time=.8)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        w, pile, jam = jam_world(self)
        self.at("pyruvate")
        stack = pyruvate_stack()
        self.play(FadeIn(stack, shift=LEFT * .2), run_time=.6)
        self.at("or a molecule made from it")
        note = T("or a molecule\nmade from it", 24, TEXT).move_to([-.9, -1.15, 0])
        self.play(FadeIn(note), run_time=.6)
        self.at("take the electrons back")
        tk = w.loop.toks[2]
        arr = DashedLine([tk.get_x(), 1.65, 0], [-.75, 1.25, 0], color=TEXT, stroke_width=4, dash_length=.12)
        e1, e2 = Dot(radius=.075, color=YELLOW), Dot(radius=.075, color=YELLOW)
        e1.move_to(tk.get_center() + LEFT * .08)
        e2.move_to(tk.get_center() + RIGHT * .08)
        self.play(Create(arr), run_time=.5)
        self.play(e1.animate.move_to([-.85, 1.22, 0]), e2.animate.move_to([-.65, 1.22, 0]), run_time=1.0)
        self.play(FadeOut(e1), FadeOut(e2), run_time=.3)
        self.at("what would the cell gain")
        q = question_box()
        self.play(FadeIn(q), run_time=.6)
        self.finish()


class S08Pause(NarratedScene):
    def construct(self):
        w, pile, jam = jam_world(self)
        stack = pyruvate_stack()
        note = T("or a molecule\nmade from it", 24, TEXT).move_to([-.9, -1.15, 0])
        tk = w.loop.toks[2]
        arr = DashedLine([tk.get_x(), 1.65, 0], [-.75, 1.25, 0], color=TEXT, stroke_width=4, dash_length=.12)
        q = question_box()
        ring, run = countdown(5.0, center=[6.1, -3.3, 0])
        ring.set_z_index(45)
        self.add(stack, note, arr, q, ring)
        w.loop.jit.set_value(.05)
        self.play(run)
        self.finish()


class S09Reveal(SpokenScene):
    def construct(self):
        w, pile, jam = jam_world(self)
        stack = pyruvate_stack()
        note = T("or a molecule\nmade from it", 24, TEXT).move_to([-.9, -1.15, 0])
        tk = w.loop.toks[2]
        arr = DashedLine([tk.get_x(), 1.65, 0], [-.75, 1.25, 0], color=TEXT, stroke_width=4, dash_length=.12)
        q = question_box()
        self.add(stack, note, arr, q)
        w.loop.jit.set_value(.05)
        w.atp_rate.suspend_updating()
        w.atp_rate.set_value(0.0)
        self.play(FadeOut(q), FadeOut(arr), FadeOut(note), run_time=.5)
        self.at("gets its nad plus back")
        w.loop.jit.set_value(0.0)
        self.play(w.loop.jam.animate.set_value(0.0), w.loop.morph.animate.set_value(1.0),
                  w.loop.speed.animate.set_value(.2), w.counter.nad.animate.set_value(.35), run_time=2.0)
        self.play(*[Transform(c, chip("lactic acid", TEXT, 24).move_to([-.72, c.get_y(), 0])) for c in stack], run_time=.7)
        self.at("glycolysis restarts")
        w.atp_rate.resume_updating()
        self.play(w.wheel.spin.animate.set_value(1.0), w.counter.nad.animate.set_value(1.0), run_time=1.6)
        self.at("making two atp")
        self.play(Indicate(w.wheel.ring, color=TEAL), run_time=1.0)
        self.at("that is fermentation")
        fl = T("fermentation:\nrecycles NAD+", 26, PURPLE).move_to([-1.2, -1.2, 0])
        self.play(FadeIn(fl), run_time=.7)
        self.at("recycles")
        self.play(Indicate(w.loop.toks[0], color=PURPLE, scale_factor=1.4), run_time=1.0)
        self.finish()


def cartoon_muscle(x, y):
    c = RoundedRectangle(width=2.5, height=.95, corner_radius=.45, color=GREY, stroke_width=4, fill_color=GREY, fill_opacity=.15)
    t = T("muscle", 26, TEXT)
    g = VGroup(c, t)
    return g.move_to([x, y, 0])


def cartoon_rod(x, y):
    c = RoundedRectangle(width=2.5, height=.95, corner_radius=.47, color=GREY, stroke_width=4, fill_color=GREY, fill_opacity=.15)
    t = T("bacteria", 26, TEXT)
    return VGroup(c, t).move_to([x, y, 0])


def cartoon_yeast(x, y):
    c = Circle(radius=.8, color=GREY, stroke_width=4, fill_color=GREY, fill_opacity=.15)
    b = Circle(radius=.35, color=GREY, stroke_width=4, fill_color=GREY, fill_opacity=.15).move_to([.82, .62, 0])
    t = T("yeast", 26, TEXT)
    return VGroup(c, b, t).move_to([x, y, 0])


class S10Products(SpokenScene):
    def construct(self):
        w = World(loop_speed=.2, counter=True, oxygen=False, run=0.0, drop=False, veil=0.0)
        w.loop.morph.set_value(1.0)
        w.add_to(self)
        # right half becomes the products panel: remove the strip pieces, keep wheel, loop, counter
        for m in [w.strip.band, w.strip.blocks, w.strip.synth, w.strip.crowd, w.strip.few, w.strip.labels]:
            self.remove(m)
        self.remove(w.strip.flows, w.veil, w.mito)
        stack = pyruvate_stack()
        self.add(stack)
        self.at("in muscle")
        mus = cartoon_muscle(1.95, 2.45)
        self.play(FadeIn(mus, shift=LEFT * .2), run_time=.6)
        self.at("many bacteria")
        rod = cartoon_rod(1.95, 1.25)
        self.play(FadeIn(rod, shift=LEFT * .2), run_time=.6)
        self.at("lactic acid")
        lac = chip("lactic acid", TEXT, 28).move_to([5.2, 1.85, 0])
        a1 = Arrow(mus.get_right() + RIGHT * .1, lac.get_left() + LEFT * .1 + UP * .25, buff=0, color=TEXT, stroke_width=4, max_tip_length_to_length_ratio=.25)
        a2 = Arrow(rod.get_right() + RIGHT * .1, lac.get_left() + LEFT * .1 + DOWN * .25, buff=0, color=TEXT, stroke_width=4, max_tip_length_to_length_ratio=.25)
        self.play(GrowArrow(a1), GrowArrow(a2), FadeIn(lac), run_time=.8)
        self.at("in yeast")
        ye = cartoon_yeast(1.95, -.35)
        self.play(FadeIn(ye, shift=LEFT * .2), run_time=.6)
        self.at("ethanol")
        eth = chip("ethanol", TEXT, 28).move_to([5.2, .25, 0])
        a3 = Arrow(ye.get_right() + RIGHT * .05 + UP * .1, eth.get_left() + LEFT * .1, buff=0, color=TEXT, stroke_width=4, max_tip_length_to_length_ratio=.25)
        self.play(GrowArrow(a3), FadeIn(eth), run_time=.7)
        self.at("carbon dioxide")
        gate = ValueTracker(0.0)
        bub = path_dots([(3.0, -1.3), (3.35, -.75)], 3, GREY, .6, lambda: gate.get_value(), .13)
        co2 = label("carbon dioxide", 5.0, -.95, 28, TEXT)
        self.add(bub)
        self.play(gate.animate.set_value(1.0), FadeIn(co2), run_time=.8)
        self.at("in the cytosol")
        self.play(w.cyto[0].animate.set_stroke(color=TEXT, width=6), Indicate(w.wheel.ring, color=TEXT), run_time=1.0)
        self.at("no proton gradient")
        mini = Strip(cx=3.85, cy=-2.4, s=.8, labels=False, rows=(.5,), run=0.0, below=False, chip_dy=1.0)
        dim = VGroup(mini.band, mini.blocks, mini.synth)
        dim.set_opacity(.35)
        nu = stamp("not used", 3.85, -1.65, TEXT, 28, z=30)
        self.play(FadeIn(dim), FadeIn(nu), run_time=.8)
        self.finish()


class S11Cost(SpokenScene):
    def construct(self):
        base_y, sc = -.55, .095
        axis = Line([-5.9, base_y, 0], [6.0, base_y, 0], color=GREY, stroke_width=3)
        x1, x2 = -3.4, 1.8
        ylab = label("ATP per glucose", -3.6, 3.45, 26, TEAL)
        names = VGroup(label("with oxygen", x1, base_y - .45, 28), label("fermentation", x2, base_y - .45, 28))
        foot = label("computed from the lesson's yields", 2.4, -3.55, 22, TEXT)
        self.add(axis, names, foot)
        self.at("respiration with oxygen")
        b1 = Rectangle(width=2.0, height=30 * sc, stroke_width=0, fill_color=TEAL, fill_opacity=.85).move_to([x1, base_y + 30 * sc / 2, 0])
        n1 = label("about 30", x1, base_y + 30 * sc + .4, 32, TEAL)
        self.play(FadeIn(ylab), run_time=.4)
        self.play(GrowFromEdge(b1, DOWN), FadeIn(n1), run_time=1.4)
        self.at("only two")
        b2 = Rectangle(width=2.0, height=2 * sc, stroke_width=0, fill_color=TEAL, fill_opacity=.85).move_to([x2, base_y + 2 * sc / 2, 0])
        n2 = label("2", x2, base_y + 2 * sc + .4, 32, TEAL)
        self.play(GrowFromEdge(b2, DOWN), FadeIn(n2), run_time=.8)
        self.at("same supply")
        sq1 = Square(.5, color=TEXT, stroke_width=3, fill_color=TEXT, fill_opacity=.2).move_to([x1, -1.85, 0])
        g1 = label("1 glucose", x1, -2.5, 26)
        self.play(FadeIn(sq1), FadeIn(g1), run_time=.6)
        self.at("break down about fifteen times")
        grid = VGroup(*[Square(.4, color=TEXT, stroke_width=3, fill_color=TEXT, fill_opacity=.2)
                        .move_to([x2 - 1.0 + .5 * c, -1.6 - .45 * r, 0]) for r in range(3) for c in range(5)])
        g15 = label("15 glucose", x2, -2.95, 26)
        self.play(LaggedStart(*[FadeIn(s, scale=.5) for s in grid], lag_ratio=.12), run_time=2.2)
        self.play(FadeIn(g15), run_time=.4)
        math = M("30 ÷ 2 = 15", 34, TEXT).move_to([4.75, 1.0, 0])
        self.play(FadeIn(math), run_time=.6)
        self.at("fermentation keeps")
        tag = T("keeps ATP coming,\nfar less per glucose", 28, TEAL).move_to([4.5, 3.0, 0])
        self.play(FadeIn(tag, shift=DOWN * .15), run_time=.7)
        self.finish()


class S12Return(SpokenScene):
    def construct(self):
        w = World(loop_speed=.2, counter=True, oxygen=False, run=0.0, drop=False, veil=.62)
        w.loop.morph.set_value(1.0)
        w.counter.nad.set_value(.12)
        w.add_to(self)
        stack = pyruvate_stack()
        self.add(stack)
        self.at("shortage of nad")
        self.play(Indicate(w.counter.frame, color=PURPLE, scale_factor=1.12), Indicate(w.counter.name, color=PURPLE), run_time=1.2)
        self.at("hand it back")
        self.play(w.counter.nad.animate.set_value(1.0), Indicate(w.loop.toks, color=PURPLE, scale_factor=1.3), run_time=2.0)
        self.at("keeps turning")
        self.play(Indicate(w.wheel.ring, color=TEXT), w.wheel.spin.animate.set_value(1.6), run_time=1.2)
        self.at("big atp payoff")
        pay = T("most ATP:\ngradient + final acceptor", 26, TEAL).move_to([4.75, -2.85, 0])
        self.play(w.veil.animate.set_fill(opacity=0.0), w.strip.run.animate.set_value(1.0), w.wheel.spin.animate.set_value(1.0), run_time=1.2)
        self.at("final acceptor")
        self.play(FadeIn(w.strip.acc, shift=UP * .2), FadeIn(pay), run_time=.6)
        self.play(Indicate(w.strip.acc, color=ORANGE), run_time=.6)
        self.finish()


class S13End(EndCard):
    LINE = "Fermentation makes no extra ATP; it recycles NAD+ to keep glycolysis running."
