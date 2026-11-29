"""Speciation, chapter 1. Shared palette is already recorded in CHAPTERS.md.

label, stamp and Plot retain the ap-chi-square house helpers. All quantitative
geometry is computed from sequential survival, not hand-drawn. The world,
animals and pollinators are explicitly schematic. No molecular structures.
"""
from bp_style import *

ORANGE = "#F29E4C"  # same orange as ap-chi-square
PURPLE = "#B58BDB"
FLOW = WHITE
TRACK_Y = .35
ZYGOTE_X = 1.65
GATE_X = (-3.25, -.25, 3.25)
BLOCKS = np.array([.60, .90, .50])


def sequential(blocks):
    left = np.r_[1., np.cumprod(1 - np.asarray(blocks))]
    return left, left[:-1] - left[1:]


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=t.width+.45, height=t.height+.34,
                         corner_radius=.12, stroke_color=color, stroke_width=2,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


class Plot:
    """Reference film's affine data-to-screen plotting helper."""
    def __init__(self, box, xr, yr):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr
        self.parts = VGroup(Line(self.pt(xr[0], yr[0]), self.pt(xr[1], yr[0]), color=GREY, stroke_width=2),
                            Line(self.pt(xr[0], yr[0]), self.pt(xr[0], yr[1]), color=GREY, stroke_width=2))

    def pt(self, x, y):
        return np.array([self.x0+(x-self.xr[0])/(self.xr[1]-self.xr[0])*(self.x1-self.x0),
                         self.y0+(y-self.yr[0])/(self.yr[1]-self.yr[0])*(self.y1-self.y0), 0.])


def population(color, x, y=TRACK_Y):
    edge = Circle(1.02, color=color, stroke_width=3, fill_color=color, fill_opacity=.09).move_to([x,y,0])
    dots = VGroup(*[Dot([x+dx,y+dy,0],radius=.115,color=color)
                    for dx,dy in ((-.32,.25),(.28,.3),(0,0),(-.26,-.3),(.32,-.25))])
    return VGroup(edge,dots)


def zygote(y=TRACK_Y):
    return VGroup(DashedLine([ZYGOTE_X,y-1.45,0],[ZYGOTE_X,y+1.25,0],color=GOLD,dash_length=.14,stroke_width=3))


def stream(cuts=(-4.8,4.8), counts=(32,), y=TRACK_Y, moving=True):
    """Schematic moving white ribbons. Counts encode thinning, never a sample."""
    dots=VGroup()
    for lo,hi,n in zip(cuts[:-1],cuts[1:],counts):
        for j in range(n):
            frac=(j+.5)/n
            dy=((j%5)-2)*.18
            d=Dot([lo+frac*(hi-lo),y+dy,0],radius=.047,color=FLOW)
            if moving:
                d.phase=frac
                def drift(m,dt,lo=lo,hi=hi,dy=dy,y=y):
                    m.phase=(m.phase+dt*.28/max(hi-lo,.1))%1
                    m.move_to([lo+m.phase*(hi-lo),y+dy,0])
                d.add_updater(drift)
            dots.add(d)
    return dots


def world(line=True, cuts=(-4.8,4.8), counts=(32,), moving=True, y=TRACK_Y):
    # A broad channel, rather than an otherwise empty thin track.
    ribbon=RoundedRectangle(width=10.1,height=2.0,corner_radius=.42,
        stroke_color=TEXT,stroke_opacity=.15,fill_color=TEXT,fill_opacity=.035).move_to([0,y,0])
    rail=Line([-5.05,y,0],[5.05,y,0],stroke_width=2,color=TEXT).set_opacity(.16)
    pops=VGroup(population(TEAL,-5.65,y),population(ORANGE,5.65,y))
    flow=stream(cuts,counts,y,moving)
    g=VGroup(ribbon,rail,pops,flow)
    if line:g.add(zygote(y))
    return g


def gate(x,color=BLUE,y=TRACK_Y,height=3.0):
    # A sieve in side view: solid bars separated by visible openings.
    g=VGroup()
    for dy in np.linspace(-height/2,height/2,9):
        g.add(Line([x-.16,y+dy,0],[x+.16,y+dy,0],color=color,stroke_width=6))
    g.add(Line([x-.2,y-height/2-.08,0],[x-.2,y+height/2+.08,0],color=color,stroke_width=3),
          Line([x+.2,y-height/2-.08,0],[x+.2,y+height/2+.08,0],color=color,stroke_width=3))
    return g


