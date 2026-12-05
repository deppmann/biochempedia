"""Who Does Research Represent? A continuous board of schematic study settings."""

from bp_parts import *

# Colour map: amber (GOLD) marks the group under examination, teal marks people
# and their shares in the audit, violet marks settings, and white labels them.
VIOLET = "#A888E0"
SETTING_FILL = "#46345D"
ALT_FILL = "#53416B"
PAPER = "#263C51"
WELL = "#242033"

TITLE = "Who Does Research Represent?"
LESSON = "Culture, Diversity and Gender in Psychology"
QUESTION = "Same meaning for everyone?"
CAMPUS_X = 3.12
SITES = (-4.38, 0.0, 4.38)
TEMP_X = (-3.22, 3.22)
config.background_color = BG


def at_xy(x, y):
    return np.array([x, y, 0.0])


def plate(width, height, x=0, y=0, *, fill=SETTING_FILL, edge=VIOLET, stroke=2, radius=0.26):
    return RoundedRectangle(
        width=width, height=height, corner_radius=radius,
        stroke_color=edge, stroke_width=stroke, fill_color=fill,
        fill_opacity=1,
    ).move_to(at_xy(x, y))


def boundary(width, height, x=0, y=0):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.25,
        stroke_color=GOLD, stroke_width=4, fill_opacity=0,
    ).move_to(at_xy(x, y)).set_z_index(2)


def setting(x=0, y=0.12, width=9.2, height=5.2, *, alternate=False):
    return plate(width, height, x, y, fill=ALT_FILL if alternate else SETTING_FILL)


def words(text, x, y, size=36, *, color=WHITE, width=11.5):
    return fit_text(text, max_w=width, size=size, min_size=28,
                    color=color, weight=SEMIBOLD).move_to(at_xy(x, y)).set_z_index(5)


def tab(text, x, y, *, color=VIOLET, size=30):
    item = boxed_label(text, color=color, size=size, min_size=28, pad=0.23, stroke=2)
    item.box.set_fill(WELL, 1)
    item.label.set_color(WHITE)
    return item.move_to(at_xy(x, y)).set_z_index(5)


def silhouette(x, y, scale=1, facing=0, tint=TEAL):
    """A profile marker with a separate eye for the teacher-gaze example."""
    head = Circle(radius=0.29, stroke_width=0, color=tint, fill_opacity=1).move_to(UP * 0.53)
    torso = RoundedRectangle(
        width=0.97, height=0.91, corner_radius=0.34,
        stroke_width=0, color=tint, fill_opacity=1,
    ).move_to(DOWN * 0.22)
    eye = Dot(at_xy(facing * 0.12, 0.57), radius=0.047, color=BG)
    marker = VGroup(torso, head, eye).scale(scale).move_to(at_xy(x, y)).set_z_index(3)
    marker.eye = eye
    return marker


def crowd(x, y, scale=1):
    """A single group icon. Its parts are decorative silhouettes, never a head count."""
    return VGroup(
        silhouette(x - 0.71 * scale, y - 0.10 * scale, 0.74 * scale, tint="#32959D"),
        silhouette(x + 0.71 * scale, y - 0.10 * scale, 0.74 * scale, tint="#32959D"),
        silhouette(x, y + 0.12 * scale, scale),
    )


def dialogue(x=0, y=1.13):
    shape = plate(1.44, 0.45, x, y, fill=WELL, stroke=0, radius=0.16)
    tail = Polygon(at_xy(x - 0.34, y - 0.16), at_xy(x - 0.17, y - 0.16),
                   at_xy(x - 0.34, y - 0.35), stroke_width=0, fill_color=WELL, fill_opacity=1)
    dots = VGroup(*(Dot(at_xy(x + offset, y), radius=0.049, color=TEXT)
                    for offset in (-0.27, 0, 0.27)))
    return VGroup(tail, shape, dots).set_z_index(4)


def chat(x=0):
    left = silhouette(x - 1.10, -0.53, 1.65, facing=1)
    right = silhouette(x + 1.10, -0.53, 1.65, facing=-1)
    return left, right, dialogue(x)


def chat_frame(x=0):
    return boundary(5.27, 3.73, x, -0.32)


def generational_handoff():
    youth = silhouette(-3.0, -0.98, 0.94, facing=1)
    bubble = dialogue(-1.35, 1.19)
    return youth, bubble


