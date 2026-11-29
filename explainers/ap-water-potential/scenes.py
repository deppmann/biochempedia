"""Water potential, chapter 1. All quantitative geometry uses unrounded values.

The series palette is the COLOUR MAP in CHAPTERS.md. Schematics are explicitly
labelled; potential bars use Psi_S = -iCRT and Psi = Psi_P + Psi_S, in bars.
No molecular structures, LaTeX, or raster assets.
"""
from bp_style import *

BLUE = "#4DA6FF"
ORANGE = "#F28C38"
GREEN = "#4FD18B"
RED = "#E85D5D"
WHITE = "#FFFFFF"
GOLD = "#D4A843"
TEAL = "#3FB8C0"
R = 0.0831


def solute(i, concentration, celsius):
    return -i * concentration * R * (celsius + 273)


def total(pressure, solute_potential):
    return pressure + solute_potential


S20 = solute(1, .20, 20)
S22 = solute(1, .30, 22)
SALT22 = solute(2, .15, 22)
# The pressure illustration specifies a solute potential of -5 bar. Its
# concentration is inferred at 22 C, rather than drawing an arbitrary height.
SP = solute(1, 5 / (R * (22 + 273)), 22)


def number(v, signed=False):
    return (f"{v:+.2f}" if signed else f"{v:.2f}").replace("-", "−")


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def psi(sub=None, size=42, color=WHITE):
    main = T("Ψ", size, color)
    if not sub:
        return VGroup(main)
    small = T(sub, max(22, size * .54), color)
    small.next_to(main, RIGHT, buff=.075).shift(DOWN * .16)
    return VGroup(main, small)


def equation(which="solute", size=40):
    if which == "solute":
        parts = [psi("S", size, ORANGE), T("= −", size),
                 T("i", size, ORANGE), T("C", size, ORANGE),
                 T("R", size), T("T", size)]
    else:
        parts = [psi(None, size), T("=", size), psi("P", size, GREEN),
                 T("+", size), psi("S", size, ORANGE)]
    return VGroup(*parts).arrange(RIGHT, buff=.12)


def potential_readout(sub, value, color, x, y, size=30):
    return VGroup(psi(sub, size, color), T(f"= {value} bar", size, color)).arrange(RIGHT, buff=.12).move_to([x, y, 0])


def card(s, x, y, size=34, color=TEXT):
    t = label(s, x, y, size, color)
    box = RoundedRectangle(width=t.width+.5, height=t.height+.45,
                           corner_radius=.12, stroke_color=color,
                           fill_color=BG, fill_opacity=1, stroke_width=2)
    box.move_to(t)
    return VGroup(box, t)


def flow(a, b, width=5):
    return Arrow(a, b, buff=.08, color=BLUE, stroke_width=width,
                 max_tip_length_to_length_ratio=.19)


def particles(x, y, width, height, n, avoid=None):
    """Deterministic schematic particles; no atomic or molecular geometry."""
    rng = np.random.default_rng(77 + n)
    dots = VGroup()
    while len(dots) < n:
        px, py = x+rng.uniform(-width/2, width/2), y+rng.uniform(-height/2, height/2)
        if avoid and abs(px-avoid[0]) < avoid[2] and abs(py-avoid[1]) < avoid[3]:
            continue
        dots.add(Dot([px, py, 0], radius=.065, color=ORANGE))
    return dots


class Beaker:
    def __init__(self, x=-3.5, y=0, w=4.4, h=3.9, n=0, name=None):
        self.x, self.y, self.w, self.h = x, y, w, h
        bottom, top = y-h/2, y+h/2
        self.water = Rectangle(width=w-.16, height=h*.78, stroke_width=0,
                               fill_color=BLUE, fill_opacity=.13)
        self.water.move_to([x, bottom+.08+h*.39, 0])
        self.surface = Line([x-w/2+.08, bottom+.08+h*.78, 0],
                            [x+w/2-.08, bottom+.08+h*.78, 0], color=BLUE, stroke_width=3)
        self.shell = VMobject(color=TEXT, stroke_width=3).set_points_as_corners([
            [x-w/2, top, 0], [x-w/2, bottom, 0],
            [x+w/2, bottom, 0], [x+w/2, top, 0]])
        self.dots = particles(x, y-.35, w-.5, h*.62, n)
        self.all = VGroup(self.water, self.surface, self.shell, self.dots)
        if name:
            self.all.add(label(name, x, top+.43, 28))

    def alive(self):
        # Ambient shimmer is deliberately confined to the waterline, so labels
        # and scientific evidence remain still during spoken sentences.
        self.surface.add_updater(lambda m, dt: m.set_stroke(opacity=.7+.25*np.sin(self._clock(dt))))
        self.time = 0
        return self

    def _clock(self, dt):
        self.time += dt
        return self.time*1.8


