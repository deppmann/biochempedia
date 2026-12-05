"""Schematic sensory pathways for Skin, Taste, and Smell: Separate Signals.

TEAL: mechanical touch. ORANGE: temperature. RED: potential damage.
GOLD: taste. GREEN: smell. WHITE: brain and its combined output.
"""

from bp_parts import *


ORANGE = "#FFAB58"
SKIN = "#674C59"
SKIN_EDGE = "#B28A97"
TISSUE = "#4A394B"
BODY = "#374B5E"
EDGE = "#829BAE"
CAVITY = "#242C3B"
WHITE = "#F7F9FF"
HUB = (4.63, 2.04)
HUB_IN = (3.72, 1.90)
CHILI_AT = (-4.57, -0.65)
SMELL_AT = (-1.86, 1.08)
QUESTION = "Chili heat: another basic taste?"
CHOICES = ("basic taste", "other mouth cue")


def p(x, y):
    return np.array([x, y, 0.0])


def outline(start, segments, stroke, fill=None, width=2.5, opacity=1):
    shape = VMobject()
    shape.start_new_path(p(*start))
    for segment in segments:
        if len(segment) == 2:
            shape.add_line_to(p(*segment))
        else:
            x1, y1, x2, y2, x, y = segment
            shape.add_cubic_bezier_curve_to(p(x1, y1), p(x2, y2), p(x, y))
    shape.set_stroke(stroke, width)
    if fill:
        shape.close_path()
        shape.set_fill(fill, opacity)
    return shape


def route(points, color, width=4, opacity=0.54):
    track = VMobject().set_points_smoothly([p(*point) for point in points])
    return track.set_stroke(color, width, opacity)


def packets(track, color, seconds=2.2, count=3, strength=1, size=0.115, particles=False):
    """Transmit a short wave on a nerve, or carry individual chemical particles."""
    path = track.copy()
    signals = VGroup(*[
        VGroup(VMobject().set_cap_style(CapStyleType.ROUND),
               VMobject().set_cap_style(CapStyleType.ROUND),
               Dot(radius=size * (1 if particles else 1.43), color=color))
        for _ in range(count)
    ])

    def advance(group, alpha):
        for index, (halo, tail, tip) in enumerate(group):
            u = alpha * (1 + 0.18 * (count - 1)) - index * 0.18
            life = min(max(u / 0.055, 0), max((1 - u) / 0.055, 0), 1)
            u = np.clip(u, 0, 1)
            if not particles:
                halo.pointwise_become_partial(path, max(0, u - 0.23), min(1, u + 0.01))
                halo.set_stroke(color, width=49 * strength, opacity=0.65 * life * strength)
                tail.pointwise_become_partial(path, max(0, u - 0.16), min(1, u + 0.01))
                tail.set_stroke(color, width=21 * strength, opacity=0.95 * life * strength)
            point = path.point_from_proportion(u)
            if particles:
                point = point + UP * ((index % 3) - 1) * 0.1 * np.sin(PI * u)
            tip.move_to(point).set_opacity(life * strength)

    advance(signals, 0)
    return UpdateFromAlphaFunc(signals, advance, run_time=seconds, rate_func=linear, remover=True)


def excite(area, color, seconds=1, amount=0.62):
    """Show the tissue currently receiving the stimulus."""
    return area.animate(rate_func=there_and_back, run_time=seconds).set_fill(color, amount)


def brain():
    """Fixed schematic brain hub in every view."""
    brain_shape = outline((-0.88, -0.12), [
        (-1.01, 0.20, -0.78, 0.61, -0.53, 0.61),
        (-0.30, 0.90, 0.24, 0.92, 0.46, 0.68),
        (0.83, 0.65, 1.03, 0.30, 0.94, 0.00),
        (0.99, -0.30, 0.75, -0.52, 0.43, -0.49),
        (0.36, -0.54, 0.35, -0.69, 0.36, -0.73),
        (0.09, -0.73), (-0.01, -0.49),
        (-0.43, -0.54, -0.83, -0.37, -0.88, -0.12),
    ], WHITE, "#515D72", width=3.4)
    folds = VGroup(
        outline((-0.48, 0.60), [(-0.57, 0.36, -0.12, 0.46, -0.17, 0.19),
                                (-0.19, 0.02, -0.45, 0.08, -0.44, -0.16)], WHITE, width=2.6),
        outline((0.21, 0.77), [(0.01, 0.49, 0.23, 0.42, 0.49, 0.42),
                               (0.65, 0.42, 0.64, 0.20, 0.59, 0.15)], WHITE, width=2.6),
        outline((0.05, -0.39), [(0.13, -0.08, 0.39, -0.05, 0.53, -0.14),
                                (0.65, -0.22, 0.82, -0.16, 0.91, -0.08)], WHITE, width=2.6),
    ).set_stroke(opacity=0.84)
    return VGroup(brain_shape, folds).shift(p(*HUB)).set_z_index(4)


def blend(scene, hub, seconds=1.0):
    scene.play(hub[0].animate(rate_func=there_and_back).set_fill(WHITE, 0.86),
               run_time=seconds)


def key():
    ring = Circle(radius=0.27, color="#C4BFAE", stroke_width=6).shift(LEFT * 0.38)
    shaft = outline((-0.13, 0.095), [(0.62, 0.095), (0.77, -0.02), (0.65, -0.18),
                                     (0.44, -0.18), (0.44, -0.31), (0.22, -0.31),
                                     (0.22, -0.14), (-0.13, -0.14)],
                    "#C4BFAE", "#7C7B78", width=2)
    return VGroup(shaft, ring)


def backpack():
    back = outline((-6.1, -3.24), [
        (-6.32, -2.41, -6.22, -0.78, -5.63, -0.59),
        (-4.96, -0.21, -3.66, -0.35, -3.29, -0.74),
        (-2.83, -1.34, -3.0, -2.56, -3.22, -3.24),
    ], EDGE, "#293746", width=3)
    loop = outline((-5.22, -0.48), [(-5.37, 0.18, -4.57, 0.20, -4.52, -0.42)], EDGE, width=4)
    opening = outline((-5.86, -1.1), [(-5.13, -0.61, -4.14, -0.67, -3.39, -0.98),
                                      (-3.72, -1.46, -5.18, -1.56, -5.86, -1.1)],
                      EDGE, "#191E29", width=2.8)
    pocket = outline((-5.9, -2.31), [(-5.15, -1.96, -4.31, -1.97, -3.51, -2.19)],
                     EDGE, width=2)
    return VGroup(back, loop, opening, pocket)


