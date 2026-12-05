"""Signals, Settings and Social Ties, staged on one rainy campus block.

Gold: the applicant. Blue: audiences and settings. Teal: social ties and
support. Coral is reserved for costs (the dying side of the odds definition).
"""

import os

from bp_parts import *

WALL = "#28445A"
GLASS = "#345873"
NIGHT_GLASS = "#20374F"
PAVEMENT = "#425365"
STREET = "#202C3A"
AWNING = "#182939"
WOOD = "#73675E"
HAIR = "#202A38"
SKIN = "#F0C1A0"
MAYA_SKIN = "#BC7E66"
ROWAN_SKIN = "#E4AE89"
CORAL = "#FFACA4"

INSIDE = -1.90
INTERVIEWER = -4.92
OUTSIDE = 1.74
FRIEND = 5.00
ASK = "Which face seems more likable?"


def xy(x, y):
    return np.array([x, y, 0.0])


def rect(w, h, x, y, color, r=0):
    if r:
        shape = RoundedRectangle(width=w, height=h, corner_radius=r)
    else:
        shape = Rectangle(width=w, height=h)
    return shape.set_stroke(width=0).set_fill(color, 1).move_to(xy(x, y))


def oval(w, h, x, y, color):
    return Ellipse(width=w, height=h, stroke_width=0, fill_color=color, fill_opacity=1).move_to(xy(x, y))


def shape(points, color):
    return Polygon(*(xy(x, y) for x, y in points), stroke_width=0, fill_color=color, fill_opacity=1)


def line(a, b, color, width):
    return Line(xy(*a), xy(*b), stroke_width=width, color=color).set_cap_style(CapStyleType.ROUND)


def arc(a, b, turn, color, width):
    return ArcBetweenPoints(xy(*a), xy(*b), angle=turn, stroke_width=width,
                            color=color).set_cap_style(CapStyleType.ROUND)


def street_shell(window, lower_y=-2.76):
    """Architecture and curb, both shared by the interview block and the adjacent shelter."""
    pavement = VGroup(
        rect(13.42, 0.74, 0, lower_y - 0.12, PAVEMENT),
        rect(13.42, 0.11, 0, lower_y - 0.48, "#718497"),
        rect(13.42, 0.50, 0, lower_y - 0.80, STREET, 0.10),
    )
    return VGroup(window, pavement)


def block(view="wide", room_light=GLASS):
    """The campus façade, with closer views of the sidewalk and the same blue glass."""
    if view == "shelter":
        façade = VGroup(
            rect(13.42, 5.77, 0, 0.25, WALL, 0.16),
            rect(11.80, 4.93, 0, 0.20, GLASS, 0.14),
            rect(11.80, 0.42, 0, -2.06, NIGHT_GLASS, 0.10),
            rect(12.66, 0.28, 0, 2.84, AWNING, 0.11),
        )
    else:
        door_x = -5.55 if view == "sidewalk" else 0.55
        exterior_glass = GLASS if view == "front_stage" else NIGHT_GLASS
        façade = VGroup(
            rect(13.42, 5.77, 0, 0.22, WALL, 0.16),
            rect(12.93, 4.96, 0, 0.24, exterior_glass, 0.10),
            rect(6.47, 4.96, -3.23, 0.24, room_light, 0.10),
            rect(1.48, 5.12, door_x, 0.12, "#426A84", 0.06),
            rect(0.12, 5.19, door_x - 0.80, 0.10, BLUE),
            rect(0.19, 5.19, door_x + 0.80, 0.10, "#607F96"),
            rect(0.08, 0.53, door_x + 0.48, -0.40, BLUE, 0.03),
            rect(13.42, 0.34, 0, 2.94, AWNING, 0.10),
        )
    return street_shell(façade).set_z_index(-5)


def wet_glass():
    """Raindrops run down the pane during the doorway shots."""
    drops = VGroup(*(line((x, 0), (x - 0.03, 0.24), BLUE, 2).set_z_index(-3)
                     for x in (0.02, 0.30, 0.67, 0.88, 1.15, 3.0, 3.75, 4.55, 5.65, 6.05)))

    def flow(group, dt):
        group.clock += dt
        for i, drop in enumerate(group):
            f = (0.39 * i + group.clock * (0.25 + 0.03 * (i % 3))) % 1
            drop.set_y(2.60 - 4.83 * f)
            drop.set_stroke(opacity=0.55 * min(1, 8 * f, 8 * (1 - f)))

    drops.clock = 0
    flow(drops, 0)
    drops.add_updater(flow)
    return drops