def three_gates(height=3.0):
    return VGroup(*[gate(x,c,height=height) for x,c in zip(GATE_X,(BLUE,BLUE,RED))])


def schematic(y=-3.35):return label("schematic",-5.25,y,26)


def equid(color=TEAL, donkey=False):
    # Silhouette assembled as a single animal cartoon, no anatomical mechanism.
    body=Ellipse(width=1.75,height=.8,stroke_width=0,fill_color=color,fill_opacity=1)
    neck=Polygon([.45,.05,0],[.83,.9,0],[1.15,.82,0],[.91,-.15,0],stroke_width=0,fill_color=color,fill_opacity=1)
    head=Polygon([.78,.86,0],[1.22,.94,0],[1.62,.64,0],[1.5,.43,0],[.95,.5,0],stroke_width=0,fill_color=color,fill_opacity=1)
    ears=VGroup(*[Ellipse(width=.13,height=.65 if donkey else .35,stroke_width=0,fill_color=color,fill_opacity=1)
                 .rotate(-.18).move_to([x,1.02 if donkey else .98,0]) for x in (.91,1.09)])
    legs=VGroup(*[Line([x,-.2,0],[x-.08,-1.02,0],color=color,stroke_width=10) for x in (-.6,-.3,.45,.68)])
    tail=Line([-.8,.2,0],[-1.17,-.45,0],color=color,stroke_width=8)
    eye=Dot([1.24,.73,0],radius=.038,color=BG)
    return VGroup(body,neck,head,ears,legs,tail,eye)


def animal_world(question=False):
    w=world(False,cuts=(-4.2,4.2))
    w[0].stretch_to_fit_width(8.8);w[0].stretch_to_fit_height(1.1)
    w[1].stretch_to_fit_width(8.8)
    # Replace endpoint clusters with horses in exactly the same left/right world.
    w[2].set_opacity(0)
    h=equid(TEAL).set_height(1.65).move_to([-5.65,1.65,0])
    d=equid(ORANGE,True).flip(UP).set_height(1.65).move_to([5.65,1.65,0])
    names=VGroup(label("horse",-5.65,.5,32),label("donkey",5.65,.5,32))
    mule=equid(TEXT,True).set_height(1.45).move_to([0,-1.65,0])
    ml=label("mule",0,-2.7,32)
    q=stamp("One species, or two?",0,2.65,size=40)
    return w,h,d,names,mule,ml,q


def question_frame(moving=False, numbers=True):
    w=world(cuts=(-4.8,-3.25,-.25,3.25,4.8),counts=(14,0,0,0),moving=moving)
    gs=three_gates(height=2.4)
    labs=VGroup(label("1. habitat",-3.25,2.6,28,BLUE),label("2. pollinators",-.25,2.6,28,BLUE),
                label("3. hybrid fertility",3.55,2.6,28,RED))
    nums=VGroup(*[label(f"blocks {p:.0%}",x,2.05,28,c) for p,x,c in zip(BLOCKS,GATE_X,(BLUE,BLUE,RED))])
    ends=VGroup(label("100% start",-5.35,-1.1,28,FLOW),stamp("? left",5.3,-1.1,FLOW,30))
    q=label("Predict: how much gene flow\nleaks through?",0,-2.35,36)
    tags=VGroup(label("invented numbers",0,3.3,28),schematic())
    return w,gs,labs,nums,ends,q,tags


class S00Title(TitleCard):
    TITLE="When Does One Become Two?"
    LESSON="Speciation: Barriers, Tempo and Patterns"
    def construct(self):
        w=world()
        for i,d in enumerate(w[3]):d.set_color((TEAL,ORANGE,FLOW)[i%3])
        self.add(w,schematic())
        lesson=label(self.LESSON,0,3.1,26)
        title=label(self.TITLE,0,2.15,46)
        self.play(FadeIn(title),FadeIn(lesson),run_time=.4)
        self.wait(1.6)


class S01Question(SpokenScene):
    def construct(self):
        w,h,d,n,m,ml,q=animal_world()
        self.add(w,h,d,n,schematic())
        self.at("can mate")
        meet=VGroup(Dot([-.8,-.85,0],color=TEAL,radius=.12),Dot([.8,-.85,0],color=ORANGE,radius=.12))
        self.add(meet)
        self.play(meet[0].animate.move_to([0,-.85,0]),meet[1].animate.move_to([0,-.85,0]),run_time=.55)
        self.at("healthy foal")
        self.play(FadeOut(meet),FadeIn(m,shift=DOWN*.15),run_time=.5)
        self.play(FadeIn(ml),run_time=.25)
        self.at("stay distinct in nature")
        self.play(h.animate.shift(LEFT*.25),d.animate.shift(RIGHT*.25),run_time=.6)
        self.at("one species")
        self.play(FadeIn(q),run_time=.4)
        self.finish()