def body_arm(t=0):
    """Reach into the bag by changing the forearm and fingers about the elbow."""
    elbow = p(-1.34, -0.60)
    wrist = p(-3.30 - 0.62 * t, -0.46 - 0.39 * t)
    sleeve = Line(p(0.63, 0.13), elbow).set_stroke(EDGE, 43)
    upper = Line(p(0.63, 0.13), elbow).set_stroke(BODY, 37)
    rim = Line(elbow, wrist).set_stroke(EDGE, 36)
    fore = Line(elbow, wrist).set_stroke(BODY, 30)
    elbow_cap = Dot(elbow, radius=0.25, color=BODY)
    palm = Ellipse(width=0.68, height=0.38, color=SKIN_EDGE, fill_color=SKIN,
                   fill_opacity=1, stroke_width=2.3)
    palm.rotate(0.36 * t).move_to(wrist + p(-0.17, -0.07))
    fingers = VGroup(*[
        Line(wrist + p(-0.34, y), wrist + p(-0.67 - length, y - 0.10 * t),
             color=SKIN_EDGE, stroke_width=4.5)
        for y, length in ((0.055, 0.00), (0.0, 0.12), (-0.065, 0.07))
    ])
    return VGroup(sleeve, rim, upper, fore, elbow_cap, palm, fingers)


def body_world(reach=0):
    torso = outline((-1.51, -3.22), [
        (-1.32, -1.55, -0.81, -0.12, 0.52, 0.40),
        (0.82, 0.51, 1.02, 0.81, 1.03, 1.10),
        (2.28, 1.32), (2.22, 0.96, 2.31, 0.50, 2.55, 0.28),
        (3.26, -0.20, 3.52, -1.87, 3.55, -3.22),
    ], EDGE, BODY, width=3.1)
    face = outline((0.76, 0.79), [
        (0.59, 0.96, 0.38, 1.02, 0.35, 1.26), (0.29, 1.32),
        (0.33, 1.45), (0.04, 1.51), (0.42, 2.08),
        (0.37, 2.52, 0.73, 2.91, 1.18, 2.98),
        (2.02, 3.16, 2.63, 2.55, 2.61, 1.92),
        (2.62, 1.56, 2.32, 1.28, 2.19, 0.95),
        (1.96, 0.44, 1.23, 0.39, 0.76, 0.79),
    ], EDGE, "#49576B", width=3.1)
    seam = outline((1.21, 0.36), [(1.63, -0.13, 1.66, -1.73, 1.65, -3.21)], EDGE, width=2)
    features = VGroup(
        outline((0.52, 2.08), [(0.56, 2.13, 0.73, 2.13, 0.80, 2.08)], EDGE, width=2),
        outline((1.73, 1.96), [(2.15, 2.19, 2.22, 1.54, 1.84, 1.55),
                               (1.76, 1.58, 1.83, 1.72, 1.94, 1.74)], EDGE, width=2.5),
    )
    return VGroup(torso, seam, face, features), body_arm(reach)


def body_routes(*, arm_lowered=True):
    if arm_lowered:
        touch_start = [(-4.48, -0.88), (-2.30, -0.53)]
        temperature_start = [(-3.74, -0.39), (-1.98, -0.21)]
        damage_start = [(-3.72, -1.28), (-1.87, -1.02)]
    else:
        touch_start = [(-3.77, -0.52), (-2.30, -0.52)]
        temperature_start = [(-3.37, -0.44), (-1.98, -0.40)]
        damage_start = [(-2.83, -0.59), (-1.87, -0.69)]
    return [
        route([*touch_start, (0.07, 0.05), (2.28, 0.97), HUB_IN], TEAL),
        route([*temperature_start, (0.25, 0.43), (2.37, 1.33), (3.76, 2.05)], ORANGE),
        route([*damage_start, (0.48, -0.33), (2.50, 0.57), (3.77, 1.73)], RED),
        route([(0.57, 1.19), (1.76, 1.20), (2.81, 1.42), (3.82, 1.66)], GOLD),
        route([(0.49, 1.69), (1.72, 1.75), (2.82, 1.89), (3.76, 2.12)], GREEN),
    ]


def soup(x=-4.75, y=-0.38, scale=1):
    bowl = outline((-1.08, 0.13), [(-0.88, -0.48, -0.62, -0.69, 0, -0.70),
                                   (0.62, -0.69, 0.88, -0.48, 1.08, 0.13)],
                   "#ADBACB", "#475A70", width=3)
    lip = Ellipse(width=2.18, height=0.43, color="#D9A273", fill_color="#856347",
                  fill_opacity=1, stroke_width=3).shift(UP * 0.14)
    broth = outline((-0.73, 0.14), [(-0.32, 0.25, 0.26, 0.24, 0.73, 0.13)], "#EABC8A", width=2.6)
    steam = VGroup(*[
        outline((dx, 0.52), [(dx - 0.31, 0.76, dx + 0.33, 0.91, dx + 0.06, up)],
                "#BAC7D4", width=3).set_stroke(opacity=0.68)
        for dx, up in ((-0.55, 1.02), (0, 1.32), (0.50, 1.10))
    ])
    return VGroup(bowl, lip, broth).scale(scale).shift(p(x, y)), steam.scale(
        scale, about_point=ORIGIN).shift(p(x, y))


def receptor(x, y, color=TEAL, cooling=False, scale=1):
    dome = Ellipse(width=0.36, height=0.28, stroke_color=color, stroke_width=2.5,
                   fill_color=BLUE if cooling else color, fill_opacity=0.64)
    stalk = Line(p(0, -0.1), p(0, -0.46), color=color, stroke_width=3)
    foot = Dot(p(0, -0.46), radius=0.042, color=color)
    return VGroup(stalk, foot, dome).scale(scale, about_point=ORIGIN).shift(p(x, y))


def skin_layer(left, right, surface_y=1.17, bottom=-2.46):
    """The same surface and underneath layers for each skin view."""
    span = right - left
    top = outline((left, surface_y), [
        (left + 0.25 * span, surface_y + 0.12, left + 0.38 * span, surface_y - 0.10, (left + right) / 2, surface_y),
        (left + 0.67 * span, surface_y + 0.14, left + 0.82 * span, surface_y - 0.12, right, surface_y),
        (right, bottom), (left, bottom),
    ], SKIN_EDGE, SKIN, width=2.8)
    below = outline((left + 0.03, surface_y - 1.02), [
        (left + 0.30 * span, surface_y - 1.25, left + 0.43 * span, surface_y - 0.77, (left + right) / 2, surface_y - 1.02),
        (left + 0.62 * span, surface_y - 1.25, left + 0.80 * span, surface_y - 0.79, right - 0.03, surface_y - 1.03),
        (right - 0.03, bottom + 0.04), (left + 0.03, bottom + 0.04),
    ], "#80616F", TISSUE, width=2)
    return VGroup(top, below)


def skin_comparison():
    panels = TwoPanel("fingertip", "forearm", top=2.43, bottom=-2.75, width=10.0,
                      size=31, colors=(TEAL, TEAL), gap=0.38).shift(LEFT * 1.53)
    left = skin_layer(-6.23, -1.96)
    right = skin_layer(-1.08, 3.21)
    dense = VGroup(*[receptor(x, y) for y, xs in (
        (0.46, [-5.90, -5.29, -4.68, -4.07, -3.46, -2.85, -2.24]),
        (-1.06, [-5.59, -4.98, -4.37, -3.76, -3.15, -2.54]),
    ) for x in xs])
    sparse = VGroup(*[receptor(x, y) for x, y in [(-0.02, 0.43), (2.95, 0.43), (1.46, -1.06)]])
    return panels, left, right, dense, sparse


