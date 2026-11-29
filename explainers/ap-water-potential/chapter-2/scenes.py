"""Measuring a Potato — chapter 2.

The shared colour map is in ../CHAPTERS.md. Plot.pt follows the affine plotting
helper in ap-chi-square/scenes.py; all statistics use the supplied simulated
means and error widths. The displayed crossing is the OLS crossing rounded to
0.01 M, and the bath calculation explicitly uses that reading. Organisms,
beakers, flow cartoons and the qualitative pressure gauge are schematic.
"""
from bp_style import *

BLUE = '#4DA6FF'
ORANGE = '#F28C38'
GREEN = '#4FD18B'
RED = '#E85D5D'
TEAL = '#3FB8C0'
GOLD = '#D4A843'
WHITE = '#FFFFFF'
BG = '#0F1726'
# NarratedScene reads its module's BG during construction.
import kx_manim as _kx
_kx.BG = BG
C = np.array([0., .1, .2, .3, .4, .5, .6, .8])
MEAN = np.array([9.56, 7.02, 2.68, -2.38, -4.62, -7.50, -12.50, -19.64])
ERR = np.array([.70, .75, 1.33, 1.22, .60, 1.18, .72, 1.13])
SLOPE, INTERCEPT = np.polyfit(C, MEAN, 1)
CROSSING = -INTERCEPT / SLOPE
READING = round(float(CROSSING), 2)
R, TEMP_C = .0831, 22
TEMP_K = TEMP_C + 273


def psi_s(c, i=1., temp_c=TEMP_C):
    return -i * c * R * (temp_c + 273)


def psi(c, pressure=0., i=1., temp_c=TEMP_C):
    return pressure + psi_s(c, i, temp_c)


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def symbol(sub='', color=WHITE, size=38):
    main = T('Ψ', size, color)
    if not sub:
        return VGroup(main)
    small = T(sub, max(22, size*.58), color)
    small.next_to(main, RIGHT, buff=.09).shift(DOWN*.15)
    return VGroup(main, small)


def formula_total(size=36):
    return VGroup(symbol('', WHITE, size), T('=', size),
                  symbol('P', GREEN, size), T('+', size),
                  symbol('S', ORANGE, size)).arrange(RIGHT, buff=.16)


def formula_solute(size=40):
    return VGroup(symbol('S', ORANGE, size), T('= −', size),
                  T('i', size, ORANGE), T('C', size, ORANGE),
                  T('R', size), T('T', size)).arrange(RIGHT, buff=.13)


def core(x=0, y=0, h=1.1, w=.4):
    body = RoundedRectangle(width=w, height=h, corner_radius=.12,
                            color=GOLD, fill_color=GOLD, fill_opacity=.6)
    cap = Ellipse(width=w, height=.15, color=GOLD, fill_color=GOLD, fill_opacity=.9)
    cap.move_to(body.get_top()+DOWN*.07)
    return VGroup(body, cap).move_to([x,y,0])


def potato(x=-4.85, y=2.05):
    body = Ellipse(width=2.05, height=1.05, color=GOLD, fill_color=GOLD, fill_opacity=.4)
    eyes = VGroup(*[Dot([a,b,0], radius=.035, color=GOLD)
                    for a,b in [(-.5,.1),(-.1,-.2),(.35,.15),(.65,-.1)]])
    borer = VGroup(Rectangle(width=.22,height=.85,color=TEXT),
                   Line([-.3,.42,0],[.3,.42,0],color=TEXT)).rotate(-.5).shift(RIGHT*1.3)
    return VGroup(body,eyes,borer).move_to([x,y,0])


def scale(readout='2.00 g'):
    base = RoundedRectangle(width=2.8,height=1.05,corner_radius=.14,
                            color=TEXT,fill_color=TEXT,fill_opacity=.07).move_to([-4.85,.25,0])
    tray = Line([-6.35,.9,0],[-3.35,.9,0],color=TEXT,stroke_width=5)
    display = label(readout,-4.85,.25,32,WHITE,True)
    return VGroup(base,tray,display)


