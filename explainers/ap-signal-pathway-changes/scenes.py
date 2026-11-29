"""Break a Link: a carried, schematic five-switch cell.

The only quantitative curves are exact solutions of dc/dt = on - off*c.
Rates and time are illustrative arbitrary units, not measured cell kinetics.
Geometry and text helpers follow ap-chi-square; concept colours follow CHAPTERS.
"""
from bp_style import *

ORANGE = "#F29E4C"
PURPLE = "#B58AE6"
DIM = "#58606E"
XS = (-3.85, -1.35, 1.1, 3.5, 5.65)
Y = 1.4


def label(s, x, y, size=28, color=TEXT):
    return T(s, size=size, color=color, line_spacing=.8).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    box = RoundedRectangle(width=t.width+.5, height=t.height+.35,
                           corner_radius=.13, color=color, fill_color=BG,
                           fill_opacity=1, stroke_width=2).move_to(t)
    return VGroup(box, t)


def fracture(x, y):
    return VMobject(color=RED, stroke_width=7).set_points_as_corners(
        [[x-.22, y+.54, 0], [x+.09, y+.19, 0], [x-.12, y-.08, 0],
         [x+.22, y-.48, 0]])


def receptor(x=XS[0], y=Y, active=False, dim=False):
    c = DIM if dim else TEAL
    # A pocket, transmembrane stem and hinged intracellular cartoon domain.
    pocket = Arc(radius=.47, start_angle=PI/2, angle=PI, color=c,
                 stroke_width=10).move_to([x-.4, y, 0])
    stem = RoundedRectangle(width=.36, height=1.65, corner_radius=.12,
                            color=c, fill_color=c, fill_opacity=.4,
                            stroke_width=3).move_to([x+.05, y, 0])
    inner = Polygon([x+.23, y+.32, 0], [x+.78, y+(.55 if active else .15), 0],
                    [x+.8, y-(.1 if active else .35), 0], [x+.23, y-.32, 0],
                    color=c, fill_color=c, fill_opacity=.35, stroke_width=3)
    return VGroup(pocket, stem, inner)


def switch(x, y=Y, active=False, output=False, relay=False):
    c = (GREEN if output else ORANGE) if active else DIM
    box = RoundedRectangle(width=1.35, height=1.15, corner_radius=.2,
                            color=c, fill_color=c, fill_opacity=.26 if active else .09,
                            stroke_width=4).move_to([x, y, 0])
    if relay:
        bars = VGroup(*[Rectangle(width=.2,height=.48,color=c,fill_color=c,
                                  fill_opacity=.8 if active else .12,stroke_width=2)
                        .move_to([x+dx,y,0]) for dx in (-.36,0,.36)])
        return VGroup(box,bars)
    return box


def toxin():
    return Polygon([-.38, -.2, 0], [.38, -.2, 0], [.2, .25, 0], [-.2, .25, 0],
                   color=PURPLE, fill_color=PURPLE, fill_opacity=.8).move_to([XS[1], 2.27, 0])


class Trace:
    def __init__(self, known=True):
        self.x0, self.x1, self.y0, self.y1 = .15, 6.12, -2.62, -.67
        self.axes = VGroup(Line(self.pt(0, 0), self.pt(8, 0), color=TEXT, stroke_width=2),
                           Line(self.pt(0, 0), self.pt(0, 2.25), color=TEXT, stroke_width=2))
        self.names = VGroup(label("cAMP (arbitrary units)", 4.2, -.47, 24),
                            label("time (arbitrary units)", 3.15, -3.02, 22),
                            label("computed (schematic model)", 3.15, -3.49, 22))
        self.base = VGroup(self.axes, self.names) if known else self.axes

    def pt(self, t, c):
        return np.array([self.x0+(self.x1-self.x0)*t/8,
                         self.y0+(self.y1-self.y0)*c/2.25, 0])

    def curve(self, on=1, off=1, c0=0, color=ORANGE, opacity=1):
        # Exact analytical solution; sampled at uniform times, never hand drawn.
        ts = np.linspace(0, 8, 241)
        cs = on/off + (c0-on/off)*np.exp(-off*ts)
        return VMobject(color=color, stroke_width=5, stroke_opacity=opacity).set_points_as_corners(
            [self.pt(t, c) for t, c in zip(ts, cs)])


