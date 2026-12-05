"""How We Test Therapy, illustrated as records on a clinic desk.

TEAL marks people, BLUE active care, PURPLE comparison, and GOLD symptoms
and outcomes. Neutral paper, furniture, and pill backs carry no group code.
"""

from bp_parts import *
from bp_style import EndCard

PURPLE = "#A888E0"
DESK = "#171E2A"
EDGE = "#344257"
ACTIVE_PAPER = "#254557"
CONTROL_PAPER = "#3A2C52"
PEOPLE_PAPER = "#245155"
NEUTRAL_PAPER = "#344256"
GOLD_PAPER = "#5C482D"
PAGE_BLUE = "#213949"
SKIN = "#E2B494"
DEEP_SKIN = "#BD896F"
HAIR = "#292439"
TABLE = "#536780"
TABLE_EDGE = "#8799AE"
DOG = "#BCAC9B"
LANE_X = 3.14
BODY_Y = -0.17
QUESTION = "Starting averages match?"
CONVERSATION_ROLES = "Different jobs for conversation"
config.background_color = BG


def xy(x, y):
    return np.array([x, y, 0.0])


def plate(w, h, at, fill, edge=None, radius=0.15):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, fill_color=fill, fill_opacity=1,
        stroke_color=edge or fill, stroke_width=2 if edge else 0,
    ).move_to(at)


def heading(words, color=TEXT, size=42):
    return fit_text(words, max_w=10.4, size=size, min_size=28, color=color,
                    max_lines=1, weight=BOLD).move_to(xy(0, 3.06))


def desk():
    return plate(13.22, 7.14, ORIGIN, DESK, EDGE, radius=0.28)


def schematic():
    return scope_tag(size=28, color=TEXT).move_to(xy(5.46, -3.18))


def stroke(points, color, width):
    line = VMobject()
    line.set_points_as_corners(points)
    line.set_stroke(color, width)
    line.set_cap_style(CapStyleType.ROUND)
    line.joint_type = LineJointType.ROUND
    return line


def upright_person(color=TEAL, alternative=False):
    """Overhead portrait used on participant slips and around the stress-group table."""
    skin = DEEP_SKIN if alternative else SKIN
    seat = plate(1.18, 0.83, xy(0, 0.1), NEUTRAL_PAPER, radius=0.22)
    body = Ellipse(width=1.34, height=0.91, stroke_width=0,
                   fill_color=color, fill_opacity=1).move_to(xy(0, -0.1))
    arms = VGroup(*[stroke([xy(s * .49, -.09), xy(s * .54, -.4), xy(s * .39, -.61)], color, 7)
                    for s in (-1, 1)])
    hands = VGroup(*[Dot(xy(s * .39, -.61), radius=.105, color=skin) for s in (-1, 1)])
    hair = Circle(radius=.35, stroke_width=0, fill_color=HAIR, fill_opacity=1).move_to(xy(0, .25))
    face = Ellipse(width=.55, height=.55, stroke_width=0, fill_color=skin,
                   fill_opacity=1).move_to(xy(0, .16))
    fringe = Arc(radius=.27, start_angle=0.22, angle=2.42, arc_center=xy(0, .22),
                 color=HAIR, stroke_width=7)
    return VGroup(seat, body, arms, hands, hair, face, fringe)


def stress_table(at, scale=1):
    tabletop = plate(3.65, 1.7, ORIGIN, TABLE, TABLE_EDGE, radius=.49)
    people = VGroup(
        upright_person().move_to(xy(-.82, 1.17)),
        upright_person(alternative=True).move_to(xy(.82, 1.17)),
        upright_person().rotate(PI).move_to(xy(.10, -1.18)),
    )
    return VGroup(tabletop, people).scale(scale).move_to(at)


def participant(at, w=1.22, h=1.42):
    backing = plate(w, h, at, PEOPLE_PAPER, TEAL)
    portrait = fit(upright_person(), max_w=w - .26, max_h=h - .31).move_to(at + DOWN * .04)
    return VGroup(backing, portrait)


def worry_marker(y):
    return VGroup(
        plate(.74, .37, xy(4.13, y), GOLD, radius=.14),
        Line(xy(3.97, y), xy(4.29, y), color=BG, stroke_width=2.7),
    )


def clinic(y):
    """The hook, title, and expectation beat share this card and symptom track."""
    card = plate(11.62, 5.34, xy(0, BODY_Y), PEOPLE_PAPER, TEAL, radius=.26)
    picture = stress_table(xy(-1.10, -.20), 1.17)
    strip = plate(2.40, 4.31, xy(4.13, -.21), GOLD_PAPER, radius=.20)
    rail = Line(xy(4.13, -1.49), xy(4.13, 1.03), color="#C2A477", stroke_width=3)
    more = T("More worry", 29).move_to(xy(4.13, 1.55))
    less = T("Less worry", 29).move_to(xy(4.13, -1.90))
    return VGroup(card, picture, strip, rail, more, less, worry_marker(y))


def lanes():
    panels = TwoPanel("Treatment", "Control group", colors=(BLUE, PURPLE),
                      width=11.62, gap=0.94, top=2.49, bottom=-2.83, size=34)
    panels.left_frame.set_fill(ACTIVE_PAPER, 1)
    panels.right_frame.set_fill(CONTROL_PAPER, 1)
    return panels


def lane_portraits(y):
    return VGroup(*(participant(xy(x, y), w=2.32, h=1.93)
                    for x in (-LANE_X, LANE_X)))


