"""One tabletop schematic for the memory-span game.

Color map: amber = speech and the items being held; teal = the brief holding
space; green = a familiar pattern; purple = working with held items; coral =
timing and wait cues (and the camera cancellation); grey = props and spent air.
"""

from bp_parts import *

AMBER = GOLD
AMBER_LIT = YELLOW
PURPLE = "#A888E0"
CORAL = RED
TRAY_FILL = "#193B42"
TRAY_ACTIVE = "#24515A"
TILE_FILL = "#46321C"
TILE_LIT = "#715024"

TRAY_X = 1.85
TRAY_CENTER = np.array([TRAY_X, -0.18, 0])
TOP_ROW = 0.87
BOTTOM_ROW = -1.21
COUNTING = (1, 2, 3, 4, 5, 6)
MIXED = (6, 1, 8, 3, 5, 2)
ROOM = (6, 1, 8)
SECOND_PRACTICE_LIST = (6, 3, 8, 1)
QUESTION = "Equally hard, or one easier?"
CLOCK = (-4.65, 1.35, 0)
PREDICT_CLOCK = (-4.77, -1.14, 0)


def position(x, y):
    return np.array([x, y, 0])


def tray(label=None, rim=TEAL, active=False):
    """The outside edges and heading stay fixed through every example."""
    bed = RoundedRectangle(
        width=8.75, height=4.96, corner_radius=0.33,
        stroke_color=rim, stroke_width=4.5,
        fill_color=TRAY_ACTIVE if active else TRAY_FILL, fill_opacity=1,
    ).move_to(TRAY_CENTER).set_z_index(-2)
    world = VGroup(bed, scope_tag(size=28, color=TEXT))
    world.bed = bed
    if label:
        world.heading = tray_heading(label, rim)
        world.add(world.heading)
    return world


def tray_heading(label, color=TEAL):
    return T(label, size=36, color=color, weight=BOLD).move_to(position(TRAY_X, 1.65))


def digit_tile(value, at, width=0.97, height=1.18, size=51):
    token = boxed_label(str(value), color=AMBER_LIT, size=size, box=(width, height),
                        pad=0.14, min_size=28, stroke=2.8, corner_radius=0.18)
    token.box.set_stroke(AMBER).set_fill(TILE_FILL, opacity=1)
    return token.move_to(at)


def strip(values, y=-0.38, slots=None, big=False):
    """Successive list lengths can share slots without shifting the held digits."""
    step = 1.89 if big else 1.22
    columns = len(values) if slots is None else slots
    width, height, size = (1.46, 1.9, 69) if big else (0.97, 1.18, 51)
    return VGroup(*[
        digit_tile(value, position(TRAY_X + (i - (columns - 1) / 2) * step, y),
                   width=width, height=height, size=size)
        for i, value in enumerate(values)
    ])


def light(tile, color=TILE_LIT):
    lit = tile.copy()
    lit.box.set_fill(color, opacity=1)
    return tile.animate.become(lit)


def air_wave(at, radius=0.48, color=AMBER, width=4.0):
    """A rightward sound ripple. Its center is to the left of the visible arcs."""
    return VGroup(*[
        Arc(radius=radius * f, start_angle=-0.78, angle=1.56,
            arc_center=at, color=color, stroke_width=width)
        for f in (0.62, 1.0, 1.4)
    ])


def speaker(at=(-6.00, 0.53, 0)):
    """A side profile looking toward the listener."""
    outline = VMobject(color=GREY, stroke_width=4.0).set_points_smoothly([
        position(-0.55, -0.66), position(-0.45, -0.33), position(-0.62, 0.02),
        position(-0.59, 0.45), position(-0.32, 0.75), position(0.04, 0.79),
        position(0.33, 0.55), position(0.34, 0.30), position(0.50, 0.10),
        position(0.31, 0.02), position(0.30, -0.15), position(0.40, -0.25),
        position(0.28, -0.37), position(0.11, -0.43), position(0.09, -0.66),
    ])
    eye = Dot(position(0.12, 0.37), radius=0.055, color=TEXT)
    return VGroup(outline, eye).move_to(at)


