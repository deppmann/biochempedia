"""Personality Traits and Their Roots.

Color map: COBALT = actions and trait scores; AMBER = biology and inheritance;
VIOLET = beliefs and feelings; TEAL = settings, experience and feedback;
GREY = architecture and equipment; TEXT = labels.
"""

from bp_parts import *
from bp_style import EndCard

COBALT = "#709EFF"
AMBER = GOLD
VIOLET = "#A888E0"
STONE = "#414C5B"
WALL = "#29323F"
FLOOR = "#343F4E"
PAGE = "#263141"
PAGE_EDGE = "#667487"
SKIN = "#CFAC9C"
HAIR = "#2B2936"
QUESTION = "Same startle, different temperament?"
QUESTION_STYLE = dict(y=-2.27, size=41, color=TEXT)
LEFT_TWIN = (-0.84, -1.95)
RIGHT_TWIN = (0.83, -1.95)
DEBATE_STOP = (-3.10, -2.13)
QUIET_STOP = (3.00, -2.13)
DEBATE_SEAT = (-3.73, -2.13)
QUIET_SEAT = (3.79, -2.13)
SOCIABILITY_Y = 1.86
TWIN_SCORES = (-2.80, 3.06)

config.background_color = BG


def pt(x, y):
    return np.array([x, y, 0.0])


def block(w, h, x, y, fill, edge=None, radius=0):
    shape = RoundedRectangle(corner_radius=radius, width=w, height=h) if radius else Rectangle(width=w, height=h)
    shape.set_fill(fill, 1).set_stroke(edge or fill, 2 if edge else 0)
    return shape.move_to(pt(x, y))


def disc(x, y, radius, fill):
    return Dot(pt(x, y), radius=radius, color=fill, stroke_width=0)


def line(x0, y0, x1, y1, color, width=4):
    return Line(pt(x0, y0), pt(x1, y1), color=color, stroke_width=width)


def label(text, x, y, size=35, color=TEXT, weight=MEDIUM):
    return T(text, size, color, weight=weight).move_to(pt(x, y))


def left_label(text, x, y, size=35, color=TEXT):
    return label(text, 0, y, size, color).align_to(pt(x, y), LEFT)


def collar(kind, x, y, size=0.30, color=COBALT):
    if kind == "round":
        return disc(x, y, size / 2, color)
    return block(size * 0.88, size * 0.88, x, y, color, radius=0.035)


def student(x, y, kind=None, facing=1, scale=1, shirt=TEAL, seated=False):
    """A profile on the campus stage, located by the bottom of its shoes."""
    if kind:
        shirt = "#496DA6"
        if scale == 1:
            scale = 1.22
    head_y = 1.42 if seated else 1.80
    torso_y = head_y - 0.69
    leg = VGroup(
        line(-0.20, torso_y - 0.30, -0.26 + (0.32 if seated else 0), 0.10, STONE, 9),
        line(0.20, torso_y - 0.30, 0.30 + (0.32 if seated else 0), 0.10, STONE, 9),
        block(0.29, 0.10, -0.22 + (0.32 if seated else 0), 0.07, "#B7C2D0", radius=0.04),
        block(0.29, 0.10, 0.36 + (0.32 if seated else 0), 0.07, "#B7C2D0", radius=0.04),
    )
    torso = block(0.83, 0.82, 0, torso_y, shirt, radius=0.25)
    head = VGroup(disc(0, head_y, 0.36, SKIN), disc(-0.10 * facing, head_y + 0.19, 0.255, HAIR),
                  disc(0.15 * facing, head_y + 0.025, 0.037, HAIR))
    arm = VGroup(line(facing * 0.29, torso_y + 0.19, facing * 0.56, torso_y - 0.09, shirt, 12),
                 line(facing * 0.56, torso_y - 0.09, facing * 0.77, torso_y + 0.12, SKIN, 8),
                 disc(facing * 0.77, torso_y + 0.12, 0.09, SKIN))
    body = VGroup(leg, torso, head, arm)
    if kind:
        body.add(collar(kind, 0.12 * facing, torso_y + 0.23, size=0.24, color=TEXT))
    body.scale(scale, about_point=ORIGIN).shift(pt(x, y))
    body.arm = arm
    return body


def chair(x, y):
    return VGroup(block(0.70, 0.50, x, y + 0.72, STONE, PAGE_EDGE, 0.10),
                  block(0.78, 0.15, x, y + 0.33, GREY, radius=0.05),
                  line(x - 0.27, y + 0.31, x - 0.30, y, STONE, 6),
                  line(x + 0.27, y + 0.31, x + 0.31, y, STONE, 6))


def campus():
    """Common room and adjacent lecture hall, viewed from the same corridor."""
    interior = block(13.10, 6.60, 0, 0.02, WALL, radius=0.20)
    floor = Polygon(pt(-6.55, -0.70), pt(6.55, -0.70), pt(6.55, -3.28), pt(-6.55, -3.28),
                    stroke_width=0, fill_color=FLOOR, fill_opacity=1)
    portal = VGroup(block(3.7, 4.72, 0, 0.78, STONE, radius=0.16),
                    block(3.27, 4.20, 0, 0.58, "#202734", radius=0.10),
                    block(3.28, 0.44, 0, -1.35, "#505D6D", radius=0.05))
    window = VGroup(block(3.26, 1.20, -4.36, 1.65, "#527180", PAGE_EDGE, 0.12),
                    line(-4.36, 1.06, -4.36, 2.21, STONE, 4))
    hall = VGroup(block(3.28, 2.27, 4.49, 1.14, "#1C2530", PAGE_EDGE, 0.13))
    for index in range(3):
        hall.add(block(2.45 - index * 0.28, 0.20, 4.49, 0.37 + index * 0.35, STONE, radius=0.05))
    hall.add(block(1.68, 0.49, 4.49, 1.56, "#4D6372", radius=0.05))
    ledge = block(5.56, 0.17, 0, -2.89, PAGE_EDGE, radius=0.04)
    return VGroup(interior, portal, window, hall, floor, ledge)


