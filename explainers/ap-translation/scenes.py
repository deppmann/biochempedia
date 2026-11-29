"""Reading in threes: chapter 1.

House label/stamp/Plot conventions follow ap-chi-square/scenes.py.
The colour map is already recorded in CHAPTERS.md. Quantitative heights derive
from 4**n and the lesson's four simulated counts. All biology is schematic.
The 64-cell dictionary uses UCAG lexicographic order; detailed lookups are
shown separately at readable size. No molecular structures or LaTeX.
"""
from itertools import product
from bp_style import *

ORANGE = "#F29E4C"
PURPLE = "#B58CE8"
LESSON = "Translation, the Genetic Code and Retroviruses"
SEQ = 'GCCAUGGCUUGGAAACCUGACUAGCC'
CODONS = [''.join(p) for p in product('UCAG', repeat=3)]
AA = ('FFLLSSSSYY**CC*W' 'LLLLPPPPHHQQRRRR'
      'IIIMTTTTNNKKSSRR' 'VVVVAAAADDEEGGGG')
CODE = dict(zip(CODONS, AA))
NAMES = dict(zip('FL SYCWPHQRIMTNK VAD EG'.replace(' ', ''),
                 ['Phe','Leu','Ser','Tyr','Cys','Trp','Pro','His','Gln','Arg',
                  'Ile','Met','Thr','Asn','Lys','Val','Ala','Asp','Glu','Gly']))
# Explicit, readable chains; checked against CODE below.
CHAINS = [['Met','Ala','Trp','Lys','Pro','Asp'],
          ['Pro','Trp','Leu','Gly','Asn','Leu','Thr','Ser'],
          ['His','Gly','Leu','Glu','Thr']]


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color, line_spacing=.8)).move_to([x,y,0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s,x,y,size,color)
    box = RoundedRectangle(width=t.width+.4,height=t.height+.3,
                           corner_radius=.12,color=color,fill_color=BG,fill_opacity=1)
    return VGroup(box.move_to(t),t)


class Plot:
    """Reference film's affine data-to-scene plot helper."""
    def __init__(self, box, xr, yr, xticks=(), yticks=()):
        self.x0,self.x1,self.y0,self.y1=box
        self.xr,self.yr=xr,yr
        self.parts=VGroup(Line(self.pt(xr[0],yr[0]),self.pt(xr[1],yr[0]),color=GREY),
                          Line(self.pt(xr[0],yr[0]),self.pt(xr[0],yr[1]),color=GREY))
        for v,s in xticks:
            p=self.pt(v,yr[0]); self.parts.add(label(s,p[0],p[1]-.4,24))
        for v,s in yticks:
            p=self.pt(xr[0],v); self.parts.add(label(s,p[0]-.48,p[1],24))
    def pt(self,x,y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0),0])


def schematic():
    return label('schematic',-5.45,-3.42,22)


