"""How Chemical Signals Shape Stress.

Color map: teal for nerve paths and synaptic messages, amber for hormones and
bodily stress responses, ivory for cue cards, type and drug tokens. Charcoal
and muted stage colors are scenery. Violet is reserved for gene regulation.
"""

from bp_parts import *


IVORY = "#F7E8CF"
AMBER = YELLOW
PAPER_INK = "#524738"
STAGE = "#303849"
WOOD = "#41495B"
SUIT = "#53637B"
SKIN = "#C08F7D"
HAIR = "#44333D"
CELL = "#346267"
VESSEL = "#62414A"
ADRENAL = "#966345"
FILTER = "#B78858"


def pt(x, y):
    return np.array((x, y, 0.0))


def shape(points, fill, edge=None, width=3):
    """An illustrated silhouette defined by its outline."""
    outline = VMobject()
    outline.set_points_smoothly([pt(*p) for p in (*points, points[0])])
    return outline.set_fill(fill, opacity=1).set_stroke(edge or fill, width if edge else 0)


def path(*points):
    return VMobject().set_points_smoothly([pt(*p) for p in points])


def token(x, y, color, radius=0.16):
    return Dot(pt(x, y), radius=radius, color=color)


def trace(mob, *points, rate_func=smooth):
    """Move a signal along its route without drawing an extra line."""
    return MoveAlongPath(mob, path(*points), rate_func=rate_func)


def heading(text, color=IVORY, x=0, y=3.14, size=36):
    return T(text, size, color, weight=MEDIUM).move_to(pt(x, y))


def cue_card(width=2.25, height=1.28):
    """The physical card. Its printed bullets stay visible in both memory cases."""
    paper = RoundedRectangle(width=3.2, height=1.95, corner_radius=0.1, stroke_width=0,
                             fill_color=IVORY, fill_opacity=1)
    rows = VGroup()
    for y, length in [(0.52, 1.8), (0, 1.48), (-0.52, 1.7)]:
        dot = token(-1.14, y, PAPER_INK, 0.067)
        line = Line(pt(-0.91, y), pt(-0.91 + length, y), color=PAPER_INK, stroke_width=4)
        rows.add(VGroup(dot, line))
    card = VGroup(paper, rows)
    card.stretch_to_fit_width(width).stretch_to_fit_height(height)
    card.rows = rows
    return card


def heart_icon():
    return shape([(0, -0.64), (-0.63, -0.06), (-0.77, 0.35), (-0.44, 0.68),
                  (0, 0.46), (0.44, 0.68), (0.77, 0.35), (0.63, -0.06)], AMBER)


def grasp():
    return shape([(-0.38, -0.23), (-0.35, 0.04), (-0.18, 0.09), (0.03, 0.27),
                  (0.47, 0.39), (0.59, 0.24), (0.33, 0.11), (0.36, -0.17),
                  (0.10, -0.4), (-0.2, -0.37)], SKIN)


def speaker_stage(card_shift=ORIGIN, searching=True):
    """The podium, speaker and card share landmarks in the opening and both memory scenes."""
    pool = Ellipse(width=9.4, height=6.4, fill_color=STAGE, fill_opacity=1,
                   stroke_width=0).move_to(pt(-1.8, -0.35))
    torso = shape([(-4.12, -0.96), (-3.88, 0.88), (-3.13, 1.38), (-2.23, 1.38),
                   (-1.48, 0.76), (-1.13, -0.97), (-2.65, -1.6)], SUIT)
    neckline = Polygon(pt(-3.08, 1.28), pt(-2.30, 1.27), pt(-2.60, 0.29),
                       fill_color=IVORY, fill_opacity=0.75, stroke_width=0)
    hair = Ellipse(width=1.58, height=1.81, fill_color=HAIR, fill_opacity=1,
                   stroke_width=0).move_to(pt(-2.82, 2.02))
    face = shape([(-3.19, 1.6), (-3.27, 2.18), (-2.96, 2.58), (-2.45, 2.52),
                  (-2.25, 2.11), (-2.37, 1.62), (-2.75, 1.39)], SKIN)
    fringe = shape([(-3.45, 1.77), (-3.53, 2.38), (-3.13, 2.88), (-2.47, 2.83),
                    (-2.18, 2.46), (-2.61, 2.47), (-2.99, 2.19)], HAIR)
    eyes = VGroup(token(-2.95, 2.08, HAIR, 0.043), token(-2.48, 2.08, HAIR, 0.043))
    if searching:
        mouth = ArcBetweenPoints(pt(-2.84, 1.70), pt(-2.55, 1.70), angle=-0.5,
                                color=HAIR, stroke_width=3)
    else:
        mouth = Line(pt(-2.84, 1.70), pt(-2.55, 1.70), color=HAIR, stroke_width=3)
    person = VGroup(torso, neckline, hair, face, fringe, eyes, mouth)
    podium = VGroup(
        Polygon(pt(-4.55, -0.92), pt(-0.72, -0.92), pt(-1.08, -3.26), pt(-4.14, -3.26),
                fill_color=WOOD, fill_opacity=1, stroke_width=0),
        Polygon(pt(-4.55, -0.92), pt(-4.14, -3.26), pt(-3.68, -3.26), pt(-3.92, -0.92),
                fill_color=STAGE, fill_opacity=1, stroke_width=0),
        RoundedRectangle(width=4.13, height=0.36, corner_radius=0.09, fill_color=SUIT,
                         fill_opacity=1, stroke_width=0).move_to(pt(-2.64, -0.86)),
    )
    card = cue_card().rotate(-0.11).move_to(pt(-1.78, -0.01))
    hand = grasp().scale(0.64).move_to(pt(-2.66, -0.31))
    other_hand = grasp().scale(0.58).rotate(0.28).move_to(pt(-4.15, -0.67))
    held = VGroup(card, hand).shift(card_shift)
    stage = VGroup(pool, person, podium, other_hand)
    stage.eyes, stage.mouth, stage.grip = eyes, mouth, other_hand
    return stage, held