def calendar():
    track = plate(.44, 2.72, xy(0, -.10), NEUTRAL_PAPER, radius=.13)
    ticks = VGroup(*(Line(xy(-.13, 1.00 - .32 * i), xy(.13, 1.00 - .32 * i),
                         color=TABLE_EDGE, stroke_width=2) for i in range(8)))
    cursor = plate(.66, .17, xy(0, 1.0), TEXT, radius=.07)
    return VGroup(track, ticks), cursor


def score(x, y, dot=None, covered=False, w=4.26):
    """Identical gold fields. With no observation, the field has no mark or scale."""
    field = plate(w, .62, xy(x, y), GOLD_PAPER, GOLD, radius=.11)
    if covered:
        marks = VGroup(*(Line(xy(x + i * .36 - .13, y - .13),
                              xy(x + i * .36 + .13, y + .13),
                              color="#A48453", stroke_width=2.3) for i in range(-4, 5)))
        return VGroup(field, marks)
    if dot is not None:
        marks = VGroup(
            Line(xy(x - 1.72, y), xy(x + 1.72, y), color="#C2A477", stroke_width=2.4),
            Dot(xy(x + dot, y), radius=.125, color=GOLD),
        )
        return VGroup(field, marks)
    return VGroup(field)


def score_pair(y, dots=(None, None), covered=False):
    return VGroup(*(score(x, y, dot, covered) for x, dot in zip((-LANE_X, LANE_X), dots)))


def control_relief(field):
    return field.stretch(.72, 0, about_edge=LEFT)


def pile(x):
    slips = [
        plate(2.70, 1.59, xy(x - .12, .13), PEOPLE_PAPER, TEAL),
        plate(2.70, 1.59, xy(x + .10, .00), PEOPLE_PAPER, TEAL),
        participant(xy(x, -.13), w=2.70, h=1.59),
    ]
    return VGroup(*slips)


def predict_picture():
    return VGroup(lanes(), pile(-LANE_X), pile(LANE_X), score_pair(-1.67, covered=True), schematic())


def predict_question():
    return question_card(QUESTION, y=3.08, size=42, color=TEXT, left=None).move_to(xy(0, 3.08))


def score_brackets(top, bottom):
    brackets = VGroup()
    for a, b in zip(top, bottom):
        x = a.get_right()[0] + .31
        y1, y2 = a.get_y(), b.get_y()
        brackets.add(stroke([xy(x - .19, y1), xy(x, y1), xy(x, y2), xy(x - .19, y2)], GOLD, 3.6))
    return brackets


def capsule(at, w=1.76, color=TEXT):
    shell = plate(w, w * .39, at, color, radius=w * .19)
    seam = Line(at + UP * w * .19, at + DOWN * w * .19, color=TABLE, stroke_width=2.5)
    return VGroup(shell, seam).rotate(-.24)


def envelope(x, fill, edge, opened=False):
    pos = xy(x, -.25)
    if not opened:
        body = plate(4.32, 2.53, pos, fill, edge)
        seam = stroke([pos + xy(-1.83, .89), pos + xy(0, -.32), pos + xy(1.83, .89)], edge, 2.8)
        return VGroup(body, seam)
    flap = Polygon(pos + xy(-2.15, .71), pos + xy(0, 1.99), pos + xy(2.15, .71),
                   color=edge, stroke_width=2, fill_color=fill, fill_opacity=1)
    letter = plate(3.38, 1.75, pos + UP * .72, NEUTRAL_PAPER, TABLE_EDGE, radius=.16)
    body = plate(4.32, 1.51, pos + DOWN * .47, fill, edge)
    seam = stroke([pos + xy(-1.95, .23), pos + xy(0, -.83), pos + xy(1.95, .23)], edge, 2.6)
    return VGroup(flap, letter, body, seam)


def neutral_envelopes():
    return VGroup(*(envelope(x, NEUTRAL_PAPER, TABLE_EDGE) for x in (-LANE_X, LANE_X)))


def clipboard(at):
    board = plate(3.70, 3.48, at, GOLD_PAPER, GOLD, radius=.22)
    paper = plate(3.19, 2.78, at + DOWN * .05, DESK, radius=.1)
    clasp = plate(1.21, .28, at + UP * 1.41, TABLE_EDGE, radius=.09)
    return VGroup(board, paper, clasp)


def blinded_people():
    participant_icon = participant(xy(-LANE_X - .46, -.13), w=2.64, h=3.08)
    pill_icon = capsule(xy(-LANE_X + 1.77, -.17), w=1.00)
    board = clipboard(xy(LANE_X, -.15))
    coded = score(LANE_X, .08, w=2.65)
    marks = VGroup(*(Line(xy(LANE_X + i * .13, -.01),
                          xy(LANE_X + i * .13, .17), color=GOLD,
                          stroke_width=2.2 if i % 2 else 3.6) for i in range(-3, 4)))
    coded.add(marks)
    return VGroup(participant_icon, pill_icon, board, coded)


def masking_covers(pill):
    return VGroup(*(VGroup(plate(1.43, .70, at, DESK, TABLE_EDGE, radius=.12),
                           T("?", 34).move_to(at))
                    for at in (pill.get_center(), xy(LANE_X, -.88))))


def masking_labels():
    return VGroup(T("Participants", 31, TEAL).move_to(xy(-LANE_X, -2.44)),
                  T("Scorers", 31, GOLD).move_to(xy(LANE_X, -2.44)))


def folder():
    """Same open treatment folder from the conversation through the practice examples."""
    tab = plate(2.48, .65, xy(-4.29, 2.24), ACTIVE_PAPER, radius=.17)
    cover = plate(11.62, 5.30, xy(0, BODY_Y), ACTIVE_PAPER, BLUE, radius=.25)
    paper = plate(10.97, 4.66, xy(0, BODY_Y), PAGE_BLUE, radius=.22)
    return VGroup(tab, cover, paper)


