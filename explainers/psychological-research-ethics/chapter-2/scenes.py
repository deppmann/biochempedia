"""Chapter 2 of Ethics in Psychological Research.

WHITE is the study protocol and record, BLUE independent review, TEAL free
choice and understanding, GOLD welfare and the Three Rs, PURPLE fairness
and post-study checks, RED harm or threats to the record, and GREY the path.
The detail views keep the same BEFORE, DURING and AFTER landmarks.
"""

from pathlib import Path
from runpy import run_path

from bp_parts import *
from bp_style import EndCard

PURPLE = "#A888E0"
PAPER = TEXT
PANEL_FILL = "#283543"
STAGE_X = (-4.24, 0, 4.24)
STAGES = ("BEFORE", "DURING", "AFTER")
HUMAN_Y, ANIMAL_Y = 1.42, -1.68
DETAIL_RAIL_Y = -2.85
QUESTION = "Which of the Three Rs?"
CHOICES = ("Replacement", "Reduction", "Refinement")


def point(x, y):
    return np.array([x, y, 0.0])


def label(text, x, y, color=TEXT, size=30):
    return T(text, size, color).move_to(point(x, y))


def panel(w, h, color=GREY, fill=PANEL_FILL, stroke=2):
    return RoundedRectangle(width=w, height=h, corner_radius=0.18,
                            stroke_color=color, stroke_width=stroke,
                            fill_color=fill, fill_opacity=1)


def stage_names(active=None):
    return VGroup(*[
        T(name, 28, TEXT if active in (None, i) else GREY, weight=BOLD).move_to(point(x, 3.18))
        for i, (name, x) in enumerate(zip(STAGES, STAGE_X))
    ])


def rail(y, left=-6.28, right=6.28):
    return Line(point(left, y), point(right, y), color=GREY, stroke_width=4)


def detail(stage):
    """The close view of the path, with an open area to see each safeguard work."""
    colors = (BLUE, GOLD, PURPLE)
    frame = panel(12.8, 5.67, colors[stage], stroke=1.6).move_to(point(0, -0.46))
    # Keep the backdrop below both the highlights and the foreground during animations.
    return frame.set_z_index(-3), VGroup(rail(DETAIL_RAIL_Y, -5.97, 5.97), stage_names(stage))


def focus_plate(w, h, x, y, color, strength=0.39):
    """An inset surface marks the specific safeguard or evidence under discussion."""
    fill = interpolate_color(ManimColor(PANEL_FILL), ManimColor(color), strength)
    return panel(w, h, fill=fill, stroke=0).move_to(point(x, y)).set_z_index(-2)


def path_focus(x, y, color):
    return focus_plate(3.65, 1.04, x, y - 0.12, color, 0.55)


def stroke_path(points, color, width=4):
    return VMobject().set_points_as_corners([point(*p) for p in points]).set_stroke(color, width)


def check(color=TEAL, width=0.4):
    return stroke_path([(-0.45, 0), (-0.13, -0.3), (0.46, 0.34)], color, 6).set_width(width)


def gate(color, x, y, w=1.7, h=1.44, opened=False):
    """Two uprights and a shutter, with a gap for the passing protocol when open."""
    left = -w / 2
    door = panel(w - 0.29, h - 0.32, color, "#243140", 2.8)
    door.set_fill(color, 0.22)
    if opened:
        door.stretch_to_fit_height(0.16).set_y(h / 2 - 0.18)
    uprights = stroke_path(
        [(left, -h / 2), (left, h / 2), (-left, h / 2), (-left, -h / 2)], color, 6
    )
    g = VGroup(door, uprights).move_to(point(x, y))
    g.door = door
    return g


def ribbon(x, y, w=2.14, h=0.66):
    band = RoundedRectangle(width=w, height=h, corner_radius=0.18, fill_color=TEAL,
                            fill_opacity=0.35, stroke_color=TEAL, stroke_width=3)
    return VGroup(band, check(TEXT, min(0.4, w * 0.21))).move_to(point(x, y))


def paper(w=1.64, h=1.8, rows=3, color=PAPER, signed=False):
    """Use the same page outline for a protocol, a publication and a consent form."""
    fold = min(w, h) * 0.22
    x, y = w / 2, h / 2
    outline = Polygon(point(-x, y), point(x - fold, y), point(x, y - fold),
                      point(x, -y), point(-x, -y), stroke_color=color, stroke_width=3,
                      fill_color=color, fill_opacity=0.19)
    corner = stroke_path([(x - fold, y), (x - fold, y - fold), (x, y - fold)], color, 2)
    lines = VGroup(*[
        Line(point(-0.31 * w, (0.20 - 0.58 * i / max(rows - 1, 1)) * h),
             point(w * (0.10 if i == rows - 1 else 0.31),
                   (0.20 - 0.58 * i / max(rows - 1, 1)) * h),
             color=color, stroke_width=3.4)
        for i in range(rows)
    ])
    mark = check(TEAL, w * 0.27).move_to(point(w * 0.15, -h * 0.28)) if signed else VGroup()
    g = VGroup(outline, corner, lines, mark)
    g.outline, g.lines = outline, lines
    return g


def protocol(x, y, w=1.38, h=1.5):
    return paper(w, h).move_to(point(x, y))


