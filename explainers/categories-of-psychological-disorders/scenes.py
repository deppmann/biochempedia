"""Overhead desk and accordion notes for the psychological-disorders film."""

from bp_parts import *
from bp_style import EndCard

# TEAL: symptom patterns. GOLD: duration and folds. RED: disruption.
# Navy, cream, and graphite belong to the desk and stationery.
NAVY = "#202F45"
POCKET = "#293D55"
BINDING = "#445870"
PAPER = "#F6EFDC"
PAPER_SHADE = "#EEE3C7"
CREASE = "#D9B96B"
INK = "#263849"
TEAL_INK = "#096B70"
TEAL_PAPER = "#74AFA5"
AMBER_INK = "#78530D"
CORAL_INK = "#9B3B31"
SKIN = "#CB9170"
SKIN_LINE = "#754C3C"
SLEEVE = "#446379"

FOLD_EDGES = (-3.75, -0.54, 2.67, 5.88)
COLUMNS = (-2.14, 1.07, 4.28)
ROW_Y = -0.12
QUESTION = "Which note tells you more about\nhow worry affects daily life?"


def point(x, y):
    return np.array((x, y, 0.0))


def panel(w, h, where, fill, stroke, radius=0.12, stroke_width=2):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, stroke_color=stroke,
        stroke_width=stroke_width, fill_color=fill, fill_opacity=1,
    ).move_to(where)


def path(vertices, color=INK, width=4):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        [point(x, y) for x, y in vertices]
    )


def binder(closed=False):
    """The right edge and corners of the binder stay fixed when it opens."""
    if closed:
        cover = panel(5.95, 6.16, point(3.18, -0.19), NAVY, BINDING, 0.26, 3)
        spine = panel(0.62, 5.72, point(0.67, -0.19), POCKET, BINDING, 0.13)
        seam = Line(point(1.11, 2.54), point(1.11, -2.92), color=BINDING, stroke_width=2)
        return VGroup(cover, spine, seam)
    cover = panel(12.42, 6.16, point(-0.06, -0.19), NAVY, BINDING, 0.26, 3)
    lining = panel(2.12, 5.55, point(-5.02, -0.20), POCKET, BINDING, 0.13)
    pocket = Polygon(
        point(-5.98, -0.49), point(-4.07, -0.86), point(-4.07, -2.85), point(-5.98, -2.85),
        stroke_width=1.5, stroke_color=BINDING, fill_color=NAVY, fill_opacity=1,
    )
    return VGroup(cover, lining, pocket)


def rings():
    clips = VGroup()
    for y in (1.78, -0.12, -2.02):
        base = panel(0.61, 0.18, point(-3.95, y), BINDING, NAVY, 0.07)
        ring = Ellipse(width=0.73, height=0.29, color=GREY, stroke_width=4).move_to(point(-3.78, y))
        clips.add(VGroup(base, ring))
    return clips


def desk():
    return VGroup(binder(), rings().set_z_index(5))


def fold(index):
    left, right = FOLD_EDGES[index:index + 2]
    base = Polygon(
        point(left, 2.43), point(right, 2.43), point(right, -2.83), point(left, -2.83),
        stroke_width=0, fill_color=PAPER if index % 2 == 0 else PAPER_SHADE,
        fill_opacity=1,
    )
    edge = Polygon(
        point(left, 2.43), point(left + 0.12, 2.43),
        point(left + 0.12, -2.83), point(left, -2.83),
        stroke_width=0, fill_color=GOLD, fill_opacity=0.36,
    )
    return VGroup(base, edge)


def accordion():
    return VGroup(*(fold(i) for i in range(3)))


def schematic():
    return scope_tag(size=28, color=TEXT).move_to(point(-5.00, -2.51))


def label(text, x, y, color=INK, size=35, max_w=8.5):
    return fit_text(text, max_w=max_w, size=size, min_size=28, color=color).move_to(point(x, y))


def bookmark(text, x, y, width, color=TEXT, fill=NAVY):
    height = 1.10 if "\n" in text else 0.80
    tab = boxed_label(text, color=color, size=32, min_size=28, box=(width, height))
    tab[0].set_fill(fill, opacity=1).set_stroke(width=0)
    return tab.move_to(point(x, y))


def manual_page():
    return panel(9.61, 5.26, point(1.07, -0.20), PAPER, CREASE)


def manual_tabs():
    return (
        bookmark("DSM-5-TR", -1.25, 1.80, 2.68),
        bookmark("ICD-11", 2.46, 1.80, 2.45),
    )


def thought(x, y, color=TEAL_INK):
    return VGroup(
        Circle(radius=0.28, stroke_color=color, stroke_width=5).move_to(point(x, y)),
        Dot(point(x + 0.35, y - 0.29), radius=0.078, color=color),
        Dot(point(x + 0.54, y - 0.40), radius=0.051, color=color),
    )


def fear(x, y):
    return path([(x - 0.54, y - 0.10), (x - 0.26, y - 0.10),
                 (x - 0.10, y + 0.30), (x + 0.10, y - 0.28),
                 (x + 0.26, y + 0.15), (x + 0.55, y + 0.15)], TEAL_INK, 6)


def check(x, y):
    return path([(x - 0.29, y), (x - 0.07, y - 0.23), (x + 0.33, y + 0.28)], TEAL_INK, 6)


def checks(xs, y):
    return VGroup(*(check(x, y) for x in xs))


def ink_line(x0, x1, y):
    return Line(point(x0, y), point(x1, y), color=TEAL_INK, stroke_width=7)


def ink_note(mark, width=1.59, height=1.05):
    sheet = panel(width, height, mark.get_center(), TEAL_PAPER, TEAL_INK, 0.14, 0)
    return VGroup(sheet, mark.set_z_index(2))


