"""Matching Coping to the Stressor, staged at two adjoining desks.

Gold is the demand, violet is the student's judgment or worry, coral is the
body alarm, and teal is coping and recovery. White is neutral writing.
The wide study view is a close-up of the same shared planner.
"""

from bp_parts import *
from bp_parts import fit_text, question_card, swap
from bp_style import EndCard, SpokenScene, TitleCard


VIOLET = "#A888E0"
CORAL = RED
NAVY = "#19263A"
WALL = "#21334B"
DESK = "#344A60"
DESK_EDGE = "#45617B"
COVER = "#253B54"
PAPER = "#354A60"
PAPER_LIGHT = "#3B5268"
PAGE_EDGE = "#63798D"
SKIN = "#A77059"
FRIEND_SKIN = "#D6A08E"
STUDENT_HAIR = "#2A2029"
FRIEND_HAIR = "#3B262B"
STUDENT_TOP = "#536581"
FRIEND_TOP = "#466D80"

DESK_BOOK = (-0.24, -1.09, 0)
BOOKMARK = (-1.99, -1.16, 0)
BOOKMARK_IN = (-1.55, -1.16, 0)
ALARM = (4.55, 0.52, 0)
QUESTION = "What does each change?"
TRIAL_ASSIGNMENT = ((1, 0, 2, 0), (2, 1, 1, 0))


def p(x, y):
    return np.array([x, y, 0.0])


def panel(w, h, x, y, fill, edge=None, radius=0.14, stroke=2.0):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, fill_color=fill,
        fill_opacity=1, stroke_color=edge or fill, stroke_width=stroke if edge else 0,
    ).move_to(p(x, y))


def path(points, color, width=4, fill=None, smooth=False):
    line = VMobject(stroke_color=color, stroke_width=width)
    vertices = [p(x, y) for x, y in points]
    if smooth:
        line.set_points_smoothly(vertices)
    else:
        line.set_points_as_corners(vertices)
    if fill:
        line.set_fill(fill, opacity=1)
    return line


def paper_text(text, x, y, size=36, color=TEXT, width=10.2):
    return fit_text(text, max_w=width, size=size, min_size=28, color=color, weight=MEDIUM).move_to(p(x, y))


def heading(text, color=TEXT):
    return paper_text(text, 0, 3.22, 43, color)


def background():
    wall = panel(13.0, 6.88, 0, 0, NAVY, radius=0.36)
    bay = panel(4.95, 3.04, -3.15, 0.19, WALL, radius=0.18)
    other_bay = bay.copy().shift(RIGHT * 6.30)
    rail = Line(p(-6.43, -0.22), p(6.43, -0.22), color=DESK_EDGE, stroke_width=2)
    return VGroup(wall, bay, other_bay, rail).set_z_index(-6)


def desks():
    units = VGroup()
    for x in (-3.15, 3.15):
        rim = Polygon(p(x - 2.62, -2.33), p(x + 2.62, -2.33), p(x + 2.60, -2.59),
                      p(x - 2.60, -2.59), color=DESK_EDGE, fill_color=NAVY, fill_opacity=1, stroke_width=2)
        top = Polygon(p(x - 2.22, -0.45), p(x + 2.22, -0.45), p(x + 2.62, -2.33),
                      p(x - 2.62, -2.33), color=DESK_EDGE, fill_color=DESK, fill_opacity=1, stroke_width=2)
        legs = VGroup(*(panel(0.22, 0.65, x + dx, -2.86, DESK_EDGE, radius=0.06)
                        for dx in (-2.13, 2.13)))
        units.add(VGroup(legs, rim, top))
    return units.set_z_index(1)


