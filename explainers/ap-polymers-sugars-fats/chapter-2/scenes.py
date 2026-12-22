"""Chapter 2: lipid packing. All quantitative geometry comes from CHAPTERS.md.

Plot.pt and the plain-text label helpers follow ap-chi-square/scenes.py.
The series-specific colour map in ../CHAPTERS.md overrides the pilot palette.
Cartoons are schematic, never molecular structures. No script/audio mutations.
"""
from bp_style import *
from bp_parts import countdown
from scipy.interpolate import PchipInterpolator

BLUE = "#4A9EE8"
WHITE = "#FFFFFF"
GOLD = "#D4A843"
GREEN = "#4CC38A"
RED = "#E86464"
MINT = "#7FE0C3"
LIME = "#B5E550"
PURPLE = "#A87CE8"
ORANGE = "#E8833A"
TEAL = "#3FB8C0"
ROSE = "#E86CA8"
MELT = np.array([69.3, 13.4, -6.9, -16.5])
FAT = np.array([81.11, 100., 100.])
SAT = np.array([51.368, 13.808, 7.365])
SHARE = SAT / FAT
LESSON_TITLE = "Polymers, Sugars and Fats: One Reaction Builds Them, Packing Decides What They Do"


def label(s, x, y, size=28, color=TEXT, mono=False):
    size = size if s == "schematic" else max(24, size)
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def card(s, x, y, size=28, color=TEXT, width=None):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=width or t.width+.5, height=t.height+.35,
                         corner_radius=.13, color=color, stroke_width=1.6,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


def header(s, color=TEXT):
    return label(s, 1.85, 3.33, 32, color)


def rod(kinks=0, height=2.5, color=None):
    """A broad, blunt pencil cartoon: vertices are NOT chemical bond geometry."""
    color = color or (ORANGE if kinks == 0 else TEAL)
    profiles = [((0, 1), (0, -1)), ((0, 1), (0, .12), (.42, -.36), (.42, -1)),
                ((0, 1), (0, .36), (.42, -.05), (.1, -.5), (.45, -1)),
                ((0, 1), (.05, .5), (.46, .1), (.12, -.35), (.52, -.7), (.3, -1))]
    p = VMobject(color=color, stroke_width=15).set_points_as_corners(
        [[x, y*height/2, 0] for x, y in profiles[kinks]])
    return p


def packing(kinks=0, loose=False):
    box = RoundedRectangle(width=2.5, height=3.45, corner_radius=.12,
                           color=WHITE, stroke_width=2).move_to([-4.3, .25, 0])
    tails = VGroup()
    for i in range(6):
        r = rod(kinks if i in (2, 4) else 0, 2.65)
        if loose:
            # Kinks wedge the stack open: wider slots, and each bent pencil kept inside
            # its own slot so neighbours show gaps instead of crossing (review fix 1).
            if r.width > .24:
                r.stretch_to_fit_width(.24)
            r.move_to([-4.3+(i-2.5)*.44, .25, 0])
        else:
            r.move_to([-5.26+i*.36, .25, 0])
        tails.add(r)
    return VGroup(box, tails, label("packing · schematic", -4.3, -1.85, 22))


def thermometer(temp=22, band=True, state=None):
    # Gauge position is affine in temperature, using the chart's −20..80 range.
    x, bottom, top = -6.12, -1.65, 2.25
    yy = lambda t: bottom+(t+20)/100*(top-bottom)
    tube = RoundedRectangle(width=.26, height=top-bottom, corner_radius=.12,
                            color=WHITE, stroke_width=2).move_to([x, (bottom+top)/2, 0])
    fill = Line([x, bottom, 0], [x, yy(temp), 0], color=WHITE, stroke_width=7)
    bulb = Dot([x, bottom-.13, 0], radius=.22, color=WHITE)
    g = VGroup(tube, fill, bulb)
    if band:
        g.add(DashedVMobject(Rectangle(width=.65, height=.3, color=WHITE,
                                     stroke_width=1.8).move_to([x, yy(22.5), 0]), num_dashes=12),
              label("20–25 °C", -5.25, 2.83, 22, WHITE))
    g.add(label(state or (f"about {temp} °C" if temp == 22 else f"{temp} °C"), -5.3, -2.55, 23))
    return g


def world(kinks=0, temp=22, loose=False):
    return VGroup(thermometer(temp), packing(kinks, loose))


def breathe(mob, amount=.025):
    """Very small thermal motion; all labels remain still."""
    base = mob.copy()
    clock = [0.]
    def update(m, dt):
        clock[0] += dt
        m.become(base.copy().shift(UP*amount*np.sin(clock[0]*1.6)))
    mob.add_updater(update)
    return mob


