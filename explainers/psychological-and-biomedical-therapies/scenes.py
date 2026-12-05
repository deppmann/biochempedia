"""Top-down consultation table for Psychotherapy and Treatment Trials."""

from bp_parts import *
from bp_style import EndCard

# COLOR MAP: white people and ordinary text, teal psychological care, blue biomedical
# care, gold trial evidence and outcomes, purple patient goals, slate table and fixtures.
PURPLE = "#A888E0"
SLATE = "#384453"
EDGE = "#59677A"
INK = "#19212D"
QUESTION = "Could relief change ratings?"
TRAY_X = 3.075
TITLE_FOLDER_POSITION = (2.57, -1.62)
GOAL_POSITION = (-3.0, -2.29)
NOTE_POSITION = (0.0, 0.25)
BUS_LEFT = -3.15
BUS_RIGHT = 3.15
ROUTE_NOTE_Y = -2.44


def point(x, y):
    return np.array([x, y, 0.0])


def rounded(w, h, x, y, color, fill=None, radius=0.18, stroke=3):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, stroke_color=color,
        stroke_width=stroke, fill_color=fill or color,
        fill_opacity=1 if fill is not None else 0,
    ).move_to(point(x, y))


def paper(w, h, x, y, color):
    """Opaque stationery, with a tint of its concept colour."""
    tinted = interpolate_color(ManimColor(INK), ManimColor(color), 0.15)
    return rounded(w, h, x, y, color, fill=tinted)


def table():
    base = rounded(12.8, 6.38, 0, -0.12, EDGE, fill=SLATE, radius=0.54)
    tag = scope_tag(size=28, color=TEXT).move_to(point(5.19, -2.93))
    return VGroup(base, tag)


def person(x, y, scale=1):
    head = Circle(radius=0.21, stroke_width=0, fill_color=TEXT, fill_opacity=1)
    head.move_to(UP * 0.29)
    shoulders = rounded(0.75, 0.48, 0, -0.16, TEXT, fill=TEXT, radius=0.21)
    return VGroup(head, shoulders).scale(scale).move_to(point(x, y))


def folder(x, y, w=4.1, h=3.02):
    pocket = paper(w, h, x, y, GOLD)
    tab = rounded(0.88, 0.34, x - w / 2 + 0.65, y + h / 2 + 0.10,
                  GOLD, fill=GOLD, radius=0.09).set_stroke(width=0)
    return VGroup(tab, pocket)


def outcome_setup():
    base = folder(1.45, -0.22, 6.35, 4.22)
    page = paper(5.67, 3.59, 1.45, -0.22, GOLD)
    patient = person(-3.75, -0.82, 1.75)
    result = T("Symptoms eased", 43, TEXT, weight=SEMIBOLD).move_to(point(1.45, 0.85))
    unknown = T("?", 69, GOLD, weight=BOLD).move_to(point(1.45, -0.32))
    return base, page, patient, result, unknown


def chairs(x, y, scale=1, spread=0):
    seat = rounded(1.12, 1.55, -0.73, 0, TEAL, fill="#245059", radius=0.24)
    back = rounded(0.34, 1.75, -1.52, 0, TEAL, fill=TEAL, radius=0.15)
    left = VGroup(seat, back).shift(LEFT * spread)
    right = left.copy().rotate(PI, about_point=ORIGIN)
    return VGroup(left, right).scale(scale).move_to(point(x, y))


def pill(x, y, scale=1):
    capsule = rounded(2.08, 0.91, 0, 0, BLUE, fill="#367491", radius=0.44, stroke=5)
    seam = Line(DOWN * 0.38, UP * 0.38, color=BLUE, stroke_width=4)
    return VGroup(capsule, seam).rotate(PI / 6).scale(scale).move_to(point(x, y))


def coil(x, y):
    loops = VGroup(*(Circle(radius=0.53, stroke_color=BLUE, stroke_width=9)
                     .move_to(point(dx, 0)) for dx in (-0.47, 0.47)))
    handle = Line(point(0, -0.46), point(0, -0.97), color=BLUE, stroke_width=10)
    return VGroup(loops, handle).move_to(point(x, y))


def notebook(x, y, scale=1, opened=True):
    if opened:
        left = paper(3.58, 3.94, -1.86, 0, TEAL)
        right = paper(3.58, 3.94, 1.86, 0, TEAL)
        book = VGroup(left, right)
    else:
        cover = paper(3.58, 3.94, 0, 0, TEAL)
        spine = Line(point(-1.47, -1.77), point(-1.47, 1.77), color=TEAL, stroke_width=5)
        book = VGroup(cover, spine)
    return book.scale(scale).move_to(point(x, y))


def notebook_icon(x, y, scale=1):
    return notebook(x, y, scale * 0.32)


def study_steps():
    return boxed_label("Study steps", TEAL, 34, box=(2.99, 0.89),
                       min_size=28, fill_opacity=0.30).move_to(point(1.86, 0.82))


