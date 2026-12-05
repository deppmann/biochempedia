"""An overhead school binder connects symptom patterns to the survey that measures them."""

from bp_parts import *
from bp_style import EndCard

# COLOR MAP: teal symptoms, amber duration, coral disruption, blue survey measurements.
# Use the darker ink of each color for marks and type on the light paper stock.
SYMPTOM = "#176A6D"
AMBER = "#A87519"
CORAL = "#A9413D"
SURVEY = "#245880"
INK = "#23364B"
PAPER = "#E6E9EA"
PAPER_SHADE = "#D1DBDF"
NAVY = "#213149"
WINDOW = "#F1DFB9"
BLUE_STOCK = "#D2E3EE"
CORAL_STOCK = "#EEDBD5"
QUESTION = "Would that earlier experience count?"
EVER, SEVERE = 19.1, 9.6


def pt(x, y):
    return np.array([x, y, 0.0])


def label(words, x, y, size=36, color=INK, weight=MEDIUM):
    return T(words, size, color, weight=weight).move_to(pt(x, y)).set_z_index(9)


def number(words, x, y, size=58, color=SURVEY):
    return M(words, size, color).move_to(pt(x, y)).set_z_index(9)


def stock(x0, x1, y0, y1, fill, cut=0.18, z=2):
    """A clipped-corner paper leaf, viewed from overhead."""
    return Polygon(
        pt(x0, y0), pt(x1, y0), pt(x1, y1 - cut),
        pt(x1 - cut, y1), pt(x0, y1),
        stroke_width=0, fill_color=fill, fill_opacity=1,
    ).set_z_index(z)


def stroke(a, b, color, width=4, z=6):
    return Line(pt(*a), pt(*b), stroke_width=width, color=color).set_z_index(z)


def desk():
    """The cover, endpapers, spine, rings, and accordion stay registered across cuts."""
    shadow = RoundedRectangle(
        width=12.35, height=6.83, corner_radius=0.26, stroke_width=0,
        fill_color="#090D14", fill_opacity=1,
    ).move_to(pt(0.02, -0.13))
    cover = RoundedRectangle(
        width=12.16, height=6.72, corner_radius=0.24,
        stroke_color="#41536A", stroke_width=2, fill_color=NAVY, fill_opacity=1,
    ).move_to(pt(-0.06, 0))
    liner = stock(-5.9, 5.75, -3.1, 3.1, "#344861", cut=0.27, z=1)
    backing = stock(-5.24, 5.53, -2.88, 2.79, "#A5B8C3", cut=0.28)
    left = stock(-5.41, -0.46, -2.72, 2.92, PAPER)
    right = stock(-0.46, 5.39, -2.72, 2.92, PAPER_SHADE, cut=0.28)
    bevel = stock(-0.46, -0.23, -2.72, 2.92, "#B8C8CE", cut=0.08, z=3)
    rings = VGroup()
    for y in (1.75, 0, -1.75):
        loop = Ellipse(width=0.87, height=0.26, stroke_width=7, color="#273A51").move_to(pt(-5.38, y))
        glint = ArcBetweenPoints(pt(-5.76, y + 0.02), pt(-5.04, y + 0.08), angle=-0.44)
        glint.set_stroke("#A9B9CB", width=3)
        rings.add(loop, glint)
    rings.set_z_index(8)
    return VGroup(shadow, cover, liner, backing, left, right, bevel, rings)


def schematic():
    return scope_tag(size=28, color=TEXT).move_to(pt(-2.96, -3.02), aligned_edge=RIGHT).set_z_index(10)


def hand(x, y):
    """A hand silhouette, used only while lifting or seating a page."""
    palm = VMobject(stroke_color="#63473D", stroke_width=2, fill_color="#CD9A80", fill_opacity=1)
    palm.set_points_as_corners([
        pt(0.54, -0.76), pt(0.16, -0.56), pt(-0.02, -0.26), pt(-0.43, -0.01),
        pt(-0.55, 0.16), pt(-0.46, 0.27), pt(-0.04, 0.13), pt(-0.14, 0.56),
        pt(-0.08, 0.71), pt(0.05, 0.70), pt(0.32, 0.20), pt(0.55, 0.12),
        pt(0.82, -0.27), pt(0.85, -0.52), pt(0.54, -0.76),
    ])
    cuff = stock(0.47, 0.97, -0.88, -0.51, "#4B6580", cut=0.08).rotate(0.58)
    return VGroup(palm, cuff).move_to(pt(x, y)).set_z_index(12)


def turn_leaf(scene, leaf, seconds=1.2):
    """Unfold physical paper at its hinge before bringing in any ink."""
    hinge = leaf.get_left().copy()
    open_leaf = leaf.copy()
    leaf.stretch(0.025, 0, about_point=hinge)
    scene.add(leaf)
    scene.play(Transform(leaf, open_leaf), run_time=seconds)


def symptom_mark(x, y, scale=1):
    """The same ink stamp marks a symptom pattern on each page."""
    halo = Circle(radius=0.62, stroke_color=SYMPTOM, stroke_width=4)
    wave = VMobject(stroke_color=SYMPTOM, stroke_width=6)
    wave.set_points_as_corners([pt(-0.38, 0), pt(-0.2, 0), pt(-0.08, 0.24),
                               pt(0.07, -0.26), pt(0.2, 0.04), pt(0.38, 0.04)])
    return VGroup(halo, wave).scale(scale).move_to(pt(x, y)).set_z_index(6)


def tally(x, y):
    bars = VGroup(*[stroke((u, -0.45), (u, 0.45), SURVEY, 8)
                    for u in (-0.42, -0.14, 0.14, 0.42)])
    bars.add(stroke((-0.64, -0.29), (0.64, 0.31), SURVEY, 8))
    return bars.move_to(pt(x, y))


def clip(x, y):
    hook = VMobject(stroke_color=CORAL, stroke_width=8)
    hook.set_points_as_corners([pt(-0.27, -0.42), pt(-0.27, 0.42), pt(0.21, 0.42),
                                pt(0.21, -0.28), pt(-0.04, -0.28), pt(-0.04, 0.20)])
    return hook.rotate(-0.18).move_to(pt(x, y)).set_z_index(7)


