"""When the Brakes Fail — chapter 2.

The shared geometry is Cycle: centre (-4.35, 0), radius 2.20, clockwise;
G1/S/G2/M at 55/-35/-115/170 degrees; gates at 20/-145/140.
Use these exact anchors in chapter 1. Colours are the existing CHAPTERS.md map.
Plot is the affine helper from ap-chi-square/scenes.py; all lab bars and the
pooled chi-square are computed below from the supplied simulated counts.
Everything biological is a labelled schematic, never a molecular structure.
"""
from bp_style import *
import math

WHITE = "#FFFFFF"
BLUE = "#5B9BD5"
GREEN = "#4CAF78"
RED = "#E05A5A"
ORANGE = "#E8833A"
PURPLE = "#A87BD6"
TEAL = "#3FB8C0"
GOLD = "#D4A843"
C = np.array([-4.35, 0., 0.])
R = 2.20
CONTROL = np.array([358, 19, 11, 3, 9])
POISON = np.array([310, 23, 67, 0, 0])
MITOTIC = np.array([CONTROL[1:].sum(), POISON[1:].sum()])
TOTALS = np.array([CONTROL.sum(), POISON.sum()])
INDEX = 100 * MITOTIC / TOTALS
OBSERVED = np.array([[CONTROL[0], MITOTIC[0]], [POISON[0], MITOTIC[1]]])
EXPECTED = np.outer(OBSERVED.sum(axis=1), OBSERVED.sum(axis=0)) / OBSERVED.sum()
CHI2 = float(((OBSERVED - EXPECTED) ** 2 / EXPECTED).sum())


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    box = RoundedRectangle(width=t.width + .42, height=t.height + .32,
                           corner_radius=.12, color=color, stroke_width=2,
                           fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(box, t)


def lines(ss, x, y, size=32, color=TEXT, buff=.18):
    return VGroup(*[T(s, size, color) for s in ss]).arrange(DOWN, buff=buff).move_to([x,y,0])


def breathe(m, amount=.012):
    # A living cartoon gently changes size; labels stay still and fully opaque.
    m._breath_t, m._breath_s = 0., 1.
    def update(q, dt):
        q._breath_t += dt
        s = 1 + amount * math.sin(q._breath_t * 1.2)
        q.scale(s / q._breath_s)
        q._breath_s = s
    m.add_updater(update)
    return m


def chromosomes(broken=False, color=WHITE):
    if broken:
        return VGroup(*[Line([x, y-.12, 0], [x+.07,y+.10,0],
                            color=RED, stroke_width=5)
                        for x,y in [(-.28,.19),(.13,.22),(-.15,-.24),(.26,-.20)]])
    return VGroup(*[Line([x,-.30,0], [x+.10,.30,0],color=color,stroke_width=5)
                    for x in [-.24,.16]])


def cell(x=0, y=0, r=.65, broken=False, color=WHITE, yeast=False, bud=False):
    g = VGroup()
    g.membrane = Ellipse(width=2*r, height=2.14*r, color=color, stroke_width=3,
                         fill_color=color, fill_opacity=.045)
    g.dna = chromosomes(broken, color).scale(r*.68)
    g.add(g.membrane,g.dna)
    if yeast or bud:
        g.bud = Ellipse(width=r*.82, height=r*.94, color=color, stroke_width=3,
                        fill_color=BG, fill_opacity=1).move_to([r*.95,r*.62,0])
        g.add(g.bud)
    return g.move_to([x,y,0])


class Cycle(VGroup):
    """Shared left 40%; all stage and gate coordinates remain fixed."""
    def __init__(self, broken=False, clamped=False, dim=False, marker=-126, **kw):
        super().__init__(**kw)
        self.ring = Circle(R, color=WHITE, stroke_width=3.5).move_to(C)
        self.add(self.ring)
        for a in [90, 0, -90, 180]:
            p = self.pt(a)
            tangent = np.array([math.sin(a*DEGREES), -math.cos(a*DEGREES),0])
            self.add(Triangle(color=WHITE, fill_opacity=1,stroke_width=0)
                     .scale(.075).rotate((a-180)*DEGREES).move_to(p))
        for s,a in [("G1",55),("S",-35),("G2",-115),("M",170)]:
            p=self.pt(a,1.72 if s == "M" else 2.55)
            self.add(label(s,p[0],p[1],30))
        self.gates = VGroup()
        for i,a in enumerate([20,-145,140]):
            p=self.pt(a)
            gate=self.gate(i==1 and broken).rotate(a*DEGREES).move_to(p)
            self.gates.add(gate)
        self.add(self.gates)
        self.add(Line(self.pt(140)+RIGHT*.16,[-5.30,1.42,0],color=GREEN,stroke_width=2),
                 label("Spindle",-4.38,1.42,28,GREEN))
        # G0 exits the G1 region, above the M label and away from the ring.
        self.add(Arrow(self.pt(91),[-5.72,2.72,0],buff=.10,color=WHITE,stroke_width=2.5,
                       max_tip_length_to_length_ratio=.15),label("G0",-6.10,2.80,28))
        self.live=breathe(cell(*C[:2],r=.85))
        self.marker=Dot(self.pt(marker),radius=.105,color=WHITE).set_z_index(3)
        self.add(self.live,self.marker,label("Cell cycle",-4.35,3.25,32),
                 label("schematic",-4.35,-3.45,28))
        self.clamp = self.make_clamp()
        if clamped:
            self.add(self.clamp)
        if dim:
            # Dim only the drawing, never labels.
            self.ring.set_stroke(opacity=.32)
            self.live.set_stroke(opacity=.32).set_fill(opacity=.015)
        self.add(Line([-1.55,-3.45,0],[-1.55,3.45,0],color=WHITE,stroke_width=1).set_opacity(.18))

    @staticmethod
    def pt(a, radius=R):
        return C + radius*np.array([math.cos(a*DEGREES),math.sin(a*DEGREES),0])

    @staticmethod
    def gate(broken=False):
        if broken:
            return VGroup(Line([-.03,-.32,0],[.03,-.07,0],color=RED,stroke_width=9),
                          Line([.14,.07,0],[.24,.31,0],color=RED,stroke_width=9))
        return VGroup(Line([0,-.34,0],[0,.34,0],color=GREEN,stroke_width=9))

    def make_clamp(self):
        p=self.pt(-145)
        clamp=VGroup(Line([-.38,-.38,0],[-.38,.38,0],color=RED,stroke_width=5),
                     Line([-.38,-.38,0],[.14,-.38,0],color=RED,stroke_width=5),
                     Line([-.38,.38,0],[.14,.38,0],color=RED,stroke_width=5))
        clamp.rotate(-145*DEGREES).move_to(p+LEFT*.12)
        return VGroup(clamp,label("microtubule poison",-4.35,-2.85,28,RED))

    def break_gate(self,scene,i=1):
        a=[20,-145,140][i]
        scene.play(Transform(self.gates[i],self.gate(True).rotate(a*DEGREES).move_to(self.pt(a))),run_time=.5)

    def pass_gate(self,scene,start=-128,end=-167):
        scene.play(MoveAlongPath(self.marker,Arc(radius=R,start_angle=start*DEGREES,
                   angle=(end-start)*DEGREES).shift(C)),run_time=.7,rate_func=linear)


def clock(x,y,r=.45):
    face=Circle(r,color=TEXT,stroke_width=2.5).move_to([x,y,0])
    hand=Line([x,y,0],[x,y+r*.75,0],color=TEXT,stroke_width=3)
    return VGroup(face,hand,Dot([x,y,0],radius=.045,color=TEXT))


class Plot:
    """Reference film's affine axes; height is always derived from data."""
    def __init__(self,box,xr,yr,yticks=()):
        self.x0,self.x1,self.y0,self.y1=box
        self.xr,self.yr=xr,yr
        self.parts=VGroup(Line(self.pt(xr[0],yr[0]),self.pt(xr[1],yr[0]),color=TEXT,stroke_width=2),
                          Line(self.pt(xr[0],yr[0]),self.pt(xr[0],yr[1]),color=TEXT,stroke_width=2))
        for v,s in yticks:
            p=self.pt(xr[0],v)
            self.parts.add(Line(p,p+LEFT*.09,color=TEXT),T(s,28).next_to(p,LEFT,buff=.14))
    def pt(self,x,y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0),0.])


