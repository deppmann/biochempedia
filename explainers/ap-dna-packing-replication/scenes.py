"""Each Strand Spells Its Partner — chapter 1.

All quantitative marks derive from CHAPTERS.md. DNA, packing and tubes are
schematics, never molecular structures. Plot uses the house affine helper.
The explicit held-frame builders make the pause and continued scenes identical.
"""
from bp_style import *

BLUE = '#4FA3F7'
PINK = '#E07BB5'
ORANGE = '#F08C3A'
RED = '#E85D5D'
GREEN = '#4CC47A'
PURPLE = '#A678F0'
OLD = WHITE
LESSON = 'DNA: How It Is Packed and Copied'
DATA = (
    ('Human', 29.3, 30.0, 20.7, 20.0),
    ('Chicken', 28.0, 28.4, 22.0, 21.6),
    ('Grasshopper', 29.3, 29.3, 20.5, 20.7),
    ('Sea urchin', 32.8, 32.1, 17.7, 17.3),
    ('Wheat', 27.3, 27.1, 22.7, 22.8),
    ('Yeast', 31.3, 32.9, 18.7, 17.1),
    ('E. coli', 24.7, 23.6, 26.0, 25.7),
)
A_SHARE = 30
T_SHARE = A_SHARE
G_SHARE = C_SHARE = (100 - A_SHARE - T_SHARE) / 2


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def stamp(s, x, y, size=32, color=TEXT):
    t = label(s, x, y, size, color)
    box = RoundedRectangle(width=t.width+.5, height=t.height+.42,
                           corner_radius=.15, color=color, stroke_width=2,
                           fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(box, t)


def header(s):
    return label(s, 0, 3.25, 36)


def schematic():
    return label('schematic', -4.15, -3.35, 28)


def thread(center=(-4.1, .0, 0), w=3.9, h=5.4, loops=4, color=OLD):
    # An explicitly schematic packing path, not measured helix geometry.
    c = np.array(center)
    return ParametricFunction(lambda t: c + np.array([w/2*np.sin(loops*TAU*t),
                             h*(t-.5), 0]), t_range=[0,1,.007], color=color,
                             stroke_width=5)


def cell_pair():
    pro = RoundedRectangle(width=2.8, height=4.4, corner_radius=1.1,
                           color=TEXT, stroke_width=2).move_to([-4.6, .05, 0])
    circle = ParametricFunction(lambda t: np.array([-4.6+.86*np.cos(t),
                         .05+1.43*np.sin(t)*(1+.14*np.cos(3*t)), 0]),
                         t_range=[0,TAU,.025], color=OLD, stroke_width=5)
    nucleus = Circle(1.9, color=TEXT, stroke_width=2).move_to([.0,.05,0])
    spools = VGroup()
    dna = VGroup()
    for y in (-.75,.65):
        for x in (-.8,.6):
            spools.add(RoundedRectangle(width=.55,height=.77,corner_radius=.15,
                         color=GREY,fill_color=GREY,fill_opacity=.75).move_to([x,y,0]))
        dna.add(ParametricFunction(lambda t, y=y: np.array([-1.25+2.5*t,
                           y+.44*np.sin(TAU*2*t),0]), t_range=[0,1,.012],
                           color=OLD,stroke_width=4))
    plasmids = VGroup(Circle(.20,color=OLD,stroke_width=4).move_to([-5.4,-1.65,0]),
                      Circle(.15,color=OLD,stroke_width=4).move_to([-3.95,1.35,0]),
                      Circle(.23,color=OLD,stroke_width=4).move_to([2.3,-1.2,0]))
    return VGroup(pro,circle), VGroup(nucleus,spools,dna), plasmids


def base(letter, x, y, purine=True, notched=True):
    color = BLUE if purine else PINK
    n = 2 if purine else 1
    blocks = VGroup(*[RoundedRectangle(width=.72,height=.65,corner_radius=.06,
                    stroke_width=0,fill_color=color,fill_opacity=.85)
                    .move_to([x+(i-(n-1)/2)*.77,y,0]) for i in range(n)])
    # Letter occupies a single tile: the gap between tiles never crosses text.
    t = label(letter,x-(.385 if purine else 0),y,30,WHITE)
    if purine and notched:
        tab=(Rectangle(width=.18,height=.26) if letter=='A' else
             RoundedRectangle(width=.18,height=.26,corner_radius=.08))
        tab.set_stroke(width=0).set_fill(color,opacity=.85).move_to([x+.78,y,0])
        blocks.add(tab)
    elif notched:
        socket=(Rectangle(width=.16,height=.28) if letter=='T' else
                RoundedRectangle(width=.16,height=.28,corner_radius=.07))
        socket.set_stroke(width=0).set_fill(BG,opacity=1).move_to([x-.35,y,0])
        blocks.add(socket)
    return VGroup(blocks,t)


class Ladder:
    def __init__(self, x=-4.0, height=4.8, pairs=True, directions=False, notched=True):
        self.x = x
        self.rails = VGroup(Line([x-1.25,-height/2,0],[x-1.25,height/2,0],color=OLD,stroke_width=7),
                            Line([x+1.25,-height/2,0],[x+1.25,height/2,0],color=OLD,stroke_width=7))
        self.left, self.right, self.seams = VGroup(), VGroup(), VGroup()
        self.ys = np.linspace(1.8,-1.8,4)
        for a,b,y in zip('AGAG','TCTC',self.ys):
            self.left.add(base(a,x-.47,y,True,notched))
            self.right.add(base(b,x+.77,y,False,notched))
            if not notched:
                self.seams.add(Rectangle(width=.08,height=.50,stroke_width=0,
                              fill_color=TEXT,fill_opacity=.85).move_to([x+.31,y,0]))
        self.ends = VGroup(label("5′",x-1.25,2.78,30),label("3′",x-1.25,-2.78,30),
                           label("3′",x+1.25,2.78,30),label("5′",x+1.25,-2.78,30))
        self.all = VGroup(self.rails)
        if pairs:
            self.all.add(self.left,self.right,self.seams)
        if directions:
            self.all.add(self.ends)


def predicted():
    ladder = Ladder(directions=True)
    bar = composition_bar(False)
    q = stamp('Predict: 30% A in\ndouble-stranded DNA.\nWhat is G?',3.0,-1.7,34)
    return ladder.all, bar, q, schematic()


def composition_bar(revealed=False, thymine=False):
    # Unknown compartments have equal widths; only solved values control final widths.
    vals = [A_SHARE,T_SHARE,G_SHARE,C_SHARE] if revealed else ([30,30,20,20] if thymine else [30,70/3,70/3,70/3])
    x0, width, y = -.15, 6.3, .8
    g = VGroup(label('base share (%)',3,2.65,30))
    pos = x0
    for i,(b,v,c) in enumerate(zip('ATGC',vals,[BLUE,PINK,BLUE,PINK])):
        known=revealed or i==0 or (thymine and i==1)
        w = width*v/100
        r = Rectangle(width=w,height=1.05,color=c,stroke_width=2,
                      fill_color=c,fill_opacity=.5 if known else 0).move_to([pos+w/2,y,0])
        g.add(VGroup(r,label(b,pos+w/2,1.7,30,c),
                     label(f'{v:g}%' if known else '?%',pos+w/2,y,28)))
        pos += w
    g.add(label('100% total',3,-.05,28))
    return g


def daughters(x=-3.8, y=0, h=4.6, w=1.45):
    g = VGroup()
    for j,cx in enumerate((x-1.35,x+1.35)):
        colors=(OLD,TEAL) if j==0 else (TEAL,OLD)
        rails = VGroup(Line([cx-w/2,y-h/2,0],[cx-w/2,y+h/2,0],color=colors[0],stroke_width=7),
                       Line([cx+w/2,y-h/2,0],[cx+w/2,y+h/2,0],color=colors[1],stroke_width=7))
        rungs=VGroup()
        for a,b,yy in zip('AGAG','TCTC',np.linspace(y+h*.38,y-h*.38,4)):
            # The same 2:1 purine/pyrimidine geometry survives copying.
            left=VGroup(Rectangle(width=w*2/3,height=.45,stroke_width=0,fill_color=BLUE,fill_opacity=.85)
                        .move_to([cx-w/6,yy,0]),label(a,cx-w/6,yy,26))
            right=VGroup(Rectangle(width=w/3,height=.45,stroke_width=0,fill_color=PINK,fill_opacity=.85)
                         .move_to([cx+w/3,yy,0]),label(b,cx+w/3,yy,26))
            rungs.add(VGroup(left,right))
        ends=VGroup(*[label(t,xx,yy,28) for t,xx,yy in (
            ('5′',cx-w/2,y+h/2+.35),('3′',cx+w/2,y+h/2+.35),
            ('3′',cx-w/2,y-h/2-.35),('5′',cx+w/2,y-h/2-.35))])
        g.add(VGroup(rails,rungs,ends))
    return g


def strand_key(x=2.8,y=3.05):
    return VGroup(Line([x-1.9,y,0],[x-1.3,y,0],color=OLD,stroke_width=7),
                  label('old',x-.7,y,30,OLD),
                  Line([x+.4,y,0],[x+1,y,0],color=TEAL,stroke_width=7),
                  label('new',x+1.7,y,30,TEAL))


def mini_pair(kind, x, y, height=1.6, width=.34):
    g=VGroup()
    for j in range(2):
        cx=x+(j-.5)*1.0
        for k in range(2):
            px=cx+(k-.5)*width
            if kind=='dispersive':
                for i in range(6):
                    lo=y-height/2+i*height/6
                    g.add(Line([px,lo,0],[px,lo+height/6,0],color=OLD if i%2==0 else TEAL,stroke_width=6))
            else:
                c = (OLD if j==0 else TEAL) if kind=='conservative' else (OLD if k==0 else TEAL)
                g.add(Line([px,y-height/2,0],[px,y+height/2,0],color=c,stroke_width=6))
        for yy in np.linspace(y-height*.4,y+height*.4,4):
            g.add(Rectangle(width=width,height=.065,stroke_width=0,fill_color=TEXT,
                            fill_opacity=.5).move_to([cx,yy,0]))
    return g


def model_strip():
    return VGroup(*[VGroup(mini_pair(k,x,2.75,.50,.18),label(k,x,3.35,28))
                    for k,x in zip(('conservative','dispersive','semiconservative'),(-4.4,0,4.4))])


class Tubes:
    def __init__(self, stage=0, xshift=0):
        self.glass,self.bands,self.names = VGroup(),VGroup(),VGroup()
        for n,x in enumerate((-.2+xshift,2.45+xshift,5.1+xshift)):
            tube=RoundedRectangle(width=1.65,height=3.75,corner_radius=.4,
                 stroke_color=TEXT,stroke_width=2,fill_color=TEXT,fill_opacity=.025).move_to([x,-.5,0])
            # Density shading is schematic, not a quantitative density scale.
            shade=VGroup(*[Rectangle(width=1.48,height=.5,stroke_width=0,
                          fill_color=TEXT,fill_opacity=.025+.014*i).move_to([x,1.0-i*.5,0])
                          for i in range(6)])
            self.glass.add(VGroup(tube,shade))
            self.names.add(label(f'Gen {n}',x,1.65,30))
            b=VGroup()
            if n==0:
                b.add(self.band(x,-1.6,OLD), label('heavy',x,-2.7,28))
            if stage>=1 and n==1:
                b.add(self.band(x,-.5,GOLD),label('100%',x,-2.65,28,GOLD),label('hybrid',x,-3.05,28,GOLD))
            if stage>=2 and n==2:
                b.add(self.band(x,-.5,GOLD),self.band(x,.6,TEAL),
                      label('50% / 50%',x,-2.65,28),label('hybrid / light',x,-3.05,28))
            self.bands.add(b)
        self.all=VGroup(self.glass,self.names,self.bands)
    @staticmethod
    def band(x,y,c):
        return Rectangle(width=1.43,height=.18,stroke_width=0,fill_color=c,fill_opacity=1).move_to([x,y,0])


class Plot:
    """Affine coordinates, adapted from the house chi-square film."""
    def __init__(self,box,xr,yr,xticks=(),yticks=()):
        self.x0,self.x1,self.y0,self.y1=box
        self.xr,self.yr=xr,yr
        self.parts=VGroup(Line(self.pt(xr[0],yr[0]),self.pt(xr[1],yr[0]),color=TEXT,stroke_width=2),
                          Line(self.pt(xr[0],yr[0]),self.pt(xr[0],yr[1]),color=TEXT,stroke_width=2))
        for v,s in xticks:
            p=self.pt(v,yr[0]); self.parts.add(Line(p,p+DOWN*.1,color=TEXT),T(s,28).next_to(p,DOWN,buff=.16))
        for v,s in yticks:
            p=self.pt(xr[0],v); self.parts.add(Line(p,p+LEFT*.1,color=TEXT),T(s,28).next_to(p,LEFT,buff=.15))
    def pt(self,x,y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0),0])


