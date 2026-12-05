"""An illustrated tabletop for the expectancy and stereotype-threat studies.

Color map: white = behavior and measured evidence, amber = trait or group
label, blue = context or test framing, magenta = feeling, teal = treatment.
"""
from pathlib import Path
from runpy import run_path

from bp_parts import *
from bp_style import EndCard


COMPANION = run_path(str(Path(__file__).resolve().parents[1] / "scenes.py"))

AMBER = COMPANION["AMBER"]
MAGENTA = COMPANION["MAGENTA"]
EVIDENCE = TEXT
PAPER = "#45586D"
CONTEXT = "#16333D"
DESK = COMPANION["TABLE"]
CARD = "#293547"
INK = "#101722"
QUESTION = "Which gain gets subtracted?"
SITE_LESSON = "Social Cognition, Attribution, Stereotypes and Prejudice"


def pos(x, y):
    return np.array([x, y, 0.0])


def plate(w, h, xy, fill=PAPER, edge=None, radius=0.19):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius,
        stroke_color=edge or fill, stroke_width=1.8 if edge else 0,
        fill_color=fill, fill_opacity=1,
    ).move_to(pos(*xy))


def label(words, xy, size=34, color=EVIDENCE, width=10):
    return fit_text(words, max_w=width, size=size, min_size=28, color=color).move_to(pos(*xy))


def table():
    return COMPANION["tabletop"]()


def line(a, b, color=EVIDENCE, weight=3):
    return Line(pos(*a), pos(*b), color=color, stroke_width=weight)


def person(role, x, y=0, scale=1):
    """Use the same portrait prints as the companion tabletop."""
    model = {"Pupil": "classmate", "Defender": "classmate", "Teacher": "elder", "Coach": "observer"}[role]
    xy = pos(x, y)
    art = COMPANION["portrait"](model, xy, scale)
    if role == "Teacher":
        art.flip(UP, about_point=xy)
    if role == "Coach":
        art.add(plate(.96 * scale, .20 * scale, (x - .18 * scale, y + 1.34 * scale),
                      "#264D5E", radius=.07))
    name = label(role, (x, y - 1.87 * scale), 29, COMPANION["INK"])
    return VGroup(art, name)


def tag(words, xy, w=3.03, size=30):
    body = Polygon(
        pos(-w / 2, -.36), pos(w / 2 - .31, -.36), pos(w / 2, 0),
        pos(w / 2 - .31, .36), pos(-w / 2, .36),
        stroke_width=1.8, stroke_color=AMBER, fill_color="#3B3120", fill_opacity=1,
    ).move_to(pos(*xy))
    hole = Dot(pos(xy[0] + w / 2 - .26, xy[1]), radius=.055, color=AMBER)
    art = VGroup(body, hole)
    if words:
        art.add(label(words, (xy[0] - .12, xy[1]), size, AMBER, w - .40))
    return art


def ruled_items(x, y, width=2.2):
    marks = VGroup()
    for j, fraction in enumerate((1., .81, .94, .66)):
        yy = y - j * .38
        marks.add(Dot(pos(x, yy), radius=.042, color=EVIDENCE),
                  line((x + .24, yy), (x + .24 + width * fraction, yy), "#A5AFC0", 2))
    return marks


def test_sheet(title, xy=(0, -.16), score=False):
    x, y = xy
    bg = plate(3.72, 3.83, xy, PAPER)
    fold = Polygon(pos(x + 1.34, y + 1.91), pos(x + 1.86, y + 1.39), pos(x + 1.34, y + 1.39),
                   fill_color="#718092", fill_opacity=1, stroke_width=0)
    marks = ruled_items(x - 1.27, y + .40)
    sheet = VGroup(bg, fold, marks)
    if score:
        sheet.add(plate(1.10, .61, (x + .66, y - 1.27), INK, EVIDENCE, .09))
    if title:
        sheet.add(label(title, (x - .08, y + 1.12), 31, width=2.80))
    return sheet


def hook_world():
    return (
        person("Pupil", -4.67, -.23),
        person("Teacher", 4.67, -.23),
        test_sheet("Test sheet", (0, -.23), score=True),
        tag("Likely bloomer", (3.65, 2.68)),
    )


def fold_in(mob, axis=0, duration=1.0):
    """Open a flat paper object from its edge-on silhouette."""
    if any(isinstance(part, Text) for part in mob.get_family()):
        return FadeIn(mob, scale=.78, run_time=duration)
    return Transform(mob.copy().stretch(.025, axis), mob,
                     replace_mobject_with_target_in_scene=True, run_time=duration)


def turn(scene, old, new, duration=1.2, axis=0):
    """Turn one piece of paper over with no visible text on the hinge."""
    scene.play(FadeOut(old, scale=.86), run_time=duration * .37)
    scene.play(fold_in(new, axis, duration * .63))