def repair_world():
    ring=Cycle(broken=True,clamped=True)
    ring.live.clear_updaters()
    repair=stamp("repair gene?",.55,2.65)
    brake=stamp("brake gene?",4.65,2.65)
    yeast=cell(2.45,.3,r=1.25,broken=True,yeast=True)
    held=label("rad9 mutant",2.35,1.88,32,RED)
    clk=clock(5.55,.25,.5)
    hours=label("G2 hold • hours",4.55,-1.03,28,RED)
    question=lines(["Predict: if RAD9 is", "a repair gene, does", "holding allow repair?"],2.65,-2.28,32)
    tag=label("schematic",2.65,-3.4,28)
    return ring,repair,brake,yeast,held,clk,hours,question,tag


def accelerator():
    # Pedal, two homologous gene copies, and a forward-drive arrow.
    pedal=VGroup(Line([.5,-.15,0],[.5,1.65,0],color=ORANGE,stroke_width=7),
                 RoundedRectangle(width=1.7,height=.65,corner_radius=.12,color=ORANGE,
                 fill_color=ORANGE,fill_opacity=.2).rotate(-.35).move_to([.7,1.65,0]))
    bars=VGroup(*[RoundedRectangle(width=3.3,height=.82,corner_radius=.1,
                         color=ORANGE,fill_color=ORANGE,fill_opacity=.14).move_to([3.9,y,0])
                         for y in [1.65,.20]])
    return pedal,bars


