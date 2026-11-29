"""Paying for uphill jobs — chapter 2.

COLOR MAP, exactly as CHAPTERS.md / chapter 1:
GOLD #D4A843 input/fuel; RED heat/waste; TEAL #3FB8C0 order/work/D;
GREEN downhill/ATP; ORANGE #F29E4C uphill/building/C; BLUE enzymes/links;
PURPLE #9A72CF inhibitor/halted supply; WHITE neutral apparatus/A/B;
TEXT typography. ATP is a labelled block and beads, never a structure.
All physical apparatus is schematic. The plot uses the specified one-way
solutions and independent simulated observations (never interpolated fits).
The label and affine Plot conventions follow ap-chi-square/scenes.py.
"""
from bp_style import *

ORANGE = "#F29E4C"
PURPLE = "#9A72CF"


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def header(s, color=TEXT):
    return label(s, 0, 3.35, 34, color)


def footer(s, color=TEXT, size=30):
    return label(s, 0, -3.28, size, color)


def schematic():
    return label("schematic", 5.35, -3.63, 22)


def stamp(s, x, y, size=32, color=TEXT):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width+.48, height=t.height+.34,
                         corner_radius=.12, stroke_color=color, stroke_width=2,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


def atp(x=0, y=0, small=False, adp=False):
    """House icon: WHITE A block, three GREEN beads; no connecting bonds."""
    k = .56 if small else 1.
    box = RoundedRectangle(width=.8*k, height=.82*k, corner_radius=.10,
                           color=WHITE, fill_color=WHITE, fill_opacity=.08, stroke_width=2.5)
    a = T("A", 22 if small else 34, WHITE).move_to(box)
    beads = VGroup(*[Circle(.20*k, color=GREEN, fill_color=GREEN,
                           fill_opacity=.85, stroke_width=2).move_to([(.68+i*.49)*k, 0, 0])
                      for i in range(3)])
    if adp:
        for b in beads[:2]:
            b.set_fill(GREEN, .22).set_stroke(GREEN, opacity=.55)
        beads[2].shift(RIGHT*.26*k+DOWN*.5*k)
    return VGroup(box, a, beads).move_to([x,y,0])


def carrier(adp=False):
    return atp(5.5, 3.48, small=True, adp=adp)


def block(x, y, c=ORANGE, w=.57, h=.6):
    return RoundedRectangle(width=w, height=h, corner_radius=.10, color=c,
                            fill_color=c, fill_opacity=.55, stroke_width=3).move_to([x,y,0])


def ramp(start, end, color, base):
    # A solid schematic ramp gives the action visual weight without extra labels.
    ground=Polygon(start,end,[end[0],base,0],[start[0],base,0],
                   stroke_width=0,fill_color=color,fill_opacity=.10).set_z_index(-2)
    return VGroup(ground,Line(start,end,color=color,stroke_width=5))


def wagon(c=ORANGE, heavy=False):
    body = RoundedRectangle(width=1.65, height=.52, corner_radius=.09, color=c,
                            fill_color=BG, fill_opacity=1, stroke_width=3)
    wheels = VGroup(*[Circle(.17, color=WHITE, fill_color=BG, fill_opacity=1,
                            stroke_width=3).move_to([x,-.4,0]) for x in (-.5,.5)])
    load = atp(0,.67,small=True) if heavy else VGroup(block(-.34,.57,w=.51,h=.52),block(.34,.57,w=.51,h=.52))
    return VGroup(body, wheels, load)


class Wagons:
    def __init__(self, t=.12, tied=True):
        self.t = ValueTracker(t)
        self.road = VGroup(ramp([-5.4,-1.65,0],[0,1.75,0],ORANGE,-1.65),
                           ramp([0,1.75,0],[5.4,-1.65,0],GREEN,-1.65))
        self.pulley = Circle(.20,color=BLUE,stroke_width=5).move_to([0,2.12,0])
        self.light,self.heavy = wagon(),wagon(GREEN,True)
        self.light.move_to(self.lp(t)); self.heavy.move_to(self.hp(t))
        self.rope = self.rope_at()
        self.names = VGroup(label("uphill job",-4.3,2.55,30,ORANGE),label("ATP + water",3.6,2.55,30,GREEN))
        self.all = VGroup(self.road,self.pulley,self.rope,self.light,self.heavy,self.names)
        if not tied:
            self.rope.set_opacity(0)

    @staticmethod
    def lp(t):
        return np.array([-5.+4.5*t,-.95+2.84*t,0])

    @staticmethod
    def hp(t):
        return np.array([.5+4.5*t,1.89-2.84*t,0])

    def rope_at(self):
        return VGroup(Line(self.light[0].get_right()+RIGHT*.1,[-.2,2.12,0],color=BLUE,stroke_width=4),
                      Line([.2,2.12,0],self.heavy[0].get_left()+LEFT*.1,color=BLUE,stroke_width=4))

    def animate_link(self):
        self.light.add_updater(lambda m: m.move_to(self.lp(self.t.get_value())))
        self.heavy.add_updater(lambda m: m.move_to(self.hp(self.t.get_value())))
        self.rope.add_updater(lambda m: m.become(self.rope_at()))

    def stop(self):
        for m in (self.light,self.heavy,self.rope): m.clear_updaters()


