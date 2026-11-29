"""Chapter 1: allele shares survive the reshuffling of pairs.

All areas and bar heights are computed from p, q or the stated genotype data.
The affine Plot helper and label conventions follow ap-chi-square/scenes.py.
The shared, binding concept colours are in CHAPTERS.md. No LaTeX.
"""
from bp_style import *

PURPLE = "#9A72D6"
ORANGE = "#F29E4C"
P, Q = .60, .40
HW = (P * P, 2 * P * Q, Q * Q)
PARENTS = (.50, .20, .30)
COLORS = (GOLD, PURPLE, TEAL)
NAMES = ("AA", "Aa", "aa")
CX = 1.8


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def equation(parts, y, size=38):
    return VGroup(*[M(s, size, c) for s, c in parts]).arrange(RIGHT, buff=.13).move_to([CX, y, 0])


def eq1():
    return equation((("p", GOLD), ("+", TEXT), ("q", TEAL), ("= 1", TEXT)), 3.15)


def eq2():
    return equation((("p²", GOLD), ("+", TEXT), ("2pq", PURPLE), ("+", TEXT),
                     ("q²", TEAL), ("= 1", TEXT)), 2.4, 36)


def bead(a, radius=.28):
    c = GOLD if a.isupper() else TEAL
    return VGroup(Circle(radius, color=c, stroke_width=2, fill_color=c, fill_opacity=.14), T(a, 26, c))


def pool(moving=True, values=True):
    """Ten representative gametes: six A and four a, schematic, not a population size."""
    shell = RoundedRectangle(width=2.65, height=4.25, corner_radius=.65,
                             stroke_color=TEXT, stroke_width=2.5,
                             fill_color=TEAL, fill_opacity=.035).move_to([-4.85, -.25, 0])
    rim = Arc(radius=.85, start_angle=0, angle=PI, color=TEXT).stretch(.28, 1).move_to([-4.85, 2.02, 0])
    beads = VGroup()
    for i, a in enumerate("AAAAAAaaaa"):
        x = -5.48 + (i % 2) * 1.23
        y = 1.22 - (i // 2) * .70
        b = bead(a).move_to([x, y, 0])
        # A gamete schematic; alternating egg envelopes and sperm tails.
        if i % 2:
            tail = VMobject(color=TEXT, stroke_width=1.5).set_points_smoothly(
                [[x+.23, y, 0], [x+.40, y-.10, 0], [x+.55, y+.10, 0]])
            b.add(tail)
        else:
            b.add(Circle(.34, color=TEXT, stroke_width=1.3).move_to([x, y, 0]))
        if moving:
            origin = b.get_center().copy()
            def drift(m, dt, origin=origin, phase=i):
                m.clock = getattr(m, "clock", 0) + dt
                m.move_to(origin + np.array([.035*np.sin(m.clock*.65+phase), .035*np.sin(m.clock*.8+phase), 0]))
            b.add_updater(drift)
        beads.add(b)
    g = VGroup(shell, rim, beads, label("gene pool", -4.85, 2.6, 30),
               label("schematic", -4.85, -2.72, 22))
    if values:
        g.add(label(f"p = {P:.2f}", -4.85, 3.26, 30, GOLD, True),
              label(f"q = {Q:.2f}", -4.85, -3.25, 30, TEAL, True))
    return g


def diploid(pair, x, y, radius=.68):
    c = COLORS[NAMES.index(pair)]
    body = Circle(radius, color=c, stroke_width=2.5, fill_color=c, fill_opacity=.07).move_to([x, y, 0])
    bs = VGroup(bead(pair[0]).move_to([x-.29, y, 0]), bead(pair[1]).move_to([x+.29, y, 0]))
    name = label(pair, x, y-1.10, 32, c, True)
    return VGroup(body, bs, name)


class Plot:
    """House affine data-to-scene map; no sketched heights."""
    def __init__(self, box, xr=(0, 1), yr=(0, .60)):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr
        self.parts = VGroup(Line(self.pt(xr[0], 0), self.pt(xr[1], 0), color=TEXT, stroke_width=2))

    def pt(self, x, y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0), 0])


