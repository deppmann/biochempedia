"""Four Sensory Toolkits, paced against the Chapter 2 narration."""

from bp_parts import *

# Chapter palette: GOLD light and air waves, BLUE eye/ear and receptor boundary,
# GREEN contact and motion, PURPLE chemicals, RED nociception and harmful sound,
# TEAL nerve signals, GREY brain and filtered-out input.
PURPLE = "#A888E0"
VIOLET = "#A38DF1"
RAINBOW = (VIOLET, BLUE, GREEN, GOLD, "#E79756", RED)


def p(x, y):
    return np.array([x, y, 0.0])


def outline(start, curves, color, width=4, fill=0):
    """A schematic silhouette described by cubic Bézier segments."""
    path = VMobject(stroke_color=color, stroke_width=width, fill_color=color, fill_opacity=fill)
    path.start_new_path(p(*start))
    for control1, control2, end in curves:
        path.add_cubic_bezier_curve_to(p(*control1), p(*control2), p(*end))
    if fill:
        path.close_path()
    return path


def corners(coords, color, width=4):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners([p(*q) for q in coords])


def block(w, h, x, y, color, fill=0.3, stroke=3, radius=0.18):
    return RoundedRectangle(width=w, height=h, corner_radius=radius, stroke_color=color,
                            stroke_width=stroke, fill_color=color, fill_opacity=fill).move_to(p(x, y))


def bead(x, y, radius, color):
    return Dot(p(x, y), radius=radius, color=color)


def label(text, x, y, color=TEXT, size=32):
    return T(text, size, color).move_to(p(x, y))


def schematic():
    return scope_tag(size=28)


def brain():
    shell = outline((4.25, -1.13), [
        ((3.65, -0.88), (3.66, -0.34), (3.83, -0.04)),
        ((3.52, 0.50), (3.83, 1.15), (4.34, 1.28)),
        ((4.48, 1.78), (5.19, 1.93), (5.54, 1.56)),
        ((6.01, 1.56), (6.48, 1.10), (6.36, 0.65)),
        ((6.64, 0.14), (6.12, -0.62), (5.59, -0.64)),
        ((5.45, -1.18), (5.02, -1.47), (4.77, -1.48)),
        ((4.64, -1.22), (4.45, -1.14), (4.25, -1.13)),
    ], GREY, fill=0.33)
    folds = VGroup(
        outline((4.12, 0.44), [((4.34, 0.81), (4.72, 0.46), (4.78, 0.92)),
                               ((4.80, 1.08), (4.93, 1.29), (5.09, 1.31))], GREY, 2.4),
        outline((4.2, -0.65), [((4.53, -0.80), (4.83, -0.55), (4.79, -0.13)),
                                ((4.97, 0.23), (5.27, -0.02), (5.45, 0.43))], GREY, 2.4),
        outline((5.29, 0.98), [((5.73, 1.10), (5.84, 0.81), (5.84, 0.54)),
                               ((5.79, 0.19), (6.02, 0.22), (6.13, 0.09))], GREY, 2.4),
    ).set_stroke(opacity=0.62)
    return VGroup(shell, folds)


def eye_icon():
    shell = outline((-1, 0), [
        ((-0.4, 0.90), (0.45, 0.90), (1, 0)),
        ((0.40, -0.90), (-0.45, -0.90), (-1, 0)),
    ], BLUE, fill=0.26)
    return VGroup(shell, bead(0, 0, 0.36, BLUE), bead(0, 0, 0.18, BG))


def ear_icon():
    return VGroup(
        outline((-0.57, -0.08), [
            ((-1.02, 1.04), (0.56, 1.20), (0.65, 0.42)),
            ((0.75, -0.15), (0.13, -0.18), (0.12, -0.58)),
            ((-0.03, -0.99), (-0.63, -0.76), (-0.57, -0.08)),
        ], BLUE, fill=0.31),
        outline((-0.38, 0.36), [((-0.27, 0.68), (0.35, 0.67), (0.34, 0.28)),
                               ((0.35, 0.02), (-0.15, 0.02), (-0.16, -0.36))], BLUE, 3),
    )


def nose_icon():
    return outline((-0.37, 0.77), [
        ((-0.20, 0.58), (-0.18, 0.18), (-0.47, -0.11)),
        ((-0.63, -0.41), (-0.25, -0.53), (0.05, -0.39)),
        ((0.29, -0.56), (0.57, -0.36), (0.43, -0.14)),
        ((0.04, 0.30), (0.23, 0.63), (0.38, 0.77)),
    ], PURPLE, fill=0.35)


def tongue_icon():
    tongue = outline((-0.67, 0.44), [
        ((-0.33, 0.65), (0.34, 0.65), (0.67, 0.44)),
        ((0.78, -0.25), (0.35, -0.73), (0.02, -0.70)),
        ((-0.39, -0.72), (-0.75, -0.29), (-0.67, 0.44)),
    ], PURPLE, fill=0.38)
    return VGroup(tongue, Line(p(0, 0.39), p(0, -0.20), color=PURPLE, stroke_width=3))


def canals():
    loops = [
        Ellipse(width=2.0, height=2.9).rotate(-0.52).shift(LEFT * 0.17),
        Ellipse(width=1.92, height=2.8).rotate(0.61).shift(RIGHT * 0.42),
        Ellipse(width=2.47, height=0.94).rotate(0.14).shift(DOWN * 0.56),
    ]
    return VGroup(*loops).set_stroke(GREEN, width=5)


def split_world():
    """Four icon groups at the same boundary in the hook, title and return."""
    ys = (2.19, 0.74, -0.73, -2.20)
    boundary = block(3.03, 6.03, -0.23, 0, BLUE, fill=0.16)
    slots = VGroup(*[block(2.7, 1.20, -0.23, y, BLUE, fill=0.17, stroke=1.6) for y in ys])
    eye = eye_icon().set_width(1.36).move_to(p(-0.29, ys[0]))
    ear = ear_icon().set_height(0.96).move_to(p(-0.29, ys[1]))
    skin = VGroup(block(0.99, 0.46, -0.82, ys[2], GREEN),
                  *[bead(x, ys[2] + 0.09, 0.065, GREEN) for x in (-1.13, -0.84, -0.55)])
    inner_ear = canals().set_height(0.89).move_to(p(0.48, ys[2]))
    tongue = tongue_icon().set_height(0.84).move_to(p(-0.79, ys[3]))
    nose = nose_icon().set_height(0.84).move_to(p(0.44, ys[3]))
    icon_groups = VGroup(eye, ear, VGroup(skin, inner_ear), VGroup(tongue, nose))
    paths = [
        outline((1.29, y), [((2.0, y), (2.08, -0.13), (2.96, -0.13)),
                            ((3.32, -0.13), (3.58, -0.13), (4.25, -0.13))], TEAL, 3)
        for y in ys
    ]
    nerves = VGroup(*[route.copy().set_stroke(opacity=0.42) for route in paths])
    return VGroup(boundary, slots, icon_groups, nerves, brain()), icon_groups, paths


def wave(x0, x1, y, color, amplitude=0.30, cycles=3, phase=0.0, width=5):
    xs = np.linspace(x0, x1, 160)
    u = (xs - x0) / (x1 - x0)
    ys = y + amplitude * np.sin(2 * np.pi * cycles * u - phase) * np.sin(np.pi * u)**0.55
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        np.column_stack([xs, ys, np.zeros(len(xs))])
    )


def sound_field(x0, x1, y, phase, cycles=2.4, color=GOLD):
    return VGroup(
        wave(x0, x1, y + 0.60, color, 0.37, cycles, phase, 4).set_stroke(opacity=0.57),
        wave(x0, x1, y, color, 0.47, cycles, phase, 7),
        wave(x0, x1, y - 0.60, color, 0.37, cycles, phase, 4).set_stroke(opacity=0.57),
    )


def packet_motion(paths, color=TEAL, count=4, radius=0.15, rim=None, rate=1.7, opacity=1.0):
    """Travel from receptor to target, with each packet fading in and out at the ends."""
    signals = VGroup(*[
        VGroup(*[Dot(radius=radius, color=color, stroke_color=rim or color,
                     stroke_width=4, stroke_opacity=1) for _ in range(count)])
        for _ in paths
    ])

    def advance(group, alpha):
        for j, (route, row) in enumerate(zip(paths, group)):
            for i, dot in enumerate(row):
                f = (alpha * rate + i / count + 0.12 * j) % 1
                fade = min(1, 8 * f, 8 * (1 - f), 12 * alpha, 16 * (1 - alpha))
                dot.move_to(route.point_from_proportion(f)).set_opacity(opacity * fade)

    advance(signals, 0)
    return UpdateFromAlphaFunc(signals, advance, rate_func=linear, remover=True)