def skin_world():
    patch = skin_layer(-6.20, 3.13)
    touch = VGroup(*[receptor(x, -0.69, scale=0.85) for x in (-5.63, -4.1, -2.57, -1.04, 0.49, 2.02)])
    warm = VGroup(*[receptor(x, 0.47, ORANGE, scale=1.15) for x in (-5.10, -3.92)])
    cool = VGroup(*[receptor(x, 0.47, ORANGE, cooling=True, scale=1.15) for x in (-1.47, -0.27)])
    return patch, touch, warm, cool


def sunlight():
    return Polygon(p(-5.80, 2.68), p(-4.10, 2.68), p(-3.35, 1.17), p(-5.56, 1.17),
                   stroke_width=0, fill_color=ORANGE, fill_opacity=0.31)


def temperature_path():
    return route([(-3.92, 0.18), (-1.70, -0.12), (0.88, 0.32), (2.55, 1.13), HUB_IN], ORANGE)


def nerve(x, y):
    return VGroup(
        outline((x, y - 1.88), [(x - 0.13, y - 1.43, x + 0.14, y - 0.90, x, y - 0.40),
                                (x + 0.02, y - 0.21, x + 0.17, y - 0.14, x + 0.22, y)],
                RED, width=6),
        outline((x, y - 0.40), [(x - 0.08, y - 0.30, x - 0.25, y - 0.28, x - 0.32, y - 0.05)],
                RED, width=4),
        outline((x, y - 0.40), [(x + 0.16, y - 0.32, x + 0.27, y - 0.32, x + 0.39, y - 0.19)],
                RED, width=3.5),
    )


def pan():
    metal = outline((-1.05, 0.30), [(-0.92, -0.08, -0.78, -0.21, -0.45, -0.24),
                                    (0.50, -0.24), (0.87, -0.20, 0.98, 0.04, 1.02, 0.30)],
                    "#C9B2A8", "#665157", width=3)
    rim = Ellipse(width=2.12, height=0.30, color="#C9B2A8", fill_color="#3C3644",
                  fill_opacity=1, stroke_width=3).shift(UP * 0.30)
    handle = Line(p(0.99, 0.30), p(1.95, 0.51), color="#C9B2A8", stroke_width=8)
    return VGroup(handle, metal, rim).shift(p(-2.43, 1.98))


def skin_channels():
    points = [
        [(-5.88, 1.02), (-2.80, 1.02), (0.35, 1.02), (2.50, 1.43), (3.78, 2.15)],
        [(-5.88, -0.57), (-2.80, -0.57), (0.35, -0.57), (2.50, 0.31), (3.78, 1.96)],
        [(-5.88, -2.10), (-2.80, -2.10), (0.24, -2.10), (2.52, -0.69), (3.81, 1.74)],
    ]
    tracks = VGroup()
    for coords, color in zip(points, (TEAL, ORANGE, RED)):
        line = route(coords, color, 5, 0.88)
        rail = line.copy().set_stroke(color, 31, 0.22)
        entry = VGroup(Circle(radius=0.25, color=color, stroke_width=3,
                              fill_color=color, fill_opacity=0.3).move_to(p(*coords[0])),
                       Dot(p(*coords[0]), color=color, radius=0.1))
        tracks.add(VGroup(rail, line, entry))
    return tracks


def head_world():
    """Shared sagittal view. The nostril and the path behind the mouth meet high in the nose."""
    face = outline((-2.31, -3.19), [
        (-2.08, -2.82, -1.82, -2.24, -1.85, -1.99),
        (-2.37, -2.13, -3.25, -2.05, -3.52, -1.56),
        (-3.69, -1.30, -3.65, -0.92, -3.70, -0.76),
        (-3.88, -0.63, -3.86, -0.49, -3.70, -0.43),
        (-3.85, -0.37, -3.96, -0.15, -3.81, 0.00),
        (-4.01, -0.02, -4.27, 0.06, -4.31, 0.23),
        (-4.38, 0.48, -3.66, 0.91, -3.48, 1.45),
        (-3.35, 2.19, -2.52, 2.72, -1.78, 2.80),
        (-0.58, 3.11, 1.17, 2.68, 1.81, 1.60),
        (2.34, 0.74, 2.14, -0.36, 1.67, -1.23),
        (1.33, -1.86, 1.15, -2.49, 1.32, -3.19),
    ], EDGE, BODY, width=3.4)
    airway = outline((-3.99, 0.23), [
        (-3.45, 0.58, -2.48, 1.25, -1.74, 1.30),
        (-0.84, 1.34, -0.34, 0.85, -0.42, 0.16),
        (-0.41, -0.65, -0.90, -1.55, -0.68, -2.81),
        (-1.23, -2.81), (-1.42, -2.06, -1.43, -1.34, -1.13, -0.54),
        (-1.07, -0.33, -1.03, -0.01, -1.19, 0.06),
        (-2.12, 0.23, -3.35, 0.04, -3.99, 0.23),
    ], "#95A7B8", CAVITY, width=2.7)
    mouth = outline((-3.73, -0.45), [
        (-3.04, -0.12, -2.51, -0.03, -2.04, -0.11),
        (-1.49, -0.21, -1.21, -0.17, -0.94, 0.00),
        (-0.81, -0.47, -1.06, -1.17, -1.18, -1.69),
        (-1.91, -1.52, -3.47, -1.22, -3.73, -0.45),
    ], SKIN_EDGE, "#362B3C", width=2.8)
    tongue = outline((-3.57, -0.78), [
        (-3.19, -0.63, -2.84, -0.55, -2.52, -0.71),
        (-2.00, -0.90, -1.59, -0.55, -1.16, -0.53),
        (-1.30, -1.04, -1.44, -1.50, -1.17, -1.88),
        (-2.08, -1.80, -3.25, -1.33, -3.57, -0.78),
    ], SKIN_EDGE, SKIN, width=2.8)
    ear = outline((0.17, 0.70), [(1.00, 1.00, 1.12, -0.21, 0.44, -0.24),
                                 (0.24, -0.17, 0.36, 0.13, 0.58, 0.20),
                                 (0.79, 0.41, 0.60, 0.55, 0.42, 0.48)],
                  EDGE, width=3)
    return VGroup(face, airway, mouth, tongue, ear)


