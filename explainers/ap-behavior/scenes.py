"""Chapter 1: Cue, Response, Consequence.

The shared colour map is in CHAPTERS.md. All natural-history drawings and
signals are schematic, not measurements. Signal motifs are deliberately
decorative, without axes or numerical scales. No molecular structures.
The fixed stage strip and ground-to-canopy habitat persist through the film.
"""
import math
from bp_style import *

ORANGE = "#F29E4C"       # same orange as the chi-square reference
PURPLE = "#B189E3"
WHITE = "#FFFFFF"
LESSON = "Behaviour: Responding and Communicating"
SKY = "#33434E"


def label(s, x, y, size=28, color=TEXT, font=FONT):
    return T(s, size=max(26, size), color=color, font=font).move_to([x, y, 0]).set_z_index(6)


def stamp(s, x=0, y=1.75, color=TEXT, size=32, pad=.26):
    t = label(s, x, y, size, color)
    b = RoundedRectangle(width=t.width+.55, height=t.height+pad,
                         corner_radius=.15, color=color, stroke_width=1.6,
                         fill_color=BG, fill_opacity=.96).move_to(t)
    return VGroup(b, t).set_z_index(7)


def compact_pill(text,x,y,color):
    t=label(text,x,y,28,color)
    b=RoundedRectangle(width=t.width+.4,height=t.height+.16,corner_radius=.09,
                       color=color,stroke_width=1.5,fill_color=BG,fill_opacity=1).move_to(t)
    return VGroup(b,t).set_z_index(7)


class StageStrip(VGroup):
    def __init__(self, active=(), **kwargs):
        super().__init__(**kwargs)
        self.blocks = []
        names = ("Cue", "Detect", "Respond", "Survive / reproduce")
        self.colors = (GOLD, WHITE, ORANGE, GREEN)
        for i, (x, w, name, c) in enumerate(zip(
                (-5.45, -2.9, -.1, 4.05), (1.65, 1.9, 2.15, 4.4), names, self.colors)):
            box = RoundedRectangle(width=w, height=.64, corner_radius=.12,
                                   color=c, stroke_width=2,
                                   fill_color=c, fill_opacity=.22 if i in active else .035)
            box.move_to([x, 3.22, 0])
            txt = label(name, x, 3.22, 26, c)
            g = VGroup(box, txt)
            self.blocks.append(g)
            self.add(g)
        for a, b in zip(self.blocks, self.blocks[1:]):
            self.add(Arrow(a.get_right()+RIGHT*.12, b.get_left()+LEFT*.12,
                           buff=0, color=TEXT, stroke_width=2,
                           max_tip_length_to_length_ratio=.25))
        self.set_z_index(10)

    def light(self, i):
        return self.blocks[i][0].animate.set_fill(self.colors[i], opacity=.3).set_stroke(width=3)


def monkey(x=0, y=-1.85, height=1.35, pose="forage"):
    """A vervet cartoon, with long tail and dark face; never an anatomical model."""
    body = Ellipse(width=.5, height=.65, color=WHITE, fill_opacity=.17).shift(DOWN*.12)
    legs = VGroup(Line([-.17,-.36,0],[-.32,-.7,0]),
                  Line([.16,-.36,0],[.36,-.67,0]),
                  Line([-.32,-.7,0],[-.05,-.7,0]),
                  Line([.36,-.67,0],[.55,-.67,0])).set_stroke(WHITE, 4)
    arm = VMobject(color=WHITE, stroke_width=4).set_points_as_corners(
        [[-.2,.04,0],[-.43,-.25,0],[-.5,-.52,0]])
    tail = CubicBezier([.23,-.27,0],[.85,-.55,0],[1.0,-.05,0],[.74,.15,0],
                       color=WHITE, stroke_width=3)
    hy = .43 if pose != "forage" else .22
    head = VGroup(Circle(.25, color=WHITE, fill_opacity=.12),
                  Circle(.17, color=WHITE, fill_color=BG, fill_opacity=1),
                  Dot([-.055,.10 if pose == "up" else (-.055 if pose == "down" else .035),0], radius=.027, color=WHITE),
                  Dot([.055,.10 if pose == "up" else (-.055 if pose == "down" else .035),0], radius=.027, color=WHITE))
    head.move_to([-.05,hy,0])
    ears = VGroup(Circle(.08, color=WHITE).move_to([-.3,hy+.04,0]),
                  Circle(.08, color=WHITE).move_to([.2,hy+.04,0]))
    g = VGroup(tail, legs, body, arm, ears, head).set_height(height)
    g.move_to([x,y,0]).set_z_index(3)
    return g


GROUND_X = (-3.25, -1.75, -.25, 1.25, 2.75)
CANOPY_POS = ((2.8,.65),(3.7,.7),(5.15,.5),(5.95,.65),(5.0,1.45))


def troop(pose="forage", canopy=False):
    if canopy:
        return VGroup(*[monkey(x,y,.72,pose) for x,y in CANOPY_POS])
    return VGroup(*[monkey(x, -1.9+.08*(i%2), 1.25, pose) for i,x in enumerate(GROUND_X)])


def gazes(animals, direction=UP):
    """Gaze extensions begin outside the head and stay clear of arms and tails."""
    g = VGroup()
    for m in animals:
        head = m[5]
        if direction[1] > 0:
            p = head.get_top() + UP*.13
            end = p + UP*.78
        else:
            p = head.get_left() + LEFT*.15 + DOWN*.10
            end = p + LEFT*.25 + DOWN*.78
        g.add(Arrow(p, end, color=ORANGE, buff=0,
                    stroke_width=3, max_tip_length_to_length_ratio=.16))
    return g.set_z_index(4)


