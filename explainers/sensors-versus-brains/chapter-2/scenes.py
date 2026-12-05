"""Chapter 2 of Seeing and Hearing: Sensors vs. Brains.

Colour map from Chapter 1's visual brief: slate ground, grey skull, purple
brain, cyan sound and amber nerve signals. Coral identifies the plug and its
disrupted signal. Study bars use the lesson's published percentages.
"""

from bp_parts import *
from bp_style import EndCard

CYAN = BLUE
AMBER = GOLD
PURPLE = "#A888E0"
CORAL = RED
SKULL = "#353A49"
BOOTH = "#2A303D"

HOOK_AT = np.array([-2.8, -0.07, 0.0])
RING_AT = np.array([-3.35, -0.02, 0.0])
CENTER_AT = np.array([0.0, -0.02, 0.0])
SETUP_AT = np.array([-1.59, -0.02, 0.0])
RING_SCALE = 0.67
OPEN_ACCURACY = 88
DAY_ONE = 47.3
OPEN_SIDE = 52.2
PLUGGED_SIDE = 36.7
ONE_DAY_CHANGE = -2


def p(x, y):
    return np.array([x, y, 0.0])


def outline(points, color, width, fill=None, opacity=1):
    path = VMobject(stroke_color=color, stroke_width=width)
    path.set_points_smoothly([p(*point) for point in points])
    if fill:
        path.close_path()
        path.set_fill(fill, opacity)
    return path


def outer_ear():
    rim = outline(
        [(-.23, .54), (-.55, .75), (-.77, .42), (-.74, -.12),
         (-.54, -.63), (-.24, -.64), (-.01, -.24), (-.06, .30), (-.23, .54)],
        GREY, 3.5, SKULL,
    )
    fold = outline(
        [(-.55, .39), (-.43, .49), (-.22, .32), (-.30, .01),
         (-.48, -.10), (-.35, -.32), (-.22, -.30)], GREY, 3.0,
    )
    bowl = Ellipse(width=.24, height=.31, stroke_width=2, stroke_color=GREY,
                   fill_color=BG, fill_opacity=1).move_to(p(-.13, -.12))
    ear = VGroup(rim, fold, bowl)
    ear.fold, ear.bowl = fold, bowl
    return ear


def eye():
    shape = Ellipse(width=.84, height=.48, color=GREY, stroke_width=3,
                    fill_color=TEXT, fill_opacity=.87)
    iris = Circle(radius=.153, color=CYAN, stroke_width=2,
                  fill_color=CYAN, fill_opacity=.8).shift(UP * .035)
    pupil = Dot(iris.get_center(), radius=.077, color=BG)
    return VGroup(shape, iris, pupil)


def foam_plug():
    body = RoundedRectangle(width=.67, height=.34, corner_radius=.16,
                            stroke_color=CORAL, stroke_width=3,
                            fill_color=CORAL, fill_opacity=.88)
    texture = VGroup(*[Dot(p(x, y), radius=.019, color="#742D34")
                       for x, y in [(-.13, .07), (-.02, -.07), (.08, .04), (.19, -.03)]])
    return VGroup(body, texture).rotate(.12)


