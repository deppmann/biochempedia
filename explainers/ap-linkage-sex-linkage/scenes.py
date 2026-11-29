"""Genes that travel together — chapter 1.

Colours follow CHAPTERS.md. Plot and chi-square model are adapted from the
AP chi-square reference. All plotted lengths derive from the supplied data;
chromosomes, plants, landmarks and spore sacs are explicitly schematic.
"""
from bp_style import *

ORANGE = '#F29E4C'
PURPLE = '#9A72D8'
OBS = np.array([165, 158, 39, 38])
NAMES = ['AB', 'ab', 'Ab', 'aB']
EXPECTED = np.full(4, sum(OBS) / 4)
CHI2 = float(sum((OBS - EXPECTED)**2 / EXPECTED))
RECOMB = int(sum(OBS[2:]))
DIST = 100 * RECOMB / sum(OBS)
LESSON = 'When Ratios Break: Linkage, Sex Linkage and Organelle Genes'


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def panel_label(s, y=3.2, color=TEXT, size=32):
    return label(s, 1.85, y, size, color)


class Plot:
    """Affine coordinates reused from the reference animation."""
    def __init__(self, box, xr, yr):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr
        self.parts = VGroup(Line(self.pt(xr[0], yr[0]), self.pt(xr[1], yr[0]), color=TEXT),
                            Line(self.pt(xr[0], yr[0]), self.pt(xr[0], yr[1]), color=TEXT))

    def pt(self, x, y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0), 0.])


def bead(letter, p, color):
    b = Circle(.27, stroke_color=color, stroke_width=3, fill_color=BG, fill_opacity=1).move_to(p)
    g = VGroup(b, label(letter, p[0], p[1], 28, color))
    # The chromosome passes behind the opaque bead, deliberately.
    g.layout_ok = 'straddle'
    return g


def chromatid(x, top=2.05, bottom=-2.05, upper=TEAL, lower=None, alleles='AB', big=True):
    lower = upper if lower is None else lower
    a, b = top*.73, bottom*.73
    up = VGroup(Line([x, 0, 0], [x, top, 0], color=upper, stroke_width=12),
                bead(alleles[0], [x, a, 0], upper))
    lo = VGroup(Line([x, bottom, 0], [x, 0, 0], color=lower, stroke_width=12),
                bead(alleles[1], [x, b, 0], lower))
    return VGroup(up, lo)


def cell(genes=True, motion=False):
    outline = Ellipse(width=3.35, height=4.65, color=TEXT, stroke_width=2, fill_color=TEAL, fill_opacity=.025).move_to([-4.75, .1, 0])
    strands = VGroup()
    for x, color, letters in [(-5.4, TEAL, 'AB'), (-4.1, PURPLE, 'ab')]:
        if genes:
            st = chromatid(x, 1.7, -1.7, color, alleles=letters)
        else:
            st = VGroup(Line([x,-1.5,0],[x,1.5,0],color=color,stroke_width=14))
        strands.add(st)
    if motion:
        for i, st in enumerate(strands):
            home = st.copy()
            st.add_updater(lambda m, dt, h=home, phase=i: m.become(h.copy().shift(RIGHT*.035*np.sin(.7*getattr(m,'age',0)+phase))))
            st.add_updater(lambda m, dt: setattr(m, 'age', getattr(m,'age',0)+dt))
    return VGroup(outline, strands, label('schematic', -4.75, -2.7))


def plant(x):
    return VGroup(Line([x,-1.5,0],[x,.9,0],color=TEAL,stroke_width=7),
                  Ellipse(width=.85,height=.4,color=TEAL,fill_opacity=.5).rotate(.5).move_to([x-.36,.1,0]),
                  Ellipse(width=.85,height=.4,color=TEAL,fill_opacity=.5).rotate(-.5).move_to([x+.36,.55,0]))


