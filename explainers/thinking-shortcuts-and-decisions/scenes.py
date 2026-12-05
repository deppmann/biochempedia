"""Fast Shortcuts and Slow Checks.

Color map: white for sensory cues, slate blue for the brain, purple for memory,
gold for fast shortcuts, teal for slow checks, green for gains and supports,
and coral for losses and barriers. The snack comparison uses the same teal and
gold to show the fat-free and fat shares, respectively.
"""

from bp_parts import *
from bp_style import EndCard


SLATE = "#7699C6"
PURPLE = "#A888E0"
BAG_X = (-2.55, 2.55)
BAG_WORDS = ("90% fat-free", "10% fat")
QUESTION = "Which has lower fat %?"
OPTIONS = (*BAG_WORDS, "Neither")
HUB = np.array([-1.35, 0.23, 0])
FAST_Y, SLOW_Y = 1.32, -1.38
STEP_X = (-4.88, -2.44, 0, 2.44, 4.88)
STEP_WORDS = (
    "Pause,\ncheck\nstakes",
    "Options,\nreliable\nfacts",
    "Now, later,\nwho",
    "Supports,\nbarriers",
    "Choose,\nact, review",
)


def pt(x, y):
    return np.array([x, y, 0.0])


def panel(width, height, color, center=ORIGIN, *, opacity=0.34, radius=0.22, stroke=2.4):
    return RoundedRectangle(
        width=width, height=height, corner_radius=radius,
        stroke_color=color, stroke_width=stroke, fill_color=color, fill_opacity=opacity,
    ).move_to(center)


def line(start, end, color=TEXT, width=3):
    return Line(start, end, color=color, stroke_width=width)


def arc_path(start, handle_a, handle_b, end, color=TEXT, width=4):
    return CubicBezier(start, handle_a, handle_b, end, color=color, stroke_width=width)


def tag(text="schematic"):
    return scope_tag(text, size=28, color=TEXT).shift(LEFT * 0.17 + UP * 0.05)


def seal_bag(x):
    """The same two sealed packages in the hook, prediction and answer."""
    points = [(-1.91, -1.92), (-1.74, -1.6), (-1.67, -0.96),
              (-1.73, 1.31), (-1.91, 1.89), (1.91, 1.89),
              (1.73, 1.31), (1.67, -0.96), (1.74, -1.6), (1.91, -1.92)]
    body = Polygon(*[pt(x + a, y + 0.17) for a, y in points],
                   stroke_color=SLATE, stroke_width=3, fill_color=SLATE, fill_opacity=0.46)
    seals = VGroup(
        line(pt(x - 1.73, 1.77), pt(x + 1.73, 1.77), SLATE, 3),
        line(pt(x - 1.69, -1.49), pt(x + 1.69, -1.49), SLATE, 3),
    )
    return VGroup(body, seals)


def checkout():
    bags = VGroup(*(seal_bag(x) for x in BAG_X))
    labels = VGroup(*[
        boxed_label(word, TEXT, size=40, min_size=28, box=(3.0, 0.94),
                    pad=0.15, stroke=1.8, fill_opacity=0.08).move_to(pt(x, 0.15))
        for x, word in zip(BAG_X, BAG_WORDS)
    ])
    return bags, labels


def prediction():
    q = question_card(QUESTION, OPTIONS, y=2.91, color=TEXT, size=44, chip_size=32)
    q.question.set_x(0)
    q.chips.move_to(pt(0, -2.98))
    for choice in q.chips:
        choice[0].set_fill(TEXT, opacity=0.28)
    return q


def person(color=SLATE):
    head = Circle(radius=0.24, stroke_width=0, fill_color=color, fill_opacity=1).move_to(UP * 0.52)
    shoulders = AnnularSector(
        inner_radius=0, outer_radius=0.61, start_angle=0, angle=PI,
        stroke_width=0, fill_color=color, fill_opacity=1,
    ).shift(DOWN * 0.38)
    return VGroup(head, shoulders)


def eye():
    outline = VGroup(
        arc_path(pt(-0.81, 0), pt(-0.38, 0.55), pt(0.38, 0.55), pt(0.81, 0)),
        arc_path(pt(-0.81, 0), pt(-0.38, -0.55), pt(0.38, -0.55), pt(0.81, 0)),
    )
    iris = Circle(radius=0.25, color=TEXT, stroke_width=3)
    return VGroup(outline, iris, Dot(radius=0.095, color=TEXT))


def ear():
    outline = arc_path(pt(-0.46, 0.18), pt(-0.6, 0.89), pt(0.65, 0.83), pt(0.5, 0.08))
    base = arc_path(pt(0.5, 0.08), pt(0.39, -0.42), pt(0.04, -0.78), pt(-0.22, -0.58))
    inner = arc_path(pt(-0.24, 0.16), pt(-0.35, 0.56), pt(0.34, 0.57), pt(0.24, 0.13))
    return VGroup(outline, base, inner)


def sensors():
    icons = (eye(), ear())
    return VGroup(*[
        VGroup(panel(2.26, 1.98, SLATE, opacity=0.45), icon).move_to(pt(-4.75, y))
        for y, icon in zip((1.49, -1.03), icons)
    ])


