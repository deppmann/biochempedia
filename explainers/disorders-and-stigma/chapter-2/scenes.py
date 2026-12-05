"""A consultation folder whose paper scenes connect diagnosis, survey evidence, and access to care."""

from bp_parts import *

# TEAL: case folder and survey pages. GOLD (amber): context and intake record.
# BLUE: shared clinical criteria. PLUM: judgments and reported social distance.
# TEXT (white): appointment and unused chair. GREY and warm greys: people and furniture.
PLUM = "#BE8CB5"
DARK_PLUM = "#4B3148"
DESK = BG
SHADOW = "#080B10"
FOLDER = "#236971"
FOLDER_EDGE = "#3FB8C0"
TEAL_PAPER = "#23474F"
AMBER_PAPER = "#634A31"
INK = "#18232E"
PAGE = "#2D3B48"
ARCHIVE = "#41372F"
MANUAL = "#274761"
SURVEY = "#273E49"
STUDENT_X = -3.37
DOOR_X = 3.21
STORY_X = -2.96
RESPONSE_X = 2.94
SAMPLE_YEARS = ("1996", "2006", "2018")
SAMPLE_X = (1.02, 2.96, 4.90)


def point(x, y):
    return np.array([x, y, 0.0])


def paper(w, h, x, y, fill=PAGE, edge=None, corner=0.15):
    return RoundedRectangle(width=w, height=h, corner_radius=corner, fill_color=fill,
                            fill_opacity=1, stroke_color=edge or fill,
                            stroke_width=1.7 if edge else 0).move_to(point(x, y))


def label(words, x, y, size=34, color=TEXT, font=FONT, width=5.0, weight=NORMAL):
    return fit_text(words, max_w=width, size=size, min_size=28, font=font,
                    weight=weight).move_to(point(x, y))


def consultation_desk():
    """Fixed overhead surface and open folder, shared by the entire paper sequence."""
    mat = paper(13.26, 7.04, 0, 0, DESK, corner=0.28)
    shadow = paper(12.36, 6.56, 0.03, -0.08, SHADOW, corner=0.25)
    tab = paper(1.53, 0.45, -4.83, 3.16, FOLDER)
    cover = paper(12.22, 6.38, 0, 0, FOLDER, corner=0.22)
    leaves = []
    for x in (-3.02, 3.02):
        left, right = x - 2.90, x + 2.90
        leaf = Polygon(point(left, -2.98), point(right, -2.98), point(right, 2.72),
                       point(right - 0.26, 2.98), point(left, 2.98),
                       fill_color=TEAL_PAPER, fill_opacity=1, stroke_width=0)
        fold = Polygon(point(right - 0.26, 2.98), point(right, 2.72),
                       point(right - 0.26, 2.72), fill_color=FOLDER_EDGE,
                       fill_opacity=0.52, stroke_width=0)
        leaves.append(VGroup(leaf, fold))
    return VGroup(mat, shadow, tab, cover, *leaves)


def card(words, x, y, color=TEXT, size=32, box=None):
    group = boxed_label(words, color, size, box=box, pad=0.20, min_size=28,
                        fill_opacity=0.18).move_to(point(x, y))
    group.label.set_color(TEXT)
    return group


def printed_rules(x, y, lengths, color="#738494", step=0.28):
    """Illegible rules on a schematic page, without made-up clinical or survey text."""
    return VGroup(*[
        paper(length, 0.050, x + length / 2, y - i * step, color, corner=0.024)
        for i, length in enumerate(lengths)
    ])


def portrait(x, y, scale=1.0, coat="#9AA8AC", skin="#B9ACA1", hair="#42464E"):
    """Neutral paper bust with a separately posed head."""
    shoulders = RoundedRectangle(width=1.76, height=1.39, corner_radius=0.47,
                                 fill_color=coat, fill_opacity=1, stroke_width=0)
    shoulders.move_to(point(0, -0.54))
    neck = paper(0.34, 0.43, 0, 0.10, skin, corner=0.11)
    face = Ellipse(width=0.95, height=1.13, fill_color=skin, fill_opacity=1,
                   stroke_width=0).move_to(point(0.06, 0.54))
    crown = ArcBetweenPoints(point(-0.36, 0.54), point(0.47, 0.82), angle=-2.32)
    crown.set_stroke(hair, width=12)
    eye = Dot(point(0.25, 0.56), radius=0.044, color="#2B2F36")
    profile = VGroup(face, crown, eye)
    group = VGroup(shoulders, neck, profile).scale(scale).move_to(point(x, y))
    group.head = profile
    return group