def heat(x,y):
    g=VGroup()
    for i,dx in enumerate((-.4,0,.4)):
        w=VMobject(color=RED,stroke_width=4).set_points_as_corners(
            [[x+dx,y,0],[x+dx+.12,y+.23,0],[x+dx-.08,y+.46,0],[x+dx,y+.7,0]])
        w.base=w.copy(); w.phase=i/3
        def drift(m,dt):
            m.phase=(m.phase+.3*dt)%1
            m.become(m.base.copy().shift(UP*.38*m.phase)).set_opacity(.95-.6*m.phase)
        w.add_updater(drift);g.add(w)
    return g


def track():
    g=VGroup()
    for i,x in enumerate((-4.5,-1.5,1.5,4.5)):
        r=RoundedRectangle(width=2.45,height=2.7,corner_radius=.13,color=ORANGE,
                           fill_color=ORANGE,fill_opacity=.12,stroke_width=3).move_to([x,-.5,0])
        steps=VGroup(*[block(x-.65+j*.65,-1.15+j*.65,w=.42,h=.42) for j in range(3)])
        g.add(VGroup(r,steps,atp(x,1.6,small=True)))
        if i<3:g.add(Arrow([x+1.25,-.5,0],[x+1.75,-.5,0],color=BLUE,buff=0,stroke_width=4))
    return g


class Plot:
    """Reference film's affine plot helper, native-size labels."""
    def __init__(self, box, xr, yr, xticks=(), yticks=()):
        self.x0,self.x1,self.y0,self.y1=box; self.xr,self.yr=xr,yr
        self.parts=VGroup(Line(self.pt(xr[0],yr[0]),self.pt(xr[1],yr[0]),color=TEXT,stroke_width=2),
                          Line(self.pt(xr[0],yr[0]),self.pt(xr[0],yr[1]),color=TEXT,stroke_width=2))
        for v,s in xticks:
            p=self.pt(v,yr[0]);self.parts.add(Line(p,p+DOWN*.10,color=TEXT),T(s,24).next_to(p,DOWN,buff=.12))
        for v,s in yticks:
            p=self.pt(xr[0],v);self.parts.add(Line(p,p+LEFT*.10,color=TEXT),T(s,24).next_to(p,LEFT,buff=.12))

    def pt(self,x,y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0),0.])


TIMES=np.array([0,5,10,20])
OBS=np.array([[9.7,10.3,9.9,10.0],[12.9,12.3,12.7,12.6],
              [8.2,58.4,110.5,209.5],[20.6,1.63,.13,0.]])
POOL_COLORS=(WHITE,WHITE,ORANGE,TEAL)
POOL_X=(-4.8,-1.6,1.6,4.8)


def model(t):
    return (10.,12.5,8.33+10*t,20*np.exp(-.5*t))


END20=("10.0","12.6","209.5","0.00")   # lesson table, 20 min row


def end_names():
    return VGroup(*[label(f"{'ABCD'[i]}: {END20[i]}",x,2.89,28,c) for i,(x,c) in enumerate(zip(POOL_X,POOL_COLORS))])


def valve(x,y):
    ring=Circle(.18,color=BLUE,fill_color=BG,fill_opacity=1,stroke_width=3).move_to([x,y,0])
    spokes=VGroup(Line([x-.14,y,0],[x+.14,y,0],color=BLUE,stroke_width=3),
                   Line([x,y-.14,0],[x,y+.14,0],color=BLUE,stroke_width=3))
    return VGroup(ring,spokes)


def clamp(x=3.2,y=1.75):
    g=VGroup(Line([x-.24,y+.28,0],[x-.24,y-.28,0],color=PURPLE,stroke_width=8),
             Line([x+.24,y+.28,0],[x+.24,y-.28,0],color=PURPLE,stroke_width=8),
             Line([x-.24,y,0],[x+.24,y,0],color=PURPLE,stroke_width=8))
    return g


class Tanks:
    def __init__(self, values=(9.7,12.9,8.2,20.6), blocked=False):
        self.frames,self.fills,self.names,self.valves=VGroup(),VGroup(),VGroup(),VGroup()
        self.maxima=(16,20,220,24)
        for i,(x,v,c) in enumerate(zip(POOL_X,values,POOL_COLORS)):
            # Open-topped tanks: a VMobject avoids implying a sealed vessel.
            wall=VMobject(color=WHITE,stroke_width=2.5).set_points_as_corners(
                [[x-.72,2.54,0],[x-.72,1.02,0],[x+.72,1.02,0],[x+.72,2.54,0]])
            self.frames.add(wall)
            self.fills.add(self.fill(i,v))
            self.names.add(label(f"{'ABCD'[i]}: {v:g}",x,2.89,28,c))
            if i<3:
                xp=x+1.6
                pipe=Line([x+.75,1.75,0],[x+2.45,1.75,0],color=BLUE,stroke_width=4)
                self.frames.add(pipe); self.valves.add(valve(xp,1.75))
        self.inlet=Arrow([-6.2,2.38,0],[-5.58,2.38,0],color=WHITE,stroke_width=4,buff=0)
        self.outlet=Arrow([5.56,1.35,0],[6.24,1.35,0],color=TEAL,stroke_width=4,buff=0)
        self.block=clamp()
        self.all=VGroup(self.frames,self.fills,self.names,self.valves,self.inlet,self.outlet)
        if blocked:self.all.add(self.block)

    def fill(self,i,v):
        h=max(.012,1.42*min(v/self.maxima[i],1.))
        return Rectangle(width=1.30,height=h,stroke_width=0,fill_color=POOL_COLORS[i],fill_opacity=.55).move_to([POOL_X[i],1.06+h/2,0])

    def flowing(self):
        for i,v in enumerate(self.valves):
            if i==2 and self.block in self.all.submobjects:continue
            v[1].add_updater(lambda m,dt: m.rotate(.7*dt))