def assessor():
    head = Ellipse(width=1.1, height=1.28, fill_color=SUIT, fill_opacity=1,
                   stroke_width=0).move_to(pt(4.73, 0.32))
    body = shape([(3.69, -2.18), (3.84, -0.99), (4.56, -0.51), (5.17, -0.55),
                  (5.74, -1.05), (5.82, -2.18)], STAGE)
    return VGroup(body, head)


def beat_heart(scene, icon, beats, duration):
    scene.play(Succession(
        *(ScaleInPlace(icon, 1.30, rate_func=there_and_back) for _ in range(beats))
    ), run_time=duration)


class S00Hook(SpokenScene):
    def construct(self):
        self.at("why can your mind")
        desk = Polygon(pt(-5.95, -1.05), pt(3.2, -1.05), pt(2.72, -3.27), pt(-5.47, -3.27),
                       fill_color=WOOD, fill_opacity=1, stroke_width=0)
        card = cue_card(5.4, 3.4).rotate(-0.12).move_to(pt(-0.75, 0.5))
        finger = grasp().scale(1.42).move_to(pt(-3.04, 0.19))
        held = VGroup(card, finger)
        self.add(desk, held)
        self.play(Rotate(held, 0.037, rate_func=there_and_back), run_time=0.8)
        self.at("go blank during")
        self.play(finger.animate.shift(pt(0.53, 0.51)), run_time=1.1)
        self.at("speaker grips")
        self.play(finger.animate.shift(pt(0.22, -0.34)),
                  held[0].animate.rotate(-0.075).shift(pt(0.22, -0.16)), run_time=0.83)

        self.at("reaches for a point")
        stage, carried = speaker_stage()
        self.play(FadeOut(desk), FadeOut(held), FadeIn(stage), FadeIn(carried), run_time=1.05)
        self.at("the words won't come")
        self.play(stage.eyes.animate.shift(pt(0.045, -0.08)),
                  Rotate(carried, -0.06), run_time=0.8)
        self.at("heart is already")
        icon = heart_icon().scale(0.87).move_to(pt(3.55, -0.72))
        self.play(FadeIn(icon), run_time=0.27)
        beat_heart(self, icon, 3, 1.53)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Neurotransmitters, Endocrine Signaling and Behavioral Genetics"
    TITLE = "How Chemical Signals Shape Stress"

    def construct(self):
        stage, held = speaker_stage()
        held.rotate(-0.06)
        stage.eyes.shift(pt(0.045, -0.08))
        self.add(stage, held)
        title = T(self.TITLE.replace(" Signals", "\nSignals").replace(" Stress", "\nStress"),
                  40, IVORY, font=TITLE_FONT, line_spacing=0.8)
        title.next_to(pt(3.10, 0.85), RIGHT, buff=0)
        self.play(FadeIn(title), run_time=0.40)
        self.play(Rotate(held, 0.045, about_point=held[1].get_center()), run_time=1.6)


def card_window():
    """The cue card's ivory corners frame each schematic inset."""
    corners = VGroup()
    # The top-right corner is reserved for Hex at encode time.
    for sx, sy in [(-1, 1), (-1, -1), (1, -1)]:
        x, y = 6.49 * sx, 3.56 * sy
        corners.add(Line(pt(x, y), pt(x - sx * 0.63, y), color=IVORY, stroke_width=2.3))
        corners.add(Line(pt(x, y), pt(x, y - sy * 0.45), color=IVORY, stroke_width=2.3))
    return corners


def schematic():
    return scope_tag(size=28, color=IVORY).shift(LEFT * 0.64)


def receptor(x, y, scale=1, active=False):
    """A complementary pocket facing left. Binding closes the pocket around its ligand."""
    opening = 0.20 if active else 0.34
    body = shape([(-0.34, -opening), (0.23, -0.35), (0.43, -0.18), (0.46, 0.18),
                  (0.23, 0.35), (-0.34, opening), (-0.12, 0.08), (-0.12, -0.08)],
                 TEAL if active else CELL, TEAL, 3)
    return body.scale(scale, about_point=ORIGIN).shift(pt(x, y))


POCKET_ROWS = (0.9, -0.72)
POCKET_SCALE = 1.40
BEAD_RADIUS = 0.30
DOCKED = ((1.35, 0.9), (1.35, -0.72))
RELEASED = ((-1.01, 0.40), (-0.42, -0.28), (-0.91, -1.18))
PREDICTED = ((0.59, 1.18), (-0.04, 0.08), (-0.18, -1.15))


