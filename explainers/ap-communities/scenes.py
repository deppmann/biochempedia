"""Chapter 1: Who Lives Here, and How Evenly?

House labels, affine Plot helper and cards follow ap-chi-square/scenes.py.
The shared concept colours are already recorded in CHAPTERS.md.
Every probability, bar, ceiling, point, mean and SE is computed here.
Flower arrangements are schematic; quadrat counts are the supplied simulation.
"""
import csv
from pathlib import Path
from types import SimpleNamespace

from bp_style import *

ORANGE = "#F29E4C"
PINK = "#E58FB8"   # wildflower species 5 (quadrat meadows only); RED is reserved for net harm
SPECIES = (GREEN, BLUE, PURPLE, YELLOW, PINK)
EVEN = (25, 25, 25, 25)
UNEVEN = (70, 10, 10, 10)
COMPARISONS = ((100,), UNEVEN, (40, 40, 10, 10), (40, 30, 20, 10), EVEN)
DATA = Path(__file__).resolve().parents[2] / "docs/expansion/ap-biology/audit/ap-communities/data/quadrats.csv"
with DATA.open() as f:
    QUADRATS = {s: [] for s in "ABC"}
    for row in csv.DictReader(f):
        QUADRATS[row["meadow"]].append(tuple(int(row[f"sp{i}"]) for i in range(1, 6)))


def match(counts):
    n = np.asarray(counts, dtype=float)
    return float(np.sum((n / n.sum()) ** 2))


def index(counts):
    return 1 - match(counts)


VALUES = {s: np.array([index(c) for c in QUADRATS[s]]) for s in "ABC"}
MEANS = {s: float(v.mean()) for s, v in VALUES.items()}
SES = {s: float(v.std(ddof=1) / np.sqrt(len(v))) for s, v in VALUES.items()}
LIMITS = {s: (MEANS[s] - 2 * SES[s], MEANS[s] + 2 * SES[s]) for s in "ABC"}
assert [(round(MEANS[s], 3), round(SES[s], 3)) for s in "ABC"] == [(.758, .012), (.427, .033), (.761, .004)]


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width + .42, height=t.height + .3,
                         corner_radius=.12, stroke_color=color, stroke_width=2,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


