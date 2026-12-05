"""Same Table, Different View.

Colour map: warm tan tabletop, BLUE viewer, TEAL toy, GREEN lamp,
CORAL barrier, GOLD light paths, and white tape.
"""
from bp_parts import *
from bp_style import EndCard


TAN = "#674B38"
RIM = "#A67954"
EDGE = "#463027"
CORAL = RED
RAY = "#FFE39A"
INK = "#1B2730"
TAPE = "#F5F2E6"

SEAT = {
    1: np.array([0.0, -2.13, 0.0]),
    2: np.array([4.86, -0.80, 0.0]),
    3: np.array([0.0, 1.87, 0.0]),
    4: np.array([-4.86, -0.80, 0.0]),
}
TURN = {1: 0, 2: PI / 2, 3: PI, 4: -PI / 2}
VIEWER_SCALE, TOY_SCALE = 1.10, 1.23
LAMP = np.array([0.0, -0.80, 0.0])
BARRIER = np.array([0.0, 0.61, 0.0])
BLOCK = np.array([-2.03, -0.37, 0.0])
LAMP_LEFT = np.array([-2.65, -0.80, 0.0])
WALL_W, WALL_H = 2.48, 0.56


def xy(x, y):
    return np.array([x, y, 0.0])


def rounded(w, h, corner, fill, stroke=None, sw=2):
    return RoundedRectangle(
        width=w, height=h, corner_radius=corner,
        fill_color=fill, fill_opacity=1,
        stroke_color=stroke or fill, stroke_width=sw if stroke else 0,
    )


def tape_pair(at, separation=0.58, angle=0):
    marks = VGroup(*[
        rounded(0.26, 0.13, 0.025, TAPE).move_to(RIGHT * separation * sign)
        for sign in (-1, 1)
    ])
    return marks.rotate(angle, about_point=ORIGIN).shift(at).set_z_index(1)


def tabletop():
    apron = rounded(12.40, 5.55, 0.53, EDGE).move_to(xy(0, -0.22))
    top = rounded(12.40, 5.52, 0.53, TAN, RIM, 2.2).move_to(xy(0, -0.11))
    bevel = rounded(12.04, 5.38, 0.42, TAN, "#79583D", 1.4).move_to(top)
    return VGroup(apron, top, bevel)


def table_marks():
    marks = VGroup()
    for n, at in SEAT.items():
        marks.add(tape_pair(at, separation=0.70, angle=TURN[n]))
    return marks


def seat_names():
    labels = {1: (-2.06, -2.20), 2: (4.85, -1.78),
              3: (-2.23, 1.87), 4: (-4.85, -1.78)}
    return VGroup(*[
        T(f"Seat {n}", 28, TAPE).move_to(xy(*at)).set_z_index(8)
        for n, at in labels.items()
    ])


def schematic():
    return scope_tag(size=28, color=TEXT).shift(LEFT * 0.12 + UP * 0.04).set_z_index(9)


def pawn(color, is_toy=False, arrows=False):
    """A top-down viewer facing local +y, with the eyes at its leading edge."""
    shoulders = Ellipse(width=0.99, height=0.65, fill_color=color, fill_opacity=1,
                        stroke_color=INK, stroke_width=2.1).move_to(0.21 * DOWN)
    inset = Arc(radius=0.30, start_angle=PI + 0.16, angle=PI - 0.32,
                color=INK, stroke_width=2.2).move_to(xy(0, -0.33))
    if is_toy:
        head = rounded(0.70, 0.65, 0.15, color, INK, 2.1).move_to(0.12 * UP)
        ears = VGroup(*[
            rounded(0.17, 0.27, 0.065, color, INK, 1.6).move_to(xy(sign * 0.36, 0.12))
            for sign in (-1, 1)
        ])
    else:
        head = Circle(radius=0.36, color=INK, stroke_width=2.1,
                      fill_color=color, fill_opacity=1).move_to(0.12 * UP)
        ears = VGroup()
    visor = rounded(0.54, 0.20, 0.09, INK).move_to(0.27 * UP)
    eyes = VGroup(*[Dot(xy(sign * 0.125, 0.27), radius=0.050, color=TAPE) for sign in (-1, 1)])
    person = VGroup(shoulders, inset, ears, head, visor, eyes).set_z_index(6)
    person.scale(TOY_SCALE if is_toy else VIEWER_SCALE, about_point=ORIGIN)
    if arrows:
        indicators = facing_arrows()
        person.add(indicators)
    return person


def facing_arrows():
    return VGroup(*[
        Arrow(xy(sign * 0.62, 0.10), xy(sign * 1.35, 0.10), buff=0,
              color=BLUE, stroke_width=5, max_tip_length_to_length_ratio=0.26)
        for sign in (-1, 1)
    ]).set_z_index(7)


def at_seat(n, toy=False, arrows=False):
    return pawn(TEAL if toy else BLUE, toy, arrows).rotate(TURN[n], about_point=ORIGIN).shift(SEAT[n])


def eye_at(n):
    angle = TURN[n]
    scale = VIEWER_SCALE if n == 1 else TOY_SCALE
    return SEAT[n] + 0.36 * scale * xy(-np.sin(angle), np.cos(angle))


