"""Social Identity and Cultural Selfhood, staged on a campus panel's tabletop."""

from bp_parts import *

# BLUE: personal self-beliefs. GOLD: commitments. TEAL: group memberships.
# VIOLET: social input and standards. WHITE: documents and readable ink.
VIOLET = "#A888E0"
DESK = "#303A49"
DESK_EDGE = "#536174"
WHITE_PAPER = "#EDF1F7"
INK = "#1B2431"
FOLDER_FILL = "#203D50"
FOLDER_PAGE = "#2C5064"
VIOLET_FILL = "#3F345A"
TEAL_FILL = "#174146"

ENGINEER = ("#BB8065", "#252027", "#7386A1", "hex")
NEIGHBOR = ("#E4AB86", "#4C332B", "#687783", "round")
OTHER = ("#966355", "#24222E", "#7D747F", "diamond")
QUESTION = "Which did you supply?"
FEEDBACK_FOLDER_Y = -0.78


def xy(x, y):
    return np.array([x, y, 0.0])


def plate(w, h, fill, edge, radius=0.15, stroke=2):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, fill_color=fill,
        fill_opacity=1, stroke_color=edge, stroke_width=stroke,
    )


def label(text, x=0, y=3.25, size=34, color=TEXT, weight=BOLD):
    return T(text, size=size, color=color, weight=weight).move_to(xy(x, y))


def sheet(w, h, x, y, fill=WHITE_PAPER, edge=WHITE_PAPER):
    return plate(w, h, fill, edge, radius=0.11).move_to(xy(x, y))


def paper_strip(text, x, y, w=5.33, h=0.79, size=28):
    return VGroup(sheet(w, h, x, y), label(text, x, y, size, INK, BOLD))


def colored_card(text, color, fill, x, y, w=3.5, h=0.78, size=31):
    card = boxed_label(text, color=color, size=size, box=(w, h), min_size=28, pad=0.18)
    card.box.set_fill(fill, opacity=1)
    return card.move_to(xy(x, y))


def tabletop(close=False):
    """The same slate tabletop from the panel and overhead views."""
    top, bottom = (2.63, -3.13) if close else (-0.84, -3.28)
    rear = 5.64 if close else 5.92
    front = 6.55
    surface = Polygon(
        xy(-rear, top), xy(rear, top), xy(front, bottom), xy(-front, bottom),
        stroke_width=0, fill_color=DESK, fill_opacity=1,
    )
    lip = Polygon(
        xy(-front, bottom), xy(front, bottom), xy(front, bottom - 0.17),
        xy(-front, bottom - 0.17), stroke_width=0, fill_color="#202833", fill_opacity=1,
    )
    return VGroup(surface, lip)


def pin(shape="hex", radius=0.32):
    if shape == "round":
        mark = Circle(radius=radius)
    else:
        mark = RegularPolygon(n=6 if shape == "hex" else 4, radius=radius)
    mark.set_fill(TEAL, 1).set_stroke(WHITE_PAPER, 1.8)
    return mark


def figure(person=ENGINEER, x=0, y=0, scale=1, gaze=0, badge=True):
    """A seated panelist, built in parts so gaze, posture and gestures can change."""
    skin, hair, jacket, shape = person
    back = plate(2.54, 2.03, "#202935", DESK_EDGE, radius=0.43, stroke=0).move_to(xy(0, -0.02))
    body = plate(2.34, 1.68, jacket, jacket, radius=0.52, stroke=0).move_to(xy(0, -0.15))
    neck = plate(0.50, 0.60, skin, skin, radius=0.14, stroke=0).move_to(xy(0, 0.78))
    collar = Polygon(xy(-0.51, 0.57), xy(0, 0.16), xy(0.51, 0.57),
                     fill_color="#C8CFDC", fill_opacity=1, stroke_width=0)
    head = Ellipse(width=1.49, height=1.73, fill_color=skin, fill_opacity=1,
                   stroke_width=0).move_to(xy(0, 1.56))
    cap = Polygon(xy(-0.75, 1.53), xy(-0.76, 1.93), xy(-0.47, 2.39),
                  xy(0.17, 2.47), xy(0.66, 2.21), xy(0.79, 1.83),
                  xy(0.47, 1.94), xy(0.02, 2.10), xy(-0.39, 1.74),
                  fill_color=hair, fill_opacity=1, stroke_width=0)
    if person == ENGINEER:
        cap.add(Ellipse(width=0.56, height=0.71, fill_color=hair, fill_opacity=1,
                        stroke_width=0).move_to(xy(-0.61, 2.21)))
    eyes = VGroup(*[Dot(xy(k + gaze * 0.16, 1.60), radius=0.048, color=INK)
                    for k in (-0.25, 0.25)])
    mouth = ArcBetweenPoints(xy(-0.14 + gaze * 0.1, 1.28), xy(0.14 + gaze * 0.1, 1.28),
                             angle=0.43, color=INK, stroke_width=2.7)
    face = VGroup(head, cap, eyes, mouth)
    patch = pin(shape, 0.15).move_to(xy(0.63, 0.22))
    front = VGroup(body, collar, neck, face)
    if badge:
        front.add(patch)
    g = VGroup(back, front).scale(scale).shift(xy(x, y))
    g.front, g.face, g.eyes, g.mouth, g.badge = front, face, eyes, mouth, patch
    return g