def portrait(color, skin=SKIN, hair="part", face=1, pose="upright", expression="neutral",
             hand="rest", height=4.76, x=0, base=-2.72):
    """Waist-up actor, with separate shoulders, head and hand for readable pose changes."""
    relaxed = pose == "relaxed"
    lower = 0.43 if relaxed else 0
    lean = 0.36 if relaxed else 0
    coat_shadow = interpolate_color(ManimColor(color), ManimColor(BG), 0.29)
    body = shape([(-1.16, 0), (-1.19, 0.96), (-0.95 + lean, 1.63 - lower),
                  (-0.43 + lean, 1.91 - lower), (0.46 + lean, 1.88 - lower),
                  (1.01 + lean, 1.52 - lower), (1.25, 0.87), (1.17, 0)], color)
    inset = shape([(-0.37 + lean, 1.9 - lower), (0.38 + lean, 1.9 - lower),
                   (0.09 + lean, 1.29 - lower), (-0.10 + lean, 1.30 - lower)], coat_shadow)
    seam = line((lean, 1.29 - lower), (0.03, 0.05), coat_shadow, 3.5)
    pocket = line((-0.84, 0.68), (-0.49, 0.78), coat_shadow, 3)
    neck = rect(0.54, 0.57, lean, 1.89 - lower, skin, 0.12)
    ear = oval(0.27, 0.39, -0.63 + lean, 2.47 - lower, skin)
    head = oval(1.39, 1.61, lean, 2.58 - lower, skin)
    if hair == "round":
        hairline = VGroup(oval(1.47, 0.83, -0.08 + lean, 3.02 - lower, HAIR),
                          oval(0.51, 0.70, -0.53 + lean, 2.70 - lower, HAIR))
    elif hair == "sweep":
        hairline = VGroup(oval(1.41, 0.73, lean, 3.10 - lower, HAIR),
                          oval(0.61, 0.55, -0.48 + lean, 2.90 - lower, HAIR))
    else:
        hairline = VGroup(oval(1.43, 0.69, -0.03 + lean, 3.10 - lower, HAIR),
                          shape([(-0.71 + lean, 2.97 - lower), (-0.57 + lean, 2.59 - lower),
                                 (-0.41 + lean, 2.90 - lower), (0.46 + lean, 3.20 - lower)], HAIR))
    eyes = VGroup(*(oval(0.092, 0.12, a + lean, 2.63 - lower, HAIR) for a in (-0.15, 0.41)))
    brows = VGroup(*(arc((a - 0.10 + lean, 2.82 - lower), (a + 0.09 + lean, 2.82 - lower),
                        -0.35, HAIR, 1.7) for a in (-0.15, 0.41)))
    nose = arc((0.15 + lean, 2.60 - lower), (0.24 + lean, 2.36 - lower), -0.34, "#9A6555", 1.8)
    lip_y = 2.23 - lower
    if expression == "laugh":
        mouth = oval(0.36, 0.21, 0.19 + lean, lip_y, "#5B3639")
    else:
        turn = 0.80 if expression == "smile" else 0.08
        mouth = arc((0.01 + lean, lip_y), (0.34 + lean, lip_y), turn, "#70433E", 2.8)
    hand_at = {"rest": (0.75, 0.52), "pocket": (-0.52, 0.67), "formal": (1.18, 1.41),
               "open": (1.38, 1.06), "lapel": (0.32, 1.42)}[hand]
    sleeve = arc((0.80 + lean, 1.27 - lower), hand_at, 0.44, coat_shadow, 12)
    palm = oval(0.27, 0.37, *hand_at, skin).rotate(-0.42)
    figure = VGroup(neck, body, inset, seam, pocket, ear, head, hairline, eyes, brows, nose, mouth, sleeve, palm)
    if face < 0:
        figure.flip(UP, about_point=ORIGIN)
    # Scale against the same waist-to-crown reference for every pose.
    return figure.scale(height / 3.45, about_point=ORIGIN).shift(xy(x, base))


def applicant(x=INSIDE, **kwargs):
    return portrait(GOLD, x=x, **kwargs)


def interview_applicant(**kwargs):
    return applicant(face=-1, **kwargs)


def interviewer(**kwargs):
    return portrait(BLUE, "#D9A286", "round", x=INTERVIEWER, height=4.10, base=-2.40, **kwargs)


def classmate(x, other=False, **kwargs):
    skin = ROWAN_SKIN if other else MAYA_SKIN
    hair = "round" if other else "sweep"
    color = "#5988A0" if other else TEAL
    return portrait(color, skin, hair, x=x, **kwargs)


def desk():
    return VGroup(
        rect(5.52, 0.82, -3.70, -2.32, "#514C4B", 0.07),
        rect(5.75, 0.22, -3.70, -1.85, WOOD, 0.07),
        shape([(-4.00, -1.81), (-3.13, -1.81), (-2.95, -1.68), (-3.82, -1.68)], TEXT),
    )


