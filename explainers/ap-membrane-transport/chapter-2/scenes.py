"""Paying Uphill — chapter 2 of Moving Things Across.

Schematic geometry, not molecular structures or quantitative physiology.
CHAPTERS.md is the shared palette. The membrane midline is always y=0.
The rundown is explicitly schematic; no empirical time constant is implied.
The prediction pause deliberately holds still, as required by the author task.
"""
from bp_style import *

# Exact concept colours from the series map (override Manim defaults).
TAN = "#C4B090"
CORE = "#9E8B6E"
BLUE = "#4DA6FF"
TEAL = "#3FB8C0"
ORANGE = "#F28C38"
GREEN = "#4CC97A"
PURPLE = "#A86BF0"
GOLD = "#D4A843"
RED = "#E85D5D"
WHITE = "#FFFFFF"
LESSON_TITLE = "Moving Things Across: Channels, Carriers, Pumps and Vesicles"


def label(s, x, y, size=28, color=TEXT):
    return T(s, size, color).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width + .38, height=t.height + .28,
                         corner_radius=.12, stroke_color=color, stroke_width=2,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


def ion(x, y, color, radius=.13):
    return Circle(radius=radius, stroke_color=color, stroke_width=2,
                  fill_color=color, fill_opacity=.85).move_to([x, y, 0])


def membrane(x0=-6.2, x1=1.25):
    core = Rectangle(width=x1-x0, height=.72, stroke_width=0,
                     fill_color=CORE, fill_opacity=.28).move_to([(x0+x1)/2, 0, 0])
    return VGroup(core, Line([x0, .36, 0], [x1, .36, 0], color=TAN, stroke_width=5),
                  Line([x0, -.36, 0], [x1, -.36, 0], color=TAN, stroke_width=5))


def channel(x, color, name):
    rails = VGroup(*[RoundedRectangle(width=.23, height=1.20, corner_radius=.08,
                      color=color, fill_color=color, fill_opacity=.35)
                     .move_to([x+dx, 0, 0]) for dx in (-.30, .30)])
    # Dark pore masks the oily core. Label sits above, away from the transit path.
    pore = Rectangle(width=.34, height=.90, stroke_width=0,
                     fill_color=BG, fill_opacity=1).move_to([x, 0, 0])
    return VGroup(pore, rails, label(name, x-.65, 1.02, 28, color))


def pump(x=-2.5, state="in"):
    body = RoundedRectangle(width=1.28, height=1.64, corner_radius=.22,
                            color=PURPLE, stroke_width=4, fill_color=PURPLE, fill_opacity=.25)
    body.move_to([x, 0, 0])
    # A pocket changes its opening, without depicting a rotating molecular machine.
    pocket = VMobject(color=PURPLE, stroke_width=7)
    if state == "in":
        pocket.set_points_as_corners([[x-.35,-.65,0],[x-.35,.18,0],
                                     [x+.35,.18,0],[x+.35,-.65,0]])
    else:
        pocket.set_points_as_corners([[x-.35,.65,0],[x-.35,-.18,0],
                                     [x+.35,-.18,0],[x+.35,.65,0]])
    return VGroup(body, pocket)


def atp(x=-2.5, y=-2.35):
    return stamp("ATP", x, y, GOLD, 28)


