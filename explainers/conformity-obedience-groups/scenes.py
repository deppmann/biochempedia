"""An overhead tabletop ties the line task, the switch panel, and the role records together."""

from bp_parts import *

# GOLD: the person whose choice we follow. BLUE: peers or the learner.
# PURPLE: directions from staff. TEXT: task paper and records. GREY: tabletop.
PURPLE = "#A888E0"
TABLE = "#282E38"
PAPER = "#E8EAF0"
INK = "#222C3A"
RULE = "#9BA6B6"
BLUE_PAPER = "#213E4B"
GOLD_INK = "#825A12"
PURPLE_INK = "#543779"

SEAT = (1.13, -2.6, 0)
REPLY = (4.15, -2.58, 0)
PEER_CENTER = (3.59, 0.49, 0)
PEER_X = (1.94, 3.42, 5.04)
MARK_Y = -0.25
PEER_OFF = RIGHT * 0.42
SHEET = (0, 0.16, 0)


def tabletop():
    return RoundedRectangle(
        width=13.26, height=7.30, corner_radius=0.26,
        fill_color=TABLE, fill_opacity=1, stroke_color=GREY, stroke_opacity=0.3,
        stroke_width=2,
    ).set_z_index(-20)


def paper(width, height, center, fill=PAPER, edge=None):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.17,
        fill_color=fill, fill_opacity=1, stroke_color=edge or fill,
        stroke_width=2,
    ).move_to(center)


def rule(start, end, color=RULE, width=2):
    return Line(start, end, color=color, stroke_width=width).set_cap_style(CapStyleType.ROUND)


def token(color, center, scale=1):
    """A flat person counter, with the head above the shoulders."""
    base = Circle(radius=0.50, stroke_color=color, stroke_width=2.5,
                  fill_color=INK, fill_opacity=1)
    head = Circle(radius=0.115, color=color, fill_opacity=1).move_to(UP * 0.125)
    shoulders = Ellipse(width=0.41, height=0.16, color=color, fill_opacity=1)
    shoulders.move_to(DOWN * 0.15)
    return VGroup(base, head, shoulders).scale(scale).move_to(center)


def line_card():
    """The printed target and option B have the same length."""
    base = paper(6.15, 5.32, (-2.9, 0.06, 0))
    lengths = (1.94, 1.22, 1.94, 2.54)
    rows = (1.49, 0.10, -0.75, -1.60)
    labels = VGroup()
    lines = VGroup()
    for name, length, y in zip(("Target", "A", "B", "C"), lengths, rows):
        labels.add(T(name, 32, INK, weight=BOLD).move_to((-4.88, y, 0)))
        lines.add(rule((-3.73, y, 0), (-3.73 + length, y, 0), INK, 7))
    divider = rule((-5.48, 0.81, 0), (-0.45, 0.81, 0))
    card = VGroup(base, divider, labels, lines)
    card.lines = lines
    return card


def line_emphasis(card, index, color):
    return SurroundingRectangle(card.lines[index], buff=0.20, corner_radius=0.12,
                                color=color, stroke_width=3)


def peers(marked=6):
    board = paper(5.45, 3.98, PEER_CENTER, fill=BLUE_PAPER, edge=BLUE)
    title = T("Group answers", 35, BLUE, weight=BOLD).move_to((3.59, 1.88, 0))
    labels = VGroup(*(T(letter, 32, TEXT, weight=BOLD).move_to((x, 0.80, 0))
                      for letter, x in zip("ABC", PEER_X)))
    dividers = VGroup(*(rule((x, 1.13, 0), (x, -1.15, 0), BLUE, 1.6)
                        for x in (2.68, 4.17)))
    marks = VGroup()
    for i in range(6):
        x = PEER_X[2] + (i - 2.5) * 0.193
        marks.add(rule((x, MARK_Y - 0.44, 0), (x, MARK_Y + 0.44, 0), BLUE, 8))
    group = VGroup(board, title, dividers, labels, *marks[:marked])
    group.marks = marks
    return group


def answer_slip(center=REPLY):
    box = paper(4.0, 1.21, center)
    text = T("Your answer", 28, INK, weight=BOLD).move_to(box.get_center() + LEFT * 0.66)
    field_center = box.get_center() + RIGHT * 1.21
    field = RoundedRectangle(width=0.60, height=0.66, corner_radius=0.1,
                             color=GOLD_INK, stroke_width=2.0).move_to(field_center)
    slip = VGroup(box, text, field)
    slip.field = field
    return slip


def answer_tile(center):
    tile = boxed_label("C", GOLD_INK, size=30, box=(0.57, 0.61), pad=0.12, min_size=28)
    tile.box.set_fill("#F2DBAA", 1)
    return tile.move_to(center)


def pencil(center):
    shaft = rule(LEFT * 0.23, RIGHT * 0.17, GOLD, 5)
    tip = Triangle(color=GOLD, fill_opacity=1, stroke_width=0).scale(0.085)
    tip.rotate(-PI / 2).next_to(shaft, RIGHT, buff=-0.015)
    return VGroup(shaft, tip).rotate(-PI / 4).move_to(center)


