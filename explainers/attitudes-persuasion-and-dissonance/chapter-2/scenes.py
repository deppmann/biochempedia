"""When Actions Pull on Beliefs, staged on a single campus noticeboard.

GOLD: attitudes and beliefs. TEAL: actions and tendencies. BLUE: evidence and
justifications. PURPLE (#A888E0): surface cues (unused in this chapter). CORAL: external
pressure. Neutral slate and white are the board, scenery and ordinary labels.
"""

from bp_parts import (
    AnnularSector, Arc, ArcBetweenPoints, BOLD, BLUE, Circle, Create, DashedLine, Dot, DOWN,
    FadeIn, FadeOut, GOLD, GrowFromCenter, LEFT, Line,
    M, NarratedScene, ORIGIN, PI, Plot, Polygon, RIGHT, Rotate,
    RoundedRectangle, SpokenScene, Succession, T, TEAL, TEXT, TitleCard,
    Transform, UP, UpdateFromAlphaFunc, VGroup, VMobject, Write,
    linear, np, question_card, smooth, swap,
)
from bp_style import EndCard

# Campus materials and concept colors match the companion chapter.
CORAL = "#FF8A82"
FRAME = "#71949C"
BOARD = "#304952"
PAPER = "#243C50"
BOARD_FACE = "#1A2733"
PAVING = "#293B48"
SHADOW = "#162129"
HAND = "#E8B38D"
COAT = "#517283"
TEAL_INK = "#28707C"
GOLD_INK = "#463A27"
BLUE_INK = "#28516B"
CORAL_INK = "#743E43"

HIGH, LOW = 2.60, 2.66
HIGH_SD, LOW_SD = 1.91, 1.99
QUESTION = "Keep valuing sleep?"


def p(x, y):
    return np.array([x, y, 0.0])


def label(value, x=0, y=2.64, color=TEXT, size=38):
    return T(value, size, color, weight=BOLD).move_to(p(x, y))


def slab(w, h, x, y, fill, border=None, r=0.15):
    return RoundedRectangle(
        width=w, height=h, corner_radius=r, fill_color=fill, fill_opacity=1,
        stroke_color=border or fill, stroke_width=2.5 if border else 0,
    ).move_to(p(x, y))


def rule(a, b, color, width=4):
    return Line(p(*a), p(*b), color=color, stroke_width=width)


def chain(points, color, width=5):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        [p(*point) for point in points]
    )


def board():
    """The closer view of the same noticeboard used in the campus shot."""
    return VGroup(
        slab(12.50, 6.92, 0, 0.08, BOARD, FRAME, r=0.18),
        slab(11.96, 6.38, 0, 0.08, BOARD_FACE, r=0.18),
        slab(11.65, 6.08, 0, 0, PAPER, r=0.12),
        Dot(p(-5.99, 3.27), radius=0.045, color=FRAME),
        Dot(p(5.99, -3.12), radius=0.045, color=FRAME),
    )


def turn_page(sheet_color=PAPER):
    """Lift the illustration sheet through its empty lower edge."""
    page = slab(11.65, 6.08, 0, 0, sheet_color, r=0.10)
    closed = slab(11.45, 0.10, 0, 2.95, sheet_color, r=0.045)
    return Succession(
        FadeIn(page, run_time=0.18),
        Transform(page, closed, run_time=0.63),
        FadeOut(page, run_time=0.12),
    )


def card(x, y, w, h, color=GOLD, fill=GOLD_INK):
    """Colored paper with a turned-down corner, ready for a thought or slip."""
    left, right, bottom, top = x - w / 2, x + w / 2, y - h / 2, y + h / 2
    fold = 0.31
    page = Polygon(
        p(left, bottom), p(right, bottom), p(right, top - fold),
        p(right - fold, top), p(left, top),
        color=color, stroke_width=3, fill_color=fill, fill_opacity=1,
    )
    corner = Polygon(
        p(right - fold, top), p(right - fold, top - fold), p(right, top - fold),
        stroke_width=0, fill_color=color, fill_opacity=0.7,
    )
    return VGroup(page, corner)


def fold_card(self, shape, old, new, seconds=1.35):
    """Turn paper edge-on before replacing its words."""
    if old is not None:
        self.play(FadeOut(old), run_time=0.18)
    full = shape.copy()
    self.play(shape.animate.stretch(0.035, 0), run_time=seconds * 0.37)
    self.play(Transform(shape, full), run_time=seconds * 0.41)
    if new is not None:
        self.play(FadeIn(new), run_time=seconds * 0.22)


def pledge(text="Bike pledge"):
    page = slab(3.86, 2.21, -3.61, 1.66, PAPER, r=0.10)
    heading = label(text, -3.61, 2.35, size=33)
    lines = VGroup(
        rule((-4.96, 1.98), (-2.26, 1.98), GREY_PAPER, 2),
        rule((-4.96, 1.70), (-2.85, 1.70), GREY_PAPER, 2),
        rule((-4.96, 0.93), (-2.26, 0.93), GREY_PAPER, 2),
    )
    signature = VMobject(stroke_color=TEAL, stroke_width=4.5)
    signature.set_points_smoothly([
        p(-4.79, 0.46), p(-4.50, 0.82), p(-4.65, 0.43), p(-4.26, 0.63),
        p(-4.28, 0.44), p(-3.94, 0.63), p(-3.82, 0.49), p(-3.40, 0.55),
    ])
    return page, heading, lines, signature.shift(UP * 0.60)


GREY_PAPER = "#8796B0"


