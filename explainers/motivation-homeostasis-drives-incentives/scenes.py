"""Bodily Drives and Outside Rewards, staged as paper cutouts on a tabletop."""

from bp_parts import *
from bp_style import EndCard

# Colour map: BLUE/cyan for bodily state, GOLD/amber for rewards and their
# cues, violet for thoughts, mint for actions, and grey for neutral outlines.
CYAN = BLUE
AMBER = GOLD
VIOLET = "#A888E0"
MINT = "#9AE5C4"
GRAPHITE = "#232730"
INK = "#2F3B4C"
PAPER = "#E3D2AD"
PAPER_EDGE = "#AC956F"
PORCELAIN = "#D8E0E0"

BOOK_AT = (-0.85, -0.25)
HAND_REST = (-2.7, -1.45)
HAND_COVER = (-0.05, -1.25)
HAND_GLASS = (-3.6, 0.75)
HAND_PIE = (0.37, -1.14)
GLASS_AT = (-4.91, 1.93)
PIE_AT = (3.71, -0.05)
QUESTION = "What happens to the pull?"
PREDICT_SCALE = 1.12


def point(x, y):
    return np.array([x, y, 0.0])


def contour(start, *segments, fill=None, line=INK, weight=2.5):
    """Paper silhouettes and prop outlines. Each segment is a line or cubic."""
    shape = VMobject()
    shape.start_new_path(point(*start))
    for segment in segments:
        if len(segment) == 2:
            shape.add_line_to(point(*segment))
        else:
            shape.add_cubic_bezier_curve_to(*(point(*p) for p in segment))
    shape.set_stroke(line, width=weight)
    if fill:
        shape.close_path()
        shape.set_fill(fill, opacity=1)
    return shape


def ellipse(w, h, x, y, fill, line=INK, weight=2):
    return Ellipse(width=w, height=h, fill_color=fill, fill_opacity=1,
                   stroke_color=line, stroke_width=weight).move_to(point(x, y))


def tag(text, x, y, color=CYAN, size=32):
    label = boxed_label(text, color=color, size=size, pad=0.16)
    label.box.set_fill(GRAPHITE, opacity=1)
    return label.move_to(point(x, y)).set_z_index(8)


def desk():
    """Muted graphite mat, cropped by the same inset in every composition."""
    return RoundedRectangle(width=13.48, height=7.46, corner_radius=0.3,
                            stroke_width=1.5, stroke_color="#363D48",
                            fill_color=GRAPHITE, fill_opacity=1).set_z_index(-10)


def workbook(opened=True, close=False):
    """Two framings of the same cream workbook, with the active page toward camera."""
    w, h = (10.55, 5.92) if close else (6.75, 4.65)
    x, y = (-0.55, 0.04) if close else BOOK_AT
    cover = RoundedRectangle(width=w + 0.16, height=h + 0.16, corner_radius=0.19,
                             stroke_width=0, fill_color=PAPER_EDGE, fill_opacity=1).shift(DOWN * 0.09)
    paper = contour((-w / 2, -h / 2 + 0.18),
                    ((-w / 2 + 1, -h / 2 + 0.05), (-1, -h / 2 + 0.04), (0, -h / 2 + 0.13)),
                    ((1, -h / 2 + 0.04), (w / 2 - 1, -h / 2 + 0.05), (w / 2, -h / 2 + 0.18)),
                    (w / 2, h / 2 - 0.06),
                    ((w / 2 - 1, h / 2 + 0.04), (1, h / 2 + 0.04), (0, h / 2 - 0.09)),
                    ((-1, h / 2 + 0.04), (-w / 2 + 1, h / 2 + 0.04), (-w / 2, h / 2 - 0.06)),
                    fill=PAPER, line=PAPER_EDGE)
    if opened:
        binding = VGroup(
            Line(point(0, h / 2 - 0.09), point(0, h / 2 - 0.28)),
            Line(point(0, -h / 2 + 0.13), point(0, -h / 2 + 0.32)),
        ).set_stroke(PAPER_EDGE, width=2.5)
    else:
        paper = RoundedRectangle(width=w, height=h, corner_radius=0.18,
                                 stroke_width=2.5, stroke_color=PAPER_EDGE,
                                 fill_color=PAPER, fill_opacity=1)
        binding = RoundedRectangle(width=0.19, height=h - 0.16, corner_radius=0.06,
                                   stroke_width=0, fill_color=PAPER_EDGE, fill_opacity=1)
        binding.move_to(point(-w / 2 + 0.19, 0))
    return VGroup(cover, paper, binding).move_to(point(x, y)).set_z_index(-5)


def page_turn():
    return contour((-5.62, -2.6), (-0.42, -2.75),
                   ((-0.9, -1.76), (-0.02, 1.64), (0.24, 2.89)),
                   (-5.62, 2.94), fill="#F4E8CD", line=PAPER_EDGE).set_z_index(-3)


def dinner_plate():
    return VGroup(
        ellipse(3.33, 2.47, -4.56, 0.17, "#8B9AA0"),
        ellipse(3.26, 2.41, -4.56, 0.31, PORCELAIN),
        ellipse(2.6, 1.82, -4.56, 0.31, "#BAC8CB", "#9BAEB4"),
        ellipse(2.23, 1.49, -4.56, 0.31, "#CCD6D7", "#B5C3C6", 1.3),
    ).shift(DOWN * 0.4)


def fork():
    stem = contour((-0.07, -0.92), ((-0.11, -0.55), (-0.04, -0.16), (-0.13, 0.13)),
                   ((-0.19, 0.21), (-0.23, 0.3), (-0.23, 0.45)),
                   (0.23, 0.45), ((0.23, 0.3), (0.19, 0.21), (0.13, 0.13)),
                   ((0.04, -0.16), (0.11, -0.55), (0.07, -0.92)),
                   fill="#7A8A94", weight=1.4)
    tines = VGroup(*(Line(point(x, 0.41), point(x, 0.75), color="#7A8A94", stroke_width=4)
                     for x in (-0.21, -0.07, 0.07, 0.21)))
    return VGroup(stem, tines).rotate(-0.98).move_to(point(-4.57, -0.12)).set_z_index(1)