def context_trim(x=0, classroom=False):
    """Two local backdrops for the same conversation."""
    if classroom:
        return plate(4.46, 3.7, x, -0.26, fill=WELL, edge=VIOLET, stroke=2, radius=0.16)
    return VGroup(
        plate(0.29, 2.45, x - 3.78, -0.01, fill=VIOLET, stroke=0, radius=0.13),
        plate(0.29, 2.45, x + 3.78, -0.01, fill=VIOLET, stroke=0, radius=0.13),
    ).set_opacity(0.43)


def context_change(scene, tile, trim, entering, run_time):
    """Change the setting behind fixed people via a one-way handoff."""
    trim_in = context_trim(classroom=entering)
    scene.play(
        Transform(tile, setting(alternate=entering).shift(RIGHT * 0.56), run_time=run_time * 0.55),
        FadeOut(trim, shift=LEFT * 0.35, run_time=run_time * 0.55),
    )
    scene.play(
        Transform(tile, setting(alternate=entering)),
        FadeIn(trim_in, shift=LEFT * 0.35),
        run_time=run_time * 0.45,
    )
    return trim_in


def learning_source(source):
    """One illustration per source of social learning."""
    x, y = -3.35, -0.40
    tile = plate(1.76, 1.67, x, y, fill=PAPER, edge=VIOLET, radius=0.19)
    if source == "Family":
        symbol = Polygon(at_xy(x - 0.63, y + 0.05), at_xy(x, y + 0.60),
                         at_xy(x + 0.63, y + 0.05), at_xy(x + 0.49, y + 0.05),
                         at_xy(x + 0.49, y - 0.52), at_xy(x - 0.49, y - 0.52),
                         at_xy(x - 0.49, y + 0.05), stroke_width=3, stroke_color=TEXT)
    elif source == "School":
        symbol = VGroup(
            RoundedRectangle(width=1.16, height=0.88, corner_radius=0.12,
                             color=TEXT, stroke_width=3).move_to(at_xy(x, y)),
            Line(at_xy(x, y - 0.42), at_xy(x, y + 0.42), color=TEXT, stroke_width=3),
        )
    elif source == "Friends":
        symbol = VGroup(dialogue(x - 0.24, y + 0.21), dialogue(x + 0.24, y - 0.22)).scale(0.66)
    else:
        symbol = Triangle(color=TEXT, stroke_width=0, fill_opacity=1).rotate(-PI / 2)
        symbol.scale_to_fit_height(0.76).move_to(at_xy(x, y))
    return VGroup(tile, symbol)



def post_shell(x, y=0.14, width=5.0, height=4.74):
    return plate(width, height, x, y, fill=PAPER, edge=GREY, stroke=2).set_z_index(1)


def post_marks(x, y):
    """The icon and muted strokes of the social post, grouped as one graphic."""
    return VGroup(
        Circle(radius=0.23, color=GREY, stroke_width=2).move_to(at_xy(x - 1.54, y + 1.42)),
        Line(at_xy(x - 1.13, y + 1.47), at_xy(x + 0.05, y + 1.47), color=GREY, stroke_width=3),
        Line(at_xy(x - 1.13, y + 1.29), at_xy(x - 0.57, y + 1.29), color=GREY, stroke_width=3),
        Line(at_xy(x - 1.74, y - 0.87), at_xy(x + 1.74, y - 0.87), color=GREY, stroke_width=2),
        Line(at_xy(x - 1.74, y - 1.18), at_xy(x + 1.02, y - 1.18), color=GREY, stroke_width=2),
    ).set_z_index(1)


def viral_post(x=-CAMPUS_X):
    return post_shell(x), post_marks(x, 0.14), words("All teens?", x, 0.20, 54, width=4.5)


def campus_tile(x=0):
    return setting(x, width=4.24, height=5.12)


def campus_frame(x=0):
    return boundary(3.65, 3.56, x, -0.30)


def study_face(x=0):
    return post_shell(x, y=-0.57, width=3.30, height=2.44)


def pressure_task_label(x=0):
    return words("Pressure task", x, 0.17, 35, width=2.95)


def study_crowd(x=0, scale=0.73):
    return crowd(x, -1.13, scale)


def campus_study(x, show_count=True):
    tile = campus_tile(x)
    frame = campus_frame(x)
    card = study_face(x)
    people = study_crowd(x)
    campus = words("U.S. campus", x, 1.98, 34, width=3.8)
    count = words("80 college students", x, 0.18, 30, width=3.08)
    return tile, frame, card, people, campus, count if show_count else VGroup()


