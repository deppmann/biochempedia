"""Stress Duration and Coping, on the campus study desk.

COLOUR MAP
Warm white: body, evidence, and words. Navy: desk and paper.
Teal: deadlines, demands, and stakes. Green: resources, plans, and support.
Blue: the fast nerve response. Gold: the slower hormone response.
"""

from bp_parts import *
from bp_style import EndCard

PAGE_X = -2.75
SIDE_X = 3.34
PAGE_TOP = 2.91
DESK = "#263C52"
PAPER = "#354E67"
PAPER_BACK = "#192C40"
SLIP = "#203449"
EDGE = "#688298"
RULE = "#7896AC"
INK = "#B6C9DA"
WHITE_INK = "#FFF1DF"
BODY_INK = "#415B73"
BODY_ACTIVE = "#7B5B3D"
PLANNED_PAPER = "#376472"
QUESTION = "What can you change?"
PENCIL_WAIT = np.array([-5.35, -0.48, 0])
PENCIL_WRITTEN = np.array([-1.70, -0.48, 0])
DAY_Y = (0.78, -0.49, -1.75)


def pt(x, y):
    return np.array([x, y, 0.0])


def rounded(w, h, x, y, fill=PAPER, rim=EDGE, radius=0.21):
    return RoundedRectangle(width=w, height=h, corner_radius=radius, stroke_width=1.6,
                            stroke_color=rim, fill_color=fill, fill_opacity=1).move_to(pt(x, y))


def stroke(x1, y1, x2, y2, color=RULE, width=2):
    return Line(pt(x1, y1), pt(x2, y2), color=color, stroke_width=width)


def words(text, x, y, size=32, color=WHITE_INK, weight=NORMAL):
    return T(text, size, color, weight=weight, line_spacing=0.85).move_to(pt(x, y))


def desk():
    """The writing surface and the edges of the two stacked campus handouts."""
    surface = rounded(13.2, 7.12, 0, 0, DESK, "#425A70", 0.34)
    back = rounded(6.88, 5.36, PAGE_X + 0.07, 0.14, PAPER_BACK, PAPER_BACK)
    base = rounded(6.88, 5.36, PAGE_X, 0.23)
    return VGroup(surface, back, base)


def sheet_edge(color):
    x = PAGE_X - 3.44
    return VGroup(stroke(x + 0.37, PAGE_TOP - 0.34, x + 1.00, PAGE_TOP - 0.34, color, 4),
                  stroke(x + 1.14, PAGE_TOP - 0.34, x + 1.42, PAGE_TOP - 0.34, color, 4))


def rules(x, y, widths, gap=0.21, color=RULE):
    """Unlettered handwriting on the stationery, with no numerical meaning."""
    return VGroup(*[stroke(x, y - i * gap, x + w, y - i * gap, color, 3)
                    for i, w in enumerate(widths)])


def calendar():
    card = rounded(4.75, 1.90, SIDE_X, 1.67, PAPER_BACK)
    rings = VGroup(*[stroke(x, 2.42, x, 2.69, WHITE_INK, 3) for x in (1.37, 5.31)])
    leaves = VGroup(*[rounded(0.83, 0.43, x, 1.12, PAPER, "#5A7991", 0.09)
                      for x in (1.82, 2.83, 3.84, 4.85)])
    return VGroup(card, rings, leaves)


def date_label(text):
    return words(text, SIDE_X, 1.93, 32, TEAL, SEMIBOLD)


def deadline(x=SIDE_X, y=-1.15, w=4.75, h=1.55):
    slip = rounded(w, h, x, y, PAPER_BACK, TEAL)
    lab = words("Deadline", x, y, 34, TEAL, SEMIBOLD)
    return VGroup(slip, lab)


def scope():
    return scope_tag("Schematic", size=28, color=WHITE_INK).shift(LEFT * 0.23 + UP * 0.06)


def body_map():
    """The same torso and head as Appraisal and the Stress Response."""
    head = Ellipse(width=1.27, height=1.48, color=RULE, stroke_width=2.6,
                   fill_color=BODY_INK, fill_opacity=1).move_to(pt(-2.52, 1.71))
    trunk = VMobject(stroke_color=RULE, stroke_width=3, fill_color=BODY_INK, fill_opacity=1)
    trunk.set_points_smoothly([
        pt(-2.09, 1.23), pt(-1.85, 1.03), pt(-1.12, 0.80), pt(-0.48, 0.36),
        pt(-0.78, -0.17), pt(-1.14, -0.53), pt(-1.17, -1.51), pt(-0.98, -2.16),
        pt(-4.07, -2.16), pt(-3.83, -1.56), pt(-3.85, -0.53), pt(-4.25, -0.17),
        pt(-4.57, 0.35), pt(-3.96, 0.80), pt(-3.10, 1.07), pt(-2.94, 1.23),
    ])
    trunk.close_path()
    lane = body_route().set_stroke(RULE, 3)
    return VGroup(head, trunk, lane)


def body_route():
    path = VMobject()
    path.set_points_as_corners([pt(-2.47, 1.50), pt(-2.47, -0.46), pt(-1.13, -0.50)])
    return path


