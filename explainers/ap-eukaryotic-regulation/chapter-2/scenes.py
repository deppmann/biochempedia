"""Locks, Marks and Messages — chapter 2.

Shared palette: CHAPTERS.md. Plot's affine coordinate mapping and plain-text
labels follow ap-chi-square/scenes.py. All biological shapes are schematic.
Quantitative curves use ONLY the two equations specified in CHAPTERS.md.
The predict scene deliberately holds the exact final setup frame still.
"""
from bp_style import *

ORANGE = '#F29E4C'
PURPLE = '#A78BFA'


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x,y,0])


def badge(s, x, y, color=TEXT, size=28):
    t = label(s,x,y,size,color)
    b = RoundedRectangle(width=t.width+.4,height=t.height+.3,corner_radius=.12,
                         stroke_color=color,fill_color=BG,fill_opacity=1,stroke_width=2).move_to(t)
    return VGroup(b,t)


def pulse(mobject, color=None, scale_factor=1.04):
    # Preserve the shared concept colours and the dark fill of labelled boxes.
    return Transform(mobject,mobject.copy().scale(scale_factor),rate_func=there_and_back)


def heading(s):
    return label(s,1.65,3.12,32)


def schematic():
    return label('schematic',5.25,-3.35,26)


class Plot:
    """Reference animation's explicit affine data-to-scene transformation."""
    def __init__(self, box, xr, yr, xticks=(), yticks=()):
        self.x0,self.x1,self.y0,self.y1=box
        self.xr,self.yr=xr,yr
        self.parts=VGroup(Line(self.pt(xr[0],yr[0]),self.pt(xr[1],yr[0]),color=TEXT,stroke_width=2),
                          Line(self.pt(xr[0],yr[0]),self.pt(xr[0],yr[1]),color=TEXT,stroke_width=2))
        for v,s in xticks:
            p=self.pt(v,yr[0]); self.parts.add(Line(p,p+DOWN*.1,color=TEXT),T(s,26).next_to(p,DOWN,buff=.15))
        for v,s in yticks:
            p=self.pt(xr[0],v); self.parts.add(Line(p,p+LEFT*.1,color=TEXT),T(s,26).next_to(p,LEFT,buff=.15))

    def pt(self,x,y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0),0.])

    def curve(self,fn,color,end=8,steps=161):
        # Dense computed samples, joined linearly: never a hand-drawn data curve.
        return VMobject(color=color,stroke_width=4).set_points_as_corners(
            [self.pt(t,fn(t)) for t in np.linspace(0,end,steps)])


def dna_icon(x,y):
    return VGroup(Line([x-.58,y,0],[x+.58,y,0],color=WHITE,stroke_width=3),
                  *[Rectangle(width=.23,height=.18,color=WHITE,fill_opacity=.2).move_to([x+dx,y,0])
                    for dx in (-.38,0,.38)])


def cell_shape(x=-4.95,y=.65,muscle=False):
    body=RoundedRectangle(width=2.25,height=2.35,corner_radius=.55,color=WHITE,
                          fill_color=WHITE,fill_opacity=.035).move_to([x,y,0])
    nucleus=Circle(.64,color=WHITE,stroke_width=2,fill_color=WHITE,fill_opacity=.04).move_to([x,y+.25,0])
    g=VGroup(body,nucleus,dna_icon(x,y+.25))
    if muscle:
        g.add(*[Line([x-.75,y+dy,0],[x+.75,y+dy,0],color=ORANGE,stroke_width=5)
                for dy in (-.48,-.68,-.88)])
    return g


def window(muscle=False,unspecialised=False,level=.72):
    body=cell_shape(muscle=muscle)
    title=label('developing cell' if unspecialised else ('muscle cell' if muscle else 'liver cell'),-4.95,2.72,28)
    gauge_outline=RoundedRectangle(width=2.25,height=.35,corner_radius=.08,color=ORANGE,
                                  stroke_width=2).move_to([-4.95,-1.45,0])
    gauge=Rectangle(width=2.08*level,height=.2,stroke_width=0,fill_color=ORANGE,fill_opacity=.95)
    gauge.move_to([-5.99+1.04*level,-1.45,0])
    base=VGroup(title,body,gauge_outline,gauge,label('protein output',-4.95,-2.05,26,ORANGE),
                label('schematic',-4.95,-3.25,26),
                Line([-3.35,-3.1,0],[-3.35,3.1,0],color=GREY,stroke_width=1))
    return base,body,gauge


def gauge_at(level):
    return Rectangle(width=2.08*level,height=.2,stroke_width=0,fill_color=ORANGE,fill_opacity=.95).move_to([-5.99+1.04*level,-1.45,0])


def daughter_shapes():
    # Rebuild smaller cartoons; labels remain full-size.
    return VGroup(*[cell_shape().scale(.63).move_to([-4.95,y,0]) for y in (1.38,-.25)])


def split_cell(scene, body):
    daughters = daughter_shapes()
    scene.play(FadeOut(body, scale=.85),
               *[FadeIn(d, shift=DOWN*.28 if i == 0 else UP*.28, scale=.85)
                 for i,d in enumerate(daughters)], run_time=.8)
    return daughters


