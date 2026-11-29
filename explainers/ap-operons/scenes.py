"""Chapter 1: A Switch That Food Flips.

Shared geometry: DNA y=-0.25; lac promoter x=-3.25, operator x=-1.75;
structural genes x=-0.15,1.65,3.45; output gauge x=5.65.  Colours follow
CHAPTERS.md. All cartoons and gauges are schematic. The sole plot evaluates
the three illustrative equations in CHAPTERS.md, without hand-drawn curves.
"""
from bp_style import *

ORANGE = "#F29E4C"
WHITE = "#FFFFFF"
LESSON_TITLE = "Operons: Genes That Switch On and Off Together"


def label(s, x, y, size=28, color=TEXT):
    return T(s, size, color).move_to([x, y, 0])


def block(s, x, y, color=GREEN, w=1.55, h=.72, size=28):
    box = RoundedRectangle(width=w, height=h, corner_radius=.13,
                           stroke_color=color, stroke_width=2.5,
                           fill_color=color, fill_opacity=.18).move_to([x,y,0])
    return VGroup(box, label(s,x,y,size,color) if s else VMobject())


def heading(s):
    return label(s,0,3.35,34)


def world(moving=True):
    wall = RoundedRectangle(width=12.9,height=6.15,corner_radius=1.1,
                            stroke_color=TEXT,stroke_opacity=.32,stroke_width=2,
                            fill_color=BLUE,fill_opacity=.025).shift(DOWN*.1)
    tag = label("E. coli · schematic",-4.65,-2.75,22)
    dots=VGroup()
    for i,(x,y) in enumerate([(-5.5,2.1),(-3,2.6),(1.2,2.5),(4.6,1.8),(-3.8,-2),(3.8,-2.4)]):
        d=Dot([x,y,0],radius=.035,color=TEXT).set_opacity(.22)
        if moving:
            d.phase=i
            d.base=np.array([x,y,0.])
            d.clock=0
            def drift(m,dt):
                m.clock+=dt
                m.move_to(m.base+np.array([.09*np.sin(m.clock*.45+m.phase),.08*np.sin(m.clock*.36+m.phase),0]))
            d.add_updater(drift)
        dots.add(d)
    return VGroup(wall,tag,dots)


class Track:
    def __init__(self, names=True, regulatory=True):
        self.line=Line([-6.05,-.25,0],[4.6,-.25,0],color=WHITE,stroke_width=3)
        self.prom=block("promoter" if names else "",-3.25,-.25,WHITE,1.6,.68,22)
        self.op=block("operator" if names else "",-1.75,-.25,ORANGE,.8,.68,22)
        # Operator label sits below its narrow site, never shrunk to fit.
        if names:
            self.op[1].move_to([-1.75,-.95,0])
        self.genes=VGroup(*[block(s if names else "",x,-.25,GREEN,1.55,.8,28)
                               for s,x in zip(("lacZ","lacY","lacA"),(-.15,1.65,3.45))])
        self.regprom=Rectangle(width=.22,height=.55,color=WHITE,fill_opacity=.3).move_to([-6.05,-.25,0])
        self.reg=block("lacI" if names else "",-5.05,-.25,RED,1.5,.8,28)
        self.regnote=label("separate gene\nown promoter",-5.15,-1.2,22,RED)
        # Deliberate gap in DNA separates the independent transcription units.
        self.line=VGroup(*[Line([a,-.25,0],[b,-.25,0],color=WHITE,stroke_width=3)
                          for a,b in [(-6.25,-6.16),(-5.94,-5.8),(-4.3,-4.05),
                                      (-2.45,-2.15),(-1.35,-.925),(.625,.875),
                                      (2.425,2.675),(4.225,4.6)]])
        self.brace=VGroup(Line([-4.08,-1.55,0],[4.24,-1.55,0],color=GREEN),
                          Line([-4.08,-1.55,0],[-4.08,-1.38,0],color=GREEN),
                          Line([4.24,-1.55,0],[4.24,-1.38,0],color=GREEN),
                          label("lac operon",.35,-1.93,28,GREEN))
        self.core=VGroup(self.line,self.prom,self.op,self.genes)
        self.regulatory=VGroup(self.regprom,self.reg,self.regnote)
        self.all=VGroup(self.core,self.brace)
        if regulatory:
            self.all.add(self.regulatory)