def signal(color):
    halo = Circle(radius=0.49, stroke_width=0, fill_color=color, fill_opacity=0.52)
    core = Dot(radius=0.24, color=color)
    return VGroup(halo, core).move_to(body_route().get_start())


def fuel():
    return VGroup(*[Dot(pt(PAGE_X + x, -0.24 + y), radius=0.21, color=BLUE)
                    for x, y in ((-1.16, 0.06), (-0.78, -0.10), (0.70, 0.01), (1.09, 0.15))])


def crease():
    fold = Polygon(pt(-1.37, -2.42), pt(-0.75, -1.45), pt(0.67, -2.06), pt(0.24, -2.42),
                   fill_color=GOLD, fill_opacity=0.40, stroke_width=0)
    joint = VMobject(stroke_color=GOLD, stroke_width=3.6).set_points_as_corners(
        [pt(-1.37, -2.42), pt(-0.75, -1.45), pt(-0.36, -1.96), pt(0.67, -2.06)])
    return VGroup(fold, joint)


def hook_desk():
    return desk(), sheet_edge(INK), body_map(), calendar(), deadline()


def shield(x, angle=0):
    top = 0.94
    plate = VMobject(stroke_color=WHITE_INK, stroke_width=3.8, fill_color=TEXT, fill_opacity=0.13)
    plate.start_new_path(pt(x, top + 0.31))
    plate.add_cubic_bezier_curve_to(pt(x + 0.43, top + 0.11), pt(x + 0.64, top - 0.02), pt(x + 0.98, top - 0.04))
    plate.add_cubic_bezier_curve_to(pt(x + 0.99, top - 1.08), pt(x + 0.72, top - 1.58), pt(x, top - 1.91))
    plate.add_cubic_bezier_curve_to(pt(x - 0.72, top - 1.58), pt(x - 0.99, top - 1.08), pt(x - 0.98, top - 0.04))
    plate.add_cubic_bezier_curve_to(pt(x - 0.64, top - 0.02), pt(x - 0.43, top + 0.11), pt(x, top + 0.31))
    spine = stroke(x, top - 0.12, x, top - 1.38, INK, 2)
    pin = Dot(pt(x, top + 0.30), radius=0.085, color=WHITE_INK)
    paddle = VGroup(plate, spine).rotate(angle, about_point=pin.get_center())
    return VGroup(paddle, pin)


def defenses(lowered=False):
    cell = shield(-4.36, -0.48 if lowered else 0)
    antibody = shield(-1.19, 0.48 if lowered else 0)
    names = VGroup(words("Cell defenses", -4.36, 1.79, 30),
                   words("Antibody\ndefenses", -1.19, 1.88, 30))
    return cell, antibody, names


def research_foot():
    line = rounded(5.13, 0.87, PAGE_X, -1.66, "#3D5269", "#7E94A8")
    entry = words("Stress history observed", PAGE_X, -1.66, 30)
    return VGroup(line, entry)


def cold_result():
    return words("More clinical colds", PAGE_X, 0.36, 40)


def pencil(tip):
    shaft = Polygon(pt(0.30, 0.092), pt(1.40, 0.092), pt(1.40, -0.092), pt(0.30, -0.092),
                    stroke_width=0, fill_color="#E7B88F", fill_opacity=1)
    wood = Polygon(ORIGIN, pt(0.30, 0.092), pt(0.30, -0.092), stroke_width=0,
                   fill_color=WHITE_INK, fill_opacity=1)
    lead = Polygon(ORIGIN, pt(0.09, 0.027), pt(0.09, -0.027), stroke_width=0,
                   fill_color=PAPER_BACK, fill_opacity=1)
    cap = rounded(0.25, 0.181, 1.50, 0.0, "#C88483", "#C88483", radius=0.035)
    return VGroup(shaft, wood, lead, cap).rotate(0.23, about_point=ORIGIN).shift(tip)


def thought():
    bubble = rounded(4.75, 1.89, SIDE_X, -1.12, SLIP, INK, 0.39)
    tail = VGroup(Dot(pt(1.13, -1.90), radius=0.11, color=INK),
                  Dot(pt(0.86, -2.12), radius=0.062, color=INK))
    return VGroup(bubble, tail)


def moon():
    shape = VMobject(stroke_color=WHITE_INK, stroke_width=3, fill_color=WHITE_INK, fill_opacity=0.92)
    x, y = -4.59, 0.28
    shape.start_new_path(pt(x + 0.11, y + 1.03))
    shape.add_cubic_bezier_curve_to(pt(x - 1.42, y + 0.82), pt(x - 1.21, y - 1.43), pt(x + 0.42, y - 0.83))
    shape.add_cubic_bezier_curve_to(pt(x + 0.73, y - 0.70), pt(x + 0.95, y - 0.41), pt(x + 0.99, y - 0.15))
    shape.add_cubic_bezier_curve_to(pt(x + 0.25, y - 0.47), pt(x - 0.28, y + 0.27), pt(x + 0.11, y + 1.03))
    return shape