class S02Bsc(SpokenScene):
    def construct(self):
        w,h,d,n,m,ml,q=animal_world()
        h.shift(LEFT*.25);d.shift(RIGHT*.25)
        self.add(w,h,d,n,m,ml,schematic())
        pool=Ellipse(width=3.5,height=1.15,color=FLOW,fill_color=FLOW,fill_opacity=.07).move_to([0,1.75,0])
        dots=VGroup(*[Dot([x,1.75+(.2 if i%2 else -.2),0],radius=.09,color=c)
                      for i,(x,c) in enumerate(zip((-1.1,-.7,-.3,.3,.7,1.1),(TEAL,ORANGE,TEAL,ORANGE,TEAL,ORANGE)))])
        self.play(FadeIn(pool),FadeIn(dots),run_time=.4)
        self.at("biological species concept")
        self.play(FadeIn(label("biological species concept",0,3.05,32)),run_time=.4)
        self.at("shares a pool of genes")
        self.play(dots.animate.set_color(FLOW),run_time=.6)
        viable=stamp("viable",-2.6,-1.65,FLOW,28)
        fertile=stamp("fertile",2.6,-1.65,FLOW,28)
        self.at("survive")
        self.play(FadeIn(viable),run_time=.35)
        self.at("reproduce")
        self.play(FadeIn(fertile),run_time=.35)
        self.at("healthy")
        self.play(viable[0].animate.set_stroke(GREEN),viable[1].animate.set_color(GREEN),run_time=.4)
        check=VGroup(Line([-3.95,-1.6,0],[-3.83,-1.76,0],color=GREEN,stroke_width=5),Line([-3.83,-1.76,0],[-3.57,-1.43,0],color=GREEN,stroke_width=5))
        self.add(check)
        outgoing=Arrow([.9,-1.65,0],[1.65,-1.65,0],color=FLOW,buff=0)
        self.add(outgoing)
        self.at("almost always sterile")
        self.play(FadeOut(fertile),run_time=.25)
        sterile=label("almost always\nsterile",3.15,-1.7,30,RED)
        stop=Line([1.35,-2.05,0],[1.35,-1.25,0],color=RED,stroke_width=8)
        self.play(Create(stop),FadeIn(sterile),run_time=.45)
        self.at("horses and donkeys")
        self.play(FadeOut(pool),FadeOut(dots),run_time=.15)
        self.play(FadeIn(stamp("two species",0,1.8,size=38)),run_time=.25)
        self.finish()


class S03Geneflow(SpokenScene):
    def construct(self):
        w=world(False)
        self.add(w,schematic(),label("Speciation",0,3,40))
        self.at("genes flow freely")
        self.play(FadeIn(label("gene flow",0,2.1,32,FLOW)),run_time=.4)
        self.at("they stay mixed")
        self.play(w[2][0][1].animate.set_color(FLOW),w[2][1][1].animate.set_color(FLOW),run_time=.5)
        g=gate(-1.7)
        self.at("Reproductive barriers")
        self.play(FadeIn(g,shift=DOWN*.3),
                  w[2][0][1].animate.set_color(TEAL),
                  w[2][1][1].animate.set_color(ORANGE),run_time=.5)
        blocked=stream((-4.8,-1.7,4.8),(18,7))
        self.remove(w[3]);self.add(blocked)
        self.at("before a fertilized egg")
        z=zygote()
        before=Rectangle(width=6.65,height=2.0,stroke_width=0,fill_color=BLUE,fill_opacity=.10).move_to([-1.675,TRACK_Y,0]).set_z_index(-1)
        self.play(Create(z),FadeIn(before),run_time=.4)
        self.play(FadeIn(label("zygote line",ZYGOTE_X,-1.55,30,GOLD)),run_time=.3)
        zones=VGroup(label("before zygote",-2.35,-2.55,32,BLUE),label("after zygote",4.15,-2.55,32,RED))
        self.play(FadeIn(zones[0]),run_time=.3)
        self.at("and others act after",lead=.55)
        after=Rectangle(width=3.35,height=2.0,stroke_width=0,fill_color=RED,fill_opacity=.10).move_to([3.325,TRACK_Y,0]).set_z_index(-1)
        self.play(FadeIn(zones[1]),FadeIn(after),run_time=.3)
        self.wait(1.7)
        self.finish()


