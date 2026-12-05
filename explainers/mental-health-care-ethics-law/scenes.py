"""Privacy and Choice in Therapy, staged as a cutaway of a clinic."""
from bp_parts import *

# COLOR MAP: GOLD person and choice, BLUE client information, PURPLE law and
# safety limits, TEAL care and support, slate clinic fixtures, TEXT neutral type.
PURPLE = "#A888E0"
SLATE = "#29394C"
EDGE = "#52657A"
RECESS = "#1A2533"
BLUE_PAPER = "#24495D"
BLUE_FOLD = "#2B5269"
BLUE_CLOSED = "#316079"
PRIVACY_FOCUS = "#35637D"
LEGAL_FOCUS = "#493861"
TEAL_PAPER = "#214448"
VIOLET_PAPER = "#302744"
DESK_CENTER = (-2.65, -0.48, 0)
FORM_CENTER = (0.72, -0.36, 0)
PEN_REST = (4.9, -0.96, 0)
PEN_HOLD = (4.35, -1.61, 0)
QUESTION = "What would you ask?"


def p(x, y):
    return np.array([x, y, 0.0])


def plate(w, h, at, fill, radius=0.12):
    return RoundedRectangle(width=w, height=h, corner_radius=radius,
                            stroke_width=0, fill_color=fill, fill_opacity=1).move_to(at)


def face(points, fill):
    return Polygon(*(p(x, y) for x, y in points), stroke_width=0, fill_color=fill, fill_opacity=1)


def ink(a, b, color=EDGE, width=3):
    return Line(p(*a), p(*b), color=color, stroke_width=width)


def name(text, at, color=TEXT, size=36):
    return T(text, size=size, color=color, weight=MEDIUM).move_to(at)


def tab(text, at, color=PURPLE, size=32):
    return boxed_label(text, color=color, size=size, pad=0.29).move_to(at)


def desk():
    """Fixed close-up of the desk directly inside the doorway."""
    front = face([(-6.35, -2.92), (6.35, -2.92), (6.18, -3.54), (-6.18, -3.54)], RECESS)
    surface = face([(-6.35, -2.92), (-5.15, 1.15), (5.15, 1.15), (6.35, -2.92)], SLATE)
    rim = ink((-6.29, -2.91), (6.29, -2.91), EDGE, 4)
    return VGroup(front, surface, rim)


def folder(at=DESK_CENTER, scale=1, closed=True):
    """The same blue file, with a front cover that folds over its paper."""
    back = plate(5.15, 3.66, p(0, 0), BLUE_PAPER)
    lip = plate(1.55, 0.55, p(-1.63, 1.77), BLUE_FOLD)
    sheet = plate(4.63, 3.35, p(0, 0.12), SLATE)
    cover = plate(5.15, 3.46, p(0, -0.09), BLUE_CLOSED if closed else BLUE_FOLD)
    seam = ink((-2.25, -1.41), (2.25, -1.41), BLUE_PAPER, 5)
    clasp = plate(0.58, 0.29, p(2.34, -0.13), BLUE, radius=0.08)
    bottom_cover = VGroup(cover, seam, clasp)
    if not closed:
        bottom_cover.stretch(0.23, 1, about_edge=DOWN)
    file = VGroup(back, lip, sheet, bottom_cover).scale(scale).move_to(at)
    file.cover = bottom_cover
    return file


def door_leaf(opening):
    # The left edge stays on the hinge. Foreshortening opens the view of the desk.
    edge_x = 1.32 - 2.08 * opening
    leaf = face([(-1.54, -2.83), (edge_x, -2.83 + 0.36 * opening),
                 (edge_x, 2.19 - 0.50 * opening), (-1.54, 2.19)], SLATE)
    edge = ink((edge_x, -2.83 + 0.36 * opening), (edge_x, 2.19 - 0.50 * opening), EDGE, 4)
    handle = ink((edge_x - 0.32, -0.25), (edge_x - 0.12, -0.25), TEXT, 6)
    return VGroup(leaf, edge, handle)


def student():
    coat = face([(-4.63, -2.81), (-4.53, -0.86), (-4.24, -0.24), (-3.94, -0.05),
                 (-3.43, -0.05), (-3.02, -0.34), (-2.9, -1.13), (-3.12, -2.81)], "#755B2D")
    head = Circle(radius=0.51, stroke_width=0, fill_color=GOLD, fill_opacity=1).move_to(p(-3.70, 0.67))
    collar = ink((-3.98, -0.20), (-3.57, -0.42), GOLD, 5)
    eye = Dot(p(-3.46, 0.74), radius=0.055, color=BG)
    return VGroup(coat, head, collar, eye)