def appointment_student():
    body = portrait(STUDENT_X - 0.32, -1.33, 1.03, coat="#819198")
    elbow = point(STUDENT_X + 0.06, -1.89)
    hand = point(STUDENT_X + 0.92, -1.38)
    arm = Line(elbow, hand, stroke_width=15, color="#A9B3B5")
    slip = paper(0.64, 0.82, 0, 0, TEXT, corner=0.055)
    slip.add(printed_rules(-0.18, 0.14, (0.37, 0.28), "#626B74", step=0.16))
    slip.rotate(-0.16).move_to(hand + point(0.08, 0.27))
    g = VGroup(body, arm, slip)
    g.head, g.arm, g.slip = body.head, arm, slip
    return g


def chair(x, y, light=False):
    color = TEXT if light else "#9FABB1"
    back = paper(0.89, 0.74, x, y + 0.36, "#83939E" if light else "#475862", color)
    seat = paper(1.02, 0.53, x, y - 0.13, "#9DAAB1" if light else "#677882", color)
    legs = VGroup(
        Line(point(x - 0.37, y - 0.44), point(x - 0.48, y - 0.77), color=color, stroke_width=4),
        Line(point(x + 0.37, y - 0.44), point(x + 0.48, y - 0.77), color=color, stroke_width=4),
    )
    return VGroup(back, seat, legs)


def counseling_room(light=False):
    """The same open doorway, clinician, and free chair at every visit."""
    x = DOOR_X
    frame = paper(4.52, 5.23, x, -0.05, "#354752", "#74878F", corner=0.21)
    interior = paper(3.80, 3.86, x + 0.07, -0.46, "#26323C", corner=0.10)
    threshold = Line(point(x - 1.75, -2.33), point(x + 1.92, -2.33),
                     color="#8F9EA2", stroke_width=3.2)
    open_door = Polygon(point(x - 1.92, 1.49), point(x - 1.30, 1.17),
                        point(x - 1.30, -1.64), point(x - 1.92, -2.19),
                        fill_color="#64727A", fill_opacity=1, stroke_color="#94A1A6", stroke_width=2)
    clinician = portrait(x + 0.77, 0.12, 0.66, coat="#A1A8AA", skin="#A08E82")
    empty_chair = chair(x + 0.58, -1.35, light)
    name = label("Counseling", x, 1.91, 34, width=3.85, weight=BOLD)
    group = VGroup(frame, interior, open_door, threshold, clinician, empty_chair, name)
    group.chair, group.name = empty_chair, name
    return group


def peers():
    return VGroup(
        portrait(-5.13, 1.49, 0.60, coat="#858489", skin="#9B8E86"),
        portrait(-4.31, 1.80, 0.65, coat="#A0A0A0", skin="#B4A092"),
        portrait(-3.53, 1.49, 0.59, coat="#747882", skin="#A49080"),
    )


def judgment(x, y):
    return paper(3.04, 1.27, x, y, "#87637D", PLUM)


def public_stigma():
    barrier = judgment(-1.60, 0.45).stretch_to_fit_width(2.40)
    name = label("Public stigma", *barrier.get_center()[:2], 31, weight=BOLD, width=2.04)
    return barrier, name


def thought(x=-3.29, y=1.35):
    shell = paper(4.35, 1.94, x, y, "#4E435C", "#81738B", corner=0.57)
    tail = VGroup(Dot(point(x - 0.47, y - 1.19), radius=0.13, color="#81738B"),
                  Dot(point(x - 0.60, y - 1.50), radius=0.073, color="#81738B"))
    return VGroup(shell, tail)


def lower_page(mob, height=0.10):
    """Fold an unlabelled page towards its lower hinge."""
    return mob.animate.stretch_to_fit_height(height, about_edge=DOWN)


def assessment_page():
    sheet = paper(4.84, 5.06, STORY_X, 0, PAGE, "#657781")
    head = label("Assessment", STORY_X, 1.78, 40, font=TITLE_FONT, width=4.2)
    rules = printed_rules(-4.83, 0.97, (2.95, 3.55, 2.50, 3.35), step=0.37)
    slot = paper(3.87, 0.96, STORY_X, -1.48, "#232E38", "#667681")
    return VGroup(sheet, head, rules, slot)


def decision_sheet(x, y=-0.36):
    sheet = paper(4.73, 4.27, x, y, MANUAL, "#426B86")
    rules = printed_rules(x - 1.73, y + 0.59, (2.68, 3.39, 2.91), "#6794AC", step=0.36)
    field = paper(3.46, 0.81, x, y - 1.12, "#1D3242", BLUE)
    g = VGroup(sheet, rules, field)
    g.field = field
    return g


