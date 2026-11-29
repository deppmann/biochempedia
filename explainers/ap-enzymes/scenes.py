"""A Lower Hill: revised, carried enzyme cartoons and computed data plots.

Energy is an explicitly schematic smoothstep model with fixed valley heights.
All activity traces are PCHIP evaluations of the lesson's five measurements;
uncertainties are the lesson's propagated values. No molecular structures.
"""
from bp_style import *
from bp_style import SpokenScene as _SpokenScene
from scipy.interpolate import PchipInterpolator

TEMPS = np.array([29., 33., 37., 42., 46.])
ACT20 = np.array([64., 79., 87., 100., 74.])
ERR20 = np.array([7., 4., 6., 10., 5.])
ACT60 = np.array([74., 91., 100., 86., 51.])
ERR60 = np.array([7., 3., 5., 5., 2.])


class SpokenScene(_SpokenScene):
    # Keep render diagnostics in the renderer's scratch directory, not the sources.
    def at(self, phrase, lead=.2, nth=0):
        rest = self.t_of(phrase, nth) - lead - self.elapsed()
        if rest > .02:
            self.wait(rest)


def label(s, x, y, size=28, color=TEXT):
    if '\n' in s:
        # Paragraph centers the glyphs in one Text object, preserving one label
        # for layout checking, rather than treating its rows as separate cards.
        p=Paragraph(*s.split('\n'),alignment='center',font=FONT,
                    font_size=size,color=color,line_spacing=.45,disable_ligatures=True)
        return p.lines_text.move_to([x,y,0])
    return T(s,size,color).move_to([x,y,0])


def stamp(s, x, y, color=TEXT, size=28, width=None):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=max(width or 0, t.width+.5), height=t.height+.32,
                         corner_radius=.13, stroke_color=color, stroke_width=1.5,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


def leader(text, target, color=TEXT, side=DOWN):
    start = text.get_edge_center(side)
    return Line(start, np.array(target), color=color, stroke_width=2, buff=.08)


class Plot:
    def __init__(self, box, xr, yr, xticks=(), yticks=(), size=26):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr
        self.parts = VGroup(Line(self.pt(xr[0], yr[0]), self.pt(xr[1], yr[0]), color=TEXT, stroke_width=2),
                            Line(self.pt(xr[0], yr[0]), self.pt(xr[0], yr[1]), color=TEXT, stroke_width=2))
        self.ylabels = {}
        for v, s in xticks:
            p = self.pt(v, yr[0])
            self.parts.add(Line(p, p+DOWN*.08, color=TEXT), T(s, size).next_to(p, DOWN, buff=.14))
        for v, s in yticks:
            p = self.pt(xr[0], v)
            t = T(s, size).next_to(p, LEFT, buff=.13)
            self.ylabels[v] = t
            if v==0:t.shift(UP*.12)
            self.parts.add(Line(p, p+LEFT*.08, color=TEXT), t)

    def pt(self, x, y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0), 0.])


# Exact shared pocket wall: the highlight and silhouette use the same points.
def pocket_points(closed=False):
    lip = .43 if closed else .76
    return [(-3.55, -lip), (-4.20, -lip), (-4.66, -.36),
            (-4.66, .36), (-4.20, lip), (-3.55, lip)]


def protein(closed=False, unfolded=False):
    m = VMobject(stroke_color=TEAL, stroke_width=4, fill_color=TEAL, fill_opacity=.16)
    if unfolded:
        pts = [(-5.85, 2.12), (-4.65, 1.55), (-3.65, 1.95), (-3.80, .75),
               (-5.35, -.08), (-5.45, -1.14), (-3.55, -2.12)]
        m.set_points_smoothly([np.array([x,y,0]) for x,y in pts])
        return m.set_fill(opacity=0).set_stroke(width=13)
    # Bezier outer boundary, straight, carefully cleared cleft interior.
    m.start_new_path(np.array([-3.55, .43 if closed else .76, 0]))
    m.add_cubic_bezier_curve_to(np.array([-3.25,2.85,0]),np.array([-5.78,2.95,0]),np.array([-6.05,1.3,0]))
    m.add_cubic_bezier_curve_to(np.array([-6.50,-1.65,0]),np.array([-5.42,-2.8,0]),np.array([-4.28,-2.40,0]))
    m.add_cubic_bezier_curve_to(np.array([-3.5,-2.18,0]),np.array([-3.22,-1.3,0]),np.array([-3.55,-.43 if closed else -.76,0]))
    m.add_points_as_corners([np.array([x,y,0]) for x,y in pocket_points(closed)[1:]])
    m.close_path()
    return m


