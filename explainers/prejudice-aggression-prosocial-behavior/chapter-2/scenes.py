"""Cooling Conflict and Choosing to Help, in a single field-day setting."""

from bp_parts import *
from bp_style import EndCard

# COLOR MAP
# RED and BLUE: wristbands only. GOLD: field-day point token.
# TEXT (house white): neutral type, paper, chalk and diagrams.
# Neutral slates: sideline, bench, clothes and shadows.
GROUND = "#252E3E"
BENCH_FACE = "#515B70"
BENCH_TOP = "#525E73"
PAPER = "#343E50"
INK = "#151C29"
CHALK = "#B7BDCA"
JACKET = "#515B70"
TROUSERS = "#343D50"
SKIN = "#A1A9B8"
HAIR = "#293244"
QUESTION = "More likely to help?"
TABLE_BOARD = (0.1, -0.13)
FALLEN_BOARD = (1.2, -2.39)
HANDOFF = (0.05, -0.38)
SETUP_SHIFT = np.array([0.7, -0.25, 0])


def p(x, y):
    return np.array([x, y, 0.0])


def slab(points, fill, edge=None, width=2):
    return Polygon(
        *(p(x, y) for x, y in points), fill_color=fill, fill_opacity=1,
        stroke_color=edge or fill, stroke_width=width if edge else 0,
    )


def round_box(w, h, xy, fill, edge=None, corner=0.13):
    return RoundedRectangle(
        width=w, height=h, corner_radius=corner, fill_color=fill, fill_opacity=1,
        stroke_color=edge or fill, stroke_width=2 if edge else 0,
    ).move_to(p(*xy))


def stroke(a, b, color=TEXT, width=3):
    return Line(p(*a), p(*b), color=color, stroke_width=width, buff=0)


def sideline(clipboard_view=False):
    """The chalk edge and the floor, fixed in the diagram's world coordinates."""
    ground = slab(
        [(-6.58, 1.02), (6.58, 0.17), (6.58, -3.58), (-6.58, -3.58)],
        GROUND,
    )
    chalk = (slab([(-1.68, -3.53), (-1.37, -3.53), (-0.55, -2.13), (-0.79, -2.13)], CHALK)
             if clipboard_view else
             slab([(-1.68, -3.53), (-1.37, -3.53), (1.15, 0.74), (1.03, 0.76)], CHALK))
    if clipboard_view:
        bleachers = VGroup(
            round_box(2.28, 0.23, (-5.16, 2.87), TROUSERS, GREY, corner=0.05),
            round_box(2.34, 0.27, (-5.19, 2.38), TROUSERS, GREY, corner=0.05),
            round_box(2.42, 0.29, (-5.22, 1.84), TROUSERS, GREY, corner=0.05),
            stroke((-5.75, 1.70), (-6.15, 1.09), JACKET, 4),
            stroke((-4.51, 1.70), (-4.24, 1.09), JACKET, 4),
        )
    else:
        bleachers = VGroup(
            round_box(4.1, 0.23, (-4.25, 2.87), TROUSERS, GREY, corner=0.05),
            round_box(4.65, 0.27, (-4.03, 2.38), TROUSERS, GREY, corner=0.05),
            round_box(5.03, 0.29, (-3.86, 1.84), TROUSERS, GREY, corner=0.05),
            stroke((-5.75, 1.70), (-6.15, 1.09), JACKET, 4),
            stroke((-2.25, 1.70), (-1.94, 1.09), JACKET, 4),
        )
    return VGroup(ground, chalk, bleachers).set_z_index(-10)


def bench(view="aisle"):
    """Two projections of the same bench, used for the passerby's sight line."""
    if view == "behind":
        deck = [(-3.14, -0.57), (3.03, -0.57), (3.36, -1.13), (-2.80, -1.13)]
        front = [(-2.80, -1.13), (3.36, -1.13), (3.36, -1.60), (-2.80, -1.60)]
        feet = [(-2.52, -2.52), (2.37, -2.22)]
    else:
        deck = [(-3.10, -0.65), (2.28, -0.65), (1.72, -1.10), (-3.65, -1.10)]
        front = [(-3.65, -1.10), (1.72, -1.10), (1.72, -1.47), (-3.65, -1.47)]
        feet = [(-3.20, -2.49), (0.83, -1.99)]
    legs = VGroup(*[
        slab([(x - 0.15, -1.20), (x + 0.21, -1.20),
              (x + 0.14, y), (x - 0.15, y - 0.04)], BENCH_FACE, CHALK)
        for x, y in feet
    ])
    top = slab(deck, BENCH_TOP, CHALK)
    apron = slab(front, BENCH_FACE, CHALK)
    return VGroup(legs, apron, top)


def limb(points, color, width):
    """Solid, rounded segments with an explicit elbow or knee."""
    line = VMobject().set_points_as_corners([p(*xy) for xy in points])
    line.set_stroke(color, width=width)
    line.set_cap_style(CapStyleType.ROUND)
    line.joint_type = LineJointType.ROUND
    return line


