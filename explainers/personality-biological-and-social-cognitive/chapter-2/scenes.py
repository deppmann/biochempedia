"""The same student, two rooms, and the notebook that records the difference.

COBALT: observed actions and trait measures. VIOLET: beliefs and feelings.
TEAL: settings and social feedback. Grey: architecture and paper; TEXT: labels.
The campus and notebook use the colour roles specified for both chapters.
"""

from bp_parts import *
from bp_style import EndCard


COBALT = "#82A9FF"
VIOLET = "#B89AF0"
WALL = "#343D4E"
FLOOR = "#252D3B"
PAPER = "#272E3D"
PAGE_EDGE = "#454E60"
FURNITURE = "#566276"
SKIN = "#D6B8A8"
HAIR = "#283142"
STUDENT_COAT = "#647CA2"


def xy(x, y):
    return np.array([x, y, 0.0])


def plate(w, h, x, y, color, radius=0.12, edge=None):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, fill_color=color,
        fill_opacity=1, stroke_color=edge or color, stroke_width=2 if edge else 0,
    ).move_to(xy(x, y))


def segment(a, b, color, width=4):
    return Line(xy(*a), xy(*b), color=color, stroke_width=width)


def label(text, x, y, color=TEXT, size=34):
    return T(text, size=size, color=color).move_to(xy(x, y))


def tab(text, x, y, color=VIOLET, size=30):
    return chip(text, color=color, size=size, pad=0.21).move_to(xy(x, y))


def link(start, end, color, angle=0):
    if angle:
        return CurvedArrow(xy(*start), xy(*end), angle=angle, color=color,
                           stroke_width=7, tip_length=0.23)
    return Arrow(xy(*start), xy(*end), color=color, buff=0,
                 stroke_width=7, max_tip_length_to_length_ratio=0.19)


def speech_mark(x, y, color=COBALT, direction=1, flat=False):
    """Three rays indicate a speaking turn; a level reply indicates the flat reaction."""
    spread = 0.16 if flat else 0.32
    return VGroup(
        segment((0, 0.24), (direction * 0.46, 0.24 + spread), color, 8),
        segment((direction * 0.09, 0), (direction * 0.62, 0), color, 8),
        segment((0, -0.24), (direction * 0.46, -0.24 - spread), color, 8),
    ).move_to(xy(x, y))


def person(x, y, scale=1, *, pose="rest", facing=1, coat=STUDENT_COAT, student=True,
           gaze_down=False, stride_phase=0):
    """Build the same profile around the hip, for walking, sitting or a speaking turn."""
    seated = pose in ("rest", "speak")
    hip = (0, 0)
    if seated:
        feet = [((0.42, -0.34), (0.43, -0.98)), ((0.62, -0.18), (0.65, -0.94))]
    elif pose == "stride":
        stride = np.cos(stride_phase)
        lift = np.sin(stride_phase)
        feet = [
            ((-0.24 * stride, -0.44), (-0.48 * stride, -0.97 + 0.15 * max(0, lift))),
            ((0.24 * stride, -0.44), (0.48 * stride, -0.97 + 0.15 * max(0, -lift))),
        ]
    else:
        feet = [((-0.17, -0.42), (-0.21, -1.0)), ((0.17, -0.42), (0.21, -1.0))]
    legs = VGroup()
    for knee, foot in feet:
        legs.add(segment(hip, knee, coat, 16), segment(knee, foot, coat, 13),
                 segment(foot, (foot[0] + 0.21, foot[1]), GREY, 8))
    torso = plate(0.69, 0.92, 0, 0.40, coat, 0.22)
    neck = plate(0.23, 0.35, 0.03, 0.88, SKIN, 0.09)
    collar = plate(0.25, 0.19, 0.14, 0.75, TEXT, 0.025 if student else 0.09)
    hair = Circle(radius=0.35, color=HAIR, stroke_width=0, fill_opacity=1).move_to(xy(-0.04, 1.21))
    face = Circle(radius=0.27, color=SKIN, stroke_width=0, fill_opacity=1).move_to(xy(0.08, 1.20))
    fringe = ArcBetweenPoints(xy(-0.15, 1.36), xy(0.30, 1.40), angle=-1.65,
                              color=HAIR, stroke_width=9)
    eye_y = 1.16 if gaze_down else 1.25
    eye = Dot(xy(0.24, eye_y), radius=0.03, color=HAIR)
    eye_line = segment((0.22, eye_y), (0.32, eye_y - (0.07 if gaze_down else 0)), HAIR, 2)
    elbow = (0.25, 0.29)
    hand = (0.61, 0.87) if pose in ("speak", "address") else (0.60, 0.28) if seated else (0.32, 0.06)
    arm = VGroup(segment((0.07, 0.68), elbow, coat, 15),
                 segment(elbow, hand, SKIN, 8), Dot(xy(*hand), radius=0.082, color=SKIN))
    figure = VGroup(legs, torso, neck, hair, face, fringe, eye, eye_line, collar, arm)
    if gaze_down:
        VGroup(hair, face, fringe, eye, eye_line).rotate(-0.60, about_point=xy(0.02, 0.78)).shift(DOWN * 0.13)
    if facing < 0:
        figure.flip(UP, about_point=ORIGIN)
    return figure.scale(scale, about_point=ORIGIN).shift(xy(x, y))