def pocket_highlight(closed=False, color=TEAL):
    m = VMobject(stroke_color=color, stroke_width=8)
    return m.set_points_as_corners([np.array([x,y,0]) for x,y in pocket_points(closed)])


def substrate(x=-3.35, y=0, color=WHITE):
    return RoundedRectangle(width=.56, height=.64, corner_radius=.12,
                            stroke_color=color, stroke_width=3,
                            fill_color=color, fill_opacity=.22).move_to([x,y,0])


class Chamber:
    def __init__(self, closed=False, unfolded=False, moving=True):
        self.outline = RoundedRectangle(width=3.6, height=5.9, corner_radius=.24,
                         stroke_color=TEAL, stroke_width=1.3, stroke_opacity=.4,
                         fill_color=TEAL, fill_opacity=.025).move_to([-4.75,0,0])
        self.body = protein(closed, unfolded)
        self.title = label('enzyme', -4.75, 3.36, 30, TEAL)
        self.schematic = label('schematic', -4.75, -3.42, 26)
        self.motes = VGroup()
        for i, (x,y) in enumerate([(-3.35,2.45),(-3.35,-2.45)]):
            d = Dot([x,y,0], radius=.065, color=WHITE)
            if moving:
                origin=d.get_center().copy()
                def drift(m, dt, origin=origin, phase=i*2):
                    m.age=getattr(m,'age',0)+dt
                    m.move_to(origin+np.array([.07*np.sin(m.age*.7+phase),.10*np.sin(m.age*.5+phase),0]))
                d.add_updater(drift)
            self.motes.add(d)
        self.all=VGroup(self.outline,self.body,self.title,self.schematic,self.motes)


def charge_marks(shifted=False):
    return VGroup(label('+' if shifted else '−',-4.20,1.0,26,BLUE if shifted else TEAL),
                  label('+',-4.20,-1.0,26,BLUE if shifted else TEAL))


def pocket_bonds():
    # Weak links in a schematic cartoon, never atom/bond geometry.
    return VGroup(*[DashedLine([-5.65,y,0],[-4.95,y+.35,0],color=TEAL,
                             stroke_width=3,dash_length=.07) for y in (-1.25,.9)])


def energy(t, peak=.95):
    t=np.asarray(t)
    u=np.where(t<=.48,t/.48,(t-.48)/.52)
    q=6*u**5-15*u**4+10*u**3
    return np.where(t<=.48,.55+(peak-.55)*q,peak+(.20-peak)*q)


class Ridge:
    def __init__(self, lower=False):
        # Valley-to-crest span is 6.1 units (76% of frame height).
        self.p=Plot((-2.35,6.25,-2.90,3.20),(0,1),(.20,.95))
        def curve(pk,color):
            m=VMobject(stroke_color=color,stroke_width=4)
            m.set_points_as_corners([self.p.pt(t,float(energy(t,pk))) for t in np.linspace(0,1,301)])
            return m
        self.high=DashedVMobject(curve(.95,TEXT),num_dashes=65,dashed_ratio=.57)
        self.low=curve(.70,GOLD)
        self.names=VGroup(label('reactants',-1.3,-.52,26),label('products',5.5,-3.22,26))
        self.tag=label('computed energy profile · schematic',1.95,3.61,26)
        self.all=VGroup(self.high,self.names,self.tag)
        if lower:self.all.add(self.low)

    def point(self,t,peak=.95):return self.p.pt(t,float(energy(t,peak)))

    def guides(self):
        return VGroup(*[DashedLine(self.p.pt(0,e),self.p.pt(1,e),color=TEXT,
                                  stroke_opacity=.35,dash_length=.10) for e in (.55,.20)])

    def dim(self):
        self.high.set_stroke(opacity=.13)
        self.low.set_stroke(opacity=.13)
        self.names.set_opacity(0)
        self.tag.set_opacity(0)
        return self


def rate_meter(value=.5, chamber=False):
    x,y,w=(-4.75,2.77,2.55) if chamber else (2.,-1.55,6.4)
    r=RoundedRectangle(width=w,height=.24 if chamber else .35,corner_radius=.09,stroke_color=GOLD,stroke_width=2).move_to([x,y,0])
    f=Rectangle(width=(w-.16)*max(.01,value),height=.12 if chamber else .18,stroke_width=0,fill_color=GOLD,fill_opacity=1)
    f.move_to([x-w/2+.08+f.width/2,y,0])
    return VGroup(r,f,label('reaction rate',x,3.36 if chamber else y+.45,26 if chamber else 30,GOLD))


