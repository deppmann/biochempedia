# Nuclear Transfer, From Cookbook Swap to Reprogramming  (ladder film, 18 scenes)
#
# COLOUR MAP (one colour per concept, the same in every scene)
#   egg cytoplasm ............ GOLD   (pale fill, gold rim)
#   nucleus being tested ..... PURPLE (donor nucleus, and the cookbook: the book IS the nucleus)
#   egg's own nucleus ........ GREY   (shape only, never text)
#   specialized cells ........ CYAN outline
#   ultraviolet light ........ UV pale blue
#   success / normal tadpole . GREEN     failure / old nucleus survived ... RED
#   genetic marker ........... ORANGE (nothing else is orange)
#   in use / lit genes / '?' . WHITE     all label text ... TEXT (or a concept colour), full opacity
#
# THE WORLD CARRIED THROUGH THE FILM: one egg (gold disc) and one specialized gut cell (cyan column) with a
# purple nucleus.  The nucleus is moved from the cell into the egg; what the egg then does is the readout.
#
# PLAN: WHAT CHANGES ON SCREEN, AND WHAT IT IS COMPUTED FROM
#  s00 hook      egg moves aside and divides 1 -> 2 -> 4 (cell positions from a lineage layout); two lineages grow
#                into a gut cell and a nerve cell; the gut nucleus swells (scale tracker) and a '?' lands.
#  s02 cookbook  gut cell slides left and grows; its nucleus morphs to a closed book, the book opens and its 8
#                pages fan out (angles computed); 3 pages light white; 2 dim pages flicker (sine opacity) with a
#                tear, then tilt shut.
#  s03 kitchen   grey book slides out of the egg-kitchen; purple book glides across and opens; pot bubbles rise
#                (fixed-seed random bubbles); five plates pop in one by one; all pages light.
#  s04 remove    badge hops; kitchen dissolves to a plain egg; DNA threads (sine lines) appear in the purple
#                nucleus; a UV beam falls on the grey nucleus, which breaks into 14 fragments (fixed seed) that
#                drift out and fade; the empty dashed outline pulses.
#  s05 insert    a hollow pipette (tip position and angle are trackers) takes the nucleus out of the gut cell,
#                carries it into the egg and releases it; a gold region flashes; 14 gold dots (fixed seed) travel to
#                the nucleus edge.
#  s06 uses      egg shrinks left; three small objects pop in one per clause; they vanish together.
#  s07 readout   badge hops; a stage track builds stop by stop; a marker slides along it while the egg divides
#                1 -> 2 -> 4 -> 7 cells; the gut cell returns and its nucleus pulses.
#  s08 predict   gut nuclei fly into a grid of eggs while a counter runs 0 -> 726; the grey outlines show where
#                each own nucleus was; the question card lands.
#  s09 pause     the same picture held, 4.5 s ring.
#  s10 answer    most eggs dim with a red x; ten (fixed-seed choice) run down the track to the green chip while a
#                tally counts arrivals; 10 / 726 x 100 is counted up to 1.4; the grid gives way to one ball of cells
#                from which nerve, muscle and blood cells pop.
#  s11 logic     badge hops; the grid collapses into a row; three reasons branch from the failures and merge back;
#                a balance (angle tracker) tips toward the one success; the book lights.
#  s12 marker    one egg, flickering dashed outline; orange tag clips on; egg divides into 7 cells carrying the
#                tag; two test panels fill (checks drawn).
#  s13 doubt     row of gut cells, one plain round cell lit with '?'; an immune cell replaces it; thread lines in its
#                nucleus reorder; pipette carries the nucleus to a fresh egg; arrow to the mice chip.
#  s14 reprogram gold dots gather round the nucleus; gene bars: development genes light one by one while the gut
#                genes dim; arc arrow gut cell -> egg-like.
#  s15 enabled   egg shrinks; two small labelled objects pop in; they vanish together.
#  s16 close     badge grows into the full hop ladder; rung lines fill on their words; egg joined to gut cell and
#                nerve cell; nucleus glows; green chip lands.
from bp_parts import *
from bp_ladder import HopLadder

PURPLE = "#B388FF"
CYAN = "#2EC4D6"
UV = "#8FB4FF"
ORANGE = "#FF9F43"
WHITE = "#FFFFFF"
LEVELS = ["Grade 7", "High school", "College", "Graduate"]
RUNGS = ["Move the cookbook into an egg", "Destroy one nucleus, add another",
         "10 of 726 became tadpoles", "One success beats many failures"]
V = lambda x, y, z=0.0: np.array([x, y, z])


# ---------------------------------------------------------------- helpers
def until(sc, t):
    r = t - sc.elapsed()
    if r > 0.02:
        sc.wait(r)


def lab(text, color=TEXT, size=28, weight=NORMAL):
    return T(text, size, color, weight=weight)


def schem():
    t = T("schematic", 24, TEXT)
    return t.move_to([6.2 - t.width / 2, -3.35, 0])


def nuc(c, r=0.3, color=PURPLE, op=0.55):
    return Circle(radius=r, stroke_color=color, stroke_width=4, fill_color=color, fill_opacity=op).move_to(c)


def egg_body(c, r, op=0.24):
    return Circle(radius=r, stroke_color=GOLD, stroke_width=5, fill_color=GOLD, fill_opacity=op).move_to(c)


def dashed(c, r, color=GREY, width=3.5):
    d = DashedVMobject(Circle(radius=r, stroke_color=color, stroke_width=width), num_dashes=max(8, int(r * 22)))
    return d.move_to(c)


def gut_cell(c, h=2.8, w=None):
    w = w or 0.62 * h
    body = RoundedRectangle(corner_radius=0.22 * w, width=w, height=h, stroke_color=CYAN, stroke_width=5,
                            fill_color=CYAN, fill_opacity=0.12)
    n = 5
    fr = VGroup(*[Line([-w / 2 + 0.1 * w + i * 0.8 * w / (n - 1), h / 2, 0],
                       [-w / 2 + 0.1 * w + i * 0.8 * w / (n - 1), h / 2 + 0.09 * h, 0], color=CYAN, stroke_width=5)
                  for i in range(n)])
    nu = nuc(ORIGIN, 0.155 * h)
    g = VGroup(body, fr, nu)
    g.body, g.nuc, g.w, g.h = body, nu, w, h
    return g.move_to(c)


def nerve_cell(c, s=1.0):
    """soma at c; dendrites to the left, a long axon to the right with end branches"""
    P = lambda x, y: c + V(x * s, y * s)
    soma = Circle(radius=0.45 * s, stroke_color=CYAN, stroke_width=5, fill_color=CYAN, fill_opacity=0.12).move_to(c)
    lines = VGroup()
    for a in (100, 145, 195, 240):
        r = np.deg2rad(a)
        p0 = P(0.45 * np.cos(r), 0.45 * np.sin(r))
        p1 = P(1.0 * np.cos(r), 1.0 * np.sin(r))
        lines.add(Line(p0, p1, color=CYAN, stroke_width=4.5))
        for da in (-28, 28):
            r2 = np.deg2rad(a + da)
            lines.add(Line(p1, p1 + V(0.38 * s * np.cos(r2), 0.38 * s * np.sin(r2)), color=CYAN, stroke_width=4))
    ax_end = P(2.6, 0.0)
    lines.add(Line(P(0.45, 0), ax_end, color=CYAN, stroke_width=4.5))
    for da in (-35, 0, 35):
        r2 = np.deg2rad(da)
        lines.add(Line(ax_end, ax_end + V(0.45 * s * np.cos(r2), 0.45 * s * np.sin(r2)), color=CYAN, stroke_width=4))
    nu = nuc(c, 0.2 * s)
    g = VGroup(soma, lines, nu)
    g.nuc = nu
    return g


def check(c, s=0.4, color=GREEN):
    a, b, d = c + V(-0.5 * s, 0.0), c + V(-0.1 * s, -0.45 * s), c + V(0.6 * s, 0.5 * s)
    return VGroup(Line(a, b, color=color, stroke_width=8), Line(b, d, color=color, stroke_width=8))


def xmark(c, s=0.14, color=RED):
    return VGroup(Line(c + V(-s, -s), c + V(s, s), color=color, stroke_width=4),
                  Line(c + V(-s, s), c + V(s, -s), color=color, stroke_width=4))


# ---- book ------------------------------------------------------------------
def book_closed(c, w=1.0, h=1.4):
    cov = RoundedRectangle(corner_radius=0.08, width=w, height=h, stroke_color=PURPLE, stroke_width=4,
                           fill_color=PURPLE, fill_opacity=0.6)
    sp = Line([-w / 2 + 0.14 * w, -h / 2, 0], [-w / 2 + 0.14 * w, h / 2, 0], color=TEXT, stroke_width=3)
    g = VGroup(cov, sp)
    return g.move_to(c)


