"""Read adult mood histories on the same overhead light table throughout the film."""

from bp_parts import *

# BLUE: depressed mood. AMBER: elevated or irritable mood with high energy.
# TEXT/WHITE and slate: neutral paper, tabs and rails. The timelines are schematic.
AMBER = "#F0BB68"
PAPER = "#354151"
TABLE = "#181F2A"
RAIL = "#748296"
WINDOW = "#BED2E6"

PAIR_Y = 1.35
RECORD_CHIP_Y = -0.10
RECORD_CHIP_HEIGHT = 0.60
LOW = (0.12, 3.45)
EARLY_HIGH = (-4.25, -1.62)
MATCH_WINDOW = (-0.25, 3.85)
HISTORY_WINDOW = (-5.15, 3.85)
SINGLE_WINDOW = (-5.68, 5.68)
CLOSE_LOW = (-2.25, 3.55)
MANIA_SPAN = (-3.85, 2.75)
HYPO_SPAN = (-3.85, -3.85 + (2.75 + 3.85) * 4 / 7)
CHRONIC = [(-4.72, -2.40), (-2.02, -0.45), (0.65, 2.50), (2.94, 4.70)]
GAP = (-1.48, 1.82)
GAP_RULE_Y = -1.48
PREDICT_TEXT = "Does the gap matter?"


def point(x, y):
    return np.array([x, y, 0.0])


def heading(text, color=TEXT, size=42):
    return fit_text(text, max_w=11.6, size=size, min_size=28, color=color, weight=SEMIBOLD).move_to(UP * 3.31)


def desk():
    bed = RoundedRectangle(width=13.08, height=5.64, corner_radius=0.25,
                           stroke_color="#415269", stroke_width=2.4, fill_color=TABLE, fill_opacity=1)
    return VGroup(bed, scope_tag(size=28, color=TEXT)).set_z_index(-4)


def reading_window(left, right):
    """Open corners mark the edges of the selection without ruling through the records."""
    corners = VGroup()
    width = right - left
    for x, inward in [(left, 1), (right, -1)]:
        for y, vertical in [(2.62, -1), (-2.62, 1)]:
            corner = VMobject(color=WINDOW, stroke_width=3.8)
            corner.set_points_as_corners([
                point(x, y + 0.42 * vertical), point(x, y), point(x + min(0.73, width * 0.30) * inward, y)
            ])
            corners.add(corner)
    return corners.set_z_index(4)


def paper(y=0, height=3.58, width=10.72, x=0):
    card = RoundedRectangle(width=width, height=height, corner_radius=0.13,
                            stroke_color=RAIL, stroke_width=2.4, fill_color=PAPER, fill_opacity=1)
    card.move_to(point(x, y))
    baseline = Line(point(x - width / 2 + 0.14, y), point(x + width / 2 - 0.14, y),
                    color=RAIL, stroke_width=1.7)
    return VGroup(card, baseline)


def band(span, high=False, y=0, compact=False):
    left, right = span
    offset, height = (0.42, 0.50) if compact else (0.67, 0.73)
    color = AMBER if high else BLUE
    return RoundedRectangle(width=right - left, height=height, corner_radius=0.10,
                            stroke_color=color, stroke_width=2.3, fill_color=color, fill_opacity=0.82
                            ).move_to(point((left + right) / 2, y + offset * (1 if high else -1)))


def blank_tab(x, y):
    return RoundedRectangle(width=1.08, height=0.35, corner_radius=0.09,
                            stroke_color=TEXT, stroke_width=2.0, fill_color=TEXT, fill_opacity=0.20
                            ).move_to(point(x, y))


def paired_records():
    sheets, lows = VGroup(), VGroup()
    for y in (PAIR_Y, -PAIR_Y):
        sheets.add(paper(y=y, height=1.68, width=11.92))
        lows.add(band(LOW, y=y, compact=True))
    return VGroup(sheets, lows), lows


def parked_records():
    records, _ = paired_records()
    for group in records:
        for record, y in zip(group, (PAIR_Y, -PAIR_Y)):
            record.shift(DOWN * y * 0.65)
    return records


def diagnosis():
    return boxed_label("Bipolar I disorder", TEXT, size=31, box=(3.70, RECORD_CHIP_HEIGHT), pad=0.12
                       ).move_to(point(-2.90, RECORD_CHIP_Y))


def history_high():
    return band(EARLY_HIGH, high=True, y=PAIR_Y, compact=True)