def reliability_heading():
    title = label("Diagnostic reliability", 0, 2.39, 38, font=TITLE_FONT, width=8.0)
    backing = paper(title.width + 0.48, 0.69, 0, 2.39, MANUAL, "#426B86")
    return VGroup(backing, title)


def archives():
    left = paper(5.22, 4.48, STORY_X, 0.19, PAGE, "#6F808D")
    right = paper(5.22, 4.48, RESPONSE_X, 0.19, AMBER_PAPER, "#846D48")
    article = label("1973 article", STORY_X, 1.60, 41, font=TITLE_FONT, width=4.5)
    record = label("Hospital intake record", RESPONSE_X, 1.60, 36, GOLD, TITLE_FONT, width=4.55)
    print_left = printed_rules(-4.99, 0.73, (3.60, 3.95, 2.61, 3.72))
    print_right = printed_rules(0.91, 0.73, (3.48, 3.84, 2.71, 3.68), "#8C795C")
    voice = card("Brief voice complaint", STORY_X, -1.00, size=33)
    distress = card("More severe distress", RESPONSE_X, -1.00, color=GOLD, size=33)
    distress.box.set_fill("#453729", opacity=1)
    distress.label.set_color("#FFE1A4")
    return left, right, article, record, print_left, print_right, voice, distress


def story_page(heading="Vignette"):
    page = paper(5.37, 5.16, STORY_X, 0, SURVEY, "#567780")
    inset = paper(2.75, 2.60, STORY_X, -0.09, "#3D515C", corner=0.40)
    face = portrait(STORY_X, -0.11, 0.94, coat="#879FA5", skin="#B5A297")
    rules = printed_rules(-4.75, -1.69, (3.52, 2.67), "#6D8992")
    title = label(heading, STORY_X, 1.91, 38, font=TITLE_FONT, width=4.77)
    return VGroup(page, inset, face, rules), title


def response_slip():
    page = paper(4.55, 2.23, RESPONSE_X, 0.03, "#4A6071", "#8498A2")
    lines = printed_rules(1.14, -0.44, (3.46, 1.90), "#728792")
    answer = label("I would socialize", RESPONSE_X, 0.41, 36, width=3.97)
    return VGroup(page, lines), answer


def survey_question():
    question = question_card("What did the survey measure?", size=34, color=INK, max_w=4.70)
    backing = paper(5.25, 1.12, RESPONSE_X, -1.94, "#B99056", GOLD)
    question.move_to(backing)
    group = VGroup(backing, question)
    group.backing, group.prompt = backing, question
    return group


def predict_world():
    story, title = story_page()
    story[1].set_fill("#48616C")
    slip, answer = response_slip()
    return VGroup(consultation_desk(), story, title, slip, answer, survey_question())


def survey_pack(x, year, index):
    """Distinct silhouettes stand for separate samples, without showing sample sizes."""
    y = -0.33
    under = paper(1.53, 2.80, x + 0.11, y - 0.10, "#334C58", "#547383")
    face = paper(1.53, 2.80, x, y, "#395667", "#7CA2AC")
    a, b, c = [
        ("#D3CBC2", "#A7B5BE", "#8E9598"),
        ("#8A9AA2", "#C7BAB1", "#ADB8AD"),
        ("#D4D0C8", "#9994AA", "#A7AAAD"),
    ][index]
    icons = VGroup(
        portrait(x - 0.25, y + 0.40, 0.32, coat=b, skin=a),
        portrait(x + 0.27, y + 0.20, 0.31, coat=c, skin=b),
        portrait(x - 0.07, y - 0.43, 0.36, coat=a, skin=c),
    )
    year_tab = card(year, x, 1.39, BLUE, size=30, box=(1.40, 0.68))
    return VGroup(under, face, icons), year_tab


def survey_sample():
    packs = [survey_pack(x, year, i) for i, (x, year) in enumerate(zip(SAMPLE_X, SAMPLE_YEARS))]
    title = label("U.S. adult samples", RESPONSE_X, 2.42, 36, font=TITLE_FONT, width=5.38)
    return packs, title


def change_page():
    return paper(5.39, 4.43, RESPONSE_X, -0.05, DARK_PLUM)


def change_result(x=RESPONSE_X, y=0.12):
    result = card("−16.7 percentage points", x, y, PLUM, size=30)
    result.box.set_fill("#352B45", opacity=1)
    return result