def seated_person(at, color=TEAL, facing=1, professional=False, size=1):
    """Side-view seated reader. The foreground arm can reach to a shared table or pet."""
    skin = DEEP_SKIN if professional else SKIN
    chair = stroke([xy(-.55, .09), xy(-.55, -.64), xy(.24, -.64)], TABLE_EDGE, 5)
    chair_leg = stroke([xy(-.43, -.65), xy(-.47, -1.30)], TABLE_EDGE, 4)
    legs = stroke([xy(-.16, -.52), xy(.47, -.66), xy(.46, -1.23), xy(.70, -1.26)], TABLE, 13)
    shirt = plate(.84, 1.01, xy(-.15, -.16), color, radius=.30).rotate(-.16)
    hair = Ellipse(width=.69, height=.77, stroke_width=0, fill_color=HAIR,
                   fill_opacity=1).move_to(xy(-.13, .68))
    face = Ellipse(width=.56, height=.64, stroke_width=0, fill_color=skin,
                   fill_opacity=1).move_to(xy(-.03, .60))
    nose = Dot(xy(.23, .56), radius=.066, color=skin)
    eye = Dot(xy(.113, .65), radius=.031, color=BG)
    fringe = Arc(radius=.26, start_angle=.22, angle=2.48, arc_center=xy(-.05, .67),
                 color=HAIR, stroke_width=8)
    arm = stroke([xy(-.01, .04), xy(.24, -.17), xy(.56, -.12)], color, 10)
    hand = Dot(xy(.56, -.12), radius=.105, color=skin)
    result = VGroup(chair, chair_leg, legs, shirt, hair, face, nose, eye, fringe, arm, hand)
    if facing < 0:
        result.flip(UP, about_point=ORIGIN)
    result.scale(size, about_point=ORIGIN).shift(at)
    return result, arm, hand


def conversation():
    table = plate(5.42, 1.44, xy(0, -.85), TABLE, TABLE_EDGE, radius=.31)
    left, left_arm, left_hand = seated_person(xy(-3.64, -.29), size=1.38)
    right, right_arm, right_hand = seated_person(xy(3.64, -.29), color="#B0BDCD",
                                                  facing=-1, professional=True, size=1.38)
    return VGroup(table, left, right), (left_arm, left_hand), (right_arm, right_hand)


def reach(limb, dest, color):
    arm, hand = limb
    start = arm.get_start()
    elbow = .52 * start + .48 * dest + DOWN * .29
    return AnimationGroup(Transform(arm, stroke([start, elbow, dest], color, 10)),
                          hand.animate.move_to(dest))


def talk_bubble(at, w=2.32, tail=1, fill=NEUTRAL_PAPER):
    bubble = plate(w, .83, at, fill, TABLE_EDGE, radius=.24)
    tip = Polygon(at + xy(tail * .60, -.33), at + xy(tail * .85, -.65),
                  at + xy(tail * .27, -.33), fill_color=fill,
                  fill_opacity=1, stroke_width=0)
    marks = VGroup(*(Dot(at + RIGHT * j * .31, radius=.056, color=TEXT) for j in (-1, 0, 1)))
    return VGroup(tip, bubble, marks)


def thought():
    panel = plate(4.16, 2.19, xy(-2.66, .70), PEOPLE_PAPER, TEAL, radius=.44)
    trail = VGroup(Dot(xy(-3.89, -.62), radius=.12, color=TEAL),
                   Dot(xy(-4.17, -.88), radius=.073, color=TEAL))
    return VGroup(panel, trail)


def practice_page(at, color=BLUE):
    paper = plate(3.72, 3.46, at, NEUTRAL_PAPER, color, radius=.18)
    lines = VGroup(*(Line(at + xy(-1.19, -.14 - i * .39), at + xy(.96 - i * .25, -.14 - i * .39),
                          color=TABLE_EDGE, stroke_width=3.2) for i in range(3)))
    return VGroup(paper, lines)


def cbt_picture():
    learner = participant(xy(-3.14, -1.71), w=1.19, h=1.10)
    return thought(), learner, practice_page(xy(2.78, -.11))


def cbt_labels():
    return (T("Unhelpful thoughts", 28).move_to(xy(-2.66, .70)),
            T("Healthier actions", 28).move_to(xy(2.78, .90)))


def dog(at):
    torso = Ellipse(width=1.06, height=1.1, stroke_width=0, fill_color=DOG,
                    fill_opacity=1).move_to(xy(.19, -.22))
    head = Ellipse(width=.85, height=.68, stroke_width=0, fill_color=DOG,
                   fill_opacity=1).move_to(xy(-.15, .38))
    muzzle = Ellipse(width=.48, height=.27, stroke_width=0, fill_color="#D9CBC0",
                     fill_opacity=1).move_to(xy(-.44, .24))
    ear = plate(.26, .57, xy(.06, .35), "#877968", radius=.12).rotate(-.36)
    nose = Dot(xy(-.62, .28), radius=.071, color=BG)
    eye = Dot(xy(-.35, .43), radius=.039, color=BG)
    paws = VGroup(stroke([xy(-.12, -.15), xy(-.18, -.75), xy(-.35, -.75)], DOG, 8),
                  stroke([xy(.23, -.15), xy(.20, -.75), xy(.04, -.75)], DOG, 8))
    tail = stroke([xy(.57, -.52), xy(.84, -.63), xy(1.02, -.53)], DOG, 8)
    return VGroup(tail, torso, paws, head, muzzle, ear, nose, eye).shift(at)


