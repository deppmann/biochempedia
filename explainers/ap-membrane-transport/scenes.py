"""Downhill Doors. Shared palette: CHAPTERS.md; all biological drawings schematic.

Plots reuse the chi-square film's affine Plot helper. Their joined data points
come directly from the two teaching tables in CHAPTERS.md, with no fitted curve.
The prediction is deliberately still. No changes to narration or its timing.
"""
from bp_style import *

TAN, CORE = "#C4B090", "#9E8B6E"
BLUE, TEAL, GREEN = "#4DA6FF", "#3FB8C0", "#4CC97A"
ORANGE, PURPLE, RED = "#F28C38", "#A86BF0", "#E85D5D"
WHITE = "#FFFFFF"
LESSON_TITLE = "Moving Things Across: Channels, Carriers, Pumps and Vesicles"
SUBSTRATE = (0.5, 1, 2, 5, 10, 20)
RATE_A = (20, 33, 50, 71, 83, 91)
RATE_B = (2.5, 5, 10, 25, 50, 100)
TIMES = (0, 1, 2, 3)
VOLUMES = ((1, 1.02, 1.04, 1.06), (1, 1.15, 1.30, 1.45),
           (1, 1.03, 1.06, 1.09), (1, 1.14, 1.28, 1.42))


def label(s, x, y, size=28, color=TEXT):
    return T(s, size, color).move_to([x, y, 0])


def stamp(s, x, y, size=32, color=TEXT):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width+.42, height=t.height+.34,
                         corner_radius=.14, color=color, stroke_width=2,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


def particle(x, y, color, glucose=False):
    p = (RoundedRectangle(width=.44, height=.30, corner_radius=.08,
                          color=color, fill_opacity=.65, stroke_width=2)
         if glucose else Circle(.16, color=color, fill_opacity=.85, stroke_width=2))
    return p.move_to([x, y, 0])


def bob(group):
    for i, p in enumerate(group):
        home = p.get_center().copy()
        p.clock = i*.8
        def update(m, dt, home=home):
            m.clock += dt
            m.move_to(home + np.array([.035*np.sin(m.clock), .055*np.sin(m.clock*.8), 0]))
        p.add_updater(update)
    return group


def membrane(x0=-6.2, x1=6.2):
    return VGroup(Rectangle(width=x1-x0, height=1.1, stroke_width=0,
                           fill_color=CORE, fill_opacity=.30).move_to([(x0+x1)/2,0,0]),
                  Line([x0,.55,0],[x1,.55,0],color=TAN,stroke_width=5),
                  Line([x0,-.55,0],[x1,-.55,0],color=TAN,stroke_width=5))


def channel(x, color=TEAL):
    return VGroup(Rectangle(width=.44,height=1.25,stroke_width=0,fill_color=BG,fill_opacity=1).move_to([x,0,0]),
                  *[RoundedRectangle(width=.25,height=2.1,corner_radius=.10,
                                      color=color,fill_opacity=.35,stroke_width=3)
                    .move_to([x+d,0,0]) for d in (-.36,.36)])


def carrier(x, inward=False):
    # Alternating-access pocket, a cartoon rather than a molecular structure.
    body = RoundedRectangle(width=1.2,height=2.1,corner_radius=.25,
                            color=GREEN,fill_opacity=.18,stroke_width=3).move_to([x,0,0])
    side = -1 if inward else 1
    pocket = VMobject(color=GREEN,stroke_width=7).set_points_as_corners(
        [[x-.36,side*.85,0],[x-.22,-side*.35,0],
         [x+.22,-side*.35,0],[x+.36,side*.85,0]])
    return VGroup(body,pocket)


def stream(x, color, direction=-1, speed=.75, count=3):
    ps = VGroup()
    for i in range(count):
        p = particle(x,0,color)
        p.phase = i/count
        p.speed = speed
        def update(m,dt,x=x,direction=direction):
            m.phase = (m.phase+dt*m.speed)%1
            m.move_to([x, direction*(-1.7+3.4*m.phase), 0])
        p.add_updater(update)
        update(p,0)
        ps.add(p)
    return ps


