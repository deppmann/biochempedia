"""The Mirror Switch: one carried schematic, timed to the recorded words.

Concept colours follow ../CHAPTERS.md. label/stamp and affine Plot are adapted
from ap-chi-square/scenes.py. Bars use the published simulated means, never
hand-selected heights. No molecular geometry; all protein shapes are cartoons.
"""
from bp_style import *

ORANGE = "#F29E4C"
PURPLE = "#9A72D5"
LESSON = "Operons: Genes That Switch On and Off Together"
LAC = (("Wild type (control)", .99, 97.6),
       ("Repressor gene broken", 99.3, 98.4),
       ("Operator mutant", 98.9, 98.3),
       ("Cannot bind inducer", 1.03, 1.02))
TRP = (("Wild type (control)", 99.8, 1.03),
       ("Repressor gene broken", 101.6, 99.0))


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width+.45, height=t.height+.34,
                         corner_radius=.12, stroke_color=color,
                         stroke_width=2, fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


class Plot:
    """Reference film's affine mapping, also used for horizontal data bars."""
    def __init__(self, box, xr, yr):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr

    def pt(self, x, y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0), 0.])


def block(s, x, y, color, width=1.8, height=.7, size=28):
    r = RoundedRectangle(width=width, height=height, corner_radius=.12,
                         stroke_color=color, stroke_width=2.5,
                         fill_color=color, fill_opacity=.13).move_to([x, y, 0])
    return VGroup(r, label(s, x, y, size, color))


def protein(x=-1.75, y=1.55, active=False, signal=False):
    # U-shaped cartoons: the active clamp has a narrower operator-facing slot.
    notch = .38 if active else .63
    outer = .67 if active else .95
    p = Polygon([-outer, .45, 0], [outer, .45, 0], [outer, -.45, 0],
                [notch, -.45, 0], [notch, .02, 0], [-notch, .02, 0],
                [-notch, -.45, 0], [-outer, -.45, 0],
                color=RED, fill_color=RED, fill_opacity=.65, stroke_width=3)
    g = VGroup(p, label("repressor", 0, .78, 26, RED))
    badge = block("Trp", 0, .23, PURPLE, .8, .42, 22)
    # The purple signal needs its own dark backing over the red protein.
    badge[0].set_fill(BG, opacity=1)
    if not signal:
        badge.set_opacity(0)
    g.add(badge)
    return g.shift([x, y, 0])


def polymerase(x=-3.9, y=.85):
    return block("RNA\npolymerase", x, y, BLUE, 1.95, 1.1, 24)


def signals(kind="trp"):
    color, word = (PURPLE, "Trp") if kind == "trp" else (TEAL, "glucose")
    return VGroup(block(word, 1.0, 2.25, color, 1.6, .6),
                  block(word, 3.1, 2.25, color, 1.6, .6))