def history_covers():
    return VGroup(*[
        RoundedRectangle(width=4.18, height=1.58, corner_radius=0.10, stroke_color="#8192A3",
                         stroke_width=2, fill_color="#556577", fill_opacity=1).move_to(point(-3.10, y))
        for y in (PAIR_Y, -PAIR_Y)
    ])


def record_note(text, x, y, color=TEXT, width=4.52, size=30, height=0.66):
    note = boxed_label(text, color, size=size, min_size=28, box=(width, height), pad=0.12)
    note.box.set_fill("#738398", opacity=1)
    return note.move_to(point(x, y))


def span_bracket(span, y, color=TEXT, top=True):
    a, b = span
    tick = -0.17 if top else 0.17
    rule = VMobject(color=color, stroke_width=3.2)
    rule.set_points_as_corners([point(a, y + tick), point(a, y), point(b, y), point(b, y + tick)])
    return rule


def duration_rule(span, y, text, color=TEXT, top=True, label_y=None):
    """A span and its independent annotation, with room for the label outside the end ticks."""
    label = T(text, size=30, color=color, weight=SEMIBOLD)
    label.move_to(point(sum(span) / 2, label_y if label_y is not None else y + (0.42 if top else -0.42)))
    return span_bracket(span, y, color, top), label


def day_tab(displaced=False):
    tab = record_note("Daily life", 2.50, -0.65, width=2.20)
    if displaced:
        tab.rotate(-0.18).move_to(point(3.43, -1.12))
    return tab


def high_detail(hypomania=False):
    span = HYPO_SPAN if hypomania else MANIA_SPAN
    return paper(), band(span, high=True), heading("Hypomania" if hypomania else "Mania", AMBER), day_tab(not hypomania)


def symptom_stack(text, x=0, y=2.25):
    top = boxed_label(text, BLUE, size=30, min_size=28, pad=0.17, fill_opacity=0.19)
    top.move_to(point(x, y))
    bottom = top.get_bottom()[1]
    leaves = VGroup(*[
        RoundedRectangle(width=top.width - inset, height=0.07, corner_radius=0.03,
                         color=BLUE, stroke_width=0, fill_opacity=opacity).move_to(point(x, bottom - depth))
        for inset, depth, opacity in [(0.43, 0.20, 0.46), (0.22, 0.10, 0.72)]
    ])
    return VGroup(leaves, top)


def major_symptoms():
    return symptom_stack("5 or more symptoms", x=2.37, y=1.17)


def depression_detail(offset=0):
    return VGroup(paper(), band(CLOSE_LOW)).shift(RIGHT * offset)


def chronic_detail():
    return paper(height=3.10), VGroup(*(band(span) for span in CHRONIC))


def bipolar_example():
    card = paper()
    low = band((0.12, 4.68))
    high = band((-4.65, -1.84), high=True)
    title = heading("Bipolar II disorder")
    low_name = T("Major depressive episode", 30, BLUE).move_to(point(2.40, -1.39))
    high_name = T("Hypomania", 30, AMBER).move_to(point(-3.24, 1.40))
    return card, low, high, title, low_name, high_name


def excluded_mania():
    offcut = paper(y=-2.20, height=0.63, width=2.02, x=-3.77)
    amber = RoundedRectangle(width=1.58, height=0.17, corner_radius=0.04,
                             color=AMBER, stroke_width=1.8, fill_opacity=0.85).move_to(point(-3.77, -2.04))
    label = place_label(T("Mania excluded", 30, AMBER), offcut, dirs=(RIGHT,), buff=0.27)
    return VGroup(offcut, amber, label)


def predict_strip(gap):
    a, b = gap
    highs = [(-4.70, -3.92), (a - 1.07, a - 0.21), (b + 0.23, b + 1.01)]
    lows = [(a - 1.94, a - 1.22), (b + 1.10, b + 1.82), (4.06, 4.82)]
    return VGroup(*(band(s, high=True) for s in highs), *(band(s) for s in lows))


def gap_insert():
    a, b = GAP
    fill = RoundedRectangle(width=b - a, height=2.27, corner_radius=0.11, stroke_color=WINDOW,
                            stroke_width=2.1, fill_color="#788597", fill_opacity=1).move_to(point((a + b) / 2, 0))
    midline = Line(point(a, 0), point(b, 0), color="#AEB9C7", stroke_width=1.7)
    return VGroup(fill, midline)


def prediction():
    sheet = paper()
    bands = predict_strip(GAP)
    criteria = boxed_label("Below episode criteria", TEXT, size=30, pad=0.11).move_to(point(-1.78, 2.33))
    blank = blank_tab(4.45, 1.39)
    window = reading_window(*SINGLE_WINDOW)
    years = duration_rule((-4.82, 4.82), -2.67, "2 years", top=False, label_y=-3.30)
    gap = duration_rule(GAP, GAP_RULE_Y, "3 months symptom-free", top=False, label_y=-2.23)
    question = question_card(PREDICT_TEXT, y=3.31, color=AMBER, size=40).shift(RIGHT * 0.50)
    return sheet, bands, criteria, blank, window, years, gap, question