def hybrid_plot():
    p=Plot((.35,5.65,-2.9,3.1),(1,5),(0,100),[(n,str(n)) for n in range(1,6)],[(0,'0'),(50,'50'),(100,'100')])
    axes=VGroup(p.parts,label('share of molecules (%)',2.9,3.65,28),label('generation (n)',3,-3.65,28))
    n=np.arange(1,6); hybrids=100*2/2.**n; lights=100-hybrids
    lines,dots=VGroup(),VGroup()
    for vals,c in ((hybrids,GOLD),(lights,TEAL)):
        pts=[p.pt(int(a),float(b)) for a,b in zip(n,vals)]
        lines.add(VMobject(color=c,stroke_width=4).set_points_as_corners(pts))
        dots.add(VGroup(*[Dot(q,radius=.075,color=c) for q in pts]))
    # Labels sit next to the corresponding terminal segments, clear of the lines.
    legend=VGroup(label('hybrid',4.8,-1.6,28,GOLD),label('light',4.9,2.1,28,TEAL))
    foot=VGroup(label('computed: 2 / 2ⁿ',4.05,.55,28,GOLD),
                label('synchronous rounds;\nno recycling',4.05,-.3,26))
    return axes,lines,dots,legend,foot


class S00Title(TitleCard):
    TITLE='Each Strand Spells Its Partner'
    LESSON=LESSON
    def construct(self):
        pro,euk,_=cell_pair()
        backdrop=VGroup(pro,euk).scale(.42).move_to([-4.8,-1.6,0]).set_opacity(.4)
        coil=thread((3,-2.0,0),3.8,2.0).set_stroke(opacity=.2).set_fill(opacity=0)
        title=label(self.TITLE,0,.8,48)
        lesson=label(self.LESSON,0,2,28)
        rule=Line([-1,-.1,0],[1,-.1,0],color=GOLD,stroke_width=4)
        self.add(backdrop,coil,lesson,schematic())
        self.play(FadeIn(title),Create(rule),Rotate(coil,.08),run_time=.6)
        self.wait(.8)
        self.play(FadeOut(VGroup(title,lesson,rule,backdrop,coil)),run_time=.6)