def exposure_panel(x, near):
    at = xy(x, -.28)
    card = plate(4.95, 3.96, at, NEUTRAL_PAPER, TABLE_EDGE, radius=.20)
    person, arm, hand = seated_person(at + xy(-1.36 if near else -1.54, -.33), size=.91)
    calm_dog = dog(at + xy(.57 if near else .99, -.75))
    label = T("Pet safely" if near else "Sit nearby", 32).move_to(at + UP * 1.43)
    return card, person, calm_dog, label, (arm, hand)


def pattern_card(x, words, earlier):
    at = xy(x, .18)
    paper = plate(4.67, 3.37, at, NEUTRAL_PAPER, TABLE_EDGE, radius=.23)
    person = upright_person(alternative=not earlier).scale(.65 if earlier else .88).move_to(at + xy(-1.22, -.49))
    other = upright_person(alternative=earlier).scale(.72).move_to(at + xy(1.21, -.49))
    center = at + xy(0, .17)
    echo = talk_bubble(center, w=1.42)
    echo.remove(echo[2])
    echo.add(Dot(center + LEFT * .36, radius=.052, color=TEXT),
             Dot(center + LEFT * .16, radius=.052, color=TEXT),
             Line(center + RIGHT * .04, center + RIGHT * .36, color=TEXT, stroke_width=3.7))
    label = T(words, 31).move_to(at + UP * 1.11)
    return paper, VGroup(person, other), echo, label


def table_card(words):
    return boxed_label(words, color=TEXT, size=31, box=(3.05, .87), pad=.17,
                       min_size=28, stroke=0, fill_opacity=1).move_to(xy(0, -.83))


def values_card():
    card = table_card("What matters to me")
    card.box.set_fill(PEOPLE_PAPER, 1).set_stroke(TEAL, 2, opacity=1)
    return card


def shared_goals():
    card = table_card("Shared goals")
    card.box.set_fill(PEOPLE_PAPER, 1).set_stroke(TEAL, 2, opacity=1)
    return card


def adult_records():
    left_at, right_at = xy(-LANE_X, -.2), xy(LANE_X, -.2)
    left = plate(4.86, 4.23, left_at, PEOPLE_PAPER, radius=.22)
    right = plate(4.86, 4.23, right_at, GOLD_PAPER, radius=.22)
    goal = shared_goals().set_z_index(1).move_to(left_at + DOWN * .39)
    outcome = boxed_label("Somewhat better\noutcomes", color=GOLD, size=32,
                          box=(4.06, 1.27), pad=.24, fill_opacity=1).move_to(right_at + DOWN * .39)
    outcome.box.set_fill(DESK, 1)
    alliance = T("Stronger alliance", 33).move_to(left_at + UP * 1.06)
    tie = Line(xy(-.59, -.59), xy(.59, -.59), color=TEXT, stroke_width=4)
    return VGroup(left, right, goal, outcome, alliance, tie)


class Hook(SpokenScene):
    def construct(self):
        card = clinic(.77)
        question = heading("Did therapy do it?")
        self.add(desk(), card, schematic())
        self.at("they feel better")
        self.play(card[-1].animate.set_y(-1.05), run_time=1.75)
        self.at("did therapy do it", lead=.54)
        self.play(FadeIn(question), run_time=.35)

        self.at("in a made up clinic")
        self.play(card[1].animate.scale(1.07), run_time=1.28)
        self.at("stress group", lead=.79)
        therapy = boxed_label("Stress\ngroup", color=BG, size=32, box=(1.86, 1.22),
                              min_size=28, pad=.17, fill_opacity=1).move_to(xy(-4.62, -.16))
        therapy.box.set_fill(BLUE, 1)
        self.play(FadeIn(therapy), run_time=.74)

        self.at("they might have signed up")
        self.play(FadeOut(therapy), run_time=.35)
        self.play(Rotate(card[1], angle=-.10), card[-1].animate.set_y(.99), run_time=2.17)
        self.at("their next few weeks")
        self.play(Rotate(card[1], angle=.10), card[-1].animate.set_y(-.99), run_time=2.35)
        self.finish()


class Title(TitleCard):
    TITLE = "How We Test Therapy"
    LESSON = "Evidence-Based Therapies and Biomedical Treatments"

    def construct(self):
        card = clinic(-.99)
        card[1].scale(1.07)
        title = T(self.TITLE, size=48, font=TITLE_FONT).move_to(xy(0, 3.09))
        self.add(desk(), card, schematic())
        self.play(FadeIn(title, shift=UP * .10), run_time=.34)
        self.play(card[-1].animate.set_y(-1.22), run_time=.99)
        self.play(FadeOut(title), run_time=.35)
        self.wait(max(1 / config.frame_rate, self.narration_s - self.elapsed()))