def cyclothymia_gap_limit():
    start, end = GAP
    cutoff = start + (end - start) * 2 / 3
    rule, label = duration_rule((start, cutoff), -2.72, "2 months maximum", top=False, label_y=-3.24)
    excess = Line(point(cutoff, GAP_RULE_Y), point(end, GAP_RULE_Y), color=RED, stroke_width=5.0)
    return rule, label, excess


def survey_stack():
    sheets = VGroup(*(paper(y=y, x=x, width=10.48, height=3.58)
                      for x, y in [(-0.39, -0.56), (-0.18, -0.33), (0.08, -0.10)]))
    return VGroup(sheets, VGroup(band((-4.15, -2.18), y=-0.10), band((1.26, 4.68), y=-0.10)))


def survey_context(stack):
    front = stack[0][-1][0]
    inset = point(front.get_left()[0] + 0.28, front.get_top()[1] - 0.28)
    episodes = T("Major depressive episodes", 32, BLUE).move_to(inset, aligned_edge=UL)
    countries = T("10 high-income countries", 30).move_to(point(-2.70, -3.28))
    return episodes, countries


def survey_rate(percent):
    left = 1.26
    width = 3.42 * percent / 14.6
    bar = band((left, left + width), y=-0.10)
    value = M(f"{percent:.1f}%", 82, BLUE).move_to(point(2.91, 0.76))
    return bar, value


class S00SameLow(SpokenScene):
    def construct(self):
        records, lows = paired_records()
        reader = reading_window(*MATCH_WINDOW)
        tabs = VGroup(*(blank_tab(4.92, y).stretch_to_fit_height(0.63).stretch_to_fit_width(1.43)
                        .set_fill("#8593A2", opacity=1) for y in (PAIR_Y, -PAIR_Y)))
        guides = VGroup(*(Line(point(x, -0.68), point(x, 0.67), color=WINDOW,
                                stroke_width=2, stroke_opacity=0.67) for x in LOW))
        self.add(desk(), records, reader, tabs)
        self.at("same depression")
        self.play(Create(guides), *(low.animate.set_fill(BLUE, opacity=1) for low in lows), run_time=1.35)
        self.at("why two different diagnoses")
        self.play(tabs[0].animate.shift(UP * 0.42), tabs[1].animate.shift(DOWN * 0.42), run_time=1.45)

        rule, _ = duration_rule(LOW, 2.53, "3 weeks", BLUE)
        label = record_note("3 weeks", sum(LOW) / 2, 1.78, width=2.88, height=0.60)
        self.at("both adults")
        self.play(Create(rule), run_time=1.05)
        self.at("three weeks")
        self.play(FadeIn(label), run_time=0.65)

        sleep = record_note("Poor sleep", -3.05, RECORD_CHIP_Y, width=4.28, height=RECORD_CHIP_HEIGHT)
        pleasure = record_note("Loss of pleasure", -3.05, RECORD_CHIP_Y, width=4.28, height=RECORD_CHIP_HEIGHT)
        self.at("slept poorly")
        self.play(FadeIn(sleep, shift=RIGHT * 0.35), run_time=0.92)
        self.at("lost pleasure")
        self.play(swap(sleep, pleasure, run_time=1.15))
        self.at("their lows line up")
        matches = [SurroundingRectangle(low, buff=0.08, corner_radius=0.12, color=WHITE, stroke_width=2.6)
                   for low in lows]
        self.play(*(Create(m) for m in matches), FadeOut(pleasure),
                  *(low.animate.set_fill(BLUE, opacity=0.82) for low in lows), run_time=1.00)
        self.play(FadeOut(VGroup(rule, label, guides, tabs, *matches)), run_time=0.85)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Reading Mood Disorder Histories"
    LESSON = "Depressive and Bipolar Disorders"

    def construct(self):
        records, _ = paired_records()
        reader = reading_window(*MATCH_WINDOW)
        title = fit_text(self.TITLE, max_w=11.7, size=47, min_size=32, font=TITLE_FONT).move_to(UP * 3.29)
        lesson = T(self.LESSON, 29).move_to(point(-6.20, -3.30), aligned_edge=LEFT)
        self.add(desk(), records, reader, title, lesson)
        self.play(records.animate.shift(RIGHT * 0.43),
                  Transform(reader, reading_window(-1.15, 4.29)), run_time=1.70)
        self.play(FadeOut(title), FadeOut(lesson), run_time=0.30)