def person(friend=False, pose="rest"):
    x = -3.15 if friend else 3.15
    skin = FRIEND_SKIN if friend else SKIN
    hair = FRIEND_HAIR if friend else STUDENT_HAIR
    cloth = FRIEND_TOP if friend else STUDENT_TOP
    toward = 1 if friend else -1
    tilt, rise = {
        "rest": (-0.14, -0.14), "offer": (0.29, 0.04), "listen": (0.11, 0.13),
        "talk": (0.28, 0.15), "laptop": (0.0, 0.0), "worry": (-0.35, 0.20),
    }[pose]
    chin_x = x + tilt * toward
    torso = Polygon(
        p(x - 1.48, -0.47), p(x - 1.19 + tilt * toward, 0.63 + rise),
        p(chin_x - 0.57, 0.93 + rise), p(chin_x + 0.57, 0.93 + rise),
        p(x + 1.20 + tilt * toward, 0.64 + rise), p(x + 1.48, -0.47),
        color=cloth, fill_color=cloth, fill_opacity=1, stroke_width=8,
    ).set_joint_type(LineJointType.ROUND)
    collar = panel(0.49, 0.59, chin_x, 0.96 + rise, skin, radius=0.15)
    at = p(chin_x, 1.59 + rise)
    face = Ellipse(width=1.63, height=1.72, fill_color=skin, fill_opacity=1,
                   stroke_color=hair, stroke_width=3).move_to(at)
    crest = Arc(radius=0.76 if friend else 0.78, start_angle=0.17 if friend else 0.06,
                angle=2.87 if friend else 3.15, arc_center=at + UP * 0.05,
                color=hair, stroke_width=18 if friend else 19)
    if friend:
        tuft = path([(-0.66, 0.28), (-0.38, 0.48), (-0.11, 0.37), (0.33, 0.58)], hair, 9).shift(at)
    else:
        tuft = VGroup(*(Dot(at + p(dx, dy), radius=0.17, color=hair)
                        for dx, dy in [(-0.51, 0.48), (-0.24, 0.57), (0.02, 0.60), (0.30, 0.55), (0.53, 0.44)]))
    eyes = VGroup(*(Dot(at + p(dx + 0.07 * toward, -0.11), radius=0.057, color=hair)
                    for dx in (-0.27, 0.27)))
    if pose == "worry":
        mouth = Line(at + p(-0.14, -0.40), at + p(0.14, -0.37), color=hair, stroke_width=3)
    else:
        mouth = ArcBetweenPoints(at + p(-0.15, -0.34), at + p(0.15, -0.34),
                                 angle=0.7, color=hair, stroke_width=3)
    head = VGroup(face, crest, tuft, eyes, mouth)
    arms = {
        "rest": (1.06, -0.78, 1.28, -0.94),
        "offer": (1.25, -0.55, 2.08, -0.99),
        "listen": (0.94, -0.31, 0.84, 0.91),
        "talk": (1.16, -0.44, 1.64, 0.26),
        "laptop": (1.00, -0.48, 1.38, -0.28),
        "worry": (1.28, -0.31, 0.98, 0.86),
    }
    elbow_x, elbow_y, hand_x, hand_y = arms[pose]
    shoulder = (x + toward * 0.77, 0.71)
    elbow = (x + toward * elbow_x, elbow_y)
    hand_xy = (x + toward * hand_x, hand_y)
    sleeve = path([shoulder, elbow], cloth, 22)
    forearm = path([elbow, hand_xy], skin, 13)
    hand = Ellipse(width=0.32, height=0.23, color=skin, stroke_width=0,
                   fill_opacity=1).rotate(toward * 0.25).move_to(p(*hand_xy))
    if pose in ("offer", "listen", "talk"):
        head.rotate(-toward * (0.10 if pose == "listen" else 0.045))
    outer_sleeve = path([(x - toward * 0.74, 0.58), (x - toward * 1.17, -0.36),
                         (x - toward * 1.08, -0.77)], cloth, 20, smooth=True)
    chair = panel(2.85, 2.42, x, 0.11, "#30475F", radius=0.34)
    return VGroup(torso, collar, head, VGroup(chair.set_z_index(-1), outer_sleeve), VGroup(sleeve, forearm, hand).set_z_index(2))


def heartbeat(calm=False):
    if calm:
        points = [(-0.48, 0), (-0.19, 0), (-0.01, 0.20), (0.12, -0.14), (0.25, 0), (0.48, 0)]
    else:
        points = [(-0.64, 0), (-0.36, 0), (-0.21, 0.23), (-0.04, -0.29),
                  (0.15, 0.46), (0.31, -0.07), (0.43, 0), (0.62, 0)]
    trace = path(points, CORAL, 5).shift(p(*ALARM[:2]))
    plate = panel(1.54, 0.87, *ALARM[:2], NAVY, CORAL, radius=0.21)
    return VGroup(plate, trace).set_z_index(5)


def breath():
    return VGroup(
        path([(-0.43, 0.06), (-0.19, 0.15), (0.10, 0.15), (0.41, 0.06)], TEAL, 4, smooth=True),
        path([(-0.32, -0.12), (-0.14, -0.06), (0.11, -0.06), (0.29, -0.12)], TEAL, 4, smooth=True),
    ).move_to(p(4.90, 1.36)).set_z_index(5)


def laptop(cracked=True, angle=0, focus=False, repaired=False):
    shell = panel(2.86, 1.70, 2.74, 0.00, "#202C43", "#7C8FA4", radius=0.13)
    screen_ink = "#44646A" if repaired else "#526479" if focus else "#192941"
    sheen_ink = "#56838A" if repaired else "#687B8C" if focus else "#223756"
    screen = panel(2.60, 1.44, 2.74, 0.00, screen_ink, radius=0.07)
    sheen = Polygon(p(1.50, 0.65), p(3.41, 0.65), p(2.68, -0.63), p(1.50, -0.63),
                    stroke_width=0, fill_color=sheen_ink, fill_opacity=1)
    base = panel(3.12, 0.18, 2.74, -0.89, "#71889E", radius=0.07)
    crack = VGroup(
        path([(3.55, 0.68), (3.35, 0.31), (3.09, 0.36), (2.91, -0.02),
              (2.65, 0.08), (2.46, -0.30), (2.04, -0.62)], GOLD, 5),
        path([(2.91, -0.02), (3.05, -0.30), (3.45, -0.42)], GOLD, 3),
        path([(2.65, 0.08), (2.45, 0.44), (2.13, 0.51)], GOLD, 2.5),
    )
    crack.set_opacity(1 if cracked else 0)
    computer = VGroup(shell, screen, sheen, base, crack)
    anchor = base.get_center()
    if focus:
        computer.scale(1.20, about_point=anchor)
    return computer.rotate(angle, about_point=anchor).set_z_index(3)


def blank_book(wide=False):
    width, height, center = (11.32, 5.62, (0, -0.30, 0)) if wide else (3.10, 1.33, DESK_BOOK)
    pad = 0.18 if wide else 0.075
    x, y, _ = center
    cover = panel(width, height, x, y - pad / 2, COVER, "#7892A9", radius=pad * 1.35)
    edges = panel(width - pad, height - pad, x, y + pad * 0.10, PAGE_EDGE, radius=pad)
    sheet = panel(width - pad * 2, height - pad * 2, x, y + pad * 0.38, PAPER, radius=pad)
    spine = panel(pad * 0.68, pad * 2.28, x, y - height / 2 + pad * 1.25, COVER, radius=pad * 0.32)
    return VGroup(cover, edges, sheet, spine).set_z_index(4)


