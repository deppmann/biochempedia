"""Chapter 2 of Stereotypes, Fairness and Speaking Up.

Colour map from chapter 1: GOLD for fast labels, TEAL for the individual
and their facts, BLUE for the group or sample, RED for exclusion or conflict,
GREEN for fair action, and GREY for silent witnesses.
"""

from bp_parts import *


COURT = "#294653"
SIDELINE = "#30384A"
BOARD = "#263b48"
ROAD = "#253445"
PAUSE_SECONDS = 4.5
QUESTION = "Can cameras explain why?"
WITNESS_X = (1.0, 2.1, 3.2, 4.3, 5.4)
STUDENT_AT = (-1.40, 0.25, 0)
STREET_WITNESS = (-0.35, -0.63, 0)
CONFLICT_AT = (1.85, -0.63, 0)
BAR_X = (-2.85, -0.30)


def surface(width, height, at, fill=BOARD, stroke=BLUE):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.22,
        fill_color=fill, fill_opacity=1, stroke_color=stroke,
        stroke_opacity=0.55, stroke_width=2.4,
    ).move_to(at)


def person(color, at, height=1.42, gesture=0):
    """A chapter-wide student silhouette with a separate arm for gestures."""
    head = Dot([0, 0.61, 0], radius=0.19, color=color)
    shirt = RoundedRectangle(
        width=0.53, height=0.62, corner_radius=0.17,
        fill_color=color, fill_opacity=0.30, stroke_color=color, stroke_width=3.5,
    ).move_to([0, 0.04, 0])
    limbs = VGroup(
        Line([-0.20, 0.16, 0], [-0.43, -0.15 + max(0, gesture), 0]),
        Line([0.20, 0.16, 0], [0.43, -0.15 + max(0, -gesture), 0]),
        Line([-0.13, -0.23, 0], [-0.25, -0.63, 0]),
        Line([0.13, -0.23, 0], [0.25, -0.63, 0]),
    ).set_stroke(color, 4.5)
    return VGroup(limbs, shirt, head).set_height(height).move_to(at)


def gym():
    """Rebuild the same half-court, closed circle and five witnesses."""
    left = surface(6.36, 5.48, [-3.25, -0.14, 0], COURT, BLUE)
    right = surface(6.18, 5.48, [3.25, -0.14, 0], SIDELINE, GREY)
    floor = VGroup(left, right)
    lane = VGroup(
        Rectangle(width=2.12, height=1.14).move_to([-4.40, 1.87, 0]),
        Line([-4.92, 2.32, 0], [-3.88, 2.32, 0]),
        Circle(radius=0.21).move_to([-4.40, 2.08, 0]),
        Line([-6.17, -1.68, 0], [-0.34, -1.68, 0]),
    ).set_stroke(BLUE, 2, opacity=0.47)
    bench = VGroup(*[
        Rectangle(width=5.62, height=0.24, stroke_width=0, fill_color="#465269", fill_opacity=1)
        .move_to([3.25, y, 0])
        for y in (-2.20, -1.83, 0.41)
    ])
    lines = VGroup(lane, bench)
    group = Circle(
        radius=1.45, color=BLUE, stroke_width=4.5, fill_color=BLUE, fill_opacity=0.11,
    ).move_to([-4.42, 0.03, 0])
    players = VGroup(
        person(BLUE, [-4.98, 0.06, 0], 1.23),
        person(BLUE, [-3.93, 0.06, 0], 1.23),
    )
    student = person(TEAL, STUDENT_AT, 1.59)
    barrier = RoundedRectangle(
        width=0.20, height=2.18, corner_radius=0.09,
        color=RED, stroke_width=3.0, fill_color=RED, fill_opacity=0.60,
    ).move_to([-2.59, 0.08, 0])
    witnesses = VGroup(*[person(GREY, [x, -0.72, 0]) for x in WITNESS_X])
    return floor, lines, group, players, student, barrier, witnesses, scope_tag()


def opened_circle():
    return Arc(
        radius=1.45, start_angle=PI / 5, angle=TAU - 2 * PI / 5,
        arc_center=[-4.42, 0.03, 0], color=BLUE, stroke_width=4.5,
    )


def lab():
    room = surface(6.36, 5.48, [-3.25, -0.14, 0], SIDELINE, GREY)
    instrument = surface(6.18, 5.48, [3.25, -0.14, 0])
    wisps = VGroup(*[
        Ellipse(width=w, height=0.47, stroke_width=0, fill_color=GREY, fill_opacity=0.2)
        .rotate(angle).move_to([x, y, 0])
        for w, angle, x, y in ((4.54, 0.08, -3.35, 1.10), (4.28, -0.09, -2.84, 0.53),
                               (3.46, 0.05, -3.17, -1.91))
    ])
    return VGroup(room, instrument), wisps


def chance_gauge(tracker):
    gauge = dial(tracker, [3.22, -0.29, 0], radius=2.00,
                 label="Chance of stepping in", color=GREEN)
    gauge.remove(gauge[3])  # The narration gives a direction and no measured probability.
    gauge[0].set_stroke(width=22, opacity=0.48)
    gauge[1].add_updater(lambda arc: arc.set_stroke(width=22))
    gauge[2].add_updater(lambda needle: needle.set_stroke(width=8))
    return gauge