def root_field(x=2.65,y=2.15,treated=False,zoom=False):
    """Schematic field, not a sample used to compute the lab counts."""
    g=VGroup()
    n=5 if zoom else 12
    for j in range(n):
        col=j%(5 if zoom else 6); row=j//(5 if zoom else 6)
        xx=x+(col-(2 if zoom else 2.5))*(1.10 if zoom else .72)
        yy=y-row*.73
        frame=RoundedRectangle(width=.86 if zoom else .61,height=1.18 if zoom else .67,corner_radius=.08,
                               color=WHITE,stroke_width=1.8,fill_color=WHITE,fill_opacity=.035).move_to([xx,yy,0])
        if zoom or (j in ([2,8,10] if treated else [2])):
            content=VGroup(*[Line([xx+q,yy-(.35 if zoom else .15),0],[xx+q+.04,yy+(.35 if zoom else .15),0],color=WHITE,stroke_width=3)
                            for q in [-.17,0,.17]])
        else:
            content=Circle(.13,color=WHITE,stroke_width=2).move_to([xx,yy,0])
        g.add(VGroup(frame,content))
    return g


def index_bars(large=False):
    p=Plot((.0,6.25,-2.3,1.35 if large else .25),(0,1),(0,25),[(0,"0"),(25,"25%")])
    bars,nums,names=VGroup(),VGroup(),VGroup()
    for i,(x,v,col) in enumerate(zip([1.65,4.9],INDEX,[WHITE,RED])):
        top=p.pt(0,v)[1]
        b=Rectangle(width=1.25,height=top-p.y0,color=col,fill_color=col,fill_opacity=.64,
                    stroke_width=2).move_to([x,(top+p.y0)/2,0])
        bars.add(b)
        nums.add(label(f"{MITOTIC[i]}/{TOTALS[i]} = {v:.1f}%",x,top+.35,28,col))
        names.add(label(["Control (water)","Spindle poison"][i],x,-2.7,28,col))
    return p.parts,bars,nums,names


class S00Title(TitleCard):
    TITLE="When the Brakes Fail"
    LESSON="Checkpoints, Cyclins and Cancer"
    def construct(self):
        ring=Cycle()
        self.add(ring)
        title=lines(["When the", "Brakes Fail"],2.65,.55,48)
        lesson=lines(["CHECKPOINTS, CYCLINS", "AND CANCER"],2.65,2.5,28)
        yeast=VGroup(cell(.4,-1.8,r=.53,yeast=True),cell(4.95,-1.85,r=.6,yeast=True))
        for c in yeast: breathe(c)
        self.add(yeast,lesson,title,Line([1.45,-.7,0],[3.85,-.7,0],color=GOLD,stroke_width=4),
                 label(SITE_NAME,2.65,-3.15,28,TEAL))
        self.wait(2)


class S01Question(SpokenScene):
    def construct(self):
        ring=Cycle()
        main=breathe(cell(2.65,.25,r=2.15))
        self.add(ring,main,label("schematic",2.65,-3.25,28))
        self.at("checkpoints held")
        self.play(Indicate(ring.gates,color=GREEN,scale_factor=1.08),run_time=.65)
        self.at("loses one of those breaks")
        ring.break_gate(self)
        ring.pass_gate(self)
        self.at("What happens to a cell")
        self.play(FadeOut(main),run_time=.25)
        q=lines(["What happens if", "a cell cannot wait?"],2.65,.25,40)
        self.play(FadeIn(q,shift=UP*.12),run_time=.5)
        self.finish()


