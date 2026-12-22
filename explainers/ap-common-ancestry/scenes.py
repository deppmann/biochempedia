"""The Same Odd Package — chapter 1 of One Ancestor, Still Evolving.

CHAPTERS.md already contains the shared series colour map. The generic BRIEF's
population-growth-specific material is stale; script.json is authoritative.
Cell cartoons and the historical/deep-branch trees are schematic, never molecular
structures. The sequence tree and all distances are computed from the lesson's
six simulated sequences. No scientific curves are drawn by hand.

The label/stamp idiom and explicit coordinate mapping follow ap-chi-square.
A fixed left specimen stage and right tree stage carry the visual world.
"""
from bp_style import *

PURPLE = "#9A72D8"
ORANGE = "#F29E4C"
INK = TEXT

# Literal data from lesson.mdx, 'Here is the simulated 60-base alignment'.
NAMES = ("Animal A", "Animal B", "Fungus", "Plant", "Protist", "Bacterium")
SEQS = (
    "AGTACTTTAAGTAAGGTTCTGATGATTATTTCATGGGCGGTTATGCCGCCTTAGAAGCCA",
    "AGTAGTTTAAGTAAGGTTCTGATGTTTATTTCATGGGCGGTTATGCCGCCTTAGAAGCCA",
    "AGTAGATTAAGTAAGGTTCTGATGATTATTTCCTGGGCGGTTATGCCGCCTTAGAAGATA",
    "AGCAGATTAAGTCAGGTTCTGGTGATTATTTAATGGGCGGTTATGCCGCCGTAAAAGACA",
    "AGTAGATTAAGGAAGGTTCTGGCGATTATTTCATGGCAGGTTATGCGGCCTTAAATGACG",
    "AGTAGACTAAGTAGTGTTATCGTTATTATTTCATGGGAAGTTATGTCCCCTTTAATCACA",
)
assert all(len(s) == 60 for s in SEQS)
DIFF = np.array([[sum(a != b for a, b in zip(s, t)) for t in SEQS] for s in SEQS])
assert [i + 1 for i, (a, b) in enumerate(zip(SEQS[0], SEQS[1])) if a != b] == [5, 25]


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width + .42, height=t.height + .35,
                         corner_radius=.12, stroke_color=color, stroke_width=2,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


def heading(s):
    return label(s, 0, 3.25, 34)


def tag(s="schematic"):
    return label(s, -5.4, -3.65, 26)


def organelle():
    # Closed compartment icon, without an internal molecular structure.
    return Ellipse(width=.54, height=.29, color=TEAL, stroke_width=3,
                   fill_color=TEAL, fill_opacity=.18)


def chromosome():
    return VGroup(Line([-.3, 0, 0], [.3, 0, 0], color=PURPLE, stroke_width=6),
                  Line([-.3, -.09, 0], [-.3, .09, 0], color=PURPLE, stroke_width=3),
                  Line([.3, -.09, 0], [.3, .09, 0], color=PURPLE, stroke_width=3))


def intron():
    # A schematic ribbon with a noncoding loop, not a chemical structure.
    return VGroup(Line([-.42, 0, 0], [-.17, 0, 0], color=TEXT, stroke_width=4),
                  CubicBezier([-.17, 0, 0], [-.37, .44, 0], [.37, .44, 0], [.17, 0, 0],
                              color=GOLD, stroke_width=4),
                  Line([.17, 0, 0], [.42, 0, 0], color=TEXT, stroke_width=4))


def package(x, y):
    return VGroup(organelle(), chromosome(), intron()).arrange(RIGHT, buff=.24).move_to([x, y, 0])


