"""Same Genome, Different Cells — chapter 1.

Palette and numerical inputs: CHAPTERS.md. Affine Plot/label helpers follow
ap-chi-square/scenes.py. The reporter data are simulated teaching values;
Banerji's two bars are computed in log10 space. Other paths are labelled
schematic cartoons, never molecular structures or quantitative curves.
"""
from bp_style import *

ORANGE = "#F29E4C"
PURPLE = "#A78BFA"
REPORTER = {"Promoter alone": (1, 1), "A + B + C": (100, 2),
            "Delete A": (95, 2), "Delete B": (4, 1), "Delete C": (30, 2),
            "B alone": (5, None), "C alone": (2, None),
            "B + C": (90, None), "B + C reversed": (88, None)}


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def badge(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width+.36, height=t.height+.28,
                         corner_radius=.12, stroke_color=color,
                         fill_color=BG, fill_opacity=1, stroke_width=2).move_to(t)
    return VGroup(r, t)


class Plot:
    """Reference film's affine data-to-scene mapping, with plain-text ticks."""
    def __init__(self, box, xr, yr, xticks=(), yticks=()):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr
        self.parts = VGroup(Line(self.pt(xr[0], yr[0]), self.pt(xr[1], yr[0]), color=TEXT, stroke_width=2),
                            Line(self.pt(xr[0], yr[0]), self.pt(xr[0], yr[1]), color=TEXT, stroke_width=2))
        for v, s in xticks:
            p = self.pt(v, yr[0])
            self.parts.add(Line(p, p+DOWN*.1, color=TEXT), T(s, 24).next_to(p, DOWN, buff=.15))
        for v, s in yticks:
            p = self.pt(xr[0], v)
            self.parts.add(Line(p, p+LEFT*.1, color=TEXT), T(s, 24).next_to(p, LEFT, buff=.15))

    def pt(self, x, y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0), 0.])


def dna_icon(x, y):
    # Three identical gene blocks on a chromosome ribbon, not a molecular helix.
    g = VGroup(Line([x-.58, y, 0], [x+.58, y, 0], color=WHITE, stroke_width=3))
    for dx in (-.38, 0, .38):
        g.add(Rectangle(width=.23, height=.18, color=WHITE, fill_opacity=.22).move_to([x+dx, y, 0]))
    return g


def cell(kind, x, y):
    if kind == "nerve":
        body = Circle(.64, color=WHITE, fill_color=WHITE, fill_opacity=.035)
        branches = VGroup()
        for dx, dy in [(-1.05,.65), (-1.1,-.6), (1.0,.6), (1.12,-.48)]:
            start = np.array([np.sign(dx)*.48, np.sign(dy)*.35, 0])
            end = np.array([dx, dy, 0])
            branches.add(Line(start, end, color=WHITE, stroke_width=3),
                         Line(end, end+np.array([.08,.26,0]), color=WHITE, stroke_width=2))
        g = VGroup(branches, body)
    elif kind == "kidney":
        body = VMobject(color=WHITE, fill_color=WHITE, fill_opacity=.035)
        # Bean outline with its notch at the top, clear of the gene icon at the centre.
        body.set_points_smoothly([[-.95,.15,0],[-.7,.75,0],[-.15,.8,0],[0,.5,0],[.15,.8,0],
                                  [.7,.75,0],[.95,.15,0],[.65,-.7,0],[-.65,-.7,0],[-.95,.15,0]])
        g = VGroup(body)
    else:
        g = VGroup(RoundedRectangle(width=1.9,height=1.65,corner_radius=.5,
                                    color=WHITE,fill_color=WHITE,fill_opacity=.035))
    g.move_to([x,y,0])
    g.add(dna_icon(x,y))
    return g


def window(kidney=False, factors=False, gauges=False):
    a, b = cell('liver', -4.95, 1.45), cell('kidney' if kidney else 'nerve', -4.95,-1.25)
    names = VGroup(label('liver cell',-4.95,2.72,color=TEAL if kidney else TEXT),
                   label('kidney cell' if kidney else 'nerve cell',-4.95,-2.48,color=BLUE if kidney else TEXT))
    divider = Line([-3.35,-3.1,0],[-3.35,3.1,0],color=GREY,stroke_width=1)
    g = VGroup(a,b,names,divider,label('schematic',-4.95,-3.25,24))
    if factors:
        spots=[(-5.45,1.93)] if kidney else [(-5.45,1.93),(-5.15,-.93)]
        for xx,yy in spots:
            g.add(RoundedRectangle(width=.36,height=.28,corner_radius=.08,color=GREEN,
                                   fill_opacity=.6).move_to([xx,yy,0]))
        g.add(Square(.28,color=RED,fill_opacity=.6).move_to([-4.5,-1.72,0] if kidney else [-4.75,-1.57,0]))
    if gauges:
        for yy, h in [(1.45,.75),(-1.25,.36)]:
            g.add(Rectangle(width=.18,height=h,color=ORANGE,fill_opacity=.9).move_to([-3.73,yy-.3+h/2,0]))
    return g


