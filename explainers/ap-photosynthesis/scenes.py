"""Photosynthesis, chapter 1: From Water to NADPH.

House Text/chip helpers and the affine Plot helper follow ap-chi-square/scenes.py.
Colours are exclusively the photosynthesis COLOUR MAP in CHAPTERS.md.
The only quantitative plot is Emerson's illustrative data: [20, 50], their
computed sum, and 100 for both. All other drawings are marked schematic.
The membrane geometry is intentionally identical in every carried scene.
"""
from bp_style import *

PURPLE = "#B388FF"
DEEP_RED, SHORT_RED = "#A83232", "#FF6B4A"
LESSON_TITLE = "Photosynthesis: Light to a Proton Gradient to Sugar"


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width + .45, height=t.height + .34,
                         corner_radius=.12, stroke_color=color, stroke_width=2,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


def badge(s, x, y, color, size=30):
    g = chip(s, color, size=size, pad=.2).move_to([x, y, 0])
    g[0].set_fill(BG, opacity=1)
    return g


def arrow(a, b, color=TEXT, width=4):
    return Arrow(np.array([*a, 0]), np.array([*b, 0]), buff=.12,
                 color=color, stroke_width=width, max_tip_length_to_length_ratio=.15)


def leaf():
    # A broad cutaway, with one midrib: an organ cartoon, not chemical geometry.
    body = Ellipse(width=5.1, height=3.1, color=GREEN, stroke_width=3,
                   fill_color=GREEN, fill_opacity=.18).rotate(.32)
    rib = Line([-2.2, -.73, 0], [2.2, .73, 0], color=GREEN, stroke_width=4)
    return VGroup(body, rib)


def bubble(s="O₂", x=-3.4, y=1.2):
    c = Circle(radius=.54, color=BLUE, stroke_width=3, fill_color=BG, fill_opacity=1)
    return VGroup(c, T(s, 32, BLUE)).move_to([x, y, 0])


def photons(xs=(-4.7, -3.9, 2.3, 3.0), y=2.1):
    return VGroup(*[arrow((x-.2, y+.48), (x+.05, y-.35), YELLOW, 4) for x in xs])


def shimmer(scene):
    """Slow light motion in a reserved margin; labels and sentences stay still."""
    g = VGroup()
    for i in range(5):
        d = Dot(radius=.035, color=YELLOW).move_to([-5.5+i*2.65, 3.0, 0])
        d.phase = i*1.1
        def drift(m, dt):
            m.phase += dt*.7
            m.set_opacity(.3+.25*np.sin(m.phase))
        d.add_updater(drift)
        g.add(d)
    scene.add(g)
    return g


def protons(n=7):
    # Positions are illustrative, not concentrations. Each is a labelled chip.
    positions = [(-3.2,-1.35),(-1.6,-2.13),(-.1,-1.26),(1.5,-2.0),
                 (2.7,-1.55),(4.4,-2.1),(-3.9,-2.15)]
    return VGroup(*[label("H⁺", x, y, 28, RED) for x,y in positions[:n]])


def drift_protons(g):
    for i,m in enumerate(g):
        m.origin = m.get_center().copy()
        m.phase = i*.9
        def move(m,dt):
            m.phase += dt*.6
            m.move_to(m.origin + np.array([.07*np.sin(m.phase), .055*np.cos(m.phase), 0]))
        m.add_updater(move)
    return g


