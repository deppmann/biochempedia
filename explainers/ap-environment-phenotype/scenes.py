"""Chapter 1 — One Genome, Many Bodies.

Shared colour map: CHAPTERS.md. House affine Plot, label and stamp helpers
adapted from ap-chi-square/scenes.py. Chemistry bars and grass response lines
are computed from the chapter data; the pH response is explicitly schematic
and interpolates the lesson's categorical pH bands, not a fitted experiment.
"""
from bp_style import *

PINK = "#E87CA4"
ORANGE = "#F29E4C"
BROWN = "#A87956"


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width+.4, height=t.height+.3,
                         corner_radius=.12, stroke_color=color,
                         fill_color=BG, fill_opacity=1, stroke_width=2).move_to(t)
    return VGroup(r, t)


class Plot:
    """Explicit data-to-scene coordinates; same layout in continuing scenes."""
    def __init__(self, box, xr, yr, xticks=(), yticks=()):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr
        self.parts = VGroup(Line(self.pt(xr[0], yr[0]), self.pt(xr[1], yr[0]), color=TEXT),
                            Line(self.pt(xr[0], yr[0]), self.pt(xr[0], yr[1]), color=TEXT))
        for v, s in xticks:
            p = self.pt(v, yr[0])
            self.parts.add(Line(p, p+DOWN*.1, color=TEXT), T(s, 28).next_to(p, DOWN, buff=.18))
        for v, s in yticks:
            p = self.pt(xr[0], v)
            self.parts.add(Line(p, p+LEFT*.1, color=TEXT), T(s, 28).next_to(p, LEFT, buff=.18))

    def pt(self, x, y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0), 0.])


def flower(color, r=.65):
    """A cluster of four-petal florets, a botanical cartoon, no chemistry."""
    g = VGroup()
    for x, y in [(-.45,.18), (0,.46), (.45,.18), (-.3,-.32), (.3,-.32), (0,0)]:
        petals = VGroup(*[Ellipse(width=.44, height=.29, color=color, stroke_width=1,
                                fill_color=color, fill_opacity=.95)
                          .rotate(a).shift([x+.13*np.cos(a), y+.13*np.sin(a), 0])
                          for a in [0, PI/2, PI, 3*PI/2]])
        petals.add(Dot([x,y,0], radius=.045, color=TEXT))
        g.add(petals)
    return g.set_width(2*r)


def leaf(x, y, angle, scale=1):
    return Ellipse(width=.85*scale, height=.34*scale, color=GREEN,
                   fill_color=GREEN, fill_opacity=.7, stroke_width=2).rotate(angle).move_to([x,y,0])


def sway(m):
    phase = [0.]
    def update(o, dt):
        phase[0] += dt
        o.rotate(.017*(np.sin(phase[0]*1.3)-np.sin((phase[0]-dt)*1.3)))
    m.add_updater(update)
    return m


