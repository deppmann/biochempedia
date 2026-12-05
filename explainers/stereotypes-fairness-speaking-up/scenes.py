"""Fast Labels and Fair Choices, staged on one schematic school half-court."""

from bp_parts import *
from bp_style import EndCard

# GOLD: quick group labels. TEAL: the individual and their facts.
# BLUE: the in-group. RED: unfair attitudes and actions.
# GREEN: the fair path. GREY: the five quiet bystanders.
FLOOR = "#354855"
WALL = "#202D3C"
LINEWORK = "#718894"
KEY = "#435D6F"
DEEP_GOLD = "#44351B"
DEEP_RED = "#4B292D"
DEEP_BLUE = "#143747"
DEEP_TEAL = "#173C43"
DEEP_GREEN = "#243E2C"
RIVAL = "#B7A1DA"

NEWCOMER_X = -3.9
GROUP_X = 3.05
PEER_POSITIONS = [(-5.45, 0.97), (-4.65, 0.97), (-3.85, 0.97), (-3.05, 0.97), (-2.25, 0.97)]
BELIEF, ATTITUDE, ACTION = -4.5, 0, 4.5
QUESTION = "Flattering label: harmless or stereotype?"


def point(x, y):
    return np.array([x, y, 0.0])


def slab(w, h, x, y, color, radius=0.12):
    return RoundedRectangle(width=w, height=h, corner_radius=radius, stroke_width=0,
                            fill_color=color, fill_opacity=1).move_to(point(x, y))


def plate(text, color, x, y, size=32, ground=BG):
    label = boxed_label(text, color=color, size=size, pad=0.2, fill_opacity=1)
    label.box.set_fill(ground, opacity=1)
    return label.move_to(point(x, y)).set_z_index(5)


def court():
    """Keep the sideline, key and basket fixed whenever the film returns to the gym."""
    room = slab(12.9, 5.36, 0, -0.08, WALL, radius=0.25)
    floor = Polygon(point(-6.14, -2.57), point(6.14, -2.57), point(5.67, 0.81), point(-5.67, 0.81),
                    stroke_width=0, fill_color=FLOOR, fill_opacity=1)
    key = Polygon(point(3.38, -1.56), point(5.98, -1.56), point(5.81, -0.23), point(3.38, -0.23),
                  stroke_width=0, fill_color=KEY, fill_opacity=1)
    sideline = slab(11.38, 0.035, 0, 0.81, LINEWORK, radius=0.015)
    baseline = slab(12.26, 0.035, 0, -2.57, LINEWORK, radius=0.015)
    free_throw = AnnularSector(inner_radius=0.65, outer_radius=0.68, start_angle=PI / 2,
                              angle=PI, color=LINEWORK, fill_opacity=1, stroke_width=0)
    free_throw.move_arc_center_to(point(3.38, -0.895))
    bleachers = VGroup(
        slab(5.6, 0.15, -3.29, 2.25, "#344557", radius=0.06),
        slab(5.6, 0.15, -3.29, 1.95, "#344557", radius=0.06),
    )
    basket = VGroup(
        slab(0.12, 2.7, 5.57, -0.26, LINEWORK, radius=0.035),
        slab(1.07, 0.68, 5.16, 1.14, TEXT),
        slab(0.91, 0.53, 5.16, 1.14, "#395465", radius=0.07),
        slab(0.43, 0.27, 5.01, 1.04, LINEWORK, radius=0.04),
        slab(0.33, 0.19, 5.01, 1.04, "#395465", radius=0.03),
        Polygon(point(4.64, 0.88), point(5.23, 0.88), point(5.08, 0.49), point(4.8, 0.49),
                fill_color=LINEWORK, fill_opacity=0.8, stroke_width=0),
        Ellipse(width=0.68, height=0.18, fill_color=GOLD, fill_opacity=1, stroke_width=0)
        .move_to(point(4.94, 0.9)),
        Ellipse(width=0.55, height=0.09, fill_color=WALL, fill_opacity=1, stroke_width=0)
        .move_to(point(4.94, 0.9)),
    )
    return VGroup(room, floor, key, free_throw, sideline, baseline, bleachers, basket).set_z_index(-10)