def cell(kind, x, y, features=False, basic=False, drift=True):
    if kind == "bacterium":
        body=RoundedRectangle(width=2.7,height=.96,corner_radius=.44,color=BLUE,stroke_width=3)
    elif kind == "oak leaf":
        body=RoundedRectangle(width=1.65,height=2.3,corner_radius=.2,color=TEXT,stroke_width=3)
    else:
        body=Ellipse(width=1.65,height=2.3,color=TEXT,stroke_width=3)
    body.set_fill(body.get_color(),opacity=.035).move_to([x,y,0])
    coords=[(-.58,.22),(.59,.22),(-.58,-.53),(.58,-.53)]
    if kind=="bacterium": coords=[(-1,.23),(1,.22),(-.95,-.25),(.96,-.23)]
    dots=VGroup(*[Dot([x+dx,y+dy,0],radius=.032,color=TEXT) for dx,dy in coords])
    if drift:
        for j,d in enumerate(dots):
            d.age=0; d.phase=j
            def update(m,dt):
                previous=m.age; m.age+=dt
                m.shift(np.array([.018*(np.sin(m.age*.7+m.phase)-np.sin(previous*.7+m.phase)),.018*(np.cos(m.age*.5+m.phase)-np.cos(previous*.5+m.phase)),0]))
            d.add_updater(update)
    g=VGroup(body,dots);g.body,g.dots=body,dots;g.parts=VGroup()
    if basic:
        strand=(Ellipse(width=.7,height=.4,color=BLUE,stroke_width=3) if kind=="bacterium" else Line([-.4,0,0],[.4,0,0],color=TEXT,stroke_width=3))
        strand.move_to([x,y-.05,0]);g.add(strand);g.strand=strand
    if features:
        if kind=="bacterium":
            parts=VGroup(Ellipse(width=.65,height=.48,color=BLUE,stroke_width=3).move_to([x-.62,y,0]),Line([x+.1,y,0],[x+.8,y,0],color=BLUE,stroke_width=4))
        else:
            compartments=VGroup(organelle().scale(.8).move_to([x+.31,y+.64,0]),
                RoundedRectangle(width=.38,height=.13,corner_radius=.05,color=TEAL,stroke_width=2).move_to([x-.28,y+.11,0]),
                VGroup(*[Line([x+.12,y+.17-j*.07,0],[x+.45,y+.17-j*.07,0],color=TEAL,stroke_width=2) for j in range(3)]))
            nucleus=Circle(.21,color=TEAL,stroke_width=3).move_to([x-.3,y+.64,0])
            parts=VGroup(compartments,nucleus,chromosome().move_to([x,y-.30,0]),intron().scale(.8).move_to([x,y-.84,0]))
        g.parts=parts;g.add(parts)
    return g


def specimens(features=False,basic=False,drift=True,bacterium=True):
    g=VGroup();g.cells,g.names=VGroup(),VGroup()
    for k,x in zip(("yeast","oak leaf","cheek"),(-5.35,-3.4,-1.45)):
        g.cells.add(cell(k,x,1.15,features,basic,drift));g.names.add(label(k,x,2.65,28))
    if bacterium:
        g.cells.add(cell("bacterium",-3.4,-1.85,features,basic,drift))
        g.names.add(label("bacterium",-3.4,-2.62,28,BLUE))
    g.add(g.cells,g.names);return g


def old_tree(deep=False,mono=False):
    """Historical topology schematic, with a dedicated annotation lane at its eukaryotic node."""
    root=np.array([.65,-2.4,0]);eu=np.array([1.4,-1.05,0]);crown=np.array([2.25,1.15,0])
    branches=VGroup(Line(root,eu,color=TEXT,stroke_width=3),Line(eu,crown,color=TEXT,stroke_width=3))
    labels=VGroup()
    for n,y in (("yeast",2.65),("oak",1.5),("cheek",.35)):
        branches.add(Line(crown,[4.35,y,0],color=TEXT,stroke_width=3));labels.add(label(n,5.25,y,28))
    bact=Line(root,[4.15,-2.4,0],color=BLUE,stroke_width=3)
    labels.add(label("bacterium",5.3,-2.4,28,BLUE))
    extra=VGroup()
    if deep:
        extra.add(Line(eu,[3.9,-.35,0],color=GOLD,stroke_width=6),label("Giardia",5,-.35,28,GOLD),
                  label("long placed on\na deep branch",4.4,-1.13,26,GOLD))
    g=VGroup(branches,bact,labels,extra)
    g.eu,g.root,g.branches,g.bact,g.labels,g.extra=eu,root,branches,bact,labels,extra
    return g