def garden(colors=(BLUE,PINK), animate=True):
    soil = RoundedRectangle(width=3.5, height=1.12, corner_radius=.12,
                            color=BLUE, fill_color=BLUE, fill_opacity=.10).move_to([-4.65,-2.12,0])
    ground = Line([-6.4,-1.57,0],[-2.9,-1.57,0],color=GREEN,stroke_width=4)
    stems = VGroup(Line([-4.65,-1.6,0],[-4.65,.2,0],color=GREEN,stroke_width=8),
                    Line([-4.65,-.2,0],[-5.38,1.55,0],color=GREEN,stroke_width=6),
                    Line([-4.65,.1,0],[-3.92,2.05,0],color=GREEN,stroke_width=6))
    roots = VGroup(*[Line([-4.65,-1.58,0],[x,-2.5,0],color=TEXT,stroke_width=2) for x in [-5.4,-4.8,-4.25,-3.9]])
    leaves = VGroup(leaf(-5.2,-.65,-.5), leaf(-4.15,-.55,.55), leaf(-5.4,.3,-.3), leaf(-3.9,.65,.4), leaf(-4.4,1.1,.6))
    heads = VGroup(flower(colors[0],.8).move_to([-5.4,1.6,0]), flower(colors[1],.8).move_to([-3.9,2.15,0]))
    specks = VGroup(*[Dot([-6.1+(i%6)*.53,-1.85-(i//6)*.43,0],radius=.035,color=BLUE) for i in range(12)])
    if animate:
        for l in leaves: sway(l)
        for i,d in enumerate(specks):
            d.add_updater(lambda o,dt: o.shift(RIGHT*dt*.018) if o.get_x() < -3.2 else o.shift(LEFT*2.9))
    g = VGroup(soil,ground,roots,stems,leaves,heads,specks,label('schematic',-4.65,-3.22,28))
    g.heads, g.leaves = heads,leaves
    return g


def pot(x, color=TEXT, bloom=None, unknown=False, size=1):
    # Coordinates relative to a single reusable growing stem.
    soil = Ellipse(width=2.05,height=.33,color=color,fill_color=color,fill_opacity=.45).move_to([0,-1.5,0])
    body = Polygon([-1,-1.5,0],[1,-1.5,0],[.74,-2.55,0],[-.74,-2.55,0],
                   color=color,fill_color=color,fill_opacity=.12,stroke_width=3)
    stem = Line([0,-1.5,0],[0,.65,0],color=GREEN,stroke_width=7)
    leaves = VGroup(leaf(-.35,-.6,.45),leaf(.35,-.1,-.4))
    roots=VGroup(Line([0,-1.5,0],[-.5,-2.25,0],color=TEXT),Line([0,-1.5,0],[.45,-2.3,0],color=TEXT))
    head = flower(bloom,.78).move_to([0,1.25,0]) if bloom else VGroup()
    if unknown:
        head = VGroup(DashedVMobject(Circle(radius=.76,color=TEXT),num_dashes=18).move_to([0,1.25,0]),label('?',0,1.25,44))
    g=VGroup(body,soil,roots,stem,leaves,head).scale(size).shift(RIGHT*x)
    g.head, g.soil, g.body = head,soil,body
    return g


def clone_frame(bloom=False):
    a=pot(-.05,BLUE if bloom else TEXT,BLUE if bloom else None)
    b=pot(4.25,ORANGE if bloom else TEXT,PINK if bloom else None)
    bracket=VGroup(Line([-.05,2.45,0],[4.25,2.45,0],color=TEXT),
                   Line([-.05,2.2,0],[-.05,2.45,0],color=TEXT),
                   Line([4.25,2.2,0],[4.25,2.45,0],color=TEXT))
    badge=label('identical clones: same alleles',2.1,3.06,30)
    tags=VGroup(label('acidic soil\npH 5.2',-.05,-3.08,28,BLUE), label('less acidic\npH 6.4',4.25,-3.08,28,ORANGE))
    return a,b,bracket,badge,tags


def response_y(ph):
    # Schematic interpolation of blue / intermediate / pink pH categories.
    return np.interp(ph,[5.0,5.5,5.6,5.9,6.0,6.5],[0,0,.25,.75,1,1])


def response_frame(flat=False):
    p=Plot((-.65,5.8,-1.95,1.95),(5,6.5),(0,1.12),xticks=[(5,'5.0'),(5.5,'5.5'),(6,'6.0'),(6.5,'6.5')])
    labels=VGroup(label('soil pH',2.6,-2.95,30),label('flower colour',2.6,2.8,30),
                  label('pink',-1.55,p.pt(5,1)[1],28,PINK),label('blue',-1.55,-1.95,28,BLUE),
                  label('schematic: lesson pH ranges',2.6,3.4,28))
    curve=VMobject(color=TEAL,stroke_width=6).set_points_as_corners([p.pt(x,response_y(x)) for x in np.linspace(5,6.5,151)])
    f=Line(p.pt(5,1),p.pt(6.5,1),color=GOLD,stroke_width=5)
    return p,labels,curve,f


def grass_patch():
    g=VGroup(Line([-6.3,-1.6,0],[-3,-1.6,0],color=GREEN,stroke_width=4))
    for i in range(13):
        x=-6.1+i*.235
        h=1.7+.6*np.sin(i*1.7)**2
        g.add(Line([x,-1.6,0],[x-.25,-1.6+h,0],color=GREEN,stroke_width=4),
              Line([x,-1.6,0],[x+.3,-1.6+h*.75,0],color=GREEN,stroke_width=4))
    g.add(label('grass clones',-4.65,2.3,30),label('schematic',-4.65,-3.22,28))
    return g


def seed_frame(animated=True):
    g=garden((BLUE,BLUE),animate=animated)
    g[-1].move_to([-4.65,-3.5,0])
    ph=label('parent: pH 5.0',-4.65,-2.99,28,BLUE)
    kid=pot(3.3,ORANGE,unknown=True).shift(UP*.65)
    allele=stamp('colour-changing alleles',2.4,3.05,WHITE,28)
    soil=label('less acidic soil: pH 6.9',2.4,-2.2,28,ORANGE)
    q=label('Predict: blue parent, pH 6.9 soil.\nOffspring colour?',1.8,-.08,30)
    # Bottom question card has a reserved lane below the offspring's soil label.
    q.move_to([1.75,-.08,0])
    card=BackgroundRectangle(q,color=BG,fill_opacity=1,buff=.22)
    question=VGroup(card,q).move_to([1.85,-3.12,0])
    return g,ph,kid,allele,soil,question


class S00Title(TitleCard):
    TITLE='One Genome, Many Bodies'
    LESSON='Same Genes, Different Bodies: Environment and Phenotype'
    def construct(self):
        g=garden()
        title=label('One Genome,\nMany Bodies',1.8,.8,50,TEXT)
        lesson=label('Same Genes, Different Bodies:\nEnvironment and Phenotype',1.8,2.65,28)
        rule=Line([-1,-.8,0],[4.6,-.8,0],color=GOLD,stroke_width=4)
        self.add(g,title,lesson,rule)
        self.wait(2)


class S01Question(SpokenScene):
    def construct(self):
        g=garden(); self.add(g)
        self.at('One hydrangea bush')
        self.play(FadeIn(label('one hydrangea bush',2.1,2.7,36)),run_time=.6)
        self.at('identical genes')
        dna=stamp('same DNA',-4.65,3.3,WHITE,28)
        self.play(FadeIn(dna),run_time=.5)
        self.at('one head blooms blue')
        big_blue=flower(BLUE,.7).move_to([.6,-1.9,0])
        self.play(Indicate(g.heads[0],color=BLUE,scale_factor=1.08),TransformFromCopy(g.heads[0],big_blue),
                  FadeIn(label('blue',.6,-3.0,28,BLUE)),run_time=.6)
        self.at('another blooms pink')
        big_pink=flower(PINK,.7).move_to([3.6,-1.9,0])
        self.play(Indicate(g.heads[1],color=PINK,scale_factor=1.08),TransformFromCopy(g.heads[1],big_pink),
                  FadeIn(label('pink',3.6,-3.0,28,PINK)),run_time=.6)
        self.at('How can one genome')
        self.play(FadeIn(label('Same genes.\nWhy two colours?',2.1,.5,44)),run_time=.6)
        self.finish()


class S02Cuttings(SpokenScene):
    def construct(self):
        g=garden();self.add(g)
        a,b,bracket,badge,tags=clone_frame()
        self.at('Take two stem cuttings')
        for target in [a,b]:
            cutting=VGroup(Line(ORIGIN,UP*.7,color=GREEN,stroke_width=5),leaf(.25,.3,.3)).move_to(g.heads[0])
            self.add(cutting)
            self.play(ReplacementTransform(cutting,target),run_time=.8)
        self.at('Because they are clones')
        self.play(Create(bracket),run_time=.5)
        self.play(FadeIn(badge),run_time=.5)
        self.at('Plant one in acidic soil')
        self.play(a.soil.animate.set_color(BLUE),a.body.animate.set_color(BLUE),FadeIn(tags[0]),run_time=.6)
        self.at('the other in less acidic soil')
        self.play(b.soil.animate.set_color(ORANGE),b.body.animate.set_color(ORANGE),FadeIn(tags[1]),run_time=.6)
        self.finish()


class S03Chemistry(SpokenScene):
    def construct(self):
        g=garden();a,b,bracket,badge,tags=clone_frame()
        a.soil.set_color(BLUE);a.body.set_color(BLUE);b.soil.set_color(ORANGE);b.body.set_color(ORANGE)
        self.add(g,a,b,bracket,badge,tags)
        self.at('The cutting in acidic soil')
        blue=flower(BLUE,.78).move_to([-.05,1.25,0])
        self.play(GrowFromCenter(blue),run_time=.75)
        self.at('The other blooms pink')
        pink=flower(PINK,.78).move_to([4.25,1.25,0])
        self.play(GrowFromCenter(pink),run_time=.75)
        self.at('Acidic soil frees aluminum')
        specks=VGroup(*[Dot([-.45+i*.16,-1.65,0],radius=.065,color=BLUE) for i in range(6)])
        al=label('aluminium',2.1,-.7,30,BLUE)
        self.play(FadeIn(specks),FadeIn(al),run_time=.5)
        self.play(specks.animate.shift(UP*1.45),run_time=1.6)
        self.at('Inside the flower')
        self.play(specks.animate.move_to(blue),run_time=1.1)
        self.at('aluminum binds the pigment')
        self.play(Indicate(blue,color=BLUE,scale_factor=1.12),FadeOut(specks),run_time=.8)
        self.at('In blue and red sepals')
        old=VGroup(g,a,b,blue,pink,bracket,badge,tags,al)
        mini=VGroup(pot(-5.5,BLUE,BLUE,size=.62),pot(-3.6,ORANGE,PINK,size=.62))
        self.play(FadeOut(old),FadeIn(mini),run_time=.7)
        title=label('blue vs red sepals',2.1,3.1,34)
        tag=label('computed: two cultivars',2.1,-3.15,28)
        self.play(FadeIn(title),FadeIn(tag),FadeIn(label('schematic',-4.6,-3.15,28)),run_time=.4)
        charts=VGroup()
        for x,name,vals,texts,maximum in [(0,'anthocyanin\npigment',(.48,.50),('0.48','0.50'),.55),(4.25,'aluminium',(.12,.0061),('0.12','0.0061'),.13)]:
            baseline=-1.85; h=3.35
            base=Line([x-1.55,baseline,0],[x+1.55,baseline,0],color=TEXT)
            bars=VGroup();nums=VGroup()
            for dx,v,txt,c in [(-.65,vals[0],texts[0],BLUE),(.65,vals[1],texts[1],PINK)]:
                bh=h*v/maximum
                bars.add(Rectangle(width=.8,height=bh,color=c,fill_color=c,fill_opacity=.8).move_to([x+dx,baseline+bh/2,0]))
                nums.add(label(txt,x+dx,baseline+bh+.28,28,c))
            names=VGroup(label(name,x,2.25,28),label('mg/g',x,-2.35,28))
            charts.add(VGroup(base,bars,nums,names))
        self.play(*[Create(c[0]) for c in charts],*[GrowFromEdge(c[1],DOWN) for c in charts],*[FadeIn(c[3]) for c in charts],run_time=.75)
        self.at('the amount of pigment was nearly equal')
        self.play(*[FadeIn(c[2]) for c in charts],run_time=.5)
        self.finish()


class S04GuidingIdea(SpokenScene):
    def construct(self):
        g=garden();self.add(g)
        dna=stamp('genotype: unchanged DNA sequence',2.05,2.8,WHITE,30)
        bracket=VGroup(Line([-1.5,1.45,0],[5.6,1.45,0],color=TEAL,stroke_width=4),Line([-1.5,1.1,0],[-1.5,1.45,0],color=TEAL),Line([5.6,1.1,0],[5.6,1.45,0],color=TEAL))
        self.at('Here is the central idea')
        self.play(FadeIn(dna),run_time=.6)
        self.at('A genotype sets a range')
        self.play(Create(bracket),run_time=.7)
        range_label=label('range of possible phenotypes',2.05,1.95,30,TEAL)
        self.play(FadeIn(range_label),run_time=.5)
        outcomes=VGroup(flower(BLUE,.64).move_to([.3,-2.05,0]),flower(PINK,.64).move_to([4.15,-2.05,0]))
        self.play(FadeIn(outcomes),run_time=.6)
        self.at('The environment shifts how genes are expressed')
        usual=stamp('gene expression\n(usual)',.1,.15,TEAL,28)
        self.play(FadeIn(usual),run_time=.6)
        self.at('or alters local chemistry')
        chemistry=stamp('local chemistry\n(hydrangea)',4.05,.15,TEAL,28)
        self.play(FadeIn(chemistry),run_time=.6)
        self.at('and picks which phenotype appears')
        slider=Dot([.3,-2.95,0],radius=.12,color=BLUE)
        rail=Line([.3,-2.95,0],[4.15,-2.95,0],color=TEXT)
        self.play(Create(rail),FadeIn(slider),FadeIn(label('environment',2.2,-1.05,28)),run_time=.3)
        self.play(slider.animate.move_to([4.15,-2.95,0]).set_color(ORANGE),run_time=1)
        self.at('the underlying DNA sequence stays completely unchanged')
        self.play(Indicate(dna,color=WHITE,scale_factor=1.035),run_time=.8)
        self.finish()


class S05ResponseLine(SpokenScene):
    def construct(self):
        g=garden((BLUE,BLUE));p,labels,curve,flat=response_frame()
        self.add(g,p.parts,labels)
        self.at('Plot soil pH along the bottom')
        self.play(Indicate(labels[0],color=TEXT,scale_factor=1.04),run_time=.6)
        self.at('flower color up the side')
        self.play(Indicate(labels[2],color=PINK,scale_factor=1.04),Indicate(labels[3],color=BLUE,scale_factor=1.04),run_time=.6)
        self.at('One color changing cultivar')
        dot=Dot(p.pt(5,response_y(5)),radius=.12,color=TEAL)
        self.add(dot)
        self.play(Create(curve),MoveAlongPath(dot,curve),*[h.animate.set_color(PINK) for h in g.heads],run_time=3.6,rate_func=linear)
        self.at('That line shows')
        self.play(FadeIn(stamp('response line',4.0,-1.15,TEAL,34)),run_time=.5)
        self.finish()


class S06Plasticity(SpokenScene):
    def construct(self):
        g=garden((PINK,PINK));p,labels,curve,flat=response_frame();self.add(g,p.parts,labels,curve)
        self.at('Biologists call this ability')
        title=stamp('phenotypic plasticity',2.55,2.68,TEAL,30)
        self.play(Indicate(curve,color=TEAL,scale_factor=1.02),run_time=.6)
        self.at('phenotypic plasticity')
        self.play(FadeOut(labels[1]),run_time=.2)
        self.play(FadeIn(title),run_time=.4)
        self.at('Other hydrangea cultivars')
        cultivar=flower(PINK,.55).move_to([.55,.6,0])
        self.play(FadeIn(cultivar),run_time=.3)
        self.at('stay pink in every soil')
        self.play(Create(flat),run_time=1.1)
        self.at('On the graph')
        self.play(FadeOut(cultivar),FadeIn(stamp('non-responsive cultivar',4.35,-1.5,GOLD,28)),run_time=.6)
        self.at('A flat line means zero plasticity')
        self.play(FadeIn(label('slope = sensitivity',2.6,-3.45,28)),run_time=.6)
        self.finish()


class S07Crossing(SpokenScene):
    def construct(self):
        g=grass_patch();self.add(g)
        p=Plot((-.65,5.65,-1.95,2),(0,1),(0,40),xticks=[(0,'low'),(1,'high')],yticks=[(0,'0'),(20,'20'),(40,'40')])
        for part in p.parts:
            if isinstance(part,Text) and part.text in ('low','high'):
                part.shift(DOWN*.12)
        labels=VGroup(label('soil nutrients',2.5,-2.95,30),label('mean shoot height (cm)',2.5,2.65,30),label('computed, invented numbers',2.5,3.35,28))
        self.add(p.parts,labels)
        a=Line(p.pt(0,12),p.pt(1,36),color=TEAL,stroke_width=6)
        b=Line(p.pt(0,22),p.pt(1,26),color=GOLD,stroke_width=6)
        self.at('Different genotypes can even have crossing response lines')
        self.play(Create(a),run_time=1.15);self.play(Create(b),run_time=1.15)
        self.at('In this invented example')
        self.play(FadeIn(label('A',5.99,p.pt(1,36)[1],30,TEAL)),FadeIn(label('B',5.99,p.pt(1,26)[1],30,GOLD)),run_time=.5)
        self.at('clones of two grass genotypes')
        numbers=VGroup(label('12',-.18,p.pt(0,12)[1]-.3,28,TEAL),label('22',-.18,p.pt(0,22)[1]+.3,28,GOLD),label('36',5.1,p.pt(1,36)[1]+.3,28,TEAL),label('26',5.1,p.pt(1,26)[1]-.3,28,GOLD))
        self.play(FadeIn(numbers),run_time=.5)
        self.at('One grows taller in poor soil')
        self.play(Indicate(Dot(p.pt(0,22),color=GOLD,radius=.12),color=GOLD),run_time=.6)
        self.at('the other in rich soil')
        self.play(Indicate(Dot(p.pt(1,36),color=TEAL,radius=.12),color=TEAL),run_time=.6)
        self.at('Neither genotype wins')
        # Solve 12+24x = 22+4x, exactly, from the teaching data.
        cross=Dot(p.pt((22-12)/(24-4),24),radius=.13,color=WHITE)
        self.play(FadeIn(cross),FadeIn(label('crossing lines reverse rank',2.5,-3.48,28)),run_time=.6)
        self.finish()


class S08Misconception(SpokenScene):
    def construct(self):
        g=garden();self.add(g)
        left=VGroup(label('different soils',.0,2.8,30),label('pH 5.2 / 6.4',0,2.1,28),flower(BLUE,.55).move_to([-.85,.65,0]),flower(PINK,.55).move_to([.85,.65,0]),label('=',0,-.2,40,WHITE),label('same genes',0,-1.1,30,WHITE))
        right=VGroup(label('matched soil',4.25,2.8,30),label('both pH 5.2',4.25,2.1,28),flower(BLUE,.55).move_to([3.4,.65,0]),flower(PINK,.55).move_to([5.1,.65,0]),label('≠',4.25,-.2,40,WHITE),label('different genes',4.25,-1.1,30,WHITE))
        self.add(left)
        self.at('visible differences alone never prove different genes')
        self.play(Indicate(left[2],color=BLUE,scale_factor=1.06),Indicate(left[3],color=PINK,scale_factor=1.06),run_time=.7)
        self.at('Identical clones')
        self.play(Indicate(left[5],color=WHITE,scale_factor=1.04),run_time=.7)
        self.at('Differences point to genes only when environments are held equal')
        self.play(FadeIn(right),run_time=.7)
        self.play(FadeIn(label('match environments to test genes',2.1,-2.55,30)),run_time=.5)
        self.finish()


def human(h=1.25):
    return VGroup(Circle(radius=.15,color=TEXT,fill_opacity=1).shift(UP*h/2),
                  Line([0,h/2-.25,0],[0,-h/2+.3,0],color=TEXT,stroke_width=7),
                  Line([-.3,.05,0],[.3,.05,0],color=TEXT,stroke_width=5),
                  Line([0,-h/2+.3,0],[-.2,-h/2,0],color=TEXT,stroke_width=5),Line([0,-h/2+.3,0],[.2,-h/2,0],color=TEXT,stroke_width=5))


def hare(color=WHITE):
    return VGroup(Ellipse(width=1.4,height=.8,color=color,fill_opacity=.8),
                  Ellipse(width=.65,height=.65,color=color,fill_opacity=.8).shift(RIGHT*.6+UP*.25),
                  Ellipse(width=.2,height=.85,color=color,fill_opacity=.8).rotate(-.2).shift(RIGHT*.5+UP*.85),
                  Ellipse(width=.2,height=.85,color=color,fill_opacity=.8).rotate(-.1).shift(RIGHT*.8+UP*.85),
                  Dot([.82,.32,0],radius=.045,color=BG))


class S09Montage(SpokenScene):
    def construct(self):
        g=garden();self.add(g)
        banner=label('same genotype + different environment\n→ altered expression (usual)',2,2.95,28)
        self.add(banner)
        # Four large schematic panels are revealed sequentially.
        boxes=VGroup(*[RoundedRectangle(width=3.85,height=2.25,corner_radius=.12,color=TEAL,stroke_opacity=.35).move_to([x,y,0]) for x,y in [(0,1),(4.25,1),(0,-1.65),(4.25,-1.65)]])
        self.at('usually by shifting gene expression')
        self.play(Create(boxes),run_time=.6)
        self.at('Better nutrition shifts human height')
        people=VGroup(human(1).move_to([-.65,.85,0]),human(1.35).move_to([.65,.85,0]))
        rangebar=Line([-1.25,.18,0],[1.25,.18,0],color=TEAL,stroke_width=5)
        self.play(FadeIn(people),Create(rangebar),FadeIn(label('nutrition → height',0,1.85,28)),run_time=.6)
        self.at('More UV light')
        skin=RoundedRectangle(width=2.6,height=.8,corner_radius=.16,color=ORANGE,fill_opacity=.15).move_to([4.25,.75,0])
        rays=VGroup(*[Arrow([x,1.55,0],[x,1.2,0],color=ORANGE,buff=0,max_tip_length_to_length_ratio=.3) for x in [3.45,4.25,5.05]])
        self.play(FadeIn(skin),FadeIn(rays),FadeIn(label('UV light → melanin',4.25,1.85,28)),run_time=.5)
        self.at('protective melanin in skin')
        dots=VGroup(*[Dot([3.3+(i%7)*.3,.55+(i//7)*.33,0],radius=.07,color=BROWN) for i in range(14)])
        self.play(FadeIn(dots),run_time=.6)
        self.at('Nearby partners trigger yeast')
        cells=VGroup(Ellipse(width=.85,height=1.1,color=TEXT,fill_opacity=.12).move_to([-.85,-1.85,0]),Ellipse(width=.85,height=1.1,color=TEXT,fill_opacity=.12).move_to([.85,-1.85,0]))
        signal=VGroup(Arrow([-.35,-1.65,0],[.35,-1.65,0],color=TEAL,buff=.02),Arrow([.35,-2.05,0],[-.35,-2.05,0],color=TEAL,buff=.02))
        self.play(FadeIn(cells),FadeIn(signal),FadeIn(label('yeast pheromones',0,-.92,28)),run_time=.6)
        self.at('Seasonal cues flip')
        rabbit=hare().scale(.7).move_to([4.25,-1.8,0])
        snow=Line([2.9,-2.5,0],[5.6,-2.5,0],color=BLUE,stroke_width=8)
        self.play(FadeIn(rabbit),Create(snow),FadeIn(label('season → hare coat',4.25,-.92,28)),run_time=.5)
        self.at('white and brown')
        self.play(rabbit.animate.set_color(BROWN),snow.animate.set_color(BROWN),run_time=.6)
        self.finish()


class S10SeedQuestion(SpokenScene):
    def construct(self):
        g,ph,kid,allele,soil,q=seed_frame();self.add(g,ph)
        self.at('Now return to the blue hydrangea')
        self.play(Indicate(g.heads,color=BLUE,scale_factor=1.04),run_time=.6)
        self.at('Assume its seeds inherit')
        seed=Ellipse(width=.22,height=.35,color=WHITE,fill_opacity=1).move_to(g.heads[1])
        self.play(FadeIn(seed),FadeIn(allele),run_time=.5)
        self.play(seed.animate.move_to([3.3,.3,0]),run_time=1.2)
        self.at('Plant one seed in less acidic soil')
        self.play(seed.animate.move_to([3.3,-.85,0]),FadeIn(kid[:3]),FadeIn(soil),run_time=.7)
        self.play(FadeOut(seed),GrowFromEdge(kid[3],DOWN),FadeIn(kid[4]),run_time=.65)
        self.at('What color will the offspring bloom')
        self.play(FadeIn(kid.head),FadeIn(q),run_time=.6)
        self.finish()


class S11Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.add(*seed_frame())
        clock=Circle(radius=.45,color=TEAL,stroke_width=6).move_to([6.0,3.0,0]).rotate(PI/2)
        clock.layout_ok=True
        self.add(clock)
        self.play(Uncreate(clock),run_time=5,rate_func=linear)


class S12SeedReveal(SpokenScene):
    def construct(self):
        g,ph,kid,allele,soil,q=seed_frame();self.add(g,ph,kid,allele,soil,q)
        self.at('Pink')
        pink=flower(PINK,.78).move_to(kid.head)
        self.play(FadeOut(q),FadeOut(kid.head),run_time=.2)
        self.play(GrowFromCenter(pink),run_time=.4)
        self.play(FadeIn(label('pink at pH 6.9',.3,2.2,34,PINK)),run_time=.5)
        self.at('Soil chemistry changed')
        self.play(Indicate(g.heads,color=BLUE,scale_factor=1.06),run_time=.6)
        self.at('not the DNA inside its gametes')
        dna=stamp('unchanged DNA',-4.65,3.3,WHITE,28)
        self.play(FadeIn(dna),run_time=.5)
        self.at('Offspring inherit the genotype')
        arrow=Arrow([-2.75,-.5,0],[2.7,-.5,0],color=WHITE,buff=.15,stroke_width=5)
        gametes=label('gametes → seed',.2,.02,28,WHITE)
        self.play(GrowArrow(arrow),FadeIn(gametes),run_time=.6)
        self.at('and its capacity to respond')
        capacity=label('inherits capacity, not result',-.3,-1.25,28,WHITE)
        self.play(FadeIn(capacity),run_time=.5)
        self.at("never the parent's final color")
        wrong=DashedLine([-3.0,1.45,0],[2.4,1.45,0],color=BLUE,stroke_width=3)
        cross=Cross(stroke_color=RED,stroke_width=5).scale(.22).move_to([.05,1.45,0])
        not_passed=label('parent colour not inherited',.05,.98,28)
        self.play(Create(wrong),Create(cross),FadeIn(not_passed),run_time=.5)
        self.at('In less acidic soil')
        self.play(FadeOut(wrong),FadeOut(cross),FadeOut(not_passed),run_time=.5)
        self.at('those same color changing alleles build pink flowers')
        self.play(Indicate(allele,color=WHITE,scale_factor=1.035),Indicate(pink,color=PINK,scale_factor=1.07),run_time=.7)
        self.finish()


class S13Idea(SpokenScene):
    def construct(self):
        g=garden();p,labels,curve,flat=response_frame();self.add(g,p.parts,labels,curve)
        self.at('Keep one picture in mind')
        self.play(Indicate(curve,color=TEAL,scale_factor=1.02),run_time=.7)
        self.at('A genotype is a line of possibilities')
        badge=stamp('genotype',.65,.9,WHITE,30)
        pointer=Arrow([1.55,.75,0],p.pt(5.8,response_y(5.8)),color=WHITE,buff=.12,stroke_width=4)
        self.play(FadeIn(badge),GrowArrow(pointer),run_time=.5)
        self.at('Environments pick where an organism lands')
        dot=Dot(p.pt(5.25,response_y(5.25)),radius=.14,color=BLUE)
        self.play(FadeIn(dot),run_time=.3)
        path=VMobject().set_points_as_corners([p.pt(x,response_y(x)) for x in np.linspace(5.25,6.25,101)])
        self.play(UpdateFromAlphaFunc(dot, lambda m,a: m.move_to(path.point_from_proportion(a)).set_color(interpolate_color(ManimColor(BLUE),ManimColor(PINK),a))),run_time=1.5)
        self.at('while offspring inherit the capacity to respond')
        seed=Ellipse(width=1.55,height=1.0,color=WHITE,fill_opacity=.12).move_to([4.3,-.55,0])
        miniature=curve.copy().set_stroke(width=4).scale(.19).move_to(seed)
        seed_tag=label('seed inherits the line',4.3,-1.45,28)
        self.play(FadeIn(seed),FadeIn(miniature),FadeIn(seed_tag),run_time=.7)
        self.play(FadeOut(labels[1]),FadeOut(labels[4]),FadeOut(badge),FadeOut(pointer),run_time=.2)
        self.play(FadeIn(label('genotype = the line\nenvironment picks the point',2.5,2.95,30)),run_time=.3)
        self.finish()


class S14End(EndCard):
    LINE='A genotype sets the range; the environment picks the point.'