def spool(x,y=.3):
    body=RoundedRectangle(width=1.25,height=2.5,corner_radius=.14,color=GOLD,
                          fill_color=GOLD,fill_opacity=.2,stroke_width=2).move_to([x,y,0])
    caps=VGroup(*[Ellipse(width=1.25,height=.32,color=GOLD,fill_color=BG,fill_opacity=1).move_to([x,y+dy,0])
                  for dy in (-1.25,1.25)])
    # White ribbon bands around a cylinder, schematic packing, no atoms/bonds.
    ribbon=VGroup(*[Line([x-.6,y+dy,0],[x+.6,y+dy,0],color=WHITE,stroke_width=4)
                    for dy in (-.7,0,.7)])
    return VGroup(body,caps,ribbon)


def chromatin(opened=True):
    xs=(-1.8,-.15,3.75,5.4) if opened else (.05,1.12,2.19,3.26)
    dna=Line([-2.6,.3,0],[6.05,.3,0],color=WHITE,stroke_width=4)
    promoter=Rectangle(width=1.0,height=.5,color=WHITE,fill_color=WHITE,fill_opacity=.12).move_to([1.8,.3,0])
    promoter.set_stroke(opacity=1 if opened else 0).set_fill(opacity=.12 if opened else 0)
    spools=VGroup(*[spool(x) for x in xs])
    return VGroup(dna,promoter,spools)


def polymerase(x=1.8,y=1.75):
    return RoundedRectangle(width=1.25,height=.85,corner_radius=.25,color=TEAL,
                            fill_color=TEAL,fill_opacity=.3).move_to([x,y,0])


def tags(color,xs,ys):
    return VGroup(*[Dot([x,y,0],radius=.12,color=color) for x,y in zip(xs,ys)])


def rna(x,y,color=ORANGE,width=2.0):
    # Complementarity shown by matched rectangular notches, not molecular detail.
    pts=[[-width/2,-.12,0]]
    for dx in np.linspace(-width/2,width/2,9):
        pts += [[dx,-.12,0],[dx,-.27,0],[dx+.08,-.27,0],[dx+.08,-.12,0]]
    pts += [[width/2+.08,.12,0],[-width/2,.12,0]]
    return Polygon(*pts,color=color,fill_color=color,fill_opacity=.65,stroke_width=2).move_to([x,y,0])


def worm():
    # A continuous tapered tube around a gently bent centreline. Both tips meet
    # exactly, so closing the path introduces no straight cut across the head.
    ts=np.linspace(0,1,150)
    centre=np.array([[-4.95+.55*np.sin(2*np.pi*t),1.9-3.0*t,0] for t in ts])
    tangent=np.array([[1.1*np.pi*np.cos(2*np.pi*t),-3.,0] for t in ts])
    normal=np.array([[-v[1],v[0],0]/np.linalg.norm(v) for v in tangent])
    radius=.17*np.sin(np.pi*ts)**.7
    side_a=centre+normal*radius[:,None]
    side_b=centre-normal*radius[:,None]
    return VMobject(color=WHITE,fill_color=WHITE,fill_opacity=.045,stroke_width=3).set_points_as_corners(
        [*side_a,*side_b[-2::-1]]).close_path()


def injection_frame():
    left=VGroup(worm(),T('C. elegans',28,slant=ITALIC).move_to([-4.95,2.72,0]),label('Fire & Mello\n1998',-4.95,-1.65,28),
                label('schematic',-4.95,-3.25,26),Line([-3.35,-3.1,0],[-3.35,3.1,0],color=GREY,stroke_width=1))
    lanes=VGroup()
    for y,s,c,paired in [(1.85,'single sense',BLUE,False),(.45,'single antisense',BLUE,False),(-.95,'double-stranded RNA',PURPLE,True)]:
        g=VGroup(label(s,-.75,y+.47,26,c),rna(-.95,y,c,2.0),
                 Arrow([.55,y,0],[2.65,y,0],buff=0,color=c,stroke_width=3))
        if paired:g.add(rna(-.95,y-.29,c,2.0).rotate(PI))
        lanes.add(g)
    target=VGroup(RoundedRectangle(width=2.65,height=3.6,corner_radius=.5,color=WHITE,
                                   fill_opacity=.02).move_to([4.35,.55,0]),
                  badge('DNA  ?',4.35,1.35,WHITE,28),badge('protein  ?',4.35,-.2,ORANGE,26))
    q=label('Inject double-stranded RNA.\nWhat changes: the protein\nor the gene?',1.65,-2.58,30)
    return left,lanes,target,q


def sequence(y=0):
    blocks=VGroup()
    for i,ch in enumerate('ATGCCA'):
        x=-1.85+i*1.36
        rect=Rectangle(width=1.05,height=.8,color=WHITE,fill_color=WHITE,fill_opacity=.035).move_to([x,y,0])
        blocks.add(VGroup(rect,label(ch,x,y,32,WHITE)))
    return blocks


