"""Energy budgets, chapter 2: revised connected schematic diagrams.

Shared CHAPTERS.md colours. Quantities derive from GPP=12000, respiration=5500,
10% trophic transfer and a 25% producer loss. Only the GPP bar and top-tier
linear zoom encode magnitude; pyramid widths and all habitats/cycles are
explicitly schematic. No molecular structures or hand-drawn data traces.
"""
from bp_style import *

ORANGE = "#F29E4C"
PURPLE = "#B39DDB"
CARBON = "#FFFFFF"
LESSON = "Energy Budgets, from One Animal to an Ecosystem"
GPP, RESP = 12000, 5500
NPP = GPP - RESP
TRANSFER, LOSS = .10, .25
BASE = np.array([100000 * TRANSFER**i for i in range(4)])
AFTER = BASE * (1 - LOSS)
TIER_Y = (-1.65, -.35, .95, 2.25)


def label(s, x, y, size=28, color=TEXT, mono=False):
    # Explicit extra leading keeps chemical subscripts clear of the next line.
    t = M(s, size, color, line_spacing=1.15) if mono else T(s, size, color, line_spacing=1.15)
    return t.move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width+.46, height=t.height+.34,
                         corner_radius=.12, stroke_color=color, stroke_width=2,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


def heading(s, color=TEXT, size=36):
    return label(s, 0, 3.35, size, color)


def arrow(a, b, color=TEXT, dashed=False):
    a, b = np.array(a), np.array(b)
    if len(a) == 2:
        a = np.append(a, 0)
        b = np.append(b, 0)
    if dashed:
        shaft = DashedLine(a, b, color=color, stroke_width=3, dash_length=.11)
        tip = Arrow(a, b, buff=0, color=color, stroke_width=0,
                    max_tip_length_to_length_ratio=.2, tip_length=.17).tip
        return VGroup(shaft, tip)
    return Arrow(a, b, buff=.035, color=color, stroke_width=3.5,
                 max_tip_length_to_length_ratio=.25, tip_length=.18)


def route(points, color=TEXT, dashed=False):
    """One continuous polyline, one arrowhead at the actual destination."""
    pts = [np.array([*p, 0]) if len(p) == 2 else np.array(p) for p in points]
    path = VMobject(color=color, stroke_width=3).set_points_as_corners(pts)
    if dashed:
        return VGroup(DashedVMobject(path, num_dashes=max(10, int(path.get_arc_length()*5))),
                      Arrow(pts[-2], pts[-1], buff=0, stroke_width=0, color=color,
                            tip_length=.17, max_tip_length_to_length_ratio=.3).tip)
    tip = Arrow(pts[-2], pts[-1], buff=0, color=color, stroke_width=0,
                tip_length=.17, max_tip_length_to_length_ratio=.3).tip
    return VGroup(path, tip)


class Plot:
    def __init__(self, box, xr, yr):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr

    def pt(self, x, y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0), 0.])


def plant(x, y, h=1.2):
    return VGroup(Line([x,y,0],[x,y+h,0],color=GREEN,stroke_width=5),
                  *[Ellipse(width=.48,height=.21,color=GREEN,fill_opacity=.8)
                    .rotate(a).move_to([x+dx,y+h*f,0])
                    for dx,f,a in [(-.2,.4,-.5),(.2,.62,.5),(-.2,.82,-.5)]])


def animal(x, y):
    return VGroup(Ellipse(width=.9,height=.48,color=CARBON,stroke_width=3),
                  Circle(.19,color=CARBON,stroke_width=3).move_to([.46,.16,0]),
                  Line([-.27,-.18,0],[-.35,-.4,0],color=CARBON),
                  Line([.23,-.18,0],[.3,-.4,0],color=CARBON)).move_to([x,y,0])


class Ecosystem:
    def __init__(self, dim=False, sun=True):
        self.ground = VGroup(
            Polygon([-6.7,-1.8,0],[-1.5,-1.8,0],[.4,-2.3,0],[6.7,-2.3,0],
                    [6.7,-3.55,0],[-6.7,-3.55,0],stroke_width=0,
                    fill_color="#493B30",fill_opacity=.5),
            Polygon([-.8,-1.65,0],[6.7,-1.65,0],[6.7,-2.95,0],[.6,-2.95,0],
                    stroke_width=0,fill_color=BLUE,fill_opacity=.17),
            Line([-6.7,-1.8,0],[-1.5,-1.8,0],color=GREEN,stroke_width=3),
            Line([-.8,-1.65,0],[6.7,-1.65,0],color=BLUE,stroke_width=2))
        self.life = VGroup(plant(-5.7,-1.8,1.55),plant(-4.65,-1.8,1.15),
                           animal(-3,-1.35),plant(1.2,-2.75,.75),plant(2.1,-2.75,.95),
                           *[Dot([3.5+i*.18,-2.5+(i%2)*.16,0],radius=.07,color=GREEN) for i in range(5)])
        origin = np.array([-5.6,2.1,0])
        beams = VGroup()
        for end in [np.array([-5.0,-.3,0]), np.array([1.2,-1.95,0]), np.array([3.9,-2.25,0])]:
            start = origin+(end-origin)/np.linalg.norm(end-origin)*.48
            beams.add(arrow(start,end,GOLD))
        self.sun = VGroup(Circle(.38,color=GOLD,fill_opacity=.75).move_to(origin),beams)
        self.tag = label("schematic",-5.55,-3.3,26)
        self.all = VGroup(self.ground,self.life,self.tag)
        if sun:
            self.all.add(self.sun)
        if dim:
            self.ground.set_opacity(.085)
            self.life.remove(*list(self.life[1:]))
            self.life.set_opacity(.10)
            self.sun[1].remove(*list(self.sun[1]))
            self.sun.set_opacity(.12)
        # Small continuous, unobtrusive motion in the actual water reservoir.
        self.ripples = VGroup(*[Line([x,-2.82,0],[x+.4,-2.82,0],color=BLUE,stroke_width=1.5)
                               .set_opacity(.12 if dim else .45) for x in (1.0,2.8,4.5)])
        for m in self.ripples:
            m.phase = m.get_x()
            m.add_updater(lambda obj,dt: obj.shift(RIGHT*.035*dt))
        self.all.add(self.ripples)