def student(x, facing, band=None, pose="stand", adult=False):
    """Reusable articulated silhouettes. Pose coordinates are relative to each student's feet."""
    # hip, shoulder, head, elbow, wrist, rear wrist, two feet, expression, gaze angle
    poses = {
        "stand": ((0, -0.95), (0.02, 0.65), (0.05, 1.63), (0.44, -0.04),
                  (0.68, -0.37), (-0.46, -0.44), (-0.47, -2.76), (0.50, -2.74), "calm", 0),
        "step": ((0.22, -0.85), (0.38, 0.66), (0.52, 1.65), (0.53, -0.26),
                 (0.78, 0.0), (-0.56, -0.25), (-0.87, -2.73), (1.00, -2.74), "calm", 0),
        "bump": ((0.08, -0.91), (0.29, 0.61), (0.37, 1.61), (1.19, 0.13),
                 (0.78, -0.32), (-0.44, -0.50), (-0.62, -2.74), (0.64, -2.73), "startled", 0),
        "recoil": ((-0.05, -0.93), (-0.43, 0.59), (-0.55, 1.56), (0.43, 0.04),
                   (0.20, 0.41), (-0.70, -0.48), (-0.67, -2.75), (0.46, -2.73), "hurt", 0),
        "open": ((0, -0.92), (0.15, 0.63), (0.22, 1.61), (0.57, -0.06),
                 (1.43, 0.45), (-0.44, -0.49), (-0.47, -2.74), (0.47, -2.74), "concern", -0.08),
        "snap": ((0.02, -0.89), (0.32, 0.62), (0.44, 1.61), (0.59, 0.12),
                 (1.38, 0.47), (-0.45, -0.44), (-0.47, -2.73), (0.52, -2.73), "angry", 0),
        "down": ((0.02, -0.93), (0.19, 0.58), (0.34, 1.56), (0.45, -0.06),
                 (0.85, -0.33), (-0.43, -0.48), (-0.47, -2.74), (0.52, -2.74), "concern", -0.26),
        "seated": ((-0.23, -1.28), (-0.18, 0.15), (-0.10, 1.19), (0.35, -0.65),
                   (0.88, -1.04), (-0.36, -0.91), (0.91, -2.73), (1.28, -2.51), "calm", -0.10),
        "crouch": ((-0.24, -1.59), (0.55, -0.13), (1.00, 0.74), (1.16, -0.81),
                   (1.82, -1.25), (-0.39, -1.10), (-0.43, -2.72), (0.89, -2.71), "concern", -0.22),
        "reach": ((-0.19, -1.70), (0.53, -0.44), (1.04, 0.42), (1.22, -1.04),
                  (2.00, -1.80), (-0.43, -1.09), (-0.48, -2.73), (0.97, -2.72), "hurt", -0.30),
        "stretch": ((-0.2, -1.70), (0.64, -0.50), (1.15, 0.38), (1.38, -1.22),
                    (2.45, -2.02), (-0.41, -1.16), (-0.42, -2.73), (1.02, -2.73), "hurt", -0.30),
        "look_under": ((-0.24, -1.60), (0.34, -0.08), (0.77, 0.94), (0.97, -0.79),
                       (1.66, -1.58), (-0.41, -1.11), (-0.42, -2.73), (1.02, -2.73), "concern", -0.31),
        "receive": ((-0.03, -0.99), (0.14, 0.60), (0.28, 1.58), (0.78, -0.17),
                    (1.54, -0.38), (-0.48, -0.43), (-0.49, -2.73), (0.51, -2.73), "calm", -0.12),
        "carry": ((0.07, -0.94), (0.22, 0.57), (0.32, 1.54), (0.59, -0.57),
                  (1.20, -0.76), (-0.41, -0.65), (-0.64, -2.71), (0.73, -2.73), "calm", -0.18),
        "carry_step": ((0.07, -0.94), (0.22, 0.57), (0.32, 1.54), (0.59, -0.57),
                       (1.20, -0.76), (-0.41, -0.65), (0.39, -2.72), (-0.44, -2.69), "calm", -0.18),
        "wary": ((-0.07, -0.91), (-0.17, 0.59), (-0.19, 1.56), (0.38, -0.12),
                 (0.29, 0.25), (-0.51, -0.47), (-0.49, -2.73), (0.51, -2.73), "angry", -0.05),
        "nod": ((0, -0.95), (0.09, 0.58), (0.18, 1.46), (0.44, -0.04),
                (0.74, -0.37), (-0.46, -0.44), (-0.47, -2.76), (0.50, -2.74), "calm", -0.21),
    }
    hip, shoulder, head, elbow, wrist, rear, far_foot, near_foot, mood, gaze = poses[pose]
    def xy(pair):
        return (x + facing * pair[0], pair[1])

    def local(a, dx, dy):
        return (a[0] + dx, a[1] + dy)

    def point(pair):
        return p(*xy(pair))

    def section(path, tone, width):
        return limb([xy(q) for q in path], tone, width)

    knee_y = -1.46 if pose in ("seated", "crouch", "reach", "stretch") else -1.87
    far_knee = (far_foot[0] * 0.80 + (0.29 if pose == "seated" else -0.06), knee_y - 0.05)
    near_knee = (near_foot[0] * 0.83 + (0.35 if pose == "seated" else 0.12), knee_y)
    skin = SKIN if facing == 1 else "#B5BAC5"
    legs = VGroup(
        section([local(hip, -0.28, 0), far_knee, far_foot], TROUSERS, 19),
        section([local(hip, 0.23, 0), near_knee, near_foot], BENCH_FACE, 22),
        section([local(far_foot, -0.14, -0.05), local(far_foot, 0.29, -0.05)], CHALK, 9),
        section([local(near_foot, -0.16, -0.05), local(near_foot, 0.30, -0.05)], skin, 10),
    )
    neck = section([local(shoulder, 0.06, 0.16), local(head, -0.09, -0.49)], skin, 15)
    far_arm = section([local(shoulder, -0.40, -0.15), local(rear, -0.20, 0.52), rear], BENCH_FACE, 16)
    torso = slab([xy(local(shoulder, dx, dy)) for dx, dy in
                   [(-0.51, 0.19), (0.43, 0.22), (0.64, -0.47)]] +
                  [xy(local(hip, 0.56, -0.22)), xy(local(hip, -0.55, -0.22)),
                   xy(local(shoulder, -0.62, -0.51))], JACKET, CHALK)
    arm = section([local(shoulder, 0.15, -0.16), elbow, wrist], skin, 17)
    sleeve_end = tuple(0.53 * a + 0.47 * b for a, b in zip(shoulder, elbow))
    sleeve = section([local(shoulder, 0.15, -0.16), sleeve_end], JACKET, 20)
    direction = normalize(point(wrist) - point(elbow))
    hand = Ellipse(width=0.42, height=0.27, fill_color=skin, fill_opacity=1, stroke_width=0)
    hand.rotate(angle_of_vector(direction)).move_to(point(wrist) + 0.10 * direction)
    cuff_center = point(wrist) - 0.29 * direction
    strap = round_box(0.22, 0.33, (0, 0), band or CHALK, corner=0.035)
    seam = stroke((0, -0.13), (0, 0.13), INK, 1.7)
    clasp = round_box(0.09, 0.064, (0, 0.095), INK, corner=0.02)
    cuff = VGroup(strap, seam, clasp).rotate(angle_of_vector(direction)).move_to(cuff_center)
    tail = Line(cuff.get_center(), cuff.get_center() + 0.26 * rotate_vector(direction, -facing * 1.18),
                color=band or CHALK, stroke_width=6)
    tail.set_stroke(opacity=1 if band else 0)

    face = Ellipse(width=1.14, height=1.39, fill_color=skin, fill_opacity=1,
                   stroke_color=TEXT, stroke_width=2).move_to(point(head))
    hair_outline = [(-0.53, 0.01), (-0.56, 0.36), (-0.34, 0.63), (0.01, 0.70),
                    (0.38, 0.62), (0.54, 0.36), (0.16, 0.37), (-0.21, 0.17), (-0.29, -0.12)]
    if adult:
        hair_outline[-1] = (-0.31, 0.16)
    hair = slab([xy(local(head, dx, dy)) for dx, dy in hair_outline],
                HAIR)
    eye_x = 0.26
    eye = Dot(point(local(head, eye_x, 0.07)), radius=0.052, color=INK)
    brow_slope = {"calm": 0.01, "startled": 0.02, "hurt": 0.09, "angry": -0.10, "concern": 0.04}[mood]
    brow = section([local(head, 0.12, 0.22), local(head, 0.35, 0.22 + brow_slope)], INK, 3.2)
    nose = section([local(head, 0.48, 0.02), local(head, 0.59, -0.13),
                    local(head, 0.46, -0.17)], skin, 7)
    mouth_center = -0.22 if mood == "hurt" else -0.33
    mouth = section([local(head, 0.22, -0.29), local(head, 0.33, mouth_center),
                     local(head, 0.43, -0.29)], INK, 3.6)
    features = VGroup(face, hair, eye, brow, nose, mouth)
    features.rotate(gaze * facing, about_point=point(head))
    body = VGroup(legs, neck, far_arm, torso, arm, sleeve, hand, cuff, tail, features)
    body.hand, body.cuff, body.tail, body.face = hand, cuff, tail, features
    return body


