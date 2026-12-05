"""Tabletop theatre for Why Memories Slip Away.

Colour map: GOLD is amber for stored details and newer credentials, BLUE is
cyan for current cues, violet is for rival traces and older credentials, and
IVORY is the report surface.
"""
from bp_parts import *
from bp_style import EndCard

AMBER = GOLD
CYAN = BLUE
VIOLET = "#A888E0"
IVORY = "#F2E7D4"
INK = "#19212D"
STAGE = "#202C3D"
RAIL = "#475C70"
QUESTION = "Could you pick her name?"
TITLE = "Why Memories Slip Away"
LESSON = "Retrieval, Forgetting, Reconstruction and Memory Dysfunction"

INITIAL = 1000
RELEARN = 600
SAVED = INITIAL - RELEARN
SAVINGS = 100 * SAVED / INITIAL
STUDY = (27.6, 31.7)  # Murre & Dros (2015), lesson table, 9 h and 24 h

FACE_X = -4.35
REPORT_X = 3.55
COMPETING_NAMES_X = -0.35
SLOT_Y = -0.88
TITLE_Y = 2.57


def pt(x, y):
    return np.array([x, y, 0.0])


def plate(w, h, color, x=0, y=0, radius=0.16):
    return RoundedRectangle(width=w, height=h, corner_radius=radius,
                            stroke_width=0, fill_color=color, fill_opacity=1).move_to(pt(x, y))


def rule(w, x, y, color, height=0.07):
    return plate(w, height, color, x, y, radius=height / 2)


def stage():
    """The stationary theatre and the rail shared by every demonstration."""
    return VGroup(
        plate(12.75, 5.73, STAGE, y=0.19).set_z_index(-8),
        plate(12.75, 0.27, RAIL, y=-2.45, radius=0.08).set_z_index(-4),
        rule(12.04, 0, -2.45, "#24374D", 0.08).set_z_index(-3),
    )


def seat(color):
    return VGroup(plate(0.65, 0.39, color, y=0.10, radius=0.08),
                  plate(0.78, 0.14, color, y=-0.15, radius=0.05),
                  plate(0.09, 0.15, color, x=-0.26, y=-0.25, radius=0.02),
                  plate(0.09, 0.15, color, x=0.26, y=-0.25, radius=0.02))


def scenery(kind):
    """A removable scenic flat whose edges stay inside the tabletop."""
    flat = plate(10.95, 1.77, "#253951", y=1.17)
    props = VGroup()
    if kind == "lecture":
        for y, size, tone in ((1.66, 0.78, "#435B73"), (0.85, 1.12, "#4D6783")):
            for x in (-4.35, -2.18, 0, 2.18, 4.35):
                props.add(seat(tone).scale(size).move_to(pt(x, y)))
    else:
        for y in (0.56, 1.36):
            props.add(rule(10.26, 0, y, "#536A81"))
            for x in (-4.50, -2.96, -1.42, 0.12, 1.66, 3.2, 4.74):
                props.add(plate(0.44, 0.43, "#415A73", x-0.22, y+0.28, 0.06),
                          plate(0.21, 0.32, "#66748B", x+0.20, y+0.22, 0.04))
    return VGroup(flat, props).set_z_index(-6)


def scenic_change(scene, old, kind, seconds):
    new = scenery(kind)
    scene.play(FadeOut(old, shift=LEFT * 0.58), FadeIn(new, shift=LEFT * 0.58),
               run_time=seconds)
    return new


def portrait():
    card = plate(2.95, 2.95, AMBER, y=-0.47)
    matte = plate(2.63, 2.61, "#5D3B34", y=-0.47)
    shoulders = Ellipse(width=1.91, height=0.83, stroke_width=0,
                        fill_color="#72588A", fill_opacity=1).move_to(pt(0, -1.09))
    hair = Ellipse(width=1.29, height=1.59, stroke_width=0,
                   fill_color="#30243A", fill_opacity=1).move_to(pt(0, -0.24))
    face = Ellipse(width=0.94, height=1.15, stroke_width=0,
                   fill_color="#EAB890", fill_opacity=1).move_to(pt(0.04, -0.28))
    fringe = Polygon(pt(-0.47, -0.02), pt(-0.30, 0.42), pt(0.45, 0.32),
                     pt(0.55, 0.02), pt(0.06, 0.15), pt(-0.16, -0.03),
                     stroke_width=0, fill_color="#30243A", fill_opacity=1)
    eyes = VGroup(Dot(pt(-0.14, -0.27), radius=0.044, color=INK),
                  Dot(pt(0.20, -0.27), radius=0.044, color=INK))
    smile = ArcBetweenPoints(pt(-0.08, -0.50), pt(0.16, -0.50),
                             angle=0.85, color="#663D46", stroke_width=3)
    return VGroup(card, matte, shoulders, hair, face, fringe, eyes, smile).shift(RIGHT * FACE_X)


def report():
    """Ivory frame and its unlettered slot; all report inserts share its centre."""
    return VGroup(plate(4.39, 2.64, IVORY, REPORT_X, -0.58),
                  plate(3.90, 1.43, "#C3B9AD", REPORT_X, SLOT_Y),
                  rule(2.12, REPORT_X, SLOT_Y, "#88847E"))


