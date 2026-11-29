"""Chapter 1 — One Strand, One Direction.

Shared concept colours and source sequences: CHAPTERS.md.  All strands are
lettered schematics, never chemical structures. Complements and reverse
matches below are computed from those source sequences. The house label and
stamp helpers follow ap-chi-square/scenes.py; this chapter needs no plots.
"""
from bp_style import *

ORANGE = '#F29E4C'
PURPLE = '#B48AE5'
CODING = 'ATGGAGGAATTTTGA'
TEMPLATE = 'TACCTCCTTAAAACT'
PAIR = dict(A='U', T='A', C='G', G='C')
RNA = ''.join(PAIR[b] for b in TEMPLATE)
SHORT = 'TACGGA'
ANSWER = ''.join(PAIR[b] for b in SHORT)
BACK_TOP = 'TACGGATCCATGAAACGT'
BACK_BOTTOM = ''.join(dict(A='T', T='A', C='G', G='C')[b] for b in BACK_TOP)
BACK_RNA = 'ACGUUUCAUGG'
assert CODING.replace('T', 'U') == RNA
assert ANSWER == 'AUGCCU'
assert BACK_BOTTOM[::-1].replace('T', 'U').startswith(BACK_RNA)


def label(s, x, y, size=30, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=30):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width+.5, height=t.height+.38,
                         corner_radius=.12, stroke_color=color, stroke_width=2,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


def schematic():
    return label('schematic', 0, 3.45, 28)


class Strand(VGroup):
    """A fixed-width row, with explicit polarity even when the bases are unknown."""
    def __init__(self, seq, y, color, left="5'", right="3'", x=0,
                 step=.62, size=32, tiles=True):
        super().__init__()
        self.seq = seq
        n = len(seq)
        self.bases, self.boxes = VGroup(), VGroup()
        for i, b in enumerate(seq):
            p = np.array([x+(i-(n-1)/2)*step, y, 0])
            box = RoundedRectangle(width=step-.045, height=.72,
                                   corner_radius=.06, stroke_color=color,
                                   stroke_width=1.7, fill_color=color,
                                   fill_opacity=.10).move_to(p)
            # U is highlighted consistently, without changing the RNA concept colour.
            base = label(b, p[0], y, size, YELLOW if b == 'U' else color, True)
            self.boxes.add(box)
            self.bases.add(base)
        self.tags = VGroup(label(left, x-n*step/2-.43, y, 28),
                           label(right, x+n*step/2+.43, y, 28))
        self.add(self.boxes, self.bases, self.tags)


def duplex(opened=True, letters=True):
    top = Strand(CODING if letters else '?'*15, 2.0 if opened else .75, WHITE)
    bottom = Strand(TEMPLATE if letters else '?'*15, -1.45 if opened else -.75,
                    BLUE, "3'", "5'")
    return top, bottom


def clamp(x=-3.9, y=-.65):
    # Open geometric clamp, with the RNA track through its gap.
    body = RoundedRectangle(width=1.1, height=.65, corner_radius=.25,
                            stroke_color=TEAL, stroke_width=5,
                            fill_color=TEAL, fill_opacity=.14).move_to([x, y, 0])
    return body


def growth_frame(seq='AU'):
    top, bottom = duplex()
    rna = Strand(seq, .15, GREEN, x=-4.34+(len(seq)-1)*.31)
    enzyme = clamp(rna.boxes[-1].get_x()+.15, -.65)
    return top, bottom, rna, enzyme


def pairing_frame():
    top, bottom = duplex()
    rna = Strand(RNA, .15, GREEN)
    return top, bottom, rna


def predict_frame(answer=False):
    template = Strand(SHORT, -1.05, BLUE, "3'", "5'", step=1.12, size=42)
    rna = Strand(ANSWER if answer else '?'*6, 1.05, GREEN, step=1.12, size=42)
    arrow = Arrow([-3.3, -2.0, 0], [3.3, -2.0, 0], color=TEAL, buff=0,
                  stroke_width=6, max_tip_length_to_length_ratio=.035)
    prompt = label("Predict: write the RNA 5' to 3'", 0, -3.0, 36)
    return template, rna, arrow, prompt, schematic()


def line_path(points, color=GREEN, width=8):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        [np.array([x, y, 0]) for x, y in points])


