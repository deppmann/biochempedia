"""Testing Imitation and Drawing the Line.

BLUE: models. TEAL: learners and stored behavior. GOLD: copied actions and
scoring time. GREEN: quiet play and fair tests. CORAL: rough models and the
limits of the evidence. GREY: neutral furniture and no-model controls.
"""

import importlib.util

from bp_parts import *
from bp_style import EndCard


_reference = importlib.util.spec_from_file_location(
    "watching_chapter_one", Path(__file__).resolve().parents[1] / "scenes.py",
)
chapter_one = importlib.util.module_from_spec(_reference)
_reference.loader.exec_module(chapter_one)

CORAL = chapter_one.CORAL
DECK, TABLETOP, RAIL = chapter_one.DECK, chapter_one.TABLETOP, chapter_one.RAIL
pt, panel, segment = chapter_one.pt, chapter_one.panel, chapter_one.segment
bridge, figure, marks = chapter_one.bridge, chapter_one.figure, chapter_one.marks

CONDITIONS = ("aggressive model", "quiet model", "control: no model")
CONDITION_COLORS = (CORAL, GREEN, GREY)
TOY_COLOR = GREY
BLOCK_S = 5
VISIT_MIN = 20
VISIT_S = VISIT_MIN * 60
BLOCKS = VISIT_S // BLOCK_S
BLOCKS_PER_ROW = 12


def label(content, x, y, size=34, color=TEXT):
    return T(content, size, color, weight=MEDIUM).move_to(pt(x, y))


def schematic():
    return scope_tag(size=28, color=TEXT).move_to(pt(5.63, -3.38))


def checkmark(x, y, scale=1, color=GREEN):
    tick = VMobject(color=color, stroke_width=8).set_points_as_corners(
        [pt(-0.32, -0.01), pt(-0.10, -0.23), pt(0.34, 0.27)]
    )
    return tick.set_cap_style(CapStyleType.ROUND).scale(scale).move_to(pt(x, y))


def checklist(x, y, scale=1):
    page = panel(0, 0, 1.22, 1.48, GREEN, 0.17)
    rows = VGroup()
    for yy in (0.40, 0, -0.40):
        rows.add(Square(side_length=0.20, color=GREEN, stroke_width=2).move_to(pt(-0.32, yy)),
                 segment(pt(-0.10, yy), pt(0.36, yy), GREEN, 3))
    return VGroup(page, rows).scale(scale).move_to(pt(x, y))


def speech(x, y, face):
    shell = panel(x, y, 1.72, 0.94, GOLD, 0.28, radius=0.27)
    tail = Polygon(pt(x - face * 0.76, y - 0.24), pt(x - face * 1.03, y - 0.53),
                   pt(x - face * 0.45, y - 0.43), stroke_width=0,
                   fill_color=GOLD, fill_opacity=0.65)
    return VGroup(tail, shell, marks(x, y - 0.29))


def lunch_scene():
    people = VGroup(figure(-4.50, TEAL, scale=1.15), figure(4.50, TEAL, face=-1, scale=1.15))
    bubbles = VGroup(speech(-2.35, 1.38, 1), speech(2.35, 1.38, -1))
    source = figure(0, GREY, scale=0.87, base=-0.70).set_opacity(0.37)
    paths = VGroup(*(
        ArcBetweenPoints(pt(0.31 * direction, 1.62), pt(2.03 * direction, 2.06),
                         angle=-direction * 0.55, color=GREY, stroke_width=3)
        for direction in (-1, 1)
    )).set_stroke(opacity=0.68)
    return bridge(), people, bubbles, source, paths


def room():
    """The lab and playroom share the same stage and tabletop landmarks."""
    return VGroup(
        panel(0, 0.21, 12.55, 5.40, DECK, 1, stroke=0, radius=0.23),
        bridge(),
    )


def doll(x, y, scale=1):
    """A broad inflatable base distinguishes the toy from the people."""
    belly = Ellipse(width=1.38, height=1.76, color=TOY_COLOR, stroke_width=3,
                    fill_color=TOY_COLOR, fill_opacity=0.43).move_to(pt(0, 0.89))
    base = Ellipse(width=1.48, height=0.33, fill_color=TOY_COLOR,
                   fill_opacity=0.80, stroke_width=0).move_to(pt(0, 0.16))
    head = Circle(radius=0.40, color=TOY_COLOR, stroke_width=2.6,
                  fill_color=TOY_COLOR, fill_opacity=0.63).move_to(pt(0, 1.96))
    eyes = VGroup(*(Dot(pt(dx, 2.02), radius=0.04, color=BG) for dx in (-0.12, 0.12)))
    grin = ArcBetweenPoints(pt(-0.13, 1.89), pt(0.13, 1.89), angle=0.95, color=BG, stroke_width=2)
    return VGroup(base, belly, head, eyes, grin).scale(scale, about_point=ORIGIN).shift(pt(x, y))