def friend_outside(**kwargs):
    return classmate(FRIEND, face=-1, height=3.85, **kwargs)


def exchange(x, y, color, informal=False):
    """A wordless speech bubble, with level or lilting rhythm."""
    bubble = oval(1.08, 0.60, x, y, AWNING)
    tail = shape([(x + 0.13, y - 0.23), (x + 0.37, y - 0.18), (x + 0.39, y - 0.39)], AWNING)
    pattern = (0.13, 0.31, 0.39, 0.21) if informal else (0.17, 0.24, 0.24, 0.17)
    marks = VGroup(*(line((x - 0.29 + i * 0.19, y - h / 2),
                          (x - 0.29 + i * 0.19, y + h / 2), color, 3.5)
                     for i, h in enumerate(pattern)))
    return VGroup(bubble, tail, marks)


def sidewalk_pair():
    """Final positions of the conversation, carried through similarity and support."""
    gold = applicant(-2.55, height=4.55, pose="relaxed", expression="smile")
    teal = classmate(2.55, height=4.55, face=-1, expression="smile")
    return gold, teal


def prediction():
    return (classmate(-2.56, height=4.60, base=-2.64),
            classmate(2.56, other=True, height=4.60, base=-2.64),
            question_card(ASK, y=2.73, color=TEXT, size=40).shift(RIGHT * 0.5))


def encounter_tally(x, count, color):
    text = f"{count} encounter" if count == 1 else f"{count} encounters"
    label = T(text, size=30, color=BG).move_to(xy(x, 2.40))
    return VGroup(rect(label.width + 0.48, 0.62, x, 2.40, color, 0.12), label)


def response(mark_x, mark_y):
    card = rect(1.22, 0.85, mark_x, mark_y, TEXT, 0.10)
    rules = VGroup(line((mark_x - 0.36, mark_y + 0.13), (mark_x - 0.08, mark_y + 0.13), WALL, 3),
                   line((mark_x - 0.36, mark_y - 0.13), (mark_x - 0.16, mark_y - 0.13), WALL, 3))
    tick = VGroup(line((mark_x + 0.04, mark_y - 0.02), (mark_x + 0.18, mark_y - 0.15), WALL, 4),
                  line((mark_x + 0.18, mark_y - 0.15), (mark_x + 0.43, mark_y + 0.14), WALL, 4))
    return VGroup(card, rules), tick


def connection(left, right, y=-1.35, dotted=False):
    args = (xy(left, y), xy(right, y))
    if dotted:
        return DashedLine(*args, color=TEAL, stroke_width=5, dash_length=0.14)
    return line((left, y), (right, y), TEAL, 5)


def familiarity_tie():
    color = interpolate_color(ManimColor(TEAL), ManimColor(TEXT), 0.35)
    return line((-1.10, 0.18), (1.33, 0.18), color, 43)


def car(x, opened=False):
    """The curbside hatchback and its near-side passenger door."""
    tires = VGroup(*(oval(0.79, 0.79, a, -2.84, HAIR) for a in (-1.76, 1.66)))
    hubs = VGroup(*(oval(0.36, 0.36, a, -2.84, GREY) for a in (-1.76, 1.66)))
    roof = shape([(-2.29, -2.10), (-1.51, -1.01), (0.98, -1.01), (1.96, -1.99)], "#638C9E")
    glass = shape([(-1.91, -2.02), (-1.36, -1.25), (0.87, -1.25), (1.55, -2.02)], NIGHT_GLASS)
    base = rect(5.25, 0.93, 0, -2.35, "#638C9E", 0.27)
    bumper = rect(5.08, 0.18, 0, -2.69, "#374D62", 0.08)
    headlight = rect(0.44, 0.25, 2.40, -2.20, TEXT, 0.08)
    door = VGroup(rect(1.84, 0.62, -0.2, -2.22, "#83A5B2", 0.09),
                  rect(1.76, 0.64, -0.2, -1.61, NIGHT_GLASS, 0.09),
                  rect(0.31, 0.09, 0.38, -2.09, TEXT, 0.035))
    if opened:
        door.stretch(0.72, 0, about_point=xy(-1.1, -2.2)).rotate(-0.31, about_point=xy(-1.10, -2.2))
    return VGroup(roof, base, glass, bumper, tires, hubs, headlight, door).shift(RIGHT * x)


def occupied_car(x):
    return VGroup(car(x), oval(0.28, 0.32, x - 0.67, -1.53, GOLD),
                  oval(0.28, 0.32, x + 0.70, -1.53, TEAL))


def person_symbol(x, color):
    return VGroup(oval(0.55, 0.55, x, 0.33, color),
                  rect(0.73, 0.53, x, -0.25, color, 0.21))