class S02YeastXray(SpokenScene):
    def construct(self):
        ring=Cycle()
        normal=cell(.3,1.3,r=.68,yeast=True)
        mutant=cell(.3,-1.3,r=.68,yeast=True)
        top=label("normal yeast",2.7,2.35,30,GREEN)
        bottom=label("rad9 mutant",2.7,-.28,30,RED)
        self.add(ring,normal,mutant,top,bottom,
                 label("Weinert & Hartwell, 1988",2.65,3.15,28),label("schematic",2.65,-3.25,28))
        self.at("exposed budding yeast")
        rays=VGroup(*[VMobject(color=RED,stroke_width=4).set_points_as_corners(
            [[x,y+.85,0],[x-.15,y+.5,0],[x+.12,y+.45,0],[x-.15,y+.1,0]])
            for x,y in [(.3,1.8),(.3,-.85)]])
        self.play(Create(rays),run_time=.45)
        self.at("X rays")
        self.play(Transform(normal.dna,chromosomes(True).scale(.68*.68).move_to(normal.dna)),
                  Transform(mutant.dna,chromosomes(True).scale(.68*.68).move_to(mutant.dna)),
                  FadeOut(rays),run_time=.5)
        self.at("Normal cells hit in G2")
        clk=clock(2.8,1.3)
        self.play(FadeIn(clk),run_time=.4)
        self.at("paused at that gate")
        self.play(Rotate(clk[1],-PI,about_point=clk[0].get_center()),run_time=.8)
        self.at("then divided again")
        healthy=VGroup(cell(3.0,1.3,r=.68,yeast=True),cell(5.6,1.3,r=.68,yeast=True))
        self.play(FadeOut(clk),Transform(normal.dna,chromosomes().scale(.68*.68).move_to(normal.dna)),
                  FadeIn(healthy),run_time=.65)
        self.at("Heavier damage")
        wait=label("wait scales with damage",3.,.20,28,GREEN)
        self.play(FadeIn(wait),run_time=.4)
        self.at("Mutant rad9 cells")
        ring.break_gate(self)
        self.at("did not wait")
        ring.pass_gate(self)
        doomed=VGroup(cell(2.9,-1.3,r=.68,broken=True,yeast=True),
                      cell(5.5,-1.3,r=.68,broken=True,yeast=True))
        self.at("kept dividing with broken chromosomes")
        self.play(LaggedStart(*[FadeIn(c,shift=RIGHT*.15) for c in doomed],lag_ratio=.5),run_time=1.0)
        self.at("and died")
        self.play(VGroup(mutant,doomed).animate.set_opacity(.18),run_time=.5)
        self.add(label("keep dividing, then die",3,-2.5,30,RED))
        self.finish()


class S03RescueQuestion(SpokenScene):
    def construct(self):
        ring,repair,brake,yeast,held,clk,hours,q,tag=repair_world()
        ring.remove(ring.clamp)
        breathe(yeast)
        self.add(ring,yeast,held,tag)
        self.at("Two explanations fit")
        self.play(FadeIn(repair),run_time=.4)
        self.at("or maybe it controls")
        self.play(FadeIn(brake),run_time=.4)
        # The clamp is introduced when the external experimental hold is spoken.
        self.at("Researchers held irradiated")
        self.play(FadeIn(ring.clamp),FadeIn(clk),run_time=.5)
        self.add(hours)
        self.at("with a microtubule poison")
        self.play(Rotate(clk[1],-TAU,about_point=clk[0].get_center()),run_time=1.5)
        # Standardise its final orientation for the exact still in the next scene.
        self.remove(clk)
        self.add(clock(5.55,.25,.5))
        self.at("If RAD9 were a repair gene")
        yeast.clear_updaters()
        yeast.become(cell(2.45,.3,r=1.25,broken=True,yeast=True))
        self.play(FadeIn(q),run_time=.5)
        self.finish()


class S04Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.add(*repair_world())
        # Explicit task instruction: a genuinely still, five-second thinking pause.
        self.wait(5)