def lamp(at=LAMP):
    rim = Circle(radius=0.48, fill_color=INK, fill_opacity=1, stroke_color=GREEN, stroke_width=2.8)
    glass = Circle(radius=0.35, fill_color=GREEN, fill_opacity=1, stroke_width=0)
    center = Circle(radius=0.21, fill_color="#E1F2AC", fill_opacity=1, stroke_width=0)
    filament = Line(LEFT * 0.10, RIGHT * 0.10, color="#60823D", stroke_width=3.0)
    return VGroup(rim, glass, center, filament).shift(at).set_z_index(6)


def barrier(at=BARRIER):
    shell = rounded(WALL_W, WALL_H, 0.09, CORAL, "#41252A", 2.2)
    edge = rounded(WALL_W - 0.18, 0.13, 0.040, "#A5453C").shift(DOWN * 0.14)
    highlight = Line(LEFT * 1.06, RIGHT * 1.06, color="#FFAB94", stroke_width=2.5).shift(UP * 0.15)
    return VGroup(shell, edge, highlight).shift(at).set_z_index(6)


def board(viewer=1, toy=3, wall=True, source=LAMP, show_names=True):
    parts = {
        "board": tabletop(), "seats": table_marks(), "scope": schematic(),
        "lamp_tape": tape_pair(source),
        "lamp": lamp(source),
    }
    if show_names:
        parts["names"] = seat_names()
    if wall:
        parts["barrier_tape"] = tape_pair(BARRIER, separation=1.39)
        parts["barrier"] = barrier()
    if viewer:
        parts["viewer"] = at_seat(viewer)
    if toy:
        parts["toy"] = at_seat(toy, toy=True)
    return parts


def add_board(scene, parts, omit=()):
    scene.add(*(mob for name, mob in parts.items() if name not in omit))


def light_ray(source, target, width=9):
    """A single straight segment, with a soft outline and bright centre."""
    halo = Line(source, target, color=GOLD, stroke_width=width + 19, stroke_opacity=0.50)
    line = Line(source, target, color=RAY, stroke_width=width)
    return VGroup(halo, line).set_z_index(4)


def trace(ray, seconds):
    return AnimationGroup(*(Create(line) for line in ray), run_time=seconds, rate_func=linear)


def light_packet(ray, seconds=1.15):
    """A broad glow carries the light along the ray and stops at its endpoint."""
    start, end = ray[1].get_start(), ray[1].get_end()

    def patch(progress):
        a = interpolate(start, end, max(0, progress - 0.50))
        b = interpolate(start, end, min(1, progress + 0.015))
        beam = Line(a, b, stroke_width=58, color=RAY)
        return VGroup(beam).set_z_index(3)

    marker = patch(0).set_opacity(0)

    def advance(mob, alpha):
        mob.become(patch(alpha)).set_opacity(0.54 * min(1.0, 6 * alpha, 6 * (1 - alpha)))

    return UpdateFromAlphaFunc(marker, advance, run_time=seconds, rate_func=linear, remover=True)


def stopped_ray():
    return light_ray(LAMP, xy(BARRIER[0], BARRIER[1] - WALL_H / 2 - 0.04))


def stop_mark(at=xy(0, BARRIER[1] - WALL_H / 2 - 0.065)):
    return Line(at + LEFT * 0.24, at + RIGHT * 0.24, color=RAY, stroke_width=6).set_z_index(7)


def focus(at, radius, color, seconds=1.45):
    """A single highlight which draws attention to the subject being named."""
    ring = Circle(radius=radius, stroke_color=color, stroke_width=6).move_to(at).set_z_index(5)
    glow = glow_disc(at, max(radius + 0.29, 0.95), color)
    return Succession(
        AnimationGroup(FadeIn(glow, scale=0.74), Create(ring),
                       run_time=seconds * 0.47, rate_func=linear),
        FadeOut(VGroup(ring, glow), run_time=seconds * 0.53),
    )


def glow_disc(at, radius, color):
    return VGroup(*[
        Circle(radius=radius * scale, fill_color=color, fill_opacity=opacity, stroke_width=0).move_to(at)
        for scale, opacity in ((1.0, 0.20), (0.86, 0.26), (0.70, 0.38))
    ]).set_z_index(2)


def tape_highlight(marks, seconds=1.65):
    accents = VGroup(*[
        SurroundingRectangle(mark, color=RAY, stroke_width=5, buff=0.065, corner_radius=0.055)
        for mark in marks
    ]).set_z_index(7)
    glows = VGroup(*[glow_disc(mark.get_center(), 0.55, RAY) for mark in marks])
    return Succession(
        AnimationGroup(Create(accents), FadeIn(glows, scale=0.8), run_time=seconds * 0.54),
        FadeOut(VGroup(accents, glows), run_time=seconds * 0.46),
    )


def note(text, x, y, color=TEXT, size=32):
    return T(text, size, color, weight=SEMIBOLD).move_to(xy(x, y)).set_z_index(9)


def walk(mob, model, points, angle0, angle1, seconds, turn_rate=smooth):
    route = CubicBezier(*points)

    def step(obj, alpha):
        pos = route.point_from_proportion(alpha)
        angle = interpolate(angle0, angle1, turn_rate(alpha))
        obj.become(model.copy().rotate(angle, about_point=ORIGIN).shift(pos))

    return UpdateFromAlphaFunc(mob, step, run_time=seconds, rate_func=smooth)


def toy_to_side(toy, seconds=2.45, reverse=False):
    route = [SEAT[3], xy(3.9, 2.83), xy(5.30, 1.96), SEAT[2]]
    a, b = TURN[3], TURN[2]
    if reverse:
        route.reverse()
        a, b = b, a
    return walk(toy, pawn(TEAL, is_toy=True), route, a, b, seconds)