class World:
    """Top edge of one thylakoid; stroma above and lumen below, in fixed slots."""
    def __init__(self, stations=True, names=True, synthase=False, products=False, packed=False):
        self.tint = RoundedRectangle(width=12.1, height=2.65, corner_radius=.4,
                    color=GREEN, stroke_width=0, fill_color=RED if packed else GREEN,
                    fill_opacity=.07 if packed else .035).move_to([0,-1.45,0])
        # Actual gaps in the bilayer leave the cartoon stations unobscured.
        intervals = [(-6.1,6.1)] if not stations else [(-6.1,-4.95),(-3.45,-2.54),
                    (-1.96,-.94),(-.36,.66),(1.24,1.80),(3.30,6.1)]
        if synthase:
            intervals = intervals[:-1] + [(3.30,4.44),(5.16,6.1)]
        self.membrane = VGroup(*[Line([a,y,0],[b,y,0],color=TEXT,stroke_width=3)
                                for a,b in intervals for y in (-.16,.16)])
        boundary = VMobject(color=GREEN,stroke_width=2).set_points_as_corners([
            [-6.05,-.18,0],[-6.05,-2.4,0],[-5.8,-2.78,0],
            [5.8,-2.78,0],[6.05,-2.4,0],[6.05,-.18,0]])
        self.rooms = VGroup(label("stroma",-5.0,2.58,30), label("lumen",-5.0,-2.37,30),
                           label("schematic",5.15,-3.22,28))
        self.base = VGroup(self.tint,boundary,self.membrane,self.rooms)
        self.ps2 = RoundedRectangle(width=1.5,height=1.35,corner_radius=.2,
                       color=GREEN,fill_color=BG,fill_opacity=1,stroke_width=3).move_to([-4.2,0,0])
        self.ps1 = self.ps2.copy().move_to([2.55,0,0])
        self.ps_names = VGroup(label("PSII",-4.2,0,30,GREEN),label("PSI",2.55,0,30,GREEN))
        self.nodes = VGroup(*[RoundedRectangle(width=.58,height=.65,corner_radius=.12,
                            color=TEXT,fill_color=BG,fill_opacity=1,stroke_width=2)
                            .move_to([x,0,0]) for x in (-2.25,-.65,.95)])
        self.links = VGroup(*[arrow((a,.0),(b,.0),TEAL,3) for a,b in
                              [(-3.35,-2.62),(-1.9,-1.02),(-.3,.58),(1.32,1.72)]])
        self.chain = VGroup(self.links,self.nodes)
        self.stations = VGroup(self.ps2,self.chain,self.ps1)
        self.channel = RoundedRectangle(width=.72,height=1.65,corner_radius=.15,
                           color=GOLD,fill_color=BG,fill_opacity=1,stroke_width=3).move_to([4.8,0,0])
        self.knob = Circle(.42,color=GOLD,fill_color=GOLD,fill_opacity=.12).move_to([4.8,.92,0])
        self.rotor = Line([4.49,.92,0],[5.11,.92,0],color=GOLD,stroke_width=4)
        self.synthase = VGroup(self.channel,self.knob,self.rotor)
        self.atp_name = label("ATP synthase",4.5,-1.35,28,GOLD)
        self.nadph = badge("NADPH",2.55,2.0,TEAL)
        self.atp = badge("ATP",4.9,2.0,GOLD)
        self.products = VGroup(self.nadph,self.atp)
        self.h = protons() if packed else VGroup()
        self.all = VGroup(self.base)
        if stations:
            self.all.add(self.stations)
            if names: self.all.add(self.ps_names)
        if synthase: self.all.add(self.synthase,self.atp_name)
        if products: self.all.add(self.products)
        if packed: self.all.add(self.h)


def electron(x=-4.2,y=.9):
    return VGroup(Dot(radius=.14,color=TEAL), T("e⁻",28,TEAL).shift(UP*.38)).move_to([x,y,0])


def hop(scene, e, xs=(-2.25,-.65,.95), total=1.5):
    for x in xs:
        scene.play(e.animate.move_to([x,.85,0]), run_time=total/len(xs), rate_func=smooth)


class Plot:
    """Affine house plotting helper, reused from the reference film."""
    def __init__(self,box,xr,yr,yticks=()):
        self.x0,self.x1,self.y0,self.y1=box
        self.xr,self.yr=xr,yr
        self.parts=VGroup(Line(self.pt(xr[0],yr[0]),self.pt(xr[1],yr[0]),color=TEXT,stroke_width=2),
                          Line(self.pt(xr[0],yr[0]),self.pt(xr[0],yr[1]),color=TEXT,stroke_width=2))
        for v,s in yticks:
            p=self.pt(xr[0],v)
            self.parts.add(Line(p,p+LEFT*.1,color=TEXT),T(s,28).next_to(p,LEFT,buff=.16))
    def pt(self,x,y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0),0])