def heart():
    x, y = -1.21, 0.27
    shape = VMobject(stroke_color=WHITE_INK, stroke_width=3, fill_color=WHITE_INK, fill_opacity=0.25)
    shape.start_new_path(pt(x, y - 0.93))
    shape.add_cubic_bezier_curve_to(pt(x - 0.38, y - 0.60), pt(x - 1.33, y + 0.01), pt(x - 1.07, y + 0.56))
    shape.add_cubic_bezier_curve_to(pt(x - 0.88, y + 1.05), pt(x - 0.31, y + 1.07), pt(x, y + 0.57))
    shape.add_cubic_bezier_curve_to(pt(x + 0.31, y + 1.07), pt(x + 0.88, y + 1.05), pt(x + 1.07, y + 0.56))
    shape.add_cubic_bezier_curve_to(pt(x + 1.33, y + 0.01), pt(x + 0.38, y - 0.60), pt(x, y - 0.93))
    return shape


def report_head():
    return words("Overdue lab report", PAGE_X, 1.94, 36, TEAL, SEMIBOLD)


def sections():
    return VGroup(*[rules(-5.36, y, (3.36, 2.61, 3.03) if i == 0 else (3.36, 2.42), gap=0.24)
                    for i, y in enumerate((0.99, -0.37, -1.58))])


def day_tab(x, y):
    mark = rounded(1.08, 0.53, x, y, "#527954", GREEN, 0.07)
    tab = stroke(x - 0.19, y, x + 0.19, y, GREEN, 3.1)
    return VGroup(mark, tab)


def plan_title():
    plan = boxed_label("Problem-focused coping", GREEN, size=30, pad=0.22, fill_opacity=1)
    plan.box.set_fill("#293D37")
    return plan.move_to(pt(SIDE_X, -1.63))


def working_dates():
    return words("Daily steps", SIDE_X, 1.93, 32, GREEN, SEMIBOLD)


def report_ready():
    return sheet_edge(TEAL), report_head(), sections(), VGroup(*[day_tab(-0.20, y) for y in DAY_Y])


def blank_report():
    prior = rules(-5.35, 0.78, (4.15, 3.38, 3.83), gap=0.27)
    baseline = stroke(-5.35, -0.63, -0.36, -0.63, "#486278", 2)
    return VGroup(prior, baseline)


def message():
    backdrop = rounded(4.75, 1.51, SIDE_X, -0.28, SLIP, "#7B9BB4")
    envelope = Polygon(pt(1.32, -0.41), pt(1.32, -0.12), pt(1.79, -0.12), pt(1.79, -0.41),
                       fill_opacity=0, stroke_width=2, stroke_color=INK)
    seam = VMobject(stroke_color=INK, stroke_width=2).set_points_as_corners(
        [pt(1.34, -0.14), pt(1.56, -0.29), pt(1.77, -0.14)])
    lab = words("Reply pending", 3.73, -0.27, 31)
    return VGroup(backdrop, envelope, seam, lab)


def open_outcome():
    slip = rounded(4.75, 0.82, SIDE_X, -1.73, BG, TEAL)
    label = words("Outcome still open", SIDE_X, -1.73, 31)
    return VGroup(slip, label)


def emotion_plan():
    cover = rounded(4.75, 0.84, SIDE_X, -2.79, "#293F3A", GREEN)
    name = words("Emotion-focused coping", SIDE_X, -2.79, 29, GREEN)
    return VGroup(cover, name)


def prompt():
    return question_card(QUESTION, y=-1.74, color=WHITE_INK, size=34, max_w=4.22).set_x(SIDE_X)


def prompt_backing():
    return rounded(4.75, 0.90, SIDE_X, -1.74, "#547088", "#718AA1", 0.18)


def waiting_desk(tip=PENCIL_WAIT):
    return desk(), sheet_edge(TEAL), report_head(), blank_report(), message(), pencil(tip)


def written_line():
    return Line(PENCIL_WAIT, PENCIL_WRITTEN, color=INK, stroke_width=3.5)


def revision_face():
    revised = words("Outcome still open", PAGE_X, 0.18, 37, TEAL, SEMIBOLD)
    pad = rounded(5.20, 3.22, PAGE_X, 0.09, "#20384A", TEAL)
    return pad, revised


def summary_sheet():
    border = rounded(5.78, 3.56, PAGE_X, 0.28, "#1B3045", INK)
    outcome = words("Mostly psychological\noutcomes", PAGE_X, 0.83, 33)
    caution = boxed_label("Results varied", WHITE_INK, size=29, pad=0.19).move_to(pt(PAGE_X, -0.62))
    return border, outcome, caution


def mindfulness_layout():
    title = words("Mindfulness trials", PAGE_X, 1.98, 37, WHITE_INK, SEMIBOLD)
    flaps = [rounded(5.83, 1.57, PAGE_X, y, "#263B50", INK) for y in (0.65, -1.20)]
    heads = [words("Anxiety, depression, pain", PAGE_X, 0.97, 30),
             words("General stress", PAGE_X, -0.88, 30)]
    findings = [words("Small to moderate drops", PAGE_X, 0.40, 30, WHITE_INK),
                words("Weaker evidence", PAGE_X, -1.45, 30, INK)]
    strong = stroke(-4.75, 0.06, -1.10, 0.06, WHITE_INK, 4.4)
    weak = DashedLine(pt(-4.75, -1.79), pt(-3.62, -1.79), dash_length=0.22,
                      dashed_ratio=0.62, color=WHITE_INK, stroke_width=2.9, stroke_opacity=0.62)
    return title, flaps, heads, findings, (strong, weak)