def clipboard(xy=TABLE_BOARD, w=1.83, h=1.38, point_token=False):
    x, y = xy
    case = round_box(w, h, xy, BENCH_TOP, TEXT)
    inner = round_box(w - 0.23, h - 0.20, (x, y - 0.02), PAPER, GREY, corner=0.08)
    clip = round_box(min(w * 0.35, 1.22), 0.15, (x, y + h / 2 - 0.11),
                     GREY, corner=0.065)
    group = VGroup(case, inner, clip)
    if point_token:
        token = Dot(p(x + w * 0.39, y + h * 0.37), radius=0.16, color=GOLD)
        ring = Circle(radius=0.095, stroke_width=1.6, color=INK).move_to(token)
        group.add(VGroup(token, ring))
    return group


def prize(xy=TABLE_BOARD, scale=1):
    """The point token enlarged as the object of the student's attention."""
    x, y = xy
    center = p(x, y - 0.06)
    token = Circle(radius=0.31 * scale, color=GOLD, fill_color=GOLD,
                   fill_opacity=0.82, stroke_width=3).move_to(center)
    rim = Circle(radius=0.22 * scale, color=INK, stroke_width=2).move_to(center)
    return VGroup(token, rim)


def jagged(xy, w=2.5, h=1.25, tail=1):
    """A blank outburst. A small copy serves as the remembered critique."""
    x, y = xy
    shape = [(-0.49, 0.02), (-0.35, 0.19), (-0.46, 0.37), (-0.20, 0.32),
             (-0.12, 0.52), (0.04, 0.37), (0.30, 0.49), (0.30, 0.29),
             (0.49, 0.30), (0.39, 0.09), (0.58, -0.29), (0.30, -0.17),
             (0.24, -0.41), (0.03, -0.31), (-0.14, -0.49), (-0.23, -0.27),
             (-0.43, -0.31), (-0.37, -0.12)]
    return slab([(x + tail * w * a, y + h * b) for a, b in shape], PAPER, TEXT, 3)


def thought(xy, w=3.2, h=1.70):
    x, y = xy
    return VGroup(
        Ellipse(width=w, height=h, fill_color=PAPER, fill_opacity=1, color=TEXT,
                stroke_width=3).move_to(p(x, y)),
        Dot(p(x + 0.32 * w, y - h * 0.53), radius=0.11, color=TEXT),
        Dot(p(x + 0.38 * w, y - h * 0.69), radius=0.066, color=TEXT),
    )


def speech():
    return jagged((0.42, 1.40), w=2.2, h=1.15, tail=-1)


def heading(text):
    return fit_text(text, max_w=10.3, size=35, min_size=28).move_to(p(0, 3.37))


def conflict_world(red_pose, blue_pose, gap=0, prize_board=False):
    red = student(-3.19 - gap, 1, RED, red_pose)
    blue = student(3.33 + gap, -1, BLUE, blue_pose)
    board = clipboard(point_token=not prize_board)
    if prize_board:
        board.add(prize())
    return sideline(), bench(), red, blue, board


def study_board():
    return clipboard((0, 0.46), w=7.72, h=5.05).set_z_index(3)


def essay():
    paper = round_box(5.3, 2.88, (0, 0.58), PAPER, CHALK)
    marks = VGroup(*[
        stroke((-2.16, y), (end, y), CHALK, 3)
        for y, end in [(1.58, 0.08), (1.26, 2.13), (0.94, 2.13), (0.62, 1.55),
                       (0.24, 2.13), (-0.08, 1.75), (-0.40, 0.7)]
    ])
    return VGroup(paper, marks).set_z_index(4)