def brain():
    body = Ellipse(width=2.68, height=2.37, stroke_color=SLATE, stroke_width=3.5,
                   fill_color=SLATE, fill_opacity=0.57)
    folds = VGroup(
        arc_path(pt(-0.87, 0.19), pt(-0.91, 0.69), pt(-0.51, 0.86), pt(-0.34, 0.63), SLATE),
        arc_path(pt(-0.37, 0.19), pt(-0.47, 0.67), pt(0.05, 0.82), pt(0.21, 0.51), SLATE),
        arc_path(pt(0.1, 0.18), pt(0.2, 0.59), pt(0.77, 0.77), pt(0.84, 0.22), SLATE),
    )
    label = T("Brain", 36, TEXT, weight=BOLD).move_to(DOWN * 0.35)
    return VGroup(body, folds, label).move_to(HUB)


def route(y, color):
    """A broad route and the centerline followed by its decision token."""
    centerline = VMobject().start_new_path(pt(-0.11, HUB[1]))
    centerline.add_cubic_bezier_curve_to(pt(0.65, HUB[1]), pt(0.97, y), pt(2.01, y))
    centerline.add_line_to(pt(5.65, y))
    rail = centerline.copy().set_stroke(color, width=65, opacity=0.44)
    accent = centerline.set_stroke(color, width=4.5, opacity=0.92)
    return VGroup(rail, accent)


def route_label(fast):
    if fast:
        return T("Mental shortcut", 34, GOLD, weight=BOLD).move_to(pt(3.24, 2.45))
    return T("Slow check", 34, TEAL, weight=BOLD).move_to(pt(3.54, -2.18))


def decision_track():
    return brain(), route(FAST_Y, GOLD), route(SLOW_Y, TEAL)


def cue_dot(color=TEXT, radius=0.16):
    return Dot(color=color, radius=radius, stroke_color=BG, stroke_width=2)


def route_progress(path, color, width=52):
    """Brighten the stretch just traversed by a decision."""
    return path.copy().set_stroke(color, width=width, opacity=0.73)


def memory_tile(width=1.07, height=0.8, bright=False):
    return panel(width, height, PURPLE, opacity=0.58 if bright else 0.34, radius=0.14)


def cereal():
    body = panel(1.46, 1.58, GOLD, opacity=0.47, radius=0.1)
    bowl = Arc(radius=0.41, start_angle=PI, angle=PI, color=TEXT, stroke_width=3).shift(DOWN * 0.13)
    grains = VGroup(*[Dot(pt(x, y), radius=0.065, color=TEXT)
                      for x, y in [(-0.21, 0.02), (0, 0.11), (0.23, 0.02)]])
    return VGroup(body, bowl, grains).move_to(pt(5.45, FAST_Y))


def cereal_label(box):
    return place_label(T("Usual cereal", 30, TEXT), box, dirs=(DOWN,), buff=0.27)


def pencil():
    body = Polygon(pt(-0.56, -0.13), pt(0.32, -0.13), pt(0.62, 0),
                   pt(0.32, 0.13), pt(-0.56, 0.13),
                   color=GOLD, fill_color=GOLD, fill_opacity=0.67, stroke_width=2)
    return VGroup(body, line(pt(-0.36, -0.13), pt(-0.36, 0.13), TEXT, 2)).rotate(PI / 6)


def seat():
    return VGroup(
        line(pt(-0.43, 0.5), pt(-0.43, -0.41), GOLD, 5),
        line(pt(-0.43, -0.02), pt(0.43, -0.02), GOLD, 5),
        line(pt(0.43, -0.02), pt(0.43, -0.41), GOLD, 5),
    )


def reference_zone(width, x, color):
    return Rectangle(width=width, height=2.36,
                     stroke_width=0, fill_color=color, fill_opacity=0.41).move_to(pt(x, 0.72))


def reference_gauge():
    """Schematic gauge with a fixed result and a moving comparison point."""
    base = panel(10.66, 2.49, SLATE, pt(0, 0.72), opacity=0.25, radius=0.15)
    ref = ValueTracker(0)
    loss = always_redraw(lambda: reference_zone(ref.get_value() + 5.25,
                                                 (ref.get_value() - 5.25) / 2, RED))
    gain = always_redraw(lambda: reference_zone(5.25 - ref.get_value(),
                                                 (ref.get_value() + 5.25) / 2, GREEN))
    axis = line(pt(-5.25, 0.72), pt(5.25, 0.72), TEXT, 2.7)
    pin = VGroup(line(pt(0, -0.4), pt(0, 1.83), TEXT, 4),
                 Triangle(color=TEXT, fill_color=TEXT, fill_opacity=1, stroke_width=0)
                 .scale(0.155).rotate(PI).move_to(pt(0, 1.69)))
    pin.add_updater(lambda m: m.set_x(ref.get_value()))
    label = T("Reference point", 32, TEXT, weight=BOLD).move_to(pt(0, 2.38))
    label.add_updater(lambda m: m.set_x(ref.get_value()))
    dot = Dot(pt(0, 0.72), radius=0.20, color=TEXT, stroke_color=BG, stroke_width=3.5).set_z_index(3)
    return base, VGroup(loss, gain, axis), ref, pin, label, dot