def reaching_arm(hand):
    arm = VMobject(color=GOLD, stroke_width=13)
    arm.set_points_as_corners([p(-3.12, -0.49), p(-2.40, -0.78), hand])
    arm.set_cap_style(CapStyleType.ROUND)
    return VGroup(arm, Dot(hand, radius=0.15, color=GOLD))


def clinic_entry(opening, hand):
    recess = plate(3.28, 5.39, p(-0.16, -0.25), RECESS)
    jamb = VGroup(ink((-1.61, -2.96), (-1.61, 2.45), EDGE, 9),
                  ink((-1.61, 2.45), (1.49, 2.45), EDGE, 9),
                  ink((1.49, 2.45), (1.49, -2.96), EDGE, 9))
    interior_desk = desk().scale(0.48).move_to(p(3.25, -2.02))
    threshold = ink((-5.78, -2.96), (5.78, -2.96), EDGE, 4)
    leaf, arm = door_leaf(opening), reaching_arm(hand)
    file = folder(p(-3.68, -1.28), scale=0.31).rotate(-0.11)
    setting = VGroup(recess, interior_desk, threshold, jamb, leaf)
    return setting, leaf, student(), arm, file


def entry_after_hook():
    return clinic_entry(0.79, p(-0.50, -0.25))


def pen(at=PEN_REST, angle=0.60):
    grip = plate(0.19, 1.29, p(0, 0.13), GOLD, radius=0.085)
    nib = face([(-0.092, -0.43), (0.092, -0.43), (0, -0.76)], TEXT)
    return VGroup(grip, nib).rotate(-angle).move_to(at)


def form_sheet():
    return plate(6.56, 4.96, FORM_CENTER, RECESS, radius=0.17)


def form_fields(focus=False):
    fees = name("Fees", p(-0.67, 1.37), size=32)
    fee_rule = ink((-0.08, 1.28), (2.74, 1.28))
    signature = name("Signature", p(-0.64, -1.91), size=32)
    sign_rule = ink((0.42, -2.01), (2.74, -2.01))
    privacy_panel = plate(5.48, 1.58, p(0.72, -0.32), PRIVACY_FOCUS if focus else BLUE_PAPER)
    if focus:
        privacy_panel.stretch(1.42, 1, about_edge=DOWN)
    privacy = name("Privacy", p(0.72, 0.02), TEXT, 34)
    return VGroup(fees, fee_rule), VGroup(signature, sign_rule), VGroup(privacy_panel, privacy)


def predict_question():
    return question_card(QUESTION, y=2.94, size=42).move_to(p(0.72, 2.94))


def form_world():
    table = desk()
    tucked_file = folder(p(-4.10, -0.70), scale=0.48)
    return table, tucked_file, form_sheet(), pen()


def directory():
    """A wall-mounted directory alongside the doorway, with a bound leaf."""
    back = plate(11.85, 5.50, p(0, -0.09), TEAL_PAPER, radius=0.20)
    gutter = ink((-5.41, -2.44), (-5.41, 2.29), TEAL, 5)
    leaf = plate(10.71, 4.97, p(0.24, -0.08), RECESS, radius=0.14)
    return VGroup(back, leaf, gutter)


def role(text):
    return name(text, p(0.22, 1.59), TEAL, 43)


def qualifier(text):
    return name(text, p(-2.08, 0.05), size=33)


def book(at, color=TEAL):
    backing = plate(1.37, 1.65, p(0.09, -0.09), TEAL_PAPER)
    page = plate(1.37, 1.65, p(0, 0), SLATE)
    marks = VGroup(ink((-0.38, 0.24), (0.38, 0.24), color),
                   ink((-0.38, -0.05), (0.38, -0.05), color),
                   ink((-0.38, -0.34), (0.15, -0.34), color))
    return VGroup(backing, page, marks).move_to(at)


def prescription(at):
    pad = book(at)
    rx = name("Rx", pad.get_center() + UP * 0.48, TEAL, 29)
    # Rx sits in the top margin, above the two writing rules.
    pad[2][0].set_opacity(0)
    return VGroup(pad, rx)