def comparison_settings():
    """The familiar conversation, now viewed in the setting on the right."""
    return (setting(TEMP_X[0], y=-0.19, width=6.04, height=4.54),
            setting(TEMP_X[1], y=-0.19, width=6.04, height=4.54, alternate=True))


def result_page(x):
    """A blank space for a hypothetical site's finding."""
    return plate(2.74, 1.30, x, -1.29, fill=WELL, edge=VIOLET, stroke=2, radius=0.16)


def site_tile(x, *, alternate=False):
    return setting(x, width=3.65, height=5.12, alternate=alternate)


def sample_map():
    return site_tile(SITES[0]), campus_tile(), site_tile(SITES[2], alternate=True)


def audit_track(heading, y, fraction):
    width, height = 9.6, 0.72
    block = plate(11.02, 2.46, 0, y)
    well = Rectangle(width=width, height=height, stroke_width=0,
                     fill_color=WELL, fill_opacity=1).move_to(at_xy(0, y))
    fill = Rectangle(width=width * fraction, height=height, stroke_width=0,
                     fill_color=TEAL, fill_opacity=1).align_to(well, LEFT).set_y(y)
    return block, well, fill, words(heading, 0, y + 0.77, 36)


def audit_board():
    journals = audit_track("Journal samples", 1.34, 0.68)
    world = audit_track("World population", -1.33, 0.05)
    years = words("2003–2007", 0, 3.06, 32)
    sample_share = words("U.S. 68%", 0, 0.56, 31)
    population_share = words("U.S. about 5%", 0, -2.12, 31)
    return journals, world, years, sample_share, population_share


def grow_share(fill, seconds):
    """Grow just the right edge, with the same denominator width on either row."""
    left = fill.get_left()
    start = fill.copy().stretch_to_fit_width(0.001).move_to(left, LEFT)
    return ReplacementTransform(start, fill, run_time=seconds, rate_func=linear)


def journal_board():
    card = plate(10.44, 4.89, 0, 0.29, fill=SETTING_FILL)
    tabs = (
        tab("Languages spoken", -2.46, 0.22, size=34),
        tab("Study question", 2.46, 0.22, size=34),
    )
    frame = boundary(10.85, 5.28, 0, 0.29)
    title = words("Same six journals", 0, 1.98, 40)
    tray = plate(10.44, 0.82, 0, -3.02, stroke=0, radius=0.18)
    question = question_card(QUESTION, size=38, color=WHITE).move_to(tray).set_z_index(5)
    return card, frame, title, *tabs, VGroup(tray, question)


def journal_stack(x=0, y=-0.66):
    return VGroup(
        *(plate(3.00, 0.92, x + dx, y + dy, fill=PAPER, edge=GREY, radius=0.12)
          for dx, dy in ((-0.18, -0.18), (0, 0), (0.18, 0.18))),
    )


def replication_board():
    tiles = sample_map()
    blanks = result_page(SITES[0]), result_page(SITES[2])
    task = study_face(0)
    focus = campus_frame(0)
    task_label = pressure_task_label()
    return tiles, blanks, task, focus, task_label


def review_pair():
    return silhouette(-1.23, 0.97, 0.62, facing=1), silhouette(1.23, 0.97, 0.62, facing=-1)


class S00Hook(SpokenScene):
    def construct(self):
        shell, marks, headline = viral_post()
        tile, focus, card, people, campus_label, count = campus_study(CAMPUS_X)
        opening_crowd = crowd(CAMPUS_X, -0.35, 1.43)

        self.at("can one campus")
        self.add(shell, headline, tile, focus)
        self.play(FadeIn(opening_crowd, shift=UP * 0.38), run_time=1.15)
        self.at("a viral post")
        self.play(FadeIn(marks, shift=UP * 0.18), run_time=1.13)
        self.at("decide under pressure")
        self.play(marks.animate.set_stroke(TEXT, opacity=0.9), run_time=0.85)

        self.at("look inside the study")
        self.play(FadeOut(headline), FadeOut(marks), run_time=0.32)
        self.play(shell.animate.stretch_to_fit_width(0.08), run_time=0.48)
        shell.stretch_to_fit_width(card.width)
        self.play(Transform(shell, card), Transform(opening_crowd, people), run_time=1.7)
        self.remove(shell, opening_crowd)
        self.add(card, people)
        self.at("80 college students")
        self.play(FadeIn(count, shift=UP * 0.10), run_time=0.66)
        self.at("at one university")
        other = site_tile(-CAMPUS_X, alternate=True)
        self.play(FadeIn(other, shift=RIGHT * 1.14), run_time=1.35)
        self.at("united states")
        self.play(FadeIn(campus_label), run_time=0.55)
        self.finish()