def factors():
    sites=VGroup(*[protein().scale(.25).move_to([x,1.4,0]) for x in (-.15,2.,4.15)])
    st=label('working active sites',2.,2.65,32,TEAL)
    arrows=VGroup(*[Arrow([x-.5,-.25,0],[x+.4,.70,0],buff=.05,color=WHITE,stroke_width=4)
                    for x in (-.15,2.,4.15)])
    hits=label('substrate hits per second',2.,-.67,30)
    feed=VGroup(Arrow([5.7,-.7,0],[5.7,-1.55,0],buff=0,color=GOLD,stroke_width=3),
                Arrow([5.7,-1.55,0],[5.25,-1.55,0],buff=0,color=GOLD,stroke_width=3))
    return VGroup(sites,st,arrows,hits,feed,rate_meter(.65))


class TemperaturePlot:
    def __init__(self,both=False,labels=True):
        self.p=Plot((-1.45,6.25,-2.65,3.35),(25,50),(0,115),
                    xticks=[(v,str(v)) for v in (25,30,35,40,45,50)],
                    yticks=[(v,str(v)) for v in (0,50,100)])
        self.axes=VGroup(self.p.parts,
                        label('relative activity (%)',-2.42,.25,26).rotate(PI/2),
                        label('temperature (°C)',2.4,-3.38,28))
        self.curve20,self.points20,self.err20=self.dataset(ACT20,ERR20,GOLD)
        self.curve60,self.points60,self.err60=self.dataset(ACT60,ERR60,RED)
        a=label('20 min peak: 42 °C',2.3,.65,26,GOLD)
        b=label('60 min peak: 37 °C',.35,3.53,26,RED)
        self.peak20=VGroup(a,leader(a,self.p.pt(42,100),GOLD,UP))
        self.peak60=VGroup(b,leader(b,self.p.pt(37,105),RED,DOWN))
        self.source=label('computed · Almeida & Marana (2019)',2.1,-2.25,26)
        self.all=VGroup(self.axes,self.curve20,self.points20,self.err20,self.source)
        if labels:self.all.add(self.peak20)
        if both:
            self.all.add(self.curve60,self.points60,self.err60)
            if labels:self.all.add(self.peak60)

    def dataset(self,ys,es,color):
        f=PchipInterpolator(TEMPS,ys)
        m=VMobject(stroke_color=color,stroke_width=4)
        m.set_points_as_corners([self.p.pt(x,float(f(x))) for x in np.linspace(29,46,260)])
        dots=VGroup(*[Dot(self.p.pt(x,y),radius=.065,color=color) for x,y in zip(TEMPS,ys)])
        errors=VGroup()
        for x,y,e in zip(TEMPS,ys,es):
            lo,hi=self.p.pt(x,y-e),self.p.pt(x,y+e)
            errors.add(VGroup(Line(lo,hi,color=color,stroke_width=2),
                              Line(lo+LEFT*.09,lo+RIGHT*.09,color=color,stroke_width=2),
                              Line(hi+LEFT*.09,hi+RIGHT*.09,color=color,stroke_width=2)))
        return m,dots,errors


def prediction_extras():
    clock=stamp('20 min → 60 min',4.9,3.43,RED,26)
    mark=label('?',4.6,2.42,44,RED)
    q=stamp('Predict: at 60 min,\nsame peak or shifted?',2.,-1.1,TEXT,32,width=6.6)
    return VGroup(clock,mark,q)


def heat_cues():
    return VGroup(*[ArcBetweenPoints([x,1.1,0],[x+.10,1.9,0],angle=.6,color=RED,stroke_width=3)
                    for x in (-5.5,-4.9,-4.3)])


def crossfade_unfold(scene,c):
    new=protein(unfolded=True)
    scene.play(FadeOut(c.body),FadeIn(new),run_time=.65)
    c.body=new


class S00Title(TitleCard):
    TITLE='A Lower Hill'
    LESSON='Enzymes and Their Environment'
    def construct(self):
        c,r=Chamber(),Ridge(True)
        self.add(c.all,r.all)
        title=label(self.TITLE,1.,-1.35,48)
        lesson=label(self.LESSON,1.,-2.05,26)
        self.play(FadeIn(title),FadeIn(lesson),run_time=.35)
        self.wait(1.65)


class S01Question(SpokenScene):
    def construct(self):
        c,r=Chamber(),Ridge()
        self.add(c.all,r.all)
        self.at('millions of years')
        slow=stamp('uncatalysed half-life:\n~78 million years',1.,-1.35,TEXT,28)
        self.play(FadeIn(slow),run_time=.3)
        self.at('fraction of a second')
        fast=stamp('with enzyme: milliseconds',1.,-2.73,GOLD,28)
        self.play(FadeIn(fast),run_time=.25)
        # Alignment omits the final spoken "How?"; use the preceding word end.
        self.wait(max(.01,8.0-self.elapsed()))
        q=stamp('How does one protein\nspeed it so much?',.9,-1.55,TEXT,32)
        self.play(FadeOut(slow),run_time=.1)
        self.add(q)
        self.finish()


