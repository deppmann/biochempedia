"""Seeing and hearing, from the falling tray to the brain's comparisons.

Gold is light, cyan is sound and cochlear fluid, amber is nerve activity,
purple is the brain, grey is anatomy, and blue is the tray. Rods are silver.
The three cone types have blue, green and red stripes on gold bodies.
"""
from bp_parts import *


CYAN = BLUE
TRAY_BLUE = "#478EFF"
AMBER = "#FFB45A"
PURPLE = "#A888E0"
SILVER = "#C0CBDC"
SKULL = "#4A5669"
TISSUE = "#333E52"
BRAIN_FILL = "#6C519B"
IRIS = "#3FB8AD"
QUESTION = "One cone alone: enough for color?"


def point(x, y):
    return np.array([x, y, 0.0])


def path(points, color, width=3):
    return VMobject().set_points_smoothly([point(*p) for p in points]).set_stroke(color, width)


def silhouette(points, fill, stroke, width=2):
    shape = path([*points, points[0]], stroke, width)
    return shape.set_fill(fill, 1)


def label(text, x, y, color=TEXT, size=32):
    return T(text, size, color).move_to(point(x, y))


def tag(text, x, y, color=TEXT, size=30):
    return boxed_label(text, color, size=size).move_to(point(x, y))


def ink_shape(width, height, x, y, fill, stroke=None, radius=0.16):
    return RoundedRectangle(
        corner_radius=min(radius, height / 2, width / 2),
        width=width, height=height, fill_color=fill, fill_opacity=1,
        stroke_color=stroke or fill, stroke_width=2 if stroke else 0,
    ).move_to(point(x, y))


def tray(x, y, scale=1):
    """The clipped corner and square compartment make both reversals visible."""
    rim = Polygon(point(-1.04, -0.57), point(1.04, -0.57), point(1.04, 0.21),
                  point(0.70, 0.57), point(-1.04, 0.57), color="#A9D0FF",
                  stroke_width=3, fill_color=TRAY_BLUE, fill_opacity=1)
    long_well = ink_shape(1.12, 0.7, -0.31, -0.015, "#3265B9", radius=0.12)
    small_well = ink_shape(0.46, 0.39, 0.59, -0.13, "#244D9A", radius=0.09)
    shine = Line(point(-0.79, 0.40), point(0.35, 0.40), color="#BEDCFF", stroke_width=3)
    return VGroup(rim, long_well, small_well, shine).scale(scale).move_to(point(x, y))


def brain(x, y, scale=1):
    lobes = silhouette(
        [(-0.99, -0.75), (-1.48, -0.24), (-1.43, 0.47), (-1.03, 0.99),
         (-0.51, 1.10), (0, 0.98), (0.51, 1.10), (1.03, 0.99),
         (1.43, 0.47), (1.48, -0.24), (0.99, -0.75), (0, -0.91)],
        BRAIN_FILL, PURPLE, 3.2,
    )
    folds = VGroup()
    for side in (-1, 1):
        for coordinates in (
            [(0.32, 0.91), (0.71, 0.66), (1.03, 0.71), (1.26, 0.57)],
            [(0.41, 0.42), (0.76, 0.49), (1.04, 0.25), (1.37, 0.12)],
            [(0.49, -0.43), (0.78, -0.23), (1.13, -0.29), (1.34, -0.42)],
            [(0.50, -0.74), (0.87, -0.59), (1.00, -0.43)],
        ):
            folds.add(path([(side * x0, y0) for x0, y0 in coordinates], "#8768B6", 2.6))
    return VGroup(lobes, folds).scale(scale).move_to(point(x, y))


HEAD_X = 0.8
HEAD_Y = -0.18
EYE_POS = ((-0.92, 1.77), (0.92, 1.77))
EAR_POS = ((-2.32, -0.20), (2.32, -0.20))


def head(x=HEAD_X, y=HEAD_Y, scale=1):
    """Top view with the eyes toward the top of frame."""
    skull = silhouette(
        [(0, 2.70), (0.28, 2.44), (1.30, 2.23), (1.98, 1.44),
         (2.22, 0.25), (2.12, -0.98), (1.43, -2.07), (0, -2.50),
         (-1.43, -2.07), (-2.12, -0.98), (-2.22, 0.25), (-1.98, 1.44),
         (-1.30, 2.23), (-0.28, 2.44)],
        SKULL, GREY, 2.5,
    )
    cavity = Ellipse(width=3.83, height=4.17, stroke_width=2, stroke_color="#65728A",
                     fill_color=BG, fill_opacity=1).shift(DOWN * 0.23)
    cortex = brain(0, -0.41, 1.19)

    ears = VGroup()
    for ex, ey in EAR_POS:
        ear = Ellipse(width=0.68, height=1.14, color=GREY, stroke_width=2.3,
                      fill_color=TISSUE, fill_opacity=1).move_to(point(ex, ey))
        inner = Arc(radius=0.25, start_angle=-PI / 2, angle=PI * 1.2,
                    arc_center=point(ex, ey), color=CYAN, stroke_width=4)
        ears.add(VGroup(ear, inner))
    eyes = VGroup()
    for ex, ey in EYE_POS:
        white = Ellipse(width=0.73, height=0.49, color=SILVER, stroke_width=2,
                        fill_color="#C5CFDE", fill_opacity=1).move_to(point(ex, ey))
        iris = Circle(radius=0.17, color=IRIS, fill_opacity=1, stroke_width=0).move_to(point(ex, ey + 0.04))
        pupil = Dot(point(ex, ey + 0.08), radius=0.083, color=BG)
        eyes.add(VGroup(white, iris, pupil))
    picture = VGroup(ears, skull, cavity, cortex, eyes)
    picture.scale(scale, about_point=ORIGIN).shift(point(x, y))
    picture.skull, picture.cortex, picture.eyes, picture.ears = skull, cortex, eyes, ears
    return picture


def sine_wave(x0, x1, y, cycles, color, amplitude=0.28, phase=0, width=4, envelope=None):
    """Schematic sinusoid with a prescribed envelope, if supplied."""
    t = np.linspace(0, 1, 145)
    a = amplitude if envelope is None else amplitude * envelope(t)
    coords = np.column_stack((x0 + t * (x1 - x0), y + a * np.cos(TAU * cycles * t + phase), t * 0))
    return VMobject().set_points_as_corners(coords).set_stroke(color, width)


def wave_motion(tracker, x0, x1, y, cycles, color, amplitude, width=4, envelope=None):
    return always_redraw(lambda: sine_wave(x0, x1, y, cycles, color, amplitude,
                                           -TAU * tracker.get_value(), width, envelope))


def route(points, color=AMBER, width=4):
    return path(points, color, width)


