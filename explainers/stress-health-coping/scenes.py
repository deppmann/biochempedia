"""What Shapes the Stress Response, a classroom schematic in three views.

Gold = demand, violet = appraisal, coral = alarm, teal = recovery.
The desk, overhead paper, and body views each have fixed landmarks.
"""
from bp_parts import *
from bp_style import EndCard

VIOLET = "#A888E0"
CORAL = RED
NAVY = "#19263A"
SLATE = "#253B54"
EDGE = "#45617B"
DESKTOP = "#344A60"
PAPER = "#594723"
SKIN = ("#D6A08E", "#A77059")
HAIR = ("#3B262B", "#2A2029")
SHIRT = ("#466D80", "#536581")
LEFT_DESK, RIGHT_DESK = -3.15, 3.15
QUESTION = "When can recovery happen?"
QUESTION_STYLE = {"y": 3.13, "size": 43, "color": TEXT}


def p(x, y):
    return np.array([x, y, 0.0])


def slab(w, h, center, fill=NAVY, edge=EDGE, radius=0.18, stroke=2):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, fill_color=fill, fill_opacity=1,
        stroke_color=edge, stroke_width=stroke,
    ).move_to(center)


def route(points, color=CORAL, width=5):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        [p(x, y) for x, y in points]
    )


def label(words, x=0, y=3.12, color=TEXT, size=37, width=11.0):
    return fit_text(words, max_w=width, size=size, min_size=28, max_lines=2,
                    color=color, weight=BOLD).move_to(p(x, y))


def classroom_shell():
    wall = slab(13.0, 6.88, ORIGIN, fill=NAVY, edge=NAVY, radius=0.36, stroke=0)
    left = slab(4.95, 3.04, p(LEFT_DESK, 0.19), fill="#21334B", edge="#2C435C", stroke=0)
    right = left.copy().move_to(p(RIGHT_DESK, 0.19))
    rail = Line(p(-6.43, -0.22), p(6.43, -0.22), color=EDGE, stroke_width=2)
    return VGroup(wall, left, right, rail)


def student(x, side, pose="ready"):
    """The same seated figures, with changed forearm, shoulder and expression."""
    resting = pose == "rest"
    tense = pose == "tense"
    shirt = "#386D73" if resting else SHIRT[side]
    lift = 0.10 if tense else -0.14 if resting else 0
    lean = (-0.14 if side == 0 else 0.13) if resting else (0.10 if tense else 0)
    chair = slab(2.85, 2.42, p(x, 0.11), fill="#30475F", edge=EDGE, radius=0.34, stroke=0)
    shoulders = Polygon(
        p(x - 1.48, -0.47), p(x - 1.19, 0.63 + lift),
        p(x - 0.57, 0.93 + lift), p(x + 0.57, 0.93 + lift),
        p(x + 1.20, 0.64 + lift), p(x + 1.48, -0.47),
        color=shirt, fill_color=shirt, fill_opacity=1, stroke_width=8,
    ).set_joint_type(LineJointType.ROUND)
    neck = slab(0.49, 0.59, p(x + lean, 0.96 + lift), fill=SKIN[side],
                edge=SKIN[side], radius=0.15, stroke=0)
    head_at = p(x + lean, 1.59 + lift)
    face = Ellipse(width=1.63, height=1.72, fill_color=SKIN[side], fill_opacity=1,
                   stroke_color=HAIR[side], stroke_width=3).move_to(head_at)
    if side == 0:
        hair = Arc(radius=0.76, start_angle=0.17, angle=2.87, arc_center=head_at + UP * 0.06,
                   color=HAIR[side], stroke_width=18)
        tuft = route([(-0.66, 0.28), (-0.38, 0.48), (-0.11, 0.37), (0.33, 0.58)], HAIR[side], 9).shift(head_at)
    else:
        hair = Arc(radius=0.78, start_angle=0.06, angle=3.15, arc_center=head_at + UP * 0.04,
                   color=HAIR[side], stroke_width=19)
        tuft = VGroup(*[
            Dot(head_at + p(dx, dy), radius=0.17, color=HAIR[side])
            for dx, dy in [(-0.51, 0.48), (-0.24, 0.57), (0.02, 0.60), (0.30, 0.55), (0.53, 0.44)]
        ])
    eyes = VGroup()
    for dx in (-0.27, 0.27):
        center = head_at + p(dx, -0.11)
        eye = (Line(center + LEFT * 0.085, center + RIGHT * 0.085,
                    color=HAIR[side], stroke_width=4) if resting else
               Dot(center, radius=0.064 if tense else 0.05, color=HAIR[side]))
        eyes.add(eye)
    if tense:
        mouth = Line(head_at + p(-0.14, -0.40), head_at + p(0.14, -0.37),
                     color=HAIR[side], stroke_width=3)
    else:
        mouth = ArcBetweenPoints(head_at + p(-0.15, -0.34), head_at + p(0.15, -0.34),
                                 angle=0.7, color=HAIR[side], stroke_width=3)
    return VGroup(chair, shoulders, neck, face, hair, tuft, eyes, mouth)


def desk(x):
    rim = Polygon(p(x - 2.62, -2.33), p(x + 2.62, -2.33), p(x + 2.60, -2.59),
                  p(x - 2.60, -2.59), color=EDGE, fill_color=NAVY, fill_opacity=1, stroke_width=2)
    top = Polygon(p(x - 2.22, -0.45), p(x + 2.22, -0.45), p(x + 2.62, -2.33),
                  p(x - 2.62, -2.33), color=EDGE, fill_color=DESKTOP, fill_opacity=1, stroke_width=2)
    legs = VGroup(*[
        slab(0.22, 0.65, p(x + dx, -2.86), fill=EDGE, edge=EDGE, stroke=0, radius=0.06)
        for dx in (-2.13, 2.13)
    ])
    return VGroup(legs, rim, top)


def desk_quiz(x):
    sheet = Polygon(p(-1.08, 0.60), p(1.08, 0.60), p(1.25, -0.60), p(-1.25, -0.60),
                    stroke_color=GOLD, stroke_width=2, fill_color=PAPER, fill_opacity=1)
    print_lines = VGroup(*[
        Line(p(-0.76, dy), p(end, dy), color=GOLD, stroke_width=2)
        for dy, end in [(0.36, 0.01), (0.13, 0.68), (-0.13, 0.68), (-0.39, 0.68)]
    ])
    return VGroup(sheet, print_lines).shift(p(x, -1.46))


