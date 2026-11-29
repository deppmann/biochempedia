"""Chapter 2: Editing the Message.

Concept colours and numerical inputs are shared with CHAPTERS.md. Geometry is
schematic except explicitly computed length bars, percentage bars and codon
remainders. Label/stamp helpers follow the ap-chi-square look reference.
"""
from bp_style import *

PURPLE = '#B48AE5'
ORANGE = '#F29E4C'
EXONS = {1: 150, 2: 87, 3: 100, 4: 400}
INTRONS = [900, 1500, 2000]
PRE_LENGTH = sum(EXONS.values()) + sum(INTRONS)
FORMS = [(1, 2, 3, 4), (1, 3, 4), (1, 2, 4), (1, 4)]
assert PRE_LENGTH == 5137
assert [sum(EXONS[e] for e in f) for f in FORMS] == [737, 650, 637, 550]


def label(s, x, y, size=30, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=30):
    t = T(s,size,color,weight=BOLD).move_to([x,y,0])
    box = RoundedRectangle(width=t.width+.5, height=t.height+.35,
                           corner_radius=.12, color=color, stroke_width=2,
                           fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(box, t)


def line_path(points, color, width=7):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        [np.array([x, y, 0]) for x, y in points])


def tags(x0, x1, y, reverse=False, offset=.43):
    return VGroup(label("3'" if reverse else "5'", x0-offset, y, 28),
                  label("5'" if reverse else "3'", x1+offset, y, 28))


def strand(x0, x1, y, color=GREEN, reverse=False, height=.32):
    body = Rectangle(width=x1-x0, height=height, color=color,
                     fill_color=color, fill_opacity=.65).move_to([(x0+x1)/2, y, 0])
    return VGroup(body, tags(x0, x1, y, reverse))


def stage(names=True, lower=-3.1):
    # Same nuclear-envelope equation, pore location and colours as chapter 1.
    arcs = VGroup()
    for lo, hi in ((lower, -.38), (.38, 3.1)):
        ys = np.linspace(lo, hi, 65)
        arcs.add(line_path([(.62+.12*v*v, v) for v in ys], WHITE, 4))
    pore = VGroup(*[Line([.35, y, 0], [.95, y, 0], color=WHITE, stroke_width=6)
                    for y in (-.38, .38)])
    g = VGroup(arcs, pore)
    if names:
        g.add(label('nucleus', -3.4, 3, 30), label('cytoplasm', 4.4, 3, 30))
    return g


def schem(x=0):
    return label('schematic', x, 3.48, 28)


def ribosome(x, y, w=1.65):
    upper = RoundedRectangle(width=w, height=.7, corner_radius=.24,
        color=PURPLE, fill_color=PURPLE, fill_opacity=.22).move_to([x, y+.64, 0])
    lower = RoundedRectangle(width=w*.88, height=.4, corner_radius=.17,
        color=PURPLE, fill_color=PURPLE, fill_opacity=.22).move_to([x, y-.45, 0])
    return VGroup(upper, lower)


def cap(x, y):
    # Shield-shaped cartoon; no chemistry.
    return Polygon([x-.25,y+.33,0],[x+.25,y+.33,0],
                   [x+.25,y-.1,0],[x,y-.35,0],[x-.25,y-.1,0],
                   color=GOLD, fill_color=GOLD, fill_opacity=.7)


def tail(x, y, n=5, step=.4):
    return VGroup(*[label('A', x+i*step, y, 28, GOLD, True) for i in range(n)])


def exon_row(form=(1,2,3,4), x=-5.2, y=0, unit=.012, height=.58,
             names=True, edits=False):
    blocks = VGroup()
    cursor = x
    for e in form:
        w = EXONS[e]*unit
        b = Rectangle(width=w, height=height, color=GREEN,
                      fill_color=GREEN, fill_opacity=.45).move_to([cursor+w/2,y,0])
        block = VGroup(b)
        if names:
            block.add(label('E'+str(e), cursor+w/2, y, 28))
        blocks.add(block)
        cursor += w
    ends = tags(x,cursor,y)
    g = VGroup(blocks, ends)
    if edits:
        g.add(cap(x-.25,y), tail(cursor+.25,y,3,.3))
        ends[0].move_to([x-.78,y,0])
        ends[1].move_to([cursor+1.35,y,0])
    return g


def unedited(y=0, x=-5.4, width=10.8, height=.65):
    # Schematic exon/intron widths for conceptual, non-numerical scenes.
    parts=VGroup()
    widths=[2.0,1.1,1.6,1.1,1.7,1.1,2.2]
    for i,w in enumerate(widths):
        w=w*width/10.8
        color=GREEN if i%2==0 else RED
        parts.add(Rectangle(width=w,height=height,color=color,
                           fill_color=color,fill_opacity=.55).move_to([x+w/2,y,0]))
        x+=w
    return VGroup(parts,tags(x-width,x,y))