class Emerson:
    def __init__(self,question=True,revealed=False):
        self.values=(20,50)
        self.total=sum(self.values)
        self.both=100
        self.p=Plot((-1.5,6.0,-1.48,2.15),(0,4),(0,110),[(0,"0"),(50,"50"),(100,"100")])
        self.axes=VGroup(self.p.parts,label("Relative O₂ release",2.1,2.75,32,BLUE))
        self.xs=(-.15,2.2,4.75)
        self.bars=VGroup();self.numbers=VGroup()
        for x,v in zip(self.xs[:2],self.values):
            top=self.p.pt(0,v)[1]
            self.bars.add(Rectangle(width=1.0,height=top+1.48,color=BLUE,fill_opacity=.7)
                          .move_to([x,(top-1.48)/2,0]))
            self.numbers.add(label(str(v),x,top+.3,30,BLUE,True))
        self.names=VGroup(label("deep red",self.xs[0],-1.9,28,DEEP_RED),
                         label("shorter red",self.xs[1],-1.9,28,SHORT_RED),
                         label("both",self.xs[2],-1.9,28))
        y=self.p.pt(0,self.total)[1]
        self.sumline=DashedLine([-1.4,y,0],[5.9,y,0],color=TEXT,dash_length=.14)
        self.sumlabel=label(f"computed sum:\n{self.values[0]} + {self.values[1]} = {self.total}",1.45,1.6,28)
        self.outline=Rectangle(width=1.0,height=self.p.pt(0,self.both)[1]+1.48,
                           color=BLUE,stroke_opacity=.5).move_to([4.75,(self.p.pt(0,self.both)[1]-1.48)/2,0])
        self.qmark=label("?",4.75,-.6,44,BLUE)
        self.filled=self.outline.copy().set_fill(BLUE,opacity=.8).set_stroke(BLUE,opacity=1)
        self.hundred=label(str(self.both),4.75,self.p.pt(0,self.both)[1]+.3,30,BLUE,True)
        self.caption=VGroup(label("Emerson, Chalmers & Cederstrand · 1957",.0,3.34,28),
            label("Illustrative values · shape of result, not measurements",0,-3.42,28))
        # Compact carried world, redrawn with legible labels rather than shrinking text.
        self.mini=VGroup(VGroup(*[Line([a,-.1,0],[b,-.1,0],color=TEXT) for a,b in [(-6.6,-6.2),(-5.19,-4.25),(-3.35,-2.95)]]),
                         VGroup(*[Line([a,.1,0],[b,.1,0],color=TEXT) for a,b in [(-6.6,-6.2),(-5.19,-4.25),(-3.35,-2.95)]]),
                         badge("PSII",-5.7,0,GREEN,28),badge("PSI",-3.8,0,GREEN,28),
                         arrow((-5.05,0),(-4.45,0),TEAL,3),
                         label("schematic",-4.8,-1.75,28))
        self.jam=VGroup(*[Dot(.09,color=TEAL).move_to([-4.9+i*.2,.65,0]) for i in range(3)])
        flask=Polygon([-5.3,.9,0],[-5.3,1.25,0],[-4.8,1.25,0],[-4.8,.9,0],
                     [-4.25,.15,0],[-5.85,.15,0],color=GREEN,fill_color=GREEN,fill_opacity=.16)
        self.flask=VGroup(flask.shift(UP*.35),label("green algae",-4.9,-1.2,28,GREEN))
        self.deep=arrow((-6.0,2.6),(-5.4,1.25),DEEP_RED,7)
        self.short=arrow((-3.7,2.6),(-4.8,1.25),SHORT_RED,7)
        self.question=label("Predict: both beams together. Sum, less, or more?",1.3,-2.62,32)
        self.effect=stamp("enhancement effect",2.2,-2.7,TEAL,34)
        self.all=VGroup(self.axes,self.bars,self.numbers,self.names,self.sumline,self.sumlabel,
                       self.caption,self.mini,self.flask,self.deep,self.short)
        if revealed:self.all.add(self.filled,self.hundred,self.effect)
        else:self.all.add(self.outline,self.qmark)
        if question:self.all.add(self.question)


class S00Title(TitleCard):
    TITLE = "From Water to NADPH"
    LESSON = LESSON_TITLE
    def construct(self):
        l=leaf().move_to([0,-1.2,0]); b=bubble(x=4.7,y=-.6)
        rays=photons((-4.6,-3.9,3.8),y=.0)
        title=T(self.TITLE,48,font=TITLE_FONT).move_to([0,1.45,0])
        lesson=label("Photosynthesis: Light to a Proton Gradient to Sugar",0,2.55,28)
        schem=label("schematic",0,-3.2,28)
        self.add(l,rays,schem)
        self.play(FadeIn(title),FadeIn(lesson),FadeIn(b),run_time=.4)
        self.play(b.animate.shift(UP*.5),rays.animate.shift(DOWN*.2),run_time=1.6)
        # Exactly the requested two seconds, including the silent title audio.


class S01Question(SpokenScene):
    def construct(self):
        l=leaf().move_to([-3.5,-.2,0]); b=bubble(x=-3.4,y=2.0)
        self.add(l,label("schematic",-3.5,-2.7,28),b)
        shimmer(self)
        self.at("Almost every oxygen")
        self.play(b.animate.shift(UP*.55),run_time=1.0)
        self.at("was built")
        w=VGroup(badge("H₂O",-4.35,.25,BLUE),badge("H₂O",-2.5,-.65,BLUE))
        rings=VGroup(*[SurroundingRectangle(m,color=BLUE,buff=.08,corner_radius=.15) for m in w])
        self.play(ReplacementTransform(b,w),run_time=.7)
        self.play(Create(rings),run_time=.4)
        self.at("Where was it")
        q=label("Where was water\nsplit, and why?",3.3,.3,40)
        self.play(FadeIn(q),run_time=.55)
        self.finish()


