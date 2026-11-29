"""Chapter 2: Is the Difference Real?

The requested Chapter 1 scenes.py was absent when this file was authored.
The carried greenhouse follows script.json's coordinates and colour map;
Plot, label and stamp follow ap-chi-square/scenes.py's house helpers.
Raw counts: src/content/lessons/ap-artificial-selection/lesson.mdx.
Summary intervals and Dudley rates: ../CHAPTERS.md. No external assets.
"""
from bp_style import *

WHITE = "#FFFFFF"
PURPLE = "#B894E7"
ORANGE = "#F29E4C"
LESSON = "Artificial Selection: A Selection Experiment You Can Measure"
# Exact frequency table, hairs 0..21. Each column contains 120 plants.
G0 = [5,2,3,4,10,8,7,9,17,9,9,10,5,7,8,4,0,2,1,0,0,0]
SEL = [0,0,2,4,3,4,7,11,13,15,12,12,11,7,8,3,4,4,0,0,0,0]
CTRL = [1,3,3,2,5,10,9,11,10,10,16,8,14,8,4,5,0,0,0,0,0,1]
MEANS = {"Selected": [8.31,9.75,12.37,15.03], "Control": [8.31,8.82,8.34,8.74]}
CI = {"Selected": [(7.56,9.06),(9.11,10.39),(11.61,13.12),(14.34,15.71)],
      "Control": [(7.56,9.06),(8.14,9.49),(7.70,8.98),(8.03,9.45)]}


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x,y,0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s,x,y,size,color)
    r = RoundedRectangle(width=t.width+.38,height=t.height+.28,corner_radius=.1,
                         stroke_color=color,stroke_width=1.8,fill_color=BG,fill_opacity=1).move_to(t)
    return VGroup(r,t)


class Plot:
    """Affine data coordinates, copied from the earlier house reference."""
    def __init__(self, box, xr, yr, xticks=(), yticks=()):
        self.x0,self.x1,self.y0,self.y1 = box
        self.xr,self.yr = xr,yr
        self.parts=VGroup(Line(self.pt(xr[0],yr[0]),self.pt(xr[1],yr[0]),color=GREY,stroke_width=2),
                          Line(self.pt(xr[0],yr[0]),self.pt(xr[0],yr[1]),color=GREY,stroke_width=2))
        for v,s in xticks:
            p=self.pt(v,yr[0])
            self.parts.add(Line(p,p+DOWN*.08,color=GREY),T(s,24).next_to(p,DOWN,buff=.13))
        for v,s in yticks:
            p=self.pt(xr[0],v)
            self.parts.add(Line(p,p+LEFT*.08,color=GREY),T(s,24).next_to(p,LEFT,buff=.30))

    def pt(self,x,y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0),0.])


def plant(x, base, color=GREEN, height=1.1, hairy=True):
    stem=Line([x,base,0],[x,base+height,0],color=color,stroke_width=3)
    g=VGroup(stem)
    for dx,dy,angle in [(-.18,.45,.5),(.18,.72,-.5)]:
        leaf=Ellipse(width=.45,height=.19,color=color,fill_color=color,fill_opacity=.5,
                     stroke_width=1.5).rotate(angle).move_to([x+dx,base+height*dy,0])
        g.add(leaf)
        if hairy:
            for j in (-1,0,1):
                p=leaf.get_center()+np.array([j*.09,.09,0])
                g.add(Line(p,p+UP*.085,color=color,stroke_width=1))
    g.add(Polygon([x-.16,base,0],[x+.16,base,0],[x+.12,base-.2,0],[x-.12,base-.2,0],
                  stroke_color=GREY,fill_color=GREY,fill_opacity=.25,stroke_width=1.5))
    return g