def ear():
    outer = VMobject(color=GREY, stroke_width=5).set_points_smoothly([
        position(-0.44, 0.15), position(-0.50, 0.52), position(-0.25, 0.85),
        position(0.16, 0.85), position(0.46, 0.59), position(0.47, 0.21),
        position(0.30, -0.07), position(0.18, -0.35), position(0.04, -0.67),
        position(-0.23, -0.77), position(-0.38, -0.59),
    ])
    inner = VMobject(color=GREY, stroke_width=4).set_points_smoothly([
        position(-0.28, 0.22), position(-0.22, 0.51), position(0.06, 0.55),
        position(0.23, 0.29), position(0.14, 0.02), position(-0.06, -0.02),
        position(-0.15, -0.26), position(-0.07, -0.41),
    ])
    return VGroup(outer, inner).move_to(position(-3.55, 0.58))


def hook_world():
    return tray("brief holding space"), speaker(), strip(ROOM, big=True)


def camera_icon():
    body = RoundedRectangle(width=1.35, height=0.77, corner_radius=0.12,
                            stroke_color=GREY, stroke_width=5,
                            fill_color="#57647A", fill_opacity=1)
    hood = Polygon(position(0.67, 0.15), position(1.19, 0.33), position(1.19, -0.33),
                   position(0.67, -0.15), stroke_color=GREY, stroke_width=5,
                   fill_color="#57647A", fill_opacity=1)
    lens = Circle(radius=0.24, color=TEXT, stroke_width=4.2, fill_color=BG, fill_opacity=1)
    return VGroup(body, hood, lens).scale(1.87).move_to(position(-4.55, 1.83))


def clock_face(at=CLOCK, radius=0.45):
    return Circle(radius=radius, color=CORAL, stroke_width=4).move_to(at)


def clock_tick(seconds, at=CLOCK):
    """Use the shared countdown as a silent metronome for one timed beat."""
    return countdown(seconds, center=at, radius=0.37, color=CORAL)


def running_clock(at=CLOCK):
    """A timer that keeps running while separately cued labels appear beside it."""
    elapsed = 0.0
    hand = Arc(radius=0.37, start_angle=PI / 2, angle=TAU, arc_center=at,
               stroke_width=7, color=CORAL)

    def advance(arc, dt):
        nonlocal elapsed
        elapsed += dt
        phase = elapsed % 1
        arc.become(Arc(radius=0.37, start_angle=PI / 2, angle=max(1 - phase, 0.001) * TAU,
                       arc_center=at, stroke_width=7, color=CORAL))

    return hand.add_updater(advance)


def wait_ring(at, remaining, radius=0.88):
    """A filled time ring makes the silent wait visible without moving the lists."""
    return always_redraw(lambda: AnnularSector(
        inner_radius=radius * 0.37, outer_radius=radius * 0.88,
        start_angle=PI / 2, angle=max(remaining.get_value(), 0.001) * TAU,
        arc_center=at, fill_color=CORAL, fill_opacity=0.89, stroke_width=0,
    ))


def lanes():
    return Line(position(-2.00, -0.15), position(5.70, -0.15),
                stroke_color=TEAL, stroke_width=2.4, stroke_opacity=0.62)


def predict_card():
    return question_card(QUESTION, y=3.18, left=-2.35, size=44, color=TEXT)


def comparison():
    return (tray(), ear(), clock_face(PREDICT_CLOCK, radius=0.88), lanes(), strip(COUNTING, TOP_ROW),
            strip(MIXED, BOTTOM_ROW), predict_card())


def tabletop():
    return Line(position(-6.56, -2.93), position(6.22, -2.93), color=GREY,
                stroke_width=4, stroke_opacity=0.65)


def clipboard(at):
    board = RoundedRectangle(width=2.25, height=1.45, corner_radius=0.14,
                             stroke_color=GREY, stroke_width=3.3,
                             fill_color="#313947", fill_opacity=1).move_to(at)
    tab = RoundedRectangle(width=0.62, height=0.16, corner_radius=0.055,
                           stroke_width=0, fill_color=GREY, fill_opacity=1)
    tab.move_to(at + UP * 0.54)
    return VGroup(board, tab)


def list_card(at):
    page = RoundedRectangle(width=1.61, height=0.98, corner_radius=0.08,
                            stroke_width=0, fill_color=TEXT, fill_opacity=1).move_to(at)
    marks = VGroup(*[
        Line(at + position(-0.39, y), at + position(x, y), color=BG, stroke_width=3)
        for x, y in ((0.32, 0.22), (0.17, 0.00), (0.34, -0.22))
    ])
    return VGroup(page, marks)


