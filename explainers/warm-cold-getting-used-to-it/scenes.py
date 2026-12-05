"""Why Skin Is Not a Thermometer.

Color map from the earlier film: blue for cool water, chilled skin and cool
sensors, teal for plain tap water, orange for warmth, gold for the nerve
pathway, purple for the brain, and white for equipment and neutral labels.
"""

from bp_parts import *
from bp_style import EndCard


ORANGE = "#FF9D62"


PURPLE = "#A888E0"


WHITE = "#F4F4F8"


FEELING_CENTER = np.array([1.66, 1.68, 0.0])


FEELING_RADIUS = 0.70


def point(x, y):
    return np.array([x, y, 0.0])


def tint(color, amount):
    return interpolate_color(ManimColor(BG), ManimColor(color), amount)


def path(start, segments, color, width=3, fill=None):
    drawing = VMobject(stroke_color=color, stroke_width=width)
    drawing.start_new_path(point(*start))
    for a, b, c in segments:
        drawing.add_cubic_bezier_curve_to(point(*a), point(*b), point(*c))
    if fill is not None:
        drawing.close_path()
        drawing.set_fill(fill, opacity=1)
    return drawing


def label(text, x, y, size=30, color=WHITE):
    return T(text, size=size, color=color).move_to(point(x, y))


def schematic():
    return scope_tag(size=28, color=WHITE).shift(DOWN * 0.12)


def brain():
    outline = path(
        (-1.25, 1.56),
        [((-1.58, 2.04), (-1.18, 2.65), (-0.67, 2.71)),
         ((-0.43, 3.20), (0.37, 3.32), (0.92, 3.10)),
         ((1.38, 3.48), (2.22, 3.46), (2.64, 3.13)),
         ((3.22, 3.38), (4.10, 3.06), (4.24, 2.67)),
         ((4.87, 2.47), (4.89, 1.79), (4.43, 1.53)),
         ((4.24, 1.18), (3.77, 1.08), (3.22, 1.13)),
         ((3.04, 0.72), (2.49, 0.62), (2.05, 0.89)),
         ((1.80, 0.73), (1.51, 0.66), (1.14, 0.76)),
         ((0.72, 0.73), (0.22, 0.92), (0.06, 1.10)),
         ((-0.55, 1.03), (-1.09, 1.23), (-1.25, 1.56))],
        PURPLE, 3.5, tint(PURPLE, 0.43),
    )
    folds = VGroup(
        path((-0.67, 2.71), [((-0.77, 2.56), (-0.77, 2.38), (-0.60, 2.24)),
                             ((-0.41, 2.09), (-0.56, 1.95), (-0.79, 1.91))], PURPLE),
        path((-1.10, 1.62), [((-0.86, 1.73), (-0.60, 1.69), (-0.50, 1.47))], PURPLE),
        path((4.24, 2.67), [((4.10, 2.46), (3.80, 2.57), (3.76, 2.34)),
                            ((3.75, 2.17), (4.06, 2.21), (4.10, 1.99))], PURPLE),
        path((4.43, 1.53), [((4.25, 1.63), (4.08, 1.61), (3.96, 1.51))], PURPLE),
    ).set_stroke(opacity=0.56).set_z_index(1)
    return VGroup(outline, folds)


def nerve():
    rail = path(
        (0.87, -1.40),
        [((0.78, -0.89), (1.59, -0.75), (1.58, -0.21)),
         ((1.57, 0.23), (1.15, 0.46), (1.28, 0.81))],
        GOLD, 10,
    )
    return rail.set_stroke(opacity=0.70)


def messages(rail, color, times, runtime, travel=0.85):
    """Send each visible message along the existing nerve in the specified time window."""
    packet = VGroup()
    for _ in times:
        packet.add(VGroup(
            Dot(radius=0.49, color=color, fill_opacity=0),
            Dot(radius=0.19, color=color),
        ))
    packet.set_z_index(rail.z_index)

    def advance(group, alpha):
        for signal, start in zip(group, times):
            progress = (alpha * runtime - start) / travel
            signal.move_to(rail.point_from_proportion(np.clip(progress, 0, 1)))
            envelope = np.clip(min(progress, 1 - progress) * 7, 0, 1)
            signal[0].set_fill(opacity=0.36 * envelope)
            signal[1].set_fill(opacity=envelope)

    advance(packet, 0.0)
    return UpdateFromAlphaFunc(packet, advance, run_time=runtime, rate_func=linear,
                               introducer=True, remover=True)


def water_bowl(color, x=0.4, y=-2.05, width=5.35, height=1.76):
    surface = Ellipse(width=width, height=height * 0.48, stroke_color=color,
                      stroke_width=3.4, fill_color=tint(color, 0.59), fill_opacity=1)
    front = path(
        (-1, 0),
        [((-0.92, -0.65), (-0.64, -1), (-0.42, -1)),
         ((-0.18, -1.10), (0.18, -1.10), (0.42, -1)),
         ((0.64, -1), (0.92, -0.65), (1, 0)),
         ((0.65, -0.43), (-0.65, -0.43), (-1, 0))],
        WHITE, 2.7, tint(color, 0.40),
    ).stretch(width / 2, 0, about_point=ORIGIN).stretch(height * 0.575, 1, about_point=ORIGIN)
    sheen = VGroup(*[
        path((a, b), [((a + 0.23, b - 0.045), (c - 0.23, b - 0.045), (c, b))],
             color, 4)
        for a, b, c in [(-width * 0.39, 0.04, -width * 0.19), (width * 0.14, 0.07, width * 0.38)]
    ])
    return VGroup(surface, front, sheen).shift(point(x, y))


