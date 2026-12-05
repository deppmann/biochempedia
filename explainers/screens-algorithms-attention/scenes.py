"""One carried study desk, with close-ups of the task and the phone.

Colour map: teal task and placekeeping, white place marker, gold attention,
orange alerts and nerve signals, purple ranking, green stopping cues, red
interruption errors and autoplay, and grey neutral posts and hardware.
"""
from bp_parts import *
from bp_style import EndCard

ORANGE = "#FF862F"
PURPLE = "#A888E0"
PAPER = "#20373C"
SCREEN = "#282B3D"
TILE = "#315B60"
ACTIVE_TILE = "#62AFB4"
ALERT_SCREEN = "#72434A"


def point(x, y):
    return np.array([x, y, 0.0])


def plate(w, h, x, y, color, fill, radius=0.20, stroke=3):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, stroke_color=color,
        stroke_width=stroke, fill_color=fill, fill_opacity=1,
    ).move_to(point(x, y))


def label(text, x, y, size=32, color=TEXT):
    return T(text, size=size, color=color).move_to(point(x, y))


def schematic():
    return scope_tag(size=28, color=TEXT)


def task_sheet(step=1, heading="Steps 1 to 7"):
    sheet = plate(6.65, 4.52, -3.0, -0.59, TEAL, PAPER, radius=0.30)
    tiles, numbers = VGroup(), VGroup()
    for i in range(7):
        x = -5.64 + 0.88 * i
        fill = ACTIVE_TILE if i == step - 1 else TILE
        tiles.add(plate(0.69, 2.18, x, -0.57, TEAL, fill, radius=0.11, stroke=2.5))
        number_ground = plate(0.49, 0.61, x, -0.20, TILE, "#18373D", radius=0.09, stroke=0)
        numbers.add(VGroup(number_ground, label(str(i + 1), x, -0.20, 34)))
    tiles.set_z_index(1)
    numbers.set_z_index(2)
    marker = Dot(point(tiles[step - 1].get_x(), -1.24), radius=0.16, color=WHITE).set_z_index(2)
    title = label(heading, -3.0, 0.98, 37, TEAL).set_z_index(2)
    task = VGroup(sheet, tiles, numbers, marker, title)
    task.sheet, task.tiles, task.numbers, task.marker, task.title = sheet, tiles, numbers, marker, title
    task.active = step
    return task


def move_step(task, step):
    previous = task.tiles[task.active - 1]
    current = task.tiles[step - 1]
    task.active = step
    return AnimationGroup(
        previous.animate.set_fill(TILE, opacity=1),
        current.animate.set_fill(ACTIVE_TILE, opacity=1),
        task.marker.animate.move_to(point(current.get_x(), -1.24)),
    )


def phone(x=4.55, y=-0.39, w=2.9, h=5.12):
    body = plate(w, h, x, y, ORANGE, SCREEN, radius=0.32, stroke=4)
    speaker_y = y + h / 2 - 0.21
    speaker = Line(point(x - 0.20, speaker_y), point(x + 0.20, speaker_y), color=GREY, stroke_width=3)
    return VGroup(body, speaker)


def attention(x=0, y=1.99, w=3.28, share=0.74, initial=None):
    level = ValueTracker(share if initial is None else initial)
    bar = plate(w, 0.35, x, y, GOLD, "#463922", radius=0.10)
    left = x - w / 2 + 0.065
    available = w - 0.13

    def segment(width, start, color):
        return Rectangle(width=max(width, 0.001), height=0.22, stroke_width=0,
                         fill_color=color, fill_opacity=1).move_to(point(left + start + width / 2, y))

    task = always_redraw(lambda: segment(available * level.get_value(), 0, TEAL))
    alert = always_redraw(lambda: segment(available * (share - level.get_value()) if level.get_value() < share else 0,
                                          available * level.get_value(), ORANGE))
    title = label("Limited attention", x, y + 0.43, 29, GOLD)
    gauge = VGroup(bar, task, alert, title)
    gauge.level, gauge.alert, gauge.share = level, alert, share
    return gauge


def brain_hub():
    outline = VMobject(stroke_color=GOLD, stroke_width=3.3, fill_color="#61502E", fill_opacity=1)
    outline.start_new_path(point(0, 3.38))
    for a, b, end in (
        ((-0.25, 3.63), (-0.63, 3.56), (-0.71, 3.36)),
        ((-1.02, 3.37), (-1.18, 3.07), (-0.98, 2.95)),
        ((-0.95, 2.72), (-0.34, 2.70), (0, 2.81)),
        ((0.34, 2.70), (0.95, 2.72), (0.98, 2.95)),
        ((1.18, 3.07), (1.02, 3.37), (0.71, 3.36)),
        ((0.63, 3.56), (0.25, 3.63), (0, 3.38)),
    ):
        outline.add_cubic_bezier_curve_to(point(*a), point(*b), point(*end))
    folds = VGroup(
        ArcBetweenPoints(point(0, 3.37), point(0, 2.82), angle=0.68),
        ArcBetweenPoints(point(-0.76, 3.16), point(-0.23, 3.04), angle=-1.03),
        ArcBetweenPoints(point(0.23, 3.04), point(0.76, 3.16), angle=-1.03),
    ).set_stroke(GOLD, width=2.4)
    return VGroup(outline, folds)