def observation_chart(at):
    page = RoundedRectangle(width=1.85, height=1.26, corner_radius=0.13,
                            stroke_color=GREY, stroke_width=3, fill_color="#313947",
                            fill_opacity=1).move_to(at)
    rows = [
        Line(at + position(-0.66, y), at + position(0.66, y), color=GREY, stroke_width=2.2)
        for y in (-0.24, 0.05, 0.34)
    ]
    column = Line(at + position(0.22, -0.43), at + position(0.22, 0.43),
                  color=GREY, stroke_width=2.2)
    return VGroup(page, *rows, column)


def picture_cards():
    """Sun, dog and star in the same slots as the preceding number cards."""
    sun = VGroup(Circle(radius=0.23, color=AMBER_LIT, stroke_width=3.5), *[
        Line(0.31 * unit, 0.47 * unit, color=AMBER_LIT, stroke_width=3)
        for unit in (position(np.cos(a), np.sin(a)) for a in np.arange(8) * TAU / 8)
    ])
    dog = VGroup(
        Ellipse(width=0.63, height=0.61, color=AMBER_LIT, stroke_width=3.5),
        Ellipse(width=0.19, height=0.42, color=AMBER_LIT, stroke_width=3)
        .rotate(-0.4).move_to(position(-0.31, 0.17)),
        Ellipse(width=0.19, height=0.42, color=AMBER_LIT, stroke_width=3)
        .rotate(0.4).move_to(position(0.31, 0.17)),
        Dot(position(-0.12, 0.05), radius=0.033, color=AMBER_LIT),
        Dot(position(0.12, 0.05), radius=0.033, color=AMBER_LIT),
        Dot(position(0, -0.09), radius=0.063, color=AMBER_LIT),
    )
    star = Star(n=5, outer_radius=0.47, inner_radius=0.21, color=AMBER_LIT,
                stroke_width=3.5, fill_opacity=0.23)
    return sun, dog, star


class S00Hook(SpokenScene):
    def construct(self):
        world, mouth, memory = hook_world()
        question = question_card("How can numbers linger?", y=3.18, left=-2.35, size=44, color=TEXT)
        air = strip(ROOM, y=-0.81, slots=3).arrange_in_grid(rows=1, cols=3, buff=0.20)
        air.move_to(position(-4.57, -0.88))
        waves = air_wave(position(-5.35, 0.64), radius=0.82)
        self.add(world, mouth, question, waves, air)
        self.at("spoken numbers")
        self.play(waves.animate.shift(RIGHT * 0.75).set_stroke(opacity=0.64), run_time=1.1)
        self.at("vanish from the air")
        self.play(LaggedStart(*(FadeIn(tile, shift=UP * 0.24) for tile in memory), lag_ratio=0.35),
                  run_time=1.55)
        self.at("the instant a voice", lead=0)
        self.play(waves.animate.shift(RIGHT * 0.38).set_stroke(GREY, opacity=0.38), run_time=0.62)
        self.at("voice stops", lead=0)
        mist = VGroup(*[
            Dot(position(x, y), radius=r, color=GREY).set_opacity(0.43)
            for x, y, r in ((-5.55, -0.70, 0.09), (-5.02, -0.92, 0.08),
                            (-4.58, -0.65, 0.10), (-4.13, -0.95, 0.075), (-3.68, -0.68, 0.085))
        ])
        self.play(FadeOut(air), FadeOut(waves), FadeIn(mist), run_time=0.35)
        self.at("how does your mind")
        self.play(world.bed.animate.set_fill(TRAY_ACTIVE), FadeOut(mist, shift=UP * 0.20), run_time=1.55)
        self.at("after the room falls")
        self.play(AnimationGroup(*(light(tile) for tile in memory)), run_time=1.75)
        self.at("fresh sounds linger")
        self.play(AnimationGroup(*(light(tile, "#644725") for tile in memory)), run_time=1.55)
        self.at("how does that space")
        self.play(world.bed.animate.set_fill(TRAY_FILL), run_time=1.1)
        self.at("how much fits")
        self.play(AnimationGroup(*(light(tile, TILE_LIT) for tile in memory)), run_time=0.95)
        self.finish()