def play_blocks(x, y, width=11, height=0.42, rows=1, pitch=0.13):
    """Each cell is one equal interval. A single row shows the start of the visit."""
    gap = 0.11
    cell_width = (width - gap * (BLOCKS_PER_ROW - 1)) / BLOCKS_PER_ROW
    return VGroup(*(
        VGroup(*(panel(x - width / 2 + cell_width / 2 + j * (gap + cell_width),
                       y - i * pitch, cell_width, height, GOLD, 0.36,
                       stroke=1.4, radius=min(0.055, height * 0.23))
                 for j in range(BLOCKS_PER_ROW)))
        for i in range(rows)
    ))


def fill_blocks(blocks, indices=None, duration=2.0):
    row = blocks[0]
    selected = list(row) if indices is None else [row[i] for i in indices]
    return LaggedStart(*(cell.animate.set_fill(GOLD, opacity=0.88) for cell in selected),
                       lag_ratio=0.34, run_time=duration)


def block_detail():
    cell = panel(4.82, 1.42, 2.03, 1.16, GOLD, 0.20)
    return VGroup(cell, label("5 s", 4.82, 1.42, 40, GOLD))


def toy_blocks(x, y, scale=1):
    toys = VGroup(panel(-0.32, 0.02, 0.65, 0.56, GREY, 0.73, radius=0.10),
                  panel(0.39, 0.08, 0.50, 0.65, TEAL, 0.66, radius=0.09),
                  Circle(radius=0.27, color=BLUE, fill_color=BLUE, fill_opacity=0.48)
                  .move_to(pt(0.02, 0.63)))
    return toys.scale(scale).move_to(pt(x, y))


def playroom():
    toy = doll(-2.63, -0.70, 1.34)
    mallet = VGroup(segment(pt(-0.42, -0.59), pt(0.06, 0.15), GREY, 11),
                    panel(0.14, 0.28, 1.02, 0.42, GREY, 0.71, radius=0.11))
    mallet.move_to(pt(0.55, 0.21))
    props = VGroup(mallet, toy_blocks(3.54, 0.21, 1.34))
    duration = label(f"{VISIT_MIN} min playroom visit", 0, -2.86, 30, GOLD)
    return toy, props, play_blocks(0, -1.76), duration


def study_setup():
    child = figure(-4.22, TEAL, scale=1.03, base=-0.71)
    adult = figure(0.63, BLUE, scale=1.19, base=-0.72)
    return child, adult, doll(4.45, -0.72, 1.15)


def group_cards():
    cards = TwoPanel("24 roughest: rough model", "24 calmest: no model",
                     colors=(CORAL, GREY), top=2.33, bottom=-1.40, width=12.1, size=31)
    for frame, color in zip((cards.left_frame, cards.right_frame), (CORAL, GREY)):
        frame.set_fill(color, opacity=0.12)
    cards.left_head.set_color(TEXT)
    cards.right_head.set_color(TEXT)
    children = VGroup(
        figure(cards.area("left")[0][0], TEAL, scale=0.86, base=-1.20),
        figure(cards.area("right")[0][0], TEAL, face=-1, scale=0.86, base=-1.20),
    )
    return label("Suppose", 0, 3.26, 36, GOLD), cards, children


def prediction():
    question = question_card("Proves watching caused it?", y=-1.93, size=39, color=TEXT)
    question.set_x(0)
    options = VGroup()
    for x, word in ((-1.41, "yes"), (1.41, "no")):
        box = Square(side_length=0.36, color=GREY, stroke_width=2.6).move_to(pt(x - 0.36, -2.80))
        text = T(word, 31, TEXT).next_to(box, RIGHT, buff=0.20)
        back = panel(x, -2.80, 2.62, 0.85, BG, 1, stroke=0, radius=0.18)
        options.add(VGroup(back, box, text))
    backdrop = panel(0, -2.42, 7.63, 1.87, TABLETOP, 1, stroke=0)
    return VGroup(backdrop, question), options


def predict_picture():
    return room(), *group_cards(), *prediction(), schematic()