class World:
    def __init__(self, x1=6.2, crowd=True):
        self.bilayer = membrane(x1=x1)
        self.names = VGroup(label("OUTSIDE",-5.25,2.75),label("INSIDE",-5.35,-2.7),
                            label("schematic",-5.25,-3.35))
        self.gas = VGroup(*[particle(x,y,WHITE) for x,y in
                           [(-5.5,1.5),(-4.8,2),(-3.9,1.6)]])
        self.glucose = VGroup(*[particle(x,y,GREEN,True) for x,y in
                               [(-3.2,1.5),(-2.6,2),(-2.0,1.6)]])
        self.k = VGroup(*[particle(x,y,TEAL) for x,y in
                         [(-3.8,-1.6),(-2.9,-2),(-2.0,-1.5)]])
        self.all = VGroup(self.bilayer,self.names)
        if crowd:
            self.all.add(self.gas,self.glucose,self.k)

    def drift(self):
        bob(self.gas); bob(self.glucose); bob(self.k)


def hill(x=3.7,y=0,small=False):
    # Explicitly schematic slope; this is a direction metaphor, not a data curve.
    g = VGroup(Line([-1.35,1.4,0],[1.35,-1.4,0],color=TEXT,stroke_width=4),
               *[particle(-1.35+dx,1.8+dy,WHITE) for dx,dy in
                 [(-.15,0),(.25,0),(.05,.35)]],particle(1.35,-1.05,WHITE))
    if small:
        g.scale(.35)
    g.move_to([x,y,0])
    return g


def predict_frame(final=False):
    w = World(x1=1.25,crowd=False)
    proteins = VGroup(*[carrier(x) for x in (-4.8,-2.5,-.2)])
    high = VGroup(*[particle(x,y,GREEN,True) for x,y in
                    [(-5.6,1.25),(-4.3,1.7),(-3,1.25),(-1.7,1.7),(-.4,1.25)]])
    low = VGroup(*[particle(x,-1.4,GREEN,True) for x in (-5.8,-3.7)])
    outside = label("outside: 10 units (held)",-2.25,2.75,30,GREEN)
    inside = label("inside: 10 units" if final else "inside: 2 units",-2.25,-2.65,30,GREEN)
    # Replace compartment labels with the quantitative labels at the same height.
    w.names.remove(w.names[0],w.names[1])
    q = stamp("Predict: where does\nnet flow stop?",3.85,1.6,34)
    unused = label("glucose not used up",3.85,-.1,28)
    badge = stamp("?",.45,-1.6,38,GREEN)
    teaching = label("invented teaching numbers",-1.1,-3.35,28)
    base = VGroup(w.all,proteins,high,low,outside,inside,teaching)
    return base, proteins, high, low, inside, q, unused, badge


class Plot:
    """House affine-coordinate helper, reused from ap-chi-square/scenes.py."""
    def __init__(self,box,xr,yr,xticks=(),yticks=()):
        self.x0,self.x1,self.y0,self.y1=box
        self.xr,self.yr=xr,yr
        self.parts=VGroup(Line(self.pt(xr[0],yr[0]),self.pt(xr[1],yr[0]),color=TEXT,stroke_width=2),
                          Line(self.pt(xr[0],yr[0]),self.pt(xr[0],yr[1]),color=TEXT,stroke_width=2))
        for v,s in xticks:
            p=self.pt(v,yr[0]); self.parts.add(Line(p,p+DOWN*.1,color=TEXT),T(s,24).next_to(p,DOWN,buff=.16))
        for v,s in yticks:
            p=self.pt(xr[0],v); self.parts.add(Line(p,p+LEFT*.1,color=TEXT),T(s,24).next_to(p,LEFT,buff=.16))

    def pt(self,x,y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0),0.])

    def data(self,xs,ys,color,dashed=False):
        path=VMobject(color=color,stroke_width=4).set_points_as_corners([self.pt(x,y) for x,y in zip(xs,ys)])
        line=DashedVMobject(path,num_dashes=28) if dashed else path
        return VGroup(line,*[Dot(self.pt(x,y),radius=.055,color=color) for x,y in zip(xs,ys)])