def condition_record(title, correct):
    base = paper(5.45, 3.98, PEER_CENTER)
    heading = T(title, 35, INK, weight=BOLD).move_to((3.59, 1.77, 0))
    frame = RoundedRectangle(width=2.22, height=1.7, corner_radius=0.15,
                             color=RULE, stroke_width=2.0).move_to((3.59, 0.03, 0))
    if correct:
        mark = VMobject(color=GOLD_INK, stroke_width=10).set_points_as_corners(
            [(3.10, 0.08, 0), (3.43, -0.27, 0), (4.11, 0.46, 0)])
    else:
        mark = VGroup(rule((3.18, -0.38, 0), (4.00, 0.44, 0), INK, 9),
                      rule((3.18, 0.44, 0), (4.00, -0.38, 0), INK, 9))
    backing = paper(2.15, 1.62, frame.get_center(),
                    fill="#E5D4AC" if correct else "#C3CBDB").set_z_index(1)
    return VGroup(base, heading, frame), VGroup(backing, mark.set_z_index(2))


def condition_label(title):
    return boxed_label(title, TEXT, size=32, min_size=28).move_to((3.65, 2.93, 0))


def reply_bundle():
    return token(GOLD, SEAT), answer_slip()


def draw_marks(scene, board, seconds):
    scene.play(LaggedStart(*(Create(mark) for mark in board.marks),
                           lag_ratio=0.60), run_time=seconds)


def replica(dx, dy, lengths):
    """Unscored variants, exposed at the right edge of a fanned stack."""
    base = paper(6.15, 5.32, (-2.9, 0.06, 0), fill="#CCD4DE", edge=RULE)
    lines = VGroup(*(rule((-1.55 - length, y, 0), (-1.55, y, 0), INK, 5)
                     for y, length in zip((1.34, 0.31, -0.62, -1.49), lengths)))
    return VGroup(base, lines).shift([dx, dy, 0])


def prediction_slip(y, face_up=True, x=3.62):
    base = paper(5.08, 1.51, (x, y, 0), fill=PAPER if face_up else "#A8B3C1")
    if not face_up:
        seam = rule((x - 2.28, y + 0.49, 0), (x + 2.28, y + 0.49, 0), "#8491A1")
        return VGroup(base, seam)
    letters = VGroup(*(T(letter, 36, INK, weight=BOLD).move_to((x + dx, y, 0))
                       for letter, dx in zip("ABC", (-1.52, 0, 1.52))))
    selection = Circle(radius=0.38, color=GOLD_INK, stroke_width=4).move_to(letters[2])
    return VGroup(base, selection, letters)


def predict_question():
    return question_card("Can you tell why?", y=2.40, size=36).move_to((3.62, 2.40, 0))


def predict_world():
    return tabletop(), line_card(), prediction_slip(0.74), prediction_slip(-1.09)


def staff_slip(text="Direct command", center=(3.05, 0.95, 0)):
    return boxed_label(text, PURPLE, size=31, min_size=28,
                       fill_opacity=0.15, pad=0.23).move_to(center)


def diagram_sheet():
    return paper(11.90, 5.45, SHEET)


def diagram_tag():
    return scope_tag(size=28, color=TEXT)


def switch_bank(n):
    switches = VGroup()
    for x in (-4.58, -3.50, -2.42, -1.34, -0.26)[:n]:
        frame = paper(0.83, 0.91, (x, -1.26, 0), fill="#45546A", edge=INK)
        toggle = rule((x - 0.17, -1.37, 0), (x + 0.17, -1.15, 0), PAPER, 6)
        switches.add(VGroup(frame, toggle))
    return switches


def pointer(index):
    x = (-4.58, -3.50, -2.42, -1.34, -0.26)[index]
    arrow = Triangle(color=GOLD_INK, fill_opacity=1, stroke_width=0).scale(0.21).rotate(PI)
    arrow.move_to((x, -0.51, 0))
    surround = RoundedRectangle(width=0.94, height=1.02, corner_radius=0.15,
                                color=GOLD_INK, stroke_width=5.5).move_to((x, -1.26, 0))
    return VGroup(arrow, surround)


def shock_parts(step=1):
    participant = token(GOLD, (-3.93, 0.16, 0))
    experimenter = token(PURPLE, (-4.77, 1.94, 0), 0.80)
    direction = staff_slip("Give a stronger shock", (-1.99, 1.94, 0))
    direction.box.set_fill("#DDD1ED", 1).set_stroke(PURPLE_INK, 2)
    direction.label.set_color(PURPLE_INK)
    divider = VGroup(rule((2.04, 2.25, 0), (2.04, -0.73, 0)),
                     rule((2.04, -1.69, 0), (2.04, -2.19, 0)))
    learner = token(BLUE, (4.05, 0.36, 0), 1.25)
    learner_label = place_label(T("Learner", 32, INK, weight=BOLD), learner, dirs=(UP,), buff=0.24)
    device = switch_bank(5)
    return participant, experimenter, direction, divider, learner, learner_label, device, pointer(step)


def disconnect():
    left = rule((0.29, -1.26, 0), (1.64, -1.26, 0), INK, 13)
    right = rule((2.47, -1.26, 0), (4.69, -1.26, 0), INK, 13)
    ends = VGroup(*(Circle(radius=0.13, color=INK, stroke_width=4,
                           fill_color=PAPER, fill_opacity=1).move_to((x, -1.26, 0))
                    for x in (1.64, 2.47)))
    label = T("No shocks\nto learner", 31, INK, weight=BOLD, line_spacing=0.78).move_to((4.09, -1.94, 0))
    return left, right, ends, label


