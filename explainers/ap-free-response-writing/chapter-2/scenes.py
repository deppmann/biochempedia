"""Chapter 2: a scientific argument, built in one carried enzyme-assay world.

Shared Avenir/Georgia labels, stamps, panel and colour map match chapter 1.
Plot.pt follows the ap-chi-square affine helper. Curves are piecewise-linear
interpolations of the supplied Almeida & Marana Table / S1 Table data, never
hand-drawn fitted curves. All protein/tube geometry is explicitly schematic.
"""
from bp_style import *

ORANGE = "#F29E4C"
PURPLE = "#B58AE8"
WHITE = "#FFFFFF"
LESSON = "Writing a Free Response: Claim, Evidence, Reasoning, Prediction"
RX = 2.95
TEMPS = np.array([29, 33, 37, 42, 46], dtype=float)
DATA = {20: np.array([64, 79, 87, 100, 74]),
        60: np.array([74, 91, 100, 86, 51]),
        80: np.array([74, 91, 100, 74, 40])}
SPREAD = {20: np.array([7, 4, 6, 10, 5]), 60: np.array([7, 3, 5, 5, 2])}
CURVE_COLORS = {20: WHITE, 60: ORANGE, 80: GREEN}
PCT_CHANGE = {20: (DATA[20][-1]-DATA[20][3])/DATA[20][3]*100,
              60: (DATA[60][-1]-DATA[60][2])/DATA[60][2]*100}


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28, width=None, height=None):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=width or t.width+.45, height=height or t.height+.34,
                         corner_radius=.12, stroke_color=color, stroke_width=2,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


def panel():
    return RoundedRectangle(width=6.95, height=6.95, corner_radius=.18,
                            stroke_color=TEXT, stroke_opacity=.16, stroke_width=1.3,
                            fill_color=WHITE, fill_opacity=.015).move_to([RX, 0, 0])


def underline(t, color=GOLD):
    return Line(t.get_left()+DOWN*(t.height/2+.10),
                t.get_right()+DOWN*(t.height/2+.10), color=color, stroke_width=3)


class AssayTable:
    """The two original columns never move when the prediction column opens."""
    def __init__(self, third=None, muted=False):
        self.title = label("Relative activity (%)", -3.75, 3.23, 28)
        self.header = VGroup(label("°C", -6.03, 2.65, 24),
                             label("20 min", -4.55, 2.65, 25, WHITE),
                             label("60 min", -2.85, 2.65, 25, ORANGE))
        self.rule = Line([-6.48,2.35,0],[-.93,2.35,0], color=TEXT, stroke_opacity=.35)
        self.temps = VGroup(*[label(str(int(t)), -6.03, 1.98-i*.5, 25) for i,t in enumerate(TEMPS)])
        self.cells = {}
        for minute,x in ((20,-4.55),(60,-2.85)):
            self.cells[minute] = VGroup(*[label(f"{v}±{s}%", x, 1.98-i*.5, 24)
                                         for i,(v,s) in enumerate(zip(DATA[minute],SPREAD[minute]))])
        self.source = label("Almeida & Marana\nPLOS ONE, 2019 · Table / S1 Table", -3.75, -.68, 22)
        self.all = VGroup(self.title,self.header,self.rule,self.temps,
                          self.cells[20],self.cells[60],self.source)
        if third:
            self.extra = self.third(third)
            self.all.add(self.extra)
        if muted:
            self.cells[20].set_opacity(.24); self.cells[60].set_opacity(.24)

    def third(self, state):
        color = PURPLE if state == "predict" else GREEN
        g = VGroup(label("80 min",-1.33,2.65,24,color))
        for i,v in enumerate(DATA[80]):
            g.add(label("?" if state == "predict" else f"{v}%",-1.33,1.98-i*.5,24,
                        PURPLE if state == "predict" else (GOLD if i==2 else (RED if i>2 else TEXT))))
        return g

    def peaks(self):
        return VGroup(*[SurroundingRectangle(self.cells[m][i],color=GOLD,buff=.10,stroke_width=2)
                        for m,i in ((20,3),(60,2))])


def protein(unfolded=False, center=(-5.12,-2.15,0)):
    # Solid plain-shape cartoons with a pocket, no ribbon or molecular geometry.
    pts = [(-.60,-.27),(-.68,.12),(-.36,.45),(.12,.48),(.59,.26),
           (.32,.04),(.60,-.16),(.30,-.47),(-.23,-.43)]
    if unfolded:
        pts = [(-.72,-.33),(-.49,.13),(-.67,.43),(-.08,.25),(.28,.56),
               (.51,.11),(.78,.24),(.64,-.42),(.13,-.28),(-.20,-.56)]
    return Polygon(*[[x,y,0] for x,y in pts], color=RED if unfolded else WHITE,
                   fill_color=RED if unfolded else WHITE,fill_opacity=.18,
                   stroke_width=3).move_to(center)