def assignment():
    sheet = round_box(2.10, 1.27, (0, -0.32), BENCH_FACE, TEXT, corner=0.1)
    seam = stroke((-0.85, -0.13), (0.85, -0.13), CHALK, 2)
    return VGroup(sheet, seam).set_z_index(6)


def speaker(xy, size=1):
    x, y = xy
    cone = slab([(x + size * a, y + size * b) for a, b in
                 [(-0.55, -0.23), (-0.24, -0.23), (0.16, -0.49), (0.16, 0.49),
                  (-0.24, 0.23), (-0.55, 0.23)]], CHALK)
    waves = VGroup(*[
        Arc(radius=r * size, angle=PI * 0.65, start_angle=-PI * 0.325,
            arc_center=p(x + 0.02 * size, y), color=TEXT, stroke_width=3)
        for r in (0.45, 0.72)
    ])
    return VGroup(cone, waves)


def measurement_cards():
    """Covered result cards. The noise control surfaces are icons without values."""
    anger = boxed_label("Anger rating", size=32, min_size=28, box=(3.02, 0.73), fill_opacity=0.04)
    noise = boxed_label("Noise choices", size=32, min_size=28, box=(3.25, 0.73), fill_opacity=0.04)
    label_y = -0.04
    cover_y = -0.89
    anger.move_to(p(-1.83, label_y))
    noise.move_to(p(1.75, label_y))
    covers = [
        round_box(2.52, 0.62, (-1.83, cover_y), BENCH_FACE, CHALK),
        round_box(2.75, 0.62, (1.75, cover_y), BENCH_FACE, CHALK),
    ]
    left = VGroup(anger, covers[0]).set_z_index(5)
    right = VGroup(noise, covers[1]).set_z_index(5)
    return left, right


def photo(x, hills):
    y = 0.96
    border = round_box(2.20, 1.48, (x, y), PAPER, TEXT, corner=0.07)
    if hills:
        picture = slab([(x - 0.93, y - 0.49), (x - 0.40, y + 0.26), (x + 0.04, y - 0.30),
                        (x + 0.43, y + 0.34), (x + 0.93, y - 0.43), (x + 0.93, y - 0.56),
                        (x - 0.93, y - 0.56)], BENCH_TOP)
    else:
        picture = VGroup(
            Dot(p(x, y + 0.25), radius=0.23, color=CHALK),
            Ellipse(width=1.18, height=0.53, fill_color=BENCH_TOP, fill_opacity=1,
                    stroke_width=0).move_to(p(x, y - 0.30)),
        )
    return VGroup(border, picture).scale(0.60).set_z_index(6)


def aisle_world(red_pose="stretch", include_board=True):
    red = student(-1.97, 1, RED, red_pose).set_z_index(2)
    bench_view = bench().set_z_index(1)
    board = clipboard(FALLEN_BOARD, w=1.5, h=0.78).rotate(-0.14).set_z_index(1)
    world = VGroup(sideline(), board, red, bench_view) if include_board else VGroup(sideline(), red, bench_view)
    world.red, world.board, world.bench = red, board, bench_view
    return world


def predict_question():
    return question_card(QUESTION, color=TEXT, size=36, y=3.31).shift(RIGHT * 0.5)


def carried_handoff():
    """The end of the help scene, rebuilt at the same size for the replay."""
    return (
        sideline(), bench().set_z_index(1),
        student(-1.97, 1, RED, "receive").set_z_index(2),
        student(2.10, -1, BLUE, "open").set_z_index(2),
        clipboard(HANDOFF, w=1.5, h=0.78).set_z_index(3),
    )


class S00Hook(SpokenScene):
    def construct(self):
        field, seat, red, blue, board = conflict_world("down", "down", gap=0.27)
        self.add(field, seat, red, blue, board)
        self.at("group labels")
        self.play(
            Transform(red, student(-3.46, 1, RED, "open")),
            Transform(blue, student(3.60, -1, BLUE, "open")),
            run_time=1.85,
        )
        self.at("what turns a clash")
        self.play(
            Transform(red, student(-3.18, 1, RED, "step")),
            Transform(blue, student(3.30, -1, BLUE, "step")),
            run_time=1.9,
        )
        self.at("crowded field day")
        self.play(
            Transform(red, student(-2.65, 1, RED, "step")),
            Transform(blue, student(2.77, -1, BLUE, "step")),
            run_time=1.85,
        )
        self.at("student bumps into")
        self.play(
            Transform(red, student(-1.33, 1, RED, "bump")),
            Transform(blue, student(1.35, -1, BLUE, "bump")),
            run_time=0.88,
        )
        self.play(
            Transform(red, student(-2.63, 1, RED, "recoil")),
            Transform(blue, student(2.65, -1, BLUE, "stand")),
            Rotate(board, -0.09, about_point=p(*TABLE_BOARD)),
            run_time=1.55,
        )
        self.at("classmate can feel hurt")
        self.play(Transform(red, student(-3.19, 1, RED, "recoil")), run_time=1.30)
        self.at("even when the student")
        self.play(Transform(blue, student(3.33, -1, BLUE, "open")), run_time=1.80)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Cooling Conflict and Choosing to Help"
    LESSON = "Prejudice, Stereotypes, Aggression and Prosocial Behavior"

    def construct(self):
        field, seat, red, blue, board = conflict_world("recoil", "open")
        board.rotate(-0.09, about_point=p(*TABLE_BOARD))
        title = fit_text(self.TITLE, max_w=11.3, size=46, min_size=36,
                         font=TITLE_FONT).move_to(p(0, 3.43))
        lesson = fit_text(self.LESSON, max_w=11.65, size=34, min_size=30,
                          max_lines=1).move_to(p(0, 2.78))
        ground, chalk, _ = field
        self.add(ground, chalk, seat, red, blue, board)
        self.play(FadeIn(title), FadeIn(lesson), run_time=0.52)
        self.play(Rotate(board, 0.09, about_point=p(*TABLE_BOARD)),
                  Rotate(red.tail, 0.24, about_point=red.tail.get_start()),
                  Rotate(blue.tail, -0.24, about_point=blue.tail.get_start()), run_time=0.48)
        self.wait(1.0)