class PathFrame:
    def __init__(self, blocked=True):
        self.tanks=Tanks(blocked=blocked)
        self.p=Plot((-5.45,5.6,-2.35,.22),(0,20),(0,220),
                    xticks=[(0,"0"),(5,"5"),(10,"10"),(20,"20")],yticks=[(110,"110"),(220,"220")])
        self.axes=VGroup(self.p.parts,label("concentration (relative units)",-6.55,-1.,24).rotate(PI/2),
                         label("time (min)",5.35,-3.12,24))
        self.top=label("simulated · inflow: 10 units/min",-1.,3.48,28)
        self.legend=VGroup()
        for i,(x,c) in enumerate(zip((-4.5,-2.5),POOL_COLORS[:2])):
            line=(DashedLine if i==1 else Line)([x-.55,.61,0],[x-.10,.61,0],color=c,stroke_width=3)
            self.legend.add(VGroup(line,label('ABCD'[i],x+.2,.61,24,c)))
        self.startdots=VGroup(*[Dot(self.p.pt(0,v),radius=.055,color=c) for v,c in zip(OBS[:,0],POOL_COLORS)])
        self.question=stamp("Predict: what happens to C, D and B?",0,-3.27,32)
        self.blocktag=label("C → D blocked at 0 min",3.2,.61,24,PURPLE)
        self.all=VGroup(self.tanks.all,self.axes,self.top,self.legend,self.startdots,self.question,carrier())
        if blocked:self.all.add(self.blocktag)

    def curve(self,i,t):
        ts=np.linspace(0,max(t,.0001),max(2,int(t*8)+2))
        line=VMobject(color=POOL_COLORS[i],stroke_width=3).set_points_as_corners([self.p.pt(v,model(v)[i]) for v in ts])
        return DashedVMobject(line,num_dashes=max(1,int(t*5))) if i==1 else line


def rotor(x,y,variant=0):
    r=(.48,.54,.46)[variant]
    outer=Circle(r,color=BLUE,stroke_width=5).move_to([x,y,0])
    spoke=VGroup(*[Line([x,y,0],[x+r*.85*np.cos(a),y+r*.85*np.sin(a),0],color=BLUE,stroke_width=5)
                    for a in np.linspace(0,TAU,(3,4,5)[variant],endpoint=False)])
    hub=Dot([x,y,0],radius=.12,color=BLUE)
    return VGroup(outer,spoke,hub)


def domains(with_carriers=True, spin=True):
    drawings,names,rotors=VGroup(),VGroup(),VGroup()
    for i,x in enumerate((-4.35,0,4.35)):
        membrane=VGroup(*[Line([x-1.75,y,0],[x+1.75,y,0],color=WHITE,stroke_width=5) for y in (-.48,-.73)])
        motor=rotor(x,0,i)
        shaft=Line([x,.15,0],[x,-1.,0],color=BLUE,stroke_width=9)
        stator=RoundedRectangle(width=.44,height=.75,corner_radius=.09,color=BLUE,
                                fill_color=BLUE,fill_opacity=.4).move_to([x,-.6,0])
        drawings.add(VGroup(membrane,shaft,stator,motor))
        rotors.add(motor)
        names.add(label(("Bacterium","Archaeon","Mitochondrion\n(Eukarya)")[i],x,2.16,30))
        if spin:motor[1].add_updater(lambda m,dt: m.rotate(.65*dt))
        if with_carriers:
            # Substrates and product are on the SAME side of the membrane.
            drawings[-1].add(atp(x+.9,1.15,small=True),atp(x-.9,1.15,small=True,adp=True),
                             Arrow([x-.55,.68,0],[x+.6,.68,0],color=GREEN,buff=0,stroke_width=3))
    return drawings,names,rotors


class S00Title(TitleCard):
    LESSON="Energy, Order and Coupled Reactions"
    TITLE="Paying for uphill jobs"
    def construct(self):
        w=Wagons(t=.22)
        # The title sits in a clean top band over the carried work bay.
        self.add(w.road,w.light,w.heavy,carrier(),schematic())
        title=T(self.TITLE,48,font=TITLE_FONT).move_to([0,2.65,0])
        lesson=label(self.LESSON,0,3.38,24)
        rule=Line([-1.2,2.15,0],[1.2,2.15,0],color=GOLD,stroke_width=4)
        self.play(FadeIn(title),FadeIn(lesson),Create(rule),run_time=.4)
        self.play(w.light.animate.shift(UP*.035),w.heavy.animate.shift(DOWN*.035),rate_func=there_and_back,run_time=1.6)