class S02Mania(SpokenScene):
    def construct(self):
        records, _ = paired_records()
        records.shift(RIGHT * 0.43)
        reader = reading_window(-1.15, 4.29)
        card, amber, title, _ = high_detail()
        onset = band((MANIA_SPAN[0], -0.56), high=True)
        self.add(desk(), records, reader)
        self.at("slide back")
        self.play(records.animate.shift(LEFT * 0.93),
                  Transform(reader, reading_window(-3.38, 1.88)), run_time=1.45)
        self.play(FadeOut(records, shift=LEFT * 0.25), FadeIn(card, shift=RIGHT * 0.75),
                  Transform(reader, reading_window(*SINGLE_WINDOW)), run_time=1.12)
        self.at("mood and energy")
        self.play(GrowFromEdge(onset, LEFT), run_time=1.73)
        self.at("mania is a distinct period")
        self.play(FadeIn(title), run_time=0.65)

        mood = T("Elevated or irritable mood", 32, AMBER).move_to(point(-1.62, -0.69))
        energy = T("Surging energy", 32, AMBER).move_to(mood)
        self.at("unusually elevated")
        self.play(FadeIn(mood, shift=UP * 0.14), Transform(onset, amber), run_time=1.76)
        self.at("surging energy")
        self.play(swap(mood, energy, run_time=0.92))
        tab = day_tab()
        self.play(FadeIn(tab, shift=RIGHT * 0.25), run_time=0.55)
        self.at("seriously disrupts")
        self.play(Transform(tab, day_tab(displaced=True)), FadeOut(energy), run_time=1.32)
        psychosis = record_note("Or psychosis", -1.70, -0.71, width=4.60)
        self.at("or involves psychosis")
        self.play(FadeIn(psychosis, shift=RIGHT * 0.37), run_time=1.0)
        self.at("break from shared reality")
        reality = record_note("A break from shared reality", -1.70, -0.71, width=4.60)
        self.play(swap(psychosis, reality, run_time=1.2))
        self.finish()


class S03Hypomania(SpokenScene):
    def construct(self):
        card, amber, title, tab = high_detail()
        reader = reading_window(*SINGLE_WINDOW)
        reality = record_note("A break from shared reality", -1.70, -0.71, width=4.60)
        self.add(desk(), reader, card, amber, title, tab, reality)

        seven, seven_label = duration_rule(MANIA_SPAN, 1.32, "7 days or more", AMBER, label_y=2.20)
        self.at("mania lasts")
        self.play(FadeOut(reality), Create(seven), run_time=1.47)
        self.at("seven consecutive days")
        self.play(FadeIn(seven_label), run_time=0.65)
        short, any_length = duration_rule((-1.48, 0.38), 1.32, "If hospitalized: any duration", AMBER, label_y=2.20)
        self.at("or any duration")
        self.play(Transform(seven, short), swap(seven_label, any_length, run_time=2.15), run_time=2.15)
        self.at("a similar shift")
        new_card, new_band, new_title, new_tab = high_detail(hypomania=True)
        self.play(FadeOut(VGroup(amber, card, seven, any_length, title, tab), shift=LEFT * 0.66),
                  run_time=0.45)
        self.play(FadeIn(VGroup(new_card, new_band), shift=RIGHT * 0.78), run_time=0.77)
        self.at("called hypomania")
        self.play(FadeIn(new_title), run_time=0.58)

        observed = T("Others can observe it", 30, AMBER).move_to(point(-1.98, -0.70))
        self.at("others can observe it")
        self.play(FadeIn(observed, shift=RIGHT * 0.18), run_time=0.90)
        four, four_label = duration_rule(HYPO_SPAN, 1.32, "4 days or more", AMBER, label_y=2.20)
        self.at("it lasts at least")
        self.play(Create(four), run_time=0.68)
        self.at("four consecutive days")
        self.play(FadeIn(four_label), run_time=0.82)
        self.at("hypomania involves no")
        no_impairment = record_note("No marked impairment", -1.98, -0.70, width=4.55)
        self.play(swap(observed, no_impairment, run_time=1.25),
                  FadeIn(new_tab, shift=RIGHT * 0.40), run_time=1.25)
        no_psychosis = record_note("No psychosis", -1.98, -0.70, width=4.55)
        self.at("psychosis or hospitalization")
        self.play(swap(no_impairment, no_psychosis, run_time=0.65))
        no_hospital = record_note("No hospitalization", -1.98, -0.70, width=4.55)
        self.at("or hospitalization", lead=0.0)
        self.play(swap(no_psychosis, no_hospital, run_time=0.80))
        self.finish()


