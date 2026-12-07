"""Genes, Experience, and Behavior."""

from decimal import Decimal
from runpy import run_path

from bp_parts import *
from bp_style import EndCard

# COLOR MAP
# Charcoal: stage and diagram grounds. Warm ivory: cue cards, text, unique experience + error.
# Teal: nerve and synaptic signals (reserved), and the neutral correlation measure.
# Amber: bodily stress. Violet: genes, gene reading, and the estimated genetic share.
# Use the companion chapter's drawings directly so the twins match its speaker.
companion = run_path(str(Path(__file__).resolve().parents[1] / "scenes.py"))
IVORY = companion["IVORY"]
AMBER = companion["AMBER"]
VIOLET = "#A888E0"
STAGE = companion["STAGE"]
SLATE = "#343A47"
WOOD = companion["WOOD"]
PAPER = "#363239"
PALE = "#CFC2AE"
COAT = "#8A829C"
PANEL_EDGE = "#746A6A"
ENVIRONMENT = "#949CAD"

TITLE = "Genes, Experience, and Behavior"
LESSON = "Neurotransmitters, Endocrine Signaling and Behavioral Genetics"
QUESTION = "Unique experiences alone?"

# Cognitive functions row and Falconer estimates from the lesson.
IDENTICAL = Decimal("0.710")
FRATERNAL = Decimal("0.441")
GAP = IDENTICAL - FRATERNAL
GENETIC = 2 * GAP
SHARED = IDENTICAL - GENETIC
UNIQUE = 1 - IDENTICAL

START, END = -5.35, 5.35
TOP, BOTTOM = 0.95, -1.12
TRACK_HEIGHT = 1.14
LEFT_TWIN, RIGHT_TWIN = -3.22, 3.22


def p(x, y):
    return np.array([x, y, 0.0])


def rectangle(w, h, x, y, fill, edge=None, radius=0):
    cls = RoundedRectangle if radius else Rectangle
    kwargs = {"corner_radius": radius} if radius else {}
    return cls(width=w, height=h, fill_color=fill, fill_opacity=1,
               stroke_color=edge or fill, stroke_width=2 if edge else 0,
               **kwargs).move_to(p(x, y))


def label(words, x, y, size=32, color=IVORY):
    return T(words, size, color).move_to(p(x, y))


def equation(words, size=46):
    return M(words, size, IVORY).move_to(p(0, -2.41))


def arithmetic(words, size=40):
    plate = rectangle(9.8, 1.1, 0, -2.32, STAGE, PANEL_EDGE, 0.15)
    return VGroup(plate, M(words, size, IVORY).move_to(plate))


def line(points, color, width=3):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        [p(x, y) for x, y in points])


def dot(x, y, size, color):
    return Dot(p(x, y), radius=size, color=color, stroke_width=0)


def stage():
    return Ellipse(width=12.78, height=6.43, stroke_width=0, fill_color=STAGE,
                   fill_opacity=1).move_to(p(0, -0.21))


def speaker(x):
    scene, held = companion["speaker_stage"](searching=x < 0)
    figure = VGroup(*scene[1:], held).scale(0.82, about_point=p(-2.64, -0.6))
    figure.shift(RIGHT * (x + 2.64))
    figure.eyes, figure.card, figure.hand = scene.eyes, held, scene.grip
    return figure


def heart():
    return companion["heart_icon"]().scale(0.64).move_to(p(-5.41, 1.12))


def recall(x, visible=True):
    # The physical cue card remains in the speaker's hand.
    panel = rectangle(2.84, 0.98, x, 2.73, BG, PALE, 0.14)
    point = VGroup(rectangle(2.46, 0.62, x, 2.73, IVORY, radius=0.13),
                   dot(x - 0.83, 2.73, 0.085, WOOD),
                   line([(x - 0.57, 2.73), (x + 0.85, 2.73)], WOOD, 5))
    if not visible:
        point.set_opacity(0.12)
    return VGroup(panel, point), point


def assessor(x):
    return companion["assessor"]().scale(0.63).move_to(p(x, -2.30))


def stage_assessor(x):
    color = "#626E84"
    body = rectangle(0.84, 0.65, x, -1.43, color, radius=0.24)
    neck = rectangle(0.30, 0.25, x, -1.10, color)
    head = Ellipse(width=0.56, height=0.64, fill_color=color, fill_opacity=1,
                   stroke_width=0).move_to(p(x, -0.83))
    return VGroup(body, neck, head)


def board():
    """The enlarged cue card. All its measured bars use the same origin and width."""
    surface = rectangle(12.23, 6.03, 0, -0.02, PAPER, PANEL_EDGE, 0.22)
    lip = line([(-5.87, 2.73), (-5.87, 2.92), (5.84, 2.92)], PALE, 2)
    return VGroup(surface, lip)


def variant_row(center, y, changed=(), width=8.85):
    backing = rectangle(width, 0.72, center, y, IVORY, radius=0.12)
    heights = (0.28, 0.47, 0.35, 0.43, 0.3, 0.47, 0.38, 0.29)
    ticks = VGroup()
    for i, height in enumerate(heights):
        x = center + (i - 3.5) * width / 9
        w = width * (0.025 if i in changed else 0.039)
        offset = 0.1 if i in changed else 0
        ticks.add(rectangle(w, height if i not in changed else 0.54 - height / 3,
                            x + offset, y, "#7553A4" if i not in changed else "#49346A",
                            radius=0.045))
    row = VGroup(backing, ticks)
    row.ticks = ticks
    return row


def home(x):
    return Polygon(p(x - 2.12, -1.65), p(x - 2.12, 0.56), p(x, 1.78),
                   p(x + 2.12, 0.56), p(x + 2.12, -1.65),
                   stroke_color=PALE, stroke_width=3, fill_color=STAGE, fill_opacity=1)


def unit_x(value):
    return START + (END - START) * float(value)