def dna_track(x0=-5.4,x1=5.4,y=1.8):
    top=strand(x0,x1,y+.2,WHITE,height=.13)
    bottom=strand(x0,x1,y-.2,BLUE,True,height=.13)
    # Intron regions are highlighted on a continuous, intact DNA duplex.
    marks=VGroup(*[Rectangle(width=(x1-x0)*.09,height=.62,color=RED,stroke_width=2,
                  fill_color=RED,fill_opacity=.13).move_to([x0+(x1-x0)*f,y,0]) for f in (.235,.5,.76)])
    return VGroup(top,bottom,marks)


def hybrid(red=False):
    paired=VGroup()
    loops=VGroup()
    # Pinched loops: each DNA loop leaves and rejoins the track at almost the same
    # point, so the mRNA's 5' pieces pair end to end and only DNA loops out.
    spans=[(-5.4,-4.53),(-4.37,-3.03),(-2.87,-1.43),(-1.27,5.4)]
    for a,b in spans:
        paired.add(Line([a,.3,0],[b,.3,0],color=BLUE,stroke_width=9))
    for cx,peak in [(-4.45,2.0),(-2.95,2.65),(-1.35,2.15)]:
        loops.add(line_path([(cx-.08,.3),(cx-.3,.9),(cx-.55,peak-.5),(cx-.3,peak),
                             (cx+.3,peak),(cx+.55,peak-.5),(cx+.3,.9),(cx+.08,.3)],
                            RED if red else BLUE,9))
    rna=strand(-5.4,5.4,-.35,GREEN,height=.24)
    ends=tags(-5.4,5.4,.3,reverse=True)
    return VGroup(paired,loops,rna,ends)


def predict_frame(kept=True, optional=True, question=True):
    vals=[150,900,87,1500,100,2000,400]
    colors=[GREEN,RED,GREEN,RED,GREEN,RED,GREEN]
    x=-5.5
    blocks=VGroup()
    centers=[]
    for value,color in zip(vals,colors):
        w=11*value/PRE_LENGTH
        centers.append(x+w/2)
        blocks.add(Rectangle(width=w,height=.7,color=color,fill_color=color,
                   fill_opacity=.6).move_to([x+w/2,.45,0]))
        x+=w
    # Leaders keep labels legible while preserving the true, very small exons.
    names=VGroup()
    for idx,e,lx in [(0,1,-5.5),(2,2,-3.05),(4,3,.25),(6,4,5.05)]:
        names.add(label(f'E{e}\n{EXONS[e]} nt',lx,1.95,28,GREEN),
          line_path([(lx,1.22),(centers[idx],.95),(centers[idx],.83)],GREEN,2))
    for idx,i in [(1,0),(3,1),(5,2)]:
        names.add(label(f'I{i+1}\n{INTRONS[i]:,} nt',centers[idx],-.6,28,RED))
    header=label('computed · invented numbers',0,3.45,28)
    total=label('pre-mRNA = 5,137 nt',0,-1.55,30)
    locks=VGroup()
    if kept:
        for x in (-6.0,5.9):
            shackle=Arc(radius=.14,start_angle=0,angle=PI,color=GREEN).move_to([x,2.84,0])
            box=Rectangle(width=.34,height=.24,color=GREEN,fill_color=GREEN,
                          fill_opacity=.45).move_to([x,2.64,0])
            locks.add(VGroup(shackle,box))
        locks.add(label('always kept',-4.7,2.85,28),label('always kept',4.45,2.85,28))
    toggles=VGroup()
    if optional:
        for x in (-3.05,.25):
            toggles.add(DashedVMobject(RoundedRectangle(width=1.75,height=1.1,
                       corner_radius=.13,color=GREEN).move_to([x,1.95,0]),num_dashes=20))
        toggles.add(label('optional',(-3.05+.25)/2,2.85,28))
    q=label('Predict: 2 optional exons.\nHow many mature mRNAs?',0,-2.8,36) if question else VGroup()
    return VGroup(blocks,tags(-5.5,5.5,.45),names,header,total,locks,toggles,q)


class ChapterScene(SpokenScene):
    def setup(self):
        super().setup()
        for i in range(14):
            dot=Dot(radius=.018+(i%3)*.006,color=TEAL).set_opacity(.18)
            dot.move_to([-6.3+(i*1.93)%12.6,-3.4+(i*1.37)%6.8,0]).set_z_index(-20)
            def drift(m,dt):
                m.shift(UP*.045*dt)
                if m.get_y()>3.6: m.shift(DOWN*7.2)
            dot.add_updater(drift)
            self.add(dot)


class S00Title(TitleCard):
    TITLE='Editing the Message'
    LESSON='Transcription and RNA Processing'

    def construct(self):
        world=stage(False)
        r=strand(-5.4,-.5,.6,GREEN,height=.38)
        title=label(self.TITLE,-2.65,-1.15,49)
        lesson=label(self.LESSON,-2.65,-2.0,28)
        self.add(world,r)
        self.play(FadeIn(title),FadeIn(lesson),run_time=.5)
        self.wait(1.5)