def packets(scene, paths, seconds, alongside=(), **style):
    scene.play(packet_motion(paths, **style), *alongside, run_time=seconds)


def pass_wave(scene, shape, seconds, turns=1.8, alongside=()):
    """Advance the phase of a pressure or light wave through its fixed medium."""
    field = shape(0)
    scene.play(UpdateFromAlphaFunc(field, lambda m, a: m.become(shape(TAU * turns * a)),
                                  rate_func=linear), *alongside, run_time=seconds)
    scene.remove(field)


class S00LinkAndQuestion(SpokenScene):
    def construct(self):
        world, icons, paths = split_world()
        self.add(world, schematic())
        self.at("senses filter energy")
        packets(self, paths, 2.35, count=4, radius=0.14)
        self.at("can ears and")
        incoming = sound_field(-6.1, -2.36, 0.74, 0, cycles=2)
        ear_ring = SurroundingRectangle(icons[1], color=BLUE, buff=0.045, corner_radius=0.15)
        self.play(FadeIn(incoming, shift=RIGHT * 0.7), Create(ear_ring), run_time=0.55)
        self.at("and noses filter")
        drop = bead(-5.8, -2.20, 0.21, PURPLE)
        nose_ring = SurroundingRectangle(icons[3][1], color=PURPLE, buff=0.12, corner_radius=0.18)
        self.play(drop.animate.move_to(p(-1.85, -2.20)), Create(nose_ring), run_time=1.72)
        self.play(FadeOut(incoming, ear_ring, nose_ring, drop), run_time=0.48)

        self.at("light waves")
        light = wave(-6.25, -1.85, 2.19, GOLD, 0.32, 2.7)
        self.play(Create(light), run_time=0.78)
        self.at("sound skin contact")
        sound = sound_field(-6.25, -1.85, 0.74, 0, cycles=3.6)
        self.play(Create(sound), run_time=0.64)
        self.at("skin contact")
        pressure = block(2.3, 0.43, -3.25, -0.51, GREEN, fill=0.72, radius=0.14)
        self.play(GrowFromEdge(pressure, LEFT), run_time=0.68)
        self.at("head motion")
        rotation = Arc(angle=-2.2, radius=0.45, start_angle=1.75, arc_center=p(-3.13, -1.36),
                       color=GREEN, stroke_width=5).add_tip(tip_length=0.16)
        self.play(Create(rotation), run_time=0.62)
        self.at("food molecules")
        dots = VGroup(*[bead(-5.8 + i * 0.72, -2.20 + 0.19 * (-1)**i, 0.16, PURPLE) for i in range(5)])
        self.play(FadeIn(dots, shift=RIGHT * 0.95), run_time=0.61)
        self.at("completely different inputs")
        packets(self, paths, 2.26, count=4, radius=0.14,
                alongside=(FadeOut(light, sound, pressure, rotation, dots),))
        self.finish()


class S01Title(TitleCard):
    LESSON = "Sensation: Thresholds and Sensory Systems"
    TITLE = "Four Sensory Toolkits: Waves, Contact and Molecules"

    def construct(self):
        world, _, routes = split_world()
        backdrop_opacity = 0.22
        world.fade(1 - backdrop_opacity)
        title = T(self.TITLE.replace(": Waves", ":\nWaves"), 52, TEXT, font=TITLE_FONT,
                  line_spacing=0.8).move_to(p(-1.24, 0.23))
        rule = Line(p(-2.74, -1.14), p(0.26, -1.14), color=GOLD, stroke_width=5)
        title.set_z_index(3)
        rule.set_z_index(3)
        light = wave(-6.3, -1.93, 2.2, GOLD, 0.28, 3.4)
        pressure = block(1.12, 0.32, -4.9, -1.77, GREEN, fill=0.62, radius=0.13)
        chemical = VGroup(*[bead(-5.3 + 0.37 * i, -2.48 + 0.17 * (-1)**i, 0.12, PURPLE)
                            for i in range(4)])
        self.add(world, light, pressure, chemical, title, rule, schematic())
        packets(self, [routes[0], routes[3]], 2.0, radius=0.15, opacity=backdrop_opacity,
                alongside=(light.animate.shift(RIGHT * 0.31), pressure.animate.shift(RIGHT * 1.75),
                           chemical.animate.shift(RIGHT * 1.66)))


def eye_section():
    body = outline((-1.86, 1.45), [
        ((-0.93, 2.81), (1.14, 3.17), (2.94, 2.48)),
        ((4.28, 1.98), (4.42, -1.58), (2.84, -2.44)),
        ((1.06, -3.16), (-0.97, -2.80), (-1.86, -1.40)),
        ((-2.75, -0.92), (-2.75, 0.98), (-1.86, 1.45)),
    ], BLUE, fill=0.31)
    cornea = outline((-1.86, -1.40), [((-2.75, -0.92), (-2.75, 0.98), (-1.86, 1.45))],
                     BLUE, 8)
    pupil = VGroup(Line(p(-1.39, 1.55), p(-1.39, 0.38), color=BLUE, stroke_width=9),
                   Line(p(-1.39, -1.50), p(-1.39, -0.38), color=BLUE, stroke_width=9))
    lens = Ellipse(width=0.86, height=2.38, color=BLUE, stroke_width=5, fill_opacity=0.40).move_to(p(-0.67, 0))
    retina = outline((2.90, 2.27), [
        ((3.78, 1.90), (3.83, 0.58), (3.83, 0.22)),
        ((3.83, -0.08), (3.76, -0.15), (3.77, -0.40)),
        ((3.78, -0.59), (3.74, -0.80), (3.66, -1.00)),
        ((3.54, -1.65), (3.20, -2.06), (2.82, -2.22)),
    ], BLUE, 11)
    nerve = outline((3.61, -1.19), [((4.58, -1.06), (4.93, -1.81), (6.18, -1.76))], TEAL, 8)
    parts = VGroup(cornea, pupil, lens, retina, nerve)
    return VGroup(body, parts), parts


def spectrum():
    x_left, x_right, low, high = -6.4, -3.02, 380, 740
    grey_width = 0.66
    width = (x_right - x_left - 2 * grey_width) / len(RAINBOW)
    uv = block(grey_width, 1.46, x_left + grey_width / 2, 0, GREY, fill=0.31, stroke=0, radius=0.04)
    ir = uv.copy().move_to(p(x_right - grey_width / 2, 0))
    colors = VGroup(*[
        Rectangle(width=width, height=1.46, stroke_width=0, fill_color=c, fill_opacity=0.57)
        .move_to(p(x_left + grey_width + (i + 0.5) * width, 0)) for i, c in enumerate(RAINBOW)
    ])
    range_label = boxed_label(f"about {low}–{high} nm", GOLD, size=31).move_to(p(-4.72, 1.39))
    return VGroup(uv, ir), colors, range_label