def essay_lines(planned=False):
    if planned:
        rows = VGroup(*[
            VGroup(Square(side_length=0.13, stroke_color=TEAL, stroke_width=2.5).move_to(p(x, y)),
                   Line(p(x + 0.14, y), p(x + 0.56, y), color=TEAL, stroke_width=3))
            for x, y in [(-1.25, -1.30), (-0.43, -1.30), (0.39, -1.30)]
        ])
    else:
        rows = VGroup(*[
            Line(p(-1.36, y), p(end, y), stroke_width=3, color=GOLD).set_opacity(0.80)
            for y, end in [(-1.21, 0.84), (-1.36, 0.76), (-1.50, 0.69)]
        ])
    return rows.set_z_index(5)


def bookmark(pos=BOOKMARK):
    x, y, _ = pos
    return Polygon(
        p(x - 0.17, y + 0.11), p(x + 0.17, y + 0.11), p(x + 0.17, y - 0.47),
        p(x, y - 0.36), p(x - 0.17, y - 0.47),
        fill_color=TEAL, fill_opacity=1, stroke_width=0,
    ).set_z_index(5)


def classroom(friend="rest", student="laptop", cracked=True, angle=0):
    """Build the stable classroom landmarks and the actors' requested poses."""
    return VGroup(background(), person(True, friend), person(False, student), desks(), laptop(cracked, angle))


def desk_planner(planned=False):
    book = blank_book()
    deadline = paper_text("Essay deadline", DESK_BOOK[0], -0.90, size=30, color=GOLD, width=2.74)
    deadline.set_z_index(5)
    return VGroup(book, deadline, essay_lines(planned))


def predict_world():
    return VGroup(classroom("listen", "talk", cracked=False), desk_planner(), bookmark(), heartbeat())


def predict_question():
    card = question_card(QUESTION, y=3.13, size=49, color=TEXT).shift(RIGHT * 0.50)
    plate = panel(card.question.width + 0.85, 0.90, 0, 3.13, "#53667D", radius=0.19)
    card.add_to_back(plate)
    return card


def wide_room():
    return VGroup(background(), desks()), blank_book(wide=True)


def seated_figures(room):
    return VGroup(room[1], room[2], room[4])


def page_turn(scene, book, run_time=1.35, page_color=PAPER_LIGHT):
    """Turn a sheet across the planner without moving its binding."""
    sheet = book[2]
    left, right = sheet.get_left()[0], sheet.get_right()[0]
    bottom, top = sheet.get_bottom()[1], sheet.get_top()[1]
    page = Polygon(p(right, bottom + 0.12), p(right, top - 0.12),
                   p(right - 1.08, top - 0.04), p(right - 0.82, bottom + 0.19),
                   stroke_width=0, fill_color=page_color, fill_opacity=1).set_z_index(5)
    spread = Polygon(p(0.28, bottom + 0.08), p(0.85, top - 0.02),
                     p(-0.72, top - 0.02), p(-0.38, bottom + 0.05),
                     stroke_width=0, fill_color=PAGE_EDGE, fill_opacity=1).set_z_index(5)
    landing = Polygon(p(left + 0.06, bottom + 0.05), p(left + 0.06, top - 0.03),
                      p(left + 0.07, top - 0.03), p(left + 0.07, bottom + 0.05),
                      stroke_width=0, fill_color=PAPER, fill_opacity=1).set_z_index(5)
    scene.add(page)
    scene.play(Succession(Transform(page, spread), Transform(page, landing)), run_time=run_time)
    scene.remove(page)


def profiles(x, y, color=TEAL, scale=1):
    people = VGroup()
    for offset in (-0.49, 0.49):
        head = Dot(p(offset, 0.29), radius=0.22, color=color)
        shoulders = path([(offset - 0.38, -0.39), (offset - 0.27, -0.08),
                          (offset + 0.27, -0.08), (offset + 0.38, -0.39),
                          (offset - 0.38, -0.39)], color, 0, color, smooth=True)
        people.add(VGroup(head, shoulders))
    link = Line(p(-0.21, -0.13), p(0.21, -0.13), color=color, stroke_width=6)
    return VGroup(link, people).scale(scale).move_to(p(x, y)).set_z_index(6)


def moon_icon(x, y):
    moon = Difference(Circle(radius=0.62), Circle(radius=0.58).shift(p(0.32, 0.20)))
    moon.set_style(fill_color=TEAL, fill_opacity=1, stroke_width=0)
    return moon.move_to(p(x, y)).set_z_index(6)


def shoe_icon(x, y):
    sole = path([(-0.77, -0.20), (-0.69, 0.42), (-0.30, 0.38), (-0.15, 0.04),
                 (0.61, -0.01), (0.80, -0.16), (0.70, -0.33), (-0.74, -0.33),
                 (-0.77, -0.20)], TEAL, 0, TEAL)
    laces = path([(-0.19, 0.12), (-0.35, -0.07), (-0.08, 0.01)], PAPER, 4)
    return VGroup(sole, laces).move_to(p(x, y)).set_z_index(6)


def badge(kind):
    if kind == 0:
        return Dot(radius=0.10, color=NAVY)
    if kind == 1:
        return Square(side_length=0.18, color=NAVY, stroke_width=2)
    return Triangle(color=NAVY, stroke_width=2).scale(0.105)


def volunteer_card(kind, x, y):
    stock = panel(0.72, 0.91, 0, 0, "#D6E2ED", "#7892A9", radius=0.09, stroke=1.6)
    symbol = badge(kind).move_to(p(0, 0.11))
    line = Line(p(-0.16, -0.22), p(0.16, -0.22), color=DESK_EDGE, stroke_width=2)
    return VGroup(stock, symbol, line).move_to(p(x, y)).set_z_index(6)