def goal_card(position=GOAL_POSITION):
    goals = boxed_label("My goals", PURPLE, size=34, box=(2.45, 0.82), min_size=28)
    goals.box.set_fill("#25213B", opacity=1)
    return goals.move_to(point(*position))


def route(x, y, scale=1):
    """A stop-to-stop diagram with no time or distance scale."""
    end = 4.35
    track = Line(point(-end, 0), point(end, 0), color=TEAL, stroke_width=12)
    stops = VGroup(*(Circle(radius=0.24, stroke_color=TEAL, stroke_width=6,
                            fill_color=INK, fill_opacity=1).move_to(point(dx, 0))
                     for dx in (-end, end)))
    return VGroup(track, stops).scale(scale).move_to(point(x, y))


def bus(x, y, scale=1):
    body = rounded(2.67, 1.58, 0, 0, TEAL, fill="#245059", radius=0.22, stroke=5)
    window = rounded(2.24, 0.80, 0, 0.20, TEAL, fill=INK, radius=0.12)
    wheels = VGroup(*(Circle(radius=0.23, stroke_color=TEAL, stroke_width=3,
                             fill_color=INK, fill_opacity=1).move_to(point(dx, -0.77))
                      for dx in (-0.73, 0.73)))
    return VGroup(body, window, wheels).scale(scale).move_to(point(x, y))


def bus_inset(x, y, scale=1):
    return VGroup(route(x, y - 0.43 * scale, 0.48 * scale),
                  bus(x, y + 0.15 * scale, 0.65 * scale))


def care_plan():
    left = paper(4.46, 3.54, -3.17, 0.49, TEAL)
    right = paper(4.46, 3.54, 3.17, 0.49, BLUE)
    seats = chairs(-3.17, 0.75, 0.874)
    notes = notebook_icon(-3.17, -0.63, 0.90)
    psychology = T("Psychological care", 34, TEAL).move_to(point(-3.17, 1.87))
    stimulation = coil(3.17, 0.54)
    biomedical = T("Biomedical care", 34, BLUE).move_to(point(3.17, 1.87))
    return VGroup(left, seats, notes, psychology), VGroup(right, stimulation, biomedical)


def bus_riders():
    rider = person(-3.99, 0.15, 0.57).set_z_index(2)
    others = VGroup(*(person(x, 0.15, 0.55) for x in (-3.34, -2.70, -2.19)))
    fear = T("!", 39, GOLD, weight=BOLD).move_to(point(-3.99, 1.52)).set_z_index(2)
    return rider, others, fear


def safety_card():
    return boxed_label("New safety learning", GOLD, 37, box=(5.12, 0.88),
                       min_size=28, fill_opacity=0.27).move_to(point(0, ROUTE_NOTE_Y))


def trays():
    panels = TwoPanel("Treatment", "Comparison", colors=(GOLD, GOLD),
                      top=1.65, bottom=-2.43, gap=1.20, width=11.10, size=35)
    for panel in (panels.left_frame, panels.right_frame):
        panel.set_fill("#454137", opacity=1).set_stroke(width=4)
    return panels


def tray_markers():
    tab_colors = {"pale": "#EDDCAC", "mid": GOLD, "deep": "#987344"}
    groups = []
    for side, severity in ((-1, ("pale", "deep", "mid")), (1, ("mid", "pale", "mid"))):
        group = VGroup()
        for (dx, y), shade in zip(((-1.02, -0.31), (1.02, -0.31), (0, -1.54)), severity):
            marker = person(side * TRAY_X + dx, y, 1.03)
            tab = rounded(0.34, 0.16, marker.get_x(), y - 0.30, tab_colors[shade],
                          fill=tab_colors[shade], radius=0.04, stroke=0)
            group.add(VGroup(marker, tab))
        groups.append(group)
    return VGroup(*groups)


def drug_card(x):
    return VGroup(paper(3.43, 2.46, x, -0.65, BLUE), pill(x, -0.65))


def therapy_card(x, comparison=False):
    card = paper(4.28 if comparison else 3.60, 2.95 if comparison else 2.62, x, -0.65, TEAL)
    icon = chairs(x, 0.19 if comparison else -0.65, 0.65 if comparison else 0.91)
    if not comparison:
        return VGroup(card, icon)
    title = T("Supportive sessions", 31, TEAL).move_to(point(x, -0.70))
    return VGroup(card, icon, title)


def session_inset(text):
    tile = boxed_label(text, TEAL, 32, box=(3.68, 0.66), min_size=28)
    tile.box.set_fill(INK, opacity=1)
    tile.label.set_color(TEXT)
    return tile.move_to(point(TRAY_X, -1.43))


def flip_inset(scene, old, new, seconds):
    """Turn the paper edge-on between labels so the old face is cleared."""
    scene.play(FadeOut(old.label), run_time=seconds * 0.21)
    scene.play(old.box.animate.stretch(0.04, 1), run_time=seconds * 0.21)
    scene.remove(old.box)
    scene.play(open_page(new.box, dimension=1), run_time=seconds * 0.35)
    scene.play(FadeIn(new.label), run_time=seconds * 0.23)