def glass(at=GLASS_AT):
    glass_wall = contour((-0.67, 0.62), (-0.5, -0.67),
                         ((-0.41, -0.87), (0.41, -0.87), (0.5, -0.67)),
                         (0.67, 0.62), fill="#435863", line="#AAC4D1")
    water = contour((-0.58, 0.18), (-0.46, -0.65),
                    ((-0.33, -0.78), (0.33, -0.78), (0.46, -0.65)), (0.58, 0.18),
                    fill="#548B9F", line=CYAN, weight=1.9)
    surface = ellipse(1.16, 0.27, 0, 0.18, "#78B2C3", CYAN, 1.5)
    rim = ellipse(1.34, 0.32, 0, 0.62, "#465C66", "#BDD0D5", 2.2)
    glint = Line(point(-0.5, 0.5), point(-0.38, -0.42), color="#D6F2F5", stroke_width=2)
    return VGroup(glass_wall, water, surface, rim, glint).move_to(point(*at)).set_z_index(2)


def dessert_plate():
    x, y = PIE_AT
    return VGroup(
        ellipse(4.25, 1.55, x, y - 0.65, "#7C898F"),
        ellipse(4.2, 1.47, x, y - 0.52, PORCELAIN),
        ellipse(3.58, 1.1, x, y - 0.49, "#B5C5CA", "#A1B4BB"),
    )


def pie_slice():
    front = contour((-1.25, -0.4), (1.27, 0.1), (1.2, -0.5), (-1.24, -0.94),
                    fill="#B36936", line="#624734")
    filling = contour((-1.24, -0.53), (1.23, -0.05), (1.21, -0.36), (-1.22, -0.81),
                      fill="#9D513B", line="#9D513B", weight=1)
    top = contour((-1.25, -0.4), (0.63, 0.86),
                  ((1.0, 0.82), (1.34, 0.39), (1.27, 0.1)), fill="#DFAC60", line="#805538")
    crust = contour((0.65, 0.84), ((1.11, 0.89), (1.55, 0.38), (1.31, 0.06)),
                    (1.12, 0.1), ((1.15, 0.32), (0.89, 0.66), (0.55, 0.77)),
                    fill="#F3C577", line="#805538")
    lattice = VGroup(
        Line(point(-0.75, -0.06), point(0.85, 0.18)),
        Line(point(-0.37, 0.2), point(0.87, 0.4)),
        Line(point(0.01, 0.43), point(0.82, 0.56)),
        Line(point(-0.13, -0.28), point(0.55, 0.65)),
        Line(point(-0.67, -0.33), point(-0.21, 0.28)),
        Line(point(0.49, -0.16), point(0.91, 0.42)),
    ).set_stroke("#FFE0A1", width=3.4)
    return VGroup(front, filling, top, crust, lattice).move_to(point(*PIE_AT)).set_z_index(1)


def lid():
    dome = contour((-1.94, -0.48),
                   ((-1.87, 0.61), (-1.13, 1.07), (0, 1.08)),
                   ((1.13, 1.07), (1.87, 0.61), (1.94, -0.48)),
                   ((1.24, -0.98), (-1.24, -0.98), (-1.94, -0.48)),
                   fill="#748798", line="#C6D5DA", weight=3)
    shadow = contour((-1.66, -0.61), ((0.3, -0.84), (1.38, 0.19), (0.79, 0.98)),
                     ((1.35, 0.81), (1.88, 0.36), (1.94, -0.48)),
                     ((1.24, -0.98), (-0.96, -0.99), (-1.66, -0.61)),
                     fill="#596A7D", line="#596A7D", weight=1)
    shine = contour((-1.55, -0.2), ((-1.35, 0.41), (-0.87, 0.66), (-0.38, 0.74)),
                    line="#A6BAC2", weight=5)
    knob = ellipse(0.63, 0.34, 0, 1.18, "#647786", "#C6D5DA")
    return VGroup(dome, shadow, shine, knob).shift(point(PIE_AT[0], PIE_AT[1] + 0.08)).set_z_index(3)


def hand(at=HAND_REST, angle=0):
    paper = contour((-1.46, -0.66), (-0.94, -0.22),
                    ((-0.63, 0.01), (-0.59, 0.25), (-0.23, 0.38)),
                    ((0.08, 0.45), (0.65, 0.58), (1.04, 0.59)),
                    ((1.29, 0.61), (1.35, 0.48), (1.16, 0.39)),
                    (0.57, 0.23), (1.31, 0.37),
                    ((1.55, 0.4), (1.62, 0.22), (1.4, 0.14)),
                    (0.67, -0.05), (1.2, 0.03),
                    ((1.41, 0.05), (1.42, -0.11), (1.22, -0.17)),
                    (0.55, -0.33), (0.9, -0.29),
                    ((1.05, -0.31), (1.05, -0.47), (0.85, -0.49)),
                    (0.21, -0.57), ((-0.14, -0.63), (-0.39, -0.58), (-0.7, -0.78)),
                    (-1.0, -0.96), fill=MINT, line="#396656", weight=2.8)
    thumb = contour((-0.49, 0.24), ((-0.39, 0.65), (-0.25, 0.77), (-0.12, 0.72)),
                    ((0.03, 0.65), (0.05, 0.49), (0.12, 0.35)),
                    ((-0.09, 0.29), (-0.15, 0.15), (-0.06, -0.07)),
                    (-0.45, -0.04), fill=MINT, line="#4B806F", weight=2.5)
    cuff = contour((-1.55, -0.61), (-1.16, -0.4), (-0.65, -0.82), (-1.04, -1.02),
                   fill="#4F6173", line=INK)
    return VGroup(thumb, paper, cuff).rotate(angle).move_to(point(*at)).set_z_index(5)


def scent():
    """A curl carries the cue from the pie leftward toward the reaching hand."""
    stronger = contour((3.62, 0.69), ((3.64, 1.44), (2.33, 1.29), (2.62, 1.89)),
                       ((2.86, 2.33), (1.86, 2.25), (1.03, 1.74)),
                       ((0.42, 1.36), (-0.24, 0.81), (-0.99, 0.84)),
                       line=AMBER, weight=6.6)
    softer = contour((4.12, 0.65), ((4.18, 1.13), (3.34, 1.43), (3.1, 1.7)),
                     ((2.86, 1.99), (3.06, 2.19), (3.4, 2.13)),
                     line="#E8BD73", weight=3.6)
    return VGroup(stronger, softer).set_z_index(2)


