"""Chapter 2: reciprocal crosses reveal where a gene sits.

Palette: ../CHAPTERS.md. Plot.pt, expected and chi2 follow the earlier
ap-chi-square film. Crosses enumerate gametes; all bar/gauge positions are
computed from the supplied brood. Biological cartoons are schematic.
"""
from bp_style import *
from itertools import product

PURPLE = "#9A72D0"
ORANGE = "#F29E4C"
WHITE = "#FFFFFF"
LESSON = "When Ratios Break: Linkage, Sex Linkage and Organelle Genes"
OBS = np.array([106, 94, 102, 98])
CRITICAL = 7.81
PX, CX = -4.85, 1.9


def expected(obs):
    return np.full(len(obs), sum(obs) / len(obs))


def chi2(obs):
    e = expected(obs)
    return float(sum((np.asarray(obs) - e) ** 2 / e))


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    return VGroup(RoundedRectangle(width=t.width+.42, height=t.height+.32,
                  corner_radius=.12, color=color, fill_color=BG,
                  fill_opacity=1, stroke_width=2).move_to(t), t)


def heading(s):
    return label(s, CX, 3.3, 34)


def scaffold(s, tag="schematic"):
    return VGroup(heading(s), Line([-2.95, -2.55, 0], [-2.95, 2.65, 0],
                  color=GREY, stroke_width=1.5), label(tag, PX, -3.3, 28))


def rod(symbol="X", allele="", x=0, y=0):
    c = BLUE if symbol in ("Y", "W") else GOLD if symbol in ("X", "Z") else WHITE
    h = .5 if symbol in ("Y", "W") else .8
    body = RoundedRectangle(width=.18, height=h, corner_radius=.08,
                            color=c, fill_color=c, fill_opacity=.9, stroke_width=1)
    body.move_to([x, y+.2, 0])
    text = label(symbol+allele, x, y-.46, 28, c)
    if allele:
        # Allele colour and chromosome colour encode different concepts.
        text = Text(symbol+allele, font=FONT, font_size=28, color=c,
                    t2c={allele: RED if allele == "⁺" else WHITE}).move_to(text)
    return VGroup(body, text)


def parent(mother=True, genes=("X⁺", "X⁺"), y=None, name=True):
    y = (1.35 if mother else -1.1) if y is None else y
    c = TEAL if mother else PURPLE
    outline = Circle(.88, color=c, stroke_width=3, fill_color=c, fill_opacity=.07) if mother else Square(1.76, color=c, stroke_width=3, fill_color=c, fill_opacity=.07)
    outline.move_to([PX, y, 0])
    contents = VGroup(*[rod(g[0], g[1:], PX+(i-(len(genes)-1)/2)*.65, y)
                        for i, g in enumerate(genes)])
    g = VGroup(outline, contents)
    if name:
        g.add(label("Mother" if mother else "Father", PX, y+1.18, 30, c))
    return g


def parents(mgenes=("X⁺", "X⁺"), fgenes=("Xʷ", "Y")):
    return VGroup(parent(True, mgenes), parent(False, fgenes))


def eye(color, x=0, y=0, radius=.25):
    return VGroup(Ellipse(width=radius*2.6, height=radius*1.9,
                         color=color, stroke_width=3, fill_color=color, fill_opacity=.18),
                  Dot(radius=radius*.48, color=color)).move_to([x, y, 0])


def fly_icon(color, x, y):
    # The earlier chi-square film's wing/body model, enlarged for eye phenotypes.
    wings = VGroup(Ellipse(width=.7, height=.36, color=TEXT, fill_opacity=.12).rotate(.55).shift(LEFT*.32),
                   Ellipse(width=.7, height=.36, color=TEXT, fill_opacity=.12).rotate(-.55).shift(RIGHT*.32))
    body = Ellipse(width=.32, height=.8, color=TEXT, fill_opacity=.2).shift(DOWN*.3)
    head = Circle(.23, color=TEXT).shift(UP*.22)
    eyes = VGroup(Dot(LEFT*.12+UP*.25, radius=.095, color=color),
                  Dot(RIGHT*.12+UP*.25, radius=.095, color=color))
    return VGroup(wings, body, head, eyes).scale(1.6).move_to([x, y, 0])