def score_sheet(x, y, assignment=None):
    body = paper(2.88, 2.26, x, y, GOLD)
    title = T("Score sheet", 32, TEXT).move_to(point(x, y + 0.57))
    rows = VGroup(*(Line(point(x - 0.67, y + dy), point(x + 0.67, y + dy),
                        color=GOLD, stroke_width=4) for dy in (0.07, -0.28, -0.63)))
    sheet = VGroup(body, rows, title)
    tab = None
    if assignment:
        tab = boxed_label(assignment, GOLD, 28, box=(2.15, 0.57), min_size=28,
                          fill_opacity=0.28).move_to(point(x, y + 1.71))
    return sheet, tab


def judgement_folio():
    book = folder(0, -0.06, 10.65, 4.78)
    left = paper(5.00, 4.21, -2.57, -0.10, GOLD)
    right = paper(5.00, 4.21, 2.57, -0.10, GOLD)
    treatment = VGroup(chairs(-2.57, 0.34, 1.06), notebook_icon(-2.57, -1.11, 1.0))
    comparison = folder(2.57, -0.14, 4.54, 2.64)
    target_label = T("Treatment target", 34, TEAL).move_to(point(-2.57, 1.69))
    comparison_label = T("Comparison group", 30, GOLD).move_to(point(2.57, 0.03))
    return VGroup(book, left, right), treatment, target_label, comparison, comparison_label


def consultation():
    seats = chairs(0, -0.18, 2.0, spread=1.0)
    client = person(-3.46, -0.18, 1.65)
    clinician = person(3.46, -0.18, 1.65)
    return seats, client, clinician


def speech_tile(x=0, y=0.25):
    bubble = rounded(2.48, 1.53, x, y, TEAL, fill=INK, stroke=5)
    lines = VGroup(*(Line(point(x - 0.74, y + dy), point(x + 0.74, y + dy),
                         color=TEXT, stroke_width=5) for dy in (-0.27, 0, 0.27)))
    return VGroup(bubble, lines)


def alliance_tiles():
    early = boxed_label("Early relief", GOLD, 41, box=(4.12, 2.3),
                        min_size=28, fill_opacity=0.28).move_to(point(-3.32, -0.06))
    rating = boxed_label("Partnership rating", TEAL, 39, box=(4.92, 2.3),
                         min_size=28, fill_opacity=0.27).move_to(point(3.05, -0.06))
    early.box.set_fill("#3A3022", opacity=1)
    rating.box.set_fill("#142A32", opacity=1)
    return early, rating


def alliance_question():
    return question_card(QUESTION, y=2.18, size=46, max_w=10.1)


def slide(mob, *via):
    """Move a tabletop object along its narrated route, without moving the table."""
    return MoveAlongPath(mob, VMobject().set_points_as_corners([mob.get_center(), *via]))


def open_page(page, dimension=0):
    edge = LEFT if dimension == 0 else UP
    folded = page.copy().stretch(0.03, dimension, about_edge=edge)
    return ReplacementTransform(folded, page)


class S01Title(TitleCard):
    TITLE = "Psychotherapy and Treatment Trials"
    LESSON = "Psychological and Biomedical Therapies"

    def construct(self):
        base, page, patient, _, _ = outcome_setup()
        patient.move_to(point(-3.34, -0.12))
        self.add(table(), base, page, patient)
        moving_folder = VGroup(base, page)
        lesson = T(self.LESSON, 28, TEXT).move_to(point(0, 1.38))
        title = fit_text(self.TITLE, max_w=11.2, size=54, min_size=40,
                         font=TITLE_FONT).move_to(point(0, 0.35))
        title_back = rounded(11.72, 2.03, 0, 0.87, SLATE, fill=INK, radius=0.24)
        self.play(moving_folder.animate.scale(0.52).move_to(point(*TITLE_FOLDER_POSITION)),
                  patient.animate.move_to(point(0, -1.63)), run_time=0.27)
        self.play(FadeIn(title_back), FadeIn(lesson), FadeIn(title), run_time=0.47)
        self.wait(1.26)