def slice_shape(x, y, firm=True):
    if firm:
        body = Ellipse(width=.9, height=1.65, color=GOLD, fill_opacity=.55, stroke_width=3)
        stripe = Ellipse(width=.5, height=1.25, color=GOLD, stroke_width=2)
        return VGroup(body, stripe).move_to([x, y, 0])
    body = VMobject(color=GOLD, fill_color=GOLD, fill_opacity=.45, stroke_width=3)
    body.set_points_smoothly([[-.3,.75,0], [.1,.5,0], [.05,0,0], [.45,-.55,0],
                             [.2,-.8,0], [-.35,-.25,0], [-.3,.3,0], [-.3,.75,0]])
    return VGroup(body).move_to([x,y,0])


def bench(final=False, masses=True):
    left = Beaker(-4.85, 0, 2.35, 3.7, 16, "salty water").alive()
    right = Beaker(-1.95, 0, 2.35, 3.7, 0, "distilled water").alive()
    a = slice_shape(-4.85, -.15, not final)
    b = slice_shape(-1.95, -.15, True)
    if final:
        b.scale(1.12)
    left.all.add(a)
    right.all.add(b)
    floor = Line([-6.35,-2.05,0],[-.5,-2.05,0],color=GREY,stroke_width=2)
    tag = label("Open University demo\nschematic", -3.4, -3.12, 22)
    mass = VGroup(label("21 g" if final else "26 g",-4.85,-2.43,32,GOLD,True),
                  label("30 g" if final else "22 g",-1.95,-2.43,32,GOLD,True))
    return VGroup(left.all, right.all, floor, tag, mass if masses else VGroup()), a, b, mass


class Gauge:
    """Affine potential-to-height map, copied in spirit from the house Plot.

    Bars share one scale in every scene; + pressure is stacked upward from the
    orange endpoint, so the white marker is exactly Psi_P + Psi_S.
    """
    def __init__(self, title=True, computed=True):
        self.top, self.scale = 1.65, .53
        self.ref = DashedLine([.7,self.top,0],[6.3,self.top,0], color=WHITE, dash_length=.13)
        self.zero = label("0 bar",5.75,2.05,28,WHITE,True)
        self.axis = Line([.85,self.y(-8),0],[.85,self.top,0],color=GREY,stroke_width=2)
        self.ticks = VGroup(*[Line([.77,self.y(v),0],[.93,self.y(v),0],color=GREY)
                              for v in (-2,-4,-6,-8)])
        self.base = VGroup(self.ref,self.zero,self.axis,self.ticks)
        if title:
            self.base.add(VGroup(psi(size=36), T("(bars)",30)).arrange(RIGHT,buff=.15).move_to([3.5,3.13,0]))
        if computed:
            self.base.add(label("computed",6.05,3.45,22))

    def y(self, value):
        return self.top + float(value)*self.scale

    def column(self,x,s,p=0,name=None,hidden=False,read_solute=True):
        down = Rectangle(width=.4,height=max(.015,abs(s)*self.scale),stroke_width=0,
                         fill_color=ORANGE,fill_opacity=.8).move_to([x-.24,(self.top+self.y(s))/2,0])
        up = Rectangle(width=.4,height=max(.015,abs(p)*self.scale),stroke_width=0,
                       fill_color=GREEN,fill_opacity=.85).move_to([x+.24,(self.y(s)+self.y(total(p,s)))/2,0])
        if not p:
            up.set_opacity(0)
        marker = Line([x-.78,self.y(total(p,s)),0],[x+.78,self.y(total(p,s)),0],color=WHITE,stroke_width=4)
        # Readouts sit above and to the right of the marker. Placing an opaque
        # label over a bar would hide part of its quantitative height.
        value = label("?" if hidden else number(total(p,s)),x+.8,self.y(total(p,s))+.3,30,WHITE,True)
        sol = label(number(s),x,-2.83,28,ORANGE,True) if read_solute else VGroup()
        nm = label(name,x,-3.35,28) if name else VGroup()
        g = VGroup(down,up,marker,value,sol,nm)
        g.down,g.up,g.marker,g.value,g.sol,g.name = down,up,marker,value,sol,nm
        return g