def handwriting(x, row, fraction=1):
    y = -1.32 - row * 0.26
    start = p(x - 0.59, y)
    end = start + p(fraction * 0.98, 0)
    line = VMobject(stroke_color=TEXT, stroke_width=2.7)
    line.set_points_as_corners([
        start + p(fraction * 0.98 * u, h)
        for u, h in [(0, 0), (.10, .055), (.18, .009), (.27, .045), (.34, 0),
                     (.48, .035), (.57, .008), (.67, .05), (.76, .012), (.87, .045), (1, 0)]
    ])
    return line, end


def hand_at(x, side, tip, gripping=False):
    elbow = p(x + (1.30 if side == 0 else 1.20), -0.62)
    wrist = tip + p(0.32, 0.29)
    sleeve = Line(elbow, wrist, color=SHIRT[side], stroke_width=24)
    hand = Ellipse(width=0.37 if gripping else 0.44, height=0.29, color=SKIN[side],
                   fill_color=SKIN[side], fill_opacity=1, stroke_width=0).rotate(-0.48).move_to(wrist)
    pencil = Line(tip, tip + p(0.62, 0.78 if gripping else 0.60), color=TEXT, stroke_width=4)
    return VGroup(sleeve, pencil, hand)


def planner_hand():
    return hand_at(RIGHT_DESK, 1, p(RIGHT_DESK + 1.84, -0.89))


def pulse_mark(x, y, color=CORAL, resting=False, scale=1):
    if resting:
        points = [(-0.52, 0), (-0.20, 0), (0, 0.075), (0.22, 0), (0.52, 0)]
    else:
        points = [(-0.52, 0), (-0.22, 0), (-0.10, 0.17), (0, -0.17),
                  (0.14, 0.24), (0.24, 0), (0.52, 0)]
    fill = "#245360" if resting else NAVY
    plate = slab(1.34, 0.66, ORIGIN, fill=fill, edge=color, radius=0.27, stroke=2)
    return VGroup(plate, route(points, color, 4)).scale(scale).move_to(p(x, y))


def planner(x, fold=0):
    cover = slab(3.77, 1.81, p(x, -1.42), fill=PAPER, edge=GOLD)
    split = Line(p(x + 0.47, -0.78), p(x + 0.47, -2.0), color=GOLD, stroke_width=2)
    school = label("School", x - 0.65, -1.06, GOLD, 29, 2.1)
    shift = label("Work shift", x - 0.65, -1.73, GOLD, 29, 2.1)
    marks = VGroup(*[
        Line(p(x + 0.72, y), p(x + 1.56, y), color=GOLD, stroke_width=3)
        for y in (-1.02, -1.31, -1.60, -1.88)
    ])
    page = Polygon(
        p(x + 0.51, -0.82), p(x + 1.68 - fold * 0.65, -0.82 + fold * 0.24),
        p(x + 1.68 - fold * 0.58, -2.07 + fold * 0.20), p(x + 0.51, -2.07),
        color=GOLD, fill_color=GOLD, fill_opacity=0.12 + fold * 0.80, stroke_width=2,
    )
    g = VGroup(cover, split, school, shift, marks, page)
    g.cover, g.page = cover, page
    return g


def classroom(left="ready", right="ready", written=0, left_paper="quiz", right_paper="quiz",
              left_alarm=False, right_alarm=False, fold=0):
    """All wide shots share these desks, figures, sheets and anchors."""
    g = VGroup(classroom_shell())
    g.figures, g.desks, g.papers, g.hands, g.alarms, g.answers = [], [], [], [], [], []
    for index, (x, pose, paper_kind, alarm) in enumerate(zip(
        (LEFT_DESK, RIGHT_DESK), (left, right), (left_paper, right_paper), (left_alarm, right_alarm)
    )):
        figure = student(x, index, pose)
        desktop = desk(x)
        paper = planner(x, fold) if paper_kind == "planner" else desk_quiz(x)
        if paper_kind == "sliding":
            paper.shift(p(-0.91, -0.18)).rotate(-0.13)
        if paper_kind == "away":
            paper.shift(p(-1.05, -0.25)).rotate(-0.18).set_opacity(0.35)
        if paper_kind == "landing":
            paper.shift(p(0, 1.04))
        tip = (handwriting(x, written - 1)[1] if index == 0 and written
               else p(x + (0.34 if index == 0 else 0.59), -0.88))
        hand = planner_hand() if paper_kind == "planner" else hand_at(x, index, tip, gripping=pose == "tense")
        mark = pulse_mark(x, 0.39, TEAL if pose == "rest" else CORAL,
                          resting=pose == "rest", scale=1.45 if pose == "rest" else 1)
        g.figures.append(figure)
        g.desks.append(desktop)
        g.papers.append(paper)
        g.hands.append(hand)
        g.alarms.append(mark)
        g.add(figure, desktop, paper)
        if index == 0 and written:
            g.answers.extend(handwriting(x, row)[0] for row in range(written))
            g.add(*g.answers)
        g.add(hand)
        if alarm:
            g.add(mark)
    return g


def write_on_quiz(scene, hand, row, seconds):
    line, tip = handwriting(LEFT_DESK, row)
    scene.play(Create(line), Transform(hand, hand_at(LEFT_DESK, 0, tip)),
               run_time=seconds, rate_func=linear)


def overhead_paper(x, show_title=True):
    shell = slab(5.35, 5.25, p(x, -0.31), fill=DESKTOP, edge=EDGE, radius=0.23)
    page = slab(4.76, 4.65, p(x, -0.19), fill=PAPER, edge=GOLD, radius=0.12)
    print_lines = VGroup(*[
        Line(p(x - 1.69, y), p(x + end, y), color=GOLD, stroke_width=2.7)
        for y, end in [(0.94, 1.49), (0.57, 1.14), (0.20, 1.49), (-0.17, 0.57)]
    ])
    word = label("Quiz", x, 1.61, GOLD, 38)
    g = VGroup(shell, page, print_lines)
    g.word = word
    if show_title:
        g.add(word)
    return g