def mini_world():
    return VGroup(membrane(-6.2,-2.8),channel(-5.35),carrier(-3.65),
                  label("OUTSIDE",-4.5,2.4),label("INSIDE",-4.5,-2.4),
                  label("schematic",-4.5,-3.35),label("K⁺",-5.95,1.55,28,TEAL),
                  label("glucose",-3.65,1.9,28,GREEN))


class S00Title(TitleCard):
    TITLE = "Downhill Doors"
    LESSON = LESSON_TITLE

    def construct(self):
        w=World(); w.drift()
        self.add(w.all,bob(VGroup(particle(4.9,1.5,BLUE),particle(5.6,-1.5,BLUE))))
        title=label(self.TITLE,1,2.85,48)
        lesson=label("Moving Things Across",1,-2.9,28)
        self.add(title,lesson)
        self.wait(2)


class S01Question(SpokenScene):
    def construct(self):
        w=World(); w.drift(); self.add(w.all)
        self.at("Every cell")
        self.at("How does anything")
        q=stamp("How cross?\nWhich way?",3.6,2.45,38)
        self.play(FadeIn(q),run_time=.55)
        self.at("sheet of oil")
        self.play(w.bilayer[0].animate.set_fill(opacity=.55),
                  FadeIn(label("oily lipid core",0,0,30)),run_time=.45)
        self.finish()


class S02GradientLipid(SpokenScene):
    def construct(self):
        w=World(); w.drift(); h=hill()
        self.add(w.all)
        self.at("A difference across")
        self.play(Transform(w.bilayer,membrane(x1=1.25)),FadeIn(h),run_time=.8)
        self.at("concentration gradient")
        self.play(FadeIn(label("concentration\ngradient",3.7,2.75,30)),run_time=.5)
        self.at("net movement runs downhill")
        rolling=particle(2.55,1.5,WHITE); self.add(rolling)
        self.play(rolling.animate.move_to([5,-1,0]),run_time=1.5,rate_func=linear)
        self.at("from higher to lower")
        self.play(FadeIn(label("high",1.75,2.05)),FadeIn(label("low",5.85,-1.5)),run_time=.4)
        self.at("passive transport")
        self.play(FadeIn(label("passive: downhill",3.7,-2.65,28)),run_time=.5)
        self.at("no direct energy")
        self.play(FadeIn(label("no direct energy",3.7,-3.25,28)),run_time=.4)
        self.at("Small")
        gas=stream(-4.8,WHITE,speed=.22,count=2); self.add(gas)
        self.at("oxygen and carbon dioxide")
        rejected=VGroup(particle(-1.3,1.1,TEAL),particle(-.3,1.1,GREEN,True))
        self.add(rejected)
        self.play(rejected.animate.shift(DOWN*.5),run_time=.65)
        self.play(rejected.animate.shift(UP*.5),run_time=.65)
        self.at("simple diffusion")
        self.play(FadeIn(label("simple diffusion:\nO₂, CO₂",-2.4,-2.7,30)),run_time=.5)
        self.finish()


