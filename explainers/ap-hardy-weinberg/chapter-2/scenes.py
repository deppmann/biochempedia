"""Chapter 2 — computed Pinacate counts and five single-condition simulations.

Plot's affine coordinates and text conventions follow ap-chi-square/scenes.py.
All plotted values derive from Table 2 or the lesson's recurrences below.
No fitted/sketched curves, LaTeX, or molecular drawings.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / '../../_pipeline'))
from bp_style import *

PURPLE = '#9A72D6'
ORANGE = '#F29E4C'
WHITE = '#FFFFFF'
COLS = [GOLD, PURPLE, TEAL]
OBS = np.array([11, 6, 12])
N = int(OBS.sum())
P = (2 * OBS[0] + OBS[1]) / (2 * N)
Q = 1 - P
EXP = N * np.array([P*P, 2*P*Q, Q*Q])
TERMS = (OBS - EXP)**2 / EXP
CHI = float(TERMS.sum())
GEN = np.arange(31)
FLOW = .9 - .4 * .9**GEN  # p' = .9p + .1(.9)
MUT = .5 * .999**GEN     # p' = (1-u)p, u=.001
SEL = [.5]
ASSORT = [np.array([.25, .5, .25])]
for _ in range(30):
    p = SEL[-1]; q = 1-p
    SEL.append(p / (1-.3*q*q))  # wAA=wAa=1, waa=.70
    x, h, z = ASSORT[-1]; p = x+h/2; q = 1-p
    ASSORT.append(.5*np.array([p*p, 2*p*q, q*q]) +
                  .5*np.array([x+h/4, h/2, z+h/4]))
SEL = np.array(SEL)
ASSORT = np.array(ASSORT)
DRIFT_PATH = Path(__file__).resolve().parents[3] / 'docs/expansion/ap-biology/audit/ap-hardy-weinberg/data/drift_20.csv'
DRIFT = np.genfromtxt(DRIFT_PATH, delimiter=',', names=True)


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def heading(s, color=TEXT):
    return label(s, 2.0, 2.35, 32, color)


class Plot:
    """Reference film's affine plotting helper, adapted to the carried canvas."""
    def __init__(self, box, xr, yr, xticks=(), yticks=()):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr
        self.parts = VGroup(
            Line(self.pt(xr[0], yr[0]), self.pt(xr[1], yr[0]), color=GREY, stroke_width=2),
            Line(self.pt(xr[0], yr[0]), self.pt(xr[0], yr[1]), color=GREY, stroke_width=2))
        for v,s in xticks:
            p = self.pt(v, yr[0])
            self.parts.add(Line(p,p+DOWN*.1,color=GREY), T(s,24).next_to(p,DOWN,buff=.13))
        for v,s in yticks:
            p = self.pt(xr[0],v)
            self.parts.add(Line(p,p+LEFT*.1,color=GREY), T(s,24).next_to(p,LEFT,buff=.12))

    def pt(self,x,y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0),0.])

    def curve(self, ys, color, start=0, end=30, width=4):
        return VMobject(stroke_color=color,stroke_width=width).set_points_as_corners(
            [self.pt(g,ys[g]) for g in range(start,end+1)])


def mouse(light=False):
    c = '#D9D0B7' if light else '#454B59'
    body = Ellipse(width=.66,height=.32,stroke_color=TEXT,stroke_width=1.5,fill_color=c,fill_opacity=1)
    head = Circle(.13,stroke_color=TEXT,stroke_width=1,fill_color=c,fill_opacity=1).shift(RIGHT*.3+UP*.04)
    ear = Circle(.065,stroke_color=TEXT,stroke_width=1,fill_color=c,fill_opacity=1).shift(RIGHT*.23+UP*.17)
    tail = ArcBetweenPoints([-.3,0,0],[-.65,.12,0],angle=-.8,color=TEXT,stroke_width=1.5)
    eye = Dot([.35,.07,0],radius=.018,color=BG if light else WHITE)
    return VGroup(tail,body,head,ear,eye)


