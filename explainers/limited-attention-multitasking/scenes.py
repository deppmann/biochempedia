"""A schematic of the kitchen table, the attention filter, and the workspace."""

from bp_parts import *
from bp_style import EndCard

# COLOR MAP: GOLD for the goal, math and reading. BLUE for the phone and chat.
# TEAL for detected signals. SLATE for awareness. GREY for unattended signals.
# RED for interference or time lost. CORAL for the visible flyer.
SLATE = "#3C5675"
SLATE_EDGE = "#7894B5"
TABLE = "#283B50"
PANEL_EDGE = "#415871"
PANEL = "#151E2A"
CORAL = "#FF8D6D"
QUIET = "#657387"
TOP = 3.15
LOW = -2.88
GATE_X = 0.46


def p(x, y):
    return np.array([x, y, 0.0])


def label(text, x, y, color=TEXT, size=32):
    return T(text, size=size, color=color).move_to(p(x, y))


def panel(w, h, x, y, fill=PANEL, edge=PANEL_EDGE, radius=0.19):
    return RoundedRectangle(width=w, height=h, corner_radius=radius,
                            stroke_color=edge, stroke_width=2,
                            fill_color=fill, fill_opacity=1).move_to(p(x, y))


def stroke(points, color, width=5):
    return VMobject().set_points_as_corners(points).set_stroke(color, width)


def stage():
    return panel(12.88, 5.05, 0, 0, radius=0.26)


def brain():
    """A cartoon workspace with a fixed outline in every scene that carries it."""
    outline = VMobject()
    outline.set_points_smoothly([
        p(1.62, 0.34), p(1.68, 1.02), p(2.17, 1.70), p(2.81, 1.98),
        p(3.56, 2.14), p(4.23, 2.09), p(5.10, 1.80), p(5.67, 1.26),
        p(5.96, 0.46), p(5.85, -0.30), p(5.39, -0.86), p(4.79, -1.05),
        p(4.50, -1.70), p(4.12, -1.78), p(3.82, -1.20), p(3.14, -0.96),
        p(2.43, -0.86), p(1.79, -0.40), p(1.62, 0.34),
    ])
    outline.close_path()
    outline.set_fill(SLATE, 1).set_stroke(SLATE_EDGE, 3.3)
    return outline


def sensory_arc():
    arc = CubicBezier(p(-2.21, 2.09), p(-1.22, 1.16), p(-1.22, -1.16), p(-2.21, -2.09))
    backing = arc.copy().set_stroke("#244650", 33)
    return VGroup(backing, arc.set_stroke(TEAL, 8))


def aperture(center=0, gap=0.37):
    return VGroup(
        Line(p(GATE_X, 2.09), p(GATE_X, center + gap), color=GOLD, stroke_width=12),
        Line(p(GATE_X, center - gap), p(GATE_X, -2.09), color=GOLD, stroke_width=12),
    )


def spotlight(y, gap=0.30, left=-3.0):
    return Polygon(p(left, y + 0.57), p(GATE_X - 0.12, gap),
                   p(GATE_X - 0.12, -gap), p(left, y - 0.57),
                   stroke_width=0, fill_color=GOLD, fill_opacity=0.34)


def senses_world():
    """Keep the table, receptor arc, gate and awareness at the same landmarks."""
    return (
        stage(), panel(3.25, 4.56, -4.60, 0, TABLE),
        sensory_arc(), aperture(), brain(), scope_tag(),
    )


def paper():
    page = panel(1.18, 1.17, 0, 0, "#5B4B2F", GOLD, 0.10)
    marks = VGroup(
        Line(LEFT * 0.17, RIGHT * 0.17), Line(DOWN * 0.17, UP * 0.17),
        Line(p(0.13, 0.08), p(0.38, 0.08)),
        Line(p(0.13, -0.05), p(0.38, -0.05)),
        Line(p(-0.39, -0.32), p(0.38, -0.32)),
    ).set_stroke(GOLD, 4)
    marks[0:2].shift(LEFT * 0.22 + UP * 0.05)
    return VGroup(page, marks)


def phone():
    case = panel(0.73, 1.20, 0, 0, "#234755", BLUE, 0.13)
    chat = panel(0.48, 0.37, 0, 0.10, "#366673", BLUE, 0.075)
    dots = VGroup(*[Dot(p(x, 0.10), radius=0.031, color=BLUE) for x in (-0.13, 0, 0.13)])
    home = Line(p(-0.11, -0.41), p(0.11, -0.41), color=BLUE, stroke_width=3)
    return VGroup(case, chat, dots, home)


def waves(x, y, color=TEAL):
    return VGroup(*[
        Arc(radius=r, start_angle=-0.83, angle=1.66, arc_center=p(x, y),
            color=color, stroke_width=5) for r in (0.29, 0.52, 0.77)
    ])


