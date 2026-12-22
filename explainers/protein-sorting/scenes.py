"""Where the Reader Works — protein-sorting explainer.

COLOR MAP
  GOLD/YELLOW = address or signal sequence
  TEAL        = SRP and SRP receptor
  BLUE        = readers that act after release (TOM, PEX5)
  INDIGO      = ER membrane, lumen, and Sec61
  ORANGE      = mitochondrion
  MAGENTA     = peroxisome
  PINK        = GTP
  RED         = cutting, blocked, or cannot enter
  GREY/WHITE  = structure, chain, and neutral labels
"""
import random
import numpy as np
from bp_style import *  # noqa: F401,F403

INDIGO = "#7779E8"
ORANGE = "#F29E4C"
MAGENTA = "#D96BB0"
PINK = "#F0A3C4"
GOLD = YELLOW
ER_Y = -2.15
RIBO_POS = np.array([-2.25, 0.9, 0.0])


def ambient(seed=1):
    """Visible cytosol specks with slow continuous drift."""
    rng = random.Random(seed)
    dots = VGroup()
    for _ in range(46):
        d = Dot([rng.uniform(-6.25, 6.25), rng.uniform(-3.35, 3.35), 0],
                radius=rng.uniform(0.08, 0.16), color=GREY)
        d.set_opacity(rng.uniform(0.25, 0.48))
        d.v = np.array([rng.uniform(-0.8, 0.8), rng.uniform(0.48, 0.88), 0])
        def drift(m, dt):
            m.shift(m.v * dt)
            if m.get_y() > 3.55: m.shift(DOWN * 7.0)
            if m.get_x() > 6.5: m.shift(LEFT * 13.0)
            if m.get_x() < -6.5: m.shift(RIGHT * 13.0)
        d.add_updater(drift)
        dots.add(d)
    dots.set_z_index(-20)
    return dots


def bead_chain(n=13, gold=4, r=0.14, vertical=False, gold_at_end=False):
    b = VGroup(*[Circle(radius=r, stroke_width=1.5, stroke_color=BG,
                        fill_color=TEXT, fill_opacity=1) for _ in range(n)])
    b.arrange(DOWN if vertical else RIGHT, buff=0.035)
    ids = range(n-gold, n) if gold_at_end else range(gold)
    for i in ids: b[i].set_fill(GOLD)
    return b


def ribosome(pos=RIBO_POS, scale=1.0, cutaway=False):
    big = Ellipse(width=3.15, height=2.15, stroke_color=GREY, stroke_width=4,
                  fill_color=GREY, fill_opacity=0.26)
    small = Ellipse(width=2.25, height=1.15, stroke_color=GREY, stroke_width=4,
                    fill_color=GREY, fill_opacity=0.32).shift(UP * 1.25 + LEFT * 0.25)
    tunnel = ArcBetweenPoints(np.array([-0.15, 0.62, 0]), np.array([0.72, -0.96, 0]),
                              angle=-0.55, color=BG, stroke_width=15)
    mouth = Dot([0.72, -0.96, 0], radius=0.13, color=BG)
    g = VGroup(big, small, tunnel, mouth).scale(scale).move_to(pos)
    if cutaway:
        big.set_fill(GREY, 0.12)
        tunnel.set_stroke(TEXT, width=10, opacity=0.22)
    return g


def er_world(opacity=1.0):
    """ER membrane with its channel; cytosol above, lumen below. The membrane is drawn darker than the lumen so a crossing can be seen."""
    k = opacity
    lumen = Rectangle(width=13.4, height=1.55, stroke_width=0,
                      fill_color=INDIGO, fill_opacity=0.22 * k).move_to([0, -3.02, 0])
    membrane = VGroup(
        RoundedRectangle(width=7.0, height=.32, corner_radius=.12, stroke_color=INDIGO, stroke_opacity=k,
                         fill_color=INDIGO, fill_opacity=.75 * k, stroke_width=3).move_to([-3.2, ER_Y, 0]),
        RoundedRectangle(width=4.55, height=.32, corner_radius=.12, stroke_color=INDIGO, stroke_opacity=k,
                         fill_color=INDIGO, fill_opacity=.75 * k, stroke_width=3).move_to([4.02, ER_Y, 0]))
    sec = VGroup(*[RoundedRectangle(width=.35, height=.72, corner_radius=.1,
                                    stroke_color=TEXT, stroke_opacity=.8 * k, fill_color=INDIGO, fill_opacity=.95 * k,
                                    stroke_width=3).move_to([x, ER_Y, 0]) for x in (.55, 1.35)])
    lab = T("ER lumen", 28, TEXT).move_to([-4.9, -3.05, 0]).set_opacity(max(.45, k))
    return VGroup(lumen, membrane, sec, lab)


def mouth(pos=RIBO_POS, scale=1.0):
    """The end of the exit tunnel of ribosome(pos, scale)."""
    return np.array(pos, dtype=float) + scale * np.array([.72, -1.335, 0])


CYTO_PATH = [(0, 0), (.18, -.42), (.75, -.72), (1.7, -.74), (2.8, -.66), (3.9, -.74)]     # from the tunnel's mouth, out into the cytosol