def polymerase(x=-2.95,y=.62,named=True):
    return block("RNA\npolymerase" if named else "",x,y,BLUE,1.9,1.0,22)


def repressor(x=-1.75,y=.65,opened=False,sealed=False,named=True):
    # A U-shaped geometric clamp, not a molecular structure. Pocket is on its right.
    pts=([[-.67,-.6],[-.67,.4],[.67,.4],[.67,-.6],[.38,-.6],[.38,.1],[-.38,.1],[-.38,-.6]]
         if not opened else [[-.92,-.45],[-.63,.48],[.63,.48],[.92,-.45],[.62,-.6],[.35,.13],[-.35,.13],[-.62,-.6]])
    body=Polygon(*[[a+x,b+y,0] for a,b in pts],color=RED,fill_color=RED,fill_opacity=.65,stroke_width=3)
    pocket=Rectangle(width=.25,height=.28,color=RED,fill_color=BG,fill_opacity=1).move_to([x+.68,y+.12,0])
    if sealed:
        pocket.set_fill(RED,1)
    g=VGroup(body,pocket)
    if named:
        g.add(label("repressor",x,y+.92,28,RED))
    return g


def signal(s="allolactose",x=0,y=2,w=2.0):
    # Notched badge (geometric, schematic).
    box=Polygon([-w/2,-.35,0],[w/2,-.35,0],[w/2,.12,0],[w/2-.22,.35,0],[-w/2,.35,0],
                color=GOLD,fill_color=GOLD,fill_opacity=.25,stroke_width=2.5).shift([x,y,0])
    return VGroup(box,label(s,x,y,24,GOLD))


class Gauge:
    def __init__(self,level="low"):
        self.frame=RoundedRectangle(width=.7,height=3.0,corner_radius=.12,color=GREEN,
                                    fill_color=BG,fill_opacity=1).move_to([5.65,.1,0])
        self.fill=self.amount(level)
        self.title=label("enzyme\noutput",5.65,2.1,24,GREEN)
        self.caption=self.text(level)
        self.all=VGroup(self.frame,self.fill,self.title,self.caption)
    def amount(self,level):
        h={"low":.13,"high":2.8,"?":.01}[level]
        return Rectangle(width=.5,height=h,stroke_width=0,fill_color=GREEN,fill_opacity=.85).move_to([5.65,-1.3+h/2,0])
    def text(self,level):
        return label({"low":"basal trickle\n(not zero)","high":"high","?":"?"}[level],5.6,-1.95,22,GREEN)
    def change(self,scene,level,time=1):
        newcaption=self.text(level)
        scene.play(Transform(self.fill,self.amount(level)),FadeOut(self.caption),FadeIn(newcaption),run_time=time)
        self.caption=newcaption


def mrna(y=-1.35):
    # One uninterrupted message, with three coding regions represented on it.
    line=Line([-1,-1.35,0],[4.15,-1.35,0],color=GREEN,stroke_width=5).set_y(y)
    return VGroup(line,*[Rectangle(width=1.35,height=.18,color=GREEN,fill_opacity=.7).move_to([x,y,0])
                         for x in (-.15,1.65,3.45)])


def broken(t):
    t.reg[0].set_fill(opacity=.03)
    t.reg[1].move_to([-4.8,-.95,0])
    crack=VMobject(color=RED,stroke_width=4).set_points_as_corners([[-4.9,.15,0],[-4.65,-.08,0],[-4.95,-.32,0],[-4.7,-.65,0]])
    return crack


def question_card():
    return label("Predict: repressor gene broken.\nEnzyme without lactose?",.5,-2.0,36)


