"""Chapter 2: How Fast Does a Seed Breathe?

Concept colours follow ../CHAPTERS.md. Apparatus is schematic; data are the
specified simulated three-vial means. The affine Plot helper is reused from
ap-chi-square/scenes.py. Review fix 2026-11-28: each rate line is drawn through
the series' 0 and 20 min points (Rate = dY/dt over 0 to 20 min), the method the
lesson and script.json use, so the on-screen rates are exact, not rounded fits.
"""
from bp_style import *

ORANGE = '#F29E4C'
PURPLE = '#9A72D6'
TIMES = np.array([0, 5, 10, 15, 20], dtype=float)
RAW = np.array([[0,.21,.42,.63,.84], [0,.11,.22,.33,.44],
                [0,.03,.06,.09,.12], [0,.03,.04,.06,.08]])
BEADS = np.array([[0,.02,.02,.04,.04], [0,.01,.02,.02,.04]])
UPTAKE = RAW - BEADS[[0,1,0,1]]
# (slope, intercept) of the line through the 0 and 20 min corrected points.
FITS = np.array([[(y[-1]-y[0])/(TIMES[-1]-TIMES[0]), y[0]] for y in UPTAKE])
COLORS = [ORANGE, BLUE, ORANGE, BLUE]


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x,y,0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s,x,y,size,color)
    r = RoundedRectangle(width=t.width+.4,height=t.height+.34,corner_radius=.12,
                         stroke_color=color,stroke_width=2,fill_color=BG,fill_opacity=1).move_to(t)
    return VGroup(r,t)


class Plot:
    """Reference film's affine data-to-scene transformation and plain-text ticks."""
    def __init__(self, box, xr, yr, xticks=(), yticks=()):
        self.x0,self.x1,self.y0,self.y1=box
        self.xr,self.yr=xr,yr
        self.parts=VGroup(Line(self.pt(xr[0],yr[0]),self.pt(xr[1],yr[0]),color=TEXT,stroke_width=2),
                          Line(self.pt(xr[0],yr[0]),self.pt(xr[0],yr[1]),color=TEXT,stroke_width=2))
        for v,s in xticks:
            p=self.pt(v,yr[0]); self.parts.add(Line(p,p+DOWN*.09,color=TEXT),T(s,22).next_to(p,DOWN,buff=.13))
        for v,s in yticks:
            p=self.pt(xr[0],v); self.parts.add(Line(p,p+LEFT*.09,color=TEXT),T(s,22).next_to(p,LEFT,buff=.13))
    def pt(self,x,y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0),0.])


def seed(x,y, sprout=True, scale=1):
    body=Ellipse(width=.55,height=.38,color=TEXT,fill_color=TEXT,fill_opacity=.22).rotate(.3)
    g=VGroup(body)
    if sprout:
        stem=VMobject(color=TEXT,stroke_width=3).set_points_smoothly([[.1,.12,0],[.16,.45,0],[.36,.65,0]])
        leaf=Ellipse(width=.3,height=.13,color=TEXT,fill_opacity=.2).rotate(.4).move_to([.33,.55,0])
        g.add(stem,leaf)
    return g.scale(scale).move_to([x,y,0])