def chromosomes(ys=(1.6,0,-1.6),enhancers=False,active=False,messages=False):
    rows=VGroup()
    for y in ys:
        track=Line([-2.45,y,0],[5.9,y,0],color=WHITE,stroke_width=3)
        promoter=Rectangle(width=.42,height=.4,color=WHITE).move_to([1.25,y,0])
        gene=Rectangle(width=2.35,height=.48,color=TEAL if active else WHITE,
                       fill_color=TEAL,fill_opacity=.22 if active else 0).move_to([3.3,y,0])
        row=VGroup(track,promoter,gene)
        if enhancers:
            row.add(Polygon([-.95,y-.22,0],[-.95,y+.22,0],[-.25,y+.22,0],[-.25,y+.05,0],[-.05,y+.05,0],[-.05,y-.22,0],
                            color=GREEN,fill_color=GREEN,fill_opacity=.22))
        if messages:row.add(rna(4.95,y-.62,ORANGE,1.5))
        rows.add(row)
    return rows


def layer_rows(four=False):
    ys=(1.85,.55,-.75,-2.05) if four else (1.65,0,-1.65)
    g=VGroup()
    x=-1.8
    sp=spool(x,ys[0]).scale(.45)
    # Tags sit on the spool body, clear of both caps and the white ribbon.
    sp.add(tags(GREEN,[x-.11],[ys[0]+.16]))
    if four:sp.add(tags(RED,[x+.11],[ys[0]-.16]))
    names=['chromatin: access','activators: raise','repressors: lower','small RNAs: trim output'] if four else ['chromatin','factors','small RNAs']
    icons=[sp]
    act=RoundedRectangle(width=.7,height=.65,corner_radius=.12,color=GREEN,
                         fill_color=GREEN,fill_opacity=.25).move_to([x,ys[1],0])
    if not four:
        act=VGroup(act,Square(.5,color=RED,fill_color=RED,fill_opacity=.22).move_to([x+.85,ys[1],0]))
    icons.append(act)
    if four:icons.append(Square(.65,color=RED,fill_color=RED,fill_opacity=.22).move_to([x,ys[2],0]))
    rr=rna(x,ys[-1],PURPLE,1.0)
    if four:rr.add(rna(x,ys[-1]-.25,ORANGE,1.0).rotate(PI))
    icons.append(rr)
    colors=[GOLD,GREEN,RED,PURPLE] if four else [GOLD,GREEN,PURPLE]
    for icon,name,y,c in zip(icons,names,ys,colors):
        caption=T(name,30,c).next_to(icon,RIGHT,buff=.35)
        g.add(VGroup(icon,caption))
    return g


def sigmoid(t,t0):
    return 1/(1+np.exp(-2.5*(t-t0)))


def cascade_chart():
    p=Plot((-1.9,5.9,-2.55,.65),(0,8),(0,1),yticks=[(0,'0'),(1,'1')])
    ax=VGroup(p.parts,label('activity',-2.85,-.95,26).rotate(PI/2),
              label('time',2,-3.04,26),
              label('computed: illustrative cascade curve',1.8,-3.58,26))
    curves=VGroup(p.curve(lambda t:sigmoid(t,1.5),GREEN),
                  DashedVMobject(p.curve(lambda t:sigmoid(t,3.5),GREEN),num_dashes=42),
                  p.curve(lambda t:sigmoid(t,5.5),TEAL))
    return p,ax,curves


def trace_label(p, s, t0, color, x, y):
    text=label(s,x,y,26,color)
    point=p.pt(t0,.5)
    leader=Line(text.get_top()+UP*.08,point+RIGHT*.10,color=color,stroke_width=2)
    return VGroup(text,leader)


def chain_arrow(start,end):
    return Arrow(start,end,buff=.12,color=TEXT,stroke_width=2,
                 tip_length=.14,max_tip_length_to_length_ratio=.3,
                 max_stroke_width_to_length_ratio=20)


def cascade_tiles():
    sig=badge('signal',-1.95,2.05,BLUE,26)
    a=badge('Factor A',.05,2.05,GREEN,26)
    b=badge('Factor B',2.65,2.05,GREEN,26)
    genes=VGroup(*[badge(s,5.35,y,WHITE,26) for s,y in [('M1',2.65),('M2',1.95),('M3',1.25)]])
    links=VGroup(chain_arrow(sig.get_right(),a.get_left()),
                 chain_arrow(a.get_right(),b.get_left()),
                 *[chain_arrow(b.get_right(),gg.get_left()) for gg in genes])
    return VGroup(sig,a,b,genes,links)


class S00Title(TitleCard):
    TITLE='Locks, Marks and Messages'
    LESSON='Eukaryotic Regulation and Cell Specialisation'

    def construct(self):
        w,_,_=window(); c=chromatin(False)
        self.add(w,c)
        title=label(self.TITLE,1.65,-1.85,40)
        lesson=label(self.LESSON,1.65,-2.8,22)
        self.play(FadeIn(title),FadeIn(lesson),run_time=.35)
        self.wait(1.65)