def campus():
    """The noticeboard, rack and parking lane established in the companion film."""
    path = Polygon(
        p(-6.69, -3.53), p(6.69, -3.53), p(6.69, -0.81),
        p(3.92, -0.48), p(-6.69, -1.72),
        stroke_width=0, fill_color=PAVING, fill_opacity=1,
    )
    lane = Polygon(
        p(4.12, -3.53), p(6.69, -3.53), p(6.69, -0.81), p(5.38, -0.64),
        stroke_width=0, fill_color="#455765", fill_opacity=1,
    )
    markings = VGroup(
        rule((4.19, -3.42), (5.42, -0.76), FRAME, 3),
        rule((5.38, -3.13), (5.69, -2.45), TEXT, 4),
        rule((5.97, -1.87), (6.22, -1.32), TEXT, 3),
    )
    notice = VGroup(
        slab(0.24, 4.70, -5.38, -0.65, BOARD, r=0.06),
        slab(0.24, 4.70, -0.72, -0.65, BOARD, r=0.06),
        slab(6.35, 2.75, -3.05, 1.68, FRAME, r=0.18),
        slab(6.18, 2.58, -3.05, 1.68, BOARD_FACE, r=0.18),
    )
    rack = VGroup()
    for x in (0.56, 1.16, 1.76):
        rail = VMobject(stroke_color=FRAME, stroke_width=7)
        rail.set_points_smoothly([
            p(x, -2.92), p(x, -1.89), p(x + 0.25, -1.63),
            p(x + 0.5, -1.90), p(x + 0.5, -2.92),
        ])
        rack.add(rail)
    return VGroup(path, lane, markings, notice, rack)

def hand(x, y, color=HAND, side=1, size=1):
    """Side-on palm with a separate thumb, wrist pointing to 'side'."""
    palm = Polygon(
        p(-0.19, 0.06), p(-0.44, -0.12), p(-0.35, -0.24), p(-0.03, -0.13),
        p(0.37, -0.21), p(0.81, -0.11), p(0.92, 0.24), p(0.53, 0.31),
        p(0.17, 0.53), p(-0.12, 0.47), p(-0.36, 0.23),
        stroke_width=2.5, color=color, fill_color=color, fill_opacity=1,
    )
    cuff = slab(0.49, 0.52, 0.87, 0.07, FRAME, r=0.09)
    thumb = ArcBetweenPoints(p(-0.30, 0.12), p(0.25, 0.17), angle=-0.9,
                            color=SHADOW, stroke_width=2.3)
    g = VGroup(palm, cuff, thumb).scale(size, about_point=ORIGIN)
    if side < 0:
        g.stretch(-1, 0, about_point=ORIGIN)
    return g.shift(p(x, y))


def signing_hand(x, y):
    pen = VGroup(
        rule((-0.02, 0.01), (0.62, 0.67), TEAL, 8),
        rule((-0.05, -0.03), (0.05, 0.08), TEXT, 3),
    ).shift(p(x, y))
    return VGroup(pen, hand(x + 0.34, y + 0.19, size=0.66))


def wheel(x, y, r=0.78):
    return VGroup(
        Circle(radius=r, color=TEAL, stroke_width=7,
               fill_color=SHADOW, fill_opacity=0.92).move_to(p(x, y)),
        *[Line(p(x, y), p(x, y) + r * 0.86 * np.array([np.cos(a), np.sin(a), 0]),
               color=FRAME, stroke_opacity=0.80, stroke_width=2.4)
          for a in np.linspace(0, 2 * PI, 8, endpoint=False)],
        Dot(p(x, y), radius=0.07, color=TEAL),
    )


def bicycle(x=1.90, ridden=False):
    """A side view with rolling wheels and a rider whose legs follow the pedal."""
    y = -1.78
    rear, front = wheel(x - 1.22, y), wheel(x + 1.22, y)
    frame = VGroup(
        chain([(-1.22, 0), (-0.30, 0.97), (0.87, 0.95), (0.06, 0.03),
               (-1.22, 0), (-0.30, 0.97), (0.06, 0.03)], TEAL, 7),
        chain([(1.22, 0), (0.75, 1.40), (1.04, 1.50)], TEAL, 6),
        rule((-0.30, 0.97), (-0.43, 1.23), TEAL, 6),
        rule((-0.67, 1.23), (-0.19, 1.23), TEXT, 7),
        Circle(radius=0.17, color=TEAL, stroke_width=4).move_to(p(0.06, 0.03)),
    ).shift(p(x, y))
    bike = VGroup(rear, front, frame)
    bike.wheels = (rear, front)
    if ridden:
        face = VGroup(
            Dot(p(0.23, 2.74), radius=0.32, color=HAND),
            AnnularSector(inner_radius=0.25, outer_radius=0.34, angle=2.55,
                          start_angle=0.59, arc_center=p(0.23, 2.74),
                          fill_color=SHADOW, fill_opacity=1, stroke_width=0),
            Dot(p(0.35, 2.74), radius=0.027, color=SHADOW),
            ArcBetweenPoints(p(0.30, 2.62), p(0.43, 2.63), angle=0.48,
                             color=SHADOW, stroke_width=2),
        )
        torso = VGroup(
            chain([(-0.43, 1.25), (-0.16, 2.08), (0.07, 2.49)], COAT, 30),
            face,
            chain([(0.01, 2.35), (0.45, 1.81), (0.94, 1.50)], "#6E9CAD", 9),
        ).shift(p(x, y))
        leg = chain([(-0.43, 1.25), (0.31, 0.73), (0.10, 0.16)], TEXT, 12)
        bike.leg = leg.shift(p(x, y))
        bike.add(bike.leg, torso)
        bike.face = torso[1]
    return bike