class World:
    def __init__(self, operon="trp", mutant=False, output="high", moving=True):
        # Reuse chapter 1's world() geometry and drift, copied locally so that
        # simultaneous chapter renders do not depend on edits to another file.
        self.cell = RoundedRectangle(width=12.9, height=6.15, corner_radius=1.1,
                                     stroke_color=TEXT, stroke_opacity=.32,
                                     stroke_width=2, fill_color=BLUE,
                                     fill_opacity=.025).shift(DOWN*.1)
        self.schematic = label("E. coli · schematic", -4.1, -2.9, 22)
        self.motes = VGroup()
        for i, (x, y) in enumerate([(-5.4, 1.3), (-.2, -1.95), (3.6, -1.9), (4.7, 2.25)]):
            d = Dot([x, y, 0], radius=.035, color=TEXT).set_opacity(.16)
            if moving:
                d.base, d.clock, d.phase = np.array([x, y, 0.]), 0, i
                def drift(m, dt):
                    m.clock += dt
                    m.move_to(m.base+np.array([.09*np.sin(m.clock*.45+m.phase),
                                               .08*np.sin(m.clock*.36+m.phase), 0]))
                d.add_updater(drift)
            self.motes.add(d)
        self.back = VGroup(self.cell, self.motes, self.schematic)
        self.line = VGroup(*[Line([a, -.25, 0], [b, -.25, 0], color=WHITE, stroke_width=3)
                            for a, b in [(-6.05, -3.85), (-2.25, -2.15), (-1.35, -.925),
                                         (.625, .875), (2.425, 2.675), (4.225, 4.6)]])
        self.prom = Rectangle(width=1.6, height=.68, color=WHITE,
                              fill_color=BG, fill_opacity=1).move_to([-3.05, -.25, 0])
        if mutant:
            self.op = Polygon([-.4, .28, 0], [.4, .28, 0], [.4, -.28, 0],
                              [.08, -.28, 0], [0, -.08, 0], [-.12, -.28, 0],
                              [-.4, -.28, 0], color=ORANGE, fill_color=BG, fill_opacity=1)
        else:
            self.op = Rectangle(width=.8, height=.56, color=ORANGE,
                                fill_color=BG, fill_opacity=1)
        self.op.move_to([-1.75, -.25, 0])
        self.genes = VGroup(*[Rectangle(width=1.55, height=.8, color=GREEN,
                             fill_color=GREEN, fill_opacity=.2).move_to([x, -.25, 0])
                             for x in [-.15, 1.65, 3.45]])
        self.names = VGroup(label("promoter", -4.0 if mutant else -3.5, -.95, 24),
                            label("operator" if not mutant else "operator mutant", -1.75, -.95, 24, ORANGE),
                            label(f"{operon} genes", 1.65, -.95, 28, GREEN))
        self.track = VGroup(self.line, self.prom, self.op, self.genes, self.names)
        self.gauge = self.make_gauge(output)
        self.all = VGroup(self.back, self.track, self.gauge)

    def make_gauge(self, level):
        frame = RoundedRectangle(width=.8, height=2.8, corner_radius=.1,
                                 color=GREEN, stroke_width=2).move_to([5.65, .1, 0])
        parts = VGroup(frame, label("output", 5.65, 1.9, 26, GREEN))
        if level == "?":
            parts.add(label("?", 5.65, .1, 48, GREEN))
        else:
            h = 2.6 if level == "high" else .14
            fill = Rectangle(width=.58, height=h, stroke_width=0,
                             fill_color=GREEN, fill_opacity=.8).move_to([5.65, -1.2+h/2, 0])
            parts.add(fill)
            parts.add(label("high" if level == "high" else "low", 5.65, -1.8, 26, GREEN))
        return parts


def products():
    mrna = VGroup(Line([-.5, -1.65, 0], [4.1, -1.65, 0], color=GREEN, stroke_width=6),
                  label("mRNA", -1.55, -1.65, 26, GREEN))
    enzymes = block("enzymes", 1.6, -2.4, GREEN, 2.8, .62)
    return VGroup(mrna, enzymes)


QUESTION = "Predict: operator mutant in trp\nwith tryptophan. On or off?"


def prediction(moving=True):
    w = World(mutant=True, output="?", moving=moving)
    p = protein(-1.75, 1.45, active=True, signal=True)
    pol = polymerase(-3.9, .9)
    sig = signals()
    q = label(QUESTION, 0, -2.3, 30)
    return w, p, pol, sig, q