def taste_buds():
    groups = (
        [(-3.07, -0.69), (-2.53, -0.79), (-2.00, -0.77), (-1.48, -0.63)],
        [(-2.89, -0.23), (-2.37, -0.18), (-1.86, -0.24), (-1.41, -0.25)],
        [(-0.94, -1.03), (-0.95, -1.48), (-1.02, -1.89), (-0.99, -2.29)],
    )
    return VGroup(*[
        VGroup(*[
            VGroup(Ellipse(width=0.26, height=0.21, color=GOLD, fill_color=GOLD,
                           fill_opacity=0.28, stroke_width=2.3).move_to(p(x, y)),
                   *[Dot(p(x + dx, y + dy), radius=0.027, color=GOLD)
                     for dx, dy in ((-0.061, -0.012), (0.0, 0.042), (0.065, -0.011))])
            for x, y in sites
        ]) for sites in groups
    ])


def bud_detail():
    """A taste-bud cluster enlarged to show the individual cells."""
    rim = Ellipse(width=2.18, height=1.88, color=GOLD, fill_color="#503C43",
                  fill_opacity=1, stroke_width=3.2)
    cells = VGroup(*[
        Ellipse(width=0.32, height=1.04 - abs(i) * 0.10, color=GOLD, stroke_width=2.0,
                fill_color="#896A45", fill_opacity=1).rotate(-i * 0.12).shift(RIGHT * i * 0.28)
        for i in range(-2, 3)
    ])
    return VGroup(rim, cells).shift(p(4.70, -1.62))


def smell_patch():
    x, y = SMELL_AT
    return VGroup(Ellipse(width=0.85, height=0.26, color=GREEN, fill_color=GREEN,
                          fill_opacity=0.32, stroke_width=2.8).rotate(0.16).move_to(p(x, y)),
                  *[Dot(p(x + dx, y + dx * 0.16), radius=0.047, color=GREEN)
                    for dx in (-0.28, -0.14, 0, 0.14, 0.28)])


def taste_path():
    return route([(-0.93, -1.44), (0.30, -1.12), (1.58, -0.52), (2.80, 0.65), (3.80, 1.76)], GOLD)


def smell_path():
    return route([SMELL_AT, (-0.49, 1.34), (0.90, 1.52), (2.43, 1.79), (3.74, 2.07)], GREEN)


def sniff_path():
    return route([(-5.72, -0.02), (-4.18, 0.22), (-3.53, 0.37), (-2.58, 0.63), SMELL_AT], GREEN)


def chew_path():
    return route([(-3.51, -0.48), (-2.46, -0.47), (-1.12, -0.38),
                  (-0.78, 0.19), (-1.06, 0.68), SMELL_AT], GREEN)


def airflow(track):
    path = TipableVMobject().set_points(track.points.copy()).set_stroke(GREEN, 3.5, 0.78)
    tip = ArrowTriangleFilledTip(length=0.16, width=0.15, color=GREEN)
    path.add_tip(tip=tip)
    return path


def saliva_path():
    return route([(-4.59, -0.49), (-3.68, -0.50), (-3.13, -0.55),
                  (-2.52, -0.56), (-1.99, -0.59), (-1.45, -0.49)], GOLD, width=4)


def swelling():
    return VGroup(
        outline((-3.64, 0.53), [(-3.27, 0.76, -2.93, 0.87, -2.61, 0.97),
                                 (-2.63, 0.79, -2.96, 0.48, -3.24, 0.38),
                                 (-3.39, 0.35, -3.55, 0.36, -3.64, 0.53)],
                SKIN_EDGE, SKIN, width=2.5),
        outline((-3.73, 0.22), [(-3.30, 0.15, -2.84, 0.22, -2.61, 0.27),
                                 (-2.80, 0.41, -3.00, 0.45, -3.24, 0.36),
                                 (-3.43, 0.36, -3.62, 0.32, -3.73, 0.22)],
                SKIN_EDGE, SKIN, width=2.5),
    )


def chili():
    pepper = outline((-0.66, -0.23), [
        (-0.19, -0.27, 0.02, 0.00, 0.32, 0.22),
        (0.53, 0.39, 0.94, 0.17, 0.74, -0.09),
        (0.39, -0.56, -0.31, -0.55, -0.66, -0.23),
    ], "#FF938F", "#B64A51", width=2.5)
    stem = outline((0.72, 0.16), [(0.86, 0.17, 0.93, 0.26, 0.94, 0.36)], "#BAC1A4", width=3.5)
    glint = outline((0.16, -0.05), [(0.38, 0.12, 0.50, 0.18, 0.60, 0.12)], "#FFC1A3", width=2.5)
    return VGroup(pepper, stem, glint).shift(p(*CHILI_AT))


def prediction():
    card = question_card(QUESTION, CHOICES, y=3.36, color=WHITE, size=38, chip_size=29,
                         chips_at=p(4.63, -0.68), max_w=10.5)
    card.question.set_x(-0.70)
    for option in card.chips:
        option[0].set_fill("#515D72", 1)
        circle = Circle(radius=0.103, stroke_width=2.6, color=TEXT)
        circle.next_to(option, LEFT, buff=0.18)
        option.add(circle)
    return card


def mouth_cue_path():
    return route([(-2.81, -0.77), (-1.67, -1.57), (-0.45, -2.17), (1.53, -1.66),
                  (2.67, -0.44), (3.42, 0.93), (3.86, 1.56)], TEAL, width=7)


def cue_label(text, color, x, y):
    return boxed_label(text, color, size=29, pad=0.14, fill_opacity=0.2).move_to(p(x, y))


class S00Hook(SpokenScene):
    def construct(self):
        torso, arm = body_world()
        bag = backpack()
        hub = brain()
        bronze_key = key().scale(0.75).rotate(-0.24).move_to(p(-4.91, -1.03))
        bronze_key.set_stroke(opacity=0.55)
        bronze_key[0].set_fill("#7C7B78", 0.58)
        touch, _, _, taste, smell = body_routes()
        bowl, steam = soup(-2.18, 1.18, 0.82)
        tag = scope_tag(color=TEXT)
        self.add(torso, bag, bronze_key, arm, hub, tag)
        self.at("How can fingers")
        self.play(Transform(arm, body_arm(1)), run_time=1.03)
        self.at("spot a key")
        contact = route([(-4.90, -1.08), (-4.52, -0.99), (-4.30, -0.89)], TEAL)
        self.play(bronze_key.animate.set_stroke(opacity=1), packets(contact, TEAL, 2.04, size=0.13))
        self.at("without looking")
        self.play(Create(touch), packets(touch, TEAL, 1.6))
        self.at("why does warm")
        self.play(FadeIn(bowl, shift=UP * 0.22), run_time=0.70)
        self.play(LaggedStart(*[Create(wisp) for wisp in steam], lag_ratio=0.28), run_time=1.35)
        mystery = T("?", 48, WHITE).move_to(p(5.65, 3.05))
        self.at("stuffy nose")
        blocked_air = route([(-2.35, 2.15), (-1.54, 2.13), (-0.77, 1.94), (0.19, 1.66)], GREEN)
        self.play(FadeIn(mystery, run_time=0.48),
                  packets(blocked_air, GREEN, 1.67, count=5, size=0.115, particles=True),
                  excite(hub[0], "#8594AE", 1.38))
        self.at("Both puzzles depend")
        self.play(FadeOut(mystery), FadeOut(steam), run_time=0.45)
        self.at("specialized sensors")
        self.play(Create(taste), Create(smell), run_time=0.65)
        self.at("sending separate signals")
        self.play(packets(touch, TEAL, 2.55), packets(taste, GOLD, 2.30), packets(smell, GREEN, 2.42))
        self.finish()


