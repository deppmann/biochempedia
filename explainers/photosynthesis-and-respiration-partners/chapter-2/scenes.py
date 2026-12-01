"""Why Creek Oxygen Rises and Falls.

COLOR MAP (from Chapter 1): photosynthesis and producers GREEN; respiration RED;
oxygen and water BLUE; light and usable energy YELLOW; other matter and labels GREY.
The creek is a schematic source-and-sink model, with no sensor measurements.
"""
from types import SimpleNamespace

from bp_parts import *
from bp_style import EndCard


DUSK, DAWN = 1.0, 2.0
LATE_DAY = 0.82
BASE_RESPIRATION = 0.38
START_LEVEL = 0.35
AXIS_LEFT, AXIS_RIGHT = -5.72, 3.76
SURFACE = 0.16
RATE_IN_Y, RATE_OUT_Y = -0.74, -2.11
DAWN_SUN = np.array([4.53, 0.71, 0.0])
TUB_BOTTOM, TUB_TOP, TUB_INSET = -2.13, 0.77, 0.13


def xy(x, y):
    return np.array([x, y, 0.0])


def day_addition(t):
    return 0.65 + 0.19 * np.sin(PI * t)


def oxygen_at(t):
    """Integrate addition minus use in normalized units, from sunrise to sunrise."""
    daylight = min(t, DUSK)
    added = 0.65 * daylight + 0.19 / PI * (1 - np.cos(PI * daylight))
    return START_LEVEL + added - BASE_RESPIRATION * t


def panel(x0, x1, y0, y1, color, opacity):
    return Rectangle(width=x1 - x0, height=y1 - y0, stroke_width=0,
                     fill_color=color, fill_opacity=opacity).move_to(xy((x0 + x1) / 2, (y0 + y1) / 2))


def polyline(points, color, width):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(points)


def leaf_cell():
    """The opening cell repeats Chapter 1's shapes and landmark positions."""
    shell = RoundedRectangle(width=12.2, height=6.15, corner_radius=0.72,
                             stroke_color=GREEN, stroke_width=6,
                             fill_color=GREEN, fill_opacity=0.08).move_to(xy(0, -0.15))
    inner = RoundedRectangle(width=11.75, height=5.72, corner_radius=0.58,
                             stroke_color=GREEN, stroke_width=2).move_to(shell).set_stroke(opacity=0.42)
    chl = Ellipse(width=3.35, height=2.1, color=GREEN, stroke_width=6,
                  fill_color=GREEN, fill_opacity=0.20).move_to(xy(-3.15, -0.05))
    bands = VGroup(*[Line(xy(-4.15, y), xy(-2.15, y), color=GREEN, stroke_width=4)
                     for y in (-0.50, -0.05, 0.40)]).set_opacity(0.75)
    mit = Ellipse(width=3.25, height=2.0, color=RED, stroke_width=6,
                  fill_color=RED, fill_opacity=0.20).move_to(xy(3.15, -0.05))
    folds = polyline([xy(x, -0.05 + 0.38 * np.sin((x - 3.15) * 5.2))
                      for x in np.linspace(2.0, 4.3, 45)], RED, 4)
    return VGroup(shell, inner, chl, bands, mit, folds)


def plant():
    blades = VGroup()
    for x, bend, height in [(-5.63, -0.38, 1.33), (-5.46, -0.23, 1.69),
                            (-5.28, 0.12, 2.03), (-5.09, 0.41, 1.74),
                            (-4.93, 0.47, 1.37), (-4.78, 0.47, 1.04)]:
        root = xy(x, -2.96)
        tip = xy(x + bend, -2.96 + height)
        blade = VMobject(stroke_color=GREEN, stroke_width=1.5, fill_color=GREEN, fill_opacity=0.78)
        blade.set_points_smoothly([root, root + xy(bend * 0.2 - 0.09, height * 0.56), tip,
                                   root + xy(bend * 0.2 + 0.09, height * 0.53), root])
        blades.add(blade)
    return blades


def algae():
    return VGroup(*[Circle(radius=r, stroke_color=GREEN, stroke_width=3,
                           fill_color=GREEN, fill_opacity=0.30).move_to(xy(x, y))
                    for x, y, r in [(-3.98, -2.48, 0.27), (-3.55, -2.23, 0.25),
                                    (-3.21, -2.55, 0.28), (-3.75, -2.77, 0.17),
                                    (-2.80, -2.65, 0.15)]])


def fish():
    body = Ellipse(width=1.32, height=0.65, stroke_color=GREY, stroke_width=3,
                   fill_color=GREY, fill_opacity=0.82)
    tail = Polygon(xy(-0.43, 0), xy(-0.91, 0.35), xy(-0.91, -0.35),
                   stroke_color=GREY, fill_color=GREY, fill_opacity=0.82, stroke_width=3)
    eye = Dot(xy(0.36, 0.08), color=TEXT, radius=0.048)
    return VGroup(tail, body, eye).move_to(xy(-2.0, -0.91))