def ribbon(x=0, y=0, width=4.0, color=GREEN):
    line = Line([x-width/2, y, 0], [x+width/2, y, 0], color=color, stroke_width=12)
    tags = VGroup(label("5'", x-width/2-.35, y, 28),
                  label("3'", x+width/2+.35, y, 28))
    return VGroup(line, tags)


def folded(x=0, y=0, color=GREEN):
    points = [(-1.6,-1.25),(-1.0,-1.25),(-1.0,.4),(-.7,1.1),(.2,1.3),
              (1.0,.85),(1.0,.2),(.4,-.1),(-.2,.2),(-.2,-1.25),(1.4,-1.25)]
    path = line_path([(x+a,y+b) for a,b in points], color)
    rungs = VGroup(*[Line([x-1,y+a,0],[x-.2,y+a,0],color=color,stroke_width=3)
                     for a in (-.95,-.65,-.35)])
    tags = VGroup(label("5'", x-1.9,y-1.25,28), label("3'",x+1.75,y-1.25,28))
    return VGroup(path,rungs,tags)


def adaptor(x=0, y=0, size=1, tooth_pitch=None):
    # A folded RNA adaptor cartoon, not a structural formula.
    p = [(-.75,-.95),(-.75,.0),(-1.15,.0),(-1.15,.6),(-.25,.6),
         (-.25,1.35),(.25,1.35),(.25,.2),(.75,.2),(.75,-.95)]
    path = line_path([(x+a*size,y+b*size) for a,b in p], ORANGE, 8)
    pitch = .45*size if tooth_pitch is None else tooth_pitch
    teeth = VGroup(*[Line([x+a,y-.95*size,0],[x+a,y-1.45*size,0],
                         color=ORANGE,stroke_width=6) for a in (-pitch,0,pitch)])
    if tooth_pitch is not None:
        teeth.add(Line([x-max(.75*size,pitch),y-.95*size,0],
                       [x+max(.75*size,pitch),y-.95*size,0],color=ORANGE,stroke_width=6))
    # The anticodon is internal: no 5'/3' end tags belong beside its teeth.
    tags = VGroup()
    bead = Circle(radius=.23*size,color=ORANGE,fill_color=ORANGE,
                  fill_opacity=1).move_to([x,y+1.65*size,0])
    return VGroup(path,teeth,tags,bead)


def ribosome(x=4.5,y=-.25,small=False):
    # Two geometric lobes leave a CLEAR horizontal channel for the message.
    w=2.9 if small else 4.8
    h=1.35 if small else 2.5
    top=RoundedRectangle(width=w,height=h,corner_radius=.55 if small else .75,
                         color=PURPLE,stroke_width=4,fill_color=PURPLE,
                         fill_opacity=.15).move_to([x,y+.95,0])
    lower_y=y-1.15 if small else y-1.85
    bottom=RoundedRectangle(width=w*.87,height=.58 if small else .65,
                            corner_radius=.25,color=PURPLE,stroke_width=4,
                            fill_color=PURPLE,fill_opacity=.15).move_to([x,lower_y,0])
    return VGroup(top,bottom)


def cell_stage(with_message=True):
    # Nuclear envelope: x=.62+.12*y², a schematic boundary with an open pore.
    arcs=VGroup()
    for lo,hi in ((-3.1,-.38),(.38,3.1)):
        ys=np.linspace(lo,hi,65)
        arcs.add(line_path([(.62+.12*v*v,v) for v in ys],WHITE,4))
    pores=VGroup(*[Line([.35,v,0],[.95,v,0],color=WHITE,stroke_width=6)
                  for v in (-.38,.38)])
    names=VGroup(label('nucleus',-3.4,3.0,30),label('cytoplasm',4.4,3.0,30))
    top=Strand('ATGGAG',1.5,WHITE,x=-3.1,step=.5,size=28)
    bottom=Strand('TACCTC',.35,BLUE,"3'","5'",x=-3.1,step=.5,size=28)
    rib=ribosome(small=True)
    world=VGroup(arcs,pores,names,top,bottom,rib)
    if with_message:
        world.add(Strand('AUGGAG',-.45,GREEN,x=4.15,step=.5,size=28))
    return world