class S01Question(SpokenScene):
    def construct(self):
        w,body,gauge=window(); self.add(w)
        q=label('How does a cell\nstay a liver cell,\nand fine-tune output?',1.65,1.2,36)
        self.add(q)
        self.at('how does it stay one')
        split_cell(self,body)
        self.at('And how can it')
        self.play(Transform(gauge,gauge_at(.95)),run_time=.65)
        self.play(Transform(gauge,gauge_at(.45)),run_time=.65)
        self.at('Transcription factors')
        icons=VGroup(spool(-1.15,-1.75).scale(.55),
                     RoundedRectangle(width=.9,height=.9,corner_radius=.15,color=GREEN,fill_opacity=.3).move_to([1.65,-1.75,0]),
                     rna(4.45,-1.75,PURPLE,1.5))
        self.play(FadeIn(icons),run_time=.65)
        self.at('only one layer')
        self.play(pulse(icons[1],color=GREEN,scale_factor=1.08),run_time=.6)
        self.finish()


class S02Chromatin(SpokenScene):
    def construct(self):
        w,_,_=window(); self.add(w,schematic())
        bacterial=VGroup(Line([-2.6,.3,0],[6,.3,0],color=WHITE,stroke_width=4),
                         Rectangle(width=2.0,height=1.25,color=WHITE,fill_opacity=.05).move_to([1.8,.3,0]),
                         label('bacterial promoter',1.65,-.65,30))
        self.add(heading('Access to DNA'),bacterial)
        self.at('sit open by default')
        op=label('often open',1.65,1.8,30)
        self.play(FadeIn(op),run_time=.4)
        self.at('Eukaryotic DNA')
        self.play(FadeOut(bacterial),FadeOut(op),run_time=.25)
        c=chromatin(False)
        self.play(FadeIn(c),run_time=.7)
        self.at('spools of histone proteins')
        sl=label('spools of histone proteins',1.65,2.08,28,GOLD)
        self.play(FadeIn(sl),run_time=.4)
        self.at('closed chromatin')
        status=label('closed chromatin',1.65,-1.55,32,RED)
        pol=polymerase(5.1,1.75)
        self.play(FadeOut(sl),FadeIn(status),FadeIn(pol),run_time=.45)
        self.at('hides promoters')
        self.play(pol.animate.move_to([3.5,1.75,0]),run_time=.55)
        self.play(pol.animate.move_to([5.1,1.75,0]),run_time=.55)
        pl=label('RNA polymerase',4.65,2.55,26,TEAL)
        self.at('RNA polymerase')
        self.play(FadeIn(pl),run_time=.35)
        self.at('Loosely packed')
        self.play(FadeOut(pl),FadeOut(status),Transform(c,chromatin(True)),run_time=.75)
        self.at('open chromatin')
        self.play(FadeIn(label('open chromatin',1.65,-1.55,32,GREEN)),pol.animate.move_to([1.8,.92,0]),run_time=.6)
        self.at('lets transcription begin')
        self.play(FadeIn(rna(2.0,-2.45,ORANGE,2.7)),run_time=.6)
        self.finish()


class S03Tags(SpokenScene):
    def construct(self):
        w,_,gauge=window(level=.4); c=chromatin(True)
        self.add(w,heading('Reversible chemical tags'),c,schematic())
        self.at('shift that packing')
        self.play(Transform(c,chromatin(False)),run_time=.6)
        self.at('Adding acetyl')
        green=tags(GREEN,[.05,1.12,2.19,3.26],[1.12]*4)
        self.play(FadeIn(green,shift=DOWN*.3),run_time=.4)
        name=label('acetyl on histones',1.65,2.45,30,GREEN)
        self.play(FadeIn(name),run_time=.3)
        self.at('tends to open')
        outcome=label('tends to open',1.65,-1.55,32,GREEN)
        output=VGroup(rna(1.65,-2.45,ORANGE,2.6),label('mRNA',4.15,-2.45,28,ORANGE))
        pol=polymerase(1.8,.98)
        polname=label('RNA polymerase',1.8,1.9,26,TEAL)
        self.play(Transform(c,chromatin(True)),
                  Transform(green,tags(GREEN,[-1.8,-.15,3.75,5.4],[1.12]*4)),
                  FadeIn(outcome),FadeIn(pol,shift=DOWN*.35),FadeIn(polname),run_time=.65)
        self.at('and raise expression')
        self.play(FadeIn(output),Transform(gauge,gauge_at(.94)),run_time=.6)
        self.at('Methyl groups on DNA')
        self.play(FadeOut(green),FadeOut(name),FadeOut(outcome),FadeOut(polname),run_time=.25)
        red=tags(RED,[-1.15,1.65,4.55],[.3]*3)
        self.play(FadeIn(red),Transform(c,chromatin(False)),FadeOut(pol),FadeOut(output),
                  Transform(gauge,gauge_at(.12)),run_time=.6)
        name=label('methyl on DNA',1.65,2.3,30,RED)
        self.play(FadeIn(name),run_time=.3)
        self.at('tend to silence')
        outcome=label('tends to silence',1.65,-1.55,32,RED)
        self.play(FadeIn(outcome),run_time=.4)
        self.at('Methyl groups on histones')
        self.play(FadeOut(red),FadeOut(name),FadeOut(outcome),run_time=.25)
        gold=tags(GOLD,[1.12,2.19],[1.25,-.6])
        self.play(FadeIn(gold),FadeIn(label('methyl on histones',1.65,2.3,30,GOLD)),run_time=.45)
        self.at('can raise or lower expression')
        self.play(FadeIn(badge('can raise ↔ lower',1.65,-1.85,GOLD,30)),run_time=.45)
        self.at('depending on where')
        self.play(pulse(gold,color=GOLD,scale_factor=1.12),run_time=.6)
        self.finish()


