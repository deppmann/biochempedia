"""The Band Before the Furrow — a single-world cytokinesis teaching film.

COLOR MAP
  BLUE    spindle microtubules and asters
  GREY    membrane/cortex and inactive RhoA
  AMBER   active RhoA and the active-RhoA band
  MAGENTA actin, formin, myosin II, and the contractile ring
  RED     blocked actin / eliminated answer
  TEXT    chromosomes, needle, questions
"""
import math
import numpy as np
from bp_style import *  # noqa: F401,F403

AMBER = "#F0B44D"
MAGENTA = "#E764A8"


def label(text, size=30, color=TEXT, **kw):
    return T(text, size=size, color=color, weight=MEDIUM, **kw)


def arrow(a, b, color=TEXT, width=5):
    return Arrow(a, b, buff=0.08, color=color, stroke_width=width, tip_length=0.18)


def badge(n, p):
    c = Circle(0.24, color=TEXT, fill_color=TEXT, fill_opacity=1)
    return VGroup(c, T(str(n), 28, BG, weight=BOLD).move_to(c)).move_to(p)


def question_card(title="How does the surface know where to cut?", options=None):
    title_m = label(title, 31 if not options else 26)
    rows = [title_m]
    if options:
        rows.append(VGroup(*[chip(x, color=GREY, size=24) for x in options]).arrange(DOWN, buff=0.18))
    body = VGroup(*rows).arrange(DOWN, buff=0.15)
    box = RoundedRectangle(corner_radius=0.18, width=body.width + 0.5, height=body.height + 0.34,
                           color=TEXT, stroke_width=2, fill_color=BG, fill_opacity=0.93)
    return VGroup(box, body.move_to(box)).move_to([0, 3.18, 0] if not options else [5.0, -0.35, 0])


def concept_key():
    return VGroup(Dot(radius=0.11, color=AMBER), label("active RhoA", 28, AMBER)).arrange(RIGHT, buff=0.13)