def ripple(x=0.54, y=-1.95, color=TEAL, width=2.5):
    ring = Ellipse(width=width, height=0.26, stroke_color=color, stroke_width=6).move_to(point(x, y))
    return ShowPassingFlash(ring, time_width=0.52)


def hand(color=BLUE, x=0.47, y=-0.83, height=2.63, flip=False):
    outline = path(
        (-0.47, 1.16),
        [((-0.17, 1.29), (0.30, 1.31), (0.57, 1.12)),
         ((0.55, 0.74), (0.45, 0.40), (0.56, 0.11)),
         ((0.64, -0.22), (0.52, -0.65), (0.49, -0.86)),
         ((0.43, -1.04), (0.23, -1.01), (0.23, -0.85)),
         ((0.20, -0.77), (0.24, -0.61), (0.21, -0.54)),
         ((0.15, -0.73), (0.18, -1.10), (0.00, -1.19)),
         ((-0.15, -1.24), (-0.21, -1.08), (-0.19, -0.92)),
         ((-0.19, -0.77), (-0.15, -0.59), (-0.17, -0.52)),
         ((-0.23, -0.76), (-0.28, -1.10), (-0.46, -1.09)),
         ((-0.60, -1.06), (-0.54, -0.78), (-0.51, -0.58)),
         ((-0.49, -0.42), (-0.50, -0.32), (-0.54, -0.37)),
         ((-0.68, -0.61), (-0.81, -0.73), (-0.92, -0.65)),
         ((-1.02, -0.55), (-0.85, -0.28), (-0.79, -0.15)),
         ((-0.66, 0.08), (-0.48, 0.13), (-0.47, 0.44)),
         ((-0.45, 0.66), (-0.49, 0.98), (-0.47, 1.16))],
        color, 3.6, tint(color, 0.73),
    )
    palm = path((-0.50, 0.10), [((-0.31, -0.12), (0.12, -0.22), (0.34, 0.02))], color, 2.5)
    drawing = VGroup(outline, palm).set_height(height)
    if flip:
        drawing.flip(UP)
    return drawing.move_to(point(x, y))


def thermometer(level, lift=None, brightness=None):
    x = -4.70

    def probe():
        ink = WHITE if brightness is None else tint(WHITE, brightness.get_value())
        shell = RoundedRectangle(width=1.23, height=2.10, corner_radius=0.24,
                                 stroke_color=ink, stroke_width=3, fill_color=tint(ink, 0.10),
                                 fill_opacity=1).move_to(point(x, -1.06))
        slot = RoundedRectangle(width=0.61, height=1.58, corner_radius=0.12,
                                stroke_width=0, fill_color=tint(ink, 0.27),
                                fill_opacity=1).move_to(shell)
        height = level.get_value() * 1.41
        bar = RoundedRectangle(width=0.43, height=height, corner_radius=0.085, stroke_width=0,
                               fill_color=ink, fill_opacity=1).move_to(point(x, -1.77 + height / 2))
        body = VGroup(shell, slot, bar)
        return body if lift is None else body.shift(UP * lift.get_value())

    return VGroup(always_redraw(probe), water_bowl(TEAL, x, -2.18, 2.0, 0.66))


def small_thermometer_label(thermo):
    return place_label(T("thermometer", size=28, color=WHITE), thermo, dirs=(UP,), buff=0.68)


def feeling_meter(value=None):
    meter = dial(value if value is not None else ValueTracker(0.5), center=FEELING_CENTER,
                 radius=FEELING_RADIUS, color=WHITE, fmt="{:.0f}")
    meter.remove(meter[3])  # The pipeline supplies the live needle for qualitative readings.
    if value is None:
        meter.remove(meter[1], meter[2])
    return meter.add(label("Cool", 0.16, 1.53, 28, BLUE),
                     label("In-between", 1.66, 1.29, 28),
                     label("Warm", 3.19, 1.53, 28, ORANGE)).set_z_index(2)


def skin_patch():
    tissue = path(
        (-1.45, -0.82),
        [((-0.94, -0.55), (-0.31, -0.88), (0.39, -0.68)),
         ((1.63, -0.30), (2.03, -0.58), (2.55, -0.82)),
         ((2.63, -1.19), (2.67, -1.68), (2.44, -1.94)),
         ((1.46, -2.16), (-0.57, -2.19), (-1.41, -1.91)),
         ((-1.67, -1.62), (-1.65, -1.16), (-1.45, -0.82))],
        WHITE, 2.5, tint(PURPLE, 0.49),
    )
    surface = path((-1.44, -0.93),
                   [((-0.94, -0.68), (-0.31, -1.00), (0.39, -0.80)),
                    ((1.63, -0.43), (2.03, -0.71), (2.52, -0.93))],
                   PURPLE, 5)
    origin = point(0.87, -1.40)
    ends = ([(-1.07, -1.33), (-0.65, -1.53), (-0.25, -1.37)],
            [(1.52, -1.23), (1.87, -1.42), (2.22, -1.30)])
    branches = VGroup(*[Line(point(*end), origin, color=GOLD, stroke_width=2.8)
                        for group in ends for end in group]).set_opacity(0.75)
    blue, warm = [VGroup(*[Dot(point(*end), radius=0.117, color=color) for end in group])
                  for color, group in zip((BLUE, ORANGE), ends)]
    return VGroup(tissue, surface, branches, blue, warm)


def drink():
    return path(
        (-0.72, 0),
        [((-0.61, -0.30), (-0.62, -1.24), (-0.43, -1.32)),
         ((-0.20, -1.40), (0.20, -1.40), (0.43, -1.32)),
         ((0.62, -1.24), (0.61, -0.30), (0.72, 0)),
         ((0.44, 0.21), (-0.44, 0.21), (-0.72, 0))],
        BLUE, 4, tint(BLUE, 0.63),
    ).move_to(point(-2.35, -2.05))