class ControlGroup(SpokenScene):
    def construct(self):
        card = clinic(-1.22)
        card[1].scale(1.07)
        tag = schematic()
        self.add(desk(), card, tag)
        self.at("expecting help")
        bubble = boxed_label("Expecting\nhelp", color=TEXT, size=30, min_size=28,
                             box=(2.18, 1.06), pad=.14, fill_opacity=.13).move_to(xy(-4.47, 1.59))
        self.play(FadeIn(bubble, shift=UP * .12), run_time=.83)
        self.at("ease worry")
        self.play(card[-1].animate.set_y(-1.48), run_time=1.33)
        self.at("so researchers follow")
        self.play(FadeOut(bubble), run_time=.38)
        self.play(FadeOut(card), run_time=.51)
        panels = lanes()
        portraits = lane_portraits(.64)
        cal, cursor = calendar()
        self.play(FadeIn(panels.left_frame), FadeIn(panels.right_frame),
                  FadeIn(portraits, shift=DOWN * .38), run_time=1.21)
        self.at("the same stretch")
        span = caption("Same time span", size=30).move_to(xy(0, -3.16))
        self.play(FadeIn(cal), FadeIn(cursor), FadeIn(span), FadeIn(panels.left_head), run_time=1.48)
        self.at("that second group")
        self.play(portraits.animate.shift(DOWN * .41), cursor.animate.shift(DOWN * .78), run_time=1.48)
        self.at("a control group", lead=.38)
        self.play(FadeIn(panels.right_head), run_time=.62)
        self.at("even without active care")
        self.play(portraits.animate.shift(DOWN * .58), cursor.animate.shift(DOWN * 1.46), run_time=1.55)
        self.at("people in that group", lead=.15)
        fields = score_pair(-1.86)
        self.play(*(GrowFromCenter(field) for field in fields), run_time=.62)
        self.at("may feel better", lead=.05)
        self.play(Transform(fields[1], control_relief(fields[1].copy())), run_time=.86)
        self.finish()


class ChanceQuestion(SpokenScene):
    def construct(self):
        panels, tag = lanes(), schematic()
        portraits = lane_portraits(-.35)
        cal, cursor = calendar()
        cursor.shift(DOWN * 2.24)
        span = caption("Same time span", size=30).move_to(xy(0, -3.16))
        fields = score_pair(-1.86)
        control_relief(fields[1])
        self.add(desk(), panels, portraits, cal, cursor, span, fields, tag)
        self.at("researchers assign volunteers")
        self.play(FadeOut(fields), FadeOut(cal), FadeOut(cursor), FadeOut(span), run_time=.54)
        deck = [participant(xy((i - 2) * .22, -.32 + i * .07), w=1.12, h=1.33)
                .rotate((i - 2) * -.12) for i in range(5)]
        self.play(ReplacementTransform(portraits[0], deck[0]),
                  ReplacementTransform(portraits[1], deck[1]), run_time=1.20)
        self.play(LaggedStart(*(FadeIn(p, shift=RIGHT * .30) for p in deck[2:]),
                              lag_ratio=.18), run_time=1.34)

        self.at("like flipping a coin")
        coin = VGroup(Dot(radius=.36, color="#E1DED7"),
                      Circle(radius=.26, color=TABLE, stroke_width=2.5),
                      Dot(radius=.068, color=TABLE)).move_to(xy(0, 1.20))
        self.play(GrowFromCenter(coin), run_time=.52)
        piles = (pile(-LANE_X), pile(LANE_X))
        for i, (p, j) in enumerate(((0, 0), (1, 0), (1, 1), (0, 1), (0, 2))):
            if i == 1:
                self.at("a study that uses", lead=.55)
            self.play(Rotate(coin, angle=TAU, axis=UP, about_point=coin.get_center()),
                      run_time=.31)
            deal, landed = deck[-1 - i], piles[p][j]
            deal.set_z_index(1)
            self.play(ReplacementTransform(deal, landed), run_time=.52)
            self.bring_to_front(landed)
        self.at("a randomized controlled trial", lead=.19)
        title = heading("Randomized controlled trial", size=38)
        self.play(FadeIn(title), run_time=.58)

        self.at("imagine those group cards")
        self.play(Rotate(coin, angle=TAU, axis=UP, about_point=coin.get_center()),
                  run_time=.47)
        last = participant(xy(0, -.18), w=1.12, h=1.33).set_z_index(1)
        self.add(last)
        self.play(ReplacementTransform(last, piles[1][2]), FadeOut(coin), run_time=.87)
        self.bring_to_front(piles[1][2])
        starting = score_pair(-1.67)
        self.play(LaggedStart(*(GrowFromCenter(s) for s in starting), lag_ratio=.12), run_time=1.18)
        self.at("will their starting scores", lead=.64)
        self.play(swap(title, predict_question(), run_time=.48))
        self.at("match exactly")
        self.play(*(s.animate.stretch(.03, 1) for s in starting), run_time=.72, rate_func=linear)
        self.remove(*starting)
        covers = score_pair(-1.67, covered=True)
        for cover in covers:
            cover.stretch(.03, 1)
        self.add(*covers)
        self.play(*(s.animate.stretch(1 / .03, 1) for s in covers), run_time=1.28, rate_func=linear)
        self.finish()


class ChancePause(Scene):
    def construct(self):
        self.add(desk(), predict_picture(), predict_question())
        self.wait(4.5)


