"""Chapter 2: The Molecule That Does Both Jobs (ap-origins-of-life, AP Topic 7.12).

Colour map: see ../CHAPTERS.md. DNA white (two plain lines with rungs), protein enzymes RED blobs,
monomers/chains GREEN beads, water BLUE droplets, energy YELLOW glints, RNA PURPLE lettered tiles,
clay tan plate. One computed object: the copy-fidelity curve y = 100 x (1088/1100)^L, L = 0 to 200.
Everything else is a labelled cartoon. No molecular structures, no LaTeX.
Cues use the transcript spellings in audio/words.json (e.g. "I pairs", "ribosyme", digits).
"""
from bp_style import *
from bp_parts import scope_tag, countdown

PUR = PURPLE_B
CLAY = LIGHT_BROWN
BADGE_POS = np.array([-5.0, 3.0, 0.0])
BADGE_S = 0.26
CHAIN_Y = -0.4
BR = 0.45            # bead radius in the sea scenes
BDX = 1.25           # bead spacing in the sea scenes


class Sc(SpokenScene):
    def go(self, phrase, *anims, rt=0.8, nth=0, lead=0.2):
        self.at(phrase, lead=lead, nth=nth)
        if anims:
            self.play(*anims, run_time=rt)


def P(x, y):
    return np.array([x, y, 0.0])


def lab(text, x, y, size=32, color=TEXT):
    t = T(text, size, color).move_to(P(x, y))
    bg = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.2, corner_radius=0.1, stroke_width=0,
                          fill_color=BG, fill_opacity=0.8).move_to(t)
    g = VGroup(bg, t)
    g.set_z_index(5)
    return g


def tag_s(color=GREY):
    return scope_tag("schematic", 24, color)


# ------------------------------------------------------------------ shapes
def blob(w, h, color, seed=0.0, fill=0.35, sw=4, n=18, amp=1.0):
    pts = []
    for k in range(n):
        t = TAU * k / n
        r = 1 + amp * (0.10 * np.sin(3 * t + seed) + 0.07 * np.cos(2 * t + 2 * seed))
        pts.append(P(w / 2 * r * np.cos(t), h / 2 * r * np.sin(t)))
    m = VMobject()
    m.set_points_smoothly(pts + [pts[0]])
    m.set_stroke(color, sw)
    m.set_fill(color, fill)
    return m


def dashed_blob(w, h, color, seed=0.0, amp=1.0):
    return DashedVMobject(blob(w, h, color, seed, fill=0, amp=amp), num_dashes=34)


DNA_X, PROT_X = -5.5, 5.4


def make_dna(ghost=False, h=3.2, x=DNA_X):
    g = VGroup()
    for dx in (-0.26, 0.26):
        if ghost:
            g.add(DashedLine(P(x + dx, -h / 2), P(x + dx, h / 2), color=TEXT, stroke_width=5, dash_length=0.2))
        else:
            g.add(Line(P(x + dx, -h / 2), P(x + dx, h / 2), color=TEXT, stroke_width=5))
    for i in range(9):
        y = -h / 2 + 0.2 + i * (h - 0.4) / 8
        g.add(Line(P(x - 0.26, y), P(x + 0.26, y), color=TEXT, stroke_width=3, stroke_opacity=0.5 if ghost else 1))
    return g


def make_prot(ghost=False, x=PROT_X, w=2.0):
    if ghost:
        return dashed_blob(w, 2.7, RED, 1.0).shift(RIGHT * x)
    return blob(w, 2.7, RED, 1.0).shift(RIGHT * x)


class Loop(VGroup):
    """The DNA-protein loop: dna ribbon, protein blob, two arrows, ambient dots (no text inside)."""

    def __init__(self, ghost=False, dots=True):
        super().__init__()
        self.dna = make_dna(ghost)
        self.prot = make_prot(ghost)
        self.arc_t = ArcBetweenPoints(P(PROT_X, 1.7), P(DNA_X, 1.85), angle=1.0, color=TEXT, stroke_width=6)
        self.arc_b = ArcBetweenPoints(P(DNA_X, -1.85), P(PROT_X, -1.7), angle=1.0, color=TEXT, stroke_width=6)
        self.arc_t.add_tip(tip_length=0.34)
        self.arc_b.add_tip(tip_length=0.34)
        self.dots = VGroup()
        if dots and not ghost:
            for i in range(6):
                d = Dot(radius=0.12, color=TEXT)
                d.u = i / 3.0
                d.add_updater(self._mover(self.arc_t, self.arc_b))
                d.set_z_index(3)
                self.dots.add(d)
        self.add(self.dna, self.prot, self.arc_t, self.arc_b, self.dots)
        if ghost:
            self.arcs_stroke(0.3)

    def arcs_stroke(self, o):
        for a in (self.arc_t, self.arc_b):
            for m in a.family_members_with_points():
                m.set_stroke(opacity=o)
                m.set_fill(opacity=0 if m is a else o)

    @staticmethod
    def _mover(a, b):
        def u(d, dt):
            d.u = (d.u + 0.16 * dt) % 2.0
            src = a if d.u < 1 else b
            f = d.u if d.u < 1 else d.u - 1
            d.move_to(src.point_from_proportion(min(max(f, 0), 0.999)))
        return u


LOOP_C = Loop(dots=False).get_center()


def loop_labels():
    return VGroup(T("DNA", 28).move_to(P(-6.25, 0)), T("protein", 28).move_to(P(PROT_X, 0)))


def arrow_labels():
    return VGroup(T("copies", 30).move_to(P(0, 2.25)), T("codes for", 30).move_to(P(0, -2.25)))


def badge_loop():
    L = Loop()
    L.scale(BADGE_S).move_to(BADGE_POS)
    return L


# ------------------------------------------------------------------ tiles (RNA)
def tile(ch, s=0.95, color=PUR, fill=0.4, fs=None):
    fs = fs or int(round(40 * s))
    r = RoundedRectangle(corner_radius=s * 0.2, width=s, height=s, stroke_color=color, stroke_width=3,
                         fill_color=mix(color, fill), fill_opacity=1)
    t = T(ch, fs, TEXT, weight=BOLD).move_to(r)
    g = VGroup(r, t)
    g.letter = ch
    return g


def strand(letters, xs, y, s=0.95, fs=None):
    return VGroup(*[tile(c, s, fs=fs).move_to(P(x, y)) for c, x in zip(letters, xs)])


def backbone(tiles):
    g = VGroup()
    for a, b in zip(tiles[:-1], tiles[1:]):
        ln = Line(a.get_center(), b.get_center(), color=PUR, stroke_width=5)
        ln.add_updater(lambda m, a=a, b=b: m.put_start_and_end_on(a.get_center(), b.get_center()))
        ln.set_z_index(-1)
        g.add(ln)
    return g


S7_LET = "AGCUAUCG"
S7_S = 1.15
S7_XS = [(i - 3.5) * 1.24 for i in range(8)]
S7_Y = 0.55
RING_C = P(2.48, S7_Y)
RING_R = 1.4
S7_LX, S7_RX = -2.48, 2.48          # centres of the left (information) and right (catalyst) halves
XS_SMALL = [(i - 3.5) * 1.02 for i in range(8)]
RING_ANG = (180, 100, 20, -60)
RING_POS = [RING_C + RING_R * P(np.cos(np.radians(a)), np.sin(np.radians(a))) for a in RING_ANG]
COMP = {"A": "U", "U": "A", "G": "C", "C": "G"}


def mix(color, a):
    """The colour as it looks at opacity a over the dark ground, drawn opaque so nothing shows through it."""
    return interpolate_color(ManimColor(BG), ManimColor(color), a)


def bead(r=BR, fill=0.55):
    return Circle(radius=r, stroke_color=GREEN, stroke_width=3, fill_color=mix(GREEN, fill), fill_opacity=1)


def beads_inside(joined=False):
    a, b = bead(0.28), bead(0.28)
    d = 0.28 if joined else 0.4
    return a.move_to(RING_C + LEFT * d), b.move_to(RING_C + RIGHT * d)