class S04Epigenetics(SpokenScene):
    def construct(self):
        w,body,_=window(); seq=sequence(-.35)
        # Red DNA marks sit on the two C blocks. Green marks sit on a histone,
        # keeping histone acetylation distinct from a modification of DNA.
        red=tags(RED,[2.23,3.59],[.23]*2)
        histone=spool(-1.6,1.65).scale(.48)
        green=tags(GREEN,[-1.75,-1.45],[1.82,1.48])
        reversible=label('reversible:\nepigenetic changes',2.35,1.65,30)
        self.add(w,heading('Epigenetic changes'),seq,histone,red,green,schematic())
        self.at('These reversible tags')
        self.play(FadeIn(reversible),FadeOut(green,scale=.3),run_time=.5)
        self.at('epigenetic changes')
        self.play(FadeIn(green,scale=.3),FadeOut(red,scale=.3),run_time=.45)
        self.play(FadeIn(red,scale=.3),run_time=.45)
        self.at('They do not alter')
        fixed=label('DNA sequence unchanged',1.65,-1.55,32,WHITE)
        self.play(FadeIn(fixed),run_time=.4)
        self.at('enzymes can add')
        self.play(FadeOut(green,scale=.3),FadeOut(red,scale=.3),run_time=.35)
        self.play(FadeIn(green,scale=.3),FadeIn(red,scale=.3),run_time=.35)
        self.at('or remove them')
        self.play(FadeOut(green,scale=.3),FadeOut(red,scale=.3),run_time=.35)
        self.play(FadeIn(green,scale=.3),FadeIn(red,scale=.3),run_time=.35)
        self.at('When a cell divides')
        self.play(FadeOut(fixed),FadeOut(histone),FadeOut(green),FadeOut(reversible),run_time=.25)
        split_cell(self,body)
        upper=sequence(1.05); lower=sequence(-1.1)
        self.play(Transform(seq,upper),red.animate.shift(UP*1.4),FadeIn(lower),run_time=.5)
        self.at('some marks are copied')
        copied=tags(RED,[2.23,3.59],[-.52]*2)
        self.play(TransformFromCopy(red,copied),run_time=.65)
        self.play(FadeIn(label('some marks copied at division',1.65,-2.5,28)),run_time=.35)
        self.finish()


class S05SmallrnaSetup(SpokenScene):
    def construct(self):
        left,lanes,target,q=injection_frame()
        head=heading('After transcription')
        intro=VGroup(rna(-.9,.7,PURPLE,2.0),
                     Arrow([.5,.7,0],[2.65,.7,0],color=PURPLE,buff=0,stroke_width=3),
                     label('RNA',-.9,1.35,30,PURPLE))
        self.add(left,target,head,intro)
        self.at('Control continues after transcription')
        self.play(pulse(target[2],color=ORANGE,scale_factor=1.04),run_time=.65)
        self.at('In a tiny worm')
        self.play(pulse(left[0],color=WHITE,scale_factor=1.02),run_time=.6)
        self.at('injected RNA')
        self.play(FadeOut(intro),FadeIn(lanes[0]),run_time=.5)
        self.at('Some worms received single strands')
        self.play(FadeIn(lanes[1]),run_time=.65)
        self.at('and others received')
        self.play(FadeIn(lanes[2]),run_time=.65)
        self.at('Inject double')
        self.play(FadeOut(head),run_time=.2)
        self.play(FadeIn(q),run_time=.5)
        self.at('What changes')
        self.play(pulse(target[1:],color=TEXT,scale_factor=1.035),run_time=.6)
        self.finish()


class S06Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.add(*injection_frame())
        self.wait(5)


class S07SmallrnaReveal(SpokenScene):
    def construct(self):
        left,_,_,_=injection_frame()
        p=Plot((-1.9,3.65,-2.35,2.4),(0,10),(0,1),yticks=[(0,'0'),(1,'1')])
        ax=VGroup(p.parts,label('relative level',-2.85,.05,27).rotate(PI/2),
                  label('time after dsRNA',.9,-2.95,26),
                  label('computed: illustrative curve, relative units',1.8,-3.58,26))
        dna=p.curve(lambda t:1.0,WHITE,10)
        protein=p.curve(lambda t:.1+.9*np.exp(-.45*t),ORANGE,10)
        self.add(left,heading('Protein falls; DNA stays'),ax,dna,label('gene DNA',2.35,2.73,26,WHITE))
        self.at('The protein drops')
        self.play(Create(protein),run_time=1.1)
        pl=label('protein',2.5,-1.15,28,ORANGE)
        self.play(FadeIn(VGroup(pl,Line(pl.get_bottom()+DOWN*.07,p.pt(7,.1+.9*np.exp(-.45*7))+UP*.08,color=ORANGE))),run_time=.25)
        self.at("the gene's DNA stays untouched")
        self.play(pulse(dna,color=WHITE,scale_factor=1.005),run_time=.6)
        self.at('Double stranded RNA')
        single=VGroup(rna(5.15,1.75,BLUE,1.25),label('single strands\nweak silencing',5.15,1.0,26,BLUE))
        double=VGroup(rna(5.15,-.05,PURPLE,1.25),rna(5.15,-.35,PURPLE,1.25).rotate(PI),
                      label('double RNA\nstrong silencing',5.15,-1.12,26,PURPLE))
        self.play(FadeIn(single),FadeIn(double),run_time=.6)
        self.at('Only a few molecules')
        self.play(FadeIn(label('few molecules\nneeded',5.15,-2.25,26,PURPLE)),run_time=.45)
        self.finish()


