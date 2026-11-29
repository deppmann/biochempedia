"""Chapter 1: Pick the graph, then build it.

The affine Plot helper and label/stamp idiom follow ap-chi-square/scenes.py.
The shared concept colours and source data are fixed by CHAPTERS.md. Every
statistical mark below is calculated from those data. Plant cartoons and the
whole/parts example are explicitly schematic. No LaTeX or molecular drawings.
"""
from bp_style import *
from decimal import Decimal, ROUND_HALF_UP

ORANGE = "#F29E4C"
PURPLE = "#B39DDB"
CROSS = np.array([12, 12, 18.25, 19.125, 20.375, 21, 21, 21.5,
                  21.625, 22, 22.125, 22.125, 23, 23.25, 23.5])
SELF = np.array([12.75, 15.25, 15.5, 16.25, 16.5, 17.375, 18, 18,
                 18, 18.375, 18.625, 18.625, 20, 20, 20.375])
MEANS = np.array([CROSS.mean(), SELF.mean()])
SES = np.array([a.std(ddof=1) / np.sqrt(len(a)) for a in (CROSS, SELF)])
POTATO_X = np.array([0., .2, .4, .6])
POTATO_Y = np.array([14.2, 5.1, -3.8, -11.4])
POTATO_FIT = np.polyfit(POTATO_X, POTATO_Y, 1)
DNA_BP = np.array([500., 1000., 2000., 3000., 5000., 10000.])
DNA_MM = np.array([45.9, 39.9, 33.9, 30.8, 26., 19.3])
DNA_FIT = np.polyfit(DNA_MM, np.log10(DNA_BP), 1)
TAKEAWAY = "The x-axis decides; every element lets a reader check you."


def fmt(value, places=2):
    # Round decimal teaching measurements conventionally (17.575 → 17.58).
    return str(Decimal(str(round(float(value), 10))).quantize(
        Decimal(10) ** -places, rounding=ROUND_HALF_UP))


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width + .36, height=t.height + .30,
                         corner_radius=.12, stroke_color=color, stroke_width=2,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