def trays():
    xs = (-4.14, 0, 4.14)
    wells = VGroup(*(panel(x, -0.37, 3.6, 2.96, col, 0.16, radius=0.22)
                    for x, col in zip(xs, CONDITION_COLORS)))
    heads = VGroup(*(label(name, x, 0.61, 30, TEXT) for x, name in zip(xs, CONDITIONS)))
    counts = VGroup(*(M("24", 68, TEXT).move_to(pt(x, -0.61)) for x in xs))
    return wells, heads, counts


def tracks():
    rows = VGroup()
    for name, color, y in zip(CONDITIONS, CONDITION_COLORS, (1.99, 0.54, -0.91)):
        title = f"{name}: 10 min" if color != GREY else name
        track = panel(-1.58, y, 8.10, 0.98, color, 0.16)
        text = label(title, -1.58, y, 32)
        rows.add(VGroup(track, text))
    return rows


def evidence_caption():
    plate = panel(0, -3.02, 8.00, 0.73, CORAL, 0.33, radius=0.14)
    text = caption("Only what was measured", 32, TEXT, y=-3.02).set_x(0)
    return VGroup(plate, text)


def school(x, y, scale=1):
    walls = panel(0, -0.10, 1.37, 0.94, GREY, 0.20, radius=0.06)
    roof = VMobject(color=GREY, stroke_width=3).set_points_as_corners(
        [pt(-0.79, 0.40), pt(0, 0.92), pt(0.79, 0.40)]
    )
    windows = VGroup(*(panel(dx, 0.07, 0.28, 0.26, GREY, 0.26, stroke=2, radius=0.02)
                       for dx in (-0.43, 0.43)))
    door = panel(0, -0.34, 0.26, 0.43, GREY, 0.37, stroke=2, radius=0.02)
    return VGroup(walls, roof, windows, door).scale(scale, about_point=ORIGIN).shift(pt(x, y))


def evidence():
    focus = panel(-3.16, 0.31, 5.58, 4.39, GOLD, 0.12)
    visit = play_blocks(-3.16, -0.55, width=4.59, height=0.61)
    line = segment(pt(0, -1.76), pt(0, 2.50), CORAL, 9)
    measured = label("Lab toy imitation", -3.16, 1.72, 34)
    limit = label("Where evidence stops", 0, -2.78, 34, CORAL)
    return focus, visit, line, measured, limit


def schools():
    outlines = VGroup(school(1.56, 0.16, 0.94), school(3.27, -0.43, 1.12), school(5.19, 0.27, 1.0))
    return outlines, label("Other schools", 3.37, 1.74, 34)


class S00LinkAndHook(SpokenScene):
    def construct(self):
        table, people, bubbles, source, paths = lunch_scene()
        question = question_card("Who heard it where?", y=3.13, size=50, color=TEXT).set_x(0)
        self.add(table, people, bubbles, question, schematic())
        self.at("store a behavior")
        memory = chapter_one.memory(0, 1.25, scale=1.66, stored=False)
        stored = marks(0, 0.80, scale=1.66)
        self.play(GrowFromCenter(memory), run_time=0.62)
        self.play(LaggedStart(*(GrowFromEdge(bar, DOWN) for bar in stored), lag_ratio=0.42),
                  memory.animate.set_fill(TEAL, opacity=0.59), run_time=2.52)
        self.at("shape copying")
        self.play(FadeOut(VGroup(memory, stored)), run_time=0.84)
        self.at("using the same catchphrase")
        self.play(LaggedStart(*(bubble[1].animate.set_fill(GOLD, opacity=0.62)
                                for bubble in bubbles), lag_ratio=0.47), run_time=1.42)
        self.play(LaggedStart(*(bubble[1].animate.set_fill(GOLD, opacity=0.28)
                                for bubble in bubbles), lag_ratio=0.47), run_time=0.83)
        self.at("did one copy")
        between = ArcBetweenPoints(pt(-1.44, 1.44), pt(1.44, 1.44), angle=-0.53,
                                   color=GOLD, stroke_width=24)
        self.play(ShowPassingFlash(between, time_width=0.57), run_time=1.45)
        self.at("did both hear")
        self.play(FadeOut(question), FadeIn(source), run_time=0.49)
        self.play(LaggedStart(*(Create(path) for path in paths), lag_ratio=0.18), run_time=1.06)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Learning by Watching Others"
    TITLE = "Testing Imitation and Drawing the Line"

    def construct(self):
        table, people, bubbles, source, paths = lunch_scene()
        title = fit_text(self.TITLE, max_w=11.5, size=53, min_size=40, font=TITLE_FONT)
        title.move_to(pt(0, 3.00))
        self.add(table, people, bubbles, source, paths, schematic(), title)
        signals = [ShowPassingFlash(path.copy().set_stroke(GOLD, width=7),
                                    time_width=0.38) for path in paths]
        self.play(LaggedStart(*signals, lag_ratio=0.19), run_time=self.narration_s)


