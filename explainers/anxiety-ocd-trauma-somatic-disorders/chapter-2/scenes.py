"""A clinic door unfolds into the ledger used to compare three denominators."""

from bp_parts import *
from bp_style import EndCard

# Chapter palette: amber = cue or exposure, coral = alarm or symptom severity,
# blue = action or case counting, teal = safety or support, ivory = the case panel.
AMBER = GOLD
CORAL = RED
IVORY = "#EFE6D5"
WOOD = "#3B3834"

PANEL_WIDTH = 11.80
PANEL_HEIGHT = 5.38
PANEL_Y = 0.12
NUMERATOR = np.array([-2.65, 0.97, 0])
DENOMINATOR = np.array([-2.65, -1.24, 0])
RESULT = np.array([3.40, -0.14, 0])
CRASH = np.array([-4.34, 0.33, 0])
PREDICT_CRASH = np.array([-4.87, 1.34, 0])
DOOR_CENTER = np.array([-2.69, PANEL_Y, 0])
OUTSIDE = np.array([3.16, -0.36, 0])
INSIDE = np.array([-2.69, -0.43, 0])
NOTE_Y = 2.18

SOCIAL_ANXIETY_PREVALENCE = 0.068
SERIOUS_CASE_SHARE = 0.299
CRASH_RISK = 0.026
MEAN_TRAUMA_RISK = 0.040
PER_THOUSAND = 1_000


def panel(width=PANEL_WIDTH, at=(0, PANEL_Y, 0), height=PANEL_HEIGHT):
    """The same ivory-edged case panel serves as door and survey ledger."""
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.22, stroke_color=IVORY,
        stroke_width=3, fill_color=WOOD, fill_opacity=1,
    ).move_to(at).set_z_index(-2)


def tile(width, height, color=IVORY, at=ORIGIN, opacity=0.13):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.16, stroke_color=color,
        stroke_width=2.6, fill_color=color, fill_opacity=opacity,
    ).move_to(at)


def heading(text, size=34, color=IVORY, x=0, y=NOTE_Y):
    return T(text, size, color, weight=BOLD).move_to([x, y, 0])


def note(text):
    return scope_tag(text, size=28, color=IVORY)


def person_icon(at=ORIGIN, color=BLUE):
    head = Dot([0, 0.24, 0], radius=0.18, color=color)
    shoulders = RoundedRectangle(
        width=0.70, height=0.43, corner_radius=0.20, stroke_width=0,
        fill_color=color, fill_opacity=1,
    ).move_to([0, -0.18, 0])
    return VGroup(head, shoulders).move_to(at)


def solid(width, height, color, at=ORIGIN, corner_radius=0.07):
    return RoundedRectangle(
        width=width, height=height, corner_radius=corner_radius, stroke_width=0,
        fill_color=color, fill_opacity=1,
    ).move_to(at)


def person_card(at, ribbon=0):
    card = tile(3.2, 1.69, BLUE, opacity=0.23)
    icon = person_icon([-0.94 if ribbon else 0, 0, 0])
    picture = VGroup(card, icon)
    if ribbon:
        picture.add(solid(ribbon, 0.28, CORAL, [0.03 + ribbon / 2, 0, 0]))
    return picture.move_to(at)


def clinic():
    """Return the clinic door, nameplate, and turning lock in their opening positions."""
    door = panel(4.95, DOOR_CENTER)
    nameplate = boxed_label("Clinic", IVORY, size=34, pad=0.22).move_to([-2.69, 1.85, 0])
    at = np.array([-1.00, 0.79, 0])
    barrel = Circle(radius=0.34, color=AMBER, stroke_width=3, fill_color=AMBER, fill_opacity=0.26)
    key = VGroup(Dot([0, 0.05, 0], radius=0.068, color=AMBER),
                 solid(0.07, 0.25, AMBER, [0, -0.065, 0], corner_radius=0.03))
    return door, nameplate, VGroup(barrel, key).move_to(at)


def fold_open(board):
    """Swing the hinge towards the tabletop, then present the wide ledger face."""
    edge = panel(0.62, [-4.48, PANEL_Y, 0])
    return Succession(Transform(board, edge, run_time=0.48),
                      Transform(board, panel(), run_time=1.26))


def fold_closed(board):
    edge = panel(0.62, [-4.48, PANEL_Y, 0])
    door, _, _ = clinic()
    return Succession(Transform(board, edge, run_time=0.50),
                      Transform(board, door, run_time=0.87))


def interview_cards():
    return person_card([-2.65, 0.10, 0], 1.47), person_card([2.65, 0.10, 0], 0.53)