def mini_panel(x, operon="lac", on=False, signal=False):
    panel = RoundedRectangle(width=5.65, height=4.75, corner_radius=.3,
                             color=GREY, stroke_opacity=.5).move_to([x, -.15, 0])
    title = label("lac: inducible" if operon == "lac" else "trp: repressible", x, 1.72, 32)
    dna = Line([x-2.25, -.3, 0], [x+2.25, -.3, 0], color=WHITE, stroke_width=4)
    op = Rectangle(width=.65, height=.55, color=ORANGE, fill_color=BG, fill_opacity=1).move_to([x-.75, -.3, 0])
    genes = VGroup(*[Rectangle(width=.65, height=.65, color=GREEN,
                    fill_color=GREEN, fill_opacity=.5 if on else .1).move_to([x+a, -.3, 0])
                    for a in [.25, 1.15, 2.05]])
    p = protein(x-.75, .05 if not on else .85, active=not on,
                signal=signal and operon=="trp")
    p[1].set_opacity(0)  # shared banner names the protein at readable full size
    if on:
        p.shift(LEFT*.65)
    status = label("genes ON" if on else "genes OFF", x, -1.2, 34, GREEN)
    g = VGroup(panel, title, dna, op, genes, p, status)
    color = GOLD if operon == "lac" else PURPLE
    extras = VGroup(label("signal present", x+1, .95, 26, color),
                    Arrow([x+.8, .65, 0], [x-.4, .4 if on else -.02, 0], color=color, buff=.1))
    if not signal:
        extras.set_opacity(0)
    g.add(extras)
    return g


def comparison():
    return VGroup(mini_panel(-3.05, "lac", True, True),
                  mini_panel(3.05, "trp", False, True),
                  label("Both use a repressor on an operator", 0, 3.05, 32),
                  label("schematic", 0, -3.3, 24))


def bar_cell(value, x, y, width=2.6):
    # Common 0..105 scale for all means, including 101.6.
    plot = Plot((x, x+width, y-.15, y+.15), (0, 105), (0, 1))
    baseline = Line(plot.pt(0, .5), plot.pt(105, .5), color=GREEN, stroke_opacity=.17, stroke_width=13)
    b = Line(plot.pt(0, .5), plot.pt(value, .5), color=GREEN, stroke_width=13)
    text = f"{value:.2f}" if value < 2 else f"{value:.1f}"
    return VGroup(baseline, b, label(text, x+width+.6, y, 28, GREEN, True))


def data_row(name, a, b, y):
    return VGroup(label(name, -4.3, y, 28), bar_cell(a, -1.7, y, 2.2), bar_cell(b, 2.3, y, 2.2))


def table_frame():
    top = VGroup(Line([-5.9, 3.18, 0], [5.9, 3.18, 0], color=WHITE),
                 Rectangle(width=.5, height=.25, color=ORANGE, fill_color=BG, fill_opacity=1).move_to([-2.2, 3.18, 0]),
                 *[Rectangle(width=.8, height=.32, color=GREEN, fill_color=GREEN, fill_opacity=.2).move_to([x, 3.18, 0]) for x in [0, 1.2, 2.4]])
    head = VGroup(label("lac • no glucose", -4.25, 2.55, 28),
                  label("no lactose", -.5, 2.55, 28, GOLD),
                  label("with lactose", 3.5, 2.55, 28, GOLD))
    rows = VGroup(*[data_row(*r, y) for r, y in zip(LAC, [1.85, 1.1, .35, -.4])])
    trphead = VGroup(label("trp", -4.3, -1.15, 28), label("no trp", -.5, -1.15, 28, PURPLE), label("with trp", 3.5, -1.15, 28, PURPLE))
    trprows = VGroup(*[data_row(*r, y) for r, y in zip(TRP, [-1.85, -2.6])])
    note = label("Simulated: model 1 vs 100 • ±5% noise • n = 3 • bars computed", 0, -3.35, 24)
    return top, head, rows, trphead, trprows, note


def glucose_plot(level=25.4):
    # The same affine data transform as the reference film, with a 0..100 axis.
    p = Plot((4.9, 6.3, -1.3, 1.5), (0, 1), (0, 100))
    h = p.pt(0, level)[1]-p.y0
    reference_h = p.pt(0, 97.6)[1]-p.y0
    frame = Rectangle(width=.8, height=reference_h, color=GREEN, stroke_opacity=.3).move_to([5.65, p.y0+reference_h/2, 0])
    b = Rectangle(width=.6, height=h, fill_color=GREEN, fill_opacity=.85,
                  stroke_width=0).move_to([5.65, p.y0+h/2, 0])
    return VGroup(frame, b, label(f"{level:.1f}", 5.65, -1.85, 32, GREEN, True),
                  label("output", 5.65, 1.95, 26, GREEN),
                  label("97.6", 5.65, 2.4, 24, GREEN, True))