class S00Title(TitleCard):
    TITLE = 'One Strand, One Direction'
    LESSON = 'Transcription and RNA Processing'

    def construct(self):
        stage=cell_stage(False)
        stage.remove(stage[2])  # The card itself supplies the lesson context.
        stage[0].remove(stage[0][0])  # Upper envelope arc, clear of the title.
        stage[2].shift(UP*.8)
        stage[3].shift(UP*.9)
        stage[4].shift(UP*1.4)
        title=label(self.TITLE,0,-1.65,46)
        lesson=label(self.LESSON,0,-.8,28)
        rule=Line([-1.2,-2.4,0],[1.2,-2.4,0],color=GOLD,stroke_width=4)
        self.add(stage,schematic())
        self.play(FadeIn(title),FadeIn(lesson),Create(rule),run_time=.55)
        self.wait(1.45)


class S01Question(SpokenScene):
    def construct(self):
        top,bottom=duplex(letters=False)
        enzyme=clamp(1.0,.45)
        self.add(top,bottom,enzyme,schematic())
        self.at('A gene has two DNA strands')
        self.play(Indicate(VGroup(top,bottom),scale_factor=1.025,color=TEXT),run_time=.7)
        self.at('only one into RNA')
        r=ribbon(-2.3,.25,2.6)
        self.play(FadeIn(r),run_time=.55)
        self.at('Which strand gets red')
        q=label('Which strand? Which way?',0,-2.9,40)
        arrows=VGroup(DoubleArrow([-2.7,1.16,0],[2.7,1.16,0],color=TEAL),
                      DoubleArrow([-2.7,-2.3,0],[2.7,-2.3,0],color=TEAL))
        self.play(FadeIn(q),GrowFromCenter(arrows),run_time=.6)
        self.finish()


class S02DnaRna(SpokenScene):
    def construct(self):
        left=VGroup(Strand('ATCG',1.8,WHITE,x=-3.3,step=.68),
                    Strand('TAGC',.75,BLUE,"3'","5'",x=-3.3,step=.68))
        right=Strand('AUCG',1.3,GREEN,x=3.3,step=.68)
        self.add(left,right,schematic())
        self.at('First compare the two nucleic acids')
        self.wait(.4)
        self.at('DNA forms a double helix')
        dna=label('DNA',-3.3,2.65,34,WHITE)
        d1=label('2 strands',-3.3,-.35,30)
        self.play(FadeIn(dna),FadeIn(d1),run_time=.4)
        self.at('deoxyribose sugar')
        self.play(FadeIn(label('deoxyribose',-3.3,-1.3,30)),run_time=.35)
        self.at('and thymine')
        dt=label('A, T, C, G',-3.3,-2.3,32,WHITE,True)
        self.play(FadeIn(dt),run_time=.35)
        self.at('RNA is usually')
        self.play(FadeIn(label('RNA',3.3,2.65,34,GREEN)),
                  FadeIn(label('usually 1 strand',3.3,-.35,30,GREEN)),run_time=.45)
        self.at('uses ribose sugar')
        self.play(FadeIn(label('ribose',3.3,-1.3,30,GREEN)),run_time=.35)
        self.at('uracil instead of thymine')
        letters=M('A, U, C, G',32,GREEN,t2c={'U':YELLOW}).move_to([3.3,-2.3,0])
        self.play(FadeIn(letters),Indicate(right.bases[1],color=YELLOW),run_time=.7)
        self.finish()


