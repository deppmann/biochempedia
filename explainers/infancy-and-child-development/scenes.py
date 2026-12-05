"""How We Track Development — one playroom and the observer's clipboard."""

from bp_parts import *

# COLOR MAP: BLUE child clothing and motor data, TEAL caregiver, GOLD toys,
# WHITE observer's clipboard and marks, cream play mat, ink navy playroom.
INK = "#131E2E"
WALL = "#19283C"
FLOOR = "#293B50"
FURNITURE = "#30445B"
TRIM = "#445971"
MAT = "#F0DFBD"
MAT_EDGE = "#BCA685"
SKIN = "#E8B69C"
HAIR = "#293246"
PAPER = "#233750"
WHITE_INK = "#F8FAFF"
EARLY = "#E9AD9E"
ORGAN = "#F0C5AB"
NEURAL = "#4E3E64"

QUESTION = "Which skill came first?"
SITTING = (3.8, 9.2)
WALKING = (8.2, 17.6)


def point(x, y):
    return np.array([x, y, 0.0])


def plate(w, h, x, y, color, radius=0.15, edge=None, stroke=2):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius,
        stroke_width=stroke if edge else 0, stroke_color=edge or color,
        fill_color=color, fill_opacity=1,
    ).move_to(point(x, y))


def oval(w, h, x, y, color, angle=0):
    return Ellipse(width=w, height=h, fill_color=color, fill_opacity=1,
                   stroke_width=0).rotate(angle).move_to(point(x, y))


def polygon(vertices, color, edge=None, stroke=2):
    return Polygon(*[point(*v) for v in vertices], fill_color=color, fill_opacity=1,
                   stroke_width=stroke if edge else 0, stroke_color=edge or color)


def segment(a, b, color=WHITE_INK, width=3):
    return Line(point(*a), point(*b), color=color, stroke_width=width)


def ribbon(a, b, width, color):
    start, end = point(*a), point(*b)
    mid = (start + end) / 2
    delta = end - start
    return oval(np.linalg.norm(delta) + width, width, *mid[:2],
                color, angle=np.arctan2(delta[1], delta[0]))


def room():
    """The same wall, chair, doorway and play mat at every wide and clipboard beat."""
    wall = Rectangle(width=config.frame_width, height=config.frame_height,
                     stroke_width=0, fill_color=WALL, fill_opacity=1)
    floor = polygon([(-7.12, -0.65), (7.12, -0.65), (7.12, -4), (-7.12, -4)], FLOOR)
    baseboard = segment((-6.7, -0.65), (6.7, -0.65), TRIM)
    door = VGroup(
        plate(1.85, 3.67, 5.60, 1.19, FURNITURE, edge=TRIM, stroke=4),
        plate(1.51, 3.38, 5.60, 1.19, WALL),
        oval(0.14, 0.14, 5.08, 0.86, TRIM),
    )
    chair = VGroup(
        plate(0.17, 0.86, -5.98, -0.53, TRIM, radius=0.07),
        plate(0.17, 0.86, -4.68, -0.53, TRIM, radius=0.07),
        plate(1.38, 1.16, -5.49, 0.58, FURNITURE, edge=TRIM, stroke=3),
        plate(1.81, 0.25, -5.32, -0.04, TRIM, radius=0.10),
    )
    mat = VGroup(
        polygon([(-3.96, -0.77), (3.96, -0.77), (6.45, -3.43), (-6.45, -3.43)], MAT_EDGE),
        polygon([(-3.94, -0.77), (3.94, -0.77), (6.36, -3.25), (-6.36, -3.25)], MAT),
    )
    return VGroup(wall, floor, baseboard, door, chair, mat).set_z_index(-5)


def clipboard():
    """The full-size clipboard, with a white rim and a navy foldout inside."""
    back = plate(11.8, 6.08, 0, -0.10, WHITE_INK, radius=0.28)
    page = plate(11.52, 5.78, 0, -0.10, PAPER, radius=0.21)
    clip = plate(1.94, 0.34, 0, 2.94, WHITE_INK, radius=0.12)
    return VGroup(back, page, clip)


def turning_page():
    return plate(11.52, 5.78, 0, -0.10, PAPER, radius=0.21)


def page_tab(text):
    return boxed_label(text, WHITE_INK, size=32, pad=0.17,
                       fill_opacity=0.06).move_to(point(0, 2.24))


def schematic():
    return scope_tag(size=28, color=WHITE_INK).move_to(point(4.25, -2.55))


# Each character keeps the same parts across poses, so a move interpolates the
# joints and the head rather than sliding a cutout across the mat.
POSES = {
    "ready": dict(head=(0, 0.58), hip=(-0.04, -0.54),
                  hands=((-0.57, 0.02), (0.65, 0.36)),
                  knees=((-0.30, -0.95), (0.25, -0.94)),
                  feet=((-0.43, -1.49), (0.36, -1.46))),
    "step": dict(head=(0.17, 0.59), hip=(0.16, -0.51),
                 hands=((-0.35, 0.31), (0.91, 0.13)),
                 knees=((-0.16, -0.89), (0.65, -0.90)),
                 feet=((-0.35, -1.47), (0.91, -1.48))),
    "sit": dict(head=(0, 0.04), hip=(-0.13, -1.04),
                hands=((-0.53, -0.78), (0.53, -0.82)),
                knees=((-0.56, -1.11), (0.42, -1.05)),
                feet=((-0.83, -1.34), (0.77, -1.31))),
    "play": dict(head=(0.10, 0.01), hip=(-0.13, -1.04),
                 hands=((-0.52, -0.80), (0.79, -0.83)),
                 knees=((-0.56, -1.11), (0.42, -1.05)),
                 feet=((-0.83, -1.34), (0.77, -1.31))),
    "turn": dict(head=(0.18, 0.04), hip=(-0.13, -1.04),
                 hands=((-0.54, -0.86), (0.59, -0.83)),
                 knees=((-0.56, -1.11), (0.42, -1.05)),
                 feet=((-0.83, -1.34), (0.77, -1.31))),
    "lean": dict(head=(0.43, -0.15), hip=(-0.13, -1.04),
                 hands=((-0.39, -0.92), (0.90, -0.95)),
                 knees=((-0.56, -1.11), (0.42, -1.05)),
                 feet=((-0.83, -1.34), (0.77, -1.31))),
    "point": dict(head=(0.14, 0.60), hip=(0.03, -0.49),
                  hands=((-0.44, -0.28), (0.99, 0.16)),
                  knees=((-0.25, -0.94), (0.33, -0.95)),
                  feet=((-0.37, -1.48), (0.42, -1.48))),
}