class ChanceReveal(SpokenScene):
    def construct(self):
        panels, left, right, covered, tag = predict_picture()
        question = predict_question()
        self.add(desk(), panels, left, right, covered, tag, question)
        self.at("they can differ")
        self.play(FadeOut(question), FadeOut(left, shift=UP * .20),
                  FadeOut(right, shift=UP * .20), run_time=.51)
        opened = score_pair(-.14, dots=(-.33, .19))
        for a in covered:
            self.add(a)
        self.play(*(a.animate.set_y(-.14).stretch(.035, 1) for a in covered), run_time=1.27)
        self.remove(covered, *covered)
        self.play(LaggedStart(*(GrowFromCenter(s) for s in opened), lag_ratio=.06), run_time=.86)
        self.at("chance assignment tends")
        typical = heading("Balanced on average", size=37)
        self.play(FadeIn(typical), run_time=.73)
        self.at("balance the groups")
        balanced = VGroup(*(Line(xy(s * LANE_X, .38), xy(s * LANE_X, .64),
                                  color=TEXT, stroke_width=3.2) for s in (-1, 1)))
        self.play(LaggedStart(*(Create(tick) for tick in balanced), lag_ratio=.1), run_time=1.08)
        self.at("a particular split")
        uneven = heading("One possible split", size=37)
        self.play(swap(typical, uneven, run_time=.60),
                  *(tick.animate.shift(RIGHT * delta)
                    for tick, delta in zip(balanced, (-.33, .19))), run_time=1.40)
        self.play(FadeOut(balanced), run_time=.53)

        self.at("researchers score symptoms")
        start_label = heading("Starting scores", size=37)
        self.play(swap(uneven, start_label, run_time=.68))
        self.at("and again later", lead=.40)
        follow = score_pair(-1.72)
        self.play(FadeIn(follow, shift=DOWN * .63), run_time=1.04)
        self.at("they can compare", lead=.10)
        change = heading("Compare each group’s change", size=37)
        brackets = score_brackets(opened, follow)
        self.play(swap(start_label, change, run_time=.73),
                  LaggedStart(*(Create(b) for b in brackets), lag_ratio=.1), run_time=1.52)
        self.finish()


class PlaceboAndMasking(SpokenScene):
    def construct(self):
        panels, tag = lanes(), schematic()
        opened, follow = score_pair(-.14, dots=(-.33, .19)), score_pair(-1.72)
        compare = heading("Compare each group’s change", size=37)
        br = score_brackets(opened, follow)
        self.add(desk(), panels, opened, follow, tag, compare, br)
        self.at("a fair trial tests")
        self.play(FadeOut(compare), FadeOut(br), run_time=.63)
        rule = heading("What does active treatment add?", size=38)
        self.at("what active treatment adds", lead=.39)
        self.play(FadeIn(rule, shift=UP * .13), run_time=.73)
        self.at("beyond time and expectation")
        self.play(FadeOut(opened, shift=DOWN * .25), FadeOut(follow, shift=DOWN * .25),
                  run_time=1.57)

        self.at("in pill trials", lead=.40)
        wrapped = VGroup(envelope(-LANE_X, ACTIVE_PAPER, BLUE),
                         envelope(LANE_X, CONTROL_PAPER, PURPLE))
        self.play(FadeOut(rule), FadeOut(tag), FadeIn(wrapped, shift=UP * .33), run_time=1.07)
        self.at("a look alike inactive pill", lead=.38)
        open_mail = VGroup(envelope(-LANE_X, ACTIVE_PAPER, BLUE, True),
                           envelope(LANE_X, CONTROL_PAPER, PURPLE, True))
        pills = VGroup(*(capsule(xy(x, .68)) for x in (-LANE_X, LANE_X)))
        self.play(ReplacementTransform(wrapped, open_mail), run_time=.8)
        self.play(FadeIn(pills, shift=UP * .29), run_time=.66)
        self.at("a placebo", lead=.12)
        placebo = T("Placebo", 34, PURPLE).move_to(xy(LANE_X, -1.94))
        self.play(FadeIn(placebo), run_time=.62)
        self.at("expectations similar", lead=.09)
        self.play(pills.animate.shift(UP * .19), run_time=1.0)
        self.play(FadeOut(placebo), FadeOut(pills), FadeOut(panels.left_head),
                  FadeOut(panels.right_head), run_time=.67)

        self.at("often participants", lead=.30)
        backs = neutral_envelopes()
        self.play(ReplacementTransform(open_mail, backs),
                  FadeOut(panels.left_frame), FadeOut(panels.right_frame), run_time=.82)
        people, pill, board, coded = blinded_people()
        labels = masking_labels()
        self.play(FadeOut(backs[0], shift=UP * .40), FadeIn(people, shift=RIGHT * .32),
                  FadeIn(pill), FadeIn(labels[0]), run_time=.82)
        self.at("and scorers", lead=.20)
        self.play(FadeOut(backs[1], shift=UP * .40), FadeIn(board, shift=LEFT * .30),
                  FadeIn(labels[1]), run_time=.86)
        assignment = T("Group", 28).move_to(xy(LANE_X, -.88))
        self.play(FadeIn(coded, shift=LEFT * .40), FadeIn(assignment), run_time=.52)
        self.at("both kept unaware")
        participant_cover, scorer_cover = masking_covers(pill)
        self.play(FadeOut(pill), FadeOut(assignment), run_time=.31)
        self.play(FadeIn(participant_cover), FadeIn(scorer_cover), run_time=.68)
        self.at("that is called double blinding", lead=.08)
        self.play(FadeIn(heading("Double blinding")), run_time=.76)
        self.finish()


