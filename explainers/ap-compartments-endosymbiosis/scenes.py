"""Rooms with Walls — chapter 1.

Cartoons are schematic. Assay heights come from the four teaching values;
sphere curve and scale factors are computed from SA/V=3/r. Plot uses the
same affine coordinate helper as ap-chi-square. No molecular structures.
"""
from bp_style import *

ORANGE = '#F29E4C'
PURPLE = '#B68CFF'
WHITE = '#FFFFFF'
ASSAY = (12, 96, 98, 95)
LESSON_NAME = 'Compartments and Where They Came From'


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def tag(s='schematic', x=0, y=-3.45):
    return label(s, x, y, 24)


def panel(s, x, y, size=32, color=TEXT):
    t = label(s, x, y, size, color)
    b = RoundedRectangle(width=t.width+.42, height=t.height+.34,
                         corner_radius=.12, stroke_color=color,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(b, t)


def band(w, h, color=WHITE):
    return VGroup(Ellipse(width=w, height=h, color=color, stroke_width=5),
                  Ellipse(width=w-.15, height=h-.15, color=color, stroke_width=2))


def enzyme(x=0, y=0, scale=1):
    # A notched cartoon block, not a molecular structure.
    return Polygon(*[np.array([a,b,0]) for a,b in
                     [(-.28,-.22),(.28,-.22),(.28,.22),(.12,.22),(0,.04),(-.12,.22),(-.28,.22)]],
                   color=RED, fill_color=RED, fill_opacity=.9, stroke_width=2).scale(scale).move_to([x,y,0])


def ribosome(x=0, y=0, scale=1, notched=False):
    dome = Sector(radius=.42, start_angle=0, angle=PI,
                  color=TEAL, fill_opacity=.9, stroke_width=2).shift(UP*.04)
    base = RoundedRectangle(width=.74, height=.22, corner_radius=.08,
                            color=TEAL, fill_opacity=.9).shift(DOWN*.15)
    g=VGroup(dome,base)
    if notched:
        notch=Polygon([-.12,.45,0],[.12,.45,0],[0,.18,0],
                      stroke_width=0,fill_color=BG,fill_opacity=1)
        g.add(notch)
    return g.scale(scale).move_to([x,y,0])


def folds(w=4.5, h=3.5, color=ORANGE):
    # Schematic folded membrane contour, not a quantitative plot.
    pts=[[-w/2,-h/2,0],[-w/2,h/2,0]]
    for i in range(4):
        x=-w/2+(i+.5)*w/4
        pts += [[x-w/28,h/2,0],[x-w/28,-h*.27,0],
                [x+w/28,-h*.27,0],[x+w/28,h/2,0]]
    pts += [[w/2,h/2,0],[w/2,-h/2,0],[-w/2,-h/2,0]]
    return VMobject(color=color,stroke_width=5).set_points_as_corners(pts)


def mitochondrion(x=-3.35,y=0,w=5.6,h=4.8):
    outer=band(w,h)
    iw,ih=w*.70,h*.60
    inner=folds(iw,ih)
    dots=VGroup(*[Dot([-iw/2+(i+.5)*iw/4-iw/28,b,0],radius=w*.018,color=ORANGE)
                   for i in range(4) for b in [-ih*.1,ih*.3]])
    return VGroup(outer,inner,dots).move_to([x,y,0])


class Cell:
    """Shared cutaway, same coordinates whenever carried between shots."""
    def __init__(self, x=-3.55,y=0, scale=1):
        self.fluid=Ellipse(width=5.3,height=5.2,stroke_width=0,fill_color=BLUE,fill_opacity=.12)
        self.wall=band(5.3,5.2)
        self.nucleus=VGroup(Ellipse(width=1.5,height=1.7,color=WHITE,stroke_width=4,
                                   fill_color=BLUE,fill_opacity=.22)).move_to([-.85,.65,0])
        self.er=VGroup(*[RoundedRectangle(width=1.55,height=.22,corner_radius=.1,
                                         color=WHITE,stroke_width=3).move_to([.85,1.4-i*.36,0])
                        for i in range(3)])
        self.lyso=VGroup()
        for a,b in [(-1.1,-1.15),(1.35,-.55)]:
            self.lyso.add(VGroup(Circle(radius=.48,color=WHITE,stroke_width=4,
                                       fill_color=RED,fill_opacity=.24),enzyme(scale=.55)).move_to([a,b,0]))
        self.mito=mitochondrion(.1,-1.65,1.55,.85)
        self.ribos=VGroup(*[ribosome(a,b,.4) for a,b in [(-1.7,.05),(1.7,.25),(-.2,-.4)]])
        self.all=VGroup(self.fluid,self.wall,self.nucleus,self.er,self.lyso,self.mito,self.ribos)
        self.all.scale(scale).move_to([x,y,0])


def lyso_world(cracked=False):
    fluid=Rectangle(width=5.55,height=5.4,stroke_width=0,fill_color=BLUE,fill_opacity=.12).move_to([-3.35,0,0])
    sac=Circle(radius=2.4,stroke_width=0,fill_color=RED,fill_opacity=.15).move_to([-3.35,0,0])
    wall=band(4.8,4.8).move_to(sac)
    if cracked:
        wall=VGroup(*[Arc(radius=r,start_angle=a,angle=PI*.82,color=WHITE,stroke_width=sw).move_arc_center_to(sac.get_center())
                      for r,sw in [(2.4,5),(2.32,2)] for a in [.12,PI+.12]])
    ens=VGroup(*[enzyme(a,b,1.25) for a,b in [(-4.2,.65),(-2.65,.5),(-3.5,-.75)]])
    return fluid,sac,wall,ens


def substrates():
    return VGroup(*[Square(side_length=.25,color=PURPLE,fill_opacity=1).move_to([x,y,0])
                    for x,y in [(-.45,1.5),(-.3,.4),(-.55,-.7)]])


def meter(question=True, high=False):
    border=Rectangle(width=.75,height=2.7,color=TEXT).move_to([1.0,.4,0])
    g=VGroup(border,label('activity',1,2.25,28))
    if question: g.add(label('?',1,.4,46))
    else:
        h=2.5 if high else .25
        g.add(Rectangle(width=.6,height=h,stroke_width=0,fill_color=RED,fill_opacity=1).move_to([1,-.9+h/2,0]))
    return g


def predict_frame():
    f,s,w,e=lyso_world(True)
    return VGroup(f,s,w,e,substrates(),meter(),
                  panel('Membranes break,\nenzyme intact.\nActivity?',4.15,.2,34),tag())


class Plot:
    """House-style axes with the reference film's data-to-scene transform."""
    def __init__(self,box,xr,yr,xticks=(),yticks=()):
        self.x0,self.x1,self.y0,self.y1=box
        self.xr,self.yr=xr,yr
        self.parts=VGroup(Line(self.pt(xr[0],yr[0]),self.pt(xr[1],yr[0]),color=TEXT),
                          Line(self.pt(xr[0],yr[0]),self.pt(xr[0],yr[1]),color=TEXT))
        for v,s in xticks:
            p=self.pt(v,yr[0]);self.parts.add(Line(p,p+DOWN*.1),T(s,24).next_to(p,DOWN,buff=.15))
        for v,s in yticks:
            p=self.pt(xr[0],v);self.parts.add(Line(p,p+LEFT*.1),T(s,24).next_to(p,LEFT,buff=.15))
    def pt(self,x,y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0),0.])