def face(eye_shift=0.0, fringe=0):
    head = oval(1.01, 1.07, 0, 0, SKIN)
    ear = oval(0.25, 0.30, -0.43, -0.02, SKIN)
    hair = oval(0.99, 0.52, -0.035, 0.33, HAIR, 0.18)
    lock = oval(0.24, 0.36, -0.26 + fringe * 0.1, 0.29, HAIR, -0.35)
    eyes = VGroup(
        oval(0.10, 0.13, -0.05 + eye_shift, -0.04, INK),
        oval(0.09, 0.12, 0.30 + eye_shift, -0.04, INK),
    )
    smile = ArcBetweenPoints(point(0.06, -0.23), point(0.27, -0.22),
                             angle=0.85, color="#8C554D", stroke_width=2.5)
    return VGroup(head, ear, hair, lock, eyes, smile)


def child(pose, x, y, size=1, direction=1, fringe=0, gaze=0, reach=None):
    p = POSES[pose]
    hx, hy = p["head"]
    hip = p["hip"]
    shoulders = [(hx - 0.27, hy - 0.48), (hx + 0.29, hy - 0.48)]
    limbs = VGroup()
    for knee, foot in zip(p["knees"], p["feet"]):
        limbs.add(ribbon(hip, knee, 0.32, BLUE), ribbon(knee, foot, 0.27, BLUE),
                  oval(0.37, 0.23, *foot, WHITE_INK))
    body = oval(0.91, 1.10, (hx + hip[0]) / 2, (hy + hip[1]) / 2 - 0.20,
                BLUE, angle=0.4 * (hip[0] - hx))
    arms = VGroup()
    hands = p["hands"] if reach is None else (p["hands"][0], ((reach[0] - x) / size, (reach[1] - y) / size))
    for i, (shoulder, hand) in enumerate(zip(shoulders, hands)):
        elbow = ((shoulder[0] + hand[0]) / 2, (shoulder[1] + hand[1]) / 2 - 0.09)
        arms.add(ribbon(shoulder, elbow, 0.27, BLUE),
                 ribbon(elbow, hand, 0.19, SKIN), oval(0.25, 0.23, *hand, SKIN))
        if i == 0:
            arms.add(body)
    portrait = face(eye_shift=gaze, fringe=fringe).shift(point(hx, hy))
    figure = VGroup(limbs, arms, portrait)
    figure.scale(size, about_point=ORIGIN)
    if direction < 0:
        figure.flip(UP, about_point=ORIGIN)
    return figure.shift(point(x, y))


def portrait(x, y, size=1, fringe=0):
    tile = plate(1.54, 1.55, 0, 0, "#304964", radius=0.22)
    shoulders = oval(1.02, 0.45, 0, -0.42, BLUE)
    head = face(fringe=fringe).scale(0.85).move_to(point(0, 0.12))
    return VGroup(tile, shoulders, head).scale(size, about_point=ORIGIN).shift(point(x, y))


def rattle(x=2.60, y=-1.62, size=1, angle=-0.42):
    handle = plate(0.21, 0.96, 0, -0.14, GOLD, radius=0.10, edge=INK)
    head = oval(0.65, 0.65, 0, 0.36, GOLD)
    stripe = oval(0.46, 0.12, 0, 0.39, "#F9D77F", angle=0.2)
    return VGroup(handle, head, stripe).scale(size, about_point=ORIGIN).rotate(
        angle, about_point=ORIGIN).shift(point(x, y))


def opening_children(stepped=False, playing=False):
    walker = child("step" if stepped else "ready", -2.47, -0.38, 1.53)
    sitter = child("play" if playing else "sit", 1.45, -0.40, 1.42, fringe=1)
    toy = rattle(2.60, -1.62 if playing else -1.96, 1.05, -0.7 if playing else -1.0)
    return walker, sitter, toy


def checkmark(x, y):
    return VGroup(segment((x - 0.28, y), (x - 0.07, y - 0.20), width=6),
                  segment((x - 0.07, y - 0.20), (x + 0.32, y + 0.24), width=6))


VISIT_X = (-1.63, 0.82, 3.25)
ROW_Y = (0.68, -1.22)


def visit_rules():
    return VGroup(segment((-4.85, -0.25), (4.82, -0.25), TRIM),
                  segment((-3.02, 1.47), (-3.02, -1.99), TRIM))


def visit_identities():
    return VGroup(portrait(-4.08, ROW_Y[0], 0.93), portrait(-4.08, ROW_Y[1], 0.93, fringe=1))


def first_visits():
    return VGroup(child("sit", VISIT_X[0], ROW_Y[0] + 0.26, 0.62),
                  checkmark(VISIT_X[0], ROW_Y[1]))


def later_visit_marks():
    return VGroup(checkmark(VISIT_X[1], ROW_Y[0]), checkmark(VISIT_X[1], ROW_Y[1]))


def last_visit_cells():
    return VGroup(
        plate(2.19, 1.82, VISIT_X[2], ROW_Y[0] + 0.10, "#536E89", edge=TRIM),
        plate(2.19, 1.61, VISIT_X[2], ROW_Y[1], "#516A85", edge=TRIM),
    ).set_z_index(-1)


def longitudinal_record():
    return VGroup(visit_rules(), visit_identities(), first_visits(), later_visit_marks(),
                  last_visit_cells(), child("step", VISIT_X[2], ROW_Y[0] + 0.24, 0.62),
                  page_tab("Longitudinal"), schematic())