class S01Title(TitleCard):
    LESSON = "How Many Things Fit at Once?"
    TITLE = "Inside the Mind's Brief Holding Space"

    def construct(self):
        world, mouth, memory = hook_world()
        for tile in memory:
            tile.box.set_fill(TILE_LIT)
        title = fit_text(self.TITLE, max_w=12.3, size=48, min_size=32, max_lines=1,
                         font=TITLE_FONT).move_to(position(-0.18, 3.18))
        self.add(world, mouth, memory)
        self.play(FadeIn(title), run_time=0.32)
        self.wait(1.68)


class S02ShortTermMemory(SpokenScene):
    def construct(self):
        world = tray("brief holding space")
        listener = ear()
        memory = strip(ROOM, big=True)
        for tile in memory:
            tile.box.set_fill(TILE_LIT)
        wave = air_wave(position(-6.56, 0.61), radius=0.89, width=6)
        self.add(world, listener, memory, wave)
        self.at("spoken numbers")
        self.play(wave.animate.shift(RIGHT * 1.05), run_time=2.10)
        self.at("as sound", lead=0)
        self.play(listener.animate.set_stroke(AMBER, width=6.5),
                  LaggedStart(*(light(tile, "#8B6127") for tile in memory), lag_ratio=0.26),
                  run_time=1.02)
        self.at("once the voice")
        self.play(FadeOut(wave, shift=RIGHT * 0.22),
                  listener.animate.set_stroke(GREY, width=4.5), run_time=0.72)
        self.at("brief holding space")
        self.play(world.bed.animate.set_fill(TRAY_ACTIVE), run_time=1.80)
        self.at("active for a few")
        self.play(LaggedStart(*(light(tile, "#A27735") for tile in memory), lag_ratio=0.32),
                  run_time=1.54)
        self.at("scientists call this")
        self.play(swap(world.heading, tray_heading("short-term memory"), run_time=0.87),
                  world.bed.animate.set_fill(TRAY_FILL))
        self.at("when holding a room")
        room = place_label(T("room number", 33), memory, dirs=(DOWN,), buff=0.24)
        self.play(FadeIn(room), run_time=0.43)
        self.at("long enough to say")
        echo = Arrow(position(-2.69, -0.61), position(-6.24, -0.61), buff=0,
                     color=AMBER, stroke_width=12, max_tip_length_to_length_ratio=0.15,
                     tip_length=0.45)
        self.play(GrowArrow(echo), run_time=1.10)
        self.finish()


class S03NotACamera(SpokenScene):
    def construct(self):
        world = tray("short-term memory")
        memory = strip(ROOM, big=True)
        for tile in memory:
            tile.box.set_fill("#A27735")
        camera = camera_icon()
        self.add(world, memory)
        self.at("children picture")
        self.play(FadeIn(camera, shift=UP * 0.12), run_time=1.2)
        self.at("that saves every")
        self.play(camera[2].animate.scale(1.24).set_fill(AMBER, opacity=1).set_stroke(width=6),
                  run_time=1.6)
        self.at("it does not work")
        slash = Line(position(-6.48, 0.77), position(-2.65, 2.91), color=CORAL, stroke_width=13)
        self.play(Create(slash), camera.animate.set_fill("#303745", opacity=1), run_time=0.88)
        response = place_label(T("not a camera", 36, CORAL, weight=BOLD), camera,
                               dirs=(DOWN,), buff=0.49)
        self.play(FadeIn(response), run_time=0.55)
        self.at("fresh sounds do")
        self.play(FadeOut(VGroup(camera, slash, response)), run_time=2.25)
        self.at("short -term memory")
        self.play(world.bed.animate.set_fill(TRAY_ACTIVE), run_time=1.13)
        self.at("you just heard active")
        self.play(AnimationGroup(*(light(tile, "#634525") for tile in memory)), run_time=1.42)
        self.finish()