def roll(bike, distance):
    start = bike.copy()
    origin = start.wheels[0].get_center()[0] + 1.22

    def advance(mob, progress):
        mob.become(start)
        traveled = distance * progress
        for tire in mob.wheels:
            tire.rotate(-traveled / 0.78, about_point=tire.get_center())
        if hasattr(mob, "leg"):
            angle = traveled * 4.6
            mob.leg.set_points_as_corners([
                p(origin - 0.43, -0.53),
                p(origin + 0.31 + 0.08 * np.cos(angle), -1.05 + 0.12 * np.sin(angle)),
                p(origin + 0.06 + 0.20 * np.cos(angle), -1.75 + 0.20 * np.sin(angle)),
            ])
        mob.shift(RIGHT * traveled)

    return UpdateFromAlphaFunc(bike, advance, rate_func=smooth)


class S00Hook(SpokenScene):
    def construct(self):
        page, heading, lines, signature = pledge()
        bike = bicycle()
        writer = signing_hand(-4.79, 1.06)
        self.add(campus(), page, heading, lines, bike, writer)
        self.at("Can a pledge")
        self.play(writer.animate.shift(p(0.27, 0.21)), run_time=0.86)
        self.play(writer.animate.shift(p(-0.27, -0.21)), run_time=0.67)
        self.at("Attitudes can shape")
        thought = card(2.56, 1.93, 3.43, 1.19)
        bike_choice = label("Bike to class", 2.56, 1.93, GOLD, 31)
        self.play(GrowFromCenter(thought), run_time=0.9)
        self.at("especially when")
        self.play(FadeIn(bike_choice), run_time=0.45)
        self.play(
            Succession(FadeOut(bike_choice, run_time=0.36), FadeOut(thought, run_time=0.56)),
            writer.animate.shift(p(0.20, 0.20)),
            run_time=1.44,
        )
        self.at("Now consider")
        self.play(writer.animate.shift(p(-0.20, -0.20)), run_time=0.93)
        self.at("signs a campus")
        self.play(Create(signature), writer.animate.shift(p(1.38, 0.09)), run_time=1.21)
        self.play(FadeOut(writer, shift=RIGHT * 0.26), run_time=0.30)
        self.at("starts riding")
        grip = hand(2.84, -0.21, size=0.55)
        self.play(FadeIn(grip, shift=UP * 0.32), run_time=0.40)
        self.play(roll(bike, 1.55), grip.animate.shift(RIGHT * 1.55), run_time=2.12)
        self.at("can also pull")
        self.play(GrowFromCenter(thought), run_time=0.70)
        self.play(FadeIn(bike_choice), run_time=0.66)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Attitudes, Persuasion and Cognitive Dissonance"
    TITLE = "When Actions Pull on Beliefs"

    def construct(self):
        notice = board()
        edge = Polygon(p(4.76, -3.02), p(5.79, -3.02), p(5.79, -2.02),
                       stroke_width=0, fill_color=FRAME, fill_opacity=1)
        self.add(notice, edge)
        lesson = label(self.LESSON, 0, 0.71, size=28)
        title = T(self.TITLE, 54, TEXT, font="Georgia").move_to(p(0, -0.19))
        underline = rule((-1.23, -1.00), (1.23, -1.00), GOLD, 4)
        self.play(FadeIn(lesson), run_time=0.25)
        self.play(Write(title), GrowFromCenter(underline),
                  edge.animate.stretch(0.05, 1, about_point=p(5.79, -3.02)),
                  run_time=0.79)
        self.wait(0.96)


def ladder():
    rungs = VGroup(*[rule((-0.63, y), (0.63, y), TEAL, 8)
                     for y in np.linspace(-1.61, 1.61, 7)])
    poles = VGroup(rule((-0.69, -1.95), (-0.69, 1.95), TEAL, 12),
                   rule((0.69, -1.95), (0.69, 1.95), TEAL, 12))
    return VGroup(poles, rungs).rotate(-0.30).move_to(p(-3.13, -0.34))


def keys():
    ring = Circle(radius=0.39, color=TEAL, stroke_width=7).move_to(p(2.52, 0.78))
    key = VGroup(
        slab(1.02, 1.03, 2.77, 0.19, TEAL_INK, TEAL, r=0.24),
        Polygon(p(2.53, -0.28), p(2.54, -1.73), p(2.83, -1.95),
                p(3.04, -1.72), p(2.90, -1.40), p(3.05, -1.19), p(3.05, -0.28),
                color=TEAL, fill_color=TEAL, fill_opacity=1, stroke_width=0),
    )
    return VGroup(ring, key)


def checklist():
    page = slab(4.25, 4.17, -2.62, -0.38, SHADOW, r=0.24)
    clip = slab(1.36, 0.37, -2.62, 1.63, TEAL, r=0.11)
    blanks, marks = VGroup(), VGroup()
    for y in (0.64, -0.32, -1.28):
        blanks.add(slab(0.43, 0.43, -3.84, y, BOARD, TEAL, r=0.045),
                   rule((-3.34, y), (-1.39, y), TEAL, 4))
        marks.add(chain([(-3.98, y), (-3.87, y - 0.11), (-3.69, y + 0.14)], TEXT, 4))
    return VGroup(page, clip, blanks), marks


def supervisor():
    shirt = Polygon(p(1.30, -1.88), p(1.64, 0.41), p(2.32, 0.68), p(3.28, 0.60),
                    p(4.08, -0.05), p(4.48, -1.88), color=FRAME, stroke_width=2,
                    fill_color=FRAME, fill_opacity=1)
    head = Dot(p(2.71, 1.00), radius=0.55, color=HAND)
    hair = Arc(radius=0.54, start_angle=0.10, angle=2.98,
               arc_center=p(2.71, 1.14), color=SHADOW, stroke_width=10)
    arm = chain([(2.03, 0.23), (0.96, -0.41), (0.07, 0.60)], HAND, 13)
    pointer = hand(0.0, 0.60, size=0.57)
    return VGroup(shirt, head, hair, arm, pointer)


