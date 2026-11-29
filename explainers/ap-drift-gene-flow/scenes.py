"""A Sample, Not a Copy — chapter 1.

Colours follow CHAPTERS.md. Plot.pt and the fly cartoon reuse the chi-square
film's affine plotting helper and schematic model. All samples use binomial
draws with replacement; trajectories are neutral Wright–Fisher steps. Buri's
interior histogram is explicitly schematic (computed neutral shape); only the
reported 30/28 endpoint counts are presented as observations.
"""
from math import comb
from bp_style import *

PURPLE = "#B68CFF"
ORANGE = "#F29E4C"
WHITE = TEXT
LX = -4.65


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def heading(s):
    return label(s, 2.05, 3.18, 32)


class Plot:
    """Reference film's explicit affine data-to-scene transform."""
    def __init__(self, box, xr, yr, xticks=(), yticks=()):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr
        self.parts = VGroup(
            Line(self.pt(xr[0], yr[0]), self.pt(xr[1], yr[0]), color=GREY, stroke_width=2),
            Line(self.pt(xr[0], yr[0]), self.pt(xr[0], yr[1]), color=GREY, stroke_width=2))
        for v, s in xticks:
            p = self.pt(v, yr[0])
            self.parts.add(Line(p, p+DOWN*.09, color=TEXT), T(s, 24).next_to(p, DOWN, buff=.12))
        for v, s in yticks:
            p = self.pt(xr[0], v)
            self.parts.add(Line(p, p+LEFT*.09, color=TEXT), T(s, 24).next_to(p, LEFT, buff=.13))

    def pt(self, x, y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0), 0.])