def cross_outcomes(maternal, paternal):
    """Gamete enumeration; sex and dominance determine the F1 cells."""
    out = {"daughters": [], "sons": []}
    for a, b in product(maternal, paternal):
        out["sons" if b == "Y" else "daughters"].append((a, b))
    result = []
    for sex in ("daughters", "sons"):
        genotypes = out[sex]
        red = sum("X⁺" in g for g in genotypes) / len(genotypes)
        g = genotypes[0]
        genotype = "".join(g) if sex == "sons" else "X⁺Xʷ"
        result.append((genotype, RED if red else WHITE, 100*max(red, 1-red)))
    return result


def reciprocal_row(maternal, paternal, y, description):
    title = label(description, CX, y+.83, 28)
    cells = VGroup()
    for x, (genotype, c, pct) in zip((-.05, 4.05), cross_outcomes(maternal, paternal)):
        cells.add(VGroup(eye(c, x, y+.08, .29),
                         label(genotype, x, y-.55, 30, c),
                         label(f"{'red' if c == RED else 'white'} · {pct:.0f}%", x, y-1.05, 28, c)))
    return title, cells


def cross_frame():
    return VGroup(label("F1 daughters", -.05, 2.55, 30),
                  label("F1 sons", 4.05, 2.55, 30),
                  Line([-2.35, -.25, 0], [6.25, -.25, 0], color=GREY, stroke_width=1.5),
                  label("computed", CX, -3.25, 28))


class Plot:
    """Affine data-to-scene helper reused from ap-chi-square/scenes.py."""
    def __init__(self, box, xr, yr):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr
        self.parts = VGroup(Line(self.pt(xr[0], yr[0]), self.pt(xr[1], yr[0]), color=GREY),
                            Line(self.pt(xr[0], yr[0]), self.pt(xr[0], yr[1]), color=GREY))

    def pt(self, x, y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0), 0.])


def brood_chart():
    p = Plot((-1.7, 6.15, -1.35, 2.25), (0, 4), (0, 130))
    axes = VGroup(p.parts, label("0", -2.05, -1.35), label("flies", -1.65, 2.6),
                  label("simulated brood · 400 flies", CX, 3.3, 32),
                  label("computed", PX, -3.3, 28))
    bars, nums, names = VGroup(), VGroup(), VGroup()
    for i, (o, name, c) in enumerate(zip(OBS, ("red ♀", "white ♀", "red ♂", "white ♂"), (RED, WHITE, RED, WHITE))):
        x = p.pt(i+.5, 0)[0]
        h = p.pt(0, o)[1]-p.y0
        bars.add(Rectangle(width=1.06, height=h, color=c, fill_color=c, fill_opacity=.7).move_to([x,p.y0+h/2,0]))
        nums.add(label(str(o), x, max(p.y0+h, p.pt(0,100)[1])+.38, 30, c, True))
        names.add(label(name, x, -1.78, 28, c))
    ye = p.pt(0, expected(OBS)[0])[1]
    baseline = VGroup(DashedLine([-1.7, ye, 0], [6.15, ye, 0], color=WHITE),
                      label("100 expected · 1:1:1:1", CX, 2.68, 28, WHITE))
    # Separate numerical ruler below the chart: exact statistic and AP cutoff.
    gx0, gx1, gy = -1.55, 5.85, -2.6
    xx = lambda v: gx0+(gx1-gx0)*v/9
    ruler = VGroup(Line([gx0,gy,0], [gx1,gy,0], color=TEXT),
                   Line([xx(CRITICAL),gy-.15,0], [xx(CRITICAL),gy+.15,0], color=WHITE, stroke_width=3),
                   label("7.81", xx(CRITICAL), gy-.42, 28))
    pointer = Triangle(color=GREEN, fill_opacity=1).scale(.13).rotate(PI).move_to([xx(chi2(OBS)),gy+.26,0])
    verdict = label(f"χ² = {chi2(OBS):.2f} · df = 3 · fail to reject", CX, -3.45, 28, GREEN)
    return axes, bars, nums, names, baseline, ruler, pointer, verdict


def organelles(color=TEAL, n=5, x=0, y=0, spread=.65):
    # Abstract organelle blocks, no internal molecular drawings.
    pts = [(-.55,.25),(.12,.48),(.52,.05),(-.28,-.42),(.4,-.45),(-.58,-.08),(.03,-.05)]
    return VGroup(*[Ellipse(width=.29, height=.15, color=color, fill_color=color,
                   fill_opacity=.8, stroke_width=1.5).rotate((i%3-1)*.6)
                   .move_to([x+pts[i][0]*spread, y+pts[i][1]*spread, 0]) for i in range(n)])