def kitchen():
    # The kitchen objects occupy the height of the stage, not a narrow top strip.
    pat = RoundedRectangle(width=3.15, height=2.75, corner_radius=.2,
                           color=ORANGE, fill_opacity=.9).move_to([.0, .2, 0])
    plate = Ellipse(width=3.55, height=.42, color=WHITE).move_to([.0, -1.32, 0])
    butter = VGroup(pat, plate, label("butter", .0, 2.55, 34, ORANGE))
    bottle = VGroup(RoundedRectangle(width=1.25, height=2.65, corner_radius=.16,
                                    color=TEAL, fill_opacity=.35),
                    Rectangle(width=.56, height=.65, color=TEAL).shift(UP*1.52))
    bottle.rotate(-.6).move_to([4.45, 1.0, 0])
    stream = CubicBezier([3.35, .62, 0], [2.95, .15, 0], [3.05, -.6, 0], [3.3, -1.18, 0],
                         color=TEAL, stroke_width=14)
    pool = Ellipse(width=3.0, height=.55, color=TEAL, fill_opacity=.85).move_to([4.05, -1.3, 0])
    oil = VGroup(bottle, stream, pool, label("olive oil", 4.0, 3.05, 34, TEAL))
    return VGroup(butter, oil, label("schematic", 2., 3.1, 22))


def focused_thermometer(temp=22, state=None):
    """The carried gauge grows beside the packing box during its close-up."""
    t = thermometer(temp, state=state)
    for shape in t[:4]:
        shape.scale(1.3, about_point=np.array([-6.12, .3, 0])).shift(RIGHT*2.35)
    t[4].move_to([-4.15, 3.15, 0])
    t[5].move_to([-4.15, -3.05, 0])
    return t


class Plot:
    """Pilot's explicit affine data-to-frame transform, adapted to the right stage."""
    def __init__(self):
        self.x0, self.x1, self.y0, self.y1 = -1.4, 5.9, -2.0, 2.55
        self.xr, self.yr = (0, 3), (-20, 80)
        self.parts = VGroup(Line(self.pt(0, -20), self.pt(3, -20), color=WHITE, stroke_width=2),
                            Line(self.pt(0, -20), self.pt(0, 80), color=WHITE, stroke_width=2))
        for v in range(4):
            p = self.pt(v, -20)
            self.parts.add(Line(p, p+DOWN*.1, color=WHITE), label(str(v), p[0], p[1]-.28, 22))
        for v in (-20, 0, 40, 80):
            p = self.pt(0, v)
            self.parts.add(Line(p, p+LEFT*.1, color=WHITE), label(str(v).replace('-', '−'), p[0]-.43, p[1], 22))
        self.parts.add(label("melting point (°C)", .55, 2.99, 24),
                       label("C=C double bonds", 2.25, -2.72, 26))
        lower, upper = self.pt(0, 20)[1], self.pt(0, 25)[1]
        self.band = VGroup(Rectangle(width=self.x1-self.x0, height=upper-lower,
                                    color=WHITE, fill_opacity=.08, stroke_width=0).move_to([2.25,(lower+upper)/2,0]),
                           DashedLine(self.pt(0,20), self.pt(3,20), color=WHITE, dash_length=.13),
                           DashedLine(self.pt(0,25), self.pt(3,25), color=WHITE, dash_length=.13),
                           label("20–25 °C · room temp", 4.4, 2.99, 24, WHITE))
        self.title = header("18-carbon fatty acids · computed").shift(UP*.15)
        self.source = label("PubChem data · approximate · computed", 2.25, -3.5, 24)
        self.base = VGroup(self.parts, self.band, self.title, self.source)
    def pt(self, x, y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0),0.])
    def dot(self, i):
        return Dot(self.pt(i, MELT[i]), radius=.10, color=ORANGE if i == 0 else TEAL)
    def tag(self, i):
        # Labels occupy separate open regions above the computed curve.
        # Each drop belongs to its callout, so its leader starts below all text.
        texts = ["stearic\nabout 69.3 °C · solid", "oleic\nabout 13.4 °C · liquid",
                 "linoleic\n≈ −6.9 °C\ndrop −20.3 °C",
                 "alpha-linolenic\nabout −16.5 °C\ndrop −9.6 °C"]
        positions = [(.45, 2.05), (1.35, 1.15), (3.6, 2.0), (5.05, .85)]
        t = label(texts[i], *positions[i], 24, ORANGE if i == 0 else TEAL)
        start = t.get_left()+LEFT*.12 if i == 0 else t.get_bottom()+DOWN*.15
        end = self.pt(i, MELT[i])
        if i == 2:
            path = [start, [3.2, start[1]-.1, 0], [3.2, -1.1, 0], end]
        elif i == 3:
            path = [start, [6.25, start[1]-.12, 0], [6.25, -1.55, 0], end]
        else:
            path = [start, end]
        leader = VMobject(color=WHITE, stroke_width=1.5).set_points_as_corners(path)
        return VGroup(leader, t)
    def point(self,i):
        return VGroup(self.dot(i),self.tag(i))
    def curve(self):
        f = PchipInterpolator(np.arange(4), MELT)
        xs = np.linspace(0,3,151)
        return VMobject(color=TEAL, stroke_width=3).set_points_as_corners([self.pt(x,float(f(x))) for x in xs])
    def first_drop(self):
        # Arrow ends at the oleic dot; its drop label sits on the chart, below the arrow (review fixes 2-3).
        end = self.pt(1, MELT[1]) + np.array([-.13, .11, 0])
        arrow = Arrow(self.pt(.05, 55), end, buff=0, color=WHITE, stroke_width=3,
                      max_tip_length_to_length_ratio=.12)
        drop = label(f"drop {MELT[1]-MELT[0]:.1f} °C".replace("-", "−"), -.12, -.78, 24)
        return VGroup(arrow, drop)
    def zero_line(self):
        return DashedLine(self.pt(0,0), self.pt(3,0), color=WHITE, dash_length=.12, stroke_width=1.5)