def conversations():
    """The debate table is one group, separate from the quiet peer and chair."""
    speakers = VGroup(student(-5.63, -1.98, facing=1, scale=0.78, shirt="#65799D", seated=True),
                      student(-4.89, -1.40, facing=1, scale=0.73, shirt="#496F79", seated=True),
                      student(-4.10, -1.44, facing=-1, scale=0.75, shirt="#6A617D", seated=True))
    table = VGroup(line(-5.44, -1.25, -5.52, -2.20, STONE, 8),
                   line(-4.03, -1.25, -3.95, -2.20, STONE, 8),
                   block(2.26, 0.46, -4.78, -1.18, "#7A8A9B", radius=0.18))
    quiet = VGroup(chair(3.73, -2.18), student(4.88, -2.10, facing=-1, scale=0.93, seated=True))
    return VGroup(speakers, table), quiet


def ledge_book():
    cover = block(3.22, 0.92, 0, -2.30, "#5B6F85", PAGE_EDGE, 0.10)
    leaves = VGroup(block(2.98, 0.76, 0, -2.29, "#A4B6CC", radius=0.08),
                    block(0.09, 0.76, 0, -2.29, STONE, radius=0.02),
                    block(0.99, 0.10, -0.76, -2.33, COBALT, radius=0.04))
    return VGroup(cover, leaves)


def speech(x, y, direction=1, scale=1):
    waves = VGroup(*[block(w, 0.11, x + direction * offset, y - 0.23 * i, COBALT, radius=0.04)
                     for i, (w, offset) in enumerate(((0.49, 0.11), (0.65, 0.20), (0.40, 0.06)))])
    return waves.scale(scale, about_point=pt(x, y))


def shared_setting():
    return block(2.96, 4.04, 0, 0.64, "#536D7B", radius=0.16)


def notebook():
    """The observation notebook always opens to the same page boundaries and binding."""
    cover = block(12.86, 6.56, 0, -0.03, STONE, PAGE_EDGE, 0.18)
    margin = block(12.30, 6.01, 0.03, 0, PAGE, radius=0.12)
    binding = block(0.48, 6.22, -5.93, 0, "#48576C", radius=0.14)
    loops = VGroup(*[block(0.44, 0.13, -6.12, y, PAGE_EDGE, radius=0.055)
                     for y in (-2.22, -0.74, 0.74, 2.22)])
    return VGroup(cover, margin, binding, loops)


def schematic():
    return scope_tag(size=28, color="#B8C6D8").move_to(pt(4.81, -2.75))


def rail(y, height=0.23, color="#415C90"):
    return block(10.04, height, 0, y, color, radius=min(height * 0.47, 0.16))


def rail_fill(x, y):
    start = -4.92
    return block(x - start, 0.25, (x + start) / 2, y, COBALT, radius=0.10)


def score_mark(kind, x, y, size=0.40):
    return VGroup(collar(kind, x, y, size + 0.13, PAGE),
                  collar(kind, x, y, size, COBALT))


def sociability(markers=True):
    track = rail(SOCIABILITY_Y, 0.59)
    heading = left_label("Sociability", -5.00, 2.61, 42)
    marks = VGroup(score_mark("square", TWIN_SCORES[0], SOCIABILITY_Y, 0.59),
                   score_mark("round", TWIN_SCORES[1], SOCIABILITY_Y, 0.59)) if markers else VGroup()
    return track, heading, marks


def trait_row(y, title, x):
    track = rail(y)
    fill = rail_fill(x, y)
    mark = score_mark("round", x, y, 0.30)
    heading = T(title, 32, TEXT, weight=MEDIUM)
    heading.next_to(VGroup(track, mark), UP, buff=0.14, aligned_edge=LEFT)
    return VGroup(track, fill, mark, heading)


TRAITS = (
    (SOCIABILITY_Y, "Extraversion", TWIN_SCORES[1]),
    (0.82, "Conscientiousness", 0.84),
    (-0.22, "Openness to Experience", 2.12),
    (-1.26, "Agreeableness", 0.22),
    (-2.30, "Neuroticism", -1.82),
)


def tab(text, x, y, color):
    return chip(text, color, size=32, pad=0.24).move_to(pt(x, y))