class World:
    """One carried cross-section. Six groups: bilayer, two crowds, two pores, pump."""
    def __init__(self, full=False, with_pump=True, names=True, rundown=0):
        self.bilayer = membrane(x1=6.2 if full else 1.25)
        self.na_channel = channel(-4.65, ORANGE, "Na⁺")
        self.k_channel = channel(-.35, TEAL, "K⁺")
        self.pump = pump()
        # Unequal crowds are intentional even at the end of the schematic rundown.
        na_xy = [(-5.75,1.45),(-5.0,2.0),(-4.1,1.65),(-3.5,2.12),
                 (-2.75,1.8),(-1.95,2.02),(-1.15,1.65),(.05,2.05),(.65,1.4)]
        k_xy = [(-5.65,-1.5),(-4.8,-2.02),(-4.0,-1.5),(-3.4,-2.12),
                (-3.25,-1.48),(-1.8,-2.0),(-1.05,-1.55),(.15,-2.08),(.7,-1.4)]
        self.na = VGroup(*[ion(x,y,ORANGE) for x,y in na_xy], ion(-5.55,-2.13,ORANGE))
        self.k = VGroup(*[ion(x,y,TEAL) for x,y in k_xy], ion(.73,2.12,TEAL))
        if rundown:
            for i in range(3):
                self.na[i].move_to([(-5.7,-3.8,-1.3)[i], -1.15-.3*i, 0])
                self.k[i].move_to([(-5.65,-3.85,-1.4)[i], 1.2+.24*i, 0])
        self.side_names = VGroup(label("OUTSIDE", -5.3, 2.95, 28),
                                 label("INSIDE", -5.4, -2.7, 28))
        self.schematic = label("schematic", -5.25, -3.35, 28)
        self.all = VGroup(self.bilayer, self.na, self.k, self.na_channel, self.k_channel)
        if with_pump:
            self.all.add(self.pump)
        if names:
            self.all.add(self.side_names, self.schematic)

    def trickle(self, scene, kind="both", duration=1.3):
        particles, moves = VGroup(), []
        if kind in ("both", "na"):
            d = ion(-4.65, 1.25, ORANGE)
            particles.add(d)
            moves.append(d.animate.move_to([-4.65,-1.2,0]))
        if kind in ("both", "k"):
            d = ion(-.35, -1.2, TEAL)
            particles.add(d)
            moves.append(d.animate.move_to([-.35,1.25,0]))
        scene.add(particles)
        scene.play(*moves, run_time=duration, rate_func=linear)
        scene.play(FadeOut(particles), run_time=.2)


def high_labels():
    return VGroup(label("Na⁺ high outside", -2.15, 2.95, 28, ORANGE),
                  label("K⁺ high inside", -2.15, -3.05, 28, TEAL))


def charge_marks():
    return VGroup(*[label("+",x,.66,30,WHITE) for x in (-5.65,-3.7,-1.3,.65)],
                  *[label("−",x,-.66,30,WHITE) for x in (-5.65,-3.7,-1.3,.65)])


class ChargeMeter:
    """Schematic dial: 0 is vertical, inside-negative is to its right."""
    def __init__(self, level=1, y=-.55):
        self.cx, self.cy = 4.2, y
        self.face = VGroup(Arc(radius=1.12, start_angle=0, angle=PI,
                              color=WHITE, stroke_width=3).move_arc_center_to([4.2,y,0]),
                          label("0",4.2,y+1.35,28,WHITE),
                          label("inside −",4.7,y-.56,28,WHITE),
                          label("charge",4.2,y+1.95,28,WHITE))
        self.needle = self.make_needle(level)
        self.all = VGroup(self.face, self.needle)

    def make_needle(self, level):
        angle = PI/2 - level*1.08
        base = np.array([self.cx,self.cy,0])
        return VGroup(Line(base,base+np.array([.95*np.cos(angle),.95*np.sin(angle),0]),
                           color=WHITE,stroke_width=5), Dot(base,radius=.07,color=WHITE))


class GaugePanel:
    def __init__(self, na=.18, k=.88, charge=1, minutes=0, questions=False):
        self.meter = ChargeMeter(charge, y=-1.5)
        self.names = VGroup(label("Na⁺ inside",3.15,2.95,28,ORANGE),
                            label("K⁺ inside",5.35,2.95,28,TEAL))
        self.frames = VGroup(*[Rectangle(width=.68,height=1.7,color=c,stroke_width=2)
                                .move_to([x,1.55,0]) for x,c in ((3.15,ORANGE),(5.35,TEAL))])
        self.bars = VGroup(self.bar(3.15,na,ORANGE),self.bar(5.35,k,TEAL))
        self.clock = label(f"{minutes} min",4.2,-2.85,30)
        self.schematic = label("schematic",4.2,3.55,28)
        self.qs = VGroup(label("?",3.8,1.55,30,ORANGE),label("?",6.0,1.55,30,TEAL),
                         label("?",5.8,-2.85,30))
        self.all = VGroup(self.names,self.frames,self.bars,self.meter.all,self.clock,self.schematic)
        if questions:
            self.all.add(self.qs)

    @staticmethod
    def bar(x, level, color):
        h = max(.05,1.60*level)
        return Rectangle(width=.52,height=h,stroke_width=0,fill_color=color,fill_opacity=.85)\
            .move_to([x,.75+h/2,0])


def leak_move(m, x, target):
    start=m.get_center()
    sign=1 if start[1]>0 else -1
    path=VMobject().set_points_as_corners([start,[x,start[1],0],[x,sign*.95,0],
                                          [x,-sign*.95,0],target])
    return MoveAlongPath(m,path)