class S05RescueReveal(SpokenScene):
    def construct(self):
        ring,repair,brake,yeast,held,clk,hours,q,tag=repair_world()
        self.add(ring,repair,brake,yeast,held,clk,hours,q,tag)
        breathe(yeast)
        self.at("Now")  # ASR writes the spoken 'No' as 'Now'.
        cross=Cross(repair,stroke_color=RED,stroke_width=4)
        cross.layout_ok={"covered", "straddle"}  # intentional hypothesis strike-through
        self.play(FadeOut(q),Create(cross),run_time=.4)
        no=lines(["No — missing repair enzymes", "cannot fix DNA"],2.65,-2.3,30,RED)
        self.play(FadeIn(no),run_time=.4)
        self.at("Yet the held RAD9 cells")
        self.play(FadeOut(no),run_time=.25)
        self.at("repaired their DNI efficiently")
        self.play(Transform(yeast.dna,chromosomes().scale(1.25*.68).move_to(yeast.dna)),run_time=1.0)
        efficient=label("repaired efficiently",2.65,-1.9,32,GREEN)
        self.play(FadeIn(efficient),run_time=.4)
        self.at("The defect was in weighting")
        self.play(FadeOut(ring.clamp),FadeOut(clk),FadeOut(hours),run_time=.4)
        newbud=cell(5.4,.15,r=.6,yeast=True)
        self.play(FadeIn(newbud,shift=RIGHT*.2),run_time=.65)
        self.at("A year later")
        self.play(FadeOut(repair),FadeOut(cross),FadeOut(brake),run_time=.3)
        badge=lines(["RAD9 controls the wait", "a checkpoint • 1989"],2.65,3.0,32,GREEN)
        self.at("timing controls checkpoints")
        self.play(FadeIn(badge),run_time=.45)
        self.finish()


