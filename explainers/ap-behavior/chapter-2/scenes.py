"""Testing a Response: reviewed laboratory and field animation.

All colour roles follow ../CHAPTERS.md. The kinesis trace joins the lesson's
reported outputs of its 100-arena random-walk model; the band is ±1 SD, not a
fitted curve. Arena positions are computed from reflected random walks with
fresh uniform headings, steps 2.0 dry / 0.8 humid. Statistical geometry and
numbers are calculated from OBS. Animals and apparatus are schematic.
"""
import math
from bp_style import *

ORANGE = "#F29E4C"
PURPLE = "#B189E3"
WHITE = "#FFFFFF"
LESSON = "Behaviour: Responding and Communicating"
OBS = np.array([[70., 30.], [50., 50.]])
POOLED = OBS.sum(axis=0)
EXP = OBS.sum(axis=1)[:, None] * POOLED[None, :] / OBS.sum()
TERMS = (OBS-EXP)**2/EXP
CHI = float(TERMS.sum())
CRIT05, CRIT01 = 3.84, 6.63
STEPS = np.array([0, 100, 300, 1000, 3000])
MEANS = np.array([49.6, 55.7, 61.1, 69.4, 80.3])
SDS = np.array([6.6, 6.9, 6.4, 6.7, 5.7])


def label(s, x, y, size=28, color=TEXT, mono=False):
    # All typography, including persistent labels and numerical annotations,
    # has a hard 26-point floor. No later scaling of text groups.
    return (M(s, max(26, size), color) if mono else T(s, max(26, size), color)).move_to([x,y,0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s,x,y,size,color)
    r = RoundedRectangle(width=t.width+.38,height=t.height+.28,corner_radius=.12,
                         color=color,stroke_width=2,fill_color=BG,fill_opacity=1).move_to(t)
    return VGroup(r,t)


class Plot:
    """Explicit affine mapping from data coordinates to the diagram."""
    def __init__(self, box, xr, yr, xticks=(), yticks=()):
        self.x0,self.x1,self.y0,self.y1=box
        self.xr,self.yr=xr,yr
        self.parts=VGroup(Line(self.pt(xr[0],yr[0]),self.pt(xr[1],yr[0]),color=TEXT,stroke_width=2),
                          Line(self.pt(xr[0],yr[0]),self.pt(xr[0],yr[1]),color=TEXT,stroke_width=2))
        for v,s in xticks:
            p=self.pt(v,yr[0])
            self.parts.add(Line(p,p+DOWN*.09,color=TEXT),T(s,26).next_to(p,DOWN,buff=.14))
        for v,s in yticks:
            p=self.pt(xr[0],v)
            self.parts.add(Line(p,p+LEFT*.09,color=TEXT),T(s,26).next_to(p,LEFT,buff=.14))

    def pt(self,x,y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0),0.])


class StageStrip(VGroup):
    def __init__(self,active=()):
        super().__init__(); self.blocks=[]
        for i,(x,w,name,c) in enumerate(zip((-5.45,-2.9,-.1,4.05),(1.65,1.9,2.15,4.4),
                ("Cue","Detect","Respond","Survive / reproduce"),(GOLD,WHITE,ORANGE,GREEN))):
            b=RoundedRectangle(width=w,height=.58,corner_radius=.1,color=c,
                               stroke_width=2,fill_color=c,fill_opacity=.22 if i in active else .035).move_to([x,2.98,0])
            g=VGroup(b,label(name,x,2.98,26,c)); self.blocks.append(g); self.add(g)
        for a,b in zip(self.blocks,self.blocks[1:]):
            self.add(Arrow(a.get_right()+RIGHT*.12,b.get_left()+LEFT*.12,buff=0,color=TEXT,
                           stroke_width=2,max_tip_length_to_length_ratio=.25))
        self.add(VMobject(color=PURPLE,stroke_width=2).set_points_as_corners(
            [[-6.25,3.34,0],[-6.25,3.44,0],[.98,3.44,0],[.98,3.34,0]]),
            label("Test + control",-2.65,3.64,26,PURPLE))
        self.set_z_index(10)


def ambient(scene):
    # Quiet ambient motion also keeps long explanatory holds alive.
    motes=VGroup()
    for j in range(12):
        d=Dot([-6.4+(j*1.19)%12.8,-3.4+(j*.71)%5.6,0],radius=.016,color=TEXT).set_opacity(.16)
        d.add_updater(lambda m,dt:m.shift(RIGHT*.018*dt+UP*.008*dt))
        motes.add(d)
    motes.set_z_index(-5); scene.add(motes)


def world(scene,active=(0,1,2)):
    scene.camera.background_color=BG
    strip=StageStrip(active); scene.add(strip); ambient(scene)
    return strip


def woodlouse():
    body=Ellipse(width=.22,height=.32,color=WHITE,stroke_width=1.5,fill_color=WHITE,fill_opacity=.25)
    bands=VGroup(*[Line([-.08,y,0],[.08,y,0],color=WHITE,stroke_width=.7) for y in (-.07,0,.07)])
    antenna=VGroup(Line([-.045,.13,0],[-.12,.23,0]),Line([.045,.13,0],[.12,.23,0])).set_stroke(WHITE,1.1)
    return VGroup(body,bands,antenna)