def desk(step=1, heading="Steps 1 to 7", level=0.74):
    task = task_sheet(step, heading)
    handset = phone()
    brain = brain_hub()
    gauge = attention(initial=level)
    scope = schematic()
    world = VGroup(task, handset, brain, gauge, scope)
    world.task, world.phone, world.brain, world.gauge, world.scope = task, handset, brain, gauge, scope
    return world


def buzz(x=3.13, y=1.35):
    return VGroup(*[
        Arc(radius=r, start_angle=2.55, angle=1.17, arc_center=point(x, y),
            color=ORANGE, stroke_width=4.5)
        for r in (0.29, 0.51, 0.73)
    ])


def arrow(start, end, color=TEXT):
    return Arrow(start, end, buff=0, color=color, stroke_width=5,
                 max_tip_length_to_length_ratio=0.17)


def path_through(*points):
    return VMobject().set_points_as_corners(points)


def triangle(x, y, size=0.20, color=TEXT):
    return Polygon(point(x - size * 0.55, y + size), point(x - size * 0.55, y - size),
                   point(x + size, y), stroke_width=0, fill_color=color, fill_opacity=1)


def player(x, y, w=2.18, h=1.45, color=PURPLE):
    return VGroup(plate(w, h, x, y, color, "#3B3355", radius=0.15), triangle(x, y, color=TEXT))


def post(x, y, w=3.60, h=0.64, color=GREY, fill="#3B4252", word=None):
    card = plate(w, h, x, y, color, fill, radius=0.13, stroke=2.5)
    if word:
        return VGroup(card, label(word, x, y, 29, color))
    thumbnail = Square(side_length=h * 0.57, stroke_width=0, fill_color=color, fill_opacity=0.84)
    thumbnail.move_to(point(x - w / 2 + h * 0.52, y))
    lines = VGroup(*[
        Line(point(x - w * 0.27, y + offset), point(x + w * length, y + offset),
             color=color, stroke_width=2.4)
        for offset, length in ((0.09, 0.30), (-0.09, 0.15))
    ])
    return VGroup(card, thumbnail, lines)


def feed(x, ys, w=3.6, h=0.64, color=PURPLE):
    return VGroup(*[post(x, y, w=w, h=h, color=color) for y in ys])


def skateboard(x, y, scale=1.0):
    deck = ArcBetweenPoints(point(-0.69, 0.07), point(0.69, 0.07), angle=0.42)
    deck.set_stroke(TEXT, width=7)
    wheels = VGroup(*[Circle(radius=0.105, color=TEXT, stroke_width=3, fill_color=PURPLE,
                              fill_opacity=1).move_to(point(dx, -0.12)) for dx in (-0.44, 0.44)])
    return VGroup(deck, wheels).scale(scale).move_to(point(x, y))


def skate_clip(x, y, color=PURPLE, w=4.25, h=2.55):
    body = plate(w, h, x, y, color, "#3A3154", radius=0.19)
    board = skateboard(x, y + 0.14, 1.14)
    floor = Line(point(x - w / 2 + 0.35, y - 0.57), point(x + w / 2 - 0.35, y - 0.57),
                 color=color, stroke_width=3)
    return VGroup(body, board, floor)


def replay_ring(x, y, radius=0.37, color=RED):
    return Arc(radius=radius, start_angle=PI / 2, angle=-TAU + 0.002, arc_center=point(x, y),
               stroke_color=color, stroke_width=6)


def chart():
    field = plate(8.66, 6.64, -2.13, 0.08, GREY, "#202A36", radius=0.22, stroke=2)
    plot = Plot(
        box=(-5.65, 1.90, -2.50, 2.64), xr=(0, 2), yr=(0, 3.2),
        xticks=[(0.49, "Without pause"), (1.49, "With pause")], yticks=[0, 1, 2, 3],
        ylabel="Relative placekeeping error rate", size=29, label_size=32, color=TEXT,
    )
    plot.add(label("2014 data", 4.05, 3.03, 29, TEAL))
    plot.source_label = plot[-1]
    # The lesson reports the interrupted rate as 3 times the uninterrupted baseline.
    bars = VGroup()
    for x, relative_rate, color in ((0.49, 1, TEAL), (1.49, 3, RED)):
        base, top = plot.pt(x, 0), plot.pt(x, relative_rate)
        bars.add(Rectangle(width=2.48, height=top[1] - base[1], stroke_width=0,
                           fill_color=color, fill_opacity=0.94).move_to((base + top) / 2))
    return field, plot, bars




def clock():
    center = point(4.16, -0.49)
    face = Circle(radius=1.04, color=GOLD, stroke_width=4,
                  fill_color="#483C2A", fill_opacity=1).move_to(center)
    hand = Line(center, center + UP * 0.77, color=GOLD, stroke_width=5)
    return VGroup(face, hand), hand


def clock_label():
    return label("4.4 s average", 4.16, -1.98, 34, GOLD)