def overhead(show_titles=True):
    return VGroup(overhead_paper(LEFT_DESK, show_titles), overhead_paper(RIGHT_DESK, show_titles))


def appraisal_ticket(x, words):
    ticket = boxed_label(words, VIOLET, size=34, box=(4.02, 0.91), min_size=28)
    ticket.box.set_fill("#4F376E", 1)
    ticket.label.set_color(TEXT)
    return ticket.move_to(p(x, -1.70))


def annotation_tab(x):
    return slab(2.75, 0.40, p(x, -1.70), fill="#574371", edge=VIOLET, radius=0.12)


def practice(x, complete):
    sheet = slab(3.83, 2.01, p(x, -0.91), fill="#39314A", edge=VIOLET)
    marks = []
    for i in range(3):
        y = -0.47 - i * 0.41
        marks.append(Line(p(x - 1.02, y), p(x + 1.26, y), color=VIOLET, stroke_width=2))
        if complete or i == 0:
            marks.append(route([(x - 1.49, y), (x - 1.38, y - 0.09), (x - 1.20, y + 0.12)], VIOLET, 3))
    return VGroup(sheet, *marks)


def anatomy():
    """Fixed body view. The gland, nerve and blood path register across scenes."""
    x = -2.15
    plate = slab(5.65, 5.87, p(x, -0.09), fill=NAVY, edge=EDGE, radius=0.28)
    side = slab(5.37, 5.87, p(3.39, -0.09), fill=NAVY, edge=EDGE, radius=0.28)
    torso = Polygon(
        p(x - 1.85, -2.48), p(x - 1.78, -0.15), p(x - 0.70, 0.57),
        p(x - 0.45, 0.69), p(x + 0.45, 0.69), p(x + 0.70, 0.57),
        p(x + 1.78, -0.15), p(x + 1.85, -2.48),
        color=BLUE, stroke_width=3, fill_color="#294961", fill_opacity=0.91,
    ).set_joint_type(LineJointType.ROUND)
    head = Ellipse(width=1.75, height=1.92, color=BLUE, stroke_width=3,
                   fill_color="#294961", fill_opacity=0.91).move_to(p(x, 1.45))
    brain = Ellipse(width=1.04, height=0.59, color=VIOLET, stroke_width=3,
                    fill_color="#56466B", fill_opacity=1).move_to(p(x, 1.68))
    gland = Triangle(color=CORAL, stroke_width=2, fill_color=CORAL, fill_opacity=0.73)
    gland.set_height(0.38).move_to(p(x + 0.81, -1.54))
    heart = pulse_mark(x - 0.48, -0.58, scale=0.82)
    nerve = route([(x, 1.32), (x, 0.28), (x - 0.20, -0.04), (x - 0.41, -0.24)], BLUE, 10)
    branch = route([(x, 0.28), (x + 0.41, -0.23), (x + 0.63, -0.86), (x + 0.74, -1.30)], BLUE, 10)
    slower = route([(x, 1.32), (x, 0.28), (x + 0.41, -0.23), (x + 0.63, -0.86),
                    (x + 0.74, -1.30)], CORAL, 10)
    blood = route([(x + 1.02, -1.59), (0.17, -1.59), (0.84, -1.28), (2.08, -1.28),
                   (2.94, -0.92), (4.82, -0.92), (5.34, -0.65)], "#AD625F", 11)
    g = VGroup(plate, side, torso, head, brain)
    g.heart, g.gland, g.nerve, g.branch, g.blood, g.slower = heart, gland, nerve, branch, blood, slower
    return g


def travel(path, radius=0.27):
    return MoveAlongPath(Dot(path.get_start(), radius=radius, color=CORAL), path,
                         remover=True, rate_func=linear)


def hormone_stream(path, fractions):
    return VGroup(*[
        Dot(path.point_from_proportion(t), radius=0.19, color=CORAL, stroke_color=NAVY, stroke_width=1)
        for t in fractions
    ])


def release(path, count):
    dots = hormone_stream(path, [0] * count).set_opacity(0)

    def advance(stream, alpha):
        for i, dot in enumerate(stream):
            progress = alpha * 1.02 - i * 0.102
            dot.set_opacity(min(1, max(0, progress * 22)))
            dot.move_to(path.point_from_proportion(np.clip(progress, 0, 1)))

    return dots, UpdateFromAlphaFunc(dots, advance, rate_func=linear)


def prediction_world():
    return classroom(left_paper="sliding", right_paper="planner", right="tense",
                     left_alarm=True, right_alarm=True, fold=0.78)


def prediction_card():
    return question_card(QUESTION, **QUESTION_STYLE)


def schematic():
    return scope_tag("Schematic", size=28, color=TEXT)


class S00Hook(SpokenScene):
    def construct(self):
        room = classroom(left_paper="landing", right_paper="landing")
        self.add(room)
        question = label("Why does one student go blank?", size=42)
        self.at("same quiz")
        self.play(*[sheet.animate.shift(DOWN * 0.25) for sheet in room.papers], run_time=1.75)
        self.at("why does one student")
        self.play(FadeIn(question, shift=UP * 0.14), run_time=0.65)
        self.at("identical papers land", lead=0.55)
        self.play(*[sheet.animate.shift(DOWN * 0.79) for sheet in room.papers],
                  run_time=1.0, rate_func=rate_functions.ease_in_quad)
        self.at("one student starts writing", lead=0.58)
        self.play(FadeOut(question),
                  Transform(room.hands[0], hand_at(LEFT_DESK, 0, p(LEFT_DESK - 0.59, -1.32))),
                  run_time=0.45)
        write_on_quiz(self, room.hands[0], 0, 1.9)

        self.at("the other freezes", lead=0.35)
        alarm = room.alarms[1]
        self.play(Transform(room.figures[1], student(RIGHT_DESK, 1, "tense")),
                  Transform(room.hands[1], hand_at(RIGHT_DESK, 1, p(RIGHT_DESK + 0.59, -0.88), True)),
                  FadeIn(alarm), run_time=0.72)
        beat = alarm[1].copy().stretch(1.50, 1)
        self.play(Transform(alarm[1], beat, rate_func=there_and_back), run_time=0.67)
        self.play(Transform(alarm[1], beat, rate_func=there_and_back), run_time=0.43)
        demand = label("Stressor • Demand", y=3.13, color=GOLD)
        self.at("the quiz is the stressor")
        self.play(FadeIn(demand, shift=UP * 0.13), run_time=0.72)
        self.play(Transform(room.hands[0], hand_at(LEFT_DESK, 0, p(LEFT_DESK - 0.59, -1.58))),
                  run_time=0.55)
        write_on_quiz(self, room.hands[0], 1, 1.63)
        self.at("stress is the mental")
        response = label("Stress • Mental and physical response", color=CORAL, size=35)
        self.play(swap(demand, response), run_time=0.91)
        self.play(Transform(alarm[1], beat, rate_func=there_and_back), run_time=0.78)
        self.play(FadeOut(response), run_time=0.54)
        self.finish()