def snack_share(x):
    """Two proportional areas from the narrated calculation 100% − 90%."""
    width, height = 3.82, 2.84
    fat_free = 90 / 100
    free_width = width * fat_free
    origin = x - width / 2
    bars = VGroup(
        Rectangle(width=free_width, height=height, stroke_width=0, fill_color=TEAL, fill_opacity=0.55)
        .move_to(pt(origin + free_width / 2, 0.34)),
        Rectangle(width=width - free_width, height=height, stroke_width=0, fill_color=GOLD, fill_opacity=0.88)
        .move_to(pt(origin + free_width + (width - free_width) / 2, 0.34)),
    )
    fat_label = T("10% fat", 30, GOLD, weight=BOLD).move_to(pt(x, -1.78)).align_to(bars[1], RIGHT)
    labels = VGroup(T("90% fat-free", 33, TEXT, weight=BOLD).move_to(bars[0]), fat_label)
    start = bars[1].get_bottom()
    leader = line(start, pt(start[0], fat_label.get_top()[1] + 0.27), GOLD, 3)
    return bars, labels, leader


def fat_highlight(label):
    return SurroundingRectangle(label, buff=0.16, corner_radius=0.12, color=GOLD,
                                stroke_width=2.8, fill_color=GOLD, fill_opacity=0.13)


def calculation(text):
    return boxed_label(text, TEAL, size=42, min_size=28, pad=0.28,
                       box=(8.42, 0.98), fill_opacity=0.16).move_to(pt(0, -2.71))


def stone(i, active=False):
    x = STEP_X[i]
    slab = panel(2.23, 3.87, TEAL, pt(x, -0.92), opacity=0.44 if active else 0.23, radius=0.21,
                 stroke=3.2 if active else 2)
    number = T(str(i + 1), 41, TEXT if active else TEAL, weight=BOLD).move_to(pt(x, 0.37))
    words = T(STEP_WORDS[i], 28, TEXT, line_spacing=0.78).move_to(pt(x, -1.88))
    return slab, number, words


def stepping_stones():
    return [stone(i) for i in range(len(STEP_X))]


def stone_words(i):
    return stone(i, active=True)[2]


def light_stone(scene, stones, i, run_time=0.72):
    slab, number, _ = stones[i]
    words = stone_words(i)
    scene.play(
        slab.animate.set_fill(TEAL, opacity=0.44).set_stroke(TEAL, width=3.2),
        number.animate.set_color(TEXT),
        FadeIn(words, shift=UP * 0.10),
        run_time=run_time,
    )


def completed_steps(count):
    return VGroup(*[VGroup(*(stone(i, active=i < count)[:3 if i < count else 2]))
                    for i in range(len(STEP_X))])


def controller(color=SLATE):
    shell = panel(2.30, 1.14, color, opacity=0.51, radius=0.42)
    dpad = VGroup(line(pt(-0.72, 0), pt(-0.3, 0), TEXT, 5),
                  line(pt(-0.51, -0.22), pt(-0.51, 0.22), TEXT, 5))
    buttons = VGroup(*[Dot(pt(x, y), radius=0.08, color=TEXT)
                       for x, y in [(0.47, 0.13), (0.68, -0.10)]])
    moon = Difference(Circle(radius=0.32), Circle(radius=0.3).shift(UP * 0.15 + RIGHT * 0.17),
                      stroke_width=0, fill_color=GOLD, fill_opacity=1).move_to(pt(1.03, 0.84))
    return VGroup(shell, dpad, buttons, moon)


def sheet(color, tired=False):
    paper = panel(1.04, 1.35, color, opacity=0.29, radius=0.10)
    rows = VGroup(*[line(pt(-0.28, y), pt(0.28, y), TEXT, 2.7) for y in (0.32, 0.03, -0.26)])
    pic = VGroup(paper, rows)
    if tired:
        face = Circle(radius=0.39, stroke_color=GOLD, stroke_width=3, fill_color=BG, fill_opacity=1)
        eyes = VGroup(line(pt(-0.20, 0.08), pt(-0.06, 0.04), TEXT, 3),
                      line(pt(0.06, 0.04), pt(0.20, 0.08), TEXT, 3))
        mouth = Arc(radius=0.12, start_angle=0, angle=PI, color=TEXT, stroke_width=2).shift(DOWN * 0.18)
        pic.add(VGroup(face, eyes, mouth).shift(RIGHT * 0.60 + DOWN * 0.30))
    return pic


def clock_face(color):
    return VGroup(Circle(radius=0.54, color=color, stroke_width=3.5),
                  line(ORIGIN, pt(0, 0.34), TEXT, 3.6),
                  line(ORIGIN, pt(0.29, -0.13), TEXT, 3.6))


def reworded_label():
    paper = panel(1.2, 0.8, RED, opacity=0.42, radius=0.13)
    return VGroup(paper, line(pt(-0.33, 0.14), pt(0.32, 0.14), TEXT, 3),
                  line(pt(-0.33, -0.15), pt(0.13, -0.15), TEXT, 3))


def phone(color=RED):
    screen = panel(0.69, 1.13, color, opacity=0.44, radius=0.12)
    home = line(pt(-0.12, -0.40), pt(0.12, -0.40), TEXT, 2.5)
    alert = VGroup(
        Arc(radius=0.49, start_angle=-0.44, angle=0.88, color=color, stroke_width=3),
        Arc(radius=0.49, start_angle=PI - 0.44, angle=0.88, color=color, stroke_width=3),
        Arc(radius=0.65, start_angle=-0.39, angle=0.78, color=color, stroke_width=3),
        Arc(radius=0.65, start_angle=PI - 0.39, angle=0.78, color=color, stroke_width=3),
    )
    return VGroup(screen, home, alert)