class S00TwinHook(SpokenScene):
    def construct(self):
        set_piece = campus()
        debate, quiet = conversations()
        first = student(*LEFT_TWIN, "round", facing=1)
        second = student(*RIGHT_TWIN, "square", facing=-1)
        self.add(set_piece, debate, quiet, first, second)
        self.at("Why don't identical twins")
        self.play(first.animate.shift(LEFT * 0.22), second.animate.shift(RIGHT * 0.22), run_time=2.35)
        self.at("These twins grew up")
        pair = VGroup(first, second)
        shared = shared_setting()
        shared.set_z_index(0)
        pair.set_z_index(2)
        self.play(FadeIn(shared, shift=DOWN * 0.28), run_time=1.55)
        self.at("share nearly all")
        inherited = VGroup(block(0.94, 0.27, -0.68, 1.56, AMBER, radius=0.11),
                           block(0.94, 0.27, 0.68, 1.56, AMBER, radius=0.11))
        dna = label("Inherited DNA", 0, 2.15, 34)
        self.play(GrowFromEdge(inherited[0], LEFT), GrowFromEdge(inherited[1], RIGHT),
                  FadeIn(dna, shift=UP * 0.15), run_time=1.35)
        self.play(FadeOut(VGroup(inherited, dna)), FadeOut(shared), run_time=0.79)
        self.at("One loves a crowded debate")
        headed_left = student(-2.21, -2.11, "round", facing=-1).set_z_index(2)
        self.play(Transform(first, headed_left),
                  Rotate(debate[0][0].arm, -0.43, about_point=debate[0][0].arm[0].get_start()),
                  Rotate(debate[0][2].arm, 0.45, about_point=debate[0][2].arm[0].get_start()),
                  run_time=2.50)
        self.at("The other prefers")
        headed_right = student(2.18, -2.11, "square", facing=1).set_z_index(2)
        words = speech(3.02, 0.31, scale=1.31)
        self.play(Transform(second, headed_right), run_time=1.14)
        self.play(AnimationGroup(*[GrowFromEdge(w, LEFT) for w in words], lag_ratio=0.43),
                  Rotate(quiet[1].arm, -0.40, about_point=quiet[1].arm[0].get_start()), run_time=1.73)
        self.at("To see what differs")
        book = ledge_book()
        book.set_z_index(3)
        self.play(GrowFromCenter(book), run_time=2.28)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Personality: Trait, Biological, Social-Cognitive and Historical Theories"
    TITLE = "Personality Traits and Their Roots"

    def construct(self):
        debate, quiet = conversations()
        debate[0][0].arm.rotate(-0.43, about_point=debate[0][0].arm[0].get_start())
        debate[0][2].arm.rotate(0.45, about_point=debate[0][2].arm[0].get_start())
        first = student(-2.21, -2.11, "round", facing=-1)
        second = student(2.18, -2.11, "square", facing=1)
        heading = label(self.TITLE, 0, 2.80, 49, weight=BOLD)
        backing = block(heading.width + 0.82, 0.97, 0, 2.80, BG, radius=0.16)
        self.add(campus(), debate, quiet, first, second, ledge_book(), speech(3.02, 0.31, scale=1.31))
        self.play(FadeIn(VGroup(backing, heading)), first.animate.shift(LEFT * 0.24),
                  second.animate.shift(RIGHT * 0.23), run_time=0.60)
        self.play(Transform(first, student(*DEBATE_STOP, "round", facing=-1)),
                  Transform(second, student(*QUIET_STOP, "square", facing=1)),
                  run_time=1.40)


class S02TraitScale(SpokenScene):
    def construct(self):
        debate, quiet = conversations()
        first = student(*DEBATE_STOP, "round", facing=-1)
        second = student(*QUIET_STOP, "square", facing=1)
        book = ledge_book()
        site = VGroup(campus(), debate, quiet, first, second)
        self.add(site, book)
        self.at("A trait is a")
        action = speech(3.70, 0.31, scale=1.21)
        self.play(FadeIn(action, shift=RIGHT * 0.32), run_time=0.57)
        page = notebook()
        self.play(action.animate.move_to(book), FadeOut(site), FadeOut(book),
                  run_time=0.80)
        track, title, marks = sociability()
        self.play(FadeOut(action), FadeIn(page, shift=UP * 0.34), run_time=1.11)
        self.play(FadeIn(track, shift=UP * 0.38), FadeIn(schematic()), run_time=1.41)
        self.at("A sociability slider")
        observers = VGroup(student(TWIN_SCORES[0], -2.15, "square", facing=1, scale=1.39),
                           student(TWIN_SCORES[1], -2.15, "round", facing=-1, scale=1.39))
        self.play(FadeIn(title), FadeIn(marks[0], shift=LEFT * 1.64),
                  FadeIn(observers[0], shift=LEFT * 0.51), run_time=1.66)
        self.play(FadeIn(marks[1], shift=RIGHT * 1.25),
                  FadeIn(observers[1], shift=RIGHT * 0.51), run_time=1.98)
        self.at("A type quiz")
        divider = line(0, 2.27, 0, -0.97, TEXT, 3)
        left = block(4.91, 1.48, -2.54, 0.63, "#3C5687", radius=0.16)
        right = block(4.91, 1.48, 2.54, 0.63, "#556FA1", radius=0.16)
        self.play(FadeOut(observers), FadeIn(divider), FadeIn(left, shift=DOWN * 0.25),
                  FadeIn(right, shift=DOWN * 0.25), run_time=1.49)
        cut = label("Cutoff", 0, -1.29, 32)
        self.at("of a cutoff")
        self.play(FadeIn(cut), run_time=0.62)
        self.at("into 1 category")
        self.play(FadeOut(VGroup(left, right), shift=DOWN * 0.40),
                  FadeOut(VGroup(cut, divider), shift=DOWN * 0.45), run_time=0.97)
        self.finish()


