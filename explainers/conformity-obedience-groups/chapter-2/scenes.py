"""A tabletop of task cards, individual choices, and incident records."""

from bp_parts import *
from bp_style import EndCard, TitleCard


# GOLD = person followed; BLUE = other people; PURPLE = authority (unused here).
# WHITE = tasks and records; GREY = the tabletop and neutral structure.
PURPLE = "#A888E0"
PAPER = "#36404D"
RECORD = "#303946"
FOCUS = "#4B5A6C"
INSET = "#222933"
TABLE = "#1C2028"
WHITE_INK = TEXT

QUESTION = "Which tally goes up?"
SHEET_CENTER = (-2.48, -0.18)
RECORD_X = 3.98
CONFLICT_EDGE = (-0.01, -2.17)
GOLD_WATCH = (-4.68, -2.38)
BLUE_WATCH = (-2.72, -2.38)
THIRD_WATCH = (-0.79, -2.38)
GOLD_HELP = (-3.10, -0.31)
BLUE_HELP = (-1.90, -0.31)
THIRD_HELP = (-2.48, -1.16)
ROOM_SEAT = (-4.86, -0.61)
ROOM_PAUSE = (-3.69, -0.61)
HELPING_RATES = (85, 31)


def at_xy(x, y):
    return np.array([x, y, 0.0])


def plate(w, h, center, fill=PAPER, edge=WHITE_INK, stroke=2.1, radius=0.19):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius,
        fill_color=fill, fill_opacity=1,
        stroke_color=edge, stroke_width=stroke,
    ).move_to(at_xy(*center))


def table():
    return plate(13.55, 7.52, (0, 0), fill=TABLE, stroke=0).set_z_index(-5)


def task_sheet():
    return plate(7.42, 5.54, SHEET_CENTER).set_z_index(-2)


def note(text, x, y, size=32, color=WHITE_INK):
    return T(text, size, color).move_to(at_xy(x, y))


def schematic():
    return scope_tag(size=28, color=WHITE_INK).move_to(at_xy(-2.48, 2.01))


def stroke(x0, y0, x1, y1, color=WHITE_INK, width=3):
    return Line(at_xy(x0, y0), at_xy(x1, y1), color=color, stroke_width=width)


def person(color, center, angle=0, radius=0.41, hollow=False):
    body = Circle(
        radius=radius, stroke_color=color, stroke_width=3.0,
        fill_color=color if not hollow else INSET, fill_opacity=0.88,
    )
    facing = Triangle(color=color if hollow else INSET, stroke_width=0,
                      fill_opacity=1).set_height(radius * 0.69)
    facing.shift(UP * radius * 0.29)
    return VGroup(body, facing).rotate(angle, about_point=ORIGIN).move_to(at_xy(*center))


def conflict_frame():
    """The same incident boundary can be used as the camera framing."""
    return plate(6.04, 3.16, (-2.48, -0.12), fill=INSET, edge=WHITE_INK, stroke=2.8)


def conflict(helpers=0, third_at_edge=False):
    frame = conflict_frame()
    pair = VGroup(
        person(WHITE_INK, (-4.69, 0.24), -PI / 2, 0.48, hollow=True),
        person(WHITE_INK, (-0.27, 0.24), PI / 2, 0.48, hollow=True),
    )
    gold = person(GOLD, GOLD_HELP if helpers >= 1 else GOLD_WATCH,
                  -PI / 5 if helpers else -PI / 13)
    blue = person(BLUE, BLUE_HELP if helpers >= 2 else BLUE_WATCH,
                  PI / 5 if helpers >= 2 else PI / 13)
    third = person(BLUE, THIRD_HELP if helpers >= 3 else
                   CONFLICT_EDGE if third_at_edge else THIRD_WATCH, PI / 8)
    return frame, pair, gold, blue, third


def tally(people=0, incidents=0, hook=False):
    """Ledger aligns the labels; separate strokes let each tally grow by one."""
    record = plate(4.62, 2.72, (RECORD_X, -0.10), fill=RECORD)
    rows = Ledger(
        [("People" if hook else "Helpers", "–", WHITE_INK),
         ("Incidents" if hook else "Incidents with help", "–", WHITE_INK)],
        top_left=(1.98, 0.59), row_h=1.36, key_w=3.15, width=4.10, size=28,
    )
    keys = VGroup(*(row[0] for row in rows.rows))
    divider = stroke(2.01, -0.09, 5.94, -0.09, GREY, 1.2)
    slots = VGroup(*(
        plate(1.06, 0.68, (5.59, y), fill=INSET, edge=GREY, stroke=1.5, radius=0.10)
        for y in (0.59, -0.77)
    ))
    marks = VGroup(
        VGroup(*(tally_mark(i, 0.59) for i in range(people))),
        VGroup(*(tally_mark(i, -0.77) for i in range(incidents))),
    )
    return VGroup(record, keys, divider, slots, marks)


