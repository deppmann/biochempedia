"""Rooms That Were Once Cells: word-timed, schematic cellular evidence.

Geometry is schematic throughout. The sole quantitative graphic uses 13/1000
exactly; no phylogenetic branch lengths represent measured distances.
House Text/label/stamp conventions follow ap-chi-square/scenes.py.
"""
from bp_style import *

ORANGE = "#F29E4C"
PURPLE = "#B794F4"
WHITE = "#F4F5FA"
BG = "#0D1422"
config.background_color = BG


def label(s, x, y, size=28, color=TEXT):
    return T(s, size, color).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width+.45, height=t.height+.34,
                         corner_radius=.12, stroke_color=color, stroke_width=2,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


def heading(s):
    return label(s, 0, 3.28, 34)


def foot(s="schematic"):
    return label(s, -3.55, -3.16, 28)


def ribosome(notched=False):
    # Silhouettes are cartoons of machines, never molecular structures.
    if notched:
        top = Polygon([-.36, 0, 0], [-.30, .25, 0], [-.10, .34, 0],
                      [0, .16, 0], [.13, .34, 0], [.32, .23, 0], [.36, 0, 0])
    else:
        top = VMobject().set_points_as_corners(
            [[.36*np.cos(t), .34*np.sin(t), 0] for t in np.linspace(0, PI, 30)] + [[.36, 0, 0]])
    top.set_fill(TEAL, .85).set_stroke(TEAL, 2)
    base = RoundedRectangle(width=.65, height=.15, corner_radius=.06,
                            fill_color=TEAL, fill_opacity=.9, stroke_width=0).shift(DOWN*.13)
    return VGroup(top, base)


def protein(x, y, color=BLUE):
    return VGroup(*[RoundedRectangle(width=.18, height=.14, corner_radius=.03,
                  fill_color=color, fill_opacity=1, stroke_width=0).move_to([x+i*.21, y, 0])
                   for i in range(4)])


def drug(x, y):
    return Polygon([-.15, .18, 0], [.17, .18, 0], [0, -.13, 0],
                   color=PURPLE, fill_opacity=1).move_to([x, y, 0])


def organelle(kind="mito", w=1.85, h=1.12, kit=True):
    c = ORANGE if kind == "mito" else GREEN
    outer = Ellipse(width=w, height=h, color=WHITE, stroke_width=5,
                    fill_color=c, fill_opacity=.12)
    inner = Ellipse(width=w-.20, height=h-.20, color=(c if kind == "mito" else WHITE), stroke_width=3)
    folds = VGroup()
    if kind == "mito":
        for x in np.linspace(-w*.27, w*.27, 4):
            folds.add(VMobject().set_points_smoothly([
                [x-.12, h*.31, 0], [x-.04, h*.05, 0],
                [x+.12, -h*.17, 0], [x+.20, -h*.31, 0]]).set_stroke(c, 3))
    else:
        for x in [-w*.24, w*.24]:
            for y in [-.14, 0, .14]:
                folds.add(Line([x-.21, y, 0], [x+.21, y, 0], color=c, stroke_width=5))
    dna = Ellipse(width=w*.26, height=h*.21, color=GOLD, stroke_width=3).shift(DOWN*h*.23)
    rib = ribosome(True).scale(.38).shift(RIGHT*w*.24+DOWN*h*.18)
    g = VGroup(outer, inner, folds, dna, rib)
    g.outer, g.inner, g.folds, g.dna, g.rib = outer, inner, folds, dna, rib
    if not kit:
        dna.set_opacity(0)
        rib.set_opacity(0)
    return g