def paired_children(x, older=False):
    size = 1.12 if older else 0.85
    return VGroup(child("ready", x - 0.8, -0.10, size, fringe=1),
                  child("ready", x + 0.78, -0.12, size, direction=-1))


def school(x, alternate=False):
    body = plate(1.60, 0.86, x, 0.64, TRIM, radius=0.09)
    roof = polygon([(x - 1, 1.02), (x, 1.67 if alternate else 1.52), (x + 1, 1.02)], "#6C829B")
    door = plate(0.33, 0.53, x, 0.49, PAPER, radius=0.04)
    windows = VGroup(*[plate(0.26, 0.26, x + dx, 0.77, WHITE_INK, radius=0.04)
                       for dx in (-0.51, 0.51)])
    return VGroup(body, roof, door, windows)


def age_scale():
    axis = Plot(box=(-5.18, 3.16, -1.68, 2.15), xr=(0, 18), yr=(-1.68, 2.15),
                xticks=(0, 3, 6, 9, 12, 15, 18), xlabel="Age in months",
                color=WHITE_INK, size=28, label_size=30)
    axis.axes.remove(axis.axes[1])
    axis.xlabel.shift(DOWN * 0.12)
    return axis


def interval(axis, name, bounds, y):
    start, end = [axis.pt(v, y) for v in bounds]
    # Flat ends mark the two observed percentiles on the common axis.
    strip = Rectangle(width=end[0] - start[0], height=0.31, stroke_width=0,
                      fill_color=BLUE, fill_opacity=1).move_to((start + end) / 2)
    label = place_label(T(name, 32, BLUE, weight=BOLD), strip, dirs=(UP,), buff=0.16)
    side, gap = (UP, 0.34) if name == "Sitting" else (DOWN, 0.26)
    ends = VGroup(*[M(f"{v:.1f}", size=29, color=WHITE_INK).next_to(p, side, buff=gap)
                    for v, p in zip(bounds, (start, end))])
    return VGroup(strip, label, *ends)


def sitting_window(axis):
    return interval(axis, "Sitting", SITTING, 1.08)


def walking_window(axis):
    return interval(axis, "Walking", WALKING, -0.12)


def one_child():
    image = portrait(4.72, 0.65, 1.13)
    label = place_label(T("One child", 30, WHITE_INK), image, dirs=(DOWN,), buff=0.15)
    return VGroup(image, label)


def prediction_question():
    return question_card(QUESTION, y=2.47, size=38, color=WHITE_INK, max_w=9)


def prediction_picture():
    axis = age_scale()
    return VGroup(room(), clipboard(), axis, sitting_window(axis), walking_window(axis), one_child())


def overlap_bracket(axis):
    a, b = [axis.pt(x, 0)[0] for x in (WALKING[0], SITTING[1])]
    shared = Rectangle(width=b - a, height=1.51, stroke_width=0,
                       fill_color="#A0BECE", fill_opacity=0.72).move_to(point((a + b) / 2, 0.48))
    return VGroup(
        shared, segment((a, 0.92), (a, 0.04), width=4),
        segment((b, 0.92), (b, 0.04), width=4),
        segment((a, 0.49), (b, 0.49), width=4),
    )


def uterine_wall():
    return polygon([(1.26, -1.65), (2.9, -1.65), (3.22, -0.72), (3.34, 0.21),
                    (3.22, 1.44), (2.47, 1.44), (2.56, 0.34), (2.42, -0.60),
                    (1.98, -1.45)], "#A77980", EARLY, 3)


def cells(count, x, y):
    offsets = {
        1: [(0, 0)],
        2: [(-0.38, 0), (0.38, 0)],
        4: [(-0.35, 0.31), (0.35, 0.31), (-0.35, -0.31), (0.35, -0.31)],
    }
    size = 1.13 if count == 1 else (0.82 if count == 2 else 0.72)
    return VGroup(*[Circle(radius=size / 2, stroke_color=EARLY, stroke_width=4,
                           fill_color=ORGAN, fill_opacity=1).move_to(point(x + dx, y + dy))
                    for dx, dy in offsets[count]])


def developing_body(fetal=False):
    """Profile and internal forms, deliberately without dates or anatomical scale."""
    head = oval(1.65, 1.46, -0.47, 0.79, EARLY, 0.25)
    trunk = oval(1.47, 2.05, 0.13, -0.30, EARLY, 0.61)
    leg = ribbon((0.36, -0.91), (0.88, -0.68), 0.43, EARLY)
    body = VGroup(head, trunk, leg)
    organs = VGroup(oval(0.47, 0.43, -0.16, -0.18, ORGAN),
                    oval(0.61, 0.36, 0.04, -0.58, ORGAN, -0.34))
    tube = VMobject(color=NEURAL, stroke_width=13).set_points_smoothly(
        [point(-0.64, 0.88), point(-0.12, 0.67), point(0.38, 0.13),
         point(0.59, -0.38), point(0.55, -0.85)]
    )
    nerve = VGroup(oval(0.76, 0.51, -0.59, 0.96, NEURAL, 0.15), tube)
    if fetal:
        body.scale(1.28, about_point=ORIGIN)
        body.add(ribbon((-0.28, -0.25), (-0.74, 0.04), 0.31, EARLY),
                 oval(0.16, 0.08, -1.19, 0.98, "#996275"))
        organs.scale(1.44, about_point=ORIGIN)
        nerve.scale(1.33, about_point=ORIGIN)
        nerve[0].stretch(1.21, 0)
    for part in (body, organs, nerve):
        part.scale(1.16, about_point=ORIGIN).shift(DOWN * 0.40)
    return body, organs, nerve


def forming_organ():
    return VGroup(
        oval(3.12, 2.63, 0.92, -0.16, "#C68F8A", angle=0.22),
        oval(2.25, 1.67, 0.81, -0.11, ORGAN, angle=0.31),
        oval(0.94, 0.72, 1.04, -0.16, "#FADEC6", angle=0.35),
    )