def hearing_world(center=RING_AT, scale=RING_SCALE, ring=True, plugged=True):
    """Build the same skull, ears, pathways, plug and (optionally shown) speaker ring."""
    booth = Circle(radius=4.14, stroke_color=GREY, stroke_width=2.2,
                   stroke_opacity=.55, fill_color=BOOTH, fill_opacity=1)
    inner = Circle(radius=3.91, stroke_color=GREY, stroke_width=1.6, stroke_opacity=.27)
    positions = [4.14 * np.array([np.cos(i * TAU / 12), np.sin(i * TAU / 12), 0])
                 for i in range(12)]
    speakers = VGroup(*[Dot(loc, radius=.104, color=CYAN, stroke_width=2.4,
                            stroke_color=TEXT) for loc in positions])
    room = VGroup(booth, inner, speakers).set_z_index(-1)
    if not ring:
        room.set_opacity(0)

    skull = outline(
        [(0, 2.48), (1.15, 2.1), (1.75, 1.15), (1.82, -.32), (1.42, -1.65),
         (.69, -2.23), (0, -2.40), (-.69, -2.23), (-1.42, -1.65),
         (-1.82, -.32), (-1.75, 1.15), (-1.15, 2.1), (0, 2.48)],
        GREY, 4.5, SKULL,
    )
    inner_skull = Ellipse(width=3.16, height=4.23, stroke_color="#555E71",
                          stroke_width=2.2, fill_color="#212435", fill_opacity=1)
    brain_glow = Ellipse(width=3.27, height=3.47, stroke_width=0,
                         fill_color=PURPLE, fill_opacity=.17).shift(DOWN * .25)
    brain = outline(
        [(0, 1.32), (.68, 1.36), (1.21, .98), (1.37, .39), (1.31, -.22),
         (1.43, -.81), (1.18, -1.38), (.69, -1.69), (0, -1.59),
         (-.69, -1.69), (-1.18, -1.38), (-1.43, -.81), (-1.31, -.22),
         (-1.37, .39), (-1.21, .98), (-.68, 1.36), (0, 1.32)],
        PURPLE, 3.6, "#554673",
    )
    grooves = VGroup(outline([(0, 1.25), (-.06, .7), (.05, .05),
                              (-.05, -.72), (0, -1.57)], PURPLE, 2.2))
    for sign in (-1, 1):
        grooves.add(
            outline([(sign * x, y) for x, y in
                     [(.13, .88), (.53, .60), (.85, .76), (1.16, .51)]], PURPLE, 2),
            outline([(sign * x, y) for x, y in
                     [(.22, -.42), (.57, -.20), (.91, -.30), (1.19, -.11)]], PURPLE, 2),
            outline([(sign * x, y) for x, y in
                     [(.21, -1.05), (.60, -1.25), (.95, -.96), (1.25, -.97)]], PURPLE, 2),
        )
    grooves.set_stroke(opacity=.70)

    left_ear = outer_ear().shift(p(-1.72, -.13))
    right_ear = outer_ear().flip(UP, about_point=ORIGIN).shift(p(1.72, -.13))
    eyes = VGroup(eye().move_to(p(-.73, 1.87)), eye().move_to(p(.73, 1.87)))
    nerves = VGroup(*[
        outline([(sign * 1.84, -.25), (sign * 1.48, -.24),
                 (sign * 1.10, -.06), (sign * .62, .13)], AMBER, 4).set_opacity(.48)
        for sign in (-1, 1)
    ])
    if plugged:
        nerves[1].set_stroke(CORAL, width=3, opacity=.48)
    head = VGroup(left_ear, right_ear, skull, inner_skull, brain_glow, brain, grooves, eyes, nerves)
    # Keep the outer folds legible where the ear attaches to the skull.
    left_ear.set_z_index(2)
    right_ear.set_z_index(2)
    nerves.set_z_index(3)
    plug = foam_plug().move_to(p(2.11 if plugged else 2.98, -.25)).set_z_index(8)
    origin, unit = VectorizedPoint(ORIGIN), VectorizedPoint(RIGHT)
    world = VGroup(room, head, plug, origin, unit)
    world.scale(scale, about_point=ORIGIN).shift(center)
    world.room, world.speakers, world.head, world.plug = room, speakers, head, plug
    world.left_ear, world.eyes, world.nerves = left_ear, eyes, nerves
    world.origin, world.unit = origin, unit
    return world


def local(world, x, y):
    origin = world.origin.get_center()
    return origin + (world.unit.get_center()[0] - origin[0]) * p(x, y)


def plug_in(world):
    return AnimationGroup(
        world.plug.animate.move_to(local(world, 2.11, -.25)),
        world.nerves[1].animate.set_stroke(CORAL, width=3, opacity=.48),
    )


def plug_out(world):
    return AnimationGroup(
        world.plug.animate.move_to(local(world, 2.98, -.25)),
        world.nerves[1].animate.set_stroke(AMBER, width=4, opacity=.48),
    )


def wave_packet(source, target, progress, height=1.1, path=None):
    """Traveling wavefronts between the sound source and ear, drawn schematically."""
    if path is None:
        path = lambda progress: interpolate(source, target, progress)
    packet = VGroup()
    for i in range(3):
        u = progress * 1.26 - i * .13
        if not 0 < u < 1:
            continue
        center = path(u)
        tangent = path(min(1, u + .015)) - path(max(0, u - .015))
        normal = np.cross(OUT, tangent / np.linalg.norm(tangent))
        span = height * (.48 + .52 * u)
        a = center - normal * span / 2
        b = center + normal * span / 2
        visibility = min(1, u * 10, (1 - u) * 10) * (1 - i * .19)
        arc = ArcBetweenPoints(a, b, angle=-.9, color=CYAN, stroke_width=11)
        halo = arc.copy().set_stroke(width=27, opacity=.28 * visibility)
        arc.set_stroke(opacity=visibility)
        packet.add(halo, arc)
    return packet


def sound_route(world, speaker, side, target):
    """Route each schematic wavefront to its ear around the outside of the skull."""
    start_angle = speaker * TAU / 12
    ear_angle = -.10 if side == 1 else PI + .10
    turn = (ear_angle - start_angle + PI) % TAU - PI
    segments = max(1, int(abs(turn) * 8))
    route = [world.speakers[speaker].get_center()]
    route.extend(local(world, 3.13 * np.cos(angle), 3.13 * np.sin(angle))
                 for angle in np.linspace(start_angle, start_angle + turn, segments + 1))
    route.append(target)
    points = np.asarray(route)
    lengths = np.r_[0, np.cumsum(np.linalg.norm(np.diff(points, axis=0), axis=1))]

    def at_distance(fraction):
        distance = fraction * lengths[-1]
        return np.array([np.interp(distance, lengths, axis) for axis in points.T])

    return at_distance


def nerve_packet(path, progress, color=AMBER, strength=1):
    packet = VGroup()
    for i in range(3):
        u = progress * 1.28 - i * .14
        if 0 < u < 1:
            intensity = min(1, u * 8, (1 - u) * 8) * (1 - .21 * i)
            at = path.point_from_proportion(u)
            radius = (.23 - i * .041) * strength
            packet.add(Dot(at, radius=radius * 1.6, color=color).set_opacity(.27 * intensity),
                       Dot(at, radius=radius, color=color)
                       .set_opacity(intensity * min(1, strength + .2)))
    return packet