def crowd(color):
    return VGroup(person(color).scale(0.52).shift(LEFT * 0.36),
                  person(color).scale(0.52).shift(RIGHT * 0.36),
                  person(color).scale(0.62).shift(DOWN * 0.20))


def loop():
    return CurvedArrow(pt(0.36, -0.1), pt(0.27, -0.40), angle=1.7 * PI,
                       color=TEAL, stroke_width=4.0, tip_length=0.16)


class S00Hook(SpokenScene):
    def construct(self):
        bags, labels = checkout()
        q = T("Why the first bag?", 46, TEXT, weight=BOLD).move_to(pt(0, 2.98))
        self.at("Two snack bags")
        self.play(GrowFromCenter(bags[0]), run_time=0.85)
        self.play(GrowFromCenter(bags[1]), run_time=0.84)
        self.play(FadeIn(tag()), run_time=0.3)
        self.at("at checkout")
        self.play(FadeIn(q, shift=DOWN * 0.10), run_time=0.65)
        self.at("90 % fat -free")
        self.play(FadeIn(labels[0]), run_time=0.62)
        self.at("10 % fat")
        self.play(FadeIn(labels[1]), run_time=0.55)
        self.at("a line waiting")
        queue = VGroup(*[
            person().scale(scale).set_opacity(opacity).move_to(pt(x, y))
            for x, y, scale, opacity in [(5.62, -1.02, 1.3, 0.62), (6.1, 0.21, .94, 0.43),
                                         (6.24, 1.18, .69, 0.28)]
        ])
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.22) for p in reversed(queue)], lag_ratio=0.24),
                  run_time=1.48)
        self.at("your hand grabs")
        reach = CurvedArrow(pt(4.85, -2.36), pt(-2.55, -2.02), angle=-0.26,
                            color=GOLD, stroke_width=6, tip_length=0.23)
        self.play(Create(reach), run_time=0.65)
        self.play(bags[0][0].animate.set_stroke(GOLD, width=4.2), run_time=0.52)
        self.at("those words pull")
        self.play(labels[0].box.animate.set_stroke(GOLD, width=4).set_fill(GOLD, opacity=0.24),
                  run_time=0.96)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Shortcuts in Thinking and Making Decisions"
    TITLE = "Fast Shortcuts and Slow Checks"

    def construct(self):
        bags, _ = checkout()
        bags.set_opacity(0.21)
        self.add(bags)
        lesson = T(self.LESSON, 29, SLATE).move_to(pt(0, 1.18))
        title = fit_text(self.TITLE, max_w=11.9, size=54, min_size=42, font=TITLE_FONT)
        rule = line(pt(-1.24, -0.78), pt(1.24, -0.78), GOLD, 4)
        retreat = [
            bag.animate.scale(0.84).shift(RIGHT * 0.43 * direction).set_opacity(0.075)
            for bag, direction in zip(bags, (-1, 1))
        ]
        self.play(*retreat, run_time=0.40)
        self.play(FadeIn(lesson), FadeIn(title), GrowFromCenter(rule), run_time=0.53)
        self.wait(self.narration_s - self.elapsed())


class S02HowShortcutsWork(SpokenScene):
    def construct(self):
        sense = sensors()
        hub, fast, _ = decision_track()
        self.at("Your eyes and ears")
        self.play(FadeIn(sense[0], shift=RIGHT * 0.27), run_time=0.58)
        self.play(FadeIn(sense[1], shift=RIGHT * 0.27), run_time=0.57)
        self.add(tag())

        self.at("detect cues")
        paths = [arc_path(item.get_right() + RIGHT * 0.20, pt(-3.11, item.get_y()),
                          pt(-2.68, HUB[1] + offset), pt(-2.30, HUB[1] + offset))
                 for item, offset in zip(sense, (0.35, -0.38))]
        signals = [cue_dot().move_to(p.get_start()) for p in paths]
        self.play(LaggedStart(*[GrowFromCenter(d) for d in signals], lag_ratio=0.35), run_time=0.74)
        self.at("send signals")
        self.play(FadeIn(VGroup(*hub[:2])), run_time=0.35)
        self.play(*[MoveAlongPath(dot, p) for dot, p in zip(signals, paths)], run_time=0.58)
        self.at("your brain")
        self.play(FadeIn(hub[2]), run_time=0.44)
        self.at("pairs those signals")
        self.play(hub[0].animate.set_fill(SLATE, opacity=0.69), run_time=0.75)
        self.at("stored memories")
        tiles = VGroup(memory_tile(1.43, 1.05, bright=True).move_to(pt(-2.24, -2.57)),
                       memory_tile(1.43, 1.05, bright=True).move_to(pt(-0.47, -2.69)))
        self.play(LaggedStart(*[FadeIn(tile, shift=UP * 0.27) for tile in tiles], lag_ratio=0.36),
                  run_time=0.71)
        self.play(LaggedStart(*[tile.animate.move_to(pt(x, -0.98)).scale(0.62)
                                for tile, x in zip(tiles, (-1.9, -0.83))], lag_ratio=0.28),
                  run_time=0.96)
        self.at("quick response")
        self.play(FadeOut(tiles), *[FadeOut(d) for d in signals],
                  hub[0].animate.set_fill(SLATE, opacity=0.57), run_time=0.76)
        self.at("brain uses them")
        self.play(Create(fast), run_time=1.17)
        fast_label = route_label(True)
        self.at("mental shortcut")
        self.play(FadeIn(fast_label), run_time=0.65)
        self.at("a simple rule")
        path = fast[1]
        progress = route_progress(path, GOLD)
        response = cue_dot(TEXT, 0.26).move_to(path.get_start()).set_z_index(3)
        self.add(response)
        self.play(Create(progress), MoveAlongPath(response, path), run_time=1.49,
                  rate_func=rate_functions.ease_out_quad)
        self.at("without checking")
        self.play(FadeOut(response, scale=0.6), FadeOut(progress), run_time=0.84)
        self.at("Grabbing your usual")
        box = cereal()
        self.play(GrowFromCenter(box), run_time=0.75)
        self.play(FadeIn(cereal_label(box)), run_time=0.57)
        self.finish()