def prediction(moving=False):
    w=world(moving);t=Track();g=Gauge("?");p=polymerase(-3, .75)
    # Reserve bottom for the exact repeated question.
    t.all.remove(t.brace);t.regnote.set_y(.85)
    c=broken(t)
    q=question_card()
    h=heading("Repressor gene broken · no lactose")
    return VGroup(w,t.all,c,g.all,p,q,h),t,g,p,q


class S00Title(TitleCard):
    TITLE="A Switch That Food Flips"
    LESSON=LESSON_TITLE
    def construct(self):
        w=world();line=Line([-5.6,-.8,0],[5.6,-.8,0],color=WHITE,stroke_width=3)
        self.add(w,line)
        title=label(self.TITLE,0,.85,48)
        lesson=label("Operons: Genes That Switch\nOn and Off Together",0,2.05,24)
        self.play(FadeIn(title),FadeIn(lesson),run_time=.5)
        self.wait(1.5)


class S01Question(SpokenScene):
    def construct(self):
        small=VGroup(RoundedRectangle(width=2.7,height=3.2,corner_radius=1,color=TEXT,stroke_width=2),
                     label("E. coli",0,0,30),label("schematic",0,-.65,22)).move_to([-4.95,.6,0])
        glu=block("glucose",-4.95,2.65,TEAL,2.1,.65,26)
        lac=block("lactose",-4.95,-1.55,GOLD,2.1,.65,26)
        # House-style affine data coordinates: plot occupies most of the height.
        def pt(t,y): return np.array([-2.65+t/8*7.85,-1.45+y*3.65,0])
        axes=VGroup(Line(pt(0,0),pt(8,0),color=TEXT),Line(pt(0,0),pt(0,1),color=TEXT),
                    Line(pt(8,0),pt(8,1),color=TEXT))
        ticks=VGroup()
        for t in (0,2,4,6,8): ticks.add(label(str(t),pt(t,0)[0],-1.78,22))
        for y in (0,1):
            ticks.add(label(str(y),-3.0,pt(0,y)[1],22),label(str(y),5.5,pt(8,y)[1],22))
        titles=VGroup(label("culture density (relative)",-.8,2.65,24),
                      label("sugar left (relative)",4.25,3.15,22),
                      label("time (hours)",1.2,-2.2,24),
                      label("computed (illustrative model)",1.2,3.65,22))
        def graph(f,col,width=3,opacity=1):
            return VMobject(color=col,stroke_width=width,stroke_opacity=opacity).set_points_as_corners([pt(t,f(t)) for t in np.linspace(0,8,321)])
        growth=graph(lambda t:.05+.4/(1+np.exp(-3.5*(t-1.6)))+.5/(1+np.exp(-3*(t-6))),WHITE,4)
        glucose=graph(lambda t:1/(1+np.exp(3.5*(t-1.8))),TEAL,2,.65)
        lactose=graph(lambda t:1/(1+np.exp(3*(t-6))),GOLD,2,.65)
        self.add(small,axes,ticks,titles)
        self.at("Give")
        self.play(FadeIn(glu),run_time=.35)
        self.at("and lactose")
        self.play(FadeIn(lac),Create(glucose),Create(lactose),run_time=.8)
        self.at("and it grows")
        self.play(Create(growth),run_time=2.1,rate_func=linear)
        pause=VGroup(Line(pt(3,.53),pt(4.5,.53),color=WHITE),
                     Line(pt(3,.53),pt(3,.49),color=WHITE),Line(pt(4.5,.53),pt(4.5,.49),color=WHITE),
                     label("diauxie pause",pt(3.75,0)[0],1.06,26))
        self.at("That two step growth")
        self.play(FadeIn(pause),run_time=.5)
        self.at("Why would")
        q=label("Why make lactose enzymes\nonly when lactose arrives?",0,-3.05,36)
        self.play(FadeIn(q),run_time=.5)
        self.finish()


