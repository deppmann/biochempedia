"""Steady Breath, Steady Hand — a carried body-and-tabletop schematic.

Colour map: BLUE lungs and breaths, RED heart and vessels, GOLD brain and
nerves, TEAL and ORANGE tracing markers, GREEN tape, GREY lane boundaries.
The paper lanes use the lesson's dimensions. Traces and timer sweeps are
schematic demonstrations. The observation chart leaves all results open.
"""

from bp_parts import *
from bp_style import EndCard

SLATE = "#25394B"
DESK = "#32485A"
FLOOR = "#304658"
CLOTH = "#596F86"
LIMB = "#8EA5B9"
SKIN = "#D1A687"
SKIN_LIGHT = "#F1C9A6"
PAPER = "#F4F5F3"
PAPER_INK = "#334358"
ORANGE_MARKER = "#F0A360"
DEEP_RED = "#B5444A"
PREDICTION = "Chest only, or wrist too?"
BODY_AT = (-3.68, -0.01, 0)
PAPER_AT = (2.04, -0.22, 0)
PAPER_DETAIL_AT = (2.46, -0.35, 0)


def point(x, y):
    return np.array([x, y, 0.0])


def path(coords, colour, width=3, smooth=True):
    line = VMobject(stroke_color=colour, stroke_width=width)
    points = [point(*p) for p in coords]
    if smooth:
        line.set_points_smoothly(points)
    else:
        line.set_points_as_corners(points)
    line.set_cap_style(CapStyleType.ROUND)
    line.joint_type = LineJointType.ROUND
    return line


def shape(coords, fill, outline=None, width=1.8, smooth=True):
    outline_path = path([*coords, coords[0]], outline or fill, width if outline else 0, smooth)
    return outline_path.set_fill(fill, 1)


def tile(width, height, centre, fill, outline=None, radius=0.24):
    return RoundedRectangle(width=width, height=height, corner_radius=radius,
                            fill_color=fill, fill_opacity=1,
                            stroke_width=2 if outline else 0,
                            stroke_color=outline or fill).move_to(centre)


def label(words, x, y, colour=TEXT, size=32):
    return T(words, size, colour, weight=SEMIBOLD).move_to(point(x, y))


def schematic_tag():
    return scope_tag(size=28).shift(DOWN * 0.18)


def lungs():
    left = shape([(-0.10, 0.43), (-0.35, 0.44), (-0.59, 0.07), (-0.62, -0.33),
                  (-0.48, -0.45), (-0.12, -0.34), (-0.11, -0.05)], "#24788F", BLUE)
    right = left.copy().flip(axis=UP, about_point=ORIGIN)
    airways = VGroup(path([(0, 0.70), (0, 0.18), (-0.35, -0.06)], BLUE, 3),
                     path([(0, 0.18), (0.35, -0.06)], BLUE, 3))
    return VGroup(left, right, airways)


def heart():
    return shape([(0, 0.19), (-0.23, 0.29), (-0.34, 0.09), (-0.20, -0.18),
                  (0.04, -0.32), (0.31, -0.10), (0.35, 0.14), (0.18, 0.29)], RED, "#FFD0C9", 1.6)


def brain():
    outer = shape([(-0.3, 0), (-0.27, 0.17), (-0.09, 0.24), (0.09, 0.24),
                   (0.28, 0.15), (0.31, 0), (0.16, -0.15), (-0.11, -0.17)], GOLD, "#FFE39E")
    folds = VGroup(path([(-0.18, 0.03), (-0.10, 0.13), (0, 0.04), (-0.03, -0.08)], "#8B601E", 2),
                   path([(0.06, 0.13), (0.18, 0.08), (0.12, -0.03), (0.22, -0.05)], "#8B601E", 2))
    return VGroup(outer, folds)


def head():
    outline = shape([(-0.43, 1.79), (-0.49, 2.12), (-0.27, 2.46), (0.14, 2.50),
                     (0.43, 2.23), (0.47, 1.98), (0.40, 1.68), (0.20, 1.50),
                     (-0.17, 1.53)], SKIN, "#E8B998", 2.2)
    hair = shape([(-0.49, 1.93), (-0.49, 2.26), (-0.27, 2.53), (0.15, 2.55),
                  (0.42, 2.38), (0.45, 2.18), (0.28, 2.28), (-0.07, 2.27),
                  (-0.31, 2.16)], PAPER_INK)
    features = VGroup(Dot(point(-0.15, 1.89), 0.034, color=PAPER_INK),
                      Dot(point(0.24, 1.89), 0.034, color=PAPER_INK),
                      path([(-0.06, 1.71), (0.06, 1.68), (0.18, 1.72)], "#785550", 1.6))
    return VGroup(outline, hair, features)


def shirt():
    collar = tile(0.43, 0.47, point(0, 1.47), SKIN, radius=0.13)
    torso = shape([(-0.26, 1.45), (-0.72, 1.28), (-0.87, 0.95), (-0.73, 0.68),
                   (-0.55, 0.51), (-0.55, -0.59), (-0.43, -0.91), (0.46, -0.91),
                   (0.58, -0.64), (0.59, 0.50), (0.80, 0.75), (0.81, 1.04),
                   (0.62, 1.32), (0.24, 1.45), (0, 1.32)], CLOTH, "#9EB5C9", 2.5)
    return VGroup(collar, torso)


def legs(phase=0, stride=0, seated=False, colour=LIMB):
    group = VGroup()
    for side in (-1, 1):
        lift = max(0, side * np.sin(phase)) * stride
        hip = (side * 0.30, -0.77)
        if seated:
            knee = (0.69 + side * 0.19, -1.05)
            foot = (0.72 + side * 0.21, -2.07)
        else:
            knee = (side * 0.39 + lift * 0.71, -1.58 + lift * 0.63)
            foot = (side * 0.43 + lift * 0.30, -2.52 + lift * 0.98)
        leg = shape([(hip[0] - 0.23, hip[1]), (knee[0] - 0.22, knee[1] + 0.02),
                     (foot[0] - 0.17, foot[1]), (foot[0] + 0.18, foot[1]),
                     (knee[0] + 0.25, knee[1] - 0.04), (hip[0] + 0.26, hip[1])],
                    colour, "#B9CCDD", 1.5, smooth=False)
        shoe = tile(0.53, 0.19, point(foot[0] + 0.09, foot[1] - 0.035), "#DAE8F2", radius=0.07)
        group.add(leg, shoe)
    return group