def segment(lo, hi, y, color, h=TRACK_HEIGHT):
    x0, x1 = unit_x(lo), unit_x(hi)
    return rectangle(x1 - x0, h, (x0 + x1) / 2, y, color)


def track(y):
    return rectangle(END - START, TRACK_HEIGHT + 0.02, 0, y, STAGE, PALE)


def bar_name(name, y):
    return label(name, START, y + 0.94, 34).align_to(p(START, 0), LEFT)


def number(words, x, y, color=IVORY, size=33):
    return M(words, size, color).move_to(p(x, y))


def bracket(lo, hi, y):
    a, b = unit_x(lo), unit_x(hi)
    return line([(a, y - 0.19), (a, y), (b, y), (b, y - 0.19)], IVORY, 3.6)


def predict_picture(asked=True):
    rail = track(TOP)
    fill = segment(0, IDENTICAL, TOP, TEAL)
    name = bar_name("Identical twins", TOP)
    measure = number(str(IDENTICAL), unit_x(IDENTICAL) - 0.96, TOP, STAGE, 36)
    full = number("1", END, TOP - 0.91)
    span = bracket(IDENTICAL, 1, TOP + 0.87)
    prompt = question_card(QUESTION, y=2.4, color=BG, size=33, left=0.12)
    question_backing = rectangle(prompt.width + 0.34, 0.63, prompt.get_x(), 2.4,
                                 IVORY, radius=0.13)
    question = VGroup(question_backing, prompt)
    gap_tone = "#0E1016" if asked else STAGE
    recess = segment(IDENTICAL, 1, TOP, gap_tone, h=TRACK_HEIGHT - 0.05)
    return rail, fill, name, measure, full, span, question, recess


def comparison_picture():
    return (track(TOP), segment(0, IDENTICAL, TOP, TEAL), bar_name("Identical twins", TOP),
            track(BOTTOM), segment(0, FRATERNAL, BOTTOM, TEAL), bar_name("Fraternal twins", BOTTOM))


def comparison_gap():
    y = -0.22
    left, right = unit_x(FRATERNAL), unit_x(IDENTICAL)
    span = line([(left, y - 0.18), (left, y), (right, y), (right, y + 0.18)], IVORY, 3.6)
    value = number(str(GAP), 0, 0, size=29).next_to(p((left + right) / 2, y), UP, buff=0.15)
    return span, value


def breakdown():
    genetic = segment(0, GENETIC, TOP, VIOLET)
    shared = segment(GENETIC, IDENTICAL, TOP, ENVIRONMENT)
    unique = segment(IDENTICAL, 1, TOP, IVORY)
    return genetic, shared, unique


def share_percent(value, lo, hi, size=33):
    return number(f"{value:.0%}", unit_x((lo + hi) / 2), TOP, STAGE, size)


class S00LinkAndQuestion(SpokenScene, TitleCard):
    TITLE = TITLE
    LESSON = LESSON

    def construct(self):
        left, right = speaker(LEFT_TWIN), speaker(RIGHT_TWIN)
        overlay, point = recall(LEFT_TWIN)
        ready, found = recall(RIGHT_TWIN, visible=False)
        stress = heart()
        self.add(stage(), left, overlay, stress)
        self.at("stress can")
        self.play(Indicate(stress, color=AMBER, scale_factor=1.12), run_time=0.88)
        self.at("disrupt recall")
        self.play(point.animate.set_opacity(0.16),
                  left.eyes.animate.shift(DOWN * 0.07), run_time=1.5)
        self.at("why might")
        card = left.card
        self.play(Rotate(card, -0.07, about_point=card.get_left()),
                  left.hand.animate.shift(DOWN * 0.07), run_time=0.7)
        self.play(Rotate(card, 0.07, about_point=card.get_left()), run_time=0.7)
        self.at("at a judged speech")
        self.play(FadeIn(assessor(0), shift=UP * 0.83), run_time=1.3)
        self.at("one loses her place")
        self.play(card.animate.shift(RIGHT * 0.38), run_time=0.95)
        self.at("her identical twin")
        self.play(FadeIn(right, shift=LEFT * 0.26), FadeIn(ready), run_time=1.03)
        self.at("remembers her points")
        self.play(found.animate.set_opacity(1), run_time=1.38)
        self.at("they share DNA")
        self.play(FadeOut(overlay), FadeOut(ready), FadeOut(stress), run_time=0.75)
        self.play(card.animate.shift(LEFT * 0.38), run_time=0.95)
        self.finish()


class S01Title(TitleCard):
    TITLE = TITLE
    LESSON = LESSON

    def construct(self):
        scene = VGroup(stage(), speaker(LEFT_TWIN), speaker(RIGHT_TWIN), assessor(0))
        shade = rectangle(12.8, 5.93, 0, 0.19, BG, radius=0.24).set_fill(opacity=0.79)
        headline = fit_text(self.TITLE, size=55, min_size=42, max_w=11.55,
                            font=TITLE_FONT, color=IVORY).move_to(p(0, 0.83))
        lesson = fit_text(self.LESSON, size=29, min_size=28, max_w=11.35,
                          color=IVORY).move_to(p(0, -0.18))
        rule = Line(p(-1.15, -0.77), p(1.15, -0.77), color=AMBER, stroke_width=4)
        title_backing = rectangle(11.92, 2.21, 0, 0.25, BG, radius=0.22)
        self.add(scene, shade, title_backing)
        self.play(FadeIn(headline), FadeIn(lesson), GrowFromCenter(rule), run_time=0.65)
        self.wait(1.35)