def shield_shape(color=GOLD, fill=0.16):
    return Polygon(point(-1, 0.92), point(1, 0.92), point(1, -0.24),
                   point(0.72, -0.62), point(0, -1.06), point(-0.72, -0.62),
                   point(-1, -0.24), stroke_color=color, stroke_width=3.5,
                   fill_color=color, fill_opacity=fill)


def overview(animal_bright=True):
    """The wide view handed over from the human-research chapter."""
    bands = VGroup()
    world = VGroup(stage_names())
    for y, name in ((HUMAN_Y, "Human volunteers"), (ANIMAL_Y, "Animal studies")):
        fill = "#283543" if y == HUMAN_Y or animal_bright else "#1f2935"
        bands.add(panel(12.8, 2.01, fill=fill, stroke=0).move_to(point(0, y)))
        name_y = y + 0.68 if y == HUMAN_Y else y - 1.31
        world.add(rail(y - 0.66), label(name, -4.25, name_y))
    world.add(gate(BLUE, -4.25, HUMAN_Y - 0.11, 1.42, 0.89),
              ribbon(0, HUMAN_Y - 0.11),
              gate(PURPLE, 4.25, HUMAN_Y - 0.11, 1.42, 0.89),
              scope_tag(size=28, color=TEXT))
    return bands.set_z_index(-3), world


def chapter_one_handoff():
    """Rebuild the preceding chapter's final narrated frame from its own parts."""
    source = Path(__file__).resolve().parent.parent / "scenes.py"
    chapter = run_path(str(source))
    route = chapter["track"]((BLUE, TEAL, PURPLE))
    for section, color, fill in zip(route, (BLUE, TEAL, PURPLE), (
        chapter["BLUE_FILL"], chapter["TEAL_FILL"], chapter["PURPLE_FILL"],
    )):
        section[0].set_stroke(color, width=4.5).set_fill(fill)

    sheet = chapter["protocol"](signed=True)
    protection = chapter["shield"](TEXT, 3.54, 4.43, fill_opacity=0.20).move_to(sheet)
    protection.set_stroke(TEXT, width=6).set_z_index(-1)
    board, heading, membership, seats, _ = chapter["review_gate"]()
    heading.align_to(membership, LEFT).shift(UP * 0.04)
    for seat in seats:
        seat.set_fill(BLUE, opacity=0.77)
    privacy = chapter["lock"]().scale(0.96).move_to(point(2.72, 0.41))
    side_route = chapter["panel"](8.97, 0.56, GREY, chapter["TRACK_FILL"],
                                  -1.52, -3.28, radius=0.13, stroke=2)
    q = T("?", 31, GOLD, weight=BOLD).move_to(point(-5.29, -3.28))
    animal = T("Animal research", 28, TEXT, weight=BOLD).move_to(point(-1.67, -3.28))
    handoff = VGroup(protection, route, sheet, board, heading, membership, seats,
                     chapter["choice_ribbon"](), privacy, chapter["checkpoint"](3), side_route, q, animal,
                     chapter["schematic"]())
    return handoff, sheet


def animal_safeguards():
    return (gate(BLUE, -4.25, ANIMAL_Y - 0.08, 1.42, 0.92),
            shield_shape().scale(0.47).move_to(point(0, ANIMAL_Y - 0.05)),
            gate(PURPLE, 4.25, ANIMAL_Y - 0.08, 1.42, 0.92))


def hook_questions():
    return (
        label("What protects lab animals?", -3.15, -1.02),
        label("?", 4.25, -1.02, PURPLE, 41),
    )


def hook_protocol():
    return protocol(-4.25, ANIMAL_Y - 0.09, 0.84, 0.9)


def hook_record():
    return paper(0.84, 0.9, 2, PURPLE).move_to(point(4.25, ANIMAL_Y - 0.09))


def mouse(color=TEXT, size=1):
    body = Ellipse(width=0.84, height=0.47, fill_color=color, fill_opacity=1, stroke_width=0)
    head = Circle(radius=0.20, fill_color=color, fill_opacity=1, stroke_width=0).move_to(point(0.38, 0.05))
    ear = Circle(radius=0.105, fill_color=color, fill_opacity=1, stroke_width=0).move_to(point(0.30, 0.21))
    eye = Dot(point(0.43, 0.09), radius=0.026, color=BG)
    tail = CubicBezier(point(-0.37, -0.03), point(-0.63, -0.47),
                       point(-0.84, -0.09), point(-0.99, -0.17)).set_stroke(color, 5)
    return VGroup(tail, body, head, ear, eye).scale(size)


def mouse_group(count, color=TEXT, size=0.68):
    return VGroup(*[mouse(color, size) for _ in range(count)]).arrange_in_grid(
        rows=2, cols=count // 2, buff=(0.37, 0.26)
    )


def housing(color=GOLD):
    house = stroke_path([(-0.88, -0.57), (-0.88, 0.20), (0, 0.82), (0.88, 0.20),
                         (0.88, -0.57), (-0.88, -0.57)], color, 5)
    bedding = VGroup(*[
        ArcBetweenPoints(point(x, -0.27), point(x + 0.37, -0.27), angle=-1.1, color=color,
                         stroke_width=4) for x in (-0.60, -0.18, 0.24)
    ])
    return VGroup(house, bedding)