def prediction_frame():
    w = World()
    panel = GaugePanel(questions=True)
    blocked = stamp("ATP blocked", -2.75, 1.15, RED, 28)
    question = label("Predict: right away,\nand 1 hour later?", -.1, -3.05, 32)
    # Reposition the world schematic so the question has a reserved lower band.
    w.schematic.move_to([-5.25,-3.45,0])
    return w, panel, blocked, question


def pump_badge():
    return VGroup(label("1 ATP",-2.1,3.0,32,GOLD),label("→",-.78,3.0,32),
                  label("3 Na⁺ out,",1.0,3.0,32,ORANGE),
                  label("2 K⁺ in",3.9,3.0,32,TEAL))


def large_pump_world():
    w = World(full=True, names=False)
    # The same membrane stays at y=0; the pump pocket and counted cargo grow.
    w.pump.become(pump(0))
    w.pump.scale(1.65,about_point=ORIGIN)
    w.na_channel.shift(LEFT*.25)
    w.k_channel.shift(RIGHT*5.0)
    outer = [(-5.6,1.5),(-4.7,2.1),(-3.7,1.55),(3.7,1.55),
             (4.7,2.1),(5.6,1.5),(-5.6,2.1),(-4.7,1.5),(5.6,2.1)]
    for m,(x,y) in zip(w.na[:9],outer):
        m.move_to([x,y,0])
    w.na[9].move_to([-3.5,-2.1,0])
    for m,(x,y) in zip(w.k[:9],outer):
        m.move_to([x,-y,0])
    w.k[9].move_to([3.5,2.1,0])
    names=VGroup(label("OUTSIDE",-5.2,2.95,28),label("INSIDE",-5.2,-2.8,28),
                 label("schematic",5.1,-3.35,28))
    w.all.add(names)
    return w



class S00Title(TitleCard):
    TITLE = "Paying Uphill"
    LESSON = LESSON_TITLE

    def construct(self):
        w=World(full=True,with_pump=False,names=False)
        self.add(w.all,label("OUTSIDE",-5.2,2.55,28),label("INSIDE",-5.2,-2.65,28),
                 label("schematic",5.05,-2.65,28))
        title=label(self.TITLE,0,2.85,48)
        lesson=label("Moving Things Across:\nChannels, Carriers, Pumps and Vesicles",0,-3.0,28)
        self.play(FadeIn(title),FadeIn(lesson),run_time=.35)
        w.trickle(self,duration=.95)
        self.wait(max(0,2-self.elapsed()))


class S01Question(SpokenScene):
    def construct(self):
        w=World(with_pump=False)
        self.add(w.all)
        self.at("every passive door")
        w.trickle(self)
        h=high_labels()
        self.at("sodium high outside")
        self.play(FadeIn(h[0]),run_time=.45)
        self.at("potassium high inside")
        self.play(FadeIn(h[1]),run_time=.45)
        self.at("even while ions")
        w.trickle(self)
        self.at("If everything runs downhill")
        q=label("Why don't\ngradients\nflatten?",4.15,.9,38)
        self.play(FadeIn(q),run_time=.6)
        self.finish()


class S02Active(SpokenScene):
    def construct(self):
        w=World(with_pump=False)
        q=label("Why don't\ngradients\nflatten?",4.15,.9,38)
        h=high_labels()
        self.add(w.all,q,h)
        self.at("Because cells pay")
        self.play(FadeOut(q),FadeIn(w.pump),run_time=.65)
        token=atp()
        self.play(FadeIn(token),run_time=.4)
        self.play(token.animate.move_to([-2.5,-1.15,0]),run_time=.75)
        uphill=Arrow([-1.55,-1.3,0],[-1.55,1.3,0],color=GOLD,buff=0,stroke_width=5)
        tag=label("low → high",4.1,.3,32,GOLD)
        self.play(GrowArrow(uphill),FadeIn(tag),run_time=.6)
        self.at("Without pumping")
        w.trickle(self)
        self.at("Pushing a substance uphill")
        self.play(Indicate(w.pump,color=PURPLE,scale_factor=1.06),run_time=.6)
        self.at("direct metabolic energy")
        self.play(Indicate(token,color=GOLD,scale_factor=1.1),run_time=.6)
        self.at("That is active transport")
        active=label("active transport:\ndirect energy",4.1,2.25,30,GOLD)
        self.play(FadeIn(active),run_time=.55)
        self.at("the workhorse is")
        name=label("Na⁺/K⁺ pump",4.1,-1.6,32,PURPLE)
        self.play(FadeIn(name),run_time=.55)
        self.finish()