class Greenhouse:
    """One fixed left-third world; the two benches are rebuilt identically."""
    def __init__(self, control=True, animate_light=True):
        self.outline=VGroup(VMobject(color=GREY,stroke_width=2).set_points_as_corners(
                              [(-6.55,-2.75,0),(-6.55,2.6,0),(-4.85,3.25,0),
                               (-3.15,2.6,0),(-3.15,-2.75,0)]),
                           Line([-6.55,-2.75,0],[-3.15,-2.75,0],color=GREY))
        self.rays=VGroup()
        self.rows=[]
        for i,(base,col) in enumerate([(.25,GREEN),(-1.9,WHITE)]):
            self.rays.add(Polygon([-5.9,base+1.85,0],[-3.8,base+1.85,0],[-3.35,base,0],[-6.35,base,0],
                                 stroke_width=0,fill_color=BLUE,fill_opacity=.055))
            lamp=Line([-5.85,base+1.85,0],[-3.85,base+1.85,0],color=BLUE,stroke_width=4)
            row=VGroup(lamp,Line([-6.3,base-.22,0],[-3.4,base-.22,0],color=GREY,stroke_width=4))
            row.add(*[plant(x,base,col,height=1.12 if i==0 else 1.02,hairy=i==0)
                      for x in [-5.85,-5.2,-4.5,-3.85]])
            self.rows.append(row)
        self.names=VGroup(label("Selected",-4.85,2.43,28,GREEN),label("Control",-4.85,-.40,28,WHITE))
        self.tag=label("schematic",-4.85,-3.26,24)
        self.all=VGroup(self.rays,self.outline,*self.rows,self.names,self.tag,
                       Line([-2.85,-3.65,0],[-2.85,3.6,0],color=GREY,stroke_width=1))
        if not control:
            self.rows[1].set_opacity(.24)
            self.names[1].set_opacity(.24)
        if animate_light:
            for i,ray in enumerate(self.rays):
                ray.phase=i*.7
                def shimmer(m,dt):
                    m.phase+=dt*.8
                    m.set_fill(opacity=.055+.016*np.sin(m.phase))
                ray.add_updater(shimmer)


def world(scene, control=True):
    w=Greenhouse(control=control)
    scene.add(w.all)
    return w


def cloud(counts,x,color,lo=-2.2,hi=1.8):
    # Stack the ACTUAL number of observations at each integer leaf-hair value.
    dots=VGroup()
    for value,count in enumerate(counts):
        for k in range(count):
            xx=x+(k-(count-1)/2)*.075
            yy=lo+value/21*(hi-lo)
            dots.add(Dot([xx,yy,0],radius=.035,color=color))
    return dots


def hair_y(value,lo=-2.2,hi=1.8):
    return lo+value/21*(hi-lo)


def mean_bar(x,mean,color=GREEN,lo=-2.2,hi=1.8,width=1.6):
    y=hair_y(mean,lo,hi)
    return Line([x-width/2,y,0],[x+width/2,y,0],color=color,stroke_width=4)


def tbar(x,low,high,point,color,mapper,cap=.18):
    a,b=mapper(low),mapper(high)
    return VGroup(Line([x,a,0],[x,b,0],color=color,stroke_width=4),
                  Line([x-cap,a,0],[x+cap,a,0],color=color,stroke_width=4),
                  Line([x-cap,b,0],[x+cap,b,0],color=color,stroke_width=4),
                  Dot([x,mapper(point),0],radius=.065,color=color))


def cloud_axes(x,lo=-2.2,hi=1.8):
    return VGroup(Line([x,lo,0],[x,hi,0],color=GREY,stroke_width=1.5),
                  label("0",x-.3,lo,24),label("21",x-.34,hi,24))


def data_tag(text="computed · invented data · n = 120"):
    return label(text,1.75,-3.57,22)


def eq(s,x,y,size=29):
    # Unicode equation sheet notation, with conceptual symbols coloured in place.
    return Text(s,font=FONT,font_size=size,color=TEXT,
                t2c={"SE":TEAL,"s":PURPLE,"x̄":GREEN}).move_to([x,y,0])