class S03BigFive(SpokenScene):
    def construct(self):
        track, heading, marks = sociability()
        self.add(notebook(), schematic(), track, heading, marks)
        rows = [trait_row(*trait) for trait in TRAITS]
        self.at("The Big Five maps")
        self.play(FadeOut(heading), FadeOut(marks), run_time=0.43)
        self.play(AnimationGroup(*[FadeIn(row[0], shift=DOWN * 0.40) for row in rows[1:]], lag_ratio=0.52),
                  Transform(track, rows[0][0]), run_time=3.08)
        self.at("Extraversion covers")
        self.animate_scale(rows[0], TRAITS[0])
        self.at("Conscientiousness covers")
        self.animate_scale(rows[1], TRAITS[1])
        self.at("Openness to experience")
        self.animate_scale(rows[2], TRAITS[2])
        self.at("Agreeableness covers")
        self.animate_scale(rows[3], TRAITS[3])
        self.at("Neuroticism is sensitivity")
        self.animate_scale(rows[4], TRAITS[4], slide=1.32)
        self.finish()

    def animate_scale(self, row, trait, slide=-1.63):
        _, fill, mark, title = row
        y, _, x = trait
        start_mark = score_mark("round", x + slide, y, 0.30)
        start_fill = rail_fill(x + slide, y)
        self.play(FadeIn(title), FadeIn(start_mark), FadeIn(start_fill), run_time=0.69)
        self.play(Transform(start_fill, fill), Transform(start_mark, mark), run_time=2.20)


class S04TraitModels(SpokenScene):
    def construct(self):
        big_five = VGroup(*[trait_row(*t) for t in TRAITS])
        self.add(notebook(), schematic(), big_five)
        self.at("Different surveys can")
        six = VGroup(*[rail(y, 0.26) for y in (1.72, 0.77, 0.02, -0.73, -1.48, -2.23)])
        self.play(FadeOut(big_five, shift=LEFT * 0.52), run_time=1.32)
        self.play(AnimationGroup(*[FadeIn(r, shift=RIGHT * 0.58) for r in six], lag_ratio=0.32), run_time=2.77)
        self.at("HEXACO built from")
        hexaco = left_label("HEXACO", -5.00, 2.47, 42)
        self.play(FadeIn(hexaco), run_time=0.75)
        self.at("trait words in several languages")
        top = rail(1.72, 0.33, "#5876B4")
        self.play(Transform(six[0], top), run_time=2.90)
        self.at("including honesty humility")
        humility = left_label("Honesty-Humility", -5.00, 2.24, 36)
        measure = rail_fill(-1.15, 1.72)
        marker = score_mark("round", -1.15, 1.72)
        self.play(swap(hexaco, humility, run_time=1.08), FadeIn(measure), FadeIn(marker), run_time=1.08)
        self.at("qualities like fairness", lead=0.45)
        fairness_x, modesty_x = 1.79, 3.71
        attribute_y = marker.get_top()[1] + 0.14
        fairness = label("Fairness", fairness_x, 0, 32).align_to(pt(fairness_x, attribute_y), DOWN)
        modesty = label("Modesty", modesty_x, 0, 32).align_to(pt(modesty_x, attribute_y), DOWN)
        self.play(FadeIn(fairness), Transform(measure, rail_fill(fairness_x, 1.72)),
                  marker.animate.set_x(fairness_x), run_time=1.21)
        self.at("and modesty", lead=0.24)
        self.play(FadeIn(modesty, run_time=0.34), Transform(measure, rail_fill(modesty_x, 1.72), run_time=1.62),
                  marker.animate(run_time=1.62).set_x(modesty_x))
        self.at("Translated Big Five surveys")
        previous = VGroup(six, humility, measure, marker, fairness, modesty)
        self.play(FadeOut(previous, shift=LEFT * 0.56), run_time=0.56)
        survey_title = left_label("Tsimane survey", -5.00, 2.44, 42)
        survey_sheet = study_sheet(0, 0.14)
        self.play(FadeIn(survey_sheet, shift=LEFT * 0.46), run_time=0.87)
        self.play(FadeIn(survey_title), run_time=0.64)
        bands = VGroup(rail(0.64, 0.86, "#587AC0"), rail(-0.72, 0.86, "#587AC0"))
        self.at("pointed toward 2 broader")
        self.play(FadeOut(survey_sheet), FadeIn(bands[0], shift=DOWN * 0.36),
                  FadeIn(bands[1], shift=UP * 0.36), run_time=1.14)
        self.play(FadeIn(label("Broader dimensions", 0, -1.66, 35)), run_time=0.73)
        self.finish()


SPREAD = (-4.61, -3.77, -3.28, -2.35, -1.94, -1.52, -0.80, -0.44, 0.15, 0.42, 0.88, 1.32, 1.58, 2.66, 3.52, 4.60)


def score_strip(y=1.72, scale=1):
    strip = block(10.04, 0.68, 0, y, "#3A5688", radius=0.16)
    marks = VGroup(*[block(0.085, 0.44, x * scale, y, COBALT, radius=0.034) for x in SPREAD])
    return strip, marks


def variance_fraction():
    numerator = label("Variance linked to genes", -2.33, 0.18, 39, AMBER)
    bar = line(-5.18, -0.31, 0.53, -0.31, TEXT, 3)
    denominator = label("Total trait variance", -2.33, -0.88, 39, COBALT)
    equals = label("=", 1.46, -0.31, 49)
    result = label("Heritability", 3.65, -0.31, 42)
    return VGroup(numerator, bar, denominator, equals, result)


