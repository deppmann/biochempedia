"""Pull One Thread: reported data, schematic habitats, and a stated portfolio model.

All geometry for reported bars is affine in Paine 15/8, Gillis 10/7/8,
and Isbell's approximate 50/25 percent shifts. The Cedar Creek demonstration
is NOT observed data: B(S,t)=100+mean(epsilon_i,t), epsilon~N(0,25^2),
with a fixed RNG seed; averaging independent responses reduces variation.
"""
from bp_style import *

config.background_color = BG
ORANGE = '#F29E4C'
ROCK = '#29343D'
SOIL = '#233344'
CX = 1.85


def label(s, x, y, size=28, color=TEXT, **kwargs):
    return T(s, size=max(26, size), color=color, line_spacing=.9, **kwargs).move_to([x, y, 0])


def heading(s, color=TEXT):
    return label(s, CX, 3.25, 32, color)


def card(s, x, y, w=7.8, h=.86, size=30, color=TEXT):
    return VGroup(RoundedRectangle(width=w, height=h, corner_radius=.12,
        stroke_color=color, stroke_width=2, fill_color=BG, fill_opacity=1).move_to([x,y,0]),
        label(s,x,y,size,color))


def star(x=0, y=0, r=.42):
    return Polygon(*[[x+(r if i%2==0 else r*.43)*np.cos(PI/2+i*PI/5),
                      y+(r if i%2==0 else r*.43)*np.sin(PI/2+i*PI/5),0]
                     for i in range(10)], color=GOLD, fill_color=GOLD, fill_opacity=.85, stroke_width=2)


def organism(kind=0, color=TEAL, h=.32):
    if kind%5==0:
        g=VGroup(Ellipse(width=.42,height=.27,color=color,fill_opacity=.45),
                 Arc(radius=.11,start_angle=0,angle=PI,color=color))
    elif kind%5==1:
        g=VGroup(Ellipse(width=.25,height=.45,color=color,fill_opacity=.6).rotate(-.4),
                 Line([-.06,-.13,0],[.08,.14,0],color=color,stroke_width=1))
    elif kind%5==2:
        g=VGroup(Arc(radius=.22,start_angle=0,angle=PI,color=color),
                 Line([-.22,0,0],[.22,0,0],color=color))
    elif kind%5==3:
        g=VGroup(RoundedRectangle(width=.44,height=.24,corner_radius=.08,color=color,fill_opacity=.4),
                 *[Line([x,-.09,0],[x,.09,0],color=color,stroke_width=1) for x in (-.1,0,.1)])
    else:
        g=VGroup(Circle(.18,color=color,fill_opacity=.4),Arc(radius=.1,start_angle=0,angle=1.6*PI,color=color))
    return g.set_height(h)


def plant(kind=0, h=1.1, color=GREEN):
    """Six distinct silhouettes: broadleaf, flower, grass, fern, conifer, seedhead."""
    k=kind%6
    g=VGroup(Line([0,0,0],[0,h,0],color=color,stroke_width=2.5))
    if k==2:
        g=VGroup(*[ArcBetweenPoints([0,0,0],[dx*h,h*(1-.3*abs(dx)),0],angle=-dx*.7,color=color)
                    for dx in (-.4,-.2,0.01,.2,.4)])
    elif k==4:
        for j in range(3):
            g.add(Triangle(color=color,fill_opacity=.65).set_width(h*(.55-j*.1)).set_height(h*.34)
                  .move_to([0,h*(.3+j*.25),0]))
    else:
        for j in range(4 if k==3 else 3):
            yy=h*(.2+j*(.18 if k==3 else .24))
            for side in ((-1,1) if k==3 else ((-1 if j%2 else 1),)):
                if k==5:
                    leaf=Line([0,yy,0],[side*h*.2,yy+h*.15,0],color=color,stroke_width=3)
                else:
                    leaf=Ellipse(width=h*(.32 if k==0 else .22),height=h*.11,color=color,fill_opacity=.75)
                    leaf.rotate(side*.5).move_to([side*h*.12,yy,0])
                g.add(leaf)
        if k==1:
            for a in np.linspace(0,TAU,6,endpoint=False):
                g.add(Circle(h*.065,color=color,fill_opacity=.8).move_to([h*.09*np.cos(a),h+h*.09*np.sin(a),0]))
        if k==5:
            g.add(Ellipse(width=h*.12,height=h*.27,color=color,fill_opacity=.8).move_to([0,h,0]))
    return g