class S00Hook(SpokenScene):
    def construct(self):
        pupil, teacher, test, tagged = hook_world()
        blank_tag = tag("", (1.42, 2.68))
        face_down = test_sheet(None, (0, -.23))
        face_down[2].set_opacity(0)
        self.add(table(), pupil, teacher, face_down, blank_tag)
        self.at("labels can")
        turn(self, blank_tag, tagged, 2.25)
        self.at("change a test score")
        turn(self, face_down, test, 1.65, axis=1)
        self.at("teacher sees")
        self.play(teacher.animate.shift(LEFT * .47), tagged.animate.shift(LEFT * .40),
                  run_time=1.42)
        self.at("predicting a jump")
        self.play(tagged[0].animate.set_fill("#725221"), run_time=1.46)
        self.at("what would link")
        self.play(test.animate.shift(DOWN * .45), teacher.animate.shift(RIGHT * .47),
                  tagged.animate.shift(RIGHT * .40), run_time=1.52)
        self.play(test.animate.shift(UP * .45), tagged[0].animate.set_fill("#3B3120"), run_time=1.25)
        self.finish()


class S01Title(TitleCard):
    LESSON = SITE_LESSON
    TITLE = "Can Labels Change Test Scores?"

    def construct(self):
        pupil, teacher, test, tagged = hook_world()
        test.remove(test[-1])
        self.add(table(), pupil, teacher, test, tagged)
        ribbon = plate(12.40, 1.60, (0, .51), DESK).set_z_index(2)
        title = fit_text(self.TITLE, 11.2, 49, min_size=38, font=TITLE_FONT).move_to(pos(0, .84)).set_z_index(3)
        lesson = label(self.LESSON, (0, .11), 28, BLUE, 11.2).set_z_index(3)
        self.add(ribbon)
        self.play(FadeIn(title), FadeIn(lesson), test.animate.shift(DOWN * .26), run_time=.47)
        self.wait(.94)
        self.play(FadeOut(VGroup(title, lesson), shift=LEFT * .22), run_time=.39)
        self.play(FadeOut(ribbon), run_time=.20)


def pitch():
    slab = plate(5.56, 3.78, (0, -.18), "#244A4C")
    boundary = RoundedRectangle(width=5.08, height=3.30, corner_radius=.12,
                                stroke_color="#88A7AB", stroke_width=1.8).move_to(slab)
    markings = VGroup(boundary, line((0, -1.79), (0, 1.43), "#88A7AB", 2),
                      Circle(radius=.49, stroke_color="#88A7AB", stroke_width=1.6).move_to(slab))
    for x in [-2.13, 2.13]:
        markings.add(Rectangle(width=.73, height=1.40, stroke_color="#88A7AB", stroke_width=1.6).move_to(pos(x, -.18)))
    return VGroup(slab, markings)


def route(points, color, weight=5):
    return VMobject(stroke_color=color, stroke_width=weight).set_points_as_corners([pos(*point) for point in points])


DRILLS = [(-2, -.83), (-1.24, .65), (-.34, -.64), (.53, .64), (1.36, -.54), (2.08, .65)]
SHORT_DRILLS = DRILLS[:3]
PLAYER_PATH = [(-1.84, -1.33), (-.86, -1.14), (.14, -.88), (.67, -.21)]
PROPHECY = "Self-fulfilling prophecy"


def sport_world():
    return (
        person("Defender", -4.68, -.23),
        person("Coach", 4.68, -.23),
        pitch(),
        tag("Timid?", (3.65, 2.68)),
        route(SHORT_DRILLS, TEAL, 16),
        Dot(pos(*PLAYER_PATH[-1]), radius=.40, color=EVIDENCE),
        route(PLAYER_PATH, EVIDENCE, 3),
        Arrow(pos(.99, .14), pos(2.44, 2.23), buff=.05, color=AMBER, stroke_width=12,
              max_tip_length_to_length_ratio=.20, max_stroke_width_to_length_ratio=6),
        VGroup(plate(5.60, .70, (-1, 2.87), "#584326"),
               label(PROPHECY, (-1, 2.87), 35, AMBER, 5.25)),
        scope_tag("Schematic", size=28, color=EVIDENCE).move_to(pos(5.40, -2.83)),
    )