def nascent(path, L, n=13, gold=4, r=.14, gap=.035, first=None):
    """A growing chain: the amino end (the address, gold) came out first, so it is always at the far tip.
    `L` = how much chain is out; bead 0 is the tip."""
    m = VMobject().set_points_smoothly([np.array([p[0], p[1], 0.]) for p in path]) if not isinstance(path, VMobject) else path
    pts = np.array([m.point_from_proportion(t) for t in np.linspace(0, 1, 240)])
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))])
    g = VGroup()
    gold = range(gold) if isinstance(gold, int) else gold
    for i in range(n):
        d = L - i * (2 * r + gap)
        if d < 0: break
        p = np.array([np.interp(d, s, pts[:, j]) for j in range(3)])
        g.add(Circle(radius=r, stroke_width=1.5, stroke_color=BG, fill_color=GOLD if i in gold else TEXT, fill_opacity=1).move_to(p))
    return g


SRP_PATH = [(0, 0), (.05, -.3), (.32, -.55), (.9, -.6), (1.9, -.56)]


def srp_on(pos=RIBO_POS, scale=1.0, label=26):
    """SRP: one end on the ribosome next to the tunnel's mouth, the other end round the address."""
    m = mouth(pos, scale); u = scale
    P = lambda x, y: m + u * np.array([x, y, 0])
    body = Union(RoundedRectangle(corner_radius=.2 * u, width=1.75 * u, height=.92 * u).move_to(P(1.1, -.68)),
                 RoundedRectangle(corner_radius=.18 * u, width=.5 * u, height=1.1 * u).move_to(P(.72, -.05)),
                 stroke_color=TEAL, stroke_width=4, fill_color=TEAL, fill_opacity=.35)
    return VGroup(body, T("SRP", label, TEAL, weight=BOLD).move_to(P(1.1, -.94)))


def loop_path(d):
    """The chain in the channel: it goes in as a loop. The amino end stays on the cytosol side; `d` = how far the loop hangs into the lumen."""
    return VMobject().set_points_smoothly([np.array([x, y, 0.]) for x, y in ((1.055, -1.42), (1.055, -2.0), (1.06 + .3 * d, -2.5 - .35 * d),
        (.95, -2.56 - .75 * d), (.84 - .3 * d, -2.5 - .35 * d), (.845, -2.0), (.845, -1.5))])


def loop(d):
    m = loop_path(d)
    pts = np.array([m.point_from_proportion(t) for t in np.linspace(0, 1, 240)])
    return nascent(m, float(np.sum(np.linalg.norm(np.diff(pts, axis=0), axis=1))), n=40, r=.105)


def out_path(pos=RIBO_POS, scale=1.0, shape=CYTO_PATH):
    a = mouth(pos, scale)
    return [(a[0] + x, a[1] + y) for x, y in shape]


def grow(scene, path, L0, L1, run_time, **kw):
    """Play the chain growing out of the tunnel, tip first; returns the finished chain."""
    v = ValueTracker(L0)
    live = always_redraw(lambda: nascent(path, v.get_value(), **kw))
    scene.add(live)
    scene.play(v.animate.set_value(L1), run_time=run_time, rate_func=smooth)
    scene.remove(live)
    c = nascent(path, L1, **kw)
    scene.add(c)
    return c


def mitochondrion(pos=(5.45, .15, 0), scale=1.0):
    outer = RoundedRectangle(width=3.0, height=3.55, corner_radius=.9, stroke_color=ORANGE,
                             stroke_width=4, fill_color=ORANGE, fill_opacity=.08)
    inner = RoundedRectangle(width=2.25, height=2.8, corner_radius=.65, stroke_color=ORANGE,
                             stroke_width=3, stroke_opacity=.65)
    return VGroup(outer, inner).scale(scale).move_to(pos)


def peroxisome(pos=(-5.65, 2.55, 0), scale=1.0):
    return Circle(radius=.7, stroke_color=MAGENTA, stroke_width=4,
                  fill_color=MAGENTA, fill_opacity=.1).scale(scale).move_to(pos)


def gel(scale=1.0, pos=(-4.9, 2.05, 0), labels=True):
    box = RoundedRectangle(width=3.1, height=2.35, corner_radius=.18,
                           stroke_color=GREY, stroke_width=2, fill_color=BG, fill_opacity=.9)
    lane1 = Rectangle(width=.72, height=1.52, stroke_color=GREY, stroke_width=1).move_to([-0.65, -.1, 0])
    lane2 = lane1.copy().move_to([.65, -.1, 0])
    hi = RoundedRectangle(width=.58, height=.18, corner_radius=.06, stroke_width=0,
                          fill_color=TEXT, fill_opacity=1).move_to([-.65, .28, 0])
    lo = hi.copy().move_to([.65, -.12, 0])
    bracket = BraceBetweenPoints(np.array([-.08, -.12, 0]), np.array([-.08, .28, 0]),
                                 direction=RIGHT, color=GOLD)
    q = T("?", 34, GOLD, weight=BOLD).next_to(bracket, RIGHT, buff=.06)
    parts = [box, lane1, lane2, hi, lo, bracket, q]
    if labels:
        a = T("test tube", 28, TEXT).move_to([-.65, .94, 0])
        b = T("cells", 28, TEXT).move_to([.65, .94, 0])
        parts += [a, b]
    return VGroup(*parts).scale(scale).move_to(pos)