class S00Hook(SpokenScene):
    def construct(self):
        student = appointment_student().shift(LEFT * 1.47)
        room = counseling_room()
        self.add(consultation_desk(), room, student)

        self.at("a diagnosis draws")
        self.play(student.animate.shift(RIGHT * 0.67), run_time=3.15, rate_func=linear)
        self.at("why might a student")
        self.play(student.animate.shift(RIGHT * 0.29), run_time=1.55,
                  rate_func=rate_functions.ease_out_cubic)

        assessment = card("Assessment", -3.95, 1.87, size=32, box=(2.84, 1.40))
        assessment.box.set_fill("#526577", opacity=1)
        care = card("Care", -0.96, 1.87, TEAL, size=32, box=(1.78, 1.40))
        care.box.set_fill("#4C7884", opacity=1)
        link = Arrow(assessment.get_right() + RIGHT * 0.13, care.get_left() + LEFT * 0.13,
                     color=TEAL, buff=0, stroke_width=3.2, max_tip_length_to_length_ratio=0.35)
        self.at("a clear diagnosis")
        self.play(FadeIn(assessment.box, shift=UP * 0.55), run_time=1.20)
        self.play(FadeIn(assessment.label), run_time=0.45)
        self.at("match people with care")
        self.play(GrowArrow(link), run_time=0.55)
        self.play(FadeIn(care.box, shift=RIGHT * 0.36), run_time=1.04)
        self.play(FadeIn(care.label), run_time=0.46)

        self.at("the student has")
        self.play(FadeOut(VGroup(assessment, link, care), shift=DOWN * 0.46), run_time=1.05)
        self.play(student.slip.animate.rotate(-0.16, about_point=student.arm.get_end()), run_time=0.82)
        self.at("slows down outside")
        self.play(student.animate.shift(RIGHT * 0.51), run_time=2.22, rate_func=rate_functions.ease_out_cubic)
        student.slip.rotate(0.16, about_point=student.arm.get_end())
        self.finish()


class S01Title(TitleCard):
    LESSON = "Understanding Psychological Disorders and Stigma"
    TITLE = "Diagnosis, Stigma, and Care"

    def construct(self):
        self.add(consultation_desk())
        room = counseling_room()
        room.remove(room.name)
        room.stretch_to_fit_height(1.36, about_edge=DOWN)
        self.add(room)
        lesson = label(self.LESSON, 0, 0.82, 29, width=10.65)
        title = label(self.TITLE, 0, -0.11, 55, font=TITLE_FONT, width=11.2)
        self.play(lower_page(room, height=0.45), FadeIn(lesson), FadeIn(title, shift=UP * 0.16),
                  run_time=0.92)
        self.wait(max(0.07, self.narration_s - self.elapsed()))


class S02Reliability(SpokenScene):
    def construct(self):
        page = assessment_page()
        blank_tab = paper(3.53, 0.69, STORY_X, -1.48, "#416B77", TEAL)
        name = label("Diagnostic label", STORY_X, -1.48, 33, width=3.07)
        manual = paper(4.53, 4.51, RESPONSE_X, -0.01, MANUAL, "#507996")
        blue_rules = printed_rules(1.30, 0.37, (2.83, 3.28, 2.58, 3.04), "#6194AD", step=0.36)
        manual_name = label("Shared rules", RESPONSE_X, 1.48, 39, BLUE, TITLE_FONT, width=3.85)
        left, right = decision_sheet(-2.73), decision_sheet(2.73)
        verdict = reliability_heading()

        self.add(consultation_desk(), page)
        self.at("a diagnostic label")
        self.play(FadeIn(blank_tab, shift=RIGHT * 0.51), run_time=0.67)
        self.play(FadeIn(name), run_time=0.56)
        self.at("clinician identifies")
        self.play(FadeIn(manual, shift=UP * 1.08), run_time=1.25)

        self.at("shared rules")
        self.play(FadeIn(manual_name), FadeIn(blue_rules, shift=DOWN * 0.27), run_time=1.12)
        self.play(FadeOut(VGroup(page, blank_tab, name), shift=DOWN * 0.48), run_time=0.78)
        self.at("compare their decisions")
        self.play(FadeOut(VGroup(manual_name, blue_rules)), run_time=0.28)
        self.play(ReplacementTransform(manual, right[0]), FadeIn(right[1:], shift=LEFT * 0.36),
                  FadeIn(left, shift=RIGHT * 2.36),
                  run_time=1.68)
        self.at("diagnostic reliability measures")
        self.play(FadeIn(verdict), run_time=0.78)

        self.at("how consistently")
        self.play(left.animate.shift(RIGHT * 0.25), right.animate.shift(LEFT * 0.25), run_time=0.70)
        self.at("matching decisions")
        self.play(left.field.animate.set_fill("#365B73"), right.field.animate.set_fill("#365B73"),
                  run_time=1.60)
        self.finish()