class S02Expectancy(SpokenScene):
    def construct(self):
        pupil, teacher, test, bloomer = hook_world()
        defender, coach, field, timid, drill, player, path, loop, name, schematic = sport_world()
        test.shift(DOWN * .26)
        self.add(table(), pupil, teacher, test, bloomer)
        self.at("a coach")
        self.play(FadeOut(pupil, scale=.84), FadeOut(teacher, scale=.84), run_time=.30)
        self.play(fold_in(defender), fold_in(coach), swap(bloomer, timid, .71), run_time=.71)
        self.at("timid defender")
        turn(self, test, field, .93, axis=1)
        full_drill = route(DRILLS, TEAL, 16)
        self.play(Create(full_drill), FadeIn(schematic), field[0].animate.set_fill("#35676C"), run_time=.82)
        self.at("fewer drills")
        self.play(Transform(full_drill, drill, replace_mobject_with_target_in_scene=True),
                  field[0].animate.set_fill("#244A4C"), run_time=1.64)
        self.at("with less practice")
        player.move_to(pos(*PLAYER_PATH[0]))
        self.play(FadeIn(player), run_time=.35)
        approach = route(PLAYER_PATH[:3], EVIDENCE, 3)
        self.play(MoveAlongPath(player, approach), Create(approach), run_time=1.48)
        self.at("may hesitate")
        self.wait(.72)
        self.play(MoveAlongPath(player, route(PLAYER_PATH[2:], EVIDENCE)), Transform(approach, path,
                  replace_mobject_with_target_in_scene=True), run_time=1.13)
        self.at("that loop")
        self.play(GrowArrow(loop), timid[0].animate.set_fill("#6F5227"), run_time=2.05)
        self.at("self fulfilling")
        self.play(FadeIn(name), timid[0].animate.set_fill("#3B3120"), run_time=.9)
        self.finish()


def school_reset():
    return person("Pupil", -4.67, -.23), person("Teacher", 4.67, -.23), test_sheet(None), tag("", (1.07, 2.68))


class S03ResetToSchool(NarratedScene):
    def construct(self):
        defender, coach, field, timid, drill, player, path, loop, name, schematic = sport_world()
        pupil, teacher, test, blank = school_reset()
        self.add(table(), defender, coach, field, timid, drill, player, path, loop, name, schematic)
        self.play(Uncreate(drill), FadeOut(player), Uncreate(path), Uncreate(loop), FadeOut(name),
                  FadeOut(schematic), run_time=1.18)
        turn(self, field, test, 1.22, axis=1)
        self.play(FadeOut(defender), FadeOut(coach), run_time=.33)
        self.play(fold_in(pupil, duration=.72), fold_in(teacher, duration=.72))
        turn(self, timid, blank, 1.18)
        self.wait(.29)


def record(x, y):
    return VGroup(
        plate(3.63, 3.09, (x, y), PAPER),
        plate(.66, .73, (x - 1.12, y + .83), "#748296", radius=.10),
        Dot(pos(x - 1.12, y + .92), radius=.13, color=CARD),
        ArcBetweenPoints(pos(x - 1.30, y + .60), pos(x - .94, y + .60), angle=-1.7,
                         stroke_color=CARD, stroke_width=5),
        ruled_items(x - 1.17, y + .16, 2.09),
    )


def retest_world():
    return (
        person("Teacher", 4.74, .08, .80),
        record(-3.90, -1.18), record(.32, -1.18),
        test_sheet("Retest", (-3.90, .61)),
        tag("Likely bloomer", (.32, 1.65)),
        scope_tag("Schematic", size=28, color=EVIDENCE).move_to(pos(5.40, -2.83)),
    )


class S04OakSetup(SpokenScene):
    def construct(self):
        pupil, full_teacher, test, blank = school_reset()
        teacher, control, chosen, retest, bloomer, schematic = retest_world()
        heading = label("Oak School", (-3.92, 2.79), 37, BLUE)
        aptitude = label("Aptitude test", (-.08, .96), 31, width=2.80)
        self.add(table(), pupil, full_teacher, test, blank)
        self.at("at oak school")
        self.play(FadeIn(heading), run_time=.58)
        self.at("aptitude test")
        self.play(FadeIn(aptitude), run_time=.65)

        self.at("chose pupils")
        stack = VGroup(*(plate(3.58, 3.12, (d, -.67 + d / 2), fill)
                         for d, fill in ((-.34, "#526276"), (.29, "#607187"), (0, PAPER))))
        self.play(FadeOut(aptitude), FadeOut(test), FadeOut(pupil), FadeOut(heading), run_time=.42)
        self.play(FadeIn(stack), FadeIn(schematic), run_time=.42)
        self.play(stack[0].animate.shift(RIGHT * .58), stack[1].animate.shift(LEFT * .52), run_time=.93)
        self.play(stack[0].animate.shift(LEFT * .43), stack[1].animate.shift(RIGHT * .35), run_time=.52)
        self.at("they told teachers")
        self.play(FadeOut(full_teacher), FadeIn(teacher), blank.animate.move_to(pos(.32, 1.65)), run_time=.75)
        self.play(swap(blank, bloomer), run_time=.85)
        self.play(FadeOut(stack), run_time=.50)
        self.play(FadeIn(chosen, shift=RIGHT * .47), run_time=.75)
        self.play(FadeIn(control, shift=LEFT * .48), run_time=.83)

        self.at("eight months later")
        months = label("Eight months later", (-3.90, 2.79), 37, BLUE)
        self.play(FadeIn(months), run_time=.80)
        self.at("researchers retested")
        copy = test_sheet(None, (-3.90, .61))
        self.play(fold_in(copy, 1, 1.10))
        self.play(FadeOut(copy), FadeIn(retest), run_time=.45)
        self.at("their unlabeled classmates")
        self.play(FadeOut(months), run_time=.65)
        self.finish()