class S02VisionPath(SpokenScene):
    def construct(self):
        world, icons, _ = split_world()
        eye, parts = eye_section()
        cornea, pupil, lens, retina, nerve = parts
        self.add(world, schematic())
        self.at("eyes detect light")
        icon = icons[0].copy()
        self.add(icon)
        self.play(FadeOut(world), ReplacementTransform(icon, eye), run_time=1.10)
        bands, colors, range_label = spectrum()
        self.play(FadeIn(bands), GrowFromEdge(colors, LEFT), run_time=0.63)
        self.at("about 380 to")
        self.play(FadeIn(range_label), run_time=0.42)
        edges = (colors.get_left()[0], colors.get_right()[0])
        inside_band = VGroup(*[
            Line(p(x, -0.76), p(x, 0.76), color=GOLD, stroke_width=5) for x in edges
        ])
        self.play(Create(inside_band), run_time=0.42)
        self.at("to 740 nanometers")
        beam = Polygon(p(-5.58, 0.60), p(-2.48, 0.12), p(-2.48, -0.12), p(-5.58, -0.60),
                       stroke_width=0, fill_color=GOLD, fill_opacity=0.75)
        self.play(GrowFromEdge(beam, LEFT), run_time=2.34, rate_func=linear)
        self.at("violet to red")
        self.play(LaggedStart(*[band.animate.set_fill(opacity=0.95) for band in colors],
                              lag_ratio=0.24), run_time=1.37)
        self.at("a nanometer is")
        definition = boxed_label("nanometer =\na billionth of a meter", TEXT, size=30).move_to(p(-4.48, 1.69))
        self.play(swap(range_label, definition, run_time=0.78))
        self.at("and ultraviolet and")
        outside_labels = VGroup(label("UV", -6.06, -1.13), label("IR", -3.34, -1.13))
        stops = VGroup(Line(p(-6.30, -0.62), p(-5.83, 0.61), color=GREY, stroke_width=6),
                       Line(p(-3.57, -0.62), p(-3.10, 0.61), color=GREY, stroke_width=6))
        self.play(FadeIn(outside_labels), FadeOut(beam, inside_band), run_time=0.48)
        self.play(Create(stops), bands.animate.set_fill(opacity=0.12), run_time=1.28)
        self.at("light crosses the")
        self.play(FadeOut(bands, colors, definition, outside_labels, stops), run_time=0.44)
        ray = VMobject(stroke_color=GOLD, stroke_width=7).start_new_path(p(-5.9, 0.04))
        ray.add_points_as_corners([p(-2.48, 0.04), p(-1.39, 0.04), p(-0.66, 0.04), p(3.79, 0.04)])
        cornea_name = label("cornea", -3.05, 1.90, BLUE)
        first_ray = ray.copy().pointwise_become_partial(ray, 0, 0.25)
        self.play(Create(first_ray), FadeIn(cornea_name), run_time=0.87)
        self.at("pupil and lends")
        pupil_name = label("pupil", -3.13, -1.05, BLUE)
        pupil_leader = Line(pupil_name.get_right() + RIGHT * 0.12, p(-1.39, -0.16),
                            color=TEXT, stroke_width=2)
        self.play(Transform(first_ray, ray.copy().pointwise_become_partial(ray, 0, 0.50)),
                  FadeIn(pupil_name), Create(pupil_leader), run_time=0.51)
        self.at("and lends onto")
        self.play(Transform(first_ray, ray.copy().pointwise_become_partial(ray, 0, 0.75)),
                  FadeIn(label("lens", 0.04, 1.48, BLUE)), run_time=0.47)
        self.at("sensitive retina")
        retina_name = label("retina", 4.38, 2.05, BLUE)
        self.play(Transform(first_ray, ray), FadeIn(retina_name), run_time=0.53)
        packets(self, [nerve], 1.12, count=3, radius=0.13)
        self.finish()


def retina_section():
    shell = outline((-1.10, 2.89), [
        ((1.50, 3.11), (3.05, 2.41), (3.53, 1.60)),
        ((4.15, 0.68), (3.85, -0.03), (3.97, -0.45)),
        ((4.48, -2.20), (1.92, -3.20), (-1.10, -2.75)),
        ((0.45, -1.98), (1.03, 1.97), (-1.10, 2.89)),
    ], BLUE, width=0, fill=0.30)
    upper = outline((-1.04, 2.82), [
        ((0.89, 2.89), (2.58, 2.53), (3.19, 1.34)),
        ((3.44, 0.92), (3.42, 0.57), (3.48, 0.36)),
        ((3.65, 0.17), (3.65, -0.08), (3.49, -0.26)),
        ((3.49, -0.54), (3.53, -0.69), (3.46, -0.83)),
    ], BLUE, 12)
    lower = outline((3.31, -1.35), [
        ((2.98, -2.09), (1.16, -2.83), (-1.04, -2.69)),
    ], BLUE, 12)
    exit_route = outline((3.40, -1.10), [
        ((4.45, -1.02), (4.96, -1.99), (6.24, -1.81)),
    ], TEAL, 8)
    return VGroup(shell, upper, lower, exit_route), upper, lower, exit_route


def receptors_on(route, positions, rods=False):
    icons = VGroup()
    color = BLUE if rods else GOLD
    for t in positions:
        pos = route.point_from_proportion(t)
        lo = route.point_from_proportion(max(0, t - 0.01))
        hi = route.point_from_proportion(min(1, t + 0.01))
        tangent = normalize(hi - lo)
        inward = np.cross(tangent, OUT)
        contact = pos + inward * 0.1
        outer = pos + inward * (0.63 if rods else 0.42)
        if rods:
            icons.add(Line(contact, outer, color=color, stroke_width=7).set_cap_style(CapStyleType.ROUND))
        else:
            icons.add(Polygon(contact, outer + tangent * 0.11, outer - tangent * 0.11,
                              color=color, stroke_width=1.2, fill_opacity=0.84))
    return icons


class S03RetinaReceptors(SpokenScene):
    def construct(self):
        eye, _ = eye_section()
        wall, upper, lower, nerve = retina_section()
        self.add(eye, schematic())
        self.at("the blind spot")
        self.play(ReplacementTransform(eye, wall), run_time=0.92)
        gap = Circle(radius=0.33, color=TEXT, stroke_width=3).move_to(p(3.45, -1.09))
        blind = label("blind spot", 5.22, -0.67, TEXT)
        self.play(Create(gap), FadeIn(blind), run_time=0.63)
        incident = Polygon(p(-3.97, -0.68), p(3.24, -1.07), p(3.24, -1.15), p(-3.97, -1.59),
                           stroke_width=0, fill_color=GOLD, fill_opacity=0.55)
        self.play(GrowFromEdge(incident, LEFT), run_time=1.20, rate_func=linear)
        self.play(FadeOut(incident), run_time=0.68)

        self.at("across the retina")
        self.play(FadeOut(blind, gap), run_time=0.31)
        scattered = VGroup(receptors_on(upper, [0.08, 0.21, 0.32, 0.43, 0.55, 0.90]),
                           receptors_on(lower, [0.22, 0.46, 0.68, 0.88]))
        self.play(LaggedStart(*[GrowFromPoint(m, m.get_center()) for m in scattered.family_members_with_points()],
                              lag_ratio=0.16), run_time=1.72)
        self.at("million cones detect")
        cone_total = boxed_label("cones: ~4.6 million total", GOLD, size=32).move_to(p(-3.32, 1.48))
        self.play(FadeIn(cone_total), run_time=0.45)
        self.play(Indicate(scattered, color=GOLD, scale_factor=1.04), run_time=1.10)

        self.at("they are densest")
        cluster = receptors_on(upper, np.linspace(0.63, 0.82, 7))
        focus = Ellipse(width=1.97, height=1.98, color=GOLD, stroke_width=3, fill_opacity=0.31)
        wall[0].set_z_index(-2)
        focus.move_to(p(2.85, 0.43)).set_z_index(-1)
        self.play(GrowFromCenter(focus), run_time=0.62)
        self.play(LaggedStart(*[FadeIn(cell, scale=0.35) for cell in cluster], lag_ratio=0.24), run_time=1.07)
        self.at("the fovea")
        fovea = label("fovea", 5.12, 0.34, GOLD)
        self.play(FadeIn(fovea), run_time=0.35)

        self.at("about 92 million")
        rods = VGroup(receptors_on(upper, [0.10, 0.14, 0.27, 0.37, 0.49, 0.93, 0.98], rods=True),
                      receptors_on(lower, [0.08, 0.34, 0.58, 0.77, 0.86], rods=True))
        self.play(LaggedStart(*[GrowFromPoint(m, m.get_start()) for m in rods.family_members_with_points()],
                              lag_ratio=0.14), FadeOut(focus), run_time=0.97)
        self.at("million rods sit")
        rod_total = boxed_label("rods: ~92 million total", BLUE, size=32).move_to(p(-3.32, 0.54))
        self.play(FadeIn(rod_total), run_time=0.52)
        self.at("trading sharpness for")
        glow = Ellipse(width=2.8, height=1.48, stroke_width=0, fill_color=BLUE, fill_opacity=0.19).move_to(p(1.85, 1.68))
        self.play(FadeIn(glow), run_time=0.39)
        cone_signal = outline((3.48, 0.13), [((4.47, 0.18), (4.18, -1.43), (6.24, -1.81))], TEAL, 3)
        rod_signal = outline((2.40, 1.84), [((4.40, 1.23), (4.24, -1.44), (6.24, -1.81))], TEAL, 3)
        packets(self, [cone_signal, rod_signal], 1.76, count=3, radius=0.13)
        self.play(ReplacementTransform(wall, eye), FadeOut(scattered, cluster, rods, cone_total, rod_total,
                                                           fovea, glow), run_time=0.69)
        self.finish()


