"""Bright Room, Dark Room: an eye diagram carried from room light to the daily clock."""

from bp_parts import *
from bp_style import EndCard

# Colour map: GOLD light; TEAL iris; NAVY pupil with WHITE rim; CORAL retina;
# BLUE signals; PURPLE daily clock; GREY room and brain outlines; RED safety.
# Diagram geometry and palette adapted from the lesson's earlier film.
NAVY = "#101D30"
CORAL = "#FF867A"
PURPLE = "#A888E0"
SLATE = "#354653"
BRAIN_FILL = "#3A3B53"
SCLERA = "#A3B2C1"
IRIS_DARK = "#227E8D"

FRONT_HOOK = (-0.95, 0.06, 1.45)
FRONT_CLOSE = (-3.52, 0.06, 1.18)
CUT_CLOSE = (2.68, 0.15, 1.27)
FRONT_PATH = (-4.42, -1.23, 0.78)
CUT_PATH = (-0.04, 0.33, 1.19)
BRAIN_XY = (4.52, 0.30)
LAMP_XY = (-5.16, 1.66)
CLOSE_LAMP = (-5.55, 2.58)

MEDIUM = 0.68
WIDE = 1.12
NARROW = 0.42

def p(x, y):
    return np.array([x, y, 0.0])


def curve(start, *segments, color=GREY, width=2.5, fill=None, opacity=1):
    """A drawn outline or signal path. Each segment gives two handles and an endpoint."""
    shape = VMobject(stroke_color=color, stroke_width=width)
    shape.start_new_path(p(*start))
    for a, b, c in segments:
        shape.add_cubic_bezier_curve_to(p(*a), p(*b), p(*c))
    if fill is not None:
        shape.close_path()
        shape.set_fill(fill, opacity)
    return shape


def place_local(mob, pose):
    x, y, scale = pose
    return mob.scale(scale, about_point=ORIGIN).shift(p(x, y))


def front_pupil(aperture, pose):
    rim = Circle(radius=aperture, color=WHITE, stroke_width=3.5)
    return place_local(rim.set_fill(NAVY, 1), pose)


def front_eye(aperture=MEDIUM, pose=FRONT_HOOK):
    outline = curve(
        (-2.65, 0), ((-1.65, 1.38), (-0.74, 1.96), (0, 1.88)),
        ((0.74, 1.96), (1.65, 1.38), (2.65, 0)),
        ((1.68, -1.16), (0.63, -1.72), (0, -1.77)),
        ((-0.63, -1.72), (-1.68, -1.16), (-2.65, 0)),
        color=TEXT, width=3.4, fill=SCLERA,
    )
    iris = Circle(radius=1.48, color=TEAL, stroke_width=5).set_fill(IRIS_DARK, 1)
    texture = VGroup(*[
        Line(1.22 * np.array([np.cos(a), np.sin(a), 0]),
             1.40 * np.array([np.cos(a), np.sin(a), 0]),
             color=TEAL, stroke_width=2.5, stroke_opacity=0.55)
        for a in np.arange(18) * TAU / 18
    ])
    place_local(VGroup(outline, iris, texture), pose)
    eye = VGroup(outline, iris, texture, front_pupil(aperture, pose))
    eye.iris, eye.pupil = iris, eye[-1]
    return eye


def side_iris(aperture, pose):
    gap = 0.50 * aperture
    upper = curve(
        (-1.59, 1.02), ((-1.47, 0.83), (-1.50, gap + 0.14), (-1.49, gap)),
        ((-1.43, gap - 0.04), (-1.32, gap - 0.04), (-1.29, gap)),
        ((-1.25, gap + 0.36), (-1.30, 0.86), (-1.39, 1.07)),
        ((-1.49, 1.13), (-1.53, 1.10), (-1.59, 1.02)),
        color=TEAL, width=2.3, fill=IRIS_DARK,
    )
    lower = upper.copy().flip(axis=RIGHT, about_point=ORIGIN)
    return place_local(VGroup(upper, lower), pose)


def retina(pose, color=CORAL, width=9):
    back = curve(
        (0.36, 1.80), ((1.36, 1.67), (2.07, 0.88), (2.12, 0)),
        ((2.08, -0.88), (1.35, -1.66), (0.36, -1.79)),
        color=color, width=width,
    )
    return place_local(back, pose)


def cutaway(aperture=MEDIUM, pose=CUT_PATH):
    wall = curve(
        (-2.35, 0), ((-2.34, 0.76), (-1.79, 1.05), (-1.48, 1.24)),
        ((-0.93, 1.89), (-0.38, 2.10), (0.37, 2.02)),
        ((1.53, 1.92), (2.26, 1.08), (2.34, 0)),
        ((2.26, -1.08), (1.53, -1.91), (0.37, -2.02)),
        ((-0.38, -2.10), (-0.93, -1.89), (-1.48, -1.24)),
        ((-1.79, -1.05), (-2.34, -0.76), (-2.35, 0)),
        color=SCLERA, width=3.4, fill=SLATE,
    )
    chamber = curve(
        (-2.22, 0), ((-2.21, 0.51), (-1.88, 0.83), (-1.59, 0.96)),
        ((-1.49, 0.51), (-1.47, -0.55), (-1.59, -0.96)),
        ((-1.88, -0.83), (-2.21, -0.51), (-2.22, 0)),
        color=SLATE, width=0, fill=NAVY,
    )
    place_local(VGroup(wall, chamber), pose)
    eye = VGroup(wall, chamber, side_iris(aperture, pose), retina(pose))
    eye.wall, eye.iris, eye.layer = wall, eye[-2], eye[-1]
    return eye


def aperture_change(front, front_pose, side, side_pose, aperture):
    return AnimationGroup(
        Transform(front.pupil, front_pupil(aperture, front_pose)),
        Transform(side.iris, side_iris(aperture, side_pose)),
    )