class S02TwinComparison(SpokenScene):
    def construct(self):
        podium = VGroup(stage(), speaker(LEFT_TWIN), speaker(RIGHT_TWIN))
        card = board()
        a, b = variant_row(0, 0.79), variant_row(0, -0.82).shift(RIGHT * 0.98)
        ident = label("Identical twins", 0, 2.18, 36)
        fraternal = label("Fraternal twins", 0, 2.18, 36)
        scope = scope_tag(size=28, color=IVORY)
        self.add(podium)
        self.at("researchers compare")
        self.play(FadeOut(podium), GrowFromCenter(card), run_time=1.25)
        self.play(FadeIn(a, shift=UP * 0.17), FadeIn(b, shift=DOWN * 0.17),
                  FadeIn(scope), run_time=1.55)
        self.at("identical twins")
        self.play(FadeIn(ident), run_time=0.63)
        self.at("share nearly all")
        self.play(b.animate.shift(LEFT * 0.98), run_time=0.98)
        joins = VGroup(*[Line(top.get_bottom() + DOWN * 0.17, bot.get_top() + UP * 0.17,
                               color=VIOLET, stroke_width=10)
                         for top, bot in zip(a.ticks, b.ticks)])
        self.play(LaggedStart(*[Create(join) for join in joins], lag_ratio=0.16), run_time=1.24)
        self.at("that differ among")
        self.play(FadeOut(joins), run_time=1.04)
        self.at("fraternal twins")
        self.play(swap(ident, fraternal, 0.76), run_time=0.76)
        self.at("share half on average")
        fraternal_row = variant_row(0, -0.82, changed=(1, 3, 4, 7))
        half = label("Half on average", 0, -1.75, 34, IVORY)
        matches = VGroup(*[Line(a.ticks[i].get_bottom() + DOWN * 0.16,
                                 fraternal_row.ticks[i].get_top() + UP * 0.16,
                                 color=VIOLET, stroke_width=3.8) for i in (0, 2, 5, 6)])
        self.play(Transform(b, fraternal_row), FadeIn(half), Create(matches), run_time=1.38)
        self.at("the model assumes")
        self.play(FadeOut(fraternal), FadeOut(half), FadeOut(matches), run_time=0.45)
        homes = VGroup(home(-2.6), home(2.6))
        self.play(Create(homes), run_time=0.79)
        self.bring_to_front(a, b)
        self.at("both twin types")
        pairs = VGroup(variant_row(-2.6, 0.36, width=3.64),
                       variant_row(-2.6, -0.69, width=3.64),
                       variant_row(2.6, 0.36, width=3.64),
                       variant_row(2.6, -0.69, changed=(1, 3, 4, 7), width=3.64))
        self.play(Transform(a, pairs[0]), Transform(b, pairs[3]), run_time=1.02)
        self.play(FadeIn(pairs[1]), FadeIn(pairs[2]), run_time=0.55)
        self.at("relevant to the trait")
        self.play(FadeIn(label("Equal trait-relevant environments", 0, 2.3, 35)), run_time=1.13)
        self.finish()


class S03Predict(SpokenScene):
    def construct(self):
        rail, fill, name, measure, full, span, question, recess = predict_picture(asked=False)
        marks = VGroup(dot(-3.48, 0.68, 0.31, TEAL), dot(-2.75, -0.67, 0.31, IVORY))
        link = Line(marks[0].get_center(), marks[1].get_center(),
                    color=PALE, stroke_width=6.5)
        rows = VGroup(rectangle(8.76, 0.5, 0, 0.68, SLATE, radius=0.17),
                      rectangle(8.76, 0.5, 0, -0.67, SLATE, radius=0.17))
        link.set_z_index(1)
        marks.set_z_index(2)
        tag = scope_tag(size=28, color=IVORY)
        board_shape = board()
        self.add(board_shape, rows)
        self.at("a correlation")
        self.play(FadeIn(marks), Create(link), FadeIn(tag), run_time=1.05)
        self.at("how closely")
        together = label("Scores move together", 0, 2.07, 38)
        self.play(VGroup(marks, link).animate.shift(RIGHT * 5.78), FadeIn(together), run_time=2.41)
        self.at("for higher -level thinking")
        self.play(FadeOut(rows), FadeOut(marks), FadeOut(link), FadeOut(tag), FadeOut(together), run_time=0.61)
        self.play(GrowFromEdge(rail, LEFT), run_time=1.45)
        self.at("identical twins")
        self.play(FadeIn(name), run_time=0.83)
        self.at("across many studies")
        self.play(FadeIn(full), run_time=1.3)
        self.at("correlate at 0")
        self.play(GrowFromEdge(fill, LEFT), run_time=1.77)
        self.add(measure)
        self.at("it falls short")
        self.play(Create(span), run_time=1.55)
        self.at("does that gap")
        self.add(recess)
        self.play(recess.animate.set_fill("#0E1016"), run_time=1.62)
        self.at("only experiences")
        self.play(FadeIn(question), run_time=3.48, rate_func=linear)
        self.finish()


class S04PredictPause(PredictPause):
    SECONDS = 4.5

    def construct(self):
        self.add(board(), *predict_picture())
        self.wait(self.SECONDS)


class S05Unique(SpokenScene):
    def construct(self):
        rail, fill, name, measure, full, span, question, recess = predict_picture()
        self.add(board(), rail, fill, name, measure, full, span, question, recess)
        answer = label("Unique experiences + error", 2.66, 2.4, 32)
        unique = segment(IDENTICAL, 1, TOP, IVORY)
        plate = rectangle(9.8, 1.1, 0, -2.32, STAGE, PANEL_EDGE, 0.15)
        lhs = M(f"1 − {IDENTICAL}", 40, IVORY).set_z_index(1)
        rhs = M(f"= {UNIQUE}", 40, IVORY).set_z_index(1)
        VGroup(lhs, rhs).arrange(RIGHT, buff=0.24).move_to(plate)
        self.at("the gap includes")
        self.play(FadeOut(question), recess.animate.set_fill(STAGE), run_time=0.45)
        self.at("unshared experiences")
        self.play(GrowFromEdge(unique, LEFT), run_time=1.30)
        self.at("and measurement error")
        self.play(FadeIn(answer), run_time=1.10)
        self.at("subtracting")
        self.play(FadeOut(span), FadeIn(plate), FadeIn(lhs, shift=UP * 0.15), run_time=1.00)
        self.at("leaves")
        self.play(FadeIn(rhs, shift=RIGHT * 0.12), run_time=0.45)
        self.at("29%")
        percent = share_percent(UNIQUE, IDENTICAL, 1, 40)
        self.play(swap(answer, percent, 0.80), run_time=0.80)
        self.finish()