def kitchen():
    sheet = paper().move_to(p(-4.79, 1.40))
    mobile = phone().move_to(p(-4.79, -0.08))
    sounds = panel(2.60, 0.88, -4.60, -1.57, "#213542", "#36515B", 0.15)
    video = VGroup(
        Triangle(fill_color=TEAL, fill_opacity=1, stroke_width=0)
        .scale(0.13).rotate(-PI / 2).move_to(p(-5.64, -1.57)),
        waves(-5.56, -1.57).scale(0.78, about_point=p(-5.56, -1.57)),
    )
    voice = waves(-4.34, -1.57).scale(0.78, about_point=p(-4.34, -1.57))
    return sheet, mobile, sounds, video, voice


def buzz(position):
    x, y = position[:2]
    return VGroup(waves(x + 0.27, y, BLUE),
                  waves(x - 0.27, y, BLUE).rotate(PI, about_point=p(x - 0.27, y)))


def packet(color, radius=0.133):
    return Polygon(p(-0.76, -0.13), p(-0.61, -0.29), p(0.15, -0.29),
                   p(0.46, 0), p(0.15, 0.29), p(-0.61, 0.29), p(-0.76, 0.13),
                   stroke_width=0, fill_color=color, fill_opacity=0.94).scale(radius / 0.133)


def stream(ys, xs, color=TEAL):
    return VGroup(*[packet(color).stretch_to_fit_width(1.20 + max(xs) - min(xs))
                    .move_to(p((min(xs) + max(xs)) / 2, y)) for y in ys])


def transmit(scene, group, dx, dy, seconds, color=None):
    """Translate a pulse train along its current route, optionally changing its state."""
    motion = group.animate.shift(p(dx, dy))
    if color:
        motion.set_color(color)
    scene.play(motion, run_time=seconds, rate_func=linear)


def sense_icons():
    eye = VGroup(ArcBetweenPoints(LEFT * 0.52, RIGHT * 0.52, angle=-1.22),
                 ArcBetweenPoints(LEFT * 0.52, RIGHT * 0.52, angle=1.22),
                 Circle(radius=0.15)).set_stroke(TEAL, 5)
    ear = CubicBezier(p(-0.20, -0.36), p(-0.04, -0.48), p(0.06, -0.15), p(0.23, 0.02))
    ear.append_points(CubicBezier(p(0.23, 0.02), p(0.60, 0.50), p(-0.47, 0.66), p(-0.37, 0.08)).points)
    ear.set_stroke(TEAL, 6)
    skin = VGroup(CubicBezier(p(-0.47, -0.22), p(-0.22, -0.12), p(-0.04, 0.64), p(0.36, 0.19)),
                  ArcBetweenPoints(p(-0.40, -0.33), p(0.45, -0.30), angle=-0.28)).set_stroke(TEAL, 6)
    return VGroup(*[icon.move_to(p(-5.27, y)) for icon, y in zip((eye, ear, skin), (1.51, 0.0, -1.51))])


def bottle():
    return Polygon(p(-0.38, -0.84), p(0.38, -0.84), p(0.40, 0.40), p(0.18, 0.67),
                   p(0.18, 0.88), p(-0.18, 0.88), p(-0.18, 0.67), p(-0.40, 0.40),
                   stroke_color=GOLD, stroke_width=4, fill_color="#605034",
                   fill_opacity=1).move_to(p(-5.41, 0.73))


def flyer():
    card = panel(0.94, 1.31, 0, 0, CORAL, CORAL, 0.08)
    print_marks = VGroup(*[
        Line(p(-0.25, y), p(x, y), color="#683C3B", stroke_width=6)
        for y, x in ((0.25, 0.26), (-0.04, 0.16), (-0.28, 0.23))
    ])
    return VGroup(card, print_marks).rotate(-0.21).move_to(p(-4.03, -0.69))


def trays():
    return VGroup(*[
        stroke([p(-5.61, y + 0.22), p(-5.38, y), p(-4.71, y), p(-4.48, y + 0.22)], TEAL, 6)
        for y in (-1.40, -1.13, -0.86)
    ])


def burst(x, y):
    center = p(x, y)
    rays = [p(np.cos(a), np.sin(a)) for a in np.arange(8) * TAU / 8]
    return VGroup(*[
        Line(center + 0.16 * ray, center + 0.46 * ray, color=RED, stroke_width=7)
        for ray in rays
    ])