class Bars:
    def __init__(self, values=HW, xs=(-.7, 1.8, 4.3), width=1.45,
                 base=-2.15, top=1.55, names=NAMES, numbers=True):
        self.p = Plot((xs[0]-1, xs[-1]+1, base, top))
        self.bars, self.values, self.names = VGroup(), VGroup(), VGroup()
        for x, v, n, c in zip(xs, values, names, COLORS):
            h = self.p.pt(0, v)[1]-base
            r = Rectangle(width=width, height=h, stroke_color=c, stroke_width=2,
                          fill_color=c, fill_opacity=.32).move_to([x, base+h/2, 0])
            self.bars.add(r)
            self.values.add(label(f"{v:.2f}", x, base+h+.28, 28, c, True))
            self.names.add(label(n, x, base-.42, 30, c, True))
        self.all = VGroup(self.p.parts, self.bars, self.names)
        if numbers:
            self.all.add(self.values)


class AreaSquare:
    def __init__(self, filled=True):
        # Both dimensions partition at p = .60; area is exactly the product.
        left, top, side = -.20, 2.03, 4.4
        self.rects, self.labels = VGroup(), VGroup()
        for i, (xshare, yshare, dx, dy, pair, c) in enumerate([
                (P, P, 0, 0, "AA", GOLD), (Q, P, P, 0, "Aa", PURPLE),
                (P, Q, 0, P, "Aa", PURPLE), (Q, Q, P, P, "aa", TEAL)]):
            w, h = side*xshare, side*yshare
            x, y = left+side*dx+w/2, top-side*dy-h/2
            self.rects.add(Rectangle(width=w, height=h, stroke_color=c if filled else TEXT,
                                    stroke_width=2.5, fill_color=c,
                                    fill_opacity=.23 if filled else 0).move_to([x,y,0]))
            self.labels.add(VGroup(label(pair,x,y+.25,30,c,True),
                                   label(f"{xshare*yshare:.2f}",x,y-.28,28,c,True)))
        self.axes = VGroup(label("sperm", 2.0, 3.1, 28),
                           label("A: 0.60", left+side*P/2, 2.50, 26, GOLD),
                           label("a: 0.40", left+side*(P+Q/2), 2.50, 26, TEAL),
                           label("eggs", -2.1, 1.96, 28),
                           label("A: 0.60", -1.65, top-side*P/2, 26, GOLD),
                           label("a: 0.40", -1.65, top-side*(P+Q/2), 26, TEAL))
        self.tag = label("computed · invented numbers", CX, -3.2, 24)
        self.all = VGroup(self.axes, self.rects, self.labels, self.tag)


QUESTION = "Lopsided parents, same p.\nNext generation?"


def prediction(moving=False):
    bag = pool(moving)
    parents = Bars(PARENTS, xs=(-1.85,-.35,1.15), width=.85, base=-1.85, top=1.2)
    empty, qs = VGroup(), VGroup()
    for x in (3.05,4.30,5.55):
        empty.add(DashedVMobject(Rectangle(width=1.10,height=2.7,color=WHITE).move_to([x,-.50,0]),num_dashes=24))
        qs.add(label("?",x,-.25,40))
    titles = VGroup(label("parents",-.35,2.4,30),label("next generation",4.3,2.4,30),
                    label("computed · invented numbers", CX,3.25,24),
                    label("p = 0.50 + 0.20/2 = 0.60",-.35,-2.75,24,GOLD,True))
    question = label(QUESTION,CX,-3.18,30)
    # Two-line question sits below chart; arithmetic parks above it.
    titles[-1].move_to([-.35,1.85,0])
    return bag, parents, empty, qs, titles, question