def mark(color):
    return Polygon(pt(0, 0.20), pt(0.165, 0), pt(0, -0.20), pt(-0.165, 0),
                   stroke_width=0, fill_color=color, fill_opacity=1)


def name_tab(x, y=SLOT_Y):
    """One unnamed detail, identifiable by its diamond and three name marks."""
    detail = VGroup(mark(INK), *[rule(w, 0, 0, INK) for w in (0.32, 0.60, 0.37)])
    detail.arrange(RIGHT, buff=0.15).move_to(pt(x, y))
    return VGroup(plate(2.54, 0.77, AMBER, x, y), detail)


def classmate(kind, answered=False):
    detail = name_tab(REPORT_X if answered else -0.70)
    return stage(), scenery(kind), portrait(), report(), detail


def schematic():
    return scope_tag(size=28, color=TEXT)


def breath(color):
    arcs = VGroup()
    for y in (-0.16, 0, 0.16):
        arc = CubicBezier(pt(-0.40, y), pt(-0.16, y+0.18),
                          pt(0.16, y-0.18), pt(0.40, y))
        arcs.add(arc.set_stroke(color, width=3.5))
    return arcs


def tile(icon, color, x, y):
    return VGroup(plate(1.32, 0.86, color, x, y), icon.move_to(pt(x, y)))


def cue_pair(kind, aligned=True):
    icon = seat if kind == "lecture" else breath
    return (tile(icon(INK), CYAN, -1.22 if aligned else -2.82, 0.59),
            tile(icon(INK), AMBER, 0.38, 0.59))


def cloud():
    return VGroup(*[Circle(radius=r, stroke_width=0, fill_color=INK, fill_opacity=1).move_to(pt(x, y))
                    for x, y, r in ((-.24, -.02, .18), (-.04, .09, .24), (.19, .01, .20), (.33, -.07, .14))],
                  plate(0.71, 0.16, INK, 0.04, -0.10, 0.06))


def trace(text, color, x, y, width=2.97, height=0.79):
    label = fit_text(text, max_w=width-0.44, size=31, min_size=28, color=INK, max_lines=1)
    return VGroup(plate(width, height, color, x, y), label.move_to(pt(x,y)))


def predict_question():
    return question_card(QUESTION, y=TITLE_Y, color=IVORY, size=38).shift(RIGHT * 0.5)


def packet(fanned=False):
    cards = VGroup()
    for i in range(3):
        card = VGroup(plate(1.39, 1.73, "#84BDCE", radius=0.13),
                      plate(1.25, 1.59, "#47819D", radius=0.10),
                      mark(IVORY))
        dx = (i - 1) * (0.51 if fanned else 0.10)
        if fanned:
            card.rotate((1-i) * 0.22)
        card.move_to(pt(-0.77+dx, -0.62 + (0.15 if fanned else 0.05) * i))
        cards.add(card)
    return cards


def predict_world():
    table, flat, face, window, _ = classmate("grocery")
    return table, flat, face, window, packet(fanned=True), schematic()


def choices():
    """Positions of anonymous options; only the target has the stored mark."""
    options = VGroup()
    for y in (0.00, -0.51, -1.03):
        row = rule(0.87, -0.76, y, INK)
        options.add(row)
    card = plate(3.23, 2.44, CYAN, -0.78, -0.48)
    heading = fit_text("Name choices", max_w=2.78, size=30, min_size=28, color=INK, max_lines=1)
    heading.move_to(pt(-0.78, 0.46))
    return card, heading, options, mark(INK).move_to(pt(-1.62, -0.51))


def window_rim(text):
    return T(text, size=32, color=INK, weight=SEMIBOLD).move_to(pt(REPORT_X, 0.38))


class S00Hook(SpokenScene):
    def construct(self):
        table, flat, face, window, detail = classmate("lecture")
        self.add(table, flat, face, window, schematic())
        question = question_card("Why does her name come back here?", y=TITLE_Y,
                                 color=IVORY, size=38).shift(RIGHT * 0.5)
        self.at("why does a")
        self.play(FadeIn(question), run_time=0.80)
        self.at("in the lecture hall")
        self.play(FadeIn(detail, shift=RIGHT * 0.45), run_time=0.90)
        self.at("in the grocery aisle")
        self.play(FadeOut(question), run_time=0.27)
        flat = scenic_change(self, flat, "grocery", 1.14)
        self.at("you recognize her face")
        self.play(Indicate(face[0], color=IVORY, scale_factor=1.035), run_time=0.93)
        self.at("draw a blank")
        self.play(Indicate(window[2], color=INK, scale_factor=1.13), run_time=0.73)
        self.at("back by the lecture hall")
        scenic_change(self, flat, "lecture", 1.18)
        self.at("the name comes to you")
        self.play(MoveAlongPath(detail, ArcBetweenPoints(detail.get_center(), pt(REPORT_X, SLOT_Y),
                                                        angle=0.20)), run_time=1.07)
        self.finish()