def partner():
    base = rounded(4.75, 1.57, SIDE_X, -1.00, "#294C4B", GREEN)
    heading = words("Partner message", SIDE_X, -0.78, 31, GREEN, SEMIBOLD)
    marks = rules(2.32, -1.26, (2.07,), color=GREEN)
    return base, heading, marks


def report_shield():
    """A support shield around the report's writing area, below its heading."""
    shield = VMobject(stroke_color=GREEN, stroke_width=4.8, fill_color=GREEN, fill_opacity=0.15)
    shield.start_new_path(pt(PAGE_X, 1.47))
    shield.add_cubic_bezier_curve_to(pt(-1.81, 1.37), pt(-0.88, 1.02), pt(0.15, 1.05))
    shield.add_cubic_bezier_curve_to(pt(0.10, -0.20), pt(0.12, -1.67), pt(-0.36, -1.96))
    shield.add_cubic_bezier_curve_to(pt(-0.88, -2.18), pt(-2.06, -2.28), pt(PAGE_X, -2.34))
    shield.add_cubic_bezier_curve_to(pt(-3.56, -2.28), pt(-5.35, -2.20), pt(-5.58, -1.96))
    shield.add_cubic_bezier_curve_to(pt(-5.70, -1.55), pt(-5.71, 0.05), pt(-5.71, 1.05))
    shield.add_cubic_bezier_curve_to(pt(-4.64, 1.05), pt(-3.68, 1.37), pt(PAGE_X, 1.47))
    shield.close_path()
    return shield


class S00Hook(SpokenScene):
    def construct(self):
        paper, edge, body, dates, due = hook_desk()
        fast = signal(BLUE)
        self.add(paper, edge, body)
        self.at("stress can help")
        self.play(MoveAlongPath(fast, body_route()), FadeIn(due, shift=LEFT * 0.60),
                  body[1].animate.set_fill("#417C9A"), run_time=1.65)
        self.play(FadeOut(fast, scale=0.5), body[1].animate.set_fill(BODY_INK), run_time=0.35)
        slow = signal(GOLD)
        self.at("what happens when")
        self.play(FadeIn(dates, shift=UP * 0.62), MoveAlongPath(slow, body_route()),
                  body[1].animate.set_fill("#3E4548"), run_time=2.19, rate_func=linear)

        self.at("a short burst")
        fast = signal(BLUE)
        self.play(MoveAlongPath(fast, body_route()), body[1].animate.set_fill("#417C9A"),
                  run_time=1.31, rate_func=linear)
        self.at("deliver fuel")
        supply = fuel()
        self.play(LaggedStart(*[GrowFromCenter(d) for d in supply], lag_ratio=0.30),
                  FadeOut(fast), run_time=1.09)
        self.at("when the response")
        another = signal(GOLD)
        self.play(MoveAlongPath(another, body_route()), FadeOut(supply),
                  body[1].animate.set_fill(BODY_ACTIVE), run_time=2.60, rate_func=linear)
        self.at("can add physical")
        wear = crease()
        self.play(Create(wear), FadeOut(another), run_time=1.36)
        self.at("that wear is")
        name = boxed_label("Allostatic load", GOLD, size=34, pad=0.23, fill_opacity=1)
        name.box.set_fill(BG)
        place_label(name, wear, dirs=(DOWN,), buff=0.20)
        self.play(FadeIn(name, shift=UP * 0.10), run_time=0.69)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Stress and Coping"
    TITLE = "Stress Duration and Coping"

    def construct(self):
        paper, edge, body, dates, due = hook_desk()
        body[1].set_fill(BODY_ACTIVE)
        slow = signal(GOLD).move_to(body_route().get_end())
        card = rounded(10.28, 2.13, -0.32, 0.37, BG, TEAL, 0.22)
        self.add(paper, edge, body, dates, due, slow, crease(), card)
        title = T(self.TITLE, size=49, color=WHITE_INK, font=TITLE_FONT).move_to(pt(-0.32, 0.65))
        lesson = words(self.LESSON, -0.32, -0.13, 28, INK)
        self.play(FadeIn(title, shift=UP * 0.10), FadeIn(lesson), run_time=0.27)
        self.wait(1.40)
        self.play(FadeOut(title), FadeOut(lesson), run_time=0.20)
        self.play(FadeOut(card), run_time=0.13)