def ear_section():
    body = outline((-2.02, 1.60), [
        ((-1.64, 2.75), (0.10, 2.93), (1.94, 2.63)),
        ((3.60, 2.42), (4.18, 1.44), (4.04, 0.02)),
        ((3.99, -1.43), (3.06, -2.78), (1.36, -2.74)),
        ((-0.10, -2.66), (-1.82, -2.37), (-2.08, -1.44)),
        ((-2.40, -0.80), (-1.63, -0.56), (-1.76, -0.14)),
        ((-2.56, 0.07), (-2.59, 1.11), (-2.02, 1.60)),
    ], BLUE, fill=0.29)
    canal = outline((-2.14, 0.53), [
        ((-1.50, 0.88), (-0.55, 0.91), (0.12, 0.56)),
        ((0.02, 0.31), (-0.02, -0.03), (0.12, -0.35)),
        ((-0.59, -0.39), (-1.40, -0.07), (-2.14, -0.03)),
        ((-2.29, 0.08), (-2.30, 0.30), (-2.14, 0.53)),
    ], BLUE, 3, fill=0.26).set_fill(BG, opacity=0.88)
    drum = outline((0.10, -0.48), [((-0.23, -0.22), (-0.19, 0.35), (0.20, 0.76))], BLUE, 10)
    joints = [p(0.17, 0.42), p(0.63, 0.96), p(1.08, 0.55), p(1.63, 0.74)]
    bones = VGroup(*[
        VGroup(Line(a, b, color=TEXT, stroke_width=12).set_cap_style(CapStyleType.ROUND),
               Dot(b, radius=0.13, color=BLUE, stroke_color=TEXT, stroke_width=2))
        for a, b in zip(joints, joints[1:])
    ])
    return VGroup(body, canal), drum, bones


def spiral():
    theta = np.linspace(0, 2.0 * TAU, 250)
    r = 1.20 - 1.06 * theta / theta[-1]
    xs = 2.47 + r * np.cos(theta + 2.6)
    ys = 0.42 + r * np.sin(theta + 2.6)
    path = VMobject(stroke_width=7, stroke_color=BLUE).set_points_as_corners(
        [p(1.63, 0.74), *[p(x, y) for x, y in zip(xs, ys)]]
    )
    return path


def cochlea_strip():
    wall = outline((-5.92, 1.93), [
        ((-3.92, 2.76), (3.26, 2.40), (5.71, 1.52)),
        ((6.56, 1.17), (6.27, -1.29), (5.61, -1.62)),
        ((2.81, -2.58), (-3.03, -2.59), (-5.91, -1.84)),
        ((-6.36, -1.57), (-6.40, 1.70), (-5.92, 1.93)),
    ], BLUE, fill=0.30)
    floor = outline((-5.98, -1.23), [
        ((-3.97, -1.39), (2.66, -1.26), (5.78, -0.91)),
    ], BLUE, 6)
    return VGroup(wall, floor)


def hair_cells(phase=0.0, activity=None, load=1.0, damaged=False):
    result = VGroup()
    for i, x in enumerate(np.linspace(-5.60, 5.55, 19)):
        y = -1.25 + 0.30 * ((x + 5.60) / 11.15)**2
        length = 0.59 + 0.41 * i / 18
        if damaged and i in (2, 4, 6):
            length *= 0.35
        bend = 0.0 if activity is None else load * activity(x) * np.sin(phase - x * 1.28)
        body = block(0.31, 0.48, x, y + 0.26, BLUE, fill=0.62, stroke=1.8, radius=0.12)
        hairs = VGroup(*[
            outline((x + dx, y + 0.46), [
                ((x + dx, y + 0.59), (x + dx + bend * 0.35, y + 0.64),
                 (x + dx + bend, y + length + factor)),
            ], BLUE, 2.8)
            for dx, factor in [(-0.095, -0.04), (0, 0.02), (0.095, 0.11)]
        ])
        result.add(VGroup(body, hairs))
    return result


def auditory_motion(scene, cells, seconds, zone, turns=1.5, color=GOLD, along=()):
    if zone == "base":
        lo, hi, amp, cycles = -6.15, -0.68, 0.31, 4.3
    elif zone == "tip":
        lo, hi, amp, cycles = -5.95, 6.10, 0.46, 1.85
    else:
        lo, hi, amp, cycles = -6.12, 6.12, 0.63, 3.3
    field = sound_field(lo, hi, 0.91, 0, cycles=cycles, color=color)

    def flex(mob, alpha):
        head = interpolate(lo, hi, alpha)
        phase = alpha * TAU * turns
        if zone == "tip":
            activity = lambda x: np.exp(-((x - head) / 1.85)**2) * (0.24 + 0.76 * (x > 1.25))
        else:
            activity = lambda x: np.exp(-((x - head) / 2.2)**2)
        mob.become(hair_cells(phase, activity, load=amp * 0.84))

    def ripple(mob, alpha):
        phase = alpha * TAU * turns
        shape = sound_field(lo, hi, 0.91, phase, cycles=cycles, color=color)
        fade = min(1, alpha * 8, (1 - alpha) * 9)
        for i, curve in enumerate(shape):
            curve.set_stroke(opacity=fade * (1 if i == 1 else 0.57))
        mob.become(shape)

    field.set_stroke(opacity=0)
    scene.play(UpdateFromAlphaFunc(field, ripple, rate_func=linear),
               UpdateFromAlphaFunc(cells, flex, rate_func=linear), *along, run_time=seconds)
    scene.remove(field)
    cells.become(hair_cells())


def hair_signal(x):
    return outline((x, -1.07), [
        ((x, -2.44), (3.11, -2.57), (6.38, -2.44)),
    ], TEAL, 4)


class S04HearingCochlea(SpokenScene):
    def construct(self):
        eye, _ = eye_section()
        ear, drum, bones = ear_section()
        self.add(eye, schematic())
        self.at("healthy young people")
        self.play(ReplacementTransform(eye, ear), run_time=1.09)
        self.add(drum)
        heading = label("healthy young listeners", -4.46, 2.40, TEXT)
        sound_range = boxed_label("about 20–20,000 Hz", GOLD, size=31).move_to(p(-4.53, 1.65))
        self.play(FadeIn(heading), run_time=0.35)
        self.at("hear about 20")
        self.play(FadeIn(sound_range), run_time=0.54)
        pass_wave(self, lambda phase: sound_field(-6.35, -2.22, 0.20, phase, cycles=2), 1.94, turns=1.2)
        self.at("cycles per second")
        unit = boxed_label("cycles per second", GOLD, size=31).move_to(sound_range)
        self.play(swap(sound_range, unit, run_time=0.54))
        pass_wave(self, lambda phase: sound_field(-6.35, -2.22, 0.20, phase, cycles=3.4), 1.54)

        self.at("waves vibrate the")
        self.play(FadeOut(heading, unit), run_time=0.34)
        drum_label = label("eardrum", -0.88, -1.68, BLUE)
        drum_rest = drum.copy()
        vibration = UpdateFromAlphaFunc(
            drum, lambda mob, a: mob.become(drum_rest.copy().stretch(1 + 0.46 * np.sin(TAU * 3 * a), 0)),
            rate_func=linear)
        pass_wave(self, lambda phase: sound_field(-6.20, 0.0, 0.16, phase, cycles=3.6), 2.07,
                  alongside=(vibration, FadeIn(drum_label)))

        self.at("three middle ear")
        bone_label = label("middle-ear bones", 0.44, 1.77, TEXT)
        self.play(LaggedStart(*[GrowFromCenter(bone) for bone in bones], lag_ratio=0.22),
                  FadeOut(drum_label), run_time=0.83)
        self.play(FadeIn(bone_label), run_time=0.30)
        self.at("move fluid in")
        coil = spiral()
        channel = coil.copy().set_stroke(BLUE, width=19, opacity=0.31)
        bone_rest = bones.copy()
        rock = UpdateFromAlphaFunc(
            bones, lambda mob, a: mob.become(bone_rest.copy().rotate(0.13 * np.sin(TAU * a), about_point=p(0.17, 0.42))),
            rate_func=linear)
        self.play(Create(channel), Create(coil), rock, run_time=1.04)
        self.at("in a tube")
        coil_label = label("cochlea", 2.08, -1.47, BLUE)
        self.play(FadeOut(bone_label), FadeIn(coil_label), run_time=0.25)
        packets(self, [coil], 1.50, color=BLUE, count=3, radius=0.12)
        strip = cochlea_strip()
        cells = hair_cells()
        self.play(FadeOut(coil_label), run_time=0.23)
        self.play(FadeOut(ear, drum, bones, channel),
                  ReplacementTransform(coil, strip), FadeIn(cells), run_time=0.70)

        self.at("ripples bend hair")
        auditory_motion(self, cells, 1.18, "base")
        self.at("base for high", lead=0.6)
        base = label("base (high pitch)", -3.88, 2.90, BLUE)
        self.play(FadeIn(base), run_time=0.25)
        high_signal = packet_motion([hair_signal(-4.50)], count=4, radius=0.15,
                                    rate=1.25)
        auditory_motion(self, cells, 1.48, "base", turns=2.25, along=(high_signal,))
        self.at("and at the tip")
        tip = label("tip (low pitch)", 3.62, 2.88, BLUE)
        self.play(FadeOut(base), FadeIn(tip), run_time=0.25)
        auditory_motion(self, cells, 1.14, "tip", turns=0.8)
        packets(self, [hair_signal(4.30)], 0.60, count=3, radius=0.13)
        self.play(FadeOut(tip), run_time=0.20)
        self.finish()