def old_badge(tr,caption="one common ancestor"):
    icons=package(3.6,-.95).scale(.72)
    lead=Line(tr.eu,[2.6,-.95,0],color=GOLD,stroke_width=2)
    return VGroup(Dot(tr.eu,radius=.07,color=GOLD),lead,icons,label(caption,3.75,-1.7,27,GOLD))


def giardia_frame(drift=True):
    c=cell("Giardia",-3.4,.8,drift=drift).scale(1.7,about_point=[-3.4,.8,0])
    # Dots live at the side walls, clear of the reveal's gene and machinery.
    name=label("Giardia",-3.4,3.15,34)
    ribbon=Line([-4.3,.2,0],[-2.5,.2,0],color=TEXT,stroke_width=5)
    query=label("no introns found?",-3.4,-1.55,30,GOLD)
    tr=old_tree(deep=True)
    q=label("Predict: what should a closer\nlook at Giardia find?",-.3,-3.25,32)
    g=VGroup(c,name,ribbon,query,tr,q,label("schematic",3.4,3.4,26))
    g.cell,g.ribbon,g.query,g.tree,g.question=c,ribbon,query,tr,q
    return g


def cluster_data():
    """Average-linkage clustering, with every linkage computed from DIFF.

    This is a simple instructional distance tree, not a research phylogeny.
    The external bacterium roots the five-eukaryote grouping as in the lesson.
    """
    groups=[(i,) for i in range(6)]; joins=[]
    while len(groups)>1:
        choices=[(float(np.mean(DIFF[np.ix_(a,b)])), a,b) for j,a in enumerate(groups) for b in groups[j+1:]]
        d,a,b=min(choices)
        joined=tuple(sorted(a+b)); joins.append((a,b,joined,d))
        groups.remove(a);groups.remove(b);groups.append(joined)
    return joins


JOINS=cluster_data()
assert [j[2] for j in JOINS] == [(0,1),(0,1,2),(0,1,2,3),(0,1,2,3,4),(0,1,2,3,4,5)]


def dna_tree():
    ys={i:2.75-i*1.0 for i in range(6)}
    maxd=JOINS[-1][3]
    pos={(i,):np.array([4.05,ys[i],0]) for i in range(6)}
    segments=[]
    for a,b,c,d in JOINS:
        x=4.05-(d/maxd)*3.35
        y=(pos[a][1]+pos[b][1])/2
        p=np.array([x,y,0]);pos[c]=p
        branch=VGroup()
        for child in (a,b):
            color=BLUE if child == (5,) else TEXT
            branch.add(Line([x,pos[child][1],0],pos[child],color=color,stroke_width=3),
                       Line(p,[x,pos[child][1],0],color=color,stroke_width=3))
        segments.append(branch)
    labels=VGroup(*[label(n,5.25,ys[i],26,BLUE if i==5 else TEXT) for i,n in enumerate(NAMES)])
    g=VGroup(*segments,labels)
    g.segments,g.labels,g.eu,g.root=segments,labels,pos[(0,1,2,3,4)],pos[tuple(range(6))]
    return g


def node_package(tr):
    icons=package(.65,1.65).scale(.72)
    leader=VGroup(Line([1.55,1.65,0],[1.65,1.65,0],color=GOLD,stroke_width=2),Line([1.65,1.65,0],[1.65,-.1,0],color=GOLD,stroke_width=2),Line([1.65,-.1,0],tr.eu,color=GOLD,stroke_width=2))
    return VGroup(leader,Dot(tr.eu,radius=.07,color=GOLD),icons)


def dna_overview():
    rows=VGroup()
    for i,seq in enumerate(SEQS):
        y=2.3-i*.57
        name=label(NAMES[i]+":",-5.35,y,26,BLUE if i==5 else TEXT)
        sites=VGroup()
        for j,ch in enumerate(seq):
            rect=Rectangle(width=.046,height=.22,stroke_width=0,fill_color=GOLD if ch!=SEQS[0][j] else (BLUE if i==5 else TEXT),fill_opacity=.9)
            rect.move_to([-3.9+j*.058,y,0]);sites.add(rect)
        rows.add(VGroup(name,sites))
    rows.sites=[r[1] for r in rows];return rows