def packets(scene, paths, seconds, color=None, count=3, fronts=False, add_paths=False, spread=0.54):
    """Send finite trains along the paths, ending at the sensor or brain."""
    progress = ValueTracker(0)
    moving = VGroup()

    def packet(track, delay):
        hue = color or track.get_stroke_color()
        obj = (Arc(radius=0.36, angle=1.92, start_angle=-0.96, color=hue, stroke_width=7)
               if fronts else Dot(radius=0.12, color=hue))

        def update(mob):
            raw = progress.get_value() - delay
            t = float(np.clip(raw, 0, 1))
            center = track.point_from_proportion(t)
            opacity = min(1, max(0, min(raw, 1 - raw) / 0.12))
            if fronts:
                before = track.point_from_proportion(max(0, t - 0.012))
                after = track.point_from_proportion(min(1, t + 0.012))
                dx, dy, _ = after - before
                radius = spread * (0.57 + 0.43 * np.sin(PI * t))
                mob.become(Arc(radius=radius, angle=1.92, start_angle=np.arctan2(dy, dx) - 0.96,
                               arc_center=center, color=hue, stroke_width=8, stroke_opacity=opacity))
            else:
                mob.move_to(center)
                mob.set_opacity(opacity)

        obj.add_updater(update, call_updater=True)
        return obj

    if add_paths:
        scene.add(*paths)
    for track in paths:
        moving.add(*(packet(track, 0.18 * i) for i in range(count)))
    scene.add(moving)
    scene.play(progress.animate.set_value(1 + 0.18 * (count - 1)), run_time=seconds, rate_func=linear)
    scene.remove(moving)


def light_paths(x=HEAD_X, y=HEAD_Y, source_y=0.05):
    return [
        route([(-4.60, source_y + 0.34), (-3.20, 2.30), (x - 1.34, 2.25),
               (x - 0.92, y + 1.96)], GOLD),
        route([(-4.55, source_y + 0.35), (-3.03, 2.53), (x + 0.92, 2.74),
               (x + 0.92, y + 1.96)], GOLD),
    ]


def sound_paths(x=HEAD_X, y=HEAD_Y, source_y=0.05):
    return [
        route([(-4.3, source_y), (-3.03, -0.30), (x - 2.60, y - 0.20)], CYAN),
        route([(-4.45, source_y - 0.30), (-2.76, -2.68), (x + 0.35, -2.88),
               (x + 2.91, -1.20), (x + 2.68, y - 0.20)], CYAN),
    ]


def optic_paths(x=HEAD_X, y=HEAD_Y):
    return [route([(x + sign * 0.92, y + 1.59), (x + sign * 0.82, y + 1.17),
                   (x + sign * 0.52, y + 0.88)], AMBER, 3)
            for sign in (-1, 1)]


def ear_paths(x=HEAD_X, y=HEAD_Y):
    return [route([(x + sign * 2.20, y - 0.20), (x + sign * 1.94, y - 0.35),
                   (x + sign * 1.55, y - 0.61)], AMBER, 3)
            for sign in (-1, 1)]


class S00Hook(SpokenScene):
    def construct(self):
        viewer = head()
        lunch = tray(-4.81, 2.00, 0.94).rotate(0.18)
        puzzle = label("?", HEAD_X, -0.51, size=76)
        self.add(viewer, lunch, scope_tag())
        self.at("How does your")
        self.play(lunch.animate.move_to(point(-4.81, 1.23)).rotate(-0.32),
                  GrowFromCenter(puzzle), run_time=1.5)
        self.at("A friend drops")
        self.play(lunch.animate.move_to(point(-4.81, 0.05)).rotate(0.14),
                  run_time=1.3, rate_func=rate_functions.ease_in_quad)
        packets(self, light_paths(), 2.0, GOLD, fronts=True)
        self.at("Instantly you spot")
        packets(self, sound_paths(), 1.34, CYAN, fronts=True)
        self.at("its color and direction")
        self.play(lunch[0].animate.set_fill("#76AAFF"), run_time=0.68)
        self.play(lunch[0].animate.set_fill(TRAY_BLUE), run_time=0.56)
        self.at("Yet your brain")
        self.play(viewer.skull.animate.set_stroke(SILVER, width=4).set_fill("#657187"),
                  viewer.cortex[0].animate.set_fill("#57447D"), run_time=1.4)
        self.play(viewer.skull.animate.set_stroke(GREY, width=2.5).set_fill(SKULL),
                  viewer.cortex[0].animate.set_fill(BRAIN_FILL), run_time=1.12)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Sensors Catch Waves, Brains Compare"
    LESSON = "Seeing and Hearing: Sensors vs. Brains"

    def construct(self):
        viewer = head()
        lunch = tray(-4.81, 0.05, 0.94)
        title = T(self.TITLE, 47, font=TITLE_FONT).move_to(point(-0.42, 3.43))
        fit(title, max_w=11.2)
        self.add(viewer, lunch, scope_tag(), title)
        # The wavefronts from the tray keep traveling during the two-second title.
        packets(self, [*light_paths(), *sound_paths()], 2.0, count=2, fronts=True, spread=0.34)


class S02NarrowSlices(SpokenScene):
    def construct(self):
        viewer, lunch = head(), tray(-4.81, 0.05, 0.94)
        scope = scope_tag()
        self.add(viewer, lunch, scope)
        self.at("Light waves carry")
        phase = ValueTracker(0.5)
        band = ink_shape(7.37, 4.68, -2.52, 0.02, "#282A30", radius=0.34)
        wave = wave_motion(phase, -5.86, 0.71, 0.6, 2.5, GOLD, 0.84, width=6)
        # A shift of half a cycle puts peaks at x = -4.546 and -1.918.
        self.play(viewer.animate.shift(RIGHT * 3.12), FadeOut(lunch), FadeIn(band),
                  FadeIn(wave), phase.animate.set_value(1.5), run_time=2.35, rate_func=linear)
        self.at("A wavelength is")
        interval = ink_shape(2.628, 2.40, -3.232, 0.63, "#42382B", radius=0.14)
        interval.set_z_index(1)
        wave.set_z_index(2)
        bracket = VGroup(
            Line(point(-4.546, 1.74), point(-1.918, 1.74), color=GOLD, stroke_width=3),
            *[Line(point(x, 1.55), point(x, 1.93), color=GOLD, stroke_width=3)
              for x in (-4.546, -1.918)],
        )
        bracket.set_z_index(3)
        self.play(Create(bracket), FadeIn(interval), run_time=0.65)
        name = label("wavelength", -3.23, 2.65, GOLD)
        self.play(FadeIn(name), run_time=0.43)
        self.at("measured in nanometers")
        unit = label("1 nm = 1 billionth m", -2.53, -1.30, size=32)
        shift = RIGHT * (0.31 * (0.71 - -5.86) / 2.5)
        self.play(phase.animate.set_value(1.81), interval.animate.shift(shift),
                  bracket.animate.shift(shift), FadeIn(unit), run_time=1.52)
        self.at("billionths of a meter")
        self.play(unit.animate.set_color(GOLD), run_time=0.74)
        self.at("Human eyes detect")
        self.play(FadeOut(bracket), FadeOut(interval), FadeOut(name),
                  FadeOut(unit), FadeOut(wave), run_time=0.52)
        visible = ink_shape(1.80, 4.20, -2.49, 0.02, "#634F27", GOLD, radius=0.14)
        range_wave = sine_wave(-3.27, -1.70, 0.6, 3.1, GOLD, 0.59).set_z_index(2)
        self.play(GrowFromCenter(visible), Create(range_wave), run_time=1.43)
        self.at("380 to 740")
        window = label("about 380 to 740 nm", -2.52, 2.85, GOLD, 34)
        self.play(FadeIn(window), visible.animate.set_fill("#785D28"), run_time=1.9)
        packets(self, [route([(-2.15, 0.85), (-0.80, 1.60), (0.83, 2.65),
                              (2.32, 2.67), (2.83, 2.40), (3.0, 1.79)], GOLD)],
                1.0, GOLD, fronts=True)
        self.at("Radio waves and")
        radio = label("radio", -4.76, -1.49, SILVER)
        uv = label("ultraviolet", -0.47, -1.49, SILVER)
        unseen = VGroup(sine_wave(-5.9, -3.49, 0.6, 0.82, GREY, 0.60),
                        sine_wave(-1.52, 0.69, 0.6, 5.4, GREY, 0.34))
        self.play(Create(unseen), run_time=0.69)
        self.play(FadeIn(radio), FadeIn(uv), run_time=0.41)
        packets(self, [route([(-2.2, -2.15), (0.86, -3.05), (3.84, -2.96),
                              (6.23, -2.86)], GREY),
                       route([(-1.39, 1.22), (0.94, 2.72), (4.28, 3.00),
                              (6.23, 2.75)], GREY)], 2.02, GREY, count=2, fronts=True)
        self.finish()