def brain():
    shell = curve(
        (-1.77, 0.04), ((-2.03, 0.52), (-1.73, 1.08), (-1.33, 1.17)),
        ((-1.25, 1.67), (-0.60, 1.91), (-0.15, 1.69)),
        ((0.18, 2.03), (0.85, 1.94), (1.08, 1.63)),
        ((1.63, 1.64), (1.88, 1.20), (1.79, 0.85)),
        ((2.19, 0.48), (2.15, -0.06), (1.73, -0.37)),
        ((1.77, -0.86), (1.36, -1.24), (0.84, -1.25)),
        ((0.90, -1.58), (0.77, -1.69), (0.52, -1.57)),
        ((0.34, -1.32), (0.23, -1.11), (-0.05, -1.04)),
        ((-0.59, -1.18), (-0.88, -0.90), (-1.01, -0.64)),
        ((-1.54, -0.68), (-1.84, -0.42), (-1.77, 0.04)),
        color=GREY, width=3.4, fill=BRAIN_FILL,
    )
    folds = VGroup(
        curve((-1.32, 1.17), ((-1.10, 1.29), (-0.88, 1.24), (-0.75, 1.08))),
        curve((-0.15, 1.69), ((0.10, 1.57), (0.15, 1.40), (0.10, 1.26))),
        curve((1.08, 1.63), ((1.24, 1.47), (1.22, 1.25), (1.14, 1.17))),
        curve((-1.01, -0.64), ((-0.83, -0.55), (-0.74, -0.53), (-0.58, -0.56))),
        curve((1.73, -0.37), ((1.49, -0.37), (1.29, -0.46), (1.22, -0.62))),
    ).set_stroke(GREY, opacity=0.42)
    head = VGroup(shell, folds).scale(0.86, about_point=ORIGIN).shift(p(*BRAIN_XY))
    head.shell = shell
    return head


def lamp(at=LAMP_XY, level=0.75):
    face = Ellipse(width=1.39, height=0.23, color=GOLD, stroke_width=2.8)
    face.set_fill(GOLD, level)
    shade = curve(
        (-0.70, 0), ((-0.60, 0.46), (-0.31, 0.60), (0, 0.62)),
        ((0.31, 0.60), (0.60, 0.46), (0.70, 0)),
        ((0.36, -0.05), (-0.36, -0.05), (-0.70, 0)),
        color=SCLERA, width=3, fill=SLATE,
    )
    cord = Line(UP * 0.62, UP * 0.90, color=GREY, stroke_width=3)
    halo = Ellipse(width=1.85, height=0.49, fill_color=GOLD, fill_opacity=0.23 * level, stroke_width=0)
    halo.shift(DOWN * 0.09)
    obj = VGroup(halo, cord, shade, face).shift(p(*at))
    obj.face, obj.halo = face, halo
    return obj


def beam_paths(pose, lanes, source=None, source_spread=1):
    """Schematic rays through the opening. Each added lane has the same light intensity."""
    x, y, scale = pose
    layer = retina(pose)
    upper = layer.get_nth_curve_function(0)
    lower = layer.get_nth_curve_function(1)
    bundle = VGroup()
    for n in lanes:
        start_x = x - 2.34 * scale
        dy = n * scale
        start = p(start_x, y + dy)
        # Fan outward from the midpoint along the two halves of the retina.
        end = upper(1 - 0.70 * n) if n >= 0 else lower(-0.70 * n)
        if source is None:
            path = Line(start, end)
        else:
            sx, sy = source
            path = curve((sx, sy + source_spread * dy),
                         ((start_x - 0.5, y + dy), (start_x - 0.2, y + dy), (start_x, y + dy)),
                         ((x - 1.45 * scale, y + dy), (end[0] - 0.4, end[1]), tuple(end[:2])))
        bundle.add(path.set_stroke(GOLD, width=4.1, opacity=0.88))
    return bundle


def doorway(at, height=4.8, opening=0.85):
    """Door opening and leaf, with a visible strip of hallway light even when nearly shut."""
    h, w = height, height * 0.48
    surround = Rectangle(width=w, height=h, stroke_color=SCLERA, stroke_width=3.2,
                         fill_color=GOLD, fill_opacity=0.79)
    inset = w * (0.10 + opening * 0.46)
    leaf = Polygon(
        p(-w / 2, -h / 2), p(w / 2 - inset, -h * 0.45),
        p(w / 2 - inset, h * 0.46), p(-w / 2, h / 2),
        stroke_color=GREY, stroke_width=2.6, fill_color=SLATE, fill_opacity=1,
    )
    knob = Dot(p(w / 2 - inset - 0.16, -0.02), radius=0.042, color=SCLERA)
    return VGroup(surround, leaf, knob).move_to(p(*at))


def chair(at, scale=1):
    back = RoundedRectangle(width=0.52, height=1.60, corner_radius=0.15, stroke_color=GREY,
                            stroke_width=2.5, fill_color=SLATE, fill_opacity=1).move_to(p(-0.56, 0.43))
    seat = RoundedRectangle(width=1.55, height=0.29, corner_radius=0.13, stroke_color=GREY,
                            stroke_width=2.5, fill_color=SLATE, fill_opacity=1).move_to(p(0.09, -0.29))
    legs = VGroup(*[Line(p(x, -0.42), p(x, -1.28), color=GREY, stroke_width=3.4) for x in (-0.53, 0.67)])
    return place_local(VGroup(legs, back, seat), (*at, scale))


def room_shapes(seen=True):
    floor = Polygon(p(-4.8, -2.4), p(0.0, -1.22), p(5.5, -1.22), p(6.55, -2.87),
                    p(-5.4, -2.87), fill_color=SLATE, fill_opacity=0.63, stroke_width=0)
    seat = chair((2.60, -0.03), 1.64)
    table = VGroup(
        RoundedRectangle(width=1.95, height=0.24, corner_radius=0.11, color=GREY,
                         fill_color=SLATE, fill_opacity=1).move_to(p(4.68, -0.19)),
        *[Line(p(x, -0.29), p(x, -1.84), color=GREY, stroke_width=5.2) for x in (3.97, 5.36)],
    ).shift(RIGHT * 0.45)
    room = VGroup(floor, seat, table)
    if not seen:
        room.fade(0.86)
    return room


def mirror(at, width=2.5, height=3.5):
    frame = RoundedRectangle(width=width, height=height, corner_radius=0.24,
                             stroke_color=SCLERA, stroke_width=5.3,
                             fill_color=SLATE, fill_opacity=0.96)
    shine = Line(p(-width * 0.32, height * 0.31), p(-width * 0.19, height * 0.40),
                 color=SCLERA, stroke_width=3, stroke_opacity=0.8)
    return VGroup(frame, shine).move_to(p(*at))


def gear():
    points = []
    for index in range(8):
        for offset, radius in zip((-0.5, -0.24, 0.24, 0.5), (0.41, 0.56, 0.56, 0.41)):
            a = (index + offset) * TAU / 8
            points.append(radius * p(np.cos(a), np.sin(a)))
    body = Polygon(*points, stroke_color=BLUE, stroke_width=2.7, fill_color=BLUE, fill_opacity=0.6)
    hole = Circle(0.16, color=BLUE, stroke_width=2, fill_color=NAVY, fill_opacity=1)
    return VGroup(body, hole)