def street():
    """Rebuild the overhead camera view, including the unrevealed event."""
    blocks = surface(12.70, 5.48, [-0.03, -0.14, 0], COURT, BLUE)
    roadway = Rectangle(
        width=12.30, height=1.79, stroke_width=0, fill_color=ROAD, fill_opacity=1,
    ).move_to([-0.04, -0.59, 0])
    lanes = VGroup(*[
        DashedLine([-6.01, y, 0], [6.0, y, 0], dash_length=0.27,
                   color=GREY, stroke_width=2, stroke_opacity=0.53)
        for y in (-1.34, 0.15)
    ])
    corners = VGroup()
    for dx in (-1, 1):
        for dy in (-1, 1):
            corner = np.array([dx * 5.85, -0.22 + dy * 2.22, 0])
            corners.add(VMobject(color=BLUE, stroke_width=3).set_points_as_corners([
                corner - dx * RIGHT * 0.61, corner, corner - dy * UP * 0.42,
            ]))
    badge = boxed_label("219 public conflicts", BLUE, size=30).move_to([-3.95, 3.36, 0])
    field = surface(4.55, 1.75, [1.37, -0.61, 0], "#3A5B70", BLUE)
    witness = person(GREY, STREET_WITNESS, 1.18)
    conflict = Dot(CONFLICT_AT, radius=0.31, color=RED)
    event_ring = Circle(radius=0.62, color=RED, stroke_width=3).move_to(CONFLICT_AT)
    return blocks, VGroup(roadway, lanes, corners), badge, field, witness, VGroup(event_ring, conflict), scope_tag()


def camera_question():
    question = question_card(QUESTION, y=3.15, size=33, left=0.35, max_w=5.2)
    tile = boxed_label("?", GOLD, size=90, box=(1.94, 1.76)).move_to([4.76, -0.62, 0])
    tile.box.set_fill("#86652D", 1)
    tile.label.set_color(TEXT)
    return question, tile


def map_pin(x, y):
    point = [x, y - 0.5, 0]
    stem = Polygon(
        [x - 0.25, y - 0.13, 0], point, [x + 0.25, y - 0.13, 0],
        stroke_width=0, fill_color=BLUE, fill_opacity=1,
    )
    top = Dot([x, y, 0], radius=0.28, color=BLUE)
    cutout = Dot([x, y + 0.02, 0], radius=0.10, color=COURT)
    return VGroup(stem, top, cutout)


def city_pins(x_positions, y):
    names = ("Lancaster", "Amsterdam", "Cape Town")
    pins = VGroup(*[map_pin(x, y) for x in x_positions])
    labels = VGroup(*[
        T(name, 28).move_to([x, y - 0.79, 0])
        for x, name in zip(x_positions, names)
    ])
    return pins, labels


def shouting():
    center = np.array([3.25, 1.30, 0])
    tips = [
        center + r * np.array([1.26 * np.cos(a), np.sin(a), 0])
        for r, a in zip((0.95, 0.55) * 8, np.linspace(0, TAU, 16, endpoint=False))
    ]
    burst = Polygon(*tips, color=RED, stroke_width=4.5, fill_color=RED, fill_opacity=0.83)
    slash = Line(center + [-0.88, -0.63, 0], center + [0.88, 0.63, 0],
                 color=TEXT, stroke_width=12)
    return burst, slash


def action_label(text):
    result = boxed_label(text, GREEN, size=30, box=(3.92, 0.88)).move_to([3.06, 1.92, 0])
    result.box.set_fill("#415F46", 1)
    return result


def clipboard():
    body = surface(5.72, 5.05, [0, -0.06, 0], "#3D684D", GREEN)
    clip = RoundedRectangle(
        width=1.40, height=0.45, corner_radius=0.13,
        color=GREEN, stroke_width=2.8, fill_color=GREEN, fill_opacity=0.56,
    ).move_to([0, 2.44, 0])
    heading = T("Advocacy", 42, GREEN, weight=BOLD).move_to([0, 3.22, 0])
    paper = surface(4.57, 4.20, [0, -0.13, 0], "#20382D", GREEN)
    sheet = T("Open tryout sheet", 32).move_to([0, 1.44, 0])
    rows = VGroup()
    selected = VGroup()
    for y in (0.62, -0.21, -1.04, -1.87):
        rows.add(VGroup(
            Square(side_length=0.33, color=GREEN, stroke_width=2.6).move_to([-1.77, y, 0]),
            Line([-1.25, y, 0], [1.80, y, 0], color=TEAL, stroke_width=3),
        ))
    for y in (0.62, -0.21):
        selected.add(Rectangle(
            width=4.05, height=0.59, stroke_width=0, fill_color="#4A7054", fill_opacity=1,
        ).move_to([0, y, 0]).set_z_index(1))
    checks = VGroup(*[
        VMobject(color=GREEN, stroke_width=4.5).set_points_as_corners([
            [-1.87, y, 0], [-1.79, y - 0.07, 0], [-1.67, y + 0.09, 0],
        ])
        for y in (0.62, -0.21)
    ])
    rows.set_z_index(2)
    checks.set_z_index(3)
    return body, clip, heading, paper, sheet, rows, selected, checks