def conversation(at):
    rear = VGroup(plate(0.99, 0.64, p(0.30, -0.20), TEAL_PAPER),
                  face([(0.56, -0.43), (0.75, -0.61), (0.74, -0.38)], TEAL_PAPER))
    front = VGroup(plate(1.02, 0.68, p(-0.22, 0.15), TEAL),
                   face([(-0.60, -0.11), (-0.61, -0.36), (-0.32, -0.12)], TEAL))
    return VGroup(rear, front).move_to(at)


def psychologist_page():
    heading = role("Clinical psychologist")
    doctorate = qualifier("Psychology doctorate")
    testing = book(p(1.35, -0.13))
    talk = conversation(p(3.74, -0.13))
    testing_label = name("Testing", p(1.35, -1.36), TEAL, 30)
    therapy_label = name("Therapy", p(3.74, -1.36), TEAL, 30)
    return heading, doctorate, testing, talk, testing_label, therapy_label


def turn_page(scene, frame, outgoing, incoming, duration=0.95):
    """Turn the directory's leaf around the binding between headings."""
    leaf = frame[1]
    spine = leaf.get_left()
    full = leaf.copy()
    scene.play(FadeOut(outgoing), leaf.animate.stretch(0.12, 0, about_point=spine),
               run_time=duration * 0.50)
    scene.play(Transform(leaf, full), run_time=duration * 0.32)
    scene.play(FadeIn(incoming), run_time=duration * 0.18)


class S00Hook(SpokenScene):
    def construct(self):
        setting, leaf, person, arm, file = clinic_entry(0.20, p(-2.18, -0.69))
        question = place_label(name("?", ORIGIN, size=84), file, avoid=[person], dirs=(LEFT,), buff=0.43)
        self.add(setting, person, arm, file)
        self.at("who gets to hear")
        self.play(FadeIn(question), file.animate.shift(UP * 0.48).rotate(0.17), run_time=1.55)
        self.at("a student pauses")
        self.play(Transform(leaf, door_leaf(0.46)), Transform(arm, reaching_arm(p(0.02, -0.27))), run_time=2.15)
        self.at("they want to talk")
        self.play(file.animate.rotate(-0.17).shift(DOWN * 0.48),
                  Transform(leaf, door_leaf(0.27)), Transform(arm, reaching_arm(p(0.49, -0.25))), run_time=1.80)
        self.at("before they share")
        self.play(Transform(leaf, door_leaf(0.79)), Transform(arm, reaching_arm(p(-0.50, -0.25))), run_time=3.1)
        self.at("words can go")
        self.play(FadeOut(question), run_time=0.55)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Mental Health Care, Ethics and Legal Contexts"
    TITLE = "Privacy and Choice in Therapy"

    def construct(self):
        setting, leaf, person, arm, file = entry_after_hook()
        title = T(self.TITLE, size=49, font=TITLE_FONT).move_to(p(-0.10, 3.13))
        self.add(setting, person, arm, file)
        self.play(Transform(leaf, door_leaf(0.99)), Transform(arm, reaching_arm(p(-0.92, -0.25))),
                  FadeIn(title), run_time=0.67)
        self.wait(0.93)
        self.play(FadeOut(title), run_time=0.40)


class S02Confidentiality(SpokenScene):
    def construct(self):
        table = desk()
        file = folder(closed=False)
        page_title = name("Money worries", p(-2.65, -0.39), size=35)
        cover_title = name("Confidentiality", p(-2.65, -0.40), BLUE, 44)
        person = student().scale(0.39).move_to(p(-5.53, 1.32))
        self.add(table, person, file, page_title)
        self.at("keeping client information")
        self.play(FadeOut(page_title), run_time=0.42)
        self.play(Transform(file.cover, folder().cover), run_time=1.56)
        self.at("is called confidentiality", lead=0.04)
        self.play(FadeIn(cover_title), run_time=0.57)
        self.at("in clinics across")
        self.play(file.cover[0].animate.set_fill(BLUE_PAPER), file.cover[2].animate.set_fill(TEXT), run_time=1.50)
        self.at("that's the default")
        self.play(file.cover[0].animate.set_fill(BLUE_CLOSED), file.cover[2].animate.set_fill(BLUE), run_time=0.84)
        self.at("say you tell")
        self.play(FadeOut(cover_title), run_time=0.38)
        self.play(Transform(file.cover, folder(closed=False).cover), run_time=1.04)
        self.play(FadeIn(page_title), run_time=0.56)
        self.at("the therapist keeps")
        self.play(FadeOut(page_title), run_time=0.37)
        self.play(Transform(file.cover, folder().cover), run_time=1.14)
        self.play(FadeIn(cover_title), run_time=0.43)
        permission = boxed_label("Your permission", color=GOLD, size=40, box=(4.51, 1.20),
                                 fill_opacity=0.34).move_to(p(3.14, -0.55))
        order = boxed_label("Court order", color=PURPLE, size=40, box=(4.51, 1.20),
                            fill_opacity=0.36).move_to(p(3.14, -0.55))
        permission.label.set_color(TEXT)
        order.label.set_color(TEXT)
        self.at("sharing information requires")
        self.play(FadeIn(permission, shift=LEFT * 0.75), run_time=1.34)
        self.at("narrow exception", lead=0)
        self.play(FadeOut(permission, shift=RIGHT * 0.65), run_time=0.60)
        self.at("such as a court", lead=0.05)
        self.play(FadeIn(order, shift=LEFT * 0.75), run_time=0.70)
        self.play(FadeOut(order, shift=RIGHT * 0.45), FadeOut(cover_title), run_time=0.55)
        self.finish()