class S01Question(SpokenScene):
    def construct(self):
        road=ramp([-5.5,-2.1,0],[4.7,1.7,0],ORANGE,-2.1)
        pair=VGroup(block(-.5,0,w=.9,h=.9),block(.5,0,w=.9,h=.9)).rotate(np.arctan(3.8/10.2)).move_to([-4.45,-1.23,0])
        target=VGroup(block(0,0,w=1.8,h=.9),Line([0,-.42,0],[0,.42,0],color=ORANGE,stroke_width=2)).move_to([4.35,2.18,0]).set_opacity(.45)
        self.add(road,pair,target,schematic(),carrier())
        self.at("Joining")
        self.play(pair.animate.shift(RIGHT*2.8+UP*1.04),run_time=1.8)
        self.at("is uphill")
        self.play(pair.animate.shift(LEFT*2.8+DOWN*1.04),run_time=1.2)
        self.at("Your cells")
        self.play(pair.animate.shift(RIGHT*1.6+UP*.60),run_time=1.1)
        self.play(pair.animate.shift(LEFT*1.6+DOWN*.60),run_time=.7)
        self.at("Where does the push")
        self.play(FadeIn(stamp("Where does the push come from?",0,-3.1,40)),run_time=.45)
        self.finish()


class S02Metabolism(SpokenScene):
    def construct(self):
        old=ramp([-5.5,-2.1,0],[4.7,1.7,0],ORANGE,-2.1)
        ramps=VGroup(ramp([-5.5,1.55,0],[-.7,-1.9,0],GREEN,-1.9),
                     ramp([.7,-1.9,0],[5.5,1.55,0],ORANGE,-1.9))
        fuel=block(-4.7,1.5,GOLD,w=1.3,h=1.1)
        self.add(old,schematic(),carrier())
        self.at("Metabolism splits")
        self.play(ReplacementTransform(old,ramps),FadeIn(fuel),run_time=.9)
        self.at("Catabolism")
        self.play(FadeIn(label("catabolism: downhill",-3.4,2.5,30,GREEN)),run_time=.4)
        self.at("breaks fuel down")
        pieces=VGroup(*[block(-4.9+i*.5,1.45,GOLD,w=.4,h=.5) for i in range(3)])
        self.play(ReplacementTransform(fuel,pieces),run_time=.4)
        self.play(pieces.animate.shift(RIGHT*2.9+DOWN*2.1),run_time=1.7)
        self.at("Anabolism")
        build=VGroup(block(4.4,2.0,TEAL,w=.85,h=.85),block(5.35,2.0,TEAL,w=.85,h=.85))
        small=VGroup(block(1.05,-1.3,w=.85,h=.85),block(2.,-1.3,w=.85,h=.85))
        self.play(FadeIn(small),run_time=.3)
        self.play(small.animate.move_to([4.875,2.0,0]),run_time=1)
        self.at("building molecules")
        self.play(ReplacementTransform(small,build),FadeIn(label("anabolism: uphill",3.25,-2.6,30,ORANGE)),
                  FadeIn(label("build",4.9,2.95,30,TEAL)),run_time=.6)
        self.at("Cells also")
        pump=VGroup(Rectangle(width=.42,height=1.15,color=WHITE),block(0,0,BLUE,w=.7,h=.5),
                    Arrow([-.85,0,0],[.85,0,0],color=TEAL,buff=0,stroke_width=4)).move_to([0,.65,0])
        self.play(FadeIn(pump),run_time=.45)
        self.at("pumping ions")
        self.play(FadeIn(label("pump",0,1.75,30,TEAL)),Indicate(pump,color=TEAL,scale_factor=1.04),run_time=.6)
        self.at("driving movement")
        moving=VGroup(block(.1,-1.,TEAL,w=.8,h=.45),Arrow([.6,-1,0],[1.35,-1,0],color=TEAL,buff=0))
        self.play(FadeIn(moving),FadeIn(label("move",.3,-1.6,30,TEAL)),run_time=.45)
        self.finish()


class S03AtpShelf(SpokenScene):
    def construct(self):
        icon=atp(-3.6,.9)
        shelf=VGroup(Line([1.,1.9,0],[3.8,1.9,0],color=WHITE,stroke_width=5),
                     Line([1.,1.9,0],[1.,-.9,0],color=WHITE,stroke_width=3),
                     Line([1.,-.9,0],[5.9,-.9,0],color=WHITE,stroke_width=5))
        ball=Circle(.31,color=GREEN,fill_color=GREEN,fill_opacity=.9).move_to([3.35,2.24,0])
        self.add(icon,shelf,ball,schematic())
        self.at("main carrier")
        name=label("ATP",-3.6,2.35,34,GREEN)
        self.play(FadeIn(name),run_time=.45)
        self.at("three phosphates")
        self.play(Indicate(icon[2],color=GREEN,scale_factor=1.08),run_time=.65)
        self.at("Reacting with water")
        water=chip("water",WHITE,size=28).move_to([-5.1,-.65,0])
        self.play(FadeIn(water),run_time=.3)
        self.play(water.animate.move_to([-3.6,-.15,0]),run_time=.45)
        self.at("leaves")
        self.play(Transform(icon,atp(-3.6,.9,adp=True)),FadeOut(water),
                  Transform(name,label("ADP + phosphate",-3.6,2.35,30,GREEN)),run_time=.7)
        self.at("Breaking any bond")
        cost=label("breaking takes energy",-3.6,-1.55,28,ORANGE)
        self.play(FadeIn(cost),ball.animate.shift(RIGHT*.6),run_time=.75)
        self.at("Energy leaves")
        self.play(FadeOut(cost),run_time=.3)
        self.at("products are more stable")
        self.play(ball.animate.move_to([4.5,-.55,0]),rate_func=rate_functions.ease_in_quad,run_time=1.1)
        self.play(FadeIn(label("products: lower, more stable",3.5,-1.7,28,GREEN)),run_time=.4)
        self.at("like a ball")
        self.play(FadeIn(footer("ATP is a molecule, not energy",size=30)),FadeIn(carrier()),run_time=.6)
        self.finish()