def chart_board():
    return surface(12.55, 5.80, [0, -0.11, 0])


def chart_title(text):
    return T(text, 37, BLUE, weight=BOLD).move_to([0, 3.29, 0])


def survey():
    board = chart_board()
    axis = Plot(
        box=(-1.76, 5.20, -2.37, 2.50), xr=(0, 20), yr=(0.35, 3.65),
        xticks=[(v, f"{v}%") for v in range(0, 21, 5)], size=28, color=TEXT, stroke=2.4,
    )
    tracks, bars, labels, values = VGroup(), VGroup(), VGroup(), VGroup()
    data = (("Rumors", 13.0), ("Teased, name-called,\nor insulted", 11.9),
            ("Excluded on purpose", 3.7))
    for row, (label, value) in zip((3, 2, 1), data):
        start, end = axis.pt(0, row), axis.pt(20, row)
        tracks.add(Rectangle(width=end[0] - start[0], height=0.82, stroke_width=0,
                             fill_color=BLUE, fill_opacity=0.14).move_to((start + end) / 2))
        edge = axis.pt(value, row)
        bars.add(Rectangle(width=edge[0] - start[0], height=0.82, stroke_width=0,
                           fill_color=RED, fill_opacity=0.88).move_to((start + edge) / 2))
        label_fill = Rectangle(width=4.09, height=0.92, stroke_width=0,
                               fill_color="#43647A", fill_opacity=1).move_to([-4.03, start[1], 0])
        label_text = T(label, 28, line_spacing=0.8).move_to([-5.89, start[1], 0], aligned_edge=LEFT)
        labels.add(VGroup(label_fill, label_text))
        values.add(M(f"{value:.1f}%", 32, RED).move_to(edge + RIGHT * 0.29, aligned_edge=LEFT))
    return board, axis, tracks, bars, labels, values


def percent_scale():
    board = chart_board()
    axis = Plot(
        box=(-4.72, 1.11, -2.27, 2.22), xr=(0, 1), yr=(0, 100),
        yticks=[(v, f"{v}%") for v in range(0, 101, 25)], size=28, color=TEXT, stroke=2.4,
    )
    return board, axis


def column(axis, x, value=100, color=BLUE, track=False):
    bottom = axis.pt(0, 0)[1]
    top = axis.pt(0, value)[1]
    return Rectangle(
        width=1.78, height=top - bottom, stroke_color=BLUE, stroke_width=2 if track else 0,
        stroke_opacity=0.55, fill_color=color, fill_opacity=0.19 if track else 0.88,
    ).move_to([x, (bottom + top) / 2, 0])


def column_value(bar, value, color=TEXT):
    return M(value, 32, color).next_to(bar, UP, buff=0.24)


def example_value(bar, value):
    return M(value, 32, BG).move_to(bar.get_top() + DOWN * 0.35)


def subtraction():
    terms = VGroup(*[M(part, 37, GOLD) for part in ("50", "−", "40", "=", "10")])
    return terms.arrange(RIGHT, buff=0.22).move_to([3.69, 1.28, 0])


def difference(axis):
    low, high = (axis.pt(0, v)[1] for v in (40, 50))
    x = 1.51
    bracket = VMobject(color=GOLD, stroke_width=4).set_points_as_corners([
        [x - 0.21, low, 0], [x, low, 0], [x, high, 0], [x - 0.21, high, 0],
    ])
    leader = Line([x, (low + high) / 2, 0], [x + 0.45, (low + high) / 2, 0],
                  color=GOLD, stroke_width=3)
    gap = T("10 percentage\npoints", 31, GOLD, line_spacing=0.84)
    gap.next_to(leader, RIGHT, buff=0.24)
    strip = Rectangle(width=1.78, height=high - low, stroke_width=0,
                      fill_color=GOLD, fill_opacity=0.82).move_to([BAR_X[1], (low + high) / 2, 0])
    return VGroup(bracket, leader, strip), gap


def telling_labels():
    year = boxed_label("One school year", BLUE, size=30, box=(4.03, 0.72)).move_to([3.36, -0.10, 0])
    ages = boxed_label("Ages 12 to 18", BLUE, size=30, box=(4.03, 0.72)).move_to([3.36, -1.75, 0])
    for limit in (year, ages):
        limit.box.set_fill("#456781", 1)
        limit.label.set_color(TEXT)
    population = telling_card("Bullied students\nwho told", "#364E63")
    return chart_title("Telling a school adult"), population, year, ages


def telling_card(text, fill):
    card = surface(4.15, 1.36, [3.36, 1.31, 0], fill)
    label = T(text, 34, line_spacing=0.8).move_to(card)
    return VGroup(card, label)


def survey_cohorts():
    note = boxed_label("Different students by grade", BLUE, size=28, box=(4.91, 0.65))
    note.move_to([3.36, -0.94, 0])
    note.box.set_fill("#456781", 1)
    note.label.set_color(TEXT)
    return note