def sequence_lens(start=0):
    a,b=SEQS[0][start:start+10],SEQS[1][start:start+10]
    ls=VGroup()
    for k,seq in enumerate((a,b)):
        y=-1.85-k*.62
        ls.add(label("Animal A:" if k==0 else "Animal B:",-5.55,y,26,TEAL))
        for j,ch in enumerate(seq):
            ls.add(label(ch,-4.22+j*.4,y,28,GOLD if a[j]!=b[j] else TEXT,True))
    return VGroup(label(f"sites {start+1}–{start+10}",-3.4,-1.3,26),ls)


class S00Title(TitleCard):
    TITLE="The Same Odd Package"
    LESSON="One Ancestor, Still Evolving"
    def construct(self):
        self.add(specimens(bacterium=False).set_opacity(.5),old_tree().set_opacity(.3))
        self.add(label(self.TITLE,0,-3.0,46),label(self.LESSON,0,3.5,28,TEAL))
        self.wait(2)


class S01Question(SpokenScene):
    def construct(self):
        w=specimens();self.add(tag())
        # A faint carried tree gives the opening its second visual anchor.
        tr=old_tree();guide=VGroup(tr.branches,*tr.labels[:3]).set_opacity(.15);self.add(guide)
        self.at("a yeast cell")
        self.play(FadeIn(w.cells[0]),FadeIn(w.names[0]),run_time=.35)
        self.at("oak leaf cell")
        self.play(FadeIn(w.cells[1]),FadeIn(w.names[1]),run_time=.35)
        self.at("cell from your cheek")
        self.play(FadeIn(w.cells[2]),FadeIn(w.names[2]),run_time=.35)
        self.at("What unusual package")
        q=stamp("What package do\nall three share?",3.5,.65,size=36)
        self.play(FadeOut(guide),FadeIn(q),run_time=.45)
        self.at("that a bacterium does not")
        self.play(FadeIn(w.cells[3]),FadeIn(w.names[3]),run_time=.4)
        self.finish()


class S02AllLife(SpokenScene):
    def construct(self):
        w=specimens(basic=True)
        for c in w.cells:c.remove(c.dots,c.strand)
        self.add(w,tag(),label("What package do\nall three share?",3.7,2.75,26))
        self.at("plasma membrane")
        mem=label("plasma membrane",3.6,2.0,30)
        ml=Line([1.65,2.0,0],w.cells[2].body.get_top(),color=TEXT,stroke_width=2)
        self.play(FadeIn(mem),Create(ml),*[c.body.animate.set_stroke(width=5) for c in w.cells],run_time=.4)
        self.at("ribosomes")
        rib=label("ribosomes",3.6,.8,30)
        rl=Line([2.4,.8,0],w.cells[2].dots[1].get_center(),color=TEXT,stroke_width=2)
        self.play(*[FadeIn(c.dots) for c in w.cells],FadeIn(rib),Create(rl),run_time=.4)
        self.at("and DNA")
        dna=label("DNA",3.6,-.4,30)
        dl=Line([3,-.4,0],w.cells[2].strand.get_right(),color=TEXT,stroke_width=2)
        self.play(*[FadeIn(c.strand) for c in w.cells],FadeIn(dna),Create(dl),run_time=.4)
        self.at("Those traits link all life")
        self.play(FadeIn(stamp("all life",3.6,-2.1,size=32)),run_time=.4)
        self.at("Eukaryotes carry an extra package")
        bracket=VGroup(Line([-6.2,-.27,0],[-.6,-.27,0]),Line([-6.2,-.27,0],[-6.2,-.08,0]),Line([-.6,-.27,0],[-.6,-.08,0]))
        self.play(Create(bracket),FadeIn(label("eukaryotes",-3.4,-.65,28)),FadeIn(label("prokaryote",-3.4,-3.16,28,BLUE)),run_time=.45)
        self.finish()