def room(kind):
    """Architecture and furniture for the campus and the miniature notebook views."""
    common = kind == "common"
    wall = plate(5.25, 4.35, 0, 0.0, WALL, 0.17, PAGE_EDGE)
    floor = plate(5.13, 0.82, 0, -1.70, FLOOR)
    if common:
        window = plate(2.34, 1.28, -0.95, 1.12, "#465269", edge=FURNITURE)
        window.add(segment((-0.95, 0.52), (-0.95, 1.74), FURNITURE, 3))
        ledge = plate(1.51, 0.17, -1.39, -0.01, FURNITURE)
        closed_book = plate(0.75, 0.16, -1.43, 0.14, PAGE_EDGE, 0.035, GREY)
        table = VGroup(
            plate(2.10, 0.26, 0.62, -0.70, GREY),
            plate(0.17, 0.93, -0.07, -1.25, FURNITURE),
            plate(0.17, 0.93, 1.31, -1.25, FURNITURE),
            plate(0.88, 0.14, -1.59, -1.16, FURNITURE),
        )
        peers = VGroup(
            person(0.46, -0.62, 0.70, facing=-1, coat="#757D99", student=False),
            person(1.71, -0.63, 0.78, facing=-1, coat="#718B8B", student=False),
        )
        return VGroup(wall, floor, window, ledge, closed_book, table, peers)
    board = plate(1.82, 0.96, 0.64, 1.46, "#344D55", edge=FURNITURE)
    seats = VGroup(*[
        VGroup(plate(0.95, 0.17, x, y, GREY), plate(0.18, 0.60, x - 0.42, y + 0.23, FURNITURE))
        for x, y in [(-1.43, -1.20), (-0.19, -1.35), (0.96, -1.51)]
    ])
    professor = person(1.66, -0.28, 0.88, pose="stand", facing=-1, coat="#70868A", student=False)
    lectern = VGroup(plate(0.84, 1.11, 1.42, -1.17, FURNITURE),
                     plate(1.13, 0.20, 1.42, -0.55, GREY))
    return VGroup(wall, floor, board, seats, professor, lectern)


ROOM_X = 3.82
COMMON_X = -5.51
LECTURE_X = 2.38
SEAT_Y = -1.05


def campus():
    """One cutaway with a common-room ledge, a corridor and the lecture hall."""
    left = room("common").shift(LEFT * ROOM_X)
    right = room("lecture").shift(RIGHT * ROOM_X)
    corridor = VGroup(
        plate(2.49, 2.84, 0, -0.62, FLOOR),
        plate(0.20, 3.08, -1.12, -0.55, FURNITURE, 0.04),
        plate(0.20, 3.08, 1.12, -0.55, FURNITURE, 0.04),
        plate(2.44, 0.21, 0, 1.01, FURNITURE, 0.04),
        plate(12.87, 0.21, 0, -2.24, PAGE_EDGE, 0.06),
    )
    return VGroup(corridor, left, right).shift(DOWN * 0.47)


def campus_student(kind):
    if kind == "common":
        return person(COMMON_X, SEAT_Y - 0.47, 0.96, pose="speak")
    return person(LECTURE_X, SEAT_Y - 0.47, 0.96, pose="rest")


def crossing(student, start, end, duration):
    """Walk along the corridor between the same two seats."""
    x0, x1 = (COMMON_X, LECTURE_X) if start == "common" else (LECTURE_X, COMMON_X)
    facing = 1 if x1 > x0 else -1

    def walk(mob, alpha):
        if alpha <= 0:
            return
        if alpha >= 0.999:
            mob.become(campus_student(end))
            return
        x = interpolate(x0, x1, alpha)
        mob.become(person(x, SEAT_Y - 0.47,
                          0.96, pose="stride", facing=facing, stride_phase=6 * TAU * alpha))

    return UpdateFromAlphaFunc(student, walk, run_time=duration, rate_func=smooth)


def common_closeup():
    backdrop = room("common").scale(2.03).shift(xy(-0.82, -0.14))
    # The close-up is framed by the notebook/campus stage, so crop by reframing its artwork.
    wall = plate(12.68, 5.35, 0, -0.48, WALL, edge=PAGE_EDGE)
    floor = plate(12.48, 0.83, 0, -2.67, FLOOR)
    ledge = plate(1.52, 0.16, -5.17, -1.43, FURNITURE)
    notebook = plate(0.93, 0.19, -5.23, -1.27, PAGE_EDGE, 0.04, GREY)
    table = backdrop[5].scale(0.87).shift(xy(0.56, 0.53))
    peers = backdrop[6].scale(1.14).shift(xy(0.25, 0.18))
    return VGroup(wall, floor, ledge, notebook, table, peers)


def table_student(pose="rest", gaze_down=False):
    return person(-3.15, -1.30, 1.49, pose=pose, gaze_down=gaze_down)


def notebook_page():
    """The same open notebook under the successive models and observation diary."""
    cover = plate(12.92, 6.15, 0, -0.15, PAGE_EDGE, 0.20)
    sheet = plate(12.61, 5.96, 0, -0.07, PAPER, 0.16)
    binding = plate(0.50, 0.16, 0, -3.07, FURNITURE, 0.05).set_z_index(1)
    return VGroup(cover, sheet, binding)


def on_page(*objects):
    return VGroup(*objects).set_z_index(2)