def book_open(c, plen=1.3, n=8, lit=(), spread=40, pw=None):
    """fan of n pages about a pivot at the bottom centre; c is the pivot"""
    pw = pw or 0.42 * plen
    base = RoundedRectangle(corner_radius=0.06, width=0.9 * plen, height=0.12 * plen, stroke_color=PURPLE,
                            stroke_width=4, fill_color=PURPLE, fill_opacity=0.8).move_to(c + V(0, -0.02, 0))
    pages = []
    for i in range(n):
        ang = np.deg2rad(spread - i * 2 * spread / (n - 1))
        glow = i in lit
        pg = Rectangle(width=pw, height=plen, stroke_color=WHITE if glow else PURPLE, stroke_width=3,
                       fill_color=WHITE if glow else PURPLE, fill_opacity=0.9 if glow else 0.22)
        pg.move_to(c + V(0, plen / 2, 0)).rotate(ang, about_point=c)
        pg.ang = ang
        pages.append(pg)
    g = VGroup(base, *pages)
    g.pages, g.c, g.plen = pages, c, plen
    return g


def light_pages(book, idx):
    return [book.pages[i].animate.set_fill(WHITE, 0.9).set_stroke(WHITE, 3) for i in idx]


# ---- cell clusters -----------------------------------------------------------
def cells_layout(n, R):
    if n == 1:
        return [(0, 0)], R
    if n == 2:
        return [(-R / 2, 0), (R / 2, 0)], R / 2
    if n == 4:
        d = R * 0.47
        return [(-d, d), (d, d), (-d, -d), (d, -d)], R * 0.46
    pts = [(0, 0)] + [(0.62 * R * np.cos(k * np.pi / 3 + np.pi / 6), 0.62 * R * np.sin(k * np.pi / 3 + np.pi / 6)) for k in range(6)]
    return pts, 0.31 * R


def ball(c, R, n=7, orange=False):
    pts, rc = cells_layout(n, R)
    g = VGroup()
    for (x, y) in pts:
        p = c + V(x, y)
        cell = Circle(radius=rc * 0.96, stroke_color=GOLD, stroke_width=3.5, fill_color=GOLD, fill_opacity=0.25).move_to(p)
        nu = nuc(p, rc * 0.36)
        parts = [cell, nu]
        if orange:
            parts.append(Rectangle(width=rc * 0.34, height=rc * 0.24, stroke_width=0, fill_color=ORANGE, fill_opacity=1)
                         .move_to(p + V(rc * 0.34, rc * 0.34, 0)))
        g.add(VGroup(*parts))
    return g


# ---- level badge -------------------------------------------------------------
BX, BY0, BSP, BHEX = -5.95, 1.85, 0.3, 0.56


def _rung_y(i):
    return BY0 + i * BSP


def _stand(i):
    return V(BX, _rung_y(i) + 0.04 + BHEX / 2)


def level_badge(i):
    half = 0.27
    rails = VGroup(*[Line([BX + s * half, BY0 - 0.12, 0], [BX + s * half, _rung_y(3) + 0.3, 0], color=TEXT, stroke_width=3)
                     for s in (-1, 1)])
    rungs = VGroup(*[Line([BX - half, _rung_y(k), 0], [BX + half, _rung_y(k), 0], color=TEXT, stroke_width=5) for k in range(4)])
    gold = Line([BX - half * 0.8, _rung_y(i), 0], [BX + half * 0.8, _rung_y(i), 0], color=GOLD, stroke_width=4)
    hx = hex_mascot(BHEX).move_to(_stand(i))
    name = T(LEVELS[i], 32, GOLD, weight=BOLD).move_to(V(-5.45, 2.55), aligned_edge=LEFT)
    for m in (rails, rungs, gold, hx):
        m.layout_ok = True
    g = VGroup(rails, rungs, gold, hx, name)
    g.rails, g.rungs, g.gold, g.hexm, g.name, g.idx = rails, rungs, gold, hx, name, i
    return g


def badge_hop(sc, b, new, extra=()):
    old = b.name
    nn = T(LEVELS[new], 32, GOLD, weight=BOLD).move_to(V(-5.45, 2.55), aligned_edge=LEFT)
    sc.play(b.hexm.animate(path_arc=-1.1).move_to(_stand(new)),
            b.gold.animate.move_to(V(BX, _rung_y(new), 0)), FadeOut(old), *extra, run_time=0.65, rate_func=smooth)
    sc.play(FadeIn(nn), b.hexm.animate.shift(DOWN * 0.04), run_time=0.2)
    b.name = nn


# ---- stage track (s07-s10) ---------------------------------------------------
TRK_Y = -1.4
STOPS = [-4.5, -0.6, 3.3]


def stage_egg(c):
    g = VGroup(Circle(radius=0.32, stroke_color=GOLD, stroke_width=4, fill_color=GOLD, fill_opacity=0.3).move_to(c),
               nuc(c, 0.11, op=0.9))
    g.layout_ok = True
    return g


def stage_ball(c):
    """a cluster of 19 small cells (1 + 6 + 12), each with a purple nucleus"""
    pts = [V(0, 0)] + [0.145 * V(np.cos(k * np.pi / 3), np.sin(k * np.pi / 3)) for k in range(6)] + \
          [0.29 * V(np.cos(k * np.pi / 6 + 0.13), np.sin(k * np.pi / 6 + 0.13)) for k in range(12)]
    g = VGroup()
    for p in pts:
        q = c + p
        g.add(VGroup(Circle(radius=0.066, stroke_color=GOLD, stroke_width=2, fill_color=GOLD, fill_opacity=0.3).move_to(q),
                     nuc(q, 0.026, op=0.9).set_stroke(width=1)))
    g.layout_ok = True
    return g


def track_parts():
    line = Line([-5.4, TRK_Y, 0], [5.6, TRK_Y, 0], color=TEXT, stroke_width=4)
    title = T("readout: how far it develops", 28, TEXT).move_to(V(-4.2, -0.75), aligned_edge=LEFT)
    dots = [Circle(radius=0.12, stroke_color=TEXT, stroke_width=4, fill_color=BG, fill_opacity=1).move_to(V(x, TRK_Y)) for x in STOPS]
    chips = [chip("egg", GOLD, 28).move_to(V(STOPS[0], -2.25)),
             chip("ball of cells", GOLD, 28).move_to(V(STOPS[1], -2.25)),
             chip("normal feeding tadpole", GREEN, 28).move_to(V(STOPS[2], -2.25))]
    # stage objects sit on the line at their stops (the tadpole stage is a labelled tag only: no animal drawn)
    objs = [stage_egg(V(STOPS[0], TRK_Y)), stage_ball(V(STOPS[1], TRK_Y))]
    return line, title, dots, chips, objs


def stage_marker(tr):
    """a gold ring that travels along the line and rings the stage it is on"""
    m = always_redraw(lambda: Circle(radius=0.38, stroke_color=GOLD, stroke_width=5)
                      .move_to(V(tr.get_value(), TRK_Y)))
    m.layout_ok = True
    return m


# ---- field of 726 eggs (s08-s10): 33 columns x 22 rows, drawn small, schematic ------------------
FCOLS, FROWS, FPX, FPY, FR = 33, 22, 0.24, 0.17, 0.055
FX0, FY0 = -1.6, 3.25


def field_pos():
    return [V(FX0 + c * FPX, FY0 - r * FPY) for r in range(FROWS) for c in range(FCOLS)]


def egg_dot(p):
    return Dot(p, radius=FR, color=GOLD).set_fill(GOLD, 0.5).set_stroke(width=0)


# ---- grid of eggs (kept as it was: s11 still uses it) -------------------------------------
GCOLS, GROWS, GR, GP = 10, 6, 0.27, 0.66
GX0, GY0 = -1.65, 3.05


def grid_pos():
    return [V(GX0 + c * GP, GY0 - r * GP) for r in range(GROWS) for c in range(GCOLS)]


def egg_unit(p, r=GR, with_dash=True):
    body = Circle(radius=r, stroke_color=GOLD, stroke_width=3, fill_color=GOLD, fill_opacity=0.3).move_to(p)
    npos = p + V(0, -r * 0.25, 0)
    nu = nuc(npos, r * 0.34, op=0.9)
    g = VGroup(body, nu)
    if with_dash:
        d = dashed(p + V(0, r * 0.5, 0), r * 0.34, GREY, 2.5)
        g.add(d)
        g.dash = d
    g.body, g.nuc, g.nuc_pos = body, nu, npos
    return g


def left_col_gut():
    g = gut_cell(V(-4.9, 0.1), 1.4)
    tag = lab("gut-cell nuclei", TEXT, 28)
    tag = VGroup(lab("gut-cell", TEXT, 28), lab("nuclei", TEXT, 28)).arrange(DOWN, buff=0.03, aligned_edge=LEFT)
    tag.move_to(V(-3.45, 0.15, 0))
    return g, tag


def schem_pred():
    t = T("schematic", 24, TEXT)
    return t.move_to(V(5.2, -0.75))