class Tube:
    def __init__(self, drift=True, unfolded=False, x=-5.12):
        self.glass = VMobject(color=WHITE, stroke_width=3,stroke_opacity=.65)
        self.glass.set_points_as_corners([[x-.93,-1.23,0],[x-.93,-2.73,0],
            [x-.78,-3.02,0],[x-.45,-3.17,0],[x+.45,-3.17,0],
            [x+.78,-3.02,0],[x+.93,-2.73,0],[x+.93,-1.23,0]])
        self.liquid = RoundedRectangle(width=1.64,height=1.35,corner_radius=.25,
            stroke_width=0,fill_color=BLUE,fill_opacity=.07).move_to([x,-2.40,0])
        self.enzyme = protein(unfolded,(x,-2.15,0))
        self.motes = VGroup(*[Dot([x+dx,y,0],radius=.034,color=ORANGE).set_opacity(.36)
            for dx,y in ((-.72,-1.60),(.70,-1.70),(-.68,-2.75),(.59,-2.85))])
        if drift:
            for i,m in enumerate(self.motes):
                m.origin=m.get_center().copy(); m.clock=i*1.7
                def sway(q,dt):
                    q.clock+=dt
                    q.move_to(q.origin+np.array([.045*np.sin(q.clock*.6),.095*np.sin(q.clock*.45),0]))
                m.add_updater(sway)
            self.enzyme.clock=0
            self.enzyme.original=self.enzyme.copy()
            def pulse(q,dt):
                q.clock+=dt
                q.become(q.original.copy().scale(1+.014*np.sin(q.clock*.75)))
            self.enzyme.add_updater(pulse)
        self.tag = label("schematic",x,-3.48,22)
        self.name = label("purified\nenzyme",-2.57,-2.02,28)
        self.all = VGroup(self.liquid,self.glass,self.enzyme,self.motes,self.tag,self.name)


class Plot:
    """House-style affine coordinates; line segments are evaluated from data."""
    def __init__(self, mode="large", minutes=(20,60), spreads=True, bare=False):
        self.mode=mode
        self.x0,self.x1=.48,6.0
        self.y0,self.y1={"large":(-2.12,2.35),"compact":(1.62,2.50),
                         "predict":(-.25,2.45)}[mode]
        self.parts=VGroup(Line(self.pt(29,0),self.pt(46,0),color=GREY,stroke_width=2),
                          Line(self.pt(29,0),self.pt(29,120),color=GREY,stroke_width=2))
        for t in TEMPS:
            p=self.pt(t,0)
            self.parts.add(Line(p,p+DOWN*.08,color=GREY),
                label(str(int(t))+("°" if mode=="compact" else ""),p[0],p[1]-.25,22))
        for v in ((0,120) if mode=="compact" or bare else (0,40,80,120)):
            p=self.pt(29,v)
            self.parts.add(label(str(v),p[0]-.38,p[1],22))
        if mode!="compact":
            self.parts.add(label("Temperature (°C)",3.15,self.y0-.76,25))
        self.parts.add(label("Activity (%)",1.52,2.84 if mode=="compact" else 2.83,24),
                       label("computed",5.35,2.84 if mode=="compact" else 2.83,22))
        self.legends={m:label(f"{m} min",x,3.35,24,CURVE_COLORS[m])
                      for m,x in ((20,1.14),(60,3.16),(80,5.25))}
        self.curves={}; self.bars={}; self.dots={}
        self.all=VGroup(self.parts)
        for m in minutes:
            self.all.add(self.legends[m])
            self.curves[m]=self.curve(m)
            self.dots[m]=VGroup(*[Dot(self.pt(t,v),radius=.055,color=CURVE_COLORS[m])
                                  for t,v in zip(TEMPS,DATA[m])])
            self.bars[m]=self.spread(m) if spreads and m in SPREAD else VGroup()
            self.all.add(self.curves[m],self.bars[m],self.dots[m])

    def pt(self,x,y):
        return np.array([self.x0+(x-29)/17*(self.x1-self.x0),
                         self.y0+y/120*(self.y1-self.y0),0.])

    def curve(self,minute):
        xs=np.unique(np.r_[np.linspace(29,46,171),TEMPS])
        ys=np.interp(xs,TEMPS,DATA[minute])
        line=VMobject(color=CURVE_COLORS[minute],stroke_width=3)
        line.set_points_as_corners([self.pt(x,y) for x,y in zip(xs,ys)])
        return line

    def spread(self,minute):
        bars=VGroup()
        # Tiny horizontal offsets let both measured spreads remain visible.
        dx=-.045 if minute==20 else .045
        for t,v,s in zip(TEMPS,DATA[minute],SPREAD[minute]):
            a,b=self.pt(t,v-s),self.pt(t,v+s)
            a[0]+=dx;b[0]+=dx
            bars.add(VGroup(Line(a,b,color=CURVE_COLORS[minute],stroke_width=2),
                Line(a+LEFT*.07,a+RIGHT*.07,color=CURVE_COLORS[minute],stroke_width=2),
                Line(b+LEFT*.07,b+RIGHT*.07,color=CURVE_COLORS[minute],stroke_width=2)))
        return bars

    def rings(self):
        return VGroup(*[Circle(radius=.13,color=GOLD,stroke_width=3).move_to(self.pt(t,100))
                        for t in (42,37)])