def bath(single=True, absorber=True, labels=True, temp=None, compare=False):
    """Carried left-third world. Labels have reserved external slots."""
    single=single and not compare
    b=VGroup()
    if compare:
        # Two separate constant-temperature baths (22 °C left, 10 °C right), as in the lesson.
        centers=[-5.58,-4.02]
        water=VGroup(*[RoundedRectangle(width=1.45,height=3.4,corner_radius=.18,stroke_color=BLUE,
                                        fill_color=BLUE,fill_opacity=.07).move_to([c,-.12,0]) for c in centers])
        surface=VGroup(*[Line([c-.72,1.03,0],[c+.72,1.03,0],color=BLUE,stroke_width=2) for c in centers])
    else:
        water=RoundedRectangle(width=3.15,height=3.4,corner_radius=.18,
                               stroke_color=BLUE,fill_color=BLUE,fill_opacity=.07).move_to([-4.8,-.12,0])
        surface=VGroup(Line([-6.31,1.03,0],[-5.64,1.03,0],color=BLUE,stroke_width=2),
                           Line([-4.16,1.03,0],[-3.29,1.03,0],color=BLUE,stroke_width=2)) if single else Line([-6.31,1.03,0],[-3.29,1.03,0],color=BLUE,stroke_width=2)
    b.add(water,surface)
    b.drops=VGroup(); b.pads=VGroup(); b.contents=VGroup(); b.crosses=VGroup()
    # compare=True: germinating 22 °C | germinating 10 °C.
    # compare='dry': germinating 22 °C, dry 22 °C | germinating 10 °C, dry 10 °C.
    xs=([-5.58,-4.02] if compare is True else [-5.92,-5.24,-4.36,-3.68]) if compare else ([-4.9] if single else [-5.8,-4.8,-3.8])
    for k,x in enumerate(xs):
        w=1.4 if single else (.95 if compare is True else (.5 if compare else .64))
        vial=RoundedRectangle(width=w,height=2.65,corner_radius=.12,color=TEXT,
                              stroke_width=2,fill_color=BG,fill_opacity=.4).move_to([x,.1,0])
        lid=Rectangle(width=w+.12,height=.18,color=TEXT,fill_color=GREY,fill_opacity=1).move_to([x,1.46,0])
        # Tube rises from the lid, then runs right: drop motion is toward vial.
        end=x+(1.38 if single else .48)
        tube=VGroup(Line([x,1.55,0],[x,2.04,0],color=TEXT),Line([x,2.04,0],[end,2.04,0],color=TEXT))
        ticks=VGroup(*[Line([q,1.95,0],[q,2.13,0],color=TEXT,stroke_width=1.5)
                       for q in np.linspace(x+.16,end-.06,5)])
        drop=Dot([end-.16,2.04,0],radius=.075,color=GOLD)
        pad=Rectangle(width=w*.76,height=.2,stroke_color=RED,fill_color=RED,
                      fill_opacity=.45 if absorber else .06).move_to([x,-.91,0])
        cotton=Line([x-w*.37,-.64,0],[x+w*.37,-.64,0],color=TEXT,stroke_width=7)
        content=VGroup()
        if single:
            content.add(seed(x-.26,-.23,True,.8),seed(x+.29,-.12,True,.8))
        elif compare is True:
            content.add(seed(x,-.05,True,.72))
        elif compare and k%2==0:
            content.add(seed(x,-.05,True,.6))
        elif compare:
            content.add(seed(x,-.03,False,.6),Dot([x-.12,-.42,0],radius=.07,color=GREY),Dot([x+.12,-.42,0],radius=.07,color=GREY))
        elif k==1:
            content.add(seed(x,-.03,False,.7),Dot([x-.15,-.42,0],radius=.09,color=GREY),Dot([x+.15,-.42,0],radius=.09,color=GREY))
        else:
            content.add(*[Dot([x+dx,dy,0],radius=.1,color=GREY) for dx,dy in [(-.15,-.35),(.15,-.35),(0,-.08),(-.16,.16),(.15,.16)]])
        if single: content.shift(DOWN*.22)
        b.add(vial,lid,tube,ticks,pad,cotton,content,drop)
        b.drops.add(drop); b.pads.add(pad); b.contents.add(content)
        if not absorber:
            cross=Cross(pad,stroke_color=TEXT,stroke_width=2)
            b.add(cross); b.crosses.add(cross)
    b.stretch(1.3,1,about_point=ORIGIN)
    if labels:
        b.add(label('water baths' if compare else 'water bath',-4.8,-2.65,26),label('schematic',-4.8,-3.12,22))
    if compare:
        for x,name,c in zip([-5.58,-4.02],['22 °C','10 °C'],[ORANGE,BLUE]):
            b.add(label(name,x,3.2,24,c))
    if temp and not compare:
        temp_label=label(temp,-4.8,3.2,26,TEXT)
        temp_label.set_color_by_t2c({'22 °C':ORANGE,'10 °C':BLUE})
        b.add(temp_label)
    b.surface=surface
    return b