def predict_close(mob):
    return mob.scale(PREDICT_SCALE, about_point=point(0.68, 0.25))


def covered_table(covered=True):
    """The exact cut shared by the question, thinking hold, and answer."""
    return (desk(), *(
        predict_close(mob) for mob in (workbook(), dessert_plate(), lid() if covered else pie_slice(),
                                      hand(HAND_COVER), tag("Full", -2.89, 1.24))
    ))


def prediction():
    return question_card(QUESTION, y=2.76, size=42, color=WHITE).move_to(point(-1.1, 2.83)).set_z_index(8)


def gauge(value, x, y, length=3.1, width=0.97, safe=False):
    """Unnumbered schematic strip. Its fill and marker share one position."""
    track = RoundedRectangle(width=width, height=length, corner_radius=0.2,
                             fill_color=INK, fill_opacity=1, stroke_color="#657888",
                             stroke_width=2.5).move_to(point(x, y))
    base = y - length / 2 + 0.23
    span = length - 0.46

    def level():
        h = max(0.02, value.get_value() * span)
        return Rectangle(width=0.65 * width, height=h, stroke_width=0,
                         fill_color="#569FB7", fill_opacity=1).move_to(point(x, base + h / 2))

    fill = always_redraw(level)
    static = VGroup(track, fill)
    if safe:
        band = RoundedRectangle(width=0.88 * width, height=0.54, corner_radius=0.11,
                                fill_color="#74C2CE", fill_opacity=0.3,
                                stroke_color=CYAN, stroke_width=2.8)
        static.add(band.move_to(point(x, base + 0.65 * span)))
    marker = always_redraw(lambda: RoundedRectangle(
        width=0.76 * width, height=0.18, corner_radius=0.07, fill_color=CYAN, fill_opacity=1,
        stroke_color="#C8F4F7", stroke_width=1.6,
    ).move_to(point(x, base + value.get_value() * span)))
    static.add(marker)
    return static


def schematic(at=(3.5, -2.26)):
    return scope_tag(size=28, color=INK).move_to(point(*at)).set_z_index(6)


def shore():
    sky = RoundedRectangle(width=9.5, height=4.96, corner_radius=0.2,
                           fill_color="#435C77", fill_opacity=1, stroke_width=0)
    sand = contour((-4.72, -2.32), (-4.72, -0.14),
                   ((-2.62, 0.12), (-0.91, -0.18), (0.72, 0.07)),
                   ((2.15, 0.32), (3.65, 0.53), (4.72, 0.72)),
                   (4.72, -2.32), fill="#C1A879", line="#C1A879")
    sea = contour((-4.72, 0.91), (4.72, 0.91), (4.72, 0.72),
                  ((3.65, 0.53), (2.15, 0.32), (0.72, 0.07)),
                  ((-0.91, -0.18), (-2.62, 0.12), (-4.72, -0.14)),
                  fill="#518698", line="#9AD3D9")
    horizon = Line(point(-4.69, 0.94), point(4.69, 0.94), color="#E3EFDA", stroke_width=5)
    glow = ellipse(7.45, 0.37, 0.42, 1.04, "#7A9EA8", "#7A9EA8", 0)
    return VGroup(sky, sand, sea, glow, horizon).shift(LEFT * 0.55)


def hatchling():
    shell = ellipse(0.77, 1.03, 0, 0, "#3E766C", "#294C49")
    scute = ellipse(0.49, 0.72, 0, 0, "#689D83", "#9FC6A3")
    head = ellipse(0.34, 0.41, 0, 0.55, MINT, "#3E766C")
    eyes = VGroup(Dot(point(-0.1, 0.65), radius=0.035, color=INK),
                  Dot(point(0.1, 0.65), radius=0.035, color=INK))
    left = ellipse(0.25, 0.61, 0, 0, "#78AE91", "#3E766C").rotate(0.89).move_to(point(-0.42, 0.14))
    right = ellipse(0.25, 0.61, 0, 0, "#78AE91", "#3E766C").rotate(-0.89).move_to(point(0.42, 0.14))
    rear = VGroup(ellipse(0.29, 0.42, -0.27, -0.37, "#78AE91", "#3E766C"),
                  ellipse(0.29, 0.42, 0.27, -0.37, "#78AE91", "#3E766C"))
    return VGroup(left, right, rear, shell, scute, head, eyes).set_z_index(4)


def brain(x, y, scale=1):
    brain_shape = contour((-0.72, -0.05),
                          ((-1.02, 0.15), (-0.82, 0.53), (-0.52, 0.57)),
                          ((-0.39, 0.83), (-0.04, 0.83), (0.1, 0.68)),
                          ((0.44, 0.83), (0.73, 0.62), (0.73, 0.44)),
                          ((1.01, 0.39), (1.01, -0.07), (0.7, -0.18)),
                          ((0.65, -0.48), (0.32, -0.59), (0.17, -0.38)),
                          ((-0.15, -0.49), (-0.48, -0.39), (-0.53, -0.21)),
                          ((-0.64, -0.21), (-0.71, -0.15), (-0.72, -0.05)),
                          fill="#5A899D", line=INK)
    crease = contour((-0.45, 0.34), ((-0.24, 0.46), (-0.18, 0.25), (-0.12, 0.16)),
                     ((0.1, 0.02), (0.12, 0.45), (0.38, 0.43)),
                     ((0.58, 0.44), (0.47, 0.13), (0.65, 0.08)), line="#C5EEF2")
    return VGroup(brain_shape, crease).scale(scale).move_to(point(x, y))


def wave_dot(at):
    return VGroup(Dot(at, radius=0.22, color="#2C556C"),
                  Circle(radius=0.16, stroke_width=2.4, stroke_color=CYAN).move_to(at),
                  Dot(at, radius=0.085, color="#B6F2FF")).set_z_index(6)