class S03Package(SpokenScene):
    def construct(self):
        w=specimens(features=True);self.add(w,tag())
        for c in w.cells[:3]:c.remove(c.parts)
        # The bacterium's two schematic features have adjacent, connected labels.
        ring=label("circular\nchromosome",-5.15,-3.0,26,BLUE)
        gene=label("continuous\ngenes",-1.3,-3.0,26,BLUE)
        self.add(ring,gene,Line([-5.15,-2.6,0],[-4.02,-2.12,0],color=BLUE,stroke_width=2),Line([-1.3,-2.6,0],[-2.95,-2.05,0],color=BLUE,stroke_width=2))
        self.at("First")
        org=label("membrane-bound organelles",3.5,2.25,28,TEAL)
        examples=label("nucleus · mitochondria\nER · Golgi",3.5,1.5,26,TEAL)
        lead=Line([1.2,1.5,0],[-1,1.8,0],color=TEAL,stroke_width=2)
        self.play(*[FadeIn(VGroup(*c.parts[:2])) for c in w.cells[:3]],FadeIn(org),FadeIn(examples),Create(lead),run_time=.5)
        self.at("Second")
        chrom=label("linear chromosomes\ntwo ends",3.5,.25,28,PURPLE)
        self.play(*[FadeIn(c.parts[2]) for c in w.cells[:3]],FadeIn(chrom),Create(Line([1.6,.25,0],[-1.1,.85,0],color=PURPLE,stroke_width=2)),run_time=.45)
        self.at("Third")
        it=label("genes with introns",3.5,-1.2,30,GOLD)
        self.play(*[FadeIn(c.parts[3]) for c in w.cells[:3]],FadeIn(it),Create(Line([1.5,-1.2,0],[-1.1,.35,0],color=GOLD,stroke_width=2)),run_time=.45)
        self.at("stretches cut from RNA")
        self.play(*[c.parts[3][1].animate.shift(UP*.08) for c in w.cells[:3]],run_time=.5)
        self.finish()


class S04Root(SpokenScene):
    def construct(self):
        w=specimens(features=True);tr=old_tree();self.add(w,tag())
        self.at("A few bacteria carry one piece or another")
        self.play(Indicate(w.cells[3].parts,color=BLUE),run_time=.5)
        self.at("never the full set")
        note=label("never the full set",-3.4,-3.15,28,BLUE)
        self.play(FadeIn(note),run_time=.4)
        self.at("In eukaryotes")
        self.play(FadeOut(note),Create(tr),run_time=.8)
        self.at("the whole package appears together")
        # Icon groups travel from the cells, staying clear of the tree strokes.
        icons=VGroup(*[package(x,-.65).scale(.58) for x in (-5.35,-3.4,-1.45)])
        self.play(FadeIn(icons),run_time=.4)
        self.at("That points to one common ancestor")
        badge=old_badge(tr)
        self.play(ReplacementTransform(icons,badge),run_time=.8)
        self.finish()


class S05Misconception(SpokenScene):
    def construct(self):
        tr=old_tree();badge=old_badge(tr,"")
        self.add(tr,badge,tag(),label("Need the parts,\nwithout shared ancestry?",-3.4,2.9,28))
        bacterial=Line([-5.9,1.15,0],[-3,1.15,0],color=BLUE,stroke_width=7)
        loop=intron().scale(1.5).move_to([-3.7,-.8,0]);loop.shift(UP*(-.9-loop[0].get_y()))
        euk=VGroup(Line([-5.9,-.9,0],loop[0].get_start(),color=TEXT,stroke_width=6),loop,Line(loop[2].get_end(),[-1,-.9,0],color=TEXT,stroke_width=6))
        self.add(label("bacterium",-4.75,1.8,28,BLUE),label("eukaryote",-5.2,-.2,28),bacterial,euk)
        self.at("Introns break that claim")
        self.play(Indicate(loop[1],color=GOLD,scale_factor=1.2),run_time=.6)
        self.at("Bacteria express genes smoothly")
        product=chip("product",BLUE,size=26).move_to([-1.55,1.15,0])
        self.play(GrowArrow(Arrow([-2.9,1.15,0],[-2.25,1.15,0],buff=0,color=BLUE)),FadeIn(product),run_time=.5)
        self.at("Shared introns removed by related machinery")
        rings=VGroup(Circle(.23,color=GOLD,stroke_width=3).move_to([-4.35,-1.65,0]),Circle(.23,color=GOLD,stroke_width=3).move_to([-3.05,-1.65,0]))
        self.play(Create(rings),loop[1].animate.shift(UP*.55),run_time=.6)
        self.add(label("related splicing machinery",-3.4,-2.3,26,GOLD))
        self.at("arbitrary inherited detail")
        self.play(FadeIn(label("arbitrary shared detail\n→ common descent",3.8,-1.65,27,GOLD)),run_time=.5)
        self.finish()