def organ_brackets():
    return VGroup(
        segment((0.02, 0.45), (-0.38, 0.45)), segment((-0.38, 0.45), (-0.38, -0.79)),
        segment((-0.38, -0.79), (0.02, -0.79)), segment((1.64, 0.45), (2.04, 0.45)),
        segment((2.04, 0.45), (2.04, -0.79)), segment((2.04, -0.79), (1.64, -0.79)),
    )


def observer_at_mat():
    return clipboard().scale(0.29).rotate(-0.10).move_to(point(4.78, -1.48))


def observer_beside_toys():
    return observer_at_mat().scale(0.75).move_to(point(5.34, -1.48))


def caregiver_at_mat(rolling=False):
    shoulder = (-3.70, 0.12)
    hand = (-2.72, -1.36) if rolling else (-2.96, -1.19)
    elbow = (-3.30, -0.69)
    return VGroup(
        ribbon((-4.25, -0.98), (-3.35, -1.44), 0.51, TEAL),
        ribbon((-3.35, -1.44), (-4.67, -1.59), 0.39, TEAL),
        oval(0.53, 0.24, -4.62, -1.62, WHITE_INK),
        oval(1.06, 1.95, -4.07, -0.37, TEAL, -0.39),
        oval(0.32, 0.37, -3.70, 0.40, SKIN),
        oval(0.52, 0.55, -4.14, 1.18, HAIR),
        face(eye_shift=0.04, fringe=1).scale(0.97).move_to(point(-3.68, 0.96)),
        ribbon(shoulder, elbow, 0.35, TEAL),
        ribbon(elbow, hand, 0.22, SKIN),
        oval(0.28, 0.24, *hand, SKIN),
    )


def mat_infant(pose="turn"):
    return child(pose, -0.92, -0.39, 1.65)


def visit_card(pose, x, y):
    return VGroup(plate(2.65, 3.02, x, y, "#304964", radius=0.23, edge=TRIM),
                  child(pose, x - 0.12, y + 0.16, 0.94))


def compare_records():
    return TwoPanel("One child", "Many children", colors=(WHITE_INK, WHITE_INK),
                    width=10.68, gap=0.50, top=2.15, bottom=-2.18, size=32)


def pocket_ranges(x, y):
    axis = Plot(box=(x - 1.9, x + 1.9, y - 0.94, y + 0.9), xr=(0, 18),
                yr=(y - 0.94, y + 0.9), color=WHITE_INK)
    def strip(bounds, height):
        p, q = (axis.pt(v, height) for v in bounds)
        return Rectangle(width=q[0] - p[0], height=0.25, stroke_width=0,
                         fill_color=BLUE, fill_opacity=1).move_to((p + q) / 2)
    base = VGroup(axis.axes[0], *[segment((p[0], p[1]), (p[0], p[1] - 0.09))
                                  for p in (axis.pt(v, y - 0.94) for v in range(0, 19, 3))])
    return VGroup(base, strip(SITTING, y + 0.45), strip(WALKING, y - 0.25))


def records_summary():
    panels = compare_records()
    left = panels.area("left")[0]
    right = panels.area("right")[0]
    visits = VGroup(visit_card("sit", -1.36, 0), visit_card("step", 1.36, 0)).scale(0.80)
    visits.move_to(left)
    return VGroup(panels, visits, pocket_ranges(*right[:2]), schematic())


def dog(x, y):
    body = oval(1.85, 1.04, -0.20, -0.19, GOLD)
    legs = VGroup(plate(0.32, 0.77, -0.76, -0.54, GOLD),
                  plate(0.31, 0.76, 0.37, -0.53, GOLD))
    tail = ribbon((-0.96, -0.12), (-1.36, 0.34), 0.16, GOLD)
    head = oval(1.08, 0.99, 0.58, 0.34, GOLD)
    muzzle = oval(0.72, 0.35, 0.98, 0.19, "#F4CE80")
    ear = oval(0.34, 0.72, 0.30, 0.23, "#946C36", -0.24)
    eye = oval(0.13, 0.13, 0.75, 0.43, INK)
    nose = oval(0.22, 0.16, 1.28, 0.24, INK)
    return VGroup(tail, legs, body, head, muzzle, ear, eye, nose).shift(point(x, y))


def sheep(x, y):
    wool = "#F6D78D"
    legs = VGroup(plate(0.23, 0.75, -0.58, -0.58, GOLD),
                  plate(0.23, 0.75, 0.48, -0.57, GOLD))
    fleece = VGroup(oval(1.75, 1.14, -0.13, -0.15, wool))
    for px, py in [(-0.78, 0.12), (-0.41, 0.37), (0.02, 0.40), (0.38, 0.27),
                   (-0.62, -0.44), (-0.18, -0.49), (0.26, -0.45)]:
        fleece.add(oval(0.70, 0.69, px, py, wool))
    face_shape = oval(0.77, 0.82, 0.69, 0.15, GOLD, 0.20)
    ears = VGroup(oval(0.40, 0.22, 0.40, 0.44, GOLD, 0.38),
                  oval(0.38, 0.21, 0.97, 0.46, GOLD, -0.38))
    eyes = VGroup(oval(0.10, 0.11, 0.62, 0.18, INK), oval(0.09, 0.11, 0.89, 0.18, INK))
    return VGroup(legs, fleece, ears, face_shape, eyes).shift(point(x, y))


def toy_tag(text, x, y=-2.37):
    tag = boxed_label(text, WHITE_INK, size=32, pad=0.17, fill_opacity=1)
    tag.box.set_fill(INK)
    return tag.move_to(point(x, y))


TOY_X, TOY_Y = 2.60, -1.62


def test_child(pose="sit", gaze=0, x=-0.72, reach=None):
    return child(pose, x, -0.32, 1.66, gaze=gaze, reach=reach)