class S03Promoter(SpokenScene):
    def construct(self):
        top,bottom=duplex(False)
        enzyme=clamp(-4.2,2.0)
        self.add(top,bottom,schematic())
        self.at('To copy a gene')
        start=VGroup(Line([-4.8,1.2,0],[-4.8,2.65,0],color=TEAL,stroke_width=5),
                     Arrow([-4.8,2.65,0],[-3.5,2.65,0],color=TEAL,buff=0))
        self.play(Create(start),FadeIn(enzyme),run_time=.6)
        self.at('RNA polymerase lands')
        ename=label('RNA polymerase',-1.55,0,30,TEAL)
        self.play(enzyme.animate.move_to([-3.9,0,0]),FadeIn(ename),run_time=.75)
        self.at('at a promoter')
        prom=label('promoter',-2.1,2.65,30,TEAL)
        self.play(FadeIn(prom),run_time=.3)
        self.at('opens the two strands')
        ot,ob=duplex()
        # Keep the promoter marker through strand opening, clear of the top row.
        raised_start=VGroup(Line([-4.8,2.38,0],[-4.8,2.65,0],color=TEAL,stroke_width=5),
                            Arrow([-4.8,2.65,0],[-3.5,2.65,0],color=TEAL,buff=0))
        self.play(Transform(top,ot),Transform(bottom,ob),Transform(start,raised_start),
                  enzyme.animate.move_to([-3.9,-.65,0]),
                  ename.animate.move_to([-1.55,-.65,0]),run_time=.9)
        self.at('Unlike DNA polymerase')
        ghost=label('primer',0,-2.8,30).set_opacity(.6)
        strike=Line(ghost.get_left()+LEFT*.12,ghost.get_right()+RIGHT*.12,
                    color=RED,stroke_width=4)
        self.play(FadeIn(ghost),run_time=.3)
        self.play(Create(strike),run_time=.3)
        self.at('needs no primer')
        note=stamp('no primer needed',0,-2.8)
        self.play(FadeOut(ghost),FadeOut(strike),run_time=.2)
        self.play(FadeIn(note),run_time=.45)
        self.at('It joins the first two nucleotides')
        rna=Strand('AU',.15,GREEN,x=-4.03)
        self.play(LaggedStart(*[FadeIn(VGroup(rna.boxes[i],rna.bases[i]),shift=UP*.6)
                               for i in range(2)],lag_ratio=.4),run_time=1.1)
        self.play(FadeIn(rna.tags),run_time=.3)
        self.finish()


class S04Direction(SpokenScene):
    def construct(self):
        top,bottom,rna,enzyme=growth_frame()
        self.add(top,bottom,rna,enzyme,schematic())
        self.at('Every strand has a')
        self.play(Indicate(rna.tags[0],color=TEXT,scale_factor=1.2),run_time=.5)
        self.at("and a 3' end")
        self.play(Indicate(rna.tags[1],color=TEXT,scale_factor=1.2),run_time=.55)
        self.at('RNA polymerase adds each new nucleotide')
        # Identical left anchor; the 5' end never moves. Only the 3' end grows.
        for count in range(3,8):
            target=Strand(RNA[:count],.15,GREEN,x=-4.34+(count-1)*.31)
            self.play(Transform(rna,target),enzyme.animate.move_to(
                [target.boxes[-1].get_x()+.15,-.65,0]),run_time=.52)
        self.at("only to the growing 3' end")
        self.play(Indicate(rna.tags[1],color=GREEN,scale_factor=1.22),run_time=.65)
        self.at('So RNA always grows')
        arrow=Arrow([-4.8,.85,0],[.3,.85,0],color=GREEN,buff=0,stroke_width=6)
        self.play(Create(arrow),run_time=.6)
        self.play(FadeIn(label("RNA grows 5' → 3'",-2.25,1.28,32,GREEN)),run_time=.35)
        self.finish()