def sock():
    return path(
        (-0.59, 0.96),
        [((-0.27, 1.04), (0.45, 1.02), (0.65, 0.91)),
         ((0.57, 0.44), (0.48, 0.00), (0.64, -0.18)),
         ((0.82, -0.39), (1.46, -0.42), (1.65, -0.66)),
         ((1.90, -1.10), (1.35, -1.30), (0.92, -1.22)),
         ((0.44, -1.11), (0.13, -1.01), (-0.46, -1.00)),
         ((-0.96, -0.97), (-0.92, -0.59), (-0.77, -0.20)),
         ((-0.65, 0.08), (-0.71, 0.74), (-0.59, 0.96))],
        WHITE, 4, tint(WHITE, 0.45),
    ).set_height(2.58).move_to(point(0.76, -1.52))


WARM_GAPS = (0.32, 0.44, 0.66, 0.97, 1.45, 1.45)


WARM_TIMES = tuple(np.cumsum((0, *WARM_GAPS))[:-1])


def adaptation_plot(progress):
    axis = Plot(box=(3.67, 6.27, -1.96, -0.27), xr=(0, WARM_TIMES[-1]), yr=(0, 3.45),
                yticks=((0, "0"),), size=28, color=GREY, stroke=2.5)

    def response(t):
        return np.interp(t, WARM_TIMES, 1 / np.array(WARM_GAPS))

    def response_area():
        end = max(progress.get_value(), 0.001)
        top = [axis.pt(t, response(t)) for t in np.linspace(0, end, 40)]
        return Polygon(axis.pt(0, 0), *top, axis.pt(end, 0), stroke_width=0,
                       fill_color=ORANGE, fill_opacity=0.37)

    line = axis.live_curve(response, progress, color=ORANGE, width=6)
    return axis, VGroup(always_redraw(response_area), line)


def clock_ring(seconds, center, radius, color, width=0):
    ring, run = countdown(seconds, center=center, radius=radius, color=color)
    ring[0].set_fill(opacity=0)
    if width:
        progress = run.mobject
        ring.remove(ring[1])
        ring.add(always_redraw(lambda: AnnularSector(
            inner_radius=radius - width, outer_radius=radius,
            start_angle=PI / 2, angle=max(TAU * progress.get_value(), 0.001),
            color=color, stroke_width=0, fill_opacity=1,
        ).shift(center)))
    return ring, run


def hand_with_sensors():
    drawing = hand(y=DIPPED)
    drawing[0].set_fill(interpolate_color(ManimColor(BLUE), ManimColor(WHITE), 0.30))
    drawing.add(VGroup(*[
        Dot(point(x, y), radius=0.087, color=color, stroke_width=1.75, stroke_color=WHITE)
        for x, y, color in ((0.09, -1.59, BLUE), (0.45, -1.70, ORANGE),
                            (0.70, -1.45, BLUE), (0.54, -1.21, ORANGE))
    ]))
    return drawing.scale(1.06, about_point=point(0.49, -1.98))


def three_bowls():
    towel = path(
        (-6.35, -2.43),
        [((-3.6, -2.49), (3.6, -2.49), (6.35, -2.43)),
         ((6.52, -2.64), (6.52, -2.92), (6.35, -3.10)),
         ((2.57, -3.17), (-2.57, -3.17), (-6.35, -3.10)),
         ((-6.52, -2.92), (-6.52, -2.64), (-6.35, -2.43))],
        WHITE, 2.5, tint(WHITE, 0.33),
    )
    fold = Line(point(-6.04, -2.94), point(6.04, -2.94), color=WHITE, stroke_width=2).set_opacity(0.55)
    positions = (-4.35, 0.0, 4.35)
    colors = (BLUE, TEAL, ORANGE)
    bowls = VGroup(*[water_bowl(c, x, -1.81, 3.60, 1.47) for c, x in zip(colors, positions)])
    names = VGroup(*[label(word, x, -3.08, 30) for x, word in zip(positions, ("Cool", "Middle", "Warm"))])
    mat = VGroup(towel, fold).stretch(0.85, 1, about_point=point(0, -2.43))
    return mat.shift(UP * 0.25).set_z_index(-1), bowls, names


def two_hands(dip=False):
    y = -1.10 if dip else -0.54
    return VGroup(hand(WHITE, -0.75, y, 1.96), hand(WHITE, 0.75, y, 1.96, flip=True))


def starting_lines():
    return VGroup(
        path((-0.80, -0.66), [((-0.80, -0.11), (0.44, 0.24), (1.20, 0.80))], GOLD, 6),
        path((0.80, -0.66), [((0.80, -0.10), (1.21, 0.12), (1.58, 0.82))], GOLD, 6),
    ).set_stroke(opacity=0.72)


COOL_FEELING = 0.13
MILD_FEELING = 0.53
WARM_FEELING = 0.87
TAP_LEVEL = 0.53
WARM_LEVEL = 0.83
DIPPED = -1.07


def tap_name():
    return label("plain tap water", 0.4, -3.48)


def steady_name():
    return label("steady warm water", 0.4, -3.48)


def feeling_name(words, color=WHITE):
    return label(words, 1.66, 2.78, 30, color)


def cold_air():
    return VGroup(*[
        path((x, y), [((x + .25, y + .04), (x + .42, y + .19), (x + .69, y + .14))], BLUE, 4)
        for x, y in ((-1.8, -.08), (-1.41, -.47), (-1.77, -.86))
    ])


def predict_card():
    card = question_card("Did skin sensors turn off?", ("Turned off", "Still active"),
                         y=2.92, left=-6.47, max_w=5.02, size=36, chip_size=30,
                         color=WHITE, chips_at=point(-4.38, 1.55))
    for choice in card.chips:
        choice[0].stretch_to_fit_width(3.66).set_fill(WHITE, opacity=.27)
        marker = Circle(radius=0.085, color=WHITE, stroke_width=2.5).next_to(choice, LEFT, buff=0.20)
        choice.add(marker)
    return card