class S02Cost(SpokenScene):
    def construct(self):
        self.add(world(),heading("Making enzymes has a cost"))
        enzyme=block("enzyme",-3.5,.75,GREEN,2.8,1.8,34)
        tokens=VGroup(*[Square(.45,color=TEXT,fill_opacity=.85).move_to([-4.2+i*.7,-1.3,0]) for i in range(3)])
        names=label("energy + materials",-3.5,-2.05,26)
        self.add(enzyme,tokens,names)
        self.at("Building enzymes")
        self.play(Rotate(enzyme,angle=TAU),run_time=1.4)
        self.at("energy and raw materials")
        self.play(*[t.animate.set_fill(opacity=.04) for t in tokens],run_time=.8)
        self.play(enzyme[0].animate.set_fill(opacity=.04),*[t.animate.set_fill(opacity=.85) for t in tokens],run_time=.7)
        high=Rectangle(width=3.2,height=.65,color=GREEN,fill_opacity=.8).move_to([2.5,1.25,0])
        low=Rectangle(width=.15,height=.65,color=GREEN,fill_opacity=.8).move_to([.975,-.65,0])
        outlines=VGroup(*[Rectangle(width=3.2,height=.65,color=GREEN).move_to([2.5,y,0]) for y in (1.25,-.65)])
        self.at("Some genes")
        self.play(FadeIn(outlines),GrowFromEdge(high,LEFT),FadeIn(low),run_time=.6)
        self.at("constitutive expression")
        a=label("constitutive: always on",2.5,2.05,28,GREEN)
        self.play(FadeIn(a),run_time=.4)
        self.at("Others wait quietly")
        self.play(Indicate(low,color=GREEN,scale_factor=1.1),run_time=.6)
        self.at("a signal turns them on")
        sig=signal("signal",.1,-.65,1.2)
        self.play(FadeIn(sig),run_time=.3)
        self.play(Transform(low,high.copy().set_y(-.65)),run_time=.7)
        b=label("inducible: on when needed",2.35,-1.5,28,GREEN)
        self.play(FadeIn(b),run_time=.4)
        self.at("Switching shapes")
        self.play(FadeOut(sig),*[Indicate(t,color=TEXT,scale_factor=1.06) for t in tokens],run_time=.7)
        self.finish()


class S03OperonMap(SpokenScene):
    def construct(self):
        t=Track()
        for gene in t.genes:
            gene[0].stretch_to_fit_height(1.4)
            gene[1].scale(1.15)
        self.add(world(),heading("One switch, related genes"),t.line[4:])
        self.at("In E coli")
        self.play(LaggedStart(*[FadeIn(g[0]) for g in t.genes],lag_ratio=.18),run_time=.9)
        self.at("three lactose handling genes")
        self.play(*[FadeIn(g[1]) for g in t.genes],run_time=.45)
        self.play(FadeIn(t.prom[0]),FadeIn(t.line[3]),run_time=.35)
        self.at("one promoter")
        self.play(FadeIn(t.prom[1]),run_time=.35)
        self.at("Right beside it")
        self.play(FadeIn(t.op[0]),run_time=.5)
        self.at("called the operator")
        self.play(FadeIn(t.op[1]),run_time=.4)
        self.at("Together they form")
        self.play(Create(VGroup(*t.brace[:3])),run_time=.55)
        self.at("lac operon")
        self.play(FadeIn(t.brace[3]),run_time=.4)
        self.at("Upstream")
        self.play(FadeIn(t.reg[0]),FadeIn(t.regprom),FadeIn(t.line[:3]),run_time=.6)
        self.at("separate regulatory gene")
        self.play(FadeIn(t.reg[1]),FadeIn(t.regnote),run_time=.5)
        r=repressor(-4.8,1.2,named=False)
        self.at("It makes")
        self.play(FadeIn(r),run_time=.25)
        self.at("repressor protein continually")
        self.play(FadeIn(label("repressor",-4.8,2.4,28,RED)),run_time=.4)
        self.play(r.animate.shift(RIGHT*1.3),FadeIn(repressor(-5.3,1.2,named=False).scale(.6)),run_time=.8)
        self.finish()