def synapse():
    """Fixed sending and receiving edges shared by the release, question and answer."""
    sender = shape([(-5.72, -1.98), (-4.28, -2.40), (-2.57, -2.01), (-1.66, -1.11),
                    (-1.46, 0.06), (-1.69, 1.27), (-2.63, 2.21), (-4.28, 2.44),
                    (-5.72, 1.97)], CELL, TEAL)
    receiver = shape([(1.89, -2.12), (3.49, -2.44), (5.56, -1.87), (6.03, -0.06),
                      (5.60, 1.84), (3.46, 2.45), (1.92, 2.10), (1.70, 0.10)],
                     CELL, TEAL)
    sacs = VGroup()
    for y in (1.27, 0, -1.26):
        rim = Circle(radius=0.49, color=TEAL, stroke_width=3,
                     fill_color=BG, fill_opacity=1).move_to(pt(-2.62, y))
        load = VGroup(token(-2.77, y - 0.08, TEAL, 0.080),
                      token(-2.55, y - 0.12, TEAL, 0.080), token(-2.61, y + 0.11, TEAL, 0.080))
        sacs.add(VGroup(rim, load))
    pockets = VGroup(*(receptor(1.77, y, POCKET_SCALE) for y in POCKET_ROWS))
    return VGroup(sender, receiver), sacs, pockets


def synapse_words():
    return question_card("Signal after release stops?", y=3.1, color=IVORY, size=43)


def synapse_state(positions=PREDICTED):
    cells, sacs, pockets = synapse()
    for sac in sacs:
        sac.remove(sac[1])
    # The lower pocket retains its bound example. The upper one is free for the prediction.
    pockets[1].become(receptor(1.77, POCKET_ROWS[1], POCKET_SCALE, active=True))
    docked = token(*DOCKED[1], TEAL, BEAD_RADIUS)
    free = VGroup(*(token(*p, TEAL, BEAD_RADIUS) for p in positions))
    return VGroup(cells, sacs, pockets, docked, free), pockets, free


class S02Synapse(SpokenScene):
    def construct(self):
        cells, sacs, pockets = synapse()
        self.at("start with the fastest")
        frame = card_window()
        card = cue_card().rotate(-0.11).move_to(pt(-1.78, -0.01))
        self.add(card)
        self.play(card.animate.move_to(ORIGIN).scale(2.4), run_time=0.62)
        self.play(FadeOut(card), FadeIn(frame), FadeIn(cells), run_time=0.63)
        self.add(schematic())
        self.play(LaggedStart(*(GrowFromCenter(sac) for sac in sacs), lag_ratio=0.35), run_time=1.66)

        self.at("an impulse arrives")
        impulse = token(-5.27, 0.12, TEAL, 0.44)
        self.add(impulse)
        self.play(trace(impulse, (-5.27, 0.12), (-3.99, 0.48), (-3.14, 0.34)), run_time=1.39)
        self.play(FadeOut(impulse), cells[0].animate.set_fill("#42777A"), FadeIn(pockets), run_time=0.70)

        self.at("release a chemical")
        released = VGroup(*(token(-2.62, y, TEAL, BEAD_RADIUS)
                            for y in (1.27, 0, -1.26, 0, -1.26)))
        destination = ((0.56, 0.95), (-0.02, -0.61), *RELEASED)
        self.add(released)
        self.play(*(FadeOut(sac[1]) for sac in sacs),
                  *(trace(bead, tuple(bead.get_center()[:2]), (-1.44, y * 0.84), (x, y))
                    for bead, (x, y) in zip(released, destination)), run_time=1.53)
        self.at("neurotransmitter", lead=0)
        name = heading("neurotransmitter", TEAL)
        self.play(FadeIn(name), run_time=0.48)

        self.at("it crosses the tiny gap")
        self.play(released[0].animate.move_to(pt(1.00, 0.90)),
                  released[1].animate.move_to(pt(0.82, -0.72)), run_time=1.65)
        self.at("at a synapse")
        junction = VGroup(Line(pt(-2.06, 2.60), pt(2.06, 2.60), color=IVORY, stroke_width=2),
                          *[Line(pt(x, 2.42), pt(x, 2.60), color=IVORY, stroke_width=2)
                            for x in (-2.06, 2.06)])
        self.play(swap(name, heading("synapse")), Create(junction), run_time=0.8)

        self.at("in milliseconds")
        self.play(*(p.animate.scale(1.32) for p in pockets), run_time=0.78)
        self.at("it binds matching")
        self.play(*(released[i].animate.move_to(pt(*p)) for i, p in enumerate(DOCKED)), run_time=0.64)
        self.play(*(Transform(pocket, receptor(1.77, y, POCKET_SCALE, active=True))
                    for pocket, y in zip(pockets, POCKET_ROWS)), run_time=0.75)
        self.at("the receiving cell")
        self.play(FadeOut(junction), FadeOut(released[0]),
                  Transform(pockets[0], receptor(1.77, POCKET_ROWS[0], POCKET_SCALE)), run_time=0.7)
        self.finish()