def gas_pair():
    return VGroup(label('O₂ in',-4.9,1.19,22,GREEN),label('CO₂ out',-4.9,.55,22,RED))


def question_world(question=True):
    b=bath(absorber=False)
    no=label('no CO₂ absorber',-4.8,-1.98,23)
    read=label('0.00 mL  ?',-4.48,3.2,26,mono=True)
    gases=gas_pair()
    # Lines set apart so the CO₂ subscript clears the next line.
    q=VGroup(*[T(s,34) for s in ['Predict: without the','CO₂ absorber,','does the drop move?']]
             ).arrange(DOWN,aligned_edge=LEFT,buff=.3).move_to([2.1,.35,0])
    return b,no,read,gases,q


def plot_world(n=2,lines=False,rates=False):
    b=bath(compare=True if n<4 else 'dry')
    p=Plot((-1.15,5.85,-2.28,2.12),(0,20),(0,.9),
           [(i,str(i)) for i in TIMES.astype(int)],[(i/10,f'{i/10:.2f}') for i in range(10)])
    title=label('Mean corrected O₂ uptake (mL)',2.2,3.3,28)
    xlab=label('Time (min)',2.35,-2.96,26)
    tag=label('simulated data',-4.8,-3.59,22)
    dots=VGroup(); keys=VGroup(); fitlines=VGroup()
    positions=[(.55,2.65),(4.27,2.65),(.55,-3.45),(4.27,-3.45)]
    for i in range(n):
        pts=VGroup()
        for t,y in zip(TIMES,UPTAKE[i]):
            # Shared zero observations intentionally share the origin.
            d=Circle(radius=.065,color=COLORS[i],stroke_width=2.5) if i%2==0 else Square(side_length=.13,color=COLORS[i],stroke_width=2.5)
            d.set_fill(COLORS[i] if i<2 else BG,opacity=1).move_to(p.pt(t,y))
            pts.add(d)
        dots.add(pts)
        name=('germinating' if i<2 else 'dry')+' · '+('22 °C' if i%2==0 else '10 °C')
        keys.add(label(name,*positions[i],23,COLORS[i]))
        m,c=FITS[i]
        # Clip only the portion of a fitted line below zero to the plotting frame.
        lo=max(0.,-c/m) if m>0 else 0.
        line=Line(p.pt(lo,m*lo+c),p.pt(20,m*20+c),color=COLORS[i],stroke_width=3)
        fitlines.add(line if i<2 else DashedVMobject(line,num_dashes=18))
    allg=VGroup(b,p.parts,title,xlab,tag,dots,keys)
    if lines: allg.add(fitlines)
    return allg,b,p,dots,keys,fitlines


def raw_table():
    g=VGroup(label('simulated data · 3-vial means (mL)',1.95,3.25,26))
    xs=[1.,2.1,3.2,4.3,5.4]
    g.add(label('Time (min)',-1.6,1.34,22))
    for x,t in zip(xs,TIMES): g.add(label(str(int(t)),x,1.34,24,mono=True))
    names=['Germ · 22 °C','Dry · 22 °C','Beads · 22 °C','Germ · 10 °C','Dry · 10 °C','Beads · 10 °C']
    arrays=[RAW[0],RAW[2],BEADS[0],RAW[1],RAW[3],BEADS[1]]
    for j,(name,vals) in enumerate(zip(names,arrays)):
        y=.72-j*.52; c=ORANGE if j<3 else BLUE
        g.add(label(name,-1.4,y,22,c if j%3!=2 else TEXT))
        for x,v in zip(xs,vals): g.add(label(f'{v:.2f}',x,y,22,TEXT,True))
    g.add(label('Matched beads are subtracted at every time.',1.9,-3.15,23))
    return g