class S04Polycistronic(SpokenScene):
    def construct(self):
        t=Track();t.all.remove(t.brace)
        self.add(world(),heading("One message → three proteins"),t.all)
        p=polymerase();m=mrna()
        self.at("Sharing one promoter")
        self.play(FadeIn(p),run_time=.6)
        self.at("RNA polymerase")
        self.play(p.animate.set_x(3.45),Create(m),run_time=2.6,rate_func=linear)
        self.at("one polycystronic messenger RNA")
        msg=label("one polycistronic mRNA",1.55,-2,28,GREEN)
        self.play(FadeOut(p),FadeIn(msg),run_time=.55)
        rings=VGroup(*[Circle(.28,color=TEXT,stroke_width=4).move_to([x,-1.35,0]) for x in (-.6,1.2,3)])
        self.at("Ribosomes")
        self.play(FadeIn(rings),FadeIn(label("ribosomes",-2.8,-1.45,24)),run_time=.5)
        proteins=VGroup(*[block("",x,1.35,GREEN,1.8,1.0) for x in (-.15,1.95,4.05)])
        self.at("read that single message")
        self.play(rings.animate.shift(RIGHT*.55),run_time=1)
        self.at("three separate proteins")
        self.play(*[TransformFromCopy(r,pr) for r,pr in zip(rings,proteins)],run_time=.8)
        self.at("lactose transporter")
        self.play(FadeIn(label("permease",1.95,2.25,24,GREEN)),run_time=.4)
        self.at("splitting enzyme")
        self.play(FadeIn(label("β-galactosidase",-.45,2.25,24,GREEN)),
                  FadeIn(label("third enzyme",4.2,2.25,24,GREEN)),run_time=.4)
        self.at("All three rise and fall together")
        together=label("rise and fall together",1.95,-2.65,28,GREEN)
        self.play(FadeIn(together),run_time=.5)
        self.play(*[pr[0].animate.set_fill(opacity=.5) for pr in proteins],run_time=.5)
        self.finish()


class S05Repressed(SpokenScene):
    def construct(self):
        t=Track();g=Gauge();r=repressor(-4.8,1.25);p=polymerase(-3.5,.75)
        g.all.remove(g.caption)
        self.add(world(),heading("No lactose"),t.all,g.all,r)
        self.at("Without lactose")
        self.play(r.animate.set_x(-1.75),run_time=1.0)
        self.at("active shape")
        self.play(Transform(r,repressor()),run_time=.65)
        self.at("grips the operator")
        self.play(r.animate.shift(DOWN*.22),run_time=.5)
        self.at("Sitting between")
        self.play(FadeIn(p),run_time=.55)
        self.at("it blocks RNA polymerase")
        self.play(p.animate.shift(RIGHT*.12),run_time=.45)
        self.play(p.animate.shift(LEFT*.12),run_time=.4)
        self.at("negative control")
        neg=label("negative control",1.8,2.1,32,RED)
        self.play(FadeIn(neg),run_time=.45)
        self.at("Repression leaks slightly")
        tiny=mrna().scale(.2).move_to([-.9,-1.24,0])
        self.play(r.animate.shift(UP*.25),run_time=.25)
        self.play(tiny.animate.shift(RIGHT*2.6),run_time=.8)
        self.play(r.animate.shift(DOWN*.25),FadeOut(tiny),run_time=.25)
        self.at("low basal trickle")
        self.play(Indicate(g.fill,color=GREEN,scale_factor=1.1),FadeIn(g.caption),run_time=.6)
        self.finish()