def plant_cell(x=-3.5,y=-.25,w=2.4,h=2.4,wall=True):
    body = RoundedRectangle(width=w-.18,height=h-.18,corner_radius=.35,
                            color=GOLD if wall else RED,fill_color=GOLD if wall else RED,
                            fill_opacity=.14,stroke_width=3).move_to([x,y,0]) if wall else Ellipse(
                                width=w,height=h*.65,color=RED,fill_opacity=.18,stroke_width=4).move_to([x,y,0])
    dots = particles(x,y,w*.65,h*.5,6)
    border = RoundedRectangle(width=w,height=h,corner_radius=.4,color=GREEN,stroke_width=6).move_to([x,y,0]) if wall else VGroup()
    return VGroup(body,dots,border)


def cell_world():
    b = Beaker(-3.45,0,5.0,4.5,0).alive()
    c = plant_cell()
    b.all.add(c)
    tags = VGroup(label("walled plant cell",-3.45,2.65,30,GREEN),label("schematic",-3.45,-3.35,22))
    return VGroup(b.all,tags),c


def pressure_world():
    world,c = cell_world()
    gauge=Gauge(title=False)
    col=gauge.column(3.4,SP,2,read_solute=False)
    orange=potential_readout("S",number(SP),ORANGE,3.5,-2.05,28)
    green=potential_readout("P",number(2,True),GREEN,3.5,-2.72,28)
    return world,c,gauge,col,orange,green


def predict_world(hidden=True):
    # Fixed waterline makes the prediction and the five-second hold identical.
    b=Beaker(-3.45,0,5,4.5,18)
    # Keep the bath dots out of the cell: the two compartments are distinct.
    b.all.remove(b.dots)
    b.dots=particles(-3.45,-.35,4.5,2.7,18,(-3.45,-.25,1.35,1.25))
    b.all.add(b.dots)
    c=plant_cell(-3.45,-.25)
    b.all.add(c)
    tags=VGroup(label("0.30 M sucrose",-3.45,2.72,30,ORANGE),
                label("22 °C",-3.45,-2.72,28),label("schematic",-3.45,-3.35,22))
    g=Gauge(title=False)
    # Potential readouts occupy their own rows, clear of all bars.
    g.base.remove(g.base[-1])
    g.base.add(label("computed",6.05,3.45,22))
    a=g.column(2.0,S22,3,"cell",hidden)
    z=g.column(5.2,S22,0,"open beaker")
    p1=label("+3.00",2.9,.75,28,GREEN,True)
    p0=label("0",6.0,.75,28,GREEN,True)
    key=psi("P",30,GREEN).move_to([4.3,.75,0])
    sol_key=psi("S",30,ORANGE).move_to([3.6,-2.83,0])
    a.value.set_opacity(0) if hidden else None
    # A masked total and direction do not disclose the numeric answer.
    q=label("?",2.8,g.y(total(3,S22))+.32,34,WHITE) if hidden else VGroup()
    arrow=DashedLine([3.1,-.9,0],[4.1,-1.85,0],color=BLUE,dash_length=.12)
    aq=label("?",3.9,-1.1,32,BLUE)
    question=card("Predict: water in,\nout, or neither?",3.05,2.87,30)
    return VGroup(b.all,tags),c,g,a,z,VGroup(p1,p0,key,sol_key),q,VGroup(arrow,aq),question


class S00Title(TitleCard):
    TITLE="Which Way Will the Water Go?"
    LESSON="Water Potential and Osmoregulation"

    def construct(self):
        world,*_=bench()
        title=label(self.TITLE,0,3.25,40)
        # A two-line lesson label stays inside the reserved right-hand panel.
        lesson=label("Water Potential\nand Osmoregulation",3.3,.8,30)
        self.add(world)
        # Whole frame counts at the draft's 15 fps keep this at exactly 2 s.
        self.play(FadeIn(title),FadeIn(lesson),run_time=.4)
        self.wait(1.6)