class S02TwoRooms(SpokenScene):
    def construct(self):
        l=leaf().move_to([-3.5,-.2,0]);self.add(l)
        outline=Ellipse(width=11.9,height=5.7,color=GREEN,stroke_width=4,fill_color=GREEN,fill_opacity=.035)
        inner=Ellipse(width=11.55,height=5.35,color=GREEN,stroke_width=2)
        schem=label("schematic",5,-3.25,28)
        self.at("Zoom inside")
        self.play(ReplacementTransform(l,outline),Create(inner),FadeIn(schem),run_time=1.35)
        shimmer(self)
        self.at("A double membrane")
        self.play(Indicate(outline,color=GREEN,scale_factor=1.01),
                  FadeIn(label("double membrane",0,2.2,28,GREEN)),run_time=.6)
        stacks=VGroup(*[RoundedRectangle(width=4.8,height=.48,corner_radius=.23,color=GREEN,
                        fill_color=GREEN,fill_opacity=.15,stroke_width=3).move_to([-1.2,y,0])
                        for y in (-1.25,-.62,.01)])
        self.at("Flattened membrane sacs")
        self.play(LaggedStart(*[Create(s) for s in stacks],lag_ratio=.3),run_time=.9)
        self.at("called thylakoids")
        self.play(FadeIn(label("thylakoids (grana)",-1.2,.8,32,GREEN)),run_time=.45)
        self.play(FadeIn(label("lumen",-1.2,-.62,28,RED)),run_time=.4)
        self.at("The fluid surrounding")
        self.play(FadeIn(label("stroma",3.35,1.1,32)),run_time=.55)
        self.finish()


class S03LightStage(SpokenScene):
    def construct(self):
        w=World(stations=False);self.add(w.all);shimmer(self)
        self.at("The light reactions")
        rays=photons((-3.5,-2.6),1.6)
        self.play(FadeIn(rays),run_time=.6)
        self.at("They do not build")
        sugar=badge("sugar made here?",0,.85,PURPLE)
        self.play(FadeIn(sugar),run_time=.35)
        cross=Cross(sugar,stroke_color=PURPLE,stroke_width=4)
        cross.layout_ok = "covered"  # Deliberate narrated strike-through.
        self.play(Create(cross),run_time=.4)
        self.play(FadeOut(sugar),FadeOut(cross),run_time=.4)
        self.at("Instead they store")
        self.play(FadeIn(w.atp,shift=UP*.2),run_time=.5)
        self.at("and NADPH")
        self.play(FadeIn(w.nadph,shift=UP*.2),run_time=.5)
        self.at("Oxygen gas")
        b=bubble(x=-4.2,y=-1.35)   # water is split on the lumen side
        self.play(FadeIn(b),run_time=.4)
        self.play(Indicate(b,color=BLUE,scale_factor=1.06),run_time=.9)
        self.finish()


class S04Ps2Water(SpokenScene):
    def construct(self):
        w=World(names=False);self.add(w.base);shimmer(self)
        self.at("Two pigment complexes")
        self.play(FadeIn(w.ps2),FadeIn(w.ps1),FadeIn(w.chain),run_time=.65)
        self.at("photosystem II and")
        self.play(FadeIn(w.ps_names[0]),run_time=.35)
        self.at("photosystem I")
        self.play(FadeIn(w.ps_names[1]),run_time=.5)
        self.at("In photosystem II")
        antenna=VGroup(*[Dot(.13,color=GREEN).move_to([-4.65+i*.3,.88,0]) for i in range(4)])
        self.play(FadeIn(antenna),run_time=.4)
        self.at("antenna pigments")
        rays=photons((-4.7,-4.0),2.0)
        self.play(FadeIn(rays),run_time=.4)
        self.at("funnel light energy")
        pulse=Dot(.13,color=YELLOW).move_to([-4.6,1.35,0]);self.add(pulse)
        self.play(pulse.animate.move_to([-4.2,.3,0]),run_time=.7)
        self.at("reaction center")
        self.play(Flash([-4.2,.3,0],color=YELLOW,flash_radius=.35),FadeOut(pulse),run_time=.6)
        self.at("boosting electrons")
        e=electron(-4.2,.5);self.add(e)
        self.play(e.animate.move_to([-2.25,.85,0]),run_time=.85)
        self.at("Split water")
        water=badge("H₂O",-4.2,-1.4,BLUE);self.play(FadeIn(water),run_time=.3)
        refill=Dot(.14,color=TEAL).move_to([-4.2,-1.0,0]);b=bubble(x=-5.35,y=-1.3);h=label("H⁺",-3.3,-1.5,28,RED)
        self.play(ReplacementTransform(water,refill),FadeIn(b),FadeIn(h),run_time=.45)
        self.play(refill.animate.move_to([-4.2,-.68,0]),b.animate.shift(LEFT*.05),run_time=.7)
        self.play(FadeOut(refill),run_time=.25)
        self.finish()