class S06Inducer(SpokenScene):
    def construct(self):
        t=Track();g=Gauge();r=repressor(y=.43);p=polymerase(-3.75,.75)
        self.add(world(),heading("Lactose arrives"),t.all,g.all,r,p)
        # Wall entry and the spare basal proteins live above the carried DNA.
        gate=VGroup(Line([-5.25,2.72,0],[-5.25,2.48,0],color=GREEN,stroke_width=9),
                    Line([-5.25,1.82,0],[-5.25,1.58,0],color=GREEN,stroke_width=9),
                    label("permease",-5.55,1.2,24,GREEN))
        lac=block("lactose",-5.6,2.15,GOLD,1.45,.65,24)
        
        self.at("When lactose arrives")
        self.play(FadeIn(lac),FadeIn(gate),run_time=.4)
        self.at("basal permease")
        self.play(lac.animate.move_to([-2.15,2.25,0]),run_time=1.1)
        beta=block("β-galactosidase",1.1,2.25,GREEN,3.1,.85,24)
        self.at("Beta galactosidase")
        self.play(FadeIn(beta),run_time=.6)
        badge=signal("allolactose",-2.15,2.25,2.3)
        self.at("converts a little")
        self.play(ReplacementTransform(lac,badge),run_time=.7)
        self.at("the natural inducer")
        inducer=label("inducer",-4.05,2.25,28,GOLD)
        self.play(FadeIn(inducer),run_time=.4)
        self.at("Allolactose binds")
        self.play(FadeOut(gate),FadeOut(beta),FadeOut(inducer),badge.animate.move_to([.3,2.25,0]),run_time=.35)
        self.play(badge.animate.move_to([.3,.65,0]),run_time=.4)
        self.at("repressor protein")
        self.play(Indicate(r,color=RED,scale_factor=1.03),run_time=.45)
        self.at("not the DNA")
        self.play(FadeIn(label("binds repressor",2.15,2.65,30,GOLD)),run_time=.45)
        self.at("changes its shape")
        self.play(Transform(r,repressor(opened=True,y=.75)),badge.animate.shift(UP*.32),run_time=.6)
        self.at("repressor releases")
        self.play(r.animate.shift(UP*.9),badge.animate.shift(UP*.9),run_time=.75)
        self.at("polymerase rolls through")
        m=mrna()
        self.play(p.animate.set_x(3.45),Create(m),FadeOut(t.brace),run_time=1.2)
        self.at("enzyme levels climb")
        g.change(self,"high",.85)
        self.finish()


class S07NotDna(SpokenScene):
    def construct(self):
        t=Track();t.all.remove(t.brace);g=Gauge("high")
        badge=signal(x=.3,y=1.65,w=2.3);r=repressor(-1.75,1.3,opened=True)
        self.add(world(),heading("What does the inducer touch?"),t.all,g.all,r,badge)
        self.at("Notice what")
        self.play(badge.animate.move_to([.3,.6,0]),run_time=.9)
        self.at("Neither lactose nor allolactose")
        cross=Cross(VGroup(t.prom[0],t.op[0]),stroke_color=RED,stroke_width=5)
        for part in cross.get_family():
            part.layout_ok=["covered","straddle"]
        self.play(Create(cross),run_time=.6)
        self.at("promoter or operator DNA")
        never=label("never binds DNA",1.5,2.5,32,RED)
        self.play(FadeIn(never),run_time=.4)
        self.play(badge.animate.move_to([.3,1.65,0]),run_time=.7)
        self.at("Think of a key")
        self.play(FadeOut(g.all),FadeOut(never),FadeOut(cross),run_time=.4)
        # A toolbox analogy below the same DNA. Tools are solid geometric cartoons.
        box=Rectangle(width=3.8,height=1.15,color=TEXT,fill_color=TEXT,fill_opacity=.08).move_to([1.45,-2,0])
        tools=VGroup(*[RoundedRectangle(width=.4,height=.75,corner_radius=.07,color=GREEN,fill_color=GREEN,fill_opacity=.65).move_to([x,-1.9,0]) for x in (.35,1.45,2.55)])
        lid=Line([-.45,-1.4,0],[3.35,-1.4,0],color=TEXT,stroke_width=8)
        clasp=block("",1.45,-1.4,ORANGE,.5,.5)
        lock=VGroup(Arc(radius=.28,start_angle=0,angle=PI,color=RED,stroke_width=5).move_to([1.45,-1.1,0]),
                    block("",1.45,-1.5,RED,.65,.55))
        key=VGroup(Circle(.15,color=GOLD),Line([.15,0,0],[.7,0,0],color=GOLD),Line([.6,0,0],[.6,-.15,0],color=GOLD)).move_to([.25,-1.45,0])
        self.play(FadeIn(box),FadeIn(lid),FadeIn(clasp),FadeIn(lock),FadeIn(key),run_time=.7)
        self.at("padlock on a toolbox")
        self.play(key.animate.shift(RIGHT*.8),run_time=.6)
        self.at("Unlocking the repressor")
        self.play(Rotate(key,angle=PI/2),lock.animate.shift(UP*.2+RIGHT*.75),run_time=.7)
        self.at("opens all three genes")
        self.play(Rotate(lid,angle=.12,about_point=lid.get_left()),FadeIn(tools),run_time=.8)
        self.finish()


