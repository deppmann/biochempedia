"""Chapter 2: one shared code, one backward step.

All biological shapes are labelled schematics, never molecular structures.
The only quantitative graphic has widths computed directly from 60/64 and 4/64.
Shared label/stamp conventions follow the earlier chi-square film's helpers.
"""
from itertools import product
from bp_style import *

ORANGE = "#F29E4C"
PURPLE = "#B58CE8"
LESSON = "Translation, the Genetic Code and Retroviruses"


def label(s, x, y, size=28, color=TEXT):
    return T(s, size=size, color=color, line_spacing=0.8).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width+.38, height=t.height+.28,
                         corner_radius=.12, stroke_color=color,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


def arrow(a, b, color=GREEN):
    return Arrow(np.array([*a, 0]), np.array([*b, 0]), buff=.04,
                 color=color, stroke_width=4, max_tip_length_to_length_ratio=.18)


def ribbon(x, y, w=3, color=TEAL):
    # Angular information ribbon, explicitly schematic, not a molecule.
    pts = [[x-w/2+w*i/12, y+(.09 if i % 2 else -.09), 0] for i in range(13)]
    return VMobject(color=color, stroke_width=7).set_points_as_corners(pts)


def protein(x, y, n=6, vertical=False):
    return VGroup(*[Dot([x+(0 if vertical else i*.24),
                         y-(i*.24 if vertical else 0), 0], radius=.12,
                        color=ORANGE) for i in range(n)])


def ribosome(x, y, drift=False):
    g = VGroup(Ellipse(width=.72, height=.46, color=WHITE, fill_color=WHITE,
                       fill_opacity=.14).move_to([x,y+.13,0]),
               Ellipse(width=.62, height=.24, color=WHITE, fill_color=WHITE,
                       fill_opacity=.10).move_to([x,y-.14,0]))
    if drift:
        origin = g.get_center().copy()
        phase = x*1.6+y
        g._clock = 0
        def drift_update(m, dt):
            m._clock += dt
            m.move_to(origin+np.array([.035*np.sin(m._clock*.65+phase), .045*np.sin(m._clock*.55+phase),0]))
        g.add_updater(drift_update)
    return g