def safe_halo():
    return RoundedRectangle(width=2.15, height=1.35, corner_radius=.35,
                            color=GREEN, fill_color=GREEN, fill_opacity=.13
                            ).move_to([3.2,.82,0]).set_z_index(1)


class Savanna(VGroup):
    """A 6.05-unit-tall world: pale sky, white acacia and swaying grass."""
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        sky = Rectangle(width=13.2, height=5.65, stroke_width=0,
                        fill_color=SKY, fill_opacity=1).move_to([0,-.35,0])
        ground = Rectangle(width=13.2, height=.85, stroke_width=0,
                           fill_color="#393729", fill_opacity=.65).move_to([0,-2.755,0])
        horizon = Line([-6.6,-2.33,0],[6.6,-2.33,0], color=GOLD, stroke_opacity=.18)
        trunk = Polygon([4.45,-2.38,0],[4.67,-2.38,0],[4.82,.58,0],[4.58,.58,0],
                        color=WHITE, stroke_width=2, fill_opacity=.06)
        limbs = VGroup(Line([4.66,-.1,0],[3.26,1.0,0]),
                       Line([4.7,.2,0],[5.85,1.1,0]),
                       Line([4.64,.2,0],[4.2,1.25,0])).set_stroke(WHITE,2,opacity=.4)
        crown = VGroup(*[Ellipse(width=w,height=h, color=WHITE, stroke_width=1.5,
                                 stroke_opacity=.38,fill_color=WHITE,fill_opacity=.055)
                        .move_to([x,y,0]) for x,y,w,h in
                        ((3.3,.8,2.8,1.5),(4.8,1.25,2.5,.95),(5.7,1.1,1.65,.7))])
        trunk.set_stroke(opacity=.45)
        self.tree = VGroup(trunk,limbs,crown)
        # One updater animates a grouped fringe; the motion is wind, not data.
        blades = VGroup()
        for i,x in enumerate(np.linspace(-6.45,6.45,37)):
            h = .48+.5*(.5+.5*np.sin(i*2.13))
            p0=np.array([x,-3.10,0]); p3=np.array([x+.16*np.sin(i),-3.10+h,0])
            b=CubicBezier(p0,p0+UP*h*.45,p3+DOWN*h*.3,p3,
                          color=WHITE,stroke_width=1.4,stroke_opacity=.24)
            b.rest=b.get_points().copy(); b.phase=i*.71
            blades.add(b)
        blades.wind_t=0.
        def wind(m,dt):
            m.wind_t += dt
            for b in m:
                pts=b.rest.copy()
                frac=np.clip((pts[:,1]+3.27)/1.1,0,1)
                pts[:,0] += .11*np.sin(.7*m.wind_t+b.phase)*frac**2
                b.set_points(pts)
        blades.add_updater(wind)
        self.add(sky,ground,horizon,self.tree,blades)
        self.set_z_index(-5)
        self.tag=label("schematic",-5.5,-3.53,28,WHITE).set_z_index(8)


def world(scene, active=(), animals=True, canopy=False):
    w=Savanna(); s=StageStrip(active)
    scene.add(w,s,w.tag)
    ms=troop(canopy=canopy) if animals else VGroup()
    if animals: scene.add(ms)
    return w,s,ms


def bird(x=0,y=0,color=WHITE,height=1.0, perched=False):
    body=Ellipse(width=.95,height=.5,color=color,fill_opacity=.12)
    head=Circle(.2,color=color,fill_opacity=.16).move_to([.43,.2,0])
    beak=Polygon([.6,.23,0],[.84,.15,0],[.6,.1,0],color=color,fill_opacity=.4)
    tail=Polygon([-.4,-.05,0],[-.91,.1,0],[-.77,-.25,0],color=color,fill_opacity=.13)
    if perched:
        wing=ArcBetweenPoints([-.25,.12,0],[.2,-.1,0],angle=1.4,color=color)
        feet=VGroup(Line([0,-.2,0],[-.05,-.5,0]),Line([.25,-.2,0],[.2,-.5,0])).set_stroke(color,2)
    else:
        wing=VMobject(color=color,stroke_width=4).set_points_as_corners(
            [[-.65,.42,0],[-.24,.94,0],[.07,.33,0],[.22,.65,0],[.52,.48,0]])
        feet=VGroup()
    g=VGroup(tail,body,wing,head,beak,feet).set_height(height)
    return g.move_to([x,y,0]).set_z_index(3)


def leopard(x=-4.3,y=.5,height=.9):
    body=Ellipse(width=1.35,height=.48,color=RED,fill_opacity=.2)
    head=Circle(.26,color=RED,fill_opacity=.2).move_to([.8,.14,0])
    ears=VGroup(Triangle(color=RED,fill_opacity=.2).scale(.09).move_to([.64,.38,0]),
                Triangle(color=RED,fill_opacity=.2).scale(.09).move_to([.9,.38,0]))
    legs=VGroup(*[Line([a,-.15,0],[a+.1,-.56,0],color=RED,stroke_width=3)
                  for a in (-.48,-.25,.36,.56)])
    tail=CubicBezier([-.6,.05,0],[-1.2,.1,0],[-1.2,.6,0],[-.98,.65,0],color=RED,stroke_width=3)
    spots=VGroup(*[Circle(.05,color=RED,stroke_width=2).move_to([xx,yy,0])
                    for xx,yy in ((-.4,.05),(0,.12),(.35,.03),(-.15,-.1))])
    return VGroup(tail,legs,body,head,ears,spots).set_height(height).move_to([x,y,0]).set_z_index(3)