def world(seed=2, er_opacity=1.0, labels=True):
    r = ribosome()
    e = er_world(er_opacity)
    m = mitochondrion()
    p = peroxisome()
    parts = [ambient(seed), e, m, p, r]
    if labels:
        parts += [T("exit tunnel", 28, TEXT).move_to([.45, .22, 0]),
                  T("schematic, not to scale", 22, TEXT).move_to([5.05, -3.48, 0])]
    return VGroup(*parts)


def reveal_chain(scene, chain, run_time=1.5):
    scene.play(LaggedStart(*[FadeIn(x, scale=.45) for x in chain], lag_ratio=.12), run_time=run_time)


def question_card():
    return T("Membranes added after release: does it get in?", 30, TEXT, weight=BOLD).move_to([.9, 3.25, 0])


def padlock():
    shackle = Arc(radius=.22, start_angle=0, angle=PI, color=RED, stroke_width=5)
    body = RoundedRectangle(width=.52, height=.42, corner_radius=.07, stroke_color=RED,
                            fill_color=RED, fill_opacity=.25, stroke_width=4).next_to(shackle, DOWN, buff=-.04)
    return VGroup(shackle, body)


def dark_chip(text, color, size=28):
    """Readable chip that masks any compartment line behind its label."""
    c = chip(text, color, size)
    c[0].set_fill(BG, opacity=.92)
    return c


class S00Hook(SpokenScene):
    def construct(self):
        self.add(ambient(0))
        g = gel(1.35, (-3.9, .35, 0))
        self.play(FadeIn(g[0]), FadeIn(VGroup(g[1], g[2], g[-2], g[-1])), run_time=.55)
        self.at("made in a test tube")
        self.play(GrowFromCenter(g[3]), run_time=.55)
        self.at("longer than")
        self.play(GrowFromCenter(g[4]), run_time=.55)
        self.at("extra piece")
        self.play(GrowFromCenter(g[5]), FadeIn(g[6], scale=.5), run_time=.65)
        self.at("why does the cell")
        inset = gel(.54, (-5.65, 2.55, 0), labels=False)
        self.play(FadeOut(VGroup(g[-2], g[-1])), Transform(g, inset), run_time=.7)
        w = world(3)
        self.play(LaggedStart(FadeIn(w[1], shift=UP*.25), FadeIn(w[2], shift=LEFT*.2),
                              FadeIn(w[3], shift=DOWN*.2), FadeIn(w[4], scale=.9),
                              FadeIn(VGroup(*w[5:])), lag_ratio=.12), run_time=1.15)
        grow(self, out_path(), .1, 2.2, .75, r=.13)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Protein sorting"
    TITLE = "Where the Reader Works"


class S02Address(SpokenScene):
    def construct(self):
        self.add(world(4), gel(.54, (-5.65, 2.55, 0), labels=False))
        ch = grow(self, out_path(), .1, 4.0, 1.15, r=.14)      # 4 gold beads at the tip = the address
        self.at("an address")
        addr = T("address", 32, GOLD, weight=BOLD).move_to([1.7, -.62, 0])
        self.play(FadeIn(addr), Indicate(VGroup(*ch[:4]), color=GOLD), run_time=.7)
        self.at("own chain")
        targets = [np.array([0, -2.15, 0]), np.array([5.1, .2, 0]), np.array([-5.6, 2.5, 0])]
        arr = VGroup(*[DashedLine(ch[:4].get_center(), t, color=GOLD, stroke_opacity=.55) for t in targets])
        self.play(Create(arr), run_time=.4); self.play(FadeOut(arr), run_time=.25)
        self.at("signal sequence")
        sig = T("signal sequence", 28, GOLD).move_to([2.85, -.18, 0])
        self.play(FadeIn(sig, shift=UP*.1), run_time=.45)
        self.at("amino terminal end")
        amino = T("amino end", 28, TEXT).move_to([3.15, -1.55, 0])
        self.play(FadeIn(amino), ch[0].animate.scale(1.3), run_time=.45)
        self.at("hides the newest part")
        cut = ribosome(cutaway=True)
        tun = ArcBetweenPoints(RIBO_POS + np.array([-.15, .245, 0]), mouth(), angle=-.55)
        hidden = VGroup(*[Circle(radius=.12, stroke_width=1.5, stroke_color=BG, fill_color=TEXT, fill_opacity=.85).move_to(tun.point_from_proportion(t)) for t in np.linspace(.1, .9, 7)])
        hidlab = T("still hidden", 28, GREY).move_to([-5.15, 1.45, 0])
        self.play(FadeIn(cut), FadeIn(hidden), FadeIn(hidlab), run_time=.8)
        self.at("emerges first")
        self.play(FadeOut(cut), FadeOut(hidden), FadeOut(hidlab), Indicate(VGroup(*ch[:4]), color=GOLD), run_time=.8)
        self.finish()


