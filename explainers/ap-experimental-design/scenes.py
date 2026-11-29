"""Chapter 1: A Fair Comparison.

The bench and analysis area retain their coordinates throughout. Seedlings and
equipment are schematic; only the evidence plot uses measured coordinates.
The sixteen observations below are the simulated teaching table in CHAPTERS.md.
"""
from bp_style import *
from decimal import Decimal, ROUND_HALF_EVEN

ORANGE = "#F29E4C"
LEVELS = (0, 25, 50, 100)
DATA = np.array(((27.4, 30.6, 31.9, 28.7),
                 (26.4, 27.0, 18.0, 26.5),
                 (21.7, 24.0, 22.2, 18.6),
                 (12.5, 11.0, 11.9, 15.9)))
MEANS = DATA.mean(axis=1)
# Decimal rounding reproduces the chapter table's displayed precision, including
# 29.65 -> 29.6, without letting binary floating-point noise choose the last digit.
MEAN_LABELS = tuple(str((sum(Decimal(str(v)) for v in row) / len(row)).quantize(
    Decimal("0.1"), rounding=ROUND_HALF_EVEN)) for row in DATA)
XS = (-5.18, -3.83, -2.48, -1.13)
YS = (2.2, .7, -.8, -2.3)
CX = 3.48


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=30, width=None):
    t = label(s, x, y, size, color)
    box = RoundedRectangle(width=width or t.width + .45,
                           height=t.height + .4, corner_radius=.15,
                           stroke_color=color, stroke_width=2,
                           fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(box, t)


def card_border():
    return RoundedRectangle(width=6.05, height=5.6, corner_radius=.22,
                            color=TEXT, stroke_width=1.5,
                            fill_opacity=0).move_to([CX, 0, 0])


def dish(row=0, col=0, scale=1):
    """Ten countable seeds, each with a schematic white root, in one dish."""
    rim = Circle(radius=.52, color=WHITE, stroke_width=2.2)
    water = Circle(radius=.46, stroke_width=0, fill_color=BLUE,
                   fill_opacity=(0, .06, .11, .18)[row])
    inner = Circle(radius=.46, color=WHITE, stroke_width=.6, stroke_opacity=.3)
    seeds, roots = VGroup(), VGroup()
    for k in range(10):
        x = (k % 5 - 2) * .155
        y = .23 - (k // 5) * .28
        length = (.205, .175, .145, .095)[row] * (1 + .1 * np.sin(k + col))
        seed = Ellipse(width=.065, height=.046, color=WHITE,
                       fill_color=WHITE, fill_opacity=1, stroke_width=0)
        seed.move_to([x, y, 0])
        root = CubicBezier([x, y-.02, 0], [x-.025, y-.07, 0],
                           [x+.04, y-length*.75, 0], [x+.015, y-length, 0],
                           color=WHITE, stroke_width=1.6)
        seeds.add(seed)
        roots.add(root)
    g = VGroup(water, rim, inner, roots, seeds).scale(scale)
    g.roots, g.seeds, g.rim = roots, seeds, rim
    return g


class Bench:
    def __init__(self, tags=False, focus=False, title="Radish seedlings"):
        self.rows, self.roots = VGroup(), VGroup()
        for r, y in enumerate(YS):
            row = VGroup()
            for c, x in enumerate(XS):
                d = dish(r, c, 1.15 if focus and r == 0 else 1).move_to([x, y, 0])
                row.add(d)
                self.roots.add(d.roots)
            self.rows.add(row)
        self.title = label(title, -3.5, 3.32, 30)
        self.schematic = label("schematic", -3.45, -3.36, 28)
        self.tags = VGroup(*[label(f"{v}\nmM", -6.32, y, 28,
                                  TEAL if r == 0 else BLUE)
                             for r, (v, y) in enumerate(zip(LEVELS, YS))])
        self.all = VGroup(self.rows, self.title, self.schematic)
        if tags:
            self.all.add(self.tags)

    def live(self):
        # Small continuous root sway preserves the sentence holds. No data change.
        self.roots.clock = 0
        def sway(m, dt):
            before = .009 * np.sin(m.clock * .85)
            m.clock += dt
            m.shift(RIGHT * (.009 * np.sin(m.clock * .85) - before))
            for roots in m:
                roots.stretch(1 + .0012*dt, 1, about_point=roots.get_top())
        self.roots.add_updater(sway)
        return self.roots


def world(scene, tags=True, focus=False, title="Radish seedlings"):
    b = Bench(tags=tags, focus=focus, title=title)
    divider = Line([.12, -3.05, 0], [.12, 3.05, 0], color=TEXT,
                   stroke_width=1, stroke_opacity=.22)
    scene.add(b.all, divider, b.live())
    return b


def row_frame(row, color=TEAL, focus=False):
    return RoundedRectangle(width=5.48 if focus else 5.3,
                            height=1.34 if focus else 1.22,
                            corner_radius=.18, color=color, stroke_width=3,
                            fill_opacity=0).move_to([-3.155, YS[row], 0])


def pour(row, color=BLUE):
    """Four streams treat four whole dishes; no stream targets a seed."""
    g = VGroup()
    for x in XS:
        stream = Line([x, YS[row]+.68, 0], [x, YS[row]+.18, 0],
                      color=color, stroke_width=5)
        drop = Circle(.055, color=color, fill_color=color, fill_opacity=1)
        drop.move_to([x, YS[row]+.72, 0])
        g.add(VGroup(stream, drop))
    return g


def variables(compact=False):
    if compact:
        return VGroup(label("IV: NaCl concentration", CX, 2.65, 28, BLUE),
                      label("DV: mean root length (mm)", CX, 2.08, 28, ORANGE))
    return VGroup(stamp("IV: NaCl\nconcentration", CX, 1.45, BLUE, 32, 5.6),
                  stamp("DV: mean root\nlength (mm)", CX, -.7, ORANGE, 32, 5.6),
                  label("after 3 days", CX, -2.25, 30))


def constant_icon(kind, y):
    """Small schematic equipment drawings inside the matching-constant badge."""
    if kind == 0:
        outline = RoundedRectangle(width=.34, height=.45, corner_radius=.035,
                                   color=TEAL, stroke_width=2)
        seam = Line([-.17, .13, 0], [.17, .13, 0], color=TEAL, stroke_width=2)
        seeds = VGroup(*[Dot([x, z, 0], radius=.025, color=WHITE)
                         for x, z in ((-.07, .02), (.06, -.02), (0, -.1))])
        g = VGroup(outline, seam, seeds)
    elif kind == 1:
        paper = Rectangle(width=.34, height=.4, color=TEAL, stroke_width=2)
        rules = VGroup(*[Line([-.1, z, 0], [.1, z, 0], color=TEAL, stroke_width=1)
                         for z in (-.08, .02, .12)])
        g = VGroup(paper, rules)
    else:
        lamp = VGroup(Arc(radius=.18, start_angle=0, angle=PI, color=TEAL, stroke_width=2),
                      Line([0, 0, 0], [0, -.22, 0], color=TEAL, stroke_width=2),
                      Line([-.13, -.22, 0], [.13, -.22, 0], color=TEAL, stroke_width=2))
        bulb = Circle(.065, color=TEAL, stroke_width=2).move_to([.37, -.17, 0])
        stem = Line([.37, -.12, 0], [.37, .18, 0], color=TEAL, stroke_width=3)
        g = VGroup(lamp, bulb, stem)
    return g.move_to([1.15, y, 0])


def null_card(parked=False, blank=False):
    border = RoundedRectangle(width=5.9, height=2.65, corner_radius=.18,
                              color=GOLD, stroke_width=2.5,
                              fill_color=BG, fill_opacity=1).move_to([CX, .85, 0])
    title = label("Null hypothesis", CX, 1.7, 30, GOLD)
    claim = label("NaCl has no effect", CX, .98, 32)
    gap = label("any gap = chance", CX, .1, 30)
    g = VGroup(border) if blank else VGroup(border, title, claim, gap)
    if parked:
        # Rebuild, rather than shrinking text below the house minimum.
        g = stamp("Null: NaCl has no effect", CX, 2.72, GOLD, 28, 5.9)
    return g


def prediction_card():
    border = RoundedRectangle(width=6.05, height=5.6, corner_radius=.2,
                              color=GOLD, stroke_width=2.5,
                              fill_color=BG, fill_opacity=1).move_to([CX, 0, 0])
    return VGroup(border,
                  label("Predict", CX, 2.12, 34, GOLD),
                  label("10 seeds in each\nof 4 dishes", CX, 1.05, 34),
                  label("How many\nreplicates (n)?", CX, -.55, 34),
                  label("40 or 4?", CX, -2.05, 38, GOLD))


class Evidence:
    """Affine axes and jittered dish dots, computed exclusively from DATA."""
    def __init__(self):
        self.x0, self.x1, self.y0, self.y1 = 1.45, 6.0, -2.05, 1.85
        self.caption = label("computed from simulated\nteaching data", CX, 3.2, 28)
        self.axes = VGroup(Line([.93, self.y0, 0], [6.4, self.y0, 0], color=WHITE, stroke_width=1.7),
                           Line([.93, self.y0, 0], [.93, self.y1, 0], color=WHITE, stroke_width=1.7),
                           label("mean root length (mm)", CX, 2.43, 28, ORANGE),
                           label("NaCl (mM)", CX, -2.97, 28, BLUE))
        for y in (0, 10, 20, 30, 35):
            p = self.pt(0, y)
            self.axes.add(Line([.86, p[1], 0], [.93, p[1], 0], color=WHITE),
                          label(str(y), .55, p[1], 22))
        for x in LEVELS:
            p = self.pt(x, 0)
            self.axes.add(Line(p, p+DOWN*.08, color=WHITE),
                          label(str(x), p[0], -2.42, 28, BLUE))
        self.dots, self.lines, self.means, self.values = VGroup(), VGroup(), VGroup(), VGroup()
        self.points = []
        jitter = (-.21, -.07, .07, .21)
        for r, (x, values, mean) in enumerate(zip(LEVELS, DATA, MEANS)):
            row = VGroup()
            for j, value in enumerate(values):
                p = self.pt(x, value) + RIGHT*jitter[j]
                row.add(Dot(p, radius=.061, color=WHITE).set_z_index(3))
                self.points.append(p)
            self.dots.add(row)
            p = self.pt(x, mean)
            self.means.add(Line(p+LEFT*.28, p+RIGHT*.28, color=ORANGE,
                                stroke_width=5).set_z_index(2))
            self.values.add(label(MEAN_LABELS[r], p[0], p[1]+.58, 28, ORANGE))
            if r:
                self.lines.add(Line(self.pt(LEVELS[r-1], MEANS[r-1]), p,
                                    color=ORANGE, stroke_width=2.5))
        self.support = label("supports, does not prove", CX, -3.5, 28)
        self.all = VGroup(self.caption, self.axes, self.lines, self.dots,
                          self.means, self.values, self.support)

    def pt(self, x, y):
        return np.array([self.x0+(self.x1-self.x0)*x/100,
                         self.y0+(self.y1-self.y0)*y/35, 0])


class S00Title(TitleCard):
    TITLE = "A Fair Comparison"
    LESSON = "Designing and Reading an Experiment"

    def construct(self):
        world(self, tags=False)
        title = T(self.TITLE, size=46, font=TITLE_FONT).move_to([CX, .5, 0])
        lesson = label("Designing and Reading\nan Experiment", CX, 1.7, 28)
        rule = Line([CX-1.15, -.45, 0], [CX+1.15, -.45, 0], color=GOLD, stroke_width=4)
        self.play(FadeIn(lesson), FadeIn(title), GrowFromCenter(rule), run_time=.5)
        self.wait(.9)
        self.play(FadeOut(VGroup(lesson, title, rule)), run_time=.45)


class S01Question(SpokenScene):
    def construct(self):
        world(self, tags=False)
        border = card_border()
        question = label("Does salty water\nslow seedlings?", CX, .6, 40)
        self.add(border, question)
        self.at("Does salty water")
        self.at("How would you know")
        q = label("?", CX, -1.25, 54, GOLD)
        self.play(FadeIn(q), run_time=.35)
        self.play(Indicate(q, color=GOLD, scale_factor=1.12), run_time=.65)
        self.at("A hunch beside")
        self.finish()


class S02Testable(SpokenScene):
    def construct(self):
        world(self, tags=False)
        old = label("Is salt bad\nfor plants?", CX, .9, 38)
        self.add(card_border(), old)
        self.at("Asking whether salt")
        self.at("too vague")
        cross = Line(old.get_corner(UL)+DOWN*.12, old.get_corner(DR)+UP*.12,
                     color=TEXT, stroke_width=2, stroke_opacity=.65)
        cross.layout_ok = {"covered", "near"}  # Deliberate strike-through.
        self.play(Create(cross), run_time=.45)
        self.at("Which salt")
        first = VGroup(T("Does", 32), T("NaCl", 32, BLUE), T("change", 32)).arrange(RIGHT, buff=.16)
        first.move_to([CX, 1.65, 0])
        concrete = VGroup(first,
                          label("radish root length", CX, .95, 32, ORANGE),
                          label("after 3 days?", CX, .25, 32))
        self.play(FadeOut(old), FadeOut(cross), run_time=.25)
        self.play(FadeIn(concrete), run_time=.55)
        self.at("one factor to change")
        self.play(FadeIn(stamp("one factor changed", CX, -.95, BLUE, 30)), run_time=.4)
        self.at("one measurable outcome")
        self.play(FadeIn(stamp("one measured\noutcome (mm)", CX, -2.05, ORANGE, 30)), run_time=.4)
        self.at("concrete units")
        self.finish()


class S03IvDv(SpokenScene):
    def construct(self):
        b = world(self, tags=False)
        self.at("That locks in")
        drops = VGroup(*[pour(r, TEAL if r == 0 else BLUE) for r in range(4)])
        self.play(LaggedStart(*[Create(p) for p in drops], lag_ratio=.12), run_time=1.0)
        self.play(FadeOut(drops), FadeIn(b.tags), run_time=.4)
        self.at("The independent variable")
        v = variables()
        self.play(FadeIn(v[0]), run_time=.45)
        self.at("salt concentration")
        self.play(Indicate(b.tags, color=BLUE, scale_factor=1.03), run_time=.65)
        # Measurement appears before the dependent variable is named.
        self.play(*[d.roots.animate.stretch(1.13, 1, about_point=d.seeds.get_top())
                    for row in b.rows for d in row], run_time=.75)
        ruler = VGroup(Line([-5.6, 2.18, 0], [-5.6, 2.44, 0], color=ORANGE, stroke_width=4),
                       *[Line([-5.64, y, 0], [-5.55, y, 0], color=ORANGE, stroke_width=2)
                         for y in np.linspace(2.18, 2.44, 5)])
        self.play(Create(ruler), run_time=.5)
        self.at("The dependent variable")
        self.play(FadeIn(v[1]), run_time=.45)
        self.at("after three days")
        self.play(FadeIn(v[2]), run_time=.35)
        self.finish()


class S04Constants(SpokenScene):
    def construct(self):
        b = world(self)
        self.add(variables(compact=True))
        badges = VGroup(*[stamp(s, CX, y, TEAL, 28, 5.6) for s, y in zip(
            ("same seed packet", "same paper and volume", "same light and temp", "assigned at random"),
            (1.1, 0, -1.1, -2.2))])
        for k, badge in enumerate(badges[:3]):
            badge[1].shift(RIGHT*.27)
            badge.add(constant_icon(k, (1.1, 0, -1.1)[k]))
        self.at("To keep the comparison fair")
        self.play(FadeIn(badges[0]), run_time=.45)
        self.at("hold everything else constant")
        self.play(LaggedStart(FadeIn(badges[1]), FadeIn(badges[2]), lag_ratio=.25), run_time=.8)
        self.at("Every dish uses")
        self.at("Seeds go into dishes")
        # Seed destinations are shuffled with a fixed seed: random assignment,
        # not an animation of sorting seedlings by root length.
        rng = np.random.default_rng(191)
        targets = [s.get_center().copy() for row in b.rows for d in row for s in d.seeds]
        order = rng.permutation(len(targets))
        incoming = VGroup(*[Dot([rng.uniform(-5.5, -1.0), 2.95, 0], radius=.027, color=WHITE)
                             for _ in targets])
        contents = [g for row in b.rows for d in row for g in (d.seeds, d.roots)]
        for g in contents:
            g.save_state()
            g.set_opacity(0)
        self.add(incoming)
        self.play(LaggedStart(*[s.animate.move_to(targets[j]) for s, j in zip(incoming, order)],
                              lag_ratio=.002), run_time=.8)
        self.remove(incoming)
        for g in contents:
            g.restore()
        self.at("at random")
        self.play(FadeIn(badges[3]), run_time=.4)
        self.finish()


class S05Control(SpokenScene):
    def construct(self):
        b = world(self)
        self.at("The top row")
        frame, drops = row_frame(0), pour(0, TEAL)
        for row in b.rows[1:]:
            row.save_state()
        self.play(Create(frame), Create(drops), run_time=.7)
        self.play(FadeOut(drops), *[row.animate.fade(.5) for row in b.rows[1:]], run_time=.4)
        self.at("That is the control group")
        self.play(FadeIn(stamp("control: 0 mM\nplain water", CX, 1.15, TEAL, 32, 5.7)), run_time=.45)
        self.at("It matches every step")
        self.play(*[row.animate.restore() for row in b.rows[1:]], run_time=.45)
        self.at("That rules out")
        self.play(FadeIn(stamp("rules out: lab setup", CX, -1.1, TEAL, 28, 5.7)), run_time=.45)
        self.finish()


class S06Idea(SpokenScene):
    def construct(self):
        b = world(self)
        self.at("Here is the guiding idea")
        banner = label("A fair experiment", CX, 2.5, 36)
        self.play(FadeIn(banner), run_time=.45)
        badges = VGroup(*[stamp(s, CX, y, color, 30, 5.8) for s, y, color in (
            ("change one factor", 1.35, BLUE),
            ("match everything else", .25, TEAL),
            ("count separate repeats", -.85, GOLD),
            ("predict beforehand", -1.95, GOLD))])
        self.at("changes one factor")
        self.play(FadeIn(badges[0]), Indicate(b.tags, color=BLUE, scale_factor=1.02), run_time=.6)
        self.at("matches everything else")
        matching = VGroup(*[row_frame(r, TEAL) for r in range(4)])
        self.play(FadeIn(badges[1]), ShowPassingFlash(matching, time_width=.6), run_time=.6)
        self.at("measures separate repeats")
        repeats = VGroup(*[Circle(.59, color=GOLD, stroke_width=3).move_to([x, YS[0], 0]) for x in XS])
        self.play(FadeIn(badges[2]), ShowPassingFlash(repeats, time_width=.6), run_time=.6)
        self.at("predicts beforehand")
        self.play(FadeIn(badges[3]), run_time=.4)
        self.at("before looking")
        cover = RoundedRectangle(width=5.4, height=5.7, corner_radius=.18,
                                 stroke_width=0, fill_color=BG, fill_opacity=.94).move_to([-3.15, -.05, 0])
        blank = null_card(blank=True)
        self.play(FadeOut(banner), FadeOut(badges), FadeIn(cover), run_time=.3)
        self.play(FadeIn(blank), run_time=.25)
        self.at("write down the null hypothesis")
        self.play(FadeOut(cover), run_time=.55)
        self.finish()


class S07Null(SpokenScene):
    def construct(self):
        world(self)
        c = null_card()
        self.add(c[0], c[2])
        self.at("The null hypothesis")
        self.play(FadeIn(c[1]), run_time=.4)
        self.at("Any gap between groups")
        self.play(FadeIn(c[3]), run_time=.45)
        self.at("Your research prediction")
        contrast = label("research prediction:\nexpects an effect", CX, -1.55, 28)
        self.play(FadeIn(contrast), run_time=.45)
        self.at("while the null")
        parked = null_card(parked=True)
        self.play(FadeOut(contrast), FadeOut(c[1]), FadeOut(c[3]), run_time=.2)
        self.play(ReplacementTransform(c[0], parked[0]),
                  ReplacementTransform(c[2], parked[1]), run_time=.4)
        self.finish()


class S08Question(SpokenScene):
    def construct(self):
        b = world(self)
        parked = null_card(parked=True)
        self.add(parked)
        self.at("Because real dishes vary")
        self.play(Indicate(b.rows[0], color=WHITE, scale_factor=1.025), run_time=.6)
        self.at("Each salt level uses four dishes")
        focus = Bench(tags=True, focus=True)
        self.play(*[Transform(d, t) for d, t in zip(b.rows[0], focus.rows[0])],
                  run_time=.75)
        self.at("with ten seeds")
        # The parked null stays until the card replaces it: no blank panel while speaking.
        q = prediction_card()
        self.play(FadeOut(parked), FadeIn(q), run_time=.6)
        self.at("Ten seeds in each of four dishes")
        self.at("How many replicates")
        self.finish()


class S09Predict(Scene):
    def construct(self):
        self.camera.background_color = BG
        world(self, focus=True)
        self.add(prediction_card())
        # Deliberate five-second thinking pause; no countdown or new information.
        self.wait(5)


class S10Reveal(SpokenScene):
    def construct(self):
        b = world(self, focus=True)
        self.remove(b.title)
        q = prediction_card()
        self.add(q)
        rings = VGroup(*[Circle(radius=.65, color=GOLD, stroke_width=3.5).move_to([x, YS[0], 0])
                         for x in XS])
        numbers = VGroup(*[label(str(i+1), x, 3.28, 28, GOLD) for i, x in enumerate(XS)])
        self.at("4")
        self.play(Create(rings), FadeIn(numbers), run_time=.65)
        wrong = Line(q[4].get_left()+LEFT*.06, q[4].get_left()+RIGHT*(q[4].width*.34),
                     color=GOLD, stroke_width=2)
        wrong.layout_ok = "covered"
        self.play(Create(wrong), run_time=.3)
        self.at("The sample size")
        answer = stamp("n = 4 dishes\nper level", CX, .8, GOLD, 36, 5.8)
        self.play(FadeOut(q), FadeOut(wrong), run_time=.3)
        self.play(FadeIn(answer), run_time=.3)
        self.at("written N")
        self.at("Salt solution is poured")
        drops = pour(0, BLUE)
        self.play(LaggedStart(*[Create(g) for g in drops], lag_ratio=.2), run_time=1.0)
        self.play(FadeOut(drops), run_time=.3)
        self.at("Ten seeds in one dish")
        shared = label("10 seeds share 1 pour", CX, -1.25, 28)
        self.play(FadeIn(shared), b.rows[0][0].animate.scale(1.05), run_time=.6)
        self.at("Adding seeds refines")
        self.play(FadeIn(label("refines the dish mean", CX, -2.25, 28, ORANGE)), run_time=.45)
        self.at("without adding independent tests")
        self.play(Indicate(answer, color=GOLD, scale_factor=1.025), run_time=.6)
        self.finish()


class S11Data(SpokenScene):
    def construct(self):
        world(self, title="n = 4 dishes per level").title.set_color(GOLD)
        e = Evidence()
        self.add(e.caption, e.axes)
        self.at("Now reveal")
        self.play(LaggedStart(*[FadeIn(d) for row in e.dots for d in row], lag_ratio=.06), run_time=1.4)
        self.at("Mean root length drops")
        self.play(Create(e.lines), Create(e.means), run_time=.65)
        self.play(FadeIn(e.values), run_time=.45)
        self.at("supporting the research prediction")
        self.play(FadeIn(e.support), run_time=.45)
        self.at("Look inside each row")
        self.play(Indicate(e.dots, color=WHITE, scale_factor=1.025), run_time=.65)
        self.at("Even plain water dishes")
        lo, hi = min(DATA[0]), max(DATA[0])
        x = 1.05
        yl, yh = e.pt(0, lo)[1], e.pt(0, hi)[1]
        bracket = VGroup(Line([x, yl, 0], [x, yh, 0], color=WHITE, stroke_width=3),
                         Line([x, yl, 0], [x+.12, yl, 0], color=WHITE, stroke_width=3),
                         Line([x, yh, 0], [x+.12, yh, 0], color=WHITE, stroke_width=3))
        self.play(Create(bracket), run_time=.55)
        self.at("just as the null anticipates")
        self.finish()


class S12Outlier(SpokenScene):
    def construct(self):
        b = world(self, title="n = 4 dishes per level")
        b.title.set_color(GOLD)
        e = Evidence()
        self.add(e.all)
        p = e.points[6]  # Dish 3 at 25 mM, exactly 18.0 mm.
        ring = Circle(.16, color=RED, stroke_width=3).move_to(p)
        match = Circle(.6, color=RED, stroke_width=3).move_to(b.rows[1][2])
        link = VMobject(color=RED, stroke_width=1.8).set_points_as_corners([
            b.rows[1][2].get_top()+UP*.1, [-.15, 1.4, 0], p+LEFT*.17])
        self.at("At the low salt level")
        self.play(Create(ring), Create(match), Create(link), run_time=.7)
        detail = label("Dish 3 · 25 mM\n18.0 mm", 4.65, -1.4, 28, RED)
        leader = Line(p+RIGHT*.17, [3.4, -.8, 0], color=RED, stroke_width=2)
        self.play(FadeIn(detail), Create(leader), run_time=.45)
        self.at("Never delete an unexplained outlier")
        warning = label("unexplained outlier: do not delete", 3.3, -3.5, 28, RED)
        self.play(FadeOut(e.support), run_time=.2)
        self.play(FadeIn(warning), run_time=.2)
        self.at("Add more independent dishes")
        more = VGroup(*[Circle(.24, color=GOLD, stroke_width=2,
                              stroke_opacity=.75).move_to([-.28, y, 0]) for y in (1.06, .34)])
        note = label("+ more independent dishes", CX, -3.5, 28, GOLD)
        self.play(Create(more), FadeOut(warning), run_time=.25)
        self.play(FadeIn(note), run_time=.25)
        self.at("And if two explanations")
        self.play(FadeOut(detail), FadeOut(leader), FadeOut(link), FadeOut(more), run_time=.45)
        self.at("design the next fair test")
        question = label("damage or reversible?", CX, -3.5, 28)
        self.play(FadeOut(note), run_time=.15)
        # The data plot dims so the proposed test is not read as a data annotation.
        plot = VGroup(e.axes, e.lines, e.dots, e.means, e.values, ring)
        nxt = stamp("next test: 100 mM seedlings\nmoved to plain water", 3.68, -1.42, TEAL, 28, 5.4)
        self.play(FadeIn(question), plot.animate.fade(.7), FadeIn(nxt), run_time=.3)
        carried = b.rows[3][3].copy().clear_updaters().set_z_index(5)
        # Move a short-root seedling dish out beside the plain-water row (the
        # control dishes stay in place). Its root does not lengthen: this is a
        # proposed test, with no result yet.
        target = carried.copy().scale(.42).move_to([-.28, YS[0], 0])
        target[1].set_color(TEAL)
        path = CubicBezier(carried.get_center(), [-.28, -1.4, 0],
                           [-.28, 1.0, 0], target.get_center())
        arrow = Arrow([-.28, -1.75, 0], [-.28, 1.62, 0], buff=0, color=TEAL,
                      stroke_width=2, max_tip_length_to_length_ratio=.06)
        start = carried.copy()

        def travel(m, a):
            m.become(start.copy().scale(1 - .58*a).move_to(path.point_from_proportion(a)))
        self.add(carried)
        self.play(UpdateFromAlphaFunc(carried, travel), Create(arrow), run_time=.8)
        self.play(Transform(carried, target), run_time=.25)
        self.finish()


class S13Recap(SpokenScene):
    def construct(self):
        b = world(self, title="schematic")
        self.remove(b.schematic)
        e = Evidence()
        self.add(e.caption, e.axes, e.lines, e.dots, e.means, e.values)
        # A single reserved badge position lets each instruction land while
        # keeping both the full bench and the full evidence plot readable.
        badges = VGroup(*[stamp(s, -3.45, -3.35, c, 28, 5.8) for s, c in (
            ("one factor changed", BLUE),
            ("everything else matched", TEAL),
            ("predict beforehand", GOLD),
            ("n = 4 treated dishes", GOLD))])
        self.at("So keep the fair test habit")
        self.at("Change one factor")
        self.play(FadeIn(badges[0]), run_time=.4)
        self.at("match every other step")
        self.play(FadeOut(badges[0]), run_time=.2)
        self.play(FadeIn(badges[1]), run_time=.3)
        self.at("Write predictions before looking")
        self.play(FadeOut(badges[1]), run_time=.2)
        self.play(FadeIn(badges[2]), run_time=.3)
        self.at("count the separate units")
        self.play(FadeOut(badges[2]), run_time=.2)
        self.play(FadeIn(badges[3]), run_time=.3)
        self.finish()


class S14End(EndCard):
    LINE = "Change one thing, match everything else, count the units you treated."

    def construct(self):
        # The exact twelve-word takeaway wraps instead of shrinking to tiny type.
        hexm = hex_mascot(1.5).move_to([0, 1.65, 0])
        line = T("Change one thing, match everything else,\ncount the units you treated.",
                 size=38, font=TITLE_FONT).move_to([0, -.25, 0])
        sub = label(SITE_HOST, 0, -1.8, 28, TEAL)
        self.play(FadeIn(hexm), FadeIn(line), run_time=.65)
        self.play(FadeIn(sub), run_time=.35)
        shoulder = hexm.arm.get_start()
        self.play(Rotate(hexm.arm, angle=-.55, about_point=shoulder),
                  rate_func=there_and_back, run_time=.6)
        self.wait(max(0, self.narration_s-self.elapsed()))