def glucose_world(level=25.4):
    w = World("lac")
    w.all.remove(w.gauge)
    p = protein(-.8, 1.2)
    sugar = block("lactose", -4.75, 1.85, GOLD, 1.7, .6, 26)
    pol = polymerase(-3.9, .85)
    plot = glucose_plot(level)
    return w, p, sugar, pol, plot


class S00Title(TitleCard):
    TITLE = "The Mirror Switch"
    LESSON = LESSON

    def construct(self):
        w = World(moving=True)
        w.all.set_opacity(.25)
        w.cell.set_fill(opacity=.025)
        title = label(self.TITLE, 0, 1.05, 54)
        lesson = label(self.LESSON, 0, 2.6, 26)
        self.add(w.all)
        self.play(FadeIn(title), FadeIn(lesson), run_time=.4)
        self.wait(1.6)


class S01Question(SpokenScene):
    def construct(self):
        w = World()
        self.add(w.all)
        pr = products()
        self.at("Last time")
        self.play(FadeIn(pr), run_time=.65)
        self.at("Now flip the problem")
        self.play(Indicate(w.genes, color=GREEN, scale_factor=1.06), run_time=.7)
        self.at("E coli builds")
        sig = block("tryptophan", 3.25, 1.9, PURPLE, 2.8, .8)
        # Route synthesis around the DNA, keeping the gene label unobscured.
        arrow = Arrow([3.0, -2.3, 0], [3.95, 1.5, 0], color=GREEN, buff=.25)
        self.play(FadeIn(sig), GrowArrow(arrow), run_time=.65)
        self.at("What if the cell")
        incoming = signals()
        self.play(FadeOut(arrow), FadeOut(sig), FadeOut(pr), run_time=.3)
        self.play(FadeIn(incoming, shift=LEFT*1.5), run_time=.6)
        q = label("Plenty of tryptophan:\nkeep building, or stop?", 0, -2.3, 32)
        self.play(FadeIn(q), run_time=.4)
        self.finish()


class S02TrpOn(SpokenScene):
    def construct(self):
        w = World()
        self.add(w.all, signals())
        self.at("The trip operon")
        self.play(FadeOut(self.mobjects[-1]), run_time=.6)
        little = label("little tryptophan", 2.4, 2.5, 28, PURPLE)
        self.play(FadeIn(little), run_time=.4)
        self.at("one promoter")
        self.play(Indicate(w.prom, color=WHITE), run_time=.5)
        self.at("one operator")
        self.play(Indicate(w.op, color=ORANGE), run_time=.5)
        gene = block("repressor gene", -3.9, 2.25, RED, 3.25, .7, 26)
        separate = label("separate gene", -3.9, 3.4, 24, RED)
        self.at("and a separate")
        self.play(FadeIn(gene), FadeIn(separate), run_time=.6)
        self.at("What flips")
        p = protein(-1.75, 1.4)
        self.play(FadeOut(gene), FadeOut(separate), run_time=.25)
        self.play(FadeIn(p, shift=RIGHT*.5), run_time=.5)
        self.at("Alone")
        self.play(p.animate.shift(RIGHT*.95+UP*.55), run_time=.8)
        self.play(FadeIn(label("inactive alone", -.8, 3.4, 28, RED)), run_time=.4)
        self.at("so RNA polymerase")
        pol = polymerase()
        self.play(FadeIn(pol), run_time=.4)
        self.play(pol.animate.move_to([2.3, .85, 0]), FadeIn(products()), run_time=2.5)
        self.finish()