class S02Intent(SpokenScene):
    def construct(self):
        field, seat, red, blue, board = conflict_world("recoil", "open")
        self.add(field, seat, red, blue, board)
        self.at("aggression is behavior")
        intent = heading("Aggression involves intent to harm")
        self.play(FadeIn(intent), run_time=1.08)
        self.at("meant to harm someone")
        self.play(Transform(blue, student(3.33, -1, BLUE, "down")), run_time=1.04)
        self.at("that bump was not")
        self.play(FadeOut(intent), Transform(red, student(-3.19, 1, RED, "stand")),
                  run_time=1.17)
        self.at("an insult can count")
        burst = speech()
        self.play(
            Transform(blue, student(3.33, -1, BLUE, "snap")),
            GrowFromPoint(burst, p(2.48, 1.40)),
            run_time=1.27,
        )
        self.at("because words can hurt")
        self.play(Transform(red, student(-3.19, 1, RED, "recoil")), run_time=1.50)
        self.at("lashes out in anger")
        self.play(Transform(burst, speech().scale(1.15).shift(LEFT * 0.29)), run_time=1.30)
        self.at("reactive aggression")
        reactive = heading("Reactive aggression")
        self.play(FadeIn(reactive), run_time=0.78)
        self.at("planned harm aimed")
        self.play(
            FadeOut(reactive), FadeOut(burst),
            Transform(red, student(-3.19, 1, RED, "stand")),
            Transform(blue, student(3.33, -1, BLUE, "down")),
            run_time=0.75,
        )
        target_board = clipboard().scale(1.42, about_point=p(0.1, -0.82))
        target_board.add(prize((0.10, 0.18), scale=1.15))
        self.play(ReplacementTransform(board, target_board), run_time=1.0)
        self.at("is called goal")
        burst = speech()
        self.play(
            GrowFromPoint(burst, p(2.45, 1.48)),
            Transform(blue, student(3.33, -1, BLUE, "snap")),
            run_time=0.72,
        )
        self.at("directed aggression")
        self.play(FadeIn(heading("Goal-directed aggression")),
                  Transform(red, student(-3.19, 1, RED, "recoil")), run_time=0.60)
        self.finish()


class S03Replay(SpokenScene):
    def construct(self):
        field, seat, red, blue, _ = conflict_world("recoil", "snap")
        board = clipboard().scale(1.42, about_point=p(0.1, -0.82))
        board.add(prize((0.10, 0.18), scale=1.15))
        burst = speech()
        self.add(field, seat, red, blue, board, burst)
        self.at("when anger fuels harm")
        bubble = thought((0.05, 1.74), w=3.80, h=2.22)
        memory = jagged((1.12, 1.74), w=1.22, h=0.85)
        memory.set_fill(CHALK, opacity=1)
        self.play(
            ReplacementTransform(burst, bubble), FadeIn(memory),
            Transform(blue, student(3.33, -1, BLUE, "down")),
            run_time=2.18,
        )
        self.at("replaying and upsetting thought")
        orbit = Ellipse(width=2.14, height=1.12).move_to(p(0.05, 1.74))
        self.play(MoveAlongPath(memory, orbit), run_time=2.68, rate_func=linear)
        self.at("called rumination")
        rumination = heading("Rumination")
        self.play(FadeIn(rumination), run_time=0.88)
        self.at("to test whether")
        page = essay()
        large = study_board()
        self.play(
            FadeOut(rumination), FadeOut(bubble), FadeOut(memory),
            FadeOut(red), FadeOut(blue), ReplacementTransform(board, large),
            Transform(field, sideline(clipboard_view=True)),
            run_time=1.35,
        )
        self.play(FadeIn(page, shift=UP * 0.4), run_time=1.14)
        self.at("researchers gave college")
        mark = jagged((0.17, 0.94), w=2.56, h=1.53).set_z_index(5)
        mark.set_fill(CHALK, opacity=1).set_stroke(INK, width=4)
        critique = heading("Fake critique").move_to(p(0, 3.42)).set_z_index(6)
        self.play(FadeIn(mark, shift=DOWN * 0.50, scale=1.2), run_time=1.0)
        self.play(FadeIn(critique), run_time=0.60)
        self.at("assigned the students")
        slip = assignment()
        self.play(
            FadeOut(critique), FadeOut(mark), FadeOut(page),
            FadeIn(slip, shift=LEFT * 0.76),
            run_time=1.30,
        )
        self.at("by chance")
        self.play(slip.animate.rotate(0.20).shift(UP * 0.53), run_time=0.88)
        self.finish()