def block(at, size=0.80):
    body = rounded(size, size, 0.10, "#C8A477", "#3E3024", 2.5)
    face = rounded(size * 0.77, size * 0.70, 0.06, "#E4BE86").shift(UP * size * 0.07)
    return VGroup(body, face).move_to(at).set_z_index(6)


def paper_tube(ray):
    a, b = ray[1].get_start(), ray[1].get_end()
    upper, lower = interpolate(a, b, 0.055), interpolate(a, b, 0.92)
    sleeve = rounded(0.89, upper[1] - lower[1], 0.19, "#D7DFE3", TAPE, 3.2)
    sleeve.set_fill("#D7DFE3", opacity=0.54).move_to((upper + lower) / 2)
    rims = VGroup(*[
        Ellipse(width=0.89, height=0.19, color=TAPE, stroke_width=2.9).move_to(at)
        for at in (upper, lower)
    ])
    return VGroup(sleeve, rims).set_z_index(3)


def brain():
    at = xy(2.28, -2.03)
    silhouette = RoundedRectangle(width=0.93, height=0.65, corner_radius=0.28,
                                 stroke_color=BLUE, stroke_width=3, fill_color=INK, fill_opacity=1)
    lobes = VGroup(
        Arc(radius=0.17, start_angle=0.16, angle=3.0, color=BLUE, stroke_width=2.5).shift(xy(-0.20, -0.08)),
        Arc(radius=0.15, start_angle=3.1, angle=3.0, color=BLUE, stroke_width=2.5).shift(xy(0.20, 0.10)),
        Line(DOWN * 0.22, UP * 0.22, color=BLUE, stroke_width=2.2),
    )
    return VGroup(silhouette, lobes).shift(at).set_z_index(6)


def house():
    roof = rounded(2.62, 1.36, 0.08, "#7B4136", "#3E2628", 2.5)
    ridge = (xy(-0.87, 0), xy(0.87, 0))
    back_roof = Polygon(xy(-1.31, 0.68), xy(1.31, 0.68), *ridge[::-1],
                        fill_color="#974A3D", fill_opacity=1, stroke_width=0)
    front_roof = Polygon(xy(-1.31, -0.68), xy(1.31, -0.68), *ridge[::-1],
                         fill_color="#C26951", fill_opacity=1, stroke_width=0)
    roofline = Line(*ridge, color="#E7A087", stroke_width=3.4)
    back = VGroup(*[rounded(0.34, 0.20, 0.04, "#5E332A").move_to(xy(x, 0.40))
                    for x in (-0.60, 0.60)])
    front = rounded(0.37, 0.33, 0.04, "#F7D4A3", "#3E2628").shift(DOWN * 0.50)
    return VGroup(roof, back_roof, front_roof, roofline, back, front).shift(xy(0, -0.10)).set_z_index(6)


def prediction(answered=False):
    q = question_card("Side seat: clear or blocked?", y=3.28, size=32, max_w=6.4)
    q.shift(LEFT * 2.82)
    choices = VGroup()
    for i, (name, x, width) in enumerate((("Clear", 0.78, 1.74), ("Blocked", 3.08, 2.28))):
        chosen = answered and i == 0
        muted = answered and i == 1
        option = boxed_label(name, INK, size=29, box=(width, 0.63), pad=0.14, stroke=1.8)
        option.box.set_fill(("#26343D" if muted else RAY) if answered else "#BCC9C9", opacity=1)
        option.box.set_stroke(("#5A7279" if muted else RAY) if answered else "#CCD6D7")
        if muted:
            option.label.set_color(TEXT)
        option.label.shift(RIGHT * 0.14)
        marker = Circle(radius=0.115, stroke_width=2.8, stroke_color=TEXT if muted else INK,
                        fill_color=GOLD, fill_opacity=float(chosen))
        marker.move_to(option.box.get_left() + RIGHT * 0.29)
        choices.add(option.add(marker).move_to(xy(x, 3.28)))
    return q.set_z_index(10), choices.set_z_index(10)


class S00Hook(SpokenScene):
    def construct(self):
        world = board()
        question = note("?", 2.85, 0.93, RAY, size=90)
        add_board(self, world)
        self.add(question)
        self.at("look different")
        self.play(focus(xy(2.85, 0.91), 0.59, GOLD, 1.65))
        self.at("Nothing on the tabletop")
        self.play(tape_highlight(VGroup(*world["lamp_tape"], *world["barrier_tape"]), 2.1))
        viewer_mark = rounded(2.65, 1.12, 0.20, "#ACDDE5").set_fill(opacity=0.67)
        viewer_mark.move_to(SEAT[1] + UP * 0.10).set_z_index(0)
        toy_mark = rounded(2.65, 1.12, 0.20, "#A9E4D5").set_fill(opacity=0.67)
        toy_mark.move_to(SEAT[3] + DOWN * 0.10).set_z_index(0)
        self.at("viewer on one side")
        self.play(FadeIn(viewer_mark, scale=0.85), run_time=1.05)
        self.at("toy across from them")
        self.play(FadeIn(toy_mark, scale=0.85), run_time=1.15)
        self.at("the same view")
        self.play(FadeOut(VGroup(question, viewer_mark, toy_mark)), run_time=0.78)
        self.finish()