class S04Srp(SpokenScene):
    def construct(self):
        w = world(5); self.add(w)
        ch = nascent(out_path(shape=SRP_PATH), 1.85, r=.13)
        self.add(ch)
        srp = srp_on().shift(np.array([1.3, -.1, 0])); sl = srp[1]; srp = srp[0]
        self.play(FadeIn(srp, shift=LEFT*.5), run_time=.7)
        self.at("SRP binds")
        self.play(FadeIn(sl), run_time=.45)
        self.at("reads the address")
        self.play(VGroup(srp, sl).animate.shift(np.array([-1.3, .1, 0])), run_time=.7)
        self.play(Indicate(VGroup(*ch[:4]), color=GOLD, scale_factor=1.12), run_time=1.8)
        gauge = RoundedRectangle(width=2.2, height=.75, corner_radius=.15, stroke_color=GREY,
                                 stroke_width=2).move_to([2.4, 2.35, 0])
        fill = Rectangle(width=1.75, height=.3, stroke_width=0, fill_color=GREEN,
                         fill_opacity=.9).move_to(gauge).align_to(gauge, LEFT).shift(RIGHT*.18)
        gl = T("elongation, schematic", 28, TEXT).next_to(gauge, UP, buff=.14)
        self.at("translations slowed")
        self.play(FadeIn(gauge), FadeIn(gl), FadeIn(fill), run_time=.5)
        self.play(fill.animate.stretch_to_fit_width(.35).set_color(RED).align_to(gauge, LEFT).shift(RIGHT*.18), run_time=1.0)
        self.at("membranes arrived")
        moving = VGroup(ribosome(), ch, srp, sl)
        self.remove(w[4]); self.add(moving)
        self.play(moving.animate.shift(DOWN*.12), FadeOut(w[5]), Indicate(w[1][1], color=INDIGO, scale_factor=1.02), run_time=1.25)
        self.finish()


class S05Hands(SpokenScene):
    def construct(self):
        w = world(6); w[4].set_opacity(0); w[5].set_opacity(0); self.add(w)
        DOCK = np.array([-3.476, .28, 0]); P0 = DOCK + np.array([.55, .5, 0])
        r = ribosome(pos=P0, scale=.82)
        ch = nascent(out_path(P0, .82, SRP_PATH), 1.55, r=.11)
        srp = srp_on(P0, .82, 24)
        rec = dark_chip("SRP receptor", TEAL).move_to([-2.0, -2.10, 0])
        self.add(rec, srp, r, ch)
        self.at("docks on its receptor")
        self.play(VGroup(r, ch, srp).animate.shift(DOCK - P0), run_time=.65)
        self.at("Sec61")
        sec = T("Sec61 channel", 28, INDIGO).move_to([2.3, -2.8, 0])
        self.play(FadeIn(sec), run_time=.45)
        self.at("two hands")
        h1 = ArcBetweenPoints([-2.75,-1.45,0],[-1.25,-1.45,0],angle=-1.4,color=TEAL,stroke_width=12)       # SRP, holding the address
        h2 = ArcBetweenPoints([-1.25,-1.62,0],[-2.75,-1.62,0],angle=-1.2,color=TEAL,stroke_width=12)    # its receptor, in the ER membrane
        arm = Line([-2.22,-1.22,0],[-2.55,-.55,0],color=TEAL,stroke_width=12)      # SRP still holds the ribosome
        self.play(ReplacementTransform(srp, VGroup(h1, arm)), ReplacementTransform(rec, VGroup(h2, Line([-2.0,-1.88,0],[-2.0,-2.25,0],color=TEAL,stroke_width=12))), run_time=.7)
        self.at("both hold GTP")
        discs = VGroup(*[VGroup(Circle(radius=.36, color=PINK, fill_color=PINK, fill_opacity=1),
                                     T("GTP", 24, BG, weight=BOLD)).move_to(p) for p in ((-2.42,-1.54,0),(-1.58,-1.54,0))])
        self.play(FadeIn(discs, scale=.5), run_time=.55)
        self.at("hand the ribosome")
        P1 = np.array([1.055, -1.42, 0]) - .82 * np.array([.72, -1.335, 0])        # the mouth now sits over the channel
        tip = loop(0.0)
        self.play(r.animate.shift(P1 - DOCK), FadeOut(arm, run_time=.3), *[Transform(a, b) for a, b in zip(ch, tip)],
                  FadeIn(tip[len(ch):]), run_time=1.0)
        self.finish()