class S04Measure(SpokenScene):
    def construct(self):
        field, seat = sideline(), bench()
        self.add(field, seat)
        self.at("some sat quietly")
        seated = student(-2.28, 1, pose="seated", adult=True).set_z_index(2)
        self.play(FadeIn(seated), run_time=0.32)
        hanger = stroke((-2.48, 2.72), (-2.48, 1.96), SKIN, 4)
        bag_body = round_box(1.65, 3.04, (-2.48, 0.45), SKIN, TEXT, corner=0.51)
        seam = stroke((-3.10, 1.55), (-1.86, 1.55), BENCH_FACE, 3)
        bag = VGroup(hanger, bag_body, seam).set_z_index(2)
        pivot = p(-2.48, 2.72)
        self.at("a punching bag", lead=0)
        self.remove(seated)
        self.add(bag.rotate(-0.020, about_point=pivot))
        self.play(Rotate(bag, angle=0.020, about_point=pivot), run_time=1.04)
        self.at("while thinking about")
        bubble = thought((1.65, 1.08))
        fitness = VGroup(stroke((1.09, 1.08), (2.21, 1.08), TEXT, 5),
                         stroke((1.20, 0.81), (1.20, 1.35), TEXT, 9),
                         stroke((2.10, 0.81), (2.10, 1.35), TEXT, 9))
        self.play(FadeIn(bubble), FadeIn(fitness), run_time=0.42)
        self.at("or their critic", lead=0)
        critique = jagged((1.65, 1.08), w=1.02, h=0.78)
        critique.set_fill(CHALK, opacity=1).set_stroke(INK, width=3)
        self.remove(fitness)
        self.add(critique)
        self.at("students raided their anger")
        board = study_board()
        anger, noise = measurement_cards()
        self.play(
            FadeOut(bag), FadeOut(bubble), FadeOut(critique),
            FadeIn(board), Transform(field, sideline(clipboard_view=True)),
            run_time=1.04,
        )
        self.play(FadeIn(anger, shift=UP * 0.12), run_time=0.97)
        self.at("in a game")
        signal = speaker((1.75, 1.86), 0.85).set_z_index(6)
        self.play(FadeIn(noise, shift=LEFT * 0.39), FadeIn(signal[0]), run_time=1.0)
        self.at("how loud and long")
        self.play(Create(signal[1][0]), run_time=0.98)
        self.at("a noise would be")
        self.play(Create(signal[1][1]), run_time=0.92)
        self.at("they thought their critic")
        critic = student(5.13, -1, pose="down", adult=True).face.move_to(p(5.16, 1.89))
        self.play(FadeIn(critic, shift=LEFT * 0.17), run_time=1.04)
        self.at("would hear it")
        self.play(signal.animate.shift(RIGHT * 0.65), run_time=0.96)
        self.at("that choice measured aggression")
        outline = SurroundingRectangle(noise, buff=0.16, color=TEXT,
                                       stroke_width=3, corner_radius=0.20).set_z_index(6)
        self.play(FadeOut(critic), FadeOut(signal), Create(outline), run_time=1.25)
        self.play(FadeOut(outline), run_time=0.60)
        self.finish()


class S05ReadEvidence(SpokenScene):
    def construct(self):
        board = study_board()
        anger, noise = measurement_cards()
        self.add(sideline(clipboard_view=True), bench(), board, anger, noise)
        self.at("venting means trying")
        claim = boxed_label("Venting drains anger?", size=34, min_size=28, box=(5.69, 0.9))
        claim.move_to(p(0, 2.05)).set_z_index(6)
        self.play(FadeIn(claim, shift=UP * 0.35), run_time=1.6)
        self.at("gave no support")
        rejected = boxed_label("Claim unsupported", size=34, min_size=28, box=(5.69, 0.9))
        rejected.move_to(p(0, 2.05)).set_z_index(6)
        self.play(swap(claim, rejected, 1.0))
        self.at("as a way to cool")
        self.play(rejected.box.animate.set_stroke(TEXT, width=4.5), run_time=1.3)
        self.at("bag groups saw different photos")
        first = photo(-1.47, False)
        second = photo(1.47, True)
        self.play(FadeIn(first, shift=LEFT * 0.18), run_time=0.65)
        self.play(FadeIn(second, shift=RIGHT * 0.18), run_time=0.65)
        self.at("effort when unmeasured")
        effort = boxed_label("Effort", size=32, min_size=28, box=(2.23, 0.68))
        effort.move_to(p(-1.52, 1.18))
        blank = round_box(2.23, 0.31, (-1.52, 0.58), PAPER, CHALK)
        field = VGroup(effort, blank).set_z_index(6)
        self.play(FadeOut(first), FadeOut(second), run_time=0.37)
        self.play(FadeIn(field, shift=UP * 0.19), run_time=0.64)
        self.at("role of angry thoughts")
        bubble = thought((1.40, 1.05), 2.38, 1.05).set_z_index(6)
        jag = jagged((0.98, 1.08), w=0.67, h=0.52).set_z_index(7)
        qmark = T("?", 37, TEXT).move_to(p(1.72, 1.07)).set_z_index(7)
        self.play(FadeIn(bubble), FadeIn(jag), run_time=0.83)
        self.play(FadeIn(qmark), run_time=1.04)
        self.at("the exact comparison")
        self.play(FadeOut(rejected), FadeOut(field), FadeOut(bubble), FadeOut(jag),
                  FadeOut(qmark), run_time=0.60)
        pending = boxed_label("Direct repeat pending", size=34, min_size=28, box=(5.63, 1.10))
        pending.move_to(p(0, 1.38)).set_z_index(6)
        self.play(FadeIn(pending, shift=UP * 0.48), run_time=1.76)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        field, seat, board = sideline(clipboard_view=True), bench(), study_board()
        anger, noise = measurement_cards()
        pending = boxed_label("Direct repeat pending", size=34, min_size=28, box=(5.63, 1.10))
        pending.move_to(p(0, 1.38)).set_z_index(6)
        self.add(field, seat, board, anger, noise, pending)
        self.at("what people focus on")
        small = clipboard().set_z_index(1)
        self.play(FadeOut(anger), FadeOut(noise), FadeOut(pending), run_time=0.5)
        self.play(ReplacementTransform(board, small), Transform(field, sideline()),
                  run_time=1.42)
        self.at("what their surroundings")
        bench_back = bench("behind").set_z_index(3)
        self.play(ReplacementTransform(seat, bench_back), run_time=1.32)
        self.at("shape how they treat")
        red = student(-1.97, 1, RED, "down").set_z_index(2)
        self.play(FadeIn(red, shift=RIGHT * 0.42),
                  small.animate.rotate(-0.25, about_point=p(0.95, -0.54)), run_time=1.57)
        self.at("student trying to retrieve")
        aisle = aisle_world()
        self.play(
            Transform(red, student(-1.97, 1, RED, "crouch").set_z_index(2)),
            ReplacementTransform(small, aisle.board),
            run_time=1.04,
        )
        self.play(
            ReplacementTransform(bench_back, aisle.bench),
            Transform(red, student(-1.97, 1, RED, "look_under").set_z_index(2)),
            run_time=0.62,
        )
        self.at("from one spot")
        self.play(Transform(red, student(-1.97, 1, RED, "reach").set_z_index(2)), run_time=2.31)
        self.at("would a passerby")
        self.play(FadeIn(predict_question()), run_time=0.66)
        self.at("help there")
        self.play(Transform(red, aisle.red), run_time=1.70, rate_func=linear)
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(aisle_world(), predict_question())
        self.wait(4.5)