def beaker(c, x, y, w=1., h=1.3, show_core=False, caption=True, drift=False):
    glass = VMobject(color=TEXT,stroke_width=2.5).set_points_as_corners([
        [-w/2,h/2,0],[-w/2,-h/2,0],[w/2,-h/2,0],[w/2,h/2,0]])
    water = Rectangle(width=w-.08,height=h*.67,stroke_width=0,
                      fill_color=BLUE,fill_opacity=.17).move_to([0,-h*.13,0])
    level = Line([-w/2+.05,h*.2,0],[w/2-.05,h*.2,0],color=BLUE,stroke_width=2)
    dots = VGroup()
    count = int(round(c*20))
    for j in range(count):
        px = -.34*w+(j%4)*.22*w
        py = -.36*h+(j//4)*.12*h
        d = Dot([px,py,0],radius=.025,color=ORANGE)
        dots.add(d)
    g=VGroup(water,glass,level,dots)
    if show_core:
        g.add(VGroup(*[core((j-2)*w*.13,-.12*h,h*.45,w*.1) for j in range(5)]))
    if caption:
        g.add(label(f'{c:.1f}',0,-h/2-.3,26,ORANGE,True))
    g.move_to([x,y,0])
    # Gentle water-level shimmer only; centres and all labels stay fixed.
    if drift:
        base=level.get_center().copy()
        clock=[0.]
        def shimmer(m,dt):
            clock[0]+=dt
            m.move_to(base+UP*.018*np.sin(clock[0]*1.7))
        level.add_updater(shimmer)
    return g


def baths(cores=False):
    return VGroup(*[beaker(c,-1.25+j*1.02,-1.75,w=.78,h=1.45,
                           show_core=cores,drift=True) for j,c in enumerate(C)])


def lab(readout='2.00 g', bath_pair=(.2,.3), cores=False):
    p=potato()
    s=scale(readout)
    bs=VGroup(*[beaker(c,-5.7+j*1.7,-2.0,w=1.25,h=1.3,
                        show_core=cores,drift=True) for j,c in enumerate(bath_pair)])
    tag=label('schematic',-4.85,-3.35,24)
    return VGroup(p,s,bs,tag)


def title_line(s):
    return label(s,2.15,3.15,34)


def data_rows():
    rows=VGroup()
    for j,(c,m) in enumerate(zip(C,MEAN)):
        col=j//4; k=j%4
        rows.add(label(f'{c:.1f} M   {m:+.2f}%'.replace('-', '−'),
                       .1+col*4.05,.5-k*.82,28,GOLD,True))
    return rows


class Plot:
    """House-look axes with explicit, data-derived affine coordinates."""
    def __init__(self, box=(-1.65,5.85,-2.35,2.05), axes_labels=True):
        self.x0,self.x1,self.y0,self.y1=box
        self.xr,self.yr=(0,.8),(-25,15)
        self.axes=VGroup(Line(self.pt(0,-25),self.pt(.8,-25),color=TEXT),
                         Line(self.pt(0,-25),self.pt(0,15),color=TEXT))
        for v in np.arange(0,.81,.2):
            p=self.pt(v,-25)
            self.axes.add(Line(p,p+DOWN*.09,color=TEXT),label(f'{v:.1f}',p[0],p[1]-.3,24))
        for v in range(-25,16,5):
            p=self.pt(0,v)
            self.axes.add(Line(p,p+LEFT*.09,color=TEXT),
                          label(str(v).replace('-', '−'),p[0]-.45,p[1],24))
        self.zero=DashedLine(self.pt(0,0),self.pt(.8,0),color=WHITE,
                             stroke_width=2,dash_length=.13)
        self.titles=VGroup()
        if axes_labels:
            self.titles.add(label('sucrose molarity (M)',(self.x0+self.x1)/2,self.y0-.71,28),
                            label('mean mass change (%)',(self.x0+self.x1)/2,self.y1+.56,28))
        self.dots=VGroup(*[Dot(self.pt(c,m),radius=.075,color=GOLD) for c,m in zip(C,MEAN)])
        self.errors=VGroup()
        for c,m,e in zip(C,MEAN,ERR):
            hi,lo=self.pt(c,m+e),self.pt(c,m-e)
            self.errors.add(VGroup(Line(lo,hi,color=GOLD,stroke_width=3),
                Line(hi+LEFT*.09,hi+RIGHT*.09,color=GOLD,stroke_width=3),
                Line(lo+LEFT*.09,lo+RIGHT*.09,color=GOLD,stroke_width=3)))
        self.line=Line(self.pt(0,INTERCEPT),self.pt(.8,SLOPE*.8+INTERCEPT),color=GOLD,stroke_width=3)
        self.meta=label('computed · simulated data',2.1,3.27,26,GOLD)
        self.base=VGroup(self.axes,self.zero,self.titles,self.dots,self.meta)
        self.all=VGroup(self.base,self.errors,self.line)

    def pt(self,x,y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0),0.])


def graph_notes():
    return VGroup(label('±2 × SE (n = 5)',3.95,1.82,28,GOLD),
                  label('straight line: teaching simplification',1.9,-3.55,24))