class S03RecordAndReport(SpokenScene):
    def construct(self):
        left, right = decision_sheet(-2.48), decision_sheet(2.48)
        left.field.set_fill("#365B73")
        right.field.set_fill("#365B73")
        old_title = reliability_heading()
        article, record, article_name, record_name, article_print, record_print, voice, distress = archives()
        folded_article = article.copy().set_fill("#526577").stretch_to_fit_height(1.10, about_edge=UP)
        record.set_fill(ARCHIVE)
        self.add(consultation_desk(), left, right, old_title)

        self.at("claims about diagnosis")
        self.play(FadeOut(old_title), FadeOut(left, shift=LEFT * 0.71),
                  FadeOut(right, shift=RIGHT * 0.71), run_time=1.20)
        self.at("also depend on")
        self.play(FadeIn(folded_article, shift=DOWN * 1.15), run_time=1.25)
        self.at("in 1973")
        self.play(folded_article.animate.stretch_to_fit_height(2.47, about_edge=UP),
                  run_time=0.94)
        self.play(FadeIn(article_name, shift=UP * 0.15), run_time=0.57)
        self.at("reported that healthy")
        self.play(ReplacementTransform(folded_article, article),
                  FadeIn(article_print, shift=DOWN * 0.81), run_time=2.53)
        self.at("gained admission to")
        self.play(FadeIn(record, shift=DOWN * 1.23), run_time=1.95)

        self.at("his article described")
        self.play(FadeIn(voice.box, shift=UP * 0.54), run_time=1.44)
        self.at("briefly hearing a voice")
        self.play(FadeIn(voice.label), run_time=0.61)
        self.at("his hospital record")
        self.play(FadeIn(record_name), FadeIn(record_print, shift=DOWN * 0.35), run_time=1.05)
        self.play(FadeIn(distress.box, shift=UP * 0.46), run_time=0.74)
        self.at("more severe distress")
        self.play(FadeIn(distress.label), record.animate.set_fill(AMBER_PAPER), run_time=1.08)
        self.finish()


class S04PublicStigma(SpokenScene):
    def construct(self):
        article, record, article_name, record_name, article_print, record_print, voice, distress = archives()
        room = counseling_room()
        student = appointment_student()
        witnesses = peers()
        barrier, public = public_stigma()
        resting_point = barrier.get_center()
        barrier.shift(UP * 1.10)
        honesty = label("Research honesty", STORY_X, -2.49, 38, weight=BOLD).set_color(WHITE)
        self.add(consultation_desk(), article, record, article_name, record_name,
                 article_print, record_print, voice, distress)

        self.at("the report is a caution")
        self.play(FadeIn(honesty), run_time=0.80)
        self.at("research honesty")
        self.play(article.animate.set_fill("#455767"), record.animate.set_fill("#685236"), run_time=1.08)
        self.at("proof that diagnosis fails")
        self.play(FadeOut(VGroup(article_name, record_name, article_print, record_print, voice, distress)),
                  run_time=0.71)
        self.play(lower_page(article), lower_page(record), FadeOut(honesty), run_time=1.00)
        self.remove(article, record)

        self.at("what people believe")
        self.play(FadeIn(room, shift=DOWN * 0.64), run_time=1.23)
        self.play(FadeIn(student, shift=RIGHT * 0.57), run_time=0.88)
        self.play(FadeIn(witnesses, shift=DOWN * 0.50), run_time=0.92)
        self.at("a diagnosis can guide")
        room_edge = room[0]
        self.play(room_edge.animate.set_stroke(TEAL, width=2.6), run_time=1.25)
        self.at("stigma can keep people")
        self.play(FadeIn(barrier, shift=DOWN * 0.23), run_time=0.63)
        self.play(barrier.animate.move_to(resting_point).rotate(-0.10), run_time=1.79)

        self.at("negative stereotypes")
        kinds = ["Stereotypes", "Prejudice", "Unfair treatment"]
        notes = [label(word, *resting_point[:2], 30, width=2.04) for word in kinds]
        self.play(barrier.animate.rotate(0.10).stretch_to_fit_height(1.71), FadeIn(notes[0]), run_time=0.92)
        self.at("prejudice and unfair")
        self.play(swap(notes[0], notes[1]), run_time=0.63)
        self.at("unfair treatment")
        self.play(FadeOut(notes[1]), run_time=0.23)
        self.play(barrier.animate.stretch_to_fit_height(0.19), run_time=0.37)
        self.play(barrier.animate.stretch_to_fit_height(1.71), run_time=0.56)
        self.play(FadeIn(notes[2]), run_time=0.40)
        self.at("public stigma")
        self.play(swap(notes[2], public), barrier.animate.stretch_to_fit_height(1.27),
                  run_time=1.10)
        self.finish()