def egg(x, y, color=TEAL, n=6, r=.85):
    return VGroup(Circle(r, color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=.06).move_to([x,y,0]),
                  organelles(color,n,x,y,spread=r))


def sperm(x,y):
    return VGroup(Ellipse(width=.23,height=.35,color=PURPLE,fill_opacity=.25).move_to([x,y,0]),
                  ArcBetweenPoints([x,y-.18,0],[x+.65,y-.55,0],angle=.7,color=PURPLE))


def leaf(variegated, x,y, size=1):
    # Elliptical leaf silhouette and white sectors are a schematic phenotype.
    silhouette = Ellipse(width=1.05*size,height=1.65*size,color=GREEN,
                         fill_color=GREEN,fill_opacity=.85,stroke_width=2).rotate(-.4).move_to([x,y,0])
    g = VGroup(silhouette)
    if variegated:
        for dx,dy,w,h in ((-.14,.33,.36,.45),(.19,-.16,.36,.55),(-.13,-.43,.26,.26)):
            g.add(Ellipse(width=w*size,height=h*size,color=WHITE,fill_color=WHITE,fill_opacity=1,stroke_width=0)
                  .rotate(-.4).move_to([x+dx*size,y+dy*size,0]))
    return g


def child(x,y,variant=None,count=3,question=False,sex="♀",mixed=False):
    outline = Circle(.57, color=TEXT, stroke_width=2).move_to([x,y,0]) if sex == "♀" else Square(1.14,color=TEXT,stroke_width=2).move_to([x,y,0])
    content = label("?",x,y,36) if question else organelles(variant or TEAL,count,x,y,.64)
    if mixed:
        content = organelles(TEAL,6,x,y,.64)
        for m in content[:count]:
            m.set_color(ORANGE)
    return VGroup(outline,content)


DADY = -1.42


def prediction_frame():
    world = scaffold("Mitochondrial inheritance")
    mom = VGroup(egg(PX,1.35),label("Mother",PX,2.53,30,TEAL),label("normal",PX,.24,28,TEAL))
    # Father sits 0.2 lower than the carried world so "normal" (mother's tag) never reads as "normal Father".
    dad = VGroup(Square(1.55,color=PURPLE,stroke_width=3).move_to([PX,DADY,0]),
                 organelles(ORANGE,4,PX,DADY,.85),label("Father",PX,DADY+1.06,30,PURPLE),sperm(-3.65,DADY-.03))
    kids = VGroup(*[child(x,.55,question=True,sex="♀" if i<2 else "♂") for i,x in enumerate((-1.35,.8,2.95,5.1))])
    readout = label("fraction from father: ?",CX,-.75,34)
    question = label("Predict: father has a mitochondrial trait.\nWhat fraction of his children\ninherit it from him?",CX,-2.32,30)
    return world,mom,dad,kids,readout,question


class S00Title(TitleCard):
    TITLE = "When one parent counts differently"
    LESSON = LESSON

    def construct(self):
        p = parents()
        rows = VGroup(*[RoundedRectangle(width=8.4,height=1.55,corner_radius=.15,color=GREY,stroke_opacity=.35)
                        .move_to([CX,y,0]) for y in (.85,-1.15)])
        self.add(p,rows)
        lesson = label(self.LESSON,0,3.35,22)
        title = label("When one parent\ncounts differently",CX,.7,44)
        title.add_background_rectangle(color=BG,opacity=.95,buff=.25)
        rule = Line([-1.3,-.65,0],[5.1,-.65,0],color=GOLD,stroke_width=3)
        self.play(FadeIn(title),FadeIn(lesson),Create(rule),run_time=.55)
        self.play(Indicate(p[0][0],color=TEAL,scale_factor=1.025),run_time=.55)
        self.wait(.9)