class S03Predict(SpokenScene):
    def construct(self):
        table, tucked, sheet, pencil = form_world()
        file = folder()
        fees, signature, privacy = form_fields()
        self.add(table, file)
        self.at("now picture a form")
        self.play(Transform(file, tucked), FadeIn(sheet, shift=RIGHT * 1.85), run_time=2.15)
        self.at("what sessions cost", lead=0.55)
        self.play(FadeIn(fees, shift=RIGHT * 0.30), run_time=0.8)
        self.at("a place to sign", lead=0.50)
        self.play(FadeIn(signature, shift=RIGHT * 0.30), FadeIn(pencil, shift=LEFT * 0.65), run_time=1.15)
        self.at("the space for")
        self.play(GrowFromEdge(privacy[0], UP), run_time=0.75)
        self.play(FadeIn(privacy[1]), run_time=0.42)
        self.at("what would you want")
        self.play(FadeIn(predict_question(), shift=DOWN * 0.16), run_time=0.65)
        self.at("before you agree", lead=0.10)
        self.play(Transform(pencil, pen(PEN_HOLD, angle=0.20)), run_time=1.08)
        self.at("agree to start", lead=0)
        self.play(Transform(privacy[0], form_fields(focus=True)[2][0]), run_time=1.47,
                  rate_func=rate_functions.ease_in_cubic)
        self.finish()


class S04PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        table, file, sheet, _ = form_world()
        self.add(table, file, sheet, *form_fields(focus=True), pen(PEN_HOLD, angle=0.20), predict_question())
        self.wait(4.5)


class S05InformedConsent(SpokenScene):
    def construct(self):
        table, file, sheet, _ = form_world()
        pencil = pen(PEN_HOLD, angle=0.20)
        fees, signature, privacy = form_fields(focus=True)
        question = predict_question()
        self.add(table, file, sheet, fees, signature, privacy, pencil, question)
        who = name("Who?", p(-0.52, -0.38), BLUE, 36)
        when = name("When?", p(1.91, -0.38), BLUE, 36)
        self.at("you'd want to know")
        self.play(FadeOut(question), FadeOut(privacy[1]), Transform(privacy[0], form_fields()[2][0]), run_time=0.33)
        self.at("who could receive", lead=0.5)
        self.play(privacy[0].animate.stretch(1.38, 1).set_fill(BLUE_FOLD),
                  FadeIn(who, shift=RIGHT * 0.25), run_time=0.68)
        self.at("and when", lead=0.30)
        self.play(FadeIn(when, shift=RIGHT * 0.25), run_time=0.47)
        self.at("before therapy starts")
        self.play(privacy[0].animate.stretch(1.18, 1).set_fill(BLUE_CLOSED), run_time=1.42)
        self.at("those privacy limits", lead=0.05)
        self.play(FadeOut(who), FadeOut(when), run_time=0.46)
        self.play(privacy[0].animate.stretch(0.46, 1).set_fill(SLATE), run_time=0.76)
        goals = name("Goals", p(0.72, -0.32), size=35)
        cost = name("Fees", p(0.72, -0.32), size=35)
        others = name("Who is involved?", p(0.72, -0.32), size=35)
        self.at("they also explain")
        self.play(FadeOut(fees), run_time=0.39)
        self.at("the goals", lead=0.47)
        self.play(FadeIn(goals), privacy[0].animate.set_fill("#3E5268").stretch(1.45, 1), run_time=0.48)
        self.at("fees and who", lead=0.04)
        self.play(swap(goals, cost, run_time=0.60), privacy[0].animate.set_fill(SLATE).stretch(0.77, 1), run_time=0.60)
        self.at("and who else", lead=0.05)
        self.play(swap(cost, others, run_time=0.58), privacy[0].animate.set_fill("#3E5268").stretch(1.15, 1), run_time=0.58)
        self.at("agreeing with that")
        self.play(FadeOut(others), FadeOut(privacy[0]), pencil.animate.move_to(p(3.37, -0.78)), run_time=0.84)
        mark = VMobject(color=GOLD, stroke_width=8)
        mark.set_points_as_corners([p(1.64, -0.94), p(1.92, -1.22), p(2.48, -0.56)])
        self.at("with that information", lead=0.35)
        # The pen's nib traces the check in two strokes on the form.
        self.play(Create(mark), MoveAlongPath(pencil, mark.copy().shift(p(0.32, 0.60))), run_time=0.79)
        self.play(pencil.animate.move_to(PEN_REST), run_time=0.55)
        self.at("called informed consent", lead=0.08)
        self.play(FadeIn(name("Informed consent", p(0.72, 2.94), GOLD, 42)), run_time=0.65)
        self.finish()