class S00RoomSwitch(SpokenScene):
    def construct(self):
        rooms = campus()
        student = campus_student("common")
        opening = speech_mark(-4.66, -0.38)
        self.add(rooms, student, opening)
        self.at("traits summarize")
        self.play(Transform(opening, speech_mark(-4.58, -0.32)), run_time=0.50)
        self.at("across settings", lead=0.42)
        self.play(crossing(student, "common", "lecture", 3.44),
                  FadeOut(opening, run_time=0.68))
        self.at("the student speaks up")
        peer_example = campus_student("common")
        mark = speech_mark(-4.63, -0.34)
        self.play(FadeOut(student), FadeIn(peer_example), GrowFromCenter(mark), run_time=1.22)
        self.at("stays silent")
        self.play(FadeOut(mark), FadeOut(peer_example), FadeIn(student), run_time=1.31)
        self.at("start with what happens")
        self.play(crossing(student, "lecture", "common", 2.38))
        self.play(GrowFromCenter(speech_mark(-4.66, -0.38)), run_time=0.58)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Personality: Trait, Biological, Social-Cognitive and Historical Theories"
    TITLE = "Personality Across Situations"

    def construct(self):
        rooms = campus()
        student = campus_student("common")
        title = T(self.TITLE, size=52, font=TITLE_FONT).move_to(xy(0, 3.02))
        turn = speech_mark(-4.66, -0.38)
        self.add(rooms, student, turn)
        self.play(FadeIn(title, shift=UP * 0.08, run_time=0.37), FadeOut(turn, run_time=0.42))
        self.wait(1.53)


def consequence_path(name):
    start = speech_mark(-4.25, -0.04)
    reply = Dot(xy(0, -0.04), radius=0.29, color=TEAL)
    first = link((-3.59, -0.04), (-0.53, -0.04), TEAL)
    last_end = 3.55 if name == "Reinforcement" else 2.50
    second = link((0.53, -0.04), (last_end, -0.04), COBALT)
    finish = speech_mark(4.25, -0.04).set_opacity(1 if name == "Reinforcement" else 0.40)
    title = tab(name, 0, 1.63, TEAL, 36)
    outcome = label("More likely to recur" if name == "Reinforcement" else "Less likely to recur",
                    0, -1.6, COBALT)
    return on_page(start, first, reply, second, finish, title, outcome)


class S02Learning(SpokenScene):
    def construct(self):
        rooms, student = campus(), campus_student("common")
        close, speaker = common_closeup(), table_student("speak")
        self.add(rooms, student)
        self.at("behavioral theorists")
        self.play(FadeOut(rooms), FadeOut(student), FadeIn(close), FadeIn(speaker), run_time=1.51)
        turn = speech_mark(-1.88, 0.23).scale(1.28)
        reply = speech_mark(0.18, 0.21, TEAL, direction=-1)
        self.at("learned responses", lead=0.45)
        self.play(GrowFromCenter(turn), Transform(speaker, person(-3.00, -1.19, 1.49, pose="speak")),
                  run_time=1.35)
        self.at("shaped by consequences")
        self.play(GrowFromCenter(reply), run_time=1.04)
        self.at("reinforcement", lead=0.75)
        paper = notebook_page()
        reinforce = consequence_path("Reinforcement")
        self.play(FadeOut(VGroup(close, speaker, reply)), FadeIn(paper),
                  ReplacementTransform(turn, reinforce[0]), run_time=0.65)
        self.play(Create(reinforce[1]), GrowFromCenter(reinforce[2]), run_time=0.96)
        self.play(FadeIn(reinforce[5]), run_time=0.42)
        self.at("more likely to recur")
        self.play(Create(reinforce[3]), GrowFromCenter(reinforce[4]), run_time=0.93)
        self.play(FadeIn(reinforce[6]), run_time=0.55)
        self.at("punishment", lead=0.40)
        punish = consequence_path("Punishment")
        self.play(FadeOut(reinforce), run_time=0.39)
        self.play(FadeIn(VGroup(*punish[:3], punish[5])), run_time=0.65)
        self.at("less likely")
        self.play(Create(punish[3]), FadeIn(punish[4]), run_time=0.76)
        self.play(FadeIn(punish[6]), run_time=0.40)
        self.at("learning can also start")
        observer = table_student()
        model = speech_mark(0.26, 0.29, COBALT, direction=-1)
        self.play(FadeOut(punish), run_time=0.32)
        self.play(FadeOut(paper), FadeIn(close), FadeIn(observer), run_time=0.94)
        peer = close[-1][0]
        peer_reply = person(0, 0, 1.11, pose="speak", facing=-1, coat="#757D99", student=False)
        peer_reply.move_to(peer)
        self.play(GrowFromCenter(model), Transform(peer, peer_reply), run_time=0.89)
        self.at("she watches")
        self.play(model.animate.move_to(xy(-1.88, 0.23)).scale(1.18),
                  Transform(observer, table_student("speak")), Transform(peer, common_closeup()[-1][0]),
                  run_time=1.59)
        self.finish()


def anxiety():
    return tab("Anxiety", -3.77, 1.56)