class S01Question(SpokenScene):
    def construct(self):
        stage = scaffold("Swap the parents")
        p = parents(("A","A"),("a","a"))
        # A dominant homozygote × recessive homozygote gives 100% Aa either way.
        rows = VGroup(*[VGroup(label(name,CX,y+.65,30),
                      Rectangle(width=6.7,height=.48,color=WHITE,fill_opacity=.65).move_to([CX,y,0]),
                      label("Aa · 100%",CX,y-.6,30,WHITE))
                      for name,y in (("Cross 1: AA × aa",1.05),("Cross 2: aa × AA",-1.3))])
        self.add(stage,p)
        self.at("Cross two parents")
        self.play(FadeIn(rows[0]),run_time=.6)
        self.at("Now swap")
        self.play(FadeOut(p[0][2]),FadeOut(p[1][2]),run_time=.15)
        self.play(Swap(p[0][1],p[1][1]),FadeIn(rows[1]),run_time=.6)
        self.play(FadeIn(p[0][2]),FadeIn(p[1][2]),run_time=.15)
        self.at("Usually the offspring")
        same = label("identical both ways · computed",CX,-2.55,28,WHITE)
        self.play(FadeIn(same),run_time=.4)
        self.at("Why can swapping")
        self.play(FadeOut(same),run_time=.2)
        q = label("Why can swapping parents\nchange offspring?",CX,-2.85,34)
        self.play(FadeIn(q),run_time=.4)
        self.at("change the offspring")
        unknown = VGroup(label("?",.1,-1.3,38),label("?",3.9,-1.3,38))
        self.play(FadeOut(rows[1][1]),FadeOut(rows[1][2]),FadeIn(unknown),run_time=.35)
        self.finish()


class S02Morgan(SpokenScene):
    def construct(self):
        stage = scaffold("Drosophila · 1910")
        p = parents((),())
        flies = VGroup(fly_icon(RED,-.3,1.25),fly_icon(WHITE,4.05,1.25))
        self.add(stage,p,flies)
        self.at("Thomas Hunt Morgan")
        self.play(FadeIn(label("Morgan’s reciprocal crosses",CX,-2.6,30)),run_time=.4)
        self.at("Red eyes are dominant")
        red = label("X⁺ red\ndominant",-.3,-.5,30,RED)
        white = label("Xʷ white\nrecessive",4.05,-.5,30,WHITE)
        self.play(FadeIn(red),FadeIn(white),run_time=.45)
        self.at("The gene sits")
        genes = parents()
        self.play(FadeIn(genes[0][1]),FadeIn(genes[1][1]),run_time=.5)
        self.at("Females carry two X copies")
        self.play(FadeIn(label("XX female",CX,-1.3,30,GOLD)),Indicate(genes[0][1],scale_factor=1.08),run_time=.55)
        self.at("while males carry")
        self.play(FadeIn(label("XY male",CX,-1.85,30,BLUE)),Indicate(genes[1][1],scale_factor=1.08),run_time=.55)
        self.finish()


class S03Reciprocal(SpokenScene):
    def construct(self):
        stage = scaffold("Same gene, swapped parents")
        p = parents()
        frame = cross_frame()
        r1,c1 = reciprocal_row(("X⁺","X⁺"),("Xʷ","Y"),1.1,"X⁺X⁺ mother × XʷY father")
        r2,c2 = reciprocal_row(("Xʷ","Xʷ"),("X⁺","Y"),-1.35,"XʷXʷ mother × X⁺Y father")
        self.add(stage,p,frame,r1)
        self.at("and every daughter")
        self.play(FadeIn(c1),run_time=.55)
        self.at("Now swap the parents")
        self.play(FadeOut(p[0][1]),FadeOut(p[1][1]),run_time=.3)
        new = parents(("Xʷ","Xʷ"),("X⁺","Y"))
        self.play(FadeIn(new[0][1]),FadeIn(new[1][1]),FadeIn(r2),run_time=.5)
        self.at("give red")
        self.play(FadeIn(c2[0]),run_time=.4)
        self.at("but white")
        self.play(FadeIn(c2[1]),run_time=.4)
        self.finish()