class S05Heritability(SpokenScene):
    def construct(self):
        self.add(notebook(), schematic())
        bands = VGroup(rail(0.64, 0.86, "#587AC0"), rail(-0.72, 0.86, "#587AC0"))
        survey = VGroup(left_label("Tsimane survey", -5.00, 2.44, 42), label("Broader dimensions", 0, -1.66, 35))
        self.add(bands, survey)
        strip, marks = score_strip(scale=0.48)
        self.at("What helps explain")
        self.play(FadeOut(survey), FadeOut(bands[1], shift=DOWN * 0.45), run_time=0.85)
        self.play(ReplacementTransform(bands[0], strip), FadeIn(marks, shift=UP * 0.53), run_time=1.98)
        self.at("Variance measures")
        _, spaced = score_strip()
        self.play(Transform(marks, spaced), run_time=2.16)
        fraction = variance_fraction()
        self.at("Divide the part")
        self.play(Create(fraction[1]), FadeIn(fraction[0], shift=UP * 0.20), run_time=2.12)
        self.at("by total variance")
        self.play(FadeIn(fraction[2], shift=DOWN * 0.23), run_time=0.98)
        self.at("get heritability")
        self.play(FadeIn(fraction[3]), FadeIn(fraction[4], shift=RIGHT * 0.30), run_time=1.12)
        self.at("Heritability describes a population")
        bracket = VGroup(line(-5.38, 1.41, -5.38, 2.11, TEAL), line(-5.38, 2.11, -5.12, 2.11, TEAL),
                         line(-5.38, 1.41, -5.12, 1.41, TEAL), line(5.38, 1.41, 5.38, 2.11, TEAL),
                         line(5.12, 2.11, 5.38, 2.11, TEAL), line(5.12, 1.41, 5.38, 1.41, TEAL))
        scope = label("One population, one environment", 0, 2.48, 36, TEAL)
        self.play(Create(bracket), FadeIn(scope, shift=UP * 0.20), run_time=2.17)
        self.finish()


def twin_study(identical):
    people = VGroup(student(-1.62, -1.97, "round", scale=1.57),
                    student(1.62, -1.97, "round" if identical else "square", facing=-1, scale=1.57))
    if not identical:
        people[1][2][1].set_fill("#614E48", 1)
    common = VGroup()
    for x in (-1.62, 1.62):
        matching = identical or x < 0
        start, turn, end = (0.16, 0.33, -0.02) if matching else (-0.06, 0.34, 0.23)
        ribbon = CubicBezier(pt(x - 0.91, -2.52 + start), pt(x - 0.37, -2.52 + turn),
                             pt(x + 0.31, -2.52 - turn), pt(x + 0.91, -2.52 + end))
        common.add(ribbon.set_stroke(AMBER, 17))
    title = label("Identical twins" if identical else "Fraternal twins", 0, 2.43, 43)
    return people, common, title


def relative_scene():
    bio = VGroup(student(-4.79, -1.95, scale=1.17, shirt="#8B784E"),
                 student(-3.89, -1.95, facing=-1, scale=1.09, shirt="#655A4C"))
    adopted = student(0, -1.95, scale=0.91, shirt=COBALT)
    family = VGroup(student(3.78, -1.95, scale=1.17, shirt="#437778"),
                    student(4.71, -1.95, facing=-1, scale=1.09, shirt="#55717E"))
    genetic = Line(pt(-3.22, -0.92), pt(-0.75, -0.92), color=AMBER, stroke_width=12)
    upbringing = Line(pt(0.82, -0.92), pt(3.18, -0.92), color=TEAL, stroke_width=12)
    names = VGroup(label("Biological relatives", -3.94, 1.74, 34, AMBER),
                   label("Adoptive relatives", 3.83, 1.74, 34, TEAL))
    for name in names:
        name.set_z_index(1)
    return bio, adopted, family, genetic, upbringing, names


def influence_path(color, end_y, above):
    bend = 0.33 if above else -0.33
    path = CubicBezier(pt(-4.93, end_y + bend), pt(-2.70, end_y - bend),
                       pt(2.05, end_y + bend), pt(4.91, end_y))
    return path.set_stroke(color, 11)


class S06ResearchDesigns(SpokenScene):
    def construct(self):
        self.add(notebook(), schematic())
        strip, scores = score_strip()
        scope = label("One population, one environment", 0, 2.48, 36, TEAL)
        prior = VGroup(variance_fraction(), strip, scores, scope)
        self.add(prior)
        identical, matched, identical_name = twin_study(True)
        fraternal, partly_matched, fraternal_name = twin_study(False)
        self.at("Researchers compare")
        self.play(FadeOut(prior, shift=LEFT * 0.53), run_time=0.63)
        self.play(FadeIn(identical, shift=DOWN * 0.22), FadeIn(identical_name), FadeIn(matched), run_time=0.73)
        self.at("and fraternal twins")
        self.play(FadeOut(identical_name), run_time=0.49)
        self.play(ReplacementTransform(identical, fraternal),
                  FadeIn(fraternal_name), run_time=0.76)
        self.at("share different amounts")
        self.play(ReplacementTransform(matched, partly_matched), run_time=2.28)
        self.at("Adoption studies compare")
        bio, child, family, genetic, upbringing, names = relative_scene()
        self.play(FadeOut(VGroup(fraternal, fraternal_name, partly_matched), shift=LEFT * 0.50), run_time=0.73)
        self.play(FadeIn(child, shift=UP * 0.23), run_time=0.73)
        self.at("with biological and adoptive")
        self.play(FadeIn(bio, shift=LEFT * 0.37), FadeIn(names[0]), Create(genetic), run_time=1.01)
        self.play(FadeIn(family, shift=RIGHT * 0.37), FadeIn(names[1]), Create(upbringing), run_time=1.05)
        self.at("distinguish genes from upbringing")
        genetics_context = block(3.35, 3.09, -3.94, -0.51, "#66553E", radius=0.18)
        upbringing_context = block(3.35, 3.09, 3.94, -0.51, "#346168", radius=0.18)
        for figure in (bio, family, child, genetic, upbringing):
            figure.set_z_index(2)
        self.play(FadeIn(genetics_context), FadeIn(upbringing_context),
                  genetic.animate.set_stroke(width=17), upbringing.animate.set_stroke(width=17), run_time=1.67)
        self.at("Traitscores describe broad patterns")
        track = rail(0, 0.42)
        observations = VGroup(bio, child, family, *names, genetics_context, upbringing_context)
        self.play(FadeOut(observations), FadeIn(track, shift=UP * 0.28), run_time=1.55)
        self.play(ReplacementTransform(genetic, influence_path(AMBER, 0.84, True)),
                  ReplacementTransform(upbringing, influence_path(TEAL, -0.86, False)), run_time=2.66)
        self.finish()