class S01Title(TitleCard):
    TITLE = "What Shapes the Stress Response"
    LESSON = "Stress, Health and Coping"

    def construct(self):
        room = classroom(right="tense", right_alarm=True, written=2)
        title = fit_text(self.TITLE, max_w=11.45, size=53, min_size=36, font=TITLE_FONT)
        title.move_to(p(0, 3.12))
        self.add(room, title)
        self.play(Transform(room.hands[0], hand_at(LEFT_DESK, 0, p(LEFT_DESK - 0.59, -1.84))),
                  run_time=0.32)
        write_on_quiz(self, room.hands[0], 2, 1.17)
        self.play(FadeOut(title, shift=UP * 0.24), run_time=0.47)


class S02Stakes(SpokenScene):
    def construct(self):
        room = classroom(right="tense", right_alarm=True, written=3)
        pages = overhead(show_titles=False)
        self.add(room)
        self.at("each student sizes up")
        self.play(FadeOut(room, shift=DOWN * 0.26), FadeIn(pages, scale=0.82),
                  run_time=1.72)
        self.play(*[FadeIn(page.word) for page in pages], run_time=0.48)
        tabs = [annotation_tab(x) for x in (LEFT_DESK, RIGHT_DESK)]
        self.at("what's at stake", lead=0.55)
        self.play(GrowFromCenter(tabs[0]), GrowFromCenter(tabs[1]), run_time=1.30)
        self.at("psychologists call that")
        heading = label("Primary appraisal", color=VIOLET, size=43)
        self.play(FadeIn(heading, shift=UP * 0.13), run_time=0.84)

        self.at("one sees a challenge", lead=0.44)
        left = appraisal_ticket(LEFT_DESK, "Challenge")
        self.play(ReplacementTransform(tabs[0], left), FadeOut(heading), run_time=0.93)
        self.at("the other sees a threat", lead=0.42)
        right = appraisal_ticket(RIGHT_DESK, "Threat")
        self.play(ReplacementTransform(tabs[1], right), run_time=0.70)
        self.finish()


class S03Resources(SpokenScene):
    def construct(self):
        pages = overhead()
        stakes = [appraisal_ticket(LEFT_DESK, "Challenge"), appraisal_ticket(RIGHT_DESK, "Threat")]
        left, right = practice(LEFT_DESK, True), practice(RIGHT_DESK, False)
        self.add(pages, *stakes)

        self.at("then they check")
        self.play(*[FadeOut(ticket, shift=DOWN * 0.24) for ticket in stakes], run_time=0.87)
        tabs = [annotation_tab(x) for x in (LEFT_DESK, RIGHT_DESK)]
        self.play(*[GrowFromCenter(tab) for tab in tabs], run_time=1.35)
        self.at("secondary appraisal", lead=0.35)
        heading = label("Secondary appraisal", color=VIOLET, size=43)
        self.play(FadeIn(heading, shift=UP * 0.13), run_time=0.66)

        self.at("one feels prepared", lead=0.64)
        self.play(FadeOut(tabs[0]), run_time=0.25)
        self.play(GrowFromEdge(left, DOWN), run_time=0.75)
        self.wait(0.54)
        prepared = appraisal_ticket(LEFT_DESK, "Feels prepared")
        self.play(swap(left, prepared), run_time=0.89)

        self.at("the other doubts", lead=0.53)
        self.play(FadeOut(tabs[1]), run_time=0.25)
        self.play(GrowFromEdge(right, DOWN), run_time=0.84)
        self.wait(0.52)
        doubtful = appraisal_ticket(RIGHT_DESK, "Feels unprepared")
        self.play(swap(right, doubtful), run_time=0.91)

        self.at("feeling threatened and unprepared")
        self.play(FadeOut(VGroup(pages, prepared, doubtful, heading), shift=DOWN * 0.12),
                  run_time=0.39)
        room = classroom(right="tense")
        self.play(FadeIn(room, shift=UP * 0.16), run_time=1.16)
        self.play(Transform(room.hands[1], hand_at(RIGHT_DESK, 1, p(RIGHT_DESK + 0.51, -0.84), True)),
                  run_time=0.63)
        self.at("the stronger alarm", lead=0.49)
        self.play(GrowFromCenter(room.alarms[1]), run_time=0.73)
        self.play(Transform(room.alarms[1][1], room.alarms[1][1].copy().stretch(1.37, 1),
                            rate_func=there_and_back), run_time=0.65)
        self.finish()