class S02Hill(SpokenScene):
    def construct(self):
        c,r=Chamber(),Ridge()
        self.add(c.all,r.all)
        dots=VGroup(*[Dot(radius=.10,color=WHITE) for _ in range(3)])
        for i,d in enumerate(dots):
            d.age=i*.85
            def climb(m,dt,i=i):
                m.age+=dt
                t=.02+(.37-i*.035)*(1-np.cos(2*PI*m.age/4.8))/2
                m.move_to(r.point(t))
            d.add_updater(climb)
        self.add(dots)
        self.at('Molecules must twist')
        arrow=Arrow(r.p.pt(.48,.55),r.p.pt(.48,.95),buff=.02,color=TEXT,stroke_width=4)
        self.play(GrowArrow(arrow),run_time=.65)
        self.at('That climb')
        t=label('activation\nenergy',3.05,-.45,30)
        self.play(FadeIn(t),Create(leader(t,r.p.pt(.48,.60),TEXT,LEFT)),run_time=.35)
        self.at('Without help')
        self.play(Indicate(arrow,color=TEXT,scale_factor=1),run_time=.6)
        self.finish()


class S03LowerPass(SpokenScene):
    def construct(self):
        c,r=Chamber(),Ridge()
        self.add(c.all,r.all)
        self.at('A protein catalyst')
        self.play(Indicate(c.body,color=TEAL,scale_factor=1.015),run_time=.5)
        self.at('opens a lower pass')
        self.play(Create(r.low),run_time=.75)
        self.at('Far more molecules')
        stream=VGroup()
        for i in range(12):
            d=Dot(radius=.065,color=WHITE);d.age=i*.24
            def flow(m,dt):
                m.age+=dt
                t=(m.age/3.0)%1
                m.move_to(r.point(t,.70)).set_color(GREEN if t>.83 else WHITE)
            d.add_updater(flow);stream.add(d)
        self.add(stream)
        t=label('enzyme lowers\nactivation energy',1.5,-.65,28,GOLD)
        line=leader(t,r.point(.48,.70),GOLD,UP)
        self.play(FadeIn(t),Create(line),run_time=.35)
        self.at('Both valleys stay')
        self.play(Create(r.guides()),run_time=.4)
        self.play(FadeIn(label('same start, same end',1.,-1.65,28)),run_time=.3)
        self.at('adds no energy')
        self.play(FadeIn(label('adds no energy; reused',1.,-2.35,28)),run_time=.3)
        self.at('ready to work again')
        self.play(Indicate(c.body,color=TEAL,scale_factor=1.015),run_time=.6)
        self.finish()


class S04ActiveSite(SpokenScene):
    def construct(self):
        c,r=Chamber(),Ridge(True).dim()
        self.add(c.all,r.all)
        self.at('Inside it sits a pocket')
        glow=pocket_highlight()
        self.play(Create(glow),run_time=.45)
        self.at('active site')
        site=label('active site',-4.7,1.32,28,TEAL)
        sl=leader(site,[-4.35,.76,0],TEAL,DOWN)
        self.play(FadeIn(site),Create(sl),run_time=.3)
        self.at('A starting molecule')
        sub=substrate()
        sublabel=label('substrate',-1.9,-.75,26)
        subleader=leader(sublabel,[-3.35,-.32,0],TEXT,LEFT)
        self.play(FadeIn(sub),run_time=.3)
        self.at('the substrate')
        self.play(FadeIn(sublabel),Create(subleader),run_time=.3)
        self.at('must match that pocket')
        bad=Triangle(color=WHITE,fill_color=WHITE,fill_opacity=.15).scale(.28).move_to([-3.35,1.,0])
        self.play(FadeIn(bad),run_time=.15)
        self.play(bad.animate.move_to([-3.72,.65,0]),run_time=.35)
        self.play(bad.animate.move_to([-3.35,1.65,0]),run_time=.45)
        self.at('shape and electric charge')
        sc=VGroup(label('+',-4.15,.13,26),label('−',-4.15,-.15,26))
        self.play(sub.animate.move_to([-4.15,0,0]),FadeOut(sublabel),FadeOut(subleader),FadeIn(charge_marks()),FadeIn(sc),run_time=.55)
        self.at('That double match')
        self.play(FadeOut(bad),run_time=.2)
        self.play(FadeIn(stamp('shape and charge match:\nspecificity',.6,-1.65,TEAL,34)),run_time=.35)
        self.finish()