def world(scene,third=None,muted=False,drift=True,unfolded=False):
    table=AssayTable(third,muted);tube=Tube(drift,unfolded)
    scene.add(panel(),table.all,tube.all)
    return table,tube


def claim_card():
    box=RoundedRectangle(width=6.35,height=1.20,corner_radius=.12,color=TEAL,
        fill_color=TEAL,fill_opacity=.05,stroke_width=2).move_to([RX,.60,0])
    title=label("CLAIM",RX,.95,25,TEAL)
    body=label("Warmer temperatures do not\nalways speed this enzyme.",RX,.42,24)
    return VGroup(box,title,body)


def evidence_card(formulas=False):
    box=RoundedRectangle(width=6.35,height=2.12,corner_radius=.12,color=BLUE,
        fill_color=BLUE,fill_opacity=.035,stroke_width=2).move_to([RX,-1.04,0])
    title=label("EVIDENCE",RX,-.25,25,BLUE)
    a=label("20 min: 42 °C (100%) → 46 °C (74%)",RX,-.72,24,BLUE)
    b=label("60 min: 37 °C (100%) → 46 °C (51%)",RX,-1.42,24,BLUE)
    g=VGroup(box,title,a,b)
    if formulas:
        for m,y in ((20,-1.08),(60,-1.76)):
            final=DATA[m][-1]
            g.add(label(f"(({final} − 100) / 100) × 100 = {PCT_CHANGE[m]:.0f}%".replace("-","−"),
                        RX,y,22))
    return g.shift(DOWN*.10)


def reasoning_card():
    box=RoundedRectangle(width=6.35,height=.97,corner_radius=.12,color=ORANGE,
        fill_color=ORANGE,fill_opacity=.05,stroke_width=2).move_to([RX,-2.80,0])
    return VGroup(box,label("REASONING",RX,-2.55,25,ORANGE),
                  label("Heat unfolds enzyme over time.",RX,-3.02,26))


def builder(scene,evidence=False,reasoning=False):
    p=Plot("compact",spreads=False);c=claim_card();scene.add(p.all,c)
    e=evidence_card(True) if evidence else None
    r=reasoning_card() if reasoning else None
    if e is not None:scene.add(e)
    if r is not None:scene.add(r)
    return p,c,e,r


def predict_question():
    return stamp("Predict: Higher than, equal to\nor lower than 37 °C?",RX,-2.29,PURPLE,31,width=6.35,height=1.87)


def predict_frame(scene,drift=True):
    t,tube=world(scene,third="predict",drift=drift)
    p=Plot("predict");q=predict_question();rings=p.rings()
    scene.add(p.all,rings,q)
    return t,tube,p,q,rings


class S00Title(TitleCard):
    TITLE="Claim, evidence, reasoning, prediction"
    LESSON=LESSON

    def construct(self):
        world(self,muted=True)
        p=Plot("large",minutes=(),bare=True);self.add(p.all)
        title=stamp("Claim, evidence,\nreasoning, prediction",RX,.3,TEXT,39,width=6.35,height=2.3)
        brand=label(SITE_NAME,RX,1.92,22,TEAL)
        lesson=label("Writing a Free Response",RX,-1.25,27)
        rule=Line([1.8,-1.73,0],[4.1,-1.73,0],color=GOLD,stroke_width=4)
        self.add(brand,lesson)
        self.play(FadeIn(title,shift=UP*.08),Create(rule),run_time=.55)
        self.finish()