class S01Title(TitleCard):
    TITLE = TITLE
    LESSON = LESSON

    def construct(self):
        table, flat, face, window, detail = classmate("lecture", answered=True)
        self.add(table, flat, face, window, detail, schematic())
        title = T(self.TITLE, size=53, font=TITLE_FONT, color=IVORY).move_to(pt(0, TITLE_Y))
        self.play(FadeIn(title, shift=UP * 0.14), run_time=0.46)
        self.wait(0.96)
        self.play(FadeOut(title, shift=UP * 0.14), run_time=0.46)


class S02Cues(SpokenScene):
    def construct(self):
        table, flat, face, window, detail = classmate("lecture", answered=True)
        current, stored = cue_pair("lecture", aligned=False)
        self.add(table, flat, face, window, detail, schematic())
        self.at("gives you a cue")
        self.play(FadeIn(current, shift=DOWN * 0.51), detail.animate.set_x(-0.70), run_time=0.80)
        self.at("a clue tied")
        self.play(FadeIn(stored, shift=RIGHT * 0.32), run_time=0.52)
        self.play(current.animate.set_x(-1.22), run_time=1.48)
        self.at("getting information back")
        self.play(detail.animate.set_x(REPORT_X), run_time=1.05)
        retrieval = window_rim("Retrieval")
        self.at("is retrieval")
        self.play(FadeIn(retrieval), run_time=0.57)
        self.at("initial learning")
        encoding = T("Encoding", 34, AMBER).move_to(pt(FACE_X, TITLE_Y))
        self.play(face.animate.shift(UP * 0.24), FadeOut(retrieval), run_time=0.54)
        self.play(face.animate.shift(DOWN * 0.24), FadeIn(encoding), run_time=0.75)
        self.at("encoding specificity")
        self.play(FadeOut(encoding), detail.animate.set_x(-0.70),
                  current.animate.shift(UP * 0.52), run_time=1.36)
        self.at("cues at retrieval")
        self.play(current.animate.shift(DOWN * 0.52), run_time=0.92)
        title = T("Encoding specificity", 37, IVORY).move_to(pt(0, TITLE_Y))
        self.play(FadeIn(title), run_time=0.45)
        self.at("when they match", lead=0.66)
        self.play(detail.animate.set_x(REPORT_X), run_time=0.96)
        self.at("your surroundings")
        self.play(FadeOut(title), run_time=0.43)
        self.at("and bodily state")
        body, memory = cue_pair("breath", aligned=False)
        self.play(FadeOut(current), FadeOut(stored), run_time=0.32)
        self.play(FadeIn(body), FadeIn(memory), run_time=0.40)
        self.play(body.animate.set_x(-1.22), run_time=1.34)
        self.finish()


class S03Emotion(SpokenScene):
    def construct(self):
        table, flat, face, window, name = classmate("lecture", answered=True)
        current, stored = cue_pair("breath")
        self.add(table, flat, face, window, name, current, stored, schematic())
        gloomy = tile(cloud(), CYAN, -1.22, 0.59)
        self.at("your current mood")
        self.play(FadeOut(name), FadeOut(stored), FadeOut(face), run_time=0.93)
        pride = trace("Proud moment", AMBER, -2.80, SLOT_Y)
        self.at("with a matching feeling")
        self.play(FadeIn(pride, shift=RIGHT * 0.56), run_time=0.74)
        self.play(pride.animate.set_x(-0.50), run_time=1.30)
        disappointment = trace("Disappointment", AMBER, -0.62, SLOT_Y, width=3.32)
        self.at("when you're gloomy", lead=0.55)
        self.play(swap(current, gloomy, 0.48), swap(pride, disappointment, 0.48))
        self.at("come back more readily")
        self.play(disappointment.animate.set_x(REPORT_X), run_time=1.18)
        self.at("that's mood")
        title = T("Mood-congruent retrieval", 37, IVORY).move_to(pt(0, TITLE_Y))
        self.play(FadeIn(title), run_time=0.63)
        self.at("stress near retrieval")
        stress = trace("Stress near retrieval", CYAN, -2.05, 0.64, width=4.17)
        self.play(FadeOut(gloomy), FadeOut(title), FadeOut(disappointment), run_time=0.48)
        self.play(FadeIn(stress, shift=DOWN * 0.24), run_time=0.57)
        self.at("specific past events")
        event = trace("Past event", AMBER, -2.29, SLOT_Y)
        self.play(FadeIn(event), run_time=0.45)
        self.play(event.animate.set_x(-0.60), run_time=0.81)
        self.at("harder to recall")
        self.play(event.animate.shift(LEFT * 0.40), run_time=0.45)
        self.play(event.animate.set_x(-0.50), run_time=1.19)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        table, flat, face, window, _, tag = predict_world()
        old_flat = scenery("lecture")
        self.add(table, old_flat, face, window, tag)
        self.at("back in the aisle")
        self.play(FadeOut(old_flat, shift=LEFT * 0.58), FadeIn(flat, shift=LEFT * 0.58),
                  run_time=1.55)
        self.at("produce the name")
        self.play(Indicate(window[2], color=INK, scale_factor=1.17), run_time=1.06)
        closed, fanned = packet(), packet(fanned=True)
        self.at("suppose someone")
        self.play(FadeIn(closed, shift=RIGHT * 0.62), run_time=0.85)
        self.at("few names")
        self.play(Transform(closed, fanned.copy().shift(LEFT*0.47+UP*0.83)), run_time=1.48)
        self.at("could you pick")
        self.play(FadeIn(predict_question(), shift=UP * 0.15), run_time=0.75)
        self.at("say it unaided", lead=0)
        self.play(Transform(closed, fanned, rate_func=lambda t: t*t),
                  Indicate(window[2], color=INK, scale_factor=1.27), run_time=1.58)
        self.finish()