class CellRig:
    """Stable geometry for the film's one world; all changes are tracker driven."""

    def __init__(self, cx=-0.45, cy=-0.30, r=2.72, spindle_x=0, band_x=0,
                 dent_x=0, dent=0, band=0, ring=0, chrom_sep=1.05, daughters=0):
        V = ValueTracker
        self.cx, self.cy, self.r = cx, cy, r
        self.spindle_x = V(spindle_x)
        self.band_x = V(band_x)
        self.dent_x = V(dent_x)
        self.dent = V(dent)
        self.band_op = V(band)
        self.ring_op = V(ring)
        self.chrom_sep = V(chrom_sep)
        self.breathe = V(0)
        self.daughters = V(daughters)
        self.breathe.add_updater(lambda m, dt: m.increment_value(dt * 1.15))
        self.parts = Group(
            always_redraw(self._cell), always_redraw(self._off_dots), always_redraw(self._band),
            always_redraw(self._ring), always_redraw(self._spindle), always_redraw(self._chromosomes),
            self.breathe
        )

    def _surface_y(self, x):
        rr = self.r * (1 + 0.012 * math.sin(self.breathe.get_value()))
        base = math.sqrt(max(rr * rr - (x - self.cx) ** 2, 0.02))
        d = self.dent.get_value() * math.exp(-((x - (self.cx + self.dent_x.get_value())) / 0.48) ** 2)
        return max(0.12, base - d)

    SEP, RAD, NECK = 2.12, 1.75, 0.15      # two daughters beside each other, joined by one thin neck

    def _two_y(self, x):
        """Half-height of the outline of two daughters and their neck, at distance x from the middle."""
        rad = self.RAD * (1 + 0.008 * math.sin(self.breathe.get_value()))
        c = math.sqrt(max(rad * rad - (abs(x) - self.SEP) ** 2, 0.0))
        return max(c, self.NECK) if abs(x) < self.SEP else c

    def _cell(self):
        q = self.daughters.get_value()
        if q > 0.01:
            w2 = self.SEP + self.RAD * 1.008
            us = np.sin(np.linspace(-PI / 2, PI / 2, 260))
            us = np.sort(np.concatenate([us, np.linspace(-.12, .12, 40)]))
            wide = self.r * (1 - q) + w2 * q
            ys = [(1 - q) * self._surface_y(self.cx + u * self.r) + q * self._two_y(u * w2) for u in us]
            pts = [np.array([self.cx + u * wide, self.cy + y, 0]) for u, y in zip(us, ys)]
            pts += [np.array([self.cx + u * wide, self.cy - y, 0]) for u, y in zip(us[::-1], ys[::-1])]
            return Polygon(*pts, color=GREY, stroke_width=7, fill_color=GREY, fill_opacity=0.20)
        xs = np.linspace(self.cx-self.r, self.cx+self.r, 150)
        ys = np.array([self._surface_y(x) for x in xs])
        pts = [np.array([x, self.cy+y, 0]) for x, y in zip(xs, ys)]
        pts += [np.array([x, self.cy-y, 0]) for x, y in zip(xs[::-1], ys[::-1])]
        return Polygon(*pts, color=GREY, stroke_width=7, fill_color=GREY, fill_opacity=0.20)

    def _off_dots(self):
        if self.daughters.get_value() > 0.01:
            return VGroup()
        out = VGroup()
        bx = self.cx + self.band_x.get_value()
        for x in np.linspace(self.cx-1.95*self.r/2.72, self.cx+1.95*self.r/2.72, 13):
            active = math.exp(-((x-bx)/0.47)**2) * self.band_op.get_value()
            col = interpolate_color(ManimColor(GREY), ManimColor(AMBER), active)
            for s in (-1, 1):
                out.add(Dot([x, self.cy+s*(self._surface_y(x)-0.16), 0], radius=0.065, color=col))
        return out

    def _arc(self, xc, half, color, width, opacity, inset=0.02):
        xs = np.linspace(max(self.cx-self.r+0.05, xc-half), min(self.cx+self.r-0.05, xc+half), 35)
        out = VGroup()
        for s in (-1, 1):
            m = VMobject().set_points_smoothly([np.array([x, self.cy+s*(self._surface_y(x)-inset), 0]) for x in xs])
            m.set_stroke(color, width=width, opacity=opacity)
            out.add(m)
        return out

    def _band(self):
        if self.daughters.get_value() > 0.01:
            return VGroup()
        return self._arc(self.cx+self.band_x.get_value(), 0.50*(1-0.5*min(1,self.dent.get_value()/1.2)), AMBER, 15, self.band_op.get_value(), 0.10)

    def _ring(self):
        if self.daughters.get_value() > 0.01:
            return VGroup()
        return self._arc(self.cx+self.dent_x.get_value(), 0.55*(1-0.5*min(1,self.dent.get_value()/1.2)), MAGENTA, 7, self.ring_op.get_value(), 0.27)

    def _spindle(self):
        sx = self.cx + self.spindle_x.get_value()
        q = self.daughters.get_value()
        if q > 0.35:
            return VGroup(Line([self.cx-0.38, self.cy, 0], [self.cx+0.38, self.cy, 0], color=BLUE, stroke_width=7))
        k = self.r / 2.72          # the spindle is drawn to the cell's own scale, so it always fits inside
        d = self.dent.get_value()
        squeeze = 1 - 0.8 * float(np.clip((d - 1.2) / 1.2, 0, 1))      # the midzone is gathered as the furrow closes
        half = 1.58 - 0.18 * min(1, abs(self.spindle_x.get_value()) / 1.05)
        poles = [np.array([sx-half*k, self.cy, 0]), np.array([sx+half*k, self.cy, 0])]
        g = VGroup()
        # fibers from the two poles overlap in the middle (the midzone)
        for y in (-0.28, -0.09, 0.09, 0.28):
            g.add(Line(poles[0], [sx+0.26*k, self.cy+y*k*squeeze, 0], color=BLUE, stroke_width=3.6*k))
        for y in (-0.185, 0, 0.185):
            g.add(Line([sx-0.26*k, self.cy+y*k*squeeze, 0], poles[1], color=BLUE, stroke_width=3.6*k))
        for p in poles:
            g.add(Dot(p, radius=0.10*k, color=BLUE))
            for a in np.linspace(0, TAU, 12, endpoint=False):
                e = np.array([math.cos(a), math.sin(a), 0]); L = 0.68 * k
                while L > 0.05 and not self._inside(p + L * e): L -= 0.03      # no microtubule leaves the cell
                if L > 0.12: g.add(Line(p, p + L * e, color=BLUE, stroke_width=2.6*k, stroke_opacity=0.78))
        return g

    def _inside(self, p, gap=0.10):
        x, y = p[0], abs(p[1] - self.cy)
        return abs(x - self.cx) < self.r - gap and math.hypot(x - self.cx, y) < self.r * 0.985 - gap and y < self._surface_y(x) - gap

    def _chromosomes(self):
        q = self.daughters.get_value()
        sx = self.cx + self.spindle_x.get_value()
        sep = self.chrom_sep.get_value() * (1 - q) + self.SEP * q
        k = self.r / 2.72
        return VGroup(self._cluster([sx-sep, self.cy, 0], k), self._cluster([sx+sep, self.cy, 0], k))

    @staticmethod
    def _cluster(p, scale=1):
        return VGroup(*[
            Line(np.array(p)+[-0.12, y-0.20, 0], np.array(p)+[0.12, y+0.20, 0], color=TEXT, stroke_width=5)
            for y in (-0.28, 0, 0.28)
        ]).scale(scale, about_point=np.array(p, dtype=float))