def book():
    pages = VGroup(*[
        Polygon(p(0, -0.33), p(side * 0.56, -0.19), p(side * 0.56, 0.35), p(0, 0.21),
                color=BLUE, stroke_width=2.7, fill_color=BLUE, fill_opacity=0.30)
        for side in (-1, 1)
    ])
    return VGroup(pages, Dot(p(0.25, 0.08), radius=0.083, color=BLUE))


def lock():
    shackle = Arc(radius=0.13, start_angle=0, angle=PI, color=GOLD, stroke_width=3).shift(UP * 0.10)
    case = RoundedRectangle(width=0.41, height=0.25, corner_radius=0.04,
                            color=GOLD, stroke_width=2, fill_color=GOLD, fill_opacity=0.55)
    return VGroup(shackle, case).move_to(p(-5.53, 1.02))


def seeing():
    group = VGroup(
        Square(side_length=0.54, color=BLUE, fill_color=BLUE, fill_opacity=0.82, stroke_width=2),
        Circle(radius=0.30, color=GOLD, fill_color=GOLD, fill_opacity=0.86, stroke_width=2),
        Triangle(color=CORAL, fill_color=CORAL, fill_opacity=0.84, stroke_width=2).scale(0.36),
    )
    return group.arrange(RIGHT, buff=0.18).scale(1.27).move_to(p(4.52, 0.44))


def sun(radius=0.20):
    core = Circle(radius=radius, color=GOLD, stroke_width=2, fill_color=GOLD, fill_opacity=1)
    spokes = VGroup(*[
        Line(1.25 * radius * p(np.cos(a), np.sin(a)), 1.65 * radius * p(np.cos(a), np.sin(a)),
             color=GOLD, stroke_width=2.6)
        for a in np.arange(8) * TAU / 8
    ])
    return VGroup(core, spokes)


def moon(radius=0.24):
    disc = Circle(radius)
    cutout = Circle(radius * 0.81).shift(p(radius * 0.52, radius * 0.29))
    return Difference(disc, cutout, stroke_width=0, fill_color=TEXT, fill_opacity=1)


def clock_face():
    """Qualitative day/night cycle, without a calibrated time or numeric reading."""
    c = p(4.52, 0.47)
    ring = Circle(radius=1.08, color=PURPLE, stroke_width=5.2,
                  fill_color=PURPLE, fill_opacity=0.23).move_to(c)
    orbit = VGroup(
        Arc(radius=0.76, start_angle=0, angle=PI, color=PURPLE, stroke_width=2.6, stroke_opacity=0.75),
        Arc(radius=0.76, start_angle=PI, angle=PI, color=PURPLE, stroke_width=2.6, stroke_opacity=0.35),
        sun(0.16).shift(UP * 0.55), moon(0.19).shift(DOWN * 0.55),
    ).shift(c)
    return ring, orbit, c


def seated(at, scale=1, reaching=False):
    seat = chair(at, scale)
    shirt = curve(
        (-0.37, 0.93), ((-0.41, 1.20), (0.02, 1.40), (0.30, 1.16)),
        ((0.48, 0.94), (0.43, 0.32), (0.52, 0.03)),
        ((0.17, -0.09), (-0.19, -0.04), (-0.45, 0.03)),
        ((-0.44, 0.35), (-0.44, 0.63), (-0.37, 0.93)),
        color=TEAL, width=3, fill=IRIS_DARK,
    )
    head = Circle(radius=0.39, color=TEXT, stroke_width=2.5, fill_color=SCLERA, fill_opacity=1)
    head.move_to(p(0.13, 1.59))
    face = VGroup(Dot(p(0.23, 1.65), radius=0.04, color=NAVY),
                  Dot(p(0.38, 1.64), radius=0.04, color=NAVY))
    legs = VMobject(stroke_color=SCLERA, stroke_width=11).set_points_as_corners([
        p(0.14, -0.05), p(0.83, -0.15), p(0.84, -1.17), p(1.08, -1.17),
    ])
    if reaching:
        arm = Line(p(-0.30, 0.85), p(-1.17, 0.89), color=SCLERA, stroke_width=8)
    else:
        arm = Line(p(0.28, 0.84), p(0.58, 0.17), color=SCLERA, stroke_width=8)
    place_local(VGroup(legs, shirt, head, face, arm), (*at, scale))
    return VGroup(seat, legs, shirt, head, face, arm)


def wall_switch(up=True):
    cover = RoundedRectangle(width=0.37, height=0.57, corner_radius=0.07,
                             color=SCLERA, stroke_width=3, fill_color=SLATE, fill_opacity=1)
    tab = RoundedRectangle(width=0.13, height=0.20, corner_radius=0.04,
                           color=TEXT, stroke_width=1.5, fill_color=TEXT, fill_opacity=1)
    tab.shift(UP * (0.085 if up else -0.085))
    return VGroup(cover, tab).move_to(p(-4.97, 0.28))


def beam_warning():
    flashlight = VGroup(
        RoundedRectangle(width=0.87, height=0.33, corner_radius=0.07,
                         color=SCLERA, stroke_width=3, fill_color=SLATE, fill_opacity=1),
        Polygon(p(0.33, -0.16), p(0.64, -0.29), p(0.64, 0.29), p(0.33, 0.16),
                color=SCLERA, stroke_width=3, fill_color=SLATE, fill_opacity=1),
    ).move_to(p(-0.16, 0.40))
    pointer = RoundedRectangle(width=1.22, height=0.18, corner_radius=0.06,
                               color=SCLERA, stroke_width=2.7, fill_color=SLATE, fill_opacity=1)
    pointer.move_to(p(-0.16, -0.34))
    icon = VGroup(flashlight, pointer).rotate(-0.20)
    field = Circle(radius=1.26, stroke_width=0, fill_color=NAVY, fill_opacity=1)
    prohibition = VGroup(Circle(radius=1.26, color=RED, stroke_width=8),
                         Line(p(-0.88, 0.88), p(0.88, -0.88), color=RED, stroke_width=8))
    return VGroup(field, icon, prohibition).move_to(p(4.36, 0.31))


def diagram_tag():
    return scope_tag("schematic", size=28, color=SCLERA)


def label(text, x, y=-2.88, color=TEXT, size=32):
    return T(text, size=size, color=color).move_to(p(x, y))


def light_pass(rays):
    """A bright front travelling down the rays toward the light-sensing layer."""
    return AnimationGroup(
        *[ShowPassingFlash(ray.copy().set_stroke(GOLD, width=11, opacity=1), time_width=0.66) for ray in rays],
        lag_ratio=0.07,
    )


def neural_pass(path):
    return ShowPassingFlash(path.copy().set_stroke(BLUE, width=18, opacity=1), time_width=0.64)


def layer_light(eye, opacity):
    return eye.layer.animate.set_stroke(CORAL, width=9 + 9 * opacity, opacity=0.65 + 0.35 * opacity)