def lab_ratio():
    numerator = boxed_label("With pause", TEXT, 34, box=(3.80, 0.75), pad=0.18)
    numerator.box.set_stroke(RED, width=3).set_fill("#653338", opacity=1)
    numerator.move_to(point(4.33, 2.27))
    denominator = boxed_label("without pause", TEXT, 34, box=(3.80, 0.75), pad=0.18)
    denominator.box.set_stroke(TEAL, width=3).set_fill("#234B53", opacity=1)
    denominator.move_to(point(4.33, 1.15))
    fraction_bar = Line(point(2.43, 1.71), point(6.23, 1.71), color=TEXT, stroke_width=4)
    return VGroup(numerator, fraction_bar, denominator)


def repeat_or_skip(text):
    return caption(text, size=32, color=RED, y=-2.20).set_x(-3.0)


def rules_check():
    return label("✓  Rules intact", -3.0, -3.31, 30, GREEN)


def cue_wave(kind, y):
    if kind == "Ear":
        return VGroup(*[
            Arc(radius=r, start_angle=2.52, angle=1.24, color=ORANGE,
                stroke_width=4, arc_center=point(3.05, y))
            for r in (0.22, 0.44, 0.63)
        ])
    if kind == "Skin":
        return path_through(*[
            point(3.04 - 0.15 * i, y + (0.14 if i % 2 else -0.05))
            for i in range(5)
        ]).set_stroke(ORANGE, width=4.5)
    return VGroup(*[
        Line(point(3.04, y + dy * 0.35), point(2.43, y + dy),
             color=ORANGE, stroke_width=4)
        for dy in (-0.21, 0, 0.21)
    ])


def trace_pulse(scene, route, duration):
    trace = route.copy().set_stroke(ORANGE, width=3.5, opacity=0.72)
    signal = Dot(route.get_start(), radius=0.11, color=ORANGE)
    scene.play(Create(trace), MoveAlongPath(signal, route), run_time=duration, rate_func=linear)
    scene.play(FadeOut(trace), FadeOut(signal), run_time=0.20)


def close_phone():
    return phone(0, -0.04, 5.45, 6.30)


def sorting_engine():
    shell = plate(4.55, 1.25, 0, 1.88, PURPLE, "#45355F")
    nodes = VGroup(*[Dot(point(x, 1.88), radius=0.14, color=PURPLE) for x in (-0.67, 0, 0.67)])
    name = label("Recommendation\nalgorithm", 0, 1.88, 32, TEXT)
    return shell, nodes, name


def suggested_clip():
    clip = skate_clip(0, -0.67, color=PURPLE)
    clip[1].shift(RIGHT * 0.32)
    return clip, label("Possible suggestion", 0, -2.43, 30, PURPLE)


def scroll(scene, cards, slots, incoming, duration):
    """Pass one post out of view and bring one into the feed."""
    top, middle, bottom = slots
    highest, second, third = cards
    scene.play(
        FadeOut(highest, shift=UP * 0.40),
        second.animate.set_y(top),
        third.animate.set_y(middle),
        FadeIn(incoming.set_y(bottom), shift=UP * 0.42),
        run_time=duration,
    )
    return [second, third, incoming]


def stop_screen(text, x, y, width):
    stop = boxed_label(text, GREEN, 31, box=(width, 0.72), min_size=28, pad=0.15)
    stop.box.set_fill("#314D37", opacity=1)
    stop.label.set_color(TEXT)
    return stop.move_to(point(x, y))


def ranked_clips(x):
    cards = feed(x, (0.78, -0.17, -1.12), w=3.15, h=0.71)
    for card, color in zip(cards, (PURPLE, "#C9B9EF", "#8875B3")):
        card[1].set_fill(color, opacity=1)
    return cards


def prediction_stage():
    apps = VGroup(*(phone(x, -0.36, 4.25, 4.64) for x in (-3.55, 3.55)))
    gauge = attention(0, 2.34, 3.12)
    left = stop_screen("Stop screen", -3.55, -0.62, 3.15)
    right = player(3.55, -0.72, w=3.19, h=1.77)
    scroll_arrow = arrow(point(4.91, 1.44), point(4.91, 0.48), RED)
    ring = replay_ring(3.55, -0.72, radius=0.48)
    question = question_card("Which could delay stopping?", ("App A", "App B"),
                             y=3.38, size=37, chip_size=31)
    question.question.set_x(0)
    question.frame = RoundedRectangle(
        width=8.05, height=0.68, corner_radius=0.15, stroke_color=GOLD, stroke_width=3.5,
        fill_color="#614B2E", fill_opacity=1,
    ).move_to(question.question).set_z_index(-1)
    question.question.set_color(TEXT)
    question.add(question.frame)
    for x, option in zip((-3.55, 3.55), question.chips):
        option[0].stretch_to_fit_width(2.62).set_fill(BG, opacity=1)
        option.move_to(point(x, 2.48))
    return apps, gauge, left, VGroup(right, scroll_arrow, ring), question


def practice_preview():
    shapes = VGroup(
        Circle(radius=0.25, color=TEAL, stroke_width=4),
        Triangle(color=TEAL, stroke_width=4).scale(0.26),
        Square(side_length=0.47, color=TEAL, stroke_width=4),
        RegularPolygon(n=5, color=TEAL, stroke_width=4).scale(0.27),
    ).arrange(RIGHT, buff=0.36).move_to(point(-3, -0.33))
    return VGroup(shapes, label("?", -3, -1.48, 51, GOLD))