def child(at=BODY_AT, scale=1, seated=False, reach=False):
    """The room's recurring full-body figure, with locations for the three clues."""
    body_at = np.array(at) + (DOWN * 0.43 * scale if seated else ORIGIN)
    arm_left = path([(-0.65, 1.09), (-1.05, 0.36), (-1.18, -0.29)], LIMB, 17)
    right_end = (1.60, 0.81) if reach else (1.10, -0.28 if not seated else -0.74)
    elbow = (1.03, 0.55) if reach else (0.97, 0.37)
    arm_right = path([(0.64, 1.08), elbow, right_end], LIMB, 17)
    hands = VGroup(Dot(point(-1.18, -0.29), 0.13, color=SKIN),
                   Dot(point(*right_end), 0.14, color=SKIN))
    lower = legs(seated=seated)
    body_shell = VGroup(lower, arm_left, arm_right, hands, shirt(), head())
    lung = lungs().scale(0.70).move_to(point(-0.15, 0.77))
    beat = heart().scale(0.64).move_to(point(0.22, 0.52))
    mind = brain().scale(0.76).move_to(point(0, 2.13))
    if seated:
        right_leg_vessel = [(0.20, 0.53), (0.10, -0.27), (0.32, -0.83),
                            (0.85, -1.05), (0.90, -1.24), (0.93, -1.76)]
        left_leg_vessel = [(0.10, -0.40), (-0.24, -0.86), (0.47, -1.08),
                           (0.49, -1.27), (0.48, -1.77)]
        leg_nerve = [(-0.04, 1.44), (-0.06, 0.41), (-0.14, -0.63), (-0.17, -0.81),
                     (0.53, -1.02), (0.59, -1.20), (0.56, -1.77)]
    else:
        right_leg_vessel = [(0.20, 0.53), (0.10, -0.27), (0.10, -0.62), (0.34, -1.44)]
        left_leg_vessel = [(0.10, -0.40), (-0.24, -0.82), (-0.33, -1.49)]
        leg_nerve = [(-0.04, 1.44), (-0.06, 0.41), (-0.14, -0.63), (-0.35, -1.66)]
    vessels = VGroup(path([(0.22, 0.52), (0.51, 0.84), (0.94, elbow[1]), right_end], RED, 2.7),
                     path([(0.21, 0.52), (-0.37, 0.67), (-0.92, 0.38), (-1.13, -0.17)], RED, 2.7),
                     path(right_leg_vessel, RED, 2.7), path(left_leg_vessel, RED, 2.7))
    routes = VGroup(path([(0, 2.12), (-0.04, 1.44), (-0.34, 1.13), (-0.45, 0.85)], GOLD, 2.5),
                    path([(0, 2.12), (0.07, 1.47), (0.29, 1.10), (0.34, 0.58)], GOLD, 2.5),
                    path([(0, 2.12), (0.19, 1.52), (0.76, 1.03), elbow, right_end], GOLD, 2.5),
                    path([(-0.04, 1.44), (-0.51, 1.32), (-1.06, 0.30), (-1.16, -0.23)], GOLD, 2.0),
                    path(leg_nerve, GOLD, 2.0))
    routes.set_stroke(opacity=0.76)
    figure = VGroup(body_shell, vessels, routes, lung, beat, mind)
    figure.scale(scale, about_point=ORIGIN).shift(body_at)
    figure.lower, figure.place, figure.body_scale = lower, body_at, scale
    figure.lung, figure.heart, figure.brain = lung, beat, mind
    figure.vessels, figure.routes = vessels, routes
    figure.hand_at = body_at + point(*right_end) * scale
    return figure


def chair():
    return VGroup(path([(-4.42, -0.20), (-4.42, -1.48), (-3.12, -1.48)], GREY, 10, smooth=False),
                  path([(-4.37, -1.47), (-4.58, -2.65)], GREY, 6),
                  path([(-3.30, -1.47), (-3.13, -2.65)], GREY, 6))


def room():
    wall = tile(6.07, 5.82, point(-3.55, -0.17), SLATE)
    floor = tile(5.86, 0.43, point(-3.55, -2.78), FLOOR, radius=0.15)
    return VGroup(wall, floor)


def marker(tip, colour=TEAL, angle=-0.62, length=1.15, trim=PAPER_INK):
    end = point(0, length)
    barrel = path([(0, 0.16), (0, length - 0.09)], colour, 12, smooth=False)
    band = path([(0, length - 0.22), (0, length - 0.08)], trim, 12, smooth=False)
    nib = shape([(0, 0), (-0.063, 0.15), (0.063, 0.15)], trim, smooth=False)
    cap = Dot(end + DOWN * 0.08, 0.070, color=colour)
    return VGroup(barrel, band, nib, cap).rotate(angle, about_point=ORIGIN).shift(tip)


def tapes(sheet, width=0.52):
    return VGroup(*[
        tile(width, 0.23, sheet.get_center() + point(sx * (sheet.width / 2 - 0.23),
                                                       sy * (sheet.height / 2 - 0.06)),
             GREEN, radius=0.045).rotate(sx * sy * 0.31)
        for sy in (1, -1) for sx in (-1, 1)
    ])


def paper(detail=False, wide=False, headings=False, marks=None, blank=False, taped=True):
    """The same sheet in the room and at the tabletop. Lane ratio is 15 cm to 1.5 or 2.5 cm."""
    at = np.array(PAPER_DETAIL_AT if detail else PAPER_AT)
    width, height = (7.50, 5.34) if detail else (3.76, 4.83)
    page = tile(width, height, at, PAPER, radius=0.16)
    shadow = tile(width, height, at + point(0.09, -0.10), "#1B2C3A", radius=0.16)
    lane_h = 3.56 if detail else 3.46
    lane_w = lane_h * (2.5 if wide else 1.5) / 15
    pitch = 1.66 if detail else 0.76
    count = 3 if wide else 4
    y = at[1] - 0.07
    lane_centres = [point(at[0] + (i - (count - 1) / 2) * pitch + (0.34 if detail else 0), y)
                    for i in range(count)]
    lanes = VGroup(*[
        tile(lane_w, lane_h, p, "#E3E8EB", GREY, 0.012) for p in lane_centres
    ])
    headings_group = VGroup(*[label(f"Round {i}", p[0], y + lane_h / 2 + 0.39, PAPER_INK, 28)
                             for i, p in enumerate(lane_centres, 1)]) if headings else VGroup()
    paper_marks = VGroup(*[label(marks, p[0], y + 0.05, PAPER_INK, 30)
                          for p in lane_centres]) if marks else VGroup()
    tape_group = tapes(page, 0.64 if detail else 0.47)
    sheet = VGroup(shadow, page)
    if not blank:
        sheet.add(lanes, headings_group, paper_marks)
    if taped:
        sheet.add(tape_group)
    sheet.page, sheet.lanes, sheet.headings, sheet.tapes = page, lanes, headings_group, tape_group
    sheet.marks = paper_marks
    return sheet


def tabletop():
    return tile(7.02, 5.82, point(3.02, -0.17), DESK)


def focus_ring(target, colour=GOLD, pad=0.2):
    return Ellipse(width=target.width + pad, height=target.height + pad,
                   stroke_color=colour, stroke_width=3.5).move_to(target)


def tint_focus(centre, colour, width, height):
    return Ellipse(width=width, height=height, stroke_width=2.6, stroke_color=colour,
                   fill_color=colour, fill_opacity=0.27).move_to(centre)


def flex(mob, amount=0.12, cycles=1, duration=1.3):
    rest = mob.copy()
    return UpdateFromAlphaFunc(mob, lambda obj, a: obj.become(rest.copy().scale(
        1 + amount * np.sin(PI * cycles * a) ** 2)), run_time=duration, rate_func=linear)


def march(figure, seconds, stride=0.7, steps=6, colour=LIMB):
    def step(mob, a):
        mob.become(legs(a * steps * PI, stride, colour=colour)
                   .scale(figure.body_scale, about_point=ORIGIN).shift(figure.place))
    return UpdateFromAlphaFunc(figure.lower, step, run_time=seconds, rate_func=linear)


def chest_palm(centre, angle=-0.67, scale=1):
    """Flat palm, four fingers and an angled thumb, outlined for silhouette legibility."""
    hand = shape([(-0.26, -0.44), (-0.39, -0.15), (-0.52, 0.02), (-0.49, 0.14),
                  (-0.36, 0.15), (-0.22, 0.02), (-0.23, 0.41), (-0.14, 0.48),
                  (-0.06, 0.44), (-0.03, 0.56), (0.06, 0.57), (0.12, 0.46),
                  (0.20, 0.49), (0.27, 0.40), (0.30, 0.31), (0.38, 0.32),
                  (0.44, 0.19), (0.38, -0.13), (0.28, -0.42)], SKIN_LIGHT, "#936D61", 2.2,
                 smooth=False)
    details = VGroup(path([(-0.08, 0.36), (-0.08, 0.16)], "#A67E69", 1.4),
                     path([(0.09, 0.40), (0.10, 0.18)], "#A67E69", 1.4),
                     path([(0.25, 0.33), (0.25, 0.16)], "#A67E69", 1.4))
    return VGroup(hand, details).scale(scale, about_point=ORIGIN).rotate(angle, about_point=ORIGIN).shift(centre)