def path_rays(aperture):
    sx, sy = LAMP_XY
    return beam_paths(CUT_PATH, ray_lanes(aperture), source=(sx + 0.26, sy - 0.075), source_spread=0.06)


def ray_lanes(aperture):
    if aperture == WIDE:
        return (-0.43, -0.23, 0, 0.23, 0.43)
    if aperture == NARROW:
        return (0,)
    return (-0.23, 0, 0.23)


def close_rays(aperture):
    return beam_paths(CUT_CLOSE, ray_lanes(aperture))


def close_eyes(aperture):
    return front_eye(aperture, FRONT_CLOSE), cutaway(aperture, CUT_CLOSE)


def wide_eyes(aperture):
    return front_eye(aperture, FRONT_PATH), cutaway(aperture, CUT_PATH)


def neural_paths():
    going = curve((2.47, 0.25), ((2.88, 0.05), (3.32, 0.56), (4.52, 0.47)),
                  color=BLUE, width=4.5)
    returning = curve(
        (4.52, 0.47), ((4.65, -1.52), (2.46, -2.80), (0.65, -2.49)),
        ((-0.87, -2.48), (-1.51, -1.66), (-1.75, -0.28)),
        color=BLUE, width=4.5,
    )
    return going, returning


def lit_doorway():
    door = doorway((-4.48, 0.06), height=5.35, opening=0.90)
    field = Polygon(
        p(-4.70, -2.45), p(-3.26, -2.45), p(-0.32, -3.25), p(-4.18, -3.25),
        fill_color=GOLD, fill_opacity=0.44, stroke_width=0,
    )
    return VGroup(field, door)


def hook_world():
    return front_eye(), brain()


def light_to_front():
    return VGroup(*[
        Line(p(-6.26, y), p(-2.03, y * 0.36), color=GOLD, stroke_width=4, stroke_opacity=0.70)
        for y in (-0.91, 0, 0.91)
    ])


def muscle_strands(pose, inner, outer, opacity=1):
    """Radial schematic marks show which part of the iris is doing the work."""
    marks = VGroup(*[
        Line(inner * p(np.cos(a), np.sin(a)), outer * p(np.cos(a), np.sin(a)),
             color="#A0E4E3", stroke_width=5.6, stroke_opacity=opacity)
        for a in np.arange(14) * TAU / 14
    ])
    return place_local(marks, pose)


def paint_mark():
    disc = Circle(0.27, color=WHITE, stroke_width=2, fill_color=NAVY, fill_opacity=1)
    bar = Line(p(-0.34, 0.34), p(0.34, -0.34), color=RED, stroke_width=6)
    note = T("painted dot", size=28, color=TEXT)
    return VGroup(VGroup(disc, bar), note).arrange(RIGHT, buff=0.24).move_to(p(-3.52, -3.26))


def blink_shape():
    upper = curve((-1.7, 0), ((-0.84, 1.04), (0.80, 1.04), (1.7, 0)), color=TEXT, width=5)
    lower = curve((-1.7, 0), ((-0.84, -0.64), (0.80, -0.64), (1.7, 0)), color=TEXT, width=5)
    surface = curve(
        (-1.7, 0), ((-0.84, 1.04), (0.80, 1.04), (1.7, 0)),
        ((0.80, -0.64), (-0.84, -0.64), (-1.7, 0)),
        width=0, fill=SCLERA,
    )
    iris = front_eye(MEDIUM, (0, 0.10, 0.36))
    return VGroup(lower, upper, surface, iris[1], iris[2], iris[3]).shift(p(0.63, 0.34))


def blink_closed():
    return curve((-1.7, 0), ((-0.84, -0.64), (0.80, -0.64), (1.7, 0)),
                 color=TEXT, width=5).shift(p(0.63, 0.34))


def puff_lines():
    return VGroup(*[
        curve((-3.89, y), ((-3.28, y + 0.22), (-2.86, y - 0.08), (-2.36, y)),
              color=SCLERA, width=4.4)
        for y in (0.03, 0.43, 0.83)
    ])


def prediction_card():
    card = question_card("Can pupil size change?", y=3.16, size=43)
    card.question.move_to(p(0, 3.16))
    choices = []
    for words in ("stays the same size", "size can change"):
        option = boxed_label(words, color=TEXT, size=30, pad=0.52, corner_radius=0.15)
        option.box.stretch_to_fit_height(0.68).set_stroke(SCLERA, 2.5).set_fill("#3E5362", 1)
        option.label.shift(RIGHT * 0.15)
        marker = Circle(radius=0.11, color=SCLERA, stroke_width=3)
        marker.move_to(option.box.get_left() + RIGHT * 0.28)
        option.add(marker)
        choices.append(option)
    card.choices = VGroup(*choices).arrange(RIGHT, buff=0.40).move_to(p(-0.19, -3.14))
    card.add(card.choices)
    return card


def predict_world(emphasize_iris=False):
    front, side = wide_eyes(MEDIUM)
    if emphasize_iris:
        front.iris.set_fill(TEAL, 1)
    return VGroup(lamp(level=0.66), front, side, path_rays(MEDIUM), diagram_tag())


def attention_icon():
    outline = Circle(0.49, color=BLUE, stroke_width=3)
    ticks = VGroup(*[Line(p(0.63, 0), p(0.83, 0), color=BLUE, stroke_width=4).rotate(
        a, about_point=ORIGIN) for a in (0, PI / 2, PI, 3 * PI / 2)])
    return VGroup(outline, ticks, Dot(radius=0.13, color=BLUE))


def mirror_check():
    return mirror((-5.20, -0.88), width=2.26, height=2.64)


def clock_label(text="daily clock"):
    return label(text, 4.53, -2.50, PURPLE, 30)


def clock_ring():
    return clock_face()[0]


def window_source(daylight=True):
    frame = RoundedRectangle(
        width=2.35, height=2.62, corner_radius=0.12, color=SCLERA, stroke_width=4,
        fill_color=GOLD if daylight else NAVY, fill_opacity=0.76 if daylight else 1,
    )
    divider = Line(p(0, -1.31), p(0, 1.31), color=SCLERA, stroke_width=3)
    sky = (sun(0.24) if daylight else moon(0.30)).move_to(p(-0.57, 0.48))
    return VGroup(frame, divider, sky).move_to(p(-4.98, 0.52))


def outdoor_rays():
    return beam_paths(CUT_PATH, ray_lanes(MEDIUM), source=(-3.81, 0.62))


def activity_lamp(level):
    return lamp((-1.84, 2.60), level)


def activity_seats():
    return VGroup(seated((-3.60, -0.61), 1.10), seated((-0.88, -0.88), 0.93))