class S01Question(ChapterScene):
    def construct(self):
        h=hybrid()
        self.add(h,schem(4.9))
        self.at('In 1977')
        self.play(FadeIn(label('1977',-5.25,3.15,34)),run_time=.4)
        self.at('paired viral messenger RNA')
        self.play(FadeIn(label('mRNA',3.75,-1.1,30,GREEN)),run_time=.45)
        self.at('with its DNA')
        self.play(FadeIn(label('viral DNA',3.65,1.05,30,BLUE)),run_time=.4)
        self.at('saw loops bulging out')
        self.play(h[1].animate.set_color(RED),run_time=.65)
        self.at('How could one message')
        self.play(FadeIn(label('Why do DNA loops\nbulge out?',0,-2.55,40)),run_time=.55)
        self.finish()


class S02SplitGene(ChapterScene):
    def construct(self):
        h=hybrid(True)
        cite=label('adenovirus 2 · Sharp (MIT) & Roberts (CSHL), 1977',0,3.5,26)
        dna_name=label('viral DNA',3.8,.98,30,BLUE)
        rna_name=label('mRNA',4.35,-1.05,30,GREEN)
        inset=VGroup(strand(1.5,5.4,2.2,BLUE,True,height=.16),
                     strand(1.5,5.4,1.7,GREEN,height=.16),
                     label('expected if continuous',3.45,2.9,28))
        self.add(h,cite,dna_name,rna_name,schem(4.9).shift(DOWN*6.7))
        self.at('Teams led by')
        self.play(Indicate(cite,color=TEXT,scale_factor=1.02),run_time=1)
        self.at('mapped adenovirus RNAs')
        self.play(ShowPassingFlash(h[2][0].copy().set_stroke(GREEN,12),time_width=.35),run_time=1.4)
        self.at('under an electron microscope')
        self.play(FadeIn(inset),run_time=.7)
        self.at('A continuous gene')
        self.play(Indicate(inset,color=BLUE,scale_factor=1.02),run_time=1.2)
        self.at('Instead')
        self.play(FadeOut(inset),run_time=.4)
        body=label('main gene body',2.8,-1.65,30,GREEN)
        leader=label("5' leader: ~160 nt\n3 upstream sites",-3.6,-1.65,30,GREEN)
        pointers=VGroup(Line([2.8,-1.35,0],[2.8,-.55,0],color=GREEN,stroke_width=2),
                        Line([-3.6,-1.05,0],[-3.6,-.55,0],color=GREEN,stroke_width=2))
        loops_lbl=label('unpaired DNA loops',2.65,1.95,30,RED)
        pointer=Arrow([.65,1.95,0],[-.8,1.95,0],color=RED,buff=.05,stroke_width=3)
        self.play(FadeIn(body),FadeIn(leader),FadeIn(pointers),run_time=.5)
        self.at('three upstream sites')
        self.play(Indicate(VGroup(*h[0][:3]),color=GREEN,scale_factor=1.04),
                  FadeIn(loops_lbl),GrowArrow(pointer),run_time=.65)
        self.at('leaving intervening DNA')
        self.play(Indicate(h[1],color=RED,scale_factor=1.025),run_time=.8)
        self.play(FadeIn(stamp('split gene',0,-2.95,TEXT,38)),run_time=.4)
        self.at('The gene was split')
        self.finish()


class S03CapTail(ChapterScene):
    def construct(self):
        r=unedited(y=.15,x=-4.8,width=7.8,height=1.0)
        r[1][0].move_to([-5.85,.15,0])
        enzyme=RoundedRectangle(width=1.2,height=1.2,corner_radius=.25,
            color=TEAL,stroke_width=5,fill_color=TEAL,fill_opacity=.15).move_to([2.5,1.6,0])
        self.add(r,enzyme,schem(),label('nucleus',-5.2,2.65,30))
        self.at('polymerase copies')
        self.play(enzyme.animate.shift(RIGHT*.7),run_time=1.2)
        self.at('unedited pre M RNA')
        self.play(FadeOut(enzyme),run_time=.25)
        self.play(FadeIn(label('pre-mRNA · primary transcript',0,2.0,34)),run_time=.3)
        c=cap(-5.05,.15)
        self.at('A 5 prime cap')
        self.play(FadeIn(c),run_time=.45)
        self.at('or GTP cap')
        cl=label("5' cap (GTP cap)\nmodified guanine",-3.8,-1.75,28,GOLD)
        self.play(FadeIn(cl),Create(Line([-4.8,-1.1,0],[-5.05,-.3,0],color=GOLD)),run_time=.4)
        self.at('helps ribosomes')
        self.play(Indicate(c,color=GOLD,scale_factor=1.12),run_time=.55)
        self.at('At the back')
        trim=VGroup(Line([3,-.55,0],[3,.85,0],color=TEXT,stroke_width=4),
                    label("3' cut",3,1.4,28))
        offcut=Rectangle(width=.6,height=1,color=GREEN,fill_color=GREEN,fill_opacity=.4).move_to([3.3,.15,0])
        self.play(r[1][1].animate.shift(DOWN*.85),run_time=.15)
        self.play(FadeIn(offcut),Create(trim),run_time=.4)
        self.play(FadeOut(offcut,shift=RIGHT*.8),run_time=.55)
        a=tail(3.45,.15,5,.43)
        self.at('a polyi tail')
        # Move the end tag with growth, never before it.
        self.play(FadeOut(trim),run_time=.15)
        for tile in a:
            self.play(FadeIn(tile),r[1][1].animate.move_to([tile.get_x()+.5,-.7,0]),run_time=.15)
        self.play(r[1][1].animate.move_to([5.8,.15,0]),run_time=.15)
        self.at('of adenines')
        self.play(FadeIn(label("poly-A tail\nadded A's · stability",a.get_x(),-1.75,28,GOLD)),
                  Create(Line([a.get_x(),-1.1,0],[a.get_x(),-.2,0],color=GOLD)),run_time=.45)
        self.finish()