def rate_panel():
    g=VGroup(label('Rate = dY/dt',-4.8,2.87,30))
    for i,y in enumerate([1.05,.03,-.99,-2.01]):
        name=('germinating' if i<2 else 'dry')+' · '+('22 °C' if i%2==0 else '10 °C')
        g.add(label(name,-4.8,y+.29,22,COLORS[i]),label(f'{FITS[i,0]:.3f} mL O₂/min',-4.8,y-.17,23,COLORS[i]))
    g.add(label('computed over 0–20 min',-4.8,-2.85,22))
    return g


class S00Title(TitleCard):
    TITLE='How Fast Does a Seed Breathe?'
    LESSON='Respiration: From Glucose to Carriers'
    def construct(self):
        b=bath(); b.set_opacity(.28)
        self.add(b)
        title=label('How Fast Does\na Seed Breathe?',1.65,.3,46)
        lesson=label(self.LESSON,1.65,2.1,25)
        rule=Line([.4,-1.1,0],[2.9,-1.1,0],color=GOLD,stroke_width=4)
        self.play(FadeIn(title),FadeIn(lesson),Create(rule),run_time=.5)
        self.wait(1.5)


class S01Question(SpokenScene):
    def construct(self):
        b=bath(); self.add(b)
        self.at('A sprouting seed')
        self.play(Indicate(b.contents,scale_factor=1.1,color=TEXT),run_time=.7)
        o=label('O₂',-4.9,1.19,26,GREEN); co=label('CO₂',-4.9,.55,26,RED)
        self.at('yet it still uses oxygen')
        self.play(FadeIn(o),FadeIn(co),run_time=.4)
        incoming=Dot([-5.2,.8,0],radius=.07,color=GREEN)
        outgoing=Dot([-4.65,-.25,0],radius=.07,color=RED)
        self.add(incoming,outgoing)
        self.play(incoming.animate.shift(DOWN*1.1),outgoing.animate.shift(UP*.95),run_time=.8)
        self.remove(incoming,outgoing)
        self.at('How could you measure')
        self.play(FadeIn(label('How fast does\na seed use O₂?',2.0,.3,40)),run_time=.6)
        self.finish()


class S02Buchner(SpokenScene):
    def construct(self):
        b=bath(); self.add(b)
        heading=label('Buchner, 1897',2.5,3.18,32)
        summary=label('Dissolved enzymes\nrun the chemistry',1.8,.5,35)
        self.at('First')
        self.play(FadeIn(summary),run_time=.6)
        self.at('not a secret of intact cells')
        self.play(FadeIn(label('not only in intact cells',1.8,-.75,28)),run_time=.5)
        self.at('Eduard Buchner pressed')
        self.play(*[FadeOut(m) for m in self.mobjects if m is not b],FadeIn(heading),run_time=.5)
        press=VGroup(Rectangle(width=1.5,height=.55,color=TEXT,fill_opacity=.12).move_to([-.6,1.35,0]),
                     Arrow([-.6,2.5,0],[-.6,1.72,0],color=TEXT),label('400–500 atm',-.6,2.9,23),label('yeast paste',-.6,.65,24))
        filt=VGroup(Line([1,.98,0],[2.8,.98,0],color=TEXT,stroke_width=6),label('sterile filter',1.9,1.55,24))
        juice=VGroup(RoundedRectangle(width=2.2,height=2.3,corner_radius=.1,color=TEXT).move_to([4.35,-.4,0]),
                     Rectangle(width=2.05,height=1.15,stroke_width=0,fill_color=GOLD,fill_opacity=.16).move_to([4.35,-.93,0]))
        self.play(FadeIn(press),run_time=.6)
        self.at('filtered out every whole yeast cell')
        self.play(FadeIn(filt),FadeIn(juice),run_time=.65)
        no=label('no intact cells',4.35,-2,24); free=label('cell-free yeast juice · schematic',1.8,-3.2,24)
        self.play(FadeIn(no),FadeIn(free),run_time=.4)
        bubbles=VGroup(*[Circle(radius=.09,color=RED).move_to([4.0+.35*i,-.95,0]) for i in range(3)])
        sugar=label('sugar added',4.35,1.5,26)
        self.at('Adding sugar')
        self.play(FadeOut(press),FadeOut(filt),FadeIn(sugar),FadeIn(bubbles),run_time=.5)
        self.at('carbon dioxide bubbles')
        co=label('CO₂',2.6,.2,26,RED)
        self.play(bubbles.animate.shift(UP*1.2),FadeIn(co),run_time=1.2)
        note=label('filtered: ~1 day\nunfiltered: 15–60 min',.5,-1.1,23)
        self.play(FadeIn(note),run_time=.4)
        self.at('In a separate test')
        second=VGroup(RoundedRectangle(width=2.2,height=2.3,corner_radius=.1,color=TEXT).move_to([.3,-.4,0]),
                      Rectangle(width=2.05,height=1.15,stroke_width=0,fill_color=GOLD,fill_opacity=.16).move_to([.3,-.93,0]))
        self.play(FadeOut(note),FadeIn(second),FadeIn(label('separate test',.3,1.55,24)),run_time=.4)
        self.at('chloroform did not stop')
        ch=label('chloroform added',.3,-2,23)
        bb=bubbles.copy().shift(LEFT*4.05+DOWN*1.2)
        self.play(FadeIn(ch),FadeIn(bb),run_time=.35)
        self.play(bb.animate.shift(UP*1.2),run_time=1.2)
        self.at('Because dissolved enzymes')
        current=[m for m in self.mobjects if m is not b]
        self.play(*[FadeOut(m) for m in current],FadeIn(summary),run_time=.65)
        self.at('temperature should change its pace')
        self.play(FadeIn(label('Temperature changes pace',1.8,-1.4,28)),run_time=.5)
        self.finish()