class Cell:
    """Same landmarks and positions in every carried cellular cutaway."""
    def __init__(self, plant=True, x=-3.55, y=0, w=5.25, h=5.55, kit=True):
        self.wall = RoundedRectangle(width=w, height=h, corner_radius=.85,
                     color=WHITE, stroke_width=6, fill_color=BLUE, fill_opacity=.075)
        self.nucleus = VGroup(Ellipse(width=1.65, height=1.45, color=WHITE, stroke_width=4,
                               fill_color=BLUE, fill_opacity=.25))
        self.genes = VGroup(*[VMobject().set_points_as_corners([
            [i*.33-.33, -.33, 0], [i*.33-.18, -.10, 0],
            [i*.33-.33, .13, 0], [i*.33-.18, .35, 0]]).set_stroke(GOLD, 5) for i in range(3)])
        self.nucleus.add(self.genes).shift(UP*1.35+LEFT*.50)
        self.mito = organelle(kit=kit).shift(RIGHT*.65+DOWN*1.18)
        self.chloro = organelle("chloro", kit=kit).shift(RIGHT*.65+UP*.25)
        self.er = VGroup(*[Line([-1.75, -.35-i*.22, 0], [-.60, -.35-i*.22, 0],
                                  color=WHITE, stroke_width=4).set_opacity(.22) for i in range(3)])
        self.lyso = Circle(radius=.30, color=RED, fill_opacity=.1).shift(LEFT*1.40+DOWN*1.65).set_opacity(.25)
        self.specks = VGroup(*[Dot([a,b,0], radius=.035, color=BLUE).set_opacity(.35)
            for a,b in [(-1.7,1.8),(1.5,1.8),(-1.7,.6),(-.2,-2.05),(1.8,-.5),(.5,2.2)]])
        self.all = VGroup(self.wall, self.nucleus, self.mito, self.er, self.lyso, self.specks)
        if plant:
            self.all.add(self.chloro)
        self.all.move_to([x,y,0])
        # Small cytosolic motion during long spoken holds; paused scene omits it.
    def alive(self):
        for i,d in enumerate(self.specks):
            p = d.get_center().copy()
            d.clock = i
            def drift(m,dt,p=p):
                m.clock += dt
                m.move_to(p + .06*np.array([np.sin(m.clock*.8), np.cos(m.clock*.65),0]))
            d.add_updater(drift)
        return self


def pump_marks(x, y, span=1.3):
    return VGroup(*[VGroup(Line([a-.09,y-.12,0],[a,y+.02,0], color=ORANGE,stroke_width=4),
                           Line([a,y+.02,0],[a+.09,y-.12,0], color=ORANGE,stroke_width=4))
                    for a in np.linspace(x-span/2, x+span/2, 3)])


def bacterium(color=ORANGE, w=2.2, h=1.3):
    g = VGroup(Ellipse(width=w,height=h,color=color,stroke_width=5,
                      fill_color=color,fill_opacity=.12),
               Ellipse(width=w*.30,height=h*.25,color=GOLD,stroke_width=3),
               ribosome(True).scale(.4).shift(RIGHT*w*.28))
    return g


def capture(scene, cell, prey, dest, result):
    """Host membrane cup closes with prey inside; explicitly an origin model."""
    c = prey.get_center()
    cup = Arc(radius=.85, start_angle=PI/2, angle=PI, color=WHITE, stroke_width=6).move_to(c+LEFT*.25)
    scene.play(Create(cup), run_time=.5)
    scene.play(prey.animate.move_to(dest), cup.animate.move_to(dest), run_time=1.25)
    scene.play(ReplacementTransform(prey,result), FadeOut(cup), run_time=.7)


def question_world():
    c = Cell(plant=False)
    # A larger mitochondrial inset replaces the usual small organelle.
    big = organelle(w=2.6,h=1.75,kit=False).move_to([-2.70,-1.1,0])
    c.all.remove(c.mito)
    c.all.remove(c.er)   # review fix: ER lines ran under the 'cytosol' label
    c.mito = big
    c.all.add(big)
    cyto = ribosome().move_to([-4.7,.05,0])
    mito = ribosome(True).move_to([-2.75,-1.12,0])
    chains = VGroup(protein(-4.98,.60),protein(-3.03,-.57,ORANGE))
    wedges = VGroup(drug(-4.22,.15),drug(-2.32,-1.02))
    names = VGroup(label("cytosol",-4.7,-.65,28,BLUE),label("mitochondrion",-2.70,-2.35,28,ORANGE))
    meters = VGroup(stamp("cytosolic synthesis: ?",3.22,1.45,BLUE),
                    stamp("mitochondrial synthesis: ?",3.22,.15,ORANGE))
    question = label("Predict: chloramphenicol\nenters the cell.\nWhich stops?",3.22,-1.85,34)
    g = VGroup(c.all,cyto,mito,chains,wedges,names,meters,question,foot(),
               heading("A test inside an intact cell"))
    return g,c,cyto,mito,chains,wedges,meters,question