class S03Predict(SpokenScene):
    def construct(self):
        world, _, free = synapse_state(RELEASED)
        self.at("look at the messenger")
        sender = world[0][0]
        sender.set_fill("#42777A")
        self.add(card_window(), world, schematic())
        self.play(free[0].animate.move_to(pt(-0.29, 0.77)),
                  free[1].animate.move_to(pt(0.39, -0.38)),
                  free[2].animate.move_to(pt(-0.35, -1.49)), run_time=3.05)
        self.at("after the sender goes quiet")
        self.play(sender.animate.set_fill(CELL),
                  free[0].animate.move_to(pt(-0.42, 1.26)), run_time=1.4)
        self.at("could the receiving cell")
        self.play(FadeIn(synapse_words()), run_time=0.72)
        self.play(trace(free[0], (-0.42, 1.26), (-0.14, 1.72), (0.11, 1.73), rate_func=linear),
                  trace(free[1], (0.39, -0.38), (0.60, 0.24), (0.53, 0.32), rate_func=linear),
                  trace(free[2], (-0.35, -1.49), (-0.98, -1.34), (-0.78, -0.99), rate_func=linear),
                  run_time=2.70)
        self.at("stops releasing it", lead=0)
        self.play(*(m.animate.move_to(pt(*p)) for m, p in zip(free, PREDICTED)),
                  run_time=self.narration_s + 0.39 - self.elapsed(), rate_func=linear)
        self.finish()


class S04PredictPause(PredictPause):
    """The scripted 4.5-second hold keeps both cells and the question exactly still."""

    def construct(self):
        world, _, _ = synapse_state()
        self.add(card_window(), world, schematic(), synapse_words())
        self.wait(self.narration_s)


def slot():
    shell = shape([(-0.43, -0.36), (0.42, -0.37), (0.56, -0.16), (0.55, 0.22),
                   (0.34, 0.37), (-0.44, 0.34), (-0.58, 0.14), (-0.58, -0.15)],
                  TEAL).move_to(pt(-1.65, -0.06))
    shell.stretch(2.04, 1).stretch(1.4, 0)
    track = RoundedRectangle(width=1.39, height=0.36, corner_radius=0.14, stroke_width=0,
                             fill_color=BG, fill_opacity=1).move_to(pt(-1.66, -0.06))
    gate = RoundedRectangle(width=0.28, height=0.69, corner_radius=0.06,
                            stroke_width=0, fill_color=IVORY, fill_opacity=1).move_to(pt(-1.12, -0.06))
    return VGroup(shell, track, gate), gate


class S05Clearance(SpokenScene):
    def construct(self):
        world, pockets, free = synapse_state()
        q = synapse_words()
        self.add(card_window(), world, schematic(), q)
        self.at("yes")
        self.remove(q)
        self.play(free[0].animate.move_to(pt(1.12, 0.90)), run_time=1.10)
        self.at("messenger still in the gap")
        self.play(free[0].animate.move_to(pt(*DOCKED[0])), run_time=1.16)
        self.play(Transform(pockets[0], receptor(1.77, POCKET_ROWS[0], POCKET_SCALE, active=True)),
                  free[1].animate.move_to(pt(0.34, -0.22)), run_time=0.90)
        self.at("until the gap clears")
        self.play(Transform(pockets[0], receptor(1.77, POCKET_ROWS[0], POCKET_SCALE)),
                  trace(free[0], DOCKED[0], (0.75, 1.26), (0.35, 1.56)), run_time=1.20)

        self.at("one way to clear")
        transporter, gate = slot()
        transporter_name = heading("transporter", TEAL, x=-2.92)
        self.play(FadeIn(transporter), FadeIn(transporter_name),
                  free[1].animate.move_to(pt(-0.47, -0.05)), run_time=1.18)
        self.at("pull it back")
        self.play(trace(free[1], (-0.47, -0.05), (-0.84, 0.18), (-1.12, -0.06)), run_time=0.72)
        self.play(gate.animate.shift(LEFT * 1.13), free[1].animate.shift(LEFT * 1.13),
                  transporter[0].animate.set_fill("#28626A"), run_time=0.72)
        self.play(free[1].animate.move_to(pt(-3.25, -0.39)), run_time=0.52)
        self.at("a transporter protein", lead=0.31)
        self.play(free[1].animate.move_to(pt(-4.12, -0.55)), gate.animate.shift(RIGHT * 1.13),
                  transporter[0].animate.set_fill(TEAL), run_time=1.25)
        self.play(FadeOut(free[1]), run_time=0.30)
        self.at("this is reuptake", lead=0.55)
        name = heading("reuptake", TEAL, x=-2.92)
        self.play(swap(transporter_name, name), run_time=0.61)
        self.at("slowing reuptake")
        self.play(transporter[0].animate.set_fill("#36797E"), run_time=0.45)
        self.at("leaves the messenger")
        self.play(gate.animate.shift(LEFT * 0.06), free[0].animate.shift(pt(-0.05, 0.05)),
                  free[2].animate.shift(pt(0.06, -0.04)), run_time=2.55, rate_func=linear)
        self.finish()


def receptor_closeup():
    membrane = shape([(1.07, -2.35), (3.36, -2.65), (5.64, -1.87), (5.80, 0.04),
                      (5.54, 1.85), (3.32, 2.62), (1.12, 2.37), (0.89, 0.0)],
                     CELL, TEAL)
    return membrane, receptor(1.32, 0, scale=3.4)


