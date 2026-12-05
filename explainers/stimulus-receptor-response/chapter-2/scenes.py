"""Chapter 2 of Stimulus, Receptor, Message, Response.

Color map from Chapter 1: white for the figure, timer and measured intervals, gold
for the sound cue, yellow for light, teal for receptors, blue for nerve messages,
purple for brain, red for movement and cyan for memory.
"""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

from bp_parts import *
from bp_style import EndCard


# Both chapters use the very same track, nerve, brain and stopwatch artwork.
_reference = spec_from_file_location("stimulus_receptor_response_chapter_1", Path(__file__).resolve().parents[1] / "scenes.py")
chapter_one = module_from_spec(_reference)
_reference.loader.exec_module(chapter_one)

PURPLE, CYAN = chapter_one.PURPLE, chapter_one.CYAN
FIELD, BODY, FAR_LIMB = chapter_one.FIELD, chapter_one.BODY, chapter_one.FAR_LIMB
RAIL, INK = chapter_one.RAIL, chapter_one.INK
pt, line, contour = chapter_one.pt, chapter_one.line, chapter_one.contour
surface, tag, heading = chapter_one.surface, chapter_one.tag, chapter_one.heading
packet, travel = chapter_one.packet, chapter_one.travel

BRAIN_CENTER = (-3.60, 0.24)
TIMER_CENTER = (5.44, 2.32)
DISPLAY_CENTER = (2.52, 0.94)
KEYBOARD_CENTER = (2.52, -1.52)
KEY_OFFSETS = (-1.65, -0.55, 0.55, 1.65)
MATCH = 2
RESET, MOVEMENT, REGISTERED, CHOICE_TIME = (PI / 2, 0.04, -0.84, -1.59)
FIRST_MS, SECOND_MS = 240, 310
BAR_Y = (0.99, -0.71)
QUESTION = "Faster? By how much?"


def plate(width, height, xy, stroke=RAIL, fill=INK, radius=0.16, weight=2.5):
    return RoundedRectangle(width=width, height=height, corner_radius=radius,
                            stroke_color=stroke, stroke_width=weight,
                            fill_color=fill, fill_opacity=1).move_to(pt(xy))


def brain():
    return chapter_one.hub(BRAIN_CENTER, scale=3.9)


def brain_step(words):
    return heading(words, (-3.52, -0.36), TEXT, size=31)


def timer(angle=RESET):
    return (chapter_one.stopwatch(angle)
            .scale(0.59, about_point=pt((4.71, 1.26)))
            .shift(pt(TIMER_CENTER) - pt((4.71, 1.26))))


def advance(clock, start, end):
    """Change the hand and its elapsed sector together over the depicted interval."""
    rim, _, elapsed, hand, _ = clock
    center, radius = rim.get_center(), rim.width / 2

    def show_time(_clock, alpha):
        angle = interpolate(start, end, alpha)
        elapsed.become(Sector(radius=radius * 0.93, start_angle=angle,
                              angle=max(0.0001, PI / 2 - angle), arc_center=center,
                              stroke_width=0, fill_color=WHITE, fill_opacity=0.67))
        hand.put_start_and_end_on(center, center + radius * 0.85 * pt((np.cos(angle), np.sin(angle))))

    return UpdateFromAlphaFunc(clock, show_time)


def key(x, pressed=False):
    y = -2.09 - (0.10 if pressed else 0)
    base = plate(0.96, 0.61, (x, -2.21), RED, "#562D39", radius=0.11)
    top = plate(0.90, 0.53, (x, y), RED, RED if pressed else "#803F49", radius=0.10)
    return VGroup(base, top)


def finger(x, pressed=False):
    """The base stays fixed while the fingertip bends down to the key."""
    bend = 0.39 if pressed else 0.0
    return contour(
        (x - 0.21, -0.72),
        ((x - 0.29, -1.00), (x - 0.24, -1.32 - bend), (x - 0.20, -1.49 - bend)),
        ((x - 0.16, -1.69 - bend), (x + 0.14, -1.69 - bend), (x + 0.20, -1.51 - bend)),
        ((x + 0.24, -1.37 - bend), (x + 0.25, -1.05), (x + 0.19, -0.72)),
        color=RED, width=3.1, fill="#954957",
    )


def hand(offsets=(0,), pressed=None):
    xs = [KEYBOARD_CENTER[0] + offset for offset in offsets]
    x0, x1 = xs[0], xs[-1]
    palm = contour(
        (x0 - 0.28, -0.78),
        ((x0 - 0.36, -0.59), (x0 - 0.20, -0.37), (x0 + 0.14, -0.37)),
        (x1 + 0.32, -0.37), ((x1 + 0.67, -0.37), (x1 + 0.67, -0.77), (x1 + 0.36, -0.88)),
        (x0 + 0.20, -0.93), ((x0, -0.97), (x0 - 0.22, -0.99), (x0 - 0.28, -0.78)),
        color=RED, width=3.1, fill="#783D4D",
    )
    fingers = VGroup(*(finger(x, i == pressed) for i, x in enumerate(xs)))
    return VGroup(palm, fingers)


def cue(xy, size=46):
    return heading("X", xy, YELLOW, size)


def keyboard(choice=False, active=False, pressed=False):
    """The single and four-choice tasks share the display, the keypad and their landmarks."""
    offsets = KEY_OFFSETS if choice else (0,)
    index = MATCH if choice else 0
    xs = [DISPLAY_CENTER[0] + offset for offset in offsets]
    display = plate(4.88, 1.74, DISPLAY_CENTER, RAIL, FAR_LIMB)
    cells = VGroup(*(plate(0.96 if choice else 1.58, 1.19, (x, DISPLAY_CENTER[1]),
                           "#AEB9CB", INK, radius=0.11) for x in xs))
    if active:
        cells[index].set_stroke(YELLOW, width=3)
    board = plate(4.88, 2.34, KEYBOARD_CENTER, RAIL, FAR_LIMB)
    keys = VGroup(*(key(x, pressed and i == index) for i, x in enumerate(xs)))
    return (display, cells, board, keys, hand(offsets, index if pressed else None),
            cue((xs[index], DISPLAY_CENTER[1])))