class S00Hook(SpokenScene):
    def construct(self):
        frame, table, arc, gate, awareness, tag = senses_world()
        sheet, mobile, sounds, video, voice = kitchen()
        cone = spotlight(1.40)
        question = label("Why did the voice vanish?", -0.75, TOP, GOLD, 41)
        self.add(frame, table, awareness, arc, gate, cone, sheet, mobile, sounds, video, question, tag)

        self.at("doing math")
        math = stream((1.38,), (-3.10, -3.55), GOLD)
        self.add(math)
        transmit(self, math, 2.05, -0.72, 1.42)
        self.at("chat alerts buzz")
        rings = buzz(mobile.get_center())
        phone_cone = spotlight(-0.08)
        self.play(Create(rings), Transform(cone, phone_cone), FadeOut(math), run_time=1.03)
        chat_signal = stream((0,), (-2.15, -2.50), BLUE)
        self.add(chat_signal)
        self.play(FadeOut(rings), chat_signal.animate.shift(RIGHT * 5.48),
                  run_time=1.15, rate_func=linear)

        self.at("someone beside")
        voice_signal = stream((-1.52,), (-3.70, -4.12))
        self.play(Create(voice), run_time=0.50)
        self.add(voice_signal)
        transmit(self, voice_signal, 2.12, 0.18, 2.02)
        self.at("you never hear")
        transmit(self, voice_signal, 1.54, 0.66, 1.55, QUIET)
        self.play(FadeOut(voice_signal), run_time=0.38)

        self.at("your ears were")
        receptor = label("Eyes and ears", -2.08, LOW, TEAL, 30)
        filter_label = label("Attention filter", 0.94, LOW, GOLD, 30)
        awareness_label = label("Awareness", 3.98, LOW, TEXT, 30)
        self.play(Indicate(arc[1], color=TEAL, scale_factor=1.025), FadeIn(receptor), run_time=0.88)
        self.at("why did that voice")
        self.play(FadeIn(filter_label), FadeIn(awareness_label), run_time=0.59)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Limited Attention and the Myth of Multitasking"
    TITLE = "Limited Attention: One Narrow Filter"

    def construct(self):
        frame, table, arc, gate, awareness, tag = senses_world()
        desk = kitchen()
        world = VGroup(frame, table, arc, gate, awareness, spotlight(-0.08), *desk, tag)
        title = fit_text(self.TITLE, max_w=11.7, size=52, min_size=42, font=TITLE_FONT)
        title.move_to(p(-0.35, 3.20))
        self.add(world, title)
        self.wait(self.narration_s)


class S02Receptors(SpokenScene):
    def construct(self):
        frame, table, arc, gate, awareness, tag = senses_world()
        icons = sense_icons()
        names = VGroup(*[label(word, -4.22, y, TEAL, 30)
                         for word, y in zip(("Eyes", "Ears", "Skin"), (1.51, 0, -1.51))])
        self.add(frame, table, arc, gate, awareness, tag)
        self.at("missing voice")
        self.play(FadeIn(icons, shift=RIGHT * 0.18), run_time=1.15)
        toward_arc = stream((1.08, 0, -1.08), (-3.05, -3.46))
        self.add(toward_arc)
        transmit(self, toward_arc, 1.15, 0, 2.25)
        self.at("sensory receptors")
        receptors = label("Sensory receptors", -1.62, LOW, TEAL)
        self.play(FadeIn(receptors), run_time=0.45)
        self.at("in your eyes")
        self.play(LaggedStart(*[FadeIn(name) for name in names], lag_ratio=0.63), run_time=1.48)
        self.at("turn sights sounds")
        nerve = stream((1.02, 0, -1.02), (-1.49, -1.14))
        self.play(FadeOut(toward_arc), FadeIn(nerve), run_time=0.48)
        transmit(self, nerve, 0.86, 0, 2.14)
        self.at("nerve signals")
        neural_label = label("Nerve signals", -0.25, TOP, TEAL)
        self.play(FadeIn(neural_label), run_time=0.55)
        self.at("every second")
        more = stream((1.17, 0.39, -0.39, -1.17), (-2.53, -2.88, -3.16))
        self.play(FadeOut(names), FadeIn(more), run_time=0.52)
        transmit(self, more, 0.55, 0, 0.96)
        self.at("far more signals")
        focus = spotlight(0, left=-1.51)
        upper, passing, lower = nerve
        passing.set_z_index(1)
        self.play(FadeIn(focus), passing.animate.set_color(GOLD),
                  upper.animate.set_color(QUIET), lower.animate.set_color(QUIET),
                  more.animate.set_color(QUIET), run_time=0.47)
        self.at("your brain can")
        self.play(passing.animate.shift(RIGHT * 4.13), FadeOut(more), FadeOut(upper), FadeOut(lower),
                  run_time=1.88, rate_func=linear)
        self.finish()