class S01Question(SpokenScene):
    def construct(self):
        # Keep the long starting path as a before/after reference after compression.
        long=thread((-4.8,0,0),1.5,5.5,1.2)
        coil=long.copy()
        nucleus=Circle(.42,color=TEXT,stroke_width=3).move_to([-1.5,-.4,0])
        self.add(long,label('~2 m DNA',-4.8,3.2,34),schematic())
        self.at('fit in a human nucleus')
        self.add(coil)
        packed=thread((-1.5,-.4,0),.65,.65,5)
        self.play(Create(nucleus),Transform(coil,packed),long.animate.set_stroke(opacity=.5),run_time=1.5)
        self.at('too small')
        arrow=Arrow([-3.55,-.4,0],[-2.1,-.4,0],color=TEXT,stroke_width=3,buff=0)
        self.play(GrowArrow(arrow),FadeIn(label('0.005–0.010 mm wide',-1.45,-1.6,28)),
                  FadeIn(label('~6 billion base pairs',-1.45,2.2,28)),run_time=.5)
        self.add(Line([-1.5,-1.28,0],[-1.5,-.9,0],color=TEXT,stroke_width=2))
        self.at('How is it packed')
        self.play(FadeIn(stamp('How is DNA\npacked and copied?',3.4,.5,36)),run_time=.65)
        self.finish()