class S06Genetic(SpokenScene):
    def construct(self):
        top, mz, ident, bottom, dz, frat = comparison_picture()
        n_mz = number(str(IDENTICAL), unit_x(IDENTICAL) - 0.91, TOP, STAGE, 35)
        n_dz = number(str(FRATERNAL), unit_x(FRATERNAL) - 0.91, BOTTOM, STAGE, 35)
        gap, length = comparison_gap()
        self.add(board(), top, mz, ident, n_mz)
        self.at("fraternal twins correlate")
        self.play(GrowFromEdge(bottom, LEFT), run_time=0.80)
        self.play(FadeIn(frat), run_time=0.50)
        self.at("at about 0")
        self.play(GrowFromEdge(dz, LEFT), run_time=0.60)
        self.at("about 0", nth=0)
        self.play(FadeIn(n_dz), run_time=0.55)
        self.at("the gap between")
        difference_block = segment(FRATERNAL, IDENTICAL, gap.get_y(), VIOLET, h=0.28)
        diff_lhs = M(f"{IDENTICAL} − {FRATERNAL}", 46, IVORY)
        diff_rhs = M(f"= {GAP}", 46, IVORY)
        diff_eq = VGroup(diff_lhs, diff_rhs).arrange(RIGHT, buff=0.26).move_to(p(0, -2.41))
        self.play(GrowFromEdge(difference_block, LEFT), FadeIn(diff_lhs, shift=UP * 0.25), run_time=1.05)
        self.remove(difference_block)
        self.add(gap)
        self.at("about 0", nth=1)
        self.play(FadeIn(diff_rhs, shift=RIGHT * 0.10), FadeIn(length),
                  mz.animate.set_fill("#65D0D1"), run_time=0.75)
        self.play(mz.animate.set_fill(TEAL), run_time=0.45)
        self.at("share half the")
        a = variant_row(0, 0.88, width=8.2)
        b = variant_row(0, -0.88, changed=(1, 3, 4, 7), width=8.2)
        bars = VGroup(top, mz, ident, bottom, dz, frat, n_mz, n_dz, gap, length)
        self.play(FadeOut(diff_eq), FadeOut(bars), run_time=0.40)
        tag = scope_tag(size=28, color=IVORY)
        self.play(FadeIn(a), FadeIn(b), FadeIn(tag), run_time=0.45)
        marked = VGroup(*[Line(a.ticks[i].get_bottom() + DOWN * 0.18,
                               b.ticks[i].get_top() + UP * 0.18,
                               stroke_color=VIOLET, stroke_width=5)
                          for i in (0, 2, 5, 6)])
        self.play(Create(marked), run_time=1.60)
        self.at("so this gap")
        self.play(FadeOut(a), FadeOut(b), FadeOut(marked), FadeOut(tag), run_time=0.38)
        self.play(FadeIn(bars), run_time=0.43)
        self.at("half the genetic share")
        rule = label("2 × (identical − fraternal)", 0, -2.56, 36)
        self.play(Write(rule), run_time=0.95)
        self.finish()


class S07Shared(SpokenScene):
    def construct(self):
        top, mz, ident, bottom, dz, frat = comparison_picture()
        n_mz = number(str(IDENTICAL), unit_x(IDENTICAL) - 0.91, TOP, STAGE, 35)
        n_dz = number(str(FRATERNAL), unit_x(FRATERNAL) - 0.91, BOTTOM, STAGE, 35)
        gap, gap_number = comparison_gap()
        rule = label("2 × (identical − fraternal)", 0, -2.56, 36)
        self.add(board(), top, mz, ident, bottom, dz, frat, n_mz, n_dz, gap, gap_number, rule)
        gene, shared, unique = breakdown()
        gene.shift(DOWN * (TOP - BOTTOM))
        first = segment(0, GAP, BOTTOM, VIOLET)
        second = segment(GAP, GENETIC, BOTTOM, VIOLET)
        sample = segment(FRATERNAL, IDENTICAL, gap.get_y(), VIOLET, h=0.28)
        dbl_lhs = M(f"2 × {GAP}", 46, IVORY)
        dbl_rhs = M(f"= {GENETIC}", 46, IVORY)
        dbl_eq = VGroup(dbl_lhs, dbl_rhs).arrange(RIGHT, buff=0.26).move_to(p(0, -2.41))
        herit_label = label("Heritability", unit_x(GENETIC / 2), BOTTOM + 0.22, 30, STAGE)
        about_54 = label("about 54%", unit_x(GENETIC / 2), BOTTOM - 0.24, 30, BG)
        self.at("double it")
        self.play(FadeOut(VGroup(bottom, dz, frat, n_dz, gap_number)), FadeIn(sample), run_time=0.35)
        self.play(TransformFromCopy(sample, first), TransformFromCopy(sample, second), run_time=0.70)
        self.remove(first, second)
        self.add(gene)
        self.at("heritability")
        self.play(FadeIn(herit_label), swap(rule, dbl_lhs, 0.70),
                  FadeOut(sample), FadeOut(gap), run_time=0.70)
        self.at("at about 54")
        self.play(FadeIn(dbl_rhs, shift=RIGHT * 0.10), FadeIn(about_54), run_time=0.65)
        self.at("what remains")
        reference_y = TOP + TRACK_HEIGHT / 2 + 0.16
        measured = number(str(IDENTICAL), n_mz.get_x(), ident.get_y() + 0.21, IVORY, 35)
        self.play(FadeOut(n_mz), ident.animate.shift(UP * 0.21),
                  mz.animate.stretch_to_fit_height(0.10).set_y(reference_y), run_time=0.35)
        p_unique = share_percent(UNIQUE, IDENTICAL, 1, 37)
        self.play(VGroup(gene, herit_label, about_54).animate.shift(UP * (TOP - BOTTOM)),
                  FadeIn(measured), GrowFromEdge(unique, LEFT), run_time=0.65)
        self.add(p_unique)
        self.at("identical twin")
        plate = rectangle(9.8, 1.1, 0, -2.32, STAGE, PANEL_EDGE, 0.15)
        sub_lhs = M(f"{IDENTICAL} − {GENETIC}", 40, IVORY).set_z_index(1)
        sub_rhs = M(f"= {SHARED}", 40, IVORY).set_z_index(1)
        VGroup(sub_lhs, sub_rhs).arrange(RIGHT, buff=0.22).move_to(plate)
        self.play(swap(dbl_eq, VGroup(plate, sub_lhs), 0.65), run_time=0.65)
        self.at("shared environment")
        shared_x = unit_x((GENETIC + IDENTICAL) / 2)
        shared_title = label("Shared environment", shared_x, -0.35, 30, IVORY)
        shared_pct = label("about 17%", shared_x, -0.82, 30, IVORY)
        shared_tick = Line(p(shared_x, -0.08), p(shared_x, 0.35), color=ENVIRONMENT, stroke_width=3)
        self.play(GrowFromEdge(shared, LEFT), FadeOut(mz), FadeOut(measured),
                  ident.animate.shift(DOWN * 0.21), FadeIn(shared_title),
                  Create(shared_tick), run_time=0.90)
        self.at("about 17")
        self.play(FadeIn(sub_rhs, shift=RIGHT * 0.10), FadeIn(shared_pct), run_time=0.55)
        self.finish()