def feed_preview():
    left = feed(-4.55, (-0.04, -0.92, -1.80), w=2.25, h=0.56)
    right = feed(-1.45, (-0.04, -0.92, -1.80), w=2.25, h=0.56, color=GREY)
    words = VGroup(label("Ranked", -4.55, 0.77, 30, PURPLE),
                   label("Newest first", -1.45, 0.77, 30))
    return VGroup(left, right, words, label("?", -3, -0.87, 43, GOLD))


class S00Hook(SpokenScene, TitleCard):
    LESSON = "Screens, Algorithms and Attention"
    TITLE = "Alerts, Algorithms, and Your Attention"

    def construct(self):
        world = desk()
        task = world.task
        self.add(world)
        self.at("why can")
        self.play(move_step(task, 2), run_time=0.58)
        self.play(move_step(task, 3), run_time=0.53)
        self.at("phone glance")
        glance = arrow(point(0.52, 0.89), point(2.93, 0.89), WHITE)
        ripple = buzz(y=1.46)
        self.play(Create(ripple), GrowArrow(glance), run_time=0.63)
        self.at("derail your math")
        self.play(FadeOut(glance), FadeOut(ripple), run_time=0.23)
        self.play(GrowArrow(arrow(point(2.93, 0.89), point(0.52, 0.89), WHITE),
                            remover=True, rate_func=there_and_back), run_time=1.13)
        question = label("?", -3.0, -2.13, 53, GOLD)
        self.play(FadeIn(question), run_time=0.35)
        self.at("one short video", lead=0.43)
        clip = skate_clip(4.55, 0.49, w=2.33, h=1.52)
        clip[0].set_fill("#51416E")
        clip[1].scale(0.58).shift(LEFT * 0.44)
        self.play(FadeIn(clip), run_time=0.43)
        self.at("stretch into")
        self.play(clip[1].animate.shift(RIGHT * 0.86), run_time=0.58)
        next_clip = player(4.55, -1.20, w=2.33, h=1.50)
        next_clip[0].set_fill("#524773")
        self.play(FadeIn(next_clip, shift=UP * 0.52), run_time=0.73)
        self.at("a tiny alert")
        self.play(FadeOut(question), Create(ripple), run_time=0.56)
        self.at("sorts posts")
        self.play(FadeOut(clip), FadeOut(next_clip), FadeOut(ripple), run_time=0.24)
        cards = feed(4.55, (0.71, -0.32, -1.35), w=2.15)
        self.play(LaggedStart(*(FadeIn(card, shift=UP * 0.18) for card in cards),
                              lag_ratio=0.21), run_time=0.78)
        self.at("limited attention")
        self.play(world.gauge.level.animate.set_value(0.43), run_time=0.50)
        self.play(world.gauge.level.animate.set_value(0.74), move_step(task, 4),
                  FadeOut(cards), run_time=0.81)
        self.finish()


class S01Title(TitleCard):
    LESSON = S00Hook.LESSON
    TITLE = S00Hook.TITLE

    def construct(self):
        world = desk(4)
        task = world.task
        contents = VGroup(task.tiles, task.numbers, task.marker, task.title)
        title = label(self.TITLE.replace(", and", ",\nand"), -3, -0.55, 44)
        self.add(task.sheet, contents, world.phone, world.brain, world.gauge, world.scope)
        self.play(swap(contents, title, run_time=0.40))
        self.wait(self.beat(0.6))
        self.play(swap(title, contents, run_time=0.40))


class S02SensoryPathway(SpokenScene):
    def construct(self):
        world = desk(4)
        self.add(world)
        self.at("trace how a phone")
        ripple = buzz()
        self.play(Create(ripple), world.phone[0].animate.set_fill(ALERT_SCREEN), run_time=0.72)
        self.at("reaches your brain")
        self.play(FadeOut(ripple), Indicate(world.brain, color=GOLD, scale_factor=1.04), run_time=1.30)
        self.at("sensors called receptors")
        receptors = label("Receptors", 1.70, 1.27, 29, ORANGE)
        self.play(FadeIn(receptors), world.phone[0].animate.set_fill(SCREEN), run_time=0.43)
        channels = []
        for phrase, name, y in (("sound in your ears", "Ear", 0.48),
                                ("vibrations in your skin", "Skin", -0.60),
                                ("light in your eyes", "Eye", -1.68)):
            self.at(phrase, lead=0.51)
            cue = cue_wave(name, y)
            badge = boxed_label(name, ORANGE, size=30, box=(1.23, 0.63), min_size=28, pad=0.12)
            badge.move_to(point(1.64, y))
            self.play(Create(cue), run_time=0.53)
            self.play(FadeIn(badge), run_time=0.42)
            channels.append((cue, badge))
        self.at("receptors turn sound")
        self.play(FadeOut(receptors), run_time=0.22)
        signal_label = label("Nerve signals", 3.74, 2.91, 31, ORANGE)
        for (cue, badge), phrase in zip(channels, ("turn sound", "vibration and light", "light into nerve")):
            self.at(phrase, lead=0.11)
            self.play(FadeOut(cue), run_time=0.14)
            y = badge.get_y()
            route = path_through(badge.get_right() + RIGHT * 0.13, point(2.75, y),
                                 point(2.75, 2.46), point(1.10, 3.02))
            if badge is channels[-1][1]:
                self.play(FadeIn(signal_label), run_time=0.23)
            trace_pulse(self, route, 0.55)
            self.play(FadeOut(badge), run_time=0.16)
        self.at("compete for limited attention")
        self.play(world.gauge.level.animate.set_value(0.40), run_time=1.44)
        self.play(FadeOut(signal_label), world.gauge.level.animate.set_value(0.74),
                  move_step(world.task, 1), run_time=0.92)
        self.finish()