def arena(log=False,n=20):
    base=VGroup(Rectangle(width=2.8,height=4.55,stroke_width=0,fill_color=GOLD,fill_opacity=.15).move_to([-4.9,-.4,0]),
        Rectangle(width=2.8,height=4.55,stroke_width=0,fill_color=GOLD,fill_opacity=.035).move_to([-2.1,-.4,0]),
        RoundedRectangle(width=5.6,height=4.55,corner_radius=.18,color=TEXT,stroke_width=2).move_to([-3.5,-.4,0]),
        DashedLine([-3.5,-2.67,0],[-3.5,1.87,0],color=GOLD,dash_length=.12),
        label("dry",-4.9,2.22,28,GOLD),label("humid",-2.1,2.22,28,GOLD),
        label("schematic",-5.25,-3.04,26))
    # Longitudinal bark, elliptical cut face and growth rings identify the log.
    trunk=VGroup(RoundedRectangle(width=2.4,height=3.96,corner_radius=.32,color=GOLD,
                                  fill_color=GOLD,fill_opacity=.09,stroke_width=3).move_to([-2.1,-.45,0]))
    for q in (-2.98,-2.55,-1.65,-1.22):
        trunk.add(VMobject(color=GOLD,stroke_width=1.2,stroke_opacity=.5).set_points_as_corners(
            [[q,-2.15,0],[q+.07,-1.2,0],[q-.04,-.5,0],[q+.08,.75,0]]))
    trunk.add(Ellipse(width=2.23,height=.48,color=GOLD,fill_color=BG,fill_opacity=.8).move_to([-2.1,1.23,0]),
              Ellipse(width=1.55,height=.29,color=GOLD,stroke_width=1.2).move_to([-2.1,1.23,0]),
              Ellipse(width=.8,height=.14,color=GOLD,stroke_width=1).move_to([-2.1,1.23,0]))
    bugs=VGroup(); rng=np.random.default_rng(8)
    if log:
        # 4 x 5 staggered positions, ample room for the entire antenna envelope.
        for j in range(n):
            x=-2.94+(j%4)*.55+(.035 if j//4%2 else 0)
            y=-2.05+(j//4)*.60
            bugs.add(woodlouse().move_to([x,y,0]))
        base.add(trunk)
    else:
        for j in range(n):
            bugs.add(woodlouse().move_to([-5.85+(j%5)*1.10,-2.18+(j//5)*.93,0]))
    return base,bugs,trunk


def twitches(animals):
    for j,m in enumerate(animals):
        m.phase=j*.77; m.clock=0
        def twitch(a,dt):
            a.clock+=dt
            a[2].rotate(.009*math.sin(a.clock*2+a.phase),about_point=a.get_center())
        m.add_updater(twitch)


def random_walk():
    rng=np.random.default_rng(2)
    p=rng.uniform([0,0],[100,50],size=(50,2)); history=[p.copy()]
    for _ in range(3000):
        a=rng.uniform(0,2*np.pi,50); speed=np.where(p[:,0]<50,2.,.8)
        p+=np.column_stack((np.cos(a),np.sin(a)))*speed[:,None]
        for k,bound in enumerate((100.,50.)):
            p[:,k]=bound-np.abs(np.mod(p[:,k],2*bound)-bound)
        history.append(p.copy())
    return np.asarray(history)


def walk_point(p):
    return np.array([-6.15+p[0]*5.3/100,-2.48+p[1]*4.15/50,0])


def kinesis_plot():
    p=Plot((1.05,6.1,-2.65,1.9),(0,3000),(40,90),
           xticks=((0,"0"),(1000,"1,000"),(3000,"3,000")),yticks=((40,"40"),(60,"60"),(80,"80")))
    heads=VGroup(label("Mean % in humid half",3.6,2.32,28),label("step",4.45,-3.05,26),
                 label("computed · simulated",3.6,-3.52,26))
    positions=((2.55,-2.28),(2.95,-1.52),(3.65,-.67),(3.70,1.30),(5.05,1.88))
    dots=VGroup(); vals=VGroup(); lines=VGroup(); bands=VGroup()
    for i,(x,y,s,q) in enumerate(zip(STEPS,MEANS,SDS,positions)):
        pt=p.pt(x,y); dots.add(Dot(pt,radius=.065,color=ORANGE))
        t=label(f"{x:,}: {y:.1f}%",*q,26,ORANGE)
        # Leader ends at the near edge of the label, never through its text.
        end=t.get_left()+LEFT*.08 if i<4 else t.get_bottom()+DOWN*.08
        lead=Line(pt,end,color=ORANGE,stroke_width=1.4)
        vals.add(VGroup(lead,t))
        if i:
            lines.add(Line(p.pt(STEPS[i-1],MEANS[i-1]),pt,color=ORANGE,stroke_width=4))
            bands.add(Polygon(p.pt(STEPS[i-1],MEANS[i-1]+SDS[i-1]),p.pt(x,y+s),p.pt(x,y-s),
                              p.pt(STEPS[i-1],MEANS[i-1]-SDS[i-1]),stroke_width=0,
                              fill_color=ORANGE,fill_opacity=.14))
    return p,heads,bands,lines,dots,vals


def fly():
    # Distinct abdomen, thorax, head, two translucent wings, six legs, antennae.
    g=VGroup(Ellipse(width=.16,height=.32,color=WHITE,fill_color=WHITE,fill_opacity=.2).shift(DOWN*.08),
        Ellipse(width=.20,height=.35,color=WHITE,fill_opacity=.06).rotate(-.65).shift(LEFT*.14+UP*.03),
        Ellipse(width=.20,height=.35,color=WHITE,fill_opacity=.06).rotate(.65).shift(RIGHT*.14+UP*.03),
        Circle(.075,color=WHITE,fill_opacity=.6).shift(UP*.10),
        Circle(.07,color=WHITE,fill_opacity=.3).shift(UP*.23))
    for side in (-1,1):
        for y in (-.10,.02,.12):
            g.add(Line([side*.055,y,0],[side*.23,y-.10,0],color=WHITE,stroke_width=1.2))
        g.add(Line([side*.035,.27,0],[side*.10,.37,0],color=WHITE,stroke_width=1.2))
    return g


def fly_points(y,counts=(70,30),center=False):
    rng=np.random.default_rng(21 if counts[0]==70 else 31)
    pts=[]
    if center:
        # A broad release cloud, not 100 coincident icons.
        for j in range(100):
            pts.append([-4.65+(j%10)*.255+rng.uniform(-.02,.02),
                        y-.52+(j//10)*.116+rng.uniform(-.005,.005),0])
    else:
        for side,count in enumerate(counts):
            cols=10; rows=math.ceil(count/cols)
            for j in range(count):
                pts.append([(-6.02 if side==0 else -3.20)+(j%cols)*.235+rng.uniform(-.035,.035),
                            y-.50+(j//cols)*(1./max(1,rows-1))+rng.uniform(-.025,.025),0])
    return pts


def lamp(y):
    x=-5.95
    g=VGroup(Line([x-.15,y+1.08,0],[x+.25,y+1.08,0],color=GOLD,stroke_width=4),
        Polygon([x-.30,y+.92,0],[x+.38,y+.92,0],[x+.16,y+1.23,0],[x-.08,y+1.23,0],color=GOLD,
                fill_color=GOLD,fill_opacity=.4))
    for xx in (-.20,.05,.30):
        g.add(Line([x+xx,y+.84,0],[x+xx+.12,y+.69,0],color=GOLD,stroke_width=2))
    return g


def chamber(y=.68,control=False,pending=False,center=False):
    c=PURPLE if control else ORANGE; h=1.5
    rim=RoundedRectangle(width=5.65,height=h,corner_radius=.48,color=c,stroke_width=2.5).move_to([-3.5,y,0])
    if pending: rim=DashedVMobject(rim,num_dashes=46)
    props=VGroup(Rectangle(width=5.25,height=1.20,stroke_width=0,fill_color=TEXT,fill_opacity=.025).move_to([-3.5,y,0]),
        Rectangle(width=2.52,height=1.20,stroke_width=0,fill_color=GOLD,fill_opacity=.02 if control else .24).move_to([-4.9,y,0]),
        rim,VGroup() if pending else DashedLine([-3.5,y-.68,0],[-3.5,y+.68,0],color=TEXT,dash_length=.09,stroke_width=1),
        label("A: shaded" if control else "A: lit",-4.75,y+1.05,26,GOLD),
        label("B: shaded",-2.1,y+1.05,26,GOLD))
    if not control: props.add(lamp(y))
    if pending: bugs=VGroup(label("?",-3.5,y,40,PURPLE))
    else:
        bugs=VGroup(*[fly().set_width(.073 if center else .085).set_stroke(width=.6).move_to(pt)
                      for pt in fly_points(y,(50,50) if control else (70,30),center)])
    return props,bugs


def treatment_label():
    return label("Treatment: A 70 · B 30",-3.5,-.37,28,ORANGE)


def chamber_world(scene,control=False,pending=False):
    world(scene)
    top,flies=chamber(); scene.add(top,flies,treatment_label())
    scene.add(label("schematic · simulated",-3.5,-3.48,26))
    bottom,bflies=chamber(-1.92,True,pending) if control or pending else (VGroup(),VGroup())
    if control or pending:
        scene.add(bottom,bflies)
        if not pending:scene.add(label("Control: A 50 · B 50",-3.5,-3.02,28,PURPLE))
    return top,flies,bottom,bflies


def count_bars(control=False):
    p=Plot((1.38,6.12,-2.20,1.48),(0,1),(0,100),yticks=tuple((v,str(v)) for v in (0,25,50,75,100)))
    g=VGroup(p.parts,label("End count",3.6,2.25,30),
        label("computed · simulated",3.6,-3.50,26))
    for v in (25,50,75,100):
        g.add(Line(p.pt(0,v),p.pt(1,v),color=TEXT,stroke_width=.7,stroke_opacity=.14))
    treat=VGroup(); ctrl=VGroup()
    for row,target,c in ((0,treat,ORANGE),(1,ctrl,PURPLE)):
        for col,x in enumerate((2.55,5.0)):
            x+=(-.38 if row==0 else .38) if control else 0
            v=OBS[row,col]; yy=p.pt(0,v)[1]; width=.58 if control else 1.0
            target.add(Rectangle(width=width,height=yy-p.y0,color=c,fill_color=c,fill_opacity=.65)
                       .move_to([x,(yy+p.y0)/2,0]),label(str(int(v)),x,yy+.25,28,c))
    g.add(treat)
    if control:g.add(ctrl)
    g.add(label("A",2.55,-2.62,28,GOLD),label("B",5,-2.62,28,GOLD))
    g.add(label("Treatment",2.5,1.88,26,ORANGE))
    if control:g.add(label("Control",5,1.88,26,PURPLE))
    return g,ctrl


QUESTION="Predict\n70 lit vs 30 shaded.\nStill need a\nshaded control?"


def predict_world(scene):
    parts=chamber_world(scene,pending=True)
    q=stamp(QUESTION,3.45,-.35,size=34); scene.add(q)
    return parts,q


def data_table():
    xs=(3.1,4.43,5.75)
    g=VGroup(label("Observed counts",3.65,1.69,29))
    for x,name in zip(xs,("A","B","Total")):g.add(label(name,x,1.08,26))
    for row,y in enumerate((.42,-.24)):
        c=(ORANGE,PURPLE)[row]
        g.add(label(("Treatment","Control")[row],1.45,y,26,c))
        for x,v in zip(xs,(*OBS[row],OBS[row].sum())):g.add(label(f"{v:.0f}",x,y,28,c))
    g.add(Line([.35,-.67,0],[6.3,-.67,0],color=TEXT,stroke_width=1.5))
    pool=VGroup(label("Pooled",1.45,-1.12,26),label("120",3.1,-1.12,28),
                label("80",4.43,-1.12,28),label("200",5.75,-1.12,28),
                label("60%",3.1,-1.68,28,PURPLE),label("40%",4.43,-1.68,28,PURPLE))
    exp=stamp(f"Expected each run\nA {EXP[0,0]:.0f} · B {EXP[0,1]:.0f}",3.65,-2.65,PURPLE,28)
    return g,pool,exp


def compact_table():
    g=VGroup(label("Observed → expected",-4.65,2.18,26))
    for x,s in ((-.5,"A"),(3.45,"B")):g.add(label(s,x,2.18,26))
    for row,y in enumerate((1.60,1.02)):
        c=(ORANGE,PURPLE)[row]
        g.add(label(("Treatment","Control")[row],-4.65,y,28,c))
        for col,x in enumerate((-.5,3.45)):
            g.add(label(f"{OBS[row,col]:.0f} → {EXP[row,col]:.0f}",x,y,28,c))
    return g


def chi_ruler(compact=False):
    # A tall ruler diagram leaves room for two separately led cutoff labels.
    box=(1.2,6.05,.15,1.80) if compact else (-5.8,5.85,-2.03,.65)
    p=Plot(box,(0,10),(0,1),xticks=tuple((v,str(v)) for v in (0,2,4,6,8,10)))
    axis=VGroup(p.parts[0],*p.parts[2:])
    if compact:
        head=label(f"χ² = {CHI:.2f}",3.65,2.25,30,ORANGE)
        meta=label("computed · simulated · df = 1",3.6,-.54,26)
        bar_y=.48; height=.45
    else:
        head=label("χ² = Σ (o − e)² / e",-3.8,.40,30)
        meta=label("computed · simulated · df = 1",-3.9,-2.72,26)
        bar_y=-1.35; height=.65
    axis.add(head,meta)
    segments=VGroup(); start=0.
    for term in TERMS.flat:
        x0=p.pt(start,0)[0]; x1=p.pt(start+term,0)[0]
        segments.add(Rectangle(width=x1-x0,height=height,color=ORANGE,stroke_width=1.6,
            fill_color=ORANGE,fill_opacity=.72).move_to([(x0+x1)/2,bar_y,0]))
        start+=term
    cuts=VGroup()
    for i,(v,prob) in enumerate(((CRIT05,"0.05"),(CRIT01,"0.01"))):
        x=p.pt(v,0)[0]
        yy=(1.15 if i==0 else 1.77) if compact else (-.45 if i==0 else .25)
        cuts.add(Line([x,p.y0-.10,0],[x,yy-.22,0],color=RED,stroke_width=2.5),
                 label(f"{v:.2f}" if compact else f"{v:.2f} (p = {prob})",x,yy,26,RED))
    result=label(f"χ² = {CHI:.2f} · p ≈ {math.erfc(math.sqrt(CHI/2)):.3f}",3.25,-2.72,28,ORANGE)
    return axis,segments,cuts,result


class S00Title(TitleCard):
    TITLE="Testing a Response"
    LESSON=LESSON
    def construct(self):
        world(self); a,bugs,_=arena(n=12); self.add(a,bugs); twitches(bugs)
        panel=RoundedRectangle(width=5.6,height=4.55,corner_radius=.18,color=TEXT,stroke_opacity=.3).move_to([3.5,-.4,0])
        self.add(panel,label(self.TITLE,3.5,.05,40),label("Behaviour: Responding\nand Communicating",3.5,-1,26,GOLD))
        self.wait(2)


class S01Question(SpokenScene):
    def construct(self):
        world(self); a,bugs,_=arena(log=True); self.add(a,bugs); twitches(bugs)
        self.add(label("A damp log.\nA crowd beneath it.",3.45,.45,34))
        self.at("Did they choose it")
        q=stamp("Did they choose it?",3.45,-.65,size=36)
        self.play(FadeIn(q),run_time=.35)
        self.at("wandering without steering")
        self.play(FadeIn(label("A crowd without\nsteering?",3.45,-2.1,32,ORANGE)),run_time=.35)
        self.finish()


class S02TaxisKinesis(SpokenScene):
    def construct(self):
        world(self); a,bugs,trunk=arena(log=True); self.add(a,bugs)
        directed=stamp("taxis: directed",3.45,.8,ORANGE,34)
        self.add(label("Two responses\nto a cue",3.45,1.95,32),directed)
        self.at("Animals move")
        self.play(FadeOut(trunk,shift=UP*.35),FadeOut(bugs),run_time=.5)
        dots=VGroup(*[woodlouse().move_to([-5.55,y,0]) for y in (.8,-.3,-1.45)])
        arrows=VGroup(*[Arrow(m.get_center(),[-1.7,m.get_y(),0],color=ORANGE,buff=.18,stroke_width=4) for m in dots])
        self.add(dots)
        self.at("Directed steering")
        self.play(Create(arrows),run_time=.4)
        self.play(*[m.animate.shift(RIGHT*3.8) for m in dots],run_time=1.3)
        self.at("taxis")
        self.play(Indicate(directed,color=ORANGE,scale_factor=1.03),run_time=.4)
        self.at("A change in speed")
        kin=stamp("kinesis: undirected\nspeed change",3.45,-1.2,ORANGE,32)
        self.play(FadeOut(arrows),FadeOut(dots),FadeIn(kin),run_time=.25)
        # Short random walks computed with reflection within each demonstration
        # patch, so the fast dry example never stops on the dashed divider.
        rng=np.random.default_rng(11); paths=VGroup(); movers=VGroup()
        for x,y,speed in ((-5.4,.55,.5),(-5.0,-1.4,.5),(-2.05,.55,.12),(-2.05,-1.4,.12)):
            local=np.array([0.,0.]); pts=[[x,y,0]]
            for _ in range(14):
                ang=rng.uniform(0,2*PI); local+=speed*np.array([math.cos(ang),math.sin(ang)])
                local=.52-np.abs(np.mod(local+.52,2.08)-1.04)
                pts.append([x+local[0],y+local[1],0])
            path=VMobject(color=ORANGE,stroke_width=3).set_points_as_corners(pts)
            paths.add(path); movers.add(woodlouse().move_to(pts[0]))
        self.add(movers)
        self.play(*[Create(p) for p in paths],*[MoveAlongPath(m,p) for m,p in zip(movers,paths)],run_time=2.4)
        self.finish()


class S03KinesisSim(SpokenScene):
    def construct(self):
        world(self); a,_,_=arena(n=0)
        a.remove(a[-1]); a[:4].stretch(.82,1,about_point=[0,1.87,0]); self.add(a)
        self.add(label("dry: step 2.0",-4.9,1.50,26,GOLD),label("humid: step 0.8",-2.1,1.50,26,GOLD))
        # Keep speed labels on the arena, with open space above all walkers.
        history=random_walk(); progress=ValueTracker(0)
        bugs=VGroup(*[Dot(walk_point(p)*[1, .65,1]+DOWN*.18,radius=.046,color=WHITE) for p in history[0]])
        def update(m):
            f=float(np.clip(progress.get_value(),0,3000)); i=min(int(f),2999)
            ps=history[i]*(1-(f-i))+history[i+1]*(f-i)
            for dot,pt in zip(m,ps):dot.move_to(walk_point(pt)*[1,.65,1]+DOWN*.18)
        bugs.add_updater(update); self.add(bugs)
        p,heads,bands,lines,dots,vals=kinesis_plot(); self.add(p.parts,heads,dots[0],vals[0])
        self.add(label("schematic · 50 woodlice\n100 replicate arenas · ±1 SD",-3.5,-3.43,26))
        counter=always_redraw(lambda:label(f"step {int(progress.get_value()):,}",-3.5,-2.12,28,ORANGE))
        self.add(counter)
        # Every plot segment and SD quadrilateral appears as its arena steps run.
        durations=(4.1,3.8,2.1,2.7)
        for i,duration in enumerate(durations,1):
            def partial_band(m,alpha,i=i):
                x=STEPS[i-1]+alpha*(STEPS[i]-STEPS[i-1])
                y=MEANS[i-1]+alpha*(MEANS[i]-MEANS[i-1])
                sd=SDS[i-1]+alpha*(SDS[i]-SDS[i-1])
                m.become(Polygon(p.pt(STEPS[i-1],MEANS[i-1]+SDS[i-1]),p.pt(x,y+sd),p.pt(x,y-sd),
                    p.pt(STEPS[i-1],MEANS[i-1]-SDS[i-1]),stroke_width=0,fill_color=ORANGE,fill_opacity=.14))
            self.add(bands[i-1])
            self.play(progress.animate.set_value(float(STEPS[i])),Create(lines[i-1]),UpdateFromAlphaFunc(bands[i-1],partial_band),
                      run_time=duration,rate_func=linear)
            self.add(dots[i],vals[i])
        self.at("Slower steps")
        # Final computed result has five seconds to land.
        self.play(FadeOut(counter),run_time=.2)
        self.play(FadeIn(label("End count alone cannot tell\ntaxis from kinesis",-3.5,-2.66,28)),run_time=.35)
        self.finish()


class S04ChamberSetup(SpokenScene):
    def construct(self):
        world(self); tube,flies=chamber(center=True); self.add(tube)
        bars,_=count_bars(); self.add(bars)
        self.add(label("Independent variable:\nlight vs shade",-3.5,2.30,27,GOLD),
                 label("schematic · simulated: 100 flies",-3.5,-3.48,26))
        self.at("Fruit flies enter")
        self.play(FadeIn(flies),run_time=.4)
        _,settled=chamber()
        self.at("lit at one end")
        self.play(*[m.animate.move_to(n.get_center()) for m,n in zip(flies,settled)],run_time=1.7)
        self.at("The light difference")
        self.play(FadeIn(treatment_label()),run_time=.3)
        self.at("The number of flies")
        # Anticipate the end of the sentence so both captions have >4 s dwell.
        self.play(FadeIn(label("Count once",-3.5,-1.55,31,ORANGE)),
                  FadeIn(label("Dependent variable:\nend count",-3.5,-2.45,29,ORANGE)),run_time=.35)
        self.finish()


class S05PredictSetup(SpokenScene):
    def construct(self):
        top,flies,_,_=chamber_world(self)
        bars,_=count_bars();self.add(bars)
        self.at("Most flies finished")
        self.play(Indicate(flies[:70],color=ORANGE,scale_factor=1.02),run_time=.5)
        self.at("Is that result enough")
        q=stamp(QUESTION,3.45,-.35,size=34)
        self.play(FadeOut(bars),run_time=.2)
        self.play(FadeIn(q),run_time=.2)
        self.at("a control run")
        bottom,bflies=chamber(-1.92,True,True)
        self.play(FadeIn(bottom),FadeIn(bflies),run_time=.4)
        self.finish()


class S06Predict(Scene):
    def construct(self):
        predict_world(self)
        clock=ValueTracker(5)
        ring=always_redraw(lambda:Arc(radius=.37,start_angle=PI/2,
            angle=-TAU*max(.001,clock.get_value()/5),color=GOLD,stroke_width=5).move_arc_center_to([5.85,2.12,0]))
        digit=always_redraw(lambda:label(str(max(0,math.ceil(clock.get_value()))),5.85,2.12,28,GOLD))
        self.add(ring,digit)
        self.play(clock.animate.set_value(0),run_time=5,rate_func=linear)


def bias_cue(kind):
    # All cues sit directly beside/below the shaded control tube.
    x,y=-3.5,-2.00
    if kind==0:
        shape=VGroup(Line([x-1,y-.18,0],[x+1,y+.18,0],color=GOLD,stroke_width=5),
                     Arc(radius=.42,start_angle=0,angle=.20,color=GOLD).move_to([x-1,y-.35,0]))
        name="tilt"
    elif kind==1:
        shape=VGroup(*[Arrow([x-1,y+d,0],[x+1,y+d,0],buff=0,color=GOLD,stroke_width=2.5) for d in (-.25,0,.25)])
        name="airflow"
    else:
        shape=VGroup(*[Dot([x-.9+j*.3,y+.2*math.sin(j*1.8),0],radius=.05+j*.009,color=GOLD) for j in range(7)])
        name="scent"
    text=label(name,-1.36,y,26,GOLD)
    # A fixed square X remains readable regardless of the cue's aspect ratio.
    cross=VGroup(Line([x-.40,y-.40,0],[x+.40,y+.40,0],color=PURPLE,stroke_width=6),
                 Line([x-.40,y+.40,0],[x+.40,y-.40,0],color=PURPLE,stroke_width=6))
    return VGroup(shape,text),cross


class S07ControlWhy(SpokenScene):
    def construct(self):
        (top,flies,bottom,bflies),q=predict_world(self)
        self.at("Yes")
        self.play(FadeOut(q),run_time=.2)
        solid,_=chamber(-1.92,True)
        self.play(ReplacementTransform(bottom,solid),FadeOut(bflies),run_time=.35)
        bars,_=count_bars(); self.add(bars)
        self.add(label("same source · same time",-3.5,2.28,26,PURPLE))
        previous=None
        for kind,phrase in enumerate(("A tilted tube","stray airflow","lingering scent")):
            self.at(phrase)
            if previous is not None:self.play(FadeOut(previous),run_time=.15)
            cue,cross=bias_cue(kind)
            self.play(FadeIn(cue),run_time=.16)
            self.play(Create(cross),run_time=.22)
            previous=VGroup(cue,cross)
        self.at("Running a matching tube")
        self.play(FadeOut(previous),run_time=.2)
        _,cloud=chamber(-1.92,True,center=True)
        _,settled=chamber(-1.92,True)
        self.add(cloud)
        grouped,_=count_bars(True)
        self.play(FadeOut(bars),run_time=.15)
        self.play(FadeIn(grouped),FadeIn(label("checks\ntube\nbias",.05,-1.7,26,PURPLE)),run_time=.2)
        self.play(*[m.animate.move_to(n.get_center()) for m,n in zip(cloud,settled)],run_time=1.2)
        self.play(FadeIn(label("Control: A 50 · B 50",-3.5,-3.02,28,PURPLE)),run_time=.25)
        self.at("checks for that bias")
        self.play(Indicate(solid,color=PURPLE,scale_factor=1.02),run_time=.5)
        self.at("Here")
        self.play(Indicate(grouped,color=PURPLE,scale_factor=1.015),run_time=.6)
        self.finish()


class S08PooledExpected(SpokenScene):
    def construct(self):
        chamber_world(self,control=True)
        table,pool,exp=data_table(); self.add(table)
        self.at("test the null hypothesis")
        self.play(FadeIn(label("Null: light has no effect",3.55,2.30,28,PURPLE)),run_time=.3)
        self.at("both runs share")
        note=label("same expected split",3.55,-2.65,28,PURPLE)
        self.play(FadeIn(note),run_time=.3)
        self.at("Pooling both runs")
        self.play(FadeOut(note),FadeIn(pool),FadeIn(exp),run_time=.4)
        self.play(FadeIn(label("Pool both runs;\ncontrol is not error-free",3.65,-3.48,26,PURPLE)),run_time=.3)
        self.finish()


class S09Chisquare(SpokenScene):
    def construct(self):
        world(self)
        # The worked cells occupy the left; a tall, scaled ruler fills the right.
        self.add(label("Observed → expected",-3.6,2.25,28))
        for x,name in ((-2.6,"A"),(-.95,"B")):self.add(label(name,x,1.70,26))
        for row,y in enumerate((1.13,.57)):
            c=(ORANGE,PURPLE)[row]
            self.add(label(("Treatment","Control")[row],-4.85,y,26,c))
            for col,x in enumerate((-2.6,-.95)):
                self.add(label(f"{OBS[row,col]:.0f} → {EXP[row,col]:.0f}",x,y,26,c))
        self.add(label("χ² = Σ (o − e)² / e",-3.55,-.05,29))
        p=Plot((.78,6.05,-2.13,1.90),(0,10),(0,1),xticks=tuple((v,str(v)) for v in (0,2,4,6,8,10)))
        chi_head=label("χ² statistic",3.45,2.28,32)
        self.add(p.parts[0],*p.parts[2:],chi_head,
                 label("computed · simulated · df = 1",3.45,1.82,26))
        cuts=VGroup()
        for v,prob,yy in ((CRIT05,"0.05",.40),(CRIT01,"0.01",1.25)):
            x=p.pt(v,0)[0]
            cuts.add(Line([x,-2.23,0],[x,yy-.25,0],color=RED,stroke_width=3),
                     label(f"{v:.2f} (p = {prob})",x,yy,26,RED))
        self.add(cuts)
        self.at("building")
        cells=VGroup()
        for i,term in enumerate(TERMS.flat):
            row,col=divmod(i,2)
            text=f"{('Treatment','Control')[row]} {('A','B')[col]}:  {term:.2f}"
            cells.add(label(text,-3.6,-.67-i*.46,26,ORANGE))
        self.play(FadeIn(cells),run_time=.3)
        start=0.
        for term in TERMS.flat:
            x0=p.pt(start,0)[0];x1=p.pt(start+term,0)[0]
            segment=Rectangle(width=x1-x0,height=.85,color=ORANGE,fill_color=ORANGE,fill_opacity=.72,
                stroke_width=1.6).move_to([(x0+x1)/2,-1.42,0])
            self.play(GrowFromEdge(segment,LEFT),run_time=.48);start+=term
        self.add(label(f"1.67 + 2.50 + 1.67 + 2.50 ≈ {CHI:.2f}",-3.5,-2.45,26,ORANGE))
        self.at("With one degree of freedom")
        self.play(Indicate(cuts,color=RED,scale_factor=1.01),run_time=.3)
        self.at("the value lands")
        self.play(Transform(chi_head,label(f"χ² = {CHI:.2f} · p ≈ {math.erfc(math.sqrt(CHI/2)):.3f}",3.45,2.28,28,ORANGE)),run_time=.3)
        self.at("so reject")
        badge=stamp(f"{CHI:.2f} > {CRIT05:.2f} → reject null",0,-3.03,RED,28)
        self.play(FadeIn(badge),run_time=.3)
        self.at("The control checks")
        self.play(FadeIn(label("Fair test: control checks bias; χ² checks chance.",0,-3.60,28)),run_time=.3)
        self.finish()


class S10ChiLimit(SpokenScene):
    def construct(self):
        top,flies,_,_=chamber_world(self)
        axis,segments,cuts,_=chi_ruler(True);self.add(axis,segments,cuts)
        self.at("Rejecting the null")
        self.play(FadeIn(label("Chance is a poor fit",3.6,-1.12,30)),run_time=.3)
        self.at("It cannot tell")
        self.play(FadeIn(stamp("taxis?   /   kinesis?\nχ² cannot tell which",3.6,-2.25,ORANGE,29)),run_time=.35)
        self.at("And counting each fly once")
        one=fly().set_height(1.16).move_to([-4.6,-1.75,0])
        self.play(FadeIn(one),FadeIn(label("✓",-3.3,-1.75,48,WHITE)),run_time=.35)
        self.play(FadeIn(label("Count once: no double counting",-3.5,-2.85,26)),run_time=.3)
        self.finish()


def fish(x,y,size=.65,color=WHITE):
    body=Ellipse(width=.8,height=.35,color=color,fill_color=color,fill_opacity=.17)
    tail=Polygon([-.36,0,0],[-.65,.23,0],[-.65,-.23,0],color=color,fill_opacity=.2)
    eye=Dot([.22,.06,0],radius=.025,color=color)
    fin=Line([-.05,.16,0],[.10,.34,0],color=color,stroke_width=1.4)
    return VGroup(tail,body,eye,fin).set_width(size).move_to([x,y,0])


def quadruped(x,y,size=1,elk=False,color=WHITE):
    body=Ellipse(width=1.45,height=.65,color=color,fill_color=color,fill_opacity=.14)
    head=Polygon([.5,.17,0],[.9,.5,0],[1.2,.32,0],[.9,.06,0],color=color,fill_opacity=.15)
    legs=VGroup(*[Line([q,-.18,0],[q+.09,-.85,0],color=color,stroke_width=3) for q in (-.5,-.18,.35,.58)])
    tail=Line([-.6,.03,0],[-1,-.32,0],color=color,stroke_width=3)
    g=VGroup(body,head,legs,tail)
    if elk:
        for side in (-1,1):
            g.add(Line([.88,.44,0],[.88+side*.25,1.08,0],color=color,stroke_width=2),
                  Line([.88+side*.13,.80,0],[.88+side*.43,.95,0],color=color,stroke_width=2))
    else:g.add(Triangle(color=color,fill_opacity=.15).scale(.13).move_to([.8,.52,0]))
    return g.set_width(size).move_to([x,y,0])


def grazer(x,y,feeding=False,size=1.):
    # Round-eared herd animal, with an upright neck for the sentinel.
    body=Ellipse(width=1.,height=.5,color=WHITE,fill_opacity=.13)
    legs=VGroup(*[Line([q,-.17,0],[q,-.65,0],color=WHITE,stroke_width=2) for q in (-.34,-.12,.27,.4)])
    if feeding:
        neck=Line([.37,0,0],[.67,-.42,0],color=WHITE,stroke_width=4)
        head=Ellipse(width=.30,height=.18,color=WHITE,fill_opacity=.2).rotate(-.5).move_to([.68,-.47,0])
    else:
        neck=Line([.35,.1,0],[.48,.66,0],color=WHITE,stroke_width=4)
        head=Ellipse(width=.38,height=.20,color=WHITE,fill_opacity=.2).move_to([.57,.70,0])
        head.add(Line([.47,.77,0],[.42,.92,0],color=WHITE),Line([.6,.79,0],[.63,.92,0],color=WHITE))
    return VGroup(body,legs,neck,head).set_width(size).move_to([x,y,0])


def panels():
    return VGroup(*[RoundedRectangle(width=4.05,height=4.70,corner_radius=.16,color=TEXT,
            stroke_opacity=.35,fill_color=TEXT,fill_opacity=.025).move_to([x,-.12,0]) for x in (-4.3,0,4.3)])


class S11Cooperation(SpokenScene):
    def construct(self):
        world(self,(0,1,2,3)); boxes=panels(); self.add(boxes)
        self.add(label("schematic",0,-2.73,26))
        # Populate all three panels from the first beat; highlight the active one.
        self.add(label("school",-4.3,1.82,30),label("shared hunt",0,1.82,30),label("group vigilance",4.3,1.82,28))
        clock=ValueTracker(0); clock.add_updater(lambda m,dt:m.increment_value(dt));self.add(clock)
        school=VGroup()
        for j in range(10):
            f=fish(0,0,.63)
            theta=j*TAU/10; radius=.74 if j%2 else 1.22
            def swim(m,dt,theta=theta,radius=radius):
                a=theta+clock.get_value()*.16
                center=np.array([-4.3+radius*math.cos(a),-.28+.73*radius*math.sin(a),0])
                direction=np.array([-radius*math.sin(a),.73*radius*math.cos(a),0])
                m.become(fish(0,0,.63).rotate(math.atan2(direction[1],direction[0])).move_to(center))
            f.add_updater(swim);school.add(f)
        predator=fish(-5.2,-1.6,1.18,RED)
        predator.add_updater(lambda m,dt:m.shift(RIGHT*.03*math.cos(clock.get_value()*.4)*dt))
        elk=quadruped(.25,-.2,1.95,True)
        wolves=VGroup(quadruped(-1.05,-1.52,1.12),quadruped(1.05,-1.42,1.12),quadruped(-1.00,.73,1.02))
        paths=VGroup(Arrow([-1.3,-.75,0],[-.65,-.25,0],color=ORANGE,buff=.02,stroke_width=3),
                      Arrow([1.28,-.8,0],[.9,-.3,0],color=ORANGE,buff=.02,stroke_width=3),
                      Arrow([-.9,.42,0],[-.25,.20,0],color=ORANGE,buff=.02,stroke_width=3))
        sentinel=grazer(3.55,.35,False,1.0)
        feeders=VGroup(grazer(3.45,-1.45,True,.95),grazer(5.15,-1.45,True,.95))
        threat=quadruped(5.35,.6,1.,color=RED)
        gaze=Arrow([4.1,.72,0],[4.72,.72,0],color=ORANGE,stroke_width=3,buff=.03)
        self.add(school,predator,elk,wolves,paths,sentinel,feeders,threat,gaze,
                 label("predator",5.25,1.30,26,RED),label("sentinel",3.4,-.50,26))
        self.at("Fish in a tight school")
        self.play(boxes[0].animate.set_stroke(ORANGE,opacity=1),run_time=.35)
        self.at("lower each")
        self.play(FadeIn(label("lower capture risk",-4.3,-2.17,26,GREEN)),run_time=.22)
        self.at("Wolf packs")
        self.play(boxes[1].animate.set_stroke(ORANGE,opacity=1),Indicate(paths,color=ORANGE,scale_factor=1.04),run_time=.5)
        self.at("group vigilance")
        self.play(boxes[2].animate.set_stroke(ORANGE,opacity=1),Indicate(gaze,color=ORANGE,scale_factor=1.06),run_time=.5)
        self.at("Selection keeps cooperation")
        self.play(FadeIn(label("Cooperation persists when individual fitness rises",0,-3.15,28,GREEN)),run_time=.35)
        self.at("directly or through relatives")
        self.play(FadeIn(label("directly or through relatives",0,-3.60,28,GREEN)),run_time=.3)
        self.finish()


def channel_icon(i,x,y):
    if i==0:
        g=VGroup(Ellipse(width=.68,height=.32,color=TEAL),Circle(.10,color=TEAL,fill_opacity=.5))
    elif i==1:
        g=VGroup(*[Arc(radius=r,start_angle=-.65,angle=1.3,color=TEAL,stroke_width=3) for r in (.20,.34,.48)])
    elif i==2:
        g=VGroup(Arc(radius=.23,start_angle=-PI/2,angle=PI,color=TEAL,stroke_width=3).shift(LEFT*.23),
                 Arc(radius=.23,start_angle=PI/2,angle=PI,color=TEAL,stroke_width=3).shift(RIGHT*.23),Dot(radius=.055,color=TEAL))
    elif i==3:
        g=VGroup(Line([-.48,-.23,0],[.48,-.23,0],color=TEAL,stroke_width=1.5),
            VMobject(color=TEAL,stroke_width=3).set_points_as_corners(
                [[-.48,.03,0],[-.20,.03,0],[-.10,.23,0],[.02,-.11,0],[.12,.11,0],[.22,.03,0],[.48,.03,0]]))
    else:
        g=VGroup(*[Dot([j*.15,math.sin(j)*.13,0],radius=.03+j*.007,color=TEAL) for j in range(6)])
    return g.move_to([x,y,0])


class S12FiveChannels(SpokenScene):
    def construct(self):
        world(self,(0,1,2,3))
        names=("Visual","Audible","Tactile","Electrical","Chemical")
        examples=("posture, colouration","song, alarms","grooming, care","aquatic fields","markings, food cues")
        ys=(1.30,.30,-.70,-1.70,-2.70)
        self.add(label("Communication channels",-2.25,2.22,30,TEAL),
                 label("Four recurring jobs",4.35,2.22,28,GREEN),
                 label("Signals change\nreceiver behaviour",4.35,.80,29,TEAL),
                 label("schematic",-5.3,-3.52,26))
        rows=VGroup()
        # Filled rows from the opening; word-synced emphasis guides the scan.
        for i,y in enumerate(ys):
            row=VGroup(Line([-6.25,y-.44,0],[1.7,y-.44,0],color=TEAL,stroke_opacity=.3),
                channel_icon(i,-5.75,y),label(names[i],-4.15,y,28,TEAL),label(examples[i],-.92,y,26))
            rows.add(row)
        self.add(rows)
        for i,phrase in enumerate(("visual","audible","tactile","electrical","chemical")):
            self.at(phrase)
            self.play(Indicate(rows[i][1:3],color=TEAL,scale_factor=1.03),run_time=.22)
        self.at("Sight")
        for i in range(5):
            self.play(Indicate(rows[i][3],color=TEAL,scale_factor=1.025),run_time=.45)
        self.at("four recurring jobs")
        for j,(phrase,name) in enumerate((("settling dominance","dominance"),("finding food","finding food"),
                                        ("holding territory","territory"),("raising reproductive success","reproductive\nsuccess"))):
            self.at(phrase)
            self.play(FadeIn(label(name,4.35,-.52-j*.77,28,GREEN)),run_time=.25)
        self.finish()


class S13Idea(SpokenScene):
    def construct(self):
        strip=world(self,(0,1,2,3)); boxes=panels();self.add(boxes)
        p=Plot((-5.53,-2.85,-1.48,.69),(0,3000),(40,90),xticks=((0,"0"),(3000,"3,000")),yticks=((40,"40"),(80,"80")))
        curve=VMobject(color=ORANGE,stroke_width=4).set_points_as_corners([p.pt(x,y) for x,y in zip(STEPS,MEANS)])
        self.add(p.parts,curve,label("kinesis",-4.3,1.72,31,ORANGE),label("% humid",-4.5,1.10,26),
                 label("step",-4.2,-2.20,26),label("computed · simulated",-4.3,-3.02,26))
        tube=RoundedRectangle(width=3.45,height=1.10,corner_radius=.3,color=ORANGE).move_to([0,.08,0])
        control=RoundedRectangle(width=3.45,height=1.10,corner_radius=.3,color=PURPLE).move_to([0,-1.62,0])
        self.add(tube,control,label("70  |  30",0,.08,30,ORANGE),label("50  |  50",0,-1.62,30,PURPLE),
                 label("Treatment",0,.86,26,ORANGE),label("Control",0,-.86,26,PURPLE),
                 label(f"χ² = {CHI:.2f}",0,1.72,32,ORANGE))
        for i in range(5):
            self.add(channel_icon(i,3.1,1.03-i*.71),
                     label(("visual","audible","tactile","electrical","chemical")[i],4.78,1.03-i*.71,26,TEAL))
        self.add(label("five channels",4.3,1.95,28,TEAL))
        self.at("a clear cue")
        self.play(boxes[0].animate.set_stroke(GOLD,opacity=1,width=4),strip.blocks[0][0].animate.set_fill(GOLD,opacity=.4),run_time=.4)
        self.at("a fair control")
        self.play(boxes[1].animate.set_stroke(PURPLE,opacity=1,width=4),Indicate(control,color=PURPLE,scale_factor=1.02),run_time=.4)
        self.at("honest counts")
        self.play(FadeIn(label("Clear cue · fair control · honest counts",0,-3.62,30)),run_time=.35)
        self.at("From wandering")
        self.play(Indicate(curve,color=ORANGE,scale_factor=1.03),run_time=.7)
        self.at("signaling troops")
        self.play(boxes[2].animate.set_stroke(TEAL,opacity=1,width=4),run_time=.6)
        self.at("every response starts")
        self.play(strip.blocks[1][0].animate.set_fill(WHITE,opacity=.25),strip.blocks[2][0].animate.set_fill(ORANGE,opacity=.4),run_time=.7)
        self.at("can affect survival")
        self.play(strip.blocks[3][0].animate.set_fill(GREEN,opacity=.4),run_time=.7)
        self.finish()


class S14End(EndCard):
    LINE="A control helps test what caused the crowd."
    def construct(self):
        world(self,(0,1,2,3))
        mascot=hex_mascot(1.8).move_to([-4.65,-.55,0])
        self.add(mascot,label("A control helps test\nwhat caused the crowd.",1.2,-.4,39),label(SITE_HOST,1.2,-1.8,26,TEAL))
        self.play(Rotate(mascot.arm,angle=-.5,about_point=mascot.arm.get_start()),rate_func=there_and_back,run_time=.7)
        self.wait(2.8)