class S06Assent(SpokenScene):
    def construct(self):
        table, file, sheet, pencil = form_world()
        person = student().scale(0.89).move_to(p(-4.65, -0.76))
        card = plate(6.08, 3.84, p(0.64, -0.28), BLUE_PAPER, radius=0.17)
        flap = plate(5.64, 1.37, p(0.64, 0.73), SLATE)
        self.add(table, file, sheet, pencil)
        self.at("when a young person")
        self.play(FadeOut(file), Transform(sheet, card), run_time=1.25)
        self.at("their voice still counts")
        self.play(FadeIn(person, shift=RIGHT * 0.40), run_time=0.95)
        self.at("a psychologist explains")
        self.play(GrowFromEdge(flap, RIGHT), run_time=2.10)
        explanation = name("Care explained", p(0.64, 0.76), TEAL, 35)
        self.at("words they understand", lead=0.10)
        self.play(FadeIn(explanation), run_time=0.75)
        assent = name("Assent", p(-0.84, -0.68), GOLD, 36)
        blank = ink((-1.94, -1.39), (0.31, -1.39), GOLD, 4)
        assent_field = plate(3.03, 1.36, p(-0.82, -1.04), RECESS)
        self.at("seeks their agreement")
        self.play(GrowFromEdge(assent_field, UP), run_time=0.52)
        self.play(Transform(pencil, pen(p(1.45, -0.80), angle=1.12)), Create(blank), run_time=0.67)
        self.at("called assent", lead=0.35)
        self.play(FadeIn(assent), run_time=0.50)
        preferences = name("Preferences", p(0.64, 0.76), GOLD, 35)
        interests = name("Best interests", p(0.64, 0.76), GOLD, 35)
        self.at("their preferences", lead=0.40)
        self.play(swap(explanation, preferences, run_time=0.72))
        self.at("best interests", lead=0.25)
        self.play(swap(preferences, interests, run_time=0.78))
        legal_field = plate(3.96, 1.58, p(3.86, -0.77), VIOLET_PAPER)
        legal_label = name("Legal permission", p(3.86, -0.64), PURPLE, 31)
        legal_blank = ink((2.78, -1.24), (4.94, -1.24), PURPLE, 4)
        self.at("seeks permission from")
        self.play(FadeOut(interests), FadeOut(flap), FadeOut(pencil),
                  FadeIn(legal_field, shift=LEFT * 0.51), run_time=0.99)
        self.at("a legally authorized", lead=0.10)
        self.play(FadeIn(legal_label), Create(legal_blank), run_time=0.91)
        self.at("when the law permits")
        law = name("As law permits or requires", p(1.43, 2.69), PURPLE, 34)
        self.play(FadeIn(law), run_time=0.60)
        self.at("or requires it", lead=0.10)
        self.play(FadeOut(VGroup(law, person, assent_field, assent, blank, legal_field, legal_label, legal_blank)),
                  run_time=0.37)
        self.play(sheet.animate.scale(0.62).move_to(p(-2.65, -0.39)), run_time=0.65)
        self.finish()