def predict_world(sc, counter_val=726):
    """the picture at the end of s08 (and s09, s10 start): returns dict of pieces, all added to the scene"""
    d = {}
    line, title, dots, chips, objs = track_parts()
    mk_t = ValueTracker(STOPS[0])
    mk = stage_marker(mk_t)
    gut, gtag = left_col_gut()
    eggs = [egg_dot(p) for p in field_pos()]
    cnt_t = ValueTracker(counter_val)
    cnt = always_redraw(lambda: M("{:.0f} eggs".format(cnt_t.get_value()), 36, TEXT).move_to(V(-4.6, 1.35)))
    sch = schem_pred()
    sc.add(line, title, *dots, *objs, *chips, mk, gut, gtag, *eggs, cnt, sch)
    d.update(sch=sch, line=line, title=title, dots=dots, chips=chips, objs=objs, mk=mk, mk_t=mk_t, gut=gut, gtag=gtag,
            eggs=eggs, cnt=cnt, cnt_t=cnt_t)
    return d


QUESTION = "Would any become normal tadpoles?"


# ================================================================ scenes
class S00Hook(SpokenScene):
    def construct(self):
        egg = VGroup(egg_body(ORIGIN, 1.6), nuc(ORIGIN, 0.45))
        tag = lab("egg", GOLD).move_to(V(0, -2.25))
        self.add(egg, tag, schem())
        self.at("grew from")
        self.play(FadeOut(tag), run_time=0.3)
        b2 = ball(ORIGIN, 3.0, 2)
        self.play(ReplacementTransform(egg, b2), run_time=0.7)
        b4 = ball(ORIGIN, 2.6, 4)
        self.play(ReplacementTransform(b2, b4), run_time=0.7)
        gut = gut_cell(V(-2.0, -0.3), 2.8)
        nerve = nerve_cell(V(0.9, -0.3), 1.0)
        self.play(ReplacementTransform(VGroup(b4[0], b4[2]), gut), ReplacementTransform(VGroup(b4[1], b4[3]), nerve),
                  run_time=0.9)
        t1 = lab("gut cell", TEXT).move_to(V(-2.0, 1.85))
        t2 = lab("nerve cell", TEXT).move_to(V(1.3, 1.6))
        self.play(FadeIn(t1), FadeIn(t2), run_time=0.3)
        self.at("still keep")
        self.play(gut.nuc.animate.scale(1.4), run_time=1.5)
        self.at("whole animal")
        q = chip("?", WHITE, 44).move_to(V(-0.6, 1.25))
        self.play(FadeIn(q, scale=0.6), run_time=0.4)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Nuclear Transfer, From Cookbook Swap to Reprogramming"


GC = V(-3.1, -0.95)         # the gut cell's place in s02-s05
GH, GW = 4.2, 3.2
EC, ER = V(3.4, -0.5), 2.6   # the egg's place in s03-s05
SITE = V(3.4, 0.9)           # where the new nucleus goes


