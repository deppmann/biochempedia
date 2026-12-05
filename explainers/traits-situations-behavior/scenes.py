"""A spiral notebook carries the classroom scenes and the student's observations.

Colour map: BLUE is Student A and their ratings, TEAL is the other classmate,
GOLD is the average, and TEXT is neutral lettering and setting cues. Slate
fills supply the notebook, furnishings, and other students' neutral clothes.
"""

from bp_parts import *


PAPER = "#29374D"
FACING = "#263348"
FOCUS_PAPER = "#3B5069"
PAPER_EDGE = "#53627B"
COVER = "#203048"
INK = "#697C98"
FURNITURE = "#475A75"
LIGHT = "#A4B6CD"
NEUTRAL = "#889BB7"
RATING_INK = "#234355"
RATINGS = (
    ("Library", "library", 2),
    ("Math class", "math", 2),
    ("Science lab", "science", 4),
    ("Lunch", "lunch", 6),
    ("Club planning", "club", 5),
)
VALUES = tuple(value for _, _, value in RATINGS)
TOTAL = sum(VALUES)
AVERAGE = TOTAL / len(VALUES)
AVERAGE_TEXT = f"Average {AVERAGE:.1f}"
QUESTION = "Which rating appeared most?"
ROOM_X = 3.17


def point(x, y):
    return np.array([x, y, 0.0])


def slab(w, h, x, y, color, radius=0.12, opacity=1, edge=None):
    return RoundedRectangle(
        width=w, height=h, corner_radius=min(radius, w / 2, h / 2),
        fill_color=color, fill_opacity=opacity,
        stroke_color=edge or color, stroke_width=2 if edge else 0,
    ).move_to(point(x, y))


def stroke(coords, color=TEXT, width=3):
    path = VMobject(stroke_color=color, stroke_width=width)
    path.set_points_as_corners([point(x, y) for x, y in coords])
    path.set_cap_style(CapStyleType.ROUND)
    path.joint_type = LineJointType.ROUND
    return path


def spiral(x, y):
    return Arc(radius=0.14, start_angle=-0.18, angle=TAU - 0.85, color=LIGHT,
               stroke_width=3.2).stretch(1.50, 0).move_to(point(x, y))


def notebook(binding=True):
    """The open pages, used at the same position in every notebook spread."""
    backing = slab(12.77, 6.73, 0, -0.19, COVER, 0.26)
    leaves = VGroup(
        slab(6.18, 6.44, -3.19, -0.17, PAPER_EDGE, 0.21),
        slab(6.18, 6.44, 3.19, -0.17, PAPER_EDGE, 0.21),
        slab(6.10, 6.36, -3.18, -0.05, PAPER, 0.21),
        slab(6.10, 6.36, 3.18, -0.05, FACING, 0.21),
    )
    rings = VGroup()
    if binding:
        rings.add(*(spiral(0, y) for y in (2.79, 1.99, 1.19, 0.39, -0.41, -1.21, -2.01, -2.81)))
    return VGroup(backing, leaves, rings)


def continuous_pages():
    """A fold-out notebook sheet for graphics that run across the binding."""
    book = notebook(binding=False)
    sheet = slab(11.75, 6.04, 0, -0.03, PAPER, 0.17)
    return VGroup(book, sheet)


def closed_notebook():
    book = VGroup(
        slab(7.56, 5.44, 0, -0.55, PAPER_EDGE, 0.27),
        slab(7.67, 5.38, 0, -0.36, COVER, 0.26),
        slab(0.48, 5.19, -3.52, -0.36, FURNITURE, 0.11),
    )
    book.add(VGroup(*(spiral(-3.69, y) for y in (1.81, 1.13, 0.45, -0.23, -0.91, -1.59, -2.27))))
    return book


def heading(text, x=0, y=2.64, size=36, color=TEXT):
    return T(text, size, color, weight=SEMIBOLD).move_to(point(x, y))


def made_up(x=-3.82, y=2.52):
    return heading("Made-up ratings", x, y, 30)


def average_badge(x=0, y=0, size=35):
    return boxed_label(AVERAGE_TEXT, GOLD, size=size, pad=0.27, min_size=28,
                       fill_opacity=0.11).move_to(point(x, y))


def predict_question():
    backing = slab(9.25, 0.84, 0, 2.91, FURNITURE, 0.15).set_z_index(1)
    question = question_card(QUESTION, y=2.91, color=TEXT, size=41).move_to(point(0, 2.91)).set_z_index(2)
    return VGroup(backing, question)


def prediction_frame():
    return closed_notebook(), average_badge(y=-0.36, size=51).set_z_index(3), predict_question()


def average_equation():
    formula = heading("Sum ÷ number of ratings", y=1.40, size=39)
    quotient = M(f"{TOTAL} ÷", 51).move_to(point(-2.47, -0.68))
    denominator = M(f"{len(VALUES)} =", 51).move_to(point(-0.24, -0.68))
    result = M(f"{AVERAGE:.1f}", 59, GOLD).move_to(point(2.13, -0.68))
    return formula, quotient, denominator, result


def arm(color, start, elbow, hand, pen=False):
    sleeve = stroke((start, elbow, hand), color, 15)
    fingers = Dot(point(*hand), radius=0.065, color=color)
    x, y = hand
    pencil = stroke(((x - 0.08, y + 0.16), (x + 0.09, y - 0.13)), TEXT, 3.2).set_stroke(opacity=int(pen))
    return VGroup(sleeve, fingers, pencil)