class Psychotherapy(SpokenScene):
    def construct(self):
        self.add(desk())
        people, pill, board, coded = blinded_people()
        previous = VGroup(people, board, coded, masking_covers(pill), masking_labels(),
                          heading("Double blinding"))
        self.add(previous)
        self.at("a fair test also")
        self.play(FadeOut(previous, shift=UP * .45), run_time=.80)
        fl = folder()
        self.play(FadeIn(fl[0], shift=DOWN * .43), FadeIn(fl[1], shift=DOWN * .43), run_time=.91)
        self.at("specify what the treatment")
        picture, _, clinician = conversation()
        self.play(FadeIn(fl[2]), FadeIn(picture, shift=UP * .35), run_time=1.67)
        exchange = talk_bubble(xy(-.85, 1.06), tail=-1)
        self.play(GrowFromCenter(exchange), run_time=.69)
        self.at("psychotherapy uses", lead=.40)
        title = heading("Psychotherapy")
        self.play(FadeIn(title), run_time=.61)
        self.at("uses conversation")
        response = talk_bubble(xy(1.12, .87), w=2.77, fill=TABLE)
        self.play(FadeOut(exchange), run_time=.47)
        self.play(FadeIn(response, shift=LEFT * .77), run_time=1.22)
        self.at("other psychological methods")
        self.play(response.animate.shift(xy(.80, .34)), run_time=1.23)
        self.at("with a trained professional")
        self.play(reach(clinician, xy(2.22, -.57), "#B0BDCD"), run_time=1.47)

        self.at("one structured approach")
        self.play(FadeOut(VGroup(picture, response), shift=LEFT * .52), FadeOut(title), run_time=.92)
        self.at("cognitive behavioral therapy", lead=.35)
        title = heading("Cognitive behavioral therapy", size=39)
        cloud, learner, page = cbt_picture()
        thought_label, actions = cbt_labels()
        self.play(FadeIn(title), FadeIn(learner, shift=UP * .21), run_time=.79)
        self.at("spot unhelpful thoughts", lead=.54)
        self.play(GrowFromCenter(cloud), run_time=.78)
        self.play(FadeIn(thought_label), run_time=.51)
        self.at("practice healthier actions", lead=.20)
        self.play(FadeIn(page[0], shift=RIGHT * 1.20), run_time=1.20)
        self.play(FadeIn(actions), LaggedStart(*(Create(line) for line in page[1]),
                                              lag_ratio=.30), run_time=.92)
        self.finish()


class TwoKindsOfPractice(SpokenScene):
    def construct(self):
        old_title = heading("Cognitive behavioral therapy", size=39)
        cloud, learner, page = cbt_picture()
        old_thought, old_actions = cbt_labels()
        self.add(desk(), folder(), old_title, cloud, learner, page, old_thought, old_actions)
        self.at("a student expecting")
        fear = T("I’ll fail", 43).move_to(xy(-2.66, .70))
        self.play(swap(old_thought, fear, run_time=1.25), FadeOut(old_actions))
        self.at("can test that belief")
        evidence = T("Evidence", 35).move_to(xy(2.78, .90))
        self.play(FadeIn(evidence), run_time=.38)
        self.play(VGroup(page, evidence).animate.shift(LEFT * 1.24), run_time=2.06)
        self.at("with exposure therapy", lead=.86)
        self.play(FadeOut(VGroup(cloud, learner, fear, page, evidence), shift=LEFT * .50),
                  FadeOut(old_title), run_time=.68)
        self.play(FadeIn(heading("Exposure therapy")), run_time=.55)

        self.at("practice means safely")
        left_card, left_person, left_dog, left_label, _ = exposure_panel(-2.62, False)
        right_card, right_person, right_dog, right_label, right_arm = exposure_panel(2.62, True)
        self.play(FadeIn(left_card, shift=RIGHT * .30), FadeIn(left_person, shift=RIGHT * .30),
                  run_time=1.29)
        self.at("in steps")
        self.play(FadeIn(right_card, shift=LEFT * .16), run_time=.90)
        self.at("sit near a calm dog", lead=.83)
        self.play(FadeIn(left_dog, shift=LEFT * .34), run_time=.72)
        self.play(FadeIn(left_label), run_time=.40)
        self.play(FadeIn(right_person, shift=RIGHT * .19), FadeIn(right_dog, shift=LEFT * .20),
                  run_time=.64)
        self.at("then learn they can", lead=.17)
        self.play(reach(right_arm, xy(2.77, -.34), TEAL), run_time=1.09)
        self.play(FadeIn(right_label), run_time=.44)
        self.finish()


class MeaningAndRelationships(SpokenScene):
    def construct(self):
        self.add(desk(), folder())
        table, _, right_arm = conversation()
        self.at("other approaches")
        self.play(FadeIn(table, shift=UP * .34), run_time=1.30)
        opening_exchange = talk_bubble(xy(0, .95))
        self.at("meaning and relationships")
        self.play(GrowFromCenter(opening_exchange), run_time=1.18)

        self.at("psychodynamic therapy", lead=.73)
        self.play(FadeOut(VGroup(table, opening_exchange), shift=DOWN * .29), run_time=.55)
        psychodynamic = heading("Psychodynamic therapy")
        self.play(FadeIn(psychodynamic), run_time=.54)
        early, present = pattern_card(-2.66, "Early experience", True), pattern_card(2.66, "Present relationships", False)
        self.at("patterns people may miss", lead=.24)
        self.play(FadeIn(present[0], shift=LEFT * .37), FadeIn(present[1]), run_time=.87)
        self.play(GrowFromCenter(present[2]), FadeIn(present[3]), run_time=.76)
        self.at("including ones tied", lead=.09)
        self.play(FadeIn(early[0], shift=RIGHT * .37), FadeIn(early[1]), run_time=.89)
        self.play(GrowFromCenter(early[2]), FadeIn(early[3]), run_time=.71)
        connector = Line(xy(-.24, .35), xy(.24, .35), color=TEXT, stroke_width=3)
        self.play(Create(connector), run_time=.56)
        # Turn the illustrated page back to the same conversation.
        self.at("humanistic therapy", lead=.38)
        self.play(FadeOut(connector), FadeOut(VGroup(*early, *present), shift=LEFT * .40),
                  FadeOut(psychodynamic), run_time=.43)
        humanistic = heading("Humanistic therapy")
        self.play(FadeIn(humanistic), FadeIn(table), run_time=.67)
        self.at("uses empathy and acceptance")
        listening = talk_bubble(xy(-.61, .96), tail=-1)
        self.play(GrowFromCenter(listening), reach(right_arm, xy(2.42, -.34), "#B0BDCD"),
                  run_time=1.62)
        self.at("explore their values", lead=.45)
        values = values_card()
        self.play(FadeIn(values, shift=RIGHT * .67), run_time=1.26)
        self.at("those approaches give")
        self.play(FadeOut(listening, shift=DOWN * .17), run_time=.64)
        self.play(reach(right_arm, xy(2.87, -.45), "#B0BDCD"), run_time=1.67)
        self.at("conversation different jobs")
        self.play(swap(humanistic, heading(CONVERSATION_ROLES, size=39), run_time=.76))
        self.finish()