def book(x, y):
    left = path([(-0.73, 0.49), (-0.25, 0.49), (0, 0.37), (0, -0.60),
                 (-0.25, -0.48), (-0.73, -0.48), (-0.73, 0.49)], width=4)
    right = left.copy().flip(UP, about_point=ORIGIN)
    bars = VGroup(*(Line(point(a, z), point(b, z), color=INK, stroke_width=2.8)
                    for a, b in [(-0.58, -0.22), (0.22, 0.58)] for z in (0.20, -0.04, -0.28)))
    return VGroup(left, right, bars).move_to(point(x, y))


def bed(x, y):
    base = path([(-0.82, -0.47), (-0.82, 0.39), (-0.82, -0.24),
                 (0.82, -0.24), (0.82, -0.47)], width=4.5)
    mattress = panel(1.64, 0.32, point(0, -0.08), PAPER, INK, 0.10)
    pillow = panel(0.47, 0.27, point(-0.51, 0.23), PAPER, INK, 0.09)
    return VGroup(base, mattress, pillow).move_to(point(x, y))


def ball(x, y):
    circle = Circle(radius=0.76, color=INK, stroke_width=4)
    arcs = VGroup(
        ArcBetweenPoints(point(-0.52, 0.55), point(0.52, -0.55), angle=1.55, color=INK, stroke_width=3),
        ArcBetweenPoints(point(-0.52, 0.55), point(0.52, -0.55), angle=-1.55, color=INK, stroke_width=3),
        Line(point(-0.52, -0.55), point(0.52, 0.55), color=INK, stroke_width=3.5),
    )
    return VGroup(circle, arcs).move_to(point(x, y))


def mood(x, y, smile=False):
    face = Circle(radius=0.49, color=TEAL_INK, stroke_width=4)
    eyes = VGroup(*(Dot(point(a, 0.12), radius=0.044, color=TEAL_INK) for a in (-0.16, 0.16)))
    if smile:
        mouth = ArcBetweenPoints(point(-0.27, -0.10), point(0.27, -0.10),
                                 angle=PI / 2, color=TEAL_INK, stroke_width=4)
    else:
        mouth = Line(point(-0.13, -0.17), point(0.13, -0.17), color=TEAL_INK, stroke_width=3)
    return VGroup(face, eyes, mouth).move_to(point(x, y))


def activity(x, y):
    bolt = Polygon(
        point(-0.05, 0.54), point(0.35, 0.54), point(0.10, 0.09),
        point(0.46, 0.09), point(-0.22, -0.53), point(-0.06, -0.07), point(-0.37, -0.07),
        stroke_color=TEAL_INK, stroke_width=3, fill_color=TEAL, fill_opacity=0.42,
    )
    return bolt.move_to(point(x, y))


def person(x, y, color=INK):
    head = Circle(radius=0.23, stroke_color=color, stroke_width=4).move_to(point(0, 0.46))
    shoulders = ArcBetweenPoints(point(-0.46, -0.36), point(0.46, -0.36),
                                 angle=-2.80, color=color, stroke_width=4)
    base = Line(point(-0.46, -0.36), point(0.46, -0.36), color=color, stroke_width=4)
    return VGroup(head, shoulders, base).move_to(point(x, y))


def social_panel():
    return VGroup(
        person(-0.13, 0.05, TEAL_INK).scale(1.40),
        VGroup(person(2.10, 0.43), person(3.49, 0.82), person(4.72, 0.36)),
    )


def clip(x, y):
    """A coral binder clip marks disruption to a routine."""
    handle = path([(-0.26, 0.12), (-0.15, 0.49), (0.15, 0.49), (0.26, 0.12)],
                  CORAL_INK, 6)
    jaw = Polygon(
        point(-0.58, 0.12), point(0.58, 0.12), point(0.46, -0.58), point(-0.46, -0.58),
        stroke_color=CORAL_INK, stroke_width=3, fill_color="#CC584D", fill_opacity=1,
    )
    lip = Line(point(-0.45, -0.44), point(0.45, -0.44), color="#F3B9A7", stroke_width=3)
    return VGroup(handle, jaw, lip).move_to(point(x, y))


def duration(x0, x1, y):
    return path([(x0, y + 0.21), (x0, y), (x1, y), (x1, y + 0.21)], AMBER_INK, 5)


def exam():
    sheet = panel(5.46, 5.85, point(-3.12, 0.0), PAPER, CREASE)
    response_rows = VGroup()
    for y in (0.81, 0.11, -0.59, -1.29, -1.99):
        box = Square(side_length=0.20, color=BINDING, stroke_width=2).move_to(point(-5.14, y))
        line = Line(point(-4.83, y), point(-1.66, y), color=GREY, stroke_width=2)
        response_rows.add(VGroup(box, line))
    return VGroup(sheet, response_rows, label("Exam", -3.11, 1.96, size=47))


def pencil():
    wood = Polygon(point(-1.54, 0), point(-1.11, 0.12), point(-1.11, -0.12),
                   stroke_width=0, fill_color=CREASE, fill_opacity=1)
    lead_tip = Polygon(point(-1.55, 0), point(-1.40, 0.045), point(-1.40, -0.045),
                       stroke_width=0, fill_color=INK, fill_opacity=1)
    shaft = Rectangle(width=2.54, height=0.23, stroke_width=0, fill_color=GOLD,
                      fill_opacity=1).move_to(point(0.16, 0))
    eraser = panel(0.31, 0.23, point(1.53, 0), SKIN, SKIN_LINE, 0.05, 1)
    return VGroup(wood, shaft, lead_tip, eraser).rotate(-0.57).move_to(point(-3.25, -0.46))