def snake(x=4,y=.5,height=.8):
    # A physical animal silhouette, explicitly schematic, not a data curve.
    body=VMobject(color=RED,stroke_width=8).set_points_smoothly(
        [[-1,-.15,0],[-.55,.1,0],[0,-.15,0],[.45,.05,0],[.55,.55,0],[.85,.65,0]])
    head=Ellipse(width=.4,height=.2,color=RED,fill_opacity=.4).move_to([.85,.65,0])
    return VGroup(body,head).set_height(height).move_to([x,y,0]).set_z_index(3)


def motif(kind="eagle", x=0, y=0, width=1.8):
    """Sample a schematic pulse model, never an empirical acoustic recording.

    A triangular carrier multiplied by one or two Gaussian envelopes gives
    three consistent visual symbols. No axes, frequency units, measured call
    structure or biological acoustic parameters are implied by these motifs.
    """
    t=np.linspace(-1,1,201)
    amplitude,cycles,centres,spread={
        "eagle":(.26,5,(-.3,),.20),
        "leopard":(.12,6,(-.6,.6),.17),
        "snake":(.10,4,(0,),.34),
    }[kind]
    envelope=sum(np.exp(-.5*((t-c)/spread)**2) for c in centres)
    carrier=(2/PI)*np.arcsin(np.sin(TAU*cycles*t))
    values=amplitude*envelope*carrier
    points=np.column_stack((t,values,np.zeros_like(t)))
    g=VMobject(color=TEAL,stroke_width=3).set_points_as_corners(points)
    return g.set_width(width).move_to([x,y,0]).set_z_index(4)


def predators():
    # Each threat occupies its actual part of the habitat, not a row of cards.
    drawings=VGroup(leopard(-5.1,-1.85,.9),bird(-.2,.8,RED,.95),snake(5.45,-2.55,.65))
    names=VGroup(label("leopard",-5.1,-.95,28,RED),label("martial eagle",-.2,-.05,28,RED),
                 label("python",5.5,-1.4,28,RED))
    motifs=VGroup(motif("leopard",-5.1,-.4,1.8),motif("eagle",-.2,-.6,1.8),
                  motif("snake",5.6,-.8,1.1))
    return VGroup(*[VGroup(d,n,m) for d,n,m in zip(drawings,names,motifs)])


def speaker():
    box=RoundedRectangle(width=.7,height=1.0,corner_radius=.08,color=TEAL,fill_color=BG,fill_opacity=1)
    cones=VGroup(Circle(.21,color=TEAL).shift(DOWN*.12),Circle(.07,color=TEAL).shift(UP*.28))
    return VGroup(box,cones).move_to([-5.15,-1.92,0]).set_z_index(3)


def rings(scene, origin, run_time=1.0):
    arcs=VGroup(*[Arc(radius=r,start_angle=-.35,angle=.7,color=TEAL,stroke_width=3)
                   .shift(origin) for r in (.5,.8,1.1)])
    scene.play(LaggedStart(*[Create(a) for a in arcs],lag_ratio=.15),run_time=run_time)
    return arcs


def playback(scene, question=False):
    w,s,ms=world(scene,(0,1,2),True)
    sp=speaker(); sig=motif("eagle",-4.85,-.35,1.7)
    sigtag=label("signal · schematic",-4.5,.3,28,TEAL)
    ctrl=stamp("control: no predator present",0,2.03,PURPLE,30)
    cite=label("Seyfarth, Cheney & Marler, 1980",1.5,-3.53,28)
    scene.add(sp,sig,sigtag,ctrl,cite)
    q=stamp("Predict: eagle alarm, empty sky.\nWhat happens?",-2.3,1.55,size=36)
    marks=VGroup(*[label("?",m.get_x(),-.9,28) for m in ms])
    if question:
        scene.remove(ctrl)
        scene.add(q,marks)
    return w,s,ms,sp,sig,sigtag,ctrl,cite,q,marks


class S00Title(TitleCard):
    TITLE="Cue, Response, Consequence"
    LESSON=LESSON

    def construct(self):
        world(self)
        title=stamp("Cue, Response,\nConsequence",-1,.6,size=46)
        lesson=label(self.LESSON,0,2.2,26)
        self.play(FadeIn(title),FadeIn(lesson),run_time=.4)
        self.wait(1.2)
        self.play(FadeOut(title),FadeOut(lesson),run_time=.4)


class S01Question(SpokenScene):
    def construct(self):
        w,s,ms=world(self)
        shadow=Ellipse(width=4.3,height=.58,color=GOLD,stroke_width=2,
                       fill_color=BG,fill_opacity=.94).move_to([-4.4,-2.37,0]).set_z_index(2)
        self.at("A shadow passes")
        self.add(shadow)
        # The sweep continues until the response beat, with no idle gap.
        self.play(shadow.animate.stretch_to_fit_width(6.9).move_to([2,-2.37,0]),
                  run_time=max(.2,self.t_of("Moments later")-.2-self.elapsed()),rate_func=linear)
        self.at("Moments later")
        self.play(FadeOut(shadow),Transform(ms,troop("up")),run_time=.4)
        self.at("look up")
        self.play(Create(gazes(ms)),run_time=.4)
        self.at("Who told them")
        self.play(FadeIn(stamp("Who told them?",-.8,1.65,size=42)),run_time=.4)
        self.finish()