def padlock(x,y,scale=1):
    shackle = Arc(radius=.24*scale, start_angle=0, angle=PI, color=WHITE, stroke_width=3).move_to([x,y+.28*scale,0])
    body = RoundedRectangle(width=.7*scale,height=.56*scale,corner_radius=.07,
                            color=WHITE,fill_color=WHITE,fill_opacity=.1).move_to([x,y,0])
    key = Dot([x,y,0],radius=.045*scale,color=WHITE)
    return VGroup(shackle,body,key)


def locks(y=1.7, captions=True):
    groups = VGroup()
    for i,(x,txt) in enumerate(zip((-1.8,0,1.8,3.6,5.4),
                         ("very large", "no migration", "no mutation", "random mating", "no selection"))):
        g = VGroup(padlock(x,y))
        if captions:
            # Fixed two-line captions preserve a readable font, with no collision.
            lines = txt.split(" ",1)
            g.add(label(f"{i+1}. {lines[0]}\n{lines[1]}",x,y-1.0,24))
        groups.add(g)
    return groups


class S00Title(TitleCard):
    TITLE = "Why Dominant Does Not Mean Common"
    LESSON = "Hardy-Weinberg: The Null Model of Evolution"

    def construct(self):
        bag = pool(values=False)
        # Ghost world without its labels, so no text sits under the title lines.
        world = VGroup(bag[0], bag[1], bag[2], AreaSquare(False).rects).set_opacity(.14)
        self.add(world)
        title = T("Why Dominant\nDoes Not Mean Common",44,font=TITLE_FONT).move_to([0,.25,0])
        lesson = label(self.LESSON,0,2.5,27)
        rule = Line(LEFT*1.2,RIGHT*1.2,color=GOLD,stroke_width=4).shift(DOWN*1.25)
        self.play(FadeIn(title),FadeIn(lesson),GrowFromCenter(rule),run_time=.45)
        self.wait(1.55)


class S01Question(SpokenScene):
    def construct(self):
        icons = VGroup(*[diploid(pair,-4.85,y,.65) for pair,y in zip(NAMES,(1.65,-.05,-1.75))])
        for icon in icons:
            icon.remove(icon[2])
        # The genotype labels are integrated into the three icons.
        self.add(icons,label("schematic",-4.85,-3.25,22))
        self.at("In 1908",lead=0)
        yule=label("Yule, 1908",CX,3.15,28)
        question=label("Does a dominant\nallele take over?",CX,-2.55,40)
        self.play(FadeIn(yule),FadeIn(question),run_time=.45)
        self.at("A dominant trait")
        halos=VGroup(*[Circle(.78,color=GOLD,stroke_width=6).move_to(icons[i][0]) for i in (0,1)])
        self.play(Create(halos),run_time=.65)
        badge=label("dominant trait",CX,1.85,34,GOLD)
        self.play(FadeIn(badge),run_time=.4)
        self.at("So should it spread")
        self.play(FadeOut(badge),run_time=.25)
        arrow=DashedVMobject(Arrow([-.1,-1.6,0],[3.65,1.45,0],buff=0,color=GOLD,stroke_width=5),num_dashes=16)
        target=label("? 3 in 4 ?",4.0,2.05,36,GOLD)
        self.play(Create(arrow),FadeIn(target),run_time=.7)
        self.at("Does dominance push")
        self.play(Indicate(question,scale_factor=1.03),run_time=.5)
        self.finish()