class S02Packing(SpokenScene):
    def construct(self):
        pro,euk,plasmids=cell_pair()
        q=label('Packed and copied?',3.9,3.2,30)
        self.add(pro,euk,schematic(),q)
        self.at('Cells pack DNA into chromosomes')
        self.play(Indicate(pro[1],color=OLD,scale_factor=1.04),run_time=.65)
        rna=thread((4.4,1.45,0),1.3,1.2,2,ORANGE)
        self.at('while some viruses use')
        self.play(Create(rna),run_time=.45)
        rna_label=label('some viruses:\nRNA',4.4,.1,30,ORANGE)
        self.play(FadeIn(rna_label),run_time=.35)
        self.at('Prokaryotes usually')
        self.play(FadeIn(label('prokaryote',-4.6,2.75,32)),run_time=.4)
        self.at('one circular chromosome')
        note=label('circular chromosome\nmembrane-free nucleoid',-4.6,-2.65,26)
        self.play(FadeIn(note),Indicate(pro[1],color=OLD,scale_factor=1.04),run_time=.6)
        self.at('Eukaryotes usually')
        self.play(FadeIn(label('eukaryote',0,2.75,32)),run_time=.4)
        note2=label('linear chromosomes\nhistone spools\nin a nucleus',0,-2.7,26)
        self.at('wind linear chromosomes')
        self.play(FadeIn(note2),Indicate(euk[2],color=OLD,scale_factor=1.03),run_time=.7)
        self.at('Either can carry')
        self.play(FadeOut(rna),FadeOut(rna_label),run_time=.3)
        self.play(Create(plasmids),run_time=.5)
        self.at('called plasmids')
        self.play(FadeIn(label('plasmids:\neither cell type',4.3,-1.5,30)),run_time=.45)
        self.finish()


class S03Ladder(SpokenScene):
    def construct(self):
        ladder=Ladder(pairs=False,directions=True)
        def lx(y): return -4-1.25*np.cos(TAU*(y+2.4)/4.8)
        def rx(y): return -4+1.25*np.cos(TAU*(y+2.4)/4.8)
        coil=VGroup(*[ParametricFunction(lambda y,f=f: np.array([f(y),y,0]),
                    t_range=[-2.4,2.4,.02],color=OLD,stroke_width=7) for f in (lx,rx)])
        rungs=VGroup(*[Line([lx(y),y,0],[rx(y),y,0],color=TEXT,stroke_width=9) for y in ladder.ys])
        self.add(coil,rungs,schematic())
        self.at('double helix')
        title=label('double helix',-4,3.3,34)
        self.play(FadeIn(title),run_time=.4)
        self.at('Strong covalent bonds')
        straight=VGroup(*[Line([-5.25,y,0],[-2.75,y,0],color=TEXT,stroke_width=9) for y in ladder.ys])
        self.play(Transform(coil,ladder.rails),Transform(rungs,straight),run_time=.8)
        cov=label('covalent backbones',1.3,2.35,32)
        leader=VGroup(Line([-.9,2.35,0],[-1.65,2.35,0],color=TEXT,stroke_width=2),
                      Line([-1.65,2.35,0],[-2.65,2.35,0],color=TEXT,stroke_width=2))
        self.play(FadeIn(cov),Create(leader),run_time=.5)
        down=Arrow([-5.9,2.1,0],[-5.9,-2.1,0],color=TEXT,buff=0,stroke_width=4)
        up=Arrow([-2.1,-2.1,0],[-2.1,2.1,0],color=TEXT,buff=0,stroke_width=4)
        self.at('One strand runs')
        self.play(GrowArrow(down),FadeIn(VGroup(ladder.ends[0],ladder.ends[1])),run_time=.65)
        self.at('while its partner runs opposite')
        self.play(GrowArrow(up),FadeIn(VGroup(ladder.ends[2],ladder.ends[3])),run_time=.65)
        self.at('anti')
        anti=label('antiparallel',.25,-1.4,34)
        self.play(FadeIn(anti),Create(Line([-1.2,-1.4,0],[-1.95,-1.4,0],color=TEXT,stroke_width=2)),run_time=.4)
        self.finish()