def intro_fold():
    leaf = stock(-0.20, 4.82, -2.26, 2.31, "#BCD0D8", cut=0.32, z=4)
    return leaf, symptom_mark(-2.66, 0.16, 1.57), tally(2.38, 0.28), clip(4.73, 1.40)


def hook_flap():
    return stock(3.45, 4.82, -2.26, 2.31, "#93AEBB", cut=0.32, z=5)


def hook_count_card():
    return stock(0.20, 3.88, -1.44, 1.70, "#9FBED2", cut=0.24, z=5)


def individual():
    page = stock(-0.18, 5.05, -2.40, 2.49, PAPER, cut=0.36, z=4)
    head = Circle(radius=0.40, stroke_color=INK, stroke_width=5).move_to(pt(-2.75, 1.01))
    body = ArcBetweenPoints(pt(-3.64, -0.42), pt(-1.86, -0.42), angle=-2.45)
    body.set_stroke(INK, 5)
    person = VGroup(head, body).set_z_index(7)
    name = label("Schizophrenia", -2.73, -1.25, 36)
    return page, person, name


def person_first_label():
    return label("Person with\nschizophrenia", -2.75, -1.08, 31)


def bubble(x, y, width=2.7):
    outline = VMobject(stroke_color=SYMPTOM, stroke_width=5)
    outline.set_points_as_corners([
        pt(-1.35, 0.80), pt(1.35, 0.80), pt(1.35, -0.52), pt(-0.57, -0.52),
        pt(-1, -0.87), pt(-1, -0.52), pt(-1.35, -0.52), pt(-1.35, 0.80),
    ])
    lines = VGroup(
        stroke((-0.89, 0.35), (0.90, 0.35), SYMPTOM),
        stroke((-0.89, -0.05), (0.60, -0.05), SYMPTOM),
    )
    return VGroup(outline, lines).scale(width / 2.7).move_to(pt(x, y)).set_z_index(6)


def book(x, y, color=SYMPTOM, scale=1):
    trace = VMobject(stroke_color=color, stroke_width=5)
    trace.set_points_as_corners([
        pt(0, 0.36), pt(-0.42, 0.57), pt(-0.85, 0.57), pt(-0.85, -0.48),
        pt(-0.42, -0.48), pt(0, -0.66), pt(0.42, -0.48), pt(0.85, -0.48),
        pt(0.85, 0.57), pt(0.42, 0.57), pt(0, 0.36), pt(0, -0.66),
    ])
    return trace.scale(scale).move_to(pt(x, y)).set_z_index(7)


def handprint():
    palm = Ellipse(width=0.65, height=0.56, fill_color=AMBER, fill_opacity=1, stroke_width=0)
    digits = VGroup()
    for x, y, length, angle in ((-0.33, 0.10, 0.33, 0.64), (-0.24, 0.37, 0.36, 0.26),
                                (-0.04, 0.48, 0.43, 0.10), (0.16, 0.44, 0.37, -0.1),
                                (0.33, 0.35, 0.28, -0.27)):
        digits.add(Ellipse(width=0.13, height=length, fill_color=AMBER, fill_opacity=1,
                           stroke_width=0).rotate(angle).move_to(pt(x, y)))
    return VGroup(palm, digits).scale(1.48).move_to(pt(-3.53, -0.03)).set_z_index(6)


def development():
    ribbon = stock(-4.72, 4.98, -1.53, 1.47, WINDOW, z=4)
    creases = VGroup(*[stroke((x, -1.51), (x, 1.43), "#D2B783", 4, z=5)
                       for x in (-1.96, 1.53)])
    return ribbon, creases, handprint(), book(3.25, -0.03, AMBER, 0.65)


def focus():
    rings = VGroup(*[Circle(radius=r, stroke_color=SYMPTOM, stroke_width=5)
                     for r in (0.28, 0.58)])
    return rings.move_to(pt(0, -0.03)).set_z_index(6)


def routine(x, y):
    return VGroup(*[RoundedRectangle(width=0.68, height=0.78, corner_radius=0.10,
                                      stroke_color=SYMPTOM, stroke_width=5,
                                      fill_color=SYMPTOM, fill_opacity=0.62)
                    for _ in range(3)]).arrange(RIGHT, buff=0.23).move_to(pt(x, y)).set_z_index(6)


def influence_wave():
    wave = VMobject(stroke_color=SYMPTOM, stroke_width=6)
    wave.set_points_as_corners([pt(-0.56, 0.32), pt(-0.28, 0.32), pt(-0.08, -0.02),
                               pt(0.18, 0.76), pt(0.39, 0.14), pt(0.56, 0.43), pt(0.78, 0.43)])
    return wave.set_z_index(6)


def influence_note():
    """Three separate tracing leaves sit beneath one schematic symptom pattern."""
    page = stock(-4.78, 5.02, -2.38, 2.29, PAPER, cut=0.28, z=4)
    trace = symptom_mark(0.12, 0.36, 1.65)
    trace[0].set_fill("#94C2BF", opacity=1)
    leaves = VGroup(*(stock(x - 1.48, x + 1.48, -2.10, -0.90, color, cut=cut, z=6)
                      for x, color, cut in ((-3.13, "#B0D1D0", 0.16), (0.12, "#9DBDCD", 0.30),
                                            (3.37, "#C0C5DA", 0.48))))
    leaves.set_fill(opacity=0.82)
    return page, trace, leaves


def survey_fold():
    sheet = stock(-0.16, 5.12, -2.46, 2.52, BLUE_STOCK, cut=0.31, z=4)
    return sheet, symptom_mark(-2.62, 0.13, 1.44), tally(2.42, 0.14), clip(4.63, 1.56)


def window_strip(x0, x1, y, height=0.65, crease_positions=()):
    leaf = stock(x0, x1, y - height / 2, y + height / 2, WINDOW, cut=0.21, z=5)
    seams = VGroup(*[stroke((x, y - height * 0.48), (x, y + height * 0.47), AMBER, 2.8)
                     for x in crease_positions])
    return VGroup(leaf, seams)


