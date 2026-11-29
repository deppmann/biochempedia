"""The Order Folds the Chain — chapter 2.

Shared palette: ../CHAPTERS.md (unchanged). House label/stamp/affine Plot
helpers follow ap-chi-square/scenes.py. All protein drawings are schematic
block cartoons, never molecular structures. The only quantitative curves
are piecewise-linear interpolations of the supplied digitized 1961 Fig. 1
points. Final observations sit beyond an explicit broken time axis.
"""
from bp_style import *

ORANGE = "#F29E4C"
PURPLE = "#9A72AC"
LESSON_TITLE = "Nucleic Acids and Proteins: The Order Is the Message"
R_COLORS = (GOLD, TEAL, PURPLE, GOLD, TEAL, GOLD)


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width+.45, height=t.height+.30,
                         corner_radius=.12, stroke_color=color, stroke_width=2,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


def tile(color=WHITE, side=.40):
    return RoundedRectangle(width=side, height=side, corner_radius=.06,
                            stroke_color=color, stroke_width=2.5,
                            fill_color=color, fill_opacity=.38)


def schematic():
    return label("schematic", 5.45, 3.48, 22)


def chamber():
    # Same glass chamber and fixed water positions across all large views.
    glass = RoundedRectangle(width=12.3, height=5.45, corner_radius=.42,
                             stroke_color=BLUE, stroke_opacity=.48,
                             stroke_width=2, fill_color=BLUE, fill_opacity=.025)
    glass.move_to([0, .1, 0])
    # Review fix: motes moved off the right-hand label column and the
    # alpha-helix label, and drawn behind every label (z -1).
    pts = [(-5.6,1.9),(-4.7,2.2),(-3.5,2.15),(-2.0,2.3),(.2,2.1),
           (2.3,2.45),(1.3,2.45),(6.0,1.55),(6.0,-.1),(5.95,-1.25),
           (5.85,-2.35),(3.4,-2.45),(2.1,-2.2),(.0,-2.15),
           (-2.7,-2.1),(-3.55,-2.45),(-5.5,-1.1),(-5.75,.8)]
    water = VGroup(*[Dot([x,y,0], radius=.065+(i%3)*.012,
                        color=BLUE, fill_opacity=.65) for i,(x,y) in enumerate(pts)])
    water.set_z_index(-1)
    return VGroup(glass, water)


class Protein:
    """One continuous schematic backbone with independently movable R tiles."""
    def __init__(self, center=(-1.45,.15), state="folded", charged=False):
        self.center = np.array([*center, 0.])
        if state == "linear":
            coords = [(x, .0) for x in np.linspace(-3.7,3.7,6)]
        elif state == "unfolded":
            coords = [(-3.8,-.7),(-3.2,.7),(-2.4,1.05),(-1.7,.15),
                      (-1.0,-1.0),(-.25,-.6),(.5,.7),(1.2,1.0),
                      (1.9,.1),(2.5,-1.0),(3.1,-.8),(3.7,.5)]
        else:
            coords = [(-2,-1.3),(-2,1.4),(-.7,1.65),(-.7,.8),
                      (.7,.8),(.7,1.65),(2,1.4),(2,-1.3),
                      (.8,-1.6),(.8,-.7),(-.7,-.7),(-.7,-1.6)]
        self.pts = [self.center+np.array([x,y,0]) for x,y in coords]
        self.backbone = VMobject(color=WHITE,stroke_width=8).set_points_as_corners(self.pts)
        self.units = VGroup(*[tile(WHITE,.55 if state == "linear" else .27).move_to(p) for p in self.pts])
        # A schematic protein silhouette, not a rectangular panel or a
        # quantitative curve. The shallow notch is its cartoon working pocket.
        self.envelope = Polygon(*[self.center+np.array([x,y,0]) for x,y in
            [(-2.4,-1.45),(-2.4,1.35),(-1.75,2.025),(.55,2.025),
             (1.08,1.67),(1.65,2.025),(2.4,1.35),(2.4,-1.45),
             (1.72,-2.025),(-1.72,-2.025)]],
            stroke_color=GREEN,stroke_width=5,fill_color=GREEN,fill_opacity=.13)
        if state in ("linear", "unfolded"):
            self.envelope.set_opacity(0)
            indices = tuple(range(6)) if state == "linear" else (1,3,5,7,9,11)
            rc = [self.pts[i]+UP*((1.65 if state == "linear" else .9) * (1 if j%2==0 else -1))
                  for j,i in enumerate(indices)]
            colors = R_COLORS
        else:
            rc = [self.center+np.array([x,y,0]) for x,y in
                  [(-.62,-.03),(.05,-.03),(.72,-.03),(.05,.58),
                   (-2.12,.45),(2.12,.45),(-1.4,-1.75),(1.4,1.75)]]
            colors = (GOLD, PURPLE if charged else GOLD, GOLD, GOLD,
                      TEAL,PURPLE,TEAL,TEAL)
        self.r = VGroup(*[tile(c,.47).move_to(p) for c,p in zip(colors,rc)])
        self.stems = VGroup()
        if state in ("linear","unfolded"):
            for j,i in enumerate(indices):
                self.stems.add(Line(self.pts[i], rc[j],color=WHITE,stroke_width=3))
        self.plus = label("+", self.r[1].get_x(), self.r[1].get_y(), 30, TEXT)
        if not charged:
            self.plus.set_opacity(0)
        # Four independent solid orange staples, not hydrogen bonds. Review
        # fix: each now spans the gap between two separate stretches of the
        # chain (outer side to inner arm), so it visibly links distant loops.
        self.bridges = VGroup()
        for (xa,xb),y in [((-2,-.7),1.12),((.7,2),1.12),((-2,-.7),-1.12),((.8,2),-1.12)]:
            a = self.center+np.array([xa,y,0]); b = self.center+np.array([xb,y,0])
            staple = Line(a,b,color=ORANGE,stroke_width=6)
            self.bridges.add(staple)
        if state != "folded":
            self.bridges.set_opacity(0)
        self.all = VGroup(self.envelope,self.backbone,self.stems,self.units,
                          self.r,self.plus,self.bridges)