def impulse(start, end, bend=0):
    path = contour(start, ((start[0] + (end[0] - start[0]) / 3, start[1] + bend),
                           (end[0] - (end[0] - start[0]) / 3, end[1] + bend), end))
    return wave_dot(point(*start)), path


def stomach():
    shell = contour((-0.55, 1.38), (-0.11, 1.4),
                    ((-0.16, 0.9), (-0.12, 0.56), (0.13, 0.55)),
                    ((0.32, 0.9), (1.29, 0.9), (1.42, 0.12)),
                    ((1.63, -0.94), (0.45, -1.42), (-0.36, -1.3)),
                    ((-0.95, -1.23), (-0.98, -0.89), (-1.24, -1.12)),
                    (-1.51, -0.87),
                    ((-1.14, -0.38), (-0.77, -0.83), (-0.51, -0.53)),
                    ((-0.29, -0.28), (-0.24, 0.09), (-0.45, 0.51)),
                    ((-0.56, 0.76), (-0.6, 1.07), (-0.55, 1.38)),
                    fill="#729A9E", line=INK, weight=3)
    contents = contour((-0.47, -0.76),
                       ((-0.11, -0.13), (0.78, -0.39), (1.26, -0.12)),
                       ((1.16, -0.88), (0.38, -1.18), (-0.38, -1.1)),
                       ((-0.74, -1.06), (-0.72, -0.98), (-0.47, -0.76)),
                       fill=CYAN, line="#547C90")
    return shell.shift(LEFT * 1.85), contents.shift(LEFT * 1.85)


def fat_store():
    tiles = VGroup()
    for x, y in [(-0.6, 0.49), (0.15, 0.57), (0.75, 0.22), (-0.76, -0.19),
                 (0.03, -0.12), (0.69, -0.48), (-0.42, -0.75)]:
        tiles.add(ellipse(0.88, 0.82, x, y, "#74A4AC", INK, 2.2))
        tiles.add(ellipse(0.55, 0.47, x + 0.06, y + 0.035, "#A5CAD0", "#A5CAD0", 0))
    return tiles.scale(1.45).move_to(point(-2.9, 0.08))


MOUTH = (-3.66, -0.16)
GUT = (0.38, -0.58)
MOUSE_BRAIN = (-2.55, 0.48)


def mouse():
    tail = contour((2.23, -0.32), ((4.3, -1.26), (3.85, 0.71), (2.84, 1.01)),
                   ((2.33, 1.15), (2.44, 1.61), (2.83, 1.53)), line="#747184", weight=6)
    body = contour((-3.87, -0.23), ((-3.65, -0.69), (-2.09, -0.57), (-1.38, -0.83)),
                   ((-0.36, -1.45), (1.74, -1.11), (2.42, -0.56)),
                   ((2.84, -0.2), (2.42, 0.85), (1.68, 1.17)),
                   ((0.64, 1.71), (-0.46, 1.22), (-1.18, 1.11)),
                   ((-1.67, 1.05), (-2.02, 1.22), (-2.48, 1)),
                   ((-3.04, 0.76), (-3.14, 0.32), (-3.87, -0.23)),
                   fill="#9AA4AE", line=INK, weight=3.5)
    ear = ellipse(0.79, 0.89, -1.78, 1.07, "#A8B2BA")
    inner = ellipse(0.47, 0.56, -1.78, 1.07, "#BEC6C8", "#B7C5C9")
    nose = ellipse(0.2, 0.24, -3.84, -0.2, INK)
    eye = Dot(point(-3.02, 0.39), color=INK, radius=0.08)
    feet = VGroup(ellipse(0.63, 0.26, -1.55, -0.89, "#8595A3"),
                  ellipse(0.85, 0.28, 1.48, -1.07, "#8595A3"))
    brain_icon = brain(*MOUSE_BRAIN, scale=0.35)
    digestive = contour((0.88, -0.33), ((0.46, 0.09), (-0.01, -0.35), (0.48, -0.43)),
                        ((0.9, -0.48), (0.9, -0.7), (0.54, -0.77)),
                        ((0.14, -0.84), (0.09, -0.51), (-0.17, -0.58)),
                        line="#527E92", weight=6)
    gut_region = ellipse(1.51, 0.92, 0.38, -0.44, "#91A6B0", "#758F9C", 1.3)
    picture = VGroup(tail, feet, body, ear, inner, nose, eye, gut_region, digestive, brain_icon)
    picture.gut_region = gut_region
    return picture


def person():
    torso = contour((-1.11, -1.74), (-0.85, -0.39),
                    ((-0.8, -0.06), (-0.45, 0.02), (-0.31, 0.1)),
                    (-0.25, 0.49), (0.25, 0.49), (0.31, 0.1),
                    ((0.45, 0.02), (0.8, -0.06), (0.85, -0.39)),
                    (1.11, -1.74), fill="#8396A3", line=INK, weight=3)
    head = ellipse(1.08, 1.39, 0, 0.99, "#8396A3", INK, 3)
    return VGroup(torso, head).scale(1.16).shift(LEFT * 1.02)


def thought():
    cloud = contour((-0.77, -0.23), ((-1.2, -0.22), (-1.25, 0.35), (-0.84, 0.49)),
                    ((-0.73, 0.83), (-0.42, 0.91), (-0.14, 0.74)),
                    ((0.18, 1.03), (0.73, 0.84), (0.77, 0.49)),
                    ((1.25, 0.31), (1.16, -0.23), (0.76, -0.33)),
                    ((0.41, -0.53), (-0.24, -0.49), (-0.77, -0.23)),
                    fill=VIOLET, line="#624D84")
    trails = VGroup(ellipse(0.23, 0.2, 0.39, -0.68, VIOLET, "#624D84"),
                    ellipse(0.14, 0.13, 0.14, -0.88, VIOLET, "#624D84"))
    return VGroup(cloud, trails).move_to(point(2.48, 0.82))