def bacteria(x=-3.5,y=0,w=5.5,h=4.8,details=True):
    outer=RoundedRectangle(width=w,height=h,corner_radius=h*.45,color=WHITE,stroke_width=5)
    inner=RoundedRectangle(width=w-.16,height=h-.16,corner_radius=h*.43,color=WHITE,stroke_width=2)
    g=VGroup(outer,inner)
    if details:
        dna=ParametricFunction(lambda t: np.array([1.15*np.cos(t),.65*np.sin(2*t),0]),t_range=[0,TAU],color=GOLD,stroke_width=5)
        rs=VGroup(*[ribosome(a,b,.5,True) for a,b in [(-1.4,1),(-.65,1.3),(1.3,-1.1)]])
        g.add(dna,rs)
    return g.move_to([x,y,0])


def pair_world():
    b=bacteria(-3.45,.1,5.35,4.7)
    c=Cell(3.35,.1,.91)
    # ATP-making dots just inside the bacterium's right-hand plasma membrane (rounded-corner geometry),
    # so the recap arc to the mitochondrion does not cross the bacterium's interior.
    R,cx=4.7*.45,-3.45+5.35/2-4.7*.45
    def wall_x(y):
        lo,hi=.1-(2.35-R),.1+(2.35-R)
        dy=lo-y if y<lo else (y-hi if y>hi else 0)
        return cx+np.sqrt(R*R-dy*dy)
    atp=VGroup(*[Dot([wall_x(y)-.24,y,0],radius=.1,color=ORANGE) for y in [-.9,-.45,0,.45,.9]])
    return b,c,atp