class S04Hemizygous(SpokenScene):
    def construct(self):
        stage = scaffold("Track the X")
        p = parents(("Xʷ","Xʷ"),("X⁺","Y"))
        d = VGroup(Circle(.94,color=TEAL).move_to([.1,.7,0]),label("daughter",.1,2.1,30))
        s = VGroup(Square(1.88,color=PURPLE).move_to([4.2,.7,0]),label("son",4.2,2.1,30))
        self.add(stage,p,d,s)
        self.at("Track the X chromosome")
        # Diagonal transfer paths land in two vertically separated destinations.
        # The mother-to-son path runs below the daughter's cell, clear of labels.
        path1 = VGroup(Line([PX+.95,.9,0],[-2.5,-.65,0],color=TEAL),
                       Arrow([-2.5,-.65,0],[3.15,-.25,0],color=TEAL,buff=.1))
        path2 = Arrow([PX+.95,-1.4,0],[-1,-.3,0],color=PURPLE,buff=.15)
        self.play(Create(path1),Create(path2),run_time=.5)
        self.at("A son gets")
        mx = rod("X","ʷ",PX,1.35)
        fy = rod("Y","",PX,-1.1)
        fx = rod("X","⁺",PX,-1.1)
        dx = rod("X","ʷ",.1-.3,.7)
        self.add(mx)
        self.play(mx.animate.move_to(rod("X","ʷ",3.9,.7)),FadeIn(dx),run_time=.8)
        self.at("and his Y")
        self.add(fy,fx)
        self.play(fy.animate.move_to(rod("Y","",4.55,.7)),fx.animate.move_to(rod("X","⁺",.45,.7)),run_time=.8)
        self.at("With just one X copy")
        self.play(FadeOut(path1),FadeOut(path2),FadeIn(label("no father-to-son X transfer",CX,-1.15,28)),
                  FadeIn(label("criss-cross inheritance",CX,-3.2,28)),run_time=.4)
        self.at("males are hemazigous")
        self.play(FadeIn(stamp("hemizygous: one X copy",CX,-2.15,GOLD,32)),run_time=.5)
        self.at("so any recessive allele")
        self.play(FadeIn(eye(WHITE,4.2,-.65,.21)),run_time=.35)
        self.finish()


class S05F2check(SpokenScene):
    def construct(self):
        p = parents(("X⁺","Xʷ"),("Xʷ","Y"))
        axes,bars,nums,names,baseline,ruler,pointer,verdict = brood_chart()
        neutral = VGroup(*[Rectangle(width=1.06,height=3.6*100/130,color=WHITE,fill_opacity=.08)
                          .move_to([b.get_x(),-1.35+(3.6*100/130)/2,0]) for b in bars])
        self.add(p,axes,names,neutral)
        self.at("Cross those red daughters")
        self.play(FadeIn(label("X⁺Xʷ × XʷY",PX,-2.5,28)),run_time=.4)
        self.at("The sex linked model")
        # Neutral equal-height silhouettes precede the prediction label.
        self.play(Indicate(neutral,scale_factor=1.01,color=WHITE),run_time=.5)
        self.at("four equal classes")
        self.play(FadeIn(baseline),run_time=.4)
        self.at("A simulated brood")
        self.play(ReplacementTransform(neutral,bars),FadeIn(nums),run_time=.75)
        self.at("so chi square")
        self.play(Create(ruler),FadeIn(pointer),run_time=.4)
        self.at("fails to reject")
        self.play(FadeIn(verdict),run_time=.4)
        self.finish()


class S06ZwBees(SpokenScene):
    def construct(self):
        stage = scaffold("Other sex-determination systems")
        p = parents((),())
        self.add(stage,p)
        self.at("Not every animal")
        bird = VGroup(label("Birds · ZW",CX,2.5,34),
                      Square(1.8,color=PURPLE).move_to([-.15,.8,0]),
                      Circle(.9,color=TEAL).move_to([4,.8,0]),
                      rod("Z",x=-.5,y=.8),rod("Z",x=.2,y=.8),
                      rod("Z",x=3.65,y=.8),rod("W",x=4.35,y=.8))
        self.play(FadeIn(bird[1:]),run_time=.65)
        self.at("In birds")
        self.play(FadeIn(bird[0]),FadeIn(label("ZZ male",-.15,-.65,30)),FadeIn(label("ZW female",4,-.65,30)),run_time=.45)
        self.at("Females have one Z")
        note = stamp("female: hemizygous",CX,-1.7,GOLD,30)
        self.play(FadeIn(note),Indicate(bird[5],scale_factor=1.07),run_time=.5)
        self.at("recessive Z link traits")
        trait = label("recessive Z-linked traits\nshow more in females",CX,-2.7,30)
        self.play(FadeIn(trait),run_time=.4)
        self.at("In honeybees")
        self.play(*[FadeOut(m) for m in list(self.mobjects) if m not in (stage,p)],run_time=.3)
        eggs = VGroup(egg(-.2,1.05,n=0,r=.65),egg(4.05,1.05,n=0,r=.65))
        self.play(FadeIn(eggs),FadeIn(label("Honeybees · haplodiploid",CX,2.5,32)),run_time=.45)
        self.at("fertilized eggs")
        female = VGroup(label("fertilised",-.2,1.95,28),Arrow([-.2,.3,0],[-.2,-.55,0],color=TEAL,buff=.12),
                        stamp("diploid female · 32",-.2,-1.4,TEAL,30))
        self.play(FadeIn(female),run_time=.55)
        self.at("while unfertilized eggs")
        male = VGroup(label("unfertilised",4.05,1.95,28),Arrow([4.05,.3,0],[4.05,-.55,0],color=BLUE,buff=.12),
                      stamp("haploid drone · 16",4.05,-1.4,BLUE,30))
        self.play(FadeIn(male),run_time=.55)
        self.finish()