def wrist_fingers():
    fingers = shape([(3.78, 1.31), (4.38, 1.27), (4.67, 0.96), (4.57, 0.67),
                     (4.16, 0.40), (3.99, -0.07), (3.87, -0.31), (3.72, -0.28),
                     (3.67, -0.13), (3.74, 0.24), (3.53, -0.29), (3.39, -0.31),
                     (3.30, -0.23), (3.37, 0.12), (3.54, 0.78)], SKIN_LIGHT, "#916E64", smooth=False)
    return VGroup(fingers, path([(3.73, 0.22), (3.87, 0.51), (4.16, 0.69)], "#A67E69", 2))


def pulse_view():
    """Fixed chest-to-wrist shot, rebuilt unchanged for the prediction, hold, and reveal."""
    plate = tile(13, 6.11, point(0, -0.12), SLATE)
    base = VGroup(shirt(), head()).scale(1.27, about_point=ORIGIN).shift(point(-3.69, -0.70))
    forearm = shape([(-2.87, 0.75), (-2.22, 0.40), (-1.66, -0.20), (-0.57, -0.22),
                     (1.15, -0.11), (3.13, -0.11), (3.93, 0.10), (4.15, 0.27),
                     (4.45, 0.25), (4.36, -0.10), (5.04, -0.18), (5.34, -0.42),
                     (5.03, -0.78), (4.20, -0.84), (3.44, -0.70), (1.15, -0.93),
                     (-0.68, -1.11), (-1.89, -1.13), (-2.65, -0.64), (-3.12, -0.02)],
                    SKIN, "#E0BA9D", 2.4)
    blood = path([(-3.39, 0.01), (-2.62, 0.36), (-1.70, -0.53), (-0.47, -0.64),
                  (1.42, -0.48), (3.62, -0.38)], DEEP_RED, 24)
    beats = heart().scale(1.30).move_to(point(-3.27, 0.07))
    palm = chest_palm(point(-3.88, -0.18), scale=1.09)
    fingertips = wrist_fingers()
    left_chest = label("left chest", -3.78, -2.30, RED)
    inner_wrist = label("inner wrist", 3.62, -1.42, TEXT)
    badge = boxed_label("?", GOLD, 34, pad=0.16, fill_opacity=0.12).move_to(point(4.96, 0.76))
    picture = VGroup(plate, forearm, base, beats)
    picture.heart, picture.blood, picture.palm = beats, blood, palm
    picture.fingertips, picture.badge = fingertips, badge
    picture.left_chest, picture.inner_wrist = left_chest, inner_wrist
    return picture


def chest_highlight(view, seconds, cycles):
    lit = Ellipse(width=2.56, height=2.05, color=RED, stroke_width=0,
                  fill_color="#FFA49C", fill_opacity=0).move_to(view.heart).set_z_index(1)

    def follow(mob, a):
        amplitude = np.sin(a * PI * cycles) ** 2
        mob.set_fill(opacity=0.62 * amplitude)
    return lit, UpdateFromAlphaFunc(lit, follow, run_time=seconds, rate_func=linear)


def crossed_checks():
    thumb = shape([(-0.29, -0.31), (-0.35, 0), (-0.16, 0.10),
                   (-0.11, 0.39), (0.02, 0.47), (0.11, 0.40), (0.12, 0.13),
                   (0.33, 0.12), (0.41, 0), (0.34, -0.33)], SKIN_LIGHT, smooth=False)
    profile = shape([(-0.25, -0.37), (-0.23, -0.06), (-0.28, 0.12), (-0.18, 0.36),
                     (0.13, 0.42), (0.27, 0.14), (0.37, 0.02), (0.23, -0.02),
                     (0.23, -0.18), (0.06, -0.21), (0.07, -0.38)], SKIN_LIGHT, smooth=False)
    icons = VGroup()
    for i, item in enumerate((thumb, profile)):
        at = point(-0.57 + 1.28 * i, -1.98)
        item.scale(0.78).move_to(at)
        sign = Circle(radius=0.50, stroke_color=RED, stroke_width=4.5).move_to(at)
        slash = Line(at + point(-0.35, -0.35), at + point(0.35, 0.35), color=RED, stroke_width=4.5)
        icons.add(VGroup(item, sign, slash))
    return icons


def ruler(x):
    board = tile(0.39, 4.0, point(x, -0.41), "#EFD5A3", "#AB8C5E", 0.04)
    marks = VGroup(*[Line(point(x + 0.185, -2.23 + i * 0.26),
                           point(x + (0.01 if i % 5 == 0 else 0.10), -2.23 + i * 0.26),
                           color=PAPER_INK, stroke_width=1.2) for i in range(15)])
    return VGroup(board, marks)


def dimension(start, end, tick=0.11):
    a, b = np.array(start), np.array(end)
    perp = np.cross(OUT, normalize(b - a)) * tick
    return VGroup(Line(a, b, color=PAPER_INK, stroke_width=2.3),
                  Line(a - perp, a + perp, color=PAPER_INK, stroke_width=2.3),
                  Line(b - perp, b + perp, color=PAPER_INK, stroke_width=2.3))


def lifted_marker(tip):
    """Side view of an unsupported elbow and wrist, grasping the marker above the paper."""
    arm = shape([(-2.08, 0.37), (-1.70, 0.82), (-0.89, 0.79), (-0.34, 0.68),
                 (0.06, 0.74), (0.44, 0.53), (0.57, 0.22), (0.47, 0.09),
                 (0.30, 0.19), (0.17, 0.39), (-0.18, 0.40), (-0.86, 0.44),
                 (-1.55, 0.42), (-1.90, 0.17)], SKIN_LIGHT, "#A77C6B", 2.1,
                smooth=False)
    sleeve = shape([(-2.17, 0.30), (-1.85, 0.77), (-1.52, 0.79), (-1.49, 0.42),
                    (-1.72, 0.36), (-1.96, 0.10)], CLOTH, LIMB, smooth=False)
    pen = marker(ORIGIN, angle=-0.68, length=0.91)
    grip = path([(0.03, 0.58), (0.24, 0.47), (0.41, 0.30)], SKIN_LIGHT, 7)
    hand = VGroup(arm, sleeve, pen, grip).shift(tip)
    return hand


def floor_items():
    toy = tile(0.49, 0.45, point(-5.44, -2.46), ORANGE_MARKER, radius=0.10).rotate(0.19)
    ball = Circle(radius=0.20, stroke_width=2.1, stroke_color=BLUE,
                  fill_color="#397D96", fill_opacity=1).move_to(point(-1.83, -2.49))
    return toy, ball


def observation_chart(marks="?", detail=False):
    """Four observations per round. The close-up replaces icons with column names."""
    if detail:
        x, y, w, h = -2.63, -0.22, 7.53, 4.83
        widths = (2.18, 1.55, 1.85, 1.60)
        names = ("Heartbeats", "Breaths", "Line look", "Border\ntouches")
    else:
        x, y, w, h = 5.13, -0.22, 2.38, 4.83
        widths = (0.48,) * 4
    edges = x + np.cumsum([0, *widths]) - sum(widths) / 2
    columns = (edges[:-1] + edges[1:]) / 2
    page = tile(w, h, point(x, y), PAPER, radius=0.16)
    shadow = tile(w, h, point(x + 0.07, y - 0.10), "#1B2C3A", radius=0.16)
    if detail:
        heads = VGroup(*[label(name, cx, 1.51, PAPER_INK, 28)
                         for name, cx in zip(names, columns)])
    else:
        hit = VGroup(Line(UP * 0.17, DOWN * 0.17, color=PAPER_INK, stroke_width=2),
                     Dot(radius=0.065, color=DEEP_RED)).move_to(point(columns[3], 1.51))
        heads = VGroup(heart().scale(0.43).move_to(point(columns[0], 1.51)),
                       lungs().scale(0.28).move_to(point(columns[1], 1.51)),
                       marker(point(columns[2] - 0.10, 1.35), length=0.39), hit)
    row_edges = (1.08, 0.30, -0.48, -1.26, -2.04)
    grid = VGroup(*[Line(point(edges[0], a), point(edges[-1], a), color=GREY, stroke_width=1.3)
                    for a in row_edges],
                  *[Line(point(a, 1.08), point(a, -2.04), color=GREY, stroke_width=1.3)
                    for a in edges[1:-1]])
    rows = VGroup(*[VGroup(*[label(marks, cx, (top + bottom) / 2, PAPER_INK, 28)
                             for cx in columns])
                    for top, bottom in zip(row_edges, row_edges[1:])])
    chart = VGroup(shadow, page, heads, grid, rows)
    chart.rows = rows
    chart.grid = grid
    chart.heads = heads
    return chart