def codex(x=4.65, y=1.75, small=True, variants=False):
    side = 1.15 if small else 3.25
    frame = RoundedRectangle(width=side+.22, height=side+.22, corner_radius=.08,
                             stroke_color=GOLD, stroke_width=3,
                             fill_color=BG,fill_opacity=1).move_to([x,y,0])
    squares = VGroup()
    codons = [''.join(c) for c in product('UCAG', repeat=3)]
    changed = {'UGA','AGA','AGG','AUA'}
    for i,c in enumerate(codons):
        color = RED if variants and c in changed else GOLD
        sq=Rectangle(width=side/8*.82, height=side/8*.82, stroke_width=0,
                     fill_color=color, fill_opacity=.85 if color==RED else .45)
        sq.move_to([x-side/2+side/8*(i%8+.5), y+side/2-side/8*(i//8+.5),0])
        squares.add(sq)
    return VGroup(frame, squares)


def flow(x=4.5, y=3.12, wide=False, reverse=False):
    xs = [-4.6,0,4.6] if wide else [x-1.55,x,x+1.55]
    size=36 if wide else 22
    nodes=VGroup(*[label(s,xx,y,size,c) for s,xx,c in zip(['DNA','mRNA','protein'],xs,[BLUE,TEAL,ORANGE])])
    links=VGroup(*[arrow((nodes[i].get_right()[0]+.04,y),(nodes[i+1].get_left()[0]-.04,y)) for i in range(2)])
    g=VGroup(nodes,links)
    if reverse:
        yy=y-(.75 if wide else .7)
        g.add(arrow((xs[1],yy),(xs[0],yy),PURPLE))
    return g


def sidebar():
    return VGroup(flow(), codex(), label('codon chart',4.65,.88,22))


def outline(x=-2.05,y=-.05,w=8.0,h=5.15):
    return RoundedRectangle(width=w,height=h,corner_radius=h*.38,
                            color=WHITE,stroke_width=3,fill_color=WHITE,
                            fill_opacity=.025).move_to([x,y,0])


def stage_tag():
    return label('schematic',-5.55,3.4,22)


def cell_base(euk=False):
    g=VGroup(outline(),stage_tag())
    if euk:
        g.add(Circle(radius=1.12,color=WHITE,stroke_width=3).move_to([-3.8,.5,0]))
        # An opening in the envelope, at the mRNA exit path.
        g.add(Rectangle(width=.18,height=.45,stroke_width=0,fill_color=BG,
                        fill_opacity=1).move_to([-2.75,.1,0]))
    return g


def er(x=-.6,y=-.9):
    sacs=VGroup(*[RoundedRectangle(width=1.7,height=ht,corner_radius=.1,color=WHITE,stroke_width=4,fill_color=WHITE,fill_opacity=.06)
                  .move_to([x+.05,y+h,0]) for h,ht in ((-.12,.2),(.33,.48))])
    return VGroup(sacs,*[ribosome(x+dx,y+.95).rotate(PI,about_point=[x+dx,y+.95,0]) for dx in (-.4,.38)])


def species():
    # Four abstract silhouettes: bacterium, plant, fungus, person.
    xs=[-5.05,-2.95,-.85,1.25]
    bact=RoundedRectangle(width=1.42,height=.82,corner_radius=.39,color=WHITE)
    plant=VGroup(Line([0,-.65,0],[0,.65,0],color=WHITE),
                 Ellipse(width=.68,height=.31,color=WHITE).rotate(.5).shift(LEFT*.25+UP*.2),
                 Ellipse(width=.68,height=.31,color=WHITE).rotate(-.5).shift(RIGHT*.25+UP*.5))
    fungus=VGroup(Arc(radius=.65,start_angle=0,angle=PI,color=WHITE),
                  Line([-.65,0,0],[.65,0,0],color=WHITE),Rectangle(width=.26,height=.64,color=WHITE).shift(DOWN*.32))
    human=VGroup(Circle(radius=.22,color=WHITE).shift(UP*.64),
                 Line([0,.35,0],[0,-.3,0],color=WHITE),
                 Line([-.4,.06,0],[.4,.06,0],color=WHITE),
                 Line([0,-.3,0],[-.32,-.82,0],color=WHITE),Line([0,-.3,0],[.32,-.82,0],color=WHITE))
    icons=VGroup(*[g.move_to([x,1.4,0]) for g,x in zip([bact,plant,fungus,human],xs)])
    names=VGroup(*[label(s,x,.28,24) for s,x in zip(['bacterium','plant','fungus','person'],xs)])
    return VGroup(icons,names,stage_tag())


def lineages():
    return VGroup(*[Line([x,-.12,0],[-1.9,-1.65,0],color=WHITE,stroke_width=3) for x in [-5.05,-2.95,-.85,1.25]])


def comparison():
    cells=VGroup(outline(-4.18,-.05,3.65,4.5),outline(.08,-.05,3.65,4.5))
    names=VGroup(label('prokaryote',-4.18,2.65,28),label('eukaryote',.08,2.65,28))
    dna=VGroup(Circle(radius=.5,color=BLUE,stroke_width=6).move_to([-4.18,.7,0]),
               Circle(radius=.72,color=WHITE).move_to([-.5,.85,0]),
               Line([-.92,.85,0],[-.08,.85,0],color=BLUE,stroke_width=7),
               label('DNA',-4.18,.7,22,BLUE))
    free1=VGroup(ribosome(-5,-.25,True),ribosome(-3.55,-1.05,True))
    free2=VGroup(ribosome(-.9,-1.35,True))
    rough=er(.75,-1.05)
    notes=VGroup(label('no nucleus',-4.18,-2.67,24),label('nucleus',.08,-2.67,24))
    return cells,names,dna,free1,free2,rough,notes


def coupled():
    base=cell_base()
    dna=Line([-5.5,1.25,0],[1.7,1.25,0],color=BLUE,stroke_width=7)
    pol=Circle(radius=.38,color=WHITE,fill_color=BG,fill_opacity=1).move_to([.7,1.25,0])
    rna=ribbon(-2,.1,5.4)
    conn=Line([.7,1.1,0],[.7,-.02,0],color=TEAL,stroke_width=6)
    ribs=VGroup(*[ribosome(x,.1).rotate(PI,about_point=[x,.1,0]) for x in [-4.2,-2.85,-1.5,-.15]])
    chains=VGroup(*[protein(x,-.3,n,True) for x,n in zip([-4.2,-2.85,-1.5,-.15],[2,4,5,6])])
    labels=VGroup(label('DNA',-4.8,1.85,26,BLUE),label('RNA polymerase',-.35,1.93,26),
                  label("5'",-5.15,.1,28,TEAL),label("3'",1.42,.62,28,TEAL))
    return base,dna,pol,VGroup(rna,conn),ribs,chains,labels


def euk_world():
    base=cell_base(True)
    dna=Line([-4.45,.65,0],[-3.15,.65,0],color=BLUE,stroke_width=7)
    rna=ribbon(-3.8,.1,1.2)
    rough=er(-.45,-.9)
    free=ribosome(-1.35,1.15,True)
    return base,dna,rna,rough,free


def host_world(integrated=False):
    base=cell_base(True)
    chrom=VGroup(Line([-4.6,.65,0],[-3.95,.65,0],color=BLUE,stroke_width=9),
                 Line([-3.95,.65,0],[-3.55,.65,0],color=PURPLE if integrated else BLUE,stroke_width=9),
                 Line([-3.55,.65,0],[-3,.65,0],color=BLUE,stroke_width=9))
    return VGroup(base,chrom)


def virus(x,y):
    return VGroup(RoundedRectangle(width=.9,height=1.1,corner_radius=.35,color=PURPLE,
                                   fill_color=PURPLE,fill_opacity=.12).move_to([x,y,0]),ribbon(x,y,.53,PURPLE))


def retro_steps(host=False):
    items=['viral RNA','reverse\ntranscriptase','viral DNA','host genome']
    if host: items=['host transcription','host translation','new virus']
    ys=[.25,-.85,-1.95,-3.05] if not host else [.1,-1.3,-2.7]
    g=VGroup()
    for i,(s,y) in enumerate(zip(items,ys)):
        g.add(label(s,4.6,y,24,PURPLE if (not host and i<3) or (host and i==2) else TEXT))
        if i: g.add(arrow((4.6,ys[i-1]-.37),(4.6,y+.37),GREEN if host else PURPLE))
    return g


def prediction():
    top_title=label('incoming viral RNA',-3.35,2.15,28,PURPLE)
    rna=ribbon(-5.05,.95,1.45,PURPLE)
    enzyme=stamp('reverse\ntranscriptase',-2.0,.95,PURPLE,26)
    cross=VGroup(Line([-3.84,.76,0],[-3.46,1.14,0],color=RED,stroke_width=5),
                 Line([-3.84,1.14,0],[-3.46,.76,0],color=RED,stroke_width=5))
    top=VGroup(top_title,rna,arrow((-4.05,.95),(-3.05,.95),PURPLE),enzyme,cross,
               label('blocked',-2,-.02,26,RED),label('?',.85,.95,44))
    nuc=Circle(radius=.72,color=WHITE).move_to([-4.9,-1.4,0])
    genome=VGroup(Line([-5.45,-1.4,0],[-4.35,-1.4,0],color=BLUE,stroke_width=8),
                  Line([-5.05,-1.4,0],[-4.72,-1.4,0],color=PURPLE,stroke_width=9))
    bottom=VGroup(nuc,genome,label('already integrated',-2.3,-.85,28),
                  arrow((-3.95,-1.4),(-.3,-1.4),GREY),label('?',.85,-1.4,44))  # GREEN only on the reveal
    q=label('Predict: block reverse transcriptase.\nWhat stops?',-.4,-3.0,36)
    return VGroup(top,bottom,q,stage_tag())


class S00Title(TitleCard):
    TITLE = 'One shared code, one backward step'
    LESSON = LESSON
    def construct(self):
        base=cell_base(); ribs=VGroup(ribosome(-4.7,-1.9,True),ribosome(.5,-1.9,True))
        self.add(base,ribs,sidebar())
        title=label('One shared code,\none backward step',-2,1.1,42)
        lesson=label('Translation, the Genetic Code\nand Retroviruses',-2,-1.1,24)
        self.play(FadeIn(title),FadeIn(lesson),run_time=.4)
        self.wait(.8)
        self.play(FadeOut(title),FadeOut(lesson),run_time=.4)
        self.wait(.4)


class S01Question(SpokenScene):
    def construct(self):
        self.add(cell_base(),sidebar(),label('E. coli',-2.1,2.13,28))
        genes=VGroup(stamp('gene',-5.4,1.1,BLUE,24),stamp('gene',-5.4,-.2,BLUE,24))
        self.at('Researchers placed')
        self.play(FadeIn(genes),run_time=.4)
        self.at('chemically made')
        tag=label('human insulin genes\n(chemically made)',-2.0,1.2,28)
        self.play(genes.animate.shift(RIGHT*.8),FadeIn(tag),run_time=.6)
        self.at('into bacteria')
        self.play(FadeOut(tag),run_time=.25)
        rnas=VGroup(ribbon(-2.9,.65,2.9),ribbon(-2.9,-.8,2.9))
        ribs=VGroup(ribosome(-2,.65).rotate(PI,about_point=[-2,.65,0]),ribosome(-2,-.8).rotate(PI,about_point=[-2,-.8,0]))   # large side down: the chain leaves from it
        self.play(Create(rnas),FadeIn(ribs),run_time=.7)
        self.at('and bacterial ribosomes')
        blocks=VGroup(stamp('bacterial\nprotein',-.1,.65,WHITE,22),stamp('bacterial\nprotein',-.1,-.8,WHITE,22))
        chains=VGroup(protein(-1.6,.65,4),protein(-1.6,-.8,4))
        self.play(FadeIn(blocks),FadeIn(chains),run_time=.6)
        self.at('built both human chains')
        self.play(blocks.animate.shift(RIGHT*.5),chains.animate.shift(DOWN*.4),run_time=.55)
        self.play(FadeOut(blocks),FadeIn(label('both insulin chains',-2,-2,28,ORANGE)),
                  FadeIn(label('attached to bacterial protein,\nthen cut free',-2,-3.05,24)),run_time=.45)
        self.at('Why can a bacterium')
        q=label('Why can a\nbacterium read\na human gene?',4.5,-1.1,36)
        self.play(FadeIn(q),run_time=.4)
        self.finish()


class S02Universal(SpokenScene):
    def construct(self):
        old=cell_base(); self.add(old,sidebar())
        life=species()
        self.at('The answer')
        self.play(FadeOut(old),FadeIn(life),run_time=.75)
        stamps=VGroup(*[codex(x,-1.05) for x in [-5.05,-2.95,-.85,1.25]])
        self.at('dictionary itself')
        self.play(FadeIn(stamps[0]),run_time=.4)
        self.at('Almost all bacteria')
        self.play(LaggedStart(*[TransformFromCopy(stamps[0],c) for c in stamps[1:]],lag_ratio=.2),run_time=1.4)
        self.at('same codon chart')
        self.play(FadeIn(label('61 amino-acid codons · 3 stops',-1.9,-2.3,28)),run_time=.4)
        self.at('do not rewrite')
        tag=label('reads codons directly;\nno rewriting',-2,-3.0,28)
        self.play(FadeIn(tag),run_time=.4)
        self.at('They simply translate')
        self.play(Indicate(stamps[0],color=GOLD,scale_factor=1.08),run_time=.7)
        self.finish()


class S03Ancestry(SpokenScene):
    def construct(self):
        life=species(); stamps=VGroup(*[codex(x,-1.05) for x in [-5.05,-2.95,-.85,1.25]])
        self.add(life,stamps,sidebar())
        root=codex(-1.9,-2.05)
        self.at('One shared code')
        self.play(ReplacementTransform(stamps,root),run_time=.7)
        branches=lineages()
        self.at('across all domains')
        self.play(Create(branches),run_time=.85)
        self.at('supports common ancestry')
        self.play(FadeIn(label('nearly universal code → common ancestry',-1.9,-3.13,28)),run_time=.5)
        self.at('An early common ancestor')
        self.play(Indicate(root,color=GOLD,scale_factor=1.1),run_time=.65)
        self.at('passed it down')
        self.play(*[ShowPassingFlash(l.copy().reverse_points().set_color(GOLD),time_width=.6) for l in branches],run_time=1.0)
        self.finish()


class S04Mitochondria(SpokenScene):
    def construct(self):
        life=species(); root=codex(-1.9,-2.05); branches=lineages()
        self.add(life,root,branches,sidebar())
        mito=outline(-2,.35,7.7,4.1)
        self.at('Notice the word nearly')
        self.play(FadeOut(root),FadeOut(branches),FadeOut(life[0]),FadeOut(life[1]),FadeIn(mito),run_time=.6)
        chart=codex(-3.75,.35,False).scale(.85)
        self.play(FadeIn(chart),FadeIn(label('vertebrate mitochondrion',-2,2.78,28)),run_time=.5)
        self.at('about two dozen small variants')
        self.play(FadeIn(label('about two dozen\nsmall variants',4.55,-1.2,26)),run_time=.4)
        self.at('each differing')
        new=codex(-3.75,.35,False,True).scale(.85)
        self.play(Transform(chart,new),run_time=.6)
        tags=VGroup(label('UGA → Trp',-.45,1.3,30,RED),label('AGA, AGG → stop',-.45,.35,28,RED),label('AUA → Met',-.45,-.6,30,RED))
        self.play(LaggedStart(*[FadeIn(t) for t in tags],lag_ratio=.3),run_time=1.0)
        self.at('Vertebrate mitochondria')
        self.play(Indicate(chart[1],color=RED,scale_factor=1.025),run_time=.6)
        self.at('yet almost the whole chart')
        # Exact proportional widths; the minority tip is never exaggerated.
        width=7.7; same=width*60/64; changed=width*4/64; left=-5.85
        bars=VGroup(Rectangle(width=same,height=.48,stroke_width=0,fill_color=GOLD,fill_opacity=1).move_to([left+same/2,-2.4,0]),
                    Rectangle(width=changed,height=.48,stroke_width=0,fill_color=RED,fill_opacity=1).move_to([left+same+changed/2,-2.4,0]))
        self.play(GrowFromEdge(bars,LEFT),run_time=.7)
        self.play(FadeIn(label('computed: 60 of 64 codons identical',-2,-3.17,26)),
                  FadeIn(label('60 identical',-3.3,-1.97,24,GOLD)),FadeIn(label('4 changed',1,-1.97,24,RED)),run_time=.4)
        self.finish()


class S05RibosomeSites(SpokenScene):
    def construct(self):
        old=outline(-2,.35,7.7,4.1); self.add(old,sidebar(),stage_tag())
        cells,names,dna,free1,free2,rough,notes=comparison()
        self.at('Every cell translates')
        self.play(ReplacementTransform(old,cells),FadeIn(names),FadeIn(dna),FadeIn(free1),run_time=.7)
        self.at('yet compartments')
        self.play(FadeIn(notes),run_time=.4)
        self.at('Prokaryotes lack a nucleus')
        self.play(Indicate(cells[0],color=WHITE,scale_factor=1.02),run_time=.7)
        self.at('ribosomes float free')
        self.play(free1.animate.shift(UP*.18),run_time=1.0)
        self.at('Eukaryotes also have free')
        self.play(FadeIn(free2),run_time=.5)
        self.at('Others sit on the rough ER')
        self.play(FadeIn(rough),run_time=.6)
        self.at('routing proteins')
        chain=protein(.45,-.72,4)   # inside the sac
        self.play(FadeIn(chain),run_time=.5)
        self.play(chain.animate.shift(RIGHT*.3),FadeIn(label('rough ER:\nmembranes or export',4.55,-1.3,26)),run_time=.7)
        self.finish()


class S06Coupled(SpokenScene):
    def construct(self):
        old=VGroup(*comparison()); self.add(old,sidebar())
        base,dna,pol,rna,ribs,chains,labs=coupled()
        self.at('Compartments also set timing')
        self.play(ReplacementTransform(old[0][0],base[0]),FadeOut(old[0][1]),
                  *[FadeOut(g) for g in old[1:]],FadeIn(base[1]),FadeIn(dna),FadeIn(ribs),run_time=.7)
        self.at('Without a nuclear envelope')
        self.play(FadeIn(pol),FadeIn(labs[0]),run_time=.5)
        self.at('share the cytoplasm')
        rna[0].reverse_points()
        self.play(Create(rna[1]),run_time=.2)
        self.play(Create(rna[0]),run_time=.6)
        self.at('Ribosomes translate the emerging')
        self.play(FadeIn(chains),FadeIn(labs[2]),run_time=.7)
        self.at('while RNA polymerase')
        self.play(pol.animate.shift(RIGHT*.35),rna[1].animate.shift(RIGHT*.35),
                  Transform(rna[0],ribbon(-1.825,.1,5.75).reverse_points()),
                  FadeIn(labs[1]),FadeIn(labs[3]),run_time=1.1)
        self.at('Transcription and translation are coupled')
        self.play(FadeIn(label('prokaryotes: coupled\ntranscription and translation',-2,-3.13,26)),run_time=.5)
        self.finish()


class S07EukSeparate(SpokenScene):
    def construct(self):
        old=VGroup(*coupled()); self.add(old,sidebar())
        base,dna,rna,rough,free=euk_world()
        self.at('In a eukaryote')
        self.play(ReplacementTransform(old[0][0],base[0]),FadeOut(old[0][1]),
                  *[FadeOut(g) for g in old[1:]],FadeIn(VGroup(*base[1:])),FadeIn(dna),run_time=.7)
        self.at('nuclear envelope separates')
        self.play(Indicate(base[2],color=WHITE,scale_factor=1.04),run_time=.6)
        self.at('Transcription and RNA processing')
        self.play(Create(rna),run_time=.6)
        first=label('1. nucleus: transcription\n& RNA processing',-2,3.08,26)
        self.play(FadeIn(first),run_time=.4)
        self.at('finish inside the nucleus first')
        self.play(Indicate(rna,color=TEAL,scale_factor=1.07),run_time=.6)
        self.at('Only then does messenger RN exit')
        self.play(rna.animate.move_to([-1.3,.15,0]),FadeIn(free),FadeIn(rough),run_time=1.25)
        self.at('cytoplasmic or rough ER ribosomes')
        self.play(FadeIn(label('2. cytoplasm / rough ER:\ntranslation',-2,-3.1,26)),
                  FadeIn(label('eukaryotes:\nnot coupled',4.5,-1.4,28)),run_time=.5)
        self.finish()


class S08IdeaMid(SpokenScene):
    def construct(self):
        base,dna,rna,rough,free=euk_world(); rna.move_to([-1.3,.15,0])
        free.clear_updaters()  # Carry its position with the cell during the wide view.
        world=VGroup(VGroup(base[0],*base[2:]),dna,rna,rough,free); side=sidebar(); self.add(world,side,stage_tag())
        top=flow(y=2.8,wide=True)
        self.at('Here is the big picture')
        self.play(ReplacementTransform(side[0],top),side[1].animate.scale(.8).move_to([2.45,2.8,0]),FadeOut(side[2]),
                  world.animate.scale(.8).move_to([0,-1.0,0]),run_time=.8)
        self.at('Nearly all life shares one code')
        self.play(Indicate(side[1],color=GOLD,scale_factor=1.06),run_time=.6)
        self.at('flowing from DNA to protein')
        self.play(ShowPassingFlash(top[1].copy(),time_width=.6),run_time=.9)
        self.at('Yet retroviruses run the first arrow backwards')
        rev=arrow((-.05,2.05),(-4.55,2.05),PURPLE)
        self.play(GrowArrow(rev),run_time=.7)
        self.play(FadeIn(label('RNA → DNA',-2.3,1.57,26,PURPLE)),run_time=.35)
        self.at("then borrow the cell's normal flow")
        self.play(ShowPassingFlash(top[1].copy(),time_width=.6),run_time=.8)
        self.finish()


class S09Retrovirus(SpokenScene):
    def construct(self):
        host=host_world(); self.add(host,sidebar())
        v=virus(1.8,-1.2)
        self.at('A retrovirus enters')
        self.play(FadeIn(v,shift=LEFT*1.5),run_time=.7)
        vrna=ribbon(-1.6,-1.2,2,PURPLE)
        enzyme=stamp('reverse\ntranscriptase',-.2,.5,PURPLE,24)
        self.at('carrying viral RNA')
        self.play(ReplacementTransform(v,vrna),run_time=.55)
        self.play(FadeIn(label('viral RNA',-1.6,-1.85,26,PURPLE)),run_time=.35)
        self.at('an enzyme called')
        self.play(FadeIn(enzyme),run_time=.55)
        steps=retro_steps(); self.add(steps[0])
        self.at('That enzyme copies viral RNA')
        vdna=VGroup(ribbon(-1.9,-.55,1.7,PURPLE),ribbon(-1.9,-.8,1.7,PURPLE))
        self.play(enzyme.animate.shift(UP*.35),Create(vdna),run_time=.9)
        self.at('into viral DNA')
        vlab=label('viral DNA',-1.7,-.08,26,PURPLE)
        self.play(FadeIn(vlab),FadeIn(VGroup(*steps[1:5])),run_time=.5)
        self.at('running transcription in reverse')
        self.play(FadeIn(label('RNA → DNA',-2,-3.05,30,PURPLE)),run_time=.45)
        self.at('then integrates')
        self.play(vdna.animate.scale(.25).move_to([-3.75,.65,0]),FadeOut(vlab),run_time=.7)
        segment=Line([-3.95,.65,0],[-3.55,.65,0],color=PURPLE,stroke_width=9)
        self.play(FadeOut(vdna),FadeIn(segment),FadeIn(VGroup(*steps[5:])),run_time=.45)
        self.finish()


class S10HostMachinery(SpokenScene):
    def construct(self):
        host=host_world(True); self.add(host,sidebar())
        self.at('Once integrated')
        self.play(Indicate(host[1][1],color=PURPLE,scale_factor=1.1),run_time=.65)
        pol=Circle(radius=.31,color=WHITE,fill_color=BG,fill_opacity=1).move_to([-4.05,.65,0])
        self.at("cell's own machinery takes over")
        self.play(FadeIn(pol),run_time=.5)
        self.at('Host RN a polymerase')
        self.play(FadeIn(label('host RNA polymerase',-2,2.1,27)),run_time=.5)
        rna=VGroup(ribbon(-3.8,-.1,1.35,PURPLE))   # copied from the viral stretch only
        self.at('transcribes the integrated viral DNA')
        self.play(pol.animate.shift(RIGHT*.5),Create(rna),run_time=.95)
        self.at('into viral RNA')
        self.play(rna.animate.move_to([-1.2,-.5,0]),FadeIn(label('viral RNA',-2.05,-1.05,26)),run_time=.8)
        rib=ribosome(-.9,-.5).rotate(PI,about_point=[-.9,-.5,0])
        steps=retro_steps(True)
        self.at('Host ribosomes then translate')
        self.play(FadeIn(rib),FadeIn(label('host ribosomes',-.45,.35,26)),FadeIn(steps),run_time=.6)
        self.at('into viral proteins')
        chain=protein(-.9,-.95,4,True)
        vp=label('viral proteins',-1.5,-2.3,26,ORANGE)
        self.play(FadeIn(chain),FadeIn(vp),run_time=.6)
        self.at('to make new virus')
        new=virus(.8,-1.6)
        self.play(ReplacementTransform(chain,new),FadeOut(vp),run_time=.4)
        self.play(new.animate.move_to([2.2,-2.4,0]),run_time=.8)
        self.finish()


class S11PredictQ(SpokenScene):
    def construct(self):
        old=host_world(True); self.add(old,sidebar())
        p=prediction()
        self.at('Now suppose a compound')
        self.play(FadeOut(old),FadeIn(p[0]),FadeIn(p[3]),run_time=.6)
        self.at('blocks reverse transcriptase')
        self.play(Indicate(p[0][4],color=RED,scale_factor=1.08),run_time=.6)
        self.at('What stops')
        self.play(FadeIn(p[2]),run_time=.4)
        self.at('And what happens in a cell')
        self.play(FadeIn(p[1]),run_time=.6)
        self.at('already holds integrated viral DNA')
        self.play(Indicate(p[1][1],color=PURPLE,scale_factor=1.04),run_time=.6)
        self.finish()


class S12Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.add(sidebar(),prediction())
        # The user's explicit still pause overrides the visual note's countdown.
        self.wait(5)


class S13Reveal(SpokenScene):
    def construct(self):
        p=prediction(); self.add(p,sidebar())
        self.at('Copying viral RNA into DNA stops')
        self.play(FadeOut(p[0][-1]),p[0][2].animate.set_opacity(.22),FadeOut(p[0][5]),FadeOut(p[2]),run_time=.5)
        stop=label('stops: no viral DNA',-.9,-.1,27,RED)
        self.play(FadeIn(stop),run_time=.4)
        self.at('Incoming retroviruses cannot integrate')
        self.play(FadeIn(label('no integration',.95,.95,28,RED)),run_time=.5)
        self.at('Host machinery stays active')
        self.play(p[1][3].animate.set_color(GREEN),FadeOut(p[1][-1]),run_time=.5)
        self.play(FadeIn(label('host machinery can still run',-1.2,-2.5,28,GREEN)),run_time=.4)
        self.at('A cell already holding integrated viral DNA')
        self.play(Indicate(p[1][1],color=PURPLE,scale_factor=1.08),run_time=.6)
        self.at('can still make viral RNA')
        rna=ribbon(.7,-1.15,1.0,PURPLE)
        rib=ribosome(.8,-1.15).rotate(PI,about_point=[.8,-1.15,0])
        pol=Circle(radius=.2,color=WHITE).move_to([-4.85,-1.4,0])
        self.play(FadeIn(pol),Create(rna),FadeIn(rib),run_time=.6)
        self.at('and proteins')
        self.play(FadeIn(protein(.8,-1.62,4)),run_time=.5)
        self.finish()


class S14IdeaEnd(SpokenScene):
    def construct(self):
        old=prediction(); side=sidebar(); self.add(old,side)
        life=species(); root=codex(-1.9,-2.05); branches=lineages()
        self.at('So one nearly universal code')
        self.play(FadeOut(old),FadeIn(life),FadeIn(root),Create(branches),run_time=.85)
        self.at('points to one common ancestor')
        self.play(FadeIn(label('nearly universal code\n→ common ancestry',-2,-3.25,26)),run_time=.5)
        self.at('from bacteria to humans')
        self.play(Indicate(life[0][0],color=GOLD,scale_factor=1.08),Indicate(life[0][-1],color=GOLD,scale_factor=1.08),run_time=.7)
        self.at('Retroviruses reverse the first arrow')
        self.play(side[1].animate.shift(DOWN*.6),side[2].animate.shift(DOWN*.6),
                  GrowArrow(arrow((4.5,2.6),(2.95,2.6),PURPLE)),run_time=.6)
        self.play(FadeIn(label('reverse step 1',3.72,2.22,22,PURPLE)),run_time=.4)
        self.at('normal flow')
        self.play(FadeIn(label('then borrow\nhost flow',4.5,-.6,28)),
                  ShowPassingFlash(side[0][1].copy(),time_width=.6),run_time=.8)
        self.finish()


class S15End(EndCard):
    LINE = 'One nearly universal code; retroviruses reverse only the first arrow.'