def prediction():
    l=lab(readout='2.19 g',cores=True)
    l[0].shift(UP*.7)
    l.add(core(-4.85,1.55,.95,.4))
    p=Plot()
    p.meta.move_to([2.1,3.55,0])
    p.titles[1].move_to([2.1,2.45,0])
    # One-line question between the tag and the y-axis title, so both stay on screen.
    question=label('Predict: where will the line cross 0%?',2.1,3.0,30)
    ghost=DashedLine(p.line.get_start(),p.line.get_end(),color=GOLD,
                     stroke_width=2,dash_length=.1).set_opacity(.28)
    rings=VGroup(*[Circle(radius=.15,color=WHITE,stroke_width=2).move_to(p.pt(C[j],MEAN[j])) for j in (2,3)])
    q=label('?',p.pt(CROSSING,0)[0],p.pt(CROSSING,0)[1]+.38,34,WHITE)
    detail=VGroup(label('0.2 M: +2.68 ± 1.33%',-4.85,-.6,28,GOLD),
                  label('0.3 M: −2.38 ± 1.22%',-4.85,-1.08,28,GOLD))
    # Replace paired baths with lower, shorter baths to reserve these annotation rows.
    l.remove(l[2]);l.add(VGroup(beaker(.2,-5.7,-2.15,w=1.25,h=1.25,show_core=True),
                               beaker(.3,-4,-2.15,w=1.25,h=1.25,show_core=True)))
    return l,p,ghost,rings,q,question,detail


def crossing_frame():
    p=Plot()
    p.meta.move_to([2.1,3.45,0])
    ring=Circle(radius=.15,color=WHITE,stroke_width=3).move_to(p.pt(CROSSING,0))
    reading=label(f'{READING:.2f} M',p.pt(CROSSING,0)[0]+1.05,p.pt(CROSSING,0)[1]+.43,34,WHITE)
    interp=label('interpolation',3.95,1.65,28)
    eq=VGroup(symbol('tissue',WHITE,34),T('=',34),symbol('bath',WHITE,34)).arrange(RIGHT,buff=.2).move_to([2.25,-3.55,0])
    b=beaker(READING,-4.85,-.3,w=2.5,h=3.65,caption=False,show_core=False,drift=True)
    c=core(-4.85,-.4,1.8,.65)
    arrows=VGroup(Arrow([-6.22,-.05,0],[-5.25,-.05,0],color=BLUE,buff=.08),
                  Arrow([-5.25,-.8,0],[-6.22,-.8,0],color=BLUE,buff=.08))
    stage=VGroup(b,c,label(f'{READING:.2f} M',-4.85,2.05,34,WHITE),
                 label('schematic',-4.85,-3.38,24))
    flow=label('equal flow both ways\nzero net',-4.85,-2.75,26,BLUE)
    return p,ring,reading,interp,eq,stage,arrows,flow


def plant(x=-4.85,y=-.2,w=2.5,h=3.8,full=False):
    wall=RoundedRectangle(width=w,height=h,corner_radius=.24,color=GREEN,stroke_width=6,
                          fill_color=GOLD,fill_opacity=.18).move_to([x,y,0])
    membrane=RoundedRectangle(width=w-.2,height=h-.2,corner_radius=.22,color=GOLD,stroke_width=2).move_to(wall)
    vac=RoundedRectangle(width=w*(.76 if full else .43),height=h*(.81 if full else .53),
                         corner_radius=.3,color=BLUE,fill_color=BLUE,fill_opacity=.28).move_to(wall)
    return VGroup(wall,membrane,vac)


def flow_arrows(x=-4.85, y=-.2, equal=False):
    left=Arrow([x-1.85,y+.35,0],[x-1.05,y+.35,0],color=BLUE,buff=.04,stroke_width=4)
    right=Arrow([x+1.85,y-.35,0],[x+1.05,y-.35,0],color=BLUE,buff=.04,stroke_width=4)
    g=VGroup(left,right)
    if equal:
        g.add(Arrow([x-1.05,y-.35,0],[x-1.85,y-.35,0],color=BLUE,buff=.04,stroke_width=4),
              Arrow([x+1.05,y+.35,0],[x+1.85,y+.35,0],color=BLUE,buff=.04,stroke_width=4))
    return g


def vacuole(x=0,y=0,r=.7):
    centre=Circle(radius=r,color=TEAL,fill_color=BLUE,fill_opacity=.27,stroke_width=4)
    arms=VGroup()
    for a in np.arange(0,2*np.pi,np.pi/3):
        direction=np.array([np.cos(a),np.sin(a),0])
        arms.add(Line(direction*r,direction*r*1.7,color=TEAL,stroke_width=7))
    return VGroup(arms,centre).move_to([x,y,0])


def paramecium(x=-4.85,y=-.2,w=2.65,h=4.2):
    body=Ellipse(width=w,height=h,color=WHITE,stroke_width=3,fill_color=BLUE,fill_opacity=.07).move_to([x,y,0])
    cilia=VGroup()
    for a in np.linspace(0,2*np.pi,22,endpoint=False):
        p=np.array([x+w/2*np.cos(a),y+h/2*np.sin(a),0])
        cilia.add(Line(p,p+np.array([np.cos(a),np.sin(a),0])*.16,color=WHITE,stroke_width=1.5))
    vac=vacuole(x,y+.75,.36)
    return VGroup(body,cilia,vac)