def trial_groups(assignments=TRIAL_ASSIGNMENT):
    return VGroup(*[
        VGroup(*[volunteer_card(kind, x + offset, 0.24)
                 for kind, offset in zip(kinds, (-1.32, -0.44, 0.44, 1.32))])
        for x, kinds in zip((-2.70, 2.70), assignments)
    ])


def groups_by_symbol():
    return trial_groups(tuple(tuple(sorted(kinds)) for kinds in TRIAL_ASSIGNMENT))


def routine_icons():
    icons = VGroup()
    for x, span in [(-2.70, 0.59), (2.70, 0.38)]:
        curve = path([(-0.82, 0), (-span, 0), (0, 0.40), (span, 0), (0.82, 0)],
                     TEAL, 5, smooth=True)
        icons.add(curve.move_to(p(x, -1.02)))
    return icons.set_z_index(6)


def study_papers():
    pages = VGroup()
    for i in range(12):
        page = panel(2.05, 2.28, 0, 0, PAPER_LIGHT, "#AFC0D0", radius=0.11, stroke=1.6)
        lines = VGroup(*[Line(p(-0.60, y), p(end, y), color="#B4C3D1", stroke_width=2)
                         for y, end in [(0.47, 0.59), (0.14, 0.51), (-0.19, 0.37)]])
        pages.add(VGroup(page, lines).rotate((i - 5.5) * -0.064).shift(p((i - 5.5) * 0.31, 0.12)))
    return pages.set_z_index(6)


class S00Hook(SpokenScene):
    def construct(self):
        room = classroom(angle=-0.075)
        book = desk_planner()
        alarm = heartbeat()
        self.add(room, book[0], book[2])
        self.at("Long strain")
        self.play(Create(alarm), room[2].animate.become(person(False, "talk")),
                  run_time=2.30)
        self.at("What can you change")
        self.play(room[4].animate.become(laptop(angle=0.19, focus=True)),
                  room[2].animate.become(person(False, "laptop")), run_time=1.55)
        self.at("cracked laptop screen")
        self.play(room[4].animate.become(laptop(angle=-0.19, focus=True)), run_time=2.62)
        self.at("student can get")
        slip = panel(1.48, 0.63, 4.38, -1.38, TEAL, radius=0.08).set_z_index(2)
        self.play(room[4].animate.become(laptop()), room[2].animate.become(person(False, "offer")),
                  FadeIn(slip, shift=LEFT * 0.70), run_time=1.75)
        self.at("deadline stays")
        self.play(FadeOut(slip), FadeIn(book[1], shift=UP * 0.11),
                  book[0][2].animate.set_fill("#614B29"), run_time=0.85)
        self.at("worry is something")
        worry = VGroup(Dot(p(2.10, 1.36), radius=0.07, color=VIOLET),
                       Dot(p(1.88, 1.59), radius=0.12, color=VIOLET),
                       Dot(p(1.52, 1.88), radius=0.23, color=VIOLET)).set_z_index(5)
        self.play(LaggedStart(*(GrowFromCenter(dot) for dot in worry), lag_ratio=0.19),
                  room[2].animate.become(person(False, "worry")), run_time=1.06)
        self.play(FadeOut(worry), room[2].animate.become(person(False, "laptop")),
                  book[0][2].animate.set_fill(PAPER), run_time=0.90)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Stress, Health and Coping"
    TITLE = "Matching Coping to the Stressor"

    def construct(self):
        room = classroom()
        title = fit_text(self.TITLE, max_w=11.45, size=53, min_size=36, font=TITLE_FONT).move_to(p(0, 3.04))
        self.add(room, desk_planner(), heartbeat(), title)
        self.play(title.animate.shift(UP * 0.08),
                  room[4].animate.become(laptop(angle=0.15, focus=True)), run_time=0.85)
        self.play(room[4].animate.become(laptop()), run_time=0.70)
        self.wait(0.45)


class S02TwoTargets(SpokenScene):
    def construct(self):
        room = classroom()
        alarm = heartbeat()
        slip = panel(1.48, 0.63, 4.38, -1.38, TEAL, radius=0.08).set_z_index(2)
        self.add(room, desk_planner(), alarm)
        self.at("Changing the demand")
        self.play(FadeIn(slip, shift=LEFT * 0.74),
                  room[4].animate.become(laptop(focus=True)), run_time=1.55)
        repair = heading("Problem-focused coping", TEAL)
        self.at("called problem")
        self.play(FadeIn(repair), run_time=0.65)
        self.at("Repairing the screen")
        self.play(room[4].animate.become(laptop(False, focus=True, repaired=True)),
                  FadeOut(slip, shift=UP * 0.35), run_time=2.55)
        self.at("Managing the feelings")
        inhale = breath().scale(1.80)
        self.play(FadeOut(repair), Create(inhale),
                  room[4].animate.become(laptop(False)), run_time=1.45)
        self.at("body alarm is", lead=0.08)
        feeling = heading("Emotion-focused coping", TEAL)
        self.wait(0.53)
        self.play(FadeIn(feeling), run_time=0.55)
        self.at("few slow breaths", lead=0.30)
        self.play(room[2].animate.become(person(False, "talk")),
                  inhale.animate.stretch(1.35, 0).shift(UP * 0.21), run_time=1.12)
        self.play(room[2].animate.become(person(False, "laptop")),
                  FadeOut(inhale, shift=RIGHT * 0.27), run_time=1.15)
        self.finish()