class S03FramingAndReference(SpokenScene):
    def construct(self):
        sense = sensors()
        hub, fast, _ = decision_track()
        fast_label = route_label(True)
        box = cereal()
        box_label = cereal_label(box)
        scope = tag()
        self.add(sense, hub, fast, fast_label, box, box_label, scope)
        self.at("Shortcuts save time")
        short_path = Line(pt(2.35, FAST_Y), pt(5.45, FAST_Y))
        self.play(FadeOut(box_label), FadeOut(sense), run_time=0.68)
        pencil_icon = pencil().move_to(box)
        self.play(ReplacementTransform(box, pencil_icon), run_time=0.84)
        self.at("picking a pencil")
        self.play(MoveAlongPath(pencil_icon, short_path), run_time=0.60,
                  rate_func=rate_functions.ease_out_cubic)
        self.at("lunch seat")
        chair = seat().move_to(short_path.get_start())
        self.play(FadeOut(pencil_icon), FadeIn(chair), run_time=0.36)
        self.play(MoveAlongPath(chair, short_path), run_time=0.85,
                  rate_func=rate_functions.ease_out_cubic)
        self.at("Yet framing")
        framing = T("Framing", 45, TEXT, weight=BOLD).move_to(pt(0, 2.92))
        low_axis = line(pt(-5.32, -2.49), pt(5.32, -2.49), GOLD, 4.5).set_stroke(opacity=0.52)
        low_lane = VGroup(low_axis.copy().set_stroke(width=58, opacity=0.24), low_axis)
        self.play(FadeOut(chair), FadeOut(fast_label), FadeOut(hub),
                  FadeOut(fast), FadeIn(low_lane), run_time=0.77)
        bags, wording = checkout()
        self.play(FadeIn(framing), FadeIn(bags), run_time=0.47)
        self.at("the same facts")
        self.play(LaggedStart(*[FadeIn(label) for label in wording], lag_ratio=0.40), run_time=0.72)
        self.at("can steer")
        self.play(wording[0].box.animate.set_stroke(GOLD, width=4), run_time=0.54)
        self.play(wording[0].box.animate.set_stroke(SLATE, width=2.5),
                  wording[1].box.animate.set_stroke(GOLD, width=4), run_time=0.53)
        self.at("Framing can shift")
        base, zones, ref, pin, ref_label, dot = reference_gauge()
        self.play(FadeOut(bags), FadeOut(wording), FadeOut(framing), run_time=0.41)
        self.play(FadeIn(base), FadeIn(zones), FadeIn(pin), run_time=0.7)
        self.at("reference point")
        self.play(FadeIn(ref_label), run_time=0.48)
        self.at("the starting mark")
        loss_label = T("Feels like loss", 30, TEXT, weight=BOLD).move_to(pt(-3.73, -0.2))
        gain_label = T("Feels like gain", 30, TEXT, weight=BOLD).move_to(pt(3.73, -0.2))
        self.play(FadeIn(loss_label), FadeIn(gain_label), run_time=0.55)
        self.at("A result above")
        self.play(GrowFromCenter(dot), ref.animate.set_value(-2.1), run_time=1.22)
        self.at("below at a loss")
        self.play(ref.animate.set_value(2.1), run_time=1.04)
        self.finish()