def sat_brackets():
    mono=label("monounsaturated",.6,-2.8,24,TEAL)
    mb=VGroup(Line([.7,-2.52,0],[1.35,-2.52,0],color=TEAL),
              Line([.7,-2.52,0],[.7,-2.4,0],color=TEAL),
              Line([1.35,-2.52,0],[1.35,-2.4,0],color=TEAL))
    poly=label("polyunsaturated",4.45,-2.8,24,TEAL)
    pb=VGroup(Line([3.47,-2.52,0],[5.9,-2.52,0],color=TEAL),
              Line([3.47,-2.52,0],[3.47,-2.4,0],color=TEAL),
              Line([5.9,-2.52,0],[5.9,-2.4,0],color=TEAL))
    return mono,mb,poly,pb


# Reveal layout: bracket labels under the ticks, then the x-axis title, then the source (review fix 4).
XTITLE_LOW, SOURCE_LOW = -3.2, -3.62


def prediction():
    p = Plot()
    w = world(2, loose=True)
    ring = Circle(radius=.16, color=TEAL, stroke_width=4).move_to(p.pt(2,22.5))
    qmark = label("?", p.pt(2,22.5)[0], 1.1, 42, TEAL)
    question = card("Predict: 2nd double bond (linoleic).\nAbove or below room temp?", 1.9, -3.13, 28)
    # Source and x-title yield their space to the held question.
    p.base.remove(p.source)
    p.parts.remove(p.parts[-1])
    return p,w,ring,qmark,question


def water_chamber():
    frame = RoundedRectangle(width=8.3,height=4.7,corner_radius=.25,color=BLUE,
                             fill_color=BLUE,fill_opacity=.08,stroke_width=2).move_to([2.1,.15,0])
    # Slow flowing water strokes live in reserved top/bottom strips.
    ripples=VGroup(*[Line([x,y,0],[x+.46,y,0],color=BLUE,stroke_width=2)
                    for y in (-1.55,1.85) for x in (-1.3,.25,1.8,3.35,4.9)])
    breathe(ripples,.04)
    return VGroup(frame,ripples)


def phospholipid():
    """Labelled cartoon with one head and two broad tails, no atoms."""
    head=Circle(radius=.22,color=PURPLE,fill_opacity=1).move_to([0,.65,0])
    bar=Line([-.16,.34,0],[.16,.34,0],color=WHITE,stroke_width=5)
    a=Line([-.12,.3,0],[-.12,-.65,0],color=ORANGE,stroke_width=7)
    b=VMobject(color=TEAL,stroke_width=7).set_points_as_corners([[.12,.3,0],[.12,-.05,0],[.32,-.3,0],[.32,-.65,0]])
    return VGroup(head,bar,a,b)


GAP=.3                      # room opened for one cholesterol
STEP=(6.8-2*GAP)/12
CHOL_AT=(2,8)               # a cholesterol follows these lipids, in each layer


def lipid_x(row, chol=False):
    """Lipid positions in one layer. The lower layer is the upper one turned by half a turn about x = 2.1."""
    if not chol: return list(np.linspace(-1.3,5.5,13))
    xs=[-1.3+i*STEP+GAP*sum(i>c for c in CHOL_AT) for i in range(13)]
    return xs if row == 1 else [4.2-x for x in xs][::-1]


def bilayer(chol=False):
    g=VGroup()
    for row in (1,-1):
        for x in lipid_x(row,chol):
            ph=phospholipid().scale(.9)
            if row == -1: ph.rotate(PI)
            ph.move_to([x,row*.7,0])
            g.add(ph)
    return g


def membrane_world(chol=False):
    water=water_chamber()
    membrane=bilayer(chol)
    g=VGroup(water,membrane,label("water",2.1,2.08,26,BLUE),
             label("lipid bilayer · schematic",2.1,-2.58,26),
             label("water",2.1,-1.94,26,BLUE))
    if chol: g.add(cholesterol())
    return g