class S01Title(TitleCard):
    TITLE = "Skin, Taste, and Smell: Separate Signals"
    LESSON = "Touch, Smell, Taste and Body Position"

    def construct(self):
        torso, arm = body_world(1)
        bowl, _ = soup(-2.18, 1.18, 0.82)
        bronze_key = key().scale(0.75).rotate(-0.24).move_to(p(-4.91, -1.03))
        touch, _, _, taste, smell = body_routes()
        title = fit_text(self.TITLE, max_w=11.0, size=43, min_size=36, font=TITLE_FONT)
        title.move_to(p(-0.68, 3.45))
        lesson = T(self.LESSON, size=28, color=TEXT).move_to(p(-3.20, 2.67))
        self.add(torso, backpack(), bronze_key, arm, bowl, touch, taste, smell, brain(), scope_tag(color=TEXT))
        self.play(FadeIn(title), FadeIn(lesson), run_time=0.35)
        self.play(packets(touch, TEAL, 1.60), packets(taste, GOLD, 1.55), packets(smell, GREEN, 1.50))


class S02TouchPacking(SpokenScene):
    def construct(self):
        torso, arm = body_world(1)
        hub = brain()
        panels, left, right, dense, sparse = skin_comparison()
        bowl, _ = soup(-2.18, 1.18, 0.82)
        bronze_key = key().scale(0.75).rotate(-0.24).move_to(p(-4.91, -1.03))
        touch, _, _, taste, smell = body_routes()
        props = VGroup(backpack(), bronze_key, bowl, touch, taste, smell)
        self.add(torso, props, arm, hub, scope_tag(color=TEXT))
        self.at("Start with your skin")
        self.play(FadeOut(torso), FadeOut(props), ReplacementTransform(arm, left), run_time=1.10)
        self.play(FadeIn(right), Create(panels.left_frame), Create(panels.right_frame), run_time=0.75)
        self.play(LaggedStart(*[GrowFromCenter(dome) for dome in (*dense, *sparse)],
                              lag_ratio=0.07), run_time=1.05)
        self.at("detect pressure")
        resting_surface = left[0].copy()
        compressed = skin_layer(-6.23, -1.96, surface_y=0.61)[0].set_fill("#987381", 1)
        stretched = skin_layer(-6.35, -1.86, surface_y=1.45)[0].set_fill("#7C5C70", 1)
        self.play(Transform(left[0], compressed), dense.animate.shift(DOWN * 0.20), run_time=0.49)
        self.at("stretch")
        self.play(Transform(left[0], stretched), dense.animate.shift(UP * 0.20), run_time=0.56)
        self.at("vibration")
        wave = route([(-6.13, 1.18), (-5.48, 1.05), (-4.86, 1.25),
                      (-4.35, 1.06), (-3.81, 1.24), (-3.18, 1.14), (-2.12, 1.17)], TEAL)
        self.play(Transform(left[0], resting_surface), packets(wave, TEAL, 1.02, size=0.095))
        self.at("and texture")
        ridges = outline((-5.65, 1.17), [(-5.47, 1.39), (-5.29, 1.16),
                                        (-5.10, 1.39), (-4.90, 1.16),
                                        (-4.70, 1.39), (-4.51, 1.16)], SKIN_EDGE, width=3.2)
        self.play(Create(ridges), run_time=0.55)
        self.play(FadeOut(ridges), run_time=0.35)
        self.at("Fingertips pack these")
        self.play(FadeIn(panels.left_head), run_time=0.35)
        packing = route([(-5.90, 0.46), (-4.68, 0.46), (-3.46, 0.46), (-2.24, 0.46)], TEAL)
        self.play(packets(packing, TEAL, 1.65, count=4, size=0.13))
        self.at("than a forearm")
        sparse_track = route([(-0.02, 0.43), (1.46, -1.06), (2.95, 0.43)], TEAL)
        self.play(FadeIn(panels.right_head, run_time=0.40),
                  packets(sparse_track, TEAL, 1.35, count=2, size=0.12))
        self.at("That tight packing")
        self.play(FadeOut(right), FadeOut(sparse), FadeOut(panels.right_frame), FadeOut(panels.right_head),
                  FadeOut(panels.left_frame), FadeOut(panels.left_head), run_time=0.56)
        bronze_key = key().scale(1.53).move_to(p(-5.17, 1.81))
        self.play(FadeIn(bronze_key, shift=DOWN * 0.20), run_time=0.55)
        self.at("pick out fine edges")
        self.play(bronze_key.animate.shift(RIGHT * 2.19), packets(packing, TEAL, 2.55, size=0.13))
        self.at("the key in your")
        line = route([(-2.64, 0.46), (-1.60, 0.30), (0.25, 0.82), (2.03, 1.43), HUB_IN], TEAL)
        self.play(Create(line), packets(line, TEAL, 1.45, size=0.12))
        self.finish()


class S03Temperature(SpokenScene):
    def construct(self):
        _, left, _, dense, _ = skin_comparison()
        patch, touch, warm, cool = skin_world()
        bronze_key = key().scale(1.53).move_to(p(-2.98, 1.81))
        line = route([(-2.64, 0.46), (-1.60, 0.30), (0.25, 0.82), (2.03, 1.43), HUB_IN], TEAL)
        self.add(left, dense, bronze_key, line, brain(), scope_tag(color=TEXT))
        self.at("Skin does not use")
        self.play(ReplacementTransform(left, patch), ReplacementTransform(dense, touch),
                  FadeOut(bronze_key), FadeOut(line), run_time=0.94)
        self.play(LaggedStart(*[GrowFromCenter(site) for site in (*warm, *cool)],
                              lag_ratio=0.23), run_time=1.94)
        label = cue_label("thermoreceptors", ORANGE, -0.66, 2.40)
        self.at("A thermoreceptor detects")
        self.play(FadeIn(label), run_time=0.60)
        self.at("skin temperature changes")
        line = temperature_path()
        self.play(Create(line), packets(line, ORANGE, 1.68, count=2))
        self.at("separate sensors for")
        warm_flash = route([(-5.10, 0.03), (-5.10, 0.47), (-3.92, 0.47), (-3.92, 0.03)], ORANGE)
        cool_flash = route([(-1.47, 0.03), (-1.47, 0.47), (-0.27, 0.47), (-0.27, 0.03)], ORANGE)
        self.play(packets(warm_flash, ORANGE, 1.35, count=2, size=0.13),
                  excite(patch[0], "#95685B", 1.35, 0.90))
        self.at("and cooling")
        self.play(packets(cool_flash, ORANGE, 1.50, count=2, size=0.13),
                  excite(patch[0], "#635F76", 1.5, 0.84))
        self.at("During steady mild")
        light = sunlight()
        self.play(FadeIn(light, shift=UP * 0.24), run_time=0.75)
        self.play(line.animate(run_time=0.75).set_stroke(width=37, opacity=0.83),
                  packets(line, ORANGE, 1.65, count=5, size=0.14))
        self.at("these sensors adapt")
        adaptation = cue_label("adapts: weaker signal", ORANGE, -0.42, 2.40)
        self.play(swap(label, adaptation, run_time=0.70),
                  line.animate(run_time=1.28).set_stroke(width=26, opacity=0.68),
                  packets(line, ORANGE, 2.0, count=3, strength=0.8))
        self.at("they send weaker")
        self.play(line.animate(run_time=2.15).set_stroke(width=11, opacity=0.51),
                  packets(line, ORANGE, 2.15, count=2, strength=0.69, size=0.115))
        self.at("skin stays mildly")
        self.play(line.animate(run_time=1.45).set_stroke(width=4, opacity=0.40),
                  packets(line, ORANGE, 2.12, count=1, strength=0.57, size=0.105))
        self.finish()