def tally_mark(index, y, x=5.34):
    return stroke(x + index * 0.24, y - 0.20, x + index * 0.24, y + 0.20, width=6)


def concept(text, x=RECORD_X, y=-2.16, width=4.62, size=32, height=0.91):
    label = boxed_label(text, WHITE_INK, size, box=(width, height), min_size=28)
    label.box.set_fill(FOCUS, opacity=1)
    return label.move_to(at_xy(x, y))


def prediction_question():
    card = question_card(QUESTION, y=2.12, size=33, max_w=4.6)
    card.move_to(at_xy(RECORD_X, 2.12))
    return card


def prediction_world():
    return (table(), task_sheet(), schematic(), *conflict(2, third_at_edge=True),
            tally(2, 1), prediction_question())


def watching_row():
    return VGroup(*(person(BLUE, (2.62 + i * 1.33, -0.25), PI / 2, 0.38) for i in range(3)))


def watching_record():
    return plate(4.62, 2.72, (RECORD_X, -0.10), fill=RECORD, edge=BLUE)


def matching_task(unfamiliar=False):
    # These are illustrative line lengths, not scores or timings.
    length = 1.54 if unfamiliar else 1.28
    choices = (1.42, length, 1.65) if unfamiliar else (0.77, length, 1.84)
    xs = (-2.84, -1.39, 0.06)
    y = -0.17
    target = stroke(-4.91, y - length / 2, -4.91, y + length / 2, width=8)
    candidates = VGroup(*(stroke(x, y - h / 2, x, y + h / 2, width=8)
                          for x, h in zip(xs, choices)))
    divider = stroke(-3.88, -1.27, -3.88, 1.03, GREY, 1.5)
    return VGroup(target, divider, candidates)


def match_outline():
    return RoundedRectangle(width=0.72, height=2.03, corner_radius=0.16,
                            color=GOLD, stroke_width=3.1).move_to(at_xy(-1.39, -0.17))


def effort_tile(color, center, width=1.0):
    return plate(width, 0.47, center, fill=color, edge=color, stroke=0, radius=0.10)


def effort_record(shared=False, reduced=False):
    if not shared:
        pads = VGroup(
            plate(2.53, 2.15, (-4.39, -0.05), fill=INSET, edge=GREY),
            plate(2.53, 2.15, (-0.63, -0.05), fill=INSET, edge=GREY),
        )
        return (
            pads, note("Personal effort", -2.48, 1.40, 28),
            effort_tile(GOLD, (-4.39, -0.31), 2.0),
            effort_tile(BLUE, (-0.63, -0.31), 2.0),
        )
    pad = plate(5.42, 2.69, (-2.48, -0.34), fill=INSET, edge=WHITE_INK).set_z_index(-1)
    return (
        pad, note("Team total", -2.48, 0.52),
        effort_tile(GOLD, (-3.62, -0.49), 0.68 if reduced else 2.0),
        effort_tile(BLUE, (-1.34, -0.49), 2.0),
    )


def name_strip(blank=False):
    if blank:
        center = (-2.48, 0.36)
        strip = stroke(-3.21, 0.31, -1.75, 0.31, GREY, 2)
    else:
        center = (-2.48, -0.79)
        strip = note("Name", *center, 29)
    card = plate(2.72, 0.86, center, fill=FOCUS, edge=WHITE_INK)
    return VGroup(card, strip)


def anonymity():
    row = VGroup(*(person(BLUE, (x, 0.37), 0, 0.43) for x in (-3.61, -2.48, -1.35)))
    gold = person(GOLD, (-4.56, -1.0), -PI / 5)
    doubt = note("?", -3.88, -1.0, 38, GOLD)
    heading = concept("Deindividuation", y=0.63, size=34)
    mixed = concept("Mixed evidence", y=-0.72, size=29)
    return row, gold, doubt, heading, mixed


def opinion_track():
    return VGroup(
        plate(6.50, 3.18, (-2.48, 0.17), fill=INSET, edge=GREY),
        stroke(-5.57, -0.43, 0.57, -0.43, width=3.5),
        stroke(-3.45, -0.79, -3.45, -0.07, GREY, 2.5),
    )


def opinion_positions(progress):
    start = np.array([-2.96, -2.37, -1.53])
    end = np.array([-1.19, -0.57, 0.09])
    return start + progress * (end - start)


def opinion_marks(progress):
    return VGroup(*(person(color, (x, y), -PI / 2, 0.31)
                    for color, x, y in zip((GOLD, BLUE, BLUE), opinion_positions(progress),
                                           (0.78, 0.21, 0.78))))


