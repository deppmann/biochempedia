"""Two Ways to Slow an Enzyme: a carried chamber and data-derived plots.

Colour map: ../CHAPTERS.md. Plot's affine transform is reused from the
ap-chi-square reference. The saturation curves interpolate the exact Virtual
Lab table with monotone PCHIP, rather than fitting a different set of values.
Recovery and decay are explicitly schematic, computed functions, not historical
measurements. The continuous ribbon is a protein cartoon, not a structure.
"""
from bp_style import *
from scipy.interpolate import PchipInterpolator

ORANGE = "#F29E4C"
PURPLE = "#A78BFA"
WHITE = "#FFFFFF"
BLUE = "#3B82F6"
S = np.array([0, .5, 1, 2, 5, 10, 20])
RATES = {
    "base": np.array([0, .33, .50, .67, .84, .90, .95]),
    "p": np.array([0, .20, .33, .50, .74, .85, .90]),
    "q": np.array([0, .17, .25, .33, .42, .46, .47]),
}
COLORS = {"base": WHITE, "p": ORANGE, "q": PURPLE}
CX = -4.6


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, max(26, size), color) if mono else T(s, max(26, size), color)).move_to([x, y, 0])


def heading(s, color=TEXT):
    return label(s, 0, 3.52, 34, color)