class S01Title(TitleCard):
    LESSON = "See From Another Seat"
    TITLE = "Same Table, Different View"

    def construct(self):
        add_board(self, board(show_names=False))
        veil = rounded(12.31, 5.45, 0.49, BG).set_fill(opacity=0.90).move_to(xy(0, -0.11)).set_z_index(10)
        title = fit_text(self.TITLE, max_w=10.8, size=57, font=TITLE_FONT).move_to(xy(0, 0.37)).set_z_index(11)
        lesson = note(self.LESSON, 0, -0.61, TEXT, 29).set_z_index(11)
        rule = Line(LEFT * 0.53, RIGHT * 0.53, color=GOLD, stroke_width=4).shift(1.13 * DOWN).set_z_index(11)
        self.add(veil)
        self.play(FadeIn(title, shift=0.11 * UP), run_time=0.38)
        self.play(FadeIn(lesson), GrowFromCenter(rule), run_time=0.30)
        self.wait(0.75)
        self.play(FadeOut(VGroup(title, lesson, rule)), run_time=0.30)
        self.play(FadeOut(veil), run_time=0.27)


class S02StraightLight(SpokenScene):
    def construct(self):
        world = board()
        add_board(self, world)
        prop = block(BLOCK)
        bounce_at = BLOCK + RIGHT * 0.36
        incident = light_ray(LAMP, bounce_at)
        reflected = light_ray(bounce_at, eye_at(1))
        direct = light_ray(LAMP, eye_at(1))
        self.at("Seeing can start")
        self.play(FadeOut(world["toy"]), FadeOut(world["barrier"]), FadeOut(world["barrier_tape"]),
                  FadeIn(prop), run_time=0.64)
        self.at("light bounces off")
        self.play(trace(incident, 1.06))
        self.at("travels straight")
        self.play(trace(reflected, 1.36))
        self.at("into your eyes")
        self.play(focus(eye_at(1), 0.27, RAY, 0.92))
        self.at("Eyes then send")
        icon = brain()
        signal = Arrow(xy(0.46, -2.12), xy(1.75, -2.04), buff=0, color=BLUE,
                       stroke_width=6, max_tip_length_to_length_ratio=0.19).set_z_index(5)
        signal_label = place_label(T("signal to brain", 30, TEXT), icon, dirs=(UP,), buff=0.24).set_z_index(9)
        self.play(FadeIn(icon), GrowArrow(signal), run_time=0.68)
        self.play(FadeIn(signal_label, run_time=0.45), focus(icon.get_center(), 0.54, BLUE, 1.85))
        self.at("That straight path")
        self.play(FadeOut(VGroup(prop, incident, reflected, icon, signal, signal_label)), run_time=0.38)
        self.play(trace(direct, 0.94))
        self.at("line of sight")
        beam_glow = glow_disc(xy(0, -1.19), 1.23, RAY)
        self.play(FadeIn(note("line of sight", 2.00, -1.21, RAY)), FadeIn(beam_glow), run_time=0.78)
        self.at("looking through a")
        tube = paper_tube(direct)
        self.play(FadeOut(beam_glow), FadeIn(tube, shift=LEFT * 0.87), run_time=0.76)
        self.at("paper tube")
        self.play(FadeIn(note("paper tube", -2.01, -1.26)), run_time=0.57)
        self.finish()


class S03BarrierBlocks(SpokenScene):
    def construct(self):
        world = board()
        add_board(self, world, omit=("toy", "barrier", "barrier_tape"))
        direct = light_ray(LAMP, eye_at(1))
        tube = paper_tube(direct)
        old = VGroup(note("line of sight", 2.00, -1.21, RAY), note("paper tube", -2.01, -1.26))
        self.add(direct, tube, old)
        self.at("Because light travels")
        self.play(FadeOut(tube), FadeOut(old), run_time=0.46)
        self.play(light_packet(direct, 1.18), focus(LAMP, 0.57, GREEN, 1.18))
        self.at("in straight lines")
        self.play(FadeIn(world["toy"]), FadeIn(world["barrier_tape"]), run_time=0.41)
        wall = world["barrier"].shift(RIGHT * 3.51)
        self.play(FadeIn(wall), run_time=0.45)
        self.at("see through blocks")
        self.play(focus(wall.get_center(), 0.77, CORAL, 1.65))
        self.at("Set a tall barrier")
        self.play(wall.animate.move_to(BARRIER), run_time=1.65)
        self.at("Direct light stops")
        ray = stopped_ray()
        stop = stop_mark()
        self.play(trace(ray, 1.02))
        self.play(GrowFromCenter(stop), focus(stop.get_center(), 0.86, RAY, 1.76))
        label = note("light blocked", 2.43, -0.06, RAY)
        self.play(FadeIn(label), run_time=0.49)
        self.at("The lamp stays put")
        stays = note("stays put", -1.80, -0.76)
        self.play(tape_highlight(world["lamp_tape"], 2.05), FadeIn(stays, run_time=0.48))
        self.at("to the toy is blocked")
        self.play(FadeOut(stays), light_packet(ray, 1.53), focus(SEAT[3], 0.82, TEAL, 1.53))
        self.play(FadeOut(label), run_time=0.28)
        self.finish()