def schematic():
    return label('schematic', 5.25,-3.35,24)


def heading(s):
    return label(s,1.65,3.15,32)


def gene_world(factors=True, pol=True):
    track = Line([-2.55,-.65,0],[6,-.65,0],color=WHITE,stroke_width=4)
    promoter = Rectangle(width=1.0,height=.5,color=WHITE,fill_color=WHITE,fill_opacity=.08).move_to([1.25,-.65,0])
    gene = RoundedRectangle(width=3.25,height=.65,corner_radius=.1,color=WHITE,
                            fill_color=WHITE,fill_opacity=.035).move_to([4.25,-.65,0])
    start = VGroup(Line([2.1,-.4,0],[2.1,.03,0],color=WHITE),
                   Arrow([2.1,.03,0],[3.05,.03,0],color=WHITE,buff=0,stroke_width=3))
    labs = VGroup(label('promoter',1.2,-1.48,30,WHITE),label('start site',2.7,-2.05,28),
                  label('gene',4.35,-1.48,30,WHITE))
    f = VGroup(*[RoundedRectangle(width=.44,height=.45,corner_radius=.1,color=GREEN,
                                   fill_color=GREEN,fill_opacity=.25).move_to([x,.05,0]) for x in (.85,1.4)])
    fl = label('transcription\nfactors',.1,2.25,28,GREEN)
    p = RoundedRectangle(width=1.55,height=.9,corner_radius=.3,color=TEAL,
                         fill_color=TEAL,fill_opacity=.22).move_to([3.5,.65,0])
    pl = label('RNA polymerase',4.2,1.85,28,TEAL)
    g = VGroup(track,promoter,gene,start,labs,schematic())
    if factors:g.add(f,fl)
    if pol:g.add(p,pl)
    return g, f, fl, p, pl


def mrna(x=3.5,y=-.12):
    return VGroup(Line([x-.85,y+1.0,0],[x,y,0],color=ORANGE,stroke_width=5),
                  label('mRNA',x-1.0,y+1.4,28,ORANGE))

def construct_row(y, mode, active=True):
    track=Line([-2.45,y,0],[5.95,y,0],color=WHITE,stroke_width=3)
    promoter=Rectangle(width=.6,height=.4,color=WHITE).move_to([1.35,y,0])
    start=Arrow([1.7,y+.35,0],[2.55,y+.35,0],buff=0,color=WHITE,stroke_width=3)
    gene=Rectangle(width=2,height=.45,color=TEAL if active else WHITE,
                   fill_color=TEAL,fill_opacity=.25 if active else 0).move_to([3.2,y,0])
    ex=5.25 if mode=='downstream' else -1.6
    enh=Rectangle(width=.85,height=.4,color=GREEN,fill_color=GREEN,fill_opacity=.24).move_to([ex,y,0])
    arrow=Arrow([ex+(.3 if mode=='flipped' else -.3),y,0],
                [ex+(-.3 if mode=='flipped' else .3),y,0],buff=0,color=GREEN,stroke_width=3)
    return VGroup(track,promoter,start,gene,enh,arrow)


def banerji_chart():
    p=Plot((-.6,5.75,-1.8,.45),(0,1),(0,2.5),yticks=[(0,'1×'),(1,'10×'),(2,'100×')])
    bars=VGroup()
    # log10(1) is exactly zero; the baseline mark is a line, not a false positive-height bar.
    bars.add(Line([.35,-1.8,0],[1.6,-1.8,0],color=BLUE,stroke_width=6))
    h=p.pt(0,np.log10(200))[1]-p.y0
    bars.add(Rectangle(width=1.25,height=h,color=TEAL,fill_color=TEAL,fill_opacity=.75).move_to([4.05,p.y0+h/2,0]))
    names=VGroup(label('without\nSV40',.95,-2.45,26,BLUE),label('with SV40\n~200×',4.05,-2.45,26,TEAL))
    return VGroup(p.parts,bars,names,label('computed · log scale',2.3,-3.2,24)), bars