class S01Question(SpokenScene):
    def construct(self):
        world(self,muted=True)
        p=Plot("large",minutes=(),bare=True);self.add(p.all)
        q=stamp("Is an enzyme’s best\ntemperature fixed?",RX,.25,TEXT,40,width=6.35,height=2.3)
        self.at("Textbooks")
        self.play(FadeIn(q,shift=UP*.12),run_time=.55)
        self.at("Run that assay longer")
        self.wait(.35)
        self.at("Is an enzyme's best temperature fixed")
        self.play(q[0].animate.set_stroke(GOLD),run_time=.45)
        self.finish()


class S02Experiment(SpokenScene):
    def construct(self):
        t,tube=world(self,muted=True)
        p=Plot("large",minutes=());self.add(p.all)
        self.at("Almeida and marana")
        self.play(t.cells[20].animate.set_opacity(1),run_time=.45)
        self.play(t.cells[60].animate.set_opacity(1),run_time=.45)
        self.at("five temperatures")
        self.play(Indicate(t.temps,color=BLUE,scale_factor=1.04),run_time=.55)
        # Curves settle before their measured peaks are named.
        c20,b20=p.curve(20),p.spread(20)
        self.at("test tube")
        self.play(Create(c20),FadeIn(b20),FadeIn(p.legends[20]),run_time=.85)
        self.at("Measured early")
        peak20=stamp("42 °C",4.69,-.35,GOLD,26)
        ring20=Circle(.13,color=GOLD).move_to(p.pt(42,100))
        self.play(Create(ring20),FadeIn(peak20),run_time=.45)
        self.at("warmer")
        self.play(Circumscribe(t.cells[20][3],color=GOLD,buff=.10),run_time=.55)
        c60,b60=p.curve(60),p.spread(60)
        self.play(Create(c60),FadeIn(b60),FadeIn(p.legends[60]),run_time=.8)
        self.at("Measured an hour in")
        peak60=stamp("37 °C",2.40,.05,GOLD,26)
        self.play(Create(Circle(.13,color=GOLD).move_to(p.pt(37,100))),FadeIn(peak60),run_time=.45)
        self.at("cooler")
        self.play(Circumscribe(t.cells[60][2],color=GOLD,buff=.10),run_time=.5)
        self.at("At 20 minutes")
        # The actual shared interval is [90,93]%: do not imply the means coincide.
        low=max(DATA[20][2]-SPREAD[20][2], DATA[20][3]-SPREAD[20][3])
        high=min(DATA[20][2]+SPREAD[20][2], DATA[20][3]+SPREAD[20][3])
        a,b=p.pt(37,(low+high)/2),p.pt(42,(low+high)/2)
        bracket=VGroup(Line(a,b,color=GOLD,stroke_width=3),
            Line(a+UP*.09,a+DOWN*.09,color=GOLD),Line(b+UP*.09,b+DOWN*.09,color=GOLD))
        note=stamp("spreads overlap",3.75,-1.22,GOLD,27)
        self.play(Create(bracket),FadeIn(note),run_time=.65)
        self.finish()


class S03RelativeActivity(SpokenScene):
    def construct(self):
        t,tube=world(self);p=Plot();self.add(p.all)
        self.at("Read the table carefully")
        tag=label("relative activity:\n% of block peak",-3.75,3.26,28,GOLD)
        self.play(FadeOut(t.title),run_time=.20)
        self.play(FadeIn(tag),run_time=.30)
        self.at("Each block scales")
        peaks=t.peaks();self.play(Create(peaks[0]),run_time=.4)
        self.play(Create(peaks[1]),run_time=.4)
        self.at("100 percent")
        self.play(*[Indicate(m,color=GOLD,scale_factor=1.04) for m in peaks],run_time=.6)
        self.at("That is why cooler readings look higher later")
        across=DoubleArrow([-4.55,-.27,0],[-2.85,-.27,0],color=RED,buff=0,
                          stroke_width=5,tip_length=.15,max_stroke_width_to_length_ratio=20)
        # Give the X its own proportions, rather than flattening it to the arrow.
        cross=VGroup(Line([-3.81,-.38,0],[-3.59,-.16,0],color=RED,stroke_width=5),
                     Line([-3.81,-.16,0],[-3.59,-.38,0],color=RED,stroke_width=5))
        cross.layout_ok="covered"
        self.play(GrowArrow(across),Create(cross),run_time=.6)
        self.at("Compare temperatures only within a block")
        # Arrows sit beside the numbers, with separate clear labels on the right.
        arrows=VGroup(*[DoubleArrow([x,2.13,0],[x,-.1,0],buff=0,color=BLUE,stroke_width=3)
                         for x in (-5.48,-3.64)])
        self.play(*[GrowArrow(a) for a in arrows],run_time=.6)
        self.play(FadeIn(stamp("Compare within each block",3.32,-1.12,BLUE,28,width=5.45,height=.91)),run_time=.55)
        self.finish()