class S06Receptors(SpokenScene):
    def construct(self):
        self.at("a drug can also act")
        membrane, pocket = receptor_closeup()
        self.add(card_window(), schematic())
        self.play(FadeIn(membrane), FadeIn(pocket), run_time=1.05)
        agonist = token(-4.15, 0, IVORY, 0.49)
        self.play(FadeIn(agonist), run_time=0.8)
        self.at("an agonist activates")
        name = heading("agonist", IVORY, x=-2.34, y=2.29)
        self.play(FadeIn(name), agonist.animate.move_to(pt(0.47, 0)), run_time=1.15)
        self.play(Transform(pocket, receptor(1.32, 0, scale=3.4, active=True)), run_time=0.8)
        self.at("natural messenger does")
        self.play(FadeOut(agonist), FadeOut(name),
                  Transform(pocket, receptor(1.32, 0, scale=3.4)), run_time=0.86)

        self.at("a blocker binds")
        blocker = RoundedRectangle(width=0.83, height=1.03, corner_radius=0.15, stroke_width=0,
                                   fill_color=IVORY, fill_opacity=1).move_to(pt(-4.15, 0))
        self.add(blocker)
        self.play(blocker.animate.move_to(pt(0.46, 0)), run_time=1.35)
        name = heading("blocker", IVORY, x=-2.34, y=2.29)
        self.play(FadeIn(name), run_time=0.6)
        self.at("while the blocker sits", lead=0.35)
        messenger = token(-2.15, 0.08, TEAL, 0.49)
        self.play(FadeIn(messenger), run_time=0.25)
        contact = (blocker.get_left()[0] - messenger.radius, 0.08)
        self.play(messenger.animate.move_to(pt(*contact)), run_time=0.82)
        self.at("natural messenger can't bind", lead=0)
        self.play(trace(messenger, contact, (-1.14, 0.43), (-2.36, 1.22)), run_time=1.20)
        self.finish()


ADRENAL_AT = (-2.35, -1.70)
HYPO_AT = (-2.45, 2.04)
PIT_AT = (-2.38, 0.54)
HEART_AT = (3.55, -0.72)
BLOOD_X = 0.48


def stress_world():
    """Fixed torso and shared routes. Both stress paths use the same adrenal cross-section."""
    torso = shape([(-3.28, -2.64), (-3.69, -0.45), (-4.16, 1.03), (-3.42, 1.92),
                   (-2.26, 2.38), (-1.65, 2.99), (-0.37, 2.98), (0.3, 2.32),
                   (1.68, 1.98), (2.47, 1.02), (1.99, -0.39), (1.84, -2.63),
                   (0, -2.98)], STAGE)
    blood = RoundedRectangle(width=0.71, height=4.79, corner_radius=0.32,
                             fill_color=VESSEL, fill_opacity=1, stroke_width=0).move_to(pt(BLOOD_X, -0.1))
    outer = Ellipse(width=2.09, height=1.34, color=AMBER, stroke_width=2.7,
                    fill_color=ADRENAL, fill_opacity=1).move_to(pt(*ADRENAL_AT))
    inner = shape([(-0.59, -0.03), (-0.25, 0.34), (0.30, 0.26), (0.62, -0.08),
                   (0.20, -0.33), (-0.38, -0.26)], FILTER, AMBER, 2.1).shift(pt(*ADRENAL_AT))
    return VGroup(torso, blood), VGroup(outer, inner)


def stress_path():
    return path((-4.92, 1.73), (-4.11, 1.45), (-3.79, 0.48), (-3.41, -0.57),
                (-2.86, -1.53), ADRENAL_AT).set_stroke(TEAL, 8)


def target_cell(x, y, matches):
    cell = Ellipse(width=1.60, height=1.30, fill_color=CELL, fill_opacity=1,
                   stroke_width=0).move_to(pt(x, y))
    if not matches:
        return VGroup(cell)
    pocket = ArcBetweenPoints(pt(x - 0.73, y + 0.36), pt(x - 0.73, y - 0.36),
                              angle=-2.1, color=AMBER, stroke_width=4)
    return VGroup(cell, pocket)


def arrow_between(start, end, color=AMBER):
    return Arrow(pt(*start), pt(*end), buff=0, stroke_width=3.5, color=color,
                 max_tip_length_to_length_ratio=0.2)


def hormone_stream(scene, routes, duration, radius=0.25):
    markers = VGroup(*(token(*route[0], AMBER, radius) for route in routes))
    scene.add(markers)
    scene.play(LaggedStart(*(trace(marker, *route, rate_func=linear)
                             for marker, route in zip(markers, routes)), lag_ratio=0.24), run_time=duration)
    return markers