def prediction_frame():
    w=window()
    h=heading('Flip it, or move it?')
    context=label('SV40 DNA → rabbit β-globin\nHeLa cells · Banerji et al., 1981',1.7,2.35,26)
    row=construct_row(1.15,'downstream',False)
    # Reversed direction is inside the enhancer; text itself is never inverted.
    row[-1].put_start_and_end_on([5.55,1.15,0],[4.95,1.15,0])
    loc=label('3,300 bp downstream',3.5,.48,26,GREEN)
    outline=DashedVMobject(Rectangle(width=2,height=1.3,color=TEAL).move_to([1.6,-.65,0]),num_dashes=24)
    qmark=label('?',1.6,-.65,48)
    q=label('Predict: flip the enhancer,\nor move it 3,300 base pairs\ndownstream. Still works?',1.65,-2.28,30)
    return VGroup(w,h,context,row,loc,outline,qmark,q,schematic())


def reporter_construct():
    row=VGroup(VGroup(*[Line([a,.1,0],[b,.1,0],color=WHITE,stroke_width=4)
                          for a,b in [(-2.6,-2.3),(-1.5,-1.15),(-.35,0),(.8,1.325),(1.975,2.8),(5.8,6)]]))
    for x,s in zip([-1.9,-.75,.4],'ABC'):
        row.add(badge(s,x,.1,GREEN,30))
    row.add(Rectangle(width=.65,height=.55,color=WHITE).move_to([1.65,.1,0]),
            RoundedRectangle(width=3,height=.8,corner_radius=.12,color=TEAL,
                             fill_color=BG,fill_opacity=1).move_to([4.3,.1,0]),
            label('reporter gene',4.3,.1,28,TEAL),label('promoter',1.65,-.85,28,WHITE))
    return row


def reporter_axes(title):
    p=Plot((.15,5.65,-2.55,2.0),(0,110),(0,1),xticks=[(0,'0'),(50,'50'),(100,'100')])
    p.parts.remove(p.parts[1])  # horizontal bars need only the output axis
    return p,VGroup(heading(title),label('computed · simulated numbers',1.7,2.6,24),p.parts,
                    label('relative output · baseline = 1',2.8,-3.3,26))


def data_row(p,name,y,liver,kidney=None,blue=False):
    name_label=label(name.replace('B + C reversed', 'B + C\nreversed'),-1.53,y,26)
    # Exact affine lengths; even a value of 1 remains a true 1-unit bar.
    def bar(v, yy, c, h=.27):
        width=p.pt(v,0)[0]-p.pt(0,0)[0]
        r=Rectangle(width=width,height=h,stroke_width=0,fill_color=c,fill_opacity=.9).move_to([p.x0+width/2,yy,0])
        num=label(str(v),0,yy,26,c,True).next_to(r,RIGHT,buff=.12)
        return VGroup(r,num)
    if kidney is None:
        bars=bar(liver,y,BLUE if blue else TEAL)
    else:
        bars=VGroup(bar(liver,y+.22,TEAL),bar(kidney,y-.22,BLUE,.15))
    return VGroup(name_label,bars)


def bar_key():
    # Liver = thick TEAL bar, kidney = thin BLUE bar (the two hues are close, so shape carries it too).
    lv=Rectangle(width=.45,height=.27,stroke_width=0,fill_color=TEAL,fill_opacity=.9).move_to([4.85,2.42,0])
    kd=Rectangle(width=.45,height=.15,stroke_width=0,fill_color=BLUE,fill_opacity=.9).move_to([4.85,1.97,0])
    return VGroup(lv,label('liver',0,0,26,TEAL).next_to(lv,RIGHT,buff=.15),
                  kd,label('kidney',0,0,26,BLUE).next_to(kd,RIGHT,buff=.15))


class S00Title(TitleCard):
    TITLE = 'Same Genome, Different Cells'
    LESSON = 'Eukaryotic Regulation and Cell Specialisation'

    def construct(self):
        w=window().set_opacity(.32)
        track=Line([-2.5,-1.3,0],[6,-1.3,0],color=WHITE,stroke_width=4)
        self.add(w,track)
        title=label('Same Genome,\nDifferent Cells',1.65,.7,48)
        lesson=label('EUKARYOTIC REGULATION\nAND CELL SPECIALISATION',1.65,2.65,24)
        rule=Line([.4,-.65,0],[2.9,-.65,0],color=GOLD,stroke_width=4)
        self.play(FadeIn(title),FadeIn(lesson),GrowFromCenter(rule),run_time=.5)
        self.play(track.animate.shift(UP*.08),rate_func=there_and_back,run_time=1.5)