def listen(scene, world, speaker, seconds, blocked=False, sides=(-1, 1),
           spread=1.58, flash_radius=.37):
    """One burst. Each ear gets a wave packet and sends a nerve packet."""
    traveling = ValueTracker(0)
    speaker_dot = world.speakers[speaker]
    source = speaker_dot.get_center()
    flash = Circle(radius=flash_radius, stroke_width=5, color=CYAN,
                   fill_color=CYAN, fill_opacity=.72).move_to(source)

    routes = []
    for side in sides:
        is_plugged = side == 1 and blocked
        target = local(world, side * (2.21 if is_plugged else 1.92), -.25)
        routes.append((side, is_plugged, target, sound_route(world, speaker, side, target)))

    def packets():
        t = traveling.get_value()
        result = VGroup()
        if t < .34:
            result.add(flash.copy().scale(1 + t * 1.05)
                       .set_stroke(opacity=1 - t / .34).set_fill(opacity=.72 * (1 - t / .34)))
        for side, is_plugged, target, path in routes:
            lag = .19 if is_plugged else 0
            wave_time = (t - lag) / .68
            if 0 < wave_time < 1:
                height = interpolate(spread, .64, wave_time) if is_plugged else spread
                result.add(wave_packet(source, target, wave_time, height, path=path))
            signal_time = (t - lag - .43) / .40
            if 0 < signal_time < 1:
                path = world.nerves[0 if side == -1 else 1]
                color, strength = (CORAL, .58) if is_plugged else (AMBER, 1)
                result.add(nerve_packet(path, signal_time, color, strength))
                if signal_time >= .55:
                    reach = (signal_time - .55) / .45
                    at = path.get_end()
                    result.add(Circle(radius=interpolate(.18, .74, reach) * strength,
                                      stroke_color=color, stroke_width=5,
                                      stroke_opacity=.95 * (1 - reach) * strength,
                                      fill_color=color, fill_opacity=.44 * (1 - reach) * strength)
                               .move_to(at))
        return result.set_z_index(6)

    signals = always_redraw(packets)
    scene.add(signals)
    scene.play(traveling.animate.set_value(1), run_time=seconds, rate_func=linear)
    scene.remove(signals)


def ear_wave(scene, ear, source, seconds):
    target = ear.bowl.get_center()
    sweep = ValueTracker(0)
    waves = always_redraw(lambda: wave_packet(source, target, sweep.get_value(), height=1.08))
    scene.add(waves)
    scene.play(sweep.animate.set_value(1), run_time=seconds, rate_func=linear)
    scene.remove(waves)


def open_ear_clues(scene, world, seconds):
    listen(scene, world, 5, seconds, blocked=True, sides=(-1,))


def heading(text, color=TEXT, size=34):
    label = fit_text(text, max_w=6.16, size=size, min_size=28, color=color,
                     weight=BOLD).move_to(p(3.5, 3.13))
    # The web encoder puts the Hex mark in the upper-right corner.
    label.shift(LEFT * max(0, label.get_right()[0] - 5.92))
    return label


def room_heading(text):
    return T(text, size=30, color=CYAN).move_to(p(-3.35, 3.24))


def accuracy_plot():
    return Plot(box=(1.04, 6.08, -2.19, 2.35), xr=(0, 3), yr=(0, 100),
                yticks=[(0, "0%"), (50, "50%"), (100, "100%")], size=28)


def data_bar(plot, x, value, color, width=1.22):
    zero = plot.pt(x, 0)
    top = plot.pt(x, value)
    return Rectangle(width=width, height=abs(top[1] - zero[1]), stroke_color=color,
                     stroke_width=3, fill_color=color, fill_opacity=.7).move_to((top + zero) / 2)


def accuracy_bar(plot, x, value, text, color):
    bar = data_bar(plot, x, value, color, width=1.34)
    lab = T(text, size=28, color=color).move_to(p(bar.get_x(), -2.60))
    number = T(f"{value:g}%", size=34, color=color, weight=BOLD).next_to(bar, UP, buff=.16)
    return bar, lab, number


def accuracy_view(side_scores=False):
    plot = accuracy_plot()
    title = heading("Day 1 by side" if side_scores else "15 adults, overall accuracy")
    source = T("computed from study data", size=24, color=TEXT).move_to(p(3.45, 2.64))
    if side_scores:
        left = accuracy_bar(plot, .86, OPEN_SIDE, "Open side", CYAN)
        right = accuracy_bar(plot, 2.18, PLUGGED_SIDE, "Plugged side", CORAL)
    else:
        left = accuracy_bar(plot, .86, OPEN_ACCURACY, "Both ears open", CYAN)
        right = accuracy_bar(plot, 2.18, DAY_ONE, "Day 1", CORAL)
    return VGroup(plot, title, source), left, right


def setup_accuracy():
    plot = Plot(box=(3.1, 6.17, -1.68, 1.88), xr=(0, 1), yr=(0, 100),
                yticks=[(0, "0%"), (100, "100%")], size=28)
    bar = data_bar(plot, .52, OPEN_ACCURACY, CYAN, width=1.34)
    caption = T("Both ears open", size=28, color=CYAN).move_to(p(bar.get_x(), -2.14))
    number = T("88% correct", size=32, color=CYAN, weight=BOLD).next_to(bar, UP, buff=.17)
    title = T("15 adults", size=32, color=TEXT, weight=BOLD).move_to(p(4.55, 2.85))
    return VGroup(plot, title), (bar, caption, number)