class S00LinkAndQuestion(SpokenScene):
    def construct(self):
        parts = gym()
        floor, lines, group, players, student, barrier, witnesses, tag = parts
        self.add(*parts)
        highlight = RoundedRectangle(
            width=5.60, height=2.01, corner_radius=0.23,
            color=GREY, stroke_width=3.2, fill_color="#515E74", fill_opacity=1,
        ).move_to([3.20, -0.66, 0]).set_z_index(1)
        witnesses.set_z_index(2)
        self.at("five classmates")
        self.play(FadeIn(highlight), run_time=1.15)
        self.at("was left out")
        self.play(barrier.animate.stretch(2.35, 0).set_fill(RED, 1), run_time=0.70)
        self.at("fast labels")
        label = boxed_label("Fast label", GOLD, size=36, box=(3.7, 0.78)).move_to([-3.37, 3.25, 0])
        label.box.set_fill("#74552A", 1)
        self.play(FadeOut(highlight), FadeIn(label), run_time=0.74)
        self.at("checking individual facts")
        facts = boxed_label("Individual facts", TEAL, size=36, box=(3.7, 0.78)).move_to(label)
        facts.box.set_fill("#244F54", 1)
        self.play(swap(label, facts, run_time=0.59))
        self.at("can interrupt")
        self.play(
            barrier.animate.stretch_to_fit_height(0.38, about_point=barrier.get_bottom()).set_color(GREEN),
            run_time=1.05,
        )
        self.at("how could the witnesses")
        mark = T("?", 100, GOLD).move_to([3.20, 1.42, 0])
        self.play(
            GrowFromCenter(mark), FadeOut(facts),
            Transform(barrier, gym()[5]), run_time=1.06,
        )
        self.finish()


class S01Title(TitleCard):
    LESSON = "Stereotypes, Fairness and Speaking Up"
    TITLE = "Speaking Up and Reading School Data"

    def construct(self):
        self.add(*gym())
        title = T(self.TITLE, 46, TEXT, font=TITLE_FONT).move_to([0, 3.24, 0])
        self.play(FadeIn(title), run_time=0.40)
        self.wait(1.60)


class S02Hesitation(SpokenScene):
    def construct(self):
        parts = gym()
        floor, lines, group, players, student, barrier, witnesses, tag = parts
        self.add(*parts)
        bracket = VGroup(*[
            VMobject(color=GREY, stroke_width=3.5).set_points_as_corners([
                [1.03, y + dy * 0.13, 0], [1.03, y, 0],
                [5.40, y, 0], [5.40, y + dy * 0.13, 0],
            ])
            for y, dy in ((-1.62, 1), (0.21, -1))
        ])
        self.at("anyone who sees")
        self.play(Create(bracket), run_time=1.76)
        self.at("is a bystander")
        bystanders = T("Bystanders", 40, TEXT, weight=BOLD).move_to([3.20, 3.17, 0])
        self.play(FadeIn(bystanders), floor[1].animate.set_fill("#43516B", 1), run_time=0.68)
        self.at("many worry")
        target_at = [1.55, 1.86, 0]
        target = VGroup(*[
            Circle(radius=r, color=RED, stroke_width=3.4).move_to(target_at)
            for r in (0.45, 0.27, 0.09)
        ])
        target[0].scale(1.30).set_fill(RED, 0.55)
        self.play(FadeIn(target, scale=0.54), run_time=0.95)
        self.at("next target")
        target_label = T("Next target", 24, RED).move_to([1.55, 0.98, 0])
        self.play(FadeIn(target_label), run_time=0.47)
        self.at("losing their place")
        ring = Circle(radius=0.58, color=BLUE, stroke_width=3.5, fill_color=BLUE,
                      fill_opacity=0.53).move_to([4.25, 1.86, 0])
        self.play(FadeIn(ring, scale=0.60), run_time=0.44)
        self.play(ring.animate.shift(RIGHT * 0.40), run_time=0.44)
        self.at("place in the group", lead=0.04)
        ring_label = T("Place in the group", 24, BLUE).move_to([4.65, 0.98, 0])
        self.play(FadeIn(ring_label), run_time=0.57)

        self.at("in lab studies")
        room, fog = lab()
        solo = person(GREY, [-3.41, -0.53, 0], 1.73)
        self.play(
            Transform(floor, room), ReplacementTransform(lines, fog),
            FadeOut(group), FadeOut(players), FadeOut(student), FadeOut(barrier),
            FadeOut(witnesses), FadeOut(bystanders), FadeOut(bracket),
            FadeOut(target), FadeOut(target_label), FadeOut(ring), FadeOut(ring_label),
            FadeIn(solo), run_time=1.56,
        )
        self.at("unclear but safe")
        lab_label = T("Unclear lab scene", 32, TEXT).move_to([-3.24, 3.15, 0])
        self.play(FadeIn(lab_label), run_time=0.55)
        prob = ValueTracker(0.76)
        gauge = chance_gauge(prob)
        self.play(FadeIn(gauge), run_time=0.57)
        self.at("other witnesses nearby")
        nearby = VGroup(
            person(GREY, [-5.17, -0.53, 0], 1.49),
            person(GREY, [-1.58, -0.53, 0], 1.49),
        )
        self.play(
            LaggedStart(FadeIn(nearby[0], shift=RIGHT * 0.62),
                        FadeIn(nearby[1], shift=LEFT * 0.62), lag_ratio=0.58), run_time=1.12,
        )
        self.at("can lower")
        self.play(prob.animate.set_value(0.30), run_time=2.05)
        self.at("of stepping in")
        self.play(FadeOut(lab_label), run_time=0.49)
        self.finish()