def midpoint(progress):
    x = opinion_positions(progress).mean()
    mark = Square(side_length=0.28, color=WHITE_INK, fill_opacity=1, stroke_width=0)
    mark.rotate(PI / 4).move_to(at_xy(x, -0.43))
    label = place_label(T("Average view", 28, WHITE_INK), mark, dirs=(DOWN,), buff=0.31)
    return VGroup(mark, label)


def decision():
    proposal = boxed_label("Shared proposal", WHITE_INK, 34, box=(4.76, 1.29), min_size=28,
                           fill_opacity=0.08).move_to(at_xy(-2.48, 0.53))
    objection = boxed_label("Objection", GOLD, 30, box=(3.60, 1.05), min_size=28,
                            fill_opacity=0.30).move_to(at_xy(-2.48, -1.45))
    watchers = watching_row()
    return proposal, objection, watchers


def room(progress=0, turned=False):
    enclosure = plate(5.77, 3.63, (-2.48, -0.27), fill=INSET, edge=WHITE_INK)
    door = VGroup(
        stroke(-0.76, -1.23, -0.76, 0.04, width=4),
        stroke(-0.76, 0.04, 0.15, 0.04, width=4),
        stroke(0.15, 0.04, 0.15, -1.23, width=4),
    )
    route = DashedLine(at_xy(-4.48, -0.61), at_xy(-0.97, -0.61),
                       dash_length=0.18, dashed_ratio=0.54, color=GREY, stroke_width=2.3)
    gold = person(GOLD, ROOM_PAUSE if progress else ROOM_SEAT, -PI / 6 if turned else -PI / 2)
    return enclosure, route, door, gold


def believed_marks():
    return VGroup(*(
        DashedVMobject(Circle(radius=0.25, color=BLUE, stroke_width=3.2), num_dashes=9)
        .move_to(at_xy(2.63 + i * 0.90, -0.52))
        for i in range(4)
    ))


def audio_strip(state="recorded"):
    fill = {"recorded": RECORD, "alone": INSET, "others": FOCUS}[state]
    panel = plate(4.62, 2.72, (RECORD_X, -0.10), fill=fill, edge=BLUE)
    titles = {"recorded": "Recorded voices", "alone": "Only listener", "others": "Four other listeners"}
    label = note(titles[state], RECORD_X, 0.68, 32, BLUE)
    wave = VGroup(*(stroke(2.51 + i * 0.36, -0.41 - h, 2.51 + i * 0.36, -0.41 + h, BLUE, 7)
                    for i, h in enumerate((0.12, 0.23, 0.37, 0.19, 0.44, 0.30, 0.15, 0.25, 0.10))))
    marks = believed_marks()
    belief = note("Believed present", RECORD_X, 2.09, 29)
    if state == "others":
        return panel, label, marks, belief
    if state == "alone":
        return panel, label, VGroup(), belief
    return panel, label, wave, VGroup()


def sound_path():
    path = VMobject()
    path.set_points_smoothly([at_xy(2.36, -0.46), at_xy(1.37, 1.10), at_xy(-1.84, 1.04),
                              at_xy(-3.30, 0.61), at_xy(ROOM_SEAT[0] + 1.06, -0.25)])
    return path


def results_card():
    panel = plate(4.82, 5.39, (3.88, -0.11), fill=RECORD)
    heading = note("Helped before it ended", 3.88, 1.96, 29)
    belief = note("Believed present", 3.88, 1.32, 28)
    plot = Plot(box=(2.08, 5.64, -1.81, 0.92), xr=(0, 100), yr=(0, 1),
                xticks=[(0, "0%"), (100, "100%")], color=WHITE_INK, size=28, stroke=1.5)
    keys = VGroup(note("Only listener", 2.35, 0.78, 28),
                  note("Four other listeners", 2.35, -0.61, 28))
    for key, y in zip(keys, (0.78, -0.61)):
        key.move_to(at_xy(2.33, y), aligned_edge=LEFT)
    bars = VGroup()
    values = VGroup()
    for rate, y in zip(HELPING_RATES, (0.35, -1.05)):
        start = at_xy(plot.pt(0, 0)[0], y)
        end = at_xy(plot.pt(rate, 0)[0], y)
        bars.add(Line(start, end, color=GOLD, stroke_width=26))
        values.add(note(f"{rate}%", 5.77, y, 28, GOLD))
    return panel, heading, belief, plot, keys, bars, values


def recording_record(marked=False, question=False):
    card = plate(4.62, 2.72, (RECORD_X, -0.10), fill=RECORD)
    title = note("Did anyone step in?" if question else "Incidents with help", RECORD_X, 0.55, 31)
    slot = plate(1.20, 0.72, (RECORD_X, -0.57), fill=INSET, edge=GREY, stroke=1.8)
    mark = VGroup(tally_mark(0, -0.57, RECORD_X)) if marked else VGroup()
    return card, title, slot, mark


def recorded_count():
    return note("219 recorded conflicts", RECORD_X, 2.08, 30)