class S06Thread(SpokenScene):
    def construct(self):
        w = world(7); w[4].set_opacity(0); w[5].set_opacity(0); self.add(w)
        r = ribosome(pos=np.array([1.055, -1.42, 0]) - .82 * np.array([.72, -1.335, 0]), scale=.82)
        # the only way in is the channel; the chain enters as a loop, and its amino end stays on the cytosol side
        way = VMobject().set_points_smoothly([np.array(p, dtype=float) for p in ((1.055,-1.42,0),(1.055,-1.95,0),(1.03,-2.5,0),(.75,-2.95,0),(-.2,-3.25,0),(-1.6,-3.2,0),(-3.0,-3.25,0))])
        out = ValueTracker(0.0)
        chain = always_redraw(lambda: loop(out.get_value()))
        hands = VGroup(ArcBetweenPoints([-2.75,-1.45,0],[-1.25,-1.45,0],angle=-1.4,color=TEAL,stroke_width=12),
                       ArcBetweenPoints([-1.25,-1.62,0],[-2.75,-1.62,0],angle=-1.2,color=TEAL,stroke_width=12))
        discs = VGroup(*[Circle(radius=.36,color=PINK,fill_color=PINK,fill_opacity=1).move_to(p) for p in ((-2.42,-1.54,0),(-1.58,-1.54,0))])
        self.add(Line([-2.0,-1.88,0],[-2.0,-2.25,0],color=TEAL,stroke_width=12), chain, r, hands, discs)
        self.at("threading in")
        self.play(out.animate.set_value(.35), run_time=.8)
        self.at("hydrolysis opens")
        used = T("GTP used", 28, TEXT).move_to([-3.9,-1.45,0])
        self.play(hands[0].animate.shift(UP*.45).set_stroke(opacity=.4), hands[1].animate.set_stroke(opacity=.4), discs.animate.scale(.3).set_color(GREY), FadeIn(used), run_time=.7)
        self.at("enters unfolded")
        self.play(out.animate.set_value(1.0), FadeOut(used), run_time=.8)
        self.at("Signal peptidase")
        scissors = T("✂", 50, RED).move_to([.28,-2.55,0])
        pl = dark_chip("signal peptidase", RED).move_to([-1.55,-2.75,0])
        self.play(FadeIn(scissors), FadeIn(pl), run_time=.55)
        self.at("snips off the address")
        full = loop(1.0); self.remove(chain)
        cut, rest = VGroup(*full[:4]), VGroup(*full[4:]); L = len(rest) * .245
        hang = nascent(way, L, n=40, gold=0, r=.105)          # cut free at that end, the chain now hangs in the lumen
        self.add(rest, cut, r)
        self.play(cut.animate.set_opacity(.5), Rotate(scissors,.4), *[Transform(a, b) for a, b in zip(rest, hang)], run_time=.7)
        self.at("test tube kept")
        gi = gel(.8,(-4.8,1.95,0),labels=False)
        goldseg = Rectangle(width=.45,height=.16,stroke_width=0,fill_color=GOLD,fill_opacity=1).move_to([-5.3,2.2,0])
        self.play(FadeIn(gi), FadeIn(goldseg), run_time=.65)
        self.at("no membrane")
        grown = always_redraw(lambda: nascent(way, out.get_value(), n=40, gold=0, r=.105))
        out.set_value(L)
        self.remove(rest); self.add(grown, r)
        self.play(out.animate.set_value(L + .7), FadeOut(cut), scissors.animate.set_opacity(.3), run_time=.8)
        self.finish()


class S08Predict(SpokenScene):
    def construct(self):
        self.add(ambient(8), mitochondrion(), peroxisome(), ribosome(),
                 T("schematic, not to scale",22,TEXT).move_to([5.05,-3.48,0]))
        self.at("Back to the test tube")
        gi = gel(.6,(-5.45,2.45,0),labels=False); self.play(FadeIn(gi), run_time=.5)
        self.at("chain is finished")
        chain = grow(self, out_path(shape=CYTO_PATH[:-1]+[(5.4,-.7)]), .1, 4.8, 1.0, n=15, r=.15)
        self.at("and released")
        free = VGroup(*list(bead_chain(15,4,r=.12,gold_at_end=True).move_to([1.45,-1.25,0]))[::-1])
        self.play(Transform(chain, free), run_time=.55)
        self.at("Does the protein")
        er = er_world(); q = question_card()
        self.play(FadeIn(er,shift=UP*.4),FadeIn(q,shift=DOWN*.1),run_time=.7)
        self.finish()


class S09Pause(Scene):
    def construct(self):
        self.add(ambient(9), mitochondrion(), peroxisome(), ribosome(), er_world(), question_card(),
                 gel(.6,(-5.45,2.45,0),labels=False), T("schematic, not to scale",22,TEXT).move_to([5.05,-3.48,0]))
        chain=bead_chain(15,4,r=.12,gold_at_end=True).move_to([1.45,-1.25,0])
        self.add(chain)
        self.play(chain.animate.shift(UP*.12+RIGHT*.1),rate_func=there_and_back,run_time=4.5)


class S10Reveal(SpokenScene):
    def construct(self):
        self.add(ambient(10), mitochondrion(), peroxisome(), ribosome(), er_world(),
                 T("schematic, not to scale",22,TEXT).move_to([5.05,-3.48,0]))
        q=question_card(); chain=bead_chain(15,4,r=.12,gold_at_end=True).move_to([1.45,-1.25,0]); self.add(q,chain)
        self.at("stays outside")
        self.play(FadeOut(q),chain.animate.shift(DOWN*.32),run_time=.55)
        self.play(chain.animate.shift(UP*.32),run_time=.35)
        tag=dark_chip("not inside",RED).move_to([2.25,.55,0]); self.play(FadeIn(tag),run_time=.4)
        self.at("no ribosome to steer")
        srp=dark_chip("SRP",TEAL).move_to([.0,.55,0])
        self.play(FadeIn(srp),run_time=.6)
        self.at("other routes")
        other=bead_chain(6,2,r=.11,vertical=True,gold_at_end=True).move_to([-3.2,-1.1,0])
        gap=VGroup(Rectangle(width=.4,height=.4,stroke_width=0,fill_color=BG,fill_opacity=1).move_to([-3.2,ER_Y,0]),
                   *[RoundedRectangle(width=.3,height=.72,corner_radius=.1,stroke_color=TEXT,stroke_width=3,fill_color=GREY,fill_opacity=.9).move_to([x,ER_Y,0]) for x in (-3.53,-2.87)],
                   T("other routes",28,TEXT).move_to([-1.5,-2.85,0]))
        self.play(FadeIn(gap),FadeIn(other),run_time=.45)
        self.play(other.animate.shift(DOWN*1.75),run_time=.8)
        self.play(FadeOut(other),FadeOut(gap),run_time=.35)
        self.finish()