class S04MajorDepression(SpokenScene):
    def construct(self):
        card, amber, title, tab = high_detail(hypomania=True)
        four = duration_rule(HYPO_SPAN, 1.32, "4 days or more", AMBER, label_y=2.20)
        no_hospital = record_note("No hospitalization", -1.98, -0.70, width=4.55)
        reader = reading_window(*SINGLE_WINDOW)
        low_record = depression_detail()
        self.add(desk(), reader, card, amber, title, tab, *four, no_hospital)

        self.at("now zoom back")
        self.play(FadeOut(VGroup(card, amber, title, tab, *four, no_hospital), shift=LEFT * 0.75),
                  run_time=0.63)
        self.play(FadeIn(low_record, shift=LEFT * 0.74), run_time=1.37)
        outer = duration_rule(CLOSE_LOW, 0.40, "3 weeks", BLUE, label_y=0.92)
        self.play(Create(outer[0]), FadeIn(outer[1]), run_time=0.86)
        title = heading("Major depressive disorder", BLUE)
        self.at("major depressive disorder")
        self.play(FadeIn(title), run_time=0.83)

        stack = major_symptoms()
        count = T("5 of 9", size=38, color=BLUE, weight=SEMIBOLD).move_to(point(-2.45, 1.17))
        self.at("requires at least")
        self.play(FadeOut(VGroup(*outer)), run_time=0.27)
        self.play(FadeIn(stack), FadeIn(count), run_time=0.49)
        a, b = CLOSE_LOW
        one_week = (b - a) / 3
        inset = duration_rule((a + one_week / 2, b - one_week / 2), -0.85,
                              "Same 2 weeks", BLUE, top=False, label_y=-1.43)
        inset[0].set_color(TABLE)
        self.at("same two weeks", lead=0.40)
        self.play(Create(inset[0]), FadeIn(inset[1]), run_time=0.65)

        depressed = boxed_label("Depressed mood", BLUE, size=30, pad=0.15)
        anhedonia = boxed_label("Loss of interest or pleasure", BLUE, size=30, pad=0.15)
        or_label = T("or", 28)
        alternatives = VGroup(depressed, or_label, anhedonia).arrange(RIGHT, buff=0.28).move_to(UP * 1.10)
        self.at("at least one is")
        self.play(FadeOut(VGroup(stack, count, *inset)), run_time=0.40)
        self.play(FadeIn(depressed), run_time=0.74)
        self.at("loss of interest")
        self.play(FadeIn(anhedonia), FadeIn(or_label), run_time=1.04)

        self.at("the symptoms mark a change")
        self.play(FadeOut(alternatives, shift=DOWN * 0.21), run_time=0.47)
        self.play(FadeIn(stack), low_record.animate.shift(RIGHT * 0.72), run_time=1.05)
        self.at("usual functioning")
        neutral = T("Usual functioning", 30).move_to(point(-2.93, 0.70))
        self.play(FadeIn(neutral), run_time=0.80)
        self.finish()


class S05PersistentDepression(SpokenScene):
    def construct(self):
        reader = reading_window(*SINGLE_WINDOW)
        old_card = depression_detail(0.72)
        old_stack = major_symptoms()
        old_title = heading("Major depressive disorder", BLUE)
        neutral = T("Usual functioning", 30).move_to(point(-2.93, 0.70))
        self.add(desk(), reader, old_card, old_stack, old_title, neutral)
        card, bands = chronic_detail()
        title = heading("Persistent depressive disorder", BLUE)
        self.at("persistent depressive disorder")
        self.play(FadeOut(VGroup(old_card, old_stack, old_title, neutral), shift=RIGHT * 0.45), run_time=0.60)
        self.play(FadeIn(card, shift=RIGHT * 0.92), run_time=1.35)
        self.at("longer low")
        self.play(GrowFromEdge(bands[0], LEFT), run_time=0.77)
        self.play(FadeIn(title), run_time=0.67)

        self.at("most of the day")
        self.play(LaggedStart(*(GrowFromEdge(b, LEFT) for b in bands[1:]), lag_ratio=0.65), run_time=2.65)
        yrs = duration_rule((-4.72, 4.70), 0.60, "2 years or more", BLUE, label_y=1.15)
        self.at("for at least two years")
        self.play(Create(yrs[0]), run_time=1.18)
        self.play(FadeIn(yrs[1]), run_time=0.58)
        self.at("two other symptoms")
        marker = symptom_stack("At least 2 accompanying symptoms")
        self.play(FadeIn(marker), run_time=1.36)
        gap = duration_rule((-0.45, 0.65), -1.31, "2 months maximum", top=False, label_y=-2.08)
        self.at("-free gap")
        self.play(Create(gap[0]), run_time=0.73)
        self.at("longer than two months")
        self.play(FadeIn(gap[1]), run_time=0.82)
        self.finish()