def case_tally(at):
    return VGroup(
        tile(3.32, 1.15, BLUE, opacity=0.22),
        person_icon([-0.79, 0, 0]),
        *(solid(1.12, 0.11, BLUE, [0.54, y, 0], corner_radius=0.05)
          for y in (-0.27, 0, 0.27)),
    ).move_to(at)


def fraction_slots(top_color, bottom_color):
    top = tile(4.96, 1.46, top_color, NUMERATOR)
    bottom = tile(4.96, 1.46, bottom_color, DENOMINATOR)
    rule = Line([-4.98, -0.14, 0], [-0.32, -0.14, 0], color=IVORY, stroke_width=4)
    return top, bottom, rule


def slot_label(text, at, color=IVORY, size=36):
    return heading(text, size=size, color=color, x=at[0], y=at[1])


def rate_result(text, color=BLUE):
    return T(text, 56, color, weight=BOLD).move_to(RESULT)


def equals_sign():
    return T("=", 42, IVORY).move_to([0.79, RESULT[1], 0])


def prevalence_end():
    top, bottom, rule = fraction_slots(BLUE, IVORY)
    return (panel(), top, bottom, rule, slot_label(f"{SOCIAL_ANXIETY_PREVALENCE * PER_THOUSAND:.0f}", NUMERATOR, BLUE, 52),
            slot_label(f"{PER_THOUSAND:,}", DENOMINATOR, IVORY, 52), equals_sign(),
            rate_result(f"{SOCIAL_ANXIETY_PREVALENCE:.1%}"), heading("Social anxiety"), note("Per-thousand equivalents"))


def overlap_denominator():
    box = tile(4.58, 1.25, BLUE, DENOMINATOR)
    person = person_icon([-4.28, DENOMINATOR[1], 0])
    bracket = BraceBetweenPoints([-3.86, -1.62, 0], [-3.86, -0.86, 0], direction=RIGHT, color=IVORY)
    label = slot_label("Same person,\nsame period", [-2.02, DENOMINATOR[1], 0], size=28)
    return box, person, bracket, label


def severity_end():
    top, bottom, rule = fraction_slots(CORAL, BLUE)
    underline = Line([-4.05, -1.77, 0], [-1.25, -1.77, 0], color=BLUE, stroke_width=4)
    criterion = heading("Met the criteria", 32, BLUE, x=3.40, y=-1.24)
    link = Arrow([0.01, -1.24, 0], [1.47, -1.24, 0], buff=0, color=BLUE,
                 stroke_width=5, max_tip_length_to_length_ratio=0.15)
    return (panel(), top, bottom, rule, slot_label(f"{SERIOUS_CASE_SHARE * PER_THOUSAND:.0f}", NUMERATOR, CORAL, 52),
            slot_label(f"{PER_THOUSAND:,}", DENOMINATOR, BLUE, 52), equals_sign(),
            rate_result(f"{SERIOUS_CASE_SHARE:.1%}", CORAL), heading("Social anxiety cases"), underline,
            note("Per-thousand equivalents"), criterion, link)


def crash_symbol():
    car_left = solid(0.68, 0.31, AMBER, [-0.56, 0.28, 0]).rotate(-0.26)
    car_right = solid(0.68, 0.31, AMBER, [0.56, 0.28, 0]).rotate(0.26)
    impact = Polygon(
        [0, 0.76, 0], [0.07, 0.47, 0], [0.28, 0.56, 0], [0.11, 0.29, 0],
        [0.02, 0.02, 0], [-0.06, 0.27, 0], [-0.24, 0.42, 0], [-0.08, 0.42, 0],
        stroke_width=0, fill_color=AMBER, fill_opacity=1,
    )
    return VGroup(car_left, car_right, impact)


def crash_card(at=CRASH):
    box = tile(2.80, 2.22, AMBER, opacity=0.18)
    name = T("Serious crash", 28, AMBER, weight=BOLD).move_to([0, -0.57, 0])
    return VGroup(box, crash_symbol(), name).move_to(at)


def crash_cue():
    return VGroup(tile(1.32, 0.86, AMBER, opacity=0.18),
                  crash_symbol().scale(0.51).move_to(ORIGIN)).move_to(PREDICT_CRASH)


def symptom_cards():
    names = ("Intrusive memories", "Avoiding reminders", "Persistent guilt", "Heightened startle")
    positions = ((-0.96, 0.98, 0), (3.06, 0.98, 0), (-0.96, -0.76, 0), (3.06, -0.76, 0))
    cards = VGroup()
    for name, at in zip(names, positions):
        card = boxed_label(name, CORAL, size=29, box=(3.69, 1.40),
                           pad=0.17, min_size=28, fill_opacity=0.43).move_to(at)
        card.label.set_color(IVORY)
        cards.add(card)
    return cards