class S05InducedFit(SpokenScene):
    def construct(self):
        c,r=Chamber(),Ridge(True).dim()
        sub=substrate(-3.35)
        meter=rate_meter(.15,True)
        c.all.remove(c.title)
        self.add(c.all,r.all,sub,meter)
        self.at('The pocket is not a rigid lock')
        self.play(Wiggle(c.body,scale_value=1.008,rotation_angle=.012),run_time=.7)
        self.at('As substrate docks')
        self.play(sub.animate.move_to([-4.15,0,0]),run_time=.55)
        self.at('closes gently around it')
        self.play(Transform(c.body,protein(closed=True)),run_time=.65)
        name=label('induced fit',-4.8,1.25,28,TEAL)
        self.play(FadeIn(name),Create(leader(name,[-4.4,.43,0],TEAL)),run_time=.3)
        self.at('gripping the strained state')
        self.play(sub.animate.scale(.90),run_time=.4)
        self.at('Product leaves')
        self.play(sub.animate.set_color(GREEN).move_to([-3.35,0,0]),run_time=.6)
        product=VGroup(label('product',-1.9,-.75,28,GREEN))
        product.add(leader(product,[-3.35,-.32,0],GREEN,LEFT))
        self.play(FadeIn(product),run_time=.25)
        self.at('the pocket opens back up')
        self.play(Transform(c.body,protein()),run_time=.5)
        self.at('the enzyme works again')
        nxt=substrate(-3.35)
        self.play(FadeOut(sub),FadeOut(product),run_time=.2)
        self.add(nxt)
        self.play(nxt.animate.move_to([-4.15,0,0]),Transform(meter,rate_meter(.65,True)),run_time=.5)
        self.finish()


class S06GuidingIdea(SpokenScene):
    def construct(self):
        c,f=Chamber(),factors()
        self.add(c.all,f)
        self.at('how many active sites still work')
        self.play(Indicate(f[0],color=TEAL,scale_factor=1.03),run_time=.7)
        self.at('how often substrate finds them')
        self.play(LaggedStart(*[Indicate(a,color=WHITE,scale_factor=1.08) for a in f[2]],lag_ratio=.1),run_time=.8)
        self.at('Conditions around the enzyme')
        self.play(FadeIn(label('working sites and substrate\ncollisions set rate',2.,-2.9,30)),run_time=.35)
        self.finish()


class S07HeatAndAcid(SpokenScene):
    def construct(self):
        c=Chamber();sub=substrate(-3.35);bonds=pocket_bonds()
        meter=rate_meter(.4,True)
        c.all.remove(c.title)
        gauge=VGroup(RoundedRectangle(width=.45,height=3.5,corner_radius=.15,color=RED).move_to([5.7,.2,0]),
                     label('temperature',4.65,2.5,30,RED))
        level=Rectangle(width=.25,height=.6,stroke_width=0,fill_color=RED,fill_opacity=1).move_to([5.7,-1.15,0])
        self.add(c.all,sub,bonds,meter,gauge,level)
        self.add(label('faster collisions',1.35,1.35,32))
        self.at('Warming speeds molecules up')
        self.play(level.animate.stretch_to_fit_height(1.8).move_to([5.7,-.55,0]),
                  sub.animate.move_to([-4.15,0,0]),run_time=.7,rate_func=smooth)
        self.play(sub.animate.move_to([-3.35,0,0]),run_time=.55)
        self.at('hit working sites more often')
        self.play(sub.animate.move_to([-4.15,0,0]),run_time=.25)
        self.play(sub.animate.move_to([-3.35,0,0]),Transform(meter,rate_meter(.9,True)),run_time=.25)
        self.at('Too much heat')
        heat=heat_cues()
        self.play(level.animate.stretch_to_fit_height(3.1).move_to([5.7,.10,0]),FadeIn(heat),
                  Wiggle(c.body,scale_value=1.015,rotation_angle=.025),run_time=.6)
        self.at('breaks weak hydrogen bonds')
        hb=label('hydrogen bonds',-4.75,-2.68,26,TEAL)
        hl=leader(hb,[-5.3,-1.1,0],TEAL,UP)
        self.play(FadeIn(hb),Create(hl),run_time=.25)
        self.play(FadeOut(bonds),run_time=.45)
        self.at('unfolds the pocket')
        crossfade_unfold(self,c)
        den=label('denaturation',-4.75,-2.65,26,RED)
        self.play(FadeOut(hb),FadeOut(hl),FadeIn(den),Transform(meter,rate_meter(.07,True)),run_time=.3)
        self.play(sub.animate.move_to([-3.75,0,0]),run_time=.25)
        self.play(sub.animate.move_to([-3.35,0,0]),run_time=.25)
        self.at('Extreme pH')
        # A fresh folded pocket makes the separate charge mechanism visible.
        new=protein()
        self.play(FadeOut(c.body),FadeOut(heat),FadeOut(den),FadeIn(new),run_time=.4)
        c.body=new
        charges=charge_marks()
        ions=VGroup(*[label('+',x,y,28,BLUE) for x,y in [(-3.23,1.15),(-3.23,-1.35),(-3.75,1.35)]])
        ph=label('wrong pH\nshifts charges',1.25,-1.1,32,BLUE)
        self.play(FadeIn(charges),FadeIn(ions),FadeIn(ph),Create(leader(ph,[-3.95,-1.0,0],BLUE,LEFT)),run_time=.3)
        self.at('alters pocket charges')
        self.play(Transform(charges,charge_marks(True)),
                  Indicate(c.body,color=BLUE,scale_factor=1),run_time=.55)
        self.at('breaks those bonds')
        self.play(Indicate(charges,color=BLUE,scale_factor=1.1),run_time=.5)
        self.finish()