def iris_ring(gap, color=IRIS):
    top = silhouette([(-1.73, 1.81), (-1.39, 1.55), (-1.22, gap + 0.12),
                      (-1.46, gap), (-1.77, gap + 0.09), (-1.94, 1.23)], color, color, 1.7)
    bottom = top.copy().flip(axis=RIGHT, about_point=ORIGIN)
    return VGroup(top, bottom)


def eye_cutaway():
    wall = silhouette(
        [(-2.53, 0), (-1.06, 2.34), (1.55, 2.58), (3.67, 1.60),
         (4.54, 0), (3.67, -1.60), (1.55, -2.58), (-1.06, -2.34)],
        "#52627B", SILVER, 3,
    )
    chamber = silhouette(
        [(-2.34, 0), (-1.01, 2.13), (1.52, 2.34), (3.38, 1.46),
         (4.17, 0), (3.38, -1.46), (1.52, -2.34), (-1.01, -2.13)],
        "#222D43", "#70839B", 2,
    )
    front = path([(-1.57, -1.66), (-2.27, -0.90), (-2.53, 0),
                  (-2.27, 0.90), (-1.57, 1.66)], "#B8D9E9", 4.7)
    retina = path([(2.36, 2.13), (3.61, 1.39), (4.05, 0.57), (4.17, 0),
                   (4.05, -0.57), (3.61, -1.39), (2.36, -2.13)], "#F2A986", 8)
    lens = Ellipse(width=0.76, height=3.17, stroke_color="#A5D7E5", stroke_width=3,
                   fill_color="#4F7D91", fill_opacity=1).move_to(point(-0.42, 0))
    iris = iris_ring(0.38)
    diagram = VGroup(wall, chamber, front, retina, iris, lens)
    diagram.iris, diagram.lens, diagram.retina = iris, lens, retina
    return diagram


def eye_rays(projected=False):
    ends = [(3.83, -0.39), (3.97, 0.36)] if projected else [(-0.72, 0.37), (-0.72, -0.37)]
    rays = VGroup()
    for sign, end in zip((1, -1), ends):
        points = [(-4.20, sign * 0.49), (-2.53, sign * 0.27), (-1.43, sign * 0.16)]
        if projected:
            points.extend([(-0.42, sign * 0.38), (0.23, sign * 0.26)])
        points.append(end)
        ray = VMobject().set_points_as_corners([point(*p) for p in points]).set_stroke(GOLD, 4.5)
        rays.add(ray)
    return rays


def tray_projection():
    return tray(3.66, -0.01, 0.55).rotate(PI).set_opacity(0.9)


def light_through_pupil(half_width):
    return Polygon(point(-2.30, 0.62), point(-1.49, half_width), point(-0.80, half_width),
                   point(-0.80, -half_width), point(-1.49, -half_width), point(-2.30, -0.62),
                   fill_color=GOLD, fill_opacity=0.54, stroke_width=0)


class S03EyePathway(SpokenScene):
    def construct(self):
        viewer, eye = head(x=3.92), eye_cutaway()
        icon = tray(-5.14, 0, 0.93)
        self.add(viewer, scope_tag())
        self.at("Light enters through")
        self.play(FadeOut(viewer), GrowFromPoint(eye, point(3.0, 1.59)), FadeIn(icon), run_time=0.82)
        near = eye_rays()
        self.play(Create(near), run_time=0.65)
        pupil = label("pupil", -3.28, -1.99)
        pupil_leader = Line(point(-2.99, -1.73), point(-1.79, -0.22), color=GREY, stroke_width=2)
        self.play(FadeIn(pupil), Create(pupil_leader), run_time=0.48)
        self.at("A colored ring")
        self.play(eye.iris.animate.set_fill("#58C9B8"), FadeOut(pupil_leader), run_time=0.57)
        iris = label("iris", -1.58, 2.61, "#8BE6D6")
        self.at("the iris")
        self.play(FadeIn(iris), run_time=0.43)
        self.at("widens or narrows")
        beam = light_through_pupil(0.29)
        self.add(beam)
        self.bring_to_front(near)
        self.play(Transform(eye.iris, iris_ring(0.86, "#9CEBD8")),
                  Transform(beam, light_through_pupil(0.67)), run_time=0.77)
        self.play(Transform(eye.iris, iris_ring(0.14, "#83D9CF")),
                  Transform(beam, light_through_pupil(0.095)), run_time=0.71)
        self.play(Transform(eye.iris, iris_ring(0.38)), FadeOut(beam), run_time=0.62)
        self.at("Your lens helps")
        lens_name = label("lens", -0.05, 2.97)
        retina_name = label("retina", 3.81, 2.40, "#FFC5A6")
        focus = eye_rays(projected=True)
        self.play(eye.lens.animate.stretch(1.32, 0).set_fill("#76A9B9"), FadeOut(near),
                  FadeIn(lens_name), run_time=0.73)
        self.play(Create(focus), run_time=1.36)
        self.at("light sensitive back")
        self.play(FadeIn(retina_name), eye.retina.animate.set_stroke("#FFC5A6", 14), run_time=0.82)
        projection = tray_projection()
        self.at("The pattern lands")
        self.play(TransformFromCopy(icon, projection, path_arc=-0.3), run_time=0.84)
        self.at("left right reversed")
        enlarged = tray(5.44, -1.94, 1.04).rotate(PI)
        guide = Line(point(4.22, -0.35), point(5.17, -1.26), color=GREY, stroke_width=2)
        self.play(TransformFromCopy(projection, enlarged), Create(guide), run_time=0.89)
        self.at("still raw light")
        raw = label("raw light", 5.44, -2.94, GOLD, 29)
        self.play(FadeIn(raw), run_time=0.58)
        self.finish()