class S03Channel(SpokenScene):
    def construct(self):
        w=World(x1=1.25); w.drift(); h=hill()
        self.add(w.all,h)
        self.at("Charged ions hardly cross")
        self.play(Transform(w.bilayer,membrane()),Transform(h,hill(5.3,1.9,True)),run_time=.6)
        blocked=particle(1.8,-1.5,TEAL); self.add(blocked)
        self.play(blocked.animate.move_to([1.8,-.9,0]),run_time=.7)
        self.play(blocked.animate.move_to([1.8,-1.5,0]),run_time=.6)
        self.at("Potassium and sodium")
        pore=channel(-1.2); self.play(FadeIn(pore),run_time=.65)
        flow=stream(-1.2,TEAL,1,.7); self.add(flow)
        na=particle(-.05,-1.5,ORANGE); self.add(na)
        self.at("selective tunnels")
        self.play(na.animate.move_to([-1.1,-.95,0]),run_time=.6)
        self.play(na.animate.move_to([.2,-1.6,0]),run_time=.6)
        self.play(FadeIn(label("K⁺ channel: selective tunnel",1.5,2.75,30,TEAL)),
                  FadeIn(label("Na⁺",.9,-1.7,28,ORANGE)),run_time=.4)
        self.at("Many channels gate")
        gate=Line([-1.65,-.66,0],[-.75,-.66,0],color=TEAL,stroke_width=8)
        self.play(FadeIn(gate),FadeOut(flow),run_time=.25)
        self.at("open and shut")
        self.play(Rotate(gate,PI/2,about_point=gate.get_start()),run_time=.4)
        self.play(Rotate(gate,-PI/2,about_point=gate.get_start()),run_time=.4)
        self.at("With no shape change")
        self.play(FadeOut(gate),FadeIn(flow),run_time=.3)
        self.at("millions each second")
        for p in flow: p.speed=1.7
        self.play(FadeIn(label("millions of ions/s",1.5,-2.8,28,TEAL)),run_time=.4)
        self.finish()


class S04Carrier(SpokenScene):
    def construct(self):
        w=World(); w.drift(); pore=channel(-1.2); c=carrier(2.1)
        self.add(w.all,pore,stream(-1.2,TEAL,1,1.1),c,label("K⁺ channel",-1.2,2.75,28,TEAL))
        g=particle(2.1,1.8,GREEN,True); self.add(g)
        self.at("Large polar molecules")
        self.at("It binds glucose")
        self.play(g.animate.move_to([2.1,.2,0]),run_time=.8)
        self.at("changes shape")
        self.play(Transform(c,carrier(2.1,True)),run_time=.75)
        self.at("releases it on the other")
        self.play(g.animate.move_to([2.1,-1.7,0]),run_time=.85)
        self.play(FadeIn(label("glucose carrier: flips shape",2.5,-2.75,30,GREEN)),run_time=.4)
        self.at("Because each trip")
        self.play(Transform(c,carrier(2.1)),run_time=1.2)
        self.at("carriers run slower")
        waiting=VGroup(particle(2.1,1.5,GREEN,True),particle(1.4,1.6,GREEN,True))
        self.play(FadeIn(waiting),run_time=.5)
        self.at("Both channels and passive carriers")
        bracket=VGroup(Line([-1.7,2.15,0],[2.8,2.15,0],color=TEXT),
                       Line([-1.7,2.15,0],[-1.7,1.95,0],color=TEXT),
                       Line([2.8,2.15,0],[2.8,1.95,0],color=TEXT))
        self.play(FadeIn(bracket),run_time=.4)
        self.at("facilitated diffusion")
        self.play(FadeIn(label("facilitated diffusion (passive)",1.5,3.35,32)),run_time=.5)
        self.finish()


class S05Question(SpokenScene):
    def construct(self):
        base,cs,high,low,inside,q,unused,badge=predict_frame()
        self.add(base)
        self.at("Now test a passive glucose carrier")
        self.at("Outside glucose is held steady")
        self.play(Indicate(high,color=GREEN,scale_factor=1.04),run_time=.6)
        self.at("while inside starts low")
        self.play(Indicate(low,color=GREEN,scale_factor=1.06),run_time=.6)
        self.at("does not use the glucose up")
        self.play(FadeIn(unused),run_time=.45)
        self.at("What happens inside")
        self.play(FadeIn(q),FadeIn(badge),run_time=.6)
        self.finish()


class S06Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        base,cs,high,low,inside,q,unused,badge=predict_frame()
        self.add(base,q,unused,badge)
        self.wait(5)


