"""Everything Floats — chapter 2.

Shared colours and membrane geometry follow chapter 1. Typography, stamps,
and affine Plot coordinates follow the chi-square house reference. All cells,
proteins, lipids, wedges and walls are labelled schematic cartoons. The only
quantitative curve is the explicitly computed logistic schematic in s07.
"""
from bp_style import *

ORANGE = "#F29E4C"
PURPLE = "#A78BFA"
LX, RX = -2.2, 4.35
XS = np.linspace(-5.85, 1.45, 11)


def label(s, x, y, size=28, color=TEXT):
    return T(s, size, color).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28, width=None):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=width or t.width+.4, height=t.height+.32,
                         corner_radius=.12, stroke_color=color, stroke_width=1.7,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


def schematic():
    return label("schematic", -5.35, -3.62, 22)


def heading(s):
    return label(s, LX, 3.2, 32)


def fluid():
    g = VGroup(RoundedRectangle(width=8.1, height=5.8, corner_radius=.5,
                               stroke_color=BLUE, stroke_width=0,
                               fill_color=BLUE, fill_opacity=.055).move_to([LX, 0, 0]))
    for i, (x, y) in enumerate(((-5.8, 2.35), (.9, 2.3), (-5.7, -2.3), (.9, -2.4))):
        d = Dot([x, y, 0], radius=.05, color=BLUE).set_opacity(.65)
        d.clock = 0
        def drift(m, dt, x=x, y=y, phase=i):
            m.clock += dt
            m.move_to([x+.08*np.sin(.6*m.clock+phase), y+.035*np.sin(m.clock), 0])
        d.add_updater(drift)
        g.add(d)
    return g


class Cell:
    """Projected spherical cell; tags are surface markers, never molecules."""
    def __init__(self, x=LX, y=0, r=2.4, mixed=False, color=None, motion=True):
        self.center = np.array([x, y, 0.])
        self.body = Circle(r, color=WHITE, stroke_width=2.5,
                           fill_color=BLUE, fill_opacity=.10).move_to(self.center)
        self.tags, self.targets = VGroup(), []
        for ring, n in ((.42, 8), (.73, 12), (.94, 16)):
            for j in range(n):
                a = TAU*(j+.28)/n
                c = color or (RED if np.cos(a) < 0 else GREEN)
                # A permutation of angular positions distributes the original
                # labels around each ring without creating new labels.
                target = a + TAU*((j*4 % n)/n)
                p = target if mixed else a
                d = Dot(self.center+r*ring*np.array([np.cos(p), np.sin(p), 0]),
                        radius=.085 if r>2 else .065, color=c)
                d.drift_angle = target-a
                self.tags.add(d)
                self.targets.append(self.center+r*ring*np.array([np.cos(target), np.sin(target), 0]))
        self.all = VGroup(self.body, self.tags)
        if motion and mixed:
            self.tags.add_updater(lambda m, dt: m.rotate(.012*dt, about_point=self.center))

    def mixing(self):
        return [Rotate(d, angle=d.drift_angle, about_point=self.center) for d in self.tags]


def clock(text="5 min", x=RX, y=2.25):
    rim = Circle(.43, color=WHITE, stroke_width=2).move_to([x-.85, y, 0])
    hands = VGroup(Line([x-.85, y, 0], [x-.85, y+.27, 0], color=WHITE),
                   Line([x-.85, y, 0], [x-.62, y-.1, 0], color=WHITE))
    return VGroup(rim, hands, label(text, x+.42, y, 36), label("37 °C", x, y-.8, 28))


def hypotheses():
    return VGroup(*[stamp(s, RX, y, size=27, width=3.65) for s, y in
                    (("1. new synthesis", .35), ("2. active ATP pulling", -1.0),
                     ("3. passive drift", -2.35))])


def prediction():
    warm = Cell(-4.2, .1, 1.65, mixed=True, motion=False)
    cold = Cell(-.35, .1, 1.65, motion=False)
    halo = Circle(1.92, color=BLUE, stroke_width=13, stroke_opacity=.22,
                  fill_color=BLUE, fill_opacity=.04).move_to(cold.center)
    names = VGroup(label("warm · mixed", -4.2, 2.35, 28),
                   label("chilled hybrid", -.5, 2.35, 28, BLUE),
                   label("37 °C · 40 min", -4.2, -2.3, 24),
                   label("no drugs", -.35, -2.3, 26))
    q = stamp("Predict:\nchilled hybrid.\nMix or\nstay split?", RX, .25, size=36, width=3.6)
    return VGroup(fluid(), halo, warm.all, cold.all, names, schematic()), q