def rna_state(folded=True, complement=True, beads=True):
    """The s07 end state (also used by s08, s10, s11): dict of parts."""
    tiles = strand(S7_LET, S7_XS, S7_Y, s=S7_S)
    bb = backbone(tiles)
    if folded:
        for t, p in zip(tiles[4:], RING_POS):
            t.move_to(p)
    parts = {"tiles": tiles, "bb": bb}
    if complement:
        parts["comp"] = VGroup(*[tile(COMP[S7_LET[i]], S7_S, fill=0.18).move_to(P(S7_XS[i], S7_Y - 1.3)) for i in range(4)])
    if beads:
        a, b = beads_inside(True)
        parts["beads"] = VGroup(a, b)
    return parts


# ------------------------------------------------------------------ water, beads, chains
def wander(m, amp=0.2, seed=0.0, sp=0.7):
    m._h = m.get_center().copy()
    m._t = seed * 1.7

    def u(mob, dt):
        mob._t += dt
        mob.move_to(mob._h + P(amp * np.sin(sp * mob._t + seed), amp * np.cos(1.3 * sp * mob._t + 2 * seed)))
    m.add_updater(u)
    return m


def stop(*ms):
    for m in ms:
        m.clear_updaters()


def droplet(x, y, s=0.2):
    g = VGroup(Circle(radius=s, stroke_color=BLUE, stroke_width=2, fill_color=BLUE, fill_opacity=0.85),
               Triangle(stroke_color=BLUE, stroke_width=2, fill_color=BLUE, fill_opacity=0.85).scale(s).shift(UP * s * 0.85))
    return g.move_to(P(x, y))


def wave_line(y=1.8, color=BLUE):
    m = VMobject(stroke_color=color, stroke_width=4)
    m.t = 0.0

    def f(mob, dt):
        mob.t += dt
        xs = np.linspace(-6.95, 6.95, 36)
        mob.set_points_smoothly([P(x, y + 0.08 * np.sin(1.3 * x + 1.7 * mob.t)) for x in xs])
    m.add_updater(f)
    f(m, 0)
    return m


def sea():
    rect = Rectangle(width=14.3, height=5.5, stroke_width=0, fill_color=BLUE, fill_opacity=0.12).move_to(P(0, -0.95))
    rect.set_z_index(-5)
    return VGroup(rect, wave_line())


def chain_xs(n):
    return [(k - 2.5) * BDX for k in range(n)]


LOOSE = [P(-5.6, 0.9), P(5.5, 0.7), P(5.7, -2.2), P(-5.2, -2.2), P(-1.6, -2.6), P(1.6, 1.2)]


class Chain:
    """A row of GREEN beads joined by links; brk() moves the two parts apart, rejoin() brings them back."""

    def __init__(self, xs, y=CHAIN_Y, r=BR):
        self.r = r
        self.beads = [bead(r).move_to(P(x, y)) for x in xs]
        self.home = [b.get_center().copy() for b in self.beads]
        self.links = [Line(self.home[i] + RIGHT * r, self.home[i + 1] - RIGHT * r, color=GREEN, stroke_width=8)
                      for i in range(len(xs) - 1)]
        self.lhome = [l.get_center().copy() for l in self.links]
        self.cut = None

    def group(self):
        return VGroup(*self.links, *self.beads)

    def brk(self, k, gap=0.55):
        self.cut = k
        an = [FadeOut(self.links[k])]
        for i, b in enumerate(self.beads):
            an.append(b.animate.move_to(self.home[i] + RIGHT * (gap / 2 if i > k else -gap / 2)))
        for j, l in enumerate(self.links):
            if j != k:
                an.append(l.animate.move_to(self.lhome[j] + RIGHT * (gap / 2 if j > k else -gap / 2)))
        return an

    def rejoin(self):
        k = self.cut
        self.cut = None
        an = [b.animate.move_to(self.home[i]) for i, b in enumerate(self.beads)]
        an += [l.animate.move_to(self.lhome[j]) for j, l in enumerate(self.links) if j != k]
        an.append(FadeIn(self.links[k]))
        return an


def tally(j, b):
    nj, nb = M(str(j), 32, GREEN), M(str(b), 32, BLUE)
    lj, lb = T("joined", 30, GREEN), T("broken", 30, BLUE)
    lj.move_to(P(4.4, 3.35))
    lb.move_to(P(4.4, 2.7))
    nj.move_to(P(6.1, 3.35))
    nb.move_to(P(6.1, 2.7))
    return VGroup(lj, lb, nj, nb), nj, nb


def clay_plate():
    plate = Rectangle(width=14.3, height=1.7, stroke_width=0, fill_color=CLAY, fill_opacity=0.85).move_to(P(0, -2.95))
    plate.set_z_index(-2)
    return plate


# ------------------------------------------------------------------ cards
CARD_X = 4.4
CARD_YS = (1.9, 0.2, -1.5)
CARD_TXT = ("(i) genes copied\nas RNA", "(ii) copying needs\nbase pairing", "(iii) no encoded\nprotein catalysts")


def card(i, lit=False, dim=False):
    box = RoundedRectangle(corner_radius=0.16, width=4.7, height=1.3, stroke_color=TEXT, stroke_width=3,
                           fill_color=BG, fill_opacity=1).move_to(P(CARD_X, CARD_YS[i]))
    t = T(CARD_TXT[i], 28, TEXT).align_to(box, LEFT).shift(RIGHT * 0.25)
    t.set_y(CARD_YS[i] - 0.05)
    g = VGroup(box, t)
    if lit:
        box.set_stroke(PUR, 5)
        box.set_fill(PUR, 0.2)
    if dim:
        g.set_opacity(0.6)
    return g


def evidence_tag(i):
    t = T("evidence", 22, TEXT, weight=BOLD)
    r = RoundedRectangle(corner_radius=0.1, width=t.width + 0.25, height=t.height + 0.18, stroke_color=TEXT,
                         stroke_width=2.5, fill_color=BG, fill_opacity=1)
    g = VGroup(r, t.move_to(r))
    return g.move_to(P(CARD_X + 2.35 - 0.2 - r.width / 2, CARD_YS[i] + 0.65))


def cards_group(lit=None, ev=(), dim=()):
    g = VGroup()
    for i in range(3):
        g.add(card(i, lit=(i == lit), dim=(i in dim)))
    for i in ev:
        g.add(evidence_tag(i))
    return g


def stamp(s, x, y, color=TEXT, size=30):
    t = T(s, size, color)
    r = RoundedRectangle(width=t.width + 0.45, height=t.height + 0.34, corner_radius=0.12, stroke_color=color,
                         stroke_width=2.5, fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t).move_to(P(x, y))


# =================================================================== scenes
class S00Title(TitleCard):
    LESSON = "How Life May Have Begun"
    TITLE = "The Molecule That Does Both Jobs"

    def construct(self):
        L = Loop(dots=False)
        L.dna.set_opacity(0.22)
        L.prot.set_opacity(0.22)
        L.arcs_stroke(0.22)
        self.add(L)
        super().construct()


class S01Loop(Sc):
    def construct(self):
        L = Loop()
        labs = loop_labels()
        self.play(FadeIn(L.dna), FadeIn(L.prot), FadeIn(labs), run_time=1.2)
        self.go("copying DNA", Create(L.arc_t), rt=1.3)
        al = arrow_labels()
        self.go("enzymes", FadeIn(al[0]), rt=0.6)
        self.go("making those proteins", Create(L.arc_b), rt=1.3)
        self.go("the information", FadeIn(al[1]), rt=0.6)
        self.add(L.dots)
        self.play(FadeIn(L.dots), run_time=0.6)
        q = T("?", 150, GOLD, weight=BOLD).move_to(P(0, 0))
        self.go("which came first", FadeIn(q, scale=0.6), rt=0.8)
        self.finish()