def hand(person, start, end, scale=1):
    skin, _, jacket, _ = person
    forearm = xy(*end) - xy(*start)
    sleeve = plate(np.linalg.norm(forearm), 0.29 * scale, jacket, jacket,
                   radius=0.14 * scale, stroke=0)
    sleeve.rotate(np.arctan2(forearm[1], forearm[0])).move_to((xy(*start) + xy(*end)) / 2)
    palm = Ellipse(width=0.4 * scale, height=0.28 * scale,
                   fill_color=skin, fill_opacity=1, stroke_width=0).move_to(xy(*end))
    return VGroup(sleeve, palm)


def folder(x=0, y=-0.20, w=7.2, h=4.25):
    """Open self-view folder. The same geometry is reused for the panel insert."""
    back = plate(w, h, FOLDER_FILL, BLUE, radius=0.18, stroke=2.7).move_to(xy(x, y))
    left = sheet(w * 0.45, h * 0.87, x - w * 0.24, y, FOLDER_PAGE, FOLDER_PAGE)
    right = sheet(w * 0.45, h * 0.87, x + w * 0.24, y, "#294657", "#294657")
    left.set_stroke(width=0)
    right.set_stroke(width=0)
    hinge = Rectangle(width=0.023, height=h * 0.86, stroke_width=0,
                      fill_color=BLUE, fill_opacity=0.72).move_to(xy(x, y))
    return VGroup(back, left, right, hinge)


def commitment(x, y, w=1.54, h=0.51):
    return sheet(w, h, x, y, "#735C2D", GOLD)


def small_folder(x=0, y=-2.39):
    return VGroup(folder(x, y, 3.45, 1.47), commitment(x - 0.94, y + 0.32, 0.8, 0.27))


def engineering(x, y):
    backing = plate(3.44, 0.86, TEAL_FILL, TEAL, radius=0.37).move_to(xy(x, y))
    emblem = pin(radius=0.21).move_to(xy(x - 1.30, y))
    return VGroup(backing, emblem, label("Engineering", x + 0.24, y, 30, TEXT, BOLD))


def other_pins(x, y, gap=0.70):
    return VGroup(pin("round", 0.22).move_to(xy(x - gap / 2, y)),
                  pin("diamond", 0.22).move_to(xy(x + gap / 2, y)))


def panel():
    """The recurring wide shot, including the folder and the three seats."""
    left = figure(NEIGHBOR, -4.28, 0.14, gaze=0.35)
    student = figure(ENGINEER, 0, 0.22, badge=False)
    right = figure(OTHER, 4.28, 0.14, gaze=-0.35)
    table = tabletop()
    case = small_folder()
    return left, student, right, table, case


def pair():
    """The two seats across the feedback strips."""
    neighbor = figure(NEIGHBOR, -3.90, 0.14, gaze=0.75)
    student = figure(ENGINEER, 3.82, 0.22, gaze=-0.75, badge=False)
    return VGroup(neighbor, student, tabletop(), small_folder(3.78, FEEDBACK_FOLDER_Y))


def prediction():
    question = question_card(QUESTION, y=-2.88, size=35, color=INK).shift(RIGHT * 0.50)
    backing = sheet(7.24, 0.69, 0, -2.88, GOLD, GOLD)
    return (
        pair(),
        paper_strip("Your answer was brief", -2.80, -1.97, h=0.70),
        paper_strip("You sounded unprepared", 2.80, -1.97, h=0.70),
        VGroup(backing, question),
    )