class S04WagonsTied(SpokenScene):
    def construct(self):
        w=Wagons();self.add(w.road,w.pulley,w.light,w.heavy,carrier(),schematic())
        self.at("To pay for")
        self.play(FadeIn(w.names[0]),run_time=.45)
        self.at("a cell couples")
        self.play(Create(w.rope),run_time=.7)
        self.at("Picture a light wagon")
        self.play(Indicate(w.light,color=ORANGE,scale_factor=1.03),run_time=.55)
        self.at("a heavier wagon")
        self.play(FadeIn(w.names[1]),run_time=.4)
        self.at("Both move together")
        w.animate_link();self.play(w.t.animate.set_value(.72),run_time=1.65,rate_func=smooth);w.stop()
        self.play(w.light[2][0].animate.shift(RIGHT*.085),w.light[2][1].animate.shift(LEFT*.085),run_time=.3)
        self.at("That rope is")
        self.play(FadeIn(label("one enzyme / shared intermediate",0,3.28,28,BLUE)),run_time=.5)
        bars=VGroup()
        for x,v,s,c in [(-4.2,2,"+2 bars uphill",ORANGE),(0,6,"−6 bars ATP drop",GREEN),(4.2,4,"−4 bars downhill",GREEN)]:
            bars.add(Rectangle(width=.42,height=v*.15,fill_color=c,fill_opacity=.7,stroke_color=c).move_to([x,-2.35,0]),
                     label(s,x,-3.12,28,c))
        self.at("shared intermediate")
        self.play(FadeIn(bars),run_time=.55)
        self.finish()


class S05WagonsUntied(SpokenScene):
    def construct(self):
        # Reset the same schematic apparatus for the uncoupled counterfactual.
        w=Wagons();self.add(w.all,carrier(),schematic())
        self.at("Now cut the rope")
        self.play(w.rope[0].animate.shift(LEFT*.08),w.rope[1].animate.shift(RIGHT*.08),run_time=.25)
        self.play(FadeOut(w.rope),FadeIn(label("separate, unconnected enzymes",0,-2.2,28,BLUE)),run_time=.4)
        self.at("heavy wagon still drops")
        self.play(w.heavy.animate.move_to(w.hp(.88)),run_time=1.2)
        self.at("releasing heat")
        self.play(FadeIn(heat(5.25,.35)),run_time=.4)
        self.at("light wagon never moves")
        self.play(Indicate(w.light,color=ORANGE,scale_factor=1.025),run_time=.65)
        self.at("Without a physical link")
        self.play(FadeIn(footer("no physical link → lost as heat",RED,30)),run_time=.6)
        self.finish()


class S06GuidingIdea(SpokenScene):
    def construct(self):
        w=Wagons();w.heavy.move_to(w.hp(.88))
        # Open on s05's final frame (rope cut, heavy wagon down, heat), then cross-fade.
        old=VGroup(w.road,w.pulley,w.light,w.heavy,w.names,heat(5.25,.35),
                   label("separate, unconnected enzymes",0,-2.2,28,BLUE),footer("no physical link → lost as heat",RED,30))
        self.add(old,carrier(),schematic())
        tr=track()
        self.at("Here is the rule")
        self.play(FadeOut(old),run_time=.5)
        self.play(FadeIn(tr),run_time=.7)
        self.at("Cells pay for uphill steps")
        self.play(FadeIn(header("Cellular work",TEAL)),run_time=.5)
        self.at("by linking them")
        self.play(LaggedStart(*[Indicate(m,color=BLUE,scale_factor=1.035) for m in tr],lag_ratio=.12),run_time=1)
        self.at("one small step at a time")
        self.play(FadeIn(footer("Link uphill steps to downhill drops,\nstep by step.",size=32)),run_time=.5)
        self.finish()