class S07SafetyLimits(SpokenScene):
    def construct(self):
        table, file = desk(), folder(closed=False)
        folded = plate(4.30, 2.93, p(-2.65, -0.26), SLATE)
        choice = tab("Your choice", p(2.82, -0.57), GOLD)
        self.add(table, file, folded)
        self.at("ethical mental health care")
        self.remove(folded)
        self.play(Transform(file.cover, folder().cover), run_time=1.63)
        self.at("protects privacy", lead=0)
        self.play(file.cover[0].animate.set_fill(BLUE_PAPER), file.cover[2].animate.set_fill(TEXT), run_time=0.71)
        self.at("informed choice", lead=0.04)
        self.play(FadeIn(choice, shift=LEFT * 0.63), run_time=0.70)
        self.at("narrow legal limits", lead=0.07)
        gate_center = p(3.05, 0.65)
        gate = plate(5.65, 1.00, gate_center, VIOLET_PAPER)
        self.play(FadeOut(choice), GrowFromEdge(gate, LEFT), run_time=1.26)
        danger = name("Serious, immediate threat", gate_center, PURPLE, 32)
        self.at("serious immediate threat", lead=0.26)
        self.play(gate.animate.stretch_to_fit_width(6.05).set_fill("#413356"),
                  FadeIn(danger), run_time=0.85)
        may_share = name("May share", p(2.74, 1.77), PURPLE, 36)
        self.at("federal privacy rules")
        self.play(FadeIn(may_share), run_time=0.64)
        slip_center = p(3.05, -0.72)
        slip = plate(5.65, 1.24, slip_center, BLUE_CLOSED)
        necessary = name("Necessary information", slip_center, TEXT, 32)
        self.at("may allow", lead=0.07)
        self.play(GrowFromEdge(slip, LEFT), run_time=1.18)
        self.at("necessary information", lead=0.23)
        self.play(FadeIn(necessary), run_time=0.59)
        self.at("must genuinely believe", lead=0.07)
        self.play(FadeOut(danger), gate.animate.set_fill(VIOLET_PAPER), run_time=0.57)
        belief = name("Genuine belief in threat", gate_center, PURPLE, 32)
        self.play(FadeIn(belief), run_time=0.49)
        self.at("follow applicable law", lead=0.34)
        limits = name("Applicable law and ethics", gate_center, PURPLE, 32)
        self.play(swap(belief, limits, run_time=0.89), gate.animate.set_fill("#413356"))
        self.at("and ethics", lead=0)
        self.play(FadeOut(necessary), run_time=0.24)
        self.play(slip.animate.stretch(0.01, 0, about_edge=LEFT), FadeOut(VGroup(gate, limits, may_share)),
                  file.cover[0].animate.set_fill(BLUE_CLOSED), file.cover[2].animate.set_fill(BLUE), run_time=0.67)
        self.remove(slip)
        self.finish()