def bubble(x, y, w, h, color=VIOLET, fill=VIOLET_FILL, imagined=True):
    """A speech shape. Circles indicate an imagined judgment, a tail spoken feedback."""
    body = plate(w, h, fill, color, radius=min(0.36, h / 2), stroke=2.6).move_to(xy(x, y))
    if imagined:
        tail = VGroup(*[
            Circle(radius=r, fill_color=fill, fill_opacity=1, stroke_color=color, stroke_width=2)
            .move_to(xy(x + dx, y - h / 2 - dy))
            for r, dx, dy in [(0.12, 0.42, 0.19), (0.075, 0.61, 0.42)]
        ])
    else:
        tail = Polygon(xy(x - 0.66, y + h / 2 - 0.03), xy(x - 0.24, y + h / 2 - 0.03),
                       xy(x - 0.64, y + h / 2 + 0.36), stroke_color=color,
                       stroke_width=2, fill_color=fill, fill_opacity=1)
    return VGroup(tail, body)


def review_note():
    paper = sheet(5.62, 2.24, -3.16, 1.26)
    line = label("Feedback changes\nself-ratings?", -3.16, 1.56, 32, INK)
    mark = label("?", -3.16, 0.55, 40, "#584087")
    return VGroup(paper, line, mark)


def judgment():
    return VGroup(
        bubble(2.45, 3.08, 5.45, 0.86),
        label("You sounded unprepared", 2.45, 3.08, 31, TEXT, BOLD),
    )


def comparison_mat():
    return plate(10.85, 4.69, VIOLET_FILL, VIOLET, radius=0.28).move_to(xy(0, -0.09))


def appraisal_token(x, y):
    token = bubble(x, y, 2.65, 1.31, fill="#625383")
    lines = VGroup(*[
        Line(xy(x - 0.81, y + dy), xy(x + end, y + dy), color=TEXT, stroke_width=4)
        for dy, end in [(0.23, 0.81), (-0.08, 0.43)]
    ])
    return VGroup(token, lines)


def title_label(text, y=3.23):
    return label(text, y=y, size=40)


class S00Hook(SpokenScene):
    def construct(self):
        left, student, right, wide_desk, little_case = panel()
        desk = tabletop(close=True)
        case = folder(y=-0.25)
        tab = commitment(-1.76, 0.80)
        blue_tab = sheet(2.39, 0.75, -1.76, -0.09, FOLDER_FILL, BLUE)
        badge = engineering(1.72, -0.15)
        reach = hand(ENGINEER, (-5.5, -2.40), (-3.92, -1.67), 0.95)
        self.add(desk, case, reach)
        self.at("holds beliefs")
        self.play(GrowFromEdge(blue_tab, LEFT), run_time=0.58)
        self.at("commitments")
        self.play(FadeIn(tab, shift=UP * 0.33), run_time=0.55)
        self.at("group memberships")
        badge.rotate(-0.20)
        self.play(FadeIn(badge, shift=RIGHT * 0.5), run_time=0.74)
        self.play(Rotate(badge, 0.20), run_time=0.85)
        self.at("why does this group", lead=0.40)
        prompt = question_card("Why does this group stand out?", y=3.24, color=TEXT, size=36, max_w=12)
        self.play(FadeIn(prompt), run_time=0.42)
        for panelist in (left, student, right):
            panelist.set_z_index(-1)
        self.at("on a campus arts panel", lead=0.42)
        self.play(FadeOut(prompt), FadeOut(badge), run_time=0.24)
        self.play(FadeOut(reach), FadeOut(blue_tab), Transform(desk, wide_desk),
                  Transform(case, little_case[0]), Transform(tab, little_case[1]),
                  FadeIn(student), FadeIn(left, shift=RIGHT * 0.55),
                  FadeIn(right, shift=LEFT * 0.55), run_time=1.48)
        self.remove(desk, case, tab)
        self.add(wide_desk, little_case)
        badge = engineering(0.18, -1.15)
        self.play(FadeIn(badge, shift=UP * 0.21), run_time=0.45)
        self.at("other ways to describe")
        panel_pins = other_pins(-0.70, -2.63)
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.39) for p in panel_pins], lag_ratio=0.36),
                  run_time=1.42)
        self.at("being an engineer")
        self.play(badge.animate.move_to(xy(0.18, -0.58)),
                  student.eyes.animate.shift(DOWN * 0.085), run_time=2.40)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Self-Concept, Identity Formation and Social Identity"
    TITLE = "Social Identity and Cultural Selfhood"

    def construct(self):
        desk = tabletop(close=True)
        case = VGroup(folder(y=-1.23, w=5.68, h=2.81),
                      commitment(-1.31, -0.72, 1.24, 0.37),
                      pin(radius=0.37).move_to(xy(1.29, -1.13)))
        case.rotate(-0.14)
        reach = hand(ENGINEER, (-5.42, -2.71), (-2.40, -1.83))
        title = fit_text(self.TITLE, max_w=12.1, size=53, min_size=44,
                         font=TITLE_FONT).move_to(xy(0, 2.23))
        rule = Line(xy(-0.88, 1.55), xy(0.88, 1.55), color=GOLD, stroke_width=4)
        self.add(desk, case, reach)
        self.play(FadeIn(title, shift=UP * 0.12), GrowFromCenter(rule), run_time=0.43)
        self.play(Rotate(case, 0.14), Transform(reach, hand(ENGINEER, (-5.42, -2.71), (-2.47, -1.51))),
                  run_time=1.19)
        self.play(FadeOut(title), FadeOut(rule), run_time=0.37)