def activity_mirror():
    return mirror((3.20, 0.44), width=3.0, height=3.67)


def nightlight():
    plate = RoundedRectangle(width=0.67, height=0.90, corner_radius=0.13,
                             color=SCLERA, stroke_width=3, fill_color=SLATE, fill_opacity=1)
    glow = Circle(radius=0.82, stroke_width=0, fill_color=GOLD, fill_opacity=0.20)
    face = Circle(radius=0.20, color=GOLD, stroke_width=3, fill_color=GOLD, fill_opacity=0.90)
    return VGroup(glow, plate, face).move_to(p(3.91, -1.22))


def room_light_pool(opacity):
    return Ellipse(width=9.7, height=1.49, stroke_width=0, fill_color=GOLD,
                   fill_opacity=opacity).move_to(p(-0.37, -1.91))


def safety_sign():
    return beam_warning().scale(1.68).move_to(p(0, 0.40))


def safe_ending():
    eye = cutaway(MEDIUM)
    eye.layer.set_stroke(CORAL, width=12)
    return lamp(level=0.52), eye, path_rays(MEDIUM)


def retina_illumination():
    """Widen the light field from the opening across the back of the eye."""
    band = retina(CUT_PATH)
    return Polygon(
        p(-1.70, 0.16),
        *[band.point_from_proportion(u) for u in np.linspace(0.73, 0.27, 21)],
        p(-1.70, 0.50),
        color=GOLD, stroke_width=0, fill_color=GOLD, fill_opacity=0.43,
    )


def iris_view():
    """Close detail of an iris sector, with the pupil margin outside the crop."""
    return RoundedRectangle(width=11.9, height=4.85, corner_radius=0.32, color=TEAL,
                            stroke_width=4, fill_color=IRIS_DARK, fill_opacity=0.83).move_to(p(0, 0.2))


def iris_fibres(contracted=False):
    return VGroup(*[
        curve((x, 1.76), ((x - 0.22, 0.8), (x + 0.18, -0.35), (x, -0.84 if contracted else -1.66)),
              color="#A0E4E3", width=15)
        for x in np.linspace(-5.03, 5.03, 11)
    ])


class S00Hook(SpokenScene):
    def construct(self):
        doorway_view = lit_doorway()
        room = room_shapes()
        front, head = hook_world()
        rays = light_to_front()
        self.add(room, doorway_view, diagram_tag())

        self.at("big shifts in brightness")
        self.play(doorway_view[0].animate.set_fill(GOLD, 0.58), run_time=1.32)
        self.at("step from a sunny")
        self.play(doorway_view.animate.shift(LEFT * 0.55).scale(0.84),
                  Transform(room, room_shapes(seen=False)), run_time=2.10)
        self.at("shapes fade before", lead=0.04)
        self.play(Transform(room, room_shapes()), doorway_view[0].animate.set_fill(GOLD, 0.14), run_time=2.50)
        self.at("and what else", lead=0.26)
        self.play(FadeOut(VGroup(room, doorway_view)), FadeIn(VGroup(front, head)), run_time=0.98)
        self.at("that light tell", lead=0.10)
        mark = label("?", 4.52, 0.68, GOLD, 76)
        self.play(light_pass(rays), FadeIn(mark, scale=0.82), run_time=1.17)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Bright Room, Dark Room"
    TITLE = "Bright Room, Dark Room: How Eyes Use Light"

    def construct(self):
        front, head = hook_world()
        mark = label("?", 4.52, 0.68, GOLD, 76)
        title = fit_text(
            self.TITLE, max_w=12.0, size=42, min_size=35, max_lines=1, font=TITLE_FONT,
        ).move_to(p(-0.17, 3.30))
        self.add(front, head, mark, diagram_tag())
        self.play(FadeOut(mark), FadeIn(title), run_time=0.32)
        self.play(light_pass(light_to_front()), run_time=1.30)
        self.play(FadeOut(title), run_time=0.32)


class S02EyeParts(SpokenScene):
    def construct(self):
        front, head = hook_world()
        target_front, side = close_eyes(MEDIUM)
        side.layer.set_stroke(opacity=0)
        self.add(front, head, diagram_tag())

        self.at("look closely")
        self.play(Transform(front, target_front), FadeOut(head), run_time=1.47)
        self.play(FadeIn(side, shift=LEFT * 0.15), run_time=1.11)
        self.at("the colored ring", lead=0.36)
        self.play(front.iris.animate.set_fill(TEAL, 0.85), run_time=1.11)
        iris = place_label(T("iris", size=34, color=TEAL), front, dirs=(DOWN,), buff=0.33)
        self.at("is the iris", lead=0.14)
        self.play(FadeIn(iris), run_time=0.45)

        self.at("inside sits the pupil", lead=0.38)
        self.play(front.pupil.animate.set_stroke(WHITE, width=7), run_time=0.75)
        opening = label("pupil (opening)", -3.52, -2.57, WHITE, 33)
        self.play(swap(iris, opening, run_time=0.60))
        self.at("a dark center opening", lead=0.24)
        self.play(front.iris.animate.set_fill(IRIS_DARK, 1),
                  side.iris.animate.set_fill(TEAL, 0.89).set_stroke(TEAL, 4), run_time=0.95)
        self.at("painted black dot", lead=0.30)
        painted = paint_mark()
        self.play(FadeIn(painted), run_time=0.48)
        self.play(FadeOut(painted), run_time=0.63)

        rays = close_rays(MEDIUM)
        self.at("light enters that", lead=0.38)
        self.play(FadeOut(opening), front.pupil.animate.set_stroke(WHITE, width=3.5),
                  Transform(side.iris, side_iris(MEDIUM, CUT_CLOSE)), run_time=0.40)
        self.play(Create(rays, lag_ratio=0.11), run_time=1.67, rate_func=linear)
        self.at("hits a thin", lead=0.05)
        self.play(layer_light(side, 1), run_time=0.68)
        retina_label = label("light-sensing layer", 2.68, -2.88, CORAL)
        self.at("light sensing layer", lead=0.04)
        self.play(FadeIn(retina_label), run_time=0.48)
        self.finish()


