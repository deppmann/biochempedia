"""One Fork, Two Directions — a single carried, schematic replication fork.

Geometry describes cartoons, never molecular structures. The sole quantitative
chart uses log10 of the genome sizes in CHAPTERS.md. No script/audio edits.
"""
from math import log10
from bp_style import *

BLUE = "#4FA3F7"
PINK = "#E07BB5"
ORANGE = "#F08C3A"
RED = "#E85D5D"
PURPLE = "#A678F0"
GREEN = "#4CC47A"
BG = "#0D1422"
config.background_color = BG


def label(s, x, y, size=28):
    return T(s, size=size).move_to([x, y, 0])


def stamp(s, x, y, size=30, accent=TEXT):
    t = label(s, x, y, size)
    r = RoundedRectangle(width=t.width + .4, height=t.height + .28,
                         corner_radius=.12, stroke_color=accent, stroke_width=2,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


def heading(s):
    return label(s, 0, 3.13, 34)


def switch_text(scene, old, new, duration=.5):
    """Clear one readable label before bringing in its successor."""
    scene.play(FadeOut(old), run_time=duration*.4)
    scene.remove(old)
    scene.play(FadeIn(new), run_time=duration*.6)
    return new


def callout(text, x, y, target, size=30):
    text_obj = label(text, x, y, size)
    # Attach to the nearest edge, so the leader never runs through its label.
    direction = np.array(target) - text_obj.get_center()
    start = text_obj.get_boundary_point(direction)
    end = np.array(target)
    leader = Line(start + normalize(direction)*.09, end, color=TEXT, stroke_width=2)
    return VGroup(text_obj, leader)


def pt(x, side=1, new=False):
    """Position on the two straight, antiparallel template cartoons."""
    y = .48 + (1.05-x) * (1.92/6.65)
    return np.array([x, side * (y - (.42 if new else 0)), 0.])


def rail(a, b, side=1, new=False, color=WHITE, tabs=True):
    g = VGroup(Line(pt(a, side, new), pt(b, side, new), color=color, stroke_width=8))
    if tabs:
        # Unlettered rectangular nucleotide blocks; no chemical bonds or atoms.
        xs = [x for x in np.arange(-5.47,6.2,.36) if a+.05 < x < b-.05]
        if str(color) == ORANGE and len(xs) < 2:
            xs = np.linspace(a+.12, b-.12, 2)
        for x in xs:
            q = Rectangle(width=.18, height=.19, stroke_width=0,
                          fill_color=color, fill_opacity=1)
            q.move_to(pt(x, side, new)+UP*side*(-.12 if not new else .12))
            g.add(q)
    return g


def growing(a,b,side=1,leftward=False):
    """Reveal backbone and paired blocks together at the moving 3′ tip.

    Create(VGroup) would draw the whole backbone before its blocks, visibly
    outrunning polymerase. This redraw clips both to the same advancing tip.
    """
    strand=rail(b-.01,b,side,True,TEAL) if leftward else rail(a,a+.01,side,True,TEAL)
    def reveal(m,alpha):
        distance=max(.01,(b-a)*alpha)
        lo,hi=(b-distance,b) if leftward else (a,a+distance)
        m.become(rail(lo,hi,side,True,TEAL))
    return strand,UpdateFromAlphaFunc(strand,reveal)


def duplex(tight=False):
    """Schematic twisted ribbon. This is not a graph or a molecular model."""
    xs = np.linspace(1.05, 6.0, 151)
    turns = 3 if tight else 1
    def height(x):
        z=(x-1.05)/4.95
        # Keep the two backbone ends attached even in the tight-coil cartoon.
        amp=.48 + (.32*np.sin(PI*z) if tight else 0)
        return amp*np.cos(2*PI*turns*z)
    g = VGroup()
    for side in (1, -1):
        points = [[x, side*height(x), 0] for x in xs]
        g.add(VMobject(color=WHITE, stroke_width=7).set_points_as_corners(points))
    for x in np.arange(1.25, 5.95, .36):
        y = abs(height(x))
        for side in (1, -1):
            block = Rectangle(width=.16, height=max(.04, y-.025), stroke_width=0,
                              fill_color=WHITE, fill_opacity=.65)
            block.move_to([x, side*(y+.025)/2, 0])
            g.add(block)
    return g


NAMES = ("helicase", "topoisomerase", "RNA\npolymerase", "DNA\npolymerase", "ligase")
COLORS = (RED, PURPLE, ORANGE, TEAL, GREEN)


def roster(n=0, missing=False):
    g = VGroup()
    for i, (name, col) in enumerate(zip(NAMES, COLORS)):
        x = (-5.3,-2.65,.15,2.85,5.3)[i]
        width = (2.22,2.84,2.52,2.52,2.12)[i]
        active = missing and i < 4
        r = RoundedRectangle(width=width, height=.89, corner_radius=.1,
                             stroke_width=4 if active else 2,
                             stroke_color=col if i<n else "#576375",
                             fill_color=col,
                             fill_opacity=.24 if active else (.13 if i<n else 0)).move_to([x,-3.22,0])
        if i<n or missing:
            if "\n" in name:
                content = VGroup(*[T(part,size=28) for part in name.split("\n")])
                content.arrange(DOWN,buff=.055).move_to(r)
            else:
                content = label(name, x, -3.22, 26 if i==1 else 28)
        else:
            content = VGroup()
        slot = VGroup(r, content)
        if active:
            glow = r.copy().set_fill(opacity=0).set_stroke(col, width=9, opacity=.16)
            slot.add_to_back(glow)
        if missing and i==4:
            # A corner badge preserves the full, legible enzyme name.
            badge = RoundedRectangle(width=.4, height=.4, corner_radius=.07,
                                     stroke_color=RED, stroke_width=2,
                                     fill_color=BG, fill_opacity=1)
            badge.move_to(r.get_corner(UR)+LEFT*.08+DOWN*.02)
            cross = Cross(badge, stroke_color=RED, stroke_width=3).scale(.68)
            slot.add(badge, cross)
        g.add(slot)
    return g


def enzyme(kind, pos):
    c = COLORS[kind]
    if kind==0:
        shape = Polygon([-.38,-.55,0],[.43,0,0],[-.38,.55,0], color=c,
                        fill_color=c, fill_opacity=.8, stroke_width=3)
    elif kind in (1,4):
        shape = VGroup(Arc(radius=.43, start_angle=.35, angle=2*PI-.7,
                           color=c, stroke_width=12),
                       Line([.32,.18,0],[.5,.18,0],color=c,stroke_width=6),
                       Line([.32,-.18,0],[.5,-.18,0],color=c,stroke_width=6))
    elif kind==3:
        shape = VGroup(Arc(radius=.38,start_angle=0,angle=PI, color=c,stroke_width=14),
                       Line([-.38,0,0],[-.38,-.25,0],color=c,stroke_width=12),
                       Line([.38,0,0],[.38,-.25,0],color=c,stroke_width=12))
    else:
        shape = RoundedRectangle(width=.85,height=.6,corner_radius=.17,
                                 stroke_color=c,stroke_width=4,fill_color=c,fill_opacity=.65)
    return shape.move_to(pos)


def arrow(side=1):
    # Reserve the central opening for direction annotations, beside each arrow.
    # Neither the annotations nor their arrows intersect the copied backbones.
    y = .35*side
    a, b = (-3.8,-1.8) if side==1 else (-1.8,-3.8)
    return VGroup(Arrow([a,y,0],[b,y,0],buff=0,color=TEAL,stroke_width=6),
                  label("5′ → 3′" if side==1 else "3′ ← 5′", -4.95, y,30))


class Fork:
    def __init__(self, n=0, leading=False, pieces=False, primers=True, joined=False,
                 missing=False, tight=False):
        self.top = rail(-5.6,1.05,1)
        self.bottom = rail(-5.6,1.05,-1)
        self.duplex = duplex(tight)
        self.templates = VGroup(self.top,self.bottom,self.duplex)
        self.schematic = label("schematic",5.25,-2.23,28)
        self.roster = roster(n,missing)
        self.icons = VGroup()
        if n>=1: self.icons.add(enzyme(0,[1.02,0,0]))
        if n>=2: self.icons.add(enzyme(1,[4.7,.06,0]))
        self.new = VGroup()
        self.leading = VGroup()
        self.pieces = VGroup()
        self.primers = VGroup()
        if leading:
            if primers:
                self.primers.add(rail(-5.35,-4.13,1,True,ORANGE))
                self.leading.add(rail(-4.13,.53,1,True,TEAL))
            else:
                self.leading.add(rail(-5.35,.53,1,True,TEAL))
            self.new.add(self.leading)
        self.ranges = [(-5.35,-3.65),(-3.35,-1.65),(-1.35,.35)]
        if pieces:
            for a,b in self.ranges:
                self.pieces.add(rail(a,b-.8 if primers else b,-1,True,TEAL))
                if primers: self.primers.add(rail(b-.8,b,-1,True,ORANGE))
            self.new.add(self.pieces)
        if joined:
            self.pieces.add(rail(-5.35,.35,-1,True,TEAL))
            self.new.add(self.pieces)
        self.new.add(self.primers)
        self.all = VGroup(self.templates,self.new,self.icons,self.schematic,self.roster)


def opening(f, dx=.35):
    """Expose another local window of template, keeping the distant ends fixed.

    Each explanatory shot recentres the same fork between sentences. Within a
    growth beat the actual junction and helicase advance together to the right.
    """
    up=f.top.copy().stretch_to_fit_width(6.65+dx,about_point=pt(-5.6,1))
    low=f.bottom.copy().stretch_to_fit_width(6.65+dx,about_point=pt(-5.6,-1))
    closed=f.duplex.copy().stretch_to_fit_width(4.95-dx,about_point=np.array([6.,0,0]))
    return [Transform(f.top,up),Transform(f.bottom,low),Transform(f.duplex,closed),
            f.icons[0].animate.shift(RIGHT*dx)]


def gap_marks():
    return VGroup(*[Line(pt(x,-1,True)+UP*.2,pt(x,-1,True)+DOWN*.2,
                        color=RED,stroke_width=6) for x in (-3.5,-1.5)])


def question():
    return heading("Predict: ligase is missing. What is left?")


def veil():
    box = RoundedRectangle(width=6.75,height=4.9,corner_radius=.22,
                           stroke_width=2,stroke_color=TEXT,
                           fill_color=BG,fill_opacity=.96).move_to([-2.3,0,0])
    return VGroup(box,label("?",-2.3,0,84))


def predict_frame():
    f = Fork(5,leading=True,joined=True,primers=False,missing=True)
    v, q = veil(), question()
    return f,v,q


def template_direction(side):
    if side == 1:
        return label("3′ → 5′", -4.15, 2.84, 30)
    return callout("5′ → 3′", -5.18, -1.18, pt(-5.15,-1), 30)


class S00Title(TitleCard):
    TITLE = "One Fork, Two Directions"
    LESSON = "DNA: How It Is Packed and Copied"

    def construct(self):
        self.camera.background_color=BG
        f=Fork()
        # The fork is already the world beneath the opening title.
        f.all.set_opacity(.32)
        title=label(self.TITLE,0,3.02,49)
        lesson=label(self.LESSON,0,2.35,28)
        rule=Line(LEFT*1.5,RIGHT*1.5,color=GOLD,stroke_width=4).shift(UP*1.83)
        self.add(f.all)
        self.play(FadeIn(title),FadeIn(lesson),Create(rule),run_time=.5)
        self.play(f.duplex.animate.stretch(1.05,1),run_time=1.5,rate_func=there_and_back)


class S01Question(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        # Open templates: paired block cartoons only occur beside the new copy.
        top=Line([-5.6,1.45,0],[5.8,1.45,0],color=WHITE,stroke_width=8)
        bottom=Line([-5.6,-1.15,0],[5.8,-1.15,0],color=WHITE,stroke_width=8)
        blocks=VGroup()
        for x in np.arange(-5.35,5.7,.4):
            for y in (1.31,-1.01):
                blocks.add(Rectangle(width=.2,height=.24,stroke_width=0,
                    fill_color=WHITE,fill_opacity=1).move_to([x,y,0]))
        labels=VGroup(label("3′ → 5′",-4.65,2.05,32),
                      label("5′ → 3′",-4.65,-1.8,32),
                      label("schematic",5.2,-2.53))
        new=VGroup(Line([-4.8,1.03,0],[-1.5,1.03,0],color=TEAL,stroke_width=10))
        for x in np.arange(-4.55,-1.55,.4):
            new.add(Rectangle(width=.2,height=.18,stroke_width=0,
                    fill_color=TEAL,fill_opacity=1).move_to([x,1.15,0]))
        pol=enzyme(3,[-1.5,1.03,0])
        name=callout("DNA polymerase",1.6,2.05,[-1.12,1.32,0],32)
        self.add(top,bottom,blocks,labels,new)
        self.at("DNA polymerase")
        self.play(FadeIn(pol,shift=DOWN*.4),FadeIn(name),run_time=.65)
        self.at("only one end")
        tip=Dot([-1.5,1.03,0],radius=.11,color=TEAL)
        dr=VGroup(Arrow([-3.9,.35,0],[-1.5,.35,0],buff=0,color=TEAL),
                  label("5′ → 3′ only",-2.7,-.15,32))
        self.play(FadeIn(tip),Create(dr),run_time=.55)
        self.at("How does it copy")
        q=label("One build direction.\nTwo opposite strands. How?",0,-2.85,36)
        qm=label("?",1.8,-.25,60)
        self.play(FadeIn(q),FadeIn(qm),run_time=.5)
        self.at("point opposite ways")
        self.play(Indicate(qm,color=TEXT,scale_factor=1.12),run_time=.65)
        self.finish()


class S02ForkIntro(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        f=Fork()
        # Stable point and block counts: the ladder opens, without a many-to-one
        # shape transform stretching its rungs across the entire picture.
        def opening_ladder(alpha):
            junction=-5.6+6.65*alpha
            def height(x):
                if x < junction:
                    return .48+1.92*alpha*(junction-x)/max(.001,junction+5.6)
                z=(x-junction)/(6-junction)
                return .48*((1-alpha)+alpha*np.cos(TAU*z))
            g=VGroup()
            for side in (1,-1):
                g.add(VMobject(color=WHITE,stroke_width=8).set_points_as_corners(
                    [[x,side*height(x),0] for x in np.linspace(-5.6,6,180)]))
            for x in np.arange(-5.47,5.95,.36):
                y=abs(height(x))
                for side in (1,-1):
                    open_fraction=np.clip((junction-x)*3,0,1)
                    h=(1-open_fraction)*max(.04,y-.025)+open_fraction*.19
                    cy=(1-open_fraction)*(y+.025)/2+open_fraction*(y-.12)
                    g.add(Rectangle(width=.18,height=h,stroke_width=0,
                          fill_color=WHITE,fill_opacity=.65+.35*open_fraction)
                          .move_to([x,side*cy,0]))
            return g
        ladder=opening_ladder(0)
        self.add(ladder,f.schematic)
        self.at("A cell does not unzip")
        self.play(UpdateFromAlphaFunc(ladder,lambda m,a:m.become(opening_ladder(a))),
                  run_time=1.8,rate_func=smooth)
        self.remove(ladder)
        self.add(f.templates)
        self.at("Copying happens gradually")
        up=f.top.copy().stretch_to_fit_width(6.9,about_point=pt(-5.6,1))
        low=f.bottom.copy().stretch_to_fit_width(6.9,about_point=pt(-5.6,-1))
        closed=f.duplex.copy().stretch_to_fit_width(4.7,about_point=np.array([6.,0,0]))
        self.play(Transform(f.top,up),Transform(f.bottom,low),
                  Transform(f.duplex,closed),run_time=1.2)
        self.at("replication forks")
        self.play(FadeIn(callout("replication fork",1.3,1.7,[1.3,.5,0],32)),run_time=.45)
        self.at("five enzymes share the work")
        self.play(FadeIn(f.roster),run_time=.6)
        self.finish()


class S03Helicase(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        f=Fork()
        h=enzyme(0,[.05,.0,0])
        f.icons.add(h)
        self.add(f.all)
        self.at("First")
        self.play(h.animate.move_to([1.02,0,0]),run_time=.75)
        self.at("breaks weak hydrogen bonds")
        # Base-block pairs separate at their seam, with no drawn bond lines.
        blocks=VGroup(*[Rectangle(width=.25,height=.25,stroke_width=0,
            fill_color=WHITE,fill_opacity=1).move_to([.5,.14*s,0]) for s in (1,-1)])
        self.add(blocks)
        self.play(blocks[0].animate.shift(UP*.65+LEFT*.6),
                  blocks[1].animate.shift(DOWN*.65+LEFT*.6),*opening(f,dx=.25),run_time=.85)
        note=label("hydrogen bonds break",2.65,1.15,30)
        self.play(FadeIn(note),FadeOut(blocks),run_time=.4)
        self.at("It separates the strands")
        self.play(Transform(f.roster,roster(1)),run_time=.25)
        note=switch_text(self,note,callout("helicase: unwinds helix",-.85,2.05,[1.2,.6,0],30),.4)
        self.at("Without helicase")
        inset_helix=duplex().scale(.5).move_to([4.45,2.12,0])
        blocked=enzyme(0,[3.05,2.12,0]).scale(.62)
        badge=stamp("×",3.05,2.12,40,RED)
        badge[1].set_color(RED)
        badge.layout_ok={"straddle"}
        inset=VGroup(RoundedRectangle(width=4.0,height=2.05,corner_radius=.16,
                     stroke_color=TEXT,stroke_width=2,fill_color=BG,fill_opacity=1)
                     .move_to([4.2,2.2,0]),inset_helix,blocked,
                     label("no template exposed",4.2,2.89,28),badge)
        self.play(FadeIn(inset),run_time=.6)
        self.finish()


class S04Topoisomerase(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        f=Fork(1)
        self.add(f.all)
        self.at("Pulling twisted strands apart")
        self.play(Transform(f.duplex,duplex(True)),run_time=1.2)
        self.at("called supercoiling")
        title=callout("supercoiling",4.25,1.65,[4.25,.76,0],32)
        self.play(FadeIn(title),run_time=.4)
        # Arrive before the name; reserve the space above the zipped helix.
        self.at("Topo isomerass")
        e=enzyme(1,[5.95,1.25,0])
        self.play(e.animate.move_to([4.7,.06,0]),run_time=.65)
        self.at("briefly cutting")
        points=[]
        for x in np.linspace(4.61,4.79,12):
            z=(x-1.05)/4.95
            points.append([x,(.48+.32*np.sin(PI*z))*np.cos(6*PI*z),0])
        # An actual visible interruption in the schematic white backbone.
        cut=VMobject(color=BG,stroke_width=16).set_points_as_corners(points)
        self.play(FadeIn(cut),run_time=.3)
        self.at("rejoining the backbone")
        self.play(Transform(f.duplex,duplex()),FadeOut(cut),run_time=.8)
        self.at("ease tension")
        self.play(Transform(f.roster,roster(2)),run_time=.2)
        title=switch_text(self,title,label("topoisomerase: eases supercoiling",3.25,1.65,30),.45)
        self.at("Block it")
        x=Cross(e,stroke_color=RED,stroke_width=6)
        self.play(Create(x),Transform(f.duplex,duplex(True)),run_time=.4)
        title=switch_text(self,title,label("fork stalls",3.9,1.65,32),.25)
        self.finish()


class S05Primer(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        f=Fork(2)
        pol=enzyme(3,pt(-3,1,True)+DOWN*.8)
        self.add(f.all,pol)
        self.at("DNA polymerase builds new DNA")
        self.play(pol.animate.move_to(pt(-3,1,True)),run_time=.75)
        self.at("cannot start from scratch")
        self.play(pol.animate.shift(DOWN*.65),run_time=.45)
        title=heading("bare template → no new DNA")
        self.at("On a bare template")
        self.play(FadeIn(title),run_time=.45)
        self.at("First")
        rna=enzyme(2,pt(-5.1,1,True)+RIGHT*.8)
        self.play(FadeOut(pol),FadeIn(rna),FadeOut(title),run_time=.45)
        self.at("lays a short")
        primer=rail(-5.35,-4.13,1,True,ORANGE)
        self.play(Create(primer),rna.animate.move_to(pt(-4.13,1,True)),run_time=.55)
        self.at("RNA primer")
        title=heading("RNA polymerase: lays RNA primer")
        self.play(FadeIn(title),Transform(f.roster,roster(3)),FadeOut(rna),run_time=.5)
        self.at("supplying a free")
        tip=Dot(pt(-4.13,1,True),radius=.11,color=ORANGE)
        tag=callout("RNA primer: 5′ → 3′",-2.3,2.62,pt(-4.95,1,True),30)
        free=callout("free 3′ end",-3.45,.75,pt(-4.13,1,True),30)
        self.play(FadeIn(tip),FadeIn(tag),FadeIn(free),run_time=.5)
        self.finish()


class S06Polymerase(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        f=Fork(3)
        primer=rail(-5.35,-4.13,1,True,ORANGE)
        pol=enzyme(3,pt(-4.13,1,True)+DOWN*.7)
        self.add(f.all,primer,pol)
        self.at("Now DNA polymerase")
        self.play(pol.animate.move_to(pt(-4.13,1,True)),run_time=.8)
        self.at("It reads the template")
        strand,grow=growing(-4.13,-2.1)
        self.play(grow,pol.animate.move_to(pt(-2.1,1,True)),run_time=2.1,rate_func=linear)
        self.at("growing only")
        title=heading("DNA polymerase: builds 5′ to 3′")
        self.play(FadeIn(title),Transform(f.roster,roster(4)),Create(arrow(1)),run_time=.6)
        self.at("Three facts now meet")
        tags=VGroup(label("builds 5′ to 3′",3.7,2.37,28),
                    label("antiparallel templates",3.7,1.82,28),
                    label("fork opens gradually",3.7,1.27,28))
        self.play(FadeIn(tags),run_time=.5)
        self.finish()


class S07Leading(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        f=Fork(4)
        primer=rail(-5.35,-4.13,1,True,ORANGE)
        short=rail(-4.13,-2.1,1,True,TEAL)
        pol=enzyme(3,pt(-2.1,1,True))
        self.add(f.all,primer,short,pol)
        self.at("Look at the upper template")
        self.play(Indicate(f.top,color=WHITE,scale_factor=1.01),run_time=.5)
        self.at("running 3' to 5'")
        self.play(FadeIn(template_direction(1)),run_time=.4)
        self.at("extends one primer continuously")
        extension,grow=growing(-2.1,.53)
        self.play(grow,pol.animate.move_to(pt(.53,1,True)),
                  *opening(f),run_time=2.35,rate_func=linear)
        self.at("That smooth copy")
        self.play(FadeIn(heading("leading strand: continuous")),Create(arrow(1)),run_time=.55)
        self.finish()


class S08Lagging(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        f=Fork(4,leading=True)
        self.add(f.all)
        self.at("The lower template runs opposite")
        self.play(Indicate(f.bottom,color=WHITE,scale_factor=1.01),run_time=.55)
        self.at("5' to 3' toward the fork")
        direction=template_direction(-1)
        self.play(FadeIn(direction),run_time=.4)
        self.at("Here")
        dr=arrow(-1)
        self.play(Create(dr),run_time=.55)
        self.at("away from the fork")
        tag=heading("growth points away from fork")
        self.play(FadeIn(tag),run_time=.45)
        self.at("As more template opens")
        self.play(*opening(f),FadeOut(direction),run_time=.65)
        # Each orange seed is at the RIGHT end; its teal extension grows LEFT.
        # Repeat primer -> growth, rather than laying every primer at once.
        def build_piece(a,b):
            rna=enzyme(2,pt(b,-1,True))
            primer=rail(b-.8,b,-1,True,ORANGE)
            self.add(primer,rna)
            self.wait(.3)
            pol=enzyme(3,pt(b-.8,-1,True))
            self.remove(rna)
            self.play(FadeIn(pol),run_time=.15)
            segment,grow=growing(a,b-.8,-1,True)
            self.play(grow,pol.animate.move_to(pt(a,-1,True)),run_time=.5,rate_func=linear)
            self.play(FadeOut(pol),run_time=.1)
        self.at("RNA polymerase lays fresh primers")
        build_piece(*f.ranges[0])
        build_piece(*f.ranges[1])
        self.at("DNA polymerase builds short pieces")
        build_piece(*f.ranges[2])
        switch_text(self,tag,callout("lagging strand: in pieces",-1.7,-2.4,
                                   pt(-1.7,-1,True),30),.3)
        self.finish()


class S09SameTime(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        f=Fork(4,leading=True,pieces=True)
        # Leave room to build on BOTH arms during the same animation.
        f.leading.become(rail(-4.13,-3,1,True,TEAL))
        f.pieces[2].become(rail(-.65,-.45,-1,True,TEAL))
        self.add(f.all)
        self.at("Both new strands grow")
        # Matched simultaneous sweeps, not alternating shots.
        top=enzyme(3,pt(-3,1,True))
        low=enzyme(3,pt(-.65,-1,True))
        self.add(top,low,arrow(1),arrow(-1))
        upper_extension,grow_top=growing(-3,.53)
        lower_extension,grow_low=growing(-1.35,-.65,-1,True)
        self.play(grow_top,grow_low,*opening(f),
                  top.animate.move_to(pt(.53,1,True)),
                  low.animate.move_to(pt(-1.35,-1,True)),run_time=2.4,rate_func=linear)
        self.at("opposite directions force one into pieces")
        title=label("Both grow 5′ to 3′: opposite directions force pieces",0,3.13,32)
        self.play(FadeIn(title),run_time=.4)
        self.at("The lagging strand is not built later")
        self.play(Indicate(VGroup(f.leading,upper_extension),color=TEAL,scale_factor=1.01),
                  Indicate(VGroup(f.pieces,lower_extension),color=TEAL,scale_factor=1.01),run_time=.8)
        self.at("neither strand ever grows")
        bad=stamp("grows 3′ to 5′",-1.35,-2.13,30)
        cross=Cross(bad,stroke_color=RED,stroke_width=5)
        cross.layout_ok={"covered","straddle"}  # deliberate misconception cross-out
        self.play(FadeIn(bad),Create(cross),run_time=.4)
        # Hold the cross-out until the narration has finished saying "3' to 5'".
        self.finish()


class S10Ligase(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        f=Fork(4,leading=True,pieces=True)
        world=VGroup(f.templates,f.new,f.icons)
        self.add(world,f.roster,f.schematic)
        # Gently enlarge and lift the copying machinery; keep the roster fixed.
        scale=1.05
        offset=UP*.55
        def close(m): return m.scale(scale,about_point=ORIGIN).shift(offset)
        def tip(x): return pt(x,-1,True)*scale+offset
        self.at("After RNA primers are replaced with DNA")
        self.play(world.animate.scale(scale,about_point=ORIGIN).shift(offset),run_time=.65)
        replacement=close(VGroup(rail(-5.35,-4.13,1,True,TEAL),
            *[rail(b-.8,b,-1,True,TEAL) for a,b in f.ranges]))
        self.play(ReplacementTransform(f.primers,replacement),run_time=.85)
        self.at("tiny covalent breaks remain")
        gaps=close(gap_marks())
        title=label("backbone breaks",-3.0,.45,30)
        leaders=VGroup(*[Line([x,.15,0],tip(y)+UP*.23,color=TEXT,stroke_width=2)
                        for x,y in ((-3.5,-3.5),(-2.2,-1.5))])
        self.play(FadeIn(gaps),FadeIn(title),Create(leaders),run_time=.6)
        lig=enzyme(4,tip(-3.5)+DOWN*.7)
        self.at("Lige seals every break")
        self.play(FadeOut(leaders),FadeIn(lig),run_time=.2)
        for i,x in enumerate((-3.5,-1.5)):
            patch=close(rail(x-.15,x+.15,-1,True,TEAL,False))
            self.play(lig.animate.move_to(tip(x)),run_time=.3)
            self.play(FadeOut(gaps[i]),Create(patch),
                      Flash(tip(x),color=GREEN,line_length=.12,flash_radius=.23),run_time=.4)
        self.at("joining those pieces")
        title=switch_text(self,title,label("ligase: seals pieces",-2.7,.45,30),.3)
        self.play(Transform(f.roster,roster(5)),run_time=.2)
        self.at("one continuous strand")
        self.play(FadeOut(lig),run_time=.4)
        self.finish()


class S11PredictQ(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        f=Fork(5,leading=True,joined=True,primers=False)
        self.add(f.all)
        self.at("Now test what each enzyme does")
        self.play(*[Indicate(f.roster[i][0],color=COLORS[i],scale_factor=1.025)
                    for i in range(4)],run_time=.65)
        self.at("Suppose ligase fails")
        v=veil()
        self.remove(f.roster)
        f.roster=roster(5,True)
        self.add(f.roster)
        self.play(FadeIn(v),FadeIn(question()),run_time=.6)
        self.at("other four fork enzymes work normally")
        # Each slot keeps its own concept colour throughout the pulse.
        self.play(*[Indicate(f.roster[i][0],color=COLORS[i],scale_factor=1.025)
                    for i in range(4)],run_time=.65)
        self.at("What is left")
        self.play(Indicate(v[1],color=TEXT,scale_factor=1.08),run_time=.5)
        self.finish()


class S12Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        f,v,q=predict_frame()
        self.add(f.all,v,q)
        center=np.array([5.6,2.1,0])
        track=Circle(radius=.42,color=TEXT,stroke_width=2,stroke_opacity=.3).move_to(center)
        ring=Arc(radius=.42,start_angle=PI/2,angle=TAU,color=TEAL,stroke_width=7).shift(center)
        self.add(track,ring)
        base=f.duplex.copy()
        def breathe(m,alpha):
            m.become(base.copy().stretch(1+.065*np.sin(TAU*alpha),1))
        def countdown(m,alpha):
            m.become(Arc(radius=.42,start_angle=PI/2,angle=max(.001,TAU*(1-alpha)),
                         color=TEAL,stroke_width=7).shift(center))
        self.play(UpdateFromAlphaFunc(f.duplex,breathe),UpdateFromAlphaFunc(ring,countdown),
                  run_time=5,rate_func=linear)


class S13PredictReveal(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        f,v,q=predict_frame()
        self.add(f.all,v,q)
        self.at("You find long")
        # Swap the hidden answer before uncovering it; the pause itself exactly
        # rebuilds the preceding question's continuous, obscured neutral frame.
        self.remove(f.all)
        f=Fork(5,leading=True,pieces=True,primers=False,missing=True)
        self.add(f.all)
        self.bring_to_front(v,q)
        self.play(FadeOut(v),FadeOut(q),run_time=.65)
        lead=callout("continuous leading strand",-1.9,2.65,pt(-1.9,1,True),30)
        self.at("unbroken leading strands")
        self.play(FadeIn(lead),Indicate(f.leading,color=TEAL,scale_factor=1.01),run_time=.5)
        self.at("unjoined lagging pieces")
        gaps=gap_marks()
        low=callout("unjoined lagging pieces",-2.25,-2.45,pt(-2.25,-1,True),30)
        self.play(FadeIn(gaps),FadeIn(low),run_time=.5)
        self.at("New DNA still forms")
        self.play(Indicate(f.new,color=TEAL,scale_factor=1.015),run_time=.65)
        self.at("only sealing fails")
        self.play(Indicate(gaps,color=RED,scale_factor=1.15),run_time=.5)
        self.at("Blocking each enzyme")
        self.play(FadeOut(lead),FadeOut(low),run_time=.2)
        tags=("helicase × → stays shut","topoisomerase × → fork jams",
              "RNA polymerase × → no primer","DNA polymerase × → no new DNA",
              "ligase × → unjoined pieces")
        # A stacked list in the empty upper right, one line per roster ripple, then held.
        lines=VGroup(*[T(s,size=28) for s in tags]).arrange(DOWN,aligned_edge=LEFT,buff=.15)
        lines.move_to([2.75,2.21,0])
        for i in range(5):
            self.play(FadeIn(lines[i],shift=LEFT*.15),
                      Indicate(f.roster[i][0],color=RED,scale_factor=1.035),run_time=.18)
        self.finish()


def circle_world():
    center=np.array([-3.55,1.35,0.])
    radius=1.02
    ring=Circle(radius=radius,color=WHITE,stroke_width=7).move_to(center)
    origin=Dot(center+UP*radius,radius=.09,color=WHITE)
    # An internal return arc opens a clear theta bubble between two fork tips.
    inner=CubicBezier(center+[-radius,0,0],center+[-.55,-.32,0],
                      center+[.55,-.32,0],center+[radius,0,0],color=WHITE,stroke_width=6)
    copies=VGroup(inner)
    for side in (-1,1):
        copies.add(ParametricFunction(lambda t,side=side: center+np.array(
            [side*.9*np.sin(t),.9*np.cos(t),0]),t_range=[0,PI/2,.025],
            color=TEAL,stroke_width=5))
        copies.add(Arrow(center+[side*.82,.55,0],center+[side*1.05,.03,0],
                         color=TEAL,buff=0,stroke_width=4))
    return VGroup(ring,origin),copies


def linear_world():
    g=VGroup()
    y0=1.35
    for a,b in ((.25,.65),(2.05,2.45),(3.85,4.25),(5.65,6.05)):
        g.add(Line([a,y0,0],[b,y0,0],color=WHITE,stroke_width=7))
    copies=VGroup()
    for x in (1.35,3.15,4.95):
        for side in (1,-1):
            g.add(ParametricFunction(lambda t,x=x,side=side:
                  np.array([x-.7*np.cos(t),y0+side*.43*np.sin(t),0]),
                  t_range=[0,PI,.025],color=WHITE,stroke_width=6))
        # Paired copies follow the smooth template boundary, not straight ring edges.
        for side in (-1,1):
            for a,b in ((.3,1.4),(1.65,2.1),(2.3,2.78)) if side<0 else ((.3,.8),(1.,1.5),(1.7,2.78)):
                copies.add(ParametricFunction(lambda t,x=x,side=side:
                    np.array([x-.63*np.cos(t),y0+side*.29*np.sin(t),0]),
                    t_range=[a,b,.025],color=TEAL,stroke_width=5))
        for direction in (-1,1):
            copies.add(Arrow([x+direction*.2,2.16,0],[x+direction*.7,2.16,0],
                             color=TEAL,buff=0,stroke_width=4))
    return g,copies


def genome_chart():
    # House-style affine coordinate map, applied to log10(base pairs).
    x0,x1=-2.05,5.8
    def x(bp): return x0+(log10(bp)-6)/4*(x1-x0)
    g=VGroup(label("DNA copied per cell · log scale",0,-.88,30),
             label("computed from lesson values",0,-1.35,28))
    rounded=int(round(6e9/4.6e6/100)*100)
    for y,name,value,value_label in ((-1.99,"E. coli K-12",4.6e6,"~4.6 million bp"),
                                    (-2.76,"human cell",6e9,f"~6 billion bp (~{rounded:,}×)")):
        g.add(label(name,-4.55,y,28))
        bar=Rectangle(width=x(value)-x0,height=.54,stroke_color=WHITE,
                      fill_color=WHITE,fill_opacity=.17,stroke_width=2)
        bar.move_to([(x(value)+x0)/2,y,0])
        value_text=label(value_label,2.8,y,28)
        if value == 4.6e6:
            value_text.next_to(bar,RIGHT,buff=.18)
        g.add(bar,value_text)
    g.add(Line([x0,-3.18,0],[x1,-3.18,0],color=TEXT,stroke_width=2))
    for value,s in ((1e6,"10⁶"),(1e8,"10⁸"),(1e10,"10¹⁰")):
        g.add(Line([x(value),-3.18,0],[x(value),-3.28,0],color=TEXT),
              label(s,x(value),-3.52,28))
    return g


class S14CircleLinear(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        f=Fork(5,leading=True,pieces=True,primers=False)
        zoom=VGroup(f.templates,f.new,f.icons)
        self.add(zoom,f.schematic,f.roster)
        self.at("Forks like this copy chromosomes")
        self.play(FadeOut(f.schematic),FadeOut(f.roster),
                  zoom.animate.scale(.3).move_to([-3.55,1.05,0]),run_time=1.0)
        c,cc=circle_world()
        line,lc=linear_world()
        self.at("in bacteria and in humans")
        self.play(FadeOut(zoom),FadeIn(c),FadeIn(line),
                  FadeIn(label("E. coli K-12",-3.55,2.75,32)),
                  FadeIn(label("human cell",3.15,2.75,32)),
                  FadeIn(genome_chart()),FadeIn(label("schematic",5.35,3.36,28)),run_time=.65)
        self.at("E coli copies")
        self.play(*[Create(item) for item in cc],run_time=1.5)
        self.at("one starting point with two forks")
        self.play(FadeIn(label("1 circle · 1 origin · 2 forks",-3.55,-.1,28)),run_time=.45)
        self.at("A human cell copies")
        self.play(*[Create(item) for item in lc],run_time=1.0)
        self.at("46 linear chromosomes")
        self.play(FadeIn(label("46 linear chromosomes · many forks",3.15,-.1,28)),run_time=.45)
        self.at("using many forks at once")
        self.play(Indicate(lc,color=TEAL,scale_factor=1.03),run_time=.7)
        self.finish()


class S15Idea(SpokenScene):
    def construct(self):
        self.camera.background_color=BG
        f=Fork(5,leading=True,pieces=True,primers=False)
        # Older pieces are DNA; only the newest, bare region receives an RNA seed.
        f.pieces[2].become(rail(-1.35,-.65,-1,True,TEAL))
        primer=rail(-.45,.35,-1,True,ORANGE)
        rna=enzyme(2,pt(.35,-1,True)+DOWN*.75)
        pol=enzyme(3,pt(.1,1,True))
        lig=enzyme(4,pt(-3.5,-1,True)+UP*.5)
        gaps=gap_marks()
        self.add(f.all,primer,rna,pol,lig,gaps)
        self.at("Five enzymes run one moving fork")
        self.play(*[Indicate(f.roster[i][0],color=COLORS[i],scale_factor=1.015)
                    for i in range(5)],run_time=.7)
        self.at("both new strands grow")
        self.play(Create(arrow(1)),Create(arrow(-1)),*opening(f,dx=.22),run_time=.8)
        title=heading("Both strands grow 5′ to 3′")
        self.play(FadeIn(title),run_time=.5)
        self.at("That single direction")
        title=switch_text(self,title,heading("Opposite templates force pieces."),.5)
        self.at("one strand runs smooth")
        self.play(Indicate(f.leading,color=TEAL,scale_factor=1.015),run_time=.6)
        self.at("the other comes in stitched pieces")
        self.play(lig.animate.move_to(pt(-3.5,-1,True)),run_time=.25)
        self.play(Create(rail(-3.65,-3.35,-1,True,TEAL,False)),FadeOut(gaps[0]),
                  Flash(pt(-3.5,-1,True),color=GREEN,line_length=.1,flash_radius=.23),run_time=.35)
        self.play(lig.animate.move_to(pt(-1.5,-1,True)),run_time=.3)
        self.play(Create(rail(-1.65,-1.35,-1,True,TEAL,False)),FadeOut(gaps[1]),
                  Flash(pt(-1.5,-1,True),color=GREEN,line_length=.1,flash_radius=.23),run_time=.35)
        self.finish()


class S16End(EndCard):
    LINE = "Both grow 5′ to 3′; opposite templates force pieces."

    def construct(self):
        self.camera.background_color=BG
        super().construct()