def add_rig(scene, rig):
    scene.add(rig.parts)


def ghost_option(n, text, y, kind):
    center = np.array([4.10, y, 0])
    cell = Ellipse(2.25, 1.28, color=GREY, stroke_width=4, fill_color=GREY, fill_opacity=0.04)
    spindle = VGroup(Line([-0.62, 0, 0], [0.62, 0, 0], color=BLUE, stroke_width=4), Dot([-0.62,0,0], radius=.06,color=BLUE), Dot([.62,0,0], radius=.06,color=BLUE))
    action = VGroup()
    if kind == 1:
        action = VGroup(arrow([0,.60,0],[0,.06,0],BLUE,4), arrow([0,-.60,0],[0,-.06,0],BLUE,4))
    elif kind == 2:
        action = VGroup(*[Line([-.22,s*.55,0],[.22,s*.55,0],color=MAGENTA,stroke_width=10) for s in (1,-1)])
    else:
        action = VGroup(*[Line([-.30,s*.57,0],[.30,s*.57,0],color=AMBER,stroke_width=9) for s in (1,-1)], *[Line([-.22,s*.46,0],[.22,s*.46,0],color=MAGENTA,stroke_width=9) for s in (1,-1)])
    pic = VGroup(cell, spindle, action).move_to(center + DOWN*.12)
    txt = label(text, 28).next_to(pic, DOWN, buff=.10)
    return VGroup(badge(n, center+LEFT*1.45+UP*.23), pic, txt)


def options_column():
    return VGroup(ghost_option(1,"Spindle pulls surface",1.82,1), ghost_option(2,"Ring comes first",-.05,2), ghost_option(3,"Signal, then ring",-1.92,3))


def clock(pos=(5.55,2.65,0)):
    face = Circle(.34,color=TEXT,stroke_width=3)
    hand = Line(ORIGIN,UP*.24,color=TEXT,stroke_width=4)
    return VGroup(face, hand).move_to(pos)


def pathway(y=-3.40):
    a=chip("microtubules",BLUE,28); b=chip("RhoA band",AMBER,28); c=chip("furrow",GREY,28)
    g=VGroup(a,arrow(ORIGIN,RIGHT*.65,GREY),b,arrow(ORIGIN,RIGHT*.65,GREY),c).arrange(RIGHT,buff=.16).move_to([0,y,0])
    return g


class S00Hook(SpokenScene, TitleCard):
    LESSON = "Cytokinesis"
    TITLE = "The Band Before the Furrow"
    def construct(self):
        rig=CellRig(); add_rig(self,rig)
        name=label("sea urchin embryo cell",30).to_corner(UL,buff=.45)
        self.add(name)
        rig.breathe.add_updater(lambda m,dt: m.increment_value(dt*.55))
        self.play(rig.chrom_sep.animate.set_value(1.32),run_time=5.7,rate_func=linear)
        self.at("right between")
        mid=DashedLine([rig.cx,2.48,0],[rig.cx,-3.0,0],color=TEXT,dash_length=.15)
        self.play(Create(mid),run_time=.7); self.play(FadeOut(mid),run_time=.35)
        self.at("How does its surface")
        q=question_card()
        self.play(FadeIn(q,shift=DOWN*.12),FadeOut(name),run_time=.55)
        self.finish()