def cross_world():
    plants = VGroup(plant(-5.55),plant(-3.95))
    plants.add(label('×',-4.75,1.05,36),label('AaBb × aabb',-4.75,2.1,30),
               label('plant testcross',-4.75,-2.1,28),label('schematic',-4.75,-2.7,28))
    return plants


class Counts:
    def __init__(self, compact=False):
        bottom, top = (.65, 2.7) if compact else (-2.25, 2.25)
        self.p = Plot((-1.9,6.05,bottom,top),(0,4),(0,180))
        xs = [-.85,1.15,3.15,5.15]
        self.bars, self.labels, self.names = VGroup(), VGroup(), VGroup()
        for i,(x,n) in enumerate(zip(xs, OBS)):
            y=self.p.pt(0,n)[1]
            c=TEAL if i<2 else ORANGE
            self.bars.add(Rectangle(width=1.12,height=y-bottom,color=c,fill_opacity=.8,stroke_width=2).move_to([x,(bottom+y)/2,0]))
            self.labels.add(label(str(n),x,y+.27,28,c,True))
            self.names.add(label(NAMES[i],x,bottom-.35,28,c))
        ye=self.p.pt(0,100)[1]
        self.baseline=DashedLine([-1.9,ye,0],[6.05,ye,0],color=WHITE,dash_length=.12)
        self.expected=(label('100 expected • 1:1:1:1',4.05,2.3,28) if compact
                       else panel_label('100 expected • 1:1:1:1', 2.98, size=28))
        self.tag=panel_label('computed • invented counts • 400 offspring',-3.18,size=28)
        self.all=VGroup(self.p.parts,self.bars,self.labels,self.names,self.baseline,self.expected)
        if not compact: self.all.add(self.tag)


def four(after=False):
    xs=[-.65,.95,2.0,3.6]
    return VGroup(*[chromatid(x,top=2.7,bottom=-2.7,upper=TEAL if i<2 else PURPLE,
                             lower=(PURPLE if i==1 else TEAL if i==2 else None) if after else None,
                             alleles=['AB','Ab','aB','ab'][i] if after else ['AB','AB','ab','ab'][i])
                    for i,x in enumerate(xs)])


def crossover_label():
    return panel_label('prophase I: crossing over',-3.25,ORANGE)


def gamete(x,y,letters,up,lo):
    outline=Circle(.91,color=TEXT,stroke_width=2).move_to([x,y,0])
    st=chromatid(x,top=.66,bottom=-.66,upper=up,lower=lo,alleles=letters).shift(UP*y)
    name=label(letters,x+1.42,y,30,ORANGE if up!=lo else up)
    return VGroup(outline,st,name)


def gamete_frame():
    gs=VGroup(gamete(-.35,1.7,'AB',TEAL,TEAL),gamete(3.85,1.7,'ab',PURPLE,PURPLE),
              gamete(-.35,-1.2,'Ab',TEAL,PURPLE),gamete(3.85,-1.2,'aB',PURPLE,TEAL))
    return gs, panel_label('2 parental',3.1,TEAL),panel_label('2 recombinant',.17,ORANGE),panel_label('2 of 4 swap → half parental',-3.15,ORANGE,30)


def ruler(y=-1.9, order=False):
    x0,x1=-1.45,5.45
    end=20 if order else DIST
    base=Line([x0,y,0],[x1,y,0],color=ORANGE,stroke_width=6)
    genes=[('A',0),('B',12),('C',20)] if order else [('A',0),('B',DIST)]
    for s,v in genes:
        x=x0+(x1-x0)*v/end
        base=VGroup(base,bead(s,[x,y,0],ORANGE))
    if order:
        nums=VGroup(label('12',x0+(x1-x0)*6/20,y+.55,30,ORANGE),label('8',x0+(x1-x0)*16/20,y+.55,30,ORANGE))
    else: nums=label(f'{DIST:.2f} map units',2,y+.62,32,ORANGE)
    return VGroup(base,nums)