class S03Pump(SpokenScene):
    def construct(self):
        w=large_pump_world()
        self.add(w.all)
        self.at("Think of the pump")
        token=atp(0,-2.6)
        self.play(FadeIn(token),run_time=.45)
        self.at("splits a TP")
        self.play(token.animate.move_to([0,-1.75,0]),run_time=.45)
        self.play(FadeOut(token,scale=.7),Indicate(w.pump,color=GOLD,scale_factor=1.05),run_time=.55)
        self.at("Each cycle spends")
        token=atp(0,-2.6)
        self.play(FadeIn(token),run_time=.35)
        self.play(token.animate.move_to([0,-1.75,0]),run_time=.55)
        self.play(FadeOut(token),run_time=.35)
        sodium=VGroup(*[ion(x,-1.75,ORANGE,.21) for x in (-.65,0,.65)])
        self.play(FadeIn(sodium),run_time=.35)
        self.at("It pushes")
        self.play(sodium.animate.shift(UP*1.7),run_time=.45)
        self.play(Transform(w.pump,pump(0,"out").scale(1.65,about_point=ORIGIN)),run_time=.5)
        self.play(sodium.animate.shift(UP*1.9),run_time=.85)
        potassium=VGroup(*[ion(x,1.8,TEAL,.21) for x in (-.42,.42)])
        self.at("brings two potassium")
        self.play(FadeOut(sodium),FadeIn(potassium),run_time=.3)
        self.play(potassium.animate.shift(DOWN*1.8),run_time=.4)
        self.play(Transform(w.pump,pump(0,"in").scale(1.65,about_point=ORIGIN)),run_time=.45)
        self.play(potassium.animate.shift(DOWN*1.9),run_time=.8)
        self.play(FadeOut(potassium),run_time=.2)
        self.at("Both ions travel uphill")
        badge=pump_badge()
        # Upper-left compartment name yields to the complete cycle badge.
        self.play(FadeOut(w.all[-1][0]),FadeIn(badge),run_time=.5)
        arrows=VGroup(Arrow([-1.55,-1.6,0],[-1.55,1.65,0],color=ORANGE,buff=0),
                      Arrow([1.55,1.65,0],[1.55,-1.6,0],color=TEAL,buff=0))
        self.play(GrowArrow(arrows[0]),GrowArrow(arrows[1]),run_time=.5)
        # Repeat the same counted exchange, with a second ATP payment.
        token=atp(0,-2.6)
        sodium=VGroup(*[ion(x,-1.75,ORANGE,.21) for x in (-.65,0,.65)])
        potassium=VGroup(*[ion(x,1.8,TEAL,.21) for x in (-.42,.42)])
        self.play(FadeIn(token),run_time=.2)
        self.play(token.animate.move_to([0,-1.75,0]),run_time=.25)
        self.add(sodium)
        self.play(FadeOut(token),Transform(w.pump,pump(0,"out").scale(1.65,about_point=ORIGIN)),
                  sodium.animate.shift(UP*3.65),run_time=1.0)
        self.play(FadeOut(sodium),FadeIn(potassium),run_time=.2)
        self.play(Transform(w.pump,pump(0,"in").scale(1.65,about_point=ORIGIN)),
                  potassium.animate.shift(DOWN*3.7),run_time=.9)
        self.play(FadeOut(potassium),run_time=.2)
        self.finish()


class S04Charge(SpokenScene):
    def construct(self):
        w=World()
        meter=ChargeMeter(0)
        self.add(w.all,meter.all)
        self.at("Those ion movements")
        w.trickle(self,"k")
        self.at("Because potassium stays high inside")
        h=high_labels()[1]
        self.play(FadeIn(h),run_time=.45)
        self.at("open channels let")
        w.trickle(self,"k",1.8)
        marks=charge_marks()
        self.play(FadeIn(marks[:4]),run_time=.45)
        self.at("Net negative charge remains inside")
        self.play(FadeIn(marks[4:]),Transform(meter.needle,meter.make_needle(1)),run_time=1.15)
        self.at("leaving the membrane")
        pol=label("polarised",4.2,-1.9,30)
        self.play(FadeIn(pol),run_time=.5)
        self.at("the membrane potential")
        self.play(FadeOut(pol),run_time=.2)
        self.play(FadeIn(label("membrane\npotential",4.2,-2.2,30)),run_time=.35)
        self.finish()


