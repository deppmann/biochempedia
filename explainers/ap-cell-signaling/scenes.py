"""Who Is Listening? — chapter 1.

The shared colour map is already in CHAPTERS.md. Plot, label and stamp use
ap-chi-square's affine-coordinate house helpers. Quorum curves join the exact
lesson table entries (no fitted or hand-drawn curves). All biology is schematic.
"""
from bp_style import *
from bp_parts import countdown

ORANGE = "#F29E4C"
PURPLE = "#B58AE8"
LESSON_TITLE = "How Cells Signal: Distance, Receptors and Relays"
DENSITY = np.array([1, 4, 16, 32, 64, 120])
HOURS = np.array([0, 2, 4, 5, 6, 8])
FRESH = np.array([.2, .2, .4, 2, 45, 95])
CONDITIONED = np.array([.2, 40, 88, 94, 96, 96])


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width+.45, height=t.height+.34,
                         corner_radius=.12, stroke_color=color, stroke_width=2,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


def header(s):
    return label(s, 0, 3.22, 34)


def schematic():
    return label("schematic", -5.55, -3.4, 24)


class Plot:
    """Reference film's explicit affine data-to-scene transformation."""
    def __init__(self, box, xr, yr, xticks=(), yticks=()):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr
        self.parts = VGroup(
            Line(self.pt(xr[0], yr[0]), self.pt(xr[1], yr[0]), color=TEXT, stroke_width=2),
            Line(self.pt(xr[0], yr[0]), self.pt(xr[0], yr[1]), color=TEXT, stroke_width=2))
        for v, s in xticks:
            p = self.pt(v, yr[0])
            self.parts.add(Line(p, p+DOWN*.1, color=TEXT), T(s, 24).next_to(p, DOWN, buff=.16))
        for v, s in yticks:
            p = self.pt(xr[0], v)
            self.parts.add(Line(p, p+LEFT*.1, color=TEXT), T(s, 24).next_to(p, LEFT, buff=.16))

    def pt(self, x, y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0), 0.])


def curve(p, xs, ys, color=GREEN, dashed=False):
    pts = [p.pt(x, y) for x, y in zip(xs, ys)]
    lines = VGroup(*[(DashedLine(a, b, dash_length=.12, color=color, stroke_width=4)
                      if dashed else Line(a, b, color=color, stroke_width=4))
                     for a, b in zip(pts[:-1], pts[1:])])
    return VGroup(lines, VGroup(*[Dot(q, radius=.055, color=color) for q in pts]))


def light_plot(time=False):
    p = Plot((1.05, 6.1, -1.8, 1.85), (0, 8 if time else 120), (0, 100),
             xticks=[(0,"0"), (4,"4"), (8,"8")] if time else [(0,"0"),(60,"60"),(120,"120")],
             yticks=[(0,"0"),(100,"100")])
    p.parts.add(label("light per cell", 3.55, 2.32, 28),
                label("time (h)" if time else "cell density", 3.55, -2.55, 28),
                label("computed (simulated data)", 3.55, -3.26, 23))
    return p