def creek(night=False):
    """The same habitat and landmarks for every visit, with lighting kept separate."""
    sky = panel(-6.55, 6.55, SURFACE, 3.52, BLUE, 0.025 if night else 0.09)
    water = panel(-6.55, 6.55, -3.43, SURFACE, BLUE, 0.28 if night else 0.33)
    surface = Line(xy(-6.54, SURFACE), xy(6.54, SURFACE), color=BLUE, stroke_width=4)
    bed = Polygon(xy(-6.55, -2.81), xy(-5.62, -2.94), xy(-4.05, -3.01), xy(-2.4, -3.04),
                  xy(-0.72, -3.15), xy(2.25, -3.11), xy(4.57, -3.19), xy(6.55, -3.08),
                  xy(6.55, -3.47), xy(-6.55, -3.47), stroke_width=0,
                  fill_color=GREY, fill_opacity=0.26)
    grass, bloom = plant(), algae()
    swimmer = fish()
    tiny = VGroup(Ellipse(width=0.37, height=0.26, stroke_width=3, color=GREY,
                          fill_color=GREY, fill_opacity=0.32),
                  Line(xy(0.14, 0.06), xy(0.28, 0.18), color=GREY, stroke_width=2.5),
                  Line(xy(0.14, -0.06), xy(0.28, -0.18), color=GREY, stroke_width=2.5)
                  ).move_to(xy(-0.98, -1.60))
    microbes = VGroup(*[Dot(xy(x, y), radius=0.081 + (i % 3) * 0.017, color=GREY)
                        for i, (x, y) in enumerate([(-5.95, -2.40), (-4.47, -2.57),
                                                   (-4.06, -1.84), (-3.11, -2.10),
                                                   (-2.57, -1.90), (-1.83, -1.98),
                                                   (-1.55, -2.53), (-1.22, -2.41),
                                                   (-0.94, -2.57), (-0.71, -2.32)])])
    sediment = VGroup(sky, water, surface, bed)
    habitat = VGroup(sediment, grass, bloom, swimmer, tiny, microbes)
    return SimpleNamespace(all=habitat, sediment=sediment, grass=grass, bloom=bloom,
                           fish=swimmer, tiny=tiny, microbes=microbes, sky=sky, water=water)


def sun(center):
    core = Circle(radius=0.24, color=YELLOW, stroke_width=3,
                  fill_color=YELLOW, fill_opacity=0.55).move_to(center)
    rays = VGroup(*[Line(RIGHT * 0.32, RIGHT * 0.45, color=YELLOW, stroke_width=3)
                    .rotate(angle, about_point=ORIGIN).shift(center)
                    for angle in np.linspace(0, TAU, 8, endpoint=False)])
    return VGroup(core, rays)


def underwater_light():
    """Light stops at the green organisms; the sky stays available for the plot."""
    beams = VGroup()
    for start, end in [((-5.99, 0.11), (-5.47, -1.06)),
                       ((-5.51, 0.11), (-4.92, -1.36)),
                       ((-5.02, 0.11), (-3.83, -2.03)),
                       ((-4.52, 0.11), (-3.35, -1.99))]:
        beams.add(Line(xy(*start), xy(*end), color=YELLOW, stroke_width=4, stroke_opacity=0.53))
    return beams


def sunlit_water(x):
    """A broad shaft shows the water that light reaches around the producers."""
    return Polygon(xy(x - 0.53, SURFACE - 0.02), xy(x + 0.37, SURFACE - 0.02),
                   xy(x + 1.84, -2.91), xy(x - 0.60, -2.91), stroke_width=0,
                   fill_color=YELLOW, fill_opacity=0.25)


def light_state(light, state):
    for beam in light:
        beam.set_stroke(opacity=0.53 * state)