def cloth(lifted=False):
    if lifted:
        corners = [(1.00, -0.17), (2.33, -0.12), (2.64, -0.74), (1.70, -1.03),
                   (1.03, -0.75), (0.78, -0.46)]
        crease = ((1.03, -0.17), (1.70, -1.03))
    else:
        corners = [(1.57, -2.14), (1.99, -0.88), (2.82, -0.73), (3.31, -1.52),
                   (3.53, -2.11), (2.81, -2.39)]
        crease = ((1.99, -0.88), (2.81, -2.39))
    return VGroup(polygon(corners, "#FFF2D9", MAT_EDGE, 4), segment(*crease, "#DCC5A3", 3))


def hidden_rattle_outline():
    return VGroup(
        Circle(radius=0.33, color="#9B6B23", stroke_width=4).move_to(point(2.69, -1.30)),
        segment((2.55, -1.61), (2.36, -2.00), "#9B6B23", 7),
    )


def looking_panel(opened):
    base = plate(2.22, 0.29, 2.62, -2.02, TRIM, edge=WHITE_INK)
    if opened:
        vertices = [(1.69, -1.90), (3.38, -1.90), (3.12, 0.67), (1.40, 0.40)]
    else:
        vertices = [(1.69, -1.90), (3.38, -1.90), (3.87, -1.31), (2.32, -1.31)]
    lid = polygon(vertices, "#59748E", WHITE_INK, 4)
    hinge = segment((1.79, -1.91), (3.22, -1.91), WHITE_INK, 5)
    return VGroup(base, lid, hinge)


def timer(at):
    body = Circle(radius=0.48, color=WHITE_INK, stroke_width=5)
    stem = plate(0.19, 0.13, 0, 0.54, WHITE_INK, radius=0.04)
    hand = segment((0, 0), (0, 0.32), WHITE_INK, 5)
    group = VGroup(body, stem, hand).move_to(at)
    return group, hand, body.get_center()


class S00WalkingQuestion(SpokenScene):
    def construct(self):
        walker, sitter, toy = opening_children()
        self.add(room(), walker, sitter, toy)
        self.at("all walk")
        self.play(Transform(walker, child("point", -2.47, -0.38, 1.53)), run_time=1.4)
        self.at("two babies the")
        self.play(Transform(walker, opening_children()[0]),
                  Transform(sitter, child("turn", 1.45, -0.40, 1.42, fringe=1)), run_time=1.35)
        self.at("one takes")
        self.play(Transform(walker, opening_children(stepped=True)[0]), run_time=1.45)
        self.at("other plays")
        _, sit_after, toy_after = opening_children(stepped=True, playing=True)
        self.play(Transform(sitter, sit_after), Transform(toy, toy_after), run_time=1.6)
        self.at("how could we")
        self.play(FadeIn(observer_at_mat(), shift=LEFT * 0.46), run_time=1.6)
        self.finish()


class S01Title(TitleCard):
    TITLE = "How We Track Development"
    LESSON = "Infancy and Childhood Development"

    def construct(self):
        walker, sitter, toy = opening_children(stepped=True, playing=True)
        board = observer_at_mat()
        self.add(room(), walker, sitter, toy, board)
        title = T(self.TITLE, 50, WHITE_INK, font=TITLE_FONT).move_to(point(0, 2.82))
        lesson = T(self.LESSON, 28, WHITE_INK).move_to(point(0, 2.09))
        self.play(FadeIn(title), FadeIn(lesson), run_time=0.40)
        self.play(Transform(walker, child("step", -2.23, -0.38, 1.53)),
                  Rotate(toy, angle=-0.36, about_point=point(2.53, -1.78)), run_time=0.83)
        self.wait(0.37)
        self.play(FadeOut(title), FadeOut(lesson), run_time=0.40)


class S02SameChildren(SpokenScene):
    def construct(self):
        board = observer_at_mat()
        _, sitter, toy = opening_children(stepped=True, playing=True)
        walker = child("step", -2.23, -0.38, 1.53)
        self.add(room(), walker, sitter, toy, board)
        self.at("one way")
        self.play(Transform(board, clipboard()), FadeOut(toy), run_time=0.78)
        board.set_z_index(-2)
        identities = visit_identities()
        self.at("come back", lead=0.05)
        self.play(ReplacementTransform(walker, identities[0]), ReplacementTransform(sitter, identities[1]),
                  Create(visit_rules()), run_time=0.77)
        initial, later = first_visits(), later_visit_marks()
        self.at("watch the same")
        self.play(FadeIn(initial, shift=RIGHT * 0.28), run_time=0.69)
        self.at("children again")
        self.play(FadeIn(later, shift=RIGHT * 0.45), run_time=1.12)
        self.at("follows the same")
        self.play(FadeIn(schematic()), run_time=0.45)
        emphasis = SurroundingRectangle(identities, buff=0.12, color=WHITE_INK,
                                        stroke_width=3, corner_radius=0.18)
        self.play(Create(emphasis), run_time=1.0)
        self.at("is called")
        self.play(FadeOut(emphasis), FadeIn(page_tab("Longitudinal")), run_time=0.80)
        self.at("repeated visits show")
        last = child("sit", VISIT_X[2], ROW_Y[0] + 0.24, 0.62)
        last_cells = last_visit_cells()
        self.play(FadeIn(last_cells[0]), TransformFromCopy(initial[0], last, path_arc=-0.22),
                  run_time=1.07)
        self.at("what changes")
        self.play(Transform(last, child("step", VISIT_X[2], ROW_Y[0] + 0.24, 0.62)), run_time=1.75)
        self.at("they take time")
        self.play(GrowFromEdge(last_cells[1], LEFT), run_time=1.24)
        self.at("families sometimes")
        self.play(Indicate(later[1], color=WHITE_INK, scale_factor=1.32), run_time=1.25)
        self.finish()