class S04Claim(SpokenScene):
    def construct(self):
        world(self);large=Plot();self.add(large.all)
        compact=Plot("compact",spreads=False)
        self.at("Now build a scientific argument")
        self.play(ReplacementTransform(large.all,compact.all),run_time=.8)
        card=claim_card()
        self.play(FadeIn(card[0]),run_time=.35)
        self.at("Start with a claim")
        self.play(FadeIn(card[1]),run_time=.4)
        self.play(AddTextLetterByLetter(card[2]),run_time=1.25)
        self.at("A claim answers the question")
        self.wait(.35)
        self.at("Here")
        self.wait(.3)
        self.at("do not always speed")
        # The key predicate is picked out below the sentence, in a reserved slot.
        key=label("do not always speed",RX,-.82,30,GOLD)
        self.play(FadeIn(key),Create(underline(key)),run_time=.55)
        self.finish()


class S05Evidence(SpokenScene):
    def construct(self):
        t,tube=world(self);builder(self)
        evidence=evidence_card()
        self.at("Next comes evidence")
        self.play(FadeIn(evidence[0]),FadeIn(evidence[1]),run_time=.55)
        bad=label('“The data support this claim.”',RX,-1.03,27,RED)
        self.at("Writing the data support it")
        self.play(FadeIn(bad),run_time=.4)
        self.at("earns nothing")
        strike=Line(bad.get_left()+DOWN*.1,bad.get_right()+UP*.1,color=RED,stroke_width=3)
        strike.layout_ok="covered"
        no=label("no numbers: 0 pt",RX,-1.61,26,RED)
        self.play(Create(strike),FadeIn(no),run_time=.5)
        self.at("Real evidence cites")
        self.play(FadeOut(bad),FadeOut(strike),FadeOut(no),run_time=.3)
        marks=VGroup(*[underline(t.cells[m][i],BLUE) for m,i in ((20,3),(20,4),(60,2),(60,4))])
        self.play(Create(marks[:2]),FadeIn(evidence[2]),run_time=.5)
        self.at("units and a comparison")
        self.play(Create(marks[2:]),FadeIn(evidence[3]),run_time=.5)
        self.at("When asked to calculate percent change")
        formula=label("((final − initial) / initial) × 100",RX,-2.63,24)
        computed=label("computed",RX,-3.16,22)
        self.play(FadeIn(formula),FadeIn(computed),run_time=.45)
        self.at("show the substituted numbers too")
        full=evidence_card(True)
        self.play(FadeIn(full[4]),run_time=.4)
        self.play(FadeIn(full[5]),run_time=.4)
        self.finish()


class S06Reasoning(SpokenScene):
    def construct(self):
        t,tube=world(self);p,c,e,_=builder(self,evidence=True)
        self.at("Numbers alone still need a biological link")
        self.wait(.3)
        r=reasoning_card()
        self.at("That is reasoning")
        self.play(FadeIn(r[0]),FadeIn(r[1]),run_time=.45)
        # A plain triangle approaches the cartoon pocket: schematic collisions.
        tube.enzyme.clear_updaters()
        # Substrate sits inside the tube (inner wall at x = -4.19), beside the pocket.
        substrate=Triangle(color=WHITE,fill_color=WHITE,fill_opacity=.6).scale(.11).rotate(PI/2).move_to([-4.45,-2.15,0])
        self.add(substrate)
        self.at("Warming speeds collisions")
        self.play(substrate.animate.shift(LEFT*.25),run_time=.35)
        self.play(substrate.animate.shift(RIGHT*.25),run_time=.35)
        self.play(substrate.animate.shift(LEFT*.25),run_time=.22)
        self.play(substrate.animate.shift(RIGHT*.25),run_time=.22)
        self.at("yet excess heat")
        self.play(tube.motes.animate.set_opacity(.85),run_time=.4)
        self.at("disrupts hydrogen bonds")
        self.play(Transform(tube.enzyme,protein(True)),substrate.animate.shift(RIGHT*.10),run_time=.85)
        tube.name.become(label("hydrogen bonds\ndisrupted",-2.55,-1.80,24,ORANGE))
        self.at("unfolds the enzyme")
        self.play(Transform(tube.tag,label("schematic: denaturation",-3.75,-3.48,23,ORANGE)),run_time=.4)
        self.play(FadeIn(r[2]),run_time=.5)
        self.at("The authors linked the cooler peak")
        self.play(Circumscribe(r[0],color=GOLD,buff=.06),run_time=.6)
        self.at("denaturation over time")
        self.wait(.3)
        self.finish()