class S00Title(TitleCard):
    TITLE='Rooms with Walls'
    LESSON=LESSON_NAME
    def construct(self):
        c=Cell()
        title=label(self.TITLE,3.15,.5,42)
        lesson=label('Compartments and\nWhere They Came From',3.15,1.85,26)
        self.add(c.all,tag(x=-3.55))
        self.play(FadeIn(title),FadeIn(lesson),run_time=.55)
        self.wait(1.45)


class S01Question(SpokenScene):
    def construct(self):
        c=Cell();self.add(c.all,tag(x=-3.55))
        ph=label('cytosol\nnear pH 7.2',3.1,2,32,BLUE)
        acid=label('lysosome\npH 4.5 to 5.0',3.1,.4,32,RED)
        self.at('Inside a mammalian cell')
        self.play(Indicate(c.wall,scale_factor=1.015,color=WHITE),run_time=.65)
        self.at('acid')
        self.play(FadeIn(acid),Indicate(c.lyso,color=RED),run_time=.6)
        self.at('neutral cell fluid')
        self.play(FadeIn(ph),run_time=.5)
        # Digestion shown before the sentence that explains it.
        worn=Rectangle(width=.35,height=.2,color=TEXT,fill_opacity=.7).move_to(c.lyso[0])
        self.play(FadeIn(worn),run_time=.3)
        self.play(worn.animate.scale(.15),run_time=.7)
        self.remove(worn)
        self.at('Those enzymes can break down')
        self.play(Indicate(c.lyso[0],color=RED),run_time=.6)
        self.at('Why do they spare the cell')
        q=label('Why do digestive\nenzymes spare\nthe cell?',3.2,-1.9,34)
        self.play(FadeIn(q),run_time=.5)
        self.finish()


class S02Room(SpokenScene):
    def construct(self):
        c=Cell();self.add(c.all,tag(x=-3.55))
        self.at('A eukaryotic cell')
        self.play(Indicate(VGroup(c.nucleus[0],c.er,c.lyso,c.mito[0]),color=WHITE,scale_factor=1.02),run_time=1)
        floor=VGroup(*[Rectangle(width=1.7,height=1.6,color=WHITE,stroke_width=5).move_to([a,b,0])
                       for a,b in [(-4.5,1),(-2.6,1),(-4.5,-.8),(-2.6,-.8)]])
        self.at('building of walled rooms')
        self.play(Transform(c.all,floor),run_time=.7)
        self.play(Transform(c.all,Cell().all),run_time=.7)
        wall=VGroup(Rectangle(width=.28,height=4.65,fill_color=WHITE,fill_opacity=1,stroke_width=0).move_to([2.6,0,0]),
                    Rectangle(width=.28,height=4.65,fill_color=WHITE,fill_opacity=1,stroke_width=0).move_to([3.2,0,0]))
        self.at('Each wall')
        self.play(FadeIn(wall),run_time=.55)
        self.at('lipid bilayer')
        self.play(FadeIn(label('lipid bilayer\noily core',3,2.95,30)),run_time=.5)
        cargo=VGroup(Dot([1.2,.7,0],radius=.12,color=BLUE),chip('cargo',BLUE,28).move_to([.9,-1.3,0]))
        self.at('Ions and large')
        self.play(FadeIn(cargo),run_time=.3)
        self.play(cargo.animate.shift(RIGHT*.6),rate_func=there_and_back,run_time=1.1)
        self.at('cannot cross freely')
        self.play(Indicate(wall,color=WHITE,scale_factor=1.01),run_time=.55)
        self.at('transport gates')
        gate=Rectangle(width=1.25,height=.55,color=WHITE,fill_color=BG,fill_opacity=1).move_to([2.9,.7,0])
        self.play(FadeIn(gate),run_time=.3)
        self.play(cargo[0].animate.move_to([4.6,.7,0]),run_time=.65)
        self.at('membrane vesicles')
        ves=Circle(radius=.8,color=WHITE,stroke_width=5).move_to([1.6,-1.3,0])
        self.play(FadeIn(ves),cargo[1].animate.scale(.85).move_to([1.6,-1.3,0]),run_time=.3)
        self.play(VGroup(ves,cargo[1]).animate.shift(RIGHT*2.8),run_time=.65)
        self.finish()