class S03Respirometer(SpokenScene):
    def construct(self):
        # Bath labels carried from the previous scene (no blink at the cut).
        b=bath(); self.add(b)
        h=label('Respirometer',1.9,2.7,38)
        self.at('To track oxygen use')
        self.play(FadeIn(h),run_time=.5)
        self.at('seal germinating seeds')
        s=label('germinating seeds',1.9,1.4,30)
        self.play(FadeIn(s),run_time=.45)
        self.at('steady water bath')
        self.play(Indicate(b[-2],color=BLUE,scale_factor=1.1),run_time=.6)
        self.at('A narrow graduated tube')
        self.play(Indicate(b.drops,scale_factor=1.3,color=GOLD),run_time=.55)
        self.play(FadeIn(label('scale (mL)',-4.6,3.2,26)),run_time=.4)
        self.at('As gas volume inside the vial falls')
        v=label('Gas volume falls',1.9,.15,32)
        self.play(FadeIn(v),run_time=.5)
        self.at('the drop creeps inward')
        self.play(b.drops.animate.shift(LEFT*.85),run_time=1.4)
        self.play(FadeIn(label('CO₂ absorber',1.9,-1.35,28,RED)),run_time=.45)
        self.finish()


class S04Question(SpokenScene):
    def construct(self):
        b=bath(); self.add(b)
        self.at('There is a catch')
        heading=label('One gas replaces another',2,2.6,32)
        self.play(FadeIn(heading),run_time=.5)
        self.at('every oxygen molecule taken in')
        gases=gas_pair(); self.play(FadeIn(gases[0]),run_time=.4)
        incoming=Dot([-5.15,.8,0],radius=.07,color=GREEN); self.add(incoming)
        self.play(incoming.animate.shift(DOWN*1.1),run_time=.65)
        self.remove(incoming)
        self.at('matched by a carbon dioxide molecule')
        self.play(FadeIn(gases[1]),run_time=.4)
        outgoing=Dot([-4.65,-.25,0],radius=.07,color=RED); self.add(outgoing)
        self.play(outgoing.animate.shift(UP*.95),run_time=.65)
        self.remove(outgoing)
        self.at('Without that carbon dioxide absorber')
        _,no,read,_,q=question_world()
        cross=Cross(b.pads,stroke_color=TEXT,stroke_width=2)
        self.play(b.pads.animate.set_fill(opacity=.06),Create(cross),FadeIn(no),FadeIn(read),run_time=.45)
        self.play(FadeOut(heading),FadeIn(q),run_time=.5)
        self.finish()