class S08TempCurve(SpokenScene):
    def construct(self):
        c,g=Chamber(),TemperaturePlot(labels=False)
        # Start with the complete computed trace, not bare axes.
        self.add(c.all,g.all)
        self.at('rises to a peak')
        rise=label('faster collisions',.65,-.4,28)
        self.play(FadeIn(rise),run_time=.25)
        self.at('The optimum')
        self.play(FadeIn(g.peak20),run_time=.3)
        self.at('then falls')
        fall=label('sites unfolding',4.25,-.4,28,RED)
        self.play(FadeIn(fall),run_time=.25)
        self.at('In 2019')
        self.play(Indicate(g.source,color=TEXT,scale_factor=1),run_time=.5)
        self.at('purified insect enzyme in a test tube')
        note=label('purified insect enzyme\nin a tube',2.,-1.35,28)
        self.play(FadeIn(note),run_time=.3)
        self.at('across five temperatures')
        self.play(LaggedStart(*[Indicate(d,color=GOLD,scale_factor=1.4) for d in g.points20],lag_ratio=.12),run_time=.7)
        self.finish()


class S09Question60(SpokenScene):
    def construct(self):
        c,g=Chamber(),TemperaturePlot()
        self.add(c.all,g.all)
        self.at('That first curve shows activity')
        self.play(Indicate(g.points20[3],color=GOLD,scale_factor=1.4),run_time=.5)
        clock=stamp('20 min',4.9,3.43,GOLD,26)
        self.at('Now compare activity')
        self.play(FadeIn(clock),run_time=.25)
        self.at('60 minutes')
        ex=prediction_extras()
        self.play(Transform(clock,ex[0]),run_time=.45)
        self.at('Will the peak stay')
        self.play(FadeIn(ex[1]),FadeIn(ex[2]),run_time=.35)
        self.finish()


class S10Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        c,g=Chamber(),TemperaturePlot()
        self.add(c.all,g.all,prediction_extras())
        ring=Circle(radius=.36,color=TEXT,stroke_opacity=.25,stroke_width=4).move_to([-5.9,-2.4,0])
        arc=Arc(radius=.36,start_angle=PI/2,angle=TAU,color=GOLD,stroke_width=5).move_to(ring)
        count=label('5',-5.9,-2.4,26,GOLD)
        self.add(ring,arc,count)
        for n in range(5,0,-1):
            count.become(label(str(n),-5.9,-2.4,26,GOLD))
            target=Arc(radius=.36,start_angle=PI/2,angle=max(.001,TAU*(n-1)/5),color=GOLD,stroke_width=5,
                       arc_center=[-5.9,-2.4,0])
            self.play(Transform(arc,target),run_time=1,rate_func=linear)


