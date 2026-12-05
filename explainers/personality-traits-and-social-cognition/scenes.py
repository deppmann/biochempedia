"""Personality on a Scale, animated on a school noticeboard."""

import os
from math import comb

from bp_parts import *
from bp_style import EndCard

# Colour map from the reference palette: BLUE trait scales, PURPLE beliefs,
# AMBER actions, GREEN surroundings, GREY neutral measures, TEXT portraits.
PURPLE = "#A888E0"
AMBER = GOLD
BOARD = "#2C3545"
PAPER = "#203448"
RAIL_FILL = "#24485E"
ACTIVE_RAIL = "#397C98"
PORTRAIT_INK = "#1E3348"
NEUTRAL = "#C0C9D7"

FILM_SUBTITLE = "Trait scales and the Big Five"
FILM_TITLE = "Personality on a Scale"
QUESTION = "Which trait would help?"
QUIZ_LABELS = ("Introvert", "Extravert")
RAIL_CENTER = np.array([-2.7, -0.1, 0])
ART_CENTER = np.array([2.56, -0.2, 0])
ART_FOCUS = RIGHT * 0.64
ROW_Y = (1.58, 0.59, -0.40, -1.39, -2.38)
TRAITS = ("Openness", "Conscientiousness", "Sociability", "Agreeableness", "Neuroticism")
PROFILE_POSITIONS = (0.51, 0.67, 0.46, 0.57, 0.41)


def board():
    """The same working surface under all of the lesson diagrams."""
    surface = RoundedRectangle(width=13.05, height=6.98, corner_radius=0.24,
                               stroke_color="#546378", stroke_width=3,
                               fill_color=BOARD, fill_opacity=1)
    pins = VGroup(*[Dot([x, y, 0], radius=0.055, color=GREY)
                    for x, y in ((-6.22, 3.18), (-6.22, -3.18), (6.22, -3.18))])
    return VGroup(surface, pins).set_z_index(-10)


def panel(width, height, fill=PAPER, edge=BLUE):
    return RoundedRectangle(width=width, height=height, corner_radius=0.17,
                            stroke_color=edge, stroke_width=2.2,
                            fill_color=fill, fill_opacity=1)


def portrait(index, diameter=1.34):
    disc = Circle(radius=0.67, fill_color=TEXT, fill_opacity=1,
                  stroke_color="#FFFFFF", stroke_width=2)
    head = Circle(radius=0.23, fill_color=GREY, fill_opacity=1,
                  stroke_width=0).shift(UP * 0.12)
    shoulders = RoundedRectangle(width=0.69, height=0.34, corner_radius=0.15,
                                 fill_color=PORTRAIT_INK, fill_opacity=1,
                                 stroke_width=0).shift(DOWN * 0.27)
    eyes = VGroup(*[Dot([x, 0.12, 0], radius=0.021, color=PORTRAIT_INK)
                    for x in (-0.079, 0.079)])
    if index == 0:
        hair = Arc(radius=0.228, start_angle=0.20, angle=2.55,
                  arc_center=UP * 0.145, color=PORTRAIT_INK, stroke_width=7)
    else:
        hair = VGroup(
            Ellipse(width=0.48, height=0.16, fill_color=PORTRAIT_INK, fill_opacity=1,
                    stroke_width=0).rotate(-0.17).shift(UP * 0.29),
            Dot([-0.23, 0.24, 0], radius=0.079, color=PORTRAIT_INK),
        )
    return VGroup(disc, shoulders, head, hair, eyes).scale(diameter / 1.34)


def quiz_clip(label, x, y=2.40):
    plate = boxed_label(label, color=NEUTRAL, size=31, min_size=28, pad=0.23,
                        fill_opacity=0.24).move_to([x, y, 0])
    handle = RoundedRectangle(width=0.54, height=0.21, corner_radius=0.08,
                              stroke_color=GREY, stroke_width=2.5)
    handle.next_to(plate, UP, buff=0.09)
    return VGroup(plate, handle)