def student(color=BLUE, pose="rest", face=1):
    poses = {
        "rest": ((0.38, 0.01), (0.49, 0.21)),
        "write": ((0.37, -0.06), (0.52, -0.08)),
        "write_more": ((0.39, -0.05), (0.66, -0.06)),
        "listen": ((0.40, -0.06), (0.47, -0.09)),
        "tell": ((0.48, 0.18), (0.69, 0.55)),
        "tell_wide": ((0.49, 0.25), (0.81, 0.37)),
        "laugh": ((0.46, 0.13), (0.58, 0.42)),
        "wave": ((0.42, 0.37), (0.58, 0.79)),
        "wave_out": ((0.53, 0.36), (0.80, 0.64)),
    }
    elbow, hand = poses[pose]
    torso = slab(0.62, 0.77, -0.03, 0.16, color, 0.22)
    head = Circle(radius=0.30, stroke_width=0, fill_color=LIGHT, fill_opacity=1).move_to(point(0, 0.83))
    hair = Arc(radius=0.298, start_angle=0.05, angle=PI + 0.20, color=COVER,
               stroke_width=9).move_arc_center_to(point(0, 0.87))
    eye = Dot(point(0.12, 0.84), radius=0.036, color=BG)
    smiling = pose in ("tell", "tell_wide", "wave", "wave_out")
    mouth = ArcBetweenPoints(point(0.04, 0.71), point(0.19, 0.72), angle=0.8 if smiling else 0,
                             color=BG, stroke_width=2.3)
    if pose == "laugh":
        eye = ArcBetweenPoints(point(0.07, 0.84), point(0.17, 0.85), angle=-1.1, color=BG, stroke_width=2.3)
        mouth = Ellipse(width=0.16, height=0.11, fill_color=BG, fill_opacity=1, stroke_width=0).move_to(point(0.12, 0.71))
    other_arm = arm(color, (-0.25, 0.35), (-0.44, 0.10), (-0.25, -0.04))
    active_arm = arm(color, (0.21, 0.36), elbow, hand, pen=pose.startswith("write"))
    figure = VGroup(other_arm, torso, head, hair, eye, mouth, active_arm)
    if face == -1:
        figure.flip(UP, about_point=ORIGIN)
    return figure


def person_at(x, y, scale, color=BLUE, pose="rest", face=1):
    return student(color, pose, face).scale(scale, about_point=ORIGIN, scale_stroke=True).shift(point(x, y))


def notebook_marks(x, y, count, color=INK):
    return VGroup(*(stroke(((x, y - 0.10 * i), (x + width, y - 0.10 * i)), color, 2.4)
                    for i, width in enumerate((0.32, 0.25, 0.30, 0.21)[:count])))


def math_desk(x, y, scale=1, marks=1):
    desk = VGroup(
        stroke(((-0.91, -0.39), (-1.00, -0.88)), INK, 8),
        stroke(((0.87, -0.39), (0.96, -0.88)), INK, 8),
        slab(2.28, 0.39, 0, -0.26, FURNITURE),
        Polygon(point(-1.06, -0.20), point(-0.83, 0.02), point(0.83, 0.02), point(1.08, -0.20),
                fill_color=INK, fill_opacity=1, stroke_width=0),
        slab(0.53, 0.31, 0.47, -0.11, TEXT, 0.035).rotate(-0.10),
        notebook_marks(0.27, -0.06, marks),
    )
    return desk.scale(scale, about_point=ORIGIN, scale_stroke=True).shift(point(x, y))


def math_board(x, y):
    board = slab(3.97, 1.90, x, y, COVER, 0.13)
    triangle = stroke(((-0.63, -0.50), (-0.63, 0.49), (0.57, -0.50), (-0.63, -0.50)), LIGHT, 3.4)
    corner = stroke(((-0.45, -0.50), (-0.45, -0.32), (-0.63, -0.32)), LIGHT, 2.6)
    return VGroup(board, VGroup(triangle, corner).scale(0.75).shift(point(x + 0.88, y + 0.21)))


def lunch_window(x, y):
    window = slab(3.97, 1.90, x, y, COVER, 0.13)
    panes = VGroup(*(slab(1.04, 1.36, x + dx, y, FURNITURE, 0.06) for dx in (-1.17, 0, 1.17)))
    return VGroup(window, panes)