class SelectionGraph:
    def __init__(self, compact=False):
        bottom=-.72 if compact else -1.35
        self.bottom=bottom
        self.p=Plot((-1.65,5.75,bottom,2.05),(0,3),(0,18),
                    xticks=[(i,f"G{i}") for i in range(4)],
                    yticks=[(i,str(i)) for i in range(0,19,3)])
        self.axes=VGroup(self.p.parts,
                        label("Mean leaf hairs (hairs/leaf)",1.9,3.24,28),
                        label("Generation",2.05,bottom-.71,24),
                        label("Selected",.0,2.66,26,GREEN),label("Control",2.1,2.66,26,WHITE),
                        label("Bars = ±2 SE",4.6,2.66,26,TEAL))
        self.lines={}; self.bars={}
        for name,col,off in [("Control",WHITE,-.075),("Selected",GREEN,.075)]:
            points=[self.p.pt(i,y) for i,y in enumerate(MEANS[name])]
            line=VMobject(color=col,stroke_width=3).set_points_as_corners(points)
            dots=VGroup(*[Dot(p,radius=.06,color=col) for p in points])
            self.lines[name]=VGroup(line,dots)
            bars=VGroup()
            for i,((low,high),mean) in enumerate(zip(CI[name],MEANS[name])):
                x=self.p.pt(i,mean)[0]+off
                bars.add(tbar(x,low,high,mean,col,lambda y:self.p.pt(0,y)[1],cap=.12))
            if name == "Selected":
                dots[0].set_color(WHITE)
                bars[0].set_color(WHITE)
            self.bars[name]=bars
        self.data=VGroup(self.lines["Control"],self.bars["Control"],
                         self.lines["Selected"],self.bars["Selected"])
        self.tag=data_tag("computed · invented data · n = 120 per line")
        self.all=VGroup(self.axes,self.data,self.tag)

    def band(self,generation,color=TEAL):
        x=self.p.pt(generation,0)[0]
        top=2.05+.06; low=self.bottom-.04
        return Rectangle(width=.65,height=top-low,stroke_color=color,stroke_width=2,
                         fill_color=color,fill_opacity=.045).move_to([x,(top+low)/2,0])


def predict_question():
    return label("Predict: which generation first\nseparates the ±2 SE bars?",1.9,-2.8,28)


def predict_frame(scene, still=False):
    w=Greenhouse(animate_light=not still)
    g=SelectionGraph()
    q=predict_question()
    scene.add(w.all,g.all,q)
    return w,g,q


def rate_chart():
    p=Plot((1.35,5.95,-2.8,-.45),(-2.4,1.8),(0,1))
    # Horizontal reported rates; uncertainty whiskers are exact rate +/- reported uncertainty.
    zero=p.pt(0,0)[0]
    baseline=Line([zero,-2.9,0],[zero,-.5,0],color=GREY,stroke_width=1.4)
    rows=VGroup()
    for y,name,rate,unc,col in [(-.82,"Low Oil · gens 0–9",-2.1,.3,RED),
                              (-1.66,"Low Oil · gens 59–88",-.1,.4,RED),
                              (-2.50,"High Oil · gens 59–100",1.6,.1,ORANGE)]:
        xx=p.pt(rate,0)[0]
        bar=Rectangle(width=max(abs(xx-zero),.025),height=.16,stroke_width=0,
                      fill_color=col,fill_opacity=.85).move_to([(xx+zero)/2,y,0])
        a,b=p.pt(rate-unc,0)[0],p.pt(rate+unc,0)[0]
        whisk=VGroup(Line([a,y,0],[b,y,0],color=col,stroke_width=3),
                     Line([a,y-.12,0],[a,y+.12,0],color=col),
                     Line([b,y-.12,0],[b,y+.12,0],color=col))
        rows.add(VGroup(label(name,-.27,y,22,col),bar,whisk,
                         label(f"{'+' if rate>0 else '−'}{abs(rate):.1f} ± {unc:.1f}",2.7,y+.32,22,col)))
    return VGroup(baseline,rows,label("g/kg per generation",3.7,-3.10,24),
                  label("computed from Dudley, 2007",1.8,-3.61,22))


def corn_paths():
    # Diagram arrows, explicitly schematic; never a fabricated concentration curve.
    start=stamp("1896 · Burr’s White",.35,2.52,size=25)
    high=VGroup(Arrow([2.35,2.5,0],[5.65,2.7,0],color=ORANGE,buff=0,stroke_width=4),
                label("High Oil · through gen 100",4.2,3.10,24,ORANGE))
    low=VGroup(Arrow([.3,2.1,0],[2.4,.87,0],color=RED,buff=0,stroke_width=4),
               Arrow([2.4,.87,0],[5.65,.87,0],color=RED,buff=0,stroke_width=4),
               label("Low Oil · flat after gen 76",3.8,.37,24,RED))
    tag=label("schematic paths · selection limit",4.0,1.7,22)
    return start,high,low,tag


class S00Title(TitleCard):
    TITLE="Is the Difference Real?"
    LESSON=LESSON

    def construct(self):
        world(self)
        lesson=label("Artificial Selection",1.8,1.7,28)
        title=label(self.TITLE,1.8,.52,42)
        rule=Line([.5,-.2,0],[3.1,-.2,0],color=GOLD,stroke_width=4)
        self.play(FadeIn(lesson),FadeIn(title),GrowFromCenter(rule),run_time=.55)
        self.wait(1.45)


