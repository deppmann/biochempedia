"""A Strand Has a Direction — chapter 1.

The shared colour map is already recorded in CHAPTERS.md. Schematic blocks
only; no chemical structures. House label/stamp and affine Plot helpers follow
ap-chi-square/scenes.py. Bar geometry is computed from the supplied Rekvig
Table 1 values; the combinatorics is computed as 4 ** 10.
"""
from bp_style import *

ORANGE = "#F29E4C"
PURPLE = "#9A72AC"
BASE = {"A": BLUE, "T": GREEN, "C": ORANGE, "G": PURPLE, "U": GREEN}
COMPLEMENT = dict(A="T", T="A", C="G", G="C")
SEQ = "ACGT"
XS = (-3.6, -1.2, 1.2, 3.6)
DATA = (
    ("Human", (29.3, 30.0, 20.7, 20.0)),
    ("E. coli", (24.7, 23.6, 26.0, 25.7)),
    ("Sea urchin", (32.8, 32.1, 17.7, 17.3)),
    ("Wheat", (27.3, 27.1, 22.7, 22.8)),
    ("Yeast", (31.3, 32.9, 18.7, 17.1)),
    ("Virus φX174", (24.0, 31.2, 23.3, 21.5)),
)


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width + .45, height=t.height + .34,
                         corner_radius=.12, stroke_color=color, stroke_width=2,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


def schematic():
    return label("schematic", 5.45, 3.48, 22)


def base_tab(letter, width=1.12, height=.9, size=36):
    color = BASE.get(letter, TEXT)
    box = RoundedRectangle(width=width, height=height, corner_radius=.1,
                           stroke_color=YELLOW if letter == "U" else color,
                           stroke_width=3, fill_color=color, fill_opacity=.28)
    return VGroup(box, T(letter, size, color))


class Rail:
    """A block rail. Chemical details are deliberately absent.

    `reverse` changes phosphate placement and projection direction together,
    so the lower strand's 5' end is on the right. Every connector along a
    backbone is WHITE and solid; the independent crosslinks are YELLOW/dashed.
    """
    def __init__(self, seq=SEQ, xs=XS, y=1.65, reverse=False, compact=False, slots=False, tall=False):
        self.xs, self.y, self.reverse = xs, y, reverse
        sign = -1 if reverse else 1
        self.units, self.links, self.bases, self.sugars, self.phosphates = VGroup(), VGroup(), VGroup(), VGroup(), VGroup()
        # Review fix: full-size tabs are shorter and sit closer to the rail so the
        # YELLOW hydrogen-bond dashes between paired strands are clearly visible.
        sw, pw, off, depth = (.4, .16, .37, .83) if compact else (.65, .25, .82, .95)
        bw, bh, fs = (.68, .62, 26) if compact else (1.12, .72, 34)
        if tall:
            sw, pw, depth, bw, bh, fs = .9, .3, 2.65, 1.5, 1.5, 44
        for i, (x, b) in enumerate(zip(xs, seq)):
            p = Circle(pw, color=GOLD, fill_color=GOLD, fill_opacity=.45, stroke_width=3).move_to([x-sign*off, y, 0])
            s = RoundedRectangle(width=sw, height=sw, corner_radius=.07,
                                 color=WHITE, fill_color=WHITE, fill_opacity=.18, stroke_width=3).move_to([x, y, 0])
            intra = Line(p.get_center(), s.get_center(), color=WHITE, stroke_width=5).set_z_index(-1)
            stem = Line([x, y-sign*sw/2, 0], [x, y-sign*(depth-bh/2), 0], color=WHITE, stroke_width=4).set_z_index(-1)
            tab = base_tab(b, bw, bh, fs).move_to([x, y-sign*depth, 0])
            if slots:
                tab = VGroup(DashedVMobject(RoundedRectangle(width=bw, height=bh, corner_radius=.1, color=TEXT), num_dashes=16), T("?", fs)).move_to(tab)
            self.units.add(VGroup(intra, stem, p, s, tab))
            self.bases.add(tab); self.sugars.add(s); self.phosphates.add(p)
        for a, b in zip(xs[:-1], xs[1:]):
            start, end = ([a, y, 0], [b-off, y, 0]) if not reverse else ([a+off, y, 0], [b, y, 0])
            self.links.add(Line(start, end, color=WHITE, stroke_width=5).set_z_index(-1))
        # Exposed 3' growth site, attached to the terminal sugar.
        x3 = xs[0] if reverse else xs[-1]
        dx = -.47 if reverse else .47
        self.oh = RoundedRectangle(width=.3, height=.36, corner_radius=.05,
                                   color=TEAL, fill_color=TEAL, fill_opacity=.75).move_to([x3+dx, y, 0])
        self.all = VGroup(self.links, self.units, self.oh)