def week_calendar():
    center = p(3.6, -.02)
    angles = [PI * .77 - i * TAU / 7 for i in range(7)]
    arc = Arc(radius=1.66, start_angle=angles[0], angle=-TAU * 6 / 7,
              arc_center=center, stroke_width=5, color=GREY, stroke_opacity=.55)
    days = VGroup()
    for i, angle in enumerate(angles, start=1):
        pos = center + 1.66 * p(np.cos(angle), np.sin(angle))
        day = Circle(radius=.22, color=CYAN, stroke_width=2.4,
                     fill_color=BOOTH, fill_opacity=1).move_to(pos)
        label_pos = center + 2.18 * p(np.cos(angle), np.sin(angle))
        label = T(str(i), size=28, color=TEXT).move_to(label_pos)
        days.add(VGroup(day, label))
    title = heading("One week")
    practice = T("Daily practice", size=31, color=CYAN).move_to(center)
    return arc, days, title, practice


def frequency_view(title, values):
    """Three schematic magnitudes. Height represents loudness by frequency bin."""
    plot = Plot(box=(1.1, 6.25, -1.88, 2.15), xr=(0, 4), yr=(0, 1),
                stroke=3)
    names = VGroup(*[T(name, size=28, color=TEXT).move_to(plot.pt(x, 0) + DOWN * .43)
                     for x, name in enumerate(("Low", "Mid", "High"), start=1)])
    bars = VGroup(*[data_bar(plot, x, value, CYAN, width=.94)
                    for x, value in enumerate(values, start=1)])
    return VGroup(plot, names, heading(title)), bars


def frequency_waves():
    plot = Plot(box=(1.04, 6.21, -1.9, 1.93), xr=(0, 1), yr=(-1, 1), stroke=0)
    fast = plot.curve(lambda t: .48 + .27 * np.sin(TAU * 5 * t), color=CYAN, width=5)
    slow = plot.curve(lambda t: -.51 + .27 * np.sin(TAU * 2 * t), color=CYAN, width=5)
    return VGroup(slow, fast)


def predict_card():
    card = question_card("Accuracy after plug removal?", ("changes right away", "takes time"),
                         y=1.1, left=.37, max_w=6.0, size=36, chip_size=28,
                         chips_at=p(3.34, -.52))
    first_box = card.chips[0][0]
    card.chips[1][0].stretch_to_fit_width(first_box.width, about_edge=LEFT)
    for choice in card.chips:
        choice[0].set_fill("#4C5B74", opacity=1)
    return card


def street_scene():
    ground = Line(p(.86, -1.86), p(6.4, -1.86), color=GREY, stroke_width=3)
    buildings = VGroup()
    for x, w, h in [(1.51, 1.05, 2.9), (2.51, .84, 2.08),
                    (4.88, 1.0, 2.47), (5.78, .88, 3.23)]:
        buildings.add(Rectangle(width=w, height=h, stroke_color=GREY, stroke_width=2,
                                fill_color=BOOTH, fill_opacity=1).move_to(p(x, -1.86 + h / 2)))
    windows = VGroup()
    for building in buildings:
        for y in (.32, .82, 1.32):
            for x in (-.22, .22):
                windows.add(Rectangle(width=.15, height=.19, stroke_width=0,
                                      fill_color=GREY, fill_opacity=.48)
                            .move_to(p(building.get_x() + x, building.get_top()[1] - y)))
    road = Polygon(p(2.75, -1.86), p(4.7, -1.86), p(4.04, .0), p(3.48, .0),
                   color=GREY, stroke_width=2, fill_color=SKULL, fill_opacity=1)
    lane = DashedLine(p(3.73, -1.75), p(3.76, -.17), color=GREY, stroke_width=2)
    return VGroup(road, ground, VGroup(buildings, windows), lane)


class S00LinkAndHook(SpokenScene):
    def construct(self):
        world = hearing_world(HOOK_AT, 1, ring=False, plugged=False)
        mark = T("?", size=59, color=AMBER, weight=BOLD).move_to(p(-2.8, 3.04))
        self.add(world, scope_tag(size=26, color=TEXT))
        self.at("can hearing")
        self.play(GrowFromCenter(mark), run_time=.42)
        listen(self, world, 5, 1.08, spread=1.04, flash_radius=.25)
        self.at("plugged ear")
        self.play(mark.animate.scale(1.18), world.plug.animate.shift(LEFT * .37), run_time=1.45)
        self.at("earlier your brain")
        self.play(FadeOut(mark), world.plug.animate.shift(RIGHT * .37), run_time=.65)
        self.at("located sounds")
        listen(self, world, 5, 2.35, spread=1.04, flash_radius=.25)
        self.at("loudness across")
        listen(self, world, 1, 2.45, spread=1.04, flash_radius=.25)
        self.at("imagine wearing")
        self.play(world.plug.animate.shift(LEFT * .37), run_time=1.65)
        self.finish()