class S06ReadingRule(SpokenScene):
    def construct(self):
        card, bands = chronic_detail()
        reader = reading_window(*SINGLE_WINDOW)
        title = heading("Persistent depressive disorder", BLUE)
        yrs = duration_rule((-4.72, 4.70), 0.60, "2 years or more", BLUE, label_y=1.15)
        gap = duration_rule((-0.45, 0.65), -1.31, "2 months maximum", top=False, label_y=-2.08)
        marker = symptom_stack("At least 2 accompanying symptoms")
        self.add(desk(), reader, card, bands, title, *yrs, *gap, marker)
        records, lows = paired_records()
        self.at("mood diagnosis depends")
        self.play(FadeOut(VGroup(title, *yrs, *gap, marker)), run_time=0.40)
        self.play(FadeOut(VGroup(card, bands), shift=LEFT * 0.65), FadeIn(records, shift=LEFT * 0.45),
                  Transform(reader, reading_window(0.85, 4.60)), run_time=1.08)

        low = lows[0]
        low_opacity = low.get_fill_opacity()
        self.at("which episodes occurred")
        self.play(Transform(reader, reading_window(*MATCH_WINDOW)), low.animate.set_fill(opacity=1), run_time=1.12)
        duration = span_bracket(LOW, 1.90, BLUE)
        self.at("how long they lasted")
        self.play(Create(duration), run_time=1.25)

        life = record_note("Daily life", -2.72, 0, width=2.15)
        self.at("how much they disrupted")
        self.play(FadeIn(life, shift=RIGHT * 0.82), run_time=1.52)
        need = record_note("Distress or impairment", -2.72, 0)
        self.at("both depressive disorders")
        self.play(FadeOut(duration), low.animate.set_fill(opacity=low_opacity), run_time=0.70)
        self.at("significant distress")
        self.play(swap(life, need, run_time=1.12))
        covers = history_covers()
        self.at("exclude any past")
        self.play(GrowFromEdge(covers[0], LEFT), GrowFromEdge(covers[1], LEFT),
                  Transform(reader, reading_window(-3.24, 3.85)), run_time=2.35)
        self.finish()


class S07BipolarHistories(SpokenScene):
    def construct(self):
        records, _ = paired_records()
        reader = reading_window(-3.24, 3.85)
        need = record_note("Distress or impairment", -2.72, 0)
        covers = history_covers()
        self.add(desk(), records, reader, need, covers)

        high = history_high()
        self.at("here is the difference")
        self.play(FadeOut(need), Transform(reader, reading_window(*HISTORY_WINDOW)),
                  FadeOut(covers, shift=LEFT * 0.70), run_time=1.08)
        self.play(GrowFromEdge(high, LEFT), run_time=1.25)
        mania_name = T("Mania", 31, AMBER).move_to(high.get_right() + RIGHT * 0.23, aligned_edge=LEFT)
        self.at("earlier mania")
        self.play(FadeIn(mania_name), run_time=0.85)
        ticket = diagnosis()
        self.at("bipolar i disorder")
        self.play(FadeIn(ticket, shift=RIGHT * 0.8), run_time=1.28)

        card, low, hypo, title, low_name, high_name = bipolar_example()
        self.at("bipolar ii disorder")
        self.play(FadeOut(VGroup(mania_name, ticket)), run_time=0.44)
        self.play(Transform(records, parked_records()), FadeOut(high), FadeIn(card, shift=LEFT * 0.70),
                  Transform(reader, reading_window(*SINGLE_WINDOW)), run_time=1.04)
        self.play(FadeIn(title), run_time=0.61)
        self.at("major depressive episode")
        self.play(GrowFromEdge(low, LEFT), run_time=0.90)
        self.play(FadeIn(low_name), run_time=0.53)
        self.at("hypomanic episode")
        self.play(GrowFromEdge(hypo, LEFT), run_time=0.99)
        self.play(FadeIn(high_name), run_time=0.57)
        offcut = excluded_mania()
        self.at("history of full mania")
        self.play(FadeIn(offcut, shift=UP * 0.32 + RIGHT * 0.44), run_time=1.35)
        self.finish()