def heat(x,y):
    return VGroup(*[VMobject(color=RED,stroke_width=3.5).set_points_smoothly(
        [[x+dx,y,0],[x+dx+.14,y+.18,0],[x+dx-.05,y+.36,0],[x+dx+.1,y+.54,0]])
        for dx in (-.18,.18)])


def drifting_heat(x=5.8, y=.1, faint=False):
    waves = VGroup(*[heat(x-i*.8,y+(i%2)*.4).set_opacity(.28 if faint else .9) for i in range(3)])
    for i,m in enumerate(waves):
        m.add_updater(lambda obj,dt: obj.shift(RIGHT*.22*dt))
        m.add_updater(lambda obj: obj.shift(LEFT*2.4) if obj.get_x()>6.7 else None)
    return waves


def pyramid(values=BASE, unknown=False, factor=1., x=-1.55, changes=False):
    tiers=VGroup()
    for i,(v,name) in enumerate(zip(values,("producers","primary","secondary","tertiary"))):
        w=(7.8-i*1.45)*factor
        y=TIER_Y[i]
        shape=Polygon([x-w/2,y-.43,0],[x+w/2,y-.43,0],
                      [x+w/2-.26,y+.43,0],[x-w/2+.26,y+.43,0],
                      color=GREEN,stroke_width=2,fill_opacity=.22)
        if unknown and i:
            shape=DashedVMobject(shape,num_dashes=32)
        value='?' if unknown and i else f'{v:,.0f}'
        text=f'{name}: {value}'
        if changes and i in (1,2):
            text=f'{BASE[i]:,.0f} → {v:,.0f}'
        tiers.add(VGroup(shape,label(text,x,y,28,GREEN)))
    return tiers


def pyramid_notes():
    return VGroup(label("kJ m⁻² yr⁻¹",2.6,2.82,26),
                  label("computed: 10% model · widths not to scale",0,-3.12,26))


def pyramid_losses(p):
    h=VGroup(); d=VGroup()
    for tier in p:
        right=tier[0].get_right(); left=tier[0].get_left()
        h.add(arrow(right+RIGHT*.05,[4.5,right[1],0],RED),heat(4.9,right[1]-.25))
        # Waste leaves each tier into a separate left-hand downward lane.
        d.add(arrow(left+LEFT*.1,left+LEFT*.1+DOWN*.5,ORANGE))
    return VGroup(h,d,label("heat",5.8,1.6,28,RED),label("detritus",-5.7,-2.55,28,ORANGE))


def ash_band():
    g=VGroup(*[Ellipse(width=.65,height=.25,color=GREY,stroke_width=0,fill_opacity=.7)
               .move_to([-6.25+i*.36,1.2+(i%2)*.1,0]) for i in range(5)])
    g.add_updater(lambda m,dt: m.shift(RIGHT*.012*dt))
    return g


def top_inset(value=None):
    p=Plot((3.35,6.25,-.5,.5),(0,100),(0,1))
    val=100 if value is None else value
    end=p.pt(val,0)[0]
    ref=Rectangle(width=p.x1-p.x0,height=.48,color=TEXT,stroke_width=2).move_to([4.8,.5,0])
    fill=Rectangle(width=end-p.x0,height=.48,stroke_width=0,fill_color=GREEN,fill_opacity=.85)
    fill.move_to([(p.x0+end)/2,.5,0])
    return VGroup(label("top: linear zoom",4.8,1.55,28),ref,fill,
                  label("100 → ?" if value is None else f"100 → {value:.0f}",4.8,-.25,30,GREEN),
                  label("kJ m⁻² yr⁻¹",4.8,-.85,26))


def predict_frame():
    e=Ecosystem(dim=True)
    e.sun.set_opacity(.08)
    e.sun[1].add(arrow([-5.6,1.6,0],[-5.3,-.1,0],GOLD).set_opacity(.12))
    p=pyramid(AFTER,unknown=True,factor=.82)
    inset=top_inset()
    q=heading("Producers drop 25%. What happens at the top?",size=34)
    notes=VGroup(label("producer output: −25%",-1.55,-2.5,28,GREEN),
                 label("10% model · widths not to scale",-.2,-3.12,26))
    whole=VGroup(e.all,ash_band(),p,inset,notes,q)
    return whole,p,inset,q