GUARD_ROLE = (-4.31, 0.98, 0)
GUARD_HOME = (-4.31, -0.86, 0)
GUARD_AT_GATE = (-2.88, -0.86, 0)
PRISONER_ROLE = (3.72, 0.98, 0)
PRISONER_HOME = (3.72, -0.86, 0)
GATE_AT = (-1.51, -1.04, 0)


def role_card(text, center, color):
    return boxed_label(text, color, size=33, min_size=28, box=(2.06, 0.75), pad=0.16,
                       fill_opacity=0.08).move_to(center)


def gate(closed=False):
    anchor = Dot(GATE_AT, radius=0.13, color=INK)
    arm = rule(GATE_AT, anchor.get_center() + (UP if closed else RIGHT) * 1.42, INK, 9)
    stop = Circle(radius=0.10, color=INK, stroke_width=3).move_to(anchor.get_center() + UP * 1.42)
    return VGroup(anchor, arm, stop)


def roster(closed=False):
    return (
        role_card("Guard", GUARD_ROLE, GOLD_INK), role_card("Prisoner", PRISONER_ROLE, "#215D73"),
        token(GOLD, GUARD_AT_GATE if closed else GUARD_HOME),
        token(BLUE, PRISONER_HOME), gate(closed),
    )


def audit_prompt():
    prompt = role_card("Act tough", (-1.65, 0.98, 0), PURPLE_INK)
    prompt.box.set_fill("#E2D7EE", 1)
    return prompt


def audit_panels():
    panels = TwoPanel("Study records", "No uncoached group", colors=(INK, INK),
                      top=2.48, bottom=-2.20, gap=0.30, width=11.12, size=31)
    panels.right_frame.set_fill("#BAC6D6", 1)
    return panels


def recorded_response():
    return paper(4.62, 1.69, (-2.85, -0.92, 0), fill="#BDC9D8", edge="#BDC9D8")


def evidence_paths():
    return VGroup(
        Arrow((-4.30, 0.47, 0), (-3.22, -0.43, 0), buff=0, color=GOLD_INK,
              stroke_width=4, max_tip_length_to_length_ratio=0.17),
        Arrow((-1.73, 0.47, 0), (-2.55, -0.38, 0), buff=0, color=PURPLE_INK,
              stroke_width=4, max_tip_length_to_length_ratio=0.17),
    )


class S00Hook(SpokenScene):
    def construct(self):
        card, group = line_card(), peers(0)
        student, reply = reply_bundle()
        self.add(tabletop(), card, group)
        self.at("six students", lead=0)
        draw_marks(self, group, 2.75)
        self.at("would you agree")
        self.play(FadeIn(reply, shift=RIGHT * 0.45),
                  FadeIn(student, shift=DOWN * 0.62), run_time=1.55)
        self.at("the matching line", lead=0.16)
        self.play(card.animate.stretch(0.935, 0), run_time=0.82)
        pair = VGroup(line_emphasis(card, 0, GOLD_INK), line_emphasis(card, 2, GOLD_INK))
        self.play(LaggedStart(*(Create(box) for box in pair), lag_ratio=0.65), run_time=1.33)
        self.at("had people answer", lead=0.82)
        self.play(FadeOut(pair), card.animate.stretch(1 / 0.935, 0), run_time=0.83)
        self.play(student.animate.rotate(-0.25).shift(RIGHT * 0.14), run_time=0.79)
        self.at("hearing most of")
        self.play(student.animate.move_to(SEAT).rotate(0.25), run_time=1.57)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Social Influence: Conformity, Obedience and Groups"
    TITLE = "Conformity, Obedience and Social Roles"

    def construct(self):
        card, group = line_card(), peers()
        student, reply = reply_bundle()
        title = fit_text(self.TITLE, max_w=11.6, size=39, min_size=30, font=TITLE_FONT)
        title.move_to((0, 3.17, 0))
        self.add(tabletop(), card, reply, student, group)
        group.shift(DOWN * 0.36)
        self.play(FadeIn(title), group.animate.shift(UP * 0.36),
                  student.animate.rotate(-0.18), run_time=0.75)
        self.play(student.animate.rotate(0.18), run_time=0.7)
        self.wait(0.55)