class S03Locks(SpokenScene):
    def construct(self):
        c=Cell();self.add(c.all,tag(x=-3.55))
        self.at('That wall keeps competing reactions apart')
        self.play(FadeIn(label('competing reactions\nkept apart',3.25,1.8,32)),run_time=.5)
        protein=chip('protein',TEAL,28).move_to([3.1,-.3,0])
        self.at('building proteins')
        self.play(Indicate(c.ribos,color=TEAL),FadeIn(protein),run_time=.65)
        self.at('breaking worn parts down')
        self.play(Indicate(c.lyso,color=RED),run_time=.65)
        self.at('Two locks')
        old=Group(*self.mobjects);f,s,w,e=lyso_world()
        self.play(FadeOut(old),FadeIn(VGroup(f,s,w,e,tag())),run_time=.75)
        self.at('First')
        lock=VGroup(RoundedRectangle(width=.7,height=.55,corner_radius=.08,color=WHITE,fill_color=BG,fill_opacity=1),
                    Arc(radius=.23,start_angle=0,angle=PI,color=WHITE).shift(UP*.28)).move_to([-.95,1.5,0])
        self.play(Indicate(w,color=WHITE,scale_factor=1.02),FadeIn(lock),run_time=.6)
        self.play(FadeIn(label('lock 1\nmembrane wall',3.3,1.65,32)),run_time=.4)
        self.at('Second')
        acid=label('pH 4.5 to 5.0\nactive',2.0,-1.55,28,RED)
        neutral=label('pH 7.2\nslow',4.65,-1.55,28,BLUE)
        self.play(FadeIn(acid),FadeIn(label('lock 2\nacid needed',3.3,.1,32,RED)),run_time=.5)
        self.at('work best in acid')
        self.play(e.animate.scale(1.12),rate_func=there_and_back,run_time=.55)
        self.at('poorly in neutral fluid')
        self.play(FadeIn(neutral),run_time=.5)
        self.finish()


class S04DeduvePuzzle(SpokenScene):
    def construct(self):
        tube=VGroup(RoundedRectangle(width=2.1,height=5.1,corner_radius=1.0,stroke_width=0,fill_color=TEXT,fill_opacity=.07).move_to([-3.7,-.2,0]),Line([-4.8,2.4,0],[-4.8,-1.7,0],color=WHITE,stroke_width=5),
                    Arc(radius=1.1,start_angle=PI,angle=PI,color=WHITE,stroke_width=5).shift([-3.7,-1.7,0]),
                    Line([-2.6,-1.7,0],[-2.6,2.4,0],color=WHITE,stroke_width=5))
        particles=VGroup(*[Circle(radius=.22,color=WHITE,fill_color=RED,fill_opacity=.4).move_to([a,b,0])
                          for a,b in [(-4.2,.9),(-3.4,.3),(-3.8,-.5)]])
        hist=label('Berthet & de Duve\n1951',3.7,3.0,30)
        self.add(tube,particles,hist,tag())
        self.at('isolated fresh particles')
        self.play(Rotate(particles,.3),run_time=.5)
        self.play(*[p.animate.move_to([-4.2+i*.5,-2,0]) for i,p in enumerate(particles)],run_time=.8)
        f,s,w,e=lyso_world()
        self.at('An outside substrate')
        self.play(FadeOut(tube),FadeOut(particles),FadeIn(VGroup(f,s,w,e)),run_time=.65)
        sub=substrates();self.play(FadeIn(sub),run_time=.3)
        self.play(sub.animate.shift(LEFT*.8),rate_func=there_and_back,run_time=.8)
        self.at('very little reaction')
        low=meter(False);self.play(FadeIn(low),run_time=.5)
        self.at('Suppose freezing and thawing')
        frost=label('freeze → thaw',3.85,-.5,30)
        self.play(FadeIn(frost),run_time=.5)
        self.at('damaged the membranes')
        cracked=lyso_world(True)[2]
        self.play(ReplacementTransform(w,cracked),Transform(low,meter()),run_time=.6)
        self.at('but not the enzyme')
        self.play(Indicate(e,color=RED,scale_factor=1.03),run_time=.5)
        self.at('What happens to the activity')
        target=predict_frame()
        self.play(FadeOut(Group(*self.mobjects)),FadeIn(target),run_time=.5)
        self.finish()


class S05Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.add(predict_frame())
        clock=Circle(radius=.45,color=TEAL,stroke_width=6).move_to([4.15,-2.1,0]).rotate(PI/2)
        self.add(clock)
        self.play(Uncreate(clock),run_time=5,rate_func=linear)