class S07GuidingIdea(SpokenScene):
    def construct(self):
        t,tube=world(self,unfolded=True);p,c,e,r=builder(self,True,True)
        self.at("Here is the core rule")
        # The existing three tiers become the argument, using the whole workspace.
        self.play(FadeOut(p.all),run_time=.35)
        header=label("JUSTIFIED ARGUMENT",RX,2.95,30,GREEN)
        self.play(c.animate.shift(UP*1.12),e.animate.shift(UP*.46),r.animate.shift(UP*.28),
                  FadeIn(header),run_time=.65)
        self.at("A strong argument joins")
        frame=RoundedRectangle(width=6.62,height=6.55,corner_radius=.16,color=GREEN,stroke_width=3).move_to([RX,.08,0])
        self.play(Create(frame),run_time=.65)
        self.at("claim")
        self.play(Indicate(c[1],color=TEAL,scale_factor=1.06),run_time=.5)
        self.at("numbered evidence")
        self.play(Indicate(e[1],color=BLUE,scale_factor=1.06),run_time=.5)
        self.at("biological reasoning")
        self.play(Indicate(r[1],color=ORANGE,scale_factor=1.06),run_time=.5)
        # Bracket stands clear of the GREEN frame (right edge x = 6.26), ticks pointing at each tier.
        bracket=VGroup(Line([6.50,-2.52,0],[6.50,1.72,0],color=GOLD,stroke_width=4),
            *[Line([6.50,y,0],[6.35,y,0],color=GOLD,stroke_width=4) for y in (-2.52,-.68,1.72)])
        self.play(Create(bracket),run_time=.45)
        self.at("Drop either the evidence or the mechanism")
        self.play(e[1:].animate.set_opacity(.5),run_time=.4)
        self.play(r[1:].animate.set_opacity(.5),run_time=.4)
        self.at("the justification falls short")
        self.play(frame.animate.set_stroke(RED),header.animate.set_color(RED),run_time=.4)
        self.wait(1.1)
        self.play(e[1:].animate.set_opacity(1),r[1:].animate.set_opacity(1),frame.animate.set_stroke(GREEN),header.animate.set_color(GREEN),run_time=.6)
        self.finish()


class S08PredictSetup(SpokenScene):
    def construct(self):
        t,tube=world(self);p=Plot("predict");self.add(p.all)
        self.at("The same assays kept running even longer")
        self.wait(.35)
        self.at("Now predict")
        third=t.third("predict")
        self.play(FadeIn(third,shift=RIGHT*.12),run_time=.6)
        self.at("the apparent optimum")
        self.play(Create(p.rings()),run_time=.5)
        self.at("mark")
        q=predict_question();self.play(FadeIn(q,shift=UP*.1),run_time=.6)
        self.at("Higher than equal to or lower than 37 degrees Celsius")
        self.wait(.35)
        self.finish()


class S09PredictPause(Scene):
    def construct(self):
        self.camera.background_color=BG
        predict_frame(self,drift=False)
        # Explicit five-second still pause takes precedence over the visual's ring.
        self.wait(5)