class S07Organelles(SpokenScene):
    def construct(self):
        stage = scaffold("Outside the nucleus")
        p = parents((),())
        self.add(stage,p)
        self.at("Now leave the nucleus")
        cytoplasm = Ellipse(width=7.9,height=4.5,color=TEAL,fill_color=TEAL,fill_opacity=.04).move_to([CX,.2,0])
        nucleus = Circle(.56,color=GREY,stroke_opacity=.4).move_to([CX,.2,0])
        mito = organelles(TEAL,5,.35,.5,1.65)
        chloro = organelles(GREEN,4,3.9,.5,1.65)
        for m in (*mito,*chloro):
            m.scale(1.6)
        self.play(Create(cytoplasm),FadeIn(nucleus),FadeIn(mito),FadeIn(chloro),run_time=.8)
        self.at("Mitochondria and chloroplasts")
        names = VGroup(label("mitochondria",-.05,2.65,28,TEAL),label("chloroplasts",4,2.65,28,GREEN))
        self.play(FadeIn(names),run_time=.45)
        self.at("carry their own DNA")
        dna = label("their own DNA",CX,-1.1,32)
        self.play(FadeIn(dna),run_time=.4)
        self.at("Cells share these organelles")
        daughters = VGroup(Circle(1.5,color=TEAL).move_to([-.25,.25,0]),
                           Circle(1.5,color=TEAL).move_to([4.05,.25,0]))
        positions = [(-.8,.8),(3.5,.9),(.2,-.3),(4.55,-.35),(-.6,-.65),
                     (4.5,.65),(.35,.65),(3.55,-.5),(-.75,-.05)]
        self.play(Transform(cytoplasm,daughters),FadeOut(nucleus),FadeOut(names),
                  dna.animate.move_to([CX,-1.8,0]),
                  *[m.animate.move_to([x,y,0]) for m,(x,y) in zip((*mito,*chloro),positions)],run_time=1.1)
        self.at("do not follow Mendelian ratios")
        note = label("random sorting\nnot Mendelian ratios",CX,-2.65,30)
        self.play(FadeIn(note),run_time=.4)
        self.at("Eggs pack the cytoplasm")
        self.play(FadeOut(VGroup(cytoplasm,nucleus,mito,chloro,names,dna,note)),run_time=.3)
        greens = organelles(GREEN,3,-.4,.5,1.15)
        for m,pos in zip(greens,((-.85,.25),(-.3,-.05),(.1,.7))):
            m.move_to([*pos,0])
        ov = VGroup(egg(-.4,.5,n=4,r=.95),greens,label("ovule",-.4,2,30,TEAL))
        animal = VGroup(egg(2.25,.5,n=6,r=.95),label("animal egg",2.25,2,30,TEAL))
        self.play(FadeIn(ov),FadeIn(animal),run_time=.6)
        self.at("while pollen or sperm")
        paternal = VGroup(sperm(4.8,.75),Circle(.35,color=PURPLE).move_to([5.65,-.3,0]),
                          label("sperm / pollen",4.75,-1.1,28,PURPLE),
                          label("organelle DNA typically\nnot passed on",CX,-2.5,30))
        self.play(FadeIn(paternal),run_time=.5)
        self.finish()