class S04EndLoss(ChapterScene):
    def construct(self):
        world=stage(names=False,lower=-2.2)
        world.add(label('cytoplasm',4.4,3,30))
        def message(with_tail=True):
            r=strand(1.8,4.45,0,GREEN,height=.4)
            r[1][0].move_to([1.3,-.65,0])
            r[1][1].move_to([6.2 if with_tail else 4.95,0,0])
            return r
        r=message(); c=cap(1.55,0); a=tail(4.8,0,4,.32)
        rib=ribosome(3.25,0)
        gauge_box=Rectangle(width=.85,height=3.5,color=TEXT).move_to([-3.6,-.15,0])
        def fill(h,color=GREEN):
            return Rectangle(width=.64,height=h,color=color,fill_color=color,fill_opacity=.8).move_to([-3.6,-1.9+h/2,0])
        output=fill(3.2)
        gauge=VGroup(gauge_box,output,label('protein output',-3.6,2.25,30),label('schematic',-3.6,-2.5,28))
        self.add(world,r,c,a,rib,gauge)
        self.at('What if either end edit fails')
        self.wait(.5)
        self.at('Remove the five prime cap')
        case=label("no 5' cap",3.6,-1.65,32,RED)
        self.play(FadeOut(c,shift=UP*.5),Transform(output,fill(1.75,TEXT)),FadeIn(case),run_time=.6)
        self.at('ribosomes recognize the message poorly')
        self.play(rib.animate.shift(UP*1.2+LEFT*.25),run_time=.7)
        self.at('enzymes break it down faster')
        chew=VGroup(*[Arrow([.95,y,0],[1.66,y,0],buff=0,color=RED,
            max_tip_length_to_length_ratio=.25) for y in (-.1,.18)])
        self.play(FadeIn(chew),r[0].animate.set_color(RED),Transform(output,fill(.4,RED)),run_time=.65)
        self.at('Lose the poly I tail')
        self.play(FadeOut(VGroup(chew,r,a,rib,case)),run_time=.25)
        r2=message(False); c2=cap(1.55,0)
        case2=label('no poly-A tail',3.6,-1.65,32,RED)
        self.play(FadeIn(r2),FadeIn(c2),FadeIn(case2),Transform(output,fill(1.75,TEXT)),run_time=.35)
        self.at('the message breaks down sooner')
        fragments=VGroup(*[Rectangle(width=.5,height=.3,color=RED,fill_color=RED,
            fill_opacity=.6).move_to([2.05+i*.7,(-1)**i*.28,0]) for i in range(4)])
        self.play(FadeOut(r2[0]),FadeIn(fragments),Transform(output,fill(.4,RED)),run_time=.65)
        self.play(fragments.animate.shift(DOWN*.25).set_opacity(.25),run_time=1.2)
        self.at('Even with an intact coding sequence')
        self.play(FadeIn(label('coding sequence intact → output still drops',0,-3.25,30,RED)),run_time=.5)
        self.finish()


