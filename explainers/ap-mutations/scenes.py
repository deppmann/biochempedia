"""Chapter 1: One letter, three outcomes.

House typography, chips and geometry follow ap-chi-square/scenes.py.
CHAPTERS.md is the authoritative shared colour map; script/audio are untouched.
All sequence edits and translated products below derive from the fixed coding
message. These are letter blocks and schematic cartoons, never molecules.
"""
from bp_style import *

ORANGE = '#F29E4C'
PURPLE = '#A47CCB'
BASE = 'AUG GCU UGG AAA CCU GAC UAG'.split()
AMINO = dict(AUG='Met', GCU='Ala', GCC='Ala', ACU='Thr', UGG='Trp',
             AAA='Lys', CCU='Pro', GAC='Asp', UAG='STOP', UGA='STOP',
             GGC='Gly', UUG='Leu', GAA='Glu', ACC='Thr')
XS = np.arange(7) * 1.6 - 4.8
Y_RNA, Y_PROTEIN = 1.55, -1.05


def label(s, x=0, y=0, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def stamp(s, x=0, y=-2.65, color=TEXT, size=30):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width+.45, height=t.height+.34,
                         corner_radius=.12, stroke_color=color, stroke_width=2.5,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


def translated(codons):
    chain = []
    for c in codons:
        chain.append(AMINO[c])
        if chain[-1] == 'STOP':
            break
    return chain


def triplet(word, x, y=Y_RNA, color=WHITE, frame=True):
    letters = VGroup(*[label(c, x+(j-1)*.32, y, 34, color, True)
                       for j, c in enumerate(word)])
    border = RoundedRectangle(width=1.34, height=1.45, corner_radius=.1,
                              color=TEAL, stroke_width=2.5,
                              fill_color=TEAL, fill_opacity=.035).move_to([x,y,0])
    if not frame:
        border.set_opacity(0)
    return VGroup(border, letters)


def aa(name, x, y=Y_PROTEIN, color=WHITE):
    t = label(name, x, y, 28 if name == 'STOP' else 30, color)
    r = RoundedRectangle(width=1.34, height=1.3, corner_radius=.18,
                         stroke_color=color, stroke_width=2.5,
                         fill_color=color, fill_opacity=.08).move_to(t)
    return VGroup(r, t)


def cursor(x=XS[0]):
    # A reading cursor, not a molecular ribosome drawing.
    return VGroup(Line([x-.64,.67,0],[x+.64,.67,0],color=TEAL,stroke_width=6),
                  Triangle(color=TEAL,fill_opacity=1,stroke_width=0)
                  .scale(.10).rotate(PI).move_to([x,.40,0]))


class Bench:
    def __init__(self, codons=BASE, colors=None, chain_colors=None):
        colors = colors or {}
        chain_colors = chain_colors or {}
        self.codons = list(codons)
        self.rna = VGroup(*[triplet(c, XS[i], color=colors.get(i, WHITE))
                             for i,c in enumerate(codons)])
        names = translated(codons)
        self.protein = VGroup(*[aa(a, XS[i], color=chain_colors.get(i, WHITE))
                                 for i,a in enumerate(names)])
        self.links = VGroup(*[Line([XS[i]+.67,Y_PROTEIN,0],
                                  [XS[i+1]-.67,Y_PROTEIN,0],color=WHITE,stroke_width=3)
                                for i in range(len(names)-2)])
        self.names = VGroup(label('mRNA', -5.4, 2.62, 28),
                            label('protein', -5.25, -.08, 28),
                            label('schematic', 5.25, -1.99, 22),
                            label("5′", -6.08, Y_RNA, 24, WHITE),
                            label("3′", 6.08, Y_RNA, 24, WHITE))
        self.all = VGroup(self.rna, self.protein, self.links, self.names)


def result(kind):
    return {'silent':stamp('point mutation → silent',color=GREEN),
            'missense':stamp('1-base swap → missense',color=GOLD),
            'nonsense':stamp('1-base swap → nonsense',color=RED),
            'frameshift':stamp('+1 base → frameshift',color=ORANGE)}[kind]


def question_frame():
    b = Bench()
    # Retain a full three-base hole; do not reveal downstream grouping.
    b.rna[1].set_opacity(0)
    for i,c in enumerate(b.rna[2:]):
        c[0].set_opacity(0)
        c[1].set_opacity(.45)
        for j,letter in enumerate(c[1]):
            letter.move_to([-1.92+(i*3+j)*.42,Y_RNA,0])
    for i in range(1,7):
        b.protein[i].become(aa('?', XS[i]))
    q = label('Delete three bases.\nDoes the frame shift?', 0,-2.73,38)
    return b, q


def analog(words=('THE','CAT','ATE','THE','RAT')):
    xs = np.linspace(-4.4,4.4,5)
    group=VGroup(*[triplet(w,x,y=.65,color=WHITE) for x,w in zip(xs,words)])
    for item in group:
        item[0].stretch_to_fit_height(2.25)
    return group


def compact_sequence(y=2.45):
    # Rebuild text at its final size rather than shrinking type below 22 pt.
    return VGroup(*[triplet(c, x, y) for c,x in zip(BASE,XS)])


def rails(y=.55, x0=-5.5, x1=5.5, half_gap=.9):
    band=Polygon([x0,y-half_gap,0],[x1,y-half_gap,0],
                 [x1,y+half_gap,0],[x0,y+half_gap,0],
                 stroke_width=0,fill_color=WHITE,fill_opacity=.035)
    return VGroup(band,Line([x0,y+half_gap,0],[x1,y+half_gap,0],color=WHITE,stroke_width=4),
                  Line([x0,y-half_gap,0],[x1,y-half_gap,0],color=WHITE,stroke_width=4))


def error_block(x,y=.55,color=ORANGE,height=2.0):
    return Rectangle(width=.50,height=height,color=color,fill_color=color,
                     fill_opacity=.5,stroke_width=3).move_to([x,y,0])


def mouse(x,y):
    fur = '#242831'
    body = Ellipse(width=1.52,height=.83,stroke_color='#444955',stroke_width=2,
                   fill_color=fur,fill_opacity=1).move_to([x,y,0])
    head = Circle(.34,stroke_color='#444955',stroke_width=2,
                  fill_color=fur,fill_opacity=1).move_to([x+.65,y+.12,0])
    ear = Circle(.19,color='#444955',fill_color=fur,fill_opacity=1).move_to([x+.53,y+.45,0])
    tail = Line([x-.7,y,0],[x-1.2,y+.35,0],color='#444955',stroke_width=5)
    eye = Dot([x+.78,y+.2,0],radius=.035,color=TEXT)
    feet = VGroup(*[Line([x+dx,y-.32,0],[x+dx+.18,y-.5,0],color='#444955',stroke_width=5)
                    for dx in [-.4,.35]])
    return VGroup(tail,feet,body,head,ear,eye)


def habitat():
    panels = VGroup(RoundedRectangle(width=5.8,height=3.6,corner_radius=.2,
                        color='#C9BDA1',fill_color='#C9BDA1',fill_opacity=1),
                    RoundedRectangle(width=5.8,height=3.6,corner_radius=.2,
                        color='#2D313A',fill_color='#2D313A',fill_opacity=1))
    panels[0].move_to([-3.05,-.32,0]); panels[1].move_to([3.05,-.32,0])
    mice = VGroup(mouse(-3.05,-.25),mouse(3.05,-.25))
    names = VGroup(label('pale rock',-3.05,1.07,32,BG),label('dark lava',3.05,1.07,32),
                   label('illustrative, schematic',0,-2.48,24))
    return panels,mice,names


def habitat_rings():
    return VGroup(Ellipse(width=2.65,height=1.65,color=RED,stroke_width=5).move_to([-3.05,-.3,0]),
                  Ellipse(width=2.65,height=1.65,color=GREEN,stroke_width=5).move_to([3.05,-.3,0]))


class S00Title(TitleCard):
    TITLE = 'One letter, three outcomes'
    LESSON = 'Mutations and New Variation'

    def construct(self):
        b=Bench()
        # Title lives above the two carried strips; the protein is already alive.
        title=label(self.TITLE,0,3.35,40,TEXT)
        lesson=label(self.LESSON,0,-2.65,26)
        c=cursor()
        self.add(b.all,c,title,lesson)
        self.play(c.animate.shift(RIGHT*1.6),run_time=1.6,rate_func=smooth)
        self.wait(max(.01,self.narration_s-self.elapsed()))


class S01Question(SpokenScene):
    def construct(self):
        b=Bench(); c=cursor(XS[1]); self.add(b.all,c)
        self.at('Change one letter')
        self.play(Indicate(b.rna[1][1][2],color=TEAL,scale_factor=1.4),run_time=.7)
        self.at('What happens to the protein')
        q=label('Change one letter. What happens?',0,-2.8,36)
        self.play(FadeIn(q),run_time=.45)
        # Three previews share one reserved row between the strips.
        ghosts=VGroup()
        for name,x,col,count in [('unchanged',-3.9,GREEN,6),('one swap',0,GOLD,6),('cut short',3.9,RED,2)]:
            blocks=VGroup(*[RoundedRectangle(width=.35,height=.28,corner_radius=.04,
                         color=col if name!='one swap' or j==1 else WHITE,
                         stroke_width=2,fill_opacity=.05).move_to([x+(j-2.5)*.4,.20,0])
                         for j in range(count)])
            ghosts.add(VGroup(blocks,label(name,x,-.18,22,col)))
        self.remove(b.names[1])
        self.at('leave it untouched')
        self.play(FadeIn(ghosts[0]),FadeOut(c),Indicate(b.protein,color=GREEN,scale_factor=1.025),run_time=.5)
        self.at('swap a piece')
        self.play(FadeIn(ghosts[1]),Indicate(b.protein[1],color=GOLD),run_time=.45)
        self.at('cut it short')
        self.play(FadeIn(ghosts[2]),b.protein[3:].animate.set_opacity(.2),run_time=.45)
        self.finish()


class S02Codons(SpokenScene):
    def construct(self):
        # Letter blocks occupy the same upper workbench positions throughout.
        a=analog(); letters=VGroup(*[x[1] for x in a]); frames=VGroup(*[x[0] for x in a])
        compact=M('THECATATETHERAT',40,WHITE).move_to([0,.65,0])
        b=Bench(); self.add(b.all)
        self.at('Ribosomes')
        self.play(FadeOut(b.all),run_time=.25)
        self.play(FadeIn(compact),run_time=.35)
        self.at('codons')
        self.play(ReplacementTransform(compact,letters),Create(frames),run_time=.8)
        c=cursor(-4.4).shift(DOWN*1.55); self.add(c)
        header=label('3-base triplets',0,3.1,38,TEAL)
        self.play(FadeIn(header),run_time=.3)
        self.at('triplets')
        self.play(c.animate.move_to(cursor(-2.2).shift(DOWN*1.55)),run_time=.65)
        self.at('Grouping bases')
        self.play(c.animate.move_to(cursor(0).shift(DOWN*1.55)),run_time=.65)
        tag=label('reading frame: 3-letter blocks',0,-1.75,32,TEAL)
        self.at('sets the reading frame')
        self.play(FadeIn(tag),run_time=.45)
        self.at('Think of')
        self.play(c.animate.move_to(cursor(2.2).shift(DOWN*1.55)),run_time=.6)
        schem=label('schematic',0,-2.65,24)
        self.add(schem)
        self.at('Swapping one letter')
        self.play(Transform(a[1][1][0],label('B',-2.2-.32,.65,34,GOLD,True)),run_time=.6)
        self.at('at most one word')
        self.play(Indicate(a[1],color=GOLD,scale_factor=1.08),run_time=.65)
        self.finish()


class S03Worked(SpokenScene):
    def construct(self):
        old=analog(('THE','BAT','ATE','THE','RAT')); self.add(old)
        b=Bench(); c=cursor()
        self.at('Follow this worked message')
        self.play(ReplacementTransform(old,b.rna),FadeIn(b.names),FadeIn(c),run_time=.8)
        flanks=VGroup(label("5′-GCC",-5.2,2.62,22,GREY),label("CC-3′",5.35,2.62,22,GREY))
        self.remove(b.names[0],b.names[3],b.names[4]); self.add(flanks)
        self.at('from its start codon')
        self.play(Indicate(b.rna[0],color=TEAL),run_time=.6)
        self.at('to its stop')
        self.play(Indicate(b.rna[6],color=TEAL),run_time=.6)
        self.at('Each codon before the stop')
        for i in range(7):
            self.play(c.animate.move_to(cursor(XS[i])),FadeIn(b.protein[i],shift=DOWN*.12),run_time=.38)
            if i and i<6: self.add(b.links[i-1])
        self.at('building a short chain')
        self.play(Indicate(b.protein,color=WHITE,scale_factor=1.025),run_time=.6)
        self.at('Classify every mutation twice')
        header=VGroup(label('1. DNA edit',-2.7,3.28,28),label('2. Protein effect',2.7,3.28,28))
        self.play(FadeIn(header),run_time=.6)
        self.at('DNA edit')
        self.play(Indicate(header[0],color=TEXT),run_time=.45)
        self.at('protein effect')
        self.play(Indicate(header[1],color=TEXT),run_time=.45)
        self.finish()


class S04Silent(SpokenScene):
    def construct(self):
        b=Bench(); c=cursor(XS[1]); self.add(b.all,c)
        self.at('First')
        self.play(Transform(b.rna[1][1][2],label('C',XS[1]+.32,Y_RNA,34,GREEN,True)),run_time=.6)
        self.at('swapping one base')
        self.play(Indicate(b.rna[1][1][2],color=GREEN),run_time=.65)
        self.at('Both triplets')
        compare=label('GCU → GCC',0,3.3,34,GREEN,True)
        self.play(FadeIn(compare),run_time=.5)
        self.at('the same amino acid')
        self.play(Indicate(b.protein[1],color=GREEN),run_time=.65)
        self.at('chain stays identical')
        self.play(Indicate(b.protein,color=GREEN,scale_factor=1.025),run_time=.65)
        self.at('That is a silent mutation')
        self.play(FadeIn(result('silent')),run_time=.5)
        self.at('altered splicing or stability')
        self.play(ReplacementTransform(compare,label('protein amount may still vary',0,3.3,30)),run_time=.6)
        self.finish()


class S05Missense(SpokenScene):
    def construct(self):
        b=Bench(); self.add(b.all)
        self.at('Now')
        c=cursor(XS[1]); self.add(c)
        self.play(Transform(b.rna[1][1][0],label('A',XS[1]-.32,Y_RNA,34,GOLD,True)),run_time=.6)
        self.at('One amino acid changes')
        self.play(Transform(b.protein[1],aa('Thr',XS[1],color=GOLD)),run_time=.7)
        self.at('the rest of the chain stays aligned')
        self.play(c.animate.move_to(cursor(XS[5])),run_time=1.0)
        self.at('That is a missense mutation')
        self.play(FadeIn(result('missense')),run_time=.5)
        self.at('effects ranging')
        self.play(FadeIn(label('effect: none to severe',0,3.3,30)),run_time=.5)
        self.finish()


class S06Nonsense(SpokenScene):
    def construct(self):
        b=Bench(); c=cursor(XS[2]); self.add(b.all,c)
        self.at('Next')
        self.play(Transform(b.rna[2][1][2],label('A',XS[2]+.32,Y_RNA,34,RED,True)),run_time=.6)
        self.at('an early stop codon')
        self.play(b.rna[2][0].animate.set_color(RED),run_time=.5)
        self.at('Translation halts right there')
        stop=aa('STOP',XS[2],color=RED)
        self.play(Transform(b.protein[2],stop),FadeOut(b.protein[3:]),FadeOut(b.links[1:]),run_time=.7)
        self.at('a shortened chain')
        bar=Line([XS[2]+.82,-1.7,0],[XS[2]+.82,-.4,0],color=RED,stroke_width=7)
        self.play(Create(bar),run_time=.5)
        self.at('That is a nonsense mutation')
        self.play(FadeIn(result('nonsense')),run_time=.5)
        self.at('usually loses function')
        self.play(FadeIn(label('usually loses function',0,3.3,30)),run_time=.5)
        self.finish()


class S07Frameshift(SpokenScene):
    def construct(self):
        b=Bench(); self.add(b.all)
        self.at('What if a base is added')
        inserted=label('G',XS[1]-.32,2.8,36,ORANGE,True)
        self.play(FadeIn(inserted,shift=DOWN*.15),run_time=.6)
        self.at('Insert one base')
        # Individual letters shift by one slot while the original frames stay fixed.
        oldletters=VGroup(*[letter for cod in b.rna[1:] for letter in cod[1]])
        targets=[]
        for i in range(1,7):
            for j in range(3): targets.append(np.array([XS[i]+(j-1)*.32,Y_RNA,0]))
        # Use an open lower lane before landing; letters never pass through neighbors.
        self.play(*[m.animate.shift(DOWN*.4) for m in oldletters],run_time=.2)
        self.play(*[m.animate.set_x(p[0]) for m,p in zip(oldletters[:-1],targets[1:])],
                  FadeOut(oldletters[-1]),run_time=.35)
        self.play(inserted.animate.move_to(targets[0]),
                  *[m.animate.set_y(Y_RNA) for m in oldletters[:-1]],run_time=.3)
        self.at('Every triplet downstream regroups')
        # Insertion is calculated from the baseline sequence, including trailing bases.
        message=''.join(BASE)+'CC'
        shifted=message[:3]+'G'+message[3:]
        codons=[shifted[i:i+3] for i in range(0,len(shifted)-2,3)][:6]
        new=Bench(codons,colors={i:ORANGE for i in range(1,6)},
                  chain_colors={i:ORANGE for i in range(1,6)})
        self.remove(inserted)
        self.play(Transform(b.rna,new.rna),Transform(b.protein,new.protein),
                  Transform(b.links,new.links),run_time=1)
        self.at('here hits an early stop')
        self.play(Indicate(b.rna[5],color=RED),run_time=.6)
        self.at('That shift is a frameshift mutation')
        self.play(FadeIn(result('frameshift')),
                  FadeIn(label('THE GCA TAT ETH ERA T',0,3.3,28,ORANGE,True)),run_time=.6)
        self.finish()


class S08PredictQ(SpokenScene):
    def construct(self):
        b=Bench(); self.add(b.all)
        self.at('Now reset to the original message')
        self.play(Indicate(b.rna,color=WHITE,scale_factor=1.02),run_time=.6)
        self.at('Delete all three bases')
        self.play(b.rna[1].animate.shift(UP*.8).set_opacity(0),run_time=.7)
        target,q=question_frame()
        self.play(Transform(b.all,target.all),run_time=.6)
        self.at('Does the reading frame shift')
        self.play(FadeIn(q),run_time=.5)
        self.finish()


class S09Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        b,q=question_frame(); self.add(b.all,q)
        clock=Circle(radius=.45,color=TEAL,stroke_width=6).move_to([5.9,3.2,0]).rotate(PI/2)
        self.add(clock)
        self.play(Uncreate(clock),run_time=5,rate_func=linear)


class S10Reveal(SpokenScene):
    def construct(self):
        b,q=question_frame(); self.add(b.all,q)
        self.at('Now')
        self.play(FadeOut(q),run_time=.35)
        codons=BASE[:1]+BASE[2:]
        new=Bench(codons)
        self.at('removing one whole triplet')
        self.play(Transform(b.rna,new.rna),Transform(b.protein,new.protein),
                  Transform(b.links,new.links),run_time=.9)
        self.at('drops a single amino acid')
        mirror=label('THE ATE THE RAT',0,3.3,30,WHITE,True)
        self.play(FadeIn(mirror),run_time=.45)
        self.at('leaves every later codon in step')
        c=cursor(XS[1]); self.add(c)
        self.play(c.animate.move_to(cursor(XS[5])),run_time=1)
        self.at('Insertions or deletions')
        badge=stamp('multiple of 3 → frame kept',color=TEAL)
        self.play(FadeIn(badge),run_time=.5)
        self.at('only when the count is not divisible by three')
        self.play(ReplacementTransform(mirror,label('other counts → frame shifts',0,3.3,30,ORANGE)),run_time=.5)
        self.at('across two codons')
        self.play(FadeOut(c),FadeOut(badge),run_time=.3)
        # Real boundary example: GCU|UGG -> delete CU|U -> GGG (start codon untouched).
        example=VGroup(label('G[CU | U]GG → GGG',0,-2.45,32,ORANGE,True),
                       label('join can change',0,-3.2,28))
        self.play(FadeIn(example),run_time=.5)
        self.finish()


class S11IdeaMid(SpokenScene):
    def construct(self):
        b=Bench(BASE[:1]+BASE[2:]); self.add(b.all)
        rail=compact_sequence(2.35)
        self.at('Here is the guiding idea')
        self.play(FadeOut(b.all),FadeIn(rail),run_time=.7)
        p1=stamp('random DNA\nchange',-4.2,-1.05,ORANGE,32)
        p2=stamp('protein product',0,-1.05,TEAL,30)
        p3=stamp('environment',4.2,-1.05,TEXT,30)
        p3[1].set_color_by_gradient(GREEN,RED)
        for box in [p1[0],p2[0],p3[0]]: box.stretch_to_fit_height(1.4)
        arrows=VGroup(Arrow([-2.50,-1.05,0],[-1.86,-1.05,0],buff=0,color=TEXT),
                      Arrow([1.86,-1.05,0],[2.60,-1.05,0],buff=0,color=TEXT))
        self.at('A mutation is a random')
        self.play(FadeIn(p1),run_time=.6)
        self.at('heritable change in DNA')
        note=label('heritable',-4.2,.15,30)
        self.play(FadeIn(note),run_time=.5)
        self.at('not a response to need')
        self.play(Indicate(p1,color=ORANGE,scale_factor=1.03),run_time=.6)
        self.at('Its effect depends on the protein')
        self.play(GrowArrow(arrows[0]),FadeIn(p2),run_time=.55)
        self.at('and the place')
        self.play(GrowArrow(arrows[1]),FadeIn(p3),run_time=.55)
        self.finish()


class S12Causes(SpokenScene):
    def construct(self):
        ref=compact_sequence(2.35); self.add(ref)
        rail=rails(); self.add(label('schematic',5.25,-3.2,24))
        self.at('Where do these DNA edits come from')
        self.play(FadeOut(ref),Create(rail),run_time=.7)
        self.add(label('DNA',-5.4,2.0,32))
        copy=Rectangle(width=.75,height=2.2,color=ORANGE,stroke_width=4).move_to([-4.7,.55,0])
        err=error_block(-2.4)
        self.at('Some arise internally')
        self.play(Create(copy),run_time=.4)
        self.play(copy.animate.move_to([-2.4,.55,0]),run_time=.65)
        self.add(err)
        self.at('slips during DNA copying or repair')
        cause=label('copying / repair slip',0,2.7,34,ORANGE)
        self.play(FadeIn(cause),FadeOut(copy),run_time=.5)
        self.at('Others come from external mutagens')
        self.play(FadeOut(cause),run_time=.4)
        rays=VGroup(*[Arrow([x+.45,2.5,0],[x,.95,0],color=RED,buff=.05,stroke_width=5)
                       for x in [0,1.1]])
        hit=error_block(.6,color=RED)
        self.play(GrowArrow(rays[0]),GrowArrow(rays[1]),run_time=.6)
        self.add(hit)
        self.at('radiation')
        cause=label('UV / X-rays',0,3.25,34,RED)
        self.play(FadeIn(cause),run_time=.4)
        self.at('reactive chemicals')
        self.play(FadeOut(cause),FadeOut(rays),run_time=.3)
        drop=VGroup(Triangle(color=RED,fill_opacity=.4).scale(.25),
                    Circle(.25,color=RED,fill_opacity=.4).shift(DOWN*.2)).move_to([3.8,2,0])
        self.play(FadeIn(drop),run_time=.3)
        cause=label('reactive chemicals',0,2.7,34,RED)
        self.play(drop.animate.move_to([3.8,.55,0]),FadeIn(cause),run_time=.5)
        hit2=error_block(3.8,color=RED)
        self.play(FadeIn(hit2),FadeOut(drop),run_time=.4)
        self.at('Damage becomes a mutation')
        self.play(ReplacementTransform(cause,label('damage → heritable change?',0,2.7,32)),run_time=.4)
        self.at('only if copying or repair')
        self.play(FadeOut(hit),FadeOut(hit2),run_time=.5)
        repaired=label('repaired',2.2,1.95,30,WHITE)
        self.play(FadeIn(repaired),run_time=.4)
        daughter=rails(y=-1.75,half_gap=.6)
        self.play(Create(daughter),run_time=.5)
        arrow=Arrow([-2.4,-.65,0],[-2.4,-1.05,0],buff=.06,color=ORANGE)
        self.at('heritable sequence change')
        self.play(GrowArrow(arrow),TransformFromCopy(err,error_block(-2.4,-1.75,height=1.4)),
                  FadeIn(label('heritable change',1.5,-2.75,32,ORANGE)),run_time=.7)
        self.finish()


class S13Environment(SpokenScene):
    def construct(self):
        panels,mice,names=habitat(); dna=stamp('DNA change',4.9,2.6,ORANGE,26)
        self.add(dna)
        self.at('Finally')
        self.play(FadeIn(panels),FadeIn(mice),run_time=.9)
        self.at('Rock pocket mice')
        self.play(FadeIn(label('rock pocket mice',-2.8,2.6,32)),FadeIn(names),run_time=.6)
        rings=habitat_rings()
        self.at('harm a mouse on pale rock')
        self.play(Create(rings[0]),FadeIn(stamp('harmful here',-3.05,-1.55,RED,28)),run_time=.6)
        bird=VGroup(Polygon([-1.0,0,0],[-.25,-.12,0],[0,-.42,0],[.25,-.12,0],[1,0,0],
                            [0,-.05,0],stroke_width=0,fill_color=BG,fill_opacity=.45))
        bird.move_to([-4.9,.6,0])
        self.at('predators spot it easily')
        self.play(FadeIn(bird),run_time=.3)
        self.play(bird.animate.shift(RIGHT*2.5),run_time=.9)
        self.play(FadeOut(bird),run_time=.25)
        self.at('On dark lava')
        self.play(Create(rings[1]),run_time=.6)
        self.at('hide it and improve survival')
        self.play(FadeIn(stamp('helpful here',3.05,-1.55,GREEN,28)),run_time=.6)
        self.finish()


class S14Close(SpokenScene):
    def construct(self):
        panels,mice,names=habitat(); rings=habitat_rings()
        # Habitat drawing shrinks; labels are rebuilt at a readable final size.
        drawing=VGroup(panels,mice,rings).scale(.62).move_to([0,-.28,0])
        rail=compact_sequence(2.6)
        # Legend chips sit between strip and habitat, not over any one codon.
        tags=VGroup(*[stamp(s,x,1.3,col,28) for s,x,col in
                     [('silent',-4.6,GREEN),('missense',-1.55,GOLD),
                      ('nonsense',1.55,RED),('frameshift',4.6,ORANGE)]])
        self.add(rail,tags,drawing,label('illustrative, schematic',0,-1.62,22))
        self.at('Not all mutations are harmful')
        self.play(Indicate(drawing,color=WHITE,scale_factor=1.02),run_time=.6)
        badges=VGroup(stamp('neutral',-3.7,-2.4,WHITE,30),
                      stamp('harmful',0,-2.4,RED,30),stamp('helpful',3.7,-2.4,GREEN,30))
        self.at('Many are neutral')
        self.play(FadeIn(badges[0]),run_time=.5)
        self.at('some harm function')
        self.play(FadeIn(badges[1]),run_time=.5)
        self.at('a few help')
        self.play(FadeIn(badges[2]),run_time=.5)
        self.at('A DNA change can alter the product')
        self.play(Indicate(rail,color=TEAL,scale_factor=1.02),run_time=.7)
        self.at('the environment decides')
        line=label('The change, its product,\nand the place decide.',0,-3.24,28)
        self.play(FadeIn(line),run_time=.6)
        self.finish()


class S15End(EndCard):
    LINE = 'The change, its product, and the place decide.'
