"""Speciation chapter 2: the carried landscape, then evidence and tempo.

Palette, label/stamp, affine Plot, white stream and sieve gates retain chapter
1 and the chi-square film's house code. All landscapes and organisms are
schematic. Tempo geometry is piecewise linear interpolation of the simulated
snail table in CHAPTERS.md, including its two short, nonzero-duration bursts.
"""
from bp_style import *

ORANGE = "#F29E4C"
PURPLE = "#B58BDB"
FLOW = WHITE
LESSON = "Speciation: Barriers, Tempo and Patterns"
TIMES = np.array([0., 2., 4., 4.05, 6., 8., 8.05, 10.])
GRADUAL = np.array([10., 10.8, 11.6, 11.6, 12.4, 13.2, 13.2, 14.])
PUNCTUATED = np.array([10., 10., 10., 12., 12., 12., 14., 14.])


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width+.45, height=t.height+.34,
                         corner_radius=.12, stroke_color=color, stroke_width=2,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


class Plot:
    """Reference film's affine data-to-screen plotting helper."""
    def __init__(self, box, xr, yr):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr
        self.parts = VGroup(Line(self.pt(xr[0], yr[0]), self.pt(xr[1], yr[0]), color=GREY, stroke_width=2),
                            Line(self.pt(xr[0], yr[0]), self.pt(xr[0], yr[1]), color=GREY, stroke_width=2))

    def pt(self, x, y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0), 0.])


def stream(cuts=(-2.1, 2.1), counts=(18,), y=0., moving=True, spread=.17):
    """White schematic gene flow, reused from chapter 1; not sample counts."""
    dots = VGroup()
    for lo, hi, n in zip(cuts[:-1], cuts[1:], counts):
        for j in range(n):
            frac = (j+.5)/n
            dy = ((j % 3)-1)*spread
            d = Dot([lo+frac*(hi-lo), y+dy, 0], radius=.045, color=FLOW)
            if moving:
                d.phase = frac
                def drift(m, dt, lo=lo, hi=hi, dy=dy, y=y):
                    m.phase = (m.phase+dt*.32/max(hi-lo, .1)) % 1
                    m.move_to([lo+m.phase*(hi-lo), y+dy, 0])
                d.add_updater(drift)
            dots.add(d)
    return dots


def gate(x=0, y=0, color=BLUE, height=2.5):
    g = VGroup()
    for dy in np.linspace(-height/2, height/2, 9):
        g.add(Line([x-.16, y+dy, 0], [x+.16, y+dy, 0], color=color, stroke_width=6))
    g.add(Line([x-.2, y-height/2-.08, 0], [x-.2, y+height/2+.08, 0], color=color, stroke_width=3),
          Line([x+.2, y-height/2-.08, 0], [x+.2, y+height/2+.08, 0], color=color, stroke_width=3))
    return g


def meadow(width=12.2, height=4.2, x=0, y=-.2):
    ground = RoundedRectangle(width=width, height=height, corner_radius=.5,
        stroke_color=GREEN, stroke_width=2, fill_color=GREEN, fill_opacity=.10).move_to([x, y, 0])
    # Polygon land contours, explicitly schematic rather than quantitative curves.
    bank = Polygon(*[[x+width*a, y-height/2+height*b, 0] for a, b in
        [(-.40,.07),(-.40,.21),(-.31,.16),(-.11,.25),(.13,.13),(.31,.23),(.40,.15),(.40,.07)]],
        stroke_width=0, fill_color=GREEN, fill_opacity=.16)
    return VGroup(ground, bank)


def cloud(color, x, y=0, scale=1.):
    return VGroup(*[Dot([x+scale*dx, y+scale*dy, 0], radius=.13*scale, color=color)
        for dx, dy in [(-.7,.45),(.15,.63),(.68,.25),(-.38,-.15),(.42,-.42),(-.65,-.62)]])


def ridge(x=0, y=-.1, height=3.9, width=1.55):
    return Polygon([x-width/2, y-height/2, 0], [x-width*.31,y+.15*height,0],
        [x-width*.13,y+.37*height,0], [x,y+height/2,0], [x+width*.2,y+.27*height,0],
        [x+width/2,y-height/2,0], color=GREY, stroke_width=2, fill_color=GREY, fill_opacity=.85)


def valley(split=False, moving=True):
    land = meadow()
    pops = VGroup(cloud(TEAL,-3.25), cloud(ORANGE,3.25))
    if not split:
        for group in pops:
            for i,dot in enumerate(group):
                dot.set_color(TEAL if i%2==0 else ORANGE)
    flow = stream((-2.1,-.8,.8,2.1),(7,0,7),moving=moving) if split else stream(moving=moving)
    g = VGroup(land,pops,flow)
    if split: g.add(ridge())
    return g


def schematic(x=-5.1, y=-3.45):
    return label("schematic", x, y, 28)


def geo_panels():
    left = VGroup(meadow(5.7,3.7,-3.15,-.15),cloud(TEAL,-4.6,scale=.6),
                  cloud(ORANGE,-1.7,scale=.6),ridge(-3.15,height=3.5,width=1.05))
    sea = RoundedRectangle(width=5.7,height=3.7,corner_radius=.4,stroke_color=GREY,
        stroke_width=2,fill_color=GREY,fill_opacity=.18).move_to([3.15,-.15,0])
    mainland=Ellipse(width=1.6,height=2.9,color=GREEN,fill_color=GREEN,fill_opacity=.22).move_to([1.35,-.2,0])
    island=Ellipse(width=1.75,height=2.15,color=GREEN,fill_color=GREEN,fill_opacity=.3).rotate(-.2).move_to([5,-.2,0])
    right=VGroup(sea,mainland,island,cloud(TEAL,1.35,scale=.5))
    return left,right