class S00Hook(SpokenScene):
    def construct(self):
        mat, plate, dessert, pie = desk(), dinner_plate(), dessert_plate(), pie_slice()
        utensil = fork().shift(point(0.25, 0.34)).rotate(0.16)
        fingers = hand((-2.75, -0.47), 2.9)
        aroma = scent()
        self.add(mat, plate, dessert, pie, utensil, fingers, glass(), aroma[1])
        self.at("Why reach for pie")
        self.play(utensil.animate.shift(point(-0.25, -0.34)).rotate(-0.16),
                  Transform(fingers, hand((-2.57, -1.35), 0.05)), run_time=1.38)
        self.at("Dinner is over")
        self.play(Transform(fingers, hand((-1.87, -1.23))), run_time=1.24)
        self.at("the warm pie")
        self.play(Create(aroma[0]), run_time=1.8)
        self.at("back to the table")
        self.play(Transform(fingers, hand((-1.18, -1.22))), run_time=1.55)
        self.at("Motivation helps explain")
        book = workbook(opened=False)
        self.play(FadeIn(book, shift=UP * 0.58), FadeOut(plate), FadeOut(utensil), run_time=1.35)
        self.at("an action starts")
        self.play(Transform(fingers, hand((-0.8, -1.23))), run_time=0.92)
        self.at("where it takes you")
        self.play(Transform(fingers, hand((-0.36, -1.25))), run_time=1.1)
        self.at("you keep going")
        self.play(Transform(fingers, hand(HAND_COVER)), run_time=0.9)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Motivation: Homeostasis, Drives, Arousal and Incentives"
    TITLE = "Bodily Drives and Outside Rewards"

    def construct(self):
        mat, book = desk(), workbook(opened=False)
        dessert, pie, aroma, fingers = dessert_plate(), pie_slice(), scent(), hand(HAND_COVER)
        title = fit_text(self.TITLE, max_w=11.3, size=56, min_size=43, font=TITLE_FONT)
        title.move_to(point(-0.45, 2.91)).set_z_index(8)
        self.add(mat, book, dessert, pie, aroma, fingers, glass())
        self.play(FadeIn(title), Transform(fingers, hand(HAND_REST)), FadeOut(aroma), run_time=0.55)
        self.wait(0.85)
        self.play(FadeOut(title), Transform(book, workbook()), run_time=0.6)


class S02Instinct(SpokenScene):
    def construct(self):
        book, unfolded, turtle = workbook(close=True), shore(), hatchling()
        landscape = unfolded.copy().stretch(0.17, 1, about_edge=DOWN)
        turtle.scale(1.63).rotate(0.65).move_to(point(-3.42, -1.35))
        self.add(desk(), book, landscape)
        self.at("Some actions start")
        self.play(Transform(landscape, unfolded), run_time=1.48)
        self.at("cue sets off")
        glow, horizon = landscape[-2:]
        self.play(glow.animate.stretch(2.2, 1).set_fill("#A4B6A8"),
                  horizon.animate.set_stroke("#F3FBE7", width=8), run_time=1.44)
        self.at("animal never had")
        self.play(FadeIn(turtle, shift=UP * 0.21), run_time=1.45)
        self.at("newly hatched sea turtle")
        self.play(Rotate(turtle, angle=-1.82), run_time=1.12)
        self.at("heads toward")
        travel = contour((-3.42, -1.35), ((-2.56, -1.16), (-1.76, -0.88), (-0.55, -0.58)))
        trail = travel.copy().shift(point(-0.48, -0.16)).set_stroke(MINT, width=6)
        self.play(MoveAlongPath(turtle, travel), Create(trail), run_time=3.24, rate_func=linear)
        self.at("being shown the way")
        self.play(turtle.animate.move_to(point(0.37, -0.31)), FadeOut(trail), run_time=1.55)
        self.at("That unlearned pattern")
        self.play(turtle.animate.move_to(point(1.54, 0.18)).rotate(0.15), run_time=1.8)
        label = place_label(tag("Instinct", 0, 0, MINT, size=36), turtle, dirs=(UP,), buff=0.42)
        self.at("species is an instinct", lead=0.35)
        self.play(FadeIn(label), run_time=0.4)
        folded = landscape.copy().stretch(0.03, 1, about_edge=DOWN).set_opacity(0)
        self.wait(1.6)
        self.play(FadeOut(label), run_time=0.24)
        self.play(FadeOut(turtle, shift=DOWN * 0.25), Transform(landscape, folded), run_time=0.62)
        self.remove(landscape)
        self.finish()


class S03Homeostasis(SpokenScene):
    def construct(self):
        temperature = ValueTracker(0.65)
        strip = gauge(temperature, -1.75, 0.0, length=3.65, safe=True)
        fingers = hand((-4.39, -1.61), 0.44)
        name = tag("Temperature", -1.75, 2.24)
        safe_range = tag("Safe range", 0.67, 0.54)
        self.add(desk(), workbook(close=True), fingers)
        self.at("Think about your own body")
        self.play(FadeIn(strip), run_time=0.72)
        self.at("cold air")
        self.play(temperature.animate.set_value(0.52), FadeIn(name), FadeIn(schematic()), run_time=1.83)
        self.at("your temperature drops")
        self.play(temperature.animate.set_value(0.13), run_time=1.58)
        self.at("shivering makes heat")
        original = fingers.get_center().copy()
        shiver = UpdateFromAlphaFunc(
            fingers, lambda mob, a: mob.move_to(original + UP * (0.052 * np.sin(8 * TAU * a) * np.sin(PI * a))),
        )
        shiver_marks = VGroup(
            contour((-5.35, -1.16), ((-5.48, -1.02), (-5.47, -0.85), (-5.38, -0.72)),
                    line="#427C95", weight=3.5),
            contour((-5.05, -0.94), ((-5.13, -0.83), (-5.13, -0.71), (-5.07, -0.59)),
                    line="#427C95", weight=3.5),
        )
        self.play(shiver, temperature.animate.set_value(0.33),
                  Succession(FadeIn(shiver_marks), FadeOut(shiver_marks)), run_time=1.3)
        self.at("bring it back up")
        self.play(temperature.animate.set_value(0.64), run_time=1.72)
        self.at("That correction")
        feedback = tag("Negative feedback", 1.76, -0.5, size=34)
        self.play(FadeIn(feedback), run_time=0.65)
        self.at("Keeping conditions like")
        self.play(swap(feedback, safe_range, run_time=0.92))
        self.at("body water")
        self.play(strip[2].animate.set_fill(CYAN, opacity=0.62), run_time=0.62)
        self.at("in a safe range")
        self.play(strip[2].animate.set_fill("#74C2CE", opacity=0.3), run_time=1.08)
        homeostasis = tag("Homeostasis", 1.03, 0.54, size=34)
        self.at("called homeostasis")
        self.play(swap(safe_range, homeostasis, run_time=0.82))
        self.finish()