SEA_START = [P(-4.6, -1.9), P(-3.0, 1.0), P(-1.0, -1.8), P(1.0, 1.0), P(3.2, -1.9), P(4.6, 0.9)]
PAIRS = [((2, 3), (2,)), ((1, 4), (1, 3)), ((0, 5), (0, 4))]   # (beads that fly in, links drawn after)


class S02Chains(Sc):
    def construct(self):
        L = Loop()
        labs = VGroup(loop_labels(), arrow_labels(), T("?", 150, GOLD, weight=BOLD).move_to(P(0, 0)))
        self.add(L, labs)
        sea_g = sea()
        ch = Chain(chain_xs(6))
        for i, b in enumerate(ch.beads):
            b.move_to(SEA_START[i])
            wander(b, 0.25, i)
        loose = [bead().move_to(h) for h in LOOSE]
        for i, b in enumerate(loose):
            wander(b, 0.25, i + 3)
        self.play(FadeOut(labs), run_time=0.4)
        self.play(L.animate.scale(BADGE_S).move_to(BADGE_POS), FadeIn(sea_g),
                  *[FadeIn(b) for b in ch.beads + loose], run_time=1.3)
        self.at("chains", lead=0.3)
        for beads_ix, links_ix in PAIRS:
            for i in beads_ix:
                stop(ch.beads[i])
            self.play(*[ch.beads[i].animate.move_to(ch.home[i]) for i in beads_ix], run_time=0.5)
            self.play(*[Create(ch.links[j]) for j in links_ix], run_time=0.25)
        poly = lab("polymer", 0, 0.65)
        self.go("polymers", FadeIn(poly), rt=0.6)
        mono = lab("monomer", 5.5, -0.45)
        self.go("monomers", FadeIn(mono), rt=0.6)
        self.go("end to end", *[Indicate(l, color=YELLOW, scale_factor=1.0) for l in ch.links], rt=1.2)
        self.add(tag_s())
        self.finish()


def world_chain(n=6):
    s = sea()
    badge = badge_loop()
    ch = Chain(chain_xs(n))
    return s, badge, ch


class S03Water(Sc):
    def construct(self):
        s, badge, ch = world_chain(7)
        loose = [bead().move_to(LOOSE[i]) for i in (0, 2, 3, 4, 5)]
        for i, b in enumerate(loose):
            wander(b, 0.25, i + 3)
        last = ch.beads[6]
        last.move_to(LOOSE[1])
        wander(last, 0.25, 4)
        self.add(s, badge, *ch.links[:5], *ch.beads[:6], *loose, last, tag_s())
        jn, nj, nb = tally(1, 1)
        tag1 = lab("link forms: water released", 2.0, -1.95, 32, BLUE)
        tag2 = lab("water breaks links", 2.0, -1.95, 32, BLUE)
        self.at("each link", lead=0.5)
        stop(last)
        self.play(last.animate.move_to(ch.home[6]), run_time=0.6)
        jx = (ch.home[5][0] + ch.home[6][0]) / 2
        d1 = droplet(jx, CHAIN_Y)
        self.play(Create(ch.links[5]), FadeIn(d1), run_time=0.25)
        self.play(d1.animate.shift(UP * 0.9), run_time=0.5)
        self.at("releasing", lead=0.2)
        self.play(FadeIn(tag1), d1.animate.shift(UP * 0.8).set_opacity(0.1), run_time=0.6)
        self.remove(d1)
        xs = [ch.home[k][0] + 0.625 for k in (1, 2, 3)]
        rain = [droplet(x, 3.6) for x in xs]
        self.at("water drives", lead=0.3)
        self.add(*rain)
        self.play(*[d.animate.move_to(P(d.get_center()[0], 0.35)) for d in rain], run_time=1.5)
        self.play(FadeOut(rain[0]), FadeOut(rain[2]), run_time=0.2)
        self.at("breaking links", lead=0.1)
        self.play(FadeOut(rain[1]), *ch.brk(2), FadeOut(tag1), run_time=0.6)
        self.play(FadeIn(tag2), run_time=0.3)
        self.at("in a pond", lead=0.2)
        self.play(FadeIn(jn), run_time=0.5)

        def cyc_join(n_j):
            self.play(*ch.rejoin(), Transform(nj, M(str(n_j), 32, GREEN).move_to(nj)), run_time=0.6)

        def cyc_break(k, n_b):
            x = (ch.home[k][0] + ch.home[k + 1][0]) / 2
            d = droplet(x, 2.2)
            self.add(d)
            self.play(d.animate.move_to(P(x, 0.35)), run_time=0.4)
            self.play(FadeOut(d), *ch.brk(k), Transform(nb, M(str(n_b), 32, BLUE).move_to(nb)), run_time=0.35)
        self.at("chains", lead=0.25)
        cyc_join(2)
        cyc_break(4, 2)
        self.at("as fast", lead=0.1)
        cyc_join(3)
        cyc_break(1, 3)
        self.play(*ch.rejoin(), Transform(nj, M("4", 32, GREEN).move_to(nj)), run_time=0.5)
        self.finish()


Y_CLAY = -1.65   # bead centres resting on the clay
XA, XC, XB = chain_xs(7)[0] - BDX, chain_xs(7)[0] - 2 * BDX, chain_xs(7)[-1] + BDX


class S04Clay(Sc):
    def construct(self):
        s, badge, ch = world_chain(7)
        A, B, C = bead().move_to(LOOSE[0]), bead().move_to(LOOSE[2]), bead().move_to(LOOSE[3])
        extra = [bead().move_to(LOOSE[4]), bead().move_to(LOOSE[5])]
        for i, b in enumerate([A, B, C] + extra):
            wander(b, 0.25, i + 3)
        plate = clay_plate().shift(DOWN * 2.4)
        sc = tag_s(TEXT)
        self.add(s, badge, ch.group(), A, B, C, *extra, plate, sc)
        self.at("surface", lead=0.2)
        self.play(plate.animate.shift(UP * 2.4), FadeOut(VGroup(*extra)), run_time=1.3)
        claylab = lab("clay surface", -4.6, -0.75, 32, CLAY)
        self.at("A clay particle", lead=0.1)
        stop(A, B, C)
        self.play(ch.group().animate.shift(UP * (Y_CLAY - CHAIN_Y)), A.animate.move_to(P(XA, Y_CLAY)),
                  C.animate.move_to(P(XC, Y_CLAY)), B.animate.move_to(P(XB, Y_CLAY)), FadeIn(claylab), run_time=1.1)
        self.at("hold monomers", lead=0.2)
        self.play(Indicate(VGroup(A, B, C), color=YELLOW, scale_factor=1.08), run_time=1.0)
        drops = [droplet(x, 3.6) for x in (-1.9, 0.0, 1.9)]
        self.at("close together", lead=0.2)
        self.add(*drops)
        self.play(*[d.animate.move_to(P(d.get_center()[0], -0.95)) for d in drops], run_time=1.6)
        self.play(*[FadeOut(d, scale=1.6) for d in drops], run_time=0.4)
        self.at("growing chain", lead=0.2)
        link = Line(P(XB - 1.25 + BR, Y_CLAY), P(XB - BR, Y_CLAY), color=GREEN, stroke_width=8)
        self.play(Create(link), Indicate(B, color=YELLOW, scale_factor=1.15), run_time=0.8)
        self.finish()


# ---- Ferris: a small-bead row (two lines of up to 23) on the clay, fed in batches of activated nucleotides
ROW_R = 0.19
ROW_DX = 0.54