class Culture:
    def __init__(self, n=24, on=False):
        self.wall = Polygon([-3.75,2.55,0],[-2.25,2.55,0],[-2.25,1.4,0],
                            [-.5,-2.3,0],[-.65,-2.55,0],[-5.35,-2.55,0],
                            [-5.5,-2.3,0],[-3.75,1.4,0],
                            stroke_color=TEXT, stroke_width=3,
                            fill_color=GOLD, fill_opacity=.025)
        self.surface = Line([-4.48,-.15,0],[-1.52,-.15,0], color=GOLD, stroke_opacity=.35)
        self.rods = VGroup()
        for i in range(n):
            row, col = divmod(i, 6)
            x = -3+(col-2.5)*(.72-.09*row)
            y = -2.18+row*.51
            r = RoundedRectangle(width=.33,height=.13,corner_radius=.06,
                                 stroke_color=GREEN if on else GREY,
                                 fill_color=GREEN if on else GREY,fill_opacity=1,stroke_width=1.5)
            r.rotate((i%3-1)*.35).move_to([x,y,0])
            self.rods.add(r)
        # Rods are a schematic population, not a count of the experimental data.
        self.haze = VGroup(*[Dot([-3+((i%8)-3.5)*(.54-.05*(i//8)), -2.33+(i//8)*.43,0],
                                 radius=.035, color=GOLD).set_opacity(.25)
                             for i in range(40)])
        self.all = VGroup(self.wall, self.surface, self.haze, self.rods)


def drift(mobs, amplitude=.045):
    # Tiny closed oscillations keep the subject alive without changing a claim.
    for i, m in enumerate(mobs):
        origin = m.get_center().copy()
        phase = i*.73
        m.age = 0
        def update(m, dt, origin=origin, phase=phase):
            m.age += dt
            m.move_to(origin + amplitude*np.array([np.sin(.6*m.age+phase)-np.sin(phase),
                                                   np.cos(.5*m.age+phase)-np.cos(phase),0]))
        m.add_updater(update)


def gauge(level=.4):
    rail = Line([3.3,-2.05,0],[3.3,1.9,0],color=TEXT,stroke_width=5)
    threshold = DashedLine([2.4,1.02,0],[4.2,1.02,0],color=GOLD,dash_length=.12)
    needle = Triangle(color=GOLD,fill_opacity=1).scale(.18).rotate(-PI/2)
    needle.move_to([2.95,-2.05+3.95*level,0])
    group = VGroup(rail,threshold,needle,label("threshold",4.9,1.5,28,GOLD),
                   label("signal level",3.5,2.45,30),label("schematic",3.5,-2.6,24))
    return group, needle


def cup(x, y, scale=1, angle=0):
    # A block with a square binding pocket; explicitly a protein cartoon.
    g = VGroup(Line([-.28,.25,0],[-.28,-.18,0]),
               Line([-.28,-.18,0],[.28,-.18,0]),
               Line([.28,-.18,0],[.28,.25,0]),
               Line([0,-.18,0],[0,-.5,0])).set_stroke(TEAL,7)
    return g.scale(scale).rotate(angle).move_to([x,y,0])


def ligand(x,y,side=.25):
    return Square(side_length=side, color=GOLD, fill_opacity=1,stroke_width=1).move_to([x,y,0])


def body_cell(x, y=-.75, r=1.3):
    return Circle(r, color=TEXT,stroke_width=3,fill_color=GREY,fill_opacity=.08).move_to([x,y,0])


def vessel():
    return VGroup(Line([-6.3,2.8,0],[6.3,2.8,0],color=TEXT,stroke_width=3),
                  Line([-6.3,1.35,0],[6.3,1.35,0],color=TEXT,stroke_width=3),
                  Arrow([-5.7,2.55,0],[-4.1,2.55,0],buff=0,color=TEXT,stroke_width=2))


def blood_world(question=False):
    cells = VGroup(*[body_cell(x) for x in (-4,0,4)])
    dots = VGroup(*[ligand(-5.9+i*.84,1.85+(i%2)*.3,.17) for i in range(15)])
    # The same ligand reaches every tissue; no receptor is visible in the question.
    wash = VGroup(*[ligand(x+dx,.8,.18) for x in (-4,0,4) for dx in (-.55,.55)])
    names = VGroup(*[label(s,x,-2.35,28) for x,s in zip((-4,0,4),("liver cell","heart cell","other cell"))])
    badges = VGroup(*[label("?",x,-.75,48) for x in (-4,0,4)])
    top = label("epinephrine" if question else "hormone in blood",0,3.24,30,GOLD)
    return VGroup(vessel(),cells,dots,wash,names,badges,top,schematic())


def predict_card():
    return label("Predict: blood brings epinephrine to all three.\nWhich answer?",0,-3.25,30)


def distance_icon(kind,x,y,scale=1):
    a = Circle(.65,color=TEXT,fill_color=GREY,fill_opacity=.1).move_to([-.65 if kind==0 else -1.0,0,0])
    b = Circle(.65,color=TEXT,fill_color=GREY,fill_opacity=.1).move_to([.65 if kind==0 else 1.0,0,0])
    if kind==0:
        c = VGroup(ligand(-.1,0,.16),cup(.15,0,.45,PI/2))
    elif kind==1:
        c = VGroup(*[Dot([dx,0,0],radius=.045,color=GOLD) for dx in (-.25,0,.25)])
    else:
        a.move_to([-1,-.45,0]); b.move_to([1,-.45,0])
        c = VGroup(Line([-1.6,.6,0],[1.6,.6,0],color=TEXT),
                   Line([-1.6,.25,0],[1.6,.25,0],color=TEXT),
                   *[Dot([dx,.43,0],radius=.05,color=GOLD) for dx in (-1,-.5,0,.5,1)])
    return VGroup(a,b,c).scale(scale).move_to([x,y,0])


class S00Title(TitleCard):
    TITLE = "Who Is Listening?"
    LESSON = LESSON_TITLE

    def construct(self):
        c = Culture(6)
        c.all.scale(.63).move_to([-4.7,-.1,0])
        drift(c.rods)
        self.add(c.all,schematic())
        title=label(self.TITLE,1.45,.55,48)
        lesson=label("How Cells Signal:\nDistance, Receptors and Relays",1.45,-.65,26)
        brand=label(SITE_NAME,1.45,1.65,24,TEAL)
        self.play(FadeIn(title),FadeIn(lesson),FadeIn(brand),run_time=.6)
        self.finish()


class S01Question(SpokenScene):
    def construct(self):
        c=Culture(6); drift(c.haze)
        self.add(c.all,schematic())
        count=label("cells: 6",-3,2.95,30)
        self.at("In fresh broth")
        self.play(FadeIn(count),run_time=.4)
        self.at("divide rapidly")
        c12=Culture(12)
        self.play(Transform(c.rods,c12.rods),Transform(count,label("cells: 12",-3,2.95,30)),run_time=.8)
        self.at("yet the flask stays dark")
        dark=label("still dark",3.25,.2,36,GREY)
        self.play(FadeIn(dark),run_time=.4)
        self.at("Once crowded")
        self.play(Transform(c.rods,Culture(24).rods),Transform(count,label("cells: 24",-3,2.95,30)),run_time=.75)
        self.at("suddenly glows")
        self.play(c.rods.animate.set_color(GREEN),FadeOut(dark),c.wall.animate.set_fill(GREEN,.1),run_time=.6)
        self.at("How does a single cell know")
        self.play(FadeIn(label("How does one cell\nknow the crowd\nis big?",3.3,.1,36)),run_time=.5)
        self.finish()


class S02QuorumHaze(SpokenScene):
    def construct(self):
        c=Culture(6); g,needle=gauge(.15)
        self.add(c.wall,c.surface,c.rods,schematic(),g)
        self.at("Each Vibrio fischeri cell")
        self.play(FadeIn(c.haze),run_time=.6)
        drift(c.haze,.1)
        self.at("steadily leaks")
        leaks=VGroup(*[Dot(r.get_center(),radius=.05,color=GOLD) for r in c.rods])
        self.add(leaks)
        self.play(*[d.animate.shift(UP*(.35+.08*(i%3))+RIGHT*.12) for i,d in enumerate(leaks)],run_time=.7)
        self.play(FadeOut(leaks),run_time=.2)
        self.at("chemical signal")
        name=label("chemical signal",-3,3.1,30,GOLD)
        self.play(FadeIn(name),run_time=.4)
        self.at("When cells are few")
        self.play(c.haze.animate.set_opacity(.17),needle.animate.move_to([2.95,-1.35,0]),run_time=.8)
        self.at("that signal drifts away")
        self.play(c.haze.animate.set_opacity(.09),run_time=1)
        self.at("As the crowd grows")
        c.haze.clear_updaters(recursive=True)
        self.play(Transform(c.rods,Culture(24).rods),c.haze.animate.set_opacity(.8),
                  needle.animate.move_to([2.95,1.0,0]),run_time=1.5)
        self.finish()


class S03SwitchOn(SpokenScene):
    def construct(self):
        c=Culture(24); c.haze.set_opacity(.8); g,needle=gauge(.77)
        self.add(c.all,g,schematic())
        self.at("Past that threshold")
        self.play(needle.animate.shift(UP*.35),run_time=.6)
        self.at("the cells switch on")
        self.play(c.rods.animate.set_color(GREEN),c.wall.animate.set_fill(GREEN,.1),run_time=.6)
        self.at("luciferase")
        on=label("luciferase on",-3,.12,28,GREEN)
        self.play(FadeIn(on),run_time=.4)
        self.at("The whole flask lights up together")
        p=light_plot(); line=curve(p,DENSITY,FRESH)
        band=Rectangle(width=p.pt(64,0)[0]-p.pt(32,0)[0],height=3.65,
                       stroke_width=0,fill_color=GOLD,fill_opacity=.09).move_to((p.pt(32,0)+p.pt(64,100))/2)
        bounds=VGroup(*[DashedLine(p.pt(x,0),p.pt(x,100),color=GOLD,stroke_opacity=.65) for x in (32,64)])
        self.play(FadeOut(g),run_time=.35)
        self.play(FadeIn(p.parts),FadeIn(band),Create(bounds),Create(line),run_time=1.4)
        self.at("quorum sensing")
        self.play(FadeIn(label("quorum sensing",-3,2.96,32,GOLD)),run_time=.4)
        self.finish()


class S04Conditioned(SpokenScene):
    def construct(self):
        c=Culture(24,True); c.haze.set_opacity(.8)
        p=light_plot(time=True); fresh=curve(p,HOURS,FRESH)
        self.add(c.all,p.parts,fresh,schematic())
        self.at("In 1970")
        citation=label("Nealson, Platt & Hastings · 1970",0,3.3,27)
        self.play(FadeIn(citation),run_time=.5)
        self.at("linked this sudden burst")
        self.play(c.haze.animate.set_opacity(1),run_time=.5)
        self.at("Filter every cell out")
        # The filter retains the rods; only the signal-bearing liquid is transferred.
        donor=VGroup(c.wall,c.surface,c.haze,c.rods)
        self.play(donor.animate.scale(.48).move_to([-4.8,1.05,0]),run_time=.6)
        mesh=VGroup(*[Line([-5.85+i*.27,-.43,0],[-5.85+i*.27,-.82,0],color=TEXT) for i in range(9)],
                    Line([-5.95,-.62,0],[-3.6,-.62,0],color=TEXT))
        self.play(Create(mesh),FadeOut(c.rods),run_time=.55)
        self.at("and add that cell")
        receiver=Culture(6)
        receiver.all.scale(.5).move_to([-2.0,-1.35,0])
        self.play(FadeIn(receiver.all),run_time=.35)
        pour=VGroup(*[Dot([-4.8+i*.35,-.95-i*.055,0],radius=.06,color=GOLD) for i in range(8)])
        self.play(LaggedStart(*[FadeIn(d) for d in pour],lag_ratio=.12),run_time=.65)
        medium=label("cell-free liquid",-3,2.5,28,GOLD)
        self.play(FadeIn(medium),run_time=.35)
        self.at("They glow early")
        early=curve(p,HOURS,CONDITIONED,dashed=True)
        self.play(receiver.rods.animate.set_color(GREEN),receiver.wall.animate.set_fill(GREEN,.12),
                  Create(early),FadeOut(pour),run_time=.9)
        self.play(FadeIn(label("conditioned\nat 0 h",2.15,1.1,26,GREEN)),
                  FadeIn(label("fresh",5.35,-1.4,26,GREEN)),run_time=.4)
        self.at("so a chemical dissolved")
        self.play(Indicate(medium,color=GOLD,scale_factor=1.04),run_time=.65)
        self.finish()


class S05ThreeDistances(SpokenScene):
    def construct(self):
        c=Culture(24,True); self.add(c.all,schematic())
        self.at("Bacteria prove single cells can talk")
        self.play(Indicate(c.rods,color=GREEN,scale_factor=1.03),run_time=.7)
        self.at("Across multicellular bodies")
        icons=VGroup(*[distance_icon(k,x,.1,1.1) for k,x in enumerate((-4.3,0,4.3))])
        self.play(c.all.animate.scale(.32).move_to([0,.1,0]),run_time=.55)
        self.play(FadeOut(c.all),FadeIn(icons),run_time=.55)
        self.at("three scales of distance")
        names=VGroup(*[label(s,x,1.95,28) for x,s in zip((-4.3,0,4.3),("direct contact","local","long distance"))])
        self.play(FadeIn(names),run_time=.55)
        self.at("How far a signal must travel")
        self.play(GrowArrow(Arrow([-6,-1.9,0],[6,-1.9,0],buff=0,color=TEXT)),
                  FadeIn(label("distance",0,-2.5,30)),run_time=.7)
        self.finish()


class S06Contact(SpokenScene):
    def construct(self):
        a=body_cell(-2.3,.1,2.1); b=body_cell(2.3,.1,2.1)
        self.add(a,b,schematic(),header("direct contact"))
        self.at("At zero distance")
        self.play(a.animate.shift(RIGHT*.2),b.animate.shift(LEFT*.2),run_time=.8)
        self.at("two cells touch directly")
        self.play(Indicate(VGroup(a,b),scale_factor=1.01,color=TEXT),run_time=.7)
        self.at("Surface proteins")
        protein=ligand(-.27,.1,.3); receptor=cup(.2,.1,1,PI/2)
        self.play(FadeIn(protein),Create(receptor),run_time=.6)
        self.at("bind receptors")
        self.play(protein.animate.shift(RIGHT*.22),run_time=.55)
        self.at("Immune cells use direct contact")
        names=VGroup(label("antigen-\npresenting cell",-2.4,-.4,28),label("helper T cell",2.5,-.4,30))
        self.play(FadeIn(names),run_time=.5)
        self.at("activating helper T cells")
        self.play(b.animate.set_fill(GREEN,.2),run_time=.6)
        self.at("or destroying infected cells")
        self.play(FadeOut(names[0]),FadeIn(label("killer T cell",-2.4,-.4,30)),
                  Transform(names[1],label("infected cell",2.5,-.4,30)),b.animate.set_fill(GREY,.07),run_time=.65)
        self.finish()


class S07Local(SpokenScene):
    def construct(self):
        a=body_cell(-2.1,.4,1.85); b=body_cell(2.1,.4,1.85)
        self.add(a,b,schematic(),header("local signalling"))
        self.at("Over a short distance")
        self.play(a.animate.shift(LEFT*.4),b.animate.shift(RIGHT*.4),run_time=.7)
        receptor=cup(.62,.4,.8,PI/2)
        self.at("a cell releases a local regulator")
        particles=VGroup(*[ligand(-.8,.1+i*.3,.13) for i in range(3)])
        self.play(FadeIn(particles),Create(receptor),run_time=.5)
        self.play(particles.animate.shift(RIGHT*1.25),run_time=.8)
        self.at("A nerve cell")
        terminal=RoundedRectangle(width=3.5,height=3.4,corner_radius=.75,color=TEXT,fill_color=GREY,fill_opacity=.08).move_to([-2.5,.4,0])
        self.play(Transform(a,terminal),FadeIn(label("nerve terminal",-2.5,1.3,28)),run_time=.5)
        self.at("releases a neurotransmitter")
        self.play(particles.animate.shift(LEFT*1.25),run_time=.15)
        self.play(particles.animate.shift(RIGHT*1.25),run_time=.75)
        self.at("across a tiny synapse gap")
        self.play(b.animate.set_fill(GREEN,.16),FadeIn(label("synapse",0,-1.8,28,GOLD)),run_time=.55)
        self.at("Bacterial quorum sensing")
        bacteria=VGroup(*[RoundedRectangle(width=.3,height=.12,corner_radius=.05,color=GREEN,fill_opacity=1).move_to([-5.2+i*.45,-2.7,0]) for i in range(3)])
        self.play(FadeIn(bacteria),FadeIn(label("quorum sensing",-2.3,-2.7,26)),run_time=.4)
        self.at("and plant immune signals")
        leaf=Ellipse(width=.9,height=.4,color=TEXT,fill_opacity=.05).rotate(.3).move_to([2,-2.7,0])
        self.play(FadeIn(leaf),FadeIn(label("plant immunity",4.2,-2.7,26)),
                  FadeIn(VGroup(*[Dot([1.8+i*.2,-2.7,0],radius=.04,color=GOLD) for i in range(3)])),run_time=.5)
        self.finish()


class S08LongDistance(SpokenScene):
    def construct(self):
        w=blood_world(); w[5].set_opacity(0)
        self.add(w[0],w[1],w[4],w[7])
        gland=stamp("gland",-4.7,3.3,TEXT,28)
        self.at("For distant organs")
        self.play(FadeIn(gland),run_time=.5)
        self.at("glands release hormones")
        self.play(FadeIn(w[2]),run_time=.65)
        self.at("into the bloodstream")
        self.play(FadeOut(gland),FadeIn(w[6]),run_time=.5)
        drift(w[2],.1)
        self.at("Blood sweeps a hormone")
        # A visible travelling packet, while the vessel is continuously populated.
        packet=ligand(-5.8,2.1,.24)
        self.play(FadeIn(packet),run_time=.15)
        self.play(packet.animate.move_to([5.8,2.1,0]),run_time=1.1,rate_func=linear)
        self.at("almost every tissue")
        self.play(FadeIn(w[3]),FadeOut(packet),run_time=.5)
        self.at("within about a minute")
        timing=label("about a minute",0,-3.1,30)
        self.play(FadeIn(timing),run_time=.5)
        self.at("Now comes the puzzle of specificity")
        w[5].set_opacity(1)
        self.play(FadeOut(timing),FadeIn(w[5]),run_time=.5)
        self.finish()


class S09Question(SpokenScene):
    def construct(self):
        w=blood_world(True); self.add(w)
        self.at("Epinephrine rides the blood")
        # Movement settles at the exact deterministic frame rebuilt by s10.
        packet=ligand(-5.8,2.1,.2); self.add(packet)
        self.play(packet.animate.move_to([5.8,2.1,0]),run_time=1.4,rate_func=linear)
        self.play(FadeOut(packet),run_time=.2)
        self.at("liver cells")
        self.play(Indicate(w[4][0],color=GOLD,scale_factor=1.03),run_time=.45)
        self.at("heart cells")
        self.play(Indicate(w[4][1],color=GOLD,scale_factor=1.03),run_time=.45)
        self.at("many other cell types")
        self.play(Indicate(w[4][2],color=GOLD,scale_factor=1.03),run_time=.45)
        self.at("Each is bathed in the same hormone")
        self.play(Indicate(w[3],color=GOLD,scale_factor=1.05),run_time=.7)
        self.at("Which cells actually answer")
        # Move the schematic tag so it cannot touch the two-line question.
        self.remove(w[7])
        self.play(FadeIn(predict_card()),run_time=.5)
        self.finish()


class S10Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        w=blood_world(True)
        self.add(*list(w)[:7],predict_card())
        ring,run=countdown(5,center=[6.0,-3.0,0])
        self.add(ring); self.play(run)


class S11Reveal(SpokenScene):
    def construct(self):
        w=blood_world(True); self.add(*list(w)[:7],predict_card())
        receptors=VGroup(cup(-4,.56),cup(0,.56))
        self.at("Only the cells carrying")
        self.play(FadeOut(w[5]),FadeOut(self.mobjects[-1]),Create(receptors),run_time=.7)
        bound=VGroup(ligand(-4,.73),ligand(0,.73))
        self.at("a matching receptor")
        self.play(FadeIn(bound),w[1][0].animate.set_fill(GREEN,.2),w[1][1].animate.set_fill(GREEN,.2),run_time=.6)
        self.at("A chemical signal is only a message")
        idea=label("A message needs a matching receptor.",0,-3.12,32,TEAL)
        self.play(FadeIn(idea),run_time=.5)
        self.at("Its ligand")
        # Magnify a single pocket without hiding the carried scene under it.
        self.play(FadeOut(w),FadeOut(receptors),FadeOut(bound),FadeOut(idea),run_time=.35)
        membrane=VGroup(Rectangle(width=11.8,height=2.0,stroke_width=0,fill_color=GREY,fill_opacity=.07).move_to([0,-2,0]),
                        Line([-5.9,-1,0],[5.9,-1,0],color=TEXT,stroke_width=4))
        big=cup(-1.7,.75,4.5)
        lig=ligand(-1.7,2.6,2.3)
        self.play(Create(membrane),Create(big),FadeIn(lig),FadeIn(schematic()),run_time=.55)
        self.at("forms a shaped pocket")
        self.play(lig.animate.move_to([-1.7,1.68,0]),run_time=.7)
        self.at("that fits one specific ligand")
        name=label("ligand-binding\ndomain",2.6,1.2,30,TEAL)
        self.play(Indicate(VGroup(*list(big)[:3]),color=TEAL,scale_factor=1.03),run_time=.6)
        self.play(FadeIn(name),run_time=.4)
        self.at("Cells without that receptor")
        self.play(FadeOut(VGroup(membrane,big,lig,name)),run_time=.3)
        self.clear()
        w2=blood_world(True); w2[5].set_opacity(0)
        w2[1][0].set_fill(GREEN,.2); w2[1][1].set_fill(GREEN,.2)
        self.add(w2,receptors,bound)
        self.play(w2[1][2].animate.set_stroke(GREY).set_fill(GREY,.05),
                  FadeIn(label("no receptor: ignored",4,-3.05,28,GREY)),run_time=.5)
        self.finish()


class S12ThreeStages(SpokenScene):
    def construct(self):
        cell=body_cell(-1.5,-.05,2.65)
        receptor=cup(-1.5,2.45,1.5); lig=ligand(-1.5,3.1,.38)
        self.add(cell,receptor,lig,schematic())
        self.at("Once a ligand binds")
        self.play(lig.animate.move_to([-1.5,2.65,0]),run_time=.65)
        self.at("a signal transduction pathway")
        self.play(cell.animate.set_fill(TEAL,.04),run_time=.5)
        self.at("Reception happens")
        rec=label("1. reception",3.4,2.25,32,TEAL)
        self.play(FadeIn(rec),run_time=.45)
        self.at("Transduction converts")
        relay=VGroup(Arrow([-1.5,1.8,0],[-1.5,.8,0],buff=0,color=ORANGE,stroke_width=7),
                     RoundedRectangle(width=1.65,height=.65,corner_radius=.13,color=ORANGE,fill_opacity=.18).move_to([-1.5,.3,0]),
                     Arrow([-1.5,-.2,0],[-1.5,-1.05,0],buff=0,color=ORANGE,stroke_width=7))
        self.play(LaggedStart(*[Create(m) for m in relay],lag_ratio=.25),run_time=.9)
        self.play(FadeIn(label("2. transduction",3.4,.3,32,ORANGE)),run_time=.4)
        self.at("Response is what")
        response=stamp("cellular action",-1.5,-1.65,GREEN,30)
        self.play(FadeIn(response),run_time=.5)
        self.play(FadeIn(label("3. response",3.4,-1.7,32,GREEN)),run_time=.4)
        self.finish()


class S13DifferentResponses(SpokenScene):
    def construct(self):
        w=blood_world(True); w[5].set_opacity(0)
        w[7].move_to([-5.5,3.24,0])
        receptors=VGroup(cup(-4,.56),cup(0,.56))
        self.add(w,receptors,ligand(-4,.73),ligand(0,.73))
        self.at("Even when two cells both answer")
        self.play(w[1][0].animate.set_fill(GREEN,.12),w[1][1].animate.set_fill(GREEN,.12),run_time=.7)
        self.at("the same ligand can trigger different responses")
        routes=VGroup(*[Arrow([x,.14,0],[x,-.5,0],color=ORANGE,buff=0,stroke_width=5) for x in (-4,0)])
        self.play(Create(routes),run_time=.7)
        granules=VGroup(*[Square(.19,color=GREEN,fill_opacity=1).move_to([-4+(i%3-1)*.23,-1.05+(i//3)*.23,0]) for i in range(6)])
        self.at("Epinephrine tells liver cells")
        self.play(FadeIn(granules),run_time=.5)
        self.at("to break down glycogen")
        self.play(*[m.animate.shift(np.array([(i%3-1)*.27,(-1 if i<3 else 1)*.25,0])) for i,m in enumerate(granules)],
                  FadeIn(label("break down\nglycogen",-4,-3.07,28,GREEN)),run_time=.7)
        self.at("yet makes heart cells beat harder")
        beat=VGroup(Line([-.65,-1.15,0],[-.2,-1.15,0]),Line([-.2,-1.15,0],[0,-.55,0]),
                    Line([0,-.55,0],[.2,-1.45,0]),Line([.2,-1.45,0],[.35,-1.15,0]),
                    Line([.35,-1.15,0],[.65,-1.15,0])).set_stroke(GREEN,5)
        self.play(Create(beat),FadeIn(label("beat harder",0,-3.07,28,GREEN)),run_time=.5)
        self.play(beat.animate.scale(1.15),rate_func=there_and_back,run_time=.7)
        self.at("Different internal machinery")
        self.play(Indicate(routes,color=ORANGE,scale_factor=1.08),
                  FadeIn(label("ignored",4,-3.07,28,GREY)),run_time=.8)
        self.finish()


class S14Idea(SpokenScene):
    def construct(self):
        icons=VGroup(*[distance_icon(i,x,1.65,.9) for i,x in enumerate((-4.3,0,4.3))])
        self.add(icons,schematic())
        self.at("Signals travel by direct touch")
        names=VGroup(label("direct touch",-4.3,2.9,28),label("local gaps",0,2.9,28),label("blood",4.3,2.9,28))
        self.play(FadeIn(names[0]),run_time=.4)
        self.at("across local gaps")
        self.play(FadeIn(names[1]),run_time=.4)
        self.at("or through the blood")
        self.play(FadeIn(names[2]),run_time=.4)
        self.at("Yet the signal never carries its meaning alone")
        receptor=cup(-4,-.95,1.5); lig=ligand(-4,.0,.35)
        self.play(Create(receptor),FadeIn(lig),run_time=.6)
        self.at("The receptor")
        self.play(lig.animate.move_to([-4,-.7,0]),run_time=.5)
        self.at("and the machinery wired behind it")
        relay=Arrow([-3.1,-1.1,0],[-.4,-1.1,0],color=ORANGE,buff=0,stroke_width=6)
        response=stamp("response",2.1,-1.1,GREEN,34)
        self.play(GrowArrow(relay),FadeIn(response),run_time=.7)
        self.at("always decide who answers and how")
        self.play(FadeIn(label("The receptor decides who answers.",0,-2.75,34,TEAL)),run_time=.6)
        self.finish()


class S15End(EndCard):
    LINE = "The receptor, not the signal, decides who answers."