class World:
    def __init__(self, cell="liver cell", active=(), hormone=False, names=True,
                 plot=True, broken=None, jam=False, off=False, question=False):
        self.membrane = VGroup(*[Line([x, -3.45, 0], [x, 3.05, 0], color=TEXT,
                                     stroke_width=3, stroke_opacity=.65)
                                 for x in (-4.11, -3.7)])
        # The paired lines are a schematic bilayer, not a molecular structure.
        self.head = label(cell + " · schematic", 1.5, 3.24, 28)
        self.outside = label("outside", -5.6, 3.24, 24)
        self.nodes = VGroup(receptor(active=0 in active, dim=jam),
                            *[switch(x, active=i in active, output=i==4,relay=i==3)
                              for i, x in enumerate(XS[1:], 1)])
        self.links = VGroup(*[Arrow([XS[i]+(.9 if i==0 else .72), Y, 0],
                                   [XS[i+1]-.76, Y, 0], buff=.04,
                                   color=DIM, stroke_width=3,
                                   max_tip_length_to_length_ratio=.25) for i in range(4)])
        ns = ("receptor", "G protein", "cAMP\nmaker", "phosphorylation\nchain",
              "salt +\nwater out" if cell=="gut lining cell" else "glucose\nout")
        self.names = VGroup(*[label(s, x, .37, 24) for s,x in zip(ns, XS)])
        self.names[0].move_to([-5.45,-.65,0])
        self.names[2].move_to([XS[2],-.13,0])
        self.ligands = VGroup(*[Dot([x,y,0], radius=.12, color=GOLD)
                               for x,y in [(-4.69,1.4),(-5.7,2.1),(-5.4,.5)]])
        self.halo = Ellipse(width=1.85,height=1.6, color=ORANGE, stroke_width=5,
                           fill_color=ORANGE, fill_opacity=.09).move_to([XS[2],Y,0])
        self.halo.layout_ok = {"outside"}  # cAMP pool deliberately surrounds its maker.
        self.timer = VGroup(Circle(.32, color=BLUE, stroke_width=4),
                            Line(ORIGIN, UP*.23, color=BLUE, stroke_width=4)).move_to([XS[1],2.43,0])
        self.cleaner = RoundedRectangle(width=1.1, height=.65, corner_radius=.15,
                                       color=BLUE, fill_color=BLUE, fill_opacity=.22,
                                       stroke_width=3).move_to([-1.8,-1.27,0])
        self.clean_name = label("clean-up\nenzyme", -1.8,-2.15,26,BLUE)
        self.cap = VGroup(Line([-2.48,-1.05,0],[-1.12,-1.05,0],color=PURPLE,stroke_width=9),
                          Line([-2.48,-1.05,0],[-2.48,-1.48,0],color=PURPLE,stroke_width=7),
                          Line([-1.12,-1.05,0],[-1.12,-1.48,0],color=PURPLE,stroke_width=7))
        self.jam = toxin()
        self.all = VGroup(self.membrane,self.head,self.outside,self.links,self.nodes)
        if names:
            self.all.add(self.names)
        if hormone:
            self.all.add(self.ligands)
        if 2 in active:
            self.all.add(self.halo)
        if broken is not None:
            self.breakmark = fracture(XS[broken]+(.53 if broken==0 else 0),Y)
            self.all.add(self.breakmark)
        if jam:
            self.all.add(self.timer,self.jam)
        if off:
            self.all.add(self.timer,self.cleaner,self.clean_name)
        self.trace = Trace()
        if plot:
            self.all.add(self.trace.base)
        self.questions = VGroup()
        if question:
            for i in range(1,5):
                self.nodes[i].set_stroke(DIM, opacity=.6)
                self.questions.add(label("?", XS[i],Y,42))
            self.nodes[3][1].set_opacity(0)
            self.questions.add(label("?",3.2,-1.55,46))
            self.qcard = label("Predict: cholera jams G protein on.\nNo hormone. What lights up?",0,-3.27,32)
            # Prediction uses the same axes, but withholds their names and curve.
            self.all.remove(self.trace.base)
            self.all.add(self.trace.axes,self.questions,self.qcard,
                         label("no hormone",-5.55,.05,24),
                         label("cholera\ntoxin",-2.55,2.53,24,PURPLE))

    def light(self, scene, i, duration=.45):
        target = receptor(active=True) if i==0 else switch(XS[i],active=True,output=i==4,relay=i==3)
        if i==3:
            scene.play(Transform(self.nodes[i][0],target[0]),run_time=duration*.4)
            scene.play(LaggedStart(*[Transform(a,b) for a,b in zip(self.nodes[i][1],target[1])],
                                  lag_ratio=.4),run_time=duration*.6)
        else:
            scene.play(Transform(self.nodes[i],target),run_time=duration)

    def pool(self, scene, bigger=False):
        if bigger:
            scene.play(self.halo.animate.scale(1.35).set_fill(opacity=.2),run_time=.8)
        else:
            scene.play(FadeIn(self.halo),run_time=.5)

    def glucose(self, thick=False):
        # Schematic release stream, not a concentration or particle count.
        return VGroup(*[Dot([5.2+(j%3)*.36, 2.25+(j//3)*.35,0],
                            radius=.09 if not thick else .14,color=GREEN)
                        for j in range(6 if not thick else 9)])

    def stream(self, scene, thick=False):
        dots = self.glucose(thick)
        scene.play(FadeIn(dots),run_time=.35)
        # A persistent stream through the output, with labels held still.
        for j,d in enumerate(dots):
            d.phase=j/len(dots)
            # Bind the lane for this droplet, avoiding a shared loop closure.
            lane=j%3
            def drift(m,dt,lane=lane):
                m.phase=(m.phase+dt*.28)%1
                m.move_to([5.15+lane*.3,1.98+1.05*m.phase,0])
            d.add_updater(drift)
        return dots


def glow(mob):
    # Slow outline breathing leaves labels still while a sentence lands.
    mob.add_updater(lambda m,dt: m.set_stroke(opacity=.8+.15*np.sin(m._pulse)))
    mob._pulse = 0
    mob.add_updater(lambda m,dt: setattr(m,"_pulse",m._pulse+dt*1.3))


def summary():
    rows = VGroup()
    for k,y in enumerate((2.2,0,-2.2)):
        xs = (-5.3,-3.05,-.8,1.45,3.7)
        nodes = VGroup(receptor(xs[0],y,active=k==2,dim=k==1),
                       *[switch(x,y,active=(k!=0),output=i==4,relay=i==3)
                         for i,x in enumerate(xs[1:],1)])
        arrows = VGroup(*[Arrow([xs[i]+.86,y,0],[xs[i+1]-.76,y,0],buff=.04,
                                color=DIM if k==0 else ORANGE,stroke_width=3)
                          for i in range(4)])
        group = VGroup(arrows,nodes)
        if k==0:
            group.add(fracture(xs[0]+.54,y))
        elif k==1:
            group.add(toxin().move_to([xs[1],y+.8,0]))
        else:
            group.add(Dot([xs[0]-.8,y,0],radius=.12,color=GOLD),
                      Circle(.88,color=ORANGE,stroke_width=4).move_to([xs[2],y,0]),
                      VGroup(Line([-.2,y+.8,0],[.7,y+.8,0],color=BLUE,stroke_width=5),
                             Line([.2,y+.62,0],[.2,y+.98,0],color=PURPLE,stroke_width=8)))
        rows.add(group)
    return rows


class S00Title(TitleCard):
    TITLE = "Break a Link"
    LESSON = "When a Signalling Pathway Changes"

    def construct(self):
        w = World(names=False,plot=False,hormone=True)
        w.all.fade(.45)
        self.add(w.all)
        title = T(self.TITLE,size=54,font=TITLE_FONT).move_to([1,-.8,0])
        lesson = label(self.LESSON,1,-1.7,28)
        rule = Line([-1,-2.3,0],[3,-2.3,0],color=GOLD,stroke_width=4)
        self.play(FadeIn(title),FadeIn(lesson),Create(rule),run_time=.6)
        self.play(w.ligands[1:].animate.shift(DOWN*.12),run_time=1.4,rate_func=linear)


class S01Question(SpokenScene):
    def construct(self):
        membrane = VGroup(*[Line([x,-1.7,0],[x,3.05,0],color=TEXT,stroke_width=3)
                            for x in (-4.11,-3.7)])
        tracks = VGroup()
        for y,active in ((1.8,False),(-.6,True)):
            tracks.add(VGroup(receptor(y=y,dim=active),
                              *[switch(x,y,active=active) for x in XS[1:]],
                              *[Arrow([XS[i]+.85,y,0],[XS[i+1]-.76,y,0],buff=.03,
                                      color=DIM,stroke_width=3) for i in range(4)]))
        dots = VGroup(*[Dot([x,y,0],radius=.13,color=GOLD)
                        for x,y in ((-4.7,1.8),(-5.5,2.1),(-5.7,1.4))])
        self.add(membrane,tracks[0],dots,label("schematic",-5.5,3.3,24))
        self.at("yet nothing happens")
        self.play(FadeIn(label("signal arrives, no response",1,2.88,30)),run_time=.4)
        self.at("Or the cell fires")
        self.play(FadeIn(tracks[1]),run_time=.5)
        self.at("no hormone at all")
        self.play(FadeIn(label("no signal, firing anyway",1,-1.65,30)),run_time=.4)
        self.at("How can changing")
        self.play(FadeIn(label("One altered protein,\nopposite errors?",0,-2.85,40)),run_time=.5)
        self.finish()


class S02Responses(SpokenScene):
    def construct(self):
        w = World(cell="cellular responses",names=False,plot=False)
        self.add(w.all)
        # Three large output cartoons occupy the lower half, one at a time.
        enzyme = VGroup(RoundedRectangle(width=2.6,height=1.35,corner_radius=.4,
                                          color=GREEN,fill_color=GREEN,fill_opacity=.2),
                        *[Dot([1.8+j*.45,0,0],radius=.15,color=GREEN) for j in range(3)])
        enzyme.move_to([1.5,-1.3,0])
        self.at("First")
        self.play(FadeIn(enzyme),run_time=.6)
        self.at("Some flip existing")
        self.play(Rotate(enzyme[0],angle=TAU),run_time=.8)
        self.at("within seconds")
        caption = label("existing proteins: seconds",1.5,-2.8,30,GREEN)
        self.play(FadeIn(caption),run_time=.4)
        self.at("liver cells releasing glucose")
        self.play(FadeIn(label("glucose",4.5,-1.3,28,GREEN)),run_time=.4)
        self.at("Others")
        self.remove(enzyme,caption)
        # Remove the preceding output name with its drawing.
        self.remove(*[m for m in self.mobjects if isinstance(m,Text) and m.text=="glucose"])
        fruit = VGroup(Circle(.77,color=GREEN,fill_color=GREEN,fill_opacity=.4).move_to([3.3,-1.35,0]),
                       Rectangle(width=2.6,height=.4,color=GREEN,fill_color=GREEN,
                                 fill_opacity=.35).move_to([-.1,-1.35,0]),
                       Line([3.3,-.6,0],[3.3,-.35,0],color=GREEN,stroke_width=5),
                       Polygon([3.3,-.66,0],[2.95,-.5,0],[3.22,-.48,0],
                               [3.5,-.41,0],[3.48,-.65,0],color=GREEN,
                               fill_color=GREEN,fill_opacity=1))
        self.play(FadeIn(fruit),run_time=.6)
        self.at("switch genes on or off")
        self.play(fruit[1].animate.set_fill(opacity=.85),run_time=.5)
        self.at("changing traits")
        caption = label("gene expression: alters traits",1.5,-2.8,30,GREEN)
        self.play(FadeIn(caption),run_time=.4)
        self.at("ripening fruit")
        self.play(fruit[0].animate.set_fill(opacity=1),run_time=.5)
        self.at("Still others")
        self.remove(fruit,caption)
        cell = Circle(.95,color=GREEN,fill_color=GREEN,fill_opacity=.15).move_to([1.5,-1.4,0])
        self.play(FadeIn(cell),run_time=.5)
        fragments = VGroup(*[Circle(.3,color=GREEN,fill_color=GREEN,fill_opacity=.25)
                             .move_to([x,y,0]) for x,y in ((.7,-1.1),(1.6,-1.9),(2.4,-1.1))])
        self.at("trigger apoptosis")
        self.play(ReplacementTransform(cell,fragments),run_time=.7)
        self.at("orderly cell")
        self.play(FadeIn(label("apoptosis: orderly dismantling",1.5,-2.8,30,GREEN)),run_time=.4)
        self.finish()


class S03CellTypes(SpokenScene):
    def construct(self):
        self.add(VGroup(*[Line([x,-3.2,0],[x,3.2,0],color=TEXT,stroke_width=3)
                          for x in (-4.11,-3.7)]),label("schematic",-5.6,3.3,24))
        signal = Dot([-5.6,0,0],radius=.22,color=GOLD)
        receptors = VGroup(*[receptor(y=y,active=i>0) for i,y in enumerate((2.15,0,-2.15))])
        fan = VGroup(*[Arrow(signal.get_center(),[-4.65,y,0],buff=.3,color=GOLD)
                       for y in (2.15,0,-2.15)])
        self.add(signal,receptors,fan)
        self.at("One hormone")
        self.play(FadeIn(label("epinephrine",-5.5,-3.15,24,GOLD)),run_time=.5)
        for phrase,y,s in (("Epinephrine",2.15,"liver: release glucose"),
                           ("speeds the heart",0,"heart: faster beat"),
                           ("and relaxes",-2.15,"airways: relax muscle")):
            self.at(phrase)
            block = RoundedRectangle(width=5.3,height=1.25,corner_radius=.2,
                                     color=GREEN,fill_color=GREEN,fill_opacity=.2).move_to([1,y,0])
            self.play(FadeIn(block),run_time=.4)
            self.play(FadeIn(label(s,1,y,30,GREEN)),run_time=.35)
        self.at("Each cell type")
        self.play(FadeIn(label("different receptors + targets",1,3.25,30)),run_time=.45)
        self.at("downstream targets")
        self.play(FadeOut(Group(*self.mobjects)),run_time=.4)
        self.add(World(names=False,plot=False).all)
        self.finish()


class S04Normal(SpokenScene):
    def construct(self):
        w = World(names=False,hormone=False)
        self.add(w.all)
        self.at("Watch a liver cell")
        dot = Dot([-5.6,1.4,0],radius=.14,color=GOLD)
        self.add(dot)
        self.play(dot.animate.move_to([-4.69,1.4,0]),run_time=1)
        self.at("The hormone fits")
        self.play(FadeIn(label("epinephrine",-5.35,2.3,24,GOLD)),run_time=.4)
        self.at("and reshapes")
        w.light(self,0)
        self.play(FadeIn(w.names[0]),run_time=.3)
        self.at("That activates")
        w.light(self,1)
        self.play(FadeIn(w.names[1]),run_time=.3)
        self.at("and raises")
        w.light(self,2,.35)
        w.pool(self)
        self.play(FadeIn(w.names[2]),Create(w.trace.curve()),run_time=.9)
        self.at("A phosphorylation")
        w.light(self,3,.35)
        self.play(FadeIn(w.names[3]),run_time=.3)
        self.at("then releases")
        w.light(self,4,.3)
        w.stream(self)
        self.play(FadeIn(w.names[4]),run_time=.3)
        self.finish()


class S05OffSteps(SpokenScene):
    def construct(self):
        w = World(active=range(5),hormone=True)
        curve = w.trace.curve()
        released = w.glucose()
        self.add(w.all,curve,released)
        self.at("Every step")
        self.play(FadeIn(w.timer),run_time=.5)
        self.at("One reaction turns it on")
        self.play(Indicate(w.nodes[1],color=ORANGE,scale_factor=1.06),run_time=.8)
        self.at("an off switch")
        self.play(FadeIn(w.cleaner),run_time=.5)
        self.at("The G protein carries")
        self.play(FadeIn(label("G-protein\ntimer",-2.5,2.7,24,BLUE)),
                  Rotate(w.timer[1],angle=-TAU,about_point=w.timer[0].get_center()),run_time=.9)
        self.at("a clean")
        self.play(FadeIn(w.clean_name),run_time=.35)
        self.play(w.ligands.animate.shift(LEFT*.7),FadeOut(w.halo),FadeOut(released),
                  Transform(curve,w.trace.curve(on=0,c0=1)),run_time=1.3)
        self.play(*[Transform(w.nodes[i], receptor() if i==0 else switch(XS[i],relay=i==3))
                    for i in range(5)],run_time=.6)
        self.finish()


class S06BrokenInside(SpokenScene):
    def construct(self):
        w = World(broken=0)
        self.add(w.all,w.trace.curve(on=0))
        self.at("Now break one link")
        self.play(Indicate(w.breakmark,color=RED),run_time=.6)
        self.at("A mutation")
        self.play(FadeIn(label("broken inside\ndomain",-1.8,-1.3,30,RED)),run_time=.5)
        self.at("Epinephrine still binds")
        self.play(FadeIn(w.ligands),run_time=.6)
        self.at("even in a flood")
        swarm = VGroup(*[Dot([-5.85+(j%3)*.5,.15+(j//3)*.52,0],radius=.12,color=GOLD)
                         for j in range(9)])
        self.play(FadeIn(swarm),run_time=.7)
        self.at("Yet every switch")
        self.play(FadeIn(label("binding alone\ncannot pass\nthe signal",-1.8,-2.85,28,RED)),run_time=.5)
        self.finish()


class S07DownstreamBreak(SpokenScene):
    def construct(self):
        w = World(broken=0)
        flat = w.trace.curve(on=0)
        self.add(w.all,flat)
        self.at("Move the")
        self.play(w.breakmark.animate.move_to([XS[3],Y,0]),run_time=1.0)
        self.at("a relay enzyme")
        self.play(FadeIn(label("broken relay enzyme",3.5,2.6,28,RED)),run_time=.4)
        self.at("Now the hormone triggers")
        self.play(FadeIn(w.ligands),run_time=.4)
        w.light(self,0)
        self.at("the G protein lights")
        w.light(self,1)
        self.at("and see a MP")
        w.light(self,2,.3)
        w.pool(self)
        self.play(Transform(flat,w.trace.curve()),run_time=.8)
        self.at("Still")
        self.play(Indicate(w.breakmark,color=RED),run_time=.6)
        self.at("stops glucose release")
        self.play(FadeIn(label("cAMP rises;\nno glucose",-1.8,-1.7,30,RED)),run_time=.5)
        self.at("Extra signal upstream")
        swarm = VGroup(*[Dot([-5.7+(j%2)*.55,.05+(j//2)*.58,0],radius=.13,color=GOLD)
                         for j in range(8)])
        self.play(FadeIn(swarm),run_time=.6)
        self.finish()


class S08CholeraQuestion(SpokenScene):
    def construct(self):
        w = World(cell="gut lining cell",plot=False)
        self.add(w.all,w.trace.axes)
        self.at("Mutations")
        self.wait(.4)
        self.at("Now shift to gut lining cells")
        self.play(Indicate(w.names[4],color=GREEN,scale_factor=1.05),run_time=.6)
        self.at("where")
        self.play(FadeIn(label("cAMP controls\nsalt + water movement",3.2,-1.6,30)),run_time=.6)
        self.at("into the gut")
        self.play(FadeIn(w.timer),FadeIn(w.jam,shift=UP*.5),run_time=.6)
        self.at("Cholera toxin")
        self.play(FadeIn(label("cholera\ntoxin",-2.55,2.53,24,PURPLE)),run_time=.4)
        self.at("with no hormone present")
        self.play(FadeOut(Group(*self.mobjects)),run_time=.25)
        prediction = World(cell="gut lining cell",jam=True,question=True)
        self.add(prediction.all)
        self.at("What lights up")
        self.finish()


class S09Predict(Scene):
    def construct(self):
        self.camera.background_color = BG
        w = World(cell="gut lining cell",jam=True,question=True)
        self.add(w.all)
        w.jam._t = 0
        w.jam.add_updater(lambda m,dt: (setattr(m,"_t",m._t+dt),
                                        m.set_fill(opacity=.8-.3*np.sin(m._t*PI/2.5)**2)))
        self.wait(5)


class S10CholeraReveal(SpokenScene):
    def construct(self):
        w = World(cell="gut lining cell",jam=True,question=True)
        self.add(w.all)
        self.at("Everything")
        self.play(FadeOut(w.questions),FadeOut(w.qcard),run_time=.35)
        for i in range(1,5):
            w.light(self,i,.25)
        self.add(w.trace.names)
        w.pool(self)
        self.at("The jam")
        self.play(Indicate(w.jam,color=PURPLE),run_time=.65)
        self.at("Socia MP stays")
        self.play(Create(w.trace.curve()),run_time=.9)
        note = label("high cAMP,\nno hormone",-1.78,-1.7,28,ORANGE)
        self.play(FadeIn(note),run_time=.4)
        self.at("and salt and water")
        flow = w.stream(self,thick=True)
        self.play(FadeOut(note),run_time=.25)
        self.play(FadeIn(label("stuck active:\nfires with no signal",-1.78,-1.7,28,ORANGE)),run_time=.4)
        self.finish()
        self.wait(1.2)  # the take-home label stays readable after the last word


class S11CleanupBlock(SpokenScene):
    def construct(self):
        w = World(active=range(5),hormone=True,off=True)
        normal = w.trace.curve(color=TEXT,opacity=.45)
        w.all.remove(w.head)
        w.head = label("new liver cell, no toxin · schematic", 1.5, 3.24, 28)
        w.all.add(w.head)
        self.add(w.all,normal)
        self.at("One more break")
        self.wait(.5)
        self.at("Return to the liver cell")
        self.play(Rotate(w.timer[1],angle=-TAU,about_point=w.timer[0].get_center()),run_time=.9)
        self.at("Now a chemical")
        self.play(FadeIn(w.cap,shift=UP*.35),run_time=.6)
        self.at("blocks the cleanup enzyme")
        blocked = label("clean-up\nblocked",-1.8,-2.15,26,PURPLE)
        self.remove(w.clean_name)
        w.all.remove(w.clean_name)
        self.play(FadeIn(blocked),run_time=.4)
        self.at("Production keeps running")
        w.pool(self,bigger=True)
        self.play(Create(w.trace.curve(off=.5)),run_time=1.2)
        self.at("So C -A -MP")
        self.play(FadeIn(label("higher cAMP",4.5,-1.39,26,ORANGE)),run_time=.4)
        self.at("drives a bigger response")
        w.stream(self,thick=True)
        self.finish()


class S12OneRule(SpokenScene):
    def construct(self):
        rows = summary()
        self.add(rows,label("schematic",5.4,3.4,22))
        self.at("Every disruption")
        self.wait(.4)
        self.at("A block step")
        self.play(FadeIn(label("blocked → silent downstream",.3,3.23,28,RED)),run_time=.5)
        self.at("A stuck active step")
        self.play(FadeIn(label("stuck active → fires without signal",.5,1.2,28,ORANGE)),run_time=.5)
        self.at("And blocking an off switch")
        self.play(FadeIn(label("off-switch blocked → bigger or longer",.3,-.88,28,PURPLE)),run_time=.5)
        self.play(FadeIn(label("while signal is present",.3,-3.45,28)),run_time=.4)
        self.finish()


class S13Bridge(SpokenScene):
    def construct(self):
        rows = summary()
        rows.fade(.5)
        self.add(rows,label("schematic",5.4,3.4,22))
        self.at("Changing one protein")
        self.play(FadeIn(label("silence a cell or lock it on",.2,3.25,32)),run_time=.5)
        self.at("depending on what that link does")
        spot = Circle(.78,color=TEAL,stroke_width=4).move_to([-5.7,2.2,0])
        self.play(Create(spot),FadeIn(label("?",-5.7,3.33,38,TEAL)),run_time=.6)
        self.at("Next")
        # Dark-grown seedling is a schematic organism, not a growth-data curve.
        plant = VGroup(Line([5.7,-2.6,0],[5.7,.6,0],color=TEXT,stroke_width=7),
                       Arc(radius=.38,start_angle=0,angle=PI,color=TEXT,stroke_width=7)
                           .move_to([5.32,.6,0]),
                       Ellipse(width=.55,height=.25,color=TEXT,fill_opacity=.4)
                           .move_to([4.96,.55,0]),
                       Line([5.05,-2.6,0],[6.35,-2.6,0],color=GREEN,stroke_width=5))
        self.play(FadeIn(plant,shift=RIGHT*.25),run_time=.8)
        self.play(FadeIn(label("Next: finding the broken link",.2,-3.45,30)),run_time=.5)
        self.finish()


class S14End(EndCard):
    LINE = "Changing one protein can silence a cell or lock it on."