class S03ReciprocalLoop(SpokenScene):
    def construct(self):
        close, student = common_closeup(), table_student("speak")
        turn = speech_mark(-1.88, 0.23)
        self.add(close, student, turn)
        self.at("what a speaker brings")
        self.play(FadeOut(turn),
                  Transform(student, person(-3.55, -1.30, 1.56)), run_time=1.58)
        cue = anxiety()
        cue[0].set_fill("#493C62", 1)
        self.at("an anxious speaker", lead=0.84)
        self.play(GrowFromCenter(cue[0]), run_time=0.46)
        self.play(FadeIn(cue[1]), run_time=0.28)
        self.at("avoids eye contact")
        action = link((-1.91, 0.33), (0.21, -0.20), COBALT, angle=-0.28)
        action_label = label("Avoids eye contact", -0.75, 2.47, COBALT, 32)
        self.play(Transform(student, table_student(gaze_down=True)), Create(action), run_time=1.48)
        self.play(FadeIn(action_label), run_time=0.53)
        self.at("the audience reacts")
        reaction = speech_mark(0.69, 0.04, TEAL, direction=-1)
        self.play(GrowFromCenter(reaction), run_time=0.55)
        flat = speech_mark(0.69, -0.12, TEAL, direction=-1, flat=True).stretch(0.30, 1)
        flat_label = label("Flat reaction", 3.52, 2.47, TEAL, 32)
        listeners = close[-1]
        flat_listeners = listeners.copy()
        for figure in flat_listeners:
            figure.rotate(-0.13, about_point=figure.get_bottom())
        self.play(Transform(reaction, flat), Transform(listeners, flat_listeners),
                  FadeIn(flat_label), run_time=1.02)
        self.at("that reaction makes")
        feedback = link((1.17, 0.74), (-2.75, 1.61), TEAL, angle=1.10)
        return_signal = Dot(feedback.get_start(), radius=0.39, color=TEAL)
        self.add(return_signal)
        self.play(Create(feedback), MoveAlongPath(return_signal, feedback), run_time=1.51)
        self.at("more anxious")
        self.play(FadeOut(return_signal), cue[0].animate.set_fill("#534269", 1).set_stroke(width=5),
                  Transform(student, person(-3.74, -1.19, 1.56, pose="speak", gaze_down=True)),
                  run_time=1.65)
        self.at("this three", lead=0.50)
        first = link((-3.86, 1.14), (-3.66, 0.81), VIOLET)
        self.play(Create(first), run_time=0.74)
        self.at("reciprocal determinism")
        loop_name = VGroup(plate(7.30, 0.72, 0, 3.31, "#344255"),
                           label("Reciprocal determinism", 0, 3.31, size=38))
        self.play(FadeIn(loop_name, shift=UP * 0.21), run_time=0.89)
        self.finish()


class S04SelfEfficacy(SpokenScene):
    def construct(self):
        close, cue = common_closeup(), anxiety()
        student = person(-3.74, -1.19, 1.56, pose="speak", gaze_down=True)
        cue[0].set_fill("#534269", 1).set_stroke(width=5)
        self.add(close, student, cue)
        question = tab("Can I do this?", -3.50, 2.61)
        self.at("includes beliefs")
        self.play(swap(cue, question, 0.9), Transform(student, table_student()), run_time=0.91)
        self.at("what you can do")
        self.play(Transform(student, person(-3.34, -0.84, 1.69, pose="stand")), run_time=1.62)
        self.at("means believing")
        turn = speech_mark(-1.94, 1.17).scale(1.28)
        self.play(Transform(student, person(-3.06, -0.84, 1.69, pose="address")),
                  GrowFromCenter(turn), run_time=1.25)
        self.at("a particular task")
        task = label("Opening a talk", 0, 2.97, COBALT)
        self.play(FadeIn(task), run_time=0.55)
        self.at("with the skills", lead=0.55)
        paper = notebook_page()
        belief = on_page(tab("Self-efficacy", -3.05, 0.99, VIOLET, 35))
        persistence = on_page(tab("Persistence", 3.05, 0.99, COBALT, 35))
        returning = person(1.88, -1.23, 1.12, pose="stand").set_z_index(2)
        symbol = person(-3.03, -1.23, 1.12, pose="address").set_z_index(2)
        self.play(FadeOut(VGroup(question, task)), run_time=0.27)
        self.play(FadeOut(VGroup(close, turn)), ReplacementTransform(student, symbol),
                  FadeIn(paper), run_time=0.75)
        self.at("stronger self", lead=1.7)
        self.play(FadeIn(belief), FadeIn(persistence), run_time=0.52)
        relation = on_page(Line(belief.get_right() + RIGHT * 0.14,
                                persistence.get_left() + LEFT * 0.14,
                                color=TEXT, stroke_width=6))
        relation_label = on_page(label("Predictive link", 0, 1.80, size=31))
        self.play(Create(relation), FadeIn(relation_label), run_time=0.76)
        self.at("predicts greater")
        self.play(FadeIn(returning), run_time=0.76)
        self.at("persistence")
        self.play(Transform(returning, person(3.02, -1.23, 1.12, pose="address").set_z_index(2)),
                  run_time=0.97)
        resumed = on_page(speech_mark(4.40, -0.05))
        self.play(GrowFromCenter(resumed), run_time=0.41)
        self.at("a link alone")
        scope = on_page(scope_tag(size=28, color=TEXT).move_to(xy(5.18, -2.67)))
        self.play(FadeIn(scope), run_time=0.73)
        self.finish()


class S05SameStudent(SpokenScene):
    def construct(self):
        rooms = campus()
        student = person(COMMON_X, SEAT_Y - 0.47, 0.96)
        self.add(rooms, student)
        names = label("Walter Mischel and Yuichi Shoda", 0, 3.0, size=35)
        self.at("walter")
        self.play(FadeIn(names), run_time=0.76)
        self.at("looked across settings")
        debate = VGroup(speech_mark(-3.22, -0.34, TEAL), speech_mark(-2.38, -0.10, TEAL, direction=-1))
        self.play(GrowFromCenter(debate), run_time=1.15)
        self.at("expecting lively debate")
        expectation = tab("Expects debate", -3.84, 2.36)
        self.play(FadeOut(names), FadeIn(expectation), run_time=0.72)
        self.at("student speaks up")
        joined = speech_mark(-4.61, -0.30)
        self.play(Transform(student, campus_student("common")), GrowFromCenter(joined), run_time=0.72)
        self.at("with peers")
        self.play(crossing(student, "common", "lecture", 2.00),
                  FadeOut(VGroup(expectation, debate, joined), run_time=0.80))
        self.at("fearing a professor's criticism")
        fear = tab("Fears criticism", 3.79, 2.36)
        self.play(FadeIn(fear), run_time=0.56)
        self.at("she goes quiet")
        self.play(Transform(student, person(LECTURE_X, SEAT_Y - 0.47, 0.96, gaze_down=True)),
                  run_time=1.19)
        self.at("personality can", lead=1.05)
        self.play(crossing(student, "lecture", "common", 1.68), FadeOut(fear, run_time=0.6))
        self.play(GrowFromCenter(joined), run_time=0.50)
        self.at("shifts between", lead=0.55)
        self.play(crossing(student, "common", "lecture", 2.10), FadeOut(joined, run_time=0.5))
        self.finish()