def rod(x, y, height=2.25, width=0.32):
    stem = ink_shape(width * 0.62, height * 0.58, x, y - height * 0.20, "#818FA8", radius=width * 0.28)
    tip = ink_shape(width, height * 0.55, x, y + height * 0.225, SILVER, radius=width * 0.39)
    rings = VGroup(*(Line(point(x - width * 0.33, y + height * q),
                          point(x + width * 0.33, y + height * q),
                          stroke_width=1.5, color="#8998B2") for q in (0.16, 0.23, 0.30, 0.37)))
    return VGroup(stem, tip, rings)


CONE_COLORS = (CYAN, GREEN, RED)


def cone(x, y, height=2.0, width=0.68, color=GREEN):
    p = lambda u, v: point(x + width * u, y + height * v)
    body = Polygon(p(-0.50, -0.23), p(-0.19, 0.50), p(0.19, 0.50),
                   p(0.50, -0.23), p(0.15, -0.34), p(0.12, -0.50),
                   p(-0.12, -0.50), p(-0.15, -0.34), fill_color="#967333",
                   fill_opacity=1, stroke_color=GOLD, stroke_width=3)
    stripe = Polygon(p(-0.35, -0.08), p(-0.18, 0.45), p(0.18, 0.45),
                     p(0.35, -0.08), fill_color=color, fill_opacity=1, stroke_width=0)
    rings = VGroup(*(Line(p(-0.14, a), p(0.14, a), color=BG, stroke_width=2).set_opacity(0.55)
                     for a in (0.09, 0.23, 0.37)))
    return VGroup(body, stripe, rings)


def retina_patch():
    bed = silhouette(
        [(-5.99, -0.78), (-3.92, -1.18), (-0.12, -0.75), (-0.22, -1.55),
         (-2.71, -2.04), (-5.72, -1.65)], "#6C4758", "#DC9A87", 3)
    rods = VGroup(*(rod(x, 0.04 + i * 0.03, 2.72 - i * 0.08, 0.37)
                    for i, x in enumerate((-5.47, -4.82, -4.17))))
    cones = VGroup(*(cone(x, -0.04, 2.27, 0.62, color)
                     for x, color in zip((-3.36, -2.30, -1.24), CONE_COLORS)))
    return bed, rods, cones


class S04RodsAndCones(SpokenScene):
    def construct(self):
        tissue, rods, cones = retina_patch()
        scope = scope_tag()
        receiver = brain(3.61, -0.42, 1.55)
        eye = eye_cutaway()
        self.add(eye, scope)
        self.at("Rods are cells")
        self.play(FadeOut(eye), GrowFromPoint(tissue, point(4.14, 0)),
                  LaggedStart(*(GrowFromEdge(cell, DOWN) for cell in rods), lag_ratio=0.19),
                  run_time=1.25)
        rods_lab = label("rods", -4.90, 2.24, SILVER)
        self.at("sense dim light")
        self.play(FadeIn(rods_lab), rods.animate.set_stroke(opacity=0.84), run_time=0.83)
        self.at("Three types of cone")
        self.play(LaggedStart(*(GrowFromEdge(cell, DOWN) for cell in cones), lag_ratio=0.22),
                  run_time=1.22)
        self.at("sense bright light")
        cones_lab = label("cones", -2.28, 2.24, GOLD)
        self.play(FadeIn(cones_lab), run_time=0.57)
        self.at("Signals leave along")
        fibers = [
            route([(-5.35, -1.42), (-3.52, -1.63), (-1.30, -1.36), (1.76, -0.76)], AMBER, 2.4),
            route([(-4.92, -1.55), (-3.52, -1.74), (-1.30, -1.50), (1.76, -0.90)], AMBER, 2.4),
            route([(-4.22, -1.63), (-3.12, -1.82), (-1.30, -1.63), (1.76, -1.01)], AMBER, 2.4),
        ]
        nerve = label("optic nerve", 0.06, -2.53, AMBER)
        self.play(FadeIn(receiver), tissue.animate.set_fill("#8F5865"),
                  LaggedStart(*(Create(f) for f in fibers), lag_ratio=0.20),
                  run_time=1.16)
        self.play(FadeIn(nerve), run_time=0.37)
        packets(self, fibers, 1.11, AMBER, count=2)
        self.at("One retina averages")
        self.play(tissue.animate.set_stroke("#FFC5A6", 4).set_fill("#6C4758"), run_time=0.85)
        self.at("92 million rods")
        rod_total = M("92 million", 33, SILVER).move_to(point(3.71, 2.77))
        self.play(FadeIn(rod_total), *[r[1].animate.set_fill("#EBF1F9") for r in rods], run_time=0.66)
        self.at("4 .6 million")
        cone_total = M("4.6 million", 33, GOLD).move_to(point(3.71, 2.13))
        self.play(FadeIn(cone_total), *[c[0].animate.set_fill("#C69747") for c in cones], run_time=0.67)
        self.at("Divide 92 by")
        equation = M("92 million ÷ 4.6 million", 31).move_to(point(0, 2.82))
        self.play(FadeOut(rod_total), FadeOut(cone_total), run_time=0.32)
        self.play(FadeIn(equation), run_time=0.68)
        self.at("about 20 rods", lead=0.48)
        ratio = 92 / 4.6
        result = M(f"≈ {ratio:.0f}", 34, AMBER).next_to(equation, RIGHT, buff=0.23)
        equation_target = equation.copy()
        VGroup(equation_target, result).move_to(point(0, 2.82))
        tally = VGroup(*(rod(0, 0, 1.00, 0.27) for _ in range(round(ratio)))).arrange_in_grid(
            4, 5, buff=(0.28, 0.10)
        ).move_to(point(-1.26, -0.02))
        one = cone(2.28, -0.02, 2.94, 0.96, GOLD)
        ratio_label = label("about 20 to 1", 0, -2.77, GOLD, 36)
        self.play(FadeOut(VGroup(rods_lab, cones_lab, nerve, receiver, *fibers, tissue, rods, cones)), run_time=0.12)
        self.add(tally, one)
        self.play(Transform(equation, equation_target), FadeIn(result), FadeIn(ratio_label), run_time=0.36)
        self.finish()


def wavelength_band(x0=-0.15, x1=5.55, y=1.77):
    palette = ("#5557A8", "#3877BB", "#479AAF", "#6FA965", "#C2AD58", "#B77C4B", "#AB5757")
    pieces = VGroup()
    for i, color in enumerate(palette):
        width = (x1 - x0) / len(palette)
        pieces.add(Rectangle(width=width, height=0.28, fill_color=color, fill_opacity=1,
                             stroke_width=0).move_to(point(x0 + width * (i + 0.5), y)))
    return pieces