class S05Pairing(SpokenScene):
    def construct(self):
        top,bottom=duplex()
        rna=Strand(RNA[:7],.15,GREEN,x=-4.34+6*.31)
        enzyme=clamp(-.47,-.65)
        self.add(top,bottom,rna,enzyme,schematic())
        self.at('Because paired strands run opposite ways')
        bracket=line_path([(5.55,.15),(5.85,.15),(5.85,-1.45),(5.55,-1.45)],BLUE,3)
        leader=Line([5.65,.62,0],[5.85,.15,0],color=BLUE,stroke_width=2)
        anti=VGroup(label('antiparallel',4.95,.98,30,BLUE),bracket,leader)
        self.play(FadeIn(anti),Indicate(bottom.tags,color=BLUE),run_time=.6)
        def grow(count, *extra):
            # Same rule as s04: each new base joins only the 3' end, beside the clamp.
            target=Strand(RNA[:count],.15,GREEN,x=-4.34+(count-1)*.31)
            self.play(Transform(rna,target),enzyme.animate.move_to(
                [target.boxes[-1].get_x()+.15,-.65,0]),*extra,run_time=.4)
        self.at('polymerase reads the DNA')
        for count in range(8,11):
            grow(count)
        self.at("template strand 3' to 5'")
        template_name=label("template strand 3' → 5'",0,-2.55,32,BLUE)
        grow(11,FadeIn(template_name))
        for count in range(12,16):
            grow(count)
        self.remove(rna)
        rna=Strand(RNA,.15,GREEN)
        self.add(rna)
        # Compact pairing badges replace the temporary orientation label.
        badges=VGroup(*[label(s,x,2.85,30,mono=True)
                        for s,x in zip(('A → U','T → A','C → G','G → C'),(-4.4,-1.5,1.5,4.4))])
        badges[0].set_color(YELLOW)
        def pairs(k, d, col, rt):
            idx=[i for i,b in enumerate(TEMPLATE) if b==d]
            return [FadeIn(badges[k])]+[Indicate(m,color=col,scale_factor=1.2)
                    for i in idx for m in (bottom.bases[i],rna.bases[i])]
        self.at('DNA -I pairs with RNA -U')
        self.play(FadeOut(anti),*pairs(0,'A',YELLOW,.6),run_time=.6)
        self.at('T with I')
        self.play(*pairs(1,'T',TEXT,.5),run_time=.5)
        self.at('C with G')
        self.play(*pairs(2,'C',TEXT,.5),run_time=.5)
        self.at('and G with C')
        self.play(*pairs(3,'G',TEXT,.5),run_time=.5)
        self.finish()


class S06CodingMatch(SpokenScene):
    def construct(self):
        top,bottom,rna=pairing_frame()
        enzyme=clamp(4.5,-.65)
        self.add(top,bottom,rna,enzyme,schematic())
        self.at('Slide that RNA beside the other DNA strand')
        self.play(rna.animate.shift(UP*.8),FadeOut(enzyme),run_time=1.05)
        self.at('called the coding strand')
        self.play(FadeIn(label('coding strand',0,2.85,32,WHITE)),run_time=.4)
        self.at('Every letter matches')
        self.play(Indicate(VGroup(top.boxes,rna.boxes),color=GREEN,scale_factor=1.015),run_time=.8)
        self.at('with uracil in place of thymine')
        us=[i for i,b in enumerate(RNA) if b=='U']
        self.play(*[Indicate(rna.bases[i],color=YELLOW,scale_factor=1.25) for i in us],
                  *[Indicate(top.bases[i],color=YELLOW,scale_factor=1.25) for i in us],run_time=1)
        self.at('Think of the template as a mold')
        mould=SurroundingRectangle(bottom,buff=.17,color=BLUE,corner_radius=.08)
        mould.layout_ok={'near'}
        note=label('template = mould',0,-2.42,30,BLUE)
        self.play(Create(mould),FadeIn(note),run_time=.65)
        self.at('RNA pairs with the template')
        rule=VGroup(label('pairs with template',0,0,32,BLUE),
                    label('→ matches coding strand',0,0,32)).arrange(RIGHT,buff=.22)
        rule.move_to([0,-2.65,0])
        self.play(FadeOut(mould),FadeOut(note),run_time=.3)
        self.play(FadeIn(rule[0]),run_time=.3)
        self.at('so it matches the coding strand')
        self.play(FadeIn(rule[1]),run_time=.5)
        self.finish()


class S07Question(SpokenScene):
    def construct(self):
        template,rna,arrow,prompt,schem=predict_frame()
        self.add(template,schem)
        self.at('Try the rule on a short template strand')
        self.play(FadeIn(rna),run_time=.6)
        self.at('Polymerase reads')
        self.play(Create(arrow),run_time=.8)
        self.at('What RNA sequence does it build')
        self.play(FadeIn(prompt),run_time=.55)
        self.finish()


class S08Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.add(*predict_frame())
        self.wait(5)


