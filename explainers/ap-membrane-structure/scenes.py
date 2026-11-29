"""Oil in the Middle — chapter 1.

House typography and stamp geometry follow ap-chi-square/scenes.py.
Colours are the shared CHAPTERS.md map. All pictures are labelled schematic
cartoons; the head/two-tail icon carries no atom or bond geometry. There are
no quantitative curves in this chapter. Prediction slots encode order only,
not proportional permeability. script.json and the narration are untouched.
"""
from bp_style import *

ORANGE = "#F29E4C"
PURPLE = "#A78BFA"
LX, RX = -2.2, 4.35
XS = np.linspace(-5.85, 1.45, 11)


def label(s, x, y, size=28, color=TEXT):
    return T(s, size, color).move_to([x, y, 0])


def lines(*ss, x=0, y=0, size=28, color=TEXT, buff=.16):
    """Multi-line label built line by line so subscripts never touch the next line."""
    return VGroup(*[T(t, size, color) for t in ss]).arrange(DOWN, buff=buff, aligned_edge=LEFT).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28, width=None):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=width or t.width + .4, height=t.height + .32,
                         corner_radius=.12, stroke_color=color, stroke_width=1.7,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


def heading(s):
    return label(s, LX, 3.2, 32)


def schematic():
    return label("schematic", -5.35, -3.45, 22)


def lipid(x=0, y=0, down=True, scale=1):
    """Only the permitted head and two tails icon, never chemical geometry."""
    head = Circle(radius=.19, color=TEAL, stroke_width=2,
                  fill_color=TEAL, fill_opacity=.75)
    tails = VGroup()
    for dx in (-.085, .085):
        # Decorative cartoon tail, not an equation/data curve.
        tail = VMobject(color=GOLD, stroke_width=4)
        tail.set_points_smoothly([[dx, -.16, 0], [dx-.04, -.52, 0],
                                  [dx+.045, -.91, 0], [dx, -1.42, 0]])
        tails.add(tail)
    g = VGroup(tails, head)
    if not down:
        g.rotate(PI, about_point=ORIGIN)
    return g.scale(scale, about_point=ORIGIN).shift([x, y, 0])


class Bilayer:
    """The shared world: same positions in every carried cross-section."""
    def __init__(self, fluids=True, motion=True, gap=()):
        self.core = Rectangle(width=8.0, height=3.05, stroke_width=0,
                              fill_color=GOLD, fill_opacity=.085).move_to([LX, 0, 0])
        self.water = VGroup(*[
            Rectangle(width=8, height=1.1, stroke_width=0,
                      fill_color=BLUE, fill_opacity=.075).move_to([LX, y, 0])
            for y in (2.25, -2.25)])
        self.lipids = VGroup(*[lipid(x, y, down) for y, down in ((1.6, True), (-1.6, False))
                              for i, x in enumerate(XS) if i not in gap])
        self.dots = VGroup(*[Dot([x, y, 0], radius=.035, color=BLUE).set_opacity(.45)
                            for x, y in ((-3.6, 2.62), (-1.8, 2.42), (.75, 2.6),
                                         (-3.8, -2.52), (-1.3, -2.65), (.5, -2.37))])
        self.names = VGroup(label("outside fluid", -5.05, 2.32, 26, BLUE),
                            label("cytosol", -4.95, -2.32, 26, BLUE))
        self.base = VGroup(self.water, self.core, self.lipids, self.dots)
        self.all = VGroup(self.base, self.names, schematic()) if fluids else VGroup(self.core, self.lipids)
        if motion:
            # Very small ambient sway; the labels and teaching action hold.
            for i, l in enumerate(self.lipids):
                tails, pivot = l[0], l[1].get_center().copy()
                tails.clock, tails.angle = 0, 0
                def sway(m, dt, p=pivot, phase=i*.6):
                    m.clock += dt
                    angle = .018*np.sin(.85*m.clock + phase)
                    m.rotate(angle-m.angle, about_point=p)
                    m.angle = angle
                tails.add_updater(sway)
            # Water drifts independently of the membrane.
            for i, d in enumerate(self.dots):
                origin = d.get_center().copy()
                d.clock = 0
                def drift(m, dt, p=origin, phase=i):
                    m.clock += dt
                    m.move_to(p + RIGHT * .075 * np.sin(.65*m.clock + phase))
                d.add_updater(drift)