def prediction():
    world=cell()
    strands=VGroup()
    for y,wide in [(1.7,False),(-.35,True)]:
        line=Line([-1.7,y,0],[4.05,y,0],color=TEAL,stroke_width=11)
        x1,x2=(-1.25,3.6) if wide else (.3,1.65)
        strands.add(VGroup(line,bead('A',[x1,y,0],TEAL),bead('B',[x2,y,0],TEAL)))
    short=Rectangle(width=.68,height=.45,color=ORANGE,fill_opacity=.8).move_to([5.1,1.7,0])
    blank=DashedVMobject(Rectangle(width=.68,height=1.35,color=ORANGE).move_to([5.1,.1,0]),num_dashes=18)
    unknown=label('?',5.1,.1,34,ORANGE)
    marker=Line([1,-.95,0],[1,-.7,0],color=ORANGE,stroke_width=5)
    q=panel_label('Predict: farther apart —\nmore or fewer recombinants?',-2.5,size=34)
    title=panel_label('Genes along one chromosome',3.1,size=32)
    return world,strands,short,VGroup(blank,unknown),marker,q,title


def recombination_plot():
    p=Plot((-.9,5.65,-1.6,2.05),(0,100),(0,60))
    ticks=VGroup(label('0',-1.2,-1.95),label('100',5.65,-1.95),label('0',-1.3,-1.6))
    for v in [50]:
        ticks.add(label(str(v),-1.43,p.pt(0,v)[1]))
    axes=VGroup(p.parts,ticks,panel_label('meioses with one crossover (%)',-2.45,size=28),
                panel_label('recombinant offspring (%)',2.75,size=28))
    # Idealized single-crossover model: r = 0.5 × crossover meioses.
    curve=VMobject(color=ORANGE,stroke_width=6).set_points_as_corners([p.pt(x,.5*x) for x in np.linspace(0,100,101)])
    ceiling=VGroup(DashedLine(p.pt(0,50),p.pt(100,50),color=WHITE,dash_length=.15),panel_label('50% ceiling: looks unlinked',3.35,size=30))
    eq=panel_label('computed: r = 0.5 × crossover meioses\nidealized: at most one crossover / meiosis',-3.15,size=28)
    return axes,curve,ceiling,eq


class S00Title(TitleCard):
    TITLE='Genes that travel together'
    LESSON=LESSON
    def construct(self):
        self.add(cell(genes=False,motion=True))
        title=panel_label('Genes that\ntravel together',.65,size=48)
        lesson=panel_label('When Ratios Break:\nLinkage, Sex Linkage\nand Organelle Genes',-1.8,size=28)
        self.play(FadeIn(title),FadeIn(lesson),run_time=.45)
        self.wait(1.55)


class S01Question(SpokenScene):
    def construct(self):
        w=cross_world(); c=Counts()
        self.add(w,c.p.parts)
        self.at('four kinds of offspring')
        self.play(LaggedStart(*[GrowFromEdge(b,DOWN) for b in c.bars],lag_ratio=.15),run_time=1.1)
        self.play(FadeIn(c.labels),FadeIn(c.names),FadeIn(c.tag),run_time=.45)
        self.at('They should come in equal numbers')
        self.play(Create(c.baseline),FadeIn(c.expected),run_time=.6)
        self.at('Instead')
        self.play(Indicate(VGroup(*c.bars[:2]),color=TEAL,scale_factor=1.03),run_time=.8)
        self.at('Why do two of them win')
        q=panel_label('Why do two classes win?',3.12,size=36)
        self.play(FadeOut(c.expected),FadeIn(q),run_time=.5)
        self.finish()