class S02ImmunityOverTime(SpokenScene):
    def construct(self):
        paper, edge, body, dates, due = hook_desk()
        body[1].set_fill(BODY_ACTIVE)
        slow = signal(GOLD).move_to(body_route().get_end())
        wear = crease()
        self.add(paper, edge, body, dates, due, slow, wear)
        cell, antibody, names = defenses()
        schematic = scope()
        self.at("immune defenses change")
        self.play(FadeOut(body), FadeOut(due), FadeOut(slow), FadeOut(wear), run_time=0.65)
        self.play(DrawBorderThenFill(cell), DrawBorderThenFill(antibody), FadeIn(schematic), run_time=1.10)
        self.play(FadeIn(names), run_time=0.55)

        self.at("during exam weeks")
        exam = date_label("Exam week")
        self.play(FadeIn(exam, shift=UP * 0.18), run_time=0.70)
        self.at("linked to weaker", lead=0.43)
        self.play(Rotate(cell[0], angle=-0.48, about_point=cell[1].get_center()), run_time=1.36)
        self.at("while antibody defenses")
        self.play(Indicate(antibody[0], color=WHITE_INK, scale_factor=1.02), run_time=1.43)

        self.at("with stressors lasting")
        months = date_label("Months")
        self.play(swap(exam, months, run_time=1.23),
                  Rotate(cell[0], angle=0.48, about_point=cell[1].get_center()), run_time=1.23)
        self.at("both weakened", lead=0.37)
        self.play(Rotate(cell[0], angle=-0.48, about_point=cell[1].get_center()),
                  Rotate(antibody[0], angle=0.48, about_point=antibody[1].get_center()), run_time=1.35)

        self.at("that gives researchers")
        self.play(FadeOut(names), run_time=0.50)
        self.at("look beyond immune")
        note = rounded(5.20, 2.85, PAGE_X, 0.33, "#21384A", INK)
        self.play(FadeOut(cell, scale=0.62), FadeOut(antibody, scale=0.62),
                  GrowFromCenter(note), run_time=1.48)
        self.at("track actual illness")
        self.play(Write(words("Track actual illness", PAGE_X, 0.50, 37)),
                  note.animate.set_fill("#39546C"), run_time=1.42)
        self.finish()


class S03IllnessEvidence(SpokenScene):
    def construct(self):
        paper, edge, _, dates, _ = hook_desk()
        note = rounded(5.20, 2.85, PAGE_X, 0.33, "#39546C", INK)
        track = words("Track actual illness", PAGE_X, 0.50, 37)
        months = date_label("Months")
        schematic = scope()
        self.add(paper, edge, dates, months, note, track, schematic)
        self.at("in common cold studies")
        self.play(FadeOut(track), FadeOut(months), run_time=0.43)
        self.play(note.animate.set_fill("#253D54"), run_time=0.95)
        dose = words("Same virus dose", PAGE_X, 0.55, 39)
        self.at("healthy adults", lead=0.31)
        self.play(Write(dose), note.animate.set_fill("#3C556C"), run_time=1.60)
        self.at("then watched for")
        observe = rules(-4.62, -0.40, (3.62, 2.80), gap=0.27, color=INK)
        self.play(LaggedStart(*[Create(line) for line in observe], lag_ratio=0.5),
                  note.animate.set_fill("#21384A"), run_time=1.46)

        self.at("severe stress lasting")
        longer = date_label("A month or longer")
        self.play(FadeIn(longer), dates[0].animate.set_fill("#315564"), run_time=1.25)
        self.at("was linked to", lead=0.37)
        self.play(swap(dose, cold_result(), run_time=1.15), FadeOut(observe),
                  note.animate.set_fill("#3C556C"), run_time=1.15)

        self.at("researchers recorded the")
        foot = research_foot()
        self.play(GrowFromEdge(foot[0], LEFT), run_time=1.04)
        self.play(Write(foot[1]), run_time=1.01)
        self.at("other differences could")
        self.play(foot[0].animate.set_fill("#4B657D"), note.animate.set_fill("#23384B"), run_time=1.20)
        self.finish()


class S04OtherOutcomes(SpokenScene):
    def construct(self):
        paper, edge, _, dates, _ = hook_desk()
        note = rounded(5.20, 2.85, PAGE_X, 0.33, "#23384B", INK)
        foot = research_foot()
        foot[0].set_fill("#4B657D")
        cold = VGroup(cold_result(), foot)
        schematic = scope()
        self.add(paper, edge, dates, note, cold, schematic)
        self.at("stress also reaches")
        self.play(FadeOut(cold), run_time=0.62)
        due = words("Deadline", PAGE_X, 1.71, 38, TEAL, SEMIBOLD)
        source = rules(-5.15, 0.57, (4.70, 3.55, 4.27), gap=0.40, color=INK)
        edge_teal = sheet_edge(TEAL)
        self.play(FadeOut(note, scale=0.83), FadeOut(edge), FadeIn(edge_teal), run_time=0.52)
        self.play(FadeIn(due), Create(source), run_time=0.94)
        self.at("even a brief burst")
        brief = date_label("Brief burst")
        bubble = thought()
        bubble[0].set_fill("#3A526B")
        remembered = VGroup(stroke(1.99, -1.15, 4.69, -1.15, WHITE_INK, 7))
        self.play(FadeIn(brief), FadeIn(bubble, shift=UP * 0.19), run_time=0.70)
        self.play(TransformFromCopy(source[0], remembered[0]), run_time=0.76)
        self.at("harder to hold")
        self.play(FadeOut(remembered[0]), bubble[0].animate.set_fill("#203449"), run_time=1.32)
        self.at("that skill is")
        memory = words("Working memory", SIDE_X, -1.10, 34)
        self.play(Write(memory), bubble[0].animate.set_fill("#344F65"), run_time=1.02)
        self.at("ongoing strain", lead=0.79)
        self.play(FadeOut(bubble), FadeOut(memory), FadeOut(source), FadeOut(due),
                  FadeOut(brief), run_time=0.67)
        long_span = date_label("Ongoing strain")
        sleep = moon()
        self.play(FadeIn(long_span), dates[0].animate.set_fill("#315564"), FadeIn(sleep), run_time=0.88)
        self.at("can disrupt sleep", lead=0.0)
        self.play(sleep.animate.shift(LEFT * 0.23 + DOWN * 0.24).set_opacity(0.43), run_time=1.00)
        self.at("observational studies link")
        cardiac = heart()
        self.play(DrawBorderThenFill(cardiac), run_time=1.43)
        self.at("to cardiovascular disease", lead=0.85)
        self.play(Write(words("Observed health link", -1.45, -1.20, 29)),
                  cardiac.animate.set_fill(WHITE_INK, opacity=0.52), run_time=1.38)
        self.finish()


