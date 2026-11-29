"""Chapter 2: carried botanical bench, simulated means and qualitative binding.

Bar and error-cap coordinates are affine transforms of CHAPTERS.md's six
(mean, 2 SE) pairs. All organisms, gas particles and receptors are schematic.
No quantitative binding scale is implied by the qualitative yeast meters.
"""
from bp_style import *

ORANGE = "#F29E4C"
PURPLE = "#B58AE6"
DIM = "#58606E"
DATA = ((13.8, 1.1), (4.1, .5), (13.7, .8), (13.3, .6), (14.1, .9), (13.4, .6))
BAR_X = (-.35, .85, 2.15, 3.35, 4.65, 5.85)


def label(s, x, y, size=28, color=TEXT):
    return T(s, size=size, color=color, line_spacing=.8).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    box = RoundedRectangle(width=t.width+.5, height=t.height+.35,
                           corner_radius=.13, color=color, fill_color=BG,
                           fill_opacity=1, stroke_width=2).move_to(t)
    return VGroup(box, t)


def fracture(x, y, h=.7):
    return VMobject(color=RED, stroke_width=6).set_points_as_corners(
        [[x-.16,y+h/2,0],[x+.12,y+.1,0],[x-.1,y-.09,0],[x+.16,y-h/2,0]])


def seedling(x, base=-1.9, height=3.0, color=GREEN):
    top = base+height
    stem = Line([x,base,0],[x,top-.2,0],color=color,stroke_width=8)
    hook = Arc(radius=.23,start_angle=0,angle=PI,color=color,stroke_width=8)
    hook.move_to([x-.23,top-.2,0])
    tip = Ellipse(width=.32,height=.17,color=color,fill_color=color,fill_opacity=.6)
    tip.move_to([x-.46,top-.26,0])
    roots = VGroup(*[Line([x,base,0],[x+dx,base-.22,0],color=color,stroke_width=3)
                    for dx in (-.24,.04,.24)])
    return VGroup(stem,hook,tip,roots)


def gas(x, dense=False, moving=True, width=1.15, low=-1.45, high=1.75):
    dots = VGroup()
    n = 24 if dense else 7
    for j in range(n):
        lane = ((j*7)%13)/12
        phase = ((j*11)%29)/29
        d = Dot([x-width/2+lane*width,low+(high-low)*phase,0],
                radius=.043 if dense else .052,color=GOLD).set_opacity(.65)
        d.phase = phase
        if moving:
            def drift(m,dt,lane=lane):
                m.phase=(m.phase+dt*.045)%1
                m.move_to([x-width/2+lane*width,low+(high-low)*m.phase,0])
            d.add_updater(drift)
        dots.add(d)
    return dots


class Bench:
    """Stable left third. Chambers, ground and organism positions never drift."""
    def __init__(self, mode="pair", dense=False, moving=True, tomato=False):
        self.head = label("seedlings · schematic",-4.75,3.35,24)
        self.ground = Line([-6.45,-2.15,0],[-3.05,-2.15,0],color=TEXT,stroke_width=3)
        xs = (-5.65,-3.95)
        self.glass = VGroup(*[RoundedRectangle(width=1.5,height=4.45,corner_radius=.18,
                              color=TEXT,stroke_width=1.5,stroke_opacity=.55)
                              .move_to([x,.05,0]) for x in xs])
        self.plants = VGroup(seedling(xs[0],height=3.55),
                              seedling(xs[1],height=1.25,color=GREEN))
        self.gases = VGroup(gas(xs[1],dense,moving))
        self.names = VGroup(label("air",xs[0],2.65,25),label("ethylene",xs[1],2.65,25,GOLD))
        self.bottom = label("normal",-4.75,-2.65,27,GREEN)
        if mode in ("mutant","prediction"):
            # Both genotypes share the same ethylene atmosphere.
            self.glass = VGroup(RoundedRectangle(width=3.25,height=4.45,corner_radius=.18,
                                  color=TEXT,stroke_width=1.5,stroke_opacity=.55)
                                  .move_to([-4.75,.05,0]))
            self.plants = VGroup(seedling(-5.65,height=1.25),seedling(-3.95,height=3.55,color=RED))
            self.gases=VGroup(gas(-4.75,dense,moving,width=2.8))
            self.names=VGroup(label("10× ethylene" if dense else "ethylene",-4.75,2.65,27,GOLD))
            self.bottom=VGroup(label("normal",-5.65,-2.65,24,GREEN),label("mutant",-3.95,-2.65,24,RED))
        elif mode=="recap":
            self.glass=VGroup(RoundedRectangle(width=3.25,height=4.45,corner_radius=.18,
                                color=TEXT,stroke_width=1.5,stroke_opacity=.55).move_to([-4.75,.05,0]))
            self.plants=VGroup(seedling(-5.65,height=1.25),seedling(-4.75,height=3.55,color=RED),
                                seedling(-3.55,height=3.55,color=PURPLE))
            self.gases=VGroup(gas(-4.75,moving=moving,width=2.8))
            self.names=VGroup(label("ethylene",-4.75,2.65,27,GOLD))
            self.bottom=VGroup(label("normal",-5.85,-2.65,22,GREEN),label("mutant",-4.75,-3.12,22,RED),
                                label("blocker",-3.55,-2.65,22,PURPLE))
        self.tomato = VGroup(Circle(.3,color=GOLD,fill_color=GOLD,fill_opacity=.6),
                             Line([0,.26,0],[0,.44,0],color=GREEN,stroke_width=4)).move_to([-4.8,-1.7,0])
        self.all=VGroup(self.head,self.ground,self.glass,self.gases,self.plants,self.names,self.bottom)
        if tomato:
            self.all.add(self.tomato)


