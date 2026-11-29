"""Spending It: CO₂ to Sugar — chapter 2.

House label/stamp and affine Plot helpers follow the chi-square reference.
Concept colours follow photosynthesis/CHAPTERS.md, shared with chapter 1.
All biological cartoons and gauges are schematic; quantitative plots use the
lesson's simulated counts and per-trial ET50s, never an invented fitted curve.
"""
from bp_style import *

PURPLE = "#B388FF"
LESSON_TITLE = "Photosynthesis: Light to a Proton Gradient to Sugar"
TRIAL = np.array([(8,1),(9,1),(10,4),(11,4),(12,6),(13,7),(14,9),(15,10)], float)
ET50 = 11 + (5-4)/(6-4)
ET_TRIALS = {40:(26.33,27.,24.),30:(19.,15.,18.),20:(11.5,11.,9.67),10:(7.33,7.,8.4)}
RATES = {d:1/np.asarray(ts) for d,ts in ET_TRIALS.items()}


def label(s,x,y,size=28,color=TEXT,mono=False):
    return (M(s,size,color) if mono else T(s,size,color)).move_to([x,y,0])


def lines(rows,x,y,size=34,color=TEXT,buff=.16):
    """Two-line cards built line by line, so subscripts never touch the next line."""
    return VGroup(*[T(r,size,color) for r in rows]).arrange(DOWN,buff=buff,aligned_edge=LEFT).move_to([x,y,0])


def stamp(s,x,y,color=TEXT,size=28):
    t=label(s,x,y,size,color)
    r=RoundedRectangle(width=t.width+.42,height=t.height+.28,corner_radius=.12,
                       stroke_color=color,stroke_width=2,fill_color=BG,fill_opacity=1).move_to(t)
    return VGroup(r,t)


def arr(a,b,color=TEXT):
    return Arrow([*a,0],[*b,0],buff=.05,color=color,stroke_width=3,
                 max_tip_length_to_length_ratio=.12)


def shimmer(scene):
    """Photons shimmer in a reserved margin without moving the explanatory labels."""
    g=VGroup()
    for i in range(4):
        d=Dot(radius=.035,color=YELLOW).move_to([-5.8+i*.3,1.8,0]); d.phase=i
        def pulse(m,dt):
            m.phase+=dt*.65; m.set_opacity(.35+.25*np.sin(m.phase))
        d.add_updater(pulse);g.add(d)
    scene.add(g)
    return g


class Plot:
    """Reference film's affine data-to-frame mapping, with legible fixed ticks."""
    def __init__(self,box,xr,yr,xticks=(),yticks=()):
        self.x0,self.x1,self.y0,self.y1=box;self.xr,self.yr=xr,yr
        self.parts=VGroup(Line(self.pt(xr[0],yr[0]),self.pt(xr[1],yr[0]),color=TEXT,stroke_width=2),
                          Line(self.pt(xr[0],yr[0]),self.pt(xr[0],yr[1]),color=TEXT,stroke_width=2))
        for v,s in xticks:
            p=self.pt(v,yr[0]);self.parts.add(Line(p,p+DOWN*.1,color=TEXT),T(s,24).next_to(p,DOWN,buff=.15))
        for v,s in yticks:
            p=self.pt(xr[0],v);self.parts.add(Line(p,p+LEFT*.1,color=TEXT),T(s,24).next_to(p,LEFT,buff=.15))
    def pt(self,x,y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0),0])


class World:
    """One fixed chloroplast cutaway carried through the two-room experiments."""
    def __init__(self,named=True):
        self.envelope=VGroup(RoundedRectangle(width=12.4,height=5.0,corner_radius=1.2,color=GREEN,stroke_width=3),
                             RoundedRectangle(width=12.16,height=4.76,corner_radius=1.1,color=GREEN,stroke_width=1.5))
        self.envelope.move_to([0,-.1,0])
        self.stack=VGroup(*[RoundedRectangle(width=2.65,height=.46,corner_radius=.22,
                          color=GREEN,fill_color=GREEN,fill_opacity=.18,stroke_width=3)
                          .move_to([-4.0,y,0]) for y in (.45,-.15,-.75)])
        self.stackname=label("thylakoids",-4,-1.36,28,GREEN)
        self.box=RoundedRectangle(width=2.9,height=2.0,corner_radius=.2,color=PURPLE,
                                 fill_color="#181224",fill_opacity=1,stroke_width=3).move_to([3.7,-.1,0])
        self.boxname=VGroup(label("Calvin cycle",3.7,.05,30,PURPLE),label("stroma",3.7,-.55,28))
        self.schem=label("schematic",-5.25,-2.97,28)
        self.base=VGroup(self.envelope,self.stack,self.box,self.schem)
        if named:self.base.add(self.stackname,self.boxname)
        self.rays=VGroup(arr((-4.7,1.9),(-4.4,1.1),YELLOW),arr((-3.7,1.9),(-3.4,1.1),YELLOW))
        self.co2=stamp("CO₂",3.7,1.62,PURPLE)
        self.cin=arr((3.7,1.25),(3.7,.98),PURPLE)
        self.sugar=stamp("sugar",3.7,-2.05,PURPLE)
        self.cout=arr((3.7,-1.15),(3.7,-1.65),PURPLE)
        self.atp=label("ATP",-.25,1.15,30,GOLD)
        self.nadph=label("NADPH",-.25,.30,30,TEAL)
        self.outarrows=VGroup(arr((-2.5,.8),(2.1,.8),GOLD),arr((-2.5,-.05),(2.1,-.05),TEAL))
        self.adp=label("ADP + Pᵢ",-.25,-1.07,28,GOLD)
        self.nadp=label("NADP⁺",-.25,-1.91,28,TEAL)
        self.backarrows=VGroup(arr((2.1,-.7),(-2.5,-.7),GOLD),arr((2.1,-1.55),(-2.5,-1.55),TEAL))
        self.forward=VGroup(self.outarrows,self.atp,self.nadph)
        self.returns=VGroup(self.backarrows,self.adp,self.nadp)
        self.carbon=VGroup(self.co2,self.cin,self.sugar,self.cout)
        self.water=label("H₂O",-5.12,-1.98,28,BLUE)
        self.oxygen=label("O₂",-5.4,1.03,30,BLUE)
        self.all=VGroup(self.base,self.rays,self.forward,self.returns,self.carbon,self.water,self.oxygen)