class S05CopingTargets(SpokenScene):
    def construct(self):
        paper = desk()
        edge = sheet_edge(TEAL)
        dates = calendar()
        dates[0].set_fill("#315564")
        span = date_label("Ongoing strain")
        sleep = moon().shift(LEFT * 0.23 + DOWN * 0.24).set_opacity(0.43)
        cardiac = heart().set_fill(WHITE_INK, opacity=0.52)
        association = words("Observed health link", -1.45, -1.20, 29)
        schematic = scope()
        self.add(paper, edge, dates, span, sleep, cardiac, association, schematic)
        self.at("duration helps shape")
        self.play(LaggedStart(*[leaf.animate.set_fill("#548C91") for leaf in dates[2]], lag_ratio=0.36),
                  dates[0].animate.set_fill("#416374"), run_time=1.69)
        self.at("coping can change")
        self.play(FadeOut(association), run_time=0.52)
        self.play(FadeOut(sleep, shift=DOWN * 0.18), FadeOut(cardiac, shift=DOWN * 0.18), run_time=1.06)
        due = words("Deadline", PAGE_X, 1.71, 38, TEAL, SEMIBOLD)
        self.at("change how you respond", lead=0.35)
        self.play(FadeIn(due, shift=UP * 0.16), paper[2].animate.set_fill("#2B505E"), run_time=1.34)

        self.at("take an overdue")
        head, workloads = report_head(), sections()
        self.play(swap(due, head, run_time=1.24), paper[2].animate.set_fill(PAPER), run_time=1.24)
        self.play(FadeOut(span), FadeOut(schematic), dates[0].animate.set_fill(PAPER_BACK),
                  dates[2].animate.set_fill(PAPER), FadeIn(workloads), run_time=1.04)
        self.at("breaking the work")
        tabs = VGroup(*[day_tab(-0.20, y) for y in DAY_Y])
        self.play(LaggedStart(*[FadeIn(tab, shift=LEFT * 2.47 + DOWN * 0.14) for tab in tabs],
                              lag_ratio=0.65), FadeIn(working_dates()),
                  paper[2].animate.set_fill(PLANNED_PAPER), run_time=3.03)
        self.at("that's called")
        self.play(FadeIn(plan_title(), shift=UP * 0.19), run_time=0.66)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        paper, dates = desk(), calendar()
        paper[2].set_fill(PLANNED_PAPER)
        schedule = working_dates()
        edge, heading, work, tabs = report_ready()
        plan, mail = plan_title(), message()
        self.add(paper, edge, heading, dates, schedule, work, tabs, plan)
        self.at("suppose you've asked")
        self.play(FadeOut(plan), FadeOut(dates), FadeOut(schedule), FadeOut(tabs),
                  paper[2].animate.set_fill(PAPER), run_time=0.40)
        mail[0].set_fill("#547088")
        self.play(FadeIn(mail[0], shift=LEFT * 0.37), FadeIn(mail[1:3], shift=LEFT * 0.37), run_time=1.52)
        self.at("waiting for a reply", lead=0.46)
        self.play(FadeIn(mail[3]), mail[0].animate.set_fill(SLIP), run_time=1.07)

        self.at("you can still write")
        empty = blank_report()
        tool = pencil(PENCIL_WAIT)
        self.play(FadeOut(work), run_time=0.48)
        self.play(FadeIn(empty), FadeIn(tool, shift=RIGHT * 1.11 + UP * 0.66), run_time=1.19)
        self.at("you can't make")
        self.play(mail[0].animate.set_fill("#3D566C"), run_time=0.78)
        self.play(mail[0].animate.set_fill(SLIP), run_time=0.86)
        self.at("what can you change", lead=0.76)
        backing = prompt_backing()
        question_fill = backing.get_fill_color()
        backing.set_fill(SLIP)
        self.play(FadeIn(backing), run_time=0.34)
        self.play(FadeIn(prompt()), run_time=0.57)
        self.at("while you wait", lead=0.02)
        self.play(backing.animate.set_fill(question_fill), run_time=1.62, rate_func=rush_into)
        self.finish()


class S07Think(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*waiting_desk(), prompt_backing(), prompt())
        self.wait(float(os.environ.get("KX_DURATION", "4.5")))