class S04Nociceptors(SpokenScene):
    def construct(self):
        patch, touch, warm, cool = skin_world()
        hub = brain()
        shade = sunlight()
        adaptation = cue_label("adapts: weaker signal", ORANGE, -0.42, 2.40)
        thermo = temperature_path().set_stroke(opacity=0.40)
        ending_sites = ((-3.30, 0.86), (-2.06, 0.92), (1.25, 0.76))
        endings = VGroup(*[nerve(x, y) for x, y in ending_sites])
        self.add(patch, touch, warm, cool, shade, thermo, adaptation, hub, scope_tag(color=TEXT))
        self.at("Potential harm can")
        self.play(FadeOut(shade), FadeOut(thermo), FadeOut(adaptation), run_time=0.54)
        self.play(LaggedStart(*[Create(ending) for ending in endings], lag_ratio=0.33, run_time=2.68),
                  excite(patch[0], "#AC6473", 2.68, 1))
        name = cue_label("nociceptors", RED, -3.75, 2.49)
        self.at("Anosiceptor responds")
        self.play(FadeIn(name, run_time=0.53), excite(patch[0], "#A06D7C", 1.17, 1))
        receptor_track = route([(x + 0.22, y) for x, y in ending_sites], RED)
        self.at("potentially damaging pressure")
        self.play(packets(receptor_track, RED, 2.58, count=4, size=0.14),
                  excite(patch[0], "#995966", 2.2, 0.86))
        self.at("cold or chemicals")
        self.play(packets(receptor_track, RED, 2.14, count=3, size=0.13))
        self.at("Think of stubbing")
        hot_pan = pan()
        self.play(FadeOut(name), run_time=0.33)
        self.play(FadeIn(hot_pan, shift=LEFT * 0.23), run_time=0.60)
        self.at("a hot pan")
        self.play(hot_pan.animate.shift(DOWN * 0.56), run_time=0.43)
        middle_x, middle_y = ending_sites[1]
        red_line = route([(middle_x, middle_y - 0.40), (-1.63, 0.86), (1.24, 0.89),
                          (2.86, 1.29), (3.81, 1.74)], RED)
        self.play(Create(red_line), packets(red_line, RED, 1.45, size=0.14),
                  endings.animate(rate_func=there_and_back).set_stroke(width=8))
        self.at("Skin therefore sends")
        tracks = skin_channels()
        self.play(FadeOut(VGroup(patch, touch, warm, cool, endings, hot_pan, red_line)),
                  run_time=0.43)
        self.play(LaggedStart(*[Create(track) for track in tracks], lag_ratio=0.27), run_time=1.1)
        for phrase, label, color, y, track, seconds in (
            ("for touch", "touch", TEAL, 1.67, tracks[0], 0.85),
            ("temperature", "temperature", ORANGE, 0.10, tracks[1], 1.08),
            ("potential damage", "potential damage", RED, -1.43, tracks[2], 1.28),
        ):
            self.at(phrase)
            self.play(FadeIn(cue_label(label, color, -3.85, y), run_time=0.3),
                      packets(track[1], color, seconds, size=0.14))
        self.finish()


class S05TasteBuds(SpokenScene):
    def construct(self):
        tracks = skin_channels()
        labels = VGroup(cue_label("touch", TEAL, -3.85, 1.67),
                        cue_label("temperature", ORANGE, -3.85, 0.10),
                        cue_label("potential damage", RED, -3.85, -1.43))
        torso, arm = body_world()
        head = head_world()
        gold = taste_path()
        film = saliva_path()
        buds = taste_buds()
        self.add(tracks, labels, brain(), scope_tag(color=TEXT))
        self.at("Your mouth also")
        self.play(FadeOut(tracks), FadeOut(labels), FadeIn(torso), FadeIn(arm), run_time=0.64)
        enlarged = head.copy()
        head.scale(0.32).move_to(p(1.39, 1.81))
        self.add(head)
        self.play(Transform(head, enlarged), FadeOut(torso), FadeOut(arm), run_time=1.03)
        self.at("including those in")
        self.play(Create(film), packets(film, GOLD, 2.36, count=9, size=0.103, particles=True),
                  excite(head[3], "#95715D", 2.24, 0.86))
        self.play(FadeIn(buds, lag_ratio=0.18), run_time=0.75)
        name = cue_label("taste buds", GOLD, 4.71, -0.05)
        self.at("A taste bud is")
        self.play(FadeIn(name), run_time=0.50)
        self.at("cell cluster")
        detail = bud_detail()
        self.play(GrowFromCenter(detail), excite(head[3], "#BF9368", 1.05, 1), run_time=1.05)
        self.at("detecting food molecules")
        detail_path = route([(4.45, -0.88), (4.56, -1.13), (4.67, -1.35), (4.72, -1.67)], GOLD)
        self.play(packets(film, GOLD, 2.78, count=9, size=0.11, particles=True),
                  packets(detail_path, GOLD, 2.70, count=4, size=0.095, particles=True),
                  excite(head[3], "#C49A68", 2.67, 1))
        self.at("Taste buds sit")
        self.play(FadeOut(film), FadeOut(detail), run_time=0.37)
        for phrase, group, tissue, color in (
            ("your tongue", buds[0], head[3], "#C1976E"),
            ("roof of the mouth", buds[1], head[2], "#8E6C52"),
            ("and throat", buds[2], head[1], "#6C5D52"),
        ):
            self.at(phrase)
            focus = route([tuple(site.get_center()[:2]) for site in group], GOLD)
            self.play(packets(focus, GOLD, 0.80, count=3, size=0.105), excite(tissue, color, 0.80, 1))
        self.at("They detect sweet")
        gold.set_stroke(width=34, opacity=0.72)
        self.play(FadeOut(name), Create(gold), run_time=0.38)
        basic = cue_label("sweet", GOLD, 4.70, 0.23)
        self.play(FadeIn(basic), run_time=0.25)
        for taste, seconds in (("sour", 0.29), ("salty", 0.27), ("bitter", 0.26), ("umami", 0.39)):
            self.at(taste)
            next_taste = cue_label(taste, GOLD, 4.70, 0.23)
            self.play(swap(basic, next_taste, run_time=seconds),
                      gold.animate(run_time=seconds).set_stroke(width=18 if taste == "sour" else 4, opacity=0.54))
            basic = next_taste
        self.at("savory taste")
        self.play(packets(gold, GOLD, 1.25, count=3, size=0.12))
        self.finish()


