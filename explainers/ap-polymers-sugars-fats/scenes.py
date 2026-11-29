"""One Water per Bond — schematic, carried polymer workbench.

Colours follow the existing shared map in CHAPTERS.md. label/stamp/Plot
reuse the ap-chi-square house helpers; quantitative geometry comes from
the chapter's mass data, tree edge counts, and b + 1 tip equation.
All blocks, organism cartoons, and water tokens are schematic, not molecules.
"""
from bp_style import *
from bp_parts import countdown

BG = "#0B1422"
BLUE, GREEN, RED = "#4A9EE8", "#4CC38A", "#E86464"
MINT, LIME, PURPLE = "#7FE0C3", "#B5E550", "#A87CE8"
ORANGE, TEAL, ROSE = "#E8833A", "#3FB8C0", "#E86CA8"
WHITE = TEXT
LESSON_TITLE = "Polymers, Sugars and Fats: One Reaction Builds Them, Packing Decides What They Do"


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width + .4, height=t.height + .3,
                         corner_radius=.12, stroke_color=color, stroke_width=2,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


class Plot:
    """Reference film's explicit affine data-to-scene transformation."""
    def __init__(self, box, xr, yr):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr

    def pt(self, x, y):
        return np.array([self.x0 + (x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0 + (y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0), 0.])


def block(x, y, color=GOLD, size=.85, text=None):
    b = RoundedRectangle(width=size, height=size, corner_radius=.12,
                         stroke_color=color, stroke_width=3,
                         fill_color=color, fill_opacity=.33).move_to([x, y, 0])
    g = VGroup(b)
    if text is not None:
        g.add(label(str(text), x, y, 24, color))
    return g


def water(x, y, text=True, small=False):
    # A labelled water token: deliberately no atoms or molecular geometry.
    w, h = (1.15, .57) if not small else (.43, .40)
    b = RoundedRectangle(width=w, height=h, corner_radius=.23,
                         color=BLUE, fill_color=BLUE, fill_opacity=.24,
                         stroke_width=2).move_to([x, y, 0])
    return VGroup(b, label("H + OH", x, y, 22, BLUE)) if text else VGroup(b)


def world():
    track = RoundedRectangle(width=8.35, height=4.8, corner_radius=.25,
                             stroke_color="#294058", stroke_width=2,
                             fill_color="#101F31", fill_opacity=.7).move_to([-2, -.05, 0])
    rail = Line([2.45, -2.5, 0], [2.45, 2.25, 0], color="#294058", stroke_width=2)
    well = RoundedRectangle(width=8.35, height=.83, corner_radius=.2,
                            stroke_color=BLUE, stroke_width=2,
                            fill_color=BLUE, fill_opacity=.05).move_to([-2, 2.99, 0])
    return VGroup(track, rail, well,
                  label("schematic", -5.28, -2.75, 22),
                  label("water", 3.43, 3.0, 28, BLUE))


def header(s, color=TEXT):
    return label(s, -2, 1.83, 30, color)


def rail(*rows):
    return VGroup(*[label(t, 4.43, 1.55-i*.82, size, c)
                    for i, (t, c, size) in enumerate(rows)])


def counts(n, mode="out"):
    k = n - 1
    return rail((f"{n} blocks", TEXT, 32),
                (f"{k} bond" + ("s" if k != 1 else ""), WHITE, 32),
                (f"{k} water" + ("s" if k != 1 else "") + f" {mode}", BLUE if mode == "out" else RED, 28))


def chain(n=5, y=-.1, color=GOLD, joined=True):
    xs = np.linspace(-5.4, 1.4, n)
    size = 1.18 if n <= 5 else .54
    nodes = VGroup(*[block(x, y, color, size) for x in xs])
    if n <= 5:
        for b in nodes:
            b[0].stretch_to_fit_height(1.6)
    bonds = VGroup(*[Line(nodes[i].get_right(), nodes[i+1].get_left(),
                         color=WHITE, stroke_width=5) for i in range(n-1)])
    return nodes, bonds


def well_tokens(n, labelled=True):
    if n <= 4:
        return VGroup(*[water(-5.05+i*2.0, 2.99, labelled) for i in range(n)])
    return VGroup(*[water(-5.55+i*.88, 2.99, False, True) for i in range(n)])


def question_frame():
    w = world()
    nodes, bonds = chain(10, y=-.4)
    for i, b in enumerate(nodes):
        b[0].stretch_to_fit_height(1.8)
        b.add(label(str(i+1), b.get_x(), b.get_y(), 22, GOLD))
    badges = VGroup(*[stamp("?", l.get_center()[0], 1.0, TEXT, 22) for l in bonds])
    q = label("10 glucose blocks in a chain.\nHow many waters left?", 0, -3.15, 32)
    r = rail(("n = 10", WHITE, 34), ("waters: ?", BLUE, 32))
    unknown = stamp("? waters", -2, 2.99, BLUE, 28)
    h = header("Count the glucose blocks", GOLD)
    return w, nodes, bonds, badges, q, r, unknown, h


def branch_positions():
    # Exactly ten nodes and nine edges, still an open tree.
    return [(-5.4+i*.7556, -.1) for i in range(6)] + [(-3.133, .95), (-2.378, .95),
                                                               (-1.622, .95), (-.866, .95)]


def tree_nodes(points, edges, size=.45):
    n = VGroup(*[block(x, y, size=size) for x, y in points])
    e = VGroup()
    for a,b in edges:
        start,end=n[a].get_center(),n[b].get_center()
        delta=end-start
        # Clip to the square cartoons, rather than drawing through their labels.
        cut=delta*(size/2+.025)/max(abs(delta[0]),abs(delta[1]))
        e.add(Line(start+cut,end-cut,color=WHITE,stroke_width=3).set_z_index(-1))
    return n, e


def small_chain(x, y, n=6, dx=.58, size=.35):
    return tree_nodes([(x+i*dx, y) for i in range(n)], [(i, i+1) for i in range(n-1)], size)


def polys_frame():
    # Abstract block trees. No rings, linkage angles, or chemical structures.
    fibres = VGroup()
    for y in (1.0, .56, .12):
        a, b = small_chain(-5.3, y, n=11, dx=.64, size=.30)
        fibres.add(b, a)
    fibres.add(label("cellulose · stiff plant fibres", -2, 1.88, 28, GOLD))
    stn, ste = small_chain(-5.35, -1.0, n=5, dx=.45, size=.27)
    starch = VGroup(ste, stn)
    starch.add(*tree_nodes([(-5.35+i*.45, -1.9) for i in range(5)]+[(-4.45, -1.43)],
                          [(0,1),(1,2),(2,3),(3,4),(2,5)], .27)[::-1])
    starch.add(label("starch", -4.4, -.45, 28, GOLD))
    gp = [(-2.1+i*.58, -1.85) for i in range(6)]
    gp += [(-2.1+i*.58, -1.13) for i in range(1,5)]
    ge = [(i,i+1) for i in range(5)]+[(i,i+5) for i in range(1,5)]
    gn, gb = tree_nodes(gp, ge, .29)
    glycogen = VGroup(gb, gn, label("glycogen", -.65, -.45, 28, GOLD))
    return fibres, starch, glycogen


class S00Title(TitleCard):
    TITLE = "One Water per Bond"
    LESSON = LESSON_TITLE

    def construct(self):
        self.camera.background_color = BG
        w=world()
        self.add(w)
        nodes, bonds = chain()
        tokens = well_tokens(3)
        self.add(nodes, bonds, tokens)
        # Dim the carried world itself; a cover panel would clip its schematic tag.
        VGroup(w,nodes,bonds,tokens).set_opacity(.15)
        shade = Rectangle(width=12.9, height=5.0, stroke_width=0,
                          fill_color=BG, fill_opacity=.96)
        title = label(self.TITLE, 0, .65, 52, TEXT)
        lesson = label("Polymers, Sugars and Fats:\nOne Reaction Builds Them,\nPacking Decides What They Do", 0, -1.05, 27)
        self.add(shade, lesson)
        self.play(FadeIn(title, shift=UP*.1), run_time=.45)
        self.wait(1.55)


class S01Question(SpokenScene):
    def construct(self):
        self.camera.background_color = BG
        self.add(world())
        groups, links = VGroup(), VGroup()
        for y, c, name in [(1.25, GOLD, "starch"), (0, MINT, "protein"), (-1.25, PURPLE, "DNA")]:
            ns, es = small_chain(-4.15, y, 5, 1.05, .68)
            ns.set_color(c)
            groups.add(VGroup(ns, label(name, -5.35, y, 26, c)))
            links.add(es)
        self.add(groups)
        self.at("How can one chemical step")
        self.play(LaggedStart(*[Create(e) for e in links], lag_ratio=.3), run_time=1.25)
        q = rail(("One step builds", TEXT, 30), ("and breaks them.", TEXT, 30), ("How?", TEXT, 40))
        self.play(FadeIn(q), run_time=.45)
        self.at("And how does your gut")
        self.play(FadeOut(links), *[g[0].animate.shift(RIGHT*.12) for g in groups], run_time=.85)
        self.at("One reaction runs both ways")
        self.play(FadeIn(links), run_time=.55)
        self.finish()


class S02Dehydration(SpokenScene):
    def construct(self):
        self.camera.background_color = BG
        self.add(world())
        ns, es = chain()
        for i in range(2): ns[i].shift(LEFT*.12)
        self.add(ns[0], ns[1])
        self.at("Cells join small building blocks")
        self.play(ns[0].animate.shift(RIGHT*.12), ns[1].animate.shift(RIGHT*.12), Create(es[0]), run_time=.65)
        self.at("called monomers")
        name = header("monomers", GOLD)
        self.play(FadeIn(name), run_time=.4)
        self.at("into long chains called polymers")
        self.play(Transform(name,header("monomers → polymer",GOLD)),run_time=.5)
        self.at("Each new covalent bond")
        bondname = label("covalent bond", 4.4, 1.3, 28)
        self.play(Indicate(es[0], color=WHITE), FadeIn(bondname), run_time=.5)
        self.at("removes a hydrogen")
        h = stamp("H", -4.95, 1.08, TEXT, 24)
        self.play(FadeIn(h), run_time=.35)
        self.at("and a hydroxyl group")
        oh = stamp("OH", -3.15, 1.08, TEXT, 24)
        self.play(FadeIn(oh), run_time=.35)
        self.at("One water's worth of atoms leaves")
        waters = well_tokens(4)
        self.play(FadeOut(name),FadeOut(bondname),run_time=.2)
        direction=Arrow([-4.1,1.1,0],[-4.9,2.2,0],color=GREEN,buff=.05,stroke_width=4)
        self.play(Create(direction),FadeOut(h),FadeOut(oh),FadeIn(waters[0],shift=DOWN*.4),run_time=.45)
        self.play(FadeOut(direction),run_time=.15)
        counter = counts(2)
        self.add(counter)
        for i in range(2,5):
            self.play(FadeIn(ns[i],shift=DOWN*.45), Create(es[i-1]),
                      FadeIn(waters[i-1]),
                      Transform(counter, counts(i+1)), run_time=.5)
        self.at("That is dehydration synthesis")
        self.play(FadeIn(header("dehydration synthesis", GREEN)),
                  FadeIn(label("monomers → polymer", -2, -1.6, 30, GREEN)), run_time=.5)
        self.finish()


class S03Hydrolysis(SpokenScene):
    def construct(self):
        self.camera.background_color = BG
        self.add(world())
        ns, es = chain()
        ws = well_tokens(4)
        self.add(ns, es, ws, header("dehydration synthesis", GREEN))
        self.at("Run the step backward")
        self.play(FadeOut(self.mobjects[-1]), run_time=.35)
        self.at("Adding water cleaves the covalent bond")
        arrows = VGroup(*[Arrow(w.get_bottom(), e.get_center()+UP*.42,
                                color=RED, buff=.12, stroke_width=3)
                         for w,e in zip(ws,es)])
        self.play(Create(arrows), run_time=.45)
        self.play(FadeOut(arrows),*[w.animate.move_to(e.get_center()+UP*1.25) for w,e in zip(ws,es)], run_time=.65)
        self.play(FadeOut(es), run_time=.45)
        self.at("placing hydrogen on one block")
        hs = VGroup(*[label("H", ns[i].get_x()+.38, -1.23, 22) for i in range(4)])
        self.play(FadeOut(ws), FadeIn(hs), run_time=.4)
        self.at("and hydroxyl on the next")
        ohs = VGroup(*[label("OH", ns[i+1].get_x()-.32, -1.23, 22) for i in range(4)])
        self.play(FadeIn(ohs), run_time=.4)
        self.at("That is hydrolysis")
        self.play(FadeIn(header("hydrolysis", RED)),
                  FadeIn(rail(("4 waters added", RED, 28), ("4 bonds broken", RED, 28))), run_time=.4)
        self.at("Real cells spend energy")
        note = label("Real cells spend energy to build\nand usually release other small molecules.", 0, -3.18, 27)
        self.play(FadeIn(note), run_time=.45)
        self.at("but counted from free blocks")
        self.play(FadeIn(label("bookkeeping from free blocks", -2, -2.02, 27)), run_time=.4)
        self.finish()


class S04Mass(SpokenScene):
    def construct(self):
        self.camera.background_color = BG
        self.add(world(), header("Mass across a link"))
        a, b = block(-4.8, .3, size=1.05, text="glucose"), block(-2.8, .3, size=1.05, text="glucose")
        # Longer labelled blocks keep all type at its native size.
        for g in (a,b): g[0].stretch_to_fit_width(1.75)
        self.add(a,b)
        self.at("Check the mass across a link")
        self.wait(.4)
        self.at("Two free glucose blocks")
        mass_label=label("180.16 each", -3.8, -.7, 28, GOLD)
        self.play(FadeIn(mass_label), run_time=.4)
        p = Plot((2.95, 5.95, -1.8, 1.35), (0, 3), (0, 360.32))
        def segment(x, base, mass, c):
            y0, y1 = p.pt(0,base)[1], p.pt(0,base+mass)[1]
            return Rectangle(width=.83, height=y1-y0, stroke_color=c, fill_color=c,
                             fill_opacity=.7).move_to([x,(y0+y1)/2,0])
        left = VGroup(segment(3.45,0,180.16,GOLD), segment(3.45,180.16,180.16,GOLD))
        right = VGroup(segment(5.4,0,342.30,GOLD), segment(5.4,342.30,18.02,BLUE))
        self.play(GrowFromEdge(left,DOWN), run_time=.65)
        self.at("the joined sugar plus the lost water")
        self.play(b.animate.move_to([-2.7,.3,0]), Create(Line([-3.925,.3,0],[-3.575,.3,0],color=WHITE,stroke_width=5)),
                  FadeIn(water(-.95,.3)), GrowFromEdge(right,DOWN),
                  Transform(mass_label,label("joined sugar + water",-2.8,-.7,28)),run_time=.7)
        vals = VGroup(label("180 + 180", 3.5, -2.17, 22, GOLD), label("342 + 18",5.45,-2.17,22),
                      label("342.30 + 18.02",-2,-1.55,28), label("computed · rounded bars",4.4,-2.62,22))
        self.play(FadeIn(vals), run_time=.4)
        self.at("No mass disappears")
        top = DashedLine([2.9,1.35,0],[6.0,1.35,0],color=WHITE)
        self.play(Create(top), FadeIn(label("360.32 = 360.32",-2,-2.1,28)),
                  FadeIn(label("360",4.4,1.65,26)), run_time=.5)
        self.at("Each new link between blocks")
        self.play(FadeIn(label("−18 per new link between blocks",0,-3.25,30,BLUE)), run_time=.45)
        self.finish()


class S05Elements(SpokenScene):
    def construct(self):
        self.camera.background_color = BG
        self.add(world())
        names = ["carbohydrates", "proteins", "nucleic acids", "lipids"]
        colors = [GOLD, MINT, PURPLE, ORANGE]
        ys = [1.55,.43,-.69,-1.81]
        rows = VGroup()
        for y,c,n in zip(ys,colors,names):
            bits = VGroup(*[block(-3.4+i*.63,y,c,.42) for i in range(5)])
            rows.add(VGroup(label(n,-4.95,y,24,c),bits))
        # Phospholipid is an explicit labelled cartoon, with no atom geometry.
        rows[3][1].become(VGroup(block(-3.2,-1.81,WHITE,.5),
                                RoundedRectangle(width=1.5,height=.22,color=ORANGE,fill_opacity=.3).move_to([-2.2,-1.57,0]),
                                RoundedRectangle(width=1.5,height=.22,color=ORANGE,fill_opacity=.3).move_to([-2.2,-1.84,0]),
                                RoundedRectangle(width=1.5,height=.22,color=TEAL,fill_opacity=.3).move_to([-2.2,-2.11,0]),
                                block(-.45,-1.48,PURPLE,.4),
                                label("head",.28,-1.48,22,PURPLE),
                                RoundedRectangle(width=.15,height=.55,color=ORANGE,fill_opacity=.3).move_to([-.55,-2.0,0]),
                                RoundedRectangle(width=.15,height=.55,color=TEAL,fill_opacity=.3).move_to([-.33,-2.0,0])))
        self.add(rows, label("C H N O P S",4.4,2.0,28))
        self.at("All four classes share")
        base = VGroup(*[label("C H O",1.5,y,24,WHITE) for y in ys])
        self.play(FadeIn(base),run_time=.5)
        self.at("Nitrogen sits in both")
        nitrogen = VGroup(*[stamp("N",-.05,y,MINT,24) for y in ys[1:3]])
        self.play(FadeIn(nitrogen),FadeIn(label("N: in both",4.4,1.38,30,MINT)),run_time=.5)
        self.at("Phosphorus marks nucleic acids")
        phosphorus = VGroup(stamp("P",.58,ys[2],PURPLE,24))
        self.play(FadeIn(phosphorus),run_time=.4)
        self.at("and phospholipid heads")
        self.play(Indicate(rows[3][1][4],color=PURPLE),
                  FadeIn(label("P: nucleic acids + heads",4.4,.4,22,PURPLE)),run_time=.5)
        self.at("Sulfur appears in some amino acids")
        sulfur = VGroup(stamp("S",-2.77,.95,LIME,22),stamp("S",-1.51,.95,LIME,22))
        self.play(FadeIn(sulfur),FadeIn(label("S: some amino acids",4.4,-.7,24,LIME)),run_time=.5)
        self.at("but not in DNA's nucleotides")
        self.play(FadeIn(label("No S in DNA",4.4,-1.8,26)),run_time=.4)
        self.finish()


def virus(x, y):
    coat = RoundedRectangle(width=2.25,height=1.85,corner_radius=.45,
                            color=MINT,stroke_width=5,fill_color=MINT,fill_opacity=.08).move_to([x,y,0])
    core = stamp("DNA",x,y,PURPLE,28)
    foot = VGroup(Line([x,y-.95,0],[x,y-1.4,0],color=MINT),
                  Line([x-.5,y-1.5,0],[x,y-1.25,0],color=MINT),
                  Line([x+.5,y-1.5,0],[x,y-1.25,0],color=MINT))
    return VGroup(coat,core,foot)


class S06Hershey(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        self.add(world(),label("C H N O P S",4.4,2.0,28))
        a,b=virus(-4.1,.3),virus(.0,.3)
        bacteria=VGroup(*[RoundedRectangle(width=2.3,height=.66,corner_radius=.32,
                                          color=TEXT,fill_opacity=.1).move_to([x,-1.8,0]) for x in (-4.1,0)])
        self.add(a,b,bacteria,header("Viral labels"))
        self.at("That element split is testable")
        self.wait(.4)
        self.at("Alfred Hershey and Martha Chase")
        self.play(FadeIn(label("Hershey & Chase · 1952",0,-3.25,28)),run_time=.4)
        self.at("tagged viral protein coats")
        self.play(a[0].animate.set_stroke(LIME,7),run_time=.45)
        self.at("with radioactive sulfur")
        s=stamp("S",-4.1,1.65,LIME,28)
        self.play(FadeIn(s),FadeIn(label("S → protein",4.4,.7,30,LIME)),run_time=.45)
        self.at("They tagged viral DNA")
        self.play(Indicate(b[1],color=PURPLE),run_time=.5)
        self.at("with radioactive phosphorus")
        self.play(FadeIn(stamp("P",0,1.65,PURPLE,28)),
                  FadeIn(label("P → DNA",4.4,-.35,30,PURPLE)),run_time=.45)
        self.at("Each label tracked its own class")
        self.play(Indicate(s,color=LIME,scale_factor=1.12),Indicate(b[1],color=PURPLE),run_time=.6)
        self.finish()


class S07Fat(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        self.add(world(),header("Lipids"))
        backbone=RoundedRectangle(width=.9,height=3.2,corner_radius=.16,color=WHITE,
                                  fill_color=WHITE,fill_opacity=.17).move_to([-4.75,-.1,0])
        ys=[.95,-.1,-1.15]
        tails=VGroup(*[RoundedRectangle(width=3.35,height=.6,corner_radius=.12,
                                       color=c,fill_color=c,fill_opacity=.4).move_to([-1.1,y,0])
                      for c,y in zip((ORANGE,ORANGE,TEAL),ys)])
        bonds=VGroup(*[Line([-4.3,y,0],[-2.775,y,0],color=WHITE,stroke_width=5) for y in ys])
        self.add(backbone,tails)
        self.at("Lipids break the chain rule")
        self.wait(.4)
        self.at("A fat joins one glycerol backbone")
        self.play(FadeIn(label("glycerol",-4.75,-2.04,26)),run_time=.4)
        self.at("to three fatty acid tails")
        tailname=label("fatty-acid tails",-.9,-2.04,27,ORANGE)
        self.play(FadeIn(tailname),run_time=.4)
        self.at("Each covalent link still removes")
        ws=well_tokens(3)
        for i in range(3):
            self.play(Create(bonds[i]),FadeIn(ws[i],shift=DOWN*.5),run_time=.6)
        self.play(FadeIn(rail(("4 pieces",WHITE,32),("3 bonds",WHITE,32),("3 waters",BLUE,32))),run_time=.35)
        self.at("then assembly stops")
        self.play(FadeOut(tailname),run_time=.2)
        extra=RoundedRectangle(width=2,height=.4,corner_radius=.1,color=ORANGE,
                               fill_color=ORANGE,fill_opacity=.25).move_to([-.9,-2.0,0])
        # Brief, explicit failed fourth attachment, without adding a bond.
        self.play(FadeIn(extra),run_time=.2)
        self.play(extra.animate.shift(LEFT*.55),rate_func=there_and_back,run_time=.6)
        self.play(FadeOut(extra),run_time=.2)
        self.at("With only four pieces")
        self.play(FadeIn(label("fat: 4 pieces, not a polymer",0,-3.25,32)),run_time=.45)
        self.finish()


class S08Question(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        w,ns,es,badges,q,r,u,h=question_frame()
        self.add(w,ns,es)
        self.at("Now test the link rule")
        self.play(FadeIn(h),run_time=.45)
        self.at("Count the glucose blocks on screen")
        self.play(FadeIn(r),FadeIn(badges),run_time=.5)
        self.at("How many water molecules left")
        self.play(FadeIn(q),FadeIn(u),run_time=.45)
        self.finish()


class S09Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.add(*question_frame())
        # 5-s ring empties over the pause, so the predict beat is not a dead frame.
        ring, run = countdown(5, center=[4.43, -1.3, 0], color=GOLD)
        self.add(ring)
        self.play(run)


class S10Reveal(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        w,ns,es,badges,q,r,u,h=question_frame()
        self.add(w,ns,es,badges,q,r,u,h)
        self.at("One fewer than the blocks")
        self.play(FadeOut(q),FadeOut(u),Transform(h,header("One fewer than the blocks",GOLD)),run_time=.45)
        self.at("Count the bonds between neighbors")
        ws=well_tokens(9,False)
        numbers=VGroup()
        for i in range(9):
            num=label(str(i+1),badges[i].get_x(),1.0,22)
            numbers.add(num)
            self.play(ReplacementTransform(badges[i],num),FadeIn(ws[i],shift=DOWN*.25),run_time=.16)
        self.play(Transform(r,rail(("n − 1 = 9 bonds",WHITE,26),("9 waters",BLUE,32))),run_time=.35)
        self.at("Any open chain")
        self.play(FadeOut(numbers),run_time=.35)
        self.at("straight or branched")
        pts=branch_positions()
        edges=[(i,i+1) for i in range(5)]+[(3,6),(6,7),(7,8),(8,9)]
        bn,be=tree_nodes(pts,edges,.54)
        # Keep the ten numbered blocks when rearranging; edge count stays nine.
        for i,n in enumerate(bn):n.add(label(str(i+1),n.get_x(),n.get_y(),22,GOLD))
        self.play(Transform(ns,bn),Transform(es,be),run_time=.8)
        self.at("holds one fewer bond than blocks")
        self.play(FadeIn(label("Open chains: n − 1",0,-3.0,30)),
                  FadeIn(label("no loops or cross-links",0,-3.55,24)),run_time=.4)
        self.at("That gives the water count")
        self.play(Indicate(ws,color=BLUE,scale_factor=1.03),run_time=.5)
        self.finish()


class S11Polysaccharides(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        self.add(world())
        # Bread and furniture are simple physical-object cartoons.
        bread=VGroup(RoundedRectangle(width=2.2,height=1.25,corner_radius=.4,color=GOLD,
                                      fill_color=GOLD,fill_opacity=.3).move_to([-4.1,.5,0]),
                     label("bread",-4.1,-.6,28,GOLD))
        table=VGroup(Rectangle(width=2.4,height=.25,color=GOLD,fill_opacity=.5).move_to([.1,.9,0]),
                     Line([-.8,.75,0],[-.8,-.4,0],color=GOLD,stroke_width=7),
                     Line([1,.75,0],[1,-.4,0],color=GOLD,stroke_width=7),label("wooden table",.1,-.9,26,GOLD))
        self.add(bread,table)
        self.at("Now compare bread with a wooden table")
        self.wait(.6)
        self.at("Bread starch and the table's cellulose")
        same=rail(("same monomer",TEXT,28),("pure glucose",GOLD,32))
        self.play(FadeIn(same),run_time=.4)
        self.at("are both built from pure glucose")
        fibres,starch,glycogen=polys_frame()
        for i in range(3):
            fibres[2*i].shift(DOWN*i*.35)
            fibres[2*i+1].shift(DOWN*i*.35)
        self.play(FadeOut(bread),FadeOut(table),FadeIn(VGroup(*fibres[:6])),run_time=.6)
        self.at("Straight cellulose chains pack")
        self.play(*[fibres[j].animate.shift(UP*(j//2)*.35) for j in range(6)],run_time=.65)
        self.play(FadeIn(fibres[-1]),run_time=.35)
        self.at("Starch has straight and branched chains")
        self.play(FadeIn(starch),run_time=.6)
        self.at("and glycogen branches heavily")
        self.play(FadeIn(glycogen),run_time=.6)
        self.at("both store energy")
        energy=label("energy stores",-2,-3.2,30,GOLD)
        self.play(FadeIn(energy),run_time=.4)
        self.at("Branching changes link pattern")
        self.play(Transform(energy,label("Branching changes link pattern",0,-3.2,30)),run_time=.4)
        self.at("and not the bond count")
        self.play(FadeIn(label("same n − 1 rule",4.4,-.5,28)),run_time=.4)
        self.finish()


def tip_world():
    """Equal-size 22-block open trees. b=0 or 10 gives b+1=1 or 11."""
    # Linear open path is folded to fit; it has no branch points.
    lp=[]
    for j in range(3):
        xs=list(np.linspace(-5.75,-2.65,8 if j<2 else 6))
        if j%2:xs.reverse()
        lp.extend((x, .95-j*1.13) for x in xs)
    ln,le=tree_nodes(lp,[(i,i+1) for i in range(21)],.23)
    # Trunk: 11 nodes, plus one side leaf per node. First 10 trunk nodes branch.
    rp=[(-1.75+i*.31,-.75) for i in range(11)]
    rp += [(-1.75+i*.31, .45 if i%2==0 else -1.9) for i in range(11)]
    re=[(i,i+1) for i in range(10)]+[(i,i+11) for i in range(11)]
    rn,rb=tree_nodes(rp,re,.22)
    ends=[11+i for i in range(11)]
    lt=SurroundingRectangle(ln[-1],buff=.075,color=RED,stroke_width=4)
    rt=VGroup(*[SurroundingRectangle(rn[i],buff=.065,color=RED,stroke_width=3) for i in ends])
    return ln,le,rn,rb,lt,rt


class S12Tips(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        self.add(world())
        ln,le,rn,rb,lt,rt=tip_world()
        self.add(le,ln,rb,rn,label("unbranched",-4.2,1.85,28,GOLD),
                 label("branched",-.2,1.85,28,GOLD))
        self.at("Why branch at all")
        self.wait(.4)
        self.at("enzyme works only at one kind of chain end")
        enzyme=stamp("enzyme",-4.8,-2.05,TEXT,24)
        self.play(FadeIn(enzyme),Create(lt),run_time=.5)
        self.at("called a tip")
        tiplabel=label("tip",-2.85,-2.05,26,RED)
        self.play(FadeIn(tiplabel),run_time=.4)
        self.at("One straight chain offers a single tip")
        self.play(FadeIn(label("1 tip",3.25,-1.25,26,RED)),run_time=.4)
        self.at("Every branch point adds another working tip")
        self.play(Create(rt),FadeIn(label("b + 1 tips",4.4,2.15,28,RED)),run_time=.65)
        self.play(FadeOut(enzyme),FadeOut(tiplabel),run_time=.25)
        # Plot heights are exactly 1 and 11, calculated from branch counts.
        p=Plot((2.9,6.0,-1.9,.8),(0,1),(0,11))
        bars=VGroup()
        for x,b in [(3.25,0),(5.25,10)]:
            tips=b+1
            height=p.pt(0,tips)[1]-p.y0
            bars.add(Rectangle(width=.75,height=height,color=RED,fill_color=RED,
                               fill_opacity=.6).move_to([x,p.y0+height/2,0]))
        self.play(GrowFromEdge(bars,DOWN),FadeIn(label("11 tips",5.25,1.2,26,RED)),
                  FadeIn(label("b = 0",3.25,-2.2,22)),FadeIn(label("b = 10",5.25,-2.2,22)),
                  FadeIn(label("computed tip count",4.45,-2.75,22)),run_time=.55)
        self.at("With enzymes acting in parallel")
        # All eleven terminal glucose blocks leave at once; one leaves at left.
        self.play(FadeOut(rt),FadeOut(lt),FadeOut(rb[10:]),FadeOut(le[-1]),
                  ln[-1].animate.shift(DOWN*.36),
                  *[rn[i].animate.shift((UP if rn[i].get_y()>-.75 else DOWN)*.36) for i in range(11,22)],run_time=.65)
        self.at("a branched store releases glucose faster")
        self.play(FadeIn(label("up to ~11× faster at start",0,-3.05,30,RED)),run_time=.4)
        self.play(FadeIn(label("if all tips work at once",0,-3.6,25)),run_time=.35)
        self.finish()


class S13Idea(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        self.add(world())
        ns,es=small_chain(-5.2,.8,5,1.5,.72)
        self.add(ns,es)
        fibres,starch,glycogen=polys_frame()
        lower=VGroup(*fibres[:6]).shift(DOWN*1.7)
        # Use compact, carried examples of packing and branching beneath the reaction.
        lower.scale(.42,about_point=[-5.3,-1,0])
        gn,ge=tree_nodes([(-.9,-1.5),(-.2,-1.5),(.5,-1.5),(1.2,-1.5),(-.2,-.8),(.5,-2.15)],
                        [(0,1),(1,2),(2,3),(1,4),(2,5)],.31)
        self.add(lower,ge,gn,label("cellulose",-4.3,-.35,26,GOLD),
                 label("glycogen",.1,-.35,26,GOLD),rail(("n blocks",WHITE,30),("n − 1 bonds",WHITE,28)))
        self.at("So one reaction handles both building and digestion")
        title=header("One reaction, both ways")
        self.play(FadeIn(title),run_time=.45)
        self.at("Cells build polymers by removing water")
        ws=well_tokens(4)
        self.play(FadeOut(title),FadeIn(ws),
                  FadeIn(label("build",4.4,-.2,30,GREEN)),run_time=.6)
        self.at("and break them by adding water back")
        self.play(*[w.animate.move_to(e.get_center()+UP*.65) for w,e in zip(ws,es)],run_time=.6)
        self.play(FadeOut(ws),FadeOut(es),FadeIn(label("break",4.4,-1.2,30,RED)),run_time=.4)
        self.at("Which blocks join")
        self.play(Indicate(ns,color=GOLD,scale_factor=1.04),FadeIn(title),run_time=.45)
        self.at("and how their links are arranged")
        self.play(Indicate(lower,color=GOLD,scale_factor=1.05),Indicate(gn,color=GOLD,scale_factor=1.05),run_time=.5)
        self.at("decides how a polymer is used")
        self.play(FadeIn(label("remove water to build · add water to break\npattern sets job",0,-3.32,28)),run_time=.45)
        self.finish()


class S14End(EndCard):
    LINE = "Remove water to build, add water to break; pattern sets job."

    def construct(self):
        self.camera.background_color=BG
        mascot=hex_mascot(1.8).move_to([0,1.25,0])
        line=label("Remove water to build, add water to break;\npattern sets job.",0,-.75,36)
        host=label(SITE_HOST,0,-2.0,22,TEAL)
        self.play(FadeIn(mascot),FadeIn(line),run_time=.5)
        self.play(FadeIn(host),run_time=.3)
        self.play(Rotate(mascot.arm,angle=-.5,about_point=mascot.arm.get_start()),
                  rate_func=there_and_back,run_time=.5)
        self.finish()