def sensory_path(long=False):
    start = (3.87, 0.94) if long else (0.13, 0.94)
    return contour(start, ((0.23, 0.94), (-0.91, 1.07), (-1.26, 0.94)),
                   color=BLUE, width=5)


def signal(path, at=0):
    return packet(path, at).scale(1.85)


def motor_path(x):
    return contour((-1.32, -0.35), ((-0.68, -0.56), (-0.89, -1.41), (-0.09, -1.43)),
                   ((0.45, -1.43), (x - 0.82, -0.72), (x, -0.72)), color=BLUE, width=5)


def fibers(path):
    return VGroup(path.copy().shift(UP * 0.30), path, path.copy().shift(DOWN * 0.30))


def face(xy, scale=1):
    """A repeatable face with the same features in perception and in memory."""
    head = Ellipse(width=1.58, height=1.95, stroke_color=TEXT, stroke_width=3.5,
                   fill_color=BODY, fill_opacity=1)
    hair = contour((-0.70, 0.37), ((-0.44, 0.86), (0.30, 0.86), (0.62, 0.46)),
                   ((0.21, 0.50), (-0.09, 0.49), (-0.27, 0.30)), color=TEXT, width=3)
    eyes = VGroup(Dot(pt((-0.29, 0.17)), 0.069, color=WHITE),
                  Dot(pt((0.27, 0.17)), 0.069, color=WHITE))
    smile = ArcBetweenPoints(pt((-0.28, -0.35)), pt((0.28, -0.35)),
                             angle=0.95, color=TEXT, stroke_width=3)
    return VGroup(head, hair, eyes, smile).scale(scale, about_point=ORIGIN).shift(pt(xy))


def memory_symbol():
    tile, _ = chapter_one.memory_tile()
    tile.stretch_to_fit_width(2.25).stretch_to_fit_height(2.39).move_to(pt((-3.56, 0.16)))
    return tile


class S00LinkAndQuestion(SpokenScene):
    def construct(self):
        world = chapter_one.sprint()
        clock = chapter_one.stopwatch(-0.24)
        self.add(surface(), world, clock, tag())
        self.at("the sprinter pushed")
        self.play(Transform(world.front_leg, chapter_one.sprint_leg(True)),
                  world.face.animate.set_stroke(RED, 7), run_time=0.64)
        self.play(world[-1].animate.shift(LEFT * 0.64 + UP * 0.23), run_time=1.12)
        self.at("what if there's a choice", lead=0.52)
        keys = VGroup(*(key(DISPLAY_CENTER[0] + dx).shift(LEFT * 2.52 + UP * 2.01)
                        for dx in KEY_OFFSETS))
        blocks = VGroup(world[1], world[2])
        question = question_card("What if there’s a choice?", y=1.90, size=42)
        self.play(FadeOut(world[-1]), FadeOut(world[0]), FadeOut(clock),
                  ReplacementTransform(blocks, keys), run_time=0.76)
        self.play(Write(question), run_time=0.66)

        self.at("specialized sensors", lead=0.14)
        sensor = chapter_one.receptor((2.97, 0.45)).scale(5.6)
        self.play(FadeOut(question), FadeOut(keys), DrawBorderThenFill(sensor), run_time=0.85)
        sensor_label = place_label(heading("Receptor", (0, 0), TEAL, 36), sensor,
                                   dirs=(DOWN,), buff=0.43)
        self.at("called receptors", lead=0.40)
        self.play(FadeIn(sensor_label), run_time=0.40)
        sound_front = (4.95, 0.45)
        stimulus = chapter_one.sound(sound_front, scale=1.04).rotate(PI, about_point=pt(sound_front))
        self.at("detect changes", lead=0.12)
        self.play(FadeIn(stimulus), run_time=0.40)
        self.play(stimulus.animate.shift(LEFT * 0.65), run_time=1.02)
        self.play(chapter_one.activate(sensor), FadeOut(stimulus), run_time=0.53)

        path = sensory_path(long=True)
        nerve = fibers(path)
        sheath = contour(
            (-1.05, 0.24), (3.79, 0.24),
            ((4.10, 0.24), (4.30, 0.51), (4.30, 0.94)),
            ((4.30, 1.37), (4.10, 1.64), (3.79, 1.64)),
            (-1.05, 1.64), ((-1.44, 1.64), (-1.49, 0.24), (-1.05, 0.24)),
            color=BLUE, width=2.5, fill="#20394D",
        )
        message = signal(path)
        self.at("they start messages", lead=0.42)
        active_sensor = chapter_one.receptor((4.51, 0.94), opacity=0.93).scale(3.10)
        self.play(FadeOut(sensor_label), Transform(sensor, active_sensor), run_time=0.44)
        self.play(DrawBorderThenFill(sheath), Create(nerve), run_time=0.60)
        self.bring_to_front(nerve, sensor)
        self.play(FadeIn(message), run_time=0.28)
        self.play(travel(message, path, end=0.29), run_time=1.38, rate_func=linear)
        self.at("bundles of fibers", lead=0.42)
        detail = plate(5.88, 2.60, (-2.63, -1.38), BLUE, "#20394D", radius=0.25)
        enlarged = VGroup(*(line((-5.09, y), (-0.15, y), BLUE, 10)
                            for y in (-2.05, -1.38, -0.71)))
        connector = line((0.55, 0.65), (-0.17, -0.15), BLUE, 3)
        self.play(DrawBorderThenFill(detail), Create(connector), run_time=0.59)
        self.play(LaggedStart(*(Create(fiber) for fiber in enlarged), lag_ratio=0.20), run_time=0.68)
        nerve_label = heading("Nerve fibers", (-3.71, 0.29), BLUE, size=35)
        self.play(FadeIn(nerve_label), run_time=0.43)
        detail_message = signal(enlarged[1], at=1)
        self.add(detail_message)
        self.play(travel(detail_message, enlarged[1], start=1, end=0),
                  travel(message, path, start=0.29, end=0.62), run_time=1.57, rate_func=linear)
        self.at("now follow a message", lead=0.40)
        hub = brain()
        self.play(FadeOut(VGroup(nerve_label, detail_message, enlarged, detail, connector)),
                  run_time=0.35)
        self.play(FadeIn(hub), FadeOut(sheath), travel(message, path, start=0.62),
                  run_time=1.40, rate_func=linear)
        self.play(FadeOut(sensor), FadeOut(nerve[0]), FadeOut(nerve[2]), FadeOut(message),
                  run_time=0.50)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Stimulus, Receptor, Message, Response"
    TITLE = "From Message to Choice or Memory"

    def construct(self):
        route = sensory_path(long=True)
        self.add(surface(), brain(), route, tag())
        title = fit_text(self.TITLE, max_w=6.5, size=49, min_size=45, max_lines=2,
                         font=TITLE_FONT).move_to(pt((2.38, -0.39)))
        rule = line((1.49, -1.54), (3.27, -1.54), GOLD, 4)
        message = signal(route)
        self.add(message)
        self.play(FadeIn(title), GrowFromCenter(rule), travel(message, route, end=0.16),
                  run_time=self.beat(0.23), rate_func=linear)
        self.play(travel(message, route, start=0.16, end=0.53),
                  run_time=self.beat(0.765), rate_func=linear)