class S01Title(TitleCard):
    TITLE = "One Ear Blocked: How Hearing Adapts"
    LESSON = "Seeing and Hearing: Sensors vs. Brains"

    def construct(self):
        world = hearing_world(HOOK_AT, 1, ring=False, plugged=False)
        world.plug.shift(LEFT * .37)
        title = T(self.TITLE.replace(": ", ":\n", 1), size=47, color=TEXT,
                  font=TITLE_FONT, line_spacing=.85)
        title = fit(title, max_w=6.6).move_to(p(3.65, .18))
        rule = Line(LEFT * 1.18, RIGHT * 1.18, color=AMBER, stroke_width=4)
        rule.next_to(title, DOWN, buff=.38)
        self.add(world, scope_tag(size=26, color=TEXT), title, rule)
        listen(self, world, 5, self.narration_s, sides=(-1,), spread=1.04, flash_radius=.25)


class S02SpeakerRingSetup(SpokenScene):
    def construct(self):
        world = hearing_world(HOOK_AT, 1, ring=False, plugged=False)
        world.plug.shift(LEFT * .37)
        self.add(world, scope_tag(size=26, color=TEXT))
        self.at("in 2010")
        self.play(world.animate.scale(RING_SCALE, about_point=HOOK_AT)
                  .shift(CENTER_AT - HOOK_AT), run_time=1.5)
        self.play(world.plug.animate.move_to(local(world, 2.98, -.25)), run_time=.36)
        self.remove(world)
        world = hearing_world(CENTER_AT, plugged=False)
        self.add(world.head, world.plug)
        self.play(FadeIn(world.room), run_time=1.0)
        quiet = T("Quiet room", size=30, color=CYAN).move_to(p(0, 3.24))
        ring_label = T("12-speaker ring", size=30, color=CYAN).move_to(p(0, 3.24))
        self.at("quiet room")
        self.play(FadeIn(quiet), run_time=.4)
        self.at("a ring of 12")
        self.play(swap(quiet, ring_label, run_time=.65))
        self.at("testing angles")
        for speaker in (0, 2, 4, 6, 8, 10):
            listen(self, world, speaker, .89)
        self.at("15 adults first")
        comparison, baseline = setup_accuracy()
        self.remove(*world.submobjects)
        self.add(world)
        self.play(world.animate.shift(SETUP_AT - CENTER_AT), FadeOut(ring_label), run_time=1.14)
        self.at("sound bursts")
        self.play(FadeIn(comparison), run_time=.67)
        self.at("with both ears")
        listen(self, world, 3, 1.08)
        self.at("averaging 88")
        bar, label, number = baseline
        self.play(GrowFromEdge(bar, DOWN), FadeIn(label), run_time=1.12)
        self.play(FadeIn(number), run_time=.35)
        self.finish()


class S03Day1DropMath(SpokenScene):
    def construct(self):
        world = hearing_world(SETUP_AT, plugged=False)
        compact_axes, compact_bar = setup_accuracy()
        self.add(world, scope_tag(size=26, color=TEXT), compact_axes, *compact_bar)
        self.at("15 adults wore")
        self.play(plug_in(world), FadeOut(VGroup(compact_axes, *compact_bar)), run_time=1.3)
        self.at("foam ear plug")
        listen(self, world, 3, 2.35, blocked=True)
        self.at("plug weakened")
        listen(self, world, 2, 3.3, blocked=True)
        self.at("scrambling normal")
        listen(self, world, 10, 1.28, blocked=True)
        comparison, baseline, day_one = accuracy_view()
        self.play(world.animate.shift(RING_AT - SETUP_AT), run_time=.76)
        self.play(FadeIn(VGroup(comparison, *baseline)), run_time=.56)
        self.at("on day one")
        bar, label, number = day_one
        self.play(FadeIn(label), run_time=.42)
        self.at("accuracy plunged")
        start = data_bar(comparison[0], 2.18, OPEN_ACCURACY, CORAL, width=1.34)
        self.play(FadeIn(start), run_time=.27)
        self.play(ReplacementTransform(start, bar), run_time=.68)
        self.at("47 .3")
        self.play(FadeIn(number), run_time=.5)
        self.at("score combines")
        for speaker in (0, 3, 6, 9):
            listen(self, world, speaker, .68, blocked=True)
        self.finish()