class S10Reveal(SpokenScene):
    def construct(self):
        t,tube,p,q,rings=predict_frame(self)
        self.at("Not higher")
        verdict=stamp("Not higher: stayed at 37 °C",RX,-2.29,GREEN,30,width=6.35,height=1.87)
        self.play(ReplacementTransform(q,verdict),run_time=.55)
        rev=t.third("reveal")
        self.play(ReplacementTransform(t.extra,rev),run_time=.6)
        green=p.curve(80)
        self.play(Create(green),FadeIn(p.legends[80]),run_time=.8)
        self.at("In the paper")
        self.wait(.3)
        self.at("stayed right at 37 degrees Celsius")
        self.play(Indicate(rings[1],color=GOLD,scale_factor=1.08),run_time=.6)
        self.at("Longer heating kept denaturing")
        tube.enzyme.clear_updaters()
        self.play(FadeOut(tube.name),run_time=.3)
        hotter=Tube(drift=True,unfolded=True,x=-2.45)
        # Reuse only the second tube's icon; the shared schematic tag stays below.
        hot=VGroup(hotter.liquid,hotter.glass,hotter.enzyme,hotter.motes)
        self.play(FadeIn(hot),run_time=.5)
        # Tube captions have their own clear strip beneath the data citation.
        labels=VGroup(label("≤ 37 °C",-5.12,-1.37,23),label("hotter",-2.45,-1.37,24,RED))
        self.play(FadeIn(labels),run_time=.4)
        self.at("the hotter tubes")
        drops=VGroup(*[Arrow(p.pt(temp,DATA[60][i]),p.pt(temp,DATA[80][i]),
                         buff=0,color=RED,stroke_width=6,max_tip_length_to_length_ratio=.45,
                         max_stroke_width_to_length_ratio=30)
                      for i,temp in ((3,42),(4,46))])
        # Drop tags on the 80-min table cells (42 and 46 °C) as well as on the plot.
        self.play(*[GrowArrow(a) for a in drops],
                  *[Circumscribe(rev[k],color=RED,buff=.08) for k in (4,5)],run_time=.8)
        self.at("so the peak could not climb back")
        self.play(Circumscribe(rings[1],color=GOLD,buff=.06),run_time=.55)
        self.at("At that cooler mark and below")
        stable=VMobject(color=GREEN,stroke_width=6).set_points_as_corners([p.pt(x,y) for x,y in zip(TEMPS[:3],DATA[80][:3])])
        self.play(Create(stable),run_time=.6)
        self.at("it stayed stable")
        self.wait(.3)
        self.finish()


class S11ScopeCaveat(SpokenScene):
    def construct(self):
        t,tube=world(self,third="reveal");p=Plot("predict",(20,60,80));self.add(p.all,p.rings())
        self.at("Keep the scope honest too")
        self.play(FadeOut(tube.name),run_time=.35)
        self.at("These readings come from one purified enzyme")
        first=label("1 purified enzyme\nin tube",-2.45,-1.72,26)
        self.play(FadeIn(first),run_time=.5)
        self.at("not a living animal")
        second=label("not a\nliving animal",-2.45,-2.74,26).align_to(first,LEFT)
        self.play(FadeIn(second),run_time=.5)
        self.at("Other enzymes have different stabilities")
        self.wait(.35)
        self.at("so assay length can shift")
        note=stamp("Optimum depends\non assay time",RX,-2.29,GOLD,33,width=6.35,height=1.87)
        self.play(FadeIn(note),run_time=.55)
        self.finish()


class S12SixTypes(SpokenScene):
    def construct(self):
        t,tube=world(self,third="reveal")
        self.at("That same toolkit")
        self.play(t.cells[20].animate.set_opacity(.4),t.cells[60].animate.set_opacity(.4),t.extra.animate.set_opacity(.4),run_time=.45)
        header=label("90 min · 34 pts",RX,2.88,33)
        self.play(FadeIn(header),run_time=.4)
        self.at("all six free response question types")
        # Six question tiles fill the workspace, then become the long and short cards.
        tiles=VGroup(*[stamp(f"Q{n}",RX+(n-3.5)*1.0,-.95,TEXT,28,width=.85,height=.75) for n in range(1,7)])
        self.play(LaggedStart(*[FadeIn(q,shift=UP*.08) for q in tiles],lag_ratio=.15),run_time=.9)
        long=stamp("2 Long · 9 pts each\nQ1 Results · Q2 Graphing\ngraph & analyse",RX,1.35,TEXT,29,width=6.35,height=1.85)
        self.at("Two long questions")
        self.play(ReplacementTransform(tiles[:2],long),run_time=.6)
        short=stamp("4 Short · 4 pts each\nQ3–Q6: design, disruption,\nmodel, data",RX,-.95,TEXT,28,width=6.35,height=2.0)
        self.at("while four short questions")
        self.play(ReplacementTransform(tiles[2:],short),run_time=.6)
        dots=VGroup(*[Dot([x,-2.52,0],radius=.12,color=co) for x,co in zip(np.linspace(1,4.9,5),(TEAL,BLUE,ORANGE,GREEN,PURPLE))])
        self.at("Each part's task verb")
        self.play(FadeIn(dots),run_time=.45)
        self.play(FadeIn(label("The verb names the move.",RX,-3.10,29,GOLD)),run_time=.45)
        self.finish()