def hand(x, y, gesture="point"):
    """Simple overhead hand with its index pointing left, or fingers around the pencil."""
    palm = Ellipse(width=1.37, height=0.94, stroke_color=SKIN_LINE, stroke_width=2,
                   fill_color=SKIN, fill_opacity=1).move_to(point(0.38, -0.08))
    cuff = panel(0.68, 0.67, point(1.02, -0.16), SLEEVE, INK, 0.08)
    index = panel(1.22, 0.26, point(-0.45, 0.26), SKIN, SKIN_LINE, 0.13, 2)
    middle = panel(0.83, 0.25, point(-0.12, 0.02), SKIN, SKIN_LINE, 0.12)
    thumb = panel(0.76, 0.29, point(-0.02, -0.37), SKIN, SKIN_LINE, 0.13)
    if gesture == "grip":
        index.rotate(-0.45, about_point=point(0.14, 0.22))
        middle.rotate(-0.45, about_point=point(0.26, 0.02))
        thumb.rotate(0.50, about_point=point(0.29, -0.38)).shift(UP * 0.28)
    return VGroup(cuff, palm, index, middle, thumb).move_to(point(x, y))


def heart(x, y):
    outline = VMobject(stroke_color=TEAL_INK, stroke_width=5)
    outline.set_points_smoothly([
        point(0, -0.40), point(-0.51, 0.10), point(-0.32, 0.46), point(0, 0.30),
        point(0.32, 0.46), point(0.51, 0.10), point(0, -0.40),
    ])
    return outline.move_to(point(x, y))


def routines():
    return book(COLUMNS[0], -0.86), bed(COLUMNS[1], -0.86), book(COLUMNS[2], -0.86)


def thought_rows():
    return (
        VGroup(*(ink_note(thought(x, 0.88), width=1.44, height=0.86) for x in (-0.14, 1.54, 3.23))),
        checks((-0.14, 1.54, 3.23), -0.74),
    )


def event_marker():
    marker = Dot(point(-2.44, 0.0), radius=0.20, color=AMBER_INK)
    name = place_label(label("Traumatic event", 0, 0, AMBER_INK, size=30, max_w=2.75),
                       marker, dirs=(UP,), buff=0.31)
    return VGroup(marker, name)


def trauma_marks():
    marks = (
        thought(0, 0),
        path([(-0.33, 0.35), (-0.33, -0.13), (0.33, -0.13), (0.10, -0.36)], TEAL_INK, 5),
        mood(0, 0).scale(0.82),
        activity(0, 0).scale(0.82),
    )
    slots = ((COLUMNS[1], 0.90), (COLUMNS[2], 0.90), (COLUMNS[1], -1.00), (COLUMNS[2], -1.00))
    return tuple(ink_note(mark.move_to(point(x, y)), width=1.28, height=1.21)
                 for (x, y), mark in zip(slots, marks))


def leaf_marks(y=0.0):
    return (
        fear(COLUMNS[0], y),
        VGroup(thought(COLUMNS[1] - 0.35, y), check(COLUMNS[1] + 0.55, y)),
        VGroup(Dot(point(COLUMNS[2] - 0.60, y), radius=0.11, color=TEAL_INK),
               ink_line(COLUMNS[2] - 0.29, COLUMNS[2] + 0.60, y)),
    )


def mood_page():
    basketball = VGroup(ball(1.02, 0.26), label("Basketball", 1.02, -0.77, size=28))
    return basketball, ink_line(-2.48, 4.58, -1.06)


def schoolwork_clip():
    return clip(2.57, 0.15).set_z_index(2)


def bipolar_marks():
    return (
        VGroup(mood(-2.82, 0.56), activity(-1.63, 0.56).scale(0.72)),
        VGroup(mood(0.43, 0.56), activity(1.73, 0.56)),
        VGroup(mood(3.58, 0.56), activity(4.80, 0.56).scale(0.72)),
    )


def mania_icons():
    return mood(COLUMNS[1], 0.45, smile=True).scale(1.32), activity(COLUMNS[2], 0.45).scale(1.33)


def mania_labels():
    return (
        label("Mania", COLUMNS[1], 1.83, TEAL_INK, size=43),
        Paragraph("High or irritable", "mood", alignment="center", line_spacing=0.5,
                  font=FONT, font_size=28, color=TEAL_INK).move_to(point(COLUMNS[1], -0.91)),
        Paragraph("More energy", "or activity", alignment="center", line_spacing=0.5,
                  font=FONT, font_size=30, color=TEAL_INK).move_to(point(COLUMNS[2], -1.16)),
    )


def note(y):
    sheet = panel(8.97, 1.77, point(0.96, y), PAPER, CREASE).set_z_index(1)
    return VGroup(sheet, fear(-2.65, y).set_z_index(2))


def worry_label(y):
    return bookmark("Months of worry", -0.43, y, 2.97, AMBER_INK, "#EBD39D")


def worry_clip(y):
    return VGroup(clip(1.75, y).scale(0.81),
                  bookmark("Sleep and\nschoolwork", 3.80, y, 2.79, fill=CORAL_INK))


def comparing(raise_by=0, slide_right=0):
    y_top, y_bottom = 0.67 + raise_by, -1.49 + raise_by
    return VGroup(note(y_top), note(y_bottom), worry_label(y_top).set_z_index(2),
                  worry_label(y_bottom).set_z_index(2)).shift(RIGHT * slide_right)


def questioned_notes():
    top, bottom, upper_duration, lower_duration = comparing()
    for note_sheet in (top, bottom):
        note_sheet[1].set_stroke(width=8)
    for tab in (upper_duration, lower_duration):
        tab[0].set_fill("#DFB75A")
    return top, bottom, upper_duration, lower_duration