class S03SelectiveAttention(SpokenScene):
    def construct(self):
        frame, table, arc, gate, awareness, tag = senses_world()
        speech = waves(-5.79, 0.68, GOLD).scale(1.37, about_point=p(-5.79, 0.68))
        tray = trays()
        clatter = waves(-4.27, -1.10).scale(0.90, about_point=p(-4.27, -1.10))
        cone = spotlight(0.95)
        self.add(frame, table, arc, gate, awareness, tag, speech, tray, clatter)
        self.at("to avoid overload")
        waves_in = stream((0.88, -1.10), (-3.45, -3.82))
        self.add(waves_in)
        self.play(FadeIn(cone), waves_in.animate.shift(RIGHT * 1.1), run_time=1.82)
        self.at("brain uses selective")
        term = label("Selective attention", -0.56, TOP, GOLD, 42)
        self.play(FadeIn(term), run_time=0.62)
        self.at("attention focuses on")
        picked = stream((0.68,), (-1.58, -1.15), GOLD)
        noise = stream((-0.97,), (-1.58, -1.15))
        self.play(FadeOut(waves_in), FadeIn(picked), FadeIn(noise), run_time=0.52)
        self.play(picked.animate.shift(p(2.16, -0.65)), noise.animate.shift(p(1.12, 0.31)),
                  run_time=2.55, rate_func=linear)
        self.at("dimming unrelated")
        self.play(picked.animate.shift(p(2.70, 0.02)), noise.animate.set_color(QUIET),
                  run_time=1.72, rate_func=linear)
        self.play(FadeOut(picked), FadeOut(noise), run_time=0.31)
        self.at("loud cafeteria")
        friend_label = label("Friend’s voice", -4.62, 1.76, GOLD, 30)
        tray_label = label("Clattering trays", -4.59, -1.84, TEAL, 30)
        self.play(FadeIn(friend_label), FadeIn(tray_label), run_time=0.64)
        incoming = stream((0.68,), (-2.46, -2.90), GOLD)
        unwanted = stream((-0.97,), (-2.45, -2.90))
        self.add(incoming, unwanted)
        self.at("lifts a friend's")
        self.play(incoming.animate.shift(p(3.18, -0.68)), unwanted.animate.shift(p(2.30, 0.32)),
                  run_time=1.50, rate_func=linear)
        self.at("dimming clattering trays")
        self.play(incoming.animate.shift(RIGHT * 2.86), unwanted.animate.set_color(QUIET),
                  run_time=1.62, rate_func=linear)
        self.finish()


class S04InattentionalBlindness(SpokenScene):
    def construct(self):
        frame, table, arc, gate, awareness, tag = senses_world()
        goal, other = bottle(), flyer()
        cone = spotlight(0.72)
        self.add(frame, table, arc, gate, awareness, tag, cone)
        self.at("same filter shapes")
        self.play(DrawBorderThenFill(goal), run_time=1.42)
        self.at("searching a packed")
        self.play(DrawBorderThenFill(other), run_time=1.06)
        self.at("your water bottle")
        goal_label = label("Search goal", -5.00, 1.87, GOLD, 30)
        first = stream((0.69,), (-2.68, -3.09))
        self.play(FadeIn(goal_label), FadeIn(first), run_time=0.52)
        transmit(self, first, 1.13, 0, 1.14)
        self.at("bright flyer")
        second = stream((-0.74,), (-3.11, -3.45))
        self.add(second)
        transmit(self, second, 1.65, 0.08, 1.73)

        self.at("call this inattentional")
        term = label("Inattentional blindness", -0.54, TOP, GOLD, 42)
        self.play(Transform(cone, spotlight(0.72, gap=0.22)), FadeIn(term), run_time=0.81)
        self.play(first.animate.shift(p(1.56, -0.66)).set_color(GOLD),
                  second.animate.shift(p(1.21, 0.02)), run_time=1.58, rate_func=linear)
        self.at("gives the bottle priority")
        self.play(first.animate.shift(RIGHT * 3.63), second.animate.set_color(QUIET),
                  run_time=2.24, rate_func=linear)
        self.at("unexpected flyer")
        self.play(FadeOut(second, shift=RIGHT * 0.12), run_time=1.55)
        self.finish()


def competing_inputs():
    listen = VGroup(waves(-5.47, 0.69, GOLD).scale(1.4, about_point=p(-5.47, 0.69)),
                    label("Listen to teacher", -4.60, 1.86, GOLD, 30))
    read = VGroup(phone().move_to(p(-4.68, -0.77)),
                  label("Read message", -4.60, -1.78, BLUE, 30))
    return listen, read