def cholesterol():
    """Each lies in ONE layer: its OH end (PURPLE dot, polar like the heads) beside the heads, rings and tail among the tails."""
    out=VGroup()
    for row in (1,-1):
        for c in CHOL_AT:
            x=lipid_x(1,True)[c]+STEP-.02
            if row == -1: x=4.2-x
            out.add(VGroup(Line([x,row*.5,0],[x,row*.12,0],color=ROSE,stroke_width=6),
                           RoundedRectangle(width=.2,height=.46,corner_radius=.04,color=ROSE,fill_opacity=1).move_to([x,row*.7,0]),
                           Dot([x,row*1.01,0],.085,color=PURPLE)))
    return out


def job_title(i, s):
    return header(f"{i}. {s} · schematic")


class S00Title(TitleCard):
    TITLE = "Why Butter Is Solid and Olive Oil Is Not"
    LESSON = LESSON_TITLE
    def construct(self):
        w=world()
        self.add(w)
        title=label("Why Butter Is Solid\nand Olive Oil Is Not",1.85,.9,43,TEXT)
        # Full lesson title remains legible on three short lines.
        lesson=label("Polymers, Sugars and Fats:\nOne Reaction Builds Them,\nPacking Decides What They Do",1.85,-1.5,24)
        self.add(title,lesson)
        self.wait(2)


class S01Question(SpokenScene):
    def construct(self):
        w=world(); k=kitchen()
        self.add(w,k)
        self.at("Butter and olive oil")
        self.at("On the same counter")
        self.play(Create(Line([-1.85,-1.65,0],[5.8,-1.65,0],color=WHITE)),run_time=.4)
        self.at("butter sits solid")
        self.play(FadeIn(label("solid",.0,-2.1,34,ORANGE)),run_time=.45)
        self.at("olive oil pours freely")
        self.play(Indicate(k[1][1],color=TEAL,scale_factor=1.04),FadeIn(label("liquid",4.,-2.1,34,TEAL)),run_time=.65)
        self.at("Why do two fats")
        self.play(FadeIn(card("Both are fats at 22 °C.\nWhy opposite states?",1.95,-3.1,32)),run_time=.5)
        self.finish()


class S02Hydrophobic(SpokenScene):
    def construct(self):
        self.add(world()); k=kitchen(); self.add(k)
        water=water_chamber()
        lower=Rectangle(width=7.9,height=1.35,color=BLUE,fill_opacity=.35,stroke_width=0).move_to([2.1,-1.325,0])
        water.add(lower,label("water",2.1,-1.85,30,BLUE))
        bead=VGroup(Ellipse(width=4.9,height=2.35,color=TEAL,fill_opacity=.9).move_to([2.1,.525,0]),
                    label("lipid · schematic",2.,2.85,26))
        self.at("Most lipids")
        self.play(FadeOut(k),FadeIn(water),FadeIn(bead),run_time=.6)
        self.at("nonpolar and hydrophobic")
        note=label("hydrophobic: avoids water",2.,-2.75,32)
        self.play(FadeIn(note),run_time=.5)
        self.at("Many carry long")
        water[1].clear_updaters()
        a=rod(0,7.1).set_stroke(width=84).rotate(PI/2).move_to([2.,1.05,0])
        b=rod(1,7.1).rotate(PI/2).stretch_to_fit_height(.9).set_stroke(width=72).move_to([2.,-1.15,0])
        self.play(FadeOut(water),FadeOut(bead),FadeOut(note),FadeIn(a),run_time=.7)
        schem=label("fatty-acid tails · schematic",2.,3.3,28)
        self.play(FadeIn(schem),run_time=.4)
        self.at("Saturated tails")
        self.play(FadeIn(label("saturated: only C–C single bonds",2.,2.15,30,ORANGE)),run_time=.5)
        self.at("Unsaturated tails")
        self.play(FadeIn(b),run_time=.55)
        self.at("at least one double bond")
        self.play(FadeIn(label("unsaturated: 1+ C=C\ndouble bonds (kink)",2.,-2.85,30,TEAL)),run_time=.5)
        self.finish()