class S01Title(Scene):
    LESSON = "Cytokinesis"
    TITLE = "The Band Before the Furrow"
    def construct(self):
        rig=CellRig(chrom_sep=1.32); add_rig(self,rig)
        self.add(question_card())
        title=T(self.TITLE,50,font=TITLE_FONT).move_to([0,-2.62,0])
        rule=Line(LEFT*2,RIGHT*2,color=GOLD,stroke_width=4).next_to(title,DOWN,buff=.12)
        self.play(FadeIn(title,shift=UP*.12),GrowFromCenter(rule),rig.chrom_sep.animate.set_value(1.43),run_time=1.6)
        self.wait(.9)


class S02Inside(SpokenScene):
    def construct(self):
        rig=CellRig(chrom_sep=1.43); add_rig(self,rig)
        self.play(rig.breathe.animate.set_value(1),run_time=1.8,rate_func=there_and_back)
        surface=label("cell surface",30,GREY).move_to([4.45,1.65,0]); pointer=arrow([3.55,1.4,0],[2.15,1.75,0],GREY)
        self.play(FadeIn(surface),GrowArrow(pointer),run_time=.7)
        self.at("surface pinches in")
        fur=label("furrow",30,GREY).move_to([3.95,-1.9,0])
        self.play(rig.dent.animate.set_value(.48),FadeIn(fur),run_time=1.2)
        self.play(rig.dent.animate.set_value(0),FadeOut(fur),run_time=.75)
        self.at("sits deep inside")
        glow=SurroundingRectangle(rig.parts[4],color=BLUE,buff=.18,corner_radius=.25,stroke_width=0).set_fill(BLUE,opacity=.18)
        self.play(FadeOut(surface),FadeOut(pointer),FadeIn(glow),run_time=.7)
        self.at("It is the spindle")
        sp=label("spindle",30,BLUE).move_to([rig.cx,-1.25,0])
        self.play(FadeIn(sp),Indicate(rig.parts[4],color=BLUE),run_time=.9)
        self.at("star shaped aster")
        ast=label("aster",30,BLUE).move_to([-3.85,.95,0]); ap=arrow([-3.4,.75,0],[-2.25,.1,0],BLUE)
        self.play(FadeIn(ast),GrowArrow(ap),FadeOut(glow),rig.chrom_sep.animate.set_value(1.55),run_time=1.1)
        self.finish()


class S03Options(SpokenScene):
    def construct(self):
        rig=CellRig(cx=-3.55,r=1.55,chrom_sep=.66); add_rig(self,rig)
        head=label("Three possible answers",32).move_to([3.8,3.15,0]); self.play(FadeIn(head),run_time=.6)
        opts=options_column(); one,two,three=opts
        self.at("One")
        self.play(FadeIn(one,shift=LEFT*.25),run_time=1.0)
        self.play(Indicate(one[1],color=BLUE),run_time=1.5)
        self.at("Two")
        self.play(FadeIn(two,shift=LEFT*.25),run_time=1.0)
        self.play(Indicate(two[1],color=MAGENTA),run_time=1.5)
        self.at("Three")
        self.play(FadeIn(three,shift=LEFT*.25),run_time=1.0)
        self.at("signal marks the surface")
        self.play(Indicate(three[1],color=AMBER),run_time=1.7)
        self.play(Indicate(three[1],color=MAGENTA),run_time=1.6)
        self.finish()


class S04Switch(SpokenScene):
    def construct(self):
        rig=CellRig(cx=-3.55,r=1.55,chrom_sep=.66); add_rig(self,rig)
        opts=options_column()
        for option in opts:
            option[0].set_opacity(.22)
            option[1].set_opacity(.22)
            option[2].set_opacity(0)
        panel=RoundedRectangle(width=5.2,height=3.7,corner_radius=.2,color=GREY,fill_color=BG,fill_opacity=.96).move_to([3.2,.35,0])
        rho=chip("RhoA",GREY,32).move_to([2.55,.45,0]); gdp=chip("GDP",GREY,28).next_to(rho,RIGHT,buff=.02); off=label("OFF",28,GREY).move_to([3.1,-.45,0])
        self.play(FadeIn(panel),FadeIn(rho,shift=UP*.15),FadeIn(gdp),FadeIn(off),run_time=1.6)
        self.at("ROA is on")
        gtp=chip("GTP",AMBER,28).move_to(gdp); on=label("ON",28,AMBER).move_to(off)
        rho_on=chip("RhoA",AMBER,32).move_to(rho)
        self.play(Transform(rho,rho_on),Transform(gdp,gtp),Transform(off,on),run_time=1.0)
        self.at("off when it holds")
        self.play(Transform(rho,chip("RhoA",GREY,32).move_to(rho)),Transform(gdp,chip("GDP",GREY,28).move_to(gdp)),Transform(off,label("OFF",28,GREY).move_to(off)),run_time=.8)
        self.at("glowing probe")
        crescent=Arc(radius=.34,start_angle=.42,angle=2.3,color=GREEN,stroke_width=9)
        probe=VGroup(crescent,label("probe",28,GREEN).next_to(crescent,UP,buff=.10)).move_to([.65,1.6,0])
        self.play(FadeIn(probe),probe.animate.move_to([1.2,-1.1,0]),run_time=.9)
        self.play(Transform(rho,rho_on),Transform(gdp,gtp),Transform(off,on),probe.animate.next_to(rho,UP,buff=-.1),run_time=1.2)
        self.play(Indicate(rho,color=GREEN,scale_factor=1.12),run_time=1.0)
        self.finish()