def lunch_table(x, y):
    return VGroup(
        stroke(((x - 1.47, y - 0.18), (x - 1.67, y - 1.20)), INK, 10),
        stroke(((x + 1.47, y - 0.18), (x + 1.67, y - 1.20)), INK, 10),
        slab(4.16, 0.45, x, y - 0.14, FURNITURE, 0.15),
        Ellipse(width=4.18, height=0.58, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(point(x, y + 0.06)),
        *[Ellipse(width=0.57, height=0.17, fill_color=LIGHT, fill_opacity=1, stroke_width=0).move_to(point(x + dx, y + 0.08))
          for dx in (-1.17, 0.05, 1.20)],
    )


def room_spread(math_pose="write", story_pose="tell", friend_pose="listen", marks=1):
    """The same student, desk and lunch table at every return to the hook."""
    math = -ROOM_X
    lunch = ROOM_X
    left = VGroup(math_board(math, 1.05), math_desk(math, -0.89, 1.53, marks))
    right = VGroup(lunch_window(lunch, 1.05), lunch_table(lunch, -1.05))
    writer = person_at(math - 0.31, -0.66, 1.54, pose=math_pose)
    storyteller = person_at(lunch - 1.23, -0.75, 1.35, pose=story_pose)
    friend = person_at(lunch + 1.20, -0.75, 1.30, TEAL, friend_pose, -1)
    listener = person_at(lunch + 0.07, -0.46, 0.99, NEUTRAL, "listen", -1)
    for figure in (writer, storyteller, friend, listener):
        figure.set_z_index(2)
    right.add(listener)
    math_label = heading("Math class", math, 2.47, 36)
    lunch_label = heading("Lunch", lunch, 2.47, 36)
    return notebook(), left, right, writer, storyteller, friend, math_label, lunch_label


def room_icon(kind, color=LIGHT):
    """Small pen sketches from the notebook margin, with no scaled lettering."""
    if kind == "library":
        return VGroup(
            *(slab(0.16, h, x, (h - 0.74) / 2, color, 0.035)
              for x, h in ((-0.32, 0.66), (-0.12, 0.74), (0.08, 0.58))),
            slab(0.16, 0.60, 0.30, -0.07, color, 0.035).rotate(0.24),
            stroke(((-0.52, -0.41), (0.53, -0.41)), color, 3),
        )
    if kind == "math":
        return VGroup(
            slab(1.09, 0.74, 0, 0, COVER, 0.08, opacity=0, edge=color),
            stroke(((-0.28, -0.21), (-0.28, 0.18), (0.26, -0.21), (-0.28, -0.21)), color, 2.5),
        )
    if kind == "science":
        return VGroup(
            stroke(((-0.15, 0.37), (-0.15, 0.05), (-0.40, -0.33), (0.40, -0.33),
                    (0.15, 0.05), (0.15, 0.37)), color, 3),
            stroke(((-0.22, 0.37), (0.22, 0.37)), color, 3),
            stroke(((-0.26, -0.16), (0.26, -0.16)), color, 2.4),
        )
    if kind == "lunch":
        plate = Ellipse(width=0.70, height=0.70, stroke_color=color, stroke_width=3)
        rim = Circle(radius=0.23, color=color, stroke_width=2)
        fork = stroke(((-0.50, -0.32), (-0.50, 0.30)), color, 3)
        knife = stroke(((0.50, -0.32), (0.50, 0.30)), color, 4)
        return VGroup(plate, rim, fork, knife)
    if kind == "robotics":
        return VGroup(
            slab(0.89, 0.53, 0, -0.05, COVER, 0.09, edge=color),
            Dot(point(-0.17, -0.02), radius=0.07, color=color),
            Dot(point(0.17, -0.02), radius=0.07, color=color),
            stroke(((0, 0.24), (0, 0.39)), color, 3),
            Dot(point(0, 0.41), radius=0.065, color=color),
        )
    return VGroup(
        slab(0.90, 0.76, 0, 0, COVER, 0.06, opacity=0, edge=color),
        *(stroke(((-0.26, y), (-0.17, y - 0.06), (-0.06, y + 0.05)), color, 2.5) for y in (0.16, -0.10)),
        *(stroke(((0.05, y), (0.26, y)), color, 2.5) for y in (0.16, -0.10)),
    )


def rating_at(i):
    name, kind, value = RATINGS[i]
    x = (i - 2) * 2.23
    base = slab(2.04, 3.12, x, -1.17, RATING_INK, 0.14)
    art = room_icon(kind, BLUE).move_to(point(x, -0.53))
    label = fit_text(name, max_w=1.88, size=28, min_size=28, max_lines=2).move_to(point(x, -1.55))
    number = M(str(value), 44, BLUE).move_to(point(x, -2.37))
    return VGroup(base, art, label, number)


def rating_row():
    return VGroup(*(rating_at(i) for i in range(len(RATINGS))))


def talk_scale():
    axis = Plot(box=(-4.73, 4.73, 1.34, 1.43), xr=(1, 7), yr=(0, 1), color=TEXT, stroke=3)
    ticks = VGroup(*(Line(axis.pt(i, 0) + UP * 0.085, axis.pt(i, 0) + DOWN * 0.085,
                          color=TEXT, stroke_width=3) for i in range(1, 8)))
    return VGroup(axis.axes[0], ticks)


def endpoint_labels():
    return VGroup(heading("1 Very quiet", -4.37, 0.78, 30), heading("7 Very talkative", 4.15, 0.78, 30))


def tally_axes():
    axes = Plot(box=(-4.75, 4.95, -2.21, 1.53), xr=(1, 7), yr=(0, 2.5),
                xticks=range(1, 8), yticks=(1, 2), xlabel="Talkativeness rating", ylabel="Count",
                color=TEXT, size=30, label_size=30, stroke=3)
    axes.ylabel.shift(LEFT * 0.40)
    return axes


def tally_slots():
    seen = {}
    places = []
    for value in VALUES:
        place = seen.get(value, 0)
        places.append((value, place))
        seen[value] = place + 1
    return places


def tally_tile(axes, i, ghost=False):
    value, level = tally_slots()[i]
    x, y, _ = axes.pt(value, level + 0.5)
    unit = axes.pt(1, 1)[1] - axes.pt(1, 0)[1]
    tile = slab(1.11, unit - 0.14, x, y, BLUE, 0.12, 0.16 if ghost else 0.98)
    if ghost:
        return tile
    kind = RATINGS[i][1]
    icon = room_icon(kind, COVER).scale(0.64, scale_stroke=True).move_to(tile).set_z_index(1)
    return VGroup(tile, icon)


def tally_heading(text):
    return heading(text, y=2.77, size=37)


def tally_margin():
    return made_up(-2.35, 2.03), average_badge(3.45, 1.86, 30)


def folded_room(kind, x, y, large=False):
    w, h = (2.72, 1.74) if large else (1.83, 1.28)
    card = slab(w, h, x, y, COVER, 0.13)
    art = room_icon(kind, TEXT).scale(1.32 if large else 1, scale_stroke=True).move_to(card)
    return VGroup(card, art)


def situation_strip():
    track = slab(9.87, 0.29, 0, -0.52, INK, 0.14)
    rooms = VGroup(folded_room("math", -4.04, -0.52), folded_room("lunch", 4.04, -0.52))
    labels = VGroup(heading("Strong situation", -4.04, -1.61, 32),
                    heading("Weak situation", 4.04, -1.61, 32))
    schematic = scope_tag("schematic", size=28, color=TEXT).move_to(point(4.95, -2.8))
    return VGroup(track, rooms, labels, schematic)


def situation_label(text, x):
    tab = slab(5.48, 0.60, x, -2.67, LIGHT, 0.14)
    label = heading(text, x, -2.67, 33, COVER)
    return VGroup(tab, label).set_z_index(3)


def robotics_door(opened=False):
    jamb = slab(3.11, 3.97, 2.86, -0.59, INK, 0.18)
    threshold = slab(2.72, 3.60, 2.86, -0.68, COVER, 0.06)
    door = slab(2.59 if not opened else 0.74, 3.47, 2.86 if not opened else 1.93, -0.68,
                FURNITURE, 0.07)
    glass = slab(1.12 if not opened else 0.32, 1.00, door.get_x(), 0.12, COVER, 0.06)
    knob = Dot(point(3.86 if not opened else 2.17, -0.97), radius=0.075, color=TEXT)
    return VGroup(jamb, threshold, door, glass, knob)


def sorting_station():
    table = VGroup(
        stroke(((-4.75, -1.23), (-4.96, -2.56)), INK, 9),
        stroke(((-1.19, -1.23), (-0.97, -2.56)), INK, 9),
        slab(4.05, 0.25, -2.97, -1.17, FURNITURE),
    )
    bins = VGroup(*(slab(0.58, 0.27, x, -0.95, INK, 0.06) for x in (-3.88, -2.98, -2.08)))
    parts = VGroup(
        slab(0.25, 0.19, -3.18, -0.67, LIGHT, 0.045),
        slab(0.23, 0.18, -2.88, -0.65, TEXT, 0.045),
        slab(0.24, 0.21, -2.59, -0.68, NEUTRAL, 0.045),
    )
    return VGroup(table, bins), parts


def walking_legs(x, y, stride):
    return VGroup(
        stroke(((x - 0.17, y), (x - 0.20 + stride * 0.49, y - 0.53),
                (x - 0.14 + stride * 0.61, y - 0.91)), NEUTRAL, 14),
        stroke(((x + 0.15, y), (x + 0.20 - stride * 0.48, y - 0.56),
                (x + 0.17 - stride * 0.69, y - 0.91)), LIGHT, 14),
    )


def workbench(a_pose="wave", b_pose="wave", b_face=-1):
    top = slab(7.75, 0.35, 0, -1.15, FURNITURE)
    left = stroke(((-3.46, -1.22), (-3.70, -2.64)), INK, 10)
    right = stroke(((3.46, -1.22), (3.70, -2.64)), INK, 10)
    materials = VGroup(*(slab(0.58, 0.32, x, -0.87, INK, 0.06) for x in (-0.83, 0, 0.83)))
    frame = VGroup(top, left, right, materials)
    a = person_at(-1.88, -0.86, 1.65, pose=a_pose)
    b = person_at(1.84, -0.86, 1.65, TEAL, b_pose, b_face)
    return frame, a, b


def phone():
    case = slab(5.10, 4.54, 0, -0.13, COVER, 0.28)
    screen = slab(4.73, 4.05, 0, -0.12, FACING, 0.20)
    speaker = slab(0.83, 0.09, 0, 2.01, LIGHT, 0.04)
    return VGroup(case, screen, speaker)


def prompt_fields(action=None, setting=None):
    questions = VGroup(heading("What are you doing?", y=1.15, size=34),
                       heading("Where are you?", y=-0.39, size=34))
    fields = VGroup(*(slab(4.16, 0.61, 0, y, RATING_INK, 0.11) for y in (0.50, -1.04)))
    answers = VGroup()
    if action is not None:
        answers.add(heading(action, y=0.50, size=29, color=BLUE), heading(setting, y=-1.04, size=29, color=BLUE))
    return VGroup(fields, questions, answers)


CHECK_INS = (
    ("robotics", "Waving", "Robotics"),
    ("math", "Taking notes", "Math class"),
    ("lunch", "Telling a story", "Lunch"),
)


def check_in(i):
    kind, action, setting = CHECK_INS[i]
    x = 3.68 * (i - 1)
    card = slab(3.25, 2.48, x, -1.06, RATING_INK, 0.18)
    art = room_icon(kind, BLUE).move_to(point(x, -0.52))
    room = heading(setting, x, -1.43, 34)
    act = heading(action, x, -1.94, 28, BLUE)
    return VGroup(card, art, room, act)


def check_in_heading():
    return heading("Experience sampling", y=3.47, size=39)


class S00Hook(SpokenScene):
    def construct(self):
        book, left, right, writer, storyteller, friend, math, lunch = room_spread()
        self.add(book, left, right, writer, storyteller, friend)
        self.at("quiet in math")
        self.play(Transform(writer, person_at(-ROOM_X - 0.31, -0.66, 1.54, pose="write_more").set_z_index(2)),
                  book[1][2].animate.set_fill(FOCUS_PAPER), FadeIn(math), run_time=0.80)
        self.at("loud at lunch")
        self.play(Transform(storyteller, person_at(ROOM_X - 1.23, -0.75, 1.35, pose="tell_wide").set_z_index(2)),
                  book[1][2].animate.set_fill(PAPER), book[1][3].animate.set_fill(FOCUS_PAPER),
                  FadeIn(lunch), run_time=0.90)
        self.at("the same student")
        self.play(Indicate(writer[-1], color=BLUE, scale_factor=1.06),
                  Indicate(storyteller[-1], color=BLUE, scale_factor=1.06),
                  book[1][3].animate.set_fill(FACING), run_time=0.55)
        self.at("take notes")
        self.play(Transform(writer, person_at(-ROOM_X - 0.31, -0.66, 1.54, pose="write").set_z_index(2)),
                  Transform(left[1], math_desk(-ROOM_X, -0.89, 1.53, 2)),
                  book[1][2].animate.set_fill(FOCUS_PAPER), run_time=1.10)
        self.at("tell stories")
        self.play(Transform(storyteller, person_at(ROOM_X - 1.23, -0.75, 1.35, pose="tell").set_z_index(2)),
                  Transform(friend, person_at(ROOM_X + 1.20, -0.75, 1.30, TEAL, "laugh", -1).set_z_index(2)),
                  book[1][2].animate.set_fill(PAPER), book[1][3].animate.set_fill(FOCUS_PAPER),
                  run_time=1.35)
        self.at("a behavioral state")
        ribbon = slab(5.68, 0.62, ROOM_X, -2.70, COVER).set_z_index(3)
        state = heading("Behavioral state", ROOM_X, -2.70, 36).set_z_index(4)
        self.play(book[1][3].animate.set_fill(FACING), FadeIn(ribbon), run_time=0.20)
        self.play(FadeIn(state), run_time=0.35)
        self.at("acts feels or thinks")
        definition = heading("How you act, feel, or think", ROOM_X, -2.70, 32).set_z_index(4)
        self.play(swap(state, definition, run_time=0.85))
        self.at("in a moment")
        self.play(FadeOut(definition), run_time=0.26)
        self.play(FadeOut(ribbon), run_time=0.24)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Traits, Situations and Behavior Consistency"
    TITLE = "Why Talkativeness Changes Across Rooms"

    def construct(self):
        book, left, right, writer, teller, friend, _, _ = room_spread(friend_pose="laugh", marks=2)
        title = T(self.TITLE, 43, font=TITLE_FONT).move_to(point(0, 2.69))
        lesson = T(self.LESSON, 28, color=TEXT).move_to(point(0, 2.12))
        lettering = VGroup(title, lesson).set_z_index(4)
        plate = BackgroundRectangle(lettering, color=BG, fill_opacity=1, buff=0.14).set_z_index(3)
        art = VGroup(left, right, writer, teller, friend)
        self.add(book, art)
        self.play(art.animate.shift(DOWN * 0.37), FadeIn(plate), run_time=0.20)
        self.play(FadeIn(lettering), run_time=0.30)
        self.play(Transform(writer[-1], person_at(-ROOM_X - 0.31, -1.03, 1.54, pose="write_more")[-1]),
                  run_time=0.76)
        self.play(FadeOut(lettering), run_time=0.23)
        self.play(FadeOut(plate), art.animate.shift(UP * 0.37), run_time=0.37)
        self.wait(max(0.08, self.narration_s - self.elapsed()))


class S02Ratings(SpokenScene):
    def construct(self):
        book, left, right, writer, teller, friend, _, _ = room_spread(math_pose="write_more", friend_pose="laugh", marks=2)
        page = continuous_pages()[1]
        pictures = VGroup(left, right, writer, teller, friend)
        self.add(book, pictures)
        row = rating_row()
        self.at("track how talkative")
        self.play(FadeOut(pictures, scale=0.75), FadeIn(page), FadeOut(book[2]), run_time=0.68)
        self.play(FadeIn(VGroup(*row[1][:3]), shift=DOWN * 0.12),
                  FadeIn(VGroup(*row[3][:3]), shift=DOWN * 0.12), run_time=0.82)
        self.at("five school settings")
        self.play(LaggedStart(*(FadeIn(row[i][:3], shift=DOWN * 0.11) for i in (0, 2, 4)), lag_ratio=0.40),
                  run_time=1.82)
        self.at("ratings are made up")
        label = made_up(0)
        self.play(FadeIn(label), run_time=0.54)
        self.at("they go from")
        scale = talk_scale()
        self.play(Create(scale[0]), FadeIn(scale[1]), run_time=0.49)
        quiet, loud = endpoint_labels()
        self.at("for very quiet")
        self.play(FadeIn(quiet), run_time=0.50)
        self.at("seven for very")
        mark = Dot(point(-4.73, 1.34), radius=0.13, color=BLUE)
        self.play(FadeIn(loud), GrowFromCenter(mark), run_time=0.34)
        self.play(mark.animate.move_to(point(4.73, 1.34)), run_time=1.02)
        self.at("each notebook mark")
        self.play(mark.animate.move_to(row[0][3]), FadeOut(scale), FadeOut(quiet), FadeOut(loud),
                  label.animate.move_to(made_up()), run_time=0.70)
        self.remove(mark)
        self.play(LaggedStart(*(FadeIn(card[3], shift=UP * 0.13) for card in row), lag_ratio=0.64),
                  run_time=2.66)
        self.finish()


class S03Average(SpokenScene):
    def construct(self):
        book = continuous_pages()
        row = rating_row()
        label = made_up()
        formula, quotient, denominator, result = average_equation()
        self.add(book, row, label)
        self.at("add the ratings")
        self.play(FadeIn(formula, shift=UP * 0.12), run_time=0.76)
        self.at("how many you have")
        self.play(LaggedStart(*(Indicate(card[1], color=BLUE, scale_factor=1.13) for card in row), lag_ratio=0.25),
                  run_time=0.94)
        self.play(FadeOut(VGroup(*(item for card in row for item in card[1:3]))), run_time=0.48)
        terms = VGroup(*(M(str(v), 42, BLUE).move_to(point(-4.46 + 1.69 * i, 0.33)) for i, v in enumerate(VALUES)))
        pluses = VGroup(*(M("+", 34).move_to(point(-3.615 + 1.69 * i, 0.33)) for i in range(4)))

        def lift_rating(i, seconds):
            card = row[i]
            counted = slab(1.62, 0.54, card.get_x(), -2.18, "#326078", 0.12)
            operators = [FadeIn(pluses[i - 1])] if i else []
            self.play(ReplacementTransform(card[3], terms[i]), Transform(card[0], counted), *operators,
                      run_time=seconds)

        self.at("2 plus 2")
        lift_rating(0, 0.33)
        self.at("2 plus 4")
        lift_rating(1, 0.39)
        self.at("4 plus 6")
        lift_rating(2, 0.41)
        self.at("6 plus 5")
        lift_rating(3, 0.38)
        self.at("5 makes 19")
        lift_rating(4, 0.37)
        self.at("makes 19")
        total = M(f"= {TOTAL}", 42).move_to(point(4.60, 0.33))
        self.play(FadeIn(total), run_time=0.50)
        self.at("divide 19 by 5")
        self.play(FadeOut(terms), FadeOut(pluses), FadeOut(total), run_time=0.30)
        self.play(FadeIn(quotient), run_time=0.30)
        self.at("by 5")
        self.play(FadeOut(VGroup(*(card[0] for card in row)), scale=0.21, target_position=point(-0.59, -0.79)),
                  run_time=0.48)
        self.play(FadeIn(denominator), run_time=0.28)
        self.at("get 3 .8")
        self.play(FadeIn(result), run_time=0.61)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        book = continuous_pages()
        label = made_up()
        formula, quotient, denominator, result = average_equation()
        quotient = VGroup(quotient, denominator)
        self.add(book, label, formula, quotient, result)
        self.at("one number for")
        cover, average, card = prediction_frame()
        self.play(FadeOut(label), FadeOut(formula), FadeOut(quotient), run_time=0.60)
        self.play(ReplacementTransform(result, average), run_time=0.78)
        self.at("the notebook closes")
        self.play(FadeOut(book[1]), run_time=0.49)
        self.play(FadeOut(book[0], scale=0.70), FadeIn(cover, scale=1.18), run_time=1.56)
        self.at("on the cover")
        self.play(Indicate(average[0], color=GOLD, scale_factor=1.04), run_time=0.75)
        self.at("can you tell")
        backing, question = card
        self.play(FadeIn(question, shift=UP * 0.12), run_time=0.72)
        self.at("most often", lead=-0.76)
        self.play(FadeIn(backing, shift=UP * 0.16), rate_func=linear, run_time=0.84)
        self.finish()


class S05PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*prediction_frame())
        self.wait(float(os.environ["KX_DURATION"]))