def display_question():
    return question_card(QUESTION, y=2.38, color=TEXT, size=28, max_w=9.14).move_to(point(0.96, 2.38))


def end_transition(scene):
    scene.wait(max(1 / config.frame_rate, scene.narration_s - scene.elapsed()))


class S00Hook(SpokenScene):
    def construct(self):
        paper, closed = exam(), binder(closed=True)
        pen, grip = pencil(), hand(-1.88, -1.15, "grip").rotate(-0.33)
        self.add(paper, closed, pen, grip)
        self.at("fear become")
        self.play(Transform(grip, hand(-1.98, -0.99, "grip").rotate(-0.47)),
                  pen.animate.rotate(-0.19, about_point=pen.get_left()), run_time=0.74)
        self.at("before a big test")
        self.play(grip.animate.shift(LEFT * 0.30 + UP * 0.16),
                  pen.animate.shift(LEFT * 0.28 + UP * 0.14), run_time=0.81)
        self.at("heart might race", lead=0.36)
        h = heart(-4.97, 1.62)
        self.play(Create(h), run_time=0.48)
        self.play(h.animate.scale(1.21), run_time=0.52)
        self.play(h.animate.scale(1 / 1.21), run_time=0.44)
        self.at("turn in", lead=0)
        self.play(FadeOut(VGroup(paper, h), shift=UP * 0.63), run_time=0.78)
        self.at("body settles", lead=0)
        self.play(Transform(grip, hand(-1.81, -1.20).rotate(-0.33)),
                  pen.animate.rotate(0.18), run_time=0.75)
        self.at("clinicians look", lead=1.30)
        opened, pages, tag = desk(), accordion(), schematic()
        self.play(FadeOut(VGroup(pen, grip), shift=DOWN * 0.56, run_time=0.59),
                  LaggedStart(ReplacementTransform(closed, opened[0]),
                              GrowFromEdge(pages[0], LEFT), FadeIn(opened[1]),
                              lag_ratio=0.50, run_time=1.25))
        self.at("how long", lead=0.30)
        self.play(GrowFromEdge(pages[1], LEFT), GrowFromEdge(pages[2], LEFT),
                  FadeIn(tag), run_time=0.79)
        mark = fear(-2.14, ROW_Y)
        self.play(Create(mark), run_time=0.67)
        self.at("how much it disrupts", lead=0.35)
        icon = book(COLUMNS[2], ROW_Y)
        self.play(FadeIn(icon), run_time=0.43)
        self.play(FadeIn(clip(4.76, -0.30), shift=UP * 0.53), run_time=0.72)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Major Categories of Psychological Disorders"
    TITLE = "How Clinicians Group Psychological Disorders"

    def construct(self):
        pages = accordion()
        title = fit_text(self.TITLE, max_w=12.3, size=41, min_size=31, color=TEXT,
                         font=TITLE_FONT).move_to(point(-0.27, 3.36))
        self.add(desk(), pages[0], pages[1], title)
        self.play(GrowFromEdge(pages[2], LEFT), run_time=0.85)
        end_transition(self)


class S02ManualTabs(NarratedScene):
    def construct(self):
        pages = accordion()
        reference = manual_page()
        dsm, icd = manual_tabs()
        palm = hand(-3.22, 0.62)
        self.add(desk(), pages)
        self.play(FadeIn(palm, shift=RIGHT * 0.47), pages.animate.shift(LEFT * 0.12), run_time=0.65)
        self.play(FadeOut(palm, shift=LEFT * 0.40), FadeOut(pages, shift=LEFT * 0.40), run_time=0.68)
        self.play(GrowFromEdge(reference, LEFT), run_time=1.04)
        self.play(FadeIn(dsm, shift=DOWN * 0.35), run_time=0.55)
        self.play(FadeIn(icd, shift=DOWN * 0.35), run_time=0.55)
        end_transition(self)


class S03Manuals(SpokenScene):
    def construct(self):
        reference = manual_page()
        dsm, icd = manual_tabs()
        self.add(desk(), reference, dsm, icd)
        self.at("shared reference")
        pointer = hand(-0.10, 0.47).rotate(-0.25)
        self.play(FadeIn(pointer, shift=LEFT * 0.42), run_time=0.8)
        self.at("dsm 5 tr")
        self.play(pointer.animate.shift(LEFT * 0.38 + UP * 0.12), run_time=0.70)
        self.at("icd 11")
        self.play(pointer.animate.shift(RIGHT * 3.70), run_time=0.73)
        self.play(FadeOut(pointer, shift=DOWN * 0.4), run_time=0.47)
        self.at("the manuals describe", lead=0.65)
        self.play(FadeOut(dsm, shift=DOWN * 0.34), FadeOut(icd, shift=DOWN * 0.34), run_time=0.50)
        pages, tag = accordion(), schematic()
        self.remove(reference)
        self.add(pages[0], pages[1], pages[2], tag)
        mark = ink_note(fear(-2.14, 0.32), width=2.57, height=1.31)
        self.play(GrowFromEdge(mark[0], LEFT), run_time=0.44)
        self.play(Create(mark[1]), run_time=0.50)
        self.at("how long they")
        bracket = duration(-2.52, 4.64, -0.94)
        strip = panel(7.37, 0.51, point(1.06, -0.82), "#E9C775", AMBER_INK, 0.08, 0)
        self.play(GrowFromEdge(strip, LEFT), run_time=0.78)
        self.play(Create(bracket), run_time=0.81)
        self.at("the pattern causes")
        icon = book(3.43, 0.26)
        self.play(FadeIn(icon), run_time=0.68)
        self.at("distress or disruption")
        interrupt = clip(5.04, 0.00)
        self.play(FadeIn(interrupt, shift=UP * 0.65),
                  icon.animate.shift(DOWN * 0.24), run_time=1.02)
        self.at("check for other", lead=0.6)
        overlay = panel(2.43, 1.48, point(0.99, 0.21), "#E3CE9E", CREASE, stroke_width=0)
        fingers = hand(1.50, 0.00)
        self.play(FadeIn(overlay), FadeIn(fingers, shift=LEFT * 0.52), run_time=0.62)
        self.play(overlay.animate.shift(UP * 0.67).rotate(-0.15),
                  fingers.animate.shift(UP * 0.67), run_time=0.65)
        self.play(overlay.animate.shift(DOWN * 0.67).rotate(0.15),
                  fingers.animate.shift(DOWN * 0.67), run_time=0.70)
        self.play(FadeOut(fingers, shift=UP * 0.52), run_time=0.42)
        self.finish()