class S02ControlledTest(SpokenScene):
    def construct(self):
        table, people, bubbles, source, paths = lunch_scene()
        self.add(table, people, bubbles, source, paths, schematic())
        self.at("does not prove copying")
        self.play(paths.animate.set_stroke(opacity=0.28), run_time=1.75)
        self.at("to test imitation")
        self.play(FadeOut(VGroup(people, bubbles, source, paths)), run_time=0.51)
        self.play(ReplacementTransform(table, room()), run_time=1.12)
        head = label("Lab observation room", 0, 3.26, 36)
        self.play(FadeIn(head), run_time=0.48)
        self.at("scientists compare groups")
        viewing = panel(-2.97, 0.62, 5.80, 3.75, BLUE, 0.10)
        control = panel(3.00, 0.36, 5.80, 4.26, GREY, 0.20, stroke=0)
        divider = panel(0, 0.62, 0.29, 3.77, RAIL, 1, stroke=0, radius=0.10)
        self.play(GrowFromCenter(viewing), GrowFromCenter(control), GrowFromCenter(divider), run_time=1.25)
        model = figure(-4.15, BLUE, scale=0.94, base=-0.70)
        watcher = figure(-1.86, TEAL, face=-1, scale=0.83, base=-0.70)
        self.at("one watches a model", lead=0.57)
        self.play(FadeIn(model), FadeIn(watcher), run_time=0.68)
        self.at("someone showing the action")
        self.play(GrowFromCenter(marks(-2.90, 1.69, scale=1.10)), run_time=1.55)
        self.at("the comparison group")
        others = VGroup(figure(2.10, TEAL, scale=0.94, base=-0.69),
                        figure(4.25, TEAL, face=-1, scale=0.94, base=-0.69))
        self.play(LaggedStart(*(FadeIn(child, shift=UP * 0.24) for child in others),
                              lag_ratio=0.38), run_time=1.42)
        self.at("the control group")
        self.play(FadeIn(label("Control group: no model", 3.0, -1.55, 30)), run_time=0.65)
        self.at("observers then score")
        blocks = play_blocks(-0.65, -2.16, width=9.9)
        self.play(FadeIn(blocks), run_time=0.55)
        self.at("equal timed blocks")
        self.play(fill_blocks(blocks, duration=1.34))
        self.at("fixed rules")
        self.play(FadeIn(checklist(-2.16, -3.03, 0.54)),
                  FadeIn(label("Fixed timed rules", 0, -3.03, 31, GREEN)), run_time=0.67)
        self.finish()


class S03BanduraSetup(SpokenScene):
    def construct(self):
        child, adult, toy = study_setup()
        self.add(room(), child, schematic())
        self.at("in 1961")
        date = label("1961", 0, 2.20, 52, GOLD)
        self.play(GrowFromCenter(date), run_time=1.19)
        self.at("albert bandura")
        credit = label("Albert Bandura and colleagues", 1.10, 1.33, 37)
        self.play(FadeIn(credit), run_time=1.30)
        self.at("tested imitation this way")
        self.play(FadeOut(VGroup(date, credit)), run_time=1.05)
        self.at("they tested 72")
        area = panel(-4.22, 0.55, 3.25, 3.02, TEAL, 0.30, stroke=0)
        child.set_z_index(1)
        count = label("72 children", -4.22, -1.69, 35, TEAL)
        self.play(GrowFromCenter(area), FadeIn(count), run_time=1.22)
        self.at("without rewarding")
        cup = chapter_one.trophy().scale(1.87).move_to(pt(-0.90, 0.91))
        cancel = segment(pt(-2.28, -0.21), pt(0.48, 2.03), CORAL, 11)
        prize_area = panel(-0.90, 0.91, 3.45, 2.65, CORAL, 0.31, stroke=0)
        self.play(GrowFromCenter(prize_area), FadeIn(cup), run_time=0.72)
        self.play(Create(cancel), run_time=0.55)
        self.play(FadeOut(VGroup(area, prize_area, cup, cancel)), run_time=0.79)
        self.at("could watching an adult")
        self.play(FadeIn(adult), run_time=0.63)
        self.at("rough toward an inflatable")
        self.play(FadeIn(toy, shift=UP * 0.28), run_time=0.86)
        self.at("bobo doll")
        toy_name = place_label(T("Bobo doll", 34, TEXT), toy, dirs=(DOWN,), buff=0.77)
        self.play(FadeIn(toy_name), run_time=0.54)
        self.at("copy those exact actions")
        trace = ArcBetweenPoints(pt(0.97, 2.26), pt(-3.70, 2.20), angle=0.43,
                                 color=GOLD, stroke_width=30)
        self.play(ShowPassingFlash(trace, time_width=0.48), run_time=1.74)
        self.finish()