class S00Hook(SpokenScene):
    def construct(self):
        sheet, tag = task_sheet(), schematic()
        frame, pair, gold, blue, third = conflict()
        self.add(table(), sheet, frame, pair, gold, blue, third, tag)
        self.at("shaped choices")
        self.play(Rotate(gold, -PI / 5), Rotate(blue, PI / 7), run_time=1.40)
        self.at("can more helpers")
        self.play(gold.animate.move_to(at_xy(*GOLD_HELP)), run_time=0.75)
        record = tally(hook=True)
        self.play(FadeIn(VGroup(record[0], record[2], record[3]), shift=LEFT * 0.36),
                  run_time=0.68)
        self.at("two bystanders stepping")
        self.play(blue.animate.move_to(at_xy(*BLUE_HELP)), run_time=0.92)
        self.at("same public conflict")
        self.play(frame.animate.set_fill(FOCUS), run_time=0.49)
        self.at("count the people")
        self.play(FadeIn(record[1]), frame.animate.set_fill(INSET), run_time=0.62)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Effort, Decisions and Helping in a Crowd"
    LESSON = "Social Influence: Conformity, Obedience and Groups"

    def construct(self):
        self.add(table(), tally(hook=True))
        face = plate(7.42, 5.54, SHEET_CENTER, fill=PAPER, edge=GOLD, stroke=2.7)
        title_lines = self.TITLE.replace(" and Helping", "\nand Helping")
        title = VGroup(*(T(line, 46, WHITE_INK, font=TITLE_FONT) for line in title_lines.splitlines()))
        title.arrange(DOWN, buff=0.15)
        title.move_to(at_xy(-2.48, -0.55))
        lesson_lines = self.LESSON.replace(": ", ":\n")
        lesson = T(lesson_lines, 28, WHITE_INK, line_spacing=0.82).move_to(at_xy(-2.48, 1.55))
        self.play(GrowFromCenter(face), run_time=0.49)
        self.play(FadeIn(VGroup(title, lesson), shift=DOWN * 0.19), run_time=0.49)
        self.wait(2.0 - self.elapsed())


class S02Performance(SpokenScene):
    def construct(self):
        frame, pair, gold, blue, third = conflict(2)
        reading = matching_task()
        audience = watching_row()
        audience_card = watching_record()
        easy = note("Well-practiced task", -2.48, 1.41, 31)
        audience_label = note("Watching", RECORD_X, 0.72, 31, BLUE)
        self.add(table(), task_sheet(), schematic(), frame, pair, gold, blue, third)
        self.at("start with what", lead=0)
        self.play(FadeOut(VGroup(frame, pair, blue, third)),
                  gold.animate.move_to(at_xy(-3.53, -1.98)), run_time=0.85)
        self.play(Create(reading), FadeIn(audience_card), run_time=1.75)
        self.play(FadeIn(easy), run_time=0.65)
        self.at("an audience")
        self.play(FadeIn(audience, shift=LEFT * 0.48), run_time=1.1)
        self.play(FadeIn(audience_label), run_time=0.55)
        self.at("easy or well")
        self.play(gold.animate.move_to(at_xy(-1.39, -1.88)), run_time=0.88)
        match = match_outline()
        self.play(Create(match), run_time=0.76)
        self.at("on hard")
        unfamiliar = note("Unfamiliar task", -2.48, 1.41, 31)
        self.play(FadeOut(match), Transform(reading, matching_task(True)),
                  gold.animate.move_to(at_xy(-2.82, -1.88)),
                  swap(easy, unfamiliar, 1.05), run_time=1.25)
        self.at("performance often")
        self.play(gold.animate.move_to(at_xy(-1.86, -1.88)).rotate(-PI / 4), run_time=0.95)
        self.play(gold.animate.move_to(at_xy(-1.39, -1.88)).rotate(PI / 4), run_time=1.08)
        self.at("social facilitation")
        term = concept("Social facilitation")
        self.play(FadeIn(term, shift=UP * 0.30), run_time=0.55)
        self.finish()