def study_marker(x, y, color, linked=False, scale=1):
    people = VGroup(*(person_symbol(dx, color) for dx in (-0.43, 0.43)))
    if linked:
        people.add(line((-0.12, -0.15), (0.12, -0.15), color, 4))
    return people.scale(scale).move_to(xy(x, y))


def cohorts():
    return (study_marker(-3.76, 1.42, TEAL, linked=True, scale=1.32),
            study_marker(3.76, 1.42, BLUE, scale=1.32))


def shelter_tag():
    return scope_tag(size=28, color=TEXT).move_to(xy(4.90, -2.45))


def metric(text, x=0, y=2.59, size=34, color=TEXT):
    return fit_text(text, max_w=10.4, size=size, min_size=28, color=color).move_to(xy(x, y))


def odds_heading():
    backing = rect(3.76, 0.83, 0, 2.11, BG, 0.12)
    return VGroup(backing, metric("Odds ratio", y=2.11, size=39))


class S00Doorway(SpokenScene):
    def construct(self):
        gold = interview_applicant(pose="relaxed")
        blue = interviewer()
        teal = friend_outside()
        table = desk()
        self.add(block(), wet_glass(), blue, gold, table, teal)
        self.at("one doorway")
        self.play(Transform(gold, interview_applicant()), run_time=1.68)
        self.at("job applicant")
        # A closer two-shot makes the applicant's upright pose and hand visible.
        self.remove(gold, blue, table, teal)
        gold = applicant(-0.84, face=-1, height=5.37)
        blue = portrait(BLUE, "#D9A286", "round", x=-4.65, height=4.62, base=-2.40)
        near_desk = desk().shift(RIGHT * 0.65)
        self.add(blue, gold, near_desk)
        self.play(Transform(blue, portrait(BLUE, "#D9A286", "round", x=-4.65,
                                          height=4.62, base=-2.40, hand="open")), run_time=1.10)
        self.at("speaks formally")
        voice = exchange(-2.79, 2.16, BLUE)
        self.play(Transform(gold, applicant(-0.84, face=-1, height=5.37, hand="formal")),
                  FadeIn(voice), run_time=1.68)
        self.at("Outside")
        self.remove(voice, gold, blue, near_desk)
        gold = applicant(-0.65)
        self.add(interviewer(hand="open"), table, teal, gold)
        self.play(Transform(gold, applicant(OUTSIDE, pose="relaxed")), run_time=1.65)
        self.at("laughs with")
        laugh = exchange(3.74, 1.74, GOLD, informal=True)
        self.play(Transform(gold, applicant(OUTSIDE, pose="relaxed", expression="laugh", hand="open")),
                  Transform(teal, friend_outside(expression="smile", hand="open")), FadeIn(laugh),
                  run_time=1.55)
        self.at("Watch how")
        self.remove(gold, teal, laugh)
        gold = applicant(1.48, height=5.36, pose="relaxed", expression="laugh", hand="open")
        teal = classmate(5.03, height=4.65, face=-1, expression="smile")
        self.add(teal, gold)
        self.play(Transform(gold, applicant(1.48, height=5.36, pose="relaxed",
                                           expression="smile", hand="pocket")), run_time=2.45)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Interpersonal Behavior, Self-Presentation and Social Biology"
    TITLE = "Signals, Settings and Social Ties"

    def construct(self):
        gold = applicant(OUTSIDE, pose="relaxed", expression="smile", hand="open")
        self.add(block(), wet_glass(), interviewer(hand="open"), gold, desk(), friend_outside(expression="smile"))
        plate = rect(12.40, 1.04, 0, 2.46, AWNING, 0.15).set_z_index(2)
        title = fit_text(self.TITLE, max_w=11.72, size=54, min_size=40, font=TITLE_FONT).move_to(plate)
        title.set_z_index(3)
        lesson = fit_text(self.LESSON, max_w=11.72, size=28, min_size=28).move_to(xy(0, 3.28))
        self.add(plate, title, lesson)
        self.play(Transform(gold, applicant(OUTSIDE, pose="relaxed", expression="smile", hand="pocket")),
                  run_time=self.beat(0.70))
        self.wait(self.beat(0.30))