class S02Phenotypes(SpokenScene):
    def construct(self):
        self.add(pool(values=False))
        icons=VGroup(*[diploid(n,x,.35) for n,x in zip(NAMES,(-.8,1.8,4.4))])
        self.add(icons)
        self.at("First",lead=0)
        self.play(FadeIn(label("genotype: allele pair",CX,2.8,32)),run_time=.5)
        self.at("Every diploid individual")
        self.play(*[Indicate(i[1],scale_factor=1.12) for i in icons],run_time=.65)
        self.at("A dominant allele")
        halo=VGroup(*[Circle(.83,color=GOLD,stroke_width=5).move_to(icons[i][0]) for i in (0,1)])
        self.play(Create(halo),run_time=.5)
        dom=label("dominant trait",.5,-1.75,30,GOLD)
        self.play(FadeIn(dom),run_time=.4)
        self.at("Only homozygous recessives")
        self.play(Create(Circle(.83,color=TEAL,stroke_width=5).move_to(icons[2][0])),run_time=.5)
        self.play(FadeIn(label("recessive\ntrait",4.4,-1.85,28,TEAL)),
                  FadeIn(label("phenotype: visible trait",CX,-3.05,32)),run_time=.5)
        self.finish()


class S03GenePool(SpokenScene):
    def construct(self):
        self.add(pool(values=False))
        p=label("p = 0.60\nallele A",-.25,.75,38,GOLD,True)
        q=label("q = 0.40\nallele a",4.0,.75,38,TEAL,True)
        single=VGroup(bead("A",.42).move_to([.0,-1.1,0]),bead("a",.42).move_to([3.6,-1.1,0]))
        self.at("Now",lead=0)
        self.play(FadeIn(single),FadeIn(label("invented numbers",CX,-3.2,24)),run_time=.4)
        self.at("Every egg and sperm")
        self.play(FadeIn(label("one allele copy",CX,-2.1,32)),run_time=.6)
        self.at("Call the dominant")
        self.play(FadeIn(p),run_time=.5)
        self.at("and the recessive ShareQ")
        self.play(FadeIn(q),run_time=.5)
        self.at("Together")
        self.play(Write(eq1()),run_time=.8)
        self.finish()


class S04Square(SpokenScene):
    def construct(self):
        self.add(pool())
        square=AreaSquare(False)
        self.add(square.axes,square.rects,square.tag)
        self.at("Under random mating",lead=0)
        egg=bead("A").move_to([-3.6,.5,0]); sperm=bead("a").move_to([-3.6,-.4,0])
        self.add(egg,sperm)
        # Egg A (top row) meets sperm a (right column): the Aa cell, top right.
        self.play(egg.animate.move_to([2.95,.55,0]),sperm.animate.move_to([3.65,.55,0]),run_time=1.2)
        self.at("Multiply their shares")
        self.play(FadeOut(egg),FadeOut(sperm),run_time=.3)
        filled=AreaSquare()
        for old,new in zip(square.rects,filled.rects):
            self.play(Transform(old,new),run_time=.43)
        self.at("Four rectangles appear")
        self.play(LaggedStart(*[FadeIn(t) for t in filled.labels],lag_ratio=.18),run_time=1.05)
        self.finish()


class S05Equation(SpokenScene):
    def construct(self):
        self.add(pool())
        square=AreaSquare(); self.add(square.all)
        bars=Bars()
        self.at("The two heterozygote corners",lead=0)
        self.play(Indicate(square.rects[1]),Indicate(square.rects[2]),run_time=.7)
        self.at("so combine them")
        self.play(FadeOut(square.axes),FadeOut(square.labels),run_time=.25)
        self.play(ReplacementTransform(square.rects[0],bars.bars[0]),
                  ReplacementTransform(VGroup(square.rects[1],square.rects[2]),bars.bars[1]),
                  ReplacementTransform(square.rects[3],bars.bars[2]),run_time=1)
        self.add(bars.p.parts,bars.names,bars.values)
        self.at("That gives the formula")
        self.play(Write(eq1()),run_time=.6)
        self.at("p squared")
        self.play(Write(eq2()),run_time=.9)
        self.at("Dominance never enters")
        self.play(FadeIn(label("sum = 1.00",CX,1.7,28,mono=True)),run_time=.4)
        self.finish()