class S05SelfStigma(SpokenScene):
    def construct(self):
        student = appointment_student()
        room = counseling_room()
        room[0].set_stroke(TEAL, width=2.6)
        witnesses, bubble = peers(), thought()
        barrier, name = public_stigma()
        name.set_z_index(3)
        self.add(consultation_desk(), room, student, witnesses, barrier, name)
        bubble.set_z_index(1)
        barrier.set_z_index(2)

        self.at("that judgment can turn")
        self.play(FadeOut(name), FadeOut(witnesses, shift=LEFT * 0.62), run_time=0.74)
        self.play(FadeIn(bubble, shift=UP * 0.30), run_time=0.82)
        self.play(barrier.animate.rotate(0.13).move_to(point(-1.43, 0.98)), run_time=1.15)
        self.at("when people take")
        self.play(barrier.animate.rotate(-0.13).stretch_to_fit_width(3.04).move_to(point(-3.29, 1.35)),
                  run_time=2.19)

        self.at("apply it to themselves")
        self.play(barrier.animate.stretch_to_fit_height(0.16), run_time=0.49)
        self.play(barrier.animate.stretch_to_fit_height(1.27), run_time=0.49)
        internal = label("Self-stigma", -3.29, 1.35, 34, width=2.54, weight=BOLD).set_z_index(3)
        self.at("that's self")
        self.play(FadeIn(internal), run_time=0.58)
        self.at("a student hears")
        quote = label("“Therapy means\nweakness”", -3.29, 1.35, 31,
                      width=2.86, weight=BOLD).set_z_index(3)
        self.play(FadeOut(internal), run_time=0.30)
        self.play(barrier.animate.stretch_to_fit_width(3.63).stretch_to_fit_height(1.52)
                  .set_fill(DARK_PLUM), run_time=0.90)
        forearm = VGroup(student.arm, student.slip)
        elbow = student.arm.get_start()
        self.play(FadeIn(quote),
                  student.head.animate.rotate(-0.39).shift(DOWN * 0.26 + RIGHT * 0.23),
                  Rotate(forearm, -0.16, about_point=elbow),
                  run_time=1.78)
        self.at("if they believe it")
        self.play(Rotate(forearm, -0.16, about_point=elbow), run_time=1.58)
        self.at("may feel ashamed")
        self.play(Transform(room.chair, chair(DOOR_X + 0.58, -1.35, light=True)), run_time=1.25)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        room = counseling_room(light=True)
        room[0].set_stroke(TEAL, width=2.6)
        student = appointment_student()
        student.head.rotate(-0.39).shift(DOWN * 0.26 + RIGHT * 0.23)
        VGroup(student.arm, student.slip).rotate(-0.32, about_point=student.arm.get_start())
        bubble, barrier = thought(), judgment(-3.29, 1.35)
        barrier.stretch_to_fit_width(3.63).stretch_to_fit_height(1.52).set_fill(DARK_PLUM)
        stigma = label("“Therapy means\nweakness”", -3.29, 1.35, 31, width=2.86, weight=BOLD)
        story, title = story_page()
        printed_person = story[2]
        story.remove(printed_person)
        slip, response = response_slip()
        slip[0].set_fill("#334450")
        question = survey_question()
        self.add(consultation_desk(), room, student, bubble, barrier, stigma)

        self.at("to measure public attitudes")
        self.play(FadeOut(room.name), FadeOut(VGroup(student, bubble, barrier, stigma)), run_time=0.76)
        room.remove(room.name)
        self.play(lower_page(room), run_time=1.11)
        self.remove(room)
        self.at("researchers asked adults")
        self.play(FadeIn(story, shift=UP * 0.92), run_time=1.61)
        self.at("called a vignette")
        self.play(FadeIn(title, shift=UP * 0.18), run_time=0.68)

        self.at("each story described")
        self.play(FadeIn(printed_person, shift=UP * 0.53),
                  story[1].animate.set_fill("#48616C"), run_time=1.82)
        self.at("respondents answered questions")
        self.play(FadeIn(slip, shift=LEFT * 0.96), run_time=1.79)
        self.at("if someone says")
        self.play(FadeIn(response, shift=UP * 0.14),
                  slip[0].animate.set_fill("#4A6071"), run_time=1.26)
        self.at("what has the survey")
        self.play(FadeIn(question, shift=UP * 0.71, rate_func=linear),
                  run_time=self.narration_s + 0.36 - self.elapsed())
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(predict_world())
        self.wait(float(os.environ["KX_DURATION"]))