class S04PredictLists(SpokenScene):
    def construct(self):
        world, listener, clock, divider, upper, lower, question = comparison()
        self.add(world, listener)
        self.at("compare two lists")
        self.play(Create(clock), run_time=0.85)

        inputs = VGroup(
            boxed_label("6 digits", AMBER_LIT, size=36, box=(2.16, 2.24), pad=0.17)
            .move_to(position(-0.88, -0.12)),
            T("÷", 48).move_to(position(0.47, -0.12)),
            boxed_label("1 digit/\nsecond", TEXT, size=35, box=(2.16, 2.24), pad=0.17)
            .move_to(position(TRAY_X, -0.12)),
            T("=", 48).move_to(position(3.22, -0.12)),
            boxed_label("6 seconds", AMBER_LIT, size=35, box=(2.31, 2.24), pad=0.13)
            .move_to(position(4.67, -0.12)),
        )
        for token, fill in zip((inputs[0], inputs[2], inputs[4]), (TILE_LIT, "#643535", TILE_LIT)):
            token.box.set_fill(fill, opacity=1)
        inputs[2].box.set_stroke(CORAL)
        tick = running_clock(PREDICT_CLOCK)
        self.at("six digits")
        self.add(tick)
        self.play(FadeIn(inputs[0], shift=UP * 0.28), run_time=0.38)
        self.at("divided by")
        self.play(FadeIn(inputs[1]), run_time=0.37)
        self.at("one digit per second")
        self.play(FadeIn(inputs[2], shift=UP * 0.28), run_time=0.52)
        self.at("gives six seconds")
        self.play(FadeIn(inputs[3]), run_time=0.34)
        self.at("six seconds", lead=0)
        self.play(FadeIn(inputs[4], shift=UP * 0.28), run_time=0.58)
        self.at("counting run", lead=0)
        tick.clear_updaters()
        self.play(FadeOut(inputs), FadeOut(tick), run_time=0.45)
        self.play(Create(divider), run_time=0.65)

        # Kokoro aligns each spoken run as a single transcript token.
        for cue, sequence, spacing in (("123456", upper, 0.22), ("618352", lower, 0.24)):
            self.at(cue, lead=0.05)
            self.play(Succession(*(FadeIn(tile, shift=UP * 0.09, run_time=spacing)
                                   for tile in sequence)))
        self.at("are both equally")
        self.play(FadeIn(question), world.bed.animate.set_fill(TRAY_ACTIVE), run_time=1.12)
        self.finish()


class S05PredictPause(NarratedScene):
    def construct(self):
        world, *picture = comparison()
        world.bed.set_fill(TRAY_ACTIVE)
        remaining = ValueTracker(1)
        self.add(world, *picture, wait_ring(PREDICT_CLOCK, remaining))
        self.play(remaining.animate.set_value(0), run_time=self.narration_s, rate_func=linear)


class S06RevealAndRule(SpokenScene):
    def construct(self):
        world, listener, clock, divider, upper, lower, question = comparison()
        world.bed.set_fill(TRAY_ACTIVE)
        self.add(world, listener, clock, divider, upper, lower, question)
        self.at("the counting run")
        self.play(FadeOut(question), FadeOut(clock),
                  world.bed.animate.set_fill(TRAY_FILL), run_time=0.36)

        band = RoundedRectangle(width=7.42, height=1.36, corner_radius=0.24,
                                stroke_color=GREEN, stroke_width=5,
                                fill_color="#26452E", fill_opacity=1).move_to(upper).set_z_index(-1)
        grouping = []
        for tile in upper:
            joined = tile.copy()
            joined.box.set_stroke(opacity=0).set_fill(opacity=0)
            grouping.append(tile.animate.become(joined))
        self.play(FadeIn(band), *grouping, run_time=1.65)
        self.at("one familiar pattern")
        pattern = T("one familiar pattern", 31, GREEN, weight=BOLD).move_to(position(TRAY_X, 1.89))
        self.play(FadeIn(pattern, shift=UP * 0.10), run_time=0.65)
        self.at("six unrelated digits")
        separate = T("six unrelated digits", 32, AMBER_LIT).move_to(position(TRAY_X, -2.19))
        self.play(FadeIn(separate), run_time=0.66)
        self.at("mixed lists without")
        self.play(FadeOut(pattern), run_time=0.34)
        self.play(FadeOut(VGroup(band, upper), shift=UP * 0.43), run_time=1.12)
        self.at("familiar dates")
        self.play(FadeOut(divider), run_time=0.5)
        self.at("test those pieces")
        self.play(LaggedStart(*(light(tile) for tile in lower), lag_ratio=0.22), run_time=1.88)
        self.at("memory holds new")
        self.play(FadeOut(separate), world.bed.animate.set_fill(TRAY_ACTIVE), run_time=1.4)
        self.at("they fade or stay")
        self.play(*(lower[i].animate.set_opacity(0.29) for i in (0, 4)),
                  *(light(lower[i], "#80602A") for i in (1, 2, 3, 5)), run_time=1.43)
        self.finish()