class S03BrightAndDim(SpokenScene):
    def construct(self):
        front, side = close_eyes(MEDIUM)
        side.layer.set_stroke(CORAL, width=18)
        source = lamp(CLOSE_LAMP, level=0.50)
        rays = close_rays(MEDIUM)
        middle = rays[1]
        outer = VGroup(rays[0], rays[2])
        retina_label = label("light-sensing layer", 2.68, -2.88, CORAL)
        self.add(front, side, middle, outer, retina_label, diagram_tag())

        self.at("the pupil can")
        self.play(FadeOut(retina_label), FadeIn(source), run_time=0.63)
        self.at("when room brightness", lead=0.42)
        self.play(source.face.animate.set_fill(GOLD, 0.88),
                  source.halo.animate.set_fill(GOLD, 0.27), run_time=0.69)
        self.play(aperture_change(front, FRONT_CLOSE, side, CUT_CLOSE, NARROW),
                  FadeOut(outer), layer_light(side, 0.33), run_time=1.10)

        muscles = muscle_strands(FRONT_CLOSE, 1.02, 1.37)
        muscle_label = label("iris muscles", -3.52, -2.60, TEAL)
        self.at("tiny muscles in", lead=0.50)
        self.play(Create(muscles, lag_ratio=0.07), front.iris.animate.set_fill(TEAL, 0.84), run_time=0.94)
        self.play(FadeIn(muscle_label), run_time=0.48)
        self.at("do that work", lead=0.14)
        self.play(Transform(muscles, muscle_strands(FRONT_CLOSE, 0.85, 1.37)), run_time=0.88)

        extra = VGroup(close_rays(WIDE)[0], close_rays(WIDE)[-1])
        self.at("a wider opening", lead=0.42)
        self.play(FadeOut(VGroup(muscles, muscle_label)), front.iris.animate.set_fill(IRIS_DARK, 1),
                  aperture_change(front, FRONT_CLOSE, side, CUT_CLOSE, WIDE), run_time=1.18)
        self.at("lets more light", lead=0.08)
        self.play(Create(outer), Create(extra), layer_light(side, 1), run_time=1.45)
        self.play(light_pass(VGroup(*extra, middle, *outer)), run_time=1.06)

        self.at("a narrower opening", lead=0.51)
        self.play(aperture_change(front, FRONT_CLOSE, side, CUT_CLOSE, NARROW),
                  FadeOut(VGroup(extra, outer)), layer_light(side, 0.33), run_time=1.21)
        self.at("lets less light", lead=0.02)
        self.play(light_pass(VGroup(middle)), run_time=1.03)
        self.finish()


class S04AutoLoop(SpokenScene):
    def construct(self):
        front, side = close_eyes(NARROW)
        side.layer.set_stroke(CORAL, width=12, opacity=0.77)
        source = lamp(CLOSE_LAMP, level=0.88)
        source.halo.set_fill(GOLD, 0.27)
        rays = close_rays(NARROW)
        wide_front, wide_side = wide_eyes(NARROW)
        wide_source = lamp(level=0.88)
        wide_rays = path_rays(NARROW)
        head = brain()
        tag = diagram_tag()
        self.add(front, side, source, rays, tag)

        self.at("how does the iris")
        self.play(Transform(front, wide_front), Transform(side, wide_side),
                  Transform(source, wide_source), Transform(rays, wide_rays), FadeIn(head), run_time=1.34)
        self.at("brightness shifts", lead=0.12)
        self.play(light_pass(rays), layer_light(side, 1), run_time=1.58)

        outward, returning = neural_paths()
        forward_label = label("signals to brain", 3.71, -2.89, BLUE)
        self.at("signals travel from", lead=0.36)
        self.play(neural_pass(outward), run_time=2.32, rate_func=linear)
        self.at("to the brain", lead=0.06)
        self.play(FadeIn(forward_label), head.shell.animate.set_fill("#415D76", 1), run_time=0.80)

        self.at("the brain signals", lead=0.26)
        self.play(FadeOut(forward_label), neural_pass(returning), run_time=1.90, rate_func=linear)
        self.at("adjust the pupil", lead=0.67)
        wide = VGroup(front, side, source, rays, head)
        detail, fibres = iris_view(), iris_fibres()
        detail_label = caption("iris muscles", size=32, color=TEAL, y=-2.93)
        detail_label.set_x(0)
        close_up = VGroup(detail, fibres)
        self.play(FadeOut(wide), FadeIn(close_up, scale=0.86), run_time=0.77)
        self.play(Transform(fibres, iris_fibres(contracted=True)), FadeIn(detail_label), run_time=1.68)

        self.at("a puff of air", lead=0.56)
        blink_center = p(0.63, 0.34)
        blink = blink_shape().scale(1.70, about_point=blink_center).shift(RIGHT * 0.35)
        puff = puff_lines().shift(LEFT * 0.40)
        response = label("automatic response", 0.83, -2.34, BLUE)
        self.play(FadeOut(VGroup(close_up, detail_label)), FadeIn(blink), run_time=0.75)
        self.play(Create(puff, lag_ratio=0.12), run_time=0.80)
        self.at("make you blink", lead=0.13)
        open_lid = blink[1].copy()
        content = VGroup(*blink[2:])
        closed = blink_closed().scale(1.70, about_point=blink_center).shift(RIGHT * 0.35)
        self.play(Transform(blink[1], closed), FadeOut(puff),
                  FadeOut(content, shift=DOWN * 0.10), run_time=0.46)
        self.play(FadeIn(response), run_time=0.32)
        self.at("same way", lead=0.03)
        self.play(Transform(blink[1], open_lid), FadeIn(content, shift=UP * 0.10), run_time=0.52)

        self.at("automatic means", lead=0.51)
        head.shell.set_fill(BRAIN_FILL, 1)
        side.layer.set_stroke(CORAL, width=12, opacity=0.77)
        self.play(swap(VGroup(blink, response), wide, run_time=0.87))
        self.play(neural_pass(outward), run_time=1.21, rate_func=linear)
        self.play(neural_pass(returning), run_time=1.55, rate_func=linear)
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        target = predict_world()
        source = lamp(level=0.88)
        front, side = wide_eyes(NARROW)
        side.layer.set_stroke(CORAL, width=12, opacity=0.77)
        head = brain()
        rays = path_rays(NARROW)
        self.add(source, front, side, rays, head, target[-1])

        self.at("room brightness clearly")
        self.play(Transform(source, target[0]), run_time=1.24)
        self.at("changes pupil size", lead=0.05)
        self.play(aperture_change(front, FRONT_PATH, side, CUT_PATH, MEDIUM),
                  Transform(rays, target[3]), layer_light(side, 0.65), run_time=1.72)
        self.remove(source, front, side, rays, target[-1])
        self.add(target)

        badge = VGroup(lock().move_to(p(-6.33, 2.87)),
                       label("steady light", -4.99, 2.87, GOLD, 28))
        self.at("now keep the room", lead=0.30)
        self.play(FadeIn(badge), run_time=0.55)
        self.play(light_pass(target[3]), run_time=1.25)

        thought = gear().scale(1.27).move_to(p(4.23, 0.66))
        near = book().scale(1.34).move_to(thought)
        thought_label = label("hard thinking", 4.27, -1.92, BLUE, 29)
        near_label = label("focus up close", 4.27, -1.92, BLUE, 29)
        self.at("while someone thinks", lead=0.32)
        self.play(FadeOut(badge), GrowFromCenter(thought), run_time=0.67)
        self.play(FadeIn(thought_label), run_time=0.47)
        self.at("focuses up close", lead=0.28)
        self.play(swap(VGroup(thought, thought_label), near, run_time=0.75))
        self.play(FadeIn(near_label), run_time=0.52)

        card = prediction_card()
        self.at("will the pupil stay", lead=0.42)
        self.play(swap(VGroup(head, near, near_label), card.question, run_time=0.85))
        self.at("stay the same size", lead=0.12)
        self.play(FadeIn(card.choices[0]), run_time=0.49)
        self.at("or can those", lead=0.08)
        self.play(FadeIn(card.choices[1]), run_time=0.69)
        self.at("change it", lead=-0.52)
        self.play(target[1].iris.animate.set_fill(TEAL, 1),
                  run_time=0.95, rate_func=rate_functions.ease_in_cubic)
        self.finish()