class S05Watch(Scene):
    def construct(self):
        rig=CellRig(); add_rig(self,rig); c=clock(); self.add(c)
        self.play(rig.band_op.animate.set_value(1),Rotate(c[1],TAU,about_point=c[0].get_center()),run_time=3.5,rate_func=linear)


class S06Band(SpokenScene):
    def construct(self):
        rig=CellRig(band=1); add_rig(self,rig); c=clock(); self.add(c)
        self.play(Indicate(rig.parts[2],color=TEXT,scale_factor=1.0),run_time=1.7)
        self.at("shown here in amber")
        key=concept_key().move_to([4.75,2.0,0]); self.play(FadeIn(key),run_time=.65)
        self.at("One to four minutes later")
        line=Line([2.80,-2.92,0],[6.10,-2.92,0],color=GREY,stroke_width=5)
        bandtick=VGroup(Line([3.05,-3.16,0],[3.05,-2.68,0],color=AMBER,stroke_width=7),label("band",28,AMBER).move_to([3.05,-2.34,0]))
        gap=label("1–4 min",28).move_to([4.45,-3.35,0])
        furtick=VGroup(Line([5.85,-3.16,0],[5.85,-2.68,0],color=GREY,stroke_width=7),label("furrow",28,GREY).move_to([5.85,-2.34,0]))
        self.play(Create(line),FadeIn(bandtick),Rotate(c[1],TAU,about_point=c[0].get_center()),run_time=.9)
        self.play(FadeIn(gap),FadeIn(furtick),rig.dent.animate.set_value(.52),run_time=1.4)
        self.at("frog embryos")
        frog=VGroup(Ellipse(1.55,1.25,color=GREY,stroke_width=4),Line([0,-.56,0],[0,.56,0],color=AMBER,stroke_width=9),label("frog embryo",28).next_to(ORIGIN,DOWN,buff=.82)).move_to([4.65,-1.5,0])
        self.remove(line,bandtick,gap,furtick)
        self.play(FadeIn(frog),run_time=.7); self.play(Indicate(frog[1],color=AMBER),run_time=.8)
        self.at("mark comes before")
        self.remove(frog)
        order=VGroup(chip("band",AMBER,28),arrow(ORIGIN,RIGHT*.75,GREY),chip("furrow",GREY,28)).arrange(RIGHT,buff=.18).move_to([4.35,-2.85,0])
        self.play(FadeIn(order),run_time=.55)
        self.play(Indicate(order[0],color=AMBER),Indicate(order[2],color=GREY),run_time=1.0)
        self.finish()


class S07Actin(SpokenScene):
    def construct(self):
        rig=CellRig(); add_rig(self,rig); key=concept_key().move_to([4.75,2.65,0]); self.add(key)
        self.play(rig.ring_op.animate.set_value(.65),run_time=1.4)
        blocked=VGroup(label("actin blocked",30,RED),Line(LEFT*.9,RIGHT*.9,color=RED,stroke_width=8)).arrange(DOWN,buff=.12).move_to([4.35,.6,0])
        self.at("blocked actin assembly")
        self.play(FadeIn(blocked),Flash(rig.parts[3],color=RED),rig.ring_op.animate.set_value(0),run_time=1.1)
        self.at("amber band still formed")
        self.play(rig.band_op.animate.set_value(1),run_time=1.7)
        self.at("signal does not need")
        self.remove(blocked)
        self.play(Indicate(rig.parts[2],color=TEXT,scale_factor=1.0),run_time=1.2)
        self.at("Answer 2 is out")
        opt=ghost_option(2,"Ring comes first",-1.9,2); x=VGroup(Line(LEFT*.65+UP*.65,RIGHT*.65+DOWN*.65,color=RED,stroke_width=9),Line(LEFT*.65+DOWN*.65,RIGHT*.65+UP*.65,color=RED,stroke_width=9)).move_to(opt)
        self.play(FadeIn(opt),Create(x),run_time=.75); self.play(FadeOut(opt),FadeOut(x),run_time=.65)
        self.finish()