class S04PredictMatching(SpokenScene):
    def construct(self):
        stage, heading, cards, children, question, options, tag = predict_picture()
        child, _, _ = study_setup()
        whole = VGroup(child, label("72 children", -4.22, -1.69, 35, TEAL))
        self.add(stage, whole, tag)
        self.at("researchers split")
        self.play(whole.animate.shift(RIGHT * 2.01), run_time=1.42)
        self.at("into groups")
        self.play(whole.animate.shift(RIGHT * 2.21), run_time=1.58)
        self.at("suppose they put")
        self.play(FadeOut(whole), FadeIn(heading), run_time=0.40)
        self.play(GrowFromCenter(cards.left_frame), FadeIn(children[0]), run_time=0.58)
        self.at("roughest children")
        self.play(FadeIn(cards.left_head), run_time=0.72)
        self.at("adult who acts rough")
        self.play(cards.left_frame.animate.set_fill(CORAL, opacity=0.24), run_time=1.10)
        self.at("the 24 -comest")
        self.play(GrowFromCenter(cards.right_frame), FadeIn(children[1]), run_time=0.77)
        self.at("go into the control")
        self.play(FadeIn(cards.right_head), run_time=0.68)
        self.at("if the rougher children")
        self.play(cards.left_frame.animate.set_fill(CORAL, opacity=0.12), run_time=1.25)
        self.at("does that prove")
        self.play(FadeIn(question), run_time=0.76)
        self.at("caused it", lead=-0.59)
        self.play(FadeIn(options), run_time=1.18, rate_func=linear)
        self.finish()


class S05PredictPause(Scene):
    def construct(self):
        from layout_check import Checker

        self.camera.background_color = BG
        self.add(*predict_picture())
        check = Checker(self)
        self.wait(float(os.environ["KX_DURATION"]))
        check.sample()
        check.flush()


class S06RevealMatchingAndIdea(SpokenScene):
    def construct(self):
        stage, heading, cards, children, question, options, tag = predict_picture()
        self.add(stage, heading, cards, children, question, options, tag)
        self.at("no because")
        answer = checkmark(*options[1][1].get_center()[:2], scale=0.44, color=CORAL)
        self.play(Create(answer), options[1][1].animate.set_stroke(CORAL),
                  options[1][0].animate.set_fill("#743B3C", 1),
                  cards.left_frame.animate.set_fill(CORAL, opacity=0.35), run_time=0.66)
        self.at("was already rougher")
        prematch = label("Already rougher", cards.area("left")[0][0], 1.37, 30)
        self.play(FadeIn(prematch), run_time=0.63)
        self.at("rated everyday roughness")
        self.play(FadeOut(VGroup(heading, cards, children, question, options, answer, prematch)), run_time=0.49)
        trio = VGroup(*(figure(x, TEAL, scale=0.54, base=1.18)
                        for x in (-1.39, 0, 1.39)))
        self.play(LaggedStart(*(FadeIn(child, shift=UP * 0.28) for child in trio),
                              lag_ratio=0.24), run_time=1.48)
        self.at("with similar scores")
        similar = label("Similar starting ratings", 0, 3.26, 34, TEAL)
        self.play(FadeIn(similar), run_time=0.59)
        wells, heads, counts = trays()
        self.play(LaggedStart(*(GrowFromCenter(well) for well in wells), lag_ratio=0.22), run_time=1.19)
        self.at("assigned one child")
        # Fix the seed so this example of random assignment is identical on re-render.
        order = np.random.default_rng(1961).permutation(len(wells))
        for child, index in zip(trio, order):
            point = wells[index].get_center() + DOWN * 0.20
            self.play(MoveAlongPath(child, ArcBetweenPoints(child.get_center(), point, angle=0.52)),
                      run_time=0.83)
        self.at("by chance")
        assignment = label("Assigned by chance", 0, 3.26, 34, TEAL)
        self.play(swap(similar, assignment), run_time=0.72)
        self.at("fair controlled tests")
        self.play(FadeOut(VGroup(trio, assignment)), run_time=0.42)
        self.play(LaggedStart(*(FadeIn(VGroup(head, count)) for head, count in zip(heads, counts)),
                              lag_ratio=0.28), run_time=2.15)
        self.at("evidence only covers")
        guard = evidence_caption()
        self.play(FadeIn(guard), run_time=1.13)
        self.finish()