def student(x, feet, height, color, facing=1, pose="rest", stride=0):
    """A side-facing school player, with separate arms and legs for the narrated actions."""
    arms = {
        "rest": ((-0.51, 1.10), (0.51, 1.10)),
        "ask": ((-0.50, 1.09), (0.77, 1.53)),
        "pass": ((0.67, 1.38), (0.95, 1.57)),
        "catch": ((0.72, 1.39), (0.91, 1.60)),
    }
    far, near = arms[pose]

    def limb(coords, width, ink):
        path = VMobject().set_points_as_corners([point(a, b) for a, b in coords])
        return path.set_stroke(ink, width * height).set_cap_style(CapStyleType.ROUND)

    legs = VGroup(
        limb([(-0.19, 0.94), (-0.25 + stride * 0.55, 0.53), (-0.29 + stride, 0.14)], 5.2, color),
        limb([(0.19, 0.94), (0.25 - stride * 0.55, 0.5), (0.29 - stride, 0.14)], 5.2, color),
        slab(0.34, 0.13, -0.23 + stride, 0.095, TEXT, radius=0.045),
        slab(0.34, 0.13, 0.35 - stride, 0.095, TEXT, radius=0.045),
    )
    far_arm = limb([(-0.31, 1.53), (-0.41, 1.30), far], 4.6, color)
    torso = Polygon(point(-0.34, 1.62), point(0.31, 1.62), point(0.44, 1.36), point(0.31, 0.81),
                    point(-0.33, 0.81), point(-0.43, 1.35), stroke_width=0, fill_color=color, fill_opacity=1)
    stripe = slab(0.64, 0.13, 0, 0.93, BG, radius=0.045)
    near_arm = limb([(0.30, 1.48), (0.46, 1.30), near], 4.6, color)
    head = Circle(radius=0.28, stroke_width=0, fill_color=color, fill_opacity=1).move_to(point(0.09, 1.99))
    hair = AnnularSector(inner_radius=0.18, outer_radius=0.29, start_angle=0.28, angle=2.9,
                         color=BG, fill_opacity=1, stroke_width=0).move_arc_center_to(point(0.078, 2.02))
    eye = Dot(point(0.20, 2.0), radius=0.034, color=BG)
    figure = VGroup(legs, far_arm, torso, stripe, near_arm, head, hair, eye)
    figure.stretch(facing, 0, about_point=ORIGIN)
    return figure.scale(height / 2.31, about_point=ORIGIN).shift(point(x, feet))


def newcomer(x=NEWCOMER_X, pose="rest", stride=0):
    return student(x, -2.22, 2.65, TEAL, pose=pose, stride=stride)


def sideline():
    heights = (1.02, 0.87, 1.06, 0.91, 0.98)
    return VGroup(*[
        student(x, y, height, GREY, facing=1 if i < 3 else -1)
        for i, ((x, y), height) in enumerate(zip(PEER_POSITIONS, heights))
    ])


def players(catching=False):
    return VGroup(student(2.07, -1.96, 2.5, BLUE, facing=-1, pose="catch" if catching else "rest"),
                  student(3.67, -1.64, 2.32, BLUE, facing=-1))


def club_ring(width=5.5, open_side=False, stroke=4):
    angle = 0.56
    line = Arc(start_angle=PI + angle, angle=TAU - 2 * angle) if open_side else Circle()
    line.stretch(width / 2, 0, about_point=ORIGIN).stretch(2.03, 1, about_point=ORIGIN)
    line.shift(point(GROUP_X, -0.26))
    return line.set_stroke(GREEN if open_side else BLUE, stroke).set_z_index(-3)


def notebook(x=-2.16, y=-1.40, size=29):
    book = plate("Robotics", GOLD, x, y, size=size, ground=DEEP_GOLD)
    spine = slab(0.10, book.box.height - 0.14, book.box.get_left()[0] + 0.09, y, GOLD, radius=0.04)
    book.add(spine.set_z_index(6))
    return book


def notebook_symbol(x=NEWCOMER_X):
    """The notebook itself stays in the student's hand while its tag sits clear."""
    cover = slab(0.46, 0.64, x + 0.79, -0.65, GOLD, radius=0.05)
    spine = slab(0.12, 0.61, x + 0.63, -0.65, DEEP_GOLD, radius=0.035)
    pages = slab(0.28, 0.05, x + 0.83, -0.40, TEXT, radius=0.02)
    return VGroup(cover, spine, pages).rotate(-14 * DEGREES).set_z_index(2)


def gate(x=-0.51, y=-0.75, width=1.04, height=3.02):
    """The physical block that opens or closes the route onto the court."""
    panel = slab(width, height, x, y, DEEP_RED)
    upright_l = slab(0.13, height, x - width / 2 + 0.07, y, RED, radius=0.06)
    upright_r = upright_l.copy().move_to(point(x + width / 2 - 0.07, y))
    rungs = VGroup(*[slab(width - 0.15, 0.11, x, y + (i - 2) * height / 6, RED, radius=0.05)
                    for i in range(5)])
    return VGroup(panel, upright_l, upright_r, rungs).set_z_index(2)


def gate_label():
    return plate("Teams full", RED, -0.51, 2.00, ground=DEEP_RED)


def gym(phase="open"):
    """Build a court state with the same locations for everyone who carries across the cut."""
    g = VGroup()
    g.court = court()
    g.scope = scope_tag(size=28)
    g.ring = club_ring(open_side=phase == "fair")
    g.people = players(catching=phase == "fair")
    g.peers = sideline()
    g.new = newcomer(pose="ask" if phase == "closed" else "rest")
    g.book = notebook() if phase == "closed" else notebook(-5.30, -1.21, size=24)
    g.add(g.court, g.scope, g.ring, g.peers, g.people, g.new, g.book)
    if phase == "closed":
        g.gate, g.sign = gate(), gate_label()
        g.symbol = notebook_symbol()
        g.ball = basketball(1.58, -1.20)
        g.add(g.gate, g.sign, g.symbol, g.ball)
    return g