def sequence():
    return Protein(center=(-1.45,.15),state="linear")


def secondary():
    # Schematic ribbon geometry, never an atom-by-atom structure or a data
    # curve. A projected regular coil joins the angular pleated sheet.
    coil = ParametricFunction(
        lambda t: np.array([-4.2+.8*np.cos(t),-1.6+3.1*t/(6*PI),0]),
        t_range=[0,6*PI,.035],color=WHITE,stroke_width=12)
    sheet_coords = [(-3.4,1.5),(-1.8,1.5),(-1.3,.9),(-.8,1.5),
                    (-.3,.9),(.2,1.5),(.7,.9),(1.3,1.1),(1.3,-.3),
                    (.7,-.1),(.2,-.7),(-.3,-.1),(-.8,-.7),(-1.3,-.1),(-1.8,-.7)]
    sheet = VMobject(color=WHITE,stroke_width=12).set_points_as_corners(
        [np.array([x,y,0]) for x,y in sheet_coords])
    rail = coil.copy().append_points(sheet.get_points())
    hb = VGroup(*[DashedLine([x,-.5,0],[x,1.1,0],color=YELLOW,
                            stroke_width=3,dash_length=.11) for x in (-1.3,-.3,.7)])
    # Identical phase on successive schematic turns: endpoints lie exactly
    # on the white backbone, never on the coloured R-group tiles.
    phase = np.arccos(-.375)
    ys = [-1.6+3.1*(phase+2*k*PI)/(6*PI) for k in range(3)]
    hb.add(*[DashedLine([-4.5,a,0],[-4.5,b,0],color=YELLOW,
                       stroke_width=3,dash_length=.10) for a,b in zip(ys[:-1],ys[1:])])
    r = VGroup(*[tile(c,.38).move_to([x,y,0]) for c,(x,y) in zip(
        R_COLORS,[(-5.45,-1.5),(-5.45,-.45),(-3.0,1.25),(-1.8,1.98),(-.5,-1.1),(1.75,.6)])])
    # Review fix: each R tile hangs from the nearest point of the white
    # rail by a thin stem, so no R group floats free of its chain.
    rp = rail.get_points()
    stems = VGroup()
    for t in r:
        c = t.get_center()
        q = rp[np.argmin(np.linalg.norm(rp-c,axis=1))]
        d = q-c
        start = c+d/np.linalg.norm(d)*.19
        stems.add(Line(start,q,color=WHITE,stroke_width=3))
    return VGroup(rail,r,stems), hb


def multi_example(x=4.25,y=.0):
    # A separate multichain example; ribonuclease is never shown as multichain.
    a = RoundedRectangle(width=1.75,height=1.85,corner_radius=.5,
                         stroke_color=WHITE,stroke_width=4,
                         fill_color=WHITE,fill_opacity=.07).move_to([x-.65,y+.3,0])
    b = RoundedRectangle(width=1.75,height=1.85,corner_radius=.5,
                         stroke_color=WHITE,stroke_width=4,
                         fill_color=WHITE,fill_opacity=.07).move_to([x+.65,y-.3,0])
    contacts = VGroup(tile(TEAL,.32).move_to([x-.1,y+.15,0]),
                      tile(PURPLE,.32).move_to([x+.1,y-.15,0]))
    return VGroup(a,b,contacts)


def predict_frame():
    world = chamber()
    p = Protein(charged=True)
    top = label("Water-soluble protein",-1.3,3.3,34)
    question = label("Predict: charged R group in the oily core.\nIs the fold likely to hold?",0,-3.18,34)
    side = VGroup(label("oily core",4.25,.7,30,GOLD),
                  label("ionic +",4.25,-.15,30,PURPLE))
    return world,p,top,question,side


class S00Title(TitleCard):
    TITLE = "The Order Folds the Chain"
    LESSON = LESSON_TITLE

    def construct(self):
        self.add(chamber())
        p = Protein(center=(0,-.65))
        p.all.scale(.68)
        self.add(p.all)
        title = label(self.TITLE,0,1.7,48)
        lesson = label("Nucleic Acids and Proteins:\nThe Order Is the Message",0,3.38,22)
        brand = label(SITE_NAME,0,-3.25,22,TEAL)
        self.add(title,lesson,brand,schematic())
        self.wait(2)