class S06Latency(SpokenScene):
    def construct(self):
        frame=predict_frame();self.add(frame)
        self.at('Activity surges')
        self.play(FadeOut(frame[-2]),run_time=.2)
        sub=frame[4]
        self.play(*[a.animate.move_to(b.get_center()) for a,b in zip(sub,frame[3])],ReplacementTransform(frame[5],meter(False,True)),run_time=.85)
        self.at('The enzyme sat sealed')
        self.play(Indicate(frame[2],color=WHITE,scale_factor=1.02),run_time=.65)
        self.at('the substrate could not cross')
        self.play(Indicate(sub,color=PURPLE),run_time=.6)
        self.at('hidden activity latency')
        latency=label('latency\nhidden activity revealed',3.9,.4,30,RED)
        self.play(FadeIn(latency),run_time=.55)
        self.at('proposed the lysosome')
        self.play(FadeIn(label('lysosome proposed\n1955',3.9,-1.3,30)),run_time=.5)
        self.at('Detergent runs the same test today')
        self.play(FadeOut(Group(*self.mobjects)),run_time=.3)
        particle=VGroup(Circle(radius=.7,color=WHITE,stroke_width=5),enzyme()).move_to([-3,0,0])
        drops=VGroup(*[Dot([a,b,0],radius=.13,color=PURPLE) for a,b in [(-4.2,.5),(-4,.1),(-4.1,-.3)]])
        self.play(FadeIn(particle),FadeIn(drops),FadeIn(label('detergent',1,0,30,PURPLE)),run_time=.3)
        self.play(drops.animate.shift(RIGHT),particle[0].animate.set_opacity(0),run_time=.4)
        self.play(FadeOut(Group(*self.mobjects)),run_time=.2)
        # Four heights share one linear scale: height = 3.5 * activity/100.
        bars=VGroup();names=VGroup();nums=VGroup()
        xs=[-4.65,-1.55,1.55,4.65]
        captions=['intact\nparticles','particles\n+ detergent','purified\nenzyme','purified enzyme\n+ detergent']
        for i,(x,v) in enumerate(zip(xs,ASSAY)):
            h=3.5*v/100
            bars.add(Rectangle(width=1.2,height=h,color=RED if i<2 else TEXT,
                               fill_color=RED if i<2 else TEXT,fill_opacity=.8).move_to([x,-1.8+h/2,0]))
            nums.add(label(str(v),x,-1.8+h+.3,32,RED if i<2 else TEXT,True))
            names.add(label(captions[i],x,-2.55,28))
        self.play(GrowFromEdge(bars,DOWN),FadeIn(names),FadeIn(nums),FadeIn(tag('invented numbers',y=-3.65)),run_time=.8)
        self.at('purified enzyme control')
        self.play(FadeIn(label('purified-enzyme control',3.1,3.2,30)),run_time=.45)
        self.at('rule out direct activation')
        bracket=VGroup(Line([.95,2.35,0],[5.25,2.35,0],color=TEXT,stroke_width=3),
                       Line([.95,2.35,0],[.95,2.2,0],color=TEXT,stroke_width=3),
                       Line([5.25,2.35,0],[5.25,2.2,0],color=TEXT,stroke_width=3))
        self.play(Create(bracket),FadeIn(label('detergent does not activate enzyme',3.1,2.72,26)),run_time=.5)
        self.finish()


class S07Apoptosis(SpokenScene):
    def construct(self):
        c=Cell();self.add(c.all,tag())
        self.at('What if many lysosome walls')
        self.play(c.lyso.animate.set_stroke(RED),run_time=.6)
        leak=VGroup(*[enzyme(x,y,.65) for x,y in [(-4.5,-.4),(-3,-.2),(-2.2,.7),(-4,1.6),(-3.8,-1.9),(-1.9,-1.7)]])
        self.at('turn leaky at once')
        self.play(c.lyso.animate.set_opacity(.35),FadeIn(leak,scale=.4),run_time=.75)
        self.at('Hydrolytic enzymes flood')
        self.play(leak.animate.shift(UP*.2),run_time=.8)
        self.at('digest cell parts')
        self.play(c.er.animate.set_opacity(.2),c.nucleus.animate.set_opacity(.2),run_time=.7)
        self.at('Even working more slowly')
        self.play(leak.animate.scale(1.03),rate_func=there_and_back,run_time=.75)
        self.at('a massive leak kills the cell')
        self.play(c.all.animate.scale(.7),leak.animate.scale(.7).set_opacity(.3),run_time=.75)
        self.play(FadeIn(label('massive leak\ncell dies',-3.55,2.8,32,RED)),run_time=.4)
        other=Cell(3.45,0,.9)
        self.at('Cells also open lysosomes')
        self.play(FadeIn(other.all),run_time=.65)
        self.at('on purpose')
        self.play(other.lyso.animate.set_opacity(.2),other.all.animate.scale(.8),run_time=.7)
        fragments=VGroup(*[Circle(radius=.5,color=WHITE,fill_color=BLUE,fill_opacity=.13).move_to([a,b,0])
                          for a,b in [(2.3,.5),(3.5,1),(4.55,.25),(3.3,-.7)]])
        self.play(ReplacementTransform(other.all,fragments),run_time=.7)
        self.at('apoptosis')
        self.play(FadeIn(label('apoptosis\nprogrammed cell death',3.45,-2.2,30,RED)),run_time=.5)
        self.finish()