class S04Rings(SpokenScene):
    def construct(self):
        d=Ladder(directions=True,notched=False)
        neutral=VGroup(*[Rectangle(width=2.5,height=.22,stroke_width=0,fill_color=TEXT,fill_opacity=.35)
                       .move_to([-4,y,0]) for y in d.ys])
        self.add(d.rails,d.ends,neutral,schematic())
        h=label('hydrogen bonds',.65,2.8,30)
        leader=VGroup(Line([-1.2,2.8,0],[-1.8,2.8,0],color=TEXT,stroke_width=2),
                      Line([-1.8,2.8,0],[-2.25,2.5,0],color=TEXT,stroke_width=2),
                      Line([-2.25,2.5,0],[-3.65,2.5,0],color=TEXT,stroke_width=2),
                      Line([-3.65,2.5,0],[-3.65,2.1,0],color=TEXT,stroke_width=2))
        self.at('Weak hydrogen bonds')
        self.play(FadeIn(h),Create(leader),run_time=.45)
        pur=label('purines: 2 rings\nA  adenine\nG  guanine',2.9,.65,30,BLUE)
        self.at('Purines have two rings',lead=.7)
        self.play(FadeOut(neutral),LaggedStart(*[FadeIn(b,shift=RIGHT*.3) for b in d.left],lag_ratio=.12),FadeIn(pur),run_time=.65)
        pyr=label('pyrimidines: 1 ring\nC  cytosine\nT  thymine',2.9,-1.15,30,PINK)
        self.at('Perimidines have one ring',lead=.6)
        self.play(LaggedStart(*[FadeIn(b,shift=LEFT*.3) for b in d.right],lag_ratio=.12),FadeIn(d.seams),FadeIn(pyr),run_time=.6)
        u=label('U in RNA',3,-2.6,30,ORANGE)
        self.at('uracil in RNA',lead=.5)
        self.play(FadeIn(u),run_time=.3)
        self.at('Pairing one purine',lead=.7)
        self.play(FadeOut(VGroup(pur,pyr,u,h,leader)),run_time=.25)
        wide=VGroup(base('A',1.35,1.8,True,False),base('G',3.0,1.8,True,False))
        narrow=VGroup(base('T',1.85,.55,False,False),base('C',2.7,.55,False,False))
        wrong=VGroup(wide,narrow,*[Line([x,y-.45,0],[x,y+.45,0],color=OLD,stroke_width=3) for x,y in ((.57,1.8),(3.77,1.8),(1.45,.55),(3.1,.55))],label('×',4.9,1.8,44,RED),label('×',4.9,.55,44,RED),
                     label('too wide',5.0,2.45,26,RED),label('too narrow',4.9,-.05,26,RED))
        # Keep both rejected widths and the correct width visible through the result.
        good=VGroup(base('A',2.1,-1.25,True,False),base('T',3.23,-1.25,False,False),
                    label('steady width (~2 nm)',3,-2.3,30))
        self.play(FadeIn(wrong),FadeIn(good),run_time=.5)
        self.finish()


class S05Pairing(SpokenScene):
    def construct(self):
        d=Ladder(directions=True)
        self.add(d.all,schematic())
        self.at('Adenine pairs with thymine')
        at=stamp('A  ↔  T',3,1.7,40)
        self.play(FadeIn(at),Indicate(VGroup(d.left[0],d.right[0]),color=TEXT,scale_factor=1.04),run_time=.65)
        self.at('guanine pairs with cytosine')
        gc=stamp('G  ↔  C',3,.2,40)
        self.play(FadeIn(gc),Indicate(VGroup(d.left[1],d.right[1]),color=TEXT,scale_factor=1.04),run_time=.65)
        self.at('complementary')
        comp=label('complementary,\nnot identical',3,-1.65,32)
        self.play(FadeIn(comp),run_time=.5)
        self.at('Each strand spells out its partner')
        self.play(FadeOut(VGroup(at,gc,comp)),run_time=.25)
        self.play(FadeIn(label('Each strand\nspells its partner',3,1.0,40)),run_time=.4)
        self.at('opening the helix')
        self.play(VGroup(d.rails[0],d.left).animate.shift(LEFT*.15),
                  VGroup(d.rails[1],d.right).animate.shift(RIGHT*.15),FadeOut(d.seams),run_time=.8)
        self.finish()


class S06PredictQ(SpokenScene):
    def construct(self):
        d,bar,q,tag=predicted()
        self.add(d,tag)
        self.at('Pairing lets you work out')
        self.play(FadeIn(bar[0]),run_time=.45)
        self.at('Suppose')
        self.play(FadeIn(VGroup(*bar[1:])),run_time=.6)
        self.at('What percentage is guanine')
        self.play(FadeIn(q),run_time=.6)
        self.finish()


class S07Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.add(*predicted())
        track=Circle(.42,color=TEXT,stroke_width=3).move_to([5.95,-3.0,0])
        progress=ValueTracker(0)
        sweep=always_redraw(lambda: Arc(radius=.42,start_angle=PI/2,
                            angle=-TAU*max(.001,progress.get_value()),color=GOLD,stroke_width=7).move_arc_center_to([5.95,-3.0,0]))
        self.add(track,sweep,label('5 s',4.95,-3,28))
        self.play(progress.animate.set_value(1),run_time=5,rate_func=linear)