def gauge(name,x,color,level=1,question=False):
    title=label(name,x,3.25,28,color)
    border=RoundedRectangle(width=1.75,height=.25,corner_radius=.07,color=color,stroke_width=2).move_to([x,2.77,0])
    fill=Rectangle(width=1.65*max(level,.005),height=.15,color=color,fill_opacity=1,stroke_width=0)
    fill.move_to([x-.825+fill.width/2,2.77,0])
    q=label("?",x,2.77,28,color)
    g=VGroup(title,q) if question else VGroup(title,border,fill)
    g.fill=fill;g.q=q;g.x=x
    return g


def level_to(g,v,color):
    f=Rectangle(width=1.65*max(v,.005),height=.15,color=color,fill_opacity=1,stroke_width=0)
    return f.move_to([g.x-.825+f.width/2,2.77,0])


def prediction_frame():
    w=World();w.co2[1].become(label("CO₂ = 0",3.7,1.62,28,PURPLE))
    # Widen the carbon label's box without altering its fixed centre.
    w.co2[0].stretch_to_fit_width(w.co2[1].width+.42)
    w.box.set_stroke(RED)
    dashed=VGroup(*[DashedLine(a.get_start(),a.get_end(),color=c,dash_length=.12,stroke_width=3)
                   for a,c in zip(w.backarrows,(GOLD,TEAL))])
    w.backarrows.become(dashed)
    w.returns.set_opacity(.65)
    qs=VGroup(label("?",-2.1,-1.05,28,GOLD),label("?",-2.1,-1.91,28,TEAL))
    gs=VGroup(gauge("light",-4.6,YELLOW),gauge("H₂O",-1.6,BLUE),gauge("CO₂",1.5,PURPLE,0),gauge("O₂",4.6,BLUE,question=True))
    q=lines(["Predict: bright light, no CO₂.","What happens to O₂?"],0,-3.2,32,buff=.1)
    return w,gs,qs,q


def o2_border():
    return RoundedRectangle(width=1.75,height=.25,corner_radius=.07,color=BLUE,stroke_width=2).move_to([4.6,2.77,0])


def co2_end_state():
    """The exact closing frame of S06, rebuilt so S07 can leave it without a pop."""
    w,gs,qs,q=prediction_frame()
    w.base.remove(w.boxname)
    w.sugar.set_opacity(.2);w.returns.set_opacity(.2);w.water.set_opacity(.4);w.oxygen.set_opacity(.35)
    o2=VGroup(label("O₂ slows",4.6,3.25,28,BLUE),o2_border(),level_to(gs[3],.25,BLUE))
    jam=VGroup(*[Dot(radius=.13,color=TEAL).move_to([-4.9+i*.36,.45,0]) for i in range(6)])
    rest=VGroup(gs[0],gs[1],gs[2],o2,label("stalled",3.7,-.1,30,RED),jam,label("two rooms must run together",0,-3.24,34))
    return w,rest


class S00Title(TitleCard):
    TITLE="Spending It: CO₂ to Sugar"
    LESSON=LESSON_TITLE
    def construct(self):
        w=World(False);w.base.set_stroke(opacity=.3);w.base.set_fill(opacity=.025);self.add(w.base)
        title=label(self.TITLE,0,.5,48)
        title.add_background_rectangle(color=BG,opacity=1,buff=.18)
        lesson=label(self.LESSON,0,2.95,28)
        rule=Line([-1.4,-.3,0],[1.4,-.3,0],color=GOLD,stroke_width=4)
        self.play(FadeIn(title),FadeIn(lesson),Create(rule),run_time=.5)
        self.wait(1.5)