def geography_end():
    left,right=geo_panels()
    left.remove(left[3])
    return VGroup(left,right,cloud(ORANGE,5,scale=.45),gate(-3.15,0,height=2.7),
        label("allopatric",0,3.1,34),label("barriers hold",-3.15,2.25,28,BLUE),
        label("vicariance",-3.15,-2.5,30),label("dispersal",3.15,-2.5,30))


def ambient_float(mob, amplitude=.035, speed=1., phase=0., direction=UP):
    # Incremental displacement follows subsequent scaling/transforms safely.
    mob.ambient_time = 0.
    mob.ambient_offset = amplitude*np.sin(phase)
    def update(m, dt):
        m.ambient_time += dt
        offset = amplitude*np.sin(speed*m.ambient_time+phase)
        m.shift(direction*(offset-m.ambient_offset))
        m.ambient_offset = offset
    mob.add_updater(update)
    return mob


def tree(color, x, y=0, scale=1.):
    trunk = Polygon([-.15,-1.25,0],[.15,-1.25,0],[.1,.4,0],[-.08,.4,0],
                    fill_color=TEXT,fill_opacity=.9,stroke_width=0)
    branches=VGroup(Line([0,-.1,0],[-.65,.7,0],color=TEXT,stroke_width=5),
                    Line([0,-.15,0],[.7,.55,0],color=TEXT,stroke_width=5))
    crown=VGroup(*[Ellipse(width=w,height=h,color=GREEN,fill_color=GREEN,fill_opacity=.32,stroke_width=2).move_to([a,b,0])
        for a,b,w,h in [(-.65,.55,1.55,1.45),(.65,.55,1.55,1.45),(0,1.2,1.8,1.3)]])
    fruit=VGroup(*[Circle(.17,color=color,fill_color=color,fill_opacity=1).move_to([a,b,0])
        for a,b in [(-.9,.65),(-.3,1.25),(.5,.65),(.95,1.05)]])
    flies=VGroup()
    for a,b in [(-.9,.65),(.5,.65)]:
        # Two dots touch each fruit: host-associated mating, not flight across a wall.
        flies.add(Dot([a-.09,b+.24,0],radius=.065,color=color),Dot([a+.09,b+.24,0],radius=.065,color=color))
    g=VGroup(trunk,branches,crown,fruit,flies).scale(scale).move_to([x,y,0])
    ambient_float(crown,.025*scale,.85,phase=x,direction=RIGHT)
    for i,d in enumerate(flies):
        ambient_float(d,.035*scale,1.6,phase=i*.9+x)
    return g


def orchard():
    return VGroup(meadow(),tree(TEAL,-3.15,.15),tree(ORANGE,3.15,.15))


def orchard_labels():
    return VGroup(label("hawthorn",-3.15,-1.95,30,TEAL),label("apple",3.15,-1.95,30,ORANGE))


def predict_frame():
    o=orchard()
    labs=orchard_labels()
    head=label("sympatric: one shared area",0,3.15,32)
    species=label("Rhagoletis pomonella",0,2.45,28)
    air=VGroup(DoubleArrow([-1.45,-.05,0],[1.45,-.05,0],buff=0,color=FLOW,stroke_width=3),
               label("no physical\nwall",0,.8,28))
    q=label("Predict: what could cut gene flow?",0,-3.05,36)
    return o,labs,head,species,air,q,schematic()


def seasonal_frame():
    land=meadow(12.2,3.1,0,.65)
    trees=VGroup(tree(TEAL,-3.15,.8,.62),tree(ORANGE,3.15,.8,.62))
    labs=VGroup(label("hawthorn",-3.15,-.64,28,TEAL),label("apple",3.15,-.64,28,ORANGE))
    time=VGroup(Arrow([-5.4,-2.9,0],[5.4,-2.9,0],buff=0,color=TEXT,stroke_width=2),label("season (schematic)",0,-3.4,28))
    early=VGroup(Line([-5,-1.05,0],[.35,-1.05,0],color=ORANGE,stroke_width=16),
                 label("apples: earlier fruit",-2.6,-1.55,28,ORANGE))
    late=VGroup(Line([-.35,-2.05,0],[5,-2.05,0],color=TEAL,stroke_width=16),
                label("hawthorns: later fruit",2.5,-2.55,28,TEAL))
    return land,trees,labs,time,early,late


def host_frame():
    land,trees,labs,_,_,_=seasonal_frame()
    flow=stream((-1.9,1.9),(2,),y=.6,moving=False,spread=0)
    return VGroup(land,trees,flow,gate(0,.6,height=1.8))


def plant():
    stem=Line([3,-.15,0],[3,1.25,0],color=GREEN,stroke_width=6)
    leaves=VGroup(*[Ellipse(width=.65,height=.23,color=GREEN,fill_color=GREEN,fill_opacity=.65)
                   .rotate(a).move_to([x,y,0]) for x,y,a in [(2.75,.35,.5),(3.25,.65,-.5),(2.75,.95,.5)]])
    return VGroup(stem,leaves)


def chromosomes(x,n):
    # Chromosome-count bars are schematic blocks, never molecular structures.
    return VGroup(*[RoundedRectangle(width=.12,height=.62,corner_radius=.04,color=GREEN,
        fill_color=GREEN,fill_opacity=.75).move_to([x+(i-(n-1)/2)*.24,-.7,0]) for i in range(n)])