def court_focus():
    return court().set_opacity(0.28)


def fast_arrow():
    return Arrow(point(-0.08, -0.17), point(4.22, -0.17), buff=0, color=GOLD,
                 stroke_width=17, max_tip_length_to_length_ratio=0.18)


def head_outline():
    outline = VMobject().set_points_as_corners([point(4.7, -2.15), point(4.7, -1.5), point(5.48, -1.38)])
    outline.add_points_as_corners([point(5.85, -0.93), point(5.85, 0.89), point(6.26, 1.11),
                                  point(5.86, 1.62), point(5.77, 2.15)])
    outline.add_cubic_bezier_curve_to(point(5.05, 3.08), point(2.9, 3.10), point(1.6, 2.75))
    outline.add_cubic_bezier_curve_to(point(-0.26, 2.62), point(-1.74, 1.59), point(-1.79, 0.42))
    outline.add_cubic_bezier_curve_to(point(-1.81, -0.65), point(-0.96, -1.25), point(-0.64, -1.67))
    outline.add_points_as_corners([point(-0.64, -2.16), point(4.7, -2.15)])
    outline.stretch(-1, 0, about_point=point(2.24, 0))
    outline.shift(RIGHT * 0.25)
    return outline.set_stroke(BLUE, 4).set_fill(DEEP_BLUE, 1)


def eye_symbol():
    left, right = point(-1.07, 1.43), point(-0.14, 1.43)
    return VGroup(ArcBetweenPoints(left, right, angle=-0.87, color=TEXT, stroke_width=4),
                  ArcBetweenPoints(left, right, angle=0.87, color=TEXT, stroke_width=4),
                  Dot(point(-0.69, 1.43), radius=0.12, color=GOLD))


def stamp(face, x, y):
    """Both sides of the same physical stamp share dimensions and placement."""
    warm = face == "Math whiz"
    border = GOLD if warm else RED
    surface = slab(3.5, 2.24, x, y, GOLD)
    face_ground = {"Math whiz": "#785A20", "No sports": "#53302B", "Stereotype": DEEP_GOLD}
    inset = slab(3.24, 1.99, x, y, face_ground[face])
    band = slab(3.01, 0.15, x, y + 0.78, "#F6CF69" if warm else border, radius=0.06)
    footer = slab(3.01, 0.10, x, y - 0.83, "#F6CF69" if warm else border, radius=0.04)
    body = VGroup(surface, inset, band, footer).set_z_index(2)
    label = T(face, size=43, color=TEXT, weight=BOLD).move_to(point(x, y)).set_z_index(3)
    return VGroup(body, label)


def prediction():
    """The predict scene ends on exactly the picture used for the pause and reveal."""
    p = VGroup()
    p.court = court_focus()
    p.scope = scope_tag(size=28)
    p.new = newcomer()
    p.stamp = stamp("Math whiz", -0.21, -0.56)
    p.grade = plate("Grade 8", GOLD, -0.21, 1.23, size=37, ground=DEEP_GOLD)
    p.question = question_card(
        QUESTION, y=3.22, size=38, max_w=10.5)
    p.question.set_z_index(5)
    p.options = VGroup(plate("Harmless", TEXT, -2.86, 2.23, size=33, ground=WALL),
                       plate("Stereotype", TEXT, 1.77, 2.23, size=33, ground=WALL))
    p.markers = VGroup()
    for choice in p.options:
        ring = Circle(radius=0.32, stroke_width=0, fill_color=TEXT, fill_opacity=1)
        blank = Circle(radius=0.17, stroke_width=0, fill_color=WALL, fill_opacity=1)
        p.markers.add(VGroup(ring, blank).next_to(choice, LEFT, buff=0.19).set_z_index(5))
    p.add(p.court, p.scope, p.new, p.stamp, p.grade, p.question, p.options, p.markers)
    return p


def chosen_door():
    frame = slab(2.16, 3.04, 3.74, -0.63, TEAL)
    opening = slab(1.93, 2.81, 3.74, -0.63, DEEP_TEAL, radius=0.08)
    label = plate("Chosen role", TEAL, 3.74, 1.44, ground=DEEP_TEAL)
    return VGroup(frame, opening, label)


def group_tag():
    tag = boxed_label("Robotics", color=GOLD, size=37, pad=0.36, fill_opacity=1)
    tag.box.set_fill(GOLD, opacity=1)
    tag.label.set_color(BG)
    return tag.move_to(point(-1.48, 0.22)).set_z_index(5)


def bias_beam():
    pivot = point(-1.32, -1.61)
    fulcrum = Polygon(point(-1.76, -2.51), point(-0.88, -2.51), pivot,
                      stroke_width=0, fill_color=LINEWORK, fill_opacity=1)
    plank = slab(5.37, 0.26, pivot[0], pivot[1], TEXT, radius=0.07)
    beam = VGroup(plank, slab(0.56, 0.48, -3.47, -1.25, GREY),
                  slab(0.56, 0.48, 0.83, -1.25, BLUE))
    axle = Dot(pivot, radius=0.105, color=BG)
    return fulcrum, beam, axle, pivot