class S01Question(SpokenScene):
    def construct(self):
        w=World();self.add(w.base,w.rays,w.co2,w.cin,w.sugar,w.cout,w.oxygen)
        self.at("Take away the light")
        self.play(w.rays.animate.set_opacity(.08),run_time=.6)
        self.at("sugar")
        self.play(w.sugar.animate.set_opacity(.15),w.cout.animate.set_opacity(.15),run_time=.65)
        self.at("Take away CO2")
        self.play(w.rays.animate.set_opacity(1),w.co2.animate.set_opacity(.15),run_time=.65)
        shimmer(self)
        self.at("oxygen release")
        b=Dot(radius=.12,color=BLUE).move_to([-5.45,.45,0]);self.add(b)
        self.play(b.animate.shift(UP*.35),w.oxygen.animate.set_opacity(.45),run_time=1.15)
        self.remove(b)
        self.at("Why would")
        self.play(FadeIn(lines(["No CO₂ in bright light:","why does O₂ slow?"],0,-3.2,32,buff=.1)),run_time=.5)
        self.finish()


class S02BlackBox(SpokenScene):
    def construct(self):
        w=World(False);self.add(w.base,w.rays,w.co2,w.cin);shimmer(self)
        # Start on S01's closing frame, then clear it, so the cut does not pop.
        o=World();o.sugar.set_opacity(.15);o.cout.set_opacity(.15);o.oxygen.set_opacity(.45)
        w.co2.set_opacity(.15)
        old=VGroup(o.stackname,o.boxname,o.sugar,o.cout,o.oxygen,
                   lines(["No CO₂ in bright light:","why does O₂ slow?"],0,-3.2,32,buff=.1))
        self.add(old)
        self.at("Carbon fixation")
        self.play(FadeOut(old),w.co2.animate.set_opacity(1),run_time=.45)
        self.play(Indicate(w.co2,color=PURPLE,scale_factor=1.07),run_time=.45)
        self.at("joins CO2")
        c=Dot(radius=.13,color=PURPLE).move_to([3.7,1.1,0]);self.add(c)
        self.play(c.animate.move_to([3.7,.4,0]),run_time=.8);self.remove(c)
        fix=label("carbon fixation",3.7,-.5,28,PURPLE)
        self.play(FadeIn(fix),run_time=.4)
        self.at("In the stroma")
        self.play(FadeOut(fix),FadeIn(w.boxname),FadeIn(w.stackname),run_time=.5)
        self.at("builds sugar")
        self.play(Create(w.cout),FadeIn(w.sugar),run_time=.6)
        self.at("Treat it as a closed black box")
        self.play(Indicate(w.box,color=PURPLE,scale_factor=1.04),run_time=.8)
        self.at("a TP")
        self.play(Create(w.outarrows[0]),FadeIn(w.atp),run_time=.45)
        self.at("NADPH enter")
        self.play(Create(w.outarrows[1]),FadeIn(w.nadph),run_time=.5)
        self.at("empty carriers return")
        self.play(Create(w.backarrows),FadeIn(w.adp),FadeIn(w.nadp),run_time=.8)
        self.finish()


class S03LightsOff(SpokenScene):
    def construct(self):
        w=World();self.add(w.all);shimmer(self)
        gs=VGroup(*[gauge(n,x,c) for n,x,c in zip(("light","O₂","ATP","NADPH","sugar"),(-4.8,-2.4,0,2.4,4.8),(YELLOW,BLUE,GOLD,TEAL,PURPLE))])
        self.add(gs)
        myth=stamp("dark reactions?",0,-3.25,TEXT,32)
        self.at("An old nickname")
        self.play(FadeIn(myth),run_time=.4)
        self.at("That misleads")
        strike=Line(myth.get_left()+RIGHT*.12,myth.get_right()+LEFT*.12,color=RED,stroke_width=4)
        strike.layout_ok="covered"
        self.play(Create(strike),run_time=.4);self.play(FadeOut(myth),FadeOut(strike),run_time=.4)
        self.at("It runs in daylight")
        self.play(Indicate(w.forward,color=YELLOW,scale_factor=1.03),run_time=.7)
        self.at("Switch off the light")
        self.play(Transform(gs[0].fill,level_to(gs[0],0,YELLOW)),w.rays.animate.set_opacity(.08),run_time=.5)
        self.at("oxygen stops")
        self.play(Transform(gs[1].fill,level_to(gs[1],0,BLUE)),w.oxygen.animate.set_opacity(.25),run_time=.4)
        self.at("Once a TP")
        self.play(Transform(gs[2].fill,level_to(gs[2],0,GOLD)),Transform(gs[3].fill,level_to(gs[3],0,TEAL)),
                  w.forward.animate.set_opacity(.3),run_time=2.2)
        self.at("sugar")
        self.play(Transform(gs[4].fill,level_to(gs[4],0,PURPLE)),w.sugar.animate.set_opacity(.2),w.cout.animate.set_opacity(.2),run_time=.55)
        self.finish()


class S04Co2Question(SpokenScene):
    def construct(self):
        w=World();self.add(w.all)
        gs=VGroup(gauge("light",-4.6,YELLOW),gauge("H₂O",-1.6,BLUE),gauge("CO₂",1.5,PURPLE),gauge("O₂",4.6,BLUE))
        self.add(gs)
        self.at("Now flip the test")
        self.play(Indicate(w.rays,color=YELLOW,scale_factor=1.05),run_time=.6)
        self.at("plenty of water")
        self.play(Indicate(w.water,color=BLUE,scale_factor=1.1),run_time=.6)
        target,tgs,qs,q=prediction_frame()
        self.at("remove all CO2")
        self.play(Transform(w.co2,target.co2),Transform(gs[2].fill,level_to(gs[2],0,PURPLE)),w.box.animate.set_stroke(RED),run_time=.75)
        self.at("Watch the returning carrier loop")
        self.play(Transform(w.returns,target.returns),FadeIn(qs),run_time=.7)
        self.at("What happens to oxygen")
        self.play(ReplacementTransform(gs[3],tgs[3]),FadeIn(q),run_time=.6)
        self.finish()