class S01Question(SpokenScene):
    def construct(self):
        w=window()
        self.add(w)
        self.at('A liver cell')
        q1=label('Same DNA.',1.65,1.95,42)
        self.play(Indicate(w[0][-1],color=WHITE),Indicate(w[1][-1],color=WHITE),FadeIn(q1),run_time=.8)
        self.at('Why are they so different')
        q=label('Why so different?',1.65,1.3,42)
        self.play(FadeIn(q),run_time=.5)
        self.at('Both came from')
        egg=Circle(.52,color=WHITE,fill_opacity=.08).move_to([1.65,-.1,0])
        eggl=label('fertilised egg',1.65,-.95,26)
        self.play(FadeIn(egg),FadeIn(eggl),run_time=.4)
        arrows=VGroup(Arrow([1.1,-.1,0],[-3.65,1.45,0],buff=.15,color=WHITE),
                       Arrow([1.1,-.1,0],[-3.65,-1.25,0],buff=.15,color=WHITE))
        self.play(Create(arrows),run_time=.7)
        self.at('Do specialized cells')
        self.play(FadeOut(egg),FadeOut(eggl),FadeOut(arrows),run_time=.3)
        forks=VGroup(label('throw genes away?',1.65,-.45,32),label('or',1.65,-1.15,28),
                     label('read differently?',1.65,-1.85,32))
        self.play(FadeIn(forks),run_time=.55)
        self.finish()


class S02Gurdon(SpokenScene):
    def construct(self):
        w=window()
        self.add(w,heading('A nucleus can retain the genes'),schematic())
        egg=Circle(1.05,color=WHITE,fill_color=WHITE,fill_opacity=.04).move_to([3.8,.7,0])
        nucleus=Circle(.27,color=WHITE,fill_opacity=.3).move_to(egg)
        gut=RoundedRectangle(width=1.65,height=1.6,corner_radius=.4,color=WHITE).move_to([-.9,.7,0])
        donor=Circle(.27,color=WHITE,fill_opacity=.3).move_to(gut)
        self.add(egg,nucleus,gut,donor)
        self.at('John Gurdon')
        self.play(FadeIn(label('Gurdon, 1962 · Xenopus laevis',1.65,2.45,26)),run_time=.45)
        self.at('Ultraviolet light')
        uv=Arrow([3.8,2.05,0],[3.8,1.15,0],buff=.1,color=PURPLE)
        self.play(GrowArrow(uv),run_time=.4)
        self.play(FadeOut(nucleus),FadeOut(uv),run_time=.6)
        self.at('a tadpole gut nucleus')
        self.play(FadeIn(label('tadpole gut cell',-.9,-.55,26)),run_time=.35)
        self.play(donor.animate.move_to(egg),run_time=1.05)
        self.at('Most transfers failed')
        stalls=VGroup(*[Circle(.22,color=GREY).move_to([x,-1.6,0]) for x in (-1.8,-1.15,-.5,.15)])
        self.play(FadeIn(stalls),FadeIn(label('most failed',-.85,-2.25,28)),run_time=.5)
        self.at('some grew into normal tadpoles')
        head=Ellipse(width=1.2,height=.75,color=WHITE,fill_opacity=.12).move_to([3.8,-1.65,0])
        tail=VMobject(color=WHITE,stroke_width=4).set_points_smoothly([[4.3,-1.65,0],[5,-1.45,0],[5.6,-1.75,0]])
        tad=VGroup(head,tail)
        self.play(TransformFromCopy(donor,head),Create(tail),run_time=.8)
        self.play(FadeIn(label('some grew normally',3.8,-2.4,26)),run_time=.35)
        self.at('with nerve and muscle cells')
        self.play(FadeIn(label('nerve + muscle',3.2,-2.95,26,TEAL)),run_time=.4)
        self.at('The gut cells still carried')
        self.play(Indicate(w[0][-1],color=WHITE),Indicate(w[1][-1],color=WHITE),run_time=.7)
        self.finish()