class Alliance(SpokenScene):
    def construct(self):
        table, left_arm, right_arm = conversation()
        fl = folder()
        old = heading(CONVERSATION_ROLES, size=39)
        values = values_card()
        self.add(desk(), fl, table, old, values)
        self.at("across approaches")
        self.play(FadeOut(old), FadeOut(values, shift=LEFT * .59), run_time=.88)
        self.at("the relationship itself")
        self.play(reach(left_arm, xy(-2.16, -.48), TEAL),
                  reach(right_arm, xy(2.16, -.48), "#B0BDCD"), run_time=1.61)
        self.at("the therapeutic alliance", lead=.43)
        alliance = heading("Therapeutic alliance")
        self.play(FadeIn(alliance), run_time=.68)
        self.at("a trusting partnership")
        self.play(reach(left_arm, xy(-1.99, -.46), TEAL),
                  reach(right_arm, xy(1.99, -.46), "#B0BDCD"), run_time=1.68)
        self.at("around shared goals", lead=.55)
        records = adult_records()
        left, right, goal, outcome, alliance_label, tie = records
        records.shift(UP * .54)
        mid_goal = shared_goals().set_z_index(1)
        self.play(FadeIn(mid_goal, shift=UP * .41),
                  reach(left_arm, xy(-1.85, -.55), TEAL),
                  reach(right_arm, xy(1.85, -.55), "#B0BDCD"), run_time=1.52)

        self.at("in adult studies", lead=.37)
        study = heading("Adult studies")
        self.play(FadeOut(table), FadeOut(fl), FadeOut(alliance), run_time=.70)
        self.play(FadeIn(study), FadeIn(left, shift=DOWN * .22),
                  FadeIn(right, shift=DOWN * .22), run_time=.65)
        self.at("stronger alliances", lead=.25)
        self.play(ReplacementTransform(mid_goal, goal), FadeIn(alliance_label), run_time=1.06)
        self.at("went with somewhat better", lead=.31)
        self.play(FadeIn(outcome, shift=LEFT * .44), run_time=.92)
        self.play(Create(tie), run_time=.52)
        self.at("better outcomes", lead=.06)
        self.play(records.animate.shift(DOWN * .54), run_time=1.62)
        self.at("that link alone")
        self.play(tie.animate.set_color(GOLD), run_time=1.32)
        self.at("what caused")
        self.play(swap(study, heading("What caused the improvement?", size=39), run_time=.87))
        self.finish()


class FairComparison(SpokenScene):
    def construct(self):
        left, right, goal, outcome, alliance_label, tie = adult_records()
        previous = VGroup(left, right, goal, outcome, alliance_label, tie.set_color(GOLD),
                          heading("What caused the improvement?", size=39))
        self.add(desk(), previous)
        self.at("start with two questions")
        self.play(FadeOut(previous, shift=UP * .36), run_time=.81)
        panels = lanes()
        self.play(FadeIn(panels, shift=UP * .34), run_time=1.18)
        self.at("a treatment gets the credit")
        fields = score_pair(-1.47)
        self.play(LaggedStart(*(GrowFromCenter(s) for s in fields), lag_ratio=.1), run_time=.84)

        self.at("what did people actually", lead=.32)
        first = heading("What did treatment involve?", size=39)
        activity = stress_table(xy(-LANE_X, .32), .68)
        self.play(FadeIn(activity, shift=UP * .33), run_time=.89)
        self.play(FadeIn(first), run_time=.48)
        self.at("in treatment")
        self.play(activity.animate.shift(UP * .20), run_time=.81)
        self.at("how did their change", lead=.34)
        second = heading("How did change compare?", size=39)
        tag = schematic()
        worry = caption("Worry", size=30).move_to(xy(0, -3.16))
        bars = VGroup(*(plate(3.88, .28, field.get_center(), GOLD, radius=.10) for field in fields))
        self.play(swap(first, second, run_time=.76), FadeIn(bars), FadeIn(worry), FadeIn(tag))
        self.at("with a fair control", lead=.12)
        self.play(bars[0].animate.stretch(.40, 0, about_edge=LEFT),
                  bars[1].animate.stretch(.74, 0, about_edge=LEFT), run_time=1.32)

        self.at("a person's improvement", lead=.30)
        person = participant(xy(0, .24), w=.79, h=1.11)
        self.play(FadeOut(second), FadeIn(person, shift=DOWN * .42), run_time=1.28)
        self.at("that comparison helps")
        result = heading("What does treatment add?", size=39)
        self.play(FadeIn(result), run_time=.76)
        self.at("how much credit")
        extra = bars[1].width - bars[0].width
        start = bars[0].get_right() + DOWN * .61
        end = start + RIGHT * extra
        self.play(Create(stroke([start + UP * .13, start, end, end + UP * .13], GOLD, 3.6)),
                  run_time=1.28)
        self.finish()


class EndCard(EndCard):
    LINE = "A fair comparison tests what treatment adds."