def particle(name, color, x, y, radius=.17, shell=False, glucose=False):
    if glucose:
        shape = RegularPolygon(n=6, radius=.34, color=ORANGE,
                               fill_color=ORANGE, fill_opacity=.35)
    else:
        shape = Dot(radius=radius, color=color)
    # Text on its own opaque pad stays readable while crossing the schematic.
    txt = T(name, 26, color).next_to(shape, RIGHT, buff=.13)
    if radius < .13 or glucose:
        txt.shift(UP*.28)
    backing = Rectangle(width=txt.width+.13, height=txt.height+.12,
                        stroke_width=0, fill_color=BG, fill_opacity=1).move_to(txt)
    txt = VGroup(backing, txt).set_z_index(20)
    shape.set_z_index(15)
    g = VGroup(shape, txt)
    if shell:
        ring = VGroup(*[Dot(radius=.055, color=BLUE).move_to(
            [.41*np.cos(a), .41*np.sin(a), 0]) for a in np.linspace(0, TAU, 6, endpoint=False)])
        txt.next_to(ring, RIGHT, buff=.1).shift(UP*.26)
        ring.set_z_index(15)
        g = VGroup(ring, shape, txt)
    return g.shift([x, y, 0])


def board(stage=0):
    """One stable three-row board; rows are qualitative, never a rate plot."""
    names = ("crosses freely", "crosses a little", "needs a protein")
    colors = (GREEN, BLUE, ORANGE)
    entries = ("O₂ · N₂ · CO₂", "H₂O · NH₃", "glucose · ions")
    g = VGroup(label("Bare bilayer", RX, 2.75, 28))
    for i, (s, c, entry) in enumerate(zip(names, colors, entries)):
        y = 1.65 - 1.65*i
        box = RoundedRectangle(width=3.45, height=1.35, corner_radius=.13,
                               color=c, stroke_width=1.6, fill_color=c, fill_opacity=.045).move_to([RX, y, 0])
        # Each row is one text object. Reveal only the pre-laid-out second
        # line, preserving every heading, border and glyph in place.
        text = label(s + "\n" + entry, RX, y, 26, c)
        if stage <= i:
            for glyph in text:
                if glyph.get_y() < y:
                    glyph.set_opacity(0)
        g.add(VGroup(box, text))
    return g


def prediction():
    w = Bilayer(motion=False)
    h = heading("Bare bilayer · no proteins")
    ps = VGroup(particle("N₂", GREEN, -5.8, 2.35), particle("H₂O", BLUE, -3.9, 2.35),
                particle("glucose", ORANGE, -1.95, 2.35, glucose=True),
                particle("K⁺", RED, .65, 2.35, radius=.12, shell=True))
    # Above-row particles replace the fluid name, with identical geometry in pause/reveal.
    w.all.remove(w.names)
    title = label("Rank the crossing", RX, 2.75, 27)
    slots = VGroup()
    for i, y in enumerate((1.9, .72, -.46, -2.02)):
        b = RoundedRectangle(width=3.4, height=.88, corner_radius=.12,
                             stroke_color=GREY, stroke_width=1.5).move_to([RX, y, 0])
        n = label(str(i+1), 3.0, y, 28)
        suffix = "fastest" if i == 0 else ("slowest" if i == 3 else "")
        hint = label(suffix, 4.55, y, 24) if suffix else VGroup()
        slots.add(VGroup(b, n, hint))
    q = label("Predict: rank fastest to slowest", .1, -3.1, 36)
    return w, h, ps, title, slots, q


def channel(x=XS[9]):
    """White protein cartoon with a polar pore; no molecular detail."""
    body = RoundedRectangle(width=.98, height=3.85, corner_radius=.23,
                            stroke_color=WHITE, stroke_width=3,
                            fill_color=BG, fill_opacity=1).move_to([x, 0, 0])
    pore = VGroup(*[Line([x+dx, -1.7, 0], [x+dx, 1.7, 0],
                        color=TEAL, stroke_width=7) for dx in (-.21, .21)])
    return VGroup(body, pore)