def step_block(x, label, detail, color, fill):
    body = slab(3.42, 4.48, x, -0.05, fill, radius=0.24)
    header = slab(3.08, 0.12, x, 1.88, color, radius=0.055)
    name = T(label, size=32, color=color, weight=BOLD).move_to(point(x, 1.37))
    meaning = T(detail, size=29).move_to(point(x, 0.80))
    return VGroup(body, header, name, meaning).set_z_index(1)


def dotted_arrow(x):
    dots = VGroup(*[Dot(point(x - 0.78 + i * 0.19, -0.12), radius=0.039, color=TEXT)
                    for i in range(4)])
    tip = Triangle(fill_color=TEXT, fill_opacity=1, stroke_width=0).scale(0.105).rotate(-PI / 2)
    tip.move_to(point(x - 0.02, -0.12))
    # The block-to-block gutter is narrow; center the entire connector inside it.
    return VGroup(dots, tip).move_to(point(x, -0.12)).set_z_index(3)


def jersey(x, y):
    points = [(-0.43, 0.59), (-0.24, 0.71), (-0.12, 0.51), (0.12, 0.51), (0.24, 0.71),
              (0.43, 0.59), (0.68, 0.32), (0.53, 0.11), (0.36, 0.20), (0.36, -0.66),
              (-0.36, -0.66), (-0.36, 0.20), (-0.53, 0.11), (-0.68, 0.32)]
    shirt = Polygon(*[point(x + dx, y + dy) for dx, dy in points],
                    fill_color=RIVAL, fill_opacity=1, stroke_width=0)
    stripe = slab(0.64, 0.14, x, y - 0.37, DEEP_RED, radius=0.05)
    return VGroup(shirt, stripe).set_z_index(3)


def chain(closed=True):
    """The same three steps before and during the rewind."""
    c = VGroup()
    c.court, c.scope = court_focus(), scope_tag(size=28)
    c.belief = step_block(BELIEF, "Stereotype", "Belief", GOLD, DEEP_GOLD)
    c.attitude = step_block(ATTITUDE, "Prejudice", "Unfair attitude", RED, DEEP_RED)
    c.action = step_block(ACTION, "Discrimination", "Unfair action", RED, DEEP_RED)
    c.tag = slab(1.87, 1.15, BELIEF, -0.70, GOLD, radius=0.2).set_z_index(3)
    c.hole = Dot(point(BELIEF - 0.66, -0.70), radius=0.11, color=DEEP_GOLD).set_z_index(4)
    c.bubble = VGroup(Ellipse(width=2.86, height=1.95, stroke_color=RED, stroke_width=3.5)
                      .move_to(point(0, -0.65)),
                      Dot(point(-1.03, -1.65), radius=0.09, color=RED),
                      Dot(point(-1.17, -1.86), radius=0.05, color=RED)).set_z_index(2)
    c.jersey = jersey(0.63 if closed else 0.07, -0.65)
    c.first_arrow, c.second_arrow = dotted_arrow(-2.25), dotted_arrow(2.25)
    c.can = T("Can lead to", size=30, color=TEXT).move_to(point(-2.25, 2.96)).set_z_index(5)
    c.new = student(3.77, -1.93, 1.98, TEAL, pose="ask").set_z_index(2)
    c.gate = gate(4.73 if closed else 5.56, -0.91, width=0.47, height=1.88).set_z_index(4)
    c.add(c.court, c.scope, c.belief, c.attitude, c.action, c.tag, c.hole, c.bubble, c.jersey,
          c.first_arrow, c.second_arrow, c.can, c.new, c.gate)
    return c


def fair_path():
    return Arrow(point(-2.48, -2.06), point(1.50, -1.57), buff=0,
                 color=GREEN, stroke_width=10, max_tip_length_to_length_ratio=0.13).set_z_index(-2)


def basketball(x, y):
    skin = Circle(radius=0.31, stroke_width=0, fill_color="#DF9D68", fill_opacity=1).move_to(point(x, y))
    seam = Line(point(x - 0.30, y), point(x + 0.30, y), color=BG, stroke_width=2)
    curve = ArcBetweenPoints(point(x, y - 0.30), point(x, y + 0.30), angle=1.14, color=BG, stroke_width=2)
    return VGroup(skin, seam, curve).set_z_index(2)