class S05DividedAttention(SpokenScene):
    def construct(self):
        frame, table, arc, gate, awareness, tag = senses_world()
        cone = spotlight(0.72)
        goal, other = bottle(), flyer()
        listen, read = competing_inputs()
        self.add(frame, table, arc, gate, awareness, tag, cone, goal, other)
        self.at("attention acts like")
        gold_train = stream((0.67,), (-1.65, -2.04), GOLD)
        self.add(gold_train)
        self.play(gold_train.animate.shift(p(1.78, -0.67)), run_time=2.68, rate_func=linear)
        self.at("shaping what reaches")
        self.play(gold_train.animate.shift(RIGHT * 3.70), run_time=2.82, rate_func=linear)
        self.at("people call juggling")
        self.play(FadeOut(goal), FadeOut(other), FadeOut(gold_train), FadeOut(cone), run_time=0.59)
        self.play(FadeIn(listen[0]), run_time=0.70)
        self.play(FadeIn(read[0]), run_time=0.70)
        self.at("two demanding thinking")
        self.play(FadeIn(listen[1]), FadeIn(read[1]), run_time=0.58)
        incoming_gold = stream((0.93,), (-3.04, -3.52), GOLD)
        incoming_blue = stream((-0.93,), (-3.04, -3.52), BLUE)
        self.add(incoming_gold, incoming_blue)
        self.play(incoming_gold.animate.shift(p(1.35, -0.16)),
                  incoming_blue.animate.shift(p(1.35, 0.16)), run_time=1.33, rate_func=linear)
        self.at("share limited mental")
        capacity = label("Limited capacity", 0.50, LOW, GOLD)
        self.play(Indicate(gate, color=GOLD, scale_factor=1.055), FadeIn(capacity), run_time=1.19)

        self.at("divided attention splits")
        term = label("Divided attention", -0.55, TOP, GOLD, 42)
        self.play(incoming_gold.animate.shift(p(0.86, -0.25)),
                  incoming_blue.animate.shift(p(0.86, 0.25)), FadeIn(term),
                  run_time=2.35, rate_func=linear)
        self.at("like listening while")
        self.play(incoming_gold.animate.shift(p(0.88, -0.36)),
                  incoming_blue.animate.shift(p(0.88, 0.36)), run_time=2.54, rate_func=linear)
        self.at("tasks compete and interfere")
        flash = burst(0.46, 0)
        self.play(FadeIn(flash, scale=0.62), run_time=0.36)
        self.play(FadeOut(flash, scale=1.48), run_time=0.50)
        result = label("Interference", 3.70, LOW, RED)
        self.play(FadeIn(result), incoming_gold.animate.shift(p(1.68, 0.06)),
                  incoming_blue.animate.shift(p(0.39, -0.16)).set_color(RED),
                  run_time=1.88, rate_func=linear)
        self.play(FadeOut(incoming_blue), run_time=0.44)
        self.finish()


HIGH_TRACK = 1.15
LOW_TRACK = -1.15
TRACK_START = -5.82
TRACK_END = 0.98
SWITCH_X = (-4.44, -2.08, 0.27)
RULE_CENTER = p(3.68, 0.36)


def rule_board():
    """Shared geometry for ordinary switching, the prediction, and the reveal."""
    frame, workspace, tag = stage(), brain(), scope_tag()
    high_rail = Line(p(TRACK_START, HIGH_TRACK), p(TRACK_END, HIGH_TRACK),
                     color=GOLD, stroke_width=8, stroke_opacity=0.47)
    low_rail = Line(p(TRACK_START, LOW_TRACK), p(TRACK_END, LOW_TRACK),
                    color=BLUE, stroke_width=8, stroke_opacity=0.47)
    switches = VGroup(*[
        Line(p(x - 0.47, y), p(x + 0.47, -y), color=SLATE_EDGE, stroke_width=5)
        for x, y in zip(SWITCH_X, (HIGH_TRACK, LOW_TRACK, HIGH_TRACK))
    ])
    rails = VGroup(high_rail, low_rail, switches)
    names = VGroup(label("Math rules", -4.70, 1.83, GOLD, 33),
                   label("Chat rules", -4.70, -1.83, BLUE, 33))
    slot = panel(2.90, 1.84, *RULE_CENTER[:2], "#273C54", SLATE_EDGE, 0.20)
    heading = label("Active rule", 3.68, 1.65, TEXT, 30)
    return frame, workspace, tag, rails, names, slot, heading


def rule_icon(is_math):
    icon = paper() if is_math else phone()
    return icon.move_to(RULE_CENTER)


def switch_ticks():
    return VGroup(*[
        Line(p(x - 0.18, 0), p(x + 0.18, 0), color=TEXT, stroke_width=4)
        for x in SWITCH_X
    ])


def rule_cursor(position):
    return Circle(radius=0.31, stroke_color=TEXT, stroke_width=4,
                  fill_color=GOLD, fill_opacity=1).move_to(position).set_z_index(3)


def switch_cost(x):
    return RoundedRectangle(width=0.81, height=0.46, corner_radius=0.13,
                            fill_color=RED, fill_opacity=1,
                            stroke_color=RED, stroke_width=1).move_to(p(x, 0))


def rule_path(points, color):
    return stroke(points, color, 22).set_stroke(opacity=0.70)


def follow_rule(scene, cursor, x, y, color, seconds, via=()):
    end = p(x, y)
    path = rule_path([cursor.get_center(), *via, end], color)
    scene.play(Create(path), MoveAlongPath(cursor, path.copy()),
               run_time=seconds, rate_func=linear)
    cursor.set_fill(color)


def planned_world():
    """Restore the exact end of the question scene for the still pause and reveal."""
    board = rule_board()
    ticks = switch_ticks()
    cursor = rule_cursor(p(SWITCH_X[0] - 0.09, 0.25))
    path = rule_path([p(TRACK_START, HIGH_TRACK), p(SWITCH_X[0] - 0.47, HIGH_TRACK),
                      cursor.get_center()], GOLD)
    icon = rule_icon(True)
    q = question_card("Planned switches: still a delay?", ("No delay", "Still delayed"),
                      y=TOP, size=39, chip_size=32)
    for choice in q.chips:
        box, text = choice
        box.stretch_to_fit_width(text.width + 1.02)
        box.stretch_to_fit_height(0.78)
        box.set_fill(SLATE, opacity=1)
        text.move_to(box.get_center() + RIGHT * 0.20)
        mark = Circle(radius=0.105, color=TEXT, stroke_width=3)
        mark.move_to(box.get_left() + RIGHT * 0.26)
        choice.add(mark)
    q.chips.arrange(RIGHT, buff=0.32).move_to(p(-2.02, -3.02))
    return board, ticks, path, cursor, icon, q