def sketch(subject):
    """Small pictograms that also work when pinned into a trait row."""
    if subject == "Lunch":
        plate = Ellipse(width=2.5, height=1.1, stroke_color=AMBER, stroke_width=5)
        food = Arc(radius=0.42, start_angle=0, angle=PI, color=AMBER, stroke_width=6)
        chats = VGroup()
        for x, y in ((-0.62, 0.86), (0.62, 1.02)):
            bubble = panel(0.83, 0.44, fill=RAIL_FILL, edge=TEXT).move_to([x, y, 0])
            dots = VGroup(*[Dot([x + offset, y, 0], radius=0.04, color=TEXT)
                            for offset in (-0.18, 0, 0.18)])
            chats.add(VGroup(bubble, dots))
        return VGroup(plate, food, chats)
    if subject == "Study calendar":
        page = panel(2.20, 1.75, fill=RAIL_FILL, edge=AMBER)
        rule = Line([-1.08, 0.43, 0], [1.08, 0.43, 0], color=AMBER, stroke_width=3)
        rings = VGroup(*[Line([x, 0.76, 0], [x, 1.01, 0], color=TEXT, stroke_width=4)
                         for x in (-0.65, 0.65)])
        dates = VGroup(*[RoundedRectangle(width=0.40, height=0.29, corner_radius=0.05,
                                         stroke_width=0, fill_color=AMBER,
                                         fill_opacity=opacity).move_to([x, y, 0])
                         for y, row in ((0.09, (0.3, 0.9, 0.3)), (-0.42, (0.9, 0.3, 0.9)))
                         for x, opacity in zip((-0.61, 0, 0.61), row)])
        return VGroup(page, rule, rings, dates)
    if subject == "Quiet Sundays":
        book = VGroup(*[Polygon([0, -0.78, 0], [s * 1.16, -0.53, 0],
                                [s * 1.16, 0.73, 0], [0, 0.47, 0],
                                fill_color=RAIL_FILL, fill_opacity=1,
                                stroke_color=AMBER, stroke_width=4)
                        for s in (-1, 1)])
        lines = VGroup(*[Line([s * 0.21, y, 0], [s * 0.95, y + 0.16, 0],
                              stroke_color=TEXT, stroke_width=2.5)
                         for s in (-1, 1) for y in (-0.43, -0.10, 0.23)])
        return VGroup(book, lines)

    frame = panel(2.5, 1.77, fill=PORTRAIT_INK, edge=AMBER)
    sun = Circle(radius=0.23, stroke_width=0, fill_color=AMBER, fill_opacity=1).move_to([0.55, 0.32, 0])
    hills = Polygon([-1.0, -0.60, 0], [-0.53, 0.39, 0], [0.03, -0.43, 0],
                    [0.46, -0.13, 0], [1.0, -0.60, 0], stroke_width=0,
                    fill_color=GREEN, fill_opacity=1)
    return VGroup(frame, sun, hills)


def pinned_sketch(subject, center=(0, -0.65, 0)):
    sheet = panel(4.42, 4.13, edge="#788BA6")
    pin = Dot([0, 1.81, 0], radius=0.083, color=NEUTRAL)
    picture = sketch(subject).set_width(2.92).move_to([0, 0.22, 0])
    label = T(subject, 32).move_to([0, -1.41, 0])
    return VGroup(sheet, pin, picture, label).move_to(center)


def rail_strip(width, height):
    """A trait continuum with a single unbroken track through its centre."""
    body = panel(width, height, RAIL_FILL)
    if height > width:
        start, end = DOWN * (height / 2 - 0.21), UP * (height / 2 - 0.21)
    else:
        start, end = LEFT * (width / 2 - 0.20), RIGHT * (width / 2 - 0.20)
    track = Line(start, end, color=BLUE, stroke_width=4)
    caps = VGroup(Dot(start, radius=0.052, color=BLUE),
                  Dot(end, radius=0.052, color=BLUE))
    return VGroup(body, track, caps)


def vertical_rail(center=RAIL_CENTER):
    return rail_strip(1.50, 4.62).move_to(center)


def plot_paper():
    return panel(11.12, 5.05, fill=PAPER, edge="#637990").move_to([0, -0.14, 0])


def sociability_label(center=RAIL_CENTER):
    return T("Sociability", 34, BLUE, weight=BOLD).move_to(center + UP * 2.72)


def equal_scores(center):
    left = portrait(0, 0.65).move_to(center + LEFT * 0.36)
    right = portrait(1, 0.65).move_to(center + RIGHT * 0.36)
    return VGroup(left, right)


def prediction_world(answer_focus=False):
    center = RAIL_CENTER + DOWN * 0.31
    art = pinned_sketch("Unfamiliar art", ART_CENTER)
    if answer_focus:
        art.shift(ART_FOCUS)
        art[0].set_fill("#3D5674")
    return (vertical_rail(center), sociability_label(center), equal_scores(center),
            T("Imagine equal scores", 30).move_to([center[0], 2.95, 0]), art)


def predict_prompt():
    return question_card(QUESTION, y=2.68, size=40).shift(RIGHT * 3.12)


def survey_plot():
    """The lesson gives a 0–20 range and a central mode at 10, with no raw counts.

    Use (1/2 + 1/2)^20 as a symmetric, unimodal teaching model on that range.
    Interpolate its relative frequencies to draw the schematic envelope.
    """
    plot = Plot(box=(-5.05, 5.05, -1.79, 2.34), xr=(0, 20), yr=(0, 1.10),
                xticks=(0, 10, 20), color=BLUE, size=30)
    mass = np.array([comb(20, k) for k in range(21)]) / comb(20, 10)
    grid = np.arange(21)
    shape = plot.curve(lambda x: np.interp(x, grid, mass), color=BLUE, width=4)
    area = VMobject(stroke_width=0, fill_color=BLUE, fill_opacity=0.23)
    area.set_points_as_corners([plot.pt(0, 0), *shape.get_anchors(), plot.pt(20, 0),
                               plot.pt(0, 0)])
    divider = DashedLine(plot.pt(10, 1.10), plot.pt(10, 0),
                         color=NEUTRAL, stroke_width=4, dash_length=0.16)
    return plot, VGroup(area, shape), divider