class S02ActionOrMemory(SpokenScene):
    def construct(self):
        hub, route = brain(), sensory_path(long=True)
        message = signal(route, 0.53)
        self.add(surface(), hub, route, message, tag())
        self.at("the brain sorts")
        self.play(travel(message, route, start=0.53), run_time=1.15, rate_func=linear)
        branch = contour((-1.26, 0.94), ((-1.91, 1.00), (-2.56, 0.35), (-3.45, 0.18)),
                         color=BLUE, width=6)
        self.play(Create(branch), FadeOut(route), run_time=0.60)
        self.play(travel(message, branch), hub[0].animate.set_fill(PURPLE, 0.58),
                  hub[1].animate.set_stroke(WHITE, 5), run_time=1.24, rate_func=linear)
        self.at("what happens next")
        self.play(FadeOut(branch), FadeOut(message), hub[0].animate.set_fill("#493E61", 1),
                  hub[1].animate.set_stroke(PURPLE, 2.2), run_time=1.06)

        output = motor_path(2.52)
        hand_relaxed = hand().scale(1.52, about_point=pt((2.52, -0.55)))
        hand_bent = hand(pressed=0).scale(1.52, about_point=pt((2.52, -0.55)))
        motor = packet(output)
        self.at("it can use a message", lead=0.62)
        self.play(FadeIn(hand_relaxed), Create(output), FadeIn(motor), run_time=0.69)
        self.play(travel(motor, output), run_time=1.68, rate_func=linear)
        self.at("immediate action", lead=0.16)
        self.play(Transform(hand_relaxed, hand_bent), FadeOut(motor), run_time=0.65)
        action_label = heading("Immediate action", (2.61, 0.94), RED, size=36)
        self.play(FadeIn(action_label), run_time=0.42)

        self.at("the brain can also", lead=0.34)
        tile = memory_symbol()
        self.play(FadeOut(output), FadeOut(hand_relaxed), FadeOut(action_label),
                  DrawBorderThenFill(tile), run_time=0.80)
        stored_face = face((-3.56, 0.16), scale=0.91)
        self.at("keep information", lead=0.30)
        self.play(DrawBorderThenFill(stored_face), run_time=1.42)
        self.at("as a memory", lead=0.20)
        label = place_label(heading("Memory", (0, 0), CYAN, 35), hub, dirs=(DOWN,), buff=0.43)
        self.play(FadeIn(label), run_time=0.60)

        self.at("think of a face", lead=0.22)
        seen = face((2.58, -0.05), scale=1.64)
        self.play(DrawBorderThenFill(seen), run_time=1.22)
        self.at("see that person again", lead=0.10)
        self.play(tile.animate.set_fill("#245556").set_stroke(CYAN, width=7),
                  stored_face[2].animate.set_color(CYAN), run_time=0.60)
        self.play(FadeOut(seen), FadeOut(label), FadeOut(stored_face), FadeOut(tile), run_time=0.47)
        self.finish()