class S06TaskSwitching(SpokenScene):
    def construct(self):
        frame, workspace, tag, rails, names, slot, heading = rule_board()
        _, table, arc, gate, _, _ = senses_world()
        competing = stream((0,), (1.27, 1.49), GOLD)
        old_inputs = VGroup(*competing_inputs())
        math = rule_icon(True)
        chat = rule_icon(False)
        cursor = rule_cursor(p(TRACK_START, HIGH_TRACK))
        self.add(frame, table, workspace, tag, arc, gate, competing, old_inputs)
        self.at("juggling two jobs")
        self.play(FadeOut(VGroup(table, arc, gate, competing, old_inputs)), run_time=0.50)
        self.play(Create(rails), FadeIn(slot), run_time=0.88)
        self.at("task switching instead")
        term = label("Task switching", -0.57, TOP, GOLD, 42)
        self.play(FadeIn(term), FadeIn(math), FadeIn(cursor), run_time=0.62)
        follow_rule(self, cursor, SWITCH_X[0] - 0.47, HIGH_TRACK, GOLD, 1.72)
        self.at("bounce between two")
        self.play(FadeIn(names), FadeIn(heading), run_time=0.60)
        follow_rule(self, cursor, SWITCH_X[0], 0, GOLD, 0.69)
        self.play(GrowFromCenter(switch_cost(SWITCH_X[0])), run_time=0.31)
        follow_rule(self, cursor, SWITCH_X[0] + 0.47, LOW_TRACK, BLUE, 0.64)
        self.at("between math problems")
        self.play(FadeOut(math), run_time=0.28)
        self.play(FadeIn(chat, shift=LEFT * 0.22), run_time=0.41)
        follow_rule(self, cursor, SWITCH_X[1] - 0.47, LOW_TRACK, BLUE, 1.19)

        self.at("each shift pays")
        follow_rule(self, cursor, SWITCH_X[1], 0, BLUE, 1.08)
        delay = switch_cost(SWITCH_X[1])
        cost_label = label("Switch cost", 3.65, LOW, RED, 33)
        self.at("switch cost extra")
        self.play(GrowFromCenter(delay), FadeIn(cost_label), run_time=0.57)
        self.play(FadeOut(chat), delay.animate.set_stroke(RED, width=6), run_time=1.23)
        self.at("chance of errors")
        follow_rule(self, cursor, SWITCH_X[1] + 0.47, HIGH_TRACK, GOLD, 0.80)
        slip = burst(4.65, -0.05).scale(0.73)
        self.play(FadeIn(math, shift=LEFT * 0.25), FadeIn(slip), run_time=0.48)
        self.play(FadeOut(slip), run_time=0.30)
        follow_rule(self, cursor, SWITCH_X[2] - 0.47, HIGH_TRACK, GOLD, 1.38)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        board, ticks, path, cursor, icon, q = planned_world()
        name = label("Planned switches", -0.50, TOP, TEXT, 38)
        phone_scale = 0.75
        ping = phone().scale(phone_scale).move_to(p(5.55, -1.60))
        ping_rings = buzz(ping.get_center()).scale(phone_scale, about_point=ping.get_center())
        self.add(*board, icon, ping, ping_rings)
        self.at("no surprise phone alert")
        self.play(FadeOut(ping_rings), FadeOut(ping), run_time=1.90)
        self.at("instead you know")
        self.play(FadeIn(name), LaggedStart(*[GrowFromCenter(tick) for tick in ticks], lag_ratio=0.42),
                  run_time=1.36)
        self.at("between two rule sets")
        cursor.move_to(path.get_start())
        self.play(Create(path), MoveAlongPath(cursor, path.copy()), run_time=1.93, rate_func=linear)
        self.at("does knowing a switch")
        self.play(swap(name, q.question, run_time=0.72))
        self.at("erase the delay")
        self.play(FadeIn(q.chips[0]), run_time=0.62)
        self.at("delay still happen")
        self.play(FadeIn(q.chips[1], shift=LEFT * 3.05), run_time=2.08, rate_func=linear)
        self.finish()


class S08PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        board, ticks, path, cursor, icon, q = planned_world()
        self.add(*board, ticks, path, cursor, icon, q)
        self.wait(4.5)