class S05PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*predict_world(), predict_question())
        self.wait(4.5)


class S06Access(SpokenScene):
    def construct(self):
        table, flat, face, window, closed, tag = predict_world()
        question = predict_question()
        self.add(table, flat, face, window, closed, tag, question)
        self.at("you might")
        self.play(FadeOut(question, shift=UP * 0.25),
                  Transform(closed, packet().shift(LEFT*0.84)), run_time=0.74)
        self.at("recall means")
        recall = window_rim("Recall")
        self.play(FadeIn(recall), window[1].animate.set_fill("#9B8A7C"),
                  run_time=0.87)
        self.at("with few prompts")
        self.play(closed.animate.shift(UP*0.47), run_time=0.85)
        card, heading, options, target = choices()
        recognition = window_rim("Recognition")
        self.at("recognition gives")
        self.play(swap(recall, recognition, 0.66), ReplacementTransform(closed, card),
                  window[1].animate.set_fill("#C3B9AD"), run_time=0.75)
        self.play(FadeIn(heading), LaggedStart(*(GrowFromCenter(row) for row in options),
                                             lag_ratio=0.28), run_time=1.14)
        self.at("look familiar")
        self.play(GrowFromCenter(target), run_time=0.53)
        name = name_tab(REPORT_X)
        self.play(FadeIn(name, shift=RIGHT * 2.62), run_time=1.86)
        self.at("what comes to mind")
        self.play(FadeOut(recognition), FadeOut(face), FadeOut(heading), FadeOut(options),
                  FadeOut(target), run_time=0.65)
        self.play(card.animate.stretch_to_fit_height(0.90).stretch_to_fit_width(1.32).move_to(pt(-4.45, 0.32)),
                  name.animate.move_to(pt(COMPETING_NAMES_X, -1.12)), run_time=1.27)
        cue = T("Cue", 30, INK).move_to(pt(-4.45, 0.32))
        self.at("cues available")
        self.play(FadeIn(cue), run_time=0.56)
        self.at("memories competing")
        rival = name_tab(-1.77, 0.43)
        rival[0].set_fill(VIOLET)
        self.play(FadeIn(rival, shift=RIGHT * 0.40), run_time=0.61)
        self.play(rival.animate.set_x(COMPETING_NAMES_X), run_time=1.24)
        self.finish()


def practice_list(criterion=False):
    x = -4.43
    card = plate(3.02, 3.96, AMBER, x, -0.15)
    marks = VGroup(*[VGroup(*(rule(w, 0, 0, "#5B422D", 0.10) for w in row))
                     .arrange(RIGHT, buff=0.14) for row in ((0.35, 0.46, 0.28),
                                                         (0.46, 0.28, 0.35),
                                                         (0.28, 0.35, 0.46))])
    marks.arrange(DOWN, buff=0.38).move_to(pt(x, 0.23))
    if criterion:
        standard = T("One error-free\nrecitation", 28, INK, line_spacing=0.86)
        standard.move_to(pt(x, -1.27))
        marks.add(standard)
    return VGroup(card, marks)


def savings_panel():
    edge = plate(8.47, 4.75, IVORY, 1.73, 0.21)
    writing = plate(8.12, 4.36, "#293745", 1.73, 0.21)
    tag = T("Made-up example", 30, IVORY).move_to(pt(3.80, 1.83))
    return edge, writing, tag


def savings_ledger():
    return Ledger([("Saved", "Initial − relearning time", AMBER),
                   ("Fraction", "Saved ÷ initial time", AMBER),
                   ("Savings", "Fraction × 100", AMBER)],
                  top_left=(-1.99, 0.76), row_h=0.97, key_w=2.30,
                  width=7.75, size=34)


def operation_rows(ledger):
    return [plate(7.63, 0.76, "#3B5067", 1.69, row.get_y()) for row in ledger.rows]


def percent_plate(formula):
    amount = M(f"{SAVINGS:.0f}%", 38, INK)
    x, y = formula.get_right()[0] + 0.96, formula.get_y()
    return VGroup(plate(1.56, 0.64, AMBER, x, y), amount.move_to(pt(x, y)))


def worked_row(ledger, i, key, expression):
    y = ledger.rows[i].get_y()
    heading = T(key, 34, AMBER).move_to(pt(-1.99, y), aligned_edge=LEFT)
    formula = M(expression, 38, IVORY).move_to(pt(ledger.val_x, y), aligned_edge=LEFT)
    return heading, formula