class S08PredictGap(SpokenScene):
    def construct(self):
        card, low, high, title, low_name, high_name = bipolar_example()
        _, bands, criteria, blank, reader, years, gap, question = prediction()
        first_window = reading_window(*SINGLE_WINDOW)
        offcut = excluded_mania()
        parked = parked_records()
        self.add(desk(), first_window, parked, card, low, high, title, low_name, high_name, offcut)
        prior_bands = predict_strip((-0.85, 0.75))
        self.at("some histories")
        self.play(FadeOut(VGroup(title, low_name, high_name, offcut)), run_time=0.34)
        self.play(FadeOut(parked), ReplacementTransform(VGroup(high, low), VGroup(prior_bands[0], prior_bands[3])),
                  Transform(first_window, reading_window(-4.98, 4.98)), run_time=1.34)
        self.at("stay below full episode criteria")
        self.play(FadeIn(criteria), FadeIn(blank), run_time=1.24)
        self.at("keep returning")
        self.play(LaggedStart(*(GrowFromEdge(prior_bands[i], LEFT) for i in (1, 2, 4, 5)), lag_ratio=0.35),
                  Transform(first_window, reader), run_time=1.22)
        self.at("for two years")
        self.play(Create(years[0]), FadeIn(years[1]), run_time=1.18)
        self.at("slide in three months")
        self.play(Transform(prior_bands, bands), run_time=1.66)
        self.play(Create(gap[0]), FadeIn(gap[1]), run_time=1.00)
        self.at("would that long a break")
        insert = gap_insert()
        self.play(FadeIn(question, run_time=0.80), GrowFromCenter(insert, run_time=3.49, rate_func=linear))
        self.finish()


class S09PredictPause(NarratedScene):
    def construct(self):
        sheet, bands, criteria, blank, reader, years, gap, question = prediction()
        self.add(desk(), reader, sheet, bands, criteria, blank, *years, *gap, question, gap_insert())
        self.wait(self.narration_s)


class S10Cyclothymia(SpokenScene):
    def construct(self):
        sheet, bands, criteria, blank, reader, years, gap, question = prediction()
        insert = gap_insert()
        self.add(desk(), reader, sheet, bands, criteria, blank, *years, *gap, question, insert)
        title = heading("Cyclothymic disorder")
        self.at("yes")
        self.play(FadeOut(question), FadeOut(insert, rate_func=linear), run_time=0.55)
        self.at("adult cyclothymic disorder")
        self.play(FadeIn(title), run_time=1.14)

        longer = duration_rule((-4.82, 5.24), -2.67, "2 years or more", top=False, label_y=-3.30)
        self.at("milder highs and lows")
        self.play(FadeOut(criteria), run_time=0.68)
        self.at("for at least two years")
        self.play(Transform(years[0], longer[0]), swap(years[1], longer[1], run_time=1.58), run_time=1.58)

        halves = TwoPanel("½", "½", colors=(WINDOW, WINDOW), top=1.68, bottom=-1.68,
                          gap=0.20, width=10.72, size=42)
        halves.left_frame.set_fill("#4C6177", opacity=1)
        halves.right_frame.set_fill(PAPER, opacity=1)
        requirement = caption("Symptoms: at least half", size=32, y=2.33).shift(RIGHT * 0.90)
        self.at("symptoms are present", lead=0.68)
        folds = VGroup(halves.left_frame, halves.right_frame)
        halves_labels = VGroup(halves.left_head, halves.right_head)
        self.play(FadeOut(VGroup(*gap, years[0], longer[1])), FadeIn(requirement), run_time=0.31)
        self.play(FadeOut(VGroup(sheet, bands, blank)), GrowFromEdge(folds[0], RIGHT),
                  GrowFromEdge(folds[1], LEFT), FadeIn(halves_labels), run_time=0.65)
        self.at("a break longer than", lead=0.48)
        self.play(FadeOut(VGroup(folds, halves_labels, requirement)),
                  FadeIn(VGroup(sheet, bands, blank, *gap)), run_time=0.54)

        limit, limit_label, overhang = cyclothymia_gap_limit()
        self.at("two months falls outside", lead=0.41)
        self.play(Create(limit), FadeIn(limit_label), run_time=0.66)
        self.at("falls outside")
        self.play(Create(overhang), run_time=1.18)
        self.finish()