class S03Differential(SpokenScene):
    def construct(self):
        w=window()
        self.add(w,heading('Nearly all nucleated body cells'),schematic())
        strips,blocks=VGroup(),[]
        for y in (1.25,-1.15):
            track=Line([-2.6,y,0],[5.6,y,0],color=WHITE,stroke_width=4)
            bs=VGroup(*[Rectangle(width=1.15,height=.55,color=WHITE,fill_opacity=.05).move_to([x,y,0]) for x in (-1.4,1.5,4.4)])
            strips.add(VGroup(track,bs));blocks.append(bs)
        self.add(strips)
        self.at('Some constitutive genes')
        self.play(*[b[0].animate.set_color(TEAL).set_fill(TEAL,opacity=.65) for b in blocks],run_time=.6)
        self.play(FadeIn(label('constitutive:\nalways on',-1.4,2.25,26,TEAL)),run_time=.4)
        self.at('Inducible genes wait')
        sig=Dot([.2,2.0,0],radius=.13,color=BLUE)
        fac=RoundedRectangle(width=.4,height=.4,corner_radius=.08,color=GREEN,fill_opacity=.4).move_to([.9,1.9,0])
        self.play(FadeIn(sig),FadeIn(fac),run_time=.4)
        self.at('a signal')
        self.play(sig.animate.move_to([.65,1.9,0]),fac.animate.move_to([1.5,1.75,0]),run_time=.6)
        self.play(blocks[0][1].animate.set_color(TEAL).set_fill(TEAL,opacity=.65),
                  FadeIn(label('inducible',2.5,2.5,26,TEAL)),run_time=.45)
        self.at('which genes run')
        self.play(blocks[1][2].animate.set_color(TEAL).set_fill(TEAL,opacity=.65),
                  FadeIn(label('tissue-specific',4.15,-2.05,26,TEAL)),run_time=.5)
        self.at('sets each')
        self.play(FadeIn(label('different protein output → phenotype',1.65,-2.75,28,ORANGE)),
                  FadeIn(window(gauges=True)[-2:]),run_time=.5)
        self.finish()


class S04Promoter(SpokenScene):
    def construct(self):
        g,f,fl,p,pl=gene_world(False,False)
        self.add(window(),heading('Zoom in on one gene'),g[0],g[2],schematic())
        self.at('Transcription begins')
        self.play(Create(g[1]),Create(g[3]),run_time=.65)
        self.at('the promoter')
        self.play(FadeIn(g[4][0]),FadeIn(g[4][2]),run_time=.45)
        self.at('the start site')
        self.play(FadeIn(g[4][1]),run_time=.4)
        self.at('There RNA polymerase')
        # Proteins arrive first, before their identifying labels.
        self.play(FadeIn(f,shift=DOWN*.35),run_time=.7)
        self.play(FadeIn(p,shift=DOWN*.2),FadeIn(pl),run_time=.6)
        self.at('called transcription factors')
        self.play(FadeIn(fl),run_time=.45)
        self.at('to start reliably')
        self.play(Indicate(p,color=TEAL,scale_factor=1.035),run_time=.65)
        self.finish()


class S05EnhancerLoop(SpokenScene):
    def construct(self):
        g,f,fl,p,pl=gene_world()
        self.add(window(),heading('A remote switch can help'),g)
        enh=Rectangle(width=1.0,height=.5,color=GREEN,fill_color=GREEN,fill_opacity=.3).move_to([-1.7,-.65,0])
        act=RoundedRectangle(width=.65,height=.65,corner_radius=.18,color=GREEN,fill_color=GREEN,fill_opacity=.3).move_to([-1.7,.1,0])
        self.add(enh,act)
        self.at('called activators')
        al=label('activators',-1.65,1.15,28,GREEN)
        self.play(FadeIn(al),run_time=.45)
        self.at('called enhancers')
        el=label('enhancer',-1.7,-1.48,28,GREEN)
        self.play(FadeIn(el),run_time=.45)
        self.at('Flexible DNA can loop')
        # The stretch between enhancer and promoter hangs out as the loop, so the two sites meet. Schematic.
        loop=VMobject(color=WHITE,stroke_width=4).set_points_smoothly(
            [[-2.55,-.65,0],[-1.3,-.65,0],[-.1,-.65,0],[.4,-.67,0],[.42,-.98,0],[0,-1.2,0],[-.9,-1.32,0],[-1.9,-1.85,0],
             [-1.8,-2.6,0],[-.9,-2.95,0],[0,-2.6,0],[.25,-1.9,0],[.44,-1.25,0],[.63,-.8,0],[.85,-.65,0]])
        loop.add_line_to(np.array([6,-.65,0]))
        self.play(FadeOut(al),FadeOut(el),FadeOut(fl),run_time=.2)
        self.play(Transform(g[0],loop),g[4][0].animate.shift(RIGHT*.35),enh.animate.move_to([-.1,-.65,0]),
                  act.animate.move_to([.28,.1,0]),run_time=1.3)
        self.at('bringing activators')
        self.play(Indicate(VGroup(act,f),color=GREEN,scale_factor=1.04),run_time=.7)
        self.at('That helps RNA polymerase')
        self.play(p.animate.move_to([2.5,-.42,0]),FadeOut(pl),run_time=.5)
        self.play(p.animate.move_to([4.25,-.42,0]),FadeIn(mrna(),shift=RIGHT*.5),run_time=.95)
        self.finish()