class S07Savings(SpokenScene):
    def construct(self):
        table, flat, _, window, _ = classmate("grocery")
        cue = plate(1.32, 0.90, CYAN, -4.45, 0.32)
        cue_text = T("Cue", 30, INK).move_to(cue)
        name, rival = name_tab(COMPETING_NAMES_X, -1.12), name_tab(COMPETING_NAMES_X, 0.43)
        rival[0].set_fill(VIOLET)
        tag_schematic = schematic()
        self.add(table, flat, window, name, rival, cue, cue_text, tag_schematic)
        practice = practice_list()
        edge, writing, tag = savings_panel()
        self.at("relearning offers")
        self.play(FadeOut(flat), FadeOut(cue), FadeOut(cue_text), FadeOut(rival),
                  FadeOut(tag_schematic), run_time=0.56)
        self.play(ReplacementTransform(name, practice), ReplacementTransform(window, edge),
                  run_time=1.25)
        self.play(FadeIn(writing), run_time=0.54)
        self.at("called savings")
        self.play(FadeIn(tag), run_time=0.65)
        ledger = savings_ledger()
        boards = operation_rows(ledger)
        self.at("subtract relearning time")
        self.play(GrowFromEdge(boards[0], LEFT), run_time=0.56)
        self.play(ledger.reveal(0, shift=RIGHT*0.32), run_time=0.57)
        self.at("from initial learning time")
        self.play(Indicate(ledger.rows[0][1], color=IVORY, scale_factor=1.045), run_time=1.10)
        self.at("the time saved")
        self.play(ledger.mark(0), run_time=0.61)
        self.at("divide that by")
        self.play(GrowFromEdge(boards[1], LEFT), run_time=0.55)
        self.play(ledger.reveal(1, shift=RIGHT*0.32), run_time=0.56)
        self.at("multiply by 100")
        self.play(GrowFromEdge(boards[2], LEFT), run_time=0.55)
        self.play(ledger.reveal(2, shift=RIGHT*0.32), run_time=0.56)
        self.finish()


class S08SavingsExample(SpokenScene):
    def construct(self):
        ledger = savings_ledger()
        underline = ledger.mark(0).mobject
        boards = operation_rows(ledger)
        self.add(stage(), practice_list(), *savings_panel(), *boards, *ledger.rows, underline)
        criterion = practice_list(criterion=True)[1][-1]
        self.at("both sessions end")
        self.play(FadeIn(criterion, shift=UP*0.16), run_time=0.75)
        self.at("recite the list")
        self.play(Indicate(criterion, color=INK, scale_factor=1.025), run_time=1.22)
        self.at("1000 seconds")
        heading, first = worked_row(ledger, 0, "Seconds", f"{INITIAL:,}")
        self.play(FadeOut(underline), FadeOut(ledger.rows[0]), run_time=0.43)
        self.play(FadeIn(heading), FadeIn(first), run_time=0.42)
        y = first.get_y()
        minus = M(f"− {RELEARN}", 38, IVORY).next_to(first, RIGHT, buff=0.24).set_y(y)
        equal = M("=", 38, IVORY).next_to(minus, RIGHT, buff=0.24).set_y(y)
        output = M(f"{SAVED}", 38, AMBER).next_to(equal, RIGHT, buff=0.24).set_y(y)
        self.at("minus 600")
        self.play(FadeIn(minus), run_time=0.73)
        self.at("saves 400")
        self.play(FadeIn(equal), FadeIn(output), run_time=0.63)
        self.at("divide 400")
        _, numerator = worked_row(ledger, 1, "Fraction", f"{SAVED}")
        numerator.set_color(AMBER)
        self.play(FadeOut(ledger.rows[1][1]), boards[1].animate.set_fill("#536A80"), run_time=0.27)
        transfer = output.copy()
        self.remove(output)
        self.add(transfer)
        self.play(transfer.animate.set_y(numerator.get_y()), run_time=0.40)
        self.play(transfer.animate.move_to(numerator), FadeIn(output), run_time=0.54)
        denominator = M(f"÷ {INITIAL:,}", 38, IVORY).next_to(numerator, RIGHT, buff=0.24)
        denominator.set_y(numerator.get_y())
        self.at("by 1000 and")
        self.play(FadeIn(denominator), run_time=0.59)
        self.at("multiply by 100")
        _, multiple = worked_row(ledger, 2, "Savings", "× 100")
        self.play(FadeOut(ledger.rows[2][1]), boards[1].animate.set_fill("#3B5067"),
                  boards[2].animate.set_fill("#564731"), run_time=0.52)
        self.play(FadeIn(multiple, shift=LEFT*1.45), run_time=0.75)
        self.at("40 % savings", lead=0)
        equal_sign = M("=", 38, IVORY).next_to(multiple, RIGHT, buff=0.25).set_y(multiple.get_y())
        self.play(FadeIn(equal_sign), GrowFromCenter(percent_plate(equal_sign)), run_time=0.62)
        self.finish()