class S05Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.add(*question_world())
        # Held question; a countdown ring keeps the pause from being a dead frame (as in chapter 1).
        clock=Circle(radius=.34,color=TEXT,stroke_width=6).move_to([-6.25,3.45,0]).rotate(PI/2)
        self.add(clock)
        self.play(Uncreate(clock),run_time=5,rate_func=linear)


class S06Reveal(SpokenScene):
    def construct(self):
        b,no,read,gases,q=question_world(); self.add(b,no,read,gases,q)
        self.at('Barely if at all')
        answer=label('Barely, if at all.',2.1,1.5,36)
        self.play(FadeOut(q),FadeIn(answer),run_time=.5)
        self.at('For sugar')
        eq=label('6 O₂ in  =  6 CO₂ out',2.1,.25,30)
        eq.set_color_by_t2c({'O₂':GREEN,'CO₂':RED})
        steady=label('Gas volume stays steady',2.1,-1.05,28)
        self.play(FadeIn(eq),FadeIn(steady),run_time=.6)
        self.at('Put the absorber back')
        self.play(FadeOut(no),FadeOut(read),FadeOut(b.crosses),b.pads.animate.set_fill(opacity=.45),FadeOut(eq),FadeOut(steady),run_time=.6)
        self.at('it traps carbon dioxide')
        mote=Dot([-4.9,.2,0],radius=.1,color=RED)
        self.add(mote)
        self.play(FadeOut(gases[1]),mote.animate.move_to(b.pads),run_time=.65)
        self.play(FadeOut(mote),FadeIn(label('CO₂ absorbed',2.1,.25,30,RED)),run_time=.4)
        self.at('Now gas volume falls')
        self.play(FadeOut(answer),FadeIn(label('Volume drop = O₂ used',2.1,-1.05,32)),FadeOut(gases[0]),run_time=.65)
        self.at('and the drop moves')
        self.play(b.drops.animate.shift(LEFT*.85),run_time=.8)
        self.finish()


class S07Controls(SpokenScene):
    def construct(self):
        b=bath(); self.add(b)
        self.at('Even slight temperature or pressure shifts')
        self.play(b.drops.animate.shift(LEFT*.12),FadeIn(label('Physical drift',2,3.2,34)),run_time=1.1)
        self.at('So each water bath holds')
        triple=bath(single=False)
        self.play(ReplacementTransform(b,triple),run_time=.7)
        self.at('matched volumes')
        match=label('Equal solid volumes',2,1.7,30)
        self.play(FadeIn(match),run_time=.5)
        self.at('three replicate vials averaged together')
        rep=label('Each vial: 3 replicates → mean',2,2.4,25)
        self.play(FadeIn(rep),run_time=.6)
        self.at('One holds germinating seeds')
        self.play(FadeOut(match),FadeIn(label('Germinating seeds',2,1.1,30)),Indicate(triple.contents[0],color=TEXT,scale_factor=1.08),run_time=.5)
        self.at('one holds dry dormant seeds')
        self.play(FadeIn(label('Dry seeds + beads\n(dormant)',2,-.35,30)),Indicate(triple.contents[1],color=TEXT,scale_factor=1.08),run_time=.5)
        self.at('one holds glass beads alone')
        self.play(FadeIn(label('Glass beads only',2,-1.65,30)),Indicate(triple.contents[2],color=TEXT,scale_factor=1.08),run_time=.5)
        self.at('measures physical drift for subtraction')
        self.play(FadeIn(label('Beads measure drift,\nnot whether glass respires',2,-2.9,27)),run_time=.6)
        self.finish()