class HeightChart:
    def __init__(self, count=2, predict=False, compact=False):
        self.y0,self.scale=(-.1,.13) if compact else (-1.8,.25)
        self.axes=VGroup(Line([-1.2,self.y0,0],[3.95 if predict else 6.4,self.y0,0],color=TEXT,stroke_width=2),
                         Line([-1.2,self.y0,0],[-1.2,self.y(16),0],color=TEXT,stroke_width=2))
        for v in (0,4,8,12,16):
            y=self.y(v)
            self.axes.add(Line([-1.3,y,0],[-1.2,y,0],color=TEXT),label(str(v),-1.63,y,22))
        self.title=label("stem length (mm)",2.5,3.45,30)
        self.tag=label("simulated data (n = 20 per group); ± 2 SE",2.5,2.95,22)
        self.bars,self.errors,self.values,self.conditions=VGroup(),VGroup(),VGroup(),VGroup()
        for i,(mean,e) in enumerate(DATA):
            x=BAR_X[i]; c=(GREEN,GREEN,RED,RED,PURPLE,PURPLE)[i]
            bar=Rectangle(width=.7,height=mean*self.scale,color=c,fill_color=c,fill_opacity=.65,stroke_width=2)
            bar.move_to([x,self.y0+mean*self.scale/2,0])
            error=VGroup(Line([x,self.y(mean-e),0],[x,self.y(mean+e),0],color=TEXT,stroke_width=3),
                         *[Line([x-.19,self.y(v),0],[x+.19,self.y(v),0],color=TEXT,stroke_width=3)
                           for v in (mean-e,mean+e)])
            self.bars.add(bar);self.errors.add(error)
            self.values.add(label(f"{mean:.1f}\n± {e:.1f}",x,self.y(mean+e)+.5,22))
            self.conditions.add(label("air" if i%2==0 else "ethylene",x,-.5 if compact else -2.2,22))
        self.groups=VGroup(label("Normal",.25,-2.8,26,GREEN),label("Mutant",2.75,-2.8,26,RED),
                           label("Normal +\nblocker",5.25,-2.95,24,PURPLE))
        if predict:
            self.groups[:2].shift(UP*.2)
        if compact:
            for g in self.groups: g.set_y(-1.05)
        self.all=VGroup(self.axes,self.title,self.tag)
        for i in range(count):
            self.all.add(self.bars[i],self.errors[i],self.values[i],self.conditions[i])
        for i in range((count+1)//2): self.all.add(self.groups[i])

    def y(self,v): return self.y0+self.scale*v

    def gap(self):
        # Exact interval endpoints: normal ethylene high to normal air low.
        a,b=self.y(DATA[1][0]+DATA[1][1]),self.y(DATA[0][0]-DATA[0][1])
        return VGroup(Line([1.4,a,0],[1.4,b,0],color=TEXT,stroke_width=3),
                      Line([1.25,a,0],[1.55,a,0],color=TEXT),Line([1.25,b,0],[1.55,b,0],color=TEXT))

    def overlap(self, pair=1):
        a,b=DATA[2*pair:2*pair+2]
        low=max(a[0]-a[1],b[0]-b[1]); high=min(a[0]+a[1],b[0]+b[1])
        band=Rectangle(width=1.8,height=(high-low)*self.scale,stroke_width=0,
                       fill_color=TEXT,fill_opacity=.15).move_to([(BAR_X[2*pair]+BAR_X[2*pair+1])/2,self.y((low+high)/2),0])
        return band


def hypothetical():
    return VGroup(seedling(5.55,base=-1.3,height=2.9,color=RED),
                  gas(5.55,True,False,width=1.25,low=-1.1,high=1.9),
                  label("?",5.55,2.25,40),
                  label("hypothetical:\n10× ethylene;\nnot data",5.5,-2.35,22))


def prediction_world():
    bench=Bench("prediction",dense=True,moving=False)
    chart=HeightChart(4,predict=True)
    sketch=hypothetical()
    q=label("Predict: 10× more ethylene on the mutant.\nShort or tall?",0,-3.35,26)
    return bench,chart,sketch,q


class Assay:
    def __init__(self, results=False, compact=False, moving=True):
        self.xs=(-.25,2.45,5.15)
        self.head=label("yeast binding test",2.45,3.35,32)
        self.tag=label("Schaller & Bleecker, 1995; schematic",2.45,2.8,22)
        self.meters,self.fills,self.plates,self.genes,self.results,self.roles= [VGroup() for _ in range(6)]
        self.dots=VGroup()
        for i,x in enumerate(self.xs):
            c=(DIM,GREEN,RED)[i]
            # The 0/high states are qualitative; there are deliberately no ticks.
            y0,y1=(1.5,2.35) if compact else (.25,2.25)
            meter=VGroup(Line([x-.35,y0,0],[x-.35,y1,0],color=TEXT,stroke_width=2),
                         Line([x+.35,y0,0],[x+.35,y1,0],color=TEXT,stroke_width=2),
                         Line([x-.35,y0,0],[x+.35,y0,0],color=c,stroke_width=5))
            fill=Rectangle(width=.48,height=(y1-y0)*.85,stroke_width=0,fill_color=ORANGE,
                           fill_opacity=.85).move_to([x,y0+(y1-y0)*.85/2,0])
            py=1.0 if compact else -.85
            plate=VGroup(Ellipse(width=1.85,height=.65,color=c,fill_color=c,fill_opacity=.12),
                         *[Ellipse(width=.3,height=.38,color=c,fill_color=c,fill_opacity=.35)
                           .move_to([dx,dy,0]) for dx,dy in ((-.45,0),(0,.12),(.45,-.05))]).move_to([x,py,0])
            if i:
                plate.add(RoundedRectangle(width=.12,height=.3,corner_radius=.03,color=TEAL,
                                           fill_color=TEAL,fill_opacity=.7).move_to([x,py+.12,0]))
                if i==2: plate.add(fracture(x,py+.12,.3).set_stroke(width=3))
            self.meters.add(meter);self.fills.add(fill);self.plates.add(plate)
            gy=.15 if compact else -1.75
            self.genes.add(label(("no plant gene","normal plant gene","mutant plant gene")[i].replace(" plant "," plant\n"),x,gy,24,c if i else TEXT))
            self.results.add(label("binding detected" if i==1 else "none detected",x,-2.65,24,GREEN if i==1 else (RED if i==2 else TEXT)))
            self.roles.add(label(("negative control","positive control","test group")[i],x,-3.3,22,c if i else TEXT))
            for j in range(3):
                self.dots.add(Dot([x-.52+j*.5,py+.18,0],radius=.055,color=GOLD))
        self.all=VGroup(self.head,self.tag,self.meters,self.plates,self.genes)
        if results:
            self.all.add(self.fills[1],self.dots[3:6])
            if not compact: self.all.add(self.results,self.roles)


def pathway(y=-2.1, chemical=False):
    xs=(-.5,1.55,3.65,5.7)
    colors=(TEAL,ORANGE,BLUE,GREEN)
    names=("receptor","relay","off-switch","response")
    boxes=VGroup(*[RoundedRectangle(width=1.15,height=.62,corner_radius=.1,color=c,
                                    fill_color=c,fill_opacity=.2).move_to([x,y,0])
                   for x,c in zip(xs,colors)])
    arrows=VGroup(*[Arrow([xs[i]+.6,y,0],[xs[i+1]-.6,y,0],buff=.04,color=ORANGE,stroke_width=3)
                    for i in range(3)])
    labels=VGroup(*[label(s,x,y-.65,22,c) for s,x,c in zip(names,xs,colors)])
    g=VGroup(boxes,arrows,labels)
    if chemical:
        for x,s in zip(xs[:3],("drug","toxin","inhibitor")):
            g.add(Arrow([x,y+1,0],[x,y+.4,0],buff=.05,color=PURPLE,stroke_width=4),label(s,x,y+1.3,22,PURPLE))
    return g


def drug_receptor(x, active=False):
    membrane=VGroup(*[Line([x-1.45,y,0],[x+1.45,y,0],color=TEXT,stroke_width=2,stroke_opacity=.6)
                      for y in (.5,.8)])
    pocket=VGroup(Line([x-.45,1.7,0],[x-.45,.8,0],color=TEAL,stroke_width=9),
                  Line([x+.45,1.7,0],[x+.45,.8,0],color=TEAL,stroke_width=9),
                  Line([x-.45,.8,0],[x+.45,.8,0],color=TEAL,stroke_width=9))
    inner=Polygon([x-.25,.8,0],[x+.25,.8,0],[x+(.8 if active else .25),-.75,0],
                  [x+(.25 if active else -.25),-.75,0],color=ORANGE if active else TEAL,
                  fill_color=ORANGE if active else DIM,fill_opacity=.5,stroke_width=3)
    return VGroup(membrane,pocket,inner)


class S00Title(TitleCard):
    TITLE="A Plant That Ignores Its Hormone"
    LESSON="When a Signalling Pathway Changes"

    def construct(self):
        b=Bench(tomato=True)
        # Tomato sits inside the ethylene chamber, clear of both walls.
        b.tomato.scale(.8).move_to([-3.5,-1.72,0])
        self.add(b.all)
        title=label("A Plant That\nIgnores Its Hormone",2,1.1,46)
        lesson=label(self.LESSON,2,-.75,26)
        rule=Line([.3,-1.4,0],[3.7,-1.4,0],color=GOLD,stroke_width=4)
        self.play(FadeIn(title),FadeIn(lesson),Create(rule),run_time=.6)
        self.wait(1.4)


class S01Question(SpokenScene):
    def construct(self):
        b=Bench("mutant",tomato=True)
        # Mutant appears only as that sentence begins.
        b.plants[1].set_opacity(0);b.bottom[1].set_opacity(0)
        self.add(b.all)
        self.at("Ethylene gas")
        self.play(b.tomato[0].animate.set_fill(ORANGE,opacity=1).set_stroke(ORANGE),run_time=1.1)
        self.at("stay short")
        self.play(Indicate(b.plants[0],color=GREEN,scale_factor=1.07),run_time=.55)
        short=label("Normal: short\nin ethylene",2,1.5,38,GREEN)
        self.play(FadeIn(short),run_time=.4)
        self.at("Yet one mutant")
        self.play(b.plants[1].animate.set_opacity(1),run_time=.55)
        self.play(b.bottom[1].animate.set_opacity(1),FadeIn(label("Mutant: tall\nin ethylene",2,-.3,38,RED)),run_time=.4)
        self.at("How can biologists")
        self.play(FadeIn(label("How prove the mutant receptor\ncannot bind ethylene?",1.6,-2.6,34)),run_time=.5)
        self.finish()


class S02MutantStory(SpokenScene):
    def construct(self):
        self.add(Bench().all,label("Bleecker et al., 1988",2.4,3.35,28))
        # Three tissue cartoons, shown before their names.
        icons=VGroup(seedling(-.25,base=-.5,height=1.7),
                     VGroup(Ellipse(width=.7,height=.9,color=GREEN,fill_color=GREEN,fill_opacity=.3),
                            Line([0,-.3,0],[.45,-.7,0],color=GREEN,stroke_width=5)).move_to([2.45,.4,0]),
                     Ellipse(width=1.1,height=.6,color=GREEN,fill_color=GREEN,fill_opacity=.3).rotate(.6).move_to([5.15,.4,0]))
        self.at("isolated a mutant")
        self.play(FadeIn(icons),run_time=.7)
        self.at("across many tissues")
        self.play(icons.animate.set_color(RED),run_time=.55)
        self.at("Stems kept growing tall")
        self.play(FadeIn(label("stem\nelongation",-.25,-1.25,26,RED)),run_time=.4)
        self.at("germination")
        self.play(FadeIn(label("seed\ngermination",2.45,-1.1,26,RED)),run_time=.4)
        self.at("leaf aging")
        self.play(FadeIn(label("leaf ageing",5.15,-1.1,26,RED)),run_time=.4)
        self.at("Losing so many responses")
        r=RoundedRectangle(width=2.2,height=.8,corner_radius=.15,color=TEAL,fill_color=TEAL,fill_opacity=.2).move_to([2.45,2.0,0])
        lines=VGroup(Arrow([-.15,1.4,0],[1.7,1.62,0],buff=.05,color=TEXT,stroke_width=2),
                     Arrow([2.45,.95,0],[2.45,1.6,0],buff=.05,color=TEXT,stroke_width=2),
                     Arrow([5.0,.95,0],[3.2,1.62,0],buff=.05,color=TEXT,stroke_width=2))
        mark=label("?",2.45,2.0,30,TEAL)
        self.play(Create(lines),FadeIn(r),FadeIn(mark),run_time=.6)
        self.at("perhaps the receptor")
        self.play(FadeOut(mark),FadeIn(label("receptor?",2.45,2.0,26,TEAL)),FadeIn(label("one shared component?",2.45,-2.6,32)),run_time=.4)
        self.finish()


class S03ErrorBars(SpokenScene):
    def construct(self):
        self.add(Bench().all)
        c=HeightChart(0)
        self.add(c.axes,c.title,c.tag)
        self.at("To compare")
        self.play(LaggedStart(*[GrowFromEdge(c.bars[i],DOWN) for i in range(2)],lag_ratio=.5),run_time=1.0)
        self.at("biologists plot")
        self.play(FadeIn(c.conditions[:2]),FadeIn(c.groups[0]),run_time=.5)
        self.at("with error bars")
        self.play(Create(c.errors[:2]),FadeIn(c.values[:2]),run_time=.5)
        self.at("When two intervals")
        self.play(Create(c.gap()),run_time=.6)
        note=label("no overlap → likely real difference",2.4,-3.5,26)
        self.at("the difference is likely real")
        self.play(FadeIn(note),run_time=.4)
        self.at("When they overlap broadly")
        self.play(FadeOut(note),run_time=.25)
        self.play(FadeIn(label("Broad overlap? No clear difference.",2.4,-3.5,26)),run_time=.4)
        self.finish()


class S04MutantBars(SpokenScene):
    def construct(self):
        c=HeightChart(2);self.add(Bench().all,c.all,c.gap())
        self.at("Normal seedlings")
        self.play(Indicate(c.errors[:2],color=TEXT,scale_factor=1.02),run_time=.65)
        self.at("Mutant seedlings")
        self.play(LaggedStart(*[GrowFromEdge(c.bars[i],DOWN) for i in (2,3)],lag_ratio=.4),run_time=.8)
        self.play(FadeIn(c.errors[2:4]),FadeIn(c.values[2:4]),FadeIn(c.conditions[2:4]),FadeIn(c.groups[1]),run_time=.5)
        self.at("with error bars overlapping")
        self.play(FadeIn(c.overlap()),run_time=.5)
        self.play(FadeIn(label("broad overlap → no clear change",2.5,-3.5,26)),run_time=.4)
        self.finish()


class S05PredictQuestion(SpokenScene):
    def construct(self):
        b,c,sketch,q=prediction_world()
        start=Bench("mutant",moving=False)
        self.add(start.all,c.all)
        self.at("Suppose the mutant's receptor")
        mark=stamp("broken binding site?",2.1,-3.35,RED,28)
        self.play(FadeIn(mark),run_time=.45)
        self.at("Now flood the mutant chamber")
        self.play(FadeOut(start.all),run_time=.25)
        self.add(b.all)
        self.play(FadeIn(sketch),run_time=.65)
        self.at("Will the mutant seedlings")
        self.play(FadeOut(mark),run_time=.25)
        self.play(FadeIn(q),run_time=.45)
        self.finish()


class S06Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        b,c,s,q=prediction_world()
        self.add(b.all,c.all,s,q)
        # 5 s countdown ring, top-right corner (clear of the chart title and the '?').
        t=ValueTracker(0)
        base=Circle(radius=.36,color=TEXT,stroke_width=1.5).set_opacity(.3).move_to([6.5,3.35,0])
        ring=always_redraw(lambda: Arc(radius=.36,start_angle=PI/2,angle=-TAU*max(.001,1-t.get_value()/5),
                                       color=GOLD,stroke_width=6).move_to([6.5,3.35,0]))
        self.add(base,ring)
        self.play(t.animate.set_value(5),run_time=5,rate_func=linear)


class S07PredictReveal(SpokenScene):
    def construct(self):
        b,c,s,q=prediction_world();self.add(b.all,c.all,s,q)
        self.at("They stay tall")
        self.play(FadeOut(s[2]),FadeOut(q),FadeOut(s[3]),run_time=.3)
        tag=label("prediction,\nnot data",5.5,-2.2,22)
        note=label("Stays tall: extra signal cannot rescue\na broken binding site.",1.9,-3.35,25,RED)
        self.play(FadeIn(tag),FadeIn(note),run_time=.45)
        self.at("Still seedling heights alone")
        self.play(FadeOut(note),run_time=.3)
        # Keep the measured data above the two possible failure sites.
        # s[2], s[3] are already gone; fading the whole sketch again would flash them back.
        self.play(FadeOut(c.all),FadeOut(s[0]),FadeOut(s[1]),FadeOut(tag),run_time=.45)
        compact=HeightChart(4,predict=True,compact=True)
        p=pathway(y=-2.15)
        self.play(FadeIn(compact.all),FadeIn(p),run_time=.5)
        self.play(FadeIn(label("Heights alone: receptor or downstream?",2.4,-3.5,27)),run_time=.4)
        self.play(FadeIn(label("?",-.5,-2.15,32,RED)),run_time=.4)
        self.at("A broken relay")
        self.play(FadeIn(label("?",1.55,-2.15,32,RED)),run_time=.4)
        self.finish()


class S08YeastSetup(SpokenScene):
    def construct(self):
        self.add(Bench().all)
        a=Assay()
        self.at("To test binding alone")
        self.add(a.head,a.tag)
        self.play(FadeIn(a.plates[0]),run_time=.6)
        self.at("placed the plant receptor gene in yeast")
        self.play(FadeIn(a.plates[1]),run_time=.6)
        self.at("Baker's yeast make no ethylene receptor")
        self.play(FadeIn(a.genes[0]),run_time=.5)
        self.at("They prepared three yeast batches")
        self.play(FadeIn(a.plates[2]),Create(a.meters),run_time=.6)
        self.play(FadeIn(a.genes[1:]),run_time=.4)
        self.at("exposed each")
        airborne=VGroup(*[Dot([x+dx,2.1,0],radius=.07,color=GOLD) for x in a.xs for dx in (-.55,0,.55)])
        self.play(FadeIn(airborne),run_time=.3)
        self.at("radioactive ethylene")
        self.play(airborne.animate.shift(DOWN*2.5),run_time=.7)
        self.play(FadeIn(label("radioactive ethylene",2.45,-3.25,28,GOLD)),run_time=.35)
        self.finish()


class S09YeastControls(SpokenScene):
    def construct(self):
        a=Assay();self.add(Bench().all,a.all)
        self.at("Yeast with no plant gene")
        self.play(Indicate(a.meters[0][2],color=TEXT),run_time=.6)
        self.at("showed no detectable binding")
        self.play(FadeIn(a.results[0]),run_time=.4)
        self.at("negative control")
        self.play(FadeIn(a.roles[0]),run_time=.4)
        self.at("Yeast with the normal gene")
        self.play(GrowFromEdge(a.fills[1],DOWN),FadeIn(a.dots[3:6]),run_time=.7)
        self.at("bound ethylene")
        self.play(FadeIn(a.results[1]),run_time=.4)
        self.at("positive control")
        self.play(FadeIn(a.roles[1]),run_time=.4)
        self.at("Yeast carrying the mutant gene")
        self.play(Indicate(a.meters[2][2],color=RED),run_time=.65)
        self.at("none detected")
        self.play(FadeIn(a.results[2]),FadeIn(a.roles[2]),run_time=.4)
        self.finish()


class S10CerReasoning(SpokenScene):
    def construct(self):
        a=Assay(results=True,compact=True)
        self.add(Bench().all,a.all)
        self.at("Now connect evidence to claim")
        # Each meter feeds the evidence row without crossing gene labels.
        row1=label("Evidence\nOnly normal-gene yeast bind",1.1,-1.0,25,GREEN)
        self.at("No gene yeast")
        links=VGroup(*[Line([x,-.35,0],[1.1,-.55,0],color=TEXT,stroke_width=1.5) for x in a.xs])
        self.play(Create(links),run_time=.5)
        self.play(FadeIn(row1),run_time=.4)
        self.at("So binding in normal gene yeast")
        row2=label("Reasoning\nPlant protein binds ethylene directly",1.1,-2.0,25)
        self.play(FadeIn(row2),run_time=.5)
        self.at("Losing detectable binding")
        row3=label("Claim\nMutation removes detectable binding",1.1,-3.05,25,RED)
        self.play(FadeIn(row3),run_time=.5)
        membrane=VGroup(*[Line([x,-2.6,0],[x,-.7,0],color=TEXT,stroke_width=2) for x in (5.05,5.75)])
        protein=RoundedRectangle(width=.5,height=1.7,corner_radius=.14,color=TEAL,fill_color=TEAL,fill_opacity=.3).move_to([5.4,-1.7,0])
        self.at("points to a break at ligand binding")
        self.play(Create(membrane),FadeIn(protein),run_time=.4)
        self.play(Create(fracture(5.4,-1.7)),run_time=.4)
        self.play(FadeIn(label("binding\nregion",5.4,-3.15,23,TEAL)),run_time=.3)
        self.finish()


class S11BlockerGas(SpokenScene):
    def construct(self):
        b=Bench();c=HeightChart(4);self.add(b.all,c.all)
        self.at("Chemicals can silence")
        message=label("same genes, altered response",1.55,-3.5,26,PURPLE)
        self.play(FadeIn(message),run_time=.5)
        self.at("A receptor blocking gas")
        self.play(LaggedStart(*[GrowFromEdge(c.bars[i],DOWN) for i in (4,5)],lag_ratio=.4),run_time=.8)
        self.at("1MCP")
        self.play(FadeOut(message),run_time=.2)
        message=label("1-MCP: receptor-blocking gas",1.55,-3.5,25,PURPLE)
        self.play(FadeIn(message),run_time=.3)
        self.play(FadeIn(c.errors[4:]),FadeIn(c.values[4:]),FadeIn(c.conditions[4:]),FadeIn(c.groups[2]),run_time=.45)
        self.at("makes normal seedlings ignore ethylene")
        self.play(FadeIn(c.overlap(2)),FadeOut(message),run_time=.35)
        self.play(FadeIn(label("1-MCP: broad overlap; no clear change",1.45,-3.5,24,PURPLE)),run_time=.35)
        self.at("use it to keep cut flowers")
        self.play(FadeOut(b.plants[1]),FadeOut(b.gases),FadeOut(b.bottom),run_time=.3)
        flower=VGroup(Line([-3.95,-1.9,0],[-3.95,.8,0],color=GREEN,stroke_width=6),
                      *[Ellipse(width=.65,height=.35,color=PURPLE,fill_color=PURPLE,fill_opacity=.6)
                        .rotate(j*PI/3).move_to([-3.95+.32*np.cos(j*PI/3),.95+.32*np.sin(j*PI/3),0]) for j in range(6)],
                      Dot([-3.95,.95,0],radius=.15,color=GOLD))
        haze=Ellipse(width=1.25,height=3.8,color=PURPLE,fill_color=PURPLE,fill_opacity=.07,stroke_opacity=.35).move_to([-3.95,.1,0])
        self.play(FadeIn(haze),FadeIn(flower),run_time=.6)
        self.play(FadeIn(label("1-MCP: fresh longer",-4.75,-2.7,23,PURPLE)),run_time=.4)
        self.finish()


class S12AgonistsAntagonists(SpokenScene):
    def construct(self):
        self.add(Bench().all,label("receptor actions · schematic",2.45,3.55,28))
        xs=(.1,4.55)
        rs=VGroup(*[drug_receptor(x) for x in xs]);self.add(rs)
        self.at("At a receptor")
        self.wait(.4)
        plug=RoundedRectangle(width=.58,height=.4,corner_radius=.1,color=PURPLE,fill_color=PURPLE,fill_opacity=.8).move_to([-.8,2.25,0])
        self.at("An agonist")
        self.play(FadeIn(plug),run_time=.35)
        self.play(FadeIn(label("agonist",.1,2.8,30,PURPLE)),run_time=.35)
        self.at("mimics the natural ligand")
        self.play(plug.animate.move_to([.1,1.2,0]),run_time=.7)
        self.at("switches the receptor on")
        self.play(Transform(rs[0][2],drug_receptor(.1,True)[2]),run_time=.5)
        wave=Arrow([.55,-.65,0],[.55,-1.25,0],buff=.03,color=GREEN,stroke_width=6)
        active_label=label("activates pathway",.1,-1.65,25,GREEN)
        self.play(GrowArrow(wave),FadeIn(active_label),run_time=.4)
        blocker=plug.copy().move_to([5.65,2.0,0])
        self.at("An antagonist")
        self.play(FadeIn(blocker),run_time=.35)
        self.play(FadeIn(label("antagonist:\nbeta-blocker",4.55,2.8,28,PURPLE)),run_time=.4)
        self.at("plugs the pocket")
        self.play(blocker.animate.move_to([4.55,1.2,0]),run_time=.6)
        self.at("keeping adrenaline out")
        ligand=Dot([5.65,1.8,0],radius=.12,color=GOLD)
        self.add(ligand)
        self.play(ligand.animate.move_to([5.15,1.5,0]),run_time=.35)
        self.play(ligand.animate.move_to([5.9,2.0,0]),run_time=.4)
        block_label=label("blocks pathway",4.55,-1.65,25)
        self.play(FadeIn(block_label),run_time=.3)
        # Brief dissociation illustrates the requested reversible competition.
        reversible=label("reversible: extra hormone\ncan partly compete",2.45,-2.7,24)
        self.play(FadeIn(reversible),run_time=.15)
        rest=rs[1][2].copy()
        self.play(blocker.animate.move_to([5.65,.95,0]),ligand.animate.move_to([4.55,1.3,0]),
                  Transform(rs[1][2],drug_receptor(4.55,True)[2]),run_time=.4)
        self.play(FadeOut(ligand),blocker.animate.move_to([4.55,1.2,0]),Transform(rs[1][2],rest),run_time=.3)
        self.at("Other chemicals act deeper")
        # Make room for the same compact downstream map used in the recap.
        self.play(FadeOut(wave),FadeOut(active_label),FadeOut(block_label),FadeOut(reversible),run_time=.2)
        strip=pathway(y=-2.65,chemical=True)
        # Strip's annotations take the cleared lower stage; receptor drawings stay above.
        self.play(FadeIn(strip),run_time=.6)
        self.finish()


class S13Idea(SpokenScene):
    def construct(self):
        self.add(Bench("recap").all,label("Mutation or chemical: same logic",2.45,3.35,34))
        p=pathway(y=1.65)
        self.add(p)
        self.at("Mutation or chemical")
        self.play(Create(fracture(-.5,1.65,.55)),run_time=.4)
        chem=Arrow([1.55,2.9,0],[1.55,2.05,0],buff=.08,color=PURPLE,stroke_width=5)
        self.play(GrowArrow(chem),run_time=.4)
        self.at("Find the altered step")
        self.play(Indicate(p[0][0],color=RED,scale_factor=1.07),run_time=.55)
        self.at("then trace its effect downstream")
        self.play(LaggedStart(*[Indicate(m,color=ORANGE,scale_factor=1.05) for m in p[1]],lag_ratio=.5),run_time=.8)
        self.play(FadeIn(label("Find the altered step → trace downstream.",2.25,-3.35,27)),run_time=.4)
        # Thumbnails are redrawn at this size so text stays >=22 pt.
        self.at("Error bars")
        mini=VGroup(Line([-.9,-2.15,0],[2.1,-2.15,0],color=TEXT,stroke_width=2))
        for i,(mean,e) in enumerate(DATA[:2]):
            x=(-.1,1.25)[i]; yy=lambda v:-2.15+v*.15
            mini.add(Rectangle(width=.6,height=mean*.15,color=GREEN,fill_color=GREEN,fill_opacity=.6)
                     .move_to([x,-2.15+mean*.075,0]),
                     Line([x,yy(mean-e),0],[x,yy(mean+e),0],color=TEXT,stroke_width=3),
                     *[Line([x-.18,yy(v),0],[x+.18,yy(v),0],color=TEXT,stroke_width=3) for v in (mean-e,mean+e)])
        self.play(FadeIn(mini),run_time=.5)
        self.play(FadeIn(label("response changed?",.6,-2.6,24)),run_time=.4)
        self.at("Binding tests with controls")
        meters=VGroup()
        for i,x in enumerate((3.3,4.55,5.8)):
            meters.add(Line([x-.3,-2.15,0],[x+.3,-2.15,0],color=(DIM,GREEN,RED)[i],stroke_width=5))
            if i==1: meters.add(Rectangle(width=.4,height=1.8,color=ORANGE,fill_color=ORANGE,fill_opacity=.8).move_to([x,-1.25,0]))
        self.play(FadeIn(meters),run_time=.5)
        self.play(FadeIn(label("which step failed?",4.55,-2.6,24)),run_time=.35)
        self.finish()


class S14End(EndCard):
    LINE="Find the altered step, then trace its effect downstream."