def slot(n):
    # one serpentine chain: row 1 left to right, row 2 back right to left above it
    k = n % 23 if n < 23 else 22 - (n % 23)
    return P(-6.05 + k * ROW_DX, -1.9 + (n // 23) * 0.8)


def row_bead(n):
    return bead(ROW_R, 0.7).move_to(slot(n))


def row_link(n):
    a, b = slot(n), slot(n + 1)
    d = (b - a) / np.linalg.norm(b - a)
    return Line(a + d * ROW_R, b - d * ROW_R, color=GREEN, stroke_width=4)


def row_group(n):
    links = [row_link(i) for i in range(n - 1)]
    return VGroup(*links, *[row_bead(i) for i in range(n)])


class S05Ferris(Sc):
    def construct(self):
        s, plate, badge = sea(), clay_plate(), badge_loop()
        cx = chain_xs(7)
        big = Chain(cx, y=Y_CLAY)
        A, B, C = bead().move_to(P(XA, Y_CLAY)), bead().move_to(P(XB, Y_CLAY)), bead().move_to(P(XC, Y_CLAY))
        link = Line(P(XB - 1.25 + BR, Y_CLAY), P(XB - BR, Y_CLAY), color=GREEN, stroke_width=8)
        clay_l = lab("clay surface", -4.6, -0.75, 32, CLAY)
        old = VGroup(big.group(), A, B, C, link)
        amb = [bead(0.2, 0.3).move_to(P(x, y)) for x, y in [(-5.8, 1.2), (-2.6, 0.3), (0.5, 1.4), (3.4, 0.4), (5.9, 1.3), (-0.8, -0.5), (2.2, 1.6), (-4.4, 1.5)]]
        for i, b in enumerate(amb):
            wander(b, 0.3, i)
        self.add(s, plate, badge, *amb, old, clay_l, tag_s(TEXT))
        small = row_group(8)
        self.play(FadeOut(clay_l), ReplacementTransform(old, small), run_time=1.2)
        n = 8
        day = T("Day 1", 38, TEXT).move_to(P(5.2, 3.3))

        def batch(k, run=1.1):
            nonlocal n
            rng = np.random.RandomState(n)
            fall, new = [], VGroup()
            for i in range(k):
                tgt = slot(n + i)
                b = bead(0.28, 0.8).move_to(P(float(np.clip(tgt[0] + rng.uniform(-2.0, 2.0), -6.2, 6.2)), rng.uniform(-0.3, 1.9)))
                g = Dot(radius=0.09, color=YELLOW).move_to(b.get_center() + P(0.2, 0.2))
                new.add(VGroup(b, g))
                fall.append((b, g, tgt))
            self.play(FadeIn(new), run_time=0.2)
            self.play(*[VGroup(b, g).animate.move_to(t) for b, g, t in fall], run_time=run * 0.55)
            links = VGroup(*[row_link(n - 1 + i) for i in range(k)])
            self.play(*[FadeOut(g) for b, g, t in fall], *[b.animate.scale(ROW_R / 0.28).set_fill(mix(GREEN, 0.7)) for b, g, t in fall],
                      Create(links), run_time=run * 0.25)
            n += k

        self.at("fed", lead=0.3)
        self.add(day)
        self.play(FadeIn(day), run_time=0.2)
        batch(8)
        self.at("day after day", lead=0.2)
        self.play(Transform(day, T("Day 2", 38, TEXT).move_to(day)), run_time=0.2)
        batch(8)
        self.play(Transform(day, T("Day 3", 38, TEXT).move_to(day)), run_time=0.2)
        batch(8)
        brace = Brace(VGroup(*[row_bead(i) for i in range(8)]), DOWN, color=TEXT, buff=0.12)
        self.at("short starting chain", lead=0.2)
        self.play(GrowFromCenter(brace), FadeOut(day), run_time=0.6)
        tag = T("RNA-like chain", 32, PUR).move_to(P(-3.4, -0.35))
        self.go("chain grew", FadeIn(tag), rt=0.5)
        self.at("grew to", lead=0.2)
        t1 = T("short starting chain  →  40 to 50 units", 36, TEXT).move_to(P(1.2, 3.3))
        t2 = T("Ferris et al., 1996", 28, TEXT).move_to(P(1.2, 2.7))
        self.play(FadeOut(brace), FadeIn(t1), FadeIn(t2), run_time=0.5)
        batch(7, 1.0)
        batch(7, 1.0)
        self.finish()


class S06Both(Sc):
    def construct(self):
        s, plate, L = sea(), clay_plate(), badge_loop()
        row = row_group(46)
        t1 = T("short starting chain  →  40 to 50 units", 36, TEXT).move_to(P(1.2, 3.3))
        t2 = T("Ferris et al., 1996", 28, TEXT).move_to(P(1.2, 2.7))
        tag = T("RNA-like chain", 32, PUR).move_to(P(-3.4, -0.35))
        old = VGroup(s, plate, row, t1, t2, tag)
        sc = tag_s(TEXT)
        self.add(old, L, sc)
        self.at("chains are possible", lead=-1.2)
        self.play(old.animate.shift(DOWN * 4.5).set_opacity(0), FadeOut(sc), run_time=1.2)
        self.at("back to the loop", lead=0.1)
        self.play(L.animate.scale(1 / BADGE_S).move_to(LOOP_C), run_time=1.3)
        labs, al = loop_labels(), arrow_labels()
        self.go("a gene needs", FadeIn(labs), FadeIn(al), Indicate(L.dna, color=YELLOW, scale_factor=1.08), rt=1.0)
        self.go("the copier needs", Indicate(L.prot, color=YELLOW, scale_factor=1.1), rt=1.0)
        cardc = stamp("one molecule,\nboth jobs?", 0, 0, GOLD, 36)
        self.go("one molecule", FadeIn(cardc, scale=0.8), rt=0.7)
        self.go("break it", Indicate(cardc, color=YELLOW, scale_factor=1.08), rt=0.8)
        self.finish()


def side_pair():
    """DNA and protein (with labels) at the s10 side positions: dna, prot, dna label, protein label."""
    return VGroup(make_dna(False, x=S10_DX), make_prot(False, x=S10_PX, w=S10_PW),
                  T("DNA", 28).move_to(P(S10_DX, -2.1)), T("protein", 26).move_to(P(S10_PX, 0)))


class S07Rna(Sc):
    def construct(self):
        L = Loop(dots=False)
        labs, al = loop_labels(), arrow_labels()
        cardc = stamp("one molecule,\nboth jobs?", 0, 0, GOLD, 36)
        self.add(L, labs, al, cardc)
        tiles = strand(S7_LET, S7_XS, S7_Y, s=S7_S).shift(UP * 4.4)
        bb = backbone(tiles)
        self.add(bb)
        sp = side_pair()     # DNA and protein stay, moved to the s10 places, while the strand takes the centre
        self.play(FadeOut(VGroup(cardc, al, L.arc_t, L.arc_b)), Transform(L.dna, sp[0]), Transform(L.prot, sp[1]),
                  Transform(labs[0], sp[2]), Transform(labs[1], sp[3]), tiles.animate.shift(DOWN * 4.4), run_time=1.5)
        comp = VGroup(*[tile(COMP[S7_LET[i]], S7_S, fill=0.18).move_to(P(S7_XS[i], S7_Y - 1.3)) for i in range(4)])
        self.at("carries information", lead=0.2)
        self.play(FadeIn(comp, shift=UP * 0.8), run_time=1.4)
        info = T("information", 34, TEXT).move_to(P(S7_LX, -2.7))
        self.go("copied", FadeIn(info), rt=0.5)
        a, b = bead(0.28), bead(0.28)
        a.move_to(P(1.8, -1.9))
        b.move_to(P(2.6, -1.9))
        self.go("like a protein", FadeIn(a), FadeIn(b), rt=0.6)
        self.at("can fold", lead=0.3)
        a2, b2 = beads_inside(False)
        self.play(*[t.animate.move_to(p) for t, p in zip(tiles[4:], RING_POS)], a.animate.move_to(a2), b.animate.move_to(b2),
                  run_time=1.0)
        self.at("speed up", lead=0.2)
        self.play(a.animate.move_to(RING_C + LEFT * 0.28), b.animate.move_to(RING_C + RIGHT * 0.28), run_time=0.4)
        cat = T("catalyst", 34, TEXT).move_to(P(S7_RX, -2.7))
        self.at("reaction", lead=0.2)
        self.play(Flash(RING_C, color=YELLOW, flash_radius=0.8, line_length=0.25), FadeIn(cat), run_time=0.5)
        self.add(tag_s())
        self.finish()


TX = [(i - 2.5) * 1.4 for i in range(6)]
TY, CY = 1.65, 0.2
LET6 = "AGCUAU"


class S08Pairing(Sc):
    def construct(self):
        st = rna_state()
        info = T("information", 34, TEXT).move_to(P(S7_LX, -2.7))
        cat = T("catalyst", 34, TEXT).move_to(P(S7_RX, -2.7))
        sp = side_pair()
        self.add(st["bb"], st["tiles"], st["comp"], st["beads"], info, cat, sp)
        old = st["tiles"][:4]
        gone = VGroup(st["comp"], st["beads"], info, cat, *st["tiles"][4:], st["bb"], sp)
        extra = VGroup(*[tile(LET6[i], 1.2, fs=48).move_to(P(TX[i], TY)) for i in (4, 5)])
        self.play(FadeOut(gone), FadeIn(extra), *[old[i].animate.scale(1.2 / S7_S).move_to(P(TX[i], TY)) for i in range(4)],
                  run_time=1.3)
        lab_t = T("template", 32, PUR).move_to(P(-5.6, TY))
        lab_n = T("new strand", 32, PUR).move_to(P(-5.55, CY))
        self.play(FadeIn(lab_t), FadeIn(lab_n), run_time=0.5)

        def come(i):
            t = tile(COMP[LET6[i]], 1.2, fill=0.18, fs=48).move_to(P(TX[i], -3.0))
            self.add(t)
            return t.animate.move_to(P(TX[i], CY))
        tag1 = T("A – U", 46, TEXT).move_to(P(-1.7, -2.3))
        tag2 = T("G – C", 46, TEXT).move_to(P(1.7, -2.3))
        self.at("pairs with", lead=0.6)
        self.play(come(0), run_time=0.9)
        self.play(FadeIn(tag1), run_time=0.3)
        self.at("pairs with", nth=1, lead=0.6)
        self.play(come(1), run_time=0.9)
        self.play(FadeIn(tag2), run_time=0.3)
        wrong = tile("A", 1.2, fill=0.18, fs=48).move_to(P(TX[2] + 1.6, -3.0))
        self.add(wrong)
        self.play(wrong.animate.move_to(P(TX[2], -1.15)), run_time=0.6)
        self.play(wrong.animate.shift(LEFT * 0.14), run_time=0.07)
        self.play(wrong.animate.shift(RIGHT * 0.28), run_time=0.07)
        self.play(wrong.animate.shift(LEFT * 0.28), run_time=0.07)
        self.play(wrong.animate.shift(RIGHT * 0.14), run_time=0.07)
        self.play(wrong.animate.shift(DOWN * 1.2 + RIGHT * 1.6).set_opacity(0), run_time=0.5)
        self.at("template sets", lead=0.6)
        self.play(*[come(i) for i in (2, 3, 4, 5)], run_time=1.1, lag_ratio=0.3)
        lab = T("template sets the order", 40, TEXT).move_to(P(0, -3.3))
        self.at("the order", lead=0.2)
        self.play(FadeIn(lab), run_time=0.5)
        self.add(tag_s())
        self.finish()


class S09Ribozyme(Sc):
    def construct(self):
        c = P(0, 0.2)
        tiles = VGroup()
        for ch, a in zip(S7_LET[4:], RING_ANG):
            tiles.add(tile(ch, 1.3, fs=52).move_to(c + 1.9 * P(np.cos(np.radians(a)), np.sin(np.radians(a)))))
        bb = backbone(tiles)
        self.add(bb)
        self.play(FadeIn(tiles), run_time=1.0)

        def pair():
            return bead(0.38).move_to(c + LEFT * 0.55), bead(0.38).move_to(c + RIGHT * 0.55)
        a1, b1 = pair()
        self.at("an RNA", lead=0.1)
        self.play(FadeIn(a1), FadeIn(b1), run_time=0.5)
        self.at("speeds up", lead=0.3)
        self.play(a1.animate.shift(RIGHT * 0.3), b1.animate.shift(LEFT * 0.3), run_time=0.3)
        l1 = Line(a1.get_center(), b1.get_center(), color=GREEN, stroke_width=12).set_z_index(-1)
        self.play(Create(l1), run_time=0.15)
        out = VGroup(a1, b1, l1)
        self.play(out.animate.shift(DOWN * 3.2).set_opacity(0), run_time=0.5)
        a2, b2 = pair()
        both = VGroup(a2, b2)
        self.play(FadeIn(both, shift=UP * 3.2), run_time=0.5)
        self.play(a2.animate.shift(RIGHT * 0.3), b2.animate.shift(LEFT * 0.3), run_time=0.25)
        l2 = Line(a2.get_center(), b2.get_center(), color=GREEN, stroke_width=12).set_z_index(-1)
        self.play(Create(l2), run_time=0.15)
        lab = T("ribozyme", 46, PUR).move_to(P(0, 3.3))
        self.at("called a", lead=0.2)
        self.play(FadeIn(lab), run_time=0.6)
        self.add(tag_s())
        self.finish()


S10_DX, S10_PX, S10_PW = -6.1, 5.9, 1.5


class S10Idea(Sc):
    def construct(self):
        dna, prot = make_dna(False, x=S10_DX), make_prot(False, x=S10_PX, w=S10_PW)
        dl = T("DNA", 28).move_to(P(S10_DX, -2.1))
        pl = T("protein", 26).move_to(P(S10_PX, 0))
        st = rna_state()
        self.add(st["bb"], st["tiles"], st["comp"], st["beads"], tag_s())
        self.play(FadeIn(VGroup(dna, prot, pl, dl)), run_time=0.8)
        l1 = T("copied: base pairing", 34, TEXT).move_to(P(S7_LX, -2.7))
        l2 = T("chemistry: folding", 34, TEXT).move_to(P(S7_RX, -2.7))
        self.at("can be copied", lead=0.2)
        self.play(FadeIn(l1), run_time=0.6)
        self.at("do chemistry", lead=0.2)
        self.play(FadeIn(l2), run_time=0.6)
        grp = VGroup(st["tiles"], st["comp"], st["beads"])
        self.at("RNA does both", lead=0.2)
        self.play(Indicate(grp, color=PUR, scale_factor=1.05), run_time=1.2)
        g1 = T("gene", 36, PUR).move_to(P(S7_LX, 3.1))
        g2 = T("enzyme", 36, PUR).move_to(P(S7_RX, 3.1))
        self.go("gene", FadeIn(g1), rt=0.5)
        self.go("enzyme", FadeIn(g2), rt=0.5)
        dg, pg = make_dna(True, x=S10_DX), make_prot(True, x=S10_PX, w=S10_PW)
        later1 = T("later?", 30).move_to(P(S10_DX, -2.1))
        later2 = T("later?", 30).move_to(P(S10_PX, 0))
        self.at("before cells", lead=0.2)
        self.play(Transform(dna, dg), Transform(prot, pg), FadeOut(dl), FadeOut(pl), run_time=1.0)
        self.play(FadeIn(later1), FadeIn(later2), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ the three assumptions
COL_X = -6.0
COL_YS = [2.66 - 0.76 * i for i in range(8)]


class S11Three(Sc):
    def construct(self):
        st = rna_state()
        dna, prot = make_dna(True, x=S10_DX), make_prot(True, x=S10_PX, w=S10_PW)
        l1 = T("copied: base pairing", 34, TEXT).move_to(P(S7_LX, -2.7))
        l2 = T("chemistry: folding", 34, TEXT).move_to(P(S7_RX, -2.7))
        g1 = T("gene", 36, PUR).move_to(P(S7_LX, 3.1))
        g2 = T("enzyme", 36, PUR).move_to(P(S7_RX, 3.1))
        t1 = T("later?", 30).move_to(P(S10_DX, -2.1))
        t2 = T("later?", 30).move_to(P(S10_PX, 0))
        junk = VGroup(dna, prot, l1, l2, g1, g2, t1, t2, st["comp"], st["beads"])
        self.add(st["bb"], st["tiles"], junk)
        self.play(FadeOut(junk), run_time=0.5)
        col = [P(COL_X, y) for y in COL_YS]
        hyp = T("RNA world\nhypothesis", 50, PUR).move_to(P(-1.5, 0.2))
        self.play(*[t.animate.scale(0.72 / S7_S).move_to(p) for t, p in zip(st["tiles"], col)], run_time=1.2)
        self.play(FadeIn(hyp), run_time=0.5)
        rl = T("RNA", 30, PUR).move_to(P(COL_X, -3.5))
        self.play(FadeIn(rl), run_time=0.3)
        cs = cards_group()
        self.at("three", lead=0.3)
        self.play(FadeIn(cs[0], shift=LEFT * 0.4), run_time=0.5)
        self.wait(0.3)
        self.play(FadeIn(cs[1], shift=LEFT * 0.4), run_time=0.5)
        self.wait(0.3)
        self.play(FadeIn(cs[2], shift=LEFT * 0.4), run_time=0.5)
        self.at("evidence", lead=0.2)
        self.play(LaggedStart(*[Indicate(c, color=PUR, scale_factor=1.04) for c in cs], lag_ratio=0.3), run_time=1.4)
        self.finish()


def column_state():
    tiles = strand(S7_LET, [COL_X] * 8, 0, s=0.72, fs=29)
    for t, y in zip(tiles, COL_YS):
        t.move_to(P(COL_X, y))
    return tiles, backbone(tiles)


T9X = [-6.3 + 0.86 * i for i in range(9)]
T9L = S7_LET + "A"


class S12One(Sc):
    def construct(self):
        tiles, bb = column_state()
        rl = T("RNA", 30, PUR).move_to(P(COL_X, -3.5))
        cs = cards_group()
        self.add(bb, tiles, rl, cs)
        self.play(cs[0][0].animate.set_stroke(PUR, 5).set_fill(PUR, 0.2), cs[1].animate.set_opacity(0.6),
                  cs[2].animate.set_opacity(0.6), FadeOut(rl), run_time=0.6)
        TYr, SY = 1.55, 0.5
        extra = tile(T9L[8], 0.82).move_to(P(T9X[8], TYr))
        self.play(*[t.animate.scale(0.82 / 0.72).move_to(P(T9X[i], TYr)) for i, t in enumerate(tiles)],
                  FadeIn(extra), run_time=1.2)
        strand_t = [tile(COMP[T9L[i]], 0.82, fill=0.18).move_to(P(T9X[i], SY)) for i in range(3)]
        rz = blob(1.7, 1.4, PUR, 2.0, fill=0.35).move_to(P(T9X[3], -0.85))
        rzl = T("ribozyme", 28, PUR).move_to(P(T9X[3], -1.85))
        self.at("at some point", lead=0.2)
        self.play(FadeIn(VGroup(*strand_t)), FadeIn(rz), FadeIn(rzl), run_time=0.9)
        info = VGroup(T("up to 14 nucleotides added", 34, TEXT).move_to(P(-2.3, -2.75)),
                      T("Johnston et al., 2001", 28, TEXT).move_to(P(-2.3, -3.35)))
        self.at("copying RNA", lead=0.1)
        for k in range(3, 9):
            t = tile(COMP[T9L[k]], 0.82, fill=0.18).move_to(P(T9X[k], -0.85))
            self.add(t)
            nxt = P(T9X[k + 1] if k < 8 else T9X[8], -0.85)
            self.play(t.animate.move_to(P(T9X[k], SY)), rz.animate.move_to(nxt), rzl.animate.move_to(nxt + DOWN * 1.0),
                      run_time=0.55)
            strand_t.append(t)
            if k == 4:
                self.at("in 2001", lead=0.1)
                self.play(FadeIn(info), run_time=0.4)
            else:
                self.wait(0.45)
        self.at("along a template", lead=0.2)
        self.play(FadeIn(evidence_tag(0), scale=1.3), run_time=0.5)
        self.add(tag_s())
        self.finish()


def mark(x, y0, y1):
    return Line(P(x, y0), P(x, y1), color=TEXT, stroke_width=4)


class S13Two(Sc):
    def construct(self):
        letters = "AGCUAU"
        X = [-5.2 + 1.2 * i for i in range(6)]
        TYr, SY = 1.7, 0.35
        tm = VGroup(*[tile(c, 1.0).move_to(P(x, TYr)) for c, x in zip(letters, X)])
        st = [tile(COMP[letters[i]], 1.0, fill=0.18).move_to(P(X[i], SY)) for i in range(3)]
        marks = [mark(X[i], SY + 0.5, TYr - 0.5) for i in range(3)]
        rz = blob(1.9, 1.5, PUR, 2.0, fill=0.35).move_to(P(X[3], -1.05))
        cs = cards_group(lit=1, ev=(0,), dim=(0,))
        cs[1][0].set_stroke(PUR, 5).set_fill(PUR, 0.2)
        self.add(tm, *st, rz, cs, tag_s())
        self.at("base pairing", lead=0.3)
        self.play(*[FadeIn(m) for m in marks], run_time=0.8)
        tag = T("paired: copying", 34, TEXT).move_to(P(-1.9, -2.7))
        t3 = tile(COMP[letters[3]], 1.0, fill=0.18).move_to(P(X[3], -1.05))
        self.add(t3)
        self.at("kept copying", lead=0.2)
        self.play(t3.animate.move_to(P(X[3], SY)), rz.animate.move_to(P(X[4], -1.05)), run_time=0.9)
        m3 = mark(X[3], SY + 0.5, TYr - 0.5)
        self.play(FadeIn(m3), FadeIn(tag), run_time=0.4)
        tag_b = T("end not paired: copying slows", 34, TEXT).move_to(P(-1.9, -2.7))
        wrong = tile("C", 1.0, fill=0.18).move_to(P(X[3], SY - 0.45)).rotate(0.25)
        self.at("only when", lead=0.2)
        self.play(FadeOut(m3), FadeOut(t3), FadeIn(wrong), FadeOut(tag), run_time=0.5)
        self.play(FadeIn(tag_b), Rotate(rz, 0.18), run_time=0.2)
        self.play(Rotate(rz, -0.36), run_time=0.3)
        self.play(Rotate(rz, 0.18), run_time=0.15)
        tag_c = T("paired: copying", 34, TEXT).move_to(P(-1.9, -2.7))
        t3b = tile(COMP[letters[3]], 1.0, fill=0.18).move_to(P(X[3], SY))
        self.at("strand paired", lead=0.2)
        self.play(FadeOut(wrong), FadeOut(tag_b), run_time=0.3)
        self.play(FadeIn(t3b), FadeIn(m3), FadeIn(tag_c), run_time=0.5)
        t4 = tile(COMP[letters[4]], 1.0, fill=0.18).move_to(P(X[4], -1.05))
        self.add(t4)
        self.at("with the template", lead=0.4)
        self.play(t4.animate.move_to(P(X[4], SY)), rz.animate.move_to(P(X[5], -1.05)), run_time=0.9)
        self.play(FadeIn(mark(X[4], SY + 0.5, TYr - 0.5)), FadeIn(evidence_tag(1)), run_time=0.5)
        self.finish()


class S14Three(Sc):
    def construct(self):
        cs = cards_group(lit=2, ev=(0, 1), dim=(0, 1))
        cs[2][0].set_stroke(PUR, 5).set_fill(PUR, 0.2)
        self.add(cs)
        prot = dashed_blob(3.0, 2.5, RED, 1.0).move_to(P(-2.5, 0.5))
        pt = T("encoded proteins", 34, RED).move_to(P(-2.5, 2.5))
        self.play(FadeIn(prot), run_time=0.8)
        home, clk = prot.get_center().copy(), [0.0]

        def drift(m, dt):                # slow drift (starts at rest): the hold here was an 8 s freeze
            clk[0] += dt
            m.move_to(home + P(0.45 * np.sin(0.6 * clk[0]), -0.25 * (1 - np.cos(0.6 * clk[0]))))
            m.rotate(0.12 * dt)
        prot.add_updater(drift)
        self.at("encoded proteins", lead=0.2)
        self.play(FadeIn(pt), run_time=0.6)
        self.at("does not mean", lead=0.1)
        self.play(FadeOut(prot), FadeOut(pt), run_time=0.6)
        beads = VGroup(*[bead(0.4).move_to(P(-7.0 - 1.1 * k, 1.1 + 0.4 * (-1) ** k)) for k in range(3)])
        self.at("there were no", lead=0.2)
        self.add(beads)
        self.play(beads.animate.shift(RIGHT * 2.5), run_time=1.0, rate_func=linear)
        aa = T("amino acids: maybe present", 34, GREEN).move_to(P(-2.5, -0.55))
        self.at("amino acids", lead=0.2)
        self.play(FadeIn(aa), beads.animate.shift(RIGHT * 4.5), run_time=1.8, rate_func=linear)
        X = [-2.5 + (i - 3.5) * 0.94 for i in range(8)]
        Y = 1.0
        tiles = strand("AGCUAUCG", X, Y, s=0.86)
        bb = backbone(tiles)
        self.add(bb)
        self.play(FadeOut(aa), FadeOut(beads), FadeIn(tiles), run_time=0.5)
        self.at("cuts", lead=0.1)
        piece = VGroup(tiles[3], tiles[4], tiles[5])
        self.play(FadeOut(bb[2]), FadeOut(bb[5]), piece.animate.shift(UP * 1.4 + RIGHT * 0.3), run_time=0.6)
        self.at("rejoins", lead=0.2)
        ln = Line(tiles[2].get_center(), tiles[6].get_center(), color=PUR, stroke_width=5).set_z_index(-1)
        ln.add_updater(lambda m: m.put_start_and_end_on(tiles[2].get_center(), tiles[6].get_center()))
        self.add(ln)
        self.play(tiles[6].animate.shift(LEFT * 2.82), tiles[7].animate.shift(LEFT * 2.82),
                  piece.animate.shift(UP * 1.0 + RIGHT * 1.6).set_opacity(0), FadeOut(bb[3]), FadeOut(bb[4]), run_time=0.7)
        t1 = T("self-splicing RNA (Cech, 1982)", 34, TEXT).move_to(P(-2.5, -0.55))
        self.at("RNA with", lead=0.0)
        self.play(FadeIn(t1), run_time=0.5)
        t2 = T("RNase P: the RNA does\nthe catalysis (Altman)", 30, TEXT).move_to(P(-2.5, -2.1))
        self.at("protein at all", lead=0.2)
        self.play(FadeIn(t2), run_time=0.6)
        self.add(tag_s())
        self.finish()


QUESTION = "Predict: what leftover might cells still carry?"


def cell_world():
    cell = Ellipse(width=9.4, height=4.8, stroke_color=TEXT, stroke_width=5, fill_color=TEXT, fill_opacity=0.05).move_to(P(-0.2, -0.5))
    dots = VGroup()
    rng = np.random.RandomState(7)
    for i in range(26):
        a, r = rng.uniform(0, TAU), np.sqrt(rng.uniform(0, 1))
        d = Dot(radius=0.07, color=GREY).set_opacity(0.6).move_to(P(-0.2 + 4.2 * r * np.cos(a), -0.5 + 2.1 * r * np.sin(a)))
        wander(d, 0.2, i)
        dots.add(d)
    q = T(QUESTION, 36, TEXT)
    qb = RoundedRectangle(corner_radius=0.16, width=q.width + 0.6, height=q.height + 0.4, stroke_color=GOLD, stroke_width=3,
                          fill_color=BG, fill_opacity=1).move_to(P(-0.8, 3.15))
    q.move_to(qb)
    return cell, dots, VGroup(qb, q)


class S15Predict(Sc):
    def construct(self):
        cs = cards_group(lit=2, ev=(0, 1), dim=(0, 1))
        cs[2][0].set_stroke(PUR, 5).set_fill(PUR, 0.2)
        self.add(cs)
        cell, dots, qc = cell_world()
        self.play(cs.animate.shift(RIGHT * 3).set_opacity(0), FadeIn(cell), FadeIn(dots), run_time=1.3)
        self.at("what leftover", lead=0.2)
        self.play(FadeIn(qc), run_time=0.7)
        self.add(tag_s())
        self.finish()


class S16Pause(Sc):
    def construct(self):
        cell, dots, qc = cell_world()
        sc = scope_tag("schematic", 24, GREY)
        sc.move_to(P(-5.8, -3.45))
        self.add(cell, dots, qc, sc)
        ring, run = countdown(5.0, center=[6.0, -3.0, 0])
        self.add(ring)
        self.play(run)
        self.finish()


def ribosome():
    big = blob(5.0, 2.8, TEXT, 0.5, fill=0.16, sw=4, amp=0.35).move_to(P(-3.6, -0.4))
    small = blob(3.6, 1.7, TEXT, 1.5, fill=0.28, sw=4, amp=0.35).move_to(P(-3.6, 1.45))
    return VGroup(big, small)


SITE = P(-1.0, 0.75)


def rib_chain():
    return VGroup(*[bead(0.25).move_to(P(-0.4 + 0.58 * k, 0.75)) for k in range(4)])


class S17Ribosome(Sc):
    def construct(self):
        cell, dots, qc = cell_world()
        self.add(cell, dots, qc, tag_s())
        rib = ribosome()
        self.play(FadeOut(qc), cell.animate.scale(1.7).set_opacity(0), FadeOut(dots), FadeIn(rib, scale=0.4), run_time=1.6)
        rl = T("ribosome", 34, TEXT).move_to(P(-3.6, -2.4))
        self.at("the ribosome", lead=0.2)
        self.play(FadeIn(rl), run_time=0.5)
        chain = rib_chain()
        self.at("builds every", lead=0.2)
        for b in chain:
            self.play(FadeIn(b, scale=0.4), run_time=0.3)
            self.wait(0.1)
        ring = Circle(radius=0.45, color=TEXT, stroke_width=4).move_to(SITE)
        self.at("the site where", lead=0.2)
        self.play(Create(ring), run_time=0.7)
        glow = Circle(radius=0.45, stroke_color=PUR, stroke_width=7, fill_color=PUR, fill_opacity=0.65).move_to(SITE)
        self.at("is RNA", lead=0.2)
        self.play(FadeIn(glow), ring.animate.set_color(PUR), run_time=0.6)
        pt = [0.0]

        def pu(m, dt):
            pt[0] += dt
            m.set_stroke(width=6 + 3 * np.sin(5 * pt[0]))
        glow.add_updater(pu)
        tg = T("peptide-bond site: RNA\n(Nissen et al., 2000)", 28, PUR).move_to(P(-3.4, 3.1))
        arr = Arrow(P(-0.9, 2.65), SITE + UP * 0.55, color=PUR, buff=0.05, stroke_width=4, max_tip_length_to_length_ratio=0.3)
        self.play(FadeIn(tg), Create(arr), run_time=0.7)
        cs = cards_group(lit=2, ev=(), dim=(0, 1))
        cs[2][0].set_stroke(PUR, 5).set_fill(PUR, 0.2)
        self.at("looks like", lead=0.2)
        self.play(FadeIn(cs, shift=LEFT * 3), run_time=1.0)
        self.at("an RNA world", lead=0.3)
        self.play(FadeIn(evidence_tag(2), scale=1.3), run_time=0.5)
        self.finish()


PX0, PX1, PY0, PY1 = -4.6, 6.2, -2.3, 2.3


def fx(L):
    return PX0 + L / 200.0 * (PX1 - PX0)


def fy(p):
    return PY0 + p / 100.0 * (PY1 - PY0)


def fid(L):
    return 100.0 * (1088.0 / 1100.0) ** L


def fid_axes():
    g = VGroup(Line(P(PX0, PY0), P(PX1, PY0), color=GREY, stroke_width=3), Line(P(PX0, PY0), P(PX0, PY1), color=GREY, stroke_width=3))
    for L in (0, 50, 100, 150, 200):
        g.add(Line(P(fx(L), PY0), P(fx(L), PY0 - 0.12), color=GREY, stroke_width=3), T(str(L), 26).move_to(P(fx(L), PY0 - 0.42)))
    for p in (0, 50, 100):
        g.add(Line(P(PX0, fy(p)), P(PX0 - 0.12, fy(p)), color=GREY, stroke_width=3), T(str(p), 26).move_to(P(PX0 - 0.55, fy(p))))
    g.add(T("length copied (nucleotides)", 28).move_to(P(0.8, -3.4)))
    g.add(T("copies with no errors (%)", 28).rotate(PI / 2).move_to(P(-6.2, 0)))
    return g


def fid_chip():
    t = T("1,088 of 1,100 nucleotides correct (2001)", 30, TEXT)
    b = RoundedRectangle(corner_radius=0.14, width=t.width + 0.5, height=t.height + 0.3, stroke_color=PUR, stroke_width=3,
                         fill_color=BG, fill_opacity=1).move_to(P(-0.4, 3.3))
    return VGroup(b, t.move_to(b))


class S18Fidelity(Sc):
    def construct(self):
        rib = ribosome()
        rl = T("ribosome", 34, TEXT).move_to(P(-3.6, -2.4))
        chain = rib_chain()
        glow = Circle(radius=0.45, stroke_color=PUR, stroke_width=7, fill_color=PUR, fill_opacity=0.65).move_to(SITE)
        tg = T("peptide-bond site: RNA\n(Nissen et al., 2000)", 28, PUR).move_to(P(-3.4, 3.1))
        arr = Arrow(P(-0.9, 2.65), SITE + UP * 0.55, color=PUR, buff=0.05, stroke_width=4, max_tip_length_to_length_ratio=0.3)
        cs = cards_group(lit=2, ev=(2,), dim=(0, 1))
        cs[2][0].set_stroke(PUR, 5).set_fill(PUR, 0.2)
        old = VGroup(rib, rl, chain, glow, tg, arr, cs)
        sc = tag_s()
        self.add(old, sc)
        ax = fid_axes()
        self.at("look at", lead=0.2)
        self.play(FadeOut(old), FadeOut(sc), run_time=0.6)
        self.play(FadeIn(ax), run_time=1.0)
        self.at("how accurately", lead=0.2)
        self.play(FadeIn(fid_chip()), run_time=0.6)
        comp = T("computed", 28, PUR).move_to(P(5.6, 3.3))
        self.at("2001", lead=0.2)
        self.play(FadeIn(comp), run_time=0.5)
        self.finish()


class S19Errors(Sc):
    def construct(self):
        ax = fid_axes()
        chip_g = fid_chip()
        comp = T("computed", 28, PUR).move_to(P(5.6, 3.3))
        self.add(ax, chip_g, comp)
        Lt = ValueTracker(0.0)

        def curve():
            top = max(Lt.get_value(), 0.01)
            return ParametricFunction(lambda t: P(fx(t), fy(fid(t))), t_range=[0, top, 0.5], color=PUR, stroke_width=8)
        cv = always_redraw(curve)
        dot = always_redraw(lambda: Dot(P(fx(Lt.get_value()), fy(fid(Lt.get_value()))), radius=0.14, color=TEXT))
        self.add(cv, dot)
        self.play(Lt.animate.set_value(14), run_time=1.6, rate_func=linear)
        m14 = Dot(P(fx(14), fy(fid(14))), radius=0.1, color=PUR)
        l14 = T("86% perfect", 32, TEXT).move_to(P(fx(14) + 1.5, fy(fid(14)) + 0.45))
        self.play(FadeIn(m14), FadeIn(l14), run_time=0.4)
        self.at("long ones", lead=0.2)
        self.play(Lt.animate.set_value(200), run_time=3.6, rate_func=linear)
        m200 = Dot(P(fx(200), fy(fid(200))), radius=0.12, color=PUR)
        l200 = T("about 11% perfect;\nabout 2 errors on average", 28, TEXT).move_to(P(2.8, 0.1))
        self.play(FadeIn(m200), FadeIn(l200), run_time=0.5)
        assume = T("assumes independent errors\nat one fixed rate; rate from\nshort 2001 copies", 28, TEXT).move_to(P(-1.85, -1.6))
        self.go("information", FadeIn(assume), rt=0.6)
        vline = DashedLine(P(fx(190), PY0), P(fx(190), 0.95), color=GOLD, stroke_width=4, dash_length=0.15)
        l190 = T("the ribozyme itself:\nabout 190", 28, GOLD).move_to(P(4.0, 1.5))
        self.go("far too long", Create(vline), FadeIn(l190), rt=0.8)
        self.finish()


class S20Open(Sc):
    def construct(self):
        ax = fid_axes()
        cv = ParametricFunction(lambda t: P(fx(t), fy(fid(t))), t_range=[0, 200, 0.5], color=PUR, stroke_width=8)
        old = VGroup(ax, cv, fid_chip(), T("computed", 28, PUR).move_to(P(5.6, 3.3)))
        self.add(old)
        self.play(FadeOut(old), run_time=0.5)

        def chip_(text, y, h=1.3, color=TEXT):
            t = T(text, 38, color)
            b = RoundedRectangle(corner_radius=0.2, width=9.6, height=h, stroke_color=color, stroke_width=4, fill_color=color,
                                 fill_opacity=0.08).move_to(P(0.6, y))
            q = T("?", 90, GOLD, weight=BOLD).move_to(P(-5.6, y))
            return VGroup(b, t.move_to(b), q)
        c1 = chip_("enough nucleotides?", 1.9)
        c2 = chip_("accurate, long copying?", 0.2)
        c3 = chip_("self-sustaining copier:\nnot yet shown", -1.7, 1.7)
        tag = T("in published results so far", 28, PUR).move_to(P(0.6, -3.2))
        self.go("enough nucleotides", FadeIn(c1, shift=UP * 0.3), rt=0.7)
        self.go("still open", FadeIn(c2, shift=UP * 0.3), rt=0.7)
        self.go("published results", FadeIn(c3, shift=UP * 0.3), FadeIn(tag), rt=0.7)
        self.finish()


class S21Close(Sc):
    def construct(self):
        gl = Loop(ghost=True)
        tiles = strand(S7_LET, XS_SMALL, 0.45, s=0.95)
        bb = backbone(tiles)
        self.add(gl, bb, tiles, tag_s())
        self.play(FadeIn(gl), FadeIn(tiles), run_time=1.0)
        st = stamp("hypothesis: testable", 0, -1.9, GOLD, 36)
        self.go("hypothesis", FadeIn(st), rt=0.6)
        self.go("testable predictions", Indicate(tiles, color=PUR, scale_factor=1.04), rt=1.2)
        self.go("tests keep", Indicate(tiles, color=PUR, scale_factor=1.04), rt=1.2)
        g1 = T("gene", 36, PUR).move_to(P(-2.04, -0.7))
        g2 = T("enzyme", 36, PUR).move_to(P(2.04, -0.7))
        self.go("both gene", FadeIn(g1), rt=0.5)
        self.go("enzyme", FadeIn(g2), rt=0.5)
        arc = DashedVMobject(ArcBetweenPoints(P(3.3, 1.1), P(-3.3, 1.1), angle=1.2, color=PUR, stroke_width=6), num_dashes=22)
        q = T("?", 70, GOLD, weight=BOLD).move_to(P(0, 2.45))
        self.at("broken the loop", lead=0.3)
        self.play(Create(arc), FadeIn(q), run_time=1.2)
        solid = Loop()
        self.play(Transform(gl, solid), run_time=0.8)
        self.finish()


class S22End(EndCard):
    LINE = "RNA can be copied and do chemistry, so it could come first."