class S05OxygenTag(SpokenScene):
    def construct(self):
        w=World();self.add(w.all);shimmer(self)
        water=badge("H₂O",-4.2,-1.45,BLUE);self.add(water)
        ring=SurroundingRectangle(water,color=BLUE,buff=.12,corner_radius=.2,stroke_width=5)
        tag=label("heavy-isotope tag",-1.2,-2.2,28,BLUE)
        self.at("Tag the oxygen")
        self.play(Create(ring),FadeIn(tag),run_time=.55)
        self.at("and released O2")
        b=bubble(x=-4.2,y=-1.45);newring=Circle(.66,color=BLUE,stroke_width=5).move_to(b)
        self.play(ReplacementTransform(water,b),Transform(ring,newring),run_time=.7)
        self.at("Oxygen gas comes")
        self.play(Circumscribe(b,color=BLUE),run_time=.55)
        self.at("not from CO2")
        co=badge("CO₂",-.5,1.5,PURPLE);self.play(FadeIn(co),run_time=.35)
        c=Cross(co,stroke_color=PURPLE,stroke_width=4)
        c.layout_ok = "covered"  # Narrated exclusion of CO₂ as the O₂ source.
        self.play(Create(c),run_time=.35)
        self.play(FadeOut(co),FadeOut(c),FadeOut(tag),run_time=.35)
        self.at("The summary equation")
        # Expanded accounting cancels six waters, then becomes the net equation.
        eq=VGroup(T("6 CO₂",28,PURPLE),T("+ 12 H₂O",28,BLUE),T("→",28),
                  T("C₆H₁₂O₆",28,PURPLE),T("+ 6 O₂",28,BLUE),T("+ 6 H₂O",28,BLUE))
        eq.arrange(RIGHT,buff=.13).move_to([.7,2.55,0])
        self.play(FadeIn(eq),run_time=.35)
        x=Cross(eq[-1],stroke_color=BLUE,stroke_width=3)
        x.layout_ok = "covered"  # Deliberate cancellation in the accounting.
        split=label("12 H₂O split, 6 formed",1.2,1.65,28,BLUE)
        self.play(Create(x),FadeIn(split),run_time=.4)
        self.wait(.4)
        net=VGroup(T("6 CO₂",28,PURPLE),T("+ 6 H₂O",28,BLUE),T("→",28),
                   T("C₆H₁₂O₆",28,PURPLE),T("+ 6 O₂",28,BLUE)).arrange(RIGHT,buff=.15).move_to(eq)
        self.play(ReplacementTransform(eq,net),FadeOut(x),run_time=.45)
        self.wait(1.5)
        self.play(FadeOut(net),FadeOut(split),run_time=.4)
        self.finish()


class S06EmersonSetup(SpokenScene):
    def construct(self):
        w=World();self.add(w.all)
        e=Emerson()
        self.at("How do biologists")
        self.play(FadeOut(w.all),run_time=.35)
        self.play(FadeIn(e.mini,shift=LEFT*.25),FadeIn(e.axes),FadeIn(e.caption),run_time=.6)
        self.at("Researchers shown")
        self.play(FadeIn(e.flask),run_time=.5)
        self.at("Deep red light")
        self.play(FadeIn(e.deep),FadeIn(e.names[0]),run_time=.35)
        self.play(GrowFromEdge(e.bars[0],DOWN),FadeIn(e.numbers[0]),run_time=.65)
        self.at("Shorter red light")
        self.play(FadeOut(e.deep),FadeIn(e.short),FadeIn(e.names[1]),run_time=.35)
        self.play(GrowFromEdge(e.bars[1],DOWN),FadeIn(e.numbers[1]),run_time=.65)
        self.play(Create(e.sumline),FadeIn(e.sumlabel),run_time=.6)
        self.at("Shine both together")
        self.play(FadeIn(e.deep),FadeIn(e.outline),FadeIn(e.qmark),FadeIn(e.names[2]),run_time=.45)
        self.at("Do you get")
        self.play(FadeIn(e.question),run_time=.45)
        self.finish()