class S03Effort(SpokenScene):
    def construct(self):
        reading = matching_task(True)
        unfamiliar = note("Unfamiliar task", -2.48, 1.41, 31)
        audience_card, audience = watching_record(), watching_row()
        watching = note("Watching", RECORD_X, 0.72, 31, BLUE)
        term = concept("Social facilitation")
        gold = person(GOLD, (-1.39, -1.88), -PI / 5)
        self.add(table(), task_sheet(), schematic(), reading, unfamiliar, gold,
                 audience_card, audience, watching, term)
        pads, personal, own, peers = effort_record()
        shared, total, team_gold, team_blue = effort_record(shared=True)
        self.at("watching someone work", lead=0)
        self.play(FadeOut(term), run_time=0.60)
        self.at("sharing the work", lead=1.25)
        self.play(FadeOut(VGroup(reading, unfamiliar, watching)),
                  FadeIn(pads), gold.animate.move_to(at_xy(-4.38, -2.24)), run_time=0.82)
        self.play(FadeIn(personal), FadeIn(own, shift=UP * 0.50),
                  FadeIn(peers, shift=LEFT * 0.84), run_time=0.66)
        self.at("when only", lead=0.35)
        self.play(FadeOut(VGroup(pads, personal)), FadeIn(shared),
                  Transform(own, team_gold), Transform(peers, team_blue), run_time=1.42)
        self.play(FadeIn(total), run_time=0.5)
        self.at("each member")
        self.play(own.animate.stretch(0.68 / 2.0, 0), run_time=0.45)
        loafing = concept("Social loafing")
        self.at("social loafing")
        self.play(FadeIn(loafing, shift=UP * 0.27), run_time=0.55)
        self.at("feeling anonymous")
        group, target_gold, doubt, heading, mixed = anonymity()
        strip = name_strip()
        self.play(FadeOut(VGroup(shared, total, own, peers, loafing, audience_card)), run_time=0.58)
        self.play(FadeIn(strip), run_time=0.47)
        self.play(Transform(audience, group), Transform(gold, target_gold), run_time=0.72)
        audience.set_z_index(2)
        self.at("weaken self")
        self.play(FadeOut(strip[1]), run_time=0.38)
        self.play(strip[0].animate.scale(0.70).move_to(audience.get_center()), run_time=0.76)
        self.play(FadeOut(strip[0]), FadeIn(doubt), run_time=0.55)
        self.at("stained eviduation")
        self.play(FadeIn(heading, shift=LEFT * 0.28), run_time=0.55)
        self.at("explanation is mixed")
        self.play(FadeIn(mixed, shift=LEFT * 0.28), run_time=0.55)
        self.finish()


class S04EffortReplay(NarratedScene):
    def construct(self):
        row, gold, doubt, heading, mixed = anonymity()
        self.add(table(), task_sheet(), schematic(), row, gold, doubt, heading, mixed)
        pads, personal, own, peers = effort_record()
        shared, total, team_gold, team_blue = effort_record(shared=True)
        self.play(FadeOut(VGroup(row, gold, doubt, heading, mixed)), run_time=0.55)
        self.play(FadeIn(VGroup(pads, personal, own, peers), shift=UP * 0.22), run_time=1.15)
        self.wait(0.48)
        self.play(FadeOut(personal), pads.animate.stretch(0.05, 1), run_time=0.76)
        self.remove(pads)
        self.add(shared)
        self.bring_to_front(own, peers)
        self.play(Transform(own, team_gold), Transform(peers, team_blue), run_time=1.35)
        self.play(FadeIn(total), run_time=0.51)
        self.wait(0.49)
        self.play(FadeOut(VGroup(total, own, peers)), run_time=0.34)
        self.play(shared.animate.stretch(0.035, 1), run_time=0.64)
        self.remove(shared)
        blank = name_strip(blank=True)
        self.play(FadeIn(blank, shift=DOWN * 0.44), run_time=1.17)
        self.play(FadeIn(note("?", -2.48, -0.87, 38, GOLD)), run_time=0.65)
        self.finish()


class S05Decisions(SpokenScene):
    def construct(self):
        blank = name_strip(blank=True)
        doubt = note("?", -2.48, -0.87, 38, GOLD)
        self.add(table(), task_sheet(), schematic(), blank, doubt)
        track, marks, mean = opinion_track(), opinion_marks(0), midpoint(0)
        self.at("groups can also", lead=0)
        self.play(FadeOut(VGroup(blank, doubt)), run_time=0.56)
        self.play(GrowFromCenter(track), run_time=0.86)
        self.play(FadeIn(marks, shift=UP * 0.3), run_time=0.90)
        self.at("people talk")
        self.play(FadeIn(mean), run_time=0.8)
        self.at("average view")
        self.play(Transform(marks, opinion_marks(1)), Transform(mean, midpoint(1)),
                  run_time=1.54)
        label = concept("Group polarization", y=0.48, size=34)
        self.at("group polarization")
        self.play(FadeIn(label, shift=LEFT * 0.28), run_time=0.58)
        self.at("push for agreement", lead=0.65)
        proposal, objection, audience = decision()
        self.play(FadeOut(VGroup(track[1], track[2], marks, mean, label)), run_time=0.46)
        self.play(Transform(track[0], proposal.box), run_time=0.64)
        self.play(FadeIn(VGroup(proposal.label, objection)), FadeIn(audience), run_time=0.65)
        self.at("raising problems", lead=0.76)
        self.play(*(Rotate(pawn, PI / 8) for pawn in audience), FadeOut(objection.label), run_time=0.72)
        self.play(objection.box.animate.stretch(0.05, 0), run_time=0.64)
        self.at("called groupthink")
        self.play(FadeIn(concept("Groupthink", y=1.12, size=34), shift=LEFT * 0.28), run_time=0.65)
        self.finish()