def response_bar(x, y, height=2.3, value=0.5, width=0.49):
    frame = ink_shape(width, height, x, y, "#2A3445", "#8594AF", radius=0.11)
    inner_h = height - 0.15

    def fill(fraction):
        h = max(0.02, inner_h * fraction)
        return ink_shape(width - 0.13, h, x, y - inner_h / 2 + h / 2, AMBER, radius=0.066)

    return frame, fill(value), fill(0)


def prediction(value=0.5):
    cell = cone(-3.92, -0.19, 4.85, 1.76)
    cell_name = label("green cone", -3.92, -3.01, GREEN, 33)
    bar, fill, empty = response_bar(-1.62, -0.35, 2.55, value)
    receiver = brain(2.63, -0.53, 1.38)
    wire = route([(-3.92, -2.50), (-2.54, -2.21), (-0.60, -1.37), (0.75, -1.09)], AMBER, 3.7)
    band = wavelength_band()
    card = question_card(QUESTION, ["yes", "no"], y=3.25, size=38, chip_size=31,
                         chips_at=point(5.60, -0.49), max_w=10.3)
    card.question.set_x(-0.22)
    return cell, cell_name, bar, fill, empty, receiver, wire, band, card


def cone_comparison():
    cells = VGroup(*(cone(x, 0.36, 3.35, 0.95, color)
                     for x, color in zip((-5.04, -3.02, -1.00), CONE_COLORS)))
    receiver = brain(3.69, -0.14, 1.49)
    wires = [
        route([(x, -1.28), (x + 0.45, -2.21 + i * 0.16),
               (0.65, -2.26 + i * 0.37), (1.60, -0.75 + i * 0.27)], AMBER, 3)
        for i, x in enumerate((-5.04, -3.02, -1.00))
    ]
    bars = [response_bar(x, 0.27, 2.25, value, width=0.39)
            for x, value in zip((-4.22, -2.20, -0.18), (0.84, 0.58, 0.23))]
    return cells, receiver, wires, bars


class S05PredictCone(SpokenScene):
    def construct(self):
        cells, _, _, _ = cone_comparison()
        cell, name, gauge, fill, empty, receiver, wire, band, card = prediction()
        scope = scope_tag()
        self.add(cells, scope)
        self.at("The three cone types")
        ranges = VGroup()
        for i, (left, right, color) in enumerate(zip((-0.12, 0.55, 1.35),
                                                       (3.45, 4.35, 5.40), CONE_COLORS)):
            ranges.add(ink_shape(right - left, 0.32, (left + right) / 2, 1.25 - 0.63 * i,
                                 color, radius=0.12))
        self.play(FadeIn(band), LaggedStart(*(GrowFromEdge(r, LEFT) for r in ranges), lag_ratio=0.22),
                  run_time=1.9)
        self.at("the same wavelengths")
        shared = ink_shape(2.10, 1.83, 2.40, 0.62, "#51452C", radius=0.13)
        ranges.set_z_index(1)
        overlap = RoundedRectangle(width=shared.width, height=shared.height, corner_radius=0.13,
                                   color=GOLD, stroke_width=3).move_to(shared)
        overlap.set_z_index(2)
        self.play(FadeIn(shared), Create(overlap), run_time=0.84)
        self.at("Each also responds")
        glow = sine_wave(1.13, 3.01, -1.51, 4, GOLD, 0.16)
        self.play(Create(glow), run_time=0.63)
        self.at("responds to brightness")
        self.play(Transform(glow, sine_wave(1.13, 3.01, -1.51, 4, GOLD, 0.49, width=6)), run_time=1.28)
        self.at("Suppose just one")
        self.play(FadeOut(VGroup(cells[0], cells[2], shared, ranges, overlap, glow)),
                  ReplacementTransform(cells[1], cell), FadeIn(receiver), run_time=1.02)
        self.play(FadeIn(name), FadeIn(gauge), Create(wire), run_time=0.51)
        self.add(empty)
        self.play(ReplacementTransform(empty, fill), run_time=0.65)
        packets(self, [wire], 0.99, AMBER, count=2)
        self.at("Can your brain tell")
        self.play(FadeIn(card.question), receiver[0].animate.set_fill("#36294B"), run_time=0.91)
        self.play(LaggedStart(*(FadeIn(option) for option in card.chips), lag_ratio=0.35), run_time=0.79)
        self.at("cone alone", lead=0)
        self.play(receiver[0].animate.set_fill(BRAIN_FILL), run_time=1.48,
                  rate_func=rate_functions.ease_in_cubic)
        self.finish()


class S06PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        cell, name, gauge, fill, _, receiver, wire, band, card = prediction()
        self.add(cell, name, gauge, fill, receiver, wire, band, card, scope_tag())
        self.wait(4.5)


def two_views():
    panel = TwoPanel("left eye", "right eye", colors=(GOLD, GOLD), top=2.76, bottom=-2.30, size=34)
    pictures = VGroup()
    for side, offset in (("left", -0.48), ("right", 0.48)):
        backdrop = ink_shape(5.18, 3.29, 0, 0, "#252F43", radius=0.20)
        behind = ink_shape(2.18, 1.85, 0, 0.16, "#3F4F69", radius=0.18)
        lunch = tray(offset, -0.30, 1.38)
        picture = VGroup(backdrop, behind, lunch)
        panel.put(picture, side)
        pictures.add(picture)
    return panel, pictures


