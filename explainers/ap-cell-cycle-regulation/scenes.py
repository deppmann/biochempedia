"""The Engine and the Brakes — chapter 1.

Shared geometry matches chapter-2/scenes.py: C=(-4.35,0), R=2.20;
phase anchors 55/-35/-115/170 degrees, gates 20/-145/140 degrees.
CHAPTERS.md already records the shared colour map. Biological drawings are
schematics. Plot's affine helper is reused from ap-chi-square/scenes.py.
The only plotted model is the explicit periodic sawtooth/threshold below;
no empirical concentrations or units are implied. No molecular structures.
"""
from bp_style import *
import math

WHITE = "#FFFFFF"
BLUE = "#5B9BD5"
GREEN = "#4CAF78"
RED = "#E05A5A"
ORANGE = "#E8833A"
PURPLE = "#A87BD6"
C = np.array([-4.35, 0., 0.])
R = 2.20


def label(s, x, y, size=28, color=TEXT):
    return T(s, size, color).move_to([x, y, 0])


def lines(ss, x, y, size=32, color=TEXT, buff=.20):
    return VGroup(*[T(s, size, color) for s in ss]).arrange(DOWN, buff=buff).move_to([x,y,0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    box = RoundedRectangle(width=t.width+.44, height=t.height+.36,
        corner_radius=.12, color=color, stroke_width=2,
        fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(box,t)


def breathe(m, amount=.016):
    m._bt, m._bs = 0., 1.
    def update(q,dt):
        q._bt += dt
        s = 1 + amount*math.sin(q._bt*1.5)
        q.scale(s/q._bs)
        q._bs = s
    m.add_updater(update)
    return m


def chromatid(x=0,y=0,h=.6,color=WHITE):
    # A rod cartoon, never a DNA/molecular drawing.
    return Line([x-.06,y-h/2,0],[x+.06,y+h/2,0],color=color,stroke_width=6)


def chromosome(x=0,y=0,h=.65,color=WHITE):
    return VGroup(chromatid(x-.09,y,h,color),chromatid(x+.09,y,h,color))


def cell(x=0,y=0,r=.65,copies=False):
    membrane=Ellipse(width=2*r,height=2.14*r,color=WHITE,stroke_width=3,
                      fill_color=WHITE,fill_opacity=.045)
    dna=VGroup(*[chromosome(q,0,.55) if copies else chromatid(q,0,.55)
                 for q in [-.25,.20]]).scale(r*.68)
    g=VGroup(membrane,dna).move_to([x,y,0])
    g.membrane,g.dna=membrane,dna
    return g


class Cycle(VGroup):
    def __init__(self,gates=False,gate_names=False,marker=90,moving=False,dim=False):
        super().__init__()
        self.ring=Circle(R,color=WHITE,stroke_width=3.5).move_to(C)
        self.add(self.ring)
        for a in [90,0,-90,180]:
            self.add(Triangle(color=WHITE,fill_opacity=1,stroke_width=0)
                .scale(.075).rotate((a-180)*DEGREES).move_to(self.pt(a)))
        for s,a in [("G1",55),("S",-35),("G2",-115),("M",170)]:
            p=self.pt(a,1.72 if s=="M" else 2.55)
            self.add(label(s,p[0],p[1],30))
        self.branch=Arrow(self.pt(91),[-5.72,2.72,0],buff=.10,color=WHITE,
                          stroke_width=2.5,max_tip_length_to_length_ratio=.15)
        self.add(self.branch,label("G0",-6.15,3.13,28))
        self.gates=VGroup(*[self.gate().rotate(a*DEGREES).move_to(self.pt(a))
                            for a in [20,-145,140]])
        self.spindle=VGroup(Line(self.pt(140)+RIGHT*.16,[-5.30,1.42,0],color=GREEN,stroke_width=2),
                            label("Spindle",-4.38,1.42,28,GREEN))
        if gates: self.add(self.gates)
        if gate_names: self.add(self.spindle)
        self.live=breathe(cell(*C[:2],r=1.02))
        self.marker=Dot(self.pt(marker),radius=.105,color=WHITE).set_z_index(3)
        self.add(self.live,self.marker,label("Cell cycle",-4.35,3.25,32),
                 label("schematic",-4.35,-3.45,28),
                 Line([-1.55,-3.45,0],[-1.55,3.45,0],color=WHITE,stroke_width=1).set_opacity(.18))
        if moving:
            self.marker._a=marker
            def drift(q,dt):
                q._a-=dt*15
                q.move_to(self.pt(q._a))
            self.marker.add_updater(drift)
        if dim:
            self.ring.set_stroke(opacity=.35)
            self.live.set_stroke(opacity=.35)
    @staticmethod
    def pt(a,radius=R):
        return C+radius*np.array([math.cos(a*DEGREES),math.sin(a*DEGREES),0])
    @staticmethod
    def gate():
        return VGroup(Line([0,-.34,0],[0,.34,0],color=GREEN,stroke_width=9))
    def travel(self,scene,start,end,seconds=.75):
        scene.play(MoveAlongPath(self.marker,Arc(radius=R,start_angle=start*DEGREES,
            angle=(end-start)*DEGREES).shift(C)),run_time=seconds,rate_func=linear)


def tissue(y=0,kind=0):
    g=VGroup()
    for x in [1.3,2.7,4.1,5.5]:
        outline=(RoundedRectangle(width=1.05,height=.78,corner_radius=.12,color=WHITE,
                     fill_color=WHITE,fill_opacity=.045,stroke_width=2) if kind<2 else
                 Circle(.40,color=WHITE,fill_color=WHITE,fill_opacity=.045,stroke_width=2))
        g.add(VGroup(outline,Circle(.10,color=WHITE,stroke_width=2)).move_to([x,y,0]))
    return g


def tissue_world():
    strips=VGroup(*[tissue(y,k) for k,y in enumerate([1.8,.1,-1.6])])
    names=VGroup(*[label(s,3.4,y,28) for s,y in [("skin",2.48),("gut lining",.78),("bone marrow",-.92)]])
    return strips,names,label("schematic",2.65,-3.4,28)


def dock(x=2.05,y=.35,active=False):
    # Notched cartoon enzyme and matching wedge: no molecular geometry.
    b=Polygon([-1,-.8,0],[1,-.8,0],[1,.8,0],[.30,.8,0],[.30,.18,0],[-.30,.18,0],[-.30,.8,0],[-1,.8,0],
              color=GOLD if active else BLUE,fill_color=BLUE,fill_opacity=.15,stroke_width=4).shift([x,y,0])
    w=Polygon([-.29,.18,0],[.29,.18,0],[.29,.79,0],[-.29,.79,0],
              color=TEAL,fill_color=TEAL,fill_opacity=.75,stroke_width=3).shift([x,y,0])
    # Tall cartoons keep the enzyme action legible beside the carried ring.
    b.stretch(1.55,1,about_point=np.array([x,y,0]))
    w.stretch(1.55,1,about_point=np.array([x,y,0]))
    return b,w


def target(x=5.3,y=.35):
    return RoundedRectangle(width=1.5,height=2.35,corner_radius=.23,
        color=WHITE,fill_color=WHITE,fill_opacity=.06,stroke_width=3).move_to([x,y,0])


class Plot:
    """Reference film's affine data-to-scene mapping."""
    def __init__(self,box,xr,yr):
        self.x0,self.x1,self.y0,self.y1=box
        self.xr,self.yr=xr,yr
        self.parts=VGroup(Line(self.pt(xr[0],yr[0]),self.pt(xr[1],yr[0]),color=TEXT,stroke_width=2),
                          Line(self.pt(xr[0],yr[0]),self.pt(xr[0],yr[1]),color=TEXT,stroke_width=2))
    def pt(self,x,y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0),0.])


def cyclin(t):
    """Linear accumulation followed by destruction at each integer cycle."""
    return .95*(np.asarray(t)%1)


def activity(t):
    """Steep threshold at phase .78; reset with cyclin at phase 1."""
    phase=np.asarray(t)%1
    return .91/(1+np.exp(-70*(phase-.78)))


def curve(p,fn,color,end=3):
    xs=np.unique(np.r_[np.linspace(0,end,700),[q-1e-5 for q in range(1,int(end)+1)],end])
    return VMobject(color=color,stroke_width=4).set_points_as_corners([p.pt(float(t),float(fn(t))) for t in xs])


def waves(compact=False):
    box=(-.75,6.25,.35,2.15) if compact else (-.75,6.25,-2.0,2.30)
    p=Plot(box,(0,3),(0,1.08))
    bands=VGroup()
    for i in range(3):
        left=p.pt(i+.78,0)[0]; right=p.pt(i+1,0)[0]
        bands.add(Rectangle(width=right-left,height=p.y1-p.y0,stroke_width=0,
            fill_color=WHITE,fill_opacity=.055).move_to([(left+right)/2,(p.y0+p.y1)/2,0]))
    baseline=DashedLine(p.pt(0,.47),p.pt(3,.47),color=BLUE,stroke_width=3,dash_length=.13)
    cyc=curve(p,cyclin,TEAL); act=curve(p,activity,GOLD)
    return p,bands,baseline,cyc,act


def metaphase(unattached=True):
    membrane=Ellipse(width=6.8,height=4.30,color=WHITE,stroke_width=3,
        fill_color=WHITE,fill_opacity=.025).move_to([2.6,.50,0])
    poles=VGroup(Dot([-.12,.50,0],.10,color=WHITE),Dot([5.32,.50,0],.10,color=WHITE))
    chroms=VGroup(*[chromosome(2.6,y,.55) for y in [1.64,.88,.12,-.64]])
    fibers=VGroup()
    for y in [1.64,.88,.12]+([] if unattached else [-.64]):
        fibers.add(Line([-.12,.50,0],[2.49,y,0],color=WHITE,stroke_width=1.7),
                   Line([5.32,.50,0],[2.71,y,0],color=WHITE,stroke_width=1.7))
    alarm=VGroup(Circle(.39,color=RED,stroke_width=3).move_to([2.6,-.64,0]),
        Line([2.6,-1.03,0],[2.6,-1.42,0],color=RED,stroke_width=3),
        Line([2.6,-1.42,0],[-1.32,-1.42,0],color=RED,stroke_width=3))
    return membrane,poles,chroms,fibers,alarm


def prediction():
    ring=Cycle(gates=True,gate_names=True,marker=140)
    m,p,c,f,a=metaphase()
    q=lines(["Predict: one chromosome unattached.","Does anaphase start?"],2.65,-2.65,30)
    return ring,m,p,c,f,a,q,label("schematic",2.65,3.35,28)


class S00Title(TitleCard):
    TITLE="The Engine and the Brakes"
    LESSON="Checkpoints, Cyclins and Cancer"
    def construct(self):
        ring=Cycle(moving=True)
        strips,_,_=tissue_world()
        strips.scale(.70).move_to([2.65,-1.25,0])
        for s in strips: breathe(s)
        title=lines(["The Engine", "and the Brakes"],2.65,1.2,45)
        lesson=lines(["Checkpoints, Cyclins", "and Cancer"],2.65,2.85,28)
        self.add(ring,strips,title,lesson,label("schematic",2.65,-3.4,28))
        self.wait(2)


class S01Question(SpokenScene):
    def construct(self):
        ring=Cycle(moving=True)
        strips,names,tag=tissue_world()
        self.add(ring,strips,names,tag)
        for s in strips: breathe(s)
        self.at("divide all the time")
        old=strips[0][1]
        pair=VGroup(cell(r=.23),cell(r=.23)).arrange(RIGHT,buff=.12).move_to(old)
        self.play(Transform(old,pair),run_time=.8)
        self.at("Yet your tissues")
        self.play(Transform(old,tissue(1.8)[1]),Indicate(strips[1],color=WHITE,scale_factor=1.025),run_time=.8)
        self.at("Why do those cells")
        q=lines(["Why not divide", "out of control?"],2.65,.2,40)
        for strip in strips: strip.clear_updaters()
        self.play(FadeOut(strips),FadeOut(names),run_time=.3)
        self.play(FadeIn(q),run_time=.35)
        self.finish()


class S02Ring(SpokenScene):
    def construct(self):
        ring=Cycle(marker=90)
        badge=stamp("Why stay orderly?",2.65,3.25,size=28)
        self.add(ring,badge)
        self.at("A dividing eukaryotic cell")
        inter=lines(["Interphase", "G1  →  S  →  G2"],2.65,1.6,34)
        self.play(FadeIn(inter),run_time=.6)
        self.at("it grows")
        ring.live.clear_updaters()
        self.play(ring.live.animate.scale(1.20),run_time=.35)
        ring.travel(self,90,40,.25)
        self.at("and copies")
        copied=cell(*C[:2],r=1.22,copies=True)
        self.play(Transform(ring.live,copied),run_time=.65)
        ring.travel(self,40,-35,.65)
        self.at("Next it prepares")
        ring.travel(self,-35,-115,.7)
        ready=stamp("preparing to divide",2.65,.10,GREEN,30)
        self.play(FadeIn(ready),run_time=.4)
        self.at("while resting cells")
        quiet=cell(-5.72,2.72,r=.23)
        self.play(FadeIn(quiet),run_time=.5)
        self.at("Then M phase")
        m=lines(["M phase", "mitosis + cytokinesis"],2.65,-1.6,32)
        self.play(FadeIn(m),FadeOut(ready),run_time=.45)
        ring.travel(self,-115,-220,.8)
        daughters=VGroup(cell(r=.43),cell(r=.43)).arrange(RIGHT,buff=.18).move_to(C)
        self.play(Transform(ring.live,daughters),run_time=.85)
        self.finish()


class S03Partners(SpokenScene):
    def construct(self):
        ring=Cycle(dim=True)
        b,w=dock(); dest=target()
        self.add(ring,b,dest,label("schematic",2.65,-3.4,28),label("engine: two partners",2.65,3.3,30))
        self.at("A CDK is a kinase")
        bn=lines(["CDK: enzyme", "off alone"],1.7,-1.8,30,BLUE)
        self.play(FadeIn(bn),run_time=.45)
        self.at("adds phosphate groups")
        ph=Dot([3.3,.35,0],.13,color=GOLD)
        self.play(FadeIn(ph),run_time=.25)
        self.play(ph.animate.shift(RIGHT*.7),rate_func=there_and_back,run_time=.85)
        self.play(FadeOut(ph),run_time=.2)
        self.play(FadeIn(label("target",5.3,-1.8,30)),run_time=.35)
        self.at("Alone a CDK is off")
        self.play(Indicate(b,color=BLUE,scale_factor=1.03),run_time=.6)
        self.at("It switches on only")
        w.shift(UP*1.30)
        self.play(FadeIn(w),run_time=.3)
        self.play(w.animate.shift(DOWN*1.30),run_time=.75)
        self.play(b.animate.set_stroke(GOLD),FadeOut(bn),run_time=.3)
        ph=Dot([3.3,.35,0],.13,color=GOLD)
        self.add(ph)
        self.play(ph.animate.move_to([5.3,.35,0]),dest.animate.set_stroke(GOLD),run_time=.65)
        self.at("partner protein")
        self.play(FadeIn(lines(["cyclin", "regulatory partner"],1.9,2.5,30,TEAL)),
                  FadeIn(label("active complex",2.05,-1.8,30,GOLD)),run_time=.5)
        self.finish()


class S04SeaUrchin(SpokenScene):
    def construct(self):
        ring=Cycle(moving=True)
        egg=VGroup(cell(1.8,.15,r=1.45))
        bar=Rectangle(width=.8,height=.08,color=TEAL,fill_color=TEAL,fill_opacity=.8).move_to([5.3,-1.35,0])
        baseline=Line([4.5,-1.4,0],[6.1,-1.4,0],color=TEXT,stroke_width=2)
        self.add(ring,egg,bar,baseline,label("schematic",2.65,-3.4,28))
        self.at("Tim Hunt and colleagues")
        self.play(FadeIn(label("Evans et al., 1983",2.65,3.25,30)),run_time=.45)
        self.at("sea urchin eggs")
        self.play(FadeIn(label("sea-urchin egg",1.8,2.15,30)),run_time=.45)
        self.at("built up before")
        prot=label("one protein",5.3,-2.05,28,TEAL)
        self.play(FadeIn(prot),run_time=.3)
        for count in [2,4,8]:
            high=Rectangle(width=.8,height=2.7,color=TEAL,fill_color=TEAL,fill_opacity=.8).move_to([5.3,-.05,0])
            self.play(Transform(bar,high),run_time=.7 if count==2 else .55)
            if count==2: self.at("then vanished")
            # Cleavage is geometric subdivision, not a measured cell-size model.
            new=VGroup()
            for j in range(count):
                cols=2 if count<8 else 4
                xx=1.8+(j%cols-(cols-1)/2)*(1.38 if count<8 else .93)
                yy=.15+(j//cols-(math.ceil(count/cols)-1)/2)*1.48
                new.add(cell(xx,yy,r=.65 if count<8 else .43))
            low=Rectangle(width=.8,height=.08,color=TEAL,fill_color=TEAL,fill_opacity=.8).move_to([5.3,-1.35,0])
            self.play(Transform(egg,new),Transform(bar,low),run_time=.45)
        self.at("another urchin and the surf clam")
        urchin=VGroup(Circle(.30,color=WHITE),*[Line([.3*math.cos(a),.3*math.sin(a),0],[.48*math.cos(a),.48*math.sin(a),0],color=WHITE) for a in np.linspace(0,TAU,14,endpoint=False)]).move_to([4.6,1.9,0])
        clam=VGroup(Arc(radius=.45,start_angle=0,angle=PI,color=WHITE),Line([-.45,0,0],[.45,0,0],color=WHITE)).move_to([6.0,1.9,0])
        names=VGroup(label("urchin",4.6,1.15,24),label("surf clam",6.0,1.15,24))
        self.play(FadeIn(urchin),FadeIn(clam),FadeIn(names),run_time=.45)
        self.at("named them cyclins")
        self.play(FadeOut(urchin),FadeOut(clam),FadeOut(names),Transform(prot,label("cyclin",5.3,-2.05,32,TEAL)),run_time=.45)
        self.finish()


class S05Sawtooth(SpokenScene):
    def construct(self):
        ring=Cycle(marker=90)
        p,bands,base,cyc,act=waves()
        self.add(ring,p.parts,bands,label("time →",2.65,-2.85,28),
                 label("schematic model • computed",2.65,-3.4,28))
        self.at("Across the cycle")
        self.play(Create(base),run_time=1)
        self.at("CDK levels stay fairly steady")
        self.play(FadeIn(label("CDK level: fairly steady",2.65,3.30,30,BLUE)),run_time=.45)
        self.at("The cyclin that drives mitosis")
        self.play(Create(cyc),run_time=1.4)
        self.at("builds up through interphase")
        self.play(FadeIn(label("cyclin level",.55,2.73,28,TEAL)),run_time=.4)
        self.at("destroyed at division")
        ml=VGroup(*[label("M",p.pt(i+.89,0)[0],-2.3,28) for i in range(3)])
        self.play(FadeIn(ml),run_time=.4)
        self.at("Watch both lines")
        self.play(Create(act),run_time=1.1)
        self.play(FadeIn(label("CDK activity",4.50,2.73,28,GOLD)),run_time=.4)
        self.at("Cyclin climbs like a sawtooth")
        ring.travel(self,90,-990,3.5)
        self.at("and crashes")
        self.play(Indicate(act,color=GOLD,scale_factor=1.01),run_time=.45)
        self.finish()


class S06Oneway(SpokenScene):
    def construct(self):
        ring=Cycle(marker=140)
        b,w=dock(active=True)
        p=Plot((-.3,6,-2.25,-1.15),(0,1.2),(0,1))
        crash=curve(p,lambda t: .9 if t<.8 else 0,GOLD,end=1.2)
        act_name=label("CDK activity",4.9,-.75,26,GOLD)
        self.add(ring,b,w,p.parts,crash,act_name,label("schematic",2.65,-3.4,28))
        self.at("Destroying cyclin")
        fragments=VGroup(*[Square(.18,color=TEAL,fill_color=TEAL,fill_opacity=.7).move_to(w.get_center()+np.array([dx,dy,0])) for dx,dy in [(-.45,.45),(.5,.3),(0,.8)]])
        self.play(ReplacementTransform(w,fragments),b.animate.set_stroke(BLUE),run_time=.7)
        self.at("so the cell leaves mitosis")
        ring.travel(self,140,90,.8)
        self.play(Transform(ring.live,VGroup(cell(r=.38),cell(r=.38)).arrange(RIGHT,buff=.15).move_to(C)),run_time=.65)
        self.at("Without destruction")
        self.play(FadeOut(fragments),run_time=.2)
        ghost_b,ghost_w=dock(active=True)
        plateau=curve(p,lambda t:.9,GOLD,end=1.2)
        stuck=label("stuck in mitosis",3.1,2.5,32,RED)
        ring.marker.move_to(ring.pt(140))
        self.play(Transform(b,ghost_b),FadeIn(ghost_w),Transform(crash,plateau),FadeIn(stuck),
                  Transform(ring.live,cell(*C[:2],r=1.02,copies=True)),run_time=.6)
        self.play(Wiggle(ring.marker,scale_value=1.2),run_time=.6)
        self.at("Because cyclin must be remade")
        self.play(FadeOut(ghost_w),FadeOut(stuck),b.animate.set_stroke(BLUE),
                  Transform(crash,curve(p,lambda t:.9 if t<.8 else 0,GOLD,end=1.2)),run_time=.5)
        ring.travel(self,140,90,.8)
        self.play(Transform(ring.live,VGroup(cell(r=.43),cell(r=.43)).arrange(RIGHT,buff=.18).move_to(C)),run_time=.45)
        arrow=Arrow([3,1.7,0],[5.4,1.7,0],color=WHITE,buff=0)
        self.play(GrowArrow(arrow),FadeIn(label("one-way exit",4.2,2.35,30)),run_time=.55)
        self.at("CDK stays fairly steady")
        self.play(FadeIn(label("CDK: fairly steady enzyme",2.65,-2.65,28,BLUE)),run_time=.45)
        self.at("Cyclin rises and falls")
        self.play(FadeOut(p.parts),FadeOut(crash),FadeOut(act_name),run_time=.2)
        self.play(FadeIn(label("cyclin: rises and falls",2.65,-1.95,30,TEAL)),run_time=.3)
        self.finish()


class S07IdeaMid(SpokenScene):
    def construct(self):
        ring=Cycle(moving=True)
        b,w=dock(active=True)
        self.add(ring,b,w,label("schematic",2.65,-3.4,28))
        self.at("Here is the core idea")
        head=label("The engine",2.65,2.6,36,GOLD)
        self.play(FadeIn(head),run_time=.5)
        self.at("switches on its CDK partner")
        self.play(FadeIn(lines(["cyclin + CDK", "drives the cycle"],2.65,-2.0,32,GOLD)),run_time=.5)
        self.at("Internal checkpoints")
        ring.marker.clear_updaters()
        self.play(LaggedStart(*[Create(g) for g in ring.gates],lag_ratio=.3),run_time=.8)
        self.at("until each job is done")
        self.play(FadeOut(b),FadeOut(w),FadeOut(head),run_time=.25)
        self.play(FadeIn(lines(["Checkpoints", "hold until ready"],2.65,.65,34,GREEN)),run_time=.35)
        self.finish()


class S08Brakes(SpokenScene):
    def construct(self):
        ring=Cycle(gates=True,marker=20)
        b,w=dock(4.45,.05,active=False)
        sensor=RoundedRectangle(width=1.75,height=2.0,corner_radius=.18,color=GREEN,stroke_width=4,fill_color=GREEN,fill_opacity=.08).move_to([.35,1.1,0])
        alarm=Dot([.35,1.1,0],radius=.18,color=RED)
        wire=VMobject(color=GREEN,stroke_width=4).set_points_as_corners([[1.23,1.1,0],[2.3,1.1,0],[2.3,.05,0],[3.2,.05,0]])
        clamp=VGroup(Line([3.25,-1.4,0],[3.25,1.5,0],color=GREEN,stroke_width=8),
                     Line([3.25,1.5,0],[5.7,1.5,0],color=GREEN,stroke_width=8),
                     Line([3.25,-1.4,0],[5.7,-1.4,0],color=GREEN,stroke_width=8))
        self.add(ring,b,w,sensor,alarm,wire,clamp,label("schematic",2.65,-3.4,28))
        self.at("brake wired to a sensor")
        self.play(FadeIn(label("sensor",.35,2.65,30,GREEN)),FadeIn(label("brake",4.45,2.65,30,GREEN)),run_time=.5)
        self.at("Bound cyclin is needed")
        held=lines(["cyclin bound", "engine held"],3.8,-2.25,32)
        self.play(FadeIn(held),run_time=.5)
        self.at("protein signals keep the brake engaged")
        self.play(Indicate(wire,color=GREEN,scale_factor=1.015),run_time=.6)
        # Conditional clearing/release is shown only after the 'while trouble lasts' sentence.
        self.at("Three major gates")
        self.play(FadeOut(alarm),FadeOut(clamp),b.animate.set_stroke(GOLD),FadeOut(held),run_time=.55)
        self.play(FadeIn(ring.spindle),LaggedStart(*[Indicate(g,color=WHITE,scale_factor=1.35) for g in ring.gates],lag_ratio=.3),run_time=.9)
        self.finish()


class S09G1G2(SpokenScene):
    def construct(self):
        ring=Cycle(gates=True,gate_names=True,marker=20)
        top=label("G1 gate",2.65,3.15,34,GREEN)
        checks=VGroup(stamp("DNA",.15,2.05,WHITE,28),stamp("nutrients",2.55,2.05,WHITE,28),stamp("growth factors",5.15,2.05,ORANGE,28))
        icons=VGroup(
            VGroup(chromatid(-.08,.75,.8),chromatid(.33,.75,.8)),
            VGroup(*[Dot([2.55+dx,.75+dy,0],.12,color=WHITE) for dx,dy in [(-.35,-.2),(0,.2),(.35,-.2)]]),
            VGroup(*[Dot([5.15+dx,.75+dy,0],.14,color=ORANGE) for dx,dy in [(-.35,-.2),(0,.2),(.35,-.2)]]))
        scan=Line([-.65,.05,0],[6.15,.05,0],color=GREEN,stroke_width=4)
        self.add(ring,top,checks,icons,scan,label("schematic",2.65,-3.4,28))
        self.at("the sensor checks")
        self.play(scan.animate.shift(UP*.35),rate_func=there_and_back,run_time=1.3)
        self.at("Without a signal")
        self.play(checks[2].animate.set_opacity(.15),icons[2].animate.set_opacity(.15),run_time=.4)
        resting=cell(-5.72,2.72,r=.23)
        self.at("cells may exit")
        status=label("may enter G0",2.65,-.55,30)
        self.play(FadeIn(resting),FadeIn(status),run_time=.5)
        self.at("Past that gate")
        self.play(checks[2].animate.set_opacity(1),icons[2].animate.set_opacity(1),Rotate(ring.gates[0],PI/2),FadeOut(resting),FadeOut(status),run_time=.5)
        ring.travel(self,20,-35,.7)
        self.at("At late G2")
        self.play(FadeIn(label("G2 gate",2.65,-.9,34,GREEN)),run_time=.4)
        ring.travel(self,-35,-145,.7)
        copied=VGroup(chromosome(1.4,-2,.8),chromosome(2.5,-2,.8))
        self.play(FadeIn(copied),run_time=.5)
        self.at("intact and copied")
        self.play(FadeIn(lines(["copied + intact", "DNA"],4.8,-2,30,WHITE)),Rotate(ring.gates[1],PI/2),run_time=.5)
        self.finish()


class S10SpindleQuestion(SpokenScene):
    def construct(self):
        ring,m,p,c,f,a,q,tag=prediction()
        # Start with all attached, then expose the single unattached chromosome.
        missing=VGroup(Line([-.12,.5,0],[2.49,-.64,0],color=WHITE,stroke_width=1.7),
                       Line([5.32,.5,0],[2.71,-.64,0],color=WHITE,stroke_width=1.7))
        self.add(ring,m,p,c,f,missing,tag)
        self.at("the third gate guards metaphase")
        meta=label("metaphase: spindle gate",2.65,-2.65,30,GREEN)
        self.play(Indicate(ring.gates[2],color=GREEN,scale_factor=1.05),FadeIn(meta),run_time=.6)
        self.at("from both poles")
        self.play(Indicate(p,color=WHITE,scale_factor=1.15),run_time=.6)
        self.at("Picture a cell")
        self.play(FadeOut(missing),Create(a),run_time=.65)
        self.at("except one")
        self.play(Indicate(c[3],color=RED,scale_factor=1.1),run_time=.6)
        self.at("Does anaphase start")
        self.play(FadeOut(meta),run_time=.2)
        self.play(FadeIn(q),run_time=.45)
        self.finish()


class S11Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        objects=prediction()
        for ob in objects:
            ob.clear_updaters(recursive=True)
        self.add(*objects)
        # User's explicit still pause takes precedence over the visual note's countdown.
        self.wait(5)


class S12Reveal(SpokenScene):
    def construct(self):
        ring,m,p,c,f,a,q,tag=prediction()
        held=stamp("No — gate holds",2.65,-2.85,GREEN,34)
        self.add(ring,m,p,c,f,a,tag,held)
        self.at("even one unattached chromosome")
        self.play(Indicate(a,color=RED,scale_factor=1.025),run_time=.6)
        self.at("It blocks sister")
        self.play(Indicate(c,color=WHITE,scale_factor=1.035),run_time=.6)
        self.at("pauses cyclin destruction")
        cycl=stamp("cyclin intact",2.65,3.25,TEAL,28)
        self.play(FadeOut(tag),run_time=.2)
        self.play(FadeIn(cycl),run_time=.5)
        self.at("Waiting prevents")
        caught=VGroup(Line([-.12,.5,0],[2.49,-.64,0],color=WHITE,stroke_width=1.7),
                       Line([5.32,.5,0],[2.71,-.64,0],color=WHITE,stroke_width=1.7))
        self.play(Create(caught),a.animate.set_color(GREEN),run_time=.65)
        self.play(FadeOut(a),FadeOut(held),Rotate(ring.gates[2],PI/2),run_time=.4)
        self.play(FadeOut(cycl),run_time=.25)
        fragments=VGroup(*[Square(.12,color=TEAL,fill_color=TEAL,fill_opacity=.7).move_to([2.2+j*.3,3.25,0]) for j in range(4)])
        self.play(FadeIn(fragments),run_time=.25)
        # Each paired rod separates symmetrically, conserving all four chromosomes.
        anim=[]
        for ch in c:
            anim.extend([ch[0].animate.shift(LEFT*1.4),ch[1].animate.shift(RIGHT*1.4)])
        self.play(*anim,FadeOut(f),FadeOut(caught),FadeOut(fragments),run_time=1.1)
        self.play(FadeIn(label("equal chromosome sets",2.65,-2.85,32,WHITE)),run_time=.4)
        self.finish()


class S13IdeaClose(SpokenScene):
    def construct(self):
        ring=Cycle(gates=True,gate_names=True,marker=90)
        p,bands,base,cyc,act=waves(compact=True)
        strip=tissue(-1.3)
        self.add(ring,p.parts,bands,cyc,act,strip,label("schematic model • computed",2.65,3.25,28),
                 label("cyclin",.8,2.6,28,TEAL),label("CDK activity",4.4,2.6,28,GOLD),label("schematic",2.65,-3.4,28))
        breathe(strip)
        self.at("Cyclin and CDK form the engine")
        ring.travel(self,90,20,1.0)
        self.at("Three wired checkpoints")
        for i,start,end in [(0,20,-145),(1,-145,-220),(2,-220,-270)]:
            self.play(Rotate(ring.gates[i],PI/2),run_time=.25)
            ring.travel(self,start,end,.55)
        self.at("when those brakes fail")
        self.play(ring.gates[0].animate.set_color(RED),run_time=.3)
        self.play(ring.gates[0].animate.set_color(GREEN),run_time=.3)
        self.finish()


class S14End(EndCard):
    LINE="Cyclin and CDK drive the cycle; checkpoints decide when it goes."
    def construct(self):
        mascot=hex_mascot(1.65).move_to([0,1.7,0])
        takeaway=VGroup(
            T("Cyclin and CDK drive the cycle;",38,GOLD),
            T("checkpoints decide when it goes.",38,GREEN)
        ).arrange(DOWN,buff=.32).move_to([0,-.5,0])
        self.play(FadeIn(mascot),FadeIn(takeaway),run_time=.4)
        self.finish()