class S07FastStress(SpokenScene):
    def construct(self):
        self.at("a chemical signal's effect")
        world, adrenal = stress_world()
        card = cue_card(3.15, 1.9).rotate(-0.11).move_to(pt(-0.48, 0.29))
        self.add(card)
        self.play(Rotate(card, 0.23), run_time=0.75)
        self.play(FadeOut(card), FadeIn(world), FadeIn(card_window()), FadeIn(schematic()), run_time=1.25)
        self.at("which cells receive it")
        blank = target_cell(2.38, 1.11, False)
        target = target_cell(2.38, -0.66, True)
        self.play(FadeIn(blank), FadeIn(target), run_time=0.87)
        self.at("and when it arrives")
        self.play(FadeIn(adrenal), run_time=0.81)
        self.at("glands send hormones")
        a, b, c = [((ADRENAL_AT[0] + dx, ADRENAL_AT[1]), (BLOOD_X, -1.70 + dx),
                    (BLOOD_X, 1.25 + dx), (1.14, 1.23 + dx)) for dx in (-0.30, 0, 0.30)]
        hormones = hormone_stream(self, (a, b, c), 2.24)
        self.at("only cells with matching")
        # The markers pass the blank cell, then one docks at the compatible pocket.
        self.play(trace(hormones[1], (1.14, 1.23), (0.92, 0.51), (1.10, -0.53), (1.58, -0.66)),
                  FadeOut(hormones[0]), FadeOut(hormones[2]), run_time=1.47)
        self.play(target[0].animate.set_fill(AMBER), run_time=0.55)
        self.play(FadeOut(blank), FadeOut(target), FadeOut(hormones), run_time=0.49)

        self.at("under stress")
        nerve = stress_path()
        heart = heart_icon().scale(0.87).move_to(pt(*HEART_AT))
        self.play(Create(nerve), FadeIn(heart), run_time=1.05)
        self.at("nerves cue the adrenal")
        nerve_signal = token(-4.92, 1.73, TEAL, 0.45)
        self.add(nerve_signal)
        self.play(MoveAlongPath(nerve_signal, nerve), run_time=1.09)
        self.play(FadeOut(nerve_signal), adrenal[1].animate.set_fill(AMBER), run_time=0.35)
        self.at("inner region to", lead=0.32)
        signal_ink = "#FFE587"
        name = heading("epinephrine", signal_ink, x=4.05, y=0.65)
        leader = Line(pt(2.85, 0.28), pt(2.72, -0.23), color=signal_ink, stroke_width=2.5)
        key = VGroup(name, leader)
        self.play(FadeIn(key), run_time=0.26)
        self.at("release epinephrine", lead=0.35)
        routes = [((ADRENAL_AT[0] + dx, -1.70), (-1.34, -1.43 + dx), (BLOOD_X, -1.45 + dx),
                   (BLOOD_X, -0.75 + dx), (2.83, -0.72 + dx)) for dx in (-0.23, 0.23)]
        arriving = hormone_stream(self, routes, 1.82, radius=0.29)
        self.at("heart speeds within", lead=0)
        beat_heart(self, heart, 1, 0.54)
        self.at("within seconds", lead=0)
        seconds = heading("within seconds", AMBER, x=4.05, y=0.65)
        self.play(swap(key, seconds), FadeOut(arriving), run_time=0.52)
        beat_heart(self, heart, 2, 0.91)
        self.finish()


def relay_organs():
    brain = shape([(-4.31, 2.01), (-4.04, 2.59), (-3.21, 2.96), (-2.62, 2.83),
                   (-1.94, 2.91), (-1.28, 2.56), (-1.23, 2.09), (-1.65, 1.65),
                   (-2.33, 1.59), (-3.30, 1.52), (-4.02, 1.61)], SUIT)
    hypothalamus = Ellipse(width=1.14, height=0.55, fill_color=ADRENAL, fill_opacity=1,
                           color=AMBER, stroke_width=2).move_to(pt(*HYPO_AT))
    pituitary = Ellipse(width=1.06, height=0.63, fill_color=ADRENAL, fill_opacity=1,
                        color=AMBER, stroke_width=2).move_to(pt(*PIT_AT))
    return VGroup(brain, hypothalamus), pituitary


def relay_label(text, y, gland_edge):
    name = heading(text, IVORY, size=28).next_to(pt(-4.10, y), LEFT, buff=0)
    leader = Line(pt(-3.88, y), pt(gland_edge, y), color=IVORY, stroke_width=2,
                  stroke_opacity=0.68)
    return VGroup(name, leader)


def relay_labels():
    return (relay_label("hypothalamus", HYPO_AT[1], HYPO_AT[0] - 0.57),
            relay_label("pituitary", PIT_AT[1], PIT_AT[0] - 0.53),
            relay_label("adrenal cortex", ADRENAL_AT[1], ADRENAL_AT[0] - 1.045))