def lifetime_heading(words):
    heading = boxed_label(words, SURVEY, size=39, pad=0.24, stroke=0, fill_opacity=1)
    heading.box.set_fill("#BBCFDF")
    return heading.set_z_index(9)


def interview():
    page = stock(-4.60, 4.92, -2.02, 1.95, PAPER, cut=0.29, z=4)
    strip = window_strip(-3.86, 3.71, -0.57, 1.03, (-1.23, 1.12))
    earlier = boxed_label("Earlier", AMBER, size=32, pad=0.19, stroke=2, fill_opacity=0.08)
    now = boxed_label("Now", AMBER, size=32, pad=0.19, stroke=2, fill_opacity=0.08)
    earlier.move_to(pt(-2.62, 0.66)).set_z_index(9)
    now.move_to(pt(2.66, 0.66)).set_z_index(9)
    mark = symptom_mark(-2.62, -0.57, 0.60).set_z_index(7)
    parked = tally(4.57, -1.58).scale(0.50)
    return page, strip, earlier, now, mark, parked


def prediction():
    paper = stock(-4.79, 4.94, 1.90, 2.83, NAVY, cut=0.18, z=8)
    text = question_card(QUESTION, y=2.36, size=38, color=TEXT, max_w=9.18)
    text.move_to(pt(0.06, 2.36)).set_z_index(9)
    return VGroup(paper, text)


def interview_span():
    return stock(-3.86, 3.71, -1.21, -0.99, "#BD8E3F", cut=0.07, z=5)


def behavior_page():
    return stock(-4.85, 4.98, -2.34, 2.63, PAPER, cut=0.32, z=4)


def field_pair(heading_y=2.07, left="", right=""):
    fields = TwoPanel(left, right, colors=(SURVEY, CORAL), width=8.9, gap=0.43,
                      top=0.76, bottom=-2.07, size=32)
    fields.left_frame.set_fill(BLUE_STOCK, 1)
    fields.right_frame.set_fill(CORAL_STOCK, 1)
    fields.set_z_index(6)
    topic = label("Behavior disorders", 0, 2.15, 42)
    group = label("Of all adolescents", 0, heading_y, 34)
    return topic, group, fields


def math_page():
    panel = stock(-4.78, 5.13, -2.32, 2.34, BLUE_STOCK, cut=0.27, z=4)
    head = label("Of behavior disorder cases", 0, 1.74, 40)
    line = stroke((-4.01, -0.09), (0.60, -0.09), INK, 4)
    return panel, head, line


def math_slips(substituted=False):
    coral = "#F1D6CE" if substituted else "#E5B6AB"
    blue = "#DCEBF1" if substituted else "#A8C9DD"
    return VGroup(stock(-4.11, 0.71, 0.13, 0.97, coral, cut=0.16, z=5),
                  stock(-4.11, 0.71, -1.18, -0.34, blue, cut=0.16, z=5),
                  stock(0.94, 2.59, -0.48, 0.30, "#ABC8D9", cut=0.13, z=5),
                  stock(-1.74, 1.74, -2.12, -1.35, "#F1D6CE", cut=0.16, z=5))


def math_result():
    return VGroup(number(f"{SEVERE:g}", -1.70, 0.54, 53, CORAL),
                  number(f"{EVER:g}", -1.70, -0.76, 53),
                  number("× 100", 1.77, -0.09, 45, INK),
                  number(f"≈ {SEVERE / EVER:.0%}", 0, -1.74, 50, CORAL))


def overlap():
    strip = window_strip(-4.50, 4.82, -0.38, 1.12, (-1.57, 1.55))
    tabs = VGroup(stock(-3.70, -1.84, 0.25, 1.43, "#BBD8D5", z=5),
                  stock(-1.39, 0.47, 0.25, 1.43, "#BBD8D5", z=5))
    marks = VGroup(symptom_mark(-2.77, 0.83, 0.68), symptom_mark(-0.46, 0.83, 0.68))
    return strip, tabs, marks


class S00Hook(SpokenScene):
    def construct(self):
        leaf, mark, count, fastener = intro_fold()
        fingers = hand(4.53, -2.41)
        self.add(desk(), schematic())
        self.at("disorder categories")
        self.play(FadeIn(fingers, shift=LEFT * 0.48), run_time=0.42)
        turn_leaf(self, leaf, 0.95)
        self.at("symptom patterns")
        self.play(Create(mark), FadeOut(fingers, shift=RIGHT * 0.42), run_time=0.85)
        self.at("a survey", lead=0.55)
        record = hook_count_card().shift(LEFT * 0.68)
        turn_leaf(self, record, 0.87)
        self.play(LaggedStart(*[Create(bar) for bar in count], lag_ratio=0.22), run_time=1.30)
        self.at("how often")
        self.play(record.animate.shift(RIGHT * 0.68), count.animate.shift(RIGHT * 0.48),
                  run_time=1.66)
        self.at("what does the count miss", lead=0.57)
        flap = hook_flap()
        turn_leaf(self, flap, 0.73)
        self.play(FadeIn(fastener, shift=DOWN * 0.62), run_time=0.76)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Major Categories of Psychological Disorders"
    TITLE = "Disorder Patterns, Prevalence, and Severity"

    def construct(self):
        leaf, mark, count, fastener = intro_fold()
        count.shift(RIGHT * 0.48)
        record, flap = hook_count_card(), hook_flap()
        self.add(desk(), leaf, record, flap, mark, count, fastener)
        self.play(FadeOut(mark), FadeOut(fastener),
                  VGroup(leaf, record, flap, count).animate.stretch(0.075, 0, about_point=leaf.get_left()),
                  run_time=0.48)
        self.remove(leaf, record, flap, count)
        plate = stock(-4.81, 4.92, -1.46, 1.48, NAVY, cut=0.27, z=8)
        title = T(self.TITLE.replace("Prevalence, and", "Prevalence,\nand"), 47, TEXT,
                  font=TITLE_FONT, line_spacing=0.85).move_to(pt(0, 0.10)).set_z_index(10)
        lesson = label(self.LESSON, 0, -0.96, 28, TEXT)
        lesson.set_z_index(10)
        self.play(FadeIn(plate), run_time=0.23)
        self.play(FadeIn(title), FadeIn(lesson), run_time=0.42)
        self.finish()