class S02Chisquare(SpokenScene):
    def construct(self):
        w=cross_world(); old=Counts(); old.all.remove(old.expected); q=panel_label('Why do two classes win?',3.12,size=36)
        self.add(w,old.all,q)
        c=Counts(compact=True)
        self.at('test checks whether chance alone')
        self.play(ReplacementTransform(old.all,c.all),FadeOut(q),run_time=.8)
        p=Plot((-1.6,5.9,-1.1,-1.1),(0,160),(0,1))
        axis=Line(p.pt(0,0),p.pt(160,0),color=TEXT,stroke_width=3)
        cutx=p.pt(7.81,0)[0]
        cutoff=VGroup(Line([cutx,-1.35,0],[cutx,-.85,0],color=WHITE,stroke_width=4),
                      panel_label('critical = 7.81 • df = 3 • p = 0.05',-1.82,size=28))
        pointer=Triangle(color=RED,fill_opacity=1).scale(.13).rotate(PI).move_to([-1.6,-.8,0])
        score=label(f'χ² = {CHI2:.2f}',4,-.55,34,RED)
        self.play(Create(axis),FadeIn(cutoff),FadeIn(pointer),run_time=.7)
        self.at('The score sits far past the cutoff')
        self.play(pointer.animate.set_x(p.pt(CHI2,0)[0]),FadeIn(score),run_time=1.35)
        self.at('the equal ratio model is rejected')
        verdict=panel_label('reject 1:1:1:1',-2.5,RED,34)
        self.play(FadeIn(verdict),run_time=.5)
        self.at('never proves one cause')
        self.play(FadeIn(panel_label('Broken ratio ≠ proof of one cause',-3.2,size=28)),run_time=.5)
        self.finish()


class S03Parental(SpokenScene):
    def construct(self):
        c=Counts(); w=cross_world()
        self.add(w,c.all)
        self.at('Look at which two classes took over')
        self.play(Indicate(VGroup(*c.bars[:2]),color=TEAL,scale_factor=1.025),run_time=.8)
        self.at('the exact allele combinations')
        cw=cell(genes=False)
        self.play(FadeOut(w),FadeIn(cw),run_time=.6)
        genes=cell()
        self.play(Transform(cw,genes),run_time=.7)
        self.at('the heterozygous parent inherited')
        connectors=VGroup(Arrow([-3.8,1.5,0],[-2.15,1.5,0],color=TEAL,buff=.1),Arrow([-3.8,-1.5,0],[-2.15,-1.5,0],color=PURPLE,buff=.1))
        self.play(Create(connectors),run_time=.6)
        self.at('linked genes sitting together')
        self.play(Indicate(cw[1],color=TEAL,scale_factor=1.025),run_time=.8)
        self.at('Inheritance defines parental and recombinant classes')
        par=VGroup(Line([-.85,2.8,0],[1.15,2.8,0],color=TEAL),label('parental',.15,3.27,28,TEAL))
        rec=VGroup(Line([3.15,2.8,0],[5.15,2.8,0],color=ORANGE),label('recombinant',4.15,3.27,28,ORANGE))
        self.play(FadeOut(c.expected),Create(par),Create(rec),run_time=.7)
        self.at('never raw counts alone')
        note=panel_label('Defined by inheritance, not counts',-3.18,size=28)
        self.play(FadeOut(c.tag),FadeOut(connectors),FadeIn(note),run_time=.5)
        self.finish()