class S03Placekeeping(SpokenScene):
    def construct(self):
        world = desk()
        task = world.task
        self.add(world)
        self.at("multi step jobs")
        self.play(move_step(task, 2), run_time=1.51)
        self.at("tracking which step")
        self.play(move_step(task, 3), run_time=1.21)
        self.at("is called placekeeping")
        heading = label("Placekeeping", -3.0, 0.98, 37, TEAL)
        self.play(swap(task.title, heading, run_time=0.64))
        self.at("avoid skipping")
        self.play(move_step(task, 4), run_time=1.69)
        self.at("an alert can pull")
        ripple = buzz()
        self.play(Create(ripple), world.phone[0].animate.set_fill(ALERT_SCREEN), run_time=0.62)
        self.at("pull attention away")
        route = path_through(point(2.50, 1.58), point(2.15, 1.99), point(1.75, 1.99))
        trace_pulse(self, route, 0.53)
        self.play(world.gauge.level.animate.set_value(0.39), FadeOut(ripple), run_time=0.56)
        self.at("break your mental record")
        self.play(FadeOut(task.marker), task.tiles[3].animate.set_fill(TILE),
                  world.phone[0].animate.set_fill(SCREEN), run_time=0.65)
        self.at("which step finished")
        self.play(FadeIn(task.marker), task.tiles[3].animate.set_fill(ACTIVE_TILE), run_time=0.47)
        repeat = repeat_or_skip("Repeat step 4")
        self.play(FadeIn(repeat), run_time=0.46)
        self.at("lose your place")
        skip = repeat_or_skip("Skip step 5")
        self.play(move_step(task, 6), swap(repeat, skip, run_time=0.97), run_time=0.97)
        self.at("still know the rules")
        self.play(FadeIn(rules_check()), run_time=0.63)
        self.finish()


class S04LabMath(SpokenScene):
    def construct(self):
        world = desk(6, "Placekeeping", level=0.39)
        skip, rules = repeat_or_skip("Skip step 5"), rules_check()
        self.add(world, skip, rules)
        field, plot, bars = chart()
        year = label("2014 computer task", 4.16, 1.91, 36, TEAL)
        self.at("2014")
        self.play(FadeOut(world.phone), FadeOut(world.brain), FadeOut(world.gauge),
                  FadeOut(world.scope), FadeOut(skip), FadeOut(rules), run_time=0.54)
        self.play(FadeIn(year), run_time=0.43)
        self.at("seven step computer")
        task = world.task
        self.play(FadeOut(VGroup(task.title, task.marker, task.numbers, task.tiles)), run_time=0.50)
        self.play(ReplacementTransform(task.sheet, field), FadeOut(year), run_time=0.90)
        self.play(Create(plot.axes), FadeIn(plot.ticks), FadeIn(plot.tick_labels),
                  FadeIn(plot.ylabel), FadeIn(plot.source_label), run_time=0.68)
        self.at("divide placekeeping errors")
        ratio = lab_ratio()
        self.at("with a pause by", lead=0.45)
        self.play(FadeIn(ratio[0]), run_time=0.55)
        self.play(FadeIn(ratio[1]), run_time=0.33)
        self.at("trial without one", lead=0.51)
        self.play(FadeIn(ratio[2]), run_time=0.64)
        self.at("set the rate")
        self.play(GrowFromEdge(bars[0], DOWN), run_time=1.55)
        self.at("pauses averaging", lead=0.32)
        timer, hand = clock()
        self.play(FadeIn(timer), run_time=0.43)
        self.at("4 .4 seconds", lead=0.20)
        self.play(Rotate(hand, angle=-1.04, about_point=timer[0].get_center(), run_time=1.08,
                         rate_func=linear), FadeIn(clock_label(), run_time=0.48))
        self.at("three times as many")
        self.play(GrowFromEdge(bars[1], DOWN), run_time=1.16)
        self.play(swap(ratio, label("3 ÷ 1 = 3×", 4.16, 1.68, 40), run_time=0.65))
        self.finish()