def prediction_world(value):
    cutaway = skin_patch()
    cutaway[2].set_opacity(0)
    return VGroup(water_bowl(ORANGE), cutaway, brain(),
                  feeling_meter(value), steady_name())


def ear_and_hum(changed=False):
    ear = path(
        (0.36, -1.56),
        [((0.15, -0.91), (0.51, -0.62), (1.11, -0.68)),
         ((1.76, -0.75), (1.60, -1.38), (1.28, -1.66)),
         ((1.02, -1.88), (1.07, -2.40), (0.68, -2.46)),
         ((0.31, -2.50), (0.29, -2.20), (0.40, -1.97))],
        WHITE, 4, tint(WHITE, 0.48),
    )
    fold = path((0.62, -1.48), [((0.41, -1.01), (1.35, -0.82), (1.18, -1.32)),
                               ((1.03, -1.51), (0.88, -1.52), (0.87, -1.83))], WHITE, 3)
    origin = point(-3.56, -1.65)
    radii = (0.63, 1.30, 2.43) if changed else (0.69, 1.43, 2.17)
    rings = VGroup(*[Arc(radius=r, start_angle=-0.50, angle=1.0, arc_center=origin,
                         color=WHITE, stroke_width=4.5) for r in radii])
    fridge = RoundedRectangle(width=1.20, height=2.16, corner_radius=0.16, color=WHITE,
                              stroke_width=3, fill_color=tint(WHITE, 0.33), fill_opacity=1)
    fridge.move_to(point(-4.15, -1.68))
    divider = Line(point(-4.74, -1.32), point(-3.56, -1.32), color=WHITE, stroke_width=2.5)
    handle = Line(point(-4.43, -1.61), point(-4.43, -2.04), color=WHITE, stroke_width=5)
    return VGroup(VGroup(ear, fold), rings, VGroup(fridge, divider, handle))


def terminal_pulse(sensors, color):
    return LaggedStart(*[Flash(dot, color=color, line_length=0.12, flash_radius=0.21,
                               num_lines=6, line_stroke_width=2.5, run_time=0.46)
                         for dot in sensors], lag_ratio=0.21)


def sensor_regions(patch):
    return VGroup(*[
        Ellipse(width=1.48, height=.88, stroke_width=0, fill_color=color, fill_opacity=.66)
        .move_to(sensors)
        for sensors, color in ((patch[3], BLUE), (patch[4], ORANGE))
    ]).set_z_index(1)


def observations():
    grid = VGroup(*[
        Line(point(x - 1.24, y), point(x + 1.24, y), color=WHITE, stroke_width=2)
        for x, y in [(-4.48, 1.05), (-4.48, 0.59), (-4.48, 0.13), (-4.48, -0.33)]
    ], *[Line(point(x, -0.33), point(x, 1.05), color=WHITE, stroke_width=2)
         for x in (-5.72, -4.85, -3.98, -3.24)])
    backing = Rectangle(width=2.48, height=1.38, stroke_width=0,
                        fill_color=tint(WHITE, .20), fill_opacity=1).move_to(grid)
    return VGroup(backing, grid)


def middle_question():
    return label("?", 1.32, -3.16, 38, GOLD)


def middle_bracket():
    return VGroup(Line(point(-1.43, -0.59), point(-1.95, -0.59), color=GOLD, stroke_width=3),
                  Line(point(-1.95, -0.59), point(-1.95, -1.30), color=GOLD, stroke_width=3),
                  Line(point(-1.43, -1.30), point(-1.95, -1.30), color=GOLD, stroke_width=3))


class S00Hook(SpokenScene):
    def construct(self):
        basin, track, mind = water_bowl(TEAL), nerve(), brain()
        skin = hand(y=-0.61)
        question = label("?", -3.65, 1.48, 120, GOLD)
        self.add(basin, track, skin, mind, question, schematic())

        self.at("why can plain water")
        self.play(skin.animate.shift(DOWN * 0.13),
                  question.animate.set_color(WHITE), run_time=1.2)
        self.at("warm to cold hands")
        self.play(ripple(), FadeIn(tap_name()), run_time=1.20)

        self.at("wash chilly hands")
        self.play(skin.animate.move_to(hand(y=DIPPED)), ripple(),
                  messages(track, GOLD, (0.58, 1.57, 2.59), 3.2))
        self.at("surprisingly warm")
        warm = label("Warm", 1.66, 1.96, 45)
        self.play(messages(track, ORANGE, (0, .58), 1.85),
                  Succession(Wait(.63), AnimationGroup(
                      mind[0].animate(run_time=.63).set_fill(tint(ORANGE, .36)),
                      FadeIn(warm, run_time=.44))))

        self.at("does skin measure")
        probe = thermometer(ValueTracker(TAP_LEVEL))
        self.play(FadeOut(warm), mind[0].animate.set_fill(tint(PURPLE, .50)),
                  question.animate.set_color(GOLD), run_time=.85)
        self.at("like a thermometer")
        self.play(FadeIn(probe), run_time=1.0)
        self.at("let us trace")
        self.play(FadeOut(question), FadeOut(probe),
                  messages(track, GOLD, (.13, .84, 1.57), 2.65))
        self.finish()