def pre_gates():
    xs=(-4.25,-2.9,-1.55,-.2,1.15)
    gs=VGroup(*[gate(x,BLUE,height=2.7) for x in xs])
    labs=VGroup()
    for i,(name,x) in enumerate(zip(("habitat","temporal","behavioural","mechanical","gametic"),xs)):
        y=2.25 if i%2==0 else -2.1
        text=label(name,x,y,28,BLUE)
        leader=Line([x,1.85 if i%2==0 else -1.2,0],
                    [x,1.7 if i%2==0 else -1.82,0],color=BLUE,stroke_width=2)
        labs.add(VGroup(text,leader))
    return gs,labs


class S04Prezygotic(SpokenScene):
    def construct(self):
        w=world()
        self.add(w,schematic(),label("zygote",ZYGOTE_X,-1.55,28,GOLD))
        gs,labs=pre_gates()
        self.at("called pre")
        self.play(FadeIn(label("prezygotic",-2.2,3.25,34,BLUE)),run_time=.35)
        flow=w[3]
        cue=("different habitats","different times","different courtships","Body parts","egg and sperm")
        for i,phrase in enumerate(cue):
            self.at(phrase,lead=.6)
            self.play(FadeIn(gs[i],shift=DOWN*.35),run_time=.3)
            self.play(FadeIn(labs[i]),run_time=.25)
            dot=Dot([gs[i].get_x()-.35,TRACK_Y,0],radius=.08,color=FLOW)
            self.add(dot)
            self.play(dot.animate.shift(UP*.9+LEFT*.2).set_opacity(0),run_time=.3)
            self.remove(dot)
            self.remove(flow)
            cuts=[-4.8]+[g.get_x() for g in gs[:i+1]]+[4.8]
            flow=stream(cuts,[max(1,round(20*.45**j)) for j in range(len(cuts)-1)])
            self.add(flow)
        self.finish()


class S05Postzygotic(SpokenScene):
    def construct(self):
        w=world(cuts=(-4.8,2.6,4.6,4.8),counts=(24,4,0))
        gs,_=pre_gates()
        self.add(w,gs,schematic(),label("zygote",ZYGOTE_X,-1.55,28,GOLD))
        self.at("fertilization succeed")
        self.play(gs.animate.shift(UP*.7).set_opacity(.2),run_time=.5)
        self.at("barriers still wait")
        self.play(FadeIn(label("postzygotic",3.75,3.1,34,RED)),run_time=.3)
        hybrids=VGroup(*[Circle(.14,color=FLOW,fill_color=FLOW,fill_opacity=.65)
                        .move_to([x,.65 if i%2 else .05,0])
                        for i,x in enumerate((2.05,3.15,3.7,4.05))])
        self.add(hybrids)
        g1=gate(2.6,RED,height=2.7);g2=gate(4.6,RED,height=2.7)
        self.at("Hybrid offspring may fail",lead=.4)
        self.play(FadeIn(g1,shift=DOWN*.3),hybrids[1:3].animate.set_opacity(.15),run_time=.45)
        self.remove(w[3]);self.add(stream((-4.8,2.6,4.6,4.8),(24,2,0)))
        inv=VGroup(label("hybrid inviability",-.1,-2.1,28,RED),
            Line([1.65,-2.1,0],[2.6,-2.1,0],color=RED,stroke_width=2),
            Line([2.6,-2.1,0],[2.6,-1.15,0],color=RED,stroke_width=2))
        self.at("hybrid inviability",lead=.4)
        self.play(FadeIn(inv),run_time=.3)
        self.at("hybrids may survive",lead=.4)
        mule=equid(TEXT,True).set_height(1.05).move_to([3.7,-1.7,0])
        self.play(FadeIn(mule),run_time=.3)
        self.at("fail to make working gametes",lead=.45)
        outgoing=Arrow([4.5,-1.7,0],[5.8,-1.7,0],buff=0,color=FLOW)
        stop=Line([5.35,-2.08,0],[5.35,-1.32,0],color=RED,stroke_width=7)
        ster=VGroup(label("hybrid sterility",4.5,-2.95,28,RED),
            Line([5.35,-2.2,0],[5.35,-2.65,0],color=RED,stroke_width=2))
        self.play(FadeIn(g2,shift=DOWN*.3),GrowArrow(outgoing),run_time=.4)
        self.play(Create(stop),FadeIn(ster),run_time=.35)
        self.finish()