def person(color, size=1):
    head = Circle(radius=0.21, color=color, stroke_width=0, fill_opacity=1).shift(UP * 0.35)
    shoulders = Arc(radius=0.43, start_angle=0, angle=PI, color=color, stroke_width=8).shift(DOWN * 0.30)
    return VGroup(head, shoulders).scale(size)


def cross(color=GOLD):
    return VGroup(Line(LEFT * 0.24, RIGHT * 0.24, color=color, stroke_width=7),
                  Line(DOWN * 0.24, UP * 0.24, color=color, stroke_width=7))


def study_icons():
    nodes = [point(-0.62, -0.26), point(-0.34, 0.42), point(0, -0.06), point(0.55, 0.41),
             point(0.62, -0.41)]
    network = VGroup(
        *[Line(nodes[i], nodes[j], color=BLUE, stroke_width=4)
          for i, j in ((0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (2, 4), (3, 4))],
        *[Dot(p, radius=0.10, color=PAPER) for p in nodes],
    )
    maze = stroke_path([(-0.76, -0.57), (-0.76, 0.57), (0.76, 0.57), (0.76, -0.57),
                        (0.24, -0.57), (0.24, 0.14), (-0.30, 0.14), (-0.30, -0.57)], BLUE)
    waves = VGroup(*[
        Arc(radius=r, start_angle=-0.79, angle=1.58, color=BLUE, stroke_width=4)
        for r in (0.35, 0.63, 0.92)
    ], Dot(radius=0.09, color=PAPER))
    return [g.scale(1.15).move_to(point(x, 1.18))
            for g, x in zip((network, maze, waves), (-3.75, 0, 3.75))]


def review_setup():
    return gate(BLUE, -2.0, -0.44, 2.33, 3.35), protocol(-4.78, -0.54)


def choices(fill=0.16):
    return tuple(
        VGroup(shield_shape(fill=fill).stretch_to_fit_width(3.12).stretch_to_fit_height(1.62),
               label(name, 0, 0.14, GOLD, 29)).move_to(point(x, 0.53))
        for x, name in zip((-3.72, 0, 3.72), CHOICES)
    )


def prediction(count=2):
    question = question_card(QUESTION, y=2.01, size=36).shift(RIGHT * 0.5).question
    mice = mouse_group(count, size=0.71).move_to(point(-1.55, -1.64))
    home = housing().scale(0.75).move_to(point(2.49, -1.66))
    return question, choices(0.23 if count == 2 else 0.16), mice, home


def question_backing():
    return focus_plate(6.85, 0.61, 0, 2.01, BG, 0.93)


def trial_form():
    return paper(2.02, 2.21, rows=6, color=TEAL, signed=True).move_to(point(-3.25, -0.34))


def integrity_gate():
    return gate(PURPLE, 0, -0.28, 1.60, 3.02)


def published_page(x=3.5, y=-0.34):
    page = paper(2.52, 2.92).move_to(point(x, y))
    page.outline.set_fill(PAPER, 0.40)
    return page


class S00LinkAndQuestion(SpokenScene):
    def construct(self):
        bands, world = overview(animal_bright=False)
        card, record = hook_protocol(), hook_record()
        animal_question, truth_question = hook_questions()
        handoff, signed = chapter_one_handoff()
        self.add(handoff)
        self.at("human volunteers")
        self.play(signed.tick.animate.set_stroke(TEAL, width=10), run_time=0.67)
        self.at("choose to join")
        self.play(FadeOut(handoff), run_time=0.40)
        self.play(FadeIn(bands), FadeIn(world), run_time=0.60)
        self.at("what protects lab", lead=0.55)
        self.play(bands[1].animate.set_fill(PANEL_FILL), FadeIn(card, shift=RIGHT * 0.35), run_time=0.55)
        self.play(FadeIn(animal_question), run_time=0.36)
        self.at("what guards truth", lead=0.45)
        record_focus = path_focus(4.25, ANIMAL_Y, PURPLE)
        self.play(FadeIn(record, shift=UP * 0.34), FadeIn(record_focus), run_time=0.54)
        self.play(FadeIn(truth_question), run_time=0.36)
        self.at("ethical safeguards")
        self.play(FadeOut(animal_question), FadeOut(truth_question), FadeOut(record_focus), run_time=0.46)
        care = label("Animal care", -4.25, -1.02, GOLD)
        honesty = label("Honest records", 4.25, -1.02, PURPLE)
        understanding = label("Real understanding", 0, 2.10, TEAL)
        self.at("animal care")
        self.play(FadeIn(care), FadeIn(path_focus(-4.25, ANIMAL_Y, GOLD)), run_time=0.58)
        self.at("honest records")
        self.play(FadeIn(honesty), FadeIn(record_focus), run_time=0.58)
        self.at("real understanding")
        self.play(FadeIn(understanding), FadeIn(path_focus(0, HUMAN_Y, TEAL)), run_time=0.64)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Ethics in Psychological Research"
    TITLE = "Animal Care, Honest Records, and Real Understanding"

    def construct(self):
        self.add(*overview(), hook_protocol(), hook_record(),
                 path_focus(-4.25, ANIMAL_Y, GOLD), path_focus(4.25, ANIMAL_Y, PURPLE),
                 path_focus(0, HUMAN_Y, TEAL))
        title = fit_text(self.TITLE, max_w=11.95, size=41, min_size=35, font=TITLE_FONT)
        title.move_to(point(0, -0.12))
        self.play(FadeIn(title), run_time=0.30)
        self.wait(1.4)
        self.play(FadeOut(title), run_time=0.30)


class S02Iacuc(SpokenScene):
    def construct(self):
        self.add(*detail(0))
        card = protocol(-4.78, -0.54)
        full_gate, _ = review_setup()
        animal = mouse(size=1.27).move_to(point(-4.78, -1.99))
        brain, maze, wave = study_icons()
        consent = ribbon(-1.85, -0.54, h=1.00)
        house = housing(BLUE).move_to(point(1.35, 0.48))
        procedure = paper(1.16, 1.53, 3, BLUE).move_to(point(4.63, 0.48))
        self.at("scientists study")
        self.play(FadeIn(card, shift=RIGHT * 0.48), run_time=1.15)
        self.at("about brains", lead=0.6)
        studies = [focus_plate(2.65, 1.68, icon.get_x(), icon.get_y(), BLUE)
                   for icon in (brain, maze, wave)]
        studies[2].stretch_to_fit_height(1.76)
        self.play(Create(brain), FadeIn(studies[0]), run_time=0.65)
        self.at("learning", lead=0.24)
        self.play(Create(maze), FadeIn(studies[1]), run_time=0.56)
        self.at("senses", lead=0.24)
        self.play(Create(wave), FadeIn(studies[2]), run_time=0.54)
        self.at("cannot test in")
        self.play(*(FadeOut(obj) for obj in (brain, maze, wave, *studies)), run_time=0.66)
        self.at("animals cannot agree", lead=0.55)
        self.play(FadeIn(animal), FadeIn(consent), run_time=0.58)
        self.at("agree to join")
        self.play(FadeOut(consent), run_time=0.9)
        exit_arrow = Arrow(point(-3.75, -2), point(-2.36, -2), buff=0, color=GREY)
        stop = Line(point(-2.36, -2.32), point(-2.36, -1.68), color=RED, stroke_width=7)
        self.at("cannot leave")
        self.play(GrowArrow(exit_arrow), Create(stop), run_time=0.82)
        self.at("researchers and reviewers")
        self.play(FadeOut(exit_arrow), FadeOut(stop), FadeIn(full_gate, shift=UP * 0.4), run_time=1.4)
        self.at("institutional animal care")
        self.play(FadeIn(house, shift=UP * 0.27), run_time=1.0)
        self.at("and use committee")
        self.play(FadeIn(procedure, shift=UP * 0.27), run_time=0.70)
        self.at("checks covered studies")
        title = label("IACUC review", 0, 1.96, BLUE, 34)
        self.play(FadeIn(title), run_time=0.53)
        self.at("live animals with")
        checks = VGroup(*[check(BLUE, 0.45).move_to(point(x, -0.76)) for x in (1.35, 4.63)])
        self.play(LaggedStart(*[Create(c) for c in checks], lag_ratio=0.55), run_time=1.38)
        self.at("before they begin")
        self.play(FadeOut(VGroup(animal, house, procedure, checks)), run_time=0.61)
        self.finish()


class S03IacucBoard(SpokenScene):
    def construct(self):
        self.add(*detail(0))
        review, card = review_setup()
        title = label("IACUC review", 0, 1.96, BLUE, 34)
        self.add(review, card, title)
        seats = []
        seat_titles = ("Lab-animal\nveterinarian", "Animal\nscientist", "Nonscientist",
                       "Unaffiliated\nmember")
        for x in (-4.92, -2.46, 0, 2.46, 4.92):
            seat = panel(2.14, 2.54, BLUE, "#243140").move_to(point(x, -0.36))
            icon = person(BLUE, 1.37).move_to(point(x, 0.21))
            seats.append(VGroup(seat, icon))
        board = VGroup(*seats)
        phs = boxed_label("U.S. Public Health Service", BLUE, 33, fill_opacity=0.15)
        phs.move_to(point(2.49, 0.45))
        minimum = label("At least five members", 0, 1.96, BLUE, 34)
        self.at("public health service", lead=1.0)
        self.play(swap(title, phs, run_time=0.95), review.door.animate.set_fill(BLUE, 0.5))
        self.at("runs or supports")
        self.play(card.animate.move_to(point(-3.93, -0.54)), run_time=1.05)
        self.at("this committee needs", lead=0.7)
        self.play(FadeOut(review), FadeOut(card), FadeOut(phs), run_time=0.45)
        self.play(LaggedStart(*[FadeIn(seat, shift=UP * 0.22) for seat in board], lag_ratio=0.19),
                  run_time=0.85)
        self.at("at least five")
        self.play(FadeIn(minimum), run_time=0.57)
        role_labels = VGroup()
        for cue, seat, name in zip(
            ("a lab animal", "experienced animal scientist", "a non -scientist", "unaffiliated community member"),
            board, seat_titles
        ):
            self.at(cue, lead=0.38)
            role = label(name, seat.get_x(), -2.12, TEXT, 28)
            self.play(seat[0].animate.set_fill("#24485b"), run_time=0.43)
            self.play(FadeIn(role), run_time=0.38)
            role_labels.add(role)
        self.at("painful or stressful", lead=0.53)
        self.play(FadeOut(board), FadeOut(role_labels), FadeOut(minimum), run_time=0.49)
        warning = boxed_label("Pain or distress", RED, 32).move_to(point(0, 1.78))
        self.play(FadeIn(warning), FadeIn(review), FadeIn(card), run_time=0.75)
        for cue, x, name in (
            ("justified scientific goal", 1.60, "Justified\nscientific goal"),
            ("no alternative", 4.61, "No alternative"),
        ):
            self.at(cue, lead=0.42)
            lock = panel(1.12, 0.83, BLUE, "#24485b").move_to(point(x, -0.06))
            loop = Arc(radius=0.33, start_angle=0, angle=PI, color=BLUE, stroke_width=6)
            loop.move_to(point(x, 0.51))
            lab = label(name, x, -1.00, TEXT, 28)
            mark = check(BLUE, 0.39).move_to(lock)
            self.play(Create(loop), FadeIn(lock), FadeIn(lab), run_time=0.43)
            self.play(Create(mark), run_time=0.38)
        self.play(review.door.animate.become(gate(BLUE, -2.0, -0.44, 2.33, 3.35, True).door),
                  FadeOut(warning), run_time=0.68)
        self.finish()


class S04ThreeRs(SpokenScene):
    def construct(self):
        self.add(*detail(1))
        review = gate(BLUE, -2.0, -0.44, 2.33, 3.35, True)
        card = protocol(-4.78, -0.54)
        self.add(review, card)
        self.at("modern animal review")
        self.play(card.animate.move_to(point(0, -1.45)), run_time=1.27)
        shields = choices()
        self.at("follows the 3rs", lead=0.12)
        self.play(FadeOut(review), LaggedStart(*[FadeIn(s[0], shift=UP * 0.43) for s in shields],
                                              lag_ratio=0.22), run_time=1.12)
        title = label("Three Rs (1959)", 0, 1.95, GOLD, 37)
        self.at("named in 1959")
        self.play(FadeIn(title), run_time=0.6)
        self.play(FadeOut(card), run_time=0.47)
        self.at("replacement uses", lead=0.52)
        animal = mouse(size=1.25).move_to(point(-3.72, -1.61))
        self.play(shields[0][0].animate.set_fill(GOLD, 0.30), FadeIn(animal), run_time=0.52)
        self.play(FadeIn(shields[0][1]), run_time=0.36)
        dish = Ellipse(width=2.08, height=0.97, stroke_color=GOLD, stroke_width=4)
        centers = [(-0.47, 0.04), (0.05, 0.19), (0.43, -0.1), (-0.08, -0.18)]
        cells = VGroup(dish, *[Circle(radius=0.117, color=GOLD, fill_opacity=0.65).move_to(point(*p))
                               for p in centers]).move_to(animal)
        self.at("lab -grown cells")
        self.play(ReplacementTransform(animal, cells), run_time=1.43)
        self.at("live animals", lead=0)
        self.play(Indicate(dish, scale_factor=1.05, color=GOLD), run_time=0.7)
        self.at("reduction uses", lead=0.42)
        group = mouse_group(6, size=0.57).move_to(point(0, -1.64))
        self.play(shields[0][0].animate.set_fill(GOLD, 0.16),
                  shields[1][0].animate.set_fill(GOLD, 0.30), FadeOut(cells),
                  FadeIn(group), run_time=0.53)
        self.play(FadeIn(shields[1][1]), run_time=0.34)
        self.at("strong design")
        self.play(group.animate.arrange_in_grid(rows=2, cols=3, buff=(0.25, 0.17)).move_to(point(0, -1.64)),
                  run_time=0.66)
        self.at("fewer animals")
        small = mouse_group(2, size=0.57).move_to(point(0, -1.64))
        self.play(ReplacementTransform(group, small), run_time=1.30)
        self.at("refinement improves", lead=0.43)
        alert = focus_plate(1.25, 1.16, 5.09, -1.61, RED, 0.66)
        distress = label("!", 5.09, -1.61, TEXT, 46)
        home = housing().scale(0.86).move_to(point(2.54, -1.66))
        self.play(shields[1][0].animate.set_fill(GOLD, 0.16),
                  shields[2][0].animate.set_fill(GOLD, 0.30), FadeOut(small), FadeIn(alert),
                  FadeIn(distress), run_time=0.55)
        self.play(FadeIn(shields[2][1]), run_time=0.32)
        self.at("improves housing", lead=0)
        home_ground = focus_plate(2.28, 1.39, 2.54, -1.66, GOLD, 0.41)
        self.play(Create(home), FadeIn(home_ground), run_time=0.65)
        self.at("or procedures")
        relief = cross().move_to(point(3.96, -1.58))
        self.play(Create(relief), run_time=0.50)
        self.at("lower distress")
        self.play(FadeOut(alert), distress.animate.set_color(RED), run_time=0.90)
        self.at("distress can make")
        message = label("Distress can affect results", -1.87, -1.62, TEXT, 32)
        result_ground = focus_plate(5.48, 0.94, -1.87, -1.62, RED, 0.38)
        self.play(FadeIn(message), FadeIn(result_ground), run_time=0.65)
        self.at("less reliable")
        self.play(result_ground.animate.set_fill("#564044"), run_time=0.73)
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        self.add(*detail(1))
        question, shields, mice, home = prediction(6)
        self.at("test the 3rs")
        self.play(LaggedStart(*[FadeIn(shield) for shield in shields], lag_ratio=0.20), run_time=1.15)
        self.at("suppose a study")
        self.play(FadeIn(mice, shift=RIGHT * 0.35), run_time=1.07)
        self.at("same tasks and care", lead=0.45)
        care = focus_plate(2.61, 1.53, 2.49, -1.66, GOLD, 0.50)
        self.play(Create(home), FadeIn(care), run_time=0.9)
        self.at("better planning")
        self.play(mice.animate.arrange_in_grid(rows=2, cols=3, buff=(0.25, 0.20)).move_to(point(-1.55, -1.64)),
                  FadeOut(care), run_time=1.12)
        self.at("use fewer animals")
        small = prediction()[2]
        self.play(ReplacementTransform(mice, small), run_time=1.07)
        self.at("sound repeatable findings")
        valid = check(TEAL, 0.51).move_to(point(0.12, -1.67))
        evidence = focus_plate(4.56, 1.28, -1.28, -1.64, TEAL, 0.48)
        self.play(Create(valid), FadeIn(evidence), run_time=0.71)
        self.at("which of the 3rs", lead=0.55)
        self.play(FadeOut(evidence), FadeOut(valid), FadeIn(question), run_time=0.73)
        for cue, shield in zip(("replacement", "reduction", "refinement"), shields):
            self.at(cue, lead=0.25)
            self.play(shield[0].animate.set_fill(GOLD, 0.50), shield[1].animate.set_color(TEXT),
                      run_time=0.36)
        self.wait(0.60)
        backing = question_backing()
        backing.set_fill(opacity=0)
        self.add(backing)
        self.play(*[shield[0].animate.set_fill(GOLD, 0.23) for shield in shields],
                  *[shield[1].animate.set_color(GOLD) for shield in shields],
                  backing.animate.set_fill(opacity=1), rate_func=linear, run_time=0.76)
        self.finish()


class S06PredictPause(NarratedScene):
    def construct(self):
        question, shields, mice, home = prediction()
        self.add(*detail(1), question_backing(), question, *shields, mice, home)
        self.wait(self.narration_s)


class S07Reveal(SpokenScene):
    def construct(self):
        frame, stage = detail(1)
        question, shields, mice, home = prediction()
        backing = question_backing()
        self.add(frame, stage, backing, question, *shields, mice, home)
        self.at("reduction")
        self.play(FadeOut(question), FadeOut(backing), shields[0].animate.set_color(GREY),
                  shields[2].animate.set_color(GREY), shields[1][0].animate.set_fill(GOLD, 0.86),
                  shields[1][1].animate.set_color(BG), run_time=0.88)
        self.at("no other method")
        card = protocol(2.77, 0.54, 2.03, 2.50)
        card.outline.set_fill(PAPER, 0.37)
        self.play(FadeOut(shields[0]), FadeOut(shields[2]), run_time=0.40)
        self.play(FadeIn(card, shift=LEFT * 0.25),
                  shields[1].animate.move_to(point(0.07, 0.54)), run_time=0.79)
        self.at("their care and tasks")
        care = focus_plate(2.61, 1.53, 2.49, -1.66, GOLD, 0.50)
        self.play(FadeIn(care), run_time=0.71)
        self.at("better planning")
        accepted = check(TEXT, 0.50).move_to(point(0.13, -1.64))
        evidence = focus_plate(3.58, 1.42, -1.27, -1.64, TEAL, 0.46)
        self.play(Create(accepted), FadeIn(evidence), run_time=1.04)
        self.at("valid data")
        self.play(evidence.animate.set_fill("#2c626a"), run_time=0.88)
        bands, wide = overview()
        caretakers, welfare, reporting = animal_safeguards()
        self.at("ethical science", lead=0.52)
        self.play(FadeOut(frame), FadeOut(care), FadeOut(evidence),
                  FadeOut(VGroup(stage, mice, home, accepted, shields[1], card)),
                  run_time=0.41)
        self.play(FadeIn(bands), FadeIn(wide), run_time=0.60)
        self.at("protects welfare")
        self.play(FadeIn(caretakers), FadeIn(welfare), FadeIn(path_focus(0, ANIMAL_Y, GOLD)),
                  run_time=0.87)
        self.at("reports honestly")
        self.play(FadeIn(reporting), FadeIn(path_focus(4.25, ANIMAL_Y, PURPLE)), run_time=0.72)
        self.at("verifies real understanding")
        signed = paper(0.65, 0.71, 1, TEAL, signed=True).move_to(point(1.69, HUMAN_Y - 0.11))
        self.play(FadeIn(signed, shift=RIGHT * 0.27), FadeIn(path_focus(0, HUMAN_Y, TEAL)),
                  run_time=0.74)
        self.finish()


class S08HonestReporting(SpokenScene):
    def construct(self):
        self.add(*detail(2))
        review = integrity_gate()
        card = protocol(-4.75, -0.34, 1.7, 2.23)
        published = published_page()
        self.add(review, card)
        self.at("duties continue")
        self.play(card.animate.move_to(point(-1.86, -0.34)), run_time=1.04)
        self.at("after testing ends")
        self.play(review.door.animate.become(gate(PURPLE, 0, -0.28, 1.60, 3.02, True).door),
                  run_time=0.64)
        self.at("others rely on", lead=0.24)
        self.play(ReplacementTransform(card, published), run_time=1.32)
        pub_title = label("Published findings", 3.50, 1.54, PAPER, 30)
        self.at("published findings")
        self.play(FadeIn(pub_title), run_time=0.53)
        self.at("ethics codes forbid")
        self.play(review.door.animate.become(integrity_gate().door), run_time=0.70)
        previous = None
        for cue, name in (("fabricating or making", "Fabricating (made up)"),
                          ("falsifying or distorting", "Falsifying (distorted)")):
            self.at(cue, lead=0.36)
            stamp = boxed_label(name, RED, 29, pad=0.36, fill_opacity=0.48)
            stamp.label.set_color(TEXT)
            stamp.move_to(point(-4.08, -0.30))
            self.play(swap(previous, stamp, run_time=0.50) if previous else FadeIn(stamp),
                      run_time=0.53)
            stop_x = review.get_left()[0] - stamp.width / 2 - 0.22
            self.play(stamp.animate.move_to(point(stop_x, -0.30)), run_time=0.81)
            self.play(review.door.animate.set_fill(PURPLE, 0.65 if previous is None else 0.30),
                      run_time=0.65)
            previous = stamp
        self.at("researchers must take")
        self.play(FadeOut(previous), FadeOut(review), FadeOut(pub_title), run_time=0.62)
        self.play(published.animate.move_to(point(1.85, -0.09)), run_time=1.21)
        self.at("significant published errors")
        crack = stroke_path([(2.17, 0.53), (1.97, 0.20), (2.20, 0.14),
                             (2.00, -0.18), (2.20, -0.38)], RED, 6)
        self.play(Create(crack), published.outline.animate.set_fill("#A65D5B", 0.68), run_time=1.16)
        correction = boxed_label("Correction", PURPLE, 32, pad=0.5, fill_opacity=0.30)
        notice = boxed_label("Error notice", PURPLE, 32, pad=0.5, fill_opacity=0.30)
        withdrawn = boxed_label("Withdrawn", RED, 30).move_to(point(1.85, -2.18))
        for box in (correction, notice):
            box.label.set_color(TEXT)
            box.move_to(point(-1.63, 0.47)).align_to(point(-0.29, 0.47), RIGHT)
        connector = Line(point(-0.12, 0.47), point(0.56, 0.47), color=PURPLE, stroke_width=3)
        self.at("publish a correction", lead=0.1)
        self.play(FadeIn(correction, shift=RIGHT * 0.12), Create(connector),
                  published.outline.animate.set_fill(PAPER, 0.40), run_time=0.72)
        self.at("error notice")
        self.play(swap(correction, notice, run_time=0.72))
        self.at("a retraction")
        self.play(FadeOut(notice), FadeOut(connector), FadeOut(crack),
                  published.animate.fade(0.68), run_time=0.46)
        self.play(FadeIn(withdrawn, shift=UP * 0.15), run_time=0.55)
        self.finish()


class S09ComprehensionGap(SpokenScene):
    def construct(self):
        self.add(*detail(0))
        consent = ribbon(-3.25, -2.32, 2.40, 0.58)
        slip = trial_form()
        slip_title = label("Consent form", -3.25, 1.42, TEAL, 31)
        self.at("back with human")
        self.add(consent)
        self.play(FadeIn(slip, shift=UP * 0.45), run_time=1.36)
        self.at("understanding the study")
        self.play(FadeIn(slip_title), slip.outline.animate.set_fill(TEAL, 0.48), run_time=0.92)
        self.at("freely agreeing")
        signature = focus_plate(3.85, 0.79, -3.25, -2.28, TEAL, 0.50)
        self.play(FadeIn(signature), run_time=1.19)
        self.at("pooled consent data")
        axis = DoubleArrow(point(-0.34, -0.31), point(5.72, -0.31), buff=0,
                           color=TEAL, stroke_width=5, tip_length=0.23)
        blocks = VGroup(*[paper(0.52, 0.68, 2, TEAL).move_to(point(x, 0.31)) for x in (0.92, 2.68, 4.44)])
        timeline = focus_plate(6.36, 1.63, 2.68, 0.09, TEAL, 0.24)
        self.play(TransformFromCopy(slip, blocks), GrowFromCenter(axis), FadeIn(timeline), run_time=1.65)
        self.at("103 studies")
        count = label("103 consent studies", 2.68, 1.42, TEAL, 32)
        self.play(FadeIn(count), run_time=0.58)
        self.at("clinical trials", lead=0.28)
        trial_title = label("Clinical trial consent", -3.25, 1.42, TEAL, 31)
        self.play(swap(slip_title, trial_title, run_time=0.62))
        self.at("three decades")
        span = label("Three decades", 2.68, -1.04, TEXT)
        ticks = VGroup(*[
            Line(point(x, -0.41), point(x, -0.22), color=TEXT, stroke_width=4)
            for x in (0.92, 2.68, 4.44)
        ])
        self.play(FadeIn(span), timeline.animate.set_fill("#295c65"),
                  LaggedStart(*[Create(tick) for tick in ticks], lag_ratio=0.32), run_time=1.0)
        self.at("found gaps")
        q = label("?", -1.50, -0.36, TEXT, 63)
        gap_plate = focus_plate(1.16, 1.19, -1.50, -0.36, RED, 0.57)
        self.play(FadeIn(q, shift=UP * 0.25), FadeIn(gap_plate),
                  slip.outline.animate.set_fill(TEAL, 0.19), run_time=0.84)
        self.at("no clear evidence", lead=0.12)
        summary = label("No clear improvement\nover time", 2.68, -1.92, TEXT, 29)
        self.play(FadeIn(summary), run_time=0.81)
        self.finish()


class S10PlainChecks(SpokenScene):
    def construct(self):
        self.add(*detail(0), ribbon(-3.25, -2.32, 2.40, 0.58))
        form = trial_form()
        self.add(form)
        survey = paper(1.75, 1.49, 2).move_to(point(3.25, -0.34))
        med_label = label("Medical trial forms", -3.25, 1.51, TEAL, 32)
        survey_label = label("Short psychology surveys", 3.25, 1.51, PAPER, 32)
        self.at("keep one boundary")
        self.play(form.outline.animate.set_fill(TEAL, 0.45), run_time=1.44)
        self.at("medical trial forms", lead=0.5)
        self.play(FadeIn(med_label), run_time=0.55)
        self.at("often longer")
        self.play(form.animate.stretch_to_fit_height(2.90), run_time=1.32)
        self.at("more technical")
        self.play(form.lines.animate.set_color(TEXT), run_time=0.66)
        self.at("short psychology surveys", lead=0.62)
        self.play(FadeIn(survey, shift=UP * 0.33), run_time=0.62)
        self.play(FadeIn(survey_label), run_time=0.50)
        self.at("exact rates may differ")
        caveat = caption("Rates may differ", color=TEXT, y=-1.91).set_x(3.25)
        self.play(FadeIn(caveat), survey.outline.animate.set_fill(PAPER, 0.50), run_time=0.74)
        self.at("picture a plain")
        plain = paper(2.23, 2.53, 3, TEAL).move_to(point(-3.25, -0.34))
        plain_label = label("Plain-language form", -3.25, 1.51, TEAL, 32)
        self.play(FadeOut(VGroup(survey, survey_label, med_label, caveat)), run_time=0.46)
        self.play(ReplacementTransform(form, plain), run_time=0.84)
        self.play(FadeIn(plain_label), run_time=0.48)
        volunteer = person(TEAL, 2.5).move_to(point(1.42, -0.63))
        bubble = panel(2.85, 1.38, TEAL, "#2c636b").move_to(point(3.62, 0.73))
        words = VGroup(*[Line(point(2.65, yy), point(right, yy), color=TEXT, stroke_width=4)
                         for yy, right in ((0.93, 3.89), (0.72, 3.49), (0.51, 3.75))])
        self.at("asking a volunteer")
        self.play(FadeIn(volunteer), run_time=0.64)
        self.at("explain a detail")
        self.play(FadeIn(bubble), LaggedStart(*[Create(line) for line in words], lag_ratio=0.3),
                  run_time=1.13)
        self.at("reveal confusion")
        gap = label("?", 4.39, 0.72, RED, 43)
        self.play(FadeIn(gap, shift=UP * 0.18), bubble.animate.set_fill("#67303c").set_stroke(RED),
                  run_time=0.66)
        self.finish()


class S11ReturnHandoff(SpokenScene):
    def construct(self):
        bands, world = overview()
        guardians = animal_safeguards()
        animal_review = path_focus(-4.25, ANIMAL_Y, BLUE)
        three_rs = path_focus(0, ANIMAL_Y, GOLD)
        correction = path_focus(4.25, ANIMAL_Y, PURPLE)
        understanding = path_focus(0, HUMAN_Y, TEAL)
        self.add(bands, world)
        self.at("safeguards must hold")
        self.play(LaggedStart(*[FadeIn(obj, shift=UP * 0.14) for obj in guardians], lag_ratio=0.30),
                  run_time=2.0)
        self.at("humane animal review")
        self.play(FadeIn(animal_review), FadeIn(three_rs), run_time=1.07)
        self.at("honest error correction")
        self.play(FadeIn(correction), run_time=1.10)
        self.at("plain language checks")
        receipt = paper(0.65, 0.74, 1, TEAL, signed=True).move_to(point(-2.65, HUMAN_Y - 0.11))
        self.play(FadeIn(receipt, shift=RIGHT * 0.33), FadeIn(understanding), run_time=1.12)
        self.at("trustworthy science together")
        self.play(Indicate(world[0], color=TEXT, scale_factor=1.01), run_time=1.08)
        self.at("next inspect the table")
        self.play(FadeOut(bands), FadeOut(VGroup(world, receipt, *guardians)),
                  *(FadeOut(plate) for plate in (animal_review, three_rs, correction, understanding)),
                  run_time=0.54)
        preview = panel(8.9, 4.32, TEAL).move_to(point(0, -0.05))
        ledger = Ledger([], title="Consent study findings", top_left=(-3.89, 1.46), width=7.78, size=34)
        rules = VGroup(*[Line(point(-3.89, y), point(3.89, y), color=GREY, stroke_width=2)
                         for y in (0.35, -0.50, -1.35)])
        divider = Line(point(0.93, 0.94), point(0.93, -1.68), color=GREY, stroke_width=2)
        self.play(FadeIn(preview), FadeIn(ledger), run_time=0.60)
        self.at("which consent ideas")
        self.play(LaggedStart(*[Create(rule) for rule in rules], lag_ratio=0.25),
                  Create(divider), run_time=2.10)
        self.finish()


class S12End(EndCard):
    LINE = "Ethical science protects animals, reports honestly, and checks real understanding."