class S04VividMemoryAndGuidingIdea(SpokenScene):
    def construct(self):
        hub, fast, slow = decision_track()
        self.add(hub, fast, tag())
        small = VGroup(
            memory_tile(2.04, 1.46).move_to(pt(-4.12, -1.24)),
            memory_tile(2.04, 1.46).move_to(pt(-4.55, -0.72)),
            memory_tile(2.04, 1.46).move_to(pt(-4.95, -0.17)),
        )
        self.at("Stored memories")
        self.play(LaggedStart(*[FadeIn(tile, shift=RIGHT * 0.28) for tile in small], lag_ratio=0.30),
                  run_time=1.62)
        self.at("pull a shortcut")
        self.play(small[-1].animate.shift(RIGHT * 0.22 + UP * 0.20), run_time=0.90)
        self.at("Dramatic stories")
        story = memory_tile(3.02, 2.24, bright=True).move_to(pt(-4.45, 0.75))
        self.play(ReplacementTransform(small[-1], story), run_time=0.95)
        story_label = T("Vivid story", 38, TEXT, weight=BOLD).move_to(story)
        self.at("stick tightly")
        self.play(FadeIn(story_label), run_time=0.58)
        self.at("pop back up fast")
        self.play(VGroup(story, story_label).animate.shift(UP * 0.62 + LEFT * 0.20),
                  small[0].animate.shift(DOWN * 0.59), small[1].animate.shift(LEFT * 0.46 + DOWN * 0.44),
                  run_time=0.90)
        self.at("A shortcut can mistake")
        recall_start = story.get_right() + RIGHT * 0.20 + UP * 0.41
        recall = arc_path(recall_start, pt(-2.17, 1.36), pt(-1.00, 0.97), fast[1].get_start())
        recall_trace = route_progress(recall, PURPLE, width=38)
        choice = cue_dot(PURPLE, 0.29).set_z_index(3)
        self.play(FadeIn(choice.move_to(recall.get_start())), run_time=0.34)
        self.play(Create(recall_trace), MoveAlongPath(choice, recall), run_time=1.58)
        self.at("how common an event")
        shortcut_trace = route_progress(fast[1], GOLD)
        self.play(choice.animate.set_fill(GOLD), FadeOut(recall_trace), run_time=0.39)
        self.play(Create(shortcut_trace), MoveAlongPath(choice, fast[1]),
                  run_time=1.69, rate_func=rate_functions.ease_out_quad)
        self.at("Fast mental shortcuts")
        fast_label = route_label(True)
        self.play(FadeOut(VGroup(story, story_label, small[0], small[1])), FadeOut(choice),
                  FadeOut(shortcut_trace), FadeIn(fast_label), run_time=0.72)
        routine = cue_dot(GOLD, 0.22).move_to(fast[1].get_start())
        self.add(routine)
        self.play(MoveAlongPath(routine, fast[1]), run_time=1.56)
        self.at("a slow check")
        self.play(Create(slow), run_time=0.8)
        self.play(FadeIn(route_label(False)), run_time=0.6)
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        hub, fast, slow = decision_track()
        world = VGroup(hub, fast, slow, route_label(True), route_label(False),
                       cue_dot(GOLD, 0.22).move_to(fast[1].get_end()), tag())
        self.add(world)
        bags, labels = checkout()
        q = prediction()
        q.chips.shift(UP * 0.32)
        self.at("use a slow check")
        self.play(FadeOut(world), run_time=0.48)
        self.play(LaggedStart(*[GrowFromCenter(b) for b in bags], lag_ratio=0.29), run_time=1.55)
        self.at("90 % fat -free")
        self.play(FadeIn(labels[0]), run_time=0.65)
        self.at("10 % fat")
        self.play(FadeIn(labels[1]), run_time=0.64)
        self.at("Before flipping")
        self.play(LaggedStart(*[
            bag[1].animate.set_stroke(TEXT, width=3.3) for bag in bags
        ], lag_ratio=0.4), run_time=1.02)
        self.at("which has a lower")
        self.play(FadeIn(q.question), run_time=0.59)
        self.at("The first bag")
        self.play(FadeIn(q.chips[0]), run_time=0.54)
        self.at("the second bag")
        self.play(FadeIn(q.chips[1]), run_time=0.46)
        self.at("or neither")
        self.play(FadeIn(q.chips[2]), run_time=0.55)
        self.play(q.chips.animate.shift(DOWN * 0.32), run_time=0.92, rate_func=linear)
        self.finish()


class S06PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        bags, labels = checkout()
        for bag in bags:
            bag[1].set_stroke(TEXT, width=3.3)
        self.add(bags, labels, prediction())
        self.wait(4.5)


class S07Reveal(SpokenScene):
    def construct(self):
        bags, labels = checkout()
        for bag in bags:
            bag[1].set_stroke(TEXT, width=3.3)
        q = prediction()
        self.add(bags, labels, q)
        self.at("Neither")
        self.play(
            q.chips[2][0].animate.set_fill(TEAL, opacity=0.53).set_stroke(TEAL, width=3.5),
            *[bag[0].animate.set_fill(TEAL, opacity=0.58).set_stroke(TEAL, width=3.6) for bag in bags],
            run_time=0.52,
        )
        self.at("Find the fat share")
        self.play(FadeOut(q), run_time=0.46)
        rule = calculation("100% − fat-free% = fat%")
        self.play(FadeIn(rule), FadeIn(tag("computed")), run_time=0.65)
        self.at("subtracting")
        self.play(rule.box.animate.set_fill(TEAL, opacity=0.30), run_time=1.18)
        self.at("100 minus 90")
        whole = calculation("100%")
        self.play(swap(rule, whole, run_time=0.66))
        self.at("minus 90")
        numbers = calculation("100% − 90%")
        self.play(swap(whole, numbers, run_time=0.60))
        self.at("equals 10")
        answer = calculation("100% − 90% = 10%")
        self.play(swap(numbers, answer, run_time=0.82))
        self.at("90 % fat -free")
        shares = [snack_share(x) for x in BAG_X]
        self.play(FadeOut(labels), run_time=0.43)
        self.play(*[ReplacementTransform(bag, bar) for bag, (bar, _, _) in zip(bags, shares)],
                  run_time=0.86)
        self.at("means 10 % fat")
        for _, words, leader in shares:
            self.play(FadeIn(words), Create(leader), run_time=0.52)
        self.at("Both labels describe")
        match = T("Same snack", 44, TEXT, weight=BOLD).move_to(pt(0, 2.74))
        self.play(FadeIn(match), run_time=0.55)
        left, right = shares
        self.play(*[bars[0].animate.set_fill(TEAL, opacity=0.70) for bars, _, _ in shares],
                  run_time=1.25)
        self.at("One names its fat")
        self.play(left[0][0].animate.set_fill(TEAL, opacity=0.88),
                  left[1][0].animate.set_color(BG), run_time=0.75)
        self.at("The other names")
        self.play(
            left[0][0].animate.set_fill(TEAL, opacity=0.70),
            left[1][0].animate.set_color(TEXT),
            right[0][1].animate.set_fill(GOLD, opacity=1).set_stroke(GOLD, width=3),
            right[2].animate.set_stroke(GOLD, width=7),
            FadeIn(fat_highlight(right[1][1])),
            run_time=0.85,
        )
        self.finish()