class Plot:
    """Reference film's affine data-to-scene mapping; no sketched plots."""
    def __init__(self, box, xr, yr, xticks=(), yticks=()):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr
        self.xaxis = Line(self.pt(xr[0], yr[0]), self.pt(xr[1], yr[0]),
                          color=BLUE, stroke_width=3)
        self.yaxis = Line(self.pt(xr[0], yr[0]), self.pt(xr[0], yr[1]),
                          color=WHITE, stroke_width=3)
        self.parts = VGroup(self.xaxis, self.yaxis)
        self.ticks = VGroup()
        for v, s in xticks:
            p = self.pt(v, yr[0])
            self.ticks.add(Line(p, p + DOWN * .10, color=BLUE),
                           T(s, 22).next_to(p, DOWN, buff=.14))
        for v, s in yticks:
            p = self.pt(xr[0], v)
            self.ticks.add(Line(p, p + LEFT * .10, color=WHITE),
                           T(s, 24).next_to(p, LEFT, buff=.14))
        self.parts.add(self.ticks)

    def pt(self, x, y):
        return np.array([self.x0 + (x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0 + (y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0), 0.])

    def line(self, fn, a, b, color=WHITE, width=3):
        # A straight segment for linear functions; numerical samples otherwise.
        return VMobject(color=color, stroke_width=width).set_points_as_corners(
            [self.pt(x, fn(x)) for x in np.linspace(a, b, 80)])


def greenhouse(moving=True, named=False):
    """Thirty schematic stalks in four pots, fixed left-third geometry.

    Cartoon heights encode no observations. Exact observations live in CROSS
    and SELF and are used for the graph, not inferred from this schematic.
    """
    g = VGroup()
    frame = RoundedRectangle(width=3.3, height=5.8, corner_radius=.15,
                             stroke_color=GREY, stroke_opacity=.25,
                             fill_color=BLUE, fill_opacity=.025).move_to([-4.85, .15, 0])
    frame.layout_ok = {"outside"}  # leaves intentionally sit in front of greenhouse posts
    g.add(frame)
    for x in (-5.72, -3.98):
        g.add(Line([x, -1.92, 0], [x, 2.8, 0], color=GREY, stroke_opacity=.15))
    g.add(label("Darwin 1876" if named else "Data → graph", -4.85, 2.65, 28))
    # A compact ledger above the plants, without invented entries.
    ledger = VGroup(Line([-6.05, 1.93, 0], [-3.65, 1.93, 0], color=GREY),
                    Line([-4.85, 1.53, 0], [-4.85, 2.2, 0], color=GREY),
                    label("Cross", -5.45, 2.16, 24, TEAL),
                    label("Self", -4.24, 2.16, 24, GOLD))
    if named:
        ledger.add(label("n = 15", -5.45, 1.68, 24, TEAL),
                   label("n = 15", -4.24, 1.68, 24, GOLD))
    else:
        ledger.add(Line([-5.9, 1.68, 0], [-5.0, 1.68, 0], color=TEAL),
                   Line([-4.7, 1.68, 0], [-3.8, 1.68, 0], color=GOLD))
    g.add(ledger)
    stalks = VGroup()
    # Pots are shown in two rows, so the stalks can be individually distinguished.
    for k, (cx, base, count) in enumerate([(-5.65, -.15, 8), (-4.05, -.15, 8),
                                           (-5.65, -1.65, 7), (-4.05, -1.65, 7)]):
        color = TEAL if k % 2 == 0 else GOLD
        for j in range(count):
            sx = cx + (j-(count-1)/2)*.135
            h = 1.20 + (j % 3)*.09  # decorative, not a data scale
            stem = Line([sx, base, 0], [sx, base+h, 0], color=color, stroke_width=2)
            leaves = VGroup()
            for level, side in ((.40, -1), (.62, 1), (.83, -1)):
                p = np.array([sx, base+h*level, 0])
                leaves.add(Polygon(p, p+[side*.20, .17, 0], p+[side*.12, .01, 0],
                                   stroke_width=0, fill_color=color, fill_opacity=.8))
            plant = VGroup(stem, leaves)
            if moving:
                plant.phase, plant.clock, plant.last_angle = j*.47+k, 0., 0.
                pivot = np.array([sx, base, 0])
                def sway(m, dt, pivot=pivot):
                    m.clock += dt
                    angle = .018*np.sin(.7*m.clock+m.phase)
                    m.rotate(angle-m.last_angle, about_point=pivot)
                    m.last_angle = angle
                plant.add_updater(sway)
            stalks.add(plant)
        pot = Polygon([cx-.58, base+.04, 0], [cx+.58, base+.04, 0],
                      [cx+.44, base-.44, 0], [cx-.44, base-.44, 0],
                      stroke_color="#A76D50", fill_color="#774A36", fill_opacity=.8)
        g.add(pot)
    g.add(stalks)
    g.add(Line([-6.45, -2.18, 0], [-3.25, -2.18, 0], color="#A76D50", stroke_width=7),
          label("schematic", -4.85, -2.55, 24))
    g.stalks = stalks
    return g


def canvas():
    r = RoundedRectangle(width=9.3, height=6.8, corner_radius=.15,
                         stroke_color=GREY, stroke_opacity=.23, stroke_width=1.5,
                         fill_color="#151C2B", fill_opacity=.45).move_to([1.85, 0, 0])
    r.set_z_index(-5)
    return r


def world(scene, named=False, moving=True):
    w = greenhouse(moving, named)
    scene.add(canvas(), w)
    return w


def summary_table(x=1.8, y=1.35):
    # Rows are treatments, not falsely paired raw observations.
    xx = (x-1.8, x+1.9)
    headings = VGroup(label("Pollination\ntreatment", xx[0], y+.6, 28, BLUE),
                      label("Mean height\n(in)", xx[1], y+.6, 28, WHITE))
    left = VGroup(label("Cross-fertilised", xx[0], y-.35, 28, TEAL),
                  label("Self-fertilised", xx[0], y-1.05, 28, GOLD))
    right = VGroup(*[label(fmt(a), xx[1], y-.35-i*.7, 32, WHITE, True)
                        for i, a in enumerate(MEANS)])
    rules = VGroup(Line([x-3.45, y+.02, 0], [x+3.45, y+.02, 0], color=GREY),
                   Line([x+.15, y+1.07, 0], [x+.15, y-1.45, 0], color=GREY))
    g = VGroup(headings, left, right, rules)
    g.left, g.right = left, right
    return g


def corn_preview(cx, kind="bar", bottom=-1.65, width=2.5, height=1.10):
    p = Plot((cx-width/2, cx+width/2, bottom, bottom+height), (0, 3), (0, 25))
    points = [p.pt(i+1, m) for i, m in enumerate(MEANS)]
    marks = VGroup()
    if kind == "bar":
        for point, col in zip(points, (TEAL, GOLD)):
            marks.add(Rectangle(width=.52, height=point[1]-bottom,
                                stroke_color=col, fill_color=col, fill_opacity=.45)
                      .move_to([point[0], (point[1]+bottom)/2, 0]))
    else:
        marks.add(Line(*points, color=WHITE, stroke_width=3),
                  *[Dot(q, radius=.055, color=WHITE) for q in points])
    g = VGroup(p.parts, marks)
    g.marks, g.p = marks, p
    return g


def prediction_layout(scene):
    w = world(scene, named=True, moving=False)
    table = summary_table(y=1.45)
    tag = label("computed: Darwin 1876 heights", 1.85, -.25, 22)
    line = corn_preview(-.2, "line")
    bars = corn_preview(4.0, "bar")
    previews = VGroup(line, bars).set_opacity(.55)
    names = VGroup(label("Line?", -.2, -2.0, 28), label("Bar?", 4, -2.0, 28))
    question = label("Predict: line or bar\nfor cross vs self?", 1.85, -2.85, 38)
    scene.add(table, tag, previews, names, question)
    return w, table, tag, line, bars, names, question


RAIL_TEXT = ("Axes\n+ units", "Uniform\nticks", "Bars", "Errors\n+ legend", "Stay\nin range")


def rail(active=()):
    g = VGroup()
    for i, (s, x) in enumerate(zip(RAIL_TEXT, (-1.9, -.05, 1.6, 3.45, 5.45))):
        c = BLUE if i == 0 else ORANGE if i == 3 else TEXT
        g.add(label(s, x, 3.02, 22, c).set_opacity(1 if i in active else .34))
    return g


class CornGraph:
    """Canonical plot geometry, rebuilt unchanged in chapter build/recap scenes."""
    def __init__(self, units=True, ticks=True, bars=True, errors=True, title=True):
        self.p = Plot((-1.5, 5.95, -2.28, 2.12), (0, 3), (0, 25),
                      yticks=[(i, str(i)) for i in range(0, 26, 5)] if ticks else [])
        self.axes = self.p.parts
        self.xname = label("Pollination treatment", 2.1, -3.16, 28, BLUE)
        self.yname = label("Plant height (in)" if units else "Plant height", -2.48, -.05, 28)
        self.yname.rotate(PI/2)
        self.xs = (.80, 1.95)
        self.names = VGroup(*[label(s, self.p.pt(x, 0)[0], -2.66, 28, c)
                             for x, s, c in zip(self.xs, ("Cross-fertilised", "Self-fertilised"), (TEAL, GOLD))])
        self.bars, self.numbers, self.errors = VGroup(), VGroup(), VGroup()
        for x, m, se, c in zip(self.xs, MEANS, SES, (TEAL, GOLD)):
            q = self.p.pt(x, m)
            b = Rectangle(width=1.4, height=q[1]-self.p.y0, stroke_color=c,
                          stroke_width=3, fill_color=c, fill_opacity=.32)
            b.move_to([q[0], (q[1]+self.p.y0)/2, 0])
            self.bars.add(b)
            self.numbers.add(label(fmt(m), q[0], q[1]-.56, 30, TEXT, True))
            lo, hi = self.p.pt(x, m-2*se), self.p.pt(x, m+2*se)
            self.errors.add(VGroup(Line(lo, hi, color=ORANGE, stroke_width=5),
                                   Line(lo+LEFT*.24, lo+RIGHT*.24, color=ORANGE, stroke_width=5),
                                   Line(hi+LEFT*.24, hi+RIGHT*.24, color=ORANGE, stroke_width=5)))
        self.legend = VGroup()
        for y, c, s in ((1.1, TEAL, "Cross"), (.64, GOLD, "Self"), (.18, ORANGE, "±2 SE")):
            self.legend.add(Line([4.50, y, 0], [4.78, y, 0], color=c, stroke_width=5),
                            label(s, 5.40, y, 24, c))
        self.legend.add(label("n = 15", 5.15, -.32, 24))
        box = RoundedRectangle(width=2.05, height=2.02, corner_radius=.12,
                               stroke_color=GREY, fill_color=BG, fill_opacity=1).move_to([5.17, .42, 0])
        self.legend = VGroup(box, self.legend).shift(RIGHT*.1)
        self.title = label("Darwin corn heights (1876)", 2.0, 2.43, 30)
        self.source = label("computed", 5.30, -1.78, 22)
        self.all = VGroup(self.axes, self.xname, self.yname, self.names)
        if bars:
            self.all.add(self.bars, self.numbers, self.source)
        if errors:
            self.all.add(self.errors, self.legend)
        if title:
            self.all.add(self.title)


def panel(cx):
    return RoundedRectangle(width=2.98, height=5.8, corner_radius=.14,
                            stroke_color=GREY, stroke_opacity=.35,
                            fill_color=BG, fill_opacity=.3).move_to([cx, -.08, 0])


def mini_plot(cx, xr, yr, xticks=(), yticks=()):
    return Plot((cx-1.01, cx+1.08, -1.48, 1.60), xr, yr, xticks, yticks)


class S00Title(TitleCard):
    TITLE = "Pick the graph, then build it"
    LESSON = "Graphs, Means and Error Bars"

    def construct(self):
        world(self)
        heading = label(self.LESSON, 1.85, 2.57, 28, BLUE)
        title = label("Pick the graph,\nthen build it", 1.85, .35, 48)
        rule = Line([.55, -1.12, 0], [3.15, -1.12, 0], color=GOLD, stroke_width=4)
        self.play(FadeIn(heading), FadeIn(title), GrowFromCenter(rule), run_time=.55)
        self.wait(max(0, 2-self.elapsed()))


class S01TableQ(SpokenScene):
    def construct(self):
        world(self)
        table = summary_table(x=.6, y=1.0)
        # Keep the hook's table compact and leave a separate right-hand gallery.
        table.scale(.88).move_to([.30, 1.2, 0])
        self.add(table)
        self.at("You have a table")
        self.at("which graph fits")
        ghosts = VGroup(corn_preview(4.95, "bar", .2, 1.6, 1.1),
                        corn_preview(4.95, "line", -1.25, 1.6, 1.1)).set_opacity(.4)
        # The other two ghost outlines are calculated scatter/histogram marks.
        pp = Plot((3.9, 4.55, .3, 1.2), (0, .6), (-15, 20))
        scatter = VGroup(pp.parts, *[Dot(pp.pt(x, y), radius=.035) for x, y in zip(POTATO_X, POTATO_Y)])
        counts, edges = np.histogram(CROSS, bins=np.arange(10, 27, 4))
        hp = Plot((3.9, 4.55, -1.1, -.2), (10, 26), (0, max(counts)))
        hist = VGroup(hp.parts)
        for n, a, b in zip(counts, edges[:-1], edges[1:]):
            if n:
                l, r = hp.pt(a, 0), hp.pt(b, n)
                hist.add(Rectangle(width=r[0]-l[0], height=r[1]-l[1], color=WHITE,
                                   fill_opacity=.15).move_to((l+r)/2))
        # Arrange four separate silhouettes; avoid overlapping their axes.
        ghosts[0].move_to([5.3, 1.6, 0]); ghosts[1].move_to([5.3, .0, 0])
        scatter.move_to([4.1, 1.6, 0]); hist.move_to([4.1, 0, 0])
        gallery = VGroup(ghosts, scatter, hist).set_opacity(.35)
        question = label("You have a table.\nWhich graph?", 1.85, -2.45, 40)
        self.play(FadeIn(gallery), FadeIn(question), run_time=.5)
        self.at("pick the wrong kind")
        self.play(gallery.animate.set_opacity(.65), run_time=.45)
        self.finish()


class S02XaxisPick(SpokenScene):
    def construct(self):
        world(self)
        table = summary_table(y=1.15)
        self.add(table)
        self.at("Do not start")
        self.at("Look at the independent variable", lead=.8)
        highlight = SurroundingRectangle(table.left, color=BLUE, buff=.18)
        self.play(Create(highlight), run_time=.5)
        self.at("That column sits")
        p = Plot((-1.4, 5.8, -2.20, 1.80), (0, 3), (0, 25))
        self.play(FadeOut(highlight), FadeOut(table[0]), FadeOut(table[3]),
                  ReplacementTransform(table.left, p.xaxis),
                  ReplacementTransform(table.right, p.yaxis), run_time=.8)
        self.at("horizontal x")
        xn = label("x-axis: independent variable", 2.0, -2.83, 32, BLUE)
        yn = label("Mean height (in)", -2.1, -.10, 28, WHITE).rotate(PI/2)
        self.play(FadeIn(xn), FadeIn(yn), run_time=.4)
        self.at("it chooses the graph")
        self.play(FadeIn(label("The x-axis\nchooses the graph", 2.1, .25, 36, BLUE)), run_time=.4)
        self.finish()


class S03StripMain(SpokenScene):
    def construct(self):
        world(self)
        c = (-1.24, 1.85, 4.94)
        self.add(*[panel(x) for x in c])
        bars = corn_preview(c[0], "bar", -1.48, 2.05, 3.08)
        self.add(bars)
        self.at("Separate categories")
        self.at("bar graph")
        self.play(FadeIn(label("Categories\n→ bar", c[0], 2.24, 28, BLUE)),
                  FadeIn(label("computed", c[0], -2.42, 22)), run_time=.35)
        self.at("Continuous numbers", lead=1.0)
        p = mini_plot(c[1], (2, 10), (0, 1.8), [(2, "2"), (10, "10")])
        dots = VGroup(*[Dot(p.pt(t, .4+.15*(t-2)), radius=.065, color=WHITE) for t in (2, 10)])
        self.play(Create(p.parts), FadeIn(dots), run_time=.5)
        self.at("line graph")
        self.play(FadeIn(label("Continuous\n→ line", c[1], 2.24, 28, BLUE)),
                  FadeIn(label("Time (min)", c[1], -2.08, 24)), run_time=.35)
        self.at("joining ordered points")
        self.play(Create(p.line(lambda t: .4+.15*(t-2), 2, 10)),
                  FadeIn(label("Oxygen (mL)", c[1]-1.25, .35, 22).rotate(PI/2)),
                  FadeIn(label("0.40", c[1]-.46, -1.04, 22)),
                  FadeIn(label("1.60", c[1]+.50, 1.46, 22)),
                  FadeIn(label("computed", c[1], -2.59, 22)), run_time=.45)
        self.at("Two continuous measurements", lead=1)
        p2 = mini_plot(c[2], (0, .6), (-15, 20), [(0, "0"), (.6, "0.6")])
        points = VGroup(*[Dot(p2.pt(x, y), radius=.065, color=WHITE) for x, y in zip(POTATO_X, POTATO_Y)])
        self.play(Create(p2.parts), FadeIn(points), run_time=.55)
        self.at("scatter plot")
        self.play(FadeIn(label("Two continuous\n→ scatter", c[2], 2.24, 28, BLUE)),
                  FadeIn(label("Sucrose (M)", c[2], -2.08, 24)), run_time=.35)
        self.at("with a best")
        self.play(Create(p2.line(lambda x: np.polyval(POTATO_FIT, x), 0, .6)),
                  FadeIn(label("Mass change (%)", c[2]-1.25, -.25, 22).rotate(PI/2)),
                  FadeIn(label("computed\n(simulated)", c[2], -2.59, 22)), run_time=.55)
        self.finish()


class S04StripMore(SpokenScene):
    def construct(self):
        world(self)
        c = (-1.24, 1.85, 4.94)
        self.add(*[panel(x) for x in c])
        counts, edges = np.histogram(CROSS, bins=np.arange(10, 27, 4))
        p = mini_plot(c[0], (10, 26), (0, max(counts)), [(12, "12"), (24, "24")])
        hist = VGroup(p.parts)
        for n, a, b in zip(counts, edges[:-1], edges[1:]):
            if n:
                l, r = p.pt(a, 0), p.pt(b, n)
                hist.add(Rectangle(width=r[0]-l[0], height=r[1]-l[1], stroke_color=TEAL,
                                   fill_color=TEAL, fill_opacity=.4).move_to((l+r)/2))
        self.add(hist)
        self.at("One variable")
        self.at("histogram")
        ht = label("One variable\n→ histogram", c[0], 2.24, 28, BLUE)
        self.play(FadeIn(ht), FadeIn(label("Height (in)", c[0], -2.14, 24)),
                  FadeIn(label("computed", c[0], -2.64, 22)), run_time=.30)
        self.at("a box plot", lead=.4)
        q1, med, q3 = np.percentile(CROSS, (25, 50, 75))
        bp = Plot((c[0]-1.03, c[0]+1.03, -1.48, 1.60), (12, 23.5), (0, 1))
        a, b = bp.pt(q1, .5), bp.pt(q3, .5)
        box = Rectangle(width=b[0]-a[0], height=1.1, color=TEAL,
                        fill_color=TEAL, fill_opacity=.2).move_to((a+b)/2)
        whiskers = VGroup(Line(bp.pt(CROSS.min(), .5), a, color=TEAL),
                          Line(b, bp.pt(CROSS.max(), .5), color=TEAL))
        for value, length in ((CROSS.min(), .40), (CROSS.max(), .40), (med, 1.1)):
            q = bp.pt(value, .5)
            whiskers.add(Line(q+DOWN*length/2, q+UP*length/2, color=TEAL, stroke_width=3))
        bpgroup = VGroup(bp.parts, box, whiskers,
                         label("21.5", bp.pt(med, .5)[0], .97, 26),
                         label("12", bp.x0, -1.80, 22), label("23.5", bp.x1, -1.80, 22))
        self.play(ReplacementTransform(hist, bpgroup),
                  ReplacementTransform(ht, label("One variable\n→ box plot", c[0], 2.24, 28, BLUE)), run_time=.55)
        self.at("Parts of one hole", lead=1)
        # Schematic parts; angles partition exactly one circle, no quantitative claim.
        pie = VGroup(*[Sector(radius=1.03, start_angle=start,
                              angle=angle, stroke_color=BG, stroke_width=3,
                              fill_color=color, fill_opacity=.8)
                       for start, angle, color in ((0, PI, BLUE), (PI, PI/2, TEAL), (3*PI/2, PI/2, GOLD))])
        pie.move_to([c[1], .1, 0])
        self.play(FadeIn(pie), run_time=.5)
        self.at("pie chart")
        self.play(FadeIn(label("Parts of whole\n→ pie", c[1], 2.24, 28, BLUE)),
                  FadeIn(label("schematic", c[1], -2.42, 22)), run_time=.35)
        self.at("Data spanning powers", lead=.8)
        # y is log10(base pairs); all six ladder observations and the fit are computed.
        dp = mini_plot(c[2], (19.3, 45.9), (np.log10(500), 4))
        points = VGroup(*[Dot(dp.pt(x, np.log10(y)), radius=.055, color=WHITE)
                           for x, y in zip(DNA_MM, DNA_BP)])
        self.play(Create(dp.parts), FadeIn(points),
                  Create(dp.line(lambda x: np.polyval(DNA_FIT, x), DNA_MM.min(), DNA_MM.max())), run_time=.55)
        self.at("log axis")
        logtitle = label("Wide range\n→ log axis", c[2], 2.24, 28, BLUE)
        self.play(FadeIn(logtitle), FadeIn(label("Distance (mm)", c[2], -1.86, 22)),
                  FadeIn(label("computed\n(simulated)", c[2], -2.47, 22)),
                  FadeIn(label("Size (bp)", 3.70, .05, 22).rotate(PI/2)), run_time=.35)
        self.at("equal steps multiply")
        # The midpoint is geometrically halfway between 10^3 and 10^4.
        logmarks = VGroup()
        for v, text, lx in ((3, "1,000", 4.60), (3.5, "3,160", 5.60), (4, "10,000", 5.05)):
            q = dp.pt(19.3, v)
            logmarks.add(Line(q, q+RIGHT*.16, color=WHITE),
                         label(text, lx, q[1], 22))
        midpoint = label("10^3.5 ≈ 3,160 bp", 4.94, -3.20, 22)
        self.play(FadeIn(logmarks), FadeIn(midpoint), run_time=.45)
        self.finish()


class S05DarwinQ(SpokenScene):
    def construct(self):
        w = world(self, named=True, moving=False)
        self.at("Now apply that rule")
        table = summary_table(y=1.45)
        self.play(FadeIn(table), run_time=.55)
        self.at("He grew 15 pairs")
        pairtag = stamp("15 pairs · 4 pots", -4.85, -3.15, size=24)
        self.play(FadeIn(pairtag), run_time=.35)
        self.at("half cross")
        self.play(Indicate(table.left[0], color=TEAL, scale_factor=1.025), run_time=.5)
        self.at("half self")
        self.play(Indicate(table.left[1], color=GOLD, scale_factor=1.025), run_time=.5)
        self.at("measured each")
        tag = label("computed: Darwin 1876 heights", 1.85, -.25, 22)
        line, bars = corn_preview(-.2, "line"), corn_preview(4.0, "bar")
        previews = VGroup(line, bars).set_opacity(.55)
        names = VGroup(label("Line?", -.2, -2.0, 28), label("Bar?", 4, -2.0, 28))
        self.play(FadeIn(tag), FadeIn(previews), FadeIn(names), run_time=.65)
        self.at("Line graph or bar graph", lead=.5)
        self.play(FadeIn(label("Predict: line or bar\nfor cross vs self?", 1.85, -2.85, 38)),
                  FadeOut(pairtag), run_time=.35)
        self.finish()


class S06PredictType(Scene):
    """A genuinely still five-second thinking pause; same frame, no countdown."""
    def construct(self):
        self.camera.background_color = BG
        prediction_layout(self)
        self.wait(5)


class S07RevealBar(SpokenScene):
    def construct(self):
        _, table, tag, line, bars, names, question = prediction_layout(self)
        self.at("A bar graph")
        self.play(bars.animate.set_opacity(1), names[1].animate.set_color(BLUE), run_time=.4)
        self.at("Pollination treatment")
        self.play(FadeOut(table), FadeOut(tag), FadeOut(question), FadeOut(names[1]), run_time=.4)
        graph = CornGraph(ticks=False, errors=False, title=False)
        # The accepted graph becomes the main action now; retain the rejected
        # alternative only in a separate, high-right inset above the self bar.
        inset_line = corn_preview(4.95, "line", bottom=1.03, width=2.15, height=1.10)
        self.play(ReplacementTransform(bars, VGroup(graph.axes, graph.bars, graph.names)),
                  Transform(line, inset_line),
                  Transform(names[0], label("Line?", 4.95, 2.49, 24)),
                  FadeIn(graph.xname), FadeIn(graph.yname), FadeIn(graph.source), run_time=.7)
        self.at("nothing in between")
        note = stamp("Discrete categories", 2.1, 2.48, BLUE, 30)
        self.play(FadeIn(note), run_time=.4)
        self.at("Joining them with a line")
        # The bad join stays in its small preview, clearly marked as the mistake.
        self.play(line.animate.set_color(RED).set_opacity(.9), run_time=.3)
        cross = Cross(line.marks, stroke_color=RED, stroke_width=5)
        warning = label("Invents intermediate\ntreatments", 1.35, 2.48, 28, RED)
        self.play(Create(cross), FadeOut(note), FadeIn(warning), run_time=.45)
        self.at("that never happened")
        self.play(FadeOut(line), FadeOut(names[0]), FadeOut(cross), FadeOut(warning), run_time=.45)
        self.finish()


class S08IdeaMid(SpokenScene):
    def construct(self):
        world(self, named=True)
        graph = CornGraph(ticks=False, bars=False, errors=False, title=False)
        self.add(graph.all)
        self.at("Here is the guiding idea")
        r = rail()
        self.play(FadeIn(r), run_time=.5)
        self.at("What sits on the x")
        idea = label("The x-axis\ndecides the graph", 2.0, .7, 38, BLUE)
        self.play(FadeIn(idea), run_time=.45)
        self.at("Every element built on top")
        check = label("Each element makes\nthe numbers checkable", 2.0, -1.1, 32)
        self.play(FadeIn(check), run_time=.45)
        self.finish()


class S09AxesUnits(SpokenScene):
    def construct(self):
        world(self, named=True)
        self.add(rail((0,)))
        graph = CornGraph(units=False, ticks=False, bars=False, errors=False, title=False)
        self.at("Start with the axes")
        self.play(Create(graph.p.xaxis), run_time=.5)
        self.at("Place the independent variable")
        self.play(FadeIn(graph.xname), FadeIn(graph.names), run_time=.4)
        self.at("the dependent variable", lead=.65)
        self.play(Create(graph.p.yaxis), run_time=.45)
        self.play(FadeIn(graph.yname), run_time=.3)
        self.at("Every measured axis")
        warn = stamp("Missing units!", 2.3, .6, RED, 36)
        self.play(FadeIn(warn), run_time=.4)
        self.at("its units", lead=.65)
        correct = label("Plant height (in)", -2.48, -.05, 28).rotate(PI/2)
        self.play(ReplacementTransform(graph.yname, correct), FadeOut(warn), run_time=.45)
        self.at("Without units")
        unit = stamp("Height measured in inches", 2.2, .45, size=30)
        self.play(FadeIn(unit), run_time=.4)
        self.finish()


class S10Ticks(SpokenScene):
    def construct(self):
        world(self, named=True)
        self.add(rail((0, 1)))
        graph = CornGraph(ticks=False, bars=False, errors=False, title=False)
        self.add(graph.all)
        self.at("Next")
        bad = VGroup()
        for i, v in enumerate((0, 5, 12, 20, 25)):
            q = graph.p.pt(0, i*25/4)
            bad.add(Line(q, q+LEFT*.12, color=RED),
                    label(str(v), q[0]-.36, q[1], 24, RED))
        warning = stamp("Uneven ticks distort", 2.4, 1.5, RED, 30)
        self.play(FadeIn(bad), FadeIn(warning), run_time=.45)
        self.at("Equal distance on the page")
        uniform = CornGraph(bars=False, errors=False, title=False).p.ticks
        self.play(ReplacementTransform(bad, uniform), FadeOut(warning), run_time=.7)
        steps = VGroup()
        for a in range(0, 25, 5):
            lo, hi = graph.p.pt(0, a), graph.p.pt(0, a+5)
            steps.add(Line(lo+RIGHT*.38, hi+RIGHT*.38, color=WHITE, stroke_width=4))
        equal = stamp("Equal spacing · equal steps", 2.4, .5, size=28)
        self.play(FadeIn(equal), run_time=.35)
        self.at("Uneven ticks warp")
        self.play(Indicate(uniform, color=WHITE, scale_factor=1.015), run_time=.5)
        self.at("Start height bars at zero")
        zero = stamp("Height bars start at 0", 2.4, -.8, BLUE, 30)
        self.play(FadeIn(zero), run_time=.4)
        self.at("mark any skipped range")
        self.play(FadeOut(equal), FadeOut(zero), run_time=.25)
        # Separate demonstration axis. It never cuts or alters the corn height axis.
        insetbg = RoundedRectangle(width=5.9, height=2.4, corner_radius=.14,
                                   stroke_color=GREY, fill_color=BG, fill_opacity=1).move_to([3.3, 1, 0])
        inset = VGroup(insetbg, label("Axis break", 3.3, 1.65, 28),
                       Line([1.0, .7, 0], [2.85, .7, 0], color=WHITE),
                       VMobject(color=WHITE).set_points_as_corners(
                           [[2.85, .7, 0], [3, .86, 0], [3.15, .54, 0], [3.3, .7, 0]]),
                       Line([3.3, .7, 0], [5.6, .7, 0], color=WHITE),
                       label("schematic", 3.3, .12, 22))
        self.play(FadeIn(inset), run_time=.45)
        self.at("Never force a line graph", lead=.65)
        self.play(FadeOut(inset), run_time=.25)
        pp = Plot((.5, 5.4, -1.25, 1.65), (0, 10), (0, 1.8), [(2, "2"), (10, "10")])
        line = pp.line(lambda t: .4+.15*(t-2), 2, 10)
        dots = VGroup(*[Dot(pp.pt(t, .4+.15*(t-2)), color=WHITE, radius=.07) for t in (2, 10)])
        insetbg = RoundedRectangle(width=6.6, height=4.70, corner_radius=.14,
                                   stroke_color=GREY, fill_color=BG, fill_opacity=1).move_to([2.95, .19, 0])
        lesson = VGroup(insetbg, pp.parts, line, dots, label("Time (min)", 3.0, -1.85, 24),
                        label("Oxygen (mL)", 3.0, 2.13, 24),
                        label("Start at measured point", 3.6, -1.0, 26),
                        label("computed", 5.3, 2.13, 22))
        self.play(FadeIn(lesson), run_time=.5)
        self.finish()


class S11BarsLegend(SpokenScene):
    def construct(self):
        world(self, named=True)
        self.add(rail((0, 1, 2, 3)))
        graph = CornGraph()
        self.add(graph.axes, graph.xname, graph.yname, graph.names)
        self.at("Now plot both means")
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in graph.bars], lag_ratio=.18),
                  run_time=.85)
        self.play(FadeIn(graph.numbers), FadeIn(graph.source), run_time=.35)
        self.at("Add error bars", lead=.6)
        self.play(Create(graph.errors), run_time=.6)
        self.at("define them in a legend", lead=.5)
        self.play(FadeIn(graph.legend), run_time=.5)
        self.at("Finish with a clear title", lead=.4)
        self.play(FadeIn(graph.title), run_time=.5)
        self.at("No reader should ever")
        self.play(Circumscribe(graph.legend, color=ORANGE, buff=.08), run_time=.45)
        self.finish()