class S01Question(SpokenScene):
    def construct(self):
        world(self,False)
        base=cloud(G0,-.2,WHITE); sel=cloud(SEL,3.9,GREEN)
        self.add(base,sel,cloud_axes(-1.75),data_tag())
        self.at("Your selected plants")
        self.play(FadeIn(label("G0 · x̄ = 8.31",-.2,2.48,30,WHITE)),
                  FadeIn(label("G1 Selected\nx̄ = 9.75",3.9,2.48,30,GREEN)),run_time=.55)
        self.at("Could warmer weather")
        doubt=label("Weather?       Sampling luck?",1.8,-2.82,30,BLUE)
        self.play(FadeIn(doubt),run_time=.45)
        self.at("How sure can you be")
        self.play(FadeOut(doubt),run_time=.2)
        self.play(FadeIn(label("How sure can you be?",1.8,-2.82,38)),run_time=.4)
        self.finish()


class S02Control(SpokenScene):
    def construct(self):
        w=world(self,False)
        sel=cloud(SEL,3.9,GREEN); ctrl=cloud(CTRL,-.2,WHITE)
        self.add(sel,label("G1 Selected\nx̄ = 9.75",3.9,2.48,30,GREEN),cloud_axes(-1.75),data_tag())
        self.at("Start with a fair comparison")
        self.play(w.rows[1].animate.set_opacity(1),w.names[1].animate.set_opacity(1),
                  FadeIn(ctrl),run_time=.75)
        self.at("Grow an unselected control")
        self.play(FadeIn(label("G1 Control\nx̄ = 8.82",-.2,2.48,30,WHITE)),run_time=.45)
        self.at("under identical light")
        matched=label("Matched light, soil, water",1.8,-2.8,28,BLUE)
        self.play(FadeIn(matched),run_time=.45)
        self.at("Each generation")
        # Chosen top-tail vs seeded random picks from the true distributions.
        gold=VGroup(*[Circle(radius=.075,color=GOLD,stroke_width=2).move_to(d)
                      for d in list(sel)[-12:]])
        rng=np.random.default_rng(12)
        random=VGroup(*[Circle(radius=.075,color=WHITE,stroke_width=2).move_to(ctrl[i])
                        for i in rng.choice(120,12,replace=False)])
        self.play(FadeOut(matched),Create(gold),Create(random),run_time=.55)
        picks=VGroup(label("12 random parents",-.2,-2.8,26,WHITE),
                     label("12 hairiest parents",3.9,-2.8,26,GOLD))
        # A simple schematic selecting hand, separate from the data dots.
        hand=VGroup(RoundedRectangle(width=.48,height=.25,corner_radius=.08,color=GOLD),
                    Line([.18,0,0],[.45,-.16,0],color=GOLD,stroke_width=4)).move_to([5.4,1.45,0])
        self.at("pick random control parents")
        self.play(FadeIn(picks),FadeIn(hand),run_time=.45)
        self.at("The control shows")
        self.play(FadeOut(gold),FadeOut(random),FadeOut(hand),FadeOut(picks),run_time=.3)
        self.play(Create(mean_bar(-.2,8.82,WHITE)),Create(mean_bar(3.9,9.75,GREEN)),
                  FadeIn(label("Weather and luck alone",1.8,-2.8,30)),run_time=.55)
        self.finish()


class S03MeanSd(SpokenScene):
    def construct(self):
        world(self)
        c=cloud(SEL,-.35,GREEN,lo=-2.2,hi=2.0)
        self.add(c,cloud_axes(-1.8,hi=2),label("G1 Selected",-.15,2.7,30,GREEN),data_tag())
        self.at("To compare two clouds")
        self.wait(.5)
        mean=mean_bar(-.35,9.75,lo=-2.2,hi=2)
        self.at("First")
        self.play(Create(mean),run_time=.4)
        self.at("X bar is the sample mean")
        self.play(FadeIn(eq("x̄ = (1/n) Σ x_i",3.65,2.12,31)),
                  FadeIn(label("x̄ = 9.75 hairs/leaf",3.65,1.35,28,GREEN)),run_time=.5)
        self.at("Second")
        sd=tbar(.75,9.75-3.51,9.75+3.51,9.75,PURPLE,lambda y:hair_y(y,-2.2,2))
        self.play(Create(sd),run_time=.45)
        self.at("S is the sample standard deviation")
        self.play(FadeIn(eq("s = √[ Σ (x_i − x̄)² / (n − 1) ]",3.65,-.4,26)),
                  FadeIn(label("s = 3.51 hairs/leaf",3.65,-1.44,28,PURPLE)),run_time=.5)
        self.at("showing how widely plants scatter")
        self.play(FadeIn(label("Plant-to-plant spread",3.65,-2.3,27,PURPLE)),run_time=.45)
        self.finish()