class S04FastAlarm(SpokenScene):
    def construct(self):
        room = classroom(right="tense", right_alarm=True)
        room.hands[1].become(hand_at(RIGHT_DESK, 1, p(RIGHT_DESK + 0.51, -0.84), True))
        body = anatomy()
        backdrop = VGroup(body[0], body[1])
        head = VGroup(body[3], body[4]).set_z_index(1)
        torso = body[2]
        self.add(room)

        self.at("when the brain")
        self.play(FadeOut(room), FadeIn(backdrop), run_time=0.62)
        self.play(GrowFromCenter(head), run_time=1.16)
        self.at("it signals the body", lead=0.47)
        torso.set_fill("#436A83", 0.91)
        self.play(FadeIn(torso, shift=DOWN * 0.28), Create(body.nerve), run_time=1.32)
        self.play(travel(body.nerve, radius=0.34), run_time=0.95)

        sympathetic = label("Sympathetic\nnervous system", 3.39, 0.98, TEXT, 39, 4.8)
        self.at("the body's fast action branch")
        self.play(Create(body.branch, run_time=1.57),
                  torso.animate(run_time=1.57).set_fill("#294961", 0.91),
                  FadeIn(sympathetic, shift=UP * 0.16, run_time=0.67))

        self.at("within seconds", lead=0.48)
        self.play(FadeIn(body.heart), run_time=0.43)
        beat = body.heart[1].copy().stretch(1.42, 1)
        self.play(Transform(body.heart[1], beat, rate_func=there_and_back), run_time=0.68)
        self.play(Transform(body.heart[1], beat, rate_func=there_and_back), run_time=0.46)
        self.at("and triggers adrenaline", lead=0.51)
        self.play(FadeOut(sympathetic), travel(body.branch, radius=0.34), run_time=0.84)
        self.play(FadeIn(body.gland), Create(body.blood), run_time=0.91)
        adrenaline = label("Adrenaline", 3.39, 1.27, CORAL, 54)
        self.at("a hormone", lead=0.19)
        dots, flow = release(body.blood, 5)
        self.play(FadeIn(adrenaline), run_time=0.48)
        self.play(flow, run_time=2.91)
        self.finish()


class S05SlowerAlarm(SpokenScene):
    def construct(self):
        body = anatomy()
        adrenaline = label("Adrenaline", 3.39, 1.27, CORAL, 54)
        prior = hormone_stream(body.blood, [1.0, .918, .816, .714, .612])
        self.add(body, body.nerve, body.branch, body.heart, body.gland, body.blood, prior, adrenaline)
        signal = body.slower

        self.at("a slower hormone wave")
        self.play(FadeOut(body.nerve), FadeOut(body.branch), FadeOut(body.heart),
                  FadeOut(prior), FadeOut(adrenaline),
                  body[4].animate.set_fill(VIOLET, 0.82), run_time=1.55)
        self.at("brain signals tell", lead=0.43)
        self.play(Create(signal), run_time=0.97)
        self.play(travel(signal, radius=0.34), body[4].animate.set_fill("#56466B", 1),
                  run_time=1.36)

        self.at("to release a hormone", lead=0.26)
        dots, flow = release(body.blood, 8)
        cortisol = label("Cortisol", 3.39, 1.30, CORAL, 54)
        self.play(flow, Succession(Wait(1.05), FadeIn(cortisol, run_time=0.62)),
                  run_time=2.77)
        self.at("it peaks tens of minutes", lead=0.38)
        elapsed = boxed_label("Tens of minutes", TEXT, size=31).move_to(p(3.39, 0.19))
        tag = label("Schematic", 3.39, -2.15, TEXT, 28)
        self.play(FadeIn(elapsed, shift=UP * 0.32), FadeIn(tag), FadeOut(signal), run_time=1.03)

        self.at("as it rises", lead=0.30)
        feedback = CurvedArrow(p(2.10, -1.52), body.gland.get_bottom() + DOWN * 0.12,
                               angle=-1.12, color=CORAL, stroke_width=4, tip_length=0.18)
        self.play(Create(feedback), run_time=1.65)
        self.at("to slow further release", lead=0.32)
        narrowed = hormone_stream(body.blood, [1, 1, 1, .86, .73, .60, .48, .37])
        narrowed[:3].set_opacity(0)
        first = body.blood.get_start()
        fresh = hormone_stream(body.blood, [0])[0]
        self.play(Transform(dots, narrowed, rate_func=linear), FadeOut(elapsed),
                  MoveAlongPath(fresh, Line(first, body.blood.point_from_proportion(.17)),
                                rate_func=linear), run_time=1.66)
        self.at("negative feedback", lead=0.45)
        brake = label("Negative feedback", 3.39, 1.30, CORAL, 36, 4.8)
        self.play(swap(cortisol, brake), run_time=0.86)
        self.play(FadeOut(feedback), run_time=0.72)
        self.finish()