class S07WorkingMemory(SpokenScene):
    def construct(self):
        world = tray(active=True)
        listener = ear()
        mixed = strip(MIXED, BOTTOM_ROW)
        for i, tile in enumerate(mixed):
            if i in (0, 4):
                tile.set_opacity(0.29)
            else:
                tile.box.set_fill("#80602A")
        self.add(world, listener, mixed)
        self.at("mind does more")
        self.play(world.bed.animate.set_stroke(PURPLE, width=7), run_time=1.56)
        self.at("hold fresh sounds")
        self.play(FadeOut(mixed), run_time=1.23)
        self.at("picture adding")
        left = digit_tile("$2", position(-0.48, -0.38), width=2.0, height=1.86, size=64)
        right = digit_tile("$3", position(4.18, -0.38), width=2.0, height=1.86, size=64)
        self.play(LaggedStart(FadeIn(left, shift=UP * 0.20), FadeIn(right, shift=UP * 0.20),
                              lag_ratio=0.62), run_time=1.45)
        self.at("you hold new information")
        self.play(light(left), light(right), run_time=1.08)
        self.at("while you use")
        plus = T("+", 56, PURPLE, weight=BOLD).move_to(position(TRAY_X, -0.38))
        self.play(left.animate.shift(RIGHT * 0.78), right.animate.shift(LEFT * 0.78),
                  FadeIn(plus), run_time=1.15)
        self.at("or transform it", lead=-0.10)
        total = digit_tile("$5", position(TRAY_X, -0.38), width=2.24, height=1.93, size=72)
        total.box.set_fill(TILE_LIT)
        self.play(FadeOut(VGroup(left.label, plus, right.label)), run_time=0.32)
        self.play(ReplacementTransform(VGroup(left.box, right.box), total.box), run_time=0.58)
        self.play(FadeIn(total.label), run_time=0.42)
        self.at("active space is called")
        self.play(FadeIn(tray_heading("working memory", PURPLE)), run_time=1.12)
        self.finish()


class S08SteadySetup(SpokenScene):
    def construct(self):
        world = tray()
        table = tabletop()
        page = list_card(position(-4.75, -1.05))
        board = clipboard(position(-4.75, -2.16))
        reader = speaker((-6.01, 0.55, 0))
        clock = clock_face()
        self.add(world)
        self.at("explore both")
        self.play(Create(table), FadeIn(reader), run_time=1.45)
        self.at("hide fresh mix lists")
        self.play(FadeIn(page, shift=UP * 0.15), FadeIn(board), run_time=0.65)
        self.play(board.animate.move_to(page), run_time=1.75)
        self.remove(page)
        self.at("read one digit per second", lead=0.26)
        pace = T("1 digit per second", 30, CORAL, weight=BOLD).move_to(position(-4.68, 2.19))
        self.add(clock, pace)
        first = strip((4, 9, 2, 7), slots=4)
        second = strip(SECOND_PRACTICE_LIST)
        for index, tile in enumerate((*first, *second)):
            tick, run = clock_tick(1)
            wave = air_wave(position(-5.26, 0.36), radius=0.43)
            arrival = Succession(
                wave.animate(run_time=0.58, rate_func=linear).shift(RIGHT * 1.92),
                FadeOut(wave, run_time=0.42),
            )
            if index == 4:
                self.at("use that same pace", lead=0.52)
                self.play(FadeOut(first), run_time=0.38)
            self.add(tick, wave)
            self.play(run, arrival,
                      Succession(Wait(run_time=0.45), FadeIn(tile, run_time=0.55)))
            self.remove(tick)
        self.finish()