def lipid(x=0, y=0, down=True):
    head = Circle(.19, color=TEAL, stroke_width=2, fill_color=TEAL, fill_opacity=.75)
    tails = VGroup(*[Line([dx, -.16, 0], [dx, -1.42, 0], color=GOLD, stroke_width=4)
                     for dx in (-.085, .085)])
    g = VGroup(tails, head)
    if not down:
        g.rotate(PI, about_point=ORIGIN)
    return g.shift([x, y, 0])


class Bilayer:
    def __init__(self, motion=True, gap=()):
        water = VGroup(*[Rectangle(width=8, height=1.1, stroke_width=0,
                                   fill_color=BLUE, fill_opacity=.075).move_to([LX, y, 0])
                         for y in (2.25, -2.25)])
        core = Rectangle(width=8, height=3.05, stroke_width=0,
                         fill_color=GOLD, fill_opacity=.085).move_to([LX, 0, 0])
        self.lipids = VGroup(*[lipid(x, y, down) for y, down in ((1.6, True), (-1.6, False))
                              for i, x in enumerate(XS) if i not in gap])
        self.names = VGroup(label("outside fluid", -5.0, 2.32, 26, BLUE),
                            label("cytosol", -5.0, -2.32, 26, BLUE))
        self.base = VGroup(water, core, self.lipids)
        self.all = VGroup(self.base, self.names, schematic())
        if motion:
            for i, l in enumerate(self.lipids):
                origin = l.get_center().copy()
                l.clock = 0
                def sway(m, dt, p=origin, phase=i):
                    m.clock += dt
                    m.move_to(p+RIGHT*.045*np.sin(.6*m.clock+phase))
                l.add_updater(sway)


def channel(x=-.75, polar=False):
    body = RoundedRectangle(width=1.4, height=3.85, corner_radius=.24,
                            stroke_color=WHITE, stroke_width=3,
                            fill_color=BG, fill_opacity=1).move_to([x, 0, 0])
    belt = VGroup(*[Line([x+dx, -1.22, 0], [x+dx, 1.22, 0], color=GOLD, stroke_width=10)
                    for dx in (-.59, .59)])
    ends = VGroup(*[Line([x-.50, y, 0], [x+.5, y, 0], color=TEAL, stroke_width=10)
                    for y in (-1.7, 1.7)])
    pore = VGroup(*[Line([x+dx, -1.55, 0], [x+dx, 1.55, 0], color=TEAL, stroke_width=6)
                    for dx in (-.26, .26)])
    return VGroup(body, belt, ends, pore) if polar else VGroup(body)


def sugar(x, y):
    # Geometric recognition tag, with no atom/bond interpretation.
    return VGroup(Line([x,y,0], [x,y+.62,0], color=TEAL, stroke_width=5),
                  Line([x,y+.4,0], [x-.3,y+.76,0], color=TEAL, stroke_width=5),
                  Dot([x-.3,y+.76,0], .10, color=TEAL),
                  Dot([x,y+.65,0], .10, color=TEAL))


def wedges():
    """Cholesterol: each lies in ONE layer, between tails; the TEAL end (its OH) sits beside the heads, the
    PURPLE rings and short tail point to the middle of the membrane."""
    out = VGroup()
    for j, up in ((0, 1), (3, -1), (6, 1), (9, -1)):
        x = (XS[j]+XS[j+1])/2
        out.add(VGroup(Line([x,.62*up,0],[x,.2*up,0],color=PURPLE,stroke_width=6),
                       Polygon([x-.13,1.2*up,0],[x+.13,1.2*up,0],[x+.13,.62*up,0],[x-.13,.62*up,0],
                               color=PURPLE,fill_color=PURPLE,fill_opacity=.85),
                       Dot([x,1.32*up,0],.1,color=TEAL)))
    return out

def wall(x0=-6.2, x1=1.8, y=2.25):
    g = VGroup(*[Line([x0,y+dy,0], [x1,y+dy,0], color=WHITE, stroke_width=3)
                 for dy in (-.22, .22)])
    for x in np.arange(x0+.1, x1-.1, .34):
        g.add(Line([x,y-.25,0], [min(x+.25,x1),y+.25,0], color=WHITE, stroke_width=2))
    return g