class S03DifferentGroups(SpokenScene):
    def construct(self):
        board, record = clipboard().set_z_index(-3), longitudinal_record()
        self.add(room(), board, record)
        self.at("to finish sooner")
        self.play(FadeOut(record, shift=LEFT * 0.22), run_time=0.85)
        sheet = turning_page().stretch(0.03, 0, about_edge=LEFT).set_z_index(-2)
        self.play(sheet.animate.stretch(1 / 0.03, 0, about_edge=LEFT), run_time=0.75)
        younger, older = paired_children(-2.5), paired_children(2.5, older=True)
        self.at("can compare")
        self.play(FadeIn(younger, shift=RIGHT * 0.45), run_time=0.63)
        self.play(FadeIn(older, shift=LEFT * 0.45), run_time=0.63)
        self.at("on one day")
        day = page_tab("Same day")
        self.play(FadeIn(day), run_time=0.72)
        self.at("cross sectional")
        comparison = page_tab("Cross-sectional")
        self.play(swap(day, comparison), run_time=0.90)
        self.at("children were born")
        self.play(younger.animate.shift(DOWN * 0.33), older.animate.shift(DOWN * 0.33), run_time=1.42)
        self.at("earlier experiences")
        schools = VGroup(school(-2.53), school(2.53, alternate=True)).set_z_index(-1)
        self.play(GrowFromEdge(schools[0], DOWN), GrowFromEdge(schools[1], DOWN), run_time=1.48)
        self.at("a single visit")
        self.play(FadeOut(schools, shift=DOWN * 0.27), run_time=0.75)
        self.play(younger.animate.shift(UP * 0.33), older.animate.shift(UP * 0.33), run_time=1.32)
        self.finish()


class S04BeforeBirth(SpokenScene):
    def construct(self):
        left, right = paired_children(-2.5), paired_children(2.5, older=True)
        old = VGroup(left, right, page_tab("Cross-sectional"))
        board = clipboard()
        self.add(room(), board, old)
        self.at("a fertilized egg", lead=0.2)
        self.play(FadeOut(old), run_time=0.30)
        wall, cluster, scope = uterine_wall(), cells(1, -2.25, -0.38), schematic()
        self.play(FadeIn(wall), FadeIn(cluster), FadeIn(scope), run_time=0.47)
        self.at("egg divides")
        self.play(Transform(cluster, cells(2, -2.25, -0.38)), run_time=0.54)
        self.play(Transform(cluster, cells(4, -1.58, -0.38)), run_time=0.56)
        self.at("then attaches", lead=0.03)
        self.play(cluster.animate.move_to(point(1.67, -0.51)), run_time=1.57)
        self.at("germinal phase")
        germinal = page_tab("Germinal")
        self.play(FadeIn(germinal), run_time=0.81)
        self.at("major organs", lead=0.60)
        mature_body, mature_organs, nerve = developing_body()
        body = mature_body.copy().scale(0.77, about_point=ORIGIN)
        organs = mature_organs.copy().scale(0.77, about_point=ORIGIN)
        self.play(FadeOut(wall), FadeOut(germinal), ReplacementTransform(cluster, body), run_time=0.80)
        self.play(GrowFromCenter(organs), run_time=1.18)
        self.at("beginnings of the")
        self.play(Transform(body, mature_body), Transform(organs, mature_organs),
                  GrowFromCenter(nerve[0]), Create(nerve[1]), run_time=2.33)
        self.at("embryonic phase")
        embryonic = page_tab("Embryonic")
        self.play(FadeIn(embryonic), run_time=0.70)
        self.at("those organs and")
        large_body, large_organs, large_nerve = developing_body(fetal=True)
        self.play(FadeOut(embryonic), Transform(body, large_body), Transform(organs, large_organs),
                  Transform(nerve[0], large_nerve[0]), Transform(nerve[1], large_nerve[1]), run_time=2.56)
        self.at("fetal phase")
        self.play(FadeIn(page_tab("Fetal")), run_time=0.70)
        self.finish()


class S05Timing(SpokenScene):
    def construct(self):
        board = clipboard()
        previous = VGroup(*developing_body(fetal=True), page_tab("Fetal"))
        scope = schematic()
        self.add(room(), board, previous, scope)
        self.at("things in the environment")
        self.play(FadeOut(previous, shift=LEFT * 0.24), FadeOut(scope), run_time=0.30)
        page = turning_page().stretch(0.03, 0, about_edge=LEFT)
        self.play(page.animate.stretch(1 / 0.03, 0, about_edge=LEFT), run_time=0.40)
        organ = forming_organ()
        self.play(GrowFromCenter(organ), FadeIn(scope), run_time=0.53)
        self.at("that can harm")
        outside = boxed_label("Teratogen", INK, size=34, box=(3.02, 1.1), pad=0.19,
                              fill_opacity=1).move_to(point(-2.56, 0.01))
        outside.box.set_fill(WHITE_INK)
        self.play(FadeIn(outside, shift=RIGHT * 0.54), run_time=0.82)
        self.at("during a sensitive")
        self.play(FadeOut(outside), run_time=0.55)
        self.at("a developing organ")
        brackets = organ_brackets()
        self.play(Create(brackets), organ[1].animate.stretch(1.10, 0).stretch(1.10, 1),
                  run_time=0.98)
        self.at("is especially")
        sensitive = T("Sensitive period", 32, WHITE_INK, weight=BOLD).move_to(point(0.84, 1.67))
        self.play(FadeIn(sensitive), run_time=0.85)
        self.at("so timing matters")
        self.play(brackets.animate.set_stroke(width=6), run_time=0.93)
        self.at("early development")
        self.play(FadeOut(sensitive), FadeOut(brackets), FadeOut(organ), FadeOut(scope),
                  FadeOut(page), FadeOut(board, scale=0.28, shift=point(4.0, -1.0)), run_time=0.88)
        infant = mat_infant("sit")
        caregiver = caregiver_at_mat()
        toy = rattle(-2.85, -1.73, 1.0, -1.36)
        self.play(FadeIn(infant), FadeIn(caregiver), FadeIn(toy), run_time=0.43)
        self.at("biology interacting")
        def roll_rattle(mob, progress):
            x = interpolate(-2.85, 0.63, progress)
            y = interpolate(-1.73, -1.86, progress)
            angle = -1.36 + (0.61 - TAU) * progress
            mob.become(rattle(x, y, angle=angle))

        self.play(Transform(caregiver, caregiver_at_mat(rolling=True)),
                  UpdateFromAlphaFunc(toy, roll_rattle),
                  Transform(infant, mat_infant()), run_time=1.94)
        self.at("the way we")
        self.play(FadeIn(observer_at_mat(), shift=DOWN * 0.55), run_time=1.38)
        self.finish()