class S09ThreeTests(SpokenScene):
    def construct(self):
        world = tray()
        table = tabletop()
        board = clipboard(position(-4.75, -1.05))
        previous = strip(SECOND_PRACTICE_LIST)
        self.add(world, table, board, previous)
        self.at("try three rounds")
        first = tray_heading("Longer lists")
        self.play(FadeIn(first), run_time=0.85)
        self.at("first listen", lead=0.17)
        self.play(FadeOut(previous), run_time=0.46)
        lengths = strip((2, 8, 5, 1, 9), slots=5)
        self.play(FadeIn(lengths[0]), FadeIn(lengths[1]), run_time=0.62)
        self.at("grow longer")
        self.play(LaggedStart(*(FadeIn(tile, shift=UP * 0.16) for tile in lengths[2:]),
                              lag_ratio=0.7), run_time=1.11)
        self.at("how many stay clear")
        unknown = boxed_label("?", AMBER_LIT, size=39, pad=0.21).move_to(position(TRAY_X, -1.73))
        self.play(FadeIn(unknown), run_time=0.55)

        self.at("next compare")
        self.play(FadeOut(VGroup(first, lengths, unknown)), run_time=0.46)
        waits = TwoPanel("quiet wait", "busy wait", colors=(TEXT, TEXT), top=1.69,
                         bottom=-1.98, gap=0.46, width=7.84, size=33).shift(RIGHT * TRAY_X)
        quiet = T("?", 63, AMBER_LIT, weight=BOLD).move_to(position(waits.left_frame.get_x(), -0.73))
        busy = quiet.copy().set_x(waits.right_frame.get_x())
        ring_at = position(-4.56, 0.83)
        clock = clock_face(ring_at, radius=0.88)
        self.play(FadeIn(waits), Create(clock), FadeIn(quiet), FadeIn(busy), run_time=0.98)
        self.at("naming room colors")
        remaining = ValueTracker(1)
        tick = wait_ring(ring_at, remaining)
        # The words are the competing spoken task, not the result of the recall test.
        color_words = [T(word, 30, TEXT).move_to(position(3.61, 0.29))
                       for word in ("blue", "green", "red")]
        spoken = air_wave(position(4.59, 0.28), radius=0.35, color=AMBER, width=3)
        self.add(tick)
        self.play(FadeIn(color_words[0]), Create(spoken),
                  remaining.animate(rate_func=linear).set_value(0.79), run_time=0.57)
        self.play(swap(color_words[0], color_words[1], run_time=0.80),
                  remaining.animate(rate_func=linear).set_value(0.50), run_time=0.80)
        self.play(swap(color_words[1], color_words[2], run_time=0.80),
                  remaining.animate(rate_func=linear).set_value(0.20), run_time=0.80)
        self.play(FadeOut(color_words[2]), FadeOut(spoken),
                  remaining.animate(rate_func=linear).set_value(0), run_time=0.55)
        self.remove(tick)
        self.at("finally try saying", lead=0.41)
        self.play(FadeOut(VGroup(waits, clock, quiet, busy)), run_time=0.43)
        fresh = strip((7, 3, 9, 2))
        self.play(FadeIn(fresh), FadeIn(tray_heading("backward order")), run_time=0.67)
        self.at("a fresh list", lead=0.19)
        arrow = CurvedArrow(position(4.30, -1.36), position(-0.58, -1.36), angle=-0.56,
                            color=AMBER, stroke_width=5.0, tip_length=0.19)
        q = T("?", 38, AMBER_LIT, weight=BOLD).move_to(position(-0.94, -1.52))
        self.play(Create(arrow), FadeIn(q), run_time=1.20)
        self.finish()