class S08StateLaw(SpokenScene):
    def construct(self):
        table, file = desk(), folder()
        law_tab = plate(5.72, 1.34, p(3.01, 1.27), LEGAL_FOCUS)
        folded_tab = plate(2.20, 0.65, p(1.59, 0.70), VIOLET_PAPER)
        duty = name("Duty to protect", p(3.35, 1.27), TEXT, 37)
        person = VGroup(
            Dot(p(2.85, 1.03), radius=0.40, color=GOLD),
            plate(1.40, 0.88, p(2.85, 0.12), GOLD, radius=0.32),
        ).set_z_index(1)
        self.add(table, file, person)
        self.at("an identifiable person", lead=0.20)
        self.play(GrowFromEdge(folded_tab, LEFT), run_time=0.78)
        self.at("state law shapes", lead=0.48)
        self.play(Transform(folded_tab, law_tab),
                  person.animate.scale(0.56).move_to(p(0.84, 1.27)), run_time=1.38)
        self.remove(folded_tab)
        self.add(law_tab)
        self.at("duty to protect", lead=0.14)
        self.play(FadeIn(duty), run_time=0.48)
        inset = plate(5.66, 1.86, p(3.01, -0.43), VIOLET_PAPER)
        safety = name("Reasonable safety steps", p(3.01, -0.43), size=31)
        self.at("taking reasonable steps", lead=0.28)
        self.play(GrowFromEdge(inset, UP), run_time=1.19)
        self.play(FadeIn(safety), run_time=0.42)
        required = name("Action required", p(3.01, -0.43), PURPLE, 38)
        allowed = name("Disclosure allowed", p(3.01, -0.43), PURPLE, 38)
        none = name("No duty", p(3.01, -0.43), PURPLE, 38)
        self.at("state law can require", lead=0.07)
        self.play(swap(safety, required, run_time=0.73), inset.animate.set_fill("#413356"))
        self.at("allow disclosure")
        self.play(swap(required, allowed, run_time=0.64), inset.animate.set_fill(RECESS))
        self.at("recognize no duty", lead=0.03)
        self.play(swap(allowed, none, run_time=0.67), inset.animate.set_fill(VIOLET_PAPER))
        reporting = name("Mandatory reporting", p(3.01, 1.27), TEXT, 37)
        self.at("in every state")
        self.play(FadeOut(VGroup(law_tab, duty, person), shift=RIGHT * 0.45),
                  FadeOut(VGroup(inset, none)), run_time=0.55)
        self.play(FadeIn(law_tab, shift=LEFT * 0.45), run_time=0.52)
        self.play(FadeIn(reporting), run_time=0.44)
        slot = ink((1.05, -2.10), (4.81, -2.10), PURPLE, 8)
        authority = name("State authorities", p(2.93, -2.53), PURPLE, 32)
        slip = plate(4.98, 0.87, p(2.93, -0.16), BLUE_PAPER)
        subject = name("Child abuse or neglect", p(2.93, -0.16), BLUE, 34)
        self.at("clinicians must report", lead=0.05)
        self.play(Create(slot), run_time=0.68)
        self.at("known or suspected", lead=0.1)
        self.play(FadeIn(slip, shift=LEFT * 0.37), run_time=0.71)
        self.at("child abuse or neglect", lead=0.25)
        self.play(FadeIn(subject), run_time=0.62)
        self.at("to state authorities", lead=0.42)
        self.play(FadeIn(authority), VGroup(slip, subject).animate.shift(DOWN * 1.18), run_time=1.57)
        self.finish()


class S09DoctorsAndPsychologists(SpokenScene):
    def construct(self):
        table, file = desk(), folder()
        frame = directory()
        self.add(table, file)
        self.at("with those rules clear")
        self.play(FadeOut(VGroup(table, file), shift=UP * 0.65),
                  FadeIn(frame, shift=UP * 0.80), run_time=1.75)
        psychiatrist = role("Psychiatrist")
        self.at("a psychiatrist", lead=0.25)
        self.play(FadeIn(psychiatrist), run_time=0.53)
        doctor = qualifier("Medical doctor")
        medical_panel = plate(5.35, 1.07, p(-2.08, 0.05), TEAL_PAPER)
        self.at("a medical doctor", lead=0.26)
        self.play(GrowFromEdge(medical_panel, LEFT), run_time=0.69)
        self.play(FadeIn(doctor), run_time=0.43)
        pad = prescription(p(3.35, -0.37)).scale(1.26)
        self.at("can prescribe medication", lead=0.35)
        self.play(FadeIn(pad, shift=LEFT * 0.53), run_time=1.22)
        training_panel = plate(5.90, 1.03, p(-1.30, -1.58), TEAL_PAPER)
        self.at("after medical school")
        self.play(GrowFromEdge(training_panel, UP), run_time=1.05)
        training = name("Supervised specialty training", p(-1.30, -1.58), TEAL, 31)
        self.at("supervised specialty training", lead=0.31)
        self.play(FadeIn(training), run_time=0.65)
        psychologist, doctorate, testing, talk, testing_label, therapy_label = psychologist_page()
        self.at("a clinical psychologist", lead=0.50)
        turn_page(self, frame, VGroup(psychiatrist, medical_panel, doctor, pad, training_panel, training), psychologist)
        self.at("a psychology doctorate", lead=0.16)
        self.play(FadeIn(doctorate), run_time=0.64)
        self.at("provides testing", lead=0.24)
        self.play(FadeIn(testing, shift=UP * 0.28), run_time=0.58)
        self.play(FadeIn(testing_label), run_time=0.31)
        self.at("and therapy", lead=0.04)
        self.play(FadeIn(talk, shift=UP * 0.28), FadeIn(therapy_label), run_time=0.69)
        exception = boxed_label("Limited prescribing exceptions", color=PURPLE, size=30, pad=0.16)
        exception.move_to(p(0.35, -2.09))
        self.at("a few states")
        self.play(FadeIn(exception, shift=LEFT * 0.71), run_time=0.80)
        self.at("let specially trained")
        self.play(exception.box.animate.set_fill(PURPLE, opacity=0.32), run_time=0.99)
        self.at("psychologists prescribe", lead=0)
        self.play(FadeOut(exception), run_time=1.20)
        self.finish()