class S03Predict(SpokenScene):
    def construct(self):
        room, fog = lab()
        prob = ValueTracker(0.30)
        gauge = chance_gauge(prob)
        people = VGroup(
            person(GREY, [-3.41, -0.53, 0], 1.73),
            person(GREY, [-5.17, -0.53, 0], 1.49),
            person(GREY, [-1.58, -0.53, 0], 1.49),
        )
        blocks, streets, badge, field, witness, conflict, tag = street()
        self.add(room, fog, gauge, people, tag)
        self.at("now move from")
        self.play(FadeOut(gauge), FadeOut(people), run_time=0.51)
        self.play(
            ReplacementTransform(room, blocks), FadeOut(fog),
            FadeIn(streets), run_time=1.86,
        )
        self.at("security camera videos")
        self.play(FadeIn(field, scale=0.62), run_time=0.94)
        self.play(Create(conflict[0]), FadeIn(conflict[1]), run_time=0.78)
        self.at("219 real public")
        self.play(FadeIn(badge), run_time=0.65)
        self.at("across three cities")
        pins, names = city_pins((-4.29, -1.42, 2.80), 1.74)
        self.play(LaggedStart(*[GrowFromCenter(p) for p in pins], lag_ratio=0.36), run_time=0.94)
        self.play(FadeIn(names), run_time=0.43)
        self.at("they counted clips")
        self.play(FadeOut(pins), FadeOut(names), run_time=0.51)
        self.play(FadeIn(witness, shift=RIGHT * 0.64),
                  field.animate.set_fill("#49677B", 1), run_time=1.36)
        self.at("could the cameras")
        question, tile = camera_question()
        self.play(FadeIn(question), run_time=0.72)
        self.at("chose to help", lead=-0.60)
        self.play(FadeIn(tile, scale=0.44), run_time=1.18, rate_func=linear)
        self.finish()


class S04PredictPause(Scene):
    def construct(self):
        config.background_color = BG
        self.camera.background_color = BG
        blocks, streets, badge, field, witness, conflict, tag = street()
        field.set_fill("#49677B", 1)
        self.add(blocks, streets, badge, field, conflict, witness, tag, *camera_question())
        self.wait(PAUSE_SECONDS)


class S05Reveal(SpokenScene):
    def construct(self):
        blocks, streets, badge, field, witness, conflict, tag = street()
        field.set_fill("#49677B", 1)
        question, tile = camera_question()
        self.add(blocks, streets, badge, field, conflict, witness, tag, question, tile)
        self.at("the cameras showed")
        answer = T("Shows what happened", 32, BLUE).move_to(question)
        self.play(
            swap(question, answer, run_time=0.72),
            FadeOut(tile, scale=0.65, run_time=0.28, rate_func=linear),
        )
        self.play(
            Transform(witness, person(GREEN, [0.83, -0.61, 0], 1.36, gesture=-0.29)),
            run_time=1.16,
        )
        self.at("couldn't show why")
        unknown = boxed_label("Motive unknown", GOLD, size=30, box=(3.40, 0.81)).move_to([4.43, 1.06, 0])
        unknown.box.set_fill("#6E522C", 1)
        unknown.label.set_color(TEXT)
        self.play(FadeIn(unknown), run_time=0.66)

        self.at("in these clips")
        board = chart_board()
        center = np.array([-2.47, -0.10, 0])
        track = Annulus(inner_radius=1.54, outer_radius=2.19, color=BLUE, fill_opacity=0.20,
                        stroke_width=0).move_to(center)
        self.play(
            ReplacementTransform(blocks, board), FadeOut(streets), FadeOut(witness),
            FadeOut(field), ReplacementTransform(conflict, track), FadeOut(answer), FadeOut(unknown),
            FadeOut(tag), run_time=1.16,
        )
        self.at("at least one bystander")
        result = T("Someone stepped in", 36, GREEN, weight=BOLD).move_to([2.92, 0.75, 0])
        self.play(FadeIn(result), run_time=0.65)
        share = ValueTracker(0)
        sector = always_redraw(lambda: AnnularSector(
            inner_radius=1.54, outer_radius=2.19, start_angle=PI / 2,
            angle=-TAU * max(share.get_value(), 0.0001) / 100,
            color=GREEN, fill_opacity=1, stroke_width=0, arc_center=center,
        ))
        percent = counter("{:.1f}%", share, center, size=53, color=GREEN)
        self.at("90 .9", lead=1.22)
        self.add(sector, percent)
        self.play(share.animate.set_value(90.9), run_time=1.14, rate_func=linear)
        self.remove(percent)
        percent = M("90.9%", 53, GREEN).move_to(center)
        self.add(percent)
        self.at("common in all")
        pins, names = city_pins((0.71, 2.91, 5.11), -0.10)
        self.play(LaggedStart(*[FadeIn(pin) for pin in pins], lag_ratio=0.34), run_time=0.72)
        self.play(FadeIn(names), run_time=0.55)
        self.at("depends on the situation")
        qualifier = T("Depends on the situation", 28).move_to([2.92, -1.78, 0])
        self.play(FadeIn(qualifier), run_time=0.71)

        self.at("the cameras didn't measure")
        floor, lines, group, players, student, barrier, witnesses, tag = gym()
        sector.clear_updaters()
        self.play(
            FadeOut(track), FadeOut(sector), FadeOut(percent),
            FadeOut(pins), FadeOut(names), FadeOut(badge), FadeOut(result), FadeOut(qualifier),
            run_time=0.40,
        )
        self.play(
            ReplacementTransform(board, floor),
            FadeIn(lines), FadeIn(group), FadeIn(players), FadeIn(student), FadeIn(barrier),
            FadeIn(witnesses), FadeIn(tag), run_time=0.96,
        )
        self.at("quiet exclusion at school")
        limit = caption("Quiet exclusion wasn’t measured", size=32, y=3.20).shift(RIGHT * 0.9)
        self.play(FadeIn(limit), run_time=0.56)
        self.finish()