class S06Recount(SpokenScene):
    def construct(self):
        self.add(pool(),eq1(),eq2())
        bars=Bars(); self.add(bars.all)
        self.at("Now",lead=0)
        # Copy contributions use the same total-copy denominator, hence half of Aa.
        contributions=VGroup()
        for x,parts in zip((-.7,1.8,4.3),((('A',P*P),), (('A',P*Q),('a',P*Q)), (('a',Q*Q),))):
            group=VGroup()
            for a,v in parts:
                copies=bead(a) if len(parts)==2 else VGroup(bead(a).shift(LEFT*.3),bead(a).shift(RIGHT*.3))
                group.add(VGroup(copies,label(f"{v:.2f}",0,-.7,28,GOLD if a=='A' else TEAL,True)))
            group.arrange(RIGHT,buff=.6).move_to([x,-.25,0]);contributions.add(group)
        self.at("Each homozygote returns")
        self.play(FadeOut(bars.all),FadeIn(contributions[0]),FadeIn(contributions[2]),run_time=.7)
        self.at("and each heterozygote")
        self.play(FadeIn(contributions[1]),run_time=.6)
        self.at("The dominant share stays")
        # Keep the explanatory sums while representative copies return to the bag.
        copies=VGroup(*[bead(a).move_to([x,-.25,0]) for a,x in zip("AAaa",(-.7,1.5,2.1,4.3))])
        self.add(copies)
        self.play(*[b.animate.move_to([-4.85,.0,0]).set_opacity(0) for b in copies],
                  *[FadeOut(g) for g in contributions],run_time=.65)
        self.remove(copies)
        sums=VGroup(label("0.36 + 0.24 = 0.60",CX,.7,32,GOLD,True),
                    label("p = 0.60, unchanged",CX,-.25,34,GOLD),
                    label("q = 0.40",CX,-1.15,32,TEAL,True))
        self.play(FadeIn(sums),run_time=.4)
        self.at("Random mating reshuffles")
        self.play(FadeIn(label("Random mating reshuffles pairs,\nnot allele shares.",CX,-2.6,32)),run_time=.5)
        self.add(label("computed",CX,1.5,24))
        self.finish()


class S07PredictSetup(SpokenScene):
    def construct(self):
        bag,parents,empty,qs,titles,question=prediction(moving=False)
        self.add(bag,parents.all,*list(titles[:3]))
        self.at("What if the parents",lead=0)
        self.play(Indicate(parents.bars[0]),Indicate(parents.bars[2]),run_time=.7)
        self.at("Their allele share")
        self.play(FadeIn(titles[3]),run_time=.5)
        self.at("After one generation")
        self.play(Create(empty),FadeIn(qs),run_time=.6)
        self.at("what genotype shares appear")
        self.play(FadeIn(question),run_time=.45)
        self.finish()


class S08Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        bag,parents,empty,qs,titles,question=prediction(moving=False)
        self.add(bag,parents.all,empty,qs,titles,question)
        self.wait(5)


class S09Reveal(SpokenScene):
    def construct(self):
        bag,parents,empty,qs,titles,question=prediction(moving=False)
        self.add(bag,parents.all,empty,qs,titles,question)
        self.at("The exact same shares",lead=0)
        self.play(FadeOut(qs),FadeOut(question),run_time=.25)
        offspring=Bars(HW,xs=(3.05,4.3,5.55),width=.8,base=-1.85,top=.85)
        self.play(*[GrowFromEdge(b,DOWN) for b in offspring.bars],FadeOut(empty),run_time=.8)
        self.play(FadeIn(offspring.names),FadeIn(offspring.values),run_time=.35)
        # Consolidate the children before carrying the filled chart to the large canvas.
        self.remove(*offspring.bars,offspring.names,offspring.values)
        self.add(offspring.all)
        self.at("Eggs and sperm carry")
        self.play(FadeOut(parents.all),FadeOut(titles),run_time=.35)
        bars=Bars()
        self.play(ReplacementTransform(offspring.all,bars.all),run_time=.8)
        self.add(label("computed · invented numbers",CX,-3.2,24))
        self.play(FadeIn(eq1()),run_time=.5)
        self.at("In 1908")
        frame=RoundedRectangle(width=7.8,height=4.4,corner_radius=.15,color=WHITE).move_to([CX,-.6,0])
        self.play(Create(frame),FadeIn(label("Hardy-Weinberg equilibrium (1908)",CX,2.35,28)),run_time=.6)
        gen=label("generation 1",CX,1.9,26);self.add(gen)
        for n in (2,3):
            self.play(Transform(gen,label(f"generation {n}",CX,1.9,26)),run_time=.35)
            self.wait(.4)
        self.finish()