class S03SimpleTask(SpokenScene):
    def construct(self):
        hub, clock = brain(), timer()
        display, cells, board, keys, fingers, x_mark = keyboard()
        self.add(surface(), hub, tag())
        self.at("when a message leads")
        self.play(FadeIn(board), FadeIn(keys), FadeIn(fingers), run_time=1.09)
        self.at("you can measure", lead=0.38)
        self.play(FadeIn(clock), FadeIn(display), FadeIn(cells), run_time=0.98)
        reaction = heading("Reaction time", (-3.51, 2.74), TEXT, size=36)
        self.play(FadeIn(reaction), run_time=0.45)

        input_route, output_route = sensory_path(), motor_path(2.52)
        arrival, outgoing = packet(input_route), packet(output_route)
        self.at("from the cue", lead=0.25)
        self.play(FadeIn(x_mark), cells[0].animate.set_stroke(YELLOW, width=3),
                  advance(clock, RESET, 1.21), run_time=0.47)
        self.at("signal to act", lead=0.32)
        self.play(Create(input_route), FadeIn(arrival), run_time=0.36)
        self.play(travel(arrival, input_route), advance(clock, 1.21, 0.73),
                  run_time=0.62, rate_func=linear)
        self.play(FadeOut(arrival), FadeIn(outgoing), Create(output_route), run_time=0.26)
        self.play(travel(outgoing, output_route), advance(clock, 0.73, 0.23),
                  run_time=0.58, rate_func=linear)
        self.at("start of movement", lead=0)
        resting_x = KEYBOARD_CENTER[0]
        starting_finger = finger(resting_x, pressed=True).shift(UP * 0.21)
        self.play(Transform(fingers[1][0], starting_finger), FadeOut(outgoing),
                  advance(clock, 0.23, MOVEMENT), run_time=0.49)

        self.at("in one keyboard study", lead=0.45)
        study = heading("Keyboard study", (-3.51, 2.74), TEXT, size=36)
        self.play(swap(reaction, study, run_time=0.85), FadeOut(x_mark),
                  Transform(fingers[1][0], finger(resting_x)), Transform(clock, timer()),
                  cells[0].animate.set_stroke("#AEB9CB", width=2.5),
                  FadeOut(input_route), FadeOut(output_route), run_time=0.85)
        self.at("adults pressed a key", lead=0.20)
        self.play(keys[0][1].animate.set_stroke(RED, width=5), run_time=0.54)
        self.at("when an x appeared", lead=0.30)
        self.play(FadeIn(x_mark), cells[0].animate.set_stroke(YELLOW, width=3),
                  advance(clock, RESET, 1.20), run_time=0.41)
        arrival.move_to(input_route.get_start())
        self.play(Create(input_route), FadeIn(arrival), run_time=0.32)
        self.play(travel(arrival, input_route), advance(clock, 1.20, 0.75),
                  run_time=1.04, rate_func=linear)
        outgoing.move_to(output_route.get_start())
        self.play(FadeOut(arrival), Create(output_route), FadeIn(outgoing), run_time=0.46)
        self.at("timer ran until", lead=0.15)
        self.play(travel(outgoing, output_route), advance(clock, 0.75, MOVEMENT),
                  run_time=1.11, rate_func=linear)
        self.at("key press registered", lead=0.12)
        self.play(Transform(fingers[1][0], finger(resting_x, pressed=True)),
                  Transform(keys[0], key(resting_x, pressed=True)), FadeOut(outgoing),
                  advance(clock, MOVEMENT, REGISTERED), run_time=0.60)
        self.at("measured response time")
        response = heading("Response time", (-3.51, 2.74), TEXT, size=36)
        self.play(swap(study, response, run_time=0.78), FadeOut(input_route),
                  FadeOut(output_route), run_time=0.78)
        self.at("finger movement", lead=0.40)
        self.play(Indicate(fingers[1][0], color=RED, scale_factor=1.05),
                  run_time=0.88)
        self.play(FadeOut(response), run_time=0.37)
        self.finish()


class S04ChoiceMath(SpokenScene):
    def construct(self):
        hub, clock = brain(), timer(REGISTERED)
        display, cells, board, keys, fingers, single_x = keyboard(active=True, pressed=True)
        self.add(surface(), hub, display, cells, board, keys, fingers, single_x, clock, tag())
        _, four_cells, _, four_keys, four_fingers, x_mark = keyboard(choice=True)
        self.at("in the other task")
        self.play(FadeOut(single_x), Transform(clock, timer()),
                  cells[0].animate.set_stroke("#AEB9CB", width=2.5), run_time=0.82)
        self.at("watched four boxes", lead=0.48)
        self.play(ReplacementTransform(cells, four_cells), run_time=1.04)
        self.at("with four fingers", lead=0.23)
        self.play(ReplacementTransform(fingers, four_fingers),
                  ReplacementTransform(keys, four_keys), run_time=1.60)

        route = sensory_path()
        message = signal(route)
        self.at("the x could appear", lead=0.10)
        self.play(FadeIn(x_mark), four_cells[MATCH].animate.set_stroke(YELLOW, width=6).set_fill("#695A27"),
                  advance(clock, RESET, 1.28), run_time=0.56)
        self.play(Create(route), FadeIn(message), run_time=0.43)
        self.play(travel(message, route), advance(clock, 1.28, 0.63),
                  run_time=1.61, rate_func=linear)
        self.at("spot which box", lead=0.42)
        spot = brain_step("spot the box")
        self.play(FadeOut(message), FadeOut(route), FadeIn(spot),
                  hub[1].animate.set_stroke(WHITE, 4.8), run_time=0.58)
        self.play(four_cells[MATCH].animate.set_stroke(YELLOW, width=4).set_fill(INK),
                  advance(clock, 0.63, -0.18), run_time=1.84, rate_func=linear)

        self.at("pick the key", lead=0.53)
        pick = brain_step("pick the key")
        self.play(swap(spot, pick, run_time=0.68),
                  four_keys[MATCH][1].animate.set_fill("#AE555B"),
                  advance(clock, -0.18, -0.68), run_time=0.68)
        _, _, _, pressed_keys, pressed_fingers, _ = keyboard(choice=True, pressed=True)
        self.play(FadeOut(pick), hub[1].animate.set_stroke(PURPLE, 2.2),
                  Transform(four_fingers[1][MATCH], pressed_fingers[1][MATCH]),
                  Transform(four_keys[MATCH], pressed_keys[MATCH]),
                  advance(clock, -0.68, CHOICE_TIME), run_time=0.76)
        self.finish()