class S04PerspectiveGuidingIdea(SpokenScene):
    def construct(self):
        world = board()
        add_board(self, world)
        direct = light_ray(LAMP, eye_at(1))
        stopped, stop = stopped_ray(), stop_mark()
        self.add(direct, stopped, stop)
        definition = note("visual perspective", -3.54, 0.76, RAY)
        self.at("Blocked or clear")
        self.play(light_packet(stopped, 1.25), focus(stop.get_center(), 0.83, RAY, 1.25))
        self.at("what appears from one spot")
        self.play(light_packet(direct, 1.43), focus(SEAT[1], 0.89, BLUE, 1.43))
        self.at("visual perspective")
        self.play(FadeIn(definition), run_time=0.55)
        self.at("It is like seeing")
        fixed = VGroup(world["lamp"], world["lamp_tape"], world["barrier_tape"])
        self.play(FadeOut(VGroup(stopped, stop, direct, definition)), FadeOut(fixed), run_time=0.42)
        building = house()
        self.play(ReplacementTransform(world["barrier"], building), run_time=0.66)
        front = light_ray(building.get_bottom(), eye_at(1))
        back = light_ray(building.get_top(), eye_at(3))
        front_label = note("front from street", 3.20, -0.59)
        rear_label = note("back from yard", 2.49, 1.64)
        self.at("front from the street")
        self.play(trace(front, 1.35), FadeIn(front_label, run_time=0.5),
                  focus(building.get_center() + 0.52 * DOWN, 0.48, RAY, 1.35))
        self.at("its back from the yard")
        self.play(trace(back, 1.27), FadeIn(rear_label, run_time=0.5),
                  focus(building.get_center() + 0.40 * UP, 0.46, RAY, 1.27))
        self.at("Even when nothing moves")
        new_wall = barrier()
        self.play(FadeOut(VGroup(front, back, front_label, rear_label)), run_time=0.38)
        self.play(ReplacementTransform(building, new_wall), FadeIn(fixed), run_time=0.81)
        self.at("where someone sits")
        self.play(trace(stopped, 0.85), FadeIn(stop), FadeIn(definition),
                  focus(SEAT[3], 0.64, TEAL, 1.46))
        self.play(FadeOut(definition), run_time=0.53)
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        world = board()
        ray, stop = stopped_ray(), stop_mark()
        add_board(self, world)
        self.add(ray, stop)
        self.at("Test that rule")
        self.play(light_packet(ray, 1.75), focus(stop.get_center(), 0.83, RAY, 1.75))
        self.at("stay taped down")
        marks = VGroup(*world["lamp_tape"], *world["barrier_tape"])
        self.play(tape_highlight(marks, 1.65))
        self.at("hides the lamp")
        self.play(light_packet(ray, 1.80), focus(stop.get_center(), 0.83, RAY, 1.80))
        self.at("Now move only the toy")
        self.play(toy_to_side(world["toy"]))
        self.at("Will straight light reach")
        q, choices = prediction()
        self.play(FadeIn(q), run_time=0.72)
        self.at("reach the toy")
        self.play(FadeIn(choices[0]), run_time=0.66)
        self.at("or stay blocked", lead=-0.15)
        self.play(FadeIn(choices[1], rate_func=rate_functions.ease_in_cubic), run_time=1.78)
        self.finish()


class S06PredictPause(NarratedScene):
    def construct(self):
        add_board(self, board(toy=2))
        self.add(stopped_ray(), stop_mark(), *prediction())
        self.wait(self.narration_s)


class S07Reveal(SpokenScene):
    def construct(self):
        world = board(toy=2)
        add_board(self, world)
        old_ray, stop = stopped_ray(), stop_mark()
        blocked = VGroup(old_ray, stop)
        q, choices = prediction()
        self.add(blocked, q, choices)
        self.at("Clear")
        choices.become(prediction(answered=True)[1])
        self.play(focus(SEAT[2], 0.86, TEAL, 1.66))
        self.at("From the side seat")
        self.play(FadeOut(VGroup(q, choices)), run_time=0.48)
        self.at("a straight line of sight")
        new_ray = light_ray(LAMP, eye_at(2))
        self.play(trace(new_ray, 1.83), focus(SEAT[2], 0.64, TEAL, 1.83))
        self.at("past the barrier's edge")
        path_label = note("unblocked path", 2.66, -0.19, RAY)
        self.play(FadeIn(path_label), run_time=0.55)
        self.at("Direct light from")
        self.play(light_packet(new_ray, 2.02), focus(LAMP, 0.62, GREEN, 2.02))
        self.at("the toy's eyes")
        self.play(focus(eye_at(2), 0.32, RAY, 1.03))
        self.at("The lamp and barrier")
        marks = VGroup(*world["lamp_tape"], *world["barrier_tape"])
        self.play(tape_highlight(marks, 1.88))
        self.at("changing seats")
        self.play(light_packet(new_ray, 1.80), FadeOut(path_label, run_time=0.82),
                  focus(SEAT[2], 0.64, TEAL, 1.80))
        self.finish()


FLOOR = -2.23
SIDE_LAMP = xy(-4.10, -0.01)
SIDE_TOY = xy(4.22, FLOOR + 12.5 * 0.12)
SIDE_WALL_X = 0.94
SIDE_WALL_TOP = FLOOR + 28 * 0.12
SIDE_WALL_LEFT = SIDE_WALL_X - 0.36
HIGH_EYE = xy(4.22, 2.66)


def side_table():
    lip = rounded(12.40, 0.66, 0.13, EDGE, RIM, 2.1).move_to(xy(0, FLOOR - 0.31))
    top = rounded(12.40, 0.21, 0.095, TAN, RIM, 2.2).move_to(xy(0, FLOOR - 0.08))
    edge = rounded(12.04, 0.155, 0.068, TAN, "#79583D", 1.4).move_to(top)
    return VGroup(lip, top, edge)