class S05GoldfishMythAndCore(SpokenScene):
    def construct(self):
        field, plot, bars = chart()
        timer, hand = clock()
        hand.rotate(-1.04, about_point=timer[0].get_center())
        result = label("3 ÷ 1 = 3×", 4.16, 1.68, 40)
        average = clock_label()
        self.add(field, plot, bars, timer, average, result)
        self.at("2017 follow up")
        self.play(FadeOut(bars), FadeOut(plot.tick_labels), FadeOut(plot.ticks), FadeOut(plot.ylabel),
                  FadeOut(plot.source_label), FadeOut(plot.axes), FadeOut(timer),
                  FadeOut(result), FadeOut(average), run_time=0.76)
        evidence = plate(9.0, 4.92, -0.65, -0.12, TEAL, PAPER, radius=0.30)
        self.play(ReplacementTransform(field, evidence), run_time=0.68)
        self.at("more mistakes about")
        trend = label("More step-order mistakes", -0.65, -1.55, 41)
        self.play(FadeIn(trend), run_time=0.61)
        self.at("longer pauses", lead=0.57)
        follow_up = label("2017   Longer pauses", -0.65, 1.47, 40, GOLD)
        pause_symbol = VGroup(*[
            plate(0.35, 1.15, -0.65 + offset, -0.04, GOLD, GOLD, radius=0.09, stroke=0)
            for offset in (-0.34, 0.34)
        ])
        self.play(FadeIn(follow_up), GrowFromCenter(pause_symbol), run_time=0.71)
        self.at("no direct repeat", lead=0.46)
        original = label("2014 original result", -0.65, 1.47, 40, GOLD)
        limit = label("No direct repeat", -0.65, -1.55, 40)
        original_result = VGroup(original, limit)
        self.play(swap(VGroup(follow_up, trend, pause_symbol), original_result, run_time=0.85))
        self.at("both studies used")
        adults = label("Adults on computers", -0.65, 0.13, 42, GOLD)
        self.play(swap(original_result, adults, run_time=0.78))
        self.at("adults on computers", lead=-1.05)
        world = desk(4, "Placekeeping")
        self.play(FadeOut(adults), run_time=0.30)
        self.play(ReplacementTransform(evidence, world.task.sheet), FadeIn(world.brain),
                  FadeIn(world.gauge), FadeIn(world.phone), FadeIn(world.scope), run_time=0.65)
        self.at("focus shifts with task", lead=0.41)
        active_dial = None
        for phrase, name, level, share in (
            (None, "Task", 0.78, 0.83),
            ("interest and interruptions", "Interest", 0.69, 0.89),
            ("interruptions", "Interruptions", 0.23, 0.74),
        ):
            if phrase:
                self.at(phrase, lead=0.21 if name == "Interest" else -0.07)
            tracker = ValueTracker(0.47)
            control = dial(tracker, point(-3.0, -0.23), radius=1.16, label=name, color=GOLD)
            control.remove(control[3])
            if active_dial is not None:
                self.play(swap(active_dial, control, run_time=0.25))
            else:
                self.play(FadeIn(control), run_time=0.32)
            self.play(tracker.animate.set_value(level), world.gauge.level.animate.set_value(share),
                      run_time=0.45 if name != "Interruptions" else 0.71)
            active_dial = control
        self.at("alerts can pull", lead=0.49)
        task = world.task
        self.play(FadeOut(active_dial), run_time=0.27)
        self.play(FadeIn(VGroup(task.tiles, task.numbers, task.title, task.marker)), run_time=0.39)
        ripple = buzz()
        self.play(Create(ripple), run_time=0.46)
        self.play(world.gauge.level.animate.set_value(0.43), FadeOut(ripple), run_time=0.73)
        self.at("endless feeds")
        slots = (0.71, -0.32, -1.35)
        cards = feed(4.55, slots, w=2.15)
        self.play(FadeIn(cards), run_time=0.60)
        scroll(self, list(cards), slots, post(4.55, -1.35, w=2.15, color=PURPLE), 1.42)
        self.finish()


class S06Algorithms(SpokenScene):
    def construct(self):
        world = desk(4, "Placekeeping", level=0.43)
        preview = feed(4.55, (0.71, -0.32, -1.35), w=2.15)
        self.add(world, preview)
        self.at("now zoom into")
        close = close_phone()
        slots = (0.69, -0.44, -1.57)
        newest = feed(0, slots, w=4.25, h=0.81, color=GREY)
        for card, shade in zip(newest, ("#C6D5EF", "#92A9A6", "#AC91CB")):
            card[1].set_fill(shade, opacity=1)
        self.play(FadeOut(world.task), FadeOut(world.brain), FadeOut(world.gauge), run_time=0.37)
        self.play(ReplacementTransform(world.phone, close), ReplacementTransform(preview, newest),
                  run_time=1.09)
        self.at("many apps")
        heading = label("Newest first", 0, 1.88, 40)
        self.play(FadeIn(heading), run_time=0.60)
        self.at("newest posts first")
        self.play(Indicate(newest[0], color=TEXT, scale_factor=1.04), run_time=1.10)
        self.at("software rules sort", lead=0.44)
        shell, nodes, name = sorting_engine()
        self.play(FadeOut(heading), run_time=0.27)
        self.play(GrowFromCenter(shell), FadeIn(nodes), run_time=0.72)
        previous = None
        for phrase, tag_name, index in (("watch time", "Watch time", 0), ("likes", "Likes", 1),
                                       ("topic and", "Topic", 2), ("settings", "Settings", 0)):
            self.at(phrase)
            tag = boxed_label(tag_name, PURPLE, 30, pad=0.19).move_to(point(-4.72, 1.88))
            tag_motion = FadeIn(tag) if previous is None else swap(previous, tag, run_time=0.30)
            self.play(tag_motion, run_time=0.30)
            pulse = Dot(tag.get_right() + RIGHT * 0.12, radius=0.09, color=PURPLE)
            self.play(pulse.animate.move_to(point(-2.87, 1.88)),
                      newest[index][0].animate.set_stroke(PURPLE, width=4), run_time=0.36)
            self.remove(pulse)
            previous = tag
        self.at("those rules are")
        self.play(FadeOut(previous), FadeOut(nodes), run_time=0.33)
        self.play(FadeIn(name), run_time=0.55)
        self.at("recommendation algorithm")
        promoted = newest[2]
        self.play(promoted.animate.shift(RIGHT * 0.34).set_opacity(0.43), run_time=0.35)
        self.play(promoted.animate.move_to(point(0.34, slots[0])),
                  newest[0].animate.set_y(slots[1]), newest[1].animate.set_y(slots[2]),
                  run_time=0.81)
        self.play(promoted.animate.set_x(0).set_opacity(1), run_time=0.33)
        self.at("replaying one skateboarding", lead=0.51)
        clip = skate_clip(0, -0.67)
        clip[1].shift(LEFT * 0.9)
        self.play(FadeOut(newest), run_time=0.23)
        self.play(FadeIn(clip), run_time=0.26)
        self.play(clip[1].animate.shift(RIGHT * 1.8), run_time=0.58)
        self.play(clip[1].animate.shift(LEFT * 1.8).set_opacity(0.55), run_time=0.24)
        self.play(clip[1].animate.shift(RIGHT * 1.8).set_opacity(1), run_time=0.68)
        self.at("affect what the app", lead=0.12)
        suggestion, suggested = suggested_clip()
        self.play(FadeOut(clip, shift=UP * 0.22), run_time=0.31)
        self.play(FadeIn(suggestion, shift=UP * 0.55), run_time=0.72)
        self.play(FadeIn(suggested), run_time=0.36)
        self.finish()