def trauma_picture():
    return panel(), crash_card(), symptom_cards(), heading("Posttraumatic stress disorder")


def predict_cards():
    """The spoken question and the silent hold share this exact arrangement."""
    question = question_card("Which denominator?", color=IVORY, size=38, y=NOTE_Y)
    question.question.set_x(0)
    left = boxed_label("All surveyed adults", IVORY, size=30, box=(5.24, 1.02)).move_to([-2.83, -0.34, 0])
    right = boxed_label("Life-threatening\ncrash exposures", IVORY, size=30,
                        box=(5.24, 1.02), pad=0.17, min_size=28).move_to([2.83, -0.34, 0])
    return question.question, left, right


def predict_picture():
    return panel(), crash_cue(), *predict_cards()


def conditional_denominator():
    return slot_label("Crash exposures", DENOMINATOR, AMBER)


def exposure_equivalent():
    return VGroup(T(f"{CRASH_RISK * PER_THOUSAND:.0f} episodes", 43, BLUE, weight=BOLD),
                  T(f"per {PER_THOUSAND:,}", 37, IVORY)).arrange(DOWN, buff=0.20).move_to(RESULT)


def risk_end():
    top, bottom, rule = fraction_slots(BLUE, AMBER)
    result_card = tile(4.12, 1.93, BLUE, RESULT, opacity=0.23)
    return (panel(), top, bottom, rule, slot_label("PTSD episodes", NUMERATOR, BLUE).shift(RIGHT * 0.37),
            conditional_denominator(), result_card, exposure_equivalent(), heading("Conditional risk"),
            note("International survey · DSM-IV"))


def multiplication_slots():
    xs = (-3.75, 0, 3.75)
    colors = (AMBER, IVORY, BLUE)
    widths = (3.24, 3.12, 3.12)
    wells = VGroup(*(tile(width, 2.86, color, [x, -0.10, 0]) for x, width, color in zip(xs, widths, colors)))
    names = VGroup(*(heading(name, 28, color, x=x, y=0.82)
                     for x, color, name in zip(xs, colors, ("Exposure count", "Risk per\nexposure", "Episodes"))))
    operators = VGroup(heading("×", 34, IVORY, x=-1.875, y=-0.24),
                       heading("=", 34, IVORY, x=1.875, y=-0.24))
    return wells, names, operators


def product_stacks():
    """Unscaled illustrations of more inputs producing more expected episodes."""
    pairs = []
    for x, color in ((-3.75, AMBER), (3.75, BLUE)):
        stack = VGroup(*(solid(1.58, 0.22, color, [x, -1.16 + i * 0.34, 0]) for i in range(4)))
        pairs.append(stack)
    return pairs


class S00Hook(SpokenScene):
    def construct(self):
        door, nameplate, lock = clinic()
        mild = person_card(OUTSIDE, 0.53)
        severe = person_card([2.25, 1.38, 0], 1.47)
        schematic = note("Schematic")
        self.add(door)
        self.at("clinical criteria")
        self.play(FadeIn(lock), FadeIn(schematic), run_time=0.60)
        self.at("define a case")
        self.play(Rotate(lock[1], PI / 2, about_point=lock.get_center()), run_time=1.12)
        self.play(FadeIn(nameplate), run_time=0.36)

        self.at("who gets missed")
        self.play(FadeIn(severe, shift=LEFT * 0.46), run_time=0.82)
        self.play(severe.animate.move_to([0.74, -0.43, 0]), run_time=1.54)
        self.at("severe symptoms", lead=0.12)
        self.play(severe.animate.move_to(INSIDE), run_time=2.37)
        self.at("mild symptoms")
        self.play(FadeIn(mild, shift=LEFT * 0.66), run_time=1.52)

        self.at("to measure how common")
        self.play(FadeOut(nameplate), FadeOut(lock), run_time=0.55)
        left, right = interview_cards()
        self.play(fold_open(door), severe.animate.move_to(left), mild.animate.move_to(right), run_time=2.18)
        self.at("researchers interview")
        survey = heading("Household interviews")
        self.play(FadeIn(survey), run_time=0.61)
        self.at("represents the households")
        self.play(FadeOut(survey), FadeOut(schematic), run_time=0.55)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Anxiety, Obsessive-Compulsive, Trauma and Somatic Disorders"
    TITLE = "Counting Cases, Severity and Conditional Risk"

    def construct(self):
        board = panel()
        people = VGroup(*interview_cards())
        title = T(self.TITLE.replace(" and ", "\nand ", 1), 52, IVORY, font=TITLE_FONT,
                  line_spacing=0.86).move_to([0, 0.55, 0])
        lesson = heading(self.LESSON.replace(", Trauma", ",\nTrauma"), 28, IVORY, y=2.13)
        self.add(board, people)
        self.play(people.animate.shift(DOWN * 1.53), run_time=0.40)
        self.play(FadeIn(title), FadeIn(lesson), run_time=0.36)
        self.wait(1.24)