class S02LineTest(SpokenScene):
    def construct(self):
        card, group = line_card(), peers()
        student, reply = reply_bundle()
        back = paper(5.45, 3.98, PEER_CENTER, fill=BLUE_PAPER, edge=BLUE)
        instruction = T("Choose this line", 34, BLUE, weight=BOLD).move_to((3.59, 1.74, 0))
        arrow = Arrow((2.34, -0.84, 0), (-0.98, -1.60, 0),
                      buff=0, color=BLUE, stroke_width=5)
        self.add(tabletop(), card, group, student, reply)
        self.at("were trained helpers")
        self.play(FadeOut(group, shift=UP * 0.18), run_time=0.60)
        self.play(GrowFromCenter(back), run_time=0.55)
        self.at("were told to name", lead=0.47)
        self.play(FadeIn(instruction), run_time=0.36)
        self.play(GrowArrow(arrow), run_time=1.70)
        self.at("a separate group", lead=0.55)
        self.play(FadeOut(VGroup(back, instruction, arrow)), run_time=0.40)
        written, tick = condition_record("Written alone", True)
        self.play(FadeIn(written, shift=LEFT * 0.84), run_time=1.20)
        self.at("without hearing anyone")
        pen = pencil(reply.field.get_center() + UL * 0.50)
        self.play(FadeIn(pen, shift=UP * 0.16), run_time=0.33)
        self.play(pen.animate.shift(DR * 0.29), run_time=1.10)
        self.at("rarely made mistakes")
        schematic = diagram_tag().move_to((-4.72, -3.18, 0))
        answer_highlight = line_emphasis(card, 2, GOLD_INK)
        self.play(FadeIn(tick[0]), Create(tick[1]), Create(answer_highlight),
                  FadeIn(schematic), run_time=1.10)
        self.at("errors rose when")
        aloud, cross = condition_record("Answered aloud", False)
        self.play(swap(VGroup(written, tick), aloud), FadeOut(pen), FadeOut(answer_highlight), run_time=0.93)
        self.at("named the wrong line", lead=0.34)
        self.play(FadeIn(cross[0]), Create(cross[1]), run_time=1.77)
        self.finish()


class S03LineReplay(NarratedScene):
    def construct(self):
        card = line_card()
        student, blank = reply_bundle()
        aloud_record, cross = condition_record("Answered aloud", False)
        schematic = diagram_tag().move_to((-4.72, -3.18, 0))
        self.add(tabletop(), card, student, blank, aloud_record, cross, schematic)
        self.play(FadeOut(VGroup(aloud_record, cross, schematic)), run_time=0.48)

        written, aloud = condition_label("Written alone"), condition_label("Answered aloud")
        board = peers()
        self.add(board)
        self.play(FadeOut(board, shift=PEER_OFF), FadeIn(written), run_time=1.1)
        pen = pencil(blank.field.get_center() + UR * 0.43)
        self.play(FadeIn(pen), run_time=0.40)
        self.play(pen.animate.shift(DL * 0.26), student.animate.rotate(-0.25), run_time=1.25)
        response = T("B", 28, GOLD_INK, weight=BOLD).move_to(blank.field)
        self.play(FadeOut(pen, shift=UR * 0.28), run_time=0.42)
        self.play(FadeIn(response), run_time=0.55)
        self.wait(0.08)

        self.play(swap(written, aloud), FadeOut(response),
                  student.animate.rotate(0.25), run_time=0.75)
        board = peers(0)
        self.play(FadeIn(board, shift=LEFT * 0.84), run_time=1.05)
        draw_marks(self, board, 2.15)
        self.play(student.animate.shift(RIGHT * 0.24).rotate(-0.25),
                  FadeIn(pen.shift(UR * 0.36)), run_time=1.08)
        # The aloud replay ends before the student's answer is given.
        self.play(student.animate.move_to(SEAT).rotate(0.25), FadeOut(pen),
                  FadeOut(aloud), run_time=0.78)
        self.finish()


class S03Replications(SpokenScene):
    def construct(self):
        card = line_card().set_z_index(4)
        group = peers()
        student, reply = reply_bundle()
        self.add(tabletop(), card, group, student, reply)
        self.at("that rise in errors", lead=0)
        self.play(FadeOut(group, shift=UP * 0.42), FadeOut(VGroup(student, reply)), run_time=1.26)
        layers = [
            replica(3.56, 0.23, (1.32, 2.00, 2.60, 1.60)),
            replica(2.84, 0.14, (2.50, 1.70, 1.24, 1.70)),
            replica(2.16, 0.07, (1.72, 1.18, 2.54, 1.72)),
        ]
        self.at("turned up in line", lead=0.7)
        self.play(LaggedStart(*(FadeIn(sheet, shift=RIGHT * 1.75) for sheet in layers),
                              lag_ratio=0.50), run_time=1.91)
        label = T("Similar line studies", 35, TEXT, weight=BOLD).move_to((-2.90, 3.22, 0))
        countries = T("Across countries", 35, TEXT, weight=BOLD).move_to((3.60, 3.22, 0))
        self.at("across many countries", lead=0.08)
        self.play(FadeIn(label), FadeIn(countries), run_time=0.70)
        self.at("the rate can vary")
        self.play(*(sheet.animate.shift(LEFT * distance)
                    for sheet, distance in zip(layers, (2.55, 2.13, 1.70))), run_time=0.50)
        rate_label = T("Error rates vary", 32, TEXT, weight=BOLD).move_to((3.60, 1.70, 0))
        schematic = T("schematic", 28, TEXT).move_to((3.60, -1.60, 0))
        cards, marks = VGroup(), VGroup()
        for x, height in zip((2.15, 3.60, 5.05), (0.72, 1.42, 0.36)):
            cards.add(paper(1.15, 2.10, (x, 0, 0), fill="#CCD4DE", edge=RULE))
            marks.add(rule((x, -0.73, 0), (x, height - 0.73, 0), INK, 9))
        self.play(FadeIn(cards), FadeIn(rate_label), FadeIn(schematic), run_time=0.35)
        self.play(*(Create(mark) for mark in marks), run_time=0.72)
        self.at("now look at what", lead=0.25)
        self.play(FadeOut(VGroup(*layers, label, countries, cards, *marks, rate_label, schematic),
                          shift=UP * 0.35), run_time=0.91)
        frame = SurroundingRectangle(reply.field, buff=0.14, corner_radius=0.12,
                                     color=GOLD_INK, stroke_width=3)
        self.play(FadeIn(VGroup(student, reply), shift=DOWN * 0.28), run_time=0.65)
        self.play(Create(frame), run_time=0.68)
        self.finish()