class Plot:
    """House reference's affine data-to-frame plotting helper."""
    def __init__(self, box, xr, yr):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr
        self.parts = VGroup(Line(self.pt(xr[0],yr[0]), self.pt(xr[1],yr[0]), color=WHITE),
                            Line(self.pt(xr[0],yr[0]), self.pt(xr[0],yr[1]), color=WHITE))

    def pt(self, x, y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0), 0.])


class S00Title(TitleCard):
    TITLE = "Everything Floats"
    LESSON = "Membrane Structure and Selective Permeability"

    def construct(self):
        self.add(fluid())
        a, b = Cell(-4.1,-.6,1.65,color=RED), Cell(-.3,-.6,1.65,color=GREEN)
        self.add(a.all, b.all)
        title = label(self.TITLE, -.5, 2.65, 50)
        lesson = label("Membrane Structure and\nSelective Permeability", RX, .7, 23)
        self.play(FadeIn(title), FadeIn(lesson), run_time=.4)
        self.play(a.all.animate.shift(UP*.06), b.all.animate.shift(DOWN*.06), run_time=1.6)


class S01Question(SpokenScene):
    def construct(self):
        c = Cell()
        self.add(fluid(), c.all, schematic())
        self.at("Glue a red label")
        self.play(Indicate(c.tags, scale_factor=1.025), run_time=.7)
        self.at("and a green label")
        self.play(c.tags.animate.set_opacity(1), run_time=.3)
        self.at("Would those colors stay put")
        self.play(FadeIn(stamp("Stay split,\nor mix?", RX, .3, size=40, width=3.6)), run_time=.5)
        self.finish()


class S02Fusion(SpokenScene):
    def construct(self):
        self.add(fluid(), schematic())
        mouse, human = Cell(-.5,0,1.5,color=GREEN), Cell(-4.2,0,1.5,color=RED)
        names = VGroup(label("human", -4.2,-1.95,28,RED), label("mouse",-.5,-1.95,28,GREEN))
        self.add(mouse.all,human.all,names)
        self.at("In 1970")
        self.play(FadeIn(label("Frye & Edidin · 1970", RX,2.9,24)), run_time=.4)
        self.at("They fused mouse and human cells")
        self.play(mouse.all.animate.shift(LEFT*.85),human.all.animate.shift(RIGHT*.85),run_time=1.7)
        hybrid = Cell()
        self.play(FadeOut(mouse.all),FadeOut(human.all),FadeOut(names),FadeIn(hybrid.all),run_time=.6)
        self.at("tagging each species")
        notes = VGroup(label("Sendai virus",RX,.6,24),
                       label("fluorescent\nantibody tags",RX,-.4,24),
                       label("a careful design would\nalso stain unfused cells",RX,-1.8,22))
        self.play(FadeIn(notes),run_time=.5)
        self.at("Five minutes later")
        self.play(FadeIn(clock(y=1.85)),run_time=.5)
        self.at("separate halves")
        self.play(Indicate(hybrid.body,scale_factor=1.02),run_time=.5)
        self.finish()


class S03Mixing(SpokenScene):
    def construct(self):
        c = Cell()
        cl = clock()
        self.add(fluid(), c.all, cl, schematic())
        self.at("40 minutes after fusion")
        self.play(Transform(cl,clock("40 min")), *c.mixing(), run_time=2.0, rate_func=linear)
        self.at("over 90")
        self.play(FadeIn(stamp(">90% mixed",LX,-2.85,size=30)),run_time=.5)
        c.tags.add_updater(lambda m,dt:m.rotate(.012*dt,about_point=c.center))
        self.add(label("schematic: drift model",LX,2.75,24))
        cards = hypotheses()
        self.at("Three ideas could explain this")
        self.wait(.5)
        self.at("Maybe the cell built")
        self.play(FadeIn(cards[0]),run_time=.4)
        self.at("Maybe a TP pulled")
        self.play(FadeIn(cards[1]),run_time=.4)
        self.at("Or maybe existing molecules")
        self.play(FadeIn(cards[2]),run_time=.4)
        self.finish()