class S04SameDeskLater(NarratedScene):
    def construct(self):
        pages = accordion()
        mark = ink_note(fear(COLUMNS[0], 0.50))
        routine = routines()
        self.add(desk(), pages[0], mark)
        self.play(GrowFromEdge(pages[1], LEFT), run_time=0.75)
        self.play(GrowFromEdge(pages[2], LEFT), run_time=0.75)
        self.play(LaggedStart(*(FadeIn(icon) for icon in routine), lag_ratio=0.45), run_time=0.93)
        self.play(mark.animate.move_to(point(COLUMNS[1], 0.50)), run_time=0.55)
        self.play(mark.animate.move_to(point(COLUMNS[0], 0.50)),
                  FadeIn(schematic()), run_time=0.66)
        end_transition(self)


class S05Anxiety(SpokenScene):
    def construct(self):
        icons = routines()
        marks = [ink_note(fear(x, 0.50)) for x in COLUMNS]
        self.add(desk(), accordion(), schematic(), *icons, marks[0])
        self.at("keeps returning")
        self.play(LaggedStart(*(FadeIn(m, shift=RIGHT * 0.32) for m in marks[1:]), lag_ratio=0.64),
                  run_time=1.55)
        self.at("persistent excessive")
        self.play(LaggedStart(*(m[0].animate.set_fill("#589D93") for m in marks), lag_ratio=0.50),
                  run_time=1.73)
        self.at("interferes with", lead=0.33)
        interruption = clip(4.79, -0.92)
        self.play(FadeIn(interruption, shift=UP * 0.65), run_time=1.02)
        self.at("an anxiety disorder", lead=0)
        title = label("Anxiety disorder", 1.10, 1.77, TEAL_INK, size=38)
        self.play(FadeIn(title), run_time=0.65)
        self.at("fear can center", lead=0.71)
        self.play(FadeOut(VGroup(*icons, *marks, interruption, title)), run_time=0.60)
        group = social_panel()
        self.play(FadeIn(group, shift=RIGHT * 0.26), run_time=1.00)
        self.at("being judged")
        under = ink_line(-0.91, 0.65, -0.80)
        self.play(Create(under), run_time=0.77)
        self.at("social anxiety disorder", lead=0)
        self.play(FadeIn(bookmark("Social anxiety disorder", 1.12, 1.82, 5.23)), run_time=0.79)
        self.finish()


class S06OpenNote(NarratedScene):
    def construct(self):
        pages = accordion()
        group, under = social_panel(), ink_line(-0.91, 0.65, -0.80)
        heading = bookmark("Social anxiety disorder", 1.12, 1.82, 5.23)
        thoughts, rituals = thought_rows()
        self.add(desk(), pages, schematic(), group, under, heading)
        self.play(FadeOut(VGroup(group, under, heading), shift=DOWN * 0.35), run_time=0.68)
        self.play(FadeOut(pages, shift=LEFT * 0.6), run_time=0.48)
        self.play(GrowFromEdge(accordion(), LEFT), run_time=0.76)
        self.play(Create(thoughts[0]), run_time=0.50)
        self.play(LaggedStart(*(Create(r) for r in rituals), lag_ratio=0.55), run_time=0.74)
        self.play(Create(thoughts[1]), run_time=0.58)
        end_transition(self)


class S07Compulsions(SpokenScene):
    def construct(self):
        thoughts, rituals = thought_rows()
        self.add(desk(), accordion(), schematic(), thoughts[0], thoughts[1], rituals)
        self.at("unwanted thought")
        self.play(Create(thoughts[2]), run_time=1.28)
        self.at("keeps intruding")
        trace = ink_line(-0.46, 3.67, 0.22)
        self.play(Create(trace), run_time=1.49)
        self.at("called obsessions")
        self.play(FadeIn(bookmark("Obsessions", -2.30, 0.88, 2.37)), run_time=0.72)
        self.at("repeated actions", lead=0.42)
        finger = hand(0.42, -1.53).rotate(-0.27)
        self.play(FadeIn(finger, shift=LEFT * 0.49), run_time=0.58)
        self.play(finger.animate.shift(RIGHT * 2.91), run_time=1.62)
        self.at("are called compulsions")
        self.play(FadeOut(finger, shift=DOWN * 0.38), run_time=0.44)
        self.play(FadeIn(bookmark("Compulsions", -2.27, -0.74, 2.65)), run_time=0.66)
        self.at("obsessive compulsive disorder", lead=0)
        heading = bookmark("Obsessive-compulsive disorder", 1.15, 1.85, 5.58)
        self.play(FadeIn(heading, shift=DOWN * 0.37), run_time=0.72)
        self.at("either or both")
        self.play(*(m[1].animate.set_stroke(width=6.5) for m in thoughts),
                  rituals.animate.set_stroke(width=8), run_time=1.04)
        self.at("people often perform")
        distress = clip(4.77, -0.78)
        self.play(FadeIn(distress, shift=UP * 0.34), run_time=0.54)
        finger = hand(0.42, -1.53).rotate(-0.27)
        self.play(FadeIn(finger, shift=LEFT * 0.28), run_time=0.43)
        self.play(finger.animate.shift(RIGHT * 2.91), run_time=1.15)
        self.at("ease distress")
        self.play(distress.animate.shift(RIGHT * 0.36 + DOWN * 0.44).rotate(-0.48),
                  FadeOut(finger, shift=DOWN * 0.43), run_time=0.76)
        self.finish()