class S05GuidingIdea(SpokenScene):
    def construct(self):
        hub, clock = brain(), timer(CHOICE_TIME)
        display, cells, board, keys, fingers, x_mark = keyboard(choice=True, active=True, pressed=True)
        self.add(surface(), hub, display, cells, board, keys, fingers, x_mark, clock, tag())

        x = KEYBOARD_CENTER[0] + KEY_OFFSETS[MATCH]
        resting = finger(x)
        bending = finger(x, pressed=True)
        muscle = chapter_one.muscle((x, -1.09), angle=-PI / 2).scale(0.61)
        contracted = chapter_one.muscle((x, -1.10), angle=-PI / 2, tense=True).scale(0.61)
        output_route = motor_path(x)
        outgoing = signal(output_route)
        self.at("once the brain picks")
        pick = brain_step("pick the key")
        self.play(FadeIn(pick), Transform(clock, timer(-0.68)),
                  Transform(fingers[1][MATCH], resting), Transform(keys[MATCH], key(x)),
                  hub[0].animate.set_fill(PURPLE, 0.60), run_time=0.86)
        self.at("a message travels", lead=0.35)
        self.play(FadeOut(pick), Create(output_route), FadeIn(outgoing), run_time=0.58)
        self.play(travel(outgoing, output_route), advance(clock, -0.68, -1.12),
                  hub[0].animate.set_fill("#493E61", 1), run_time=1.58, rate_func=linear)
        self.at("the muscles that move", lead=0.27)
        self.play(FadeIn(muscle), FadeOut(outgoing),
                  fingers[1][MATCH].animate.set_fill(RED, 0.80), run_time=0.48)
        self.play(Transform(muscle, contracted), Transform(fingers[1][MATCH], bending),
                  Transform(keys[MATCH], key(x, pressed=True)),
                  advance(clock, -1.12, CHOICE_TIME), run_time=0.94)

        self.at("spotting the box", lead=0.34)
        route = sensory_path()
        incoming = signal(route)
        spot = brain_step("spot the box")
        self.play(FadeOut(muscle), FadeOut(output_route), Transform(clock, timer(RESET)),
                  Transform(fingers[1][MATCH], resting), Transform(keys[MATCH], key(x)),
                  Create(route), FadeIn(incoming), run_time=0.42)
        self.play(travel(incoming, route), advance(clock, RESET, 0.58),
                  run_time=0.48, rate_func=linear)
        self.play(FadeIn(spot), FadeOut(route), FadeOut(incoming), run_time=0.34)
        self.at("picking the key", lead=0.10)
        self.play(swap(spot, pick, run_time=0.66), advance(clock, 0.58, -0.39),
                  run_time=0.66)
        self.at("before that message", lead=0.18)
        outgoing.move_to(output_route.get_start())
        self.play(FadeOut(pick), Create(output_route), FadeIn(outgoing), run_time=0.45)
        self.play(travel(outgoing, output_route), advance(clock, -0.39, -1.12),
                  run_time=1.04, rate_func=linear)
        self.play(FadeOut(outgoing), Transform(fingers[1][MATCH], bending),
                  Transform(keys[MATCH], key(x, pressed=True)),
                  advance(clock, -1.12, CHOICE_TIME), run_time=0.59)

        self.at("queues and choices", lead=0.15)
        self.play(FadeOut(output_route), Indicate(x_mark, color=YELLOW, scale_factor=1.15),
                  run_time=0.70)
        self.at("shape how long", lead=0.08)
        self.play(Indicate(clock[2], color=WHITE, scale_factor=1), run_time=1.18)
        self.finish()


def ms_scale():
    return Plot(box=(-5.36, 5.33, -1.79, 1.63), xr=(0, 350), yr=(0, 1),
                xticks=(0, 100, 200, 300), color=WHITE, size=28, stroke=2)


def ms_bar(axis, value, y, start=0, color=WHITE, opacity=0.82, height=1.07):
    left, right = axis.pt(start, 0)[0], axis.pt(value, 0)[0]
    return Rectangle(width=right - left, height=height, stroke_color=color, stroke_width=2.5,
                     fill_color=color, fill_opacity=opacity).move_to(pt(((left + right) / 2, y)))


def grow_bar(bar, **timing):
    """Keep the zero edge and row height fixed as the interval length grows."""
    bar.stretch(0.001, dim=0, about_edge=LEFT)
    return bar.animate(**timing).stretch(1000, dim=0, about_edge=LEFT)


def conversion():
    return heading("1,000 ms = 1 s", (-0.32, 2.68), WHITE, size=43)


def response_bars(axis, emphasis=False):
    height = 1.32 if emphasis else 1.07
    opacity = 0.96 if emphasis else 0.82
    first = ms_bar(axis, FIRST_MS, BAR_Y[0], opacity=opacity, height=height)
    second = ms_bar(axis, SECOND_MS, BAR_Y[1], opacity=opacity, height=height)
    first_label_y = 2.02 if emphasis else 1.89
    first_label = heading(f"{FIRST_MS} ms", (first.get_right()[0] - 0.68, first_label_y), WHITE, size=35)
    second_label = heading(f"{SECOND_MS} ms", (5.02, BAR_Y[1]), WHITE, size=35)
    return first, second, first_label, second_label


def comparison_question():
    return question_card(QUESTION, y=-2.90, color=GOLD, size=40)


class S06PredictMs(SpokenScene):
    def construct(self):
        clock = timer(CHOICE_TIME)
        hub = brain()
        display, cells, board, keys, fingers, x_mark = keyboard(choice=True, active=True, pressed=True)
        apparatus = VGroup(hub, display, cells, board, keys, fingers, x_mark)
        self.add(surface(), apparatus, clock, tag())

        self.at("scientists measure")
        self.play(FadeOut(apparatus), run_time=0.46)
        self.play(Transform(clock, timer().scale(3.06).move_to(pt((-2.68, -0.01)))),
                  run_time=1.52)
        self.at("in milliseconds", lead=0.15)
        units = heading("milliseconds (ms)", (2.38, 0.03), WHITE, size=38)
        self.play(FadeIn(units), advance(clock, RESET, 0.60), run_time=1.28, rate_func=linear)
        self.at("thousandths of a second", lead=0.14)
        fraction = heading("1 ms = 1/1,000 s", (2.38, 0.03), WHITE, size=43)
        self.play(AnimationGroup(
            swap(units, fraction, run_time=0.60),
            advance(clock, 0.60, -1.39).set_run_time(2.22).set_rate_func(linear),
        ))
        self.at("thousand milliseconds", lead=0.22)
        equality = conversion().move_to(pt((2.38, 0.03)))
        self.play(swap(fraction, equality, run_time=0.90), advance(clock, -1.39, -2.76),
                  run_time=1.18, rate_func=linear)
        self.at("equal one second", lead=0)
        self.play(advance(clock, -2.76, RESET - TAU), run_time=1.24, rate_func=linear)

        axis = ms_scale()
        first, second, first_label, second_label = response_bars(axis)
        first_rail = ms_bar(axis, 350, BAR_Y[0], color=RAIL, opacity=0.66)
        second_rail = ms_bar(axis, 350, BAR_Y[1], color=RAIL, opacity=0.66)
        self.at("look at two example", lead=0.22)
        self.play(FadeOut(clock), equality.animate.move_to(conversion()), run_time=0.51)
        self.play(FadeIn(axis), grow_bar(first_rail), run_time=1.08)
        self.at("on the same scale")
        self.play(grow_bar(second_rail), run_time=1.37)
        # The empty lanes share a zero and disappear before their endpoint labels are shown.
        self.at("one is 240", lead=0.28)
        self.play(grow_bar(first), FadeOut(first_rail), run_time=0.76)
        self.play(FadeIn(first_label), run_time=0.47)
        self.at("other is 310", lead=0.25)
        self.play(grow_bar(second), FadeOut(second_rail), run_time=0.76)
        self.play(FadeIn(second_label), FadeOut(equality), run_time=0.52)

        self.at("which response is faster", lead=0.09)
        self.play(FadeIn(comparison_question()), run_time=0.64)
        self.at("by how much", lead=0.05)
        compare_first, compare_second, compare_label, _ = response_bars(axis, emphasis=True)
        self.play(Transform(first, compare_first), Transform(second, compare_second),
                  Transform(first_label, compare_label),
                  run_time=1.54, rate_func=rate_functions.ease_in_quad)
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        axis = ms_scale()
        self.add(surface(), tag(), axis, *response_bars(axis, emphasis=True), comparison_question())
        self.wait(4.5)