class S02ReflectedAppraisals(SpokenScene):
    def construct(self):
        left, student, right, desk, case = panel()
        self.add(left, student, right, desk, case)
        self.at("picture the same panel")
        view = plate(8.20, 5.72, BG, VIOLET, radius=0.25, stroke=3).move_to(xy(0, 0.00))
        view.set_fill(opacity=0)
        center = figure(ENGINEER, 0.38, -0.03, 1.06, gaze=-0.48, badge=False)
        self.play(FadeOut(left, shift=LEFT * 0.64), FadeOut(right, shift=RIGHT * 0.64),
                  Transform(student, center), Create(view),
                  Transform(case, small_folder(0.35, -2.10)), run_time=1.88)
        viewpoint = label("Imagined viewpoint", 0, 3.28, 34, VIOLET)
        self.at("panelist's seat")
        self.play(FadeIn(viewpoint), run_time=0.58)
        role = colored_card("Role-taking", TEXT, VIOLET_FILL, -2.54, 1.76, w=2.85)
        self.at("role -taking")
        self.play(FadeIn(role, shift=UP * 0.17), run_time=0.77)
        gesture = hand(ENGINEER, (0.95, -0.17), (1.60, 0.24), 0.85)
        self.at("how you appear")
        self.play(FadeIn(gesture, shift=UP * 0.39), run_time=0.78)
        self.at("what they think")
        thought = bubble(1.70, 2.66, 5.44, 0.81)
        next_student = figure(ENGINEER, 3.82, 0.22, gaze=-0.75, badge=False)
        self.play(FadeOut(viewpoint), FadeOut(role), FadeOut(gesture), run_time=0.38)
        self.play(ReplacementTransform(view, thought), Transform(student, next_student),
                  Transform(case, small_folder(3.78, FEEDBACK_FOLDER_Y)), run_time=1.48)
        appraisal = label("Reflected appraisal", 1.70, 2.66, 34, VIOLET)
        self.at("reflected appraisal")
        self.play(FadeIn(appraisal, shift=UP * 0.12), run_time=0.82)
        self.at("you imagine someone")
        self.play(thought.animate.shift(xy(0.92, 0.42)),
                  appraisal.animate.shift(xy(0.92, 0.42)), run_time=1.49)
        self.at("leave you proud")
        self.play(student.front.animate.rotate(-0.10, about_point=xy(3.82, -0.81)),
                  run_time=0.82)
        self.at("embarrassed")
        self.play(student.front.animate.rotate(0.12, about_point=xy(3.82, -0.81)).shift(DOWN * 0.17),
                  run_time=0.83)
        self.finish()


class S03Predict(SpokenScene):
    def construct(self):
        world, said, inferred, question = prediction()
        self.add(world)
        said.shift(LEFT * 0.42)
        inferred.shift(RIGHT * 0.42)
        self.at("was brief")
        self.play(FadeIn(said, shift=RIGHT * 0.52), run_time=1.12)
        self.at("sounded unprepared")
        self.play(FadeIn(inferred, shift=LEFT * 0.52), run_time=1.12)
        self.at("both thoughts")
        self.play(said.animate.shift(RIGHT * 0.42), inferred.animate.shift(LEFT * 0.42),
                  run_time=1.76)
        self.at("which judgment")
        self.play(FadeIn(question, shift=RIGHT * 1.85), run_time=2.65, rate_func=linear)
        self.finish()


class S04PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*prediction())
        self.wait(4.5)