class S03Pencils(SpokenScene):
    def construct(self):
        small=world(); self.add(small)
        big=packing(); big.remove(big[2]); big.scale(1.6).move_to([.35,.25,0])
        self.at("Picture straight tails")
        gauge = focused_thermometer()
        self.play(ReplacementTransform(small[1],big),ReplacementTransform(small[0],gauge),run_time=.8)
        self.play(FadeIn(header("Pencils stand for tails · schematic")),run_time=.4)
        contacts=VGroup(*[Line([-.82+i*.576,-2.05,0],[-.82+i*.576,2.05,0],color=WHITE,stroke_width=2) for i in range(5)])
        self.at("Neighbors touch")
        self.play(Create(contacts),run_time=.6)
        self.at("pulling them apart takes heat")
        hot=focused_thermometer(69, state="warmer")
        heatnote=label("packs tight\nmelts higher",4.65,-.2,30,ORANGE)
        self.play(ReplacementTransform(gauge,hot),FadeIn(heatnote),run_time=.7)
        self.play(FadeOut(contacts),*[r.animate.shift(RIGHT*(i-2.5)*.12) for i,r in enumerate(big[1])],run_time=.7)
        self.at("A kinked pencil")
        kink=packing(1,True); kink.remove(kink[2]); kink.scale(1.6).move_to([.35,.25,0])
        self.play(Transform(big,kink),FadeOut(heatnote),ReplacementTransform(hot,focused_thermometer(22)),run_time=.7)
        self.play(FadeIn(label("kink cuts\ncontact",4.65,-.3,30,TEAL)),run_time=.4)
        self.at("Double bonds are stronger")
        note=label("Double bonds\nare stronger.",4.65,1.8,28)
        self.play(FadeIn(note),run_time=.4)
        self.at("Melting separates whole molecules")
        self.play(FadeIn(card("Melting separates whole molecules,\nnot covalent bonds.",1.6,-3.16,28)),run_time=.5)
        self.finish()


class S04FirstKink(SpokenScene):
    def construct(self):
        w=world(); p=Plot(); self.add(w,p.base)
        self.at("Compare fatty acids")
        self.at("With zero double bonds")
        d0=p.dot(0)
        self.play(FadeIn(d0,scale=1.4),run_time=.5)
        self.play(FadeIn(p.tag(0)),run_time=.45)
        self.at("Add just one double bond")
        self.play(Transform(w[1],packing(1,True)),run_time=.6)
        d1=p.dot(1)
        arrow,drop=p.first_drop()
        self.play(Create(arrow),FadeIn(d1),run_time=.8)
        self.at("the kink drops")
        self.play(FadeIn(drop),run_time=.4)
        self.at("That acid is already liquid")
        self.play(FadeIn(p.tag(1)),run_time=.45)
        self.finish()


class S05Question(SpokenScene):
    def construct(self):
        p,w,ring,qmark,q=prediction()
        oldw=world(1,loose=True)
        self.add(p.base,p.point(0),p.point(1),p.first_drop(),oldw)
        self.at("Now add a second")
        self.play(Transform(oldw[1],w[1]),run_time=.45)
        self.at("Where does the melting point land")
        self.play(Create(ring),FadeIn(qmark),run_time=.6)
        self.at("Above or below room temperature")
        self.play(FadeIn(q),run_time=.5)
        self.finish()


class S06Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        p,w,ring,qmark,q=prediction()
        self.add(w,p.base,p.point(0),p.point(1),p.first_drop(),ring,qmark,q)
        # Review fix 5: the pause is not a dead frame. A neutral ring empties over 5 s at the
        # top right (clear of the chart) while the pencils jiggle with thermal motion.
        breathe(w[1][1],.03)
        ring5, run = countdown(5, center=[6.35, 1.75, 0], radius=.38, color=WHITE)
        self.add(ring5)
        self.play(run)


class S07Reveal(SpokenScene):
    def construct(self):
        p,w,ring,qmark,q=prediction()
        self.add(w,p.base,p.point(0),p.point(1),p.first_drop(),ring,qmark,q)
        xtitle=label("C=C double bonds",2.25,-2.72,26)
        self.at("Well below room temperature")
        self.play(FadeOut(qmark),FadeOut(q),Transform(ring,p.dot(2)),FadeIn(xtitle),run_time=.8)
        self.play(FadeIn(p.tag(2)),run_time=.5)
        self.at("even below freezing")
        zero=p.zero_line()
        self.play(Create(zero),run_time=.5)
        self.at("A third double bond")
        self.play(Transform(w[1],packing(3,True)),FadeIn(p.dot(3)),run_time=.65)
        self.play(FadeIn(p.tag(3)),run_time=.45)
        mono,mb,poly,pb=sat_brackets()
        self.at("One double bond is monounsaturated")
        self.play(FadeIn(mono),Create(mb),xtitle.animate.set_y(XTITLE_LOW),run_time=.45)
        self.at("Two or more are polyunsaturated")
        self.play(FadeIn(poly),Create(pb),run_time=.45)
        self.at("In this series")
        p.source.set_y(SOURCE_LOW)
        self.play(Create(p.curve()),FadeIn(p.source),run_time=.7)
        self.at("the first drops")
        self.play(Indicate(VGroup(p.dot(0),p.dot(1)),color=WHITE,scale_factor=1.1),run_time=.7)
        self.finish()