def room_world(seated=False, reach=False, lane_marks=None, with_chair=False):
    """The body, paper and chart return to these landmarks after a close-up."""
    figure = child(seated=seated, reach=reach)
    sheet = paper(marks=lane_marks)
    chart = observation_chart()
    wall, desk = room(), tabletop()
    seat = chair() if with_chair else VGroup()
    world = VGroup(wall, desk, seat, sheet, chart, figure)
    world.figure, world.sheet, world.chart = figure, sheet, chart
    world.wall, world.desk, world.seat = wall, desk, seat
    return world


def lane_marker(sheet, index=0, length=0.80):
    color = ORANGE_MARKER if index == 1 else TEAL
    return marker(sheet.lanes[index].get_top() + point(0, -0.29), color, length=length)


def lane_outline(sheet, index, color=None):
    return SurroundingRectangle(sheet.lanes[index], buff=0.07,
                                color=color or (ORANGE_MARKER if index == 1 else TEAL),
                                stroke_width=4, corner_radius=0.05)


def signals(routes, seconds, color=GOLD, packets=2):
    """A timed series of messages or flow pulses on the illustrated pathways."""
    dots = VGroup(*[VGroup(Dot(radius=0.22, color=color), Dot(radius=0.09, color=color))
                    for _ in range(len(routes) * packets)]).set_z_index(4)

    def advance(group, alpha):
        for i, route in enumerate(routes):
            for j in range(packets):
                position = (alpha * packets - j / packets - i * 0.07) % 1
                strength = min(1, 11 * position, 11 * (1 - position))
                pair = group[i * packets + j].move_to(route.point_from_proportion(position))
                pair[0].set_opacity(0.52 * strength)
                pair[1].set_opacity(strength)

    advance(dots, 0)
    return dots, UpdateFromAlphaFunc(dots, advance, run_time=seconds, rate_func=linear)


def link_signals(scene, figure, pen, seconds):
    x, y = figure.hand_at[:2]
    end = pen.get_center()
    hand_route = path([(x, y), (-1.45, 1.37), (-0.57, 1.51), (end[0], end[1])], GOLD, 3)
    connector = DashedVMobject(hand_route, num_dashes=11, dashed_ratio=0.56)
    dots, send = signals([*figure.routes[:3], hand_route], seconds, packets=3)
    scene.add(dots)
    chest = tint_focus(figure.lung.get_center(), BLUE, 2.43, 1.88)
    chest.set_fill(opacity=0.36)
    scene.play(send, Create(connector, run_time=seconds * 0.30),
               Succession(FadeIn(chest, run_time=seconds * 0.21),
                          FadeOut(chest, run_time=seconds * 0.34)),
               flex(figure.lung, 0.32, 2, seconds), flex(figure.heart, 0.41, 4, seconds),
               pen.animate(run_time=seconds, rate_func=there_and_back).shift(DOWN * 0.17))
    scene.remove(dots)
    return connector


def prediction_card():
    return question_card(PREDICTION, y=3.37, size=43, color=TEXT).shift(RIGHT * 0.5)


def wrist_focus(view):
    return tint_focus(view.blood.get_end() + UP * 0.46, GOLD, 2.17, 1.97
                      ).set_fill(opacity=0.44).set_z_index(1)


def pulse_picture(complete=False, question=False):
    view = pulse_view()
    view.heart.set_z_index(2)
    view.palm.set_z_index(3)
    view.fingertips.set_z_index(3)
    view.blood.set_z_index(1)
    if complete:
        view.add(view.blood, view.palm, view.fingertips, view.left_chest, view.inner_wrist)
    if question:
        view.add(view.badge)
    return view


def pulse_arrivals(scene, view, seconds, beats):
    """A heartbeat launches a pressure wave that reaches the fingertips."""
    rest = view.heart.copy()
    ring = Circle(radius=0.59, stroke_color="#FFAEA4", stroke_width=8,
                  fill_color=RED, fill_opacity=0.36).set_z_index(3)
    tap = Circle(radius=0.24, stroke_color=TEXT, stroke_width=5).set_z_index(4)
    band = view.blood.copy().set_stroke("#FFC5A9", width=26).set_z_index(3)
    waves = VGroup(band, ring, tap)

    def send(group, alpha):
        tick = (alpha * beats) % 1
        position = np.clip((tick - 0.13) / 0.70, 0, 1)
        amplitude = np.sin(PI * position) ** 0.5
        band.pointwise_become_partial(view.blood, 0, position)
        band.set_stroke(opacity=1 - np.clip((tick - 0.84) / 0.16, 0, 1))
        ring.move_to(view.blood.point_from_proportion(position)).set_stroke(opacity=amplitude)
        ring.set_fill(opacity=amplitude * 0.52)
        tap.move_to(view.blood.get_end()).set_stroke(
            opacity=np.sin(PI * np.clip((tick - 0.77) / 0.23, 0, 1)))

    def pump(obj, alpha):
        tick = (alpha * beats) % 1
        contraction = np.sin(PI * np.clip(tick / 0.32, 0, 1)) ** 2
        obj.become(rest.copy().scale(1 - 0.25 * contraction))

    send(waves, 0)
    scene.add(waves)
    scene.play(UpdateFromAlphaFunc(waves, send), UpdateFromAlphaFunc(view.heart, pump),
               run_time=seconds, rate_func=linear)
    scene.remove(waves)


def change_pose(scene, figure, seated, seconds):
    target = child(seated=seated)
    scene.play(Transform(figure, target), run_time=seconds)
    scene.remove(figure)
    scene.add(target)
    return target


def breath_ring(figure):
    return Ellipse(width=1.89, height=1.43, stroke_color=BLUE, stroke_width=6,
                   fill_color=BLUE, fill_opacity=0.26).move_to(figure.lung)


class S00Hook(SpokenScene):
    def construct(self):
        world = room_world()
        figure = world.figure
        pen = lane_marker(world.sheet)
        question = question_card("What links these three clues?", y=3.36, size=42,
                                 color=TEXT).shift(RIGHT * 0.5)
        self.add(world, pen, question, schematic_tag())

        self.at("a child moves")
        self.play(march(figure, 1.97, steps=4))
        self.at("only the legs")
        self.play(march(figure, 2.67, steps=6, colour="#BED7EA"))

        self.at("yet lungs")
        halo = tint_focus(figure.lung.get_center(), BLUE, 2.43, 1.78).set_fill(opacity=0.48)
        self.play(FadeIn(halo), flex(figure.lung, 0.31, duration=0.63), run_time=0.63)
        self.at("heart and a")
        beat_halo = tint_focus(figure.heart.get_center(), RED, 2.22, 1.65).set_fill(opacity=0.48)
        self.play(FadeOut(halo), FadeIn(beat_halo), flex(figure.heart, 0.35, duration=0.54),
                  run_time=0.54)
        self.at("a tracing hand")
        pen_halo = tint_focus(pen.get_center(), TEAL, 1.52, 1.52).set_fill(opacity=0.56)
        self.play(FadeOut(beat_halo), FadeIn(pen_halo), run_time=0.55)
        self.play(pen.animate(rate_func=there_and_back).shift(DOWN * 0.32), run_time=1.30)
        self.play(FadeOut(pen_halo), run_time=0.30)

        self.at("how does one body")
        dots, send = signals(figure.routes[:3], 2.05, packets=1)
        self.add(dots)
        self.play(send)
        self.remove(dots)
        self.at("how can you compare")
        chart_focus = SurroundingRectangle(world.chart[1], buff=0.055, color=GOLD,
                                           stroke_width=4, corner_radius=0.17)
        self.play(Create(chart_focus), world.chart[1].animate.set_fill("#E6C77F"),
                  run_time=0.80)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Steady Breath, Steady Hand"
    TITLE = "Steady Breath, Steady Hand: Three Body Clues"

    def construct(self):
        world = room_world()
        figure = world.figure
        title = fit_text(self.TITLE, size=42, min_size=30, max_w=11.1, font=TITLE_FONT)
        title.move_to(point(-0.15, 3.35))
        self.add(world, lane_marker(world.sheet), title, schematic_tag())
        dots, send = signals([figure.routes[0], figure.routes[2]], self.narration_s, packets=1)
        self.add(dots)
        self.play(send, flex(figure.lung, 0.22, 1, self.narration_s),
                  flex(figure.heart, 0.32, 2, self.narration_s))
        self.remove(dots)