class S06BanerjiSetup(SpokenScene):
    def construct(self):
        w=window(); row=construct_row(1.15,'upstream',False)
        self.add(w,heading('A remote switch, tested'),row,schematic())
        self.at('In HeLa cells')
        context=label('rabbit β-globin · HeLa cells\nBanerji et al., 1981',1.65,2.35,26)
        self.play(FadeIn(context),run_time=.5)
        self.at('linked viral SV40 DNA')
        sv=label('SV40 DNA',-1.55,.55,26,GREEN)
        self.play(FadeIn(sv),run_time=.4)
        chart,bars=banerji_chart()
        self.play(FadeIn(chart[0]),FadeIn(bars[0]),FadeIn(chart[2]),FadeIn(chart[3]),run_time=.65)
        self.at('Transcription jumped sharply')
        self.play(GrowFromEdge(bars[1],DOWN),run_time=.9)
        self.at('Now flip that enhancer')
        self.play(Rotate(row[-1],PI),run_time=.7)
        self.at('or move it far downstream')
        target=prediction_frame()
        # The same enhancer moves along the same carried chromosome.
        self.play(FadeOut(chart),FadeOut(sv),
                  row[4].animate.shift(RIGHT*6.85),row[5].animate.shift(RIGHT*6.85),run_time=.9)
        self.remove(*list(self.mobjects))
        self.add(target)
        self.at('Does it still work')
        self.finish()


class S07Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.add(prediction_frame())
        # Explicitly still: the user's five-second pause overrides the ticking note.
        self.wait(5)


class S08BanerjiReveal(SpokenScene):
    def construct(self):
        pred=prediction_frame();self.add(pred)
        self.at('Yes')
        self.play(FadeOut(pred),run_time=.35)
        self.add(window(),heading('Still active · schematic'),schematic())
        rows=VGroup(construct_row(1.7,'flipped'),construct_row(.1,'upstream'),construct_row(-1.5,'downstream'))
        names=VGroup(label('flipped orientation',1.65,2.35,26,GREEN),
                     label('1,400 bp upstream',1.65,.75,26,GREEN),
                     label('3,300 bp downstream',1.65,-.85,26,GREEN))
        self.play(FadeIn(rows),run_time=.6)
        self.at('when flipped')
        self.play(FadeIn(names[0]),Indicate(rows[0][3],color=TEAL),run_time=.65)
        self.at('far upstream')
        self.play(FadeIn(names[1]),Indicate(rows[1][3],color=TEAL),run_time=.6)
        self.at('or downstream')
        self.play(FadeIn(names[2]),Indicate(rows[2][3],color=TEAL),run_time=.6)
        self.at('A promoter fixes')
        fixed=label('promoter: fixed site & direction',1.65,-2.4,28,WHITE)
        lock=VGroup(RoundedRectangle(width=.42,height=.34,corner_radius=.05,color=WHITE).move_to([5.5,-2.4,0]),
                    Arc(radius=.16,start_angle=0,angle=PI,color=WHITE).shift([5.5,-2.23,0]))
        self.play(FadeIn(fixed),Create(lock),run_time=.5)
        self.at('an enhancer is flexible')
        flex=label('enhancer: flexible',1.2,-3.0,28,GREEN)
        both=DoubleArrow([3.1,-3.0,0],[4.3,-3.0,0],buff=0,color=GREEN,stroke_width=3)
        self.play(FadeIn(flex),GrowArrow(both),run_time=.5)
        self.at('not every enhancer')
        self.play(FadeOut(flex),FadeOut(both),run_time=.2)
        self.play(FadeIn(label('not every spot or promoter',1.65,-3.0,28)),run_time=.55)
        self.finish()