def signature_tracks():
    rows = []
    for y, kind, setting, belief, behavior in [
        (0.87, "common", "Peers", "Expects debate", "Speaks up"),
        (-1.08, "lecture", "Lecture", "Fears criticism", "Stays quiet"),
    ]:
        miniature = room(kind).scale(0.31).move_to(xy(-4.70, y + 0.10))
        cue_label = label(setting, -4.70, y - 0.84, TEAL, 30)
        violet = tab(belief, -0.90, y + 0.10)
        blue = tab(behavior, 3.55, y + 0.10, COBALT)
        first = link((-3.82, y + 0.10), (violet.get_left()[0] - 0.15, y + 0.10), VIOLET)
        second = link((violet.get_right()[0] + 0.15, y + 0.10),
                      (blue.get_left()[0] - 0.15, y + 0.10), COBALT)
        rows.append(on_page(miniature, cue_label, first, violet, second, blue))
    return rows


def sociability_rail():
    return on_page(segment((-4.60, -0.25), (4.60, -0.25), COBALT, 9),
                   Dot(xy(0, -0.25), radius=0.16, color=COBALT),
                   label("Sociability", 0, 0.52, COBALT, 37))


class S06IfThenSignature(SpokenScene):
    def construct(self):
        rooms, student = campus(), campus_student("lecture")
        paper = notebook_page()
        rows = signature_tracks()
        self.add(rooms, student)
        self.at("that repeatable pairing")
        self.play(FadeOut(student), FadeIn(paper),
                  ReplacementTransform(rooms[1], rows[0][0]),
                  ReplacementTransform(rooms[2], rows[1][0]), FadeOut(rooms[0]), run_time=1.31)
        self.at("cue and action")
        self.play(*(FadeIn(row[1]) for row in rows), run_time=0.56)
        signature = on_page(plate(5.70, 0.72, 0, 2.33, "#394457"),
                            label("If–then signature", 0, 2.33, size=39))
        self.at("if then signature", lead=1.25)
        self.play(FadeIn(signature), run_time=0.40)
        self.play(*(GrowArrow(row[2]) for row in rows), run_time=0.71)
        self.at("the cognitive")
        visits = on_page(*(Dot(xy(-3.63, y), radius=0.19, color=TEAL) for y in (0.44, -1.51)))
        self.play(*(GrowFromCenter(dot) for dot in visits), *(FadeIn(row[3]) for row in rows),
                  run_time=0.67)
        self.at("explains it through")
        self.play(visits.animate.shift(RIGHT * 2.73).set_color(VIOLET),
                  *(row[3][0].animate.set_fill("#514569", opacity=1) for row in rows),
                  *(row[3][1].animate.set_color(TEXT) for row in rows), run_time=1.34)
        self.at("what they expect and feel")
        self.play(visits.animate.shift(RIGHT * 4.45).set_color(COBALT),
                  *(GrowArrow(row[4]) for row in rows), run_time=1.06)
        self.play(*(FadeIn(row[5]) for row in rows), run_time=0.63)
        self.at("a trait score")
        rail = sociability_rail()
        top = rail[0].copy().shift(UP * 1.13)
        bottom = rail[0].copy().shift(DOWN * 0.89)
        self.play(FadeOut(VGroup(signature, visits, *[VGroup(row[0], row[1], row[3], row[5]) for row in rows])),
                  run_time=0.33)
        self.play(ReplacementTransform(VGroup(rows[0][2], rows[0][4]), top),
                  ReplacementTransform(VGroup(rows[1][2], rows[1][4]), bottom), run_time=0.76)
        self.play(top.animate.move_to(rail[0]), bottom.animate.move_to(rail[0]), run_time=1.45)
        self.remove(top, bottom)
        self.add(rail[0])
        self.play(GrowFromCenter(rail[1]), FadeIn(rail[2]), run_time=0.79)
        self.play(FadeIn(on_page(scope_tag(size=28, color=TEXT).move_to(xy(5.18, -2.67)))), run_time=0.48)
        self.finish()


def freud_model():
    title = on_page(plate(5.20, 0.72, 0, 2.34, "#394457"),
                    label("Freud’s model", 0, 2.34, size=37))
    portrait = on_page(person(-0.22, -1.83, 0.82))
    portrait.scale(1.43, about_point=portrait.get_bottom())
    drives = on_page(tab("Id", -3.92, 0.78), label("Immediate satisfaction", -3.92, 1.44, VIOLET, 28))
    morals = on_page(tab("Superego", 3.92, 0.78), label("Moral ideals", 3.92, 1.44, VIOLET, 28))
    ego = on_page(tab("Ego", 0, 0.85))
    left_pull = on_page(link((-1.08, 0.84), (-3.16, 0.77), VIOLET))
    right_pull = on_page(link((1.08, 0.84), (2.60, 0.78), VIOLET))
    setting = on_page(room("common").scale(0.28).move_to(xy(4.02, -1.37)),
                      label("Situation", 4.02, -2.39, TEAL, 28))
    toward_room = on_page(link((0.84, 0.14), (3.02, -1.12), TEAL, angle=-0.35))
    return title, portrait, drives, morals, ego, left_pull, right_pull, setting, toward_room