class S02FrontAndBack(SpokenScene):
    def construct(self):
        glass = block()
        gold = interview_applicant(pose="relaxed", hand="lapel")
        blue = interviewer()
        impression = metric("Impression management", x=-3.55, y=2.34, size=34)
        self.add(glass, blue, gold, desk(), impression)
        self.at("Adjusting what", lead=0)
        self.play(Transform(gold, interview_applicant(hand="lapel")), run_time=1.60)
        self.at("steer their impressions")
        lit_room = block(room_light="#426882")
        self.play(Transform(blue, interviewer(hand="open")), Transform(glass, lit_room), run_time=1.30)
        self.at("impression management")
        self.play(Transform(gold, applicant(-2.24, face=-1, height=4.52, hand="formal",
                                           expression="smile")), run_time=1.60)
        self.at("Think of a theater", lead=0.35)
        self.play(FadeOut(impression), run_time=0.30)
        self.at("front stage", lead=0.24)
        front = metric("Front stage", x=-3.28, y=2.36, size=42)
        stage = block("front_stage", room_light="#466C88")
        self.play(Transform(glass, stage), FadeIn(front), run_time=0.60)
        self.at("guide how you act")
        self.play(Transform(gold, applicant(-1.60, face=-1, height=5.05,
                                           hand="formal", expression="smile")),
                  Transform(blue, interviewer()), run_time=2.60)
        self.at("Backstage", lead=0.40)
        self.play(FadeOut(front), FadeOut(blue), Transform(glass, block()),
                  gold.animate.shift(RIGHT * 1.63), run_time=0.67)
        self.remove(gold)
        gold = applicant(0.08, height=5.05, hand="lapel")
        self.add(gold)
        self.play(Transform(gold, applicant(2.45, pose="relaxed", hand="lapel")), run_time=0.80)
        back = metric("Backstage", x=2.68, y=2.34, size=41)
        self.play(FadeIn(back), run_time=0.60)
        self.at("you can prepare")
        self.play(Transform(gold, applicant(2.45, pose="relaxed", hand="pocket")), run_time=1.96)
        self.finish()


class S03DisplayRules(SpokenScene):
    def construct(self):
        gold = interview_applicant(hand="formal")
        blue = interviewer(hand="open")
        table = desk()
        glass = block()
        self.add(glass, blue, gold, table)
        self.at("audience reads")
        words = exchange(-3.27, 1.92, BLUE)
        self.play(FadeIn(words), run_time=0.77)
        self.at("tone posture")
        self.play(FadeOut(words), Transform(gold, applicant(-0.75, height=5.22, face=-1)),
                  FadeOut(table), run_time=1.18)
        self.at("facial movements")
        self.play(Transform(gold, applicant(-0.75, height=5.22, face=-1, expression="smile")), run_time=1.30)
        self.at("Culture shapes expression")
        self.play(Transform(gold, applicant(0.55, height=5.56, face=-1, expression="smile")),
                  Transform(blue, interviewer()), run_time=1.30)
        self.at("display rules")
        label = metric("Display rules", x=4.10, y=1.94, size=40)
        self.play(FadeIn(label), run_time=0.72)
        self.at("which feelings to show")
        smile = VGroup(*gold[5:12]).copy().scale(1.81).move_to(xy(-0.56, -0.10))
        expressive = applicant(0.55, height=5.56, face=-1, expression="laugh")
        laugh_face = VGroup(*expressive[5:12]).scale(1.81).move_to(smile)
        self.remove(gold)
        self.add(laugh_face)
        self.at("tone down")
        self.play(Transform(laugh_face, smile), run_time=1.45)
        self.at("A polite smile")
        face = laugh_face
        self.play(FadeOut(label), FadeOut(blue), face.animate.move_to(xy(-0.95, -0.10)).scale(1.10),
                  run_time=1.78)
        self.at("A face alone")
        q = T("?", size=116, color=TEXT).move_to(xy(3.0, 0.24))
        blank_glass = rect(13.42, 6.50, 0, 0, NIGHT_GLASS, 0.17).set_z_index(-5)
        self.play(FadeOut(glass), FadeIn(blank_glass), FadeIn(q),
                  face.animate.scale(1.18), run_time=2.45)
        self.finish()


class S04PredictContact(SpokenScene):
    def construct(self):
        gold = applicant(-4.80, pose="relaxed", height=4.30)
        self.add(block("sidewalk"), gold)
        self.at("a shared route")
        self.play(gold.animate.shift(RIGHT * 0.98), run_time=2.45, rate_func=linear)
        self.at("Imagine two unfamiliar")
        first = classmate(1.95, height=3.12, base=-2.21, face=-1)
        second = classmate(4.85, other=True, height=3.12, base=-2.21, face=-1)
        self.remove(gold)
        self.add(first, second, gold)
        self.at("You pass one")
        self.play(first.animate.shift(LEFT * 7.04), run_time=1.45, rate_func=linear)
        self.at("on the way")
        a, b, question = prediction()
        left = a.copy().scale(0.80, about_point=xy(-2.56, -2.64))
        right = b.copy().scale(0.80, about_point=xy(2.56, -2.64))
        self.remove(gold, first, second)
        self.add(left, right)
        repeats = encounter_tally(-2.56, 3, TEAL)
        once = encounter_tally(2.56, 1, BLUE)
        self.play(FadeIn(repeats), run_time=0.62)
        self.at("ordinary encounters")
        self.play(FadeIn(once), run_time=0.55)
        self.at("nothing especially good")
        self.play(FadeOut(repeats), FadeOut(once), run_time=0.45)
        self.at("Which face might")
        self.play(FadeIn(question), Transform(left, a), Transform(right, b), run_time=2.64, rate_func=linear)
        self.finish()


