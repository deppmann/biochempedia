"""Evolution You Can Watch — One Ancestor, Still Evolving, chapter 2.

The shared map is already in ../CHAPTERS.md. The population-growth material in
BRIEF.md is stale; this chapter's checked script supplies the visual story.
Label/stamp and explicit data-to-scene geometry follow ap-chi-square/scenes.py.
All plates, colonies, organisms and ordinal trend arrows are schematic. The
selection bars alone are quantitative, computed directly from R/(R+S).
"""
from bp_style import *

PURPLE = "#9A72D8"
ORANGE = "#F29E4C"
LESSON = "One Ancestor, Still Evolving"
TITLE = "Evolution You Can Watch"
BANDS = (0, 3, 30, 300, 3000, 300, 30, 3, 0)
SHARES = tuple(1 / (1 + 1_000_000 * .001 ** n) for n in range(4))


def label(s, x, y, size=28, color=TEXT):
    return T(s, size=max(26, size), color=color).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    # Opaque caption cards intentionally mask the schematic behind them.
    # The box may cross a band boundary; the letters remain fully shielded.
    t.layout_ok = {"straddle"}
    box = RoundedRectangle(width=t.width + .44, height=t.height + .32,
                           corner_radius=.12, color=color, stroke_width=2,
                           fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(box, t)


def heading(s):
    return label(s, 0, 3.52, 30)


def strip(share=.035):
    """Qualitative carried strip; it is never used to imply measured frequency."""
    x0, width, y, h = -5.75, 11.5, -2.83, .34
    blue = Rectangle(width=width*(1-share), height=h, stroke_width=0,
                     fill_color=BLUE, fill_opacity=.9).move_to([x0+width*(1-share)/2,y,0])
    green = Rectangle(width=width*share, height=h, stroke_width=0,
                      fill_color=GREEN, fill_opacity=.95).move_to([x0+width*(1-share)+width*share/2,y,0])
    g = VGroup(blue, green, label("S",-6.1,y,24,BLUE), label("R",6.1,y,24,GREEN),
               label("illustrative, not measured",0,-3.38,22))
    return g


def rod(x, y, color=BLUE, h=.27):
    return RoundedRectangle(width=h*.47, height=h, corner_radius=h*.2,
                            stroke_color=color, stroke_width=1.5,
                            fill_color=color, fill_opacity=.85).move_to([x,y,0]).rotate(-.25)


def edge_cells():
    g = VGroup()
    for side in (-1,1):
        for j in range(12):
            g.add(rod(side*(5.23+(j%3)*.16), -1.03+(j//3)*.86))
    return g


def breathe(g):
    """Bounded colony shimmer: no drifting objects through labels."""
    g.age = 0
    def update(m, dt):
        m.age += dt
        m.set_opacity(.83+.14*np.sin(m.age*1.6))
    g.add_updater(update)
    return g


def plate(front=False, compact=False):
    x0, x1, y0, y1 = -5.85, 5.85, -1.48, 2.78
    w = (x1-x0)/9
    bands, nums = VGroup(), VGroup()
    for i, dose in enumerate(BANDS):
        x=x0+(i+.5)*w
        opacity = 0 if dose==0 else (.09+.055*([3,30,300,3000].index(dose)))
        r=Rectangle(width=w,height=y1-y0,stroke_width=.8,stroke_color=RED if dose else TEXT,
                    fill_color=RED,fill_opacity=opacity).move_to([x,(y0+y1)/2,0])
        bands.add(r)
        nums.add(label(f"{dose:,}×",x,3.05,24,RED if dose else TEXT))
    border=Rectangle(width=x1-x0,height=y1-y0,color=TEXT,stroke_width=2).move_to([0,(y0+y1)/2,0])
    cells=edge_cells()
    g=VGroup(bands,border,nums,cells)
    g.cells,g.bands,g.nums=cells,bands,nums
    if front:
        g.add(*[fan(i, side) for i in range(4) for side in (-1,1)])
    if compact:
        # Scale only the picture; all labels added separately at readable sizes.
        g.remove(nums)
        g.scale(.47).move_to([-3.05,.65,0])
    return g


def fan(level, side):
    """Schematic colony area, no quantitative growth/time curve is asserted."""
    w=11.7/9
    a=-5.85+(level+1)*w
    b=a+w
    # Mirror the advancing fronts about the centre of the tray.
    if side==1:
        a,b=-a,-b
    y=(-.2,.45,-.1,.35)[level]
    p=Polygon([a,y-.13,0],[b,y-1.1,0],[b,y+1.1,0],[a,y+.13,0],
              stroke_color=GREEN,stroke_width=2,fill_color=GREEN,fill_opacity=.48)
    p.layout_ok={"outside"}  # A colony overlaps adjoining band tiles by design.
    return p


def plate_notes():
    return VGroup(label("schematic · 120 × 60 cm",-3.7,-1.86,22),
                  label("Baym, Kishony et al., Science, 2016",2.35,-1.86,22))


def border_frame(question=False):
    left=Rectangle(width=6,height=4.2,stroke_width=0,fill_color=RED,fill_opacity=.12).move_to([-3,.65,0])
    right=Rectangle(width=6,height=4.2,stroke_width=0,fill_color=RED,fill_opacity=.23).move_to([3,.65,0])
    rim=Rectangle(width=12,height=4.2,color=TEXT,stroke_width=2).move_to([0,.65,0])
    boundary=Line([.3,-1.45,0],[.3,2.75,0],color=RED,stroke_width=3)
    sensitive=VGroup(*[rod(-.1,y,GREEN,.35) for y in np.linspace(-1.12,2.35,9)])
    orange=Circle(.3,color=ORANGE,stroke_width=3,fill_color=ORANGE,fill_opacity=.7).move_to([-2.5,.55,0])
    # Surrounding cells make the physical trap visible, rather than a decorative box.
    surround=VGroup(*[rod(x,y,BLUE,.34) for x,y in [(-3,.55),(-2.9,1.05),(-2.3,1.15),(-1.85,.8),(-1.85,.2),(-2.35,-.1),(-2.95,.05)]])
    names=VGroup(label("30× MIC",-4.7,2.33,28),label("300× MIC",4.6,2.33,28),
                 label("higher resistance",-3.3,-.95,26,ORANGE),label("leading lineage",2.0,2.25,28,GREEN),
                 heading("At the advancing edge · schematic"))
    leader=Arrow([1.0,2.02,0],[.03,1.45,0],buff=0,color=GREEN,stroke_width=2,tip_length=.12)
    g=VGroup(left,right,rim,boundary,surround,sensitive,orange,names,leader)
    g.leading,g.orange,g.surround=sensitive,orange,surround
    if question:
        q=label("Predict: do the most resistant mutants\nalways enter first?",0,-2.05,34)
        g.add(q);g.question=q
    return g


def followup():
    g=VGroup(heading("Follow-up investigation · schematic"))
    g.layers=VGroup()
    for j,x in enumerate((-3.12,3.12)):
        color=TEXT if j==0 else PURPLE
        box=Rectangle(width=5.65,height=3.45,color=color,stroke_width=3,
                      fill_color=RED,fill_opacity=.08).move_to([x,.8,0])
        gate=x+.55
        line=Line([gate,-.9,0],[gate,2.5,0],color=RED,stroke_width=2)
        mutant=Circle(.23,color=ORANGE,fill_color=ORANGE,fill_opacity=.8).move_to([x-1.2,.65,0])
        dist=DoubleArrow([x-1.2,-.33,0],[gate,-.33,0],buff=0,color=TEXT,stroke_width=2,tip_length=.12)
        g.add(box,line,mutant,dist,label("same distance",x-1,-.7,22),
              label("sensitive layer ahead" if j==0 else "matched control: no layer",x,2.93,25,color))
        if j==0:
            layer=VGroup(*[rod(x+.22,y,BLUE,.32) for y in [.22,.72,1.22,1.72,2.22]])
            g.layers.add(layer);g.add(layer)
    icon=VGroup(Rectangle(width=1.2,height=.55,color=TEXT,stroke_width=2).move_to([-5.25,-1.52,0]),
                Rectangle(width=.5,height=.5,color=RED,fill_color=RED,fill_opacity=.15).move_to([-4.95,-1.52,0]),
                rod(-5.5,-1.52,BLUE,.3))
    check=VGroup(icon,label("Sensitive-only check: band stops sensitive cells",.65,-1.52,26))
    g.check=check
    return g


def bar(n, y):
    p=SHARES[n]; x0=-2.6; width=7.25; h=.48
    blue=Rectangle(width=width*(1-p),height=h,stroke_width=0,fill_color=BLUE,fill_opacity=.9).move_to([x0+width*(1-p)/2,y,0])
    green=Rectangle(width=width*p,height=h,stroke_width=0,fill_color=GREEN,fill_opacity=1).move_to([x0+width*(1-p)+width*p/2,y,0])
    markers=VGroup()
    if n in (0,1): markers.add(Line([x0+width,y-h/2,0],[x0+width,y+h/2,0],color=GREEN,stroke_width=2))
    if n==3: markers.add(Line([x0,y-h/2,0],[x0,y+h/2,0],color=BLUE,stroke_width=2))
    text=("0.0001%","0.1%","50%","99.9%")[n]
    return VGroup(blue,green,label("Start" if n==0 else f"Exposure {n}",-4.5,y,28),label(text,5.52,y,28,GREEN),markers)


def insect(x,y,c):
    body=Ellipse(width=.4,height=.7,color=c,fill_color=c,fill_opacity=.25).move_to([x,y,0])
    legs=VGroup(*[Line([x+side*.15,y+dy,0],[x+side*.43,y+dy-.12,0],color=c,stroke_width=2)
                  for side in (-1,1) for dy in (-.23,0,.23)])
    return VGroup(body,legs)


def weed(x,y,c):
    return VGroup(Line([x,y-.4,0],[x,y+.4,0],color=c,stroke_width=3),
                  Ellipse(width=.5,height=.22,color=c,fill_color=c,fill_opacity=.35).rotate(.5).move_to([x-.2,y+.05,0]),
                  Ellipse(width=.5,height=.22,color=c,fill_color=c,fill_opacity=.35).rotate(-.5).move_to([x+.2,y+.25,0]))


def system_icon(k,x,y,c):
    if k==0:return insect(x,y,c)
    if k==1:return weed(x,y,c)
    if k==2:return Circle(.33,color=c,fill_color=c,fill_opacity=.3).move_to([x,y,0])
    return rod(x,y,c,.65)


def systems():
    g=VGroup(heading("Selection across living systems · schematic")); g.panels=[]
    for k,(x,y,name) in enumerate([(-3.15,1.6,"pesticides"),(3.15,1.6,"herbicides"),(-3.15,-.65,"chemotherapy"),(3.15,-.65,"antibiotics")]):
        frame=RoundedRectangle(width=5.6,height=1.95,corner_radius=.13,color=TEXT,stroke_width=1.5).move_to([x,y,0])
        names=label(name,x,y+.6,28,RED)
        s=system_icon(k,x-1.65,y-.25,BLUE).scale(.76)
        r=system_icon(k,x-.45,y-.25,GREEN).scale(.76)
        children=VGroup(*[system_icon(k,x+dx,y-.25,GREEN).scale(.76) for dx in (.65,1.75)])
        pressure=Arrow([x-2.2,y+.25,0],[x-1.6,y-.05,0],color=RED,buff=0,stroke_width=3,tip_length=.15)
        panel=VGroup(frame,names,s,r)
        panel.s,panel.r,panel.children,panel.pressure=s,r,children,pressure
        g.panels.append(panel);g.add(panel)
    return g


def pathogen(x,y,c=BLUE):
    body=Circle(.55,color=TEXT,stroke_width=3,fill_color=BG,fill_opacity=1).move_to([x,y,0])
    pegs=VGroup()
    for a in np.arange(0,TAU,TAU/8):
        d=np.array([np.cos(a),np.sin(a),0])
        pegs.add(Line(np.array([x,y,0])+d*.55,np.array([x,y,0])+d*.78,color=c,stroke_width=5))
    return VGroup(body,pegs)


def antibody(x,y):
    # Fork faces down: two tips flank the top peg, above the particle membrane.
    return VGroup(Line([x+.18,y+.95,0],[x+.18,y+.52,0],color=RED,stroke_width=5),
                  Line([x+.18,y+.52,0],[x,y+.28,0],color=RED,stroke_width=5),
                  Line([x+.18,y+.52,0],[x+.36,y+.28,0],color=RED,stroke_width=5))


def hosts():
    # Bat-like mammal and human: species are generic, not a specific transmission claim.
    bat=Polygon(*[[x,y,0] for x,y in [(-1.8,.5),(-1.25,.35),(-.8,-.05),(-.4,.05),(-.2,-.5),(0,-.65),(.2,-.5),(.4,.05),(.8,-.05),(1.25,.35),(1.8,.5),(.8,1.05),(.25,.65),(.16,1.1),(0,.88),(-.16,1.1),(-.25,.65),(-.8,1.05)]],color=TEXT,fill_color=TEXT,fill_opacity=1).move_to([-3.9,.8,0])
    head=Circle(.38,color=TEXT,fill_color=TEXT,fill_opacity=1).move_to([3.9,1.75,0])
    torso=Polygon(*[[x+3.9,y,0] for x,y in [(-.5,1.15),(.5,1.15),(.82,.12),(.55,0),(.34,.7),(.3,-.2),(.65,-1.05),(.25,-1.2),(0,-.45),(-.25,-1.2),(-.65,-1.05),(-.3,-.2),(-.34,.7),(-.55,0),(-.82,.12)]],color=TEXT,fill_color=TEXT,fill_opacity=1)
    return VGroup(bat,label("host species A",-3.9,-1.62,28)),VGroup(head,torso,label("host species B",3.9,-1.62,28))


def flask(x,y,color=TEXT):
    # Glass vessel outline: neck and triangular lower chamber, no molecule drawing.
    points=[[-.19,.65,0],[-.19,.2,0],[-.52,-.6,0],[.52,-.6,0],[.19,.2,0],[.19,.65,0]]
    outline=VMobject(color=color,stroke_width=3).set_points_as_corners(points)
    liquid=Polygon([-.36,-.25,0],[-.5,-.57,0],[.5,-.57,0],[.36,-.25,0],
                   stroke_width=0,fill_color=BLUE,fill_opacity=.3)
    return VGroup(outline,liquid).stretch(.78,0).move_to([x,y,0])


def flasks(compact=False):
    xs=np.linspace(-5.5,-.5,6);ys=(1.8,-.05)
    g=VGroup(*[flask(x,y) for y in ys for x in xs])
    if compact:g.scale(.68).move_to([3.05,.55,0])
    return g


def trends():
    """Explicit ordinal model, not fitted data: b=1/(1+t), n=t, 0<=t<=1.

    Only directions are encoded, with no numeric y ticks. The lesson supplies no
    measured curve; these functions illustrate decline and steady accumulation.
    """
    g=VGroup(label("schematic trends",3.25,2.82,28),label("ancestral-rate lines",3.25,2.4,26))
    for y0,y1 in ((.62,1.78),(-1.45,-.25)):
        g.add(Line([.75,y1,0],[.75,y0,0],color=TEXT),Arrow([.75,y0,0],[5.85,y0,0],buff=0,color=TEXT,tip_length=.12))
    t=np.linspace(0,1,80)
    down=VMobject(color=GREEN,stroke_width=4).set_points_as_corners([[.95+4.6*z,.76+1.0*(2/(1+z)-1),0] for z in t])
    up=VMobject(color=TEXT,stroke_width=4).set_points_as_corners([[.95+4.6*z,-1.32+.87*z,0] for z in t])
    g.beneficial=VGroup(down,label("beneficial share ↓",3.3,2.02,27,GREEN),label("fitness rises →",3.3,.28,26))
    g.neutral=VGroup(up,label("neutral mutations",3.3,-.13,27),label("generations →",3.3,-1.83,26))
    return g


def elephant(x,y,tusks=False,c=TEXT):
    # A single opaque perimeter avoids translucent component intersections.
    pts=[(-1.15,.12),(-1.0,.55),(-.55,.73),(.3,.7),(.68,.55),(.95,.68),(1.25,.45),(1.3,-.18),(1.48,-.53),(1.34,-.68),(1.1,-.52),(.98,-.05),(.7,-.15),(.65,-.87),(.35,-.87),(.3,-.23),(-.5,-.23),(-.62,-.87),(-.9,-.87),(-.88,-.2),(-1.13,-.05)]
    body=Polygon(*[[a+x,b+y,0] for a,b in pts],color=c,fill_color=c,fill_opacity=1,stroke_width=2)
    g=VGroup(body,Dot([x+1.08,y+.4,0],radius=.035,color=BG))
    if tusks:
        tusk=VMobject(color=TEXT,stroke_width=4).set_points_as_corners([[x+1.28,y+.15,0],[x+1.56,y+.18,0],[x+1.7,y+.36,0]])
        g.add(tusk)
    return g


def fossil_layers():
    g=VGroup(label("fossil strata",-3.2,2.95,30),label("millions of years",-3.2,-1.8,28))
    for j,y in enumerate((2.12,.77,-.58)):
        g.add(Rectangle(width=5.5,height=1.25,color=TEXT,stroke_width=1.3,fill_color=TEXT,fill_opacity=.06+.025*j).move_to([-3.2,y,0]))
    # Fern, fish skeleton and coiled shell are fossil cartoons, not molecules.
    fern=VGroup(Line([-3.9,1.65,0],[-3.9,2.58,0],color=TEXT,stroke_width=3))
    for y in np.linspace(1.8,2.4,5):
        for side in (-1,1): fern.add(Line([-3.9,y,0],[-3.9+side*.55,y+.18,0],color=TEXT,stroke_width=3))
    fish=VGroup(Line([-4.45,.77,0],[-2.3,.77,0],color=TEXT,stroke_width=4),Polygon([-4.45,.77,0],[-4.95,1.18,0],[-4.95,.36,0],color=TEXT),Circle(.25,color=TEXT).move_to([-2.25,.77,0]))
    for x in np.linspace(-4.15,-2.75,6): fish.add(Line([x-.14,1.11,0],[x,.77,0],color=TEXT),Line([x,.77,0],[x-.14,.43,0],color=TEXT))
    t=np.linspace(0,4*PI,160); r=.04+.043*t
    shell=VMobject(color=TEXT,stroke_width=3).set_points_as_corners([[-3.45+a*np.cos(b),-.58+a*np.sin(b),0] for a,b in zip(r,t)])
    g.fossils=VGroup(fern,fish,shell);g.add(g.fossils)
    return g


def package_tree():
    # Chapter 1's concept colours and a shared eukaryotic root (unscaled topology).
    root=[.7,-.65,0]; fork=[1.45,.05,0]
    g=VGroup(Line(root,fork,color=TEXT,stroke_width=3))
    for y in (.65,1.25,1.85):
        g.add(Line(fork,[2.9,y,0],color=TEXT,stroke_width=3),Ellipse(width=.42,height=.55,color=TEXT).move_to([3.15,y,0]))
    for j,c in enumerate((TEAL,PURPLE,GOLD)):
        g.add(RoundedRectangle(width=.38,height=.25,corner_radius=.07,color=c,fill_color=c,fill_opacity=.5).move_to([.45+j*.47,-1.05,0]))
    return g


class S00Title(TitleCard):
    TITLE = TITLE
    LESSON = LESSON
    def construct(self):
        p=plate();pop=strip();self.add(p,pop,breathe(p.cells))
        card=stamp(self.TITLE,0,.6,TEXT,44)
        lesson=label(self.LESSON,0,-2.13,25)
        self.add(card,lesson,heading("schematic MEGA-plate"))
        self.wait(self.narration_s)


class S01Question(SpokenScene):
    def construct(self):
        p=plate();pop=strip();self.add(p,pop,plate_notes(),breathe(p.cells))
        self.at("Common ancestry")
        top=heading("Evolution You Can Watch")
        self.add(top)
        self.at("Evolution also unfolds in days")
        wild=VGroup(stamp("wild-type E. coli",-3.45,1.9,BLUE,30),
                    Arrow([-4.55,1.48,0],[-5.25,1.48,0],buff=0,color=BLUE,tip_length=.12))
        self.play(FadeIn(wild),run_time=.5)
        self.at("How fast can bacteria")
        self.play(FadeOut(wild),run_time=.25)
        q=stamp("How fast to 3,000× MIC?",0,.7,TEXT,40)
        self.play(FadeIn(q),run_time=.5)
        self.at("the stopping dose")
        self.play(FadeIn(label("MIC: lowest dose stopping normal growth",0,-2.27,25)),run_time=.45)
        self.finish()


class S02Advance(SpokenScene):
    def construct(self):
        p=plate();pop=strip();counter=heading("Day 0")
        self.add(p,pop,plate_notes(),counter,breathe(p.cells))
        self.at("seeded bacteria")
        self.play(*[c.animate.shift(RIGHT*(.6 if c.get_x()<0 else -.6)) for c in p.cells],run_time=.8)
        self.at("At every border")
        stops=VGroup(*[Line([s*4.55,-1.3,0],[s*4.55,2.5,0],color=BLUE,stroke_width=5) for s in (-1,1)])
        self.play(Create(stops),run_time=.55)
        self.at("growth stalled")
        self.play(Indicate(stops,color=BLUE,scale_factor=1.02),run_time=.5)
        self.at("Then resistant mutants")
        sparks=VGroup(*[Dot([s*4.55,-.2,0],radius=.12,color=GREEN) for s in (-1,1)])
        self.play(FadeIn(sparks),FadeOut(stops),run_time=.4)
        self.at("Enter the next band")
        for i,day in enumerate((2,4,7,10)):
            fans=VGroup(fan(i,-1),fan(i,1))
            self.play(LaggedStart(*[GrowFromPoint(f,[(-4.55+i*1.3) if s==-1 else (4.55-i*1.3),0,0]) for f,s in zip(fans,(-1,1))],lag_ratio=.1),
                      Transform(counter,heading(f"Day {day}")),Transform(pop,strip(.12+.2*i)),run_time=.66)
            if i<3:self.wait(.12)
        self.at("In about ten days")
        self.play(Transform(counter,heading("About 10 days")),run_time=.35)
        self.at("descendants crossed")
        tag=stamp("centre mutants: ~10,000× MIC",0,-.9,TEXT,28)
        self.play(FadeIn(tag),run_time=.45)
        self.finish()


class S03Ladder(SpokenScene):
    def construct(self):
        p=plate(front=True);pop=strip(.035);self.add(p,pop,heading("The middle bands matter · schematic"))
        self.at("On a plate jumping straight")
        self.play(FadeOut(p),run_time=.35)
        left=Rectangle(width=4,height=3.65,color=TEXT,fill_color=BG,fill_opacity=1).move_to([-3.9,.65,0])
        right=Rectangle(width=7.7,height=3.65,color=RED,fill_color=RED,fill_opacity=.23).move_to([1.95,.65,0])
        cells=VGroup(*[rod(-2.2,y) for y in np.linspace(-.7,2,7)])
        comparison=VGroup(left,right,cells,label("0× MIC",-4,2.9,28),label("3,000× MIC",2,2.9,28))
        self.play(FadeIn(comparison),run_time=.45)
        self.at("bacteria could not adapt")
        halt=stamp("no middle bands → no adaptation",0,-2.05,TEXT,30)
        self.play(FadeIn(halt),run_time=.5)
        self.at("Resistance mutations arise")
        self.play(FadeOut(comparison),FadeOut(halt),run_time=.35)
        frame=RoundedRectangle(width=11.7,height=3.5,corner_radius=.15,color=TEXT).move_to([0,.65,0])
        title=label("conceptual model, not the plate",0,2.8,26)
        blues=VGroup(*[rod(x,y,BLUE,.5) for x,y in [(-4,1.5),(-2,1.5),(0,1.5),(2,1.5),(4,1.5),(-4,-.1),(-2,-.1),(0,-.1),(2,-.1)]])
        greens=VGroup(rod(-3,.7,GREEN,.55),rod(3,.7,GREEN,.55))
        self.play(FadeIn(frame),FadeIn(title),FadeIn(blues),FadeIn(greens),run_time=.6)
        self.at("without regard to need")
        random=label("random variants, before selection",0,-1.46,27,GREEN)
        self.play(FadeIn(random),run_time=.4)
        self.at("The drug removes susceptible cells")
        wash=Rectangle(width=11.6,height=3.4,stroke_width=0,fill_color=RED,fill_opacity=.12).move_to([0,.65,0])
        self.play(FadeIn(wash),FadeOut(blues),
                  Transform(random,label("drug selects existing variants",0,-1.46,27,GREEN)),run_time=.9)
        self.at("giving random resistant variants")
        children=VGroup(*[rod(x,y,GREEN,.5) for x,y in [(-4.3,.9),(-3.8,-.45),(-2.2,1.6),(-1.5,.35),(1.6,1.6),(2.1,-.45),(4.25,1.0),(4.5,-.4)]])
        self.play(*[TransformFromCopy(greens[0 if i<4 else 1],c) for i,c in enumerate(children)],Transform(pop,strip(.96)),run_time=1.1)
        self.add(label("fitness = reproductive success",0,-2.02,27),
                 label("resistance belongs to bacteria, not the host",0,-2.43,26))
        self.at("more surviving offspring")

        self.finish()


class S04TrappedQ(SpokenScene):
    def construct(self):
        g=border_frame();self.add(g,strip(.6))
        self.at("Watch the advancing edge closely")
        self.play(Indicate(g.leading,color=GREEN,scale_factor=1.04),run_time=.7)
        self.at("Will the first bacteria")
        self.play(FadeIn(label("Predict: do the most resistant mutants\nalways enter first?",0,-2.05,34)),run_time=.5)
        self.finish()


class S05Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        g=border_frame(question=True);self.add(g,strip(.6),breathe(g.leading))
        ring=Circle(.4,color=TEXT,stroke_width=4).move_to([5.45,1.6,0])
        timer=label("5",5.45,1.6,28)
        self.add(ring,timer)
        for n in range(5,0,-1):
            timer.become(label(str(n),5.45,1.6,28))
            self.play(Transform(ring,Arc(radius=.4,start_angle=PI/2,angle=-TAU*max(.001,(n-1)/5),color=TEXT,stroke_width=4).move_arc_center_to([5.45,1.6,0])),run_time=1,rate_func=linear)


class S06TrappedReveal(SpokenScene):
    def construct(self):
        g=border_frame(question=True);pop=strip(.6);self.add(g,pop)
        self.at("Not necessarily")
        self.play(FadeOut(g.question),run_time=.4)
        result=label("position + resistance both matter",0,-2.05,32)
        self.at("Position matters")
        self.play(FadeIn(result),run_time=.5)
        self.at("Highly resistant mutants behind")
        self.play(g.orange.animate.shift(RIGHT*.25),run_time=.65)
        self.at("can be trapped")
        self.play(g.orange.animate.shift(LEFT*.25),run_time=.5)
        trap=stamp("trapped",-2.5,1.7,ORANGE,28)
        self.play(FadeIn(trap),run_time=.4)
        self.at("Less resistant lineages")
        advance=Polygon([.1,-.4,0],[3,-1.2,0],[3,1.9,0],[.1,1,0],color=GREEN,fill_color=GREEN,fill_opacity=.42)
        self.play(GrowFromPoint(advance,[.2,.3,0]),Transform(pop,strip(.77)),run_time=.9)
        self.finish()


class S07Followup(SpokenScene):
    def construct(self):
        g=border_frame();self.add(g,strip(.6))
        self.at("Stalling alone")
        caveat=stamp("stalling alone ≠ proof of blocking",0,-2.08,TEXT,29)
        self.play(FadeIn(caveat),run_time=.5)
        self.at("To test blocking fairly")
        self.play(FadeOut(g),FadeOut(caveat),run_time=.4)
        test=followup();self.play(FadeIn(test),run_time=.65)
        self.at("change one variable")
        variable=label("One variable: sensitive layer present / absent",0,-2.12,27)
        self.play(FadeIn(variable),run_time=.5)
        self.at("Place the mutant at the same distance")
        self.play(Indicate(test.layers,color=BLUE,scale_factor=1.02),run_time=.65)
        self.at("with or without",lead=.6)
        self.play(FadeIn(test.check),run_time=.5)
        self.play(FadeOut(variable),run_time=.2)
        self.play(FadeIn(VGroup(label("Same dose, agar, temperature, density",0,-2.05,26),
                              label("Measure time to enter",0,-2.44,26))),run_time=.4)
        self.finish()


class S08Bars(SpokenScene):
    def construct(self):
        pop=strip(SHARES[0])
        crowd=VGroup(*[rod(x,y,BLUE,.52) for y in (-.3,.5,1.25) for x in np.linspace(-4.8,4.8,13)])
        crowd.add(rod(5.35,.5,GREEN,.52))
        crowd_note=label("schematic crowd · symbols are not counts",0,-1.13,26)
        self.add(pop,heading("Repeated selection"),crowd,crowd_note)
        self.at("How fast does repeated selection")
        # The carried strip expands upward while the population is already visible.
        b0=bar(0,2.55)
        self.play(TransformFromCopy(pop[:2],b0[:2]),FadeIn(b0[2:]),run_time=.8)
        self.add(label("computed · invented numbers",0,3.02,26))
        self.at("Start with a tiny resistant fraction")
        start=T("1 R per 1,000,000 S",size=30,t2c={"R":GREEN,"S":BLUE}).move_to([0,1.8,0])
        self.play(FadeIn(start),run_time=.5)
        self.at("Each exposure clears")
        self.play(FadeOut(start),FadeOut(crowd),FadeOut(crowd_note),run_time=.3)
        rule=T("Each exposure: S × 0.001 · R spared · equal regrowth",size=26,t2c={"S":BLUE,"R":GREEN}).move_to([0,-1.3,0])
        formula=T("resistant share = R / (R + S)",size=30,
                  t2c={"R":GREEN,"S":BLUE}).move_to([0,-.68,0])
        self.play(FadeIn(rule),FadeIn(formula),run_time=.6)
        b1=bar(1,1.78);self.play(FadeIn(b1),Transform(pop,strip(SHARES[1])),run_time=.55)
        self.at("At first",lead=3.2)
        self.play(Indicate(b1[3],color=GREEN,scale_factor=1.05),run_time=.5)
        self.play(FadeIn(bar(2,1.01)),Transform(pop,strip(SHARES[2])),run_time=.65)
        self.wait(2.5)
        self.play(FadeIn(bar(3,.24)),Transform(pop,strip(SHARES[3])),
                  FadeIn(T("divide by total, not S",size=27,t2c={"S":BLUE}).move_to([0,-2.03,0])),run_time=.65)
        self.add(label("Endpoint hairlines enlarged for visibility",0,-2.42,26))
        self.finish()


class S09Systems(SpokenScene):
    def construct(self):
        g=systems();pop=strip(.08)
        first=g.panels[0];home=first.copy();first.scale(1.7).move_to([0,.65,0])
        self.add(pop,g[0],first)
        self.at("Pesticides select")
        # Preserve positions of the same first-panel organisms during the zoom.
        # Rebuild the enlarged additions around the enlarged panel centre.
        pressure=Arrow([-3.7,1.2,0],[-2.8,.3,0],color=RED,buff=0)
        kids=VGroup(insect(1.1,.1,GREEN),insect(2.9,.1,GREEN))
        self.play(FadeIn(pressure),FadeOut(first.s),*[GrowFromCenter(c) for c in kids],Transform(pop,strip(.3)),run_time=.8)
        self.at("Herbicides select",lead=.9)
        home.remove(home.s);home.add(home.children)
        self.play(FadeOut(first),FadeOut(pressure),FadeOut(kids),FadeIn(home),FadeIn(g.panels[1]),run_time=.6)
        p=g.panels[1]
        self.play(FadeIn(p.pressure),FadeOut(p.s),*[GrowFromCenter(c) for c in p.children],Transform(pop,strip(.5)),run_time=.8)
        self.at("Chemotherapy drugs",lead=.6)
        p=g.panels[2];self.play(FadeIn(p),run_time=.4)
        self.play(FadeIn(p.pressure),FadeOut(p.s),*[GrowFromCenter(c) for c in p.children],Transform(pop,strip(.72)),run_time=.8)
        self.at("Whenever a chemical removes",lead=.6)
        p=g.panels[3];self.play(FadeIn(p),run_time=.4)
        self.play(FadeIn(p.pressure),FadeOut(p.s),*[GrowFromCenter(c) for c in p.children],Transform(pop,strip(.88)),run_time=.8)
        self.at("surviving heritable variants")
        self.play(Transform(pop,strip(.98)),run_time=1.1)
        self.finish()


class S10Pathogens(SpokenScene):
    def construct(self):
        pop=strip(.2);self.add(pop,heading("Pathogens · schematic"))
        blues=VGroup(*[pathogen(x,y) for x,y in [(-4.5,.9),(-1.8,-.55),(4.6,.9)]])
        green=pathogen(.5,.9,GREEN)
        self.add(blues[0])
        self.at("Pathogens evolve")
        self.play(FadeIn(green),run_time=.5)
        self.at("Huge populations and short generations")
        self.play(FadeIn(blues[1:]),run_time=.8)
        self.at("Variants with altered surface proteins")
        protein=label("surface protein variants",0,2.85,28)
        # Top peg ends at centre+.78. Fork tips straddle that endpoint;
        # stem remains outside, with neither arm crossing the circular body.
        abs=VGroup(*[antibody(p.get_x(),p.get_y()+.5) for p in blues])
        self.play(FadeIn(abs),FadeIn(protein),run_time=.5)
        self.at("can escape host antibodies")
        self.play(FadeOut(blues),FadeOut(abs),green.animate.shift(RIGHT*.65),run_time=.75)
        descendants=VGroup(*[pathogen(x,y,GREEN) for x,y in [(-3.8,.8),(-1.15,-.6),(3.9,-.55)]])
        self.play(*[TransformFromCopy(green,c) for c in descendants],Transform(pop,strip(.96)),run_time=.85)
        self.at("seasonal flu vaccines",lead=.5)
        update=label("immune escape → updated flu vaccines",0,-1.98,29)
        self.play(FadeIn(update),run_time=.5)
        self.at("A variant that spreads",lead=.9)
        self.play(*[FadeOut(m) for m in (green,descendants,protein,update)],run_time=.3)
        a,b=hosts()
        jump=Arrow([-2,.7,0],[2.65,.7,0],buff=0,color=ORANGE,stroke_width=5)
        traveller=pathogen(-1.55,1.5,GREEN).scale(.45)
        caption=label("emergent disease: new host or rapid spread",0,-2.27,28,ORANGE)
        self.play(FadeIn(a),FadeIn(b),GrowArrow(jump),FadeIn(traveller),FadeIn(caption),run_time=.6)
        self.play(traveller.animate.move_to([3.9,.75,0]),run_time=1.4)
        self.finish()


class S11Flasks(SpokenScene):
    def construct(self):
        pop=strip(.55);fs=flasks();tr=trends()
        fs.shift(RIGHT*3)
        cite=label("Tenaillon, Lenski et al., 2016 · Blount et al., 2008",0,-2.38,26)
        self.add(pop,heading("Evolution without a drug · schematic"),fs,cite)
        self.at("Twelve initially identical")
        info=label("12 E. coli lines · steady medium",0,-1.1,28)
        self.play(FadeIn(info),run_time=.5)
        self.at("across")
        nums=label("264 genomes · 50,000 generations",0,-1.61,28)
        self.play(FadeIn(nums),run_time=.5)
        self.at("In ancestral rate lines",lead=.7)
        self.play(FadeOut(info),FadeOut(nums),run_time=.25)
        self.play(fs.animate.shift(LEFT*3),
                  FadeIn(label("12 E. coli lines",-3,-1.04,26)),
                  FadeIn(label("264 genomes · 50,000 generations",-3,-1.51,26)),
                  FadeIn(tr),FadeIn(tr.beneficial),run_time=.7)
        self.at("That share declined")
        self.play(ShowPassingFlash(tr.beneficial[0].copy().set_stroke(width=7)),run_time=.6)
        self.at("while neutral mutations")
        self.play(FadeIn(tr.neutral),run_time=.6)
        self.at("One flask even evolved",lead=1.5)
        self.play(fs[7][0].animate.set_color(GOLD),fs[7][1].animate.set_fill(GOLD,.5),run_time=.45)
        self.play(FadeIn(label("1 of 12: citrate use by ~gen 31,500",-3,-1.96,26,GOLD)),run_time=.4)
        self.finish()


class S12AllLifeOngoing(SpokenScene):
    def construct(self):
        self.add(strip(.7),heading("Evolution continues · schematic"))
        strata=fossil_layers().move_to([0,.35,0])
        strata[0].move_to([0,2.98,0])
        self.add(strata)
        self.at("Fossils record continuous change")
        self.play(LaggedStart(*[Indicate(f,color=TEXT,scale_factor=1.04) for f in strata.fossils],lag_ratio=.4),run_time=1.3)
        self.at("Ivory poaching favored",lead=.5)
        target=fossil_layers().scale(.65).move_to([-3.3,1.45,0])
        for m in target.get_family():
            if isinstance(m,Text):m.scale(1/.65)
        target[0].move_to([-3.3,3.13,0]);target[1].move_to([-3.3,-.06,0])
        tusked=elephant(-4.75,-1.3,True).scale(.8)
        tuskless=elephant(-1.9,-1.3,False,GREEN).scale(.8)
        self.play(Transform(strata,target),FadeIn(tusked),FadeIn(tuskless),run_time=.65)
        self.at("tuskless female elephants")
        self.play(tusked.animate.set_opacity(.25),run_time=.6)
        self.add(label("tuskless females · decades",-3.2,-2.4,26,GREEN))
        self.at("Every living species keeps evolving",lead=.5)
        # Shift the evidence column left; right column fills with a large tree and tray.
        tree=package_tree().scale(.75).move_to([1.45,1.45,0])
        mini=plate(front=True,compact=True).set_width(3.4).move_to([4.7,1.4,0])
        arc=ArcBetweenPoints([1.4,.15,0],[4.65,.15,0],angle=PI/2,color=TEXT,stroke_width=2)
        link=label("same process,\ntwo time scales",3.1,-1.05,28)
        self.play(FadeIn(tree),FadeIn(mini),Create(arc),FadeIn(link),run_time=.7)
        self.add(label("inherited cell package",2.7,3,26),label("10 days",4.7,.38,28))
        self.finish()


class S13Idea(SpokenScene):
    def construct(self):
        p=plate(front=True,compact=True);fs=flasks(compact=True);pop=strip(.12)
        self.add(p,fs,pop,heading("Evolution never stops"),label("Day 10",-3,2.5,30),label("12 lines",3,2.5,30),label("schematic",0,-1.25,22))
        self.at("So hold this guiding idea")
        self.play(ShowPassingFlash(SurroundingRectangle(p,buff=.12,color=TEXT)),run_time=.6)
        self.at("Evolution never stops")
        self.play(Indicate(fs,color=TEXT,scale_factor=1.02),run_time=.6)
        self.at("Whenever a pressure removes susceptible members")
        line=label("susceptible removed → surviving variants",0,-1.72,31)
        self.play(FadeIn(line),Transform(pop,strip(.6)),run_time=.8)
        self.at("surviving heritable variants multiply")
        self.play(Transform(pop,strip(.999)),
                  FadeIn(label("become the population",0,-2.23,31,GREEN)),run_time=.8)
        self.finish()


class S14End(EndCard):
    LINE = "Surviving heritable variants can become\nmore common under selection."