def study_sheet(x, y):
    return VGroup(block(2.82, 2.55, x, y, "#465A73", PAGE_EDGE, 0.14),
                  *[block(w, 0.18, x - (2.12 - w) / 2, y + 0.59 - 0.42 * i,
                          "#95AEC8", radius=0.07) for i, w in enumerate((2.12, 1.56, 1.85, 1.25))])


ESTIMATE = 0.39
TOTAL_STRIP_W = 10.04


class S07PooledEstimate(SpokenScene):
    def construct(self):
        self.add(notebook())
        influences = VGroup(influence_path(AMBER, 0.84, True), rail(0, 0.42), influence_path(TEAL, -0.86, False))
        self.add(influences)
        papers = VGroup(study_sheet(-3.73, 0.44), study_sheet(0, 0.44), study_sheet(3.73, 0.44))
        self.at("One analysis pooled")
        self.play(FadeOut(influences), FadeIn(papers, shift=UP * 0.47), run_time=0.83)
        self.play(papers[0].animate.move_to(pt(0, 0.44)), papers[2].animate.move_to(pt(0, 0.44)),
                  run_time=2.34)
        self.at("The overall heritability estimate")
        head = left_label("Pooled heritability", -5.00, 2.45, 43)
        total = block(TOTAL_STRIP_W, 0.84, 0, -0.76, "#466BB0")
        self.play(FadeOut(papers, shift=UP * 0.55), FadeIn(head), FadeIn(total, shift=UP * 0.44), run_time=1.75)
        self.at("0 .39")
        estimate = M(f"{ESTIMATE:.2f}", 65, TEXT).move_to(pt(-3.31, 1.16))
        self.play(FadeIn(estimate, shift=UP * 0.25), run_time=1.10)
        self.at("Multiply by 100")
        multiply = M("× 100", 65, TEXT).move_to(pt(-0.28, 1.16))
        percent = M(f"= {ESTIMATE:.0%}", 65, AMBER).move_to(pt(3.12, 1.16))
        self.play(FadeIn(multiply, shift=RIGHT * 0.33), run_time=1.04)
        self.at("39 % of the variation")
        self.play(FadeIn(percent, shift=RIGHT * 0.30), run_time=0.65)
        genetic_width = TOTAL_STRIP_W * ESTIMATE
        genetic = block(genetic_width, 0.84, -TOTAL_STRIP_W / 2 + genetic_width / 2, -0.76, AMBER)
        genes = label("Linked to genes", genetic.get_x(), -1.51, 34, AMBER)
        self.play(GrowFromEdge(genetic, LEFT), run_time=1.52)
        self.play(FadeIn(genes), run_time=0.77)
        self.at("Most groups studied")
        scope = label("Mostly Western, industrialized groups", 0, -2.46, 35, TEAL)
        self.play(FadeIn(scope, shift=UP * 0.22), run_time=1.49)
        self.finish()


def baby(x, y, state):
    """Two matching silhouettes. Shoulder lift records startle; posture and face show recovery."""
    lift = {"neutral": 0.02, "startled": 0.34, "settled": -0.11}[state]
    face_y = y + 0.59 + lift
    blanket = block(1.68, 1.50, x, y - 0.24 + lift * 0.35, "#594D79", radius=0.70)
    shoulders = VGroup(disc(x - 0.60, y + lift, 0.32, VIOLET),
                       disc(x + 0.60, y + lift, 0.32, VIOLET))
    face = disc(x, face_y, 0.58, SKIN)
    left_eye, right_eye = (disc(x + off, face_y + 0.09, 0.051, HAIR) for off in (-0.18, 0.18))
    if state == "startled":
        mouth = disc(x, face_y - 0.23, 0.102, HAIR)
    else:
        mouth = ArcBetweenPoints(pt(x - 0.13, face_y - 0.20), pt(x + 0.13, face_y - 0.20),
                                angle=0.85 if state == "settled" else 0.25, color=HAIR, stroke_width=4)
    cap = ArcBetweenPoints(pt(x - 0.47, face_y + 0.28), pt(x + 0.47, face_y + 0.28),
                          angle=-1.62, color=HAIR, stroke_width=10)
    return VGroup(blanket, shoulders, face, left_eye, right_eye, mouth, cap)


BABY_X = (-2.63, 2.63)
BABY_Y = -0.46


def baby_panel(x, fill="#3F4D66"):
    return block(4.68, 3.97, x, 0.32, fill, PAGE_EDGE, 0.17)


def baby_panels():
    return VGroup(*[baby_panel(x) for x in BABY_X])


def babies(state):
    return VGroup(*[baby(x, BABY_Y, state) for x in BABY_X])


def temperament_question():
    text = question_card(QUESTION, **QUESTION_STYLE)
    backing = block(10.01, 0.82, 0, -2.27, "#595071", radius=0.14)
    text.shift(RIGHT * 0.5)
    return VGroup(backing, text)