class S01Title(TitleCard):
    TITLE = TITLE
    LESSON = LESSON

    def construct(self):
        left_tile = site_tile(-CAMPUS_X, alternate=True)
        right_tile = campus_tile(CAMPUS_X)
        focus = campus_frame(CAMPUS_X)
        self.add(left_tile, right_tile, focus)
        self.play(Transform(focus, boundary(11.15, 5.48, 0, 0.12)),
                  Transform(left_tile, setting(width=10.8)), FadeOut(right_tile), run_time=0.72)
        lesson = words(self.LESSON.upper(), 0, 0.63, 28, width=10.9)
        title = T(self.TITLE, size=52, font=TITLE_FONT).set_z_index(5)
        fit(title, max_w=10.75)
        title.move_to(at_xy(0, -0.25))
        self.play(FadeIn(lesson), Write(title), run_time=0.72)
        self.finish()


class S02Culture(SpokenScene):
    def construct(self):
        tile, trim = setting(width=10.8), context_trim()
        focus = boundary(11.15, 5.48, 0, 0.12)
        left, right, bubble = chat()
        warm, crowded = tab("Warm", 0, 2.02), tab("Crowded", 0, 2.02)

        self.at("why might the setting")
        self.add(tile, trim, focus)
        self.play(Transform(focus, chat_frame()), Transform(tile, setting()), run_time=1.05)
        self.play(FadeIn(left, shift=RIGHT * 0.54), FadeIn(right, shift=LEFT * 0.54), run_time=1.7)
        self.at("standing close")
        self.play(FadeIn(bubble, shift=UP * 0.13), run_time=0.75)
        self.at("feel warm")
        self.play(FadeIn(warm), run_time=0.48)
        self.at("crowded in another", lead=0.42)
        self.play(FadeOut(warm), run_time=0.23)
        trim = context_change(self, tile, trim, True, 0.74)
        self.play(FadeIn(crowded), run_time=0.35)

        self.at("culture is a group")
        self.play(FadeOut(crowded), run_time=0.17)
        wider = boundary(7.58, 3.90, 0, -0.29)
        culture = tab("Culture", 0, 2.10, color=GOLD)
        self.play(Transform(focus, wider), run_time=0.43)
        self.play(FadeIn(culture), run_time=0.25)
        self.at("values beliefs", lead=0.04)
        traits = ["Values", "Beliefs", "Language", "Rules", "Practices"]
        definition = VGroup(*(words(trait, 0, 0, 29) for trait in traits)).arrange(RIGHT, buff=0.36)
        definition.move_to(at_xy(0, -2.99))
        self.play(FadeIn(definition[0], shift=UP * 0.12), run_time=0.38)
        for cue, label in zip(("beliefs", "language", "rules and", "practices"), definition[1:]):
            self.at(cue)
            self.play(FadeIn(label, shift=UP * 0.12), run_time=0.36)

        self.at("people pass these on")
        self.play(FadeOut(VGroup(*definition)), FadeOut(culture), run_time=0.40)
        youth, handoff = generational_handoff()
        self.play(FadeIn(youth, shift=RIGHT * 0.23), run_time=0.83)
        self.at("one generation to the next")
        self.play(ReplacementTransform(bubble, handoff), run_time=1.15)
        self.finish()