class S01Title(TitleCard):
    TITLE = "Why Skin Is Not a Thermometer"
    LESSON = "Warm, Cold and Getting Used to It"

    def construct(self):
        basin, track, mind = water_bowl(TEAL), nerve(), brain()
        self.add(basin, track, hand(y=DIPPED), mind, schematic())
        title = fit_text(self.TITLE, size=48, min_size=48, max_w=4.9, max_lines=2,
                         color=WHITE, font=TITLE_FONT).move_to(point(-4.04, 2.06))
        self.add(title)
        self.play(messages(track, GOLD, (0, 1.01), 2.0), ripple(), run_time=2.0)


class S02ThermometerVsSkin(SpokenScene):
    def construct(self):
        basin, track, mind = water_bowl(TEAL), nerve(), brain()
        skin, sensors = hand(y=DIPPED), hand_with_sensors()
        lit_skin = hand(y=DIPPED)
        lit_skin[0].set_fill(sensors[0].get_fill_color())
        level, lift, brightness = ValueTracker(.18), ValueTracker(0), ValueTracker(1)
        thermo = thermometer(level, lift, brightness)
        sample = thermo[-1]
        sample.become(water_bowl(BLUE, -4.70, -2.18, 2.0, .66))
        name = small_thermometer_label(thermo)
        self.add(basin, track, skin, mind, thermo, schematic())

        self.at("once its reading settles")
        self.play(lift.animate.set_value(.49), run_time=.34)
        self.play(Transform(sample, water_bowl(TEAL, -4.70, -2.18, 2.0, .66)),
                  lift.animate.set_value(0), run_time=.45)
        self.play(level.animate.set_value(TAP_LEVEL), run_time=.72)
        self.at("a thermometer gives")
        self.play(FadeIn(name), run_time=.58)
        self.at("a number for")
        self.play(FadeOut(name), lift.animate.set_value(.49), run_time=.37)
        self.play(Transform(sample, water_bowl(ORANGE, -4.70, -2.18, 2.0, .66)),
                  lift.animate.set_value(0), level.animate.set_value(WARM_LEVEL), run_time=.63)
        self.play(lift.animate.set_value(.49), run_time=.37)
        self.play(Transform(sample, water_bowl(TEAL, -4.70, -2.18, 2.0, .66)),
                  lift.animate.set_value(0), run_time=.49)
        self.play(level.animate.set_value(TAP_LEVEL), FadeIn(name), run_time=.90)

        self.at("skin works in")
        self.play(FadeOut(name), brightness.animate.set_value(.29),
                  Transform(skin, lit_skin), run_time=.92)
        self.at("skin covers your")
        self.play(Transform(skin, sensors[:2]), run_time=1.04)
        self.play(LaggedStart(*[GrowFromCenter(dot) for dot in sensors[2]], lag_ratio=.35),
                  run_time=.63)
        self.at("tiny sensors for")
        sensor_name = label("skin sensors", 3.87, -.85)
        self.play(FadeIn(sensor_name), terminal_pulse(sensors[2], WHITE), run_time=1.5)
        self.at("together your skin")
        value = ValueTracker(.48)
        meter = feeling_meter(value)
        self.play(FadeOut(sensor_name), FadeOut(thermo),
                  messages(track, GOLD, (.08, .90, 1.68), 2.73),
                  Succession(Wait(.67), FadeIn(feeling_name("brain"), run_time=.48)),
                  Succession(Wait(1.22), FadeIn(meter, run_time=.75)),
                  Succession(Wait(.82), mind[0].animate(run_time=1.26).set_fill(tint(PURPLE, .56))))
        self.finish()


class S03Thermoreceptors(SpokenScene):
    def construct(self):
        basin, track, mind = water_bowl(TEAL), nerve(), brain()
        skin = hand_with_sensors()
        mind[0].set_fill(tint(PURPLE, .56))
        brain_name = feeling_name("brain")
        meter = feeling_meter(ValueTracker(.48))
        patch = skin_patch()
        group_name = label("thermoreceptors", .40, -3.42, 34)
        cool = label("cool sensors", -3.68, -.56, 30, BLUE)
        warm = label("warm sensors", 4.57, -.56, 30, ORANGE)
        route_name = label("nerve messages", 4.45, .19)
        self.add(basin, track, skin, mind, meter, brain_name, schematic())

        self.at("those tiny temperature sensors")
        track.set_z_index(2)
        self.play(FadeOut(basin), FadeOut(meter), FadeOut(brain_name),
                  ReplacementTransform(skin, patch), run_time=2.05)
        self.at("specialized nerve endings")
        self.play(LaggedStart(*[ShowPassingFlash(line.copy().set_stroke(width=6), time_width=.45)
                                for line in patch[2]], lag_ratio=.22),
                  patch[0].animate.set_fill(tint(PURPLE, .66)),
                  mind[0].animate.set_fill(tint(PURPLE, .34)), run_time=1.60)
        self.at("called thermoreceptors")
        self.play(FadeIn(group_name), run_time=.60)

        self.at("separate warm and cool")
        cool_region, warm_region = sensor_regions(patch)
        patch[2:].set_z_index(2)
        self.play(FadeIn(warm_region), terminal_pulse(patch[4], ORANGE),
                  patch[0].animate.set_fill(tint(PURPLE, .37)), FadeIn(warm), run_time=1.05)
        self.play(FadeOut(warm_region), FadeIn(cool_region),
                  terminal_pulse(patch[3], BLUE), FadeIn(cool), run_time=1.05)
        self.at("respond to different temperatures")
        self.play(FadeOut(cool_region), patch[0].animate.set_fill(tint(PURPLE, .49)), run_time=1.07)

        cup = drink()
        self.at("hold a chilly drink")
        self.play(FadeIn(cup, shift=RIGHT * .18), run_time=.97)
        self.at("cool sensors send")
        self.play(terminal_pulse(patch[3], BLUE),
                  messages(track, BLUE, (.12, .81), 1.48, travel=.67))
        self.at("along nerves to your brain")
        self.play(FadeIn(route_name), mind[0].animate.set_fill(tint(PURPLE, .59)),
                  messages(track, BLUE, (.05, .75), 1.56, travel=.73), run_time=1.56)

        bath = water_bowl(ORANGE)
        self.at("step into a warm bath")
        self.play(FadeOut(cool), ReplacementTransform(cup, bath), FadeOut(group_name),
                  mind[0].animate.set_fill(tint(PURPLE, .43)),
                  ripple(color=ORANGE), run_time=1.22)
        self.bring_to_front(patch)
        self.play(FadeIn(label("warm bath", .40, -3.42)), run_time=.40)
        self.at("warm sensors send")
        self.play(terminal_pulse(patch[4], ORANGE),
                  messages(track, ORANGE, (.16, .79, 1.47), 2.38),
                  Succession(Wait(.80), mind[0].animate(run_time=1.22).set_fill(tint(PURPLE, .59))))
        self.finish()