def organism_stage(kind='para', full=True):
    dish=RoundedRectangle(width=3.55,height=5.2,corner_radius=.32,color=BLUE,
                           fill_color=BLUE,fill_opacity=.06).move_to([-4.85,-.2,0])
    obj=plant(full=full) if kind=='plant' else paramecium()
    return VGroup(dish,obj,label('fresh water',-4.85,2.85,30,BLUE),
                  label('schematic',-4.85,-3.35,24))


def zoom_frame():
    stage=organism_stage()
    v=vacuole(2.1,.15,1.1)
    title=label('contractile vacuole',2.1,3.05,34,TEAL)
    tag=label('schematic',2.1,-3.35,24)
    return stage,v,title,tag


def plant_final():
    stage=organism_stage('plant')
    balance=label('water gains = water losses',2.1,2.85,32,WHITE)
    gauge=VGroup(Line([1,-1.8,0],[1,1.55,0],color=GREEN,stroke_width=4),
                 Triangle(color=GREEN,fill_opacity=1).scale(.13).move_to([1,1.65,0]),
                 symbol('P',GREEN,38).move_to([2.1,1.45,0]),
                 label('rising turgor',3.15,.25,34,GREEN),
                 label('no net inflow',3.15,-.65,30,BLUE),
                 label('no ATP to bail',2.1,-2.65,30))
    arrows=flow_arrows(equal=True)
    return stage,balance,gauge,arrows


class S00Title(TitleCard):
    TITLE = 'Measuring a Potato'
    LESSON = 'Water Potential and Osmoregulation'
    def construct(self):
        self.camera.background_color=BG
        world=lab(readout='— g')
        # Same two dishes s01 opens on, so the cut into s01 does not jump.
        self.add(world)
        title=label(self.TITLE,2.1,1.75,46)
        lesson=label(self.LESSON,2.1,.75,26)
        self.play(FadeIn(title),FadeIn(lesson),run_time=.5)
        self.wait(max(.1,self.narration_s-.5))


