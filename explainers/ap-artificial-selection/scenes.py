"""Chapter 1: Who Chooses the Parents?

Colour map is authoritative in CHAPTERS.md. Plot/label/stamp use the house
reference ap-chi-square/scenes.py. Exact frequency data are copied from
src/content/lessons/ap-artificial-selection/lesson.mdx, not simulated here.
Only G2/G3 are normal approximations, computed from the published mean/s.
Illinois: solid segments compute reported rates; dashed connections are
explicitly schematic and do not estimate missing concentrations.
"""
from bp_style import *

WHITE = "#FFFFFF"
PURPLE = "#B894E7"
ORANGE = "#F29E4C"
LESSON = "Artificial Selection: A Selection Experiment You Can Measure"
G0 = [5,2,3,4,10,8,7,9,17,9,9,10,5,7,8,4,0,2,1,0,0,0]
G1 = [0,0,2,4,3,4,7,11,13,15,12,12,11,7,8,3,4,4,0,0,0,0]
RAW0 = np.repeat(np.arange(len(G0)), G0)
RAW1 = np.repeat(np.arange(len(G1)), G1)
PARENTS = np.argsort(RAW0, kind="stable")[-12:]
MEANS = [float(RAW0.mean()), float(RAW1.mean()), 12.37, 15.03]
SPREADS = [float(RAW0.std(ddof=1)), float(RAW1.std(ddof=1)), 4.14, 3.73]


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s,size,color) if mono else T(s,size,color)).move_to([x,y,0])


def stamp(s, x, y, color=TEXT, size=28):
    t=label(s,x,y,size,color)
    r=RoundedRectangle(width=t.width+.42,height=t.height+.34,
                       corner_radius=.13,stroke_color=color,stroke_width=2,
                       fill_color=BG,fill_opacity=1).move_to(t)
    return VGroup(r,t)


class Plot:
    """Affine-coordinate plotting helper from the house reference."""
    def __init__(self,box,xr,yr,xticks=(),yticks=()):
        self.x0,self.x1,self.y0,self.y1=box
        self.xr,self.yr=xr,yr
        self.parts=VGroup(Line(self.pt(xr[0],yr[0]),self.pt(xr[1],yr[0]),color=GREY,stroke_width=2),
                          Line(self.pt(xr[0],yr[0]),self.pt(xr[0],yr[1]),color=GREY,stroke_width=2))
        for v,s in xticks:
            p=self.pt(v,yr[0])
            self.parts.add(Line(p,p+DOWN*.1,color=GREY),T(s,24).next_to(p,DOWN,buff=.16))
        for v,s in yticks:
            p=self.pt(xr[0],v)
            self.parts.add(Line(p,p+LEFT*.1,color=GREY),T(s,24).next_to(p,LEFT,buff=.16))
    def pt(self,x,y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0),0.])


def plant(x,base,color=WHITE,height=1.15,hairs=3):
    g=VGroup(Line([x,base,0],[x,base+height,0],color=color,stroke_width=3))
    for dx,dy,angle in [(-.18,.45,.5),(.18,.72,-.5)]:
        leaf=Ellipse(width=.45,height=.19,color=color,fill_color=color,fill_opacity=.45,
                     stroke_width=1.5).rotate(angle).move_to([x+dx,base+height*dy,0])
        g.add(leaf)
        for j in range(hairs):
            p=leaf.get_center()+np.array([-.16+.32*(j+.5)/max(hairs,1),.09,0])
            g.add(Line(p,p+UP*.10,color=color,stroke_width=1.5))
    g.add(Polygon([x-.16,base,0],[x+.16,base,0],[x+.12,base-.2,0],[x-.12,base-.2,0],
                  stroke_color=GREY,fill_color=GREY,fill_opacity=.25,stroke_width=1.5))
    return g