class S04ThirstDrive(SpokenScene):
    def construct(self):
        mat, book = desk(), workbook(close=True)
        water, concentration = ValueTracker(0.77), ValueTracker(0.27)
        water_strip = gauge(water, -3.61, 0, length=3.56)
        blood_strip = gauge(concentration, -0.24, 0, length=3.56)
        water_label = tag("Body water", -3.61, 2.25, size=30)
        blood_label = tag("Blood concentration", -0.11, 2.25, size=30)
        scale_note = schematic()
        self.add(mat, book, water_strip, scale_note)
        self.at("Losing water through sweat")
        self.play(water.animate.set_value(0.62), FadeIn(water_label), run_time=1.35)
        self.at("concentrates dissolved substances")
        self.play(FadeIn(blood_strip), water.animate.set_value(0.42),
                  concentration.animate.set_value(0.51), run_time=1.26)
        self.at("substances in the blood")
        self.play(FadeIn(blood_label), water.animate.set_value(0.24),
                  concentration.animate.set_value(0.81), run_time=2.12)
        detector = brain(2.85, 0.45, scale=1.3)
        self.at("Brain sensors detect")
        self.play(FadeIn(detector), run_time=0.57)
        signal, path = impulse((0.28, 0.83), (2.85, 0.45), bend=0.47)
        self.at("detect that rise")
        self.play(MoveAlongPath(signal, path), run_time=1.23, rate_func=linear)
        fingers, cup = hand(HAND_REST), glass()
        self.at("trigger the urge")
        self.play(FadeOut(water_strip), FadeOut(blood_strip), FadeOut(signal), FadeOut(detector),
                  FadeOut(water_label), FadeOut(blood_label), FadeOut(scale_note), run_time=0.36)
        self.play(Transform(book, workbook()), FadeIn(cup), FadeIn(fingers), run_time=1.37)
        urge_arrow = Arrow(point(-0.05, 0.69), point(-2.51, -0.56), buff=0,
                           color=CYAN, stroke_width=6, max_tip_length_to_length_ratio=0.12)
        self.at("That urge is")
        self.play(GrowArrow(urge_arrow), run_time=0.6)
        thirst = tag("Thirst", -0.74, 1.22, size=34)
        self.at("is thirst")
        self.play(FadeIn(thirst), Transform(fingers, hand((-3.09, -0.66), 1.47)), run_time=1.3)
        self.at("urge that pushes you")
        self.play(Transform(fingers, hand(HAND_GLASS, 2.06)), FadeOut(urge_arrow), run_time=1.71)
        self.at("bodily need is")
        drive = tag("Drive", -0.74, 1.22, size=34)
        self.play(swap(thirst, drive, run_time=0.75))
        self.play(cup.animate.shift(point(0.83, 0.54)).rotate(-0.11),
                  fingers.animate.shift(point(0.3, 0.27)), run_time=0.92)
        self.finish()


class S05Incentive(SpokenScene):
    def construct(self):
        mat, book = desk(), workbook()
        cup = glass().shift(point(0.83, 0.54)).rotate(-0.11)
        fingers = hand(HAND_GLASS, 2.06).shift(point(0.3, 0.27))
        drive = tag("Drive", -0.74, 1.22, size=34)
        dessert, pie, aroma = dessert_plate(), pie_slice(), scent()
        full = tag("Full", -2.89, 1.24)
        self.add(mat, book, cup, fingers, drive)
        self.at("After dinner")
        self.play(Transform(cup, glass()), Transform(fingers, hand(HAND_GLASS, 2.06)),
                  FadeOut(drive), run_time=1.05)
        self.at("fullness can quiet hunger")
        self.play(Transform(fingers, hand(HAND_REST)), FadeIn(full), run_time=1.44)
        self.at("a reward in your surroundings")
        self.play(FadeIn(dessert), FadeIn(pie), run_time=0.72)
        self.at("still draws you in")
        self.play(LaggedStart(*(Create(curl) for curl in aroma), lag_ratio=0.25),
                  Transform(fingers, hand((-1.8, -1.34))), run_time=2.15)
        incentive = tag("Incentive", 1.38, 2.83, AMBER, size=34)
        self.at("That outside pull")
        self.play(FadeIn(incentive), run_time=0.67)
        self.at("is an incentive")
        self.play(Transform(fingers, hand((-1.18, -1.3))), run_time=0.98)
        self.at("A drive pushes")
        self.play(FadeOut(incentive), FadeOut(aroma), FadeOut(full), run_time=0.48)
        toward_glass = Arrow(point(-0.11, -0.94), point(-4.31, 1.24), buff=0,
                             color=CYAN, stroke_width=6, max_tip_length_to_length_ratio=0.09)
        drive_return = tag("Drive", -1.24, 1.62, size=34)
        self.play(GrowArrow(toward_glass), FadeIn(drive_return),
                  Transform(fingers, hand((-2.77, -1.15), 2.6)), run_time=1.35)
        self.at("bodily need")
        self.play(FadeOut(toward_glass), FadeOut(drive_return), run_time=0.48)
        self.at("An incentive can pull")
        aroma = scent()
        self.play(LaggedStart(*(Create(curl) for curl in aroma), lag_ratio=0.25),
                  FadeOut(cup), Transform(fingers, hand((-1.18, -1.29))), run_time=1.82)
        self.at("even when that need is met")
        self.play(FadeIn(full), Transform(fingers, hand(HAND_COVER)), run_time=1.56)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        mat, book, dessert, pie, fingers, full = covered_table(covered=False)
        aroma, dome = predict_close(scent()), predict_close(lid())
        self.add(mat, book, dessert, pie, fingers, full, aroma)
        self.at("Picture the pie again")
        self.play(Transform(fingers, predict_close(hand((0.26, -1.14), 0.12))), run_time=1.2)
        self.at("still full")
        self.play(Transform(fingers, predict_close(hand(HAND_COVER))), run_time=0.9)
        self.at("someone lowers a lid")
        dome.shift(UP * 1.36)
        self.play(FadeIn(dome, shift=DOWN * 0.57), run_time=1.05)
        self.at("traps the smell")
        self.play(dome.animate.shift(DOWN * 0.8), FadeOut(aroma), run_time=1.72)
        self.at("pie is out of sight")
        self.play(dome.animate.shift(DOWN * 0.56), FadeOut(pie), run_time=1.01)
        self.at("Your body has the same")
        reserves = predict_close(tag("Same energy reserves", -1.65, 0.38, size=33))
        self.play(FadeIn(reserves), run_time=0.85)
        self.at("What happens to the pie's pull")
        self.play(FadeIn(prediction(), shift=UP * 0.24), run_time=1.15)
        self.at("those cues disappear", lead=-0.26)
        self.play(FadeOut(reserves), run_time=self.narration_s - self.elapsed() + 0.4, rate_func=linear)
        self.finish()