class S02Strip(SpokenScene):
    def construct(self):
        w,s,ms=world(self)
        q=stamp("Who told them?",-.8,1.65,size=42)
        self.add(q)
        self.at("Every response")
        self.play(FadeOut(q),run_time=.4)
        shadow=Ellipse(width=3.7,height=.6,color=GOLD,fill_color=BG,
                       fill_opacity=.9).move_to([-4.4,-2.38,0]).set_z_index(2)
        self.play(FadeIn(shadow),run_time=.3)
        eye=ms[0][5].get_left()+LEFT*.16
        pulse=Dot(shadow.get_left()+RIGHT*.25,radius=.10,color=GOLD).set_z_index(4)
        self.add(pulse)
        self.play(pulse.animate.move_to(eye),shadow.animate.shift(RIGHT*.55),run_time=.8)
        halo=Circle(.13,color=GOLD,stroke_width=3).move_to(eye).set_z_index(5)
        halo.add_updater(lambda m,dt:m.set_stroke(opacity=.72+.25*np.sin(self.time*2)))
        self.play(FadeOut(pulse),FadeIn(halo),s.light(0),run_time=.3)
        self.at("An organism detects")
        self.play(s.light(1),run_time=.4)
        self.at("called a cue")
        self.play(Indicate(s.blocks[0],color=GOLD,scale_factor=1.04),run_time=.4)
        self.at("It responds")
        halo.clear_updaters()
        path=ArcBetweenPoints(ms[0].get_top()+UP*.15,[2.9,1.45,0],
                              angle=-.5,color=ORANGE,stroke_width=4)
        self.play(FadeOut(halo),FadeOut(shadow),Create(path),run_time=.3)
        self.play(Transform(ms[0],monkey(2.9,.8,.95,"alert"),path_arc=-.8),s.light(2),run_time=1.0)
        self.play(FadeOut(path),run_time=.2)
        self.at("whether it survives")
        self.play(FadeIn(safe_halo()),s.light(3),run_time=.4)
        self.at("leaves offspring")
        self.play(FadeIn(monkey(3.75,.65,.6,"alert")),run_time=.4)
        self.finish()

def iguana(x=0,y=-1.6):
    body=Ellipse(width=1.65,height=.65,color=WHITE,fill_opacity=.13)
    head=Polygon([.65,.1,0],[1.2,.14,0],[1.4,-.05,0],[.7,-.18,0],color=WHITE,fill_opacity=.16)
    tail=VMobject(color=WHITE,stroke_width=3).set_points_smoothly(
        [[-.65,-.1,0],[-1.4,-.15,0],[-2,.2,0],[-2.3,.2,0]])
    legs=VGroup(*[VMobject(color=WHITE,stroke_width=4).set_points_as_corners(
        [[a,0,0],[a+.18,-.46,0],[a+.55,-.46,0]]) for a in (-.6,.5)])
    spines=VGroup(*[Line([a,.25,0],[a-.1,.45,0],color=WHITE,stroke_width=2) for a in np.arange(-.55,.65,.23)])
    eye=Dot([1.08,.08,0],radius=.035,color=WHITE)
    return VGroup(tail,legs,body,head,spines,eye).move_to([x,y,0]).set_z_index(3)


class S03Behaviour(SpokenScene):
    def construct(self):
        w,s,ms=world(self,(0,2),False)
        patch=Ellipse(width=4.1,height=.9,color=GOLD,stroke_width=2,
                      fill_color=GOLD,fill_opacity=.13).move_to([-3.75,-2.15,0])
        shade=Ellipse(width=4.0,height=.9,color=GOLD,stroke_width=1,
                      fill_color=BG,fill_opacity=.6).move_to([1.1,-2.15,0])
        ig=iguana(-3.5,-1.55).scale(1.05)
        self.add(patch,shade,ig)
        self.at("A behavioral response")
        self.play(patch.animate.set_fill(opacity=.25),run_time=1.1)
        self.at("changes what")
        path=Arrow([-3.7,-.65,0],[1.1,-.65,0],color=ORANGE,stroke_width=4,buff=0)
        self.play(Create(path),run_time=1.4)
        self.at("A desert iguana")
        self.play(FadeIn(compact_pill("sun",-3.75,-2.88,GOLD)),
                  FadeIn(compact_pill("shade",1.1,-2.88,GOLD)),run_time=.3)
        self.play(ig.animate.move_to([1.1,-1.55,0]),run_time=1.0)
        self.at("shuttles between")
        self.play(ig.animate.move_to([-3.5,-1.55,0]),run_time=.9)
        self.play(ig.animate.move_to([1.1,-1.55,0]),run_time=.9)
        self.play(FadeIn(label("behavioural",-2.4,1.8,32,ORANGE)),run_time=.3)
        self.at("Other animals time activity")
        self.play(FadeOut(path),run_time=.25)
        skyarc=ArcBetweenPoints([2.4,1.85,0],[6.0,1.85,0],angle=-.55,
                                color=GOLD,stroke_width=2,stroke_opacity=.6)
        sun=Circle(.23,color=GOLD,fill_opacity=.4).move_to([2.6,1.95,0])
        moon=Difference(Circle(.25),Circle(.23).shift(RIGHT*.12+UP*.08),
                        color=GOLD,fill_color=GOLD,fill_opacity=.55,stroke_width=1).move_to([5.8,2.0,0])
        self.play(Create(skyarc),FadeIn(sun),FadeIn(moon),run_time=.35)
        tag=label("diurnal / nocturnal",-2.8,.65,28,GOLD)
        self.play(FadeIn(tag),sun.animate.shift(RIGHT*.3),moon.animate.shift(LEFT*.25),run_time=.4)
        self.at("passing seasons")
        self.play(FadeIn(label("seasonal",.95,.65,28,GOLD)),run_time=.35)
        self.finish()