def lizard(color=TEAL, kind="twig"):
    """Anolis silhouette: different proportions, no anatomical structures."""
    slender=kind in ("twig","grass-bush")
    body=Ellipse(width=.95,height=.17 if slender else .3,stroke_width=0,fill_color=color,fill_opacity=1)
    head=Polygon([.35,.08,0],[.7,.12,0],[.82,0,0],[.62,-.11,0],[.35,-.07,0],
                 stroke_width=0,fill_color=color,fill_opacity=1)
    tail=Polygon([-.3,.08,0],[-1.2,-.1,0],[-.3,-.07,0],stroke_width=0,fill_color=color,fill_opacity=1)
    reach=.23 if kind=="twig" else (.53 if kind=="trunk-ground" else .36)
    limbs=VGroup()
    for x in (-.25,.28):
        for sign in (-1,1):
            end=np.array([x-.15,sign*reach,0])
            limbs.add(Line([x,0,0],[x+.1,sign*reach*.6,0],color=color,stroke_width=3),
                      Line([x+.1,sign*reach*.6,0],end,color=color,stroke_width=3),
                      Dot(end,radius=.035 if kind=="twig" else .06,color=color))
    eye=Dot([.63,.035,0],radius=.025,color=BG)
    return VGroup(tail,limbs,body,head,eye)


ISLAND_NAMES=("Cuba","Hispaniola","Jamaica","Puerto Rico")
ISLAND_X=(-2.7,.05,2.8,5.55)
ECOMORPHS=("crown-giant","trunk-crown","twig","trunk","trunk-ground","grass-bush")
ECOMORPH_Y=(2.15,1.27,.39,-.49,-1.37,-2.25)


def island_stage():
    # Six habitat rows form a shared key beside Cuba, not a detached legend.
    sea=RoundedRectangle(width=10.8,height=5.75,corner_radius=.3,color=GREY,
        stroke_width=1.5,fill_color=GREY,fill_opacity=.10).move_to([1.4,-.1,0])
    land,names,perches,animals,missing=VGroup(),VGroup(),VGroup(),VGroup(),VGroup()
    for kind,yy in zip(ECOMORPHS,ECOMORPH_Y):
        names.add(label(kind,-5.3,yy,28,GREEN))
        names.add(Line([-3.95,yy,0],[-3.4,yy,0],color=TEXT,stroke_width=1.5))
    for i,(name,x) in enumerate(zip(ISLAND_NAMES,ISLAND_X)):
        col=TEAL if i==0 else ORANGE if i==3 else GREEN
        land.add(Ellipse(width=2.3,height=5.65,color=col,fill_color=GREEN,fill_opacity=.13,
                         stroke_width=2.5).move_to([x,-.1,0]))
        names.add(label(name,x,3.05,28))
        branches=VGroup(Line([x+.56,-2.4,0],[x+.56,2.25,0],color=GREEN,stroke_width=5))
        for kind,yy in zip(ECOMORPHS,ECOMORPH_Y):
            branches.add(Line([x-.52,yy-.32,0],[x+.56,yy-.32,0],color=GREEN,stroke_width=3))
            # Only the absence explicitly supported by the lesson is shown.
            if name=="Jamaica" and kind=="grass-bush":
                missing.add(DashedVMobject(RoundedRectangle(width=.88,height=.4,corner_radius=.05,
                    color=TEXT,stroke_width=2).move_to([x,yy+.02,0]),num_dashes=12))
            else:
                animals.add(ambient_float(lizard(col,kind).set_width(.95).move_to([x,yy+.03,0]),.018,.85,phase=i+yy))
        perches.add(branches)
    return sea,land,names,perches,animals,missing


def missing_grass_bush():
    return VGroup(label("no grass-bush",3.2,-3.4,28),
        Line([3.2,-3.12,0],[2.8,-2.53,0],color=TEXT,stroke_width=2))


def compact_islands():
    g=VGroup()
    for i,(x,y) in enumerate([(-5.35,1.2),(-3.85,1.2),(-5.35,-.5),(-3.85,-.5)]):
        c=TEAL if i==0 else ORANGE if i==3 else GREEN
        g.add(Ellipse(width=1.2,height=1.5,color=c,fill_color=GREEN,fill_opacity=.18).move_to([x,y,0]),
              lizard(c).set_width(.85).move_to([x,y,0]))
    return VGroup(g,label("Caribbean islands",-4.6,2.6,28),label("open niches",-4.6,-1.9,28,GREEN))


def vial(x):
    glass=RoundedRectangle(width=2.2,height=3.6,corner_radius=.3,color=TEXT,stroke_width=3,
                           fill_color=TEXT,fill_opacity=.035).move_to([x,-.15,0])
    cap=Rectangle(width=2.35,height=.22,color=TEXT,fill_color=TEXT,fill_opacity=.65).move_to([x,1.7,0])
    broth=RoundedRectangle(width=1.92,height=2.85,corner_radius=.16,stroke_width=0,
        fill_color=GREEN,fill_opacity=.18).move_to([x,-.4,0])
    dots=VGroup(*[Dot([x+dx,y,0],radius=.085,color=TEAL) for dx,y in
        [(-.6,.6),(.3,.85),(.6,.15),(-.25,.1),(-.6,-.6),(.4,-.85),(-.1,-.8),(.65,-.95)]])
    return VGroup(glass,cap,broth,dots)


def vial_zones():
    return VGroup(*[Rectangle(width=1.88,height=.65,stroke_width=0,fill_color=GREEN,
        fill_opacity=o).move_to([-.65,y,0]) for y,o in [(.7,.3),(-.3,.13),(-1.3,.42)]])