class S09Reveal(SpokenScene):
    def construct(self):
        template,rna,arrow,prompt,schem=predict_frame()
        self.add(template,rna,arrow,prompt,schem)
        self.at('Pair each base in order')
        self.play(FadeOut(prompt),run_time=.25)
        target=Strand(ANSWER,1.05,GREEN,step=1.12,size=42)
        # Each shown RNA letter is computed from the aligned template letter.
        for i in range(6):
            self.play(Transform(rna.bases[i],target.bases[i]),
                      Indicate(template.boxes[i],color=TEAL,scale_factor=1.05),run_time=.5)
        self.at('That builds the matching strand shown here')
        self.play(Indicate(rna.boxes,color=GREEN,scale_factor=1.02),run_time=.7)
        self.at('Copying the template letters straight across')
        wrong=label("5'-UACGGA-3'",0,-2.55,32,TEXT,True)
        strike=Line(wrong.get_left()+LEFT*.12,wrong.get_right()+RIGHT*.12,
                    color=RED,stroke_width=5)
        strike.layout_ok='covered'
        self.play(FadeOut(arrow),FadeIn(wrong),run_time=.4)
        self.at("Skip's pairing")
        self.play(Create(strike),FadeIn(label('copies template, skips pairing',0,-3.25,28,RED)),run_time=.5)
        self.finish()


class S10Backwards(SpokenScene):
    def construct(self):
        top=Strand(BACK_TOP,1.75,TEXT,step=.53,size=30)
        bottom=Strand(BACK_BOTTOM,.35,TEXT,"3'","5'",step=.53,size=30)
        # RNA written 5'→3' aligns right-to-left with the lower DNA's 5'→3'.
        rna=Strand(BACK_RNA,-1.55,GREEN,step=.65,size=32)
        self.add(top,bottom,rna,schematic())
        self.at('Now run the rule backwards on a bare duplex')
        self.wait(.4)
        self.at('can use opposite strands')
        self.play(*[Indicate(t,color=TEXT,scale_factor=1.2)
                    for t in (*top.tags,*bottom.tags)],run_time=.65)
        self.at('Match the RNA')
        # The 11-base matching region is the RIGHT end of the lower strand.
        match=VGroup(*list(bottom.boxes)[-11:])
        self.play(LaggedStart(*[b.animate.set_stroke(WHITE,4).set_fill(WHITE,.18)
                               for b in reversed(list(match))],lag_ratio=.07),run_time=1.2)
        coding=label('coding strand',0,-.48,30,WHITE)
        self.play(FadeIn(coding),run_time=.4)
        # Show its actual 5'→3' read beside the RNA, without hiding the full duplex.
        check=label("5'-ACGTTTCATGG-3'",0,-2.55,30,WHITE,True)
        self.play(FadeIn(check),run_time=.4)
        self.at('to spot the coding strand')
        self.play(Indicate(rna.bases,color=YELLOW,scale_factor=1.06),run_time=.6)
        self.at('The other strand is the template')
        self.play(top.boxes.animate.set_stroke(BLUE),top.bases.animate.set_color(BLUE),
                  FadeIn(label('template strand',0,1.02,30,BLUE)),run_time=.6)
        self.at("and its 3' end is on the right")
        self.play(Indicate(top.tags[1],color=TEAL,scale_factor=1.25),run_time=.65)
        self.at('so polymerase moved right to left')
        arrow=Arrow([4.7,2.5,0],[-4.7,2.5,0],color=TEAL,buff=0,stroke_width=5)
        self.play(Create(arrow),
                  FadeIn(label("polymerase moves ←  (3' → 5')",0,3.0,28,TEAL)),run_time=.85)
        self.finish()


class S11ThreeRnas(SpokenScene):
    def construct(self):
        xs=np.linspace(-4.4,4.4,61)
        # A loose single strand fills the stage before it folds and pairs.
        r=VGroup(line_path([(x,1.45*np.cos(np.pi*x/4.4)) for x in xs],GREEN,12),
                 label("5'",-4.8,-1.45,28),label("3'",4.8,-1.45,28))
        self.add(r,schematic())
        self.at('Not all RNA does the same job')
        self.wait(.5)
        self.at('Because RNA is usually')
        single=label('usually one strand',0,-2.25,30,GREEN)
        self.play(Indicate(r,color=GREEN,scale_factor=1.03),FadeIn(single),run_time=.7)
        self.at('it can fold back and pair with itself')
        f=folded(0,0)
        self.play(ReplacementTransform(r,f),FadeOut(single),run_time=1.2)
        note=label('internal base pairing',0,-2.25,30,GREEN)
        self.play(FadeIn(note),run_time=.4)
        self.at('Sequence and folded shape')
        straight=ribbon(-4.5,-.2,2.4)
        trna=adaptor(0,0,.65)
        core=folded(4.5,0,PURPLE).scale(.72,about_point=[4.5,0,0])
        core.remove(core[-1])
        core.add(label("5'",3.0,-.9,28),label("3'",5.95,-.9,28))
        self.play(FadeOut(note),ReplacementTransform(f,trna),
                  FadeIn(straight),FadeIn(core),run_time=.9)
        self.play(FadeIn(label('sequence + folded shape → function',0,2.5,32)),run_time=.4)
        self.finish()