class S06GiardiaQ(SpokenScene):
    def construct(self):
        f=giardia_frame();self.add(f.cell,f.ribbon,f[6],f.tree.branches,f.tree.bact,f.tree.labels)
        self.at("GRDIA was long placed on a deep branch")
        self.play(FadeIn(f[1]),Create(f.tree.extra),run_time=.55)
        self.at("It was thought to split near the tree's base")
        self.play(Indicate(f.tree.extra[0],scale_factor=1.02,color=GOLD),run_time=.5)
        self.at("For years")
        self.play(FadeIn(f.query),run_time=.5)
        self.at("If the ancestor had introns")
        self.play(FadeIn(f.question),run_time=.6)
        self.finish()


class S07Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.add(giardia_frame())
        ring=Circle(.33,color=TEXT,stroke_width=3).move_to([6.2,-3.25,0])
        progress=ValueTracker(1)
        arc=always_redraw(lambda:Arc(radius=.33,start_angle=PI/2,angle=TAU*max(.001,progress.get_value()),color=GOLD,stroke_width=6).move_arc_center_to([6.2,-3.25,0]))
        self.add(ring,arc)
        self.play(progress.animate.set_value(0),run_time=5,rate_func=linear)


class S08GiardiaReveal(SpokenScene):
    def construct(self):
        f=giardia_frame();self.add(f)
        self.at("At least one intron")
        self.play(FadeOut(f.question),FadeOut(f.query),run_time=.3)
        answer=label("an intron or splicing machinery",0,-3.25,30,GOLD)
        self.play(FadeIn(answer),run_time=.4)
        self.at("A closer search found both")
        loop=intron().scale(1.5).move_to([-3.4,.2,0])
        both=label("both an intron and splicing machinery",0,-3.5,30,GOLD)
        self.play(FadeOut(answer),FadeOut(f.ribbon),FadeIn(loop),FadeIn(both),run_time=.4)
        self.at("One tiny intron")
        self.play(FadeIn(label("35-bp intron",-3.4,-1.6,30,GOLD)),run_time=.4)
        self.at("and genes for")
        rings=VGroup(Circle(.25,color=GOLD,stroke_width=4).move_to([-3.85,1.55,0]),Circle(.25,color=GOLD,stroke_width=4).move_to([-2.95,1.55,0]))
        self.play(Create(rings),FadeIn(label("Prp8 · Prp11 homologues",-3.4,-2.2,26,GOLD)),run_time=.4)
        self.at("splicing proteins")
        self.play(FadeIn(label("Nixon et al., 2002",-3.4,-2.8,26)),run_time=.4)
        self.at("If introns arose during eukaryote evolution")
        self.play(FadeOut(both),FadeOut(f.tree.extra[2]),run_time=.3)
        mark=intron().scale(.8).move_to([2.25,-1.45,0])
        condition=label("before Giardia split,\nif introns arose\nin eukaryotes",4.85,-1.5,26,GOLD)
        self.play(FadeIn(mark),Create(Line(f.tree.eu,[1.85,-1.45,0],color=GOLD,stroke_width=2)),FadeIn(condition),run_time=.5)
        self.at("that event came before")
        self.play(Indicate(mark,color=GOLD,scale_factor=1.08),run_time=.5)
        self.finish()