class S06ControlAndJudgment(SpokenScene):
    def construct(self):
        body = anatomy()
        dots = hormone_stream(body.blood, [.86, .73, .60, .48, .37, .17])
        pages = overhead(show_titles=False)
        body_view = VGroup(body, body.gland, body.blood, dots)
        body_labels = VGroup(label("Negative feedback", 3.39, 1.30, CORAL, 36, 4.8),
                             label("Schematic", 3.39, -2.15, TEXT, 28))
        self.add(body_view, body_labels)
        self.at("also gives researchers", lead=0.74)
        self.play(FadeOut(body_labels), run_time=0.36)
        self.play(FadeOut(body_view, scale=0.92), FadeIn(pages, scale=0.87), run_time=1.48)
        self.play(*[FadeIn(page.word) for page in pages], run_time=0.46)
        self.at("to track the response", lead=0.46)
        review = label("Adult lab studies", size=43)
        self.play(FadeIn(review, shift=UP * 0.16), run_time=0.78)

        low = boxed_label("Low control", GOLD, size=35).move_to(p(LEFT_DESK, -1.08))
        judged = boxed_label("Being judged", GOLD, size=35).move_to(p(RIGHT_DESK, -1.08))
        for note in (low, judged):
            note.box.set_fill("#302B23", 1)
            note.label.set_color(TEXT)
        combined = label("+", 0, -1.08, GOLD, 48)

        # One schematic meter for the combined conditions.
        track = slab(4.34, 0.46, p(0, -3.30), fill=NAVY, edge=EDGE, radius=0.10)
        cortisol = label("Cortisol", -3.09, -3.30, CORAL, 28)
        amount = ValueTracker(0.02)
        fill = always_redraw(lambda: RoundedRectangle(
            width=4.08 * amount.get_value(), height=0.25,
            corner_radius=min(0.08, 1.35 * amount.get_value()),
            stroke_width=0, fill_color=CORAL, fill_opacity=1,
        ).move_to(p(-2.04 + 2.04 * amount.get_value(), -3.30)))
        tag = schematic()
        self.at("in a review", lead=0.45)
        self.play(FadeIn(low, shift=UP * 0.24), FadeIn(judged, shift=UP * 0.24),
                  FadeIn(combined), run_time=0.42)
        self.play(FadeIn(track), FadeIn(cortisol), FadeIn(tag), run_time=0.35)
        self.add(fill)
        self.play(amount.animate.set_value(1), run_time=self.t_of("highest and settled") - self.elapsed())
        self.at("and settled slowest", lead=0.24)
        self.play(amount.animate.set_value(0.74),
                  run_time=self.t_of("people had little control") - 0.12 - self.elapsed(),
                  rate_func=linear)
        self.at("people had little control", lead=0.12)
        self.play(amount.animate.set_value(0.47), Indicate(low.box, color=GOLD, scale_factor=1.05),
                  run_time=1.52)
        self.at("others could judge", lead=0.23)
        self.play(amount.animate.set_value(0.15), Indicate(judged.box, color=GOLD, scale_factor=1.05),
                  run_time=1.58)
        fill.clear_updaters()
        self.play(FadeOut(VGroup(track, fill, cortisol, tag, low, judged, combined, review)), run_time=0.64)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        pages = overhead()
        room = classroom(right="tense")
        self.add(pages)
        self.at("your judgment shapes")
        appraisal = VGroup(appraisal_ticket(LEFT_DESK, "Challenge"), appraisal_ticket(RIGHT_DESK, "Threat"))
        self.play(FadeIn(appraisal, shift=UP * 0.20), run_time=1.18)

        self.at("the time under strain")
        self.play(FadeOut(appraisal), *[FadeOut(page.word) for page in pages], run_time=0.36)
        for page in pages:
            page.remove(page.word)
        self.play(FadeOut(pages, scale=0.92), FadeIn(room, scale=0.93),
                  run_time=1.02)
        self.at("look at the two desks", lead=0.47)
        self.play(FadeIn(room.alarms[0]), FadeIn(room.alarms[1]), run_time=0.91)

        self.at("at 1 the quiz ends", lead=0.53)
        target = prediction_world()
        halfway = desk_quiz(LEFT_DESK).shift(LEFT * 0.45).rotate(-0.07)
        self.play(Transform(room.papers[0], halfway), run_time=1.90)

        self.at("at the other", lead=0.27)
        book = planner(RIGHT_DESK)
        self.play(swap(room.papers[1], book), Transform(room.hands[1], planner_hand()), run_time=1.08)
        self.at("keep coming", lead=0.45)
        self.play(Transform(book.page, planner(RIGHT_DESK, 1).page), run_time=0.74)
        self.play(Transform(book.page, planner(RIGHT_DESK, 0).page), run_time=0.49)

        self.at("when can the body recover", lead=0.43)
        question = prediction_card()
        self.play(FadeIn(question), run_time=0.68)
        self.play(Transform(book.page, target.papers[1].page),
                  Transform(room.papers[0], target.papers[0]),
                  run_time=1.91, rate_func=linear)
        self.finish()


class S08PredictPause(PredictPause):
    QUESTION = QUESTION
    CARD = QUESTION_STYLE
    SECONDS = 4.5

    def backdrop(self):
        return prediction_world()

    def construct(self):
        self.add(self.backdrop(), prediction_card())
        self.wait(self.narration_s)


def classroom_schematic():
    return schematic().shift(DOWN * 0.16)


class S09Recovery(SpokenScene):
    def construct(self):
        room = prediction_world()
        settled = classroom(left="rest", right="tense", left_paper="away", right_paper="planner",
                            left_alarm=True, right_alarm=True)
        question = prediction_card()
        self.add(room, question)

        self.at("when the quiz ends")
        self.play(FadeOut(question, run_time=0.39, rate_func=linear),
                  Transform(room.papers[0], settled.papers[0], run_time=1.06, rate_func=linear))
        self.at("the body can settle", lead=0.35)
        self.play(Transform(room.figures[0], settled.figures[0]),
                  Transform(room.alarms[0], settled.alarms[0]), run_time=2.40)
        acute = label("Acute stress", LEFT_DESK, 3.10, TEAL, 38, 5)
        self.at("acute stress")
        self.play(FadeIn(acute, shift=UP * 0.15), run_time=0.79)
        self.at("brief response", lead=0.08)
        laid_down = hand_at(LEFT_DESK, 0, p(LEFT_DESK + 0.50, -1.63))
        laid_down[1].rotate(-0.83, about_point=laid_down[2].get_center())
        self.play(Transform(room.hands[0], laid_down), run_time=1.75)

        self.at("when heavy school", lead=0.39)
        book = room.papers[1]
        page = book.page
        tag = classroom_schematic()
        self.play(Transform(page, planner(RIGHT_DESK, 0).page), FadeIn(tag),
                  book.cover.animate.set_fill("#7B5E2E"), run_time=1.10)
        chronic = label("Chronic stress", RIGHT_DESK, 3.10, CORAL, 38, 5)
        self.at("continue for months", lead=0.27)
        self.play(FadeIn(chronic, shift=UP * 0.12, run_time=0.66),
                  Transform(page, planner(RIGHT_DESK, 1).page, run_time=0.74),
                  book.cover.animate(run_time=0.74).set_fill(PAPER))
        self.play(Transform(page, planner(RIGHT_DESK, 0).page),
                  book.cover.animate.set_fill("#7B5E2E"), run_time=0.63)
        self.play(Transform(page, planner(RIGHT_DESK, 1).page),
                  book.cover.animate.set_fill(PAPER), run_time=0.76)
        self.play(Transform(page, planner(RIGHT_DESK, 0).page),
                  book.cover.animate.set_fill("#7B5E2E"), run_time=0.67)

        self.at("strain can become chronic", lead=0.26)
        self.play(Transform(room.alarms[1], pulse_mark(RIGHT_DESK, 0.39, scale=1.30)), run_time=0.92)
        self.at("it lasts without steady recovery", lead=0.27)
        self.play(Transform(page, planner(RIGHT_DESK, 0.78).page),
                  book.cover.animate.set_fill(PAPER), run_time=1.64)
        self.play(Transform(room.alarms[1], pulse_mark(RIGHT_DESK, 0.39)), run_time=0.91)
        self.finish()