class S04WeekRecoveryMath(SpokenScene):
    def construct(self):
        world = hearing_world()
        comparison, open_side, plugged_side = accuracy_view(side_scores=True)
        self.add(world, scope_tag(size=26, color=TEXT), comparison)
        self.at("speakers on the open side")
        listen(self, world, 6, 1.65, blocked=True)
        self.at("52 .2 %")
        bar, label, number = open_side
        self.play(GrowFromEdge(bar, DOWN), FadeIn(label), run_time=.73)
        self.play(FadeIn(number), run_time=.35)
        self.at("on the plugged side")
        listen(self, world, 0, 1.12, blocked=True)
        self.at("36 .7%")
        bar, label, number = plugged_side
        self.play(GrowFromEdge(bar, DOWN), FadeIn(label), run_time=.63)
        self.play(FadeIn(number), run_time=.3)

        formula = VGroup(
            M("52.2", size=34, color=CYAN), M("−", size=34, color=TEXT),
            M("36.7", size=34, color=CORAL), M("=", size=34, color=TEXT),
            M(f"{OPEN_SIDE - PLUGGED_SIDE:.1f}", size=34, color=AMBER),
        ).arrange(RIGHT, buff=.22).move_to(p(3.55, .48))
        units = T("percentage points", size=31, color=AMBER).move_to(p(3.55, -.18))
        lengths = np.array([PLUGGED_SIDE, OPEN_SIDE - PLUGGED_SIDE]) * (4.4 / OPEN_SIDE)
        common, remainder = lengths
        x0, y0 = 1.36, -1.16
        removed_band = Rectangle(width=common, height=.62, stroke_width=0,
                                 fill_color=CORAL, fill_opacity=.86).move_to(p(x0 + common / 2, -2.07))
        open_band = Rectangle(width=common, height=.62, stroke_width=0,
                              fill_color=CYAN, fill_opacity=.78).move_to(p(x0 + common / 2, y0))
        remaining_band = Rectangle(width=remainder, height=.62, stroke_width=0,
                                   fill_color=CYAN, fill_opacity=.78)
        remaining_band.next_to(open_band, RIGHT, buff=0)
        self.at("subtract")
        self.play(FadeOut(comparison), *[FadeOut(m) for m in (*open_side, *plugged_side)], run_time=.5)
        self.play(FadeIn(formula[1]), run_time=.28)
        self.at("36 .7 from")
        self.play(FadeIn(formula[2]), GrowFromEdge(removed_band, LEFT), run_time=.66)
        self.at("52 .2 for")
        self.play(FadeIn(formula[0]), GrowFromEdge(VGroup(open_band, remaining_band), LEFT), run_time=.65)
        self.at("a gap")
        self.play(FadeIn(formula[3]), removed_band.animate.set_y(y0), run_time=.43)
        self.at("15 .5")
        self.play(FadeIn(formula[4]), FadeOut(VGroup(removed_band, open_band)),
                  remaining_band.animate.set_fill(AMBER, opacity=.9), run_time=.62)
        self.at("percentage points")
        self.play(FadeIn(units), run_time=.38)

        arc, days, title, practice = week_calendar()
        self.at("they kept")
        self.play(FadeOut(VGroup(*formula, units, remaining_band)), run_time=.42)
        self.at("all week")
        self.play(Create(arc), FadeIn(title), run_time=.55)
        self.at("while practicing")
        for day in days:
            day[0].set_fill(CYAN, opacity=.68)
        day_animations = [FadeIn(day) for day in days]
        self.play(LaggedStart(*day_animations, lag_ratio=.45), FadeIn(practice), run_time=1.34)
        self.finish()


class S05GuidingIdeaAndOneDay(SpokenScene):
    def construct(self):
        world = hearing_world()
        calendar = VGroup(*week_calendar())
        for day in calendar[1]:
            day[0].set_fill(CYAN, opacity=.68)
        self.add(world, calendar, scope_tag(size=26, color=TEXT))
        self.at("why might scores improve")
        self.play(Indicate(calendar[3], color=CYAN, scale_factor=1.10), run_time=1.1)
        self.at("plugging one ear")
        listen(self, world, 1, 2.35, blocked=True)
        self.at("yet steady open")
        open_ear_clues(self, world, 2.0)
        self.at("help listeners recover")
        open_ear_clues(self, world, 1.9)

        title = heading("5 adults: 1 day")
        trial_count = T("750 to 800 trials", size=36, color=CYAN).move_to(p(3.56, 2.3))
        self.at("five other adults")
        self.play(swap(calendar, title, run_time=.95))
        self.at("wore the plug")
        listen(self, world, 4, 1.0, blocked=True)
        self.at("750 to 800")
        self.play(FadeIn(trial_count), run_time=.65)
        for speaker in (2, 7, 11):
            listen(self, world, speaker, .94, blocked=True)
        plot = Plot(box=(1.40, 6.18, -2.11, .81), xr=(0, 3), yr=(-10, 0),
                    yticks=[(0, "0"), (-5, "−5"), (-10, "−10")], size=28)
        plot.axes.remove(plot.axes[0])
        zero = plot.hline(0, dashed=False)
        average = T("Average change", size=30, color=TEXT).move_to(p(3.54, 1.47))
        bar = data_bar(plot, 1.43, ONE_DAY_CHANGE, CORAL, width=1.74)
        value = T("−2 percentage points", size=30, color=CORAL, weight=BOLD)
        value.next_to(bar, DOWN, buff=.24)
        self.play(FadeIn(VGroup(plot, zero, average)), run_time=.55)
        self.at("their scores fell")
        self.play(GrowFromEdge(bar, UP), run_time=.6)
        self.at("two percentage points", lead=.15)
        self.play(FadeIn(value), run_time=.35)
        self.finish()