def seedling(bent=False):
    top=[-1.05,.45,0] if bent else [-2.4,.5,0]
    stem=CubicBezier([-2.4,-2.3,0],[-2.4,-1.0,0],[-2.25,.1,0],top,
                     color=WHITE,stroke_width=6)
    leaves=VGroup(Ellipse(width=1.0,height=.4,color=WHITE,fill_opacity=.12).rotate(-.4).move_to([-2.85,-1.1,0]),
                  Ellipse(width=1.1,height=.43,color=WHITE,fill_opacity=.12).rotate(.45).move_to([-1.95,-.65,0]),
                  Ellipse(width=.65,height=.3,color=WHITE,fill_opacity=.13).rotate(.6).move_to(np.array(top)+LEFT*.1))
    return VGroup(stem,leaves).set_z_index(3)


class S04Physiology(SpokenScene):
    def construct(self):
        w,s,ms=world(self,(0,2),False)
        plant=seedling().shift(LEFT*1.8)
        self.at("A physiological response")
        self.play(Create(plant),run_time=3.8)
        tab=Line([-.95,2.91,0],[.75,2.91,0],color=BLUE,stroke_width=6).set_z_index(11)
        self.add(tab)
        lamp=Circle(.27,color=GOLD,fill_opacity=.5).move_to([-1.6,.85,0])
        beam=Polygon([-1.8,.66,0],[-4.6,-.7,0],[-4.6,.8,0],
                     color=GOLD,stroke_width=0,fill_opacity=.13)
        self.at("A plant shoot")
        self.play(FadeIn(lamp),FadeIn(beam),run_time=.4)
        self.at("bends toward")
        growth=Arrow([-4.25,.7,0],[-2.8,1.0,0],color=BLUE,buff=0,stroke_width=4)
        self.play(Transform(plant,seedling(True).shift(LEFT*1.8)),Create(growth),run_time=.85)
        self.play(FadeIn(label("physiological",-3.5,1.8,32,BLUE)),run_time=.35)
        self.at("Leaf pours narrow")
        pore=VGroup(Ellipse(width=1.25,height=1.85,color=WHITE,fill_opacity=.05),
                    Ellipse(width=.52,height=1.28,color=BLUE,fill_color=SKY,fill_opacity=1)).move_to([-.95,-1.15,0])
        self.play(FadeIn(pore),run_time=.25)
        self.play(pore[1].animate.stretch_to_fit_width(.13),run_time=.55)
        self.play(FadeIn(label("stomata",-.95,.2,28,BLUE)),run_time=.25)
        self.at("damaged leaves")
        leaf=Difference(Ellipse(width=1.35,height=1.8).rotate(-.3),
                        Circle(.26).move_to([.57,.53,0]),color=WHITE,
                        fill_color=WHITE,fill_opacity=.1,stroke_width=2).move_to([1.1,-1.1,0])
        shield=Polygon([.72,-.7,0],[1.47,-.7,0],[1.44,-1.3,0],[1.1,-1.6,0],[.75,-1.3,0],
                       color=BLUE,fill_color=BLUE,fill_opacity=.2,stroke_width=3)
        self.play(FadeIn(leaf),run_time=.3)
        self.at("trigger defenses")
        self.play(FadeIn(shield),FadeIn(label("defences",1.1,.2,28,BLUE)),run_time=.4)
        self.finish()

class S05Signals(SpokenScene):
    def construct(self):
        w,s,ms=world(self,(0,1,2))
        self.at("Sometimes the cue")
        arcs=rings(self,ms[0][5].get_top()+UP*.65,1.0)
        self.at("A signal is information")
        sig=label("signal",-1.3,1.95,34,TEAL)
        self.play(FadeIn(sig),run_time=.4)
        self.at("One organism sends")
        self.play(arcs.animate.shift(RIGHT*2.2),run_time=1.0)
        self.at("changes another's behavior")
        self.play(Transform(ms[2],monkey(-.25,-1.9,1.25,"alert")),FadeOut(arcs),run_time=.5)
        self.at("Wild vervet monkeys")
        self.play(FadeOut(sig),run_time=.3)
        p=predators()
        schem=label("alarm signals · schematic",-3.2,1.2,28,TEAL)
        self.at("three distinct alarm calls")
        self.play(FadeIn(schem),run_time=.35)
        self.at("mainly to leopards")
        mainly=label("mainly to leopards, martial eagles, pythons",0,2.03,28)
        self.add(mainly)
        self.play(FadeIn(p[0][0]),run_time=.2)
        self.play(FadeIn(VGroup(p[0][1],p[0][2])),run_time=.25)
        self.at("marshal eagles")
        self.play(FadeIn(p[1][0]),run_time=.2)
        self.play(FadeIn(VGroup(p[1][1],p[1][2])),run_time=.25)
        self.at("pythons")
        self.play(FadeIn(p[2][0]),run_time=.2)
        self.play(FadeIn(VGroup(p[2][1],p[2][2])),run_time=.2)
        self.finish()