class S06Distribution(SpokenScene):
    def construct(self):
        cover, badge, question = prediction_frame()
        self.add(cover, badge, question)
        self.at("you need")
        self.play(FadeOut(question, shift=UP * 0.18), run_time=0.42)
        self.at("open the notebook", lead=0.48)
        book = continuous_pages()
        row = rating_row()
        label, margin_badge = tally_margin()
        self.play(FadeOut(cover, scale=1.20), FadeOut(badge, shift=UP * 0.28), FadeIn(book, scale=0.74), run_time=0.79)
        self.play(FadeIn(row), FadeIn(label), run_time=0.57)
        self.at("stack the matching")
        axes = tally_axes()
        self.play(FadeOut(row[0][2:]), FadeOut(row[1][2:]),
                  *(FadeOut(card[2:]) for card in row[2:]), run_time=0.54)
        self.play(*(card[:2].animate.scale(0.50).shift(UP * 1.70) for card in row), run_time=0.73)
        self.play(FadeIn(axes), run_time=0.54)
        tiles = [tally_tile(axes, i) for i in range(len(RATINGS))]
        self.at("two shows up", lead=0.48)
        self.play(ReplacementTransform(row[0][:2], tiles[0]), run_time=0.53)
        self.play(ReplacementTransform(row[1][:2], tiles[1]), run_time=0.52)
        self.at("each other recorded rating")
        for i in range(2, len(RATINGS)):
            self.play(ReplacementTransform(row[i][:2], tiles[i]), run_time=0.65)
        self.play(FadeIn(margin_badge), run_time=0.66)
        self.at("a density distribution")
        title = tally_heading("How often each level occurs")
        self.play(FadeIn(title), run_time=0.64)
        self.at("describes how often")
        self.play(*(tile[0].animate.set_fill("#49677E") for tile in tiles), run_time=0.88)
        self.at("shows each level")
        self.play(*(tile[0].animate.set_fill(BLUE) for tile in tiles[:2]), run_time=0.74)
        self.at("over time")
        self.play(LaggedStart(*(tiles[i][0].animate.set_fill(BLUE) for i in (2, 4, 3)), lag_ratio=0.48),
                  run_time=1.12)
        self.finish()