class S11Reveal60(SpokenScene):
    def construct(self):
        c,g=Chamber(),TemperaturePlot()
        self.add(c.all,g.all)
        self.at('It shifts lower')
        self.play(Create(g.curve60),FadeIn(g.points60),FadeIn(g.err60),run_time=.65)
        self.play(FadeIn(g.peak60),run_time=.25)
        shift=Arrow(g.p.pt(42,114),g.p.pt(37,114),buff=.02,color=RED,stroke_width=3)
        self.play(GrowArrow(shift),run_time=.4)
        self.at('Over 60 minutes')
        heat=heat_cues()
        self.play(FadeIn(heat),run_time=.25)
        # Separate copies avoid any crossing ribbons or filled morph polygon.
        folded=VGroup(*[protein().scale(.40).move_to([-4.75,y,0]) for y in (1.2,-1.35)])
        loose=VGroup(*[protein(unfolded=True).scale(.40).move_to([-4.75,y,0]) for y in (1.2,-1.35)])
        self.play(FadeOut(c.body),FadeIn(folded),run_time=.35)
        self.play(FadeOut(folded),FadeIn(loose),run_time=.65)
        c.body=loose
        self.at("near the enzyme's unfolding temperature")
        melting=DashedLine(g.p.pt(45,15),g.p.pt(45,108),color=RED,dash_length=.10,stroke_width=2)
        note=label('unfolding ~45 °C',2.7,.0,28,RED)
        nl=leader(note,g.p.pt(45,48),RED,RIGHT)
        self.play(Create(melting),FadeIn(note),Create(nl),run_time=.4)
        self.at('Activity at the hottest setting')
        hot=label('46 °C: 74% → 51%\n20 min → 60 min',2.5,-.9,28)
        hl=leader(hot,g.p.pt(46,51),TEXT,RIGHT)
        scale=label('each block scaled to its peak',2.1,-1.68,26)
        self.play(FadeIn(hot),Create(hl),FadeIn(scale),run_time=.35)
        self.at('pulling the peak down')
        self.play(Indicate(g.points60[2],color=RED,scale_factor=1.4),run_time=.5)
        self.finish()


class S12ScaleNote(SpokenScene):
    def construct(self):
        c,g=Chamber(unfolded=True),TemperaturePlot(both=True,labels=False)
        self.add(c.all,g.all)
        guide=DashedLine(g.p.pt(25,100),g.p.pt(48,100),color=TEXT,stroke_opacity=.38,dash_length=.10)
        box=SurroundingRectangle(g.p.ylabels[100],color=TEXT,buff=.08,stroke_width=2)
        self.at('Notice one careful detail')
        self.play(Create(guide),Create(box),run_time=.4)
        self.at('Each test scales its own highest point')
        a=label('20 min peak = 100%',4.25,3.54,26,GOLD)
        b=label('60 min peak = 100%',.35,3.54,26,RED)
        self.play(FadeIn(a),Create(leader(a,g.p.pt(42,100),GOLD,DOWN)),run_time=.3)
        self.play(FadeIn(b),Create(leader(b,g.p.pt(37,100),RED,DOWN)),run_time=.3)
        instruction=label('each block scaled to its peak;\ncompare within a curve',2.1,-.65,30)
        note=label('optimum depends on assay time',2.1,-1.65,28)
        self.play(FadeIn(instruction),FadeIn(note),run_time=.35)
        self.at('Cooler points only look taller')
        self.play(Indicate(g.points20[0],color=GOLD,scale_factor=1.4),
                  Indicate(g.points60[0],color=RED,scale_factor=1.4),run_time=.6)
        self.at('Compare points within each curve')
        self.play(Indicate(instruction,color=TEXT,scale_factor=1),run_time=.5)
        self.finish()


class S13OptimaVary(SpokenScene):
    def construct(self):
        c=Chamber()
        self.add(c.all)
        # Comparison panel exists from the first spoken frame; data remain legible.
        p=Plot((-1.85,1.02,-1.8,2.55),(25,50),(0,115),
               xticks=[(25,'25'),(50,'50')],yticks=[(0,'0'),(100,'100')])
        self.add(p.parts,label('activity (%)',-.2,3.02,26),label('°C',-.1,-2.45,26))
        for ys,color in [(ACT20,GOLD),(ACT60,RED)]:
            f=PchipInterpolator(TEMPS,ys)
            m=VMobject(stroke_color=color,stroke_width=3)
            m.set_points_as_corners([p.pt(x,float(f(x))) for x in np.linspace(29,46,200)])
            self.add(m)
        self.add(label('insect enzyme',-.15,-3.0,26),label('computed',-.15,-3.5,26),
                 label('20 min',-.35,.35,26,GOLD),label('60 min',-.35,-.25,26,RED),
                 label('optima vary · schematic',4.2,3.3,28))
        pepsin=stamp('pepsin\n~pH 2',4.0,1.85,BLUE,30,width=5.2)
        catalase=stamp('Geobacillus catalase\n60–70 °C',4.0,.10,GOLD,28,width=5.2)
        human=stamp('many human cell enzymes\n~pH 7 · 37 °C',4.0,-1.75,TEAL,28,width=5.2)
        # Scaffolds fill the panel; statements appear just before being named.
        placeholders=VGroup(*[RoundedRectangle(width=5.2,height=1.30,corner_radius=.13,
                              stroke_color=TEXT,stroke_opacity=.18).move_to([4.0,y,0]) for y in (1.85,.1,-1.75)])
        self.add(placeholders)
        stable=protein().scale(.43).move_to([-4.75,1.05,0])
        hot=protein(unfolded=True).set_stroke(RED).scale(.43).move_to([-4.75,-1.25,0])
        self.remove(c.body)
        self.add(stable,hot,label('mild heat',-4.75,2.65,26,TEAL),label('overheated',-4.75,-2.55,26,RED))
        self.at('Stomach pepsin')
        self.play(FadeOut(placeholders[0]),FadeIn(pepsin),run_time=.3)
        self.at("a heat loving bacterium's catalase")
        self.play(FadeOut(placeholders[1]),FadeIn(catalase),run_time=.3)
        self.at('far hotter than where many human enzymes',lead=.8)
        self.play(FadeOut(placeholders[2]),FadeIn(human),run_time=.3)
        self.finish()