class S08SubtractDrift(SpokenScene):
    def construct(self):
        b=bath(single=False); self.add(b)
        table=raw_table(); self.add(table)
        raw=label('22 °C · 20 min:  0.84 − 0.04',1.95,2.32,30,ORANGE,True)
        self.at('Here are simulated respirometer readings')
        self.play(FadeIn(raw),run_time=.6)
        self.at('First subtract the matched beads mean')
        self.play(Indicate(raw,scale_factor=1.03,color=TEXT),run_time=.7)
        self.at('corrected oxygen uptake')
        result=label('= 0.80 mL corrected O₂ uptake',1.95,-2.55,29,ORANGE)
        self.play(FadeIn(result),run_time=.6)
        self.finish()


class S09PlotGerm(SpokenScene):
    def construct(self):
        allg,b,p,dots,keys,lines=plot_world()
        self.add(b)
        table=raw_table(); self.add(table)
        self.at('Plot the corrected averages')
        self.play(FadeOut(table),run_time=.3)
        self.play(Create(p.parts),FadeIn(allg[4]),run_time=.45)
        self.at('Time sits on the horizontal axis')
        self.play(FadeIn(allg[3]),run_time=.5)
        self.at('mean corrected oxygen uptake')
        self.play(FadeIn(allg[2]),run_time=.5)
        self.at('Point by point')
        self.play(LaggedStart(*[FadeIn(d) for d in dots[0]],lag_ratio=.2),b.drops[0].animate.shift(LEFT*.22),run_time=1.1)
        self.play(FadeIn(keys[0]),run_time=.35)
        self.at('than cool ones')
        self.play(LaggedStart(*[FadeIn(d) for d in dots[1]],lag_ratio=.2),FadeIn(keys[1]),b.drops[1].animate.shift(LEFT*.11),run_time=.8)
        self.finish()


class S10PlotDry(SpokenScene):
    def construct(self):
        old,b,p,_,_,_=plot_world(); self.add(old)
        new,newb,_,dots,keys,_=plot_world(4)
        self.at('Now add the dry seeds')
        self.play(FadeOut(b),FadeIn(newb),LaggedStart(*[FadeIn(d) for i in (2,3) for d in dots[i]],lag_ratio=.1),run_time=1.2)
        self.play(FadeIn(keys[2:]),run_time=.5)
        self.at('Dry seeds are dormant')
        note=stamp('Dormant: low metabolic demand',1.7,1.55,TEXT,25)
        self.play(FadeIn(note),run_time=.5)
        self.at('their oxygen uptake barely lifts')
        self.play(Indicate(dots[2:],color=TEXT,scale_factor=1.04),newb.drops[1].animate.shift(LEFT*.03),newb.drops[3].animate.shift(LEFT*.02),run_time=.7)
        self.finish()


class S11RatesSlope(SpokenScene):
    def construct(self):
        g,b,p,dots,keys,lines=plot_world(4); self.add(g)
        self.at('Draw a straight line for each condition')
        self.play(LaggedStart(*[Create(l) for l in lines],lag_ratio=.18),run_time=1.5)
        self.at('Its slope is the respiration rate')
        panel=rate_panel()
        self.play(FadeOut(b),FadeOut(g[4]),FadeIn(panel),run_time=.65)
        self.at('Uptake change divided by time change')
        # The triangle is calculated from the warm least-squares fit.
        m,c=FITS[0]
        tri=VGroup(DashedLine(p.pt(0,0),p.pt(20,0),color=ORANGE),
                   DashedLine(p.pt(20,0),p.pt(20,20*m),color=ORANGE))
        ratio=stamp('0.80 mL / 20 min',1.25,.6,ORANGE,26)
        self.play(Create(tri),FadeIn(ratio),run_time=.65)
        self.at('dY over dt')
        self.play(Indicate(panel[0],scale_factor=1.03,color=TEXT),run_time=.5)
        self.at('Warming doubled this simulated rate')
        change=stamp('10 °C → 22 °C: +100%',2.2,1.55,TEXT,26)
        self.play(FadeOut(tri),FadeOut(ratio),FadeIn(change),run_time=.6)
        self.at('a model choice rather than a universal law')
        self.play(FadeIn(label('model choice',2.2,.8,27)),run_time=.5)
        self.finish()