class S06DecisionsReplay(NarratedScene):
    def construct(self):
        proposal, objection, audience = decision()
        groupthink = concept("Groupthink", y=1.12, size=34)
        for pawn in audience:
            pawn.rotate(PI / 8)
        objection.remove(objection.label)
        objection.box.stretch(0.05, 0)
        self.add(table(), task_sheet(), schematic(), proposal, objection, audience, groupthink)
        opened = decision()[1]
        self.play(Transform(objection.box, opened.box), run_time=0.76)
        self.play(FadeIn(opened.label), run_time=0.49)
        self.wait(0.35)
        self.play(FadeOut(opened.label), run_time=0.48)
        self.play(objection.box.animate.stretch(0.05, 0), run_time=1.02)
        self.play(FadeOut(VGroup(proposal.label, objection, audience, groupthink)), run_time=0.48)
        frame, pair, gold, blue, third = conflict()
        record = tally(hook=True)
        self.play(FadeIn(record, shift=RIGHT * 0.42), Transform(proposal.box, frame), run_time=1.39)
        self.play(FadeIn(pair), FadeIn(VGroup(gold, blue, third), shift=UP * 0.34), run_time=1.62)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        frame, pair, gold, blue, third = conflict()
        blank = tally(hook=True)
        shown = tally(2, 1)
        self.add(table(), task_sheet(), schematic(), frame, pair, gold, blue, third, blank)
        self.at("individual choices")
        self.play(gold.animate.move_to(at_xy(*GOLD_HELP)), run_time=2.0)
        self.at("separate measure")
        self.play(swap(blank[1], shown[1], 0.9), run_time=0.9)
        self.at("back at the conflict")
        self.play(blue.animate.move_to(at_xy(*BLUE_HELP)), run_time=1.41)
        self.play(LaggedStart(*(Create(mark) for mark in shown[4][0]), lag_ratio=0.45),
                  Create(shown[4][1][0]), run_time=1.54)
        self.at("third person")
        self.play(third.animate.move_to(at_xy(0.52, -2.44)), run_time=0.75)
        self.at("which tally rises")
        self.play(FadeIn(prediction_question()), run_time=0.88)
        self.at("helpers incidents", lead=0.15)
        self.play(blank[0].animate.set_fill(FOCUS), run_time=0.48)
        self.at("or both")
        self.play(third.animate.move_to(at_xy(*CONFLICT_EDGE)), blank[0].animate.set_fill(RECORD),
                  run_time=0.67)
        self.finish()


class S08PredictPause(Scene):
    def construct(self):
        self.add(*prediction_world())
        self.wait(4.5)


class S09Reveal(SpokenScene):
    def construct(self):
        world = prediction_world()
        tabletop, sheet, tag, frame, pair, gold, blue, third, record, question = world
        self.add(*world)
        self.at("only the helper", lead=0)
        self.play(third.animate.move_to(at_xy(*THIRD_HELP)), FadeOut(question),
                  record[3][0].animate.set_fill(FOCUS), run_time=0.63)
        extra_mark = tally_mark(2, 0.59)
        self.play(Create(extra_mark), run_time=0.76)
        self.at("same incident", lead=0.8)
        self.play(frame.animate.set_fill(FOCUS), run_time=0.58)
        self.at("a person's chance")
        self.play(FadeOut(VGroup(pair, blue, third, record, extra_mark)),
                  gold.animate.move_to(at_xy(-4.40, -1.04)), run_time=0.8)
        enclosure, route, door, listener = room()
        self.play(Transform(frame, enclosure), run_time=1.0)
        self.at("john darley")
        self.play(Create(door), Create(route), run_time=1.37)
        self.play(Transform(gold, listener), run_time=0.72)
        panel, title, wave, _ = audio_strip()
        self.at("separately over", lead=0.63)
        self.play(FadeIn(panel, shift=LEFT * 0.54), FadeIn(wave), run_time=0.68)
        self.play(FadeIn(title), run_time=0.65)
        self.finish()