class S00Hook(SpokenScene):
    def construct(self):
        g = gym("closed")
        lead_in = newcomer(-5.33)
        book = notebook(-3.59, -1.40)
        held = notebook_symbol(-5.33)
        self.add(g.court, g.scope, g.ring, g.people, lead_in, held, book)

        self.at("why would")
        mark = VGroup(slab(1.24, 1.27, -3.59, 0.17, GOLD, radius=0.22),
                      T("?", size=83, color=BG, weight=BOLD).move_to(point(-3.59, 0.17)))
        self.play(GrowFromCenter(mark), run_time=0.75)
        self.play(Indicate(held, color=GOLD, scale_factor=1.12), run_time=0.88)
        self.at("keep someone out")
        self.play(g.ring.animate.set_fill(BLUE, opacity=0.19), run_time=1.18)

        self.at("a new student")
        self.play(FadeOut(mark), Transform(lead_in, newcomer(-4.86, stride=0.25)),
                  book.animate.shift(RIGHT * 0.47), held.animate.shift(RIGHT * 0.47), run_time=0.68)
        self.play(Transform(lead_in, newcomer(-4.37, stride=-0.23)),
                  book.animate.shift(RIGHT * 0.49), held.animate.shift(RIGHT * 0.49), run_time=0.68)
        self.play(Transform(lead_in, newcomer(-4.17)), book.animate.shift(RIGHT * 0.20),
                  held.animate.shift(RIGHT * 0.20), run_time=0.75)

        self.at("asked to join")
        self.play(Transform(lead_in, g.new), Transform(held, g.symbol), book.animate.move_to(g.book), run_time=1.07)
        self.at("before anyone saw")
        self.play(FadeIn(g.ball), g.ring.animate.set_stroke(width=6).set_fill(opacity=0), run_time=1.02)
        self.at("two players whispered")
        thought = plate("Robotics kids can’t play", GOLD, 2.55, 2.17, size=30, ground=DEEP_GOLD)
        self.play(FadeIn(thought), run_time=1.18)
        self.play(thought.box.animate.set_fill("#62461E"), run_time=0.90)
        self.play(thought.box.animate.set_fill(DEEP_GOLD), run_time=0.40)

        self.at("then they said")
        self.play(swap(thought, g.sign, run_time=1.25),
                  GrowFromEdge(g.gate, DOWN), g.ring.animate.set_stroke(width=4), run_time=1.25)
        self.at("five nearby classmates")
        self.play(LaggedStart(*(FadeIn(peer) for peer in g.peers), lag_ratio=0.23), run_time=1.75)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Fast Labels and Fair Choices"
    LESSON = "Stereotypes, Fairness and Speaking Up"

    def construct(self):
        g = gym("closed")
        title = fit_text(self.TITLE, max_w=11.2, size=45, font=TITLE_FONT, min_size=32)
        title.move_to(point(-0.40, 3.22))
        self.add(g)
        self.play(FadeIn(title), run_time=0.32)
        self.wait(1.68)


class S02Shortcuts(SpokenScene):
    def construct(self):
        g = gym("closed")
        field = court_focus()
        outline = head_outline().set_z_index(-2)
        eye = eye_symbol()
        self.add(g)
        self.at("to see why")
        self.play(FadeOut(g.sign), run_time=0.34)
        self.play(FadeOut(g.peers), FadeOut(g.gate), FadeOut(g.ring), FadeOut(g.people), FadeOut(g.ball),
                  Transform(g.court, field), GrowFromPoint(outline, point(2.8, 0.39)), run_time=1.95)
        self.play(FadeIn(eye), run_time=0.6)

        self.at("the players saw")
        detail = notebook_symbol().scale(2.4).move_to(point(-2.69, 0.10))
        self.play(Transform(g.symbol, detail), run_time=1.13)
        self.play(Indicate(eye, scale_factor=1.10, color=TEXT), run_time=0.67)
        self.at("a clue that brought")
        memories = VGroup(*[slab(0.75, 0.51, x, y, GOLD, radius=0.08)
                            for x, y in [(3.16, 0.23), (4.06, 0.23), (3.41, -0.49), (4.31, -0.49)]])
        signal = VMobject().set_points_smoothly([point(-0.36, 1.36), point(0.57, 0.49),
                                                 point(1.58, 0.64), point(2.79, 0.28)])
        signal.set_stroke(TEAL, 6)
        self.play(Create(signal), Transform(g.symbol, notebook_symbol()),
                  eye[2].animate.set_color(TEAL), run_time=0.9)
        self.play(LaggedStart(*[GrowFromCenter(tile) for tile in memories], lag_ratio=0.24), run_time=1.35)
        memory_label = T("Stored memories", size=31).move_to(point(3.49, -1.05))
        self.play(FadeIn(memory_label), run_time=0.55)

        self.at("brains save effort")
        self.play(FadeOut(signal), FadeOut(memory_label),
                  memories.animate.arrange_in_grid(rows=2, cols=2, buff=0.10).move_to(point(1.93, -0.17)),
                  run_time=1.45)
        self.at("into groups quickly")
        arrow = fast_arrow()
        title = T("Fast shortcut", size=35, color=GOLD, weight=BOLD).move_to(point(2.12, -0.93))
        self.play(ReplacementTransform(memories, arrow, run_time=0.95), FadeIn(title, run_time=0.65))

        self.at("these shortcuts happen")
        silhouettes = VGroup(*[student(x, -1.50, height, BLUE, facing=facing)
                               for x, height, facing in [(0.45, 1.3, 1), (2.1, 1.45, -1), (3.8, 1.22, 1)]])
        mini_arrows = VGroup(*[Arrow(point(x - 0.49, 0.37), point(x + 0.49, 0.37),
                                    color=GOLD, buff=0, stroke_width=6)
                              for x in (0.45, 2.10, 3.80)])
        self.play(FadeOut(arrow), FadeOut(title), run_time=0.38)
        self.play(FadeIn(silhouettes), run_time=0.66)
        self.at("automatically")
        self.play(LaggedStart(*[GrowArrow(symbol) for symbol in mini_arrows], lag_ratio=0.27), run_time=0.73)
        self.at("use one")
        self.play(FadeOut(silhouettes), FadeOut(mini_arrows), run_time=0.47)
        self.play(FadeIn(arrow), run_time=0.58)
        self.finish()