class Greenhouse:
    """Fixed geometry matches the already authored chapter 2 greenhouse."""
    def __init__(self,clones=False,still=False,selected=False):
        self.outline=VGroup(VMobject(color=GREY,stroke_width=2).set_points_as_corners(
            [(-6.55,-2.75,0),(-6.55,2.6,0),(-4.85,3.25,0),(-3.15,2.6,0),(-3.15,-2.75,0)]),
            Line([-6.55,-2.75,0],[-3.15,-2.75,0],color=GREY))
        self.rays=VGroup(); self.rows=VGroup(); self.plants=VGroup()
        for row,base in enumerate([.25,-1.9]):
            ray=Polygon([-5.9,base+1.85,0],[-3.8,base+1.85,0],[-3.35,base,0],[-6.35,base,0],
                        stroke_width=0,fill_color=BLUE,fill_opacity=.07)
            self.rays.add(ray)
            self.rows.add(Line([-5.85,base+1.85,0],[-3.85,base+1.85,0],color=BLUE,stroke_width=4),
                          Line([-6.3,base-.22,0],[-3.4,base-.22,0],color=GREY,stroke_width=4))
            for j,x in enumerate([-5.85,-5.2,-4.5,-3.85]):
                p=plant(x,base,GREEN if selected and row==0 else WHITE,
                        height=1.12 if clones else .91+j*.1,hairs=j+1)
                self.plants.add(p)
            if not still:
                ray.phase=row*.7
                def shimmer(m,dt):
                    m.phase+=dt*.65
                    m.set_fill(opacity=.07+.018*np.sin(m.phase))
                ray.add_updater(shimmer)
        self.names=VGroup(label("varied plants" if not clones else "identical clones",-4.85,2.43,25),
                          label("schematic",-4.85,-3.26,24))
        self.all=VGroup(self.outline,self.rays,self.rows,self.plants,self.names,
                       Line([-2.85,-3.65,0],[-2.85,3.6,0],color=GREY,stroke_width=1))


def world(scene,**kw):
    w=Greenhouse(**kw); scene.add(w.all); return w


def hand(x,y):
    # A schematic hand pointing down; no breed/trait mechanism implied.
    pts=[(-.42,.05),(-.42,.35),(-.30,.42),(-.18,.31),(-.18,.70),(-.05,.76),
         (.07,.68),(.07,.27),(.22,.37),(.36,.29),(.47,.04),(.36,-.27),
         (.10,-.42),(-.18,-.37),(-.42,.05)]
    return Polygon(*[[x+a,y+b,0] for a,b in pts],stroke_color=GOLD,stroke_width=3,
                   fill_color=GOLD,fill_opacity=.20)


def corn(x,y,color=GOLD,height=2.0,wild=False):
    g=VGroup()
    if wild:
        g.add(Line([x,y-height*.48,0],[x,y+height*.48,0],color=color,stroke_width=4))
        for j in range(4):
            yy=y-height*.25+j*height*.16
            for sign in [-1,1]:
                g.add(Line([x,yy,0],[x+sign*.55,yy+.25,0],color=color,stroke_width=3),
                      Ellipse(width=.28,height=.12,color=color,fill_opacity=.45).move_to([x+sign*.50,yy+.25,0]))
    else:
        ear=Ellipse(width=.86,height=height,color=color,fill_opacity=.14,stroke_width=3).move_to([x,y,0])
        g.add(ear)
        for j in range(7):
            for k in range(3):
                g.add(Ellipse(width=.17,height=.16,color=color,fill_opacity=.6,stroke_width=1)
                      .move_to([x+(k-1)*.23,y+(j-3)*height/8,0]))
        g.add(VMobject(color=GREEN,stroke_width=5).set_points_as_corners(
            [[x-.5,y+.15,0],[x-.6,y-height*.5,0],[x+.1,y-height*.47,0]]))
    return g


def canine(x,y,variant=0):
    # Silhouette anatomy is illustrative, not a named dog breed.
    g=VGroup(Ellipse(width=1.3,height=.53,color=WHITE,fill_opacity=.65,stroke_width=2).move_to([x,y,0]),
             Circle(.27,color=WHITE,fill_opacity=.65,stroke_width=2).move_to([x+.61,y+.25,0]),
             Polygon([x+.45,y+.43,0],[x+.48,y+.81+variant*.08,0],[x+.70,y+.45,0],color=WHITE,fill_opacity=.65),
             Line([x-.46,y-.15,0],[x-.52,y-.75+variant*.14,0],color=WHITE,stroke_width=8),
             Line([x+.40,y-.15,0],[x+.46,y-.75+variant*.14,0],color=WHITE,stroke_width=8),
             Line([x-.62,y+.12,0],[x-.99,y+.57-variant*.2,0],color=WHITE,stroke_width=7))
    return g


X0,X1=-2.05,6.05

def hx(v,maximum=20): return X0+(X1-X0)*v/maximum


def strip_axis(y,ticks=True,maximum=20):
    g=VGroup(Line([X0,y,0],[X1,y,0],color=GREY,stroke_width=2))
    if ticks:
        for v in [0,10,20]:
            g.add(Line([hx(v,maximum),y,0],[hx(v,maximum),y-.10,0],color=GREY),
                  label(str(v),hx(v,maximum),y-.35,24))
    return g


def dotstrip(counts,y,color=WHITE,picked=False,spacing=.091):
    g=VGroup(); idx=0
    for value,count in enumerate(counts):
        for j in range(count):
            c=GOLD if picked and idx in PARENTS else color
            g.add(Dot([hx(value),y+.14+j*spacing,0],radius=.041,color=c)); idx+=1
    return g