class S08Geometry(SpokenScene):
    def construct(self):
        cell=band(1.0,1.0).move_to([-3.75,0,0])
        rad=label('r = 1 µm',-3.75,2.7,30)
        self.add(cell,rad,tag('schematic scale',-3.75))
        p=Plot((.15,5.85,-1.5,2.35),(1,10),(0,3.2),[(1,'1'),(10,'10')],[(0,'0'),(3,'3.0')])
        titles=VGroup(label('SA:V (µm⁻¹)',2.9,3.0,28),label('radius (µm)',3,-2.2,28))
        curve=VMobject(color=WHITE,stroke_width=5).set_points_as_corners([p.pt(r,3/r) for r in np.linspace(1,10,240)])
        self.at('Internal membranes bring')
        self.play(FadeIn(p.parts),FadeIn(titles),run_time=.6)
        self.at('extra working surface')
        self.play(Create(curve),run_time=1.2)
        eq=label('computed: SA:V = 3 / r',2.9,-2.95,28)
        self.play(FadeIn(eq),FadeIn(label('0.30',5.4,-.65,28)),run_time=.4)
        self.at('As a sphere grows')
        dot=Dot(p.pt(1,3),radius=.1,color=BLUE);self.add(dot)
        self.play(Transform(cell,band(4.9,4.9).move_to([-3.75,0,0])),
                  Transform(rad,label('r = 10 µm',-3.75,2.9,30)),MoveAlongPath(dot,curve),run_time=2)
        self.at('volume climbs faster')
        factors=VGroup(label('surface area: ×100',2.9,1.65,28),label('volume: ×1,000',2.9,.85,28))
        # Kept in the clear area above the low-radius tail of the curve.
        self.play(FadeIn(factors),run_time=.55)
        self.at('Each patch of plasma membrane')
        ratio=label('SA:V: 1/10',2.9,.05,30,BLUE)
        self.play(FadeIn(ratio),run_time=.55)
        self.at('fold extra membrane inside')
        self.play(Create(folds(3.3,3.3,WHITE).move_to(cell)),run_time=.85)
        self.finish()


