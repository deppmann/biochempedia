"""Chapter 2: carried membrane cartoons and computed first-order onset models.

Every biological object is schematic. The onset curves are evaluated from
1-exp(-t/tau); line styles distinguish coincident plateaus without changing data.
"""
from bp_style import *

ORANGE = "#F29E4C"
PURPLE = "#B58AE8"
BLUE = "#5798FF"  # distinguish ions from the shared teal surface receptors
LESSON_TITLE = "How Cells Signal: Distance, Receptors and Relays"


def label(s, x, y, size=28, color=TEXT):
    return T(s, size, color).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    box = RoundedRectangle(width=t.width+.42, height=t.height+.28,
                           corner_radius=.10, stroke_color=color, stroke_width=2,
                           fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(box, t)


def header(s, color=TEXT):
    return label(s, 0, 3.48, 34, color)


def schematic():
    return label("schematic", -5.55, -3.65, 26)


def leader(a, b, color=TEXT):
    return Line([*a, 0], [*b, 0], color=color, stroke_width=2)


def drift(mobs):
    for i, m in enumerate(mobs):
        origin = m.get_center().copy()
        phase = i*.7
        m.age = 0
        def update(m, dt, origin=origin, phase=phase):
            m.age += dt
            m.move_to(origin+.045*np.array([np.sin(.9*m.age+phase)-np.sin(phase),
                                            np.cos(.7*m.age+phase)-np.cos(phase), 0]))
        m.add_updater(update)


def ion_stream(x, top=3.25, bottom=1.4):
    ions=VGroup(*[ligand(x+(i-1)*.055,top,BLUE,.07) for i in range(3)])
    for i,ion in enumerate(ions):
        ion.age=i*.5
        def flow(m,dt,x=x+(i-1)*.055):
            m.age += dt
            m.move_to([x,top-(m.age%1.5)/1.5*(top-bottom),0])
        ion.add_updater(flow)
    return ions


def breathe(mob):
    mob.age = 0
    def update(m, dt):
        m.age += dt
        m.set_fill(opacity=.20+.06*np.sin(m.age*1.8))
    mob.add_updater(update)
    return mob


def membrane(y=.8, width=12.4, x=0, labels=True):
    core = Rectangle(width=width, height=.68, stroke_width=0,
                     fill_color=TEXT, fill_opacity=.07).move_to([x,y,0])
    lines = VGroup(*[Line([x-width/2,y+dy,0],[x+width/2,y+dy,0],
                          color=TEXT,stroke_width=3) for dy in (-.34,.34)])
    marks = VGroup(*[Line([xx,y-.21,0],[xx,y+.21,0],color=TEXT,
                          stroke_width=1,stroke_opacity=.22)
                     for xx in np.arange(x-width/2+.15,x+width/2,.28)])
    g = VGroup(core,marks,lines)
    if labels:
        g.add(label("outside",-5.55,y+.83,28),label("cytoplasm",-5.45,y-1.0,28))
    return g


def ligand(x,y,color=GOLD,r=.15):
    return Dot([x,y,0],radius=r,color=color)


def gpcr(x=-2.6,y=.65,scale=1,active=False):
    bars=VGroup(*[RoundedRectangle(width=.24,height=1.65,corner_radius=.1,
                 stroke_color=TEAL,stroke_width=3,fill_color=TEAL,fill_opacity=.22)
                 .move_to([-.99+i*.33,0,0]) for i in range(7)])
    joins=VGroup(*[Line([-.99+i*.33,(-1)**i*.78,0],
                        [-.66+i*.33,(-1)**i*.78,0],color=TEAL,stroke_width=4)
                   for i in range(6)])
    inner=Polygon([-.2,-.82,0],[.65,-.82,0],[.65,-1.2,0],
                  [.1 if active else -.2,-1.42 if active else -1.2,0],
                  stroke_color=TEAL,fill_color=TEAL,fill_opacity=.28,stroke_width=3)
    # A separate outer pocket leaves the docked gold dot clear of every loop.
    pocket=VGroup(leader((-.59,.94),(-.59,1.38),TEAL),
                  leader((-.59,.94),(-.07,.94),TEAL),
                  leader((-.07,.94),(-.07,1.38),TEAL))
    return VGroup(bars,joins,inner,pocket).scale(scale,about_point=ORIGIN).shift([x,y,0])


def channel(x=0,y=.8,scale=1,opened=False,pocket=True):
    halves=VGroup(*[RoundedRectangle(width=.62,height=1.8,corner_radius=.16,
                   color=TEAL,fill_color=TEAL,fill_opacity=.22,stroke_width=3)
                   .move_to([dx,0,0]) for dx in (-.66,.66)])
    gate=Line([-.35,0,0],[.35,0,0],color=GREY,stroke_width=10)
    cup=VGroup(leader((-.92,.9),(-.92,1.35),TEAL),
               leader((-.92,.9),(-.40,.9),TEAL),
               leader((-.40,.9),(-.40,1.35),TEAL)) if pocket else VGroup()
    if opened:
        halves[0].shift(LEFT*.13); halves[1].shift(RIGHT*.13)
        cup.shift(LEFT*.13)
        gate.set_opacity(0)
    return VGroup(halves,gate,cup).scale(scale,about_point=ORIGIN).shift([x,y,0])


def receptor(x,y,scale=1):
    body=RoundedRectangle(width=1.6,height=.8,corner_radius=.16,
                          color=PURPLE,fill_color=PURPLE,fill_opacity=.22,stroke_width=3)
    cup=VGroup(leader((-.45,.4),(-.45,.85),PURPLE),
               leader((-.45,.4),(.45,.4),PURPLE),leader((.45,.4),(.45,.85),PURPLE))
    return VGroup(body,cup).scale(scale,about_point=ORIGIN).shift([x,y,0])


def surface_receptor(x):
    body=RoundedRectangle(width=.64,height=1.5,corner_radius=.16,
                          color=TEAL,fill_color=TEAL,fill_opacity=.22,
                          stroke_width=3).move_to([x,.8,0])
    cup=VGroup(leader((x-.32,1.55),(x-.32,2.12),TEAL),
               leader((x-.32,1.55),(x+.32,1.55),TEAL),
               leader((x+.32,1.55),(x+.32,2.12),TEAL))
    return VGroup(body,cup)


def dna(x,y,width=2.8):
    # Flat gene cartoon, never a molecular structure. DNA label sits at its end.
    return VGroup(Line([x-width/2,y,0],[x+width/2,y,0],color=TEXT,stroke_width=4),
                  Rectangle(width=.66,height=.25,color=TEXT,fill_color=TEXT,
                            fill_opacity=.2).move_to([x+.4,y,0]),
                  label("DNA",x+width/2+.52,y,26))


def nuclear_arc(x,y,r):
    # Upper semicircle: convex toward the membrane, arching above DNA.
    return Arc(radius=r,start_angle=0,angle=PI,color=TEXT,stroke_opacity=.5,
               stroke_width=2).shift([x,y,0])


def overview(active=False):
    m=membrane()
    a=gpcr(-4,.8,.70,active); b=channel(0,.8,.70,active)
    c=receptor(3.55,-.35,.65)
    names=VGroup(label("GPCR relay",-4,2.85,28,TEAL),
                 label("ion channel",0,2.85,28,TEAL),
                 label("gene switch",4,2.85,28,PURPLE))
    dots=VGroup(ligand(-4.23,2.18),ligand(-.46,2.18),ligand(3.55,2.18,PURPLE))
    strand=dna(3.9,-2.05,2.35)
    strand[-1].move_to([4,-2.6,0])
    arc=nuclear_arc(4,-2.65,1.8)
    out=VGroup(strand,arc)
    if active:
        dots[2].move_to([3.55,.06,0])
        strand[1].set_color(GREEN)
        out.add(VGroup(*[ligand(-4+dx,-1.7,ORANGE,.10) for dx in (-.5,0,.5)]),
                Arrow([0,-.1,0],[0,-1.7,0],color=BLUE,buff=0),
                leader((3.55,-.61),(3.55,-2.05),PURPLE))
    return VGroup(m,a,b,c,names,dots,out)


def gprotein(x=.5,y=-1.8,on=False):
    text=label("G protein",x,y+.18,28,ORANGE if on else TEXT)
    badge=label("GTP" if on else "GDP",x,y-.39,26,ORANGE if on else TEXT)
    badgebox=RoundedRectangle(width=1.05,height=.48,corner_radius=.08,
                              stroke_color=ORANGE if on else TEXT,stroke_width=2,
                              fill_color=BG,fill_opacity=1).move_to(badge)
    badgebox.layout_ok=True  # the nucleotide badge is intentionally inside the protein cartoon
    badge=VGroup(badgebox,badge)
    box=RoundedRectangle(width=2.2,height=1.5,corner_radius=.18,
                         stroke_color=ORANGE if on else GREY,fill_color=BG,
                         fill_opacity=1,stroke_width=3).move_to([x,y-.02,0])
    return VGroup(box,text,badge)


def cascade_tree():
    pts=[(1.2,.0),(-.05,-.95),(2.45,-.95),(-.8,-1.95),(.7,-1.95),(2.0,-1.95),(3.5,-1.95)]
    nodes=VGroup(*[RoundedRectangle(width=.72,height=.42,corner_radius=.08,
                    color=ORANGE,fill_color=ORANGE,fill_opacity=.24,stroke_width=2)
                    .move_to([x,y,0]) for x,y in pts])
    edges=VGroup(*[Line(nodes[a].get_bottom(),nodes[b].get_top(),
                       color=ORANGE,stroke_width=3) for a,b in ((0,1),(0,2),(1,3),(1,4),(2,5),(2,6))])
    tags=VGroup(*[label("P",x+.57,y,28,ORANGE) for x,y in pts[1:]])
    return VGroup(edges,nodes,tags)


def cascade_base():
    m=membrane(1.55,labels=False)
    r=gpcr(-4.7,1.55,.65,True)
    dot=ligand(-4.914,2.30,r=.11)
    cycl=stamp("adenylyl cyclase",-1.3,1.55,ORANGE,28)
    g=gprotein(-1.3,.48,True)
    return VGroup(m,r,dot,cycl,g)


def cascade_output(glucose=True):
    arrows=VGroup(*[Arrow([x,-2.2,0],[x,-2.65,0],color=GREEN,buff=0,
                           stroke_width=2,max_tip_length_to_length_ratio=.25) for x in (-.8,.7,2,3.5)])
    if glucose:
        product=VGroup(*[ligand(x,-2.95,GREEN,.12) for x in (-.4,.15,.7,1.25,1.8,2.35,2.9)],
                       label("glucose",1.25,-3.38,28,GREEN))
    else:
        product=stamp("glycogen",1.25,-2.99,GREEN,28)
    return VGroup(arrows,product)


def cascade_end():
    w=cascade_base()
    tree=cascade_tree(); out=cascade_output()
    descriptions=VGroup(label("phosphorylation\ncascade",5.0,.1,28,ORANGE),
                        label("protein kinases",5,-1.15,28,ORANGE))
    camp=VGroup(*[ligand(x,.55,ORANGE,.10) for x in (.65,1.05,1.45)],
                label("cAMP",2.55,.75,28,ORANGE))
    return VGroup(w,tree,out,descriptions,camp)


class Plot:
    """Affine log10(seconds) coordinates. The axis lies below the model's zero."""
    def __init__(self,box):
        self.x0,self.x1,self.y0,self.y1=box
        self.parts=VGroup(Line([self.x0,self.y0,0],[self.x1,self.y0,0],color=TEXT,stroke_width=2),
                          Line([self.x0,self.y0,0],[self.x0,self.y1,0],color=TEXT,stroke_width=2))
        for v,s in [(-3,"1 ms"),(-1,"0.1 s"),(1,"10 s"),(np.log10(3600),"1 h")]:
            p=np.array([self.pt(v,0)[0],self.y0,0])
            self.parts.add(Line(p,p+DOWN*.10,color=TEXT),T(s,26).next_to(p,DOWN,buff=.17))
        for v,s in [(0,"0"),(1,"100%")]:
            p=self.pt(-4,v)
            self.parts.add(Line(p,p+LEFT*.10,color=TEXT),T(s,26).next_to(p,LEFT,buff=.15))
        self.parts.add(label("response",-5.35,self.y1+.32,26))
        self.axis_title=label("time since signal (log scale)",.3,self.y0-.78,26)
        self.parts.add(self.axis_title)

    def pt(self,x,y):
        return np.array([self.x0+(x+4)/8*(self.x1-self.x0),
                         self.y0+(y+.05)/1.13*(self.y1-self.y0),0])


def onset_plot(recap=False,reveal=False):
    p=Plot((-5.1,5.65,-1.8,-.05) if recap else
           (-5.1,5.65,-2.5,.95) if reveal else (-5.1,5.65,-1.8,.95))
    curves=VGroup()
    xs=np.linspace(-4,4,801)
    for tau,col,width in ((.001,BLUE,7),(.05,ORANGE,4),(1800,PURPLE,4)):
        ys=-np.expm1(-np.power(10.,xs)/tau)
        trace=VMobject(color=col,stroke_width=width).set_points_as_corners([p.pt(x,y) for x,y in zip(xs,ys)])
        if tau==.05:
            trace=DashedVMobject(trace,num_dashes=65,dashed_ratio=.55)
        curves.add(trace)
    model=label("computed (schematic model)",2.4,-3.57,26)
    if reveal:
        p.axis_title.move_to([.3,-3.14,0])
        model.move_to([2.4,-3.63,0])
    return p,curves,model


def curve_labels(p,recap=False):
    spec=[("channel" if recap else "ion\nchannel:\n~1 ms",-3.1 if recap else -2.8,-1.1 if recap else -.7,-3.45,.30,BLUE),
          ("GPCR" if recap else "GPCR relay:\ntens of ms+",-.8 if recap else .4,-1.25 if recap else -1.15,-1.45,.51,ORANGE),
          ("gene" if recap else "gene switch:\nmin to h",4.0 if recap else 3.0,-.6 if recap else .0,3.25,.63,PURPLE)]
    groups=VGroup()
    for text,x,y,lx,ly,col in spec:
        t=label(text,x,y,26,col)
        point=p.pt(lx,ly)
        end=t.get_left()+LEFT*.12 if point[0]<x else t.get_right()+RIGHT*.12
        groups.add(VGroup(Line(point,end,color=col,stroke_width=2),t))
    return groups


def clock(x,y,question=True,r=.32):
    rim=Circle(r,color=TEXT,stroke_width=2).move_to([x,y,0])
    ticks=VGroup(*[Line([x+(r-.055)*np.cos(a),y+(r-.055)*np.sin(a),0],
                        [x+r*np.cos(a),y+r*np.sin(a),0],color=TEXT,stroke_width=2)
                    for a in (0,PI/2,PI,3*PI/2)])
    hands=VGroup(leader((x,y),(x,y+r*.65)),leader((x,y),(x+r*.5,y)))
    q=label("?",x+.48,y,28) if question else VGroup()
    return VGroup(rim,ticks,hands,q)


QUESTION="Which starts in milliseconds?\nWhy is the other slower?"


def predict_frame():
    p,_,_=onset_plot()
    # The raised carried membrane reserves a real cytoplasmic band for RNA/protein.
    m=membrane(2.7,labels=False)
    a=channel(-3.5,2.7,.38)
    b=VGroup(receptor(3.2,1.4,.36),dna(4.45,1.1,1.5),ligand(3.2,3.25,PURPLE,.10))
    b[1][-1].move_to([5.95,1.1,0])
    names=VGroup(label("muscle: ion channel",-3.4,3.6,28,TEAL),
                 label("uterine: internal receptor",2.6,3.6,28,PURPLE))
    clocks=VGroup(clock(-1.7,1.95),clock(5.8,1.95),label("?",.3,-.45,40))
    gold=ligand(-4.3,3.25,r=.10)
    question=label(QUESTION,0,-3.32,28)
    return VGroup(m,a,b,names,clocks,gold,p.parts,question,schematic())


class S00Title(TitleCard):
    TITLE="Getting the Message Inside"
    LESSON=LESSON_TITLE

    def construct(self):
        w=overview(); self.add(w[0],w[1],w[2],w[3],w[5],w[6],schematic())
        drift(w[5])
        self.add(label(self.TITLE,0,3.35,44),label(self.LESSON,0,-3.05,26))
        self.finish()


class S01Question(SpokenScene):
    def construct(self):
        m=membrane(); dot=ligand(-1.8,2.65)
        glycogen=stamp("glycogen",1,-2.1,GREEN,34)
        mystery=stamp("?",1,-.75,GREEN,40)
        self.add(m,dot,glycogen,mystery,schematic())
        self.play(dot.animate.move_to([-1.8,1.35,0]),run_time=1.05)
        self.play(FadeIn(label("epinephrine",-1.8,2.65,30,GOLD)),run_time=.3)
        self.at("yet the hormone")
        stop=Line([-2.25,1.18,0],[-1.35,1.18,0],color=RED,stroke_width=7)
        note=VGroup(label("stays outside",.1,1.95,30,RED),leader((-1.2,1.9),(-1.55,1.7),RED))
        self.play(Create(stop),dot.animate.shift(UP*.6),run_time=.6)
        self.play(FadeIn(note),run_time=.35)
        drift(VGroup(dot))
        self.at("enzymes deep inside")
        bits=VGroup(*[ligand(.0+i*.5,-2.1+(i%2)*.4,GREEN,.13) for i in range(5)])
        self.play(ReplacementTransform(glycogen,bits),run_time=1)
        drift(bits)
        self.at("How does a signal")
        self.play(FadeIn(label("Locked outside: how does it act inside?",0,-3.02,32)),run_time=.45)
        self.finish()


class S02MembraneSort(SpokenScene):
    def construct(self):
        m=membrane(); rs=VGroup(surface_receptor(-3.65),surface_receptor(-1.8))
        dots=VGroup(ligand(-3.65,2.7,r=.24),ligand(-1.8,2.7,r=.13))
        rec=receptor(3,-1.2,.9); ster=ligand(3,2.7,PURPLE,.13)
        self.add(m,rs,dots,rec,ster,schematic())
        core=VGroup(label("fatty lipid core",.7,-.1,28),leader((.7,.12),(.7,.8)))
        self.play(m[0].animate.set_fill(RED,.15),FadeIn(core),dots.animate.shift(DOWN*.4),run_time=1.1)
        self.play(dots.animate.shift(UP*.25),run_time=.8)
        self.at("Large polar")
        self.play(dots.animate.shift(DOWN*.35),run_time=.7)
        self.at("like insulin and epinephrine")
        names=VGroup(label("insulin",-3.65,3.2,28,GOLD),label("epinephrine",-1.45,3.2,28,GOLD))
        self.play(FadeIn(names),run_time=.35)
        self.at("stay outside")
        self.play(dots.animate.shift(UP*.2),run_time=.45)
        self.at("binding surface receptors")
        self.play(dots[0].animate.move_to([-3.65,1.83,0]),dots[1].animate.move_to([-1.8,1.83,0]),
                  names.animate.shift(DOWN*.55),run_time=.8)
        self.play(FadeIn(label("surface receptors",-2.9,-1.25,28,TEAL)),run_time=.3)
        self.at("Small non polar steroids")
        self.play(ster.animate.shift(DOWN*.2),run_time=.35)
        self.at("like estrogen")
        name=label("estrogen",4.25,2.5,28,PURPLE)
        self.play(FadeIn(name),run_time=.3)
        self.at("slip through")
        recname=label("intracellular receptor",3,-2.35,28,PURPLE)
        self.play(ster.animate.move_to([3,-.64,0]),name.animate.move_to([4.35,-.64,0]),
                  FadeIn(recname),run_time=1.0)
        breathe(rec[0])
        self.finish()


class S03Sutherland(SpokenScene):
    def construct(self):
        self.add(membrane(2.65,labels=False),header("Sutherland & Rall · late 1950s"),schematic())
        source=VGroup(Arc(radius=.8,start_angle=.25,angle=5.2,color=TEXT).shift([-4.9,.7,0]),
                      label("liver",-4.9,.7,30))
        def vessel(x):
            return VGroup(leader((x-1.1,1.2),(x-1.1,-1.85)),
                          leader((x-1.1,-1.85),(x+1.1,-1.85)),
                          leader((x+1.1,-1.85),(x+1.1,1.2)))
        a,b=vessel(-1.55),vessel(3.65)
        split=VGroup(Arrow([-4.05,.7,0],[-2.9,.6,0],buff=.05,color=TEXT),
                     VMobject(color=TEXT,stroke_width=2).set_points_as_corners([
                         [-4.65,-.2,0],[-4.65,-3.0,0],[3.65,-3.0,0],[3.65,-2.55,0]]),
                     Triangle(color=TEXT,fill_color=TEXT,fill_opacity=1).scale(.08).move_to([3.65,-2.55,0]))
        fragments=VGroup(*[Rectangle(width=.4,height=.22,color=TEXT,fill_opacity=.3)
                           .rotate(i*.4).move_to([-2.1+(i%3)*.5,-1.35+(i//3)*.5,0]) for i in range(6)])
        liquid=Rectangle(width=2.15,height=1.65,stroke_width=0,fill_color=TEXT,fill_opacity=.07).move_to([3.65,-1.0,0])
        self.add(source,a,b)
        self.play(Create(split),FadeIn(fragments),FadeIn(liquid),run_time=1.5)
        self.at("separated liver particles")
        self.play(FadeIn(label("particles",-1.55,-2.2,28)),run_time=.35)
        self.at("including membrane pieces")
        self.play(FadeIn(label("incl. membrane pieces",-1.55,-2.65,26)),run_time=.35)
        self.at("from the soluble liquid")
        self.play(FadeIn(label("soluble liquid",3.65,-2.2,28)),run_time=.35)
        epi=ligand(-1.55,1.5)
        self.at("Epinephrine needed the particles")
        epiname=label("epinephrine",-1.55,1.95,28,GOLD)
        self.play(FadeIn(epi),FadeIn(epiname),run_time=.25)
        self.play(epi.animate.move_to([-1.55,-.3,0]),epiname.animate.move_to([-1.55,1.7,0]),run_time=.8)
        self.play(Create(leader((-.9,1.42),(-1.4,-.06),GOLD)),run_time=.25)
        self.play(fragments.animate.set_color(ORANGE),run_time=.3)
        self.at("yet the active factor")
        dots=VGroup(*[ligand(-1.55,-.5,ORANGE,.10) for _ in range(8)])
        arrow=Arrow([-.2,-.4,0],[2.35,-.4,0],color=ORANGE,buff=.05)
        self.play(GrowArrow(arrow),run_time=.3)
        self.add(dots)
        self.play(*[d.animate.move_to([3.0+(i%3)*.6,-1.5+(i//3)*.5,0]) for i,d in enumerate(dots)],run_time=1.1)
        drift(dots)
        self.at("The particles made a soluble second messenger")
        self.play(FadeIn(label("second messenger:\ncAMP",3.65,1.65,30,ORANGE)),run_time=.5)
        self.finish()


class S04GpcrSwitch(SpokenScene):
    def construct(self):
        m=membrane(.65); r=gpcr(-2.6,.65,1.55); g=gprotein(.8,-1.9)
        dot=ligand(-3.11,3.0,r=.19)
        self.add(m,r,g,dot,header("Door 1 · GPCR"),schematic())
        self.play(dot.animate.shift(DOWN*.3),
                  LaggedStart(*[Indicate(b,color=TEAL,scale_factor=1.04) for b in r[0]],lag_ratio=.18),run_time=2)
        self.at("crossing the membrane seven times")
        self.play(LaggedStart(*[Indicate(b,color=TEAL,scale_factor=1.04) for b in r[0]],lag_ratio=.16),run_time=1.4)
        self.at("Epinephrine docks outside")
        self.play(dot.animate.move_to([-3.1115,2.4325,0]),run_time=.65)
        self.play(FadeIn(label("epinephrine",-.5,2.65,28,GOLD)),run_time=.3)
        self.at("reshaping the receptor's inner domain")
        self.play(Transform(r,gpcr(-2.6,.65,1.55,True)),run_time=.85)
        self.at("That activates a G protein")
        self.play(g.animate.move_to([-1.0,-2.1,0]),run_time=.6)
        self.at("swapping GDP for GTP")
        old=stamp("GDP",1.55,-2.9,TEXT,26)
        self.play(TransformFromCopy(g[2],old),run_time=.45)
        self.play(Transform(g,gprotein(-1.0,-2.1,True)),old.animate.shift(RIGHT*.8).set_opacity(0),run_time=.65)
        self.play(FadeIn(label("G protein ON",2.25,-2.1,30,ORANGE)),run_time=.3)
        self.finish()


class S05Cascade(SpokenScene):
    def construct(self):
        # One smooth pullback at the start; receptor scale stays fixed thereafter.
        m=membrane(.65,labels=False); r=gpcr(-2.6,.65,1.55,True)
        dot=ligand(-3.1115,2.4325,r=.19); g=gprotein(-1,-2.1,True)
        self.add(m,r,dot,g,header("The message is relayed"),schematic())
        base=cascade_base()
        cycl=base[3].copy().set_color(TEXT)
        self.play(Transform(m,base[0]),Transform(r,base[1]),Transform(dot,base[2]),
                  Transform(g,gprotein(-3.4,-.25,True)),FadeIn(cycl),run_time=1.15)
        atp=stamp("ATP",2.7,-.25,TEXT,28)
        self.play(FadeIn(atp),run_time=.25)
        self.at("activates adenylylcyclase")
        self.play(Transform(g,base[4]),Transform(cycl,base[3]),run_time=.8)
        self.at("converting a TP",lead=.55)
        self.play(atp.animate.move_to([.95,.65,0]),run_time=.8)
        self.at("into cyclic")
        camp=VGroup(*[ligand(-.1,1.3,ORANGE,.10) for _ in range(4)])
        ctext=label("cAMP",2.55,.75,28,ORANGE)
        self.play(FadeOut(atp),FadeIn(camp),FadeIn(ctext),run_time=.3)
        self.play(*[d.animate.move_to([.6+i*.4,.55,0]) for i,d in enumerate(camp)],run_time=.6)
        tree=cascade_tree()
        self.at("That starts a phosphorylation cascade",lead=.5)
        self.play(FadeIn(tree[1][0]),run_time=.25)
        self.play(camp[1].animate.move_to(tree[1][0].get_top()+UP*.12),run_time=.45)
        self.play(Indicate(tree[1][0],color=ORANGE,scale_factor=1.06),run_time=.4)
        desc=VGroup(label("phosphorylation\ncascade",5,.1,28,ORANGE),
                    label("protein kinases",5,-1.15,28,ORANGE))
        self.play(FadeIn(desc[0]),run_time=.3)
        self.at("Protein kinases add phosphate tags",lead=.5)
        self.play(Create(tree[0][:2]),FadeIn(tree[1][1:3]),FadeIn(tree[2][:2]),FadeIn(desc[1:]),run_time=.8)
        self.at("down a branching chain")
        self.play(Create(tree[0][2:]),FadeIn(tree[1][3:]),FadeIn(tree[2][2:]),run_time=.8)
        glyc=cascade_output(False)
        self.at("and the final enzymes",lead=.5)
        self.play(FadeIn(glyc),run_time=.5)
        self.at("break glycogen into glucose",lead=.4)
        self.play(FadeOut(glyc[1]),run_time=.2)
        self.play(FadeIn(cascade_output()[1]),run_time=.6)
        self.finish()


class S06Amplification(SpokenScene):
    def construct(self):
        w=cascade_end(); self.add(w,schematic())
        self.play(Indicate(w[1][1],color=ORANGE,scale_factor=1.03),run_time=.8)
        bracket=VGroup(leader((4.55,.3),(4.55,-2.23),ORANGE),
                       leader((4.25,.3),(4.55,.3),ORANGE),leader((4.25,-2.23),(4.55,-2.23),ORANGE))
        name=label("amplification",5.25,-.95,30,ORANGE).rotate(PI/2)
        self.at("the relay amplifies")
        self.play(FadeOut(w[3]),Create(bracket),FadeIn(name),run_time=.6)
        self.at("a tiny outside signal into a large response")
        self.play(Indicate(w[0][2],color=GOLD,scale_factor=1.2),run_time=.5)
        self.play(Indicate(w[2][1],color=GREEN,scale_factor=1.06),run_time=.5)
        self.at("Whether a signal crosses the membrane")
        full=overview()
        self.play(FadeOut(VGroup(w[0][3],w[0][4],w[1],w[2],w[4],bracket,name)),
                  Transform(w[0][0],membrane(.8,labels=False)),Transform(w[0][1],full[1]),Transform(w[0][2],full[5][0]),
                  FadeIn(VGroup(full[2],full[3],full[4],full[5][1:],full[6])),run_time=1.0)
        self.clear(); self.add(full,schematic())
        drift(full[5])
        self.at("sets where its receptor sits")
        self.play(Indicate(full[3],color=PURPLE,scale_factor=1.05),run_time=.5)
        self.at("the receptor's design sets how the message enters")
        self.play(FadeIn(label("Receptor location and design",0,-3.0,32)),run_time=.5)
        self.finish()


class S07Channel(SpokenScene):
    def construct(self):
        old=overview(); self.add(old,schematic())
        m=membrane(); pore=channel(scale=1.35)
        ions=VGroup(*[ligand(x,2.1,BLUE,.13) for x in (1.5,2.1,2.7)])
        self.play(Transform(old[0],m),Transform(old[2],pore),
                  FadeOut(VGroup(old[1],old[3],old[4],old[5],old[6])),FadeIn(ions),run_time=.85)
        self.clear(); self.add(m,pore,ions,schematic())
        drift(ions)
        self.at("At skeletal muscle")
        self.play(FadeIn(label("skeletal muscle",0,-3.25,32)),run_time=.35)
        ach=ligand(-.891,3.0,r=.18)
        self.at("acetylcholine binds the outer pocket",lead=.5)
        self.play(FadeIn(ach),run_time=.2)
        self.play(ach.animate.move_to([-.891,2.3525,0]),run_time=.65)
        self.play(FadeIn(label("acetylcholine",-3.0,2.7,28,GOLD)),run_time=.25)
        self.at("the pore snaps open directly")
        self.play(Transform(pore,channel(scale=1.35,opened=True)),ach.animate.shift(LEFT*.1755),run_time=.3)
        self.play(FadeIn(header("Door 2 · ligand-gated ion channel",TEAL)),run_time=.35)
        self.at("Sodium ions rush in")
        for ion in ions: ion.clear_updaters()
        na=label("Na+",2.25,1.5,30,BLUE)
        self.play(FadeIn(na),run_time=.2)
        self.play(*[d.animate.move_to([-.18+i*.18,2.2+i*.2,0]) for i,d in enumerate(ions)],run_time=.3)
        self.play(*[d.animate.move_to([-.3+i*.3,-1.15-(i%2)*.25,0]) for i,d in enumerate(ions)],
                  na.animate.move_to([1.6,-1.15,0]),run_time=.65)
        self.at("changing the cell's electrical state")
        pulse=VMobject(color=GREEN,stroke_width=5).set_points_as_corners([
            [-2.5,-2,0],[-.9,-2,0],[-.65,-1.5,0],[-.4,-2.4,0],[-.1,-2,0],[2.3,-2,0]])
        self.play(Create(pulse),FadeIn(label("electrical change",0,-2.75,30,GREEN)),run_time=.6)
        drift(ions)
        self.finish()


class S08TwoReceptors(SpokenScene):
    def construct(self):
        m=membrane(labels=False)
        left=channel(-3.8,.8,.70,True); right=gpcr(1.65,.8,.65)
        ach=VGroup(ligand(-4.353,1.61,r=.105),ligand(1.4355,2.25,r=.11))
        divider=Line([-.75,2.35,0],[-.75,-2.8,0],color=TEXT,stroke_width=2,stroke_opacity=.4)
        self.add(m,left,right,ach,divider,schematic(),label("skeletal muscle",-3.8,3.4,30),label("heart cell",2.9,3.4,30))
        na=Arrow([-3.8,1.7,0],[-3.8,-.9,0],color=BLUE,buff=0)
        self.add(na,label("Na+ in",-2.65,-.55,28,BLUE),label("electrical change",-3.8,-2.05,28,GREEN))
        same=label("same acetylcholine",-.7,2.75,28,GOLD)
        links=VGroup(leader((-2.0,2.55),(-4.2,1.77),GOLD),leader((.65,2.55),(1.4355,2.4),GOLD))
        self.play(FadeIn(same),Create(links),run_time=.4)
        self.at("binds a GPCR instead")
        self.play(ach[1].animate.move_to([1.4355,1.5475,0]),
                  Transform(links[1],leader((.65,2.55),(1.4355,1.72),GOLD)),run_time=.65)
        self.play(FadeIn(label("GPCR",1.65,-.5,28,TEAL)),run_time=.3)
        g=stamp("G protein",1.65,-1.35,ORANGE,28)
        pore=channel(4.8,.8,.65,pocket=False)
        self.at("Through a G protein")
        self.play(FadeIn(g),FadeIn(pore),run_time=.4)
        self.at("it opens a potassium channel")
        self.play(g.animate.move_to([4.8,-.1,0]),Transform(pore,channel(4.8,.8,.65,True,pocket=False)),run_time=.7)
        flow=Arrow([4.8,.25,0],[4.8,2.15,0],color=BLUE,buff=0)
        self.play(GrowArrow(flow),FadeIn(label("K+ out",5.55,2.6,28,BLUE)),run_time=.4)
        self.at("slowing the heart")
        heart=stamp("heart rate slows",3.1,-2.1,GREEN,28)
        self.play(FadeIn(heart),run_time=.3)
        self.play(Indicate(heart,color=GREEN,scale_factor=1.04),run_time=1.0)
        self.at("One ligand two receptors opposite effects")
        self.play(FadeIn(label("Same ligand · two receptors · opposite effects",0,-3.05,28)),run_time=.45)
        self.finish()


class S09Steroid(SpokenScene):
    def construct(self):
        m=membrane(); arc=nuclear_arc(2.5,-3.15,2.85); strand=dna(2.6,-2.5,3.0)
        rec=receptor(2.5,-1.1,.85)
        self.add(m,arc,strand,rec,schematic(),header("Door 3 · intracellular receptor"))
        self.at("Small nonpolar steroids")
        dots=VGroup(ligand(2.32,2.65,PURPLE,.12),ligand(2.68,2.65,PURPLE,.12))
        self.play(FadeIn(dots),run_time=.3)
        self.at("like estrogen and testosterone")
        names=label("estrogen / testosterone",2.5,3.0,28,PURPLE)
        self.play(FadeIn(names),run_time=.3)
        self.at("slip through the lipid bilayer")
        self.play(dots.animate.shift(DOWN*2.3),FadeOut(names),run_time=1.2)
        self.at("They bind an intracellular receptor",lead=.5)
        recname=label("intracellular\nreceptor",-.9,-1.15,28,PURPLE)
        link=leader((.5,-1.1),(1.7,-1.1),PURPLE)
        self.play(dots.animate.move_to([2.5,-.55,0]),FadeIn(recname),Create(link),run_time=.65)
        self.at("That complex binds DNA",lead=.5)
        self.play(VGroup(rec,dots).animate.shift(LEFT*1.05+DOWN*.8),
                  Transform(link,leader((.5,-1.2),(.8,-1.75),PURPLE)),run_time=.9)
        dock=leader((1.45,-2.24),(1.45,-2.5),PURPLE)
        self.play(Create(dock),run_time=.2)
        self.at("and alters gene expression",lead=.5)
        self.play(strand[1].animate.set_color(GREEN),FadeIn(label("gene expression",2.8,-3.25,30,GREEN)),run_time=.6)
        breathe(rec[0])
        self.finish()


class S10Question(SpokenScene):
    def construct(self):
        w=predict_frame()
        self.add(w[0],w[1],w[2],w[6],w[8])
        self.at("Now compare how fast two doors act")
        self.play(FadeIn(w[4]),run_time=.45)
        self.at("At muscle")
        self.play(FadeIn(w[3][0]),FadeIn(w[5]),run_time=.35)
        self.at("In a uterine cell")
        self.play(FadeIn(w[3][1]),run_time=.35)
        self.at("which starts within milliseconds")
        self.play(FadeIn(w[7]),run_time=.45)
        drift(VGroup(w[5],w[2][2]))
        self.finish()


class S11Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        w=predict_frame(); self.add(w)
        drift(VGroup(w[5],w[2][2]))
        center=np.array([6.25,3.45,0])
        rim=Circle(.28,color=GREY,stroke_width=2).move_to(center)
        sweep=ValueTracker(0)
        ring=always_redraw(lambda: Arc(radius=.28,start_angle=PI/2,angle=-max(.001,TAU*sweep.get_value()),
                                     color=GOLD,stroke_width=5).shift(center))
        self.add(rim,ring)
        self.play(sweep.animate.set_value(1),run_time=5,rate_func=linear)


class S12Reveal(SpokenScene):
    def construct(self):
        w=predict_frame(); self.add(w)
        p,curves,model=onset_plot(reveal=True); labels=curve_labels(p)
        self.play(FadeOut(w[4]),FadeOut(w[7]),Transform(w[6],p.parts),FadeIn(model),run_time=.35)
        self.at("within a millisecond",lead=.6)
        self.play(Transform(w[1],channel(-3.5,2.7,.38,True)),
                  w[5].animate.scale(.62).move_to([-3.8002,3.137,0]),Create(curves[0]),FadeIn(labels[0]),run_time=.7)
        ions=ion_stream(-3.5)
        self.add(ions)
        self.at("Binding snaps the pore open directly")
        self.play(Indicate(w[1][0],color=TEAL,scale_factor=1.03),run_time=.6)
        self.at("so ions flow at once")
        self.play(Create(curves[1]),FadeIn(labels[1]),run_time=.7)
        slow=clock(5.8,1.95,False)
        self.add(slow)
        # RNA and protein start emerging with the gene-response sentence,
        # leaving over four seconds for reading before the closing clause.
        self.at("The estrogen gene response takes minutes to hours",lead=.5)
        self.play(w[2][2].animate.scale(.8).move_to([3.2,1.65,0]),Create(curves[2]),FadeIn(labels[2]),run_time=.65)
        self.play(Create(leader((3.2,1.256),(3.7,1.1),PURPLE)),run_time=.2)
        outputs=VGroup(stamp("RNA",1.85,1.95,GREEN,26),stamp("protein",4.2,1.95,GREEN,26))
        self.play(TransformFromCopy(w[2][1][1],outputs[0]),
                  Rotate(slow[2],angle=-PI/3,about_point=[5.8,1.95,0]),run_time=.5)
        self.play(TransformFromCopy(outputs[0],outputs[1]),run_time=.5)
        self.at("because making new RNA and protein takes time")
        self.play(Rotate(slow[2],angle=-PI/3,about_point=[5.8,1.95,0]),run_time=1.0)
        self.finish()


class S13Blocked(SpokenScene):
    def construct(self):
        m=membrane(); pore=channel(scale=1.35)
        ions=VGroup(*[ligand(x,2.1,BLUE,.13) for x in (1.5,2.1,2.7)])
        self.add(m,pore,ions,schematic()); drift(ions)
        drug=Triangle(color=RED,fill_color=RED,fill_opacity=1).scale(.19).rotate(PI)
        drug.move_to([-.891,3.0,0])
        self.at("A drug plugging a channel's binding site",lead=.5)
        self.play(FadeIn(drug),run_time=.2)
        self.play(drug.animate.move_to([-.891,2.35,0]),run_time=.65)
        drugname=VGroup(label("blocker drug",.7,2.95,28,RED),leader((-.05,2.76),(-.7,2.5),RED))
        self.play(FadeIn(drugname),run_time=.3)
        ach=ligand(-2.7,2.05)
        self.at("without opening it keeps acetylcholine off")
        self.play(FadeIn(ach),run_time=.2)
        self.play(ach.animate.move_to([-1.2,2.6,0]),run_time=.5)
        self.play(ach.animate.move_to([-2.7,2.05,0]),run_time=.5)
        self.play(FadeIn(label("acetylcholine",-3.1,2.65,28,GOLD)),run_time=.25)
        self.at("No sodium enters through that channel")
        self.play(FadeIn(label("Na+ stays outside",3.2,1.5,28,BLUE)),
                  Indicate(pore[1],color=RED,scale_factor=1.05),run_time=.6)
        self.at("and the muscle stays silent",lead=.5)
        self.play(FadeIn(stamp("muscle silent",0,-2.1,TEXT,32)),
                  FadeIn(label("Blocked link → no response",0,-3.05,32,RED)),run_time=.5)
        drift(ions); drift(VGroup(ach))
        self.finish()


def recap_world():
    m=membrane(2,labels=False); a=gpcr(-4,2,.43,True); b=channel(0,2,.43,True)
    c=receptor(3.65,.95,.40)
    names=VGroup(label("GPCR relay",-4,3.4,28,TEAL),label("ion channel",0,3.4,28,TEAL),label("gene switch",4,3.4,28,PURPLE))
    dots=VGroup(ligand(-4.142,2.91,r=.11),ligand(-.34,2.91,r=.11),ligand(3.65,1.23,PURPLE,.075))
    strand=dna(4.2,.36,1.8); strand[1].set_color(GREEN)
    out=VGroup(VGroup(*[ligand(-4+dx,.85,ORANGE,.10) for dx in (-.5,0,.5)]),
               Arrow([0,1.45,0],[0,.50,0],color=BLUE,buff=0),strand,
               leader((3.65,.79),(3.65,.36),PURPLE))
    return VGroup(m,a,b,c,names,dots,out)


class S14Idea(SpokenScene):
    def construct(self):
        w=recap_world(); p,curves,model=onset_plot(recap=True)
        labels=curve_labels(p,True)
        line=label("Three ways in: relay, channel, gene.",0,-3.08,32)
        self.add(w,p.parts,curves,labels,model,schematic())
        self.play(FadeIn(line),run_time=.5)
        self.at("A GPCR builds an amplifying relay")
        self.play(Indicate(w[6][0],color=ORANGE,scale_factor=1.25),run_time=.6)
        self.at("A channel opens a direct pore")
        self.play(Indicate(w[6][1],color=BLUE,scale_factor=1.05),run_time=.6)
        self.at("and an intracellular receptor acts on genes")
        self.play(Indicate(w[6][2][1],color=GREEN,scale_factor=1.15),run_time=.6)
        self.at("Receptor design sets how the message enters")
        self.play(Indicate(line,color=TEXT,scale_factor=1.02),run_time=.6)
        drift(w[6][0])
        self.finish()


class S15End(EndCard):
    LINE="Three ways in: relay, channel, gene."