class S02Prevalence(SpokenScene):
    def construct(self):
        board, top, bottom, rule, cases_number, adult_number, equals, rate, example, equivalents = prevalence_end()
        severe, mild = interview_cards()
        people = VGroup(severe, mild).shift(DOWN * 1.53)
        tally = case_tally(NUMERATOR)
        survey = heading("Household survey")
        manual = note("US survey · DSM-IV")
        manual_card = boxed_label("DSM-IV", IVORY, size=36, box=(3.80, 1.06), fill_opacity=0.27)
        manual_card.move_to([-0.05, -1.43, 0])
        cases = slot_label("Past-year cases", NUMERATOR, BLUE)
        adults = slot_label("Surveyed adults", DENOMINATOR)
        compact = tile(2.25, 1.46, IVORY, DENOMINATOR)
        self.add(board, people)
        self.at("household survey")
        self.play(people.animate.shift(UP * 1.53), run_time=1.40)
        self.play(FadeIn(survey), run_time=0.48)
        self.at("diagnostic manual")
        self.play(FadeIn(manual_card.box, shift=RIGHT * 2.52), run_time=1.39)
        self.at("dsm 4")
        self.play(FadeIn(manual_card.label), FadeIn(manual), run_time=0.63)
        self.at("twelve month prevalence")
        self.play(FadeOut(manual_card), run_time=0.41)
        prevalence = heading("12-month prevalence")
        self.play(swap(survey, prevalence, 0.85))
        self.at("counts past year")
        self.play(FadeOut(people), run_time=0.34)
        self.play(FadeIn(tally, shift=DOWN * 0.52), run_time=0.55)
        self.play(FadeOut(tally), FadeIn(top), run_time=0.42)
        self.play(FadeIn(cases), run_time=0.32)
        self.at("all adults")
        self.play(FadeIn(compact), Create(rule), run_time=0.35)
        self.play(Transform(compact, bottom), run_time=0.90)
        self.play(FadeIn(adults), run_time=0.36)

        self.at("for social anxiety", lead=0.42)
        self.play(swap(prevalence, example, 0.70))
        self.at("68 cases")
        self.play(swap(cases, cases_number, 0.70))
        self.at("thousand adults")
        self.play(swap(adults, adult_number, 0.66))
        self.at("gives 6")
        self.play(FadeIn(equals), run_time=0.35)
        self.at("6 8 percent", lead=0.10)
        self.play(FadeIn(rate, shift=UP * 0.17), swap(manual, equivalents, 1.10), run_time=1.10)
        self.finish()


class S03SeriousShare(SpokenScene):
    def construct(self):
        board, old_top, old_bottom, rule, old_case, old_adults, equals, old_rate, old_title, old_note = prevalence_end()
        _, top, bottom, _, serious_number, case_number, _, rate, scope, underline, equivalents, criterion, link = (
            severity_end()
        )
        severity = heading("Symptoms and daily functioning")
        serious = slot_label("Serious cases", NUMERATOR, CORAL)
        all_cases = slot_label("All cases", DENOMINATOR, BLUE)
        case_cards = case_tally(NUMERATOR)
        self.add(board, old_top, old_bottom, rule, old_case, old_adults, equals, old_rate, old_title, old_note)
        self.at("for severity")
        self.play(FadeOut(old_adults), FadeOut(old_rate), FadeOut(equals), FadeOut(old_top),
                  FadeOut(old_bottom), FadeOut(old_note), run_time=0.55)
        self.play(FadeOut(old_case), FadeIn(case_cards), run_time=0.49)
        self.at("assessed symptoms")
        self.play(swap(old_title, severity, 0.75))
        self.at("daily functioning")
        self.play(case_cards.animate.move_to(DENOMINATOR), run_time=1.54)

        self.at("divide serious cases")
        self.play(FadeIn(top, shift=DOWN * 0.32), run_time=0.64)
        self.play(FadeIn(serious), run_time=0.38)
        self.at("by all cases")
        self.play(FadeOut(case_cards), FadeIn(bottom), run_time=0.61)
        self.play(FadeIn(all_cases), run_time=0.40)
        self.at("for social anxiety")
        self.play(swap(severity, scope, 0.85))
        self.at("299 per")
        self.play(swap(serious, serious_number, 0.93))
        self.at("thousand cases")
        self.play(swap(all_cases, case_number, 1.20))
        self.at("that's 29")
        self.play(FadeIn(equals), run_time=0.32)
        self.play(FadeIn(rate, shift=UP * 0.23), FadeIn(equivalents), run_time=1.42)
        self.at("the denominator")
        self.play(Create(underline), run_time=1.60)
        self.at("people who met")
        self.play(GrowArrow(link), bottom.animate.set_fill(BLUE, opacity=0.29), run_time=0.72)
        self.play(FadeIn(criterion, shift=RIGHT * 0.30), run_time=0.75)
        self.finish()