class S09Folding(SpokenScene):
    def construct(self):
        m=mitochondrion();self.add(m[0],tag(x=-3.35))
        self.at('A mitochondrion')
        self.play(FadeIn(label('mitochondrion',3.2,2.8,32,ORANGE)),run_time=.5)
        self.at('Inside its smooth outer membrane')
        self.play(Indicate(m[0],color=WHITE,scale_factor=1.01),run_time=.65)
        self.play(Create(m[1]),run_time=.8)
        self.at('inner membrane folds')
        self.play(Indicate(m[1],color=ORANGE,scale_factor=1.02),run_time=.6)
        self.at('deep creasty')
        cristae=label('cristae',3.2,1.7,34,ORANGE)
        self.play(FadeIn(cristae),run_time=.4)
        self.at('Those folds pack in complexes')
        self.play(FadeIn(m[2]),run_time=.65)
        self.at('build ATP')
        output=Rectangle(width=1.25,height=3.0,color=ORANGE,fill_opacity=.8).move_to([3.1,-.25,0])
        outlabel=label('max ATP output',3.1,-2.4,28,ORANGE)
        self.play(GrowFromEdge(output,DOWN),FadeIn(outlabel),run_time=.65)
        area=label('model: 5× outer area',3.1,-3.05,28,ORANGE)
        self.play(FadeIn(area),run_time=.4)
        self.at('Flatten those folds')
        ribbon=VGroup(*[Rectangle(width=.7,height=2.2,color=ORANGE,fill_color=ORANGE,fill_opacity=.12).move_to([-3.35+(i-2)*.85,0,0]) for i in range(5)])
        self.play(ReplacementTransform(m[1],ribbon),FadeOut(m[2]),FadeOut(cristae),run_time=.8)
        self.at('keeping the same density of complexes')
        model=label('model: constant complex density',-3.35,3.2,28)
        self.play(FadeIn(model),run_time=.45)
        self.at('maximum ATP output drops sharply')
        smooth=band(4.7,3.9,ORANGE).move_to([-3.35,0,0])
        self.play(ReplacementTransform(ribbon,smooth),output.animate.stretch_to_fit_height(.6).move_to([3.1,-1.45,0]),run_time=.8)
        self.play(Transform(area,label('model: 1× outer area',3.1,-3.05,28,ORANGE)),FadeIn(label('output: 1/5',3.1,.1,30,ORANGE)),run_time=.4)
        self.at('The endoplasmic reticulum')
        self.play(FadeOut(Group(*self.mobjects)),run_time=.25)
        er=VGroup(*[RoundedRectangle(width=4.6,height=.45,corner_radius=.2,color=WHITE,stroke_width=5).move_to([-3.3,1.6-i*.9,0]) for i in range(5)])
        self.play(FadeIn(er),FadeIn(label('endoplasmic reticulum',-3.3,2.9,28)),FadeIn(tag()),run_time=.6)
        self.at('chloroplast thylakoids')
        th=VGroup(*[RoundedRectangle(width=4,height=.38,corner_radius=.18,color=GREEN,stroke_width=5).move_to([3.1,1.5-i*.8,0]) for i in range(5)])
        self.play(FadeIn(th),FadeIn(label('chloroplast thylakoids',3.1,2.9,28,GREEN)),run_time=.65)
        self.finish()


class S10Ribosomes(SpokenScene):
    def construct(self):
        b,c,atp=pair_world();self.add(b,c.all,tag('schematic · not to scale'))
        self.at('What about prokaryotes')
        self.play(FadeIn(label('prokaryote',-3.45,2.85,28)),FadeIn(label('eukaryote',3.35,2.85,28)),run_time=.5)
        self.at('Every known form of life')
        self.play(Indicate(b[-1],color=TEAL),Indicate(c.ribos,color=TEAL),run_time=.8)
        self.at('the ribosome')
        self.play(FadeOut(Group(*self.mobjects)),run_time=.3)
        r=ribosome(0,0,6.7)
        self.play(FadeIn(r),run_time=.6)
        self.at('Built of ribosomal RNA and protein')
        info=label('rRNA + protein',0,3.0,32,TEAL)
        self.play(FadeIn(info),run_time=.55)
        self.at('it has no membrane')
        self.play(FadeIn(label('no membrane',0,-3.0,30)),run_time=.5)
        mrna=Line([-5,-.65,0],[5,-.65,0],color=TEXT,stroke_width=4)
        self.at('translates messenger RNA')
        self.play(Create(mrna),FadeIn(label('mRNA',-4.5,-.05,28)),run_time=.65)
        self.at('into proteins')
        prot=VGroup(*[RoundedRectangle(width=.4,height=.3,corner_radius=.06,color=TEAL,fill_opacity=.8).move_to([2.1+i*.55,1.35+i*.22,0]) for i in range(4)])
        self.play(FadeIn(prot),FadeIn(label('protein',4.85,2.55,28,TEAL)),run_time=.65)
        self.at('That universal machine reflects common ancestry')
        self.play(FadeOut(Group(*self.mobjects)),run_time=.3)
        bacterial=ribosome(-3.2,0,4.8,True);host=ribosome(3.2,0,4.8)
        self.play(FadeIn(bacterial),FadeIn(host),FadeIn(label('universal: common ancestry',0,3,32)),run_time=.7)
        self.at('though bacterial and eukaryotic ribosomes')
        self.play(FadeIn(label('bacterial',-3.2,-2.5,30,TEAL)),FadeIn(label('eukaryotic cytosolic',3.2,-2.5,30,TEAL)),FadeIn(tag()),run_time=.55)
        self.at('differ slightly in shape')
        self.play(Indicate(bacterial,color=TEAL,scale_factor=1.02),Indicate(host,color=TEAL,scale_factor=1.02),run_time=.65)
        self.finish()