class S04Crossover(SpokenScene):
    def construct(self):
        c=Counts(); w=cell()
        self.add(w,c.all)
        self.at('If both genes ride one chromosome')
        question=panel_label('How do new combinations appear?',3.35,size=32)
        fs=four()
        fs[:2].shift(LEFT*.8); fs[2:].shift(RIGHT*.8)
        self.play(FadeOut(c.all),FadeIn(fs),FadeIn(question),run_time=.5)
        self.at('In prophase one of meiosis')
        self.play(Indicate(fs,color=TEXT,scale_factor=1.015),run_time=.8)
        sister=panel_label('duplicated partners • schematic',-3.25,size=28)
        self.play(FadeIn(sister),run_time=.4)
        self.at('duplicated partners pair up')
        self.play(fs[:2].animate.shift(RIGHT*.8),fs[2:].animate.shift(LEFT*.8),run_time=.9)
        self.at('Two nonsister chromatids cross over')
        contact=VGroup(Line([.95,.45,0],[2.0,-.45,0],color=TEAL,stroke_width=7),Line([2.0,.45,0],[.95,-.45,0],color=PURPLE,stroke_width=7))
        mark=Cross(stroke_color=ORANGE,stroke_width=5).scale(.23).move_to([1.475,0,0])
        self.play(Create(contact),Create(mark),run_time=.75)
        self.at('physically swap matching segments')
        self.play(fs[1][1].animate(path_arc=PI/3).shift(RIGHT*1.05),fs[2][1].animate(path_arc=PI/3).shift(LEFT*1.05),run_time=1)
        # The moved lower pieces now attach beneath the opposite upper pieces.
        self.play(FadeOut(contact),FadeOut(mark),FadeOut(sister),FadeOut(question),FadeIn(crossover_label()),run_time=.35)
        self.finish()


class S05Gametes(SpokenScene):
    def construct(self):
        w=cell(); fs=four(after=True)
        self.add(w,fs,crossover_label())
        gs,par,rec,badge=gamete_frame()
        self.at('Follow all four chromatids into gametes')
        self.play(FadeOut(self.mobjects[-1]),ReplacementTransform(fs,gs),run_time=1.4)
        self.at('Two stay untouched')
        self.play(FadeIn(par),run_time=.5)
        self.at('original parental combinations')
        self.play(Indicate(VGroup(*gs[:2]),color=TEAL,scale_factor=1.02),run_time=.7)
        self.at('The two that swapped')
        self.play(Indicate(VGroup(*gs[2:]),color=ORANGE,scale_factor=1.02),run_time=.7)
        self.at('new recombinant combinations')
        self.play(FadeIn(rec),run_time=.5)
        self.at('One crossover still leaves half')
        self.play(FadeIn(badge),run_time=.6)
        self.finish()


def maize_parent():
    w=cell()
    knob=Dot([ -5.4,1.9,0],radius=.17,color=TEXT)
    extra=Line([-5.4,-1.7,0],[-5.4,-2.1,0],color=TEXT,stroke_width=13)
    return VGroup(w,knob,extra,label('maize chromosome 9',-4.75,3.1,28),label('1931',-4.75,2.65,30))


class S06Maize(SpokenScene):
    def construct(self):
        parent=maize_parent()
        self.add(parent)
        title=panel_label('Creighton & McClintock, 1931',3.15,size=30)
        a=chromatid(.1,1.8,-1.8,TEAL,TEAL,'AB')
        b=chromatid(3.8,1.8,-1.8,PURPLE,PURPLE,'ab')
        knob=Dot([.1,2,0],radius=.17,color=TEXT)
        extra=Line([.1,-1.8,0],[.1,-2.2,0],color=TEXT,stroke_width=13)
        self.at('In maize')
        self.play(FadeIn(a),FadeIn(b),run_time=.65)
        self.play(TransformFromCopy(parent[1],knob),TransformFromCopy(parent[2],extra),run_time=.7)
        self.at('showed the swap under a microscope')
        # Visible physical landmarks travel with the exchanged chromosome pieces.
        self.play(a[1].animate(path_arc=PI/3).shift(RIGHT*3.7),b[1].animate(path_arc=PI/3).shift(LEFT*3.7),extra.animate(path_arc=PI/3).shift(RIGHT*3.7),run_time=1.15)
        self.play(FadeIn(title),run_time=.4)
        self.at('Offspring with recombinant kernel traits')
        kernels=VGroup(chip('Ab kernel',ORANGE,size=28).move_to([.1,-2.75,0]),chip('aB kernel',ORANGE,size=28).move_to([3.8,-2.75,0]))
        self.play(FadeIn(kernels),run_time=.65)
        self.at('one landmark')
        self.play(Indicate(knob,color=ORANGE),Indicate(extra,color=ORANGE),run_time=.65)
        self.at('but not the other')
        self.play(FadeIn(panel_label('Swapped traits = swapped pieces',-3.45,size=28)),run_time=.45)
        self.finish()