class S04Inhibitors(SpokenScene):
    def construct(self):
        a, b = Cell(-4.2,.1,1.65,mixed=True), Cell(-.35,.1,1.65)
        cards = hypotheses()
        self.add(fluid(),a.all,b.all,schematic(),cards,
                 label("baseline",-4.2,2.35),label("37 °C · 40 min",LX,-1.95,26))
        self.at("Next in separate tests")
        badge = stamp("protein synthesis\nor ATP blocked\n(separate tests)",-.35,2.65,ORANGE,22,width=3.7)
        self.play(FadeIn(badge),run_time=.5)
        self.at("At body temperature")
        self.play(*b.mixing(),run_time=2.15,rate_func=linear)
        b.tags.add_updater(lambda m,dt:m.rotate(.012*dt,about_point=b.center))
        self.at("That fails to reject the null")
        self.play(FadeIn(stamp("Fail to reject null:\nno clear drug effect",0,-3.05,size=28)),run_time=.5)
        self.at("the data argue against")
        self.play(cards[0].animate.set_opacity(.35),cards[1].animate.set_opacity(.35),run_time=.5)
        self.add(label("argued against",RX,1.3,25))
        self.finish()


class S05PredictQuestion(SpokenScene):
    def construct(self):
        world,q = prediction()
        self.add(world)
        self.at("Now chill")
        self.play(Indicate(world[1],color=BLUE,scale_factor=1.025),run_time=.7)
        self.at("what should happen")
        self.play(FadeIn(q),run_time=.45)
        self.finish()


class S06PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        world,q = prediction()
        # Freeze ambient water at the preceding scene's final draft frame.
        durs = json.loads((Path(os.environ["KX_SCRIPT"]).parent / "audio" / "durations.json").read_text())
        world.update(np.ceil((durs["s05_predict_question"]+.4)*15)/15)
        world.clear_updaters(recursive=True)
        self.add(world,q)
        self.wait(5)


class S07ColdReveal(SpokenScene):
    def construct(self):
        cold = Cell(-4.4,0,1.65)
        halo = Circle(1.92,color=BLUE,stroke_width=12,stroke_opacity=.22).move_to(cold.center)
        self.add(cold.all,halo,schematic(),label("chilled · no drugs",-4.4,2.4,28))
        self.at("Only chilling stopped the mixing")
        self.play(Indicate(cold.body,scale_factor=1.02),run_time=.6)
        p = Plot((-.65,5.95,-1.75,2.2),(0,1),(0,100))
        labs = VGroup(label("cold",-.65,-2.12,26),label("37 °C",5.65,-2.12,26),
                      label("0%",-1.2,-1.75,22),label(">90% mixed",.65,2.65,27),
                      label("computed · schematic S-shaped trend",2.7,-2.8,22),
                      label("Frye & Edidin, 1970",2.7,-3.22,22))
        curve = VMobject(color=WHITE,stroke_width=5)
        curve.set_points_as_corners([p.pt(x,95/(1+np.exp(-8*(x-.5)))) for x in np.linspace(1,0,201)])
        self.at("As temperature fell")
        self.play(Create(p.parts),FadeIn(labs),Create(curve),run_time=2)
        verdict = stamp("Reject null: temperature has an effect",.3,3.25,size=27)
        self.at("rejecting the temperature null")
        self.play(FadeIn(verdict),run_time=.4)
        self.at("Cold slows all chemistry")
        hedge = stamp("Cold slows all\nchemistry",-4.35,-2.65,size=24)
        self.play(FadeIn(hedge),run_time=.45)
        self.at("Together the data fit passive drift")
        self.play(Transform(hedge,stamp("With drug data:\nfits passive drift",-4.35,-2.65,size=24)),run_time=.5)
        self.finish()


class S08MosaicProteins(SpokenScene):
    def construct(self):
        c = Cell()
        self.add(fluid(),c.all,schematic())
        self.at("Zoom into that drifting sheet")
        w = Bilayer(gap=(6,7,8))
        self.remove(self.mobjects[-1])  # replace the schematic label once
        self.play(FadeOut(Group(*list(self.mobjects))),FadeIn(w.all),run_time=2)
        prot = channel(polar=True)
        # Start with the white protein; reveal its matched regions in sequence.
        self.play(FadeIn(prot[0]),run_time=.6)
        self.at("Embedded proteins sit")
        self.play(FadeIn(heading("Fluid mosaic")),run_time=.5)
        self.at("Non polar side groups")
        self.play(FadeIn(prot[1]),run_time=.5)
        self.wait(.35)
        self.play(FadeIn(stamp("nonpolar belt",RX,.4,GOLD,30)),run_time=.4)
        self.at("Polar or charged ends")
        self.play(FadeIn(prot[2]),run_time=.4)
        self.wait(.25)
        self.play(FadeIn(stamp("polar/charged\nends",RX,2.0,TEAL,28)),run_time=.4)
        self.at("or line a channel")
        self.play(FadeIn(prot[3]),run_time=.3)
        self.play(FadeIn(stamp("polar tunnel",RX,-1.4,TEAL,28)),run_time=.35)
        self.finish()