class S03Learning(SpokenScene):
    def construct(self):
        tile, trim = setting(alternate=True), context_trim(classroom=True)
        focus = boundary(7.58, 3.90, 0, -0.29)
        left, right, bubble = chat()
        youth, handoff = generational_handoff()
        name = tab("Socialization", 0, 2.10, color=GOLD)
        self.add(tile, trim, focus, left, right, youth, handoff)
        self.at("socialization is how")
        self.play(FadeIn(name), run_time=0.6)
        self.at("our groups shared rules")
        self.play(FadeOut(youth, shift=LEFT * 0.35),
                  ReplacementTransform(handoff, bubble), run_time=1.19)
        self.at("throughout life")
        door = plate(5.61, 3.98, 0, -0.29, fill=WELL, edge=VIOLET, stroke=2, radius=0.15)
        self.play(Transform(trim, door), Transform(focus, chat_frame()), run_time=1.16)
        self.play(FadeOut(name), run_time=0.46)

        current = tab("Family", 0, 2.10)
        icon = learning_source("Family")
        self.at("families schools")
        self.play(FadeIn(current), FadeIn(icon, shift=UP * 0.23), run_time=0.28)
        for cue, label, seconds in (
            ("schools friends", "School", 0.42),
            ("friends and media", "Friends", 0.31),
            ("media all help", "Media", 0.50),
        ):
            self.at(cue, lead=0.05)
            next_tab = tab(label, 0, 2.10)
            next_icon = learning_source(label)
            self.play(swap(current, next_tab, run_time=seconds),
                      ReplacementTransform(icon, next_icon, run_time=seconds))
            current, icon = next_tab, next_icon
        self.at("teach us what feels")
        self.play(FadeOut(bubble), run_time=0.28)
        cue_from_source = dialogue(-2.92, 0.91)
        self.play(FadeIn(cue_from_source), run_time=0.25)
        self.play(Transform(cue_from_source, bubble), run_time=1.24)
        self.at("for instance")
        school = tab("School", 0, 2.10)
        school_icon = learning_source("School")
        self.play(swap(current, school, run_time=0.56),
                  ReplacementTransform(icon, school_icon, run_time=0.56))
        self.play(FadeOut(cue_from_source), FadeOut(school_icon), run_time=0.38)
        self.at("you learn when")
        self.play(left.animate.shift(LEFT * 0.42), run_time=0.72)
        self.at("make eye contact")
        self.play(left.animate.shift(RIGHT * 0.42), run_time=0.70)
        gaze = DashedLine(left.eye.get_center() + RIGHT * 0.13,
                          right.eye.get_center() + LEFT * 0.13,
                          dash_length=0.09, color=TEXT, stroke_width=2).set_z_index(4)
        self.at("with a teacher")
        self.play(Create(gaze), run_time=0.46)
        self.play(FadeOut(gaze), FadeIn(bubble), run_time=0.48)
        self.finish()


class S04Standards(SpokenScene):
    def construct(self):
        tile = setting(alternate=True)
        door = plate(5.61, 3.98, 0, -0.29, fill=WELL, edge=VIOLET, stroke=2, radius=0.15)
        left, right, bubble = chat()
        focus = chat_frame()
        school = tab("School", 0, 2.10)
        first, second = comparison_settings()
        first_focus = boundary(5.10, 3.51, TEMP_X[0], -0.41)
        second_focus = boundary(5.10, 3.51, TEMP_X[1], -0.41)
        warm = tab("Warm", TEMP_X[0], 2.53)
        crowded = tab("Crowded", TEMP_X[1], 2.53)
        self.add(tile, door, focus, left, right, bubble, school)

        self.at("what feels usual")
        self.play(FadeOut(school), FadeOut(door), run_time=0.30)
        self.play(Transform(tile, second), FadeIn(first), Transform(focus, first_focus),
                  VGroup(left, right, bubble).animate.shift(RIGHT * TEMP_X[1]), run_time=1.23)
        self.play(FadeIn(warm), FadeIn(crowded), run_time=0.45)

        self.at("the standard you judge")
        self.play(warm.animate.shift(RIGHT * 3.90), run_time=1.18)
        self.play(FadeOut(crowded), run_time=0.26)
        self.play(warm.animate.move_to(crowded), run_time=0.72)
        self.at("called ethnocentrism")
        term = tab("Ethnocentrism", 0, -3.28, color=GOLD, size=33)
        self.play(FadeIn(term), run_time=0.62)

        self.at("to understand another")
        self.play(FadeOut(term), run_time=0.32)
        self.play(warm.animate.shift(LEFT * 2.50), run_time=0.85)
        self.play(FadeOut(warm, shift=LEFT * 0.48), run_time=0.40)
        self.at("ask what they mean")
        self.play(Transform(focus, second_focus), run_time=1.40)
        self.play(FadeIn(crowded, shift=UP * 0.06), run_time=0.74)
        self.at("cultural relativism")
        relativism = tab("Cultural relativism", 0, -3.28, color=GOLD, size=33)
        self.play(FadeIn(relativism), run_time=0.75)
        self.finish()