class S02RequestsAndRoles(SpokenScene):
    def construct(self):
        small = ladder()
        giver = hand(-2.27, -0.52, TEAL, size=0.9)
        borrower = hand(-4.43, 0.18, TEAL, side=-1, size=0.83)
        large = keys()
        offer = hand(3.66, 0.94, TEAL, size=0.82)
        qmark = label("?", 4.53, -0.84, TEXT, 62)
        title = label("Foot-in-the-door")
        self.add(board())
        self.at("Agreeing to a")
        self.play(turn_page(), run_time=0.82)
        self.play(FadeIn(small, shift=RIGHT * 0.36), FadeIn(giver, shift=RIGHT * 0.36),
                  run_time=0.84)
        self.play(FadeIn(borrower, shift=LEFT * 0.36),
                  VGroup(small, giver).animate.shift(LEFT * 0.48), run_time=1.34)
        self.at("a bigger yes")
        self.play(FadeIn(large, shift=RIGHT * 0.55), FadeIn(offer, shift=RIGHT * 0.55),
                  run_time=1.11)
        self.at("more likely")
        self.play(GrowFromCenter(qmark), run_time=0.74)
        self.at("called foot")
        self.play(FadeIn(title), run_time=0.70)
        self.at("Acting out a role")
        self.play(FadeOut(VGroup(small, giver, borrower, large, offer, qmark, title)),
                  run_time=0.35)
        self.play(turn_page(), run_time=0.77)
        sheet, marks = checklist()
        actor = supervisor()
        self.play(FadeIn(sheet, shift=DOWN * 0.28), FadeIn(actor, shift=RIGHT * 0.30),
                  run_time=0.82)
        self.play(FadeIn(label("Role-playing")), run_time=0.42)
        self.at("lab supervisor")
        arm, finger = actor[3], actor[4]
        for y, mark in zip((0.64, -0.32, -1.28), marks):
            pose = chain([(2.03, 0.23), (0.76, -0.25), (-1.29, y)], HAND, 13)
            self.play(Transform(arm, pose), finger.animate.move_to(p(-1.06, y)),
                      run_time=0.50)
            self.play(Create(mark), run_time=0.28)
        self.at("may come to value")
        belief = card(2.64, -1.75, 4.86, 1.24)
        words = label("Safety rules matter", 2.64, -1.75, GOLD, 31)
        self.play(FadeOut(actor, shift=RIGHT * 0.32), run_time=0.36)
        self.play(GrowFromCenter(belief), run_time=0.63)
        self.play(FadeIn(words), run_time=0.57)
        self.finish()


def phone_art():
    x, y = -2.97, -0.49
    pillow = slab(3.88, 4.72, -3.59, -0.38, "#56647A", r=0.70)
    body = slab(2.34, 4.32, x, y, SHADOW, TEAL, r=0.30)
    screen = slab(1.94, 3.62, x, y - 0.05, TEAL_INK, r=0.15)
    bars = VGroup(*[
        slab(w, 0.28, x - (1.43 - w)/2, yy, color, r=0.07)
        for w, yy, color in ((1.43, 0.69, TEAL), (1.16, 0.12, "#3D878C"),
                             (1.43, -0.59, TEAL), (0.97, -1.30, "#3D878C"))
    ])
    clock = M("12:18", 29, TEXT).move_to(p(x, 1.37))
    thumb = hand(-4.40, -0.98, size=1.04, side=-1)
    mobile = VGroup(body, screen, bars, clock)
    return pillow, mobile, thumb


def scroll(self, phone, thumb, time=1.72):
    bars = phone[2]
    thumb_travel = UP * 0.51
    feed_travel = UP * 0.35
    self.play(bars.animate.shift(feed_travel), thumb.animate.shift(thumb_travel),
              run_time=time * 0.43)
    self.play(FadeOut(bars, shift=UP * 0.12), run_time=time * 0.18)
    bars.shift(-feed_travel)
    self.play(FadeIn(bars, shift=UP * 0.19), thumb.animate.shift(-thumb_travel),
              run_time=time * 0.39)


def belief_card(text="I value eight hours", x=2.55, y=-0.49):
    shape = card(x, y, 4.65, 3.42)
    moon = Circle(radius=0.40, color=GOLD, stroke_width=0, fill_opacity=1).move_to(p(x, y + 0.72))
    cutout = Dot(p(x + 0.18, y + 0.84), radius=0.34, color=GOLD_INK)
    art = VGroup(shape, moon, cutout)
    return art, label(text, x, y - 0.52, GOLD, 34)


def tension():
    return VGroup(
        chain([(-1.42, 0.49), (-0.94, 0.19), (-0.67, 0.46), (-0.21, 0.13)], GOLD, 5),
        chain([(-1.40, -0.37), (-0.98, -0.61), (-0.71, -0.37), (-0.22, -0.60)], GOLD, 5),
        chain([(-1.42, -1.14), (-0.98, -1.42), (-0.71, -1.18), (-0.22, -1.45)], GOLD, 5),
    )


def sleep_world():
    """Shared tension frame, including the thumb's resting position."""
    pillow, mobile, thumb = phone_art()
    shape, thought = belief_card()
    return pillow, mobile, thumb, shape, thought, tension()


def sleep_question():
    q = question_card(QUESTION, size=42, y=2.64)
    q.set_x(0)
    return q