class S00Title(TitleCard):
    TITLE = "Oil in the Middle"
    LESSON = "Membrane Structure and Selective Permeability"

    def construct(self):
        w = Bilayer()
        self.add(w.all)
        veil = Rectangle(width=13.0, height=2.4, stroke_width=0,
                         fill_color=BG, fill_opacity=.94).move_to([0, .2, 0])
        title = T(self.TITLE, 52, font=TITLE_FONT).move_to([0, .32, 0])
        lesson = label("Membrane Structure and\nSelective Permeability", RX, 2.3, 23)
        rule = Line([-1.2, -.4, 0], [1.2, -.4, 0], color=GOLD, stroke_width=4)
        self.add(veil, lesson)
        self.play(FadeIn(title), GrowFromCenter(rule), run_time=.45)
        self.wait(1.15)
        self.play(FadeOut(VGroup(title, rule, veil, lesson)), run_time=.4)


class S01Question(SpokenScene):
    def construct(self):
        w = Bilayer()
        self.add(w.all, heading("A bare lipid sheet"))
        o = particle("O₂", GREEN, -3.5, 2.25)
        self.add(o)
        self.at("Oxygen slips")
        self.play(o.animate.shift(DOWN*4.55), run_time=1.3, rate_func=linear)
        water = particle("H₂O", BLUE, -1.4, 2.25, radius=.20)
        self.at("and water")
        self.add(water)
        self.play(water.animate.shift(DOWN*4.55), run_time=2.35, rate_func=linear)
        na = particle("Na⁺", RED, .1, 2.25, radius=.11)
        self.at("A sodium ion")
        self.add(na)
        self.at("smaller than water")
        self.play(na.animate.shift(DOWN*.5), run_time=.45)
        self.at("yet it barely")
        self.play(na.animate.shift(UP*.5), run_time=.5)
        self.at("Why")
        self.play(FadeIn(stamp("Smaller than water,\nyet blocked. Why?", RX, .35, size=32)), run_time=.4)
        self.finish()


class S02Phospholipid(SpokenScene):
    def construct(self):
        w = Bilayer()
        oldheading = heading("A bare lipid sheet")
        self.add(w.all, oldheading)
        big = lipid(-2.45, 2.15, scale=3.2)
        big[0].set_stroke(width=10)
        self.at("The answer starts")
        chosen = lipid(XS[5], 1.6)
        self.add(chosen)
        self.play(FadeOut(w.all), ReplacementTransform(chosen, big), run_time=1.3)
        self.add(schematic())
        self.at("Every plasma membrane")
        name = heading("phospholipid")
        self.play(FadeOut(oldheading), FadeIn(name), run_time=.4)
        self.at("Each one has")
        self.play(Indicate(big[1], color=TEAL, scale_factor=1.06), run_time=.6)
        self.at("phosphate head")
        headtext = label("phosphate head:\nhydrophilic", 3.7, 1.7, 30, TEAL)
        self.play(FadeIn(headtext), run_time=.4)
        self.at("and two")
        self.play(Indicate(big[0], color=GOLD, scale_factor=1.03), run_time=.6)
        self.at("fatty acid tails")
        self.play(FadeIn(label("fatty acid tails:\nhydrophobic", 3.7, -1.1, 30, GOLD)), run_time=.4)
        self.finish()


class S03Bilayer(SpokenScene):
    def construct(self):
        w = Bilayer()
        loose = w.lipids.copy()
        rng = np.random.default_rng(3)
        for l in loose:
            l.rotate(rng.uniform(-.6, .6)).shift([rng.uniform(-.15, .15), rng.uniform(-.6, .6), 0])
        self.add(w.water, w.dots, loose, schematic())
        self.at("Drop phospholipids into water")
        self.play(Transform(loose, w.lipids), FadeIn(w.core), run_time=2.0)
        self.at("and they organize themselves")
        # A sheet curls into an edge-free compartment in the reserved right panel.
        arc = Arc(radius=1.18, start_angle=-PI/2, angle=PI*1.55, color=TEAL, stroke_width=14).move_to([RX, .45, 0])
        self.play(Create(arc), run_time=.55)
        closed = VGroup(Circle(radius=1.24, color=TEAL, stroke_width=7),
                        Circle(radius=1.08, color=GOLD, stroke_width=18),
                        Circle(radius=.91, color=TEAL, stroke_width=7)).move_to([RX, .45, 0])
        self.play(ReplacementTransform(arc, closed), run_time=.65)
        self.play(FadeIn(label("closed bilayer", RX, -1.35, 28)), FadeIn(heading("phospholipid bilayer")), run_time=.35)
        self.at("The hydrophilic heads")
        self.play(Indicate(loose[0][1], color=TEAL, scale_factor=1.08), run_time=.5)
        self.at("watery fluid outside")
        self.play(FadeIn(w.names[0]), run_time=.35)
        self.at("watery cytosol inside")
        self.play(FadeIn(w.names[1]), run_time=.35)
        self.at("The hydrophobic tails")
        self.play(Indicate(loose[4][0], color=GOLD, scale_factor=1.025), run_time=.6)
        self.at("an oily middle")
        self.play(FadeIn(stamp("oily core", LX, 0, GOLD, 30)), run_time=.35)
        self.finish()