class S10Listeners(SpokenScene):
    def construct(self):
        enclosure, route, door, gold = room()
        panel, title, wave, _ = audio_strip()
        self.add(table(), task_sheet(), schematic(), enclosure, route, door, gold, panel, title, wave)
        self.at("recorded voices", lead=0.08)
        self.play(wave.animate.stretch(1.54, 1), panel.animate.set_fill(FOCUS), run_time=0.67)
        self.at("group discussion")
        self.play(wave.animate.stretch(1 / 1.54, 1), panel.animate.set_fill(RECORD), run_time=0.59)
        simulated = concept("Simulated emergency", -2.48, -2.53, width=5.06, size=30, height=0.66)
        self.at("one speaker seemed")
        self.play(FadeIn(simulated), run_time=0.54)
        self.at("called for help", lead=0.68)
        path = sound_path()
        sound = Dot(path.get_start(), radius=0.21, color=BLUE, stroke_width=2, stroke_color=WHITE_INK)
        self.add(sound)
        self.play(MoveAlongPath(sound, path), run_time=1.42, rate_func=linear)
        self.remove(sound)
        self.at("only listener", lead=0.58)
        _, alone, _, belief = audio_strip("alone")
        self.play(FadeOut(wave), swap(title, alone, 0.84), FadeIn(belief),
                  panel.animate.set_fill(INSET), run_time=0.84)
        self.at("four more listeners", lead=0.43)
        _, others, marks, _ = audio_strip("others")
        self.play(swap(alone, others, 0.8), panel.animate.set_fill(FOCUS), run_time=0.8)
        self.play(LaggedStart(*(Create(mark) for mark in marks), lag_ratio=0.34), run_time=0.9)
        self.finish()


class S11IndividualHelping(SpokenScene):
    def construct(self):
        enclosure, route, door, gold = room()
        panel, heading, belief, plot, keys, bars, values = results_card()
        self.add(table(), task_sheet(), schematic(), enclosure, route, door, gold, panel, heading, belief, plot, keys[0])
        self.at("85 percent", lead=0)
        self.play(Create(bars[0]), FadeIn(values[0]), run_time=0.77)
        self.at("only listener", lead=0.4)
        # The single GOLD listener is already shown in the room.
        self.play(enclosure.animate.set_fill(FOCUS), run_time=0.59)
        self.at("four others believed")
        self.play(FadeIn(keys[1]), enclosure.animate.set_fill(INSET), run_time=0.66)
        self.at("31 percent")
        self.play(Create(bars[1]), FadeIn(values[1]), run_time=0.76)
        effect = concept("Bystander effect", -2.48, -2.53, width=4.76, height=0.66)
        self.at("bystander effect")
        self.play(FadeIn(effect), run_time=0.53)
        self.at("proposed that", lead=0.8)
        self.play(FadeOut(VGroup(heading, belief, plot, keys, bars, values, effect)), run_time=0.56)
        blue_panel, blue_title, marks, blue_belief = audio_strip("others")
        self.play(Transform(panel, blue_panel), run_time=0.72)
        self.play(FadeIn(VGroup(blue_title, marks, blue_belief)), run_time=0.55)
        self.at("each person feels")
        self.play(gold.animate.move_to(at_xy(*ROOM_PAUSE)), run_time=0.72)
        self.at("others could act")
        self.play(Rotate(gold, PI / 3), run_time=1.13)
        self.at("diffusion of responsibility", lead=0.45)
        self.play(FadeIn(concept("Diffusion of responsibility", -2.48, -2.53, width=5.76, height=0.66)),
                  run_time=0.56)
        self.finish()


class S12MeasureReplay(NarratedScene):
    def construct(self):
        enclosure, route, door, gold = room(progress=1, turned=True)
        panel, title, marks, belief = audio_strip("others")
        diffusion = concept("Diffusion of responsibility", -2.48, -2.53, width=5.76, height=0.66)
        sheet, tag = task_sheet(), schematic()
        self.add(table(), sheet, tag, enclosure, route, door, gold, panel, title, marks, belief, diffusion)
        card, heading, measured_belief, plot, keys, bars, values = results_card()
        self.play(FadeOut(VGroup(title, marks, belief, diffusion)), run_time=0.52)
        self.play(Transform(panel, card), FadeIn(VGroup(heading, measured_belief, plot, keys)),
                  run_time=0.90)
        for bar, value in zip(bars, values):
            self.play(Create(bar), FadeIn(value), run_time=1.05)
            self.wait(0.33)
        self.wait(0.25)
        self.play(FadeOut(VGroup(heading, measured_belief, plot, keys, bars, values)), run_time=0.49)
        self.play(panel.animate.stretch(0.05, 0), run_time=0.60)
        frame, pair, next_gold, blue, third = conflict()
        self.play(FadeOut(VGroup(panel, route, door)), Transform(enclosure, frame),
                  Transform(gold, next_gold), run_time=1.16)
        self.play(FadeIn(VGroup(pair, blue, third)), run_time=0.85)
        self.finish()