class S00Hook(SpokenScene):
    def construct(self):
        base, page, patient, result, unknown = outcome_setup()
        self.add(table(), base, patient)
        self.at("did therapy help")
        self.play(open_page(page), run_time=1.05)
        self.play(FadeIn(result), FadeIn(unknown, shift=UP * 0.12), run_time=0.75)
        self.at("imagine someone starts")
        self.play(patient.animate.move_to(point(-3.34, -0.12)), run_time=2.46)
        self.at("feels better")
        rule = Line(point(0.08, 0.44), point(2.82, 0.44), color=GOLD, stroke_width=5)
        self.play(Create(rule), page.animate.set_fill("#64552E"), run_time=1.22)
        self.at("that sounds like")
        self.play(unknown.animate.set_color(TEXT), page.animate.set_fill("#4C412B"),
                  run_time=1.22)
        self.at("symptoms sometimes ease")
        inset = boxed_label("Time", GOLD, 34, box=(3.64, 0.68), min_size=28,
                             fill_opacity=0.33).move_to(point(1.45, -1.40))
        inset.box.set_fill(INK, opacity=1)
        self.play(FadeOut(rule), open_page(inset.box, dimension=1), run_time=1.22)
        self.play(FadeIn(inset.label), run_time=0.53)
        self.at("expecting to feel")
        relief = T("Expecting relief", 34, GOLD).move_to(inset.label)
        self.play(swap(inset.label, relief, run_time=1.23),
                  inset.box.animate.set_fill("#604D2A"), run_time=1.23)
        self.finish()


class S02TwoRoutes(SpokenScene):
    def construct(self):
        base, page, patient, _, _ = outcome_setup()
        patient.move_to(point(0, -1.63))
        small_folder = VGroup(base, page).scale(0.52).move_to(point(*TITLE_FOLDER_POSITION))
        self.add(table(), small_folder, patient)
        self.at("the same question")
        self.play(small_folder.animate.move_to(point(0, 0.45)), run_time=1.35)
        self.at("both branches of care")
        psychological, biological = care_plan()
        left, seats, notes, psycho = psychological
        right, stim, biomedical = biological
        self.play(FadeOut(small_folder), FadeIn(left, shift=LEFT * 1.55),
                  FadeIn(right, shift=RIGHT * 1.55), run_time=2.00)
        self.at("psychological treatments use")
        seats.scale(1.15 / 0.874).move_to(point(-3.17, 0.70))
        self.play(DrawBorderThenFill(seats), run_time=1.05)
        self.at("conversation and practice")
        self.play(seats.animate.shift(UP * 0.05).scale(0.76),
                  open_page(notes, dimension=1), run_time=1.45)
        self.at("change thoughts")
        self.play(Write(psycho), left.animate.set_fill("#24535C"), run_time=1.66)
        self.at("and habits")
        self.play(notes[0].animate.set_fill("#38838C"),
                  notes[1].animate.set_fill("#38838C"), run_time=1.16)
        self.at("biomedical treatments include")
        medicine = pill(3.17, 0.36, 1.28)
        self.play(DrawBorderThenFill(medicine), right.animate.set_fill("#254F68"), run_time=1.45)
        self.at("medications")
        self.play(Write(biomedical), run_time=0.95)
        self.at("brain stimulation")
        self.play(ReplacementTransform(medicine, stim), run_time=1.15)
        self.at("adjust signaling")
        signals = VGroup(*(Dot(point(2.12 + 0.34 * i, -0.68), radius=0.085,
                               color=BLUE) for i in range(3)))
        self.play(FadeIn(signals), run_time=0.33)
        self.play(signals.animate.shift(RIGHT * 1.42), run_time=1.35, rate_func=linear)
        self.play(FadeOut(signals), run_time=0.36)
        self.at("a care plan")
        self.play(patient.animate.move_to(point(0, -2.12)), run_time=0.78)
        self.at("combine both branches")
        self.play(psychological.animate.shift(RIGHT * 0.75),
                  biological.animate.shift(LEFT * 0.75),
                  run_time=1.50)
        self.finish()


class S03AssignByChance(SpokenScene):
    def construct(self):
        psychological, biological = care_plan()
        psychological.shift(RIGHT * 0.75)
        biological.shift(LEFT * 0.75)
        psychological[0].set_fill("#24535C")
        psychological[2].set_fill("#38838C")
        biological[0].set_fill("#254F68")
        patient = person(0, -2.12, 1.75)
        self.add(table(), psychological, biological, patient)
        trial = folder(0, -0.30, 8.76, 3.9)
        panels = trays()
        self.at("separate treatment from")
        self.play(FadeOut(psychological, shift=LEFT * 0.33),
                  FadeOut(biological, shift=RIGHT * 0.33), FadeOut(patient), run_time=0.68)
        self.play(open_page(trial), run_time=1.40)
        self.at("compare groups")
        self.play(FadeOut(trial), FadeIn(panels.left_frame, shift=LEFT * 0.42),
                  FadeIn(panels.right_frame, shift=RIGHT * 0.42), run_time=1.55)
        self.play(FadeIn(panels.left_head), FadeIn(panels.right_head), run_time=0.57)
        self.at("randomized controlled trial")
        slot = paper(3.05, 0.69, 0, 2.64, GOLD)
        slot_mouth = rounded(1.38, 0.13, 0, 2.64, INK, fill=INK, radius=0.05)
        self.play(FadeIn(slot, shift=DOWN * 0.28), Create(slot_mouth), run_time=1.38)
        self.at("uses chance")
        shuffle = T("Chance", 29, GOLD).move_to(point(0, 2.05))
        self.play(FadeIn(shuffle), run_time=0.48)
        markers = tray_markers()
        final_positions = [[marker.get_center() for marker in group] for group in markers]
        self.at("assign volunteers")
        for index in range(3):
            animations = []
            for side, group, positions in zip((-1, 1), markers, final_positions):
                marker = group[index]
                offset = (-0.40, 0.27, 0.23)[index]
                target = positions[index] + UP * offset * side
                marker.move_to(point(side * 1.05, 2.48))
                animations.append(slide(marker, point(side * 1.36, 1.60),
                                        point(side * 1.44, 0.39), target))
            self.play(*animations, run_time=1.11 if index < 2 else 1.32)
        self.at("tends to balance", lead=0.38)
        self.play(FadeOut(shuffle), FadeOut(slot_mouth), FadeOut(slot), run_time=0.43)
        self.play(*(group[i].animate.move_to(positions[i]) for group, positions in
                    zip(markers, final_positions) for i in (0, 1)), run_time=0.78)
        self.at("starting differences")
        self.play(*(group[2].animate.move_to(positions[2]) for group, positions in
                    zip(markers, final_positions)), run_time=0.95)
        # Put a border around the shade tabs, then leave the actual mix visible.
        tabs = VGroup(*(marker[1] for group in markers for marker in group))
        self.play(tabs.animate.set_stroke(TEXT, width=2.5), run_time=0.74)
        self.play(tabs.animate.set_stroke(width=0), run_time=0.61)
        self.finish()