class S04Selfseal(SpokenScene):
    def construct(self):
        w = Bilayer()
        self.add(w.all, heading("Bare bilayer"))
        self.at("No chemical stitches")
        note = label("no covalent\nstitches", RX, 1.8, 30)
        self.play(FadeIn(note), run_time=.4)
        self.at("no ATP")
        self.play(FadeIn(label("no ATP", RX, .5, 32)), run_time=.35)
        self.at("Water pushes")
        push = VGroup(Arrow([-3.3, 2.35, 0], [-3.3, 1.85, 0], color=BLUE, buff=0),
                      Arrow([-3.3, -2.35, 0], [-3.3, -1.85, 0], color=BLUE, buff=0))
        self.play(GrowArrow(push[0]), GrowArrow(push[1]), run_time=.55)
        self.play(FadeOut(push), run_time=.3)
        self.at("Poke a tiny hole")
        needle = Polygon([-.4, 2.7, 0], [-.1, 2.7, 0], [-.25, 1.55, 0],
                         stroke_color=WHITE, fill_color=WHITE, fill_opacity=.6)
        self.play(FadeIn(needle), run_time=.25)
        gap = VGroup(w.lipids[7], w.lipids[8], w.lipids[18], w.lipids[19])
        # Nearby intact icons move aside and then back; nothing is chemically cut.
        original = gap.copy()
        self.play(gap[0].animate.shift(LEFT*.2), gap[1].animate.shift(RIGHT*.2),
                  gap[2].animate.shift(LEFT*.2), gap[3].animate.shift(RIGHT*.2), run_time=.45)
        water = Dot([-.25, 1.8, 0], color=BLUE, radius=.12)
        self.add(water)
        self.play(FadeOut(needle), water.animate.move_to([-.25, .25, 0]), run_time=.45)
        self.at("lipids flow back")
        self.play(Transform(gap, original), FadeOut(water), run_time=.9)
        self.play(FadeIn(stamp("reseals on\nits own", RX, -1.4, TEAL, 30)), run_time=.4)
        self.finish()


class S05Watershell(SpokenScene):
    def construct(self):
        w = Bilayer()
        self.add(w.all, heading("The oily core"))
        self.at("That oily core")
        self.play(Indicate(w.core, color=GOLD, scale_factor=1.01), run_time=.7)
        self.at("selective permeability")
        banner = label("selective\npermeability", RX, 2.1, 30)
        self.play(FadeIn(banner), run_time=.4)
        na = particle("Na⁺", RED, -1.5, 2.3, radius=.11, shell=True)
        self.at("Water molecules")
        self.add(na)
        shelltext = label("water shell", RX, .9, 28, BLUE)
        self.at("slight partial charges")
        self.play(FadeIn(label("partial charges", RX, -.05, 26, BLUE)), run_time=.3)
        self.at("cling tightly")
        self.play(FadeIn(shelltext), Indicate(na[0], color=BLUE, scale_factor=1.06), run_time=.6)
        self.at("To enter the core")
        self.play(na.animate.shift(DOWN*.7), run_time=.75)
        self.at("leave its water shell behind")
        self.play(na.animate.shift(UP*.7), run_time=.75)
        self.at("tails offer no charge")
        self.play(FadeIn(label("tails: no\npartial charges", RX, -1.7, 28, GOLD)), run_time=.4)
        o = particle("O₂", GREEN, .25, 2.35)
        self.add(o)
        self.play(o.animate.shift(DOWN*4.6), run_time=1.3, rate_func=linear)
        self.at("so ions stay out")
        self.play(Indicate(na, color=RED, scale_factor=1.025), run_time=.5)
        self.finish()