def finished_calculation():
    ledger = savings_ledger()
    rows = VGroup()
    bits = [("Seconds", ((f"{INITIAL:,}", IVORY), (f"− {RELEARN}", IVORY), ("=", IVORY), (str(SAVED), AMBER))),
            ("Fraction", ((str(SAVED), AMBER), (f"÷ {INITIAL:,}", IVORY))),
            ("Savings", (("× 100", IVORY), ("=", IVORY)))]
    for i, (key, values) in enumerate(bits):
        label, first = worked_row(ledger, i, key, values[0][0])
        first.set_color(values[0][1])
        row = VGroup(first, *(M(s, 38, color) for s, color in values[1:]))
        row.arrange(RIGHT, buff=0.25 if i == 2 else 0.24, center=False)
        for part in row:
            part.set_y(first.get_y())
        rows.add(VGroup(label, row))
    boards = operation_rows(ledger)
    boards[2].set_fill("#564731")
    return VGroup(*boards, *rows, percent_plate(rows[2][1][-1]))


def ribbon(width, color, y, left=-4.91):
    return plate(width, 0.67, color, left+width/2, y, radius=0.075)


class S09SavingsMotion(NarratedScene):
    def construct(self):
        table, practice, calculation = stage(), practice_list(True), finished_calculation()
        edge, writing, tag = savings_panel()
        self.add(table, practice, edge, writing, tag, calculation)
        full_w = 9.80
        short_w = full_w * RELEARN / INITIAL
        saved_w = full_w * SAVED / INITIAL
        full, short = ribbon(full_w, IVORY, 0.40), ribbon(short_w, CYAN, -1.30)
        full_label = T(f"{INITIAL:,} seconds", 36, IVORY).move_to(pt(-3.65, 1.05))
        short_label = T(f"{RELEARN} seconds", 36, CYAN).move_to(pt(-3.83, -1.92))
        self.play(FadeOut(calculation), FadeOut(practice), FadeOut(writing),
                  tag.animate.move_to(pt(0, TITLE_Y)), run_time=1.03)
        self.play(ReplacementTransform(edge, full), GrowFromEdge(short, LEFT), run_time=2.10)
        self.play(FadeIn(full_label), FadeIn(short_label), run_time=0.65)
        self.play(short.animate.shift(UP*1.70), short_label.animate.set_y(-0.23), run_time=2.35)
        saved = ribbon(saved_w, AMBER, 0.40, left=-4.91 + short_w)
        self.play(FadeIn(saved), run_time=0.50)
        saved_label = T(f"{SAVED} seconds", 36, AMBER).move_to(pt(2.92, -1.90))
        self.play(saved.animate.set_y(-1.25), FadeIn(saved_label, shift=DOWN*0.17), run_time=2.03)
        result = trace(f"{SAVINGS:.0f}% savings", AMBER, 3.35, 1.17, width=3.12)
        self.play(saved.animate.set_y(0.40), FadeOut(saved_label),
                  FadeIn(result, shift=UP*0.30), run_time=1.72)
        self.wait(0.66)
        self.play(FadeOut(full_label), FadeOut(short_label), FadeOut(result), FadeOut(tag), run_time=0.61)
        for strip in (full, short, saved):
            strip.generate_target()
            strip.target.stretch_to_fit_height(0.09).set_y(-2.43)
        self.play(*(MoveToTarget(strip) for strip in (full, short, saved)), run_time=1.59)
        self.remove(full, short, saved)
        self.finish()


def study_view():
    """The lesson's two measured values on a shared, zero-based scale."""
    back = plate(11.40, 4.92, "#2A3748", y=0.26)
    plot = Plot(box=(-4.52, 4.43, -1.49, 1.51), xr=(0, 3), yr=(0, 35),
                xticks=[(1, "9 hours"), (2, "1 day")], yticks=(0, 10, 20, 30),
                color=IVORY, size=28, label_size=30)
    bars, values = [], []
    for i, value in enumerate(STUDY, start=1):
        start, end = plot.pt(i, 0), plot.pt(i, value)
        height = end[1]-start[1]
        bars.append(plate(1.92, height, AMBER, end[0], (start[1]+end[1])/2, 0.07))
        values.append(M(f"{value:.1f}%", 38, IVORY).move_to(end + UP*0.34))
    title = T("Relearning savings (%)", 37, IVORY).move_to(pt(-2.31, TITLE_Y))
    one = T("One participant", 31, IVORY).move_to(pt(3.20, TITLE_Y))
    return back, plot, bars, values, title, one