def codex():
    x,y,side=4.55,.55,3.05
    frame=RoundedRectangle(width=3.35,height=3.35,corner_radius=.12,color=GOLD,
                           fill_color=BG,fill_opacity=1).move_to([x,y,0])
    cells=VGroup()
    for i,c in enumerate(CODONS):
        col=RED if CODE[c]=='*' else GREEN if c=='AUG' else GOLD
        cells.add(Rectangle(width=side/8*.84,height=side/8*.84,stroke_width=0,
                           fill_color=col,fill_opacity=.55).move_to(
                    [x-side/2+(i%8+.5)*side/8,y+side/2-(i//8+.5)*side/8,0]))
    return VGroup(frame,cells,label('codon chart',x,2.63,28),
                  label('64 codons',x,-1.6,26))


def highlight(chart, codons, color=GOLD):
    return VGroup(*[SurroundingRectangle(chart[1][CODONS.index(c)],buff=.025,
                                          color=color,stroke_width=3) for c in codons])


def rna(seq=SEQ,y=-.55,start=3,stop=True,dx=.292):
    """Fixed carried geometry: 26 bases, with readable individual letters."""
    x0=-5.72
    rail=Line([x0-.25,y-.33,0],[x0+dx*(len(seq)-1)+.25,y-.33,0],color=TEAL,stroke_width=6)
    letters=VGroup()
    for i,b in enumerate(seq):
        col=GREEN if start is not None and start<=i<start+3 else RED if stop and seq[i:i+3]=='UAG' else TEAL
        if stop and 21<=i<24 and seq==SEQ: col=RED
        letters.add(label(b,x0+i*dx,y,32 if len(seq)<=15 else 26,col,True))
    ends=VGroup(label("5'",x0-.53,y-.05,24,TEAL),label("3'",x0+dx*(len(seq)-1)+.55,y-.05,24,TEAL))
    band=Rectangle(width=dx*(len(seq)-1)+.5,height=.65,stroke_width=0,fill_color=TEAL,fill_opacity=.08).move_to([x0+dx*(len(seq)-1)/2,y,0])
    return VGroup(VGroup(band,rail),letters,ends)


def brackets(start=3,y=-.55,end=24,color=GREEN,dx=.292):
    g=VGroup(); x0=-5.72
    for i in range(start,end-2,3):
        xl=x0+(i-.43)*dx; xr=x0+(i+2.43)*dx; yy=y-.6
        g.add(VGroup(Line([xl,yy+.12,0],[xl,yy,0],color=color,stroke_width=3),
                     Line([xl,yy,0],[xr,yy,0],color=color,stroke_width=3),
                     Line([xr,yy,0],[xr,yy+.12,0],color=color,stroke_width=3)))
    return g


def beads(names=CHAINS[0],y=1.85,x=-5.35,dx=1.2,r=.43,size=24):
    g=VGroup()
    for i,name in enumerate(names):
        circle=Circle(radius=r,color=ORANGE,fill_color=ORANGE,fill_opacity=.13).move_to([x+i*dx,y,0])
        g.add(VGroup(circle,label(name,x+i*dx,y,size,ORANGE)))
    return g


def links(chain):
    g=VGroup()
    for a,b in zip(chain,chain[1:]):
        ca,cb=a[0].get_center(),b[0].get_center()
        direction=(cb-ca)/np.linalg.norm(cb-ca)
        g.add(Line(ca+direction*a[0].width/2,cb-direction*b[0].width/2,color=ORANGE,stroke_width=5))
    return g


def ribosome(x=-4.55,y=-.55):
    # Two broad, translucent cartoons; text always sits outside the outlines.
    return VGroup(Ellipse(width=2.1,height=1.35,color=WHITE,fill_color=WHITE,fill_opacity=.05).move_to([x,y+.95,0]),
                  Ellipse(width=1.8,height=.55,color=WHITE,fill_color=WHITE,fill_opacity=.05).move_to([x,y-.9,0]))


def adaptor(x=-4.55,y=.7):
    shape=Polygon([x-.28,y+.65,0],[x+.28,y+.65,0],[x+.28,y-.2,0],
                  [x+.49,y-.2,0],[x+.49,y-.5,0],[x-.49,y-.5,0],
                  [x-.49,y-.2,0],[x-.28,y-.2,0],color=GOLD,fill_color=GOLD,fill_opacity=.12)
    return VGroup(shape)


def world(chain=False):
    g=VGroup(rna(),brackets(),codex(),schematic())
    if chain: g.add(beads(),links(beads()))
    return g


def prediction():
    # Starting at base 2 is the requested alternative grouping, not a new AUG.
    r=rna(start=None,stop=False); b=brackets(1,end=25)
    holes=VGroup(*[VGroup(DashedVMobject(Circle(radius=.4,color=ORANGE),num_dashes=14).move_to([x,1.6,0]),
                          label('?',x,1.6,28,ORANGE)) for x in [-5.3,-4.35,-3.4,-2.45,-1.5,-.55,.4,1.35]])
    q=label('Predict: read from base 2.\nSame protein?',-2.1,-2.45,36)
    return VGroup(r,b,codex(),schematic(),holes,q,label('base 2',-5.05,.25,24,GREEN))


class S00Title(TitleCard):
    TITLE='Reading in threes'
    LESSON=LESSON
    def finish(self):
        # This opening has a strict two-second limit, with no narration tail.
        remaining=self.narration_s-self.elapsed()
        if remaining>0: self.wait(remaining)

    def construct(self):
        track=rna().set_opacity(.35); rib=ribosome(-2.1).set_opacity(.4)
        bs=beads(['','',''],x=-3.3,y=1.0).set_opacity(.4)
        self.add(track,rib,bs)
        title=Text(self.TITLE,font=TITLE_FONT,font_size=54,color=TEXT).move_to([0,2.15,0])
        lesson=label('Translation, the Genetic Code\nand Retroviruses',0,-2.4,26)
        self.play(FadeIn(title),FadeIn(lesson),run_time=.35)
        self.play(track.animate.shift(RIGHT*.13),rib.animate.scale(1.03),bs.animate.shift(UP*.1),run_time=1.25)
        self.finish()


class S01Question(SpokenScene):
    def construct(self):
        letters=VGroup(*[stamp(s,-5.05+i*1.45,.7,TEAL,46) for i,s in enumerate('AUCG')])
        aa=VGroup(*[Circle(radius=.24,color=ORANGE,fill_color=ORANGE,fill_opacity=.15+.035*i)
                     .move_to([2.2+(i%5)*.7,1.75-(i//5)*.7,0]) for i in range(20)])
        self.add(letters,aa,schematic())
        self.at('20 amino acids')
        self.play(FadeIn(label('4 bases',-2.9,2.3,32,TEAL)),FadeIn(label('20 amino acids',3.6,-1.35,30,ORANGE)),run_time=.4)
        self.at('How many letters')
        self.play(FadeIn(label('How many letters per word?',0,-2.8,40)),run_time=.4)
        self.finish()


class S02Triplets(SpokenScene):
    def construct(self):
        p=Plot((-5.2,5.6,-2.2,2.6),(0,4),(0,70),xticks=[(1,'1'),(2,'2'),(3,'3')],yticks=[(0,'0'),(20,'20'),(40,'40'),(60,'60')])
        self.add(p.parts,label('possible words',-3.75,3.2,28),label('word length (bases)',0,-3.2,28),label('computed: 4ⁿ',4.5,3.2,24,TEAL))
        threshold=DashedLine(p.pt(0,20),p.pt(4,20),color=ORANGE,dash_length=.15)
        self.add(threshold,label('20 amino acids',-3.65,-.4,26,ORANGE))
        self.at('One letter')
        for n,cue in [(1,'One letter'),(2,'Two letters'),(3,'Three letters')]:
            val=4**n; h=p.pt(0,val)[1]-p.y0; x=p.pt(n,0)[0]
            bar=Rectangle(width=1.2,height=h,color=TEAL,fill_color=TEAL,fill_opacity=.7).move_to([x,p.y0+h/2,0])
            if n==1: self.add(bar)
            else:
                self.at(cue); self.play(GrowFromEdge(bar,DOWN),run_time=.55)
            self.play(FadeIn(label(f'{val}',x,p.y0+h+(.6 if n==2 else .33),30,TEAL)),run_time=.25)
        self.finish()


class S03Code(SpokenScene):
    def construct(self):
        r=rna('AUGGAGGAAUUUUGA',start=0,stop=False,dx=.49)
        chart=codex()
        # Rebuild the previous plot's final frame, then unfold its 64 bar.
        p=Plot((-5.2,5.6,-2.2,2.6),(0,4),(0,70),xticks=[(1,'1'),(2,'2'),(3,'3')],yticks=[(0,'0'),(20,'20'),(40,'40'),(60,'60')])
        old=VGroup(p.parts,label('possible words',-3.75,3.2,28),label('word length (bases)',0,-3.2,28),label('computed: 4ⁿ',4.5,3.2,24,TEAL),
                   DashedLine(p.pt(0,20),p.pt(4,20),color=ORANGE,dash_length=.15),label('20 amino acids',-3.65,-.4,26,ORANGE))
        bars=VGroup()
        for n in [1,2,3]:
            h=p.pt(0,4**n)[1]-p.y0; x=p.pt(n,0)[0]
            bars.add(Rectangle(width=1.2,height=h,color=TEAL,fill_color=TEAL,fill_opacity=.7).move_to([x,p.y0+h/2,0]))
            old.add(label(str(4**n),x,p.y0+h+(.6 if n==2 else .33),30,TEAL))
        self.add(old,bars)
        self.at('Cells read')
        self.play(FadeOut(old),FadeOut(VGroup(*bars[:2])),run_time=.2)
        self.play(ReplacementTransform(bars[2],chart[0]),FadeIn(VGroup(*chart[1:])),run_time=.45)
        self.play(FadeIn(r),FadeIn(schematic()),run_time=.3)
        b=brackets(0,end=15,dx=.49)
        self.at('non overlapping threes')
        self.play(Create(b),run_time=.65)
        self.at('called codons')
        self.play(FadeIn(label('codons',-2.1,-1.75,32,GREEN)),run_time=.4)
        self.at('Reading runs')
        arr=Arrow([-5.8,.55,0],[-.9,.55,0],color=GREEN,buff=0)
        self.play(GrowArrow(arr),run_time=.65)
        self.play(FadeIn(label("read mRNA 5' → 3'",-3.3,1.3,32,TEAL)),run_time=.35)
        self.at('Almost every codon')
        count=label('61 amino-acid\ncodons',4.55,-2.6,27,GOLD)
        self.play(FadeIn(count),run_time=.4)
        self.at('most amino acids')
        lookup=label('UUU / UUC → Phe\nGAG / GAA → Glu',-2.1,2.6,28,ORANGE)
        marks=highlight(chart,['UUU','UUC','GAG','GAA'])
        self.play(FadeIn(lookup),Create(marks),run_time=.5)
        self.at('Three codons signal stop')
        self.play(FadeOut(lookup),FadeOut(marks),FadeOut(count),run_time=.2)
        self.play(FadeIn(label('UAA • UAG • UGA\n3 stops',4.55,-2.65,28,RED)),
                  Create(highlight(chart,['UAA','UAG','UGA'],RED)),run_time=.5)
        self.finish()


class S04Template(SpokenScene):
    def construct(self):
        chart=codex(); self.add(chart,schematic())
        mr=label("5'–AUG GAG GAA UUU UGA–3'",-2.05,-.4,28,TEAL,True)
        dna=label("3'–TAC CTC CTT AAA ACT–5'",-2.05,1.5,28,BLUE,True)
        self.add(mr)
        self.at('never')
        badge=stamp('read mRNA, never DNA',-2.1,3.05,TEAL,28)
        self.play(FadeIn(badge),run_time=.35)
        self.at('Base pairing')
        self.play(FadeIn(dna),run_time=.4)
        # One rung per base, at each mRNA letter's own x (glyphs 3..17 skip "5'–").
        pairs=VGroup(*[Line([mr[3+i].get_x(),1.08,0],[mr[3+i].get_x(),.1,0],color=BLUE,stroke_opacity=.5) for i in range(15)])
        self.play(Create(pairs),run_time=.55)
        pairing=label('A–U   T–A   C–G   G–C',-2.1,-1.65,27)
        self.play(FadeIn(pairing),run_time=.3)
        self.at('Each codon')
        self.play(FadeOut(dna),FadeOut(pairs),FadeOut(pairing),run_time=.35)
        bs=beads(['Met','Glu','Glu','Phe'],x=-5.0,dx=1.75,y=1.65)
        for i,c in enumerate(['AUG','GAG','GAA','UUU']):
            h=highlight(chart,[c],GREEN if c=='AUG' else GOLD)
            self.play(FadeIn(bs[i]),Create(h),run_time=.35)
            self.remove(h)
        self.play(Create(links(bs)),run_time=.3)
        self.at('a stop ends')
        self.play(FadeIn(stamp('UGA: stop',.3,-1.65,RED,28)),FadeIn(label('4 amino acids',-2.8,-2.7,30,ORANGE)),run_time=.4)
        self.finish()


class S05FrameAug(SpokenScene):
    def construct(self):
        r=rna(start=None,stop=False); self.add(r,codex(),schematic())
        self.at('grouped in threes')
        ghosts=VGroup(*[brackets(i,y=-.55-j*.3,end=25).set_opacity(.4) for j,i in enumerate([0,1,2])])
        self.play(Create(ghosts),run_time=.6)
        self.at('Untranslated bases')
        self.play(FadeOut(ghosts),*[l.animate.set_opacity(.35) for l in r[1][:3]],run_time=.4)
        note=label('untranslated',-4.7,-1.65,26)
        self.play(FadeIn(note),run_time=.3)
        self.at('The start codon')
        target=rna()
        self.play(Transform(r,target),FadeOut(note),run_time=.4)
        self.play(Create(brackets()),FadeIn(label('start: AUG = Met',-2.1,-2.5,30,GREEN)),run_time=.65)
        self.at('puts methionine first')
        bs=beads(); self.play(LaggedStart(*[FadeIn(b) for b in bs],lag_ratio=.12),run_time=.8)
        self.play(Create(links(bs)),run_time=.25)
        self.finish()


class S06PredictQ(SpokenScene):
    def construct(self):
        old=world(True); self.add(old)
        self.at('from base 2')
        new=prediction()
        self.play(FadeOut(old),run_time=.25)
        self.play(FadeIn(VGroup(*new[:5],new[6])),run_time=.5)
        self.at('Same protein')
        self.play(FadeIn(new[5]),run_time=.35)
        self.finish()


class S07Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.add(prediction())
        self.wait(5)


def frame_row(seq,chain,y,title,stop_text=''):
    # The sequence is the exact grouping of the same underlying RNA.
    return VGroup(label(title,-4.9,y+.62,24,GREEN),
                  label(seq,-2.1,y,27,TEAL,True),
                  label(' – '.join(chain),-2.1,y-.6,25,ORANGE),
                  label(stop_text,4.55,y-.2,25,RED if stop_text!='no stop here' else TEXT))


class S08Reveal(SpokenScene):
    def construct(self):
        old=prediction(); self.add(old)
        self.at('Shifting by one base')
        rows=VGroup(frame_row('AUG GCU UGG AAA CCU GAC UAG',CHAINS[0],2.0,'from AUG (base 4)','UAG: stop'),
                    frame_row('CCA UGG CUU GGA AAC CUG ACU AGC',CHAINS[1],-.05,'from base 2','no stop here'),
                    frame_row('CAU GGC UUG GAA ACC UGA',CHAINS[2],-2.1,'from base 3','UGA: stop'))
        self.play(FadeOut(old),run_time=.25)
        self.play(FadeIn(rows[0]),FadeIn(schematic()),run_time=.5)
        self.at('The three reading frames')
        self.play(FadeIn(rows[1]),run_time=.45)
        self.play(FadeIn(rows[2]),run_time=.45)
        self.at('Break that start codon')
        self.play(FadeOut(rows[0][0]),FadeOut(rows[0][2]),FadeOut(rows[0][3]),run_time=.2)
        # Preserve the rest of the row and visibly replace only the start triplet.
        altered=label('AUC GCU UGG AAA CCU GAC UAG',-2.1,2.0,27,TEAL,True)
        self.play(Transform(rows[0][1],altered),run_time=.4)
        cross=label('×',-6.2,2.0,46,RED)
        self.play(FadeIn(cross),FadeIn(label('usually fails to start here',-.7,3.1,30,RED)),run_time=.4)
        self.finish()


class S09IdeaMid(SpokenScene):
    def construct(self):
        w=world(); self.add(w)
        self.at('sets the frame')
        rib=ribosome(); self.play(FadeIn(rib),run_time=.45)
        self.play(FadeIn(label('AUG sets the frame',-2.1,3.0,34,GREEN)),run_time=.35)
        self.at('Transfer RNA')
        ad=adaptor(); bead=beads(['Met'],x=-4.55,y=2.0)
        self.play(FadeIn(ad,shift=DOWN*.4),FadeIn(bead,shift=DOWN*.4),run_time=.65)
        self.at('a stop releases')
        self.play(FadeIn(stamp('UAG: stop',.25,-2.2,RED,28)),bead.animate.shift(UP*.15+RIGHT*1),run_time=.6)
        self.finish()


class S10Trna(SpokenScene):
    def construct(self):
        self.add(codex(),schematic())
        mr=label("5'    G   A   C    3'",-2.25,-1.3,42,TEAL,True)
        rail=Line([-5.6,-1.8,0],[1.15,-1.8,0],color=TEAL,stroke_width=7)
        asp=beads(['Asp'],x=-2.25,y=.15,r=.55,size=28)
        self.add(mr,rail,asp)
        self.at('cannot grip')
        self.play(asp.animate.shift(DOWN*.45),rate_func=there_and_back,run_time=.75)
        self.at('Transfer RNA')
        ad=adaptor(-2.25,.7); ad.stretch(2.1,0); ad.stretch(1.5,1)
        self.play(asp.animate.move_to([-2.25,2.25,0]),FadeIn(ad),run_time=.6)
        self.play(FadeIn(label('tRNA adaptor',-.2,1.2,28,GOLD)),run_time=.35)
        self.at('One end carries')
        self.play(Indicate(asp,scale_factor=1.1,color=ORANGE),run_time=.6)
        self.at('The other exposes')
        anti=label("3'    C   U   G    5'",-2.25,-.45,42,GOLD,True)
        self.play(FadeIn(anti),run_time=.5)
        self.at('pairs with the codon')
        # Three bars join corresponding base centers; endpoints do not touch glyphs.
        # Text metrics used directly so G-C / A-U / C-G cannot drift out of register.
        pair=VGroup(*[Line([anti[2+i].get_x(),-.76,0],[mr[2+i].get_x(),-.99,0],color=GOLD,stroke_width=3) for i in range(3)])
        self.play(Create(pair),run_time=.4)
        self.at('complementary')
        self.play(FadeIn(label('complementary',-2.15,-2.5,30,GOLD)),run_time=.3)
        self.at('and anti parallel')
        arrows=VGroup(Arrow([-5.1,-3.1,0],[-2.5,-3.1,0],color=TEAL,buff=0),
                      Arrow([.7,-3.1,0],[-1.9,-3.1,0],color=GOLD,buff=0))
        self.play(Create(arrows),FadeIn(label('antiparallel',2.0,-3.1,28,GOLD)),run_time=.4)
        self.finish()


class S11Stages(SpokenScene):
    def construct(self):
        self.add(world()); rib=ribosome(); self.add(rib)
        self.at('ribosomal RNA and proteins')
        heading=label('ribosome: rRNA + proteins',-2.1,3.05,30)
        self.play(FadeIn(heading),run_time=.4)
        self.at('In initiation')
        stage=label('1. initiation',-2.1,-2.7,32)
        ad=adaptor(); bs=beads()
        self.play(FadeIn(stage),FadeIn(ad),FadeIn(bs[0]),run_time=.6)
        self.at('In elongation')
        self.play(Transform(stage,label('2. elongation',-2.1,-2.7,32)),run_time=.3)
        # Actual six codon centers from the fixed 25-base ribbon.
        for i in range(1,6):
            cx=-5.72+(4+3*i)*.292
            newad=adaptor(cx,.7)
            # The used adaptor leaves upward as the next one arrives.
            self.play(rib.animate.move_to(ribosome(cx).get_center()),
                      FadeOut(ad,shift=UP*.6),FadeIn(newad,shift=DOWN*.4),FadeIn(bs[i],shift=DOWN*.25),run_time=.45)
            ad=newad
        self.at('joining beads')
        bond=links(bs)
        self.play(Create(bond),FadeIn(label('peptide bonds',-3.4,.6,28,ORANGE)),run_time=.5)
        self.at('empty adapters leave')
        self.play(FadeOut(ad,shift=UP*.6),run_time=.55)
        self.finish()


class S12Termination(SpokenScene):
    def construct(self):
        self.add(world(True)); rib=ribosome(-.17); self.add(rib)
        self.at('at a stop codon')
        self.play(rib.animate.move_to(ribosome(.704).get_center()),run_time=.5)
        self.at('No transfer RNA')
        # The adaptor approaches from outside, never seats over the stop, and drifts off.
        # Kept left of the chart frame (x 2.875) and moved only vertically outside the ribosome.
        ad=adaptor(2.2,.7); miss=label('×',2.2,1.75,40,RED)
        self.play(FadeIn(ad,shift=DOWN*.4),FadeIn(label('no tRNA matches stop',-2.1,-2.6,30,RED)),run_time=.4)
        self.play(ad.animate.shift(LEFT*.3),rate_func=there_and_back,run_time=.4)
        self.play(FadeIn(miss),run_time=.2)
        self.play(FadeOut(ad,shift=UP*.5),FadeOut(miss),run_time=.5)
        self.at('In termination')
        self.play(FadeIn(label('3. termination',-2.1,3.25,32)),run_time=.4)
        # Replace carried straight beads with a freely folding chain, not atoms.
        self.at('chain floats free')
        self.remove(self.mobjects[0])
        base=world(); self.add(base,rib)
        chain=beads(); bond=links(chain); free=VGroup(chain,bond); self.add(free)
        self.play(free.animate.shift(UP*.55),run_time=.5)
        targets=[[-4.3,2.05,0],[-3.2,2.25,0],[-2.1,2.05,0],[-1.55,1.05,0],[-2.65,.75,0],[-3.75,.95,0]]
        self.play(FadeOut(bond),*[b.animate.move_to(p) for b,p in zip(chain,targets)],run_time=.7)
        self.add(links(chain))
        self.at('ribosome detaches')
        self.play(rib[0].animate.shift(UP*.55),rib[1].animate.shift(DOWN*.55),run_time=.6)
        self.finish()


class S13Counting(SpokenScene):
    def construct(self):
        w=world(True)
        self.add(w)
        no=label('stop adds no amino acid',-2.1,-2.1,30,RED)
        self.at('adds no amino acid')
        self.play(FadeIn(no),run_time=.4)
        self.at('So a chain')
        span=VGroup(
            Line([-4.99,-1.65,0],[1.1,-1.65,0],color=TEAL),
            Line([-4.99,-1.5,0],[-4.99,-1.8,0],color=TEAL),Line([1.1,-1.5,0],[1.1,-1.8,0],color=TEAL))
        self.play(Create(span),FadeOut(no),FadeIn(label('21 bases → 7 codons',-2.1,3.05,32,TEAL)),run_time=.4)
        self.at('one fewer amino acid')
        self.play(FadeIn(label('− 1 stop (adds none)',-2.1,-2.25,28,RED)),
                  *[l.animate.set_opacity(.2) for l in w[0][1][21:24]],run_time=.4)
        self.at('from start through stop')
        self.play(FadeIn(label('(n / 3) − 1 = 6 amino acids',-2.1,-2.95,30,ORANGE)),run_time=.35)
        self.finish()


def evidence_plot():
    p=Plot((.0,6.05,-1.7,2.2),(0,4),(0,40000),yticks=[(0,'0'),(20000,'20k'),(40000,'40k')])
    bars=VGroup(); values=[38600,55,47,46]
    names=['poly(U)\n+ Phe','no\nRNA','no\nribosomes','labelled\nLys']
    labels=VGroup(); nums=VGroup()
    for i,v in enumerate(values):
        x=p.pt(i+.5,0)[0]; h=p.pt(0,v)[1]-p.y0
        bars.add(Rectangle(width=.85,height=h,stroke_width=0,fill_color=ORANGE if i==0 else TEAL,fill_opacity=.85).move_to([x,p.y0+h/2,0]))
        labels.add(label(names[i],x,-2.25,22))
        nums.add(label(f'{v:,}',x,(p.y0+h+.32) if i==0 else -1.28,24,ORANGE if i==0 else TEAL))
    return p,bars,labels,nums


class S14Evidence(SpokenScene):
    def construct(self):
        # Large tube and large quantitative panel, rather than a miniature plot.
        tube=RoundedRectangle(width=3.45,height=4.2,corner_radius=.65,color=WHITE,fill_color=WHITE,fill_opacity=.025).move_to([-4.15,.25,0])
        question=label('How was the first\ncodon cracked?',-3.9,3.0,30)
        self.add(tube,schematic(),question)
        self.at('In 1961')
        hist=label('Nirenberg & Matthaei (1961)',1.55,3.15,29)
        # The empty plot frame fills the right side from the start of the story.
        p,bars,labs,nums=evidence_plot()
        self.play(FadeIn(hist),FadeIn(p.parts),FadeIn(labs),FadeIn(label('counts (cpm/mg)',3.1,2.75,25)),run_time=.5)
        self.at('extracts from E coli')
        # The extract (with its ribosomes) fills the tube.
        rib=ribosome(-4.15,-.55)
        self.play(FadeIn(label('cell-free E. coli extract',-3.9,-2.55,25)),FadeIn(rib),run_time=.5)
        self.at('Adding poly U')
        strip=label('U U U U U U',-4.15,-.55,28,TEAL,True)
        self.play(FadeIn(strip),FadeIn(label('poly(U)',-4.15,-2.15,26,TEAL)),run_time=.55)
        self.at('phenylalanine into')
        phe=beads(['Phe','Phe','Phe'],x=-5.15,dx=1.0,y=1.55,r=.4,size=23)
        disclaimer=label('computed • simulated teaching data\nnot 1961 readings',2.8,-3.05,24)
        self.play(LaggedStart(*[FadeIn(b) for b in phe],lag_ratio=.25),GrowFromEdge(bars[0],DOWN),
                  FadeIn(nums[0]),FadeIn(disclaimer),run_time=.9)
        self.play(Create(links(phe)),run_time=.3)
        self.at('In these simulated teaching data')
        self.play(Indicate(disclaimer,scale_factor=1.06,color=TEXT),run_time=.6)
        self.at('without RNA')
        self.play(FadeIn(bars[1]),FadeIn(nums[1]),run_time=.25)
        self.at('without ribosomes')
        self.play(FadeIn(bars[2]),FadeIn(nums[2]),run_time=.25)
        self.at('with labeled lysine')
        self.play(FadeIn(bars[3]),FadeIn(nums[3]),run_time=.25)
        self.at('Poly U linked')
        self.play(Transform(hist,label('poly(U) → phenylalanine',1.55,3.15,30,ORANGE)),run_time=.4)
        self.at('though separate work')
        self.play(Transform(question,label('Triplet length needed\nseparate evidence',-4.1,3.0,24)),run_time=.35)
        self.finish()


class S15IdeaEnd(SpokenScene):
    def construct(self):
        self.add(world()); rib=ribosome(); ad=adaptor(); bs=beads()
        self.add(rib,ad,bs[0])
        self.at('reading in triplets')
        self.play(Indicate(self.mobjects[0][1],scale_factor=1.04,color=GREEN),run_time=.6)
        self.at('sets the frame')
        title=label('AUG sets the frame',-2.1,3.05,32,GREEN)
        self.play(FadeIn(title),run_time=.35)
        self.at('The codon chart')
        self.play(FadeIn(label('chart + tRNA',-2.1,-2.15,32,GOLD)),run_time=.35)
        # The chain grows codon by codon only as the ribosome reads, as in s11.
        for i in range(1,6):
            cx=-5.72+(4+3*i)*.292; newad=adaptor(cx,.7)
            self.play(rib.animate.move_to(ribosome(cx).get_center()),FadeOut(ad,shift=UP*.6),
                      FadeIn(newad,shift=DOWN*.4),FadeIn(bs[i],shift=DOWN*.25),run_time=.4)
            ad=newad
        bond=links(bs)
        self.play(Create(bond),run_time=.3)
        self.at('right up to the stop')
        self.play(FadeOut(ad),rib.animate.move_to(ribosome(.704).get_center()),run_time=.6)
        self.play(FadeIn(label('stop releases the chain',-2.1,-2.85,30,RED)),
                  VGroup(bs,bond).animate.shift(UP*.4),run_time=.45)
        self.finish()


class S16End(EndCard):
    LINE='AUG sets the frame; the chart and tRNA do the rest.'