class S06Nonpolar(SpokenScene):
    def construct(self):
        w, b = Bilayer(), board()
        self.add(w.all, heading("Bare bilayer · no proteins"))
        self.at("Watch four kinds")
        self.play(FadeIn(b), run_time=.6)
        gases = VGroup(particle("O₂", GREEN, -3.5, 2.3),
                       particle("N₂", GREEN, -1.7, 2.3), particle("CO₂", GREEN, .1, 2.3))
        self.at("Small nonpolar gases")
        self.play(FadeIn(gases), run_time=.4)
        self.at("oxygen")
        self.play(gases[0].animate.shift(DOWN*4.6), run_time=1.0, rate_func=linear)
        self.at("nitrogen")
        self.play(gases[1].animate.shift(DOWN*4.6), run_time=.5, rate_func=linear)
        self.at("carbon dioxide")
        self.play(gases[2].animate.shift(DOWN*4.6), run_time=.75, rate_func=linear)
        self.at("dissolve")
        self.play(Indicate(w.core, color=GOLD, scale_factor=1.005), run_time=.6)
        self.at("cross freely")
        self.play(b[1][1].animate.set_opacity(1), run_time=.4)
        self.finish()


class S07Water(SpokenScene):
    def construct(self):
        w, b = Bilayer(), board(1)
        self.add(w.all, b, heading("Bare bilayer · no proteins"))
        water = particle("H₂O", BLUE, -3.6, 2.3)
        ammonia = particle("NH₃", BLUE, -1.6, 2.3)
        extras = VGroup(*[Dot([x, 2.4, 0], radius=.08, color=BLUE) for x in (-2.2, -2.0, .1, .35)])
        self.add(extras, water, ammonia)
        self.at("Water and ammonia")
        self.play(extras.animate.shift(DOWN*.5), run_time=.55)
        self.at("small and uncharged")
        self.play(extras.animate.shift(UP*.5), run_time=.6)
        self.at("cross in small amounts")
        self.play(water.animate.shift(DOWN*4.6), ammonia.animate.shift(DOWN*4.6), run_time=2.1, rate_func=linear)
        self.play(b[2][1].animate.set_opacity(1), run_time=.35)
        self.at("Water moves far slower")
        self.play(FadeIn(label("slower than O₂", LX, -3.22, 28, BLUE)), run_time=.35)
        self.at("water channels")
        c = channel().set_opacity(.55)
        self.play(FadeIn(c), run_time=.3)
        tag = label("water channels\nspeed H₂O", RX, -3.0, 26, BLUE)
        self.play(FadeIn(tag), run_time=.3)
        self.at("it up", lead=-.15)
        self.play(FadeOut(c), FadeOut(tag), run_time=.4)
        self.finish()


class S08LargeIons(SpokenScene):
    def construct(self):
        w, b = Bilayer(), board(2)
        self.add(w.all, b, heading("Bare bilayer · no proteins"))
        gl = particle("glucose", ORANGE, -2.2, 2.3, glucose=True)
        self.add(gl)
        self.at("Large polar molecules")
        self.play(gl.animate.shift(DOWN*.65), run_time=.75)
        self.at("cannot slip past")
        self.play(gl.animate.shift(UP*.65), run_time=.55)
        self.at("Charged ions")
        self.play(FadeOut(gl), run_time=.25)
        ions = VGroup(*[particle(n, RED, x, 2.3, radius=.11, shell=True)
                          for n, x in (("Na⁺", -3.05), ("K⁺", -1.2), ("Cl⁻", .6))])
        self.play(FadeIn(ions), run_time=.35)
        self.at("blocked even more strongly")
        self.play(ions.animate.shift(DOWN*.5), run_time=.3)
        self.play(ions.animate.shift(UP*.5), run_time=.35)
        self.play(FadeIn(stamp("strongly blocked", LX, -2.45, RED, 28)), run_time=.3)
        self.at("Both need embedded proteins")
        self.play(b[3][1].animate.set_opacity(1), run_time=.45)
        self.finish()