class S07Reveal(SpokenScene):
    def construct(self):
        base,cs,high,low,inside,q,unused,badge=predict_frame()
        self.add(base,q,unused,badge)
        self.at("Inside glucose climbs")
        self.play(FadeOut(q),FadeOut(badge),run_time=.3)
        count=ValueTracker(2)
        self.remove(inside); base.remove(inside)
        inside=always_redraw(lambda: label(f"inside: {round(count.get_value())} units",-2.25,-2.65,30,GREEN))
        self.add(inside)
        arriving=VGroup(*[particle(x,1.3,GREEN,True) for x in (-4.8,-2.5,-.2)])
        self.add(arriving)
        self.play(*[Transform(c,carrier(x,True)) for c,x in zip(cs,(-4.8,-2.5,-.2))],
                  arriving.animate.shift(DOWN*2.6),count.animate.set_value(8),run_time=1.2)
        self.at("both sides match")
        self.play(count.animate.set_value(10),run_time=.5)
        inside.clear_updaters()
        stop=label("net flow stops",3.85,1.6,32,GREEN)
        self.at("net flow stops")
        self.play(FadeIn(stop),run_time=.5)
        self.at("never piles glucose higher than outside")
        self.play(Indicate(inside,color=GREEN,scale_factor=1.04),run_time=.6)
        self.at("Molecules still cross both ways")
        arrows=VGroup(Arrow([-3.3,1,0],[-3.3,-1,0],color=GREEN,buff=0),
                      Arrow([-1.7,-1,0],[-1.7,1,0],color=GREEN,buff=0))
        self.play(FadeIn(arrows),Transform(stop,label("equal both ways",3.85,1.6,30,GREEN)),run_time=.6)
        self.at("dynamic equilibrium")
        self.play(FadeIn(label("dynamic\nequilibrium",3.85,2.8,32,GREEN)),run_time=.5)
        self.at("The protein chose glucose")
        self.play(FadeOut(unused),FadeIn(label("protein: who & speed",3.8,-.8,28)),run_time=.5)
        self.at("the gradient chose which way")
        self.play(FadeIn(label("gradient: direction",3.8,-1.6,28)),run_time=.5)
        self.finish()


class S08DataAb(SpokenScene):
    def construct(self):
        w=mini_world(); old=predict_frame(final=True)[0]; self.add(old)
        p=Plot((-1.4,5.8,-2.15,2.0),(0,20),(0,110),
               [(0,"0"),(10,"10"),(20,"20")],[(0,"0"),(50,"50"),(100,"100")])
        self.at("That bottleneck shows up")
        # Move carried geometry explicitly; never morph letters into proteins.
        self.play(Transform(old[0][0],w[0]),Transform(old[1][0],w[2]),
                  FadeOut(old[1][1:]),FadeOut(old[2]),FadeOut(old[3]),
                  FadeOut(old[4]),FadeOut(old[5]),FadeOut(old[6]),
                  Transform(old[0][1],VGroup(w[5])),
                  FadeIn(w[1]),run_time=.6)
        self.clear(); self.add(w[0],w[1],w[2],w[5])
        self.play(FadeIn(w[3]),FadeIn(w[4]),FadeIn(w[6]),FadeIn(w[7]),
                  FadeIn(p.parts),run_time=.2)
        self.clear(); self.add(w,p.parts)
        self.add(stream(-5.35,TEAL,1,.8,2),label("outside substrate (mM)",2.2,-3,28),
                 label("initial uptake rate (pmol/min)",2.2,2.6,28),
                 label("computed • invented teaching data",2.2,3.35,28))
        self.at("Two unknown proteins")
        a=p.data(SUBSTRATE,RATE_A,GREEN); b=p.data(SUBSTRATE,RATE_B,TEAL)
        controls=label("protein-free controls subtracted",2.4,-3.55,28)
        self.at("subtracting")
        self.play(FadeIn(controls),run_time=.5)
        self.at("When concentration doubles")
        self.play(Create(b),run_time=1.15)
        self.at("protein B's rate doubles too")
        values=VGroup(T("50",28,TEAL).move_to(p.pt(10,50)+DOWN*.5),
                      T("100",28,TEAL).move_to(p.pt(20,100)+UP*.33))
        self.play(FadeIn(values),run_time=.45)
        self.at("like an open channel")
        bl=label("B: channel-like",3.7,-1.45,30,TEAL)
        self.play(FadeIn(bl),run_time=.5)
        self.at("Protein I rises steeply")
        self.play(Create(a),run_time=1.3)
        self.at("then levels off")
        av=VGroup(T("83",28,GREEN).move_to(p.pt(10,83)+UP*.33),
                  T("91",28,GREEN).move_to(p.pt(20,91)+DOWN*.48))
        self.play(FadeIn(av),run_time=.5)
        self.at("That marks a carrier")
        self.play(FadeIn(label("A: carrier-like",.5,1.85,30,GREEN)),run_time=.5)
        self.finish()