class S07RevealAndGuidingIdea(SpokenScene):
    def construct(self):
        cell, name, gauge, fill, empty, receiver, wire, band, card = prediction()
        scope = scope_tag()
        self.add(cell, name, gauge, fill, receiver, wire, band, card, scope)
        # The supplied transcript transcribes the first spoken answer as "Now".
        self.at("Now")
        no = card.chips[1]
        receiver[0].set_fill("#423454")
        self.play(no[0].animate.set_stroke(AMBER, 4).set_fill(AMBER, 0.24),
                  no[1].animate.set_color(AMBER), run_time=0.31)
        self.wait(1.60)
        self.play(FadeOut(card), run_time=0.20)
        self.at("dim light at")
        first = sine_wave(0.13, 5.33, 2.51, 4.2, GOLD, 0.19, width=4)
        dim = label("dim · best wavelength", 2.70, 3.23, GOLD, 30)
        self.play(Create(first), Transform(fill, empty), run_time=0.90)
        self.play(FadeIn(dim), run_time=0.42)
        self.at("makes the same signal")
        half = response_bar(-1.62, -0.35, 2.55)[1]
        self.play(Transform(fill, half), run_time=0.77)
        packets(self, [wire], 0.92, AMBER, count=2)
        self.at("brighter light at another")
        second = sine_wave(0.13, 5.33, 2.48, 5.45, GOLD, 0.35, width=5)
        bright = label("brighter · different wavelength", 2.43, 3.27, GOLD, 28)
        self.play(swap(dim, bright), Transform(first, second), Transform(fill, empty), run_time=0.78)
        self.play(Transform(fill, half), run_time=0.64)
        packets(self, [wire], 0.86, AMBER, count=2)
        self.at("Eyes sit apart")
        panel, views = two_views()
        self.remove(cell, name, gauge, fill, receiver, wire, band, first, bright)
        self.add(panel)
        self.at("different views")
        self.play(LaggedStart(*(FadeIn(v) for v in views), lag_ratio=0.27), run_time=0.95)
        self.at("Your brain compares cones", lead=0.30)
        cells, receiver, wires, bars = cone_comparison()
        comparison = VGroup(cells, receiver, *wires, *(bar for bar, _, _ in bars))
        self.remove(panel, *views)
        self.add(comparison)
        self.play(LaggedStart(*(GrowFromEdge(fill, DOWN) for _, fill, _ in bars), lag_ratio=0.20),
                  run_time=0.52)
        packets(self, wires, 0.64, AMBER, count=1)
        swatch = tray(3.73, 2.52, 0.68)
        self.play(FadeIn(swatch), run_time=0.30)
        self.at("for depth", lead=0.17)
        # Spread the two flat views outside the head and keep the tray's depth cue separate.
        viewer = head()
        left_view, right_view = views[0].copy().scale(0.46), views[1].copy().scale(0.46)
        left_view.move_to(point(-4.68, 1.36))
        right_view.move_to(point(5.13, 1.36))
        self.remove(comparison, *(fill for _, fill, _ in bars), swatch)
        self.add(viewer)
        depth = tag("depth", 4.90, -1.89, PURPLE)
        depth_tray = tray(4.90, -0.78, 0.65).rotate(-0.19)
        self.play(FadeIn(left_view), FadeIn(right_view), FadeIn(depth_tray), run_time=0.38)
        self.play(FadeIn(depth), run_time=0.30)
        self.at("compares signals from")
        lunch = tray(-4.81, 0.05, 0.94)
        self.play(FadeOut(VGroup(left_view, right_view, depth, depth_tray)), FadeIn(lunch), run_time=0.65)
        packets(self, [*light_paths(), *sound_paths()], 2.44, count=3, fronts=True)
        packets(self, [*optic_paths(), *ear_paths()], 0.91, AMBER, count=2, add_paths=True)
        self.finish()


def spiral_points(turns=2.00, n=140):
    t = np.linspace(0, 1, n)
    angle = PI + TAU * turns * t
    radius = 1.88 * (1 - t) + 0.13
    return np.column_stack((3.22 + radius * np.cos(angle), -0.17 + radius * np.sin(angle), t * 0))


def cochlea():
    coords = spiral_points()
    tube = VMobject().set_points_as_corners(coords)
    outer = tube.copy().set_stroke("#305C75", 29)
    middle = tube.copy().set_stroke("#43839E", 20)
    core = tube.copy().set_stroke(CYAN, 4)
    g = VGroup(outer, middle, core)
    g.centerline = core
    return g


def ear_cutaway():
    pinna = silhouette(
        [(-5.62, -0.60), (-5.98, 0.41), (-5.96, 1.63), (-5.29, 2.39),
         (-4.31, 2.23), (-3.79, 1.48), (-3.98, 0.66), (-3.61, 0.24),
         (-3.93, -0.28), (-4.16, -1.07), (-4.87, -1.46), (-5.39, -1.16)],
        "#73556B", "#CE9FAB", 3,
    )
    inner = path([(-5.52, -0.53), (-5.63, 0.84), (-5.15, 1.75),
                  (-4.54, 1.38), (-4.72, 0.78), (-4.36, 0.28)], "#BF8EA7", 6)
    space = silhouette(
        [(-1.85, -0.97), (-2.17, 0.91), (-1.32, 1.86), (0.13, 1.98),
         (1.30, 1.60), (1.95, 0.36), (1.18, -0.87), (0.18, -1.19)],
        "#3B4660", "#657B91", 2.7,
    )
    canal = silhouette(
        [(-4.92, 0.45), (-3.81, 0.73), (-2.84, 0.54), (-1.99, 0.45),
         (-1.91, -0.34), (-3.00, -0.26), (-3.98, -0.13), (-4.78, -0.28)],
        "#393E59", "#B589A4", 3.1,
    )
    tube = cochlea()
    membrane = path([(-1.94, 0.73), (-1.88, 0.26), (-1.75, -0.24), (-1.61, -0.56)], "#E4B4C6", 7)
    bones = VGroup(
        ink_shape(0.64, 0.37, -1.29, 0.45, "#C4CFE1", radius=0.09).rotate(0.60),
        ink_shape(0.66, 0.35, -0.73, 0.59, "#ADBBD3", radius=0.08).rotate(-0.60),
        ink_shape(0.66, 0.32, -0.21, 0.24, "#D7DEEB", radius=0.08).rotate(-0.48),
    )
    link = path([(0.02, 0.13), (0.48, -0.01), (0.88, -0.16), (1.21, -0.17)], "#51768D", 9)
    picture = VGroup(pinna, inner, space, canal, link, tube, membrane, bones)
    picture.membrane, picture.bones, picture.tube = membrane, bones, tube
    return picture


class S08EarPathway(SpokenScene):
    def construct(self):
        viewer, lunch = head(), tray(-4.81, 0.05, 0.94)
        self.add(viewer, lunch, scope_tag())
        self.at("Hearing starts with")
        ear = ear_cutaway()
        self.play(FadeOut(viewer), FadeOut(lunch),
                  GrowFromPoint(ear, point(HEAD_X - 2.32, HEAD_Y - 0.20)), run_time=1.25)
        phase = ValueTracker(0)
        air = wave_motion(phase, -3.58, 4.95, 2.58, 2.0, CYAN, 0.32, width=5.5)
        self.add(air)
        self.play(phase.animate.set_value(1.2), run_time=1.87, rate_func=linear)
        self.at("Frequency is vibrations")
        tighter = wave_motion(phase, -3.58, 4.95, 2.58, 7.0, CYAN, 0.30, width=5)
        freq = label("frequency", 0.55, 3.25, CYAN, 33)
        air.clear_updaters()
        self.play(ReplacementTransform(air, tighter), FadeIn(freq), run_time=0.8)
        self.play(phase.animate.set_value(3.45), run_time=2.65, rate_func=linear)
        self.at("Ears typically detect")
        window = tag("about 20–20,000 Hz", 0.28, -2.46, CYAN, 35)
        self.play(FadeIn(window), phase.animate.set_value(4.28), run_time=1.88)
        self.at("depending on sound")
        variation = label("varies with age, loudness", 0.28, -3.22, size=30)
        self.play(phase.animate.set_value(6.1), FadeIn(variation), run_time=2.1, rate_func=linear)
        self.at("Vibrations shake the")
        self.play(FadeOut(VGroup(tighter, freq, window, variation)), run_time=0.39)
        drum = label("eardrum", -2.37, -1.91, SILVER)
        drum_lead = Line(point(-2.14, -1.63), point(-1.67, -0.60), color=GREY, stroke_width=2)
        canal_route = route([(-5.64, 0.17), (-4.73, 0.19), (-3.61, 0.31),
                             (-2.75, 0.17), (-1.90, 0.14)], CYAN)
        packets(self, [canal_route], 0.87, CYAN, count=3, fronts=True)
        self.play(ear.membrane.animate.shift(RIGHT * 0.075).set_stroke("#FFD6E6", 8),
                  FadeIn(drum), Create(drum_lead), run_time=0.53)
        self.at("moving three tiny")
        bones = label("middle-ear bones", -0.57, 2.51, SILVER)
        self.play(Rotate(ear.bones, -0.18, about_point=point(-1.63, 0.55)),
                  ear.membrane.animate.shift(LEFT * 0.075), run_time=0.58)
        self.play(FadeIn(bones), Rotate(ear.bones, 0.18, about_point=point(-1.63, 0.55)), run_time=0.65)
        self.at("The bones push fluid")
        self.play(Rotate(ear.bones, -0.15, about_point=point(-1.63, 0.55)), run_time=0.40)
        fluid_path = ear.tube.centerline.copy().set_stroke("#85D8EA", 13)
        self.play(Create(fluid_path), run_time=1.55, rate_func=linear)
        self.at("snail shaped cochlea")
        spiral_label = label("cochlea", 3.53, -2.55, CYAN, 35)
        self.play(FadeIn(spiral_label), fluid_path.animate.set_stroke(CYAN, 5),
                  ear.tube[1].animate.set_stroke("#529BB8", 20), run_time=0.85)
        self.finish()