class S04Motives(SpokenScene):
    def construct(self):
        card, board = line_card(), peers()
        student, reply = reply_bundle()
        frame = SurroundingRectangle(reply.field, buff=0.14, corner_radius=0.12,
                                     color=GOLD_INK, stroke_width=3)
        tile = answer_tile(reply.field.get_center())
        landing = (PEER_X[2], -1.00, 0)
        heading = T("Conformity", 36, GOLD, weight=BOLD).move_to((3.60, 2.96, 0))
        self.add(tabletop(), card, student, reply, frame)
        self.at("when someone matches", lead=0)
        self.play(FadeOut(frame), FadeIn(board, shift=DOWN * 0.48), run_time=0.79)
        reply.remove(reply.field)
        self.add(tile)
        self.play(tile.animate.move_to(landing), run_time=2.30)
        self.at("that's conformity")
        self.play(FadeIn(heading), run_time=0.55)

        self.at("you might go along", lead=0.45)
        self.play(tile.animate.move_to(reply.field), FadeOut(heading), run_time=0.72)
        fit_in = T("Fit in", 36, GOLD, weight=BOLD).move_to(heading)
        self.play(student.animate.shift(RIGHT * 0.56 + UP * 0.28).rotate(-0.26), run_time=1.33)
        self.play(FadeIn(fit_in), run_time=0.44)
        self.at("normative social influence", lead=0.40)
        normative = T("Normative social influence", 32, TEXT, weight=BOLD).move_to((3.28, 3.02, 0))
        self.play(tile.animate.move_to(landing), run_time=1.23)
        self.play(swap(fit_in, normative), run_time=0.65)

        self.at("or you might trust", lead=0.50)
        self.play(tile.animate.move_to(reply.field), FadeOut(normative),
                  student.animate.move_to(SEAT).rotate(0.72), run_time=1.06)
        evidence = T("Use others as evidence", 34, GOLD, weight=BOLD).move_to(heading)
        self.play(student.animate.rotate(-0.75), run_time=1.28)
        self.play(FadeIn(evidence), run_time=0.46)
        self.at("especially when you're unsure")
        self.play(tile.animate.move_to(landing), run_time=1.65)
        self.at("informational social influence")
        informational = T("Informational social influence", 31, TEXT, weight=BOLD).move_to((3.12, 3.02, 0))
        self.play(swap(evidence, informational), run_time=1.08)
        self.wait(0.35)
        self.play(FadeOut(VGroup(board, informational, tile, student, reply)), run_time=0.6)
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        table, card, top, bottom = predict_world()
        first = prediction_slip(0.74, False)
        second = prediction_slip(-1.09, False)
        self.add(table, card)
        self.at("picture two people", lead=0)
        self.play(FadeIn(first, shift=RIGHT * 0.52), run_time=2.20)
        self.play(FadeIn(second, shift=RIGHT * 0.52), run_time=1.40)
        self.at("one wants to fit")
        self.play(first.animate.shift(LEFT * 0.78), run_time=1.50)
        self.at("the other trusts")
        self.play(second.animate.shift(LEFT * 0.78), run_time=1.60)
        self.at("their answer slips", lead=0.43)
        top.shift(LEFT * 0.78)
        bottom.shift(LEFT * 0.78)
        self.play(first.animate.stretch(0.06, 0), second.animate.stretch(0.06, 0), run_time=0.43)
        self.remove(first, second)
        self.add(top[0].stretch(0.06, 0), bottom[0].stretch(0.06, 0))
        self.play(top[0].animate.stretch(1 / 0.06, 0),
                  bottom[0].animate.stretch(1 / 0.06, 0), run_time=0.53)
        self.play(FadeIn(VGroup(*top[1:], *bottom[1:])), run_time=0.47)
        self.add(top, bottom)
        self.at("could you tell")
        self.play(FadeIn(predict_question()), run_time=0.55)
        self.play(top.animate.shift(RIGHT * 0.78), bottom.animate.shift(RIGHT * 0.78), run_time=2.16, rate_func=linear)
        self.finish()


class S06PredictPause(NarratedScene):
    def construct(self):
        self.add(*predict_world(), predict_question())
        self.wait(self.narration_s)