def water_current():
    """Short visible travel through the stream during the pullback and title."""
    fractions = ValueTracker(0)
    specks = VGroup()
    for i in range(16):
        start = xy(-6.12 + (i % 8) * 1.46, -0.42 - 1.84 * (i // 8) - 0.15 * (i % 3))
        speck = Dot(start, radius=0.035 + (i % 3) * 0.012, color=BLUE)
        speck.add_updater(lambda m, p=start: m.move_to(p + RIGHT * 0.68 * fractions.get_value()))
        specks.add(speck)
    return specks, fractions


def timeline(clock):
    midpoint = (AXIS_LEFT + AXIS_RIGHT) / 2
    y = 3.27
    stripes = VGroup(Line(xy(AXIS_LEFT, y), xy(midpoint, y), color=YELLOW, stroke_width=9),
                     Line(xy(midpoint, y), xy(AXIS_RIGHT, y), color="#465474", stroke_width=9))
    labels = VGroup(*[T(word, 28, GREY).move_to(xy(x, 2.91))
                      for word, x in [("Sunrise", AXIS_LEFT), ("Sunset", midpoint),
                                      ("Sunrise", AXIS_RIGHT)]])
    pointer = always_redraw(lambda: Triangle(stroke_width=0, fill_color=TEXT, fill_opacity=1)
                            .scale(0.103).rotate(PI).move_to(
                                xy(interpolate(AXIS_LEFT, AXIS_RIGHT, clock.get_value() / DAWN), 3.48)))
    return VGroup(stripes, labels, pointer)


def fluid_surface(level, bottom, top, inset):
    return interpolate(bottom + inset, top - inset, level())


def vessel_fill(level, left, right, bottom, top, inset=0.14, corners=0.0):
    y = fluid_surface(level, bottom, top, inset)
    x0, x1 = left + inset, right - inset
    return Polygon(xy(x0, y), xy(x0, bottom + inset + corners),
                   xy(x0 + corners, bottom + inset), xy(x1 - corners, bottom + inset),
                   xy(x1, bottom + inset + corners), xy(x1, y),
                   stroke_width=0, fill_color=BLUE, fill_opacity=0.91)


def gauge(level):
    x0, x1, bottom, top = 4.93, 6.25, -2.44, 1.57
    outline = RoundedRectangle(width=x1 - x0, height=top - bottom, corner_radius=0.17,
                               stroke_color=BLUE, stroke_width=3.5,
                               fill_color=BG, fill_opacity=0.86).move_to(xy((x0 + x1) / 2, (bottom + top) / 2))
    fluid = always_redraw(lambda: vessel_fill(level, x0, x1, bottom, top))
    marks = VGroup(*[Line(xy(6.37, y), xy(6.53, y), color=BLUE, stroke_width=2.5)
                     for y in (-2.15, -1.26, -0.38, 0.50, 1.39)])
    name = T("Dissolved\noxygen", 30, GREY, line_spacing=0.85).move_to(xy(5.56, 2.28))
    tag = T("Schematic", 28, GREY).move_to(xy(5.55, -2.77))
    return SimpleNamespace(body=VGroup(outline, fluid), labels=VGroup(marks, name, tag))


def graph_tag():
    return T("Schematic", 28, GREY).move_to(xy(-3.67, 0.88))


def oxygen_plot(clock):
    axes = Plot(box=(AXIS_LEFT, AXIS_RIGHT, 0.53, 2.61), xr=(0, DAWN), yr=(0.21, 0.83),
                color=GREY, stroke=2)
    path = axes.live_curve(oxygen_at, clock, color=BLUE, width=7)
    tip = axes.dot(clock.get_value, lambda: oxygen_at(clock.get_value()), color=BLUE, ring=TEXT, radius=0.085)
    return SimpleNamespace(axes=axes, path=path, tip=tip, all=VGroup(axes, path, tip))


def routes():
    """Local oxygen paths, from producers into water and from water to organisms."""
    photo = [(xy(-5.13, -1.35), xy(-4.28, -0.61)),
             (xy(-3.75, -1.95), xy(-3.25, -0.58))]
    resp = [(xy(-5.89, -0.61), xy(-5.48, -1.53)),
            (xy(-2.86, -1.36), xy(-3.38, -2.03)),
            (xy(-0.91, -0.53), xy(-1.42, -0.84)),
            (xy(-0.48, -1.01), xy(-0.84, -1.42)),
            (xy(-0.54, -1.88), xy(-1.22, -2.29))]
    return photo, resp


def rate_pairs():
    return (xy(-0.03, RATE_IN_Y), xy(4.69, RATE_IN_Y)), (xy(4.69, RATE_OUT_Y), xy(-0.03, RATE_OUT_Y))


def bubble_train(paths, phase, rate=lambda: 1.0, count=3, radius=0.17, destination=None):
    """Packets follow only the process paths that the current beat discusses."""
    bubbles = VGroup()
    for i, (start, end) in enumerate(paths):
        for k in range(count):
            offset = 0.27 * i + k / count
            bubble = Circle(radius=radius, stroke_color=BLUE, stroke_width=4,
                            fill_color=BLUE, fill_opacity=0.84)

            def position(mob, start=start, end=end, offset=offset):
                fraction = (phase.get_value() + offset) % 1.0
                strength = min(1.0, 7 * fraction, 7 * (1 - fraction), 12 * rate())
                target = destination() if destination else end
                mob.move_to(interpolate(start, target, fraction))
                mob.set_stroke(opacity=max(0, strength))
                mob.set_fill(opacity=0.84 * max(0, strength))

            bubble.add_updater(position, call_updater=True)
            bubbles.add(bubble)
    return bubbles


def advance(phase, seconds, speed=0.47):
    return phase.animate.set_value(phase.get_value() + seconds * speed)


def local_arrows(paths, color):
    return VGroup(*[Arrow(a, b, color=color, stroke_width=6, tip_length=0.22, buff=0)
                    for a, b in paths]).set_z_index(1)


def local_respiration(phase):
    """Carry the same readable oxygen uptake from sunset through sunrise."""
    paths = routes()[1]
    return local_arrows(paths, RED), bubble_train(paths, phase, count=2, radius=0.10)


def wide_arrow(pair, rate, color):
    """Equal rates get equal widths, and a zero rate leaves no arrow."""
    start, end = pair
    axis = (end - start) / np.linalg.norm(end - start)
    normal = np.array([-axis[1], axis[0], 0])
    base = end - 0.42 * axis
    half = 0.36 * rate
    return Polygon(start + half * normal, base + half * normal, base + 1.64 * half * normal,
                   end, base - 1.64 * half * normal, base - half * normal, start - half * normal,
                   fill_color=color, fill_opacity=0.9 if rate > 1e-5 else 0, stroke_width=0)


def rate_packets(pair, phase, rate):
    """Dark chevrons show transport along the shaft without changing its width."""
    start, end = pair
    axis = (end - start) / np.linalg.norm(end - start)
    normal = np.array([-axis[1], axis[0], 0])

    def chevron(k):
        f = (phase.get_value() + k / 5) % 1.0
        center = interpolate(start + 0.30 * axis, end - 0.65 * axis, f)
        half = 0.36 * rate()
        return Polygon(center - 0.25 * axis + half * normal, center + 0.12 * axis + half * normal,
                       center + 0.28 * axis, center + 0.12 * axis - half * normal,
                       center - 0.25 * axis - half * normal, center - 0.09 * axis,
                       stroke_width=0, fill_color=BG, fill_opacity=0.89 * min(1, 8 * f, 8 * (1 - f)))

    return VGroup(*(always_redraw(lambda k=k: chevron(k)) for k in range(5)))


def rate_diagram(photo, respiration, phase):
    add, use = rate_pairs()
    incoming = always_redraw(lambda: wide_arrow(add, photo(), GREEN))
    outgoing = always_redraw(lambda: wide_arrow(use, respiration(), RED))
    labels = VGroup(T("Photosynthesis", 30, GREEN).move_to(xy(2.25, -0.18)),
                    T("Respiration", 30, RED).move_to(xy(2.25, -1.42)))
    return SimpleNamespace(add=incoming, use=outgoing, labels=labels,
                           entering=rate_packets(add, phase, photo), leaving=rate_packets(use, phase, respiration))


def add_rates(scene, rates, lit=True):
    if lit:
        scene.add(rates.add, rates.labels[0], rates.entering)
    scene.add(rates.use, rates.labels[1], rates.leaving)


def plot_gauge(scene, clock, show_plot=True):
    level = gauge(lambda: oxygen_at(clock.get_value()))
    bar = timeline(clock)
    graph = oxygen_plot(clock)
    scene.add(bar, level.body, level.labels)
    level.timeline = bar
    graph.tag = graph_tag()
    if show_plot:
        scene.add(graph.all, graph.tag)
    return level, graph


def predict_card():
    night_section = panel(-0.68, 3.69, 0.72, 2.45, "#435375", 0.60)
    question = question_card("What should the blue\nline do next?",
                             size=32, color=YELLOW, max_w=3.67).move_to(night_section)
    return VGroup(night_section, question)


def sunset_picture():
    world = creek(night=True)
    clock = ValueTracker(DUSK)
    level = gauge(lambda: oxygen_at(DUSK))
    graph = oxygen_plot(clock)
    phase = ValueTracker(0.22)
    rates = rate_diagram(lambda: 0, lambda: BASE_RESPIRATION, phase)
    use, oxygen = local_respiration(phase)
    return VGroup(world.all, timeline(clock), level.body, level.labels, graph.all,
                  rates.use, rates.labels[1], rates.leaving, use, oxygen, graph_tag(), predict_card())


def bathtub(level):
    left, right = -3.82, 3.78
    bottom, top = TUB_BOTTOM, TUB_TOP
    shell = polyline([xy(left, top), xy(left, bottom + 0.40), xy(left + 0.40, bottom),
                      xy(right - 0.40, bottom), xy(right, bottom + 0.40), xy(right, top)], BLUE, 7)
    fill = always_redraw(lambda: vessel_fill(level, left, right, bottom, top, inset=TUB_INSET, corners=0.34))
    rim = VGroup(Line(xy(left - 0.20, top), xy(left + 0.44, top), color=BLUE, stroke_width=7),
                 Line(xy(right - 0.44, top), xy(right + 0.20, top), color=BLUE, stroke_width=7))
    return VGroup(shell, fill), rim


def plumbing(photo, respiration, phase, level):
    tap = polyline([xy(-3.65, 1.29), xy(-3.65, 2.04), xy(-2.04, 2.04), xy(-2.04, 1.55)],
                   GREEN, 13)
    valve = Line(xy(-3.96, 2.14), xy(-3.36, 2.14), color=GREEN, stroke_width=7)
    tap_start = xy(-2.04, 1.42)

    def tap_end():
        return xy(-2.04, fluid_surface(level, TUB_BOTTOM, TUB_TOP, TUB_INSET))

    drain_path = (xy(1.59, -2.21), xy(1.59, -3.37))
    tap_stream = always_redraw(lambda: wide_arrow((tap_start, tap_end()), photo(), GREEN))
    drain = always_redraw(lambda: wide_arrow(drain_path, respiration(), RED))
    a = bubble_train([(tap_start, tap_end())], phase, photo, destination=tap_end)
    b = bubble_train([drain_path], phase, respiration)
    heads = VGroup(T("Photosynthesis", 31, GREEN).move_to(xy(-0.24, 1.91)),
                   T("Respiration", 31, RED).move_to(xy(3.15, -2.82)))
    return SimpleNamespace(tap=VGroup(tap, valve), stream=tap_stream, drain=drain,
                           in_water=a, out_water=b, heads=heads)


def balance_step(scene, level, photo, respiration, phase, addition, use, seconds,
                 level_scale=0.16, extra=()):
    """Ramp the rates and integrate their difference over the same interval."""
    p0, r0, initial = photo.get_value(), respiration.get_value(), level.get_value()
    d0, d1 = p0 - r0, addition - use

    def integrate(tracker, alpha):
        area = d0 * alpha + 0.5 * (d1 - d0) * alpha * alpha
        tracker.set_value(initial + level_scale * seconds * area)

    scene.play(photo.animate.set_value(addition), respiration.animate.set_value(use),
               UpdateFromAlphaFunc(level, integrate), advance(phase, seconds), *extra,
               run_time=seconds, rate_func=linear)


class S00Hook(SpokenScene):
    def construct(self):
        cell = leaf_cell()
        self.add(cell)
        photo = [(xy(-1.8, 0.7), xy(1.3, 1.55))]
        resp = [(xy(0.02, -0.35), xy(2.63, -0.05))]
        phase = ValueTracker(0)
        blue = bubble_train(photo, phase, radius=0.16)
        spark = Arrow(xy(-5.43, 1.75), xy(-4.33, 0.72), color=YELLOW, buff=0, stroke_width=8)
        self.at("In the tank")
        self.play(GrowArrow(spark), run_time=0.70)
        self.at("oxygen rose")
        self.add(blue)
        self.play(advance(phase, 1.02), run_time=1.02, rate_func=linear)
        self.at("fell at night")
        used = bubble_train(resp, phase, radius=0.16)
        self.add(used)
        self.play(FadeOut(spark), FadeOut(blue), cell[0].animate.set_fill(BLUE, opacity=0.18),
                  cell[2].animate.set_fill(GREEN, opacity=0.06),
                  advance(phase, 1.06), run_time=1.06, rate_func=linear)
        question = question_card("Why does oxygen rise and fall?", y=2.17, size=43, color=YELLOW)
        self.play(FadeIn(question), run_time=0.58)
        self.play(advance(phase, 1.25), run_time=1.25, rate_func=linear)
        leaf = VGroup(Ellipse(width=3.35, height=5.55, color=GREEN, stroke_width=6,
                              fill_color=GREEN, fill_opacity=0.20).rotate(-0.34),
                      Line(xy(-0.72, -2.21), xy(0.72, 2.19), color=GREEN, stroke_width=5))
        self.at("Picture a whole creek")
        self.play(FadeOut(used), FadeOut(question), run_time=0.31)
        cell.set_z_index(1)
        self.play(cell.animate.scale(0.27), FadeIn(leaf[0]), run_time=1.32)
        self.play(cell.animate.scale(0.57).shift(LEFT * 0.46 + DOWN * 0.65),
                  Create(leaf[1]), run_time=1.16)
        self.play(FadeOut(cell), run_time=0.40)
        self.add(leaf)
        self.at("Keep the same colors")
        world = creek()
        for part in (world.fish, world.tiny, world.microbes):
            world.all.remove(part)
        self.play(ReplacementTransform(leaf, world.grass), FadeIn(world.sediment), FadeIn(world.bloom),
                  FadeIn(question), run_time=2.4)
        current, flow = water_current()
        self.add(current)
        self.at("moving water")
        self.play(flow.animate.set_value(1), run_time=0.8, rate_func=linear)
        self.play(FadeOut(question), run_time=0.5)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Why Creek Oxygen Rises and Falls"
    LESSON = "Partners in Energy"

    def construct(self):
        world = creek()
        self.add(world.sediment, world.grass, world.bloom)
        current, phase = water_current()
        title = T(self.TITLE, 53, TEXT, font=TITLE_FONT).move_to(xy(0, 1.69))
        rule = Line(xy(-1.35, 1.14), xy(1.35, 1.14), color=GOLD, stroke_width=4)
        self.add(current)
        self.play(FadeIn(title), GrowFromCenter(rule), phase.animate.set_value(0.24), run_time=0.40)
        self.play(phase.animate.set_value(0.72), run_time=1.0, rate_func=linear)
        self.play(title.animate.move_to(xy(-1.06, 3.22)).scale(0.55), FadeOut(rule),
                  phase.animate.set_value(1), run_time=0.60)


class S02CreekWorld(SpokenScene):
    def construct(self):
        world = creek()
        self.add(world.sediment, world.grass, world.bloom)
        title = T(S01Title.TITLE, 53, TEXT, font=TITLE_FONT).move_to(xy(-1.06, 3.22)).scale(0.55)
        self.add(title)
        self.at("Green algae")
        light = sun(xy(-5.72, 2.27))
        self.play(FadeOut(title), FadeIn(light), Indicate(world.grass, color=GREEN, scale_factor=1.06),
                  run_time=0.8)
        self.at("underwater grass")
        beams = underwater_light()
        shaft = sunlit_water(-5.82)
        world.sediment.add(shaft)
        shaft.set_fill(opacity=0)
        self.play(Create(beams), shaft.animate.set_fill(opacity=0.25).shift(RIGHT * 0.44),
                  run_time=1.60)
        self.play(shaft.animate.shift(RIGHT * 0.90), run_time=1.45)
        self.at("Fish tiny animals")
        self.play(FadeIn(world.fish, shift=LEFT * 1.45), FadeIn(world.tiny, shift=LEFT * 0.62),
                  FadeOut(shaft), run_time=1.56)
        self.at("and microbes")
        self.play(FadeIn(world.microbes, shift=LEFT * 0.23), run_time=1.27)
        level = gauge(lambda: START_LEVEL)
        self.at("A blue gauge", lead=0.5)
        self.play(FadeIn(level.body), run_time=0.85)
        self.at("dissolved oxygen")
        self.play(FadeIn(level.labels), run_time=0.85)
        self.at("the oxygen gas")
        molecule_path = [(xy(3.82, -0.60), xy(0.65, -1.25)),
                         (xy(3.65, -1.74), xy(0.50, -2.38))]
        phase = ValueTracker(0)
        mixed = bubble_train(molecule_path, phase, count=5, radius=0.20)
        self.add(mixed)
        self.play(advance(phase, 2.43), run_time=2.43, rate_func=linear)
        self.at("A time bar", lead=0.34)
        self.play(FadeOut(mixed), FadeOut(light), FadeIn(timeline(ValueTracker(0))), run_time=1.22)
        self.finish()


class S03TwoRates(SpokenScene):
    def construct(self):
        world = creek()
        clock, phase = ValueTracker(0), ValueTracker(0)
        beams = underwater_light()
        self.add(world.all, beams)
        plot_gauge(self, clock, show_plot=False)
        self.at("Yellow sunlight")
        shaft = sunlit_water(-5.81)
        self.play(FadeIn(shaft), run_time=0.65)
        self.play(shaft.animate.shift(RIGHT * 1.76), run_time=2.10, rate_func=linear)
        photo, resp = routes()
        out = local_arrows(photo, GREEN)
        incoming = local_arrows(resp, RED)
        self.at("These producers")
        self.play(LaggedStart(*(GrowArrow(a) for a in out), lag_ratio=0.4),
                  FadeOut(shaft), world.bloom.animate.set_fill(opacity=0.74), run_time=1.28)
        photo_label = T("Photosynthesis", 32, GREEN).move_to(xy(-3.75, 1.59))
        self.at("by photosynthesis")
        self.play(FadeIn(photo_label), run_time=0.65)
        release_paths = [(start, end + 0.32 * UP) for start, end in photo]
        release = bubble_train(release_paths, phase, count=2, radius=0.25)
        self.at("Their photosynthesis")
        self.add(release)
        self.play(advance(phase, 4.90), world.bloom.animate.set_fill(opacity=0.30),
                  run_time=4.90, rate_func=linear)
        self.at("At the same time")
        self.play(LaggedStart(*(GrowArrow(a) for a in incoming), lag_ratio=0.13),
                  advance(phase, 1.36), run_time=1.36, rate_func=linear)
        use_label = T("Respiration", 32, RED).move_to(xy(-0.53, 1.59))
        self.at("red respiration arrows")
        self.play(FadeIn(use_label), advance(phase, 0.71), run_time=0.71)
        take = bubble_train(resp, phase, count=2, radius=0.15)
        self.at("pull oxygen toward")
        self.add(take)
        self.play(advance(phase, 2.82), incoming.animate.set_stroke(width=12),
                  run_time=2.82, rate_func=linear)
        self.at("Both processes")
        self.play(advance(phase, 2.1), incoming.animate.set_stroke(width=6),
                  run_time=2.1, rate_func=linear)
        self.finish()


class S04DayRise(SpokenScene):
    def construct(self):
        world, beams = creek(), underwater_light()
        clock, phase = ValueTracker(0), ValueTracker(0.22)
        self.add(world.all, beams)
        _, graph = plot_gauge(self, clock, show_plot=False)
        photo, resp = routes()
        local_add, local_use = local_arrows(photo, GREEN), local_arrows(resp, RED)
        paths = VGroup(bubble_train(photo, phase, count=2, radius=0.15),
                       bubble_train(resp, phase, count=2, radius=0.10))
        heads = VGroup(T("Photosynthesis", 32, GREEN).move_to(xy(-3.75, 1.59)),
                       T("Respiration", 32, RED).move_to(xy(-0.53, 1.59)))
        self.add(local_add, local_use, paths, heads)
        p = ValueTracker(BASE_RESPIRATION)
        rates = rate_diagram(p.get_value, lambda: BASE_RESPIRATION, phase)
        self.at("Watch the arrows")
        self.play(FadeOut(heads), FadeOut(paths), run_time=0.52)
        self.play(ReplacementTransform(local_add, rates.add), ReplacementTransform(local_use, rates.use),
                  run_time=1.65)
        self.at("A rate tells")
        self.play(FadeIn(rates.labels), run_time=0.5)
        self.add(rates.entering, rates.leaving)
        self.play(advance(phase, 2.35), run_time=2.35, rate_func=linear)
        self.at("The photosynthesis arrow")
        self.play(p.animate.set_value(day_addition(0)), advance(phase, 4.1), run_time=4.1, rate_func=linear)
        self.at("Oxygen enters the water")
        self.play(Create(graph.axes), advance(phase, 1.0), run_time=1.0, rate_func=linear)
        self.add(graph.path, graph.tip)
        self.play(FadeIn(graph.tag), advance(phase, 0.48), run_time=0.48, rate_func=linear)
        p.add_updater(lambda tracker: tracker.set_value(day_addition(clock.get_value())))
        self.play(clock.animate.set_value(0.24), advance(phase, 3.0), run_time=3.0, rate_func=linear)
        self.at("The blue gauge")
        self.play(clock.animate.set_value(LATE_DAY), advance(phase, 3.72), run_time=3.72, rate_func=linear)
        self.finish()


class S05PlantsRespire(SpokenScene):
    def construct(self):
        world, beams = creek(), underwater_light()
        clock, phase = ValueTracker(LATE_DAY), ValueTracker(0)
        self.add(world.all, beams)
        plot_gauge(self, clock)
        rates = rate_diagram(lambda: day_addition(LATE_DAY), lambda: BASE_RESPIRATION, phase)
        add_rates(self, rates)
        photo, resp = routes()
        originals = (world.grass, world.bloom)
        copies = VGroup(*(item.copy().scale(0.43).move_to(xy(x, -2.72))
                          for item, x in zip(originals, (1.52, 2.59))))
        fish_copy = world.fish.copy().scale(0.47).move_to(xy(0.46, -2.73))
        microbe_copy = VGroup(*[Dot(xy(3.52 + k * 0.18, -2.80 + (k % 2) * 0.14),
                                    color=GREY, radius=0.065) for k in range(3)])
        roster = VGroup(fish_copy, microbe_copy)
        self.at("The grass and algae")
        self.play(FadeIn(roster), advance(phase, 0.8), run_time=0.8)
        self.play(*(TransformFromCopy(item, copy) for item, copy in zip(originals, copies)),
                  advance(phase, 2.68), run_time=2.68)
        self.at("Plants do not stop")
        fresh = local_arrows(photo, GREEN)
        sinks = local_arrows(resp[:2], RED)
        self.play(Create(fresh), Create(sinks), FadeOut(copies), FadeOut(roster), run_time=0.95)
        flows = bubble_train(photo + resp[:2], phase, count=2, radius=0.13)
        self.add(flows)
        self.play(advance(phase, 2.55), run_time=2.55, rate_func=linear)
        self.at("Their cells also need")
        sparks = VGroup(*[Polygon(xy(x, y + 0.15), xy(x - 0.10, y), xy(x, y - 0.15), xy(x + 0.10, y),
                                   stroke_width=0, fill_color=YELLOW, fill_opacity=1)
                          for x, y in [(-5.27, -2.39), (-3.54, -2.22), (-2.02, -0.88),
                                       (-0.96, -1.60), (-1.19, -2.41)]])
        self.play(LaggedStart(*(GrowFromCenter(mark) for mark in sparks), lag_ratio=0.23),
                  FadeOut(fresh), FadeOut(sinks), FadeOut(flows), run_time=1.53)
        organisms = (world.grass, world.bloom, world.fish, world.tiny, world.microbes)
        self.play(LaggedStart(*(Indicate(mob, color=YELLOW, scale_factor=1.0) for mob in organisms),
                              lag_ratio=0.35), run_time=1.9)
        self.at("During daylight")
        self.play(FadeOut(sparks), advance(phase, 0.65), run_time=0.65)
        self.play(advance(phase, 4.9), run_time=4.9, rate_func=linear)
        self.finish()


class S06PredictSunset(SpokenScene):
    def construct(self):
        world, beams = creek(), underwater_light()
        clock, phase = ValueTracker(LATE_DAY), ValueTracker(0)
        light = ValueTracker(1)
        beams.add_updater(lambda mob: light_state(mob, light.get_value()))
        self.add(world.all, beams)
        plot_gauge(self, clock)
        rates = rate_diagram(lambda: light.get_value() * day_addition(clock.get_value()),
                             lambda: BASE_RESPIRATION, phase)
        add_rates(self, rates)
        self.at("The time bar")
        self.play(clock.animate.set_value(DUSK), advance(phase, 2.19), run_time=2.19, rate_func=linear)
        self.at("The yellow light fades")
        self.play(light.animate.set_value(0), world.sky.animate.set_fill(opacity=0.025),
                  world.water.animate.set_fill(opacity=0.28), advance(phase, 3.8), run_time=3.8, rate_func=linear)
        self.play(FadeOut(rates.labels[0]), run_time=0.49)
        self.at("Respiration keeps using")
        use, oxygen = local_respiration(phase)
        self.play(Create(use), run_time=0.67)
        self.add(oxygen)
        self.play(advance(phase, 2.30), run_time=2.30, rate_func=linear)
        self.at("If nothing else changes")
        self.play(advance(phase, 1.54), run_time=1.54, rate_func=linear)
        self.at("what should the blue")
        self.play(FadeIn(predict_card()), phase.animate.set_value(phase.get_value() // 1 + 1.22),
                  run_time=2.37, rate_func=linear)
        self.finish()


class S07Pause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(sunset_picture())
        self.wait(4.5)


class S08NightFall(SpokenScene):
    def construct(self):
        world = creek(night=True)
        clock, phase, light = ValueTracker(DUSK), ValueTracker(0.22), ValueTracker(0)
        self.add(world.all)
        plot_gauge(self, clock)
        rates = rate_diagram(light.get_value, lambda: BASE_RESPIRATION, phase)
        add_rates(self, rates, lit=False)
        use, oxygen = local_respiration(phase)
        question = predict_card()
        self.add(use, oxygen, question)
        self.at("The line bends")
        self.play(FadeOut(question), clock.animate.set_value(1.04), advance(phase, 0.27),
                  run_time=0.27, rate_func=linear)
        self.play(clock.animate.set_value(1.16), advance(phase, 2.42), run_time=2.42, rate_func=linear)
        self.at("Fish plants and microbes")
        self.play(clock.animate.set_value(1.32), advance(phase, 3.52), run_time=3.52, rate_func=linear)
        self.at("The oxygen gauge falls")
        self.play(clock.animate.set_value(1.65), advance(phase, 4.5), run_time=4.5, rate_func=linear)
        self.at("photosynthesis no longer")
        self.play(clock.animate.set_value(1.81), advance(phase, 3.46), run_time=3.46, rate_func=linear)
        self.at("Photosynthesis adds oxygen")
        photo_key = T("Adds oxygen in light", 28, GREEN).move_to(xy(2.25, -0.18))
        self.play(FadeIn(photo_key), clock.animate.set_value(1.89), run_time=1.68)
        self.at("Respiration uses oxygen")
        resp_key = T("Uses oxygen day and night", 28, RED).move_to(xy(2.23, -1.47))
        self.play(swap(rates.labels[1], resp_key), advance(phase, 2.82),
                  clock.animate.set_value(1.97), run_time=2.82, rate_func=linear)
        self.at("At sunrise")
        dawn = sun(DAWN_SUN).scale(0.72)
        self.play(FadeIn(dawn), clock.animate.set_value(DAWN), run_time=0.98)
        self.at("light can turn")
        beams = underwater_light()
        self.add(rates.add, rates.entering)
        self.play(light.animate.set_value(0.30), Create(beams), advance(phase, 1.95),
                  world.sky.animate.set_fill(opacity=0.09), world.water.animate.set_fill(opacity=0.33),
                  swap(photo_key, rates.labels[0]), swap(resp_key, rates.labels[1]),
                  run_time=1.95, rate_func=linear)
        self.finish()


class S09TubModel(SpokenScene):
    def construct(self):
        world, beams = creek(), underwater_light()
        clock, phase = ValueTracker(DAWN), ValueTracker(0)
        level = ValueTracker(oxygen_at(DAWN))
        photo, resp = ValueTracker(0.30), ValueTracker(BASE_RESPIRATION)
        self.add(world.all, beams)
        old, graph = plot_gauge(self, clock)
        rates = rate_diagram(photo.get_value, resp.get_value, phase)
        add_rates(self, rates)
        local_use, local_oxygen = local_respiration(phase)
        dawn = sun(DAWN_SUN).scale(0.72)
        self.add(local_use, local_oxygen, dawn)
        tub, rim = bathtub(level.get_value)
        pipes = plumbing(photo.get_value, resp.get_value, phase, level.get_value)
        self.at("Transform the creek gauge")
        self.play(FadeOut(VGroup(world.all, beams, graph.all, graph.tag, local_use, local_oxygen, dawn,
                                 old.labels, rates.labels, rates.entering, rates.leaving, rates.add, rates.use)),
                  run_time=0.6)
        self.play(ReplacementTransform(old.body, tub), FadeIn(rim), run_time=2.18)
        self.at("Photosynthesis is a tap")
        self.play(TransformFromCopy(rates.add, pipes.tap), run_time=0.81)
        self.add(pipes.stream, pipes.in_water)
        self.play(FadeIn(pipes.heads[0]), advance(phase, 1.62), run_time=1.62, rate_func=linear)
        self.at("Respiration is a drain")
        self.play(TransformFromCopy(rates.use, pipes.drain), run_time=0.83)
        self.add(pipes.out_water)
        self.play(FadeIn(pipes.heads[1]), run_time=0.48)
        # The drain and tap both run before the comparison starts.
        balance_step(self, level, photo, resp, phase, BASE_RESPIRATION, BASE_RESPIRATION, 2.1,
                     level_scale=0.07)
        self.at("When the tap outruns")
        balance_step(self, level, photo, resp, phase, 0.97, BASE_RESPIRATION, 3.15, level_scale=0.22)
        self.at("With the tap off")
        balance_step(self, level, photo, resp, phase, 0, BASE_RESPIRATION, 0.51,
                     extra=(clock.animate.set_value(1.52),))
        balance_step(self, level, photo, resp, phase, 0, BASE_RESPIRATION, 1.38, level_scale=0.48)
        self.finish()


def final_tub_level():
    level = oxygen_at(DAWN)
    level += 0.07 * 2.1 * (0.30 - BASE_RESPIRATION) / 2
    level += 0.22 * 3.15 * (0.97 - BASE_RESPIRATION) / 2
    level += 0.16 * 0.51 * (0.97 / 2 - BASE_RESPIRATION)
    return level - 0.48 * 1.38 * BASE_RESPIRATION


class S10CompareRates(SpokenScene):
    def construct(self):
        level, clock, phase = ValueTracker(final_tub_level()), ValueTracker(1.52), ValueTracker(0)
        photo, resp = ValueTracker(0), ValueTracker(BASE_RESPIRATION)
        tub, rim = bathtub(level.get_value)
        pipes = plumbing(photo.get_value, resp.get_value, phase, level.get_value)
        self.add(timeline(clock), tub, rim, pipes.tap, pipes.drain, pipes.out_water, pipes.heads)
        world, beams = creek(), underwater_light()
        level_gauge = gauge(level.get_value)
        rates = rate_diagram(photo.get_value, resp.get_value, phase)
        self.at("Now transform")
        self.play(FadeOut(pipes.heads), FadeOut(pipes.out_water), run_time=0.42)
        self.play(FadeIn(world.all), ReplacementTransform(tub, level_gauge.body), FadeOut(rim), run_time=1.83)
        self.bring_to_back(world.all)
        self.bring_to_front(level_gauge.body)
        self.play(FadeOut(pipes.tap), ReplacementTransform(pipes.drain, rates.use),
                  FadeIn(level_gauge.labels), run_time=0.75)
        self.add(rates.add, rates.entering, rates.leaving)
        self.at("Make both rate arrows")
        balance_step(self, level, photo, resp, phase, BASE_RESPIRATION, BASE_RESPIRATION, 1.05,
                     extra=(FadeIn(rates.labels), FadeIn(beams), clock.animate.set_value(DAWN)))
        self.play(advance(phase, 3.16), run_time=3.16, rate_func=linear)
        self.at("Widen photosynthesis")
        balance_step(self, level, photo, resp, phase, 0.80, BASE_RESPIRATION, 0.94)
        balance_step(self, level, photo, resp, phase, 0.80, BASE_RESPIRATION, 2.70)
        self.at("Widen respiration")
        balance_step(self, level, photo, resp, phase, 0.80, 1.09, 0.83)
        balance_step(self, level, photo, resp, phase, 0.80, 1.09, 2.08)
        self.at("Whether the level")
        balance_step(self, level, photo, resp, phase, 0.80, 0.47, 0.65)
        balance_step(self, level, photo, resp, phase, 0.80, 0.47, 1.62)
        balance_step(self, level, photo, resp, phase, 0.52, 0.92, 0.78)
        balance_step(self, level, photo, resp, phase, 0.52, 0.92, 1.08)
        self.finish()


class S11ModelLimit(SpokenScene):
    def construct(self):
        world, beams = creek(), underwater_light()
        clock, phase = ValueTracker(DAWN), ValueTracker(0)
        self.add(world.all, beams)
        _, graph = plot_gauge(self, clock, show_plot=False)
        rates = rate_diagram(lambda: 0.52, lambda: 0.92, phase)
        add_rates(self, rates)
        schematic = graph_tag()
        self.at("The smooth line")
        self.play(Create(graph.axes), run_time=0.74)
        history = graph.path.copy().clear_updaters()
        self.play(Create(history), run_time=2.0, rate_func=linear)
        self.add(graph.tip)
        self.play(FadeIn(schematic), run_time=0.68)
        self.at("A real sensor")
        unknown = T("?", 68, GREY).set_opacity(0.68).move_to(xy(4.33, 1.15))
        spot = panel(0.35, 4.55, 0.65, 1.85, "#435375", 0.40)
        spot.set_z_index(1)
        history.set_z_index(2)
        graph.tip.set_z_index(2)
        unknown.set_z_index(3)
        self.play(FadeIn(unknown, shift=UP * 0.08), FadeIn(spot), run_time=1.24)
        self.at("follow it exactly")
        self.play(spot.animate.stretch(0.36, 0, about_edge=RIGHT),
                  Indicate(unknown, color=GREY, scale_factor=1.12), run_time=1.55)
        self.at("Use the model")
        self.play(FadeOut(spot), advance(phase, 2.4), run_time=2.4, rate_func=linear)
        self.at("oxygen up")
        self.play(Indicate(rates.add, color=GREEN, scale_factor=1.04),
                  advance(phase, 0.65), run_time=0.65)
        self.at("or down", lead=0.1)
        self.play(Indicate(rates.use, color=RED, scale_factor=1.04),
                  advance(phase, 1.4), run_time=1.4)
        self.at("Then investigate")
        self.play(unknown.animate.set_opacity(1).move_to(xy(4.33, 1.37)), run_time=1.54)
        self.finish()


class S12Rule(SpokenScene):
    def construct(self):
        world, beams = creek(), underwater_light()
        clock, phase, light = ValueTracker(DAWN), ValueTracker(0), ValueTracker(1)
        beams.add_updater(lambda mob: light_state(mob, light.get_value()))
        self.add(world.all, beams)
        level, graph = plot_gauge(self, clock)
        rates = rate_diagram(lambda: light.get_value() * 0.52, lambda: 0.92, phase)
        add_rates(self, rates)
        unknown = T("?", 68, GREY).move_to(xy(4.33, 1.37))
        self.add(unknown)
        self.at("Compare the green")
        self.play(advance(phase, 1.36), run_time=1.36, rate_func=linear)
        self.at("the red use")
        self.play(advance(phase, 1.21), run_time=1.21, rate_func=linear)
        self.at("judging the line")
        self.play(FadeOut(graph.all), FadeOut(graph.tag), run_time=1.04)
        self.at("In light")
        self.play(advance(phase, 2.17), run_time=2.17, rate_func=linear)
        self.at("In darkness")
        # The green arrow thins as its stream stops. Keep its silhouette for the closing transform.
        self.play(light.animate.set_value(0.03), FadeOut(rates.entering), advance(phase, 1.02),
                  run_time=1.02, rate_func=linear)
        self.play(FadeOut(VGroup(world.all, beams, level.body, level.labels, unknown,
                                 rates.labels, rates.leaving, level.timeline)),
                  advance(phase, 0.58), run_time=0.58)
        clause1, clause2 = S13End.LINE.split("; ")
        line1 = T(clause1 + ";", 39, TEXT, font=TITLE_FONT).move_to(xy(0, 0.40))
        line2 = T(clause2, 39, TEXT, font=TITLE_FONT).move_to(xy(0, -0.40))
        self.at("without the addition")
        self.play(ReplacementTransform(rates.add, line1), ReplacementTransform(rates.use, line2), run_time=0.87)
        self.finish()


class S13End(EndCard):
    LINE = "Photosynthesis adds oxygen in light; respiration uses oxygen day and night."