class S09WaterDoor(SpokenScene):
    def construct(self):
        w=World(crowd=False); old=mini_world(); self.add(old)
        self.at("What about water")
        pore,c=channel(-1.2),carrier(2.1)
        self.play(Transform(old[0],w.bilayer),Transform(old[1],pore),Transform(old[2],c),
                  Transform(old[3],w.names[0]),Transform(old[4],w.names[1]),
                  Transform(old[5],w.names[2]),FadeOut(old[6]),FadeOut(old[7]),run_time=.7)
        self.clear(); self.add(w.all,pore,c)
        slow=stream(-4.2,BLUE,-1,.13,2); self.add(slow)
        self.at("crosses bare lipids slowly")
        slowlabel=label("bare lipid: slow",-3.9,2.2,30,BLUE)
        self.play(FadeIn(slowlabel),run_time=.5)
        self.at("huge volumes fast")
        aqua=channel(4.6,BLUE)
        self.play(FadeIn(aqua),run_time=.5)
        fast=stream(4.6,BLUE,-1,1.1,3); self.add(fast)
        self.at("special water channels")
        self.wait(.4)
        self.at("aquaporins")
        self.play(FadeIn(label("aquaporin:\nwater channel",3.9,2.75,32,BLUE)),run_time=.5)
        self.at("fast passive route for water")
        self.play(FadeIn(label("fast passive water route",2.5,-2.75,30,BLUE)),run_time=.5)
        self.finish()