def gain_world():
    ledger_paper = plate(12.10, 4.63, (0, -.43), PAPER)
    panels = TwoPanel("Labeled pupils", "Unlabeled controls", colors=(EVIDENCE, EVIDENCE),
                      top=1.53, bottom=-2.47, gap=.46, width=11.46, size=35)
    for frame in (panels.left_frame, panels.right_frame):
        frame.set_fill("#566A81", opacity=1)
    badge = tag("Likely bloomer", (-2.98, .14))
    arrows = VGroup(*(Arrow(pos(x, -1.91), pos(x, -.67), buff=0, color=EVIDENCE,
                            stroke_width=5, max_tip_length_to_length_ratio=.28) for x in (-2.98, 2.98)))
    words = question_card(QUESTION, y=2.73, size=43, max_w=11.6).move_to(pos(0, 2.73))
    question = VGroup(plate(10.44, 1.08, (0, 2.73), "#503E26"), words)
    return ledger_paper, panels, badge, arrows, question


class S05Predict(SpokenScene):
    def construct(self):
        teacher, control, chosen, retest, bloomer, schematic = retest_world()
        paper, panels, badge, arrows, question = gain_world()
        paper.set_z_index(-2)
        panels.left_frame.set_fill(PAPER, opacity=1)
        panels.right_frame.set_fill(PAPER, opacity=1)
        self.add(table(), teacher, control, chosen, retest, bloomer, schematic)
        self.at("both groups gain")
        self.play(FadeOut(teacher), FadeOut(control), FadeOut(chosen), FadeOut(retest), FadeOut(bloomer),
                  FadeOut(schematic), fold_in(paper, duration=.66), run_time=.66)
        self.play(FadeIn(panels.left_frame), FadeIn(panels.right_frame), run_time=.75)
        self.play(GrowArrow(arrows[0]), GrowArrow(arrows[1]), run_time=.66)
        self.at("unlabeled pupils give")
        self.play(FadeIn(panels.left_head), FadeIn(badge), run_time=.77)
        self.at("comparison group called")
        self.play(FadeIn(panels.right_head), panels.right_frame.animate.set_fill("#566A81"), run_time=1.86)
        self.at("the extra gain")
        self.play(panels.left_frame.animate.set_fill("#566A81"), run_time=1.35)
        self.at("which groups gain")
        self.play(FadeIn(question, shift=DOWN * .28), run_time=2.74, rate_func=linear)
        self.finish()


class S06PredictPause(NarratedScene):
    def construct(self):
        self.add(table(), *gain_world())
        self.wait(self.narration_s)


FORMULA_X = (-3.56, 0, 3.56)
IQ_GAINS = (12.22, 8.42)
IQ_GAP = round(IQ_GAINS[0] - IQ_GAINS[1], 2)


def equation_paper():
    return plate(12.10, 4.63, (0, -.43), PAPER)


def equation_world():
    paper = equation_paper()
    title = label("Mean IQ point gains", (0, 1.24), 43)
    heads = VGroup(label("Labeled pupils", (-3.56, .11), 29, AMBER, 3.3),
                   label("Unlabeled controls", (0, .11), 29, width=3.4))
    shell = VGroup(*(plate(2.96, 1.27, (x, -1.24), INK) for x in FORMULA_X))
    slots = VGroup(*(label(v, (x, -1.24), 40, color) for v, x, color in
                     zip(("Labeled", "control", "gap"), FORMULA_X, (AMBER, EVIDENCE, EVIDENCE))))
    signs = VGroup(M("−", 45).move_to(pos(-1.78, -1.24)), M("=", 45).move_to(pos(1.78, -1.24)))
    values = VGroup(*(M(f"{v:.2f}", 60, col).move_to(pos(x, -1.24))
                      for x, v, col in zip(FORMULA_X, (*IQ_GAINS, IQ_GAP), (AMBER, EVIDENCE, EVIDENCE))))
    return paper, title, heads, shell, signs, slots, values


GAP_FACE = "#42627A"


class S07Compute(SpokenScene):
    def construct(self):
        _, panels, badge, arrows, question = gain_world()
        paper, title, heads, shell, signs, slots, values = equation_world()
        self.add(table(), paper, panels, badge, arrows, question)
        self.at("subtract the control")
        self.play(FadeOut(question, shift=DOWN * .24), FadeOut(panels), FadeOut(badge), FadeOut(arrows), run_time=.37)
        self.play(FadeIn(shell), FadeIn(heads), run_time=.42)
        self.play(FadeIn(slots), FadeIn(signs), run_time=1.25)
        self.at("on average")
        self.play(FadeIn(title), run_time=1.45)
        self.at("12 .22")
        self.play(swap(slots[0], values[0], 1.10))
        self.at("the controls gained")
        self.play(shell[1].animate.set_fill("#19293A"), run_time=.56)
        self.at("8 .42")
        self.play(swap(slots[1], values[1], 1.04))
        self.play(shell[1].animate.set_fill(INK), run_time=.66)
        self.at("the difference was")
        self.play(shell[2].animate.set_fill("#283D50"), run_time=.58)
        self.at("3 .80")
        self.play(swap(slots[2], values[2], 1.62), shell[2].animate.set_fill(GAP_FACE), run_time=1.62)
        self.finish()