class S04CountingOverlap(SpokenScene):
    def construct(self):
        board, top, bottom, rule, cases, total, equals, rate, title, underline, equivalents, criterion, link = (
            severity_end()
        )
        bottom.set_fill(BLUE, opacity=0.29)
        person_box, person = person_card([-2.69, 0.33, 0])
        diagnosis_a = boxed_label("Diagnosis A", BLUE, size=32, box=(3.65, 1.05)).move_to([2.20, 0.96, 0])
        diagnosis_b = boxed_label("Diagnosis B", BLUE, size=32, box=(3.65, 1.05)).move_to([2.20, -0.45, 0])
        lead_a = Line([-0.90, 0.51, 0], [0.15, 0.96, 0], color=BLUE, stroke_width=3)
        lead_b = Line([-0.90, 0.14, 0], [0.15, -0.45, 0], color=BLUE, stroke_width=3)
        bracket = BraceBetweenPoints([4.05, -0.91, 0], [4.05, 1.44, 0], direction=RIGHT, color=IVORY)
        period = T("Same\nperiod", 28, IVORY).next_to(bracket, RIGHT, buff=0.12)
        slot, docked_person, docked_bracket, group_label = overlap_denominator()
        comorbidity = heading("Comorbidity", x=-2.69, y=1.99)
        self.add(board, top, bottom, rule, cases, total, equals, rate, title, underline, equivalents, criterion, link)
        self.at("the same survey")
        self.play(FadeOut(VGroup(top, rule, cases, total, equals, rate, title, underline, equivalents, criterion, link)),
                  run_time=0.64)
        self.at("counted overlap")
        self.play(fold_closed(board), Transform(bottom, slot),
                  run_time=1.38)
        self.play(FadeIn(VGroup(person_box, person), shift=RIGHT * 0.60), run_time=0.75)
        self.at("two or more")
        self.play(FadeIn(diagnosis_a, shift=LEFT * 0.45), Create(lead_a), run_time=0.93)
        self.at("different disorders occur")
        self.play(FadeIn(diagnosis_b, shift=LEFT * 0.45), Create(lead_b), run_time=0.95)
        self.at("same person")
        self.play(FadeIn(comorbidity), run_time=0.64)
        self.at("same period")
        self.play(GrowFromCenter(bracket), FadeIn(period), run_time=0.47)

        self.at("to interpret any rate")
        board.become(panel())
        self.play(FadeOut(comorbidity), run_time=0.42)
        self.at("what it counts")
        self.play(diagnosis_a.box.animate.set_fill(BLUE, opacity=0.33),
                  diagnosis_b.box.animate.set_fill(BLUE, opacity=0.33), run_time=0.62)
        self.at("which group it counts from")
        self.play(FadeOut(VGroup(person_box, diagnosis_a, diagnosis_b, lead_a, lead_b, period)), run_time=0.25)
        self.play(person.animate.move_to(docked_person), Transform(bracket, docked_bracket), run_time=0.67)
        self.play(FadeIn(group_label), run_time=0.30)
        self.finish()