class S07GuidingIdea(SpokenScene):
    def construct(self):
        book = continuous_pages()
        axes = tally_axes()
        label, badge = tally_margin()
        tiles = [tally_tile(axes, i) for i in range(len(RATINGS))]
        old_heading = tally_heading("How often each level occurs")
        tendency = tally_heading("Usual tendency")
        theory = tally_heading("Whole Trait Theory")
        fills = [tile[0] for tile in tiles]
        highlight = "#B7EAF2"
        self.add(book, axes, label, badge, *tiles, old_heading)
        self.at("a trait is")
        self.play(swap(old_heading, tendency, run_time=0.33))
        self.at("usual tendency")
        self.play(*(fill.animate.set_fill(highlight) for fill in fills), run_time=0.76)
        self.at("whole trait theory")
        self.play(swap(tendency, theory, run_time=0.30),
                  *(fill.animate.set_fill(BLUE) for fill in fills))
        self.at("through the full distribution")
        self.play(*(fill.animate.set_fill(highlight) for fill in fills), run_time=0.60)
        self.play(*(fill.animate.set_fill(BLUE) for fill in fills), run_time=0.60)

        # Lift out a copy of each observation so its original place stays visible.
        moment_panel, math_icon = folded_room("math", 0.60, 0.50, large=True)
        lunch_icon = folded_room("lunch", 0.60, 0.50, large=True)[1]
        math_icon.shift(DOWN * 0.24).set_z_index(2)
        lunch_icon.shift(DOWN * 0.24).set_z_index(2)
        moment = heading("Moment", 0.60, 1.02, 29)
        self.at("traits and situations")
        self.play(FadeIn(moment_panel), TransformFromCopy(tiles[1][1], math_icon),
                  fills[1].animate.set_fill(highlight), run_time=0.80)
        self.play(FadeIn(moment), run_time=0.25)
        self.at("moment by moment", lead=0.05)
        self.play(FadeOut(math_icon), fills[1].animate.set_fill(BLUE), run_time=0.24)
        self.play(TransformFromCopy(tiles[3][1], lunch_icon), fills[3].animate.set_fill(highlight), run_time=0.74)
        self.at("repeated observations")
        self.play(FadeOut(VGroup(moment_panel, lunch_icon, moment)), run_time=0.36)
        self.play(LaggedStart(*(fill.animate.set_fill(highlight) for fill in fills), lag_ratio=0.23), run_time=1.28)
        self.at("steadier patterns")
        open_book, left, right, writer, teller, friend, math, lunch = room_spread()
        self.play(FadeOut(VGroup(axes, label, badge, theory, tiles[0], tiles[2], tiles[4])),
                  FadeOut(book[1]), run_time=0.44)
        self.play(FadeOut(tiles[1]), FadeOut(tiles[3]), FadeIn(open_book[2]),
                  FadeIn(left, scale=0.55, target_position=tiles[1].get_center()),
                  FadeIn(right, scale=0.55, target_position=tiles[3].get_center()), run_time=0.66)
        self.play(FadeIn(VGroup(writer, teller, friend, math, lunch)), run_time=0.41)
        self.finish()