class S05Splicing(ChapterScene):
    def construct(self):
        dna=dna_track(y=2.1)
        r=unedited(y=-1.1,height=.75)
        rname=label('pre-mRNA',0,-2.45,32,GREEN)
        self.add(dna,r,schem(),label('DNA',-5.35,3,30,BLUE),rname)
        self.at('Splicing is the third edit')
        self.wait(.5)
        self.at('Intervening introns are cut out')
        introns=[r[0][i] for i in (1,3,5)]
        loops=VGroup()
        for i,piece in enumerate(introns):
            loop=Ellipse(width=1.0,height=.75,color=RED,stroke_width=6).move_to([-3.3+i*1.45,.25,0])
            loops.add(loop)
        # Replace actual children, avoiding a transform of a temporary parent group.
        self.play(*[ReplacementTransform(piece,loop) for piece,loop in zip(introns,loops)],run_time=.8)
        self.play(loops.animate.shift(UP*.25).set_stroke(opacity=.45),run_time=.7)
        removed=label('introns removed',3.4,.5,30,RED)
        self.play(FadeIn(removed),Create(Line([1.75,.5,0],[.5,.5,0],color=RED,stroke_width=2)),run_time=.35)
        self.at('kept exons are joined')
        exons=[r[0][i] for i in (0,2,4,6)]
        target=VGroup(*[e.copy() for e in exons]).arrange(RIGHT,buff=0).move_to([0,-1.1,0])
        self.play(*[Transform(e,t) for e,t in zip(exons,target)],
            r[1][0].animate.move_to([target.get_left()[0]-.43,-1.1,0]),
            r[1][1].animate.move_to([target.get_right()[0]+.43,-1.1,0]),run_time=.85)
        self.play(FadeOut(rname),run_time=.2)
        self.play(FadeIn(label('exons joined',0,-2.45,32,GREEN)),run_time=.25)
        self.at('Notice that splicing edits only the RNA')
        self.play(Indicate(VGroup(*exons),color=GREEN,scale_factor=1.025),run_time=.65)
        self.at('Chromosomal DNA keeps every intron')
        spotlight=RoundedRectangle(width=12.6,height=1.1,corner_radius=.18,stroke_width=2,
            color=BLUE,fill_color=BLUE,fill_opacity=.08).move_to([0,2.1,0]).set_z_index(-1)
        self.play(FadeIn(spotlight),FadeIn(label('DNA keeps introns · some help regulate',0,3.0,28)),run_time=.65)
        self.at('some introns hold sequences')
        self.play(Indicate(dna[2],color=RED,scale_factor=1.03),run_time=1.2)
        self.finish()


class S06Bacteria(ChapterScene):
    def construct(self):
        envelope=stage(False,lower=-2.35).shift(LEFT*2.0)
        left=VGroup(label('eukaryote',-4.0,2.8,34),envelope,
            label('nucleus',-4,1.8,28),label('cap · tail · splice',-4,.55,28,GOLD),
            label('export → translate',-3.8,-1.5,28))
        outline=RoundedRectangle(width=5.9,height=5.0,corner_radius=.9,color=WHITE).move_to([3.25,.15,0])
        head=label('bacterium',3.3,3.05,34)
        dna=strand(1.2,5.35,1.6,BLUE,True,height=.17)
        enzyme=RoundedRectangle(width=.85,height=1.85,corner_radius=.2,color=TEAL,
            fill_color=TEAL,fill_opacity=.22).move_to([4.8,.675,0])
        # The nascent RNA runs straight into the clamp at its growing 3' end.
        r=strand(1.25,4.8,-.25,GREEN,height=.23)
        r[1][0].move_to([.85,-.25,0]); r[1][1].move_to([5.55,-.25,0])
        ribs=VGroup(ribosome(2.1,-.25,1.15),ribosome(3.65,-.25,1.15))
        self.add(left,outline,head,dna,enzyme,r,schem(-4).shift(DOWN*6.7))
        self.at('Bacteria skip this eukaryotic editing')
        self.wait(.5)
        self.at('They have no nucleus')
        self.play(FadeIn(label('no nucleus',3.25,-1.9,30)),run_time=.4)
        self.at('skip eukaryotic capping')
        self.play(Indicate(left[3],color=GOLD,scale_factor=1.03),run_time=1.1)
        self.at('Bacterial ribosomes can start translating')
        summary=label('simultaneous transcription\n& translation',3.25,-3.15,28)
        self.play(FadeIn(ribs),FadeIn(summary),run_time=.6)
        chains=VGroup(*[VGroup(*[Dot([x,-1.05-j*.19,0],radius=.07,color=TEXT)
                            for j in range(4)]) for x in (2.1,3.65)])
        self.play(FadeIn(chains),run_time=.45)
        self.at('while polymerase is still building')
        self.play(enzyme.animate.shift(RIGHT*.35),r[0].animate.stretch_to_fit_width(3.9).shift(RIGHT*.175),
                  r[1][1].animate.shift(RIGHT*.35),run_time=1.5)
        self.finish()