class S03Predict(SpokenScene):
    def construct(self):
        room = classroom(cracked=False)
        book = desk_planner()
        edge_bookmark = bookmark()
        question = predict_question()
        self.add(room, book[0], heartbeat())
        self.at("friend at the next")
        self.play(room[1].animate.become(person(True, "offer")), run_time=1.10)
        page_turn(self, book[0], run_time=1.55, page_color="#B19564")
        self.play(FadeIn(book[1]), LaggedStart(*(Create(line) for line in book[2]), lag_ratio=0.14),
                  run_time=0.73)
        self.at("help split the essays")
        self.play(FadeIn(edge_bookmark, shift=RIGHT * 1.13),
                  book[0][2].animate.set_fill("#694F2C"), run_time=2.25)
        self.at("Later they listen")
        self.play(room[1].animate.become(person(True, "listen")),
                  book[0][2].animate.set_fill(PAPER), run_time=1.07)
        self.at("student talks about")
        self.play(room[2].animate.become(person(False, "talk")), run_time=1.53)
        self.at("What does each action")
        self.play(FadeIn(question[0], shift=UP * 0.16, run_time=2.19, rate_func=linear),
                  Write(question.question, run_time=1.47))
        self.finish()


class S04PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(predict_world(), predict_question())
        self.wait(4.5)


class S05Reveal(SpokenScene):
    def construct(self):
        world = predict_world()
        room, book, ribbon, alarm = world
        demand = heading("Change the demand", TEAL)
        reaction = heading("Manage the reaction", TEAL)
        demand_help = boxed_label("Often helps", TEAL, size=30, pad=0.12,
                                  fill_opacity=0.12).move_to(p(-3.15, -3.02)).set_z_index(6)
        reaction_help = demand_help.copy().move_to(p(3.15, -3.02))
        self.add(world)
        self.at("The plan breaks")
        self.play(ribbon.animate.become(bookmark(BOOKMARK_IN)), run_time=0.65)
        self.play(Transform(book[2], essay_lines(True)),
                  book[0][2].animate.set_fill("#326E73"), run_time=0.85)
        self.play(FadeIn(demand), run_time=0.52)
        self.at("Talking with a friend")
        self.play(room[2].animate.become(person(False, "rest")),
                  Transform(alarm, heartbeat(True)), book[0][2].animate.set_fill(PAPER),
                  swap(demand, reaction), run_time=2.20)
        self.at("Working on the demand")
        self.play(room[1].animate.become(person(True, "offer")),
                  book[0][2].animate.set_fill("#326E73"), swap(reaction, demand), run_time=1.05)
        self.at("often helps when you can change")
        self.play(FadeIn(demand_help), run_time=0.72)
        self.at("Managing your reaction")
        self.play(FadeOut(demand_help), room[1].animate.become(person(True, "listen")),
                  room[2].animate.become(person(False, "talk")),
                  book[0][2].animate.set_fill(PAPER), swap(demand, reaction), run_time=1.02)
        self.at("often helps when you can't")
        self.play(FadeIn(reaction_help), run_time=0.75)
        self.at("Studies give mixed")
        evidence = boxed_label("Mixed support for\nstrict matching", TEXT, size=30, pad=0.12,
                               fill_opacity=0.22).move_to(p(0, 2.81)).set_z_index(6)
        self.play(FadeOut(reaction_help), swap(reaction, evidence), run_time=1.34)
        self.finish()


class S06RecoverySupport(SpokenScene):
    def construct(self):
        room = classroom("listen", "talk", cracked=False)
        book = desk_planner(True)
        wide = blank_book(True)
        alum = heartbeat(True)
        ribbon = bookmark(BOOKMARK_IN)
        self.add(room, *book, ribbon, alum)
        flexible = heading("Flexible coping", TEAL)
        self.at("Flexible coping")
        self.play(room[1].animate.become(person(True, "offer")), FadeIn(flexible),
                  book[0][2].animate.set_fill("#326E73"), run_time=1.70)
        self.at("managing your reaction")
        self.play(room[1].animate.become(person(True, "listen")), FadeOut(alum),
                  book[0][2].animate.set_fill(PAPER), run_time=1.00)
        self.at("combining both")
        self.play(room[2].animate.become(person(False, "rest")),
                  book[0][2].animate.set_fill("#326E73"), run_time=1.45)
        self.at("Being able to adapt")
        self.play(FadeOut(ribbon), FadeOut(book[1]), FadeOut(book[2]), run_time=0.36)
        figures = seated_figures(room)
        self.play(ReplacementTransform(book[0], wide), FadeOut(figures), run_time=1.19)
        resilience = heading("Resilience", TEAL)
        self.at("recover after serious stress")
        self.play(swap(flexible, resilience), run_time=0.62)
        page_turn(self, wide, run_time=1.35)
        moon = moon_icon(-3.55, 0.37)
        shoe = shoe_icon(-1.23, 0.33)
        friends = profiles(3.30, 0.37, scale=0.96)
        support = paper_text("Supportive people", 3.30, -0.90, 32).set_z_index(6)
        self.at("Sleep protects", lead=0.78)
        self.play(DrawBorderThenFill(moon), wide[2].animate.set_fill("#2E4157"), run_time=1.48)
        sleep = paper_text("Sleep", -3.55, -0.90, 32).set_z_index(6)
        self.play(FadeIn(sleep), run_time=0.60)
        self.at("Physical activity", lead=0.55)
        self.play(FadeIn(shoe, shift=RIGHT * 0.50),
                  wide[2].animate.set_fill(PAPER), run_time=0.74)
        activity = paper_text("Physical activity", -0.48, -0.90, 32).set_z_index(6)
        self.play(shoe.animate.shift(RIGHT * 0.75), FadeIn(activity), run_time=1.67)
        self.at("Supportive people", lead=1.0)
        self.play(FadeIn(friends, shift=UP * 0.15), run_time=0.48)
        self.play(FadeIn(support), run_time=0.32)
        self.at("reassurance", lead=0)
        self.play(FadeOut(VGroup(moon, sleep, shoe, activity, resilience, friends, support)), run_time=0.28)
        room[1].become(person(True, "offer"))
        return_book = desk_planner(True)
        self.play(ReplacementTransform(wide, return_book[0]), FadeIn(figures), run_time=0.68)
        self.add(return_book[1], return_book[2], bookmark(BOOKMARK_IN))
        self.play(room[1].animate.become(person(True, "listen")),
                  room[2].animate.become(person(False, "talk")), run_time=0.55)
        self.finish()