def outline_label():
    return scope_tag("Schematic", size=28, color=NEUTRAL).shift(LEFT * 0.50 + UP * 0.10)


def axis_title():
    return T("Sociability", 34, BLUE, weight=BOLD).move_to([0, -3.02, 0])


def profile_strip(index, width=6.72):
    return rail_strip(width, 0.56).move_to([-2.04 + width / 2, ROW_Y[index], 0])


def trait_label(index, name):
    return T(name, 32, BLUE).move_to([-2.44, ROW_Y[index], 0], aligned_edge=RIGHT)


def profile_header():
    return T("Big Five", 42, weight=BOLD).move_to([0, 2.66, 0])


def row_icon(subject, index):
    return sketch(subject).set_height(0.57).move_to([5.30, ROW_Y[index], 0])


def profile_marker(index, position):
    strip = profile_strip(index)
    start = strip.get_left()[0] + 0.21
    finish = strip.get_right()[0] - 0.21
    return Dot([interpolate(start, finish, position), ROW_Y[index], 0],
               radius=0.135, color=TEXT, stroke_color=PORTRAIT_INK, stroke_width=2)


def profile_state(labels, with_calendar=False, with_markers=False):
    strips = VGroup(*(profile_strip(i) for i in range(5)))
    names = VGroup(*(trait_label(i, TRAITS[i] if i != 2 or not with_calendar else "Extraversion")
                     for i in labels))
    icons = VGroup(row_icon("Unfamiliar art", 0))
    if with_calendar:
        icons.add(row_icon("Study calendar", 1))
    markers = VGroup()
    if with_markers:
        markers.add(*(profile_marker(i, value) for i, value in enumerate(PROFILE_POSITIONS)))
        markers[0].move_to(profile_marker(0, 0.83))
        markers[3].move_to(profile_marker(3, 0.23))
    return VGroup(profile_header(), strips, names, icons, markers)


def folded_profile():
    """Five traces folded into one piece of paper for the sources scene."""
    cover = panel(3.02, 4.48, fill=RAIL_FILL)
    crease = Line([0.94, -2.02, 0], [0.94, 2.02, 0], color=BLUE, stroke_width=2)
    bars = VGroup(*[Line([-0.98, y, 0], [0.60, y, 0], color=BLUE, stroke_width=5)
                    for y in (-1.26, -0.63, 0, 0.63, 1.26)])
    marker = Dot([-0.22, 0.0, 0], radius=0.14, color=TEXT)
    return VGroup(cover, crease, bars, marker)


def study_title(text):
    return T(text, 34, color=TEXT, weight=BOLD).move_to([0, 2.03, 0])


def survey_sheet():
    sheet = panel(8.95, 5.57, fill=PAPER, edge="#96AAC3").move_to([0, -0.12, 0])
    pin = Dot([0, 2.42, 0], radius=0.071, color=NEUTRAL)
    return VGroup(sheet, pin)


def rating_rows(left=-3.16, right=3.16, start_y=1.12, gap=0.72):
    rows = VGroup()
    for i in range(5):
        y = start_y - i * gap
        rows.add(panel(right - left, 0.42, fill=RAIL_FILL).move_to([(right + left) / 2, y, 0]))
    return rows


def survey_stack():
    """An illustrative fan. Its sheet count carries no study data."""
    sheets = VGroup()
    for x, y, angle in ((-0.84, -0.10, 0.092), (0.89, -0.12, -0.10)):
        sheet = panel(9.02, 5.47, fill="#243B52", edge="#7892AC").move_to([x, y, 0])
        sheet.rotate(angle)
        sheets.add(sheet)
    return sheets.set_z_index(-1)


def culture_columns():
    """Match five rating patterns by colour across the illustrative cultures."""
    columns = VGroup()
    for x, name in ((-2.68, "Culture A"), (0, "Culture B"), (2.68, "Less distinct")):
        heading = T(name, 28).move_to([x, 1.30, 0])
        rows = rating_rows(x - 1.08, x + 1.08, start_y=0.63)
        for row, color in zip(rows, (BLUE, PURPLE, AMBER, GREEN, RED)):
            row.set_fill(color, opacity=0.42).set_stroke(color)
        columns.add(VGroup(heading, rows))
    return columns


def culture_result():
    columns = culture_columns()
    for column in columns[:2]:
        column[1].set_fill(opacity=0.72)
    for row, dx, dy in zip(columns[2][1], (0.29, -0.25, 0.17, -0.29, 0.07),
                           (-0.10, 0.12, -0.16, 0.13, -0.03)):
        row.stretch(0.78, 0).shift([dx, dy, 0])
        row.set_fill(opacity=0.30).set_stroke(opacity=0.68)
    return columns


def translated_header():
    return VGroup(study_title("Translated survey"),
                  T("Tsimane forager-farmers", 32).move_to([0, 1.46, 0]))