class S07Think(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*covered_table(), prediction())
        self.wait(4.5)


class S08HungerCues(SpokenScene):
    def construct(self):
        mat, book, dessert, dome, fingers, full = covered_table()
        question = prediction()
        self.add(mat, book, dessert, dome, fingers, full, question)
        self.at("The pie can lose")
        self.play(FadeOut(question), Transform(fingers, predict_close(hand((-1.03, -1.35)))),
                  run_time=0.72)
        self.play(Transform(fingers, predict_close(hand(HAND_REST))), run_time=1.56)
        self.at("Hunger can make")
        hungry = predict_close(tag("Hungry", -2.89, 1.24))
        pie, aroma = predict_close(pie_slice()), predict_close(scent())
        self.add(pie)
        self.play(FadeOut(dome, shift=UP * 1.9), swap(full, hungry, run_time=0.78), run_time=0.78)
        self.at("same cues")
        self.play(LaggedStart(*(Create(curl) for curl in aroma), lag_ratio=0.2),
                  Transform(fingers, predict_close(hand(HAND_PIE))), run_time=1.69)
        self.at("An emptying stomach")
        organ, contents = stomach()
        self.play(FadeOut(hungry), FadeOut(aroma), run_time=0.31)
        self.play(FadeOut(dessert), FadeOut(pie), FadeOut(fingers),
                  Transform(book, workbook(close=True)), FadeIn(organ), FadeIn(contents), run_time=0.51)
        self.play(contents.animate.scale(0.22, about_point=contents.get_bottom()).set_opacity(0),
                  run_time=0.6)
        self.remove(contents)
        self.at("signal meal need")
        meal = tag("Meal need", 2.28, -1.07, size=34)
        signal, path = impulse((-0.27, -0.03), (2.38, 0.25), bend=0.48)
        self.play(MoveAlongPath(signal, path), run_time=1.06, rate_func=linear)
        self.play(FadeIn(meal), run_time=0.38)
        self.at("Over days and weeks")
        stored, receiver = fat_store(), brain(2.79, 0.28, scale=1.35)
        self.play(FadeOut(signal), FadeOut(meal), FadeOut(organ), FadeIn(receiver), run_time=0.45)
        self.play(FadeIn(stored), run_time=0.8)
        self.at("a hormone called leptin")
        bead, path = impulse((-1.45, 0.4), (2.75, 0.28), bend=0.69)
        leptin = tag("Leptin", 0.22, -0.6, size=34)
        self.play(FadeIn(leptin), run_time=0.5)
        self.at("signals roughly how much")
        stored_label = tag("Stored fat", -2.9, -1.83, size=30)
        self.play(MoveAlongPath(bead, path), FadeIn(stored_label, run_time=0.48),
                  run_time=2.7, rate_func=linear)
        self.finish()


class S09EarlyThirst(SpokenScene):
    def construct(self):
        book, cup = workbook(), glass()
        fingers = hand(HAND_GLASS, 2.06)
        self.add(desk(), book, cup, fingers)
        self.at("Thirst can respond")
        self.play(cup.animate.rotate(0.31).shift(point(1.14, 0.76)),
                  fingers.animate.rotate(-0.24).shift(point(0.8, 0.71)), run_time=2.27)
        thirst, concentration = ValueTracker(0.78), ValueTracker(0.8)
        strips = VGroup(gauge(thirst, -3.2, -0.03, length=3.62, width=1.4),
                        gauge(concentration, 0.5, -0.03, length=3.62, width=1.4))
        thirst_label = tag("Thirst", -3.2, 2.19)
        blood_label = tag("Blood concentration", 0.5, 2.19)
        scale_note = schematic()
        self.at("The urge usually eases")
        self.play(FadeOut(cup), FadeOut(fingers), Transform(book, workbook(close=True)),
                  FadeIn(strips), run_time=0.66)
        self.play(FadeIn(thirst_label), FadeIn(blood_label), FadeIn(scale_note),
                  thirst.animate.set_value(0.5), run_time=0.78)
        self.at("within minutes of drinking")
        self.play(thirst.animate.set_value(0.12), run_time=2.72)
        self.at("In mice")
        self.play(FadeOut(thirst_label), FadeOut(blood_label), FadeOut(scale_note), run_time=0.32)
        rodent = mouse()
        self.play(ReplacementTransform(strips, rodent), run_time=0.75)
        self.at("mouth and throat report")
        oral, oral_path = impulse(MOUTH, MOUSE_BRAIN, bend=-0.33)
        amount = tag("Amount swallowed", -1.94, -1.98)
        oral.scale(1.47)
        oral_trace = oral_path.copy().set_stroke(CYAN, width=7)
        self.play(MoveAlongPath(oral, oral_path), Create(oral_trace),
                  FadeIn(amount), run_time=1.65, rate_func=linear)
        self.at("The gut senses")
        self.play(FadeOut(amount), FadeOut(oral), FadeOut(oral_trace),
                  rodent.gut_region.animate.set_fill("#426E83").set_stroke(CYAN, width=4),
                  run_time=0.46)
        gut, gut_path = impulse(GUT, MOUSE_BRAIN, bend=0.05)
        gut.scale(2.12)
        gut_trace = gut_path.copy().set_stroke(CYAN, width=9)
        self.play(FadeIn(gut, scale=0.65), run_time=0.58)
        self.at("concentrated the fluid")
        fluid = tag("Fluid concentration", -1.93, -1.98)
        self.play(FadeIn(fluid), run_time=0.5)
        self.at("and signals the brain")
        self.play(MoveAlongPath(gut, gut_path), Create(gut_trace), run_time=2.15, rate_func=linear)
        self.finish()