class S06PlaybackSetup(SpokenScene):
    def construct(self):
        w,s,ms=world(self,(0,1,2))
        p=predators(); self.add(p)
        eye=ms[0][5].get_left()+LEFT*.06
        predator_head=p[0][0][3]
        p[0][0].shift(UP*(eye[1]-predator_head.get_y()))
        end=predator_head.get_right()+RIGHT*.06
        sight=DashedLine(eye,end,color=WHITE,dash_length=.09)
        self.at("In the field")
        self.play(Create(sight),run_time=.5)
        self.at("spot the predator")
        cross=VGroup(Line(UL*.14,DR*.14),Line(DL*.14,UR*.14)).set_stroke(PURPLE,5).move_to(sight.get_center())
        self.play(Create(cross),run_time=.45)
        self.at("To test the calls alone")
        self.play(FadeOut(sight),FadeOut(cross),FadeOut(p),run_time=.65)
        sp=speaker()
        self.at("researchers played recordings")
        self.play(FadeIn(sp,shift=UP*.12),run_time=.5)
        sig=motif("eagle",-4.85,-.35,1.7)
        st=label("signal · schematic",-4.5,.3,28,TEAL)
        self.at("from a speaker")
        self.play(Create(sig),FadeIn(st),run_time=.4)
        self.at("no predator nearby")
        self.play(FadeIn(stamp("control: no predator present",0,2.03,PURPLE,30)),run_time=.4)
        self.at("That no predator setup")
        self.play(FadeIn(label("Seyfarth, Cheney & Marler, 1980",1.5,-3.53,28)),run_time=.4)
        self.finish()


class S07PredictSetup(SpokenScene):
    def construct(self):
        w,s,ms,sp,sig,st,ctrl,cite,q,marks=playback(self)
        self.at("Now the speaker plays")
        arcs=rings(self,sp.get_top()+UP*.62,.7)
        self.at("a recorded eagle alarm")
        self.play(arcs.animate.shift(RIGHT*2.0),run_time=.8)
        self.at("into an empty sky")
        self.play(FadeOut(arcs),run_time=.35)
        self.at("No eagle is anywhere")
        self.play(FadeIn(marks),run_time=.4)
        self.at("What do the monkeys do")
        self.play(FadeOut(ctrl),run_time=.25)
        self.play(FadeIn(q),run_time=.45)
        self.finish()


class S08Predict(Scene):
    """Hold the question and habitat, with five one-second countdown ticks."""
    def construct(self):
        self.camera.background_color=BG
        playback(self,question=True)
        c=np.array([5.65,2.0,0])
        base=Circle(.33,color=WHITE,stroke_opacity=.25).move_to(c)
        timer=Arc(radius=.33,start_angle=PI/2,angle=TAU,color=GOLD,stroke_width=5).shift(c)
        self.add(base,timer)
        for remaining in (4,3,2,1):
            target=Arc(radius=.33,start_angle=PI/2,angle=TAU*remaining/5,
                       color=GOLD,stroke_width=5).shift(c)
            self.play(Transform(timer,target),run_time=1,rate_func=linear)
        self.play(FadeOut(timer),run_time=1,rate_func=linear)

class S09Reveal(SpokenScene):
    def construct(self):
        w,s,ms,sp,sig,st,ctrl,cite,q,marks=playback(self,question=True)
        self.at("They look up")
        self.remove(q,marks)
        self.play(Transform(ms,troop("up")),run_time=.3)
        gs=gazes(ms)
        self.play(Create(gs),run_time=.3)
        tag=stamp("eagle alarm → look up",0,2.03,ORANGE,32)
        self.play(FadeIn(tag),run_time=.3)
        self.at("play a leopard alarm")
        self.play(FadeOut(gs),FadeOut(tag),Transform(sig,motif("leopard",-4.85,-.35,1.7)),run_time=.35)
        self.at("they bolt into the trees")
        targets=troop("alert",True)
        paths=VGroup(*[ArcBetweenPoints(m.get_center(),t.get_center(),angle=.4,color=ORANGE,stroke_width=3)
                       for m,t in zip(ms,targets)])
        self.play(Create(paths),run_time=.25)
        self.play(*[Transform(m,t,path_arc=.4) for m,t in zip(ms,targets)],run_time=.8)
        tag=stamp("leopard alarm → climb trees",-.6,2.03,ORANGE,30)
        self.play(FadeOut(paths),FadeIn(tag),run_time=.3)
        self.at("Play a snake alarm")
        # Each playback tests a fresh ground-level response.
        self.play(FadeOut(tag),Transform(ms,troop("down")),run_time=.55)
        self.play(Transform(sig,motif("snake",-4.85,-.35,1.7)),run_time=.25)
        self.at("they look down")
        gs=gazes(ms,DOWN)
        self.play(Create(gs),run_time=.4)
        tag=stamp("snake alarm → look down",-.6,2.03,ORANGE,32)
        self.play(FadeIn(tag),run_time=.35)
        self.at("The sound alone")
        self.play(FadeOut(tag),FadeOut(gs),run_time=.25)
        self.play(FadeIn(stamp("signal alone changes behaviour",0,2.03,TEAL,32)),run_time=.4)
        self.finish()