class S05HearingLimitGuidingIdea(SpokenScene):
    def construct(self):
        strip, cells = cochlea_strip(), hair_cells()
        self.add(strip, cells, schematic())
        self.at("bent hair cells")
        auditory_motion(self, cells, 1.12, "base")
        self.at("trigger nerve signals")
        packets(self, [hair_signal(-4.5)], 2.08, radius=0.16, count=5)
        self.at("each sensory system")
        auditory_motion(self, cells, 2.9, "base", turns=2.8)
        self.at("to translate one")
        packets(self, [hair_signal(-4.5)], 2.55, radius=0.16, count=5)
        self.at("with built in limits")
        auditory_motion(self, cells, 2.22, "tip", turns=1.3)
        self.at("long or repeated")
        exposure = label("long or repeated exposure", 0, 2.98, RED)
        auditory_motion(self, cells, 2.42, "full", turns=3, color=RED, along=(FadeIn(exposure),))
        self.at("85 a weighted")
        threshold = boxed_label("≥ 85 dBA", RED, size=33).move_to(p(-4.84, -2.73))
        auditory_motion(self, cells, 1.82, "full", turns=2.8, color=RED, along=(FadeIn(threshold),))
        self.at("can damage hearing")
        risk = label("risk of hearing damage", 0, 2.98, RED)
        speaker = Polygon(p(4.83, 2.40), p(5.00, 2.40), p(5.27, 2.63), p(5.27, 2.02),
                          p(5.00, 2.21), p(4.83, 2.21), color=TEXT, fill_opacity=0.63)
        minus = Line(p(5.48, 2.33), p(5.81, 2.33), color=TEXT, stroke_width=4)
        self.play(swap(exposure, risk, run_time=0.45),
                  Transform(cells, hair_cells(damaged=True), run_time=0.69),
                  FadeIn(VGroup(speaker, minus), run_time=0.32))
        self.finish()


def skin_patch(x=0, width=11.8, center=-0.42, height=3.18):
    left, right = x - width / 2, x + width / 2
    top = center + height / 2
    bottom = center - height / 2
    base = outline((left, top - 0.23), [
        ((left + 0.26 * width, top + 0.22), (left + 0.74 * width, top + 0.22), (right, top - 0.23)),
        ((right + 0.14, center + 0.2), (right + 0.07, bottom + 0.33), (right - 0.18, bottom)),
        ((x + 0.22 * width, bottom - 0.20), (x - 0.22 * width, bottom - 0.20), (left + 0.18, bottom)),
        ((left - 0.07, bottom + 0.33), (left - 0.14, center + 0.2), (left, top - 0.23)),
    ], GREEN, 4, fill=0.28)
    surface = outline((left + 0.07, top - 0.73), [
        ((left + 0.25 * width, top - 0.36), (left + 0.75 * width, top - 0.36), (right - 0.07, top - 0.73)),
    ], GREEN, 4)
    return VGroup(base, surface)


def touch_receptors(xs, surface_y=0.74):
    return VGroup(*[
        VGroup(Ellipse(width=0.28, height=0.40, color=GREEN, stroke_width=3, fill_opacity=0.47)
               .move_to(p(x, surface_y - 0.59)),
               outline((x, surface_y - 0.79),
                       [((x, surface_y - 1.13), (x - 0.15, surface_y - 1.25), (x + 0.02, surface_y - 1.56))],
                       GREEN, 3))
        for x in xs
    ])


def branch():
    routes = [
        ((0.09, -2.04), [((0.18, -1.23), (-0.60, -0.65), (-0.33, 0.07)),
                         ((-0.7, 0.51), (-1.63, 0.25), (-1.92, 0.86))]),
        ((-0.33, 0.07), [((-0.09, 0.24), (0.42, 0.29), (0.48, 0.86))]),
        ((-0.12, -0.68), [((0.24, -0.46), (1.31, -0.70), (1.88, 0.48)),
                          ((1.99, 0.67), (2.34, 0.64), (2.45, 0.79))]),
        ((1.46, -0.03), [((1.32, 0.20), (1.36, 0.33), (1.24, 0.55))]),
        ((-1.52, 0.51), [((-1.77, 0.41), (-2.16, 0.47), (-2.37, 0.70))]),
    ]
    return VGroup(*[outline(start, curves, RED, 7 if i == 0 else 5)
                    for i, (start, curves) in enumerate(routes)])


def skin_with_branch():
    return VGroup(skin_patch(), branch())


class S06TouchAndNociceptors(SpokenScene):
    def construct(self):
        strip, cells = cochlea_strip(), hair_cells(damaged=True)
        skin = skin_patch()
        self.add(strip, cells, schematic())
        self.at("from waves we")
        self.play(ReplacementTransform(strip, skin), FadeOut(cells), run_time=1.32)
        pad = block(1.70, 0.64, -3.62, 2.55, GREEN, fill=0.53)
        self.play(FadeIn(pad), run_time=0.53)
        self.at("skin receptors detect")
        receptors = touch_receptors(np.linspace(-4.8, 4.8, 9))
        self.play(LaggedStart(*[FadeIn(r) for r in receptors], lag_ratio=0.10), run_time=0.55)
        self.at("detect pressure")
        self.play(pad.animate.shift(DOWN * 1.24), run_time=0.67)
        self.at("stretch and temperature")
        self.play(skin.animate.stretch(1.055, 0), run_time=0.55)
        self.at("and temperature")
        heat = VGroup(*[wave(-0.48, 0.48, h, RED, amplitude=0.13, cycles=1.4, width=4)
                        for h in (1.54, 1.83, 2.12)])
        self.play(FadeIn(heat, shift=DOWN * 0.27), run_time=1.05)
        self.play(FadeOut(pad, heat), run_time=0.35)

        self.at("touch receptors pack")
        fine = skin_patch(-3.15, 5.42)
        broad = skin_patch(3.15, 5.42)
        fine_cells = touch_receptors(np.linspace(-5.24, -1.06, 9))
        coarse_cells = touch_receptors([1.30, 3.15, 5.01])
        patch_pair = VGroup(fine, broad)
        self.play(ReplacementTransform(skin, patch_pair), ReplacementTransform(receptors, fine_cells), run_time=0.96)
        bumps = VGroup(*[Circle(radius=0.13, color=GREEN, fill_opacity=0.70, stroke_width=2).move_to(p(x, 1.54))
                         for x in (-4.93, -4.51, -4.10)])
        fingertip = label("fingertip", -3.16, 2.55, GREEN)
        self.at("tightly in fingertips")
        self.play(FadeIn(bumps, shift=DOWN * 0.23), FadeIn(fingertip), run_time=0.98)
        self.at("farther apart on")
        back = label("back", 3.15, 2.55, GREEN)
        self.play(LaggedStart(*[GrowFromCenter(cell) for cell in coarse_cells], lag_ratio=0.25), FadeIn(back), run_time=1.19)

        self.at("no susceptors are")
        close = skin_patch()
        self.play(ReplacementTransform(patch_pair, close),
                  FadeOut(fine_cells, coarse_cells, fingertip, back, bumps), run_time=0.57)
        endings = branch()
        self.play(LaggedStart(*[Create(route) for route in endings], lag_ratio=0.19), run_time=0.52)
        self.at("nerve endings warning")
        name = label("nociceptors", 0, -2.77, RED)
        self.play(FadeIn(name), run_time=0.42)
        self.at("damaging heat")
        heat = VGroup(*[wave(-2.99, -1.53, y, RED, amplitude=0.14, cycles=1.5, width=4)
                        for y in (1.53, 1.88, 2.23)])
        self.play(FadeIn(heat, shift=DOWN * 0.37), run_time=0.87)
        self.at("intense pressure")
        force = Arrow(p(0.48, 2.69), p(0.48, 1.16), buff=0, stroke_width=10,
                      max_tip_length_to_length_ratio=0.26, color=RED)
        self.play(GrowArrow(force), run_time=0.87)
        self.at("irritating chemicals")
        irritants = VGroup(*[bead(x, y, 0.14, PURPLE) for x, y in [(2.32, 2.18), (2.73, 1.81), (3.05, 2.24)]])
        self.play(FadeIn(irritants, shift=DOWN * 0.56), run_time=0.76)
        self.play(FadeOut(name, heat, force, irritants), run_time=0.52)
        self.finish()