class S08BiggerChoicesAndSteps1To3(SpokenScene):
    def construct(self):
        shares = [snack_share(x) for x in BAG_X]
        for bars, _, _ in shares:
            bars[0].set_fill(TEAL, opacity=0.70)
        shares[1][0][1].set_fill(GOLD, opacity=1).set_stroke(GOLD, width=3)
        shares[1][2].set_stroke(GOLD, width=7)
        highlight = fat_highlight(shares[1][1][1])
        snack = VGroup(*(bars for bars, _, _ in shares))
        callouts = VGroup(*(VGroup(labels, leader) for _, labels, leader in shares))
        match = T("Same snack", 44, TEXT, weight=BOLD).move_to(pt(0, 2.74))
        calc = calculation("100% − 90% = 10%")
        computed = tag("computed")
        self.add(snack, callouts, highlight, match, calc, computed)
        self.at("Choosing a snack")
        self.play(FadeOut(match), FadeOut(calc), FadeOut(computed), FadeOut(highlight),
                  FadeOut(callouts), run_time=0.55)
        self.play(snack.animate.scale(0.69, about_point=pt(0, 0.34)), run_time=0.96)
        self.at("bigger choices")
        _, _, slow = decision_track()
        self.play(FadeOut(snack), Create(slow), run_time=1.19)
        self.add(tag())
        self.at("results that follow")
        steps = stepping_stones()
        slabs = [s[0] for s in steps]
        self.play(FadeOut(slow), LaggedStart(*[GrowFromCenter(s) for s in slabs], lag_ratio=0.19),
                  run_time=1.38)
        self.play(LaggedStart(*[FadeIn(s[1]) for s in steps], lag_ratio=0.19),
                  run_time=0.57)
        self.at("Staying up late")
        console = controller().move_to(pt(-4.51, 2.13))
        self.play(FadeIn(console, shift=UP * 0.24), run_time=0.76)
        self.at("leave you tired")
        quiz = sheet(SLATE, tired=True).move_to(pt(-4.44, 2.07))
        self.play(ReplacementTransform(console, quiz), run_time=0.98)
        consequence = T("Consequence", 38, TEXT, weight=BOLD).move_to(pt(0, 2.38))
        self.at("morning quiz")
        self.play(FadeIn(consequence), run_time=0.63)
        self.at("Pause to check")
        in_stone = quiz.copy().scale(0.64).move_to(pt(STEP_X[0], -0.63))
        self.play(FadeOut(consequence), FadeOut(quiz), run_time=0.36)
        self.play(FadeIn(in_stone), run_time=0.38)
        light_stone(self, steps, 0)
        self.at("List options")
        self.play(FadeOut(in_stone), run_time=0.34)
        light_stone(self, steps, 1)
        self.at("check reliable facts")
        facts = sheet(TEAL).scale(0.66).move_to(pt(STEP_X[1], -0.60))
        self.play(Create(facts), run_time=0.79)
        self.at("Trace results now")
        self.play(FadeOut(facts), run_time=0.36)
        light_stone(self, steps, 2)
        trace = Arrow(pt(-0.63, -0.66), pt(0.63, -0.66), buff=0, color=TEAL, stroke_width=4,
                      tip_length=0.18)
        self.at("and later")
        self.play(GrowArrow(trace), run_time=0.60)
        self.play(FadeOut(trace), run_time=0.44)
        self.finish()