class S11SurveyWindows(SpokenScene):
    def construct(self):
        sheet, bands, _, blank, reader, _, gap, _ = prediction()
        title = heading("Cyclothymic disorder")
        limit = cyclothymia_gap_limit()
        self.add(desk(), reader, sheet, bands, blank, *gap, title, *limit)

        stack = survey_stack()
        self.at("to count these patterns")
        self.play(FadeOut(VGroup(*gap, title, *limit)), run_time=0.42)
        self.play(FadeOut(VGroup(sheet, bands, blank), shift=LEFT * 0.40),
                  FadeIn(stack[0][0], shift=RIGHT * 0.85), run_time=0.76)
        self.play(FadeIn(stack[0][1], shift=RIGHT * 0.60), run_time=0.83)
        interview = boxed_label("Same interview questions", TEXT, size=32, pad=0.18).move_to(point(-1.07, 0.62))
        self.at("same interview questions")
        self.play(FadeIn(stack[0][2], shift=RIGHT * 0.55), FadeIn(stack[1]), run_time=0.72)
        self.play(FadeIn(interview, shift=UP * 0.23), run_time=1.30)
        self.at("lifetime prevalence")
        life = heading("Lifetime prevalence")
        self.play(FadeOut(interview, shift=DOWN * 0.25),
                  Transform(reader, reading_window(-6.03, 5.88)), run_time=1.15)
        self.play(FadeIn(life), run_time=0.76)
        self.at("ever met criteria")
        self.play(Transform(reader, reading_window(-6.25, 6.02)), run_time=1.55)

        episodes, countries = survey_context(stack)
        lifetime_bar, lifetime_value = survey_rate(14.6)
        self.at("major depressive episodes", lead=0.95)
        self.play(FadeIn(episodes), FadeOut(stack[1][1]), run_time=0.52)
        self.at("14 .6")
        self.play(FadeIn(lifetime_value, shift=UP * 0.19), GrowFromEdge(lifetime_bar, LEFT), run_time=1.14)
        self.at("10 high -income countries")
        self.play(FadeIn(countries, shift=RIGHT * 0.22), run_time=1.31)

        past = heading("Past-year prevalence")
        past_bar, past_value = survey_rate(5.5)
        self.at("in those countries")
        self.play(FadeOut(lifetime_value), FadeOut(life),
                  Transform(reader, reading_window(-1.55, 5.65)), run_time=1.13)
        self.at("5 .5")
        self.play(FadeIn(past_value), FadeIn(past), Transform(lifetime_bar, past_bar),
                  Transform(reader, reading_window(-0.35, 5.65)), run_time=1.01)
        self.at("in the past year")
        self.play(Transform(reader, reading_window(0.57, 5.65)), run_time=1.20)
        self.finish()


class S12Return(SpokenScene):
    def construct(self):
        reader = reading_window(0.57, 5.65)
        stack = survey_stack()
        past_bar, past_value = survey_rate(5.5)
        stack[1].remove(stack[1][1]).add(past_bar)
        previous = VGroup(heading("Past-year prevalence"), past_value, *survey_context(stack))
        self.add(desk(), reader, stack, previous)
        records, lows = paired_records()
        self.at("back at the matching lows")
        self.play(FadeOut(previous), run_time=0.40)
        self.play(FadeOut(stack, shift=LEFT * 0.45), FadeIn(records, shift=LEFT * 0.52),
                  Transform(reader, reading_window(*MATCH_WINDOW)), run_time=1.04)
        self.at("widen the view")
        self.play(Transform(reader, reading_window(*HISTORY_WINDOW)), run_time=1.62)
        amber = history_high()
        self.at("earlier manic episode")
        self.play(GrowFromEdge(amber, LEFT), run_time=1.56)
        ticket = diagnosis()
        self.at("in the bipolar group")
        self.play(FadeIn(ticket, shift=RIGHT * 0.68), run_time=1.25)

        self.at("to read either record")
        broad = reading_window(-5.95, 4.83)
        self.play(Transform(reader, broad), records.animate.shift(RIGHT * 0.53),
                  amber.animate.shift(RIGHT * 0.53), ticket.animate.shift(RIGHT * 0.53), run_time=2.78)
        self.at("over time")
        self.play(Transform(reader, reading_window(-6.18, 5.64)),
                  amber.animate.set_fill(AMBER, opacity=1),
                  *(low.animate.set_fill(BLUE, opacity=1) for low in lows), run_time=1.30)
        effect = boxed_label("Daily life", TEXT, size=30, box=(2.15, RECORD_CHIP_HEIGHT), pad=0.12
                             ).move_to(point(1.87, RECORD_CHIP_Y))
        self.at("effects on daily life")
        self.play(FadeIn(effect, shift=RIGHT * 0.46), run_time=1.25)
        self.finish()


class S13End(EndCard):
    LINE = "Mood diagnosis follows each episode's type, duration, and impact."