class S09Monocerco(SpokenScene):
    def construct(self):
        c=cell("Monocercomonoides",-3.4,.65).scale(1.65,about_point=[-3.4,.65,0])
        self.add(c,tag(),label("Monocercomonoides",-3.4,3.15,30))
        branches=VGroup(*[Line(a,b,color=TEXT,stroke_width=3) for a,b in (
            ([.7,-2.4,0],[.7,1,0]),([.7,1,0],[1.5,1,0]),([1.5,-.35,0],[1.5,2.35,0]),
            ([1.5,2.35,0],[3.55,2.35,0]),([1.5,-.35,0],[2.5,-.35,0]),([2.5,-1.3,0],[2.5,.65,0]),
            ([2.5,.65,0],[3.55,.65,0]),([2.5,-1.3,0],[3.55,-1.3,0]))])
        tips=VGroup(organelle().move_to([3.85,2.35,0]),organelle().move_to([3.85,.65,0]),label("×",3.85,-1.3,42,RED))
        names=VGroup(label("relatives",5.15,2.35,28),label("relatives",5.15,.65,28),label("Monocercomonoides",4.9,-1.9,26))
        # A short elbow leader places the long name beside its own nested tip.
        names.add(Line([4.15,-1.3,0],[4.5,-1.65,0],color=RED,stroke_width=2))
        clade=VGroup(branches,tips,names).set_opacity(.2);self.add(clade)
        self.at("Next")
        empty=DashedVMobject(organelle().scale(1.65).move_to([-3.4,.45,0]),num_dashes=12)
        self.play(Create(empty),run_time=.6)
        self.at("with no mitochondrion at all")
        self.play(FadeIn(label("×",-3.4,.45,52,RED)),FadeIn(label("no mitochondrion",-3.4,-1.75,30)),run_time=.4)
        self.add(label("lacks hallmark proteins",-3.4,-2.35,26))
        self.at("Does that overturn common ancestry")
        q=stamp("Overturn common ancestry?",3.4,3.3,size=28)
        self.play(FadeIn(q),run_time=.4)
        self.at("No Its genes")
        self.play(FadeOut(q),clade.animate.set_opacity(1),run_time=.6)
        self.at("carrying mitochondria or reduced versions")
        self.play(FadeIn(label("mitochondria or reduced organelles",3.6,3.3,26,TEAL)),run_time=.4)
        self.at("Like whales losing hind legs")
        self.play(FadeIn(label("Karnkowska et al., 2016",3.4,-2.65,26)),run_time=.4)
        self.at("it most likely lost its mitochondrion later")
        self.play(FadeIn(label("most likely secondary loss,\nnot primitive absence",0,-3.35,30,RED)),run_time=.4)
        self.finish()


class S10DnaSetup(SpokenScene):
    def construct(self):
        tr=dna_tree().set_opacity(.14);rows=dna_overview()
        self.add(tr,rows,label("simulated: 60 aligned bases",-3.4,3.25,28))
        self.at("Line up matching stretches")
        lens=sequence_lens(0);self.play(FadeIn(lens),run_time=.5)
        self.at("and count differing sites")
        self.play(*[Indicate(rows.sites[i][4],color=GOLD,scale_factor=1.8) for i in (0,1)],run_time=.5)
        formula=Text("percent difference = (differing sites / aligned sites) × 100",font=FONT,font_size=28,t2c={"percent difference":GOLD,"differing sites":GOLD}).move_to([0,-3.35,0])
        self.play(FadeIn(formula),run_time=.4)
        self.at("Fewer differences usually mean")
        nxt=sequence_lens(20);self.play(ReplacementTransform(lens,nxt),run_time=.5);lens=nxt
        self.at("Compare six simulated sequences")
        for start in (30,40,50):
            nxt=sequence_lens(start);self.play(ReplacementTransform(lens,nxt),run_time=.4);lens=nxt;self.wait(.5)
        self.at("five eukaryotes and one bacterium")
        self.play(Indicate(rows[5],color=BLUE,scale_factor=1.015),run_time=.5)
        self.finish()