class S06MotorWindows(SpokenScene):
    def construct(self):
        infant, board = mat_infant(), observer_at_mat()
        caregiver = caregiver_at_mat(rolling=True)
        toy = rattle(0.63, -1.86, 1.0, -0.75)
        self.add(room(), infant, caregiver, toy, board)
        self.at("as babies mature")
        self.play(Transform(infant, mat_infant("lean")), FadeOut(caregiver), run_time=1.43)
        self.at("daily practice")
        older = child("sit", -0.92, -0.32, 1.78)
        # Briefly dissolve the younger pose before the older infant sits upright.
        self.play(ReplacementTransform(infant, older), run_time=1.8)
        self.at("one study followed")
        self.play(Transform(board, clipboard()), FadeOut(older), FadeOut(toy), run_time=1.01)
        self.at("816 healthy infants")
        sample = T("816 healthy infants", 46, WHITE_INK, weight=BOLD).move_to(point(0, 0.36))
        self.play(FadeIn(sample), run_time=0.76)
        self.at("the normal window")
        axis = age_scale()
        self.play(FadeOut(sample), Create(axis.axes), Create(axis.ticks),
                  FadeIn(axis.tick_labels), FadeIn(axis.xlabel), run_time=1.15)
        sit = sitting_window(axis)
        self.at("sitting without support", lead=-0.30)
        self.play(FadeIn(sit[1]), run_time=0.66)
        self.at("3 .8")
        self.play(FadeIn(sit[2]), GrowFromEdge(sit[0], LEFT), run_time=1.30)
        self.at("9 .2 months")
        self.play(FadeIn(sit[3]), run_time=0.55)
        self.at("walking alone")
        self.play(FadeOut(sit), run_time=0.34)
        walk = walking_window(axis)
        self.play(FadeIn(walk[1]), run_time=0.51)
        self.at("8 .2")
        self.play(FadeIn(walk[2]), GrowFromEdge(walk[0], LEFT), run_time=1.27)
        self.at("17 .6 months")
        self.play(FadeIn(walk[3]), run_time=0.62)
        self.finish()


class S07PredictRecords(SpokenScene):
    def construct(self):
        axis = age_scale()
        sit, walk = sitting_window(axis), walking_window(axis)
        self.add(room(), clipboard(), axis, walk)
        self.at("put both windows")
        self.play(FadeIn(sit, shift=UP * 0.36), run_time=1.65)
        self.at("part of each")
        bracket = overlap_bracket(axis)
        bracket_lines = VGroup(*bracket[1:])
        self.play(FadeIn(bracket[0]), Create(bracket_lines), sit[0].animate.set_fill("#3A617D"),
                  walk[0].animate.set_fill("#3A617D"), run_time=1.20)
        self.at("imagine all we")
        candidate = one_child()
        portrait_preview = candidate[0].copy().scale(0.70).shift(UP * 0.77)
        self.play(FadeOut(bracket[0]), FadeOut(bracket_lines), sit[0].animate.set_fill(BLUE),
                  walk[0].animate.set_fill(BLUE), FadeIn(portrait_preview, shift=DOWN * 0.38),
                  run_time=1.08)
        self.at("can we use them")
        self.play(FadeIn(prediction_question()), run_time=0.70)
        self.at("one particular baby")
        self.play(FadeIn(candidate[1], run_time=0.65),
                  Transform(portrait_preview, candidate[0], run_time=3.23, rate_func=linear))
        self.finish()


class S08Think(NarratedScene):
    def construct(self):
        self.add(prediction_picture(), prediction_question())
        self.wait(self.narration_s)


class S09RevealRecords(SpokenScene):
    def construct(self):
        axis = age_scale()
        sit, walk, candidate = sitting_window(axis), walking_window(axis), one_child()
        self.add(room(), clipboard(), axis, sit, walk, candidate)
        group_label = T("Many babies", 32, WHITE_INK, weight=BOLD).move_to(point(-0.5, 2.47))
        self.at("those ranges combine")
        self.play(sit[0].animate.set_fill("#BCE8F5"), walk[0].animate.set_fill("#BCE8F5"),
                  FadeIn(group_label), run_time=1.0)
        matching = visit_identities()[0]
        self.at("to see which", lead=0)
        self.play(FadeOut(VGroup(sit, walk, axis, group_label), shift=LEFT * 0.50),
                  FadeOut(candidate[1]), run_time=0.50)
        self.play(ReplacementTransform(candidate[0], matching), run_time=1.25)
        self.at("that baby's own")
        scope = schematic()
        first, second = visit_card("sit", -1.19, -0.25), visit_card("step", 2.39, -0.25)
        self.play(FadeIn(scope), GrowFromEdge(first, LEFT), run_time=1.02)
        self.play(GrowFromEdge(second, LEFT), run_time=1.15)

        panels = compare_records()
        right = pocket_ranges(*panels.area("right")[0][:2])
        self.at("group ranges show")
        left_center = panels.area("left")[0]
        first_target = visit_card("sit", 0, 0).scale(0.80).move_to(left_center + LEFT * 1.09)
        second_target = visit_card("step", 0, 0).scale(0.80).move_to(left_center + RIGHT * 1.09)
        # Carry the visit cards into the pocket in order, clearing the right panel first.
        self.play(FadeOut(matching), Transform(first, first_target), Transform(second, second_target),
                  run_time=1.15)
        self.play(FadeIn(panels.right_frame), FadeIn(panels.right_head),
                  FadeIn(right, shift=LEFT * 0.35), run_time=1.02)
        self.at("individual records show")
        self.play(FadeIn(panels.left_frame), FadeIn(panels.left_head), run_time=0.91)
        self.at("each child does")
        self.play(Circumscribe(VGroup(first, second), color=WHITE_INK, buff=0.09,
                              stroke_width=3), run_time=1.38)
        self.finish()