def vial_morphs():
    return VGroup(*[Dot([x,y,0],radius=.105,color=c).set_stroke(BG,width=2) for x,y,c in
        [(-1.25,.8,ORANGE),(-.7,.8,ORANGE),(-.15,.8,ORANGE),
         (-1.25,-1.4,TEAL),(-.7,-1.4,TEAL),(-.15,-1.4,TEAL)]])


def microcosm_end():
    return VGroup(compact_islands(),vial(-.65),vial(3.7),vial_zones(),vial_morphs(),
        label("schematic",-4.6,-3.35,28),label("Pseudomonas fluorescens",1.5,3.25,30),
        label("unshaken: zones",-.65,2.25,28),label("shaken: uniform",3.7,2.25,28),
        label("asexual morphs, not biological species",1.5,-2.65,28),
        label("Rainey & Travisano, Nature, 1998",1.5,-3.35,28))


def convergence_islands():
    g=VGroup()
    for name,c,y in [("Cuba",TEAL,1.25),("Puerto Rico",ORANGE,-1.25)]:
        isl=Ellipse(width=3.0,height=1.9,color=c,fill_color=GREEN,fill_opacity=.16).move_to([-4.7,y,0])
        twig=lizard(c,"twig").set_width(1.2).move_to([-5.35,y,0])
        ground=lizard(c,"trunk-ground").set_width(1.2).move_to([-3.9,y,0])
        g.add(isl,twig,ground,label(name,-4.7,y+1.23,28))
    return g


def dna_tree():
    root=np.array([-2.05,0,0])
    cub=np.array([-.75,1.25,0]); pr=np.array([-.75,-1.25,0])
    branches=VGroup(Line(root,cub,color=TEAL,stroke_width=4),Line(root,pr,color=ORANGE,stroke_width=4))
    tips=VGroup()
    for p,c,ys,ss in [(cub,TEAL,(1.95,.65),("Cuba twig","Cuba trunk-ground")),
                       (pr,ORANGE,(-.65,-1.95),("Puerto Rico twig","Puerto Rico\ntrunk-ground"))]:
        for y,s in zip(ys,ss):
            branches.add(Line(p,[1.2,y,0],color=c,stroke_width=4))
            t=label(s,0,y,28,c).align_to([1.55,y,0],LEFT)
            tips.add(t)
    nodes=VGroup(Dot(cub,radius=.105,color=TEAL),Dot(pr,radius=.105,color=ORANGE))
    rings=VGroup(*[RoundedRectangle(width=tips[i].width+.3,height=tips[i].height+.3,
        corner_radius=.18,color=PURPLE,stroke_width=3).move_to(tips[i]) for i in (0,2)])
    return branches,tips,nodes,rings


def convergence_end():
    return VGroup(convergence_islands(),*dna_tree(),label("schematic",-4.7,-3.4,28),
        label("DNA tree (schematic)",2.1,3.15,30),label("convergent evolution",2,-2.9,32,PURPLE),
        label("Losos et al., Science, 1998",1.9,-3.5,28))


def data_line(p,values,color):
    # Straight interpolation of every given table entry, not a sketched curve.
    path=VMobject(color=color,stroke_width=5)
    path.set_points_as_corners([p.pt(t,h) for t,h in zip(TIMES,values)])
    return path


def tempo_plot():
    # 6.1 / 8 frame units: 76% data-box height, plus ticks and titles.
    p=Plot((-4.9,5.9,-3.05,3.05),(0,10),(9.5,14.5))
    axes=p.parts
    for t in (0,2,4,6,8,10):
        pt=p.pt(t,9.5)
        axes.add(Line(pt,pt+DOWN*.1,color=TEXT),label(str(t),pt[0],-3.38,28))
    for h in (10,11,12,13,14):
        pt=p.pt(0,h)
        axes.add(Line(pt,pt+LEFT*.1,color=TEXT),label(str(h),-5.38,pt[1],28))
        axes.add(Line(p.pt(0,h),p.pt(10,h),color=TEXT,stroke_width=1,stroke_opacity=.10))
    axes.add(label("shell height (mm)",-6.15,0,28).rotate(PI/2),
             label("time (Myr)",.5,-3.58,26),
             label("computed (simulated snail data)",0,3.6,28))
    return p,axes,data_line(p,GRADUAL,TEAL),data_line(p,PUNCTUATED,ORANGE)


def tempo_annotations(p):
    ramp=VGroup(label("gradualism: ramp",-3.05,.25,30,TEAL),
        Line([-3.05,-.04,0],p.pt(2,10.8)+UP*.12,color=TEAL,stroke_width=2))
    stairs=VGroup(label("punctuated equilibrium:\nstaircase",3.25,-1.5,28,ORANGE),
        Line([3.25,-.92,0],p.pt(7,12)+DOWN*.12,color=ORANGE,stroke_width=2))
    stasis=VGroup(label("stasis",1.6,-.48,28,ORANGE),
        Line([1.6,-.25,0],p.pt(6,12)+DOWN*.08,color=ORANGE,stroke_width=2))
    burst=VGroup(label("50,000 years:\nbrief geologically",.5,2.15,28),
        Line([-.5,1.67,0],p.pt(4.048,11.92)+LEFT*.04,color=TEXT,stroke_width=2))
    endpoints=VGroup(*[Circle(.16,color=FLOW,stroke_width=3).move_to(p.pt(t,h))
        for t,h in [(0,10),(10,14)]])
    fossils=stamp("need intermediate fossils",2.8,3.0,size=28)
    return ramp,stairs,stasis,burst,endpoints,fossils