class S08RoomCues(SpokenScene):
    def construct(self):
        book, left, right, writer, teller, friend, math, lunch = room_spread()
        self.add(book, left, right, writer, teller, friend, math, lunch)
        self.at("speak up at lunch")
        self.play(Transform(teller, person_at(ROOM_X - 1.23, -0.75, 1.35, pose="tell_wide").set_z_index(2)),
                  run_time=1.12)
        self.at("in math class")
        peers = VGroup(person_at(-5.19, -1.49, 0.86, NEUTRAL, "rest"),
                       person_at(-1.46, -1.49, 0.86, NEUTRAL, "rest"))
        desks = VGroup(math_desk(-5.10, -1.63, 0.62, 1), math_desk(-1.37, -1.63, 0.62, 1))
        peers.set_z_index(2)
        self.play(FadeIn(desks), FadeIn(peers), book[1][2].animate.set_fill(FOCUS_PAPER), run_time=0.95)
        self.at("clear expectations narrow")
        self.play(Transform(peers[0], person_at(-5.19, -1.49, 0.86, NEUTRAL, "write").set_z_index(2)),
                  Transform(left[0][0], left[0][0].copy().set_fill(FURNITURE)), run_time=0.80)
        self.play(Transform(peers[1], person_at(-1.46, -1.49, 0.86, NEUTRAL, "write").set_z_index(2)),
                  Transform(writer, person_at(-ROOM_X - 0.31, -0.66, 1.54, pose="write_more").set_z_index(2)),
                  run_time=1.16)
        self.at("a strong situation")
        strong = situation_label("Strong situation", -ROOM_X)
        self.play(FadeIn(strong[0]), run_time=0.30)
        self.play(FadeIn(strong[1]), run_time=0.39)
        self.at("some differences")
        self.play(Transform(peers[1], person_at(-1.46, -1.49, 0.86, NEUTRAL, "listen").set_z_index(2)),
                  Transform(left[1], math_desk(-ROOM_X, -0.89, 1.53, 3)),
                  book[1][2].animate.set_fill("#344459"), run_time=1.24)
        self.at("lunch with friends")
        self.play(Transform(teller, person_at(ROOM_X - 1.23, -0.75, 1.35, pose="tell").set_z_index(2)),
                  book[1][2].animate.set_fill(PAPER), book[1][3].animate.set_fill(FOCUS_PAPER), run_time=0.93)
        self.at("more room for")
        self.play(Transform(friend, person_at(ROOM_X + 1.20, -0.75, 1.30, TEAL, "laugh", -1).set_z_index(2)),
                  run_time=1.02)
        self.play(Transform(right[2], person_at(ROOM_X + 0.07, -0.46, 0.99, NEUTRAL, "rest", -1).set_z_index(2)),
                  run_time=0.78)
        self.at("that's a weak")
        weak = situation_label("Weak situation", ROOM_X)
        self.play(FadeIn(weak[0]), run_time=0.30)
        self.play(FadeIn(weak[1]), run_time=0.34)
        self.at("settings can fall")
        strip, rooms, labels, schematic = situation_strip()
        self.play(FadeOut(VGroup(writer, teller, friend, peers, desks, math, lunch, strong, weak)), run_time=0.37)
        self.play(FadeOut(left, scale=0.55), FadeOut(right, scale=0.55), FadeIn(rooms),
                  book[1][3].animate.set_fill(FACING), FadeIn(strip), run_time=0.72)
        self.play(FadeIn(labels), FadeIn(schematic), run_time=0.44)
        self.finish()