def translated_rows():
    rows = rating_rows(-2.85, 2.85, start_y=0.64, gap=0.59)
    for bar, x, y, w in zip(rows, (-0.65, 0.57, -0.24, 0.60, -0.55),
                           (0.18, 0.18, 0.02, -0.18, -0.03), (0.89, 0.84, 1, 0.82, 0.86)):
        bar.stretch(w, 0).shift([x, y, 0])
        bar.set_fill(opacity=0.62)
    return rows


def return_rail():
    track = vertical_rail(ORIGIN)
    name = T("Sociability", 28, BLUE).move_to([0, 2.68, 0])
    people = VGroup(portrait(0, 0.86).move_to([0, -0.62, 0]),
                    portrait(1, 0.86).move_to([0, 0.62, 0]))
    return track, name, people


class S00Hook(SpokenScene):
    def construct(self):
        clips = VGroup(quiz_clip(QUIZ_LABELS[0], -2.07), quiz_clip(QUIZ_LABELS[1], 2.07))
        friends = VGroup(portrait(0, 2.32).move_to([-2.07, 0.58, 0]),
                         portrait(1, 2.32).move_to([2.07, 0.58, 0]))
        puzzle = T("?", 104, AMBER, weight=BOLD).move_to([0, -0.15, 0])
        self.add(board(), clips, friends, puzzle)
        self.at("opposite personality labels")
        self.play(clips[0].animate.shift(LEFT * 2.02), clips[1].animate.shift(RIGHT * 2.02),
                  friends[0].animate.shift(LEFT * 2.02 + DOWN * 0.67),
                  friends[1].animate.shift(RIGHT * 2.02 + DOWN * 0.67), run_time=1.14)
        lunch = pinned_sketch("Lunch")
        self.at("both laugh", lead=0.76)
        self.play(FadeOut(puzzle), run_time=0.23)
        self.play(FadeIn(lunch, shift=DOWN * 0.18), run_time=0.50)
        calendar = pinned_sketch("Study calendar")
        self.at("keep study", lead=0.39)
        self.play(FadeOut(VGroup(lunch[2], lunch[3]), shift=UP * 0.12), run_time=0.21)
        self.play(FadeIn(VGroup(calendar[2], calendar[3]), shift=UP * 0.24), run_time=0.35)
        sunday = pinned_sketch("Quiet Sundays")
        self.at("enjoy quiet Sundays", lead=0.47)
        self.play(FadeOut(VGroup(calendar[2], calendar[3]), shift=UP * 0.12), run_time=0.22)
        self.play(FadeIn(VGroup(sunday[2], sunday[3]), shift=UP * 0.24), run_time=0.41)
        self.at("yet their quiz")
        self.play(FadeOut(VGroup(lunch[0], lunch[1], sunday[2], sunday[3]),
                          shift=DOWN * 0.45), run_time=0.72)
        self.at("an introvert")
        self.play(clips[0].animate.shift(DOWN * 0.32), run_time=0.65)
        self.at("the other an")
        self.play(clips[1].animate.shift(DOWN * 0.32), run_time=0.65)
        self.at("look at what")
        self.play(friends[0].animate.shift(RIGHT * 0.74), friends[1].animate.shift(LEFT * 0.74),
                  run_time=1.12)
        self.finish()


class S01Title(TitleCard):
    TITLE = FILM_TITLE
    LESSON = FILM_SUBTITLE

    def construct(self):
        clips = VGroup(quiz_clip(QUIZ_LABELS[0], -4.09, 2.08),
                        quiz_clip(QUIZ_LABELS[1], 4.09, 2.08))
        edge = panel(0.36, 0.18, fill=RAIL_FILL).move_to([0, -0.20, 0])
        title = fit_text(self.TITLE, max_w=11.4, size=58, font=TITLE_FONT).move_to([0, 0.75, 0])
        lesson = T(self.LESSON, 29, NEUTRAL).move_to([0, -1.52, 0])
        self.add(board(), clips)
        self.play(FadeIn(title, shift=UP * 0.10), FadeIn(lesson), run_time=0.44)
        self.play(Rotate(clips[0], 0.15), Rotate(clips[1], -0.15),
                  GrowFromCenter(edge), run_time=0.63)
        self.finish()