class S10MentalModels(SpokenScene):
    def construct(self):
        board, record = clipboard(), records_summary()
        self.add(room(), board, record)
        self.at("what we measure")
        self.play(FadeOut(record), run_time=0.42)
        toy = rattle(TOY_X, TOY_Y, 1, -0.75)
        toddler = child("ready", -3.36, -0.37, 1.53)
        self.play(Transform(board, observer_beside_toys()), FadeIn(toy), FadeIn(toddler), run_time=0.75)
        self.at("for thinking", lead=0)
        self.play(toy.animate.rotate(-1.25).shift(RIGHT * 0.65 + DOWN * 1.00),
                  run_time=0.93)
        self.play(FadeOut(toy, shift=RIGHT * 0.40), run_time=0.37)
        self.at("jean piaget proposed")
        dog_toy = dog(-0.58, -0.91)
        self.play(FadeIn(dog_toy, shift=RIGHT * 0.63), run_time=1.25)
        self.at("build mental rules")
        dog_tag = toy_tag("Dog", -0.58)
        self.play(Transform(toddler, child("point", -3.25, -0.37, 1.53)),
                  FadeIn(dog_tag), run_time=1.31)
        self.at("revise them with")
        sheep_toy = sheep(2.21, -0.91)
        self.play(FadeIn(sheep_toy, shift=LEFT * 0.52), run_time=1.22)
        self.at("might call a")
        self.play(sheep_toy.animate.shift(LEFT * 0.89),
                  dog_toy.animate.shift(LEFT * 0.29 + UP * 0.26),
                  dog_tag.animate.set_x(0.18), run_time=1.43)
        self.at("tell them apart")
        sheep_tag = toy_tag("Sheep", 2.71)
        self.play(sheep_toy.animate.shift(RIGHT * 1.39),
                  dog_tag.animate.set_x(-0.85), run_time=0.92)
        self.play(FadeIn(sheep_tag), run_time=0.45)
        self.at("piaget called these")
        self.play(FadeOut(dog_tag), FadeOut(sheep_tag), run_time=0.65)
        self.at("framework schemas")
        self.play(FadeIn(toy_tag("Schemas", 0.93)), run_time=0.62)
        self.finish()


class S11WhatTheTestShows(SpokenScene):
    def construct(self):
        infant, board = test_child(), observer_beside_toys()
        toy = rattle(TOY_X, TOY_Y, 1, -0.75)
        cover = cloth()
        self.add(room(), infant, board, toy, cover)
        # The cloth is solid from the first frame, including during the question.
        self.at("hidden rattle")
        self.play(Transform(infant, test_child("lean", gaze=0.045)), run_time=1.45)
        self.at("object permanence", lead=0.65)
        outline = hidden_rattle_outline()
        concept = toy_tag("Object permanence", 0, y=2.04)
        self.play(FadeIn(concept), FadeIn(outline), cover[0].animate.set_fill("#D6BC9B"),
                  run_time=0.62)
        self.wait(0.50)
        self.play(FadeOut(outline), cover[0].animate.set_fill("#FFF2D9"), run_time=0.55)
        self.at("reaching takes two")
        self.play(FadeOut(concept),
                  Transform(infant, test_child("lean", gaze=0.055, x=-0.12, reach=(1.75, -1.14))),
                  run_time=1.46)
        self.at("lift the cloth")
        self.play(Transform(cover, cloth(lifted=True)),
                  Transform(infant, test_child("turn", gaze=0.055, x=-0.12, reach=(1.01, -0.48))),
                  run_time=0.77)
        self.at("then grab the")
        self.play(Transform(infant, test_child("lean", gaze=0.055, x=-0.12, reach=(2.37, -1.92))),
                  run_time=0.50)
        self.play(Transform(infant, test_child("turn", gaze=0.055, x=-0.12, reach=(1.77, -1.39))),
                  toy.animate.shift(point(-0.60, 0.53)), run_time=0.70)
        self.at("a baby who cannot", lead=0.35)
        self.play(Transform(infant, test_child("turn", gaze=0.11)), Transform(cover, cloth()),
                  toy.animate.shift(point(0.60, -0.53)), run_time=0.80)
        self.at("cannot do both", lead=0.10)
        gaze_line = DashedLine(point(0.92, -0.75), point(2.17, -1.12), dash_length=0.13,
                               color="#9B6B23", stroke_width=4)
        self.play(Transform(infant, test_child("lean", gaze=0.11)), Create(gaze_line),
                  run_time=0.54)
        self.at("may still know")
        self.play(FadeIn(outline), run_time=0.45)
        self.at("a looking test")
        panel = looking_panel(False)
        self.play(FadeOut(VGroup(toy, cover, outline), shift=RIGHT * 0.67),
                  FadeOut(gaze_line), FadeIn(panel), run_time=0.74)
        self.play(Transform(panel, looking_panel(True)), run_time=1.05)
        self.at("times how long")
        watch, hand, pivot = timer(board.get_center())
        infant_looking = test_child("turn", gaze=0.058).scale(1.19, about_point=point(-0.72, -2.1))
        self.play(Transform(infant, infant_looking), FadeIn(watch), run_time=0.77)
        self.at("the baby watches")
        self.play(Rotate(hand, -1.73, about_point=pivot, rate_func=linear), run_time=2.05)
        self.at("each task shows")
        self.play(Transform(infant, test_child("turn", gaze=0.058)), run_time=0.96)
        self.finish()


class S12End(EndCard):
    LINE = "The method we choose shapes what we learn about development."