class S04Se(SpokenScene):
    def construct(self):
        world(self)
        self.add(label("G1 Selected",-.6,2.56,27,GREEN),cloud(SEL,-.6,GREEN,lo=-1.8,hi=1.95),
                 tbar(.3,9.75-3.51,9.75+3.51,9.75,PURPLE,lambda y:hair_y(y,-1.8,1.95)),
                 label("s = 3.51",-.6,-2.25,28,PURPLE))
        tag0=data_tag(); self.add(tag0)
        self.at("Plant to plant spread")
        self.wait(.5)
        formula=eq("SE = s / √n",3.75,3.05,38)
        # The x-bar is a proper subscript, formed from text rather than LaTeX.
        sub=label("x̄",2.62,2.66,22,GREEN)
        self.at("Divide s by the square root of n")
        self.play(FadeIn(formula),FadeIn(sub),run_time=.6)
        p=Plot((1.55,5.9,-1.8,1.78),(1,120),(0,3.51),xticks=[(1,"1"),(120,"120")],
               yticks=[(0,"0"),(3.51,"3.51")])
        axes=VGroup(p.parts,label("n",3.8,-2.4,24),label("SE",1.42,2.2,26,TEAL))
        curve=VMobject(color=TEAL,stroke_width=4).set_points_as_corners(
            [p.pt(n,3.51/np.sqrt(n)) for n in np.linspace(1,120,240)])
        self.at("the standard error of the mean")
        self.play(FadeIn(axes),Create(curve),run_time=.65)
        n=ValueTracker(1)
        bar=always_redraw(lambda:tbar(5.98,0,3.51/np.sqrt(n.get_value()),0,TEAL,
                                     lambda y:p.pt(1,y)[1],cap=.13))
        dot=always_redraw(lambda:Dot(p.pt(n.get_value(),3.51/np.sqrt(n.get_value())),radius=.07,color=TEAL))
        self.add(bar,dot)
        read=label("n = 1     SE = 3.51",3.1,-2.93,28,TEAL)
        self.add(read)
        self.at("With similar spread")
        self.play(n.animate.set_value(10),run_time=.65)
        self.remove(read);read=label("n = 10     SE = 1.11",3.1,-2.93,28,TEAL);self.add(read)
        self.at("sampling more plants")
        self.play(n.animate.set_value(30),run_time=.65)
        self.remove(read);read=label("n = 30     SE = 0.64",3.1,-2.93,28,TEAL);self.add(read)
        self.at("shrinks that bar")
        self.play(n.animate.set_value(120),run_time=.6)
        self.remove(read);read=label("n = 120     SE = 0.32",3.1,-2.93,28,TEAL);self.add(read)
        self.at("making the mean more precise")
        self.play(FadeOut(axes[-1]),FadeIn(label("Large n → smaller SE",3.7,2.23,27,TEAL)),run_time=.35)
        self.remove(tag0); self.add(data_tag("computed at fixed s = 3.51 · 4× n halves SE"))
        self.finish()


class S05Bars(SpokenScene):
    def construct(self):
        world(self)
        self.add(label("G1 Selected",-.1,2.9,30,GREEN),cloud(SEL,-.1,GREEN,lo=-1.7,hi=2.25),
                 mean_bar(-.1,9.75,lo=-1.7,hi=2.25),
                 label("Plant range: 2 to 17",-.1,-2.2,26,GREEN),data_tag())
        mapper=lambda y:hair_y(y,-1.7,2.25)
        bar=tbar(3.8,9.75-.32,9.75+.32,9.75,TEAL,mapper,cap=.4)
        self.add(bar,label("Mean: 9.75",3.8,1.7,30,GREEN))
        self.at("Extend two standard errors")
        self.play(Transform(bar,tbar(3.8,9.11,10.39,9.75,TEAL,mapper,cap=.4)),run_time=1.0)
        self.at("above and below each mean")
        self.play(FadeIn(label("±2 SE",3.8,.63,34,TEAL)),
                  FadeIn(label("9.11 to 10.39",3.8,-1.15,28,TEAL)),run_time=.5)
        self.at("For independent groups of 10 or more")
        rule=label("Independent groups · n ≥ 10",1.9,-2.91,28)
        self.play(FadeIn(rule),run_time=.45)
        self.at("those bars approximate")
        self.play(FadeIn(label("≈ 95% confidence interval",3.8,2.7,26,TEAL)),run_time=.45)
        self.at("They gauge the mean")
        self.play(FadeOut(rule),run_time=.2)
        self.play(FadeIn(label("Precision of mean ≠ plant range",1.9,-2.91,28,TEAL)),run_time=.4)
        self.finish()