def tempo_end():
    p,axes,ramp,stairs=tempo_plot()
    ra,st,ss,burst,ends,fossils=tempo_annotations(p)
    return VGroup(axes,ramp,stairs,ra,st,ss,burst,ends,fossils)


class S00Title(TitleCard):
    TITLE="Apart, Together, Fast and Slow"
    LESSON=LESSON

    def construct(self):
        self.add(valley(),schematic())
        title=label(self.TITLE,0,2.35,46)
        lesson=label(self.LESSON,0,3.2,28)
        self.play(FadeIn(title),FadeIn(lesson),run_time=.4)
        self.wait(1.6)


class S01Question(SpokenScene):
    def construct(self):
        w=valley()
        q=label("Must a physical barrier split them?",0,2.95,38)
        self.add(w,schematic())
        self.at("a mountain range")
        r=ridge()
        self.play(GrowFromEdge(r,DOWN),w[1][0].animate.set_color(TEAL),
                  w[1][1].animate.set_color(ORANGE),run_time=.65)
        w[2].clear_updaters(recursive=True)
        f=stream((-2.1,-.8,.8,2.1),(7,0,7))
        self.play(ReplacementTransform(w[2],f),FadeIn(q),run_time=.4)
        self.at("Physical dividers")
        self.play(Indicate(r,scale_factor=1.03,color=TEXT),run_time=.55)
        self.at("side by side")
        self.play(Indicate(w[0],scale_factor=1.015,color=GREEN),run_time=.5)
        # Keep this chapter's original runtime: absorb draft-frame rounding
        # in the existing silent tail, after every spoken word and result hold.
        self.wait(max(0.01, 9.6-self.elapsed()-1e-5))


class S02Geographies(SpokenScene):
    def construct(self):
        old=valley(True)
        oldq=label("Must a physical barrier split them?",0,2.95,38)
        left,right=geo_panels()
        self.add(old,oldq,schematic())
        self.at("In")
        self.play(ReplacementTransform(old,VGroup(left,right)),FadeOut(oldq),run_time=.55)
        self.play(FadeIn(label("allopatric",0,3.1,34)),run_time=.3)
        self.at("a physical barrier")
        self.play(Indicate(left[3],scale_factor=1.025,color=TEXT),run_time=.5)
        self.at("may split one population")
        self.play(FadeIn(label("vicariance",-3.15,-2.5,30)),run_time=.4)
        self.at("or colonists")
        migrants=cloud(ORANGE,1.4,scale=.45)
        self.add(migrants)
        path=ArcBetweenPoints([1.4,0,0],[5,0,0],angle=-.85)
        self.play(MoveAlongPath(migrants,path),run_time=.95)
        self.play(FadeIn(label("dispersal",3.15,-2.5,30)),run_time=.3)
        self.at("that divider later disappears")
        self.play(left[3].animate.stretch(.025,1,about_edge=DOWN).set_opacity(0),run_time=.6)
        mix=stream((-4.8,-1.5),(14,),moving=True)
        self.play(FadeIn(mix),run_time=.25)
        status=label("gene flow resumes",-3.15,2.25,28,FLOW)
        self.at("gene flow resumes")
        self.play(FadeIn(status),run_time=.3)
        self.at("unless")
        r2=ridge(-3.15,height=3.5,width=1.05)
        self.remove(mix)
        self.add(r2)
        g=gate(-3.15,0,height=2.7)
        self.play(FadeIn(g),run_time=.35)
        self.at("reproductive barriers")
        self.play(r2.animate.stretch(.025,1,about_edge=DOWN).set_opacity(0),
                  ReplacementTransform(status,label("barriers hold",-3.15,2.25,28,BLUE)),run_time=.55)
        self.finish()


class S03Orchard(SpokenScene):
    def construct(self):
        old=geography_end()
        o=orchard()
        self.add(old,schematic())
        self.at("Sympatric")
        # Same paired populations become neighbouring hosts on one continuous ground.
        self.play(ReplacementTransform(VGroup(*old[:4]),o[0]),
                  FadeOut(VGroup(*old[4:])),FadeIn(o[1]),run_time=.65)
        self.play(FadeIn(label("sympatric: one shared area",0,3.15,32)),run_time=.35)
        labs=orchard_labels()
        self.at("North American apple maggot flies")
        self.play(FadeIn(labs[0]),FadeIn(label("Rhagoletis pomonella",0,2.45,28)),run_time=.4)
        self.at("After apple trees arrived")
        self.play(FadeIn(o[2],shift=UP*.15),run_time=.65)
        tag=label("apple flies: mid-1800s",3.15,-2.65,28)
        self.play(FadeIn(labs[1]),FadeIn(tag),run_time=.35)
        self.at("some flies shifted")
        colonists=VGroup(Dot([-2,.5,0],radius=.09,color=ORANGE),Dot([-2,.8,0],radius=.09,color=ORANGE))
        self.add(colonists)
        self.play(colonists.animate.move_to([2.8,.8,0]),run_time=1.0)
        self.remove(colonists)
        self.at("mate directly on their host fruit")
        self.play(Indicate(o[1][4],color=TEAL,scale_factor=1.25),
                  Indicate(o[2][4],color=ORANGE,scale_factor=1.25),run_time=.65)
        self.finish()