class S12Mrna(SpokenScene):
    def construct(self):
        world=cell_stage(False)
        # Leave room for persistent codon brackets and their adjacent label.
        world[5][1].move_to([4.5,-2.35,0])
        message=Strand('AUGGAG',-.45,GREEN,x=-3.1,step=.5,size=28)
        self.add(world,schematic())
        self.at('In eukaryotes')
        self.wait(.4)
        self.at('DNA stays inside the nucleus')
        self.play(Indicate(VGroup(world[3],world[4]),color=BLUE,scale_factor=1.03),run_time=.65)
        self.at('Messenger RNA carries')
        self.play(FadeIn(message),run_time=.5)
        self.at('a genes -3 base')
        codons=VGroup(*[BraceBetweenPoints([a,-1.0,0],[b,-1.0,0],direction=DOWN,
                                         color=GREEN) for a,b in ((-4.6,-3.1),(-3.1,-1.6))])
        self.play(FadeIn(codons),run_time=.45)
        packet=VGroup(message,codons)
        self.at('codons out')
        self.play(packet.animate.shift(RIGHT*3.75+UP*.42),run_time=.9)
        self.at('through a nuclear pore')
        self.play(Indicate(world[1],color=TEAL,scale_factor=1.12),
                  packet.animate.shift(RIGHT*3.5+DOWN*.42),run_time=.9)
        self.at('to ribosomes')
        pointer=Line([2.55,.17,0],[2.85,-.07,0],color=GREEN,stroke_width=2)
        self.play(FadeIn(label('mRNA',2.25,.45,32,GREEN)),Create(pointer),
                  FadeIn(label('3-base codons',4.15,-1.65,28,GREEN)),run_time=.5)
        self.finish()


class S13TrnaRrna(SpokenScene):
    def construct(self):
        rib=ribosome(1,-.4)
        # The large lobe contains the adaptor and the message with a clear rim.
        rib[0].become(RoundedRectangle(width=6.6,height=4.25,corner_radius=.75,
                                       color=PURPLE,stroke_width=4,fill_color=PURPLE,
                                       fill_opacity=.15).move_to([1,.375,0]))
        message=Strand('AUGGAG',-1.1,GREEN,x=1,step=.68,size=32)
        # The centre of the first codon is the centre of its middle (U) tile.
        codon_x=message.boxes[1].get_x()
        trna=adaptor(-3.5,.48,.8,tooth_pitch=.68)
        self.add(rib,message,trna,schematic())
        self.at('There transfer RNA folds')
        self.play(trna.animate.shift(RIGHT*(codon_x+3.5)),run_time=1)
        self.at('to carry one specific amino acid')
        aa=label('amino acid',codon_x,2.9,30,ORANGE)
        self.play(FadeIn(aa),Indicate(trna[-1],color=ORANGE,scale_factor=1.2),run_time=.65)
        self.at('matching its')
        self.play(Indicate(trna[1],color=ORANGE,scale_factor=1.2),run_time=.55)
        self.at('to an mRNA codon')
        pointer=Arrow([-3.0,-.6,0],[-.95,-.6,0],color=ORANGE,buff=0,stroke_width=4,
                      max_tip_length_to_length_ratio=.2)
        trna_leader=Line([-2.65,.55,0],[-1.05,.55,0],color=ORANGE,stroke_width=2)
        self.play(FadeIn(label('tRNA',-3.35,.55,32,ORANGE)),Create(trna_leader),
                  FadeIn(label('anticodon',-4.35,-.6,30,ORANGE)),GrowArrow(pointer),
                  Indicate(VGroup(*list(message.boxes)[:3]),color=ORANGE),run_time=.7)
        self.at('Ribosomal RNA folds with proteins')
        core=folded(2.4,.65,PURPLE).scale(.45,about_point=[2.4,.65,0])
        # Rebuild end tags at readable size after scaling the folded cartoon.
        core.remove(core[-1])
        core.add(label("5'",1.35,.09,28),label("3'",3.45,.09,28))
        proteins=VGroup(*[RoundedRectangle(width=.48,height=.5,corner_radius=.08,
                                          color=TEXT,fill_color=TEXT,fill_opacity=.25)
                         .move_to([x,1.85,0]) for x in (1.5,2.4,3.3)])
        self.play(FadeIn(core),FadeIn(proteins),run_time=.8)
        self.at('inside the ribosome')
        self.play(FadeIn(label('rRNA + proteins = ribosome',0,-3.15,30,PURPLE)),run_time=.5)
        self.at('join amino acids')
        bead=Circle(radius=.2,color=ORANGE,fill_color=ORANGE,fill_opacity=1)
        bead.next_to(trna[-1],RIGHT,buff=.13)
        join=Line(trna[-1].get_right(),bead.get_left(),color=ORANGE,stroke_width=4)
        self.play(FadeIn(bead),Create(join),run_time=.7)
        self.finish()