class S08Heritability(SpokenScene):
    def construct(self):
        panel = board()
        gene, shared, unique = breakdown()
        rail = track(TOP)
        ident = bar_name("Identical twins", TOP)
        herit_label = label("Heritability", unit_x(GENETIC / 2), TOP + 0.22, 30, STAGE)
        about_54 = label("about 54%", unit_x(GENETIC / 2), TOP - 0.24, 30, BG)
        p_unique = share_percent(UNIQUE, IDENTICAL, 1, 37)
        shared_x = unit_x((GENETIC + IDENTICAL) / 2)
        shared_title = label("Shared environment", shared_x, -0.35, 30, IVORY)
        shared_pct = label("about 17%", shared_x, -0.82, 30, IVORY)
        shared_tick = Line(p(shared_x, -0.08), p(shared_x, 0.35), color=ENVIRONMENT, stroke_width=3)
        plate = rectangle(9.8, 1.1, 0, -2.32, STAGE, PANEL_EDGE, 0.15)
        sub_lhs = M(f"{IDENTICAL} − {GENETIC}", 40, IVORY)
        sub_rhs = M(f"= {SHARED}", 40, IVORY)
        sub_eq = VGroup(sub_lhs, sub_rhs).arrange(RIGHT, buff=0.22).move_to(plate)
        self.add(panel, rail, ident, gene, shared, unique, herit_label, about_54,
                 p_unique, shared_title, shared_pct, shared_tick, plate, sub_eq)
        self.at("how much")
        self.play(FadeOut(plate), FadeOut(sub_eq), FadeOut(ident), run_time=0.80)
        self.at("tracks genetic differences")
        self.play(shared.animate.set_fill("#605D63"), unique.animate.set_fill("#8D8783"),
                  gene.animate.set_fill("#BD9CF4"), run_time=1.00)
        self.at("one population")
        podiums = VGroup(stage(), speaker(LEFT_TWIN), speaker(RIGHT_TWIN))
        podiums.set_z_index(-2)
        contents = VGroup(rail, gene, shared, unique, herit_label, about_54,
                          p_unique, shared_title, shared_pct, shared_tick)
        wide_card = panel.copy().scale(0.79).stretch_to_fit_height(3.35).move_to(p(0, -1.46))
        self.play(FadeIn(podiums), Transform(panel, wide_card),
                  contents.animate.scale(0.79, about_point=p(0, TOP)).shift(DOWN * 2.30),
                  run_time=1.35)
        self.at("across a group")
        pop_label = label("A population, not one pair", 0, -0.38, 30, IVORY)
        self.play(FadeIn(pop_label), run_time=0.80)
        self.at("share nearly all")
        flash_a = variant_row(0, 2.05, width=3.1)
        flash_b = variant_row(0, 1.05, width=3.1)
        joins = VGroup(*[Line(top.get_bottom() + DOWN * 0.08, bot.get_top() + UP * 0.08,
                              color=VIOLET, stroke_width=6)
                         for top, bot in zip(flash_a.ticks, flash_b.ticks)])
        self.play(FadeIn(flash_a), FadeIn(flash_b), run_time=0.45)
        self.play(Create(joins), run_time=0.85)
        self.wait(0.60)
        self.play(FadeOut(flash_a), FadeOut(flash_b), FadeOut(joins), run_time=0.45)
        self.at("differences between")
        self.play(FadeOut(pop_label), run_time=0.50)
        self.at("unshared experience")
        unique_label = label("Unique experiences + error", 2.35, -0.38, 26, IVORY)
        self.play(gene.animate.set_fill("#655482"),
                  herit_label.animate.set_color(PALE),
                  about_54.animate.set_color(PALE),
                  unique.animate.set_fill(IVORY),
                  FadeIn(unique_label), run_time=1.00)
        self.at("29 percent")
        self.play(unique.animate.set_fill("#FFF5E2"),
                  Indicate(p_unique, color=GOLD, scale_factor=1.22), run_time=1.10)
        self.at("complex human behaviors")
        self.play(FadeOut(herit_label), FadeOut(about_54), FadeOut(p_unique),
                  FadeOut(unique_label), FadeOut(shared_title), FadeOut(shared_pct),
                  FadeOut(shared_tick), run_time=0.80)
        self.at("small contributions")
        area = gene.get_center()
        ticks = VGroup(*[rectangle(0.065, 0.13 + ((i * 5) % 7) * 0.053,
                                   area[0] + (i - 10.5) * 0.17, area[1], VIOLET, radius=0.021)
                         for i in range(22)])
        neutral = rectangle(gene.width, gene.height, area[0], area[1], STAGE)
        self.play(ReplacementTransform(gene, neutral), FadeOut(shared), FadeOut(unique),
                  FadeOut(rail), LaggedStart(*[FadeIn(t) for t in ticks], lag_ratio=0.07), run_time=1.25)
        self.at("many gene variants")
        target_strip = variant_row(0, -2.31, width=4.85)
        self.play(ReplacementTransform(VGroup(neutral, ticks), target_strip), FadeOut(podiums),
                  Transform(panel, board()), run_time=1.35)
        self.finish()