def ends(y=1.65, reverse=False, full=False):
    a, b = ("3′", "5′") if reverse else ("5′", "3′")
    if full:
        a, b = ("3′ end (−OH)", "5′ end (phosphate)") if reverse else ("5′ end (phosphate)", "3′ end (−OH)")
    return VGroup(label(a, -4.7, y+(.95 if y > 0 else -.95), 30, TEAL if reverse else GOLD),
                  label(b, 4.7, y+(.95 if y > 0 else -.95), 30, GOLD if reverse else TEAL))


def crosslinks(top, bottom):
    return VGroup(*[DashedLine(a.get_bottom(), b.get_top(), dash_length=.08,
                              color=YELLOW, stroke_width=4.5) for a, b in zip(top.bases, bottom.bases)])


def double_world(seq=SEQ, xs=XS, topy=1.65, bottomy=-1.65, compact=False):
    top = Rail(seq, xs, topy, compact=compact)
    bottom = Rail("".join(COMPLEMENT[b] for b in seq), xs, bottomy, True, compact)
    h = crosslinks(top, bottom)
    return top, bottom, h


def banner(single=False):
    # Compact but rebuilt at readable label sizes; no scaled-down text.
    xs = (-4.3, -3.2, -2.1, -1.0)
    a, b, h = double_world(xs=xs, topy=3.5, bottomy=.5, compact=True)
    # These miniatures are drawings, not labels: remove their letters before
    # scaling so FadeIn cannot restore unreadable text.
    for rail in (a,b):
        for tab in rail.bases:
            tab.remove(tab[1])
    art = VGroup(a.all, b.all, h).scale(.25).move_to([-4.9, 2.98, 0])
    if single:
        b.all.set_opacity(.12); h.set_opacity(.12)
    return VGroup(art, label("DNA · schematic", -.65, 2.83, 22))