class S04MatchTheComparison(SpokenScene):
    def construct(self):
        panels, markers = trays(), tray_markers()
        self.add(table(), panels, markers)
        self.at("once groups are assigned")
        self.play(FadeOut(markers, shift=DOWN * 0.33), run_time=1.42)
        self.at("what they receive")
        cards = VGroup(drug_card(-TRAY_X), drug_card(TRAY_X))
        self.play(FadeIn(cards[0][0], shift=UP * 0.36),
                  FadeIn(cards[1][0], shift=UP * 0.36), run_time=1.95)
        self.at("a drug trial")
        self.play(DrawBorderThenFill(cards[0][1]), DrawBorderThenFill(cards[1][1]), run_time=1.67)
        self.at("looks the same")
        self.play(cards[0][1].animate.shift(UP * 0.18),
                  cards[1][1].animate.shift(UP * 0.18), run_time=0.68)
        self.at("contains no active drug")
        back = paper(3.43, 2.46, TRAY_X, -0.65, BLUE)
        placebo = T("Placebo", 41, WHITE).move_to(back)
        self.play(FadeOut(cards[1][1]), cards[1][0].animate.stretch(0.03, 0), run_time=0.47)
        self.remove(cards[1][0])
        self.play(open_page(back), run_time=0.55)
        self.play(FadeIn(placebo), run_time=0.48)
        self.at("psychotherapy trial", lead=0)
        left, right = therapy_card(-TRAY_X), therapy_card(TRAY_X, comparison=True)
        self.play(FadeOut(placebo), run_time=0.28)
        self.play(ReplacementTransform(cards[0][0], left[0]),
                  ReplacementTransform(cards[0][1], left[1]),
                  ReplacementTransform(back, right[0]), FadeIn(right[1]), run_time=1.18)
        self.at("supportive sessions")
        self.play(FadeIn(right[2], shift=DOWN * 0.13), run_time=0.68)
        self.at("attention")
        inset = session_inset("Attention")
        self.play(open_page(inset.box, dimension=1), run_time=0.48)
        self.play(FadeIn(inset.label), run_time=0.30)
        self.at("time and expectations", lead=0.35)
        next_inset = session_inset("Time")
        flip_inset(self, inset, next_inset, 0.57)
        self.at("expectations", lead=0.16)
        flip_inset(self, next_inset, session_inset("Expectations"), 0.86)
        self.finish()