class S08SlowStress(SpokenScene):
    def construct(self):
        world, adrenal = stress_world()
        nerve = stress_path()
        heart = heart_icon().scale(0.87).move_to(pt(*HEART_AT))
        self.at("stress also starts")
        self.add(card_window(), world, adrenal, schematic(), nerve, heart)
        brain, pituitary = relay_organs()
        self.play(FadeOut(nerve), FadeOut(heart), FadeIn(brain), run_time=1.43)
        self.at("the hypothalamus")
        hypo_name, pit_name, cortex_name = relay_labels()
        self.play(FadeIn(hypo_name), brain[1].animate.set_fill(FILTER), run_time=0.60)
        self.play(GrowFromCenter(pituitary), run_time=0.7)

        self.at("sends a hormone called")
        crh_arrow = arrow_between((-2.42, 1.70), (-2.40, 0.94))
        self.play(GrowArrow(crh_arrow), run_time=0.48)
        crh = heading("CRH", AMBER, x=-0.78, y=1.22, size=32)
        self.at("called CRH")
        self.play(FadeIn(crh), run_time=0.42)
        crh_dots = hormone_stream(self, (((-2.72, 1.77), (-2.63, 0.93)),
                                          ((-2.09, 1.76), (-2.15, 0.92))), 1.23, 0.25)
        self.play(pituitary.animate.set_fill(AMBER), run_time=0.34)

        self.at("tells the pituitary")
        self.play(FadeOut(crh), FadeOut(crh_arrow), FadeOut(crh_dots),
                  FadeIn(pit_name), pituitary.animate.set_fill(FILTER), run_time=0.53)
        self.at("pituitary gland to release", lead=0.45)
        acth_out = arrow_between((-1.80, 0.52), (0.15, 0.52))
        acth_in = arrow_between((0.14, -1.26), (-1.42, -1.38))
        acth = heading("ACTH", AMBER, x=-0.78, y=1.29, size=32)
        self.play(GrowArrow(acth_out), FadeIn(acth), run_time=0.51)
        self.at("to release a")
        acth_routes = [((-1.81, 0.52 + dy), (BLOOD_X, 0.50 + dy), (BLOOD_X, -1.27 + dy),
                        (-1.38, -1.40 + dy)) for dy in (0.07, -0.08, -0.22)]
        acth_dots = hormone_stream(self, acth_routes, 2.27, 0.24)
        self.at("tells the adrenal cortex")
        self.play(GrowArrow(acth_in), FadeIn(cortex_name),
                  adrenal[0].animate.set_fill("#AB7553"), run_time=0.62)
        self.at("gland's outer part")
        self.play(adrenal[0].animate.set_fill(FILTER).set_stroke(AMBER, width=5),
                  FadeOut(acth_out), FadeOut(acth_in), FadeOut(acth_dots), FadeOut(acth), run_time=0.9)

        self.at("release cortisol")
        cortisol = heading("cortisol", AMBER, x=2.87, y=-0.33, size=32)
        out = arrow_between((-1.45, -2.00), (0.06, -2.00))
        self.play(GrowArrow(out), FadeIn(cortisol), run_time=0.52)
        hormone_stream(self, (((-1.53, -1.88), (BLOOD_X, -1.65), (BLOOD_X, -0.91)),
                              ((-1.65, -2.18), (BLOOD_X, -2.05), (BLOOD_X, -1.61))),
                        1.60, radius=0.34)
        self.finish()


def feedback_pockets():
    return VGroup(*[ArcBetweenPoints(pt(x, y + 0.19), pt(x, y - 0.19), angle=-2.3,
                                     color=AMBER, stroke_width=3.5)
                    for x, y in ((-1.84, 2.04), (-1.83, 0.54))])


class S09Feedback(SpokenScene):
    def construct(self):
        world, adrenal = stress_world()
        brain, pituitary = relay_organs()
        adrenal[0].set_fill(FILTER).set_stroke(AMBER, width=5)
        names = VGroup(*relay_labels())
        cortisol = heading("cortisol", AMBER, x=2.87, y=-0.33, size=32)
        frame = card_window()
        tag = schematic()
        self.at("as cortisol rises")
        self.add(frame, world, adrenal, brain, pituitary, names, cortisol, tag)
        returning = VGroup(token(BLOOD_X, -0.91, AMBER, 0.34), token(BLOOD_X, -1.61, AMBER, 0.34))
        self.add(returning)
        self.play(returning[0].animate.move_to(pt(BLOOD_X, 1.58)),
                  returning[1].animate.move_to(pt(BLOOD_X, 0.50)), run_time=1.92)
        self.at("it docks at receptors")
        self.play(FadeIn(feedback_pockets()), run_time=0.43)
        self.play(trace(returning[0], (BLOOD_X, 1.58), (-0.49, 2.33), (-1.78, 2.05)),
                  brain[1].animate.set_fill(AMBER), run_time=1.31)
        self.at("and the pituitary")
        self.play(trace(returning[1], (BLOOD_X, 0.50), (-0.61, 0.67), (-1.77, 0.54)),
                  pituitary.animate.set_fill(AMBER), run_time=1.33)

        self.at("they release less")
        residual = token(BLOOD_X, 1.42, AMBER, 0.28)
        self.add(residual)
        self.play(FadeOut(cortisol), brain[1].animate.set_fill(ADRENAL),
                  pituitary.animate.set_fill(ADRENAL), run_time=0.52)
        out = VGroup(token(-2.39, 1.66, AMBER, 0.27), token(-1.76, 0.35, AMBER, 0.27))
        self.add(out)
        self.play(out[0].animate.move_to(pt(-2.39, 0.92)),
                  trace(out[1], (-1.76, 0.35), (BLOOD_X, 0.26), (BLOOD_X, -0.58)),
                  residual.animate.move_to(pt(BLOOD_X, 0.92)), run_time=1.80, rate_func=linear)
        self.at("the relay slows")
        second = VGroup(token(-2.39, 1.66, AMBER, 0.27), token(-1.76, 0.35, AMBER, 0.27))
        self.add(second)
        self.play(FadeOut(out[0]),
                  second[0].animate.move_to(pt(-2.39, 1.20)),
                  second[1].animate.move_to(pt(-0.64, 0.28)),
                  out[1].animate.move_to(pt(BLOOD_X, -1.57)),
                  residual.animate.move_to(pt(BLOOD_X, 0.37)), run_time=2.04)
        self.at("negative feedback")
        feedback = heading("negative feedback", AMBER, x=3.58, y=-0.55, size=37)
        self.play(FadeIn(feedback), second[0].animate.move_to(pt(-2.39, 0.94)),
                  trace(second[1], (-0.64, 0.28), (BLOOD_X, 0.21), (BLOOD_X, -0.57)),
                  out[1].animate.move_to(pt(BLOOD_X, -2.12)),
                  residual.animate.move_to(pt(BLOOD_X, -1.32)), run_time=1.65)

        self.at("in combined lab results")
        self.play(*(FadeOut(m) for m in list(self.mobjects) if m is not frame), run_time=0.55)
        paper = RoundedRectangle(width=10.05, height=4.68, corner_radius=0.20, stroke_width=0,
                                 fill_color=IVORY, fill_opacity=1)
        self.play(GrowFromCenter(paper), run_time=0.92)
        self.at("cortisol responses were largest", lead=0.50)
        title = heading("Largest pooled cortisol responses", PAPER_INK, y=0.94, size=35)
        self.play(FadeIn(title), run_time=0.64)
        self.at("21 to 40 minutes")
        interval = heading("21–40 min", PAPER_INK, y=-0.05, size=64)
        onset = heading("after stress began", PAPER_INK, y=-1.11, size=34)
        self.play(FadeIn(interval), FadeIn(onset), run_time=0.62)
        self.finish()


