"""Chapter 1: Every Animal Keeps Books.

The colour map is the binding table in CHAPTERS.md. Numerical geometry is
calculated from the simulated dry-mass ledger and the supplied Nagy ratios.
Label, stamp and affine Plot helpers follow ap-chi-square/scenes.py. All animal,
habitat, heat-wave and balance drawings are explicitly schematic. No molecules.
"""
from bp_style import *

ORANGE = "#F29E4C"  # same orange as the reference film
INK = "#FFFFFF"
FOOD, FRASS, RESPIRED, GROWTH = 1.50, .60, .75, .15
ASSIMILATED = FOOD - FRASS
B0, BW, BY, BH = -1.90, 7.80, .55, 1.35
LX = -4.55


def label(s, x, y, size=28, color=TEXT, mono=False):
    # Explicit rows prevent descenders touching the following line.
    maker = M if mono else T
    rows = s.split("\n")
    g = maker(s, max(26, size), color) if len(rows) == 1 else VGroup(
        *[maker(row, max(26, size), color) for row in rows]).arrange(DOWN, buff=.16)
    return g.move_to([x, y, 0])

def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width + .38, height=t.height + .28,
                         corner_radius=.12, stroke_color=color, stroke_width=2,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


class Plot:
    """Reference-film affine axes; every bar height uses this mapping."""
    def __init__(self, box, xr, yr):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr
        self.parts = VGroup(Line(self.pt(xr[0], yr[0]), self.pt(xr[1], yr[0]),
                                 color=GREY, stroke_width=2))

    def pt(self, x, y):
        return np.array([self.x0 + (x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0 + (y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0), 0.])


def equation():
    g = VGroup(T("eaten", 28, GREEN), T("=", 28), T("egested", 28, ORANGE),
               T("+", 28), T("respired", 28, RED), T("+", 28), T("growth", 28, GREEN))
    return g.arrange(RIGHT, buff=.12).move_to([2.0, 2.65, 0])


def shell(eq=False):
    g = VGroup(Line([-2.63, -3.15, 0], [-2.63, 3.4, 0], color=GREY, stroke_opacity=.4),
               label("Energy Ledger", 2, 3.32, 30, TEXT),
               label("schematic", LX, -3.34, 28))
    if eq:
        g.add(equation())
    return g


def leaf(height=1.8):
    # A schematic leaf silhouette, not a plotted biological curve.
    blade = Ellipse(width=1.3, height=2.1, color=GREEN, fill_color=GREEN,
                    fill_opacity=.25, stroke_width=3).rotate(-.35)
    mid = Line([-.25, -1.1, 0], [.3, .8, 0], color=GREEN, stroke_width=3)
    veins = VGroup(*[Line([-.22+.38*t, -.95+1.4*t, 0],
                           [-.62+.65*t, -.65+1.5*t, 0], color=GREEN, stroke_width=1.5)
                       for t in (.2, .45, .7)])
    return VGroup(blade, mid, veins).set_height(height)


def caterpillar(width=2.15):
    body = VGroup(*[Circle(.23, stroke_color=INK, stroke_width=2.4,
                           fill_color=BG, fill_opacity=1).move_to([i*.32, .03*np.sin(i), 0])
                    for i in range(6)])
    legs = VGroup(*[Line([i*.32, -.14, 0], [i*.32-.08, -.36, 0], color=INK,
                         stroke_width=2) for i in range(5)])
    eyes = Dot([1.68, .10, 0], radius=.036, color=INK)
    return VGroup(legs, body, eyes).set_width(width).move_to(ORIGIN)


def cup():
    bowl = Polygon([-.46,.25,0],[.46,.25,0],[.34,-.43,0],[-.34,-.43,0],
                   stroke_color=INK, stroke_width=2, fill_color=INK, fill_opacity=.025)
    return VGroup(bowl, leaf(.57).move_to([-.10,.05,0]),
                  caterpillar(.55).move_to([.1,-.22,0]))


def cater_world(sway=False):
    mainleaf = leaf(2.2).move_to([LX, 1.15, 0])
    if sway:
        base = mainleaf.copy()
        mainleaf.add_updater(lambda m: m.become(base.copy().rotate(.022*np.sin(m.scene_t),
                                                                       about_point=[LX,-.1,0])))
        mainleaf.scene_t = 0
        mainleaf.add_updater(lambda m,dt: setattr(m, 'scene_t', m.scene_t+dt))
    animal = caterpillar(2.15).move_to([LX, .45, 0])
    cups = VGroup(*[cup().move_to([LX+dx, y,0]) for dx,y in
                    [(-.65,-.95),(.65,-.95),(-1.05,-2.12),(0,-2.12),(1.05,-2.12)]])
    return VGroup(mainleaf, animal, cups)


def data_tag():
    return label("simulated data · 5 cups · 3 days\ncomputed from mean dry mass", 2, -3.27, 26)


def block(value, start=0, color=GREEN, y=BY, h=BH):
    w = BW*value/FOOD
    return Rectangle(width=w, height=h, stroke_color=color, stroke_width=2,
                     fill_color=color, fill_opacity=.6).move_to([B0+BW*start/FOOD+w/2,y,0])


def budget(mode="full", y=BY, h=BH):
    if mode == "full":
        return VGroup(block(FOOD, color=GREEN, y=y, h=h))
    if mode == "absorbed":
        return VGroup(block(FRASS, color=ORANGE, y=y, h=h),
                      block(ASSIMILATED, FRASS, GREEN, y=y, h=h))
    return VGroup(block(FRASS, color=ORANGE, y=y, h=h),
                  block(RESPIRED, FRASS, RED, y=y, h=h),
                  block(GROWTH, FRASS+RESPIRED, GREEN, y=y, h=h))


def intake_label():
    return label("dry leaf eaten: 1.50 g", 2, 1.82, 32, GREEN)


def bar_labels(percent=False):
    xs = [-.34, 2.65, 5.50]
    texts = ["frass\n0.60 g", "respired\n0.75 g", "growth\n0.15 g"]
    if percent:
        texts[1] += "\n50% of eaten"
    return VGroup(*[label(t,x,-.98,28,c) for t,x,c in zip(texts,xs,[ORANGE,RED,GREEN])])

def bracket(start, value, y, text, color=TEXT):
    x0, x1 = B0+BW*start/FOOD, B0+BW*(start+value)/FOOD
    return VGroup(Line([x0,y+.12,0],[x0,y,0],color=color),
                  Line([x0,y,0],[x1,y,0],color=color),
                  Line([x1,y,0],[x1,y+.12,0],color=color),
                  label(text,(x0+x1)/2,y-.40,28,color))


def missing_frame():
    world = cater_world()
    growth = block(GROWTH, FOOD-GROWTH)
    gap = DashedVMobject(Rectangle(width=BW*(FOOD-GROWTH)/FOOD,height=BH,
                         color=GREEN).move_to([B0+BW*(FOOD-GROWTH)/FOOD/2,BY,0]),num_dashes=35)
    numbers = VGroup(label("1.35 g missing?", .9, .55, 32),
                     VGroup(label("dry growth: 0.15 g", 4.55,-.95,28,GREEN),
                            Line([5.51,-.13,0],[5.51,-.63,0],color=GREEN)))
    question = label("Where did the rest go?", 2, -2.05, 38)
    return VGroup(shell(),world,intake_label(),growth,gap,numbers,question,data_tag())


def heat(x,y,width=1.5,height=.9,color=RED):
    # Schematic waves, sampled from a sine function; not an empirical curve.
    g = VGroup()
    for dx in (-.42,0,.42):
        pts = [[x+dx*width+.065*np.sin(t*3*np.pi),y+t*height,0] for t in np.linspace(0,1,30)]
        g.add(VMobject(stroke_color=color,stroke_width=3).set_points_smoothly(pts))
    return g


def lizard(width=2.7):
    body = Ellipse(width=1.5,height=.55,stroke_color=INK,stroke_width=2.6,
                   fill_color=BG,fill_opacity=1)
    head = Ellipse(width=.57,height=.42,stroke_color=INK,stroke_width=2.6,
                   fill_color=BG,fill_opacity=1).move_to([.92,.12,0])
    tail = VMobject(stroke_color=INK,stroke_width=3).set_points_smoothly(
        [[-.72,0,0],[-1.15,-.08,0],[-1.6,.15,0],[-1.9,.40,0]])
    legs = VGroup(*[VMobject(stroke_color=INK,stroke_width=2.4).set_points_as_corners(
        [[x,y,0],[x+.16,y*2.1,0],[x+.4,y*2.5,0]]) for x in (-.45,.45) for y in (-.18,.18)])
    return VGroup(tail,legs,body,head,Dot([1.04,.19,0],radius=.03,color=INK)).set_width(width).move_to(ORIGIN)


def mouse(width=2.35, fur=False):
    body = Ellipse(width=1.6,height=.95,stroke_color=INK,stroke_width=3,
                   fill_color=BG,fill_opacity=1)
    head = Ellipse(width=.75,height=.62,stroke_color=INK,stroke_width=3,
                   fill_color=BG,fill_opacity=1).move_to([.85,.03,0])
    ear = Circle(.25,stroke_color=INK,stroke_width=2.5,fill_color=BG,fill_opacity=1).move_to([.64,.42,0])
    tail = VMobject(stroke_color=INK,stroke_width=2.5).set_points_smoothly(
        [[-.78,0,0],[-1.2,-.4,0],[-1.65,-.25,0],[-1.9,.1,0]])
    feet = VGroup(Line([-.4,-.4,0],[-.15,-.52,0],color=INK),Line([.5,-.35,0],[.8,-.48,0],color=INK))
    g = VGroup(tail,feet,body,head,ear,Dot([1.02,.12,0],radius=.04,color=INK))
    if fur:
        g.add(*[Line([.68*np.cos(a),.39*np.sin(a),0],[.85*np.cos(a),.56*np.sin(a),0],
                         color=INK,stroke_width=1.7) for a in np.linspace(1.25,2.7,12)])
    return g.set_width(width).move_to(ORIGIN)


def bird(width=1.1):
    g = VGroup(Ellipse(width=1,height=.62,color=INK,fill_color=BG,fill_opacity=1),
               Circle(.24,color=INK,fill_color=BG,fill_opacity=1).move_to([.43,.34,0]),
               Polygon([.64,.36,0],[.88,.26,0],[.63,.2,0],color=INK),
               Line([-.1,-.29,0],[-.15,-.6,0],color=INK),
               Line([.16,-.28,0],[.25,-.6,0],color=INK))
    return g.set_width(width).move_to(ORIGIN)


def desert():
    # Sunny upper ledge and a separate lower burrow fit the narrow stage.
    rock = Polygon([-6.18,.10,0],[-5.8,.85,0],[-3.65,.85,0],[-3.1,.10,0],
                   color=GOLD,fill_color=GOLD,fill_opacity=.13)
    shade = RoundedRectangle(width=3.10,height=1.45,corner_radius=.3,color=INK,
                              fill_color=INK,fill_opacity=.05).move_to([LX,-1.7,0])
    sun = Circle(.32,color=GOLD,fill_color=GOLD,fill_opacity=.2).move_to([-5.9,2.65,0])
    rays = VGroup(*[Arrow([-5.35+i*.65,2.55,0],[-5.15+i*.65,1.65,0],buff=0,
                    color=GOLD,stroke_width=3,max_tip_length_to_length_ratio=.13) for i in range(3)])
    liz = lizard(2.35).move_to([LX,1.12,0])
    names = VGroup(label("sunny rock",LX,-.25,28,GOLD),label("shade",LX,-2.75,28))
    return VGroup(rock,shade,sun,rays,liz,names)

def pair_world():
    rays = VGroup(*[Arrow([LX-.65+i*.5,2.25,0],[LX-.65+i*.5,1.55,0],buff=0,
                        color=GOLD,stroke_width=2.5,max_tip_length_to_length_ratio=.17) for i in range(3)])
    liz = lizard(2.8).move_to([LX,1.05,0])
    mou = mouse(2.65,fur=True).move_to([LX,-1.65,0])
    warming = heat(mou[2].get_x(),mou[2].get_y()-.18,.42,.35)
    warming.set_z_index(2)
    return VGroup(rays,liz,label("lizard",LX,.43,28),mou,warming,
                  label("mouse",LX,-2.48,28),label("same body mass",LX,-.45,26))

def compare_plot():
    p = Plot((-.75,5.8,-1.65,1.70),(0,2),(0,20))
    bars,names,values = VGroup(),VGroup(),VGroup()
    for x,v,name in zip((-.75,2.1,4.95),(1,12,20),("reptile","mammal","bird")):
        top = p.pt(0,v)[1]
        bars.add(Rectangle(width=1.03,height=top-p.y0,stroke_color=RED,fill_color=RED,
                           fill_opacity=.72).move_to([x,(top+p.y0)/2,0]))
        names.add(label(name,x,-2.03,28))
        values.add(label("1×" if v==1 else f"~{v}×",x,top+.30,32,RED))
    return p,bars,names,values

def source_tag():
    return label("computed · Nagy 2005 · 229 free-living species\nfield metabolic rate: 0.23–52,500 kJ/day\ngecko to seal",2,-2.99,26)

def prediction_frame():
    p,bars,names,values = compare_plot()
    ghost = DashedVMobject(Rectangle(width=1.05,height=1.8,color=RED).move_to([2.1,-.75,0]),num_dashes=22)
    unknown = label("?",2.1,-.55,48)
    choices = VGroup(*[stamp(t,x,-3.18, TEXT,28) for t,x in zip(
        ("about 2×","about 12×","about 100×"),(-.65,2.12,4.95))])
    q = label("Who spends more,\nand how much?",2,1.21,36)
    prompt = VGroup(Line([-1.9,-2.40,0],[5.9,-2.40,0],color=INK,stroke_opacity=.5),
                    label("Predict · mammal vs reptile",2,-2.65,26))
    return VGroup(shell(eq=True),pair_world(),label("same body mass",2,2.08,28),p.parts,
                  bars[0],names[0],values[0],ghost,unknown,names[1],choices,q,prompt)

def compare_frame():
    p,bars,names,values = compare_plot()
    # Reptile, mouse and labelled bird occupy distinct rows on the stage.
    stage = VGroup(lizard(2.4).move_to([LX,1.85,0]),label("reptile",LX,1.20,28),
                   mouse(2.35,fur=True).move_to([LX,-.05,0]),label("mammal",LX,-.70,28),
                   bird(1.6).move_to([LX,-1.85,0]),label("bird",LX,-2.68,28))
    return VGroup(shell(eq=True),stage,label("same body mass",2,2.08,28),
                  p.parts,bars,names,values,source_tag())

def mouse_budgets():
    cat = budget("split",y=1.10,h=.78)
    # Deliberately schematic shares, never presented as mouse measurements.
    shares = (.40,.57,.03)
    lower = VGroup()
    total = 0
    for share,c in zip(shares,(ORANGE,RED,GREEN)):
        lower.add(block(share*FOOD,total*FOOD,c,y=-1.0,h=.78))
        total += share
    names = VGroup(label("caterpillar · computed",2,1.99,28),
                   label("mouse · schematic",2,-.22,28))
    nums = VGroup(label("0.60 g frass",-.34,1.10,26,INK),
                  label("0.75 g respired",2.65,1.10,26,INK),
                  label("0.15 g growth",4.85,.32,26,GREEN),
                  Line([5.51,.69,0],[5.51,.53,0],color=GREEN))
    guides = VGroup(label("egested",-.34,-1.8,28,ORANGE),
                    label("respired",2.65,-1.8,28,RED),
                    label("growth",5.65,-1.8,26,GREEN),
                    Line([5.78,-1.40,0],[5.78,-1.58,0],color=GREEN))
    foot = label("equal food intake\nschematic: mouse shares not measured",2,-3.14,26)
    return VGroup(cat,lower,names,nums,guides,foot)

def balance(gain=True):
    angle=.15 if gain else -.15
    color=GREEN if gain else RED
    beam=Line([-1.15,-2.15,0],[4.8,-2.15,0],color=color,stroke_width=5)
    beam.rotate(angle,about_point=[1.82,-2.15,0])
    stand=Polygon([1.82,-2.2,0],[1.35,-2.95,0],[2.3,-2.95,0],color=TEXT,
                  fill_color=TEXT,fill_opacity=.10)
    end=beam.get_start() if gain else beam.get_end()
    dots=VGroup(*[Dot(end+np.array([dx,.18,0]),radius=.08,color=color)
                   for dx in ((.12,.42,.72) if gain else (-.72,-.42,-.12))])
    return VGroup(stand,beam,dots)

def daphnia(width=1.6):
    body=Ellipse(width=.85,height=1.4,color=INK,stroke_width=2.5,
                  fill_color=INK,fill_opacity=.035)
    eye=Dot([.17,.40,0],radius=.065,color=INK)
    antenna=VGroup(Line([.15,.60,0],[.7,1.05,0],color=INK),
                     Line([.6,.98,0],[.77,.77,0],color=INK),
                     Line([.15,.60,0],[-.48,1.04,0],color=INK))
    tail=Line([0,-.65,0],[.25,-1.1,0],color=INK)
    return VGroup(body,eye,antenna,tail).set_width(width).move_to(ORIGIN)


def water_world():
    water=Ellipse(width=2.95,height=4.5,color=BLUE,fill_color=BLUE,fill_opacity=.055).move_to([LX,-.2,0])
    animals=VGroup(daphnia(1.25).move_to([LX-.15,.45,0]),daphnia(1.0).move_to([LX+.45,-1.05,0]))
    return VGroup(water,animals,label("Daphnia magna",LX,2.65,28))


def cloning():
    arrows=VGroup(Arc(radius=.8,start_angle=.2,angle=2.7,color=GREEN,stroke_width=4).add_tip(tip_length=.15),
                  Arc(radius=.8,start_angle=3.35,angle=2.7,color=GREEN,stroke_width=4).add_tip(tip_length=.15)).move_to([2,.0,0])
    clones=VGroup(daphnia(.45).move_to([1.65,.05,0]),daphnia(.45).move_to([2.35,.05,0]))
    return VGroup(arrows,clones,label("asexual cloning",2,-1.24,30,GREEN))


class S00Title(TitleCard):
    TITLE = "Every Animal Keeps Books"
    LESSON = "Energy Budgets, from One Animal to an Ecosystem"

    def construct(self):
        world=cater_world(sway=True)
        self.add(shell(),world[0],world[1])
        title=label("Every Animal\nKeeps Books",2,.65,48)
        lesson=label("Energy Budgets,\nfrom One Animal to an Ecosystem",2,-1.10,28)
        rule=Line([.8,-2.0,0],[3.2,-2.0,0],color=GOLD,stroke_width=4)
        card=VGroup(title,lesson,rule)
        self.add(card)
        self.wait(1.6)
        self.play(FadeOut(card),run_time=.4)

class S01Question(SpokenScene):
    def construct(self):
        self.add(shell(),cater_world(sway=True),data_tag())
        full=budget()
        self.at("Over three days")
        self.play(GrowFromEdge(full,LEFT),run_time=1.1)
        self.at("caterpillars eat a leaf")
        self.play(FadeIn(intake_label()),run_time=.4)
        self.at("Only a small share")
        end=missing_frame()
        self.play(ReplacementTransform(full,VGroup(end[3],end[4])),run_time=1.0)
        self.at("becomes caterpillar")
        self.play(FadeIn(end[5]),run_time=.4)
        self.at("Matter cannot vanish")
        self.play(Indicate(end[4],color=TEXT,scale_factor=1.015),run_time=.7)
        self.at("Where did the rest go")
        self.play(FadeIn(end[6]),run_time=.4)
        self.finish()


class S02Drymass(SpokenScene):
    def construct(self):
        old=missing_frame()
        self.add(old)
        self.at("First")
        self.play(FadeOut(VGroup(*old[3:7])),FadeIn(budget()),run_time=.55)
        droplets=VGroup(*[Dot([LX+dx,1.65+dy,0],radius=.085,color=BLUE)
                         for dx,dy in [(-.6,0),(.1,.3),(.65,-.2)]])
        # Slow, repeating rising moisture remains visible across the sentence.
        for i,d in enumerate(droplets):
            d.phase=i/3
            def rise(m,dt):
                m.phase=(m.phase+dt/5)%1
                m.set_y(1.45+m.phase*1.2)
                m.set_opacity(.85-.4*m.phase)
            d.add_updater(rise)
        self.at("Water weight shifts with humidity")
        self.play(FadeIn(droplets),run_time=.3)
        self.at("researchers oven dry")
        self.play(FadeOut(old[1][1]),
                  ReplacementTransform(old[1][2],VGroup(*[cup().set_width(.52).move_to([LX+(i-2)*.62,-2.20,0]) for i in range(5)])),run_time=.35)
        dry=RoundedRectangle(width=1.1,height=1.1,corner_radius=.1,color=GREEN,
                             fill_color=GREEN,fill_opacity=.4).move_to([LX,1.0,0])
        self.play(ReplacementTransform(old[1][0],dry),run_time=.65)
        self.play(FadeIn(label("oven-dried\ndry mass",LX,2.92,28,GREEN)),run_time=.3)
        self.at("Because drying kills living things")
        droplets.clear_updaters(recursive=True)
        self.play(FadeOut(droplets),run_time=.5)
        self.at("a separate baseline sample")
        tray=RoundedRectangle(width=2.65,height=.45,corner_radius=.1,color=INK,
                              fill_color=INK,fill_opacity=.05).move_to([LX,-.05,0])
        baseline=VGroup(tray,leaf(.40).move_to([LX,-.05,0]))
        tag=label("day-zero sample:\nbaseline",LX,-.95,26)
        self.play(FadeIn(baseline),FadeIn(tag),run_time=.35)
        self.at("is dried on day zero")
        self.play(Indicate(baseline,color=TEXT,scale_factor=1.03),run_time=.5)
        self.finish()

class S03Egest(SpokenScene):
    def construct(self):
        self.add(shell(),cater_world(sway=True),data_tag(),intake_label())
        old=budget()
        self.add(old)
        split=budget("absorbed")
        self.at("Part of the leaf")
        self.play(ReplacementTransform(old,split),run_time=.85)
        self.at("It passes straight out")
        pellets=VGroup(*[Dot([LX+dx,.12,0],radius=.075,color=ORANGE) for dx in (-.45,0,.4)])
        self.add(pellets)
        self.play(*[p.animate.shift(DOWN*.5) for p in pellets],run_time=.8)
        self.at("waste called frass")
        frass=label("frass (egested)\n0.60 g · 40% of eaten",-.35,-1.0,26,ORANGE)
        self.play(FadeIn(frass),run_time=.45)
        self.at("Only the remaining portion")
        b=bracket(FRASS,ASSIMILATED,-.37,"",GREEN)
        self.play(Create(VGroup(*b[:3])),run_time=.55)
        self.at("absorbed or assimilated")
        self.play(FadeIn(label("assimilated: 0.90 g\n60% of eaten",3.5,-1.05,28,GREEN)),run_time=.45)
        self.finish()


class S04Respire(SpokenScene):
    def construct(self):
        old=budget("absorbed")
        intake=intake_label()
        self.add(shell(),cater_world(sway=True),data_tag(),intake,old)
        labels=bar_labels(percent=True)
        self.add(labels[0])
        new=budget("split")
        self.at("That absorbed portion splits again")
        self.play(ReplacementTransform(old,new),run_time=.8)
        self.at("A small slice builds new tissue")
        self.play(FadeIn(labels[2]),run_time=.4)
        self.at("The larger share fuels cellular respiration")
        self.play(FadeIn(labels[1]),run_time=.4)
        self.at("Its atoms leave")
        waves=heat(2.65,1.5,1.2,.85)
        atoms=VGroup(label("CO₂",1.23,2.20,30,INK),label("H₂O",4.10,2.20,30,BLUE))
        self.play(FadeOut(intake),run_time=.2)
        self.play(Create(waves),FadeIn(atoms),run_time=.3)
        self.at("its energy leaves as heat")
        self.play(FadeIn(label("heat",2.65,2.85,30,RED)),run_time=.35)
        self.finish()
        self.wait(1.8)

class S05Caveats(SpokenScene):
    def construct(self):
        parts=budget("split")
        self.add(shell(),cater_world(sway=True),data_tag(),intake_label(),parts,bar_labels())
        one=bracket(0,FOOD,-1.58,"growth = 10% of leaf eaten",GREEN)
        two=bracket(FRASS,ASSIMILATED,-1.58,"growth = 16.7% of assimilated",GREEN)
        self.at("Watch which total")
        self.play(Create(VGroup(*one[:3])),FadeIn(one[3]),run_time=.6)
        self.at("Growth is one share of food eaten")
        self.play(Indicate(parts[2],color=GREEN,scale_factor=1.04),run_time=.4)
        self.at("a larger share of mass absorbed")
        self.play(FadeOut(one[3]),ReplacementTransform(VGroup(*one[:3]),VGroup(*two[:3])),run_time=.3)
        self.play(FadeIn(two[3]),run_time=.2)
        self.at("Because respiration is found by subtraction")
        note=label("respired by difference · hides error",2,-2.52,26)
        self.play(FadeIn(note),Indicate(parts[1],color=RED,scale_factor=1.025),run_time=.5)
        self.at("any weighing error hides there")
        self.play(Indicate(note,color=RED,scale_factor=1.015),run_time=.5)
        self.at("Dry mass also only approximates energy")
        self.play(FadeOut(note),run_time=.2)
        self.play(FadeIn(label("dry mass approximates energy",2,-2.52,28)),run_time=.3)
        self.finish()

class S06Books(SpokenScene):
    def construct(self):
        self.add(shell(),cater_world(sway=True),data_tag().move_to([2,1.75,0]))
        parts=budget("split",y=.65,h=.9)
        parts[0].shift(LEFT*.10); parts[2].shift(RIGHT*.1)
        self.add(parts)
        numeric=label("0.60 + 0.75 + 0.15 = 1.50 g",2,-.13,30,mono=True)
        self.at("Every animal keeps the same books")
        self.play(Transform(parts,budget("split",y=.65,h=.9)),FadeIn(numeric),run_time=.7)
        eq=equation()
        self.at("Food taken in splits")
        self.play(FadeIn(VGroup(eq[0],eq[1])),run_time=.4)
        self.at("waste passed out")
        self.play(FadeIn(VGroup(eq[2],eq[3])),run_time=.4)
        self.at("energy lost as heat during respiration")
        self.play(FadeIn(VGroup(eq[4],eq[5])),run_time=.5)
        self.at("and new tissue kept")
        self.play(FadeIn(eq[6]),run_time=.4)
        gain=balance(True)
        desc=label("net gain\nstorage · growth · offspring",2,-.77,28,GREEN)
        self.at("Net gain funds storage")
        self.play(Create(gain),FadeIn(desc),run_time=.6)
        self.at("Net loss brings lost mass")
        loss=balance(False)
        lossdesc=label("net loss\nlost mass · fewer offspring · death",2,-.77,28,RED)
        self.play(Transform(gain,loss),FadeOut(desc),run_time=.45)
        self.play(FadeIn(lossdesc),run_time=.4)
        self.finish()


class S07Ectotherm(SpokenScene):
    def construct(self):
        self.add(shell(eq=True))
        habitat=desert()
        self.add(habitat)
        low=Rectangle(width=1.2,height=.3,color=RED,fill_color=RED,fill_opacity=.65).move_to([1.9,-1.9,0])
        header=label("Different ways to stay warm",2,1.55,32)
        self.add(Line([-.8,-2.05,0],[5.35,-2.05,0],color=GREY),low,
                 header,
                 Arrow([2,.40,0],[2,-.05,0],color=GOLD,buff=0))
        self.at("Not every animal pays the same respiration bill")
        self.play(FadeIn(label("reptile daily respiration\nschematic",2,-2.75,28,RED)),run_time=.5)
        self.at("Ectotherms like lizards")
        self.play(FadeOut(header),run_time=.2)
        self.play(FadeIn(label("ectotherm",2,1.55,38,GOLD)),run_time=.25)
        self.at("warm mainly from sunlight or hot rock")
        self.play(FadeIn(label("behavioural warming",2,.85,32)),
                  Indicate(habitat[3],color=GOLD,scale_factor=1.03),run_time=.6)
        self.at("Moving between sun and shade")
        self.play(habitat[4].animate.move_to([LX,-1.7,0]),run_time=1.4)
        self.at("an active desert iguana stay warm")
        self.play(FadeIn(stamp("often near 40 °C",2,-.55,GOLD,30)),run_time=.45)
        myth=label("cannot control temperature",2,-1.12,26)
        strike=Line(myth.get_left()+LEFT*.08,myth.get_right()+RIGHT*.08,color=RED,stroke_width=3)
        strike.layout_ok="covered"  # deliberate myth strike-through
        self.at("on far less food")
        self.play(FadeIn(myth),Create(strike),run_time=.55)
        self.finish()


class S08Endotherm(SpokenScene):
    def construct(self):
        self.add(shell(eq=True),pair_world())
        large=mouse(5.5).move_to([1.85,-.10,0])
        # Anchor the internal glow to the torso, rather than group centre.
        torso=large[2]
        glow=Ellipse(width=torso.width*.67,height=torso.height*.68,color=RED,
                     fill_color=RED,fill_opacity=.20).move_to(torso.get_center()+DOWN*.02)
        self.add(large)
        self.at("Endotherms like mammals and birds")
        self.play(FadeIn(label("endotherm",2,1.65,38,RED)),run_time=.4)
        self.at("They hold body temperature")
        self.play(FadeIn(glow),run_time=.5)
        self.at("using metabolic heat made inside")
        self.play(Create(heat(torso.get_x(),torso.get_y()-.27,.85,.52)),
                  FadeIn(label("metabolic heat",2,-1.55,32,RED)),run_time=.5)
        self.at("Fur or feathers trap that warmth")
        fur=VGroup(*[Line(torso.get_center()+np.array([torso.width*.48*np.cos(a),torso.height*.48*np.sin(a),0]),
                         torso.get_center()+np.array([torso.width*.55*np.cos(a),torso.height*.62*np.sin(a),0]),
                         color=INK,stroke_width=2) for a in np.linspace(1.25,2.7,12)])
        self.play(Create(fur),run_time=.6)
        self.at("cells must burn food constantly")
        flow=VGroup(T("food",30,GREEN),T("→",30,TEXT),T("metabolic heat",30,RED)).arrange(RIGHT,buff=.15).move_to([2,-2.65,0])
        self.play(FadeIn(flow),run_time=.4)
        self.finish()

class S09Question(SpokenScene):
    def construct(self):
        frame=prediction_frame()
        self.add(*frame[:9],frame[12])
        self.at("Picture a wild lizard and a wild mouse")
        self.play(FadeIn(frame[9]),run_time=.4)
        self.at("same body mass")
        self.play(Indicate(frame[2],color=TEXT,scale_factor=1.02),run_time=.5)
        self.at("which spends more energy each day")
        self.play(FadeIn(frame[11]),run_time=.45)
        self.at("roughly how much more")
        self.play(FadeIn(frame[10]),run_time=.5)
        self.finish()


class S10Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        frame=prediction_frame()
        self.add(frame)
        centre=np.array([-6.0,2.85,0])
        circle=Circle(.37,color=INK,stroke_opacity=.25).move_to(centre)
        clock=ValueTracker(5)
        ring=always_redraw(lambda: Arc(radius=.37,start_angle=PI/2,
            angle=-TAU*max(.001,clock.get_value()/5),color=GOLD,stroke_width=5).move_arc_center_to(centre))
        digit=always_redraw(lambda: label(str(max(1,int(np.ceil(clock.get_value())))),-6,2.85,26))
        rays=frame[1][0]
        rays.add_updater(lambda m,dt: m.set_stroke(opacity=.65+.3*np.sin(self.renderer.time*2)))
        self.add(circle,ring,digit)
        self.play(clock.animate.set_value(0),run_time=5,rate_func=linear)

class S11Reveal(SpokenScene):
    def construct(self):
        old=prediction_frame()
        self.add(old)
        p,bars,names,values=compare_plot()
        self.at("The mouse by a wide margin")
        selected=old[10][1]
        self.play(selected[0].animate.set_stroke(GOLD).set_fill(GOLD,opacity=.17),run_time=.4)
        self.at("At equal body mass")
        # Retain the chosen answer at top right throughout the rising bars.
        self.play(FadeOut(old[7]),FadeOut(old[8]),FadeOut(old[11]),FadeOut(old[12]),
                  FadeOut(old[10][0]),FadeOut(old[10][2]),
                  FadeOut(selected),FadeOut(old[0][3]),run_time=.2)
        selected.move_to([4.93,2.66,0])
        self.play(FadeIn(selected),run_time=.2)
        self.at("wild mammals spend roughly 12 times")
        start=bars[1].copy().stretch_to_fit_height(.015).align_to(bars[1],DOWN)
        self.add(start)
        self.play(Transform(start,bars[1]),run_time=.85)
        self.play(FadeIn(values[1]),FadeIn(source_tag()),run_time=.3)
        self.at("Birds spend roughly 20 times")
        stage=compare_frame()[1]
        self.play(FadeOut(old[1]),run_time=.2)
        self.play(FadeIn(stage),run_time=.25)
        bstart=bars[2].copy().stretch_to_fit_height(.015).align_to(bars[2],DOWN)
        self.add(bstart)
        self.play(Transform(bstart,bars[2]),FadeIn(names[2]),FadeIn(values[2]),run_time=.6)
        self.finish()
        self.wait(2.2)

class S12MouseShare(SpokenScene):
    def construct(self):
        old=compare_frame()
        self.add(*old)
        new=mouse_budgets()
        self.at("That daily heating bill reshapes the budget")
        # Preserve the carried frame and stage while the chart dissolves.
        self.play(FadeOut(VGroup(*old[2:])),run_time=.5)
        self.play(FadeIn(new[0]),FadeIn(new[2][0]),FadeIn(new[3]),run_time=.5)
        self.at("Fed the same dry plant food as the caterpillars")
        self.play(FadeOut(old[1]),run_time=.25)
        stage=VGroup(caterpillar(2.65).move_to([LX,1.15,0]),label("caterpillar",LX,.48,28),
                     mouse(2.65,fur=True).move_to([LX,-1.6,0]),label("mouse",LX,-2.40,28))
        self.play(FadeIn(stage),FadeIn(new[1]),FadeIn(new[2][1]),FadeIn(new[5]),run_time=.4)
        self.at("a mouse respires far more to stay warm")
        self.play(FadeIn(new[4]),Indicate(new[1][1],color=RED,scale_factor=1.025),run_time=.5)
        self.at("It keeps a smaller share as growth")
        self.play(FadeIn(label("higher heat bill → less growth",2,-2.45,30)),run_time=.4)
        self.finish()

class S13Repro(SpokenScene):
    def construct(self):
        self.add(shell(eq=True),water_world())
        surplus=Rectangle(width=5.5,height=.60,color=GREEN,fill_color=GREEN,
                          fill_opacity=.5).move_to([2,1.60,0])
        self.add(surplus,label("energy supply",2,2.16,28))
        seasons=VGroup(label("peak food → breeding",2,.42,34),
                       label("lean seasons → pause",2,-.50,34))
        # A seasonal supply schematic fills the ledger from the opening cue.
        season_icon=VGroup(Circle(.4,color=GOLD).move_to([-.70,-1.65,0]),
                           Arrow([0,-1.65,0],[3.8,-1.65,0],color=GREEN,buff=0),
                           label("seasonal timing · schematic",2,-2.65,28))
        self.add(season_icon)
        self.at("Energy supply also steers reproduction")
        self.play(Indicate(surplus,color=GREEN,scale_factor=1.02),run_time=.4)
        self.at("Some species time breeding to peak food")
        self.play(FadeIn(seasons[0]),run_time=.4)
        self.at("or pause during lean seasons")
        self.play(FadeIn(seasons[1]),surplus.animate.stretch_to_fit_width(2.1).move_to([2,1.6,0]),run_time=.4)
        self.at("In lab tests")
        self.play(FadeOut(seasons),FadeOut(season_icon),
                  surplus.animate.stretch_to_fit_width(5.5).move_to([2,1.6,0]),run_time=.35)
        loop=cloning()
        feeding=Arrow([2,1.2,0],[2,.87,0],buff=0,color=GREEN,
                      stroke_width=2.5,max_tip_length_to_length_ratio=.28)
        self.at("water fleas switched from cloning")
        self.play(FadeIn(loop),GrowArrow(feeding),run_time=.4)
        self.at("sexual resting eggs")
        preview=label("→ dormant eggs",4.80,.1,26)
        self.play(FadeIn(preview),run_time=.3)
        cues=VGroup(*[stamp(t,x,-1.95,TEXT,26) for t,x in zip(
            ("short days","crowding","food shortage"),(-.7,2.05,4.85))])
        self.play(FadeIn(cues),FadeOut(preview),run_time=.3)
        two=label("in these experiments: 2 cues alone\nproduce no sexual eggs",2,-2.86,26)
        self.play(FadeIn(two),run_time=.3)
        self.at("short days")
        self.play(cues[0][0].animate.set_stroke(GOLD).set_fill(GOLD,opacity=.17),run_time=.2)
        self.at("crowding")
        self.play(cues[1][0].animate.set_stroke(GOLD).set_fill(GOLD,opacity=.17),run_time=.2)
        self.at("food shortage")
        self.play(cues[2][0].animate.set_stroke(GOLD).set_fill(GOLD,opacity=.17),
                  surplus.animate.stretch_to_fit_width(1.65).move_to([2,1.6,0]).set_opacity(.40),run_time=.25)
        self.at("acting together")
        self.play(FadeOut(two),FadeOut(loop),FadeOut(feeding),run_time=.2)
        # Each broad protective case encloses a pair of filled dormant eggs.
        eggs=VGroup()
        for x in (1.05,2.1,3.15):
            case=RoundedRectangle(width=.85,height=.53,corner_radius=.2,
                color=INK,fill_color=INK,fill_opacity=.07).rotate(.18).move_to([x,.16,0])
            dots=VGroup(*[Ellipse(width=.18,height=.25,color=GREEN,fill_color=GREEN,fill_opacity=.8)
                         .move_to([x+dx,.16,0]) for dx in (-.17,.17)])
            eggs.add(VGroup(case,dots))
        self.play(FadeIn(eggs),FadeIn(label("sexual resting eggs (dormant)",2,-.85,28,GREEN)),
                  FadeIn(label("Kleiven, Larsson & Hobæk, 1992",2,-3.20,26)),run_time=.3)
        self.finish()
        self.wait(2)

class S14Idea(SpokenScene):
    def construct(self):
        self.add(shell(eq=True))
        animals=VGroup(caterpillar(2.6).move_to([LX,2.10,0]),label("caterpillar",LX,1.39,28),
                       lizard(2.6).move_to([LX,.15,0]),label("iguana",LX,-.45,28),
                       mouse(2.6,fur=True).move_to([LX,-1.75,0]),label("mouse",LX,-2.55,28))
        bar=budget("split",y=1.55,h=.62)
        seglabels=VGroup(label("waste",-.34,.89,26,ORANGE),label("respired",2.65,.89,26,RED),
                        label("growth",5.51,.89,26,GREEN))
        self.add(animals,bar,seglabels,label("computed dry-mass budget",2,2.13,26))
        rp=Plot((-.65,5.85,-2.1,-.35),(0,2),(0,20))
        rb,rv=VGroup(),VGroup()
        for x,v in zip((-.65,2.05,4.85),(1,12,20)):
            top=rp.pt(0,v)[1]
            rb.add(Rectangle(width=.9,height=top-rp.y0,color=RED,fill_color=RED,
                             fill_opacity=.7).move_to([x,(top+rp.y0)/2,0]))
            rv.add(label("1×" if v==1 else f"~{v}×",x,top+.23,28,RED))
        comparison=VGroup(rp.parts,rb,rv,label("computed · same body mass",2,.40,26),
            *[label(t,x,-2.43,26) for t,x in zip(("reptile","mammal","bird"),(-.65,2.05,4.85))])
        self.at("every organism balances the same ledger")
        self.play(FadeIn(comparison),run_time=.6)
        self.at("Food splits into waste")
        self.play(Indicate(bar[0],color=ORANGE,scale_factor=1.02),run_time=.5)
        self.at("energy lost as heat in respiration")
        self.play(Indicate(bar[1],color=RED,scale_factor=1.02),run_time=.5)
        self.at("growth or offspring")
        self.play(Indicate(bar[2],color=GREEN,scale_factor=1.04),run_time=.5)
        self.at("Keeping an internal furnace raises the spending side")
        self.play(Indicate(rb[1:],color=RED,scale_factor=1.02),run_time=.5)
        self.at("leaving a smaller share for growth")
        self.play(FadeIn(label("eaten = waste + respired + growth;\nwarmth raises the respiration bill",2,-3.21,28)),run_time=.4)
        self.finish()

class S15End(EndCard):
    LINE = "Every animal keeps books: internal warmth raises the respiration bill."

    def construct(self):
        mascot=hex_mascot(1.5)
        takeaway=label("Every animal keeps books:\ninternal warmth raises the respiration bill.",0,0,36)
        site=label(SITE_HOST,0,0,26,TEAL)
        group=VGroup(mascot,takeaway,site).arrange(DOWN,buff=.4)
        self.play(FadeIn(mascot),FadeIn(takeaway),run_time=.6)
        self.play(FadeIn(site),run_time=.3)
        self.play(Rotate(mascot.arm,angle=-.55,about_point=mascot.arm.get_start()),
                  rate_func=there_and_back,run_time=.8)
        self.finish()