def profile_lamp():
    x, y, _ = SIDE_LAMP
    base = rounded(1.20, 0.18, 0.06, GREEN, INK, 2.4).move_to(xy(x, FLOOR + 0.09))
    stem = rounded(0.15, 2.06, 0.050, GREEN, INK, 1.8).move_to(xy(x, FLOOR + 1.15))
    shade = Polygon(xy(x - 0.43, y + 0.49), xy(x + 0.34, y + 0.49), xy(x + 0.65, y - 0.05),
                    xy(x - 0.66, y - 0.05), fill_color=GREEN, fill_opacity=1,
                    stroke_color=INK, stroke_width=2.7)
    bulb = Circle(radius=0.19, fill_color="#E1F2AC", fill_opacity=1, stroke_width=0).move_to(SIDE_LAMP)
    return VGroup(base, stem, shade, bulb).set_z_index(6)


def profile_toy():
    x, y, _ = SIDE_TOY
    body = rounded(0.88, 1.16, 0.17, TEAL, INK, 2.3).move_to(xy(x + 0.43, FLOOR + 0.58))
    head = rounded(0.91, 0.74, 0.16, TEAL, INK, 2.3).move_to(xy(x + 0.33, y - 0.02))
    ear = rounded(0.22, 0.27, 0.07, TEAL, INK, 2.0).move_to(xy(x + 0.71, y + 0.29))
    eye = Circle(radius=0.13, stroke_color=INK, stroke_width=2.5,
                 fill_color=TAPE, fill_opacity=1).move_to(xy(x + 0.06, y))
    pupil = Dot(xy(x + 0.02, y), radius=0.054, color=INK)
    return VGroup(body, ear, head, eye, pupil).set_z_index(6)


def profile_barrier():
    height = SIDE_WALL_TOP - FLOOR
    body = rounded(0.72, height, 0.075, CORAL, "#48272A", 2.6).move_to(xy(SIDE_WALL_X, FLOOR + height / 2))
    edge = rounded(0.13, height - 0.17, 0.035, "#A5453C").move_to(body)
    edge.align_to(body, RIGHT).shift(0.045 * LEFT)
    bevel = Line(xy(SIDE_WALL_X - 0.23, FLOOR + 0.16), xy(SIDE_WALL_X - 0.23, SIDE_WALL_TOP - 0.16),
                 color="#FFAA96", stroke_width=2.4)
    return VGroup(body, edge, bevel).set_z_index(6)


def side_board():
    return {"board": side_table(), "lamp": profile_lamp(), "barrier": profile_barrier(),
            "toy": profile_toy(), "scope": schematic()}


def eye_icon(at, color=BLUE, scale=1):
    left, right = 0.43 * LEFT, 0.43 * RIGHT
    eye = VGroup(
        ArcBetweenPoints(left, right, angle=-1.13, stroke_color=color, stroke_width=5),
        ArcBetweenPoints(left, right, angle=1.13, stroke_color=color, stroke_width=5),
        Circle(radius=0.14, stroke_color=color, stroke_width=3, fill_color=INK, fill_opacity=1),
        Dot(radius=0.056, color=TAPE),
    )
    return eye.scale(scale).move_to(at).set_z_index(7)


def height_measure(x, y, color):
    tick = 0.12
    return VGroup(
        Line(xy(x, FLOOR), xy(x, y), color=color, stroke_width=3.5),
        Line(xy(x - tick, FLOOR), xy(x + tick, FLOOR), color=color, stroke_width=3.5),
        Line(xy(x - tick, y), xy(x + tick, y), color=color, stroke_width=3.5),
    )


def low_sight():
    frac = (SIDE_WALL_LEFT - 0.035 - SIDE_LAMP[0]) / (SIDE_TOY[0] - SIDE_LAMP[0])
    impact = interpolate(SIDE_LAMP, SIDE_TOY, frac)
    tail = Line(impact + UP * 0.15, impact + DOWN * 0.15, color=RAY, stroke_width=5).set_z_index(5)
    return light_ray(SIDE_LAMP, impact), tail


def high_sight():
    return light_ray(SIDE_LAMP, HIGH_EYE + LEFT * 0.16)


class S08EyeHeight(SpokenScene):
    def construct(self):
        world = board(toy=2)
        add_board(self, world)
        old_direct = light_ray(LAMP, eye_at(2))
        old_stop = VGroup(stopped_ray(), stop_mark())
        self.add(old_stop, old_direct)
        side = side_board()
        self.at("Besides seat spot")
        fading = VGroup(old_stop, old_direct, world["seats"], world["names"],
                        world["lamp_tape"], world["barrier_tape"], world["viewer"])
        self.play(FadeOut(fading), toy_to_side(world["toy"], seconds=1.07, reverse=True))
        self.at("eye height")
        self.play(*(ReplacementTransform(world[key], side[key])
                    for key in ("board", "lamp", "barrier", "toy")), run_time=1.80)
        low, stop = low_sight()
        self.play(trace(low, 0.92), GrowFromCenter(stop, run_time=0.63))
        self.at("A toy's eyes sit")
        toy_height = height_measure(5.37, SIDE_TOY[1], TEAL)
        toy_label = note("about 10–15 cm", 4.64, 0.33)
        self.play(Create(toy_height), focus(SIDE_TOY, 0.60, TEAL, 0.93), run_time=0.93)
        self.at("about 10 to 15")
        self.play(FadeIn(toy_label), run_time=0.55)
        self.at("below a barrier")
        wall_height = height_measure(1.62, SIDE_WALL_TOP, CORAL)
        wall_label = note("about 28 cm", 2.92, 1.42)
        self.play(Create(wall_height), run_time=0.70)
        self.at("about 28 centimeters")
        self.play(FadeIn(wall_label, run_time=0.55), focus(xy(SIDE_WALL_X, 0.52), 0.63, CORAL, 1.40))
        self.at("From higher up")
        eye = eye_icon(HIGH_EYE)
        self.play(FadeOut(VGroup(toy_label, wall_label, toy_height, wall_height)),
                  FadeIn(eye, shift=0.16 * UP), run_time=0.57)
        high = high_sight()
        self.at("light can reach")
        looks_over = note("looks over", -0.90, 2.18, RAY)
        self.play(trace(high, 1.10), Succession(Wait(0.65), FadeIn(looks_over, run_time=0.45)))
        self.finish()