class S04Question(SpokenScene):
    def construct(self):
        o,labs,head,species,air,q,tag=predict_frame()
        self.add(o,labs,head,species,tag)
        self.at("with nothing blocking flight")
        self.play(Create(air[0]),FadeIn(air[1]),run_time=.6)
        self.at("So what could cut gene flow")
        self.play(FadeIn(q),run_time=.45)
        self.finish()


class S05Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.add(*predict_frame())
        timer=ValueTracker(5.)
        pos=np.array([5.85,3.05,0])
        rim=Circle(.43,color=TEXT,stroke_width=2).move_to(pos)
        arc=always_redraw(lambda: Arc(radius=.43,start_angle=PI/2,
            angle=-TAU*max(timer.get_value(),.001)/5,color=BLUE,stroke_width=6).move_arc_center_to(pos))
        number=always_redraw(lambda: label(str(max(1,int(np.ceil(timer.get_value())))),*pos[:2],28))
        self.add(rim,arc,number)
        self.play(timer.animate.set_value(0),run_time=5,rate_func=linear)


class S06Reveal(SpokenScene):
    def construct(self):
        old=VGroup(*predict_frame())
        self.add(old)
        land,trees,labs,time,early,late=seasonal_frame()
        self.at("Timing")
        self.play(ReplacementTransform(old,VGroup(land,trees,labs,time,schematic())),run_time=.65)
        self.play(Create(early[0]),run_time=.6)
        self.play(FadeIn(early[1]),run_time=.3)
        self.at("Apples fruit earlier")
        self.play(Create(late[0]),run_time=.65)
        self.at("than hawthorns")
        self.play(FadeIn(late[1]),run_time=.35)
        flow=stream((-1.9,1.9),(24,),y=.6,spread=.22)
        self.add(flow)
        self.at("each host overlap less")
        g=gate(0,.6,height=1.8)
        thin=stream((-1.9,1.9),(2,),y=.6,spread=0)
        flow.clear_updaters(recursive=True)
        self.play(GrowFromEdge(g,DOWN),ReplacementTransform(flow,thin),run_time=.6)
        self.at("A fitness")
        self.play(FadeOut(VGroup(time,early,late)),run_time=.4)
        races=label("host races: speciation in progress",0,-1.9,30)
        trade=label("fitness trade-off",0,-1.27,30,BLUE)
        self.play(FadeIn(trade),run_time=.35)
        self.at("into host races")
        self.play(FadeIn(races),run_time=.35)
        self.at("though some gene flow remains")
        self.play(Indicate(thin,color=FLOW,scale_factor=1.03),run_time=.4)
        source=label("Filchak et al., Nature, 2000",0,-3.35,28)
        self.play(FadeIn(label("some gene flow remains",0,-2.5,28,FLOW)),FadeIn(source),run_time=.3)
        self.at("That is speciation in progress")
        self.play(Indicate(races,scale_factor=1.035,color=TEXT),run_time=.5)
        self.at("In plants")
        previous=Group(*self.mobjects)
        host=host_frame().scale(.46).move_to([-3.15,.4,0])
        # Text is rebuilt at full size, never scaled with the picture.
        self.play(FadeOut(previous),FadeIn(host),FadeIn(plant()),run_time=.6)
        leftlabels=VGroup(label("host races",-3.15,2.15,30),
            label("speciation in progress",-3.15,-1.5,28),
            label("Filchak et al.\nNature, 2000",-3.15,-2.8,28))
        self.play(FadeIn(leftlabels),FadeIn(label("schematic",0,3.35,28)),run_time=.3)
        bars2=chromosomes(1.8,2); bars4=chromosomes(4.25,4)
        self.at("extra chromosome sets")
        self.play(FadeIn(bars2),run_time=.25)
        extra=bars2.copy()
        self.add(extra)
        self.play(ReplacementTransform(extra,bars4),Create(Arrow([2.3,-.7,0],[3.45,-.7,0],color=TEXT,buff=0)),run_time=.6)
        self.at("called polyploidy")
        self.play(FadeIn(label("polyploidy: e.g. wheat",3.05,2.15,28,GREEN)),run_time=.35)
        self.at("can also isolate lineages")
        back=Arrow([4.25,-1.75,0],[3.3,-1.75,0],buff=0,color=FLOW)
        sterile=gate(3,-1.75,RED,.8)
        self.play(Create(back),FadeIn(sterile),run_time=.45)
        self.play(FadeIn(label("backcrosses often sterile",3.1,-2.8,28,RED)),run_time=.35)
        self.finish()


class S07GuidingIdea(SpokenScene):
    def construct(self):
        apart=valley(True,moving=False).scale(.42).move_to([-3.25,1.35,0])
        together=orchard().scale(.42).move_to([3.25,1.35,0])
        self.add(apart,together,label("apart",-3.25,2.7,30),label("together",3.25,2.7,30),schematic())
        self.at("Here is the guiding idea")
        self.play(FadeIn(label("Reproductive barriers",0,3.4,34)),run_time=.5)
        note=label("never on purpose",0,-3.15,28)
        self.at("never evolve on purpose")
        self.play(FadeIn(note),run_time=.45)
        self.at("Most arise as side effects")
        arrows=VGroup(Arrow([-3.25,.25,0],[0,-.25,0],color=GREEN,buff=0),
                      Arrow([3.25,.25,0],[0,-.25,0],color=GREEN,buff=0))
        gs=VGroup(gate(-.65,-.95,BLUE,1.1),gate(.65,-.95,RED,1.1),
            RoundedRectangle(width=2.3,height=1.65,corner_radius=.18,color=TEXT,
                stroke_width=2).move_to([0,-.95,0]))
        self.play(Create(arrows),FadeIn(gs),run_time=.7)
        self.at("of adapting to different places")
        banner=VGroup(T("barriers: mostly side effects",size=32),
            T("of adapting",size=32)).arrange(DOWN,buff=.12).move_to([0,-2.35,0])
        self.play(FadeIn(banner),run_time=.55)
        # Keep this chapter's original runtime: absorb draft-frame rounding
        # in the existing silent tail, after every spoken word and result hold.
        self.wait(max(0.01, 14.4-self.elapsed()-1e-5))