def badge(s,color):
    return VGroup(Circle(.27,color=color,fill_color=BG,fill_opacity=1),T(s,28,color))


def orbit(mob,points,seconds=5):
    # A rounded closed lane has no spline overshoot into neighbouring labels.
    pts=np.array(points)
    lo,hi=pts.min(axis=0),pts.max(axis=0)
    width,height=hi-lo
    path=RoundedRectangle(width=width,height=height,
                          corner_radius=min(.28,height/3,width/3)).move_to([*(lo+hi)/2,0])
    samples=np.linspace(0,1,160,endpoint=False)
    mob.phase=min(samples,key=lambda a: np.linalg.norm(path.point_from_proportion(a)[:2]-pts[0]))
    def update(m,dt):
        m.phase=(m.phase+dt/seconds)%1
        m.move_to(path.point_from_proportion(m.phase))
    mob.add_updater(update)
    return mob


class S00Title(TitleCard):
    TITLE="Energy Flows, Atoms Return"
    LESSON=LESSON

    def construct(self):
        e=Ecosystem()
        e.life.set_opacity(.65)
        self.add(e.all,drifting_heat(faint=True),label(self.LESSON,0,3.05,26),
                 label("Energy Flows,\nAtoms Return",1.9,1.45,50))
        self.wait(2)


class S01Question(SpokenScene):
    def construct(self):
        e=Ecosystem()
        h=drifting_heat(5.8,.15)
        self.add(e.all,h,heat(-4.5,-.4),heat(-2.7,-.8))
        self.at("leaks heat")
        self.play(FadeIn(label("heat leaves",5.1,-.55,32,RED)),run_time=.4)
        self.at("Heat never")
        self.play(Indicate(h,color=RED,scale_factor=1.03),run_time=.7)
        self.at("If energy keeps escaping")
        self.play(FadeIn(label("Why does life\nnot run out?",2,2.35,40)),run_time=.5)
        self.finish()


class S02Autotrophs(SpokenScene):
    def construct(self):
        e=Ecosystem()
        self.add(e.all)
        self.at("Producers keep")
        self.play(Indicate(e.sun[1],color=GOLD,scale_factor=1.01),run_time=1)
        self.at("Photosynthetic producers")
        names=VGroup(stamp("autotrophs (producers)",-2.7,.25,GREEN,30),
                     Line([-3.7,-.1,0],[-4.65,-1.1,0],color=GREEN),
                     Line([-.8,-.1,0],[1.1,-2.1,0],color=GREEN),
                     Line([-.1,.1,0],[3.8,-2.45,0],color=GREEN))
        self.play(FadeOut(e.sun[1]),run_time=.25)
        self.play(FadeIn(names),run_time=.4)
        self.at("Ecologists separate")
        self.at("biomass")
        self.play(FadeIn(stamp("biomass: stock now\ng m⁻²",3.6,1.9,GREEN,30)),run_time=.5)
        self.at("from primary productivity")
        self.play(FadeIn(stamp("productivity: rate\nkJ m⁻² yr⁻¹",3.6,.1,GOLD,30)),run_time=.5)
        self.finish()


class S03GppNpp(SpokenScene):
    def construct(self):
        e=Ecosystem(dim=True)
        left,right=-4.8,6.1
        p=Plot((left,right,-.1,2.05),(0,GPP),(0,1))
        split=p.pt(RESP,0)[0]
        outline=Rectangle(width=right-left,height=2.15,color=GOLD,stroke_width=3,
                          fill_color=GOLD,fill_opacity=.15).move_to([(left+right)/2,.975,0])
        self.add(e.all,outline,label("GPP: 12,000 kJ m⁻² yr⁻¹",.65,2.6,32,GOLD))
        self.at("Forest studies find")
        red=Rectangle(width=split-left,height=2.15,stroke_width=0,fill_color=RED,fill_opacity=.2)
        red.move_to([(left+split)/2,.975,0])
        self.play(FadeIn(red),FadeIn(label("producer respiration\n5,500",(left+split)/2,.975,30,RED)),run_time=.6)
        self.at("though that share varies widely")
        caveat=label("Share varies widely",.65,-.65,28)
        self.play(FadeIn(caveat),run_time=.4)
        self.at("What remains")
        green=Rectangle(width=right-split,height=2.15,stroke_width=0,fill_color=GREEN,fill_opacity=.2)
        green.move_to([(split+right)/2,.975,0])
        eq=VGroup(T("NPP",30,GREEN),T("=",30),T("GPP",30,GOLD),T("−",30),
                  T("producer respiration",30,RED)).arrange(RIGHT,buff=.16).move_to([0,3.4,0])
        self.play(FadeIn(green),FadeIn(label("NPP: 6,500\nkJ m⁻² yr⁻¹",(split+right)/2,.975,30,GREEN)),
                  FadeIn(eq),FadeIn(label("lab seedlings: +2.39 g mean dry mass (simulated)",.65,-1.2,28,GREEN)),run_time=.6)
        self.play(FadeIn(label("computed · model example",.65,-2.4,28)),run_time=.4)
        self.at("or NPP")
        self.play(Indicate(green,color=GREEN,scale_factor=1.01),run_time=.5)
        self.finish()