class S06SafeActionsGuiding(SpokenScene):
    def construct(self):
        parts = gym()
        floor, lines, group, players, student, barrier, witnesses, tag = parts
        limit = caption("Quiet exclusion wasn’t measured", size=32, y=3.20).shift(RIGHT * 0.9)
        self.add(*parts, limit)
        burst, slash = shouting()
        self.at("speaking up")
        self.play(FadeOut(limit), Create(burst), run_time=1.25)
        self.at("loud argument")
        self.play(Create(slash), run_time=0.56)
        self.at("bystanders can")
        self.play(FadeOut(burst), FadeOut(slash), run_time=0.59)

        redirect, invite, check_in, tell = [
            action_label(label) for label in (
                "Redirect calmly", "Include classmate", "Check in privately", "Tell trusted adult",
            )
        ]
        self.at("redirect calmly")
        self.play(
            Transform(witnesses[0], person(GREEN, [WITNESS_X[0], -0.68, 0], gesture=-0.52)),
            FadeIn(redirect), run_time=0.66,
        )
        self.at("invite someone in")
        self.play(
            Transform(witnesses[0], person(GREY, [WITNESS_X[0], -0.72, 0])),
            Transform(witnesses[1], person(GREEN, [WITNESS_X[1], -0.60, 0], gesture=0.61)),
            swap(redirect, invite, run_time=0.73), run_time=0.73,
        )
        self.at("check in privately")
        self.play(
            Transform(witnesses[1], person(GREY, [WITNESS_X[1], -0.72, 0])),
            Transform(witnesses[0], person(GREEN, [-0.65, -0.35, 0], gesture=0.28)),
            swap(invite, check_in, run_time=0.78), run_time=0.93,
        )
        self.at("tell a trusted adult")
        adult_at = [5.64, 1.50, 0]
        adult = person(GREEN, adult_at, 1.64)
        self.play(
            Transform(witnesses[0], person(GREY, [WITNESS_X[0], -0.72, 0])),
            Transform(witnesses[4], person(GREEN, [5.37, -0.57, 0], gesture=0.36)),
            FadeIn(adult), swap(check_in, tell, run_time=0.78), run_time=0.93,
        )
        self.at("someone could get hurt")
        self.play(
            Transform(witnesses[4], person(GREEN, [5.37, -0.25, 0], gesture=-0.46)),
            run_time=1.05,
        )
        self.at("mistreatment repeats")
        self.play(Transform(adult, person(GREEN, adult_at, 1.64, gesture=0.41)),
                  run_time=0.85)

        self.at("using accurate facts")
        body, clip, heading, paper, sheet, rows, selected, checks = clipboard()
        self.play(FadeOut(tell.label), run_time=0.29)
        self.play(
            ReplacementTransform(tell.box, body), FadeOut(VGroup(*parts)),
            FadeOut(adult), FadeIn(clip), run_time=1.10,
        )
        self.at("clear messages")
        self.play(FadeIn(paper), run_time=0.49)
        self.play(FadeIn(sheet), LaggedStart(*[Create(row) for row in rows], lag_ratio=0.25),
                  run_time=1.02)
        self.at("is advocacy")
        self.play(FadeIn(heading), run_time=0.75)
        self.at("safe steps and data")
        self.play(LaggedStart(*[
            AnimationGroup(FadeIn(selection), Create(check)) for selection, check in zip(selected, checks)
        ], lag_ratio=0.68), run_time=1.90)
        self.finish()