def grade_world():
    paper = equation_paper()
    tab = plate(2.75, .85, (4.08, .98), INK)
    gap = M(f"{IQ_GAP:.2f}", 44).move_to(tab)
    title = label("Oak School by grade", (-2.98, 1.22), 41, width=5.15)
    strips = VGroup(*(plate(6.90, 1.12, (-1.90, y), "#283648") for y in (.10, -1.48)))
    ledger = Ledger([("Grade 1", "7 labeled", EVIDENCE), ("Grade 2", "12 labeled", EVIDENCE)],
                    top_left=(-4.98, .10), row_h=1.58, key_w=2.10, width=4.68, size=33)
    for row in ledger.rows:
        row[1].set_color(AMBER)
    return paper, tab, gap, title, strips, ledger


class S08ReadGradeRows(NarratedScene):
    def construct(self):
        paper, title, heads, shell, signs, _, values = equation_world()
        _, tab, gap, grades, strips, ledger = grade_world()
        shell[2].set_fill(GAP_FACE)
        self.add(table(), paper, title, heads, shell, signs, values)
        self.wait(1.94)
        self.play(FadeOut(title), FadeOut(heads), FadeOut(signs), FadeOut(values[0]),
                  FadeOut(values[1]), FadeOut(shell[0]), FadeOut(shell[1]), run_time=.86)
        self.play(Transform(shell[2], tab, replace_mobject_with_target_in_scene=True),
                  values[2].animate.move_to(gap).scale(.73), run_time=1.46)
        self.remove(values[2])
        self.add(gap)
        self.play(fold_in(grades, duration=.84), run_time=.84)
        self.play(FadeIn(strips[0], shift=DOWN * .52), run_time=1.25)
        self.play(FadeIn(ledger.rows[0][0], shift=RIGHT * .14), run_time=.73)
        self.wait(.60)


def earlier_world():
    return (
        person("Pupil", -4.67, -.23), person("Teacher", 4.67, -.23),
        test_sheet("Earlier work", (0, -.23)), tag("Expectation", (3.65, 2.68)),
    )


class S09OakScope(SpokenScene):
    def construct(self):
        paper, tab, gap, title, strips, ledger = grade_world()
        gap_heading = label("IQ gap", (.57, 1.13), 31)
        # Oak School Table 1 differences in mean IQ gain (labeled minus control).
        grade_gaps = VGroup(M("+15.4", 33).move_to(pos(.57, .10)),
                            M("+9.5", 33).move_to(pos(.57, -1.48)))
        brace = route([(1.77, .10), (2.15, .10), (2.15, -1.48), (1.77, -1.48)], EVIDENCE, 3)
        stem = line((2.15, -.69), (2.65, -.69))
        contribution = label("Most of\nthe gap", (4.08, -.69), 32, width=2.65)
        self.add(table(), paper, tab, gap, title, strips[0], ledger.rows[0][0])
        self.at("open the grade rows")
        self.play(FadeIn(strips[1], shift=DOWN * .55), run_time=1.63)
        self.at("overall gap looks")
        self.play(FadeIn(ledger.rows[1][0], shift=RIGHT * .14), run_time=1.32)
        self.at("seven labeled pupils")
        self.play(FadeIn(ledger.rows[0][1]), FadeIn(gap_heading), FadeIn(grade_gaps[0]),
                  strips[0].animate.set_fill("#625134"), run_time=1.)
        self.at("and 12")
        self.play(FadeIn(ledger.rows[1][1]), FadeIn(grade_gaps[1]),
                  strips[1].animate.set_fill("#625134"), run_time=1.1)
        self.at("accounted for most")
        self.play(Create(brace), run_time=.65)
        self.play(Create(stem), FadeIn(contribution), tab.animate.set_fill(GAP_FACE), run_time=.83)
        self.at("later studies")
        self.play(FadeOut(VGroup(tab, gap, title, strips, *ledger.rows, gap_heading, grade_gaps,
                                 brace, stem, contribution), shift=LEFT * .20), run_time=.64)
        oak = label("Oak School IQ", (0, 1.02), 40, width=6.5)
        card = plate(8.90, 2.18, (0, -.85), INK)
        status = label("Replication varied", (0, -.85), 53, width=8.4)
        self.play(fold_in(card, duration=.66), FadeIn(oak), run_time=.66)
        self.at("consistently reproduce")
        self.play(FadeIn(status), card.animate.set_fill("#222E42"), run_time=1.44)
        self.at("in classrooms")
        pupil, teacher, work, expectation = earlier_world()
        self.play(FadeOut(oak), FadeOut(card), FadeOut(status), run_time=.41)
        turn(self, paper, work, .86, axis=1)
        self.play(FadeIn(pupil), FadeIn(teacher), run_time=.51)
        self.at("expectations mostly")
        self.play(FadeIn(expectation, shift=LEFT * .56), run_time=1.44)
        self.at("teachers read earlier")
        self.play(work[0].animate.set_fill("#536378"), run_time=1.16)
        self.play(work[0].animate.set_fill(PAPER), run_time=.95)
        self.finish()