class S05TraumaAndSymptoms(SpokenScene):
    def construct(self):
        board, crash, symptoms, title = trauma_picture()
        short = solid(2.55, 0.36, CORAL, [-1.24, 0.31, 0])
        long = solid(7.56, 0.36, CORAL, [1.26, 0.31, 0])
        gate = Line([2.52, -0.30, 0], [2.52, 0.09, 0], color=IVORY, stroke_width=4)
        duration = heading("More than one month", 30, IVORY, x=2.52, y=-0.73)
        schematic = note("Schematic")
        denominator = VGroup(*overlap_denominator())
        self.add(board, denominator)
        self.at("counting cases after", lead=0.55)
        self.play(FadeOut(denominator), run_time=0.44)
        self.play(FadeIn(crash, shift=RIGHT * 0.30), run_time=1.55)
        self.at("stress disorder")
        self.play(FadeIn(title), run_time=0.70)
        self.at("requires trauma")
        self.play(GrowFromEdge(short, LEFT), run_time=2.18)
        self.at("symptoms last")
        self.play(Create(gate), FadeIn(schematic), run_time=0.48)
        self.at("more than 1 month")
        self.play(FadeIn(duration), Transform(short, long), run_time=1.43)
        self.at("four groups")
        self.play(FadeOut(gate), FadeOut(duration), FadeOut(schematic),
                  short.animate.stretch(0.48, dim=1), run_time=1.20)

        self.at("after a serious crash")
        self.play(short.animate.stretch(1.85, dim=1).shift(UP * 0.44), run_time=1.45)
        self.play(FadeOut(short), run_time=0.51)
        for phrase, card in zip(("intrusive memories", "avoiding reminders", "persistent guilt", "heightened startle"), symptoms):
            self.at(phrase, lead=0.49)
            self.play(GrowFromCenter(card.box), run_time=0.54)
            self.play(FadeIn(card.label), run_time=0.42)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        board, crash, symptoms, title = trauma_picture()
        _, cue, question, adults, exposures = predict_picture()
        approach = UP * 0.35
        adults.shift(approach + LEFT * 0.27)
        exposures.shift(approach + RIGHT * 0.27)
        strip = solid(3.98, 0.29, CORAL, [0, 1.15, 0])
        survey = heading("International household survey")
        self.add(board, crash, *(part for card in symptoms for part in (card.box, card.label)), title)
        self.at("international household survey", lead=0.52)
        self.play(FadeOut(VGroup(*(card.label for card in symptoms))), swap(title, survey, 0.78), run_time=0.78)
        self.play(LaggedStart(*(FadeOut(card.box, shift=UP * 0.35) for card in symptoms), lag_ratio=0.25),
                  GrowFromCenter(strip), run_time=1.28)
        self.at("estimated the risk")
        self.play(FadeOut(strip, scale=0.65), run_time=1.17)
        self.at("after life threatening")
        self.play(FadeOut(crash), run_time=0.46)
        self.play(FadeIn(cue, shift=UP * 0.18), run_time=1.04)
        self.at("which belongs")
        self.play(swap(survey, question, 1.0), run_time=1.0)
        self.at("all adults surveyed")
        self.play(FadeIn(adults, shift=DOWN * 0.22), run_time=0.80)
        self.at("life threatening crash exposures")
        self.play(FadeIn(exposures, shift=DOWN * 0.22), run_time=0.85)
        self.at("the estimate is based on")
        self.play(adults.animate.shift(-approach + RIGHT * 0.27),
                  exposures.animate.shift(-approach + LEFT * 0.27),
                  run_time=2.60, rate_func=rate_functions.ease_in_quad)
        self.finish()


class S07PredictPause(NarratedScene):
    def construct(self):
        self.add(*predict_picture())
        self.wait(self.narration_s)


class S08RiskPerExposure(SpokenScene):
    def construct(self):
        board, cue, question, adults, exposures = predict_picture()
        _, top, bottom, rule, episodes, crashes, result_card, equivalent, title, survey = risk_end()
        equals = equals_sign()
        rate = rate_result(f"{CRASH_RISK:.1%}")
        cue_box, cue_symbol = cue
        twenty_six, per_thousand = equivalent
        self.add(board, cue, question, adults, exposures)
        self.at("divide episodes")
        self.play(FadeOut(question), FadeOut(adults), run_time=0.25)
        self.play(cue.animate.move_to([-5.02, -0.38, 0]), run_time=0.32)
        self.play(GrowFromCenter(top), run_time=0.30)
        self.play(FadeIn(episodes), run_time=0.24)
        self.at("by crash exposures", lead=0.05)
        self.play(FadeOut(exposures.label), FadeOut(cue_box), run_time=0.32)
        self.play(FadeOut(exposures.box),
                  cue_symbol.animate.move_to([-5.02, DENOMINATOR[1], 0]), run_time=0.67)
        self.play(cue_symbol.animate.move_to(DENOMINATOR), run_time=0.51)
        self.play(FadeOut(cue_symbol), FadeIn(bottom), run_time=0.22)
        self.play(FadeIn(crashes), Create(rule), run_time=0.47)
        self.at("conditional risk")
        self.play(FadeIn(title), run_time=0.79)
        self.at("given a particular")
        self.play(bottom.animate.set_fill(AMBER, opacity=0.25), run_time=1.55)
        self.at("using d sm4")
        self.play(FadeIn(survey), run_time=1.20)
        self.at("the survey estimated")
        self.play(FadeIn(equals), GrowFromCenter(result_card), run_time=0.91)
        self.at("2 6")
        self.play(FadeIn(rate, shift=UP * 0.22), result_card.animate.set_fill(BLUE, opacity=0.38), run_time=1.18)
        self.at("after life threatening")
        self.play(bottom.animate.set_fill(AMBER, opacity=0.13), run_time=1.27)
        self.at("26 episodes")
        self.play(FadeOut(equals), swap(rate, twenty_six, 0.92),
                  result_card.animate.set_fill(BLUE, opacity=0.23), run_time=0.92)
        self.at("per thousand such")
        self.play(FadeIn(per_thousand, shift=DOWN * 0.15), run_time=1.12)
        self.finish()