class S05WhoIsCounted(SpokenScene):
    def construct(self):
        first, second = comparison_settings()
        left, right, bubble = chat(TEMP_X[1])
        focus = boundary(5.10, 3.51, TEMP_X[1], -0.41)
        crowded = tab("Crowded", TEMP_X[1], 2.53)
        relativism = tab("Cultural relativism", 0, -3.28, color=GOLD, size=33)
        spare_left, campus, spare_right = sample_map()
        card = study_face()
        people = crowd(0, -0.85, 0.96)
        self.add(first, second, left, right, bubble, focus, crowded, relativism)

        self.at("check whose behavior")
        self.play(FadeOut(crowded), FadeOut(relativism), FadeOut(bubble), run_time=0.48)
        self.play(Transform(first, spare_left), Transform(second, campus),
                  FadeOut(left, shift=LEFT * 0.54), FadeOut(right, shift=LEFT * 0.54),
                  FadeOut(focus), FadeIn(card), run_time=1.50)
        self.at("before you apply")
        frame = campus_frame()
        self.play(Create(frame), FadeIn(people), run_time=1.12)
        self.play(FadeIn(spare_right, shift=RIGHT * 0.82), run_time=1.21)
        self.at("a sample is")
        sample = tab("Sample", 0, 2.11, color=GOLD, size=32)
        self.play(FadeIn(sample), run_time=0.67)
        self.at("group of participants")
        self.play(people.animate.scale(1.16).move_to(at_xy(0, -0.49)), run_time=1.3)

        self.at("much published psychology")
        self.play(FadeOut(sample), run_time=0.46)
        row = VGroup(*(T(item, size=33, color=WHITE, weight=SEMIBOLD,
                          t2c={item[0]: GOLD}).set_z_index(5)
                       for item in ("Western", "Educated", "Industrialized", "Rich", "Democratic")))
        row.arrange(RIGHT, buff=0.33).move_to(at_xy(0, -3.03))
        for cue, label in zip(("from western", "educated", "industrialized", "rich", "democratic"), row):
            self.at(cue, lead=0.05)
            self.play(FadeIn(label, shift=UP * 0.17), run_time=0.65)

        self.at("those initials spell")
        full = words("WEIRD", 0, -3.03, 38, color=GOLD)
        initials = VGroup(*(T(letter, size=38, font=FONT, weight=SEMIBOLD,
                               color=GOLD).set_z_index(5).move_to(label[0])
                            for letter, label in zip("WEIRD", row)))
        self.play(FadeOut(VGroup(*row)), run_time=0.30)
        self.add(initials)
        self.play(*(letter.animate.move_to(target.get_center() * [1.19, 1, 1])
                    for letter, target in zip(initials, full)),
                  run_time=0.86)
        self.remove(initials)
        self.add(full)
        self.at("label for those samples", lead=-1.11)
        self.play(FadeOut(full), run_time=0.49)
        self.finish()