class S02FromCountToPerson(NarratedScene):
    def construct(self):
        page, person, name = individual()
        mark = symptom_mark(-2.66, 0.16, 1.57)
        self.add(desk(), schematic())
        turn_leaf(self, page, 1.1)
        self.play(GrowFromCenter(mark), run_time=0.71)
        self.play(FadeOut(mark), run_time=0.4)
        self.play(Create(person), run_time=0.92)
        self.play(FadeIn(name), run_time=0.48)
        self.finish()


class S03Schizophrenia(SpokenScene):
    def construct(self):
        page, person, name = individual()
        feature = label("Possible features", 2.48, 1.89, 32)
        speech = bubble(2.43, -0.10, 2.93)
        speech[0].set_fill("#B4D6D2", opacity=1)
        clinical_note = stock(0.16, 4.75, -1.90, 2.35, "#CBDDDC", z=5)
        self.add(desk(), page, person, name, schematic())
        self.at("psychotic disorder", lead=0.6)
        turn_leaf(self, clinical_note, 1.05)
        self.play(FadeIn(feature), run_time=0.51)
        self.at("disrupt contact with reality")
        self.play(DrawBorderThenFill(speech[0]), run_time=1.65)
        self.at("speech can become", lead=0.35)
        self.play(Create(speech[1]), run_time=0.68)
        self.at("hard to follow")
        fragments = VGroup(*[stroke(a, b, SYMPTOM)
                              for a, b in (((1.42, 0.22), (1.92, 0.33)), ((2.29, 0.31), (2.88, 0.17)),
                                           ((1.45, -0.27), (2.03, -0.17)), ((2.39, -0.12), (3.29, -0.25)))])
        self.play(ReplacementTransform(speech[1], fragments),
                  speech[0].animate.set_fill("#E0EBE6"), run_time=1.07)
        self.at("it can also affect", lead=0.25)
        task = book(3.20, -0.04, INK, 1.13)
        reminder = symptom_mark(1.24, 0.02, 0.68).set_z_index(5.5)
        task_leaf = stock(1.98, 4.62, -1.32, 1.22, "#98BFBD", cut=0.24, z=6)
        self.play(FadeOut(speech[0]), FadeOut(fragments), run_time=0.34)
        self.play(FadeIn(task_leaf, shift=LEFT * 0.28), FadeIn(task), FadeIn(reminder), run_time=0.83)
        self.at("keep information in mind")
        open_leaf = stock(1.91, 4.67, -1.36, 1.27, "#E2ECE7", cut=0.19, z=6)
        self.play(reminder.animate.move_to(pt(3.15, 0.02)),
                  Transform(task_leaf, open_leaf), run_time=1.55)
        self.remove(reminder)
        self.at("a person with schizophrenia", lead=0.36)
        person_first = person_first_label()
        self.play(FadeOut(task), FadeOut(task_leaf), FadeOut(feature),
                  FadeOut(clinical_note), run_time=0.48)
        self.play(swap(name, person_first, run_time=0.65), person.animate.shift(UP * 0.18).scale(1.13),
                  run_time=0.78)
        self.finish()


class S04DevelopmentFold(NarratedScene):
    def construct(self):
        page, person, _ = individual()
        person.shift(UP * 0.18).scale(1.13)
        name = person_first_label()
        ribbon, creases, print_mark, school = development()
        fingers = hand(4.57, -2.30)
        self.add(desk(), page, person, name, schematic())
        self.play(FadeIn(fingers, shift=LEFT * 0.5), FadeOut(name), FadeOut(person), run_time=0.54)
        self.play(page.animate.stretch(0.025, 0, about_point=page.get_left()), run_time=0.7)
        self.remove(page)
        turn_leaf(self, ribbon, 1.18)
        self.play(FadeOut(fingers, shift=RIGHT * 0.38), FadeIn(creases), Create(print_mark), run_time=0.61)
        self.play(Create(school), run_time=0.60)
        self.finish()


class S05Development(SpokenScene):
    def construct(self):
        ribbon, creases, print_mark, school = development()
        self.add(desk(), ribbon, creases, print_mark, school, schematic())
        self.at("while a child", lead=0.75)
        rim = stroke((-4.63, -1.48), (4.89, -1.48), AMBER, 5)
        self.play(Create(rim), run_time=1.77)
        self.at("learns", lead=0.56)
        reading = book(3.25, -0.03, SYMPTOM, 0.95)
        self.play(ReplacementTransform(school, reading), run_time=0.62)
        self.at("pays attention", lead=0.48)
        attention = focus()
        self.play(FadeOut(reading, shift=RIGHT * 0.24), Create(attention), run_time=0.72)
        self.at("communicates", lead=0.53)
        speech = bubble(-0.10, -0.01, 1.74)
        self.play(ReplacementTransform(attention, speech), run_time=0.71)
        self.at("these are neurodevelopmental", lead=0.38)
        category = label("Neurodevelopmental disorders", 0, 2.03, 40)
        self.play(FadeIn(category), run_time=0.96)
        self.at("in autism", lead=0.94)
        autism = boxed_label("Autism", SYMPTOM, size=36, pad=0.25, fill_opacity=0.13)
        autism.move_to(pt(-3.52, 0.02)).set_z_index(8)
        self.play(FadeOut(print_mark), run_time=0.33)
        self.play(FadeIn(autism, shift=UP * 0.32), run_time=0.57)
        self.at("social communication", lead=0.53)
        larger = bubble(-0.12, 0.02, 2.36)
        self.play(Transform(speech, larger), run_time=1.15)
        self.at("alongside focused", lead=0.31)
        activity = routine(3.13, 0.04)
        self.play(LaggedStart(*[DrawBorderThenFill(motif) for motif in activity], lag_ratio=0.72), run_time=2.4)
        self.finish()