def protein_crescent(x,y):
    # Open lower edge gives both paired ribbons room; no clipping through a box.
    return VMobject(color=PURPLE,stroke_width=4).set_points_smoothly(
        [[x-1.65,y-.1,0],[x-1.65,y+.75,0],[x-1.15,y+1.15,0],
         [x+1.15,y+1.15,0],[x+1.65,y+.75,0],[x+1.65,y-.1,0]])


class S08SmallrnaMech(SpokenScene):
    def construct(self):
        w,_,gauge=window()
        guide=rna(1.4,1.25,PURPLE,1.8)
        complex_=protein_crescent(1.4,1.1)
        message=rna(1.4,-.25,ORANGE,2.8).rotate(PI)
        self.add(w,heading('After transcription'),guide,message,schematic())
        self.at('A short RNA')
        gl=label('short RNA',4.85,1.3,28,PURPLE)
        leader=Line([3.85,1.3,0],[2.5,1.3,0],color=PURPLE,stroke_width=2)
        self.play(FadeIn(gl),Create(leader),run_time=.4)
        self.at('held by a protein complex')
        cl=label('protein complex',1.4,2.6,28,PURPLE)
        self.play(Create(complex_),FadeIn(cl),run_time=.55)
        self.at('pairs with a matching')
        ml=label('mRNA',4.85,-.25,28,ORANGE)
        mllead=Line([4.1,-.25,0],[2.95,-.25,0],color=ORANGE,stroke_width=2)
        self.play(guide.animate.shift(DOWN*1.15),complex_.animate.shift(DOWN*1.15),
                  gl.animate.shift(DOWN*1.15),leader.animate.shift(DOWN*1.15),
                  cl.animate.shift(DOWN*1.15),FadeIn(ml),Create(mllead),run_time=.7)
        self.at('The paired message')
        self.play(*[FadeOut(m) for m in (gl,leader,cl,ml,mllead,complex_)],run_time=.25)
        self.play(VGroup(guide,message).animate.shift(UP*1.4),run_time=.5)
        self.at('blocked from translation')
        blocked=VGroup(chain_arrow([.3,.75,0],[-.8,-.45,0]).set_color(ORANGE),
                       Line([-1.9,-.8,0],[.1,-.8,0],color=RED,stroke_width=7),
                       label('blocked',-.9,-1.5,30,RED))
        self.play(FadeIn(blocked),run_time=.55)
        self.at('or broken down')
        fragments=VGroup(*[rna(x,-.75,ORANGE,.48) for x in (2.3,3.3,4.3)])
        broken=VGroup(chain_arrow([2.5,.75,0],[3.3,-.35,0]).set_color(ORANGE),fragments,
                      label('broken down',3.3,-1.5,30,ORANGE))
        self.play(FadeIn(broken),run_time=.6)
        self.play(fragments.animate.shift(DOWN*.25).set_opacity(.3),run_time=.55)
        self.at('Protein output falls')
        self.play(Transform(gauge,gauge_at(.16)),run_time=.65)
        self.at('the chromosome stays intact')
        self.play(FadeIn(label('chromosome intact',1.65,-2.55,32,WHITE)),run_time=.45)
        self.finish()


class S09GuidingIdea(SpokenScene):
    def construct(self):
        w,_,_=window(); rows=layer_rows()
        intact=VGroup(Line([-2.6,-2.75,0],[6,-2.75,0],color=WHITE,stroke_width=4),
                      label('DNA stays intact',1.65,-3.25,28,WHITE))
        head=heading('Layers tune output')
        intro=label('Layered control',1.65,.25,46)
        self.add(w,head,intro)
        self.at('Chromatin access')
        self.play(FadeOut(intro),FadeIn(rows[0]),run_time=.4)
        self.at('transcription factors')
        self.play(FadeIn(rows[1]),run_time=.4)
        self.at('and small RNAs')
        self.play(FadeIn(rows[2]),run_time=.4)
        self.at('without changing DNA')
        self.play(FadeIn(intact),run_time=.5)
        self.at('Now ask how')
        self.play(FadeOut(rows),FadeOut(intact),FadeOut(head),run_time=.3)
        ch=chromosomes()
        self.play(FadeIn(ch),run_time=.65)
        self.at('switches many genes on together',lead=.6)
        self.play(FadeIn(VGroup(*[label('?',1.25,y+.58,34,WHITE) for y in (1.6,0,-1.6)])),run_time=.25)
        self.finish()