class S07AltSplicing(ChapterScene):
    def construct(self):
        pre=unedited(y=1.85,x=-5.35,width=10.7,height=.6)
        names=VGroup(*[label('E'+str(i+1),pre[0][2*i].get_x(),2.55,28,GREEN) for i in range(4)])
        a=exon_row(FORMS[0],x=-5.25,y=-.05,unit=.0050,edits=True,names=False)
        b=exon_row(FORMS[1],x=1.1,y=-.05,unit=.0050,edits=True,names=False)
        arrows=VGroup(Arrow([-1.5,1.3,0],[-3.1,.65,0],color=TEXT,buff=.05),
                       Arrow([1.5,1.3,0],[3.1,.65,0],color=TEXT,buff=.05))
        self.add(pre,names,schem(),label('pre-mRNA',0,3.05,30,GREEN))
        self.at('In eukaryotes splicing also unlocks variety')
        self.play(ShowPassingFlash(pre[0][0].copy().set_stroke(GREEN,10),time_width=.4),run_time=1.2)
        self.at('End edits help a message')
        self.play(FadeIn(a),FadeIn(b),FadeIn(arrows),run_time=.7)
        self.at('Choosing different exons')
        skipped=VGroup(DashedVMobject(Rectangle(width=.7,height=.5,color=GREEN).move_to([4.8,.95,0]),num_dashes=10),
                       label('E2',4.8,.95,26,GREEN)).set_opacity(.45)
        self.play(FadeIn(label('E1–E2–E3–E4',-3.25,-.85,28,GREEN)),
                  FadeIn(label('E1–E3–E4',3,-.85,28,GREEN)),FadeIn(skipped),run_time=.45)
        self.at('one gene make several messages')
        self.play(FadeIn(label('alternative splicing',0,-1.5,34,GREEN)),run_time=.5)
        self.at('An estimated 92 to 94 percent')
        box=Rectangle(width=10,height=.45,color=TEXT).move_to([0,-2.35,0])
        filled=Rectangle(width=10*.92,height=.45,color=GREEN,fill_color=GREEN,fill_opacity=.75).move_to([-5+10*.92/2,-2.35,0])
        uncertain=Rectangle(width=10*(.94-.92),height=.45,color=GREEN,fill_color=GREEN,fill_opacity=.25).move_to([-5+10*(.92+.94)/2,-2.35,0])
        self.play(Create(box),GrowFromEdge(filled,LEFT),FadeIn(uncertain),run_time=.7)
        self.play(FadeIn(label('92–94% of human genes (estimated)',0,-3.1,30)),
                  FadeIn(label('computed',5.45,-1.8,28)),run_time=.4)
        self.finish()


class S08Tissues(ChapterScene):
    def construct(self):
        dna=dna_track(y=2.25)
        # Panels are computed 100% stacks; both segments remain green RNA.
        def panel(x,pa,pb,title):
            top=1.0; height=2.5
            a=Rectangle(width=1.25,height=height*pa/100,color=GREEN,fill_color=GREEN,
                fill_opacity=.85).move_to([x,top-height*pa/200,0])
            b=Rectangle(width=1.25,height=height*pb/100,color=TEAL,stroke_width=3,
                fill_color=GREEN,fill_opacity=.2).move_to([x,top-height*pa/100-height*pb/200,0])
            numbers=VGroup(label(f'A {pa}%',x+1.5,a.get_y(),32,GREEN),label(f'B {pb}%',x+1.5,b.get_y(),32,GREEN))
            return VGroup(a,b,numbers,label(title,x+.5,-2.05,30))
        muscle=panel(-4.6,85,15,'skeletal muscle')
        brain=panel(2.0,20,80,'brain')
        legend=VGroup(label('A: E1–E2–E3–E4',-3.25,-2.85,28,GREEN),
                      label('B: E1–E3–E4',3.25,-2.85,28,GREEN))
        self.add(dna,label('same DNA sequence',0,3.12,30),
                 label('computed · invented numbers',0,-3.5,28))
        self.at('Different tissues can favor different exon mixes')
        self.play(FadeIn(muscle),FadeIn(brain),FadeIn(legend),run_time=.8)
        self.at('the exact same DNA')
        self.play(Indicate(dna,color=BLUE,scale_factor=1.02),run_time=1.3)
        self.at('both skeletal muscle and brain make two')
        brackets=VGroup(*[Brace(VGroup(panel[0],panel[1]),LEFT,buff=.22,color=TEXT)
                            for panel in (muscle,brain)])
        self.play(Create(brackets),run_time=.6)
        self.play(Indicate(muscle[1],color=GREEN,scale_factor=1.08),
                  Indicate(brain[0],color=GREEN,scale_factor=1.08),run_time=1.8)
        self.at('Muscle favors keeping exon')
        self.play(Indicate(VGroup(muscle[0],muscle[2][0]),color=GREEN,scale_factor=1.08),run_time=2.0)
        self.at('while brain favors skipping it')
        self.play(Indicate(VGroup(brain[1],brain[2][1]),color=GREEN,scale_factor=1.08),run_time=2.0)
        self.at('One gene yields different protein mixes')
        self.wait(.5)
        self.finish()


class S09Question(ChapterScene):
    def construct(self):
        frame=predict_frame(False,False,False)
        self.add(frame)
        self.at('Now test exon choices')
        self.wait(.5)
        self.at('Exons 1 and 4 are always kept')
        kept=predict_frame(True,False,False)[5]
        self.play(FadeIn(kept),run_time=.5)
        self.at('Exons 2 and 3 are each independently optional')
        optional=predict_frame(True,True,False)[6]
        self.play(FadeIn(optional),run_time=.5)
        self.at('How many mature messages')
        self.play(FadeIn(predict_frame()[-1]),run_time=.5)
        self.finish()