def mean_marker(value,y,color):
    return Line([hx(value),y-.05,0],[hx(value),y+.46,0],color=color,stroke_width=4)


def trial_frame(scene,picked=True,offspring=False):
    w=world(scene,selected=offspring)
    axes=VGroup(strip_axis(.28),strip_axis(-2.23))
    dots=dotstrip(G0,.28,picked=picked)
    titles=VGroup(label("G0 · every dot is a plant",1.85,2.78,30),
                  label("leaf hairs (hairs/leaf)",2.0,-2.98,26),
                  label("computed · invented data · n = 120",1.85,-3.54,22))
    mean=VGroup(mean_marker(MEANS[0],.28,WHITE),label("G0 mean: 8.31",-.3,2.10,27,WHITE))
    tags=VGroup(label("top 10%: 12 of 120",3.9,2.10,27,GOLD),
                label("parent mean: 15.17 (+6.86)",2.05,-.60,27,GOLD))
    q=label("G1 offspring",-.9,-1.13,28,GREEN)
    pending=label("?",hx(MEANS[1]),-1.61,44,GREEN)
    scene.add(axes,dots,titles,mean)
    if picked: scene.add(tags,q)
    if offspring:
        off=dotstrip(G1,-2.23,GREEN)
        mark=mean_marker(MEANS[1],-2.23,GREEN)
        scene.add(off,mark)
    else: off=None; mark=None
    return w,axes,dots,titles,mean,tags,q,pending,off,mark


def bracket(a,b,y,color):
    return VGroup(Line([a,y,0],[b,y,0],color=color,stroke_width=4),
                  Line([a,y-.10,0],[a,y+.10,0],color=color,stroke_width=3),
                  Line([b,y-.10,0],[b,y+.10,0],color=color,stroke_width=3))


# Schematic clones have NO numerical leaf-hair axis; only the 100/10 counts
# are data. Offspring sit centred under the clone field (no shift toward the
# GOLD parents, as the lesson states), with the narrow spread of uniform light.
CLONE_POS=np.linspace(0,1,100)