class S09PeopleShapeSettings(SpokenScene):
    def construct(self):
        book = notebook()
        strip = situation_strip()
        self.add(book, strip)
        self.at("shared expectations")
        expectations = heading("Shared expectations", y=3.47, size=38)
        token = folded_room("club", 0, -0.52, large=True)
        token[0].set_fill(LIGHT)
        token[1].set_color(COVER)
        self.play(FadeIn(expectations), run_time=0.40)
        self.play(FadeIn(token, shift=DOWN * 0.15), run_time=0.64)
        self.at("cultural norms")
        self.play(token.animate.shift(LEFT * 1.28), run_time=1.40)
        self.at("more or less strict")
        self.play(token.animate.shift(RIGHT * 2.39), run_time=1.32)
        self.at("people help shape")
        door = robotics_door()
        self.play(FadeOut(strip), FadeOut(expectations), run_time=0.46)
        self.play(ReplacementTransform(token, door), run_time=0.96)
        sign = heading("Robotics", 2.86, 1.96, 36)
        self.play(FadeIn(sign), run_time=0.48)
        self.at("they choose places")
        table, parts = sorting_station()
        a = person_at(-3.17, -0.96, 1.58, pose="rest").set_z_index(2)
        self.play(FadeIn(table), FadeIn(parts), FadeIn(a), run_time=0.79)
        self.at("an organized student")
        self.play(Transform(a, person_at(-3.17, -0.96, 1.58, pose="write").set_z_index(2)),
                  LaggedStart(*(part.animate.move_to(point(x, -0.91)) for part, x in zip(parts, (-3.88, -2.98, -2.08))),
                              lag_ratio=0.24), run_time=1.00)
        self.at("joins robotics")
        steps = walking_legs(-2.63, -1.36, 0.6)
        self.play(FadeIn(steps), Transform(a, person_at(-2.63, -0.96, 1.58, pose="rest").set_z_index(2)),
                  run_time=0.25)
        self.play(Transform(door, robotics_door(opened=True)),
                  a.animate.shift(RIGHT * 2.35), Transform(steps, walking_legs(-0.28, -1.36, -1)), run_time=0.53)
        self.play(a.animate.shift(RIGHT * 1.69), Transform(steps, walking_legs(1.41, -1.36, 1)), run_time=0.43)
        self.play(a.animate.shift(RIGHT * 1.43), Transform(steps, walking_legs(2.84, -1.36, -0.45)), run_time=0.41)
        self.play(FadeOut(VGroup(door, sign, table, parts, steps, a)), run_time=0.24)
        bench, a, b = workbench("rest", "rest", 1)
        self.play(FadeIn(bench), FadeIn(a), FadeIn(b), run_time=0.39)
        self.at("a warm greeting")
        self.play(Transform(a, workbench("wave", "rest", 1)[1]), run_time=0.74)
        self.at("can draw a")
        self.play(Transform(b, workbench("wave", "rest", -1)[2]), run_time=0.53)
        self.at("friendly reply")
        self.play(Transform(b, workbench()[2]), run_time=0.75)
        self.finish()