class S11Prokaryotes(SpokenScene):
    def construct(self):
        b=bacteria(-2.8,0,7,5.1,True)
        self.add(b,tag())
        self.at('Typical prokaryotes lack')
        note=label('typical prokaryote\nno membrane-bound organelles',0,3.1,30)
        self.play(FadeIn(note),run_time=.6)
        self.at('some photosynthetic bacteria')
        inset=VGroup(Circle(radius=1.1,color=WHITE),*[Line([2.7,y,0],[4.4,y,0],color=GREEN,stroke_width=5) for y in [-.5,0,.5]])
        inset[0].move_to([3.55,0,0])
        self.play(FadeIn(inset),run_time=.65)
        self.at('such as cyanobacteria')
        self.play(FadeIn(label('some cyanobacteria',3.6,1.6,28,GREEN)),run_time=.5)
        self.at('internal photosynthetic membranes')
        self.play(FadeIn(label('internal\nphotosynthetic membranes',3.6,-1.7,28,GREEN)),run_time=.5)
        self.at('Still a bacterium')
        self.play(FadeOut(Group(*self.mobjects)),run_time=.3)
        b=bacteria(0,0,10.6,5.1,False);self.add(b,tag(x=-5.6))
        self.play(FadeIn(label('organised without internal lipid walls',0,3.15,30)),run_time=.5)
        dna=ParametricFunction(lambda t: np.array([1.5*np.cos(t)-1,.8*np.sin(2*t),0]),t_range=[0,TAU],color=GOLD,stroke_width=5)
        self.play(Create(dna),run_time=.75)
        self.at('DNA gathers in an open nucleoid')
        self.play(FadeIn(label('nucleoid: no membrane',-1,-1.6,28,GOLD)),run_time=.55)
        rs=VGroup(*[ribosome(x,y,.65,True) for x,y in [(-4,1),(-3.25,1.25),(-3.5,.45)]])
        self.play(FadeIn(rs),run_time=.6)
        self.at('Some bacteria cluster ribosomes apart')
        self.play(FadeIn(label('some: ribosome clusters',-2,1.9,26,TEAL)),run_time=.5)
        self.at('or build protein')
        shell=DashedVMobject(RegularPolygon(n=6,radius=.85,color=WHITE,stroke_width=4),num_dashes=18).move_to([2.9,.3,0])
        self.play(Create(shell),GrowArrow(Arrow([2.5,.3,0],[3.3,.3,0],buff=0,color=TEXT)),run_time=.65)
        self.play(FadeIn(label('some: protein shell',2.9,-1.0,28)),run_time=.4)
        self.at('Respiring bacteria')
        complexes=VGroup(*[Dot([x,-2.43,0],radius=.13,color=ORANGE) for x in [-2,-1,0,1,2]])
        self.play(FadeIn(complexes),run_time=.65)
        self.at('make ATP right on their plasma membrane')
        self.play(FadeIn(label('respiration on plasma membrane',0,-3.0,30,ORANGE)),run_time=.65)
        self.finish()


class S12Idea(SpokenScene):
    def construct(self):
        b,c,atp=pair_world();self.add(b,c.all,atp,tag('schematic · not to scale'))
        self.at('So here is the idea')
        self.play(Indicate(c.wall,color=WHITE,scale_factor=1.01),run_time=.6)
        self.at('A membrane makes a room')
        self.play(Indicate(c.lyso,color=RED,scale_factor=1.04),run_time=.65)
        self.at('keeping competing reactions apart')
        first=label('rooms separate reactions',0,3.1,34)
        self.play(FadeIn(first),run_time=.5)
        self.at('Folding packs more working surface')
        self.play(Indicate(c.mito[1],color=ORANGE,scale_factor=1.05),run_time=.6)
        second=label('folds add working surface',0,-2.8,34)
        self.play(FadeIn(second),run_time=.5)
        self.at('bacterial plasma membrane ATP making')
        self.play(Indicate(atp,color=ORANGE,scale_factor=1.1),run_time=.7)
        self.at('hints at where two eukaryotic rooms began')
        # From the bacterium's membrane ATP dots, below the lysosome, to the mitochondrion's lower edge.
        arc=DashedVMobject(ArcBetweenPoints(atp[0].get_center()+RIGHT*.12,c.mito.get_bottom()+DOWN*.04,angle=.5,
                                            color=ORANGE,stroke_width=3),num_dashes=24)
        self.play(Create(arc),FadeIn(label('?',.08,-.8,40,ORANGE)),run_time=.8)
        self.finish()


class S13End(EndCard):
    LINE='Membrane rooms separate reactions;\nfolded walls pack more working surface.'