def operon_top():
    track=Line([-2.5,1.85,0],[5.9,1.85,0],color=WHITE,stroke_width=3)
    prom=Rectangle(width=.55,height=.5,color=WHITE).move_to([-1.9,1.85,0])
    genes=VGroup(*[Rectangle(width=1.65,height=.65,color=WHITE,fill_opacity=.06).move_to([x,1.85,0])
                   for x in (-.1,1.95,4.0)])
    shared=rna(1.95,.95,ORANGE,5.8)
    return VGroup(label('Prokaryote: operon',1.65,3.12,30),track,genes,prom,shared,
                  label('one shared mRNA',1.95,.42,26,ORANGE))


COMPARISON_YS=(-.95,-1.95,-2.95)


def separate_messages(ys=COMPARISON_YS):
    return VGroup(*[rna(3.3,y-.48,ORANGE,1.55) for y in ys])


def comparison_labels():
    own=label('own promoter',-.75,-1.45,26,WHITE)
    ownline=Line([.55,-1.3,0],[1.0,-1.05,0],color=WHITE,stroke_width=2)
    sep=label('separate\nmRNAs',5.35,-2.45,26,ORANGE)
    sepline=Line([4.45,-2.45,0],[4.2,-2.45,0],color=ORANGE,stroke_width=2)
    return VGroup(own,ownline),VGroup(sep,sepline)


class S10OperonContrast(SpokenScene):
    def construct(self):
        w,_,_=window(); top=operon_top()
        self.add(w,top[0],top[1],top[2])
        self.at('one promoter')
        pl=label('one promoter',-1.55,2.5,26)
        self.play(FadeIn(top[3]),FadeIn(pl),run_time=.5)
        self.at('one shared mRNA')
        self.play(FadeIn(top[4:]),run_time=.65)
        self.at('Eukaryotes rarely use operons')
        el=label('Eukaryote: scattered genes',1.65,-.25,28)
        self.play(FadeIn(el),run_time=.4)
        rows=chromosomes(ys=COMPARISON_YS)
        for row in rows:row[1].set_opacity(0)
        self.at('Related genes often sit')
        self.play(FadeIn(rows),run_time=.6)
        own,sep=comparison_labels()
        self.at('Each carries its own promoter')
        self.play(*[row[1].animate.set_stroke(opacity=1) for row in rows],FadeIn(own),run_time=.5)
        self.at('makes a separate mRNA')
        self.play(FadeIn(separate_messages()),FadeIn(sep),run_time=.5)
        self.finish()


def activator(x,y):
    # Complementary tab leaves a visible gap from the slot's outline.
    return Polygon([x-.32,y+.5,0],[x+.32,y+.5,0],[x+.32,y+.1,0],
                   [x+.10,y+.1,0],[x+.10,y-.1,0],[x-.10,y-.1,0],
                   [x-.10,y+.1,0],[x-.32,y+.1,0],color=GREEN,
                   fill_color=GREEN,fill_opacity=.3,stroke_width=2)


def enhancer_slot(x,y):
    return Polygon([x-.5,y-.24,0],[x+.5,y-.24,0],[x+.5,y+.22,0],
                   [x+.18,y+.22,0],[x+.18,y-.03,0],[x-.18,y-.03,0],
                   [x-.18,y+.22,0],[x-.5,y+.22,0],color=GREEN,
                   fill_color=GREEN,fill_opacity=.22,stroke_width=2)


class S11SharedFactor(SpokenScene):
    def construct(self):
        w,_,_=window(); rows=chromosomes(ys=COMPARISON_YS)
        top=operon_top(); el=label('Eukaryote: scattered genes',1.65,-.25,28)
        messages=separate_messages(); own,sep=comparison_labels()
        pl=label('one promoter',-1.55,2.5,26)
        self.add(w,top,pl,el,rows,messages,own,sep)
        self.at('Instead')
        self.play(*[FadeOut(m) for m in (top,pl,el,messages,own,sep)],run_time=.3)
        self.play(Transform(rows,chromosomes()),FadeIn(label('Shared control',3.6,3.12,32)),run_time=.55)
        self.at('scattered genes share matching enhancers')
        slots=VGroup(*[enhancer_slot(-.5,y) for y in (1.6,0,-1.6)])
        self.play(FadeIn(slots),run_time=.45)
        self.play(FadeIn(label('matching enhancers',-.5,-2.45,27,GREEN)),run_time=.25)
        self.at('bind the same transcription factor')
        factors=VGroup(*[activator(-.5,y+.65) for y in (1.6,0,-1.6)])
        fl=label('shared factor',-.65,3.12,28,GREEN)
        # This scene's short title clears the nearby factor label.
        self.play(FadeIn(factors),FadeIn(fl),run_time=.45)
        self.at('Switch on that shared factor')
        self.play(*[f.animate.shift(DOWN*.43) for f in factors],run_time=.55)
        self.at('and every gene')
        self.play(*[row[2].animate.set_stroke(TEAL).set_fill(TEAL,opacity=.22) for row in rows],
                  FadeIn(VGroup(*[rna(3.3,y-.62,ORANGE,1.7) for y in (1.6,0,-1.6)])),run_time=.5)
        self.finish()