def food_patch():
    """Overhead view of the same card as a food patch."""
    mat = rectangle(11.14, 4.31, 0, -0.28, "#776B61", "#C1AB8A", 0.56)
    upper = rectangle(10.49, 1.65, 0, 0.76, "#4E473F", radius=0.45)
    lower = rectangle(10.49, 1.65, 0, -1.39, "#4E473F", radius=0.45)
    return VGroup(mat, upper, lower)


def larva(at):
    x, y, _ = at
    tail = VGroup(*[Ellipse(width=0.31, height=0.31 + 0.055 * i, stroke_width=0,
                            fill_color=PALE, fill_opacity=1).move_to(p(x - 0.58 + i * 0.145, y))
                    for i in range(4)])
    return VGroup(tail, dot(x, y, 0.22, IVORY), dot(x + 0.067, y + 0.056, 0.035, PAPER))


def trail(x0, x1, y, cycles):
    return ParametricFunction(
        lambda t: p(x0 + t * (x1 - x0), y + 0.37 * np.sin(t * TAU * cycles)),
        t_range=(0, 1, 0.025), color=IVORY, stroke_width=5,
    )


def crawl(path, animal, begin=0, end=1):
    route = path.copy()
    return AnimationGroup(
        ShowPartialTrail(path, begin, end),
        UpdateFromAlphaFunc(animal, lambda m, a: m.move_to(route.point_from_proportion(
            interpolate(begin, end, a)) + LEFT * 0.22)),
        rate_func=linear,
    )


class ShowPartialTrail(ShowPartial):
    """Trace the visible portion of a schematic animal route."""

    def __init__(self, path, begin, end):
        self.start_fraction, self.end_fraction = begin, end
        super().__init__(path, rate_func=linear, introducer=True)

    def _get_bounds(self, alpha):
        return 0, interpolate(self.start_fraction, self.end_fraction, alpha)


def gene_strip(at, width=3.62):
    return variant_row(at[0], at[1], width=width)


class S09Foraging(SpokenScene):
    def construct(self):
        panel, patch = board(), food_patch()
        strip = gene_strip(p(0, -2.31), width=4.85)
        self.add(panel, strip)
        self.at("animal studies")
        self.play(FadeIn(patch), strip.animate.move_to(p(-0.57, 2.37)).scale(0.68), run_time=0.94)
        long = trail(-4.33, 4.53, 0.78, 1.48)
        short = trail(-4.33, -1.8, -1.37, 0.7)
        rover = larva(long.get_start())
        sitter = larva(short.get_start())
        tag = scope_tag(size=28, color=IVORY)
        tag.move_to(p(4.89, -2.83))
        self.play(FadeIn(rover), FadeIn(sitter), FadeIn(tag), run_time=0.47)
        self.at("trace 1 gene")
        self.play(crawl(short, sitter), run_time=2.25)
        self.at("roaming fruit fly larvae")
        self.play(crawl(long, rover), run_time=1.39)
        self.at("higher activity of")
        pkg = boxed_label("Higher PKG activity", IVORY, size=29, fill_opacity=0.10).move_to(p(3.64, 2.37))
        self.play(FadeIn(pkg), run_time=1.36)
        self.at("their foraging gene")
        gene_name = label("Foraging gene", -3.98, 2.37, 30, VIOLET)
        self.play(FadeIn(gene_name), long.animate.set_stroke(VIOLET, width=13),
                  strip.animate.scale(1.1), run_time=0.93)
        self.at("giving short trail")
        starting_trail = short.copy()
        treated = sitter.copy()
        start = starting_trail.get_end()
        treated_route = ParametricFunction(
            lambda t: p(start[0] + t * (4.65 - start[0]),
                        start[1] + 0.26 * np.sin(t * TAU) + 0.45 * t),
            t_range=(0, 1, 0.025), color=IVORY, stroke_width=5,
        )
        treated_strip = gene_strip(p(0.54, -2.11), width=2.15).scale(0.7)
        self.play(FadeOut(pkg), FadeOut(gene_name), FadeOut(rover), FadeOut(long), run_time=0.52)
        self.play(sitter.animate.shift(UP * 2.15), short.animate.shift(UP * 2.15),
                  FadeIn(treated), FadeIn(starting_trail), TransformFromCopy(strip, treated_strip),
                  run_time=1.58)
        self.at("made them travel farther")
        self.play(crawl(treated_route, treated), run_time=1.75)
        self.finish()