class S08Helping(SpokenScene):
    def construct(self):
        world = aisle_world()
        red, board = world.red, world.board
        blue = student(5.48, -1, BLUE, "step").set_z_index(2)
        self.add(world, blue)
        self.at("probably")
        self.play(Transform(blue, student(5.16, -1, BLUE, "stand").set_z_index(2)),
                  run_time=1.34)
        self.at("when the need is clear")
        self.play(Transform(blue, student(4.79, -1, BLUE, "down").set_z_index(2)),
                  run_time=1.33)
        self.at("more likely to step")
        self.play(Transform(blue, student(3.72, -1, BLUE, "crouch").set_z_index(2)),
                  run_time=1.72)
        self.at("picking up the clipboard")
        self.play(Transform(blue, student(3.72, -1, BLUE, "reach").set_z_index(2)),
                  run_time=0.76)
        lifted = clipboard((1.11, -1.36), w=1.5, h=0.78).rotate(-0.07).set_z_index(3)
        self.play(Transform(board, lifted),
                  Transform(blue, student(3.21, -1, BLUE, "crouch").set_z_index(2)),
                  run_time=0.93)
        self.at("prosocial behavior")
        label = heading("Prosocial behavior")
        self.play(FadeIn(label), run_time=0.69)
        self.at("a voluntary act")
        self.play(
            Transform(board, clipboard(HANDOFF, w=1.5, h=0.78).set_z_index(3)),
            Transform(red, student(-1.97, 1, RED, "receive").set_z_index(2)),
            Transform(blue, student(2.10, -1, BLUE, "open").set_z_index(2)),
            run_time=2.12,
        )
        self.at("benefit another person")
        self.play(FadeOut(label), run_time=0.89)
        self.at("a group that treats")
        peer = student(5.39, -1, pose="down").scale(0.72).shift(UP * 0.30)
        self.play(FadeIn(peer, shift=LEFT * 0.34), run_time=1.45)
        self.at("as normal")
        nod = student(5.39, -1, pose="nod").scale(0.72).shift(UP * 0.30)
        self.play(Transform(peer, nod), run_time=0.85)
        self.at("encourage it too")
        self.play(Transform(peer, student(5.39, -1).scale(0.72).shift(UP * 0.30)),
                  run_time=0.80)
        self.finish()


class S09Motives(SpokenScene):
    def construct(self):
        field, seat, red, blue, board = carried_handoff()
        peer = student(5.39, -1).scale(0.72).shift(UP * 0.30)
        self.add(field, seat, peer, red, blue, board)
        self.at("someone might help")
        favor = heading("Returning a favor")
        self.play(FadeOut(peer), board.animate.shift(LEFT * 0.39),
                  Transform(red, student(-1.97, 1, RED, "open").set_z_index(2)),
                  Transform(blue, student(2.1, -1, BLUE, "receive").set_z_index(2)),
                  run_time=0.75)
        self.at("return a favor")
        self.play(FadeIn(favor), board.animate.shift(RIGHT * 0.76), run_time=1.24)
        self.at("empathy")
        self.play(
            FadeOut(favor), Transform(board, aisle_world().board.copy().set_z_index(3)),
            Transform(red, aisle_world().red),
            Transform(blue, student(3.32, -1, BLUE, "down").set_z_index(2)),
            run_time=0.94,
        )
        empathy = heading("Empathy")
        self.at("tuning in to")
        self.play(FadeIn(empathy), run_time=0.59)
        self.at("someone else's distress")
        self.play(
            Transform(red, student(-1.97, 1, RED, "reach").set_z_index(2)),
            Transform(blue, student(3.03, -1, BLUE, "down").set_z_index(2)),
            run_time=1.65,
        )
        self.at("different motive")
        self.play(FadeOut(empathy), run_time=0.92)
        self.at("help out of concern")
        self.play(Transform(blue, student(3.71, -1, BLUE, "reach").set_z_index(2)),
                  run_time=1.15)
        self.play(
            Transform(board, clipboard((1.11, -1.36), w=1.5, h=0.78).set_z_index(3)),
            Transform(blue, student(3.21, -1, BLUE, "crouch").set_z_index(2)),
            run_time=1.05,
        )
        self.at("without expecting a reward")
        self.play(
            Transform(board, clipboard(HANDOFF, w=1.5, h=0.78).set_z_index(3)),
            Transform(red, student(-1.97, 1, RED, "receive").set_z_index(2)),
            Transform(blue, student(2.10, -1, BLUE, "open").set_z_index(2)),
            run_time=1.95,
        )
        self.at("call that altruism")
        self.play(FadeIn(heading("Altruism")), run_time=0.83)
        self.finish()


def plan(xy, label=False):
    x, y = xy
    board = clipboard(xy, w=3.92, h=2.73)
    bench_symbol = round_box(2.27, 0.22, (x, y + 0.61), BENCH_TOP, CHALK, corner=0.07)
    leg1 = stroke((x - 0.86, y + 0.48), (x - 0.86, y + 0.22), TEXT, 4)
    leg2 = stroke((x + 0.86, y + 0.48), (x + 0.86, y + 0.22), TEXT, 4)
    mark = DashedLine(p(x - 1.33, y - 0.06), p(x + 1.33, y - 0.06),
                      dash_length=0.18, color=CHALK, stroke_width=3)
    board.add(VGroup(bench_symbol, leg1, leg2, mark))
    if label:
        board.add(T("Shared goal", 32, TEXT).move_to(p(x, y - 0.61)))
    return board.set_z_index(3)