class S10Sampling(SpokenScene):
    def construct(self):
        book = notebook()
        bench, a, b = workbench()
        self.add(book, bench, a, b)
        self.at("that back and forth")
        interaction = heading("Person-situation interaction", y=3.47, size=39)
        greeting = Arrow(point(-2.25, 2.39), point(2.25, 2.39), buff=0, color=BLUE, stroke_width=14)
        reply = Arrow(point(2.25, 1.59), point(-2.25, 1.59), buff=0, color=TEAL, stroke_width=14)
        self.play(FadeIn(interaction), run_time=0.33)
        self.play(Transform(a, workbench("wave_out", "wave")[1]), GrowArrow(greeting), run_time=0.70)
        self.at("between people and settings")
        self.play(Transform(b, workbench("wave_out", "wave_out")[2]), GrowArrow(reply), run_time=0.73)
        self.at("researchers can record")
        device = phone().shift(LEFT * 2.62)
        self.play(FadeOut(interaction), FadeOut(VGroup(bench, a, b, greeting, reply)), run_time=0.48)
        self.play(FadeIn(device, shift=UP * 0.24, scale=0.79), run_time=0.62)
        self.at("behavior in its setting")
        _, action, setting = CHECK_INS[0]
        fields, questions, answers = prompt_fields(action, setting).shift(LEFT * 2.62)
        self.play(FadeIn(fields), FadeIn(questions[0]), run_time=0.59)
        self.play(FadeIn(questions[1]), run_time=0.47)
        self.play(LaggedStart(*(FadeIn(answer) for answer in answers), lag_ratio=0.40), run_time=0.63)
        self.at("several times a day")
        waiting = [check_in(i).move_to(point(3.20, y)) for i, y in enumerate((1.22, -1.49, 1.05))]
        self.play(FadeOut(answers), FadeIn(waiting[0], shift=RIGHT * 0.40), run_time=0.54)
        # The next prompt opens on the same phone. Only the recorded answers change.
        self.at("they ask people")
        _, action, setting = CHECK_INS[1]
        math_answers = prompt_fields(action, setting)[2].shift(LEFT * 2.62)
        math_room = room_icon("math", TEXT).scale(1.43, scale_stroke=True).move_to(point(3.18, -0.72))
        self.play(FadeIn(math_room), run_time=0.46)
        self.at("how they're acting")
        self.play(FadeIn(math_answers[0]), run_time=0.44)
        self.at("where they are")
        self.play(FadeIn(math_answers[1]), FadeOut(math_room), run_time=0.37)
        self.play(FadeOut(math_answers), FadeIn(waiting[1], shift=RIGHT * 0.40), run_time=0.44)
        self.at("this is called")
        _, action, setting = CHECK_INS[2]
        lunch_answers = prompt_fields(action, setting)[2].shift(LEFT * 2.62)
        title = check_in_heading()
        self.play(FadeIn(title), LaggedStart(*(FadeIn(answer) for answer in lunch_answers), lag_ratio=0.25), run_time=0.55)
        self.play(FadeOut(VGroup(device, fields, questions, lunch_answers)), run_time=0.44)
        # Move the completed cards in reading order so none passes through another card.
        self.play(waiting[0].animate.move_to(check_in(0)), run_time=0.60)
        self.play(waiting[1].animate.move_to(check_in(1)), run_time=0.58)
        self.play(FadeIn(waiting[2], shift=UP * 0.24), run_time=0.46)
        self.at("recording moments right away")
        self.play(waiting[2].animate.move_to(check_in(2)), run_time=1.85)
        self.at("reduces errors from memory")
        self.play(LaggedStart(*(Indicate(card[1], color=BLUE, scale_factor=1.12) for card in waiting),
                              lag_ratio=0.62), run_time=1.32)
        self.finish()


class S11TypicalBehavior(SpokenScene):
    def construct(self):
        book = notebook()
        checkins = VGroup(*(check_in(i) for i in range(len(CHECK_INS))))
        experience = check_in_heading()
        self.add(book, checkins, experience)
        self.at("average the check")
        for ring in book[2][4:7]:
            ring.set_stroke(opacity=0)
        page = continuous_pages()[1]
        self.play(FadeOut(experience), FadeOut(checkins), run_time=0.81)
        self.play(FadeIn(page), FadeOut(book[2]), run_time=0.49)
        axes = tally_axes()
        tiles = [tally_tile(axes, i) for i in range(len(RATINGS))]
        ghosts = [tally_tile(axes, i, ghost=True) for i in range(len(RATINGS))]
        label, _ = tally_margin()
        self.play(FadeIn(axes), FadeIn(label), run_time=0.63)
        self.play(LaggedStart(*(FadeIn(tile, shift=UP * 0.14) for tile in tiles), lag_ratio=0.30),
                  run_time=0.91)
        self.at("called aggregation")
        aggregation = tally_heading("Aggregation")
        self.play(FadeIn(aggregation), run_time=0.70)
        mean_x = axes.pt(AVERAGE, 0)[0]
        mean_y = 0.71
        badge = average_badge(mean_x, mean_y, size=34)
        self.add(*ghosts)
        self.bring_to_front(*tiles)
        self.at("pull behavior up")
        self.play(LaggedStart(*(FadeOut(tiles[i], target_position=point(mean_x, mean_y), scale=0.32)
                               for i in (3, 4, 2)), lag_ratio=0.35), run_time=1.48)
        self.at("pull it down")
        self.play(LaggedStart(*(FadeOut(tiles[i], target_position=point(mean_x, mean_y), scale=0.32)
                               for i in (1, 0)), lag_ratio=0.28), run_time=1.19)
        self.at("a typical level")
        self.play(FadeIn(badge, shift=UP * 0.12), run_time=0.80)
        self.at("into view")
        self.play(Indicate(badge[0], color=GOLD, scale_factor=1.05), run_time=0.75)
        self.at("our classmate")
        self.play(FadeOut(VGroup(aggregation, axes, label, badge, *ghosts)), run_time=0.42)
        open_book, left, right, writer, teller, friend, math, lunch = room_spread()
        self.play(FadeOut(page), FadeIn(open_book[2]), FadeIn(VGroup(left, right, writer, teller, friend)),
                  run_time=0.66)
        self.at("quiet in math")
        self.play(Transform(writer, person_at(-ROOM_X - 0.31, -0.66, 1.54, pose="write_more").set_z_index(2)),
                  book[1][2].animate.set_fill(FOCUS_PAPER), FadeIn(math), run_time=0.84)
        self.at("loud at lunch")
        self.play(Transform(teller, person_at(ROOM_X - 1.23, -0.75, 1.35, pose="tell_wide").set_z_index(2)),
                  book[1][2].animate.set_fill(PAPER), book[1][3].animate.set_fill(FOCUS_PAPER),
                  FadeIn(lunch), run_time=0.86)
        self.at("a recognizable pattern")
        self.play(Transform(left[1], math_desk(-ROOM_X, -0.89, 1.53, 3)),
                  Transform(friend, person_at(ROOM_X + 1.20, -0.75, 1.30, TEAL, "tell", -1).set_z_index(2)),
                  book[1][3].animate.set_fill(FACING), run_time=0.93)
        self.finish()


class S12End(EndCard):
    LINE = "Situations shape each moment, and traits show up across many moments."