class S05ElectrochemRole(SpokenScene):
    def construct(self):
        w=World()
        meter=ChargeMeter(1)
        marks=charge_marks()
        self.add(w.all,meter.all,marks)
        self.remove(w.side_names[0])
        w.k[9].move_to([1.0,1.3,0])
        for m in w.na[:9]:
            if m.get_y()>1.8:
                m.shift(DOWN*.45)
        concentration=label("concentration",-3.3,3.3,28)
        charge=label("charge",.4,3.3,28)
        self.at("its concentration difference")
        self.play(FadeIn(concentration),run_time=.45)
        self.at("the charge across")
        self.play(FadeIn(charge),run_time=.45)
        bracket=VGroup(Line([-3.3,2.62,0],[.4,2.62,0],color=TEXT),
                       Line([-3.3,2.62,0],[-3.3,2.82,0],color=TEXT),
                       Line([.4,2.62,0],[.4,2.82,0],color=TEXT))
        self.play(Create(bracket),run_time=.3)
        self.at("an electrochemical gradient")
        self.play(FadeIn(label("electrochemical gradient",-1.5,2.15,28)),run_time=.5)
        self.at("Each pump cycle sends")
        net=stamp("net +1 out",-2.75,1.15,PURPLE,28)
        self.play(FadeIn(net),run_time=.4)
        self.at("that adds only a slight")
        self.play(Transform(meter.needle,meter.make_needle(1.05)),run_time=.75)
        self.play(FadeOut(net),run_time=.4)
        self.at("Its bigger job")
        self.play(Indicate(w.na,color=ORANGE,scale_factor=1.015),
                  Indicate(w.k,color=TEAL,scale_factor=1.015),run_time=.7)
        self.at("so leaking channels")
        w.trickle(self,"k",.9)
        banner=label("pump holds gradients\nleaks hold charge",-.1,-2.95,30)
        self.play(FadeIn(banner),run_time=.45)
        self.finish()


class S06Question(SpokenScene):
    def construct(self):
        w,panel,blocked,q=prediction_frame()
        self.add(w.all,panel.all)
        token=atp()
        self.add(token)
        self.at("Now cut the cell's")
        self.play(FadeOut(token),FadeIn(blocked),run_time=.6)
        self.at("while its leak channels stay open")
        w.trickle(self,duration=1.3)
        self.at("What happens to")
        self.play(FadeIn(q),run_time=.55)
        self.at("inside sodium")
        self.play(Indicate(panel.bars[0],color=ORANGE,scale_factor=1.04),run_time=.45)
        self.at("inside potassium")
        self.play(Indicate(panel.bars[1],color=TEAL,scale_factor=1.04),run_time=.45)
        self.at("the membrane potential")
        self.play(Indicate(panel.meter.needle,color=WHITE,scale_factor=1.04),run_time=.45)
        self.finish()


class S07Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        w,panel,blocked,q=prediction_frame()
        self.add(w.all,panel.all,blocked,q)
        self.wait(5)