def flower(x,y,c):
    petals=VGroup(*[Circle(.16,color=c,fill_color=c,fill_opacity=.3).move_to(
        [x+.19*np.cos(a),y+.19*np.sin(a),0]) for a in np.linspace(0,TAU,5,endpoint=False)])
    return VGroup(Line([x,y-.25,0],[x,y-.85,0],color=TEXT,stroke_width=2),petals,Dot([x,y,0],radius=.07,color=TEXT))


class S10Counting(SpokenScene):
    def construct(self):
        self.add(pool(values=False))
        counts=(80,100,20)
        cards=VGroup(*[VGroup(flower(x,.65,c),label(f"{n} {gt}",x,-.65,32,c,True))
                       for x,n,gt,c in zip((-.7,1.8,4.3),counts,("RR","Rr","rr"),COLORS)])
        flowers=VGroup(*[c[0] for c in cards]);count_labels=VGroup(*[c[1] for c in cards])
        title=label("200 wildflowers",CX,2.8,36)
        self.add(title,flowers,count_labels,label("invented numbers · schematic",CX,-3.25,24))
        self.at("When real data",lead=0)
        self.at("always count allele copies directly")
        r=2*counts[0]+counts[1];a=2*counts[2]+counts[1]
        tallies=VGroup(label(f"2 × 80 + 100 = {r} R",CX,-1.6,28,GOLD,True),
                       label(f"2 × 20 + 100 = {a} r",CX,-2.35,28,TEAL,True))
        tokens=VGroup(*[bead(a).move_to([x+dx,.65,0]) for x,pair in zip((-.7,1.8,4.3),("RR","Rr","rr"))
                       for dx,a in zip((-.30,.30),pair)])
        self.play(FadeOut(flowers),FadeIn(tokens),run_time=.4)
        self.play(*[b.animate.move_to([-2.7,-1.6 if i<3 else -2.35,0]).set_opacity(0)
                    for i,b in enumerate([tokens[0],tokens[1],tokens[2],tokens[3],tokens[4],tokens[5]])],run_time=.6)
        self.remove(tokens)
        self.play(FadeIn(tallies),run_time=.4)
        self.at("Every diploid individual")
        copies=label("400 allele copies",CX,2.03,30)
        self.play(FadeIn(copies),run_time=.4)
        result=VGroup(label(f"{r}/400 → p = {r/400:.2f}",CX,-1.6,30,GOLD,True),
                      label(f"{a}/400 → q = {a/400:.2f}",CX,-2.35,30,TEAL,True))
        self.play(ReplacementTransform(tallies,result),run_time=.65)
        self.at("Never take a square root first")
        self.play(FadeOut(count_labels),run_time=.25)
        wrong=label("√(80/200)",.3,.25,34)
        cross=Cross(wrong,stroke_color=RED,stroke_width=5);cross.layout_ok="covered"
        self.play(FadeIn(wrong),Create(cross),FadeIn(label("count copies\ndirectly",3.9,.25,30)),run_time=.5)
        self.add(label("computed",CX,1.15,24))
        self.finish()