class S08Usda(SpokenScene):
    def construct(self):
        # Opens on the exact s07 end frame (reveal layout, brackets, first drop, freezing line).
        p=Plot(); p.parts[-1].set_y(XTITLE_LOW); p.source.set_y(SOURCE_LOW)
        old=VGroup(p.base,*[p.point(i) for i in range(4)],p.curve(),p.first_drop(),p.zero_line(),*sat_brackets())
        w=world(3,loose=True); self.add(w,old)
        self.at("Real kitchen fats")
        title=header("Saturated share of total fat")
        source=label("computed: USDA FoodData Central",2.,-3.3,24)
        kitchen_view=kitchen().shift(DOWN*.3)
        self.play(FadeOut(old),FadeIn(kitchen_view),FadeIn(title),FadeIn(source),run_time=.65)
        names=["Butter, salted", "Olive oil", "Canola oil"]
        rows=[]
        for i in range(3):
            y=2.0-i*1.8
            # Slimmer bars keep each row's labels clear of the next row's name (review fix 6).
            base=Rectangle(width=7.7,height=.55,color=WHITE,stroke_width=2).move_to([2.,y-.275,0])
            sat=Rectangle(width=7.7*SHARE[i],height=.55,color=ORANGE,fill_opacity=.9,stroke_width=0)
            sat.move_to([-1.85+7.7*SHARE[i]/2,y-.275,0])
            rows.append(VGroup(base,sat,label(f"{names[i]} · {FAT[i]:g} g fat / 100 g",1.95,y+.33,26),
                               label(f"{SHARE[i]*100:.1f}% saturated",.05,y-.84,24,ORANGE),
                               label("rest of fat",4.55,y-.84,24)))
        # While butter is the only datum, its bar uses the full available stage.
        # At the oils cue it returns to the shared three-row comparison.
        butter_row=rows[0].copy()
        for shape in rows[0][:2]:
            shape.stretch_to_fit_height(2.6).set_y(.25)
        rows[0][3].set_y(-1.75)
        rows[0][4].set_y(-1.75)
        self.at("Because butter holds water")
        self.play(FadeOut(kitchen_view),FadeIn(rows[0][0]),FadeIn(rows[0][2]),run_time=.5)
        self.at("share of total fat")
        self.play(FadeIn(rows[0][1]),FadeIn(rows[0][4]),run_time=.6)
        self.at("Nearly two")
        self.play(FadeIn(rows[0][3]),Transform(w[1],packing()),run_time=.6)
        self.at("Olive and canola oils")
        self.play(Transform(rows[0],butter_row),FadeIn(rows[1]),run_time=.6)
        self.play(FadeIn(rows[2]),Transform(w[1],packing(1,True)),run_time=.6)
        self.at("helping them pour")
        self.play(Indicate(w[1][1],color=TEAL,scale_factor=1.03),run_time=.6)
        self.finish()


class S09Energy(SpokenScene):
    def construct(self):
        # This panel takes over the frame: no orphaned gauge or packing-box labels.
        titles=["Energy & insulation","Membranes","Hormones","Membrane stability"]
        panels=VGroup(*[card(s,x,y,30,width=5.8) for s,x,y in zip(titles,[-3.2,3.2,-3.2,3.2],[1.65,1.65,-1.65,-1.65])])
        for panel in panels:
            panel[0].stretch_to_fit_height(2.2)
        self.at("Lipids handle four main jobs")
        self.play(FadeIn(panels),run_time=.6)
        self.at("First")
        self.play(FadeOut(panels),FadeIn(job_title(1,"Energy & insulation")),run_time=.5)
        # Begin on the fat store, then zoom it to a shared scale at the comparison cue.
        fat=Rectangle(width=2.5,height=2.8,color=ORANGE,fill_opacity=.9).move_to([-4.65,-.15,0])
        baseline, height = -2.25, 4.3   # review fix 7: room for the glycogen label under the title
        fat_scaled=Rectangle(width=2.5,height=height*15/100,color=ORANGE,fill_opacity=.9).move_to([-4.65,baseline+height*15/200,0])
        dry_fraction=15*9/(100*4)
        water_fraction=1-dry_fraction
        gly=VGroup(Rectangle(width=2.5,height=height*water_fraction,color=BLUE,fill_opacity=.7).move_to([-1.1,baseline+height*water_fraction/2,0]),
                   Rectangle(width=2.5,height=height*dry_fraction,color=GOLD,fill_opacity=.9).move_to([-1.1,baseline+height*(water_fraction+dry_fraction/2),0]))
        # A large mammal silhouette: fat is the orange insulating rim, not a token.
        mammal=VGroup(Ellipse(width=3.5,height=2.2,color=ORANGE,stroke_width=24,fill_color=BG,fill_opacity=1),
                     Ellipse(width=1.0,height=1.1,color=WHITE,stroke_width=3).shift(RIGHT*1.7+UP*.55),
                     *[Line([x,-.8,0],[x,-1.8,0],color=WHITE,stroke_width=9) for x in (-1.,1.)],
                     Line([-1.65,.2,0],[-2.1,.65,0],color=WHITE,stroke_width=5),
                     Dot([1.98,.75,0],radius=.06,color=WHITE))
        mammal.move_to([3.6,.15,0])
        fatname=label("fat",-4.65,1.75,30,ORANGE)
        self.play(FadeIn(fat),FadeIn(mammal),run_time=.6)
        self.play(FadeIn(fatname),run_time=.3)
        self.at("insulate mammals against cold")
        flakes=VGroup(*[label("✳",x,y,36,BLUE) for x,y in [(2.1,2.3),(3.7,2.6),(5.5,2.2)]])
        breathe(flakes,.05)
        self.play(FadeIn(flakes),FadeIn(label("insulation · schematic",3.6,-1.85,26,ORANGE)),run_time=.5)
        self.at("Fat packs far more energy")
        flabel=label("~15 kg fat\n~9 kcal/g\nlittle water",-4.65,2.1,26,ORANGE)
        self.play(FadeOut(fatname),FadeIn(flabel),run_time=.5)
        self.at("For equal energy")
        # Equal widths and the computed 15:100 height ratio preserve the mass comparison.
        self.play(GrowFromEdge(gly,DOWN),Transform(fat,fat_scaled),flabel.animate.move_to([-4.65,-.95,0]),run_time=.8)
        self.play(FadeIn(label("~100 kg wet glycogen",-1.1,2.45,24)),
                  FadeIn(label("~4 kcal/g dry\n+ bound water",-1.1,-2.95,24)),run_time=.5)
        self.play(FadeIn(label("Same energy, roughly · reference 70 kg adult",0.,-3.6,24)),run_time=.4)
        self.add(label("beyond the exam:\nillustrative numbers",3.6,-2.95,24))
        self.finish()