class S06GuidingIdea(SpokenScene):
    def construct(self):
        w=world(cuts=(-4.8,-3.25,-.25,3.25,4.8),counts=(20,10,4,1))
        self.add(w,three_gates(),schematic())
        self.at("Two populations become two species")
        idea=label("stacked barriers stop gene flow",0,2.8,36)
        self.play(FadeIn(idea),run_time=.5)
        self.at("No single gate")
        self.play(Indicate(w[3],color=FLOW,scale_factor=1.01),run_time=.65)
        self.at("leaky sieve")
        self.play(FadeIn(label("leaky sieves",0,-1.8,32)),run_time=.4)
        self.at("catching part",lead=.6)
        self.play(FadeIn(label("analogy limit: real barriers can interact",0,-2.65,28)),run_time=.4)
        self.finish()


class S07Question(SpokenScene):
    def construct(self):
        w,gs,labs,nums,ends,q,tags=question_frame(moving=True)
        self.add(w,gs,tags)
        self.at("Habitat blocks")
        self.play(FadeIn(labs[0]),FadeIn(nums[0]),FadeIn(ends[0]),run_time=.4)
        self.at("Pollinators block")
        self.play(FadeIn(labs[1]),FadeIn(nums[1]),run_time=.4)
        self.at("Reduced hybrid fertility")
        self.play(FadeIn(labs[2]),FadeIn(nums[2]),run_time=.4)
        self.at("Roughly how much")
        self.play(FadeIn(q),FadeIn(ends[1]),run_time=.5)
        # The next scene rebuilds this exact still frame.
        for m in w[3]:m.clear_updaters()
        # Reset to the helper's initial positions for a seamless still pause.
        w[3].become(stream((-4.8,-3.25,-.25,3.25,4.8),(14,0,0,0),moving=False))
        self.finish()