class S08TemperamentQuestion(SpokenScene):
    def construct(self):
        self.add(notebook())
        panels = baby_panels()
        pair = babies("neutral")
        self.at("Some differences appear early")
        self.play(GrowFromCenter(panels[0]), GrowFromCenter(panels[1]), run_time=1.00)
        self.play(GrowFromCenter(pair[0]), GrowFromCenter(pair[1]), run_time=1.85)
        self.at("Temperament includes how")
        # The prompt introduces the two things to watch without showing either baby's recovery.
        reaction = label("Reaction", BABY_X[0], -2.24, 38)
        recovery = label("Recovery", BABY_X[1], -2.24, 38)
        chip_width = max(panels[0].width, reaction.width + 0.48, recovery.width + 0.48)
        react = VGroup(block(chip_width, 0.76, BABY_X[0], -2.24, "#595071", radius=0.12), reaction)
        recover = VGroup(block(chip_width, 0.76, BABY_X[1], -2.24, "#595071", radius=0.12), recovery)
        self.play(GrowFromEdge(react[0], LEFT), run_time=0.66)
        self.play(FadeIn(reaction), run_time=0.61)
        self.at("how they settle afterward", lead=0.53)
        self.play(GrowFromEdge(recover[0], LEFT), run_time=0.44)
        self.play(FadeIn(recovery), run_time=0.36)
        self.at("Imagine 2 babies")
        self.play(FadeOut(VGroup(react, recover)), run_time=0.90)
        self.at("just as much at a noise")
        ripple = Arc(radius=0.84, start_angle=-0.86, angle=1.72, color=TEAL, stroke_width=14).move_to(pt(-4.47, 1.39))
        self.add(ripple)
        startled = babies("startled")
        self.play(ripple.animate.shift(RIGHT * 8.98), Transform(pair[0], startled[0]),
                  Transform(pair[1], startled[1]), run_time=1.04)
        self.play(FadeOut(ripple), run_time=0.49)
        self.at("Could they still differ")
        q = temperament_question()
        self.play(GrowFromEdge(q[0], LEFT), run_time=1.08)
        self.play(FadeIn(q[1], shift=UP * 0.16), run_time=1.66)
        self.finish()


class S09TemperamentPause(Scene):
    def construct(self):
        self.add(notebook(), baby_panels(), babies("startled"), temperament_question())
        self.wait(4.5)


def temperament_factors():
    return VGroup(tab("Biology", -1.33, -2.43, AMBER), tab("Experience", 1.47, -2.43, TEAL))


class S10TemperamentReveal(SpokenScene):
    def construct(self):
        panels = baby_panels()
        pair = babies("startled")
        q = temperament_question()
        self.add(notebook(), panels, pair, q)
        self.at("Watch what happens")
        self.play(FadeOut(q, shift=DOWN * 0.41), run_time=0.68)
        self.at("One baby settles quickly", lead=0.77)
        self.play(Transform(pair[0], baby(BABY_X[0], BABY_Y, "settled")),
                  Transform(panels[0], baby_panel(BABY_X[0], "#625882")), run_time=1.46)
        quick = label("Settles quickly", BABY_X[0], -2.05, 36, VIOLET)
        self.play(FadeIn(quick, shift=UP * 0.18), run_time=0.75)
        self.at("The other stays upset")
        slower = label("Upset longer", BABY_X[1], -2.05, 36, VIOLET)
        self.play(FadeIn(slower, shift=UP * 0.18),
                  Transform(panels[1], baby_panel(BABY_X[1], "#30384D")), run_time=1.25)
        self.at("Their initial reaction matches")
        matched = VGroup(block(7.23, 0.44, 0, 2.71, "#595071", radius=0.10),
                         label("Same initial reaction", 0, 2.71, 32, TEXT))
        self.play(FadeIn(matched), run_time=1.57)
        self.at("The difference is in")
        self.play(FadeOut(matched), Transform(pair[1], baby(BABY_X[1], BABY_Y, "settled")),
                  Transform(panels[1], baby_panel(BABY_X[1], "#625882")), run_time=1.68)
        self.play(FadeOut(VGroup(quick, slower)), panels[0].animate.set_fill("#3F4D66"),
                  panels[1].animate.set_fill("#3F4D66"), run_time=0.86)
        self.at("as biology and experience")
        biology, experience = temperament_factors()
        biology.shift(LEFT * 2.09)
        experience.shift(RIGHT * 1.95)
        self.play(FadeIn(biology), run_time=0.54)
        self.at("experience interact", lead=0.43)
        self.play(FadeIn(experience), run_time=0.48)
        self.at("interact")
        self.play(biology.animate.shift(RIGHT * 2.09), experience.animate.shift(LEFT * 1.95), run_time=1.35)
        self.finish()


def cue_card(text, x, y):
    box = boxed_label(text, TEAL, size=30, pad=0.21, fill_opacity=0.31)
    box.label.set_color(TEXT)
    return box.move_to(pt(x, y))


def response_arrow(start, end, width=5, buff=0.10):
    return Arrow(start, end, color=AMBER, buff=buff, stroke_width=width, max_tip_length_to_length_ratio=0.27)