class S07Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.add(Emerson().all)
        self.wait(5)


class S08EmersonReveal(SpokenScene):
    def construct(self):
        e=Emerson();self.add(e.all)
        self.at("More than the sum")
        self.play(FadeOut(e.question),FadeOut(e.qmark),GrowFromEdge(e.filled,DOWN),
                  FadeIn(e.hundred),run_time=1.0)
        self.at("On its own")
        self.play(FadeOut(e.short),run_time=.45)
        self.at("so the slower one")
        # Neutral on purpose: the lesson does not say which photosystem is the slower one.
        self.play(Circumscribe(VGroup(e.mini[2],e.mini[3]),color=RED),run_time=.6)
        self.at("Together both run")
        self.play(FadeIn(e.short),run_time=.35)
        self.play(Circumscribe(e.mini[2],color=GREEN),Circumscribe(e.mini[3],color=GREEN),run_time=1.0)
        self.at("That boost")
        self.play(FadeIn(e.effect),run_time=.6)
        self.finish()


class S09EtcProtons(SpokenScene):
    def construct(self):
        e=Emerson(question=False,revealed=True);self.add(e.all)
        w=World()
        self.at("Between the photosystems")
        self.play(FadeOut(e.all),FadeIn(w.all),run_time=.75)
        shimmer(self)
        dot=electron(-3.25,.85)
        self.at("electrons step")
        self.play(FadeIn(dot),run_time=.25)
        hop(self,dot,total=1.8)
        self.at("by redox reactions")
        ox=label("oxidised",-2.25,1.5,28);red=label("reduced",.95,1.5,28,TEAL)
        self.play(FadeIn(ox),FadeIn(red),run_time=.45)
        self.at("These transfers push")
        self.play(FadeOut(ox),FadeOut(red),run_time=.3)
        h=label("H⁺",-.65,1.65,32,RED);self.play(FadeIn(h),run_time=.3)
        self.at("from the stroma")
        self.play(h.animate.move_to([-.65,-1.35,0]),run_time=1.1)
        self.at("Split water adds")
        water=badge("H₂O",-4.2,-1.4,BLUE);more=protons(5)
        self.play(FadeIn(water),run_time=.3)
        self.play(FadeOut(water),FadeIn(more),run_time=.8)
        drift_protons(more)
        self.finish()


class S10PsiNadph(SpokenScene):
    def construct(self):
        w=World(packed=True);self.add(w.all);drift_protons(w.h);shimmer(self)
        e=electron(.95,.85);self.add(e)
        self.at("At photosystem I")
        self.play(e.animate.move_to([2.55,.75,0]),run_time=.7)
        self.at("light boosts")
        rays=photons((1.45,1.95),2.0);self.play(FadeIn(rays),run_time=.3)
        self.play(e.animate.move_to([2.55,1.7,0]),run_time=.7)
        self.at("In the stroma")
        nadp=badge("NADP⁺",4.65,2.0,TEAL);self.play(FadeIn(nadp),run_time=.45)
        self.at("they pass to")
        self.play(FadeOut(e[1]),e[0].animate.move_to(nadp.get_left()+LEFT*.18),run_time=.7)
        self.at("That reduces it")
        loaded=badge("NADPH",4.65,2.0,TEAL)
        self.play(FadeOut(e),ReplacementTransform(nadp,loaded),run_time=.65)
        self.play(FadeIn(label("stroma side",4.65,2.8,28,TEAL)),run_time=.4)
        self.finish()


class S11GradientPh(SpokenScene):
    def construct(self):
        w=World(packed=True);self.add(w.all);drift_protons(w.h)
        self.at("Protons cannot cross")
        h=label("H⁺",-.7,-.65,30,RED);self.add(h)
        self.play(h.animate.move_to([-.7,-.55,0]),run_time=.5)
        self.play(h.animate.move_to([-.7,-1.0,0]),run_time=.5)
        self.at("so they pack")
        self.play(w.tint.animate.set_fill(RED,opacity=.15),
                  FadeIn(label("proton gradient",-.3,-3.13,30,RED)),run_time=.7)
        # Qualitative gauge: deliberately marked schematic, with no invented pH values.
        gauge=Line([4.65,.7,0],[4.65,2.6,0],color=TEXT,stroke_width=4)
        higher=label("higher pH",2.8,2.55,28)
        st=arrow((3.95,2.55),(4.63,2.55),TEXT,3)
        low=arrow((5.35,2.3),(4.67,2.3),RED,3)
        self.at("Higher proton concentration")
        self.play(Create(gauge),FadeIn(st),FadeIn(higher),FadeIn(low),run_time=.5)
        self.at("means lower pH")
        self.play(low.animate.shift(DOWN*1.45),run_time=.65)
        self.play(FadeIn(label("more H⁺ = lower pH",-.9,1.75,30,RED)),run_time=.45)
        self.at("The lumen turns acidic")
        self.play(FadeIn(label("low pH",5.55,.5,28,RED)),run_time=.5)
        self.at("while the stroma")
        self.play(Indicate(higher,color=TEXT,scale_factor=1.03),run_time=.55)
        self.finish()