class S08EventMarker(NarratedScene):
    def construct(self):
        thoughts, rituals = thought_rows()
        page = accordion()
        heading = bookmark("Obsessive-compulsive disorder", 1.15, 1.85, 5.58)
        prior = VGroup(thoughts, rituals, heading, ink_line(-0.46, 3.67, 0.22),
                       bookmark("Obsessions", -2.30, 0.88, 2.37),
                       bookmark("Compulsions", -2.27, -0.74, 2.65),
                       clip(4.77, -0.78).shift(RIGHT * 0.36 + DOWN * 0.44).rotate(-0.48))
        self.add(desk(), page, schematic(), prior)
        self.play(FadeOut(prior, shift=LEFT * 0.46), run_time=0.77)
        self.play(FadeOut(page, shift=LEFT * 0.57), run_time=0.50)
        self.play(GrowFromEdge(fold(0), LEFT), run_time=0.83)
        marker = event_marker()
        palm = hand(-1.76, -0.38).rotate(-0.15)
        self.play(FadeIn(palm, shift=LEFT * 0.33), FadeIn(marker[0], shift=LEFT * 0.29), run_time=0.58)
        self.play(FadeOut(palm, shift=DOWN * 0.46), FadeIn(marker[1]), run_time=0.61)
        end_transition(self)


class S09Trauma(SpokenScene):
    def construct(self):
        self.add(desk(), fold(0), event_marker())
        self.at("a different pattern", lead=0.33)
        self.play(GrowFromEdge(fold(1), LEFT), run_time=0.92)
        self.play(GrowFromEdge(fold(2), LEFT), FadeIn(schematic()), run_time=0.86)
        self.at("post traumatic stress", lead=0)
        heading = bookmark("Post-traumatic stress disorder", 1.05, 1.80, 6.39)
        self.play(FadeIn(heading), run_time=0.86)
        marks = trauma_marks()
        names = ("Nightmares", "Avoidance", "Mood or\nthinking", "Alertness\nor reactions")
        cues = ("involve nightmares", "avoidance", "changes in mood", "in alertness")
        labels = []
        for cue, name, mark in zip(cues, names, marks):
            self.at(cue, lead=0.53)
            if not labels:
                self.play(FadeOut(heading), run_time=0.24)
            current = VGroup(*(T(line, size=28, color=INK) for line in name.splitlines()))
            current.arrange(DOWN, buff=0.13).next_to(mark, DOWN, buff=0.17)
            self.play(Create(mark), FadeIn(current), run_time=0.72)
            labels.append(current)
        self.at("its symptoms last", lead=-0.40)
        self.play(FadeOut(VGroup(*labels)), run_time=0.24)
        trace = ink_line(-0.25, 4.85, 0.0)
        self.play(ReplacementTransform(VGroup(*marks), trace), run_time=0.34)
        self.at("over a month", lead=0.02)
        bracket = duration(-0.25, 4.85, -0.71)
        threshold = bookmark("Over one month", 2.29, -1.34, 3.75, AMBER_INK, "#EBD39D")
        self.play(Create(bracket), run_time=0.64)
        self.play(FadeIn(threshold), run_time=0.47)
        self.at("distress or disruption")
        self.play(FadeIn(clip(4.77, 0.02), shift=UP * 0.50), run_time=0.86)
        self.finish()


class S10FilePatterns(NarratedScene):
    def construct(self):
        pages, marker = accordion(), event_marker()
        trace = ink_line(-0.25, 4.85, 0.0)
        bracket = duration(-0.25, 4.85, -0.71)
        threshold = bookmark("Over one month", 2.29, -1.34, 3.75, AMBER_INK, "#EBD39D")
        impact = clip(4.77, 0.02)
        self.add(desk(), pages, schematic(), marker, trace, bracket, threshold, impact)
        self.play(FadeOut(VGroup(marker, bracket, threshold, impact)), run_time=0.69)
        marks = leaf_marks()
        self.play(ReplacementTransform(trace, marks[2]),
                  pages[2].animate.set_fill(PAPER_SHADE, opacity=1), run_time=0.72)
        self.play(GrowFromEdge(marks[1], LEFT), run_time=0.76)
        self.play(GrowFromEdge(marks[0], LEFT), run_time=0.76)
        end_transition(self)