def uncoiled_cochlea():
    # Move the spiral's centerline into the straight plan of the membrane.
    line = Line(point(-5.75, -1.23), point(5.67, -1.23))
    centerlines = VGroup(line.copy().set_stroke("#305C75", 29), line.copy().set_stroke("#43839E", 20),
                         line.copy().set_stroke(CYAN, 4))
    sheet = Polygon(point(-5.75, -1.15), point(5.67, -1.15), point(5.67, -2.38),
                    point(-5.75, -1.55), color="#4A7B99", stroke_width=2,
                    fill_color="#365F79", fill_opacity=1)
    stiff = Line(point(-5.73, -1.50), point(-3.72, -1.66), color=SILVER, stroke_width=5)
    soft = Line(point(3.53, -2.22), point(5.67, -2.38), color="#6D9EB7", stroke_width=2)
    return centerlines, sheet, stiff, soft


def hair_row():
    cells, tips = VGroup(), VGroup()
    for x in np.linspace(-5.26, 5.20, 14):
        cell = ink_shape(0.35, 0.76, x, -0.78, "#74AAB9", radius=0.14)
        hair = VGroup(*(Line(point(x + dx, -0.41), point(x + dx + 0.02, top),
                            color="#AED9DB", stroke_width=2.7)
                        for dx, top in ((-0.11, -0.06), (0.0, 0.04), (0.11, 0.14))))
        cells.add(cell)
        tips.add(hair)
    return cells, tips


class S09PitchMap(SpokenScene):
    def construct(self):
        ear = ear_cutaway()
        scope = scope_tag()
        self.add(ear, scope)
        self.at("Fluid bends the tips")
        straight, membrane, stiff_rim, soft_rim = uncoiled_cochlea()
        cells, hairs = hair_row()
        self.play(FadeOut(VGroup(*(m for m in ear if m is not ear.tube))),
                  Transform(ear.tube, straight), run_time=1.05)
        self.add(membrane)
        self.bring_to_front(ear.tube)
        self.play(LaggedStart(*(GrowFromEdge(VGroup(cell, tips), DOWN)
                                for cell, tips in zip(cells, hairs)), lag_ratio=0.055),
                  run_time=0.88)
        phase = ValueTracker(0)
        envelope = lambda t: 0.05 + 0.95 * np.exp(-((t - 0.17) / 0.13) ** 2)
        wave = wave_motion(phase, -5.71, 0.76, 0.85, 8.0, CYAN, 0.66, width=5, envelope=envelope)
        self.add(wave)
        active_hairs = VGroup(*hairs[:4])
        bend = [Rotate(tips, -0.50, about_point=point(tips.get_x(), -0.41)) for tips in active_hairs]
        hair_name = label("hair cells", -3.63, 2.24, CYAN)
        self.play(*bend, FadeIn(hair_name), phase.animate.set_value(0.9), run_time=0.74)
        reset = [Rotate(tips, 0.50, about_point=point(cell.get_x(), -0.41))
                 for tips, cell in zip(active_hairs, cells)]
        self.play(*reset, phase.animate.set_value(2.2), run_time=1.63, rate_func=linear)
        self.at("Signals leave along")
        receiver = brain(4.25, 1.75, 0.95)
        wire = route([(-4.45, -1.66), (-3.83, -2.15), (0.10, -2.35), (4.95, -2.56),
                      (5.80, -2.56), (6.09, -1.84), (6.09, 0.77), (5.61, 1.57)], AMBER, 3.4)
        nerve = label("auditory nerve", -1.58, -3.03, AMBER)
        self.play(Create(wire), FadeIn(receiver), run_time=1.16)
        self.play(FadeIn(nerve), run_time=0.44)
        packets(self, [wire], 1.25, AMBER, count=3)
        self.at("Hair cells sit")
        self.play(FadeOut(hair_name), membrane.animate.set_fill("#467891"), run_time=0.86)
        self.at("stiff near the entrance")
        stiff = label("stiff entrance", -4.84, -2.82, SILVER, 30)
        stiff_region = Polygon(point(-5.74, -1.23), point(-2.67, -1.23), point(-2.67, -1.77),
                               point(-5.74, -1.55), fill_color="#78A5BD", fill_opacity=1, stroke_width=0)
        self.play(Create(stiff_rim), GrowFromEdge(stiff_region, LEFT), run_time=0.66)
        self.play(FadeIn(stiff), run_time=0.44)
        self.at("softer near the tip")
        soft = label("soft inner tip", 4.39, -2.89, CYAN, 30)
        soft_region = Polygon(point(2.90, -1.24), point(5.66, -1.24), point(5.66, -2.37),
                              point(2.90, -2.17), fill_color="#2C5674", fill_opacity=1, stroke_width=0)
        self.play(Create(soft_rim), GrowFromEdge(soft_region, LEFT), run_time=0.65)
        self.play(FadeIn(soft), run_time=0.55)
        self.at("Cells responding near")
        self.play(phase.animate.set_value(3.5),
                  *[cell.animate.set_fill("#9BD9DD") for cell in cells[:4]],
                  run_time=1.03, rate_func=linear)
        packets(self, [wire], 1.25, AMBER, count=2)
        self.at("a high note")
        note = tag("high pitch", 4.25, 3.35, PURPLE, 32)
        self.play(receiver[0].animate.set_fill("#8662B4"), FadeIn(note), run_time=0.77)
        self.finish()