class S05Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        w,gs,qs,q=prediction_frame();self.add(w.all,gs,qs,q)
        self.wait(5)


class S06Co2Reveal(SpokenScene):
    def construct(self):
        w,gs,qs,q=prediction_frame();self.add(w.all,gs,qs,q);shimmer(self)
        self.at("Oxygen release slows")
        self.play(FadeOut(q),FadeOut(gs[3].q),run_time=.35)
        self.add(gs[3].fill)
        self.play(FadeIn(o2_border()),Transform(gs[3].fill,level_to(gs[3],.25,BLUE)),run_time=.9)
        status=label("O₂ slows",4.6,3.25,28,BLUE)
        self.play(FadeOut(gs[3][0]),FadeIn(status),run_time=.35)
        self.at("Without CO2")
        stalled=label("stalled",3.7,-.1,30,RED)
        self.play(FadeOut(w.boxname),FadeIn(stalled),w.sugar.animate.set_opacity(.2),run_time=.6)
        self.at("Empty a DP")
        self.play(FadeOut(qs),w.returns.animate.set_opacity(.2),run_time=.7)
        warning=label("empty carriers run short",0,-3.24,32,RED)
        self.at("stop returning")
        self.play(FadeIn(warning),run_time=.5)
        self.at("Electrons back up")
        jam=VGroup(*[Dot(radius=.13,color=TEAL).move_to([-4.9+i*.36,.45,0]) for i in range(6)])
        self.play(LaggedStart(*[FadeIn(d) for d in jam],lag_ratio=.15),run_time=1.1)
        self.at("slowing water splitting")
        self.play(w.water.animate.set_opacity(.4),w.oxygen.animate.set_opacity(.35),run_time=.9)
        self.at("The Calvin cycle spends")
        self.play(FadeOut(warning),run_time=.3)
        self.play(FadeIn(label("two rooms must run together",0,-3.24,34)),run_time=.4)
        self.finish()


def cup(x,y,width=1.6,height=2.5,n=10,floating=0):
    """A labelled organ-level cartoon, with countable disks, not molecules."""
    water=Rectangle(width=width-.13,height=height*.70,color=BLUE,stroke_width=0,fill_opacity=.10).move_to([x,y-height*.12,0])
    outline=VMobject(color=BLUE,stroke_width=3).set_points_as_corners([[x-width/2,y+height/2,0],[x-width/2,y-height/2,0],
                                                                 [x+width/2,y-height/2,0],[x+width/2,y+height/2,0]])
    surface=Line([x-width/2+.05,y+height*.23,0],[x+width/2-.05,y+height*.23,0],color=BLUE,stroke_width=2)
    disks=VGroup()
    for i in range(n):
        col=i%5;row=i//5
        dx=(col-2)*(width-.36)/5
        yy=y+height*.16-row*.18 if i<floating else y-height*.37+row*.18
        disks.add(Ellipse(width=(width-.36)/5*.8,height=.09,color=GREEN,fill_opacity=1).move_to([x+dx,yy,0]))
    g=VGroup(water,outline,surface,disks);g.disks=disks;g.cx=x;g.cy=y;g.h=height
    return g