class S10OtherMotives(SpokenScene):
    def construct(self):
        book, rodent = workbook(close=True), mouse()
        arrived, trace = impulse(GUT, MOUSE_BRAIN, bend=0.05)
        arrived.scale(2.12).move_to(point(*MOUSE_BRAIN))
        trace.set_stroke(CYAN, width=9)
        rodent.gut_region.set_fill("#426E83").set_stroke(CYAN, width=4)
        fluid = tag("Fluid concentration", -1.93, -1.98)
        self.add(desk(), book, rodent, trace, arrived, fluid)
        self.at("those early signals")
        self.play(FadeOut(fluid), FadeOut(trace),
                  rodent.gut_region.animate.set_fill("#91A6B0").set_stroke("#758F9C", width=1.3),
                  run_time=0.41)
        thirst = ValueTracker(0.77)
        strip = gauge(thirst, 0.12, -1.98, length=1.19)
        urge = tag("Thirst", 1.57, -1.89, size=30)
        scale_note = schematic((3.15, -2.32))
        self.at("signals quiet the urge")
        self.play(FadeIn(strip), FadeIn(urge), FadeIn(scale_note), run_time=0.5)
        self.play(thirst.animate.set_value(0.16), FadeOut(arrived), run_time=1.3)
        self.at("Other motives mix")
        turn = page_turn()
        silhouette = person()
        self.play(FadeOut(rodent), FadeOut(strip), FadeOut(urge), FadeOut(scale_note),
                  GrowFromEdge(turn, LEFT), run_time=0.92)
        self.at("body signals and outside cues")
        folded = turn.copy().stretch(0.03, 0, about_edge=RIGHT).set_opacity(0)
        self.play(Transform(turn, folded), GrowFromEdge(silhouette, DOWN), run_time=1.56)
        self.remove(turn)
        desire = tag("Sexual desire", -1.02, 2.32, WHITE, size=34)
        self.at("In humans")
        self.play(FadeIn(desire), run_time=0.53)
        self.at("sex hormones prepare")
        env_hormone = tag("Sex hormones", -3.46, 1.34, size=30)
        hormone, path = impulse((-3.56, 0.52), (-0.88, -0.36), bend=-0.25)
        self.play(FadeIn(env_hormone), MoveAlongPath(hormone, path), run_time=2.04)
        self.play(FadeOut(hormone), FadeOut(env_hormone), run_time=0.48)
        self.at("External cues")
        external = Arrow(point(-4.54, -0.18), point(-2.26, -0.31), buff=0,
                         color=AMBER, stroke_width=7, max_tip_length_to_length_ratio=0.12)
        external_label = tag("External cues", -3.83, -1.02, AMBER, size=30)
        self.play(GrowArrow(external), FadeIn(external_label), run_time=0.83)
        self.at("fantasy")
        bubble = thought()
        fantasy = tag("Fantasy", 2.59, -0.63, VIOLET, size=30)
        self.play(FadeIn(bubble, shift=LEFT * 0.18), FadeIn(fantasy), run_time=0.78)
        self.at("learned associations")
        learned = tag("Learned associations", 2.59, -0.63, VIOLET, size=30)
        self.play(swap(fantasy, learned, run_time=0.86))
        self.at("cultural norms")
        norms = tag("Cultural norms", -3.83, -1.02, AMBER, size=30)
        self.play(swap(external_label, norms, run_time=0.84))
        self.at("can shape sexual desire")
        self.play(bubble.animate.shift(LEFT * 0.32), external.animate.shift(RIGHT * 0.27), run_time=1.32)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        book, fingers = workbook(close=True), hand((-3.67, -1.04), 0.1)
        alertness = ValueTracker(0.31)
        strip = gauge(alertness, 0.46, -0.08, length=3.6)
        alertness_label = tag("Alertness", 0.46, 2.26, size=34)
        scale_note = schematic()
        self.add(desk(), book, fingers)
        self.at("Your alertness can")
        self.play(FadeIn(strip), FadeIn(scale_note), run_time=0.7)
        self.play(alertness.animate.set_value(0.19), FadeIn(alertness_label), run_time=1.18)
        self.at("That level of alertness")
        arousal = tag("Arousal", 2.62, 0.7, size=34)
        self.play(FadeIn(arousal), run_time=0.7)
        self.at("A bored person")
        self.play(Transform(fingers, hand((-3.51, -0.98), 0.13)), run_time=0.87)
        self.at("seek stimulation")
        self.play(Transform(fingers, hand((-2.72, -1.15), -0.17)), run_time=1.56)
        self.at("Back at the table")
        dessert, pie, aroma = dessert_plate(), pie_slice(), scent()
        full = tag("Full", -2.89, 1.24)
        self.play(FadeOut(strip), FadeOut(alertness_label), FadeOut(arousal), FadeOut(scale_note),
                  run_time=0.36)
        self.play(Transform(book, workbook()), FadeIn(dessert), FadeIn(pie),
                  Transform(fingers, hand(HAND_REST)), run_time=0.68)
        self.play(FadeIn(full), run_time=0.38)
        self.at("the smell can draw you")
        self.play(LaggedStart(*(Create(curl) for curl in aroma), lag_ratio=0.22),
                  Transform(fingers, hand((-1.48, -1.2))), run_time=1.45)
        self.at("while you're full")
        self.play(Transform(fingers, hand((-0.87, -1.22))), run_time=0.75)
        self.at("Ask how you feel")
        self.play(Transform(fingers, hand(HAND_COVER)), run_time=0.91)
        self.at("what draws you")
        self.play(Transform(fingers, hand(HAND_PIE)), run_time=0.97)
        self.finish()


class S12End(EndCard):
    LINE = "Bodily needs push, and rewards can pull without a shortage."