def temperature_gauge():
    # The liquid stays at room temperature throughout the question and the reveal.
    x, low, high = -5.27, -1.39, 1.70
    track = block(0.36, high - low, x, (high + low) / 2, GREY, fill=0.17, radius=0.15)
    liquid = block(0.19, 1.27, x, low + 0.63, RED, fill=0.92, stroke=1.5, radius=0.08)
    bulb = bead(x, low, 0.31, RED)
    tick = Line(p(x - 0.34, 1.19), p(x - 0.19, 1.19), color=GREY, stroke_width=4)
    mark = label("43 °C", -6.22, 1.19, TEXT, 28)
    room = label("room temperature", -5.15, -2.22, TEXT, 28)
    return VGroup(track, liquid, bulb, tick, mark, room)


def gate_picture(open_gate=False, with_drop=False):
    body = outline((-3.51, -1.83), [
        ((-1.25, -2.06), (-0.43, -1.38), (0.45, -0.86)),
        ((1.26, -0.40), (2.29, -0.56), (2.91, -0.53)),
        ((2.95, -0.02), (2.95, 0.06), (2.91, 0.53)),
        ((1.73, 0.56), (0.98, 0.61), (0.41, 1.02)),
        ((-0.64, 1.80), (-1.80, 2.13), (-3.51, 1.83)),
        ((-3.79, 0.91), (-3.79, -0.84), (-3.51, -1.83)),
    ], RED, 4, fill=0.27)
    aperture = block(1.53, 1.48, -2.78, 0.09, RED, fill=0.84 if open_gate else 0.60, stroke=3.4)
    slit = block(1.16, 0.42, -2.78, 0.03, BG, fill=1, stroke=0, radius=0.13)
    slit.set_fill(BG, 1)
    flap = Line(p(-3.27, 0.07), p(-2.26, 0.07), stroke_width=12, color=RED).set_cap_style(CapStyleType.ROUND)
    if open_gate:
        flap.rotate(0.79, about_point=p(-3.27, 0.07))
    drop = bead(-2.62, 0.10, 0.29, RED)
    fixed = VGroup(body, aperture, slit)
    return VGroup(fixed, flap, *([drop] if with_drop else [])), flap, drop


def prediction():
    card = question_card("Quiet or burning?", ["○  quiet", "○  burning warning"],
                         y=2.21, size=40, chip_size=29, left=-2.14)
    for choice in card.chips:
        choice[0].set_fill(GREY, opacity=0.32)
    return card


class S07PredictCapsaicin(SpokenScene):
    def construct(self):
        skin = skin_with_branch()
        picture, flap, drop = gate_picture()
        self.add(skin, schematic())
        self.at("a heat sensitive gate")
        self.play(ReplacementTransform(skin, picture), run_time=1.06)
        thermometer = temperature_gauge()
        self.at("in a nociceptor")
        self.play(FadeIn(thermometer), run_time=0.75)
        self.at("opens above about")
        threshold = boxed_label("opens above about 43 °C", RED, size=30).move_to(p(-0.76, -2.57))
        aperture = picture[0][1]
        self.play(Indicate(aperture, color=RED, scale_factor=1.13), FadeIn(threshold), run_time=1.28)

        self.at("suppose capsaicin")
        token = bead(-4.36, 0.03, 0.54, RED)
        label_capsaicin = label("capsaicin", -2.29, 2.57, RED)
        self.play(FadeIn(token), run_time=0.49)
        self.play(FadeIn(label_capsaicin), run_time=0.37)
        self.play(token.animate.move_to(p(-3.47, 0.03)), run_time=2.55, rate_func=linear)
        self.at("opens that same")
        self.play(Rotate(flap, angle=0.79, about_point=p(-3.27, 0.07)),
                  aperture.animate.set_fill(RED, opacity=0.84),
                  token.animate.scale(drop.width / token.width).move_to(drop.get_center()), run_time=1.57)
        self.at("without extra heat")
        self.play(FadeOut(threshold, label_capsaicin), run_time=0.43)
        card = prediction()
        self.play(FadeIn(card.question), run_time=0.45)
        self.at("nerve stay quiet")
        self.play(FadeIn(card.chips[0]), run_time=0.41)
        self.at("fire a burning", lead=0)
        choice_box, choice_text = card.chips[1]
        outline_box = choice_box.copy().set_fill(opacity=0)
        self.play(Create(outline_box), run_time=1.63, rate_func=linear)
        self.play(Transform(outline_box, choice_box), FadeIn(choice_text),
                  run_time=0.63, rate_func=linear)
        self.finish()


class S08PredictPause(NarratedScene):
    def construct(self):
        picture, _, _ = gate_picture(open_gate=True, with_drop=True)
        self.add(picture, temperature_gauge(), prediction(), schematic())
        self.wait(self.narration_s)


def gate_axon():
    return outline((2.86, 0), [((3.38, -0.03), (3.53, -0.57), (4.25, -0.55))], TEAL, 7)


class S09RevealAndPainControl(SpokenScene):
    def construct(self):
        picture, _, _ = gate_picture(open_gate=True, with_drop=True)
        thermometer, question = temperature_gauge(), prediction()
        self.add(picture, thermometer, question, schematic())
        self.at("a burning warning")
        choice = question.chips[1]
        target = brain()
        axon = gate_axon()
        self.add(target)
        self.play(choice[0].animate.set_stroke(RED, width=4).set_fill(RED, opacity=0.32),
                  choice[1].animate.set_color(RED), Create(axon), run_time=0.55)
        whole_signal = outline((-2.31, 0.01), [
            ((-0.99, 0.07), (0.75, 0.08), (2.86, 0.0)),
            ((3.38, -0.03), (3.53, -0.57), (4.25, -0.55)),
            ((4.47, -0.53), (4.73, -0.42), (5.0, -0.20)),
        ], TEAL, 3)
        packets(self, [whole_signal], 1.70, count=3, radius=0.22, rim=RED, rate=1.0)

        self.at("opening that channel")
        self.play(FadeOut(question), run_time=0.34)
        warning = label("heat warning", 1.12, 2.28, RED)
        packets(self, [whole_signal], 2.89, count=4, radius=0.18, rim=RED,
                alongside=(FadeIn(warning),))
        self.at("so the pepper feels")
        self.play(Indicate(target, color=RED, scale_factor=1.025), run_time=1.52)
        self.at("yet pain is", lead=0)
        direct = caption("Pain ≠ a direct injury meter", size=34)
        self.play(swap(warning, direct, run_time=0.67))
        self.wait(1.6)
        self.play(FadeOut(thermometer, axon, direct), ReplacementTransform(picture, skin_patch(-2.28, 7.1)), run_time=0.62)
        self.finish()