def verbal_page():
    return test_sheet("Test sheet", (1.14, -.30), score=True)


def worry_world(proposed=False):
    pupil = person("Pupil", -4.67, -.23)
    sheet = verbal_page()
    if proposed:
        sheet[2].set_opacity(0)
    group = tag("Group stereotype", (-3.72, 2.68), w=3.69)
    xy = (1.28, -.25) if proposed else (-1.82, -.65)
    strip = boxed_label("Worry · Proposed" if proposed else "Worry", MAGENTA, size=33,
                        pad=.29 if proposed else .20)
    strip.box.set_fill("#3A2536", opacity=1)
    strip.move_to(pos(*xy))
    return pupil, sheet, group, strip


class S10Threat(SpokenScene):
    def construct(self):
        pupil, teacher, work, expectation = earlier_world()
        _, test, group, worry = worry_world()
        self.add(table(), pupil, teacher, work, expectation)
        self.at("labels can shift")
        self.play(FadeOut(teacher), FadeOut(expectation), run_time=.82)
        self.at("through change treatment")
        turn(self, work, test, 1.30, axis=1)
        self.at("a student's worry")
        self.play(fold_in(worry, duration=1.19))
        self.at("on a test")
        self.play(fold_in(group, duration=1.22))
        self.at("you might worry")
        self.play(worry.box.animate.set_fill("#67415F"), run_time=1.91)
        self.at("negative belief")
        self.play(Indicate(group[0], color=AMBER, scale_factor=1.0), run_time=1.37)
        self.at("that's stereotype threat")
        term = label("Stereotype threat", (3.98, 2.01), 35, MAGENTA, 4.6)
        self.play(FadeIn(term), run_time=.84)
        self.at("researchers proposed")
        _, _, _, proposed = worry_world(proposed=True)
        self.play(FadeOut(worry), run_time=.40)
        self.play(FadeOut(test[2]), test[0].animate.set_fill("#2D3948"), run_time=.94)
        self.play(FadeIn(proposed, shift=RIGHT * 1.15), run_time=1.74)
        self.at("harder to hold")
        self.play(FadeOut(term), test[0].animate.set_fill(PAPER), run_time=1.55)
        self.finish()


ABILITY = "Measures intellectual\nability"
PROBLEM = "Problem solving"
STANFORD = "Stanford verbal test"
DUTCH = "Dutch high school math"


def blue_cover(words, xy, w=4.82, h=3.63, size=40):
    x, y = xy
    return VGroup(
        plate(w, h, xy, CONTEXT),
        line((x - w / 2 + .26, y - h / 2 + .23), (x - w / 2 + .26, y + h / 2 - .23), BLUE, 2.8),
        label(words, (x + .10, y), size, BLUE, w - .85),
    )


def verbal_world(framing=ABILITY):
    page = test_sheet("Hard verbal items", (-3.75, -.15), score=False)
    flap = blue_cover(framing, (.48, -.15), w=4.35, h=3.83, size=37)
    result = plate(3.31, 3.83, (4.76, -.15), "#536680" if framing == PROBLEM else PAPER)
    return page, flap, result


def verbal_answer(words):
    return label(words, (4.76, -.15), 35, width=2.90)


class S11SetVerbalComparison(NarratedScene):
    def construct(self):
        pupil, test, group, proposed = worry_world(proposed=True)
        page, cover, result = verbal_world()
        self.add(table(), pupil, test, group, proposed)
        self.play(FadeOut(proposed, shift=DOWN * .27), FadeOut(group), run_time=.79)
        self.play(FadeOut(pupil), run_time=.40)
        turn(self, test, page, 1.31)
        self.play(fold_in(cover, duration=1.38))
        self.play(fold_in(result, axis=1, duration=.89))
        self.wait(.17)