class S12RangeDescribe(SpokenScene):
    def construct(self):
        world(self, named=True)
        r = rail(range(5))
        self.add(r)
        graph = CornGraph()
        self.add(graph.all)
        self.at("One final safeguard")
        # Temporarily replace the graph contents inside the same large canvas.
        self.play(FadeOut(graph.all), run_time=.35)
        p = Plot((-1.15, 5.8, -2.0, 1.8), (0, .8), (-25, 20),
                 [(0, "0.0"), (.2, "0.2"), (.4, "0.4"), (.6, "0.6")],
                 [(-20, "−20"), (0, "0"), (20, "20")])
        points = VGroup(*[Dot(p.pt(x, y), radius=.075, color=WHITE) for x, y in zip(POTATO_X, POTATO_Y)])
        fitline = p.line(lambda x: np.polyval(POTATO_FIT, x), 0, .6)
        measured = VGroup(p.parts, points, fitline,
                          label("Sucrose concentration (M)", 2.3, -2.7, 28, BLUE),
                          label("Mass change (%)", 2.1, 2.2, 28),
                          label("computed (simulated)", 2.2, -3.14, 22))
        self.play(FadeIn(measured), run_time=.55)
        self.at("Extending a line past the last point")
        extrap = p.line(lambda x: np.polyval(POTATO_FIT, x), .6, .8, RED, 4)
        warning = stamp("Extrapolation", 3.75, .95, RED, 30)
        self.play(Create(extrap), FadeIn(warning), run_time=.5)
        self.at("dash it and label")
        dashed = DashedLine(p.pt(.6, np.polyval(POTATO_FIT, .6)),
                            p.pt(.8, np.polyval(POTATO_FIT, .8)),
                            color=WHITE, stroke_width=4, dash_length=.13)
        pred = stamp("Prediction", 3.75, .95, size=30)
        self.play(ReplacementTransform(extrap, dashed), ReplacementTransform(warning, pred), run_time=.45)
        self.at("When describing a graph", lead=.9)
        self.play(FadeOut(measured), FadeOut(dashed), FadeOut(pred), run_time=.25)
        self.play(FadeIn(graph.all), run_time=.35)
        # Callouts occupy a dedicated strip, temporarily replacing the build rail.
        self.remove(r)
        self.at("state the trend")
        callout = label("Trend: cross taller", 1.85, 3.05, 32)
        self.play(FadeIn(callout), run_time=.3)
        self.at("quote values with units")
        gap_pct = (MEANS[0]-MEANS[1])/MEANS[1]*100
        vals = label(f"{fmt(MEANS[0])} vs {fmt(MEANS[1])} in (+{gap_pct:.1f}%)", 1.85, 3.05, 30)
        self.play(ReplacementTransform(callout, vals), run_time=.3)
        self.at("note uncertainty")
        unc = label("±2 SE overlap · Chapter 2", 1.85, 3.05, 30, ORANGE)
        self.play(ReplacementTransform(vals, unc), run_time=.3)
        self.finish()