class S10GroupContact(SpokenScene):
    def construct(self):
        field, seat, red, blue, board = carried_handoff()
        self.add(field, seat, red, blue, board)
        self.at("the setup matters")
        setup_plan = plan((0.10, 0.26))
        self.play(
            ReplacementTransform(board, setup_plan),
            Transform(red, student(-4.12, 1, RED, "down").set_z_index(2)),
            Transform(blue, student(3.04, -1, BLUE, "down").set_z_index(2)),
            run_time=2.30,
        )
        self.at("contact between groups")
        self.play(
            Transform(red, student(-4.12, 1, RED, "open").set_z_index(2)),
            Transform(blue, student(3.04, -1, BLUE, "open").set_z_index(2)),
            run_time=1.74,
        )
        self.at("lower prejudice")
        label = heading("Prejudice")
        self.play(FadeIn(label), run_time=0.82)
        self.at("negative feelings based")
        self.play(
            Transform(red, student(-4.14, 1, RED, "wary").set_z_index(2)),
            Transform(blue, student(3.06, -1, BLUE, "down").set_z_index(2)),
            run_time=1.06,
        )
        self.at("group membership")
        self.play(FadeOut(label), run_time=0.86)
        self.at("groups working as equals")
        self.play(
            Transform(red, student(-4.12, 1, RED, "carry").set_z_index(2)),
            Transform(blue, student(3.04, -1, BLUE, "carry").set_z_index(2)),
            run_time=0.53,
        )
        self.play(seat.animate.shift(SETUP_SHIFT),
                  Transform(red, student(-4.12, 1, RED, "carry_step").shift(SETUP_SHIFT).set_z_index(2)),
                  Transform(blue, student(3.04, -1, BLUE, "carry_step").shift(SETUP_SHIFT).set_z_index(2)),
                  run_time=0.89)
        self.at("toward a shared goal")
        goal = T("Shared goal", 32, TEXT).move_to(p(0.10, -0.35)).set_z_index(4)
        self.play(FadeIn(goal), run_time=0.68)
        self.at("with leaders' support")
        staff = student(5.39, -1, pose="open", adult=True).scale(0.76).shift(UP * 0.24)
        self.play(FadeIn(staff, shift=LEFT * 0.29), run_time=1.03)
        self.finish()


def test_sheet():
    board = clipboard((0, 0.35), w=11.68, h=5.65).set_z_index(3)
    pockets = TwoPanel("Shared task", "Separate tasks", colors=(TEXT, TEXT), top=2.58,
                       bottom=-2.05, width=10.67, gap=0.34, size=32).set_z_index(4)
    return board, pockets


def assessment_card(text, x, y):
    return boxed_label(text, size=31, min_size=28, box=(2.92, 0.92),
                       fill_opacity=0.10).move_to(p(x, y)).set_z_index(5)


class S11Return(SpokenScene):
    def construct(self):
        field = sideline()
        seat = bench().shift(SETUP_SHIFT).set_z_index(1)
        red = student(-4.12, 1, RED, "carry_step").shift(SETUP_SHIFT).set_z_index(2)
        blue = student(3.04, -1, BLUE, "carry_step").shift(SETUP_SHIFT).set_z_index(2)
        setup_plan = plan((0.10, 0.26), label=True)
        staff = student(5.39, -1, pose="open", adult=True).scale(0.76).shift(UP * 0.24)
        self.add(field, seat, staff, red, blue, setup_plan)
        self.at("to test whether teamwork")
        board, pockets = test_sheet()
        self.play(FadeOut(staff), FadeOut(red), FadeOut(blue), FadeOut(setup_plan),
                  run_time=0.64)
        self.play(FadeIn(board, shift=UP * 0.60), run_time=1.56)
        self.at("compare how attitudes shift")
        self.play(Create(pockets.left_frame), Create(pockets.right_frame), run_time=1.36)
        self.at("with and without teamwork")
        self.play(FadeIn(pockets.left_head), FadeIn(pockets.right_head), run_time=1.06)
        self.at("measure before and after")
        left = pockets.area("left")[0][0]
        right = pockets.area("right")[0][0]
        before = VGroup(assessment_card("Before", left, 0.65), assessment_card("Before", right, 0.65))
        after = VGroup(assessment_card("After", left, -0.99), assessment_card("After", right, -0.99))
        self.play(FadeIn(before, shift=DOWN * 0.34), run_time=0.61)
        self.play(FadeIn(after, shift=DOWN * 0.34), run_time=0.65)
        self.at("in both cases")
        self.wait(0.74)
        self.at("a clear need")
        aisle = aisle_world("stretch", include_board=False)
        blue = student(3.72, -1, BLUE, "reach").set_z_index(2)
        self.play(FadeOut(before), FadeOut(after), FadeOut(pockets), run_time=0.43)
        self.play(
            ReplacementTransform(board, aisle.board),
            ReplacementTransform(seat, aisle.bench),
            FadeIn(aisle.red), FadeIn(blue),
            run_time=0.97,
        )
        self.at("reason to step in")
        moving_board = aisle.board
        self.play(
            Transform(moving_board, clipboard((1.13, -1.08), w=1.5, h=0.78).set_z_index(3)),
            Transform(blue, student(3.02, -1, BLUE, "crouch").set_z_index(2)),
            run_time=1.30,
        )
        self.at("a shared goal")
        self.play(
            Transform(moving_board, clipboard(HANDOFF, w=1.5, h=0.78).set_z_index(3)),
            Transform(aisle.red, student(-1.97, 1, RED, "receive").set_z_index(2)),
            Transform(blue, student(2.10, -1, BLUE, "open").set_z_index(2)),
            run_time=2.24,
        )
        self.finish()


class S12End(EndCard):
    LINE = "Clear needs and shared goals turn conflict toward helping."