class S08PredictSetup(SpokenScene):
    def construct(self):
        w=world(False);t=Track();g=Gauge("?");p=polymerase(-3,.75)
        t.all.remove(t.brace);t.regnote.set_y(.85)
        h=heading("Test the switch")
        self.add(w,t.all,g.all,h)
        self.at("Now test that switch")
        self.play(Indicate(t.reg,color=RED,scale_factor=1.05),run_time=.6)
        self.at("Break the repressor gene")
        c=broken(t)
        self.play(Create(c),run_time=.6)
        self.at("no working repressor protein")
        self.play(Transform(h,heading("Repressor gene broken")),run_time=.5)
        self.at("Keep lactose out")
        self.play(Transform(h,heading("Repressor gene broken · no lactose")),FadeIn(p),run_time=.6)
        self.at("Will this cell make")
        self.play(FadeIn(question_card()),run_time=.5)
        self.finish()


class S09Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        frame,*_=prediction(False)
        self.add(frame)
        # Previous question held still for exactly 5 s; a countdown ring marks the pause.
        left=ValueTracker(1.0)
        base=Circle(radius=.3,color=TEXT,stroke_width=3).set_stroke(opacity=.25).move_to([-6.2,3.35,0])
        ring=always_redraw(lambda: Arc(radius=.3,start_angle=PI/2,angle=-TAU*max(left.get_value(),.002),
                                       color=TEXT,stroke_width=5).move_arc_center_to([-6.2,3.35,0]))
        self.add(base,ring)
        self.play(left.animate.set_value(0),run_time=5,rate_func=linear)


class S10Reveal(SpokenScene):
    def construct(self):
        frame,t,g,p,q=prediction(True);self.add(frame)
        self.at("Yes")
        self.play(FadeOut(q),FadeOut(g.caption),run_time=.4)
        g.caption.set_opacity(0)
        self.at("With no repressor")
        self.play(Indicate(t.op[0],color=ORANGE,scale_factor=1.08),run_time=.55)
        self.at("nothing blocks RNA polymerase")
        self.play(p.animate.set_x(3.45),run_time=1.2)
        self.at("cell transcribes all three genes")
        m=mrna(-1.05)
        self.play(Create(m),run_time=1)
        proteins=VGroup(*[block("protein",x,-2.05,GREEN,1.7,.8,24) for x in (-.15,1.85,3.85)])
        self.at("continually even without lactose")
        self.play(FadeIn(proteins),run_time=.65)
        g.change(self,"high",.9)
        self.at("Breaking the repressor")
        self.play(Indicate(t.reg,color=RED,scale_factor=1.04),run_time=.6)
        self.at("constitutive expression")
        self.play(Transform(frame[-1],heading("constitutive: always on")),run_time=.55)
        self.finish()