class S06PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(predict_world(emphasize_iris=True), prediction_card())
        self.wait(4.5)


class S07Reveal(SpokenScene):
    def construct(self):
        world = predict_world(emphasize_iris=True)
        source, front, side, rays, tag = world
        card = prediction_card()
        choice = card.choices[1]
        marker = choice[-1]
        self.add(world, card)

        self.at("those tasks can")
        marker.set_fill(BLUE, 1).set_stroke(NAVY, 3)
        choice.box.set_fill(BLUE, 1).set_stroke(BLUE, 4)
        choice.label.set_color(NAVY)
        self.at("attention", lead=1.0)
        self.play(FadeOut(card), run_time=0.60)

        focus_at = p(4.28, 0.62)
        attention = attention_icon().move_to(focus_at)
        thought = gear().scale(1.30).move_to(focus_at)
        near = book().scale(1.32).move_to(focus_at)
        self.play(Create(attention), run_time=0.58)
        self.at("hard thinking", lead=0.16)
        self.play(swap(attention, thought, run_time=0.67))
        self.at("focusing up close", lead=0.24)
        self.play(swap(thought, near, run_time=0.69))
        self.at("can also change", lead=0.12)
        size = label("size change (schematic)", 0.09, -2.85, TEAL)
        self.play(aperture_change(front, FRONT_PATH, side, CUT_PATH, MEDIUM + 0.24), run_time=1.22)
        self.play(FadeIn(size), run_time=0.58)

        glass = mirror_check()
        watch = label("watch one eye", -5.12, -2.72, size=30)
        self.at("the activity uses", lead=0.23)
        self.play(FadeOut(VGroup(size, near, front)),
                  Transform(side.iris, side_iris(MEDIUM, CUT_PATH)),
                  run_time=0.78)
        self.play(FadeIn(glass), run_time=0.72)
        self.at("to watch one eye", lead=0.14)
        self.play(FadeIn(watch), glass[0].animate.set_stroke(WHITE, 5.8).set_fill("#647885", 1),
                  run_time=1.03)
        self.at("does not measure", lead=0.26)
        unmeasured = label("not measured here", -5.02, -2.72, size=30)
        self.play(swap(watch, unmeasured, run_time=1.10),
                  glass[0].animate.set_fill(SLATE, 0.96), run_time=1.26)
        self.finish()


class S08TwoJobs(SpokenScene):
    def construct(self):
        source, side, head = lamp(level=0.66), cutaway(MEDIUM), brain()
        rays = path_rays(MEDIUM)
        glass = mirror_check()
        glass[0].set_stroke(WHITE, 5.8)
        unmeasured = label("not measured here", -5.02, -2.72, size=30)
        self.add(source, side, rays, glass, unmeasured, diagram_tag())

        self.at("that brightness matters")
        self.play(swap(VGroup(glass, unmeasured), head, run_time=1.23))
        self.play(light_pass(rays), layer_light(side, 0.82), run_time=1.62)

        outward, _ = neural_paths()
        self.at("light entering the eye", lead=0.23)
        self.play(light_pass(rays), run_time=1.07)
        shapes = seeing()
        see = label("job 1: seeing", 4.30, -2.23, size=31)
        self.at("two jobs", lead=0.11)
        self.play(neural_pass(outward), FadeIn(shapes, scale=0.74), run_time=0.77)
        self.at("helping us see", lead=0.32)
        self.play(FadeIn(see), run_time=0.40)

        ring = clock_ring()
        day = clock_label("job 2: day and night")
        self.at("helping the brain tell", lead=0.32)
        self.play(swap(VGroup(shapes, see), ring, run_time=1.03))
        self.play(FadeIn(day), run_time=0.55)

        self.at("at the back", lead=0.32)
        field = retina_illumination()
        self.play(FadeOut(day), layer_light(side, 1), light_pass(rays), run_time=1.56)
        self.at("light carries clues", lead=0.22)
        self.add(field)
        self.bring_to_front(rays, side.layer)
        self.play(GrowFromPoint(field, p(-1.75, 0.33)), run_time=1.03)
        self.at("about overall brightness", lead=0.09)
        self.play(FadeIn(label("overall brightness", 0.18, -2.69, CORAL)), run_time=0.73)
        self.finish()


class S09DailyClock(SpokenScene):
    def construct(self):
        source, side, head = lamp(level=0.66), cutaway(MEDIUM), brain()
        side.layer.set_stroke(CORAL, width=18)
        rays = path_rays(MEDIUM)
        ring, orbit, center = clock_face()
        overall = label("overall brightness", 0.18, -2.69, CORAL)
        field = retina_illumination()
        self.add(source, side, head, field, rays, ring, overall, diagram_tag())
        self.bring_to_front(side.layer)

        outward, _ = neural_paths()
        self.at("brightness clues from")
        self.play(neural_pass(outward), FadeOut(overall), FadeOut(field),
                  ring.animate.set_fill(PURPLE, 0.52), run_time=1.98, rate_func=linear)
        self.at("the brain's daily clock", lead=0.18)
        self.play(FadeIn(orbit), ring.animate.set_fill(PURPLE, 0.36), run_time=0.72)
        daily = clock_label()
        self.play(FadeIn(daily), run_time=0.55)

        window = window_source()
        outdoors = outdoor_rays()
        self.at("room and outdoor light", lead=0.36)
        self.play(light_pass(rays), run_time=0.82)
        self.play(swap(VGroup(source, rays), VGroup(window, outdoors), run_time=1.30))
        self.play(light_pass(outdoors), run_time=1.14)

        self.at("that clock tracks", lead=0.27)
        self.play(Transform(window, window_source(daylight=False)),
                  Rotate(orbit, angle=PI, about_point=center),
                  outdoors.animate.set_stroke(opacity=0.40), run_time=2.62)

        cycle = clock_label("roughly 24-hour cycle\n(schematic)")
        self.at("it keeps the body's", lead=0.35)
        self.play(swap(daily, cycle, run_time=1.16))
        self.at("roughly 24", lead=0.06)
        self.play(Transform(window, window_source()),
                  Rotate(orbit, angle=PI, about_point=center),
                  outdoors.animate.set_stroke(opacity=0.88), run_time=3.58)
        self.finish()