class Plot:
    """The reference film's affine plot geometry; no hand-drawn data curves."""
    def __init__(self, box, xr, yr, xticks=(), yticks=()):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr
        self.parts = VGroup(
            Line(self.pt(xr[0], yr[0]), self.pt(xr[1], yr[0]), color=TEXT, stroke_width=2),
            Line(self.pt(xr[0], yr[0]), self.pt(xr[0], yr[1]), color=TEXT, stroke_width=2))
        for v, s in xticks:
            p = self.pt(v, yr[0])
            self.parts.add(Line(p, p + DOWN * .1, color=TEXT), T(s, 28).next_to(p, DOWN, buff=.18))
        for v, s in yticks:
            p = self.pt(xr[0], v)
            self.parts.add(Line(p, p + LEFT * .1, color=TEXT), M(s, 28).next_to(p, LEFT, buff=.15))

    def pt(self, x, y):
        return np.array([self.x0 + (x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0 + (y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0), 0.])


def flower_field(counts, x, y, w, h, seed=4, moving=True):
    """Exact number of schematic flower dots; deterministic spatial mixing."""
    rng = np.random.default_rng(seed)
    n = sum(counts)
    cols = 15 if n == 60 else int(np.ceil(np.sqrt(n * w / h)))
    rows = int(np.ceil(n / cols))
    slots = [(i % cols, i // cols) for i in range(n)]
    rng.shuffle(slots)
    dots = VGroup()
    j = 0
    for count, color in zip(counts, SPECIES):
        for _ in range(count):
            c, r = slots[j]
            p = np.array([x + (c / max(cols-1, 1) - .5)*(w-.3),
                          y + (.5-r/max(rows-1, 1))*(h-.3), 0.])
            p += np.array([rng.uniform(-.025, .025), rng.uniform(-.025, .025), 0])
            d = Dot(p, radius=min(.073, w/(cols*3.5)), color=color)
            if moving:
                phase = rng.uniform(0, TAU)
                d.age = 0.
                def sway(m, dt, p=p.copy(), phase=phase):
                    m.age += dt
                    m.move_to(p + np.array([.028*np.sin(1.4*m.age+phase), .014*np.sin(1.1*m.age+phase), 0]))
                d.add_updater(sway)
            dots.add(d)
            j += 1
    frame = Rectangle(width=w, height=h, stroke_color=WHITE, stroke_width=2,
                      fill_color=GREEN, fill_opacity=.035).move_to([x, y, 0])
    return VGroup(frame, dots)


def meadows(counts=False, moving=True):
    a = flower_field(EVEN, -4.65, 1.85, 2.25, 2.25, moving=moving)
    b = flower_field(UNEVEN, -4.65, -1.65, 2.25, 2.25, seed=7, moving=moving)
    names = VGroup(label("Meadow 1 · N = 100", -4.65, 3.28, 28),
                   label("Meadow 2 · N = 100", -4.65, -.22, 28))
    nums = VGroup()
    if counts:
        nums.add(label("25 / 25 / 25 / 25", -4.65, .4, 26),
                 label("70 / 10 / 10 / 10", -4.65, -3.1, 26))
    tag = label("schematic", -4.65, -3.62, 28)
    return SimpleNamespace(a=a, b=b, names=names, nums=nums, tag=tag,
                           all=VGroup(a, b, names, nums, tag))


def single_meadow():
    field = flower_field(EVEN, -4.45, -.15, 4.05, 4.05)
    names = VGroup(label("Meadow 1 · N = 100", -4.45, 2.55),
                   label("schematic", -4.45, -2.65))
    return SimpleNamespace(field=field, all=VGroup(field, names))


def shares(counts, x, y, width=7.3, height=.62):
    pieces = VGroup()
    left = x - width/2
    for n, color in zip(counts, SPECIES):
        w = width*n/sum(counts)
        pieces.add(Rectangle(width=w, height=height, fill_color=color, fill_opacity=.8,
                             stroke_width=1, stroke_color=BG).move_to([left+w/2, y, 0]))
        left += w
    return pieces


def formula(large=False, compact=False):
    if compact:
        bits = VGroup(T("Diversity Index",26,TEAL),M("= 1 −",26),M("Σ (n/N)²",26,ORANGE,t2c={"N":WHITE}))
        return bits.arrange(RIGHT,buff=.16).move_to([2.45,3.60,0])
    size = 36 if large else 28
    name = label("Diversity Index", 2.15, 3.22, size, TEAL)
    bits = VGroup(M("= 1 −", size), M("Σ (n/", size, ORANGE), M("N", size, WHITE), M(")²", size, ORANGE))
    bits.arrange(RIGHT, buff=.10)
    bits[1:].shift(RIGHT * .16)   # a space between "−" and "Σ", as on the formula sheet
    bits.move_to([2.15, 2.65, 0])
    return VGroup(name, bits)


def unit_bar(y=-.5):
    x0, width = -1.65, 7.6
    p = match(EVEN)
    outline = Rectangle(width=width, height=.95, color=WHITE, stroke_width=2).move_to([x0+width/2,y,0])
    same = Rectangle(width=width*p, height=.95, stroke_width=0, fill_color=ORANGE, fill_opacity=.85)
    same.move_to([x0+width*p/2,y,0])
    diff = Rectangle(width=width*(1-p), height=.95, stroke_width=0, fill_color=TEAL, fill_opacity=.85)
    diff.move_to([x0+width*p+width*(1-p)/2,y,0])
    ticks = VGroup(label("0",x0,y-.85,28,WHITE,True), label("1",x0+width,y-.85,28,WHITE,True))
    return SimpleNamespace(same=same, diff=diff, outline=outline, ticks=ticks,
                           all=VGroup(same,diff,outline,ticks))


def match_end():
    b = unit_bar()
    txt=label("Σ (n/N)²:\nmatch chance",-.2,1.05,30,ORANGE)
    leader=Line(txt.get_bottom()+DOWN*.1,b.same.get_top(),color=ORANGE,stroke_width=2)
    tags = VGroup(txt,leader,
                  label(f"{match(EVEN):.2f}", b.same.get_x(),-.5,32,WHITE,True),
                  label("computed · with replacement",2.15,-2.6,28))
    return VGroup(b.same,tags)


def predict_frame(moving=True):
    m = meadows(counts=True,moving=moving)
    form = formula()
    common = label("4 species · N = 100 each",2.15,1.75,28)
    outlines, badges, names = VGroup(),VGroup(),VGroup()
    for x,name in [(.1,"Meadow 1"),(4.3,"Meadow 2")]:
        outlines.add(Rectangle(width=1.25,height=3.35,stroke_color=WHITE,stroke_width=2).move_to([x,-.55,0]))
        badges.add(label("?",x,-.5,48,TEAL))
        names.add(label(name,x,-2.53,28))
        names.add(label("0",x+.92 if x>2 else x-.92,-2.18,28,WHITE,True),label("1",x+.92 if x>2 else x-.92,1.1,28,WHITE,True))
    question = label("Predict: which meadow\nscores higher?",2.15,-3.30,32)
    return SimpleNamespace(m=m,form=form,common=common,outlines=outlines,badges=badges,names=names,
                           question=question,all=VGroup(m.all,form,common,outlines,badges,names,question))


def reveal_bars():
    fills, nums = VGroup(),VGroup()
    for x,c in [(.1,EVEN),(4.3,UNEVEN)]:
        p = index(c)
        teal = Rectangle(width=1.25,height=3.35*p,stroke_width=0,fill_color=TEAL,fill_opacity=.85)
        teal.move_to([x,-2.225+3.35*p/2,0])
        orange = Rectangle(width=1.25,height=3.35*(1-p),stroke_width=0,fill_color=ORANGE,fill_opacity=.85)
        orange.move_to([x,1.125-3.35*(1-p)/2,0])
        fills.add(VGroup(teal,orange))
        nums.add(VGroup(label(f"{p:.2f}",x,teal.get_y(),32,WHITE,True),
                       label(f"{1-p:.2f}",x,orange.get_y(),28,WHITE,True)))
    return fills,nums


def comparison_chart():
    p=Plot((-.8,6.45,-2.7,3.25),(.5,5.5),(0,1),yticks=[(0,"0"),(.5,"0.5"),(1,"1")])
    title=label("Diversity index",-1.95,.2,28).rotate(PI/2)
    p.parts.add(title)
    bars,values,names,counts=VGroup(),VGroup(),VGroup(),VGroup()
    for i,c in enumerate(COMPARISONS,1):
        v=index(c); q=p.pt(i,v); bottom=p.pt(i,0)
        if v:
            bars.add(Rectangle(width=.85,height=q[1]-bottom[1],stroke_width=0,fill_color=TEAL,fill_opacity=.85).move_to((q+bottom)/2))
        else:
            bars.add(Line(bottom+LEFT*.43,bottom+RIGHT*.43,color=TEAL,stroke_width=5))
        values.add(label(f"{v:.2f}",q[0],q[1]-.45 if v else q[1]+.3,28,WHITE if v else TEAL,True))
        names.add(label(("1 sp.","M2","P4","P3","M1")[i-1],q[0],-2.98 if i==1 else -2.94,28))
        count_text = str(c[0]) if len(c)==1 else f"{c[0]}/{c[1]}\n{c[2]}/{c[3]}"
        counts.add(label(count_text,q[0],-3.48,26))
    ceiling=DashedLine(p.pt(.55,1-1/4),p.pt(5.45,1-1/4),color=GOLD,stroke_width=3,dash_length=.12)
    computed=label("computed · N = 100",-4.65,-3.2,26)
    return SimpleNamespace(p=p,axes=p.parts,bars=bars,values=values,names=names,counts=counts,computed=computed,ceiling=ceiling,
                           all=VGroup(p.parts,bars,values,names,counts,computed))


def ceiling_note(c, species):
    v=1-1/species
    txt=label(f"ceiling: 1 − 1/S = {v:.2f}\n({species} species)",2.9,c.p.pt(1,v)[1]+.62,26,GOLD)
    line=Line(txt.get_left()+LEFT*.1,c.p.pt(.7,v),color=GOLD,stroke_width=2)
    return VGroup(txt,line)


def sampling_world(frames=True):
    fields,names,quadrats=VGroup(),VGroup(),VGroup()
    rng=np.random.default_rng(302)
    for i,s in enumerate("ABC"):
        y=2.05-i*2.05
        fields.add(flower_field(QUADRATS[s][0],-4.65,y,3.45,1.3,seed=i+11))
        names.add(label("Meadow "+s,-4.65,y+.94,28))
        fs=VGroup(); placed=[]
        for j in range(8):
            while True:
                x,yy=rng.uniform(-6.15,-3.15),rng.uniform(y-.45,y+.45)
                if all(np.hypot(x-px,yy-py)>.41 for px,py in placed): break
            placed.append((x,yy))
            fs.add(Square(side_length=.32,color=WHITE,stroke_width=2).move_to([x,yy,0]))
        quadrats.add(fs)
    tag=label("schematic · simulated\nno cause assumed",-4.65,-3.35,26)
    allg=VGroup(fields,names,tag)
    if frames: allg.add(quadrats)
    return SimpleNamespace(fields=fields,names=names,frames=quadrats,tag=tag,all=allg)


def error_plot(dots=True, recap=False):
    p=Plot((-.15,6.35,-2.5 if recap else -2.8,3.2),(.5,3.5),(.2,.9),
           yticks=[(.2,"0.2"),(.4,"0.4"),(.6,"0.6"),(.8,"0.8")])
    title=label("Simpson’s diversity index",-1.5,.25,28).rotate(PI/2)
    p.parts.add(title)
    points,means,bars,nums,xnames=VGroup(),VGroup(),VGroup(),VGroup(),VGroup()
    for i,s in enumerate("ABC",1):
        col=VGroup()
        for j,v in enumerate(VALUES[s]):
            q=p.pt(i,v)+RIGHT*((j%4)-1.5)*.13
            col.add(Dot(q,radius=.052,color=TEAL,fill_opacity=.5))
        points.add(col)
        q=p.pt(i,MEANS[s]); means.add(Dot(q,radius=.043,color=TEAL).set_z_index(3))
        lo,hi=(p.pt(i,v) for v in LIMITS[s])
        bars.add(VGroup(Line(lo,hi,color=GOLD,stroke_width=3),
                         Line(lo+LEFT*.23,lo+RIGHT*.23,color=GOLD,stroke_width=3),
                         Line(hi+LEFT*.23,hi+RIGHT*.23,color=GOLD,stroke_width=3)).set_z_index(2))
        xnames.add(label(s,q[0],-2.8 if recap else -3.1,28))
        nums.add(label(f"{MEANS[s]:.3f}",q[0],-3.5,28,TEAL,True))
    footer=label("computed · simulated quadrats",3.1,2.95,26)
    txt=label("mean ± 2 SE",4.85,-1.6,26,GOLD)
    precision=VGroup(txt,Line(txt.get_left()+LEFT*.08,p.pt(2,LIMITS['B'][0])+RIGHT*.27,color=GOLD,stroke_width=2))
    return SimpleNamespace(p=p,axes=VGroup(p.parts,xnames),points=points,means=means,bars=bars,nums=nums,xnames=xnames,
                           footer=footer,precision=precision,title=title,
                           all=VGroup(p.parts,xnames,points,means,bars,nums,footer,precision))


def a7_example(w,p):
    a7=w.frames[0][6]
    a7.set_color(GOLD).set_stroke(width=3)
    name=label("A7",-3.15,2.99,26,GOLD)
    leader=Line(name.get_bottom()+DOWN*.08,a7.get_top()+UP*.04,color=GOLD,stroke_width=2)
    counts=label("A7 counts: 18, 20, 12, 6, 4\nN = 60",3.6,.8,26)
    value=label(f"A7 index: {index(QUADRATS['A'][6]):.3f}",3.6,.05,30,TEAL)
    dot=Dot(p.p.pt(1,VALUES['A'][6]),radius=.07,color=TEAL)
    call=VMobject(color=TEAL,stroke_width=2).set_points_as_corners([value.get_left()+LEFT*.1,[dot.get_x(),value.get_y(),0],dot.get_center()+DOWN*.12])
    return SimpleNamespace(name=VGroup(name,leader),counts=counts,value=value,dot=dot,call=call,
                           all=VGroup(name,leader,counts,value,dot,call))


def span_band(p,lo,hi,xlo,xhi):
    a=p.p.pt(xlo,lo);b=p.p.pt(xhi,hi)
    fill=Rectangle(width=b[0]-a[0],height=b[1]-a[1],fill_color=GOLD,fill_opacity=.32,stroke_width=0).move_to((a+b)/2).set_z_index(-1)
    guides=VGroup(*[DashedLine(p.p.pt(xlo,v),p.p.pt(xhi,v),color=GOLD,stroke_width=3,dash_length=.10) for v in (lo,hi)])
    return VGroup(fill,guides)

class S00Title(TitleCard):
    TITLE="Who Lives Here, and How Evenly?"
    LESSON="Communities: Interactions and Diversity"

    def construct(self):
        m=meadows()
        self.add(m.all)
        title=label("Who Lives Here,\nand How Evenly?",2.,.75,46, TEXT)
        lesson=label("Communities:\nInteractions and Diversity",2.,-1.2,28)
        self.play(FadeIn(title),FadeIn(lesson),run_time=.45)
        self.wait(max(.05,self.narration_s-self.elapsed()))


class S01Question(SpokenScene):
    def construct(self):
        m=meadows();self.add(m.all)
        self.at("Two meadows")
        same=label("Same four species",2.15,1.5,36)
        self.play(FadeIn(same),run_time=.6)
        self.at("the same total number")
        count=label("Same total count",2.15,.5,36)
        self.play(FadeIn(count),run_time=.5)
        self.at("Yet they look completely different")
        self.play(Indicate(m.b[0],color=WHITE,scale_factor=1.03),run_time=.7)
        self.at("Is one meadow more diverse")
        q=label("Which is\nmore diverse?",2.15,-1.2,42)
        self.play(FadeIn(q),run_time=.6)
        self.finish()


class S02TwoParts(SpokenScene):
    def construct(self):
        m=meadows();self.add(m.all)
        self.at("Ecologists describe")
        q=label("Which is more diverse?",2.15,3.2,28)
        icons=VGroup(*[Dot(radius=.22,color=c) for c in SPECIES[:4]]).arrange(RIGHT,buff=.55).move_to([2.15,1.8,0])
        self.play(FadeIn(q),FadeIn(icons),run_time=.6)
        self.at("Species composition")
        comp=label("Species composition:\nwhich species are present",2.15,2.75,28)
        self.play(FadeOut(q),run_time=.2)
        self.play(FadeIn(comp),run_time=.4)
        badge=label("4 species in both",2.15,.9,32)
        self.play(FadeIn(badge),run_time=.4)
        self.at("Species diversity")
        rich=label("species richness",2.15,.25,32)
        self.play(FadeIn(rich),run_time=.5)
        a,b=shares(EVEN,3.,-.65,width=5.5),shares(UNEVEN,3.,-1.65,width=5.5)
        strip_names=VGroup(label("Meadow 1",-1.,-.65,26),label("Meadow 2",-1.,-1.65,26))
        self.add(strip_names)
        self.play(TransformFromCopy(m.a[1].copy().clear_updaters(),a),run_time=.7)
        self.at("The count of species")
        self.play(TransformFromCopy(m.b[1].copy().clear_updaters(),b),run_time=.7)
        self.at("with evenness")
        even=label("evenness",2.15,-2.7,34)
        self.play(FadeIn(even),run_time=.5)
        diversity=label("species diversity: richness & evenness",2.15,-3.4,28)
        self.play(FadeIn(diversity),run_time=.45)
        self.finish()


class S03RandomDraws(SpokenScene):
    def construct(self):
        m=single_meadow();self.add(m.all)
        picknames=VGroup(label("pick 1",.4,2.,28),label("pick 2",4.,2.,28))
        slots=VGroup(Circle(.45,color=WHITE).move_to([.4,1.15,0]),Circle(.45,color=WHITE).move_to([4.,1.15,0]))
        self.at("Picture picking")
        self.play(FadeIn(picknames),Create(slots),run_time=.4)
        def selection(k):
            target=m.field[1][k]
            ring=Circle(.13,color=WHITE,stroke_width=3)
            ring.add_updater(lambda r:r.move_to(target.get_center()))
            ring.update()
            return ring
        ring=selection(3)
        first=Dot(slots[0].get_center(),radius=.28,color=m.field[1][3].get_color())
        self.add(ring)
        self.play(TransformFromCopy(m.field[1][3].copy().clear_updaters(),first),run_time=.7)
        self.at("putting it back")
        self.remove(ring)
        self.play(FadeIn(label("picked with replacement",-4.45,3.3,28)),run_time=.45)
        self.at("picking a second")
        ring=selection(35);self.add(ring)
        second=Dot(slots[1].get_center(),radius=.28,color=m.field[1][35].get_color())
        self.play(TransformFromCopy(m.field[1][35].copy().clear_updaters(),second),run_time=.6)
        self.remove(ring)
        self.at("Do the two picks match")
        names=VGroup(label("same species",2.15,-.25,30,ORANGE),label("different species",2.15,-1.85,30,TEAL))
        tracks=VGroup(*[Rectangle(width=5.8,height=.45,color=WHITE,stroke_width=1).move_to([2.15,y,0]) for y in [-.85,-2.45]])
        tally=[0,1]
        def tally_picture():
            g=VGroup()
            for k,(color,y) in enumerate([(ORANGE,-.85),(TEAL,-2.45)]):
                w=max(.001,5.8*tally[k]/8)
                g.add(Rectangle(width=w,height=.45,stroke_width=0,fill_color=color,
                                fill_opacity=.9 if tally[k] else 0).move_to([-.75+w/2,y,0]))
                g.add(label(str(tally[k]),5.6,y,28,color,True))
            return g
        tally_g=tally_picture()
        self.play(FadeIn(names),Create(tracks),FadeIn(tally_g),run_time=.5)
        flash=label("different species",2.15,.35,28,TEAL)
        self.at("or are they different")
        self.play(FadeIn(flash),run_time=.15)
        self.at("Repeat that draw again and again")
        rng=np.random.default_rng(0)
        for _ in range(7):
            i,j=rng.integers(0,100,size=2)
            c1=m.field[1][i].get_color();c2=m.field[1][j].get_color()
            ring=selection(i);self.add(ring)
            self.play(first.animate.set_color(c1),FadeOut(flash),run_time=.10)
            self.remove(ring)
            ring=selection(j);self.add(ring)
            self.play(second.animate.set_color(c2),run_time=.10)
            self.remove(ring)
            same=c1==c2;tally[0 if same else 1]+=1
            flash=label("same species" if same else "different species",2.15,.35,28,ORANGE if same else TEAL)
            self.play(Transform(tally_g,tally_picture()),FadeIn(flash),run_time=.18)
        self.at("keep a tally")
        self.finish()

class S04Formula(SpokenScene):
    def construct(self):
        m=single_meadow();self.add(m.all)
        rows=VGroup()
        for i,c in enumerate(SPECIES[:4]):
            pieces=VGroup(Dot(radius=.14,color=c),M("n",34,c),M("/",34),M("N",34,WHITE),M(f"= {EVEN[i]}/{sum(EVEN)}",30,c))
            pieces.arrange(RIGHT,buff=.18).move_to([2.15,1.85-i*1.2,0]);rows.add(pieces)
        self.add(rows)
        self.at("Each species")
        self.at("its count")
        self.play(*[Indicate(r[1],color=c,scale_factor=1.1) for r,c in zip(rows,SPECIES)],run_time=.5)
        self.at("capital N")
        self.play(*[Indicate(r[3],color=WHITE,scale_factor=1.1) for r in rows],run_time=.5)
        squares=VGroup()
        for i,n in enumerate(EVEN):
            tile=Rectangle(width=6.5,height=.85,color=ORANGE,fill_color=ORANGE,fill_opacity=.12).move_to(rows[i])
            txt=label(f"(n/N)² = {(n/sum(EVEN))**2:.4f}",2.15,rows[i].get_y(),30,ORANGE,True)
            dot=Dot([-.55,rows[i].get_y(),0],radius=.14,color=SPECIES[i])
            txt.shift(RIGHT*.35)
            squares.add(VGroup(tile,txt,dot))
        self.at("Square each share",lead=.7)
        self.play(ReplacementTransform(rows,squares),run_time=.7)
        self.at("Add those squares")
        end=match_end()
        segments=VGroup()
        left=-1.65
        for i,n in enumerate(EVEN):
            width=7.6*(n/sum(EVEN))**2
            segments.add(Rectangle(width=width,height=.95,stroke_width=0,fill_color=ORANGE,
                                   fill_opacity=.85).move_to([left+width/2,-.5,0]))
            left+=width
        self.play(ReplacementTransform(squares,segments),run_time=.75)
        self.remove(segments)
        self.add(end[0])
        self.play(FadeIn(end[1]),run_time=.4)
        self.finish()


class S05Index(SpokenScene):
    def construct(self):
        m=single_meadow();old=match_end();b=unit_bar();self.add(m.all,old)
        self.at("Subtract that match chance")
        self.play(Create(b.outline),FadeIn(b.ticks),run_time=.6)
        self.at("chance 2 picks differ",lead=.6)
        self.play(GrowFromEdge(b.diff,LEFT),run_time=.7)
        diffname=label("different species",3.1,-1.95,32,TEAL)
        self.play(FadeIn(diffname),FadeIn(label(f"{index(EVEN):.2f}",b.diff.get_x(),-.5,32,WHITE,True)),run_time=.4)
        self.at("That is Simpson's")
        f=formula(large=True)
        self.play(FadeIn(f),run_time=.6)
        self.at("It sits on the formula sheet")
        self.play(Transform(f,formula()),run_time=.45)
        self.at("runs from 0 to 1")
        tag=label("no units · 0 to 1",2.15,1.8,28)
        self.play(FadeIn(tag),run_time=.45)
        self.finish()


class S06PredictSetup(SpokenScene):
    def construct(self):
        f=predict_frame();self.add(f.m.all,f.form)
        self.at("Now test the opening meadows")
        self.play(FadeIn(f.outlines),FadeIn(f.names),run_time=.65)
        self.at("Both hold the same four species")
        self.play(FadeIn(f.common),run_time=.5)
        self.at("One spreads plants evenly")
        self.play(Indicate(f.m.a[0],color=WHITE,scale_factor=1.03),run_time=.65)
        self.at("one dominant species")
        self.play(Indicate(f.m.b[0],color=GREEN,scale_factor=1.03),run_time=.65)
        self.at("which scores higher")
        self.play(FadeIn(f.badges),FadeIn(f.question),run_time=.6)
        self.finish()


class S07Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        f=predict_frame(moving=True)
        self.add(f.all)
        timer=ValueTracker(0)
        ring=always_redraw(lambda:Arc(radius=.28,start_angle=PI/2,angle=-TAU*max(.001,1-timer.get_value()/5),color=GOLD,stroke_width=5).move_to([6.3,3.35,0]))
        number=always_redraw(lambda:label(str(max(1,int(np.ceil(5-timer.get_value())))),6.3,3.35,26,GOLD))
        self.add(ring,number)
        self.play(timer.animate.set_value(5),run_time=5,rate_func=linear)


class S08Reveal(SpokenScene):
    def construct(self):
        f=predict_frame();self.add(f.all)
        fills,nums=reveal_bars()
        self.at("The even meadow")
        self.play(FadeOut(f.badges),FadeOut(f.question),run_time=.25)
        self.play(*[GrowFromEdge(b,DOWN) for b in fills],FadeIn(nums),run_time=.75)
        key=VGroup(T("Index",28,TEAL),T("+",28),T("match chance",28,ORANGE),T("= 1",28)).arrange(RIGHT,buff=.16).move_to([2.15,1.62,0])
        self.remove(f.common);self.add(key)
        computed=label("computed",2.15,2.1,28)
        self.play(FadeIn(computed),run_time=.35)
        self.at("one common species")
        dominant=3.35*(UNEVEN[0]/sum(UNEVEN))**2
        top=1.125
        portion=Line([3.675,top,0],[3.675,top-dominant,0])
        divider=Line([3.675,top-dominant,0],[4.925,top-dominant,0],color=WHITE,stroke_width=3)
        bracket=Brace(portion,LEFT,color=GOLD,buff=.14)
        call=label(f"dominant\nspecies:\n{UNEVEN[0]/sum(UNEVEN):.2f}² = {(UNEVEN[0]/sum(UNEVEN))**2:.2f}",2.0,.3,26,GOLD)
        leader=Line(call.get_right(),bracket.get_left(),color=GOLD,stroke_width=2)
        self.play(Create(divider),FadeIn(call),Create(leader),GrowFromCenter(bracket),Indicate(f.m.b[1][:70],color=GREEN,scale_factor=1.015),run_time=.6)
        self.at("squaring inflates")
        self.play(Indicate(portion,color=GOLD,scale_factor=1.0),run_time=.65)
        self.at("counts alone")
        tag=label("counts only; never species names",2.15,-3.3,28)
        self.play(FadeOut(call),FadeOut(bracket),FadeOut(leader),run_time=.25)
        self.play(FadeIn(tag),run_time=.45)
        self.finish()


class S09GuidingIdea(SpokenScene):
    def construct(self):
        m=meadows();f=formula(compact=True);c=comparison_chart();self.add(m.all,f)
        self.at("Here is the core idea")
        self.play(FadeIn(c.axes),FadeIn(c.names),FadeIn(c.counts),FadeIn(c.computed),LaggedStart(*[FadeIn(b) for b in c.bars],lag_ratio=.12),FadeIn(c.values),run_time=.9)
        ceiling_label=ceiling_note(c,4)
        self.play(Create(c.ceiling),FadeIn(ceiling_label),run_time=.5)
        self.at("More species raise")
        higher=DashedLine(c.p.pt(.55,1-1/5),c.p.pt(5.45,1-1/5),color=GOLD,stroke_width=3,dash_length=.12)
        self.play(Transform(c.ceiling,higher),Transform(ceiling_label,ceiling_note(c,5)),run_time=.7)
        self.at("and evenness pushes")
        self.play(Transform(c.ceiling,DashedLine(c.p.pt(.55,1-1/4),c.p.pt(5.45,1-1/4),color=GOLD,stroke_width=3,dash_length=.12)),
                  Transform(ceiling_label,ceiling_note(c,4)),run_time=.65)
        self.play(Indicate(c.bars[-1],color=TEAL,scale_factor=1.03),run_time=.5)
        self.at("Dominance pulls the score down")
        self.play(Indicate(c.bars[1],color=ORANGE,scale_factor=1.04),run_time=.6)
        self.finish()


class S10Quadrats(SpokenScene):
    def construct(self):
        w=sampling_world(frames=False);p=error_plot();self.add(w.all,formula(compact=True))
        context=label("8 quadrats per site\nN = 60 each\nequal effort",3.1,-.1,32)
        self.add(context)
        self.at("Instead biologists drop")
        self.play(LaggedStart(*[Create(g) for g in w.frames],lag_ratio=.3),run_time=1.3)
        self.at("called quadrats")
        tag=label("fixed-area quadrats",3.1,1.7,32)
        self.play(FadeIn(tag),run_time=.45)
        self.at("Every site gets equal effort")
        self.play(Indicate(context,color=WHITE,scale_factor=1.02),run_time=.5)
        self.at("because counting more",lead=.4)
        self.play(FadeOut(context),FadeOut(tag),FadeIn(p.axes),FadeIn(p.footer),run_time=.45)
        ex=a7_example(w,p)
        self.play(FadeIn(ex.name),FadeIn(ex.counts),FadeIn(ex.value),run_time=.4)
        dot=Dot(w.frames[0][6].get_center(),radius=.07,color=TEAL)
        self.add(dot)
        self.play(dot.animate.move_to(ex.dot),Create(ex.call),run_time=.7)
        self.at("Each quadrat yields")
        self.play(Indicate(dot,color=TEAL,scale_factor=1.4),run_time=.4)
        self.finish()


class S11ErrorBars(SpokenScene):
    def construct(self):
        w=sampling_world();p=error_plot();ex=a7_example(w,p)
        self.add(w.all,formula(compact=True),p.axes,p.footer,ex.all)
        self.at("Across replicate quadrats")
        self.play(FadeOut(ex.counts),FadeOut(ex.value),FadeOut(ex.call),FadeOut(ex.name),run_time=.4)
        self.remove(ex.dot)
        self.play(LaggedStart(*[FadeIn(g,shift=UP*.2) for g in p.points],lag_ratio=.15),run_time=.65)
        self.at("each site gets a mean")
        self.play(FadeIn(p.means),FadeIn(p.nums),run_time=.4)
        self.at("plus or minus")
        self.play(*[Create(b) for b in p.bars],run_time=.6)
        self.at("error bars")
        self.play(FadeIn(p.precision),run_time=.4)
        self.at("Those bars show")
        self.finish()


class S12GapThatCounts(SpokenScene):
    def construct(self):
        w=sampling_world();p=error_plot();self.add(w.all,formula(compact=True),p.all)
        for g in (p.points,p.means,p.bars,p.nums,p.xnames):g[2].set_opacity(.25)
        self.at("Look for a clear gap")
        lo=LIMITS['B'][1];hi=LIMITS['A'][0]
        band=span_band(p,lo,hi,.75,2.15)
        self.play(FadeIn(band),run_time=.65)
        self.at("Meadow I and Meadow B")
        self.play(Indicate(VGroup(p.bars[0],p.bars[1]),color=GOLD,scale_factor=1.01),run_time=.6)
        self.at("good evidence their means differ")
        tag=label("clear gap:\ngood evidence\nmeans differ",5.1,.7,26,GOLD)
        leader=Line(tag.get_left()+LEFT*.1,p.p.pt(2.15,(lo+hi)/2),color=GOLD,stroke_width=2)
        self.play(FadeIn(tag),Create(leader),run_time=.5)
        self.at("never say why")
        cause=label("error bars never prove a cause",3.1,-2.2,28)
        self.play(FadeIn(cause),run_time=.45)
        self.finish()


class S13Overlap(SpokenScene):
    def construct(self):
        w=sampling_world();p=error_plot();self.add(w.all,formula(compact=True),p.all)
        self.at("Now compare")
        for g in (p.points,p.means,p.bars,p.nums,p.xnames):g[1].set_opacity(.25)
        lo=max(LIMITS['A'][0],LIMITS['C'][0]);hi=min(LIMITS['A'][1],LIMITS['C'][1])
        band=span_band(p,lo,hi,.8,3.2)
        self.at("Their bars overlap",lead=.7)
        self.play(FadeIn(band),run_time=.6)
        self.at("That does not prove")
        equality=label("not proof they are equal",3.1,-2.2,28)
        self.play(FadeIn(equality),run_time=.45)
        self.at("these samples cannot tell")
        tag=label("overlap:\ndata cannot tell",3.1,.8,28,GOLD)
        leader=Line(tag.get_top()+UP*.1,p.p.pt(2,(lo+hi)/2),color=GOLD,stroke_width=2)
        self.play(FadeIn(tag),Create(leader),run_time=.5)
        self.finish()


class S14Return(SpokenScene):
    def construct(self):
        m=meadows();p=error_plot(recap=True);self.add(m.all,formula(compact=True),p.all)
        self.at("So one index")
        summary=label("more species + greater evenness\n→ higher index",3.1,-3.4,28,TEXT)
        self.play(FadeOut(p.nums),run_time=.25)
        self.play(FadeIn(summary),run_time=.5)
        self.at("rising as random picks rarely match")
        self.play(Indicate(m.a[0],color=TEAL,scale_factor=1.03),run_time=.7)
        self.at("Add replicate quadrats")
        q=Square(side_length=.38,color=WHITE,stroke_width=3).move_to([-4.65,-3.15,0])
        self.play(Create(q),run_time=.5)
        self.at("and error bars")
        self.finish()


class S15End(EndCard):
    LINE="Simpson's index reflects species richness and evenness."

    def construct(self):
        mascot=hex_mascot(1.5)
        line=T("Simpson’s index reflects\nspecies richness and evenness.",40,font=TITLE_FONT)
        site=T(SITE_HOST,26,TEAL)
        group=VGroup(mascot,line,site).arrange(DOWN,buff=.4)
        self.play(FadeIn(mascot),FadeIn(line),run_time=.6)
        self.play(FadeIn(site),run_time=.3)
        for _ in range(2):
            self.play(Rotate(mascot.arm,angle=-.55,about_point=mascot.arm.get_start()),rate_func=there_and_back,run_time=.45)
        self.finish()