class S11RewardAndThreat(SpokenScene):
    def construct(self):
        self.at("Biological models also ask")
        previous_page = notebook()
        previous_content = VGroup(baby_panels(), babies("settled"), temperament_factors())
        person = student(-4.30, -2.18, scale=1.27, shirt="#585779")
        campus_page = campus()
        book = ledge_book()
        self.add(campus_page, previous_page, previous_content)
        self.play(FadeOut(previous_content), run_time=0.41)
        self.play(ReplacementTransform(previous_page, book), run_time=0.96)
        self.play(FadeIn(person, shift=RIGHT * 0.36), run_time=1.42)
        self.at("reinforcement sensitivity")
        theory = label("Reinforcement sensitivity theory", 0, 2.79, 39, weight=BOLD)
        scheme = schematic()
        backing = block(theory.width + 0.68, 0.82, 0, 2.79, BG, radius=0.12)
        self.play(FadeIn(VGroup(backing, theory)), FadeIn(scheme), run_time=1.73)
        self.at("expected rewards")
        cue_space = block(8.16, 3.42, 2.33, 0.12, "#243742", TEAL, 0.16)
        reward = cue_card("Expected reward", 0.40, 1.00)
        approach = label("Approach system", 0.40, -0.86, 32, AMBER)
        approach_link = response_arrow(reward.get_bottom(), approach.get_top())
        reward_path = VGroup(reward, approach_link, approach).set_z_index(1)
        forward = response_arrow(pt(-3.88, -2.57), pt(-2.12, -2.57), width=8)
        self.play(FadeIn(cue_space), FadeIn(reward), run_time=0.54)
        self.at("approach system")
        self.play(FadeIn(approach), GrowArrow(approach_link), GrowArrow(forward),
                  person.animate.shift(RIGHT * 1.10), run_time=1.09)
        self.at("threats to a fight", lead=0.33)
        danger = cue_card("Threat", 4.26, 1.00)
        defensive = label("Fight-flight-freeze", 4.26, -0.86, 32, AMBER)
        defense_link = response_arrow(danger.get_bottom(), defensive.get_top())
        threat_path = VGroup(danger, defense_link, defensive).set_z_index(1)
        backward = response_arrow(pt(-3.08, -2.57), pt(-4.84, -2.57), width=8)
        self.play(FadeIn(danger), FadeOut(forward), run_time=0.36)
        self.play(FadeIn(defensive, run_time=0.45), GrowArrow(defense_link, run_time=0.45),
                  GrowArrow(backward, run_time=1.69),
                  Transform(person, student(-4.56, -2.18, facing=-1, scale=1.27, shirt="#585779"), run_time=1.69))
        self.at("Those systems are hard")
        staged = VGroup(person, cue_space, backing, theory, book, backward)
        self.play(FadeOut(staged), FadeOut(campus_page), FadeIn(notebook().set_z_index(-1)), run_time=0.43)
        self.play(reward_path.animate.shift(pt(-3.03, 0.70)),
                  threat_path.animate.shift(pt(-1.63, 0.70)), run_time=0.68)
        overlap = label("Difficult to separate", 0, -1.98, 38)
        response_space = block(overlap.width + 0.85, 0.92, 0, -1.98, "#3D4A5D", PAGE_EDGE, 0.13)
        merge_left = response_arrow(approach.get_bottom() + DOWN * 0.14, response_space.get_top() + LEFT * 0.58)
        merge_right = response_arrow(defensive.get_bottom() + DOWN * 0.14, response_space.get_top() + RIGHT * 0.58)
        self.play(GrowArrow(merge_left), GrowArrow(merge_right), run_time=0.92)
        self.play(FadeIn(VGroup(response_space, overlap)), run_time=0.68)
        self.finish()


def route(x):
    stem = CubicBezier(pt(0, -2.38), pt(x * 0.27, -3.00), pt(x * 0.69, -2.89), pt(x, -2.29))
    return stem.set_stroke(TEAL, 27)


class S12TwinReturn(SpokenScene):
    def construct(self):
        debate, quiet = conversations()
        first = student(*LEFT_TWIN, "round", facing=-1)
        second = student(*RIGHT_TWIN, "square", facing=1)
        self.add(campus(), debate, quiet, first, second)
        self.at("Back at the doorway")
        self.play(Transform(first, student(*DEBATE_SEAT, "round", facing=-1, seated=True)),
                  Transform(second, student(*QUIET_SEAT, "square", facing=1, seated=True)), run_time=3.35)
        self.at("Even with a shared home")
        doorway = shared_setting()
        start = disc(0, -2.38, 0.20, TEAL)
        self.play(FadeIn(doorway), GrowFromCenter(start), run_time=1.37)
        left_path = route(-3.73)
        right_path = route(3.79)
        self.at("each can have experiences")
        self.play(Create(left_path), Create(right_path), FadeOut(doorway), run_time=2.68)
        self.at("Different experiences can")
        debate_words = speech(-4.02, 0.77, direction=-1, scale=1.55)
        quiet_words = speech(4.15, 0.50, scale=1.47)
        self.play(AnimationGroup(*[GrowFromEdge(w, RIGHT) for w in debate_words], lag_ratio=0.32),
                  Rotate(debate[0][2].arm, 0.51, about_point=debate[0][2].arm[0].get_start()), run_time=1.47)
        self.play(AnimationGroup(*[GrowFromEdge(w, LEFT) for w in quiet_words], lag_ratio=0.32),
                  Rotate(quiet[1].arm, -0.44, about_point=quiet[1].arm[0].get_start()), run_time=1.66)
        self.at("Each score captures")
        stage = Group(*self.mobjects)
        track, title, marks = sociability()
        page = notebook()
        self.play(FadeOut(stage), FadeIn(page, shift=UP * 0.19), run_time=0.78)
        self.play(FadeIn(track), FadeIn(title), FadeIn(schematic()), run_time=0.51)
        self.play(FadeIn(marks[0], shift=LEFT * 0.92), FadeIn(marks[1], shift=RIGHT * 0.92),
                  run_time=1.18)
        self.finish()


class S13End(EndCard):
    LINE = "Trait scores summarize patterns shaped by genes and experience."