class S11DnaTree(SpokenScene):
    def construct(self):
        tr=dna_tree();self.add(tr.labels,label("simulated, computed",-3.4,3.25,28))
        texts=[f"Animal A–B: {DIFF[0,1]}/60 ({100*DIFF[0,1]/60:.1f}%)",f"A–Fungus: {DIFF[0,2]}/60 ({100*DIFF[0,2]/60:.1f}%)"]
        for i,n in ((3,"Plant"),(4,"Protist"),(5,"Bacterium")):
            v=DIFF[i,:i]*100/60;texts.append(f"{n}: {min(v):.1f}–{max(v):.1f}%")
        ys=(2.2,.65,-.9,-1.8,-2.7)
        vals=VGroup(*[label(t,-3.4,y,29,GOLD) for t,y in zip(texts,ys)])
        lens=sequence_lens(0);self.add(vals[0],label("sites 5, 25",-3.4,1.6,26),lens)
        self.at("Join the closest pair first")
        self.play(Create(tr.segments[0]),run_time=.6)
        self.at("The two animals differ least")
        self.play(Indicate(vals[0],color=GOLD,scale_factor=1.025),run_time=.4)
        self.at("so they join first")
        self.play(FadeOut(lens),run_time=.3)
        self.at("Fungus")
        self.play(FadeIn(vals[1]),Create(tr.segments[1]),FadeIn(label("sites 5, 6, 33, 58, 59",-3.4,.05,26)),run_time=.4)
        self.at("plant")
        self.play(FadeIn(vals[2]),Create(tr.segments[2]),run_time=.35)
        self.at("protus join in turn")
        self.play(FadeIn(vals[3]),Create(tr.segments[3]),run_time=.4)
        self.at("The bacterium differs most")
        self.play(FadeIn(vals[4]),Create(tr.segments[4]),run_time=.5)
        self.at("It is the out group")
        self.play(FadeIn(label("outgroup → root",3.3,-3.3,28,BLUE)),run_time=.4)
        self.finish()


class S12Blast(SpokenScene):
    def construct(self):
        tr=dna_tree();self.add(tr,label("simulated, computed",3.3,3.25,26))
        self.at("This sequence tree matches the cell package")
        p=package(-3.4,1.8).scale(1.5);self.play(FadeIn(p),run_time=.5)
        self.play(ReplacementTransform(p,node_package(tr)),run_time=.7)
        self.add(label("cell package\nand DNA agree",1.0,2.65,26,GOLD))
        self.at("In real research and lab investigations")
        card=RoundedRectangle(width=5.8,height=4.4,corner_radius=.18,color=TEXT,stroke_width=2).move_to([-3.4,.25,0])
        self.play(Create(card),FadeIn(label("real DNA databases",-3.4,1.65,30)),run_time=.5)
        self.at("a tool called BLAST")
        self.play(FadeIn(label("BLAST",-3.4,.55,44)),run_time=.4)
        self.at("It finds matching sequences")
        self.play(FadeIn(label("matching sequences",-3.4,-.55,28)),run_time=.4)
        self.at("reports the percent of sites that match")
        self.play(FadeIn(label("percent identity\n% matching sites",-3.4,-1.5,28,GOLD)),run_time=.4)
        self.finish()


class S13Idea(SpokenScene):
    def construct(self):
        w=specimens(features=True,bacterium=False)
        # Schematic recap includes the loss lineage, which was not an aligned taxon.
        tr=old_tree();badge=old_badge(tr);badge[2].shift(DOWN*.18);self.add(w,tr,badge,label("schematic recap · DNA evidence agrees",0,-3.6,26))
        self.at("Every eukaryote carries organelles")
        self.play(*[Indicate(VGroup(*c.parts[:2]),color=TEAL,scale_factor=1.04) for c in w.cells],run_time=.5)
        self.at("linear chromosomes")
        self.play(*[Indicate(c.parts[2],color=PURPLE,scale_factor=1.08) for c in w.cells],run_time=.5)
        self.at("and introns from one common ancestor")
        self.play(*[Indicate(c.parts[3],color=GOLD,scale_factor=1.08) for c in w.cells],run_time=.5)
        self.at("Independent")
        self.play(FadeIn(label("shared package + DNA tree → one eukaryotic ancestor",0,-3.0,32)),run_time=.5)
        self.at("When one lineage lacks a piece")
        # Its own branch from the eukaryotes' node: a metamonad, no closer to animals than to plants or fungi.
        twig=VGroup(Line([2.25,1.15,0],[4.35,-.28,0],color=TEXT,stroke_width=3))
        self.play(Create(twig),FadeIn(label("×",3.3,.435,44,RED)),run_time=.5)
        name=label("Monocercomonoides",5.05,-.55,26)
        self.play(FadeIn(name),run_time=.3)
        self.at("it most likely lost that piece later")
        self.play(FadeIn(label("× mitochondrion: most likely lost later",-3.4,-1.5,28,RED)),run_time=.4)
        self.finish()


class S14End(EndCard):
    LINE="One ancestor explains the package;\nmissing pieces were most likely lost."