class S05Reveal(SpokenScene):
    def construct(self):
        world, said, inferred, question = prediction()
        self.add(world, said, inferred, question)
        actual_tail = bubble(-3.35, -1.91, said.width, said.height, color=WHITE_PAPER,
                             fill=WHITE_PAPER, imagined=False)[0]
        thought = judgment()
        self.at("you supplied")
        self.remove(question)
        self.play(FadeOut(inferred[1]), run_time=0.34)
        self.play(ReplacementTransform(inferred[0], thought[0]), run_time=1.36)
        self.play(FadeIn(thought[1]), run_time=0.47)
        self.at("commented on length")
        self.play(said.animate.move_to(xy(-3.35, -1.91)), run_time=1.03)
        self.play(FadeIn(actual_tail), run_time=0.34)
        self.bring_to_front(said)
        belief = colored_card("Am I prepared?", BLUE, FOLDER_FILL, 3.38, -2.59, w=3.45, size=32)
        self.at("vague feedback")
        self.play(FadeIn(belief, shift=UP * 0.53), run_time=1.43)
        self.at("already believe")
        self.play(belief.animate.move_to(xy(2.61, -2.47)), run_time=1.46)
        note = review_note()
        self.at("a review of everyday settings")
        self.play(FadeOut(belief), FadeOut(actual_tail), FadeOut(said),
                  FadeOut(world[0]), run_time=0.62)
        self.play(FadeIn(note[0], shift=UP * 1.00), run_time=1.08)
        self.at("little clear evidence")
        self.play(FadeIn(note[1]), run_time=0.84)
        self.at("feedback changed people's")
        self.play(Write(note[2]), run_time=0.90)
        self.finish()


def violinist(x, y, person=ENGINEER, scale=1, bow_shift=0):
    """The instrument and the bow share the same proportions in both settings."""
    player = figure(person, badge=False, gaze=-0.5)
    wood = "#C38A61"
    bouts = VGroup(
        Ellipse(width=0.76, height=0.47, color=wood, fill_opacity=1, stroke_width=0).move_to(xy(-0.10, 0.79)),
        Ellipse(width=0.56, height=0.37, color=wood, fill_opacity=1, stroke_width=0).move_to(xy(-0.58, 0.87)),
        Line(xy(-0.42, 0.84), xy(-1.14, 0.98), color=wood, stroke_width=7),
        Line(xy(-1.15, 0.98), xy(0.17, 0.77), color=INK, stroke_width=1.7),
    )
    bow = Line(xy(-1.03 + bow_shift, 0.08 - bow_shift * 0.77),
               xy(0.48 + bow_shift, 1.24 - bow_shift * 0.77), color=WHITE_PAPER, stroke_width=3.7)
    g = VGroup(player, bouts, bow).scale(scale).shift(xy(x, y))
    g.bow = bow
    return g


def orchestra_peers(advanced=False):
    people = [(-3.71, NEIGHBOR), (3.71, OTHER)]
    if advanced:
        people = [(-3.82, OTHER), (-2.33, NEIGHBOR), (2.33, OTHER), (3.82, NEIGHBOR)]
    return VGroup(*[violinist(x, -0.29, who, 0.64) for x, who in people])


def orchestra():
    desk = tabletop(close=True)
    mat = comparison_mat()
    section = label("Conservatory", y=2.58, size=34)
    reference = label("Reference group", y=3.21, size=35, color=VIOLET)
    soloist = violinist(0, -0.24, scale=0.93)
    peers = orchestra_peers(advanced=True)
    rating = colored_card("I feel average", BLUE, FOLDER_FILL, 0, -1.68, w=3.53)
    return desk, mat, section, reference, peers, soloist, rating


def bow_pass(player, direction):
    return player.bow.animate.shift(xy(0.51 * direction, 0.39 * direction))


class S06ReferenceGroups(SpokenScene):
    def construct(self):
        old_desk, remaining_mat, section, reference, peers, soloist, rating = orchestra()
        desk = tabletop()
        thought = judgment()
        note = review_note()
        _, student, _, case = pair()
        self.add(student, desk, case, thought, note)
        self.at("other people also shape")
        self.play(FadeOut(note), FadeOut(thought[1]), FadeOut(case, shift=DOWN * 0.24),
                  FadeOut(student, shift=RIGHT * 0.31), Transform(desk, old_desk), run_time=0.69)
        self.play(ReplacementTransform(thought[0], remaining_mat), run_time=1.15)
        self.at("standards you use")
        self.play(FadeIn(soloist, shift=UP * 0.43), run_time=0.98)
        self.at("a reference group")
        self.play(FadeIn(reference), run_time=0.68)
        school = label("High school", y=2.58, size=34)
        school_peers = orchestra_peers()
        first_rating = colored_card("I stand out", BLUE, FOLDER_FILL, 0, -1.68, w=3.53)
        self.at("as a standard")
        self.play(FadeIn(school_peers, shift=UP * 0.46), run_time=1.12)
        self.at("a strong high school")
        self.play(FadeIn(school), run_time=0.60)
        self.play(bow_pass(soloist, -1), FadeIn(first_rating, shift=UP * 0.21), run_time=0.92, rate_func=linear)
        self.at("in a conservatory orchestra")
        self.play(swap(school, section), FadeOut(school_peers, shift=DOWN * 0.22), run_time=0.80)
        self.play(FadeIn(peers, shift=UP * 0.32), bow_pass(soloist, 1), run_time=0.92, rate_func=linear)
        self.play(swap(first_rating, rating), run_time=0.64)
        self.at("she's using a different")
        self.play(bow_pass(soloist, -1), run_time=0.92, rate_func=linear)
        self.play(bow_pass(soloist, 1), run_time=0.92, rate_func=linear)
        self.finish()