class S09ExposureFrequency(SpokenScene):
    def construct(self):
        board, top, bottom, rule, episodes, crashes, result_card, equivalent, conditional, survey = risk_end()
        wells, names, operators = multiplication_slots()
        count_label, risk_label, output_label = names
        times, equals = operators
        n = heading(f"{PER_THOUSAND:,}", 50, AMBER, x=-3.75, y=-0.33)
        risk = heading(f"{CRASH_RISK:.1%}", 50, IVORY, y=-0.33)
        expected = heading(f"≈{CRASH_RISK * PER_THOUSAND:.0f}", 50, BLUE, x=3.75, y=-0.33)
        title = heading("Expected PTSD episodes")
        schematic = note("Schematic")
        inputs, outputs = product_stacks()
        self.add(board, top, bottom, rule, episodes, crashes, result_card, equivalent, conditional, survey)
        self.at("to estimate how many")
        self.play(FadeOut(result_card), FadeOut(equivalent), FadeOut(survey), FadeOut(rule),
                  FadeOut(episodes), FadeOut(crashes), run_time=0.79)
        self.at("follow an event")
        self.play(Transform(bottom, wells[0]), Transform(top, wells[2]), GrowFromCenter(wells[1]),
                  swap(conditional, title, 1.56), run_time=1.56)
        self.at("multiply exposure count")
        self.play(FadeIn(count_label), run_time=0.74)
        self.at("risk per exposure")
        self.play(FadeIn(times), FadeIn(risk_label), run_time=0.68)
        self.play(FadeIn(equals), FadeIn(output_label), run_time=0.55)
        self.at("a thousand exposures")
        self.play(FadeIn(n, shift=RIGHT * 0.32), run_time=1.12)
        self.at("2 6")
        self.play(FadeIn(risk, shift=DOWN * 0.31), run_time=1.24)
        self.at("about 26")
        self.play(FadeIn(expected, shift=LEFT * 0.31), run_time=1.44)

        self.at("a different exposure count")
        self.play(FadeOut(n), FadeOut(expected), run_time=0.47)
        self.play(FadeIn(inputs[0]), FadeIn(outputs[0]), FadeIn(schematic), run_time=0.51)
        self.play(LaggedStart(*(AnimationGroup(GrowFromEdge(a, DOWN), GrowFromEdge(b, DOWN))
                                for a, b in zip(inputs[1:], outputs[1:])), lag_ratio=0.45), run_time=2.59)
        self.finish()


def trauma_stack():
    """Schematic exposure cards, with one crash among the survey event types."""
    positions = ((-3.65, -0.24, 0), (-1.59, -0.24, 0))
    layers = VGroup(*(tile(2.52, 1.58, AMBER, at, opacity=0.18).rotate(angle)
                      for at, angle in zip(positions, (-0.20, 0.20))))
    layers.add(crash_card(at=DENOMINATOR + UP * 0.33))
    return layers


def outcome_strip(risk):
    """One equal-width piece per percentage point of the stated estimate."""
    count = round(100 * risk)
    return VGroup(*(Rectangle(width=0.097, height=0.90, stroke_width=0,
                              fill_color=CORAL if i < count else IVORY, fill_opacity=1)
                    for i in range(100))).arrange(RIGHT, buff=0.005).move_to([0, 0.20, 0])


def support_picture():
    title = heading("Outcomes can differ")
    adversity = boxed_label("Prior adversity", AMBER, size=30, box=(3.20, 0.86)).move_to([-3.68, 1.31, 0])
    biology = boxed_label("Biology", IVORY, size=30, box=(3.20, 0.86)).move_to([0, 1.31, 0])
    support = boxed_label("Social support", TEAL, size=30, box=(3.20, 0.86)).move_to([3.68, 1.31, 0])
    event = crash_card(at=[1.54, -1.28, 0])
    shelter = Arc(radius=1.80, start_angle=0.14, angle=PI - 0.28, arc_center=[1.54, -1.18, 0],
                  color=TEAL, stroke_width=12)
    return title, adversity, biology, support, event, shelter