class S03Predict(SpokenScene):
    def construct(self):
        pillow, mobile, thumb, shape, thought, clash = sleep_world()
        self.add(board())
        self.at("your own choice")
        self.play(FadeIn(pillow), FadeIn(mobile, shift=DOWN * 0.30),
                  FadeIn(thumb, shift=LEFT * 0.36), run_time=1.48)
        self.at("value eight hours")
        self.play(GrowFromCenter(shape), run_time=0.82)
        self.play(FadeIn(thought), run_time=0.49)
        self.at("keep scrolling")
        scroll(self, mobile, thumb, 1.95)
        self.at("The discomfort")
        self.play(shape.animate.shift(LEFT * 0.28), thought.animate.shift(LEFT * 0.28),
                  mobile.animate.shift(RIGHT * 0.19), thumb.animate.shift(RIGHT * 0.19),
                  run_time=0.86)
        self.at("a choice clashes")
        self.play(Create(clash), run_time=1.08)
        self.play(shape.animate.shift(RIGHT * 0.28), thought.animate.shift(RIGHT * 0.28),
                  mobile.animate.shift(LEFT * 0.19), thumb.animate.shift(LEFT * 0.19),
                  run_time=0.75)
        self.at("cognitive dissonance")
        term = label("Cognitive dissonance", size=42)
        self.play(FadeIn(term), run_time=0.80)
        self.at("Could you ease it")
        self.play(swap(term, sleep_question(), run_time=0.95))
        self.at("valuing sleep")
        scroll(self, mobile, thumb, 2.28)
        self.finish()


class S04PredictPause(NarratedScene):
    def construct(self):
        self.add(board(), *sleep_world(), sleep_question())
        self.wait(self.narration_s)


class S05PredictReveal(SpokenScene):
    def construct(self):
        pillow, mobile, thumb, shape, thought, clash = sleep_world()
        question = sleep_question()
        self.add(board(), pillow, mobile, thumb, shape, thought, clash, question)
        self.at("Yes")
        reach = p(-0.46, -0.12)
        self.play(FadeOut(question), FadeOut(clash), mobile.animate.shift(reach),
                  thumb.animate.shift(reach + DOWN * 0.09), run_time=0.67, rate_func=linear)
        self.at("put the phone away")
        back = VGroup(
            slab(2.34, 4.32, -2.97, -0.49, TEAL_INK, TEAL, r=0.30),
            slab(0.53, 0.65, -3.60, 1.02, SHADOW, r=0.13),
            Dot(p(-3.60, 1.08), radius=0.10, color=TEAL),
        ).shift(reach)
        self.play(mobile[3].animate.set_opacity(0), FadeOut(thumb), run_time=0.23)
        self.play(mobile.animate.stretch(0.07, 0), run_time=0.50)
        self.play(FadeOut(mobile), GrowFromCenter(back), run_time=0.53)
        self.play(back.animate.rotate(0.19).shift(p(-0.74, -0.15)), run_time=0.94)
        self.at("give yourself a reason")
        _, mobile, thumb, _, _, clash = sleep_world()
        self.play(FadeOut(back), run_time=0.31)
        self.play(FadeIn(mobile), FadeIn(thumb), FadeIn(clash), run_time=0.54)
        slip = card(0.57, 1.91, 4.20, 0.94, BLUE, BLUE_INK)
        slip_words = label("Helps me unwind", 0.57, 1.91, BLUE, 31)
        self.at("needing to unwind")
        self.play(FadeOut(clash), FadeIn(slip, shift=UP * 0.55), run_time=0.84)
        self.play(FadeIn(slip_words), run_time=0.43)
        self.at("You could also")
        self.play(FadeOut(VGroup(slip, slip_words)), FadeIn(clash), run_time=0.55)
        scroll(self, mobile, thumb, 0.83)
        self.at("getting eight hours")
        less = label("Eight hours\nmatter less", 2.55, -1.04, GOLD, 32)
        fold_card(self, shape, thought, less, seconds=1.95)
        self.at("A changed belief")
        self.play(FadeOut(clash), run_time=0.62)
        scroll(self, mobile, thumb, 1.68)
        self.finish()


def envelope(x=-2.81, y=-0.12):
    back = slab(3.52, 2.35, x, y, CORAL_INK, CORAL, r=0.14)
    flap = chain([(x - 1.70, y + 1.02), (x, y - 0.33),
                  (x + 1.70, y + 1.02)], CORAL, 4)
    seams = VGroup(
        rule((x - 1.58, y - 0.98), (x - 0.65, y - 0.17), CORAL, 3),
        rule((x + 1.58, y - 0.98), (x + 0.65, y - 0.17), CORAL, 3),
    )
    return VGroup(back, flap, seams)


def speech():
    bubble = slab(5.02, 2.48, 2.50, 0.05, TEAL_INK, TEAL, r=0.36)
    tail = Polygon(p(0.86, -1.14), p(0.46, -1.72), p(1.81, -1.14),
                   stroke_width=0, fill_color=TEAL_INK, fill_opacity=1)
    return VGroup(bubble, tail), label("The chores were fun", 2.50, 0.05, TEXT, 34)


def peg_tray():
    tray = slab(8.62, 3.92, 0, -0.18, SHADOW, r=0.38)
    sockets = VGroup(*[
        Circle(radius=0.31, color=FRAME, stroke_width=3,
               fill_color=BOARD, fill_opacity=1).move_to(p(x, y))
        for x in (-2.78, -1.11, 0.56, 2.23) for y in (-1.24, 0.06, 1.20)
    ])
    peg = Circle(radius=0.43, color=TEAL, stroke_width=3,
                 fill_color=TEAL_INK, fill_opacity=1).move_to(p(-1.11, 0.06))
    slot = rule((-1.41, 0.06), (-0.81, 0.06), TEAL, 7)
    return VGroup(tray, sockets), VGroup(peg, slot)