class S08Variegated(SpokenScene):
    def construct(self):
        stage = scaffold("Chloroplast inheritance · computed")
        p = parents((),())
        motherleaf = leaf(True,PX,1.35,.8)
        fatherleaf = leaf(False,PX,-1.1,.8)
        big = leaf(True,CX,.3,2.25)
        self.add(stage,p,motherleaf,fatherleaf,big)
        self.at("Watch a variegated leaf")
        self.play(Indicate(big,scale_factor=1.03),run_time=.5)
        self.at("chloroplast DNA")
        self.play(FadeIn(label("chloroplast DNA",CX,-2.3,32,GREEN)),run_time=.4)
        self.at("Variegated seed parents")
        self.play(*[FadeOut(m) for m in list(self.mobjects) if m not in (stage,p,motherleaf,fatherleaf)],run_time=.3)
        r1 = VGroup(label("Variegated seed × green pollen",CX,2.35,28),
                    leaf(True,-.65,.9,.8),Arrow([.1,.9,0],[1.15,.9,0],color=TEAL,buff=.1),
                    leaf(True,2.15,.9,1),leaf(True,4.6,.9,1))
        self.play(FadeIn(r1[:3]),run_time=.45)
        self.at("give variegated offspring")
        self.play(FadeIn(r1[3:]),run_time=.45)
        self.at("Swap the parents")
        self.play(FadeOut(motherleaf),FadeOut(fatherleaf),run_time=.25)
        self.play(FadeIn(leaf(False,PX,1.35,.8)),FadeIn(leaf(True,PX,-1.1,.8)),run_time=.35)
        r2 = VGroup(label("Green seed × variegated pollen",CX,-.55,28),
                    leaf(False,-.65,-1.65,.8),Arrow([.1,-1.65,0],[1.15,-1.65,0],color=TEAL,buff=.1),
                    leaf(False,2.15,-1.65,1),leaf(False,4.6,-1.65,1))
        self.at("green seed parents")
        self.play(FadeIn(r2[:3]),run_time=.4)
        self.at("give green offspring")
        self.play(FadeIn(r2[3:]),run_time=.4)
        self.at("Maternal organelle inheritance")
        hedge = label("maternal transmission is typical",CX,-3.05,28,TEAL)
        self.play(FadeIn(hedge),run_time=.4)
        self.at("though exceptions occur")
        self.play(Transform(hedge,label("typical; exceptions in some plants",CX,-3.05,28,TEAL)),run_time=.4)
        self.finish()


class S09Question(SpokenScene):
    def construct(self):
        world,mom,dad,kids,readout,question = prediction_frame()
        self.add(world,mom,kids)
        self.at("Now test the animal side")
        self.play(FadeIn(dad[0]),FadeIn(dad[3]),run_time=.45)
        self.at("A father carries")
        self.play(FadeIn(dad[1:3]),run_time=.45)
        self.at("while the mother")
        self.play(Indicate(mom[0][1],scale_factor=1.12,color=TEAL),run_time=.65)
        self.at("What fraction of his children")
        self.play(FadeIn(readout),FadeIn(question),run_time=.6)
        self.finish()


class S10Predict(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*prediction_frame())
        # The question holds still; a TEAL countdown ring unwinds over the 5-s pause.
        clock = Circle(radius=.4, color=TEAL, stroke_width=6).move_to([6.25,-.75,0]).rotate(PI/2)
        self.add(clock)
        self.play(Uncreate(clock), run_time=5, rate_func=linear)