class S07Psychodynamic(SpokenScene):
    def construct(self):
        paper = notebook_page()
        title, portrait, drives, morals, ego, left_pull, right_pull, setting, toward_room = freud_model()
        portrait.scale(1 / 1.30, about_point=portrait.get_bottom())
        self.add(paper, portrait)
        self.at("freud's psychodynamic", lead=0.62)
        self.play(FadeIn(title), run_time=0.75)
        self.at("conflicts outside awareness", lead=0.12)
        self.play(Create(left_pull), Create(right_pull),
                  portrait.animate.scale(1.30, about_point=portrait.get_bottom()), run_time=1.15)
        self.at("drives seeking")
        self.play(FadeOut(right_pull), FadeIn(drives[1], shift=LEFT * 0.80),
                  portrait.animate.shift(LEFT * 0.37), run_time=1.25)
        self.at("the id")
        self.play(FadeIn(drives[0], shift=LEFT * 0.20), run_time=0.56)
        self.at("the superego")
        self.play(FadeIn(morals[0]), run_time=0.73)
        self.at("learned moral ideals")
        self.play(FadeIn(morals[1]), Create(right_pull), portrait.animate.shift(RIGHT * 0.74), run_time=1.42)
        self.at("the ego")
        self.play(FadeIn(ego), run_time=0.49)
        self.at("negotiates between")
        self.play(ego.animate.shift(LEFT * 0.19), run_time=0.71)
        self.at("drives ideals", lead=-0.64)
        self.play(ego.animate.shift(RIGHT * 0.19), portrait.animate.shift(LEFT * 0.37), run_time=0.89)
        self.at("what the situation allows")
        self.play(GrowFromCenter(setting[0]), Create(toward_room), run_time=1.10)
        self.play(FadeIn(setting[1]), run_time=0.47)
        self.finish()


def denial_fold():
    fold = plate(4.42, 1.58, 3.71, -1.40, "#485570", edge=PAGE_EDGE).set_z_index(4)
    denial = on_page(plate(4.42, 0.65, 3.71, -0.19, "#4A3B63"),
                     label("Denial", 3.71, -0.19, VIOLET, 35))
    return fold, denial


class S08Defenses(SpokenScene):
    def construct(self):
        paper = notebook_page()
        title, portrait, drives, morals, ego, left_pull, right_pull, setting, toward_room = freud_model()
        self.add(paper, title, portrait, drives, morals, ego, left_pull, right_pull, setting, toward_room)
        self.at("when conflict", lead=0.48)
        self.play(FadeOut(VGroup(setting, toward_room)),
                  left_pull.animate.set_stroke(width=11),
                  right_pull.animate.set_stroke(width=11),
                  portrait.animate.scale(0.90).shift(DOWN * 0.16), run_time=1.21)
        self.at("causes anxiety")
        anxious = on_page(tab("Anxiety", 0, 0.85))
        self.play(swap(ego, anxious, 0.78), run_time=0.78)
        thought = on_page(tab("Threatening thought", -3.00, -1.78, VIOLET, 31))
        self.at("the ego can")
        self.play(FadeIn(thought), run_time=0.52)
        defense_x = -3.60
        self.at("can redirect")
        self.play(thought.animate.move_to(xy(defense_x, -1.37)), run_time=1.72)
        self.at("called defenses")
        defense = on_page(plate(4.09, 1.08, defense_x, -1.37, "#3E3656"),
                          label("Defenses", defense_x, -1.37, VIOLET, 36))
        self.play(swap(thought, defense, 0.78), run_time=0.78)
        self.at("in denial")
        fold, denial = denial_fold()
        reality = on_page(tab("Painful reality", 3.71, -1.40, VIOLET, 31))
        self.play(FadeOut(defense), FadeIn(denial), FadeIn(reality), run_time=0.47)
        self.at("painful reality", lead=0.12)
        self.play(FadeOut(reality), run_time=0.34)
        edge = fold.copy().stretch(0.07, 0, about_point=xy(5.92, -1.40))
        self.add(edge)
        self.play(Transform(edge, fold), run_time=0.74)
        self.finish()


def self_outline(x, color=VIOLET, opacity=0.9):
    """Two copies of the student's profile represent two views of herself."""
    outline = VGroup(
        ArcBetweenPoints(xy(-0.31, 1.05), xy(0.30, 1.30), angle=-4.1, color=color, stroke_width=4),
        Polygon(xy(-0.24, 0.89), xy(0.22, 0.89), xy(0.42, 0.46),
                xy(0.60, 0.33), xy(0.56, 0.18), xy(0.24, 0.30), xy(0.25, -0.23),
                xy(0.61, -0.29), xy(0.62, -1.08), xy(0.36, -1.08),
                xy(0.31, -0.58), xy(-0.30, -0.52), xy(-0.41, 0.27),
                color=color, stroke_width=4, fill_color=color, fill_opacity=0.25),
        RoundedRectangle(width=0.22, height=0.18, corner_radius=0.025,
                         color=color, stroke_width=3).move_to(xy(0.10, 0.74)),
    ).set_stroke(opacity=opacity)
    return outline.scale(1.20, about_point=ORIGIN).shift(xy(x, -0.78)).set_z_index(2)


def rogers_views(aligned=False):
    title = on_page(label("Rogers’s view", 0, 2.36, size=37))
    current = self_outline(-3.65 if not aligned else -1.50)
    ideal = self_outline(-0.35 if not aligned else -1.33, color="#DBC6FF")
    if aligned:
        current[1].set_fill(opacity=0.70)
        ideal[1].set_fill(opacity=0.70)
    table = on_page(room("common").scale(0.48).move_to(xy(3.65, -0.54)))
    return title, current, ideal, table