class S02BreathingAndHeart(SpokenScene):
    def construct(self):
        world = room_world()
        figure = world.figure
        pen = lane_marker(world.sheet)
        dim = tile(7.02, 5.82, point(3.02, -0.17), BG).set_fill(opacity=0.60)
        self.add(world, pen, schematic_tag())
        self.at("start inside the chest")
        self.play(FadeOut(world.chart.rows), run_time=0.36)
        self.play(FadeIn(dim), figure.animate.scale(1.14, about_point=np.array(BODY_AT)),
                  run_time=1.59)
        self.play(figure.routes.animate.set_stroke(opacity=0.30), run_time=0.55)
        mouth, outside = point(-3.61, 1.92), point(-6.10, 2.11)
        arrow_in = Arrow(outside, mouth, buff=0.12, color=BLUE, stroke_width=7)
        arrow_out = Arrow(mouth, outside, buff=0.12, color=BLUE, stroke_width=7)
        self.at("breathing muscles move")
        self.play(GrowArrow(arrow_in), figure.lung.animate.scale(1.39), run_time=1.18)
        self.play(FadeOut(arrow_in), run_time=0.24)
        self.play(GrowArrow(arrow_out), figure.lung.animate.scale(1 / 1.39), run_time=1.38)
        self.play(FadeOut(arrow_out), run_time=0.38)

        self.at("one belly or chest")
        palm = chest_palm(point(-3.61, -0.48), angle=-0.98, scale=0.78).set_z_index(3)
        self.play(FadeIn(palm, shift=UP * 0.16), run_time=0.65)
        self.at("rise and fall")
        text = label("1 breath: rise and fall", 2.55, 3.31, BLUE, 39)
        self.play(FadeIn(text, run_time=0.44), flex(figure.lung, 0.44, 1, 2.78),
                  palm.animate(run_time=2.78, rate_func=there_and_back).shift(UP * 0.31))
        self.at("meanwhile the heart")
        self.play(FadeOut(palm), FadeOut(text), figure.vessels.animate.set_stroke(width=5.0),
                  run_time=0.72)
        self.at("heart pumps blood")
        dots, send = signals(figure.vessels, 1.68, RED, packets=2)
        self.add(dots)
        self.play(send, flex(figure.heart, 0.40, 2, 1.68))
        self.remove(dots)
        self.at("blood vessels to")
        name = label("blood vessels", 2.55, 3.31, RED, 38)
        dots, send = signals(figure.vessels, 2.85, RED, packets=3)
        self.add(dots)
        self.play(send, FadeIn(name, run_time=0.43), flex(figure.heart, 0.38, 3, 2.85))
        self.remove(dots)
        self.finish()


class S03PredictPulse(SpokenScene):
    def construct(self):
        view = pulse_picture()
        self.add(view, schematic_tag())
        self.at("a flat hand")
        self.play(FadeIn(view.palm, shift=UP * 0.20), run_time=0.80)
        self.at("the left chest")
        glow, beat = chest_highlight(view, 2.93, 3)
        self.add(glow)
        self.play(beat, flex(view.heart, 0.35, 3, 2.93),
                  FadeIn(view.left_chest, run_time=0.44))
        self.remove(glow)
        self.at("your wrist is farther")
        self.play(Create(view.blood), run_time=2.25)
        self.at("can you count")
        self.play(FadeIn(prediction_card()), run_time=0.58)
        self.at("two light fingertips")
        self.play(FadeIn(view.fingertips, shift=DOWN * 0.36), run_time=0.98)
        self.at("inner wrist too")
        self.play(FadeIn(view.inner_wrist, run_time=0.42),
                  FadeIn(view.badge, shift=UP * 0.24, run_time=0.79))
        self.at("too", lead=0.18)
        self.play(FadeIn(wrist_focus(view), scale=0.43), run_time=1.40, rate_func=linear)
        self.finish()


class S04PredictPause(NarratedScene):
    def construct(self):
        view = pulse_picture(complete=True, question=True)
        self.add(view, prediction_card(), wrist_focus(view), schematic_tag())
        self.wait(self.narration_s, frozen_frame=True)


class S05RevealPulse(SpokenScene):
    def construct(self):
        view = pulse_picture(complete=True, question=True)
        question = prediction_card()
        focus = wrist_focus(view)
        self.add(view, question, focus, schematic_tag())

        self.at("ages 8 to 10")
        age = label("Ages 8 to 10", 3.68, 2.30, TEXT, 40)
        self.play(FadeOut(question), FadeOut(view.badge), FadeOut(focus),
                  run_time=0.19, rate_func=linear)
        self.play(FadeIn(age), run_time=0.46)
        glow, beat = chest_highlight(view, 1.75, 2)
        self.add(glow)
        self.play(beat, flex(view.heart, 0.31, 2, 1.75))
        self.remove(glow)

        self.at("each beat pushes blood")
        pulse_arrivals(self, view, 2.65, 2)
        self.at("called a pulse")
        pulse_word = label("pulse", -0.27, -1.58, RED, 38)
        self.play(FadeIn(pulse_word), run_time=0.37)
        pulse_arrivals(self, view, 2.50, 2)

        self.at("light index and middle")
        self.play(view.fingertips.animate(rate_func=there_and_back).shift(DOWN * 0.08), run_time=0.80)
        pulse_arrivals(self, view, 3.76, 3)
        self.at("lighten pressure")
        self.play(view.fingertips.animate.shift(UP * 0.12), FadeOut(pulse_word), run_time=0.71)
        self.at("use the left chest")
        glow, beat = chest_highlight(view, 2.03, 2)
        self.add(glow)
        self.play(beat, flex(view.heart, 0.36, 2, 2.03))
        self.remove(glow)
        self.at("no thumb or neck")
        caution = label("No thumb or neck", 0, 3.37, RED, 41)
        self.play(FadeOut(age), FadeIn(caution), FadeIn(crossed_checks()), run_time=0.86)
        self.finish()