class S06PredictScrambled(SpokenScene):
    def construct(self):
        world = hearing_world()
        self.add(world, scope_tag(size=26, color=TEXT))
        self.at("even with one ear")
        listen(self, world, 5, 1.65, blocked=True)
        ear = world.left_ear.copy()
        self.add(ear)
        self.at("the open ears folds")
        self.play(FadeOut(world), ear.animate.set_height(4.02).move_to(p(-3.44, -.08)), run_time=1.2)
        self.at("can change a sound")
        ear_wave(self, ear, p(-6.45, 1.34), 1.2)
        self.play(Indicate(ear.fold, color=CYAN, scale_factor=1), run_time=.6)

        traces = frequency_waves()
        freq_name = heading("Frequency")
        freq_def = T("Vibrations per second", size=30, color=TEXT).move_to(p(3.50, 2.51))
        self.at("frequency means")
        self.play(Create(traces[0]), run_time=.31)
        self.play(Create(traces[1]), FadeIn(freq_name), run_time=.36)
        self.at("vibrations per second")
        self.play(FadeIn(freq_def), run_time=.47)

        self.at("the folds change")
        self.play(FadeOut(VGroup(traces, freq_name, freq_def)), run_time=.35)
        axes, bars = frequency_view("Loudness by frequency", (.77, .42, .56))
        directions = [p(-6.44, 2.25), p(-6.44, -2.14)]
        self.play(Flash(ear.fold, color=CYAN, flash_radius=.48), FadeIn(axes), run_time=.47)
        for i, source in enumerate(directions):
            if i == 1:
                self.at("depending on direction")
            ear_wave(self, ear, source, .85)
            if i == 0:
                self.play(*[GrowFromEdge(bar, DOWN) for bar in bars], run_time=.85)
            else:
                _, new_bars = frequency_view("Loudness by frequency", (.43, .74, .31))
                self.play(Transform(bars, new_bars), run_time=.87)

        self.at("but what happens")
        self.play(FadeOut(VGroup(axes, bars)), run_time=.37)
        self.play(ear.animate.become(world.left_ear), run_time=.46)
        self.remove(ear)
        self.play(FadeIn(world), run_time=.36)
        self.at("plug comes out")
        self.play(Indicate(world.plug, color=CORAL, scale_factor=1.25), run_time=.95)
        card = predict_card()
        self.at("will the listener's accuracy")
        self.play(FadeIn(card.question), run_time=.52)
        self.at("right away", lead=.06)
        self.play(FadeIn(card.chips[0]), run_time=.55)
        self.wait(.87)
        self.play(FadeIn(card.chips[1], rate_func=linear), run_time=.34)
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(hearing_world(), scope_tag(size=26, color=TEXT), predict_card())
        self.wait(float(os.environ["KX_DURATION"]))


class S08RevealOpenEar(SpokenScene):
    def construct(self):
        world = hearing_world()
        card = predict_card()
        self.at("when the ear plug")
        choice = card.chips[0]
        choice[0].set_fill(CYAN, opacity=.84).set_stroke(CYAN)
        choice[1].set_color(BG)
        self.add(world, scope_tag(size=26, color=TEXT), card)
        self.at("finally came out")
        self.play(plug_out(world), run_time=.7)
        self.play(FadeOut(card), run_time=.42)

        plot = Plot(box=(1.38, 6.18, -1.97, 2.1), xr=(0, 1), yr=(0, 1))
        title = heading("Accuracy")
        before = plot.hline(.77, color=CYAN, dashed=True)
        before_label = T("Before the plug", size=30, color=CYAN).move_to(p(3.65, 1.85))
        rail = Line(plot.pt(.51, .1), plot.pt(.51, .77), color=GREY, stroke_width=3)
        level = ValueTracker(.30)
        point = plot.dot(lambda: .51, level.get_value, color=CYAN, ring=TEXT, radius=.27)
        self.at("accuracy returned")
        self.play(FadeIn(VGroup(before, before_label, rail, title)), FadeIn(point), run_time=.56)
        self.at("right away")
        self.play(level.animate.set_value(.77), run_time=.6)
        self.at("to its pre")
        listen(self, world, 3, 1.95)

        self.at("even so")
        self.play(FadeOut(VGroup(before, before_label, rail, title, point)), run_time=.56)
        bias = Arrow(p(2.16, -.18), p(5.18, -.18), buff=0, color=CORAL,
                     stroke_width=17, tip_length=.42, max_tip_length_to_length_ratio=.17)
        bias_label = place_label(T("Slight bias in answers", size=32, color=CORAL),
                                 bias, dirs=(UP,), buff=.35)
        self.at("answers still leaned")
        self.play(GrowArrow(bias), run_time=.8)
        self.at("toward the plugged")
        self.play(FadeIn(bias_label), run_time=.46)
        self.at("listeners could get")
        reference_band = Rectangle(width=4.8, height=.42, stroke_width=0,
                                   fill_color=CYAN, fill_opacity=.68).move_to(plot.pt(.5, .77))
        baseline_mark = point.copy().clear_updaters().set_fill(TEXT).set_stroke(CYAN)
        before_display = VGroup(reference_band, before_label.copy(), baseline_mark)
        self.play(GrowFromCenter(reference_band), FadeIn(before_display[1:]), run_time=.8)
        self.at("still favor that side")
        self.play(Indicate(bias, color=CORAL, scale_factor=1.12), run_time=1.18)
        self.at("a later study")
        self.play(FadeOut(VGroup(before_display, bias_label, bias)), run_time=.55)
        later_study = heading("Later study")
        improvement = Arrow(p(3.55, -1.42), p(3.55, 1.57), buff=0, color=CYAN,
                            stroke_width=17, tip_length=.42, max_tip_length_to_length_ratio=.17)
        practice = T("Practice", size=30, color=TEXT).next_to(improvement, DOWN, buff=.3)
        scores = T("Higher scores", size=30, color=CYAN).next_to(improvement, UP, buff=.3)
        self.play(FadeIn(later_study), run_time=.42)
        self.at("practice -improved")
        self.play(plug_in(world), GrowArrow(improvement), FadeIn(practice), run_time=.82)
        self.at("scores")
        self.play(FadeIn(scores), run_time=.32)
        open_ear_clues(self, world, 1.75)
        self.finish()