def congruence_caption(x=-1.40):
    return on_page(label("Congruence", x, -2.75, VIOLET, 34))


class S09Humanistic(SpokenScene):
    def construct(self):
        paper = notebook_page()
        title, portrait, drives, morals, ego, left_pull, right_pull, _, _ = freud_model()
        portrait.scale(0.90).shift(DOWN * 0.16)
        left_pull.set_stroke(width=11)
        right_pull.set_stroke(width=11)
        model = VGroup(title, portrait, drives, morals, on_page(tab("Anxiety", 0, 0.85)),
                       left_pull, right_pull)
        fold, denial = denial_fold()
        leaving = VGroup(model, fold, denial)
        self.add(paper, leaving)
        self.at("humanistic theories")
        title, current, ideal, table = rogers_views()
        self.play(FadeOut(leaving), run_time=0.49)
        self.play(FadeIn(table), FadeIn(current), run_time=1.25)
        self.at("carl rogers called")
        self.play(FadeIn(title), FadeIn(ideal), run_time=0.68)
        current_label = on_page(label("Current self-view", -3.97, 1.68, VIOLET, 30))
        ideal_label = on_page(label("Ideal self", -0.17, 1.68, VIOLET, 30))
        self.at("your picture of yourself")
        self.play(FadeIn(current_label), current[1].animate.set_fill(opacity=0.50), run_time=0.62)
        self.play(FadeIn(ideal_label), run_time=0.62)
        self.at("congruence")
        congruence = congruence_caption(-2.0)
        self.play(FadeIn(congruence), run_time=0.57)
        self.at("how closely")
        comparison = on_page(segment((-3.65, -2.31), (-0.35, -2.31), VIOLET, 5))
        current_x = -2.89
        current_shift = RIGHT * (current_x + 3.65)
        current_tick = on_page(segment((current_x, -2.42), (current_x, -2.20), VIOLET, 5))
        ideal_tick = on_page(segment((-0.35, -2.42), (-0.35, -2.20), "#DBC6FF", 5))
        self.play(Create(comparison), run_time=0.52)
        self.at("your current self")
        closer_current = current.copy().shift(current_shift)
        closer_current[1].set_fill(opacity=0.70)
        self.play(Transform(current, closer_current), current_label.animate.shift(current_shift),
                  comparison[0].animate.put_start_and_end_on(xy(current_x, -2.31), xy(-0.35, -2.31)),
                  Create(current_tick), run_time=0.68)
        self.at("who you want to be")
        self.play(Create(ideal_tick), ideal[1].animate.set_fill(opacity=0.70), run_time=0.70)
        self.at("that acceptance", lead=0.24)
        acceptance = label("Acceptance without conditions", 3.30, 0.98, TEXT, 28)
        welcome = on_page(speech_mark(1.84, -0.45, TEAL, direction=-1).scale(1.28),
                          VGroup(plate(acceptance.width + 0.38, 0.67, 3.30, 0.98, "#345158"),
                                 acceptance))
        listener = table[0][-1][0]
        gesture = person(0, 0, 0.37, pose="speak", facing=-1, coat="#757D99", student=False)
        gesture.move_to(listener).set_z_index(2)
        self.play(GrowFromCenter(welcome[0]), Transform(listener, gesture),
                  FadeIn(welcome[1]), run_time=0.76)
        self.at("helps bring them together")
        self.play(FadeOut(VGroup(current_label, ideal_label, comparison, current_tick, ideal_tick)), run_time=0.35)
        self.play(current.animate.shift(RIGHT * 2.15 - current_shift), ideal.animate.shift(LEFT * 0.98),
                  congruence.animate.shift(RIGHT * 0.60), run_time=1.52)
        self.finish()


def diary():
    paper = notebook_page()
    panels = TwoPanel("With peers", "In lectures", colors=(TEAL, TEAL),
                      top=1.78, bottom=-2.78, gap=0.48, width=11.94, size=33).set_z_index(2)
    rooms = VGroup(room("common").scale(0.42).move_to(xy(-3.08, 0.13)),
                   room("lecture").scale(0.42).move_to(xy(3.08, 0.13))).set_z_index(2)
    tray = on_page(*(plate(3.60, 0.60, x, -1.37, "#3B465B") for x in (-3.1, 3.1)))
    bars = on_page(*(plate(2.78, 0.21, x, -1.98, TEAL, 0.06)
                     for x in (-3.1, 3.1)))
    times = on_page(*(label("Equal time", x, -2.42, TEAL, 28) for x in (-3.1, 3.1)))
    return paper, panels, rooms, tray, bars, times


def test_question():
    return question_card("What would weaken it?", y=2.41, size=39, color=TEXT).set_z_index(2)