class S07Pathways(SpokenScene):
    def construct(self):
        tr=track();fuel=block(0,.4,GOLD,w=1.6,h=1.3)
        self.add(tr,carrier(),schematic())
        self.at("Burning fuel")
        self.play(ReplacementTransform(tr,fuel),run_time=.6)
        self.at("one giant flash")
        burst=VGroup(*[Line([0,.4,0],[2.2*np.cos(a),.4+2.2*np.sin(a),0],color=RED,stroke_width=6) for a in np.linspace(0,TAU,12,endpoint=False)])
        self.play(ReplacementTransform(fuel,burst),run_time=.5)
        self.at("as heat")
        tag=footer("one flash → mostly heat",RED,30)
        cross=Cross(burst,stroke_color=RED,stroke_width=5)
        self.play(FadeIn(tag),Create(cross),run_time=.5)
        self.at("Instead")
        tanks=Tanks()
        for part in (tanks.frames,tanks.fills,tanks.inlet,tanks.outlet):
            part.stretch(2.3,1,about_point=[0,2.54,0])
        tanks.valves.shift(UP*((1.75-2.54)*2.3+2.54-1.75))
        tanks.flowing()
        tanks.names.become(VGroup(*[label('ABCD'[i],x,2.89,28,c) for i,(x,c) in enumerate(zip(POOL_X,POOL_COLORS))]))
        self.play(FadeOut(burst),FadeOut(cross),FadeOut(tag),FadeIn(tanks.all),run_time=.75)
        self.at("enzyme")
        self.play(FadeIn(header("Small enzyme-guided steps",BLUE)),run_time=.5)
        self.at("Each product usually feeds")
        stream=VGroup(*[Dot(radius=.07,color=WHITE).move_to([x,.723,0]) for x in (-3.2,0,3.2)])
        self.play(FadeIn(stream),run_time=.25)
        self.play(stream.animate.shift(RIGHT*.65),run_time=.7)
        self.play(FadeOut(stream),run_time=.25)
        self.at("draining a product")
        spout=VMobject(color=TEAL,stroke_width=5).set_points_as_corners([[6.24,-.197,0],[6.24,-1.65,0],[3.4,-1.65,0]])
        work=chip("cellular work",TEAL,size=32).move_to([1.8,-1.65,0])
        self.play(Create(spout),FadeIn(work),FadeIn(footer("draining a product keeps steps running",size=28)),run_time=.65)
        self.finish()


class S08BlockQuestion(SpokenScene):
    def construct(self):
        f=PathFrame(blocked=False)
        self.add(f.tanks.all,f.top,carrier(),schematic())
        self.at("Watch this simulated")
        self.play(FadeIn(f.axes),FadeIn(f.legend),FadeIn(f.startdots),run_time=.75)
        self.at("Inflow stays steady")
        self.play(Indicate(f.tanks.inlet,color=WHITE,scale_factor=1.1),run_time=.6)
        self.at("while the cell uses")
        self.play(Indicate(f.tanks.outlet,color=TEAL,scale_factor=1.1),run_time=.6)
        self.at("inhibitor blocks")
        self.play(FadeIn(f.tanks.block),FadeIn(f.blocktag),run_time=.55)
        self.at("What happens")
        self.play(FadeIn(f.question),run_time=.5)
        self.finish()


class S09Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        f=PathFrame();self.add(f.all,schematic())
        # The question frame holds still; only a 5 s countdown ring sweeps (top right, clear of tank D).
        left=ValueTracker(1.)
        ring=Circle(.26,color=TEXT,stroke_width=3,stroke_opacity=.25).move_to([6.55,2.75,0])
        sweep=always_redraw(lambda:Arc(radius=.26,start_angle=PI/2,angle=max(.001,TAU*left.get_value()),
                                       color=TEXT,stroke_width=4).move_arc_center_to([6.55,2.75,0]))
        self.add(ring,sweep)
        self.play(left.animate.set_value(0),run_time=5,rate_func=linear)


class S10BlockReveal(SpokenScene):
    def construct(self):
        f=PathFrame();self.add(f.all,schematic())
        time=ValueTracker(0.)
        curves=VGroup(*[f.curve(i,0) for i in range(4)])
        for i,line in enumerate(curves):line.add_updater(lambda m,i=i:m.become(f.curve(i,time.get_value())))
        dots=VGroup()
        for i,c in enumerate(POOL_COLORS):
            for t,v in zip(TIMES,OBS[i]):
                d=Dot(f.p.pt(t,v),radius=.055,color=c)
                d.add_updater(lambda m,t=t:m.set_opacity(1 if time.get_value()>=t else 0))
                dots.add(d)
        for i,fill in enumerate(f.tanks.fills):
            fill.add_updater(lambda m,i=i:m.become(f.tanks.fill(i,model(time.get_value())[i])))
        scrub=Line(f.p.pt(0,0),f.p.pt(0,220),color=TEXT,stroke_width=1.5,stroke_opacity=.4)
        scrub.add_updater(lambda m:m.put_start_and_end_on(f.p.pt(time.get_value(),0),f.p.pt(time.get_value(),220)))
        self.at("C climbs steadily")
        plain_names=VGroup(*[label('ABCD'[i],x,2.89,28,c) for i,(x,c) in enumerate(zip(POOL_X,POOL_COLORS))])
        self.play(FadeOut(f.question),FadeOut(f.startdots),FadeOut(f.top),Transform(f.tanks.names,plain_names),run_time=.3)
        tag=label("computed model · simulated dots (up to 3% noise)",-.6,3.48,26)
        self.add(curves,dots,scrub)
        self.play(FadeIn(tag),time.animate.set_value(10),run_time=3.,rate_func=linear)
        self.at("D drains toward zero")
        self.play(time.animate.set_value(20),run_time=2.65,rate_func=linear)
        for m in [*curves,*dots,*f.tanks.fills,scrub]:m.clear_updaters()
        names=end_names()
        self.at("In this one")
        steady=footer("A and B stay steady",size=30)
        self.play(Transform(f.tanks.names,names),FadeIn(steady),run_time=.55)
        self.at("stay steady")
        self.play(Indicate(f.tanks.names[0],color=WHITE,scale_factor=1.03),
                  Indicate(f.tanks.names[1],color=WHITE,scale_factor=1.03),run_time=.6)
        self.at("In real cells")
        back=Arrow([1.1,2.4,0],[-.95,2.4,0],path_arc=.5,color=BLUE,buff=0,stroke_width=3)
        caveat=footer("reversible steps can back up",size=28)
        self.play(FadeOut(steady),FadeOut(scrub),run_time=.25)
        self.play(Create(back),FadeIn(caveat),run_time=.65)
        self.finish()