class S10TherapyAndSupport(SpokenScene):
    def construct(self):
        frame = directory()
        psychologist, doctorate, testing, talk, testing_label, therapy_label = psychologist_page()
        self.add(frame, psychologist, doctorate, testing, testing_label, talk, therapy_label)
        social = name("Licensed clinical social worker", p(0.22, 1.67), TEAL, 37)
        counselor = name("Licensed professional counselor", p(0.22, 0.90), TEAL, 37)
        self.at("licensed clinical social workers")
        self.play(swap(VGroup(psychologist, doctorate, testing, testing_label), social, run_time=0.85))
        self.at("and licensed professional", lead=0.10)
        self.play(FadeIn(counselor), run_time=0.63)
        self.at("also offer therapy")
        self.play(talk.animate.scale(1.22).move_to(p(3.74, -0.39)), run_time=0.81)
        training_panel = plate(5.58, 2.34, p(-1.63, -0.64), TEAL_PAPER)
        degree = name("Master’s degree", p(-1.63, -0.16), size=35)
        supervision = name("Supervised training", p(-1.63, -1.02), size=35)
        self.at("both have master's", lead=0.35)
        self.play(GrowFromEdge(training_panel, UP), run_time=0.52)
        self.play(FadeIn(degree), run_time=0.42)
        self.at("and supervised training", lead=0.22)
        self.play(FadeIn(supervision), run_time=0.61)
        inactive_role = "#80939E"
        self.at("social workers can help", lead=0.30)
        self.play(FadeOut(VGroup(training_panel, degree, supervision, talk, therapy_label)),
                  counselor.animate.set_color(inactive_role), run_time=0.64)
        route = ink((-3.55, -0.48), (1.44, -0.48), TEAL, 7)
        house = VGroup(plate(1.72, 1.90, p(2.30, -0.52), "#31666A"),
                       ink((1.64, -1.39), (1.64, 0.25), TEAL, 4),
                       ink((1.64, 0.25), (2.96, 0.25), TEAL, 4),
                       ink((2.96, 0.25), (2.96, -1.39), TEAL, 4),
                       Dot(p(2.65, -0.52), radius=0.075, color=TEAL))
        housing = name("Housing support", p(2.30, -1.93), TEAL, 32)
        self.at("navigate services like", lead=0.19)
        self.play(Create(route), FadeIn(house), run_time=1.11)
        self.at("housing support", lead=0.08)
        self.play(FadeIn(housing), run_time=0.58)
        self.at("counselors can meet", lead=0.56)
        self.play(FadeOut(VGroup(route, house, housing)),
                  social.animate.set_color(inactive_role), counselor.animate.set_color(TEAL), run_time=0.62)
        individuals = tab("Individuals", p(-3.19, -0.41), TEAL)
        families = tab("Families", p(0.17, -0.41), TEAL)
        groups = tab("Groups", p(3.58, -0.41), TEAL)
        self.at("with individuals", lead=0.22)
        self.play(FadeIn(individuals, shift=DOWN * 0.20), run_time=0.62)
        self.at("families or groups", lead=0.20)
        self.play(FadeIn(families, shift=DOWN * 0.20), run_time=0.54)
        self.at("or groups", lead=0.05)
        self.play(FadeIn(groups, shift=DOWN * 0.20), run_time=0.56)
        support = name("Therapy and support", p(-1.49, -0.59), TEAL, 40)
        self.at("in the united states", lead=0.37)
        self.play(swap(VGroup(individuals, families, groups), support, run_time=0.72),
                  social.animate.set_color(TEAL))
        pad = prescription(p(4.00, -0.42))
        slash = ink((3.32, -1.11), (4.68, 0.05), PURPLE, 11)
        no_prescribing = name("No prescribing", p(4.00, -1.72), PURPLE, 30)
        blocked_prescription = VGroup(pad, slash, no_prescribing)
        self.at("prescribing medication", lead=1.10)
        self.play(FadeIn(blocked_prescription, shift=LEFT * 0.18), run_time=0.34)
        self.at("both roles", lead=-0.27)
        self.remove(frame, social, counselor, support, blocked_prescription)
        setting, leaf, person, arm, file = entry_after_hook()
        self.add(setting, person, arm, file)
        self.finish()


class S11End(EndCard):
    LINE = "Know your choices and privacy limits before sharing in therapy."