def hive():
    shell = RoundedRectangle(width=5.27, height=4.65, corner_radius=0.62,
                             stroke_width=2.5, stroke_color=PANEL_EDGE,
                             fill_color="#494252", fill_opacity=1).move_to(p(-2.71, -0.16))
    entrance = RoundedRectangle(width=1.62, height=1.67, corner_radius=0.42,
                                 stroke_width=0, fill_color=STAGE, fill_opacity=1).move_to(p(-0.96, -0.64))
    exit_path = Polygon(p(0.07, -0.46), p(5.1, -1.23), p(5.1, -2.12), p(-0.65, -1.42),
                        stroke_width=0, fill_color="#776B61", fill_opacity=1)
    brood = VGroup()
    for i in range(2):
        for j in range(3):
            x, y = -4.45 + j * 0.72 + 0.32 * i, -0.49 - 0.66 * i
            cell = RegularPolygon(6, radius=0.35, stroke_color=PALE, stroke_width=2.5,
                                  fill_color=WOOD, fill_opacity=1).move_to(p(x, y))
            brood.add(VGroup(cell, Ellipse(width=0.28, height=0.16, color=IVORY,
                                          stroke_width=0, fill_opacity=1).move_to(p(x, y))))
    return VGroup(shell, exit_path, entrance, brood)


def bee(at):
    abdomen = Ellipse(width=0.91, height=0.52, stroke_width=0,
                      fill_color="#DDC891", fill_opacity=1)
    wings = VGroup(*[Ellipse(width=0.46, height=0.3, stroke_width=0,
                             fill_color=IVORY, fill_opacity=1).rotate(angle).move_to(p(x, 0.26))
                     for x, angle in ((-0.23, 0.64), (0.06, -0.53))])
    bands = VGroup(*[line([(x, -0.2), (x, 0.22)], "#51465A", 7.5) for x in (-0.17, 0.09)])
    head = dot(0.43, 0.03, 0.21, "#685E74")
    antennas = VGroup(line([(0.51, 0.16), (0.67, 0.31)], IVORY, 2.3),
                       line([(0.45, 0.17), (0.48, 0.35)], IVORY, 2.3))
    return VGroup(wings, abdomen, bands, head, antennas).move_to(at)


def reading_peak():
    # The lesson reports a peak around the transition. This unscaled schematic
    # encodes its timing only, with a smooth normalized bell to guide the eye.
    return ParametricFunction(
        lambda t: p(0.38 + 4.86 * t, 0.35 + 0.72 * np.exp(-((t - 0.60) / 0.21) ** 2)),
        t_range=(0, 1, 0.025), color=VIOLET, stroke_width=5.5,
    )


class S10Bees(SpokenScene):
    def construct(self):
        panel = board()
        patch = food_patch()
        strip = gene_strip(p(-3.21, 2.14)).scale(0.68)
        home_view = hive()
        worker = bee(p(-3.3, 0.35))
        tag = scope_tag(size=28, color=IVORY).move_to(p(4.89, -2.83))
        self.add(panel, patch, strip)
        self.bring_to_front(strip)
        self.at("a related gene")
        self.play(FadeOut(patch, shift=RIGHT * 0.62), FadeIn(home_view),
                  strip.animate.move_to(p(-2.82, 1.68)), run_time=1.54)
        title = label("Related foraging gene", -2.82, 2.57, 31, VIOLET)
        self.bring_to_front(strip)
        self.play(FadeIn(title), FadeIn(worker, shift=LEFT * 0.21), run_time=1.73)
        self.at("brain cells read it")
        trace = reading_peak()
        reading = label("Gene reading", 2.81, 1.6, 31, VIOLET)
        self.play(FadeIn(reading), FadeIn(tag), run_time=0.71)
        self.at("most actively around")
        self.play(Create(trace), worker.animate.shift(DOWN * 0.25 + RIGHT * 0.41),
                  run_time=1.56)
        self.at("from nursing to foraging")
        flight = CubicBezier(worker.get_center(), p(-1.68, -0.09), p(0.5, -1.86), p(4.38, -1.08))
        self.play(MoveAlongPath(worker, flight), run_time=2.05)
        self.at("in a separate experiment")
        young = bee(p(-3.31, 0.32))
        self.play(FadeOut(trace), FadeOut(reading), FadeOut(worker), run_time=0.53)
        self.play(FadeIn(young), run_time=0.66)
        self.at("activating the enzyme")
        activation = boxed_label("PKG activated", VIOLET, size=33, fill_opacity=0.12).move_to(p(2.61, 1.05))
        self.play(FadeIn(activation), run_time=1.3)
        self.at("forage early")
        flight = CubicBezier(young.get_center(), p(-1.87, -0.32), p(0.7, -1.79), p(4.38, -1.08))
        self.play(MoveAlongPath(young, flight), run_time=1.57)
        self.finish()


def rat(at, color=COAT, scale=1):
    # Side-view cartoon of a mother leaning over a pup.
    shape = Ellipse(width=2.78, height=1.41, stroke_width=0,
                    fill_color=color, fill_opacity=1).move_to(p(-0.28, 0.0))
    tail = CubicBezier(p(-1.44, -0.23), p(-2.55, -0.56), p(-2.48, 0.38), p(-2.92, 0.22),
                       color=color, stroke_width=8 * scale)
    ear = dot(0.43, 0.57, 0.33, color)
    muzzle = Ellipse(width=1.28, height=0.73, stroke_width=0,
                     fill_color=color, fill_opacity=1).rotate(-0.24).move_to(p(1.02, 0.07))
    face = VGroup(ear, muzzle, dot(0.99, 0.18, 0.07, STAGE), dot(1.61, -0.09, 0.1, IVORY))
    feet = VGroup(*[rectangle(0.62, 0.28, x, -0.66, color, radius=0.13) for x in (-0.84, 0.53)])
    subject = VGroup(tail, shape, feet, face).scale(scale).move_to(at)
    subject.face = face
    return subject