class S06Audit(SpokenScene):
    def construct(self):
        sites = sample_map()
        card, focus = study_face(), campus_frame()
        people = crowd(0, -0.85, 0.96).scale(1.16).move_to(at_xy(0, -0.49))
        journals, world, years, sample_share, pop_share = audit_board()
        journal_block, journal_well, journal_fill, journal_heading = journals
        world_block, world_well, world_fill, world_heading = world
        self.add(*sites, card, focus, people)

        self.at("researchers checked")
        self.play(FadeOut(sites[0]), FadeOut(sites[2]), FadeOut(people), run_time=0.66)
        journal_well.set_z_index(1)
        journal_fill.set_z_index(1)
        self.play(Transform(sites[1], journal_block), FadeOut(card),
                  Transform(focus, boundary(11.33, 2.71, 0, 1.34)),
                  FadeIn(journal_well, shift=UP * 0.26, rate_func=squish_rate_func(smooth, 0.62, 1)),
                  run_time=1.56)
        self.at("psychology journals")
        self.play(FadeIn(journal_heading), run_time=0.68)
        self.at("where samples were from")
        self.play(FadeOut(focus), FadeIn(world_block, shift=DOWN * 0.35), run_time=1.05)
        self.play(FadeIn(world_well), FadeIn(world_heading), run_time=0.70)

        self.at("from 2003")
        self.play(grow_share(journal_fill, 1.65), FadeIn(years, run_time=0.70))
        self.at("68 %")
        self.play(FadeIn(sample_share), run_time=0.43)
        self.at("during those years")
        denominator = boundary(11.38, 2.65, 0, -1.33)
        self.play(Create(denominator, run_time=1.28), FadeIn(pop_share, run_time=0.48))
        self.at("about 5 %")
        self.play(grow_share(world_fill, 0.74))
        self.at("the world's people")
        self.play(FadeOut(denominator), run_time=0.66)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        journals, world, years, sample_share, pop_share = audit_board()
        card, frame, title, languages, study_question, question = journal_board()
        self.add(*journals, *world, years, sample_share, pop_share)

        self.at("a later count")
        self.play(FadeOut(years), FadeOut(sample_share), FadeOut(pop_share),
                  FadeOut(journals[3]), FadeOut(world[3]), FadeOut(journals[2]),
                  FadeOut(world[2]), FadeOut(journals[1]), FadeOut(world[1]), run_time=0.37)
        stack = journal_stack(y=-1.10)
        self.play(Transform(journals[0], card), FadeOut(world[0]),
                  FadeIn(stack, shift=UP * 0.45), run_time=1.02)
        self.at("same six journals")
        self.play(Create(frame), FadeIn(title), run_time=0.72)

        self.at("both counts looked")
        self.play(Transform(stack, journal_stack()), run_time=0.91)
        self.at("at where people")
        self.play(Transform(stack, journal_stack(y=0.11)), run_time=1.0)
        self.at("imagine the journals")
        self.play(stack.animate.shift(DOWN * 1.20), run_time=1.0)
        self.at("listed the languages")
        self.play(FadeIn(languages, shift=RIGHT * 0.62), run_time=0.90)

        self.at("could that list")
        self.play(FadeOut(stack), run_time=0.62)
        self.at("a study question")
        self.play(FadeIn(study_question, shift=LEFT * 0.62), run_time=0.81)
        self.at("to everyone", lead=0.46)
        self.play(FadeIn(question), run_time=2.08, rate_func=linear)
        self.finish()


class S08PredictPause(Scene):
    def construct(self):
        self.add(*journal_board())
        self.wait(4.5)


class S09PredictAnswer(SpokenScene):
    def construct(self):
        card, frame, title, languages, study_question, question = journal_board()
        self.add(card, frame, title, languages, study_question, question)

        self.at("you'd know which")
        self.play(FadeOut(question), run_time=0.32)
        self.play(languages.animate.shift(UP * 0.82 + RIGHT * 0.47), run_time=1.35)
        self.at("you'd still need")
        self.play(study_question.animate.shift(DOWN * 0.47 + LEFT * 1.42), run_time=1.4)
        self.at("in each setting")
        self.play(study_question.animate.shift(DOWN * 0.58), run_time=0.83)

        self.at("think of that close", lead=0.39)
        self.play(FadeOut(title), FadeOut(languages), FadeOut(study_question), run_time=0.30)
        left, right, bubble = chat()
        trim = context_trim()
        self.play(Transform(card, setting()), Transform(frame, chat_frame()),
                  FadeIn(left), FadeIn(right), run_time=1.38)
        self.play(FadeIn(bubble), run_time=0.52)
        self.at("understand every word")
        warm = tab("Warm", 0, 2.02)
        self.play(FadeIn(warm), FadeIn(trim, shift=LEFT * 0.60), run_time=0.82)
        self.at("of a conversation")
        self.play(bubble.animate.shift(RIGHT * 0.60).scale(1.22), run_time=1.16)
        self.at("and interpret the distance")
        self.play(FadeOut(warm), run_time=0.32)
        trim = context_change(self, card, trim, True, 1.25)
        self.at("them differently")
        self.play(FadeIn(tab("Crowded", 0, 2.02)), run_time=0.55)
        self.finish()