class S07FairTest(SpokenScene):
    def construct(self):
        room = classroom("listen", "talk", cracked=False)
        wide = blank_book(True)
        book = desk_planner(True)
        ribbon = bookmark(BOOKMARK_IN)
        self.add(room, *book, ribbon)
        question = heading("How do we test a coping tool?")
        self.at("How do researchers")
        self.play(FadeOut(ribbon), FadeOut(book[1]), FadeOut(book[2]), FadeOut(seated_figures(room)),
                  ReplacementTransform(book[0], wide), FadeIn(question), run_time=1.47)
        page_turn(self, wide, run_time=1.24)
        kinds = sorted(kind for group in TRIAL_ASSIGNMENT for kind in group)
        stacked = VGroup(*(volunteer_card(kind, (i - 3.5) * 0.105, 0.04 * i)
                           for i, kind in enumerate(kinds)))
        self.at("Volunteers agree", lead=0.55)
        self.play(LaggedStart(*(FadeIn(c, shift=UP * 0.80) for c in stacked), lag_ratio=0.20),
                  run_time=1.82)
        random = heading("Random assignment")
        left = paper_text("Practice", -2.70, 1.36, 40).set_z_index(6)
        right = paper_text("Comparison", 2.70, 1.36, 40).set_z_index(6)
        groups = trial_groups()
        self.at("chance assigns them")
        spread = [(-1.34, 0), (0.56, 0.20), (-0.54, 0.25), (1.34, 0.05),
                  (-0.10, 0.23), (0.19, 0.10), (0.88, -0.14), (-0.95, -0.19)]
        shuffle = VGroup(*(card.copy().shift(p(x, y - 0.34))
                           for card, (x, y) in zip(stacked, spread)))
        self.play(swap(question, random), *(Transform(c, spot) for c, spot in zip(stacked, shuffle)), run_time=0.79)
        # Show one possible deal. Each symbol represents a participant difference.
        by_kind = {kind: iter([card for card, symbol in zip(stacked, kinds) if symbol == kind])
                   for kind in range(3)}
        assignments = zip(zip(*TRIAL_ASSIGNMENT), zip(*groups))
        self.at("practice or a comparison")
        deal = [Transform(next(by_kind[kind]), target)
                for symbols, targets in assignments for kind, target in zip(symbols, targets)]
        self.play(LaggedStart(*deal, lag_ratio=0.20),
                  Succession(FadeIn(left), Wait(0.20), FadeIn(right)), run_time=1.58)
        self.remove(*stacked)
        self.add(groups)
        trial = heading("Randomized controlled trial")
        self.at("This is a randomized")
        self.play(swap(random, trial), run_time=0.87)
        self.at("helps balance other")
        balanced = paper_text("Differences balance on average", 0, -1.52, 34).set_z_index(6)
        sorted_groups = groups_by_symbol()
        sorting = []
        for group, kinds, targets in zip(groups, TRIAL_ASSIGNMENT, sorted_groups):
            indices = sorted(range(len(kinds)), key=kinds.__getitem__)
            sorting.extend(Transform(group[i], target, path_arc=0.30)
                           for i, target in zip(indices, targets))
        self.play(LaggedStart(*sorting, lag_ratio=0.12),
                  FadeIn(balanced, shift=UP * 0.10), run_time=2.53)
        self.at("matched routine helps")
        icons = routine_icons()
        self.play(FadeOut(balanced), run_time=0.38)
        self.play(LaggedStart(*(Create(icon) for icon in icons), lag_ratio=0.18), run_time=2.03)
        self.finish()