def bead_field(n=1000, gold=.5, rare=0, center=(LX, .1), width=2.65, height=4.05):
    """Three compound paths, retaining every one of the 1,000 visible beads."""
    cols = 25 if n == 1000 else 5
    rows = int(np.ceil(n/cols))
    ids = np.arange(n)
    np.random.default_rng(12).shuffle(ids)
    ng, nr = round(n*gold), round(n*rare)
    fields = [VMobject(fill_color=c, fill_opacity=.95, stroke_width=0) for c in (GOLD, BLUE, PURPLE)]
    radius = min(width/cols, height/rows)*.33
    for j, k in enumerate(ids):
        c = 0 if j < ng else (2 if j >= n-nr else 1)
        x = center[0] + ((k % cols+.5)/cols-.5)*width
        y = center[1] + ((k//cols+.5)/rows-.5)*height
        d = Circle(radius=radius, num_components=4).move_to([x, y, 0])
        fields[c].append_vectorized_mobject(d)
    return VGroup(*[p for p in fields if p.has_points()])


class Jar:
    def __init__(self, rare=0, moving=True, title=True):
        self.outline = VMobject(color=TEXT, stroke_width=3).set_points_as_corners([
            [LX-1.38, 2.55, 0], [LX-1.38, 2.22, 0], [LX-1.62, 1.96, 0],
            [LX-1.62, -2.16, 0], [LX-1.43, -2.39, 0], [LX+1.43, -2.39, 0],
            [LX+1.62, -2.16, 0], [LX+1.62, 1.96, 0], [LX+1.38, 2.22, 0], [LX+1.38, 2.55, 0]])
        self.rim = Ellipse(width=2.76, height=.21, color=TEXT).move_to([LX, 2.55, 0])
        self.beads = bead_field(rare=rare, gold=.475 if rare else .5)
        if moving:
            self.beads.clock = 0
            def drift(m, dt):
                old = .035*np.sin(m.clock*.7)
                m.clock += dt
                m.shift(UP*(.035*np.sin(m.clock*.7)-old))
            self.beads.add_updater(drift)
        self.title = label("gene pool", LX, 3.12, 32)
        self.tag = label("schematic", LX, -2.83, 24)
        self.all = VGroup(self.outline, self.rim, self.beads, self.tag)
        if title:
            self.all.add(self.title)


def frequency(p=.5):
    x0, x1, y = -1.7, 5.95, -.1
    base = VGroup(Line([x0,y,0], [x1,y,0], color=TEXT, stroke_width=3))
    for q in (0, .5, 1):
        x = x0+(x1-x0)*q
        base.add(Line([x,y-.12,0],[x,y+.12,0],color=TEXT), label(f"{q:.2f}",x,y-.48,26))
    base.add(label("allele frequency, p", 2.1, -1.15, 30))
    x = x0+(x1-x0)*p
    marker = VGroup(Triangle(color=GOLD, fill_opacity=1).scale(.2).rotate(PI).move_to([x,.42,0]),
                    label(f"p = {p:.2f}", x, 1.05, 38, GOLD, True))
    return base, marker


def cup(x=2.1, y=-.35, n=16, gold=.625):
    shell = VMobject(color=TEXT, stroke_width=3).set_points_as_corners([
        [x-1.55,y+1.25,0],[x-1.35,y-1.15,0],[x+1.35,y-1.15,0],[x+1.55,y+1.25,0]])
    rim = Ellipse(width=3.1,height=.22,color=TEXT).move_to([x,y+1.25,0])
    beads = bead_field(n,gold,center=(x,y-.12),width=2.35,height=1.5)
    return VGroup(shell,rim,beads)


def scoop():
    return VGroup(Arc(radius=.52,start_angle=PI,angle=PI,color=TEXT,stroke_width=4),
                  Line([.5,0,0],[1.5,.5,0],color=TEXT,stroke_width=5)).move_to([LX,.55,0])


def sample_values(copies, seed):
    return np.random.default_rng(seed).binomial(copies,.5,10)/copies


def sampling_row(y, copies, seed):
    x0,x1=-1.45,5.95
    axis=VGroup(Line([x0,y,0],[x1,y,0],color=GREY,stroke_width=3))
    for q in (0,.5,1):
        x=x0+(x1-x0)*q
        axis.add(label(f"{q:.1f}",x,y-.34,24))
    dots=VGroup(*[Dot([x0+(x1-x0)*p,y+.13+(i%3)*.16,0],radius=.085,color=WHITE)
                  for i,p in enumerate(sample_values(copies,seed))])
    pin=Triangle(color=TEAL,fill_opacity=1).scale(.12).move_to([(x0+x1)/2,y-.02,0])
    title=label("8 breeders · 16 copies" if copies==16 else "500 breeders · 1,000 copies",2.2,y+1.02,30)
    return VGroup(axis,title),dots,pin


def generation_plots():
    ps=[]
    for y0,y1,title in ((.85,2.35,"8 breeders · 16 copies"),(-1.95,-.45,"500 breeders · 1,000 copies")):
        p=Plot((-.95,5.95,y0,y1),(0,50),(0,1),xticks=[(0,"0"),(50,"50")],yticks=[(0,"0"),(.5,"0.5"),(1,"1")])
        p.parts.add(label(title,2.45,y1+.4,28),
                    DashedLine(p.pt(0,.5),p.pt(50,.5),color=TEAL,stroke_opacity=.45),
                    Dot(p.pt(0,.5),color=GOLD,radius=.09))
        ps.append(p)
    axes=VGroup(*[p.parts for p in ps],label("generations",2.45,-2.63,26),label("p",-1.95,2.72,26,GOLD))
    return ps,axes


def predict_frame(moving=False):
    j=Jar(moving=moving)
    ps,axes=generation_plots()
    ghosts=VGroup(*[label("?",3.0,(p.y0+p.y1)/2+.36,40) for p in ps])
    question=label("Which size is likelier to lose gold?",2.4,-3.35,31)
    return j,ps,axes,ghosts,question


def trajectories(copies,seed):
    rng=np.random.default_rng(seed)
    a=np.full((10,51),.5)
    for t in range(1,51):
        a[:,t]=rng.binomial(copies,a[:,t-1])/copies
    return a


def trajectory_paths(p,a,edges=False):
    g=VGroup()
    for row in a:
        path=VMobject(color=WHITE,stroke_width=2.2,stroke_opacity=.8)
        path.set_points_as_corners([p.pt(t,v) for t,v in enumerate(row)])
        g.add(path)
        if edges and row[-1] in (0,1):
            t=int(np.flatnonzero(row==row[-1])[0])
            color=GOLD if row[-1] else BLUE
            end=Line(p.pt(t,row[-1]),p.pt(50,row[-1]),color=color,stroke_width=4)
            g.add(end,Dot(p.pt(t,row[-1]),radius=.055,color=GOLD if row[-1] else RED))
    return g


def fly():
    return VGroup(Ellipse(width=.15,height=.09,color=TEXT,fill_opacity=.5).shift(LEFT*.065+UP*.06),
                  Ellipse(width=.15,height=.09,color=TEXT,fill_opacity=.5).shift(RIGHT*.065+UP*.06),
                  Dot(radius=.055,color=TEXT),Line([0,-.09,0],[0,.1,0],color=TEXT,stroke_width=1.4))


def lizard():
    """White organism cartoon; four legs, head and a long tail."""
    g=VGroup(Ellipse(width=.43,height=.14,color=TEXT,fill_color=TEXT,fill_opacity=.15),
             Circle(.08,color=TEXT).shift(RIGHT*.28),
             Line([-.21,0,0],[-.55,.13,0],color=TEXT))
    for x in (-.13,.13):
        for sign in (-1,1):
            g.add(Line([x,0,0],[x-.08,sign*.23,0],color=TEXT,stroke_width=2))
    return g


def vials():
    g=VGroup()
    for k in range(15):
        x=LX-1.12+(k%3)*1.12;y=2.1-(k//3)*.87
        tube=RoundedRectangle(width=.7,height=.68,corner_radius=.12,color=TEXT,stroke_width=1.5).move_to([x,y,0])
        organism=fly().scale(1.15).move_to([x,y,0])
        organism.clock=k*.31
        def wings(m,dt):
            m.clock+=dt
            opacity=.3+.2*np.sin(m.clock*2.4)
            m[0].set_fill(opacity=opacity)
            m[1].set_fill(opacity=opacity)
        organism.add_updater(wings)
        g.add(VGroup(tube,organism))
    return VGroup(g,label("107 fly lines",LX,3.13,30),label("16 flies per line",LX,-2.6,28),
                  label("8 males · 8 females",LX,-3.08,24),label("schematic",LX,-3.5,22))


def neutral_distribution(t,copies=32):
    transition=np.array([[comb(copies,k)*(j/copies)**k*(1-j/copies)**(copies-k)
                          for k in range(copies+1)] for j in range(copies+1)])
    d=np.zeros(copies+1);d[copies//2]=1
    for _ in range(t):d=d@transition
    return d


def buri_bars(p,t,observed=False):
    d=neutral_distribution(t)*107
    if observed:
        # Interior shape is a computed schematic, not reconstructed field data.
        d[1:-1]*=49/d[1:-1].sum();d[0]=30;d[-1]=28
    g=VGroup()
    for k,count in enumerate(d):
        if count<.02:continue
        h=(p.y1-p.y0)*count/p.yr[1]
        color=BLUE if observed and k==0 else GOLD if observed and k==32 else WHITE
        g.add(Rectangle(width=.21,height=max(.004,h),stroke_width=0,fill_color=color,fill_opacity=.9)
              .move_to([p.pt(k/32,0)[0],p.y0+h/2,0]))
    return g


def buri_world(t=0,observed=False):
    ymax=35 if t else 107
    p=Plot((-.95,5.95,-1.9,2.45),(0,1),(0,ymax),xticks=[(0,"0"),(.5,"0.50"),(1,"1.0")],yticks=[(0,"0"),(ymax,str(ymax))])
    axes=VGroup(p.parts,label("lines",-1.65,2.87,24),label("allele frequency, p",2.5,-2.61,28))
    bars=buri_bars(p,t,observed)
    pin=Triangle(color=TEAL,fill_opacity=1).scale(.13).rotate(PI).move_to(p.pt(.5,0)+UP*.2)
    gen=label(f"generation {t}",2.5,3.2,30)
    citation=label("Buri · Evolution · 1956",2.45,-3.48,24)
    return p,axes,bars,pin,gen,citation


class S00Title(TitleCard):
    TITLE="A Sample, Not a Copy"
    LESSON="Genetic Drift, Gene Flow and Diversity"
    def construct(self):
        j=Jar(title=False);axis,marker=frequency()
        self.add(j.all,axis)
        title=label(self.TITLE,1.9,2.6,42)
        lesson=label(self.LESSON,1.9,1.65,24)
        self.play(FadeIn(title),FadeIn(lesson),run_time=.4)
        self.wait(.8)
        self.play(FadeOut(title),FadeOut(lesson),FadeIn(marker),run_time=.4)
        self.wait(.4)


class S01Question(SpokenScene):
    def construct(self):
        j=Jar();axis,marker=frequency()
        self.add(j.all,axis,marker)
        self.at("half gold")
        key=VGroup(label("allele A",-.25,2.48,30,GOLD),label("allele a",4.3,2.48,30,BLUE))
        self.play(FadeIn(key),run_time=.4)
        self.at("can the mix still change")
        q=label("No allele better.\nCan p change?",2.1,-2.62,40)
        self.play(FadeIn(q),run_time=.45)
        self.finish()


class S02Genepool(SpokenScene):
    def construct(self):
        j=Jar(title=False);axis,marker=frequency()
        q=label("No allele better.\nCan p change?",2.1,-2.62,40)
        self.add(j.all,axis,marker,q)
        self.at("Every breeding group")
        self.play(Indicate(j.rim,color=WHITE,scale_factor=1.04),run_time=.6)
        self.play(ReplacementTransform(q,label("Can p change?",4.6,2.35,25)),run_time=.4)
        self.at("one gene pool")
        self.play(FadeIn(j.title),run_time=.4)
        self.at("Shifting allele frequencies")
        _,new=frequency(.59)
        self.play(Transform(marker,new),run_time=.9)
        self.at("evolution")
        evolution=heading("evolution: p changes")
        self.play(FadeIn(evolution),run_time=.45)
        self.at("Random mutations")
        purple=Dot([LX,3.0,0],radius=.12,color=PURPLE)
        self.add(purple)
        self.play(purple.animate.move_to([LX,1.6,0]),run_time=.75)
        self.at("add new alleles")
        note=label("mutation: random",2.1,-2.25,32,PURPLE)
        self.play(FadeIn(note),run_time=.4)
        self.at("never because")
        self.play(FadeIn(label("never by need",2.1,-2.94,32,PURPLE)),run_time=.4)
        self.finish()


class S03DriftIntro(SpokenScene):
    def construct(self):
        j=Jar();axis,marker=frequency()
        self.add(j.all,axis,marker)
        self.at("Now block mutation")
        seal=Line([LX-1.45,2.58,0],[LX+1.45,2.58,0],color=WHITE,stroke_width=6)
        self.play(Create(seal),run_time=.35)
        constraints=VGroup(label("no mutation · no migrants",2.1,3.12,28),label("equal fitness",2.1,2.55,28))
        self.play(FadeIn(constraints),run_time=.5)
        self.at("Frequencies still shift")
        self.play(FadeOut(axis),FadeOut(marker),run_time=.35)
        c=cup();s=scoop()
        self.add(s)
        self.play(s.animate.shift(DOWN*.6),run_time=.35)
        self.play(s.animate.move_to([1.75,1.35,0]),FadeIn(c[:2]),run_time=.7)
        self.play(FadeIn(c[2],shift=DOWN*.4),FadeOut(s),run_time=.45)
        self.at("a random sample")
        self.play(FadeIn(label("a sample, not a copy",2.1,-2.15,32)),run_time=.45)
        self.at("genetic drift")
        self.play(FadeOut(constraints),run_time=.2)
        self.play(FadeIn(heading("genetic drift")),run_time=.3)
        self.play(FadeIn(label("change by chance",2.1,2.45,30)),
                  FadeIn(label("nonselective; no movement needed",2.1,-3.0,25)),run_time=.4)
        self.finish()


class S04Scoops(SpokenScene):
    def construct(self):
        j=Jar();self.add(j.all)
        top,small,sp=sampling_row(1.35,16,7)
        bottom,large,lp=sampling_row(-1.45,1000,9)
        self.add(top,label("computed · replacement draws · no selection",2.2,3.37,22),
                 label("not field data",4.4,-3.48,22))
        s=scoop().scale(.65).move_to([LX+.6,1.6,0])
        self.add(s)
        origin=np.array([LX+.8,1.7,0])
        self.at("Take ten small scoops")
        self.play(LaggedStart(*[FadeIn(d,shift=d.get_center()-origin) for d in small],lag_ratio=.12),
                  s.animate.shift(DOWN*.3),run_time=2.1)
        self.at("then ten huge scoops")
        self.play(FadeIn(bottom),run_time=.3)
        self.play(LaggedStart(*[FadeIn(d,shift=d.get_center()-origin) for d in large],lag_ratio=.1),
                  s.animate.shift(UP*.3),run_time=1.2)
        self.remove(s)
        self.at("The small scoops scatter")
        self.play(FadeIn(label("≈45% outside 0.40–0.60",2.2,.58,26)),run_time=.4)
        self.play(FadeIn(label("typical scatter: 0.125",2.2,.16,24)),run_time=.3)
        self.at("The huge scoops cluster")
        self.play(FadeIn(label("<0.001% outside 0.40–0.60",2.2,-2.34,25)),run_time=.4)
        self.play(FadeIn(label("typical scatter: 0.016",2.2,-2.83,24)),run_time=.3)
        self.at("Drift is weaker")
        self.play(FadeIn(sp),FadeIn(lp),run_time=.35)
        self.play(FadeIn(label("expected mean 0.50",.4,-3.48,24,TEAL)),run_time=.3)
        self.finish()


class S05Twice(SpokenScene):
    def construct(self):
        j=Jar();self.add(j.all)
        self.add(heading("schematic"))
        pair=VGroup(Dot([-1.1,1.5,0],radius=.23,color=GOLD),Dot([-.5,1.5,0],radius=.23,color=BLUE))
        gamete=Circle(radius=.57,color=TEXT).move_to([4.8,1.5,0])
        arrow=Arrow([.3,1.5,0],[3.7,1.5,0],buff=0,color=TEXT)
        self.at("A bead jar")
        self.play(Indicate(j.outline,color=WHITE,scale_factor=1.03),run_time=.8)
        self.at("Living populations sample twice")
        self.play(FadeIn(pair),Create(gamete),run_time=.6)
        self.at("first in which allele")
        self.play(Create(arrow),pair[0].animate.move_to(gamete),run_time=.9)
        self.at("each gamete carries")
        self.play(FadeIn(label("gamete chance",2.1,.42,32)),run_time=.4)
        parents=VGroup(Circle(.3,color=TEXT).move_to([-.6,-1.0,0]),Circle(.3,color=TEXT).move_to([4.3,-1.0,0]))
        broods=VGroup(Dot([-.6,-2.36,0],radius=.13,color=TEXT),
                      *[Dot([3.58+i*.48,-2.36,0],radius=.13,color=TEXT) for i in range(4)])
        branches=VGroup(Line([-.6,-1.35,0],[-.6,-2.05,0],color=TEXT),
                        *[Line([4.3,-1.35,0],[3.58+i*.48,-2.05,0],color=TEXT) for i in range(4)])
        self.at("and again")
        self.play(FadeIn(parents),run_time=.3)
        self.play(Create(branches),FadeIn(broods),run_time=.65)
        self.at("each parent leaves")
        self.play(FadeIn(label("offspring chance",2.1,-3.18,32)),run_time=.4)
        self.finish()


class S06Question(SpokenScene):
    def construct(self):
        j,ps,axes,ghosts,q=predict_frame(moving=False)
        self.add(j.all,axes)
        self.at("each new generation")
        self.play(FadeIn(ghosts),run_time=.6)
        self.at("Which size is likelier")
        self.play(FadeIn(q),run_time=.5)
        self.finish()


class S07Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        j,ps,axes,ghosts,q=predict_frame(moving=True)
        self.add(j.all,axes,ghosts,q)
        self.wait(5)


class S08Reveal(SpokenScene):
    def construct(self):
        j,ps,axes,ghosts,q=predict_frame(moving=False)
        self.add(j.all,axes,ghosts,q)
        self.at("The small population")
        self.play(FadeOut(q),FadeOut(ghosts),run_time=.35)
        note=label("computed · no selection",2.4,-3.27,26)
        self.add(note)
        small=trajectories(16,0);large=trajectories(1000,20)
        smallpaths=trajectory_paths(ps[0],small);largepaths=trajectory_paths(ps[1],large)
        self.at("With only a few gene copies")
        self.play(Create(smallpaths),Create(largepaths),run_time=4.25,rate_func=linear)
        self.at("Some hit zero")
        edges=trajectory_paths(ps[0],small,True)
        self.play(Transform(smallpaths,edges),run_time=.45)
        self.play(FadeIn(label("lost",.1,.45,26,RED)),run_time=.35)
        self.at("Others hit one")
        self.play(FadeIn(label("fixed",6.0,2.67,26,GOLD)),run_time=.4)
        self.finish()


class S09Bottleneck(SpokenScene):
    def construct(self):
        j=Jar(rare=.05);self.add(j.all)
        rare=label("rare allele: 0.05",LX,-3.35,28,PURPLE)
        self.add(rare)
        storm=Rectangle(width=3.3,height=.65,stroke_width=0,fill_color=RED,fill_opacity=.7).move_to([LX,2.05,0])
        c=cup(x=LX,y=-1.1,n=20,gold=.5).scale(.85,about_point=[LX,-1.1,0])
        self.at("a bottleneck")
        self.play(FadeIn(heading("bottleneck")),run_time=.4)
        self.at("when a storm")
        self.add(storm)
        self.play(storm.animate.shift(DOWN*3.9),j.beads.animate.set_opacity(0),run_time=1.0)
        self.play(FadeOut(storm),FadeIn(c),run_time=.4)
        self.at("leaves only a few survivors")
        outcome=label("one possible\noutcome",LX,.82,24)
        self.play(FadeIn(label("10 survivors · 20 copies",2.15,2.45,30)),FadeIn(outcome),run_time=.4)
        self.at("A rare allele can vanish")
        # A shared 3.95-unit probability scale leaves a separate text column.
        rows=VGroup()
        for y,n,title,eq in ((.9,20,"10 survivors · 20 copies","0.95^20 ≈ 0.36"),(-1.0,200,"100 survivors · 200 copies","0.95^200 ≈ 0.00004")):
            prob=.95**n
            track=Line([-.95,y,0],[3.0,y,0],color=GREY,stroke_width=8)
            bar=Line([-.95,y,0],[-.95+3.95*prob,y,0],color=RED,stroke_width=15)
            rows.add(VGroup(label(title,2.3,y+.55,28),track,bar,label(eq,2.3,y-.5,26,PURPLE,True)))
        self.play(FadeIn(rows),run_time=.7)
        self.add(label("36% lost",4.65,.94,28,RED),label("<1 in 25,000",4.5,-1.0,26,RED),
                 label("computed · product rule",2.25,-2.15,24))
        self.at("Even if numbers later rebound")
        refilled=bead_field()
        self.play(FadeOut(outcome),run_time=.25)
        self.play(FadeOut(c),FadeIn(refilled),FadeOut(rare),run_time=.75)
        self.at("regrowth alone cannot")
        self.play(FadeIn(label("regrowth cannot restore\nlost alleles",2.15,-3.0,31)),run_time=.4)
        self.finish()


class S10Founder(SpokenScene):
    def construct(self):
        j=Jar();self.add(j.all)
        c=cup(x=2.1,y=0,n=10,gold=.8).scale(.95,about_point=[2.1,0,0])
        self.at("A founder effect happens")
        small=bead_field(10,.8,center=(LX,1),width=.8,height=.7)
        self.add(small)
        self.play(small.animate.move_to([2.1,-.1,0]),FadeIn(c[:2]),run_time=.8)
        self.at("a small group splits off")
        self.play(FadeIn(c[2]),FadeOut(small),run_time=.35)
        note=heading("founder effect")
        self.play(FadeIn(note),run_time=.35)
        self.at("The colony begins")
        caption=label("small starting sample",2.15,-2.7,31)
        self.play(FadeIn(caption),run_time=.45)
        self.at("On Bahamian Islands")
        self.play(FadeOut(c),FadeOut(caption),run_time=.25)
        # One source island at the bottom centre; the seven islands sit on an arc around it so
        # every founding arrow runs straight from the source and crosses no other island.
        sc=np.array([2.1,-1.55,0])
        source=Ellipse(width=1.4,height=.6,color=TEXT).move_to(sc)
        source.add(label("source",2.1,-1.55,24))
        islands=VGroup();arrows=VGroup();hind=[]
        def rim(u,a,b):
            return 1/np.sqrt((u[0]/a)**2+(u[1]/b)**2)
        # Seven island schematics; mix encodes different founders, not measurements.
        for i,ang in enumerate(np.radians([180,150,120,90,60,30,0])):
            u=np.array([np.cos(ang),np.sin(ang),0.])
            x,y=(sc+3.7*u)[:2]
            isle=Ellipse(width=1.65,height=.87,color=TEXT,fill_color=BG,fill_opacity=1).move_to([x,y,0])
            mix=VGroup(*[Dot([x+(k-1.5)*.23,y-.25,0],radius=.055,color=GOLD if k<(i%3)+1 else BLUE) for k in range(4)])
            pair=VGroup(lizard().scale(.66).move_to([x-.38,y+.12,0]),lizard().scale(.66).move_to([x+.38,y+.12,0]))
            hind+=[leg for liz in pair for leg in (liz[3],liz[4])]
            islands.add(VGroup(isle,pair,mix))
            arrows.add(Arrow(sc+u*(rim(u,.7,.3)+.06),np.array([x,y,0])-u*(rim(u,.825,.435)+.06),buff=0,
                             color=GREEN,stroke_width=2,max_tip_length_to_length_ratio=.08))
        self.play(FadeIn(source),Create(arrows),FadeIn(islands),run_time=.7)
        self.add(label("one random pair per island",2.1,-2.45,26))
        self.at("selection shortened")
        self.play(*[leg.animate.scale(.5,about_point=leg.get_start()).set_color(ORANGE) for leg in hind],
                  *[isle[0].animate.set_stroke(ORANGE,width=4) for isle in islands],run_time=.75)
        self.add(label("all 7: shorter hindlimbs",2.1,-3.02,28,ORANGE),
                 label("Kolbe et al. · Science · 2012 · schematic",2.1,-3.5,22))
        self.finish()


class S11BuriSetup(SpokenScene):
    def construct(self):
        j=Jar();self.add(j.all)
        p,axes,bars,pin,gen,citation=buri_world()
        self.add(axes)
        self.at("In a study published")
        self.play(FadeOut(j.all),run_time=.25)
        self.play(FadeIn(vials()),FadeIn(citation),run_time=.35)
        self.at("over a hundred")
        self.play(GrowFromEdge(bars,DOWN),run_time=.7)
        self.at("Every line began")
        self.play(FadeIn(pin),FadeIn(gen),run_time=.45)
        self.add(label("D. melanogaster · brown eye gene",2.5,-3.05,24))
        self.finish()


class S12BuriNull(SpokenScene):
    def construct(self):
        p,axes,bars,pin,gen,citation=buri_world()
        self.add(vials(),axes,bars,pin,citation)
        self.at("A neutral null hypothesis")
        card=heading("null hypothesis: drift alone")
        self.play(FadeIn(card),run_time=.45)
        arrows=VGroup(Arrow(p.pt(.46,75),p.pt(.05,75),buff=.05,color=WHITE),Arrow(p.pt(.54,75),p.pt(.95,75),buff=.05,color=WHITE))
        self.at("Individual lines should scatter")
        self.play(Create(arrows),run_time=.75)
        self.at("Meanwhile the average")
        self.play(Indicate(pin,color=TEAL,scale_factor=1.15),run_time=.6)
        self.play(FadeIn(label("expected average: 0.50",2.5,-3.08,28,TEAL)),run_time=.4)
        self.finish()


class S13BuriResult(SpokenScene):
    def construct(self):
        p,axes,bars,pin,gen,citation=buri_world()
        self.add(vials(),axes,bars,pin,gen,citation)
        self.add(label("schematic interior · reported endpoints",2.5,-3.08,22))
        self.at("Generation after generation")
        for t in (4,9,14,19):
            if t==4:
                p,newaxes,_,_,_,_=buri_world(4)
                self.play(Transform(axes,newaxes),Transform(bars,buri_bars(p,t)),
                          Transform(gen,label(f"generation {t}",2.5,3.2,30)),run_time=1.1)
            else:
                new=buri_bars(p,t,observed=t==19)
                self.play(Transform(bars,new),Transform(gen,label(f"generation {t}",2.5,3.2,30)),run_time=1.1)
        self.at("Many lines lost")
        lost=label("30 lost",.2,.18,30,BLUE)
        fixed=label("28 fixed",4.9,.18,30,GOLD)
        self.play(FadeIn(lost),run_time=.4)
        self.at("nearly as many fixed")
        self.play(FadeIn(fixed),run_time=.4)
        self.at("Yet the average stayed")
        avg=label("average close to 0.50",2.5,1.05,28,TEAL)
        self.play(FadeIn(avg),run_time=.45)
        self.at("no evidence of selection")
        self.play(FadeIn(label("no evidence of selection",2.5,2.3,28)),run_time=.4)
        self.finish()


class S14Nofavourite(SpokenScene):
    def construct(self):
        p,axes,bars,pin,gen,citation=buri_world(19,True)
        self.add(vials(),axes,bars,pin,label("schematic interior",2.5,-1.1,22))
        title=heading("drift has no favourite")
        self.add(title,label("30 lost",.2,.18,28,BLUE),label("28 fixed",4.9,.18,28,GOLD))
        self.at("Notice what drift never did")
        self.play(Indicate(bars[0],color=BLUE,scale_factor=1.05),Indicate(bars[-1],color=GOLD,scale_factor=1.05),run_time=.6)
        self.at("Sampling has no favorite")
        beam=VGroup(Line([.2,1.4,0],[4.9,1.4,0],color=TEAL,stroke_width=4),
                    Triangle(color=TEAL,fill_opacity=.3).scale(.28).move_to([2.55,1.08,0]))
        self.play(Create(beam),run_time=.65)
        self.at("lose a helpful allele")
        self.play(FadeIn(label("can lose a helpful allele",2.5,-3.13,27)),run_time=.4)
        self.at("fix a harmful one")
        self.play(FadeIn(label("can fix a harmful allele",2.5,-3.6,27)),run_time=.4)
        self.finish()


class S15Idea(SpokenScene):
    def construct(self):
        j=Jar();p,axes,bars,pin,gen,citation=buri_world(19,True)
        self.add(j.all,axes,bars,pin,gen,label("schematic interior",2.5,-1.1,22))
        self.add(label("average close to 0.50",2.5,1.05,28,TEAL))
        self.at("Every generation is a sample")
        s=scoop().move_to([LX,2.1,0]);self.add(s)
        self.play(s.animate.shift(DOWN*.8),run_time=.65)
        self.play(s.animate.shift(UP*.8),run_time=.5)
        self.play(FadeIn(label("a sample, not a copy",2.5,-3.12,30)),run_time=.4)
        self.at("chance shifts allele frequencies widely")
        self.play(FadeIn(label("small groups drift wide",2.5,-3.55,28)),run_time=.45)
        self.at("without favoring any allele")
        self.play(Indicate(pin,color=TEAL,scale_factor=1.15),run_time=.6)
        self.finish()


class S16End(EndCard):
    LINE="Chance shifts small gene pools, with no favourite allele."