class S08Predict(SpokenScene):
    def construct(self):
        rig=CellRig(band=1,dent=.52); add_rig(self,rig); self.add(concept_key().move_to([4.75,2.65,0]))
        self.play(Indicate(rig.parts[0],color=GREY),run_time=1.3)
        self.at("blunt needle")
        needle=Line([-6.2,2.2,0],[rig.cx-1.80,rig.cy+.12,0],color=TEXT,stroke_width=9).set_z_index(5)
        tip=Circle(.12,color=TEXT,fill_color=TEXT,fill_opacity=1).move_to(needle.get_end())
        def sleeve():
            a,b=needle.get_start(),needle.get_end(); u=(b-a)/np.linalg.norm(b-a); c=np.array([rig.cx,rig.cy,0]); q=np.dot(c-a,u); h2=rig.r**2-np.linalg.norm(a+q*u-c)**2
            s=q-math.sqrt(max(h2,0)); L=np.linalg.norm(b-a)
            if s>L-.02: return VGroup()
            p,e=a+(s-.03)*u,a+(L+.14)*u; n=np.array([-u[1],u[0],0])*.17
            wall=VMobject(color=GREY,stroke_width=5).set_points_as_corners([p+n,e+n*.9,e+u*.10+n*.35,e+u*.10-n*.35,e-n*.9,p-n])
            hole=Polygon(p+n-u*.08,e+n*.9,e+u*.10+n*.35,e+u*.10-n*.35,e-n*.9,p-n-u*.08,stroke_width=0,fill_color=BG,fill_opacity=1)
            return VGroup(hole,wall).set_z_index(4)
        fold=always_redraw(sleeve); self.add(fold); full=needle.copy(); tip.set_z_index(5)
        needle.put_start_and_end_on([-6.2,2.2,0],[-6.1,2.153,0]); tip.move_to(needle.get_end()); self.add(needle,tip)
        self.play(Transform(needle,full),tip.animate.move_to(full.get_end()),run_time=.75)
        self.play(rig.spindle_x.animate.set_value(1.05),rig.chrom_sep.animate.set_value(1.18),VGroup(needle,tip).animate.shift(RIGHT*1.23),run_time=1.55)
        self.play(needle.animate.put_start_and_end_on([-6.2,2.2,0],[-6.1,2.153,0]),tip.animate.move_to([-6.1,2.153,0]),run_time=.45); self.remove(needle,tip,fold)
        self.at("What moves first")
        q=question_card("What moves first?",["furrow","amber band","nothing"])
        self.play(FadeIn(q,shift=DOWN*.1),run_time=.8)
        self.play(Indicate(q[1][1],color=TEXT),run_time=1.1)
        self.finish()


class S09Think(Scene):
    def construct(self):
        rig=CellRig(band=1,dent=.52,spindle_x=1.05,chrom_sep=1.18); add_rig(self,rig)
        q=question_card("What moves first?",["furrow","amber band","nothing"]); self.add(q)
        self.play(rig.breathe.animate.set_value(6),run_time=4.5,rate_func=linear)