class S06Rule(SpokenScene):
    def construct(self):
        world(self)
        self.add(label("Read ±2 SE bars",1.85,3.42,36,TEAL),
                 label("schematic rule",1.85,-3.45,24))
        # Examples use actual G2/G1 intervals, displayed without numerical axes.
        def example(cx,gen):
            y=lambda v:-.85+(v-7.5)/6*3.2
            return VGroup(tbar(cx-.65,*CI["Control"][gen],MEANS["Control"][gen],WHITE,y),
                          tbar(cx+.65,*CI["Selected"][gen],MEANS["Selected"][gen],GREEN,y))
        left=example(-.35,2);right=example(4.1,1)
        self.add(left)
        self.at("Here is how to read two groups")
        self.wait(.5)
        self.at("When plus or minus two SE bars do not overlap")
        gap=DoubleArrow([-.35,-.85+(8.98-7.5)/6*3.2,0],[-.35,-.85+(11.61-7.5)/6*3.2,0],
                        color=TEAL,buff=0,tip_length=.13,stroke_width=3)
        self.play(Create(gap),run_time=.55)
        self.at("the means are likely different")
        self.play(FadeIn(label("No overlap",-.35,2.55,30)),
                  FadeIn(label("Likely different",-.35,-1.67,29,TEAL)),run_time=.5)
        self.at("When they overlap")
        overlap=Rectangle(width=1.7,height=(9.49-9.11)/6*3.2,stroke_width=0,fill_color=TEAL,
                          fill_opacity=.28).move_to([4.1,-.85+((9.49+9.11)/2-7.5)/6*3.2,0])
        self.play(FadeIn(overlap),FadeIn(right),run_time=.5)
        self.at("those data cannot tell")
        self.play(FadeIn(label("Overlap",4.1,2.55,30)),
                  FadeIn(label("Data cannot tell",4.1,-1.67,29,TEAL)),run_time=.5)
        self.at("Overlap never proves equal means")
        self.play(FadeIn(label("Overlap never proves equality",1.85,-2.64,30)),run_time=.5)
        self.finish()


class S07Graph(SpokenScene):
    def construct(self):
        world(self)
        g=SelectionGraph()
        self.add(g.axes,g.tag)
        self.at("Now plot both lines")
        self.play(Create(g.lines["Control"]),Create(g.bars["Control"]),run_time=1.2)
        self.at("stopping at generation 3")
        self.play(Create(g.lines["Selected"]),Create(g.bars["Selected"]),run_time=1.2)
        self.at("The unselected control wanders flat")
        self.play(Indicate(g.lines["Control"],color=WHITE,scale_factor=1),run_time=.7)
        self.at("while the selected line climbs")
        self.play(Indicate(g.lines["Selected"],color=GREEN,scale_factor=1),run_time=.7)
        self.at("At which generation")
        self.play(FadeIn(predict_question()),run_time=.5)
        self.finish()


class S08Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        predict_frame(self,still=True)
        # User's deliberate still pause takes precedence over the visual note's ring.
        self.wait(5)