class S12AtpSynthase(SpokenScene):
    def construct(self):
        w=World(packed=True);self.add(w.all);drift_protons(w.h);shimmer(self)
        self.at("One exit stays open")
        self.play(FadeIn(w.synthase),run_time=.7)
        self.at("the enzyme ATP synthase")
        self.play(FadeIn(w.atp_name),run_time=.5)
        self.at("Protons stream back")
        h=Dot(.14,color=RED).move_to([4.8,-1.9,0]);self.add(h)
        self.play(h.animate.move_to([4.8,1.6,0]),Rotate(w.rotor,PI,about_point=[4.8,.92,0]),run_time=1.3)
        self.play(FadeOut(h),run_time=.3)
        self.at("powering it to join")
        adp=badge("ADP + Pᵢ",3.9,2.0,GOLD);self.play(FadeIn(adp),run_time=.5)
        self.at("into a Tp")
        self.play(ReplacementTransform(adp,w.atp),Rotate(w.rotor,PI,about_point=[4.8,.92,0]),run_time=.65)
        self.at("Light driven chemiasmosis")
        self.play(FadeIn(label("chemiosmosis",-1.6,1.75,30,GOLD)),run_time=.45)
        self.at("is photophosphorylation")
        self.play(FadeIn(label("photophosphorylation",-.5,2.65,30,GOLD)),run_time=.5)
        self.finish()


class S13GuidingIdea(SpokenScene):
    def construct(self):
        w=World(synthase=True,products=True,packed=True);self.add(w.all)
        drift_protons(w.h);shimmer(self)
        water=badge("H₂O",-4.2,-1.35,BLUE);self.add(water)
        self.at("Now both products")
        self.play(Circumscribe(w.products,color=TEXT),run_time=.7)
        self.at("Light drives electrons")
        rays=VGroup(photons((-4.3,),1.85),arrow((1.0,2.3),(1.95,1.2),YELLOW))
        self.play(FadeIn(rays),run_time=.3)
        # water -> PSII -> each carrier in turn -> PSI -> NADPH; the stations stay in front of the line.
        path=VGroup(Line([-4.2,-1.0,0],[-4.2,-.68,0],color=TEAL,stroke_width=8),
            *[Line([a,0,0],[b,0,0],color=TEAL,stroke_width=8) for a,b in
              ((-3.45,-2.54),(-1.96,-.94),(-.36,.66),(1.24,1.80))],
            Line([2.55,.68,0],[2.55,1.6,0],color=TEAL,stroke_width=8))
        self.play(LaggedStart(*[Create(q) for q in path],lag_ratio=.8),run_time=1.6)
        e=Dot(.14,color=TEXT).move_to([-4.2,-.95,0]);self.add(e)
        self.play(e.animate.move_to([-4.2,-.45,0]),run_time=.25)
        self.play(e.animate.move_to([-3.6,0,0]),run_time=.2)
        self.play(e.animate.move_to([1.95,0,0]),run_time=1.0,rate_func=linear)
        self.play(e.animate.move_to([2.55,.5,0]),run_time=.2)
        self.play(e.animate.move_to([2.55,1.5,0]),run_time=.25)
        self.play(FadeOut(e),run_time=.15)
        self.at("Protons packed")
        h=Dot(.14,color=RED).move_to([4.8,-2.0,0]);self.add(h)
        self.play(h.animate.move_to([4.8,1.25,0]),Rotate(w.rotor,PI,about_point=[4.8,.92,0]),run_time=1.2)
        self.play(FadeOut(h),Circumscribe(w.atp,color=GOLD),run_time=.5)
        self.finish()