def tom_gate():
    """TOM: a gate through the outer membrane, and not the inner one."""
    return VGroup(RoundedRectangle(width=.28,height=.8,corner_radius=.1,stroke_color=BLUE,stroke_width=3,fill_color=BLUE,fill_opacity=.95).move_to([3.95,.45,0]),
                  dark_chip("TOM",BLUE).move_to([3.15,1.35,0]))


class S11Rule(SpokenScene):
    def construct(self):
        self.add(world(11))
        self.at("here is the idea")
        line1=VGroup(T("WHERE:",34,TEXT,weight=BOLD),T("the address",34,GOLD,weight=BOLD)).arrange(RIGHT,buff=.18).move_to([2.6,3.1,0])
        self.play(Write(line1),run_time=.75)
        self.at("Where and how")
        line2=VGroup(T("WHEN:",34,TEXT,weight=BOLD),T("where its reader works",34,TEAL,weight=BOLD)).arrange(RIGHT,buff=.18).move_to([2.6,2.5,0])
        self.play(Write(line2),run_time=.8)
        self.at("as the chain grows")
        ch=nascent(out_path(shape=SRP_PATH),1.85,r=.13); srp=srp_on()
        self.play(FadeIn(ch),FadeIn(srp),run_time=.7)
        self.at("after release")
        tom=tom_gate(); pex=dark_chip("PEX5",BLUE).move_to([-4.35,1.65,0])
        self.play(FadeIn(tom),FadeIn(pex),run_time=.8)
        self.play(VGroup(line1,line2).animate.scale(.62).move_to([3.85,2.85,0]),run_time=.65)
        self.finish()


class S12Mito(SpokenScene):
    def construct(self):
        w=world(12,er_opacity=.3); self.add(w)
        rules=VGroup(T("WHERE: address",28,GOLD),T("WHEN: reader location",28,TEAL)).arrange(DOWN,buff=.08).move_to([3.65,3.0,0]); self.add(rules)
        ch=grow(self,out_path(),.1,4.2,1.1,n=15,r=.14)
        pluses=VGroup(*[T("+",22,GOLD,weight=BOLD).next_to(ch[i],UP,buff=.05) for i in range(4)])
        poslab=T("positive on one face",28,GOLD).move_to([2.1,-.45,0]); self.play(FadeIn(pluses),FadeIn(poslab),run_time=.45)
        self.play(Indicate(VGroup(*ch[:4]),color=GOLD,scale_factor=1.1), run_time=1.2)
        self.at("import gate")
        tom=tom_gate(); self.play(FadeIn(tom),run_time=.5)
        self.at("released before")
        loose=bead_chain(len(ch),4,r=.14).arrange_in_grid(rows=3,buff=.04).move_to([2.5,.0,0])
        self.play(Transform(ch,loose),FadeOut(poslab),FadeOut(pluses),run_time=.7)
        self.play(ch.animate.move_to([2.6,.45,0]),run_time=.75)
        self.at("ribosome sitting")
        r2=ribosome(pos=(3.18,-.95,0),scale=.45); q=T("?",38,TEXT).next_to(r2,LEFT,buff=.1)
        self.play(FadeIn(r2),FadeIn(q),run_time=.55)
        self.at("Hold that question")
        self.play(FadeOut(r2),FadeOut(q),run_time=.5)
        self.finish()


GATE_Y = .2


def gate(x, y, color, h=.5, off=.42):
    """A channel through one membrane: two walls with a gap between them at height y."""
    hole = Rectangle(width=.2, height=2 * off, stroke_width=0, fill_color=interpolate_color(ManimColor(BG), ManimColor(ORANGE), .06), fill_opacity=1).move_to([x, y, 0])
    return VGroup(hole, *[RoundedRectangle(width=.36, height=h, corner_radius=.1, stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=.75).move_to([x, y + s * off, 0]) for s in (1, -1)])


def mito_close(second=False):
    outer=RoundedRectangle(width=5.1,height=6.2,corner_radius=1.0,stroke_color=ORANGE,stroke_width=5,fill_color=ORANGE,fill_opacity=.06).move_to([2.9,0,0])
    inner=RoundedRectangle(width=3.8,height=5.0,corner_radius=.8,stroke_color=ORANGE,stroke_width=4).move_to([3.25,0,0])
    tom=VGroup(gate(.35,GATE_Y,BLUE),dark_chip("TOM",BLUE).move_to([-.15,1.25,0]))
    tim=VGroup(gate(1.35,GATE_Y,ORANGE),dark_chip("TIM23 complex",ORANGE).move_to([1.75,-.95,0]))
    matrix=T("matrix",30,ORANGE).move_to([4.25,-2.0,0])
    g=VGroup(outer,inner,tom,tim,matrix)
    if second: g.add(VGroup(gate(.35,2.0,BLUE,.3,.3),gate(1.40,2.0,ORANGE,.3,.3)))
    return g


def tip_first(n, tip_x, r=.13, y=GATE_Y):
    """An unfolded chain lying along the import path, its address (gold) leading."""
    c=bead_chain(n,4,r=r,gold_at_end=True)
    return c.shift([tip_x-c.get_right()[0],y-c.get_center()[1],0])