def clone_dots(offspring=False,picked=True):
    g=VGroup()
    for i,t in enumerate(CLONE_POS):
        x=(1.205+(i%10)*.16) if offspring else (-1.85+7.55*t)
        y=(-1.85+(i//10)*.075) if offspring else (.72+(i%5)*.11)
        g.add(Dot([x,y,0],radius=.042,color=GOLD if picked and i>=90 and not offspring else WHITE))
    return g


def clone_frame(scene,still=False,pick=True,question=True):
    w=world(scene,clones=True,still=still)
    top=label("100 identical clones",1.9,3.15,32)
    light=label("varied light",1.9,2.45,28,BLUE)
    rays=VGroup(*[Line([-2+i*.75,1.65,0],[-1.7+i*.75,1.25,0],
                      color=BLUE,stroke_width=2+i*.35).set_opacity(.35+i*.06) for i in range(10)])
    dots=clone_dots(picked=pick)
    axes=VGroup(strip_axis(.50,ticks=False),strip_axis(-2.02,ticks=False))
    names=VGroup(label("leaf-hair differences · schematic",1.9,.02,26),
                 label("offspring · uniform light",1.9,-.79,28,BLUE))
    chosen=VGroup(hand(5.7,1.6).scale(.65),label("top 10",5.35,2.65,28,GOLD))
    pending=label("?",1.925,-1.45,42,GREEN)
    q=label("Predict: breed the hairiest clones.\nWill offspring be hairier?",1.8,-3.05,30)
    scene.add(top,light,rays,dots,axes,names)
    if pick: scene.add(chosen)
    if question: scene.add(pending,q)
    return w,top,light,rays,dots,axes,names,chosen,pending,q


class DistributionStack:
    def __init__(self):
        self.rows=[]; self.marks=VGroup(); self.annotations=VGroup()
        for i,(mu,sd) in enumerate(zip(MEANS,SPREADS)):
            base=2.15-i*1.27
            p=Plot((X0,X1,base,base+.72),(0,24),(0,.16))
            col=WHITE if i==0 else GREEN
            axis=Line(p.pt(0,0),p.pt(24,0),color=GREY,stroke_width=1.3)
            if i<2:
                bars=VGroup()
                for k,n in enumerate([G0,G1][i]):
                    if n:
                        h=p.pt(0,n/120)[1]-base
                        bars.add(Rectangle(width=(X1-X0)/24*.88,height=h,stroke_width=1,
                                           color=col,fill_opacity=.52).move_to([p.pt(k,0)[0],base+h/2,0]))
                shape=bars
            else:
                xs=np.linspace(0,24,241)
                density=np.exp(-.5*((xs-mu)/sd)**2)/(sd*np.sqrt(2*np.pi))
                shape=VMobject(color=col,stroke_width=4).set_points_as_corners([p.pt(x,v) for x,v in zip(xs,density)])
            mark=Line(p.pt(mu,0),p.pt(mu,.135),color=col,stroke_width=3)
            annotation=label(f"G{i}   x̄ = {mu:.2f}   s = {sd:.2f}",1.9,base+.96,26,col)
            self.rows.append(VGroup(axis,shape))
            self.marks.add(mark); self.annotations.add(annotation)
        self.footer=VGroup(label("leaf hairs (hairs/leaf)",1.9,-2.45,26),
                           label("0",X0,-2.00,24),label("24",X1,-2.00,24),
                           label("G0–G1: computed raw-count histograms",1.85,-3.04,22),
                           label("G2–G3: computed normals · invented data",1.85,-3.49,22))
        self.all=VGroup(*self.rows,self.marks,self.annotations,self.footer)


class S00Title(TitleCard):
    TITLE="Who Chooses the Parents?"
    LESSON=LESSON
    def construct(self):
        world(self)
        # Explicit line breaks preserve the entire lesson title at readable size.
        lesson=label("Artificial Selection:\nA Selection Experiment\nYou Can Measure",1.85,2.14,27)
        title=label("Who Chooses\nthe Parents?",1.85,-.20,48)
        rule=Line([.8,-1.65,0],[2.9,-1.65,0],color=GOLD,stroke_width=4)
        self.add(lesson,title,rule)
        self.wait(self.narration_s)


class S01Question(SpokenScene):
    def construct(self):
        world(self)
        grass=corn(-1.05,1.65,WHITE,1.9,True); ear=corn(3.95,1.65,GOLD,2.05)
        arrow=Arrow([.25,1.7,0],[2.75,1.7,0],color=TEXT)
        self.add(grass,ear,arrow,label("schematic",5.25,-3.50,22))
        self.at("Corn came from")
        self.play(FadeIn(label("wild teosinte",-.8,3.07,28)),FadeIn(label("corn",4.1,3.07,28)),run_time=.6)
        self.at("and dogs")
        dogs=VGroup(canine(-.8,-.9),canine(3.05,-.9,1),canine(5.15,-.8,2).scale(.8))
        self.play(FadeIn(dogs),FadeIn(Arrow([.4,-.8,0],[1.85,-.8,0],color=TEXT)),run_time=.65)
        self.at("Both changed")
        self.play(FadeIn(label("wild ancestor",-.8,-2.00,27)),FadeIn(label("dogs",4.15,-2.00,27)),run_time=.5)
        self.at("How do people reshape")
        q=stamp("How do people\nreshape a species?",1.85,-2.90,size=31)
        self.play(FadeIn(q),run_time=.55)
        self.finish()


class S02Agent(SpokenScene):
    def construct(self):
        w=world(self)
        # Show the three conditions separately, holding each spoken clause.
        heading=label("Both kinds of selection",1.8,3.02,32)
        items=VGroup(*[stamp(s,1.85,y,size=30) for s,y in
                        [("variation",1.85),("inheritance",.55),("unequal reproductive success",-1.0)]])
        self.add(heading)
        self.at("variation")
        self.play(FadeIn(items[0]),run_time=.45)
        self.at("inheritance")
        self.play(FadeIn(items[1]),run_time=.45)
        self.at("unequal reproductive success")
        self.play(FadeIn(items[2]),run_time=.6)
        self.at("In nature")
        self.play(FadeOut(items),FadeOut(w.names[0]),run_time=.3)
        weather=VGroup(Circle(.22,color=BLUE).move_to([-5.7,2.38,0]),
                       *[Line([x,2.55,0],[x-.13,2.25,0],color=BLUE) for x in [-4.8,-4.5,-4.2]])
        predator=canine(-4.8,-.42).scale(.38)
        self.play(FadeIn(weather),FadeIn(predator),run_time=.4)
        row1=VGroup(label("natural selection",1.85,1.9,31),label("environment chooses",1.85,1.14,33,WHITE))
        self.play(FadeIn(row1),run_time=.5)
        self.at("In artificial selection")
        h=hand(-3.8,1.08)
        self.play(FadeOut(weather),FadeOut(predator),run_time=.3)
        self.play(FadeIn(h),FadeIn(w.names[0]),run_time=.3)
        self.at("people become")
        row2=VGroup(label("artificial selection",1.85,-.45,31),label("people choose",1.85,-1.25,36,GOLD))
        self.play(FadeIn(row2),run_time=.5)
        self.at("choosing which individuals breed")
        self.play(w.plants[3].animate.set_color(GOLD),w.plants[7].animate.set_color(GOLD),run_time=.6)
        self.finish()


class S03Sieve(SpokenScene):
    def construct(self):
        world(self)
        sieve=VGroup(Line([-1.8,1.9,0],[5.6,1.9,0],color=GREY,stroke_width=5),
                     *[Line([x,1.72,0],[x+.32,2.08,0],color=GREY,stroke_width=2) for x in np.arange(-1.8,5.5,.45)])
        stones=VGroup(*[Circle(radius=.21 if i%3==0 else .085,color=GOLD if i%3==0 else WHITE,
                              fill_opacity=.65).move_to([-1.5+i*.59,2.6+(i%2)*.2,0]) for i in range(12)])
        tag=label("schematic: like a sieve",1.85,3.42,27)
        self.add(sieve,stones,tag)
        self.at("sifting gravel")
        self.play(*[s.animate.shift(DOWN*(.50 if i%3==0 else 2.1)) for i,s in enumerate(stones)],run_time=1.3)
        self.at("Selection sorts")
        axis=strip_axis(-1.25)
        dots=dotstrip(G0,-1.25,spacing=.13)
        self.play(FadeOut(sieve),FadeOut(tag),ReplacementTransform(stones,dots),Create(axis),run_time=1.0)
        names=VGroup(label("leaf hairs (hairs/leaf)",1.85,-2.03,28),
                     label("computed · invented data · n = 120",1.85,-3.50,22))
        self.play(FadeIn(names),run_time=.4)
        self.at("already present")
        claim=label("sorts existing alleles",1.85,2.7,32)
        self.play(FadeIn(claim),run_time=.5)
        self.at("reshuffle alleles")
        note=label("alleles reshuffle each generation",1.85,2.05,27)
        self.play(FadeIn(note),run_time=.45)
        self.at("Random mutation")
        mut=label("mutation occasionally adds alleles",1.85,1.45,26)
        self.play(FadeIn(mut),run_time=.5)
        self.at("selection never invents genes")
        self.play(FadeOut(note),FadeOut(mut),run_time=.25)
        self.play(FadeIn(label("creates no new genes on demand",1.85,1.85,28)),run_time=.3)
        self.finish()


class S04Pick(SpokenScene):
    def construct(self):
        w,axes,dots,titles,mean,tags,q,pending,_,_=trial_frame(self,picked=False)
        # Begin on precisely the preceding data canvas, then move the plot
        # upward to make space for offspring instead of jumping at the cut.
        self.remove(axes,dots,titles,mean)
        oldaxis=strip_axis(-1.25)
        olddots=dotstrip(G0,-1.25,spacing=.13)
        oldlabels=VGroup(label("sorts existing alleles",1.85,2.7,32),
                         label("creates no new genes on demand",1.85,1.85,28),
                         label("leaf hairs (hairs/leaf)",1.85,-2.03,28),
                         label("computed · invented data · n = 120",1.85,-3.50,22))
        self.add(oldaxis,olddots,oldlabels)
        self.at("To track selection directly")
        self.play(ReplacementTransform(oldaxis,axes[0]),ReplacementTransform(olddots,dots),
                  FadeOut(oldlabels),run_time=.8)
        self.play(Create(axes[1]),run_time=.4)
        self.play(FadeIn(titles),FadeIn(mean),run_time=.4)
        self.at("count hairs on one leaf")
        self.play(Indicate(w.plants[3],color=GOLD,scale_factor=1.08),run_time=.6)
        self.at("Plot every plant")
        self.play(Indicate(dots,color=WHITE,scale_factor=1.01),run_time=.6)
        self.at("Breeders pick")
        h=hand(hx(16),1.45)
        self.play(FadeIn(h),run_time=.35)
        self.play(*[dots[int(i)].animate.set_color(GOLD) for i in PARENTS],run_time=.65)
        self.play(FadeOut(h),run_time=.25)
        self.play(FadeIn(tags),run_time=.55)
        self.at("Where will their offspring land")
        self.play(FadeIn(q),FadeIn(pending),run_time=.5)
        self.finish()


class S05Response(SpokenScene):
    def construct(self):
        w,axes,dots,titles,mean,tags,q,pending,_,_=trial_frame(self)
        self.add(pending)
        self.at("The offspring shift")
        offspring=dotstrip(G1,-2.23,GREEN)
        self.play(FadeOut(pending),LaggedStart(*[FadeIn(d,shift=UP*.35) for d in offspring],lag_ratio=.005),run_time=1.0)
        self.at("yet land partway back")
        mark=mean_marker(MEANS[1],-2.23,GREEN)
        result=label("G1 mean: 9.75 (+1.44)",2.05,-.55,28,GREEN)
        # Keep the chosen parents' mean visible (GOLD) once its tag leaves, so
        # the G1 mean reads as between the WHITE G0 mean and the parents' mean.
        pmark=mean_marker(float(RAW0[PARENTS].mean()),.28,GOLD)
        self.play(FadeOut(q),FadeOut(tags),FadeIn(pmark),run_time=.25)
        self.play(Create(mark),FadeIn(result),run_time=.4)
        self.at("Leaf hairs come from")
        self.play(FadeOut(mean[1]),FadeOut(titles[0]),run_time=.35)
        # Both sub-gaps use the same numerical x scale as the two dot strips.
        a,b,c=hx(MEANS[0]),hx(MEANS[1]),hx(float(RAW0[PARENTS].mean()))
        part=bracket(a,b,2.22,GREEN); env=bracket(b,c,2.22,BLUE)
        self.play(Create(part),Create(env),run_time=.7)
        self.at("inherited alleles")
        inherited=label("inherited part (+1.44)",-.1,2.72,26,GREEN)
        self.play(FadeIn(inherited),run_time=.4)
        self.at("growing conditions")
        e=label("environment\nnot passed on",4.45,2.77,25,BLUE)
        self.play(FadeIn(e),run_time=.4)
        self.at("Only the inherited share")
        self.play(Indicate(part,color=GREEN,scale_factor=1.08),run_time=.65)
        self.finish()


def magnified_plant(hairs):
    g=VGroup(Line([1.4,-1.9,0],[1.4,2.7,0],color=WHITE,stroke_width=5))
    for x,y,angle in [(.45,-.1,.38),(2.35,1.35,-.38)]:
        leaf=Ellipse(width=2.15,height=.87,color=WHITE,fill_opacity=.30,stroke_width=3)
        leaf.rotate(angle).move_to([x,y,0]);g.add(leaf)
        g.add(Line([x-.7,y-.1,0],[x+.7,y+.1,0],color=WHITE,stroke_width=1.5))
        for j in range(hairs):
            xx=x-.73+1.46*(j+.5)/hairs
            yy=y+.40+(xx-x)*np.tan(angle)
            g.add(Line([xx,yy,0],[xx,yy+.25,0],color=BLUE if hairs>1 else WHITE,stroke_width=3))
    g.add(Polygon([.98,-1.9,0],[1.82,-1.9,0],[1.68,-2.2,0],[1.12,-2.2,0],
                  color=GREY,fill_opacity=.3,stroke_width=2))
    return g


class S06Env(SpokenScene):
    def construct(self):
        w=world(self)
        # Magnified plant on the data canvas is still in the carried greenhouse world.
        base=magnified_plant(1)
        beam=Polygon([2.5,3.12,0],[3.7,3.12,0],[3.1,-1.70,0],[-.6,-1.70,0],
                     fill_color=BLUE,fill_opacity=.10,stroke_width=0)
        self.add(beam,base,label("schematic",1.85,-3.48,24))
        self.at("Bright light")
        lamp=label("bright light",4.4,2.55,30,BLUE)
        self.play(FadeIn(lamp),w.rays[0].animate.set_fill(opacity=.2),run_time=.5)
        self.at("one plant hairier")
        hairy=magnified_plant(6)
        self.play(ReplacementTransform(base,hairy),run_time=.75)
        self.at("environmental variation")
        note=label("environmental variation:\nnot in DNA",1.85,-2.68,30,BLUE)
        self.play(FadeIn(note),run_time=.5)
        self.at("stay with that individual")
        self.play(Indicate(hairy,color=BLUE,scale_factor=1.025),run_time=.7)
        self.at("never packed into its seeds")
        seed=Ellipse(width=.27,height=.43,color=WHITE,fill_opacity=.6).move_to([3.85,.5,0])
        extra=VGroup(*[Line([3.75+i*.05,.7,0],[3.75+i*.05,.88,0],color=BLUE) for i in range(5)])
        self.play(FadeIn(seed),FadeIn(extra),run_time=.3)
        self.play(seed.animate.shift(DOWN*2.0),FadeOut(extra),run_time=.8)
        self.finish()


class S07Question(SpokenScene):
    def construct(self):
        w,top,light,rays,dots,axes,names,chosen,pending,q=clone_frame(self,pick=False,question=False)
        self.remove(light,rays,names)
        self.at("genetically identical clones")
        self.play(Indicate(w.plants,color=WHITE,scale_factor=1.02),run_time=.6)
        self.at("Grow them in varied light")
        self.play(FadeIn(light),FadeIn(rays),FadeIn(names),run_time=.85)
        self.at("Breed the hairiest tenth")
        self.play(FadeIn(chosen),*[d.animate.set_color(GOLD) for d in list(dots)[90:]],run_time=.65)
        self.at("Will the offspring be hairier")
        self.play(FadeIn(pending),FadeIn(q),run_time=.5)
        self.finish()


class S08Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        # Exactly rebuild the previous resting frame; no countdown or motion.
        clone_frame(self,still=True)
        self.wait(5)


class S09Reveal(SpokenScene):
    def construct(self):
        w,top,light,rays,dots,axes,names,chosen,pending,q=clone_frame(self)
        # Transcript has "Now" for the spoken "No"; use an unambiguous later cue.
        self.at("the offspring keep none")
        self.play(FadeOut(q),FadeOut(pending),run_time=.3)
        off=clone_dots(offspring=True)
        self.play(LaggedStart(*[FadeIn(d,shift=UP*.3) for d in off],lag_ratio=.004),run_time=.85)
        parentline=DashedLine([5.35,.45,0],[5.35,-2.02,0],color=GOLD,stroke_width=2)
        self.play(Create(parentline),run_time=.4)
        self.at("Every clone carried")
        same=label("same alleles",1.85,-2.7,31)
        self.play(FadeIn(same),run_time=.5)
        self.at("light caused every difference")
        self.play(Indicate(rays,color=BLUE,scale_factor=1.02),run_time=.6)
        self.at("zero inherited variation")
        self.play(FadeOut(same),run_time=.25)
        self.play(FadeIn(label("zero inherited variation",1.85,-2.7,31,BLUE)),run_time=.25)
        self.at("gives zero genetic gain")
        self.play(FadeIn(label("→ zero genetic gain",1.85,-3.38,31)),run_time=.5)
        self.finish()


class S10Stack(SpokenScene):
    def construct(self):
        world(self,selected=True)
        stack=DistributionStack()
        self.add(stack.rows[0],stack.annotations[0],stack.marks[0],stack.footer)
        self.at("repeat that choice")
        for i in range(1,4):
            self.play(FadeIn(stack.rows[i]),FadeIn(stack.annotations[i]),Create(stack.marks[i]),run_time=.65)
        self.at("shifting the average right each round")
        moving=Dot(stack.marks[0].get_top(),radius=.075,color=GOLD)
        self.add(moving)
        for i in range(1,4):
            self.play(moving.animate.move_to(stack.marks[i].get_top()),run_time=.45)
        self.remove(moving)
        self.at("barely change")
        self.play(*[Indicate(t,color=GREEN,scale_factor=1.015) for t in stack.annotations],run_time=.7)
        self.finish()


def illinois_plot():
    # Relative vertical placement is schematic. Only solid within-interval
    # slopes are computed. No inferred 1896 oil concentration is displayed.
    p=Plot((-.95,6.0,-1.78,2.05),(0,100),(-45,165),xticks=[(0,"0"),(100,"100")])
    axis=VGroup(p.parts,label("generation",2.5,-2.56,27),
                label("grain oil (schematic)",2.4,3.20,30))
    def segment(start,end,rate,anchor,color):
        xx=np.linspace(start,end,80)
        yy=anchor+rate*(xx-start)
        return VMobject(color=color,stroke_width=4).set_points_as_corners([p.pt(x,y) for x,y in zip(xx,yy)])
    early=segment(0,9,-2.1,0,RED)
    low=segment(59,88,-.1,-25,RED)
    high=segment(59,100,1.6,94.4,ORANGE)
    # Dashed connectors expressly show qualitative separation, not data. The
    # High Oil connector is drawn straight into its reported segment so it
    # implies neither a slow start nor a later speed-up (narration: "Both
    # moved apart fast"); no gens 0-59 High Oil rate is labelled.
    gaps=VGroup(DashedLine(p.pt(9,-18.9),p.pt(59,-25),color=RED,dash_length=.12),
                DashedLine(p.pt(0,0),p.pt(59,94.4),color=ORANGE,dash_length=.12))
    return p,axis,early,low,high,gaps


class S11Illinois(SpokenScene):
    def construct(self):
        w=world(self,selected=True)
        self.at("What happens")
        self.play(FadeOut(w.all),run_time=.35)
        ear=corn(-4.85,.8,GOLD,2.25)
        left=VGroup(ear,label("1896",-4.85,3.1,32),label("Burr’s White",-4.85,2.5,28),
                    label("schematic",-4.85,-3.24,24),Line([-2.85,-3.65,0],[-2.85,3.6,0],color=GREY,stroke_width=1))
        self.play(FadeIn(left),run_time=.55)
        p,axis,early,low,high,gaps=illinois_plot()
        self.at("a century")
        self.play(Create(axis),Create(early),Create(gaps),Create(low),Create(high),run_time=1.0)
        source=label("schematic paths · computed segments · Dudley (2007)",1.85,-3.50,22)
        self.add(source)
        self.at("In Illinois")
        name=label("Cyril Hopkins · Illinois",1.8,2.6,28)
        self.play(FadeIn(name),run_time=.65)
        self.at("into two lines")
        split=VGroup(Arrow([-4.9,-.5,0],[-5.8,-1.35,0],color=ORANGE),
                     Arrow([-4.8,-.5,0],[-3.9,-1.35,0],color=RED),
                     label("High Oil",-5.65,-1.75,24,ORANGE),label("Low Oil",-3.95,-1.75,24,RED))
        self.play(Create(split),run_time=.7)
        self.at("Breeders planted")
        self.play(FadeIn(label("about 1 ear in 5",-4.85,-2.5,25,GOLD)),run_time=.5)
        self.at("Both moved apart fast")
        self.play(Indicate(early,color=RED,scale_factor=1.02),run_time=.7)
        earlytag=label("−2.1 ± 0.3 g/kg per gen\ngens 0–9",.97,1.0,22,RED)
        self.play(FadeIn(earlytag),run_time=.4)
        self.at("yet decades later")
        self.play(Indicate(low,color=RED,scale_factor=1.02),Indicate(high,color=ORANGE,scale_factor=1.02),run_time=.7)
        rates=VGroup(label("+1.6 ± 0.1 g/kg per gen\ngens 59–100",4.9,.30,22,ORANGE),
                     label("−0.1 ± 0.4 g/kg per gen\ngens 59–88",4.1,-.45,22,RED),
                     label("stalled after gen 76",4.1,-1.05,25,RED))
        self.play(FadeIn(rates),run_time=.45)
        self.finish()


class S12Idea(SpokenScene):
    def construct(self):
        w=world(self,selected=True)
        h=hand(-3.8,1.08)
        self.add(h,label("People choose who breeds",1.85,3.03,33,GOLD))
        # Mean markers reuse measured generation values, with an explicit
        # schematic environmental-only line below, not an invented trial.
        top=label("inherited → shifts",1.85,2.03,32,GREEN)
        rows=VGroup()
        for i,mean in enumerate(MEANS):
            y=1.30-i*.6
            rows.add(Line([X0,y,0],[X1,y,0],color=GREY,stroke_width=1),
                     Line([hx(mean),y-.13,0],[hx(mean),y+.27,0],color=WHITE if i==0 else GREEN,stroke_width=5))
        self.add(rows)
        self.at("people choose who breeds")
        self.play(w.plants[3].animate.set_color(GOLD),run_time=.6)
        self.at("only inherited differences")
        self.play(FadeIn(top),run_time=.5)
        arrows=VGroup(*[Arrow([hx(MEANS[i]),1.22-i*.6,0],[hx(MEANS[i+1]),.83-i*.6,0],
                             buff=.05,color=GREEN,stroke_width=3,max_tip_length_to_length_ratio=.18) for i in range(3)])
        self.play(Create(arrows),run_time=.7)
        flat=VGroup(label("environment only → no shift",1.85,-1.48,29,BLUE),
                    Line([-1.6,-2.15,0],[5.6,-2.15,0],color=BLUE,stroke_width=4),
                    label("schematic",1.85,-2.63,22))
        self.play(FadeIn(flat),run_time=.6)
        self.at("a controlled trial")
        control=VGroup(DashedLine([-1.6,-3.22,0],[2,-3.22,0],color=WHITE),
                       label("unselected control",4.05,-3.22,26,WHITE))
        self.play(FadeIn(control),run_time=.5)
        self.finish()


class S13End(EndCard):
    LINE="People choose who breeds; only inherited differences move the next generation."

    def construct(self):
        hexm=hex_mascot(1.6).move_to([0,2.0,0])
        line=T("People choose who breeds;\nonly inherited differences\nmove the next generation.",size=40,font=TITLE_FONT).move_to([0,-.35,0])
        sub=label(SITE_HOST,0,-2.3,24,TEAL)
        self.play(FadeIn(hexm),FadeIn(line),run_time=.65)
        self.play(FadeIn(sub),run_time=.3)
        self.play(Rotate(hexm.arm,angle=-.55,about_point=hexm.arm.get_start()),
                  rate_func=there_and_back,run_time=.6)
        self.finish()