class S07Choice(SpokenScene):
    def construct(self):
        table, card, top, bottom = predict_world()
        question = predict_question()
        self.add(table, card, top, bottom, question)
        self.at("no", lead=0)
        self.play(FadeOut(VGroup(top, bottom, question)), run_time=0.65)
        board = paper(5.45, 4.16, PEER_CENTER)
        self.play(FadeIn(board, shift=UP * 0.38), run_time=0.76)
        route_top = T("Fit in", 30, INK, weight=BOLD).move_to((2.36, 1.70, 0))
        route_bottom = T("Trust the group", 30, INK, weight=BOLD).move_to((2.67, -0.74, 0))
        shared = boxed_label("C", GOLD_INK, size=33, min_size=28, box=(0.84, 0.85),
                             fill_opacity=0.16).move_to((5.00, 0.42, 0))
        shared.box.set_fill("#F2DBAA", 1)
        start_top, start_bottom = (2.61, 1.15, 0), (2.61, -0.23, 0)
        meet = (4.44, 0.42, 0)
        paths = VGroup(*(Arrow(start, meet, buff=0, color=GOLD_INK, stroke_width=3.5,
                                max_tip_length_to_length_ratio=0.11)
                         for start in (start_top, start_bottom)))
        self.at("the same answer", lead=0.38)
        self.play(FadeIn(route_top), GrowArrow(paths[0]), run_time=0.58)
        lead_mark = Dot(start_top, radius=0.11, color=GOLD_INK)
        self.add(lead_mark)
        self.play(lead_mark.animate.move_to(meet), run_time=0.82)
        self.play(FadeOut(lead_mark), FadeIn(shared), run_time=0.29)
        self.at("either reason")
        second_mark = Dot(start_bottom, radius=0.11, color=GOLD_INK)
        self.play(FadeIn(route_bottom), GrowArrow(paths[1]), FadeIn(second_mark), run_time=0.76)
        self.play(second_mark.animate.move_to(meet), run_time=1.12)
        self.remove(second_mark)
        self.at("social pressure can")
        rule_objects = VGroup(board, paths, route_top, route_bottom)
        self.play(FadeOut(rule_objects, shift=UP * 0.33), run_time=0.63)
        student, reply = reply_bundle()
        self.play(FadeIn(student), FadeIn(reply), run_time=0.81)
        self.play(FadeOut(shared, shift=DR * 0.72), run_time=0.73)

        self.at("its pull depends", lead=0.12)
        pencil_ready = pencil(reply.field.get_center() + UL * 0.55)
        self.play(FadeIn(pencil_ready, shift=LEFT * 0.47), run_time=1.27)
        self.at("in the line study", lead=0.3)
        group = peers(0)
        self.play(FadeIn(group, shift=LEFT * 0.63), FadeOut(pencil_ready), run_time=1.07)
        self.at("the group set")
        draw_marks(self, group, 1.70)
        self.at("what changes when")
        self.play(FadeOut(VGroup(group, *group.marks), shift=UP * 0.45), run_time=1.10)
        command = staff_slip()
        experimenter = token(PURPLE, (5.67, 0.95, 0))
        self.at("a direct command", lead=0.28)
        self.play(FadeIn(experimenter, shift=RIGHT * 0.54), run_time=0.59)
        self.play(FadeIn(command, shift=LEFT * 0.52), run_time=0.85)
        self.finish()


class S08Obedience(SpokenScene):
    def construct(self):
        card = line_card()
        participant, actor, directions, divider, learner, learner_label, bank, needle = shock_parts(0)
        student, reply = reply_bundle()
        command = staff_slip()
        experimenter = token(PURPLE, (5.67, 0.95, 0))
        self.add(tabletop(), card, student, reply, command, experimenter)
        self.at("changing what you do", lead=0)
        self.play(command.animate.shift(LEFT * 0.45 + DOWN * 1.36), run_time=2.22)
        self.at("an authority commands")
        self.play(student.animate.rotate(-0.56), run_time=1.20)
        self.at("called obedience", lead=0.12)
        heading = T("Obedience", 36, PURPLE, weight=BOLD).move_to((3.6, 2.64, 0))
        self.play(FadeIn(heading), run_time=0.75)
        self.at("milgram's study", lead=0.58)
        self.play(FadeOut(VGroup(card, command, reply, heading)), run_time=0.56)
        sheet, tag = diagram_sheet(), diagram_tag()
        sheet.set_z_index(-1)
        self.play(GrowFromCenter(sheet), experimenter.animate.shift(LEFT * 0.36), run_time=0.87)
        self.play(student.animate.rotate(0.56).move_to(participant),
                  experimenter.animate.move_to(actor).scale(0.80), run_time=1.10)
        self.remove(student, experimenter)
        self.add(participant, actor)
        self.at("experimenter told", lead=-0.55)
        self.play(FadeIn(directions, shift=LEFT * 0.42), Create(divider), run_time=0.73)
        self.play(FadeIn(bank), FadeIn(learner), FadeIn(tag), run_time=0.73)
        self.play(FadeIn(learner_label), FadeIn(needle), run_time=0.36)
        self.at("stronger shocks", lead=0.03)
        self.play(needle.animate.move_to(pointer(1)),
                  bank[0][0].animate.set_fill("#66778E", 1), run_time=0.83)
        self.play(bank[0][0].animate.set_fill("#45546A", 1),
                  bank[1][0].animate.set_fill("#66778E", 1), run_time=0.79)
        self.at("the device looked", lead=0.1)
        left, right, ends, label = disconnect()
        self.play(Create(left), run_time=1.50)
        self.at("received no shocks", lead=0.14)
        self.play(Create(right), FadeIn(ends), run_time=0.90)
        self.play(FadeIn(label), run_time=0.79)
        self.play(bank[1][0].animate.set_fill("#45546A", 1), run_time=0.58)
        self.finish()