class S09ProteinJobs(SpokenScene):
    def construct(self):
        w = Bilayer(gap=(1,3,6,8))
        w.all.remove(w.names)
        ch = channel(XS[1],True)
        ch.stretch_to_fit_width(.95)
        carrier = RoundedRectangle(width=.85,height=3.7,corner_radius=.35,color=WHITE,
                                   fill_color=BG,fill_opacity=1).move_to([XS[3],0,0])
        receptor = VGroup(RoundedRectangle(width=.65,height=3.5,corner_radius=.2,color=WHITE,
                                           fill_color=BG,fill_opacity=1).move_to([XS[6],0,0]),
                          Arc(radius=.48,start_angle=PI,angle=PI,color=WHITE).move_to([XS[6],1.9,0]))
        gp = RoundedRectangle(width=.6,height=3.7,corner_radius=.2,color=WHITE,
                              fill_color=BG,fill_opacity=1).move_to([XS[8],0,0])
        chains = VGroup(sugar(XS[8],1.85),sugar(1.45,1.8))
        self.add(w.all,ch,carrier)
        self.at("Membrane proteins and surface sugars")
        self.wait(.3)
        self.at("Channels and carriers")
        ion = stamp("Na⁺",XS[1],2.45,RED,24)
        cargo = stamp("glucose",XS[3],2.45,ORANGE,22)
        self.add(ion,cargo)
        self.play(ion.animate.move_to([XS[1],-2.4,0]),carrier.animate.stretch(.7,0),run_time=1.2)
        self.play(cargo.animate.move_to([XS[3],-2.4,0]),carrier.animate.stretch(1/.7,0),run_time=1.1)
        self.play(FadeOut(ion),FadeOut(cargo),FadeIn(label("transport",(XS[1]+XS[3])/2,-2.65,28)),run_time=.3)
        self.add(receptor)
        sig = Triangle(color=TEXT,fill_color=TEXT,fill_opacity=.8).scale(.19).move_to([XS[6],2.75,0])
        self.add(sig)
        self.at("Receptors bind outside signals")
        self.play(sig.animate.move_to([XS[6],1.98,0]),run_time=.7)
        self.play(receptor[0].animate.set_fill(TEAL,opacity=.22),run_time=.35)
        self.add(label("signals",XS[6],-2.65,28))
        self.add(gp,chains)
        self.at("Sugar chains on glycoproteins")
        self.play(chains.animate.shift(RIGHT*.08),run_time=.7,rate_func=there_and_back)
        self.play(FadeIn(label("glycoprotein",RX,2.05,27,TEAL)),
                  FadeIn(label("glycolipid",RX,.95,27,TEAL)),run_time=.5)
        self.at("act as outside name tags")
        self.play(FadeIn(label("name tags",XS[9],-2.65,28)),run_time=.5)
        self.finish()


class S10Cholesterol(SpokenScene):
    def construct(self):
        w = Bilayer()
        self.add(w.all)
        self.at("In vertebrate animal cells")
        self.play(FadeIn(heading("Vertebrate animal cells")),run_time=.45)
        ws = wedges()
        self.at("cholesterol wedges between")
        self.play(FadeIn(ws),run_time=.65)
        self.wait(.25)
        self.play(FadeIn(stamp("cholesterol",RX,2.1,PURPLE,30)),run_time=.4)
        cool = Rectangle(width=4,height=3.8,stroke_width=0,fill_color=BLUE,fill_opacity=.10).move_to([-4.2,0,0])
        heat = Rectangle(width=4,height=3.8,stroke_width=0,fill_color=ORANGE,fill_opacity=.10).move_to([-.2,0,0])
        self.at("In the cold")
        self.play(FadeIn(cool),run_time=.45)
        self.play(FadeIn(label("cold: prevents\ntight packing",RX,.8,27,BLUE)),run_time=.4)
        self.at("In the heat")
        self.play(FadeIn(heat),run_time=.4)
        self.play(FadeIn(label("heat: restrains\ntail motion",RX,-.5,27,ORANGE)),run_time=.4)
        self.at("Cholesterol buffers fluidity")
        self.play(FadeIn(stamp("buffers\nfluidity",RX,-2.0,PURPLE,32)),run_time=.5)
        self.finish()