class S14Idea(SpokenScene):
    def construct(self):
        c=Chamber();self.add(c.all)
        # Side-by-side plots drawn at final coordinates, with full-size labels.
        ep=Plot((-2.05,1.6,-1.2,2.8),(0,1),(.20,.95))
        tp=Plot((2.6,6.25,-1.2,2.8),(25,50),(0,115))
        self.add(ep.parts,tp.parts,
                 label('energy',-.25,3.3,28),label('activity (%)',4.4,3.3,28),
                 label('reaction progress',-.25,-1.75,26),label('temperature (°C)',4.4,-1.75,26),
                 label('computed · schematic',-.25,-2.4,26),label('computed · data',4.4,-2.4,26))
        def ecurve(peak,color):
            m=VMobject(stroke_color=color,stroke_width=4)
            return m.set_points_as_corners([ep.pt(t,float(energy(t,peak))) for t in np.linspace(0,1,200)])
        high=DashedVMobject(ecurve(.95,TEXT),num_dashes=35)
        low=ecurve(.70,GOLD)
        self.add(high,low,label('enzyme',-.25,-.52,26,GOLD))
        tempcurves=VGroup()
        for ys,color in [(ACT20,GOLD),(ACT60,RED)]:
            f=PchipInterpolator(TEMPS,ys)
            m=VMobject(stroke_color=color,stroke_width=4)
            m.set_points_as_corners([tp.pt(x,float(f(x))) for x in np.linspace(29,46,200)])
            tempcurves.add(m)
        self.add(tempcurves,label('20 min',4.45,.18,26,GOLD),label('60 min',4.45,-.4,26,RED))
        strip=label('lower hill, working sites,\nheat until unfolding',2.1,-3.22,30)
        self.add(strip)
        sub=substrate(-3.35);self.add(sub)
        self.at('An enzyme lowers the activation hill')
        self.play(Indicate(low,color=GOLD,scale_factor=1),run_time=.6)
        self.at('gripping its substrate in a folded pocket')
        self.play(sub.animate.move_to([-4.15,0,0]),Transform(c.body,protein(True)),run_time=.55)
        self.play(sub.animate.set_color(GREEN).move_to([-3.35,0,0]),Transform(c.body,protein()),run_time=.6)
        self.at('Heat speeds collisions')
        # Geometric pulse preserves each trace's assigned colour.
        self.play(tempcurves.animate.set_stroke(width=6),run_time=.3)
        self.play(tempcurves.animate.set_stroke(width=4),run_time=.3)
        self.at('until that folded shape gives way')
        crossfade_unfold(self,c)
        self.play(FadeOut(sub),run_time=.2)
        self.finish()


class S15End(EndCard):
    LINE='Enzymes lower barriers; heat helps only while active sites keep working.'
    def construct(self):
        h=hex_mascot(2.3).move_to([0,1.45,0])
        # Independent centered rows avoid Text's default left alignment.
        rows=VGroup(T('Enzymes lower barriers;',40,font=TITLE_FONT),
                    T('heat helps only while active sites keep working.',40,font=TITLE_FONT)).arrange(DOWN,buff=.2).move_to([0,-1.25,0])
        self.play(FadeIn(h),FadeIn(rows),run_time=.5)
        self.play(FadeIn(label(SITE_HOST,0,-2.75,26,TEAL)),run_time=.3)
        for _ in range(2):
            self.play(Rotate(h.arm,angle=-.55,about_point=h.arm.get_start()),rate_func=there_and_back,run_time=.45)
        self.finish()