class S08Radiation(SpokenScene):
    def construct(self):
        sea,land,names,perches,animals,missing=island_stage()
        self.add(sea,land,perches,label("schematic",-5.1,-3.5,28))
        self.at("When a lineage reaches")
        # Occupied niches branch out before the term adaptive radiation arrives.
        self.play(LaggedStart(*[FadeIn(a,scale=.3) for a in animals],lag_ratio=.06),run_time=1.8)
        self.at("divergent evolution")
        self.play(FadeIn(label("adaptive radiation: open niches",0,3.53,32)),run_time=.5)
        self.at("On four Caribbean islands")
        self.play(FadeIn(names),FadeIn(missing),run_time=.6)
        self.at("or ecomorphs")
        self.play(Indicate(VGroup(*names[:12]),scale_factor=1.015,color=GREEN),run_time=.4)
        for phrase,kind in [("Twig","twig"),("trunk","trunk"),("grass bush forms","grass-bush")]:
            self.at(phrase)
            index=ECOMORPHS.index(kind)
            self.play(Indicate(names[2*index],scale_factor=1.04,color=TEXT),run_time=.3)
        self.at("though Jamaica lacks")
        self.play(FadeIn(missing_grass_bush()),run_time=.4)
        # Keep this chapter's original runtime: absorb draft-frame rounding
        # in the existing silent tail, after every spoken word and result hold.
        self.wait(max(0.01, 24.9333333333333-self.elapsed()-1e-5))


class S09Microcosm(SpokenScene):
    def construct(self):
        islands=compact_islands()
        unshaken,shaken=vial(-.65),vial(3.7)
        sea,land,names,perches,animals,missing=island_stage()
        oldpicture=VGroup(sea,land,perches,animals,missing)
        oldlabels=VGroup(names,label("adaptive radiation: open niches",0,3.53,32),
            missing_grass_bush(),label("schematic",-5.1,-3.5,28))
        self.add(oldpicture,oldlabels)
        self.at("Lab experiments")
        self.play(ReplacementTransform(oldpicture,islands[0]),FadeOut(oldlabels),
                  FadeIn(VGroup(*islands[1:],unshaken,shaken)),
                  FadeIn(label("schematic",-4.6,-3.35,28)),run_time=.65)
        self.play(FadeIn(label("Pseudomonas fluorescens",1.5,3.25,30)),run_time=.3)
        self.at("unshaken broth")
        zones=vial_zones()
        self.play(FadeIn(zones),run_time=.5)
        self.play(FadeIn(label("unshaken: zones",-.65,2.25,28)),run_time=.3)
        self.at("diversify into new heritable types")
        morphs=vial_morphs()
        self.play(FadeIn(morphs),run_time=.6)
        self.at("Shaken vials")
        self.play(FadeIn(label("shaken: uniform",3.7,2.25,28)),
                  Rotate(shaken,angle=.035,rate_func=there_and_back),run_time=.65)
        self.at("Those are bacterial morphs")
        self.play(FadeIn(label("asexual morphs, not biological species",1.5,-2.65,28)),run_time=.5)
        self.play(FadeIn(label("Rainey & Travisano, Nature, 1998",1.5,-3.35,28)),run_time=.35)
        self.finish()


class S10Convergence(SpokenScene):
    def construct(self):
        islands=convergence_islands()
        branches,tips,nodes,rings=dna_tree()
        old=microcosm_end()
        self.add(old)
        self.at("Twig anoles")
        self.play(ReplacementTransform(old[0][0],VGroup(*[m for m in islands if not isinstance(m,Text)])),
                  FadeOut(VGroup(*old[0][1:],*old[1:])),
                  FadeIn(VGroup(*[m for m in islands if isinstance(m,Text)])),
                  FadeIn(label("schematic",-4.7,-3.4,28)),run_time=.6)
        # Enlarged silhouettes make the shared twig proportions visible first.
        pair=VGroup(lizard(TEAL).set_width(2.5).move_to([.15,.7,0]),
                    lizard(ORANGE).set_width(2.5).move_to([4,.7,0]))
        self.play(FadeIn(pair),run_time=.5)
        question=label("One origin, across the sea?",2,-2.7,30)
        self.at("Did twig specialists evolve once")
        self.play(FadeIn(question),run_time=.4)
        self.at("A DNA tree")
        self.play(FadeOut(pair),FadeOut(question),Create(branches),run_time=.7)
        self.play(FadeIn(tips),FadeIn(label("DNA tree (schematic)",2.1,3.15,30)),run_time=.45)
        self.at("each twig lizard groups")
        self.play(FadeIn(nodes),run_time=.3)
        divergent=VGroup(label("divergent\nevolution",-.55,2.65,28),
            Line([-.65,2.22,0],[-.75,1.43,0],color=TEXT,stroke_width=2),
            Line([-.95,-1.4,0],[-1.45,-2.5,0],color=TEXT,stroke_width=2),
            label("within each island",-.45,-2.9,28))
        self.play(FadeIn(divergent),Indicate(nodes,scale_factor=1.4),run_time=.6)
        self.at("Similar pressures")
        self.play(FadeOut(divergent),Create(rings),
            FadeIn(label("convergent evolution",2,-2.9,32,PURPLE)),
            FadeIn(label("Losos et al., Science, 1998",1.9,-3.5,28)),run_time=.6)
        # Conclusion is readable for >4 s, with at least 1.5 s settled at tail.
        self.at("which is convergent evolution")
        self.finish()