class S09Repressors(SpokenScene):
    def construct(self):
        g,f,fl,p,pl=gene_world()
        g.remove(fl,pl)
        p.move_to([4.25,-.42,0])
        stream=mrna()
        self.add(window(),heading('Cells also use brakes'),g,stream)
        self.at('Negative regulators')
        self.play(FadeOut(f),run_time=.2)
        site=Rectangle(width=.8,height=.5,color=RED,fill_color=RED,fill_opacity=.3).move_to([-.5,-.65,0])
        repressor=RoundedRectangle(width=.85,height=.7,corner_radius=.1,color=RED,fill_color=RED,fill_opacity=.3).move_to([-.5,.05,0])
        self.play(FadeIn(site),FadeIn(repressor,shift=DOWN*.4),run_time=.3)
        self.at('called repressors')
        rl=label('repressor',-.5,1.05,30,RED)
        self.play(FadeIn(rl),run_time=.4)
        self.at('bind silencers')
        sl=label('silencer',-.6,-1.48,30,RED)
        self.play(FadeIn(sl),run_time=.3)
        self.at('block transcription')
        self.play(FadeOut(stream),p.animate.move_to([3.9,1.15,0]).set_opacity(.45),run_time=.5)
        self.at("Deleting a repressor's site")
        self.play(FadeOut(site,shift=DOWN*.5),FadeOut(repressor,shift=UP*.5),FadeOut(rl),FadeOut(sl),run_time=.75)
        self.at('lifts the break')
        # Remove the old site wording when the site is deleted.
        old=[m for m in self.mobjects if isinstance(m,Text) and m.text=='silencer']
        self.play(*[FadeOut(m) for m in old],p.animate.move_to([4.25,-.42,0]).set_stroke(opacity=1).set_fill(TEAL,opacity=.22),Create(stream),run_time=.8)
        self.finish()


class S10GuidingIdea(SpokenScene):
    def construct(self):
        self.add(window(kidney=True,factors=True),schematic())
        idea=VGroup(label('Nearly the same genome',1.65,1.75,36),
                    label('factor mix helps\nchoose active genes',1.65,-.2,36,GREEN))
        self.add(idea)
        self.at('Specialized cells keep')
        self.play(Indicate(idea[0],color=WHITE,scale_factor=1.025),run_time=.7)
        self.at('their mix of transcription factors')
        self.play(Indicate(idea[1],color=GREEN,scale_factor=1.025),run_time=.7)
        self.at('To map those switches')
        self.play(FadeOut(idea),run_time=.4)
        self.play(FadeIn(heading('Test the candidate DNA')),Create(reporter_construct()[0]),run_time=.5)
        row=reporter_construct()
        self.at('candidate DNA pieces')
        self.play(FadeIn(VGroup(*row[1:4])),run_time=.5)
        self.at('a promoter and reporter gene')
        self.play(FadeIn(VGroup(*row[4:])),run_time=.65)
        self.finish()


class S11Controls(SpokenScene):
    def construct(self):
        w=window(kidney=True,factors=True)
        p,ax=reporter_axes('Compare the controls')
        construct=reporter_construct()
        intro=heading('Test in two cell types')
        schem=schematic()
        self.add(w,intro,construct,schem)
        self.at('test three upstream elements')
        self.play(Indicate(VGroup(*construct[1:4]),color=GREEN,scale_factor=1.04),run_time=.7)
        full=data_row(p,'A + B + C',.15,*REPORTER['A + B + C'])
        legend=bar_key()
        self.at('Promoter alone sets')
        self.play(FadeOut(construct),FadeOut(intro),FadeOut(schem),run_time=.25)
        self.add(ax,legend,full[0])
        baseline=data_row(p,'Promoter\nalone',1.25,1,1,blue=True)
        self.play(FadeIn(baseline),run_time=.7)
        self.at('the baseline control')
        b=badge('baseline control',3.3,1.25,BLUE,28)
        self.play(FadeIn(b),run_time=.45)
        self.at('Kidney cells serve')
        self.play(FadeIn(full[1]),run_time=.8)
        self.at('the tissue control')
        self.play(FadeOut(b),run_time=.2)
        self.play(FadeIn(badge('tissue control',2.4,-.5,BLUE,28)),run_time=.45)
        self.at('Kidney output stays flat')
        self.play(Indicate(full[1][1],color=BLUE,scale_factor=1.03),run_time=.7)
        self.at('lack a liver activator')
        reasons=label('missing activator',1.65,-1.85,28,GREEN)
        self.play(FadeIn(reasons),run_time=.5)
        self.at('or hold a repressor')
        self.play(FadeIn(label('or a repressor',1.65,-2.32,28,RED)),run_time=.5)
        self.finish()


class S12Necessary(SpokenScene):
    def construct(self):
        p,ax=reporter_axes('What is necessary?')
        self.add(window(kidney=True),ax,bar_key())
        self.add(label('full construct: liver 100',2.0,2.05,26,TEAL))
        rows=VGroup(*[data_row(p,name,y,*REPORTER[name]) for name,y in
                       [('Delete A',1.28),('Delete B',.25),('Delete C',-.78),('B alone',-1.81)]])
        self.at('Now delete each element')
        self.play(FadeIn(VGroup(*[r[0] for r in rows])),run_time=.6)
        self.at('Deleting element I')
        self.play(FadeIn(rows[0][1]),run_time=.65)
        self.at('Deleting element B collapses')
        self.play(FadeIn(rows[1][1]),run_time=.65)
        self.at('B is necessary')
        note=badge('necessary: 25× drop',3.3,.25,TEAL,28)
        self.play(FadeIn(note),run_time=.5)
        # C is part of the requested visual evidence, shown in the sentence gap.
        self.wait(.5)
        self.play(FadeIn(rows[2][1]),run_time=.5)
        self.at('Yet element B alone')
        self.play(FadeIn(rows[3][1]),run_time=.7)
        self.at('not sufficient')
        self.play(FadeIn(badge('not sufficient',3.6,-1.81,TEAL,28)),run_time=.45)
        self.finish()