class S06SmellAndIdea(SpokenScene):
    def construct(self):
        head = head_world()
        buds = taste_buds()
        gold, green = taste_path(), smell_path()
        hub = brain()
        basic = cue_label("umami", GOLD, 4.70, 0.23)
        self.add(head, buds, gold, hub, basic, scope_tag(color=TEXT))
        self.at("Those taste buds send")
        self.play(FadeOut(basic, run_time=0.55), packets(gold, GOLD, 2.85, count=4))
        self.at("another set of sensors")
        patch = smell_patch()
        self.play(FadeIn(patch, shift=UP * 0.12), run_time=0.70)
        patch_light = route([(-2.23, 1.00), (-1.93, 1.07), (-1.53, 1.14)], GREEN)
        self.play(packets(patch_light, GREEN, 2.02, count=3, size=0.102),
                  excite(head[1], "#476957", 2.02, 0.95))
        self.at("smell cells high")
        label = cue_label("smell receptors", GREEN, 4.60, -0.13)
        self.play(FadeIn(label), run_time=0.52)
        self.at("detect airborne odors")
        sniff, chew = sniff_path(), chew_path()
        self.play(packets(sniff, GREEN, 2.15, count=8, size=0.12, particles=True),
                  excite(head[1], "#3E6356", 2.00, 0.85))
        self.at("through nostrils")
        sniff_label = place_label(T("sniffing", 30, GREEN), Dot(p(-5.00, 0.44)),
                                  dirs=(UP,), buff=0.16)
        sniff_arrow, chew_arrow = airflow(sniff), airflow(chew)
        self.play(Create(sniff_arrow, run_time=0.7), FadeIn(sniff_label, run_time=0.5),
                  packets(sniff, GREEN, 2.0, count=8, size=0.13, particles=True),
                  excite(head[1], "#50796C", 1.72, 0.75))
        self.at("behind your mouth")
        chew_label = T("chewing", 30, GREEN).move_to(p(-4.85, -1.16))
        self.play(Create(chew_arrow, run_time=0.76), FadeIn(chew_label, run_time=0.45),
                  packets(chew, GREEN, 2.24, count=8, size=0.128, particles=True),
                  excite(head[2], "#4D695C", 2.10, 0.85))
        self.at("Specialized receptors detect")
        self.play(FadeOut(VGroup(sniff_label, chew_label, sniff_arrow, chew_arrow, label)), Create(green), run_time=0.75)
        self.at("separate physical and")
        self.play(packets(gold, GOLD, 2.59, count=4), packets(green, GREEN, 2.54, count=4))
        self.at("brain blends them")
        blend(self, hub, 1.05)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        head = head_world()
        gold, green = taste_path().set_stroke(opacity=0.16), smell_path().set_stroke(opacity=0.16)
        pepper = chili().scale(1.48).shift(LEFT * 0.63 + DOWN * 0.32)
        card = prediction()
        receptors = VGroup(taste_buds(), smell_patch())
        gold.set_stroke(opacity=0.54)
        green.set_stroke(opacity=0.54)
        self.add(head, receptors, gold, green, brain())
        self.at("Now think of")
        self.play(FadeOut(receptors), gold.animate.set_stroke(opacity=0.16),
                  green.animate.set_stroke(opacity=0.16), FadeIn(pepper, shift=RIGHT * 0.46), run_time=1.24)
        self.at("You feel it")
        self.play(Transform(pepper, chili()), run_time=1.56)
        self.at("Is that heat")
        self.play(FadeIn(card.question), run_time=0.55)
        self.at("another basic taste")
        self.play(FadeIn(card.chips[0]), run_time=0.53)
        self.at("mouth clue")
        self.play(FadeIn(card.chips[1], shift=UP * 0.64, rate_func=linear), run_time=1.70)
        self.finish()


class S08PredictPause(PredictPause):
    SECONDS = 4.5

    def construct(self):
        gold, green = taste_path().set_stroke(opacity=0.16), smell_path().set_stroke(opacity=0.16)
        self.add(head_world(), gold, green, brain(), chili(), prediction())
        self.wait(self.SECONDS)


class S09Reveal(SpokenScene):
    def construct(self):
        gold, green = taste_path().set_stroke(opacity=0.16), smell_path().set_stroke(opacity=0.16)
        card = prediction()
        pepper = chili()
        head = head_world()
        self.add(head, gold, green, brain(), pepper, card)
        self.at("Chili heat is")
        picked = cue_label("other mouth cue", BG, *card.chips[1][0].get_center()[:2])
        picked.box.set_stroke(WHITE, 3.3).set_fill(WHITE, 1)
        self.play(swap(card.chips[1], picked, run_time=0.43),
                  excite(head[3], "#C48166", 0.65, 1))
        mouth_signal = route([(-3.61, -0.58), (-3.07, -0.52), (-2.50, -0.62),
                              (-1.66, -0.56)], "#FFE0BC")
        self.at("chemical feeling in")
        self.play(packets(mouth_signal, "#FFE0BC", 2.18, count=4, size=0.13),
                  excite(head[3], "#A77363", 2.18, 0.92))
        self.at("a mouth clue")
        name = cue_label("chili heat", WHITE, 4.65, -0.28)
        self.play(FadeOut(card.question), FadeOut(card.chips[0]), FadeOut(picked), run_time=0.47)
        self.play(FadeIn(name, run_time=0.38),
                  packets(mouth_signal, "#FFE0BC", 2.26, count=3, size=0.11))
        self.at("return to warm soup")
        bowl, steam = soup()
        self.play(FadeOut(pepper), FadeOut(name), FadeIn(bowl, shift=UP * 0.24), run_time=0.70)
        self.play(LaggedStart(*[Create(wisp) for wisp in steam], lag_ratio=0.23), run_time=0.80)
        self.at("stuffy nose")
        swell = swelling()
        self.play(GrowFromEdge(swell[0], UP), GrowFromEdge(swell[1], DOWN),
                  excite(head[1], "#704D56", 1.28, 0.93), run_time=1.22)
        self.at("Blocked airflow can")
        short = route([(-5.66, 0.48), (-4.66, 0.55), (-3.99, 0.27), (-3.30, 0.32)], GREEN)
        reach = route([(-4.48, 0.33), (-3.21, 0.34), (-2.63, 0.57), SMELL_AT], GREEN)
        # The wide airflow tapers where the swollen walls leave only a narrow opening.
        incoming = outline((-5.85, 0.86), [
            (-5.10, 1.02, -4.66, 0.71, -4.25, 0.53),
            (-3.89, 0.33, -3.61, 0.33, -3.31, 0.34),
            (-3.65, 0.25, -4.10, 0.21, -4.47, 0.27),
            (-4.93, 0.26, -5.27, 0.20, -5.85, 0.12),
        ], GREEN, "#648C67", width=2.1, opacity=0.92)
        self.play(GrowFromEdge(incoming, LEFT, run_time=1.25),
                  packets(short, GREEN, 2.16, count=9, size=0.15, particles=True),
                  FadeIn(smell_patch(), run_time=0.7))
        self.at("from reaching smell")
        self.play(FadeOut(incoming, run_time=0.82),
                  packets(reach, GREEN, 1.60, count=1, strength=0.82, size=0.13, particles=True))
        self.finish()