class S10Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.add(predict_frame())
        ring=Circle(radius=.32,color=TEXT,stroke_width=3).move_to([6.25,3.3,0])
        sweep=Arc(radius=.32,start_angle=PI/2,angle=TAU,color=GOLD,stroke_width=5).move_to(ring)
        self.add(ring,sweep)
        for n in range(5,0,-1):
            number=label(str(n),6.25,3.3,26)
            self.add(number)
            target=Arc(radius=.32,start_angle=PI/2,angle=max(.001,TAU*(n-1)/5),color=GOLD,stroke_width=5)
            target.shift([6.25,3.3,0])
            self.play(Transform(sweep,target),run_time=1,rate_func=linear)
            self.remove(number)


class S11Reveal(ChapterScene):
    def construct(self):
        prior=predict_frame()
        self.add(prior)
        self.at('Four mature messages')
        self.play(FadeOut(prior),run_time=.3)
        head=label('2 × 2 = 4 forms',0,3.05,36)
        note=label('computed · cap and tail ignored',0,-3.35,28)
        rows=VGroup()
        labels=VGroup()
        for form,y in zip(FORMS,[2.0,.65,-.7,-2.05]):
            row=exon_row(form,x=-5.1,y=y,unit=.0105,height=.5)
            rows.add(row)
            total=sum(EXONS[e] for e in form)
            skipped=[e for e in (2,3) if e not in form]
            txt=f'{total} nt' + ('\nskip E'+(' & E'.join(map(str,skipped))) if skipped else '\nall exons')
            labels.add(label(txt,4.7,y,28))
        self.play(FadeIn(head),FadeIn(note),FadeIn(rows[0]),FadeIn(labels[0]),run_time=.4)
        self.at('Both optional exons can stay')
        self.play(Indicate(rows[0],color=GREEN,scale_factor=1.01),run_time=.55)
        self.at('Either one can be skipped alone')
        self.play(FadeIn(rows[1]),FadeIn(labels[1]),run_time=.5)
        self.play(FadeIn(rows[2]),FadeIn(labels[2]),run_time=.5)
        self.at('or both can be skipped together')
        self.play(FadeIn(rows[3]),FadeIn(labels[3]),run_time=.55)
        self.at('Each choice changes the mature')
        self.play(Indicate(labels,color=TEXT,scale_factor=1.025),run_time=.6)
        self.finish()