class Plot:
    """Reference helper: an explicit data-to-scene transformation."""
    def __init__(self, box, xr, yr, xticks=(), yticks=()):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr
        self.parts = VGroup(
            Line(self.pt(xr[0], yr[0]), self.pt(xr[1], yr[0]), color=TEXT, stroke_width=2),
            Line(self.pt(xr[0], yr[0]), self.pt(xr[0], yr[1]), color=TEXT, stroke_width=2))
        for v, s in xticks:
            p = self.pt(v, yr[0])
            self.parts.add(Line(p, p + DOWN * .1, color=TEXT),
                           T(s, 26).next_to(p, DOWN, buff=.16))
        for v, s in yticks:
            p = self.pt(xr[0], v)
            self.parts.add(Line(p, p + LEFT * .1, color=TEXT),
                           T(s, 26).next_to(p, LEFT, buff=.16))

    def pt(self, x, y):
        return np.array([self.x0 + (x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0 + (y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0), 0.])

    def curve(self, fn, start, stop, color, width=4):
        return VMobject(color=color, stroke_width=width).set_points_as_corners(
            [self.pt(float(x), float(fn(x))) for x in np.linspace(start, stop, 220)])


class RatePlot:
    def __init__(self):
        self.p = Plot((-1.25, 6.05, -2.35, 2.65), (0, 20), (0, 1.05),
                      [(0, "0"), (10, "10"), (20, "20")],
                      [(0, "0"), (.5, "0.5"), (1, "1.0")])
        title = label("initial rate (relative units)", 0, 2.98, 26)
        title.align_to(self.p.parts[1], LEFT)
        self.axes = VGroup(self.p.parts, title,
                           label("substrate (relative units)", 2.4, -3.04, 26),
                           label("computed • simulated data", 2.4, -3.53, 26))

    def line(self, kind="base", stop=20, start=0):
        return self.p.curve(PchipInterpolator(S, RATES[kind]), start, stop, COLORS[kind])

    def dots(self, kind, stop=20, start=0):
        return VGroup(*[Dot(self.p.pt(x, y), radius=.055, color=COLORS[kind])
                        for x, y in zip(S[1:], RATES[kind][1:]) if start < x <= stop])

    def legend(self, kind, stop=20):
        text = {"base": "No inhibitor", "p": "Inhibitor P", "q": "Inhibitor Q"}[kind]
        end = self.p.pt(stop, float(PchipInterpolator(S, RATES[kind])(stop)))
        t = label(text, 0, 0, 26, COLORS[kind])
        if stop < 20:
            t.next_to(end, RIGHT, buff=.22).shift(DOWN*.18)
        else:
            t.next_to(end, LEFT, buff=.18).shift(UP*.32 if kind == "base" else DOWN*.35)
        return t


def callout(text, x, y, target, color=TEXT, size=26, edge=DOWN):
    t = label(text, x, y, size, color)
    start = t.get_edge_center(edge)
    line = Line(start + edge*.08, np.array([*target, 0]), color=color, stroke_width=1.8)
    return VGroup(line, t)


def route(*points):
    return VMobject().set_points_as_corners([np.array([*p,0.]) if len(p)==2 else np.array(p) for p in points])


def pair_exit(p):
    return route(p.get_center(), (CX-.25,2.28), (CX+1.43,2.28), (CX+1.43,1.02))


# Avoid renderer bookkeeping files beside the final, immutable narration files.
_BaseSpokenScene = SpokenScene
class SpokenScene(_BaseSpokenScene):
    def at(self, phrase, lead=.2, nth=0):
        rest = self.t_of(phrase, nth) - lead - self.elapsed()
        if rest > .02:
            self.wait(rest)


def protein(x=CX, y=.1, scale=1, bent=False):
    """One labelled block with a top cleft and a separate side pocket."""
    notch = .13 if bent else .34
    pts = [(-1.0, -1.05), (1.0, -1.05), (1.0, -.45), (.58, -.45),
           (.58, .05), (1.0, .05), (1.0, 1.05), (notch, 1.05),
           (notch, .51), (-notch, .51), (-notch, 1.05), (-1, 1.05)]
    block = Polygon(*[[x+scale*a, y+scale*b, 0] for a, b in pts],
                    stroke_color=TEAL, stroke_width=4, fill_color=TEAL, fill_opacity=.23)
    return block


def piece(color=WHITE, pos=(CX, 1.95), plus=False):
    shape = RoundedRectangle(width=.36, height=.34, corner_radius=.10,
                             stroke_width=2, stroke_color=color, fill_color=color,
                             fill_opacity=.95).move_to([*pos, 0])
    if plus:
        return VGroup(shape, label("+", pos[0], pos[1], 26, BG))
    return shape


def blocker(kind="p", pos=None):
    if pos is None:
        pos = (CX, .90) if kind == "p" else (CX+.80, -.10)
    if kind == "p":
        return piece(ORANGE, pos)
    return Circle(radius=.18, stroke_color=PURPLE, fill_color=PURPLE,
                  fill_opacity=1, stroke_width=2).move_to([*pos, 0])


def substrate_bank(n=6, color=WHITE):
    positions = [(CX-1.20, 2.14), (CX-.44, 2.35), (CX+.45, 2.17),
                 (CX+1.18, 1.85), (CX-1.45, .45), (CX+1.45, -.90)]
    return VGroup(*[piece(color, p) for p in positions[:n]])


def meter(level=.95, x=CX, y=-2.05, width=2.55, text="rate"):
    outline = RoundedRectangle(width=width, height=.23, corner_radius=.06,
                               stroke_color=GOLD, stroke_width=2).move_to([x, y, 0])
    bar = Rectangle(width=max(.015, (width-.08)*level), height=.14,
                    stroke_width=0, fill_color=GOLD, fill_opacity=1)
    bar.move_to([x-width/2+.04+bar.width/2, y, 0])
    return VGroup(outline, bar, label(text, x, y-.38, 26, GOLD))


def ribbon():
    # A single unbroken broad stroke: a schematic polypeptide, no atoms/bonds.
    points = [(CX-1.05, 1.12), (CX-.62, 1.39), (CX+.04, 1.04),
              (CX+.96, .82), (CX+.78, .20), (CX-.08, .30),
              (CX-.91, -.11), (CX-.52, -.66), (CX+.40, -.71), (CX+1.05, -.38)]
    return VMobject(stroke_color=TEAL, stroke_width=15).set_points_smoothly(
        [[a, b, 0] for a, b in points])


class Chamber:
    def __init__(self, mode="normal", density=3, activity=.95, chemicals=False, products=0):
        self.frame = RoundedRectangle(width=3.55, height=5.8, corner_radius=.18,
                                      stroke_color=TEAL, stroke_opacity=.45,
                                      stroke_width=2).move_to([CX, .25, 0])
        self.schematic = label("schematic", CX, -2.88, 26, TEXT)
        self.body = ribbon() if mode == "unfold" else protein(bent=mode == "q")
        self.name = label("enzyme", CX-.16, -.45, 26, TEAL) if mode != "unfold" else VGroup()
        self.substrates = substrate_bank(density)
        self.products = VGroup(*[piece(GREEN, (CX+a, b)) for a, b in
                                 [(-1.45, -.20), (1.45, -.55), (-.85, -1.25), (.35, 1.70)][:products]])
        self.block = blocker(mode) if mode in ("p", "q") else VGroup()
        self.chemicals = VGroup(*[Circle(radius=.09, color=BLUE, fill_opacity=.9)
                                  .move_to([CX+a, b, 0]) for a, b in
                                  ([(a,b) for a in (-1.45,1.45) for b in (1.35,.60,-.15,-.90)] + [(a,-1.25) for a in (-1,-.5,0,.5,1)])]) if chemicals else VGroup()
        self.gauge = meter(activity)
        self.all = VGroup(self.frame, self.schematic, self.body, self.name,
                          self.substrates, self.products, self.block, self.chemicals, self.gauge)


class Pair:
    """Only the cartoons shrink: labels remain at least 26 pt."""
    def __init__(self, flooded=False, rescued=False, named=True):
        c = Chamber(density=0)
        self.frame = VGroup(c.frame, c.schematic,
                            Line([-6.25, .25, 0], [-2.96, .25, 0], color=TEAL, stroke_opacity=.4))
        self.bodies = VGroup(protein(CX-.25, 1.46, .62), protein(CX-.25, -.93, .62, bent=True))
        self.p = blocker("p", (CX-.25, 1.95)).scale(.62)
        if rescued:
            self.p.move_to([CX+1.43, 1.02, 0])
        self.q = blocker("q", (CX+.245, -1.054)).scale(.62)
        self.labels = VGroup(label("P", -5.98, 1.46, 28, ORANGE),
                             label("Q", -5.98, -.93, 28, PURPLE)) if named else VGroup()
        self.meters = VGroup(meter(.90 if rescued else .45, CX+.25, .65, 2.25)[:2],
                             meter(.45, CX+.25, -1.90, 2.25)[:2])
        self.substrates = VGroup()
        # Ten pieces in each cell, in banks above and to the right of the protein.
        for y in (1.46, -.93):
            positions = [(CX-.95+i*.46, y+(1.08 if y>0 else .98)) for i in range(5)]
            positions += [(CX+.73+i*.43, y+.46-j*.43) for j in range(2) for i in range(2)]
            positions += [(CX-1.30, y+.48)]
            for pos in positions[:10 if flooded else 1]:
                self.substrates.add(piece(WHITE, pos).scale(.62))
        self.all = VGroup(self.frame, self.bodies, self.p, self.q, self.labels,
                          self.meters, self.substrates)


def prediction_frame():
    pair = Pair(flooded=True)
    rp = RatePlot()
    curves = VGroup(rp.line(), rp.line("p", 2), rp.line("q", 2),
                    rp.dots("p", 2), rp.dots("q", 2))
    previews = VGroup(*[DashedLine(rp.p.pt(2, RATES[k][3]), rp.p.pt(20, RATES[k][3]),
                                    color=COLORS[k], dash_length=.13, stroke_width=2)
                        for k in ("p", "q")])
    marks = VGroup(*[label("?", 6.37, rp.p.pt(20, RATES[k][3])[1], 32, COLORS[k]) for k in ("p", "q")])
    legends = VGroup(rp.legend("base"), rp.legend("p", 2), rp.legend("q", 2))
    question = label("Predict: flood with substrate.\nWhich curve catches up?", 2.5, -1.65, 30)
    title = heading("Flood with substrate")
    return pair, rp, curves, previews, marks, legends, question, title


def recovery(t):
    # Delayed sigmoid: invented qualitative recovery, never a digitised trace.
    return .94 * (1 - np.exp(-1.35 * max(0., t-1.25))) ** 3


def denaturation(t):
    return 1.0 if t <= 1 else max(0., 1-(t-1)/1.5)


class TimePlot:
    def __init__(self, mode="recovery"):
        self.mode = mode
        self.p = Plot((-1.25, 6.05, -2.0, 2.65), (0, 6), (0, 1.10),
                      [(0, "0"), (1, "1"), (6, "6")] if mode == "recovery" else [],
                      [(0, "0"), (1, "original" if mode == "recovery" else "100%")])
        ylabel = "catalytic activity" if mode in ("recovery", "intro") else "net forward rate"
        xlabel = "time after washout (hours)" if mode == "recovery" else "time"
        title = label(ylabel, 0, 2.98, 26).align_to(self.p.parts[1], LEFT)
        ref = DashedLine(self.p.pt(0, 1), self.p.pt(6, 1), color=TEXT, stroke_opacity=.35, stroke_width=1.5)
        self.axes = VGroup(self.p.parts, ref, title, label(xlabel, 2.4, -2.68, 26),
                           label("computed • schematic time course", 2.4, -3.56, 26))

    def line(self, mode="recovery", start=0, stop=6):
        fn = recovery if mode == "recovery" else denaturation if mode == "intro" else (lambda t: np.exp(-.65*t))
        return self.p.curve(fn, start, stop, GOLD)

    def lag(self):
        return VGroup(Line(self.p.pt(0, .13), self.p.pt(1.25, .13), color=GOLD, stroke_width=3),
                      label("1+ h lag", -.35, -.97, 26, GOLD))


class S00Title(TitleCard):
    TITLE = "Two Ways to Slow an Enzyme"
    LESSON = "Enzymes and Their Environment"

    def construct(self):
        c, rp = Chamber(density=2), RatePlot()
        backdrop = VGroup(c.frame, c.body, c.substrates,
                          blocker("p", (CX-.45, 2.35)), blocker("q", (CX+1.15, 1.9)),
                          *rp.p.parts[:2])
        backdrop.set_stroke(opacity=.2).set_fill(opacity=.035)
        self.add(backdrop)
        title = label("Two Ways to\nSlow an Enzyme", 1.8, .55, 48)
        lesson = label(self.LESSON, 1.8, 2.35, 27, TEAL)
        rule = Line([.5, -1.1, 0], [3.1, -1.1, 0], color=GOLD, stroke_width=4)
        self.play(FadeIn(title), FadeIn(lesson), Create(rule), run_time=.6)
        self.wait(.9)
        self.play(FadeOut(VGroup(title, lesson, rule)), run_time=.5)


class S01Question(SpokenScene):
    def construct(self):
        pair = Pair(named=False)
        title = heading("Two poisons. One enzyme.")
        question = label("Both slow it.\nOnly one is rescued.\nWhy?", 2.0, .3, 42)
        self.add(pair.all, title, question)
        self.at("Two poisons")
        self.play(Indicate(pair.p, color=ORANGE, scale_factor=1.12), run_time=.6)
        self.at("each slow the same enzyme")
        self.play(Indicate(pair.q, color=PURPLE, scale_factor=1.12), run_time=.6)
        self.at("Add a flood of substrate")
        flooded = Pair(flooded=True)
        self.play(FadeOut(pair.substrates), FadeIn(flooded.substrates), run_time=1.25)
        self.at("One poison stops mattering")
        rescued = Pair(flooded=True, rescued=True)
        self.play(MoveAlongPath(pair.p,pair_exit(pair.p)), run_time=.65)
        self.play(flooded.substrates[1].animate.move_to([CX-.25,1.95,0]),
                  Transform(pair.meters[0], rescued.meters[0]), run_time=.65)
        self.at("the other does not")
        self.play(Indicate(pair.meters[1], color=GOLD, scale_factor=1.04), run_time=.6)
        self.at("Why")
        self.play(Indicate(question, color=TEXT, scale_factor=1.025), run_time=.55)
        self.finish()


class S02Saturation(SpokenScene):
    def construct(self):
        c, rp = Chamber(density=1, activity=.33), RatePlot()
        self.add(c.all, rp.axes, heading("The enzyme alone"))
        curve = rp.line(stop=.5)
        self.add(curve)
        self.at("First")
        self.play(Indicate(c.body, color=TEAL, scale_factor=1.025), run_time=.6)
        self.at("With scare substrate")
        site = label("empty site", CX, 1.65, 26, TEAL)
        self.play(FadeIn(site), run_time=.4)
        self.at("Extra substrate boosts collisions")
        dense = substrate_bank(6)
        self.play(FadeOut(site), FadeIn(dense[1:]),
                  Create(rp.line(start=.5)), Transform(c.gauge, meter(.95)), run_time=2.05)
        self.at("nearly every site is busy")
        bound = piece(WHITE, (CX, .90))
        self.play(dense[1].animate.move_to(bound), run_time=.6)
        self.at("saturation")
        self.play(FadeIn(rp.legend("base")), FadeIn(label("saturation", 4.8, 1.45, 28, WHITE)), run_time=.4)
        self.at("only adding more enzyme")
        note = label("More enzyme → higher top rate", 2.3, -1.55, 30, GOLD)
        self.play(FadeIn(note), run_time=.45)
        self.finish()


class S03Competitive(SpokenScene):
    def construct(self):
        c, rp = Chamber(density=2), RatePlot()
        c.substrates[0].move_to([CX-1.45,.45,0])
        self.add(c.all, rp.axes, rp.line(), rp.legend("base"), heading("A blocker at the active site"))
        p = blocker("p", (CX-.8, 1.95))
        self.add(p)
        self.at("Now")
        self.play(MoveAlongPath(p,route(p.get_center(),(CX,1.95),(CX,.9))),
                  Transform(c.gauge,meter(.5)), run_time=.85)
        self.at("competitive inhibitor")
        name = callout("competitive inhibitor", CX, 2.75, (CX, 1.1), ORANGE)
        self.play(FadeIn(name), run_time=.45)
        self.at("It mimics the substrate's shape and charge")
        sub = piece(WHITE, (CX+1.35, 1.70))
        self.play(ReplacementTransform(c.substrates[1], sub), run_time=.65)
        self.at("binding reversibly")
        self.play(MoveAlongPath(p,route((CX,.9),(CX,1.65),(CX-.7,1.83))), run_time=.6)
        self.play(MoveAlongPath(p,route((CX-.7,1.83),(CX,1.65),(CX,.9))), run_time=.6)
        self.at("inside the active site")
        site = callout("binds active site", CX, 2.10, (CX, 1.1), ORANGE)
        self.play(FadeOut(name[0]), run_time=.20)
        self.play(FadeIn(site), run_time=.25)
        self.at("While it sits there")
        self.play(sub.animate.move_to([CX, 1.54, 0]), run_time=.65)
        self.at("substrate cannot enter")
        self.play(sub.animate.move_to([CX+1.35, 1.65, 0]), run_time=.6)
        self.at("so rate falls")
        self.play(Create(rp.line("p", 2)), Transform(c.gauge, meter(.50)), run_time=.7)
        self.play(FadeIn(rp.dots("p", 2)), FadeIn(rp.legend("p", 2)), run_time=.3)
        self.finish()


class S04Noncompetitive(SpokenScene):
    def construct(self):
        c, rp = Chamber("p", density=2, activity=.5), RatePlot()
        self.add(c.all, rp.axes, rp.line(), rp.line("p", 2), rp.dots("p", 2),
                 rp.legend("base"), rp.legend("p", 2), heading("A blocker at a separate pocket"))
        q = blocker("q", (CX+1.32, 1.70))
        self.at("A")
        self.play(FadeOut(c.block), FadeIn(q), run_time=.35)
        self.play(MoveAlongPath(q,route(q.get_center(),(CX+1.35,1.7),(CX+1.35,-.1),(CX+.8,-.1))), run_time=.8)
        self.at("acts elsewhere")
        self.play(Transform(c.body, protein(bent=True)), run_time=.75)
        self.at("It binds a separate regulatory pocket")
        self.play(Indicate(q, color=PURPLE, scale_factor=1.08), run_time=.65)
        self.at("an allosteric site")
        self.play(FadeIn(callout("allosteric site", CX, 2.75, (CX+.8, -.1), PURPLE)), run_time=.45)
        self.at("Binding bends the enzyme")
        self.play(FadeIn(callout("noncompetitive\ninhibitor", CX, -1.50, (CX+.8, -.27), PURPLE, edge=UP)), run_time=.45)
        self.at("active site works poorly")
        self.play(c.substrates[1].animate.move_to([CX, 1.55, 0]), run_time=.5)
        self.play(c.substrates[1].animate.move_to([CX+1.35, 1.65, 0]), run_time=.5)
        self.at("taking working sites out of action")
        self.play(Create(rp.line("q", 2)), Transform(c.gauge, meter(.33)), run_time=.65)
        self.play(FadeIn(rp.dots("q", 2)), FadeIn(rp.legend("q", 2)), run_time=.3)
        self.finish()


class S05QuestionFlood(SpokenScene):
    def construct(self):
        pair, rp, curves, previews, marks, legends, question, title = prediction_frame()
        self.add(pair.all, rp.axes, curves, legends, title)
        self.at("Now")
        self.play(Indicate(pair.substrates, color=WHITE, scale_factor=1.035), run_time=.75)
        self.at("moving far to the right on the graph")
        self.play(Create(previews), FadeIn(marks), run_time=1.25)
        self.at("Which curve climbs back")
        self.play(FadeIn(question), run_time=.55)
        self.at("which one stays capped low")
        self.play(Indicate(marks, color=TEXT, scale_factor=1.08), run_time=.6)
        self.finish()


class S06Predict(Scene):
    def construct(self):
        self.camera.background_color = BG
        pair, rp, curves, previews, marks, legends, question, title = prediction_frame()
        self.add(pair.all, rp.axes, curves, previews, marks, legends, question, title)
        clock = ValueTracker(0)
        ring = always_redraw(lambda: Arc(radius=.25, start_angle=PI/2,
                            angle=-TAU*max(.001, 1-clock.get_value()/5), color=GOLD,
                            stroke_width=4).move_to([6.5, 3.15, 0]))
        self.add(ring)
        pair.substrates.add_updater(lambda m: m.set_opacity(.82+.18*np.cos(clock.get_value()*PI)))
        self.play(clock.animate.set_value(5), run_time=5, rate_func=linear)


class S07RevealFlood(SpokenScene):
    def construct(self):
        pair, rp, curves, previews, marks, legends, question, title = prediction_frame()
        self.add(pair.all, rp.axes, curves, previews, marks, legends, question, title)
        self.at("Only")
        self.play(FadeOut(question), FadeOut(previews), FadeOut(marks), FadeOut(legends[1:]), run_time=.3)
        # Points appear only after the computed curve has reached them.
        self.play(Create(rp.line("p", start=2)), run_time=1.5)
        self.add(rp.dots("p", start=2))
        self.at("Crowds of substrate outnumber")
        self.play(MoveAlongPath(pair.p,pair_exit(pair.p)), run_time=.8)
        self.play(pair.substrates[1].animate.move_to([CX-.25, 1.95, 0]),
                  Transform(pair.meters[0], meter(.90, CX+.25, .65, 2.25)[:2]), run_time=.8)
        self.at("So P behaves like a competitive inhibitor")
        pnote = callout("P: behaves like competitive", 3.6, .95, (6.05, rp.p.pt(20,.9)[1]), ORANGE, edge=UP)
        self.play(FadeIn(pnote), run_time=.4)
        self.at("Extra substrate cannot dislodge")
        self.play(Create(rp.line("q", start=2)), run_time=1.4)
        self.add(rp.dots("q", start=2))
        qnote = callout("Q: behaves like noncompetitive", 3.2, -.80, (6.05, rp.p.pt(20,.47)[1]), PURPLE, edge=UP)
        self.play(FadeIn(qnote), run_time=.4)
        self.at("from its side pocket")
        self.play(Indicate(pair.q, color=PURPLE, scale_factor=1.10), run_time=.6)
        self.at("so its top rate stays capped")
        self.play(Indicate(qnote[1], color=PURPLE, scale_factor=1.02), run_time=.5)
        self.finish()


class S08GuidingIdea(SpokenScene):
    def construct(self):
        c = Chamber("q", density=3, activity=.65)
        c.all.remove(c.block)
        title = heading("Two things set the rate")
        self.add(c.all, title)
        sites = chip("working sites", TEAL, 32).move_to([.8, 1.4, 0])
        hits = chip("substrate hits", WHITE, 32).move_to([4.4, 1.4, 0])
        result = chip("reaction rate", GOLD, 38).move_to([2.6, -.8, 0])
        self.at("Rate still comes down to two things")
        self.play(FadeIn(result), run_time=.5)
        self.at("how many active sites work")
        self.play(FadeIn(sites), run_time=.55)
        self.at("how often substrate reaches them")
        self.play(FadeIn(hits), run_time=.55)
        arrows = VGroup(Arrow(sites.get_bottom(), result.get_top()+LEFT*.6, buff=.15, color=GOLD),
                        Arrow(hits.get_bottom(), result.get_top()+RIGHT*.6, buff=.15, color=GOLD))
        self.play(Create(arrows), run_time=.6)
        self.at("Allosteric sites can also boost rate")
        activator = Circle(radius=.18, color=GOLD, fill_opacity=1).move_to([CX+1.3, 1.5, 0])
        self.add(activator)
        self.play(MoveAlongPath(activator,route(activator.get_center(),(CX+1.35,1.5),(CX+1.35,-.1),(CX+.8,-.1))), Transform(c.body, protein()),
                  Transform(c.gauge, meter(.95)), run_time=.8)
        self.at("when activators stabilize the active shape")
        self.play(Transform(c.body, protein()), Transform(c.gauge, meter(.95)), run_time=.75)
        self.play(FadeIn(callout("allosteric activator", CX, -1.52, (CX+.8, -.28), GOLD, edge=UP)), run_time=.4)
        self.at("Cells even use pathway products for feedback")
        feedback = label("pathway products → feedback", 2.6, -2.35, 28, GREEN)
        self.play(FadeIn(feedback), run_time=.5)
        self.finish()


class S09UnfoldQuestion(SpokenScene):
    def construct(self):
        c, tp = Chamber(density=2, activity=1), TimePlot("intro")
        c.gauge[2].become(label("100%", CX, -2.43, 26, GOLD))
        curve = tp.line("intro", stop=1)
        self.add(c.all, tp.axes, curve, Dot(tp.p.pt(0,1), color=GOLD), heading("Does unfolding cut the chain?"))
        self.at("Reversible inhibitors act only while bound")
        self.play(Indicate(c.body, color=TEAL, scale_factor=1.02), run_time=.7)
        self.at("while heat or harsh chemicals")
        chem = Chamber(density=0, chemicals=True).chemicals
        chemical = callout("urea + bond-breaker", CX, 2.76, (CX+1.45, 1.35), BLUE)
        bonds = VGroup(DashedLine([CX-.65,.25,0],[CX+.65,.25,0],color=TEAL),
                       DashedLine([CX-.65,-.25,0],[CX+.5,.4,0],color=TEAL))
        self.play(FadeOut(c.substrates), FadeIn(chem), FadeIn(chemical), FadeIn(bonds), run_time=.5)
        # Fold contacts break first; the broad, continuous chain remains uncut.
        self.play(*[FadeOut(b, shift=LEFT*.1 if i==0 else RIGHT*.1) for i,b in enumerate(bonds)], run_time=.4)
        self.at("unfold the whole enzyme")
        self.play(FadeOut(c.name),run_time=.2)
        self.play(Transform(c.body, ribbon()),
                  Transform(c.gauge, meter(0, text="0%")), Create(tp.line("intro", start=1, stop=2.5)), run_time=1.1)
        self.play(Create(tp.line("intro", start=2.5)), run_time=.5)
        self.at("Does denaturation chop the protein into pieces")
        intact = callout("amino-acid chain\nstays intact", CX, 1.95, (CX-.62,1.39), TEAL)
        self.play(FadeOut(chemical),run_time=.25)
        self.play(FadeIn(intact), run_time=.3)
        self.at("or can an unfolded chain fold back again")
        self.play(FadeIn(label("Can it fold back?", 4.1, -.30, 34)), run_time=.5)
        self.finish()


class S10Anfinsen(SpokenScene):
    def construct(self):
        c, tp = Chamber("unfold", density=0, activity=0, chemicals=True), TimePlot()
        header = heading("Anfinsen et al., 1961 (ribonuclease)")
        intact = callout("amino-acid chain\nstays intact", CX, 1.95, (CX-.62,1.39), TEAL)
        washed = callout("chemicals\nwashed away", CX, 1.95, (CX+1.45,1.35), BLUE, edge=RIGHT)
        alone = callout("no cell machinery\npresent", CX, 2.70, (CX+1.50,2.10), TEXT, edge=RIGHT)
        baseline = tp.p.curve(lambda t: 0, 0, 6, GOLD)
        self.add(c.all, tp.axes, baseline, header, intact)
        self.at("In 1961")
        self.play(Indicate(c.body, color=TEAL, scale_factor=1.02), run_time=.6)
        self.at("Chemicals unfolded the enzyme")
        self.play(Indicate(c.chemicals, color=BLUE, scale_factor=1.03), run_time=.6)
        self.at("and erased its activity")
        self.play(Indicate(c.gauge, color=GOLD, scale_factor=1.03), run_time=.4)
        self.at("while leaving its amino acid chain intact")
        self.play(FadeOut(intact), FadeIn(alone), run_time=.4)
        # Cues start before the final sentence and persist into the next scene.
        self.at("Then they washed both chemicals away", lead=.8)
        self.play(FadeIn(washed), FadeOut(c.chemicals, shift=RIGHT*.35), run_time=.8)
        self.play(FadeIn(tp.lag()), run_time=.4)
        self.finish()


class S11RefoldLimits(SpokenScene):
    def construct(self):
        c, tp = Chamber("unfold", density=0, activity=0), TimePlot()
        lag = tp.lag()
        tp.axes.remove(tp.axes[-1])
        tp.axes[2].become(label("catalytic activity • computed",0,2.98,26).align_to(tp.p.parts[1],LEFT))
        washed = label("chemicals\nwashed away",CX,1.95,26,BLUE)
        self.add(c.all, tp.axes, lag, tp.line(stop=1.25), heading("Anfinsen et al., 1961 (ribonuclease)"),
                 washed,
                 label("no cell machinery\npresent", CX, 2.70, 26),
                 label("schematic recovery", 4.4, .45, 26, GOLD))
        self.at("After a lag of an hour or more")
        self.play(Indicate(lag, color=GOLD, scale_factor=1.03), run_time=.7)
        self.at("the chain refolded")
        self.play(FadeOut(washed), Transform(c.body, protein()), run_time=.85)
        self.play(FadeIn(label("enzyme", CX-.16, -.45, 26, TEAL)), run_time=.25)
        self.at("and recovered most of its activity")
        # Never morph the stationary lag into an earlier rising trace.
        self.play(Create(tp.line(start=1.25)), Transform(c.gauge, meter(recovery(6))), run_time=1.2)
        self.play(FadeIn(callout("most activity recovered", 4.1, 2.65,
                                (5.9,tp.p.pt(6,recovery(6))[1]), GOLD, edge=DOWN)), run_time=.4)
        sub = piece(WHITE, (CX, 1.6))
        self.add(sub)
        self.play(sub.animate.move_to([CX,.90,0]), run_time=.4)
        self.play(Transform(sub,piece(GREEN,(CX,.90))),run_time=.25)
        self.play(MoveAlongPath(sub,route((CX,.9),(CX,1.6),(CX+1.45,1.6))),run_time=.6)
        self.at("The amino acid sequence held the folding instructions")
        self.play(FadeIn(label("sequence →\nfolding instructions", 4.3, -.55, 28, TEAL)), run_time=.4)
        self.at("Mild chemical")
        self.play(FadeIn(label("mild chemical / pH:\ncan reverse", -4.60, -3.43, 26, BLUE)), run_time=.4)
        self.at("Heavy heat usually tangles proteins permanently")
        self.play(FadeIn(label("heavy heat:\nusually permanent", .10, -3.43, 26, RED)), run_time=.4)
        self.at("so reversibility must be tested")
        self.play(FadeIn(label("Reversibility\nmust be tested", 4.65, -3.43, 28)), run_time=.4)
        self.finish()


class S12ProductBuildup(SpokenScene):
    def construct(self):
        c, tp = Chamber(density=6), TimePlot("decay")
        self.add(c.all, tp.axes, tp.line("decay",stop=.18), Dot(tp.p.pt(0,1),color=GOLD),
                 label("r₀", -.85, 1.97, 28, GOLD), heading("A closed tube slows down"))
        self.at("Even with folded uninhibited enzymes")
        self.play(Create(tp.line("decay",start=.18)), run_time=3.0)
        self.at("a closed tube slows down over time")
        self.play(Indicate(c.body, color=TEAL, scale_factor=1.025), run_time=.6)
        self.at("Substrate runs low")
        self.play(*[FadeOut(m) for m in c.substrates[2:]], Transform(c.gauge,meter(.2)),run_time=.8)
        self.at("and piling up product")
        prods = Chamber(density=0,products=4).products
        self.play(FadeIn(prods),run_time=.6)
        self.at("can rebind the active site")
        self.play(prods[3].animate.move_to([CX,.90,0]),run_time=.6)
        self.at("and run the reaction backward")
        reverse = Arrow([CX+1.1,1.55,0],[CX+.15,1.15,0],color=GREEN,buff=.03)
        self.play(Create(reverse), FadeIn(callout("product rebinds",CX,2.77,(CX,.98),GREEN)),run_time=.5)
        self.at("That is why assays measure initial rate early")
        a,b = tp.p.pt(0,1.05),tp.p.pt(.7,1.05)
        bracket = VGroup(Line(a,b,color=GOLD,stroke_width=4),Line(a+UP*.12,a+DOWN*.12,color=GOLD),
                         Line(b+UP*.12,b+DOWN*.12,color=GOLD))
        text = callout("initial rate (dY/dt):\nmeasured early",1.8,.92,tuple(((a+b)/2)[:2]),GOLD,edge=UP)
        self.play(Create(bracket),FadeIn(text),run_time=.6)
        self.finish()


class S13CellFlow(SpokenScene):
    def construct(self):
        c,tp = Chamber(density=0,activity=.2,products=4),TimePlot("decay")
        curve = tp.line("decay")
        self.add(c.all,tp.axes,curve,heading("Living cells keep product moving"))
        self.at("Living cells can avoid that pile up")
        self.play(Indicate(c.products,color=GREEN,scale_factor=1.03),run_time=.6)
        self.at("The next enzyme in a pathway")
        opening=Line([-2.825,1.40,0],[-2.825,2.0,0],color=BG,stroke_width=8)
        exit_arrow=Arrow([-3.30,1.70,0],[-2.42,1.70,0],buff=0,color=GREEN)
        self.add(opening)
        self.play(Create(exit_arrow),FadeIn(callout("next enzyme\nremoves product",CX,2.48,(-2.83,1.70),GREEN)),run_time=.6)
        self.at("can remove product as it forms")
        # Route each product around the protein, then through the chamber wall.
        paths=VGroup()
        for prod in c.products:
            x,y,_=prod.get_center()
            pts=[prod.get_center(),[x,1.35,0],[-3.18,1.35,0],[-3.18,1.70,0],[-2.42,1.70,0]]
            if x < CX-1:
                pts=[prod.get_center(),[x,-1.3,0],[CX+1.45,-1.3,0],[CX+1.45,1.35,0],[-3.18,1.70,0],[-2.42,1.70,0]]
            elif y < -1:
                pts=[prod.get_center(),[CX+1.45,y,0],[CX+1.45,1.35,0],[-3.18,1.70,0],[-2.42,1.70,0]]
            path=VMobject().set_points_as_corners(pts)
            paths.add(path)
        self.play(LaggedStart(*[MoveAlongPath(p,path) for p,path in zip(c.products,paths)],lag_ratio=.12),run_time=1.5)
        c.products.set_opacity(0)
        self.remove(c.products)
        incoming = VGroup(*[piece(WHITE,(CX-1.45,y)) for y in (1.5,.65,-.2)],
                          piece(WHITE,(CX+1.45,-.75)))
        self.play(FadeIn(incoming),run_time=.4)
        self.at("helping net flow keep moving forward")
        self.play(FadeOut(curve), Create(tp.p.curve(lambda t:.90,0,6,GOLD)),Transform(c.gauge,meter(.90)),run_time=.8)
        self.play(FadeIn(label("steady forward flow",3.8,1.38,28,GOLD)),run_time=.4)
        self.finish()


def mini_plot(box, kind):
    p = Plot(box, (0, 20), (0, 1.05))
    base = p.curve(PchipInterpolator(S, RATES["base"]), 0, 20, WHITE, 3)
    contrast = p.curve(PchipInterpolator(S, RATES[kind]), 0, 20, COLORS[kind], 4)
    return VGroup(p.parts, base, contrast)


class S14Idea(SpokenScene):
    def construct(self):
        c=Chamber(density=3,products=1)
        self.add(c.all,heading("Sites, shape and forward flow"),
                 label("computed curves • schematic protein",2.4,-3.50,26))
        pchart=mini_plot((-1.30,.65,-.15,1.85),"p")
        qchart=mini_plot((1.50,3.45,-.15,1.85),"q")
        def cues(x):
            return VGroup(label("rate",x,2.17,26),label("substrate",x,-.55,26))
        self.at("Competitive inhibitors share the site")
        self.play(Create(pchart),FadeIn(cues(-.32)),run_time=.6)
        self.at("and lose to extra substrate")
        self.play(FadeIn(label("competitive\ncatches up",-.32,-1.25,26,ORANGE)),run_time=.5)
        self.at("ones bend it from elsewhere")
        self.play(Create(qchart),FadeIn(cues(2.48)),run_time=.6)
        self.play(FadeIn(label("noncompetitive\ncapped low",2.48,-1.25,26,PURPLE)),run_time=.4)
        self.at("Some unfolded shapes return when stress leaves")
        chain=ribbon().scale(.62).move_to([5.10,.90,0])
        self.play(Create(chain),run_time=.4)
        self.play(Transform(chain,protein(5.10,.90,.62)),FadeIn(meter(recovery(6),5.10,-.38,1.8,"activity returns")),run_time=.6)
        self.play(FadeIn(label("some shapes\ncan refold",5.10,-1.40,26,TEAL)),run_time=.4)
        self.at("and clearing product keeps flow forward")
        self.play(c.products[0].animate.move_to([CX-1.45,1.65,0]).set_opacity(0),
                  FadeIn(label("clear product → forward flow",2.4,-2.55,30,GREEN)),run_time=.7)
        self.finish()


class S15End(EndCard):
    LINE = "Extra substrate can overcome competitive inhibition; noncompetitive inhibition still limits rate."

    def construct(self):
        mascot = hex_mascot(2.6)
        line = T("Extra substrate can overcome competitive inhibition;\nnoncompetitive inhibition still limits rate.",
                 size=32, font=TITLE_FONT)
        sub = T(SITE_HOST, size=28, color=TEAL)
        VGroup(mascot, line, sub).arrange(DOWN, buff=.45)
        self.play(FadeIn(mascot), FadeIn(line), run_time=.6)
        self.play(FadeIn(sub), run_time=.25)
        for _ in range(2):
            self.play(Rotate(mascot.arm, angle=-.55, about_point=mascot.arm.get_start()),
                      rate_func=there_and_back, run_time=.35)
        self.finish()