class S11Carriers(SpokenScene):
    def construct(self):
        self.add(pool())
        # Stacked areas are exact p², 2pq and q²; phenotype joins the first two.
        left,width,y=-2.2,8.0,.7
        segments=VGroup();start=left
        for v,c in zip(HW,COLORS):
            segments.add(Rectangle(width=width*v,height=1.18,stroke_color=c,fill_color=c,fill_opacity=.28)
                         .move_to([start+width*v/2,y,0]));start+=width*v
        dominant_formula=equation((("p²",GOLD),("+",TEXT),("2pq",PURPLE)),1.6,32).move_to([.65,1.6,0])
        dominant=VGroup(label("dominant trait",.65,2.25,30),dominant_formula)
        rec=VGroup(label("recessive\ntrait",5.16,2.08,27,TEAL),label("16%",5.16,.7,28,TEAL,True))
        self.add(segments,dominant,rec,label("invented numbers",CX,-3.3,24))
        self.at("Sometimes",lead=0)
        self.at("and equilibrium is assumed")
        self.play(FadeIn(label("assumes equilibrium",CX,3.25,32)),run_time=.5)
        self.at("Start with the recessive trait")
        self.play(Indicate(segments[2],scale_factor=1.015),FadeIn(label("q² = 0.16 → q = 0.40",CX,-.55,32,TEAL,True)),run_time=.65)
        self.at("Never take the square root")
        mark=label("no √",2.3,1.6,28,RED)   # beside p² + 2pq: never root the dominant phenotype
        self.play(FadeIn(mark),run_time=.4)
        self.at("From Q")
        self.play(FadeIn(label("p = 0.60",CX,-1.4,32,GOLD,True)),run_time=.45)
        self.at("and the hidden")
        self.play(FadeIn(label("carriers: 2pq = 0.48 (48%)",CX,-2.35,30,PURPLE,True)),run_time=.6)
        self.finish()


class S12FiveLocks(SpokenScene):
    def construct(self):
        bag=pool();self.add(bag,eq1(),eq2())
        items=locks(y=.9)
        ghosts=VGroup(*[g[0].copy().set_opacity(.15) for g in items]);self.add(ghosts)
        self.at("Holding that steady state",lead=0)
        self.add(label("five conditions",CX,-2.5,34))
        for i,(phrase,item) in enumerate(zip(("A very large population","no migration","no new mutations","random mating","and no natural selection"),items)):
            self.at(phrase)
            self.remove(ghosts[i])
            self.play(FadeIn(item,shift=DOWN*.12),run_time=.35)
        self.at("Picture them as five heavy locks")
        seal=RoundedRectangle(width=2.95,height=4.5,corner_radius=.8,color=WHITE,stroke_width=3).move_to([-4.85,-.25,0])
        self.play(Create(seal),run_time=.8)
        self.add(label("schematic",CX,-3.25,24))
        self.finish()


class S13Idea(SpokenScene):
    def construct(self):
        bag=pool();bars=Bars(base=-1.75,top=1.5)
        row=locks(y=.9,captions=False)
        self.add(bag,eq1(),eq2(),row,label("computed · invented numbers",CX,-3.62,22))
        self.add(RoundedRectangle(width=2.95,height=4.5,corner_radius=.8,color=WHITE,stroke_width=3).move_to([-4.85,-.25,0]))
        self.at("Keep this baseline",lead=0)
        self.play(row.animate.shift(DOWN*3.85),FadeIn(bars.all),run_time=.8)
        self.at("Dominance only sets")
        message=label("Dominance sets traits, not allele shares.",CX,1.75,28)
        self.play(FadeIn(message),run_time=.45)
        self.at("On its own")
        self.wait(.7)
        self.at("With all five locks shut")
        self.play(FadeOut(message),run_time=.35)
        self.play(Indicate(row,scale_factor=1.05),run_time=.65)
        self.at("Real populations always")
        self.play(row[4].animate.set_color(RED),Wiggle(row[4],scale_value=1.05,rotation_angle=.07),run_time=.8)
        self.finish()


class S14End(EndCard):
    LINE = "With all five locks shut, allele frequencies never change."