def gap_marks(axis):
    gap = ms_bar(axis, SECOND_MS, BAR_Y[1], start=FIRST_MS, color=RED, opacity=1)
    low_x, high_x = gap.get_left()[0], gap.get_right()[0]
    bracket = VGroup(line((low_x, 0.17), (high_x, 0.17), RED, 4),
                     line((low_x, 0.06), (low_x, 0.27), RED, 4),
                     line((high_x, 0.06), (high_x, 0.27), RED, 4))
    label = heading(f"{SECOND_MS - FIRST_MS} ms", ((low_x + high_x) / 2, 0.64), RED, size=34)
    return gap, bracket, label


def subtraction_terms():
    result = f"{SECOND_MS - FIRST_MS} ms"
    parts = VGroup(*(T(term, 40, color=RED if term == result else WHITE)
                     for term in (str(SECOND_MS), "−", str(FIRST_MS), "=", result)))
    return parts.arrange(RIGHT, buff=0.24).move_to(pt((-0.45, -2.89)))


class S08RevealMs(SpokenScene):
    def construct(self):
        axis = ms_scale()
        first, second, first_label, second_label = response_bars(axis, emphasis=True)
        question = comparison_question()
        self.add(surface(), tag(), axis, first, second, first_label, second_label, question)

        self.at("the response at")
        base_first, base_second, base_label, _ = response_bars(axis)
        self.play(FadeOut(question), Transform(first, base_first), Transform(second, base_second),
                  Transform(first_label, base_label),
                  run_time=0.52, rate_func=linear)
        self.at("240 milliseconds", lead=0.15)
        self.play(Indicate(first_label, color=WHITE, scale_factor=1.10), run_time=0.95)
        self.at("is faster", lead=0.10)
        faster = heading("Faster response", (-3.21, 1.94), WHITE, size=35)
        self.play(first.animate.set_fill(WHITE, opacity=1).set_stroke(WHITE, width=5),
                  FadeIn(faster), run_time=0.85)
        self.at("each number measures")
        self.play(FadeOut(faster), first.animate.set_fill(WHITE, 0.45),
                  second.animate.set_fill(WHITE, 0.45), run_time=0.45)
        sweep_first = ms_bar(axis, FIRST_MS, BAR_Y[0], opacity=1)
        sweep_second = ms_bar(axis, SECOND_MS, BAR_Y[1], opacity=1)
        duration = 1.94
        self.play(AnimationGroup(
            grow_bar(sweep_first, run_time=duration * FIRST_MS / SECOND_MS,
                         rate_func=linear),
            grow_bar(sweep_second, run_time=duration, rate_func=linear),
        ))
        self.at("response is recorded", lead=0.06)
        self.play(FadeOut(sweep_first), FadeOut(sweep_second),
                  first.animate.set_fill(WHITE, 1), second.animate.set_fill(WHITE, 0.85),
                  run_time=0.60)
        self.at("a shorter weight", lead=0.08)
        self.play(first.animate.set_fill(WHITE, 0.93).set_stroke(WHITE, width=3),
                  second.animate.set_fill(WHITE, 0.53), FadeIn(faster), run_time=1.68)

        gap, bracket, gap_label = gap_marks(axis)
        self.at("find the gap", lead=0.21)
        self.play(FadeOut(faster), grow_bar(gap), Create(bracket), run_time=1.13)
        subtraction = heading("larger time − smaller time", (-0.45, -2.89), TEXT, size=36)
        self.at("subtract the smaller time", lead=0.05)
        self.play(Write(subtraction), run_time=2.09, rate_func=linear)

        parts = subtraction_terms()
        self.at("310 minus", lead=0.44)
        self.play(FadeOut(subtraction), run_time=0.27)
        self.play(FadeIn(parts[0]), second.animate.set_fill(WHITE, 0.84), run_time=0.40)
        self.at("minus 240", lead=0.08)
        self.play(FadeIn(parts[1]), run_time=0.28)
        self.at("240 equals", lead=0.08)
        self.play(FadeIn(parts[2]), first.animate.set_fill(WHITE, 1),
                  second.animate.set_fill(WHITE, 0.55), run_time=0.52)
        self.at("equals 70", lead=0.08)
        self.play(FadeIn(parts[3]), run_time=0.32)
        self.at("70 milliseconds", lead=0)
        self.play(FadeIn(parts[4]), FadeIn(gap_label),
                  gap.animate.set_fill(RED, 1).set_stroke(RED, width=8),
                  run_time=0.83)
        self.finish()


COURT_COLOR = "#596A7B"
COURT_SOURCE = (-4.60, 0.91)
COURT_TARGET = (2.61, 0.91)