class S07Mapunits(SpokenScene):
    def construct(self):
        c=Counts(); self.add(cell(),c.all)
        blocks=VGroup(chip(f'{RECOMB} recombinants',ORANGE,size=32).move_to([.1,2.15,0]),
                      chip(f'{sum(OBS)} total',WHITE,size=32).move_to([4.4,2.15,0]))
        self.at('counts into a genetic distance')
        self.play(FadeOut(c.labels),FadeOut(c.expected),FadeOut(VGroup(*c.bars[:2])),run_time=.25)
        self.play(ReplacementTransform(VGroup(*c.bars[2:]),blocks[0]),run_time=.9)
        self.play(FadeOut(c.all),FadeIn(blocks[1]),run_time=.5)
        self.at('Divide the recombinant offspring by all offspring')
        eq=VGroup(panel_label('map distance =',.85,size=32),panel_label('(recombinants / total) × 100',.15,size=32))
        self.play(FadeIn(eq),run_time=.7)
        self.at('then scale to a percentage')
        result=panel_label(f'({RECOMB} / {sum(OBS)}) × 100 = {DIST:.2f}',-.65,ORANGE,32)
        self.play(FadeIn(result),run_time=.65)
        self.at('That percentage gives the distance in map units')
        self.play(Create(ruler()),FadeIn(panel_label('not on AP equations sheet',3.15,size=28)),run_time=.8)
        self.at('Map units measure how often genes recombine')
        self.play(FadeIn(panel_label('computed • over a short interval',-2.75,size=28)),run_time=.5)
        self.at('not raw DNA length')
        self.play(FadeIn(panel_label('Recombination frequency ≠ base pairs',-3.35,size=28)),run_time=.5)
        self.finish()


class S08Question(SpokenScene):
    def construct(self):
        w,ss,short,blank,marker,q,title=prediction()
        start=ss[1].copy()
        start[1].move_to([.3,-.35,0]);start[2].move_to([1.65,-.35,0])
        self.add(w,ss[0],start,short,title)
        self.at('Picture two genes as beads')
        self.play(Indicate(ss[0][1:],color=TEAL,scale_factor=1.03),run_time=.7)
        self.at('Now slide the beads farther apart')
        self.play(Transform(start,ss[1]),run_time=1.6)
        self.play(FadeIn(blank),Create(marker),run_time=.5)
        self.at('Will crossing over between them')
        self.play(marker.animate.set_x(3),rate_func=there_and_back,run_time=1.1)
        self.at('produce more recombinants or fewer')
        self.play(FadeIn(q),run_time=.65)
        self.finish()


class S09Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.add(*prediction())
        self.wait(5)