def stage_view():
    """A closer crop of the right desk with the planner opened beside it."""
    figure = student(-3.38, 1, "tense").scale(1.23, about_point=p(-3.38, -0.58))
    desk_top = desk(-3.38).scale(0.98, about_point=p(-3.38, -0.58))
    beat = pulse_mark(-3.38, 0.57, scale=1.22)
    page = slab(5.85, 5.48, p(3.05, -0.20), fill=PAPER, edge=GOLD, radius=0.23)
    seam = Line(p(0.43, 2.17), p(0.43, -2.56), color=GOLD, stroke_width=2)
    tabs = VGroup(*[
        slab(0.47, 0.75, p(1.49 + i * 1.52, 2.11), fill=DESKTOP, edge=GOLD, radius=0.10)
        for i in range(3)
    ])
    g = VGroup(figure, desk_top, beat, page, seam, tabs)
    g.figure, g.desk, g.beat, g.page, g.tabs = figure, desk_top, beat, page, tabs
    return g


def stages_heading():
    return label("General Adaptation\nSyndrome", 3.05, 1.24, TEXT, 32, 4.8)


class S10Stages(SpokenScene):
    def construct(self):
        room = classroom(left="rest", right="tense", left_paper="away", right_paper="planner",
                         left_alarm=True, right_alarm=True, fold=0.78)
        laid_down = hand_at(LEFT_DESK, 0, p(LEFT_DESK + 0.50, -1.63))
        laid_down[1].rotate(-0.83, about_point=laid_down[2].get_center())
        room.hands[0].become(laid_down)
        wide_labels = VGroup(label("Acute stress", LEFT_DESK, 3.10, TEAL, 38, 5),
                             label("Chronic stress", RIGHT_DESK, 3.10, CORAL, 38, 5))
        stages = stage_view()
        wide_tag = classroom_schematic()
        tag = schematic()
        self.add(room, wide_labels, wide_tag)

        self.at("an early model")
        school, work = room.papers[1][2:4]
        self.play(FadeOut(wide_labels), FadeOut(wide_tag), FadeOut(school), FadeOut(work),
                  run_time=0.40)
        room.papers[1].remove(school, work)
        self.play(FadeOut(room, shift=LEFT * 0.24),
                  FadeIn(stages, shift=RIGHT * 0.30, scale=0.94), FadeIn(tag), run_time=0.94)
        self.at("in three stages", lead=0.42)
        self.play(LaggedStart(*[Indicate(tab, color=GOLD, scale_factor=1.16) for tab in stages.tabs],
                              lag_ratio=0.50), run_time=1.70)

        self.at("it's called general adaptation syndrome")
        name = stages_heading()
        self.play(FadeIn(name, shift=UP * 0.14), run_time=1.38)

        self.at("alarm mobilizes energy", lead=0.47)
        alarm = label("Alarm", 3.05, 0.26, CORAL, 53)
        self.play(stages.tabs[0].animate.set_fill(CORAL, 0.85),
                  stages.figure.animate.stretch(1.08, 1, about_edge=DOWN),
                  Transform(stages.beat[1], stages.beat[1].copy().stretch(1.40, 1)),
                  run_time=0.81)
        self.play(FadeIn(alarm, shift=UP * 0.13), run_time=0.64)
        self.play(Transform(stages.beat[1], stages.beat[1].copy().stretch(0.86, 1),
                            rate_func=there_and_back), run_time=1.38)

        self.at("in resistance", lead=0.31)
        resistance = label("Resistance", 3.05, 0.26, CORAL, 53)
        self.play(swap(alarm, resistance), stages.tabs[0].animate.set_fill(DESKTOP, 1),
                  stages.tabs[1].animate.set_fill(CORAL, 0.85), run_time=0.79)
        self.at("the first rush fades", lead=0.30)
        self.play(Transform(stages.beat[1], pulse_mark(-3.38, 0.57, scale=1.22)[1]), run_time=1.68)
        self.at("stays on alert", lead=0.29)
        meter = slab(3.61, 0.41, p(3.05, -1.43), fill=NAVY, edge=TEAL, radius=0.09)
        interval = slab(3.35, 0.21, p(3.05, -1.43), fill=TEAL, edge=TEAL, radius=0.06, stroke=0)
        recovery = label("Recovery", 3.05, -0.79, TEAL, 30)
        self.play(FadeIn(VGroup(meter, interval, recovery)), run_time=0.67)

        self.at("in exhaustion", lead=0.38)
        exhaustion = label("Exhaustion", 3.05, 0.26, CORAL, 53)
        self.play(swap(resistance, exhaustion), stages.tabs[1].animate.set_fill(DESKTOP, 1),
                  stages.tabs[2].animate.set_fill(CORAL, 0.85), run_time=0.88)
        self.at("recovery weakens", lead=0.26)
        self.play(interval.animate.stretch(0.23, 0, about_edge=LEFT), run_time=1.43)
        self.at("and illness becomes more likely", lead=0.19)
        risk = label("Illness more likely", 3.05, -2.17, TEXT, 31)
        self.play(FadeIn(risk, shift=UP * 0.13), run_time=0.82)
        self.finish()


def heart_and_vessels():
    heart = VMobject(stroke_color=CORAL, stroke_width=4, fill_color="#633B47", fill_opacity=1)
    heart.start_new_path(p(3.39, -1.71))
    heart.add_cubic_bezier_curve_to(p(1.10, -0.40), p(1.62, 1.01), p(2.57, 0.94))
    heart.add_cubic_bezier_curve_to(p(3.02, 0.92), p(3.30, 0.64), p(3.39, 0.36))
    heart.add_cubic_bezier_curve_to(p(3.53, 0.65), p(3.88, 0.98), p(4.35, 0.94))
    heart.add_cubic_bezier_curve_to(p(5.33, 0.87), p(5.42, -0.45), p(3.39, -1.71))
    vessel = route([(2.02, -0.31), (2.86, -0.31), (3.10, 0.02), (3.37, -0.73),
                    (3.67, -0.13), (4.66, -0.13)], CORAL, 6)
    return VGroup(heart, vessel)


def immune_shield():
    shield = Polygon(p(2.15, 0.74), p(3.39, 1.12), p(4.63, 0.74), p(4.52, -0.62),
                     p(4.04, -1.32), p(3.39, -1.75), p(2.74, -1.32), p(2.26, -0.62),
                     color=TEXT, fill_color=SLATE, fill_opacity=1, stroke_width=4)
    inner = shield.copy().scale(0.78).set_fill(NAVY, 1).set_stroke(EDGE, 3)
    return VGroup(shield, inner)