class S09ObedienceReplay(NarratedScene):
    def construct(self):
        actor, staff, direction, divider, learner, name, bank, needle = shock_parts()
        left, right, ends, label = disconnect()
        self.add(tabletop(), diagram_sheet(), diagram_tag(), actor, staff, direction,
                 divider, learner, name, bank, needle, left, right, ends, label)
        replay_offset = RIGHT * 0.34 + UP * 0.22
        self.play(needle.animate.move_to(pointer(0)), FadeOut(VGroup(left, right, ends)),
                  direction.animate.shift(replay_offset),
                  run_time=1.14)
        self.play(direction.animate.shift(-replay_offset), run_time=2.03)
        self.play(needle.animate.move_to(pointer(1)), run_time=1.77)
        self.play(bank[1][0].animate.set_fill("#66778E", 1), run_time=0.61)
        self.play(Create(left), run_time=2.53)
        self.play(Create(right), FadeIn(ends), bank[1][0].animate.set_fill("#45546A", 1), run_time=1.62)
        self.finish()


class S10Limits(SpokenScene):
    def construct(self):
        sheet, tag = diagram_sheet(), diagram_tag()
        actor, staff, direction, divider, learner, name, bank, needle = shock_parts()
        left, right, ends, label = disconnect()
        self.add(tabletop(), sheet, tag, actor, staff, direction, divider, learner,
                 name, bank, needle, left, right, ends, label)
        third_switch = bank[2].copy()
        dimmed_switches = bank[2:].copy()
        for frame, toggle in dimmed_switches:
            frame.set_fill("#BDC5CF", 1).set_stroke("#8995A4")
            toggle.set_stroke("#778391")
        self.at("stopped even when", lead=0.26)
        self.play(actor.animate.shift(LEFT * 0.74 + UP * 0.18).rotate(0.85),
                  LaggedStart(*(Transform(switch, dimmed)
                                for switch, dimmed in zip(bank[2:], dimmed_switches)),
                              lag_ratio=0.38), run_time=1.30)
        self.at("the experimenter urged", lead=0.10)
        self.play(direction.box.animate(rate_func=there_and_back).set_fill("#BDA7E0", 1)
                  .set_stroke(PURPLE_INK, width=5),
                  actor.animate.shift(LEFT * 0.34).rotate(0.20), run_time=1.62)
        self.at("later studies used", lead=0.10)
        self.play(FadeOut(VGroup(left, right, ends, label, direction, needle)),
                  run_time=0.75)
        self.at("shorter or altered", lead=0.08)
        self.play(LaggedStart(*(FadeOut(switch, scale=0.55) for switch in reversed(bank[3:])),
                              lag_ratio=0.55),
                  Transform(bank[2], third_switch), run_time=2.24)
        self.at("they partly repeated", lead=0.48)
        needle = pointer(2)
        repeat = boxed_label("Partial repeat", TEXT, size=32, min_size=28, pad=0.26)
        repeat.box.set_fill(INK, 1).set_stroke(INK, 2)
        repeat.move_to((-0.08, -1.17, 0))
        self.play(FadeIn(needle), run_time=0.32)
        self.play(FadeIn(repeat), run_time=0.45)
        self.at("researchers still disagree")
        why = T("Why did some continue?", 32, INK, weight=BOLD).move_to((-1.09, 1.88, 0))
        self.play(FadeIn(why), run_time=0.72)
        self.at("what kept people", lead=-0.10)
        self.play(FadeOut(VGroup(tag, actor, staff, divider, learner, name,
                                *bank[:3], needle, repeat, why)), run_time=0.80)
        role = role_card("Guard", GUARD_ROLE + UP * 0.42, GOLD_INK)
        self.play(FadeIn(role, shift=DOWN * 0.58), run_time=1.10)
        self.finish()


class S11Roles(SpokenScene):
    def construct(self):
        sheet = diagram_sheet()
        guard, prisoner, student, others, barrier = roster()
        guard.shift(UP * 0.42)
        self.add(tabletop(), sheet, guard)
        self.at("sometimes expectations", lead=0)
        self.play(FadeOut(guard), run_time=0.28)
        self.play(sheet.animate.stretch(0.15, 0), run_time=0.46)
        self.play(sheet.animate.stretch(1 / 0.15, 0), run_time=0.84)
        self.play(FadeIn(student, shift=UP * 0.52), run_time=1.00)
        self.at("the behavior expected")
        self.play(FadeIn(guard, shift=DOWN * 0.45), run_time=0.78)
        self.play(guard.animate.move_to(GUARD_ROLE), run_time=1.24)
        self.play(FadeIn(prisoner, shift=DOWN * 0.61), run_time=1.00)
        self.at("social role")
        heading = T("Social role", 36, TEXT, weight=BOLD).move_to((0, 3.25, 0))
        self.play(FadeIn(heading), run_time=0.69)
        self.at("stanford prison experiment", lead=0.23)
        heading_study = T("Stanford Prison Experiment", 36, TEXT, weight=BOLD).move_to(heading)
        self.play(swap(heading, heading_study), run_time=1.08)
        self.at("were assigned to", lead=0.18)
        self.play(FadeIn(others, shift=UP * 0.56), run_time=1.3)
        self.play(Create(barrier), run_time=1.08)
        self.at("guards enforced", lead=0.20)
        self.play(student.animate.move_to(GUARD_AT_GATE), run_time=1.02)
        self.play(Rotate(barrier[1], PI / 2, about_point=barrier[0].get_center()), run_time=1.06)
        self.finish()