class S14Idea(SpokenScene):
    def construct(self):
        world=cell_stage(True)
        cytorib=world[5]
        # Leave the recap text below the cell cross-section, with clear air.
        ys=np.linspace(-1.65,-.38,50)
        world[0][0].become(line_path([(.62+.12*v*v,v) for v in ys],WHITE,4))
        # Three short, aligned rows inside the SAME nucleus; one codon is enough
        # to restate both polarity and the coding/template relationship clearly.
        self.remove(*self.mobjects)
        world.remove(world[3],world[4])
        coding=Strand('ATG',1.65,WHITE,x=-3.2,step=.66,size=32)
        template=Strand('TAC',-1.2,BLUE,"3'","5'",x=-3.2,step=.66,size=32)
        rna=Strand('AUG',.25,GREEN,x=-3.2,step=.66,size=32)
        # The clamp encloses the middle template tile, rather than floating aside.
        enzyme=clamp(-3.2,-1.2).set_height(1.0).stretch_to_fit_width(2.2)
        # Dock a one-codon adaptor inside the carried cytoplasmic ribosome.
        # Rebuild the lobe: stretching its old corners brings the rim onto tiles.
        cytorib[0].become(RoundedRectangle(width=3.6,height=3.25,corner_radius=.3,
                                          color=PURPLE,stroke_width=4,fill_color=PURPLE,
                                          fill_opacity=.15).move_to([4.15,.75,0]))
        world[-1].tags[0].shift(LEFT*.22)
        world[-1].tags[1].shift(RIGHT*.22)
        trna=adaptor(3.4,.37,.31,tooth_pitch=.5)
        self.add(world,coding,template,rna,enzyme,trna,schematic())
        self.at('One rule links the whole copying step')
        self.wait(.4)
        self.at("Polymerase reads a template 3' to 5'")
        read=Arrow([-4.1,-1.85,0],[-2.3,-1.85,0],color=BLUE,buff=0,stroke_width=5,
                   max_tip_length_to_length_ratio=.12)
        self.play(*[Indicate(t,color=BLUE,scale_factor=1.15) for t in template.tags],
                  GrowArrow(read),run_time=.7)
        self.at("and builds RNA 5' to 3'")
        build=Arrow([-4.1,-.47,0],[-2.3,-.47,0],color=GREEN,buff=0,stroke_width=5,
                    max_tip_length_to_length_ratio=.12)
        self.play(*[Indicate(t,color=GREEN,scale_factor=1.15) for t in rna.tags],
                  GrowArrow(build),run_time=.7)
        self.at('Pairing with the template')
        line1=label("pair with template (3' → 5')",0,-2.6,30,BLUE)
        self.play(FadeIn(line1),run_time=.5)
        self.at('makes RNA match the coding strand')
        self.play(FadeIn(label('→ match coding strand (U for T)',0,-3.3,30)),
                  Indicate(rna.bases[1],color=YELLOW),run_time=.7)
        self.at('ready for its job in the cell')
        self.play(Indicate(trna[-1],color=ORANGE,scale_factor=1.2),run_time=.6)
        self.finish()


class S15End(EndCard):
    LINE = 'Pair with the template; match the coding strand.'