class S08Reveal(SpokenScene):
    def construct(self):
        w,panel,blocked,q=prediction_frame()
        self.add(w.all,panel.all,blocked,q)
        self.at("Almost nothing changes")
        self.play(FadeOut(panel.qs),FadeOut(q),run_time=.45)
        gradual=label("schematic: gradual rundown",-.5,3.5,28)
        self.play(FadeIn(gradual),FadeOut(panel.schematic),run_time=.45)
        self.at("the stored gradients are still there")
        self.play(Indicate(w.na,color=ORANGE,scale_factor=1.015),
                  Indicate(w.k,color=TEAL,scale_factor=1.015),run_time=.65)
        self.at("Over the hour")
        # Explicit schematic interpolation: not a physiological curve or fitted rate.
        time=ValueTracker(0)
        clock=always_redraw(lambda: label(f"{int(time.get_value()):d} min",4.2,-2.85,30))
        self.remove(panel.clock)
        self.add(clock)
        panel.bars[0].add_updater(lambda m: m.become(GaugePanel.bar(3.15,.18+.22*time.get_value()/60,ORANGE)))
        panel.bars[1].add_updater(lambda m: m.become(GaugePanel.bar(5.35,.88-.20*time.get_value()/60,TEAL)))
        panel.meter.needle.add_updater(lambda m: m.become(panel.meter.make_needle(1-.28*time.get_value()/60)))
        self.play(time.animate.set_value(10),run_time=.8,rate_func=linear)
        self.at("sodium keeps leaking in")
        self.play(time.animate.set_value(25),leak_move(w.na[0],-4.65,[-4.65,-1.3,0]),run_time=1.3,rate_func=linear)
        self.at("potassium leaks out")
        self.play(time.animate.set_value(38),leak_move(w.k[8],-.35,[-.35,1.35,0]),run_time=1.3,rate_func=linear)
        self.at("with no pump to replace them")
        self.play(time.animate.set_value(43),run_time=1.4,rate_func=linear)
        self.at("Inside sodium rises")
        self.play(time.animate.set_value(49),leak_move(w.na[2],-4.65,[-4.25,-2.4,0]),run_time=1.25,rate_func=linear)
        self.at("inside potassium falls")
        self.play(time.animate.set_value(54),leak_move(w.k[6],-.35,[-.35,1.8,0]),run_time=1.25,rate_func=linear)
        self.at("the charge meter sags slowly")
        self.play(time.animate.set_value(60),leak_move(w.na[4],-4.65,[-2.9,-2.4,0]),
                  leak_move(w.k[4],-.35,[-2.8,2.3,0]),run_time=1.8,rate_func=linear)
        for m in [*panel.bars,panel.meter.needle]:
            m.clear_updaters()
        note=label("drains slowly, not at once",-.1,-3.05,30)
        self.play(FadeIn(note),run_time=.4)
        self.finish()


# Endo/exocytosis paths are explicitly schematic membrane geometry.
# No plotted biological curve is used anywhere in this chapter.
def folded_membrane(cx=0, depth=2.1, opening=1.4):
    def edge(offset):
        path=VMobject(color=TAN,stroke_width=5)
        path.start_new_path(np.array([-6.2,offset,0]))
        path.add_line_to(np.array([cx-opening,offset,0]))
        path.add_cubic_bezier_curve_to(np.array([cx-opening*.85,offset,0]),
                                      np.array([cx-opening,offset-depth,0]),
                                      np.array([cx,offset-depth,0]))
        path.add_cubic_bezier_curve_to(np.array([cx+opening,offset-depth,0]),
                                      np.array([cx+opening*.85,offset,0]),
                                      np.array([cx+opening,offset,0]))
        path.add_line_to(np.array([6.2,offset,0]))
        return path
    return membrane_edges(edge(.20),edge(-.20))



def membrane_edges(upper,lower):
    # Matching core/upper/lower families preserve a bilayer during every morph.
    pts=[upper.point_from_proportion(t) for t in np.linspace(0,1,100)]
    pts += [lower.point_from_proportion(t) for t in np.linspace(1,0,100)]
    core=VMobject(stroke_width=0,fill_color=CORE,fill_opacity=.28)
    core.set_points_as_corners(pts+[pts[0]])
    return VGroup(core,upper,lower)


def reshape_bilayer(mob,target):
    # Interpolate corresponding border samples, then refill BETWEEN the borders.
    # Ordinary Rectangle->Bezier transforms can create spurious filled triangles.
    ts=np.linspace(0,1,121)
    start=[np.array([edge.point_from_proportion(t) for t in ts]) for edge in mob[1:]]
    end=[np.array([edge.point_from_proportion(t) for t in ts]) for edge in target[1:]]
    def update(m,a):
        pts=[(1-a)*p+a*q for p,q in zip(start,end)]
        edges=[VMobject(color=TAN,stroke_width=5).set_points_as_corners(p) for p in pts]
        core=VMobject(stroke_width=0,fill_color=CORE,fill_opacity=.28)
        core.set_points_as_corners(np.concatenate([pts[0],pts[1][::-1],pts[0][:1]]))
        m.become(VGroup(core,*edges))
    return UpdateFromAlphaFunc(mob,update)


def budded_membrane(cx=0):
    def edge(offset):
        def p(x,y): return np.array([cx+x,y+offset,0])
        m=VMobject(color=TAN,stroke_width=5)
        m.start_new_path(np.array([-6.2,offset,0]))
        m.add_line_to(p(-.3,0))
        m.add_cubic_bezier_curve_to(p(-.3,-.6),p(-1.25,-.35),p(-1.25,-1.45))
        m.add_cubic_bezier_curve_to(p(-1.25,-2.85),p(1.25,-2.85),p(1.25,-1.45))
        m.add_cubic_bezier_curve_to(p(1.25,-.35),p(.3,-.6),p(.3,0))
        m.add_line_to(np.array([6.2,offset,0]))
        return m
    return membrane_edges(edge(.13),edge(-.13))