class S14Disruptions(SpokenScene):
    def construct(self):
        w=World(synthase=True,products=True,packed=True);self.add(w.all)
        b=bubble(x=-4.55,y=-1.3);self.add(b)
        e=electron(-2.25,.8);self.add(e)
        block=Rectangle(width=.4,height=1.6,color=RED,fill_opacity=1).move_to([-.65,0,0])
        status=stamp("ETC blocked",-.6,2.1,RED,32)
        self.at("Block the chain")
        self.play(FadeIn(block,shift=DOWN*.6),FadeIn(status),run_time=.55)
        self.at("electrons back up")
        jam=VGroup(*[Dot(.13,color=TEAL).move_to([-2.1+i*.4,.8,0]) for i in range(3)])
        self.play(ReplacementTransform(e,jam),run_time=.5)
        self.at("Oxygen and ADPH")
        self.play(b.animate.set_opacity(.25),w.products.animate.set_opacity(.25),run_time=.6)
        stop=label("all stop",-.6,1.25,30,RED)
        self.at("all stop")
        self.play(FadeIn(stop),run_time=.4)
        self.at("Poke proton leaks")
        leak=stamp("H⁺ leak",-.6,2.1,RED,32)
        cover=Rectangle(width=.6,height=.55,color=BG,fill_opacity=1,stroke_width=0).move_to([3.87,0,0])
        edges=VGroup(Line([3.57,-.25,0],[3.57,.25,0],color=RED,stroke_width=4),
                     Line([4.17,-.25,0],[4.17,.25,0],color=RED,stroke_width=4))
        self.play(FadeOut(block),FadeOut(stop),FadeOut(jam),Transform(status,leak),FadeIn(cover),FadeIn(edges),run_time=.6)
        h=label("H⁺",3.87,-.75,30,RED);self.add(h)
        self.play(h.animate.move_to([3.87,.85,0]),w.h.animate.set_opacity(.25),w.tint.animate.set_fill(opacity=.02),run_time=1.0)
        self.play(FadeOut(h),run_time=.2)
        self.at("Oxygen and NADPH continue")
        first=label("continue at first",-.6,1.25,30,TEAL)
        self.play(b.animate.set_opacity(1),w.nadph.animate.set_opacity(1),FadeIn(first),run_time=.5)
        moving=Dot(.14,color=TEAL).move_to([-3.1,.8,0]);self.add(moving);hop(self,moving,total=1.0)
        self.at("but ATP stops")
        stopped=label("ATP stops",4.7,2.8,28,RED)
        self.play(FadeIn(stopped),run_time=.4)
        self.at("Then the next stage stalls")
        self.play(Transform(first,label("next stage stalls",-.6,1.25,30,RED)),run_time=.5)
        self.at("electron flow slows")
        self.play(moving.animate.shift(RIGHT*.7),b.animate.set_opacity(.5),w.nadph.animate.set_opacity(.5),run_time=1.3)
        self.finish()


class S15Idea(SpokenScene):
    def construct(self):
        w=World(synthase=True,products=True,packed=True);self.add(w.all);drift_protons(w.h);shimmer(self)
        water=badge("H₂O",-4.2,-1.3,BLUE);self.add(water)
        self.at("In a leaf")
        b=bubble(x=-5.33,y=-1.3);self.play(FadeIn(b),run_time=.5)
        self.play(Indicate(b,color=BLUE,scale_factor=1.04),run_time=.9)
        self.at("Split water refilled")
        e=Dot(.14,color=TEAL).move_to([-4.2,-.8,0]);self.add(e)
        self.play(e.animate.move_to([-4.2,.85,0]),run_time=.5)
        hop(self,e,total=1.2)
        self.at("bound for NADPH")
        self.play(e.animate.move_to(w.nadph.get_bottom()+DOWN*.15),run_time=.7)
        self.play(FadeOut(e),run_time=.3)
        self.at("Packed protons powered")
        self.play(Rotate(w.rotor,PI,about_point=[4.8,.92,0]),Circumscribe(w.atp,color=GOLD),run_time=1.0)
        self.at("Both carriers are now ready")
        nextstage=stamp("next: Calvin cycle",-.7,2.25,PURPLE,32)
        self.play(FadeIn(nextstage),w.nadph.animate.shift(UP*.38),w.atp.animate.shift(UP*.38),run_time=.65)
        self.finish()


class S16End(EndCard):
    LINE = "Light drives electrons from water to NADPH; packed protons pay for ATP."
    def construct(self):
        mascot=hex_mascot(1.5).move_to([0,1.1,0])
        line=label("Light drives electrons from water to NADPH;\npacked protons pay for ATP.",0,-.7,36)
        host=label(SITE_HOST,0,-2.0,28,TEAL)
        self.play(FadeIn(mascot),FadeIn(line),run_time=.6)
        self.play(FadeIn(host),run_time=.3)
        self.play(Rotate(mascot.arm,-.55,about_point=mascot.arm.get_start()),rate_func=there_and_back,run_time=.6)
        self.finish()