class S05ScoreAndCheck(SpokenScene):
    def construct(self):
        panels = trays()
        care = VGroup(therapy_card(-TRAY_X), therapy_card(TRAY_X, comparison=True),
                      session_inset("Expectations"))
        self.add(table(), panels, care)
        self.at("the scoring needs")
        self.play(FadeOut(care), run_time=0.45)
        left, left_tab = score_sheet(-TRAY_X, -1.03, "Treatment")
        right, right_tab = score_sheet(TRAY_X, -1.03, "Comparison")
        self.play(FadeIn(left, shift=UP * 0.32), FadeIn(right, shift=UP * 0.32), run_time=1.20)
        self.at("patients always know")
        self.play(FadeOut(panels), run_time=0.46)
        self.play(FadeIn(left_tab), FadeIn(right_tab),
                  left.animate.shift(UP * 0.13), right.animate.shift(UP * 0.13), run_time=1.56)
        self.at("hide group assignments")
        self.play(FadeOut(left_tab), FadeOut(right_tab),
                  run_time=0.75)
        self.at("people who score")
        rater = person(0, 1.72, 1.18)
        window = VGroup(*(Line(point(-1.58, y), point(1.58, y), color=GOLD, stroke_width=5)
                          for y in (0.43, -2.23)))
        self.play(FadeIn(rater, shift=DOWN * 0.57), Create(window), run_time=1.80)
        self.at("this reduces bias")
        self.play(left.animate.move_to(window), run_time=1.15)
        self.play(left[1].animate.set_color(YELLOW), run_time=0.42)
        self.play(FadeOut(left), run_time=0.29)
        self.at("expectations about the treatment")
        self.play(right.animate.move_to(window), run_time=1.25)
        self.play(FadeOut(right), run_time=0.53)
        self.at("to judge a therapy")
        folio, target, target_label, control, control_label = judgement_folio()
        self.play(FadeOut(rater), FadeOut(window), FadeIn(folio), run_time=0.80)
        self.at("what it targets")
        self.play(FadeIn(target, shift=UP * 0.18), FadeIn(target_label), run_time=0.88)
        self.at("what it was compared")
        self.play(open_page(control), run_time=0.71)
        self.play(FadeIn(control_label), run_time=0.54)
        self.finish()


class S06Relationships(SpokenScene):
    def construct(self):
        folio, target, target_label, control, control_label = judgement_folio()
        self.add(table(), folio, target, target_label, control, control_label)
        self.at("the relationship itself")
        seats, client, clinician = consultation()
        rear = folder(3.80, 2.22, 2.23, 0.99)
        self.play(FadeOut(target_label), FadeOut(control_label), run_time=0.38)
        self.play(FadeOut(target[1]), FadeOut(folio), ReplacementTransform(target[0], seats),
                  ReplacementTransform(control, rear), run_time=1.53)
        self.at("centered therapy")
        heading = T("Person-centered therapy", 36, TEAL).move_to(point(-0.95, 2.59))
        self.play(FadeIn(client, shift=RIGHT * 0.30), FadeIn(clinician, shift=LEFT * 0.30),
                  FadeIn(heading), run_time=1.20)
        self.at("listens with empathy")
        talk = speech_tile(1.03, 0.39)
        self.play(FadeIn(talk, shift=LEFT * 0.26), run_time=0.55)
        self.play(talk.animate.move_to(point(-1.02, 0.39)), run_time=1.38)
        self.at("responds genuinely")
        self.play(talk.animate.move_to(point(1.01, 0.39)), run_time=1.33)
        self.at("without judgment")
        self.play(talk.animate.move_to(point(0, 0.39)), run_time=1.58)
        self.at("that helps clients", lead=0.08)
        goals = goal_card()
        self.play(FadeIn(goals, shift=UP * 0.27), run_time=0.66)
        self.at("other approaches explore")
        patterns = boxed_label("Recurring relationship patterns", TEAL, 35, box=(7.84, 0.92),
                               min_size=28, fill_opacity=0.16).move_to(point(0, 2.14))
        self.play(FadeOut(heading), FadeOut(talk[1]), FadeOut(rear), run_time=0.43)
        self.play(ReplacementTransform(talk[0], patterns.box), run_time=0.58)
        self.at("recurring relationship patterns")
        self.play(FadeIn(patterns.label), run_time=0.90)
        self.at("grief and disputes")
        grief = boxed_label("Grief and disputes", TEAL, 35, box=(7.84, 0.92),
                            min_size=28, fill_opacity=0.16).move_to(patterns)
        grief.box.set_fill(INK, opacity=1)
        flip_inset(self, patterns, grief, 1.32)
        self.finish()


class S07TestAThought(SpokenScene):
    def construct(self):
        goals = goal_card()
        closed = notebook(*NOTE_POSITION, opened=False)
        opened = notebook(*NOTE_POSITION)
        self.add(table(), goals, closed)
        self.at("a client's goal")
        self.play(goals.animate.shift(RIGHT * 0.63), run_time=1.47)
        self.at("in cognitive behavioral therapy", lead=0.95)
        self.play(ReplacementTransform(closed, opened), FadeOut(goals), run_time=0.79)
        heading = T("Cognitive behavioral therapy", 39, TEAL).move_to(point(0, 2.64))
        self.play(Write(heading), run_time=1.31)
        self.at("clients practice changing")
        thought_box = paper(3.24, 1.51, 1.86, 0.22, TEAL).set_fill("#2B6974")
        self.play(open_page(thought_box), run_time=1.72)
        self.at("takes one low")
        grade_inset = T("One low grade", 30, TEXT).move_to(thought_box)
        self.play(FadeIn(grade_inset), run_time=0.72)
        self.at("proof of permanent failure")
        belief = T("I’ll always fail", 30, TEXT).move_to(thought_box)
        self.play(swap(grade_inset, belief, run_time=1.21),
                  thought_box.animate.set_fill("#132B33"), run_time=1.21)
        grade_box = paper(3.24, 1.51, -1.86, 0.22, GOLD)
        evidence = T("Evidence", 28, GOLD).move_to(point(-1.86, 1.30))
        grade = T("One low grade", 30, TEXT).move_to(grade_box)
        evidence_card = VGroup(grade_box, evidence, grade)
        self.at("together they check", lead=0.18)
        self.play(FadeIn(evidence_card, shift=RIGHT * 0.36), run_time=0.50)
        self.at("against evidence", lead=0.12)
        self.play(FadeOut(belief), run_time=0.19)
        self.play(thought_box.animate.stretch(0.03, 0), run_time=0.20)
        self.remove(thought_box)
        self.play(FadeIn(study_steps(), shift=DOWN * 0.33),
                  FadeOut(evidence_card), run_time=0.48)
        self.finish()