class S09PredictQuestion(SpokenScene):
    def construct(self):
        w, h, ps, title, slots, q = prediction()
        self.add(w.all, h, title, slots)
        self.at("Four particles approach")
        self.play(FadeIn(ps), run_time=.8)
        self.at("nitrogen gas")
        self.play(Indicate(ps[0], scale_factor=1.05), run_time=.4)
        self.at("water")
        self.play(Indicate(ps[1], scale_factor=1.05), run_time=.3)
        self.at("glucose")
        self.play(Indicate(ps[2], scale_factor=1.05), run_time=.3)
        self.at("potassium ion")
        self.play(Indicate(ps[3], scale_factor=1.05), run_time=.45)
        self.at("Rank them from fastest")
        self.play(FadeIn(q), run_time=.5)
        self.finish()


class S10PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        w, h, ps, title, slots, q = prediction()
        self.add(w.all, h, ps, title, slots, q)
        self.wait(5)


class S11PredictReveal(SpokenScene):
    def construct(self):
        w, h, ps, title, slots, q = prediction()
        self.add(w.all, h, ps, title, slots, q)
        self.at("Nitrogen gas finishes first")
        self.play(FadeOut(q), FadeOut(slots[0][2]), run_time=.2)
        self.play(ps[0].animate.shift(DOWN*4.65), run_time=.9, rate_func=linear)
        self.play(ps[0].animate.move_to([4.5, 1.9, 0]), run_time=.6)
        self.at("Water comes second")
        self.play(ps[1].animate.shift(DOWN*4.65), run_time=1.65, rate_func=linear)
        self.play(ps[1].animate.move_to([4.5, .72, 0]), run_time=.6)
        self.at("Large polar glucose")
        self.play(ps[2].animate.shift(DOWN*.55), run_time=.4)
        self.play(ps[2].animate.move_to([4.5, -.46, 0]), run_time=.7, path_arc=-.25)
        self.at("The charged potassium ion")
        self.play(ps[3].animate.shift(DOWN*.45), run_time=.3)
        self.play(ps[3].animate.shift(UP*.45), run_time=.3)
        self.play(FadeOut(slots[3][2]), ps[3].animate.move_to([4.5, -2.02, 0]), run_time=.8)
        self.at("far behind in last place")
        self.play(FadeIn(label("polarity and charge first; size second", .2, -3.1, 28)), run_time=.4)
        self.finish()


class S12ChargeVsSize(SpokenScene):
    def construct(self):
        w = Bilayer()
        self.add(w.all, heading("Charge outweighs size"))
        # Comparison panel deliberately has no proportional rate bars.
        na = particle("Na⁺", RED, 3.0, 2.2, radius=.16)
        water = particle("H₂O", BLUE, 4.8, 2.2, radius=.224)
        self.add(na, water)
        self.at("Size is not the main filter")
        self.play(FadeIn(label("radius", RX, 2.9, 26)), run_time=.4)
        self.at("A sodium ion is smaller")
        radii = VGroup(label("~1.0 Å", 3.25, 1.52, 26, RED), label("~1.4 Å", 5.05, 1.52, 26, BLUE))
        self.play(FadeIn(radii), run_time=.4)
        cross = particle("H₂O", BLUE, -1.5, 2.3, radius=.20)
        blocked = particle("Na⁺", RED, -3.6, 2.3, radius=.11)
        self.add(cross, blocked)
        self.at("yet water crosses")
        self.play(cross.animate.shift(DOWN*4.6), blocked.animate.shift(DOWN*.35), run_time=.8)
        self.play(blocked.animate.shift(UP*.35), run_time=.25)
        self.at("billions of times faster")
        bil = lines("H₂O: billions", "of times faster", x=RX, y=.45, size=27, color=BLUE)
        self.play(FadeIn(bil), run_time=.35)
        ms = lines("if H₂O took 1 ms,", "Na⁺: weeks to >1 yr", x=RX, y=-1.25, size=24)
        self.play(FadeIn(ms), run_time=.35)
        self.at("Compare nonpolar indole")
        # Replace, rather than shrink, the first comparison to keep labels readable.
        oldpanel = VGroup(na, water, radii, bil, ms, *[m for m in self.mobjects if isinstance(m, Text) and m.get_x()>2])
        self.play(FadeOut(oldpanel), FadeOut(cross), FadeOut(blocked), run_time=.3)
        ind = stamp("indole", -2.9, 2.4, GREEN, 26)
        trp = stamp("tryptophan", -.1, 2.4, RED, 26)
        self.play(FadeIn(ind), FadeIn(trp), run_time=.35)
        self.play(FadeIn(label("indole\nnonpolar", RX, 2.1, 28, GREEN)), run_time=.3)
        self.at("charged amino acid tryptophan")
        self.play(FadeIn(lines("tryptophan", "+ / − charges", x=RX, y=.62, size=28, color=RED)), run_time=.4)
        self.at("Their weights differ")
        self.play(FadeIn(label("weight <2× apart", RX, -.7, 26)), run_time=.4)
        self.at("yet indole crosses")
        self.play(ind.animate.shift(DOWN*4.7), trp.animate.shift(DOWN*.25), run_time=.75)
        self.play(trp.animate.shift(UP*.25), run_time=.2)
        self.at("roughly a thousand times faster")
        self.play(FadeIn(label("indole\n~1,000× faster", RX, -2.1, 28, GREEN)), run_time=.4)
        self.finish()