def habitat(tags=False):
    g=VGroup(label('Pinacate',-4.8,3.2,32),label('schematic',-4.8,-.65,22))
    for y,light,name in [(1.95,False,'black lava'),(.35,True,'pale rock')]:
        rock=RoundedRectangle(width=3.2,height=.64,corner_radius=.12,
              stroke_color=GREY if not light else '#D9D0B7',fill_color='#262B36' if not light else '#B9AF97',fill_opacity=1).move_to([-4.8,y-.35,0])
        mice=VGroup(*[mouse(light).move_to([x,y+.2,0]) for x in (-5.55,-4.15)])
        g.add(rock,mice,label(name,-4.8,y-.35,24,WHITE if not light else BG))
    if tags:
        g.add(label('18 caught: 16 dark',-4.8,2.62,22),label('11 caught: 10 light',-4.8,1.03,22))
    return g


def pool(sim=False, small=False, tally=False):
    y=-1.8 if sim else -2.2
    h=2.9 if sim else 1.9
    w=(3.05 if tally else 2.75) if not small else 2.15
    bag=RoundedRectangle(width=w,height=h,corner_radius=.42,color=TEXT,stroke_width=2.5,
                         fill_color=WHITE,fill_opacity=.025).move_to([-4.8,y,0])
    rim=Line([-4.8-w*.34,y+h/2-.08,0],[-4.8+w*.34,y+h/2-.08,0],color=TEXT,stroke_width=4)
    beads=VGroup()
    for i in range(12):
        b=Circle(.10 if tally else .12,stroke_width=0,fill_color=GOLD if i<6 else TEAL,fill_opacity=1)
        b.move_to([-4.8+((i%4)-1.5)*(.43 if not small else .32),y+(.65 if sim else (.55 if tally else .35))-(i//4)*(.26 if tally else .36),0]); beads.add(b)
    g=VGroup(bag,rim,beads)
    if sim:
        g.add(label('20 breeders' if small else '10,000 breeders',-4.8,-.75,24),
              label('start p = 0.50',-4.8,-.08,24,GOLD),label('simulated · schematic',-4.8,-3.43,22))
    elif tally:
        g.add(label(f'28 D → p ≈ {P:.3f}',-4.8,-2.42,22,GOLD),
              label(f'30 d → q ≈ {Q:.3f}',-4.8,-2.8,22,TEAL))
    return g


def lock(i, opened=False, color=WHITE):
    x=-1.2+i*1.75; y=2.98
    body=RoundedRectangle(width=.52,height=.42,corner_radius=.06,color=color,stroke_width=2.5,
                          fill_color=color,fill_opacity=.12).move_to([x,y,0])
    hoop=Arc(radius=.18,start_angle=0,angle=PI,color=color,stroke_width=2.5).move_to([x,y+.31,0])
    if opened: hoop.shift(RIGHT*.16)
    g=VGroup(body,hoop,label(['size','migration','mutation','mating','selection'][i],x,3.64,22,color))
    return g


def locks(active=None,all_open=False):
    colors=[BLUE,GREEN,ORANGE,PURPLE,RED]
    return VGroup(*[lock(i,all_open or i==active,colors[i] if all_open or i==active else WHITE) for i in range(5)])


def question():
    return VGroup(label('Combined sample:',2,-2.7,28),
                  label('more or fewer Dd',2,-3.13,32,PURPLE),
                  label('heterozygotes than expected?',2,-3.57,28))


class Counts:
    def __init__(self,hidden=False):
        self.p=Plot((-1.5,6.25,-1.75,1.6),(0,1),(0,16),yticks=[(0,'0'),(8,'8'),(16,'16')])
        self.axes=self.p.parts
        self.axes.add(label('mice',-1.6,2.0,24))
        self.bars=VGroup();self.expected=VGroup();self.values=VGroup();self.names=VGroup();self.gaps=VGroup()
        for i,(x,o,e,c) in enumerate(zip([-.25,2.5,5.25],OBS,EXP,COLS)):
            h=self.p.pt(0,float(e if hidden and i==1 else o))[1]+1.75
            b=Rectangle(width=.75,height=h,stroke_color=c,fill_color=c,fill_opacity=.75).move_to([x-.55,-1.75+h/2,0])
            he=self.p.pt(0,float(e))[1]+1.75
            r=Rectangle(width=.75,height=he,color=WHITE,stroke_width=2).move_to([x+.45,-1.75+he/2,0])
            r=DashedVMobject(r,num_dashes=32)
            self.expected.add(VGroup(r,label(f'{e:.2f}',x+.45,-1.75+he+.26,24,WHITE)))
            self.bars.add(b)
            self.values.add(label('?' if hidden and i==1 else str(o),x-.55,-1.75+h+.27,28,c))
            self.names.add(label(['DD','Dd','dd'][i],x,-2.1,28,c))
            a=self.p.pt(0,float(o))[1];z=self.p.pt(0,float(e))[1]
            self.gaps.add(VGroup(Line([x+1.03,a,0],[x+1.03,z,0],color=RED,stroke_width=4),
                Line([x+.91,a,0],[x+1.15,a,0],color=RED),Line([x+.91,z,0],[x+1.15,z,0],color=RED)))
        if hidden:
            # The question mark occupies the centre of the missing observed bar.
            self.bars[1].set_fill(opacity=0).set_stroke(PURPLE,2)
            self.values[1].move_to([1.95,-.4,0])
        self.legend=VGroup(label('filled: observed',.1,2.75,24),label('dashed: expected',4.3,2.75,24))
        self.all=VGroup(self.axes,self.bars,self.expected,self.values,self.names,self.legend)


def predict_frame():
    c=Counts(hidden=True)
    return VGroup(habitat(tags=True),pool(tally=True),c.all,question())


def gauge():
    p=Plot((-.7,5.8,-3.0,-2.25),(0,11),(0,1))
    g=VGroup(p.parts[0],label('χ²',-1.2,-3,28))
    x=p.pt(5.99,0)[0]
    g.add(Line([x,-3.12,0],[x,-2.7,0],color=WHITE,stroke_width=3),label('5.99 cutoff · df = 2 · prob. 0.05',2.4,-3.48,24))
    xm=p.pt(CHI,0)[0]
    mark=VGroup(Triangle(color=RED,fill_opacity=1).scale(.11).rotate(PI).move_to([xm,-2.8,0]),
                label(f'{CHI:.2f}',xm+.62,-2.78,28,RED))
    return g,mark,p


def simulation(active=None,small=False):
    p=Plot((-1.35,6.1,-2.35,1.65),(0,30),(0,1),xticks=[(0,'0'),(10,'10'),(20,'20'),(30,'30')],
           yticks=[(0,'0'),(.5,'0.5'),(1,'1.0')])
    p.parts.add(label('generation',2.4,-3.05,26),label('allele frequency p',2.35,2.14,28),
                label('computed · simulated',2.4,-3.58,22))
    base=DashedLine(p.pt(0,.5),p.pt(30,.5),color=WHITE,stroke_width=3,dash_length=.13)
    # Baseline label is placed outside the plotting area, in the left population panel.
    g=VGroup(p.parts,base,locks(active),pool(sim=True,small=small))
    return g,p,base


def sim_title(s,color=TEXT):
    return label(s,-4.8,2.15,30,color)


def sim_note(lines,color=TEXT):
    return VGroup(*[label(s,-4.8,1.3-i*.45,24,color) for i,s in enumerate(lines)])


def genotype_inset(vals):
    g=VGroup()
    for x,v,c,name in zip([-5.7,-4.8,-3.9],vals,COLS,['AA','Aa','aa']):
        h=float(v)*2.6
        g.add(Rectangle(width=.55,height=h,stroke_color=c,fill_color=c,fill_opacity=.75).move_to([x,-2.6+h/2,0]),
              label(f'{v:.3f}',x,-2.6+h+.2,22,c),label(name,x,-2.95,24,c))
    return g


class S00Title(TitleCard):
    TITLE='Is This Population Evolving?'
    LESSON='Hardy-Weinberg: The Null Model of Evolution'
    def construct(self):
        world=VGroup(habitat(),pool(),locks())
        for m in world.family_members_with_points():
            m.set_stroke(opacity=m.get_stroke_opacity()*.28)
            m.set_fill(opacity=m.get_fill_opacity()*.28)
        self.add(world)
        t=label(self.TITLE,2.3,.5,42)
        subtitle=label(self.LESSON,2.3,-.25,24)
        for m in (t,subtitle):
            m.add_background_rectangle(color=BG,opacity=.96,buff=.22)
        self.play(FadeIn(t),FadeIn(subtitle),run_time=.5)
        self.wait(1.5)


class S01Question(SpokenScene):
    def construct(self):
        h=habitat();bag=pool();self.add(h,bag,locks())
        opening=VGroup(label('Can genotype counts',2,1.2,38),label('reveal a force at work?',2,.35,38))
        self.add(opening)
        self.at('Dark mice scurry')
        self.play(h[3].animate.shift(RIGHT*.16),run_time=1.6)
        self.at('and light mice')
        self.play(h[6].animate.shift(LEFT*.16),run_time=1.3)
        self.at('Dark coat color is dominant')
        dom=VGroup(mouse().scale(2.2).move_to([2,1.05,0]),label('dominant dark coat',2,-.1,34,GOLD))
        self.play(FadeOut(opening),FadeIn(dom),run_time=.55)
        self.at('Yet many mice')
        light=VGroup(mouse(True).scale(2.2).move_to([2,-1.1,0]),label('light coats remain',2,-2.15,32,TEAL))
        self.play(FadeIn(light),FadeIn(label('18 caught: 16 dark',-4.8,2.62,22)),FadeIn(label('11 caught: 10 light',-4.8,1.03,22)),run_time=.5)
        self.at('Can a table')
        q=VGroup(label('Can genotype counts',2,1.2,38),label('reveal a force at work?',2,.35,38))
        self.play(FadeOut(dom),FadeOut(light),FadeIn(q),run_time=.5)
        self.add(label('Nachman, Hoekstra & D’Agostino, 2003',2,-3.35,22))
        self.finish()


class S02CountAlleles(SpokenScene):
    def construct(self):
        bag=pool()
        self.add(habitat(tags=True),bag,locks())
        title=heading('Table 2 · 29 mice · 58 allele copies')
        self.add(title)
        groups=VGroup()
        for x,o,c,name in zip([-.4,2.4,5.2],OBS,COLS,['DD','Dd','dd']):
            mice=VGroup()
            for j in range(int(o)):
                mice.add(mouse(name=='dd').scale(.54).move_to([x+(j%2-.5)*.62,-.15+(j//2)*.35,0]))
            groups.add(VGroup(mice,label(f'{name}: {o}',x,-.75,32,c),label('light' if name=='dd' else 'dark',x,-1.27,28,c)))
        self.at('researchers genotyped mice')
        self.play(LaggedStart(*[FadeIn(g,shift=RIGHT*.2) for g in groups],lag_ratio=.3),run_time=1.7)
        self.at('Every mouse carrying')
        self.play(Indicate(groups[0][1],color=GOLD),Indicate(groups[1][1],color=PURPLE),run_time=.7)
        self.at('Counting allele copies directly')
        beads=VGroup(*[Dot([x,-1.9,0],radius=.15,color=c) for x,c in [(-.6,GOLD),(1,GOLD),(2.4,GOLD),(3.6,TEAL),(5.1,TEAL)]])
        self.play(FadeIn(beads),run_time=.3)
        self.play(LaggedStart(*[b.animate.move_to([-4.8+(i%3-.8)*.4,-2.1+(i//3)*.3,0]) for i,b in enumerate(beads)],lag_ratio=.12),run_time=1)
        tb=pool(tally=True)
        self.play(Transform(bag[0],tb[0]),Transform(bag[1],tb[1]),Transform(bag[2],tb[2]),FadeOut(beads),FadeIn(label(f'28 D → p ≈ {P:.3f}',-4.8,-2.42,22,GOLD)),FadeIn(label(f'30 d → q ≈ {Q:.3f}',-4.8,-2.8,22,TEAL)),run_time=.4)
        self.at('actually under half')
        self.play(FadeIn(label('dominant allele < 50%',2.4,-2.9,32,GOLD)),run_time=.45)
        self.add(label('computed from Table 2',2.4,-3.5,22))
        self.finish()


class S03PredictSetup(SpokenScene):
    def construct(self):
        h=habitat(tags=True);self.add(h,pool(tally=True))
        c=Counts(hidden=True);self.add(c.axes,c.names,c.legend)
        self.at('Treat Hardy')
        self.play(LaggedStart(*[Create(g[0]) for g in c.expected],lag_ratio=.15),run_time=1.2)
        self.at('null hypothesis')
        self.play(FadeIn(VGroup(*[g[1] for g in c.expected])),run_time=.5)
        self.at('Assume nothing is acting')
        self.play(GrowFromEdge(c.bars[0],DOWN),GrowFromEdge(c.bars[2],DOWN),FadeIn(c.values[0]),FadeIn(c.values[2]),run_time=.7)
        self.at('Selection by predators')
        # Both habitats light up RED: selection acts in each, favouring the matching coat.
        self.play(h[2].animate.set_stroke(RED,width=4),h[5].animate.set_stroke(RED,width=4),run_time=.5)
        self.at('Will the combined sample')
        self.play(h[2].animate.set_stroke(GREY,width=4),h[5].animate.set_stroke('#D9D0B7',width=4),
                  FadeIn(c.bars[1]),FadeIn(c.values[1]),FadeIn(question()),run_time=.6)
        self.finish()


class S04Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.add(predict_frame())
        self.wait(5)


class S05Reveal(SpokenScene):
    def construct(self):
        self.add(habitat(tags=True),pool(tally=True))
        c=Counts(hidden=True);self.add(c.all,question())
        q=self.mobjects[-1]
        self.at('Fewer')
        target=Counts()
        self.play(Transform(c.bars[1],target.bars[1]),Transform(c.values[1],target.values[1]),FadeOut(q),run_time=.65)
        self.at('observed heterozygotes')
        self.play(Create(c.gaps[1]),run_time=.5)
        self.at('turns those gaps')
        self.play(Create(c.gaps[0]),Create(c.gaps[2]),run_time=.5)
        f=label('χ² = Σ(o − e)²/e',2.4,-2.65,30)
        terms=label(' + '.join(f'{v:.2f}' for v in TERMS)+f' = {CHI:.2f}',2.4,-3.3,28,RED)
        self.play(FadeIn(f),FadeIn(terms),run_time=.5)
        self.at('On the formula sheet')
        ga,marker,_=gauge()
        self.play(FadeOut(f),FadeOut(terms),FadeIn(ga),run_time=.5)
        self.at('the value clears the cutoff')
        self.play(FadeIn(marker,shift=LEFT*1.2),run_time=.65)
        self.at('rejecting the null hypothesis')
        self.play(FadeOut(c.legend),run_time=.25)
        self.play(FadeIn(label('9.95 → reject equilibrium',2.4,2.75,30,RED)),run_time=.35)
        self.finish()


class S06Caveat(SpokenScene):
    def construct(self):
        h=habitat(tags=True);self.add(h,pool(tally=True))
        c=Counts();ga,marker,gp=gauge();self.add(c.all,c.gaps,ga,marker)
        self.at('Read that verdict carefully')
        self.play(FadeOut(c.all),FadeOut(c.gaps),run_time=.5)
        # Keep the gauge; its second marker now has ample room for the paper's caveat.
        comparison=VGroup(label('Formula-sheet calculation',2.3,2.4,30),label(f'χ² = {CHI:.2f} → reject',2.3,1.7,34,RED))
        self.play(FadeIn(comparison),run_time=.5)
        self.at('The authors reported')
        paper=VGroup(label('Authors reported',2.3,.55,30),label('χ² = 4.89 · probability 0.087',2.3,-.12,28),label('shortfall “slight”',2.3,-.75,28))
        x=gp.pt(4.89,0)[0]
        pm=VGroup(Triangle(color=WHITE,fill_opacity=1).scale(.1).rotate(PI).move_to([x,-2.8,0]),label('4.89',x,-2.35,24))
        self.play(FadeIn(paper),FadeIn(pm),run_time=.6)
        self.at('the verdict is not firm')
        caveat=label('verdict not firm',2.3,-1.55,34)
        self.play(FadeIn(caveat),run_time=.5)
        self.at('opposite selection across the habitats')
        self.play(h[2].animate.set_stroke(RED,width=4),h[5].animate.set_stroke(RED,width=4),Transform(comparison,VGroup(label('dark favoured on lava',2.3,2.4,30,RED),label('light favoured on rock',2.3,1.7,30,RED))),run_time=.6)
        self.at('Mitochondrial DNA')
        dna=VGroup(label('mtDNA: no evidence of',2.3,.55,28),label('separate breeding groups',2.3,-.12,28))
        bridge=DoubleArrow([-6.55,.15,0],[-6.55,2.1,0],color=WHITE,buff=0,tip_length=.12)
        self.play(FadeOut(paper),FadeOut(caveat),FadeIn(dna),GrowFromCenter(bridge),run_time=.6)
        self.finish()


class S07GuidingIdea(SpokenScene):
    def construct(self):
        g,p,base=simulation();self.add(g)
        self.at('equilibrium is a yardstick')
        t=sim_title('The yardstick')
        self.play(FadeIn(t),run_time=.5)
        self.at('Even failing to reject')
        note=sim_note(['Fail to reject:', 'never proof that','nothing is acting'])
        self.play(FadeIn(note),run_time=.5)
        self.at('To see what each force does')
        self.play(FadeOut(note),FadeIn(sim_note(['p = 0.50 baseline','all 5 locks shut'])),run_time=.6)
        self.at('open the five locks')
        self.play(Indicate(g[2],color=WHITE,scale_factor=1.03),run_time=.65)
        self.finish()


class S08Drift(SpokenScene):
    def construct(self):
        g,p,base=simulation();ytitle=sim_title('The yardstick');ynote=sim_note(['p = 0.50 baseline','all 5 locks shut'])
        self.add(g,ytitle,ynote)
        self.at('Unlock population size first')
        self.play(Transform(g[2],locks(0)),FadeOut(ynote),FadeOut(ytitle),run_time=.6)
        self.at('shrinking to a tiny group')
        smallpool=pool(sim=True,small=True)
        self.play(ReplacementTransform(g[3],smallpool),run_time=.7)
        note=sim_note(['20 breeders','40 allele copies'],BLUE)
        self.play(FadeIn(note),run_time=.4)
        curves=VGroup(*[p.curve(DRIFT[f'run{i}'],BLUE,width=3) for i in range(1,6)])
        self.at('Chance sampling of eggs and sperm')
        self.play(LaggedStart(*[Create(c) for c in curves],lag_ratio=.12),run_time=4.5)
        self.at('That random wandering')
        self.play(FadeIn(sim_title('Genetic drift',BLUE)),Transform(g[0][-1],label('computed · simulated · fixed seed · 5 runs',2.4,-3.58,22,BLUE)),run_time=.5)
        self.at('alleles can vanish completely')
        zero=Dot(p.pt(22,0),radius=.08,color=BLUE)
        self.play(FadeIn(zero),FadeOut(note),FadeIn(sim_note(['gen 30 range:','0.000 to 0.875','0.000 at gen 22'],BLUE)),run_time=.5)
        self.finish()


class S09GeneFlow(SpokenScene):
    def construct(self):
        g,p,base=simulation(0,small=True);cs=VGroup(*[p.curve(DRIFT[f'run{i}'],BLUE,width=3) for i in range(1,6)])
        self.add(g,cs)
        self.at('Shut size again')
        self.play(FadeOut(cs),Transform(g[2],locks()),Transform(g[3],pool(sim=True)),run_time=.6)
        self.at('unlock migration')
        self.play(Transform(g[2],locks(1)),run_time=.5)
        note=sim_note(['10% migrants/gen','source p = 0.90'],GREEN)
        pouch=RoundedRectangle(width=2.7,height=.65,corner_radius=.15,color=GREEN).move_to([-4.8,2.35,0])
        pouch_tag=label('neighbouring population',-4.8,3.0,22,GREEN)
        migrants=VGroup(*[Dot([-5.4+i*.4,2.35,0],radius=.11,color=GREEN) for i in range(4)])
        self.at('Every generation')
        self.play(FadeIn(note),Create(pouch),FadeIn(pouch_tag),FadeIn(migrants),run_time=.6)
        self.at('newcomers arrive')
        self.play(*[b.animate.move_to([-5.4+i*.4,-1.5,0]) for i,b in enumerate(migrants)],run_time=1.4)
        target=DashedLine(p.pt(0,.9),p.pt(30,.9),color=GREEN,stroke_width=2,dash_length=.12)
        curve=p.curve(FLOW,GREEN)
        self.play(Create(target),Create(curve),run_time=2)
        self.at('That gene flow')
        self.play(FadeOut(pouch),FadeOut(pouch_tag),FadeOut(migrants),run_time=.3)
        self.play(FadeIn(sim_title('Gene flow',GREEN)),run_time=.35)
        self.at('smoothly toward')
        vals=label(f'gen 10: {FLOW[10]:.3f}     gen 30: {FLOW[30]:.3f}',2.5,-1.65,26,GREEN)
        self.play(FadeIn(vals),run_time=.5)
        self.finish()


class S10Mutation(SpokenScene):
    def construct(self):
        g,p,base=simulation(1);old=p.curve(FLOW,GREEN);self.add(g,old)
        self.at('unlock mutation')
        self.play(FadeOut(old),Transform(g[2],locks(2)),run_time=.6)
        note=sim_note(['A → a','0.001 / copy / gen'],ORANGE)
        self.at('random copying errors')
        self.play(FadeIn(note),run_time=.5)
        bead=g[3][2][0]
        self.play(bead.animate.set_fill(ORANGE),run_time=.4)
        self.at('convert one allele into another')
        self.play(bead.animate.set_fill(TEAL),run_time=.6)
        self.at('Even with a boosted rate')
        self.play(FadeIn(sim_title('Mutation',ORANGE)),Transform(g[0][-1],label('computed · simulated · exaggerated rate',2.4,-3.58,22,ORANGE)),run_time=.5)
        curve=p.curve(MUT,ORANGE)
        self.play(Create(curve),run_time=1.8)
        self.at('p nudges downward slowly')
        self.play(FadeIn(label(f'gen 10: {MUT[10]:.3f}    gen 30: {MUT[30]:.3f}',2.4,-1.5,26,ORANGE)),run_time=.5)
        self.at('Real mutation rates')
        self.play(FadeIn(label('real rates far lower',2.4,-.85,28,ORANGE)),run_time=.5)
        self.finish()


class S11Nonrandom(SpokenScene):
    def construct(self):
        g,p,base=simulation(2);old=p.curve(MUT,ORANGE);self.add(g,old)
        self.at('unlock random mating')
        self.play(FadeOut(old),Transform(g[2],locks(3)),run_time=.6)
        self.at('letting individuals pair')
        title=sim_title('Like with like',PURPLE);note=sim_note(['50% matching','genotypes'],PURPLE)
        self.play(FadeIn(title),FadeIn(note),run_time=.5)
        inset=genotype_inset(ASSORT[0])
        self.play(g[3][2].animate.set_opacity(0),FadeOut(g[3][4]),FadeIn(inset),run_time=.6)
        self.at('Watch the line')
        line=p.curve(np.full(31,.5),PURPLE,width=5)
        self.play(Create(line),run_time=1)
        self.at('P stays flat')
        self.play(FadeIn(label('p = 0.500',2.4,.2,36,GOLD)),run_time=.5)
        self.at('is the odd lockout')
        self.play(Transform(title,sim_title('Non-random',PURPLE)),run_time=.5)
        self.at('It lowers heterozygotes')
        self.play(Transform(inset,genotype_inset(ASSORT[-1])),run_time=1.3)
        self.at('without adding or removing')
        self.play(FadeIn(label('same allele copies',2.4,-1.3,32)),FadeIn(label('Aa ↓ · homozygotes ↑',2.4,-1.95,28,PURPLE)),run_time=.5)
        self.finish()


class S12Selection(SpokenScene):
    def construct(self):
        g,p,base=simulation(3);old=p.curve(np.full(31,.5),PURPLE,width=5);self.add(g,old)
        self.at('unlock natural selection')
        self.play(FadeOut(old),Transform(g[2],locks(4)),run_time=.6)
        note=sim_note(['aa relative','fitness 0.70'],RED)
        self.at('giving homozygous recessives')
        self.play(FadeIn(note),run_time=.5)
        pair=VGroup(chip('aa',TEAL,size=30).move_to([-4.8,2.25,0]),Arrow([-4.8,1.85,0],[-4.8,1.45,0],color=RED,buff=0))
        self.at('lower survival and reproduction')
        self.play(FadeIn(pair),g[3][2][10].animate.set_opacity(.15),g[3][2][11].animate.set_opacity(.15),run_time=.7)
        early=p.curve(SEL,RED,end=10)
        late=p.curve(SEL,RED,start=10)
        self.at('At first')
        self.play(Create(early),run_time=1.5)
        val=label(f'first 10: +{SEL[10]-.5:.3f}',2.4,-1.25,28,RED)
        self.play(FadeIn(val),run_time=.5)
        self.at('Then the climb slows')
        self.play(Create(late),run_time=1.8)
        self.play(Transform(val,label(f'last 10: +{SEL[30]-SEL[20]:.3f}',2.4,-1.25,28,RED)),run_time=.4)
        self.at('Once the recessive allele becomes rare')
        self.play(FadeOut(pair),FadeIn(sim_title('Natural selection',RED)),FadeIn(label(f'gen 10: {SEL[10]:.3f}    gen 30: {SEL[30]:.3f}',2.4,-1.85,26,RED)),run_time=.5)
        self.at('most remaining copies hide inside heterozygotes')
        self.play(Transform(note,sim_note(['most a copies','hide in Aa'],PURPLE)),run_time=.5)
        self.at('where selection spares them')
        aa=VGroup(chip('Aa',PURPLE,size=36).move_to([2.4,.35,0]))
        self.play(FadeIn(aa),run_time=.5)
        self.finish()


class S13Idea(SpokenScene):
    def construct(self):
        g,p,base=simulation(4);sel=p.curve(SEL,RED);self.add(g,sel,sim_title('The yardstick'))
        self.at('Equilibrium is the quiet baseline')
        self.play(Indicate(base,color=WHITE,scale_factor=1.015),run_time=.7)
        self.at('Departures point to forces at work')
        curves=VGroup(*[p.curve(DRIFT[f'run{i}'],BLUE,width=2.2).set_stroke(opacity=.65) for i in range(1,6)],
             p.curve(FLOW,GREEN,width=11).set_stroke(opacity=.5),p.curve(MUT,ORANGE),p.curve(np.full(31,.5),PURPLE,width=4))
        # Gene flow and selection nearly coincide; the GREEN band sits under the RED line so both show.
        self.play(FadeIn(curves),Transform(g[2],locks(all_open=True)),run_time=.9)
        self.bring_to_front(sel)
        self.play(FadeIn(sim_note(['departures flag','forces at work'])),FadeIn(label('Aa ↓ · p flat',4.4,-1.5,28,PURPLE)),run_time=.5)
        self.at('tracking allele shares across generations')
        self.play(Transform(g[0][-1],label('Track allele shares to test evolution',2.4,-3.58,28)),run_time=.5)
        self.finish()


class S14End(EndCard):
    LINE='Equilibrium is the yardstick; departures point to forces at work.'