class S09PlugOutAndLimits(SpokenScene):
    def construct(self):
        world = hearing_world()
        self.add(world, scope_tag(size=26, color=TEXT))
        self.at("daily trained adults")
        cohort = room_heading("10 daily-trained adults")
        self.play(FadeIn(cohort), run_time=.5)
        self.at("heard noise")
        axes, bars = frequency_view("Random loudness by frequency", (.69, .34, .83))
        self.play(FadeIn(axes), run_time=.56)
        self.at("loudness changed")
        self.play(*[GrowFromEdge(bar, DOWN) for bar in bars], run_time=.65)
        self.at("randomly across")
        for speaker, values in [(5, (.31, .88, .53)), (9, (.83, .46, .24))]:
            _, next_bars = frequency_view("Random loudness by frequency", values)
            self.play(Transform(bars, next_bars), run_time=.54)
            listen(self, world, speaker, 1.02, blocked=True)

        self.at("keep one limit")
        self.play(FadeOut(VGroup(axes, bars, cohort)), run_time=.52)
        room_outline = world.room[0]
        self.play(room_outline.animate.set_stroke(CYAN, width=8, opacity=.9), run_time=.57)
        self.play(room_outline.animate.set_stroke(GREY, width=2.2, opacity=.55), run_time=.78)
        self.at("twenty adults")
        tag = room_heading("20 adults, quiet room")
        self.play(FadeIn(tag), run_time=.64)
        self.at("quiet room")
        listen(self, world, 7, 1.07, blocked=True)
        street = street_scene()
        question = boxed_label("?", color=AMBER, size=70, pad=.27, stroke=3.5,
                               fill_opacity=.52, corner_radius=.34).move_to(p(3.64, 1.42))
        self.at("the study leaves open")
        self.play(LaggedStart(*[FadeIn(shape) for shape in street], lag_ratio=.2), run_time=1.56)
        self.at("noisy everyday places")
        self.play(FadeIn(question), run_time=1.1)
        self.finish()


class S10FairTestAndReturn(SpokenScene):
    def construct(self):
        world = hearing_world()
        self.add(world, scope_tag(size=26, color=TEXT))
        rule = VGroup(boxed_label("Change 1 factor", AMBER, size=28),
                      boxed_label("Hold others\nconstant", CYAN, size=28))
        rule.arrange(RIGHT, buff=.31).move_to(p(3.29, .13))
        title = heading("A fair test")
        self.at("a fair test")
        self.play(FadeIn(title), run_time=.53)
        self.at("changes one factor")
        self.play(FadeIn(rule[0]), run_time=.73)
        self.at("keeps the others")
        self.play(FadeIn(rule[1]), run_time=.85)

        rows = VGroup(
            VGroup(T("Days of wear", 30, AMBER),
                   RoundedRectangle(width=2.54, height=.34, corner_radius=.14, stroke_width=0,
                                    fill_color=AMBER, fill_opacity=.8)),
            VGroup(T("Practice", 30, CYAN),
                   RoundedRectangle(width=2.54, height=.34, corner_radius=.14, stroke_width=0,
                                    fill_color=CYAN, fill_opacity=.8)),
        )
        for y, row in zip((.49, -.53), rows):
            row[0].move_to(p(1.96, y))
            row[1].move_to(p(4.67, y))
        self.at("here days of wear")
        self.play(FadeOut(VGroup(title, rule)), run_time=.34)
        self.play(FadeIn(rows[0][0]), GrowFromEdge(rows[0][1], LEFT), run_time=.52)
        self.at("and practice")
        self.play(FadeIn(rows[1][0]), GrowFromEdge(rows[1][1], LEFT), run_time=.52)
        self.at("went together")
        brace = Brace(rows, RIGHT, buff=.17, color=TEXT)
        self.play(GrowFromCenter(brace), run_time=.67)
        self.at("blocking one ear")
        self.play(FadeOut(VGroup(rows, brace)), run_time=.39)
        listen(self, world, 3, 2.89, blocked=True)
        self.at("listeners may learn")
        open_ear_clues(self, world, 3.14)

        self.at("next apply that")
        eyes = world.eyes.copy()
        self.add(eyes)
        self.play(eyes.animate.set_width(5.0).move_to(p(3.50, -.06)), run_time=1.42)
        self.at("compare two eyes")
        gaze = heading("Two eyes against one")
        self.play(FadeIn(gaze), run_time=.5)
        self.at("against one")
        shade = eyes[1].copy().set_color(SKULL).set_opacity(.72)
        self.play(FadeIn(shade), run_time=.78)
        self.finish()


class S11End(EndCard):
    LINE = "One earplug cuts accuracy, but steady clues may help listeners recover."