def timing_traces(gap):
    x0, x1 = -4.76, -1.48
    starting = -3.85
    trace_lines, markers = VGroup(), VGroup()
    for y, arrival in ((0.65, starting), (-0.46, starting + gap)):
        coords = [(x0, y), (arrival - 0.26, y), (arrival, y + 0.54),
                  (arrival + 0.17, y - 0.33), (arrival + 0.37, y), (x1, y)]
        trace_lines.add(VMobject().set_points_as_corners([point(*p) for p in coords]).set_stroke(CYAN, 4))
        markers.add(DashedLine(point(arrival, -1.29), point(arrival, 1.42),
                               color="#70849F", stroke_width=1.8, dash_length=0.13))
    return trace_lines, markers


class S10TwoEarsDirection(SpokenScene):
    def construct(self):
        viewer = head(x=3.26)
        lunch = tray(-5.55, 0.06, 0.72)
        self.add(viewer, lunch, scope_tag())
        self.at("One ear gives")
        near = route([(-5.43, 0.10), (-2.56, -0.46), (0.62, -0.38)], CYAN)
        far = route([(-5.46, -0.25), (-2.88, -2.23), (1.48, -2.93),
                     (5.78, -1.83), (5.93, -0.42)], CYAN)
        packets(self, [near], 1.63, CYAN, fronts=True, count=3)
        one_ear = label("one ear", -2.89, 0.95, CYAN)
        self.play(FadeIn(one_ear), Indicate(viewer.ears[0], scale_factor=1.11, color=CYAN),
                  run_time=0.83)
        self.at("Sounds can reach")
        self.play(FadeOut(one_ear), run_time=0.20)
        # Different path lengths are represented by different travel times, exaggerated for the diagram.
        self.play(Create(near), Create(far), run_time=0.50)
        self.play(FadeOut(near), FadeOut(far), FadeOut(lunch), run_time=0.28)
        board = ink_shape(6.19, 4.17, -3.40, -0.08, "#242E40", radius=0.25)
        title = label("arrival time gap", -3.48, 2.61, CYAN, 36)
        traces, times = timing_traces(1.29)
        near_label = label("near", -5.57, 0.65, SILVER, 30)
        far_label = label("far", -5.57, -0.46, SILVER, 30)
        self.play(FadeIn(board), FadeIn(title), run_time=0.36)
        self.play(LaggedStart(*(Create(t) for t in traces), lag_ratio=0.46),
                  FadeIn(near_label), FadeIn(far_label), run_time=0.52)
        self.at("700 microseconds sooner")
        gap = M("up to about 700 µs", 30, CYAN).move_to(point(-3.49, -1.70))
        self.play(Create(times), FadeIn(gap), run_time=0.80)
        self.at("A microsecond is")
        microsecond = M("1 µs = 0.000001 s", 31, TEXT).move_to(point(-3.45, -2.77))
        self.play(FadeIn(microsecond), run_time=0.78)
        self.at("millionth of a second")
        self.play(microsecond.animate.set_color(GOLD), run_time=0.86)
        self.at("Lab listeners detect")
        threshold = label("lab detection threshold", -3.48, 2.61, CYAN, 33)
        next_traces, next_times = timing_traces(0.40)
        self.play(swap(title, threshold), FadeOut(microsecond), FadeOut(gap),
                  Transform(traces, next_traces), Transform(times, next_times), run_time=1.04)
        self.at("gaps between ears")
        cue_arrows = VGroup(
            Arrow(point(-5.13, 1.48), point(-3.87, 1.48), buff=0, color=CYAN, stroke_width=3),
            Arrow(point(-2.31, 1.48), point(-3.43, 1.48), buff=0, color=CYAN, stroke_width=3),
        )
        self.play(Create(cue_arrows), run_time=1.15)
        self.at("about 10 microseconds")
        threshold_value = M("about 10 µs", 32, CYAN).move_to(point(-3.49, -1.70))
        self.play(FadeIn(threshold_value), run_time=0.72)
        self.at("Your head weakens")
        self.play(FadeOut(VGroup(board, threshold, traces, times, near_label, far_label, cue_arrows,
                                 threshold_value)), run_time=0.27)
        self.play(viewer.animate.shift(LEFT * (3.26 - HEAD_X)), FadeIn(lunch), run_time=0.55)
        incoming = sine_wave(-4.66, -1.83, -0.34, 5.10, CYAN, 0.46, width=5)
        outgoing = sine_wave(3.45, 6.34, -0.37, 4.1, CYAN, 0.15, width=3)
        frequency = label("higher frequencies", -3.75, 1.00, CYAN, 30)
        self.play(Create(incoming), FadeIn(frequency), run_time=0.64)
        self.at("reaching the far ear")
        self.play(Create(outgoing), run_time=0.81)
        self.finish()


def recap_icon(word, x, y, color, artwork):
    image = artwork.move_to(point(x, y + 0.64))
    return VGroup(image, label(word, x, y, color))


class S11Return(SpokenScene):
    def construct(self):
        viewer, lunch = head(), tray(-4.81, 0.05, 0.94)
        self.add(viewer, lunch, scope_tag())
        self.at("That explains the")
        self.play(lunch[0].animate.set_fill("#78ADFF"),
                  lunch[1].animate.set_fill("#477FCE"), run_time=1.05)
        self.at("dropped cafeteria tray")
        packets(self, sound_paths(), 1.56, CYAN, fronts=True, count=3)
        self.at("Your retina catches")
        packets(self, light_paths(), 1.13, GOLD, fronts=True, count=3)
        packets(self, optic_paths(), 0.81, AMBER, add_paths=True, count=2)
        color = recap_icon("color", -4.83, 2.21, GOLD,
                           ink_shape(0.61, 0.39, 0, 0, TRAY_BLUE, "#B3D7FF", radius=0.10))
        depth = recap_icon("depth", 5.13, 2.21, GOLD, tray(0, 0, 0.40).rotate(-0.22))
        self.play(FadeIn(color), FadeIn(depth), run_time=0.42)
        self.at("your cochlea receives")
        packets(self, sound_paths(), 1.51, CYAN, fronts=True, count=3)
        packets(self, ear_paths(), 1.17, AMBER, add_paths=True, count=2)
        self.at("Your brain reads pitch")
        pitch_glyph = sine_wave(-0.46, 0.46, 0, 2.8, CYAN, 0.17)
        pitch = recap_icon("pitch", -4.84, -2.70, CYAN, pitch_glyph)
        self.play(FadeIn(pitch), viewer.cortex[0].animate.set_fill("#9872CB"), run_time=0.81)
        packets(self, ear_paths()[:1], 1.56, AMBER, count=3)
        self.at("compares both ears")
        direction_glyph = Arrow(LEFT * 0.44, RIGHT * 0.44, color=CYAN, stroke_width=5, buff=0)
        direction = recap_icon("direction", 5.17, -2.40, CYAN, direction_glyph)
        packets(self, ear_paths(), 1.06, AMBER, count=2)
        self.play(FadeIn(direction), viewer.cortex[0].animate.set_fill(BRAIN_FILL), run_time=0.68)
        self.finish()


class S12End(EndCard):
    LINE = "Brains compare signals from eyes and ears to build sight and hearing."