class S11FlowStops(SpokenScene):
    def construct(self):
        old=Tanks(values=tuple(float(v) for v in END20),blocked=True);old.names.become(end_names())
        pool=carrier();self.add(old.all,pool,schematic())
        a,d=atp(-2.9,1.25),atp(2.9,1.25,adp=True)
        an,dn=label("ATP",-2.9,2.2,32,GREEN),label("ADP + phosphate",2.9,2.2,30,GREEN)
        spend=Arrow([-1.4,.3,0],[1.4,.3,0],color=GREEN,buff=0,stroke_width=4)
        rebuild=Arrow([1.4,2.7,0],[-1.4,2.7,0],color=BLUE,buff=0,stroke_width=4)
        pump=VGroup(*[block(x,-1.55,BLUE,w=.65,h=.9) for x in (-3.7,-1.8,.1)])
        membrane=VGroup(*[Line([-5.3,y,0],[2.6,y,0],color=WHITE,stroke_width=4) for y in (-1.4,-1.7)])
        gauge=RoundedRectangle(width=.65,height=1.85,corner_radius=.06,color=TEAL).move_to([5.,-1.5,0])
        meter=Rectangle(width=.49,height=1.68,fill_color=TEAL,fill_opacity=.7,stroke_width=0).move_to([5.,-1.5,0])
        ions=VGroup(*[Dot([x,y,0],radius=.085,color=TEAL) for x,y in [(-4.7,-.7),(-3.3,-.7),(-2.6,-.7),(-1.,-.7),(.4,-.7),(1.5,-.7),(-4.7,-2.35),(.8,-2.35)]])
        self.at("Cells keep only")
        self.play(FadeOut(old.all),run_time=.3)
        self.play(FadeIn(a),FadeIn(d),FadeIn(an),FadeIn(dn),run_time=.5)
        self.at("spending and rebuilding")
        self.play(GrowArrow(spend),GrowArrow(rebuild),run_time=.65)
        self.play(Transform(a,atp(-2.9,1.25,adp=True)),run_time=.4)
        self.play(Transform(a,atp(-2.9,1.25)),run_time=.4)
        self.play(FadeIn(membrane),FadeIn(pump),FadeIn(ions),FadeIn(gauge),FadeIn(meter),
                  FadeIn(label("ion gradient",4.95,-2.78,28,TEAL)),run_time=.6)
        self.at("poison halts")
        halt=clamp(0,2.7)
        self.play(FadeIn(halt),rebuild.animate.set_color(PURPLE),FadeIn(label("ATP making halted",0,3.35,30,PURPLE)),run_time=.6)
        self.at("stored fuel cannot")
        self.play(FadeIn(chip("fuel remaining",GOLD,size=28).move_to([-4.5,3.2,0])),run_time=.6)
        self.at("Ion pumps stop")
        self.play(pump.animate.set_fill(BLUE,.1),spend.animate.set_opacity(.15),a.animate.set_opacity(.2),
                  Transform(pool,carrier(adp=True)),run_time=.55)
        self.at("gradients run down")
        empty=Rectangle(width=.49,height=.02,fill_color=TEAL,fill_opacity=.7,stroke_width=0).move_to([5,-2.33,0])
        self.play(Transform(meter,empty),ions[0].animate.shift(DOWN*1.65),ions[2].animate.shift(DOWN*1.65),
                  ions[4].animate.shift(DOWN*1.65),run_time=.9)
        self.at("order collapses")
        self.play(FadeIn(footer("no ATP flow → order collapses",TEAL,32)),run_time=.45)
        self.finish()


class S12Domains(SpokenScene):
    def construct(self):
        drawings,names,motors=domains()
        self.add(drawings,schematic())
        self.at("Zoom out")
        self.play(FadeIn(names),run_time=.65)
        self.at("Core pathways")
        band=label("glycolysis & oxidative phosphorylation",0,3.5,28)
        self.play(FadeIn(band),run_time=.55)
        self.at("conserved across them all")
        detail=label("conserved · details vary",0,3.0,28)
        self.play(FadeIn(detail),run_time=.55)
        self.at("Members of one rotary")
        # Rebuild ATP above each rotary head; this is synthesis, not transport.
        self.play(*[drawing[4].animate.set_opacity(0) for drawing in drawings],
                  *[drawing[5].animate.move_to([x,1.15,0]) for drawing,x in zip(drawings,(-4.35,0,4.35))],run_time=.6)
        self.play(*[Transform(drawing[5],atp(x+.9,1.15,small=True)) for drawing,x in zip(drawings,(-4.35,0,4.35))],run_time=.7)
        # Hand the product to the fixed output and replenish the small ADP pool.
        for drawing,x in zip(drawings,(-4.35,0,4.35)):
            drawing[4].become(atp(x+.9,1.15,small=True))
            drawing[5].become(atp(x-.9,1.15,small=True,adp=True))
        self.play(*[FadeIn(drawing[5]) for drawing in drawings],run_time=.35)
        self.at("enzyme family turn")
        self.play(FadeIn(label("ATP synthase family",0,-2.6,30,BLUE)),run_time=.55)
        self.at("a mitochondrion")
        self.play(FadeIn(label("eukaryotes also carry a relative\nin vacuole membranes",0,-3.35,24)),run_time=.55)
        self.finish()