class S02TraitScale(SpokenScene):
    def construct(self):
        track = vertical_rail()
        edge = panel(0.36, 0.18, fill=RAIL_FILL).move_to([0, -0.20, 0])
        clips = VGroup(quiz_clip(QUIZ_LABELS[0], -4.09, 2.08).rotate(0.15),
                       quiz_clip(QUIZ_LABELS[1], 4.09, 2.08).rotate(-0.15))
        friends = VGroup(portrait(0, 1.12).move_to([-3.90, -0.09, 0]),
                         portrait(1, 1.12).move_to([3.35, -0.09, 0]))
        self.add(board(), edge, clips, friends)
        self.at("personality is your")
        self.play(FadeOut(clips), edge.animate.move_to(RAIL_CENTER), run_time=0.95)
        self.at("lasting pattern")
        self.play(ReplacementTransform(edge, track), run_time=2.44)
        self.at("a trait is")
        self.play(friends[0].animate.move_to(RAIL_CENTER + UP * 0.88),
                  friends[1].animate.move_to(RAIL_CENTER + DOWN * 0.63), run_time=1.30)
        self.at("stays fairly steady")
        trait = T("Trait", 34, BLUE).move_to([2.48, 0.63, 0])
        self.play(FadeIn(trait), run_time=0.55)
        self.at("sociability is")
        self.play(FadeIn(sociability_label()), run_time=0.72)
        self.at("seek company")
        self.play(FadeOut(trait), run_time=0.53)
        marker = Circle(radius=0.27, color=BLUE, stroke_width=3, fill_color=TEXT,
                        fill_opacity=0.85).move_to(RAIL_CENTER + DOWN * 1.56)
        self.at("a continuous scale")
        self.play(FadeOut(friends), GrowFromCenter(marker), run_time=0.58)
        less = T("Less sociable", 32).next_to(track, RIGHT, buff=0.49).set_y(-1.77)
        more = T("More sociable", 32).next_to(track, RIGHT, buff=0.49).set_y(1.68)
        self.at("shows degrees", lead=0.04)
        self.play(marker.animate.move_to(RAIL_CENTER + DOWN * 0.44),
                  track[0].animate.set_fill(ACTIVE_RAIL), rate_func=linear, run_time=1.17)
        self.at("less sociable")
        self.play(marker.animate.move_to(RAIL_CENTER + UP * 0.52), FadeIn(less), run_time=0.90)
        self.at("more sociable")
        self.play(marker.animate.move_to(RAIL_CENTER + UP * 1.58), FadeIn(more),
                  track[0].animate.set_fill(RAIL_FILL), run_time=0.96)
        self.finish()


class S03Cutoff(SpokenScene):
    def construct(self):
        track = vertical_rail()
        name = sociability_label()
        plot, mound, divider = survey_plot()
        schematic = outline_label()
        self.add(board(), track, name)
        self.at("made up survey", lead=0.38)
        paper = plot_paper()
        self.play(FadeOut(name), Rotate(track, PI / 2), run_time=0.72)
        self.play(ReplacementTransform(track, paper), run_time=1.14)
        self.play(Create(plot.axes[0]), run_time=0.64)
        self.at("from 0")
        self.play(Create(plot.ticks[0]), FadeIn(plot.tick_labels[0]), run_time=0.44)
        self.at("to 20")
        self.play(Create(plot.ticks[2]), FadeIn(plot.tick_labels[2]), run_time=0.57)
        self.at("most gather", lead=0.42)
        self.play(Create(mound[1]), FadeIn(mound[0], lag_ratio=0.05), run_time=0.98)
        self.at("near 10")
        self.play(Create(plot.ticks[1]), FadeIn(plot.tick_labels[1]), FadeIn(schematic),
                  run_time=0.66)
        clips = VGroup(quiz_clip(QUIZ_LABELS[0], -2.96, 1.20),
                        quiz_clip(QUIZ_LABELS[1], 2.96, 1.20))
        self.at("a quiz can")
        self.play(FadeIn(clips, shift=DOWN * 0.17), run_time=0.62)
        self.at("dividing line")
        self.play(Create(divider), run_time=1.51)
        self.at("sorts scores")
        self.play(clips[0].animate.shift(LEFT * 0.35 + DOWN * 0.47),
                  clips[1].animate.shift(RIGHT * 0.35 + DOWN * 0.47), run_time=1.22)
        self.at("leaving their places")
        self.play(FadeOut(clips, shift=UP * 0.35), FadeIn(axis_title()), run_time=1.25)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        plot, mound, divider = survey_plot()
        track, name, people, note, art = prediction_world()
        labels = VGroup(plot.tick_labels, axis_title(), outline_label())
        paper = plot_paper()
        self.add(board(), paper, plot.axes[0], plot.ticks, labels, mound, divider)
        self.at("now suppose")
        self.play(FadeOut(labels), FadeOut(divider), run_time=0.40)
        self.play(ReplacementTransform(VGroup(paper, plot.axes[0], plot.ticks, mound), track),
                  run_time=1.10)
        self.at("same sociability")
        self.play(FadeIn(name),
                  FadeIn(people[0], shift=RIGHT * 0.89), FadeIn(people[1], shift=LEFT * 0.89),
                  run_time=0.87)
        self.play(FadeIn(note), run_time=0.61)
        self.at("more curious", lead=0.55)
        self.play(FadeIn(art, shift=UP * 0.29), run_time=1.22)
        self.at("would you use", lead=0.26)
        self.play(FadeIn(predict_prompt(), shift=UP * 0.15), run_time=0.72)
        self.at("that same score")
        self.play(track[0].animate.set_fill(ACTIVE_RAIL), rate_func=linear, run_time=0.94)
        self.at("measure something else", lead=0.53)
        focused_art = art.copy().shift(ART_FOCUS)
        focused_art[0].set_fill("#3D5674")
        self.play(track[0].animate.set_fill(RAIL_FILL), Transform(art, focused_art),
                  rate_func=linear, run_time=2.43)
        self.finish()


