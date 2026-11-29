"""Chapter 1 — task verbs, in one carried schematic cell and answer workspace.

House label/stamp helpers follow ap-chi-square/scenes.py. No quantitative
curves occur in this chapter; all biological geometry is labelled schematic.
The authoritative shared colour map is already recorded in CHAPTERS.md.
"""
from bp_style import *

ORANGE = "#F29E4C"
PURPLE = "#B58AE8"
WHITE = "#FFFFFF"
LESSON = "Writing a Free Response: Claim, Evidence, Reasoning, Prediction"
CX, RX = -3.9, 2.65
VERBS = ("IDENTIFY", "DESCRIBE", "EXPLAIN", "JUSTIFY")
COLORS = (TEAL, BLUE, ORANGE, GREEN)
YS = (1.95, .53, -.89, -2.31)
ANSWER_YS = (1.55, .30, -.95, -2.20)


def label(s, x, y, size=28, color=TEXT, mono=False):
    return (M(s, size, color) if mono else T(s, size, color)).move_to([x, y, 0])


def stamp(s, x, y, color=TEXT, size=28, width=None, height=None):
    t = label(s, x, y, size, color)
    r = RoundedRectangle(width=width or t.width+.45, height=height or t.height+.34,
                         corner_radius=.12, stroke_color=color, stroke_width=2,
                         fill_color=BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


def panel():
    # A quiet frame carries the answer area through every spoken scene.
    return RoundedRectangle(width=7.35, height=6.95, corner_radius=.18,
                            stroke_color=TEXT, stroke_opacity=.16, stroke_width=1.3,
                            fill_color=WHITE, fill_opacity=.015).move_to([RX, 0, 0])


class Cell:
    """Plain shapes only. Fixed geometry is rebuilt at all scene boundaries."""
    def __init__(self, state="blocked", drift=True, tag="made-up scenario"):
        self.tag = label(tag, CX, 3.13, 26)
        self.schematic = label("schematic", CX, -3.42, 26)
        self.membrane = VGroup()
        for yy in (1.03, .83):
            for a,b in ((-6.35,-4.47),(-3.33,-1.22)):
                self.membrane.add(CubicBezier([a,yy-.08,0], [a+.4,yy+.10,0],
                                              [b-.4,yy+.10,0], [b,yy-.08,0],
                                              color=WHITE, stroke_width=3))
        self.cup = VMobject(color=WHITE, stroke_width=5)
        self.cup.set_points_as_corners([[-4.4,1.65,0],[-4.3,1.18,0],[-3.5,1.18,0],[-3.4,1.65,0]])
        self.stem = VGroup(Line([-4.15,1.18,0],[-4.15,.57,0],color=WHITE,stroke_width=5),
                           Line([-3.65,1.18,0],[-3.65,.57,0],color=WHITE,stroke_width=5))
        self.receptor = VGroup(self.cup,self.stem)
        self.receptor_name = label("receptor", -2.00, .30, 28)
        self.receptor_leader = Line([-3.65,.57,0],[-2.83,.34,0],
                                    color=TEXT,stroke_width=2)
        self.g = stamp("G protein", CX, -.25, WHITE, 26, width=2.4, height=.65)
        self.enzyme = stamp("enzyme", CX, -1.45, WHITE, 26, width=2.4, height=.65)
        self.arrows = VGroup(Arrow([CX,.55,0],[CX,.12,0],buff=0,color=WHITE,stroke_width=3),
                             Arrow([CX,-.66,0],[CX,-1.03,0],buff=0,color=WHITE,stroke_width=3),
                             Arrow([CX,-1.86,0],[CX,-2.14,0],buff=0,color=WHITE,stroke_width=3))
        self.dots = VGroup(*[Dot([CX-.65+i*.32,-2.35,0],radius=.075,color=WHITE) for i in range(5)])
        self.camp_name = label("cAMP", -2.14, -2.35, 28)
        self.secretion = label("secretion", CX, -2.98, 27)
        self.relay = VGroup(self.g,self.enzyme,self.arrows,self.dots)
        self.drug = RoundedRectangle(width=.48,height=.42,corner_radius=.08,
                                     color=PURPLE,fill_color=PURPLE,fill_opacity=1).move_to([CX,1.48,0])
        self.bound = Circle(radius=.19,color=WHITE,fill_color=WHITE,fill_opacity=1).move_to([CX,1.51,0])
        self.floaters = VGroup(*[Circle(radius=.16,color=WHITE,fill_opacity=1).move_to([x,y,0])
                                for x,y in ((-5.5,2.28),(-2.3,2.35))])
        if drift:
            for i,m in enumerate(self.floaters):
                m.origin=m.get_center().copy();m.clock=i*1.6
                def sway(q,dt):
                    q.clock+=dt
                    q.move_to(q.origin+np.array([.12*np.sin(q.clock*.65),.09*np.sin(q.clock*.47),0]))
                m.add_updater(sway)
        self.x = Cross(Square(.34),stroke_color=PURPLE,stroke_width=6).move_to([-5.48,-.25,0])
        self.x.layout_ok="covered"  # The broken G protein is deliberately crossed out.
        arrow_x = self.secretion.get_right()[0] + .24
        self.down = Arrow([arrow_x,-2.72,0],[arrow_x,-3.24,0],
                          buff=0,color=PURPLE,stroke_width=5)
        self.all=VGroup(self.tag,self.schematic,self.membrane,self.receptor,self.receptor_name,self.receptor_leader,
                        self.relay,self.camp_name,self.secretion,self.floaters)
        if state=="blocked":
            self.relay.set_opacity(.26)
            self.g[1].set_opacity(.75);self.enzyme[1].set_opacity(.75)
            self.all.add(self.drug)
        elif state=="broken":
            self.cup.stretch(1.14,0)
            self.g.set_opacity(.26);self.g[1].set_opacity(.75)
            self.enzyme.set_opacity(.26);self.enzyme[1].set_opacity(.75);self.dots[1:].set_opacity(.12)
            self.arrows.set_opacity(.26)
            self.all.add(self.bound,self.x,self.down)
        elif state=="hover":
            self.relay.set_opacity(.26)
            self.g[1].set_opacity(.85);self.enzyme[1].set_opacity(.85)
            self.drug.move_to([CX,2.45,0])
            if drift:
                self.drug.add_updater(lambda m,dt: m.move_to(
                    [CX+.08*np.sin(self.floaters[0].clock*.65),
                     2.45+.06*np.sin(self.floaters[0].clock*.47),0]))
            self.all.add(self.drug)
        elif state=="normal":
            self.all.add(self.bound)
        else:
            self.relay.set_opacity(.26)
            self.g[1].set_opacity(.85);self.enzyme[1].set_opacity(.85)


def world(scene,state="blocked",drift=True,tag="made-up scenario"):
    c=Cell(state,drift,tag)
    scene.add(panel(),c.all)
    return c


def verb_cards(details=0):
    phrases=("the blocking drug","receptor spans membrane","blocks binding → no relay","data + biological link")
    out=VGroup()
    for i,(v,col,y) in enumerate(zip(VERBS,COLORS,YS)):
        box=RoundedRectangle(width=6.7,height=1.28,corner_radius=.12,
                             color=col,stroke_width=2,fill_color=col,fill_opacity=.055).move_to([RX,y,0])
        title=label(v,RX,y if not (details>i) else y+.28,30,col)
        card=VGroup(box,title)
        if details>i:
            card.add(label(phrases[i],RX,y-.13,26))
        out.add(card)
    return out


def underline(t):
    return Line(t.get_left()+DOWN*(t.height/2+.11), t.get_right()+DOWN*(t.height/2+.11),
                color=GOLD,stroke_width=3)


def rule_top():
    return VGroup(*[Rectangle(width=1.5,height=.12,color=c,fill_opacity=1)
                    for c in COLORS]).arrange(RIGHT,buff=.12).move_to([RX,2.95,0])


def prompt():
    return label("Explain how the drug\nlowers the response.",RX,2.78,30,ORANGE)


def answer_cards():
    texts=("The blocking drug.","Drug outside;\nmembrane receptor.",
           "No binding → no shape change\n→ no relay.","Lowers response via\ndisrupted signalling.")
    out=VGroup()
    for letter,txt,y in zip("ABCD",texts,ANSWER_YS):
        box=RoundedRectangle(width=6.72,height=1.22 if letter=="C" else 1.12,corner_radius=.1,color=TEXT,
                             stroke_width=1.5,fill_color=BG,fill_opacity=1).move_to([RX,y,0])
        out.add(VGroup(box,label(letter,-.15,y,28),label(txt,2.95,y,26)))
    return out


def question():
    return label("Predict: Which card explains?",RX,-3.05,29,PURPLE)


def predict_frame(scene,drift=True):
    c=world(scene,drift=drift)
    p,a,q=prompt(),answer_cards(),question()
    scene.add(p,a,q)
    return c,p,a,q


class S00Title(TitleCard):
    TITLE="What the verb is asking"
    LESSON=LESSON

    def construct(self):
        world(self,"open")
        # House card, with the required carried cell already on screen.
        brand=label(SITE_NAME,RX,2.1,26,TEAL)
        lesson=label("Writing a Free Response:\nClaim, Evidence, Reasoning, Prediction",RX,1.15,26)
        title=T("What the verb\nis asking",size=47,font=TITLE_FONT).move_to([RX,-.35,0])
        rule=Line([1.5,-1.65,0],[3.8,-1.65,0],color=GOLD,stroke_width=4)
        self.add(brand,lesson)
        self.play(FadeIn(title,shift=UP*.08),Create(rule),run_time=.55)
        self.wait(max(.01,self.narration_s-self.elapsed()))


class S01Question(SpokenScene):
    def construct(self):
        world(self,"hover")
        cards=VGroup()
        for x in (.8,4.5):
            box=RoundedRectangle(width=3.25,height=2.55,corner_radius=.14,color=TEXT).move_to([x,1.15,0])
            arrow=Arrow([x,1.8,0],[x,.7,0],buff=0,color=PURPLE,stroke_width=8)
            cards.add(VGroup(box,arrow))
        self.at("Two students")
        self.play(FadeIn(cards,shift=UP*.12),run_time=.55)
        self.at("Both predict")
        self.play(*[Indicate(a[1],scale_factor=1.05,color=PURPLE) for a in cards],run_time=.6)
        self.at("One earns four")
        self.play(FadeIn(stamp("4 / 4",.8,-.75,GREEN,36)),run_time=.35)
        self.at("and one earns two")
        self.play(FadeIn(stamp("2 / 4",4.5,-.75,RED,36)),run_time=.35)
        self.at("Same idea")
        self.play(FadeIn(label("Same idea,\ndifferent points. Why?",RX,-2.25,40)),run_time=.5)
        self.finish()


class S02Scenario(SpokenScene):
    def construct(self):
        c=world(self,"open")
        c.floaters[0].origin=np.array([-6.0,2.55,0])
        c.floaters[0].move_to(c.floaters[0].origin)
        self.add(label("Same idea, different points. Why?",RX,2.85,28))
        callout=stamp("cell-surface receptor",RX,1.45,WHITE,32,width=6.1,height=1.0)
        self.add(callout)
        # A carried sequence occupies the panel from the opening frame.
        chain=VGroup(*[stamp(t,RX,y,WHITE,30,width=5.7,height=.85)
                       for t,y in (("ligand binds",.10),("shape changes",-1.05),
                                   ("relay inside",-2.20))])
        self.add(chain.set_opacity(.35))
        self.at("Picture a cell surface receptor")
        self.play(Indicate(c.receptor,color=WHITE,scale_factor=1.04),run_time=.5)
        self.at("Normally")
        c.bound.move_to([CX,2.35,0]);self.add(c.bound)
        ligand=label("ligand",-5.35,1.88,28)
        ligand_line=Line(ligand.get_right()+RIGHT*.13,[CX-.23,1.55,0],
                         color=TEXT,stroke_width=2)
        self.play(c.bound.animate.move_to([CX,1.51,0]),
                  chain[0].animate.set_opacity(1),FadeIn(ligand),FadeIn(ligand_line),run_time=.75)
        self.at("changes its shape")
        self.play(c.cup.animate.stretch(1.14,0),chain[1].animate.set_opacity(1),run_time=.45)
        self.at("starts a relay inside")
        self.play(c.relay.animate.set_opacity(1),chain[2].animate.set_opacity(1),run_time=.45)
        self.at("Now a drug")
        self.play(FadeOut(ligand),FadeOut(ligand_line),
                  c.bound.animate.shift(UP*.9).set_opacity(0),run_time=.25)
        c.drug.move_to([CX,2.45,0]);self.add(c.drug)
        blocked=VGroup(*[stamp(t,RX,y,col,30,width=5.7,height=.85)
                         for t,y,col in (("binding blocked",.10,PURPLE),
                                        ("no shape change",-1.05,WHITE),
                                        ("relay stops",-2.20,RED))])
        # Drug landing and relay shutdown are one event. Crossfade text cleanly.
        self.play(c.drug.animate.move_to([CX,1.48,0]),
                  c.cup.animate.stretch(1/1.14,0),c.relay.animate.set_opacity(.26),
                  FadeOut(chain),FadeIn(blocked),run_time=.65)
        c.g[1].set_opacity(.85);c.enzyme[1].set_opacity(.85)
        drug=label("blocking drug",-5.26,1.98,26,PURPLE)
        drug_line=Line(drug.get_right()+RIGHT*.12,[CX,1.79,0],
                       color=PURPLE,stroke_width=2)
        self.play(FadeIn(drug),FadeIn(drug_line),run_time=.25)
        self.at("without activating it")
        self.play(Indicate(blocked[1],color=WHITE,scale_factor=1.02),run_time=.45)
        self.at("The signal stops")
        self.play(Circumscribe(blocked[2][0],color=RED,buff=.05),run_time=.45)
        self.finish()


class S03FourCards(SpokenScene):
    def construct(self):
        world(self)
        cards=verb_cards()
        self.at("On this same cell")
        for a in cards:
            self.play(FadeIn(a,shift=RIGHT*.12),run_time=.28)
        self.at("four different verbs")
        self.wait(.4)
        self.at("Like commands in a recipe")
        self.play(Circumscribe(cards,color=GOLD,buff=.10),run_time=.65)
        self.at("Doing one move")
        self.wait(.4)
        self.finish()


class S04IdentifyDescribe(SpokenScene):
    def construct(self):
        c=world(self);cards=verb_cards();self.add(cards)
        expanded=verb_cards(2)
        self.at("Identify")
        self.play(cards[0][1].animate.shift(UP*.28),FadeIn(expanded[0][2]),run_time=.5)
        self.at("only for a name")
        self.play(Create(underline(expanded[0][2])),Indicate(c.drug,color=PURPLE),run_time=.6)
        self.at("Describe")
        self.play(cards[1][1].animate.shift(UP*.28),FadeIn(expanded[1][2]),run_time=.5)
        self.at("traits steps or patterns")
        self.play(Create(underline(expanded[1][2])),run_time=.65)
        self.at("Both are useful moves")
        self.play(*[m[0].animate.set_stroke(opacity=.5) for m in cards[2:]],
                  *[m[1].animate.set_opacity(.6) for m in cards[2:]],run_time=.5)
        self.finish()


class S05ExplainJustify(SpokenScene):
    def construct(self):
        c=world(self);cards=verb_cards(2);self.add(cards)
        self.add(underline(cards[0][2]),underline(cards[1][2]))
        full=verb_cards(4)
        self.at("Explain")
        self.play(cards[2][1].animate.shift(UP*.28),FadeIn(full[2][2]),run_time=.4)
        # A visible approach and bounce, with no activation of the occupied cup.
        probe=Circle(radius=.19,color=WHITE,fill_opacity=1).move_to([CX,2.55,0])
        self.play(FadeIn(probe),run_time=.2)
        self.play(probe.animate.move_to([CX,1.91,0]),run_time=.7)
        self.at("linking a cause")
        self.play(probe.animate.move_to([CX-.65,2.55,0]),
                  Create(underline(full[2][2])),run_time=.75)
        self.at("Justify goes further")
        self.play(FadeOut(probe),cards[3][1].animate.shift(UP*.28),run_time=.4)
        e=stamp("evidence",1.18,YS[3]-.26,BLUE,26,height=.50,width=2.3)
        r=stamp("reasoning",4.13,YS[3]-.26,ORANGE,26,height=.50,width=2.5)
        # Both components arrive together and remain for the whole named pair.
        self.at("It pairs")
        self.play(FadeIn(e,shift=RIGHT*.25),FadeIn(r,shift=LEFT*.25),run_time=.5)
        self.at("specific evidence")
        self.play(Indicate(e,color=BLUE,scale_factor=1.03),run_time=.4)
        self.at("biological reasoning")
        self.play(Indicate(r,color=ORANGE,scale_factor=1.03),run_time=.4)
        self.at("connects it to the claim")
        self.play(FadeOut(e),FadeOut(r),FadeIn(full[3][2]),
                  Create(underline(full[3][2])),run_time=.6)
        self.at("Each verb")
        self.play(Circumscribe(full[3][2],color=GOLD,buff=.08),run_time=.45)
        self.finish()


class S06GuidingIdea(SpokenScene):
    def construct(self):
        world(self);cards=verb_cards(4);self.add(cards)
        self.at("Here is the one idea")
        self.play(ReplacementTransform(cards,rule_top()),run_time=.6)
        rule=stamp("One verb → one move",RX,1.35,GOLD,34,width=6.4,height=1.25)
        self.play(FadeIn(rule),run_time=.4)
        self.at("Each free response point")
        self.wait(.5)
        self.at("full sentences")
        self.play(FadeIn(stamp("full sentences (prose)",RX,-.35,GREEN,30,width=6.4,height=1.1)),run_time=.5)
        bullets=label("• name\n• steps\n• mechanism",RX,-1.85,27)
        self.at("outlines or bullets alone")
        self.play(FadeIn(bullets),run_time=.3)
        cross=Line(bullets.get_corner(DL)+LEFT*.12+DOWN*.06,bullets.get_corner(UR)+RIGHT*.12+UP*.06,color=RED,stroke_width=4)
        cross.layout_ok="covered"
        self.play(Create(cross),FadeIn(label("not scored alone",RX,-2.95,28,RED)),run_time=.45)
        self.finish()


class S07PredictSetup(SpokenScene):
    def construct(self):
        world(self);p,a,q=prompt(),answer_cards(),question()
        self.at("Test that rule")
        self.play(FadeIn(p),run_time=.5)
        self.at("Explain how the drug")
        self.wait(.5)
        # Cards settle before they are mentioned at 6.46 s.
        self.at("lowers the response")
        for card in a:
            self.play(FadeIn(card,shift=RIGHT*.1),run_time=.28)
        self.at("Four short cards")
        self.wait(.4)
        self.at("Read the move")
        self.wait(.5)
        self.at("Which card explains")
        self.play(FadeIn(q),run_time=.4)
        self.finish()


class S08PredictPause(Scene):
    def construct(self):
        self.camera.background_color=BG
        predict_frame(self,drift=True)
        ring=Circle(radius=.34,color=GOLD,stroke_width=5).rotate(PI/2).move_to([-6.0,-2.75,0])
        track=ring.copy().set_stroke(opacity=.18)
        self.add(track,ring)
        self.play(Uncreate(ring),rate_func=linear,run_time=5)


class S09Reveal(SpokenScene):
    def construct(self):
        c,p,a,q=predict_frame(self)
        self.at("Card C explains")
        # Put the tag and mechanism together INSIDE Card C.
        badge=label("EXPLAIN ✓",2.95,ANSWER_YS[2]+.39,26,GREEN)
        chain=label("No binding → no shape change\n→ no relay.",2.95,ANSWER_YS[2]-.17,26)
        self.play(a[2][0].animate.set_stroke(ORANGE,width=4),FadeOut(q),
                  FadeOut(a[2][2]),FadeIn(badge),FadeIn(chain),run_time=.4)
        self.at("It links cause to mechanism")
        self.play(chain.animate.set_color(GOLD),run_time=.45)
        self.at("Blocked binding")
        # A reading trace, not a signal: gold follows the inactive pathway.
        # Route beside the protein blocks to keep their labels unobscured.
        path=VMobject().set_points_as_corners([
            [CX,1.48,0],[CX,.55,0],[-5.30,.15,0],[-5.30,-1.85,0],[CX,-2.35,0]])
        self.play(ShowPassingFlash(path.copy().set_stroke(GOLD,6),time_width=.45),
                  Indicate(c.receptor,color=GOLD,scale_factor=1.05),run_time=1.8)
        self.at("halts the relay")
        self.play(Indicate(c.g[0],color=GOLD,scale_factor=1),
                  Indicate(c.enzyme[0],color=GOLD,scale_factor=1),run_time=.65)
        self.at("Card I only identifies")
        first=label("IDENTIFY: the blocking drug.",2.95,ANSWER_YS[0],26,TEAL)
        self.play(FadeOut(a[0][2]),a[0][1].animate.set_color(TEAL),run_time=.15)
        self.play(FadeIn(first),run_time=.25)
        self.at("Card B describes")
        second=label("DESCRIBE: drug outside;\nmembrane receptor.",2.95,ANSWER_YS[1],26,BLUE)
        self.play(FadeOut(a[1][2]),run_time=.15)
        self.play(FadeIn(second),run_time=.25)
        self.at("Card D just restates")
        last=label("restates prompt (0 pt)",2.95,ANSWER_YS[3],26,RED)
        self.play(FadeOut(a[3][2]),run_time=.15)
        self.play(FadeIn(last),run_time=.25)
        self.finish()


class S10LengthTrap(SpokenScene):
    def construct(self):
        world(self)
        self.add(label("Identify the variable",RX,2.8,30,TEAL))
        dense=VGroup(*[Line([-.12,y,0],[5.45-(i%3)*.65,y,0],color=TEXT,
                           stroke_opacity=.45,stroke_width=5) for i,y in enumerate(np.linspace(1.8,-1.5,11))])
        self.at("Many writers")
        self.play(Create(dense),run_time=1)
        self.at("They dump every fact")
        self.play(dense.animate.shift(DOWN*.12),run_time=.6)
        self.at("hoping to catch points")
        strike=Line([-.25,1.9,0],[5.6,-1.7,0],color=RED,stroke_width=6)
        wasted=label("wasted time",RX,-2.65,30,RED)
        self.play(Create(strike),FadeIn(wasted),run_time=.6)
        self.at("Points reward exact moves")
        self.play(dense.animate.set_opacity(.28),run_time=.4)
        self.at("One focused sentence")
        self.play(FadeOut(strike),FadeOut(wasted),FadeOut(dense,scale=.15),run_time=.3)
        self.play(FadeIn(stamp("1 clear sentence ✓",RX,.1,TEAL,34,width=6.3,height=1.4)),run_time=.5)
        self.finish()


class S11PredictChain(SpokenScene):
    def construct(self):
        c=world(self)
        heading=label("PREDICT",RX,2.85,34,PURPLE);self.add(heading)
        self.at("Now watch the verb predict")
        self.wait(.5)
        # The trace builds in the panel while the cell acts it out.
        trace=VGroup(*[label(s,RX,y,29,col) for s,y,col in
                       (("drug removed",1.85,TEXT),("G protein broken",1.0,PURPLE),
                        ("ligand still binds",.15,TEXT),("→ less cAMP",-.7,TEXT),
                        ("→ secretion ↓",-1.55,PURPLE))])
        self.at("Remove the drug")
        self.play(c.drug.animate.shift(UP*1).set_opacity(0),FadeIn(trace[0]),run_time=.6)
        self.at("break the G protein")
        self.play(Create(c.x),c.enzyme.animate.set_opacity(.26),
                  FadeIn(trace[1]),run_time=.5)
        c.enzyme[1].set_opacity(.85)
        self.at("The ligand still binds")
        c.bound.move_to([CX,2.3,0]);self.add(c.bound)
        self.play(c.bound.animate.move_to([CX,1.51,0]),c.cup.animate.stretch(1.14,0),
                  FadeIn(trace[2]),run_time=.6)
        self.at("yet less see a MP")
        self.play(c.dots[0].animate.set_opacity(1),c.dots[1:].animate.set_opacity(.1),
                  FadeIn(trace[3]),run_time=.5)
        self.at("so secretion drops")
        self.play(GrowArrow(c.down),FadeIn(trace[4]),run_time=.4)
        choices=VGroup(*[stamp(s,RX,y,PURPLE,31,width=5.6,height=.85)
                         for s,y in zip(("increases ↑","decreases ↓","same →"),(1.55,.2,-1.15))])
        self.at("Always state a direction",lead=.50)
        self.play(FadeOut(trace),FadeIn(choices),run_time=.45)
        self.at("never just it changes",lead=1.0)
        bad=stamp('“it changes” (0 pt)',RX,-2.65,RED,30,width=5.6,height=.85)
        # Strike only the vague answer; keep its zero-point tag readable.
        phrase_width=T('“it changes”',size=30).width
        cross=Line(bad[1].get_left(),bad[1].get_left()+RIGHT*phrase_width,
                   color=RED,stroke_width=3)
        cross.layout_ok="covered"
        self.play(FadeIn(bad),Create(cross),run_time=.35)
        self.finish()


class S12PairedMoves(SpokenScene):
    def construct(self):
        world(self,"broken")
        box=stamp("Predict and justify",RX,1.25,TEXT,36,width=6.4,height=2.9)
        self.add(box)
        self.at("Watch for one catch")
        self.wait(.5)
        first=stamp("Predict: secretion drops ↓",RX,1.98,PURPLE,29,width=6.4,height=1.35)
        second=stamp("Justify: broken G protein\n→ less cAMP",RX,.56,GREEN,29,width=6.4,height=1.35)
        self.at("pair two verbs")
        self.play(FadeOut(box),run_time=.25)
        self.play(FadeIn(first),FadeIn(second),run_time=.5)
        self.at("Naming the direction")
        ghost=stamp("secretion drops ↓",RX,-1.2,PURPLE,29,width=5.7,height=.9)
        self.play(FadeIn(ghost),run_time=.4)
        self.play(ghost.animate.set_opacity(.35),FadeIn(label("direction alone =\n1 of 2 moves",RX,-2.65,30,RED)),run_time=.5)
        self.at("Tracing the broken link")
        self.play(Circumscribe(second[0],color=GREEN,buff=.08),run_time=.6)
        self.finish()


def scorecard(x,full):
    box=RoundedRectangle(width=3.25,height=5.9,corner_radius=.12,
                         color=TEXT,stroke_width=1.5).move_to([x,-.05,0])
    score=label("4 / 4" if full else "2 / 4",x,2.28,36,GREEN if full else RED)
    rows=VGroup()
    names=("A  Describe","B  Explain","C  Predict","D  Justify")
    detail=("✓ relay","✓ shape change","✓ drops","✓ less cAMP") if full else (
        "✓ relay","× only locates\nreceptor","✓ drops","× no chain")
    for i,y in enumerate((1.18,-.02,-1.22,-2.42)):
        good=full or i in (0,2)
        rows.add(VGroup(label(names[i],x,y+(.38 if i==1 else .32),26,(BLUE,ORANGE,PURPLE,GREEN)[i]),
                        label(detail[i],x,y-.25,26,GREEN if good else RED)))
    return VGroup(box,score,rows)


class S13OpeningSolved(SpokenScene):
    def construct(self):
        c=world(self,"broken")
        self.add(label("site scoring guide",RX,3.17,26))
        a,b=scorecard(.8,True),scorecard(4.5,False)
        # Frames and row headings precede speech; the earned moves reveal in order.
        self.add(a[0],b[0],*[row[0] for card in (a,b) for row in card[2]])
        self.at("Now the opening puzzle")
        self.play(FadeOut(c.bound),FadeOut(c.x),FadeOut(c.down),run_time=.3)
        c.drug.move_to([CX,2.2,0]);self.add(c.drug)
        self.play(c.drug.animate.move_to([CX,1.48,0]),c.cup.animate.stretch(1/1.14,0),
                  c.relay.animate.set_opacity(.26),run_time=.5)
        c.g[1].set_opacity(.85);c.enzyme[1].set_opacity(.85)
        self.at("Both students described")
        self.play(*[FadeIn(card[2][0][1]) for card in (a,b)],run_time=.4)
        self.at("predicted the drop")
        self.play(*[FadeIn(card[2][2][1]) for card in (a,b)],run_time=.4)
        self.at("higher score also explained")
        self.play(FadeIn(a[2][1][1]),FadeIn(b[2][1][1]),run_time=.45)
        self.at("justified the drop")
        self.play(FadeIn(a[2][3][1]),FadeIn(b[2][3][1]),run_time=.45)
        self.at("Two skipped verbs")
        self.play(FadeIn(a[1]),FadeIn(b[1]),
                  Circumscribe(b[2][1],color=RED,buff=.08),
                  Circumscribe(b[2][3],color=RED,buff=.08),run_time=.6)
        self.finish()


class S14IdeaReturn(SpokenScene):
    def construct(self):
        world(self)
        verbs=VGroup(*[stamp(v,x,y,col,28,width=2.85,height=.65)
                       for v,x,y,col in (
                           ("identify",1.05,2.60,TEAL),("describe",4.25,2.60,BLUE),
                           ("explain",1.05,1.70,ORANGE),("justify",4.25,1.70,GREEN),
                           ("predict",RX,.80,PURPLE))])
        rule_box=RoundedRectangle(width=6.6,height=3.35,corner_radius=.12,
                                  color=GOLD,stroke_width=2).move_to([RX,-1.58,0])
        lines=VGroup(*[label(t,RX,y,30,GOLD) for t,y in (
            ("Find the verb.",-.62),("Do that move.",-1.48),
            ("Each point usually",-2.27),("rewards one move.",-2.77))])
        # Reveal the rule as the narrator paraphrases each move, then emphasize
        # those same clauses when they are spoken in full near the close.
        self.at("So before writing")
        self.play(FadeIn(verbs[0]),FadeIn(verbs[1]),run_time=.5)
        self.at("spot the task verb")
        self.play(FadeIn(verbs[2]),FadeIn(verbs[3]),FadeIn(verbs[4]),
                  Create(rule_box),FadeIn(lines[0]),run_time=.6)
        self.at("Match each sentence")
        self.play(FadeIn(lines[1]),run_time=.35)
        for v in verbs:
            self.play(Circumscribe(v[0],color=GOLD,buff=.04),run_time=.4)
        self.at("stop once the move is complete")
        self.wait(.3)
        self.at("Find the verb")
        self.play(Circumscribe(lines[0],color=GOLD,buff=.12),run_time=.45)
        self.at("Do that move")
        self.play(Circumscribe(lines[1],color=GOLD,buff=.12),run_time=.45)
        self.at("Each point usually")
        self.play(FadeIn(lines[2:]),run_time=.5)
        self.finish()


class S15End(EndCard):
    LINE="Find the verb. Do that move.\nEach point usually rewards one move."

    def construct(self):
        mascot=hex_mascot(1.5).move_to([0,1.9,0])
        lines=VGroup(*[T(t,size=37,font=TITLE_FONT).move_to([0,y,0]) for t,y in (
            ("Find the verb. Do that move.",.10),
            ("Each point usually rewards one move.",-0.72))])
        sub=label(SITE_HOST,0,-1.75,26,TEAL)
        self.play(FadeIn(mascot),FadeIn(lines),FadeIn(sub),run_time=.5)
        self.play(Rotate(mascot.arm,angle=-.55,about_point=mascot.arm.get_start()),
                  rate_func=there_and_back,run_time=.6)
        self.finish()

    def finish(self):
        # Silent cards use their script duration, without the narration tail.
        self.wait(max(.01,self.narration_s-self.elapsed()))