class S03Stereotype(SpokenScene):
    def construct(self):
        g = gym()
        active, person, book = court_focus(), newcomer(pose="ask"), notebook()
        held = notebook_symbol()
        outline = head_outline().set_z_index(-2)
        eye = eye_symbol()
        arrow = fast_arrow()
        self.add(active, g.scope, person, book, held, outline, eye, arrow)

        self.at("when a fast shortcut")
        self.play(FadeOut(outline), FadeOut(eye), FadeOut(book), FadeOut(held), Transform(person, g.new),
                  Transform(active, g.court), FadeIn(g.ring), FadeIn(g.people), run_time=1.35)
        card = stamp("Stereotype", -3.92, 1.06)
        self.at("broad belief about")
        self.play(ReplacementTransform(arrow, card[0]), run_time=1.35)
        self.at("it is a stereotype")
        self.play(FadeIn(card[1]), run_time=0.68)

        self.at("assuming robotic students")
        no_sports = stamp("No sports", -3.92, 0.74)
        self.play(swap(card[1], no_sports[1], run_time=1.30),
                  Transform(card[0], no_sports[0]), run_time=1.30)
        slots = VGroup(*[slab(0.53, 0.50, x, -0.70, DEEP_TEAL, radius=0.075)
                         for x in (-3.75, -3.15, -2.55)])
        self.at("one harsh example")
        self.play(LaggedStart(*[GrowFromCenter(slot) for slot in slots], lag_ratio=0.25), run_time=1.15)
        self.at("replaces a real person")
        self.play(card[0].animate.shift(DOWN * 1.11), no_sports[1].animate.shift(DOWN * 1.11),
                  run_time=2.04)
        self.at("anyone checks what")
        self.play(FadeOut(slots), FadeOut(g.people), FadeOut(g.ring),
                  Transform(active, court_focus()), run_time=1.30)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        p = prediction()
        harsh = stamp("No sports", -3.92, -0.37)
        self.add(p.court, p.scope, p.new, harsh)

        self.at("now test a twist")
        self.play(harsh.animate.move_to(point(-0.21, -0.56)), run_time=2.05)
        self.at("flip the harsh label")
        axis = harsh.get_center()
        self.play(FadeOut(harsh[1]), Rotate(harsh[0], angle=PI / 2, axis=UP, about_point=axis),
                  run_time=0.70)
        self.remove(harsh[0])
        reverse = p.stamp[0].copy().rotate(-PI / 2, axis=UP, about_point=axis)
        self.add(reverse)
        self.play(Rotate(reverse, angle=PI / 2, axis=UP, about_point=axis), run_time=0.74)
        self.remove(reverse)
        self.add(p.stamp[0])
        self.at("that sounds positive")
        self.play(FadeIn(p.stamp[1]), run_time=0.77)

        self.at("imagine expecting")
        self.play(GrowFromCenter(p.grade.box), run_time=0.75)
        self.play(FadeIn(p.grade.label), run_time=0.50)
        self.at("to excel at math")
        self.play(Indicate(p.stamp[0][1], color="#9B782D", scale_factor=1), run_time=1.32)

        self.at("is that flattering label")
        self.play(FadeIn(p.question), run_time=0.91)
        self.at("harmless")
        self.play(FadeIn(p.options[0]), run_time=0.82)
        self.at("or is it still")
        self.play(FadeIn(p.options[1]), run_time=0.85)
        self.at("bends fairness", lead=-0.99)
        self.play(*(GrowFromCenter(marker) for marker in p.markers), run_time=0.64, rate_func=linear)
        self.finish()


class S05PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(prediction())
        self.wait(float(os.environ["KX_DURATION"]))


class S06Reveal(SpokenScene):
    def construct(self):
        p = prediction()
        self.at("still a stereotype")
        p.options[1].box.set_stroke(GOLD).set_fill("#856522")
        p.options[1].label.set_color(TEXT)
        p.markers[1][0].set_fill(GOLD, opacity=1)
        p.markers[1][1].set_fill(DEEP_GOLD, opacity=1)
        self.add(*p)
        self.at("even a flattering belief")
        self.play(FadeOut(p.question), FadeOut(p.options), FadeOut(p.markers), run_time=0.55)
        self.play(p.grade.animate.shift(UP * 0.79), run_time=0.55)
        door = chosen_door()
        self.at("instead of the individual")
        self.play(FadeIn(door), run_time=1.12)

        self.at("overlooks real strengths")
        self.play(p.stamp.animate.shift(LEFT * 1.44 + UP * 0.04), run_time=1.40)
        self.at("can steer someone")
        self.play(p.stamp.animate.move_to(point(3.73, -0.54)), FadeOut(p.grade), run_time=1.65)

        self.at("checking individual facts")
        g = gym()
        self.play(FadeOut(p.stamp), FadeOut(door), run_time=0.58)
        self.play(Transform(p.court, g.court), FadeIn(g.ring), FadeIn(g.people), run_time=0.61)
        ga = group_tag()
        ga.shift(UP * 1.30)
        self.at("fast group shortcuts")
        self.play(FadeIn(ga, shift=DOWN * 0.92), run_time=1.10)
        self.at("bend fairness")
        self.play(ga.animate.move_to(point(-1.48, 0.22)), run_time=2.03)
        self.finish()