class S06OpenOverlays(NarratedScene):
    def construct(self):
        ribbon, creases, _, _ = development()
        rim = stroke((-4.63, -1.48), (4.89, -1.48), AMBER, 5)
        category = label("Neurodevelopmental disorders", 0, 2.03, 40)
        autism = boxed_label("Autism", SYMPTOM, size=36, pad=0.25, fill_opacity=0.13)
        autism.move_to(pt(-3.52, 0.02)).set_z_index(8)
        activity = routine(3.13, 0.04)
        speech = bubble(-0.12, 0.02, 2.36)
        blank, _, leaves = influence_note()
        self.add(desk(), schematic(), ribbon, creases, rim, category, autism, speech, activity)
        self.play(FadeOut(category), FadeOut(autism), FadeOut(speech), FadeOut(activity), run_time=0.43)
        self.play(VGroup(ribbon, creases, rim).animate.stretch(0.02, 0, about_point=ribbon.get_left()),
                  run_time=0.52)
        self.remove(ribbon, creases, rim)
        turn_leaf(self, blank, 0.8)
        self.play(LaggedStart(*[FadeIn(leaf, shift=UP * 0.35)
                                for leaf in leaves], lag_ratio=0.22), run_time=1.10)
        self.play(*[FadeOut(leaf, shift=UP * 0.33) for leaf in leaves], run_time=0.94)
        self.finish()


class S07Influences(SpokenScene):
    def construct(self):
        blank, trace, leaves = influence_note()
        inherited = label("Inherited risk", -3.13, -1.50, 30)
        experience = label("Experiences", 0.12, -1.50, 30)
        surrounding = label("Social\nsurroundings", 3.37, -1.50, 30)
        title = label("Biopsychosocial model", 0.12, 1.83, 40)
        self.add(desk(), blank, schematic())
        self.at("what shape symptoms", lead=0.70)
        self.play(DrawBorderThenFill(trace[0]), Create(trace[1]), run_time=1.15)
        self.at("genetic risk", lead=0.54)
        self.play(FadeIn(leaves[0]), run_time=0.50)
        self.play(FadeIn(inherited), run_time=0.35)
        self.at("experiences", lead=0.48)
        self.play(FadeIn(leaves[1]), run_time=0.45)
        self.play(FadeIn(experience), run_time=0.32)
        self.at("social surroundings", lead=0.16)
        self.play(FadeIn(leaves[2]), run_time=0.40)
        self.play(FadeIn(surrounding), run_time=0.36)
        self.at("whether symptoms appear")
        self.play(FadeOut(trace), run_time=0.64)
        changed_trace = trace.copy()
        changed_trace[1].become(influence_wave())
        self.at("and how they appear", lead=0.16)
        self.play(FadeIn(changed_trace), run_time=0.80)
        self.at("the biosecosocial model", lead=0.52)
        self.play(FadeIn(title), run_time=0.96)
        self.at("biological", lead=0.12)
        self.play(leaves[0].animate.set_fill(opacity=1), run_time=0.52)
        self.at("psychological", lead=0.12)
        self.play(leaves[1].animate.set_fill(opacity=1), run_time=0.52)
        self.at("social influences", lead=0.12)
        self.play(leaves[2].animate.set_fill(opacity=1), run_time=0.52)
        self.at("work together", lead=0.05)
        self.play(FadeOut(VGroup(leaves, inherited, experience, surrounding), shift=UP * 0.52),
                  run_time=1.02)
        self.finish()


class S08SurveyFold(NarratedScene):
    def construct(self):
        blank, trace, _ = influence_note()
        trace[1].become(influence_wave())
        title = label("Biopsychosocial model", 0.12, 1.83, 40)
        sheet, mark, count, fastener = survey_fold()
        self.add(desk(), blank, trace, title, schematic())
        self.play(FadeOut(title), FadeOut(blank), Transform(trace, mark), run_time=0.83)
        turn_leaf(self, sheet, 1.16)
        self.play(FadeIn(count, shift=LEFT * 1.45), run_time=1.02)
        self.play(FadeIn(fastener, shift=DOWN * 0.43), run_time=0.66)
        self.finish()


class S09GuidingIdea(SpokenScene):
    def construct(self):
        sheet, mark, count, fastener = survey_fold()
        self.add(desk(), sheet, mark, count, fastener, schematic())
        self.at("a category")
        self.play(mark.animate.shift(RIGHT * 0.89), run_time=1.46)
        count_target = count.copy().shift(LEFT * 0.70).scale(1.17)
        clip_target = fastener.copy().rotate(0.53).move_to(pt(3.86, 0.14))
        common = label("common", 0, 0, 28, SURVEY).next_to(count_target, DOWN, buff=0.22)
        impairing = label("impairing", 0, 0, 28, CORAL).next_to(clip_target, DOWN, buff=0.22)
        self.at("common", lead=0.56)
        self.play(Transform(count, count_target), run_time=0.54)
        self.play(FadeIn(common), run_time=0.28)
        self.at("impairing", lead=0.56)
        self.play(Transform(fastener, clip_target), run_time=0.54)
        self.play(FadeIn(impairing), run_time=0.28)
        self.at("the share of a population", lead=0.66)
        self.play(FadeOut(VGroup(count, fastener, common, impairing)), run_time=0.68)
        strip = window_strip(-0.03, 4.79, -0.52, 1.22, (1.47, 3.00))
        turn_leaf(self, strip, 2.47)
        self.at("specified time window", lead=0.42)
        ends = VGroup(label("Past", 0.7, 0.68, 30), label("Present", 3.9, 0.68, 30))
        self.play(FadeIn(ends), run_time=0.64)
        self.at("its prevalence", lead=0.32)
        self.play(FadeIn(label("Prevalence", 2.30, 1.66, 40, SURVEY)), run_time=0.60)
        self.finish()


class S10InterviewNote(NarratedScene):
    def construct(self):
        sheet, mark, _, _ = survey_fold()
        mark.shift(RIGHT * 0.89)
        strip = window_strip(-0.03, 4.79, -0.52, 1.22, (1.47, 3.00))
        ends = VGroup(label("Past", 0.7, 0.68, 30), label("Present", 3.9, 0.68, 30))
        title = label("Prevalence", 2.30, 1.66, 40, SURVEY)
        note, interview_strip, earlier, now, earlier_mark, parked = interview()
        fingers = hand(4.66, -2.31)
        self.add(desk(), sheet, mark, strip, ends, title, schematic())
        self.play(FadeOut(ends), FadeOut(title), FadeOut(strip),
                  FadeIn(fingers, shift=LEFT * 0.43), run_time=0.65)
        turn_leaf(self, note, 0.89)
        turn_leaf(self, interview_strip, 0.66)
        self.play(Transform(mark, earlier_mark), FadeOut(fingers, shift=RIGHT * 0.38), run_time=0.77)
        self.play(FadeIn(earlier), FadeIn(now), FadeIn(parked), run_time=0.60)
        self.finish()