class S13Unfold(SpokenScene):
    def construct(self):
        mc=mito_close(); self.add(ambient(13),mc,T("schematic, not to scale",22,TEXT).move_to([5.05,-3.48,0]))
        loose=bead_chain(16,4,r=.14,gold_at_end=True).arrange_in_grid(rows=4,buff=.04).move_to([-3.6,.35,0])
        self.add(loose)
        self.at("chaperones")
        dots=VGroup(*[VGroup(Dot(radius=.14,color=GREY),T("C",15,BG,weight=BOLD)).move_to(p) for p in ((-4,.8,0),(-3.3,.1,0),(-3.8,-.3,0))])
        lab=T("chaperones",28,GREY).move_to([-3.55,-1.1,0]); self.play(FadeIn(dots),FadeIn(lab),run_time=.6)
        self.at("To cross Tom")
        self.play(loose.animate.move_to([-1.1,.2,0]),FadeOut(dots),FadeOut(lab),run_time=.7)
        self.at("TIM23 complex")
        self.play(Indicate(mc[3],color=ORANGE),run_time=.5)
        self.at("partly unfolded")
        thread=tip_first(16,.75)
        self.play(Transform(loose,thread),run_time=1.2)
        self.play(loose.animate.shift(RIGHT*1.65),run_time=.8)
        self.finish()


class S13bPull(SpokenScene):
    def construct(self):
        self.add(ambient(14),mito_close(),T("schematic, not to scale",22,TEXT).move_to([5.05,-3.48,0]))
        thread=tip_first(17,1.75); self.add(thread)
        self.at("membrane potential")
        signs=VGroup(*[T("+",25,GOLD).move_to([.85,y,0]) for y in (-1.75,1.15,2.0)],
                     *[T("−",25,TEXT).move_to([1.7,y,0]) for y in (-1.75,1.15,2.0)])
        lab=T("membrane potential",28,TEXT).move_to([-2.8,2.5,0]); self.play(FadeIn(signs),FadeIn(lab),run_time=.55)
        self.at("pulls on")
        arrow=Arrow([1.75,.72,0],[3.3,.72,0],color=GOLD,stroke_width=6,buff=0); self.play(GrowArrow(arrow),thread.animate.shift(RIGHT*.7),run_time=.7)
        self.at("HSB70")
        clamps=VGroup(dark_chip("Hsp70 (ATP)",GREY).move_to([3.35,-.3,0]),
                      dark_chip("Hsp70",GREY).move_to([3.7,-.3,0]))
        self.play(FadeIn(clamps[0]),run_time=.5)
        self.play(thread.animate.shift(RIGHT*.65),ReplacementTransform(clamps[0],clamps[1]),run_time=.8)
        back=Arrow([3.4,-1.45,0],[2.3,-1.45,0],color=GREY,buff=0); cross=T("×",40,RED).move_to(back)
        self.at("grip the chain")
        self.play(FadeIn(back),FadeIn(cross),Indicate(clamps[1],color=GREY),run_time=.55)
        self.finish()


class S14Mtx(SpokenScene):
    def construct(self):
        self.add(ambient(15),mito_close(True),T("Eilers and Schatz, 1986",22,GREY).move_to([3.1,-3.4,0]))
        cargo=VGroup(dark_chip("DHFR (mouse enzyme)",GREY),bead_chain(4,4,r=.13)).arrange(RIGHT,buff=.05).move_to([-3.4,GATE_Y,0])
        self.at("mouse enzyme")
        self.play(FadeIn(cargo),run_time=.5)
        self.at("goes in too")
        thread=tip_first(14,.9,.12); self.play(FadeOut(cargo[0]),ReplacementTransform(cargo[1],thread),run_time=.9); self.play(thread.animate.shift(RIGHT*4.1),run_time=.6)
        self.at("methotrexate")
        locked=VGroup(padlock(),dark_chip("DHFR",GREY),bead_chain(4,4,r=.13)).arrange(RIGHT,buff=.08).move_to([-3.2,GATE_Y,0])
        drug=T("methotrexate (drug)",28,RED).move_to([-3.2,-.75,0]); self.play(FadeOut(thread),FadeIn(locked),FadeIn(drug),run_time=.55)
        self.at("import stops")
        self.play(locked.animate.shift([1.38-locked.get_right()[0],0,0]),run_time=.65)
        blocked=dark_chip("complete import blocked",RED).move_to([-2.9,-1.75,0]); self.play(FadeIn(blocked),run_time=.45)
        control=bead_chain(10,3,r=.1,gold_at_end=True).move_to([-2.6,2.0,0]); ctl=T("normal precursor: still enters",28,GREEN).move_to([-2.9,2.6,0])
        self.play(FadeIn(control),FadeIn(ctl),run_time=.35); self.play(control.animate.shift(RIGHT*5.6),run_time=.7)
        self.at("had to unfold")
        self.play(Indicate(locked,color=RED),run_time=.55)
        self.finish()