def vesicle(x,y,r=.9):
    return VGroup(Circle(radius=r,color=TAN,stroke_width=5,fill_color=CORE,fill_opacity=.13),
                  Circle(radius=r-.13,color=TAN,stroke_width=2)).move_to([x,y,0])


def bacterium(x,y):
    # Plain capsule, no organelles or molecular detail.
    return RoundedRectangle(width=1.9,height=1.0,corner_radius=.45,color=WHITE,
                            stroke_width=3,fill_color=WHITE,fill_opacity=.16).move_to([x,y,0])


def vesicle_world():
    return VGroup(membrane(x1=6.2),label("OUTSIDE",-5.2,2.95,28),
                  label("INSIDE",-5.2,-2.75,28),label("schematic",5.1,-3.35,28))


class S09VesiclesEndo(SpokenScene):
    def construct(self):
        world=vesicle_world()
        tiny=channel(-4.65,ORANGE,"Na⁺")
        tiny[0].scale(.65)
        tiny[1].scale(.65)
        cargo=bacterium(0,1.6)
        self.add(world,tiny,cargo)
        self.at("Some loads are too big")
        self.play(cargo.animate.move_to([0,1.05,0]),run_time=1.6)
        self.at("whole bacteria")
        name=label("bacterium",2.8,1.25,30,WHITE)
        self.play(FadeIn(name),run_time=.5)
        self.at("Cells carry them")
        self.play(FadeOut(name),FadeOut(tiny),reshape_bilayer(world[0],folded_membrane(depth=.9)),
                  cargo.animate.move_to([0,-.15,0]),run_time=1.1)
        self.at("membrane sacs")
        self.play(reshape_bilayer(world[0],folded_membrane(depth=2.2)),
                  cargo.animate.move_to([0,-.85,0]),run_time=1.2)
        self.at("the membrane folds inward")
        self.play(reshape_bilayer(world[0],budded_membrane()),
                  cargo.animate.move_to([0,-1.45,0]),run_time=1.35)
        self.at("pinches off inside")
        sac=vesicle(0,-1.75,1.18)
        self.play(reshape_bilayer(world[0],membrane(x1=6.2)),FadeIn(sac),
                  cargo.animate.move_to([0,-1.75,0]),run_time=.85)
        energy=stamp("costs energy",3.7,-1.25,GOLD,28)
        title=label("endocytosis",0,2.9,34,PURPLE)
        self.play(FadeIn(energy),FadeIn(title),run_time=.4)
        self.play(Indicate(energy,color=GOLD,scale_factor=1.035),run_time=.4)
        self.at("White blood cells engulf bacteria")
        sub=label("white blood cell\nengulfing bacterium",3.8,1.45,28)
        self.play(FadeIn(sub),run_time=.6)
        self.finish()