class S08SurveyReveal(SpokenScene):
    def construct(self):
        story, title = story_page()
        story[1].set_fill("#48616C")
        slip, response = response_slip()
        question = survey_question()
        reported = card("Reported attitude", RESPONSE_X, -1.52, TEAL, size=33)
        caution = label("Actual behavior may differ", RESPONSE_X, -2.30, 32, width=5.28).set_color(WHITE)
        packs, samples = survey_sample()
        self.add(consultation_desk(), story, title, slip, response, question)

        self.at("it measured what")
        self.play(FadeOut(question, shift=DOWN * 0.26), run_time=0.28)
        slip.generate_target()
        slip.target.shift(UP * 0.12)
        slip.target[0].set_fill("#365160")
        self.play(FadeIn(reported, shift=UP * 0.12),
                  MoveToTarget(slip), response.animate.shift(UP * 0.12), run_time=1.16)
        self.at("their actual behavior", lead=0.42)
        self.play(FadeIn(caution), run_time=0.38)
        self.play(slip[0].animate.set_stroke(TEAL, width=2.4), run_time=0.82)

        self.at("the researchers surveyed")
        self.play(FadeOut(VGroup(reported, caution, slip, response), shift=DOWN * 0.44),
                  run_time=0.92)
        self.at("fresh national sample")
        self.play(LaggedStart(*[FadeIn(pack, shift=DOWN * 0.86) for pack, _ in packs],
                              lag_ratio=0.32), run_time=1.83)
        self.at("united states adults")
        self.play(FadeIn(samples), run_time=0.88)
        self.at("comparing those samples")
        self.play(LaggedStart(*[FadeIn(tab, shift=DOWN * 0.17) for _, tab in packs],
                              lag_ratio=0.70), run_time=2.98)
        self.finish()


class S09ReadingChange(SpokenScene):
    def construct(self):
        story, story_title = story_page()
        story[1].set_fill("#48616C")
        packs, samples = survey_sample()
        panel = change_page()
        heading = label("Unwilling to socialize", RESPONSE_X, 1.55, 35, PLUM, TITLE_FONT, width=4.9)
        depression = story_page("Major depression vignette")[1]
        earlier = label("Earlier %", 4.27, 0.07, 34, width=2.10)
        later = label("Later %", 1.65, 0.07, 34, width=1.85)
        minus = label("−", 2.95, 0.07, 36, PLUM)
        result = change_result()
        tab_2006, tab_2018 = packs[1][1], packs[2][1]
        staging_y, term_y = -1.72, -0.78
        earlier_staging_x, later_staging_x = 3.05, 4.72
        self.add(consultation_desk(), story, story_title, samples,
                 *(pack for pack, _ in packs), *(tab for _, tab in packs))

        self.at("subtract the earlier percentage")
        self.play(FadeOut(samples), FadeOut(packs[0][1]),
                  *(FadeOut(pack, shift=DOWN * 0.43) for pack, _ in packs), run_time=0.47)
        tab_2006.set_z_index(2)
        tab_2018.set_z_index(2)
        self.play(tab_2006.animate.move_to(point(earlier_staging_x, staging_y)),
                  tab_2018.animate.move_to(point(later_staging_x, staging_y)),
                  FadeIn(panel, shift=UP * 0.33), run_time=0.77)
        self.play(FadeIn(earlier, shift=LEFT * 0.25), run_time=0.42)
        self.at("from the later one")
        self.play(FadeIn(later, shift=RIGHT * 0.26), FadeIn(minus), run_time=1.08)
        self.at("change in percentage points")
        self.play(panel.animate.set_fill("#3E324A"), run_time=0.92)

        self.at("take unwillingness")
        self.play(FadeIn(heading), panel.animate.set_fill("#534164"), run_time=1.12)
        self.at("the depression story")
        self.play(swap(story_title, depression), story[0].animate.set_fill("#47616D"),
                  run_time=1.37)

        self.at("2006 percentage")
        self.play(tab_2006.animate.move_to(point(earlier_staging_x, term_y)), run_time=0.78)
        self.play(tab_2006.animate.move_to(point(earlier.get_x(), term_y)), run_time=0.82)
        self.at("2018 percentage")
        self.play(tab_2018.animate.move_to(point(later.get_x(), staging_y)), run_time=1.33)
        self.play(tab_2018.animate.move_to(point(later.get_x(), term_y)), run_time=0.90)

        self.at("minus 16 .7 points")
        terms = VGroup(later, minus, earlier, tab_2006, tab_2018)
        self.play(FadeOut(terms, shift=DOWN * 0.34), run_time=0.53)
        self.play(FadeIn(result.box, shift=UP * 0.23), run_time=0.45)
        self.play(FadeIn(result.label), run_time=0.68)
        self.finish()