class S12WhyTemp(SpokenScene):
    def construct(self):
        g,b,p,dots,keys,lines=plot_world(4,True); self.add(g)
        self.at('Why did the warmer germinating seeds')
        self.play(Indicate(dots[0],color=ORANGE,scale_factor=1.06),run_time=.7)
        self.at('Respiration relies on enzymes')
        self.play(b.drops[0].animate.shift(LEFT*.18),b.drops[2].animate.shift(LEFT*.09),run_time=.5)
        self.at('Warming raises kinetic energy')
        tag=stamp('Warmer → more collisions',1.7,1.55,TEXT,25)
        self.play(FadeIn(tag),run_time=.5)
        self.at("up to the enzyme's optimal temperature")
        limit=label('(up to optimal temperature)',1.7,.92,24)
        self.play(FadeIn(limit),run_time=.5)
        self.at('Dry dormant seeds simply wait for water')
        self.play(FadeOut(tag),FadeOut(limit),FadeIn(stamp('Dormant seeds wait for water',1.7,1.55,TEXT,25)),run_time=.5)
        self.finish()


class S13Handoff(SpokenScene):
    def construct(self):
        g,b,p,dots,keys,lines=plot_world(4,True); self.add(g)
        self.at('So a respirometer reads oxygen use')
        self.play(Indicate(b.drops,color=GREEN,scale_factor=1.15),run_time=.7)
        self.at("Inside the seed's mitochondria")
        outer=Ellipse(width=11.2,height=5.5,color=TEXT,stroke_width=3).move_to([0,.05,0])
        # Schematic folded membrane, no chemical geometry.
        coords=[[-4.4,-1.1,0],[-4.4,.8,0],[-3.6,1.6,0],[-3,.1,0],[-2.3,1.7,0],[-1.5,1.8,0],[-1,.1,0],[0,1.8,0],[1,1.7,0],[1.7,.1,0],[2.5,1.6,0],[4.2,.9,0],[4.4,-1.1,0],[3,-1.8,0],[1,-2.2,0],[-1,-2.2,0],[-3,-1.8,0],[-4.4,-1.1,0]]
        membrane=VMobject(color=TEXT,stroke_width=4).set_points_smoothly(coords)
        h=label('Mitochondrion · schematic',0,3.3,30)
        inner=label('inner membrane',0,2.47,26)
        self.play(FadeOut(g),Create(outer),Create(membrane),FadeIn(h),run_time=1.3)
        self.at('that oxygen awaits the loaded carriers')
        oxygen=stamp('O₂',3.6,-.5,GREEN,34)
        self.play(FadeIn(oxygen),run_time=.5)
        self.at('Anad H')
        # Tally blocks show 10 and 2 without twelve separate labels.
        nblocks=VGroup(*[RoundedRectangle(width=.56,height=.40,corner_radius=.06,color=TEAL,fill_color=TEAL,fill_opacity=.5).move_to([-3.25+(i%5)*.72,-.5-(i//5)*.55,0]) for i in range(10)])
        n=label('10 NADH',-1.8,-1.5,30,TEAL)
        self.play(FadeIn(nblocks),FadeIn(n),run_time=.5)
        self.at('and FADH2')
        fblocks=VGroup(*[RoundedRectangle(width=.65,height=.5,corner_radius=.06,color=PURPLE,fill_color=PURPLE,fill_opacity=.5).move_to([1+i*.85,-.5,0]) for i in range(2)])
        f=label('2 FADH₂',1.4,-1.5,30,PURPLE)
        self.play(FadeIn(fblocks),FadeIn(f),run_time=.5)
        self.at('are queuing at the inner membrane')
        self.play(FadeIn(inner),nblocks.animate.shift(UP*.28),fblocks.animate.shift(UP*.28),run_time=.65)
        self.at('Next how they are cashed in')
        self.play(FadeIn(label('Next: how carriers are cashed in',0,-3.38,32)),run_time=.5)
        self.finish()


class S14End(EndCard):
    LINE='With carbon dioxide absorbed, a respirometer reads oxygen use as volume change.'