class S11CellWall(SpokenScene):
    def construct(self):
        w = Bilayer()
        w.all.remove(w.names)
        self.add(w.all)
        self.at("Animal cells end at the plasma membrane")
        self.play(FadeIn(label("plasma membrane",RX,-.4,28)),run_time=.45)
        mesh = wall()
        self.at("Plants fungi and most bacteria and archaea")
        self.play(Create(mesh),run_time=1.0)
        group = VGroup(label("plants · fungi\nmost bacteria\n& archaea",RX,2.2,26),
                       label("cell wall",0,3.15,30))
        self.play(FadeIn(group),run_time=.5)
        plant = RoundedRectangle(width=.8,height=.65,corner_radius=.06,color=WHITE).move_to([3.75,.8,0])
        bacterium = RoundedRectangle(width=.85,height=.4,corner_radius=.2,color=WHITE).move_to([4.9,.8,0])
        self.add(plant,bacterium)
        self.at("The wall holds shape")
        self.play(Indicate(mesh,scale_factor=1.01),run_time=.5)
        blob = Circle(.34,color=TEXT,fill_color=TEXT,fill_opacity=.25).move_to([-2.1,3.25,0])
        water = Dot([-4.5,3.0,0],.09,color=BLUE)
        solute = Dot([-3.6,3,0],.07,color=BLUE)
        self.add(blob,water,solute)
        self.at("blocks some large particles")
        self.play(blob.animate.move_to([-2.1,2.9,0]),water.animate.move_to([-4.5,1.95,0]),
                  solute.animate.move_to([-3.6,1.95,0]),run_time=.7)
        self.at("Inside the membrane still chooses")
        ion = Dot([-.6,1.95,0],.095,color=RED)
        self.add(ion, label("Na⁺",RX,-1.1,26,RED))
        self.play(ion.animate.shift(DOWN*.18),run_time=.45)
        self.play(ion.animate.shift(UP*.18),run_time=.45)
        self.play(FadeIn(stamp("membrane still\ncontrols ions",RX,-2.1,size=27)),run_time=.4)
        self.finish()


def bacterium(x, r=1.15):
    membrane = Ellipse(width=2*r,height=3.05,color=TEAL,stroke_width=4,
                       fill_color=BLUE,fill_opacity=.10).move_to([x,0,0])
    shell = DashedVMobject(Ellipse(width=2*r+.38,height=3.45,color=WHITE,stroke_width=5),
                          num_dashes=30,dashed_ratio=.88).move_to([x,0,0])
    return membrane,shell


def water_arrows(x, balanced=False):
    if balanced:
        return VGroup(Arrow([x-2,.4,0],[x-1.35,.4,0],color=BLUE,buff=0,stroke_width=4),
                      Arrow([x-1.35,-.4,0],[x-2,-.4,0],color=BLUE,buff=0,stroke_width=4),
                      Arrow([x+2,-.4,0],[x+1.35,-.4,0],color=BLUE,buff=0,stroke_width=4),
                      Arrow([x+1.35,.4,0],[x+2,.4,0],color=BLUE,buff=0,stroke_width=4))
    return VGroup(*[Arrow([x+dx*2.6,y,0],[x+dx*1.55,y,0],color=BLUE,buff=0,stroke_width=6)
                    for dx in (-1,1) for y in (-.7,.7)])