class S10Bilayer(SpokenScene):
    def construct(self):
        self.add(world(1,loose=True)); water=water_chamber()
        self.add(job_title(2,"Membranes"),water)
        ph=phospholipid().scale(2.).move_to([1.8,.1,0])
        self.at("Second")
        self.play(FadeIn(ph),run_time=.6)
        typical=label("typical phospholipid · schematic",2.,-2.65,25)
        self.at("A typical phospholipid")
        self.play(FadeIn(typical),run_time=.5)
        headlabel=label("phosphate head\nhydrophilic, polar",4.5,1.35,25,PURPLE)
        taillabel=label("two tails\nhydrophobic, nonpolar",4.38,-.95,24)
        self.at("a polar")
        self.play(FadeIn(headlabel),run_time=.5)
        self.at("with two")
        self.play(FadeIn(taillabel),run_time=.5)
        self.at("That dual nature")
        amph=label("amphipathic",-.3,.1,30)   # review fix 8: beside the molecule, not under the title
        self.play(FadeIn(amph),run_time=.5)
        self.at("Dropped into water")
        targets=bilayer()
        loose=targets.copy()
        rng=np.random.default_rng(24)
        for m in loose:
            m.rotate(float(rng.uniform(-PI,PI))).move_to([float(rng.uniform(-1.3,5.45)),float(rng.uniform(-1.25,1.4)),0])
        self.play(FadeOut(ph),FadeOut(headlabel),FadeOut(taillabel),FadeOut(typical),FadeOut(amph),FadeIn(loose),run_time=.65)
        self.at("no energy spent")
        energy=label("no ATP needed",2.,-2.65,28)
        self.play(FadeIn(energy),run_time=.4)
        self.at("heads face water on both sides")
        self.play(Transform(loose,targets),run_time=1.15)
        self.play(FadeIn(label("water",2.1,2.08,26,BLUE)),
                  FadeIn(label("water",2.1,-1.94,26,BLUE)),run_time=.4)
        self.at("tails hide inside")
        self.play(Indicate(loose,color=TEXT,scale_factor=1.015),run_time=.6)
        self.at("That self")
        self.play(ReplacementTransform(energy,label("lipid bilayer · schematic",2.1,-2.58,26)),run_time=.6)
        # The optional micelle inset is omitted: it is absent from the narration.
        self.finish()