class S07Procedure(SpokenScene):
    def construct(self):
        stage = room()
        wells, heads, counts = trays()
        guard = evidence_caption()
        self.add(stage, wells, heads, counts, guard, schematic())
        rows = tracks()
        self.at("in a 10")
        self.play(FadeOut(VGroup(heads, counts, guard)), run_time=0.46)
        self.play(FadeOut(wells), GrowFromCenter(rows[0][0]), run_time=0.66)
        self.play(FadeIn(rows[0][1]), run_time=0.53)
        self.at("watched an adult")
        rough_model = figure(3.46, BLUE, scale=0.74, base=0.26)
        arm, hand = rough_model[-2:]
        resting_arm = arm.copy()
        resting_hand = hand.get_center()
        shoulder = arm.get_start()
        arm.set_points_as_corners([shoulder, pt(3.60, 1.19), pt(3.82, 1.33)])
        hand.move_to(arm.get_end())
        rough_context = doll(5.06, 0.26, 0.91)
        self.play(FadeIn(VGroup(rough_model, rough_context)),
                  rows[0][0].animate.set_fill(CORAL, opacity=0.29), run_time=0.50)
        self.at("strike and shout")
        contact = pt(4.40, 1.12)
        self.play(arm.animate.set_points_as_corners([shoulder, pt(3.95, 1.10), contact]),
                  hand.animate.move_to(contact), run_time=0.34)
        self.at("shout at the doll")
        voice = VGroup(*(
            segment(pt(3.95, 1.65 + delta * 0.09), pt(4.55, 1.75 + delta * 0.29), CORAL, 4)
            for delta in (-1, 0, 1)
        ))
        self.play(Transform(arm, resting_arm), hand.animate.move_to(resting_hand),
                  LaggedStart(*(Create(ray) for ray in voice), lag_ratio=0.25), run_time=0.66)
        self.at("second watched quiet")
        self.play(FadeOut(VGroup(rough_model, rough_context, voice)),
                  GrowFromCenter(rows[1][0]), run_time=0.56)
        self.play(FadeIn(rows[1][1]), run_time=0.51)
        self.at("the control group")
        self.play(GrowFromCenter(rows[2][0]), run_time=0.53)
        self.play(FadeIn(rows[2][1]), run_time=0.47)
        gate = panel(4.62, 0.54, 0.87, 2.33, GREEN, 0.32)
        paths = VGroup(*(segment(pt(2.70, row.get_y()), pt(4.08, 0.54), col, 4)
                         for row, col in zip(rows, CONDITION_COLORS)))
        self.play(Create(gate), LaggedStart(*(Create(path) for path in paths), lag_ratio=0.12), run_time=1.05)
        self.at("an adult then set")
        self.play(FadeOut(VGroup(rows, paths, gate)), run_time=0.44)
        player = figure(-3.58, TEAL, scale=1.04, base=-0.70)
        toy = toy_blocks(1.56, 0.24, 1.17)
        self.play(FadeIn(player), FadeIn(toy, shift=LEFT * 0.86), run_time=0.82)
        self.play(toy.animate.shift(LEFT * 2.95), run_time=0.73)
        self.at("mildly frustrating")
        self.play(toy.animate.move_to(pt(5.35, 0.41)).set_opacity(0.39), run_time=1.87)
        self.at("each child spent")
        bobo, props, timeline, visit_duration = playroom()
        self.play(FadeOut(VGroup(player, toy)), run_time=0.40)
        self.play(FadeIn(VGroup(bobo, props)), run_time=0.48)
        self.play(FadeIn(timeline), FadeIn(visit_duration), run_time=0.30)
        self.play(fill_blocks(timeline, indices=(0, 1, 2), duration=0.86))
        self.finish()