class S11Wear(SpokenScene):
    def construct(self):
        stages = stage_view()
        stages.figure.stretch(1.08, 1, about_edge=DOWN)
        stages.tabs[2].set_fill(CORAL, 0.85)
        interval = slab(3.35, 0.21, p(3.05, -1.43), fill=TEAL, edge=TEAL, radius=0.06, stroke=0)
        interval.stretch(0.23, 0, about_edge=LEFT)
        meter = slab(3.61, 0.41, p(3.05, -1.43), fill=NAVY, edge=TEAL, radius=0.09)
        stage_labels = VGroup(stages_heading(), label("Exhaustion", 3.05, 0.26, CORAL, 53),
                              label("Recovery", 3.05, -0.79, TEAL, 30),
                              label("Illness more likely", 3.05, -2.17, TEXT, 31))
        opening = VGroup(stages, meter, interval)
        body, tag = anatomy(), schematic()
        self.add(opening, stage_labels, tag)

        self.at("researchers now explain")
        self.play(FadeOut(stage_labels), run_time=0.39)
        self.play(FadeOut(opening, scale=0.95), FadeIn(body, scale=0.93), run_time=0.84)
        self.at("wear on the body's control systems", lead=0.45)
        self.play(Create(body.nerve), FadeIn(body.heart), run_time=1.68)

        self.at("an alarm can keep restarting", lead=0.50)
        pause = pulse_mark(-2.63, -0.58, TEAL, True, 0.82)
        loud = body.heart.copy()
        signal = pulse_mark(3.39, -0.01, scale=2.65)
        signal[0].set_fill("#79404B")
        rest = pulse_mark(3.39, -0.01, TEAL, True, 2.65)
        trace = signal.copy()
        self.play(travel(body.nerve, radius=0.34), GrowFromCenter(trace), run_time=0.93)
        self.play(Transform(body.heart, pause), Transform(trace, rest), run_time=0.48)
        self.play(travel(body.nerve, radius=0.34), Transform(body.heart, loud),
                  Transform(trace, signal), run_time=0.91)
        self.at("take a long time", lead=0.16)
        self.play(Transform(body.heart, pause), Transform(trace, rest), run_time=2.64, rate_func=linear)

        self.at("over time that strain", lead=0.36)
        self.play(FadeOut(body.nerve), FadeOut(trace), run_time=0.53)
        heart = heart_and_vessels()
        self.play(GrowFromCenter(heart[0]), run_time=0.91)
        self.at("the heart and blood vessels", lead=0.39)
        cardio = label("Heart and blood vessels", 3.39, 1.80, CORAL, 32, 4.84)
        self.play(Create(heart[1]), FadeIn(cardio), run_time=1.08)
        self.play(heart[1].animate.set_stroke(width=9), run_time=1.22)

        self.at("it can also wear", lead=0.43)
        shield = immune_shield()
        immune = label("Immune defenses", 3.39, 1.80, TEXT, 35)
        self.play(FadeOut(VGroup(heart, cardio)), run_time=0.51)
        self.play(GrowFromCenter(shield, run_time=1.15), FadeIn(immune, run_time=0.68))
        self.at("regulate immune defenses", lead=0.18)
        self.play(shield[1].animate.set_stroke(CORAL, 5), run_time=1.05)
        self.finish()


class S12Return(SpokenScene):
    def construct(self):
        body = anatomy()
        shield = immune_shield()
        shield[1].set_stroke(CORAL, 5)
        start = VGroup(body, pulse_mark(-2.63, -0.58, TEAL, True, 0.82), shield)
        old_labels = VGroup(label("Immune defenses", 3.39, 1.80, TEXT, 35), schematic())
        self.add(start, old_labels)
        room = classroom()
        self.at("back at the desks")
        self.play(FadeOut(old_labels), run_time=0.36)
        self.play(FadeOut(start, scale=0.95), FadeIn(room, scale=0.97), run_time=0.96)

        self.at("the students saw", lead=0.27)
        left = label("Challenge", LEFT_DESK, 3.11, VIOLET, 37, 5)
        right = label("Threat", RIGHT_DESK, 3.11, VIOLET, 37, 5)
        self.play(FadeIn(left, shift=UP * 0.13), FadeIn(right, shift=UP * 0.13), run_time=0.76)
        self.at("different ways to handle", lead=0.36)
        ready = label("Feels prepared", LEFT_DESK, 3.11, VIOLET, 37, 5)
        doubts = label("Feels unprepared", RIGHT_DESK, 3.11, VIOLET, 37, 5)
        self.play(swap(left, ready), swap(right, doubts), run_time=1.11)

        self.at("the quiz eventually ends", lead=0.51)
        settled = classroom(left="rest", right="rest", left_paper="away", left_alarm=True)
        if_ready = VGroup(ready, doubts)
        self.play(FadeOut(if_ready), Transform(room.papers[0], settled.papers[0]),
                  Transform(room.figures[0], settled.figures[0]),
                  Transform(room.figures[1], settled.figures[1]), run_time=1.86)
        self.play(FadeIn(settled.alarms[0]), run_time=0.57)

        self.at("when demands keep returning", lead=0.40)
        book = planner(RIGHT_DESK)
        self.play(swap(room.papers[1], book), run_time=0.95)
        self.play(Transform(room.figures[1], student(RIGHT_DESK, 1, "tense")),
                  Transform(room.hands[1], planner_hand()),
                  FadeIn(room.alarms[1]), Transform(book.page, planner(RIGHT_DESK, 0.78).page),
                  run_time=1.37)
        self.at("less chance to settle", lead=0.40)
        self.play(Transform(room.alarms[1][1], room.alarms[1][1].copy().stretch(1.35, 1),
                            rate_func=there_and_back), run_time=0.66)
        dim = slab(13.0, 6.88, ORIGIN, fill=BG, edge=BG, radius=0.36, stroke=0).set_fill(opacity=0.45)
        self.play(FadeIn(dim), run_time=0.60)
        self.finish()


class S13End(EndCard):
    LINE = "Appraisal shapes the alarm, and time under stress shapes the wear."