class S12VerbalResult(SpokenScene):
    def construct(self):
        page, cover, result = verbal_world()
        self.add(table(), page, cover, result)
        self.at("stanford undergraduates")
        study = label("Stanford undergraduates", (0, 2.72), 43, BLUE, 11.3)
        self.play(FadeIn(study), run_time=.95)
        self.at("same hard verbal")
        emphasis = Underline(page[-1], buff=.13, color=EVIDENCE, stroke_width=2)
        self.play(Create(emphasis), page[0].animate.set_fill("#4D5F76"), run_time=1.48)
        self.at("researchers accounted")
        sat = label("Prior SAT scores\naccounted for", (.58, -.15), 35, BLUE, 3.50)
        self.play(swap(cover[2], sat, 1.20), FadeOut(emphasis),
                  cover[0].animate.set_fill("#285A71"), run_time=1.20)
        self.at("earlier s a t")
        ability = label(ABILITY, (.58, -.15), 37, BLUE, 3.50)
        self.play(swap(sat, ability, 1.32), cover[0].animate.set_fill(CONTEXT),
                  page[0].animate.set_fill(PAPER), run_time=1.32)
        self.at("black students scored")
        lower = verbal_answer("Black students\nscored lower")
        self.play(FadeIn(lower, shift=UP * .23), result.animate.set_fill("#536680"), run_time=1.26)
        self.at("test measured ability")
        self.play(cover[0].animate.set_fill("#285A71"), run_time=1.13)
        self.at("when it was presented")
        self.play(FadeOut(lower), FadeOut(ability), result.animate.set_fill(PAPER), run_time=.44)
        old_flap = VGroup(cover[0], cover[1])
        _, problem, _ = verbal_world(PROBLEM)
        turn(self, old_flap, problem, 1.22)
        self.at("their scores matched")
        self.play(FadeIn(verbal_answer("Scores\nmatched"), shift=UP * .20),
                  result.animate.set_fill("#536680"), run_time=.77)
        self.finish()


def published_world():
    x, y = -2.89, -.14
    papers = VGroup(
        plate(5.35, 3.79, (x + .36, y - .34), "#5B697A"),
        plate(5.35, 3.79, (x + .17, y - .17), "#47576B"),
        plate(5.35, 3.79, (x, y), PAPER),
    )
    papers.set_z_index(2)
    heading = label("Published studies", (x, .97), 40, width=4.75).set_z_index(3)
    result = label("Small average\ndisadvantage", (x, -.55), 39, width=4.73).set_z_index(3)
    unpublished = plate(5.10, 3.25, (3.22, -.14), "#31434B").set_z_index(1)
    outline = DashedVMobject(unpublished.copy().set_stroke("#93A8B3", width=2.2).set_fill(opacity=0),
                            num_dashes=34).set_z_index(2)
    uncertain = label("Unpublished?", (3.22, -.14), 43, "#BAC8CF", width=4.58).set_z_index(2)
    schematic = scope_tag("Schematic", size=28, color=EVIDENCE).move_to(pos(5.40, -2.83))
    return papers, heading, result, unpublished, outline, uncertain, schematic


class S13Publication(SpokenScene):
    def construct(self):
        page, cover, result = verbal_world(PROBLEM)
        answer = verbal_answer("Scores\nmatched")
        study = label("Stanford undergraduates", (0, 2.72), 43, BLUE, 11.3)
        papers, heading, disadvantage, unpublished, outline, uncertain, schematic = published_world()
        self.add(table(), page, cover, result, answer, study)
        self.at("hold up with other")
        self.play(FadeOut(study), FadeOut(answer), FadeOut(cover), FadeOut(page), run_time=.42)
        self.play(Transform(result, papers[2], replace_mobject_with_target_in_scene=True), run_time=1.12)
        self.at("review pooled studies")
        self.play(LaggedStart(FadeIn(papers[0], shift=UP * .31), FadeIn(papers[1], shift=UP * .27),
                              lag_ratio=.46), FadeIn(heading), FadeIn(schematic), run_time=1.46)
        self.bring_to_front(papers[2])
        self.at("math science and spatial")
        tasks = label("Math, science and spatial tests", (0, 2.73), 38, BLUE, 11.3)
        self.play(FadeIn(tasks, shift=UP * .19), run_time=1.53)
        self.at("small average disadvantage")
        self.play(FadeIn(disadvantage), run_time=1.27)
        self.at("under threat")
        self.play(FadeOut(tasks), run_time=.65)
        self.at("more likely to get published")
        self.play(FadeIn(unpublished, shift=RIGHT * 1.30), FadeIn(outline, shift=RIGHT * 1.30), run_time=.90)
        self.play(FadeIn(uncertain), run_time=.64)
        self.at("could distort the average")
        self.play(papers[2].animate.set_fill(GAP_FACE), run_time=1.06)
        self.finish()


def dutch_world():
    return (
        blue_cover("Dutch high\nschool math", (-2.66, -.05), w=6.12, h=4.39, size=47),
        plate(4.94, 3.59, (3.12, -.05), PAPER),
    )


class S14ChangeTest(NarratedScene):
    def construct(self):
        papers, heading, disadvantage, unpublished, outline, uncertain, schematic = published_world()
        cover, slip = dutch_world()
        papers[2].set_fill(GAP_FACE)
        self.add(table(), papers, heading, disadvantage, unpublished, outline, uncertain, schematic)
        self.play(FadeOut(heading), FadeOut(disadvantage), FadeOut(outline), FadeOut(uncertain),
                  FadeOut(schematic), run_time=.61)
        self.play(FadeOut(papers, shift=DOWN * .29), run_time=1.05)
        self.play(Transform(unpublished, slip, replace_mobject_with_target_in_scene=True), run_time=1.02)
        self.play(fold_in(cover, duration=1.79))
        self.wait(.43)


def dutch_result():
    return label("No overall effect", (3.12, -.05), 48, width=4.46)