def social_folder():
    desk = tabletop(close=True)
    case = folder(x=1.62, y=-0.30, w=7.45, h=4.38)
    tab = commitment(0.06, 0.84)
    return desk, case, tab


def meaning_card():
    return colored_card("We solve problems", TEAL, TEAL_FILL, 3.35, -0.73, w=3.72, size=30)


class S07SocialIdentity(SpokenScene):
    def construct(self):
        desk, mat, section, reference, peers, soloist, rating = orchestra()
        self.add(desk, mat, section, reference, peers, soloist, rating)
        _, case, tab = social_folder()
        little_mat = plate(2.56, 1.16, "#625383", VIOLET, radius=0.18).move_to(xy(-4.86, -1.51))
        self.at("social settings shape")
        self.play(FadeOut(section), FadeOut(reference), FadeOut(rating), run_time=0.35)
        self.play(FadeOut(peers, shift=DOWN * 0.31), FadeOut(soloist, shift=DOWN * 0.31),
                  Transform(mat, little_mat), FadeIn(case, shift=UP * 0.32), FadeIn(tab),
                  run_time=1.23)
        self.at("imagined judgments")
        spoken = appraisal_token(-4.02, 0.48)
        self.play(FadeIn(spoken, shift=RIGHT * 0.66 + DOWN * 0.48), run_time=1.02)
        self.at("comparison standards")
        self.play(mat.animate.move_to(xy(-4.02, -1.39)), run_time=1.05)
        badge = engineering(3.55, 1.35)
        reverse = VGroup(
            plate(3.20, 0.87, TEAL, TEXT, radius=0.37).move_to(xy(3.56, 1.35)),
            pin(radius=0.30).set_fill(TEAL_FILL, 1).move_to(xy(3.56, 1.35)),
        )
        self.at("the groups we identify")
        self.play(FadeIn(reverse, shift=UP * 0.54), run_time=1.07)
        heading = title_label("Social identity")
        front = VGroup(badge[0], badge[1])
        self.at("the part of your self", lead=0.34)
        self.play(ReplacementTransform(reverse, front), FadeIn(heading), run_time=0.50)
        self.play(FadeIn(badge[2]), run_time=0.36)
        self.remove(front, badge[2])
        self.add(badge)
        self.at("comes from group membership")
        self.play(badge.animate.move_to(xy(3.55, 0.47)), run_time=1.13)
        self.at("what belonging means")
        flap = meaning_card()
        self.play(FadeIn(flap, shift=DOWN * 0.23), run_time=1.24)
        self.finish()


def cluster(x, shape, y=0.52):
    return VGroup(*[
        pin(shape, 0.43).move_to(xy(x + dx, y + dy))
        for dx, dy in [(-0.85, -0.39), (0, 0.48), (0.85, -0.39)]
    ])