class S10FrogEgg(SpokenScene):
    def construct(self):
        bath=RoundedRectangle(width=3.6,height=5.4,corner_radius=.3,color=BLUE,
                              fill_opacity=.08,stroke_width=2).move_to([-4.5,.1,0])
        eggs=VGroup(Circle(.6,color=WHITE,fill_opacity=.13).move_to([-4.5,1.3,0]),
                    Circle(.6,color=BLUE,fill_opacity=.22).move_to([-4.5,-1.25,0]))
        self.add(bath,eggs,label("Xenopus oocytes",-4.5,3.3,28),label("schematic",-4.5,-3.35))
        p=Plot((-1.4,5.8,-2.1,2.0),(0,3),(1,1.5),[(0,"0"),(1,"1"),(2,"2"),(3,"3")],
               [(1,"1.00"),(1.25,"1.25"),(1.5,"1.50")])
        self.add(p.parts,label("time (min)",2.2,-2.95,28),label("relative volume",2.2,2.5,28),
                 label("computed: simulated teaching data",2.15,3.5,28))
        lines=[p.data(TIMES,vs,c,dashed=(i==0)) for i,(vs,c) in enumerate(zip(VOLUMES,(WHITE,BLUE,RED,GREEN)))]
        self.at("published in 1992")
        self.play(FadeIn(label("Preston et al., 1992",2.2,3,28)),run_time=.4)
        self.at("called ChIP -28")
        names=VGroup(label("water-injected\ncontrol",-4.5,2.35,28,WHITE),
                     label("CHIP28 egg",-4.5,-2.3,28,BLUE))
        self.play(FadeIn(names),run_time=.5)
        self.at("In a dilute solution")
        self.play(FadeIn(label("dilute bath",-4.5,-2.85,28,BLUE)),run_time=.4)
        self.at("those eggs swelled far faster")
        # Schematic egg radius is derived from relative volume (r ∝ V^(1/3)).
        self.play(eggs[0].animate.scale(VOLUMES[0][-1]**(1/3)),
                  eggs[1].animate.scale(VOLUMES[1][-1]**(1/3)),Create(lines[0]),Create(lines[1]),run_time=1.4)
        legend=VGroup(label("control",.1,1.75,28,WHITE),label("CHIP28",.1,1.1,28,BLUE))
        self.play(FadeIn(legend),run_time=.4)
        self.at("A mercury blocker")
        blocker=stamp("mercuric chloride",-4.5,.05,28,RED)
        self.play(FadeIn(blocker),Create(lines[2]),run_time=.8)
        self.at("slowed swelling")
        redlabel=label("+ mercury",.1,.45,28,RED)
        self.play(FadeIn(redlabel),run_time=.4)
        self.at("a second chemical reversed the block")
        reversal=stamp("beta-\nmercaptoethanol",-4.5,.05,28,GREEN)
        self.play(ReplacementTransform(blocker,reversal),Create(lines[3]),run_time=.9)
        self.play(FadeIn(label("+ reversal",.1,-.2,28,GREEN)),run_time=.4)
        self.at("likely part of a water channel")
        self.play(FadeOut(reversal),run_time=.4)
        self.at("now called")
        self.play(FadeIn(stamp("aquaporin-1",-4.5,.05,30,BLUE)),run_time=.5)
        self.finish()


class S11Idea(SpokenScene):
    def construct(self):
        w=World(crowd=False)
        self.add(w.all,channel(-1.2),carrier(2.1),channel(4.6,BLUE),hill(-4.8,1.7,True))
        streams=VGroup(stream(-3.6,WHITE,-1,.25,2),stream(-1.2,TEAL,1,.8,2),stream(4.6,BLUE,-1,1,2))
        self.add(streams)
        g=particle(2.1,1.4,GREEN,True); self.add(g)
        self.at("So here is the rule")
        self.at("Passive transport runs from higher to lower")
        heading=label("passive: higher → lower",1.3,3.4,32)
        self.play(FadeIn(heading),g.animate.move_to([2.1,-1.4,0]),run_time=.8)
        self.at("no direct energy")
        self.play(FadeIn(label("no direct energy",1.3,2.8,28)),run_time=.4)
        self.at("net movement stops at dynamic equilibrium")
        eq=label("dynamic equilibrium: equal both ways",.9,-2.7,30)
        self.play(FadeIn(eq),FadeOut(streams),run_time=.5)
        balanced=VGroup(*[stream(x-.12,c,-1,.4,1) for x,c in ((-3.6,WHITE),(-1.2,TEAL),(4.6,BLUE))],
                        *[stream(x+.12,c,1,.4,1) for x,c in ((-3.6,WHITE),(-1.2,TEAL),(4.6,BLUE))])
        for st in balanced:
            for q in st: q.scale(.7)
        self.add(balanced)
        self.at("Lipid channels carriers and aquaporins")
        routes=VGroup(label("O₂",-2.85,1.35,28,WHITE),label("K⁺",-.4,1.35,28,TEAL),
                      label("glucose",2.1,1.5,28,GREEN),label("water",5.5,1.35,28,BLUE))
        self.play(FadeIn(routes),run_time=.5)
        self.at("choose who crosses and how fast")
        self.play(Transform(eq,label("proteins: who & speed",.7,-2.7,32)),run_time=.5)
        self.at("The gradient chooses which way")
        self.play(FadeIn(label("gradient: which way",.7,-3.4,32)),run_time=.5)
        self.finish()


class S12End(EndCard):
    LINE = "Proteins choose who and how fast; the gradient chooses which way."