class S06TestingWhy(SpokenScene):
    def construct(self):
        _, _, _, thought, _, _ = sleep_world()
        old_text = label("Eight hours\nmatter less", 2.55, -1.04, GOLD, 32)
        self.add(board(), thought, old_text)
        self.at("Actions can shift beliefs")
        self.play(FadeOut(old_text), run_time=0.40)
        self.play(thought.animate.stretch(0.04, 0).shift(LEFT * 1.95), run_time=0.92)
        self.at("explaining why")
        self.play(FadeOut(thought), run_time=0.28)
        self.play(turn_page(), run_time=0.88)
        tray, peg = peg_tray()
        turning_hand = hand(-0.80, -0.03, size=0.90)
        self.play(FadeIn(tray, shift=DOWN * 0.22), FadeIn(peg), run_time=0.95)
        self.at("1959")
        date = label("1959 study")
        self.play(FadeIn(date), FadeIn(turning_hand, shift=RIGHT * 0.21), run_time=0.49)
        for angle in (0.82, 0.64, 0.76):
            self.play(Rotate(peg, angle, about_point=peg.get_center()),
                      Rotate(turning_hand, angle * 0.46, about_point=peg.get_center()),
                      run_time=0.54)
            self.play(Rotate(turning_hand, -angle * 0.46, about_point=peg.get_center()),
                      run_time=0.19)
        self.at("praise boring chores")
        fixture = VGroup(tray, peg, turning_hand)
        self.play(fixture.animate.stretch(0.08, 1, about_point=p(0, -2.12)), run_time=0.47)
        self.play(FadeOut(fixture), run_time=0.22)
        pay = envelope()
        self.play(FadeIn(pay, shift=LEFT * 0.67), run_time=0.88)
        self.at("Nudging people to voice")
        bubble, words = speech()
        self.play(GrowFromCenter(bubble), run_time=1.04)
        self.play(FadeIn(words), run_time=0.62)
        self.at("induced compliance")
        compliance = label("Induced compliance")
        self.play(swap(date, compliance, run_time=0.92))
        self.at("A separate interviewer")
        self.play(FadeOut(VGroup(pay, bubble, words, compliance), shift=UP * 0.27),
                  run_time=0.61)
        slip = card(0.22, 0, 6.48, 4.62)
        interviewer = hand(3.19, -0.77, size=1.16)
        self.play(FadeIn(slip, shift=RIGHT * 0.60), FadeIn(interviewer, shift=RIGHT * 0.60),
                  run_time=1.12)
        self.at("real enjoyment")
        self.play(FadeIn(label("Private enjoyment", 0.22, 1.06, GOLD, 38)),
                  run_time=0.72)
        self.finish()


def essay_page(x=0, face=TEAL):
    fill = TEAL_INK if face == TEAL else GOLD_INK
    return card(x, -0.37, 4.95, 4.45, face, fill)


def instruction(x=0):
    return slab(4.14, 0.30, x, 1.20, CORAL, r=0.09)


def essay_pair():
    """The two copies share a prompt. Their response areas are empty."""
    pages = VGroup(essay_page(-2.69), essay_page(2.69))
    prompts = VGroup(*[
        label("Argue for this policy", x, 0.56, TEXT, 32)
        for x in (-2.69, 2.69)
    ])
    kinds = VGroup(
        label("Low choice", -2.69, 2.42, TEXT, 33),
        label("High choice", 2.69, 2.42, TEXT, 33),
    )
    return pages, prompts, kinds, instruction(-2.69)


class S07ChoiceTest(SpokenScene):
    def construct(self):
        pay = envelope()
        bubble, praise = speech()
        self.add(board(), pay, bubble, praise)
        self.at("Payment gives people")
        self.play(pay.animate.shift(RIGHT * 0.35), run_time=1.45)
        self.at("to praise a task")
        self.play(bubble.animate.shift(RIGHT * 0.24), praise.animate.shift(RIGHT * 0.24),
                  run_time=0.60)
        self.at("Pressure to write")
        self.play(FadeOut(VGroup(bubble, praise)), run_time=0.34)
        self.play(turn_page(), run_time=0.84)
        draft = essay_page()
        self.play(FadeIn(draft, shift=DOWN * 0.40), run_time=0.61)
        self.play(pay.animate.stretch(0.13, 1).move_to(p(0, 1.20)), run_time=0.95)
        strip = instruction()
        self.play(FadeOut(pay), FadeIn(strip), run_time=0.38)
        prompt = label("Argue for this policy", 0, 0.56, TEXT, 32)
        self.play(FadeIn(prompt), run_time=0.46)
        self.at("With more choice")
        self.play(strip.animate.stretch(0.62, 0).shift(RIGHT * 0.80), run_time=1.23)
        self.at("reason weakens")
        self.play(FadeOut(strip, shift=UP * 0.55), run_time=0.96)
        self.at("changing your view")
        possibility = card(0, -0.78, 2.84, 1.20)
        unknown = label("?", 0, -0.78, GOLD, 48)
        self.play(GrowFromCenter(possibility), run_time=0.79)
        self.play(FadeIn(unknown), run_time=0.43)
        self.at("large repeat")
        self.play(FadeOut(VGroup(possibility, unknown)), run_time=0.37)
        self.at("essay study")
        pages, prompts, kinds, low_strip = essay_pair()
        right_page = draft.copy()
        self.play(FadeOut(prompt), run_time=0.24)
        self.add(right_page)
        self.play(Transform(draft, pages[0]), Transform(right_page, pages[1]), run_time=0.79)
        high_strip = instruction(2.69)
        self.play(FadeIn(prompts), FadeIn(low_strip), FadeIn(high_strip), run_time=0.43)
        self.play(FadeIn(kinds), FadeOut(high_strip, shift=UP * 0.48), run_time=0.59)
        self.finish()