class S07Ingroup(SpokenScene):
    def construct(self):
        g = gym()
        label = group_tag()
        self.add(g.court, g.scope, g.ring, g.people, g.new, label)
        self.at("a label can also")
        self.play(FadeOut(label), run_time=0.47)
        wide = club_ring(width=6.55).set_fill(BLUE, opacity=0.20)
        wide.shift(LEFT * 0.43)
        self.play(Transform(g.ring, wide), run_time=1.62)
        self.at("called an in")
        name = T("In-group", size=40, color=BLUE, weight=BOLD).move_to(point(2.62, 3.13))
        self.play(FadeIn(name), run_time=1.0)

        self.at("belonging shapes")
        dashes = VGroup(*[Arc(start_angle=i * TAU / 18, angle=0.19, radius=1, color=BLUE, stroke_width=3)
                          for i in range(18)])
        dashes.stretch_to_fit_width(6.05).stretch_to_fit_height(3.62).move_to(point(2.62, -0.26))
        dashes.set_z_index(-2)
        self.play(LaggedStart(*[Create(dash) for dash in dashes], lag_ratio=0.11),
                  g.ring.animate.set_fill(BLUE, opacity=0.32), run_time=2.02)
        self.at("the unwritten rules")
        norms = T("Unwritten norms", size=32, color=BLUE).move_to(point(2.62, 2.23))
        self.play(FadeIn(norms), run_time=0.85)

        self.at("on average")
        fulcrum, beam, axle, pivot = bias_beam()
        avg = T("Average judgment", size=30).move_to(point(-3.55, 1.16))
        self.play(FadeOut(g.new), FadeOut(norms), FadeIn(fulcrum), FadeIn(beam), FadeIn(axle),
                  FadeIn(avg), run_time=1.08)
        self.at("judgment can tilt")
        self.play(Rotate(beam, angle=-8 * DEGREES, about_point=pivot), run_time=1.59)
        self.at("though many people")
        dots = VGroup(*[Dot(point(x, y), radius=0.08, color=TEXT) for x, y in ((1.9, 0.95), (3.5, 0.95))])
        even = T("No bias", size=30).move_to(point(2.72, 2.09))
        halos = VGroup(*[slab(1.34, 2.76, x, y, "#254657", radius=0.52)
                         for x, y in ((2.07, -0.51), (3.67, -0.33))]).set_z_index(-1)
        self.play(FadeIn(halos), LaggedStart(*[GrowFromCenter(dot) for dot in dots], lag_ratio=0.27),
                  run_time=1.03)
        self.play(FadeIn(even), run_time=0.67)

        self.at("how much it tilts")
        example = T("One example", size=28, color=TEXT).move_to(point(-3.55, 0.41))
        self.play(FadeIn(example), run_time=0.70)
        self.at("noticeable and meaningful")
        self.play(g.ring.animate.set_stroke(width=8).set_fill(BLUE, opacity=0.48),
                  Rotate(beam, angle=-4 * DEGREES, about_point=pivot),
                  run_time=1.90)
        self.finish()


class S08PrejudiceDiscrimination(SpokenScene):
    def construct(self):
        c = chain(closed=False)
        self.add(c.court, c.scope)
        self.at("left unchecked")
        self.play(GrowFromCenter(c.belief[0]), FadeIn(c.belief[1]), run_time=0.9)
        self.at("a group belief")
        self.play(FadeIn(VGroup(*c.belief[2:], c.tag, c.hole)), run_time=0.73)
        self.at("can feed")
        self.play(FadeIn(c.can), GrowFromEdge(c.first_arrow, LEFT), run_time=0.54)
        self.play(FadeIn(c.attitude), Create(c.bubble[0]), FadeIn(c.bubble[1:]), run_time=0.83)
        self.at("and then an unfair")
        self.play(GrowFromEdge(c.second_arrow, LEFT), run_time=0.52)
        self.play(FadeIn(c.action), FadeIn(c.new), GrowFromEdge(c.gate, DOWN), run_time=1.20)

        self.at("disliking a player")
        self.play(FadeIn(c.jersey), run_time=0.93)
        self.at("a rival school")
        self.play(c.jersey.animate.shift(RIGHT * 0.56), run_time=1.55)
        self.at("shutting our new student")
        self.play(c.gate.animate.shift(LEFT * 0.83), run_time=1.82)
        self.at("because of their club")
        self.play(Indicate(c.gate[1], color=TEXT, scale_factor=1),
                  Indicate(c.gate[2], color=TEXT, scale_factor=1), run_time=1.63)
        self.finish()