class S03TrpOff(SpokenScene):
    def construct(self):
        w = World()
        p = protein(-.8, 1.95)
        pr = products()
        pol = polymerase(2.3, .85)
        self.add(w.all, p, pr, pol)
        self.at("When tryptophan")
        sig = signals()
        self.play(FadeIn(sig, shift=LEFT*.5), run_time=.65)
        self.at("it attaches")
        self.play(Transform(p, protein(-.8, 1.95, signal=True)), run_time=.65)
        self.at("and shifts")
        self.play(Transform(p, protein(-.8, 1.95, active=True, signal=True)), run_time=.7)
        self.at("The repressor clamps")
        self.play(Transform(p, protein(-1.75, .1, active=True, signal=True)),
                  FadeOut(pol), run_time=.8)
        pol = polymerase(-3.9, .9)
        self.play(FadeIn(pol), run_time=.35)
        self.at("dropping output")
        low = w.make_gauge("low")
        self.play(ReplacementTransform(w.gauge, low), pr.animate.set_opacity(.08), run_time=.9)
        self.at("That is a repressible")
        self.play(FadeIn(label("repressible • negative control", 0, -3.5, 32)), run_time=.5)
        self.finish()


class S04Mirror(SpokenScene):
    def construct(self):
        left = mini_panel(-3.05, "lac", False)
        right = mini_panel(3.05, "trp", True)
        self.add(left, right, label("schematic", 0, -3.3, 24))
        self.at("Place both switches")
        self.play(Indicate(VGroup(left[3], right[3]), color=ORANGE), run_time=.6)
        self.at("Both use negative control")
        self.play(FadeIn(label("Both use a repressor on an operator", 0, 3.05, 32)), run_time=.5)
        self.at("Food pulls")
        newleft = mini_panel(-3.05, "lac", True, True)
        self.play(ReplacementTransform(left, newleft), run_time=1)
        self.at("Product puts")
        self.play(ReplacementTransform(right, mini_panel(3.05, "trp", False, True)), run_time=1)
        self.finish()


class S05PredictSetup(SpokenScene):
    def construct(self):
        w = World(output="?")
        p = protein(-1.75, 1.45)
        pol = polymerase(-3.9, .9)
        self.add(w.all, p, pol)
        self.at("Now mutate")
        altered = World(mutant=True, output="?")
        self.play(ReplacementTransform(w.track, altered.track), run_time=.75)
        self.at("Place these cells")
        self.play(FadeIn(signals()), Transform(p, protein(-1.75, 1.45, active=True, signal=True)), run_time=.9)
        self.at("With plenty of product")
        self.play(FadeIn(label(QUESTION, 0, -2.3, 30)), run_time=.5)
        self.finish()


class S06Predict(Scene):
    def construct(self):
        self.camera.background_color = BG
        w, p, pol, sig, q = prediction(moving=False)
        self.add(w.all, p, pol, sig, q)
        # User's still pause takes precedence over the visual note's countdown.
        self.wait(5)


class S07Reveal(SpokenScene):
    def construct(self):
        w, p, pol, sig, q = prediction()
        self.add(w.all, p, pol, sig, q)
        self.at("It stays on")
        self.play(FadeOut(q), ReplacementTransform(w.gauge, w.make_gauge("high")),
                  FadeIn(label("on (constitutive)", 0, -3.5, 34, GREEN)), run_time=.65)
        self.at("Even though tryptophan")
        self.play(Indicate(p, color=RED, scale_factor=1.04), run_time=.65)
        self.at("the clamp has nowhere")
        self.play(p.animate.shift(DOWN*.65), rate_func=there_and_back, run_time=.9)
        self.play(p.animate.shift(UP*.5), run_time=.35)
        self.play(pol.animate.move_to([2.3, .85, 0]), FadeIn(products()), run_time=1.5)
        self.at("Breaking the operator")
        self.play(FadeOut(sig), run_time=.3)
        inset = stamp("lac operator mutant\nno lactose: also ON", 1.55, 2.0, GREEN, 26)
        self.play(FadeIn(inset), run_time=.6)
        self.at("Shutting either operon off")
        self.play(Indicate(w.op, color=ORANGE), run_time=.7)
        self.finish()