class S04BrainCompares(SpokenScene):
    def construct(self):
        track, mind, patch = nerve(), brain(), skin_patch()
        mind[0].set_fill(tint(PURPLE, .59))
        basin = water_bowl(ORANGE)
        route_name = label("nerve messages", 4.45, .19)
        bath_name = label("warm bath", .40, -3.42)
        warm_sensor_name = label("warm sensors", 4.57, -.56, 30, ORANGE)
        skin = hand(y=-.80)
        thermo = thermometer(ValueTracker(TAP_LEVEL))
        therm_name = small_thermometer_label(thermo)
        track.set_z_index(2)
        self.add(basin, track, mind, patch, route_name, bath_name, warm_sensor_name, schematic())

        self.at("those nerve messages")
        self.play(messages(track, GOLD, (.04, .98), 1.90))
        self.at("carry exact degrees")
        self.play(FadeOut(route_name), FadeOut(bath_name), FadeOut(warm_sensor_name),
                  FadeIn(thermo), FadeIn(therm_name), run_time=.76)
        self.at("recent temperatures change")
        air = cold_air()
        self.play(FadeOut(basin), ReplacementTransform(patch, skin),
                  FadeIn(air, shift=RIGHT * .18), run_time=1.42)
        track.set_z_index(0)
        self.at("the signals your skin sends")
        self.play(messages(track, BLUE, (.04, .78), 1.70))
        self.at("your brain builds")
        value = ValueTracker(COOL_FEELING)
        feel = feeling_meter(value)
        name = label("feeling from skin signals", -3.76, 2.11, 29)
        self.play(FadeIn(feel), mind[0].animate.set_fill(tint(PURPLE, .43)), run_time=.88)
        self.play(FadeIn(name), messages(track, BLUE, (0, .82), 1.76))

        tap = water_bowl(TEAL)
        self.at("plain tap water")
        self.play(FadeIn(tap), FadeOut(air), run_time=.53)
        self.bring_to_front(skin)
        self.play(skin.animate.move_to(hand(y=DIPPED)), ripple(), run_time=1.13)
        self.at("changing its signals")
        self.play(messages(track, GOLD, (.02, .37, .77, 1.21), 2.03))
        self.at("then feel warm")
        self.play(value.animate.set_value(WARM_FEELING),
                  swap(name, feeling_name("Can feel warm"), 1.20),
                  mind[0].animate.set_fill(tint(PURPLE, .59)), run_time=1.29)
        self.finish()


class S05SensoryAdaptation(SpokenScene):
    def construct(self):
        basin, track, mind = water_bowl(TEAL), nerve(), brain()
        mind[0].set_fill(tint(PURPLE, .59))
        skin = hand(y=DIPPED)
        level, value = ValueTracker(TAP_LEVEL), ValueTracker(WARM_FEELING)
        thermo, feel = thermometer(level), feeling_meter(value)
        therm_name = small_thermometer_label(thermo)
        status, water_name = feeling_name("Can feel warm"), steady_name()
        self.add(basin, track, skin, mind, feel, status, thermo, therm_name, schematic())

        self.at("the messages from your skin")
        self.play(Transform(basin, water_bowl(ORANGE)),
                  Transform(thermo[-1], water_bowl(ORANGE, -4.70, -2.18, 2.0, .66)),
                  level.animate.set_value(WARM_LEVEL), Transform(skin, hand(ORANGE, y=DIPPED)),
                  FadeOut(status), run_time=1.53)
        self.at("can change even when")
        self.play(FadeIn(water_name), ripple(color=ORANGE),
                  messages(track, ORANGE, (0, .32, .68, 1.04, 1.40, 1.76, 2.12), 3.22))

        self.at("over time your nerves")
        clock, run = clock_ring(5.0, center=point(-3.23, -.89), radius=.62, color=WHITE)
        progress = ValueTracker(0)
        axes, curve = adaptation_plot(progress)
        self.play(FadeIn(clock), Create(axes), run_time=.46)
        self.add(curve)
        self.play(run, progress.animate.set_value(WARM_TIMES[-1]),
                  messages(track, ORANGE, WARM_TIMES, 5.0), rate_func=linear, run_time=5.0)

        self.at("that shift is called")
        name = label("sensory adaptation", 4.93, -2.49, 28)
        self.play(FadeOut(clock), FadeIn(name),
                  messages(track, ORANGE, (0, 1.3), 2.54))
        self.at("during a one")
        self.play(messages(track, ORANGE, (.04, 1.37), 2.30), ripple(color=ORANGE),
                  mind[0].animate(run_time=2.30).set_fill(tint(PURPLE, .33)))
        self.at("often feels milder")
        self.play(value.animate.set_value(MILD_FEELING),
                  mind[0].animate.set_fill(tint(PURPLE, .43)),
                  Succession(Wait(.45), FadeIn(feeling_name("Often feels milder"), run_time=.65)),
                  run_time=1.28)
        self.finish()