class S11Hormones(SpokenScene):
    def construct(self):
        self.add(job_title(3,"Hormones"))
        tok=card("steroid",0.,.85,44,ROSE,width=6.5)
        tok[0].stretch_to_fit_height(2.6)
        self.at("Third")
        self.play(FadeIn(tok),run_time=.55)
        self.at("steroids have")
        badge=label("four-ring core\nno fatty acids",0.,-1.35,34,ROSE)
        self.play(FadeIn(badge),run_time=.6)
        self.at("Many steroids act as hormones")
        messenger=label("chemical messengers",0.,-2.65,32)
        self.play(FadeIn(messenger),run_time=.5)
        self.at("Traveling through blood")
        # Review fix 9: the vessel ends before the cell, the cell label sits below the cell,
        # and the lead token docks in the cell on "guide growth".
        vessel=VGroup(RoundedRectangle(width=10.2,height=3.3,corner_radius=.5,color=BLUE,
                                       fill_color=BLUE,fill_opacity=.2,stroke_width=4).move_to([-1.2,.4,0]),
                       label("bloodstream · schematic",-1.2,2.65,28,BLUE))
        cell=RoundedRectangle(width=2.2,height=4.2,corner_radius=.6,color=WHITE,
                              fill_opacity=.05,stroke_width=4).move_to([5.3,.4,0])
        self.play(FadeOut(badge),FadeOut(tok),FadeIn(vessel),FadeIn(cell),
                  FadeIn(label("cell · schematic",5.3,-2.1,24)),
                  messenger.animate.move_to([-1.1,-1.75,0]),run_time=.55)
        tokens=VGroup(*[RoundedRectangle(width=1.15,height=1.15,corner_radius=.16,color=ROSE,fill_opacity=1).move_to([x,.4,0]) for x in (-4.,-1.8,.4)])
        self.play(FadeIn(tokens),run_time=.3)
        self.play(tokens.animate.shift(RIGHT*2.5),run_time=1.1)
        self.at("guide growth")
        self.play(tokens[2].animate.move_to([5.3,.4,0]),
                  FadeIn(label("growth & development",-1.1,-2.55,30)),run_time=.6)
        self.at("metabolism")
        self.play(FadeIn(label("metabolism · homeostasis",-1.1,-3.3,30)),run_time=.4)
        self.finish()


class S12Cholesterol(SpokenScene):
    def construct(self):
        t=thermometer(); mw=membrane_world(); self.add(t,mw,job_title(4,"Membrane stability"))
        self.at("Fourth")
        self.at("cholesterol is a steroid")
        title=label("cholesterol: stabilises animal membranes",1.9,2.75,25,ROSE)
        self.play(FadeIn(title),run_time=.6)
        self.at("Wedged among")
        c=cholesterol(); goal=bilayer(True)
        self.play(*[ph.animate.move_to(q.get_center()) for ph,q in zip(mw[1],goal)],FadeIn(c),run_time=.7)
        self.at("both ways")
        state=label("warm: limits excess fluidity",1.9,-3.3,27)
        self.at("It prevents excess fluidity")
        warm=thermometer(69,state="warm")
        self.play(ReplacementTransform(t,warm),FadeIn(state),run_time=.6)
        # Tails sway as complete cartoons; cholesterol stays wedged between them.
        self.play(*[Rotate(ph,angle=.1 if i%2 else -.1,about_point=ph[0].get_center(),rate_func=there_and_back) for i,ph in enumerate(mw[1])],run_time=.65)
        self.at("and excess stiffness")
        self.play(ReplacementTransform(warm,thermometer(0,state="cold")),
                  ReplacementTransform(state,label("cold: limits excess stiffness",1.9,-3.3,27)),run_time=.65)
        self.play(*[ph.animate.shift(RIGHT*(.035 if i%2 else -.035)) for i,ph in enumerate(mw[1])],run_time=.5)
        self.finish()


class S13Idea(SpokenScene):
    def construct(self):
        mw=membrane_world(chol=True)
        # The water chamber continues in its established place. The left stage
        # becomes two large packing comparisons rather than a gauge plus tiny rods.
        self.add(mw)
        straight=VGroup(*[rod(0,2.0).set_stroke(width=20).move_to([-5.45+i*.48,1.65,0]) for i in range(5)])
        kink=VGroup(*[rod(1,2.0).set_stroke(width=20).move_to([-5.55+i*.52,-1.4,0]) for i in range(5)])   # review fix 10
        self.add(straight,kink,label("tails · schematic",-4.4,3.05,26))
        self.at("Most lipids avoid water")
        self.at("Straight tails pack tightly")
        self.play(FadeIn(label("butter: 63.3% sat.\nsolid",-4.4,.15,24,ORANGE)),run_time=.5)
        self.at("kinked tails help oils flow")
        self.play(FadeIn(label("olive oil: 13.8% sat.\nliquid",-4.4,-3.05,24,TEAL)),run_time=.5)
        self.at("amphipathic lipids pack in water")
        self.play(FadeIn(header("Heads face water · tails hide inside")),run_time=.5)
        self.play(FadeIn(label("Straight tails pack · kinks help oils flow\nPacking in water builds membranes",1.8,-3.25,27)),run_time=.5)
        self.finish()


class S14End(EndCard):
    # Review fix 11: the take-home keeps the kink half (script s14, CHAPTERS.md).
    LINE = "Straight tails pack firm, kinks help oils flow; amphipathic lipids build membranes."
    def construct(self):
        hexm=hex_mascot(1.6).move_to([0,1.45,0])
        line=label("Straight tails pack firm,\nkinks help oils flow;\namphipathic lipids build membranes.",0,-.7,36)
        self.play(FadeIn(hexm),FadeIn(line),run_time=.6)
        self.play(Rotate(hexm.arm,angle=-.5,about_point=hexm.arm.get_start(),rate_func=there_and_back),run_time=.8)
        self.wait(2.1)