def ratings():
    """Shared 1–9 support scale, with high above low throughout the study."""
    plot = Plot(
        box=(-2.58, 5.03, -1.34, 1.30), xr=(1, 9), yr=(0, 2),
        xticks=[1, 9], color=TEXT, size=29, stroke=2.7,
    )
    high_y, low_y = 1.52, 0.68
    heading = label("Policy support", 0, 2.52, GOLD, 41)
    rows = VGroup(
        label("High choice", -4.12, plot.pt(1, high_y)[1], TEXT, 28),
        label("Low choice", -4.12, plot.pt(1, low_y)[1], TEXT, 28),
    )
    tracks = VGroup(*[
        Line(plot.pt(1, y), plot.pt(9, y), color=FRAME, stroke_width=3)
        for y in (high_y, low_y)
    ])
    return plot, heading, rows, tracks, high_y, low_y


def average_mark(plot, average, y):
    center = plot.pt(average, y)
    return VGroup(
        Circle(radius=0.21, color=GOLD, stroke_width=3,
               fill_color=GOLD_INK, fill_opacity=1).move_to(center),
        Dot(center, radius=0.106, color=GOLD),
    )


def spread_parts(plot, mean, sd, row):
    """Plot mean ± sample SD, with a left chevron where the scale clips it."""
    lo, hi = mean - sd, mean + sd
    start = plot.pt(max(lo, 1), row)
    end = plot.pt(min(hi, 9), row)
    bar = Line(start, end, stroke_color=BLUE, stroke_width=20)
    cap = Line(end + DOWN * 0.10, end + UP * 0.10, color=BLUE, stroke_width=4)
    if lo < 1:
        left = VMobject(stroke_color=BLUE, stroke_width=4).set_points_as_corners([
            start + p(0.24, 0.12), start, start + p(0.24, -0.12),
        ])
    else:
        left = Line(start + DOWN * 0.10, start + UP * 0.10, color=BLUE, stroke_width=4)
    return bar, VGroup(left, cap)


def difference_card():
    value = f"{HIGH - LOW:+.2f}".replace("-", "−")
    back = slab(3.50, 0.80, 3.18, -2.42, SHADOW, r=0.12)
    return VGroup(back, label(f"{value} points", 3.18, -2.42, GOLD, 35))


def chart_annotation(words, color=BLUE, size=35):
    text = label(words, 0, -2.42, color, size)
    return VGroup(slab(max(5.00, text.width + 0.74), 0.80, 0, -2.42, SHADOW), text)


class S08ChoiceDifference(SpokenScene):
    def construct(self):
        plot, heading, rows, tracks, high_y, low_y = ratings()
        pages, prompts, kinds, strip = essay_pair()
        self.add(board(), pages, prompts, kinds, strip)
        self.at("Students rated support")
        self.play(FadeOut(VGroup(prompts, kinds, strip)), run_time=0.30)
        backs = VGroup(essay_page(-2.69, GOLD), essay_page(2.69, GOLD))
        self.play(*[page.animate.stretch(0.035, 0) for page in pages], run_time=0.38)
        self.play(Transform(pages, backs), run_time=0.40)
        self.play(FadeOut(pages), run_time=0.27)
        self.at("1 to 9")
        self.play(Create(plot.axes), Create(plot.ticks), run_time=0.88)
        self.play(FadeIn(plot.tick_labels), FadeIn(heading), run_time=0.48)
        self.at("compare the groups")
        self.play(Create(tracks), run_time=0.86)
        self.play(FadeIn(rows), run_time=0.58)
        self.at("subtract the low choice")
        high_term = label("High choice", -3.52, -2.42, TEXT, 34)
        low_term = label("Low choice", -0.35, -2.42, TEXT, 34)
        minus = label("−", -1.94, -2.42, BLUE, 34)
        self.play(FadeIn(high_term), run_time=0.57)
        self.play(FadeIn(minus), FadeIn(low_term), run_time=0.61)
        self.at("from the high choice")
        high_rule = rule((-4.61, -2.72), (-2.40, -2.72), GOLD, 3)
        self.play(Create(high_rule), run_time=0.81)
        self.at("2 .60")
        high_number = M(f"{HIGH:.2f}", 37, GOLD).move_to(high_term)
        high = average_mark(plot, HIGH, high_y)
        self.play(swap(high_term, high_number, run_time=0.66), GrowFromCenter(high),
                  FadeOut(high_rule), run_time=0.72)
        self.at("2 .66")
        low_number = M(f"{LOW:.2f}", 37, GOLD).move_to(low_term)
        low = average_mark(plot, LOW, low_y)
        self.play(swap(low_term, low_number, run_time=0.66), GrowFromCenter(low), run_time=0.75)
        self.at("equals")
        equals = label("=", 1.08, -2.42, BLUE, 34)
        self.play(Write(equals), run_time=0.59)
        self.at("minus 0 .06")
        result = difference_card()
        self.play(GrowFromCenter(result[0]), run_time=0.52)
        self.play(FadeIn(result[1]), run_time=0.44)
        self.finish()