def tag_marker(at, angle=0):
    marker = Polygon(p(-0.28, -0.22), p(0.27, -0.22), p(0.43, 0),
                     p(0.27, 0.22), p(-0.28, 0.22), fill_opacity=1, fill_color=IVORY,
                     stroke_color=WOOD, stroke_width=2.5)
    return VGroup(marker, dot(0.24, 0, 0.056, WOOD)).rotate(angle).move_to(at)


def receptor_gene(y=-0.32):
    return gene_strip(p(2.92, y), width=4.06)


class S11Epigenetics(SpokenScene):
    def construct(self):
        panel = board()
        source = gene_strip(p(-2.82, 1.68)).scale(0.68)
        self.add(panel, source)
        self.at("chemical tags")
        self.play(source.animate.rotate(PI / 2).scale(1.83).move_to(p(-3.2, -0.12)), run_time=1.16)
        marker = tag_marker(p(-2.49, 0.58))
        self.play(FadeIn(marker, shift=LEFT * 0.25), run_time=0.57)
        self.at("how cells read a gene")
        before = rectangle(2.75, 0.6, 1.03, 0.58, "#C5AFDB", radius=0.12)
        self.play(FadeIn(before, shift=RIGHT * 0.52), run_time=1.17)
        self.at("its DNA sequence stays intact")
        dna = label("Same DNA sequence", -3.2, 2.44, 30, VIOLET)
        self.play(FadeIn(dna), run_time=1.33)
        self.at("that's epigenetics")
        title = label("Epigenetics", 1.48, 2.28, 40, VIOLET)
        reader = label("Gene reading changes", 1.65, -1.66, 32)
        copies = VGroup(*[rectangle(2.75, 0.39, x, 0.86 - 0.61 * i, "#C5AFDB", radius=0.09)
                          for i, x in enumerate((1.48, 1.92, 2.36))])
        self.play(FadeOut(before), FadeIn(title), run_time=0.52)
        self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.73) for c in copies], lag_ratio=0.28),
                  FadeIn(reader), run_time=1.64)
        self.at("in rats")
        mother = rat(p(-2.75, 0.18), scale=1.18)
        pup = rat(p(-0.43, -0.7), PALE, scale=0.45)
        gene = receptor_gene()
        tag = tag_marker(p(3.52, 0.24))
        self.play(FadeOut(VGroup(title, dna, copies, reader)), FadeIn(mother), FadeIn(pup),
                  ReplacementTransform(source, gene), ReplacementTransform(marker, tag), run_time=1.06)
        self.at("maternal care changes")
        self.play(Rotate(mother.face, -0.16, about_point=mother.face.get_left()),
                  Transform(tag, tag_marker(p(3.52, 0.24), angle=-0.36)), run_time=1.45)
        self.at("a gene for a receptor")
        named = label("Stress receptor gene", 2.92, 0.97, 32, VIOLET)
        self.play(FadeIn(named), run_time=1.08)
        self.at("helps break stress")
        icon = heart().scale(0.55).move_to(p(2.89, -1.31))
        self.play(FadeIn(icon), run_time=0.48)
        self.play(icon.animate.set_fill(opacity=0.43), run_time=1.05)
        self.at("a different mother")
        foster = rat(p(-2.75, 0.18), "#A69988", scale=1.18)
        self.play(FadeOut(mother, shift=LEFT * 1.23), FadeOut(icon), run_time=0.48)
        self.play(FadeIn(foster, shift=RIGHT * 1.23), run_time=0.63)
        self.at("tag followed her care")
        self.play(Rotate(foster.face, -0.16, about_point=foster.face.get_left()),
                  Transform(tag, tag_marker(p(3.24, 0.24), angle=0.34)), run_time=1.6)
        self.finish()


class S12Return(SpokenScene):
    def construct(self):
        panel = board()
        foster = rat(p(-2.75, 0.18), "#A69988", scale=1.18)
        foster.face.rotate(-0.16, about_point=foster.face.get_left())
        pup = rat(p(-0.43, -0.7), PALE, scale=0.45)
        gene = receptor_gene()
        tag = tag_marker(p(3.24, 0.24), angle=0.34)
        name = label("Stress receptor gene", 2.92, 0.97, 32, VIOLET)
        self.add(panel, foster, pup, gene, tag, name)
        self.at("Evidence")
        evidence = label("Evidence lacking", 0, -1.55, 34)
        self.play(FadeOut(tag, shift=UP * 0.14), FadeOut(foster), FadeOut(pup), FadeOut(name),
                  FadeIn(evidence), run_time=0.53)
        self.play(gene.animate.move_to(p(0, 0.45)), run_time=1.27)
        self.at("human eggs or sperm")
        limit = label("Human inheritance of tags", 0, 1.95, 35)
        self.play(FadeIn(limit), run_time=1.13)
        self.at("at the podium")
        self.clear()
        left, right = speaker(LEFT_TWIN), speaker(RIGHT_TWIN)
        self.add(stage(), left, right)
        self.at("different experiences")
        a, b = stage_assessor(-1.38), stage_assessor(5.06)
        self.play(FadeIn(a), FadeIn(b), run_time=1.62)
        self.at("how each twin reads")
        a_recall, faded = recall(LEFT_TWIN)
        b_recall, found = recall(RIGHT_TWIN, visible=False)
        self.play(FadeIn(a_recall), FadeIn(b_recall),
                  left.eyes.animate.shift(RIGHT * 0.11), right.eyes.animate.shift(RIGHT * 0.11), run_time=1.52)
        self.at("for the twin who feels")
        stress = heart()
        self.play(GrowFromCenter(stress), left.eyes.animate.shift(DOWN * 0.08), run_time=0.83)
        self.at("stress can make recall")
        self.play(Indicate(stress, color=AMBER, scale_factor=1.12),
                  faded.animate.set_opacity(0.16), found.animate.set_opacity(1),
                  left.card.animate.shift(RIGHT * 0.12), run_time=1.46)
        self.finish()


class S13End(EndCard):
    LINE = "Heritability estimates the genetic share of\ndifferences within a population and setting."