class S10Replication(SpokenScene):
    def construct(self):
        tile = setting(alternate=True)
        trim = context_trim(classroom=True)
        left, right, bubble = chat()
        bubble.shift(RIGHT * 0.60).scale(1.22)
        frame = chat_frame()
        crowded = tab("Crowded", 0, 2.02)
        sites, blanks, task, _, task_label = replication_board()
        participants = study_crowd()
        self.add(tile, trim, frame, left, right, bubble, crowded)

        self.at("that difference matters")
        self.play(FadeOut(crowded), FadeOut(bubble), run_time=0.42)
        self.play(Transform(tile, sites[1]), Transform(frame, campus_frame()),
                  FadeOut(trim), FadeOut(left), FadeOut(right),
                  FadeIn(task), FadeIn(participants), run_time=1.48)
        self.at("take a study")
        self.play(FadeIn(sites[0], shift=RIGHT * 0.62), FadeIn(sites[2], shift=LEFT * 0.62),
                  run_time=1.56)
        self.at("test the pressure finding")
        self.play(FadeIn(task_label), run_time=0.48)
        self.at("in several countries")
        travel = VGroup(task, task_label, frame, participants)
        self.play(travel.animate.shift(LEFT * 4.38), run_time=0.89)
        self.play(travel.animate.shift(RIGHT * 8.76), run_time=1.02)
        self.at("varied participants")
        self.play(Transform(participants, study_crowd(SITES[2], scale=0.63)), run_time=0.76)

        self.at("local partners")
        self.play(travel.animate.shift(LEFT * 4.38), run_time=0.91)
        researcher, partner = review_pair()
        self.play(FadeOut(participants), FadeIn(researcher, shift=RIGHT * 0.40),
                  FadeIn(partner, shift=LEFT * 0.40),
                  run_time=1.01)
        self.at("feels realistic")
        self.play(researcher.eye.animate.shift(RIGHT * 0.05 + DOWN * 0.07),
                  partner.eye.animate.shift(LEFT * 0.05 + DOWN * 0.07), run_time=0.82)
        self.at("carries the same meaning")
        self.play(*(FadeIn(blank) for blank in blanks), run_time=0.77)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        sites, blanks, task, focus, task_label = replication_board()
        researcher, partner = review_pair()
        researcher.eye.shift(RIGHT * 0.05 + DOWN * 0.07)
        partner.eye.shift(LEFT * 0.05 + DOWN * 0.07)
        self.add(*sites, *blanks, task, focus, task_label, researcher, partner)
        shell, marks, headline = viral_post()
        campus, end_focus, study, people, campus_label, _ = campus_study(CAMPUS_X, show_count=False)
        returned_task_label = pressure_task_label(CAMPUS_X)

        self.at("go back to that")
        self.play(FadeOut(task_label), FadeOut(researcher), FadeOut(partner),
                  FadeOut(sites[0]), FadeOut(sites[2]), FadeOut(VGroup(*blanks)), run_time=0.50)
        self.play(Transform(sites[1], campus), Transform(focus, end_focus),
                  Transform(task, shell), run_time=1.06)
        self.play(FadeIn(marks), FadeIn(headline), run_time=0.55)

        self.at("the study can tell", lead=0.60)
        self.play(FadeIn(VGroup(study, returned_task_label)), run_time=0.45)
        self.at("its campus sample")
        sample = words("Campus sample", -CAMPUS_X, 0.20, 42, width=4.35)
        self.play(swap(headline, sample, run_time=0.80))
        self.at("decided under pressure")
        self.play(FadeIn(people, shift=UP * 0.30), FadeIn(campus_label), run_time=1.23)

        self.at("headline reaches beyond")
        self.play(FadeOut(marks), FadeOut(sample), FadeOut(task), run_time=0.37)
        left_site, right_site = site_tile(SITES[0]), site_tile(SITES[2], alternate=True)
        campus_study_group = VGroup(sites[1], focus, study, returned_task_label, people, campus_label)
        self.play(campus_study_group.animate.shift(LEFT * CAMPUS_X), run_time=0.98)
        self.at("the researchers tested")
        left_page, right_page = result_page(SITES[0]), result_page(SITES[2])
        self.play(FadeIn(VGroup(left_site, left_page), shift=RIGHT * 0.64),
                  FadeIn(VGroup(right_site, right_page), shift=LEFT * 0.64), run_time=1.22)

        self.at("a claim about teenagers")
        scope = caption("Evidence from more settings", size=34, color=WHITE, y=-3.03).shift(RIGHT * 0.9)
        self.play(FadeIn(scope), run_time=0.68)
        self.at("evidence from more settings")
        self.play(left_page.animate.set_stroke(VIOLET, width=4),
                  right_page.animate.set_stroke(VIOLET, width=4), run_time=1.22)
        self.at("using tasks people understand")
        comparable = caption("Tasks with comparable meaning", size=34, color=WHITE, y=-3.03).shift(RIGHT * 0.9)
        self.play(swap(scope, comparable, run_time=1.13))
        self.finish()


class S12End(EndCard):
    LINE = "Check who was studied before applying a finding to everyone."