class S07StoppingCues(SpokenScene):
    def construct(self):
        close = close_phone()
        shell, _, name = sorting_engine()
        suggestion, suggested = suggested_clip()
        self.add(close, shell, name, suggestion, suggested, schematic())
        self.at("two more features")
        panels = TwoPanel("Finite list", "Continuous feed", colors=(ORANGE, ORANGE),
                          top=2.87, bottom=-2.83, width=12.36, size=34)
        for frame in (panels.left_frame, panels.right_frame):
            frame.set_fill(SCREEN, opacity=1)
        self.play(FadeOut(VGroup(shell, name, suggestion, suggested)), run_time=0.36)
        self.play(ReplacementTransform(close, VGroup(panels.left_frame, panels.right_frame)),
                  run_time=0.78)
        self.play(FadeIn(panels.left_head), FadeIn(panels.right_head), run_time=0.39)
        left, right = panels.left_frame.get_x(), panels.right_frame.get_x()
        slots = (0.82, -0.23, -1.28)
        finite = feed(left, slots, w=4.10, h=0.70, color=GREY)
        cue = stop_screen("Stopping cue", left, -2.22, 4.10)
        self.play(LaggedStart(*(FadeIn(card, shift=DOWN * 0.20) for card in finite),
                              lag_ratio=0.20), run_time=0.94)
        self.play(FadeIn(cue), run_time=0.64)
        self.at("infinite scroll", lead=0.34)
        infinite = label("Infinite scroll", right, panels.right_head.get_y(), 34, PURPLE)
        posts = feed(right, slots, w=4.10, h=0.70)
        self.play(swap(panels.right_head, infinite, run_time=0.49),
                  FadeIn(posts), run_time=0.49)
        cards = list(posts)
        for _ in range(2):
            cards = scroll(self, cards, slots, post(right, slots[-1], w=4.10, h=0.70, color=PURPLE), 1.01)
        self.at("autoplay starts", lead=0.26)
        autoplay = label("Autoplay", right, panels.right_head.get_y(), 34, RED)
        self.play(*(FadeOut(card) for card in cards), swap(infinite, autoplay, run_time=0.47),
                  run_time=0.47)
        video = player(right, -0.36, w=4.25, h=2.75)
        self.play(FadeIn(video), run_time=0.39)
        ring = replay_ring(right, -0.36, radius=0.60)
        self.play(Create(ring), run_time=0.91, rate_func=linear)
        next_clip = skate_clip(right, -0.36, w=4.25, h=2.75)
        self.play(FadeOut(VGroup(ring, video)), run_time=0.25)
        self.play(FadeIn(next_clip), run_time=0.39)
        self.at("both remove a stopping cue")
        self.play(cue.box.animate.set_fill("#507149"), run_time=0.84)
        self.at("a clear signal")
        self.play(cue.box.animate.set_stroke(GREEN, width=7), rate_func=there_and_back,
                  run_time=1.33)
        self.at("thing is over")
        self.play(FadeOut(next_clip), run_time=0.35)
        self.play(swap(autoplay, infinite, run_time=0.53))
        self.at("the next post")
        cards = [post(right, y, w=4.10, h=0.70) for y in slots]
        self.play(FadeIn(VGroup(*cards)), run_time=0.48)
        self.at("dull or a favorite", lead=0.33)
        dull = post(right, slots[-1], w=4.10, h=0.70, color=GREY, word="Dull")
        dull[1].set_color(TEXT)
        cards = scroll(self, cards, slots, dull, 0.77)
        favorite = post(right, slots[-1], w=4.10, h=0.70, color=GOLD, fill="#584423", word="Favorite")
        cards = scroll(self, cards, slots, favorite, 0.91)
        self.at("reward is unpredictable", lead=-0.10)
        scroll(self, cards, slots, post(right, slots[-1], w=4.10, h=0.70), 1.10)
        self.finish()