class S10Delay(SpokenScene):
    def construct(self):
        back, plot, bars, values, title, one = study_view()
        practice = practice_list().scale(0.65).move_to(pt(3.86, -0.10))
        self.add(stage(), back, practice)
        self.at("researchers used savings")
        self.play(Create(plot.axes), run_time=1.31)
        self.at("track access over time")
        self.play(FadeIn(title), FadeIn(plot.ticks), FadeIn(plot.tick_labels), run_time=1.02)
        self.at("replication of")
        authors = T("Murre & Dros · 2015", 30, IVORY).move_to(pt(-0.68, -3.12))
        self.play(FadeIn(authors), practice.animate.shift(UP*0.48+LEFT*0.27), run_time=1.16)
        self.at("one person memorized")
        self.play(FadeIn(one), FadeOut(practice, shift=DOWN*0.32), run_time=0.90)
        self.play(GrowFromEdge(bars[0], DOWN), run_time=1.55)
        self.at("savings rose slightly")
        self.play(GrowFromEdge(bars[1], DOWN), run_time=1.19)
        self.at("nine hours to")
        self.play(FadeIn(values[0]), run_time=0.69)
        self.at("one day")
        self.play(FadeIn(values[1]), run_time=0.71)
        self.at("sleep was one possible", lead=0.50)
        sleep = trace("Sleep?", CYAN, 3.96, 0.93, width=2.50, height=1.14)
        self.play(FadeIn(sleep, shift=LEFT * 0.49), run_time=0.43)
        self.at("study didn't manipulate")
        self.play(FadeOut(sleep, shift=UP*0.20), FadeOut(authors), run_time=1.38)
        self.finish()


def envelope():
    return VGroup(plate(0.96, 0.65, INK), Line(pt(-0.44, 0.27), pt(0, -0.10),
                                             color=CYAN, stroke_width=3),
                  Line(pt(0, -0.10), pt(0.44, 0.27), color=CYAN, stroke_width=3))


def handset():
    return VGroup(ArcBetweenPoints(pt(-0.38, 0.25), pt(0.37, -0.24), angle=1.47,
                                   color=INK, stroke_width=7),
                  plate(0.30, 0.24, INK, -0.39, 0.29, .07).rotate(-0.37),
                  plate(0.30, 0.24, INK, 0.40, -0.25, .07).rotate(-0.37))


def login_cue(phone):
    icon = handset() if phone else envelope()
    icon.move_to(pt(-4.61, 0.46))
    label = T("Phone" if phone else "Email login", 31, INK).move_to(pt(-4.61, -0.43))
    return VGroup(plate(2.72, 2.53, CYAN, -4.61, -0.04), icon, label)


def credential(text, color, x, y, phone):
    token = plate(2.06, 1.00, color, x, y)
    label = T(text, 31, INK, weight=BOLD).move_to(pt(x, y+0.14))
    dots = VGroup(*(Dot(radius=0.044 if phone else 0.053, color=INK) for _ in range(5)))
    dots.arrange(RIGHT, buff=0.12).move_to(pt(x, y-0.25))
    return VGroup(token, label, dots)


def interference(phone, reported=False):
    rival = credential("New" if phone else "Old", AMBER if phone else VIOLET,
                       REPORT_X if reported else -1.39,
                       SLOT_Y if reported else 0.56, phone)
    target = credential("Old" if phone else "New", VIOLET if phone else AMBER,
                        -0.40 if phone else -0.59, SLOT_Y, phone)
    return login_cue(phone), report(), rival, target


def direction(phone):
    """Direction in learning order, distinct from the cards' path to the window."""
    source, destination = ("New", "old") if phone else ("Old", "new")
    labels = VGroup(T(source, 33, IVORY).move_to(pt(-1.66, -3.10)),
                    T(destination, 33, IVORY).move_to(pt(1.66, -3.10)))
    arrow = Arrow(pt(-0.97, -3.10), pt(0.97, -3.10), buff=0, color=IVORY,
                  stroke_width=3.2, max_tip_length_to_length_ratio=0.12)
    return VGroup(labels, arrow)


def interference_title(phone):
    text = "Retroactive interference" if phone else "Proactive interference"
    return T(text, 37, IVORY).move_to(pt(0, TITLE_Y))


def cross_path(card):
    return CubicBezier(card.get_center(), pt(0.76, 1.70),
                       pt(3.55, 1.53), pt(REPORT_X, SLOT_Y))


class S11Proactive(SpokenScene):
    def construct(self):
        back, plot, bars, values, savings, one = study_view()
        study = VGroup(back, plot, *bars, *values, savings, one)
        self.add(stage(), study)
        cue, window, rival, target = interference(False)
        self.at("time is only")
        self.play(FadeOut(plot), FadeOut(VGroup(*bars, *values, savings, one)), run_time=0.75)
        self.play(ReplacementTransform(back, window), run_time=1.41)
        self.at("similar memories")
        self.play(FadeIn(target, shift=RIGHT*0.63), run_time=0.90)
        self.play(FadeIn(rival, shift=RIGHT*0.59), run_time=0.90)
        self.at("the same cue")
        self.play(FadeIn(cue, shift=RIGHT*0.48), FadeIn(schematic()), run_time=1.28)
        self.at("change your email password")
        self.play(target.animate.shift(RIGHT*0.62), run_time=1.24)
        self.at("typing the old one")
        self.play(MoveAlongPath(rival, cross_path(rival)), target.animate.shift(LEFT*0.62), run_time=1.64)
        title, arrow = interference_title(False), direction(False)
        self.at("that's proactive interference")
        self.play(FadeIn(title), run_time=0.63)
        self.at("the older password")
        self.play(Indicate(rival[0], color=VIOLET, scale_factor=1.06), run_time=1.20)
        self.play(FadeIn(arrow[0]), GrowArrow(arrow[1]), run_time=0.93)
        self.at("trying to recall the newer")
        self.play(target.animate.shift(RIGHT*0.59), run_time=0.66)
        self.play(target.animate.shift(LEFT*0.59), run_time=0.72)
        self.finish()