class S06CancerAcc(SpokenScene):
    def construct(self):
        ring=Cycle(marker=34)
        tissue=VGroup(*[cell(.2+(j%4)*1.55,1.4-(j//4)*1.6,r=.61) for j in range(8)])
        self.add(ring,tissue,label("human tissue • schematic",2.65,3.15,28))
        self.at("Cancer cells divide out of turn")
        self.play(tissue[1].animate.set_color(RED),tissue[5].animate.set_color(RED),run_time=.6)
        self.at("A pro to oncogene")
        self.play(FadeOut(tissue),run_time=.3)
        pedal,bars=accelerator()
        self.play(FadeIn(pedal),FadeIn(bars),run_time=.55)
        name=label("proto-oncogene",3.9,2.55,32,ORANGE)
        self.add(name,label("two gene copies",3.9,-.60,28))
        signal=Arrow([1.,-.7,0],[1.,.5,0],buff=.05,color=ORANGE,stroke_width=6)
        siglabel=label("growth signal",1.,-1.2,28,ORANGE)
        self.at("normally promotes division")
        self.play(GrowArrow(signal),FadeIn(siglabel),Rotate(pedal,-.2,about_point=[.5,-.15,0]),run_time=.6)
        self.at("A mutation jamming it")
        self.play(FadeOut(name),FadeOut(signal),FadeOut(siglabel),run_time=.3)
        name2=label("oncogene",3.9,2.55,32,ORANGE)
        jam=stamp("stuck accelerator",2.65,-1.35,ORANGE,32)
        self.play(bars[0].animate.set_fill(ORANGE,opacity=.85),
                  Rotate(pedal,-.4,about_point=[.5,-.15,0]),FadeIn(name2),run_time=.6)
        self.at("Like a stuck accelerator")
        self.play(FadeIn(jam),run_time=.4)
        self.at("one altered copy usually")
        self.play(FadeIn(label("one altered copy usually pushes",2.65,-2.4,28,ORANGE)),run_time=.45)
        self.at("without normal signals")
        self.add(label("without normal signals",2.65,-3.25,28))
        self.play(MoveAlongPath(ring.marker,Arc(radius=R,start_angle=34*DEGREES,
                         angle=-90*DEGREES).shift(C)),run_time=.9,rate_func=linear)
        self.finish()


class S07CancerBrake(SpokenScene):
    def construct(self):
        ring=Cycle(marker=34)
        self.add(ring,label("schematic",2.65,-3.35,28))
        # Carried accelerator icon, compact and clear above the new brake system.
        acc=stamp("stuck accelerator",2.65,2.8,ORANGE,30)
        self.add(acc)
        bars=VGroup(*[RoundedRectangle(width=.70,height=1.5,corner_radius=.12,
                         color=GREEN,fill_color=GREEN,fill_opacity=.16,stroke_width=5)
                         .move_to([x,.95,0]) for x in [1.7,3.6]])
        names=label("tumour-suppressor gene",2.65,2.0,30,GREEN)
        stop=Line([.3,.15,0],[5.,.15,0],color=GREEN,stroke_width=8)
        self.at("A tumor suppressor gene")
        self.play(Create(bars),Create(stop),run_time=.6)
        guarded=cell(2.65,-1.75,r=.65)
        self.add(names,guarded)
        self.at("Like twin break lines")
        self.play(Indicate(bars,color=GREEN),run_time=.55)
        self.at("one working copy usually holds")
        self.play(bars[0].animate.set_color(RED),run_time=.45)
        holds=label("one working copy usually holds",2.65,-.6,28,GREEN)
        self.add(holds)
        self.at("normally both copies must fail")
        self.play(FadeOut(holds),bars[1].animate.set_color(RED),stop.animate.set_color(RED),run_time=.4)
        ring.break_gate(self,0)
        both=label("usually both copies fail",2.65,-.6,30,RED)
        self.add(both)
        self.at("One change rarely makes a tumor")
        self.play(FadeOut(acc),FadeOut(guarded),run_time=.3)
        self.at("Most cancers need several hits")
        chain=VGroup(*[cell(x,-1.8,r=.44,color=WHITE if i<2 else RED) for i,x in enumerate([.25,2.25,4.25,5.6])])
        hits=VGroup(*[Dot([x,-1.1,0],radius=.12,color=col) for x,col in [(2.25,ORANGE),(4.25,RED),(5.6,RED)]])
        self.play(LaggedStart(*[FadeIn(c) for c in chain],lag_ratio=.25),run_time=.8)
        self.at("combining stuck accelerators")
        self.play(LaggedStart(*[GrowFromCenter(d) for d in hits],lag_ratio=.4),run_time=.8)
        cluster=VGroup(cell(5.75,-1.5,r=.33,color=RED),cell(6.1,-1.95,r=.33,color=RED),
                       cell(5.5,-2.15,r=.33,color=RED))
        self.play(FadeIn(cluster),run_time=.4)
        self.add(label("tumour: usually several hits",2.65,-2.85,30,RED))
        self.finish()


class S08IdeaMid(SpokenScene):
    def construct(self):
        ring=Cycle(marker=-128)
        ring.live.dna.become(chromosomes(True).scale(.85*.68).move_to(ring.live.dna))
        self.add(ring,label("schematic",2.65,-3.3,28))
        damage=cell(.0,1.05,r=.78,broken=True)
        self.add(damage)
        intact=label("intact checkpoints",2.65,2.85,32,GREEN)
        self.at("Severe D NI damage")
        self.play(FadeIn(intact),run_time=.45)
        callout=lines(["damage + intact brakes", "≠ cancer"],2.65,-2.4,32)
        self.at("does not directly turn")
        self.play(FadeIn(callout),run_time=.5)
        self.at("When controls work")
        fork=VGroup(Arrow([.8,1.05,0],[2.4,1.85,0],color=GREEN,buff=.1),
                    Arrow([.8,1.05,0],[2.4,.25,0],color=PURPLE,buff=.1))
        self.play(Create(fork),run_time=.5)
        self.at("normally stops division")
        stop=lines(["permanent stop", "exits the cycle"],4.25,1.85,28,GREEN)
        self.play(FadeIn(stop),run_time=.45)
        self.at("or triggers apoptosis")
        death=lines(["apoptosis", "programmed cell death"],4.15,.25,28,PURPLE)
        self.play(FadeIn(death),run_time=.5)
        self.at("Cancer arises when")
        broken=label("broken controls",1.0,-1.0,30,RED)
        daughters=VGroup(cell(3.1,-1.0,r=.45,broken=True),cell(4.25,-1.0,r=.45,broken=True))
        self.play(FadeIn(broken),FadeIn(daughters),run_time=.5)
        ring.break_gate(self)
        self.at("pass damage on")
        self.play(FadeIn(label("cancer",5.6,-1.,30,RED)),run_time=.4)
        self.finish()


class S09Apoptosis(SpokenScene):
    def construct(self):
        ring=Cycle(dim=True)
        apo=cell(.65,.35,r=1.4,color=PURPLE)
        self.add(ring,apo,label("apoptosis: orderly",.65,2.6,30,PURPLE),label("schematic",2.65,-3.25,28))
        nec=cell(4.85,.35,r=1.0,color=RED)
        self.at("The damaged cell shrinks")
        self.play(apo.animate.scale(.67),run_time=1.0)
        self.at("fragments its nucleus")
        packets=VGroup(*[Circle(.16,color=PURPLE,fill_color=PURPLE,fill_opacity=.5)
                              .move_to([x,y,0]) for x,y in [(.32,.6),(.94,.45),(.6,-.05)]])
        self.play(Transform(apo.dna,packets),run_time=.7)
        self.at("forms surface blebs")
        # A single closed contour: lobes are part of the sealed membrane.
        sealed=ParametricFunction(lambda t: np.array([.65+(.78+.08*math.cos(5*t))*math.cos(t),
                                      .35+(.78+.08*math.cos(5*t))*math.sin(t),0]),
                                      t_range=[0,TAU],color=PURPLE,stroke_width=3)
        self.play(Transform(apo.membrane,sealed),run_time=.8)
        sealedlabel=label("membrane stays sealed",.65,-1.3,28,PURPLE)
        self.at("membrane stays sealed until late")
        self.play(FadeIn(sealedlabel),run_time=.4)
        self.at("Neighboring cells engulf")
        neighbour=cell(.65,-1.8,r=.5,color=WHITE)
        self.play(FadeOut(sealedlabel),FadeIn(neighbour),run_time=.3)
        self.play(neighbour.animate.scale(2.3).move_to(apo),run_time=1.3)
        self.at("neatly packaged pieces")
        self.play(apo.animate.scale(.35),run_time=.65)
        self.at("before anything leaks")
        self.play(FadeOut(apo),run_time=.45)
        self.add(label("engulfed cleanly",.65,-1.4,28,PURPLE))
        self.at("By contrast")
        self.play(FadeIn(nec),FadeIn(label("necrosis: messy",4.85,2.6,30,RED)),run_time=.5)
        self.at("necrosis swell")
        self.play(nec.animate.scale(1.25),run_time=.7)
        self.at("and burst")
        rim=VGroup(*[Arc(radius=1.25,start_angle=a,angle=.75,color=RED,stroke_width=3)
                     .move_arc_center_to([4.85,.35,0]) for a in [0,1.3,2.6,4.0,5.2]])
        specks=VGroup(*[Dot([4.85+1.55*math.cos(a),.35+1.55*math.sin(a),0],radius=.07,color=RED)
                           for a in np.linspace(0,TAU,9,endpoint=False)])
        self.play(FadeOut(nec),FadeIn(rim),GrowFromCenter(specks),run_time=.5)
        self.finish()


class S10RoottipHook(SpokenScene):
    def construct(self):
        ring=Cycle(marker=150)
        field=root_field()
        header=label("onion root tip • schematic",2.65,3.25,28)
        self.add(ring,field,header)
        self.at("Roots soaked in a spindle poison")
        self.play(Transform(field,root_field(treated=True)),run_time=.5)
        axes,bars,nums,names=index_bars()
        self.play(Create(axes),run_time=.5)
        self.at("show over double the control")
        self.play(LaggedStart(*[GrowFromEdge(b,DOWN) for b in bars],lag_ratio=.25),run_time=.8)
        self.play(FadeIn(nums),FadeIn(names),run_time=.4)
        tag=label("computed • simulated counts",2.65,-3.35,28)
        self.add(tag)
        self.at("A pooled test confirms")
        self.play(FadeOut(field),FadeOut(header),run_time=.25)
        bigger=index_bars(large=True)
        self.play(*[Transform(old,new) for old,new in zip((axes,bars,nums,names),bigger)],run_time=.65)
        stats=lines([f"pooled χ² = {CHI2:.2f} • df = 1", "p < 0.01 • reject null"],2.65,2.35,30)
        self.play(FadeIn(stats),run_time=.45)
        self.at("Did the poison make")
        self.play(FadeOut(stats),run_time=.25)
        self.play(FadeIn(label("Dividing faster?",2.65,2.1,40)),run_time=.4)
        self.finish()


class S11RoottipPhases(SpokenScene):
    def construct(self):
        ring=Cycle(marker=150)
        self.add(ring)
        field=root_field(treated=True)
        title=label("onion root tip • schematic",2.65,3.25,28)
        axes,bars,nums,names=index_bars(large=True)
        question=label("Dividing faster?",2.65,2.1,40)
        self.add(question,axes,bars,nums,names,label("computed • simulated counts",2.65,-3.35,28))
        self.at("stages inside mitosis")
        self.play(FadeOut(axes),FadeOut(bars),FadeOut(nums),FadeOut(names),FadeOut(question),run_time=.35)
        self.play(FadeIn(field),FadeIn(title),run_time=.4)
        self.at("Most treated cells in mitosis")
        self.play(Transform(field,root_field(y=2.0,zoom=True)),FadeOut(title),run_time=.65)
        mit=label("cells in mitosis • schematic",2.65,3.25,28)
        self.add(mit)
        # Two horizontal stacks share a scale of 0..100 cells. P/M/A/T order.
        stack=VGroup()
        phase_cols=[WHITE,RED,WHITE,WHITE]
        for row,counts in enumerate([CONTROL[1:],POISON[1:]]):
            y=.2-row*1.4
            x=.35
            for k,n in enumerate(counts):
                if n:
                    w=5.6*float(n)/100
                    rect=Rectangle(width=w,height=.65,color=BG,fill_color=RED if row == 1 and k == 1 else WHITE,
                                   fill_opacity=.65,stroke_width=2).move_to([x+w/2,y,0])
                    stack.add(rect)
                    x+=w
        detail=VGroup(label("Control: P19  M11  A3  T9",2.65,.76,28),
                      label("Poison: P23  M67  A0  T0",2.65,-.65,28,RED))
        self.at("are metaphase like")
        self.play(FadeIn(stack),FadeIn(detail),run_time=.5)
        zero=stamp("0 anaphase • 0 telophase",2.65,-2.0,RED,30)
        self.at("with none in anaphase or telophase")
        self.play(FadeIn(zero),run_time=.45)
        self.at("Without spindle fibers")
        # Enlarged chromosomes have no attachment fibres at all.
        self.play(Indicate(field,color=RED,scale_factor=1.03),run_time=.7)
        self.at("spindle checkpoint traps cells")
        queue=VGroup(*[Dot(Cycle.pt(a),radius=.10,color=WHITE) for a in [151,162,173]])
        self.play(FadeIn(queue),Indicate(ring.gates[2],color=GREEN),run_time=.7)
        self.at("More cells sit in mitosis")
        self.play(FadeOut(zero),run_time=.25)
        banner=lines(["More cells in mitosis", "because they are trapped"],2.65,-2.15,32)
        self.play(FadeIn(banner),run_time=.5)
        self.at("not because division sped up")
        self.play(FadeOut(banner),FadeOut(field),FadeOut(mit),run_time=.25)
        self.add(lines(["χ² flags a gap", "phase counts explain why"],2.65,2.25,30))
        final=lines(["More in mitosis", "≠ faster division"],2.65,-2.15,34)
        self.play(FadeIn(final),run_time=.45)
        # The count-to-explanation connection is spoken; the test result was carried in s10.
        self.finish()


class S12IdeaClose(SpokenScene):
    def construct(self):
        ring=Cycle(marker=150)
        self.add(ring,label("schematic recap",2.65,3.2,28))
        yeast=cell(.2,1.65,r=.65,yeast=True)
        badge=label("waiting enables repair",3.8,1.65,30,GREEN)
        warning=VGroup(stamp("stuck accelerator",.6,-.15,ORANGE),
                       stamp("lost brakes",4.,-.15,RED))
        engulf=VGroup(Circle(.57,color=WHITE,stroke_width=3).move_to([.2,-2.1,0]),
                      *[Circle(.12,color=PURPLE,fill_color=PURPLE,fill_opacity=.6)
                        .move_to([x,-2.1,0]) for x in [-.05,.25,.45]])
        arrest=VGroup(Line([2.3,-2.5,0],[2.3,-1.7,0],color=GREEN,stroke_width=8),
                      Dot([1.95,-2.1,0],radius=.13,color=WHITE))
        self.add(breathe(yeast),badge)
        self.at("Checkpoints keep damaged or unattached chromosomes")
        self.play(Indicate(ring.gates,color=GREEN,scale_factor=1.06),FadeIn(arrest),run_time=.65)
        self.at("Lose those breaks")
        self.play(FadeIn(warning),run_time=.5)
        self.at("can lead to cancer")
        self.play(FadeIn(label("cancer",2.65,-.95,30,RED)),run_time=.4)
        self.at("Keep them working")
        self.play(FadeIn(engulf),run_time=.5)
        self.at("apoptosis protects the organism")
        self.play(FadeIn(lines(["arrest or apoptosis", "protects the organism"],4.4,-2.25,28,PURPLE)),run_time=.45)
        self.finish()


class S13End(EndCard):
    LINE="Lose the brakes and damage spreads; checkpoints and apoptosis protect."
    def construct(self):
        ring=Cycle()
        mascot=hex_mascot(1.3).move_to([2.65,1.95,0])
        takeaway=lines(["Lose the brakes", "and damage spreads;", "checkpoints and apoptosis protect."],2.65,-.35,32)
        # Concept colours are shared with the whole film.
        takeaway[0].set_color(RED)
        takeaway[1].set_color(RED)
        concepts=T("checkpoints and apoptosis protect.",32,t2c={"checkpoints":GREEN,"apoptosis":PURPLE})
        concepts.move_to(takeaway[2])
        takeaway.remove(takeaway[2])
        takeaway.add(concepts)
        self.add(ring,mascot,takeaway,label(SITE_HOST,2.65,-2.75,28,TEAL))
        self.play(Rotate(mascot.arm,-.45,about_point=mascot.arm.get_start()),
                  run_time=.8,rate_func=there_and_back)
        self.wait(2.7)