class S06NervousSystem(SpokenScene):
    def construct(self):
        world = room_world(reach=True)
        figure = world.figure
        figure.routes.set_stroke(opacity=0.26)
        pen = lane_marker(world.sheet).set_z_index(3)
        self.add(world, pen, schematic_tag())
        self.at("what links those clues")
        halo = tint_focus(pen.get_center(), TEAL, 1.66, 1.82).set_fill(opacity=0.57)
        self.play(FadeIn(halo, scale=0.64), run_time=1.17)
        self.play(pen.animate(rate_func=there_and_back).shift(DOWN * 0.18), run_time=1.46)
        self.play(FadeOut(halo), run_time=0.40)

        self.at("the nervous system")
        brain_focus = tint_focus(figure.brain.get_center(), GOLD, 1.86, 1.52).set_fill(opacity=0.43)
        self.play(FadeIn(brain_focus), run_time=1.08)
        self.at("brain spinal cord")
        cord = path([(-3.69, 1.93), (-3.72, 1.25), (-3.74, 0.57),
                     (-3.78, -0.24), (-3.82, -0.68)], GOLD, 5).set_z_index(1)
        cord_name = label("spinal cord", -5.56, -0.60, GOLD, 28)
        cord_leader = Line(cord_name.get_right() + RIGHT * 0.08, point(-3.82, -0.58),
                           color=GOLD, stroke_width=2.5).set_z_index(1)
        self.play(Create(cord), run_time=0.69)
        self.play(FadeIn(cord_name), Create(cord_leader), run_time=0.53)
        self.at("nerves carrying messages")
        name = label("nervous system", -3.54, 3.32, GOLD, 38)
        self.play(figure.routes.animate.set_stroke(width=4.4, opacity=1), FadeOut(brain_focus),
                  run_time=0.55)
        dots, send = signals(figure.routes, 2.72, packets=2)
        self.add(dots)
        self.play(send, FadeIn(name, run_time=0.44))
        self.remove(dots)

        self.at("it adjusts breathing")
        dots, send = signals([figure.routes[0]], 1.16)
        lung_focus = tint_focus(figure.lung.get_center(), BLUE, 2.27, 1.78).set_fill(opacity=0.43)
        self.add(dots)
        self.play(send, FadeIn(lung_focus, run_time=0.46), flex(figure.lung, 0.42, 1, 1.16))
        self.remove(dots)
        self.at("heartbeats for activity")
        dots, send = signals([figure.routes[1]], 1.72)
        heart_focus = tint_focus(figure.heart.get_center(), RED, 2.13, 1.67).set_fill(opacity=0.49)
        self.add(dots)
        self.play(send, FadeOut(lung_focus, run_time=0.41), FadeIn(heart_focus, run_time=0.53),
                  flex(figure.heart, 0.43, 2, 1.72),
                  FadeOut(VGroup(cord_name, cord_leader), run_time=0.46))
        self.remove(dots)
        self.at("tells hand muscles")
        reach = path([tuple(figure.hand_at[:2]), (-1.42, 1.18), (-0.43, 1.31),
                      tuple(pen.get_center()[:2])], GOLD, 3)
        dots, send = signals([figure.routes[2], reach], 2.55, packets=2)
        self.add(dots)
        self.play(send, FadeOut(heart_focus, run_time=0.45),
                  pen.animate(run_time=2.55, rate_func=there_and_back).shift(DOWN * 0.29))
        self.remove(dots)

        self.at("breathing heartbeats and hands")
        link_signals(self, figure, pen, 4.42)
        self.finish()


def tabletop_closeup():
    return tile(9.0, 5.98, point(1.92, -0.20), DESK)


def tabletop_background(reach=True):
    """The room stays visible behind the enlarged tracing sheet."""
    body = child(reach=reach).scale(0.82).shift(LEFT * 0.98)
    shade = tile(6.07, 5.82, point(-3.55, -0.17), BG).set_fill(opacity=0.62)
    return VGroup(room(), body, shade, tabletop_closeup())


class S07SetupLanes(SpokenScene):
    def construct(self):
        world = room_world(reach=True)
        pen = lane_marker(world.sheet)
        self.add(world, pen, schematic_tag())
        sheet = world.sheet
        empty = paper(detail=True, blank=True, taped=False)
        plan = paper(detail=True, headings=True)
        detail = tabletop_background()

        self.at("to compare those clues")
        self.play(FadeOut(world.chart), FadeOut(sheet.lanes), FadeOut(sheet.tapes), FadeOut(pen),
                  run_time=0.44)
        sheet.remove(*sheet[2:])
        world.remove(sheet)
        self.add(detail[2], detail[3], sheet)
        self.play(FadeIn(detail[2]), FadeIn(detail[3]),
                  Transform(world.figure, detail[1]), Transform(sheet, empty),
                  run_time=1.39)

        self.at("draw four straight lanes")
        measure = ruler(plan.lanes[0].get_x() - 0.40)
        self.play(FadeIn(measure), run_time=0.26)
        for index, lane in enumerate(plan.lanes):
            if index:
                self.play(measure.animate.set_x(lane.get_x() - 0.40), run_time=0.23)
            self.play(Create(lane), run_time=0.49)
        self.play(FadeOut(measure), FadeIn(plan.headings), run_time=0.38)

        lane = plan.lanes[0]
        h = lane.get_y()
        x = lane.get_x()
        length = dimension(point(x - 0.44, lane.get_bottom()[1]),
                           point(x - 0.44, lane.get_top()[1]))
        length_text = label("15 cm\nlong", -1.91, h, TEXT, 28)
        width_y = lane.get_bottom()[1] - 0.20
        width = dimension(point(lane.get_left()[0], width_y),
                          point(lane.get_right()[0], width_y), tick=0.08)
        width_text = label("1.5 cm wide", x + 0.29, width_y - 0.38, PAPER_INK, 28)

        self.at("each lane 15")
        self.play(Create(length), lane.animate.set_fill("#A7C9D4"), run_time=0.94)
        self.play(FadeIn(length_text), run_time=0.43)
        self.at("and 1 .5 centimeters")
        self.play(Create(width), *[track.animate.set_fill("#AED1DD") for track in plan.lanes],
                  run_time=0.91)
        self.play(FadeIn(width_text), run_time=0.49)
        self.at("tape the paper flat")
        self.play(FadeOut(VGroup(length, length_text, width, width_text)),
                  *[track.animate.set_fill("#E3E8EB") for track in plan.lanes], run_time=0.38)
        self.play(LaggedStart(*[FadeIn(tab, shift=direction * 0.15) for tab, direction in
                               zip(plan.tapes, (DR, DL, UR, UL))], lag_ratio=0.56), run_time=1.65)

        self.at("for ages 5 to 7")
        young = paper(detail=True, wide=True, headings=True)
        age = label("Ages 5–7: three rounds", 2.54, 3.30, TEXT, 32)
        self.play(FadeOut(plan.headings), FadeIn(age), run_time=0.39)
        self.at("draw three lanes")
        self.play(Transform(plan.lanes, young.lanes), run_time=0.54)
        self.at("2 .5 centimeters wide", lead=0.42)
        young_width = label("2.5 cm wide", 2.80, -2.74, PAPER_INK, 28)
        self.play(FadeIn(young.headings), FadeIn(young_width), run_time=0.38)
        self.wait(1.50)
        self.play(FadeOut(young.headings), FadeOut(young_width), FadeOut(age), run_time=0.26)
        self.play(Transform(plan.lanes, paper(detail=True).lanes), run_time=0.46)
        self.play(FadeIn(plan.headings), run_time=0.28)
        self.finish()