class S06OtherSenses(SpokenScene):
    def construct(self):
        basin, track, mind = water_bowl(ORANGE), nerve(), brain()
        skin = hand(ORANGE, y=DIPPED)
        feel = feeling_meter(ValueTracker(MILD_FEELING))
        thermo = thermometer(ValueTracker(WARM_LEVEL))
        thermo[-1].become(water_bowl(ORANGE, -4.70, -2.18, 2.0, .66))
        progress = ValueTracker(WARM_TIMES[-1])
        axes, curve = adaptation_plot(progress)
        plot_name = label("sensory adaptation", 4.93, -2.49, 28)
        water_name, status = steady_name(), feeling_name("Often feels milder")
        therm_name = small_thermometer_label(thermo)
        self.add(basin, track, skin, mind, feel, thermo, therm_name, water_name, status,
                 axes, curve, plot_name, schematic())

        self.at("sensory adaptation is")
        self.play(messages(track, ORANGE, (.03, 1.36), 2.65))
        self.at("skin temperature")
        self.play(FadeOut(thermo), FadeOut(therm_name), FadeOut(feel), FadeOut(status),
                  FadeOut(axes), FadeOut(curve), FadeOut(plot_name), run_time=.85)
        footwear = sock()
        self.at("across other senses")
        self.play(ReplacementTransform(VGroup(basin, skin), footwear),
                  FadeOut(water_name), run_time=1.88)
        sock_name = label("socks on feet", .76, -3.25, 32)
        self.at("socks resting on your feet")
        self.play(FadeIn(sock_name, run_time=.45),
                  messages(track, GOLD, (0, .48, 1.22), 1.87, travel=.65))
        hum = ear_and_hum()
        self.at("the hum of a fridge")
        self.play(FadeOut(sock_name), run_time=.30)
        self.play(ReplacementTransform(footwear, hum[0]),
                  FadeIn(hum[2]), Create(hum[1]), run_time=.91)
        hum_name = label("fridge hum", -4.15, -3.15, 32)
        self.play(FadeIn(hum_name), run_time=.43)
        self.at("you can stop noticing")
        notice = label("can fade from notice", -3.89, .46, 30)
        self.play(FadeIn(notice), messages(track, tint(GOLD, .72), (.04, 1.34), 2.5))
        self.at("until something changes")
        self.play(Transform(hum[1], ear_and_hum(changed=True)[1]),
                  FadeOut(notice), messages(track, GOLD, (.22,), 1.50, travel=1.12),
                  mind[0].animate.set_fill(tint(PURPLE, .59)))
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        old = ear_and_hum(changed=True)
        hum_name = label("fridge hum", -4.15, -3.15, 32)
        track, mind = nerve(), brain()
        mind[0].set_fill(tint(PURPLE, .59))
        value = ValueTracker(WARM_FEELING)
        basin, patch, _, feel, water_name = prediction_world(value)
        card = predict_card()
        for choice in card.chips:
            choice[0].set_fill(opacity=0)
        self.add(*old, track, mind, hum_name, schematic())

        self.at("now picture your skin sensors")
        self.play(FadeOut(track), FadeOut(old[1]), FadeOut(old[2]), FadeOut(hum_name),
                  ReplacementTransform(old[0], patch), FadeIn(basin), run_time=1.58)
        self.bring_to_front(patch)
        self.at("steady warm water")
        self.play(FadeIn(water_name), FadeIn(feel), ripple(color=ORANGE), run_time=.80)
        self.at("starts to feel milder")
        self.play(value.animate.set_value(MILD_FEELING),
                  mind[0].animate.set_fill(tint(PURPLE, .43)), run_time=1.36)
        self.at("pause and make a guess")
        self.play(FadeIn(card.question), run_time=.75)
        self.at("sensors turn off")
        self.play(FadeIn(card.chips[0]), run_time=.65)
        self.at("still active and ready")
        self.play(FadeIn(card.chips[1]), run_time=.63)
        self.at("for a change")
        self.play(*[choice[0].animate.set_fill(opacity=.27) for choice in card.chips],
                  rate_func=rate_functions.ease_in_quart, run_time=1.83)
        self.finish()


class S08PredictPause(PredictPause):
    SECONDS = 4.5

    def construct(self):
        self.add(prediction_world(ValueTracker(MILD_FEELING)), predict_card(), schematic())
        self.wait(self.SECONDS)


class S09Reveal(SpokenScene):
    def construct(self):
        value = ValueTracker(MILD_FEELING)
        basin, patch, mind, feel, water_name = prediction_world(value)
        card, track = predict_card(), nerve()
        off, active = card.chips
        progress = ValueTracker(0)
        axes, curve = adaptation_plot(progress)
        self.add(basin, patch, mind, feel, water_name, card, schematic())

        self.at("they did not turn off")
        active[0].set_fill(GOLD, opacity=.63).set_stroke(GOLD)
        active[2].set_fill(GOLD, opacity=1)
        off[0].set_fill(WHITE, opacity=.08).set_stroke(opacity=.48)
        off[1].set_color(GREY)
        off[2].set_stroke(opacity=.48)
        self.play(terminal_pulse(patch[4], ORANGE), run_time=1.04)
        self.at("at a steady gentle temperature")
        self.play(FadeIn(track), patch[2].animate.set_opacity(.72),
                  messages(track, ORANGE, (.16, .50, .84, 1.22), 1.92))
        self.at("the sensors respond less")
        self.play(FadeOut(card), Create(axes), run_time=.46)
        self.add(curve)
        self.play(progress.animate.set_value(WARM_TIMES[-1]),
                  messages(track, ORANGE, WARM_TIMES, 4.60, travel=.70),
                  rate_func=linear, run_time=4.60)
        self.at("because those sensors stay active")
        response = label("response drops,\nkeeps going", 4.86, -2.66, 29)
        self.play(FadeIn(response), messages(track, ORANGE, (.07, 1.39), 2.47))

        self.at("pick up a change")
        self.play(Transform(basin, water_bowl(TEAL)), ripple(),
                  FadeOut(response), FadeOut(axes), FadeOut(curve),
                  swap(water_name, tap_name(), 1.10), run_time=1.22)
        self.at("a fresh change")
        self.play(messages(track, GOLD, (0, .32, .68, 1.13), 2.15),
                  value.animate.set_value(.39),
                  mind[0].animate.set_fill(tint(PURPLE, .59)))
        self.finish()