class S08PredictReveal(SpokenScene):
    def construct(self):
        d,bar,q,tag=predicted()
        self.add(d,bar,q,tag)
        self.at('Thiamine matches adenine')
        intermediate=composition_bar(thymine=True)
        self.remove(q)
        bar[2][2].set_opacity(0)
        moves=[]
        for i in range(1,5):
            moves += [Transform(bar[i][0],intermediate[i][0]),Transform(bar[i][1],intermediate[i][1])]
            if i!=2: moves.append(bar[i][2].animate.move_to(intermediate[i][2]))
        self.play(*moves,run_time=.6)
        self.remove(bar)
        bar=intermediate
        self.add(bar)
        subtotal=label('A + T = 60%',3,-.85,32)
        self.play(FadeIn(subtotal),run_time=.35)
        self.at('Whatever remains')
        rem=label('40% remains',3,-1.6,32)
        self.play(FadeIn(rem),run_time=.35)
        self.at('splits evenly')
        for cell in list(bar)[3:5]: cell[2].set_opacity(0)
        solved=composition_bar(True)
        self.remove(bar)
        bar=solved
        self.add(bar)
        ring=SurroundingRectangle(bar[3][0],color=TEXT,buff=-.08,stroke_width=3)
        self.play(Create(ring),run_time=.35)
        self.at('So purines and pyrimidines')
        self.play(FadeOut(subtotal),FadeOut(rem),FadeOut(ring),run_time=.25)
        self.play(FadeIn(label('A = T     G = C\npurines = pyrimidines = 50%',3,-1.55,30)),
                  FadeIn(label('computed',3,-2.8,28)),run_time=.5)
        self.finish()


def data_table():
    g=VGroup(label('double-stranded DNA · base composition (%)',0,3.3,32))
    cols=[-1.8,.4,2.6,4.8]
    for b,x,c in zip('ATGC',cols,[BLUE,PINK,BLUE,PINK]): g.add(label(b,x,2.6,30,c))
    rows=VGroup()
    for i,(name,*vals) in enumerate(DATA):
        y=1.9-i*.52
        row=VGroup(label(name,-4.9,y,28))
        for v,x,c in zip(vals,cols,[BLUE,PINK,BLUE,PINK]):
            w=1.6*v/40
            row.add(Rectangle(width=w,height=.09,stroke_width=0,fill_color=c,fill_opacity=1)
                    .move_to([x-.8+w/2,y-.22,0]),label(f'{v:.1f}',x,y+.02,28))
        rows.add(row)
    g.add(rows)
    return g,rows


def totals_chart():
    g=VGroup(label('double-stranded DNA · computed totals (%)',0,3.3,32),
             label('purines (A + G)',-1.2,2.6,28,BLUE),label('A + T',3.5,2.6,28))
    starts=[-2.7,2]; width=3
    for x in starts:
        g.add(DashedLine([x+width*.5,-1.15,0],[x+width*.5,1.92,0],color=TEXT,dash_length=.1),
              label('50%',x+width*.5,2.12,26))
    for i,(name,a,t,gg,c) in enumerate(DATA):
        y=1.65-i*.44
        g.add(label(name,-4.9,y,28))
        for x,v,col in zip(starts,(a+gg,a+t),(BLUE,TEXT)):
            w=width*v/100
            g.add(Rectangle(width=w,height=.16,stroke_width=0,fill_color=col,fill_opacity=.9)
                  .move_to([x+w/2,y,0]),label(f'{v:.1f}',x+width+.55,y,28))
    pur=[a+gg for _,a,t,gg,c in DATA]; ats=[a+t for _,a,t,gg,c in DATA]
    ranges=VGroup(label(f'{min(pur):.1f}–{max(pur):.1f}%',-1.2,-1.65,28,BLUE),
                  label(f'{min(ats):.1f}–{max(ats):.1f}%',3.5,-1.65,28))
    lo=2+width*min(ats)/100; hi=2+width*max(ats)/100
    ranges.add(Line([lo,-1.2,0],[hi,-1.2,0],color=TEXT),
               Line([lo,-1.1,0],[lo,-1.3,0],color=TEXT),Line([hi,-1.1,0],[hi,-1.3,0],color=TEXT))
    return g,ranges


class S09EvidenceTable(SpokenScene):
    def construct(self):
        table,rows=data_table()
        source=label('computed from Rekvig 2019, Table 1 · secondary examples',0,-3.55,26)
        caveat=label('counts alone do not prove the helix',0,-2.15,28)
        self.add(table,source,caveat)
        self.at('Adenine stays close to thymine')
        self.play(Indicate(VGroup(table[1],table[2]),color=TEXT,scale_factor=1.08),run_time=.6)
        self.at('guanine stays close to cytosine')
        self.play(Indicate(VGroup(table[3],table[4]),color=TEXT,scale_factor=1.08),run_time=.6)
        self.at('Purine sit near half')
        totals,ranges=totals_chart()
        self.play(FadeOut(table),run_time=.2)
        self.play(FadeIn(totals),FadeIn(ranges),run_time=.5)
        self.at('share shifts by species')
        self.play(Indicate(ranges,color=GOLD,scale_factor=1.03),run_time=.55)
        self.at('In single')
        title=label('single-stranded viral DNA · invented numbers',0,-2.7,28,RED)
        vals=(33,19,29,19); viral=VGroup(); pos=-5.8
        for b,v,col in zip('ATGC',vals,[BLUE,PINK,BLUE,PINK]):
            w=11.6*v/100
            viral.add(Rectangle(width=w,height=.55,color=col,fill_color=col,fill_opacity=.5)
                      .move_to([pos+w/2,-3.35,0]),label(f'{b} {v}%',pos+w/2,-3.35,26))
            pos+=w
        self.remove(source)
        self.play(FadeIn(title),FadeIn(viral,shift=UP*.2),run_time=.6)
        self.finish()