class S12Cascade(SpokenScene):
    def construct(self):
        w,body,gauge=window(unspecialised=True,level=.1); tiles=cascade_tiles()
        p,ax,curves=cascade_chart()
        la=trace_label(p,'Factor A',1.5,GREEN,.3,-1.4)
        lb=trace_label(p,'Factor B',3.5,GREEN,2.55,-1.4)
        lm=trace_label(p,'M1–M3',5.5,TEAL,4.8,-1.4)
        self.add(w,heading('Development: a sequence'),tiles,ax)
        self.at('During development')
        self.play(pulse(tiles[0],color=BLUE,scale_factor=1.06),run_time=.5)
        self.at('An early signal')
        self.play(pulse(tiles[0],color=BLUE,scale_factor=1.08),run_time=.4)
        self.at('turns on factor I')
        self.play(tiles[1][0].animate.set_fill(GREEN,opacity=.2),Create(curves[0]),FadeIn(la),run_time=.75)
        self.at('Factor I switches on')
        self.play(tiles[2][0].animate.set_fill(GREEN,opacity=.2),Create(curves[1]),FadeIn(lb),run_time=.85)
        self.at('Factor B then activates')
        bands=VGroup(*[Line([-5.7,.65+dy,0],[-4.2,.65+dy,0],color=ORANGE,stroke_width=5)
                       for dy in (-.48,-.68,-.88)])
        self.play(Create(curves[2]),FadeIn(lm),
                  *[g[0].animate.set_stroke(TEAL).set_fill(TEAL,opacity=.2) for g in tiles[3]],
                  FadeIn(bands),Transform(gauge,gauge_at(.88)),
                  Transform(w[0],label('muscle cell',-4.95,2.72,28)),run_time=1.1)
        self.at('muscle genes together')
        self.play(pulse(bands,scale_factor=1.04),run_time=.45)
        self.finish()


class S13Knockout(SpokenScene):
    def construct(self):
        w,body,gauge=window(unspecialised=True,level=.1); tiles=cascade_tiles()
        p,ax,curves=cascade_chart()
        self.add(w,heading('Break one link'),tiles,ax)
        cross=Cross(tiles[2][0],stroke_color=RED,stroke_width=6)
        cross.layout_ok={'covered','straddle'}
        self.at('a mutation knocks out factor B')
        self.play(Create(cross),run_time=.5)
        self.at('factor I still turns on')
        self.play(Create(curves[0]),tiles[1][0].animate.set_fill(GREEN,opacity=.2),
                  FadeIn(trace_label(p,'Factor A',1.5,GREEN,.3,-1.4)),run_time=.8)
        self.at('Yet none of the late muscle genes activate')
        # Both traces derive from the knockout model y(t)=0, not drawn offsets.
        flat_b=DashedVMobject(p.curve(lambda t:0,GREEN),num_dashes=40).set_stroke(width=6)
        flat_m=p.curve(lambda t:0,TEAL).set_stroke(width=2)
        btext=label('Factor B: off',1.25,-1.8,26,GREEN)
        mtext=label('M1–M3: off',4.25,-1.8,26,TEAL)
        labels=VGroup(btext,mtext,
                      Line(btext.get_bottom()+DOWN*.08,p.pt(3,0)+UP*.1,color=GREEN),
                      Line(mtext.get_bottom()+DOWN*.08,p.pt(6.5,0)+UP*.1,color=TEAL))
        self.play(Create(flat_b),Create(flat_m),FadeIn(labels),run_time=.65)
        self.at('even though')
        note=label('DNA intact, stay off',4.1,.15,26,WHITE)
        leader=VMobject(color=WHITE,stroke_width=2).set_points_as_corners(
            [[6.0,.15,0],[6.3,.15,0],[6.3,1.25,0],[5.95,1.25,0]])
        self.play(FadeIn(note),Create(leader),run_time=.45)
        self.finish()


class S14Idea(SpokenScene):
    def construct(self):
        w,_,_=window(muscle=True,level=.88); rows=layer_rows(True)
        dna=Line([-2.6,-2.8,0],[6,-2.8,0],color=WHITE,stroke_width=4)
        intro=label('Four layers shape\na cell’s phenotype',1.65,.25,42)
        self.add(w,heading('Four layers shape phenotype'),dna,intro)
        self.at('Chromatin marks set access')
        self.play(FadeOut(intro),FadeIn(rows[0]),run_time=.4)
        self.at('activators')
        self.play(FadeIn(rows[1]),run_time=.4)
        self.at('and repressors')
        self.play(FadeIn(rows[2]),run_time=.4)
        self.at('small RNAs trim')
        self.play(FadeIn(rows[3]),run_time=.4)
        self.at('Every layer tunes expression')
        self.play(pulse(rows,scale_factor=1.015),run_time=.6)
        self.at('DNA sequence untouched')
        self.play(FadeIn(label('DNA sequence stays intact',1.65,-3.35,28,WHITE)),run_time=.5)
        self.finish()


class S15End(EndCard):
    LINE='Chromatin, factors and small RNAs tune gene expression.'