class S10EvidenceScope(SpokenScene):
    def construct(self):
        story, title = story_page("Major depression vignette")
        story[0].set_fill("#47616D")
        story[1].set_fill("#48616C")
        panel = change_page().set_fill("#534164")
        metric = label("Unwilling to socialize", RESPONSE_X, 1.55, 35, PLUM, TITLE_FONT, width=4.9)
        result = change_result()
        self.add(consultation_desk(), story, title, panel, metric, result)

        self.at("a smaller share")
        self.play(FadeOut(story[3]), FadeOut(metric), FadeOut(result.label),
                  FadeOut(panel, shift=DOWN * 0.41), run_time=0.92)
        self.play(result.box.animate.move_to(point(STORY_X, -1.97)), run_time=1.77)
        self.play(FadeIn(result.label.move_to(result.box)), run_time=0.36)

        question_a = card("Would you socialize?", RESPONSE_X, 0.91, BLUE, size=34, box=(4.65, 1.33))
        question_b = card("Would you socialize?", RESPONSE_X, -0.88, BLUE, size=34, box=(4.65, 1.33))
        reword = label("Would you hang out?", RESPONSE_X, -0.88, 34, BLUE, width=4.19)
        self.at("a school tracking")
        self.play(FadeIn(question_a, shift=UP * 0.48), run_time=1.06)
        self.at("the same question")
        self.play(FadeIn(question_b, shift=UP * 0.48), run_time=1.04)
        self.at("changing the wording")
        self.play(FadeOut(question_b.label), run_time=0.22)
        self.play(question_b.box.animate.stretch_to_fit_height(0.17), run_time=0.39)
        self.play(question_b.box.animate.stretch_to_fit_height(1.33), run_time=0.41)
        self.play(FadeIn(reword), run_time=0.52)
        self.at("answers")
        self.play(FadeOut(VGroup(question_a, question_b.box, reword), shift=DOWN * 0.63),
                  run_time=1.02)

        why = label("Cause of the change?", RESPONSE_X, 0.22, 35,
                    font=TITLE_FONT, width=4.30).set_color(WHITE)
        flap = paper(why.width + 0.54, why.height + 0.48, RESPONSE_X, 0.22, PAGE, "#798B95")
        self.at("explaining why attitudes shifted")
        self.play(FadeIn(flap, shift=UP * 0.40), run_time=0.65)
        self.play(FadeIn(why), run_time=0.35)
        self.at("other evidence")
        self.play(flap.animate.set_fill("#34434E"), run_time=0.90)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        room = counseling_room(light=True)
        student = appointment_student()
        witnesses = peers()
        barrier = judgment(-2.67, 1.09)
        bubble = thought().set_z_index(1)
        barrier.set_z_index(2)
        self.add(consultation_desk(), student)

        self.at("the appointment slip")
        self.play(FadeIn(room, shift=DOWN * 0.60), run_time=1.16)
        self.play(student.slip.animate.rotate(0.14, about_point=student.arm.get_end()), run_time=1.04)
        self.at("if they expect judgment")
        self.play(FadeIn(witnesses), FadeIn(barrier, shift=DOWN * 0.30), run_time=0.57)
        self.play(barrier.animate.move_to(point(-1.56, 0.67)).rotate(-0.19), run_time=0.83)
        self.at("judge themselves")
        self.play(FadeOut(witnesses, shift=LEFT * 0.45), FadeIn(bubble), run_time=0.66)
        self.play(barrier.animate.rotate(0.19).move_to(point(-3.29, 1.35)), run_time=1.19)

        self.at("harder to go through")
        pivot = student.arm.get_start()
        self.play(Rotate(VGroup(student.arm, student.slip), 0.34, about_point=pivot),
                  Rotate(student.head, -0.23), run_time=1.89)
        self.at("helpful care can be available")
        self.play(room[0].animate.set_stroke(TEAL, width=2.6),
                  room[1].animate.set_fill("#36505D"), run_time=1.47)
        self.at("go unused when stigma")
        stigma = label("Stigma", -3.29, 1.35, 35, weight=BOLD).set_z_index(3)
        self.play(FadeIn(stigma), barrier.animate.set_fill(DARK_PLUM), run_time=1.20)
        self.finish()


class S12End(EndCard):
    LINE = "Stigma can keep people from the care a diagnosis helps guide."