class S09Reveal(SpokenScene):
    def construct(self):
        board, ticks, path, cursor, math, q = planned_world()
        chat = rule_icon(False)
        self.add(*board, ticks, path, cursor, math, q)
        self.at("a delay still happens")
        choice = q.chips[1]
        choice[0].set_fill(RED, opacity=1).set_stroke(RED, width=3.5)
        choice[1].set_color(BG)
        choice[2].set_fill(BG, opacity=1).set_stroke(BG)
        first = switch_cost(SWITCH_X[0])
        self.play(GrowFromCenter(first), run_time=1.52)
        self.at("even when you expect")
        self.play(FadeOut(q), run_time=0.65)
        follow_rule(self, cursor, SWITCH_X[0], 0, GOLD, 0.61)
        self.at("brain must prepare")
        prepare = label("Prepare next rule", 3.68, LOW, BLUE)
        old_rule = math.copy().set_opacity(0.35)
        old_rule.move_to(p(2.74, 0.36)).scale(0.67)
        self.play(FadeOut(math), FadeIn(old_rule), run_time=0.39)
        self.play(FadeIn(prepare), FadeIn(chat, shift=LEFT * 0.49), run_time=1.47)

        self.at("overcome interference")
        previous = label("Previous rule fades", 3.68, LOW, TEXT)
        self.play(swap(prepare, previous, run_time=0.65),
                  FadeOut(old_rule), run_time=1.31)
        follow_rule(self, cursor, SWITCH_X[0] + 0.47, LOW_TRACK, BLUE, 0.71)
        follow_rule(self, cursor, SWITCH_X[1], 0, BLUE, 1.61,
                    via=[p(SWITCH_X[1] - 0.47, LOW_TRACK)])
        self.at("both steps take extra")
        delay = label("Extra time", 3.68, LOW, RED)
        second = switch_cost(SWITCH_X[1])
        self.play(swap(previous, delay, run_time=0.65), GrowFromCenter(second), run_time=0.84)
        self.play(FadeOut(chat), run_time=0.37)
        follow_rule(self, cursor, SWITCH_X[1] + 0.47, HIGH_TRACK, GOLD, 0.61)
        self.at("raise the chance of errors")
        slip = burst(4.66, -0.04).scale(0.73)
        errors = label("Chance of errors ↑", 3.68, LOW, RED)
        self.play(swap(delay, errors, run_time=0.60), FadeIn(math), FadeIn(slip), run_time=0.69)
        self.play(FadeOut(slip), run_time=0.27)
        follow_rule(self, cursor, SWITCH_X[2], 0, GOLD, 0.99,
                    via=[p(SWITCH_X[2] - 0.47, HIGH_TRACK)])
        self.play(GrowFromCenter(switch_cost(SWITCH_X[2])), run_time=0.44)
        self.finish()


READ_ROWS = (1.11, 0.59, 0.07, -0.45, -0.97)


def reading_world():
    cover = panel(5.07, 4.04, -3.35, 0, "#493E2D", GOLD, 0.23)
    leaf = panel(4.56, 3.55, -3.35, 0, "#2A2930", "#8E784C", 0.13)
    rules = VGroup(*[
        Line(p(-5.25, y), p(end, y), color="#81734F", stroke_width=7)
        for y, end in zip(READ_ROWS, (-1.48, -2.17, -1.56, -1.72, -2.80))
    ])
    saved = reading_highlight(READ_ROWS[0], -2.34, GOLD)
    return stage(), VGroup(cover, leaf, rules), saved, scope_tag()


def reading_highlight(y, end, color):
    return Polygon(p(-5.25, y - 0.18), p(end, y - 0.18), p(end + 0.18, y),
                   p(end, y + 0.18), p(-5.25, y + 0.18),
                   fill_color=color, fill_opacity=0.78, stroke_width=0)


class S10PhoneAlerts(SpokenScene):
    def construct(self):
        frame, book, progress, tag = reading_world()
        phone_scale = 1.78
        receiver = phone().scale(phone_scale).move_to(p(3.72, 0.53))
        story = label("Reading a story", -2.56, TOP, GOLD, 42)
        self.add(frame, book, tag, receiver)
        self.at("that is why checking")
        self.play(GrowFromEdge(progress, LEFT), FadeIn(story),
                  run_time=1.33, rate_func=linear)
        self.at("phone alert during")
        rings = buzz(receiver.get_center()).scale(phone_scale, about_point=receiver.get_center())
        alert = label("Alert", 3.72, 1.90, BLUE)
        attention = packet(BLUE, radius=0.15).move_to(p(0.05, 1.11))
        self.play(Create(rings), FadeIn(alert), FadeIn(attention), run_time=0.73)
        self.at("costs more than")
        transmit(self, attention, 0.97, -0.50, 1.31)
        self.at("a quick glance")
        glance = label("Quick glance", 3.72, -0.98, BLUE)
        self.play(FadeOut(rings), FadeIn(glance),
                  Indicate(receiver, color=BLUE, scale_factor=1.065), run_time=1.15)
        self.play(FadeOut(attention), run_time=0.38)

        self.at("jumping back to")
        recover = label("Switch cost", 3.72, -0.98, RED)
        lost = reading_highlight(READ_ROWS[3], -2.67, RED)
        self.play(swap(glance, recover, run_time=0.70), FadeOut(progress), run_time=0.77)
        self.play(FadeIn(lost), run_time=0.39)
        self.at("lose your place")
        self.play(Transform(lost, reading_highlight(READ_ROWS[1], -2.91, RED)),
                  run_time=1.28, rate_func=linear)
        self.at("interrupting reading")
        self.play(Transform(lost, reading_highlight(READ_ROWS[0], -4.15, RED)),
                  run_time=0.94, rate_func=linear)
        self.at("can slow work")
        self.play(Transform(lost, progress.copy()), run_time=1.90, rate_func=linear)
        self.at("though effects vary")
        qualifier = label("Effects vary", 3.72, -1.61, TEXT, 31)
        self.play(FadeIn(qualifier), FadeOut(alert), run_time=0.55)
        continued = reading_highlight(READ_ROWS[1], -3.15, GOLD)
        self.play(GrowFromEdge(continued, LEFT), lost.animate.set_fill(GOLD, opacity=0.25),
                  run_time=1.85, rate_func=linear)
        self.finish()