class S08CopingReveal(SpokenScene):
    def construct(self):
        paper, edge, heading, empty, mail, tool = waiting_desk()
        question = VGroup(prompt_backing(), prompt())
        self.add(paper, edge, heading, empty, mail, tool, question)
        self.at("you can write")
        line = written_line()
        self.play(AnimationGroup(tool.animate.shift(PENCIL_WRITTEN - PENCIL_WAIT),
                                 Create(line), run_time=1.47, rate_func=linear),
                  FadeOut(question, run_time=0.42))
        self.at("change how you think")
        self.play(mail[0].animate.set_fill("#3D566C"), run_time=1.16)
        self.at("outcome open", lead=0.61)
        open_note = open_outcome()
        self.play(FadeIn(open_note), mail[0].animate.set_fill(SLIP),
                  run_time=1.15)

        self.at("changing how you interpret")
        self.play(open_note[0].animate.set_fill("#4E728C"), run_time=1.33)
        self.at("working on your reaction")
        self.play(FadeIn(emotion_plan(), shift=UP * 0.19), run_time=1.38)
        self.finish()


class S09CopingEvidence(SpokenScene):
    def construct(self):
        paper, edge, heading, empty, mail, tool = waiting_desk(PENCIL_WRITTEN)
        open_note = open_outcome()
        open_note[0].set_fill("#4E728C")
        coping = emotion_plan()
        line = written_line()
        self.add(paper, edge, heading, empty, mail, tool, open_note, line, coping)
        self.at("rethinking a demand")
        note, revised = revision_face()
        self.play(FadeOut(heading), FadeOut(tool), FadeOut(line), FadeOut(empty),
                  FadeOut(mail), FadeOut(coping), run_time=0.72)
        self.play(FadeIn(note, shift=LEFT * 0.62), swap(open_note, revised, run_time=1.49), run_time=1.49)

        self.at("in workplace studies", lead=0.0)
        stakes = words("Stakes", -4.02, -0.54, 34, TEAL, SEMIBOLD)
        resources = words("Resources", -1.61, -0.54, 34, GREEN, SEMIBOLD)
        stylus = pencil(pt(-4.82, -1.30)).scale(0.78, about_point=pt(-4.82, -1.30))
        self.play(revised.animate.shift(UP * 0.66), FadeIn(stylus), run_time=0.96)
        self.at("about stakes and", lead=0.52)
        self.play(FadeIn(stakes), run_time=0.55)
        self.play(stylus.animate.shift(RIGHT * 2.25), FadeIn(resources), run_time=1.07)
        self.at("showed the largest", lead=0)
        improvement = words("Largest average\nimprovement", PAGE_X, 0.82, 32, WHITE_INK, SEMIBOLD)
        self.play(swap(revised, improvement, run_time=1.42), FadeOut(stylus),
                  note.animate.set_fill("#3B566A"), run_time=1.42)

        self.at("results varied widely", lead=0.74)
        summary, outcome, caution = summary_sheet()
        self.play(FadeOut(VGroup(improvement, stakes, resources)), run_time=0.48)
        self.play(FadeOut(note), FadeIn(summary, shift=UP * 0.36), run_time=0.52)
        self.play(FadeIn(caution, scale=1.18), run_time=0.70)
        self.at("studies mostly measured")
        self.play(Write(outcome), run_time=1.59)
        self.finish()


class S10Mindfulness(SpokenScene):
    def construct(self):
        paper, edge = desk(), sheet_edge(TEAL)
        summary, outcome, caution = summary_sheet()
        self.add(paper, edge, summary, outcome, caution)
        self.at("coping programs can")
        self.play(FadeOut(outcome), FadeOut(caution), run_time=0.81)
        self.at("lowering arousal", lead=0.76)
        body = body_map()
        body[0].set_fill("#617B93")
        body[1].set_fill(BODY_ACTIVE)
        self.play(FadeOut(summary, shift=DOWN * 0.38), FadeIn(body, shift=UP * 0.16), run_time=0.96)
        self.at("the body's state")
        arousal = caption("Arousal", size=36, color=WHITE_INK, y=-3.02).shift(LEFT * 1.85)
        self.play(FadeIn(arousal), run_time=0.69)
        self.play(body[0].animate.set_fill(BODY_INK), body[1].animate.set_fill(BODY_INK), run_time=0.97)

        self.at("mindfulness is one", lead=0.43)
        self.play(FadeOut(body), FadeOut(arousal), run_time=0.52)
        title, flaps, heads, findings, traces = mindfulness_layout()
        self.play(Write(title), run_time=1.08)
        self.at("in randomized trials")
        self.play(GrowFromEdge(flaps[0], UP), run_time=1.41)
        self.at("programs eased", lead=0.31)
        pointer = pencil(pt(-5.38, 0.57)).rotate(-0.23, about_point=pt(-5.38, 0.57))
        pointer.scale(0.63, about_point=pt(-5.38, 0.57))
        self.play(FadeIn(heads[0]), flaps[0].animate.set_fill("#547088"), run_time=1.54)
        self.play(FadeIn(pointer), run_time=0.31)
        self.at("small to moderate", lead=0.75)
        self.play(pointer.animate.shift(traces[0].get_start() - pt(-5.38, 0.57)), run_time=0.39)
        self.play(pointer.animate.shift(traces[0].get_end() - traces[0].get_start()),
                  Create(traces[0]), run_time=0.87, rate_func=linear)
        self.play(FadeOut(pointer), flaps[0].animate.set_fill("#203A4D"), run_time=0.36)
        self.play(FadeIn(findings[0]), run_time=0.38)
        self.at("the evidence for", lead=0.84)
        self.play(GrowFromEdge(flaps[1], UP), run_time=0.67)
        self.play(FadeIn(heads[1]), flaps[1].animate.set_fill("#547088"), run_time=0.61)
        self.at("general stress was", lead=0.23)
        tip = traces[1].get_start()
        pointer2 = pencil(tip).rotate(-0.23, about_point=tip).scale(0.63, about_point=tip)
        self.play(FadeIn(pointer2), run_time=0.29)
        self.play(pointer2.animate.shift(traces[1].get_end() - tip), Create(traces[1]),
                  run_time=0.63, rate_func=linear)
        self.play(FadeOut(pointer2), flaps[1].animate.set_fill("#203A4D"), run_time=0.42)
        self.play(FadeIn(findings[1]), run_time=0.25)
        self.finish()