class S01Question(SpokenScene):
    def construct(self):
        w = chamber(); p = Protein()
        self.add(w,p.all,schematic())
        self.at("Unfold an enzyme completely")
        reagent = VGroup(*[Dot([-5.7+(i%4)*.33,-1.7+(i//4)*.7,0],radius=.10,color=RED)
                           for i in range(20)])
        self.play(FadeIn(reagent),run_time=.4)
        loose = Protein(state="unfolded")
        loose.backbone.set_color(RED); loose.units.set_color(RED)
        self.play(Transform(p.all,loose.all),reagent.animate.shift(RIGHT*3.2),run_time=1.5)
        self.at("then take away")
        self.play(FadeOut(reagent),run_time=.7)
        self.at("Does it come back")
        q = label("Unfolded, then cleared.\nDoes it come back?",0,-3.18,40)
        self.play(FadeIn(q),run_time=.6)
        self.at("Where does a protein keep")
        tag = label("instructions for shape?",3.7,1.35,28)
        self.play(FadeIn(tag),run_time=.5)
        self.finish()


class S02AminoAcid(SpokenScene):
    def construct(self):
        self.add(chamber(),schematic())
        # Touching information tiles, without atom/bond geometry.
        cbox = RoundedRectangle(width=1.35,height=1.05,corner_radius=.12,color=WHITE,
                                fill_color=WHITE,fill_opacity=.14).move_to([-1.5,.1,0])
        self.add(cbox)
        self.at("Start with one building block")
        title = label("Amino acid",0,3.25,36)
        self.play(FadeIn(title),run_time=.45)
        self.at("A central carbon")
        self.play(FadeIn(label("C",-1.5,.1,42,WHITE)),run_time=.4)
        # Unlabelled arm tiles precede their spoken names.
        h = chip("H",WHITE,30).move_to([-1.5,1.8,0])
        am = chip("amine (−NH2)",WHITE,28).move_to([-4.15,.1,0])
        ca = chip("carboxyl (−COOH)",WHITE,28).move_to([2.15,.1,0])
        blanks = VGroup(*[RoundedRectangle(width=g.width,height=g.height,corner_radius=.14,
                           color=WHITE,fill_color=WHITE,fill_opacity=.1).move_to(g) for g in (h,am,ca)])
        self.at("three fixed arms")
        self.play(FadeIn(blanks),run_time=.45)
        self.at("hydrogen")
        self.play(ReplacementTransform(blanks[0],h),run_time=.3)
        self.at("amine group")
        self.play(ReplacementTransform(blanks[1],am),run_time=.3)
        self.at("carboxyl group")
        self.play(ReplacementTransform(blanks[2],ca),run_time=.35)
        r = chip("R",GOLD,34).move_to([-1.5,-1.7,0])
        self.at("The fourth arm")
        self.play(FadeIn(r),run_time=.5)
        self.at("variable R group")
        self.play(FadeIn(label("variable",1.4,-1.7,30)),run_time=.4)
        # Classes are less than one second apart: brief transformations, no
        # long animation that would consume the following spoken cue.
        # Review fix: the three classes accumulate in one row and stay on
        # screen, instead of each replacing the last after under a second.
        info = VGroup(label("nonpolar (hydrophobic)",0,-3.2,28,GOLD),
                      label("polar (hydrophilic)",0,-3.2,28,TEAL),
                      label("ionic (+ or −)",0,-3.2,28,PURPLE)).arrange(RIGHT,buff=.75).move_to([0,-3.2,0])
        self.at("nonpolar")
        self.play(FadeIn(info[0]),run_time=.25)
        self.at("polar")
        self.play(Transform(r,chip("R",TEAL,34).move_to(r)),FadeIn(info[1]),run_time=.25)
        self.at("ionic")
        self.play(Transform(r,chip("R",PURPLE,34).move_to(r)),FadeIn(info[2]),run_time=.25)
        self.finish()


class S03Peptide(SpokenScene):
    def construct(self):
        self.add(chamber(),schematic())
        left = chip("amino acid",WHITE,30).move_to([-3.6,.25,0])
        right = chip("amino acid",WHITE,30).move_to([1.5,.25,0])
        self.add(left,right)
        names = VGroup(label("carboxyl",-2.6,1.35,28),label("amine",.55,1.35,28))
        self.at("Two amino acids")
        self.play(FadeIn(names),run_time=.6)
        bond = Line([-2.05,.25,0],[-.05,.25,0],color=WHITE,stroke_width=12)
        self.at("join carboxyl to amine")
        self.play(left.animate.shift(RIGHT*.25),right.animate.shift(LEFT*.25),run_time=.7)
        self.at("covalent peptide bond")
        bond_label = label("peptide bond",-.95,-1.0,32,WHITE)
        self.play(Create(bond),FadeIn(bond_label),run_time=.6)
        tag = label("counted from free amino acids",0,3.25,28)
        self.at("Counted from free amino acids")
        self.play(FadeIn(tag),run_time=.4)
        water = chip("H2O",BLUE,30).move_to([-.95,2.05,0])
        self.at("each link removes")
        self.play(FadeIn(water,shift=UP*1.75),run_time=.9)
        dehyd = label("dehydration synthesis",0,-3.2,32,BLUE)
        self.at("dehydration synthesis")
        self.play(FadeIn(dehyd),run_time=.5)
        chain = sequence()
        old = VGroup(left,right,names,bond,water,bond_label)
        self.at("Repeating those solid bonds")
        self.play(FadeOut(old),FadeOut(dehyd),run_time=.25)
        bonds = VGroup(*[Line(a,b,color=WHITE,stroke_width=8)
                         for a,b in zip(chain.pts[:-1],chain.pts[1:])])
        self.add(chain.units[0],chain.units[1],bonds[0])
        drops = VGroup()
        for i in range(2,6):
            drop = chip("H2O",BLUE,22).move_to([chain.pts[i][0]-.7,1.45,0])
            drops.add(drop)
            self.play(FadeIn(chain.units[i],shift=LEFT*.25),Create(bonds[i-1]),
                      FadeIn(drop,shift=UP*.3),run_time=.4)
        self.remove(bonds)
        self.add(chain.backbone)
        self.at("linear polypeptide backbone")
        self.play(FadeOut(drops),FadeIn(label("n units → n − 1 peptide bonds",0,-3.2,30)),run_time=.5)
        self.at("with our group sticking out")
        self.play(FadeIn(chain.stems),FadeIn(chain.r),run_time=.6)
        self.finish()


class S04Levels12(SpokenScene):
    def construct(self):
        w = chamber(); chain = sequence()
        self.add(w,chain.all,schematic())
        header = label("Up to four levels",0,3.25,34)
        self.at("Protein structure")
        self.play(FadeIn(header),run_time=.5)
        self.at("Primary structure")
        self.play(Transform(header,label("1. Primary: sequence",0,3.25,34)),run_time=.5)
        note = label("covalent peptide bonds\ne.g. ribonuclease: 124 units",3.95,.3,25)
        # Move the chain left a little only in x; this drawing remains a
        # substantial ribbon with R projections, not a thin lone line.
        self.at("exact amino acid sequence")
        self.play(Indicate(chain.r,color=TEXT,scale_factor=1.06),run_time=.8)
        self.at("linked by peptide bonds")
        # Put facts below, outside the chain's span.
        note.move_to([0,-3.2,0])
        self.play(FadeIn(note),run_time=.5)
        sec,hb = secondary()
        self.at("Secondary structure")
        self.play(FadeOut(note),ReplacementTransform(chain.backbone,sec[0]),
                  ReplacementTransform(chain.r,sec[1]),FadeOut(chain.stems),
                  FadeOut(chain.units),FadeIn(sec[2]),
                  Transform(header,label("2. Secondary: local coils and sheets",0,3.25,32)),run_time=1.0)
        self.remove(chain.all)
        self.add(sec)
        self.at("alpha helices")
        alpha = label("alpha helix",-4.2,-2.05,28)
        self.play(FadeIn(alpha),run_time=.4)
        self.at("beta pleated sheets")
        beta = label("beta sheet",-.2,-1.7,28)
        self.play(FadeIn(beta),run_time=.4)
        # Show the connectors during the breath before naming them.
        self.play(Create(hb),run_time=.65)
        self.at("Backbone hydrogen bonds")
        self.play(Transform(header,label("2. Secondary: backbone H-bonds",0,3.25,32)),run_time=.5)
        self.at("Our groups mainly")
        self.play(FadeIn(label("R groups:\nmainly next level",4.3,.2,28)),
                  Indicate(sec[1],color=TEXT,scale_factor=1.08),run_time=.5)
        self.finish()


class S05Levels34(SpokenScene):
    def construct(self):
        sec,hb = secondary(); w = chamber()
        self.add(w,sec,hb,schematic())
        header = label("3. Tertiary: R-group fold",0,3.25,34)
        self.add(header)
        p = Protein()
        p.bridges.set_opacity(0)
        self.at("Tertiary structure")
        # An open chain previews the whole-chain collapse before the core
        # explanation, keeping the previous secondary motifs in place first.
        self.play(ReplacementTransform(sec[0],p.backbone),ReplacementTransform(sec[1],p.r),
                  FadeOut(hb),FadeOut(sec[2]),FadeIn(p.envelope),FadeIn(p.units),run_time=1.5)
        self.remove(sec,hb)
        self.add(p.all)
        self.at("set by R group interactions")
        self.play(Indicate(p.r,color=TEXT,scale_factor=1.06),run_time=.65)
        water_tag = label("water-soluble protein",0,-3.2,28)
        self.at("In a water soluble protein")
        self.play(FadeIn(water_tag),run_time=.45)
        # Nonpolar groups temporarily exposed; ordered water cages surround
        # them, then disperse into the surrounding chamber as the core packs.
        exposed = [np.array([-4.45,-.5,0]),np.array([-2.65,1.55,0]),
                   np.array([.1,-1.45,0]),np.array([.63,1.4,0])]
        cores = [p.r[i].get_center().copy() for i in range(4)]
        self.play(*[p.r[i].animate.move_to(exposed[i]) for i in range(4)],run_time=.5)
        cages = VGroup(*[VGroup(*[Dot(pos+np.array([.52*np.cos(t),.52*np.sin(t),0]),
                                       radius=.055,color=BLUE) for t in np.linspace(0,TAU,7)[:-1]])
                         for pos in exposed])
        self.play(FadeIn(cages),run_time=.4)
        self.at("water pushes nonpolar")
        self.play(*[p.r[i].animate.move_to(cores[i]) for i in range(4)],run_time=1.7)
        core_label = label("dry nonpolar core",4.25,.75,27,GOLD)
        self.play(FadeIn(core_label),run_time=.4)
        self.at("freeing ordered water")
        self.play(*[g.animate.shift((g.get_center()-p.center)*.2).set_opacity(0) for g in cages],run_time=1.1)
        self.remove(cages)
        self.at("Polar and ionic groups")
        outside = label("polar / ionic\nface water",4.25,-.65,27,TEAL)
        self.play(FadeIn(outside),Indicate(VGroup(*p.r[4:]),color=BLUE,scale_factor=1.10),run_time=.7)
        self.at("covalent disulfide bridges")
        # Clear three of the cartoon staples: focus on ONE cross-loop link.
        p.bridges.set_opacity(0)
        self.play(p.bridges[0].animate.set_opacity(1),run_time=.55)
        bridge_label = label("disulfide bridge",4.25,-.65,27,ORANGE)
        self.play(ReplacementTransform(outside,bridge_label),run_time=.4)
        outside = bridge_label
        self.at("Two or more chains docking")
        example = multi_example()
        example[1].shift(RIGHT*.35)
        self.play(FadeOut(core_label),FadeOut(outside),FadeIn(example),
                  FadeOut(water_tag),run_time=.5)
        self.play(example[1].animate.shift(LEFT*.35),run_time=.65)
        q = label("4. Quaternary\nmultiple chains",4.25,2.1,27)
        self.play(FadeIn(q),run_time=.4)
        small = label("not every protein\ne.g. haemoglobin: 4 subunits",3.95,-1.72,22)
        self.at("quaternary structure")
        self.play(FadeIn(small),run_time=.4)
        self.at("That is the core idea")
        self.at("Sequence builds shape")
        self.play(FadeIn(label("sequence → shape → function",0,-3.2,34)),run_time=.5)
        self.finish()


def tube(x, folded=False, bridges=False):
    glass = RoundedRectangle(width=1.05,height=2.65,corner_radius=.25,
                             color=BLUE,stroke_width=2.5,fill_color=BLUE,fill_opacity=.04).move_to([x,-.1,0])
    rim = Line([x-.58,1.26,0],[x+.58,1.26,0],color=TEXT,stroke_width=3)
    p = Protein(center=(0,0),state="folded" if folded else "unfolded")
    # Drawing only: no scaled text in these tube cartoons.
    drawing = VGroup(p.envelope,p.backbone,p.units,p.r,p.stems)
    drawing.set_width(.78).stretch_to_fit_height(1.8).move_to([x,-.15,0])
    p.backbone.set_stroke(width=2.5)
    p.units.set_stroke(width=1)
    p.r.set_stroke(width=1)
    if not folded:
        p.backbone.set_color(RED); p.units.set_color(WHITE)
    staples = VGroup(*[Line([x-.21,y,0],[x+.21,y,0],color=ORANGE,stroke_width=3)
                       for y in (-.65,-.30,.05,.4)])
    if not bridges:
        staples.set_opacity(0)
    return VGroup(glass,rim,drawing,staples)


def tube_world(refolded=False):
    xs = (-5.55,-4.25,-2.95)
    tubes = VGroup(tube(xs[0],True,True),tube(xs[1]),tube(xs[2],refolded,refolded))
    tags = VGroup(*[label(s,x,1.65,22,c) for s,x,c in zip(
        ("active","unfolded","in air"),xs,(GREEN,RED,TEXT))])
    footer = label("peptide bonds intact",-4.25,-1.85,22,WHITE)
    return tubes,tags,footer


class S06AnfinsenTubes(SpokenScene):
    def construct(self):
        w = chamber(); p = Protein()
        self.add(w,p.all,schematic())
        header = label("Anfinsen and colleagues · 1961",0,3.25,34)
        tubes,tags,foot = tube_world()
        self.at("In 1961")
        self.play(FadeIn(header),run_time=.5)
        self.at("Christian Anfinsen and colleagues")
        # Keep a large view of the contents beside the small experimental
        # tubes, until the data plot takes that place in the next scene.
        enlarged = Protein(center=(1.75,.05))
        self.play(FadeOut(w),ReplacementTransform(p.all,enlarged.all),
                  FadeIn(tubes[0]),FadeIn(tags[0]),run_time=1.0)
        note = label("ribonuclease · 124 amino acids · 4 disulfide bridges",0,-2.8,27)
        self.play(FadeIn(note),run_time=.5)
        self.at("They unfolded ribonuclease")
        open_chain = Protein(center=(1.75,.05),state="unfolded")
        open_chain.all.scale(.85,about_point=open_chain.center)
        open_chain.units.set_color(RED)
        self.play(TransformFromCopy(tubes[0],tubes[1]),FadeIn(tags[1]),
                  ReplacementTransform(enlarged.all,open_chain.all),run_time=.8)
        self.at("with urea and a reducing agent")
        chemical = label("8 M urea + mercaptoethanol",1.6,2.25,28,RED)
        self.play(FadeIn(chemical),run_time=.6)
        self.at("breaking its four disulfide bridges")
        # Four separated thiol-end tags make the loss of staples explicit.
        ends = VGroup(*[label("−SH",x,y,22,ORANGE) for x,y in
                        [(-.75,-1.3),(.65,1.45),(2.45,-1.3),(4.25,1.45)]])
        self.play(FadeIn(ends),run_time=.65)
        self.at("Activity dropped to zero")
        zero = label("unfolded: 0% activity",0,-2.8,32,RED)
        self.play(ReplacementTransform(note,zero),run_time=.6)
        self.at("yet the peptide bond stayed intact")
        self.play(FadeIn(foot),Indicate(open_chain.backbone,color=WHITE,scale_factor=1.025),run_time=.7)
        self.at("Then they removed both chemicals")
        conditions = label("air · pH 8.2 · 23–24 °C\nno cell, no other protein",1.4,-2.75,27)
        self.play(TransformFromCopy(tubes[1],tubes[2]),FadeIn(tags[2]),
                  FadeOut(chemical),FadeOut(ends),ReplacementTransform(zero,conditions),run_time=.8)
        self.at("left the chain alone in air")
        self.play(Indicate(conditions,color=TEXT,scale_factor=1.04),run_time=.55)
        self.finish()


class Plot:
    """Reference affine axes helper; points are actual supplied measurements."""
    def __init__(self,box,xr,yr,xticks=(),yticks=()):
        self.x0,self.x1,self.y0,self.y1 = box
        self.xr,self.yr = xr,yr
        self.parts = VGroup(Line(self.pt(xr[0],yr[0]),self.pt(xr[1],yr[0]),color=GREY,stroke_width=2),
                            Line(self.pt(xr[0],yr[0]),self.pt(xr[0],yr[1]),color=GREY,stroke_width=2))
        for v,s in xticks:
            p = self.pt(v,yr[0])
            self.parts.add(Line(p,p+DOWN*.1,color=GREY),T(s,22).next_to(p,DOWN,buff=.16))
        for v,s in yticks:
            p = self.pt(xr[0],v)
            self.parts.add(Line(p,p+LEFT*.1,color=GREY),T(s,22).next_to(p,LEFT,buff=.16))

    def pt(self,x,y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0),0.])


SH_DATA = np.array([(0,0),(100,40),(230,60),(580,80)])
ACT_DATA = np.array([(0,0),(92,6),(112,4),(231,33),(409,55),(577,73)])


def measured_curve(plot,data,color):
    # Piecewise-linear interpolation, intentionally no fitted/smoothed claim.
    times = np.linspace(data[0,0],data[-1,0],250)
    vals = np.interp(times,data[:,0],data[:,1])
    line = VMobject(color=color,stroke_width=5).set_points_as_corners(
        [plot.pt(x,y) for x,y in zip(times,vals)])
    dots = VGroup(*[Dot(plot.pt(x,y),radius=.045,color=color) for x,y in data])
    return VGroup(line,dots)


def chart_world():
    p = Plot((-1.45,4.75,-1.65,2.05),(0,600),(0,100),
             xticks=[(0,"0"),(200,"200"),(400,"400"),(600,"600")],
             yticks=[(0,"0"),(50,"50"),(100,"100")])
    labels = VGroup(label("% of maximal change",1.9,2.52,26),
                    label("time (min)",1.65,-2.45,26))
    # Final value has no assigned elapsed time: disconnected endpoints and
    # an explicitly broken axis, never extrapolation to an invented time.
    endaxis = Line([5.45,-1.65,0],[6.1,-1.65,0],color=GREY,stroke_width=2)
    breaks = label("//",5.16,-1.65,24)
    finaltxt = label("final\nvalue",5.8,-2.2,22)
    # Review fix: larger final-value markers with the activity value named.
    ends = VGroup(Dot([5.8,p.pt(0,100)[1],0],radius=.10,color=ORANGE),
                  Dot([5.8,p.pt(0,96)[1],0],radius=.10,color=GREEN),
                  label("~96%",5.8,p.pt(0,96)[1]-.45,24,GREEN))
    legend = VGroup(label("free −SH lost",.15,3.2,27,ORANGE),
                    label("activity vs RNA",3.85,3.2,27,GREEN))
    source = label("computed (approximate, read from Fig. 1)\nAnfinsen et al., 1961",1.9,-3.28,22)
    return p,VGroup(p.parts,labels,endaxis,breaks,finaltxt,legend,source),ends


class S07AnfinsenCurve(SpokenScene):
    def construct(self):
        tubes,tags,foot = tube_world()
        p,chart,ends = chart_world()
        sh = measured_curve(p,SH_DATA,ORANGE)
        activity = measured_curve(p,ACT_DATA,GREEN)
        open_chain = Protein(center=(1.75,.05),state="unfolded")
        open_chain.all.scale(.85,about_point=open_chain.center)
        open_chain.units.set_color(RED)
        conditions = label("air · pH 8.2 · 23–24 °C\nno cell, no other protein",1.4,-2.75,27)
        heading = label("Anfinsen and colleagues · 1961",0,3.25,34)
        self.add(tubes,tags,foot,open_chain.all,conditions,heading,schematic())
        self.at("Disulfide bonds began forming")
        self.play(FadeOut(open_chain.all),FadeOut(conditions),FadeOut(heading),
                  FadeOut(self.mobjects[-1]),run_time=.3)
        self.play(FadeIn(chart),run_time=.3)
        self.play(Create(sh[0]),FadeIn(sh[1]),run_time=1.7)
        self.at("yet activity lagged near zero")
        early = measured_curve(p,ACT_DATA[:3],GREEN)
        self.play(Create(early[0]),FadeIn(early[1]),run_time=1.2)
        bracket = VGroup(Line(p.pt(0,15),p.pt(112,15),color=GREEN,stroke_width=3),
                         label("lag: ~100 min",3.0,0,25,GREEN))
        self.play(FadeIn(bracket),run_time=.4)
        hypothesis = label("Authors suggested:\nwrong bridges → working pairs",-4.25,-2.9,22,ORANGE)
        self.at("The authors suggested")
        self.play(FadeIn(hypothesis),run_time=.5)
        self.at("wrong bridges formed first")
        # The interpretation stays labelled as the authors' suggestion.
        wrong = VGroup(Line([-3.18,-.45,0],[-2.72,.25,0],color=ORANGE,stroke_width=3),
                       Line([-3.18,.25,0],[-2.72,-.45,0],color=ORANGE,stroke_width=3))
        self.play(FadeIn(wrong),run_time=.5)
        self.at("then rearranged into working pairs")
        self.play(Transform(wrong,VGroup(Line([-3.18,-.4,0],[-2.72,-.4,0],color=ORANGE,stroke_width=3),
                                         Line([-3.18,.2,0],[-2.72,.2,0],color=ORANGE,stroke_width=3))),run_time=.65)
        self.at("Against RNA")
        self.play(FadeOut(bracket),FadeOut(early),Create(activity[0]),FadeIn(activity[1]),run_time=1.2)
        self.at("activity climbed back")
        restored = tube(-2.95,True,True)
        self.play(Transform(tubes[2],restored),FadeOut(wrong),FadeIn(ends),run_time=1.6)
        self.at("with no cell present")
        self.play(Transform(foot,label("no cell, no other protein",-4.25,-1.85,22)),run_time=.4)
        self.at("Inside cells")
        self.play(FadeOut(hypothesis),run_time=.3)
        caveat = label("In cells: some proteins\nget folding help",-4.25,-2.85,24)
        self.at("some proteins get folding help")
        self.play(FadeIn(caveat),run_time=.5)
        self.at("though sequence still usually")
        self.play(Indicate(tubes[2][2],color=GREEN,scale_factor=1.08),run_time=.5)
        self.finish()


class S08Question(SpokenScene):
    def construct(self):
        tubes,tags,foot = tube_world(True)
        p0,chart,ends = chart_world()
        self.add(tubes,tags,foot,chart,measured_curve(p0,SH_DATA,ORANGE),
                 measured_curve(p0,ACT_DATA,GREEN),ends)
        old = Group(*self.mobjects)
        w = chamber(); p = Protein()
        header = label("Water-soluble protein",-1.3,3.3,34)
        self.at("Now test")
        self.play(FadeOut(old),FadeIn(w),FadeIn(p.all),FadeIn(header),FadeIn(schematic()),run_time=1.1)
        core = label("oily core",4.25,.7,30,GOLD)
        self.at("Take a folded")
        self.play(FadeIn(core),run_time=.5)
        self.at("nonpolar R groups packed inside")
        self.play(Indicate(VGroup(*p.r[:4]),color=GOLD,scale_factor=1.15),run_time=.8)
        self.at("Swapping one surface polar group")
        replacement = tile(TEAL,.47).move_to(p.r[4]).shift(UP*.8)
        self.play(p.r[4].animate.shift(DOWN*.8).set_opacity(0),
                  replacement.animate.move_to(p.r[4].get_center()),run_time=.75)
        self.remove(p.r[4]); p.r[4].become(tile(TEAL,.47).move_to(replacement)); self.add(p.r[4]); self.remove(replacement)
        holds = label("fold likely holds",4.2,-.2,28,GREEN)
        self.at("usually keeps the surface rule")
        self.play(FadeIn(holds),run_time=.5)
        self.at("Instead")
        self.play(FadeOut(holds),run_time=.35)
        self.at("move a charged ionic R group")
        new = tile(PURPLE,.47).move_to(p.r[1])
        self.play(Transform(p.r[1],new),p.plus.animate.set_opacity(1),run_time=.75)
        side = label("ionic +",4.25,-.15,30,PURPLE)
        self.play(FadeIn(side),run_time=.35)
        self.at("Is the fold likely to hold")
        question = label("Predict: charged R group in the oily core.\nIs the fold likely to hold?",0,-3.18,34)
        self.play(FadeIn(question),run_time=.6)
        self.finish()


class S09Predict(Scene):
    """Exact previous frame, held still for the explicitly requested 5 seconds."""
    def construct(self):
        self.camera.background_color = BG
        w,p,top,q,side = predict_frame()
        self.add(w,p.all,top,q,side,schematic())
        self.wait(5)


class S10Reveal(SpokenScene):
    def construct(self):
        w,p,top,q,side = predict_frame()
        self.add(w,p.all,top,q,side,schematic())
        self.at("Likely not")
        answer = label("Fold likely disrupted",0,-3.18,36,RED)
        self.play(ReplacementTransform(q,answer),run_time=.6)
        q = answer
        self.at("Buried in the oily core")
        pulse = Circle(radius=.50,color=RED,stroke_width=5).move_to(p.r[1])
        self.play(Create(pulse),run_time=.5)
        self.at("a charged R group has no water")
        self.play(pulse.animate.scale(2.4).set_opacity(.15),run_time=1.1)
        self.at("it breaks up the packing")
        self.play(*[p.r[i].animate.shift(d) for i,d in [(0,LEFT*.6),(2,RIGHT*.65),(3,UP*.5)]],
                  FadeOut(pulse),FadeOut(side[1]),run_time=.65)
        self.play(FadeIn(label("packing breaks up",4.25,-.25,25,RED)),run_time=.25)
        self.at("Disrupting that core can twist")
        # Distort the existing single chain; there is no implied new protein.
        self.play(p.envelope.animate.stretch(1.12,0).stretch(.85,1).rotate(-.12).set_color(RED),
                  p.backbone.animate.rotate(-.12).set_color(RED),
                  p.units.animate.rotate(-.12).set_color(RED),
                  p.bridges.animate.rotate(-.12,about_point=p.backbone.get_center()).set_color(RED),run_time=1.25)
        self.at("cost the protein its job")
        self.play(ReplacementTransform(q,label("Disrupted shape can cost the job",0,-3.18,34,RED)),run_time=.6)
        self.finish()


class S11Idea(SpokenScene):
    def construct(self):
        w,p,top,q,side = predict_frame()
        for i,d in [(0,LEFT*.6),(2,RIGHT*.65),(3,UP*.5)]:
            p.r[i].shift(d)
        p.envelope.stretch(1.12,0).stretch(.85,1).rotate(-.12).set_color(RED)
        p.backbone.rotate(-.12).set_color(RED)
        p.units.rotate(-.12).set_color(RED)
        p.bridges.rotate(-.12,about_point=p.backbone.get_center()).set_color(RED)
        q = label("Disrupted shape can cost the job",0,-3.18,34,RED)
        side[1].become(label("packing breaks up",4.25,-.25,25,RED))
        self.add(w,p.all,top,q,side,schematic())
        title = label("Ribonuclease: one chain",-1.45,3.25,34)
        self.at("So unfolded ribonuclease")
        self.play(Transform(p.r[1],tile(GOLD,.47).move_to(p.r[1])),
                  p.plus.animate.set_opacity(0),ReplacementTransform(top,title),
                  FadeOut(q),FadeOut(side),run_time=.4)
        chain = sequence()
        self.play(ReplacementTransform(p.all,chain.all),run_time=.5)
        sec,hb = secondary()
        self.at("really did come back")
        self.play(ReplacementTransform(chain.backbone,sec[0]),ReplacementTransform(chain.r,sec[1]),
                  FadeOut(chain.units),FadeOut(chain.stems),FadeIn(hb),FadeIn(sec[2]),run_time=.65)
        self.remove(chain.all)
        self.add(sec,hb)
        folded = Protein()
        self.at("guided by its own amino acid order")
        self.play(ReplacementTransform(sec[0],folded.backbone),ReplacementTransform(sec[1],folded.r),
                  FadeOut(hb),FadeOut(sec[2]),FadeIn(folded.envelope),FadeIn(folded.units),
                  FadeIn(folded.bridges),run_time=.9)
        self.remove(sec,hb)
        self.add(folded.all)
        ex = multi_example()
        self.play(FadeIn(ex),FadeIn(label("Quaternary example",4.25,2.2,25)),
                  FadeIn(label("e.g. haemoglobin",4.25,-1.7,25)),run_time=.6)
        line = label("sequence → 3D shape → job",0,-3.0,34)
        qualifier = label("in a given environment",0,-3.52,24)
        self.at("In a given environment")
        self.play(FadeIn(qualifier),run_time=.4)
        self.at("sequence sets shape")
        self.play(FadeIn(line),run_time=.5)
        self.finish()


class S12End(EndCard):
    LINE = "Sequence sets shape, and shape sets the job."