class S12Retroactive(SpokenScene):
    def construct(self):
        cue, window, rival, target = interference(False, reported=True)
        arrow, title = direction(False), interference_title(False)
        self.add(stage(), cue, window, rival, target, title, arrow, schematic())
        phone, _, newer, older = interference(True)
        self.at("interference can also")
        self.play(FadeOut(title), FadeOut(arrow), run_time=0.53)
        self.at("run the other way")
        self.play(FadeOut(rival), run_time=0.43)
        self.at("after learning")
        self.play(FadeOut(cue), FadeOut(target), run_time=0.48)
        phone_screen = plate(3.90, 1.43, "#B5C9CD", REPORT_X, SLOT_Y)
        self.play(FadeIn(phone, shift=RIGHT*0.36), Transform(window[1], phone_screen), run_time=0.80)
        self.play(FadeIn(newer), run_time=0.62)
        self.at("struggle to recall")
        self.play(FadeIn(older, shift=RIGHT*0.42), run_time=0.63)
        self.play(older.animate.shift(RIGHT*0.38), run_time=0.73)
        self.play(older.animate.shift(LEFT*0.38), run_time=0.69)
        name = interference_title(True)
        self.at("that's retroactive interference")
        self.play(FadeIn(name), run_time=0.66)
        arrow = direction(True)
        self.play(FadeIn(arrow[0]), GrowArrow(arrow[1]), run_time=1.05)
        self.at("learning the newer number", lead=0.45)
        self.play(MoveAlongPath(newer, cross_path(newer)), older.animate.shift(LEFT*0.33),
                  run_time=1.00)
        self.finish()


class S13RivalMotion(NarratedScene):
    def construct(self):
        cue, window, rival, target = interference(False)
        arrow = direction(False)
        self.add(stage(), cue, window, rival, target, arrow, schematic())
        old, new = rival.get_center(), target.get_center()
        self.play(MoveAlongPath(rival, cross_path(rival)), run_time=2.57)
        self.play(target.animate.shift(LEFT*0.57), run_time=1.12)
        self.play(rival.animate.move_to(old), target.animate.move_to(new), run_time=1.40)
        phone, display, newer, older = interference(True)
        next_arrow = direction(True)
        self.play(FadeOut(arrow), FadeOut(rival), FadeOut(target),
                  FadeOut(cue, shift=DOWN * 0.29), run_time=0.69)
        phone_screen = plate(3.90, 1.43, "#B5C9CD", REPORT_X, SLOT_Y)
        self.play(FadeIn(phone, shift=UP*0.34), Transform(window[1], phone_screen), run_time=0.76)
        self.play(FadeIn(newer, shift=DOWN*0.26), FadeIn(older, shift=UP*0.26),
                  FadeIn(next_arrow), run_time=0.93)
        self.play(MoveAlongPath(newer, cross_path(newer)), older.animate.shift(LEFT*0.57), run_time=2.75)
        self.play(FadeOut(newer, shift=RIGHT*0.57), FadeOut(older, shift=LEFT*0.72),
                  FadeOut(phone), FadeOut(next_arrow),
                  Transform(window[1], display[1]), run_time=1.32)
        flat = scenery("lecture")
        face, detail = portrait(), name_tab(-0.70)
        self.play(FadeIn(flat, shift=LEFT*0.58), FadeIn(face), FadeIn(detail), run_time=2.06)
        self.finish()


class S14Return(SpokenScene):
    def construct(self):
        table, flat, face, window, detail = classmate("lecture")
        self.add(table, flat, face, window, detail, schematic())
        self.at("back at the lecture hall")
        flat = scenic_change(self, flat, "grocery", 0.90)
        self.play(Indicate(window[2], color=INK, scale_factor=1.17), run_time=0.78)
        self.at("surroundings bring")
        scenic_change(self, flat, "lecture", 1.57)
        current, stored = cue_pair("lecture", aligned=False)
        self.play(FadeIn(stored), FadeIn(current, shift=DOWN*0.30), run_time=0.73)
        self.play(current.animate.set_x(-1.78), run_time=0.82)
        self.at("the blank meant")
        self.play(Indicate(window[2], color=INK, scale_factor=1.17), run_time=0.88)
        self.at("erased memory")
        self.play(Indicate(detail[0], color=IVORY, scale_factor=1.09), run_time=1.27)
        self.at("with a better cue")
        self.play(current.animate.set_x(-1.22), run_time=0.89)
        self.at("the name may come back")
        self.play(detail.animate.set_x(REPORT_X), run_time=1.27)
        self.finish()


class S15End(EndCard):
    LINE = "A memory can survive even when you cannot retrieve it."