class S09Reveal(SpokenScene):
    def construct(self):
        w,g,q=predict_frame(self)
        marker=g.band(2)
        self.at("Generation 2")
        self.play(FadeOut(q),FadeIn(marker),run_time=.45)
        status=label("G2: first separation",1.9,-2.96,32,TEAL)
        self.play(FadeIn(status),run_time=.45)
        self.at("At Generation 1")
        self.play(FadeOut(g.all),FadeOut(marker),FadeOut(status),run_time=.3)
        mapper=lambda y:-1.8+(y-7.7)/3.0*3.9
        ctrl=tbar(.05,8.14,9.49,8.82,WHITE,mapper,cap=.35)
        sel=tbar(3.8,9.11,10.39,9.75,GREEN,mapper,cap=.35)
        strip=Rectangle(width=4.55,height=mapper(9.49)-mapper(9.11),stroke_width=0,
                        fill_color=TEAL,fill_opacity=.18).move_to([1.9,(mapper(9.49)+mapper(9.11))/2,0])
        zoom=VGroup(strip,ctrl,sel,label("G1 · enlarged intervals",1.9,3.22,32),
                    label("Control",.05,2.66,28,WHITE),label("Selected",3.8,2.66,28,GREEN),
                    label("8.14 to 9.49",.05,-2.28,26,WHITE),
                    label("9.11 to 10.39",3.8,-2.28,26,GREEN),g.tag)
        self.play(FadeIn(zoom),run_time=.6)
        self.at("yet the two bars still overlap")
        overlap=label("Overlap: 0.38",1.9,-2.94,30,TEAL)
        self.play(FadeIn(overlap),run_time=.5)
        self.at("Those data cannot tell")
        self.play(FadeOut(overlap),run_time=.2)
        status=label("Data cannot tell yet",1.9,-2.94,32,TEAL)
        self.play(FadeIn(status),run_time=.45)
        self.at("By Generation 2")
        self.play(FadeOut(zoom),FadeOut(status),run_time=.3)
        self.play(FadeIn(g.all),FadeIn(marker),run_time=.5)
        self.at("and again at Generation 3")
        self.play(FadeIn(g.band(3)),run_time=.5)
        self.at("the bars sit clearly apart")
        self.play(FadeIn(label("G2 and G3: likely different",1.9,-2.96,31,TEAL)),run_time=.45)
        self.finish()


class S10Plateau(SpokenScene):
    def construct(self):
        world(self)
        start,high,low,tag=corn_paths()
        chart=rate_chart()
        question=label("What stops selection?",1.9,1.0,38)
        self.add(question)
        self.at("If selection moves a trait")
        self.wait(.5)
        self.at("Return to Illinois corn")
        self.play(FadeOut(question),run_time=.25)
        self.play(FadeIn(start),FadeIn(chart[0]),FadeIn(chart[2]),FadeIn(chart[-1]),run_time=.5)
        self.at("Low oil corn dropped steeply")
        self.play(Create(low[0]),FadeIn(chart[1][0]),run_time=.65)
        self.at("then hit a flat plateau")
        self.play(Create(low[1]),FadeIn(low[2]),FadeIn(tag),FadeIn(chart[1][1]),run_time=.65)
        self.at("Meanwhile")
        self.play(FadeIn(high),FadeIn(chart[1][2]),run_time=.7)
        self.finish()


def allele_row(varied=True):
    g=VGroup()
    for i in range(12):
        col=WHITE if varied and i%3 else RED
        g.add(Circle(radius=.18,stroke_color=col,stroke_width=2.5,fill_color=col,
                     fill_opacity=.5).move_to([-.95+i*.51,.95,0]))
    return g


class S11Usedup(SpokenScene):
    def construct(self):
        w=world(self)
        row=allele_row()
        heading=label("Usable inherited variation",1.9,2.18,33)
        self.add(row,heading,label("schematic alleles",1.9,1.53,24))
        self.at("One way selection")
        self.wait(.5)
        self.at("can remove alleles")
        self.play(*[d.animate.set_opacity(.08) for i,d in enumerate(row) if i%3],run_time=1.3)
        self.at("using up usable inherited variation")
        tag=label("Low Oil: probably less\nusable variation",1.9,-1.30,30,RED)
        evidence=label("Gen 65: genetic variance\nHigh Oil > Low Oil · Dudley, 2007",1.9,-3.05,25)
        evidence.set_color_by_t2c({"High Oil":ORANGE,"Low Oil":RED})
        self.play(FadeIn(tag),FadeIn(evidence),run_time=.55)
        self.at("Once usable variation runs out")
        self.play(VGroup(*w.rows[0][2:]).animate.set_color(RED),FadeOut(w.names[0]),
                  FadeIn(label("Stalled line",-4.85,2.43,28,RED)),run_time=.6)
        self.at("progress stalls")
        stalled=label("Selection limit",1.9,3.22,33,RED)
        self.play(FadeIn(stalled),run_time=.45)
        self.at("Crossing a stalled line")
        self.play(FadeOut(tag),FadeOut(evidence),FadeOut(stalled),run_time=.3)
        parents=VGroup(plant(-.4,-2.0,RED),plant(4.2,-2.0,WHITE,hairy=False),
                       label("Stalled line",-.4,-2.68,25,RED),label("Unselected variety",4.2,-2.68,25,WHITE),
                       label("×",1.9,-1.25,42),
                       Arrow([1.9,-.62,0],[1.9,.48,0],color=TEXT,buff=.06))
        prediction=label("Prediction: crossing restores alleles",1.9,-3.45,28,TEAL)
        self.play(FadeIn(parents),FadeIn(prediction),run_time=.65)
        self.at("should restore lost alleles")
        self.play(Transform(row,allele_row(True)),run_time=.65)
        self.at("That remains a prediction")
        self.play(Indicate(prediction,color=TEAL,scale_factor=1),run_time=.55)
        self.finish()