class S15Skl(SpokenScene):
    def construct(self):
        w=world(16,er_opacity=.3); self.add(w)
        rcut=ribosome(cutaway=True); self.add(rcut)
        tun=ArcBetweenPoints(RIBO_POS+np.array([-.15,.245,0]),mouth(),angle=-.55)
        inside=[tuple(tun.point_from_proportion(t)[:2]) for t in (0,.25,.5,.75)]
        way=inside+out_path()
        kw=dict(n=14,gold=(11,12,13),r=.14)
        ch=nascent(way,4.85,**kw); self.add(ch)          # the last three (gold) are still in the tunnel
        self.at("last three amino acids")
        skl=T("SKL",30,GOLD,weight=BOLD).move_to([-4.55,1.45,0]); point=Line(skl.get_right()+RIGHT*.1,ch[-1].get_center()+LEFT*.2,color=GOLD,stroke_width=3)
        self.play(FadeIn(skl),Create(point),run_time=.5)
        self.at("leave the tunnel")
        self.play(FadeOut(w[5]),FadeOut(point),run_time=.3)
        self.remove(ch); ch=grow(self,way,4.85,6.2,.9,**kw)
        self.at("chain is released")
        self.play(ch.animate.shift(RIGHT*1.0+DOWN*.12),skl.animate.move_to([.3,.0,0]),run_time=.75)
        self.at("read afterwards")
        flash=Circle(radius=.38,color=GOLD,stroke_width=4).move_to(ch[-2].get_center()); self.play(Create(flash),FadeOut(flash),run_time=.65)
        self.finish()


class S16Pex5(SpokenScene):
    def construct(self):
        self.add(ambient(17),er_world(.3),mitochondrion(),T("schematic, not to scale",22,TEXT).move_to([5.05,-3.48,0]))
        p=peroxisome(pos=(-4.7,.6,0),scale=1.75); self.add(p)
        ball=VGroup(*bead_chain(15,0,r=.13)).arrange_in_grid(rows=4,buff=.02).move_to([.8,.2,0])
        skl=VGroup(*bead_chain(3,3,r=.13)).arrange(RIGHT,buff=.02).next_to(ball,RIGHT,buff=.02); self.add(ball,skl)
        self.at("PEX 5")
        pex=chip("PEX5",BLUE,28).move_to([2.65,.35,0]); self.play(FadeIn(pex),run_time=.5)
        self.at("carries")
        self.play(pex.animate.next_to(skl,RIGHT,buff=.05),run_time=.4)
        self.at("finished protein")
        self.play(VGroup(ball,skl,pex).animate.move_to([-1.75,.55,0]),run_time=.7)
        self.at("stays folded")
        tick=T("✓  can stay folded",30,GREEN,weight=BOLD).move_to([1.8,-1.2,0]); self.play(FadeIn(tick),run_time=.5)
        self.at("still debated")
        debate=dark_chip("crossing: debated, not settled",MAGENTA).move_to([-3.75,-1.35,0])
        self.play(FadeIn(debate),run_time=.55)
        self.play(VGroup(ball,skl).animate.move_to([-4.7,.55,0]),pex.animate.move_to([-2.78,.55,0]),run_time=.8)
        self.finish()


class S17Return(SpokenScene):
    def construct(self):
        self.add(world(18))
        rules=VGroup(T("WHERE: the address",28,GOLD,weight=BOLD),T("WHEN: where its reader works",28,TEAL,weight=BOLD)).arrange(DOWN,buff=.08).move_to([2.9,2.85,0]); self.add(rules)
        self.at("address points the way")
        self.play(Indicate(rules,color=GOLD),run_time=.6)
        ermini=VGroup(nascent(out_path(shape=SRP_PATH),1.85,r=.13),srp_on())
        self.at("SRP meets growing chains")
        self.play(FadeIn(ermini),run_time=.7)
        mito=bead_chain(10,3,r=.08,gold_at_end=True).arrange_in_grid(rows=2,buff=.02).move_to([2.8,.3,0])
        self.at("finished ones")
        self.play(FadeIn(mito),mito.animate.move_to([3.45,.3,0]),run_time=.7)
        pball=VGroup(*bead_chain(11,0,r=.08)).arrange_in_grid(rows=3,buff=.01).move_to([-5.15,1.1,0]); tail=bead_chain(3,3,r=.08).next_to(pball,RIGHT,buff=.02); pex=dark_chip("PEX5",BLUE).next_to(tail,RIGHT,buff=.05)
        self.play(FadeIn(pball),FadeIn(tail),FadeIn(pex),VGroup(pball,tail,pex).animate.move_to([-5.25,1.45,0]),run_time=.7)
        self.at("Mitochondria need")
        doors=VGroup(*[RoundedRectangle(width=.24,height=.30,corner_radius=.07,stroke_color=c_,stroke_width=3,fill_color=c_,fill_opacity=.95).move_to([x_,.3+s_*.28,0]) for x_,c_ in ((3.95,BLUE),(4.325,ORANGE)) for s_ in (1,-1)])
        self.play(FadeIn(doors,run_time=.3),Transform(mito,bead_chain(10,3,r=.08,gold_at_end=True).move_to([4.2,.3,0])),run_time=.6)
        self.at("take them folded")
        chlor=VGroup(T("chloroplasts:",28,GREEN),T("mostly like mitochondria",28,GREEN)).arrange(DOWN,buff=.06).move_to([2.5,-2.85,0]); self.play(FadeIn(chlor),Indicate(pball,color=GREEN),run_time=.7)
        self.finish()


class S18End(EndCard):
    LINE = "An exposed address guides where; its machinery helps shape when."