class S13Ancestry(SpokenScene):
    def construct(self):
        drawings,names,motors=domains(with_carriers=False)
        self.add(drawings,names,schematic())
        self.at("Matching")
        heading=header("Shared machinery",BLUE)
        self.play(FadeIn(heading),run_time=.55)
        self.at("one shared ancestor")
        root=DashedVMobject(RoundedRectangle(width=4.5,height=.75,corner_radius=.1,color=BLUE).move_to([0,-2.12,0]),num_dashes=30)
        branches=VGroup(*[Line([0,-1.78,0],[x,-.95,0],color=BLUE,stroke_width=4) for x in (-4.35,0,4.35)])
        self.play(Create(root),LaggedStart(*[Create(b) for b in branches],lag_ratio=.13),run_time=.9)
        self.at("not three separate inventions")
        self.play(FadeIn(label("inferred family ancestor",0,-2.12,26,BLUE)),run_time=.5)
        self.at("Biologists infer")
        self.play(FadeIn(label("LUCA: last universal common ancestor",0,-3.05,28)),run_time=.6)
        self.at("early membrane details")
        self.play(FadeOut(heading),run_time=.2)
        self.play(FadeIn(label("early membrane bioenergetics remain uncertain",0,3.35,26)),run_time=.4)
        self.finish()


class S14Idea(SpokenScene):
    def construct(self):
        # Three drawings, each occupying a tall column, carry the earlier apparatus.
        panels=VGroup(*[RoundedRectangle(width=3.9,height=4.7,corner_radius=.16,color=WHITE,
                           stroke_width=1.5,stroke_opacity=.35).move_to([x,.15,0]) for x in (-4.3,0,4.3)])
        w=Wagons(t=.3)
        w.heavy.remove(w.heavy[2])
        wag=VGroup(w.road,w.pulley,w.rope,w.light,w.heavy).scale(.32).stretch(2.1,1).move_to([-4.3,.1,0])
        # Scaled cartoons contain a native 22-pt A overlay, not shrunken lettering.
        tiny_atp=atp(-4.3,1.65,small=True)
        mini=VGroup()
        for i,x in enumerate((-1.23,-.41,.41,1.23)):
            wall=VMobject(color=WHITE,stroke_width=2).set_points_as_corners([[x-.28,.75,0],[x-.28,-.8,0],[x+.28,-.8,0],[x+.28,.75,0]])
            liquid=Rectangle(width=.46,height=.6,stroke_width=0,fill_color=POOL_COLORS[i],fill_opacity=.6).move_to([x,-.45,0])
            mini.add(wall,liquid,label('ABCD'[i],x,1.2,22,POOL_COLORS[i]))
            if i<3:mini.add(Arrow([x+.29,-.1,0],[x+.53,-.1,0],color=BLUE,buff=0,stroke_width=3,max_tip_length_to_length_ratio=.3))
        work=Arrow([1.23,-.9,0],[1.23,-1.6,0],color=TEAL,buff=0,stroke_width=4);mini.add(work)
        tree=VGroup(*[Line([4.3,-1.55,0],[x,-.3,0],color=BLUE,stroke_width=3) for x in (3.1,4.3,5.5)])
        rs=VGroup(*[rotor(x,.2,i) for i,x in enumerate((3.1,4.3,5.5))])
        for r in rs:r[1].add_updater(lambda m,dt:m.rotate(.6*dt))
        self.add(panels,wag,tiny_atp,mini,tree,rs,schematic())
        self.at("So uphill jobs")
        self.play(FadeIn(label("coupled drops",-4.3,2.85,30,BLUE)),run_time=.5)
        self.at("linking uphill steps")
        self.play(Indicate(wag,color=BLUE,scale_factor=1.04),run_time=.65)
        self.at("one small step")
        self.play(FadeIn(label("small steps",0,2.85,30,TEAL)),Indicate(mini,color=TEAL,scale_factor=1.03),run_time=.6)
        self.at("conserved machinery")
        self.play(FadeIn(label("shared machinery",4.3,2.85,28,BLUE)),run_time=.55)
        self.at("common ancestry")
        bits=VGroup(T("coupled drops",30,BLUE),T("+",30),T("small steps",30,TEAL),T("+",30),T("shared machinery",30,BLUE)).arrange(RIGHT,buff=.17).move_to([0,-3.1,0])
        self.play(FadeIn(bits),run_time=.5)
        self.finish()


class S15End(EndCard):
    LINE="Cells link uphill jobs to downhill steps with shared machinery."