def crop_row(base,varied=False):
    row=VGroup()
    shades=[GREEN,"#B3D99F","#5B9445","#D5EACA"] if varied else [GREEN]
    for i in range(9):
        row.add(plant(-1.65+i*.88,base,shades[i%len(shades)],height=1.05+(i%3)*.1 if varied else 1.15,hairy=False))
    return row


class S12Uniform(SpokenScene):
    def construct(self):
        world(self)
        uniform=crop_row(.74); diverse=crop_row(-1.85,True)
        self.add(uniform,diverse,label("Uniform crop",1.9,2.45,31),
                 label("Diverse crop",1.9,-.1,31),label("schematic",1.9,-3.57,24))
        self.at("Narrow variation")
        self.wait(.5)
        self.at("When selection leaves an entire crop genetically uniform")
        self.play(Indicate(uniform,color=GREEN,scale_factor=1),run_time=.7)
        cloudmob=VGroup(*[Circle(radius=.22,stroke_width=0,fill_color=GREY,fill_opacity=.65)
                           .move_to([-1.7+(i%7)*.28,3.0+(i//7)*.15,0]) for i in range(14)])
        cloudmob=VGroup(cloudmob,cloudmob.copy().shift(DOWN*3.8))
        self.at("a new pathogen")
        self.play(FadeIn(cloudmob),run_time=.4)
        self.play(cloudmob.animate.shift(RIGHT*5.7+DOWN*.25),run_time=1.0)
        self.at("widespread loss")
        # Schematic outcomes, not a numerical estimate of disease mortality.
        self.play(*[p.animate.rotate(-.65,about_point=p[0].get_start()).set_color(RED).set_opacity(.6)
                    for p in uniform[:8]],run_time=.7)
        warning=label("Widespread loss more likely",1.9,3.37,29,RED)
        self.play(FadeOut(cloudmob),FadeIn(warning),run_time=.35)
        self.at("Genetic diversity never guarantees survival")
        self.play(*[diverse[i].animate.rotate(-.55,about_point=diverse[i][0].get_start())
                    .set_color(RED).set_opacity(.6) for i in (0,3,5,8)],run_time=.7)
        note=label("Survival is not guaranteed",1.9,-2.65,28)
        self.play(FadeIn(note),run_time=.4)
        self.at("yet it makes inherited resistance more likely")
        self.play(FadeOut(note),run_time=.2)
        self.play(FadeIn(label("Inherited resistance more likely",1.9,-2.65,28,GREEN)),run_time=.4)
        self.finish()


class S13Idea(SpokenScene):
    def construct(self):
        world(self)
        g=SelectionGraph(compact=True)
        g.tag.move_to([1.75,-1.98,0])
        self.add(g.all)
        self.at("Test every selection claim")
        self.play(Indicate(g.lines["Control"],color=WHITE,scale_factor=1),run_time=.7)
        self.at("Judge separation")
        self.play(Indicate(VGroup(g.bars["Selected"][2:],g.bars["Control"][2:]),
                           color=TEAL,scale_factor=1),run_time=.8)
        self.at("Remember that long selection")
        # A labelled diagram arrow: the observed plateau, no invented y-axis.
        plateau=VGroup(label("Low Oil",-.7,-2.55,28,RED),
                       Arrow([.6,-2.55,0],[5.6,-2.55,0],color=RED,buff=0,stroke_width=4),
                       label("Selection limit · flat after gen 76 · Dudley, 2007",1.9,-3.2,26,RED))
        self.play(FadeIn(plateau),run_time=.6)
        self.at("use up the inherited variation")
        self.wait(.5)
        self.finish()


class S14End(EndCard):
    LINE="Compare with a control; use ±2 SE; expect selection limits."