class S13Ch1Idea(SpokenScene):
    def construct(self):
        world(self, named=True)
        backdrop = next(m for m in self.mobjects  # the canvas panel from world()
                        if isinstance(m, RoundedRectangle) and abs(m.width - 9.3) < .01)
        graph = CornGraph()
        r = rail(range(5))
        self.add(graph.all, r)
        self.at("So let the x")
        self.play(Indicate(graph.xname, color=BLUE, scale_factor=1.025), run_time=.45)
        self.at("then build every piece")
        self.play(r.animate.set_color(GREEN), run_time=.4)
        self.at("Clear units")
        self.play(Indicate(graph.yname, color=WHITE, scale_factor=1.02), run_time=.35)
        self.at("uniform ticks")
        self.play(Indicate(graph.p.ticks, color=WHITE, scale_factor=1.01), run_time=.35)
        self.at("accurate bars")
        self.play(Indicate(graph.numbers, scale_factor=1.02), run_time=.35)
        self.at("an honest legend")
        self.play(Circumscribe(graph.legend, color=ORANGE, buff=.08), run_time=.35)
        self.at("let any reader verify")
        # Full takeaway uses the bottom margin across the carried world.
        takeaway = label(TAKEAWAY, 0, -3.58, 28)
        # The faint panel outline would cut the line's letters, so it fades as the line appears.
        self.play(FadeIn(takeaway), backdrop.animate.set_stroke(opacity=0), run_time=.4)
        self.at("Next comes the puzzle")
        self.play(Indicate(graph.errors, color=ORANGE, scale_factor=1.06), run_time=.8)
        self.finish()


class S14End(EndCard):
    LINE = TAKEAWAY