class S12Audit(SpokenScene):
    def construct(self):
        sheet = diagram_sheet()
        guard, prisoner, student, others, barrier = roster(closed=True)
        panels = audit_panels()
        heading = T("Stanford Prison Experiment", 36, TEXT, weight=BOLD).move_to((0, 3.25, 0))
        self.add(tabletop(), sheet, guard, prisoner, student, others, barrier, heading)
        self.at("a later review", lead=0)
        self.play(FadeOut(VGroup(prisoner, others, heading)), run_time=0.65)
        self.play(Create(panels.left_frame), FadeIn(panels.left_head, shift=DOWN * 0.36),
                  run_time=1.41)
        self.at("staff coached guards")
        prompt = audit_prompt()
        self.play(FadeIn(prompt, shift=DOWN * 0.40), run_time=1.50)
        paths = evidence_paths()
        self.play(GrowArrow(paths[1]), run_time=1.09)
        self.at("had no uncoached", lead=0.42)
        self.play(FadeIn(panels.right_frame, shift=RIGHT * 0.25), run_time=1.10)
        self.play(FadeIn(panels.right_head), run_time=0.94)
        self.at("couldn't isolate the")
        response = recorded_response()
        self.remove(student, barrier, paths[1])
        self.add(response, student, barrier, paths[1])
        response.set_fill(opacity=0).set_stroke(opacity=0)
        self.play(response.animate.set_fill(opacity=1), GrowArrow(paths[0]), run_time=1.82)
        self.at("never directly repeated")
        repeat = caption("No direct replication", size=32, y=-3.06).move_to((0, -3.06, 0))
        self.play(FadeIn(repeat, shift=UP * 0.20), run_time=1.50)
        self.finish()


class S13AuditReplay(NarratedScene):
    def construct(self):
        guard, _, student, _, barrier = roster(closed=True)
        panels = audit_panels()
        prompt, paths = audit_prompt(), evidence_paths()
        repeat = caption("No direct replication", size=32, y=-3.06).move_to((0, -3.06, 0))
        response = recorded_response()
        self.add(tabletop(), diagram_sheet(), panels, response, guard, student,
                 barrier, prompt, paths, repeat)
        self.play(FadeOut(VGroup(repeat, paths)), run_time=0.72)
        self.play(guard.animate.shift(RIGHT * 0.53 + UP * 0.15),
                  response.animate.set_fill("#D5DDE8", 1), run_time=1.38)
        self.play(guard.animate.move_to(GUARD_ROLE), GrowArrow(paths[0]), run_time=1.47)
        self.play(prompt.animate.shift(LEFT * 0.43 + UP * 0.15), run_time=1.42)
        self.play(prompt.animate.move_to(audit_prompt()), GrowArrow(paths[1]),
                  response.animate.set_fill("#BDC9D8", 1), run_time=1.66)
        self.play(panels.right_frame.animate.set_fill("#9AAEC6", 1), run_time=1.77)
        self.wait(0.85)
        self.play(panels.right_frame.animate.set_fill("#BAC6D6", 1), run_time=1.20)
        self.finish()


class S14Return(SpokenScene):
    def construct(self):
        guard, _, student, _, barrier = roster(closed=True)
        sheet = diagram_sheet()
        old = VGroup(audit_panels(), recorded_response(), guard, student, barrier, audit_prompt(), evidence_paths())
        self.add(tabletop(), sheet, old)
        self.at("back at the line card", lead=0)
        card, group = line_card(), peers()
        student, reply = reply_bundle()
        self.play(FadeOut(old), FadeOut(sheet, scale=0.7),
                  FadeIn(card[0]), run_time=0.68)
        self.play(FadeIn(VGroup(*card[1:])), FadeIn(group, shift=LEFT * 0.56),
                  FadeIn(student), FadeIn(reply), run_time=1.36)
        self.add(card)
        self.at("just one person", lead=0.10)
        ally = group.marks[0]
        self.play(ally.animate.shift(UP * 0.45), run_time=0.75)
        self.at("gives a different")
        self.play(ally.animate.move_to((PEER_X[1], MARK_Y, 0)), run_time=1.39)
        self.at("agreement breaks", lead=0.59)
        dissent = paper(1.22, 1.55, (PEER_X[1], -0.30, 0), fill="#568DA3", edge="#568DA3")
        ally.set_z_index(1)
        self.play(FadeIn(dissent), run_time=0.78)
        self.at("the pressure comes", lead=0.12)
        self.play(student.animate.shift(UP * 0.26).rotate(-0.34), run_time=1.14)
        self.at("the person in the last seat", lead=0.20)
        self.play(reply.animate.shift(LEFT * 0.45), student.animate.move_to(SEAT).rotate(0.34),
                  run_time=1.33)
        pen = pencil(reply.field.get_center() + UL * 0.62)
        self.at("still has a choice", lead=0.10)
        self.play(FadeIn(pen, shift=LEFT * 0.27), run_time=1.15)
        self.finish()


class S15End(EndCard):
    LINE = "Social pressure can shape a choice without taking it away."