class S08DataAndMath(SpokenScene):
    def construct(self):
        bobo, props, timeline, visit_duration = playroom()
        for cell in timeline[0][:3]:
            cell.set_fill(GOLD, opacity=0.88)
        self.add(room(), bobo, props, timeline, visit_duration, schematic())
        grid = play_blocks(0, 0.20, height=0.086, rows=BLOCKS // BLOCKS_PER_ROW)
        factors = VGroup(*(M(word, 45, GOLD if i % 2 == 0 else TEXT).move_to(pt(x, 1.72))
                           for i, (word, x) in enumerate(
                               (("20 min", -4.19), ("×", -2.66), ("60 s/min", -0.54),
                                ("=", 1.60), ("1,200 s", 3.82)))))
        self.at("20 minutes")
        self.play(FadeOut(VGroup(bobo, props, visit_duration)), run_time=0.43)
        self.play(ReplacementTransform(timeline, grid[0]), FadeIn(factors[0]), run_time=0.77)
        self.at("60 seconds")
        self.play(FadeIn(VGroup(*factors[1:3])), run_time=0.58)
        self.at("gives 1")
        self.play(FadeIn(VGroup(*factors[3:])),
                  LaggedStart(*(FadeIn(row) for row in grid[1:]), lag_ratio=0.12), run_time=1.65)
        self.at("divide the seconds")
        total = label("1,200 seconds", 0, 2.48, 36, GOLD)
        formula = label("Visit seconds ÷ block seconds", -0.63, 1.51, 36)
        self.play(swap(factors, total, run_time=0.72))
        self.play(FadeIn(formula), run_time=0.56)
        self.at("seconds per block")
        highlighted = grid[0][-1]
        sample = block_detail()
        self.play(highlighted.animate.set_fill(GOLD, opacity=1).set_stroke(TEXT, width=2.8),
                  TransformFromCopy(highlighted, sample[0]), run_time=1.29)
        quotient = VGroup(*(M(word, 42, GOLD if i % 2 == 0 else TEXT).move_to(pt(x, 0.83))
                            for i, (word, x) in enumerate(
                                (("1,200", -2.95), ("÷", -1.52), ("5", -0.62), ("=", 0.37), ("240", 1.77)))))
        self.at("1 ,200 divided")
        self.play(FadeIn(quotient[0]), run_time=0.58)
        self.at("by 5")
        self.play(FadeIn(VGroup(*quotient[1:3])), FadeIn(sample[1]), run_time=0.62)
        self.at("240 blocks")
        self.play(FadeIn(VGroup(*quotient[3:])), run_time=0.54)
        units = label("Blocks per child", 0, -2.89, 33, GOLD)
        self.play(FadeIn(units), run_time=0.67)
        self.at("observers checked")
        self.play(FadeOut(VGroup(total, formula, quotient, units)), run_time=0.45)
        self.play(GrowFromCenter(checklist(-3.80, 1.58, 1.16)), run_time=0.71)
        self.play(FadeIn(label("Copied action?", -0.65, 1.58, 34)),
                  fill_blocks(grid, indices=(1, 2, 3), duration=1.13))
        self.finish()


class S09BroaderPattern(SpokenScene):
    def construct(self):
        grid = play_blocks(0, 0.20, height=0.086, rows=BLOCKS // BLOCKS_PER_ROW)
        grid[0][-1].set_fill(GOLD, opacity=1).set_stroke(TEXT, width=2.8)
        for cell in grid[0][1:4]:
            cell.set_fill(GOLD, opacity=0.88)
        rules = checklist(-3.80, 1.58, 1.16)
        prompt = label("Copied action?", -0.65, 1.58, 34)
        sample = block_detail()
        self.add(room(), grid, rules, prompt, sample, schematic())
        value = boxed_label("12.7", CORAL, size=96, box=(5.65, 2.14),
                            fill_opacity=0.17).move_to(pt(0, 0.35))
        title = label("Rough-model group", 0, 2.48, 41)
        self.at("watched the rough model")
        self.play(FadeOut(VGroup(grid, prompt, sample)), run_time=0.51)
        self.play(ReplacementTransform(rules, value.box), FadeIn(title), run_time=0.87)
        self.at("12 .7")
        self.play(FadeIn(value.label), run_time=1.00)
        self.at("copied physical actions")
        units = label("Average blocks: physical copying", 0, -1.70, 37)
        self.play(FadeIn(units), run_time=0.72)
        self.at("some children copied often")
        self.play(FadeOut(VGroup(title, value.box, value.label, units)), run_time=0.51)
        left = figure(-3.02, TEAL, scale=1.25, base=-0.71)
        right = figure(3.02, TEAL, face=-1, scale=1.25, base=-0.71)
        self.play(FadeIn(left), run_time=0.57)
        often = label("Copied often", -3.02, -1.69, 34, GOLD)
        self.play(FadeIn(often), run_time=0.53)
        self.at("others copied nothing")
        self.play(FadeIn(right), run_time=0.57)
        none = label("Did not copy", 3.02, -1.69, 34)
        self.play(FadeIn(none), run_time=0.56)
        self.at("later tests changed")
        self.play(FadeOut(VGroup(left, right, often, none)), run_time=0.51)
        cases = TwoPanel("Live model", "Filmed model", colors=(BLUE, BLUE), top=2.62, bottom=-1.80, width=12.1, size=34)
        self.play(FadeIn(VGroup(cases.left_frame, cases.right_frame)), run_time=1.03)
        live = figure(-3.28, BLUE, scale=1.03, base=-0.97)
        filmed = figure(3.28, BLUE, face=-1, scale=0.79, base=-0.76)
        screen = panel(3.28, 0.29, 2.77, 2.59, BLUE, 0.18)
        self.at("found children copying")
        self.play(FadeIn(live), FadeIn(screen), FadeIn(filmed), run_time=1.14)
        self.at("from live and filmed")
        self.play(FadeIn(cases.left_head), FadeIn(cases.right_head), run_time=0.59)
        self.play(FadeIn(checkmark(-2.15, -2.90, scale=0.81)),
                  FadeIn(label("Pattern found again", 0.47, -2.90, 34, GREEN)), run_time=0.72)
        self.finish()


class S10WhereEvidenceStops(SpokenScene):
    def construct(self):
        focus, visit, line, measured, limit = evidence()
        self.add(room(), schematic())
        self.at("still observers")
        self.play(GrowFromCenter(focus), run_time=0.83)
        self.play(FadeIn(visit), FadeIn(measured), run_time=0.92)
        self.at("during their playroom")
        self.play(fill_blocks(visit, duration=2.04),
                  focus.animate(run_time=2.04).set_fill(GOLD, 0.28))
        self.at("children did later")
        later_area = panel(3.16, 0.31, 5.58, 4.39, GREY, 0.23, stroke=0)
        self.play(GrowFromEdge(line, DOWN), FadeIn(later_area), run_time=0.74)
        later_title = label("Later behavior", 3.16, 1.72, 34)
        unknown = label("?", 3.16, 0.14, 105, TEXT)
        self.play(FadeIn(limit), FadeIn(later_title), FadeIn(unknown), run_time=0.80)
        self.at("also 72 children")
        origin = school(-3.16, 0.70, 0.74)
        outlines, heading = schools()
        self.play(FadeOut(VGroup(later_area, later_title, unknown)), GrowFromCenter(origin), run_time=1.16)
        self.at("cannot represent")
        self.play(LaggedStart(*(FadeIn(school_outline, shift=UP * 0.16) for school_outline in outlines),
                              lag_ratio=0.45), run_time=1.79)
        self.play(FadeIn(heading), run_time=0.66)
        self.finish()


class S11ReturnAndHandoff(SpokenScene):
    def construct(self):
        focus, visit, line, measured, limit = evidence()
        for block in visit[0]:
            block.set_fill(GOLD, opacity=0.88)
        focus.set_fill(GOLD, 0.28)
        origin = school(-3.16, 0.70, 0.74)
        outlines, heading = schools()
        self.add(room(), focus, visit, line, measured, limit, origin, outlines, heading, schematic())
        self.at("fair comparison")
        self.play(focus.animate.set_stroke(GREEN, width=4), run_time=1.19)
        self.at("what watching added")
        self.play(focus.animate.set_fill(GREEN, 0.38), run_time=1.37)
        self.at("stops where the data")
        self.play(line.animate.set_stroke(CORAL, width=4, opacity=0.38),
                  FadeOut(VGroup(outlines, heading)), run_time=1.18)
        self.at("next you can use")
        self.play(FadeOut(VGroup(focus, visit, line, measured, limit, origin)),
                  run_time=0.55)
        table = TwoPanel("Poster", "Poster and video", colors=(GREY, BLUE),
                         top=2.54, bottom=-1.39, gap=0.57, width=12.1, size=33)
        table.left_head.set_color(TEXT)
        posters = VGroup(*(checklist(x, 0.36, 1.34).set_color(GREY) for x in (-3.34, 2.01)))
        self.play(FadeIn(VGroup(table, posters)), run_time=0.66)
        self.at("those same tools")
        screen = panel(4.43, 0.36, 2.10, 1.63, BLUE, 0.24)
        model = figure(4.43, BLUE, face=-1, scale=0.57, base=-0.33)
        self.play(GrowFromCenter(screen), run_time=0.34)
        self.play(FadeIn(model), run_time=0.61)
        self.at("design a fair test")
        plan = panel(0, -3.02, 1.30, 0.79, TEXT, 0.13)
        self.play(GrowFromCenter(plan), Create(checkmark(0, -1.87, 0.75)), run_time=0.64)
        self.finish()


class S12End(EndCard):
    LINE = "Controlled tests can show copying within the limits of what they measure."