def habitat(grass=False, moving=True, kelp=False):
    x0,x1=-6.37,-3.33
    bg=RoundedRectangle(width=3.2,height=5.8,corner_radius=.15,stroke_color=BLUE,
        stroke_width=1.8,fill_color=BLUE,fill_opacity=.08).move_to([-4.85,.1,0])
    base=Polygon([x0,-2.68,0],[x1,-2.68,0],[x1,-.65,0],[-4.35,-.35,0],[-5.2,-.7,0],[x0,-.48,0],
        stroke_color=BLUE,fill_color=SOIL if grass else ROCK,fill_opacity=1,stroke_width=1.5)
    g=VGroup(bg,base)
    if grass:
        for j in range(8):
            p=plant(j,.85+.14*(j%4)).shift([-6.1+j*.35,-.55,0])
            if moving:
                p.anchor=p.get_bottom().copy(); p.phase=0.
                def sway(m,dt):
                    old=.018*np.sin(m.phase); m.phase+=dt*.5
                    m.rotate(.018*np.sin(m.phase)-old,about_point=m.anchor)
                p.add_updater(sway)
            g.add(p)
    else:
        for j in range(15):
            g.add(organism(j,TEAL,.25).move_to([-6.1+(j%5)*.61,-1.05-(j//5)*.56,0]))
        # Dedicated water/rock-margin positions, clear of the organism grid and ridge.
        if kelp:
            g.add(star(-5.9,1.02,.21),star(-3.7,1.02,.21))
        else:
            g.add(star(-5.65,.2,.29),star(-4.05,.2,.27))
        if kelp:
            for j in range(3):
                g.add(plant(j,1.25+j*.08).shift([-5.9+j*.95,-.65,0]))
            g.add(VGroup(Ellipse(width=.5,height=.22,color=TEAL,fill_opacity=.6),
                Triangle(color=TEAL,fill_opacity=.6).scale(.13).rotate(PI/2).shift(LEFT*.32)).move_to([-4.9,.95,0]))
        wave=VMobject(color=BLUE,stroke_width=2.2); wave.phase=0.
        def ripple(m,dt):
            m.phase+=dt*.35
            m.set_points_smoothly([[x,1.45+.08*np.sin(3*x+m.phase),0] for x in np.linspace(x0+.15,x1-.15,36)])
        ripple(wave,0)
        if moving: wave.add_updater(ripple)
        g.add(wave)
    g.add(label('Minnesota prairie' if grass else 'Washington shore',-4.85,3.25,27),
          label('schematic',-4.85,-3.2,26))
    return g


class Patches:
    def __init__(self,removed=True):
        self.bases,self.life,self.stars=VGroup(),VGroup(),VGroup()
        for k,x in enumerate((-.4,4.1)):
            self.bases.add(RoundedRectangle(width=3.7,height=2.8,corner_radius=.13,
                stroke_color=TEAL if k==0 else WHITE,fill_color=ROCK,fill_opacity=1,stroke_width=2.5).move_to([x,.05,0]))
            icons=VGroup(*[(plant(2,.28) if i==14 else organism(i,TEAL,.28))
                .move_to([x-1.4+(i%5)*.69,.45-(i//5)*.69,0]) for i in range(15)])
            self.life.add(icons)
            self.stars.add(star(x+.9,1.02,.29))
        self.names=VGroup(label('removal patch',-.4,1.85),label('control: untouched',4.1,1.85),label('8 m × 2 m',-.4,-1.8))
        self.all=VGroup(self.bases,self.life,self.names)
        if not removed:self.all.add(self.stars[0])
        self.all.add(self.stars[1])


def predict_frame(moving=True):
    p=Patches()
    return VGroup(habitat(moving=moving),p.all,
        label('before: 15 species',-.4,3.15,28,TEAL),card('after: ?',-.4,2.5,w=2.9,h=.62,size=28,color=TEAL),
        card('Predict: more species or fewer?',CX,-2.75,w=8.9,h=.95,size=36))


def bar_pair(values=(50,25)):
    counts=values==(15,8); ymax=15 if counts else 60
    bottom,top=-2.1,2.1; axisx=-.75
    axes=VGroup(Line([axisx,bottom,0],[5.9,bottom,0],color=WHITE),Line([axisx,bottom,0],[axisx,top,0],color=WHITE))
    for v in ((0,5,10,15) if counts else (0,20,40,60)):
        y=bottom+(top-bottom)*v/ymax
        axes.add(label(str(v)+('' if counts else '%'),axisx-.5,y,28),Line([axisx-.1,y,0],[axisx,y,0],color=WHITE))
    axisname=label('Species count' if counts else 'Productivity shift (%)',-2.17,0,28).rotate(PI/2)
    axes.add(axisname)
    bars,nums,names=VGroup(),VGroup(),VGroup()
    for i,(x,v,c) in enumerate(zip((.65,4.25),values,(TEAL,TEAL) if counts else (RED,TEAL))):
        h=(top-bottom)*v/ymax
        bars.add(Rectangle(width=1.55,height=h,color=c,fill_opacity=.7).move_to([x,bottom+h/2,0]))
        nums.add(label(('' if counts else '~')+str(v)+('' if counts else '%'),x,bottom+h+.32,34,c))
        names.add(label(('before removal','after removal')[i] if counts else ('1–2 species','16–32 species')[i],x,bottom-.5))
    return axes,bars,nums,names


class S00Title(TitleCard):
    TITLE='Pull One Thread'
    LESSON='Keystones, Invaders and Ecosystem Disruption'
    def construct(self):
        self.add(habitat(),label('Keystones, Invaders\nand Ecosystem Disruption',CX,1.7),label(self.TITLE,CX,.2,52))
        self.play(Create(Line([.6,-.65,0],[3.1,-.65,0],color=GOLD,stroke_width=4)),run_time=.55)
        self.finish()


class S01Question(SpokenScene):
    def construct(self):
        p=Patches(removed=False)
        self.add(habitat(),p.bases,p.life,p.stars)
        self.at('On a rocky Washington shore')
        self.play(FadeIn(heading('Mukkaw Bay, Washington')),FadeIn(p.names),run_time=.65)
        self.at('kept every ochre sea star off')
        self.play(FadeOut(p.stars[0],shift=UP*1.2),run_time=.8)
        tag=label('kept free of sea stars\nfrom June 1963',-.4,-2.65,28,GOLD)
        self.play(FadeIn(tag),run_time=.4)
        self.at('A neighboring patch stayed untouched')
        self.play(Indicate(p.bases[1],color=WHITE,scale_factor=1.02),run_time=.7)
        self.at('Did removing a predator')
        self.play(ReplacementTransform(tag,card('More species, or fewer?',CX,-2.65,w=8.4,size=40)),run_time=.5)
        self.finish()


class S02Setup(SpokenScene):
    def construct(self):
        p=Patches(removed=False)
        self.add(habitat(),p.all,heading('Robert Paine · June 1963'))
        self.at('shoreline life')
        hunter=star(CX,1.1,.56)
        self.play(FadeOut(p.all),FadeIn(hunter),run_time=.5)
        species_name=label('Pisaster ochraceus',CX,2.2,28,GOLD,slant=ITALIC)
        self.add(species_name)
        prey,names=VGroup(),VGroup()
        for i,x in enumerate((-1.65,.1,1.85,3.6,5.35)):
            icon=organism(i,ORANGE if i<2 else TEAL,.6).move_to([x,-.6,0])
            link=Line([CX,.5,0],[x,-.18,0],color=GOLD,stroke_width=2)
            prey.add(VGroup(link,icon))
            names.add(label(('barnacles','mussels','limpets','chitons','snails')[i],x,-1.45,28))
        self.play(LaggedStart(*[FadeIn(g) for g in prey],lag_ratio=.1),run_time=.65)
        for cue,name in zip(('barnacles','mussels','limpets','chitons','snails'),names):
            self.at(cue);self.play(FadeIn(name),run_time=.2)
        self.at('Pulling it away')
        self.play(FadeOut(hunter,shift=UP*.5),FadeOut(prey),FadeOut(names),FadeOut(species_name),run_time=.4)
        q=Patches();self.play(FadeIn(q.all),run_time=.4)
        self.finish()


class S03QuestionPredict(SpokenScene):
    def construct(self):
        p=Patches();self.add(habitat(),p.all)
        self.at('With that predator gone')
        self.play(FadeIn(label('before: 15 species',-.4,3.15,28,TEAL)),FadeIn(card('after: ?',-.4,2.5,w=2.9,h=.62,size=28,color=TEAL)),run_time=.4)
        self.at('Yet rock space is tight')
        self.play(p.life[0].animate.stretch(.86,0),run_time=.7)
        self.play(p.life[0].animate.stretch(1/.86,0),run_time=.5)
        self.at('Predict what happened')
        self.play(FadeIn(card('Predict: more species or fewer?',CX,-2.75,w=8.9,h=.95,size=36)),run_time=.5)
        self.finish()


class S04Predict(Scene):
    def construct(self):
        self.add(predict_frame(moving=True))
        # Top-right ring advances in five one-second steps; tide continues moving.
        center=np.array([6.05,3.05,0])
        self.add(Circle(radius=.38,color=WHITE,stroke_opacity=.3).move_to(center))
        remaining=label('5',6.05,3.05,28,GOLD)
        ring=Arc(radius=.38,start_angle=PI/2,angle=TAU-.001,color=GOLD).move_arc_center_to(center)
        self.add(ring,remaining)
        for n in range(5,0,-1):
            nextarc=Arc(radius=.38,start_angle=PI/2,angle=TAU*(n-1)/5+.001,color=GOLD).move_arc_center_to(center)
            self.play(Transform(ring,nextarc),run_time=1,rate_func=linear)
            remaining.become(label(str(n-1),6.05,3.05,28,GOLD))


def takeover_patch(x,control=False):
    box=RoundedRectangle(width=3.7,height=2.35,corner_radius=.12,color=WHITE if control else TEAL,
        fill_color=ROCK,fill_opacity=1).move_to([x,1.05,0])
    icons=VGroup(*[(plant(2,.27) if i==14 else organism(i,TEAL,.27))
        .move_to([x-1.4+(i%5)*.69,1.5-(i//5)*.57,0]) for i in range(15)])
    return box,icons,star(x+1.3,1.94,.2)


class S05Reveal(SpokenScene):
    def construct(self):
        left,life,_=takeover_patch(-.4);right,control,hunter=takeover_patch(4.1,True)
        self.add(habitat(),heading('15 → 8 species',TEAL),left,right,life,control,hunter,
            label('removal patch',-.4,2.65),label('control: untouched',4.1,2.65))
        # Count chart is present throughout, with its own baseline and source.
        b=-2.72; span=1.7
        chart=VGroup(Line([-1.9,b,0],[5.6,b,0],color=WHITE),label('Species',-1.65,-1.0,28))
        for x,v,name in ((-.3,15,'before: 15'),(3.6,8,'after: 8')):
            h=span*v/15
            chart.add(Rectangle(width=1.15,height=h,color=TEAL,fill_opacity=.65).move_to([x,b+h/2,0]),label(name,x,b-.32,28,TEAL))
        chart.add(Arrow([1.1,-1.12,0],[2.6,-1.8,0],color=RED,buff=0),label('15 → 8',2.55,-1.05,30,RED),
                  label('reported counts · Paine, 1966',CX,-3.5,26))
        self.add(chart)
        self.at('Acorn barnacles')
        # 11/15 equally spaced positions = 73% schematic occupancy, with natives retained.
        barn=VGroup(*[organism(0,ORANGE,.27).move_to(life[i]) for i in range(11)])
        remaining=VGroup(*[life[i] for i in range(11,15)])
        self.play(*[ReplacementTransform(life[i],barn[i]) for i in range(11)],run_time=.65)
        tag=label('September: 60–80%',-.4,-.42,28,ORANGE)
        self.play(FadeIn(tag),run_time=.3)
        self.at('By the next June')
        mat=VGroup(*[organism(1,ORANGE,.39).move_to(barn[i]) for i in range(11)])
        self.play(ReplacementTransform(barn,mat),ReplacementTransform(tag,label('next June: mussels',-.4,-.42,28,ORANGE)),run_time=.7)
        self.at('Algae')
        self.play(remaining[-1].animate.scale(.25),run_time=.45)
        self.at('chitons')
        self.play(FadeOut(remaining[2]),run_time=.3)
        self.at('limpets')
        self.play(FadeOut(remaining[1]),FadeOut(remaining[0]),run_time=.4)
        self.finish()


class S06Mechanism(SpokenScene):
    def construct(self):
        p=Patches()
        mat=VGroup(*[organism(1,ORANGE,.43).move_to([-.4-1.4+(i%4)*.66,.65-(i//4)*.7,0]) for i in range(12)])
        # Last 0.5 units reserved for open rock; no icon crosses the boundary.
        gap=RoundedRectangle(width=.48,height=2.35,corner_radius=.06,color=WHITE,fill_color=BG,fill_opacity=1).move_to([1.08,.05,0])
        self.add(habitat(),p.bases,p.names,mat,gap,p.life[1],p.stars[1],heading('Limiting resource: open rock'))
        self.add(label('open rock',1.05,-2.45,28),Line([1.08,-1.18,0],[1.08,-2.15,0],color=WHITE))
        self.at('Unchecked')
        self.play(Indicate(mat,color=ORANGE,scale_factor=1.03),gap.animate.stretch(.7,0,about_edge=RIGHT),run_time=.65)
        self.at('mussels were the dominant competitor')
        self.play(FadeIn(label('dominant competitor:\nmussels',-.55,-3.15,28,ORANGE)),run_time=.4)
        self.at('By eating mussels')
        prey=VGroup(*[organism(1,ORANGE,.39).move_to(p.life[1][i]) for i in (1,6,11)])
        self.play(*[p.life[1][i].animate.set_opacity(0) for i in (1,6,11)],FadeIn(prey),p.stars[1].animate.move_to([3.4,.93,0]),run_time=.4)
        self.play(FadeOut(prey,shift=UP*.3),run_time=.6)
        gaps=VGroup(*[RoundedRectangle(width=.44,height=.46,corner_radius=.05,color=WHITE,fill_color=BG,fill_opacity=.6)
            .move_to(p.life[1][i]) for i in (1,6,11)])
        self.add(gaps)
        self.at('kept room open')
        self.play(FadeIn(label('room for weaker\nneighbours',4.1,-2.75,28,TEAL)),Indicate(gaps,color=WHITE),run_time=.6)
        self.finish()


class S07Keystone(SpokenScene):
    def construct(self):
        self.add(habitat())
        stones=VGroup(); cap=None
        # Tall fitted arch spans y=-1.55..2.45, with a visible gold top stone.
        for j in range(9):
            a,b=j*PI/9+.012,(j+1)*PI/9-.012
            pts=[[CX+r*np.cos(t),-.85+r*np.sin(t),0] for r,t in ((3.0,a),(3.0,b),(1.95,b),(1.95,a))]
            s=Polygon(*pts,color=GOLD if j==4 else WHITE,fill_color=GOLD if j==4 else ROCK,fill_opacity=1,stroke_width=2)
            if j==4:cap=s
            else:stones.add(s)
        pillars=VGroup(*[Rectangle(width=1.05,height=1.2,color=WHITE,fill_color=ROCK,fill_opacity=1).move_to([CX+side*2.48,-1.3,0]) for side in (-1,1)])
        self.add(stones,pillars,cap,label('schematic',CX,-2.15,26))
        self.at('a keystone species',lead=0)
        # The lifted stone stays visible, high above the falling arch.
        self.play(cap.animate.shift(UP*.65),run_time=.6)
        self.play(*[s.animate.rotate((-.45 if i%2 else .4)).move_to([CX+(i-3.5)*.74,-1.25+.22*(i%2),0]) for i,s in enumerate(stones)],
            pillars.animate.stretch(.55,1,about_edge=DOWN),run_time=.7)
        self.at('one whose effect on the community')
        self.play(FadeIn(label('keystone species',CX,1.35,34,GOLD)),FadeIn(label('effect far outweighs numbers',CX,.58,28,GOLD)),run_time=.45)
        self.at('Abundance alone')
        self.play(FadeIn(card('abundant ≠ keystone',CX,-2.75,w=8.2,h=.8,size=34)),run_time=.45)
        self.at('Muscles were taking over')
        self.play(FadeIn(organism(1,ORANGE,.45).move_to([-1.65,-2.75,0])),FadeIn(star(5.3,-2.75,.22)),run_time=.4)
        self.add(label('term attributed to Paine, 1969',CX,-3.5,26))
        self.finish()


class S08Context(SpokenScene):
    def construct(self):
        self.add(habitat(),heading('One experiment → local hypothesis'))
        self.add(card('1 removal + 1 control',CX,2.45,w=7.8,h=.65,size=28))
        for x,c in ((-1.55,TEAL),(5.25,WHITE)):
            self.add(RoundedRectangle(width=.65,height=.42,corner_radius=.04,color=c,fill_color=ROCK,fill_opacity=1).move_to([x,2.45,0]),
                *[Dot([x-.2+j*.2,2.4,0],radius=.035,color=TEAL) for j in range(3)])
        self.add(star(5.4,2.54,.07))
        # Mussel-bed cross-section fills the stage during the caveat, from t=0.
        bed=VGroup(RoundedRectangle(width=8.0,height=2.5,corner_radius=.12,color=ORANGE,fill_color=ROCK,fill_opacity=1).move_to([CX,.45,0]))
        for j in range(9):bed.add(organism(1,ORANGE,.95).move_to([-1.6+j*.86,.95,0]))
        tiny=VGroup(*[organism(i,TEAL,.26).move_to([-1.6+i*.85,-.2,0]) for i in range(9)])
        bed.add(tiny,label('species sheltered inside mussel beds',CX,-1.25,28))
        self.add(bed,label('schematic',CX,-2.0,26))
        self.at('The count also skipped')
        self.play(Indicate(tiny,color=TEAL,scale_factor=1.12),run_time=.5)
        self.at('Later studies that manipulated predators')
        segments=VGroup(); cursor=-2.3; width=8.3
        for n,c,txt in ((10,GOLD,'10 supported\nkeystone\npredation'),(7,TEAL,'7 context\ndependent'),(8,WHITE,'8 no effect')):
            w=width*n/25
            segments.add(VGroup(Rectangle(width=w-.035,height=3.05,color=c,fill_color=c,fill_opacity=.10).move_to([cursor+w/2,.1,0]),
                label(txt,cursor+w/2,.1,28,c)))
            cursor+=w
        old=list(self.mobjects)[1:]
        # Replace in one short crossfade: all counts/caveats readable before their spoken list.
        self.play(*[FadeOut(m) for m in old],FadeIn(segments),FadeIn(heading('25 predator-manipulation studies')),
            FadeIn(label('reported tally · Gillis et al., 2025',CX,2.42,26)),
            FadeIn(label('a tally of studies is not a rate',CX,-2.05,28)),
            FadeIn(label('keystone status depends on place',CX,-2.85,28,GOLD)),run_time=.45)
        for cue,seg in zip(('Some supported','some depended','and some found'),segments):
            self.at(cue);self.play(Indicate(seg[0],color=seg[0].get_color(),scale_factor=1.02),run_time=.3)
        self.finish();self.wait(.7)


class S09OtherAnchors(SpokenScene):
    def construct(self):
        shore=habitat();self.add(shore,heading('What holds a community together?'))
        tiles=VGroup(card('producers\nenergy & habitat',-.35,1.85,w=4.25,h=1.2,size=28,color=GREEN),
            card('abiotic\nlight & water',-.35,-.05,w=4.25,h=1.2,size=28,color=BLUE),
            card('biotic\nliving interactions',-.35,-1.95,w=4.25,h=1.2,size=28,color=TEAL))
        for tile in tiles:
            tile[1].align_to(tile[0],LEFT).shift(RIGHT*.32)
        pos=[(4.6,1.1),(3.65,.2),(5.5,.1),(4.2,-1.0),(5.4,-1.0)]
        edges=VGroup(*[Line([*pos[i],0],[*pos[j],0],color=TEAL,stroke_width=2) for i,j in ((0,1),(0,2),(1,2),(1,3),(2,4),(3,4),(0,4))])
        nodes=VGroup(*[Dot([x,y,0],radius=.12,color=TEAL) for x,y in pos])
        links=VGroup(*[Arrow([1.85,y,0],[3.45,target,0],buff=.08,color=c,stroke_width=2) for y,target,c in ((1.85,1.05,GREEN),(-.05,.2,BLUE),(-1.95,-.95,TEAL))])
        self.add(tiles,edges,nodes,links,label('community web',4.65,-1.8,28,TEAL),label('schematic',CX,-3.2,26))
        self.at('Producers such as')
        shore.clear_updaters(recursive=True)
        self.play(ReplacementTransform(shore,habitat(kelp=True)),Indicate(tiles[0][0],color=GREEN),run_time=.6)
        self.at('Essential light');self.play(Indicate(tiles[1][0],color=BLUE),run_time=.5)
        self.at('living interactions');self.play(Indicate(tiles[2][0],color=TEAL),run_time=.5)
        self.finish()


class S10DiversityConfounder(SpokenScene):
    def construct(self):
        shore=habitat(kelp=True)
        richness=card('more species',-.4,1.55,w=3.5,h=1.1,color=TEAL)
        growth=card('more growth',4.2,1.55,w=3.5,h=1.1,color=GREEN)
        association=DashedLine([1.4,1.55,0],[2.4,1.55,0],color=TEAL)
        self.add(shore,heading('Species richness and growth'),richness,growth,association,
            label('association in wild surveys',CX,2.5,28,TEAL))
        self.at('Now step inland');shore.clear_updaters(recursive=True)
        self.play(ReplacementTransform(shore,habitat(grass=True)),run_time=.7)
        self.at('Richer wild fields')
        soil=card('fertile soil',CX,-1.15,w=3.8,h=1.1,color=TEXT)
        arrows=VGroup(Arrow([.8,-.55,0],[-.4,.94,0],color=BLUE,buff=.08),Arrow([2.9,-.55,0],[4.2,.94,0],color=BLUE,buff=.08))
        self.play(FadeIn(soil),Create(arrows),run_time=.55)
        self.at('yet fertile soil')
        self.play(FadeIn(label('Confounder: a shared cause',CX,-2.45,30,BLUE)),run_time=.4)
        self.at('Wild surveys alone')
        self.play(FadeIn(label('wild surveys cannot separate them',CX,-3.2,28)),run_time=.4)
        self.finish()


def portfolio_model():
    rng=np.random.default_rng(1994)
    epsilon=rng.normal(0,25,(16,10))
    # 16-species plots reached 2.7 times the biomass of one-species plots (Tilman et al., Science 2001)
    return 100+epsilon[0],270+epsilon.mean(axis=0)


class S11CedarCreek(SpokenScene):
    def construct(self):
        self.add(habitat(grass=True),heading('Cedar Creek · 1994'))
        pool=VGroup(*[plant(i,.29).move_to([-1.9+(i%18)*.44,2.35,0]) for i in range(18)])
        pool_label=label('18 species · random draws',CX,2.78,28,GREEN)
        self.add(pool,pool_label)
        plots=VGroup()
        for i,n in enumerate((1,2,4,8,16)):
            x=-1.7+i*1.78
            box=Square(side_length=1.35,color=WHITE,fill_color=SOIL,fill_opacity=.5).move_to([x,1.12,0])
            # Same 16 evenly spaced planting positions and total size for each richness.
            tufts=VGroup(*[plant(j%n,.22).move_to([x-.45+(j%4)*.3,1.56-(j//4)*.3,0]) for j in range(16)])
            plots.add(VGroup(box,tufts,label(str(n),x,.13,28,TEAL),Arrow([x,2.05,0],[x,1.85,0],color=GREEN,buff=0,max_tip_length_to_length_ratio=.5)))
        self.add(plots,label('species per plot',CX,-.36,28,TEAL),label('168 plots · 9 m × 9 m · equal seed mass',CX,-.92,28))
        # Lower stage carries model traces throughout; the decade cue reveals its equation.
        bottom,top=-2.75,-1.55
        axes=VGroup(Line([-1.7,bottom,0],[5.55,bottom,0],color=WHITE),Line([-1.7,bottom,0],[-1.7,top,0],color=WHITE),
            label('1',-1.7,-3.0,26),label('10',5.55,-3.0,26),label('model year',CX,-3.0,26),
            label('model biomass',-2.75,-2.1,26).rotate(PI/2))
        for v in (0,100,200,300):
            y=bottom+v/310*(top-bottom)
            axes.add(label(str(v),-2.12,y,26))
        self.add(axes,label('computed model · illustrative, not field observations',CX,-3.57,26))
        single,many=portfolio_model()
        traces=VGroup()
        for vals,c in ((single,RED),(many,TEAL)):
            pts=[[-1.7+j*7.25/9,bottom+v/310*(top-bottom),0] for j,v in enumerate(vals)]
            traces.add(VMobject(color=c,stroke_width=3).set_points_as_corners(pts))
        leaders=VGroup(Line([.55,-2.0,0],[-1.7+2*7.25/9,bottom+single[2]/310*(top-bottom),0],color=RED,stroke_width=1.5),
            Line([3.45,-1.6,0],[-1.7+6*7.25/9,bottom+many[6]/310*(top-bottom),0],color=TEAL,stroke_width=1.5))
        self.add(traces,leaders,label('1 species',1.35,-2.05,28,RED),label('16 species',3.45,-1.36,28,TEAL))
        self.at('using equal seed mass');self.play(Indicate(plots,color=GREEN,scale_factor=1.01),run_time=.45)
        self.at('Over a decade')
        self.play(Indicate(traces,color=TEAL,scale_factor=1.0),run_time=.65)
        self.play(ReplacementTransform(pool,label('1 species: 100 + ε;   16 species: 270 + mean(ε)',CX,2.35,28)),
            ReplacementTransform(pool_label,label('illustrative model · independent species · ε ~ N(0, 25²)',CX,2.78,26)),run_time=.3)
        self.finish();self.wait(.7)


class S12Extremes(SpokenScene):
    def construct(self):
        field=habitat(grass=True);self.add(field,heading('Biomass through drought'))
        sparse=plant(0,2.6).shift([-.65,-1.2,0])
        diverse=VGroup(*[plant(j,2.2+.1*(j%3)).shift([3.1+j*.45,-1.2,0]) for j in range(4)])
        self.add(sparse,diverse,label('few species',-.3,-1.85,30),label('many species',3.8,-1.85,30),label('schematic',CX,-3.25,26))
        self.at('In a Minnesota study')
        pulse=Rectangle(width=.35,height=3.1,stroke_width=0,fill_color=RED,fill_opacity=.22).move_to([-6.35,.6,0])
        right_pulse=Rectangle(width=.35,height=3.2,stroke_width=0,fill_color=RED,fill_opacity=.12).move_to([-2.25,.6,0])
        self.add(pulse,right_pulse)
        self.play(right_pulse.animate.stretch_to_fit_width(8.1).move_to([CX,.6,0]),pulse.animate.stretch_to_fit_width(3.0).move_to([-4.85,.6,0]),
            sparse.animate.rotate(-.65,about_point=sparse.get_bottom()).set_color(RED),
            *[field[i].animate.set_color(RED if i%3==0 else GREEN) for i in range(2,10)],run_time=.8)
        self.at('richer plots held more biomass')
        self.play(FadeIn(label('richer plots retain more',CX,-2.6,30,GREEN)),run_time=.4)
        self.at('A synthesis of dozens')
        axes,bars,nums,names=bar_pair();plot_title=heading('Productivity during extremes')
        old=[m for m in self.mobjects if m is not field]
        self.play(*[FadeOut(m) for m in old],FadeIn(axes),FadeIn(names),FadeIn(plot_title),run_time=.3)
        self.play(GrowFromEdge(bars[0],DOWN),GrowFromEdge(bars[1],DOWN),FadeIn(nums),run_time=.7)
        self.add(label('reported approximate shifts',CX,-3.05,26),label('Isbell et al., 2015 · 46 experiments',CX,-3.55,26))
        self.at('also found greater resistance')
        self.play(ReplacementTransform(plot_title,heading('Resistance: holding steady',TEAL)),run_time=.4)
        self.at('During wet or dry extremes');self.play(Indicate(nums,color=TEAL,scale_factor=1.04),run_time=.6)
        self.finish()


def recovery_panels():
    # Independent, full-height panels. Equal recovery outlines encode no measured value.
    g=VGroup(label('Resistance during shock',-.45,2.75,28,TEAL),label('1 year later: recovery',4.2,2.75,28))
    g.add(Line([2.1,2.25,0],[2.1,-2.7,0],color=WHITE,stroke_opacity=.4))
    b,t=-1.9,1.75
    g.add(Line([-1.15,b,0],[1.6,b,0],color=WHITE),Line([-1.15,b,0],[-1.15,t,0],color=WHITE),
        label('Productivity shift (%)',-2.34,-.1,26).rotate(PI/2))
    for v in (0,20,40,60):
        y=b+(t-b)*v/60
        g.add(label(str(v)+'%',-1.65,y,26))
    for x,v,c,name in ((-.45,50,RED,'1–2'),(1.03,25,TEAL,'16–32')):
        h=(t-b)*v/60
        g.add(Rectangle(width=.66,height=h,color=c,fill_opacity=.7).move_to([x,b+h/2,0]),
            label('~'+str(v)+'%',x,b+h+.3,28,c),label(name,x,-2.3,28))
    g.add(label('species',.2,-2.83,26))
    for x,name in ((3.15,'1–2'),(5.25,'16–32')):
        g.add(DashedVMobject(RoundedRectangle(width=1.45,height=2.15,corner_radius=.1,color=WHITE),num_dashes=28).move_to([x,.2,0]),
            label(name,x,-1.32,28))
    g.add(label('species',4.2,-1.85,26),label('no detectable\nrichness effect',4.2,-2.65,28),label('reported · Isbell et al., 2015',CX,-3.5,26))
    return g


def farm_strips():
    g=VGroup(heading('Few parts to buffer a shock'))
    rows=[]
    for row,y in enumerate((1.35,-1.1)):
        g.add(Rectangle(width=8.1,height=.35,color=BLUE,fill_color=SOIL,fill_opacity=1).move_to([CX,y-.8,0]))
        clump=VGroup(*[plant(0 if row==0 else j,.95).shift([-1.6+j*1.35,y-.62,0]) for j in range(6)])
        rows.append(clump);g.add(clump)
        g.add(label('monoculture (1 crop)' if row==0 else 'mixed crops (6 species)',CX,y+.72,30))
    g.add(label('schematic',CX,-3.35,26))
    return g,rows


class S13RecoveryAndFarms(SpokenScene):
    def construct(self):
        field=habitat(grass=True);panels=recovery_panels()
        self.add(field,panels)
        self.at('recovery did not detectably depend')
        self.play(Indicate(panels[-2],color=WHITE,scale_factor=1.03),run_time=.5)
        self.at('Farms follow this rule')
        farm,rows=farm_strips()
        self.play(FadeOut(panels),FadeIn(farm),run_time=.25)
        self.at('A single crop monoculture')
        wave=Rectangle(width=.4,height=1.7,color=RED,fill_color=RED,fill_opacity=.25,stroke_width=0).move_to([-2.1,1.3,0])
        spores=VGroup(*[Dot([-2.1+.1*(i%3),.7+i*.13,0],radius=.045,color=RED) for i in range(9)])
        self.add(wave,spores)
        self.play(wave.animate.stretch_to_fit_width(8.0).move_to([CX,1.3,0]),spores.animate.shift(RIGHT*7.8),
            *[p.animate.rotate(-.55,about_point=p.get_bottom()).stretch(.65,1,about_edge=DOWN).set_color(RED) for p in rows[0]],run_time=1.15)
        self.play(FadeOut(wave),FadeOut(spores),run_time=.3)
        self.finish()


class S14Idea(SpokenScene):
    def construct(self):
        # Rebuild habitats with full-size labels rather than scaling their text.
        shore=habitat(moving=False)
        drawing=VGroup(*list(shore)[:-2]).scale(.43).move_to([-4.85,1.2,0])
        soil=Rectangle(width=2.9,height=.75,color=BLUE,fill_color=SOIL,fill_opacity=1).move_to([-4.85,-2.1,0])
        plants=VGroup(*[plant(j,.8).shift([-6+j*.45,-1.75,0]) for j in range(6)])
        self.add(drawing,soil,plants,label('Washington shore',-4.85,3.25,27),label('Minnesota prairie',-4.85,-.55,27),label('schematic',-4.85,-3.2,26))
        counts=VGroup(label('15 → 8',-.5,1.2,54,TEAL),label('species on rock',-.5,.35,28),
            label('reported · Paine, 1966',-.5,-.5,26))
        mini=VGroup(label('Productivity shift\nin extremes',4.0,2.45,28),Line([2.5,-.7,0],[5.9,-.7,0],color=WHITE))
        for x,v,c,name in ((3.1,50,RED,'1–2'),(5.1,25,TEAL,'16–32')):
            h=2.1*v/50
            mini.add(Rectangle(width=.85,height=h,color=c,fill_opacity=.7).move_to([x,-.7+h/2,0]),label('~'+str(v)+'%',x,-.7+h+.3,28,c),label(name,x,-1.12,28))
        mini.add(label('species',4.1,-1.65,26),label('reported · Isbell et al., 2015',3.5,-2.2,26))
        self.add(heading('Community structure can shift'),counts,mini,card('many species share the work',CX,-3.1,w=8.7,size=34))
        self.at('Pull out a keystone species');self.play(Indicate(drawing,color=GOLD,scale_factor=1.03),run_time=.6)
        self.at('or strip away diversity');self.play(plants.animate.set_opacity(.5),run_time=.6)
        self.finish()


class S15End(EndCard):
    LINE='Losing diversity or a keystone can make a community more vulnerable.'
    def construct(self):
        mascot=hex_mascot(1.4)
        line=label('Losing diversity or a keystone\ncan make a community more vulnerable.',0,-.4,36)
        mascot.move_to([0,1.55,0])
        self.add(line,label(SITE_HOST,0,-2.1,28,TEAL))
        self.play(FadeIn(mascot),run_time=.5)
        self.play(Rotate(mascot.arm,angle=-.5,about_point=mascot.arm.get_start()),rate_func=there_and_back,run_time=.7)
        self.finish()