class S08TestAFear(SpokenScene):
    def construct(self):
        book = notebook(*NOTE_POSITION)
        steps = study_steps()
        cbt = T("Cognitive behavioral therapy", 39, TEAL).move_to(point(0, 2.64))
        self.add(table(), book, steps, cbt)
        self.at("exposure therapy tests")
        strip = paper(10.18, 3.66, 0, -0.02, TEAL)
        heading = T("Exposure therapy", 39, TEAL).move_to(point(0, 2.62))
        self.play(FadeOut(steps), FadeOut(cbt), run_time=0.29)
        self.play(ReplacementTransform(book, strip), run_time=1.01)
        self.at("feared prediction")
        question = boxed_label("?", GOLD, 44, box=(1.04, 0.89), min_size=28,
                               fill_opacity=0.25).move_to(point(0, ROUTE_NOTE_Y))
        self.play(FadeIn(heading), FadeIn(question, shift=UP * 0.20), run_time=0.80)
        self.at("planned practice")
        line = route(0, -1.08)
        self.play(Create(line), run_time=1.52)
        self.at("someone who fears")
        vehicle = bus(BUS_LEFT, 0.03, 1.26)
        self.play(FadeIn(vehicle, shift=RIGHT * 0.25), run_time=0.80)
        self.at("might start at a stop", lead=0.40)
        rider, others, fear = bus_riders()
        on_board = rider.get_center()
        rider.move_to(point(-4.52, -0.52))
        self.play(FadeIn(rider), run_time=0.36)
        self.play(rider.animate.move_to(on_board), run_time=0.79)
        self.at("build to busier rides")
        self.play(LaggedStart(*(FadeIn(m) for m in others), lag_ratio=0.44),
                  FadeIn(fear), run_time=1.68)
        self.at("the ride can feel scary")
        travel = VGroup(vehicle, rider, others, fear)
        self.play(travel.animate.shift(RIGHT * (BUS_RIGHT - BUS_LEFT)), run_time=2.21)
        self.at("turn out safe", lead=0.04)
        self.play(line[1][1].animate.set_fill(TEAL, opacity=1), run_time=0.79)
        self.at("that experience can", lead=0.36)
        self.play(FadeOut(question), run_time=0.30)
        safety = safety_card()
        self.play(FadeIn(safety), run_time=0.50)
        self.finish()


class S09PredictAlliance(SpokenScene):
    def construct(self):
        strip = paper(10.18, 3.66, 0, -0.02, TEAL)
        line = route(0, -1.08)
        vehicle = bus(BUS_RIGHT, 0.03, 1.26)
        book = notebook(0, 0, 0.57)
        inset = bus_inset(0, 0, 0.95)
        line[1][1].set_fill(TEAL, opacity=1)
        riders = VGroup(*bus_riders()).shift(RIGHT * (BUS_RIGHT - BUS_LEFT))
        safety = safety_card()
        exposure = T("Exposure therapy", 39, TEAL).move_to(point(0, 2.62))
        self.add(table(), strip, line, vehicle, riders, safety, exposure)
        self.at("agreeing on that practice")
        self.play(FadeOut(safety), FadeOut(exposure), FadeOut(riders), run_time=0.38)
        self.play(ReplacementTransform(strip, book), FadeOut(line),
                  ReplacementTransform(vehicle, inset), run_time=1.02)
        seats, client, clinician = consultation()
        self.play(FadeIn(seats), FadeIn(client, shift=RIGHT * 0.24),
                  FadeIn(clinician, shift=LEFT * 0.24), run_time=0.66)
        self.at("working partnership")
        goal = goal_card((0, -2.35))
        self.play(FadeIn(goal, shift=UP * 0.24),
                  inset.animate.shift(DOWN * 0.27), run_time=0.88)
        self.at("therapeutic alliance")
        title = T("Therapeutic alliance", 41, TEAL).move_to(point(0, 2.59))
        self.play(Write(title), book[0].animate.set_fill("#2D606A"),
                  book[1].animate.set_fill("#2D606A"), run_time=1.27)
        alliance = boxed_label("Alliance", TEAL, 41, box=(4.12, 2.30),
                               min_size=28).move_to(point(-3.32, -0.06))
        outcomes = boxed_label("Better outcomes", GOLD, 39, box=(4.92, 2.30),
                               min_size=28).move_to(point(3.05, -0.06))
        alliance.box.set_fill("#142A32", opacity=1)
        outcomes.box.set_fill("#3A3022", opacity=1)
        link = DashedLine(alliance.get_right() + RIGHT * 0.16,
                          outcomes.get_left() + LEFT * 0.16, dash_length=0.15,
                          color=GREY, stroke_width=3)
        self.at("studies find a modest link", lead=0.42)
        self.play(FadeOut(VGroup(seats, client, clinician, title, book, inset, goal)),
                  run_time=0.33)
        self.play(FadeIn(alliance), FadeIn(outcomes), Create(link), run_time=0.48)
        self.at("a client feels better early", lead=0.36)
        self.play(FadeOut(VGroup(alliance, outcomes, link)), run_time=0.30)
        early, rating = alliance_tiles()
        self.play(FadeIn(early), FadeIn(rating), run_time=0.42)
        self.at("could that relief change")
        self.play(FadeIn(alliance_question(), shift=DOWN * 0.11), run_time=1.68)
        self.at("rates the partnership", lead=0.37)
        self.play(rating.box.animate.set_fill("#2C6972"), run_time=1.0)
        self.play(rating.box.animate(rate_func=linear).set_fill("#142A32"), run_time=1.33)
        self.finish()