class S01Question(SpokenScene):
    def construct(self):
        world,a,b,mass=bench()
        self.add(world)
        self.at("gets lighter")
        self.play(Transform(a,slice_shape(-4.85,-.15,False)),
                  Transform(mass[0],label("21 g",-4.85,-2.43,32,GOLD,True)),run_time=1.1)
        lpercent=label("−19.2%",-4.85,-2.85,28,GOLD)
        # Move the attribution down to keep mass readouts separated.
        world[3].move_to([-3.4,-3.48,0])
        self.play(FadeIn(lpercent),run_time=.35)
        self.at("Another in distilled")
        self.play(Indicate(b,color=GOLD,scale_factor=1.04),run_time=.65)
        self.at("gets heavier")
        self.play(b.animate.scale(1.12),Transform(mass[1],label("30 g",-1.95,-2.43,32,GOLD,True)),run_time=.9)
        self.play(FadeIn(label("+36.4%",-1.95,-2.85,28,GOLD)),run_time=.4)
        self.at("Why did water move")
        self.play(FadeIn(card("Why opposite ways?\nWhy not burst?",3.3,.25,34)),run_time=.7)
        self.finish()


class S02Tonicity(SpokenScene):
    def construct(self):
        # A zoomed flat membrane occupies the same left-hand laboratory stage.
        frame=RoundedRectangle(width=5.8,height=4.6,corner_radius=.15,color=BLUE,
                               fill_color=BLUE,fill_opacity=.08).move_to([-3.4,-.1,0])
        membrane=DashedLine([-3.4,-2.35,0],[-3.4,2.15,0],color=WHITE,dash_length=.15,stroke_width=4)
        inside=particles(-4.85,-.2,1.8,3.5,7)
        outside=particles(-1.95,-.2,1.8,3.5,13)
        names=VGroup(label("cell",-4.85,2.62,30),label("outside bath",-1.95,2.62,28))
        tag=label("schematic",-3.4,-3.35,22)
        question=label("Why opposite ways?\nWhy not burst?",3.35,2.9,28)
        self.add(frame,membrane,inside,outside,names,tag,question)
        waters=VGroup(Dot([-3.9,.8,0],radius=.045,color=BLUE),Dot([-2.9,-.9,0],radius=.045,color=BLUE))
        self.at("passes water")
        self.add(waters)
        self.play(waters[0].animate.shift(RIGHT),waters[1].animate.shift(LEFT),run_time=.8)
        self.at("trapping some solutes")
        trapped=Dot([-2.65,1.35,0],radius=.09,color=ORANGE)
        self.add(trapped)
        self.play(trapped.animate.shift(LEFT*.5),rate_func=there_and_back,run_time=.8)
        selective=label("selectively permeable",-3.4,-2.8,28)
        self.play(FadeIn(selective),FadeOut(waters),FadeOut(trapped),run_time=.4)
        self.at("Tonicity compares")
        self.play(Indicate(names,color=WHITE,scale_factor=1.03),run_time=.6)
        state=label("hypertonic",3.4,.9,38,ORANGE)
        detail=label("more solute outside",3.4,.1,28)
        arrow=flow([-4.1,-1.7,0],[-2.55,-1.7,0])
        self.at("Hypertonic means")
        self.play(FadeIn(state),FadeIn(detail),GrowArrow(arrow),run_time=.6)
        self.at("Hypotonic means")
        self.play(Transform(outside,particles(-1.95,-.2,1.8,3.5,3)),
                  Transform(state,label("hypotonic",3.4,.9,38,ORANGE)),
                  Transform(detail,label("less solute outside",3.4,.1,28)),
                  Transform(arrow,flow([-2.55,-1.7,0],[-4.1,-1.7,0])),run_time=.65)
        self.at("Isotonic matches")
        self.play(Transform(outside,particles(-1.95,-.2,1.8,3.5,7)),
                  Transform(state,label("isotonic",3.4,.9,38,ORANGE)),
                  Transform(detail,label("zero net change",3.4,.1,28)),
                  Transform(arrow,VGroup(flow([-4.1,-1.55,0],[-2.55,-1.55,0]),
                                        flow([-2.55,-1.95,0],[-4.1,-1.95,0]))),run_time=.65)
        self.at("Net water flows")
        rule=VGroup(label("hypotonic",1.65,-1.1,28),flow([2.8,-1.1,0],[3.65,-1.1,0]),label("hypertonic",5.1,-1.1,28))
        self.play(FadeIn(rule),run_time=.6)
        self.finish()