class S08BreathingEvidence(SpokenScene):
    def construct(self):
        room, wide = wide_room()
        groups = groups_by_symbol()
        icons = routine_icons()
        prior = VGroup(heading("Randomized controlled trial"),
                       paper_text("Practice", -2.70, 1.36, 40).set_z_index(6),
                       paper_text("Comparison", 2.70, 1.36, 40).set_z_index(6))
        self.add(room, wide, groups, icons, prior)
        self.at("Across 12 trials")
        self.play(FadeOut(groups, shift=UP * 0.46), FadeOut(icons, shift=UP * 0.46),
                  FadeOut(prior), run_time=0.62)
        papers = study_papers().scale(0.82).move_to(p(0, 0.38))
        count = paper_text("12 trials", 0, 2.08, 43).set_z_index(6)
        self.play(LaggedStart(*(FadeIn(page, shift=RIGHT * 0.22) for page in papers),
                              lag_ratio=0.10, run_time=1.87),
                  FadeIn(count, run_time=0.54))
        self.at("small to medium drop")
        result = paper_text("Small to medium drop", 0, -1.59, 40, TEAL).set_z_index(6)
        stress = paper_text("Reported stress", 0, -2.26, 30).set_z_index(6)
        # Draw the individual trial reports together as the pooled result appears.
        gathered = papers.copy()
        for page in gathered:
            page.shift(LEFT * (page.get_x() * 0.44))
            page[0].set_fill("#506C86")
        gather = [Transform(page, target) for page, target in zip(papers, gathered)]
        self.play(*gather, FadeIn(result, shift=UP * 0.24), run_time=0.90)
        self.at("in reported stress")
        self.play(FadeIn(stress), run_time=0.71)
        self.at("Most trials had")
        bias = VGroup(panel(6.35, 1.34, 0, -1.81, "#654F28", radius=0.17),
                      paper_text("Moderate bias risk", 0, -1.59, 40),
                      paper_text("Most trials", 0, -2.12, 30)).set_z_index(6)
        self.play(swap(VGroup(result, stress), bias), run_time=1.25)
        self.at("estimate could be off")
        self.play(bias[0].animate.set_fill("#806A40"), run_time=1.30)
        self.at("In a later trial")
        last = papers[5].copy().rotate(-0.032).move_to(p(0, 0.10))
        self.play(FadeOut(bias), FadeOut(count),
                  *(Transform(page, last.copy()) for page in papers), run_time=1.25)
        self.remove(*papers)
        adults = paper_text("400 adults", 0, 1.90, 42).set_z_index(6)
        self.add(last)
        self.at("400 adults")
        self.play(FadeIn(adults), run_time=0.62)
        self.at("slow breathing did")
        slow = VGroup(panel(4.42, 1.06, -2.70, 0.88, COVER),
                      paper_text("Slow breathing", -2.70, 0.88, 34, width=4.0)).set_z_index(6)
        matched = VGroup(panel(4.42, 1.06, 2.70, 0.88, COVER),
                         paper_text("Matched breathing\nroutine", 2.70, 0.88, 34, width=4.0)).set_z_index(6)
        icons[0].shift(UP * 0.45)
        icons[1].shift(UP * 0.45)
        self.play(FadeOut(last), FadeIn(slow), Create(icons[0]), run_time=0.65)
        self.at("no better than", lead=0.02)
        added = paper_text("No clear added benefit", 0, -1.90, 39, TEAL).set_z_index(6)
        self.play(FadeIn(matched), Create(icons[1]), run_time=0.79)
        self.at("matched breathing routine", lead=0.04)
        self.play(FadeIn(added, shift=UP * 0.18), run_time=0.95)
        self.finish()


class S09SocialTies(SpokenScene):
    def construct(self):
        room, wide = wide_room()
        adults = profiles(-2.88, 0.72, scale=1.18)
        total = paper_text("148 studies", 0, 1.80, 43).set_z_index(6)
        link, people = adults
        self.add(room, wide, people)
        self.at("show up in health research")
        self.play(Create(link), run_time=0.70)
        self.add(adults)
        pooled = VGroup(*(panel(2.25, 1.76, 2.32 + offset, 0.29 + offset,
                                 fill, PAGE_EDGE, radius=0.10)
                          for offset, fill in [(-0.22, COVER), (0, PAPER), (0.22, "#506C86")])).set_z_index(6)
        self.at("review pooled")
        self.play(LaggedStart(*(FadeIn(page, shift=LEFT * 0.60) for page in pooled),
                              lag_ratio=0.36), run_time=1.05)
        self.at("148 studies")
        self.play(Write(total), run_time=1.72)
        self.at("measured ties first")
        track = Arrow(p(-3.60, -0.40), p(3.66, -0.40), color=TEXT,
                      buff=0, stroke_width=4, max_tip_length_to_length_ratio=0.042).set_z_index(6)
        measured = paper_text("Ties measured", -3.00, -1.14, 32).set_z_index(6)
        followed = paper_text("Survival tracked", 2.91, -1.14, 32).set_z_index(6)
        scheme = scope_tag("Schematic", color=TEXT, size=28).move_to(p(3.96, -2.39)).set_z_index(6)
        self.play(FadeOut(pooled), Create(track), FadeIn(measured), FadeIn(scheme), run_time=1.18)
        self.at("then tracked survival")
        self.play(adults.animate.shift(RIGHT * 5.76), FadeIn(followed), run_time=1.78)
        self.at("Survival odds compare")
        label = paper_text("Survival odds", 0, 1.80, 43).set_z_index(6)
        self.play(FadeOut(VGroup(track, measured, followed, scheme, adults)),
                  swap(total, label), run_time=0.91)
        self.at("chance of surviving")
        top = paper_text("Survived the period", 0, 0.59, 42).set_z_index(6)
        self.play(FadeIn(top, shift=UP * 0.23), run_time=1.09)
        self.at("with the chance of dying")
        bottom = paper_text("Died during the period", 0, -1.14, 42).set_z_index(6)
        divide = Line(p(-3.15, -0.26), p(3.15, -0.26), color=TEXT, stroke_width=3).set_z_index(6)
        self.play(Create(divide), FadeIn(bottom, shift=DOWN * 0.20), run_time=1.26)
        self.finish()


