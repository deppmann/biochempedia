"""Chapter 2 — Diversity Is Insurance.

The affine Plot helper is reused from ap-chi-square/scenes.py. Colours follow
../CHAPTERS.md. Study endpoints are data, trends are explicitly qualitative.
The resilience line is evaluated from 1 - .99**n at every integer n. The final
population tracks are computed from a stated, schematic migration/drift model.
All organisms are cartoons; no chemical or molecular structures are drawn.
"""
from bp_style import *

ORANGE = "#F29E4C"
PURPLE = "#9A72D6"
WHITE = "#FFFFFF"
LX, RX = -4.65, 2.05
LOW = [BLUE, BLUE, BLUE, BLUE, BLUE, BLUE, BLUE, GOLD]
RICH = [GOLD, BLUE, PURPLE, TEAL, BLUE, GOLD, PURPLE, TEAL]


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width + .46, height=t.height + .36,
                         corner_radius=.13, stroke_color=color, stroke_width=2,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


class Plot:
    """Reference film's affine data-to-scene helper, with unscaled labels."""
    def __init__(self, box, xr, yr, xticks=(), yticks=()):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr
        self.parts = VGroup(
            Line(self.pt(xr[0], yr[0]), self.pt(xr[1], yr[0]), color=GREY, stroke_width=2),
            Line(self.pt(xr[0], yr[0]), self.pt(xr[0], yr[1]), color=GREY, stroke_width=2))
        for v, s in xticks:
            p = self.pt(v, yr[0])
            self.parts.add(Line(p, p + DOWN * .1, color=GREY),
                           T(s, 24).next_to(p, DOWN, buff=.16))
        for v, s in yticks:
            p = self.pt(xr[0], v)
            self.parts.add(Line(p, p + LEFT * .1, color=GREY),
                           T(s, 24).next_to(p, LEFT, buff=.16))

    def pt(self, x, y):
        return np.array([self.x0 + (x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0 + (y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0), 0.])


def header(s):
    return label(s, RX, 3.28, 34)


def divider():
    return Line([-2.48, -3.35, 0], [-2.48, 3.45, 0], color=GREY, stroke_opacity=.32)


def breathe(mob, amplitude=.045, speed=.9):
    """Very small, reversible schematic wind motion; labels remain still."""
    base = mob.copy()
    pivot = mob.get_bottom().copy()
    mob.wind_base = base
    mob.phase = 0.
    def sway(m, dt):
        m.phase += dt
        m.become(base.copy().rotate(amplitude*np.sin(speed*m.phase), about_point=pivot))
    mob.add_updater(sway)
    return mob


def bird(color=WHITE):
    body = Ellipse(width=.68, height=.43, color=color, fill_color=color, fill_opacity=.88)
    head = Circle(.16, color=color, fill_opacity=1).shift(RIGHT*.32+UP*.23)
    beak = Polygon([.44,.28,0],[.64,.21,0],[.44,.15,0], color=color, fill_opacity=1)
    wing = Arc(radius=.23, start_angle=.2, angle=2.5, color=BG, stroke_width=2).shift(LEFT*.04)
    feet = VGroup(Line([-.12,-.16,0],[-.12,-.36,0],color=color),
                  Line([.12,-.16,0],[.12,-.36,0],color=color))
    return VGroup(body, head, beak, wing, feet)


def nest(x, y, large=False, failed=False):
    scale = 1.85 if large else .68
    basket = VGroup(Arc(radius=.96, start_angle=PI, angle=PI, color=GOLD, stroke_width=5),
                    Line([-.96,0,0],[.96,0,0], color=GOLD, stroke_width=3))
    eggs, marks = VGroup(), VGroup()
    for xx in (-.56,0,.56):
        e = Ellipse(width=.39,height=.55,color=TEXT,fill_color=TEXT,fill_opacity=.9).move_to([xx,.12,0])
        eggs.add(e)
        marks.add(VGroup(Line([xx-.12,-.04,0],[xx+.12,.29,0],color=RED,stroke_width=4),
                         Line([xx-.12,.29,0],[xx+.12,-.04,0],color=RED,stroke_width=4)))
    base = VGroup(basket,eggs).scale(scale).move_to([x,y,0])
    # Use the identical transform for marks, even though their bounding box differs.
    marks.scale(scale).shift(base[1].get_center()-marks.get_center())
    g = VGroup(base)
    if failed:
        g.add(marks)
    g.marks = marks
    return g


def diversity(colors=LOW):
    beads = VGroup(*[Circle(.145,color=c,fill_color=c,fill_opacity=1).move_to([LX-1.4+.4*i,-2.14,0])
                      for i,c in enumerate(colors)])
    edge = RoundedRectangle(width=3.45,height=.64,corner_radius=.17,color=TEXT,stroke_width=1.7).move_to([LX,-2.14,0])
    g = VGroup(edge,beads,label("genetic diversity",LX,-2.81,28))
    g.beads = beads
    return g


def prairie(expanded=False, rich=False, failed=True, moving=True, ring=False):
    """Fixed geometry: all prairie scenes carry the same flock, nest and bar."""
    title = label("Illinois prairie",LX,3.20,28)
    tag = label("schematic",LX,2.68,24)
    patch = Ellipse(width=3.6 if expanded else 2.9,height=1.6,
                    color=GREEN,fill_color=GREEN,fill_opacity=.10,stroke_width=2).move_to([LX,.16,0])
    grass = VGroup()
    for i in range(9):
        x = LX-1.3+i*.325
        stalk = VGroup(Line([x,-.4,0],[x+.08,.78+(i%3)*.12,0],color=GREEN,stroke_width=2),
                       Line([x,-.05,0],[x-.14,.30,0],color=GREEN,stroke_width=2))
        grass.add(breathe(stalk, .055, .8+i*.03) if moving else stalk)
    flock = VGroup(*[bird().scale(.83).move_to([LX-.90+i*.9,.78+(i%2)*.35,0]) for i in range(3)])
    eggs = nest(LX,-.85,failed=failed)
    bar = diversity(RICH if rich else LOW)
    enclosure = Ellipse(width=3.9,height=3.7,color=WHITE,stroke_width=2).move_to([LX,.16,0])
    g = VGroup(title,tag,patch,grass,flock,eggs,bar)
    if ring:
        g.add(enclosure)
    g.patch,g.grass,g.flock,g.eggs,g.bar,g.ring = patch,grass,flock,eggs,bar,enclosure
    return g


def question():
    return VGroup(label("Predict",RX,1.5,32,TEAL),
                  label("Would more grassland alone",RX,.50,35),
                  label("restore hatching?",RX,-.35,40),
                  label("No new birds arrive",RX,-1.55,28))


def prediction_world(moving=True):
    w = prairie(expanded=True,ring=True,moving=moving)
    return VGroup(w,divider(),question(),header("Protect more grassland?"))


def study_timeline():
    """Only the measured endpoints: no invented numerical decline curve."""
    axis = Line([-1.35,-.65,0],[6.1,-.65,0],color=TEXT,stroke_width=2)
    dates = VGroup(label("1962",-1.15,-1.12,28),label("1994",5.85,-1.12,28))
    endpoints = VGroup(label("about 2,000",-.15,1.82,36,WHITE),
                       label("under 50",4.85,.48,36,WHITE))
    dots = VGroup(Dot([-1.05,1.06,0],radius=.10,color=WHITE),Dot([5.8,-.34,0],radius=.10,color=WHITE))
    # The connection is a direction arrow, not a sampled or interpolated curve.
    decline = Arrow([-.65,.99,0],[5.35,-.25,0],color=WHITE,buff=0,stroke_width=4)
    foot = VGroup(label("Study endpoints; direction only",RX,-1.81,26),
                  label("Westemeier et al., 1998",RX,-3.03,24),
                  label("Mussmann et al., 2017",RX,-3.45,24))
    return VGroup(axis,dates,endpoints,dots,decline,foot)


def recovery_timeline():
    line = Line([-1.25,-.30,0],[6.1,-.30,0],color=TEXT,stroke_width=2)
    x92 = RX
    # Schematic chronology: recovery follows the 1992 translocations; no dated curve.
    marker = Line([x92,-.53,0],[x92,.42,0],color=GREEN,stroke_width=4)
    g = VGroup(line,label("1962",-1.15,-.84,26), label("later",5.6,-.84,26),
               marker,label("Translocations begin",RX,2.12,32,GREEN),
               label("1992",RX,1.37,36,GREEN),
               label("Schematic timeline · direction only",RX,-2.61,25))
    arrow = Arrow([RX+.30,.02,0],[5.8,1.26,0],color=GREEN,buff=0,stroke_width=5)
    return g,arrow


def pool(colors, x, y):
    bowl = Arc(radius=1.05,start_angle=PI,angle=PI,color=TEXT,stroke_width=2).move_to([x,y-.2,0])
    beads = VGroup(*[Dot([x-.67+(i%5)*.335,y-.15-(i//5)*.32,0],radius=.12,color=c) for i,c in enumerate(colors)])
    return VGroup(bowl,beads)


def stalk(color=BLUE):
    stem = Line([0,-.67,0],[0,.64,0],color=color,stroke_width=4)
    leaves=VGroup(Polygon([0,-.18,0],[-.44,.12,0],[-.30,.26,0],color=color,fill_opacity=.9),
                  Polygon([0,.10,0],[.43,.43,0],[.28,.50,0],color=color,fill_opacity=.9))
    cob=Ellipse(width=.18,height=.46,color=color,fill_opacity=1).move_to([.10,.26,0])
    return VGroup(stem,leaves,cob)


def field(y, mixed=False, moving=True, failed=False):
    colors = [BLUE,GOLD,PURPLE,TEAL,BLUE,GOLD] if mixed else [BLUE]*6
    plants=VGroup()
    for i,c in enumerate(colors):
        st=stalk(c).move_to([-6.15+i*.56,y,0]).scale(.65)
        if failed and c!=GOLD:
            st.rotate(-1.15,about_point=st.get_bottom()).set_opacity(.45)
        elif moving:
            breathe(st,.045,.9+i*.04)
        plants.add(st)
    base = Line([-6.4,y-.55,0],[-2.85,y-.55,0],color=GREEN,stroke_width=2)
    beads = VGroup(*[Dot([-6.13+i*.56,y-.89,0],radius=.10,color=c) for i,c in enumerate(colors)])
    return VGroup(plants,base,beads)


def crop_world(failed=False):
    top=field(1.48,moving=True,failed=failed)
    bottom=field(-.90,mixed=True,moving=True,failed=failed)
    g=VGroup(label("Maize fields",LX,3.2,30),label("schematic",LX,2.7,24),
             top,bottom,label("uniform clones",LX,2.24,28,BLUE),
             label("genetically mixed",LX,-.05,28),
             label("Illustrative model",LX,-2.65,25),label("not field data",LX,-3.10,25))
    g.top,g.bottom = top,bottom
    return g


def resilience():
    p=Plot((-1.05,5.97,-1.86,1.92),(0,500),(0,1),
           xticks=[(0,"0"),(100,"100"),(500,"500")],yticks=[(0,"0"),(.5,"0.5"),(1,"1.0")])
    axes=VGroup(p.parts,label("Chance at least one resists",RX,2.53,28),
                label("Population size, n",RX,-2.66,28))
    curve=VMobject(color=TEAL,stroke_width=5).set_points_as_corners([p.pt(n,1-.99**n) for n in range(501)])
    pts=VGroup(*[Dot(p.pt(n,1-.99**n),radius=.075,color=TEAL) for n in (10,100,500)])
    vals=VGroup(label("10 → 10%",.62,-1.17,25,TEAL),label("100 → 63%",1.9,.02,25,TEAL),
                label("500 → 99%",4.42,1.28,25,TEAL))
    eq=label("1 − 0.99^n",RX,3.23,34,TEAL,True)
    model=label("Computed model · 1% independent chance each",RX,-3.31,23)
    return axes,curve,pts,vals,eq,model


def mouse():
    body=Ellipse(width=.86,height=.40,fill_color="#393D49",fill_opacity=1,color=WHITE,stroke_width=1.5)
    head=Circle(.20,fill_color="#393D49",fill_opacity=1,color=WHITE,stroke_width=1.5).shift(RIGHT*.42+UP*.06)
    ear=Circle(.10,color=WHITE,fill_color="#393D49",fill_opacity=1,stroke_width=1.5).shift(RIGHT*.35+UP*.26)
    tail=ArcBetweenPoints([-.42,0,0],[-.91,.20,0],angle=-1.8,color=WHITE,stroke_width=2)
    return VGroup(body,head,ear,tail,Dot([.51,.10,0],radius=.022,color=WHITE))


def habitats():
    g=VGroup(label("Same dark fur",LX,3.2,30),label("schematic",LX,2.68,24))
    for y,c,txt in [(1.45,"#242733","Dark lava rock"),(-.68,"#D6C5A0","Pale sand")]:
        terrain=RoundedRectangle(width=3.6,height=1.12,corner_radius=.16,color=c,fill_color=c,fill_opacity=1).move_to([LX,y,0])
        m=mouse().move_to([LX,y+.05,0])
        g.add(terrain,m,label(txt,LX,y-.84,27))
    g.add(diversity(RICH))
    return g


def dish(x,y):
    rim=Circle(.85,color=WHITE,stroke_width=2,fill_color=BLUE,fill_opacity=.035).move_to([x,y,0])
    cells=VGroup(*[RoundedRectangle(width=.33,height=.15,corner_radius=.07,color=ORANGE,
                                     fill_color=ORANGE,fill_opacity=.85,stroke_width=1.5).rotate(i*.8)
                    .move_to([x+dx,y+dy,0]) for i,(dx,dy) in enumerate([(-.36,.20),(.16,.38),(.35,-.12),(-.23,-.28)])])
    for i,cell in enumerate(cells):
        breathe(cell,.10,.6+i*.08)
    return VGroup(rim,cells)


def islands():
    g=VGroup(label("Two populations",LX,3.2,28),label("schematic",LX,2.68,24))
    for x,cols in [(LX-.92,[GOLD]*2+[BLUE]*8),(LX+.92,[GOLD]*6+[BLUE]*4)]:
        land=Ellipse(width=1.45,height=1.65,color=TEXT,fill_color=TEXT,fill_opacity=.055).move_to([x,.75,0])
        beads=VGroup(*[Dot([x-.44+(i%5)*.22,1.02-(i//5)*.52,0],radius=.09,color=c) for i,c in enumerate(cols)])
        g.add(land,beads,label("1" if x<LX else "2",x,-.38,26))
    bridge=DoubleArrow([LX-.27,.74,0],[LX+.27,.74,0],buff=0,color=GREEN,stroke_width=4,tip_length=.12)
    g.add(bridge,diversity(RICH))
    g.bridge=bridge
    return g


class S00Title(TitleCard):
    TITLE = "Diversity Is Insurance"
    LESSON = "Genetic Drift, Gene Flow and Diversity"
    def construct(self):
        self.add(prairie(moving=True).set_opacity(.28),divider())
        backdrop=Rectangle(width=12.4,height=2.5,fill_color=BG,fill_opacity=.96,stroke_width=0)
        title=label(self.TITLE,0,.10,48,TEXT)
        lesson=label(self.LESSON,0,1.03,25)
        rule=Line([-1.3,-.74,0],[1.3,-.74,0],color=GOLD,stroke_width=4)
        self.add(backdrop,title,lesson,rule)
        self.wait(2)


class S01Question(SpokenScene):
    def construct(self):
        w=prairie(failed=False)
        eggs=nest(RX,.30,large=True)
        self.add(w,divider(),eggs,header("An isolated flock"))
        self.at("Picture an isolated flock")
        self.at("fewer than 50")
        count=label("under 50 birds · 1994",RX,2.23,34,WHITE)
        self.play(FadeIn(count),run_time=.45)
        self.at("More and more")
        self.play(FadeIn(eggs.marks),FadeIn(w.eggs.marks),run_time=.55)
        fail=label("Failing to hatch",RX,-1.58,34,RED)
        self.play(FadeIn(fail),run_time=.4)
        self.at("Why would they need birds",lead=.85)
        self.play(FadeOut(count),FadeOut(fail),FadeOut(eggs),FadeOut(eggs.marks),run_time=.25)
        self.play(FadeIn(label("Why bring in birds\nfrom elsewhere?",RX,.25,40)),run_time=.45)
        self.finish()


class S02Illinois(SpokenScene):
    def construct(self):
        w=prairie(rich=True)
        t=study_timeline()
        patches=VGroup()
        for x,y,angle in [(-.35,.78,-.18),(2.75,1.10,.15),(4.95,-.38,-.12)]:
            patch=Ellipse(width=2.35,height=1.65,color=GREEN,fill_color=GREEN,fill_opacity=.12).rotate(angle).move_to([x,y,0])
            patch_grass=VGroup(*[Line([x-.65+i*.42,y-.55,0],[x-.59+i*.42,y+.42,0],color=GREEN,stroke_width=2) for i in range(4)])
            for blade in patch_grass:breathe(blade)
            patches.add(VGroup(patch,patch_grass,bird().move_to([x,y+.22,0])))
        patch_caption=label("Isolated grassland patches",RX,-1.95,32)
        self.add(w,divider(),header("Why bring in other birds?"),patches,patch_caption)
        self.at("Habitat loss")
        self.play(w.patch.animate.stretch(.78,0),run_time=.8)
        self.at("During a long field study")
        self.play(FadeOut(patches),FadeOut(patch_caption),run_time=.25)
        self.add(t[0],t[1],t[5])
        self.play(FadeIn(t[2][0]),FadeIn(t[3][0]),run_time=.4)
        self.at("their numbers plunged")
        self.play(GrowArrow(t[4]),FadeIn(t[2][1]),FadeIn(t[3][1]),run_time=.7)
        self.at("At the same time")
        self.play(Transform(w.bar.beads,diversity(LOW).beads),run_time=.65)
        trends=VGroup(label("Genetic diversity ↓",RX,-2.14,29,RED),
                      label("Egg fertility & hatching ↓",RX,-2.63,29,RED))
        # Sources move into two columns to leave room for both qualitative trends.
        self.remove(t[5])
        sources=VGroup(label("Direction only",RX,-1.55,25),label("Westemeier 1998 · Mussmann 2017",RX,-3.38,23))
        self.add(sources)
        self.at("genetic diversity")
        self.play(FadeIn(trends[0]),run_time=.35)
        self.at("egg fertility")
        self.play(FadeIn(trends[1]),run_time=.35)
        self.finish()


class S03QuestionHabitat(SpokenScene):
    def construct(self):
        w=prairie(ring=True)
        h=header("Protect more grassland?")
        support=VGroup(label("More grassland protected",RX,1.6,34),
                       label("Same isolated flock",RX,.55,34))
        self.add(w,divider(),h,support)
        self.at("Conservationists could protect")
        self.play(Transform(w.patch,prairie(expanded=True).patch),run_time=1.1)
        self.at("Suppose they added habitat alone")
        self.play(Indicate(w.ring,color=WHITE,scale_factor=1.02),run_time=.75)
        self.at("Would protecting more grassland",lead=.90)
        self.play(FadeOut(support),run_time=.2)
        self.play(FadeIn(question()),run_time=.5)
        for blade in w.grass:
            blade.clear_updaters()
            blade.become(blade.wind_base)
        self.finish()


class S04Predict(Scene):
    def construct(self):
        # Identical geometry to s03's end; the grass sways from its rest pose (ambient motion only).
        self.camera.background_color=BG
        self.add(prediction_world(moving=True))
        self.wait(5)


class S05Reveal(SpokenScene):
    def construct(self):
        w=prairie(expanded=True,ring=True)
        q=question()
        h=header("Protect more grassland?")
        self.add(w,divider(),q,h)
        self.at("Now")  # Kokoro's alignment transcribes the spoken 'No' as 'Now'.
        self.play(FadeOut(q),FadeOut(h),run_time=.3)
        answer=VGroup(header("Habitat cannot replace alleles"),
                      label("Nesting and feeding",RX,.9,36),label("Lost alleles stay lost",RX,-.1,36,RED))
        self.play(FadeIn(answer),run_time=.45)
        self.at("grassland helps birds")
        self.at("habitat cannot replace lost alleles")
        self.play(Indicate(w.bar.beads,color=RED,scale_factor=1.05),run_time=.6)
        self.at("Managers brought in birds")
        self.play(FadeOut(w.ring),FadeOut(answer),run_time=.3)
        arrow=Arrow([-2.9,1.42,0],[-5.65,1.42,0],color=GREEN,buff=0,stroke_width=5)
        migrant=bird(GREEN).scale(.8).move_to([-2.95,1.85,0])
        self.play(GrowArrow(arrow),FadeIn(migrant),run_time=.4)
        self.play(migrant.animate.move_to([LX,1.85,0]),
                  Transform(w.bar.beads,diversity(RICH).beads),run_time=1.05)
        timeline,up=recovery_timeline()
        self.play(FadeIn(timeline),FadeIn(header("Incoming birds, incoming alleles")),run_time=.5)
        self.at("Egg viability then recovered")
        self.play(GrowArrow(up),FadeOut(w.eggs),run_time=.45)
        w.eggs=nest(LX,-.85,failed=False)
        self.add(w.eggs)
        self.play(FadeIn(label("Egg viability recovered",RX,-1.67,32,GREEN)),run_time=.4)
        self.finish()


class S06EvidenceLimits(SpokenScene):
    def construct(self):
        w=prairie(expanded=True,rich=True,failed=False)
        top=VGroup(label("Numbers, diversity",RX,2.11,34),label("and hatching fell together",RX,1.48,34))
        down=Arrow([RX,.99,0],[RX,.39,0],color=GREEN,buff=0,stroke_width=4)
        rec=VGroup(label("Incoming alleles",RX,-.07,34,GREEN),label("then viability recovered",RX,-.73,32,GREEN))
        self.add(w,divider(),header("Evidence and limits"),top)
        self.at("Small isolated populations")
        self.at("low diversity appears")
        qualifier=label("Appears to impair reproduction",RX,.62,28,RED)
        self.play(FadeIn(qualifier),run_time=.4)
        self.at("Incoming alleles were followed by recovery")
        self.play(FadeOut(qualifier),run_time=.2)
        self.play(GrowArrow(down),FadeIn(rec),run_time=.6)
        self.at("Still the study lacked a control")
        control=stamp("No control population",RX,-1.74, size=29)
        self.play(FadeIn(control),run_time=.45)
        self.at("About 20 years later")
        later=VGroup(label("~20 years later",RX,-2.64,28),label("Numbers falling again",RX,-3.23,30,RED))
        self.play(FadeIn(later),run_time=.5)
        self.finish()


class S07Geneflow(SpokenScene):
    def construct(self):
        residents=pool([GOLD]*2+[BLUE]*8,LX,1.62)
        incoming=pool([GOLD]*6+[BLUE]*4,LX,-.63)
        bridge=Arrow([-2.88,-.52,0],[-2.88,1.04,0],color=GREEN,buff=0,stroke_width=4)
        source=VGroup(label("Residents · 90%",LX,2.72,29),residents,
                      label("A frequency 0.20",LX,.56,27,GOLD),
                      label("Migrants · 10%",LX,-.10,29,GREEN),incoming,
                      label("A frequency 0.60",LX,-1.81,27,GOLD),
                      label("Invented numbers",LX,-2.90,25))
        self.add(source,divider())
        p=Plot((-.95,5.75,-.52,1.76),(.2,.6),(0,1),xticks=[(.2,"0.20"),(.6,"0.60")])
        # Frequency is position on this horizontal ruler; vertical extent is decorative.
        ruler=Line(p.pt(.2,0),p.pt(.6,0),color=WHITE,stroke_width=6)
        ends=VGroup(label("Resident",-.65,-1.37,28),label("Migrant",5.22,-1.37,28,GREEN))
        breeder_bar=VGroup()
        cursor=-1.04
        # 90% residents, 10% migrants; A frequencies .20 and .60 within them.
        for fraction,color in [(.90*.20,GOLD),(.90*.80,BLUE),(.10*.60,GOLD),(.10*.40,BLUE)]:
            width=7.1*fraction
            breeder_bar.add(Rectangle(width=width,height=1.18,color=color,stroke_width=0,
                                      fill_color=color,fill_opacity=.75).move_to([cursor+width/2,1.09,0]))
            cursor+=width
        resident_edge=Rectangle(width=7.1*.9,height=1.18,color=WHITE,stroke_width=2).move_to([-1.04+7.1*.9/2,1.09,0])
        migrant_edge=Rectangle(width=7.1*.1,height=1.18,color=GREEN,stroke_width=4).move_to([6.06-7.1*.1/2,1.09,0])
        breeder_bar.add(resident_edge,migrant_edge)
        self.add(breeder_bar,ruler,*list(p.parts[2:]),ends,header("Arrive and breed"))
        self.at("When migrants arrive and breed")
        self.play(GrowArrow(bridge),run_time=.5)
        traveller=Dot([-2.88,-.35,0],radius=.13,color=GOLD)
        self.add(traveller)
        self.at("their alleles enter the gene pool")
        self.play(traveller.animate.move_to([LX+.18,1.40,0]),run_time=.8)
        self.at("That movement of alleles is gene flow")
        name=label("Gene flow",RX,2.23,40,GREEN)
        self.play(FadeIn(name),run_time=.4)
        self.at("The mixed frequency shifts")
        pointer=Triangle(color=TEAL,fill_color=TEAL,fill_opacity=1).scale(.18).rotate(PI).move_to(p.pt(.2,0)+UP*.30)
        self.add(pointer)
        self.play(pointer.animate.move_to(p.pt(.24,0)+UP*.30),run_time=.8)
        mix=label("Mixed: 0.24",RX,-1.84,34,TEAL)
        self.play(FadeIn(mix),run_time=.4)
        self.at("according to their share")
        equation=VGroup(label("0.90 × 0.20 + 0.10 × 0.60",RX,-2.48,27,TEAL,True),
                        label("= 0.24",RX,-2.98,29,TEAL,True))
        wrong=label("Simple average 0.40",RX,-3.45,25)
        cross=Line(wrong.get_left()+LEFT*.12,wrong.get_right()+RIGHT*.12,color=RED,stroke_width=2.5)
        cross.layout_ok="covered"  # intentional rejection of the unweighted mean
        self.play(FadeIn(equation),FadeIn(wrong),Create(cross),run_time=.55)
        self.finish()


class S08Twocrops(SpokenScene):
    def construct(self):
        w=crop_world()
        # Reveal the two fields sequentially; reserve the evidence area for large allele comparisons.
        self.add(w[0],w[1],w[6],w[7],divider(),header("Diversity as insurance"))
        uniform=VGroup(*[stalk(BLUE).move_to([-.40+i*1.22,.45,0]).scale(1.35) for i in range(5)])
        self.add(uniform)
        self.at("Genetic diversity also acts as insurance")
        self.add(w.top,w.bottom)
        self.at("Compare two maize fields")
        self.play(FadeIn(w[4]),FadeIn(w[5]),run_time=.5)
        self.at("One holds genetically identical clones")
        self.play(Indicate(uniform,color=BLUE,scale_factor=1.02),run_time=.7)
        same=label("Same alleles",RX,-1.66,36,BLUE)
        self.play(FadeIn(same),run_time=.4)
        self.at("The other holds genetically mixed plants")
        varied=VGroup(*[stalk(c).move_to([-.40+i*1.22,.45,0]).scale(1.35)
                         for i,c in enumerate([BLUE,GOLD,PURPLE,TEAL,GOLD])])
        self.play(Transform(uniform,varied),FadeOut(same),run_time=.7)
        self.play(FadeIn(label("Varied alleles",RX,-1.66,36)),run_time=.4)
        self.finish()


class S09Blight(SpokenScene):
    def construct(self):
        w=crop_world()
        self.add(w,divider(),header("A new rust fungus"))
        big=VGroup(*[stalk(c).scale(1.35).move_to([-.40+i*1.22,.45,0]) for i,c in enumerate([BLUE,GOLD,PURPLE,TEAL,GOLD])])
        self.add(big)
        self.at("Now a new rust fungus")
        wave=VGroup(*[Dot([-.8+(i%5)*1.4,1.7-(i//5)*.65,0],radius=.065,color=RED) for i in range(15)])
        self.play(FadeIn(wave),run_time=.3)
        self.play(wave.animate.shift(DOWN*1.5),run_time=1.2)
        self.play(FadeOut(wave),run_time=.3)
        self.at("If the uniform clone is susceptible")
        clones=VGroup(*[stalk(BLUE).scale(1.35).move_to([-.40+i*1.22,.45,0]) for i in range(5)])
        self.play(Transform(big,clones),run_time=.4)
        conditional=label("If susceptible…",RX,2.25,32,RED)
        self.play(FadeIn(conditional),run_time=.35)
        self.at("every single plant fails together")
        for st in w.top[0]: st.clear_updaters()
        self.play(*[Rotate(st,-1.15,about_point=st.get_bottom()) for st in w.top[0]],
                  *[Rotate(st,-1.15,about_point=st.get_bottom()) for st in big],run_time=.65)
        result=label("Clones: all or none",RX,-1.60,34,RED)
        self.play(FadeIn(result),run_time=.4)
        self.at("In the mixed field")
        self.play(FadeOut(conditional),FadeOut(result),run_time=.25)
        varied=VGroup(*[stalk(c).scale(1.35).move_to([-.40+i*1.22,.45,0]) for i,c in enumerate([BLUE,GOLD,PURPLE,TEAL,GOLD])])
        self.play(Transform(big,varied),run_time=.4)
        for i,st in enumerate(w.bottom[0]):
            if i not in (1,5):st.clear_updaters()
        self.play(*[Rotate(st,-1.15,about_point=st.get_bottom()) for i,st in enumerate(w.bottom[0]) if i not in (1,5)],
                  *[Rotate(st,-1.15,about_point=st.get_bottom()) for i,st in enumerate(big) if i not in (1,4)],run_time=.8)
        self.at("a few plants may carry resistance")
        self.play(FadeIn(label("Some may resist",RX,2.25,34,GOLD)),
                  FadeIn(label("One possible outcome",RX,-1.95,29)),run_time=.5)
        for i in (1,4):breathe(big[i])
        self.finish()


class S10ResilienceCurve(SpokenScene):
    def construct(self):
        w=crop_world(failed=True)
        ax,curve,pts,vals,eq,model=resilience()
        self.add(w,divider(),ax,model)
        self.at("Imagine a diverse population")
        self.at("each plant has a small independent chance")
        self.play(Create(curve),run_time=1.6)
        self.at("As population size grows")
        self.play(FadeIn(eq),run_time=.4)
        self.at("the chance that at least one resists")
        self.play(FadeIn(pts),FadeIn(vals),run_time=.65)
        self.at("Diversity raises the odds")
        self.play(FadeOut(eq),run_time=.2)
        title=label("Raises the odds",RX,3.23,36,TEAL)
        self.play(FadeIn(title),run_time=.35)
        self.at("though it never guarantees survival")
        self.play(FadeOut(title),run_time=.2)
        self.play(FadeIn(label("No guarantee of survival",RX,3.23,34)),run_time=.35)
        self.finish()


class S11Context(SpokenScene):
    def construct(self):
        w=habitats()
        h=header("Good here, bad there")
        self.add(w,divider(),h)
        # Right starts with a large schematic mouse so no empty evidence panel.
        m=mouse().scale(2.7).move_to([RX,.35,0])
        mouse_label=label("Dark fur",RX,-1.1,36)
        self.add(m,mouse_label)
        self.at("which alleles help depends on the setting")
        self.at("Dark fur hides mice")
        helpful=label("Hidden on lava rock",RX,1.8,34,ORANGE)
        self.play(FadeIn(helpful),run_time=.45)
        self.at("yet stands out on pale sand")
        self.play(FadeOut(helpful),run_time=.2)
        costly=label("Stands out on pale sand",RX,1.8,34,RED)
        self.play(FadeIn(costly),run_time=.4)
        self.at("Antibiotic resistance saves bacteria")
        self.play(FadeOut(m),FadeOut(costly),FadeOut(mouse_label),run_time=.2)
        d1,d2=dish(.0,.50),dish(4.3,.50)
        titles=VGroup(label("Drug present",0,2.13,30),label("No drug",4.3,2.13,30))
        self.play(FadeIn(d1),FadeIn(d2),FadeIn(titles),run_time=.5)
        helptext=label("Resistance helps",0,-.92,27,ORANGE)
        daughters=VGroup(*[RoundedRectangle(width=.29,height=.14,corner_radius=.06,color=ORANGE,
                                             fill_color=ORANGE,fill_opacity=.85,stroke_width=1.5).rotate(i*.7)
                           .move_to([dx,.50+dy,0]) for i,(dx,dy) in enumerate([(-.47,-.04),(.04,-.06),(.03,-.52)])])
        self.play(FadeIn(helptext),FadeIn(daughters),run_time=.35)
        self.at("yet can slow growth without it")
        self.play(FadeIn(label("Can slow growth",4.3,-.92,27,RED)),run_time=.45)
        self.play(FadeIn(label("Schematic bacterial dishes",RX,-2.35,26)),run_time=.35)
        self.finish()


class S12Sickle(SpokenScene):
    def construct(self):
        copies=VGroup(Dot([LX,1.45,0],radius=.42,color=GOLD),
                      Dot([LX-.57,-.43,0],radius=.42,color=GOLD),Dot([LX+.57,-.43,0],radius=.42,color=GOLD))
        w=VGroup(label("Sickle allele",LX,3.2,30),label("schematic copies",LX,2.65,24),
                 copies,label("1 copy",LX,.69,29),label("2 copies",LX,-1.22,29),diversity(RICH))
        self.add(w,divider(),header("One allele, different settings"))
        # Cards have no molecular or cellular diagrams.
        left=RoundedRectangle(width=3.55,height=4.3,corner_radius=.18,color=TEXT,stroke_width=1.5).move_to([.05,.0,0])
        right=left.copy().move_to([4.25,0,0])
        common=label("Malaria common",.05,1.64,28)
        absent=label("Malaria absent",4.25,1.64,28)
        one_left=label("1 copy",.05,.22,32)
        one_right=label("1 copy",4.25,.22,32)
        allele_tokens=VGroup(Dot([.05,.85,0],radius=.30,color=GOLD),Dot([4.25,.85,0],radius=.30,color=GOLD))
        self.add(left,right,common,absent,one_left,one_right,allele_tokens,label("schematic",RX,-2.75,24))
        self.at("One allele can trade off across places too")
        self.at("Where severe malaria is common")
        self.play(Indicate(left,color=ORANGE,scale_factor=1.015),run_time=.4)
        self.at("one sickle allele protects")
        first=VGroup(label("Protects against",.05,-.40,27,ORANGE),label("severe malaria",.05,-.90,27,ORANGE))
        self.play(FadeIn(first),one_left.animate.set_color(ORANGE),run_time=.55)
        self.at("Where malaria is absent")
        self.play(Indicate(right,color=TEXT,scale_factor=1.015),run_time=.4)
        self.at("it gives no benefit")
        second=VGroup(label("No malaria benefit",4.25,-.40,26))
        self.play(FadeIn(second),run_time=.4)
        self.at("while two copies cause disease anywhere")
        disease=VGroup(*[VGroup(label("2 copies",x,-1.42,29,RED),label("Sickle-cell disease",x,-1.91,25,RED)) for x in (.05,4.25)])
        self.play(FadeIn(disease),run_time=.5)
        self.finish()


class S13SpeciationBridge(SpokenScene):
    def construct(self):
        w=islands()
        h=header("Gene flow connects populations")
        self.add(w,divider(),h)
        p=Plot((-.90,5.95,-1.70,1.95),(0,12),(0,1),xticks=[(0,"0"),(12,"12")],yticks=[(0,"0"),(1,"1")])
        self.add(p.parts,label("Allele A frequency",RX,2.55,28),label("Generation",RX,-2.41,27),
                 label("Computed example · not field data",RX,-3.48,23))
        # Weighted-average gene flow, using the lesson's 90/10 breeder shares.
        a,b=[.20],[.60]
        for _ in range(6):
            av,bv=a[-1],b[-1]
            a.append(.90*av+.10*bv)
            b.append(.90*bv+.10*av)
        # The lesson's 16-copy neutral binomial sampling, one illustrative run.
        rng=np.random.default_rng(8)
        for _ in range(6):
            a.append(rng.binomial(16,a[-1])/16)
            b.append(rng.binomial(16,b[-1])/16)
        # Both tracks are allele A in one island each: WHITE individual lines, named at their start.
        first=VGroup(*[VMobject(color=WHITE,stroke_width=4).set_points_as_corners([p.pt(i,v) for i,v in enumerate(arr[:7])]) for arr in (a,b)])
        second=VGroup(*[VMobject(color=WHITE,stroke_width=4).set_points_as_corners([p.pt(i,v) for i,v in enumerate(arr) if i>=6]) for arr in (a,b)])
        names=VGroup(label("island 1",p.pt(0,a[0])[0]+.75,p.pt(0,a[0])[1]-.36,23),
                     label("island 2",p.pt(0,b[0])[0]+.75,p.pt(0,b[0])[1]+.36,23))
        self.at("Ongoing gene flow")
        self.play(Create(first),FadeIn(names),run_time=1.4)
        flow=label("Flow pulls pools together",RX,-2.95,28,GREEN)
        self.play(FadeIn(flow),run_time=.45)
        self.at("Unlike drift inside one isolated group")
        bead=Dot([LX-.70,.74,0],radius=.13,color=GOLD)
        self.add(bead)
        self.play(bead.animate.move_to([LX+.70,.74,0]),run_time=1.)
        self.at("migrants pull gene pools together")
        self.play(Indicate(w.bridge,color=GREEN,scale_factor=1.1),run_time=.65)
        self.at("Incoming alleles can even mismatch local habitats")
        caveat=label("Can bring locally unsuited alleles",RX,-2.95,27,RED)
        self.play(FadeOut(flow),run_time=.2)
        self.play(FadeIn(caveat),run_time=.5)
        self.at("Cut off that flow")
        self.play(FadeOut(w.bridge),FadeOut(bead),FadeOut(h),FadeOut(caveat),run_time=.35)
        w.remove(w.bridge)
        h=header("Isolation allows divergence")
        self.add(h)
        cut=DashedLine(p.pt(6,0),p.pt(6,1),color=RED,stroke_width=2)
        self.play(Create(cut),Create(second),run_time=.95)
        self.at("isolated groups can diverge")
        self.play(Indicate(w,color=WHITE,scale_factor=1.01),run_time=.45)
        self.at("into separate species")
        # Frequency differences alone do not demonstrate speciation: keep the 'can'.
        self.play(FadeOut(h),run_time=.15)
        self.play(FadeIn(header("Can lead to separate species")),run_time=.35)
        self.finish()


class S14Idea(SpokenScene):
    def construct(self):
        w=prairie(expanded=True,rich=True,failed=False)
        # Carry the flock and add the resistant stalks in the same prairie patch.
        w.remove(w.eggs)
        plants=VGroup(*[stalk(c).scale(.65).move_to([LX-.9+i*.9,-.60,0]) for i,c in enumerate([GOLD,GOLD,GOLD])])
        for st in plants:breathe(st)
        w.add(plants)
        ax,curve,pts,vals,eq,model=resilience()
        self.add(w,divider(),ax,curve,eq,model)
        self.at("So here is the idea to keep")
        self.at("Variation lost by chance or by uniformity")
        self.play(FadeOut(eq),run_time=.2)
        lost=label("Lost variation is hard to regain",RX,3.23,32)
        self.play(FadeIn(lost),run_time=.45)
        self.at("Because environments change")
        link=Arrow([-2.78,1.83,0],[-5.7,1.83,0],color=GREEN,stroke_width=4,buff=0)
        self.play(GrowArrow(link),run_time=.6)
        self.at("genetic diversity raises the odds")
        self.play(FadeOut(lost),run_time=.2)
        self.play(FadeIn(label("Diversity buffers new pressures",RX,3.23,32,TEAL)),run_time=.45)
        self.finish()


class S15End(EndCard):
    LINE = "Diversity buffers new pressures; lost variation is hard to regain."