def rise(scene,c,n,run_time=1):
    anim=[]
    for i,d in enumerate(c.disks[:n]):
        anim.append(d.animate.set_y(c.cy+c.h*.16-(i//5)*.18))
    if anim:scene.play(*anim,run_time=run_time)


def bob_disks(c,n):
    for i,d in enumerate(c.disks[:n]):
        d.rest_y=d.get_y();d.phase=i*.6
        def bob(m,dt):
            m.phase+=dt*.7;m.set_y(m.rest_y+.018*np.sin(m.phase))
        d.add_updater(bob)


def lamp(x,y):
    return VGroup(Arc(radius=.32,start_angle=0,angle=PI,color=YELLOW,stroke_width=4).move_to([x,y,0]),
                  arr((x,y-.3),(x,y-1.0),YELLOW))


class S07LeafDisks(SpokenScene):
    def construct(self):
        w,rest=co2_end_state();self.add(w.all,rest);sh=shimmer(self)
        for d in sh:d.clear_updaters()
        self.at("A floating leaf disk")
        big=Ellipse(width=3,height=.7,color=GREEN,fill_opacity=.28).move_to([-3.9,-.9,0])
        self.play(ReplacementTransform(w.all,big),FadeOut(rest),FadeOut(sh),run_time=1)
        main=cup(-3.9,-.1,width=3,height=3.7)
        schem=label("schematic",-4.1,-2.8,28)
        disks_name=label("spinach leaf disks",-3.9,-2.35,28,GREEN)
        self.play(FadeOut(big),FadeIn(main),FadeIn(schem),FadeIn(disks_name),run_time=.6)
        self.at("A syringe pulls air")
        barrel=Rectangle(width=2.25,height=.65,color=TEXT,fill_color=BG,fill_opacity=1).move_to([2.8,.6,0])
        needle=Line([1.67,.6,0],[.8,.6,0],color=TEXT,stroke_width=3)
        plunger=VGroup(Line([3.2,.6,0],[4.5,.6,0],color=TEXT,stroke_width=3),Line([4.5,.25,0],[4.5,.95,0],color=TEXT,stroke_width=3))
        syringe=VGroup(barrel,needle,plunger,label("syringe pulls air out",2.8,1.45,28))
        air=VGroup(*[Circle(radius=.09,color=TEXT).move_to([-4.2+i*.3,-.1,0]) for i in range(3)])
        self.play(FadeIn(syringe),FadeIn(air),run_time=.4)
        self.play(plunger.animate.shift(RIGHT*.7),air.animate.shift(UP*1.1).set_opacity(0),run_time=1.4)
        self.at("so they sink")
        self.play(Indicate(main.disks,color=GREEN,scale_factor=1.05),run_time=.7)
        self.at("Baking soda supplies")
        cups=VGroup(*[cup(x,-.35,width=1.7,height=2.6) for x in (-5,-2.5,0,2.5)])
        names=VGroup(*[label(f"{d} cm",x,-2.15,28) for d,x in zip((10,20,30,40),(-5,-2.5,0,2.5))])
        tags=VGroup(*[label("baking soda\n= CO₂",x,-2.92,24,PURPLE) for x in (-5,-2.5,0,2.5)])
        self.play(FadeOut(syringe),FadeOut(air),FadeOut(schem),FadeOut(disks_name),ReplacementTransform(main,cups),FadeIn(names),FadeIn(tags),run_time=.8)
        self.add(label("schematic",5.6,3.25,28))
        self.at("Under a lamp")
        lamps=VGroup(*[lamp(x,y) for x,y in zip((-5,-2.5,0,2.5),(1.7,2.0,2.3,2.6))])
        self.play(FadeIn(lamps),run_time=.5)
        net=label("net O₂ = photosynthesis − respiration",0,3.25,30,BLUE)
        self.at("disks float")
        self.play(FadeIn(net),run_time=.4)
        for c,n in zip(cups,(8,6,4,2)):
            # Simultaneous motion is schematic; the next scenes carry actual data.
            for i,d in enumerate(c.disks[:n]):d.generate_target();d.target.set_y(c.cy+c.h*.16-(i//5)*.18)
        self.play(*[MoveToTarget(d) for c,n in zip(cups,(8,6,4,2)) for d in c.disks[:n]],run_time=1.2)
        bubble=VGroup(*[Circle(radius=.07,color=BLUE).move_to([-5.2+i*.2,.3+i*.18,0]) for i in range(3)])
        self.play(FadeIn(bubble),run_time=.4)
        self.at("Plain water")
        control=cup(5,-.35,width=1.7,height=2.6)
        self.play(FadeIn(control),FadeIn(label("10 cm",5,-2.15,28)),FadeIn(label("plain water\nnegative control",5,-2.92,24)),FadeIn(lamp(5,1.7)),run_time=.7)
        self.finish()


class TrialGraph:
    def __init__(self):
        self.p=Plot((-1.35,5.9,-1.75,2.0),(8,15),(0,10),[(8,"8"),(10,"10"),(12,"12"),(15,"15")],[(0,"0"),(5,"5"),(10,"10")])
        p=self.p
        pts=[p.pt(t,n) for t,n in TRIAL]
        self.line=VMobject(color=BLUE,stroke_width=3).set_points_as_corners(pts)
        self.dots=VGroup(*[Dot(q,radius=.07,color=BLUE) for q in pts])
        self.axes=VGroup(p.parts,label("disks floating",2.3,2.48,28),label("time (min)",2.25,-2.45,28))
        self.note=label("computed · simulated trial data",2.25,-3.55,24)
        self.half=DashedLine(p.pt(8,5),p.pt(ET50,5),color=TEXT,dash_length=.12)
        self.drop=DashedLine(p.pt(ET50,5),p.pt(ET50,0),color=PURPLE,dash_length=.12)
        self.cross=Dot(p.pt(ET50,5),radius=.1,color=PURPLE)
        self.result=stamp(f"ET50 = {ET50:.1f} min",2.25,-2.98,PURPLE,28)
        self.all=VGroup(self.axes,self.line,self.dots,self.note)


class S08Et50Rate(SpokenScene):
    def construct(self):
        c=cup(-5.15,-.1,width=1.55,height=3.4);control=cup(-3.2,-.1,width=1.55,height=3.4)
        self.add(c,control,label("20 cm",-5.15,2.18,28),label("10 cm",-3.2,2.18,28),
                 label("baking soda",-5.15,-2.15,24,PURPLE),label("plain water",-3.2,-2.15,24),label("schematic",-4.2,-3.62,28))
        g=TrialGraph();self.add(g.axes,g.note)
        self.at("Measure ET50")
        self.play(Create(g.line),FadeIn(g.dots),run_time=1.0)
        self.at("half the disks")
        self.play(Create(g.half),run_time=.4);rise(self,c,5,.7)
        self.play(Create(g.drop),FadeIn(g.cross),FadeIn(g.result),run_time=.6)
        bob_disks(c,5)
        self.at("Shorter time means faster")
        self.play(Indicate(g.result,color=PURPLE,scale_factor=1.04),run_time=.7)
        self.at("so inverting ET50")
        self.play(FadeIn(stamp("rate = 1 / ET50 (min⁻¹)",0,3.25,TEXT,34)),run_time=.7)
        self.at("Without CO2")
        self.play(Indicate(control.disks,color=RED,scale_factor=1.07),run_time=.7)
        self.at("respiration keeps using oxygen")
        self.play(FadeIn(label("none in 30 min\nsimulated",-3.2,-2.78,24)),run_time=.6)
        self.finish()


class RateGraph:
    def __init__(self):
        self.p=Plot((-1.35,5.9,-1.75,2.0),(0,4.2),(0,.16),[(0,"0"),(1,"1"),(2,"2"),(4,"4")],[(0,"0"),(.08,"0.08"),(.16,"0.16")])
        p=self.p
        self.axes=VGroup(p.parts,label("mean rate (1/ET50, min⁻¹)",2.3,2.48,28),
                         label("relative light, I = (20/d)²",2.25,-2.55,28,YELLOW))
        self.note=VGroup(label("computed · simulated ET50s · 3 trials",0,3.28,28),label("min–max bars · segments: guide only",2.2,-3.38,24))
        self.dots=VGroup();self.bars=VGroup();self.names=VGroup()
        offsets={40:(.3,-.38),30:(.62,-.3),20:(0,.45),10:(-.45,.47)}
        points=[]
        for d in (40,30,20,10):
            i=(20/d)**2;rs=RATES[d];mean=float(np.mean(rs));lo=float(min(rs));hi=float(max(rs));q=p.pt(i,mean);points.append(q)
            a,b=p.pt(i,lo),p.pt(i,hi)
            self.bars.add(VGroup(Line(a,b,color=BLUE,stroke_width=3),Line(a+LEFT*.1,a+RIGHT*.1,color=BLUE,stroke_width=3),Line(b+LEFT*.1,b+RIGHT*.1,color=BLUE,stroke_width=3)))
            self.dots.add(Dot(q,radius=.075,color=BLUE))
            dx,dy=offsets[d];self.names.add(label(f"{d} cm",q[0]+dx,q[1]+dy,24,BLUE))
        self.line=VMobject(color=BLUE,stroke_width=2).set_points_as_corners(points)
        self.control=VGroup(Dot(p.pt(4,0),radius=.08,color=RED),label("no baking soda",4.3,-1.35,24))
        pct=(np.mean(RATES[10])/np.mean(RATES[40])-1)*100
        self.percent=stamp(f"+{pct:.0f}% (40 → 10 cm)",3.9,.1,BLUE,28)
        self.all=VGroup(self.axes,self.note,self.bars,self.dots,self.names,self.line,self.control)


class S09RateGraph(SpokenScene):
    def construct(self):
        # Carry the cup world into a compact left column; graph keeps TrialGraph's box.
        cups=VGroup(*[cup(x,y,width=1.4,height=1.1,floating=n) for x,y,n in [(-5.35,1.3,2),(-3.65,1.3,4),(-5.35,-.7,6),(-3.65,-.7,9)]])
        names=VGroup(*[label(f"{d} cm",x,y-.83,24) for d,x,y in [(40,-5.35,1.3),(30,-3.65,1.3),(20,-5.35,-.7),(10,-3.65,-.7)]])
        self.add(cups,names,label("baking soda",-4.5,2.48,28,PURPLE),label("schematic",-4.5,-3.35,28))
        for c,n in zip(cups,(2,4,6,9)):bob_disks(c,n)
        g=RateGraph();self.add(g.axes,g.note)
        self.at("Plot mean rate")
        self.play(Create(g.line),Create(g.bars),FadeIn(g.dots),FadeIn(g.names),run_time=1.6)
        self.play(FadeIn(g.control),run_time=.45)
        self.at("From dim to medium light")
        seg=VMobject(color=YELLOW,stroke_width=5).set_points_as_corners([g.p.pt((20/d)**2,float(np.mean(RATES[d]))) for d in (40,30,20)])
        self.play(Create(seg),run_time=.8)
        self.at("so light limits it")
        limit=label("light limits",-4.5,-2.3,30,YELLOW)
        self.play(FadeIn(limit),run_time=.5)
        self.at("Under the brightest lamp")
        self.play(FadeIn(g.percent),Indicate(g.dots[3],color=BLUE,scale_factor=1.5),run_time=.7)
        self.at("CO2 supply or Calvin cycle speed")
        self.play(FadeOut(limit),run_time=.3)
        self.play(FadeIn(label("another factor\nmay limit",-4.5,-2.35,30,PURPLE)),run_time=.4)
        self.finish()


def bacterium(x=-3.5,y=-.1,width=3.2,height=1.8):
    body=RoundedRectangle(width=width,height=height,corner_radius=height*.44,color=GREEN,stroke_width=3,fill_color=GREEN,fill_opacity=.10).move_to([x,y,0])
    folds=VGroup(*[RoundedRectangle(width=width*.6,height=.18,corner_radius=.08,color=GREEN,stroke_width=2).move_to([x,y+q*height,0]) for q in (-.25,0,.25)])
    return VGroup(body,folds)


def ocean_world():
    sea=Rectangle(width=12.6,height=3.7,color=BLUE,fill_opacity=.08,stroke_width=0).move_to([0,-.6,0])
    surface=Line([-6.3,1.25,0],[6.3,1.25,0],color=BLUE,stroke_width=3)
    bed=Rectangle(width=12.6,height=.65,color="#A55B42",fill_opacity=.16,stroke_width=0).move_to([0,-2.75,0])
    return VGroup(sea,surface,bed)


class S10Cyanobacteria(SpokenScene):
    def construct(self):
        # Rebuild the preceding graph and all four cups at exactly their carried positions.
        cups=VGroup(*[cup(x,y,width=1.4,height=1.1,floating=n) for x,y,n in [(-5.35,1.3,2),(-3.65,1.3,4),(-5.35,-.7,6),(-3.65,-.7,9)]])
        names=VGroup(*[label(f"{d} cm",x,y-.83,24) for d,x,y in [(40,-5.35,1.3),(30,-3.65,1.3),(20,-5.35,-.7),(10,-3.65,-.7)]])
        graph=RateGraph()
        seg=VMobject(color=YELLOW,stroke_width=5).set_points_as_corners([graph.p.pt((20/d)**2,float(np.mean(RATES[d]))) for d in (40,30,20)])
        previous=VGroup(cups,names,label("baking soda",-4.5,2.48,28,PURPLE),label("schematic",-4.5,-3.35,28),
                        graph.all,graph.percent,seg,label("another factor\nmay limit",-4.5,-2.35,30,PURPLE))
        self.add(previous)
        sea=ocean_world();b=bacterium(-3.5,-.2)
        self.at("This machinery began")
        self.play(FadeOut(previous),FadeIn(sea),FadeIn(b),FadeIn(label("schematic",5.2,-3.35,28)),run_time=1.2)
        self.at("Photosynthesis evolved in prokaryotes")
        self.play(FadeIn(label("prokaryote:\ncyanobacterium",-3.5,-1.7,28,GREEN)),run_time=.7)
        self.at("More than two billion years ago")
        date=label("more than 2 billion years ago",0,3.25,32)
        self.play(FadeIn(date),run_time=.6)
        self.at("released oxygen")
        o=VGroup(*[Circle(radius=.12,color=BLUE,stroke_width=3).move_to([-2.2+i*.5,.05+i*.25,0]) for i in range(4)])
        self.play(FadeIn(o),run_time=.4)
        self.play(o.animate.shift(UP*.6+RIGHT*.5),run_time=1.4)
        self.at("Oxygen rose unevenly")
        sink=label("iron + other sinks",3.25,-1.5,28)
        self.play(FadeIn(sink),o.animate.move_to([3.1,-.3,0]),run_time=1.2)
        self.at("soaked it up")
        self.play(o.animate.shift(DOWN*.8).set_opacity(0),run_time=.7)
        layers=VGroup(*[Rectangle(width=11.9,height=.11,color=("#A55B42" if i%2 else "#D0916D"),fill_opacity=.75,stroke_width=0).move_to([0,-2.48-i*.14,0]) for i in range(4)])
        self.at("leaving banded iron formations")
        self.play(FadeIn(layers),FadeOut(sink),FadeIn(label("banded iron formations",2.7,-2.05,28)),run_time=.85)
        self.at("Once free oxygen accumulated")
        free=VGroup(*[Circle(radius=.1,color=BLUE).move_to([-.7+i*.8,.35+i*.1,0]) for i in range(5)])
        self.play(FadeIn(free),run_time=.35)
        self.play(free.animate.shift(UP*1.4),run_time=1)
        self.at("an ozone layer formed")
        ozone=ArcBetweenPoints([-5.7,1.95,0],[5.7,1.95,0],angle=-.25,color=BLUE,stroke_width=7)
        # The date belongs to the oxygen rise; the lesson gives no date for the ozone layer.
        self.play(FadeOut(free),FadeOut(date),Create(ozone),FadeIn(label("ozone layer",0,2.67,30,BLUE)),run_time=.75)
        self.finish()


def ocean_end():
    """S10's closing frame (minus the bacterium and its label), rebuilt for S11's opening."""
    layers=VGroup(*[Rectangle(width=11.9,height=.11,color=("#A55B42" if i%2 else "#D0916D"),fill_opacity=.75,stroke_width=0).move_to([0,-2.48-i*.14,0]) for i in range(4)])
    ozone=ArcBetweenPoints([-5.7,1.95,0],[5.7,1.95,0],angle=-.25,color=BLUE,stroke_width=7)
    return VGroup(ocean_world(),layers,label("banded iron formations",2.7,-2.05,28),ozone,label("ozone layer",0,2.67,30,BLUE))


def plant_end():
    """S11's closing frame, rebuilt for S12's opening."""
    plant=RoundedRectangle(width=11.6,height=5.3,corner_radius=.65,color=GREEN,stroke_width=4,fill_color=GREEN,fill_opacity=.025)
    inner=RoundedRectangle(width=11.25,height=4.95,corner_radius=.55,color=GREEN,stroke_width=2)
    b=bacterium(2.2,-.2)
    second=RoundedRectangle(width=3.0,height=1.6,corner_radius=.7,color=GREEN,stroke_width=2).move_to(b)
    return VGroup(plant,inner,Circle(radius=.55,color=TEXT,fill_opacity=.04).move_to([-3.4,.5,0]),b,second,
                  label("plant cell",0,2.95,30,GREEN),label("chloroplast",2.2,-1.36,28,GREEN),
                  label("two membranes",2.2,1.35,30,GREEN),*chloro_stamps(),label("schematic",5.2,-3.35,28))


def chloro_stamps():
    """DNA and 70S ribosome tags side by side directly under the chloroplast, not in the host cytoplasm."""
    return VGroup(stamp("DNA",0,0,TEXT,28),stamp("70S ribosomes",0,0,TEXT,28)).arrange(RIGHT,buff=.25).move_to([2.2,-1.95,0])


class S11Endosymbiosis(SpokenScene):
    def construct(self):
        sea=ocean_end();b=bacterium(-3.5,-.2)
        bname=label("prokaryote:\ncyanobacterium",-3.5,-1.7,28,GREEN)
        self.add(sea,b,bname,label("schematic",5.2,-3.35,28))
        self.at("Eukaryotic photosynthesis")
        built=lines(["eukaryotic photosynthesis:","built on bacterial pathways"],1.9,.6,32)
        self.play(FadeOut(sea),run_time=.8)
        self.play(FadeIn(built),run_time=.5)
        host=Ellipse(width=6,height=4.8,color=TEXT,stroke_width=3,fill_color=TEXT,fill_opacity=.025).move_to([2.1,0,0])
        nucleus=Circle(radius=.55,color=TEXT,fill_opacity=.04).move_to([3.1,.7,0])
        self.at("An ancestral eukaryote")
        host_title=label("ancestral eukaryote",2.0,2.95,30)
        self.play(FadeOut(built),run_time=.3)
        self.play(Create(host),FadeIn(nucleus),FadeIn(host_title),run_time=.75)
        self.at("engulfed a cyanobacterium")
        self.play(FadeOut(bname),b.animate.move_to([.8,-.5,0]),run_time=1.3)
        self.at("without digesting it")
        self.play(Indicate(b,color=GREEN,scale_factor=1.06),run_time=.7)
        plant=RoundedRectangle(width=11.6,height=5.3,corner_radius=.65,color=GREEN,stroke_width=4,fill_color=GREEN,fill_opacity=.025)
        inner=RoundedRectangle(width=11.25,height=4.95,corner_radius=.55,color=GREEN,stroke_width=2)
        self.at("That resident became the chloroplast")
        self.play(Transform(host,plant),Create(inner),nucleus.animate.move_to([-3.4,.5,0]),b.animate.move_to([2.2,-.2,0]),run_time=1)
        title=label("plant cell",0,2.95,30,GREEN)
        # Replace the previous title explicitly: no stale wording after the transition.
        self.play(FadeOut(host_title),FadeIn(title),FadeIn(label("chloroplast",2.2,-1.36,28,GREEN)),run_time=.4)
        self.at("It still keeps two membranes")
        second=RoundedRectangle(width=3.0,height=1.6,corner_radius=.7,color=GREEN,stroke_width=2).move_to(b)
        self.play(Create(second),FadeIn(label("two membranes",2.2,1.35,30,GREEN)),run_time=.6)
        dna,ribo=chloro_stamps()
        self.at("its own DNA")
        self.play(FadeIn(dna),run_time=.45)
        self.at("ribosomes")
        self.play(FadeIn(ribo),run_time=.5)
        self.finish()


class S12Idea(SpokenScene):
    def construct(self):
        old=plant_end();self.add(old)
        w=World()
        self.at("So the two stages")
        # Cross-fade out of S11's closing frame: no smeared morph, no popped labels at the cut.
        self.play(FadeOut(old),FadeIn(w.base),run_time=1.1)
        self.at("Light reactions charge the carriers")
        self.play(FadeIn(w.rays),FadeIn(w.forward),FadeIn(w.water),FadeIn(w.oxygen),run_time=.7)
        shimmer(self)
        self.at("the Calvin cycle spends them")
        self.play(FadeIn(w.carbon),FadeIn(w.returns),run_time=.7)
        self.at("CO2 into sugar")
        self.play(Indicate(w.carbon,color=PURPLE,scale_factor=1.03),run_time=.7)
        self.at("That linked engine began in bacteria")
        ancestor=bacterium(0,0,width=12.65,height=5.5);ancestor.set_opacity(.22)
        # An ancestral envelope only; no internal geometry drawn over the labels.
        self.play(FadeIn(ancestor[0]),FadeIn(label("bacteria changed the air",0,-3.24,34)),run_time=.65)
        self.play(FadeOut(ancestor[0]),run_time=.7)
        self.finish()


class S13End(EndCard):
    LINE="Calvin spends what light makes;\nbacteria built this air-changing machine."