def court():
    floor = contour((-4.62, 1.20), (3.24, 1.20), (4.61, -2.61), (-5.83, -2.61),
                    color=TEXT, width=2.5, fill=COURT_COLOR)
    lines = VGroup(line((-4.92, 0.24), (3.57, 0.24), TEXT, 2),
                   line((-5.44, -1.37), (4.18, -1.37), TEXT, 2),
                   line((-0.71, 1.20), (-0.61, -2.61), TEXT, 2))
    net = VGroup(line((-0.65, 0.34), (-0.65, -2.02), TEXT, 3),
                 line((-0.65, 0.34), (0.38, -0.69), TEXT, 3),
                 line((0.38, -0.69), (0.38, -2.37), TEXT, 3),
                 line((-0.65, -1.43), (0.38, -2.37), TEXT, 2))
    mesh = VGroup(*(line((-0.65, y), (0.38, y - 1.03), "#BAC5D4", 1.5)
                    for y in (-0.02, -0.39, -0.76, -1.13)))
    return floor, VGroup(lines, net, mesh)


def racket(xy, angle=0, color=WHITE):
    handle = line((0.0, -0.68), (0, 0.13), color, 4.3)
    rim = Ellipse(width=0.43, height=0.67, color=color, stroke_width=3.5,
                  fill_color=INK, fill_opacity=1).shift(UP * 0.36)
    strings = VGroup(line((-0.13, 0.36), (0.13, 0.36), color, 1.4),
                     line((0, 0.13), (0, 0.59), color, 1.4))
    return VGroup(handle, rim, strings).rotate(angle, about_point=ORIGIN).shift(pt(xy))


def player(ready=True):
    """Same feet and gaze across cue conditions, with a separate reaction pose."""
    torso = contour((2.70, 0.72), ((3.19, 0.72), (3.77, 0.38), (3.80, -0.34)),
                    (3.60, -0.63), (2.93, -0.59), (2.82, -0.16),
                    ((2.57, 0.07), (2.49, 0.36), (2.70, 0.72)),
                    color=WHITE, width=3.7, fill=BODY)
    head = Ellipse(width=0.66, height=0.83, color=WHITE, stroke_width=3.4,
                   fill_color=BODY, fill_opacity=1).move_to(pt((2.82, 1.07)))
    eye = Dot(pt((2.63, 1.17)), radius=0.048, color=WHITE)
    leg = VGroup(chapter_one.capsule((3.04, -0.56), (2.62, -1.27), 0.35, WHITE, BODY),
                 chapter_one.capsule((2.62, -1.27), (2.70, -2.01), 0.30, WHITE, BODY),
                 chapter_one.capsule((2.66, -2.05), (2.34, -2.05), 0.24, WHITE, BODY))
    back_leg = VGroup(chapter_one.capsule((3.58, -0.47), (3.93, -1.27), 0.35, WHITE, FAR_LIMB),
                      chapter_one.capsule((3.93, -1.27), (4.06, -1.93), 0.29, WHITE, FAR_LIMB),
                      chapter_one.capsule((4.03, -1.97), (3.72, -1.97), 0.24, WHITE, FAR_LIMB))
    tip = (2.00, 0.20) if ready else (1.82, 0.86)
    arm = VGroup(chapter_one.capsule((2.81, 0.25), (2.65, -0.24), 0.26, WHITE, BODY),
                 chapter_one.capsule((2.65, -0.24), tip, 0.25, WHITE, BODY))
    bat = racket((0, 0), 0.34 if ready else 0.98)
    bat.shift(pt(tip) - bat[0].get_start())
    return VGroup(back_leg, leg, torso, head, eye, arm, bat)


def light_mark(xy):
    x, y = xy
    return contour((x - 0.54, y), (x - 0.11, y + 0.13), (x, y + 0.53),
                   (x + 0.13, y + 0.13), (x + 0.54, y), (x + 0.13, y - 0.13),
                   (x, y - 0.53), (x - 0.11, y - 0.13), color=YELLOW, fill=YELLOW)


def light_ray():
    x, y = COURT_SOURCE
    return contour((x - 1.15, y - 0.26), (x - 0.23, y - 0.12), (x + 0.19, y),
                   (x - 0.23, y + 0.12), (x - 1.15, y + 0.26),
                   color=YELLOW, width=3.5, fill=YELLOW)


def sound_wave():
    return chapter_one.sound((COURT_SOURCE[0] + 0.35, COURT_SOURCE[1]), scale=1.22)


def court_label(words, color):
    return heading(words, (-1.30, 2.55), color, size=40)


def time_court_paths(light, sound):
    dx = COURT_TARGET[0] - COURT_SOURCE[0]
    return (light.animate.shift(RIGHT * dx),
            sound.animate.shift(RIGHT * (dx - 0.35) + DOWN * 0.39))


class S09MeasurementLimits(SpokenScene):
    def construct(self):
        axis = ms_scale()
        first, second, first_label, second_label = response_bars(axis)
        first.set_fill(WHITE, 1).set_stroke(WHITE, width=3)
        second.set_fill(WHITE, 0.55)
        gap, bracket, gap_label = gap_marks(axis)
        gap.set_stroke(RED, width=8)
        figure_labels = VGroup(axis, first_label, second_label, gap_label, subtraction_terms())
        clock = timer()
        self.add(surface(), tag(), first, second, gap, bracket, figure_labels)
        floor, markings = court()
        athlete = player()
        self.at("reaction times depend")
        self.play(FadeOut(figure_labels), FadeOut(gap), FadeOut(bracket), run_time=0.62)
        self.at("depend on the cue", lead=0.25)
        self.play(ReplacementTransform(VGroup(first, second), clock),
                  DrawBorderThenFill(floor), run_time=1.35)
        self.at("as well as the task", lead=0.18)
        self.play(Create(markings), run_time=1.42)
        self.at("badminton lab test", lead=0.28)
        self.play(FadeIn(athlete), run_time=1.35)

        sight, sound_only, both = (court_label("sight only", YELLOW),
                                  court_label("delayed sound only", GOLD),
                                  court_label("sight and sound", TEXT))
        shine = light_mark(COURT_SOURCE)
        source_racket = racket((COURT_SOURCE[0] - 0.35, COURT_SOURCE[1] - 0.42), -0.58, GOLD)
        light, sound = light_ray(), sound_wave()
        light_run, sound_run = time_court_paths(light, sound)
        self.at("to sight", lead=0.20)
        self.play(FadeIn(shine), FadeIn(sight), run_time=0.20)
        self.add(light)
        self.play(light_run, run_time=0.43, rate_func=linear)
        self.wait(0.20)
        self.play(FadeOut(light), FadeOut(shine), FadeOut(sight), run_time=0.22)

        self.at("racket hit sound", lead=0.18)
        self.play(FadeIn(source_racket), FadeIn(sound_only), run_time=0.22)
        self.add(sound)
        self.play(sound_run, run_time=0.61, rate_func=linear)
        self.play(FadeOut(sound), FadeOut(source_racket), FadeOut(sound_only), run_time=0.20)

        self.at("or both cues", lead=0.01)
        self.play(FadeIn(both), FadeIn(shine), FadeIn(source_racket), run_time=0.41)

        self.at("researchers delayed", lead=0.36)
        flash, delayed = light_ray(), sound_wave()
        light_motion, sound_motion = time_court_paths(flash, delayed)
        self.add(flash)
        self.play(light_motion, advance(clock, RESET, 0.99), run_time=0.92, rate_func=linear)
        self.play(FadeOut(flash), FadeOut(shine), run_time=0.33)
        self.at("because sound takes", lead=0.26)
        self.play(Indicate(source_racket, color=GOLD, scale_factor=1.05), run_time=0.41)
        self.add(delayed)
        self.play(sound_motion, advance(clock, 0.99, MOVEMENT),
                  run_time=2.26, rate_func=linear)
        self.play(FadeOut(delayed), FadeOut(source_racket), FadeOut(both),
                  Transform(athlete, player(ready=False)), run_time=0.45)
        self.finish()