class S10PlayfulForAll(SpokenScene):
    def construct(self):
        world = tray()
        table = tabletop()
        board = clipboard(position(-4.75, -1.05))
        memory = strip((7, 3, 9), big=True)
        self.add(world, table, board)
        self.at("keep every round")
        self.play(LaggedStart(*(FadeIn(tile, shift=UP * 0.13) for tile in memory), lag_ratio=0.26),
                  run_time=1.70)
        ages = tray_heading("ages 5 to 7")
        self.at("ages 5 to 7")
        self.play(FadeIn(ages), run_time=0.56)
        self.at("picture cards")
        pictures = picture_cards()
        for tile, icon in zip(memory, pictures):
            icon.move_to(tile)
            self.play(swap(tile.label, icon, run_time=0.54))

        self.at("ages 8 to 10")
        age_eight = tray_heading("ages 8 to 10")
        self.play(FadeOut(VGroup(*(tile.box for tile in memory), *pictures)),
                  swap(ages, age_eight, run_time=0.85))
        ledger = Ledger([("longest word list", "", TEXT), ("longest number list", "", TEXT)],
                        top_left=(-1.50, 0.43), row_h=1.42, key_w=4.05, width=6.85, size=32)
        blanks = VGroup(*[
            RoundedRectangle(width=2.90, height=0.77, corner_radius=0.13,
                             stroke_color=GREY, stroke_width=2.5, fill_color=BG, fill_opacity=0.65)
            .move_to(position(3.98, y)) for y in (0.43, -0.99)
        ])
        self.play(FadeIn(blanks, shift=UP * 0.12), run_time=0.53)
        self.at("longest word")
        self.play(ledger.reveal(0), run_time=0.57)
        self.at("and number lists")
        self.play(ledger.reveal(1), run_time=0.62)

        self.at("swap turns")
        self.play(FadeOut(VGroup(ledger.everything(), blanks, age_eight)),
                  board.animate.scale(0.49).move_to(position(-4.45, -3.39)), run_time=0.57)
        turn = tray_heading("adult turn", TEXT)
        self.play(board.animate(run_time=1.30).move_to(position(2.78, -3.39)),
                  FadeIn(turn, run_time=0.35))
        self.at("you can repeat")
        rail = RoundedRectangle(width=6.08, height=2.54, corner_radius=0.22,
                                stroke_color=AMBER, stroke_width=3.1,
                                fill_color=BG, fill_opacity=0.82).move_to(position(TRAY_X, -0.29))
        height = ValueTracker(0.78)
        level = always_redraw(lambda: RoundedRectangle(
            width=5.75, height=height.get_value(), corner_radius=0.16,
            stroke_width=0, fill_color=AMBER, fill_opacity=0.84,
        ).move_to(position(TRAY_X, -1.37 + height.get_value() / 2)))
        longest = tray_heading("longest list recalled")
        self.play(swap(turn, longest, run_time=0.65), FadeIn(rail), FadeIn(level), run_time=0.65)
        self.at("can change with focus")
        self.play(height.animate.set_value(1.99), run_time=1.11)
        self.at("and rest")
        self.play(height.animate.set_value(1.15), run_time=0.91)
        self.at("even for adults")
        self.play(height.animate.set_value(1.62), run_time=1.0)
        self.finish()


class S11ReturnAndHandoff(SpokenScene):
    def construct(self):
        world = tray()
        table = tabletop()
        board = clipboard(position(2.78, -3.39)).scale(0.49)
        listener = ear()
        timer = clock_face(position(-0.69, -3.40)).scale(0.69)
        rim = world.bed.copy().set_fill(opacity=0).set_stroke(PURPLE, opacity=0.46, width=3.4)
        self.add(world, table, board, listener, timer, rim)
        self.at("every round starts")
        wave = air_wave(position(-6.26, 0.63), radius=0.52)
        self.play(Create(wave), run_time=0.35)
        self.play(wave.animate.shift(RIGHT * 1.48), run_time=1.0)
        self.play(FadeOut(wave, shift=RIGHT * 0.24), run_time=0.45)
        fresh = strip((4, 9, 1), y=-0.86, big=True)
        self.play(LaggedStart(*(FadeIn(tile, shift=RIGHT * 0.24) for tile in fresh), lag_ratio=0.29),
                  run_time=1.12)
        self.at("keep fresh items in mind")
        self.play(world.bed.animate.set_fill(TRAY_ACTIVE), *(light(tile) for tile in fresh),
                  run_time=1.18)
        self.at("repeat or rearrange")
        passing_tile = fresh[2]
        neighbors = fresh[:2]
        lift = UP * 2.03
        slot = fresh[1].get_center() - fresh[0].get_center()
        # Give the moving digit its own lane above the other two.
        self.play(passing_tile.animate.shift(lift), run_time=0.38)
        self.play(passing_tile.animate.shift(-2 * slot), neighbors.animate.shift(slot), run_time=0.75)
        self.play(passing_tile.animate.shift(-lift), run_time=0.38)
        self.at("predict first at the table")
        chart = observation_chart(position(-4.67, -1.53))
        self.play(FadeIn(chart, shift=UP * 0.16), run_time=0.77)
        self.at("check the digits and")
        self.play(passing_tile.animate.shift(lift), run_time=0.38)
        self.play(passing_tile.animate.shift(2 * slot), neighbors.animate.shift(-slot), run_time=0.75)
        self.play(passing_tile.animate.shift(-lift), run_time=0.38)
        self.at("and see what fits")
        self.play(world.bed.animate.set_fill(TRAY_FILL), run_time=1.18)
        self.finish()


class S12End(EndCard):
    LINE = "Memory holds new things briefly before they fade or stay."
