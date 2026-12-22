"""Random first, sorted later — the carried genetics bench.

The shared concept colours and teaching counts are in ../CHAPTERS.md.
Plot.pt and label follow ap-chi-square/scenes.py. All plotted positions,
sample means and sample standard deviations are calculated from COUNTS.
Cells, chromosomes, DNA ribbons and virus icons are schematic cartoons.
"""
from collections import Counter
from bp_style import *

ORANGE = "#F29E4C"
PURPLE = "#B18AE8"
WHITE = "#FFFFFF"
COUNTS = (0, 0, 1, 0, 3, 0, 0, 52, 2, 2)
SAMPLES = (4, 8, 6, 3, 9, 5, 7, 6, 8, 4)
TAKEAWAY = "Mutation supplies variation at random; selection sorts it."


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def arrow(a, b, color=TEXT, width=3):
    return Arrow(a, b, buff=.12, color=color, stroke_width=width,
                 tip_length=.16, max_tip_length_to_length_ratio=.35)


class Plot:
    """Reference film's explicit affine data-to-scene transformation."""
    def __init__(self, box, xr=(0, 55), yr=(0, 1)):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr
        self.parts = VGroup(Line(self.pt(0, 0), self.pt(55, 0), color=WHITE, stroke_width=2))
        for v in (0, 10, 20, 30, 40, 50):
            p = self.pt(v, 0)
            self.parts.add(Line(p, p + DOWN * .09, color=WHITE),
                           label(str(v), p[0], p[1]-.32, 26))

    def pt(self, x, y):
        return np.array([self.x0 + (x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0 + (y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0), 0.])


def world():
    # Persistent left bench and right analysis panel, including through new topics.
    return VGroup(
        RoundedRectangle(width=3.65, height=6.85, corner_radius=.2,
                         stroke_color="#364451", stroke_width=1.4,
                         fill_color="#18212B", fill_opacity=.45).move_to([-4.55, 0, 0]),
        RoundedRectangle(width=8.65, height=6.85, corner_radius=.2,
                         stroke_color="#364451", stroke_width=1.4,
                         fill_color="#121A25", fill_opacity=.45).move_to([1.75, 0, 0]),
        label("schematic", -4.55, -2.95, 26))


def cell(x, y, color=WHITE, w=1.35, h=.72):
    return RoundedRectangle(width=w, height=h, corner_radius=h*.47,
                            stroke_color=color, stroke_width=3,
                            fill_color=color, fill_opacity=.06).move_to([x, y, 0])


def phage(x, y, scale=1):
    head = RegularPolygon(6, radius=.25, color=BLUE, stroke_width=3,
                          fill_color=BLUE, fill_opacity=.16).move_to([x, y+.17, 0])
    tail = Line([x, y-.08, 0], [x, y-.48, 0], color=BLUE, stroke_width=3)
    legs = VGroup(Line([x, y-.35, 0], [x-.24, y-.55, 0], color=BLUE),
                  Line([x, y-.35, 0], [x+.24, y-.55, 0], color=BLUE))
    return VGroup(head, tail, legs).scale(scale, about_point=[x, y, 0])


def ribbon(x, y, color=TEAL, width=.9):
    # A plain bent ribbon, never molecular geometry.
    return VMobject(color=color, stroke_width=5).set_points_as_corners([
        [x-width/2, y-.08, 0], [x-width*.2, y+.13, 0],
        [x+width*.12, y-.12, 0], [x+width/2, y+.08, 0]])


def xbar(size=28, color=TEAL):
    x=T("x",size,color)
    bar=Line(x.get_left()+UP*(x.height/2+.055),
             x.get_right()+UP*(x.height/2+.055),color=color,stroke_width=2)
    return VGroup(x,bar)


def xi(size=28):
    x=T("x",size)
    i=T("i",size*.68).next_to(x,RIGHT,buff=.025).shift(DOWN*.09)
    i.layout_ok=True  # A deliberately smaller mathematical subscript.
    return VGroup(x,i)


def equation(parts,size=28):
    return VGroup(*[T(q,size) if isinstance(q,str) else q for q in parts]).arrange(RIGHT,buff=.07)


def carried_phage(x,y,scale=1,color=BLUE):
    body=phage(x,y,scale).set_color(color)
    # Fit BOTH dimensions of the ribbon inside the geometric coat.
    dna=ribbon(x,y+.17*scale,WHITE,.27*scale)
    dna.stretch_to_fit_height(.16*scale).set_stroke(width=2.5)
    return VGroup(body,dna)


def scissors_icon(x,y,scale=1):
    g=VGroup(Circle(radius=.11,color=RED).move_to([-.24,-.16,0]),
             Circle(radius=.11,color=RED).move_to([-.24,.16,0]),
             Line([-.15,-.12,0],[.28,.17,0],color=RED,stroke_width=3),
             Line([-.15,.12,0],[.28,-.17,0],color=RED,stroke_width=3))
    return g.scale(scale).move_to([x,y,0])


def flask(x, y, color=WHITE, scale=1, resistant=0):
    outline = Polygon([-.23,.58,0], [.23,.58,0], [.23,.22,0], [.48,-.49,0],
                      [-.48,-.49,0], [-.23,.22,0], color=color,
                      stroke_width=2.5, fill_color=WHITE, fill_opacity=.04)
    liquid = Polygon([-.34,-.12,0], [.34,-.12,0], [.45,-.44,0], [-.45,-.44,0],
                     stroke_width=0, fill_color=WHITE, fill_opacity=.24)
    g = VGroup(outline, liquid)
    if resistant:
        g.add(Dot([.05,-.3,0], radius=.065, color=GREEN))
    return g.scale(scale).move_to([x, y, 0])


def flasks(color=WHITE, results=False):
    return VGroup(*[flask(-5.5+(i%2)*1.85, 2.17-(i//2)*1.01, color,
                         scale=.66, resistant=COUNTS[i] if results else 0)
                    for i in range(10)])


def shimmer(g):
    # Existing liquid gently brightens; no distracting new objects during a hold.
    for i, f in enumerate(g):
        liquid = f[1]
        liquid.phase = i*.7
        liquid.add_updater(lambda m, dt: (
            setattr(m, 'phase', m.phase+dt),
            m.set_fill(opacity=.20+.045*np.sin(m.phase*1.8))))
    return g


def colonies(n, x, y, radius=.61, color=GREEN):
    # Deterministic sunflower packing shows exactly n colony dots.
    dots = VGroup()
    for i in range(n):
        r = radius*.82*np.sqrt((i+.5)/max(n,1))
        a = i*np.pi*(3-np.sqrt(5))
        dots.add(Dot([x+r*np.cos(a), y+r*np.sin(a), 0],
                     radius=.035 if n>10 else .065, color=color))
    return dots


def plates():
    rings, spots, nums, viruses = VGroup(), VGroup(), VGroup(), VGroup()
    for i,n in enumerate(COUNTS):
        x, y = -1.55+(i%5)*1.7, 1.58-(i//5)*2.3
        rings.add(Circle(radius=.61, color=WHITE, stroke_width=2).move_to([x,y,0]))
        spots.add(colonies(n,x,y))
        nums.add(label(str(n),x,y-.88,26,GOLD if n==max(COUNTS) else TEXT))
        viruses.add(phage(x,y+.85,.39))
    return rings,spots,nums,viruses


def prediction():
    w = world()
    # Leave a real footer below the panels rather than covering their borders.
    for panel in w[:2]:
        panel.stretch_to_fit_height(5.825).set_y(.4125)
    w[2].move_to([-4.55,-2.18,0])
    top = VGroup(*[flask(-5.8+(i%5)*.62,2.0-(i//5)*.8,GOLD,.45) for i in range(10)])
    bottom = VGroup(flask(-4.55,-.38,TEAL,1.1))
    samples = VGroup(*[Dot([-5.9+i*.30,-1.48,0],radius=.055,color=TEAL) for i in range(10)])
    bottom.add(arrow([-4.55,-.98,0],[-4.55,-1.34,0],TEAL),samples)
    names = VGroup(label("Separate cultures",-4.55,2.83,26,GOLD),
                   label("One culture",-4.55,.62,28,TEAL))
    p1,p2 = Plot((-1.75,5.65,1.0,2.0)),Plot((-1.75,5.65,-1.2,-.2))
    axes = VGroup(p1.parts,p2.parts,label("Separate cultures",1.9,2.4,28,GOLD),
                  label("One-culture samples",1.9,-.03,28,TEAL),
                  label("Resistant colonies per plate",1.9,-2.05,26))
    qs = VGroup(label("?",2.0,1.45,46,GOLD),label("?",2.0,-.75,46,TEAL))
    q = label("Separate cultures or one culture:\nwhich spreads more if mutations come first?",0,-3.13,30)
    # Blank opaque question footer covers only the low bench label.
    qbox = RoundedRectangle(width=12.75,height=.98,corner_radius=.12,
                            stroke_color=TEXT,stroke_width=1.5,fill_color=BG,fill_opacity=1).move_to(q)
    return w,top,bottom,names,axes,qs,VGroup(qbox,q)


def dotplot(counts,p,color):
    # Stack equal or neighbouring values until the true x coordinates do not collide.
    dots = VGroup()
    placed=[]
    for v in sorted(counts):
        pos=p.pt(v,0)+UP*.15
        while any(np.linalg.norm(pos-q)<.19 for q in placed):
            pos+=UP*.205
        placed.append(pos.copy())
        dots.add(Dot(pos,radius=.085,color=color))
    return dots


def charts():
    p1,p2=Plot((-1.75,5.65,.95,1.95)),Plot((-1.75,5.65,-1.65,-.65))
    axes=VGroup(p1.parts,p2.parts,label("Separate cultures",1.15,1.96,28,GOLD),
                label("One-culture samples",1.4,-.63,28,TEAL),
                label("Resistant colonies per plate",1.95,-2.70,26),
                label(f"n = {len(COUNTS)} each",4.8,1.96,26))
    dots=VGroup(dotplot(COUNTS,p1,GOLD),dotplot(SAMPLES,p2,TEAL))
    note=label("invented counts; stats computed",1.75,-3.13,26)
    return axes,dots,note,p1,p2


def left_results(results=True):
    return VGroup(label("Separate cultures",-4.55,2.8,26,GOLD),
                  shimmer(flasks(GOLD,results)))


def lineage(cx, induced=False):
    # Growth runs down the page, virus contact has its own lower step.
    nodes,links=VGroup(),VGroup()
    levels=[[(cx,1.8)],[(cx-.55,.75),(cx+.55,.75)],
            [(cx-.85,-.35),(cx-.28,-.35),(cx+.28,-.35),(cx+.85,-.35)]]
    prev=[]
    for j,level in enumerate(levels):
        current=[]
        for k,(x,y) in enumerate(level):
            c=GREEN if not induced and (j==1 and k==0 or j==2 and k<2) else WHITE
            n=cell(x,y,c,w=.44,h=.27)
            nodes.add(n);current.append(n)
            if j:
                links.add(Line(prev[k//2].get_bottom(),n.get_top(),color=c,stroke_width=2))
        prev=current
    virus=phage(cx,-1.45,.65)
    survivors=VGroup(*[cell(cx-.42+k*.7,-2.35,GREEN,.44,.27)
                        for k in range(1 if induced else 2)])
    return nodes,links,virus,survivors


REPLICA_COORDS=((-0.46,.43),(.42,-.36))
OTHER_COORDS=((-0.65,-.42),(-.25,-.65),(.1,.65),(.67,.33),(.05,.05),(-.6,.05),(.65,-.68))


def petri(x,y,virus=False,master=False):
    rim=Circle(radius=1.28,color=BLUE if virus else WHITE,stroke_width=3,
               fill_color=BLUE if virus else WHITE,fill_opacity=.07).move_to([x,y,0])
    dots=VGroup(*[Dot([x+a,y+b,0],radius=.085,color=WHITE) for a,b in REPLICA_COORDS+OTHER_COORDS])
    return VGroup(rim,dots)


def resistant_spots(x,y):
    return VGroup(*[VGroup(Dot([x+a,y+b,0],radius=.09,color=GREEN),
                           Circle(radius=.18,color=GREEN,stroke_width=2).move_to([x+a,y+b,0]))
                   for a,b in REPLICA_COORDS])


def replica_frame():
    master=petri(-4.55,.15,master=True)
    a,b=petri(-.3,.15,True),petri(4.1,.15,True)
    a[1].set_opacity(0);b[1].set_opacity(0)
    labels=VGroup(label("Master: no virus",-4.55,-1.7,26),
                  label("Virus plate",-.3,-1.7,28,BLUE),label("Virus plate",4.1,-1.7,28,BLUE))
    return master,a,b,labels


def selection(x=2.6,y=.0):
    sieve=VGroup(Line([x,y+1.35,0],[x,y-1.35,0],color=BLUE,stroke_width=5))
    for dy in (-.95,-.3,.3,.95):
        sieve.add(Line([x-.15,y+dy,0],[x+.15,y+dy+.19,0],color=BLUE,stroke_width=4))
    before=VGroup(*[cell(x-1.65+(i%2)*.66,y+1.1-(i//2)*.7,
                        GREEN if i in (1,4) else WHITE,.43,.25) for i in range(6)])
    after=VGroup(cell(x+1.5,y+.45,GREEN,.55,.3),cell(x+1.5,y-.45,GREEN,.55,.3))
    return sieve,before,after


def chrom(x,y,color=WHITE,scale=1,replicated=True):
    if replicated:
        g=VGroup(Line([x-.13,y+.33,0],[x+.13,y-.33,0],color=color,stroke_width=6),
                 Line([x+.13,y+.33,0],[x-.13,y-.33,0],color=color,stroke_width=6))
    else:
        g=VGroup(Line([x,y+.29,0],[x,y-.29,0],color=color,stroke_width=6))
    return g.scale(scale,about_point=[x,y,0])


def diploid():
    return VGroup(Circle(radius=1.28,color=WHITE,stroke_width=2).move_to([-4.55,.75,0]),
                  chrom(-4.88,.75),chrom(-4.22,.75),
                  label("2n · Pair A",-4.55,2.48,30),
                  label("Homologous pair",-4.55,-1.15,26))


def division(cx,mi=True,finished=True,compact=False):
    gy=.05 if compact else -1.15
    ly=-.57 if compact else -1.87
    ry=-1.05 if compact else -2.60
    title=label("Meiosis I error" if mi else "Meiosis II error",cx,2.67,28)
    daughters=VGroup(*[Circle(radius=.51,color=WHITE,stroke_width=2).move_to([cx+d,1.55,0]) for d in (-.87,.87)])
    if mi:
        contents=VGroup(chrom(cx-1.05,1.55,WHITE,.7),chrom(cx-.69,1.55,WHITE,.7))
        amounts=(2,2,0,0)
    else:
        contents=VGroup(chrom(cx-.87,1.55,WHITE,.8),chrom(cx+.87,1.55,WHITE,.8))
        amounts=(1,1,2,0)
    gametes,arrows=VGroup(),VGroup()
    for i,n in enumerate(amounts):
        x=cx-1.42+i*.95
        col=ORANGE if n==2 else RED if n==0 else WHITE
        circle=Circle(radius=.34,color=col,stroke_width=3).move_to([x,gy,0])
        rods=VGroup(*[chrom(x+(j-(n-1)/2)*.23,gy,col,.61,False) for j in range(n)])
        txt=label("n + 1" if n==2 else "n − 1" if n==0 else "n",x,ly,26,col)
        gametes.add(VGroup(circle,rods,txt))
        arrows.add(arrow([cx+(-.87 if i<2 else .87),.98,0],[x,gy+.38,0],col,2))
    result=label("All 4 abnormal" if mi else "2 normal, 2 abnormal",cx,ry,26,ORANGE if mi else TEXT)
    return title,daughters,contents,arrows,gametes,result


def bars(x,y,kind):
    def strip(seq,yy):
        return VGroup(*[Rectangle(width=.32,height=.19,stroke_width=1,stroke_color=BG,
                                  fill_color=c,fill_opacity=1).move_to([x+(i-(len(seq)-1)/2)*.32,yy,0])
                        for i,c in enumerate(seq)])
    colors=[WHITE,WHITE,ORANGE,WHITE]
    before=strip(colors,y+.30)
    if kind=="deletion": seq=[WHITE,WHITE,WHITE]
    elif kind=="duplication": seq=[WHITE,WHITE,ORANGE,ORANGE,WHITE]
    elif kind=="inversion": seq=colors
    else: seq=[WHITE,WHITE,GREY,WHITE]
    after=strip(seq,y-.20)
    if kind=="inversion":
        before.add(Arrow([x+.04,y+.30,0],[x+.28,y+.30,0],buff=0,color=BG,
                         stroke_width=2,tip_length=.07,max_tip_length_to_length_ratio=.4))
        after.add(Arrow([x+.28,y-.20,0],[x+.04,y-.20,0],buff=0,color=BG,
                        stroke_width=2,tip_length=.07,max_tip_length_to_length_ratio=.4))
    if kind=="translocation":
        before.add(strip([GREY,GREY,GREY,GREY],y+.04))
        after.add(strip([GREY,GREY,ORANGE,GREY],y-.47))
    return before,after,label(kind,x,y-.88,26,ORANGE)


class S00Title(TitleCard):
    TITLE="Random first, sorted later"
    LESSON="Mutations and New Variation"

    def construct(self):
        self.add(world(),shimmer(flasks()))
        title=label("Random first,\nsorted later",1.75,.5,48)
        lesson=label(self.LESSON,1.75,2.2,28)
        viruses=VGroup(*[phage(x,2.9,.55) for x in (-5.45,-3.62)])
        self.add(viruses)
        self.play(FadeIn(title),FadeIn(lesson),run_time=.55)
        self.wait(1.45)


class S01Question(SpokenScene):
    def construct(self):
        fs=shimmer(flasks());rings,spots,nums,viruses=plates()
        self.add(world(),fs,rings)
        self.at("Flood parallel",lead=0)
        pours=VGroup(*[arrow([-2.5,1.9,0],[-2.15,1.9,0],WHITE),
                       arrow([-2.5,-.6,0],[-2.15,-.6,0],WHITE)])
        self.play(FadeIn(pours),LaggedStart(*[FadeIn(v,shift=DOWN*.2) for v in viruses],lag_ratio=.09),run_time=1.6)
        self.at("Half the plates")
        zeros=VGroup(*[nums[i] for i,n in enumerate(COUNTS) if n==0])
        self.play(FadeIn(zeros),run_time=.45)
        self.at("several grow")
        ix=[i for i,n in enumerate(COUNTS) if 0<n<max(COUNTS)]
        self.play(*[FadeIn(spots[i]) for i in ix],*[FadeIn(nums[i]) for i in ix],run_time=.6)
        self.at("and one explodes",lead=.5)
        j=COUNTS.index(max(COUNTS))
        self.play(FadeIn(spots[j]),FadeIn(nums[j]),run_time=.8)
        tag=label("invented counts\n~200 million cells each",1.75,-2.13,26)
        self.play(FadeIn(tag),run_time=.45)
        self.at("Does the virus")
        self.play(FadeIn(label("Virus causes resistance,\nor picks it out?",1.75,-2.82,32)),run_time=.55)
        self.finish()


class S02TwoIdeas(SpokenScene):
    def construct(self):
        self.add(world())
        badge=VGroup(label("Luria & Delbrück",-4.55,2.2,27),
                     label("1943 · E. coli",-4.55,1.55,27),
                     petri(-4.55,-.6).scale(.72,about_point=[-4.55,-.6,0]))
        left=lineage(-.4,True);right=lineage(4.05)
        self.add(badge,left[0],left[1])
        self.at("Salvador Luria",lead=0)
        self.at("two competing ideas")
        right[0].set_color(WHITE);right[1].set_color(WHITE)
        self.play(FadeIn(right[0]),Create(right[1]),run_time=.7)
        self.at("Maybe virus contact",lead=.6)
        self.play(FadeIn(left[2]),run_time=.4)
        self.play(FadeIn(label("1. Induced",-.4,2.65,30)),run_time=.35)
        self.at("induces cells")
        self.play(FadeIn(left[3]),run_time=.55)
        self.at("Or maybe random",lead=.55)
        self.play(FadeIn(label("2. Random first",4.05,2.65,30,GOLD)),run_time=.45)
        self.at("mutations arise")
        target=lineage(4.05)
        self.play(Transform(right[0],target[0]),Transform(right[1],target[1]),run_time=.7)
        self.at("before the virus",lead=.5)
        self.play(FadeIn(right[3]),run_time=.45)
        self.play(FadeIn(right[2],shift=DOWN*.2),run_time=.5)
        self.finish()


class S03PredictQ(SpokenScene):
    def construct(self):
        w,top,bottom,names,axes,qs,q=prediction()
        self.add(w,top,names[0],axes)
        self.at("Compare separate",lead=0)
        self.at("repeated samples",lead=.6)
        self.play(FadeIn(bottom),FadeIn(names[1]),run_time=.65)
        self.at("If mutations come")
        self.play(FadeIn(qs),FadeIn(q),run_time=.6)
        self.finish()


class S04Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.add(*prediction())
        # User explicitly requests a still, exact five-second thinking pause.
        self.wait(5)


class S05RevealJackpot(SpokenScene):
    def construct(self):
        old=prediction();self.add(*old)
        axes,dots,note,p1,p2=charts()
        fs=left_results(False)
        self.at("The separate cultures",lead=0)
        self.play(*[FadeOut(x) for x in old[1:]],run_time=.25)
        self.play(ReplacementTransform(old[0],world()),FadeIn(fs),FadeIn(axes),FadeIn(note),run_time=.4)
        # One culture's repeated samples are a tight cluster; expose before naming scatter.
        self.play(FadeIn(dots[1]),run_time=.6)
        self.at("If mutations arise")
        # Magnified clone inset replaces the centre of the carried culture rack.
        clone=VGroup(*[cell(-5.15+(i%3)*.56,.22-(i//3)*.24,GREEN,.35,.2) for i in range(9)])
        # Fits between flask rows 2 and 4 so no flask pokes out from behind it.
        inset=RoundedRectangle(width=2.6,height=1.42,corner_radius=.15,
                               fill_color=BG,fill_opacity=1,stroke_color=GREEN).move_to([-4.55,.2,0])
        inset_name=label("early clone",-4.55,.56,26,GREEN)
        self.play(FadeIn(inset),FadeIn(inset_name),FadeIn(clone[0]),run_time=.4)
        self.at("an early change",lead=.6)
        j=COUNTS.index(max(COUNTS))
        early=Dot(fs[1][j].get_center()+DOWN*.15,radius=.045,color=GREEN)
        self.add(early)
        self.play(LaggedStart(*[FadeIn(c) for c in clone[1:]],lag_ratio=.1),run_time=1.3)
        self.at("a jackpot",lead=.65)
        self.play(FadeIn(dots[0][-1]),FadeIn(label(f"jackpot: {max(COUNTS)}",4.15,1.55,28,GOLD)),run_time=.65)
        self.at("A late change",lead=.45)
        self.play(FadeOut(inset),FadeOut(inset_name),FadeOut(clone),FadeIn(VGroup(*dots[0][5:-1])),run_time=.55)
        self.add(*[Dot(fs[1][i].get_center()+DOWN*.15,radius=.045,color=GREEN)
                   for i,n in enumerate(COUNTS) if 0<n<max(COUNTS)])
        self.at("while many tubes",lead=.35)
        self.play(FadeIn(VGroup(*dots[0][:5])),run_time=.5)
        self.finish()


class S06Stats(SpokenScene):
    def construct(self):
        axes,dots,note,p1,p2=charts()
        self.add(world(),left_results(),axes,dots,note)
        self.at("Check the pattern",lead=0)
        formulas=VGroup(equation([xbar(),"= (1/n) Σ",xi()]),
                         equation([T("s",28,GOLD),"= √[ Σ (",xi(),"−",xbar(),")² / (n − 1) ]"]))
        formulas[0].move_to([1.75,2.98,0])
        formulas[1].move_to([1.75,2.47,0])
        self.at("formula sheet",lead=.7)
        self.play(FadeIn(formulas),run_time=.55)
        mean=float(np.mean(COUNTS));mx=p1.pt(mean,0)[0]
        # The line ends at the spread bracket rather than protruding through it.
        meanline=DashedLine([mx,-2.30,0],[mx,1.77,0],color=TEAL,stroke_width=2.5)
        self.at("Both sets share",lead=.65)
        self.play(Create(meanline),run_time=.6)
        meanlabel=equation([xbar(27),f"= {mean:.1f} colonies"],27).move_to([1.1,1.28,0])
        leader=Line([mx+.07,1.28,0],meanlabel.get_left()+LEFT*.10,color=TEAL,stroke_width=2)
        self.at("sample mean",lead=.5)
        self.play(FadeIn(meanlabel),Create(leader),run_time=.5)
        self.at("Yet the sample",lead=.3)
        brackets,stats=VGroup(),VGroup()
        for data,p,col,y,lx in ((COUNTS,p1,GOLD,.02,3.12),(SAMPLES,p2,TEAL,-2.31,1.15)):
            sd=float(np.std(data,ddof=1));m=float(np.mean(data))
            a,b=p.pt(m,0),p.pt(m+sd,0);a[1]=b[1]=y
            bracket=VGroup(Line(a,b,color=col,stroke_width=4),
                           Line(a+UP*.10,a+DOWN*.10,color=col),Line(b+UP*.10,b+DOWN*.10,color=col))
            text=label(f"s = {sd:.1f} colonies",lx,y+.02,27,col)
            lead=Line(b+RIGHT*.10,text.get_left()+LEFT*.10,color=col,stroke_width=2)
            brackets.add(bracket);stats.add(VGroup(text,lead))
        self.play(Create(brackets),run_time=.65)
        self.at("standard deviation",lead=.4)
        self.play(FadeIn(stats),run_time=.55)
        self.at("That huge scatter")
        self.play(Indicate(brackets[0],color=GOLD,scale_factor=1.05),run_time=.7)
        self.finish()


class S07Replica(SpokenScene):
    def construct(self):
        master,a,b,names=replica_frame()
        self.add(world(),master,names[0],label("Replica plating",1.75,2.75,34))
        self.at("Replica plating",lead=0)
        # Empty virus plates wait in the panel while the method is named.
        self.play(FadeIn(a),FadeIn(b),FadeIn(VGroup(*names[1:])),run_time=.45)
        self.at("Esther and Joshua",lead=.5)
        credit=label("Lederberg & Lederberg, 1952",1.75,2.1,26)
        self.play(FadeIn(credit),run_time=.4)
        stamp=Circle(radius=1.1,color=GOLD,fill_color=GOLD,fill_opacity=.18).move_to([-4.55,1.5,0])
        velvet=label("Velvet",-4.55,3.0,28,GOLD)
        self.at("pressed sterile velvet",lead=.65)
        self.play(FadeIn(stamp),FadeIn(velvet),run_time=.4)
        self.play(stamp.animate.move_to(master.get_center()),run_time=.7)
        self.at("stamping matching prints",lead=.6)
        self.play(stamp.animate.move_to(a.get_center()),run_time=.65)
        self.play(a[1].animate.set_opacity(1),run_time=.2)
        self.play(stamp.animate.move_to(b.get_center()),run_time=.65)
        self.play(b[1].animate.set_opacity(1),FadeOut(stamp),FadeOut(velvet),run_time=.3)
        self.at("Resistant colonies grew",lead=.6)
        ra,rb=resistant_spots(-.3,.15),resistant_spots(4.1,.15)
        self.play(FadeOut(a[1]),FadeOut(b[1]),FadeIn(ra),FadeIn(rb),run_time=.6)
        self.at("cells from those spots",lead=.45)
        rm=resistant_spots(-4.55,.15)
        traces=VGroup(*[DashedLine([-4.55+x,.15+y,0],[-.3+x,.15+y,0],color=GREEN,stroke_width=2)
                        for x,y in REPLICA_COORDS])
        self.play(FadeIn(rm),Create(traces),run_time=.65)
        # The explicit re-test, distinct from tracing the matching prints.
        fresh=VGroup(Circle(radius=.42,color=BLUE).move_to([1.75,-2.35,0]),
                     Dot([1.63,-2.25,0],radius=.07,color=GREEN),
                     Dot([1.9,-2.48,0],radius=.07,color=GREEN))
        self.at("proved resistant",lead=.6)
        start=np.array([-4.55+REPLICA_COORDS[1][0],.15+REPLICA_COORDS[1][1],0])
        retest=TipableVMobject(color=GREEN,stroke_width=3).set_points_as_corners([
            start,[-2.40,-1.0,0],[-2.40,-2.35,0],[1.25,-2.35,0]])
        retest.add_tip(tip_length=.16)
        self.play(FadeIn(fresh),Create(retest),
                  FadeIn(label("Fresh virus plate",1.75,-3.0,26,BLUE)),run_time=.6)
        self.at("The mutants already",lead=.5)
        self.play(FadeIn(label("Already there",3.5,-2.35,28,GREEN)),run_time=.5)
        self.finish()


class S08IdeaMid(SpokenScene):
    def construct(self):
        self.add(world())
        m,a,b,_=replica_frame()
        dock=VGroup(m,a,b,resistant_spots(-4.55,.15),
                    resistant_spots(-.3,.15),resistant_spots(4.1,.15)).scale(.26).move_to([-4.55,1.9,0])
        self.add(dock,label("Already there",-4.55,.7,28,GREEN))
        sieve,before,after=selection(3.75,-.4)
        mutation=VGroup(cell(-.9,1.1,WHITE,.8,.4),
                        cell(-1.6,-1.15,WHITE,.65,.34),cell(-.2,-1.15,GREEN,.65,.34),
                        arrow([-.9,.8,0],[-1.6,-.85,0],WHITE),arrow([-.9,.8,0],[-.2,-.85,0],GREEN))
        self.add(mutation)
        self.at("Here is the guiding",lead=0)
        self.at("Random mutations",lead=.5)
        self.play(FadeIn(label("1. Random mutation",-.2,2.65,30,GOLD)),
                  FadeIn(label("supplies variation",-.2,2.08,28,GOLD)),run_time=.5)
        self.at("before selection acts",lead=.5)
        self.play(Create(arrow([.35,-.3,0],[1.7,-.3,0],TEXT)),FadeIn(before),Create(sieve),run_time=.6)
        self.at("Selection does not",lead=.6)
        self.play(FadeIn(label("2. Selection",4.25,2.65,30,BLUE)),
                  FadeIn(label("sorts it",4.25,2.08,28,BLUE)),run_time=.45)
        self.at("it sorts the variation",lead=1.4)
        self.play(Transform(before[1],after[0]),Transform(before[4],after[1]),run_time=.85)
        self.finish()


class S09NondisjunctionMi(SpokenScene):
    def construct(self):
        source=diploid();d=division(-.25,True)
        zoom=Ellipse(width=6.7,height=4.7,color=WHITE,stroke_width=2).move_to([1.75,0,0])
        pair=VGroup(chrom(1.2,.1,WHITE,2.9),chrom(2.3,.1,WHITE,2.9))
        poles=VGroup(Dot([-.95,.1,0],radius=.08,color=WHITE),Dot([4.45,.1,0],radius=.08,color=WHITE))
        spindle=always_redraw(lambda: VGroup(*[
            Line(pole.get_center(),c.get_center()+dy*UP,color=WHITE,stroke_width=3,stroke_opacity=.55)
            for pole,c in zip(poles,pair) for dy in (-.09,.09)]))
        # The error: the pair does not part, and both homologs are tied to one pole.
        # The second homolog's fibers arch over and under the first and end at its own centromere.
        tied=always_redraw(lambda: VGroup(*[
            ArcBetweenPoints(poles[0].get_center(),pair[k].get_center()+.09*sg*UP,angle=-sg*bend,color=WHITE,stroke_width=3).set_stroke(opacity=.55)
            for k,bend in ((0,.02),(1,1.5)) for sg in (-1,1)]))
        self.add(world(),source,zoom,poles,spindle,pair)
        self.at("New variation",lead=0)
        self.play(pair.animate.shift(LEFT*.23),run_time=4.1,rate_func=there_and_back)
        self.at("In nondisjunction",lead=.6)
        banner=label("Nondisjunction",1.75,2.95,30)
        self.play(FadeIn(banner),run_time=.4)
        self.at("fail to separate",lead=.5)
        spindle.clear_updaters();tied.suspend_updating()
        self.play(FadeOut(spindle),FadeIn(tied),run_time=.4)
        tied.resume_updating()
        self.play(pair[0].animate.move_to([-.15,.1,0]),pair[1].animate.move_to([.95,.1,0]),run_time=1.6)
        self.at("If a homologous pair",lead=.8)
        tied.clear_updaters()
        self.play(FadeOut(zoom),FadeOut(poles),FadeOut(tied),FadeOut(banner),
                  FadeIn(d[0]),FadeIn(d[1]),run_time=.45)
        self.play(ReplacementTransform(pair,d[2]),run_time=1.1)
        self.at("every gamete",lead=.65)
        self.play(Create(d[3]),FadeIn(VGroup(*[g[0] for g in d[4]])),run_time=.6)
        self.play(FadeIn(VGroup(*[g[1] for g in d[4]])),FadeIn(d[5]),run_time=.45)
        self.at("Two receive",lead=.55)
        self.play(FadeIn(VGroup(d[4][0][2],d[4][1][2])),run_time=.5)
        self.at("and two miss",lead=.4)
        self.play(FadeIn(VGroup(d[4][2][2],d[4][3][2])),run_time=.4)
        self.finish()


class S10MiiStruct(SpokenScene):
    def construct(self):
        mi=division(-.25,True);mii=division(4.05,False)
        w=world()
        source=diploid()
        self.add(w,source,*mi)
        self.at("When sister chromatids",lead=0)
        self.play(FadeIn(mii[0]),FadeIn(mii[1]),FadeIn(mii[2]),run_time=.6)
        # One replicated chromosome supplies both chromatids to one gamete.
        stuck=mii[2][1]
        self.at("fail to separate",lead=.35)
        self.play(stuck.animate.move_to([4.05+.47,-1.15,0]),run_time=.75)
        self.at("two gametes are abnormal",lead=.5)
        self.play(FadeOut(stuck),Create(mii[3]),FadeIn(VGroup(*mii[4][2:])),run_time=.6)
        self.at("Two stay normal",lead=.5)
        self.play(FadeIn(VGroup(*mii[4][:2])),FadeIn(mii[5]),run_time=.55)
        self.at("Extra or missing",lead=.5)
        dosage=VGroup(T("Aneuploidy:",28,ORANGE),T("dosage shift",28,ORANGE)).arrange(DOWN,buff=.12).move_to([-4.55,-1.15,0])
        self.play(FadeOut(source[4]),FadeIn(dosage),run_time=.5)
        self.at("across many genes")
        self.play(Indicate(mii[4][2],color=ORANGE,scale_factor=1.06),
                  Indicate(mii[4][3],color=RED,scale_factor=1.06),run_time=.65)
        self.at("often causing developmental")
        development=label("Often disrupts\ndevelopment",-4.55,-2.05,26)
        self.play(FadeIn(development),run_time=.5)
        self.at("Broken chromosomes",lead=.75)
        self.play(FadeOut(dosage),FadeOut(mi[5]),FadeOut(mii[5]),FadeOut(development),run_time=.3)
        compact_mi=division(-.25,True,compact=True)
        compact_mii=division(4.05,False,compact=True)
        self.play(*[Transform(mi[i],compact_mi[i]) for i in range(5)],
                  *[Transform(mii[i],compact_mii[i]) for i in range(5)],run_time=.6)
        card=RoundedRectangle(width=8.4,height=1.95,corner_radius=.12,stroke_color="#445364",
                              fill_color=BG,fill_opacity=.7).move_to([1.75,-2.12,0])
        self.play(FadeIn(card),run_time=.25)
        tiles=[bars(x,-1.93,k) for x,k in zip((-1.32,.73,2.78,4.73),
                 ("deletion","duplication","inversion","translocation"))]
        for before,after,name in tiles:
            self.play(FadeIn(before),run_time=.12)
            self.play(TransformFromCopy(before,after),FadeIn(name),run_time=.35)
        self.finish()


class S11HgtRoutes(SpokenScene):
    def construct(self):
        self.add(world(),cell(-4.55,.5,w=2.5,h=1.3),label("Bacteria",-4.55,2.35,32))
        self.at("Bacteria also gain",lead=0)
        self.add(label("Sideways variation",1.75,2.75,34))
        tiles=VGroup(*[RoundedRectangle(width=3.8,height=2.35,corner_radius=.15,
                         stroke_color="#445364",stroke_width=1.5).move_to([x,y,0])
                        for x,y in ((-.4,1.05),(3.95,1.05),(-.4,-1.65),(3.95,-1.65))])
        one=VGroup(cell(-.1,1.13,w=1.6,h=.85),ribbon(-1.55,1.13,width=.65))
        two=VGroup(cell(4.15,.85,w=1.6,h=.75),carried_phage(3.6,1.65,.8))
        three=VGroup(cell(-1.25,-1.45,w=1.15,h=.68),cell(.45,-1.45,w=1.15,h=.68),
                     Line([-.675,-1.45,0],[-.125,-1.45,0],color=GOLD,stroke_width=5),
                     Circle(radius=.13,color=GOLD,stroke_width=4).move_to([-1.25,-1.45,0]))
        four=VGroup(cell(3.95,-1.55,w=2.8,h=1.0),
                     Ellipse(width=1.8,height=.60,color=WHITE,stroke_width=2).move_to([3.95,-1.55,0]),
                     Line([3.30,-1.33,0],[3.65,-1.27,0],color=ORANGE,stroke_width=7))
        names=VGroup(*[label(n,x,y,28,c) for n,x,y,c in (
            ("Transformation",-.4,.15,TEAL),("Transduction",3.95,.15,BLUE),
            ("Conjugation",-.4,-2.52,GOLD),("Transposition",3.95,-2.52,ORANGE))])
        # Preview diagrams, then brighten one route at a time as it is named.
        targets=[g.copy() for g in (one,two,three,four)]
        previews=VGroup(one,two,three,four).set_opacity(.22)
        self.add(tiles,previews)
        self.at("In transformation",lead=.8)
        self.play(Transform(one,targets[0]),FadeIn(names[0]),run_time=.4)
        self.at("cells take up",lead=.6)
        self.play(one[1].animate.move_to(one[0].get_center()),run_time=.8)
        self.at("In transduction",lead=.75)
        self.play(Transform(two,targets[1]),FadeIn(names[1]),run_time=.5)
        self.at("its protein coat",lead=0)
        self.play(two[1][1].animate.move_to(two[0].get_center()),run_time=.8)
        self.at("In conjugation",lead=.65)
        self.play(Transform(three,targets[2]),FadeIn(names[2]),run_time=.5)
        self.at("and pass DNA",lead=.4)
        self.play(three[3].animate.move_to(three[1].get_center()),run_time=.75)
        self.at("Inside a genome",lead=.8)
        self.play(Transform(four,targets[3]),FadeIn(names[3]),run_time=.5)
        sites=VGroup(label("Site 1",3.05,-.78,26),label("Site 2",4.85,-.78,26),
                     Line([3.3,-.97,0],[3.45,-1.27,0],color=TEXT,stroke_width=2),
                     Line([4.6,-.97,0],[4.45,-1.30,0],color=TEXT,stroke_width=2))
        self.play(FadeIn(sites),run_time=.3)
        self.at("transposition jumps",lead=.7)
        self.play(four[2].animate.move_to([4.42,-1.30,0]),run_time=.75,path_arc=-PI/2)
        self.finish()


class S12FilterViral(SpokenScene):
    def construct(self):
        self.add(world())
        title=label("Cell-blocking filter",-4.55,2.65,27,RED)
        filt=DashedLine([-4.5,1.9,0],[-4.5,-2.4,0],color=RED,stroke_width=3)
        donor=VGroup(cell(-5.85,1.3,GOLD,.7,.4),cell(-5.05,1.3,GOLD,.7,.4))
        self.add(title,filt,donor)
        self.at("Two lab checks",lead=0)
        big_filter=DashedLine([.9,2.1,0],[.9,-2.25,0],color=RED,stroke_width=3)
        filter_name=label("Filter",.9,2.65,30,RED)
        cells=VGroup(cell(-.9,1.4,GOLD,1.35,.75),cell(2.05,1.4,WHITE,1.35,.75))
        dna=ribbon(-.9,-.15,width=.9)
        carrier=carried_phage(-.9,-1.65,1.0)
        self.add(big_filter,filter_name,cells,dna.copy().set_opacity(.22),carrier.copy().set_opacity(.22))
        # Keep previews in the same route rows until their demonstrations begin.
        previews=VGroup(*self.mobjects[-2:])
        statuses=VGroup(label("Conjugation\nblocked",4.25,1.4,28,RED),
                         label("Transformation\nblocked",4.25,-.15,28,RED),
                         label("Transduction\npasses",4.25,-1.8,28,BLUE))
        self.at("A cell",lead=.65)
        self.play(donor.animate.shift(RIGHT*.1),cells[0].animate.shift(RIGHT*.65),run_time=.65)
        self.at("stops conjugation",lead=.4)
        self.play(FadeIn(statuses[0]),run_time=.4)
        cut=scissors_icon(2.0,-.15,.9)
        enzyme_name=label("DNase",2.1,-.88,26,RED)
        small_dna=ribbon(-5.65,-.25,width=.8)
        small_cut=scissors_icon(-3.75,-.25,.7)
        self.at("and the enzyme",lead=.4)
        self.play(FadeOut(previews[0]),FadeIn(dna),FadeIn(cut),FadeIn(enzyme_name),
                  FadeIn(small_dna),FadeIn(small_cut),FadeIn(label("DNase",-3.6,-.88,26,RED)),run_time=.4)
        self.play(dna.animate.move_to([1.9,-.15,0]),small_dna.animate.move_to([-3.88,-.25,0]),run_time=.6)
        self.at("destroys exposed",lead=.45)
        pieces=VGroup(ribbon(1.65,.14,width=.35),ribbon(2.35,-.45,width=.35))
        small_pieces=VGroup(ribbon(-4.1,.04,width=.27),ribbon(-3.5,-.50,width=.27))
        self.play(ReplacementTransform(dna,pieces),ReplacementTransform(small_dna,small_pieces),
                  FadeIn(statuses[1]),run_time=.5)
        small_carrier=carried_phage(-5.65,-1.75,.7)
        self.at("Only virus",lead=.7)
        self.play(FadeOut(previews[1]),FadeIn(carrier),FadeIn(small_carrier),run_time=.35)
        self.play(carrier.animate.shift(RIGHT*2.95),small_carrier.animate.shift(RIGHT*2.12),run_time=1.0)
        self.play(FadeIn(statuses[2]),run_time=.35)
        # Clear all test labels and rows together before the large viral diagram.
        right_test=VGroup(big_filter,filter_name,cells,cut,enzyme_name,pieces,carrier,statuses)
        host=cell(1.75,.35,w=3.5,h=1.7)
        a=carried_phage(.1,1.95,1.4)
        b=carried_phage(3.4,1.95,1.4,GOLD)
        # Genome blocks are deliberately inset within the phage head.
        a[1].become(Rectangle(width=.22,height=.14,stroke_width=0,fill_color=BLUE,fill_opacity=1).move_to([.1,2.188,0]))
        b[1].become(Rectangle(width=.22,height=.14,stroke_width=0,fill_color=GOLD,fill_opacity=1).move_to([3.4,2.188,0]))
        self.at("When two related",lead=.85)
        self.play(FadeOut(right_test),run_time=.3)
        self.play(FadeIn(host),FadeIn(a),FadeIn(b),
                  FadeIn(label("Strain A",.1,2.95,28,BLUE)),FadeIn(label("Strain B",3.4,2.95,28,GOLD)),run_time=.5)
        self.at("infect one cell",lead=.4)
        self.play(a[1].animate.move_to([1.3,.35,0]),b[1].animate.move_to([2.2,.35,0]),run_time=.7)
        offspring=VGroup(phage(1.75,-2.05,1.1).set_color(PURPLE),
                         Rectangle(width=.13,height=.12,stroke_width=0,fill_color=BLUE,fill_opacity=1).move_to([1.67,-1.863,0]),
                         Rectangle(width=.13,height=.12,stroke_width=0,fill_color=GOLD,fill_opacity=1).move_to([1.83,-1.863,0]))
        self.at("viral recombination",lead=.6)
        down=Arrow([1.75,-.64,0],[1.75,-1.50,0],buff=0,color=PURPLE,stroke_width=4,tip_length=.18,
                   max_tip_length_to_length_ratio=.3)
        self.play(FadeIn(offspring),Create(down),run_time=.65)
        self.play(FadeIn(label("Viral recombination",1.75,-3.0,30,PURPLE)),run_time=.4)
        self.finish()


class S13Close(SpokenScene):
    def construct(self):
        self.add(world())
        # Carry the already-taught selection picture throughout the recap.
        # It stays unsorted until the narrator reaches natural selection.
        sieve,before,after=selection(2.9,-.8)
        self.add(sieve,before,
                 Circle(radius=1.25,color=WHITE,stroke_width=2).move_to([-4.55,.2,0]),
                 colonies(max(COUNTS),-4.55,.2,radius=1.1))
        icons=VGroup(
            VGroup(Dot([-1.4,1.75,0],radius=.2,color=GOLD)),
            VGroup(chrom(.35,1.75,ORANGE,.85),chrom(.8,1.75,ORANGE,.85)),
            VGroup(ribbon(2.05,1.75,TEAL,.5),phage(2.7,1.75,.5),Circle(radius=.13,color=GOLD).move_to([3.1,1.75,0])),
            VGroup(Ellipse(width=.6,height=.4,color=WHITE).move_to([4.05,1.75,0]),
                   Line([4.05,1.96,0],[4.3,1.9,0],color=ORANGE,stroke_width=5)),
            VGroup(phage(5.45,1.75,.6).set_color(PURPLE)))
        self.add(icons[0],label("Variation sources",-4.55,2.55,30))
        self.at("Mutation chromosome",lead=0)
        self.play(FadeIn(icons[1]),run_time=.6)
        self.at("sideways transfer",lead=.5)
        self.play(FadeIn(icons[2]),run_time=.5)
        self.at("transposition",lead=.4)
        self.play(FadeIn(icons[3]),run_time=.35)
        self.at("and viral mixing",lead=.4)
        self.play(FadeIn(icons[4]),run_time=.35)
        self.at("evolutionarily conserved",lead=.55)
        self.play(FadeIn(label("Evolutionarily conserved",1.75,2.85,32,PURPLE)),run_time=.5)
        self.at("These processes supply",lead=.7)
        feeds=VGroup(*[Arrow(g.get_bottom()+DOWN*.1,[.0+i*.5,.65,0],buff=0,
                             color=GOLD,stroke_width=2,tip_length=.15,
                             max_tip_length_to_length_ratio=.9) for i,g in enumerate(icons)])
        self.play(Create(feeds),run_time=.65)
        takeaway=VGroup(T("Mutation supplies variation at random;",28),
                        T("selection sorts it.",28)).arrange(DOWN,buff=.12).move_to([1.75,-2.70,0])
        self.play(FadeIn(takeaway),run_time=.5)
        self.at("natural selection sorts",lead=.65)
        self.play(Transform(before[1],after[0]),Transform(before[4],after[1]),run_time=.7)
        self.finish()


class S14End(EndCard):
    LINE=TAKEAWAY