class S10Reveal(SpokenScene):
    def construct(self):
        rig=CellRig(band=1,dent=.52,spindle_x=1.05,chrom_sep=1.18); add_rig(self,rig)
        q=question_card("What moves first?",["furrow","amber band","nothing"]); self.add(q)
        schem=label("schematic",28,GREY).to_corner(DR,buff=.45)
        self.play(FadeOut(q),FadeIn(schem),run_time=.65)
        self.at("active row A gathers")
        self.play(rig.band_op.animate.set_value(0),run_time=.8)
        rig.band_x.set_value(1.05)
        self.play(rig.band_op.animate.set_value(1),run_time=2.2)
        self.at("Only then")
        self.play(rig.dent.animate.set_value(0),run_time=.65); rig.dent_x.set_value(1.05)
        self.play(rig.dent.animate.set_value(.52),run_time=1.35)
        self.at("band leads")
        lead=VGroup(chip("band",AMBER,30),arrow(ORIGIN,RIGHT*.8,GREY),chip("furrow",GREY,30)).arrange(RIGHT,buff=.2).move_to([0,-3.43,0])
        self.play(FadeIn(lead),run_time=.75); self.play(Indicate(lead[0],color=AMBER),Indicate(lead[2],color=GREY),run_time=1.05)
        self.at("argues against")
        bad=ghost_option(1,"Spindle pulls surface",2.15,1).scale(.86).set_opacity(.65)
        self.play(FadeIn(bad),run_time=.5); self.play(FadeOut(bad),run_time=.7)
        self.at("answer three")
        good=ghost_option(3,"Signal, then ring",2.05,3).scale(.86)
        self.play(FadeIn(good),Indicate(good,color=AMBER),run_time=.9)
        self.finish()


class S11Idea(SpokenScene):
    def construct(self):
        rig=CellRig(spindle_x=1.05,band_x=1.05,dent_x=1.05,band=1,dent=.52,chrom_sep=1.18); add_rig(self,rig)
        rule=label("Microtubules place the RhoA band; the furrow follows.",34).move_to([0,3.15,0])
        self.play(FadeIn(rule),run_time=1.1)
        p=pathway(-3.43); self.at("anaphase microtubules")
        self.play(FadeIn(p[0]),run_time=.75)
        self.play(GrowArrow(p[1]),FadeIn(p[2]),run_time=.9)
        self.play(GrowArrow(p[3]),FadeIn(p[4]),run_time=.9)
        self.at("Move the microtubules")
        self.play(rig.spindle_x.animate.set_value(.25),run_time=1.3)
        self.at("band moves first")
        self.play(rig.band_op.animate.set_value(0),run_time=.35); rig.band_x.set_value(.25)
        self.play(rig.band_op.animate.set_value(1),run_time=.85)
        self.at("furrow follows")
        self.play(rig.dent.animate.set_value(0),run_time=.3); rig.dent_x.set_value(.25)
        self.play(rig.dent.animate.set_value(.52),run_time=.75)
        self.finish()