class S08SameRoutine(SpokenScene):
    def construct(self):
        sheet = paper(detail=True, headings=True)
        backdrop = tabletop_background()
        self.add(backdrop, sheet, schematic_tag())
        progress = ValueTracker(0)
        center = point(-4.24, 0.39)

        self.at("repeat the same checks")
        clock_panel = tile(3.89, 4.29, point(-4.24, 0.16), SLATE, GREY, 0.20)
        clock = dial(progress, center, radius=1.53, color=TEAL, fmt="{:02.0f} s", scale=10, size=37)
        trace_outline = lane_outline(sheet, 0)
        self.play(FadeIn(clock_panel), FadeOut(backdrop[1]), run_time=0.58)
        self.play(FadeIn(clock), Create(trace_outline), run_time=1.02)

        self.at("with wrist and elbow lifted")
        lane = sheet.lanes[0]
        top = lane.get_top() + DOWN * 0.18
        bottom = lane.get_bottom() + UP * 0.17
        trace = Line(top, bottom, color="#187684", stroke_width=5.2).set_z_index(1)
        hand = lifted_marker(top).set_z_index(3)
        self.play(FadeOut(sheet.headings), lane.animate.set_fill("#D1E5E7"), run_time=0.35)
        sheet.remove(sheet.headings)
        self.play(FadeIn(hand, shift=DOWN * 0.37), run_time=0.91)

        self.at("your child traces")
        trace_label = label("10 s: trace", -4.24, 3.25, TEAL, 34)
        offset = hand.get_center() - top
        full_trace = trace.copy()

        def follow(obj, alpha):
            obj.move_to(full_trace.point_from_proportion(alpha) + offset)

        self.play(Create(trace, run_time=1.84, rate_func=linear),
                  UpdateFromAlphaFunc(hand, follow, run_time=1.84, rate_func=linear),
                  progress.animate(run_time=1.84, rate_func=linear).set_value(1),
                  FadeIn(trace_label, run_time=0.42))

        self.at("count heartbeats for 15")
        clock.clear_updaters(recursive=True)
        self.play(FadeOut(hand), FadeOut(clock), FadeOut(trace_outline), run_time=0.18)
        progress.set_value(0)
        clock = dial(progress, center, radius=1.53, color=RED, fmt="{:02.0f} s", scale=15, size=37)
        beats_label = label("15 s: heartbeats", -4.35, 3.25, RED, 34)
        beat = heart().scale(0.93).move_to(point(-4.24, -1.23))
        switch = tile(0.30, 0.47, point(-2.49, 1.55), TEXT, radius=0.09)
        adult = chest_palm(point(-2.37, 1.91), angle=2.72, scale=0.69).set_z_index(3)
        self.play(swap(trace_label, beats_label, 0.20), FadeIn(clock, run_time=0.20),
                  FadeIn(switch, run_time=0.20), FadeIn(beat, run_time=0.20),
                  FadeIn(adult, shift=UR * 0.26, run_time=0.20))
        self.play(adult.animate(run_time=0.32, rate_func=there_and_back).shift(DOWN * 0.17),
                  switch.animate(run_time=0.32, rate_func=there_and_back).set_fill(TEAL),
                  progress.animate(run_time=0.60, rate_func=linear).set_value(1),
                  flex(beat, 0.41, 2, 0.60))
        self.play(FadeOut(adult), FadeOut(switch), run_time=0.24)

        self.at("then breaths for 15")
        clock.clear_updaters(recursive=True)
        self.play(FadeOut(beat), FadeOut(clock), run_time=0.16)
        progress.set_value(0)
        clock = dial(progress, center, radius=1.53, color=BLUE, fmt="{:02.0f} s", scale=15, size=37)
        breaths_label = label("15 s: breaths", -4.24, 3.25, BLUE, 34)
        lung = lungs().scale(0.61).move_to(point(-4.24, -1.19))
        self.play(swap(beats_label, breaths_label, 0.20), FadeIn(clock, run_time=0.20),
                  FadeIn(lung, run_time=0.20))
        self.play(progress.animate(rate_func=linear).set_value(1), flex(lung, 0.32, 1, 0.90),
                  run_time=0.90)

        self.at("record both counts")
        chart = observation_chart("–", detail=True)
        carried_sheet = paper().shift(RIGHT * 1.08)
        small_lane = carried_sheet.lanes[0]
        small_trace = Line(small_lane.get_top() + DOWN * 0.18, small_lane.get_bottom() + UP * 0.17,
                           color="#187684", stroke_width=5.2).set_z_index(1)
        clock.clear_updaters(recursive=True)
        self.play(FadeOut(VGroup(clock, lung, breaths_label)), run_time=0.22)
        self.play(FadeOut(clock_panel), Transform(sheet, carried_sheet), Transform(trace, small_trace),
                  run_time=0.40)
        self.play(FadeIn(chart), run_time=0.48)
        self.at("the lines look")
        example = tile(0.88, 3.66, point(5.65, -0.24), PAPER, GREY, 0.06)
        touch = example.get_right() + UP * 0.29
        self.play(FadeIn(example), run_time=0.33)
        line = path([(5.53, 1.31), (5.57, 0.68), tuple(touch[:2]),
                     (5.59, -0.65), (5.63, -1.70)], "#187684", 5, smooth=False)
        self.at("edge hits")
        self.play(Create(line), run_time=0.67)
        self.at("called border touches")
        hit = Dot(touch, radius=0.11, color=DEEP_RED)
        border = place_label(T("border touch", 30, TEXT, weight=SEMIBOLD), example,
                             dirs=(UP,), buff=1.47).shift(LEFT * 1.03)
        self.play(FadeIn(hit, scale=0.6), FadeIn(border), run_time=0.43)
        self.wait(1.35)
        self.play(FadeOut(VGroup(example, line, hit, border)), run_time=0.42)
        self.finish()


class S09TheRounds(SpokenScene):
    def construct(self):
        world = room_world(lane_marks="?", with_chair=True)
        figure, sheet = world.figure, world.sheet
        world.remove(figure)
        self.add(world, figure, schematic_tag())

        self.at("change what comes before")
        first_outline = lane_outline(sheet, 0)
        pen = lane_marker(sheet)
        self.play(FadeIn(pen, shift=DOWN * 0.30), run_time=0.62)
        self.play(Create(first_outline), run_time=0.92)
        self.at("round one follows")
        figure = change_pose(self, figure, True, 1.24)
        round_1 = label("Round 1: quiet sitting", -3.50, 3.32, TEXT, 35)
        sit = label("1 min sit", 2.02, 3.32, TEAL, 34)
        self.play(FadeIn(round_1), FadeIn(sit), run_time=0.57)

        self.at("round two follows")
        second_outline = lane_outline(sheet, 1)
        round_2 = label("Round 2: brisk moving", -3.50, 3.32, TEXT, 35)
        move = label("30 s move", 2.02, 3.32, ORANGE_MARKER, 34)
        self.play(swap(round_1, round_2, 0.40), swap(sit, move, 0.40),
                  FadeOut(first_outline), Create(second_outline),
                  Transform(pen, lane_marker(sheet, 1)), run_time=0.51)
        figure = change_pose(self, figure, False, 0.62)
        self.play(march(figure, 2.77, stride=0.81, steps=7))

        self.at("round three adds")
        third_outline = lane_outline(sheet, 2)
        round_3 = label("Round 3: slow breaths", -3.50, 3.32, TEXT, 35)
        self.play(swap(round_2, round_3, 0.46), FadeOut(second_outline), Create(third_outline),
                  Transform(pen, lane_marker(sheet, 2)), run_time=0.54)
        self.play(march(figure, 0.75, stride=0.81, steps=2))
        self.at("seated minute")
        figure = change_pose(self, figure, True, 0.78)
        minute = label("1 min sit", 2.02, 3.32, TEAL, 34)
        ring = breath_ring(figure)
        self.play(FadeIn(ring, scale=0.67), swap(move, minute, 0.55), run_time=0.58)
        self.play(flex(figure.lung, 0.28, 1, 1.80),
                  ring.animate(run_time=1.80, rate_func=there_and_back).scale(1.63).set_fill(opacity=0.53))

        self.at("count to three in")
        breath_in = label("1, 2, 3 in", 2.02, 3.32, BLUE, 36)
        breath_out = label("1, 2, 3 out", 2.02, 3.32, BLUE, 36)
        self.play(swap(minute, breath_in, 0.42),
                  ring.animate(run_time=1.04).scale(1.50).set_fill(opacity=0.48),
                  figure.lung.animate(run_time=1.04).scale(1.21))
        self.at("three out like")
        self.play(swap(breath_in, breath_out, 0.42),
                  ring.animate(run_time=1.91).scale(1 / 1.50).set_fill(opacity=0.23),
                  figure.lung.animate(run_time=1.91).scale(1 / 1.21))
        self.play(FadeOut(ring), run_time=0.29)
        self.finish()