class S09bAverageAndOutcomes(SpokenScene):
    def construct(self):
        board = panel()
        wells, names, operators = multiplication_slots()
        inputs, outputs = product_stacks()
        risk = heading(f"{CRASH_RISK:.1%}", 50, IVORY, y=-0.33)
        title = heading("Expected PTSD episodes")
        schematic = note("Schematic")
        stack = trauma_stack()
        _, denominator, _ = fraction_slots(CORAL, AMBER)
        den_label = slot_label("Randomly selected\ntrauma", DENOMINATOR, AMBER, 30)
        average = heading("International survey")
        rate = rate_result(f"{MEAN_TRAUMA_RISK:.1%}", CORAL)
        strip = outcome_strip(MEAN_TRAUMA_RISK)
        outcomes, adversity, biology, support, event, shelter = support_picture()
        self.add(board, *wells, *names, *operators, *inputs, *outputs, risk, title, schematic)
        self.at("across the international")
        self.play(FadeOut(VGroup(*wells, *names, *operators, *inputs, *outputs, risk, schematic)), run_time=0.54)
        self.play(swap(title, average, 0.83))
        self.play(FadeIn(stack[2], shift=RIGHT * 0.85), run_time=0.86)
        self.at("risk averaged")
        self.play(FadeIn(stack[:2], shift=DOWN * 0.35), run_time=0.63)
        self.at("4 after", lead=0.28)
        self.play(FadeIn(rate), run_time=0.80)
        self.at("randomly selected traumatic")
        self.play(FadeOut(stack), FadeIn(denominator), run_time=1.48)
        self.play(FadeIn(den_label), run_time=0.57)
        self.at("a small share")
        self.play(FadeOut(denominator), FadeOut(den_label), FadeOut(rate), run_time=0.55)
        self.play(GrowFromEdge(strip, LEFT), run_time=2.62, rate_func=linear)

        self.at("outcomes can differ")
        self.play(FadeOut(strip), swap(average, outcomes, 0.69), run_time=0.69)
        self.at("prior adversity")
        self.play(FadeIn(adversity, shift=UP * 0.25), run_time=0.75)
        self.at("biology")
        self.play(FadeIn(biology, shift=UP * 0.25), run_time=0.67)
        self.at("social support")
        self.play(FadeIn(support, shift=UP * 0.25), run_time=0.55)
        self.play(FadeIn(event, shift=RIGHT * 0.38), FadeIn(schematic), run_time=1.04)
        self.at("supportive surroundings")
        self.play(Create(shelter), run_time=1.80)
        self.finish()


class S10ReturnToCounts(SpokenScene):
    def construct(self):
        board = panel()
        _, nameplate, lock = clinic()
        severe, mild = person_card(INSIDE, 1.47), person_card(OUTSIDE, 0.53)
        survey = heading("Household interviews")
        slot = tile(8.78, 1.82, IVORY, [0, -1.06, 0])
        title = heading("Which group does the rate draw from?")
        prior = VGroup(*support_picture(), note("Schematic"))
        self.add(board, prior)
        self.at("back at the clinic")
        self.play(FadeOut(prior), run_time=0.37)
        self.play(fold_closed(board), run_time=1.09)
        self.play(FadeIn(nameplate), FadeIn(lock), run_time=0.49)
        self.at("seeking care")
        self.play(FadeIn(severe, shift=LEFT * 0.65), FadeIn(mild), run_time=1.26)
        self.at("household interviews")
        self.play(FadeOut(nameplate), FadeOut(lock), run_time=0.43)
        left, right = interview_cards()
        self.play(Transform(board, panel()), severe.animate.move_to(left), mild.animate.move_to(right), run_time=1.63)
        self.play(FadeIn(survey), run_time=0.63)
        self.at("when you read a rate")
        self.play(FadeOut(severe), FadeOut(mild), run_time=0.42)
        self.play(GrowFromCenter(slot), run_time=0.95)
        self.at("look at the group")
        self.play(swap(survey, title, 0.85))

        previous = None
        choices = (("all surveyed adults", "Surveyed adults", IVORY, 1.25),
                   ("people with a diagnosis", "Cases", BLUE, 1.05),
                   ("particular exposures", "Exposures", AMBER, 0.92))
        for phrase, text, color, lead in choices:
            self.at(phrase, lead=lead)
            card = boxed_label(text, color, size=34, box=(5.92, 1.35), fill_opacity=0.48)
            card.move_to([0, -1.06, 0])
            card.label.set_color(BG if color == IVORY else IVORY)
            if previous is not None:
                self.play(FadeOut(previous, shift=RIGHT * 0.45), run_time=0.14)
            self.play(FadeIn(card, shift=RIGHT * 0.45), run_time=0.18)
            previous = card
        self.finish()


class S11End(EndCard):
    LINE = "Before comparing rates, check which group each rate describes."