def frame_row(y,skip):
    middle=3 if skip==2 else 2
    x0,x1,x2,x3=-5.35,-2.9,.7,2.5
    blocks=VGroup(*[Rectangle(width=b-a,height=.52,color=GREEN,fill_color=GREEN,
        fill_opacity=.35).move_to([(a+b)/2,y,0]) for a,b in ((x0,x1),(x1,x2),(x2,x3))])
    names=VGroup(*[label('E'+str(e),(a+b)/2,y+.62,28,GREEN)
                    for e,a,b in ((1,x0,x1),(middle,x1,x2),(4,x2,x3))])
    aug=label('AUG …',-4.62,y,26,GREEN)
    omission=label('…',-1.1,y,30,GREEN)
    ticks=VGroup(); brackets=VGroup()
    before_e4=90+EXONS[middle]
    # Six final E1 bases (84..89), six first middle-exon bases (90..95).
    # A separate continuous window spans six final middle bases and nine E4 bases.
    windows=[[(84+i,x1-1.2+(i+.5)*.2) for i in range(12)],
             [(before_e4-6+i,x2-1.2+(i+.5)*.2) for i in range(15)]]
    for window in windows:
        groups={}
        for base,x in window:
            ticks.add(Line([x,y-.28,0],[x,y-.43,0],color=GREEN,stroke_width=2))
            groups.setdefault(base//3,[]).append(x)
        for xs in groups.values():
            if len(xs)==3:
                brackets.add(line_path([(xs[0]-.08,y-.49),(xs[0]-.08,y-.65),
                                       (xs[-1]+.08,y-.65),(xs[-1]+.08,y-.49)],GREEN,2.5))
    return VGroup(blocks,names,aug,omission,ticks,brackets,tags(x0,x3,y))


class S12ReadingFrame(ChapterScene):
    def construct(self):
        top=frame_row(1.65,2); bottom=frame_row(-1.7,3)
        self.add(top,bottom,label('magnified windows · computed codon groups',0,3.5,28),
            label('skip E2 (87 nt)',-3.8,2.95,30),label('skip E3 (100 nt)',-3.8,-.4,30))
        self.at('Skipping a coding exon')
        self.play(Indicate(top[0][1],color=GREEN,scale_factor=1.02),run_time=1.1)
        self.at('the 3 base grouping')
        coding=label('E1: 90 coding bases = 30 codons',-.5,.45,26)
        self.play(Indicate(top[5],color=GREEN,scale_factor=1.02),FadeIn(coding),run_time=1.5)
        self.at('Removing a coding exon keeps downstream codons')
        good=label('frame holds\n−29 codons',4.65,1.65,28,GREEN)
        caveat=label('assuming no stop at junction',3.7,.45,26)
        self.play(FadeOut(coding),run_time=.2)
        self.play(FadeIn(label('87 = 3 × 29 (rem 0)',2.7,2.95,30,GREEN,True)),
            FadeIn(good),FadeIn(caveat),run_time=.5)
        self.at('only if its length is a multiple of 3')
        self.play(FadeIn(label('100 = 3 × 33 + 1 (rem 1)',2.7,-.4,28,RED,True)),run_time=.6)
        downstream=VGroup(*[bracket for bracket in bottom[5] if bracket.get_right()[0]>.7])
        self.play(downstream.animate.set_color(RED),run_time=.7)
        bad=label('frame shifts\nin E4',4.7,-1.7,28,RED)
        self.play(FadeIn(bad),run_time=.4)
        self.at('Otherwise')
        self.play(Indicate(bad,color=RED,scale_factor=1.06),run_time=.7)
        self.at('every downstream codon shifts')
        self.play(Indicate(downstream,color=RED,scale_factor=1.015),run_time=.7)
        self.finish()


class S13Idea(ChapterScene):
    def construct(self):
        world=stage(lower=-2.2)
        dna=dna_track(-5.5,-.8,1.8)
        pre=unedited(y=.35,x=-5.2,width=4.0,height=.4)
        pre[1][0].move_to([-5.9,.35,0])
        c=cap(-5.45,.35); a=tail(-.9,.35,3,.3)
        rib1=ribosome(3.5,1.0,1.6); rib2=ribosome(3.5,-1.5,1.6)
        summary=label('cap + tail → read & last · splicing → several from one',0,-3.2,30)
        self.add(world,dna,pre,schem(),label('split gene',-3.15,1.0,30))
        self.at('So those looping adenovirus hybrids')
        self.play(Indicate(dna[2],color=RED,scale_factor=1.03),run_time=1.2)
        self.at('A cap and tail protect')
        self.play(FadeIn(c),pre[1][1].animate.move_to([-.77,-.3,0]),run_time=.15)
        for tile in a:
            self.play(FadeIn(tile),pre[1][1].animate.move_to([tile.get_x()+.48,-.3,0]),run_time=.15)
        self.play(pre[1][1].animate.move_to([.12,.35,0]),run_time=.15)
        self.at('help ribosomes read it')
        self.play(FadeIn(rib1),FadeIn(rib2),run_time=.55)
        self.at('Splicing removes introns and joins exons')
        m1=exon_row(FORMS[0],x=-5.1,y=-1.0,unit=.0034,names=False,edits=True,height=.25)
        m2=exon_row(FORMS[1],x=-4.7,y=-2.0,unit=.0034,names=False,edits=True,height=.25)
        self.play(FadeOut(pre),FadeOut(c),FadeOut(a),FadeIn(m1),FadeIn(m2),FadeIn(summary),run_time=.6)
        self.at('alternative splicing can let one gene')
        # Align the RNA body centre with the ribosomal channel, not the bounding
        # box including asymmetrical cap/tail/end labels.
        def position(row,x,y):
            return row.animate.shift([x-row[0].get_x(),y-row[0].get_y(),0])
        self.play(FadeOut(rib1),FadeOut(rib2),run_time=.1)
        self.play(position(m1,-3.5,0),run_time=.15)
        self.play(position(m1,.62,0),run_time=.15)
        self.play(position(m1,3.5,0),run_time=.2)
        self.play(position(m1,3.5,1.0),run_time=.15)
        self.play(position(m2,-3.5,0),run_time=.15)
        self.play(position(m2,.62,0),run_time=.15)
        self.play(position(m2,3.5,0),run_time=.2)
        self.play(position(m2,3.5,-1.5),run_time=.15)
        self.play(FadeIn(rib1),FadeIn(rib2),run_time=.1)
        self.finish()


class S14End(EndCard):
    LINE='End edits protect mRNA;\nsplicing can produce several messages.'

    def construct(self):
        hexm=hex_mascot(1.5)
        line=T(self.LINE,size=40,font=TITLE_FONT)
        rule=Line(LEFT*1.2,RIGHT*1.2,color=GOLD,stroke_width=4)
        site=T(SITE_HOST,size=28,color=TEAL)
        VGroup(hexm,line,rule,site).arrange(DOWN,buff=.35)
        self.add(hexm,line,rule)
        self.play(FadeIn(site),run_time=.4)
        for _ in range(2):
            self.play(Rotate(hexm.arm,angle=-.55,about_point=hexm.arm.get_start()),
                      rate_func=there_and_back,run_time=.5)
        self.finish()