class S03WaterPotential(SpokenScene):
    def construct(self):
        b=Beaker(-3.45,0,5,4.5,0).alive()
        g=Gauge(title=False)
        # Pure water and the example solution define the two original levels.
        high=g.column(2,0,0,read_solute=False)
        low=g.column(5.15,S20,0,read_solute=False)
        high.down.set_opacity(0)
        low.down.set_color(WHITE).set_opacity(.25)
        names=VGroup(label("pure water",2,-3.35,28),label("a solution",5.15,-3.35,28))
        self.add(b.all,label("schematic",-3.45,-3.35,22),g.base,high,low,names)
        title=VGroup(psi(size=38),T("(bars)",32)).arrange(RIGHT,buff=.15).move_to([3.5,3.12,0])
        self.at("water potential")
        self.play(FadeIn(title),run_time=.5)
        self.at("Pure water in an open")
        pure=label("pure water, open",-3.45,2.72,30)
        self.play(FadeIn(pure),
                  Indicate(high.marker,color=WHITE,scale_factor=1.05),run_time=.6)
        self.at("Water moves on its own")
        arrow=flow([2.45,1.15,0],[4.65,g.y(S20)+.4,0])
        descriptors=VGroup(label("higher Ψ",2,-1.8,28),label("lower Ψ",5.15,-1.8,28))
        self.play(GrowArrow(arrow),FadeIn(descriptors),run_time=.6)
        self.at("until both sides match")
        # Review fix: with trapped solutes, pure water cannot fall below 0 bar, so no
        # invented "matched" value is computed; the stopping rule is stated instead.
        stop=label("flow stops when Ψ matches",-3.45,-2.72,28,BLUE)
        self.play(FadeIn(stop),run_time=.6)
        self.finish()


class S04SolutePotential(SpokenScene):
    def construct(self):
        b=Beaker(-3.45,0,5,4.5,10).alive()
        g=Gauge(title=False)
        bar=g.column(3.5,S20,0,read_solute=False)
        eq=equation().move_to([3.45,2.95,0])
        temp=label("20 °C  ·  293 K",-3.45,-2.73,28)
        name=label("0.20 M sucrose",-3.45,2.72,30,ORANGE)
        self.add(b.all,temp,name,label("schematic",-3.45,-3.35,22),g.base)
        self.at("Dissolved particles")
        self.play(GrowFromEdge(bar.down,UP),Create(bar.marker),FadeIn(bar.value),run_time=1.15)
        term=psi("S",40,ORANGE).move_to([3.5,-1.6,0])
        self.at("That drop is solute potential")
        self.play(FadeIn(term),run_time=.5)
        self.at("The formula sheet")
        self.play(FadeOut(term),FadeIn(eq),run_time=.6)
        constants=VGroup(label("i = 1.0",3.5,-1.55,28,ORANGE),
                         label("R = 0.0831 L·bar/mol·K",3.5,-2.23,24),
                         label("dilute solutions",3.5,-2.84,26))
        self.play(FadeIn(constants),run_time=.55)
        self.at("More trapped particles")
        # The second specified example also changes T: show the new temperature
        # explicitly rather than implying these concentrations share 20 C.
        self.play(FadeOut(constants),run_time=.2)
        self.play(Transform(b.dots,particles(-3.45,-.35,4.5,2.7,18)),
                  Transform(name,label("0.30 M sucrose",-3.45,2.72,30,ORANGE)),
                  Transform(temp,label("22 °C  ·  295 K",-3.45,-2.73,28)),
                  Transform(bar,g.column(3.5,S22,0,read_solute=False)),run_time=1.05)
        self.finish()