class S10GuidingIdea(SpokenScene):
    def construct(self):
        w,s,ms=world(self,(),True)
        self.at("A cue triggers a response")
        self.play(s.light(0),run_time=.3)
        self.play(s.light(1),run_time=.3)
        self.play(s.light(2),run_time=.3)
        self.at("selection keeps responses")
        self.play(s.light(3),run_time=.4)
        self.at("raise fitness")
        self.play(FadeIn(label("fitness",4.7,2.03,30,GREEN)),run_time=.4)
        self.at("Looking down during")
        bad=monkey(-2.9,-1.7,1.35,"down"); threat=leopard(-5.2,-1.85,1)
        gaze=gazes(VGroup(bad),DOWN)
        self.play(FadeOut(ms),FadeIn(bad),FadeIn(threat),Create(gaze),run_time=.6)
        self.at("could be deadly")
        self.play(FadeOut(bad),FadeOut(gaze),run_time=.6)
        self.at("Monkeys whose responses")
        good=monkey(-2.9,-1.7,1.35,"alert")
        self.play(FadeIn(good),run_time=.3)
        self.at("match the threat")
        path=ArcBetweenPoints(good.get_top()+UP*.15,[2.9,1.45,0],angle=-.5,color=ORANGE,stroke_width=4)
        self.play(Create(path),run_time=.25)
        self.play(Transform(good,monkey(2.9,.8,.95,"alert"),path_arc=-.65),run_time=.8)
        self.play(FadeOut(path),run_time=.2)
        self.at("survive and leave")
        self.play(FadeIn(safe_halo()),FadeIn(monkey(3.75,.65,.6,"alert")),run_time=.45)
        self.play(FadeIn(stamp("Cue → response → selection\nkeeps what raises fitness.",-1.4,-.35,size=30)),run_time=.4)
        self.finish()

def broad_brackets():
    specs=(("many birds",-3.9,1.25,3.3,1.15),
           ("various mammals",-.1,.35,3.6,1.1),
           ("snake-like shapes",2.5,-2.3,3.15,1.1))
    g=VGroup()
    for name,x,y,width,height in specs:
        box=RoundedRectangle(width=width,height=height,corner_radius=.16,
                             color=ORANGE,stroke_width=2).move_to([x,y,0])
        plate=box.copy().set_stroke(width=0).set_fill(BG,1)
        dashed=DashedVMobject(box,num_dashes=25)
        g.add(VGroup(plate,dashed,label(name,x,y,26,ORANGE)))
    return g


class S11YoungVervet(SpokenScene):
    def construct(self):
        w,s,ms=world(self,(0,1,2),False)
        infant=monkey(-2,-1.9,1.25,"alert")
        self.add(infant)
        self.at("Now watch a young vervet")
        self.play(infant.animate.scale(1.2),run_time=.7)
        youngtag=label("young vervet",-2,-.65,30)
        self.play(FadeIn(youngtag),run_time=.4)
        dove=bird(-5,1.1,WHITE,.8)
        self.at("A harmless bird glides")
        self.play(FadeIn(dove),run_time=.35)
        self.play(dove.animate.shift(RIGHT*3),run_time=1)
        self.at("the infant gives")
        wave=motif("eagle",-.7,.15,1.9)
        self.play(Create(wave),run_time=.4)
        self.at("an eagle alarm anyway")
        alarmtag=label("eagle alarm · schematic",-4.0,.2,28,TEAL)
        self.play(FadeIn(alarmtag),run_time=.4)
        self.at("Infants already make all")
        self.play(FadeOut(wave),FadeOut(dove),FadeOut(alarmtag),run_time=.35)
        self.at("broad groups of animals")
        boxes=broad_brackets()
        self.play(FadeOut(youngtag),run_time=.25)
        self.play(LaggedStart(*[FadeIn(b) for b in boxes],lag_ratio=.15),run_time=.8)
        self.finish()


class S12InnateLearned(SpokenScene):
    def construct(self):
        w,s,ms=world(self,(0,1,2),False)
        m=monkey(-2,-1.9,1.5,"alert"); boxes=broad_brackets()
        self.add(m,boxes)
        self.at("With age and experience")
        self.play(m.animate.scale(1.22).move_to([-.5,-1.95,0]),run_time=1.2)
        self.at("their aim sharpens")
        p=predators()
        p[2].shift(LEFT*2.5)
        drawings=VGroup(*[d[0] for d in p])
        arrows=VGroup(
            Arrow(m[5].get_left()+LEFT*.15,p[0][0].get_right()+RIGHT*.22,
                  color=ORANGE,buff=0,stroke_width=3),
            Arrow(m[5].get_top()+UP*.15,p[1][0].get_bottom()+DOWN*.22,
                  color=ORANGE,buff=0,stroke_width=3),
            Arrow(m.get_right()+RIGHT*.16+DOWN*.25,p[2][0].get_left()+LEFT*.22,
                  color=ORANGE,buff=0,stroke_width=3))
        self.play(FadeOut(boxes),run_time=.25)
        self.play(FadeIn(drawings),Create(arrows),run_time=.55)
        self.at("That pattern fits")
        self.play(Indicate(arrows,color=ORANGE,scale_factor=1.015),run_time=.4)
        self.at("an innate starting point")
        a=stamp("innate starting point",-3.15,2.12,WHITE,30,pad=.16)
        self.play(FadeIn(a),run_time=.35)
        self.at("refined by learning")
        b=stamp("refined by learning",3.15,2.12,ORANGE,30,pad=.16)
        self.play(FadeIn(b),run_time=.35)
        self.at("Adults call mainly")
        self.play(FadeOut(a),FadeOut(b),FadeOut(arrows),run_time=.25)
        self.add(*[VGroup(d[1],d[2]) for d in p])
        self.play(FadeIn(label("mainly to leopards, martial eagles, pythons",0,2.03,28)),run_time=.3)
        self.at("leopards")
        self.play(Indicate(p[0][0],color=RED,scale_factor=1.035),run_time=.4)
        self.at("marshal eagles")
        self.play(Indicate(p[1][0],color=RED,scale_factor=1.035),run_time=.4)
        self.at("pythons")
        self.play(Indicate(p[2][0],color=RED,scale_factor=1.035),run_time=.4)
        self.finish()