class S02G7Cookbook(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        gut = gut_cell(V(0.5, -0.2), 2.8)
        nerve = nerve_cell(V(3.3, -0.2), 1.0)
        self.add(gut, nerve)
        self.play(FadeIn(badge), run_time=0.3)
        nt = lab("nuclear transfer", TEXT, 44, BOLD).move_to(V(2.9, 2.5))
        nt2 = lab("also: nuclear transplantation", TEXT, 30).move_to(V(2.9, 1.8))
        target = gut_cell(GC, GH, GW)
        self.play(Transform(gut, target), FadeOut(nerve, shift=RIGHT * 2), FadeIn(nt),
                  Succession(Wait(2.3), FadeIn(nt2, run_time=0.4)), run_time=5.2, rate_func=linear)
        self.at("Think of a")
        nu = gut.nuc
        cbook = book_closed(nu.get_center(), 1.4, 1.9)
        self.play(ReplacementTransform(nu, cbook), run_time=1.3)
        self.at("A gut cell uses")
        piv = GC + V(0, -0.9)
        bk = book_open(piv, 1.9, 8, lit=(), spread=38, pw=0.55)
        self.play(ReplacementTransform(cbook, bk), run_time=1.0)
        self.at("some recipes")
        self.play(*light_pages(bk, (0, 1, 2)), run_time=0.7)
        inuse = lab("in use", WHITE, 30, BOLD).move_to(V(-5.55, -0.4))
        self.play(FadeIn(inuse), run_time=0.3)
        self.at("torn out")
        dim = [bk.pages[6], bk.pages[7]]
        tear = DashedVMobject(Line(piv + V(0.3, 1.2), piv + V(1.0, 0.78), color=WHITE, stroke_width=8), num_dashes=7)
        q1 = lab("?", WHITE, 56, BOLD).move_to(V(-1.1, 0.0))
        ch1 = chip("torn out?", TEXT, 36).move_to(V(3.0, 0.3))
        tr = ValueTracker(0)
        for d in dim:
            d.add_updater(lambda m, dt, tr=tr: m.set_fill(PURPLE, 0.22 + 0.3 * abs(np.sin(8 * tr.get_value()))))
        self.add(tr)
        self.play(FadeIn(tear), FadeIn(q1), FadeIn(ch1), tr.animate.set_value(1.6), run_time=1.1, rate_func=linear)
        for d in dim:
            d.clear_updaters()
        self.at("never opened")
        q2 = lab("?", WHITE, 56, BOLD).move_to(V(-1.1, -1.2))
        ch2 = chip("unopened?", TEXT, 36).move_to(V(3.0, -1.2))
        self.play(FadeOut(tear), FadeOut(q1),
                  *[d.animate.rotate(-d.ang * 0.8, about_point=piv).set_fill(PURPLE, 0.22) for d in dim],
                  FadeIn(q2), FadeIn(ch2), run_time=1.0)
        self.finish()


class S03G7Kitchen(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        gut = gut_cell(GC, GH, GW)
        nu0 = gut.nuc
        gut.remove(nu0)
        piv = GC + V(0, -0.9)
        bk = book_open(piv, 1.9, 8, lit=(0, 1, 2), spread=38, pw=0.55)
        for d in (bk.pages[6], bk.pages[7]):
            d.rotate(-d.ang * 0.8, about_point=piv)
        egg = egg_body(EC, ER)
        counter_ = Rectangle(width=3.4, height=0.7, stroke_color=GOLD, stroke_width=4, fill_color=GOLD, fill_opacity=0.2).move_to(V(3.4, -1.75))
        stove = Rectangle(width=1.6, height=0.6, stroke_color=GOLD, stroke_width=4, fill_color=GOLD, fill_opacity=0.12).move_to(V(2.6, -1.1))
        pots = VGroup(*[RoundedRectangle(corner_radius=0.08, width=0.55, height=0.42, stroke_color=GOLD, stroke_width=4,
                                         fill_color=GOLD, fill_opacity=0.45).move_to(V(x, -0.6)) for x in (2.3, 2.95)])
        shelf = Line(V(2.0, 0.55), V(3.5, 0.55), color=GOLD, stroke_width=4)
        grey = book_closed(V(2.75, 1.0), 0.55, 0.8).set_color(GREY)
        grey[0].set_fill(GREY, 0.5)
        kitchen = VGroup(counter_, stove, pots, shelf)
        ch1 = chip("torn out?", TEXT, 28).move_to(V(0.3, 3.0))
        ch2 = chip("unopened?", TEXT, 28).move_to(V(3.2, 3.0))
        self.add(gut, bk, egg, kitchen, grey, badge, ch1, ch2)
        rng = np.random.default_rng(7)
        bub = []
        sim = ValueTracker(0)
        for k in range(8):
            px = 2.3 if k % 2 == 0 else 2.95
            bub.append((px + rng.uniform(-0.15, 0.15), rng.uniform(0, 1), rng.uniform(0.5, 0.9)))

        def bubbles():
            g = VGroup()
            tt = sim.get_value()
            for (bx, ph, sp) in bub:
                f = (tt * sp + ph) % 1.0
                g.add(Circle(radius=0.05 + 0.02 * f, stroke_color=TEXT, stroke_width=2, fill_color=GOLD, fill_opacity=0.8)
                      .move_to(V(bx, -0.45 + 0.55 * f)))
            return g
        self.play(grey.animate.move_to(V(0.3, 1.0)).set_opacity(0), FadeOut(shelf), run_time=0.6)
        self.remove(grey)
        hole = dashed(GC, 0.65, PURPLE, 3)
        closed = book_closed(piv + V(0, 0.9), 1.2, 1.6)
        self.play(ReplacementTransform(bk, closed), FadeIn(hole), run_time=0.4)
        self.play(closed.animate.move_to(V(4.35, -0.9)), run_time=1.0)
        pb = book_open(V(4.35, -1.4), 0.95, 8, lit=(), spread=40)
        self.play(ReplacementTransform(closed, pb), run_time=0.4)
        self.at("cook from scratch")
        self.add(always_redraw(bubbles))
        self.play(sim.animate.set_value(6), run_time=1.5, rate_func=linear)
        self.at("If a whole feast")
        frame = DashedVMobject(RoundedRectangle(corner_radius=0.2, width=3.5, height=1.7, stroke_color=TEXT, stroke_width=3.5), num_dashes=40)
        frame.move_to(V(3.4, 0.9))
        ft = lab("if a whole feast", TEXT, 28).move_to(V(3.4, 1.45))
        self.play(FadeIn(frame), FadeIn(ft), run_time=0.4)
        shapes = [Circle(radius=0.25), Square(side_length=0.45), Triangle().scale(0.3), RegularPolygon(6).scale(0.27), Star(5, outer_radius=0.3).scale(0.9)]
        plates = []
        for k, s in enumerate(shapes):
            s.set_stroke(GOLD, 3).set_fill(GOLD, 0.55).move_to(V(2.15 + k * 0.62, 0.62))
            plates.append(s)
        for s in plates:
            self.play(FadeIn(s, scale=0.3), run_time=0.22)
        self.play(*light_pages(pb, range(8)), run_time=0.5)
        sim.set_value(6)
        self.play(sim.animate.set_value(12), run_time=max(0.1, self.narration_s + 0.4 - self.elapsed() - 0.05), rate_func=linear)
        self.finish()


def kitchen_full():
    """end state of s03's egg-kitchen (counter, stove, pots, plates, purple book with every page lit)"""
    counter_ = Rectangle(width=3.4, height=0.7, stroke_color=GOLD, stroke_width=4, fill_color=GOLD, fill_opacity=0.2).move_to(V(3.4, -1.75))
    stove = Rectangle(width=1.6, height=0.6, stroke_color=GOLD, stroke_width=4, fill_color=GOLD, fill_opacity=0.12).move_to(V(2.6, -1.1))
    pots = VGroup(*[RoundedRectangle(corner_radius=0.08, width=0.55, height=0.42, stroke_color=GOLD, stroke_width=4,
                                     fill_color=GOLD, fill_opacity=0.45).move_to(V(x, -0.6)) for x in (2.3, 2.95)])
    frame = DashedVMobject(RoundedRectangle(corner_radius=0.2, width=3.5, height=1.7, stroke_color=TEXT, stroke_width=3.5), num_dashes=40).move_to(V(3.4, 0.9))
    ft = lab("if a whole feast", TEXT, 28).move_to(V(3.4, 1.45))
    shapes = [Circle(radius=0.25), Square(side_length=0.45), Triangle().scale(0.3), RegularPolygon(6).scale(0.27), Star(5, outer_radius=0.3).scale(0.9)]
    for k, s in enumerate(shapes):
        s.set_stroke(GOLD, 3).set_fill(GOLD, 0.55).move_to(V(2.15 + k * 0.62, 0.62))
    pb = book_open(V(4.35, -1.4), 0.95, 8, lit=range(8), spread=40)
    return VGroup(counter_, stove, pots, frame, ft, *shapes, pb)


class S04HsRemove(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        gut = gut_cell(GC, GH, GW)
        nu = gut.nuc
        gut.remove(nu)
        hole = dashed(GC, 0.65, PURPLE, 3)
        egg = egg_body(EC, ER)
        kit = kitchen_full()
        self.add(gut, hole, egg, kit, badge)
        gn = nuc(GC, 0.65, op=0.22)
        grey = nuc(SITE, 0.55, GREY, 0.6)
        etag = lab("egg", GOLD).move_to(V(3.4, -1.5))
        stag = VGroup(lab("specialized", TEXT), lab("cell", TEXT)).arrange(DOWN, buff=0.03).move_to(V(GC[0], -2.2))
        badge_hop(self, badge, 1, extra=(FadeOut(kit), FadeOut(hole), FadeIn(gn), FadeIn(grey), FadeIn(etag), FadeIn(stag)))
        self.at("most of the")
        c0 = gn.get_center()
        thr = VGroup()
        for k in range(6):
            yy = -0.42 + k * 0.168
            half = np.sqrt(max(0.65 ** 2 - yy ** 2, 0.01)) - 0.1
            f = lambda t, yy=yy, half=half, k=k: c0 + V(t * half, yy + 0.05 * np.sin(5 * t + k), 0)
            thr.add(ParametricFunction(f, t_range=[-1, 1], color=PURPLE, stroke_width=4))
        self.play(Create(thr, lag_ratio=0.15), run_time=0.9)
        self.at("cell's DNA")
        dna = lab("DNA", PURPLE, 30, BOLD).move_to(c0 + V(0, 1.0))
        self.play(FadeIn(dna), run_time=0.3)
        self.at("destroy or remove")
        self.play(FadeOut(dna), run_time=0.2)
        beam = Polygon(V(3.0, 3.4), V(3.8, 3.4), V(3.95, 1.45), V(2.85, 1.45), stroke_color=UV, stroke_width=3,
                       fill_color=UV, fill_opacity=0.35)
        self.play(FadeIn(beam), run_time=0.4)
        rng = np.random.default_rng(7)
        frags = []
        for k in range(20):
            a = rng.uniform(0, 2 * np.pi)
            rr = rng.uniform(0.0, 0.4)
            f = Circle(radius=rng.uniform(0.1, 0.22), stroke_width=0, fill_color=GREY, fill_opacity=0.95).move_to(SITE + V(rr * np.cos(a), rr * np.sin(a), 0))
            f.dirv = V(np.cos(a), np.sin(a), 0) * rng.uniform(0.9, 1.5)
            frags.append(f)
        self.add(*frags)
        self.remove(grey)
        self.play(LaggedStart(*[f.animate.shift(f.dirv).set_opacity(0) for f in frags], lag_ratio=0.1), run_time=2.4, rate_func=linear)
        out = dashed(SITE, 0.55, GREY, 3.5)
        self.play(FadeIn(out), run_time=0.3)
        self.at("often with")
        utag = lab("ultraviolet light", UV, 28).move_to(V(1.2, 2.95))
        self.play(FadeIn(utag), run_time=0.3)
        self.at("That way")
        dtag = lab("destroyed", TEXT, 28).move_to(V(3.4, -0.3))
        self.play(FadeOut(beam), FadeOut(utag), FadeIn(dtag), run_time=0.6)
        self.at("anything that")
        arr = Arrow(c0 + V(0.75, 0.1, 0), SITE + V(-0.75, -0.05, 0), buff=0, color=PURPLE, stroke_width=7)
        self.play(GrowArrow(arr), run_time=1.3)
        self.at("directed by the new")
        self.play(out.animate.scale(1.35), rate_func=there_and_back, run_time=0.6)
        self.play(out.animate.scale(1.35), rate_func=there_and_back, run_time=0.6)
        self.finish()


def pipette(tip, ang, L=1.5):
    """one tapered hollow glass tube: an outline, the tail end closed, the narrow tip OPEN"""
    d = V(np.cos(ang), np.sin(ang))
    n = V(-np.sin(ang), np.cos(ang))
    tail, shoulder = tip - L * d, tip - 0.6 * d
    hw, tw = 0.14, 0.025
    pts = [tip + tw * n, shoulder + hw * n, tail + hw * n, tail - hw * n, shoulder - hw * n, tip - tw * n]
    g = VMobject(stroke_color=WHITE, stroke_width=5, fill_color=WHITE, fill_opacity=0.1)
    g.set_points_as_corners(pts)
    g.layout_ok = True
    return g


class S05HsInsert(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        gut = gut_cell(GC, GH, GW)
        gn = gut.nuc
        gn.set_fill(PURPLE, 0.55)
        egg = egg_body(EC, ER)
        out = dashed(SITE, 0.55, GREY, 3.5)
        self.add(gut, egg, out, badge)
        a0 = np.deg2rad(35)
        d0 = V(np.cos(a0), np.sin(a0))
        edge = GC - 0.62 * d0
        tx, ty, ag = ValueTracker(-4.9), ValueTracker(-2.3), ValueTracker(a0)
        pip = always_redraw(lambda: pipette(V(tx.get_value(), ty.get_value()), ag.get_value()))
        dirv = lambda: V(np.cos(ag.get_value()), np.sin(ag.get_value()))
        tipv = lambda: V(tx.get_value(), ty.get_value())
        self.at("a fine glass")
        ptag = lab("glass pipette", TEXT).move_to(V(GC[0], -2.2))
        self.add(pip)
        self.play(FadeIn(ptag), run_time=0.4)
        self.at("carries a nucleus")
        self.play(FadeOut(ptag), tx.animate.set_value(edge[0]), ty.animate.set_value(edge[1]), run_time=0.9)
        self.play(gn.animate.scale(0.12).move_to(tipv() - 0.4 * dirv()), run_time=0.8)
        gn.add_updater(lambda m: m.move_to(tipv() - 0.4 * dirv()))
        self.at("into the egg")
        self.play(tx.animate.set_value(3.07), ty.animate.set_value(0.78), ag.animate.set_value(np.deg2rad(20)),
                  run_time=1.6, rate_func=smooth)
        gn.clear_updaters()
        self.play(gn.animate.scale(1 / 0.12 * 0.55 / 0.65).move_to(SITE), tx.animate.set_value(0.4), ty.animate.set_value(0.0),
                  run_time=0.8)
        self.play(FadeOut(out), FadeOut(pip), run_time=0.3)
        self.remove(pip)
        self.at("cytoplasm")
        reg = Circle(radius=1.0, stroke_color=GOLD, stroke_width=5, fill_color=GOLD, fill_opacity=0.55).move_to(SITE)
        reg.set_z_index(-1)
        ctag = lab("cytoplasm", GOLD, 30, BOLD).move_to(V(3.4, -0.5))
        self.play(FadeIn(reg), FadeIn(ctag), run_time=0.3)
        self.play(reg.animate.set_fill(GOLD, 0.25), run_time=0.7)
        self.at("supplies the")
        self.play(FadeOut(reg), FadeOut(ctag), run_time=0.4)
        rng = np.random.default_rng(7)
        dots = []
        while len(dots) < 14:
            a, rr = rng.uniform(0, 2 * np.pi), rng.uniform(1.3, 2.3)
            p = EC + V(rr * np.cos(a), rr * np.sin(a))
            if np.linalg.norm(p - EC) < ER - 0.25 and np.linalg.norm(p - SITE) > 1.5:
                dots.append(Dot(p, radius=0.09, color=GOLD))
        sch = schem()
        self.play(FadeIn(VGroup(*dots)), FadeIn(sch), run_time=0.3)
        ring = [SITE + 0.8 * V(np.cos(2 * np.pi * k / 14), np.sin(2 * np.pi * k / 14)) for k in range(14)]
        self.at("machinery to")
        self.play(*[d.animate.move_to(p) for d, p in zip(dots, ring)], run_time=1.5)
        self.finish()


def obj_dev(c):
    pages = VGroup(*[Rectangle(width=0.6, height=0.8, stroke_color=TEXT, stroke_width=3, fill_color=TEXT, fill_opacity=0.15)
                     .move_to(c + V(s * 0.31, 0, 0)).rotate(s * 0.06) for s in (-1, 1)])
    nu = nuc(c + V(-1.05, 0), 0.2, op=0.8)
    lens = Circle(radius=0.3, stroke_color=WHITE, stroke_width=4).move_to(c + V(1.0, 0.12))
    hd = Line(c + V(1.0 + 0.21, 0.12 - 0.21), c + V(1.5, -0.38), color=WHITE, stroke_width=5)
    return VGroup(pages, nu, lens, hd)


def obj_breed(c):
    house = Polygon(c + V(-0.7, -0.45), c + V(0.7, -0.45), c + V(0.7, 0.25), c + V(0, 0.7), c + V(-0.7, 0.25),
                    stroke_color=TEXT, stroke_width=4, fill_color=GOLD, fill_opacity=0.18)
    return VGroup(house, nuc(c + V(-0.28, -0.1), 0.2, op=0.8), nuc(c + V(0.28, -0.1), 0.2, op=0.8))


def obj_cons(c):
    rack = Rectangle(width=1.7, height=0.9, stroke_color=TEXT, stroke_width=4, fill_color=TEXT, fill_opacity=0.08).move_to(c)
    vials = VGroup(*[RoundedRectangle(corner_radius=0.08, width=0.3, height=0.7, stroke_color=WHITE, stroke_width=3,
                                      fill_color=WHITE, fill_opacity=0.5 if k == 1 else 0.12).move_to(c + V(-0.5 + 0.5 * k, 0.0)) for k in range(3)])
    return VGroup(rack, vials)


class S06HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        egg = VGroup(egg_body(EC, ER), nuc(SITE, 0.55))
        self.add(egg, badge)
        rows = [(2.2, obj_dev, "developmental\nbiologist"), (0.0, obj_breed, "livestock\nbreeder"),
                (-2.2, obj_cons, "conservation\nbiologist")]
        items = []
        for (y, fn, name) in rows:
            ic = fn(V(1.0, y))
            ic.scale(1.35, about_point=V(1.0, y))
            tg = lab(name, TEXT, 30).move_to(V(3.0, y), aligned_edge=LEFT)
            items.append(VGroup(ic, tg))
        self.play(egg.animate.scale(0.7).move_to(V(-3.7, -0.6)), FadeIn(items[0], scale=0.5), run_time=0.9)
        self.at("livestock breeders")
        self.play(FadeIn(items[1], scale=0.5), run_time=0.5)
        self.at("conservation biologists")
        self.play(FadeIn(items[2], scale=0.5), run_time=0.5)
        until(self, 9.95)
        self.play(FadeOut(VGroup(*items)), egg.animate.scale(1 / 0.7).move_to(V(0.5, -0.3)), run_time=0.5)
        self.finish()


class S07ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        EGC, R7 = V(0.6, 1.3), 1.8
        egg = VGroup(egg_body(EGC, R7), nuc(EGC, 0.5))
        self.add(egg, badge)
        badge_hop(self, badge, 2)
        line, title, dots, chips, objs = track_parts()
        mk_t = ValueTracker(STOPS[0])
        mk = stage_marker(mk_t)
        self.at("how far")
        self.play(Create(line), FadeIn(title), FadeIn(dots[0]), FadeIn(objs[0]), FadeIn(chips[0]), FadeIn(mk), run_time=0.9)
        self.at("ball of cells")
        cur = egg
        b = ball(EGC, R7, 2)
        self.play(ReplacementTransform(cur, b), mk_t.animate.set_value(STOPS[1]), FadeIn(dots[1]), FadeIn(objs[1]), FadeIn(chips[1]), run_time=0.7)
        cur = b
        for n in (4, 7):
            b = ball(EGC, R7, n)
            self.play(ReplacementTransform(cur, b), run_time=0.3)
            cur = b
        self.at("feeding tadpole")
        self.play(mk_t.animate.set_value(STOPS[2]), FadeIn(dots[2]), FadeIn(chips[2]), run_time=0.9)
        self.at("In 1962")
        gtag = lab("John Gurdon, 1962", TEXT, 28).move_to(V(4.5, 1.8))
        self.play(FadeIn(gtag, shift=DOWN * 0.4), run_time=0.8)
        self.at("gut lining")
        g, _ = left_col_gut()
        g.move_to(V(-4.9, 0.35))
        tg = VGroup(lab("from a feeding", TEXT, 28), lab("tadpole's gut", TEXT, 28)).arrange(DOWN, buff=0.03, aligned_edge=LEFT).move_to(V(-2.8, 0.35))
        self.play(FadeIn(g), FadeIn(tg), run_time=0.5)
        for _ in range(3):
            self.play(g.nuc.animate.scale(1.35), rate_func=there_and_back, run_time=0.6)
        self.finish()


class S08ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        line, title, dots, chips, objs = track_parts()
        mk_t = ValueTracker(STOPS[0])
        mk = stage_marker(mk_t)
        gut, gtag = left_col_gut()
        self.add(badge, line, title, *dots, *objs, *chips, mk, gut)
        eggs = [egg_dot(p) for p in field_pos()]
        for e in eggs:
            e.set_fill(GOLD, 0)
        cnt_t = ValueTracker(0)
        cnt = always_redraw(lambda: M("{:.0f} eggs".format(cnt_t.get_value()), 36, TEXT).move_to(V(-4.6, 1.35)))
        t_start = self.elapsed() + 0.1
        FILL = 4.2
        cnt_t.add_updater(lambda m: m.set_value(round(726 * min(1.0, max(0.0, (self.elapsed() - t_start) / FILL)))))
        shown = [0]

        def reveal(m):
            n = int(cnt_t.get_value())
            if n > shown[0]:
                for e in eggs[shown[0]:n]:
                    e.set_fill(GOLD, 0.5)
                shown[0] = n
        vg = VGroup(*eggs)
        vg.add_updater(reveal)
        self.add(*eggs, cnt, cnt_t, schem_pred())
        self.wait(FILL + 0.15)
        vg.clear_updaters()
        cnt_t.clear_updaters()
        cnt_t.set_value(726)
        for e in eggs:
            e.set_fill(GOLD, 0.5)
        self.at("been destroyed")
        self.play(FadeIn(gtag), run_time=0.8)
        self.at("Wouldn't he")
        q = question_card(QUESTION)
        self.play(FadeIn(q), run_time=1.5)
        self.finish()


class S09Pause(PredictPause):
    QUESTION = QUESTION
    SECONDS = 4.5

    def backdrop(self):
        self.add(level_badge(2))
        predict_world(self)
        return VGroup()


class S10ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge)
        w = predict_world(self)
        eggs, mk_t = w["eggs"], w["mk_t"]
        rng = np.random.default_rng(7)
        pos = field_pos()
        cand = [i for i in range(len(eggs)) if 12 <= i % FCOLS <= 24]
        ok = sorted(int(i) for i in rng.choice(cand, 10, replace=False))
        bad = [i for i in range(len(eggs)) if i not in ok]
        self.play(VGroup(*[eggs[i] for i in bad]).animate.set_fill(GOLD, 0.16), run_time=1.8)
        self.at("10 of 726")
        self.play(*[eggs[i].animate.scale(1.9).set_fill(GREEN, 1) for i in ok], run_time=0.5)
        runs = []
        for k, i in enumerate(ok):
            p = pos[i]
            path = VMobject().set_points_as_corners([p, V(p[0], TRK_Y), V(STOPS[2], TRK_Y)])
            c = Circle(radius=0.16, stroke_color=GREEN, stroke_width=3, fill_color=GREEN, fill_opacity=0.9).move_to(p)
            runs.append((c, path))
        TT, LAG = 3.4, 0.15
        d = TT / (1 + LAG * (len(ok) - 1))
        self.remove(w["cnt"])
        start_t = self.elapsed()

        def tally_text():
            n = sum(1 for k in range(len(ok)) if self.elapsed() >= start_t + k * LAG * d + d)
            return M("{} of 726".format(n), 36, TEXT).move_to(V(-4.6, 1.35))
        tally = always_redraw(tally_text)
        self.add(tally)
        self.add(*[c for c, _ in runs])
        self.play(mk_t.animate.set_value(STOPS[2]),
                  LaggedStart(*[MoveAlongPath(c, pth) for c, pth in runs], lag_ratio=LAG), run_time=TT)
        self.play(FadeOut(VGroup(*[c for c, _ in runs])), w["chips"][2][0].animate.set_fill(GREEN, 0.4), run_time=0.4)
        self.at("divided by")
        t1 = M("10 ÷ 726", 36, TEXT).move_to(V(-4.2, -0.75), aligned_edge=LEFT)
        self.remove(tally)
        mv = M("10 of 726", 36, TEXT).move_to(V(-4.6, 1.35))
        self.add(mv)
        self.play(FadeOut(w["title"]), FadeOut(mv), FadeIn(t1), run_time=0.8)
        self.at("is about")
        pct = ValueTracker(0)
        ar = always_redraw(lambda: M("10 ÷ 726 ≈ {:.1f}%".format(pct.get_value()), 36, TEXT).move_to(V(-4.2, -0.75), aligned_edge=LEFT))
        self.remove(t1)
        self.add(ar)
        self.play(pct.animate.set_value(10 / 726 * 100), run_time=1.4)
        self.at("percent")
        self.remove(w["mk"])
        self.play(FadeOut(VGroup(*eggs, w["line"], *w["dots"], *w["objs"], *w["chips"], w["sch"])), run_time=1.2)
        self.at("Rare")
        self.play(FadeOut(ar), run_time=0.3)
        self.remove(ar)
        gut = w["gut"]
        ballc = V(0.2, 0.2)
        bl = ball(ballc, 1.5, 7)
        self.play(FadeIn(bl, scale=0.6), run_time=0.5)
        nerve = nerve_cell(V(3.3, 2.3), 0.5)
        muscle = VGroup(RoundedRectangle(corner_radius=0.25, width=2.0, height=0.55, stroke_color=CYAN, stroke_width=4,
                                         fill_color=CYAN, fill_opacity=0.12).move_to(V(3.7, 0.5)), nuc(V(3.7, 0.5), 0.13, op=0.9))
        blood = VGroup(Circle(radius=0.5, stroke_color=CYAN, stroke_width=4, fill_color=CYAN, fill_opacity=0.12).move_to(V(3.7, -1.5)),
                       nuc(V(3.7, -1.5), 0.15, op=0.9))
        lk = [Line(V(1.4, 0.85), V(2.55, 2.2), color=PURPLE, stroke_width=3), Line(V(1.7, 0.2), V(2.65, 0.5), color=PURPLE, stroke_width=3),
              Line(V(1.4, -0.45), V(3.1, -1.35), color=PURPLE, stroke_width=3)]
        labs = [lab("nerve cell", TEXT).move_to(V(3.7, 1.55)), lab("muscle cell", TEXT).move_to(V(3.7, -0.2)),
                lab("blood cell", TEXT).move_to(V(3.7, -2.3))]
        self.at("nerve")
        self.play(FadeIn(nerve, scale=0.4), Create(lk[0]), FadeIn(labs[0]), run_time=0.6)
        self.at("muscle")
        self.play(FadeIn(muscle, scale=0.4), Create(lk[1]), FadeIn(labs[1]), run_time=0.6)
        self.at("and blood")
        self.play(FadeIn(blood, scale=0.4), Create(lk[2]), FadeIn(labs[2]), run_time=0.6)
        self.at("directed by")
        back = Line(gut.nuc.get_center() + V(0.4, 0, 0), ballc + V(-1.5, 0, 0), color=PURPLE, stroke_width=3)
        self.play(FadeOut(w["gtag"]), Create(back), gut.nuc.animate.scale(1.3), run_time=0.8)
        self.finish()


# ---------------------------------------------------------------- s11 balance
BAL_P = V(0.0, 1.4)
BAL_L = 3.0
HANG = 2.7
TH = ValueTracker(0.0)


def tray_target(side):
    th = TH.get_value()
    return V(side * BAL_L * np.cos(th), BAL_P[1] - side * BAL_L * np.sin(th) - HANG, 0)


def make_pan(side):
    tray = Rectangle(width=3.0, height=0.12, stroke_color=TEXT, stroke_width=3, fill_color=TEXT, fill_opacity=0.6)
    c = tray_target(side)
    tray.move_to(c)
    hs = [Line(c + V(-1.5, 0, 0), c + V(-1.5, 1.9, 0)), Line(c + V(1.5, 0, 0), c + V(1.5, 1.9, 0)),
          Line(c + V(-1.5, 1.9, 0), c + V(0, HANG, 0)), Line(c + V(1.5, 1.9, 0), c + V(0, HANG, 0))]
    for h in hs:
        h.set_stroke(TEXT, 3)
    g = VGroup(tray, *hs)
    g.side = side
    g.add_updater(lambda m: m.shift(tray_target(m.side) - m[0].get_center()))
    return g


class S11GradLogic(SpokenScene):
    def construct(self):
        TH.set_value(0.0)
        badge = level_badge(2)
        pos = grid_pos()
        succ_i = 15
        units = []
        for i, p in enumerate(pos):
            if i == succ_i:
                continue
            u = egg_unit(p, with_dash=False)
            u.add(xmark(p, 0.12))
            u.set_opacity(0.3)
            units.append(u)
        win = egg_unit(pos[succ_i], with_dash=False)
        win.body.set_fill(GREEN, 0.7).set_stroke(GREEN, 4)
        self.add(badge, *units, win)
        badge_hop(self, badge, 3)
        ROW_Y = 0.8
        slots = [V(-5.6 + 0.82 * k, ROW_Y) for k in range(12)]
        anims = [u.animate.scale(1.48).move_to(slots[k % 12]) for k, u in enumerate(units)]
        anims.append(win.animate.scale(2.6).move_to(V(5.1, ROW_Y)))
        self.play(*anims, run_time=1.3)
        extras = VGroup(*units[12:])
        self.play(FadeOut(extras), run_time=0.3)
        self.at("Failures prove")
        qm = lab("?", WHITE, 72, BOLD).move_to(V(-1.1, 2.1))
        self.play(FadeIn(qm, scale=0.5), run_time=0.4)
        self.at("many reasons")
        trunk = VGroup(Line(V(-6.0, ROW_Y), V(-6.2, ROW_Y), color=WHITE, stroke_width=3),
                       Line(V(-6.2, ROW_Y), V(-6.2, -2.3), color=WHITE, stroke_width=3))
        ch, stubs = [], []
        for k, txt in enumerate(["damaged by pipette", "egg in poor shape", "genes lost?"]):
            c = chip(txt, WHITE, 28)
            y = -0.5 - 0.9 * k
            c.move_to(V(-5.4 + c.width / 2, y))
            ch.append(c)
            stubs.append(Line(V(-6.2, y), V(-5.4, y), color=WHITE, stroke_width=3))
        self.play(Create(trunk), FadeIn(ch[0]), Create(stubs[0]), run_time=0.5)
        self.at("like pipette")
        self.play(FadeIn(ch[1]), Create(stubs[1]), run_time=0.5)
        until(self, 7.0)
        self.play(FadeIn(ch[2]), Create(stubs[2]), run_time=0.5)
        until(self, 7.9)
        junk = VGroup(trunk, *ch, *stubs)
        self.play(FadeOut(junk, target_position=V(-1.1, ROW_Y), scale=0.1), FadeOut(qm), run_time=0.7)
        self.at("One normal")
        beam = always_redraw(lambda: Line(V(-BAL_L * np.cos(TH.get_value()), BAL_P[1] + BAL_L * np.sin(TH.get_value()), 0),
                                          V(BAL_L * np.cos(TH.get_value()), BAL_P[1] - BAL_L * np.sin(TH.get_value()), 0),
                                          color=TEXT, stroke_width=7))
        post = VGroup(Line(BAL_P, V(0, -3.2), color=TEXT, stroke_width=7), Line(V(-0.6, -3.2), V(0.6, -3.2), color=TEXT, stroke_width=7))
        panl, panr = make_pan(-1), make_pan(1)
        self.add(post, beam, panl, panr)
        tc = tray_target(-1)
        piles = []
        for k, u in enumerate(units[:12]):
            r_, c_ = divmod(k, 4)
            piles.append(tc + V(-0.84 + 0.56 * c_, 0.06 + 0.27 + 0.56 * r_, 0))
        rc = tray_target(1)
        tad = chip("normal feeding tadpole", GREEN, 28).move_to(rc + V(0.35, -0.85, 0))
        self.play(*[u.animate.scale(0.675).move_to(p) for u, p in zip(units[:12], piles)],
                  win.animate.scale(0.64).move_to(rc + V(-0.55, 0.06 + 0.45, 0)), FadeIn(tad), run_time=1.1)
        panl.add(*units[:12])
        panr.add(win, tad)
        self.at("proves a lot")
        self.play(TH.animate.set_value(0.2), run_time=1.1)
        self.at("every instruction")
        bk = book_open(rc + V(0.85, 0.08, 0), 0.8, 8, lit=range(8), spread=40)
        self.play(FadeIn(bk), run_time=0.5)
        panr.add(bk)
        self.finish()


class S12GradMarker(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        EG, R = V(-0.2, -0.5), 2.5
        body = egg_body(EG, R)
        donor = nuc(EG + V(0.55, -0.1), 0.7, op=0.55)
        sitec = EG + V(-1.0, 1.0)
        site = dashed(sitec, 0.55, GREY, 3.5)
        egg = VGroup(body, donor)
        self.add(egg, site, badge)
        self.at("truly gone")
        qm = lab("?", WHITE, 72, BOLD).move_to(sitec + V(-0.3, -1.0))
        self.play(FadeIn(qm), run_time=0.2)
        for _ in range(6):
            self.play(site.animate.set_opacity(0.1), run_time=0.15)
            self.play(site.animate.set_opacity(1.0), run_time=0.15)
        self.at("genetic marker")
        tag = Rectangle(width=0.7, height=0.5, stroke_width=0, fill_color=ORANGE, fill_opacity=1).move_to(EG + V(1.0, 1.9, 0))
        tl = lab("genetic marker", ORANGE, 30).move_to(EG + V(0.1, -1.45))
        self.play(FadeOut(qm), FadeIn(tl), tag.animate.move_to(EG + V(1.05, 0.5, 0)), run_time=0.8)
        until(self, 6.0)
        EGL, RL = V(-3.4, -0.9), 2.0
        cells = ball(EGL, RL, 7, orange=True)
        self.play(FadeOut(VGroup(tag, tl, site)), egg.animate.scale(RL / R).move_to(EGL), run_time=0.6)
        self.play(ReplacementTransform(egg, cells), run_time=0.5)
        self.at("Tadpole cells")
        px, pw = 3.4, 5.6
        p1 = RoundedRectangle(corner_radius=0.15, width=pw, height=2.6, stroke_color=TEXT, stroke_width=3).move_to(V(px, 1.7))
        p1t = lab("tadpole cells", TEXT, 28).move_to(V(px, 2.55))

        def headers(y):
            h1 = lab("donor marker", ORANGE, 28).move_to(V(1.95, y))
            sw = Square(side_length=0.26, stroke_width=0, fill_color=GREY, fill_opacity=1)
            h2t = lab("egg marker", TEXT, 28)
            h2 = VGroup(sw, h2t).arrange(RIGHT, buff=0.12).move_to(V(4.65, y))
            return VGroup(h1, h2), h1, h2
        hd1, h11, h12 = headers(1.7)
        self.play(FadeIn(p1), FadeIn(p1t), FadeIn(hd1), run_time=0.6)
        self.at("show the donor's")
        ck1 = check(V(1.95, 0.85), 0.5, GREEN)
        self.play(Create(ck1), run_time=0.5)
        self.at("egg's marker")
        p2 = RoundedRectangle(corner_radius=0.15, width=pw, height=2.6, stroke_color=RED, stroke_width=4).move_to(V(px, -1.75))
        p2t = lab("old nucleus survived", RED, 28).move_to(V(px, -0.8))
        hd2, _, h22 = headers(-1.7)
        self.play(FadeIn(p2), FadeIn(p2t), FadeIn(hd2), run_time=0.6)
        self.at("would mean")
        ck2 = check(V(4.65, -2.55), 0.5, RED)
        self.play(Create(ck2), run_time=0.5)
        self.finish()


class S13GradDoubt(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        xs = [-2.6, -1.7, -0.8, 0.1, 1.0]
        row = VGroup(*[gut_cell(V(x, 1.1), 1.2) for x in xs if abs(x + 0.8) > 0.01])
        plain = VGroup(Circle(radius=0.42, stroke_color=CYAN, stroke_width=5, fill_color=CYAN, fill_opacity=0.12).move_to(V(-0.8, 1.1)),
                       nuc(V(-0.8, 1.1), 0.17))
        win = VGroup(egg_body(V(4.6, 1.5), 0.75), nuc(V(4.6, 1.5), 0.25))
        wchip = chip("normal feeding tadpole", GREEN, 28).move_to(V(4.1, 0.25))
        self.add(row, plain, win, wchip, badge)
        self.at("a rare")
        qm = lab("?", WHITE, 64, BOLD).move_to(V(-1.45, 2.45))
        arc = VMobject().set_points_smoothly([V(-0.8, 1.6), V(-0.3, 2.55), V(1.6, 2.9), V(3.1, 2.5), V(3.85, 1.9)])
        arc.set_stroke(WHITE, 5)
        doubt = DashedVMobject(arc, num_dashes=28)
        self.play(plain[0].animate.set_stroke(WHITE, 7), FadeIn(qm, scale=0.5), Create(doubt), run_time=2.0, rate_func=linear)
        self.at("Later")
        IC = V(-3.0, -1.5)
        imm = VGroup(Circle(radius=1.7, stroke_color=CYAN, stroke_width=5, fill_color=CYAN, fill_opacity=0.12).move_to(IC))
        inu = nuc(IC, 0.95, op=0.25)
        ys = [-0.5 + 0.2 * k for k in range(6)]
        lines = [Line(IC + V(-0.6, y, 0), IC + V(0.6, y, 0), color=PURPLE, stroke_width=6) for y in ys]
        imm.add(inu, *lines)
        itag = lab("mature immune cell", TEXT, 28).move_to(V(-1.0, -0.65), aligned_edge=LEFT)
        mtag = lab("mouse", TEXT, 30).move_to(V(-1.0, 0.05), aligned_edge=LEFT)
        self.play(FadeIn(imm), FadeIn(itag), run_time=0.5)
        self.at("mouse transfers")
        self.play(FadeIn(mtag), run_time=0.4)
        self.at("permanent DNA mark")
        box = SurroundingRectangle(VGroup(lines[1], lines[2]), color=WHITE, stroke_width=4, buff=0.06)
        rtag = lab("permanent DNA mark", WHITE, 28).move_to(V(-1.0, -1.3), aligned_edge=LEFT)
        self.play(Create(box), FadeIn(rtag), run_time=0.6)
        until(self, 11.1)
        FE = V(1.6, -2.6)
        eg = VGroup(egg_body(FE, 0.8))
        a1 = np.deg2rad(-12)
        tx, ty, ag = ValueTracker(IC[0] + 0.95), ValueTracker(IC[1] + 0.05), ValueTracker(a1)
        pip = always_redraw(lambda: pipette(V(tx.get_value(), ty.get_value()), ag.get_value()))
        tipv = lambda: V(tx.get_value(), ty.get_value())
        dirv = lambda: V(np.cos(ag.get_value()), np.sin(ag.get_value()))
        newn = nuc(IC, 0.95, op=0.45)
        self.add(eg, pip, newn)
        self.play(FadeOut(doubt), FadeOut(qm), FadeOut(rtag), FadeOut(itag), FadeOut(mtag),
                  newn.animate.scale(0.08).move_to(tipv() - 0.35 * dirv()), run_time=0.5)
        newn.add_updater(lambda m: m.move_to(tipv() - 0.35 * dirv()))
        self.play(tx.animate.set_value(FE[0] - 0.6), ty.animate.set_value(FE[1] + 0.15), run_time=0.9)
        newn.clear_updaters()
        self.play(newn.animate.scale(1 / 0.08 * 0.5 / 0.95).move_to(FE), tx.animate.set_value(FE[0] - 2.2), run_time=0.4)
        self.remove(pip)
        arrow = Arrow(V(2.55, -2.6), V(3.15, -2.6), buff=0, color=TEXT, stroke_width=6)
        res = chip("mice carry the\nmark", GREEN, 28).move_to(V(4.75, -2.6))
        self.play(GrowArrow(arrow), FadeIn(res), run_time=0.4)
        self.finish()


class S14GradReprogram(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        EG, R = V(-1.8, -0.35), 2.3
        body = egg_body(EG, R)
        nu = nuc(EG, 1.15, op=0.35)
        self.add(body, nu, badge)
        rng = np.random.default_rng(7)
        dots = []
        while len(dots) < 14:
            a, rr = rng.uniform(0, 2 * np.pi), rng.uniform(1.5, 2.05)
            dots.append(Dot(EG + V(rr * np.cos(a), rr * np.sin(a)), radius=0.09, color=GOLD))
        self.at("cytoplasm")
        ring = [EG + 1.4 * V(np.cos(2 * np.pi * k / 14), np.sin(2 * np.pi * k / 14)) for k in range(14)]
        self.add(*dots)
        self.play(*[d.animate.move_to(p) for d, p in zip(dots, ring)], run_time=1.6)
        self.at("gut nucleus")
        panel = RoundedRectangle(corner_radius=0.15, width=5.4, height=3.5, stroke_color=TEXT, stroke_width=3).move_to(V(3.6, 0.4))
        bx = [1.4, 2.35, 3.3, 4.25, 5.2]
        bars = [Rectangle(width=0.62, height=1.3, stroke_color=CYAN if k < 2 else PURPLE, stroke_width=4,
                          fill_color=CYAN if k < 2 else PURPLE, fill_opacity=0.7 if k < 2 else 0.18).move_to(V(bx[k], 1.0)) for k in range(5)]
        br1 = Line(V(bx[0] - 0.31, 0.15), V(bx[1] + 0.31, 0.15), color=CYAN, stroke_width=4)
        br2 = Line(V(bx[2] - 0.31, 0.15), V(bx[4] + 0.31, 0.15), color=PURPLE, stroke_width=4)
        t1 = lab("gut genes", TEXT, 28).move_to(V((bx[0] + bx[1]) / 2, -0.3))
        t2 = VGroup(lab("development", TEXT, 28), lab("genes", TEXT, 28)).arrange(DOWN, buff=0.1).move_to(V((bx[2] + bx[4]) / 2, -0.5))
        z1 = Line(EG + V(1.1, 0.4, 0), V(0.9, 2.15, 0), color=TEXT, stroke_width=2.5)
        z2 = Line(EG + V(1.1, -0.4, 0), V(0.9, -1.35, 0), color=TEXT, stroke_width=2.5)
        sch = schem()
        self.play(FadeIn(panel), *[FadeIn(b) for b in bars], FadeIn(br1), FadeIn(br2), FadeIn(t1), FadeIn(t2), Create(z1), Create(z2), FadeIn(sch), run_time=0.8)
        self.at("development genes")
        for k in (2, 3, 4):
            self.play(bars[k].animate.set_fill(WHITE, 0.9).set_stroke(WHITE, 4),
                      *([bars[0].animate.set_fill(CYAN, 0.2), bars[1].animate.set_fill(CYAN, 0.2)] if k == 2 else []),
                      run_time=0.45)
        self.at("That resetting")
        self.play(FadeOut(VGroup(panel, *bars, br1, br2, t1, t2, z1, z2, sch)), run_time=0.5)
        g_chip = chip("gut cell", CYAN, 28).move_to(V(1.7, 1.6))
        e_chip = chip("egg-like", GOLD, 28).move_to(V(1.7, -1.9))
        arc = ArcBetweenPoints(V(1.7, 1.2), V(1.7, -1.5), angle=-2.4, color=TEXT, stroke_width=6)
        arc.add_tip(tip_length=0.25)
        self.play(FadeIn(g_chip), FadeIn(e_chip), run_time=0.4)
        self.at("reprogramming")
        rl = lab("reprogramming", WHITE, 30, BOLD).move_to(V(3.15, -0.15), aligned_edge=LEFT)
        self.play(Create(arc), FadeIn(rl), run_time=0.9)
        self.finish()


class S15GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        egg = VGroup(egg_body(V(-1.8, -0.35), 2.3), nuc(V(-1.8, -0.35), 1.15, op=0.35))
        self.add(egg, badge)
        self.play(egg.animate.scale(0.74).move_to(V(-4.2, -0.5)), run_time=0.9)
        self.at("cloned mammals")
        row = VGroup(*[VGroup(egg_body(V(-0.6 + 1.5 * k, 2.0), 0.6), nuc(V(-0.6 + 1.5 * k, 2.0), 0.24, op=0.9)) for k in range(4)])
        t1 = lab("cloned mammals", TEXT, 30).move_to(V(2.0, 0.95))
        self.play(LaggedStart(*[FadeIn(e, scale=0.4) for e in row], lag_ratio=0.25), FadeIn(t1), run_time=1.0)
        self.at("search for factors")
        vial = RoundedRectangle(corner_radius=0.15, width=0.9, height=1.7, stroke_color=TEXT, stroke_width=4).move_to(V(-0.2, -0.5))
        cells = VGroup(*[Circle(radius=0.14, stroke_color=CYAN, stroke_width=2.5, fill_color=CYAN, fill_opacity=0.4)
                         .move_to(V(-0.2 + dx, -0.85 + dy)) for dx, dy in [(-0.16, 0.0), (0.16, 0.0), (0.0, 0.28), (-0.16, 0.56), (0.16, 0.56)]])
        fac = VGroup(*[Dot(V(1.4 + dx, -0.5 + dy), radius=0.13, color=WHITE) for dx, dy in [(-0.25, 0.2), (0.25, 0.25), (0.0, -0.25)]])
        t2 = lab("reprogramming factors", TEXT, 30).move_to(V(0.9, -1.9))
        self.play(FadeIn(vial), FadeIn(cells), FadeIn(fac), FadeIn(t2), run_time=0.7)
        self.at("into stem cells")
        ar = Arrow(V(2.2, -0.5), V(3.4, -0.5), buff=0, color=TEXT, stroke_width=6)
        sc_ = chip("stem cells", TEXT, 30).move_to(V(5.0, -0.5))
        self.play(GrowArrow(ar), FadeIn(sc_), run_time=0.6)
        until(self, 8.9)
        self.play(FadeOut(VGroup(row, t1, vial, cells, fac, t2, ar, sc_)), egg.animate.scale(1 / 0.74).move_to(V(-1.8, -0.35)), run_time=0.4)
        self.finish()


class S16Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        egg = VGroup(egg_body(V(2.7, 0.1), 0.9), nuc(V(2.7, 0.1), 0.34, op=0.9))
        gut = gut_cell(V(5.2, 1.4), 2.0)
        nerve = nerve_cell(V(3.9, -1.2), 0.6)
        l1 = Line(V(3.45, 0.55), V(4.6, 1.1), color=TEXT, stroke_width=3)
        l2 = Line(V(3.05, -0.75), V(3.5, -0.95), color=TEXT, stroke_width=3)
        gl = lab("gut cell", TEXT, 28).move_to(V(5.2, -0.1))
        nl = lab("nerve cell", TEXT, 28).move_to(V(4.5, -2.15))
        self.add(badge, egg, gut, nerve, l1, l2, gl, nl)
        lad = HopLadder([dict(level=l) for l in LEVELS], here=None, x=-5.8, y_bottom=-2.8, spacing=1.5, text_w=6.0,
                        hex_h=0.9, level_size=24, title_size=28)
        groups = [lad.fill(i, RUNGS[i]) for i in range(4)]
        lad.gold.move_to(V(-5.8, lad.rung_y(3), 0))
        lad.hex.move_to(lad.stand(3))
        old = VGroup(badge.rails, badge.rungs, badge.gold, badge.name)
        self.play(FadeOut(old), badge.hexm.animate.scale(0.9 / 0.56).move_to(lad.stand(3)),
                  FadeIn(VGroup(lad.rails, lad.rung_lines, lad.deeper, lad.simpler, lad.levels, lad.gold)), FadeIn(groups[0]),
                  run_time=0.7)
        self.remove(badge.hexm)
        self.add(lad.hex)
        self.at("shows")
        self.play(FadeIn(groups[1]), run_time=0.4)
        self.at("a specialized")
        self.play(FadeIn(groups[2]), run_time=0.4)
        self.at("cell's nucleus")
        self.play(FadeIn(groups[3]), run_time=0.4)
        self.at("nucleus can")
        self.play(gut.nuc.animate.scale(1.4).set_stroke(WHITE, 6), run_time=0.6)
        self.at("whole animal")
        tad = chip("normal feeding tadpole", GREEN, 28).move_to(V(3.9, -3.0))
        self.play(FadeIn(tad, shift=UP * 0.2), run_time=0.5)
        self.finish()


class S17End(EndCard):
    LINE = "Nuclear transfer shows that a specialized cell's nucleus can still direct a whole animal."