class S10TestQuestion(SpokenScene):
    def construct(self):
        paper, panels, rooms, tray, bars, times = diary()
        title, current, ideal, table = rogers_views(aligned=True)
        congruence = congruence_caption()
        self.add(paper, title, current, ideal, table, congruence)
        scales, marks = VGroup(), VGroup()
        for x, color in ((-2.23, VIOLET), (-0.57, "#DBC6FF")):
            scales.add(on_page(segment((x - 0.65, -2.34), (x + 0.65, -2.34), color, 3),
                               *(segment((x + offset, -2.43), (x + offset, -2.25), color, 3)
                                 for offset in (-0.65, 0, 0.65))))
            marks.add(Dot(xy(x + 0.30, -2.34), radius=0.085, color=color).set_z_index(2))
        self.at("with clearly defined", lead=0.0)
        self.play(*(Create(scale) for scale in scales), run_time=0.62)
        self.at("measure that alignment")
        self.play(*(GrowFromCenter(mark) for mark in marks), run_time=0.62)
        self.play(VGroup(current, ideal, congruence, scales, marks).animate.shift(LEFT * 1.20),
                  run_time=0.94)
        self.at("let's test", lead=0.33)
        self.play(FadeOut(VGroup(title, table, current, ideal, congruence, scales, marks)), run_time=0.43)
        self.play(Create(panels.left_frame), Create(panels.right_frame), FadeIn(rooms), run_time=1.29)
        self.play(FadeIn(panels.left_head), FadeIn(panels.right_head), run_time=0.61)
        self.at("we predict")
        prediction = question_card("More speech with peers", y=2.41, size=39, color=COBALT).set_z_index(2)
        self.play(FadeIn(prediction), run_time=1.05)
        self.at("more often")
        self.play(FadeIn(tray), run_time=0.70)
        self.at("tracks each room")
        self.play(*(GrowFromEdge(bar, LEFT) for bar in bars), run_time=1.05)
        self.at("equal periods")
        self.play(FadeIn(times), run_time=0.66)
        self.at("which result")
        self.play(swap(prediction, test_question(), 0.89), run_time=0.89)
        self.at("against the prediction")
        focus = on_page(*(SurroundingRectangle(cell, color=COBALT, stroke_width=5,
                                                buff=0.07, corner_radius=0.09) for cell in tray))
        self.play(*(Create(frame) for frame in focus), run_time=0.63)
        self.play(FadeOut(focus), run_time=0.68)
        self.finish()


class S11TestPause(Scene):
    def construct(self):
        self.add(*diary(), test_question())
        self.wait(4.5)


def tallies(x):
    return VGroup(*(segment((x + offset, -1.53), (x + offset, -1.20), COBALT, 5)
                    for offset in (-0.72, -0.37, -0.02, 0.33, 0.68))).set_z_index(2)


def result_sketches():
    cases = []
    for x, words, longer in [(-3.00, "Just as often", False), (3.00, "More often in lectures", True)]:
        peers = label("Peers", x, 0.37, TEAL, 28).align_to(xy(x - 1.90, 0), LEFT)
        lecture = label("Lecture", x, -0.84, TEAL, 28).align_to(peers, LEFT)
        left = VGroup(*tallies(x)[:3]).next_to(peers, DOWN, buff=0.16, aligned_edge=LEFT)
        right = VGroup(*tallies(x)[:5 if longer else 3]).next_to(lecture, DOWN, buff=0.16, aligned_edge=LEFT)
        cases.append(on_page(plate(5.25, 3.68, x, -0.29, FLOOR, edge=PAGE_EDGE),
                             label(words, x, 1.03, size=30), peers, lecture, left, right))
    return cases


class S12RevealAndReturn(SpokenScene):
    def construct(self):
        paper, panels, rooms, tray, bars, times = diary()
        ask = test_question()
        self.add(paper, panels, rooms, tray, bars, times, ask)
        possible = question_card("Possible results", y=2.41, size=38, color=TEXT).set_z_index(2)
        peer, lecture = tallies(-3.1), tallies(3.1)
        self.at("speaking just as often")
        self.play(swap(ask, possible, 0.63), run_time=0.63)
        self.play(LaggedStart(*(Create(mark) for mark in peer[:3]), lag_ratio=0.24),
                  LaggedStart(*(Create(mark) for mark in lecture[:3]), lag_ratio=0.24),
                  run_time=1.38)
        self.at("or more often")
        self.play(LaggedStart(*(Create(mark) for mark in lecture[3:]), lag_ratio=0.36), run_time=0.98)
        weakens = question_card("Counts against prediction", y=2.41, size=38, color=TEXT).set_z_index(2)
        self.at("would count against it")
        self.play(swap(possible, weakens, 0.73), run_time=0.73)
        self.at("is falsifiable")
        cases = result_sketches()
        self.play(FadeOut(VGroup(panels, rooms, tray, *peer[:3], lecture, bars, times)), run_time=0.60)
        self.play(FadeIn(cases[0], shift=DOWN * 0.21), run_time=0.67)
        self.play(FadeIn(cases[1], shift=DOWN * 0.21), run_time=0.67)
        could = question_card("Could count against it", y=2.41, size=38, color=TEXT).set_z_index(2)
        self.at("could count against it")
        self.play(swap(weakens, could, 0.64), run_time=0.64)
        self.at("fits every outcome")
        self.play(FadeOut(could), run_time=0.58)
        nothing = on_page(label("Nothing to check", 0, 0.24, size=42))
        self.at("leaves nothing to check")
        self.play(swap(VGroup(*cases), nothing, 0.86), run_time=0.86)
        self.at("at the doorway")
        backdrop, student = campus(), campus_student("common")
        self.play(FadeOut(nothing), run_time=0.27)
        self.play(FadeOut(paper), FadeIn(backdrop), FadeIn(student), run_time=0.73)
        entries = VGroup(plate(0.72, 0.39, -0.44, 1.46, PAPER, edge=TEAL),
                         plate(0.72, 0.39, 0.44, 1.46, PAPER, edge=TEAL))
        self.at("look for the same switch")
        self.play(crossing(student, "common", "lecture", 2.41),
                  FadeIn(entries, run_time=1.0))
        self.finish()


class S13End(EndCard):
    LINE = "Predictable shifts across settings can reveal a stable personality pattern."