class S11SupportReturn(SpokenScene):
    def construct(self):
        paper, edge, dates = desk(), sheet_edge(TEAL), calendar()
        title, flaps, heads, findings, traces = mindfulness_layout()
        for flap in flaps:
            flap.set_fill("#203A4D")
        review = VGroup(title, *flaps, *heads, *findings, *traces)
        self.add(paper, edge, review)
        self.at("other people are")
        self.play(FadeOut(review), run_time=0.54)
        head, work = report_head(), sections()
        self.play(FadeIn(head), FadeIn(work), run_time=0.69)
        partner_box, from_partner, message_line = partner()
        self.play(FadeIn(partner_box, shift=LEFT * 0.37),
                  FadeIn(from_partner, shift=LEFT * 0.37),
                  FadeIn(message_line, shift=LEFT * 0.37), run_time=1.21)

        self.at("regular social ties")
        schematic = scope()
        contacts = VGroup(*[rounded(0.70, 0.32, x, 1.12, GREEN, GREEN, 0.06)
                            for x in (1.82, 3.84, 4.85)])
        self.play(FadeIn(dates), FadeIn(schematic), run_time=0.68)
        self.play(
                  LaggedStart(*[GrowFromCenter(mark) for mark in contacts], lag_ratio=1.12),
                  dates[0].animate.set_fill("#3A584F"),
                  run_time=2.88)
        self.at("that's the main", lead=0.35)
        main_effect = boxed_label("Main-effect model", GREEN, size=30, box=(4.75, 0.71),
                                  fill_opacity=0.94).next_to(partner_box, DOWN, buff=0.31)
        main_effect.box.set_fill("#253F3A")
        self.play(FadeIn(main_effect, shift=UP * 0.13), run_time=0.62)

        self.at("the stress buffering model", lead=0.55)
        self.play(FadeOut(main_effect), run_time=0.36)
        big_demand = deadline(SIDE_X, 1.85, w=4.75, h=1.25)
        self.play(FadeOut(contacts), FadeOut(dates), run_time=0.38)
        self.play(FadeIn(big_demand, shift=DOWN * 0.74), run_time=1.02)
        self.at("trusting that others")
        help_text = words("Help is available", SIDE_X, -0.96, 34, GREEN, SEMIBOLD)
        self.play(swap(from_partner, help_text, run_time=1.30), FadeOut(message_line), run_time=1.30)
        self.at("protect health when", lead=0.26)
        protection = report_shield()
        self.play(partner_box.animate.set_fill("#3F6654"),
                  GrowFromPoint(protection, protection.get_right()), run_time=0.91)
        self.at("when demands spike", lead=0)
        demand_center = big_demand.get_center()
        self.play(big_demand[0].animate.scale(1.09, about_point=demand_center).set_fill("#38707C"),
                  big_demand[1].animate.scale(1.09, about_point=demand_center).set_color(WHITE_INK),
                  run_time=0.55)
        buffer_effect = boxed_label("Stress-buffering model", GREEN, size=28, min_size=28,
                                    box=(4.75, 0.71), fill_opacity=0.14).next_to(partner_box, DOWN, buff=0.31)
        self.play(FadeIn(buffer_effect), run_time=0.72)
        self.at("when strain lasts")
        self.play(FadeOut(buffer_effect), FadeOut(protection), FadeOut(schematic),
                  big_demand[0].animate.scale(1 / 1.09, about_point=demand_center).set_fill(PAPER_BACK),
                  big_demand[1].animate.scale(1 / 1.09, about_point=demand_center).set_color(TEAL),
                  run_time=0.55)
        tab = day_tab(-0.20, 0.78)
        self.play(FadeIn(tab), paper[2].animate.set_fill(PLANNED_PAPER), run_time=0.91)
        self.at("coping can shift")
        self.play(tab.animate.shift(DOWN * 1.27), run_time=1.61)
        self.finish()


class S12End(EndCard):
    LINE = "Stress duration shapes the toll, and coping can change demands or reactions."