class S11LockedOff(SpokenScene):
    def construct(self):
        t=Track();g=Gauge();p=polymerase(-3.5,.75)
        self.add(world(),heading("A different repressor mutation"),t.all,g.all)
        r=repressor(y=.43)
        self.at("Not every repressor mutation")
        self.play(FadeIn(r),run_time=.65)
        self.at("Alter the inducer pocket")
        self.play(Transform(r,repressor(y=.43,sealed=True)),run_time=.6)
        self.at("still grips the operator")
        self.play(FadeIn(p),run_time=.4)
        g.change(self,"low",.6)
        self.at("cannot bind allolactose")
        note=label("cannot bind inducer",1.7,2.45,30,RED)
        self.play(FadeIn(note),run_time=.5)
        lac=block("lactose",3.5,1.6,GOLD,1.8,.7,26)
        badge=signal("allolactose",1, .85,2.2)
        self.at("Add lactose")
        self.play(FadeIn(lac),FadeIn(badge),run_time=.55)
        self.at("badge bounces off")
        self.play(badge.animate.shift(LEFT*.4),run_time=.35)
        self.play(badge.animate.shift(RIGHT*.4+DOWN*.0),run_time=.5)
        self.at("clamp stays shut")
        self.play(p.animate.shift(RIGHT*.12),run_time=.35)
        self.play(p.animate.shift(LEFT*.12),run_time=.35)
        self.at("locking the operon off")
        self.play(Transform(note,label("locked off: never inducible",1.35,2.45,28,RED)),run_time=.5)
        self.finish()


def recap_row(y,active):
    line=VGroup(*[Line([a,y,0],[b,y,0],color=WHITE,stroke_width=3)
                  for a,b in [(-4.8,-4.675),(-4.025,-3.55),(-2.95,-2.55),
                              (-1.05,-.75),(.75,1.05),(2.55,3.7)]])
    prom=block("P",-4.35,y,WHITE,.65,.6,24)
    op=block("O",-3.25,y,ORANGE,.6,.6,24)
    genes=VGroup(*[block(n,x,y,GREEN,1.5,.75,26) for n,x in zip(("lacZ","lacY","lacA"),(-1.8,0,1.8))])
    p=polymerase(2.25 if active else -4.9,y+.9)
    r=repressor(-3.25,y+.63,named=False)
    if active:r=repressor(-2,y+1.35,opened=True,named=False)
    output=Rectangle(width=1.2,height=1.35 if active else .1,color=GREEN,fill_color=GREEN,fill_opacity=.8).move_to([4.9,y+.45,0])
    outbox=Rectangle(width=1.3,height=1.5,color=GREEN).move_to([4.9,y+.5,0])
    output.align_to(outbox,DOWN).shift(UP*.05)
    row=VGroup(line,prom,op,genes,p,r,outbox,output)
    if active:row.add(signal("inducer",.05,y+1.4,1.5))
    return row


class S12Idea(SpokenScene):
    def construct(self):
        self.add(world(),heading("One switch controls related genes"))
        upper=recap_row(.9,False);lower=recap_row(-1.45,True)
        self.add(upper,label("no lactose",4.9,2.6,28))
        self.at("So an operon links")
        self.play(FadeIn(lower),FadeIn(label("lactose present",3.5,.25,26,GOLD)),run_time=.8)
        self.at("repressor on the operator")
        self.play(Indicate(upper[5],color=RED,scale_factor=1.04),run_time=.6)
        self.at("holds transcription low")
        self.play(Indicate(upper[7],color=GREEN,scale_factor=1.04),run_time=.55)
        self.at("inducer reshapes")
        self.play(Indicate(lower[5],color=RED,scale_factor=1.04),run_time=.6)
        self.at("pulls it off")
        self.play(lower[4].animate.set_x(3.1),run_time=.7)
        self.play(FadeIn(label("inducer acts on repressor, not DNA",0,-2.25,34)),run_time=.5)
        self.at("Next")
        self.play(Transform(self.mobjects[1],heading("What signal switches genes off?")),run_time=.6)
        self.finish()


class S13End(EndCard):
    LINE="The inducer flips the repressor, never the DNA."