class Plot:
    """The reference film's affine data-to-scene plotting helper."""
    def __init__(self, box, xr, yr, xticks=(), yticks=()):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr
        self.parts = VGroup(Line(self.pt(xr[0], yr[0]), self.pt(xr[1], yr[0]), color=GREY, stroke_width=2),
                            Line(self.pt(xr[0], yr[0]), self.pt(xr[0], yr[1]), color=GREY, stroke_width=2))
        for v, s in yticks:
            p = self.pt(xr[0], v)
            self.parts.add(Line(p, p+LEFT*.1, color=GREY), T(s, 22).next_to(p, LEFT, buff=.13))
    def pt(self, x, y):
        return np.array([self.x0 + (x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0 + (y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0), 0.])


class Composition:
    def __init__(self, n=5):
        self.p = Plot((-5.8, 6.0, -2.32, 1.68), (0, n), (0, 40), yticks=[(x, str(x)) for x in (0, 20, 40)])
        self.axes = VGroup(self.p.parts, label("% of bases", -4.95, 2.08, 24))
        self.groups, self.matches, self.names = VGroup(), VGroup(), VGroup()
        width = (self.p.x1-self.p.x0)/n
        self.centres = []
        for i, (name, values) in enumerate(DATA[:n]):
            cx = self.p.pt(i+.5, 0)[0]; self.centres.append(cx)
            bars = VGroup()
            bw = width*.17
            offsets = (-1.65, -.55, .55, 1.65)
            for key, value, offset in zip("ATGC", values, offsets):
                x = cx + offset*bw
                h = self.p.pt(0, value)[1]-self.p.y0
                bars.add(Rectangle(width=bw*.9, height=h, stroke_width=1.3,
                                   color=BASE[key], fill_color=BASE[key], fill_opacity=.8)
                         .move_to([x, self.p.y0+h/2, 0]))
            self.groups.add(bars)
            self.names.add(label(name.replace(" ", "\n") if name in ("Sea urchin", "Virus φX174") else name, cx, -2.78, 22))
            match = VGroup()
            for j in (0, 2):
                y = max(bars[j].get_top()[1], bars[j+1].get_top()[1])+.23
                match.add(label("≈", (bars[j].get_x()+bars[j+1].get_x())/2, y, 25))
            self.matches.add(match)
        self.legend = VGroup(*[VGroup(Square(.18, fill_color=BASE[k], fill_opacity=1, stroke_width=0), T(k, 24, BASE[k])).arrange(RIGHT, buff=.1) for k in "ATGC"]).arrange(RIGHT, buff=.3).move_to([3.75, 2.83, 0])
        self.source = label("computed · Rekvig (2019), Table 1", 0, -3.48, 22)
        self.all = VGroup(self.axes, self.groups, self.names, self.legend, self.source)


def prediction():
    xs = (-2.7, 0, 2.7)
    a = Rail("AGC", xs, 1.65)
    b = Rail("???", xs, -1.65, reverse=True, slots=True)
    tags = VGroup(ends(), ends(-1.65, True))
    q = label("Predict: top 5′-AGC-3′.\nWrite partner, 5′ first.", 0, -3.05, 34)
    # Put the lower end tags beside the rail, leaving a full question zone.
    tags[1][0].move_to([-4.7, -1.65, 0]); tags[1][1].move_to([4.7, -1.65, 0])
    return a, b, tags, q


class S00Title(TitleCard):
    TITLE = "A Strand Has a Direction"
    LESSON = "Nucleic Acids and Proteins: The Order Is the Message"
    def construct(self):
        a, b, h = double_world(seq="ACGTACGTAC", xs=np.linspace(-4.95,4.95,10), compact=True)
        art = VGroup(a.all, b.all, h).set_opacity(.25)
        title = label(self.TITLE, 0, .15, 48)
        title.add_background_rectangle(color=BG, opacity=1, buff=.15)
        title.layout_ok = "opaque title panel deliberately overlays the dim background rails"
        lesson = label("Nucleic Acids and Proteins:\nThe Order Is the Message", 0, 2.93, 24)
        brand = label(SITE_NAME, 0, -3.25, 22, TEAL)
        self.add(art)
        self.play(FadeIn(title), FadeIn(lesson), FadeIn(brand), run_time=.4)
        self.wait(.8)
        self.play(h.animate.set_opacity(.55), rate_func=there_and_back, run_time=.5)
        self.wait(.3)


class S01Question(SpokenScene):
    def construct(self):
        a, b, h = double_world(seq="ACGTACGTAC", xs=np.linspace(-4.95, 4.95, 10), compact=True)
        self.add(a.all, b.all, h, schematic())
        self.at("Keep one strand")
        self.play(FadeOut(h), FadeOut(b.all, shift=DOWN*1.5), run_time=1.2)
        q = label("One strand left.\nRebuild it, and which way?", 0, -1.2, 40)
        self.at("Could you rebuild")
        self.play(FadeIn(q), run_time=.55)
        self.at("And which way")
        self.play(Indicate(a.all, scale_factor=1.025, color=TEXT), run_time=.6)
        count = label(f"10 bases → {4**10:,} orders\ncomputed: 4^10", 0, -3.0, 28, GOLD)
        self.at("Even a 10")
        self.play(FadeIn(count), run_time=.55)
        self.finish()


class S02Nucleotide(SpokenScene):
    def construct(self):
        old = Rail("ACGTACGTAC", np.linspace(-4.95,4.95,10), compact=True)
        self.add(old.all, schematic())
        p = Circle(.63, color=GOLD, fill_color=GOLD, fill_opacity=.35).move_to([-3.75,.8,0])
        sugar = RegularPolygon(5, start_angle=PI/2, color=WHITE, fill_color=WHITE, fill_opacity=.25).scale(.9).move_to([0,.8,0])
        tab = base_tab("A", 1.65, 1.35, 46).move_to([3.7,.8,0])
        bridges = VGroup(Line([-3.1,.8,0],[-.9,.8,0],color=WHITE,stroke_width=6), Line([.9,.8,0],[2.86,.8,0],color=WHITE,stroke_width=6))
        self.at("Zoom into one building block")
        self.play(ReplacementTransform(old.all, VGroup(p,sugar,tab,bridges)),run_time=1.1)
        self.at("a nucleotide")
        self.play(FadeIn(label("nucleotide",0,2.75,36)),run_time=.4)
        self.at("a phosphate")
        self.play(FadeIn(label("phosphate",-3.75,-.55,30,GOLD)),run_time=.4)
        self.at("5")
        self.play(FadeIn(label("deoxyribose\nsugar",0,-.75,30)),run_time=.4)
        self.at("and a base")
        name = label("A (adenine)",3.7,-.65,30,BLUE)
        self.play(FadeIn(name),FadeIn(label("base",3.7,1.95,30)),run_time=.35)
        # The four possible tabs are the narrated base alternatives, shown one
        # at a time in the same slot rather than adding another set of objects.
        for letter, word in (("T","thymine"),("C","cytosine"),("G","guanine")):
            self.play(Transform(tab,base_tab(letter,1.65,1.35,46).move_to(tab)),
                      Transform(name,label(f"{letter} ({word})",3.7,-.65,30,BASE[letter])),run_time=.38)
        self.at("Sugar and phosphate repeat unchanged")
        bracket = Brace(VGroup(p,sugar),DOWN,buff=1.6,color=TEXT)
        self.play(p.animate.set_opacity(.5),sugar.animate.set_opacity(.5),Create(bracket),run_time=.5)
        self.at("so the order of bases")
        self.play(FadeIn(label("base order = information",0,-3.0,34)),Indicate(tab,scale_factor=1.08),run_time=.5)
        self.finish()


class S03Backbone(SpokenScene):
    def construct(self):
        a=Rail(tall=True)
        self.add(schematic())
        self.at("Nucleotides link")
        self.play(LaggedStart(*[FadeIn(u,shift=RIGHT*.3) for u in a.units],lag_ratio=.18),FadeIn(a.oh),run_time=1.5)
        self.play(Create(a.links),run_time=.7)
        self.at("Strong covalent bonds")
        title=label("covalent bonds",0,3.0,34)
        self.play(FadeIn(title),Indicate(a.links,color=WHITE,scale_factor=1.025),run_time=.6)
        self.at("join each sugar")
        self.play(Indicate(a.sugars[1],color=WHITE),Indicate(a.phosphates[2],color=GOLD),run_time=.65)
        self.at("Those solid links")
        self.play(Transform(title,label("covalent: sugar-phosphate backbone",0,3.0,30)),run_time=.5)
        self.at("holding the base order intact")
        self.play(FadeIn(label("A     C     G     T",0,-3.0,38)),run_time=.5)
        self.finish()


class S04Direction(SpokenScene):
    def construct(self):
        a=Rail()
        enlarged=Rail(tall=True)
        self.add(enlarged.all,schematic())
        left=label("5′ end (phosphate)",-4.15,2.8,30,GOLD)
        right=label("3′ end (−OH)",4.15,2.8,30,TEAL)
        incoming=Rail("A",(0,),y=-1.5)
        self.at("Every unit faces the same way")
        arrows=VGroup(*[Arrow([x-.6,-.15,0],[x+.6,-.15,0],buff=0,color=TEXT,stroke_width=3) for x in XS])
        self.play(ReplacementTransform(enlarged.all,a.all),run_time=.6)
        self.play(FadeIn(arrows),run_time=.4)
        self.at("The 5' end")
        self.play(FadeOut(arrows),FadeIn(left),Indicate(a.phosphates[0],color=GOLD),run_time=.5)
        # An unsuccessful approach is shown before naming the sole growth end.
        self.play(FadeIn(incoming.all),run_time=.35)
        self.play(incoming.all.animate.move_to([-4.5,-1.0,0]),run_time=.8)
        no=Cross(incoming.all,stroke_color=RED,stroke_width=5)
        no.layout_ok = "intentional rejection cross over the incoming nucleotide"
        self.play(Create(no),run_time=.3)
        self.at("The 3' end")
        self.play(FadeIn(right),Indicate(a.oh,color=TEAL),FadeOut(no),run_time=.5)
        self.play(incoming.all.animate.move_to([3.6,-1.25,0]),run_time=1.0)
        self.at("New units attach only")
        self.play(a.all.animate.shift(LEFT*1.6),FadeOut(left),FadeOut(right),run_time=.5)
        new=Rail("A",(4.4,),y=1.65)
        bond=Line([2.0,1.65,0],[3.58,1.65,0],color=WHITE,stroke_width=5)
        self.play(ReplacementTransform(incoming.all,new.all),FadeOut(a.oh),Create(bond),run_time=.85)
        self.at("so a strand grows")
        arrow=VGroup(Arrow([-5.4,-1.0,0],[4.7,-1.0,0],color=TEAL,buff=0),label("grows 5′ → 3′ only",0,-1.7,34,TEAL))
        self.play(FadeIn(arrow),run_time=.55)
        self.at("Without that 3' hydroxyl")
        self.play(FadeOut(new.oh),run_time=.35)
        stop=stamp("no 3′ −OH → growth stops",0,-2.95,RED,30)
        # Review fix: the blocked unit is a whole nucleotide waiting beside the
        # capped 3' end, not a lone base under A (which read as base pairing).
        blocked=Rail("T",(6.3,),y=1.65).units
        self.play(FadeIn(blocked),run_time=.3)
        self.at("growth stops")
        cross=Cross(blocked,stroke_color=RED,stroke_width=5)
        cross.layout_ok = "intentional rejection cross over the blocked addition"
        self.play(Create(cross),FadeIn(stop),run_time=.35)
        self.play(FadeOut(blocked),FadeOut(cross),run_time=.3)
        self.finish()


class S05Partner(SpokenScene):
    def construct(self):
        a,b,h=double_world()
        tags=VGroup(ends(),ends(-1.65,True))
        self.add(a.all,tags[0],schematic())
        self.at("Now a second strand")
        self.play(FadeIn(b.all,shift=RIGHT*.8),FadeIn(tags[1]),run_time=1.1)
        direction=VGroup(Arrow([-3.8,2.55,0],[3.8,2.55,0],color=TEXT,buff=0),Arrow([3.8,-2.55,0],[-3.8,-2.55,0],color=TEXT,buff=0))
        self.at("pointing the opposite way")
        self.play(FadeIn(direction),run_time=.6)
        name=label("antiparallel",0,3.35,32)
        self.at("That layout")
        self.play(FadeIn(name),run_time=.4)
        self.play(Create(h),run_time=.7)
        self.at("Weak hydrogen bonds")
        self.play(FadeOut(name),FadeIn(label("hydrogen bonds: across strands",0,3.35,28,YELLOW)),run_time=.5)
        self.at("A with T")
        self.play(Indicate(VGroup(a.bases[0],b.bases[0]),color=YELLOW,scale_factor=1.07),run_time=.5)
        self.at("C with G")
        self.play(Indicate(VGroup(a.bases[1],b.bases[1]),color=YELLOW,scale_factor=1.07),run_time=.5)
        self.at("Hydrogen bonds act only across strands")
        self.play(Indicate(h,color=YELLOW,scale_factor=1.02),run_time=.6)
        along=label("covalent: along backbone",0,-3.4,28)
        self.at("never along a backbone")
        self.play(FadeIn(along),run_time=.5)
        self.at("So strands can unzip")
        self.play(FadeOut(h),a.all.animate.shift(UP*.23),b.all.animate.shift(DOWN*.23),run_time=.7)
        self.at("without breaking either message")
        self.play(Indicate(a.links,color=WHITE,scale_factor=1.02),Indicate(b.links,color=WHITE,scale_factor=1.02),run_time=.6)
        self.play(a.all.animate.shift(DOWN*.23),b.all.animate.shift(UP*.23),FadeIn(h),run_time=.7)
        self.at("That is the core idea")
        self.play(FadeOut(direction),FadeOut(along),run_time=.4)
        self.at("Base order carries the message")
        self.play(FadeIn(label("base order = message",0,-3.0,32)),run_time=.45)
        self.at("pairing makes it copyable")
        self.play(Indicate(h,color=YELLOW,scale_factor=1.02),run_time=.5)
        self.finish()


class S06Question(SpokenScene):
    def construct(self):
        olda,oldb,oldh=double_world()
        self.add(olda.all,oldb.all,oldh,schematic())
        a,b,tags,q=prediction()
        self.at("Try rebuilding a partner")
        self.play(ReplacementTransform(olda.all,a.all),ReplacementTransform(oldb.all,b.all),FadeOut(oldh),FadeIn(tags),run_time=1.0)
        self.at("The top strand reads")
        self.play(Indicate(a.bases,color=TEXT,scale_factor=1.035),run_time=.6)
        self.at("Write its partner strand")
        self.play(FadeIn(q),run_time=.5)
        self.finish()


class S07Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        a,b,tags,q=prediction()
        self.add(a.all,b.all,tags,q,schematic())
        self.wait(5)


class S08Reveal(SpokenScene):
    def construct(self):
        a,b,tags,q=prediction()
        self.add(a.all,b.all,tags,q,schematic())
        correct=label("5′-GCT-3′",0,-3.05,40)
        filled=Rail("TCG",(-2.7,0,2.7),-1.65,True)
        h=crosslinks(a,filled)
        self.at("The partner is")
        self.play(ReplacementTransform(q,correct),run_time=.4)
        for i in range(3):
            self.play(Transform(b.bases[i],filled.bases[i]),Create(h[i]),run_time=.35)
        self.at("Pairing across fills in")
        for i in range(3):
            self.play(Indicate(VGroup(a.bases[i],b.bases[i]),color=YELLOW,scale_factor=1.04),run_time=.35)
        wrong=stamp("5′-TCG-3′",0,3.32,RED,28)
        self.play(FadeIn(wrong),run_time=.25)
        cross=Cross(wrong,stroke_color=RED,stroke_width=4)
        cross.layout_ok = "intentional strike-through of the wrong strand direction"
        self.play(Create(cross),run_time=.3)
        self.at("Read from the 5' end")
        self.play(FadeOut(wrong),FadeOut(cross),run_time=.3)
        read=Arrow([3.4,-2.35,0],[-3.4,-2.35,0],buff=0,color=GOLD)
        self.play(GrowArrow(read),run_time=.55)
        for i in (2,1,0):
            self.play(Indicate(b.bases[i],color=GOLD,scale_factor=1.08),run_time=.35)
        self.at("and the order reverses")
        self.play(Indicate(correct,color=GOLD,scale_factor=1.06),run_time=.5)
        self.finish()


class S09Chargaff(SpokenScene):
    def construct(self):
        a,b,h=double_world("AGC",(-2.7,0,2.7))
        carried=VGroup(a.all,b.all,h)
        self.add(carried)
        chart=Composition()
        ban=banner()
        self.at("Base pairing leaves a clear pattern")
        self.play(ReplacementTransform(carried,ban),FadeIn(chart.axes),FadeIn(chart.legend),FadeIn(chart.names),FadeIn(chart.source),run_time=.9)
        self.play(LaggedStart(*[GrowFromEdge(g,DOWN) for g in chart.groups],lag_ratio=.12),run_time=1.4)
        self.at("Across five organisms")
        self.play(FadeIn(chart.matches),run_time=.45)
        self.at("a closely matches T")
        self.play(*[Indicate(VGroup(g[0],g[1]),color=TEXT,scale_factor=1.025) for g in chart.groups],run_time=.6)
        self.at("G closely matches C")
        self.play(*[Indicate(VGroup(g[2],g[3]),color=TEXT,scale_factor=1.025) for g in chart.groups],run_time=.6)
        lo=sum(DATA[1][1][:2]); hi=sum(DATA[2][1][:2])
        shares=label(f"A + T:  {lo:.1f}% (E. coli) → {hi:.1f}% (sea urchin)",0,3.5,25)
        self.at("Their")
        self.play(FadeIn(shares),run_time=.5)
        self.at("so the four bases are not equal")
        self.play(Indicate(chart.groups[1],color=TEXT,scale_factor=1.025),Indicate(chart.groups[2],color=TEXT,scale_factor=1.025),run_time=.6)
        self.at("Yet paired bars stay close")
        self.play(Indicate(chart.matches,color=YELLOW,scale_factor=1.035),run_time=.65)
        self.finish()


class S10Phix(SpokenScene):
    def construct(self):
        old=Composition()
        ban=banner()
        self.add(old.all,old.matches,ban)
        chart=Composition(6)
        self.at("Now add a sixth sample")
        self.play(ReplacementTransform(old.axes,chart.axes),ReplacementTransform(old.groups, VGroup(*chart.groups[:5])),ReplacementTransform(old.names,VGroup(*chart.names[:5])),FadeOut(old.matches),run_time=.85)
        self.play(FadeIn(chart.names[5]),GrowFromEdge(chart.groups[5],DOWN),run_time=.75)
        bars=chart.groups[5]
        x=bars[1].get_right()[0]+.10
        y0=bars[0].get_top()[1]; y1=bars[1].get_top()[1]
        gap=VGroup(Line([x,y0,0],[x,y1,0],color=RED,stroke_width=4),Line([x-.12,y0,0],[x+.12,y0,0],color=RED,stroke_width=4),Line([x-.12,y1,0],[x+.12,y1,0],color=RED,stroke_width=4))
        ratio=label(f"A/T = {DATA[5][1][0]/DATA[5][1][1]:.2f}",3.7,2.05,28,RED)
        self.play(Create(gap),FadeIn(ratio),run_time=.5)
        self.at("Its A and T bars")
        self.play(Indicate(VGroup(bars[0],bars[1]),color=RED,scale_factor=1.03),run_time=.6)
        self.at("That mismatch indicates")
        later=label("φX174: later work",0,3.5,24)
        self.play(FadeIn(later),run_time=.4)
        self.at("It carries single")
        self.play(ReplacementTransform(ban,banner(single=True)),FadeIn(stamp("single strand",3.75,3.5,RED,24)),run_time=.6)
        self.finish()


def comparison():
    headers=VGroup(label("DNA",-3.25,2.85,38),label("RNA",3.25,2.85,38))
    divider=Line([0,-2.5,0],[0,2.5,0],color=GREY,stroke_width=2)
    sugars=VGroup(chip("deoxyribose",WHITE,30).move_to([-3.25,1.6,0]),chip("ribose",TEAL,30).move_to([3.25,1.6,0]))
    bases=VGroup(base_tab("T").move_to([-3.25,.2,0]),base_tab("U").move_to([3.25,.2,0]))
    names=VGroup(label("thymine",-3.25,-.65,28,GREEN),label("uracil",3.25,-.65,28,GREEN))
    left=double_world("AT",(-4.05,-2.45),topy=-.7,bottomy=-3.3,compact=True)
    # Drawing-only miniature strands, attached to full-size labels.
    for rail in left[:2]:
        for tab in rail.bases:
            tab.remove(tab[1])
    dna=VGroup(left[0].all,left[1].all,left[2]).scale(.48).move_to([-3.25,-1.85,0])
    r=Rail("AUCG",(2.05,2.85,3.65,4.45),y=-1.85,compact=True)
    for tab in r.bases:
        tab.remove(tab[1])
    rna=r.all.scale(.7).move_to([3.25,-1.85,0])
    strandlabels=VGroup(label("usually double-stranded",-3.25,-3.0,26),label("usually single-stranded",3.25,-3.0,26))
    return headers,divider,sugars,bases,names,dna,rna,strandlabels


def hairpin():
    # A deliberately schematic block chain, with its single covalent rail
    # following right-angle segments. No molecular or quantitative curve.
    positions=((-1.75,1.0),(.0,1.0),(1.75,1.0),(2.8,.0),(1.75,-1.0),(.0,-1.0),(-1.75,-1.0))
    letters="ACGACGU"  # A–U, C–G and G–C face across this one folded strand.
    tabs=VGroup(*[base_tab(k,.85,.7,28).move_to([x,y-.7,0]) for k,(x,y) in zip(letters,positions)])
    links=VGroup(*[Line(a.get_boundary_point(b.get_center()-a.get_center()),b.get_boundary_point(a.get_center()-b.get_center()),color=WHITE,stroke_width=4).set_z_index(-1) for a,b in zip(tabs[:-1],tabs[1:])])
    hb=VGroup(*[DashedLine(tabs[i].get_bottom(),tabs[6-i].get_top(),color=YELLOW,dash_length=.12,stroke_width=3) for i in (0,1)])
    VGroup(tabs,links,hb).scale(1.4).move_to([.5,-.4,0])
    return tabs,links,hb


class S11DnaRna(SpokenScene):
    def construct(self):
        old=Composition(6); ban=banner(single=True)
        self.add(old.all,ban)
        head,divider,sugars,bases,names,dna,rna,sl=comparison()
        self.at("DNA also has a close cousin")
        self.play(FadeOut(old.all),FadeOut(ban),FadeIn(head),Create(divider),FadeIn(sugars[0]),FadeIn(bases[0]),FadeIn(names[0]),FadeIn(dna),FadeIn(sl[0]),run_time=.8)
        self.at("RNA uses ribose sugar")
        self.play(FadeIn(sugars[1]),run_time=.45)
        self.at("replaces thymine with uracil")
        self.play(TransformFromCopy(bases[0],bases[1]),FadeIn(names[1]),run_time=.55)
        self.at("and is usually single")
        self.play(FadeIn(rna),FadeIn(sl[1]),run_time=.55)
        tabs,links,hb=hairpin()
        explain=VGroup(label("RNA can pair with itself",0,2.9,34),label("schematic",5.45,3.48,22))
        self.at("Even alone")
        self.play(FadeOut(VGroup(head,divider,sugars,bases,names,dna,sl)),ReplacementTransform(rna,VGroup(tabs,links)),FadeIn(explain),run_time=.75)
        self.at("fold and pair")
        pairlabel=label("A–U",-5.1,-.4,30,YELLOW)
        self.play(Create(hb),FadeIn(pairlabel),run_time=.5)
        self.at("It can also pair with DNA")
        # Retain the RNA upper segment; turn the lower facing segment into DNA
        # and change its U to T to show the narrated cross-molecule pairing.
        self.play(Transform(tabs[6],base_tab("T",1.19,.98,39.2).move_to(tabs[6])),FadeOut(links[2]),FadeOut(links[3]),FadeOut(tabs[3]),
                  Transform(explain[0],label("RNA can also pair with DNA",0,2.9,34)),Transform(pairlabel,label("A–T",-5.1,-.4,30,YELLOW)),run_time=.6)
        self.play(FadeIn(label("RNA",-5.1,1.0,28)),FadeIn(label("DNA",-5.1,-1.8,28)),run_time=.3)
        self.finish()


class S12Idea(SpokenScene):
    def construct(self):
        a,b,h=double_world()
        self.add(a.all,ends(),schematic())
        self.at("So one strand really can rebuild")
        bottomends=ends(-1.65,True)
        b.oh.move_to([XS[-1]-.47,-1.65,0])
        self.play(FadeIn(b.units[3]),FadeIn(b.oh),FadeIn(bottomends[1]),Create(h[3]),run_time=.5)
        for i in (2,1,0):
            self.play(FadeIn(b.units[i]),Create(b.links[i]),Create(h[i]),
                      b.oh.animate.move_to([XS[i]-.47,-1.65,0]),run_time=.45)
        self.play(FadeIn(bottomends[0]),run_time=.35)
        read=Arrow([-3.7,2.6,0],[3.7,2.6,0],color=GOLD,buff=0)
        self.at("once read from its five prime end")
        self.play(GrowArrow(read),run_time=.65)
        line=label("base order = information",0,-3.3,32)
        self.at("The order of bases")
        self.play(FadeIn(line),run_time=.5)
        self.at("Pairing across opposite")
        lower=Arrow([3.7,-2.6,0],[-3.7,-2.6,0],color=TEAL,buff=0)
        self.play(GrowArrow(lower),run_time=.6)
        self.at("lets a cell copy it")
        self.play(Transform(line,label("base order = information\nantiparallel pairing = copyable",0,-3.15,30)),Indicate(h,color=YELLOW,scale_factor=1.02),run_time=.6)
        self.finish()


class S13End(EndCard):
    LINE = "Base order is the message; opposite-running pairing makes it copyable."

    def construct(self):
        mascot = hex_mascot(2.0)
        line = T(self.LINE.replace("; ", ";\n"), size=40, font=TITLE_FONT, line_spacing=1.2)
        fit(line, max_w=11.5)
        address = T(SITE_HOST, size=22, color=TEAL)
        VGroup(mascot, line, address).arrange(DOWN, buff=.4)
        self.play(FadeIn(mascot), FadeIn(line), run_time=.7)
        self.play(FadeIn(address), run_time=.35)
        shoulder = mascot.arm.get_start()
        for _ in range(2):
            self.play(Rotate(mascot.arm, angle=-.55, about_point=shoulder),
                      rate_func=there_and_back, run_time=.45)
        self.finish()