class S10ThreeBowlsSetup(SpokenScene):
    def construct(self):
        basin, patch, track, mind = water_bowl(TEAL), skin_patch(), nerve(), brain()
        patch[2].set_opacity(.72)
        mind[0].set_fill(tint(PURPLE, .59))
        feel, water_name = feeling_meter(ValueTracker(.39)), tap_name()
        towel, bowls, names = three_bowls()
        hands, lines = two_hands(), starting_lines()
        self.add(basin, patch, track, mind, feel, water_name, schematic())

        self.at("now you and your child")
        self.play(FadeOut(track), FadeOut(feel), ReplacementTransform(patch, hands),
                  mind[0].animate.set_fill(tint(PURPLE, .43)), run_time=2.06)
        self.at("skin acts like a thermometer")
        self.play(FadeIn(towel), Create(lines), run_time=1.56)
        self.bring_to_front(hands)
        self.at("three bowls of tap water")
        self.play(ReplacementTransform(basin, bowls[1]),
                  FadeIn(bowls[0], shift=RIGHT * .28), FadeIn(bowls[2], shift=LEFT * .28),
                  FadeOut(water_name), run_time=.89)
        self.play(FadeIn(names), run_time=.32)
        self.at("and a timer")
        clock, run = clock_ring(3.18, center=point(-4.48, .38), radius=.70, color=WHITE, width=.18)
        clock_name = place_label(T("timer", 30, WHITE), clock, dirs=(UP,), buff=.26)
        self.play(FadeIn(clock), FadeIn(clock_name), run_time=.35)
        self.play(run)
        chart = observations()
        chart_name = label("feeling words", -4.48, 1.52)
        self.play(FadeOut(clock_name), ReplacementTransform(clock, chart), run_time=.65)
        self.at("pick feeling words")
        self.play(FadeIn(chart_name), Indicate(chart[1], color=WHITE, scale_factor=1.025),
                  run_time=1.12)

        self.at("after the soak")
        self.play(FadeOut(chart_name), FadeOut(chart),
                  bowls[0][0].animate.set_fill(tint(BLUE, .91)),
                  bowls[2][0].animate.set_fill(tint(ORANGE, .91)),
                  ripple(-4.35, -1.74, BLUE, 2.7), ripple(4.35, -1.74, ORANGE, 2.7), run_time=1.05)
        self.at("predict how the middle bowl")
        self.play(FadeIn(middle_question()), ripple(0, -1.74, TEAL, 2.7),
                  bowls[0][0].animate.set_fill(tint(BLUE, .59)),
                  bowls[1][0].animate.set_fill(tint(TEAL, .95)),
                  bowls[2][0].animate.set_fill(tint(ORANGE, .59)), run_time=1.15)
        self.finish()


class S11FairCheckHandoff(SpokenScene):
    def construct(self):
        towel, bowls, names = three_bowls()
        bowls[1][0].set_fill(tint(TEAL, .95))
        hands, lines, mind = two_hands(), starting_lines(), brain()
        question = middle_question()
        self.add(towel, bowls, names, lines, hands, mind, question, schematic())

        self.at("this is everyday science")
        self.play(FadeOut(question), ripple(0, -1.74, TEAL, 2.7),
                  bowls[1][0].animate.set_fill(tint(TEAL, .59)), run_time=1.36)

        self.at("checking the middle bowl first")
        bracket, start = middle_bracket(), label("starting point", -3.75, -.93, 31)
        self.play(Transform(hands, two_hands(dip=True)),
                  ripple(-.71, -1.72, TEAL, 1.2), ripple(.71, -1.72, TEAL, 1.2),
                  run_time=1.06)
        self.at("gives a starting point")
        self.play(Create(bracket), FadeIn(start), run_time=.86)
        self.at("changing one thing")
        self.play(ShowPassingFlash(bowls[1][0].copy().set_fill(opacity=0).set_stroke(TEAL, 7),
                                   time_width=.5), run_time=1.34)
        self.at("makes a fair check")
        fair = label("fair check", -3.55, -.93, 31)
        question = label("?", 4.45, -.54, 68, GOLD)
        self.play(Transform(hands, two_hands()), FadeOut(bracket),
                  swap(start, fair), FadeIn(question), run_time=1.48)

        self.at("skin does not read")
        meter = feeling_meter()
        self.play(FadeOut(fair), FadeOut(question), FadeIn(meter),
                  messages(lines[0], GOLD, (.13, .98, 1.81), 2.54),
                  messages(lines[1], GOLD, (.35, 1.19, 2.02), 2.54, travel=.51))
        self.at("what your skin just felt")
        self.play(messages(lines[0], GOLD, (.08, .72, 1.56, 2.49), 3.64),
                  messages(lines[1], GOLD, (.30, 1.13, 1.86, 2.70), 3.64),
                  mind[0].animate.set_fill(tint(PURPLE, .57)))
        self.finish()


class S12End(EndCard):
    LINE = "Skin sensors adapt, so recent temperatures change what you feel."