class S13Misconception(SpokenScene):
    def construct(self):
        w = Bilayer()
        self.add(w.all, heading("What does the sorting?"))
        mesh = VGroup(*[Line([x, -1.75, 0], [x, 1.75, 0], color=GREY, stroke_width=2) for x in np.arange(-5.8, 1.7, .5)],
                      *[Line([-5.8, y, 0], [1.7, y, 0], color=GREY, stroke_width=2) for y in np.arange(-1.75, 1.8, .5)])
        self.at("a plasma membrane")
        self.play(FadeIn(mesh), run_time=.5)
        self.at("not a window screen")
        self.play(FadeIn(label("not a\nsize sieve", RX, 1.55, 32, RED)), run_time=.4)
        self.at("A screen sorts by size")
        strike = Line([-5.6, -1.5, 0], [1.4, 1.5, 0], color=RED, stroke_width=6)
        self.play(Create(strike), run_time=.45)
        self.play(FadeOut(mesh, shift=DOWN*.1), FadeOut(strike), run_time=.5)
        self.at("A bare lipid sheet")
        self.play(FadeIn(label("polarity\nand charge", RX, -.2, 30)), run_time=.4)
        self.at("while proteins open")
        c = channel()
        self.play(FadeIn(c), FadeOut(w.lipids[9]), FadeOut(w.lipids[20]), run_time=.45)
        na = particle("Na⁺", RED, XS[9], 2.25, radius=.11)
        self.add(na)
        self.play(FadeIn(label("selective\nprotein door", RX, -2.1, 28, TEAL)), run_time=.35)
        self.play(na.animate.shift(DOWN*4.6), run_time=1.35, rate_func=linear)
        self.finish()


class S14Idea(SpokenScene):
    def construct(self):
        w, c = Bilayer(gap=(9,)), channel()
        self.add(w.all, c, heading("The rule to keep"))
        o = particle("O₂", GREEN, -3.6, 2.25)
        water = particle("H₂O", BLUE, -1.65, 2.25)
        self.add(o, water)
        self.at("Here is the rule")
        self.play(FadeIn(label("charge\nand polarity", RX, 1.4, 32)), run_time=.4)
        self.at("welcomes small nonpolar gases")
        self.play(o.animate.shift(DOWN*4.55), run_time=1.25, rate_func=linear)
        self.at("slows polar molecules")
        self.play(water.animate.shift(DOWN*4.55), run_time=2.2, rate_func=linear)
        self.at("Charge blocks crossing")
        self.play(FadeIn(label("size comes\nsecond", RX, -.55, 30)), run_time=.45)
        sentence = label("Charge and polarity decide first; size comes second.", 1.3, -3.42, 30)
        self.play(FadeIn(sentence), run_time=.5)
        self.at("Ions and large polar molecules")
        gl = particle("glucose", ORANGE, -1.0, 2.45, glucose=True)
        na = particle("Na⁺", RED, XS[9], 2.08, radius=.11)
        self.play(FadeIn(gl), FadeIn(na), run_time=.45)
        self.at("need a protein door")
        self.play(Indicate(c, color=TEAL, scale_factor=1.025),
                  FadeIn(label("protein door", RX, -2.1, 28, TEAL)), run_time=.5)
        self.finish()


class S15End(EndCard):
    LINE = "Charge and polarity decide what crosses; size comes second."