class S09ChoiceResult(SpokenScene):
    def construct(self):
        plot, heading, rows, tracks, high_y, low_y = ratings()
        high = average_mark(plot, HIGH, high_y).set_z_index(2)
        low = average_mark(plot, LOW, low_y).set_z_index(2)
        equation = VGroup(
            M(f"{HIGH:.2f}", 37, GOLD).move_to(p(-3.52, -2.42)),
            label("−", -1.94, -2.42, BLUE, 34),
            M(f"{LOW:.2f}", 37, GOLD).move_to(p(-0.35, -2.42)),
            label("=", 1.08, -2.42, BLUE, 34),
            difference_card(),
        )
        self.add(board(), plot, heading, rows, tracks, high, low, equation)
        self.at("main analysis covered")
        summary = chart_annotation("38 labs analyzed", BLUE, 36)
        self.play(swap(equation, summary, run_time=1.35))
        self.at("no reliable evidence")
        outcome = chart_annotation("No reliable increase in support", TEXT, 34)
        self.play(swap(summary, outcome, run_time=1.14))
        high_bar, high_ends = spread_parts(plot, HIGH, HIGH_SD, high_y)
        low_bar, low_ends = spread_parts(plot, LOW, LOW_SD, low_y)
        # Draw outward from each mean, so the student sees the reference point.
        self.at("more choice raised")
        guides = VGroup(*[
            DashedLine(plot.pt(value, row) + DOWN * 0.23, plot.pt(value, 0),
                       color=GOLD, stroke_width=3.5, dash_length=0.11)
            for value, row in ((HIGH, high_y), (LOW, low_y))
        ])
        self.play(Create(guides), run_time=1.20)
        self.at("Ratings overlapped heavily")
        self.play(FadeOut(guides), run_time=0.24)
        for bar, value, y in ((high_bar, HIGH, high_y), (low_bar, LOW, low_y)):
            start, end = bar.get_start(), bar.get_end()
            center = plot.pt(value, y)
            halves = VGroup(*[Line(center, edge).match_style(bar) for edge in (start, end)])
            self.play(Create(halves), run_time=0.94)
            self.remove(halves)
            self.add(bar)
        self.at("standard deviation")
        spread = chart_annotation("One standard deviation")
        self.play(FadeIn(high_ends), FadeIn(low_ends), swap(outcome, spread, run_time=0.92),
                  run_time=0.93)
        self.at("about two points")
        sd = chart_annotation("One standard deviation · about 2 points", BLUE, 33)
        self.play(swap(spread, sd, run_time=0.85))
        self.at("Researchers still debate")
        self.play(FadeOut(VGroup(plot, heading, rows, tracks, high, low, high_bar, low_bar,
                                  high_ends, low_ends, sd)), run_time=0.39)
        pages, prompts, kinds, low_strip = essay_pair()
        for page in pages:
            page.stretch(0.90, 1, about_point=page.get_top())
        high_strip = instruction(2.69).stretch(0.60, 0)
        self.play(FadeIn(pages), FadeIn(low_strip), FadeIn(high_strip), run_time=0.60)
        self.play(FadeIn(prompts), FadeIn(kinds), run_time=0.37)
        self.at("the two -choice")
        self.play(FadeIn(label("How different was choice?", 0, -2.60, TEXT, 34)),
                  run_time=0.70)
        self.finish()


def track_mark(x0, x1, y=-2.56):
    return DashedLine(p(x0, y), p(x1, y + 0.06), color=TEAL, stroke_width=3,
                      dash_length=0.21, dashed_ratio=0.54)


def signed_campus(heading="Bike pledge"):
    return (campus(), *pledge(heading))


class S10SelfPerception(SpokenScene):
    def construct(self):
        lot, page, heading, lines, signature = signed_campus()
        rider = bicycle(x=0.78, ridden=True)
        self.add(lot, page, lines, signature, rider)
        self.at("A bike pledge")
        self.play(FadeIn(heading), run_time=0.64)
        self.play(FadeIn(card(2.68, 2.32, 4.63, 1.22)), run_time=1.06)
        self.at("unsure about biking")
        self.play(roll(rider, 0.43), run_time=1.38)
        self.at("seeing yourself choose")
        track = track_mark(1.12, 2.56)
        self.play(roll(rider, 1.55), Create(track), run_time=1.76)
        self.at("clarify how you feel")
        gaze = DashedLine(p(2.83, 0.94), p(1.12, -2.41), color=GOLD,
                          stroke_width=3, dash_length=0.13)
        self.play(Transform(rider.face, rider.face.copy().flip(UP)), Create(gaze),
                  run_time=0.96)
        self.at("self -perception")
        name = label("Self-perception", 2.68, 3.34, TEXT, 33)
        self.play(FadeIn(name), FadeOut(gaze), run_time=0.77)
        self.at("infer your view")
        words = label("Biking matters to me", 2.68, 2.32, GOLD, 29)
        self.play(FadeIn(words), roll(rider, 0.66), run_time=1.80)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        lot, page, heading, lines, signature = signed_campus()
        rider = bicycle(x=0.78, ridden=True)
        self.add(lot, page, heading, lines, signature, rider)
        self.at("a pledge can make")
        specific = label("Bike to class", -3.61, 2.35, GOLD, 33)
        self.play(swap(heading, specific, run_time=0.82))
        self.play(roll(rider, 1.16), run_time=2.0)
        self.at("also help them see")
        track = track_mark(1.27, 2.99)
        self.play(roll(rider, 1.23), Create(track), run_time=2.42)
        self.at("To explain a change")
        campus_view = VGroup(lot, page, lines, signature, rider, specific, track)
        self.play(FadeOut(campus_view), run_time=0.32)
        open_paper = slab(11.65, 6.08, 0, 0, PAPER, r=0.12)
        tucked_paper = open_paper.copy().stretch(0.26, 0).stretch(0.22, 1).move_to(p(-3.57, 0.23))
        study_paper = tucked_paper.copy()
        self.play(Transform(study_paper, open_paper), run_time=0.84)
        plot, title, rows, tracks, high_y, low_y = ratings()
        rating_page = VGroup(plot, title, rows, tracks)
        self.add(rating_page)
        high = average_mark(plot, HIGH, high_y)
        low = average_mark(plot, LOW, low_y)
        self.at("how far the ratings")
        self.play(GrowFromCenter(high), GrowFromCenter(low), run_time=0.39)
        self.at("moved", lead=-0.44)
        self.remove(rating_page, high, low)
        self.play(Transform(study_paper, tucked_paper), run_time=0.42)
        self.remove(study_paper)
        self.add(campus_view)
        self.finish()


class S12End(EndCard):
    LINE = "When actions shift beliefs, test what drove the change."