class S08StrainTable(SpokenScene):
    def construct(self):
        top, head, rows, th, tr, note = table_frame()
        self.add(top, head, note)
        self.at("Biologists read these switches")
        self.play(FadeIn(rows[0]), run_time=.7)
        self.at("read these switches")
        self.play(FadeIn(rows[1]), run_time=.55)
        self.at("enzyme data")
        self.play(FadeIn(rows[2]), run_time=.55)
        self.at("across strains")
        self.play(FadeIn(rows[3]), run_time=.55)
        self.at("Here is a simulated data set")
        self.play(FadeIn(th), run_time=.45)
        for row in tr:
            self.play(FadeIn(row), run_time=.6)
        self.at("Only wild type")
        self.play(Indicate(VGroup(rows[0], tr[0]), color=TEXT, scale_factor=1.025), run_time=.8)
        self.at("lac jumps sharply")
        self.play(Indicate(rows[0][2], color=GOLD), run_time=.8)
        self.at("while trip drops sharply")
        self.play(Indicate(tr[0][2], color=PURPLE), run_time=.8)
        self.finish()


class S09SeparateMutants(SpokenScene):
    def construct(self):
        title = label("Haploid cells • lac • simulated data", 0, 3.1, 32)
        headers = VGroup(label("no lactose", -1.4, 2.2, 28, GOLD), label("with lactose", 1.2, 2.2, 28, GOLD))
        # Two matching high-output rows, leaving a dedicated right-hand extract lane.
        rows = VGroup()
        for (name, a, b), y in zip([("Deleted repressor\ngene", 99.3, 98.4), LAC[2]], [.9, -1.0]):
            rows.add(VGroup(label(name, -4.5, y, 28), bar_cell(a, -2.4, y, 1.15), bar_cell(b, .2, y, 1.15)))
        self.add(title, headers, rows, label("Bars computed • common scale", -1.3, -2.25, 24))
        self.at("Notice that in haploid cells")
        self.play(Indicate(rows, color=GREEN, scale_factor=1.02), run_time=.7)
        self.at("Checking cell extracts")
        extract = label("cell extract", 4.5, 2.2, 28)
        self.play(FadeIn(extract), run_time=.5)
        self.at("A deleted gene")
        outline = DashedVMobject(RoundedRectangle(width=2.2, height=.8, corner_radius=.12, color=RED), num_dashes=24).move_to([4.5, 1.0, 0])
        self.play(Create(outline), run_time=.6)
        self.play(FadeIn(label("no repressor", 4.5, .25, 26, RED)), run_time=.4)
        self.at("while an operator mutant")
        self.play(FadeIn(block("repressor", 4.5, -1, RED, 2.25, .8, 26)), run_time=.6)
        self.play(FadeIn(label("present", 4.5, -1.75, 26, RED)), run_time=.4)
        self.at("Pairing treatments with controls")
        cer = VGroup(stamp("Claim", -3.5, -3.15), stamp("Evidence", 0, -3.15), stamp("Reasoning", 3.5, -3.15))
        arrows = VGroup(Arrow([-2.45, -3.15, 0], [-1.45, -3.15, 0], buff=.1), Arrow([1.5, -3.15, 0], [2.1, -3.15, 0], buff=.05))
        self.play(FadeIn(cer), FadeIn(arrows), run_time=.5)
        for pill in cer:
            self.play(pill[0].animate.set_stroke(GOLD, 4), run_time=.22)
            self.play(pill[0].animate.set_stroke(TEXT, 2), run_time=.22)
        self.finish()