DUTCH_RESULT_FACE = "#536680"


class S15DutchResult(SpokenScene):
    def construct(self):
        cover, slip = dutch_world()
        self.add(table(), cover, slip)
        plan = boxed_label("Plan reviewed in advance", BLUE, size=36, pad=.28)
        plan.box.set_fill(CONTEXT, opacity=1)
        plan.move_to(pos(-2.62, 2.82))
        tab = boxed_label("Publication agreed in advance", EVIDENCE, size=32, box=(6.40, .70), pad=.15)
        tab.box.set_fill(INK, opacity=1)
        tab.move_to(pos(1.96, -2.73))
        self.at("a dutch high school")
        self.play(fold_in(plan, duration=2.1))
        self.at("before collecting data")
        self.play(plan.box.animate.set_fill("#244957"), run_time=1.48)
        self.at("the journal agreed")
        self.play(fold_in(tab, 1, 2.05))
        self.at("followed the plan")
        self.play(tab.box.animate.set_fill("#354C60"), run_time=1.28)
        self.at("quality checks")
        self.play(FadeOut(tab), FadeOut(plan, shift=DOWN * .16), run_time=.97)
        self.at("study found")
        face = plate(4.94, 3.59, (3.12, -.05), PAPER)
        turn(self, slip, face, .85, axis=1)
        self.at("no overall effect")
        self.play(FadeIn(dutch_result()), face.animate.set_fill(DUTCH_RESULT_FACE), run_time=1.37)
        self.at("on girls' math")
        self.play(cover[0].animate.set_fill("#285A71"), run_time=1.55)
        self.finish()


def closing_world():
    x_left, x_right = -3.10, 3.10
    results = VGroup(*(plate(5.52, 1.98, (x, -2.04), PAPER) for x in (x_left, x_right)))
    panels = TwoPanel(STANFORD, DUTCH, colors=(BLUE, BLUE), width=12.10, gap=.30,
                      top=2.45, bottom=-.81, size=36)
    covers = VGroup(*(plate(5.90, 3.26, (x, .82), CONTEXT) for x in (x_left, x_right)))
    heads = VGroup(panels.left_head, panels.right_head)
    results_text = VGroup(label("Scores depended on framing", (x_left, -2.13), 32, width=5.10),
                          label("No overall effect", (x_right, -2.13), 37, width=5.05))
    badge = tag("Group stereotype", (3.10, 2.98), w=3.80)
    return results, covers, heads, results_text, badge


class S15bCarryTheResult(NarratedScene):
    def construct(self):
        dutch, slip = dutch_world()
        answer = dutch_result()
        slip.set_fill(DUTCH_RESULT_FACE)
        dutch[0].set_fill("#285A71")
        results, covers, heads, texts, badge = closing_world()
        self.add(table(), dutch, slip, answer)
        self.play(FadeOut(answer), FadeOut(dutch[2]), FadeOut(dutch[1]), run_time=.63)
        self.play(FadeIn(badge), Transform(dutch[0], covers[1], replace_mobject_with_target_in_scene=True),
                  Transform(slip, results[1], replace_mobject_with_target_in_scene=True), run_time=1.50)
        self.play(FadeIn(heads[1]), run_time=.81)
        self.play(fold_in(covers[0], duration=1.04))
        self.play(FadeIn(heads[0]), run_time=.77)
        self.play(FadeIn(results[0], shift=UP * .54), FadeIn(texts[1]), run_time=.90)
        self.play(FadeIn(texts[0]), run_time=.66)
        self.wait(.52)


class S16Scope(SpokenScene):
    def construct(self):
        results, covers, heads, texts, badge = closing_world()
        self.add(table(), results, covers, heads, texts, badge)
        self.at("a label can sometimes")
        self.play(VGroup(results, texts).animate.shift(DOWN * .34), run_time=1.75)
        self.at("before applying a finding")
        self.play(FadeOut(badge, shift=UP * .20), run_time=1.00)
        self.at("check the students")
        pupils = VGroup(label("Stanford undergraduates", (-3.10, 1.17), 31, width=5.36),
                        label("Dutch high school students", (3.10, 1.17), 31, width=5.36))
        self.play(FadeIn(pupils), run_time=.68)
        self.at("the task")
        tasks = VGroup(label("Hard verbal items", (-3.10, .37), 32, width=5.36),
                       label("Math test", (3.10, .37), 32, width=5.36))
        self.play(FadeIn(tasks), run_time=.64)
        self.at("how the test was")
        ability = label("Measures intellectual ability", (-3.10, -.34), 29, BLUE, 5.46)
        problem = label("Problem solving", (-3.10, -.34), 29, BLUE, 5.46)
        self.play(FadeIn(ability), run_time=.47)
        self.play(swap(ability, problem, .67))
        self.play(results[1].animate.set_fill("#536680"), run_time=.85)
        self.finish()


class S17End(EndCard):
    LINE = "Labels can sometimes shift performance. Test how far the effect reaches."