class S11Predict(SpokenScene):
    def construct(self):
        sheet, _, _, _ = survey_fold()
        note, strip, earlier, now, mark, parked = interview()
        pointer = Triangle(stroke_width=0, fill_color=AMBER, fill_opacity=1)
        pointer.scale(0.43).move_to(pt(-2.62, -1.53)).set_z_index(7)
        self.add(desk(), sheet, note, strip, earlier, now, mark, parked, schematic())
        focus_fold = stock(-3.86, -1.28, -1.08, -0.06, "#CDA455", cut=0.16, z=6)
        self.at("whose symptoms", lead=0.83)
        turn_leaf(self, focus_fold, 0.94)
        self.play(GrowFromCenter(pointer), run_time=0.57)
        self.at("years ago", lead=0.35)
        self.play(pointer.animate.shift(UP * 0.21).set_fill("#81540F"), run_time=0.76)
        self.at("at the interview", lead=0.36)
        self.play(pointer.animate.move_to(pt(2.66, -1.32)), focus_fold.animate.shift(RIGHT * 5.26),
                  run_time=1.74, rate_func=linear)
        self.at("have passed", lead=0.08)
        self.play(FadeOut(pointer, shift=DOWN * 0.18), FadeOut(focus_fold), run_time=0.72)
        self.at("a lifetime survey", lead=0.22)
        span = interview_span()
        turn_leaf(self, span, 3.24)
        self.at("would that earlier experience", lead=0.46)
        question = prediction().shift(DOWN * 0.54)
        self.play(FadeOut(span), FadeIn(question), run_time=0.47)
        self.play(question.animate.shift(UP * 0.54), run_time=2.52, rate_func=linear)
        self.finish()


class S12Think(Scene):
    def construct(self):
        self.camera.background_color = BG
        sheet, _, _, _ = survey_fold()
        self.add(desk(), sheet, *interview(), schematic(), prediction())
        self.wait(float(os.environ["KX_DURATION"]))


class S13Lifetime(SpokenScene):
    def construct(self):
        sheet, _, _, _ = survey_fold()
        note, strip, earlier, now, mark, parked = interview()
        question = prediction()
        self.add(desk(), sheet, note, strip, earlier, now, mark, parked, schematic(), question)
        self.at("yes")
        self.play(FadeOut(question, shift=UP * 0.18), parked.animate.move_to(pt(-2.62, -1.55)),
                  run_time=1.05, rate_func=linear)
        self.at("lifetime prevalence counts", lead=0.46)
        heading = lifetime_heading("Lifetime prevalence").move_to(pt(0, 2.20))
        self.play(FadeIn(heading), run_time=0.95)
        self.at("counts anyone who", lead=0.20)
        span = interview_span()
        turn_leaf(self, span, 3.22)
        self.at("one national study", lead=0.70)
        self.play(FadeOut(VGroup(strip, earlier, now, mark, parked, heading, span)), run_time=0.38)
        self.play(note.animate.stretch(0.03, 0, about_point=note.get_left()), run_time=0.56)
        self.remove(note)
        study, track, marker = onset_page()
        turn_leaf(self, study, 1.15)
        study_name = label("Merikangas et al. (2010)", 0, 0.59, 44, SURVEY)
        ages = label("U.S. ages 13 to 18", 0, -0.62, 37, SURVEY)
        self.play(FadeIn(study_name), run_time=0.66)
        self.at("with u s adolescents", lead=0.42)
        age_tab = stock(-3.68, 3.69, -1.17, -0.06, "#A9C7DA", cut=0.18, z=6)
        turn_leaf(self, age_tab, 0.77)
        self.play(FadeIn(ages), run_time=0.52)
        self.at("it also estimated the age", lead=0.54)
        self.play(FadeOut(study_name), FadeOut(ages), FadeOut(age_tab), run_time=0.34)
        turn_leaf(self, track, 1.35)
        self.at("half the cases began", lead=0.65)
        half = label("Half the cases began", 0, 1.27, 38)
        tab = stock(-3.30, 3.30, 0.83, 1.74, WINDOW, cut=0.17, z=5)
        self.play(FadeIn(tab, shift=DOWN * 0.47), FadeIn(marker, shift=DOWN * 0.21),
                  FadeIn(half), run_time=0.69)
        self.at("median onset age", lead=0.38)
        self.play(swap(half, label("Median onset age", 0, 1.27, 39), run_time=0.94),
                  tab.animate.set_fill("#E3CA97"), run_time=0.94)
        self.finish()


def onset_page():
    study = stock(-4.72, 4.97, -2.28, 2.29, BLUE_STOCK, cut=0.29, z=4)
    track = window_strip(-4.22, 4.50, -0.41, 1.42)
    marker = Triangle(stroke_width=0, fill_color=AMBER, fill_opacity=1).scale(0.24)
    marker.rotate(PI).move_to(pt(0, 0.61)).set_z_index(7)
    return study, track, marker


class S14RevealDenominator(NarratedScene):
    def construct(self):
        sheet, _, _, _ = survey_fold()
        study, track, marker = onset_page()
        median = label("Median onset age", 0, 1.27, 39)
        topic, group, fields = field_pair(1.36)
        page = behavior_page()
        tab = stock(-3.30, 3.30, 0.83, 1.74, "#E3CA97", cut=0.17, z=5)
        self.add(desk(), sheet, study, track, marker, tab, median, schematic())
        self.play(FadeOut(median), FadeOut(marker), FadeOut(tab), run_time=0.38)
        self.play(track.animate.stretch(0.025, 0, about_point=track.get_left()), run_time=0.65)
        self.remove(track, study)
        turn_leaf(self, page, 0.96)
        self.play(FadeIn(topic), run_time=0.57)
        self.play(FadeIn(group), run_time=0.52)
        self.play(FadeIn(fields.left_frame), FadeIn(fields.right_frame), run_time=0.66)
        self.finish()