class S10VesiclesExo(SpokenScene):
    def construct(self):
        world=vesicle_world()
        old_sac=vesicle(0,-1.75,1.18)
        old_cargo=bacterium(0,-1.75)
        old_title=label("endocytosis",0,2.9,34,PURPLE)
        old_energy=stamp("costs energy",3.7,-1.25,GOLD,28)
        old_sub=label("white blood cell\nengulfing bacterium",3.8,1.45,28)
        self.add(world,old_sac,old_cargo,old_title,old_energy,old_sub)
        sac=vesicle(2.8,-1.6,1.05)
        cargo=VGroup(*[ion(2.8+dx,-1.6+dy,WHITE,.20)
                      for dx,dy in ((-.3,.2),(.28,.18),(-.2,-.25),(.25,-.25))])
        self.at("In exocytosis")
        self.play(FadeOut(old_sac),FadeOut(old_cargo),FadeOut(old_title),
                  FadeOut(old_energy),FadeOut(old_sub),run_time=.25)
        self.play(FadeIn(sac),FadeIn(cargo),run_time=.35)
        self.at("an internal vesicle moves")
        self.play(sac.animate.shift(UP*.19),cargo.animate.shift(UP*.19),run_time=1.25)
        self.at("fuses")
        self.play(FadeOut(sac),reshape_bilayer(world[0],folded_membrane(cx=2.8,depth=2.1,opening=1.15)),run_time=.75)
        self.at("releases its cargo outside")
        self.play(*[m.animate.move_to([x,y,0]) for m,(x,y) in zip(cargo,((1.7,1.4),(3.1,2.05),(4.2,1.3),(2.6,1.0)))],
                  reshape_bilayer(world[0],membrane(x1=6.2)),run_time=1.35)
        title=label("exocytosis",0,2.9,34,PURPLE)
        energy=stamp("costs energy",2.8,-1.7,GOLD,28)
        self.play(FadeIn(title),FadeIn(energy),run_time=.5)
        self.at("Cells secrete protein hormones")
        name=label("protein hormones\nand enzymes",-2.8,1.5,30,WHITE)
        self.play(FadeIn(name),run_time=.55)
        self.at("Endocytosis and exocytosis")
        other=vesicle(-2.8,-1.75,.85)
        other_cargo=bacterium(-2.8,-1.75).scale(.6)
        self.play(FadeOut(name),run_time=.2)
        self.play(FadeIn(other),FadeIn(other_cargo),
                  FadeIn(label("endocytosis",-2.8,1.1,28,PURPLE)),run_time=.4)
        banner=label("vesicle transport always costs energy",0,-3.15,30,GOLD)
        self.play(FadeIn(banner),run_time=.6)
        self.at("even toward a lower concentration")
        self.play(Indicate(energy,color=GOLD,scale_factor=1.045),run_time=.65)
        self.at("Active transport is defined")
        self.play(FadeOut(energy),run_time=.2)
        self.play(FadeIn(stamp("direct energy input",2.8,-1.7,GOLD,30)),run_time=.4)
        self.finish()


class S11Idea(SpokenScene):
    def construct(self):
        w=World(full=True)
        marks=charge_marks()
        sac1=vesicle(2.6,-1.65,.68)
        bacter=bacterium(2.6,-1.65).scale(.48)
        sac2=vesicle(5,-1.65,.68)
        dots=VGroup(*[ion(5+dx,-1.65+dy,WHITE,.1) for dx,dy in ((-.22,.12),(.22,.12),(0,-.22))])
        w.k.remove(*list(w.k[6:9]))
        mini_meter=VGroup(Arc(radius=.48,start_angle=0,angle=PI,color=WHITE)
                         .move_arc_center_to([-.15,-1.65,0]),
                         Line([-.15,-1.65,0],[.23,-1.4,0],color=WHITE,stroke_width=4),
                         label("inside −",-.15,-2.3,28,WHITE))
        endo=label("endocytosis",2.6,1.85,28,PURPLE)
        exo=label("exocytosis",5.1,1.85,28,PURPLE)
        # Membrane and familiar motifs appear before their recap sentences.
        self.add(w.all,sac1,bacter,sac2,dots,endo,exo)
        self.at("So paying uphill completes")
        self.play(FadeIn(label("direct energy",3.85,2.95,30,GOLD)),run_time=.6)
        self.at("Pushing ions against their gradients")
        up=Arrow([-1.55,-1.3,0],[-1.55,1.3,0],color=GOLD,buff=0)
        self.play(GrowArrow(up),run_time=.6)
        self.at("moving bulk loads in vesicles")
        self.play(sac1.animate.shift(DOWN*.25),bacter.animate.shift(DOWN*.25),
                  sac2.animate.shift(UP*.35),dots.animate.shift(UP*.35),run_time=1.0)
        self.at("both demand direct energy")
        costs=label("costs energy",3.85,-2.85,28,GOLD)
        self.play(FadeIn(costs),run_time=.5)
        self.at("The pump spends")
        token=atp(-2.5,-2.5)
        self.play(FadeIn(token),run_time=.35)
        self.play(token.animate.move_to([-2.5,-1.15,0]),run_time=.65)
        self.play(FadeOut(token),Indicate(w.pump,color=GOLD,scale_factor=1.045),run_time=.5)
        self.at("Open channels")
        w.trickle(self,"k",.85)
        self.play(FadeOut(up),FadeIn(marks),FadeIn(mini_meter),run_time=.4)
        banner=label("uphill + vesicles: energy\ngradients → charge",0,-3.3,30)
        self.play(FadeOut(costs),FadeIn(banner),run_time=.5)
        self.finish()


class S12End(EndCard):
    LINE = "Uphill and bulk transport cost energy;\npump gradients keep membranes charged."