class S13CrowdHelping(SpokenScene):
    def construct(self):
        frame, pair, gold, blue, third = conflict()
        enclosure, route, door, listener = room()
        tag = schematic()
        self.add(table(), task_sheet(), tag, enclosure, route, door, listener)
        self.at("one person's response", lead=0.62)
        self.play(enclosure.animate.set_fill(FOCUS), run_time=0.49)
        self.at("watched recordings", lead=0.35)
        self.play(FadeOut(VGroup(route, door)), Transform(enclosure, frame),
                  Transform(listener, gold), run_time=0.62)
        self.play(FadeIn(VGroup(pair, blue, third)), run_time=0.46)
        gold = listener
        card, label, slot, _ = recording_record()
        self.at("219 real")
        count = recorded_count()
        self.play(FadeIn(card, shift=LEFT * 0.40), FadeIn(count), run_time=0.61)
        self.at("public conflicts")
        self.play(gold.animate.move_to(at_xy(*GOLD_HELP)), run_time=0.63)
        self.play(Rotate(gold, -PI / 5), run_time=0.59)
        self.at("for each conflict")
        self.play(FadeIn(slot), FadeIn(label), card.animate.set_fill(FOCUS), run_time=0.66)
        self.at("recorded one thing")
        self.play(Create(tally_mark(0, -0.57, RECORD_X)), run_time=0.82)
        self.at("whether anyone")
        next_label = recording_record(question=True)[1]
        self.play(swap(label, next_label, 0.88), card.animate.set_fill(RECORD), run_time=0.88)
        self.finish()


class S14CameraReplay(NarratedScene):
    def construct(self):
        sheet, tag = task_sheet(), schematic()
        card, label, slot, mark = recording_record(True, True)
        frame, pair, gold, blue, third = conflict(1)
        count = recorded_count()
        self.add(table(), sheet, tag, frame, pair, gold, blue, third, card, label, slot, mark, count)
        stack = VGroup(*(plate(4.62 + 2.05 * offset, 2.72 + 2.07 * offset,
                                (RECORD_X + offset, -0.10 - offset),
                                fill=FOCUS, edge=WHITE_INK, stroke=1.2)
                         for offset in (0.23, 0.15, 0.08)))
        stack.set_z_index(-1)
        original = VGroup(sheet, tag, frame, pair, gold, blue, third)
        setback = LEFT * 0.10 + DOWN * 0.17
        self.play(LaggedStart(*(FadeIn(page, shift=UL * 0.35) for page in stack), lag_ratio=0.4),
                  original.animate.shift(setback), run_time=1.89)
        self.play(FadeOut(VGroup(label, slot, mark)), run_time=0.47)
        self.play(card.animate.set_stroke(width=0).stretch(0.035, 0), run_time=0.63)
        back, back_label, back_slot, _ = recording_record(question=True)
        self.play(Transform(card, back), run_time=0.91)
        self.play(FadeIn(VGroup(back_label, back_slot)), run_time=0.78)
        self.play(original.animate.shift(-setback), run_time=0.65)
        self.play(FadeOut(VGroup(stack, card, back_label, back_slot, count)),
                  blue.animate.move_to(at_xy(*BLUE_HELP)), run_time=1.25)
        self.finish()


class S15Return(SpokenScene):
    def construct(self):
        frame, pair, gold, blue, third = conflict(2)
        self.add(table(), task_sheet(), schematic(), frame, pair, gold, blue, third)
        record = tally(3, 1)
        self.at("several helpers", lead=0.75)
        # Leave room around GOLD for the later single-person frame.
        self.play(third.animate.move_to(at_xy(-1.13, -0.99)),
                  FadeIn(record[:4], shift=RIGHT * 0.28), run_time=0.72)
        self.play(LaggedStart(*(Create(mark) for mark in record[4][0]), lag_ratio=0.35),
                  run_time=0.38)
        self.at("still make")
        self.play(Create(record[4][1][0]), run_time=0.35)
        camera = conflict_frame().set_fill(opacity=0).set_stroke(width=4.8)
        self.add(camera)
        close = plate(1.34, 1.27, GOLD_HELP, edge=WHITE_INK, stroke=4.8).set_fill(opacity=0)
        individual = note("One person's action", RECORD_X, 2.08, 32)
        self.at("follow just one bystander")
        self.play(Transform(camera, close), FadeOut(record), run_time=1.51)
        self.play(FadeIn(individual), run_time=0.68)
        self.at("record that person's")
        self.play(Rotate(gold, -PI / 6), run_time=1.25)
        self.at("before you say")
        self.play(FadeOut(individual), Transform(camera, conflict_frame().set_fill(opacity=0)
                                                  .set_stroke(width=4.8)), run_time=1.38)
        card, _, slot, _ = recording_record()
        final_title = note("Someone helped", RECORD_X, 0.55, 33)
        tick = VMobject(stroke_color=WHITE_INK, stroke_width=5)
        tick.set_points_as_corners([at_xy(3.78, -0.55), at_xy(3.94, -0.72), at_xy(4.24, -0.40)])
        self.at("check whose actions")
        self.play(FadeIn(VGroup(card, slot), shift=LEFT * 0.30), run_time=0.57)
        self.play(FadeIn(final_title), Create(tick), run_time=0.74)
        self.finish()


class S16End(EndCard):
    LINE = "Measure each person's actions separately from the group's outcome."