class S09Steps4And5SupportsBarriers(SpokenScene):
    def construct(self):
        steps = [stone(i, active=i < 3) for i in range(len(STEP_X))]
        self.add(VGroup(*[VGroup(*s[:3 if i < 3 else 2]) for i, s in enumerate(steps)]), tag())
        self.at("spot barriers and supports")
        light_stone(self, steps, 3)
        fourth = pt(STEP_X[3], -0.69)
        title_center = pt(0, 2.48)
        cue = None

        for phrase, word, icon in (
            ("time pressure", "Time pressure", clock_face(RED)),
            ("wording tricks", "Wording tricks", reworded_label()),
            ("phone alerts", "Phone alerts", phone()),
            ("peer pressure", "Peer pressure", crowd(RED)),
        ):
            self.at(phrase)
            new_cue = VGroup(icon.move_to(fourth), T(word, 41, RED, weight=BOLD).move_to(title_center))
            if cue is None:
                self.play(FadeIn(new_cue), run_time=0.59)
            else:
                self.play(swap(cue, new_cue, run_time=0.61))
            cue = new_cue

        self.at("push you toward")
        barrier = line(fourth + LEFT * 0.65 + DOWN * 0.61,
                       fourth + RIGHT * 0.65 + DOWN * 0.61, RED, 8)
        self.play(Create(barrier), run_time=0.72)
        self.at("Supports like extra time")
        rail = line(barrier.get_start(), barrier.get_end(), GREEN, 8)
        self.play(ReplacementTransform(barrier, rail), run_time=0.62)
        for phrase, word, icon in (
            ("extra time", "Extra time", clock_face(GREEN)),
            ("written facts", "Written facts", sheet(GREEN).scale(0.82)),
            ("trusted adult or peer", "Trusted adult or peer", person(GREEN)),
        ):
            if phrase != "extra time":
                self.at(phrase)
            new_cue = VGroup(icon.move_to(fourth), T(word, 41, GREEN, weight=BOLD).move_to(title_center))
            self.play(swap(cue, new_cue, run_time=0.64))
            cue = new_cue

        self.at("Strong choices")
        pair = VGroup(person(GREEN).scale(0.68).shift(LEFT * 0.32),
                      person().scale(0.68).shift(RIGHT * 0.32)).move_to(fourth)
        self.play(ReplacementTransform(cue[0], pair), FadeOut(cue[1]), run_time=1.04)
        self.at("Choose")
        self.play(FadeOut(pair), FadeOut(rail), run_time=0.35)
        light_stone(self, steps, 4)
        cycle = loop().move_to(pt(STEP_X[4], -0.71))
        self.at("act and review")
        self.play(Create(cycle), run_time=0.78)
        self.finish()


class S10ReturnAndHandoff(SpokenScene):
    def construct(self):
        chain = completed_steps(5)
        cycle = loop().move_to(pt(STEP_X[4], -0.71))
        self.add(chain, cycle, tag())
        hub, fast, slow = decision_track()
        phone_pic = phone().scale(1.86).move_to(pt(-4.72, 0.36))
        rumor = boxed_label("Rumor", TEXT, size=32, min_size=28, pad=0.18,
                            fill_opacity=0.12).move_to(pt(-4.74, 2.07))
        self.at("Imagine a group")
        self.play(FadeOut(chain), FadeOut(cycle), run_time=0.43)
        self.play(FadeIn(phone_pic), FadeIn(hub), FadeIn(fast), run_time=0.61)
        self.at("rumor buzzing")
        self.play(FadeIn(rumor), Indicate(phone_pic[2], scale_factor=1.04, color=RED), run_time=0.68)
        self.at("push to forward")
        wedge = Arrow(pt(-3.44, 1.37), pt(-0.70, 1.56), buff=0, color=RED, stroke_width=7,
                      tip_length=0.23)
        self.play(GrowArrow(wedge), rumor.animate.move_to(pt(-1.25, 2.03)), run_time=1.18)
        self.at("Pausing to check")
        self.play(FadeOut(wedge), FadeOut(phone_pic[2]), Create(slow), run_time=0.94)
        rail = arc_path(pt(-4.11, -1.54), pt(-3.00, -2.22), pt(-0.14, -2.03), slow[1].get_start(),
                        GREEN, 7)
        self.at("ask for support")
        self.play(Create(rail), phone_pic[0].animate.set_stroke(SLATE, width=2.4), run_time=0.86)
        self.at("can protect you")
        token = cue_dot(TEAL, 0.29).move_to(rail.get_start()).set_z_index(3)
        self.play(FadeOut(rumor), FadeIn(token), run_time=0.42)
        self.play(MoveAlongPath(token, rail), run_time=1.05)
        five_steps = VGroup(*[Dot(pt(x, SLOW_Y), radius=0.20, color=TEAL, stroke_color=BG, stroke_width=2)
                              .set_z_index(2) for x in (2.1, 2.92, 3.74, 4.56, 5.38)])
        self.play(LaggedStart(*[GrowFromCenter(d) for d in five_steps], lag_ratio=0.22),
                  run_time=1.07)
        self.at("Let quick instincts")
        fast_label = route_label(True)
        slow_label = route_label(False)
        self.play(FadeOut(phone_pic), FadeOut(rail), FadeIn(fast_label), run_time=0.55)
        routine = cue_dot(TEXT, 0.28).move_to(fast[1].get_start()).set_z_index(3)
        self.add(routine)
        self.play(Create(route_progress(fast[1], GOLD)), MoveAlongPath(routine, fast[1]),
                  run_time=1.85, rate_func=rate_functions.ease_out_quad)
        self.at("slow down with facts")
        self.play(FadeIn(slow_label), run_time=0.52)
        self.play(Create(route_progress(slow[1], TEAL)), MoveAlongPath(token, slow[1]),
                  run_time=2.37, rate_func=linear)
        self.finish()


class S11End(EndCard):
    LINE = "Use fast shortcuts for small routines; slow down when consequences last."