class S05Think(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(block("sidewalk"), *prediction())
        self.wait(float(os.environ["KX_DURATION"]))


class S06Familiarity(SpokenScene):
    def construct(self):
        glass = block("sidewalk")
        familiar, other, _ = prediction()
        repeats = encounter_tally(-2.56, 3, TEAL)
        once = encounter_tally(2.56, 1, BLUE)
        self.at("The face you", lead=0)
        self.add(glass, familiar, other, repeats, once)
        self.at("may feel more")
        dimmed = other.copy()
        for part in dimmed.family_members_with_points():
            part.set_fill(interpolate_color(part.get_fill_color(), ManimColor(NIGHT_GLASS), 0.48))
            part.set_stroke(interpolate_color(part.get_stroke_color(), ManimColor(NIGHT_GLASS), 0.48))
        heart = T("♥", size=50, color=TEAL).move_to(xy(-0.98, 0.98))
        self.play(Transform(other, dimmed), FadeIn(heart, scale=0.82), run_time=0.62)
        self.at("those encounters are neutral")
        neutral = metric("Neutral encounters", y=-2.88, size=32)
        neutral_plate = VGroup(rect(neutral.width + 0.48, 0.54, 0, -2.88, AWNING, 0.12), neutral)
        self.play(FadeIn(neutral_plate), run_time=0.42)
        self.at("mere exposure effect")
        name = metric("Mere exposure", size=39, y=-2.88)
        name_plate = VGroup(rect(name.width + 0.48, 0.54, 0, -2.88, BG, 0.12), name)
        self.play(swap(neutral_plate, name_plate, run_time=0.54))
        self.at("The social setting")
        self.remove(familiar, other, heart, repeats, once, name_plate)
        self.add(*sidewalk_pair())
        self.at("which ties they form")
        tie = familiarity_tie()
        self.play(Create(tie), run_time=3.92, rate_func=linear)
        self.finish()


class S07Similarity(SpokenScene):
    def construct(self):
        gold, teal = sidewalk_pair()
        tie = familiarity_tie()
        self.add(block("sidewalk"), gold, teal, tie)
        self.at("get acquainted")
        self.play(Transform(gold, applicant(-2.16, height=4.55, pose="relaxed", expression="smile",
                                            hand="open")), FadeOut(tie), run_time=2.48)
        self.at("Researchers measure")
        left, mark_left = response(-1.06, -0.91)
        right, mark_right = response(1.06, -0.91)
        self.play(Transform(gold, applicant(-2.55, height=4.55, pose="relaxed", expression="smile",
                                            hand="open")),
                  FadeIn(left, shift=UP * 0.24), FadeIn(right, shift=UP * 0.24), run_time=0.85)
        self.at("actual similarity")
        actual = metric("Actual similarity", size=39)
        self.play(FadeIn(actual), run_time=0.64)
        self.at("comparing answers")
        self.play(LaggedStart(Create(mark_left), Create(mark_right), lag_ratio=0.7), run_time=1.12)
        self.play(VGroup(left, mark_left).animate.shift(xy(0.27, 2.45)),
                  VGroup(right, mark_right).animate.shift(xy(-0.27, 2.45)), run_time=1.64)
        thought = VGroup(oval(4.18, 1.68, -0.04, 1.46, AWNING),
                         oval(0.27, 0.21, -1.79, 0.76, AWNING),
                         oval(0.16, 0.13, -2.02, 0.54, AWNING))
        inner_gold = person_symbol(0, GOLD).scale(0.77).move_to(xy(-0.89, 1.57))
        inner_teal = person_symbol(0, TEAL).scale(0.77).move_to(xy(0.79, 1.57))
        self.at("gives independently", lead=-1.09)
        self.play(FadeOut(VGroup(left, right, mark_left, mark_right, actual)), run_time=0.41)
        self.play(FadeIn(VGroup(thought, inner_gold, inner_teal)), run_time=0.66)
        self.at("Perceived similarity")
        perceived = metric("Perceived similarity", size=39)
        self.play(FadeIn(perceived), run_time=0.68)
        self.at("one person thinks")
        _, left_mark = response(-0.89, 1.48)
        left_mark.scale(0.80).move_to(xy(-0.89, 0.97)).set_color(TEXT)
        right_mark = left_mark.copy().set_x(0.79)
        self.play(Create(left_mark), Create(right_mark), run_time=1.03)
        self.at("Feeling alike")
        link = connection(-0.64, 0.83)
        self.play(FadeOut(VGroup(thought, inner_gold, inner_teal, left_mark, right_mark, perceived)),
                  Transform(gold, sidewalk_pair()[0]), Create(link), run_time=1.85)
        self.finish()


class S08Support(SpokenScene):
    def construct(self):
        gold, teal = sidewalk_pair()
        tie = connection(-0.64, 0.83)
        self.add(block("sidewalk"), gold, teal, tie)
        self.at("tie can also")
        self.play(FadeOut(tie), Transform(gold, applicant(-0.22, height=4.68)),
                  Transform(teal, classmate(4.47, face=-1, height=4.16, expression="smile")),
                  run_time=2.35)
        self.at("Social support includes")
        neighbor = portrait(TEAL, ROWAN_SKIN, "round", x=-4.46, height=4.64,
                            expression="smile", hand="formal")
        self.add(neighbor)
        self.at("relationships you have")
        left = connection(-3.00, -1.86)
        right = connection(1.52, 2.90)
        self.play(Create(left), Create(right),
                  Transform(teal, classmate(4.38, face=-1, height=4.64, expression="smile",
                                            hand="formal")), run_time=2.10)
        self.at("Structural measures count")
        structural = metric("Structural: ties and roles", y=2.40, size=38)
        self.play(FadeIn(structural), run_time=0.65)
        self.at("ties or social roles")
        self.play(LaggedStart(left.animate.set_stroke(width=10), right.animate.set_stroke(width=10),
                              lag_ratio=0.38),
                  Transform(gold, applicant(-0.22, height=4.94, expression="smile")),
                  run_time=1.90)
        self.at("Functional measures", lead=0)
        self.remove(neighbor, left, right, gold, teal, structural)
        gold = applicant(-4.53, height=4.30, pose="relaxed")
        teal = classmate(4.38, height=3.72, face=-1, hand="open")
        self.add(gold, teal)
        hatchback = car(0)
        functional = metric("Functional: help", y=2.40, size=38)
        self.at("ask about help")
        self.play(FadeIn(hatchback), FadeIn(functional), run_time=0.62)
        self.at("a friend can drive")
        self.play(Transform(hatchback, car(0, opened=True)), gold.animate.shift(RIGHT * 0.20),
                  run_time=0.98)
        self.remove(hatchback, gold, teal)
        departing = occupied_car(0)
        self.add(departing)
        self.play(departing.animate.shift(RIGHT * 1.70), run_time=1.04, rate_func=linear)
        self.finish()


class S09SurvivalOdds(SpokenScene):
    def construct(self):
        street = block("sidewalk")
        hatchback = occupied_car(1.70)
        self.add(street, hatchback)
        self.at("Researchers pooled studies", lead=0)
        self.play(hatchback.animate.shift(RIGHT * 1.05), run_time=0.67, rate_func=linear)
        self.at("pooled studies", lead=0)
        self.remove(street, hatchback)
        self.add(block("shelter"))
        pooled = metric("Pooled studies", size=38, y=2.48)
        self.play(FadeIn(pooled), run_time=0.38)
        stronger, comparison = cohorts()
        schematic = shelter_tag()
        self.at("measured relationships")
        self.play(FadeIn(stronger), FadeIn(comparison), FadeIn(schematic), run_time=0.78)
        self.at("followed people over time", lead=0.96)
        follow_up = metric("Follow-up over time", y=-0.79, size=34)
        timeline = Arrow(xy(-4.58, -1.38), xy(4.58, -1.38), buff=0, color=BLUE,
                         stroke_width=4, max_tip_length_to_length_ratio=0.034)
        self.play(FadeIn(follow_up), GrowArrow(timeline), run_time=1.42)
        self.at("Survival odds compare")
        self.play(FadeOut(VGroup(pooled, follow_up, timeline)), run_time=0.30)
        top = metric("Chance of surviving", y=0.22, size=39, color=TEXT)
        bottom = metric("Chance of dying", y=-1.33, size=39, color=CORAL)
        divider = line((-3.03, -0.55), (3.03, -0.55), TEXT, 4)
        self.play(stronger.animate.shift(UP * 0.54), comparison.animate.shift(UP * 0.54),
                  FadeIn(top), run_time=1.32)
        self.at("chance of dying")
        self.play(GrowFromCenter(divider), FadeIn(bottom), run_time=1.18)
        self.at("Divide survival odds")
        ties_odds = metric("Stronger ties: survival odds", y=0.22, size=38, color=TEXT)
        compare_odds = metric("Comparison: survival odds", y=-1.33, size=38, color=TEXT)
        self.play(FadeOut(top), FadeOut(bottom), run_time=0.46)
        self.play(FadeIn(ties_odds),
                  divider.animate.put_start_and_end_on(xy(-4.16, -0.55), xy(4.16, -0.55)),
                  run_time=1.48)
        self.at("the comparison group")
        self.play(FadeIn(compare_odds), run_time=1.35)
        self.at("the odds ratio")
        self.add(odds_heading())
        self.finish()


class S10SurvivalResult(SpokenScene):
    def construct(self):
        stronger, comparison = cohorts()
        stronger.shift(UP * 0.54)
        comparison.shift(UP * 0.54)
        schematic = shelter_tag()
        title = odds_heading()
        top = metric("Stronger ties: survival odds", y=0.22, size=38)
        bottom = metric("Comparison: survival odds", y=-1.33, size=38)
        divider = line((-4.16, -0.55), (4.16, -0.55), TEXT, 4)
        self.add(block("shelter"), stronger, comparison, schematic, title, top, bottom, divider)
        self.at("pooled ratio was")
        self.play(FadeOut(VGroup(top, bottom, divider)), run_time=0.55)
        ratio = M("1.50", size=97, color=TEXT).move_to(xy(0, -0.02))
        self.play(FadeIn(ratio, shift=UP * 0.30), run_time=1.10)
        self.at("means equal odds", lead=0.35)
        equal = M("1.00 = Equal odds", size=36).move_to(xy(0, -1.63))
        self.play(FadeIn(equal), ratio.animate.shift(UP * 0.23), run_time=0.94)
        self.at("Subtract 1 from")
        subtract = M("(1.50 − 1.00)", size=51).move_to(xy(-2.58, -0.32))
        self.play(FadeOut(equal), FadeOut(ratio), run_time=0.44)
        self.play(FadeIn(subtract, shift=RIGHT * 0.31), run_time=1.45)
        self.at("then multiply by")
        multiply = M("× 100", size=51).move_to(xy(1.50, -0.32))
        self.play(FadeIn(multiply, shift=LEFT * 0.06), run_time=1.23)
        self.at("That's 50")
        result = M("= 50%", size=54, color=TEAL).move_to(xy(4.36, -0.32))
        self.play(FadeIn(result, shift=RIGHT * 0.25), run_time=0.98)
        self.at("higher survival odds")
        interpretation = metric("Higher survival odds", y=-1.48, size=40)
        self.play(FadeIn(interpretation), run_time=0.65)
        self.at("with stronger ties")
        self.play(stronger.animate.shift(DOWN * 0.34), run_time=1.29)
        self.at("Other factors could")
        self.play(FadeOut(VGroup(title, subtract, multiply, result, interpretation)), run_time=0.62)
        observed = metric("Observed link", y=-0.23, size=42)
        strength = metric("Tie strength", x=-3.76, y=0.60, size=30)
        survival = metric("Survival odds", x=3.76, y=0.60, size=30)
        dotted = connection(-1.99, 1.99, y=0.60, dotted=True)
        self.play(comparison.animate.shift(DOWN * 0.34), FadeIn(strength), FadeIn(survival), run_time=0.98)
        self.at("observed existing relationships")
        self.play(Create(dotted), FadeIn(observed, shift=UP * 0.25), run_time=1.38)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        glass = block()
        gold = interview_applicant(pose="relaxed")
        blue = interviewer()
        table = desk()
        self.add(glass, wet_glass(), blue, gold, table)
        self.at("Back at the doorway")
        self.play(Transform(blue, interviewer(hand="open")), run_time=1.67)
        self.at("gives the applicant")
        self.play(Transform(gold, interview_applicant(hand="formal", expression="smile")), run_time=2.42)
        self.at("On the sidewalk")
        peer = classmate(5.11, face=-1, height=4.36)
        self.play(gold.animate.shift(RIGHT * 1.86), FadeIn(peer, shift=LEFT * 0.36), run_time=0.71)
        self.remove(gold)
        gold = applicant(-0.04, hand="formal", expression="smile")
        self.add(gold)
        self.play(Transform(gold, applicant(1.66, height=4.58, pose="relaxed")), run_time=1.12)
        self.at("the same route")
        self.play(Transform(peer, classmate(5.00, face=-1, height=4.36, expression="smile")),
                  Transform(gold, applicant(1.66, height=4.58, pose="relaxed", expression="smile")),
                  run_time=2.28)
        self.at("who's there")
        self.clear()
        gold, teal = sidewalk_pair()
        self.add(block("sidewalk"), gold, teal)
        tie = connection(-0.64, 0.83)
        self.play(Create(tie), Transform(gold, applicant(-2.55, height=4.55, pose="relaxed",
                                                         expression="smile", hand="open")),
                  run_time=2.40)
        self.finish()


class SEnd(EndCard):
    LINE = "Social settings shape what we show and whom we grow close to."