class S08GroupProcesses(SpokenScene):
    def construct(self):
        desk, case, tab = social_folder()
        badge = engineering(3.55, 0.47)
        old_flap = meaning_card()
        self.add(desk, case, tab, badge, old_flap)
        diagram = folder(y=-1.82, w=4.44, h=1.48)
        diagram[0].set_stroke(width=0).set_fill(FOLDER_PAGE, 1)
        group_x = 3.48
        in_group = cluster(-group_x, "hex", y=0.80)
        out_group = cluster(group_x, "round", y=0.80)
        scope = scope_tag("Schematic", size=28, color=TEXT)
        marker = pin(radius=0.43).move_to(xy(0, 0.80))
        self.at("sorting people")
        self.play(FadeOut(old_flap), FadeOut(badge), run_time=0.40)
        self.play(Transform(case, diagram), FadeOut(tab),
                  FadeIn(marker, shift=LEFT * 0.79), FadeIn(scope), run_time=1.18)
        action = title_label("Categorization")
        self.at("categorization")
        self.play(FadeIn(action), run_time=0.64)
        self.at("groups you belong to")
        self.play(marker.animate.move_to(in_group[1]),
                  FadeIn(in_group[0], shift=UP * 0.50),
                  FadeIn(in_group[2], shift=DOWN * 0.50), run_time=1.14)
        in_name = label("In-group", -group_x, -0.61, 33, TEAL)
        self.play(FadeIn(in_name), run_time=0.58)
        self.at("groups you don't belong")
        self.play(LaggedStart(*[FadeIn(p, shift=LEFT * 0.70) for p in out_group], lag_ratio=0.29),
                  run_time=1.14)
        out_name = label("Out-group", group_x, -0.61, 33, TEAL)
        self.play(FadeIn(out_name), run_time=0.59)
        group_rule = colored_card("We solve problems", TEAL, TEAL_FILL, -4.10, -1.82, w=3.61)
        self.at("taking the group's norms")
        self.play(FadeIn(group_rule, shift=DOWN * 0.29), run_time=0.79)
        new_action = title_label("Identification")
        self.at("as your own")
        self.play(group_rule.animate.move_to(xy(0, -1.82)), swap(action, new_action), run_time=1.08)
        personal_rule = colored_card("I solve problems", BLUE, FOLDER_FILL, 0, -1.82, w=3.64)
        self.play(swap(group_rule, personal_rule), run_time=0.64)
        comparison = DoubleArrow(xy(-1.56, 0.54), xy(1.56, 0.54), buff=0,
                                 color=VIOLET, stroke_width=4)
        comparison_tag = colored_card("Our group vs. others", TEXT, VIOLET_FILL,
                                      0, -0.61, w=3.78, h=0.64, size=28)
        self.at("judging your group alongside")
        self.play(swap(new_action, title_label("Social comparison")),
                  FadeOut(personal_rule), GrowFromCenter(comparison),
                  out_group.animate.set_fill("#285A63", 1).set_stroke(TEAL, 2), run_time=0.81)
        self.at("social comparison")
        self.play(FadeIn(comparison_tag), run_time=0.50)
        self.finish()


def culture_pages():
    return folder(y=-0.20, w=11.22, h=4.72)


def page_headings():
    return (label("Independent", -2.68, 1.60, 34, BLUE),
            label("Interdependent", 2.68, 1.60, 34, BLUE))


def branch(x1, y1, x2, y2):
    return Line(xy(x1, y1), xy(x2, y2), color=BLUE, stroke_width=4.5)


def cultural_student(x, y, person=ENGINEER):
    return figure(person, x, y, scale=0.51, badge=False)


def culture_illustrations():
    """The completed self-construal spread, also held during the sampling question."""
    student = cultural_student(-3.59, -0.83)
    others = VGroup(cultural_student(1.52, -0.58, NEIGHBOR), cultural_student(3.85, -0.58, OTHER))
    teammate = cultural_student(2.68, -0.57)
    traits = colored_card("Personal traits", BLUE, FOLDER_FILL, -2.67, -1.91, w=3.18, h=0.62)
    shared = paper_strip("Social roles & harmony", 2.68, -1.57, w=4.60, h=0.66, size=28)
    return student, others, teammate, traits, shared


class S09CulturalModels(SpokenScene):
    def construct(self):
        desk = tabletop(close=True)
        case = folder(y=-1.82, w=4.44, h=1.48)
        case[0].set_stroke(width=0).set_fill(FOLDER_PAGE, 1)
        self.add(desk, case)
        scope = scope_tag("Schematic", size=28, color=TEXT)
        self.at("culture shapes how")
        self.play(Transform(case, culture_pages()), FadeIn(scope), run_time=1.44)
        left_head, right_head = page_headings()
        student, others, teammate, traits, shared = culture_illustrations()
        choice = LEFT * 0.90 + DOWN * 0.27
        student.shift(-choice)
        self.at("yourself in relation")
        self.play(FadeIn(student, shift=UP * 0.31), FadeIn(others, shift=UP * 0.31), run_time=1.40)
        self.at("your self -construal")
        self.play(FadeIn(title_label("Self-construal")), run_time=0.88)
        self.at("an independent")
        self.play(FadeIn(left_head), case[1].animate.set_fill("#365E77", 1), run_time=0.90)
        paths = VGroup(branch(-2.69, -0.98, -2.69, -1.29),
                       branch(-2.69, -1.29, -3.58, -1.75), branch(-2.69, -1.29, -1.82, -1.75))
        self.at("personal choice")
        self.play(Create(paths), run_time=0.68)
        self.play(student.animate.shift(choice), run_time=0.74)
        self.at("inner traits")
        self.play(FadeOut(paths), FadeIn(traits, shift=UP * 0.12), run_time=0.95)
        self.at("an interdependent")
        self.play(FadeIn(right_head), case[1].animate.set_fill(FOLDER_PAGE, 1),
                  case[2].animate.set_fill("#365E77", 1), run_time=0.90)
        self.at("social roles")
        self.play(FadeIn(teammate, shift=UP * 0.63), run_time=0.94)
        shared.rotate(-0.09)
        self.at("keeping harmony")
        self.play(FadeIn(shared), run_time=0.40)
        self.play(Rotate(shared, 0.09), run_time=1.05)
        self.finish()