class S12Ring(SpokenScene):
    def construct(self):
        # A cut across the middle of the cell: membrane on top, and everything else INSIDE it, below.
        # Order from outside in: membrane, active RhoA on its inner face, then the ring's filaments.
        O=np.array([0,-3.75,0]); at=lambda r,deg: O+r*np.array([math.cos(deg*DEGREES),math.sin(deg*DEGREES),0])
        inside=VMobject(stroke_width=0,fill_color=GREY,fill_opacity=.13).set_points_as_corners([at(5.6,d) for d in np.linspace(4,176,80)]+[at(5.6,4)])
        membrane=Arc(radius=5.6,start_angle=4*DEGREES,angle=172*DEGREES,arc_center=O,color=GREY,stroke_width=12)
        names=VGroup(label("cell membrane",28,GREY).move_to([-4.55,2.3,0]),label("outside",28,GREY).move_to([0,2.75,0]),label("inside the cell",28,GREY).move_to([0,-2.35,0]))
        shimmer=ValueTracker(0)
        shimmer.add_updater(lambda m,dt:m.increment_value(dt*2.1))
        band=always_redraw(lambda: Arc(radius=5.33,start_angle=62*DEGREES,angle=56*DEGREES,arc_center=O,color=AMBER,
                                        stroke_width=17+2.2*math.sin(shimmer.get_value())))
        key=concept_key().move_to([4.75,2.3,0])
        self.add(inside,membrane,names,band,key,shimmer)
        self.play(Indicate(band,color=AMBER,scale_factor=1.03),run_time=1.0)
        self.at("turns on formans")
        formin=chip("formin",MAGENTA,30).move_to([-2.35,.05,0]); myosin=chip("myosin II",TEXT,30).move_to([2.35,.05,0])
        on=VGroup(arrow([-1.9,1.22,0],[-2.2,.5,0],AMBER),arrow([1.9,1.22,0],[2.2,.5,0],AMBER))
        self.play(GrowArrow(on[0]),GrowArrow(on[1]),FadeIn(formin),FadeIn(myosin),run_time=1.25)
        self.at("Formans build")
        self.play(FadeOut(on),FadeOut(myosin),run_time=.3)
        def filament(r,a,b):
            return VGroup(Arc(radius=r,start_angle=a*DEGREES,angle=(b-a)*DEGREES,arc_center=O,color=MAGENTA,stroke_width=5),
                          *[Dot(at(r,d),radius=.09,color=MAGENTA) for d in np.linspace(a,b,11)])
        f1=filament(4.75,122,82); f2=filament(4.2,58,98)
        aname=label("actin",28,MAGENTA).move_to([-3.25,-.55,0])
        self.play(FadeOut(formin),Create(f1),Create(f2),FadeIn(aname),run_time=1.95)
        self.at("Myosin 2")
        rod=Line(at(4.475,93.4),at(4.475,86.6),color=TEXT,stroke_width=9)
        motor=VGroup(rod,*[Dot(at(r_,th),radius=.08,color=TEXT) for r_,th in ((4.62,93.9),(4.62,92.4),(4.33,87.6),(4.33,86.1))])     # one bipolar motor lying along the filaments: heads at one end hold one, heads at the other end hold the other
        mname=label("myosin II",28,TEXT).move_to([0,-.35,0])
        self.play(FadeIn(motor),FadeIn(mname),run_time=.65)
        self.at("pulls those filaments")
        self.play(Rotate(f1,-11*DEGREES,about_point=O),Rotate(f2,11*DEGREES,about_point=O),run_time=1.8)
        self.at("result is a ring")
        self.remove(inside,membrane,names,band,key,motor,mname,aname,f1,f2)
        rig=CellRig(band=1,ring=0,dent=.25); add_rig(self,rig)
        self.play(rig.ring_op.animate.set_value(1),run_time=.75)
        self.at("drawstring")
        word=label("drawstring",30,MAGENTA).move_to([4.7,-2.15,0]); self.play(FadeIn(word),rig.dent.animate.set_value(.95),run_time=1.0)
        self.play(FadeOut(word),run_time=.35)
        self.finish()


class S13Close(Scene):
    def construct(self):
        rig=CellRig(band=1,ring=1,dent=.95); add_rig(self,rig)
        self.play(rig.dent.animate.set_value(2.45),run_time=1.65)
        self.play(rig.daughters.animate.set_value(1),rig.ring_op.animate.set_value(0),rig.band_op.animate.set_value(0),run_time=1.35)


class S14Return(SpokenScene):
    def construct(self):
        rig=CellRig(daughters=1); add_rig(self,rig)
        rig.breathe.add_updater(lambda m,dt:m.increment_value(dt*.32))
        bridge=label("bridge",30,GREY).move_to([rig.cx,2.45,0]); bp=arrow([rig.cx,2.12,0],[rig.cx,-.05,0],GREY)
        self.play(FadeIn(bridge),GrowArrow(bp),run_time=1.5)
        self.at("separate job")
        self.play(Indicate(rig.parts[0],color=GREY),run_time=1.0)
        self.at("One question stays open")
        # the question is about the anaphase cell, so go back to it: from the midzone to the membrane at the middle
        rig2=CellRig(band=1,dent=.3,chrom_sep=1.32)
        self.remove(bridge,bp,*rig.parts); add_rig(self,rig2)
        q=question_card("Microtubules inside, RhoA at membrane: how?")
        dots=DashedLine([rig2.cx,rig2.cy+.35,0],[rig2.cx,rig2.cy+2.05,0],color=TEXT,dash_length=.13); qm=label("?",40).move_to([rig2.cx+.4,rig2.cy+1.2,0])
        self.play(FadeIn(q),Create(dots),FadeIn(qm),run_time=1.3)
        self.play(Wiggle(qm),run_time=1.0)
        self.at("settled earlier")
        self.remove(q,dots,qm)
        self.play(Indicate(rig2.parts[2],color=TEXT,scale_factor=1.0),run_time=.65)
        p=pathway(); self.play(FadeIn(p[0]),run_time=.5); self.play(GrowArrow(p[1]),FadeIn(p[2]),run_time=.55); self.play(GrowArrow(p[3]),FadeIn(p[4]),run_time=.55)
        self.finish()


class S15End(EndCard):
    LINE = "Microtubules place the RhoA band; the furrow follows."