class S07SurveyForms(SpokenScene):
    def construct(self):
        body, clip, heading, paper, sheet, rows, selected, checks = clipboard()
        self.add(body, clip, heading, paper, sheet, rows, selected, checks)
        board, axis, tracks, bars, labels, values = survey()
        self.at("to see how")
        self.play(
            ReplacementTransform(body, board), FadeOut(clip), FadeOut(heading),
            FadeOut(paper), FadeOut(sheet), FadeOut(rows), FadeOut(selected),
            FadeOut(checks), run_time=1.66,
        )
        self.at("researchers run national surveys")
        self.play(FadeIn(axis), LaggedStart(*[FadeIn(track) for track in tracks], lag_ratio=0.35),
                  run_time=1.72)
        self.at("2022 united states")
        heading = chart_title("2022 U.S. survey")
        self.play(FadeIn(heading), run_time=0.65)
        self.at("sampled ages")
        ages = chart_title("2022 U.S. survey (ages 12–18)")
        self.play(swap(heading, ages, run_time=0.67))
        self.at("13 .0 percent")
        self.play(GrowFromEdge(bars[0], LEFT), run_time=1.18)
        self.play(FadeIn(values[0]), run_time=0.48)
        self.at("subject of rumors")
        self.play(FadeIn(labels[0]), run_time=0.72)
        self.at("11 .9 percent")
        self.play(GrowFromEdge(bars[1], LEFT), run_time=1.00)
        self.play(FadeIn(values[1]), run_time=0.49)
        self.at("teasing name calling")
        self.play(FadeIn(labels[1]), run_time=1.10)
        self.at("3 .7 percent")
        self.play(GrowFromEdge(bars[2], LEFT), run_time=0.99)
        self.play(FadeIn(values[2]), run_time=0.45)
        self.at("exclusion on purpose")
        self.play(FadeIn(labels[2]), run_time=0.68)
        self.finish()


class S08MathPercentagePoints(SpokenScene):
    def construct(self):
        old_board, old_axis, old_tracks, old_bars, old_labels, old_values = survey()
        old_title = chart_title("2022 U.S. survey (ages 12–18)")
        self.add(old_board, old_axis, old_tracks, old_bars, old_labels, old_values, old_title)
        board, axis = percent_scale()
        title = chart_title("Example")
        tracks = VGroup(*[column(axis, x, track=True) for x in BAR_X])
        self.at("to compare two percentages")
        self.play(
            FadeOut(old_axis), FadeOut(old_bars), FadeOut(old_labels), FadeOut(old_values),
            FadeOut(old_tracks), swap(old_title, title, run_time=1.12),
            run_time=0.82,
        )
        self.remove(old_board)
        self.add(board.set_z_index(-1))
        self.play(FadeIn(axis), run_time=0.62)
        self.at("subtract the smaller")
        rule = T("Larger minus smaller", 32, GOLD).move_to([3.69, 1.28, 0])
        self.play(FadeIn(rule), run_time=0.67)
        self.at("the gap is measured")
        self.play(LaggedStart(*[GrowFromEdge(track, DOWN) for track in tracks], lag_ratio=0.41),
                  run_time=1.13)
        self.at("percentage points")
        units = T("Percentage points", 31, GOLD).move_to([3.89, -0.24, 0])
        self.play(FadeIn(units), run_time=0.60)
        left = column(axis, BAR_X[0], 50)
        right = column(axis, BAR_X[1], 40)
        one, two = example_value(left, "50%"), example_value(right, "40%")
        self.at("one bar reaches")
        self.play(GrowFromEdge(left, DOWN), run_time=0.95)
        self.play(FadeIn(one), run_time=0.41)
        self.at("another reaches")
        self.play(GrowFromEdge(right, DOWN), run_time=0.85)
        self.play(FadeIn(two), run_time=0.39)
        terms = subtraction()
        self.at("50 minus 40")
        self.play(swap(rule, terms[0], run_time=0.57))
        self.at("minus 40")
        self.play(FadeIn(VGroup(*terms[1:3])), run_time=0.42)
        self.at("equals 10")
        self.play(FadeIn(VGroup(*terms[3:])), run_time=0.58)
        self.at("so they're 10")
        bracket, gap = difference(axis)
        self.play(Create(bracket), FadeOut(units), run_time=0.61)
        self.play(FadeIn(gap), run_time=0.50)
        self.finish()