class S10Unzip(SpokenScene):
    def construct(self):
        d=Ladder(directions=True,notched=False)
        self.add(d.all,schematic())
        self.add(label('copying DNA',3,2.2,36))
        note=label('hydrogen bonds break',3,.8,30)
        self.at('weak hydrogen bonds',lead=.5)
        self.play(FadeIn(note),run_time=.25)
        # Release seams from the bottom upward before moving intact backbones.
        self.play(LaggedStart(*[FadeOut(v) for v in reversed(d.seams)],lag_ratio=.2),run_time=.6)
        self.play(VGroup(d.rails[0],d.left,d.ends[0],d.ends[1]).animate.shift(LEFT*.5),
                  VGroup(d.rails[1],d.right,d.ends[2],d.ends[3]).animate.shift(RIGHT*.5),run_time=.7)
        self.at('strong covalent backbones')
        self.play(Transform(note,label('covalent backbones\nstay whole',3,.8,30)),
                  Indicate(d.rails,color=OLD,scale_factor=1.02),run_time=.55)
        self.at('Each intact old strand',lead=.7)
        dd=daughters(w=1.65)
        # Transform complete lettered templates; new partners then enter from the open space.
        oldleft=VGroup(d.rails[0],d.left,d.ends[0],d.ends[1])
        oldright=VGroup(d.rails[1],d.right,d.ends[2],d.ends[3])
        lefttarget=VGroup(dd[0][0][0],*[r[0] for r in dd[0][1]],dd[0][2][0],dd[0][2][2])
        righttarget=VGroup(dd[1][0][1],*[r[1] for r in dd[1][1]],dd[1][2][1],dd[1][2][3])
        self.play(ReplacementTransform(oldleft,lefttarget),ReplacementTransform(oldright,righttarget),run_time=.65)
        self.remove(d.all)
        self.add(lefttarget,righttarget)
        incoming=VGroup(dd[0][0][1],dd[1][0][0],*[r[1] for r in dd[0][1]],*[r[0] for r in dd[1][1]],
                        dd[0][2][1],dd[0][2][3],dd[1][2][0],dd[1][2][2])
        self.play(FadeIn(incoming,shift=RIGHT*.15),FadeIn(strand_key(2.5,-1.25)),run_time=.55)
        self.at('rare errors still slip in',lead=.8)
        alert=label('rare errors still happen',3,-2.45,30,RED)
        self.play(FadeIn(alert),Flash(dd[0][1][1],color=RED,flash_radius=.4),run_time=.35)
        self.finish()


class S11Models(SpokenScene):
    def construct(self):
        dd=daughters(x=-4.3,h=4.6,w=1.2)
        cons=mini_pair('conservative',3,1.8,1.45)
        disp=mini_pair('dispersive',3,-.2,1.45)
        semi=mini_pair('semiconservative',3,-2.2,1.45)
        self.add(dd,schematic(),strand_key(),cons,disp,semi)
        self.at('Conservative copying')
        self.play(FadeIn(label('conservative',-.25,1.8,30)),Indicate(cons,scale_factor=1.03),run_time=.5)
        self.at('Dispersive copying',lead=.5)
        self.play(FadeIn(label('dispersive',-.25,-.2,30)),Indicate(disp,scale_factor=1.03),run_time=.5)
        self.at('Semiconservative copying',lead=.5)
        self.play(FadeIn(label('semiconservative',.0,-2.2,28)),Indicate(semi,scale_factor=1.03),run_time=.5)
        self.finish()


class S12MeselsonSetup(SpokenScene):
    def construct(self):
        models=model_strip(); tubes=Tubes(0)
        cell=RoundedRectangle(width=2.6,height=3.3,corner_radius=1,color=OLD,
                    fill_color=OLD,fill_opacity=.08).move_to([-4.6,-.4,0])
        circle=Circle(.65,color=OLD,stroke_width=5).move_to(cell)
        name=label('Meselson & Stahl · 1958',-3.95,-3.05,28)
        tag=label('schematic: CsCl density gradient',2.45,-3.55,26)
        self.add(models,cell,circle,name,tubes.glass,tubes.names,tag,label('E. coli',-4.6,1.65,30))
        self.at('Bacteria grew with heavy',lead=.6)
        heavy=label('heavy ¹⁵N',-4.6,-2.45,30,OLD)
        self.play(FadeIn(heavy),run_time=.4)
        self.at('then switched to light',lead=.5)
        self.play(cell.animate.set_fill(TEAL,opacity=.2),Transform(heavy,label('light ¹⁴N',-4.6,-2.45,30,TEAL)),run_time=.6)
        self.at('Spun in dense salt')
        self.play(Indicate(tubes.glass,color=TEXT,scale_factor=1.01),run_time=.5)
        self.at('DNA separates into bands',lead=.4)
        self.play(FadeIn(tubes.bands[0]),run_time=.5)
        self.finish()