class S13Combinatorial(SpokenScene):
    def construct(self):
        p,ax=reporter_axes('Combine the elements')
        self.add(window(kidney=True),ax)
        rows=VGroup(*[data_row(p,name,y,REPORTER[name][0]) for name,y in
                       [('B alone',1.55),('C alone',.65),('B + C',-.4),('B + C reversed',-1.5)]])
        self.add(rows[0],rows[1])
        additive=1+(REPORTER['B alone'][0]-1)+(REPORTER['C alone'][0]-1)
        multiplied=REPORTER['B alone'][0]*REPORTER['C alone'][0]
        marks=VGroup(*[DashedLine([p.pt(v,0)[0],-.75,0],[p.pt(v,0)[0],-.05,0],
                                   color=BLUE,dash_length=.08,stroke_width=3) for v in (additive,multiplied)])
        ex=label(f'additive: {additive} · multiplied: {multiplied}',3.7,1.2,26,BLUE)
        self.at('Combine elements B and C')
        self.play(FadeIn(rows[2][0]),Create(marks),FadeIn(ex),run_time=.65)
        self.at('output surges')
        self.play(GrowFromEdge(rows[2][1][0],LEFT),FadeIn(rows[2][1][1]),run_time=1.1)
        self.at('combinatorial control')
        note=label('combinatorial control',2.0,-2.15,28,TEAL)
        self.play(FadeIn(note),run_time=.5)
        self.at('do not prove the factors touch')
        self.play(FadeOut(note),run_time=.2)
        note=label('does not prove contact',2.0,-2.15,28)
        self.play(FadeIn(note),run_time=.5)
        self.at('Reversing B and C')
        self.play(FadeIn(rows[3]),run_time=.8)
        self.at('outside its native chromosome')
        self.play(FadeOut(note),run_time=.2)
        self.play(FadeIn(label('caveat: outside native chromosome',1.65,-2.15,26)),run_time=.5)
        self.finish()


class S14Idea(SpokenScene):
    def construct(self):
        self.add(window(factors=True,gauges=True),heading('Genes kept, read differently'),schematic())
        upper=construct_row(1.3,'upstream',True)
        lower=construct_row(-1.0,'upstream',False)
        self.add(upper,lower)
        self.at('Specialized cells do not throw')
        self.play(Indicate(upper[0],color=WHITE,scale_factor=1.01),Indicate(lower[0],color=WHITE,scale_factor=1.01),run_time=.8)
        self.at('The mix of activators')
        act=RoundedRectangle(width=.55,height=.55,corner_radius=.12,color=GREEN,fill_opacity=.35).move_to([-1.6,1.85,0])
        self.play(FadeIn(act),run_time=.5)
        self.at('and repressors')
        rep=Square(.55,color=RED,fill_opacity=.35).move_to([1.35,-.5,0])
        self.play(FadeIn(rep),lower[3].animate.set_color(WHITE).set_fill(opacity=0),run_time=.5)
        self.at('reading promoters and enhancers')
        loop=VMobject(color=WHITE,stroke_width=3).set_points_smoothly(
            [[-2.45,1.3,0],[-1.2,1.3,0],[.35,1.3,0],[.78,1.29,0],[.82,1.1,0],[.4,.85,0],[-.5,.75,0],[-1.4,.4,0],[-1.3,-.2,0],[-.4,-.4,0],[.4,-.2,0],[.75,.4,0],[.9,1.0,0],[1.0,1.22,0],[1.1,1.3,0]])
        loop.add_line_to(np.array([5.95,1.3,0]))
        self.play(Transform(upper[0],loop),VGroup(upper[4],upper[5]).animate.move_to([.35,1.3,0]),
                  act.animate.move_to([.78,1.8,0]),run_time=.8)
        self.at('helps build each cell type')
        self.play(FadeIn(label('factor mix + switches → cell type',1.65,-2.6,32)),run_time=.5)
        self.finish()


class S15End(EndCard):
    LINE = 'The mix of activators and repressors helps build each cell type.'