class S12Lysis(SpokenScene):
    def construct(self):
        a, aw = bacterium(-3.35)
        b, bw = bacterium(3.35)
        self.add(a,aw,b,bw,schematic())
        self.at("Penicillin stops a growing bacterium")
        badge = stamp("penicillin blocks wall building",0,3.25,ORANGE,29)
        self.play(FadeIn(badge),run_time=.4)
        sparse = []
        for x in (-3.35,3.35):
            sparse.append(DashedVMobject(Ellipse(width=3.3,height=3.9,color=WHITE,stroke_width=3),
                                          num_dashes=12,dashed_ratio=.38).move_to([x,0,0]))
        self.play(a.animate.scale(1.13),b.animate.scale(1.13),Transform(aw,sparse[0]),
                  Transform(bw,sparse[1]),run_time=1.6)
        self.at("Placed in fresh water")
        self.play(FadeIn(label("dilute fresh water",-3.35,2.55,28,BLUE)),run_time=.4)
        inward = water_arrows(-3.35)
        self.at("it takes in water by osmosis")
        self.play(FadeIn(inward),FadeIn(label("osmosis",-3.35,-2.5,30,BLUE)),run_time=.5)
        self.at("With no wall pushing back")
        self.play(FadeOut(aw),run_time=.5)
        self.play(Transform(a,Circle(1.85,color=TEAL,stroke_width=4,fill_color=BLUE,fill_opacity=.12)
                            .move_to([-3.35,0,0])),run_time=1.5)
        self.at("swells and bursts")
        burst = VGroup(*[Line([-3.35+1.85*np.cos(t),1.85*np.sin(t),0],
                               [-3.35+2.12*np.cos(t),2.12*np.sin(t),0],color=TEAL,stroke_width=5)
                          for t in np.linspace(0,TAU,12,endpoint=False)])
        self.play(FadeOut(a),FadeOut(inward),FadeIn(burst),run_time=.35)
        self.add(label("osmotic lysis",-3.35,-3.05,28))
        self.at("In a matched sugar solution")
        self.play(FadeIn(label("matched sugar solution",3.35,2.55,28,ORANGE)),FadeOut(bw),
                  Transform(b,Circle(1.45,color=TEAL,stroke_width=4,fill_color=BLUE,fill_opacity=.12)
                            .move_to([3.35,0,0])),run_time=.7)
        self.at("water stays balanced")
        self.play(FadeIn(water_arrows(3.35,True)),run_time=.5)
        self.at("so the cell survives")
        self.play(FadeIn(label("survives",3.35,-2.5,30)),run_time=.4)
        self.finish()


class S13Idea(SpokenScene):
    def construct(self):
        w = Bilayer(gap=(6,7,8))
        w.all.remove(w.names)
        prot = channel(-.75,True)
        self.add(w.all,prot)
        self.at("So a plasma membrane is a fluid mosaic")
        self.play(FadeIn(heading("Drifting lipids · matched proteins")),run_time=.5)
        self.at("Cholesterol buffers fluidity")
        ws = wedges()
        ws.remove(ws[2])
        animal = label("vertebrate animal cells",RX,2.5,24)
        chain = sugar(1.45,1.8)
        self.play(FadeIn(ws),FadeIn(animal),FadeIn(chain),run_time=.6)
        self.at("Outside many other cells")
        # Transform the carried cross-section into the left recap pane.
        w.all.clear_updaters(recursive=True)
        left = VGroup(w.base,prot,ws,chain)
        self.play(left.animate.scale(.75).move_to([-3.4,.0,0]),
                  animal.animate.move_to([-3.4,2.45,0]),run_time=.6)
        self.add(label("many other cells",3.45,2.55,27))
        # Right: an intact membrane braced by the white wall.
        membrane = Circle(1.78,color=TEAL,stroke_width=4,fill_color=BLUE,fill_opacity=.10).move_to([3.45,0,0])
        shell = VGroup(Circle(1.97,color=WHITE,stroke_width=4),
                       DashedVMobject(Circle(2.1,color=WHITE,stroke_width=5),num_dashes=28)).move_to([3.45,0,0])
        arrows = VGroup(Arrow([2.6,0,0],[1.72,0,0],color=BLUE,buff=0),
                        Arrow([4.3,0,0],[5.18,0,0],color=BLUE,buff=0))
        self.play(FadeIn(membrane),FadeIn(shell),FadeIn(arrows),run_time=.55)
        self.at("a cell wall holds shape")
        self.play(FadeIn(label("cell wall",3.45,-2.3,28)),run_time=.4)
        line = label("Fluid parts drift and sort; outside, a wall resists bursting.",0,-3.05,30)
        self.play(FadeIn(line),run_time=.5)
        self.finish()


class S14End(EndCard):
    LINE = "Fluid membrane parts sort cargo; a cell wall resists bursting."