class S09TellingAndLimits(SpokenScene):
    def construct(self):
        board, axis = percent_scale()
        left_track, right_track = [column(axis, x, track=True) for x in BAR_X]
        left, right = [column(axis, x, v) for x, v in zip(BAR_X, (50, 40))]
        bracket, gap = difference(axis)
        previous = VGroup(right_track, left, right, example_value(left, "50%"),
                          example_value(right, "40%"), subtraction(), bracket, gap)
        old_title = chart_title("Example")
        self.add(board, axis, left_track, previous, old_title)
        title, population, year, ages = telling_labels()
        self.at("what about telling")
        self.play(FadeOut(previous), swap(old_title, title, run_time=1.10), run_time=1.18)
        self.at("the survey counted")
        rule_card, rule = telling_card("At least one\nlisted act", "#283A4B")
        self.play(FadeIn(rule_card), run_time=1.05)
        self.at("even one listed")
        self.play(FadeIn(rule), rule_card.animate.set_fill("#53758D", 1), run_time=0.74)
        self.at("of those students")
        self.play(swap(VGroup(rule_card, rule), population, run_time=0.84))
        self.at("grades 6 to 12")
        grades = T("Grades 6–12", 29, BLUE).move_to([3.36, 0.31, 0])
        self.play(FadeIn(grades), run_time=0.61)
        bar = column(axis, BAR_X[0], 44.2, GREEN)
        value = column_value(bar, "44.2%", GREEN)
        self.at("44 .2")
        self.play(GrowFromEdge(bar, DOWN), run_time=1.10)
        self.play(FadeIn(value), run_time=0.53)
        self.at("this one -year survey")
        self.play(swap(grades, year, run_time=0.72))
        self.at("different students in each grade")
        cohorts = survey_cohorts()
        self.play(FadeIn(cohorts), run_time=0.76)
        self.at("left out sixth graders")
        self.play(FadeIn(ages), run_time=0.70)
        self.finish()


class S10ReturnAndHandoff(SpokenScene):
    def construct(self):
        board, axis = percent_scale()
        track = column(axis, BAR_X[0], track=True)
        bar = column(axis, BAR_X[0], 44.2, GREEN)
        value = column_value(bar, "44.2%", GREEN)
        title, population, year, ages = telling_labels()
        cohorts = survey_cohorts()
        self.add(board, axis, track, bar, value, title, population, year, cohorts, ages)
        parts = gym()
        floor, lines, group, players, student, barrier, witnesses, tag = parts
        self.at("stepping in safely")
        self.play(
            FadeOut(axis), FadeOut(track), FadeOut(bar), FadeOut(value), FadeOut(title),
            FadeOut(population), FadeOut(year), FadeOut(cohorts), FadeOut(ages), run_time=0.47,
        )
        self.play(
            ReplacementTransform(board, floor),
            FadeIn(lines), FadeIn(group), FadeIn(players), FadeIn(student), FadeIn(barrier),
            FadeIn(witnesses), FadeIn(tag), run_time=0.97,
        )
        open_group = opened_circle()
        self.at("reading data carefully")
        self.play(
            ReplacementTransform(group, open_group), FadeOut(barrier, shift=DOWN * 0.55),
            players[0].animate.shift(UP * 0.46), players[1].animate.shift(UP * 0.52),
            LaggedStart(*[
                Transform(w, person(GREEN, [x, -0.72, 0], gesture=0.50 if i == 0 else 0))
                for i, (w, x) in enumerate(zip(witnesses, WITNESS_X))
            ], lag_ratio=0.21), run_time=1.61,
        )
        self.at("help students build")
        path = VMobject().set_points_smoothly([
            np.array(STUDENT_AT), np.array([-3.11, -0.12, 0]), np.array([-4.37, -0.61, 0]),
        ])
        self.play(MoveAlongPath(student, path), run_time=1.47)

        panels = TwoPanel("Telling in grades 6–8", "Fair test ahead", colors=(BLUE, GREEN),
                          top=2.57, bottom=-2.54, width=12.14, size=34)
        for frame in (panels.left_frame, panels.right_frame):
            frame.set_fill(BOARD, 1)
        table = Ledger(
            [(f"Grade {grade}", "?", BLUE) for grade in (6, 7, 8)],
            top_left=(-5.40, 1.04), row_h=0.88, key_w=3.45, width=4.45, size=34,
        )
        for row in table.rows:
            fill = Rectangle(width=4.84, height=0.70, stroke_width=0, fill_color="#496781",
                             fill_opacity=1).move_to([-3.13, row.get_y(), 0])
            row[1].move_to([-1.44, row.get_y(), 0])
            row.submobjects.insert(0, fill)
        self.at("next check the full table")
        self.play(
            FadeIn(panels.left_frame), FadeOut(open_group), FadeOut(players), FadeOut(student),
            run_time=0.43,
        )
        self.play(FadeIn(panels.left_head), run_time=0.47)
        self.at("to see how telling shifts")
        self.play(LaggedStart(*[table.reveal(i) for i in range(3)], lag_ratio=0.66), run_time=2.08)
        self.at("then plan a fair test")
        self.play(FadeIn(panels.right_frame), run_time=0.43)
        self.play(FadeIn(panels.right_head), run_time=0.47)
        binder = VGroup(
            RoundedRectangle(width=2.14, height=2.72, corner_radius=0.14,
                             color=GREEN, stroke_width=3.5, fill_color=GREEN, fill_opacity=0.45)
            .move_to([2.65, -0.31, 0]),
            Line([1.99, -1.52, 0], [1.99, 0.89, 0], color=GREEN, stroke_width=2.8),
        )
        binder_mark = T("?", 71, GOLD).move_to([4.71, -0.31, 0])
        self.at("whether a guide")
        self.play(Create(binder), run_time=1.03)
        self.at("how to reach")
        self.play(FadeIn(binder_mark), run_time=0.89)
        self.finish()


class S11End(EndCard):
    LINE = "Safe actions and clear data help bystanders shift unfair group norms."