def vent_world():
    water=Rectangle(width=14,height=11,stroke_width=0,fill_color=BLUE,fill_opacity=.035).move_to([0,1.4,0])
    seabed=Polygon([-7,-3.55,0],[-7,-2.5,0],[-2,-2.5,0],[-1.4,-1.8,0],
                   [-.9,-2.5,0],[7,-2.5,0],[7,-3.55,0],fill_color="#493B30",fill_opacity=.65,stroke_width=0)
    plume=VGroup(*[arrow([-1.4,-1.8,0],[-1.4+dx,.5,0],GOLD) for dx in (-.6,0,.6)])
    microbes=VGroup(*[Dot([-2.5+(i%4)*.65,.25+(i//4)*.5,0],radius=.1,color=GREEN) for i in range(8)])
    animals=VGroup(Ellipse(width=.9,height=.5,color=CARBON).move_to([3.5,-2.15,0]),
                   *[Line([4.7+dx,-2.5,0],[4.7+dx,-1.3,0],color=CARBON,stroke_width=7) for dx in (-.3,0,.3)])
    return VGroup(water,seabed,plume,microbes,animals)


def vent_annotations():
    return VGroup(heading("Galápagos Rift, 1977: no sunlight"),
                  label("chemosynthesis",-1.4,1.45,32,GREEN),
                  label("H₂S:",-4.65,-.25,30,GOLD),label("chemical energy",-4.65,-.95,28,GOLD),
                  label("Some chemosynthetic microbes",2.9,2.5,28),
                  label("work without O₂",3.3,1.8,28),
                  VGroup(*[stamp(s,4.3,y,CARBON,28) for s,y in zip(("carbohydrates","lipids","proteins"),(.8,0,-.8))]),
                  label("heterotrophs",4.3,-3.15,28),
                  arrow([.1,-.4,0],[2.9,-1.8,0],GREEN))


class S04Chemo(SpokenScene):
    def construct(self):
        e=Ecosystem()
        e.all.remove(e.tag)
        vent=vent_world().shift(DOWN*7)
        # Translating the entire world is a continuous downward camera pan.
        # Deep water fills the travel distance; the schematic tag stays fixed.
        depth=Rectangle(width=14,height=12,stroke_width=0,fill_color=BLUE,fill_opacity=.04).move_to([0,-7,0])
        self.add(depth,e.all,vent,e.tag)
        self.at("Light is not")
        self.play(e.all.animate.shift(UP*7),vent.animate.shift(UP*7),depth.animate.shift(UP*7),run_time=2.4)
        self.remove(e.all,depth)
        a=vent_annotations()
        self.play(FadeIn(a[0]),run_time=.3)
        self.at("At deep sea vents")
        self.play(Indicate(vent[2],color=GOLD,scale_factor=1.02),run_time=.5)
        self.at("bacteria act")
        self.play(FadeIn(a[1]),run_time=.5)
        self.at("They run chemosynthesis")
        self.play(FadeIn(a[2]),FadeIn(a[3]),run_time=.5)
        self.at("like hydrogen sulfide")
        self.play(FadeIn(a[6]),FadeIn(a[7]),GrowArrow(a[8]),run_time=.6)
        self.at("and some work")
        self.play(FadeIn(a[4]),FadeIn(a[5]),run_time=.5)
        self.at("Heterotrophs everywhere")
        self.play(Indicate(vent[4],color=CARBON,scale_factor=1.03),run_time=.5)
        self.finish()


def foodweb():
    ys=(-1.9,-.45,1.,2.45)
    nodes=VGroup(*[stamp(s,-1.9,y,GREEN,28) for s,y in zip(
        ("producers","primary consumers","secondary consumers","tertiary consumers"),ys)])
    links=VGroup(*[arrow(nodes[i].get_top(),nodes[i+1].get_bottom(),GREEN) for i in range(3)])
    decom=stamp("decomposers",4.75,-2.25,ORANGE,28)
    dead=VGroup()
    # All starts touch a source box; destinations fan out across the actual box.
    for i,node in enumerate(nodes):
        end=np.array([3.65+i*.7,decom.get_top()[1],0])
        start=node.get_right()
        dead.add(route([start,(2.2+i*.7,ys[i]),end],ORANGE,True))
    return nodes,links,decom,dead


class S05Foodweb(SpokenScene):
    def construct(self):
        v=vent_world(); a=vent_annotations()
        e=Ecosystem(); e.all.remove(e.tag); e.all.shift(UP*7)
        self.add(v,a,e.all,e.tag)
        self.at("Back in sunlit water")
        self.play(v.animate.shift(DOWN*7),a.animate.shift(DOWN*7),e.all.animate.shift(DOWN*7),run_time=2.2)
        self.remove(v,a)
        nest=heading("population → community → ecosystem → biome",size=30)
        self.at("ecologists nest life")
        self.play(FadeIn(nest),run_time=.4)
        nodes,links,decom,dead=foodweb()
        self.at("Food webs link")
        self.play(e.ground.animate.set_opacity(.085),e.life.animate.set_opacity(.1),
                  e.sun[0].animate.set_opacity(.12),FadeOut(e.sun[1]),FadeIn(nodes),run_time=.7)
        self.at("Arrows always point")
        self.play(FadeIn(links),FadeOut(nest),FadeIn(heading("Arrows: food → eater",GREEN)),run_time=.6)
        self.at("Dead matter from every level")
        self.play(FadeIn(decom),Create(dead),FadeIn(label("detritus",5.7,2.,28,ORANGE)),run_time=.6)
        self.finish()


class S06Pyramid(SpokenScene):
    def construct(self):
        e=Ecosystem(dim=True); nodes,links,decom,dead=foodweb()
        self.add(e.all,nodes,links,decom,dead,heading("Arrows: food → eater",GREEN))
        h=VGroup(*[heat(-5.7,y) for y in (-1.7,-.2,1.3)])
        self.at("respiration leaks heat")
        self.play(FadeIn(h),run_time=.4)
        self.at("waste drops out")
        self.play(Indicate(dead,color=ORANGE,scale_factor=1.01),run_time=.5)
        self.at("and much food goes uneaten")
        note=label("Uneaten food lowers whole-level transfer",0,-3.12,28,ORANGE)
        self.play(FadeIn(note),run_time=.4)
        self.at("So an energy pyramid")
        p=pyramid(); losses=pyramid_losses(p)
        self.play(*[FadeOut(m) for m in (links,decom,dead,h,note,self.mobjects[5])],
                  ReplacementTransform(nodes,p),run_time=.7)
        self.add(heading("Energy rate: always upright",GREEN))
        notes=pyramid_notes()
        self.play(FadeIn(losses),FadeIn(notes),run_time=.5)
        self.at("A rough model")
        caveats=VGroup(label("10% is a rough model, not a law",.2,-2.75,28),
                       label("synthesis average near 6%",.2,-3.35,28))
        self.remove(notes[1])
        self.play(FadeIn(caveats),run_time=.4)
        self.at("though real transfers vary widely")
        self.play(Indicate(caveats[0],color=TEXT,scale_factor=1.01),run_time=.5)
        self.at("and one large synthesis")
        self.play(Indicate(caveats[1],color=TEXT,scale_factor=1.01),run_time=.5)
        self.finish()


def small_energy():
    return VGroup(*[Polygon([-4.6-w/2,-1.8+i*1.1,0],[-4.6+w/2,-1.8+i*1.1,0],
                            [-4.6+w/2-.2,-.95+i*1.1,0],[-4.6-w/2+.2,-.95+i*1.1,0],
                            color=GREEN,fill_opacity=.22)
                   for i,w in enumerate((3.2,2.6,2,1.4))])


class S07Biomass(SpokenScene):
    def construct(self):
        e=Ecosystem(dim=True)
        p=small_energy()
        self.add(e.all,p,heading("Biomass: living mass now"),
                 label("energy rate\nalways upright",-4.6,-2.65,28,GREEN))
        normal=VGroup(Rectangle(width=4.8,height=1.2,color=GREEN,fill_opacity=.23).move_to([2,-1.2,0]),
                      Rectangle(width=3,height=1.2,color=GREEN,fill_opacity=.23).move_to([2,.5,0]))
        self.at("It weighs living mass")
        self.play(FadeIn(normal),FadeIn(label("phytoplankton",2,-1.2,28,GREEN)),
                  FadeIn(label("zooplankton",2,.5,28,GREEN)),run_time=.6)
        self.at("Usually it narrows")
        self.play(Indicate(normal,color=GREEN,scale_factor=1.01),run_time=.6)
        self.at("Yet fast")
        self.play(FadeIn(label("English Channel · schematic",2,2,28)),run_time=.5)
        self.at("can be grazed so fast")
        self.play(normal[0].animate.stretch_to_fit_width(3.4),normal[1].animate.stretch_to_fit_width(5.5),run_time=1.1)
        self.at("The biomass pyramid inverts")
        self.play(FadeIn(label("biomass stock: can invert",2,-2.65,28,GREEN)),run_time=.5)
        self.at("while the energy pyramid stays upright")
        self.play(Indicate(p,color=GREEN,scale_factor=1.02),run_time=.5)
        self.finish()


class S08Question(SpokenScene):
    def construct(self):
        e=Ecosystem(dim=True); p=pyramid(); ash=ash_band()
        e.sun[1].add(arrow([-5.6,1.6,0],[-5.3,-.1,0],GOLD).set_opacity(.3))
        title=heading("Ash dims sunlight",GOLD)
        self.add(e.all,p,ash,title,pyramid_notes())
        self.at("cutting producer output")
        whole,target,inset,q=predict_frame()
        self.play(ReplacementTransform(p,target),FadeIn(inset),run_time=.8)
        self.at("Transfer per step stays the same")
        self.play(ReplacementTransform(title,heading("Transfer per step unchanged",size=34)),run_time=.4)
        self.at("What happens to the top level")
        self.clear()
        self.add(whole)
        self.finish()


class S09Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.add(predict_frame()[0])
        ring=Circle(.36,color=TEXT,stroke_width=3).move_to([5.95,2.65,0])
        n=label("5",5.95,2.65,28)
        self.add(ring,n)
        for sec in range(5,0,-1):
            n.become(label(str(sec),5.95,2.65,28))
            progress=Arc(radius=.36,start_angle=PI/2,angle=-TAU*sec/5,color=GOLD,stroke_width=5).shift([5.95,2.65,0])
            self.add(progress)
            self.wait(1)
            self.remove(progress)


class S10Reveal(SpokenScene):
    def construct(self):
        whole,p,inset,q=predict_frame()
        self.add(whole)
        self.at("In this model")
        self.play(ReplacementTransform(q,heading("In this model, every level drops 25%",GREEN,size=34)),run_time=.5)
        self.at("energy at every consumer level")
        target=pyramid(AFTER,factor=.82,changes=True)
        zoom=top_inset(AFTER[-1])
        self.play(ReplacementTransform(p,target),ReplacementTransform(inset,zoom),run_time=1)
        self.at("With less energy reaching the top")
        self.play(Indicate(zoom[2],color=GREEN,scale_factor=1.01),run_time=.6)
        self.at("That top level may not")
        self.play(FadeIn(label("Top level\nmay vanish",4.8,-1.85,28,RED)),run_time=.5)
        self.play(zoom[2].animate.set_opacity(.1),run_time=.35)
        self.play(zoom[2].animate.set_opacity(.85),run_time=.35)
        self.at("Changes at the producer base")
        bracket=VGroup(Line([2.6,-2.1,0],[2.6,2.7,0],color=TEXT),
                       Line([2.25,2.7,0],[2.6,2.7,0],color=TEXT),
                       Line([2.25,-2.1,0],[2.6,-2.1,0],color=TEXT))
        self.play(FadeIn(bracket),ReplacementTransform(whole[4][0],
                  label("less at the base → less at every level",0,-2.65,28)),run_time=.5)
        self.finish()


class S11Oneway(SpokenScene):
    def construct(self):
        e=Ecosystem(dim=True)
        e.life.set_opacity(.9)
        p=pyramid(AFTER,factor=.82)
        decom=stamp("decomposers",2.5,-2.9,ORANGE,28)
        entry=arrow([-5.0,.15,0],p[0][0].get_left(),GOLD)
        outputs=VGroup(*[arrow(t[0].get_right(),[6.3,TIER_Y[i],0],RED) for i,t in enumerate(p)])
        outputs.add(arrow(decom.get_right(),[6.3,-2.9,0],RED))
        self.add(e.all,p,decom,entry,heading("Energy: one way",GOLD),
                 label("sun /\nchemistry",-5.6,.85,28,GOLD))
        self.at("out as heat")
        self.play(FadeIn(outputs),FadeIn(label("heat",5.8,2.85,28,RED)),run_time=.6)
        self.at("Decomposers do not recycle")
        # This attempted return ends at the real land plant, above the soil.
        pts=[decom.get_left(),(-6.5,-2.9),(-6.5,-.1),(-5.7,-.35)]
        back=route(pts,RED,True)
        cross=Cross(stroke_color=RED,stroke_width=5).scale(.24).move_to([-3.2,-2.9,0])
        no=label("no energy recycled",-2.3,-2.4,28,RED)
        self.play(Create(back),FadeIn(cross),FadeIn(no),run_time=.6)
        self.at("They respire dead tissue")
        self.play(Indicate(decom,color=ORANGE,scale_factor=1.02),run_time=.6)
        self.at("while freeing raw atoms")
        self.play(FadeOut(back),FadeOut(cross),FadeOut(no),run_time=.3)
        path=route(pts,CARBON)
        motion=VMobject().set_points_as_corners([[1,-2.9,0],[-5.9,-2.9,0],
                                                [-6.5,-2.4,0],[-6.5,.8,0],[-5.7,.1,0]])
        atoms=VGroup(*[Dot(radius=.065,color=CARBON) for _ in range(5)])
        for i,d in enumerate(atoms):
            d.phase=i/5
            def drift(m,dt):
                m.phase=(m.phase+dt/3)%1
                m.move_to(motion.point_from_proportion(m.phase))
            d.add_updater(drift)
        self.play(FadeIn(path),FadeIn(atoms),FadeIn(label("atoms return",-2.3,-2.4,28)),run_time=.4)
        self.finish()


def water_diagram():
    # Evaporation begins on the carried ocean; rain returns on the far right.
    cloud=VGroup(*[Ellipse(width=1.2,height=.6,color=BLUE,fill_opacity=.1)
                   .move_to([-1.1+i*.7,2.3+(i%2)*.18,0]) for i in range(4)])
    leaf=plant(-4.5,-1.8,1.1)
    lines=VGroup(route([(2,-1.65),(2,2.35),(.9,2.35)],BLUE),
                 route([(-4.5,-.7),(-4.5,2.35),(-1.7,2.35)],BLUE),
                 route([(1.6,2.35),(5.8,2.35),(5.8,-1.65)],BLUE),
                 route([(5.4,-2.75),(1,-2.75)],BLUE))
    labs=VGroup(label("evaporation",3.35,.15,28,BLUE),
                label("transpiration",-3,.25,28,BLUE),
                label("condensation",0,3.1,28,BLUE),
                label("precipitation",4.4,1.1,28,BLUE),
                label("oceans",3.8,-2.25,28,BLUE),label("soil",-3,-2.65,28),
                label("Water: reservoirs ↔ organisms",0,-3.25,30))
    return VGroup(cloud,leaf,lines,labs)


def carbon_diagram():
    air=stamp("air: CO₂",0,2.2,CARBON,30)
    prod=stamp("producers",-4.5,-.25,GREEN,28)
    cons=stamp("consumers",-.2,-.25,GREEN,28)
    dec=stamp("decomposers",4.2,-.25,ORANGE,28)
    fossil=stamp("fossil fuels",4.2,-2.45,CARBON,28)
    nodes=VGroup(air,prod,cons,dec,fossil)
    photo=route([air.get_left(),(-4.5,2.2),prod.get_top()],GREEN)
    feed=arrow(prod.get_right(),cons.get_left(),GREEN)
    dead=arrow(cons.get_right(),dec.get_left(),ORANGE)
    resp=VGroup(route([prod.get_top()+RIGHT*.45,(-2.2,1.1),(-.7,1.1),air.get_bottom()+LEFT*.4],CARBON),
                arrow(cons.get_top(),air.get_bottom(),CARBON),
                route([dec.get_top(),(2.4,1.1),(2.4,2.2),air.get_right()],CARBON))
    combustion=route([fossil.get_right(),(6.3,-2.45),(6.3,2.9),(0,2.9),air.get_top()],CARBON)
    labs=VGroup(label("photosynthesis",-4.4,2.9,28,GREEN),
                label("respiration",-2.8,1.8,28,CARBON),
                label("decomposition",4.4,1.35,28,CARBON),
                label("combustion",5.1,-1.35,28,CARBON),
                label("soil",-4.5,-2.45,28),label("oceans",-.2,-2.45,28),
                heading("Carbon returns to air",size=34))
    c=orbit(badge("C",CARBON),[(-2.2,-.95),(-2.2,-1.85),(1.9,-1.85),(1.9,-.95),(-2.2,-.95)],7)
    return VGroup(nodes,photo,feed,dead,resp,combustion,labs,c)


class S12WaterCarbon(SpokenScene):
    def construct(self):
        e=Ecosystem(dim=True,sun=False)
        water=water_diagram()
        self.add(e.all,water)
        self.at("Water evaporates")
        self.play(Indicate(water[2][0],color=BLUE,scale_factor=1.01),run_time=.5)
        self.at("transpires from leaves")
        self.play(Indicate(water[1],color=GREEN,scale_factor=1.02),run_time=.5)
        self.at("condenses")
        self.play(Indicate(water[0],color=BLUE,scale_factor=1.02),run_time=.4)
        self.at("Carbon enters producers")
        carbon=carbon_diagram()
        self.play(FadeOut(water),FadeIn(carbon),run_time=.45)
        self.at("then returns through respiration")
        self.play(Indicate(carbon[4],color=CARBON,scale_factor=1.01),run_time=.4)
        self.at("decomposition")
        self.play(Indicate(carbon[0][3],color=ORANGE,scale_factor=1.01),run_time=.4)
        self.at("and combustion")
        self.play(Indicate(carbon[5],color=CARBON,scale_factor=1.01),run_time=.4)
        self.finish()


def nitrogen_diagram():
    air=stamp("air: ~78% N₂",-4.25,2.35,TEAL,30)
    ammonia=stamp("NH₃",-4.25,.3,TEAL,30)
    ammonium=stamp("NH₄⁺",-4.25,-2.,TEAL,30)
    nitrate=stamp("nitrite → nitrate",.25,-2.,TEAL,28)
    prod=stamp("producers",4.1,.4,GREEN,28)
    nodes=VGroup(air,ammonia,ammonium,nitrate,prod)
    fixation=arrow(air.get_bottom(),ammonia.get_top(),TEAL)
    proton=arrow(ammonia.get_bottom(),ammonium.get_top(),TEAL)
    nitrification=arrow(ammonium.get_right(),nitrate.get_left(),TEAL)
    assimilation=route([nitrate.get_right(),(4.1,-2),prod.get_bottom()],TEAL)
    denit=route([nitrate.get_top(),(.25,2.35),air.get_right()],TEAL)
    ammonification=route([prod.get_right(),(6.15,.4),(6.15,-3.05),(-4.25,-3.05),ammonium.get_bottom()],TEAL)
    labels=VGroup(label("microbial fixation",-2.15,1.3,28,TEAL),
                  label("NH₃ + H⁺ → NH₄⁺",-1.95,-.85,28,TEAL),
                  label("nitrification",-.95,-2.7,28,TEAL),
                  label("assimilation",2.7,-.85,28,TEAL),
                  label("denitrification",2.5,2.65,28,TEAL),
                  label("low O₂",1.45,1.7,28,TEAL),
                  label("ammonification",3.3,-2.7,28,TEAL),
                  heading("Nitrogen: microbes close the loop",TEAL,size=34),
                  Line([1.05,2.65,0],[.3,2.35,0],color=TEAL,stroke_width=2))
    return VGroup(nodes,fixation,proton,nitrification,assimilation,denit,ammonification,labels)


def phosphorus_diagram():
    rock=stamp("rock",-4.8,1.2,PURPLE,30)
    soil=stamp("soil + water\nPO₄³⁻",-.9,-1.85,PURPLE,30)
    life=stamp("producers + consumers",3.6,1.2,GREEN,28)
    weather=route([rock.get_bottom(),(-4.8,-1.85),soil.get_left()],PURPLE)
    uptake=route([soil.get_top(),(-.9,1.2),life.get_left()],PURPLE)
    ret=route([life.get_right(),(6.25,1.2),(6.25,-2.95),(-.9,-2.95),soil.get_bottom()],PURPLE)
    labs=VGroup(heading("Phosphorus: no major gas phase",PURPLE,size=34),
                label("weathering",-3.5,-.35,28,PURPLE),
                label("uptake",.35,1.9,28,PURPLE),
                label("decomposition",4.2,-1.2,28,PURPLE),
                label("excretion",4.2,-1.9,28,PURPLE))
    cloud=VGroup(*[Ellipse(width=.7,height=.35,color=PURPLE).move_to([-5.4+i*.4,2.6,0]) for i in range(3)])
    cross=Cross(cloud,stroke_color=PURPLE,stroke_width=4)
    p=orbit(badge("P",PURPLE),[(.9,.35),(2.25,.35),(2.25,-2.2),(.9,-2.2),(.9,.35)],4.5)
    return VGroup(rock,soil,life,weather,uptake,ret,labs,cloud,cross,p)


class S13NitrogenPhosphorus(SpokenScene):
    def construct(self):
        e=Ecosystem(dim=True,sun=False)
        n=nitrogen_diagram()
        self.add(e.all,n)
        # Direct use is explicitly blocked; microbial route stays visible.
        direct=arrow(n[0][0].get_right(),n[0][4].get_top(),TEAL,True)
        cross=Cross(stroke_color=TEAL,stroke_width=4).scale(.23).move_to(direct.get_center())
        self.at("yet most organisms cannot")
        self.play(FadeOut(n[7][5]),FadeIn(direct),FadeIn(cross),run_time=.4)
        self.at("Soil microbes fix")
        self.play(FadeOut(direct),FadeOut(cross),FadeIn(n[7][5]),Indicate(n[1],color=TEAL,scale_factor=1.01),run_time=.5)
        self.at("which takes up hydrogen ions")
        self.play(Indicate(n[2],color=TEAL,scale_factor=1.01),run_time=.5)
        self.at("Phosphorus has no major gas phase")
        p=phosphorus_diagram()
        self.play(FadeOut(n),FadeIn(p),run_time=.45)
        self.at("weathering rock releases phosphate")
        self.play(Indicate(p[3],color=PURPLE,scale_factor=1.01),run_time=.5)
        self.finish()


class S14Idea(SpokenScene):
    def construct(self):
        e=Ecosystem(dim=True)
        # Both full tracks exist from frame zero; no slow build of empty space.
        energy=VGroup(*[Polygon([-1.4-w/2,.2+i*.65,0],[-1.4+w/2,.2+i*.65,0],
                                [-1.4+w/2-.18,.72+i*.65,0],[-1.4-w/2+.18,.72+i*.65,0],
                                color=GREEN,fill_opacity=.22) for i,w in enumerate((3.8,3,2.2,1.4))])
        entry=arrow([-5.8,1.4,0],[-3.4,.5,0],GOLD)
        out=arrow([.3,1.4,0],[6.1,1.4,0],RED)
        left=stamp("reservoirs",-3.6,-2.,CARBON,30)
        right=stamp("organisms",3.6,-2.,GREEN,30)
        top=route([left.get_top(),(-3.6,-1.05),(3.6,-1.05),right.get_top()],CARBON)
        bottom=route([right.get_bottom(),(3.6,-3.05),(-3.6,-3.05),left.get_bottom()],PURPLE)
        c=orbit(badge("C",CARBON),[(-1.8,-1.65),(1.8,-1.65),(1.8,-2.5),(-1.8,-2.5),(-1.8,-1.65)],6)
        p=orbit(badge("P",PURPLE),[(1.8,-2.5),(-1.8,-2.5),(-1.8,-1.65),(1.8,-1.65),(1.8,-2.5)],6)
        self.add(e.all,energy,entry,out,left,right,top,bottom,c,p,
                 heading("Energy flows through; matter cycles"),
                 label("light / chemistry",-4.5,2.2,28,GOLD),label("heat",4.8,2.2,30,RED),
                 label("matter cycles",5.2,-3.1,28))
        self.at("Energy enters once")
        self.play(Indicate(entry,color=GOLD,scale_factor=1.01),run_time=.6)
        self.at("and leaks out as heat")
        self.play(Indicate(out,color=RED,scale_factor=1.01),run_time=.5)
        self.at("Atoms stay in the loop")
        self.play(Indicate(left,color=CARBON,scale_factor=1.01),Indicate(right,color=GREEN,scale_factor=1.01),run_time=.6)
        self.finish()


class S15End(EndCard):
    LINE="Energy flows through ecosystems;\nconserved matter cycles."

    def construct(self):
        mascot=hex_mascot(1.5).move_to([0,1.4,0])
        line=label(self.LINE,0,-.6,38)
        site=label(SITE_HOST,0,-2.25,26,TEAL)
        self.add(line,site)
        self.play(FadeIn(mascot),run_time=.5)
        for _ in range(2):
            self.play(Rotate(mascot.arm,angle=-.55,about_point=mascot.arm.get_start()),
                      rate_func=there_and_back,run_time=.6)
        self.finish()