class S15BehaviorCounts(SpokenScene):
    def construct(self):
        page = behavior_page()
        topic, group, fields = field_pair(1.36, "Ever met criteria", "Severe impairment")
        sheet, _, _, _ = survey_fold()
        blue = number(f"{EVER:g}%", -2.33, -0.73, 64)
        coral = number(f"{SEVERE:g}%", 2.33, -0.73, 64, CORAL)
        self.add(desk(), sheet, page, topic, group, fields.left_frame, fields.right_frame, schematic())
        self.at("for behavior disorders")
        self.play(FadeIn(fields.left_head), run_time=0.80)
        self.at("19 .1", lead=0.23)
        self.play(Write(blue), fields.left_frame.animate.set_fill("#9FC7DD"), run_time=1.05)
        self.at("had ever met criteria", lead=0.15)
        self.play(fields.left_frame.animate.set_stroke(width=4.4), run_time=1.02)
        self.at("9 .6", lead=0.61)
        self.play(FadeIn(fields.right_head), run_time=0.45)
        self.play(Write(coral), fields.right_frame.animate.set_fill("#E8BAB0"), run_time=0.92)
        self.at("had severe impairment", lead=0.22)
        self.play(fields.right_frame.animate.set_stroke(width=4.4).set_fill("#E5B1A6"), run_time=1.17)
        self.at("serious daily disruption", lead=0.24)
        self.play(coral.animate.scale(1.13), fields.right_frame.animate.set_fill("#F1D6CE"),
                  run_time=1.06)
        self.at("both percentages", lead=0.27)
        fingers = hand(4.48, 1.28)
        self.play(FadeIn(fingers, shift=LEFT * 0.38), run_time=0.38)
        self.play(group.animate.move_to(pt(0, 1.19)).scale(1.06),
                  fingers.animate.shift(DOWN * 0.16), run_time=0.89)
        self.play(FadeOut(fingers, shift=RIGHT * 0.41), run_time=0.47)
        self.finish()


class S16RatioSetup(NarratedScene):
    def construct(self):
        sheet, _, _, _ = survey_fold()
        page = behavior_page()
        topic, group, fields = field_pair(1.36, "Ever met criteria", "Severe impairment")
        group.move_to(pt(0, 1.19)).scale(1.06)
        fields.left_frame.set_stroke(width=4.4).set_fill("#9FC7DD")
        fields.right_frame.set_stroke(width=4.4).set_fill("#F1D6CE")
        blue = number(f"{EVER:g}%", -2.33, -0.73, 64)
        coral = number(f"{SEVERE:g}%", 2.33, -0.73, 64, CORAL).scale(1.13)
        panel, head, line = math_page()
        self.add(desk(), sheet, page, topic, group, fields, blue, coral, schematic())
        self.play(FadeOut(topic), FadeOut(fields.left_head), FadeOut(fields.right_head),
                  FadeOut(blue), FadeOut(coral), run_time=0.42)
        bracket = VMobject(stroke_color=SURVEY, stroke_width=5, fill_opacity=0)
        bracket.set_points_as_corners([pt(0.60, 0.76), pt(0.12, 0.76), pt(0.12, -2.07), pt(0.60, -2.07)])
        bracket.set_z_index(6)
        self.play(ReplacementTransform(fields.left_frame, bracket), run_time=0.87)
        self.play(FadeOut(fields.right_frame), FadeOut(bracket), FadeOut(group), run_time=0.36)
        self.add(panel)
        blue.move_to(pt(3.73, -1.08)).scale(0.55)
        coral.move_to(pt(3.73, 0.91)).scale(0.52)
        self.play(FadeIn(head), Create(line), FadeIn(blue, shift=LEFT * 0.54),
                  FadeIn(coral, shift=LEFT * 0.54), run_time=1.25)
        self.finish()


class S17SeverityMath(SpokenScene):
    def construct(self):
        sheet, _, _, _ = survey_fold()
        panel, head, line = math_page()
        blue = number(f"{EVER:g}%", 3.73, -1.08, 64).scale(0.55)
        coral = number(f"{SEVERE:g}%", 3.73, 0.91, 64, CORAL).scale(1.13 * 0.52)
        numerator, denominator, multiplier, result = math_result()
        up = label("% severely impaired", -1.70, 0.54, 33, CORAL)
        down = label("% who met criteria", -1.70, -0.76, 33, SURVEY)
        self.add(desk(), sheet, panel, head, line, blue, coral, schematic())
        top_piece, low_piece, times_piece, result_piece = math_slips()
        self.at("divide the percent")
        turn_leaf(self, top_piece, 0.76)
        self.play(FadeIn(up), run_time=0.38)
        self.at("the percent who met criteria", lead=0.42)
        turn_leaf(self, low_piece, 0.75)
        self.play(FadeIn(down), run_time=0.42)
        self.at("multiply by 100", lead=0.45)
        turn_leaf(self, times_piece, 0.69)
        self.play(Write(multiplier), run_time=0.78)
        self.at("the percent of cases", lead=0.34)
        self.play(head.animate.set_color(SURVEY), panel.animate.set_fill("#B8D5E4"), run_time=1.18)
        self.at("9 .6", lead=0.36)
        self.play(FadeOut(up), run_time=0.22)
        self.play(ReplacementTransform(coral, numerator), top_piece.animate.set_fill("#F1D6CE"),
                  run_time=0.50)
        self.at("19 .1", lead=0.36)
        self.play(FadeOut(down), run_time=0.22)
        self.play(ReplacementTransform(blue, denominator), low_piece.animate.set_fill("#DCEBF1"),
                  run_time=0.50)
        self.at("times 100", lead=0.08)
        self.play(multiplier.animate.set_color(SURVEY), run_time=0.45)
        self.at("about 50 percent", lead=0.14)
        self.play(FadeIn(result_piece), FadeIn(result), run_time=0.26)
        self.finish()