class S13MeselsonBands(SpokenScene):
    def construct(self):
        models=model_strip(); tubes=Tubes(0)
        tag=label('schematic: CsCl density gradient',2.45,-3.55,26)
        key=mini_pair('semiconservative',-4.5,.0,2.5,.6)
        self.add(models,tubes.all,tag,key)
        self.at('After one generation')
        one=Tubes(1)
        self.play(FadeIn(one.bands[1]),run_time=.6)
        self.at('ruling out conservative copying')
        self.play(models[0].animate.set_opacity(.25),Create(Cross(models[0][0],stroke_color=RED,stroke_width=5)),
                  FadeIn(label('out at Gen 1',-4.4,2.12,26,RED)),run_time=.5)
        self.at('After two generations')
        two=Tubes(2)
        self.play(FadeIn(two.bands[2]),run_time=.65)
        self.at('That ruled out uniform dispersive copying')
        self.play(models[1].animate.set_opacity(.25),Create(Cross(models[1][0],stroke_color=RED,stroke_width=5)),
                  FadeIn(label('out at Gen 2',0,2.12,26,RED)),run_time=.5)
        self.at('and matched')
        self.play(Create(SurroundingRectangle(models[2],color=GOLD,buff=.14,stroke_width=3)),run_time=.45)
        self.play(FadeIn(label('one parental half\nin each daughter',-4.5,-2.15,28)),run_time=.4)
        self.finish()


class S14GenerationsCurve(SpokenScene):
    def construct(self):
        axes,lines,dots,legend,foot=hybrid_plot()
        originals=mini_pair('semiconservative',-4.1,1.1,2.1,.5)
        brackets=VGroup(*[SurroundingRectangle(originals[6*j:6*j+6],buff=.15,color=GOLD,stroke_width=2) for j in range(2)])
        extras=mini_pair('conservative',-4.1,-1.25,1.1,.25).set_color(TEAL)
        self.add(axes,originals,foot,label('schematic',-4.1,-3.35,28))
        self.at('Each further round doubles')
        count=label('total: 2 → 4 → 8 → …',-3.9,2.95,28)
        self.play(FadeIn(count),FadeIn(extras),run_time=.6)
        self.play(Create(lines[1]),FadeIn(dots[1]),FadeIn(legend[1]),run_time=1)
        self.at('The two original heavy strands')
        self.play(Create(brackets),run_time=.45)
        self.at('stay whole in just two hybrids')
        self.play(Create(lines[0]),FadeIn(dots[0]),FadeIn(legend[0]),run_time=.9)
        self.at('so the hybrid fraction')
        shares=[f'{100*2/2**n:g}%' for n in range(1,6)]
        vals=label(' → '.join(shares[:2])+'\n→ '+' → '.join(shares[2:]),-4,-2.55,26,GOLD)
        self.play(FadeIn(vals),run_time=.35)
        self.finish()


class S15Idea(SpokenScene):
    def construct(self):
        dd=daughters(x=-4,y=.35,h=4.5,w=1.4)
        tubes=Tubes(2)
        # Scale only the geometry and recreate all labels at reading size.
        tubegeo=VGroup(tubes.glass,*[VGroup(*[m for m in b if not isinstance(m,Text)]) for b in tubes.bands])
        tubegeo.scale(.48).move_to([3.25,1.4,0])
        names=VGroup(*[label(f'Gen {n}',x,2.7,28) for n,x in enumerate((1.98,3.25,4.52))])
        p=Plot((1.2,5.5,-1.75,-.25),(1,5),(0,100),[(1,'1'),(3,'3'),(5,'5')],[(0,'0'),(100,'100')])
        pts=[p.pt(n,100*2/2**n) for n in range(1,6)]
        curve=VMobject(color=GOLD,stroke_width=4).set_points_as_corners(pts)
        self.add(dd,tubegeo,names,p.parts,curve,
                 label('hybrid (%)',3.4,.12,28,GOLD),label('generation',3.4,-2.4,26),
                 label('schematic',-4,-3.55,28),label('computed: 2 / 2ⁿ',3.3,-3.55,26,GOLD))
        self.at('Because every base pairs')
        self.play(Indicate(dd[0][1],color=TEXT,scale_factor=1.04),run_time=.6)
        self.at('each old strand templates a new one')
        self.play(Indicate(dd[1][0],color=TEAL,scale_factor=1.03),run_time=.6)
        self.at('Every new DNA molecule')
        self.play(FadeIn(label('Every new molecule keeps one old strand.',0,-2.95,32)),run_time=.55)
        self.at('Next one fork')
        self.play(FadeIn(label('Next: one fork, two directions',0,3.4,34)),run_time=.5)
        self.finish()


class S16End(EndCard):
    LINE='Every new DNA molecule keeps one old strand.'