class S13StatsAndBigger(SpokenScene):
    def construct(self):
        world(self,third="reveal")
        self.at("Two final habits")
        top=RoundedRectangle(width=6.35,height=2.75,corner_radius=.12,color=TEXT,stroke_width=1.7).move_to([RX,1.69,0])
        self.play(FadeIn(top),run_time=.4)
        # A threshold reference, not a sketched probability distribution.
        rule=label("1 df: χ² > 3.84 → reject null",RX,2.62,28)
        prob=label("p = 0.05",RX,2.08,24)
        critical_x=.35+(3.84/8)*(5.55-.35)  # explicit chi-square ruler, 0..8
        threshold=VGroup(Line([.35,1.58,0],[critical_x,1.58,0],color=TEXT,stroke_width=4),
            Line([critical_x,1.58,0],[5.55,1.58,0],color=GREEN,stroke_width=4),
            Line([critical_x,1.43,0],[critical_x,1.73,0],color=GOLD,stroke_width=3))
        self.play(FadeIn(rule),FadeIn(prob),Create(threshold),run_time=.65)
        self.at("Rejecting the null supports a hypothesis")
        good=label("supports ✓",1.39,.84,30,GREEN)
        self.play(FadeIn(good),run_time=.4)
        self.at("yet never proves it")
        bad=label("proves ✗",4.48,.84,30,RED)
        self.play(FadeIn(bad),run_time=.35)
        strike=Line(bad.get_left()+DOWN*.12,bad.get_right()+UP*.12,color=RED,stroke_width=3)
        strike.layout_ok="covered";self.play(Create(strike),run_time=.25)
        bottom=RoundedRectangle(width=6.35,height=3.16,corner_radius=.12,color=TEXT,stroke_width=1.7).move_to([RX,-1.55,0])
        self.at("When asked to relate a result")
        self.play(FadeIn(bottom),run_time=.4)
        self.play(FadeIn(label("relate to bigger idea",RX,-.42,28)),
                  FadeIn(label("made-up data",RX,-.94,22)),run_time=.4)
        observed=stamp("mitotic index ↑",RX,-1.59,BLUE,29,width=5.3,height=.66)
        self.play(FadeIn(observed),run_time=.4)
        principle=label("cell-cycle regulation",RX,-2.86,29,GOLD)
        self.at("name the larger biological principle")
        self.play(FadeIn(principle),run_time=.4)
        self.at("Then show how the finding fits it")
        arrow=Arrow([RX,-1.97,0],[RX,-2.64,0],buff=0,color=GOLD,stroke_width=6,
                    max_tip_length_to_length_ratio=.32,max_stroke_width_to_length_ratio=20)
        self.play(GrowArrow(arrow),run_time=.55)
        self.finish()


class S14IdeaReturn(SpokenScene):
    def construct(self):
        t,tube=world(self,third="reveal")
        gold=SurroundingRectangle(t.extra[3],color=GOLD,buff=.1,stroke_width=2)
        self.add(gold)
        prediction=stamp("PREDICT",RX,2.07,PURPLE,33,width=5.6,height=.9)
        self.at("When a part asks you to justify a prediction")
        self.play(FadeIn(prediction),run_time=.5)
        self.at("never leave it standing alone")
        self.wait(.35)
        evidence=stamp("EVIDENCE",RX,.77,BLUE,32,width=5.6,height=.9)
        reason=stamp("REASONING",RX,-.53,ORANGE,32,width=5.6,height=.9)
        self.at("Anchor it to the evidence on the page")
        self.play(FadeIn(evidence),run_time=.5)
        self.at("and the biology underneath")
        self.play(FadeIn(reason),run_time=.5)
        frame=RoundedRectangle(width=6.35,height=4.45,corner_radius=.14,color=GREEN,stroke_width=3).move_to([RX,1.05,0])
        justified=label("JUSTIFIED",RX,2.91,28,GREEN)
        self.at("A justified prediction")
        self.play(Create(frame),FadeIn(justified),run_time=.55)
        # Type the takeaway as it is spoken, so it is complete well before the end card.
        line=label("A justified prediction carries\nits evidence and its reason.",RX,-2.42,30,GOLD)
        self.play(AddTextLetterByLetter(line),run_time=1.4)
        self.finish()


class S15End(EndCard):
    LINE="A justified prediction carries its evidence and its reason."