class S10PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(table(), *alliance_tiles(), alliance_question())
        self.wait(4.5)


class S11RevealAndReturn(SpokenScene):
    def construct(self):
        early, rating = alliance_tiles()
        question = alliance_question()
        self.add(table(), early, rating, question)
        self.at("yes")
        self.play(FadeOut(question, rate_func=linear),
                  early.box.animate(rate_func=linear).set_fill("#67532A"), run_time=0.66)
        self.at("early relief", lead=0.33)
        self.play(early.animate.shift(RIGHT * 1.05), run_time=0.98)
        arrow = Arrow(point(-0.03, -0.06), point(0.46, -0.06), buff=0,
                      color=GOLD, stroke_width=6, max_tip_length_to_length_ratio=0.38)
        self.at("improve how clients")
        self.play(GrowArrow(arrow), run_time=1.07)
        self.at("the link alone")
        self.play(FadeOut(arrow), early.animate.shift(LEFT * 1.05), run_time=1.54)
        self.at("a good partnership")
        practice = notebook(-3.59, 0, 0.69)
        task = bus_inset(-3.59, -0.04, 0.83)
        self.play(FadeOut(early), run_time=0.38)
        self.play(FadeIn(practice), run_time=0.64)
        self.at("may also help")
        self.play(rating.animate.shift(LEFT * 0.88), FadeIn(task), run_time=1.34)
        self.at("stick with practice")
        support = T("May support practice", 32, TEAL).move_to(point(0, -2.34))
        self.play(FadeIn(support), run_time=0.64)
        self.at("a fair comparison")
        panels = trays()
        self.play(FadeOut(support), FadeOut(rating), FadeOut(practice), FadeOut(task), run_time=0.55)
        self.play(FadeIn(panels.left_frame), FadeIn(panels.right_frame), run_time=0.78)
        self.play(FadeIn(panels.left_head), FadeIn(panels.right_head), run_time=0.43)
        self.at("what care adds")
        comparison = paper(3.73, 2.17, TRAY_X, -0.65, GOLD)
        care = therapy_card(-TRAY_X)
        self.play(FadeIn(care), open_page(comparison), run_time=0.67)
        self.at("time")
        time = T("Time", 38, GOLD).move_to(comparison)
        self.play(FadeIn(time), run_time=0.53)
        self.at("attention")
        attention = T("Attention", 38, GOLD).move_to(comparison)
        self.play(swap(time, attention, run_time=0.63))
        self.at("expectation")
        expectation = T("Expectation", 38, GOLD).move_to(comparison)
        self.play(swap(attention, expectation, run_time=0.65))
        self.at("the method tells")
        evidence = folder(3.05, -0.18, 4.00, 3.13)
        closed = notebook(-2.73, -0.14, 0.89, opened=False)
        self.play(FadeOut(expectation), run_time=0.27)
        self.play(FadeOut(care), FadeOut(panels), run_time=0.41)
        self.play(ReplacementTransform(comparison, evidence), FadeIn(closed), run_time=0.76)
        self.at("aims to change")
        method = notebook(-2.85, -0.14, 0.73)
        bus_task = bus_inset(-2.85, -0.14, 0.98)
        self.play(ReplacementTransform(closed, method), run_time=0.79)
        self.play(FadeIn(bus_task, shift=UP * 0.14), run_time=0.65)
        self.finish()


class S12End(EndCard):
    LINE = "Judge therapies by their targets and their comparison groups."