class S09OppositeView(SpokenScene):
    def construct(self):
        side = side_board()
        add_board(self, side)
        old_light = VGroup(*low_sight(), high_sight(), eye_icon(HIGH_EYE), note("looks over", -0.90, 2.18, RAY))
        self.add(old_light)
        world = board(toy=None, wall=False)
        self.at("Even with nothing blocking")
        self.play(FadeOut(old_light), FadeOut(side["barrier"]), run_time=0.46)
        self.play(ReplacementTransform(side["board"], world["board"]),
                  ReplacementTransform(side["lamp"], world["lamp"]),
                  FadeOut(side["toy"]), FadeIn(world["viewer"]),
                  FadeIn(world["seats"]), run_time=1.84)
        self.at("switching seats")
        self.play(focus(SEAT[1], 0.70, BLUE, 1.70), FadeIn(world["names"], run_time=0.53))
        self.at("Set the lamp to your left")
        lamp_mark = tape_pair(LAMP_LEFT)
        person = at_seat(1, arrows=True)
        left_lab = note("left", -1.08, -1.47, BLUE)
        self.remove(world["viewer"])
        self.add(person)
        self.play(world["lamp"].animate(run_time=1.18).shift(LAMP_LEFT - LAMP),
                  FadeIn(lamp_mark, run_time=1.18), FadeIn(left_lab, run_time=0.50))
        self.at("Crossing the table")
        self.play(FadeOut(left_lab), FadeOut(world["names"][1]), run_time=0.25)
        route = [SEAT[1], xy(6.75, -2.73), xy(6.75, 2.69), SEAT[3]]
        self.play(walk(person, pawn(BLUE, arrows=True), route, 0, -PI, 3.48))
        self.at("right follow which way")
        arrow = person[-1][1]
        self.play(arrow.animate.set_color(RAY), FadeIn(world["names"][1]), run_time=0.68)
        self.at("that unmoved lamp")
        self.play(tape_highlight(lamp_mark, 1.55), focus(LAMP_LEFT, 0.83, RAY, 1.55))
        self.at("on your right")
        self.play(FadeIn(note("right", -1.02, 1.23, RAY)), run_time=0.58)
        self.finish()


def ray_until_wall(source, destination, wall_at):
    """Intersect the straight path with the near face of the barrier, if crossed."""
    vector = destination - source
    enter, leave = 0.0, 1.0
    for axis, radius in enumerate((WALL_W / 2, WALL_H / 2 + 0.04)):
        lo, hi = wall_at[axis] - radius, wall_at[axis] + radius
        if abs(vector[axis]) < 1e-8:
            if not lo <= source[axis] <= hi:
                return destination
            continue
        a, b = sorted(((lo - source[axis]) / vector[axis], (hi - source[axis]) / vector[axis]))
        enter, leave = max(enter, a), min(leave, b)
        if enter > leave:
            return destination
    return source + vector * enter


def change_trial(wall, toy, ray, wall_from, wall_to, toy_from, toy_to, seconds):
    toy_center = toy.get_center() - toy_from

    def step(obj, alpha):
        wall_delta = interpolate(wall_from, wall_to, alpha)
        toy_delta = interpolate(toy_from, toy_to, alpha)
        wall.move_to(BARRIER + wall_delta)
        toy.move_to(toy_center + toy_delta)
        end = ray_until_wall(LAMP, eye_at(3) + toy_delta, BARRIER + wall_delta)
        obj.become(light_ray(LAMP, end))
    return UpdateFromAlphaFunc(ray, step, run_time=seconds, rate_func=smooth)