class S11GuidingIdea(SpokenScene):
    def construct(self):
        pages, marks = accordion(), leaf_marks()
        self.add(desk(), pages, schematic(), *marks)
        self.at("group recurring")
        traces = leaf_marks(1.34)
        notes = VGroup(*(panel(2.23, 1.16, point(x, 1.36), TEAL_PAPER, TEAL_INK, stroke_width=0)
                         for x in COLUMNS))
        sets = [VGroup(note_box, trace) for note_box, trace in zip(notes, traces)]
        self.play(LaggedStart(*(FadeIn(s, shift=DOWN * 0.38) for s in sets), lag_ratio=0.47),
                  run_time=1.74)
        self.at("shared clinical features", lead=0.35)
        self.play(LaggedStart(*(s.animate.shift(DOWN * 0.43) for s in sets), lag_ratio=0.56),
                  run_time=2.35)
        self.at("conditions are related")
        matches = VGroup(*(ink_line(x - 0.57, x + 0.57, -0.70) for x in COLUMNS))
        self.play(LaggedStart(*(Create(line) for line in matches), lag_ratio=0.60), run_time=1.17)
        self.at("describe what they see")
        rule = label("Shared clinical features", 0.96, -1.59, TEAL_INK, size=39)
        self.play(FadeIn(rule), run_time=1.00)
        self.at("new evidence")
        self.play(FadeOut(VGroup(*sets), shift=LEFT * 0.31), FadeOut(rule), run_time=0.90)
        VGroup(*marks, matches).set_z_index(2)
        self.at("different relationships")
        self.play(GrowFromEdge(manual_page().set_z_index(1), LEFT), run_time=1.58)
        revision = panel(1.60, 0.51, point(-1.74, 2.42), GOLD, AMBER_INK)
        self.play(FadeIn(revision.set_z_index(2), shift=UP * 0.20), run_time=0.63)
        self.at("manuals can revise")
        self.play(revision.animate.shift(RIGHT * 5.91), run_time=1.96)
        self.finish()


class S12MoodPage(NarratedScene):
    def construct(self):
        page, marks = manual_page(), leaf_marks()
        revision = panel(1.60, 0.51, point(4.17, 2.42), GOLD, AMBER_INK)
        matches = VGroup(*(ink_line(x - 0.57, x + 0.57, -0.70) for x in COLUMNS))
        basketball, trace = mood_page()
        self.add(desk(), page, schematic(), *marks, revision, matches)
        self.play(FadeOut(VGroup(*marks, revision, matches), shift=LEFT * 0.30), run_time=0.40)
        self.play(FadeOut(page, shift=LEFT * 0.55), run_time=0.37)
        self.play(GrowFromEdge(accordion(), LEFT), run_time=0.97)
        self.play(FadeIn(basketball), run_time=0.64)
        self.play(Create(trace), run_time=1.20)
        end_transition(self)


class S13Depression(SpokenScene):
    def construct(self):
        basketball, trace = mood_page()
        self.add(desk(), accordion(), schematic(), basketball, trace)
        self.at("center on mood")
        mood_icon = mood(-1.86, 0.22)
        self.play(Create(mood_icon), run_time=0.89)
        self.at("a depressive disorder")
        heading = bookmark("Depressive disorder", 1.03, 1.78, 4.65)
        self.play(FadeIn(heading), run_time=0.78)
        self.at("lasting low mood")
        low = label("Low mood", -1.86, -0.55, TEAL_INK, size=29)
        self.play(FadeIn(low), run_time=0.60)
        self.at("loss of interest", lead=0.18)
        crease = Line(point(1.10, 1.14), point(1.10, -0.60), color=CREASE, stroke_width=2.5)
        paper = Polygon(
            point(1.10, 1.14), point(2.30, 0.99), point(2.30, -0.42), point(1.10, -0.60),
            fill_color="#E4D5AC", fill_opacity=1, stroke_width=0,
        )
        flap = VGroup(paper, crease).set_z_index(1)
        self.play(GrowFromEdge(flap, RIGHT), run_time=0.77)
        self.at("makes daily life harder")
        interruption = clip(4.51, -0.59).set_z_index(2)
        self.play(FadeOut(VGroup(basketball, flap), shift=RIGHT * 0.37),
                  FadeIn(interruption, shift=UP * 0.51), run_time=0.89)
        self.at("major depressive episode", lead=0.32)
        self.play(FadeOut(VGroup(low, mood_icon)), run_time=0.63)
        self.play(swap(heading, label("Major depressive episode", 1.03, 1.78, TEAL_INK, size=38),
                       run_time=0.81))
        self.at("at least 2 weeks", lead=0.74)
        bracket = duration(-2.48, 4.58, -1.45)
        self.play(Create(bracket), run_time=0.57)
        self.play(FadeIn(label("At least two weeks", 1.06, -2.03, AMBER_INK)), run_time=0.39)
        self.at("affect sleep", lead=0.35)
        sleep = bed(1.03, 0.26)
        self.play(FadeIn(sleep), run_time=0.60)
        self.at("or concentration", lead=0.03)
        reading = book(1.03, 0.26)
        self.play(FadeOut(sleep), run_time=0.36)
        self.play(FadeIn(reading), run_time=0.62)
        self.at("trouble concentrating")
        self.play(interruption.animate.move_to(point(3.66, -0.57)), run_time=0.65)
        self.at("make schoolwork harder", lead=0.14)
        self.play(interruption.animate.move_to(schoolwork_clip()), run_time=0.89)
        self.finish()


class S14NewPattern(NarratedScene):
    def construct(self):
        pages = accordion()
        old = VGroup(book(1.03, 0.26), schoolwork_clip(),
                     ink_line(-2.48, 4.58, -1.06), duration(-2.48, 4.58, -1.45),
                     label("At least two weeks", 1.06, -2.03, AMBER_INK),
                     label("Major depressive episode", 1.03, 1.78, TEAL_INK, size=38))
        periods = bipolar_marks()
        self.add(desk(), pages, schematic(), old)
        self.play(FadeOut(old, shift=LEFT * 0.32), run_time=0.77)
        self.play(FadeOut(pages, shift=LEFT * 0.42), run_time=0.56)
        self.play(GrowFromEdge(fold(0), LEFT), run_time=0.71)
        self.play(GrowFromEdge(fold(1), LEFT), FadeIn(periods[0]), run_time=0.83)
        self.play(GrowFromEdge(fold(2), LEFT), run_time=0.56)
        end_transition(self)