class S10Odds(SpokenScene):
    def construct(self):
        room, wide = wide_room()
        self.add(room, wide)
        name = paper_text("Odds ratio", 0, 1.80, 43).set_z_index(6)
        stronger = paper_text("Odds for stronger ties", 0, 0.59, 39).set_z_index(6)
        weaker = paper_text("Odds for weaker ties", 0, -1.14, 39).set_z_index(6)
        divide = Line(p(-3.15, -0.26), p(3.15, -0.26), color=TEXT, stroke_width=3).set_z_index(6)
        self.at("An odds ratio")
        self.play(FadeIn(name), run_time=0.80)
        self.at("for stronger versus")
        self.play(FadeIn(stronger, shift=UP * 0.24), Create(divide), run_time=0.84)
        self.at("weaker ties")
        self.play(FadeIn(weaker, shift=DOWN * 0.24), run_time=0.76)
        self.at("One means equal odds")
        equal = paper_text("1.00 = equal odds", 0, -2.29, 35).set_z_index(6)
        self.play(Write(equal), run_time=1.39)
        self.at("For the percent increase")
        rule = paper_text("Percent increase", 0, 1.80, 43).set_z_index(6)
        self.play(swap(name, rule), FadeOut(VGroup(stronger, weaker, divide, equal)), run_time=0.90)
        self.at("subtract one from")
        subtract = M("(Odds ratio − 1)", 52, TEXT).move_to(p(-1.30, 0.13)).set_z_index(6)
        self.play(Write(subtract), run_time=1.59)
        self.at("multiply by 100")
        times = M("× 100", 52, TEXT).next_to(subtract, RIGHT, buff=0.28).set_z_index(6)
        self.play(Write(times), run_time=1.22)
        self.at("The pooled ratio")
        pooled = paper_text("Pooled result", 0, 1.80, 43).set_z_index(6)
        self.play(swap(rule, pooled), FadeOut(subtract), FadeOut(times), run_time=0.81)
        value = M("1.50", 55, TEXT).move_to(p(-2.62, 0.46)).set_z_index(6)
        self.at("1 .5", lead=0.28)
        self.play(FadeIn(value), run_time=0.37)
        minus = M("− 1", 55, TEXT).next_to(value, RIGHT, buff=0.31).set_z_index(6)
        self.at("minus 1", lead=0.10)
        self.play(Write(minus), run_time=0.56)
        equals = M("=", 55, TEXT).next_to(minus, RIGHT, buff=0.31).set_z_index(6)
        half = M("0.50", 55, TEXT).next_to(equals, RIGHT, buff=0.30).set_z_index(6)
        self.at("gives 0 .5", lead=0.06)
        self.play(FadeIn(equals), FadeIn(half), run_time=0.88)
        self.at("Multiply that by", lead=0.42)
        self.play(half.animate.set_y(-0.88), FadeOut(VGroup(value, minus, equals)), run_time=0.40)
        self.play(half.animate.set_x(-2.31), run_time=0.42)
        operation = M("× 100", 55, TEXT).next_to(half, RIGHT, buff=0.30).set_z_index(6)
        self.at("by 100 to get", lead=0.12)
        self.play(Write(operation), run_time=0.76)
        percent = M("= 50%", 55, TEAL).next_to(operation, RIGHT, buff=0.30).set_z_index(6)
        self.at("50 percent", lead=0.14)
        self.play(FadeIn(percent), run_time=0.37)
        self.at("higher survival odds", lead=0.06)
        unit = paper_text("Higher survival odds", 0, -2.04, 35, TEAL).set_z_index(6)
        self.play(FadeIn(unit, shift=UP * 0.16), run_time=0.92)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        room = classroom("listen", "talk", cracked=False)
        wide = blank_book(True)
        self.add(room[0], room[3], wide)
        people = profiles(-2.65, 0.26, scale=1.26)
        ratio = M("1.50", 64, TEAL).move_to(p(2.32, 0.50)).set_z_index(6)
        unit = paper_text("Survival odds ratio", 2.04, -0.54, 33, TEAL).set_z_index(6)
        self.add(ratio)
        self.at("Stronger social ties")
        self.play(FadeIn(people, shift=UP * 0.26), ratio.animate.shift(LEFT * 0.28), run_time=1.56)
        self.at("higher survival odds")
        self.play(FadeIn(unit, shift=UP * 0.13), run_time=0.90)
        observed = VGroup(panel(5.80, 0.86, 0, 1.72, "#566B80", radius=0.17),
                          paper_text("Observed link", 0, 1.72, 43)).set_z_index(6)
        self.at("Researchers observed ties")
        link = Line(p(-1.39, 0.27), p(0.82, 0.27), color=TEXT, stroke_width=4).set_z_index(6)
        self.play(FadeIn(observed), Create(link), run_time=1.42)
        self.at("Other differences between")
        unknown = VGroup(panel(3.50, 1.22, 0, -1.77, "#566B80", radius=0.17),
                         paper_text("?", 0, -1.77, 53)).set_z_index(6)
        self.play(FadeIn(unknown, shift=UP * 0.34), link.animate.set_opacity(0.24), run_time=1.40)
        self.at("help explain the link")
        self.play(FadeOut(unknown, shift=DOWN * 0.20), run_time=0.65)
        self.at("Back at the desks")
        self.play(FadeOut(people), FadeOut(ratio), FadeOut(unit), FadeOut(observed), FadeOut(link),
                  run_time=0.41)
        return_book = desk_planner(True)
        self.play(ReplacementTransform(wide, return_book[0]),
                  FadeIn(seated_figures(room)), run_time=0.93)
        self.add(return_book[1], return_book[2], bookmark(BOOKMARK_IN))
        self.at("practical help and")
        self.play(room[1].animate.become(person(True, "offer")), run_time=0.80)
        self.at("and reassurance", lead=0)
        self.play(room[1].animate.become(person(True, "listen")),
                  room[2].animate.become(person(False, "rest")), run_time=1.28)
        self.finish()


class S12End(EndCard):
    LINE = "Change what you can, manage your reaction, and lean on support."