class S05Ions(SpokenScene):
    def construct(self):
        top=Beaker(-3.45,1.0,4.5,1.9,12).alive()
        bot=Beaker(-3.45,-1.5,4.5,1.9,0).alive()
        # Six pairs of schematic solute dots become twelve separate particles.
        paired=VGroup(*[Dot([-4.9+(i//2)*.55,-1.65+(i%2)*.14,0],radius=.065,color=ORANGE) for i in range(12)])
        bot.all.add(paired)
        eq=equation(size=38).move_to([3.5,2.95,0])
        g=Gauge(title=False)
        a=g.column(2.05,S22,0,"sucrose",read_solute=False)
        z=g.column(5.15,SALT22,0,"ideal NaCl",read_solute=False)
        # Use one shared endpoint label, so the equality is easy to compare.
        a.value.set_opacity(0);z.value.set_opacity(0)
        same=potential_readout("S",number(S22),ORANGE,3.5,-2.84,30)
        names=VGroup(label("0.30 M sucrose",-3.45,2.28,28,ORANGE),
                     label("0.15 M NaCl (ideal)",-3.45,-.22,28,ORANGE),
                     label("22 °C  ·  T = 295 K",-3.45,3.2,28),
                     label("schematic",-3.45,-3.35,22))
        factors=VGroup(label("i = 1.0",-.35,1,28,ORANGE),label("i = 2",-.35,-1.5,28,ORANGE))
        self.add(top.all,bot.all,names,eq,g.base,factors)
        self.at("Watch the factor I")
        self.play(Indicate(eq[2],color=ORANGE,scale_factor=1.2),run_time=.7)
        self.at("Sucrose stays whole")
        self.play(GrowFromEdge(a.down,UP),Create(a.marker),run_time=.65)
        self.at("split into two ions")
        self.play(Transform(paired,particles(-3.45,-1.75,4,.95,12)),
                  GrowFromEdge(z.down,UP),Create(z.marker),run_time=.9)
        self.at("Separate particles set")
        self.play(FadeIn(same),FadeIn(a.name),FadeIn(z.name),run_time=.5)
        self.at("Always convert temperature")
        self.play(FadeIn(card("T = °C + 273",2.85,2.2,30)),run_time=.65)
        self.finish()


class S06Pressure(SpokenScene):
    def construct(self):
        world,c,g,col,orange,green=pressure_world()
        # Begin with solute only; pressure arrives after the wall is shown.
        initial=g.column(3.4,SP,0,read_solute=False)
        self.add(world,g.base,initial,orange)
        open_note=potential_readout("P","0",GREEN,-3.45,-2.75,28)
        self.at("Physical pressure pushes")
        self.play(Indicate(c[2],color=GREEN,scale_factor=1.03),run_time=.65)
        self.at("zero in an open beaker")
        # Review fix: the bath beaker is itself open; flag its waterline, no inset.
        surface=world[0][1]
        self.play(Indicate(surface,color=BLUE,scale_factor=1.0),FadeIn(open_note),run_time=.55)
        self.at("Inside a walled plant cell")
        self.play(FadeOut(open_note),run_time=.45)
        inflow=flow([-5.35,-.25,0],[-4.75,-.25,0])
        self.at("water pressing against")
        self.play(GrowArrow(inflow),run_time=.45)
        push=VGroup(Arrow([-3.95,-.25,0],[-4.55,-.25,0],color=GREEN,buff=0),
                    Arrow([-2.95,-.25,0],[-2.35,-.25,0],color=GREEN,buff=0))
        self.at("builds positive turgor pressure")
        self.play(GrowArrow(push[0]),GrowArrow(push[1]),FadeIn(label("turgor pressure",-3.45,1.85,30,GREEN)),run_time=.6)
        self.at("That push lifts")
        self.play(Transform(initial,col),run_time=.8)
        self.play(FadeIn(green),FadeOut(inflow),run_time=.45)
        self.finish()


class S07TotalEq(SpokenScene):
    def construct(self):
        world,c,g,col,orange,green=pressure_world()
        self.add(world,g.base,col,orange,green,label("turgor pressure",-3.45,1.85,30,GREEN))
        eq1=equation(size=34).move_to([3.5,3.25,0])
        eq2=equation("total",40).move_to([3.5,2.52,0])
        self.at("Add both terms")
        self.play(FadeIn(eq1),run_time=.5)
        self.at("psi equals psi sub p")
        self.play(FadeIn(eq2),run_time=.65)
        self.at("Solutes pull the total down")
        self.play(Indicate(col.down,color=ORANGE,scale_factor=1.04),run_time=.6)
        self.at("pressure pushes it up")
        self.play(Indicate(col.up,color=GREEN,scale_factor=1.06),run_time=.6)
        self.at("Net water flow")
        a=g.column(2,SP,2,"side A",read_solute=False)
        b=g.column(5.2,SP,0,"side B",read_solute=False)
        self.play(FadeOut(col),FadeOut(orange),FadeOut(green),FadeIn(a),FadeIn(b),run_time=.5)
        arrow=flow([2.9,g.y(total(2,SP)),0],[4.35,g.y(SP),0])
        self.play(GrowArrow(arrow),run_time=.45)
        self.at("until both sides match")
        # Review fix: holding Psi_S constant (lesson, Going deeper), outflow stops when
        # side A's pressure reaches 0; side B stays open at Psi_P = 0.
        self.play(Transform(a,g.column(2,SP,0,"side A",read_solute=False)),FadeOut(arrow),run_time=.85)
        self.finish()


def comparison_world():
    a=Beaker(-3.45,1.15,4.6,1.8,0).alive()
    b=Beaker(-3.45,-1.45,4.6,1.8,0).alive()
    plant=plant_cell(-3.45,1,1.55,1.35)
    red=plant_cell(-3.45,-1.55,1.6,1.2,False)
    a.all.add(plant);b.all.add(red)
    names=VGroup(label("plant cell",-3.45,2.47,28,GREEN),
                 label("red blood cell",-3.45,-.25,28,RED),
                 label("distilled water  ·  0 bar",-3.45,3.2,28,WHITE),
                 label("schematic",-3.45,-3.35,22))
    return VGroup(a.all,b.all,names),plant,red


class S08WallVsRbc(SpokenScene):
    def construct(self):
        world,plant,red=comparison_world()
        g=Gauge(title=False)
        eq=equation("total",38).move_to([3.5,3.05,0])
        a=g.column(2,S22,0,"plant",read_solute=False)
        b=g.column(5.2,S22,0,"red cell",read_solute=False)
        self.add(world,g.base,eq,a,b)
        arrows=VGroup(flow([-5.35,1,0],[-4.35,1,0]),flow([-5.35,-1.55,0],[-4.35,-1.55,0]))
        self.at("water enters both")
        self.play(GrowArrow(arrows[0]),GrowArrow(arrows[1]),run_time=.7)
        self.at("The plant wall builds turgor")
        self.play(Transform(a,g.column(2,S22,-S22,"plant",read_solute=False)),
                  plant[2].animate.set_stroke(width=8),run_time=2.7)
        self.at("reaches zero")
        stop=label("turgid: net flow stops",3.5,2.42,27,GREEN)
        equal=VGroup(flow([-5.3,.8,0],[-4.4,.8,0]),flow([-4.4,1.2,0],[-5.3,1.2,0]))
        self.play(FadeIn(stop),ReplacementTransform(arrows[0],equal),run_time=.5)
        self.at("Without a wall")
        self.play(red.animate.scale(1.35),run_time=1.2)
        self.at("may burst")
        # Keep 'may': a swelling warning, never an inevitable explosion.
        self.play(FadeIn(label("may burst (lysis)",5.2,-2.83,28,RED)),run_time=.5)
        self.finish()


class S09Question(SpokenScene):
    def construct(self):
        world,c,g,a,z,pressure,q,arrow,question=predict_world()
        eq=equation("total",38).move_to([3.5,2.68,0])
        self.add(world,g.base,eq)
        self.at("A turgid plant cell enters")
        self.play(c.animate.shift(UP*.5),rate_func=there_and_back,run_time=1)
        self.at("solute potential matches")
        self.play(GrowFromEdge(a.down,UP),GrowFromEdge(z.down,UP),FadeIn(a.sol),FadeIn(z.sol),
                  FadeIn(a.name),FadeIn(z.name),run_time=.8)
        self.at("Their orange solute bars")
        self.play(FadeIn(a.up),Create(a.marker),FadeIn(q),Create(z.marker),FadeIn(z.value),FadeIn(pressure),run_time=.6)
        self.at("Does net water move")
        self.play(FadeOut(eq),run_time=.2)
        self.play(FadeIn(question),FadeIn(arrow),run_time=.4)
        self.finish()


class S10Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        world,c,g,a,z,pressure,q,arrow,question=predict_world()
        # The explicit author instruction overrides the scripted countdown:
        # rebuild the preceding final frame, with no updaters, and hold still.
        world.clear_updaters(recursive=True)
        self.add(world,g.base,a,z,pressure,q,arrow,question)
        self.wait(5)


class S11Reveal(SpokenScene):
    def construct(self):
        world,c,g,a,z,pressure,q,arrow,question=predict_world()
        self.add(world,g.base,a,z,pressure,q,arrow,question)
        bright=flow([2.95,g.y(total(3,S22))-.02,0],[4.28,g.y(S22)+.05,0])
        out=VGroup(flow([-4.65,-.4,0],[-5.55,-.4,0]),flow([-2.25,-.4,0],[-1.35,-.4,0]))
        answer=card("Net flow out",3.5,2.87,34,BLUE)
        self.at("Out of the cell")
        self.play(FadeOut(q),FadeOut(arrow),FadeOut(question),run_time=.2)
        self.play(FadeIn(answer),
                  GrowArrow(bright),GrowArrow(out[0]),GrowArrow(out[1]),
                  Transform(a.value,label(number(total(3,S22)),2.8,g.y(total(3,S22))+.3,30,WHITE,True)),run_time=.5)
        self.at("zero pressure potential")
        self.play(Indicate(pressure[1],color=GREEN,scale_factor=1.15),run_time=.6)
        self.at("Positive turgor lifts")
        self.play(Indicate(a.up,color=GREEN,scale_factor=1.07),c[2].animate.set_stroke(width=4),run_time=.7)
        calc=label("+3.00 + (−7.35)",2.6,2.22,28,WHITE,True)
        self.play(FadeIn(calc),run_time=.5)
        self.at("A bar of pressure counts")
        self.play(Indicate(a.marker,color=WHITE,scale_factor=1.06),
                  Indicate(z.marker,color=WHITE,scale_factor=1.06),run_time=.7)
        self.finish()


class S12CucumberReturn(SpokenScene):
    def construct(self):
        world,a,b,mass=bench(final=True,masses=False)
        world[3].move_to([-3.4,-3.45,0])
        percentages=VGroup(label("−19.2% mass",-4.85,-2.55,28,GOLD),
                           label("+36.4% mass",-1.95,-2.55,28,GOLD))
        self.add(world,percentages)
        qualitative=label("schematic · not to scale",3.5,-3.35,22)
        zero=DashedLine([.9,1.7,0],[6.15,1.7,0],color=WHITE,dash_length=.15)
        self.add(qualitative,zero,label("0 bar",5.5,2.05,28,WHITE))
        state=label("hypertonic",3.5,3.0,36,ORANGE)
        low=Arrow([2.4,1.6,0],[2.4,-1.55,0],color=ORANGE,buff=0,stroke_width=18)
        desc=label("lower Ψ",4.5,-1.55,32,WHITE)
        out=VGroup(flow([-4.75,.45,0],[-3.95,.95,0],7),flow([-4.75,-.75,0],[-3.95,-1.25,0],7))
        self.at("Salty water was hypertonic")
        self.play(FadeIn(state),GrowArrow(low),FadeIn(desc),run_time=.7)
        self.at("so water left")
        self.play(GrowArrow(out[0]),GrowArrow(out[1]),run_time=.6)
        self.at("Distilled water was hypotonic")
        self.play(Transform(state,label("hypotonic",3.5,3,36,ORANGE)),FadeOut(low),FadeOut(desc),run_time=.6)
        into=VGroup(flow([-3.0,.95,0],[-2.4,.45,0],7),flow([-0.9,.95,0],[-1.5,.45,0],7))
        self.at("driving water in")
        self.play(GrowArrow(into[0]),GrowArrow(into[1]),run_time=.5)
        wall=SurroundingRectangle(b,color=GREEN,corner_radius=.25,buff=.1,stroke_width=5)
        self.at("Rigid walls built turgor")
        self.play(Create(wall),FadeIn(card("Walls build turgor, no burst",3.5,-.5,32,GREEN)),run_time=.8)
        self.finish()


class S13Idea(SpokenScene):
    def construct(self):
        eq1=equation(size=44).move_to([-3.4,1.9,0])
        eq2=equation("total",44).move_to([-3.4,.6,0])
        g=Gauge(title=False)
        a=g.column(2,S22,3,"higher Ψ",read_solute=False)
        z=g.column(5.2,S22,0,"lower Ψ",read_solute=False)
        self.add(eq1,eq2,g.base,a,z)
        self.at("Dissolved particles pull")
        self.play(Indicate(a.down,color=ORANGE,scale_factor=1.04),
                  Indicate(z.down,color=ORANGE,scale_factor=1.04),run_time=.65)
        self.at("physical pressure pushes")
        self.play(Indicate(a.up,color=GREEN,scale_factor=1.08),run_time=.65)
        self.at("Compare the total psi")
        self.play(Indicate(a.value,color=WHITE,scale_factor=1.05),
                  Indicate(z.value,color=WHITE,scale_factor=1.05),run_time=.65)
        self.at("water flows toward")
        arrow=flow([2.95,g.y(total(3,S22)),0],[4.28,g.y(S22),0])
        self.play(GrowArrow(arrow),FadeIn(label("Water flows to lower Ψ",-3.4,-1.1,30,BLUE)),run_time=.6)
        self.finish()


class S14End(EndCard):
    LINE="Water flows to lower Ψ; solutes lower it, pressure raises it."