class S15Bipolar(SpokenScene):
    def construct(self):
        periods = bipolar_marks()
        face, bolt = mania_icons()
        mania, high, more = mania_labels()
        pages = accordion()
        self.add(desk(), pages, schematic(), periods[0])
        self.at("distinct shifts", lead=0.33)
        self.play(FadeIn(periods[1], shift=RIGHT * 0.40), run_time=1.22)
        self.at("energy and activity")
        self.play(FadeIn(periods[2], shift=RIGHT * 0.35), run_time=1.00)
        self.at("occur in bipolar")
        heading = bookmark("Bipolar disorders", 1.07, 1.83, 3.92)
        self.play(FadeIn(heading, shift=DOWN * 0.38), run_time=1.09)
        self.at("one kind of episode", lead=0.51)
        self.play(FadeOut(VGroup(periods[0], periods[2])), run_time=0.69)
        self.play(periods[1][0].animate.move_to(face),
                  periods[1][1].animate.move_to(bolt), run_time=0.80)
        self.at("called mania")
        self.play(swap(heading, mania, run_time=0.91))
        self.at("mood is unusually high", lead=0.55)
        self.play(Transform(periods[1][0], face), run_time=0.68)
        self.play(FadeIn(high), run_time=0.64)
        self.at("energy or activity", lead=0.49)
        self.play(Transform(periods[1][1], bolt), run_time=0.70)
        self.play(FadeIn(more), run_time=0.66)
        self.finish()


class S16CompareNotes(NarratedScene):
    def construct(self):
        old = VGroup(*mania_icons(), *mania_labels())
        top, bottom, upper_duration, lower_duration = comparing(raise_by=0.25, slide_right=0.64)
        pages = accordion()
        tag = schematic()
        self.add(desk(), pages, old, tag)
        self.play(FadeOut(VGroup(pages, old), shift=LEFT * 0.63), FadeOut(tag), run_time=0.91)
        palm = hand(-3.89, 0.91).scale(0.79).rotate(PI).set_z_index(3)
        self.play(FadeIn(top, shift=LEFT * 0.82), FadeIn(palm, shift=LEFT * 0.51), run_time=0.79)
        self.play(FadeIn(bottom, shift=LEFT * 0.82), palm.animate.shift(DOWN * 2.12), run_time=0.79)
        self.play(GrowFromEdge(upper_duration[0], LEFT), FadeOut(palm, shift=LEFT * 0.51), run_time=0.49)
        self.play(GrowFromEdge(lower_duration[0], LEFT), run_time=0.49)
        end_transition(self)


class S17Predict(SpokenScene):
    def construct(self):
        top, bottom, upper_duration, lower_duration = comparing(raise_by=0.25, slide_right=0.64)
        self.add(desk(), top, bottom, upper_duration[0], lower_duration[0])
        self.at("two notes")
        self.play(top[1].animate.set_stroke(width=8), run_time=0.69)
        self.play(bottom[1].animate.set_stroke(width=8), run_time=0.69)
        self.at("both say", lead=0.52)
        self.play(FadeIn(upper_duration[1]), upper_duration[0].animate.set_fill("#DFB75A"), run_time=0.47)
        self.play(FadeIn(lower_duration[1]), lower_duration[0].animate.set_fill("#DFB75A"), run_time=0.47)
        pair = VGroup(top, bottom, upper_duration, lower_duration)
        self.at("one adds", lead=0)
        self.play(pair.animate.shift(DOWN * 0.25), run_time=1.02)
        self.at("which note tells you", lead=0.42)
        self.play(FadeIn(display_question()), run_time=1.03)
        self.at("daily life", lead=0)
        self.play(pair.animate.shift(LEFT * 0.64), run_time=1.81, rate_func=linear)
        self.finish()


class S18Think(NarratedScene):
    def construct(self):
        self.add(desk(), *questioned_notes(), display_question())
        self.wait(self.narration_s)


class S19Return(SpokenScene):
    def construct(self):
        top, bottom, upper_duration, lower_duration = questioned_notes()
        impact = worry_clip(bottom.get_y()).set_z_index(2)
        question = display_question()
        self.add(desk(), top, bottom, upper_duration, lower_duration, question)
        self.at("the note about", lead=0)
        self.play(FadeOut(question), run_time=0.28)
        self.play(bottom[0].animate.set_fill("#F6D7AD"), FadeIn(impact),
                  run_time=0.54, rate_func=linear)
        self.at("sleep and schoolwork", lead=0)
        selected = VGroup(bottom, lower_duration, impact)
        self.play(selected.animate.shift(UP * 0.58),
                  VGroup(top, upper_duration).animate.shift(UP * 0.58), run_time=1.07)
        self.at("what the worry interrupts")
        self.play(impact[0][1].animate.set_fill("#9B3B31"), run_time=0.87)
        self.at("the same duration")
        self.play(upper_duration[0].animate.set_fill("#F7D98C"),
                  lower_duration[0].animate.set_fill("#F7D98C"), run_time=0.86)
        self.at("different effects")
        self.play(impact[0][1].animate.set_fill("#CC584D"), run_time=0.67)
        self.at("a clinician considers")
        self.play(FadeOut(VGroup(top, upper_duration), shift=LEFT * 0.48), run_time=0.94)
        self.at("whole pattern")
        selected.set_z_index(2)
        pages = accordion().set_z_index(1)
        self.play(GrowFromEdge(pages, LEFT), run_time=0.73)
        self.play(selected.animate.shift(UP * 0.63), run_time=0.72)
        self.at("reaching a diagnosis")
        tag = schematic()
        self.play(FadeIn(tag), run_time=0.58)
        self.at("the details")
        self.play(FadeOut(pages[2], shift=LEFT * 0.51), FadeOut(tag),
                  selected.animate.shift(LEFT * 0.26), run_time=1.14)
        self.finish()


class S20End(EndCard):
    LINE = "Group disorders by the clinical features they share."