class S08Predict(SpokenScene):
    def construct(self):
        apps, gauge, stop, continuous, question = prediction_stage()
        list_a, list_b = (ranked_clips(app.get_x()) for app in apps)
        self.at("compare two apps")
        self.play(FadeIn(apps), FadeIn(gauge), run_time=0.85)
        self.at("same ranked clips", lead=0.40)
        self.play(LaggedStart(*(AnimationGroup(FadeIn(a, shift=DOWN * 0.21),
                                               FadeIn(b, shift=DOWN * 0.21))
                                for a, b in zip(list_a, list_b)), lag_ratio=0.27), run_time=1.67)
        self.at("appa pauses", lead=0.30)
        self.play(FadeIn(question.chips[0]), FadeOut(list_a), run_time=0.37)
        self.at("clear stop screen", lead=0.38)
        self.play(FadeIn(stop), run_time=0.66)
        self.at("after each clip")
        self.play(stop.box.animate.set_stroke(GREEN, width=7), rate_func=there_and_back,
                  run_time=0.86)
        self.at("app b scrolls", lead=0.22)
        self.play(FadeIn(question.chips[1]), run_time=0.33)
        video, arrow_b, ring = continuous
        self.play(GrowArrow(arrow_b),
                  LaggedStart(*(FadeOut(card, shift=UP * 0.52) for card in list_b),
                              lag_ratio=0.22), run_time=1.19)
        self.at("plays the next clip", lead=0.19)
        self.play(FadeIn(video), run_time=0.40)
        self.play(Create(ring), run_time=1.15, rate_func=linear)
        self.at("which app could")
        self.play(FadeIn(question.question, run_time=0.43),
                  DrawBorderThenFill(question.frame, run_time=2.69, rate_func=linear))
        self.finish()


class S09PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*prediction_stage())
        self.wait(float(os.environ["KX_DURATION"]))


class S10RevealAndHandoff(SpokenScene):
    def construct(self):
        apps, gauge, stop, continuous, question = prediction_stage()
        self.add(apps, gauge, stop, continuous, question)
        self.at("app b")
        choice = question.chips[1]
        self.play(choice[0].animate.set_fill("#8D3A33", opacity=1).set_stroke(RED, width=3.5),
                  apps[1][0].animate.set_fill("#533543", opacity=1), run_time=0.47, rate_func=linear)
        self.at("without a stopping cue")
        video, _, ring = continuous
        self.play(Uncreate(ring), run_time=1.12, rate_func=linear)
        self.at("the next clip", lead=0.28)
        next_clip = skate_clip(3.55, -0.72, w=3.19, h=1.77)
        next_clip[1].shift(LEFT * 0.46)
        self.play(FadeOut(video), run_time=0.30)
        self.play(FadeIn(next_clip, shift=UP * 0.23), run_time=0.54)
        self.at("before you decide")
        self.play(next_clip[1].animate.shift(RIGHT * 0.94), run_time=1.39)
        self.at("an alert can make", lead=0.75)
        world = desk(4, "Placekeeping")
        task = world.task
        self.play(FadeOut(VGroup(gauge, stop, continuous[1], next_clip, question)), run_time=0.38)
        self.play(ReplacementTransform(apps[0], task.sheet), ReplacementTransform(apps[1], world.phone),
                  FadeIn(world.brain), FadeIn(world.gauge), FadeIn(world.scope), run_time=0.70)
        self.play(FadeIn(VGroup(task.tiles, task.numbers, task.marker, task.title)), run_time=0.35)
        self.at("lose your place")
        ripple = buzz()
        self.play(Create(ripple), world.gauge.level.animate.set_value(0.42), FadeOut(task.marker),
                  task.tiles[3].animate.set_fill(TILE), run_time=0.74)
        self.at("an endless feed")
        slots = (0.71, -0.32, -1.35)
        cards = feed(4.55, slots, w=2.15)
        self.play(FadeIn(cards), FadeOut(ripple), run_time=0.53)
        self.at("carry you past")
        visible = list(cards)
        for _ in range(2):
            visible = scroll(self, visible, slots, post(4.55, slots[-1], w=2.15, color=PURPLE), 1.17)
        self.at("test a short pause", lead=0.32)
        self.play(FadeOut(VGroup(task.tiles, task.numbers, task.title)), run_time=0.30)
        practice = practice_preview()
        self.play(LaggedStart(*(FadeIn(shape, shift=RIGHT * 0.13) for shape in practice[0]),
                              lag_ratio=0.20), run_time=0.81)
        self.play(FadeIn(practice[1]), run_time=0.31)
        self.at("predict what happened")
        order = feed_preview()
        self.play(swap(practice, order, run_time=0.90))
        self.at("newest first feeds")
        self.play(Indicate(order[1], color=TEXT, scale_factor=1.04), run_time=1.08)
        self.finish()


class S11End(EndCard):
    LINE = "Alerts can break focus, and endless feeds can delay stopping."