class S10Flavor(SpokenScene):
    def construct(self):
        head = head_world()
        hub = brain()
        gold, green = taste_path().set_stroke(opacity=0.16), smell_path().set_stroke(opacity=0.16)
        bowl, steam = soup()
        swell = swelling()
        patch = smell_patch()
        buds = taste_buds()
        self.add(head, gold, green, hub, bowl, steam, swell, patch)
        self.at("With less smell")
        short = route([(-5.25, 0.63), (-4.46, 0.39), (-3.94, 0.26), (-3.30, 0.32)], GREEN)
        self.play(packets(short, GREEN, 1.95, count=8, size=0.13, particles=True),
                  excite(head[1], "#614B55", 1.94, 0.85))
        self.at("taste flat because")
        self.play(FadeIn(buds, run_time=0.70), packets(gold, GOLD, 1.49, count=3))
        self.at("needs multiple inputs")
        self.play(FadeOut(swell, run_time=1.0), excite(head[1], "#4B6E5B", 1.58, 0.80))
        sniff = sniff_path()
        self.play(packets(sniff, GREEN, 1.48, count=8, size=0.13, particles=True))
        self.at("combined sensation")
        self.play(FadeOut(steam), run_time=0.50)
        title = cue_label("flavor", WHITE, 4.70, 0.80)
        self.at("your brain builds")
        self.play(FadeIn(title), run_time=0.70)
        self.at("from taste")
        self.play(gold.animate.set_stroke(opacity=0.74), FadeIn(cue_label("taste", GOLD, 4.70, -0.04)),
                  packets(gold, GOLD, 1.34, count=3))
        self.at("smell and mouth")
        self.play(green.animate.set_stroke(opacity=0.74),
                  FadeIn(cue_label("smell", GREEN, 4.70, -0.81)), run_time=0.30)
        track = mouth_cue_path()
        orange = track.copy().shift(DOWN * 0.11).set_stroke(ORANGE, 4, 0.68)
        self.at("and mouth cues")
        self.play(FadeIn(cue_label("mouth cues", TEAL, 4.70, -1.58), run_time=0.55),
                  Create(track, run_time=0.80), Create(orange, run_time=0.80),
                  packets(green, GREEN, 0.85, count=2))
        self.play(packets(track, TEAL, 1.27), packets(orange, ORANGE, 1.39))
        self.at("include texture")
        self.play(packets(track, TEAL, 1.27, count=3, size=0.13))
        self.at("temperature")
        self.play(packets(orange, ORANGE, 1.04, count=3, size=0.13))
        self.at("chemical feelings like")
        mouth_feel = route([(-3.48, -0.66), (-2.74, -0.52), (-2.19, -0.70), (-1.63, -0.59)], "#FFE0BC")
        self.play(packets(mouth_feel, "#FFE0BC", 1.55, count=4, size=0.12),
                  excite(head[3], "#9C6B5F", 1.55, 0.88))
        self.at("mint coolness")
        self.play(packets(mouth_feel, "#E4F3FF", 1.22, count=3, size=0.11),
                  excite(head[3], "#687C93", 1.22, 0.87))
        blend(self, hub, 0.70)
        self.finish()


class S11ReturnHandoff(SpokenScene):
    def construct(self):
        torso, arm = body_world()
        arm_r = body_arm(1)
        hub = brain()
        head = head_world()
        self.add(head, hub, scope_tag(color=TEXT))
        self.at("Across skin mouth")
        self.play(head.animate.scale(0.32).move_to(p(1.39, 1.81)), FadeIn(torso), FadeIn(arm), run_time=1.22)
        self.play(FadeOut(head), run_time=0.36)
        touch, temperature, damage, taste, smell = body_routes(arm_lowered=False)
        skin_routes = VGroup(touch, temperature, damage)
        self.play(LaggedStart(*[Create(track) for track in skin_routes], lag_ratio=0.20), run_time=0.90)
        self.at("specialized sensors report")
        self.play(packets(touch, TEAL, 1.27), packets(temperature, ORANGE, 1.26), packets(damage, RED, 1.30))
        self.at("separate clues")
        self.play(FadeOut(skin_routes), Create(taste), Create(smell), run_time=0.60)
        self.play(packets(taste, GOLD, 1.10), packets(smell, GREEN, 1.15))
        self.at("weaves together")
        blend(self, hub, 1.03)
        bag = backpack()
        bronze_key = key().scale(0.75).rotate(-0.24).move_to(p(-4.91, -1.03))
        self.at("Yet grabbing that key")
        self.play(FadeOut(taste), FadeOut(smell), FadeIn(bag), FadeIn(bronze_key), run_time=0.67)
        self.bring_to_front(arm)
        self.play(Transform(arm, arm_r), run_time=1.48)
        self.at("takes more than")
        muscles = route([(-3.85, -0.84), (-2.68, -0.70), (-1.58, -0.60), (-0.63, -0.37),
                         (0.50, 0.05)], "#B6C9EE", width=7, opacity=0.54)
        self.play(Create(muscles), packets(muscles, "#B6C9EE", 2.44, count=3, size=0.13))
        self.at("internal sensors track")
        self.play(arm[3].animate(rate_func=there_and_back).set_stroke("#6292AA", 31),
                  packets(muscles, "#B6C9EE", 1.92, count=3, size=0.13))
        self.at("limbs and balance")
        ear = route([(1.72, 1.78), (1.82, 1.97), (1.99, 1.89), (1.96, 1.73),
                     (1.84, 1.68)], "#B6C9EE", width=4)
        self.play(Create(ear), packets(ear, "#B6C9EE", 1.80, count=2, size=0.105))
        self.finish()


class S12End(EndCard):
    LINE = "Separate receptors catch different clues; your brain blends their signals."