class S10Reveal(SpokenScene):
    def construct(self):
        w,ss,short,blank,marker,q,title=prediction()
        self.add(w,ss,short,blank,marker,q,title)
        high=Rectangle(width=.68,height=1.35,color=ORANGE,fill_opacity=.8).move_to([5.1,.1,0])
        answer=panel_label('More recombinants',-2.5,ORANGE,36)
        self.at('More')
        self.play(ReplacementTransform(blank,high),ReplacementTransform(q,answer),run_time=.7)
        self.at('Wider space gives crossovers more room')
        self.play(marker.animate.set_x(3.2),rate_func=there_and_back,run_time=1.3)
        axes,curve,ceiling,eq=recombination_plot()
        self.at('Keep moving them apart')
        self.play(FadeOut(VGroup(ss,short,high,marker,answer,title)),FadeIn(axes),run_time=.6)
        self.play(Create(curve),run_time=1)
        self.at('recombinants cap at half of all offspring')
        self.play(Create(ceiling),FadeIn(eq),run_time=.65)
        self.at('Only two of four chromatids swap')
        self.play(Indicate(eq,color=ORANGE,scale_factor=1.01),run_time=.5)
        self.at('double crossovers hide exchanges')
        # Replace the left overview by a two-exchange schematic: original ends,
        # exchanged middle. This is separate from the idealized one-swap plot.
        double=VGroup()
        for x,cols in [(-5.4,[TEAL,PURPLE,TEAL]),(-4.1,[PURPLE,TEAL,PURPLE])]:
            for y0,y1,col in [(1.55,.55,cols[0]),(.55,-.55,cols[1]),(-.55,-1.55,cols[2])]:
                double.add(Line([x,y0,0],[x,y1,0],color=col,stroke_width=12))
            double.add(bead('A' if x==-5.4 else 'a',[x,1.5,0],cols[0]),bead('B' if x==-5.4 else 'b',[x,-1.5,0],cols[2]))
        for y in [-.55,.55]:
            double.add(Line([-5.4,y,0],[-4.1,y,0],color=ORANGE,stroke_width=3))
        double.add(label('Two swaps',-4.75,2.7,30,ORANGE),label('parental ends',-4.75,-2.3,28),label('schematic',-4.75,-2.85,28))
        self.play(ReplacementTransform(w,double),run_time=.7)
        self.at('Far apart genes look unlinked')
        self.play(Indicate(ceiling,color=WHITE,scale_factor=1.015),run_time=.65)
        self.finish()


def distance_bar(a,b,value,x,y,width):
    line=Line([x,y,0],[x+width,y,0],color=ORANGE,stroke_width=6)
    return VGroup(line,bead(a,[x,y,0],ORANGE),bead(b,[x+width,y,0],ORANGE),label(f'{value} m.u.',x+width/2,y+.55,30,ORANGE))


class S11Maporder(SpokenScene):
    def construct(self):
        self.add(cell())
        scale=6.9/20
        ab=distance_bar('A','B',12,-1.45,1.65,12*scale)
        bc=distance_bar('B','C',8,-1.45,-.05,8*scale)
        ac=distance_bar('A','C',20,-1.45,-1.75,20*scale)
        self.add(panel_label('Short intervals • computed',3.15,size=30))
        self.at('Over short intervals')
        self.play(Create(ab),run_time=.7)
        self.at('map distances add along a straight line')
        self.play(Create(bc),run_time=.7)
        self.play(Create(ac),run_time=.7)
        self.at('Find the largest distance')
        self.play(Indicate(ac,color=ORANGE,scale_factor=1.025),run_time=.8)
        self.at('Those two genes sit at the outside ends')
        target=distance_bar('A','C',20,-1.45,1.6,20*scale)
        self.play(Transform(ac,target),FadeOut(ab),FadeOut(bc),run_time=.9)
        final=ruler(y=-.2,order=True)
        self.play(Create(final),run_time=.7)
        self.at('placing the third gene in the middle')
        self.play(FadeIn(panel_label('gene order: A – B – C',-1.65,ORANGE,34)),
                  FadeIn(panel_label('12 + 8 = 20 map units',-2.65,ORANGE,32)),run_time=.4)
        self.finish()
        self.wait(1.0)   # hold the answer before the cut


def ascus(pattern,y):
    outline=RoundedRectangle(width=3.55,height=.65,corner_radius=.3,color=TEXT,stroke_width=2).move_to([-4.7,y,0])
    spores=VGroup(*[Ellipse(width=.29,height=.4,color=TEXT,fill_color=('#15171F' if v==0 else '#D8B58A'),fill_opacity=1,stroke_width=1.5).move_to([-6.1+i*.4,y,0]) for i,v in enumerate(pattern)])
    return VGroup(outline,spores)