class S13Sparrows(SpokenScene):
    def construct(self):
        w,s,ms=world(self,(0,1,2),False)
        # Foreground perch and birds occupy the open sky left of the acacia trunk.
        branch=Line([-5.8,-1.65,0],[2.8,-1.65,0],color=WHITE,stroke_width=4,stroke_opacity=.5)
        adult=bird(-4.4,-.9,WHITE,1.4,True)
        young=bird(.9,-1.05,WHITE,1.1,True).flip(UP)
        self.add(branch,adult,young)
        self.at("White crowned sparrows")
        title=label("white-crowned sparrows",-1.5,1.95,32)
        self.play(FadeIn(title),run_time=.45)
        self.at("Young males learn")
        call=motif("eagle",-4.1,.25,1.8)
        self.play(Create(call),run_time=.5)
        self.at("their local song dialect")
        tag=label("local dialect · schematic",-1.8,1.05,28,TEAL)
        self.play(FadeIn(tag),run_time=.4)
        self.at("from older males")
        echo=motif("eagle",.9,.25,1.4)
        self.play(TransformFromCopy(call,echo),run_time=.6)
        self.at("early in life")
        age=stamp("about first 100 days",-1.9,-2.65,size=28)
        cite=label("Marler & Tamura, 1964",1.6,-3.53,28)
        self.play(FadeIn(age),FadeIn(cite),run_time=.4)
        self.at("In lab tests")
        self.play(FadeOut(call),FadeOut(echo),FadeOut(tag),FadeOut(age),run_time=.3)
        incoming=motif("leopard",-2.3,-.4,1.1)
        other=label("recorded song:\nother sparrow species",-4.0,1.0,28,TEAL)
        boundary=Arc(radius=.85,start_angle=PI/2,angle=PI,color=WHITE,
                     stroke_width=3).shift([-.05,-.4,0])
        self.play(FadeIn(other),Create(incoming),Create(boundary),run_time=.5)
        self.at("did not copy recorded songs")
        # Wavefront contacts the leftmost point of the arc, then rebounds there.
        self.play(incoming.animate.move_to([-1.45,-.4,0]),run_time=.65)
        self.play(incoming.animate.shift(LEFT*.75),run_time=.5)
        self.at("other sparrow species")
        limit=label("suggests an\ninherited limit",-.6,.85,28)
        leader=Line([-.6,.35,0],[-.82,-.05,0],color=WHITE,stroke_width=2)
        self.play(FadeIn(limit),Create(leader),run_time=.4)
        self.at("Experience is not copied")
        self.play(FadeOut(incoming),FadeOut(other),FadeOut(boundary),FadeOut(limit),FadeOut(leader),run_time=.3)
        note=stamp("Experience is not copied into DNA",-1.6,.7,size=28)
        self.play(FadeIn(note),run_time=.4)
        self.at("yet the inherited capacity")
        self.play(FadeOut(note),run_time=.25)
        self.play(FadeIn(stamp("capacity and limits of learning\nare inherited",-1.6,.7,GREEN,30)),run_time=.45)
        self.finish()

class S14Idea(SpokenScene):
    def construct(self):
        w,s,ms=world(self,(0,1,2,3),True,True)
        self.at("So behavior is a trait")
        line=stamp("Behaviour is a trait",-1.8,.1,size=36)
        self.play(FadeIn(line),run_time=.5)
        self.at("shaped by natural selection")
        loop=CubicBezier([5.7,2.78,0],[5.8,2.2,0],[-.3,2.2,0],[-.3,2.78,0],
                         color=GREEN,stroke_width=4)
        tip=Triangle(color=GREEN,fill_opacity=1).scale(.1).move_to([-.3,2.72,0])
        self.play(Create(loop),FadeIn(tip),run_time=.7)
        self.play(FadeIn(label("natural selection",2.55,2.0,30,GREEN)),run_time=.4)
        self.at("Some responses are innate")
        self.play(FadeOut(line),run_time=.3)
        inn=label("innate starting point",-2.2,-.3,30,WHITE)
        self.play(FadeIn(inn),run_time=.4)
        self.at("others sharpen through experience")
        learned=label("refined by experience",-2.2,-1.1,30,ORANGE)
        self.play(FadeIn(learned),run_time=.4)
        self.at("Either way")
        self.play(FadeOut(inn),FadeOut(learned),run_time=.4)
        self.at("selection keeps the responses")
        idea=stamp("Selection keeps responses that help\norganisms survive and reproduce.",-.9,-1.35,GREEN,32)
        self.play(FadeIn(idea),run_time=.5)
        self.finish()


class S15End(EndCard):
    LINE="Behaviour is a trait; selection can favour responses that raise fitness."

    def construct(self):
        world(self,(0,1,2,3),True,True)
        hexm=hex_mascot(1.15).move_to([-4.95,-1.3,0]).set_z_index(8)
        line=stamp("Behaviour is a trait;\nselection can favour responses\nthat raise fitness.",-.05,-1.3,size=35)
        self.play(FadeIn(hexm),FadeIn(line),run_time=.5)
        self.play(Rotate(hexm.arm,angle=-.4,about_point=hexm.arm.get_start()),
                  rate_func=there_and_back,run_time=.7)
        self.wait(2.3)