class S10SafeSetup(SpokenScene):
    def construct(self):
        side, head = cutaway(MEDIUM), brain()
        side.layer.set_stroke(CORAL, width=18)
        ring, orbit, _ = clock_face()
        opening = VGroup(window_source(), outdoor_rays(), side, head, ring, orbit,
                         clock_label("roughly 24-hour cycle\n(schematic)"))
        tag = diagram_tag()
        self.add(opening, tag)

        source = activity_lamp(0.85)
        pool = room_light_pool(0.20)
        self.at("try this using")
        self.play(swap(opening, VGroup(pool, source), run_time=1.57))
        self.play(source.halo.animate.set_fill(GOLD, 0.31), run_time=0.82)

        seats = activity_seats()
        seated_label = label("stay seated", -1.0, -3.00, TEAL)
        self.at("stay seated beside", lead=0.46)
        self.play(FadeIn(seats, shift=DOWN * 0.19), run_time=0.89)
        self.play(FadeIn(seated_label), run_time=0.47)

        switch = wall_switch()
        self.at("you switch the light", lead=0.44)
        self.play(FadeOut(seated_label), FadeIn(switch), run_time=0.48)
        self.play(Transform(seats[0], seated((-3.60, -0.61), 1.10, reaching=True)), run_time=0.85)

        glass = activity_mirror()
        self.at("use a wall", lead=0.34)
        self.play(FadeIn(glass), run_time=1.08)
        self.at("mirror", lead=0.14)
        reflection = front_eye(MEDIUM, (3.21, 0.43, 0.38))
        self.play(FadeIn(reflection), run_time=0.80)

        dim = label("never pitch dark", -1.0, -3.00, GOLD)
        night = nightlight()
        self.at("keep a nightlight", lead=0.47)
        self.play(FadeOut(VGroup(glass, reflection)), FadeIn(night), run_time=0.96)
        self.play(Transform(switch, wall_switch(up=False)), source.face.animate.set_fill(GOLD, 0.25),
                  source.halo.animate.set_fill(GOLD, 0.08), pool.animate.set_fill(GOLD, 0.085),
                  run_time=1.26)
        self.play(FadeOut(switch), Transform(seats[0], seated((-3.60, -0.61), 1.10)),
                  FadeIn(dim), run_time=0.60)

        warning = safety_sign()
        notice = boxed_label("no beams in eyes", color=TEXT, size=34).move_to(p(0, -2.65))
        notice.box.set_stroke(RED, 3.3).set_fill(RED, 0.14)
        self.at("never shine bright beams", lead=0.67)
        self.play(FadeOut(VGroup(source, pool, seats, night, dim)), run_time=0.58)
        self.play(FadeIn(warning), run_time=0.69)
        self.at("laser pointers into", lead=0.30)
        self.play(FadeIn(notice), warning[2].animate.set_stroke(RED, 10.5), run_time=0.82)

        room_source, eye, rays = safe_ending()
        self.at("concentrated light can", lead=0.22)
        self.play(warning[0].animate.set_fill("#5C343C", 1), run_time=0.73)
        self.at("eye injury", lead=-0.08)
        self.play(swap(VGroup(warning, notice), VGroup(room_source, eye, rays), run_time=1.25))
        self.finish()


class S11Handoff(SpokenScene):
    def construct(self):
        source, side, rays = safe_ending()
        front, _ = wide_eyes(MEDIUM)
        head = brain()
        self.add(source, side, rays, diagram_tag())
        badge = boxed_label("educational exploration only", color=TEXT, size=28,
                            fill_opacity=0.10).move_to(p(-3.58, -3.12))

        self.at("this activity explores")
        self.play(FadeIn(front), FadeIn(head), run_time=1.07)
        self.at("normal eye response", lead=0.28)
        self.play(light_pass(rays), run_time=1.41)
        self.at("a medical check", lead=0.45)
        self.play(FadeIn(badge), run_time=0.75)
        self.at("sleep needs", lead=-0.70)
        self.play(FadeOut(badge), run_time=0.67)

        record = Ledger(
            [("Timing", "?", BLUE), ("Willpower", "?", BLUE)],
            top_left=(3.30, 1.09), title="Observation chart", row_h=0.86, key_w=2.50, width=3.30, size=30,
        )
        sheet = RoundedRectangle(width=3.70, height=3.39, corner_radius=0.22, color=SCLERA,
                                 stroke_width=3, fill_color=SLATE, fill_opacity=1).move_to(p(4.95, 0.26))
        record[0].set_color(TEXT)
        self.at("below your child", lead=0.35)
        self.play(swap(head, VGroup(sheet, record), run_time=1.11))
        self.at("compares timing", lead=0.20)
        self.play(record.reveal(0), run_time=0.55)
        self.at("tries to hold", lead=0.18)
        self.play(record.reveal(1), run_time=0.64)

        self.at("the iris adjusts", lead=0.73)
        self.play(swap(VGroup(sheet, record.everything()), head, run_time=0.69))
        self.play(aperture_change(front, FRONT_PATH, side, CUT_PATH, WIDE), run_time=0.78)
        extra = VGroup(path_rays(WIDE)[0], path_rays(WIDE)[-1])
        self.at("how much light", lead=0.00)
        self.play(Create(extra), layer_light(side, 1), run_time=1.48)

        shapes = seeing()
        self.at("that light helps", lead=0.28)
        self.play(FadeIn(shapes, scale=0.77), run_time=0.87)
        self.play(light_pass(VGroup(*rays, *extra)), run_time=0.84)
        self.at("cues the brain's", lead=0.16)
        ring, orbit, _ = clock_face()
        outward, _ = neural_paths()
        self.play(swap(shapes, VGroup(ring, orbit), run_time=1.02),
                  neural_pass(outward), run_time=1.06)
        self.play(FadeIn(clock_label()), run_time=0.52)
        self.finish()


class S12End(EndCard):
    LINE = "Eyes adjust to brightness and help the brain tell day from night."