def motion_head():
    shape = outline((-4.06, -2.46), [
        ((-4.08, -2.00), (-3.96, -1.46), (-4.41, -0.67)),
        ((-5.24, 1.39), (-3.67, 2.78), (-2.09, 2.65)),
        ((-0.78, 2.71), (0.03, 1.90), (0.01, 0.95)),
        ((0.13, 0.62), (0.75, 0.31), (0.71, 0.06)),
        ((0.70, -0.11), (0.29, -0.10), (0.26, -0.20)),
        ((0.12, -0.41), (0.56, -1.18), (-0.02, -1.35)),
        ((-0.56, -1.56), (-1.16, -0.94), (-1.52, -1.45)),
        ((-1.71, -1.86), (-1.43, -2.22), (-1.18, -2.45)),
        ((-1.97, -2.57), (-3.35, -2.57), (-4.06, -2.46)),
    ], GREEN, fill=0.25)
    inner = canals().set_height(2.45).move_to(p(-2.82, 0.75))
    cochlea = spiral().set_width(0.92).move_to(p(-1.35, -0.26)).set_stroke(GREEN, width=4, opacity=0.55)
    organs = VGroup(*[Ellipse(width=w, height=h, color=GREEN, stroke_width=4,
                              fill_opacity=0.68).rotate(a).move_to(p(x, y))
                      for w, h, a, x, y in [(0.57, 0.36, 0.17, -2.37, -0.22),
                                             (0.40, 0.52, -0.32, -2.69, -0.44)]])
    return VGroup(shape, inner, cochlea, organs), inner, organs


def motion_route(start):
    return outline(start, [((0.80, -0.64), (2.17, -0.40), (4.25, -0.26))], TEAL, 5)


def limb():
    upper = outline((-5.08, 0.72), [
        ((-4.18, -0.08), (-2.66, -0.55), (-1.54, -0.85)),
        ((-0.77, -0.98), (-0.61, -1.53), (-1.08, -1.87)),
        ((-1.90, -2.36), (-3.91, -1.53), (-5.17, -0.47)),
        ((-5.51, -0.12), (-5.38, 0.42), (-5.08, 0.72)),
    ], GREEN, fill=0.26)
    pivot = p(-1.32, -1.32)
    fore = outline((-1.42, -0.77), [
        ((-0.25, -0.72), (0.64, -0.47), (1.51, -0.18)),
        ((2.13, -0.07), (2.24, -0.46), (1.85, -0.65)),
        ((0.73, -1.31), (-0.22, -1.73), (-1.31, -1.91)),
        ((-1.99, -1.85), (-2.07, -1.04), (-1.42, -0.77)),
    ], GREEN, fill=0.31)
    muscle = Ellipse(width=2.12, height=0.84, fill_opacity=0.63, stroke_width=3,
                     color=GREEN).rotate(-0.49).move_to(p(-3.55, -0.60))
    tendon = Line(p(-2.65, -1.02), p(-1.68, -1.28), stroke_width=7, color=GREEN)
    sites = VGroup(bead(-3.55, -0.60, 0.18, GREEN), bead(-2.22, -1.15, 0.18, GREEN),
                   bead(*pivot[:2], 0.18, GREEN))
    return VGroup(upper, fore, muscle, tendon), fore, sites, pivot


def bent_limb():
    arm, fore, sites, pivot = limb()
    fore.rotate(0.98, about_point=pivot)
    return VGroup(arm, sites)


class S10BalanceKinesthesis(SpokenScene):
    def construct(self):
        skin = skin_patch(-2.28, 7.1)
        target = brain()
        self.add(skin, target, schematic())
        head, inner, organs = motion_head()
        self.at("two more body")
        self.play(ReplacementTransform(skin, head), run_time=1.16)
        route = motion_route((-1.69, -0.65))
        route_line = route.copy().set_stroke(opacity=0.45)
        self.play(Create(route_line), run_time=0.57)
        self.at("fluid filled canals")
        rotation_center = p(-2.44, -0.54)
        self.play(Rotate(head, angle=-0.15, about_point=rotation_center), run_time=0.76)
        fluid = inner[0].copy()
        packets(self, [fluid], 2.38, color=GREEN, count=4, radius=0.14, rim=TEXT, rate=0.85)

        self.at("tiny motion organ")
        tilt_center = p(-2.44, -0.54)
        self.play(Rotate(head, angle=0.35, about_point=tilt_center), run_time=1.25)
        gravity = Arrow(p(-5.62, 0.63), p(-5.62, -0.85), buff=0, stroke_width=6, color=GREY)
        self.at("tilt and gravity")
        self.play(GrowArrow(gravity), organs.animate.set_fill(GREEN, opacity=0.95)
                  .set_stroke(TEXT, width=5), run_time=1.17)
        self.at("they support your")
        vestibular = boxed_label("vestibular sense", GREEN, size=33).move_to(p(-0.60, -3.22))
        packets(self, [route], 2.53, radius=0.23, count=4,
                alongside=(FadeIn(vestibular), FadeOut(gravity)))

        self.at("limb position sense")
        arm, fore, sites, pivot = limb()
        limb_route = motion_route((-1.32, -1.32))
        self.play(ReplacementTransform(head, arm), Transform(route_line, limb_route.copy().set_stroke(opacity=0.45)),
                  FadeOut(vestibular), run_time=1.02)
        name = label("kinesthesis", -2.28, 2.32, GREEN, 36)
        self.play(Rotate(fore, angle=0.98, about_point=pivot), FadeIn(name), run_time=1.24)
        self.at("muscle tendon and")
        self.play(LaggedStart(*[GrowFromCenter(site) for site in sites], lag_ratio=0.39), run_time=1.15)
        packets(self, [limb_route], 1.21, radius=0.15, count=3, alongside=(FadeOut(name),))
        self.remove(route_line)
        self.finish()


def taste_bud():
    tissue = block(7.67, 3.90, -1.43, -0.31, PURPLE, fill=0.22)
    cup = outline((-1.93, 1.64), [
        ((-2.03, 1.03), (-3.54, 0.69), (-3.55, -0.60)),
        ((-3.62, -1.89), (0.50, -1.83), (0.55, -0.58)),
        ((0.65, 0.69), (-0.91, 1.08), (-0.95, 1.64)),
        ((-1.14, 1.49), (-1.67, 1.49), (-1.93, 1.64)),
    ], PURPLE, 5, fill=0.34)
    cells = VGroup(*[
        outline((-1.45 + d, -1.04), [
            ((-1.46 + d * 1.25, -0.19), (-1.42 + d * 0.68, 0.61), (-1.44 + d * 0.26, 1.18)),
        ], PURPLE, 8)
        for d in (-1.24, -0.75, -0.25, 0.25, 0.75, 1.24)
    ])
    return VGroup(tissue, cup, cells)


def smell_world():
    nose = outline((-5.58, 2.38), [
        ((-3.53, 2.89), (-1.06, 2.45), (0.35, 1.10)),
        ((0.92, 0.03), (0.14, -1.77), (-1.46, -2.33)),
        ((-2.44, -2.62), (-3.79, -2.55), (-4.20, -1.84)),
        ((-4.58, -1.31), (-5.08, -1.95), (-5.93, -1.64)),
        ((-6.46, -1.42), (-6.69, -1.05), (-6.17, -0.51)),
        ((-5.12, 0.51), (-5.20, 1.42), (-5.58, 2.38)),
    ], PURPLE, fill=0.28)
    air = outline((-5.82, -1.25), [
        ((-4.59, -0.79), (-4.10, -0.95), (-3.44, -0.37)),
        ((-2.45, 0.64), (-1.27, 0.98), (-0.13, 1.05)),
        ((-0.83, 0.24), (-0.96, -0.73), (-1.77, -1.24)),
        ((-2.71, -1.97), (-3.91, -1.63), (-4.48, -1.38)),
        ((-4.86, -1.17), (-5.21, -1.39), (-5.82, -1.25)),
    ], PURPLE, 4, fill=0.90).set_fill(BG, 0.86)
    nasal = VGroup(nose, air)
    receptors = VGroup(*[
        Line(p(-1.48 + i * 0.22, 0.66 + i * 0.071), p(-1.40 + i * 0.22, 0.45 + i * 0.071),
             color=PURPLE, stroke_width=6).set_cap_style(CapStyleType.ROUND) for i in range(6)
    ])
    bulb = Ellipse(width=1.02, height=0.54, color=TEAL, stroke_width=4,
                   fill_opacity=0.54).rotate(-0.29).move_to(p(1.22, 1.20))
    cortex = Ellipse(width=0.79, height=0.47, color=PURPLE, stroke_width=4,
                     fill_opacity=0.83).rotate(0.4).move_to(p(4.71, -0.64))
    first = outline((-0.42, 0.98), [((0.02, 1.16), (0.45, 1.32), (1.22, 1.20))], TEAL, 5)
    second = outline((1.22, 1.20), [((3.06, 0.82), (2.85, -0.81), (4.71, -0.64))], TEAL, 5)
    return nasal, receptors, bulb, cortex, first, second