class S11Tempo(SpokenScene):
    def construct(self):
        p,axes,ramp,stairs=tempo_plot()
        ra,st,stasis,burst,endpoints,fossils=tempo_annotations(p)
        old=convergence_end()
        self.add(old)
        self.at("Tempo")
        self.play(FadeOut(old),FadeIn(axes),run_time=.55)
        self.at("In gradualism")
        self.play(Create(ramp),run_time=1.05)
        self.play(FadeIn(ra),run_time=.35)
        self.at("In punctuated equilibrium")
        self.play(Create(stairs),run_time=.95)
        self.play(FadeIn(st),run_time=.35)
        self.at("long stasis")
        self.play(FadeIn(stasis),run_time=.35)
        self.at("Rapid bursts")
        self.play(FadeIn(burst),run_time=.45)
        # Bring the shared endpoints and inference up before the last sentence.
        # All information is settled >1.5 s before this scene's fixed end.
        self.at("and both")
        self.play(FadeIn(endpoints),FadeIn(fossils),run_time=.35)
        self.finish()


class S12Idea(SpokenScene):
    def construct(self):
        old=tempo_end()
        self.add(old)
        left=VGroup(meadow(3.8,3.75,-4.3,.15),cloud(TEAL,-5.4,.15,.5),
                    cloud(ORANGE,-3.2,.15,.5),gate(-4.3,.15,height=2.2))
        # A diagram without miniature text; recap labels stay at full size.
        middle=VGroup()
        for c,y in [(TEAL,1.0),(ORANGE,-.9)]:
            node=np.array([-.55,y,0])
            middle.add(Line([-1.55,.1,0],node,color=c,stroke_width=4))
            for yy in (y+.5,y-.5):
                middle.add(Line(node,[1.35,yy,0],color=c,stroke_width=4),Dot([1.35,yy,0],radius=.1,color=c))
            middle.add(Circle(.23,color=PURPLE,stroke_width=3).move_to([1.35,y+.5,0]))
        smallp=Plot((2.55,6.15,-1.65,1.8),(0,10),(9,15))
        right=VGroup(smallp.parts,data_line(smallp,GRADUAL,TEAL),data_line(smallp,PUNCTUATED,ORANGE))
        cards=VGroup(left,middle,right)
        self.at("Whether populations diverge")
        self.play(ReplacementTransform(old[0][:2],smallp.parts),
                  ReplacementTransform(VGroup(old[1],old[2]),VGroup(right[1],right[2])),
                  FadeOut(VGroup(*old[0][2:],*old[3:])),FadeIn(left),FadeIn(middle),run_time=.75)
        # Living schematic elements move subtly; the computed traces stay exact.
        for i,dot in enumerate(VGroup(*left[1],*left[2])):
            ambient_float(dot,.04,1.0,phase=i*.7)
        for i,m in enumerate(middle):
            if isinstance(m,Circle):
                ambient_float(m,.025,1.1,phase=i)
        tracer=Dot(radius=.06,color=FLOW)
        tracer.t=0.
        def follow_data(m,dt):
            m.t=(m.t+dt*.5)%10
            m.move_to(smallp.pt(m.t,np.interp(m.t,TIMES,GRADUAL)))
        tracer.add_updater(follow_data)
        self.add(tracer)
        captions=VGroup(label("apart or together",-4.3,-2.5,28),
            label("radiation &\nconvergence",0,-2.5,28),label("tempo varies",4.3,-2.5,28))
        self.play(FadeIn(captions),FadeIn(label("schematic",-4.3,-3.35,28)),
                  FadeIn(label("simulated snail data",4.3,-3.35,28)),run_time=.4)
        self.at("barriers usually build")
        self.play(FadeIn(label("Barriers usually follow adaptation",0,3.15,36)),
                  Indicate(left,scale_factor=1.025,color=BLUE),run_time=.6)
        self.at("Open niches fuel fast radiations")
        self.play(Indicate(middle,scale_factor=1.05,color=GREEN),run_time=.65)
        self.at("matching pressures sculpt")
        self.play(Indicate(VGroup(*[m for m in middle if isinstance(m,Circle)]),scale_factor=1.05,color=PURPLE),run_time=.65)
        self.at("tempo shifts")
        self.play(Indicate(right,scale_factor=1.025,color=TEXT),run_time=.65)
        self.finish()


class S13End(EndCard):
    LINE="Adapting usually builds barriers, apart or together."

    def construct(self):
        # Reuse the house end card, while raising its website label to 28 pt.
        icon=hex_mascot(1.5)
        line=T(self.LINE,size=40,font=TITLE_FONT)
        fit(line,max_w=11.5)
        sub=T(SITE_HOST,size=28,color=TEAL)
        VGroup(icon,line,sub).arrange(DOWN,buff=.4)
        self.play(FadeIn(icon,shift=UP*.2),FadeIn(line,shift=UP*.15),run_time=self.beat(.3))
        self.play(FadeIn(sub),run_time=self.beat(.15))
        for _ in range(2):
            self.play(Rotate(icon.arm,angle=-.55,about_point=icon.arm.get_start()),
                rate_func=there_and_back,run_time=self.beat(.14))
        self.finish()