class S09CheckPerson(SpokenScene):
    def construct(self):
        c = chain()
        g = gym()
        self.add(*c)
        self.at("now rewind")
        self.play(c.gate.animate.shift(RIGHT * 0.83), c.jersey.animate.shift(LEFT * 0.56), run_time=1.04)
        self.play(FadeOut(VGroup(c.belief, c.attitude, c.action, c.tag, c.hole, c.bubble, c.jersey,
                                 c.first_arrow, c.second_arrow, c.can, c.new, c.gate)), run_time=0.55)
        self.play(Transform(c.court, g.court), FadeIn(g.ring), FadeIn(g.people), FadeIn(g.new), run_time=0.45)
        belief = plate("Stereotype", GOLD, -4.92, -3.28, ground=DEEP_GOLD)
        pause = plate("Pause and check", GREEN, -0.10, -3.28, ground=DEEP_GREEN)
        branch = CurvedArrow(belief.get_right() + RIGHT * 0.10, pause.get_left() + LEFT * 0.10,
                             angle=0.62, tip_length=0.23, color=GREEN, stroke_width=6)
        full_book = notebook(-2.4, -1.49, size=31)
        self.at("a pause")
        self.play(FadeIn(belief), FadeIn(full_book), Create(branch), run_time=1.0)
        self.play(FadeIn(pause), run_time=0.66)

        self.at("instead of judging")
        self.play(FadeOut(full_book, scale=0.78), run_time=0.7)
        self.play(FadeIn(g.book), run_time=0.70)
        ball = basketball(-2.86, -0.65)
        self.at("a player checks")
        self.play(Transform(g.new, newcomer(pose="pass")), FadeIn(ball),
                  Transform(g.people, players(catching=True)), run_time=1.01)
        self.at("real skills")
        travel = ArcBetweenPoints(ball.get_center(), point(1.10, -0.56), angle=-0.48)
        trace = travel.copy().set_stroke(TEAL, width=9).set_z_index(1)
        self.play(MoveAlongPath(ball, travel), Create(trace), run_time=1.68, rate_func=smooth)

        self.at("checking individual facts")
        facts = plate("Individual facts", TEAL, -0.10, -3.28, ground=DEEP_TEAL)
        prejudice = plate("Prejudice", RED, 0.20, 3.10, ground=DEEP_RED)
        discrimination = plate("Discrimination", RED, 3.69, 3.10, ground=DEEP_RED)
        self.play(swap(pause, facts, run_time=1.15), FadeIn(prejudice), FadeIn(discrimination),
                  FadeOut(trace), run_time=1.15)
        self.at("from bending attitudes")
        self.play(FadeOut(prejudice), run_time=1.10)
        self.at("shutting someone out")
        self.play(FadeOut(discrimination), FadeOut(belief), FadeOut(branch), run_time=1.16)

        self.at("looking past a quick label")
        fair = gym("fair")
        self.play(Transform(g.ring, fair.ring), Transform(g.new, fair.new), GrowArrow(fair_path()),
                  FadeIn(fair.peers), FadeOut(facts), run_time=2.39)
        self.finish()


class S10ReturnAndHandoff(SpokenScene):
    def construct(self):
        g = gym("fair")
        self.add(*g)
        path = fair_path()
        closed = gym("closed")
        ball = basketball(1.10, -0.56)
        self.add(path, ball)

        self.at("one quick label")
        self.play(FadeOut(path), Transform(g.ring, closed.ring), GrowFromEdge(closed.gate, UP),
                  FadeOut(ball), run_time=1.20)
        self.play(FadeIn(closed.sign), run_time=0.45)
        self.at("while checking")
        self.play(FadeOut(closed.sign), closed.gate.animate.shift(UP * 0.80).set_opacity(0),
                  Transform(g.ring, club_ring(open_side=True)), GrowArrow(path), run_time=2.47)
        self.remove(closed.gate)

        self.at("next look back")
        enlarged = VGroup(*[student(x, -1.51, height, GREY, facing=1 if i < 3 else -1)
                            for i, (x, height) in enumerate(zip((-4.52, -2.25, 0, 2.25, 4.52),
                                                                  (2.65, 2.43, 2.83, 2.50, 2.73)))])
        self.play(FadeOut(g.book), run_time=0.38)
        self.play(FadeOut(g.new), FadeOut(g.people), FadeOut(g.ring), FadeOut(path),
                  Transform(g.court, court_focus()), Transform(g.peers, enlarged), run_time=4.35)

        self.at("why do witnesses hesitate")
        mark = VGroup(slab(1.48, 1.54, 0, 2.24, GOLD, radius=0.25),
                      T("?", size=98, color=BG, weight=BOLD).move_to(point(0, 2.24)))
        self.play(FadeIn(mark, shift=UP * 0.46), run_time=1.74)
        self.at("what safe steps")
        q = question_card("What helps witnesses speak up?", y=-3.07, size=38)
        self.play(FadeIn(q, shift=UP * 0.14), run_time=1.72)
        self.finish()


class S11End(EndCard):
    LINE = "Checking individual facts can interrupt shortcuts that bend fairness."