def sordaria_frame():
    normal=ascus([0]*4+[1]*4,1.8)
    two=ascus([0,0,1,1,0,0,1,1],-.15)
    middle=ascus([0,0,1,1,1,1,0,0],-1.4)
    captions=VGroup(label('no crossover: 4:4',-4.7,2.65,28,TEAL),label('2:2:2:2',-4.7,.6,28,ORANGE),
                    label('2:4:2',-4.7,-2.1,28,ORANGE),label('Sordaria • schematic',-4.7,-3.15,28))
    p=Plot((-1.2,5.8,.25,2.6),(0,2),(0,200))
    bars=VGroup()
    for x,n,col,name in [(.3,188,TEAL,'non-crossover'),(4.2,132,ORANGE,'crossover')]:
        h=(2.6-.25)*n/200
        bars.add(VGroup(Rectangle(width=1.5,height=h,color=col,fill_opacity=.8).move_to([x,.25+h/2,0]),label(str(n),x,.25+h+.29,30,col),label(name,x,-.12,28,col)))
    heading=panel_label('computed • 320 simulated asci',3.45,size=28)
    return normal,two,middle,captions,p.parts,bars,heading


class S12Sordaria(SpokenScene):
    def construct(self):
        normal,two,middle,caps,axes,bars,heading=sordaria_frame()
        self.add(normal,caps[0],caps[-1],axes,heading)
        self.at('The same two')
        self.play(GrowFromEdge(bars[0][0],DOWN),FadeIn(bars[0][1:]),run_time=.7)
        self.at('A crossover between the spore')
        self.play(TransformFromCopy(normal,two),run_time=.8)
        self.at('breaks up the orderly')
        self.play(FadeIn(caps[1]),TransformFromCopy(two,middle),FadeIn(caps[2]),run_time=.8)
        self.play(GrowFromEdge(bars[1][0],DOWN),FadeIn(bars[1][1:]),run_time=.7)
        share=panel_label('132 / 320 × 100 = 41.25%',-1.0,ORANGE,30)
        self.play(FadeIn(share),run_time=.55)
        self.at('Ignoring double')
        caveat=panel_label('double crossovers ignored',-3.35,size=28)
        self.play(FadeIn(caveat),run_time=.4)
        self.at('the share of crossover sacs')
        formula=VGroup(panel_label('gene-to-centromere distance',-1.7,size=30),panel_label('41.25% / 2 = 20.6 m.u.',-2.35,ORANGE,34))
        self.play(FadeIn(formula),run_time=.7)
        self.at('because only half the spores inside recombined')
        note=panel_label('2 of 4 chromatids, not extra mitosis',-3.0,size=28)
        self.play(FadeOut(caveat),FadeIn(note),run_time=.5)
        self.finish()


class S13Idea(SpokenScene):
    def construct(self):
        w=cell(); c=Counts(compact=True)
        self.add(w,c.all)
        r=ruler(y=-1.65,order=True)
        self.at('parental classes dominate')
        self.play(Indicate(VGroup(*c.bars[:2]),color=TEAL,scale_factor=1.025),run_time=.8)
        self.at('look for linked genes')
        self.play(Indicate(w[1],color=TEAL,scale_factor=1.025),run_time=.7)
        self.at('Crossing over separates them more often')
        exchange=Cross(stroke_color=ORANGE,stroke_width=5).scale(.25).move_to([-4.75,0,0])
        self.play(Create(exchange),Create(r),run_time=.8)
        self.at('Over short intervals')
        self.play(FadeIn(panel_label('Over short intervals:',-2.55,size=32)),run_time=.5)
        self.at('the recombinant share is a ruler')
        self.play(FadeIn(panel_label('recombinant share → chromosome ruler',-3.25,size=30)),run_time=.6)
        self.finish()


class S14End(EndCard):
    LINE='Over short intervals, the recombinant share is a ruler for map distance.'