class S10FairTest(SpokenScene):
    def construct(self):
        world = board(viewer=None)
        before = board(viewer=None, toy=None, wall=False, source=LAMP_LEFT)
        before_viewer = at_seat(3, arrows=True)
        before_viewer[-1][1].set_color(RAY)
        before_label = note("right", -1.02, 1.23, RAY)
        add_board(self, before)
        self.add(before_viewer, before_label)
        self.at("When a view changes")
        self.play(FadeOut(VGroup(before_viewer, before_label, before["lamp_tape"])), run_time=0.35)
        self.play(before["lamp"].animate.shift(LAMP - LAMP_LEFT), FadeIn(world["lamp_tape"]),
                  FadeIn(world["barrier_tape"]), run_time=0.84)
        wall, toy = world["barrier"], world["toy"]
        self.play(FadeIn(wall), FadeIn(toy), run_time=0.60)
        ray, stop = stopped_ray(), stop_mark()
        self.play(trace(ray, 0.72), FadeIn(stop, run_time=0.64))
        wall_shift, toy_shift = 2.44 * LEFT, 3.65 * RIGHT
        mixed = note("two changes mixed", -3.51, -1.11, RAY)
        question = note("?", -4.04, 1.30, RAY, 72)
        self.at("Moving two things")
        self.play(FadeOut(stop), run_time=0.23)
        self.play(change_trial(wall, toy, ray, ORIGIN, wall_shift, ORIGIN, toy_shift, 1.41))
        self.at("mixes changes together")
        self.play(FadeIn(question), FadeIn(mixed), focus(SEAT[3] + toy_shift, 0.61, TEAL, 1.58))
        self.at("Instead")
        self.play(FadeOut(question), FadeOut(mixed), run_time=0.27)
        self.play(change_trial(wall, toy, ray, wall_shift, ORIGIN, toy_shift, ORIGIN, 1.13))
        self.play(FadeIn(stop), run_time=0.27)
        self.at("while everything else")
        self.play(FadeOut(stop), run_time=0.21)
        self.play(change_trial(wall, toy, ray, ORIGIN, wall_shift, ORIGIN, ORIGIN, 1.88),
                  tape_highlight(world["lamp_tape"], 1.8),
                  tape_highlight(tape_pair(SEAT[3], separation=0.70), 1.8))
        self.at("makes a fair test")
        self.play(FadeIn(note("fair test: one change", 2.95, 1.12, RAY)), run_time=0.57)
        self.at("the straight path")
        self.play(light_packet(ray, 1.46), focus(SEAT[3], 0.78, TEAL, 1.46))
        self.finish()


def cards():
    return VGroup(
        rounded(1.32, 0.84, 0.06, "#DBD8C9", "#5B493A", 2).rotate(0.16).shift(xy(-3.94, -0.19)),
        rounded(1.32, 0.84, 0.06, TAPE, "#5B493A", 2).rotate(-0.07).shift(xy(-3.54, -0.33)),
    ).set_z_index(6)


def cereal_box():
    body = rounded(2.28, 0.76, 0.085, CORAL, "#48272A", 2.8).move_to(BARRIER)
    fold = Line(body.get_left() + xy(0.14, 0.18), body.get_right() + xy(-0.14, 0.18),
                color="#FFC293", stroke_width=3)
    flap = rounded(0.38, 0.60, 0.04, "#A5453C").move_to(BARRIER + RIGHT * 0.80)
    return VGroup(body, flap, fold).set_z_index(6)


def cup():
    at = xy(2.3, -0.53)
    mouth = Circle(radius=0.48, fill_color="#D8B794", fill_opacity=1,
                   stroke_color="#503A2B", stroke_width=3.3)
    inside = Circle(radius=0.34, fill_color="#896247", fill_opacity=1,
                    stroke_color="#FFF0D3", stroke_width=3.5)
    bottom = Circle(radius=0.21, fill_color="#AC8565", fill_opacity=1, stroke_width=0)
    return VGroup(mouth, inside, bottom).shift(at).set_z_index(6)


class S11ReturnAndHandoff(SpokenScene):
    def construct(self):
        world = board(viewer=None)
        world["barrier"].shift(LEFT * 2.44)
        add_board(self, world)
        final_ray = light_ray(LAMP, eye_at(3))
        fair = note("fair test: one change", 2.95, 1.12, RAY)
        self.add(final_ray, fair)
        self.at("Try it at your table")
        self.play(FadeOut(VGroup(final_ray, fair, world["lamp_tape"], world["barrier_tape"])), run_time=0.47)
        self.at("with two cards")
        pair = cards()
        self.play(FadeIn(pair, shift=UP * 0.22), run_time=0.61)
        self.at("a toy")
        self.play(focus(SEAT[3], 0.72, TEAL, 0.73))
        self.at("a cereal box")
        box = cereal_box()
        self.play(ReplacementTransform(world["barrier"], box), run_time=0.82)
        self.at("a cup")
        cup_prop = cup()
        self.play(ReplacementTransform(world["lamp"], cup_prop), run_time=0.54)
        self.at("and a block")
        cube = block(xy(-1.51, -0.53), size=0.91)
        self.play(FadeIn(cube, shift=UP * 0.22), run_time=0.67)
        self.at("Predict from one seat")
        question = note("?", 1.10, 1.98, RAY, 63)
        self.play(FadeIn(question, scale=0.8), run_time=0.51)
        self.play(focus(SEAT[1], 0.54, BLUE, 0.86))
        self.at("walk over and check")
        checker = eye_icon(ORIGIN)
        eye = checker.copy().move_to(SEAT[1])
        self.play(swap(question, eye, run_time=0.43))
        route = [SEAT[1], xy(6.85, -2.64), xy(6.85, 2.46), SEAT[3] + xy(1.48, 0)]
        self.play(walk(eye, checker, route, 0, 0, 2.04))
        self.at("The objects stay put")
        self.play(FadeOut(eye), run_time=0.38)
        self.play(focus(xy(0.0, -0.11), 1.38, GOLD, 1.91))
        self.at("A different seat")
        self.play(focus(SEAT[2], 0.54, TEAL, 1.56))
        self.at("which way you face")
        self.play(focus(SEAT[3], 0.75, TEAL, 1.24))
        self.finish()


class S12End(EndCard):
    LINE = "Where you sit changes what you can see and how it looks."