def trial_preview():
    card = panel(5.14, 2.85, 3.67, -0.14, "#293B52", SLATE_EDGE, 0.20)
    left = VGroup(*[Line(p(1.55, y), p(3.11, y),
                         color=color, stroke_width=6)
                    for y, color in ((0.55, GOLD), (0.22, BLUE))])
    right = VGroup(*[
        RoundedRectangle(width=0.32, height=0.39, corner_radius=0.06,
                         stroke_color=color, stroke_width=3, fill_opacity=0).move_to(p(x, 0.39))
        for x, color in zip((3.80, 4.29, 4.78, 5.27, 5.76), (GOLD, BLUE, GOLD, BLUE, GOLD))
    ])
    watch = VGroup(Circle(radius=0.26, color=TEXT, stroke_width=3),
                   Line(p(0, 0.33), p(0, 0.42), color=TEXT, stroke_width=4),
                   stroke([p(0, 0.14), ORIGIN, p(0.10, -0.07)], TEXT, 3)).move_to(p(3.63, -0.53))
    labels = VGroup(label("Separate", 2.33, 0.99, TEXT, 28),
                    label("Alternating", 4.78, 0.99, TEXT, 28))
    return card, left, right, watch, labels


class S11ReturnAndHandoff(SpokenScene):
    def construct(self):
        frame, table, arc, gate, awareness, tag = senses_world()
        sheet, mobile, sounds, video, voice = kitchen()
        cone = spotlight(-0.08)
        self.add(frame, table, awareness, arc, gate, cone, sheet, mobile, sounds, video, tag)
        self.at("back at the kitchen")
        distractions = VGroup(stream((-0.20,), (-3.18, -3.68), BLUE),
                              stream((-1.26,), (-3.18, -3.68), TEAL))
        self.add(distractions)
        self.play(distractions.animate.shift(p(1.85, 0.21)), run_time=2.72, rate_func=linear)
        self.at("hit this limit")
        rings = buzz(mobile.get_center())
        self.play(Create(rings), distractions.animate.shift(p(0.85, 0)).set_color(QUIET),
                  run_time=1.69)
        self.at("fewer alerts mean")
        self.play(FadeOut(rings), FadeOut(distractions),
                  mobile.animate.shift(LEFT * 0.59).set_opacity(0.43), run_time=1.45)
        self.at("a phone to pull")
        self.play(Transform(cone, spotlight(1.40)), run_time=1.72)
        self.at("finishing one demanding")
        focused = stream((1.35,), (-3.16, -3.66), GOLD)
        self.add(focused)
        self.play(focused.animate.shift(p(3.39, -1.35)),
                  cone.animate.set_fill(GOLD, opacity=0.52), run_time=2.42, rate_func=linear)
        self.at("protect focus because")
        beam = Polygon(p(GATE_X, -0.26), p(3.55, -0.38), p(3.55, 0.38), p(GATE_X, 0.26),
                       fill_color=GOLD, fill_opacity=0.42, stroke_width=0)
        self.play(GrowFromEdge(beam, LEFT), focused.animate.shift(RIGHT * 3.39),
                  run_time=1.55, rate_func=linear)
        math_in_focus = paper().scale(1.36).move_to(p(3.68, 0.12))
        self.play(FadeOut(focused), FadeIn(math_in_focus), run_time=1.22)
        self.play(FadeOut(beam), run_time=0.57)

        self.at("next time")
        card, left, right, watch, labels = trial_preview()
        self.play(FadeOut(awareness), FadeOut(math_in_focus), run_time=0.32)
        self.play(FadeIn(card), Create(left), FadeIn(watch), run_time=0.88)
        self.play(FadeIn(labels[0]), run_time=0.46)
        self.at("in alternating order")
        self.play(LaggedStart(*[Create(slot) for slot in right], lag_ratio=0.27), run_time=1.29)
        self.play(FadeIn(labels[1]), run_time=0.47)
        self.finish()


class S12End(EndCard):
    LINE = "Limited attention filters what you notice and makes demanding tasks compete."