class S18OverlapFold(NarratedScene):
    def construct(self):
        sheet, _, _, _ = survey_fold()
        panel, head, line = math_page()
        head.set_color(SURVEY)
        values = math_result()
        values[2].set_color(SURVEY)
        strip, tabs, marks = overlap()
        panel.set_fill("#B8D5E4")
        slips = math_slips(substituted=True)
        self.add(desk(), sheet, panel, head, line, values, slips, schematic())
        self.play(FadeOut(head), FadeOut(values), FadeOut(line), FadeOut(slips), run_time=0.62)
        self.play(panel.animate.stretch(0.035, 0, about_point=panel.get_left()), run_time=0.63)
        self.remove(panel)
        turn_leaf(self, strip, 1.05)
        self.play(LaggedStart(FadeIn(tabs[0], shift=UP * 0.34), FadeIn(tabs[1], shift=UP * 0.34),
                              lag_ratio=0.48), run_time=0.82)
        self.play(FadeIn(marks), run_time=0.52)
        self.finish()


class S19Comorbidity(SpokenScene):
    def construct(self):
        sheet, _, _, _ = survey_fold()
        strip, tabs, marks = overlap()
        person = label("One person", 0, -1.55, 34)
        concept = label("Comorbidity", 0, 1.96, 42)
        topic_tab = stock(-2.70, 2.70, 1.49, 2.43, "#90B8B7", cut=0.20, z=6)
        self.add(desk(), sheet, strip, tabs, marks, schematic())
        self.at("a person can also")
        self.play(FadeIn(person), run_time=0.76)
        self.at("more than one disorder", lead=0.48)
        self.play(VGroup(tabs[0], marks[0]).animate.shift(LEFT * 0.61),
                  VGroup(tabs[1], marks[1]).animate.shift(RIGHT * 0.66), run_time=1.05)
        self.at("call that comorbidity", lead=0.56)
        self.play(FadeIn(topic_tab, shift=UP * 0.40), FadeIn(concept), run_time=0.93)
        self.at("occur together", lead=0.54)
        self.play(FadeOut(tabs), marks[0].animate.move_to(pt(-0.99, -0.38)),
                  marks[1].animate.move_to(pt(0.10, -0.38)), run_time=1.14)
        self.at("different times in life", lead=0.21)
        self.play(marks[1].animate.move_to(pt(3.04, -0.38)), run_time=1.38)
        self.at("in this survey", lead=0.44)
        self.play(FadeOut(concept), FadeOut(topic_tab), run_time=0.44)
        estimate = label("About 40%", 0, 1.98, 55, SURVEY, BOLD)
        qualified = label("Of teens who qualified", 0, 1.04, 34, SURVEY)
        self.at("about 40", lead=0.48)
        self.play(FadeIn(estimate, shift=UP * 0.17), run_time=0.73)
        self.at("teens who qualified", lead=0.36)
        self.play(FadeIn(qualified), run_time=0.68)
        self.at("also qualified for another", lead=0.37)
        self.play(marks.animate.scale(1.13), run_time=1.53)
        self.finish()


class S20Return(SpokenScene):
    def construct(self):
        base = desk()
        sheet, _, _, _ = survey_fold()
        strip, _, marks = overlap()
        marks[0].move_to(pt(-0.99, -0.38))
        marks[1].move_to(pt(3.04, -0.38))
        marks.scale(1.13)
        person = label("One person", 0, -1.55, 34)
        estimate = label("About 40%", 0, 1.98, 55, SURVEY, BOLD)
        qualified = label("Of teens who qualified", 0, 1.04, 34, SURVEY)
        scope = schematic()
        self.add(base, sheet, strip, marks, person, estimate, qualified, scope)
        self.at("this survey used")
        self.play(FadeOut(VGroup(strip, marks, person, estimate, qualified)), run_time=0.43)
        manual = stock(-3.99, 4.05, -1.29, 1.32, "#BDD2DD", cut=0.28, z=5)
        turn_leaf(self, manual, 0.65)
        manual_name = label("DSM-IV groupings", 0, 0.02, 43, SURVEY)
        self.play(FadeIn(manual_name), run_time=0.48)
        self.at("manual groupings", lead=0.12)
        self.play(VGroup(manual, manual_name).animate.shift(UP * 0.32), run_time=0.60)
        self.at("which people were counted", lead=0.58)
        ages = label("U.S. ages 13 to 18", 0, 0.02, 43, SURVEY)
        self.play(FadeOut(manual_name), run_time=0.25)
        self.play(FadeIn(ages), run_time=0.56)
        self.at("what time window", lead=0.37)
        self.play(FadeOut(ages), FadeOut(manual), run_time=0.42)
        lifetime = window_strip(-3.99, 4.05, -0.35, 1.49, (-1.50, 1.41))
        turn_leaf(self, lifetime, 0.81)
        lifetime_name = lifetime_heading("Lifetime").next_to(lifetime, UP, buff=0.24)
        self.play(FadeIn(lifetime_name), run_time=0.52)
        self.at("prevalence describes", lead=0.42)
        self.play(FadeOut(lifetime_name), FadeOut(lifetime), FadeOut(scope), run_time=0.47)
        _, _, fields = field_pair(1.36)
        fields.shift(UP * 0.50)
        fields.left_head = label("How common", -2.33, -0.14, 35, SURVEY)
        fields.right_head = label("How disruptive", 2.33, -0.14, 35, CORAL)
        fields.add(fields.left_head, fields.right_head)
        self.play(FadeIn(fields.left_frame, shift=RIGHT * 0.65), run_time=0.93)
        self.play(FadeIn(fields.left_head), run_time=0.67)
        self.at("severe impairment figures", lead=0.58)
        self.play(FadeIn(fields.right_frame, shift=LEFT * 0.65), run_time=0.82)
        self.play(FadeIn(fields.right_head), run_time=0.52)
        self.at("its impact", lead=0.55)
        self.play(VGroup(base, sheet, fields).animate.scale(0.89), run_time=1.20)
        self.finish()


class S21End(EndCard):
    LINE = "Measure how common a pattern is and how disruptive it is."