def tabletop():
    return contour((-4.90, 0.48), (3.49, 0.48), (4.66, -2.61), (-5.84, -2.61),
                   color=TEXT, width=2.5, fill=COURT_COLOR)


def ruler():
    x = 0.16
    body = plate(0.56, 3.65, (x, 0.28), WHITE, "#ADB8CC", radius=0.05)
    ticks = VGroup(*(line((x - 0.20, y), (x - (0.02 if i % 5 == 0 else 0.10), y), INK, 2)
                     for i, y in enumerate(np.linspace(-1.38, 1.98, 21))))
    return VGroup(body, ticks)


def ruler_grip():
    return contour((2.95, 2.35), (0.89, 2.35),
                   ((0.57, 2.34), (0.35, 2.22), (0.31, 2.10)),
                   ((0.30, 1.97), (0.41, 1.89), (0.62, 1.98)),
                   (0.90, 2.07), (2.95, 2.02), color=RED, width=3, fill="#954957")


def trial_tokens():
    return VGroup(*(Circle(radius=0.39, stroke_width=3, stroke_color=WHITE,
                           fill_color=fill, fill_opacity=1).move_to(pt((x, y)))
                    for x, y, fill in [(-4.02, -0.37, "#C0C9DB"), (-2.94, -0.37, INK), (-1.86, -0.37, "#C0C9DB"),
                                       (-4.02, -1.39, INK), (-2.94, -1.39, "#C0C9DB"), (-1.86, -1.39, INK)]))


class S10FairTestHandoff(SpokenScene):
    def construct(self):
        floor, markings = court()
        athlete, clock = player(ready=False), timer(MOVEMENT)
        self.add(surface(), floor, markings, athlete, clock, tag())
        self.at("how could you make")
        self.play(FadeOut(markings), FadeOut(athlete), Transform(floor, tabletop()), run_time=1.12)
        held_ruler, grip = ruler(), ruler_grip()
        self.play(DrawBorderThenFill(held_ruler[0]), Create(held_ruler[1]),
                  FadeIn(grip), run_time=1.24)

        self.at("in a fair comparison")
        same = heading("Same setup", (-2.95, 1.39), TEXT, size=36)
        self.play(FadeIn(same), run_time=0.51)
        self.at("keep the rest", lead=0.18)
        frame = SurroundingRectangle(VGroup(held_ruler, grip), buff=0.22, color=WHITE,
                                     stroke_width=2.7, corner_radius=0.12)
        self.play(Create(frame), run_time=1.34)
        self.play(FadeOut(frame), FadeOut(same), run_time=0.45)

        tokens = trial_tokens()
        self.at("mix the trial order", lead=0.36)
        self.play(LaggedStart(*(GrowFromCenter(token) for token in tokens), lag_ratio=0.16),
                  run_time=0.88)
        spots = [token.get_center() for token in tokens]
        self.play(LaggedStart(*(MoveAlongPath(tokens[i], ArcBetweenPoints(spots[i], spots[j], angle=a))
                                for i, j, a in ((0, 4, 0.64), (1, 3, 0.88), (2, 0, 0.74),
                                                (3, 2, -0.60), (4, 5, -0.62), (5, 1, 0.63))),
                              lag_ratio=0.12), run_time=2.34)
        self.at("less likely to favor", lead=0.24)
        self.play(LaggedStart(*(MoveAlongPath(tokens[i], ArcBetweenPoints(spots[j], spots[k], angle=a))
                                for i, j, k, a in ((0, 4, 3, -0.67), (1, 3, 4, -0.67),
                                                   (4, 5, 2, 0.77), (3, 2, 5, 0.77))),
                              lag_ratio=0.08), run_time=1.41)

        sight = light_mark((-3.77, 0.55)).scale(1.47)
        movement = hand(pressed=0).scale(1.76).move_to(pt((1.82, 0.25)))
        change = Arrow(pt((-2.35, 0.49)), pt((0.46, 0.49)), buff=0, color=BLUE, stroke_width=6)
        self.at("what you sense", lead=0.24)
        self.play(FadeOut(tokens), FadeOut(grip), FadeOut(held_ruler), FadeOut(floor),
                  DrawBorderThenFill(sight), run_time=0.88)
        self.at("what you have to do", lead=0.12)
        self.play(GrowArrow(change), FadeIn(movement), run_time=0.68)
        self.at("shape the time", lead=0.05)
        self.play(Indicate(clock[2], color=WHITE, scale_factor=1), run_time=0.78)
        self.finish()


class S11End(EndCard):
    LINE = "When messages lead to action, cues and choices shape response time."