class S11TasteAndSmell(SpokenScene):
    def construct(self):
        arm = bent_limb()
        target = brain()
        self.add(arm, target, schematic())
        bud = taste_bud()
        self.at("chemical senses")
        self.play(ReplacementTransform(arm, bud), run_time=1.2)
        taste_route = outline((-3.99, 2.65),
                             [((-2.79, 2.57), (-1.49, 2.25), (-1.46, 1.21))], PURPLE, 4)
        packets(self, [taste_route], 2.08, color=PURPLE, count=4, radius=0.22, rate=1.04)

        self.at("taste buds detect")
        old = label("taste bud", -1.50, -2.73, PURPLE)
        self.play(FadeIn(old), run_time=0.28)
        for phrase, taste in (
            ("detect sweet", "sweet"),
            ("sour salty bitter", "sour"),
            ("salty bitter and", "salty"),
            ("bitter and savory", "bitter"),
            ("and savory", "savory"),
            ("also called umami", "umami"),
        ):
            self.at(phrase, lead=0.05)
            new = label(taste, 1.38, 2.22, PURPLE, 36)
            if taste == "sweet":
                name_change = FadeIn(new)
            else:
                name_change = swap(previous, new, run_time=0.36)
            if taste == "umami":
                self.play(name_change)
            else:
                def respond(mob, alpha):
                    mob.set_fill(PURPLE, opacity=0.34 + 0.30 * np.sin(PI * alpha))
                self.play(name_change, UpdateFromAlphaFunc(bud[1], respond), run_time=0.43)
            previous = new
        self.play(Indicate(bud[2], color=PURPLE, scale_factor=1.06), run_time=1.23)

        self.at("smell receptors catch")
        nose, receptors, bulb, cortex, first, second = smell_world()
        self.play(FadeOut(old, previous), run_time=0.18)
        self.play(ReplacementTransform(bud[0], nose[0]), ReplacementTransform(bud[1], nose[1]),
                  FadeOut(bud[2]), run_time=0.69)
        self.play(FadeIn(receptors), run_time=0.29)
        nose_name = label("smell receptors", -1.9, 3.01, PURPLE)
        airborne = outline((-6.57, -1.28), [
            ((-4.15, -0.99), (-3.03, -0.76), (-2.35, -0.10)),
            ((-1.91, 0.39), (-1.24, 0.55), (-0.66, 0.78)),
        ], PURPLE, 5)
        packets(self, [airborne], 2.18, color=PURPLE, count=5, radius=0.14,
                alongside=(FadeIn(nose_name),))
        self.at("signals travel through")
        self.play(Create(first), FadeIn(bulb), run_time=0.76)
        bulb_name = label("olfactory bulb", 1.39, 2.25, TEAL)
        packets(self, [first], 0.98, count=2, alongside=(FadeIn(bulb_name),))

        self.at("the brain's smell")
        area = label("brain smell area", 4.87, -2.34, PURPLE)
        self.play(Create(second), FadeIn(cortex), run_time=0.55)
        packets(self, [second], 1.28, count=3, alongside=(FadeIn(area),))
        cortex_name = label("primary olfactory cortex", 4.61, -2.34, PURPLE, 29)
        self.play(swap(area, cortex_name, run_time=0.43))

        self.at("that initial root skips")
        self.play(FadeOut(nose_name), run_time=0.35)
        thalamus = Ellipse(width=0.66, height=0.39, color=GREY, stroke_width=3,
                           fill_opacity=0.64).move_to(p(5.45, 0.25))
        thal_name = label("thalamus", 5.14, 2.22, TEXT, 30)
        self.play(GrowFromCenter(thalamus), run_time=0.48)
        self.at("skips the thalamus")
        packets(self, [first, second], 2.32, count=3, radius=0.15,
                alongside=(FadeIn(thal_name),))
        self.play(FadeOut(thalamus, thal_name, bulb_name, cortex_name), run_time=0.51)
        self.finish()


class S12Handoff(SpokenScene):
    def construct(self):
        mouth = tongue_icon().set_height(1.8).move_to(p(-3.72, -1.55))
        nose, receptors, bulb, cortex, first, second = smell_world()
        target = brain()
        olfactory = VGroup(nose, receptors, bulb, cortex, first, second)
        flavor = label("flavor", 4.93, -2.70, PURPLE, 38)
        spot = Dot(p(4.71, -0.64), radius=0.35, color=PURPLE,
                   stroke_color=TEXT, stroke_width=4)
        self.add(olfactory, target, schematic())
        self.at("merged with taste")
        nose_small = nose_icon().set_height(1.99).move_to(p(-3.72, 1.52))
        self.play(ReplacementTransform(olfactory, nose_small), FadeIn(mouth), run_time=0.89)
        taste = outline((-2.47, -1.55), [
            ((-0.25, -1.50), (1.09, -0.86), (2.1, -0.59)),
            ((2.81, -0.40), (3.76, -0.62), (4.71, -0.64)),
        ], TEAL, 5)
        smell = outline((-2.74, 1.55), [
            ((-0.13, 1.33), (1.14, -0.56), (2.1, -0.59)),
            ((2.81, -0.40), (3.76, -0.62), (4.71, -0.64)),
        ], TEAL, 5)
        self.play(Create(taste), Create(smell), run_time=0.58)
        self.at("smell builds flavor")
        packets(self, [taste, smell], 1.94, count=4, radius=0.16, alongside=(FadeIn(spot, flavor),))

        self.at("across all four")
        world, icons, routes = split_world()
        other_icons = VGroup(*icons[:3])
        self.play(ReplacementTransform(nose_small, icons[3][1]),
                  ReplacementTransform(mouth, icons[3][0]), FadeIn(world[0], world[1], world[3], other_icons),
                  FadeOut(taste, smell, spot, flavor), run_time=1.23)
        self.remove(world[0], world[1], world[3], other_icons, icons[3][0], icons[3][1], target)
        self.add(world)
        self.at("specialized receptors turn")
        pass_wave(self, lambda phase: wave(-6.1, -1.82, 2.19, GOLD, 0.33, 3.2, phase),
                  1.32, turns=1.2)
        self.at("narrow physical and")
        sound = sound_field(-6.1, -1.84, 0.75, 0, cycles=3.4)
        pressure = block(1.30, 0.43, -4.07, -0.73, GREEN, fill=0.65)
        chemical = VGroup(*[bead(-5.16 + i * 0.55, -2.20 + 0.17 * (-1)**i, 0.15, PURPLE)
                            for i in range(4)])
        self.play(FadeIn(sound, pressure, chemical, shift=RIGHT * 0.42), run_time=0.85)
        self.at("slices into nerve")
        packets(self, routes, 2.81, count=5, radius=0.14,
                alongside=(FadeOut(sound, pressure, chemical),))

        self.at("next see how")
        eye = eye_icon().set_width(3.3).move_to(p(-3.06, 0)).fade(0.22)
        chart = Plot(box=(0.43, 6.01, -2.22, 2.10), xr=(0, 1), yr=(0, 1),
                     xlabel="flash strength", ylabel="detected", label_size=30, stroke=4)
        dusk = Rectangle(width=config.frame_width, height=config.frame_height, stroke_width=0,
                         fill_color="#2C3546", fill_opacity=1)
        dusk.set_z_index(-2)
        self.play(FadeOut(world), FadeIn(eye, dusk), run_time=0.63)
        self.play(FadeIn(chart), run_time=0.38)
        self.at("faint a flash")
        flash_color = "#6DE1CC"
        flash_route = Line(p(-6.1, 0.15), p(-3.50, 0.11))
        spark = Dot(radius=0.11, color=flash_color).move_to(flash_route.get_start())
        self.play(MoveAlongPath(spark, flash_route), run_time=1.17, rate_func=linear)
        halo = Circle(radius=0.34, color=flash_color, stroke_width=4).move_to(spark)
        self.play(FadeIn(halo, scale=0.35), run_time=0.29)
        self.at("after their eyes")
        self.play(FadeOut(spark, halo), dusk.animate.set_fill(BG), eye.animate.fade(0.28),
                  run_time=1.75)
        self.finish()


class S13End(EndCard):
    LINE = "Specialized receptors translate narrow slices of the world into nerve signals."