class S01Question(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        l=lab(readout='— g')
        self.add(l)
        question=label('Measure potato Ψ\nwith a scale?',2.1,1.65,44)
        self.at('How could a kitchen scale')
        self.play(FadeIn(question),run_time=.55)
        self.at('Two dishes')
        self.play(Indicate(l[2],color=BLUE,scale_factor=1.04),run_time=.7)
        self.at('Pinning down a number')
        row=baths()
        self.play(ReplacementTransform(l[2],row),run_time=.9)
        self.play(FadeIn(label('sucrose (M)',2.1,-3.25,28,ORANGE)),run_time=.35)
        self.finish()


class S02Setup(SpokenScene):
    def construct(self):
        l=lab(readout='— g');row=baths()
        self.add(l[0],l[1],l[3],row,label('sucrose (M)',2.1,-3.25,28,ORANGE))
        rows=VGroup(*[label(t,2.1,y,30) for t,y in [
            ('IV: sucrose (0.0–0.8 M)',2.85),('DV: % mass change',2.15),
            ('Control: 0.0 M water',1.45),('Constants: potato, size, 22 °C',.75)]])
        cs=VGroup(*[core(-5.6+j*.38,1.5,.75,.27) for j in range(5)])
        towel=Rectangle(width=2.8,height=.18,stroke_color=WHITE,fill_color=WHITE,fill_opacity=.3).move_to([-4.85,1.1,0])
        self.at('Cut uniform cores')
        self.play(Transform(l[0],cs),FadeIn(rows[3]),run_time=.8)
        self.at('blot them')
        self.play(FadeIn(towel),l[0].animate.shift(DOWN*.25),run_time=.45)
        self.at('record each starting mass')
        self.play(FadeOut(towel),Transform(l[0],core(-4.85,1.35,.75,.27)),
                  Transform(l[1][2],label('2.00 g',-4.85,.25,32,WHITE,True)),
                  FadeIn(rows[1]),run_time=.65)
        self.at('Place five random cores')
        filled=baths(cores=True)
        self.play(ReplacementTransform(row,filled),FadeIn(rows[0]),run_time=.85)
        n=label('n = 5 per bath',2.1,-.4,28,GOLD)
        temp=label(f'{TEMP_C} °C',-4.85,-1.4,36)
        self.play(FadeIn(n),FadeIn(temp),run_time=.35)
        self.at('Distilled water')
        ring=SurroundingRectangle(filled[0],color=WHITE,buff=.1)
        control=label('control',-1.25,-3.3,28,WHITE)
        self.play(Create(ring),FadeIn(control),FadeIn(rows[2]),run_time=.5)
        self.at('Keeping other factors constant')
        self.play(Indicate(rows[3],color=TEXT,scale_factor=1.02),run_time=.65)
        self.finish()


class S03PercentChange(SpokenScene):
    def construct(self):
        l=lab(bath_pair=(0.,.8),cores=True)
        l[0].shift(UP*.7)
        # Carry s02's fair-test card until the table replaces it.
        card=VGroup(*[label(t,2.1,y,30) for t,y in [
            ('IV: sucrose (0.0–0.8 M)',2.85),('DV: % mass change',2.15),
            ('Control: 0.0 M water',1.45),('Constants: potato, size, 22 °C',.75)]])
        self.add(l,card)
        lifted=core(-5.7,-1.45,.95,.4)
        towel=Rectangle(width=2.7,height=.16,color=WHITE,fill_opacity=.25).move_to([-4.85,1.1,0])
        self.at('After soaking')
        self.add(lifted)
        self.play(lifted.animate.move_to([-4.85,1.55,0]),run_time=.8)
        self.at('blot and weigh')
        self.play(FadeIn(towel),run_time=.3)
        self.play(FadeOut(towel),Transform(l[1][2],label('2.19 g',-4.85,.25,32,WHITE,True)),run_time=.45)
        self.at('Convert each shift')
        example=label(f'2.00 g → 2.19 g = +{100*(2.19-2)/2:.1f}%',2.1,2.95,34,GOLD)
        form=label('100 × (final − start) ÷ start',2.1,2.15,30)
        head=label('simulated data',2.1,1.45,26,GOLD)
        self.play(FadeOut(card),run_time=.25)
        self.play(FadeIn(example),run_time=.4)
        self.play(FadeIn(form),FadeIn(head),run_time=.45)
        table=data_rows()
        self.play(LaggedStart(*[FadeIn(t) for t in table],lag_ratio=.12),run_time=1.45)
        self.at('Positive change')
        arrow=Arrow([-7.0,-1.75,0],[-5.95,-1.75,0],color=BLUE,buff=0,stroke_width=6)
        note=label('water in',-5.85,-.75,28,BLUE)
        self.play(FadeIn(note),GrowArrow(arrow),run_time=.55)
        self.at('Negative change')
        out=Arrow([-3.75,-1.75,0],[-2.7,-1.75,0],color=BLUE,buff=0,stroke_width=6)
        self.play(FadeIn(label('water out',-3.55,-.75,28,BLUE)),GrowArrow(out),run_time=.55)
        self.finish()


class S04AxesPoints(SpokenScene):
    def construct(self):
        l=lab(readout='2.19 g',bath_pair=(0.,.8),cores=True);p=Plot()
        l[0].shift(UP*.7)
        lifted=core(-4.85,1.55,.95,.4)
        table=data_rows()
        oldhead=VGroup(label('2.00 g → 2.19 g = +9.5%',2.1,2.95,34,GOLD),
                      label('100 × (final − start) ÷ start',2.1,2.15,30),
                      label('simulated data',2.1,1.45,26,GOLD))
        self.add(l,lifted,table,oldhead)
        self.at('Now graph simulated data')
        self.play(FadeOut(oldhead),run_time=.25)
        self.play(LaggedStart(*[ReplacementTransform(row,dot) for row,dot in zip(table,p.dots)],
                              lag_ratio=.06),Create(p.axes),Create(p.zero),FadeIn(p.meta),run_time=.85)
        self.at('both variables are continuous')
        note=label('continuous variables',-4.85,-.72,25)
        self.play(FadeIn(note),run_time=.4)
        self.at('Place sucrose molarity')
        self.play(FadeIn(p.titles[0]),run_time=.5)
        self.at('mean percent mass change')
        self.play(FadeIn(p.titles[1]),run_time=.5)
        self.at('Give both axes clear units')
        self.play(Indicate(p.titles,color=TEXT,scale_factor=1.02),run_time=.6)
        self.finish()


class S05ErrorBars(SpokenScene):
    def construct(self):
        l=lab(readout='2.19 g',bath_pair=(0.,.8),cores=True);p=Plot();notes=graph_notes()
        l[0].shift(UP*.7)
        self.add(l,core(-4.85,1.55,.95,.4),p.base)
        self.at('Add error bars')
        self.play(LaggedStart(*[Create(e) for e in p.errors],lag_ratio=.1),run_time=1.25)
        self.play(FadeIn(notes[0]),run_time=.35)
        self.at('Instead of dot')
        zig=VMobject(stroke_color=GOLD,stroke_width=2,stroke_opacity=.45,fill_opacity=0).set_points_as_corners([p.pt(c,m) for c,m in zip(C,MEAN)])
        self.play(Create(zig),run_time=.6)
        self.at('fit one straight trend line')
        self.play(FadeOut(zig),Create(p.line),run_time=.85)
        self.at('That straight line simplifies things')
        self.play(FadeIn(notes[1]),run_time=.5)
        self.finish()


class S06Question(SpokenScene):
    def construct(self):
        l,p,ghost,rings,q,question,detail=prediction()
        self.add(l,p.base,p.errors,p.line)
        self.at('Look where the means flip')
        self.play(ReplacementTransform(p.line,ghost),Create(rings),run_time=.65)
        self.at('Neither error bar')
        self.play(FadeIn(detail),run_time=.5)
        self.at('Between which two sucrose concentrations')
        self.play(FadeIn(question),FadeIn(q),run_time=.55)
        self.finish()


class S07Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        l,p,ghost,rings,q,question,detail=prediction()
        l.clear_updaters(recursive=True)
        self.add(l,p.base,p.errors,ghost,rings,q,question,detail)
        self.wait(5)


class S08Crossing(SpokenScene):
    def construct(self):
        l,old,ghost,rings,q,question,detail=prediction()
        self.add(l,old.base,old.errors,ghost,rings,q,question,detail)
        p,ring,reading,interp,eq,stage,arrows,flow=crossing_frame()
        self.at('right between those two baths')
        self.play(FadeOut(VGroup(l,old.base,old.errors,ghost,rings,q,question,detail)),run_time=.3)
        self.play(FadeIn(stage),FadeIn(p.all),Create(ring),FadeIn(reading),run_time=.65)
        self.at('Reading between tested concentrations')
        self.play(FadeIn(interp),run_time=.5)
        self.at('At zero percent change')
        self.play(FadeIn(arrows),FadeIn(flow),run_time=.6)
        self.at('With zero net flow')
        self.play(FadeIn(eq),run_time=.5)
        self.finish()


class S09Calculate(SpokenScene):
    def construct(self):
        p,ring,reading,interp,eq,stage,arrows,flow=crossing_frame()
        self.add(stage,arrows,flow)
        # A compact computed plot keeps the experiment present above the calculation.
        miniature=VGroup(p.axes,p.zero,p.dots,p.errors,p.line,ring).scale(.42).move_to([4.7,2.08,0])
        # Scale only geometry; ticks remain at readable native font sizes by removing them.
        miniature.remove(p.axes)
        mini_axes=VGroup(Line([3.1,1.05,0],[6.2,1.05,0],color=TEXT),Line([3.1,1.05,0],[3.1,3.05,0],color=TEXT))
        # The reading sits beside the crossing ring, not under the axis where it reads as an axis title.
        self.add(miniature,mini_axes,label(f'{READING:.2f} M',0,0,28,WHITE).next_to(ring,UR,buff=.15))
        self.at('An open beaker')
        pp=VGroup(symbol('P',GREEN,34),T('= 0 bar',34)).arrange(RIGHT,buff=.12).move_to([.1,2.7,0])
        tag=label('open beaker',.1,3.35,28)
        self.play(FadeIn(pp),FadeIn(tag),run_time=.5)
        self.at('so bath psi equals')
        f=formula_solute().move_to([.65,1.4,0])
        self.play(LaggedStart(*[FadeIn(part) for part in f],lag_ratio=.12),run_time=.65)
        self.at('Slot the crossing molarity')
        vals=VGroup(label('i = 1.0 (sucrose)',1.9,.25,30,ORANGE),
                    label(f'C = {READING:.2f} M',1.9,-.4,30,ORANGE),
                    label('R = 0.0831 L·bar/mol·K',1.9,-1.05,28),
                    label(f'T = {TEMP_C} + 273 = {TEMP_K} K',1.9,-1.7,30))
        self.play(FadeIn(vals[0]),FadeIn(vals[1]),run_time=.6)
        self.at('Kelvin temperature')
        self.play(FadeIn(vals[2]),FadeIn(vals[3]),run_time=.65)
        self.at('That estimates total tissue psi')
        result=VGroup(symbol('tissue',WHITE,38),T(f'≈ {psi(READING):.2f} bar'.replace('-', '−'),38,WHITE)).arrange(RIGHT,buff=.15).move_to([1.9,-2.55,0])
        self.play(FadeIn(result),run_time=.5)
        self.at('including turgor')
        total=formula_total(30).move_to([.1,-3.35,0])
        self.play(FadeIn(total),run_time=.5)
        self.at('not internal sugar alone')
        self.play(FadeIn(label('not sugar alone',4.1,-3.35,26)),run_time=.35)
        self.finish()


class S10OsmoregPlant(SpokenScene):
    def construct(self):
        stage=organism_stage('plant',full=False)
        self.add(stage)
        self.at('Controlling water balance')
        heading=title_line('osmoregulation')
        self.play(FadeIn(heading),run_time=.5)
        self.at('For steady water content')
        balance=label('water gains = water losses',2.1,2.15,32,WHITE)
        beam=VGroup(Line([-.7,1.1,0],[4.9,1.1,0],color=WHITE,stroke_width=4),
                    Triangle(color=WHITE,fill_opacity=.15).scale(.3).move_to([2.1,.78,0]),
                    label('gains',-.3,.45,28,BLUE),label('losses',4.5,.45,28,BLUE))
        self.play(FadeIn(balance),Create(beam),run_time=.6)
        self.at('In fresh water')
        arrows=flow_arrows()
        self.play(FadeIn(arrows),run_time=.5)
        self.at('fills its central vacuole')
        target=plant(full=True)
        self.play(Transform(stage[1][2],target[2]),run_time=1.35)
        self.at('Rising turgor')
        self.play(FadeOut(heading),FadeOut(balance),FadeOut(beam),run_time=.15)
        _,bal,gauge,equal=plant_final()
        self.play(FadeIn(bal),Create(gauge[:3]),run_time=.25)
        self.at('halts net inflow')
        self.play(Transform(arrows,equal),FadeIn(gauge[3:5]),run_time=.6)
        self.at('without spending')
        self.play(FadeIn(gauge[5]),run_time=.45)
        self.finish()


class S11Paramecium(SpokenScene):
    def construct(self):
        old,balance,gauge,arr=plant_final()
        self.add(old,balance,gauge,arr)
        stage,v,title,tag=zoom_frame()
        self.at('Freshwater paramecium')
        self.play(FadeOut(VGroup(balance,gauge,arr)),ReplacementTransform(old,stage),run_time=.7)
        name=VGroup(Text('Paramecium',font=FONT,font_size=34,slant=ITALIC,color=TEXT),
                    T(': no cell wall',34)).arrange(RIGHT,buff=.06,aligned_edge=DOWN).move_to([2.1,3.05,0])
        self.play(FadeIn(name),run_time=.35)
        inflow=flow_arrows()
        self.at('so osmosis drives water in nonstop')
        self.play(FadeIn(inflow),run_time=.5)
        self.at('It survives by')
        self.play(FadeIn(v),ReplacementTransform(name,title),FadeIn(tag),run_time=.65)
        self.play(v[1].animate.scale(1.15),run_time=.9)
        out=Arrow([3.5,.15,0],[5.55,.15,0],color=BLUE,buff=.1,stroke_width=5)
        self.play(v[1].animate.scale(1/1.15),GrowArrow(out),run_time=.7)
        self.at('Microelectrodes showed')
        self.play(FadeOut(out),run_time=.2)
        electrode=VGroup(Line([5.6,2.45,0],[2.5,.65,0],color=TEXT,stroke_width=3),
                          Line([5.85,2.3,0],[2.5,.65,0],color=TEXT,stroke_width=2))
        ions=VGroup(label('K⁺',1.65,.35,30,ORANGE),label('Cl⁻',2.4,-.2,30,ORANGE))
        self.play(Create(electrode),FadeIn(ions),run_time=.65)
        data=label('K⁺ + Cl⁻ alone:\n> 1.5× cytosol',2.1,-2.05,30,ORANGE)
        source=label('Stock et al., 2002',2.1,3.6,24)
        self.play(FadeIn(data),FadeIn(source),run_time=.5)
        self.at('That osmotic pull likely')
        self.play(FadeOut(electrode),run_time=.25)
        # Arrows come in between the radial arms (30° and 210°), not along them.
        c0,d1=np.array([2.1,.15,0]),np.array([np.cos(np.pi/6),np.sin(np.pi/6),0])
        inward=VGroup(Arrow(c0+d1*2.05,c0+d1*1.15,color=BLUE,buff=0,stroke_width=5),
                       Arrow(c0-d1*2.05,c0-d1*1.15,color=BLUE,buff=0,stroke_width=5))
        self.play(FadeIn(inward),Transform(tag,label('likely osmotic entry · schematic',2.1,-3.35,26,BLUE)),run_time=.5)
        self.at('before expulsion')
        self.play(v[1].animate.scale(.8),run_time=.45)
        self.finish()


class S12PumpShift(SpokenScene):
    def construct(self):
        stage,v,title,tag=zoom_frame()
        arrows=flow_arrows()   # s11's inflow arrows carry through the whole scene
        self.add(stage,v,title,tag,arrows)
        source=label('Grønlien et al., 2002',2.1,3.6,24)
        pump=chip('proton pump · ATP',TEAL,28).move_to([2.1,-2.1,0])
        gates=VGroup(*[RoundedRectangle(width=.22,height=.4,corner_radius=.04,
                         color=TEAL,fill_color=TEAL,fill_opacity=.8).move_to(v[0][j].get_center()) for j in range(6)])
        self.at('The vacuole complex')
        self.play(FadeIn(pump),FadeIn(gates),FadeIn(source),run_time=.65)
        self.at('In experiments')
        self.play(FadeOut(VGroup(v,title,gates,tag)),run_time=.3)
        # The two experimental results accumulate side by side.
        test=label('more concentrated\nbath',.1,2.35,30,ORANGE)
        testvac=vacuole(.1,.45,.6)
        bathdots=VGroup(*[Dot([x,y,0],radius=.055,color=ORANGE)
             for x,y in [(-1.15,1.35),(-.2,1.55),(1.3,1.15),(1.4,.2),(-1.2,-.45),(1,-.55)]])
        self.play(FadeIn(test),FadeIn(testvac),FadeIn(bathdots),run_time=.6)
        self.at('slowed bailing')
        self.play(testvac[1].animate.scale(1.12),rate_func=there_and_back,run_time=1.6)
        measured=label('measured:\nslower bailing',.1,-1.15,28,TEAL)
        self.play(FadeIn(measured),run_time=.4)
        self.at('blocking that proton pump')
        other=vacuole(4.2,.45,.6)
        other_title=label('fresh water\n+ inhibitor',4.2,2.35,30,RED)
        gate=RoundedRectangle(width=.24,height=.4,corner_radius=.04,
                              color=TEAL,fill_color=TEAL,fill_opacity=.8).move_to([5,.45,0])
        cross=Cross(gate,stroke_color=RED,stroke_width=4)
        self.play(FadeIn(other),FadeIn(other_title),FadeIn(gate),Create(cross),run_time=.6)
        self.at('dropped fluid collection')
        less=label('measured:\nless fluid collected',4.2,-1.15,28,TEAL)
        self.play(other[1].animate.scale(.65),FadeIn(less),run_time=.55)
        self.at('so freshwater cells could')
        warning=label('prediction: could swell and burst',2.1,-3.05,28,RED)
        ghost=DashedVMobject(Ellipse(width=3.13,height=4.7,color=RED).move_to([-4.85,-.2,0]),num_dashes=44)
        self.play(FadeIn(warning),Create(ghost),run_time=.65)
        self.finish()


class S13Idea(SpokenScene):
    def construct(self):
        # Geometry is rebuilt for a final comparison; all labels retain native size.
        p=Plot(box=(-5.8,-.8,-2.25,1.75),axes_labels=False)
        p.meta.move_to([-3.3,3.35,0])
        ring=Circle(radius=.15,color=WHITE).move_to(p.pt(CROSSING,0))
        self.add(p.all,ring,label('sucrose (M)',-3.3,-2.97,26),
                 label('mean mass change (%)',-3.3,2.05,25))
        heading=label('gains = losses',3.0,2.85,34,WHITE)
        pl=plant(.85,-.15,w=1.65,h=3.4,full=True)
        para=paramecium(4.55,-.15,w=1.9,h=3.4)
        self.add(pl,para)
        self.at('So here is the takeaway')
        readout=label(f'{READING:.2f} M → {psi(READING):.2f} bar'.replace('-', '−'),-3.3,2.6,32,WHITE)
        self.play(FadeIn(readout),run_time=.5)
        self.at('estimates a tissue\'s total psi')
        total=label('total tissue Ψ',-2.55,.8,28,WHITE)   # beside the crossing, not under the x-axis title
        self.play(FadeIn(total),run_time=.5)
        self.at('In freshwater')
        self.play(FadeIn(heading),run_time=.5)
        self.at('build turgor')
        self.play(FadeIn(label('build turgor',.85,-2.2,28,GREEN)),Indicate(pl[0],color=GREEN,scale_factor=1.03),run_time=.5)
        self.at('or bale')
        self.play(FadeIn(label('active bailing',4.55,-2.2,28,TEAL)),
                  para[2][1].animate.scale(.7),run_time=.45)
        self.add(label('schematic',3,-3.35,24))
        self.wait(1.5)
        self.finish()


class S14End(EndCard):
    LINE = 'Zero crossing estimates tissue Ψ; freshwater cells build turgor or bail.'
    def construct(self):
        self.camera.background_color=BG
        mascot=hex_mascot(1.7).move_to([0,1.6,0])
        line=label('Zero crossing estimates tissue Ψ;\nfreshwater cells build turgor or bail.',0,-.35,38)
        self.play(FadeIn(mascot),FadeIn(line),run_time=.5)
        self.play(Rotate(mascot.arm,angle=-.4,about_point=mascot.arm.get_start()),
                  rate_func=there_and_back,run_time=.7)
        self.wait(max(.1,self.narration_s-self.elapsed()))