LEARNING_SHIFT = pt(-0.30, 0.34)
MEMORY_X = 4.45
FADED_MEMORY = "#1B222E"


def memory_overlay(opacity, fill=STAGE):
    """A recalled point, with a dotted edge distinct from the opaque printed card."""
    mat = RoundedRectangle(width=4.0, height=1.48, corner_radius=0.19,
                           stroke_width=0, fill_color=fill, fill_opacity=1).move_to(pt(MEMORY_X, 2.03))
    dash = DashedVMobject(RoundedRectangle(width=4.0, height=1.48, corner_radius=0.19,
                                           color=IVORY, stroke_width=2.7).move_to(mat),
                          num_dashes=28, dashed_ratio=0.55)
    word = RoundedRectangle(width=2.35, height=0.43, corner_radius=0.11, stroke_width=0,
                            fill_color=IVORY, fill_opacity=1).move_to(pt(4.74, 2.03))
    point = VGroup(token(3.09, 2.03, IVORY, 0.21), word).set_opacity(opacity)
    return VGroup(mat, dash), point


def memory_timing(text):
    label = heading(text, AMBER, x=MEMORY_X, y=3.15)
    stress = token(0, 0, AMBER, 0.13).next_to(label, LEFT, buff=0.19)
    return VGroup(stress, label)


class S10Retrieval(SpokenScene):
    def construct(self):
        stage, held = speaker_stage()
        judge = assessor()
        self.at("at the podium")
        self.add(stage, held)
        self.at("the speaker feels judged")
        self.play(FadeIn(judge, shift=LEFT * 0.48),
                  stage.eyes.animate.shift(RIGHT * 0.075), run_time=1.24)
        self.at("unable to control")
        self.play(Rotate(held, -0.11, about_point=held[1].get_center()),
                  stage.eyes.animate.shift(DOWN * 0.08 + LEFT * 0.03), run_time=1.34)

        self.at("stress just before")
        memory, point = memory_overlay(1)
        timing = memory_timing("at recall")
        self.play(FadeIn(memory), run_time=0.46)
        self.play(FadeIn(point), FadeIn(schematic()), run_time=0.43)
        self.at("during recall")
        self.play(FadeIn(timing), run_time=0.72)
        self.at("specific memories")
        self.play(point.animate.set_opacity(0.49), memory[0].animate.set_fill(FADED_MEMORY), run_time=2.10)
        self.at("a prepared point can slip")
        self.play(point.animate.set_opacity(0.16), held.animate.shift(pt(0.22, -0.21)), run_time=1.65)
        self.finish()


class S11Consolidation(SpokenScene):
    def construct(self):
        stage, held = speaker_stage()
        held.rotate(-0.11, about_point=held[1].get_center()).shift(pt(0.22, -0.21))
        stage.eyes.shift(RIGHT * 0.045 + DOWN * 0.08)
        judge = assessor()
        memory, point = memory_overlay(0.16, fill=FADED_MEMORY)
        at_recall = memory_timing("at recall")
        after_learning = memory_timing("just after learning")
        self.at("now put the stress")
        self.add(stage, held, judge, memory, point, at_recall, schematic())
        self.play(FadeOut(judge), held.animate.shift(LEARNING_SHIFT).rotate(0.11), run_time=0.88)
        self.at("just after learning")
        self.play(swap(at_recall, after_learning), run_time=0.73)
        self.at("memory is stabilizing")
        self.play(point.animate.set_opacity(0.55), memory[0].animate.set_fill(STAGE), run_time=2.10)
        self.at("in the same setting", lead=0.4)
        same_setting = heading("same setting", IVORY, x=-2.72, y=3.43, size=32)
        self.play(stage[0].animate.set_fill("#4B4655"), FadeIn(same_setting), run_time=0.62)
        self.play(point.animate.set_opacity(1.0), run_time=1.52)
        self.at("back at the podium")
        self.play(FadeIn(judge), held.animate.shift(-LEARNING_SHIFT).rotate(-0.11),
                  stage[0].animate.set_fill(STAGE), FadeOut(same_setting),
                  swap(after_learning, at_recall), run_time=1.11)
        self.at("timing helps explain")
        self.play(stage.eyes.animate.shift(DOWN * 0.043), run_time=0.72)
        self.at("point can slip away")
        self.play(point.animate.set_opacity(0.16), memory[0].animate.set_fill(FADED_MEMORY), run_time=1.28)
        self.finish()


class S12End(EndCard):
    LINE = "A signal’s route, target, and timing shape its effect."