def research_sheet():
    return sheet(8.93, 4.68, 0, -0.08)


class S10Sampling(SpokenScene):
    def construct(self):
        case = culture_pages()
        case[2].set_fill("#365E77", 1)
        spread = VGroup(case, *page_headings(), *culture_illustrations(),
                        title_label("Self-construal"), scope_tag("Schematic", size=28, color=TEXT))
        self.add(tabletop(close=True), spread)
        research = research_sheet()
        university = label("University samples", y=1.20, size=36, color=INK)
        self.at("early studies drew", lead=0.75)
        self.remove(spread)
        self.play(FadeIn(VGroup(research, university), shift=UP * 0.18), run_time=0.50)
        north = paper_strip("North America", -1.97, -0.40, w=3.52, h=1.09, size=32)
        east = paper_strip("East Asia", 1.97, -0.40, w=3.52, h=1.09, size=32)
        for tab in (north, east):
            tab[0].set_fill("#DEE4EF", 1).set_stroke("#62738B", 2)
        self.at("university samples", lead=0.42)
        self.play(FadeIn(north, shift=UP * 0.20), run_time=0.46)
        self.at("east asia")
        self.play(FadeIn(east, shift=UP * 0.20), run_time=0.46)
        survey = label("Adult survey", y=1.27, size=38, color=INK)
        nations = label("33 nations", y=0.06, size=53, color=INK)
        self.at("a later survey")
        self.play(swap(university, survey), FadeOut(north), FadeOut(east), run_time=0.64)
        self.at("33 nations")
        self.play(FadeIn(nations, shift=UP * 0.23), run_time=0.70)
        recruit = colored_card("People easy to reach", VIOLET, VIOLET_FILL, 0, -1.43, w=5.06, size=34)
        self.at("it recruited people")
        self.play(FadeIn(recruit, shift=LEFT * 0.83), run_time=1.46)
        self.at("those samples cannot establish")
        closed = folder(y=-0.20, w=10.14, h=4.67)
        self.add(closed)
        self.bring_to_front(research, survey, nations, recruit)
        self.play(FadeOut(survey), FadeOut(nations), FadeOut(recruit.label), run_time=0.53)
        stack = VGroup(research, recruit.box)
        self.play(stack.animate.stretch(0.31, 1).move_to(xy(0, -0.64)), run_time=1.37)
        self.play(FadeOut(stack, shift=DOWN * 0.17), run_time=0.59)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        left, student, right, desk, case = panel()
        badge = engineering(0.18, -1.10).set_z_index(2)
        tucked = other_pins(-0.70, -2.63)
        self.add(left, student, right, desk, case)
        self.at("back at the panel")
        self.play(FadeIn(badge, shift=UP * 0.34), run_time=0.73)
        self.at("badge stands out")
        self.play(badge.animate.move_to(xy(0.15, -0.67)),
                  left.eyes.animate.shift(RIGHT * 0.18),
                  right.eyes.animate.shift(LEFT * 0.18), run_time=1.38)
        self.at("the only one with")
        self.play(left.face.animate.rotate(-0.06), right.face.animate.rotate(0.06), run_time=0.89)
        self.at("how strongly a setting")
        reach = hand(ENGINEER, (0.85, -0.24), (1.93, -0.79), 0.95)
        self.play(FadeIn(reach, shift=DOWN * 0.40), run_time=0.59)
        self.play(badge.animate.move_to(xy(0.15, -0.04)),
                  Transform(reach, hand(ENGINEER, (0.85, -0.24), (1.99, -0.16), 0.95)),
                  run_time=1.31)
        salience = label("Salience", 3.56, -1.56, 35, TEAL)
        self.at("called salience")
        self.play(FadeIn(salience, shift=RIGHT * 0.15), run_time=0.63)
        self.at("her other memberships")
        open_case = VGroup(folder(0, -2.16, 4.31, 1.70), commitment(-1.20, -1.90, 0.95, 0.30))
        self.play(Transform(case, open_case), run_time=1.27)
        self.play(FadeIn(tucked, shift=DOWN * 0.30), run_time=0.95)
        self.at("this room simply brings")
        self.play(badge.animate.move_to(xy(0.15, 0.33)),
                  Transform(reach, hand(ENGINEER, (0.85, -0.24), (1.99, 0.21), 0.95)),
                  run_time=1.62)
        self.finish()


class S12End(EndCard):
    LINE = "Imagined judgments, comparisons, and belonging shape how we see ourselves."