class S05Think(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(board(), *prediction_world(answer_focus=True), predict_prompt())
        self.wait(float(os.environ["KX_DURATION"]))


class S06Profile(SpokenScene):
    def construct(self):
        track, name, people, note, art = prediction_world(answer_focus=True)
        question = predict_prompt()
        self.add(board(), track, name, people, note, art, question)
        openness = profile_strip(0).stretch(0.77, 0).shift(RIGHT * 0.51)
        sociability = profile_strip(2)
        painting = row_icon("Unfamiliar art", 0)
        openness_name = T("Openness", 32, BLUE).move_to([1.32, 2.55, 0])
        sociability_name = trait_label(2, "Sociability")
        self.at("you need a separate")
        self.play(FadeOut(question), FadeOut(note), FadeOut(people), run_time=0.75)
        self.at("scale for curiosity")
        self.play(FadeOut(VGroup(art[0], art[1], art[3])), run_time=0.46)
        self.play(GrowFromCenter(openness), ReplacementTransform(art[2], painting), run_time=1.67)
        self.at("that's openness")
        self.play(FadeIn(openness_name), run_time=0.64)
        self.at("a personality profile")
        self.play(ReplacementTransform(track, sociability), FadeOut(name),
                  FadeOut(openness_name), run_time=2.22)
        self.at("several trait scales")
        self.play(FadeIn(trait_label(0, "Openness")), FadeIn(sociability_name),
                  Transform(openness, profile_strip(0)), run_time=1.53)
        conscientiousness = profile_strip(1, width=2.24)
        first = VGroup(boxed_label("Curious", size=28, color=TEXT),
                       boxed_label("Open to ideas", size=28, color=TEXT))
        second = VGroup(boxed_label("Organized", size=28, color=TEXT),
                        boxed_label("Follows through", size=28, color=TEXT))
        first.arrange(RIGHT, buff=0.28).move_to([0.55, ROW_Y[0], 0], aligned_edge=LEFT)
        second.arrange(RIGHT, buff=0.28).move_to([0.55, ROW_Y[1], 0], aligned_edge=LEFT)
        self.at("grouped descriptions")
        self.play(Transform(openness, profile_strip(0, width=2.24)), FadeOut(painting),
                  run_time=0.45)
        self.play(FadeIn(first, shift=RIGHT * 0.20), GrowFromCenter(conscientiousness),
                  run_time=0.46)
        self.at("whose ratings")
        self.play(FadeIn(second, shift=RIGHT * 0.20), run_time=0.46)
        self.at("move together")
        self.play(FadeOut(first, shift=LEFT * 0.18), FadeOut(second, shift=LEFT * 0.18),
                  run_time=0.41)
        self.play(Transform(openness, profile_strip(0)), FadeIn(painting),
                  Transform(conscientiousness, profile_strip(1)), run_time=0.89)
        self.at("5 broad scales")
        self.play(GrowFromCenter(profile_strip(3)), GrowFromCenter(profile_strip(4)), run_time=1.26)
        self.at("the big 5")
        self.play(FadeIn(profile_header()), run_time=0.72)
        self.finish()


class S07FiveScales(SpokenScene):
    def construct(self):
        profile = profile_state((0, 2))
        _, strips, names, _, _ = profile
        self.add(board(), profile, outline_label())
        self.at("conscientiousness tracks")
        self.play(FadeIn(trait_label(1, "Conscientiousness")),
                  strips[1][0].animate.set_fill(ACTIVE_RAIL), run_time=0.95)
        calendar = sketch("Study calendar").set_height(1.63).move_to([-4.47, -1.66, 0])
        self.at("like keeping", lead=0.43)
        self.play(FadeIn(calendar, shift=UP * 0.55), run_time=0.74)
        self.at("study calendar")
        calendar_icon = row_icon("Study calendar", 1)
        self.play(FadeOut(calendar, shift=DOWN * 0.19),
                  FadeIn(calendar_icon, shift=LEFT * 0.68),
                  strips[1][0].animate.set_fill(RAIL_FILL), run_time=1.34)
        self.at("extroversion tracks")
        self.play(swap(names[1], trait_label(2, "Extraversion"), run_time=1.08),
                  strips[2][0].animate.set_fill(ACTIVE_RAIL), run_time=1.08)
        self.at("and energy")
        self.play(strips[2][0].animate.set_fill(RAIL_FILL), run_time=0.69)
        self.at("agreeableness tracks")
        self.play(FadeIn(trait_label(3, "Agreeableness")),
                  strips[3][0].animate.set_fill(ACTIVE_RAIL), run_time=1.06)
        self.at("and cooperation")
        self.play(strips[3][0].animate.set_fill(RAIL_FILL), run_time=1.02)
        self.at("neuroticism tracks")
        self.play(FadeIn(trait_label(4, "Neuroticism")),
                  strips[4][0].animate.set_fill(ACTIVE_RAIL), run_time=1.16)
        self.at("worry or frustration")
        self.play(strips[4][0].animate.set_fill(RAIL_FILL), run_time=1.15)
        source = portrait(0, 0.76).move_to([5.39, 2.53, 0])
        markers = VGroup(*(profile_marker(i, value) for i, value in enumerate(PROFILE_POSITIONS)))
        self.at("everyone has a place")
        self.play(GrowFromCenter(source), run_time=0.51)
        self.play(LaggedStart(*(TransformFromCopy(source, marker, path_arc=-0.13)
                                for marker in markers), lag_ratio=0.16), run_time=1.69)
        self.at("a high score on one")
        self.play(FadeOut(source), markers[0].animate.move_to(profile_marker(0, 0.83)),
                  run_time=1.08)
        self.at("a low score on another")
        self.play(markers[3].animate.move_to(profile_marker(3, 0.23)), run_time=0.95)
        self.finish()


class S08Sources(SpokenScene):
    def construct(self):
        profile = profile_state(range(5), with_calendar=True, with_markers=True)
        schematic = outline_label()
        packet = folded_profile()
        self.add(board(), profile, schematic)
        self.at("traits reflect")
        self.play(FadeOut(VGroup(profile[0], profile[2], profile[3], schematic)), run_time=0.34)
        self.play(ReplacementTransform(VGroup(profile[1], profile[4]), packet), run_time=0.66)
        genes, surroundings, error = (
            boxed_label(label, color=color, size=32, box=(4.25, 1.12),
                        pad=0.20, min_size=28, fill_opacity=0.34).move_to([x, y, 0])
            for label, color, x, y in (
                ("Genetic differences", NEUTRAL, -3.96, 0.91),
                ("Environment", GREEN, 3.96, 0.91),
                ("Measurement error", NEUTRAL, -3.96, -0.58))
        )
        self.at("genetic differences", lead=0.02)
        self.play(FadeIn(genes, shift=RIGHT * 0.28), run_time=0.94)
        self.at("experiences in different")
        self.play(FadeIn(surroundings, shift=UP * 0.97), run_time=1.86)
        self.at("scores can also vary")
        self.play(packet[-1].animate.shift(RIGHT * 0.075), run_time=0.44)
        self.at("measurement is imperfect")
        self.play(FadeIn(error, shift=RIGHT * 0.28), packet[-1].animate.shift(LEFT * 0.075),
                  run_time=1.43)
        sheet = survey_sheet()
        self.at("do the 5 scales")
        self.play(FadeOut(genes, shift=LEFT * 0.26), FadeOut(error, shift=LEFT * 0.26),
                  FadeOut(surroundings, shift=RIGHT * 0.26), run_time=0.76)
        self.play(ReplacementTransform(packet, sheet), run_time=2.01)
        self.at("researchers check whether")
        self.play(LaggedStart(*(GrowFromCenter(row) for row in rating_rows()), lag_ratio=0.18),
                  run_time=2.59)
        self.finish()


class S09AcrossCultures(SpokenScene):
    def construct(self):
        sheet = survey_sheet()
        lines = rating_rows()
        stack = survey_stack()
        self.add(board(), sheet, lines)
        self.at("across many cultures")
        self.play(FadeIn(stack[0], shift=LEFT * 0.64), run_time=1.32)
        self.at("college students rated")
        title = study_title("College students’ ratings")
        self.play(FadeIn(title, shift=DOWN * 0.12), run_time=0.84)
        self.at("people they knew")
        self.play(FadeIn(stack[1], shift=RIGHT * 0.60), run_time=1.70)
        culture_a, culture_b, _ = culture_columns()
        result = culture_result()
        self.at("five broad patterns")
        self.play(ReplacementTransform(lines, culture_b[1]), run_time=0.94)
        self.at("showed up across")
        self.play(FadeIn(culture_a), FadeIn(culture_b[0]), FadeIn(result[2]),
                  FadeIn(outline_label().set_x(0)), run_time=1.16)
        self.at("in most of those cultures")
        self.play(Transform(culture_a[1], result[0][1]),
                  Transform(culture_b[1], result[1][1]), run_time=1.56)
        self.finish()


class S10TranslatedSurvey(SpokenScene):
    def construct(self):
        sheet = survey_sheet()
        stack = survey_stack()
        old = study_title("College students’ ratings")
        prior = culture_result()
        prior_tag = outline_label().set_x(0)
        tag = outline_label()
        header = translated_header()
        self.add(board(), stack, sheet, old, prior, prior_tag)
        self.at("a translated survey")
        self.play(FadeOut(VGroup(old, prior, prior_tag)), run_time=0.48)
        self.play(sheet[0].animate.stretch(0.07, 0),
                  FadeOut(stack, shift=RIGHT * 0.27), run_time=0.53)
        self.play(sheet[0].animate.stretch(1 / 0.07, 0), run_time=0.58)
        self.play(FadeIn(header[0]), run_time=0.55)
        self.at("forager farmers", lead=0.38)
        self.play(FadeIn(header[1], shift=LEFT * 0.34), run_time=1.14)
        rows = rating_rows(-2.85, 2.85, start_y=0.65, gap=0.59)
        self.at("in bolivia")
        self.play(LaggedStart(*(GrowFromCenter(r) for r in rows), lag_ratio=0.19), run_time=2.08)
        self.at("did not separate")
        self.play(Transform(rows, translated_rows()), FadeIn(tag), run_time=1.57)
        outlines = VGroup(*[DashedVMobject(
            Ellipse(width=6.62, height=1.08, color=BLUE, stroke_width=3.0).move_to([0, y, 0]),
            num_dashes=27, dashed_ratio=0.58) for y in (0.51, -1.14)])
        tentative = T("Tentative grouping", 30, BLUE).move_to([0, -2.36, 0])
        self.at("suggested 2")
        self.play(Create(outlines[0]), run_time=0.85)
        self.play(Create(outlines[1]), run_time=0.87)
        self.at("a possibility researchers")
        self.play(FadeIn(tentative), run_time=0.73)
        self.at("need to confirm")
        self.play(rows.animate.set_opacity(0.52), run_time=0.73)
        self.at("translation", lead=0.72)
        self.play(FadeOut(VGroup(rows, outlines, tentative, tag)), run_time=0.53)
        tabs = factor_tabs()
        self.play(FadeIn(tabs[0], shift=UP * 0.53), run_time=0.63)
        self.at("the interviews")
        self.play(FadeIn(tabs[1], shift=UP * 0.53), run_time=0.66)
        self.at("and local ways")
        self.play(FadeIn(tabs[2], shift=UP * 0.53), run_time=0.82)
        self.finish()


def factor_tabs():
    tabs = VGroup()
    for name, y in (("Translation", 0.29), ("Interviews", -0.65), ("Local life", -1.59)):
        tab = boxed_label(name, color=GREEN, size=31,
                          box=(5.33, 0.73), min_size=28, pad=0.17).move_to([0, y, 0])
        tabs.add(tab)
    return tabs


class S11Return(SpokenScene):
    def construct(self):
        sheet, header, tabs = survey_sheet(), translated_header(), factor_tabs()
        self.add(board(), sheet, header, tabs)
        track, title, friends = return_rail()
        divider = DashedLine([-1.19, 0, 0], [1.19, 0, 0], stroke_color=NEUTRAL,
                             stroke_width=4, dash_length=0.14)
        self.at("the friends landed")
        self.play(FadeOut(VGroup(header, tabs)), run_time=0.42)
        self.play(ReplacementTransform(sheet, track), run_time=0.61)
        self.play(FadeIn(title), FadeIn(friends[0], shift=RIGHT * 1.02),
                  FadeIn(friends[1], shift=LEFT * 1.02), run_time=1.20)
        self.at("the dividing line", lead=0.32)
        self.play(Create(divider), run_time=0.88)
        clips = VGroup(quiz_clip(QUIZ_LABELS[0], -3.00, -0.64),
                        quiz_clip(QUIZ_LABELS[1], 3.00, 0.64))
        self.at("explains the opposite")
        self.play(FadeIn(clips[0], shift=RIGHT * 0.82),
                  FadeIn(clips[1], shift=LEFT * 0.82), run_time=1.31)
        self.at("keep their scores visible")
        self.play(FadeOut(clips, shift=UP * 0.58), Uncreate(divider), run_time=1.36)
        self.at("how close they are")
        self.play(track[0].animate.set_fill(ACTIVE_RAIL), run_time=1.19)
        rails, labels, markers = VGroup(), VGroup(), VGroup()
        # Friend 0 reprises the positions shown in the earlier schematic profile.
        for name, x, positions in (
            ("Openness", -5.42, (0.83, 0.32)),
            ("Conscientiousness", -2.70, (PROFILE_POSITIONS[1], 0.87)),
            ("Agreeableness", 2.43, (0.23, 0.71)),
            ("Neuroticism", 5.07, (PROFILE_POSITIONS[4], 0.66)),
        ):
            rail = rail_strip(1.05, track.height).move_to([x, 0, 0])
            rails.add(rail)
            labels.add(T(name, 28, BLUE).move_to([x, title.get_y(), 0]))
            for index, position in enumerate(positions):
                markers.add(portrait(index, 0.70).move_to(rail[1].point_from_proportion(position)))
        self.at("the other scales", lead=0.35)
        self.play(LaggedStart(
            AnimationGroup(*(GrowFromEdge(rail, DOWN) for rail in rails), FadeIn(labels)),
            FadeIn(markers), lag_ratio=0.62,
        ), FadeIn(outline_label()), run_time=1.06)
        self.finish()


class S12End(EndCard):
    LINE = "Describe personality with a profile across trait scales."