class S11Reveal(SpokenScene):
    def construct(self):
        world,mom,dad,kids,readout,question = prediction_frame()
        self.add(world,mom,dad,kids,readout,question)
        self.at("Typically none")
        resolved = label("typically 0 (none)",CX,-.75,36,TEAL)
        self.play(FadeOut(readout),FadeOut(question),FadeIn(resolved),run_time=.45)
        self.at("Animal mitochondria")
        toplabel = label("affected father × unaffected mother",CX,2.1,28)
        normal = VGroup(*[child(x,.55,sex="♀" if i<2 else "♂") for i,x in enumerate((-1.35,.8,2.95,5.1))])
        particles = VGroup(*[organelles(TEAL,3,PX,1.35,.64) for _ in range(4)])
        self.add(particles)
        self.play(*[o.animate.move_to(t[1]) for o,t in zip(particles,normal)],run_time=1.1)
        self.play(FadeOut(particles),ReplacementTransform(kids,normal),FadeIn(toplabel),run_time=.25)
        self.at("An affected father typically")
        fatherline = label("father’s variant → no children",CX,-1.5,30,ORANGE)
        self.play(FadeIn(fatherline),run_time=.4)
        self.at("An affected mother typically")
        self.play(FadeOut(fatherline),FadeOut(resolved),run_time=.3)
        # Heteroplasmic mother: the children's unequal shares can only come from a mix in her.
        newmom = egg(PX,1.35,TEAL,7)
        for m in newmom[1][:5]:
            m.set_color(ORANGE)
        newdad = organelles(TEAL,4,PX,DADY,.85)
        self.play(ReplacementTransform(mom[0],newmom),ReplacementTransform(dad[1],newdad),
                  Transform(mom[2],label("both kinds",PX,.24,28,ORANGE)),run_time=.45)
        rowlabel = label("affected mother × unaffected father",CX,-.8,28)
        second = VGroup(*[child(x,-2.05,variant=ORANGE,count=n,sex="♀" if i<2 else "♂",mixed=True)
                         for i,(x,n) in enumerate(zip((-1.35,.8,2.95,5.1),(2,5,3,6)))])
        self.play(FadeIn(rowlabel),*[FadeIn(c[0]) for c in second],run_time=.4)
        travelling = VGroup(*[c[1].copy().move_to([PX,1.35,0]) for c in second])
        self.add(travelling)
        self.play(*[m.animate.move_to(c[1]) for m,c in zip(travelling,second)],run_time=1)
        self.remove(travelling)
        self.add(second)
        self.at("Random sorting into eggs")
        self.play(*[Indicate(c[0],scale_factor=1.06,color=ORANGE) for c in second],run_time=.7)
        self.at("each child a different share")
        self.play(FadeIn(label("typically all children · different shares",CX,-3.12,28,ORANGE)),run_time=.4)
        self.finish()


class S12Idea(SpokenScene):
    def construct(self):
        stage = scaffold("Where does the gene sit?")
        p = parents((),())
        self.add(stage,p)
        # The organelle world carries into the recap, then resolves row by row.
        icons = VGroup(rod("A",x=-1.4,y=1.6),
                       VGroup(rod("X",x=-1.75,y=-.1),rod("Y",x=-1.05,y=-.1)),
                       egg(-1.4,-1.8,n=3,r=.5))
        # Same unequal variant shares as s11's affected-mother row (2, 5, 3, 6 of 6).
        preview = VGroup(*[child(x,1.25,variant=TEAL,count=3,sex="♀" if i<2 else "♂")
                           for i,x in enumerate((-1.35,.8,2.95,5.1))],
                         *[child(x,-1.2,variant=ORANGE,count=n,sex="♀" if i<2 else "♂",mixed=True)
                           for i,(x,n) in enumerate(zip((-1.35,.8,2.95,5.1),(2,5,3,6)))],
                         label("affected father",CX,2.2,28,PURPLE),label("affected mother",CX,-.15,28,TEAL))
        self.add(preview)
        self.at("So when swapping parents")
        self.play(Indicate(preview[0][0],color=TEAL,scale_factor=1.04),run_time=.4)
        self.at("check where the gene sits")
        self.play(FadeOut(preview),FadeIn(icons),run_time=.6)
        self.at("Otosomes treat both parents alike")
        r1 = VGroup(label("autosome",2.5,1.9,32,WHITE),label("identical both ways",2.5,1.25,30,WHITE))
        self.play(FadeIn(r1),run_time=.5)
        self.at("Sex chromosomes split offspring")
        r2 = VGroup(label("sex chromosome",2.5,.2,32,GOLD),label("splits by sex",2.5,-.45,30))
        self.play(FadeIn(r2),run_time=.5)
        self.at("and organelle genes typically")
        r3 = VGroup(label("organelle",2.5,-1.5,32,TEAL),label("typically follows mother",2.5,-2.15,30,TEAL))
        self.play(FadeIn(r3),run_time=.5)
        self.at("Reciprocal crosses scored by sex")
        self.play(FadeIn(label("Reciprocal crosses, scored by sex,\nhelp tell all three apart.",CX,-3.17,30)),run_time=.6)
        self.finish()


class S13End(EndCard):
    # A full statement from the closing narration, within the twelve-word limit.
    LINE = "Reciprocal crosses, scored by sex, help tell all three apart."