class S10Glucose(SpokenScene):
    def construct(self):
        w, p, sugar, pol, plot = glucose_world()
        # The lac repressor starts clamped on the operator; the output bar and
        # its number appear only once the reduced output is named.
        bound = protein(-1.75, .1, active=True)
        self.add(w.all, bound, sugar, pol, plot[0], plot[3], plot[4])
        self.at("One puzzle remains")
        self.play(FadeIn(label("Why wait for glucose?", 0, 3.4, 34)), run_time=.5)
        self.at("With both lactose and glucose")
        sig = signals("glucose")
        self.play(FadeIn(sig, shift=LEFT*.5), run_time=.75)
        self.at("the repressor leaves")
        self.play(ReplacementTransform(bound, p), run_time=.7)
        self.at("yet output stays reduced")
        note = label("Simulated • bars computed\nModel 25: a modelling choice, roughly a quarter", 0, -2.35, 24)
        self.play(FadeIn(note), GrowFromEdge(plot[1], DOWN), FadeIn(plot[2]), run_time=.7)
        self.at("The lac promoter is weak")
        self.play(pol.animate.shift(LEFT*.25), rate_func=there_and_back, run_time=.8)
        self.play(FadeIn(label("weak promoter", -3.9, -1.45, 28)), run_time=.45)
        self.finish()


class S11Activator(SpokenScene):
    def construct(self):
        w, p, sugar, pol, plot = glucose_world()
        sig = signals("glucose")
        self.add(w.all, p, sugar, pol, plot, sig)
        self.at("That is positive control")
        heading = label("positive control", 0, 3.4, 34, TEAL)
        self.play(FadeIn(heading), run_time=.5)
        self.at("In the classic model")
        self.play(ReplacementTransform(heading, label("positive control • classic model", 0, 3.4, 32, TEAL)), run_time=.5)
        self.at("scarce glucose raises")
        camp = block("cAMP ↑", 2.4, 2.05, TEAL, 2.0, .7, 28)
        # Glucose leaves before cAMP appears: no crossfade between the two.
        self.play(FadeOut(sig), run_time=.35)
        self.play(FadeIn(camp), run_time=.4)
        self.at("That lets the activator")
        cap = block("CAP–\ncAMP", -5.6, .3, TEAL, 1.15, 1.0, 22)
        self.play(FadeOut(camp), FadeOut(p), FadeIn(cap), run_time=.7)
        self.at("help polymerase start")
        self.play(pol.animate.move_to([2.3, .85, 0]), ReplacementTransform(plot, glucose_plot(97.6)),
                  FadeIn(products()), run_time=1.0)
        self.at("How much these changes matter")
        caveat = label("How much cAMP changes matter in living cells is debated", 0, -3.55, 24)
        self.play(FadeIn(caveat), run_time=.5)
        self.at("yet full output requires")
        self.play(FadeIn(label("lactose • scarce glucose\nfull output • bars computed", 1.0, 1.95, 26, GREEN)), run_time=.5)
        self.finish()


class S12Idea(SpokenScene):
    def construct(self):
        g = comparison()
        # The same panel coordinates as s04; signals are the only changing input.
        self.add(g)
        self.at("The inducible lack operon")
        self.play(Indicate(g[0], color=GOLD, scale_factor=1.015), run_time=.8)
        self.at("The repressible trip operon")
        self.play(Indicate(g[1], color=PURPLE, scale_factor=1.015), run_time=.8)
        self.at("Both rely on a repressor")
        self.play(Indicate(VGroup(g[0][3], g[1][3]), color=ORANGE), run_time=.8)
        self.at("while an activator")
        assist = VGroup(block("CAP–cAMP", -4.3, -2, TEAL, 2.0, .65, 24),
                        Arrow([-3.2, -2, 0], [-2.9, -2, 0], color=TEAL, buff=0, max_tip_length_to_length_ratio=.4),
                        block("polymerase", -1.65, -2, BLUE, 2.3, .65, 24),
                        label("scarce glucose", -3.05, -2.85, 24, TEAL))
        self.play(FadeIn(assist), run_time=.5)
        self.play(ReplacementTransform(g[3], label("lac: on with food  |  trp: off with product", 0, -3.3, 30)), run_time=.5)
        self.finish()


class S13End(EndCard):
    LINE = "Inducible turns on, repressible turns off: both use an operator-bound repressor."