class S08Predict(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.add(*question_frame(moving=True))
        remaining=ValueTracker(5)
        ring=always_redraw(lambda: Arc(radius=.36,start_angle=PI/2,
            angle=TAU*max(remaining.get_value(),.001)/5,color=GOLD,stroke_width=5)
            .move_arc_center_to([5.8,3.2,0]))
        self.add(Circle(.36,color=TEXT,stroke_opacity=.25).move_to([5.8,3.2,0]),ring)
        self.play(remaining.animate.set_value(0),run_time=5,rate_func=linear)


def ledger(blocks=BLOCKS):
    left,share=sequential(blocks)
    p=Plot((-4.3,3.1,-2.9,-1.05),(0,3),(0,1))
    bars=VGroup();vals=VGroup()
    for i,v in enumerate(left):
        x=p.pt(i,0)[0]
        bar=Rectangle(width=1.15,height=1.85*v,stroke_width=0,fill_color=FLOW,fill_opacity=.8).move_to([x,-2.9+1.85*v/2,0])
        bars.add(bar)
        vals.add(label(f"{100*v:.0f}%"+(" left" if i else ""),x,-3.3,28,FLOW))
    return bars,vals,share


def model_stream(blocks=BLOCKS):
    left,_=sequential(blocks)
    cuts=(-4.8,*GATE_X,4.8)
    # Same spatial density per surviving fraction in each interval.
    counts=[max(1,round(13*(hi-lo)*v)) for lo,hi,v in zip(cuts[:-1],cuts[1:],left)]
    return stream(cuts,counts)


class S09Reveal(SpokenScene):
    def construct(self):
        w=world(counts=(0,))
        flow=model_stream()
        gs=three_gates(height=2.0);bars,vals,share=ledger()
        names=VGroup(label("habitat",-3.25,2.55,28,BLUE),label("pollinators",-.25,2.55,28,BLUE),label("hybrid fertility",3.25,2.55,28,RED))
        header=label("computed (invented numbers)",0,3.3,28)
        self.add(w,flow,gs,names,header)
        shares=VGroup(*[label(f"{100*v:.0f}% share",x,1.75,28,c) for v,x,c in zip(share,GATE_X,(BLUE,BLUE,RED))])
        self.at("Almost none")
        result=label("2% left\n98% blocked",5.2,-2.3,30,FLOW)
        self.play(FadeIn(result),run_time=.3)
        self.at("stream shrinks")
        self.play(LaggedStart(*[GrowFromEdge(b,DOWN) for b in bars],lag_ratio=.3),FadeIn(vals),run_time=.9)
        self.at("Each gate acts only")
        self.play(FadeIn(shares),run_time=.3)
        self.at("leaks multiply")
        eq=label("0.40 × 0.10 × 0.50 = 0.02",0,-1.4,28,FLOW,True)
        # Backplate keeps the equation clear of the live track.
        plate=BackgroundRectangle(eq,color=BG,fill_opacity=1,buff=.12)
        self.play(FadeIn(VGroup(plate,eq)),run_time=.25)
        self.at("rather than adding up",lead=.4)
        wrong=stamp("never add: 60 + 90 + 50",0,-1.4,RED,28)
        strike=Line(wrong.get_corner(DL)+RIGHT*.12,wrong.get_corner(UR)+LEFT*.12,color=RED,stroke_width=3)
        self.play(FadeOut(plate),FadeOut(eq),FadeIn(wrong),Create(strike),run_time=.25)
        self.at("Swapping the first two gates",lead=.5)
        self.play(FadeOut(wrong),FadeOut(strike),run_time=.2)
        # One parameter drives surviving fractions, shares, bars and density
        # throughout the swap. The final two survival fractions remain fixed.
        self.remove(shares,flow,bars,vals,*bars,*vals)
        swap=ValueTracker(0)
        def swap_blocks():
            first=.4-.3*swap.get_value()
            return np.array([1-first,1-.04/first,.5])
        dynamic_bars=always_redraw(lambda: ledger(swap_blocks())[0])
        dynamic_vals=always_redraw(lambda: ledger(swap_blocks())[1])
        dynamic_shares=always_redraw(lambda: VGroup(*[
            label(f"{100*v:.0f}% share",x,1.75,28,c)
            for v,x,c in zip(sequential(swap_blocks())[1],GATE_X,(BLUE,BLUE,RED))]))
        dynamic_flow=always_redraw(lambda: model_stream(swap_blocks()))
        self.add(dynamic_bars,dynamic_vals,dynamic_shares,dynamic_flow)
        self.play(MoveAlongPath(names[0],ArcBetweenPoints(names[0].get_center(),[-.25,2.55,0],angle=1.0)),
                  MoveAlongPath(names[1],ArcBetweenPoints(names[1].get_center(),[-3.25,2.55,0],angle=1.0)),
                  gs[0].animate.move_to([-.25,TRACK_Y,0]),
                  gs[1].animate.move_to([-3.25,TRACK_Y,0]),
                  swap.animate.set_value(1),run_time=.75)
        # Resume ambient drift after the quantitative transition is complete.
        self.remove(dynamic_flow);self.add(model_stream(BLOCKS[[1,0,2]]))
        for m in (dynamic_bars,dynamic_vals,dynamic_shares):m.clear_updaters()
        self.at("final trickle stays the same")
        self.play(Indicate(result,scale_factor=1.05,color=FLOW),run_time=.5)
        self.finish()


def flower(color,x,y):
    stem=Line([x,y-.9,0],[x,y+.25,0],color=GREEN,stroke_width=5)
    petals=VGroup(*[Ellipse(width=.43,height=.75,color=color,fill_color=color,fill_opacity=.7,stroke_width=2)
        .rotate(a).move_to([x+.3*np.sin(a),y+.25+.3*np.cos(a),0]) for a in np.arange(5)*TAU/5])
    return VGroup(stem,petals,Dot([x,y+.25,0],radius=.13,color=TEXT))


def bee():
    return VGroup(Ellipse(width=.6,height=.35,color=TEXT,fill_color=TEXT,fill_opacity=.6),
        Ellipse(width=.4,height=.25,color=TEXT).rotate(.5).shift(UP*.23+LEFT*.13),
        Ellipse(width=.4,height=.25,color=TEXT).rotate(-.5).shift(UP*.23+RIGHT*.13),
        Line([-.1,-.16,0],[-.1,.16,0],color=BG,stroke_width=4),
        Line([.12,-.16,0],[.12,.16,0],color=BG,stroke_width=4))


def bird():
    return VGroup(Ellipse(width=.65,height=.3,color=TEXT,fill_opacity=.7),
        Polygon([-.1,.1,0],[-.6,.85,0],[.32,.17,0],color=TEXT,fill_opacity=.4),
        Line([.25,.1,0],[.9,.15,0],color=TEXT,stroke_width=3),
        Polygon([-.25,0,0],[-.8,-.12,0],[-.55,.2,0],color=TEXT,fill_opacity=.7))


class S10Mimulus(SpokenScene):
    def construct(self):
        w=world(cuts=(-4.8,-3.25,-.25,3.25,4.8),counts=(12,5,2,1))
        self.add(w,schematic(y=-2.95))
        self.remove(w[4])
        self.add(DashedLine([ZYGOTE_X,-.25,0],[ZYGOTE_X,1.6,0],color=GOLD,dash_length=.14))
        flowers=VGroup(flower(TEAL,-5.5,.55),flower(ORANGE,5.5,.55))
        self.play(w[2].animate.set_opacity(0),FadeIn(flowers),run_time=.55)
        self.at("Pink high")
        self.play(FadeIn(label("Mimulus lewisii",-3.75,3.15,30,TEAL)),
                  FadeIn(label("pink · high elevation",-3.7,2.55,28)),run_time=.4)
        b=bee().move_to([-5.65,1.95,0]);self.play(FadeIn(b),run_time=.35)
        self.at("bumblebees")
        self.play(FadeIn(label("bumblebees",-3.6,2.03,28)),run_time=.3)
        self.at("red lower")
        self.play(FadeIn(label("Mimulus cardinalis",3.5,3.15,30,ORANGE)),
                  FadeIn(label("red · lower elevation",3.6,2.55,28)),run_time=.4)
        h=bird().flip(UP).move_to([5.8,1.85,0]);self.play(FadeIn(h),run_time=.35)
        self.at("hummingbirds")
        self.play(FadeIn(label("hummingbirds",3.6,2.03,28)),run_time=.3)
        self.at("cross them by hand")
        bridge=VGroup(Line([-4.5,-.65,0],[4.5,-.65,0],color=FLOW,stroke_width=4),label("hand cross works",0,-1.45,28,FLOW))
        self.play(FadeIn(bridge),run_time=.4)
        self.at("Yet in nature")
        self.play(FadeOut(bridge),run_time=.3)
        self.add(VGroup(*[gate(x,c,height=1.7) for x,c in zip(GATE_X,(BLUE,BLUE,RED))]))
        self.at("estimated to block",lead=.8)
        # Ramsey et al. 2003 Table 2: species-specific ecogeographic,
        # pollinator and pollen-precedence strengths. Average contributions,
        # not a product of averages. Source: faculty.washington.edu/toby/doc/Ramsey2003Evolution.pdf
        pre=1-np.mean([(1-.587)*(1-.976)*(1-.708),
                       (1-.587)*(1-.976)*(1-.958)])
        total=np.mean([.99744,.99988])  # 99.866%, displayed rounded to 99.87%
        x0=-5.2;width=10.4;y=-1.65
        outline=Rectangle(width=width,height=.5,color=TEXT,stroke_width=2).move_to([0,y,0])
        blue=Rectangle(width=width*pre,height=.5,stroke_width=0,fill_color=BLUE,fill_opacity=1).move_to([x0+width*pre/2,y,0])
        red=Rectangle(width=width*(total-pre),height=.5,stroke_width=0,fill_color=RED,fill_opacity=1).move_to([x0+width*(pre+total)/2,y,0])
        rest=Rectangle(width=width*(1-total),height=.5,stroke_width=0,fill_color=FLOW,fill_opacity=1).move_to([x0+width*(1+total)/2,y,0])
        tick=Line([x0+width*pre,y-.35,0],[x0+width*pre,y+.35,0],color=GOLD,stroke_width=2)
        self.play(Create(outline),GrowFromEdge(blue,LEFT),FadeIn(red),FadeIn(rest),Create(tick),run_time=.45)
        # A magnified endpoint makes the subpixel postzygotic / residual portions legible.
        zoomx=2.6;zoomw=3.;zoomstart=.996
        zoom=VGroup()
        for lo,hi,c in ((zoomstart,pre,BLUE),(pre,total,RED),(total,1.,FLOW)):
            zoom.add(Rectangle(width=zoomw*(hi-lo)/(1-zoomstart),height=.34,
                stroke_width=0,fill_color=c,fill_opacity=1).move_to([
                zoomx+zoomw*((lo+hi)/2-zoomstart)/(1-zoomstart),-2.45,0]))
        zoom.add(Line([5.2,-1.98,0],[5.6,-2.24,0],color=TEXT,stroke_width=1.5),
                 label("endpoint ×250",.5,-2.95,26),
                 label("0.13% left",4.9,-3.0,26,FLOW))
        self.play(FadeIn(zoom),FadeIn(label("estimated average: 99.87% blocked",0,-.85,30,FLOW)),
                  FadeIn(label("mostly prezygotic",-2.5,-2.4,28,BLUE)),run_time=.3)
        citation=label("Ramsey et al., Evolution, 2003 / this pair alone",0,-3.5,26)
        self.play(FadeIn(citation),run_time=.25)
        self.finish()


class S11Limits(SpokenScene):
    def construct(self):
        w=world(line=False,cuts=(-4.8,4.8),counts=(30,),y=1.65)
        self.add(w,schematic())
        title=label("biological species concept",0,3.25,34)
        self.add(title)
        # Fossil shell cartoon; curves are explicitly schematic, not data plots.
        shell=VGroup(Arc(radius=.65,start_angle=0,angle=PI,color=TEXT,stroke_width=4),
            Line([-.65,0,0],[.65,0,0],color=TEXT,stroke_width=4),
            *[Line([0,-.1,0],[.58*np.cos(a),.58*np.sin(a),0],color=TEXT,stroke_width=2) for a in np.linspace(.3,2.8,5)]).move_to([-3.4,-.75,0])
        rods=VGroup(*[RoundedRectangle(width=.45,height=1.1,corner_radius=.21,color=TEXT,fill_color=TEXT,fill_opacity=.08).rotate(a).move_to([x,-.75,0]) for x,a in ((2.9,-.3),(3.6,.3))])
        self.add(shell,rods)
        self.at("living sexually reproducing populations")
        self.play(FadeIn(label("living, sexual populations",0,2.65,28)),run_time=.4)
        self.at("cannot test fossils")
        fossil_name=label("fossils",-3.4,-1.55,30)
        self.play(FadeIn(fossil_name),run_time=.25)
        self.at("asexual microbes")
        microbe_name=label("asexual microbes",3.3,-1.55,30)
        self.play(FadeIn(microbe_name),run_time=.3)
        no=label("no mating test",0,-2.2,30,RED)
        marks=VGroup(Line([-4.15,-1.2,0],[-2.65,-.25,0],color=RED,stroke_width=3),
                     Line([2.5,-1.35,0],[4.,-.15,0],color=RED,stroke_width=3),
                     Line([-2.65,-1.35,0],[-1.4,-2.,0],color=RED,stroke_width=1.5),
                     Line([2.45,-.65,0],[1.4,-.65,0],color=RED,stroke_width=1.5),
                     Line([1.4,-.65,0],[1.4,-2.,0],color=RED,stroke_width=1.5))
        self.play(FadeIn(no),Create(marks),run_time=.3)
        self.at("body form")
        banner=VGroup(label("body form",-3.2,-2.95,30),label("ecology",0,-2.95,30),label("DNA",3.2,-2.95,30))
        self.play(FadeIn(banner[0]),run_time=.3)
        self.at("ecology")
        self.play(FadeIn(banner[1]),run_time=.3)
        self.at("DNA instead")
        self.play(FadeIn(banner[2]),run_time=.3)
        self.at("rare hybrids")
        self.remove(w[3])
        raretext=label("rare hybrids",0,-.5,34)
        low=label("if gene flow stays low",0,-1.55,32)
        self.remove(shell,rods,no,marks,banner,*banner,fossil_name,microbe_name)
        self.add(raretext,low)
        rare=Dot([-3.5,1.65,0],radius=.12,color=FLOW)
        self.add(rare)
        self.play(rare.animate.move_to([3.9,1.65,0]),run_time=.6)
        self.at("without merging species")
        self.play(w[2].animate.set_stroke(width=5),run_time=.4)
        self.at("gene flow stays low")
        self.play(Indicate(low,scale_factor=1.03),run_time=.4)
        self.finish()


class S12Idea(SpokenScene):
    def construct(self):
        w=world(cuts=(-4.8,-3.25,-.25,3.25,4.8),counts=(22,9,2,1))
        gs=three_gates()
        self.add(w,gs,schematic(),label("Speciation",0,3.05,42))
        self.at("cutting the stream of genes")
        self.play(FadeIn(label("gene flow",0,2.15,32,FLOW)),run_time=.4)
        self.at("Pre")
        self.play(FadeIn(label("prezygotic",-2.2,-1.6,32,BLUE)),run_time=.4)
        self.at("post")
        self.play(FadeIn(label("postzygotic",3.4,-1.6,32,RED)),run_time=.4)
        self.at("barriers stack")
        self.play(gs.animate.set_stroke(width=7),run_time=.5)
        self.at("turning leaky filters")
        self.play(FadeIn(label("leaky filters stack → almost no gene flow",0,-2.7,32)),run_time=.5)
        self.finish()


class S13End(EndCard):
    LINE="Partial barriers stack, reducing gene flow to almost none."