class S00Title(TitleCard):
    TITLE = "Rooms That Were Once Cells"
    LESSON = "Compartments and Where They Came From"
    def construct(self):
        self.camera.background_color=BG
        c=Cell().alive()
        title=label("Rooms That\nWere Once Cells",3.25,.25,46)
        lesson=label("Compartments and\nWhere They Came From",3.25,2.25,28)
        self.add(c.all,foot(),lesson,title,label("Chapter 2",3.25,-1.6,28,TEAL))
        self.wait(2)


class S01Question(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        c=Cell().alive()
        self.add(c.all,foot())
        self.at("Two rooms")
        self.play(Indicate(c.mito.dna,color=GOLD),Indicate(c.chloro.dna,color=GOLD),run_time=1)
        labels=VGroup(label("mitochondrion",3.1,1.5,34,ORANGE),label("chloroplast",3.1,.5,34,GREEN))
        self.play(FadeIn(labels),run_time=.5)
        self.at("Almost every other gene")
        self.play(Indicate(c.genes,color=GOLD),run_time=.8)
        self.play(FadeIn(label("DNA in the nucleus",3.1,-.7,30,BLUE)),run_time=.4)
        self.at("Where did those two rooms")
        self.play(FadeOut(*[m for m in self.mobjects if m is not c.all and m is not self.mobjects[1]]),run_time=.3)
        self.play(FadeIn(label("Why do mitochondria\nand chloroplasts\nhold DNA?",3.15,.3,38)),run_time=.5)
        self.finish()


class S02EngulfMito(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        self.add(heading("A membrane clue"),foot())
        b=bacterium(w=3.5,h=1.9).move_to([-3.7,1.65,0])
        m=organelle(w=3.5,h=1.9,kit=False).move_to([-3.7,-1.05,0])
        pumps=VGroup(pump_marks(-3.7,2.60,2.2),pump_marks(-3.7,-.85,2.2))
        self.add(b,m,pumps)
        self.at("Respiring bacteria")
        self.play(FadeIn(label("bacterial plasma membrane",-3.7,.35,28,ORANGE)),run_time=.5)
        self.at("and mitochondria")
        self.play(FadeIn(label("folded inner\nmembrane",-3.7,-2.45,28,ORANGE)),run_time=.5)
        self.at("That parallel is a clue")
        self.play(Indicate(pumps,color=ORANGE),run_time=.8)
        self.at("Endosymbiosis proposes")
        host=Ellipse(width=4.2,height=4.5,color=WHITE,stroke_width=6,fill_color=BLUE,fill_opacity=.08).move_to([3.15,0,0])
        prey=bacterium(w=1.3,h=.85).move_to([5.7,.5,0])
        note=label("model, not a recording\nschematic",3.15,-3.0,28)
        hostname=label("host cell",3.15,1.55,28,BLUE)
        preyname=label("aerobic\nbacterium",5.92,1.5,28,ORANGE)
        self.play(FadeIn(host),FadeIn(prey),FadeIn(note),FadeIn(hostname),FadeIn(preyname),run_time=.7)
        self.at("engulfed")
        self.play(FadeOut(preyname),run_time=.3)
        result=organelle(w=2,h=1.3,kit=False).move_to([3.15,.2,0])
        capture(self,host,prey,result.get_center(),result)
        self.play(FadeOut(hostname),FadeIn(label("endosymbiosis",3.15,2.72,36,ORANGE)),run_time=.5)
        self.at("Its plasma membrane")
        self.play(Indicate(result.inner,color=ORANGE),Indicate(result.folds,color=ORANGE),run_time=1)
        self.add(pump_marks(3.15,.43))
        self.play(FadeIn(label("thought to become\ninner membrane",3.15,-.83,28,ORANGE)),run_time=.5)
        self.finish()


class S03ChloroBoth(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        c=Cell().alive()
        c.all.remove(c.chloro)
        self.add(c.all,foot(),heading("A later capture"))
        prey=bacterium(GREEN,w=1.5,h=.9).move_to([.2,.25,0])
        note=label("model, not a recording\nschematic",3.5,-2.9,28)
        self.add(prey,note)
        self.at("in a shared ancestor")
        ancestor=label("ancestor of plants,\ngreen & red algae",3.5,2,30)
        self.play(FadeIn(ancestor),run_time=.6)
        self.at("an engulfed cyanobacterium")
        capture(self,c,prey,c.chloro.get_center(),c.chloro)
        self.at("Plant cells carry both organelles")
        self.play(FadeOut(ancestor),FadeOut(note),run_time=.5)
        stem=Line([2.0,-2.5,0],[2,1.7,0],color=GREEN,stroke_width=7)
        leaf=Ellipse(width=1.4,height=.65,color=GREEN,fill_opacity=.2).rotate(.4).move_to([2.55,1.1,0])
        roots=VGroup(*[Line([2,-1.7,0],[x,-2.6,0],color=TEXT,stroke_width=4) for x in [1.25,2.0,2.75]])
        plant=VGroup(stem,leaf,roots)
        leafcell=VGroup(organelle("chloro",w=1.1,h=.7),organelle(w=1.1,h=.7).shift(DOWN*.9)).move_to([4.8,1.2,0])
        rootcell=organelle(w=1.1,h=.7).move_to([4.8,-1.9,0])
        self.play(FadeIn(plant),FadeIn(leafcell),FadeIn(rootcell),run_time=.8)
        self.at("Chloroplasts capture light")
        sun=Circle(radius=.27,color=GOLD,fill_opacity=.4).move_to([1.65,2.45,0])
        self.play(FadeIn(sun),FadeIn(label("light → sugar",4.65,2.6,28,GREEN)),run_time=.5)
        self.at("Mitochondria supply ATP day and night")
        moon=Arc(radius=.28,start_angle=PI/2,angle=PI*1.6,color=TEXT,stroke_width=4).move_to([2.55,2.45,0])
        self.play(FadeIn(moon),FadeIn(label("ATP day and night",4.6,-.45,28,ORANGE)),run_time=.6)
        self.at("though most roots lack chloroplasts")
        self.play(FadeIn(label("most roots\nlack chloroplasts",4.7,-2.85,28)),run_time=.5)
        self.finish()


class S04Predictions(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        c=Cell().alive()
        self.add(c.all,foot())
        self.at("Lynn Margulies")
        self.play(FadeIn(label("Lynn Margulis\n(as Sagan), 1967",3.15,2.5,32)),run_time=.7)
        self.at("bacterial traits should remain")
        self.play(Indicate(VGroup(c.mito,c.chloro),color=TEXT),run_time=.8)
        self.at("Both sit inside two membranes")
        self.play(Indicate(c.mito.outer,color=WHITE),Indicate(c.chloro.outer,color=WHITE),run_time=.7)
        self.play(FadeIn(stamp("two membranes",3.15,1.15,WHITE)),run_time=.4)
        self.at("hold their own small genomes")
        self.play(Indicate(c.mito.dna,color=GOLD),Indicate(c.chloro.dna,color=GOLD),run_time=.7)
        self.play(FadeIn(stamp("own small DNA",3.15,-.1,GOLD)),run_time=.4)
        self.add(label("circular in humans;\nlinear in some lineages",3.15,-.95,28))
        self.at("and arise only when existing organelles divide")
        daughters=VGroup(*[organelle(k,w=.88,h=.65).move_to([x,y,0])
            for k,y in [("mito",-1.18),("chloro",.25)] for x in [-3.5,-2.3]])
        self.play(ReplacementTransform(VGroup(c.mito,c.chloro),daughters),run_time=1.2)
        self.play(FadeIn(stamp("divide from existing organelles",3.15,-1.8,ORANGE,28)),run_time=.4)
        self.at("Cells never build them from scratch")
        scratch=label("from scratch",3.15,-2.8,28)
        self.play(FadeIn(scratch),run_time=.3)
        cross=Cross(Square(side_length=.32).move_to([5.0,-2.8,0]),stroke_color=RED,stroke_width=4)
        self.play(Create(cross),run_time=.4)
        self.finish()


class S05DrugPuzzle(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        g,c,cyto,mito,chains,wedges,meters,q=question_world()
        # Build the same final frame used by the still thinking pause.
        base=VGroup(c.all,cyto,mito,chains,g[-2],g[-1],g[5])
        c.alive()
        self.add(base)
        self.at("Ribosomes offer a functional test")
        self.play(Indicate(cyto,color=TEAL),Indicate(mito,color=TEAL),run_time=.8)
        ref=bacterium(w=2.4,h=1.35).move_to([3.1,1.2,0])
        rr=ribosome(True).move_to([3.1,1.2,0])
        chain=protein(2.82,1.63,ORANGE)
        agent=drug(4.9,1.2)
        refname=label("bacterium",3.1,2.65,30,ORANGE)
        drugname=label("chloramphenicol",3.1,-.15,30,PURPLE)
        self.at("Chloramphenicol is an antibacterial drug")
        self.play(FadeIn(ref),FadeIn(rr),FadeIn(chain),FadeIn(agent),FadeIn(refname),FadeIn(drugname),run_time=.7)
        self.at("jams bacterial ribosomes")
        self.play(agent.animate.move_to(rr.get_center()+UP*.2),run_time=.8)
        self.at("and halts bacterial protein making")
        blocked=label("protein making blocked",3.1,-1.1,28,PURPLE)
        self.play(FadeOut(chain),FadeIn(blocked),run_time=.5)
        self.at("Suppose this drug enters an intact mammalian cell")
        self.play(FadeOut(ref),FadeOut(rr),FadeOut(agent),FadeOut(refname),FadeOut(drugname),
                  FadeOut(blocked),run_time=.35)
        self.play(FadeIn(wedges),FadeIn(meters),run_time=.35)
        self.at("what happens to cytosolic and mitochondrial protein making")
        self.play(FadeIn(q),run_time=.6)
        # Exact canonical frame, no drift or hidden leftovers.
        g.clear_updaters()
        self.clear()
        self.add(question_world()[0])
        self.finish()


class S06Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.add(question_world()[0])
        self.wait(5)


class S07DrugReveal(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        g,c,cyto,mito,chains,wedges,meters,q=question_world()
        self.add(g)
        self.at("Cytosolic protein making barely changes")
        self.play(FadeOut(q),FadeOut(meters[0]),
                  wedges[0].animate.shift(RIGHT*.35),run_time=.35)
        self.play(FadeIn(stamp("cytosolic: little effect",3.22,1.45,BLUE)),run_time=.35)
        chains[0].add_updater(lambda m,dt: m.set_opacity(.7+.3*np.sin(self.elapsed()*2)**2))
        self.at("while mitochondrial protein making stops")
        self.play(wedges[1].animate.move_to(mito.get_center()+UP*.20),FadeOut(chains[1]),FadeOut(meters[1]),run_time=.35)
        self.play(FadeIn(stamp("mitochondrial: blocked",3.22,.15,ORANGE)),run_time=.35)
        self.at("chloramphenicol jams mitochondrial ribosomes")
        self.play(Indicate(mito,color=PURPLE),run_time=.8)
        self.at("In plant cells")
        chloro=organelle("chloro",w=2.1,h=1.2).move_to([3.22,-1.55,0])
        self.play(FadeIn(chloro),run_time=.5)
        self.at("it blocks chloroplast ribosomes")
        d=drug(*chloro.rib.get_center()[:2]).shift(UP*.1)
        self.play(FadeIn(d),FadeIn(label("chloroplasts: blocked too",3.22,-2.6,28,GREEN)),run_time=.6)
        self.at("still behave like bacterial ones")
        self.play(Indicate(VGroup(mito,chloro.rib),color=TEAL),run_time=.8)
        self.at("toxic side effects")
        self.play(FadeIn(label("bacterial-like ribosomes",3.22,-3.3,28,TEAL)),run_time=.5)
        self.finish()


class S08Tree(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        c=Cell()
        # Shrink geometry only; labels stay full-size on the tree stage.
        c.all.scale(.68).move_to([-4.6,0,0])
        c.alive()
        self.add(c.all,label("schematic",-4.6,-2.35,28),heading("Ribosomal RNA tests ancestry"))
        def edge(a,b,col=TEXT):
            return Line([*a,0],[*b,0],color=col,stroke_width=3)
        root=(-2.2,-.1); bac=(-1.4,1.2); lower=(-1.4,-1.7)
        trunk=VGroup(edge(root,bac),edge(root,lower),edge(lower,(.4,-1.15),BLUE),edge(lower,(.4,-2.25)))
        lows=VGroup(label("nuclear/cytosolic rRNA",3.05,-1.15,28,BLUE),label("Archaea",1.55,-2.25,28))
        self.add(trunk,lows,label("simplified; branch lengths not to scale",.6,-3.55,28))
        self.at("Earlier trees placed mitochondrial sequences inside bacteria")
        bacteria=label("Bacteria",-1.8,1.78,30)
        self.play(FadeIn(bacteria),run_time=.5)
        af=(.05,2.0); cf=(.05,.45)
        aedges=VGroup(edge(bac,af,ORANGE),edge(af,(1.15,2.45),ORANGE),edge(af,(1.15,1.7),ORANGE))
        anames=VGroup(label("mitochondrion",3.0,2.45,28,ORANGE),label("alpha-proteobacteria",3.4,1.7,28,ORANGE))
        self.play(Create(aedges),FadeIn(anames[0]),run_time=.8)
        self.at("apart from eukaryotic cytosolic sequences")
        self.play(Indicate(lows[0],color=BLUE),run_time=.7)
        self.at("Yang")
        date=label("Yang, Woese et al. 1985",2.75,-2.95,28)
        self.play(FadeIn(date),run_time=.5)
        self.at("narrowed them to alpha")
        self.play(FadeIn(anames[1]),run_time=.5)
        self.add(label("e.g. Agrobacterium",3.3,1.2,28,ORANGE))
        self.at("while chloroplast sequences grouped with cyanobacteria")
        cedges=VGroup(edge(bac,cf,GREEN),edge(cf,(1.15,.45),GREEN),edge(cf,(1.15,-.35),GREEN))
        cnames=VGroup(label("chloroplast",2.7,.45,28,GREEN),label("cyanobacteria",2.95,-.35,28,GREEN))
        self.play(Create(cedges),FadeIn(cnames),run_time=.8)
        self.at("most recent branch point")
        rings=VGroup(*[Circle(radius=.16,color=GOLD,stroke_width=5).move_to([*p,0]) for p in [af,cf]])
        self.play(Create(rings),run_time=.7)
        self.finish()


class S09GeneTransfer(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        c=Cell().alive()
        self.add(c.all,foot(),heading("Why the host is essential"))
        flask=Polygon([2.6,2.2,0],[2.6,1.4,0],[1.85,-.05,0],[4.55,-.05,0],
                      [3.8,1.4,0],[3.8,2.2,0],color=WHITE,fill_color=BLUE,fill_opacity=.1)
        isolated=organelle(w=1.5,h=.85).move_to([3.2,.75,0])
        broth=label("nutrient broth",3.2,-.7,28)
        self.add(flask,isolated,broth)
        self.at("No")
        no=stamp("cannot live alone",3.2,-1.6,RED)
        self.play(FadeIn(no),isolated.animate.set_opacity(.2),run_time=.6)
        self.at("most ancestral genes were lost or moved to the nucleus")
        self.play(FadeOut(flask),FadeOut(isolated),FadeOut(no),FadeOut(broth),run_time=.5)
        transfer=Arrow(c.mito.get_left()+LEFT*.35,c.nucleus.get_bottom()+LEFT*.25,color=GOLD,buff=.1,stroke_width=5)
        self.play(GrowArrow(transfer),run_time=.8)
        self.play(FadeIn(label("genes lost or\nmoved to nucleus",3.1,2.3,32,GOLD)),run_time=.5)
        self.at("Human mitochondrial DNA encodes only a tiny fraction")
        # Exact count scale, 13/1000. The total proteome is >1000.
        x0,x1=.1,6.2
        width=x1-x0
        bar=VGroup(Rectangle(width=width*13/1000,height=.85,color=GOLD,stroke_width=0,fill_opacity=1).move_to([x0+width*13/2000,.35,0]),
                   Rectangle(width=width*987/1000,height=.85,color=BLUE,stroke_width=0,fill_opacity=1).move_to([x0+width*13/1000+width*987/2000,.35,0]))
        border=Rectangle(width=width,height=.85,color=TEXT,stroke_width=2).move_to([(x0+x1)/2,.35,0])
        self.play(FadeIn(bar),Create(border),run_time=.7)
        self.play(FadeIn(label("13 encoded in\nmitochondrial DNA",1.9,-.9,28,GOLD)),run_time=.5)
        self.at("The rest come from nuclear genes")
        cytorib=ribosome().scale(.75).move_to([-1.45,1.55,0])
        imported=VGroup(Line([-1.45,1.2,0],[-1.45,-1.18,0],color=BLUE,stroke_width=4),
                        Arrow([-1.45,-1.18,0],c.mito.get_right(),color=BLUE,buff=.02,stroke_width=4))
        self.play(FadeIn(cytorib),Create(imported),FadeIn(label("most encoded in nucleus",3.2,1.2,28,BLUE)),run_time=.7)
        cargo=RoundedRectangle(width=.20,height=.15,corner_radius=.03,fill_color=BLUE,fill_opacity=1,stroke_width=0).move_to([-1.45,1.1,0])
        self.add(cargo)
        self.play(cargo.animate.move_to([-1.45,-1.18,0]),run_time=.6)
        self.play(cargo.animate.move_to(c.mito.get_right()+LEFT*.2),run_time=.3)
        self.add(label("human mitochondria\n13 of >1,000 proteins",3.2,-2.05,28),
                 label("drawn as 13 of 1,000;\ntrue total higher",3.2,-3.05,28),
                 label("proteins imported",-3.5,-2.3,28,BLUE))
        self.finish()


class S10Cer(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        c=Cell()
        c.all.scale(.9).move_to([-4.2,0,0])
        c.alive()
        self.add(c.all,label("schematic",-4.2,-3.1,28),heading("Six lines, one argument"))
        self.at("Claim")
        claim=VGroup(label("CLAIM",2.1,2.55,28,TEAL),
                     label("evolved from bacteria\nby endosymbiosis",2.1,1.65,32))
        self.play(FadeIn(claim),run_time=.6)
        self.at("Evidence double membranes")
        self.play(FadeOut(claim),run_time=.4)
        evhead=label("EVIDENCE",2.1,2.55,28,TEAL)
        self.add(evhead)
        evidence=VGroup()
        entries=[("double membranes","1. two membranes",WHITE),
                 ("organelle DNA","2. own DNA",GOLD),
                 ("bacterial -like ribosomes","3. bacterial-like ribosomes",TEAL),
                 ("chloramphenicol sensitivity","4. chloramphenicol block",PURPLE),
                 ("division","5. divide from existing",ORANGE),
                 ("and bacterial ribosomal RNA trees","6. bacterial rRNA trees",GREEN)]
        for i,(cue,s,col) in enumerate(entries):
            self.at(cue)
            t=label(s,2.1,1.65-i*.75,28,col)
            evidence.add(t)
            self.play(FadeIn(t),run_time=.35)
        self.at("Reasoning")
        self.play(FadeOut(evidence),FadeOut(evhead),run_time=.4)
        self.add(label("REASONING",2.1,2.55,28,TEAL))
        fold=VMobject().set_points_smoothly([[.2,.55,0],[1.2,.55,0],[1.7,-.7,0],[2.3,-.7,0],[2.8,.55,0],[5.2,.55,0]]).set_stroke(WHITE,7)
        self.play(Create(fold),FadeIn(label("host membrane folding inward",2.7,1.45,28)),run_time=.6)
        self.at("would not carry separate genomes")
        self.play(FadeIn(label("host folds would not\nbring bacterial kit",2.1,-2.9,30)),run_time=.4)
        dna=Ellipse(width=.9,height=.4,color=GOLD,stroke_width=4).move_to([.6,-1.7,0])
        self.play(FadeIn(dna),Create(Cross(dna,stroke_color=RED)),run_time=.6)
        self.at("antibiotic -sensitive ribosomes")
        r=ribosome(True).move_to([2.2,-1.7,0])
        self.play(FadeIn(r),Create(Cross(r,stroke_color=RED)),run_time=.5)
        seq=label("bacterial rRNA",4.6,-1.7,28,GREEN)
        self.at("or bacterial sequences")
        cross=Cross(Square(side_length=.35).move_to([seq.get_right()[0]+.4,-1.7,0]),stroke_color=RED)
        self.play(FadeIn(seq),Create(cross),run_time=.5)
        self.finish()


class S11Paulinella(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        c=Cell().alive()
        f=foot()
        self.add(c.all,f,heading("A separate plastid capture"),
                 label("model, not a recording\nschematic: more recent capture",2.8,-3.30,28))
        shell=Ellipse(width=2.8,height=3.25,color=TEXT,stroke_width=5,fill_color=BLUE,fill_opacity=.08).move_to([2.8,.25,0])
        seams=VGroup(*[Arc(radius=1.2,start_angle=PI*.13,angle=PI*.74,color=TEXT,stroke_width=2).stretch(.4,1).move_to([2.8,y,0]) for y in [-.5,.1,.7]])
        feelers=VGroup(*[Line([2.5,-1.35,0],[x,-1.80,0],color=BLUE,stroke_width=2) for x in [1.0,1.6,2.5,3.3]])
        amoeba=VGroup(shell,seams,feelers)
        self.at("Plastid capture")
        self.play(Indicate(c.chloro,color=GREEN),run_time=.8)
        self.at("The amoeba")
        self.play(FadeIn(amoeba),run_time=.6)
        species=T("Paulinella chromatophora",30,slant=ITALIC).move_to([3.0,2.5,0])
        self.play(FadeIn(species),run_time=.5)
        prey=bacterium("#5AD49A",w=1.15,h=.8).move_to([5.5,.3,0])
        self.at("gained photosynthetic organelles")
        self.play(FadeIn(prey),run_time=.5)
        self.at("from a different cyanobacterium")
        different=label("different\ncyanobacterium",5.45,-1.35,28,GREEN)
        self.play(FadeIn(different),run_time=.3)
        result=organelle("chloro",w=1.7,h=1.1).move_to([2.8,.2,0])
        # The observed amoeba and its modelled ancestor share this silhouette.
        ancestor=label("ancestral Paulinella",3.0,2.5,30)
        self.remove(species)
        self.add(ancestor)
        self.play(prey.animate.move_to(result.get_center()),run_time=.8)
        self.at("in a separate")
        self.play(ReplacementTransform(prey,result),FadeOut(ancestor),FadeOut(different),run_time=.4)
        self.play(FadeIn(species),run_time=.25)
        # Relative order only: no invented time scale.
        earlier=label("earlier: plant/algal\nancestor",-3.55,-3.42,28,BLUE)
        later=label("later: Paulinella",3.0,-2.3,28,GREEN)
        order=VGroup(Arrow([-6.1,-3.42,0],[-5.35,-3.42,0],color=BLUE,buff=.03),
                     Arrow([.65,-2.3,0],[1.35,-2.3,0],color=GREEN,buff=.03))
        self.play(FadeOut(f),run_time=.2)
        self.play(FadeIn(earlier),FadeIn(later),Create(order),run_time=.4)
        self.finish()


class S12Idea(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        c=Cell().alive()
        self.add(c.all,foot(),heading("A bacterial toolkit, bound to a host"))
        self.at("Mitochondria and chloroplasts")
        self.play(Indicate(c.mito,color=ORANGE),Indicate(c.chloro,color=GREEN),run_time=.8)
        toolkit=VGroup(label("own DNA",3.1,1.7,32,GOLD),label("bacterial-like ribosomes",3.1,.6,30,TEAL))
        self.at("still carry a bacterium's toolkit")
        self.play(FadeIn(toolkit),run_time=.6)
        self.at("because they began as")
        self.play(FadeIn(label("began as free-living bacteria",3.1,-.65,30)),run_time=.6)
        self.at("Yet losing and moving most genes to the nucleus")
        cytorib=ribosome().scale(.75).move_to([-1.45,1.35,0])
        self.add(cytorib)
        arrows=VGroup(Arrow(c.mito.get_left()+LEFT*.35,c.nucleus.get_bottom()+LEFT*.25,color=GOLD,buff=.12),
                      Arrow(c.chloro.get_left()+LEFT*.02,c.nucleus.get_bottom(),color=GOLD,buff=0,stroke_width=6,max_tip_length_to_length_ratio=.45),
                      Arrow([-1.45,.8,0],c.mito.get_right(),color=BLUE,buff=.1))
        self.play(*[GrowArrow(a) for a in arrows],run_time=.8)
        self.at("bound them permanently to their host")
        self.play(FadeIn(label("nuclear genes bind them\nto the host",3.1,-2.2,32,BLUE)),run_time=.6)
        self.finish()


class S13End(EndCard):
    LINE = "Mitochondria and chloroplasts\ncarry bacterial traits\nbecause they began as bacteria."