class S10Round4AndSafety(SpokenScene):
    def construct(self):
        world = room_world(seated=True, lane_marks="?", with_chair=True)
        figure, sheet = world.figure, world.sheet
        world.remove(figure)
        focus = lane_outline(sheet, 2)
        pen = lane_marker(sheet, 2)
        self.add(world, figure, focus, pen, schematic_tag())

        self.at("round 3 mixes")
        sitting = boxed_label("sitting still", TEXT, 29).move_to(point(-0.28, 3.31))
        slow = boxed_label("slow breaths", BLUE, 29).move_to(point(2.71, 3.31))
        self.play(FadeIn(sitting), run_time=0.57)
        self.at("and slow breathing")
        ring = breath_ring(figure)
        self.play(Create(ring), run_time=0.47)
        self.play(FadeIn(slow, run_time=0.45), flex(figure.lung, 0.22, 1, 1.66),
                  ring.animate(run_time=1.66, rate_func=there_and_back).scale(1.21))

        self.at("order and effort")
        order = label("Order and effort", -0.68, 3.31, TEXT, 32)
        self.play(FadeOut(VGroup(sitting, slow, ring)), run_time=0.33)
        self.play(FadeIn(order), run_time=0.46)
        chart_frame = SurroundingRectangle(world.chart[1], buff=0.06, color=GOLD,
                                           stroke_width=4, corner_radius=0.16)
        self.play(Create(chart_frame), run_time=1.47)

        self.at("comparing round 4")
        fourth = lane_outline(sheet, 3, GOLD)
        fair = label("Round 4: fair test?", 2.28, 3.31, TEXT, 36)
        placeholder = sheet.marks[3]
        badge = boxed_label("?", PAPER_INK, 31, pad=0.09, stroke=0,
                            fill_opacity=0.15).move_to(placeholder)
        self.play(FadeOut(order), FadeOut(chart_frame), FadeOut(focus), FadeOut(pen),
                  FadeOut(placeholder), run_time=0.40)
        self.play(FadeIn(fair), Create(fourth), run_time=0.69)
        self.play(FadeIn(badge, shift=DOWN * 0.50), run_time=0.88)
        self.at("slow breathing alone")
        underline = Line(fair.get_left() + DOWN * 0.29, fair.get_right() + DOWN * 0.29,
                         color=GOLD, stroke_width=4)
        self.play(Create(underline), run_time=1.33)

        self.at("stay close")
        stay = label("Stay close", -3.52, 3.31, TEXT, 37)
        self.play(FadeOut(VGroup(fair, underline, fourth)),
                  swap(badge, placeholder, 0.48), FadeIn(stay), run_time=0.52)
        ball, toy = floor_items()
        self.at("clear the floor")
        self.add(ball, toy)
        self.play(ball.animate.shift(LEFT * 0.66), toy.animate.shift(RIGHT * 0.66), run_time=0.82)
        self.play(FadeOut(ball), FadeOut(toy), run_time=0.22)
        self.at("gentle marching if")
        figure = change_pose(self, figure, False, 0.53)
        gentle = label("Gentle marching", -3.52, 3.31, TEXT, 35)
        self.play(swap(stay, gentle, 0.42), march(figure, 1.94, stride=0.43, steps=4))

        self.at("keep breaths soft")
        figure = change_pose(self, figure, True, 0.64)
        ring = breath_ring(figure)
        self.add(ring)
        self.play(FadeOut(gentle, run_time=0.39), flex(figure.lung, 0.25, 1, 1.50),
                  ring.animate(run_time=1.50, rate_func=there_and_back).scale(1.25))
        self.at("stop right away")
        stop = label("Stop if uncomfortable", -3.16, 3.31, TEXT, 35)
        mark_at = point(-1.54, 0.69)
        pause = VGroup(Circle(radius=0.43, stroke_color=BLUE, stroke_width=4).move_to(mark_at),
                       *[tile(0.073, 0.36, mark_at + point(dx, 0), BLUE, radius=0.032)
                         for dx in (-0.09, 0.09)])
        self.play(FadeOut(ring), Create(pause), FadeIn(stop, run_time=0.58), run_time=1.05)
        self.finish()


def schematic_traces(sheet):
    """Illustrative marker strokes. No border-touch counts are supplied."""
    offsets = ((0, -0.036, 0.030, -0.022, 0), (0, 0.074, -0.064, 0.044, -0.020),
               (0, -0.046, 0.036, 0.028, -0.021), (0, -0.046, 0.036, 0.028, -0.021))
    traces = VGroup()
    for lane, bends, color in zip(sheet.lanes, offsets, ("#187684", "#9C4F21", "#187684", "#187684")):
        top = lane.get_top() + DOWN * 0.16
        bottom = lane.get_bottom() + UP * 0.15
        heights = np.linspace(top[1], bottom[1], len(bends))
        traces.add(path([(top[0] + bend, y) for y, bend in zip(heights, bends)],
                        color, 4.8, smooth=False))
    return traces


class S11WrapupReturn(SpokenScene):
    def construct(self):
        world = room_world(seated=True, with_chair=True)
        figure, sheet, chart = world.figure, world.sheet, world.chart
        world.remove(figure)
        self.add(world, figure, schematic_tag())
        self.at("when testing ends")
        traces = schematic_traces(sheet)
        for i, (trace, lane) in enumerate(zip(traces, sheet.lanes)):
            tint = "#F4DBC2" if i == 1 else "#C9E3E7"
            self.play(Create(trace), lane.animate.set_fill(tint), run_time=0.63)
        self.at("beside the chart")
        chart_frame = SurroundingRectangle(chart[1], buff=0.07, color=GOLD,
                                           stroke_width=4, corner_radius=0.17)
        self.play(Create(chart_frame), chart[1].animate.set_fill("#E6C77F"), run_time=1.05)

        self.at("children's counts can differ")
        first_rows = VGroup(*[SurroundingRectangle(row, buff=0.10, color=TEAL,
                                                  corner_radius=0.07, stroke_width=3)
                              for row in chart.rows[:2]])
        self.play(FadeOut(chart_frame), chart[1].animate.set_fill(PAPER),
                  LaggedStart(*[Create(row) for row in first_rows], lag_ratio=0.42),
                  run_time=1.30)
        self.at("rounds can match or vary")
        third = lane_outline(sheet, 2)
        fourth = lane_outline(sheet, 3)
        self.play(FadeOut(first_rows), Create(third), sheet.lanes[2].animate.set_fill("#86C3CB"),
                  run_time=0.63)
        self.play(Create(fourth), sheet.lanes[3].animate.set_fill("#86C3CB"), run_time=0.68)
        self.play(FadeOut(VGroup(third, fourth)),
                  *[lane.animate.set_fill("#C9E3E7") for lane in sheet.lanes[2:]], run_time=0.64)

        self.at("this game compares")
        name = label("One child’s own rounds", 2.46, 3.32, TEXT, 36)
        compare = SurroundingRectangle(VGroup(sheet.page, chart[1]), buff=0.11, color=GOLD,
                                       stroke_width=3.6, corner_radius=0.18)
        self.play(FadeIn(name, run_time=0.70), Create(compare), run_time=2.32)
        self.play(FadeOut(compare), run_time=0.56)

        self.at("one steady setup")
        target = child(seated=True, reach=True)
        self.play(Transform(figure, target, run_time=0.52), FadeOut(name, run_time=0.32))
        self.remove(figure)
        self.add(target)
        pen = lane_marker(sheet).set_z_index(3)
        self.play(FadeIn(pen), run_time=0.40)
        self.at("lets lungs heart")
        link_signals(self, target, pen, 3.75)
        self.finish()


class S12End(EndCard):
    LINE = "Compare breaths, heartbeats, and tracing to see what changes across rounds."
