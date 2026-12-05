"""Daylight, Clocks, and Daily Rhythms.

Palette from the series: yellow = daylight/active, green = plant/calm, deep
blue = darkness/sleepy, teal = circadian timing, white = window and wall
clock, amber = indoor light, red = Sun safety.
"""
from bp_parts import *
from bp_style import EndCard

NIGHT = "#264678"
NIGHT_EDGE = "#7299DD"
DAY_SKY = "#E6BD62"
ROOM = "#263445"
PAPER = "#344758"
PAPER_EDGE = "#98ADC2"
CHOICE = "#586C83"
AMBER = "#FFBC65"
SOIL = "#623D37"
POT = "#B37360"
LEAF_SHADE = "#4F964E"


def xy(x, y):
    return np.array([x, y, 0.0])


def panel(w, h, at, fill, edge=None, radius=0.14):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, fill_color=fill, fill_opacity=1,
        stroke_color=edge or fill, stroke_width=2.4 if edge else 0,
    ).move_to(at)


def label(words, x, y, color=TEXT, size=30):
    return T(words, size, color).move_to(xy(x, y))


def tag():
    return scope_tag(size=28, color=TEXT).shift(DOWN * 0.22)


def curve(points, color, width):
    return VMobject(color=color, stroke_width=width).set_points_smoothly(
        [xy(x, y) for x, y in points]
    )


def lock_badge(at, bright=False):
    ink = YELLOW if bright else WHITE
    shackle = Arc(radius=0.135, angle=PI, color=ink, stroke_width=4).shift(UP * 0.05)
    plate = panel(0.39, 0.29, DOWN * 0.08, ink, radius=0.065)
    keyhole = Dot(DOWN * 0.08, radius=0.036, color=BG)
    return VGroup(shackle, plate, keyhole).move_to(at)


def window_sky(phase, center, scale, sun=True):
    light = (1 + np.cos(PI * phase)) / 2
    sky = panel(5.86 * scale, 3.18 * scale, center,
                interpolate_color(ManimColor(NIGHT), ManimColor(DAY_SKY), light),
                radius=0.11 * scale)
    if not sun:
        return sky
    sun_pos = center + scale * xy(-1.87 + 0.35 * np.sin(PI * phase), -0.56 + 1.26 * light)
    disc = Dot(sun_pos, radius=0.39 * scale, color=YELLOW).set_opacity(light)
    return VGroup(sky, disc)


def window_frame(center, scale, bright_lock=False):
    frame = RoundedRectangle(
        width=5.95, height=3.27, corner_radius=0.12, stroke_color=WHITE, stroke_width=6,
    )
    mullions = VGroup(Line(UP * 1.60, DOWN * 1.60), Line(LEFT * 2.94, RIGHT * 2.94))
    mullions.set_stroke(WHITE, width=4)
    sill = panel(6.25, 0.16, DOWN * 1.69, WHITE, radius=0.055)
    latch = lock_badge(xy(0.18, -0.29), bright_lock)
    return VGroup(frame, mullions, sill, latch).scale(scale, about_point=ORIGIN).shift(center)


def clock_face(at, radius, turn=0, color=WHITE, fill=ROOM):
    """The reference film's tracker-driven clock hand, inside a readable dial."""
    rim = Circle(radius=radius, color=color, stroke_width=4, fill_color=fill,
                 fill_opacity=1).move_to(at)
    ticks = VGroup(*[
        Line(at + radius * 0.77 * v, at + radius * 0.92 * v,
             color=color, stroke_width=3) for v in (UP, DOWN, LEFT, RIGHT)
    ])
    hand = at + radius * 0.70 * xy(np.sin(TAU * turn), np.cos(TAU * turn))
    short = at + radius * 0.45 * xy(np.sin(TAU * turn / 12), np.cos(TAU * turn / 12))
    return VGroup(rim, ticks, Line(at, short, color=color, stroke_width=5),
                  Line(at, hand, color=color, stroke_width=4),
                  Dot(at, radius=0.05, color=color))


def plant(at, height, folded=0.5):
    stem = curve([(0, 0.05), (-0.09, 0.54), (0.01, 1.13), (0, 1.65)], GREEN, 8)
    leaves = VGroup()
    for side, y, length, angle in [
        (-1, 0.50, 0.95, 0.02), (1, 0.76, 0.98, 0.10),
        (-1, 1.03, 0.88, 0.16), (1, 1.30, 0.71, 0.24),
    ]:
        root = xy(0, y)
        lift = angle + 1.06 * folded
        axis = xy(side * np.cos(lift), np.sin(lift))
        across = xy(-axis[1], axis[0])
        tip = root + length * axis
        leaf = VMobject(stroke_color=GREEN, stroke_width=2.1,
                        fill_color=GREEN if side == -1 else LEAF_SHADE, fill_opacity=1)
        leaf.start_new_path(root)
        leaf.add_cubic_bezier_curve_to(root + 0.15 * axis + 0.23 * across,
                                      tip - 0.20 * axis + 0.20 * across, tip)
        leaf.add_cubic_bezier_curve_to(tip - 0.30 * axis - 0.20 * across,
                                      root + 0.10 * axis - 0.21 * across, root)
        leaves.add(leaf)
    pot = Polygon(xy(-0.64, 0.15), xy(0.64, 0.15), xy(0.48, -0.68), xy(-0.48, -0.68),
                  color=POT, fill_opacity=1, stroke_width=0)
    lip = panel(1.38, 0.20, xy(0, 0.12), POT, radius=0.07)
    soil = Ellipse(width=1.21, height=0.18, color=SOIL, stroke_width=0,
                   fill_opacity=1).move_to(xy(0, 0.205))
    return VGroup(pot, lip, soil, stem, leaves).scale(height / 2.68, about_point=ORIGIN).shift(at)


def child(at, scale=1.0, resting=0, yawn=0):
    """Same silhouette from active to calm to resting, facing the window."""
    color = interpolate_color(ManimColor(YELLOW), ManimColor(NIGHT_EDGE), resting)
    hip = xy(0.14, -0.39 - 0.35 * resting)
    neck = xy(-0.12 - 0.27 * resting, 0.53 - 0.42 * resting)
    head_at = neck + xy(-0.12, 0.36)
    legs = VGroup(
        curve([(hip[0], hip[1]), (-0.42 - 0.30 * resting, -0.94),
               (-0.79 + 0.10 * resting, -1.30)], color, 12),
        curve([(hip[0], hip[1]), (0.65 - 0.08 * resting, -0.79),
               (0.72 - 0.34 * resting, -1.32)], color, 12),
    )
    shirt = Ellipse(width=0.63, height=np.linalg.norm(neck - hip) + 0.28,
                    color=color, stroke_width=0, fill_opacity=1).rotate(
        angle_of_vector(neck - hip) - PI / 2
    ).move_to((hip + neck) / 2)
    arms = VGroup(
        curve([(neck[0], neck[1]), (-0.46 - 0.08 * resting, 0.14 - 0.42 * resting),
               (-0.83, 0.53 - 0.74 * resting + 0.46 * yawn)], color, 10),
        curve([(neck[0] + 0.14, neck[1]), (0.47, 0.31 - 0.71 * resting),
               (0.83 - 0.52 * resting, 0.04 - 0.56 * resting)], color, 10),
    )
    head = Circle(radius=0.36, color=color, stroke_width=0, fill_opacity=1).move_to(head_at)
    eye = Line(head_at + xy(-0.255, 0.065), head_at + xy(-0.15, 0.085 - 0.02 * yawn),
               color=BG, stroke_width=2.8)
    mouth = Ellipse(width=0.12, height=0.035 + 0.14 * yawn, color=BG,
                    fill_opacity=1, stroke_width=0).move_to(head_at + xy(-0.246, -0.103))
    return VGroup(legs, shirt, arms, head, eye, mouth).scale(scale, about_point=ORIGIN).shift(at)


def adult(at):
    silhouette = "#B6C8D9"
    head = Dot(xy(-0.12, 1.15), radius=0.35, color=silhouette)
    body = panel(0.83, 1.40, xy(0, 0.08), silhouette, radius=0.30)
    legs = VGroup(Line(xy(-0.23, -0.5), xy(-0.31, -1.55)),
                  Line(xy(0.24, -0.5), xy(0.30, -1.55))).set_stroke(silhouette, 13)
    arm = curve([(-0.24, 0.58), (-0.57, 0.05), (-0.79, -0.22)], silhouette, 10)
    return VGroup(legs, arm, body, head).shift(at)


def lamp(at, on=1):
    shade_color = interpolate_color(ManimColor(PAPER_EDGE), ManimColor(AMBER), on)
    pool = Ellipse(width=1.55, height=0.28, fill_color=AMBER,
                   fill_opacity=0.32 * on, stroke_width=0).shift(DOWN * 0.51)
    stand = VGroup(Line(DOWN * 0.47, UP * 0.20), Line(xy(-0.32, -0.49), xy(0.32, -0.49)))
    stand.set_stroke(WHITE, 4)
    shade = Polygon(xy(-0.29, 0.52), xy(0.29, 0.52), xy(0.56, 0.01), xy(-0.56, 0.01),
                    color=shade_color, fill_opacity=1, stroke_width=0)
    return VGroup(pool, stand, shade).shift(at)


TIMES = ("Morning", "Afternoon", "Evening", "Night")
CELL_X = (-2.98, -0.43, 2.12, 4.67)
ROW_Y = (0.39, -0.94, -2.27)
COMPACT_Y = (-1.74, -2.34, -2.94)


def strips(compact=False, colors=None):
    """Return the same four-by-three log in the room and in close-up."""
    rows = VGroup()
    for i, y in enumerate(COMPACT_Y if compact else ROW_Y):
        cells = VGroup()
        for j, x in enumerate(CELL_X):
            fill = colors[i][j] if colors else PAPER
            cells.add(panel(2.42, 0.44 if compact else 0.90, xy(x, y), fill, PAPER_EDGE))
        rows.add(cells)
    return rows


def strips_headers():
    days = VGroup(*[label(f"Day {i}", -5.27, y) for i, y in enumerate(ROW_Y, 1)])
    times = VGroup(*[label(name, x, 1.20) for name, x in zip(TIMES, CELL_X)])
    return days, times


WINDOW = xy(-3.24, 1.00)
WALL_CLOCK = xy(2.02, 2.08)
ROOM_PLANT = xy(-1.18, -0.25)
ROOM_CHILD = xy(3.26, 0.10)
ROOM_LAMP = xy(0.88, -0.43)


def room(phase, posture, time, yawn=None, folded=None, live=True):
    """Build the home at the same coordinates at every return from a close-up."""
    draw = always_redraw if live else lambda make: make()
    wall = panel(12.82, 4.66, xy(0, 0.70), ROOM, radius=0.24)
    sky = draw(lambda: window_sky(phase.get_value(), WINDOW, 1))
    frame = window_frame(WINDOW, 1)
    greenery = draw(lambda: plant(
        ROOM_PLANT, 1.72,
        folded.get_value() if folded is not None else (1 - np.cos(PI * phase.get_value())) / 2,
    ))
    person = draw(lambda: child(ROOM_CHILD, 0.98, posture.get_value(),
                                yawn.get_value() if yawn is not None else 0))
    clock = draw(lambda: clock_face(WALL_CLOCK, 0.72, time.get_value()))
    picture = VGroup(wall, sky, frame, greenery, clock, person)
    picture.frame, picture.plant, picture.child, picture.clock = frame, greenery, person, clock
    return picture


def angle_point(at, radius, turn):
    return at + radius * xy(np.sin(TAU * turn), np.cos(TAU * turn))


def ring(at, radius, turn=0, color=TEAL):
    rim = Circle(radius=radius, color=color, stroke_width=3.8).move_to(at)
    hand = Dot(angle_point(at, radius, turn), radius=0.09, color=color)
    return VGroup(rim, hand)


class S00Hook(SpokenScene):
    def construct(self):
        sky, posture, time, yawn = (ValueTracker(0) for _ in range(4))
        home = room(sky, posture, time, yawn)
        rows = strips(compact=True)
        self.add(home, rows, tag())
        self.at("lively mornings")
        self.play(time.animate.set_value(0.38), posture.animate.set_value(0.21),
                  run_time=1.4, rate_func=smooth)
        self.at("sleepy nights")
        self.play(sky.animate.set_value(1), posture.animate.set_value(1),
                  time.animate.set_value(0.81), run_time=2.1)
        self.at("outside a closed window")
        self.play(sky.animate.set_value(2), posture.animate.set_value(0.05),
                  time.animate.set_value(1.02), run_time=1.6)
        self.at("bright daylight turns")
        self.play(sky.animate.set_value(3), time.animate.set_value(1.76),
                  posture.animate.set_value(1), run_time=2.2)
        self.at("starts to yawn")
        self.play(yawn.animate.set_value(1), run_time=1.2, rate_func=there_and_back)
        self.at("three day log")
        for row in rows:
            self.play(row.animate.set_fill(PAPER_EDGE, opacity=1), run_time=0.32)
            self.play(row.animate.set_fill(PAPER, opacity=1), run_time=0.44)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Daylight, Clocks, and Daily Rhythms"
    LESSON = "The Day-and-Night Log"

    def construct(self):
        sky, posture, time = ValueTracker(3), ValueTracker(1), ValueTracker(1.76)
        home = room(sky, posture, time)
        title = T(self.TITLE, size=44, font=TITLE_FONT).move_to(xy(-0.25, 3.43))
        self.add(home, strips(compact=True), tag())
        self.play(FadeIn(title), time.animate.set_value(1.98),
                  sky.animate.set_value(3.24), run_time=0.55)
        self.play(time.animate.set_value(2.30), sky.animate.set_value(3.85),
                  run_time=1.45, rate_func=linear)


EARTH = xy(-2.67, 0.12)
EARTH_R = 2.14


def hemisphere(at, radius, left, color):
    arc = Arc(radius=radius, start_angle=PI / 2 if left else -PI / 2, angle=PI,
              arc_center=at, stroke_width=0, fill_color=color, fill_opacity=1)
    arc.close_path()
    return arc


def globe(turn):
    r = EARTH_R
    halves = VGroup(hemisphere(EARTH, r, True, DAY_SKY), hemisphere(EARTH, r, False, NIGHT))
    mesh = VGroup()
    for y in (-0.51, 0, 0.51):
        w = np.sqrt(1 - y * y) * r
        mesh.add(Line(EARTH + xy(-w, y * r), EARTH + xy(w, y * r)))
    for lon in range(6):
        theta = TAU * turn + lon * PI / 3
        if np.cos(theta) >= 0:
            points = [EARTH + r * xy(np.sin(phi) * np.sin(theta), np.cos(phi))
                      for phi in np.linspace(0, PI, 36)]
            mesh.add(VMobject().set_points_smoothly(points))
    mesh.set_stroke(WHITE, 1.5, opacity=0.40)
    position = EARTH + r * xy(0.94 * np.sin(TAU * turn), -0.31)
    spot = Dot(position, radius=0.125, color=WHITE,
               stroke_color=BG, stroke_width=2).set_opacity(float(np.cos(TAU * turn) >= 0))
    rim = Circle(radius=r, color=WHITE, stroke_width=3).move_to(EARTH)
    return VGroup(halves, mesh, spot, rim)


class S02EarthAndCircadian(SpokenScene):
    def construct(self):
        earth_turn, cycle = ValueTracker(-0.23), ValueTracker(0)
        mark = tag()
        sky = window_sky(3.85, WINDOW, 1)
        frame = window_frame(WINDOW, 1)
        window = VGroup(sky, frame)
        home = room(ValueTracker(3.85), ValueTracker(1), ValueTracker(2.30), live=False)
        furnishings = VGroup(home.plant, home.clock, home.child, strips(compact=True))
        world = always_redraw(lambda: globe(earth_turn.get_value()))
        ring_earth = always_redraw(lambda: ring(EARTH, 2.43, earth_turn.get_value()))
        sun = Dot(xy(-5.87, 0.12), radius=0.41, color=YELLOW)
        hours = label("about 24 hours", -2.67, -2.82, TEAL)
        self.add(home[0], window, furnishings, mark)
        self.at("outside that window")
        # The closed pane fills our view before the cut outside.
        self.play(window.animate.scale(1.26).move_to(xy(-0.48, 0.15)),
                  FadeOut(home[0], furnishings), run_time=1.15)
        self.play(FadeOut(window), FadeIn(world), run_time=0.48)
        self.at("earth spins once")
        self.play(FadeIn(ring_earth), earth_turn.animate.set_value(0.35),
                  run_time=1.55, rate_func=linear)
        self.at("24 hours")
        self.play(FadeIn(hours, run_time=0.44),
                  earth_turn.animate(run_time=1.6, rate_func=linear).set_value(0.77))
        self.at("most places face")
        self.play(FadeIn(sun), earth_turn.animate.set_value(0.99),
                  run_time=1.6, rate_func=linear)
        self.at("face away at night")
        self.play(earth_turn.animate.set_value(1.34), run_time=1.55, rate_func=linear)

        child_at, plant_at = xy(1.37, 0.08), xy(4.51, -0.16)
        demonstrators = always_redraw(lambda: VGroup(
            child(child_at, 0.76, (1 - np.cos(TAU * cycle.get_value())) / 2),
            plant(plant_at, 2.02, (1 - np.cos(TAU * cycle.get_value())) / 2),
        ))
        rhythms = always_redraw(lambda: VGroup(
            ring(xy(1.37, 0.0), 1.22, cycle.get_value()),
            ring(xy(4.51, 0.12), 1.21, cycle.get_value()),
        ))
        description = label("daily body and\nbehavior cycle", 3.0, -1.94, TEAL)
        term = label("circadian rhythm", 3.0, -1.94, TEAL, 34)
        self.at("most living things")
        self.play(FadeIn(demonstrators), run_time=0.64)
        self.play(FadeIn(rhythms), cycle.animate.set_value(0.23), run_time=0.8)
        self.at("daily cycles of body")
        self.play(FadeIn(description), cycle.animate.set_value(0.85),
                  run_time=2.9, rate_func=linear)
        self.at("these are circadian")
        self.play(swap(description, term), cycle.animate.set_value(1.13), run_time=1.0)
        circa = label("circa = about", 3.0, -2.66)
        diem = label("diem = day", 3.0, -2.66)
        self.at("circa means about")
        self.play(FadeIn(circa), cycle.animate.set_value(1.30), run_time=0.55)
        self.at("deme means day")
        self.play(swap(circa, diem), cycle.animate.set_value(1.70), run_time=1.09)
        self.finish()


EYE = xy(0.67, 0.92)
BRAIN = xy(3.55, 1.12)
EYE_WINDOW = xy(-3.72, 0.46)


def head_profile():
    profile = VMobject(color=PAPER_EDGE, stroke_width=3, fill_color=ROOM, fill_opacity=1)
    profile.start_new_path(xy(1.65, -2.44))
    profile.add_cubic_bezier_curve_to(xy(1.51, -1.86), xy(1.67, -1.26), xy(1.15, -1.15))
    profile.add_cubic_bezier_curve_to(xy(0.46, -1.19), xy(0.30, -1.04), xy(0.35, -0.49))
    profile.add_line_to(xy(-0.22, -0.37))
    profile.add_cubic_bezier_curve_to(xy(-0.47, -0.23), xy(-0.05, 0.10), xy(0.11, 0.54))
    profile.add_cubic_bezier_curve_to(xy(0.31, 0.86), xy(-0.18, 1.36), xy(0.60, 2.30))
    profile.add_cubic_bezier_curve_to(xy(1.82, 3.50), xy(5.23, 3.23), xy(5.55, 0.93))
    profile.add_cubic_bezier_curve_to(xy(5.75, -0.55), xy(4.69, -0.94), xy(4.49, -1.51))
    profile.add_line_to(xy(4.49, -2.44))
    profile.close_path()
    eye = Ellipse(width=0.73, height=0.39, color=WHITE, fill_color=BG, fill_opacity=1,
                  stroke_width=2.5).move_to(EYE)
    return VGroup(profile, eye, Dot(EYE + LEFT * 0.19, radius=0.11, color=WHITE))


class S03EyeToBrain(SpokenScene):
    def construct(self):
        sky, body, day = ValueTracker(0.18), ValueTracker(0.7), ValueTracker(0)
        outside = always_redraw(lambda: window_sky(sky.get_value(), EYE_WINDOW, 0.71))
        inside = always_redraw(lambda: clock_face(BRAIN, 0.94, body.get_value(), TEAL, BG))
        daylight_cycle = always_redraw(lambda: ring(xy(-3.73, -1.95), 0.69, day.get_value(), YELLOW))
        head = head_profile()
        clock_label = label("near 24 hours", 3.55, -0.52, TEAL)
        beam = Polygon(xy(-1.62, 0.45), xy(-1.62, 1.39), EYE + LEFT * 0.23,
                       fill_color=YELLOW, fill_opacity=0.52, stroke_width=0)
        self.add(outside, window_frame(EYE_WINDOW, 0.71), head, inside, tag())
        self.at("inner clock keeps")
        self.play(body.animate.set_value(1.29), FadeIn(clock_label), run_time=2.30, rate_func=linear)
        self.at("even without outside light")
        self.play(sky.animate.set_value(1), body.animate.set_value(1.93), run_time=2.55, rate_func=linear)
        self.at("daily light and darkness")
        self.play(FadeOut(clock_label), FadeIn(daylight_cycle), run_time=0.50)
        self.play(sky.animate.set_value(1.58), body.animate.set_value(2.28), day.animate.set_value(0.33),
                  run_time=0.9, rate_func=linear)
        self.play(GrowFromEdge(beam, LEFT), sky.animate.set_value(2),
                  body.animate.set_value(2.65), day.animate.set_value(0.65),
                  run_time=0.75, rate_func=linear)
        self.play(FadeOut(beam), sky.animate.set_value(3), body.animate.set_value(3.04), day.animate.set_value(1.04),
                  run_time=1.88, rate_func=linear)
        self.at("in humans and other mammals")
        self.play(sky.animate.set_value(4), day.animate.set_value(1.56),
                  body.animate.set_value(3.43), run_time=1.80, rate_func=linear)
        self.at("light sensing eye cells")
        light = Arrow(xy(-1.51, 0.92), EYE + LEFT * 0.34, buff=0, color=YELLOW,
                      stroke_width=6, max_tip_length_to_length_ratio=0.12)
        eye_label = label("light-sensing\neye cells", 1.56, -0.08)
        self.play(GrowFromEdge(beam, LEFT), GrowArrow(light),
                  body.animate.set_value(3.58), run_time=0.53)
        self.play(FadeIn(eye_label), run_time=0.38)
        self.at("send signals about light")
        route = Line(EYE + RIGHT * 0.40, BRAIN + LEFT * 1.0 + DOWN * 0.15,
                     color=TEAL, stroke_width=3)
        signal = Dot(route.get_start(), radius=0.18, color=YELLOW)
        brain_label = label("central brain clock", 3.45, -2.85, TEAL)
        self.play(Create(route), run_time=0.40)
        self.add(signal)
        self.play(MoveAlongPath(signal, route), FadeOut(beam), body.animate.set_value(3.84),
                  day.animate.set_value(1.87), run_time=1.35, rate_func=linear)
        self.at("central brain clock")
        glow = Circle(radius=0.99, color=TEAL, stroke_width=5,
                      fill_color=TEAL, fill_opacity=0.30).move_to(BRAIN).set_z_index(1)
        self.play(FadeOut(signal), FadeIn(brain_label), GrowFromCenter(glow),
                  body.animate.set_value(4.12), day.animate.set_value(2.12), run_time=1.14)
        self.finish()


def room_rhythms(turn):
    return VGroup(ring(xy(-1.27, 0.21), 0.81, turn),
                  ring(xy(3.25, 0.10), 1.43, turn))


class S04GuidingIdea(SpokenScene):
    def construct(self):
        sky, posture, time, leaf = ValueTracker(0), ValueTracker(0), ValueTracker(2.30), ValueTracker(0)
        home = room(sky, posture, time, folded=leaf)
        cycles = always_redraw(lambda: room_rhythms(time.get_value()))
        idea = label("Daily patterns across living things", -0.5, 3.42, TEXT, 34)
        self.add(home, strips(compact=True), tag())
        self.at("rhythm reaches far")
        self.play(FadeIn(cycles), time.animate.set_value(2.62), run_time=1.6)
        self.at("where day and night repeat")
        self.play(FadeIn(idea, run_time=0.42),
                  sky.animate(run_time=3.65, rate_func=linear).set_value(1.0),
                  time.animate(run_time=3.65, rate_func=linear).set_value(3.20),
                  leaf.animate(run_time=3.65, rate_func=linear).set_value(0.9))
        self.at("many animals cycle")
        self.play(FadeOut(idea), sky.animate.set_value(2), posture.animate.set_value(0.14),
                  leaf.animate.set_value(0),
                  time.animate.set_value(3.66), run_time=1.7)
        self.at("activity and rest")
        self.play(sky.animate.set_value(3), posture.animate.set_value(1), leaf.animate.set_value(0.96),
                  time.animate.set_value(4.15), run_time=2.07)
        self.at("on the windowsill")
        self.play(sky.animate.set_value(3.7), leaf.animate.set_value(0.8), run_time=1.4)
        self.at("plants open leaves")
        self.play(sky.animate.set_value(4), leaf.animate.set_value(0),
                  time.animate.set_value(4.52), run_time=1.75)
        self.at("fold them at night")
        self.play(sky.animate.set_value(5), leaf.animate.set_value(0.96),
                  time.animate.set_value(4.88), run_time=1.43)
        self.finish()


PREDICT_PLANT = xy(-3.04, -1.22)
PREDICT_HEIGHT = 5.02
COVER_CENTER = xy(-3.04, 0.03)
PREDICT_QUESTION = "Steady darkness: stop or cycle?"
PREDICT_OPTIONS = ("Stops right away", "Cycles near 24 h")


def darkness_cover():
    return panel(5.73, 5.54, COVER_CENTER, "#162644", NIGHT_EDGE, radius=0.24)


def darkness_label():
    return label("steady darkness", -3.04, -3.13, TEXT)


def prediction():
    question = question_card(PREDICT_QUESTION, PREDICT_OPTIONS, y=3.38, size=35,
                             chip_size=30, chips_at=xy(3.42, 0.22), color=TEXT)
    question.question.move_to(xy(-0.23, 3.38))
    markers = VGroup()
    for option, y in zip(question.chips, (0.85, -0.41)):
        option.move_to(xy(3.43, y))
        option[0].stretch_to_fit_width(4.46).stretch_to_fit_height(0.98).move_to(option[1])
        option[0].set_fill(CHOICE, opacity=1)
        markers.add(Circle(radius=0.19, color=TEXT, stroke_width=3).move_to(xy(0.77, y)))
    return question, markers


class S05Predict(SpokenScene):
    def construct(self):
        sky, posture, time, fold = ValueTracker(5), ValueTracker(1), ValueTracker(4.88), ValueTracker(0.96)
        home = room(sky, posture, time, folded=fold, live=False)
        mark = tag()
        rows = strips(compact=True)
        leaves = home.plant
        question, markers = prediction()
        second_box = question.chips[1][0]
        second_box.set_fill("#333F4F", opacity=1)
        cover = darkness_cover()
        shade = darkness_label()
        self.add(home, rows, mark)
        self.at("notice one surprise")
        home.remove(leaves)
        self.add(leaves)
        self.play(FadeOut(home, rows), Transform(leaves, plant(PREDICT_PLANT, PREDICT_HEIGHT, 0.5)),
                  run_time=2.6)
        self.at("imagine that plant")
        cover.set_z_index(-1, family=True)
        self.play(GrowFromEdge(cover, UP), run_time=2.12)
        self.at("no daylight cue")
        self.play(FadeIn(shade), run_time=0.57)
        self.at("will its leaves stop")
        self.play(FadeIn(question.question), run_time=0.63)
        self.play(FadeIn(question.chips[0]), Create(markers[0]), run_time=0.63)
        self.at("can some species")
        self.play(FadeIn(question.chips[1]), run_time=0.62)
        self.at("roughly 24 hour cycle")
        self.play(Create(markers[1]), run_time=0.76, rate_func=linear)
        self.at("cycle", lead=-1.07)
        self.play(second_box.animate.set_fill(CHOICE, opacity=1), run_time=0.35, rate_func=linear)
        self.finish()


class S06PredictPause(PredictPause):
    """The script's silent clip holds the previous question without a timer."""

    def construct(self):
        question, markers = prediction()
        self.add(darkness_cover(), plant(PREDICT_PLANT, PREDICT_HEIGHT), darkness_label(),
                 question, markers, tag())
        self.wait(self.narration_s)


class S07Reveal(SpokenScene):
    def construct(self):
        fold, turn = ValueTracker(0.5), ValueTracker(0)
        leaves = always_redraw(lambda: plant(PREDICT_PLANT, PREDICT_HEIGHT, fold.get_value()))
        cover, shade = darkness_cover(), darkness_label()
        question, markers = prediction()
        mark = tag()
        self.add(cover, leaves, shade, question, markers, mark)
        self.at("some keep cycling")
        answer_box, answer_text = question.chips[1]
        self.play(markers[1].animate.set_fill(GREEN, opacity=1).set_stroke(GREEN),
                  answer_box.animate.set_fill(GREEN, opacity=1).set_stroke(GREEN),
                  answer_text.animate.set_color(BG),
                  fold.animate.set_value(0.32), run_time=0.30, rate_func=linear)
        self.play(fold.animate.set_value(0.10), run_time=0.45)
        self.play(fold.animate.set_value(0), run_time=1.45)
        self.at("plants have no brains")
        self.play(FadeOut(question, markers), run_time=0.56)
        clock = always_redraw(lambda: ring(xy(3.50, 0.47), 1.40, turn.get_value()))
        hours = label("about 24 hours", 3.50, -1.48, TEAL)
        self.at("yet many keep")
        self.play(FadeIn(clock), run_time=0.44)
        self.play(FadeIn(hours), turn.animate.set_value(0.42), fold.animate.set_value(0.94),
                  run_time=2.20, rate_func=linear)
        self.at("in some species")
        self.play(fold.animate.set_value(0), turn.animate.set_value(1),
                  run_time=2.68, rate_func=linear)
        self.at("folding even in")
        self.play(fold.animate.set_value(0.95), turn.animate.set_value(1.48),
                  run_time=2.10, rate_func=linear)
        self.at("now look for another")
        home = room(ValueTracker(0), ValueTracker(0.05), ValueTracker(0.26),
                    folded=ValueTracker(0), live=False)
        target = home.plant
        home.remove(target)
        leaves.clear_updaters()
        self.play(FadeOut(shade, clock, hours), run_time=0.36)
        self.play(ShrinkToCenter(cover), run_time=0.52)
        leaves.set_z_index(1, family=True)
        self.play(Transform(leaves, target), FadeIn(home), run_time=1.35)
        rows = strips(compact=True)
        self.at("three day log")
        self.play(LaggedStart(*(FadeIn(row, shift=UP * 0.12) for row in rows),
                              lag_ratio=0.24), run_time=1.25)
        self.finish()


def cloud(at):
    lobes = VGroup(Dot(at + xy(-0.32, -0.04), radius=0.24, color=TEXT),
                   Dot(at + xy(-0.04, 0.08), radius=0.32, color=TEXT),
                   Dot(at + xy(0.27, -0.04), radius=0.24, color=TEXT))
    return VGroup(lobes, panel(1.00, 0.27, at + DOWN * 0.10, TEXT, radius=0.12))


class S08SafeCheckIns(SpokenScene):
    def construct(self):
        sky, posture, time, yawn, indoor = (ValueTracker(v) for v in (0, 0.05, 0.26, 0, 0))
        home = room(sky, posture, time, yawn, folded=ValueTracker(0))
        companion = adult(xy(5.32, 0.30))
        lamp_light = always_redraw(lambda: lamp(ROOM_LAMP, indoor.get_value()))
        self.add(home, strips(compact=True), tag())
        self.at("morning afternoon and evening")
        self.play(time.animate.set_value(0.63), sky.animate.set_value(0.76),
                  posture.animate.set_value(0.55), run_time=2.58, rate_func=linear)
        self.at("stand beside your child")
        self.play(FadeIn(companion, shift=LEFT * 0.38), sky.animate.set_value(0.15),
                  posture.animate.set_value(0.10), run_time=1.25)
        locked = lock_badge(WINDOW + xy(0.18, -0.29), bright=True)
        self.at("closed locked window")
        self.play(Transform(home.frame[-1], locked), run_time=0.67)
        patch = cloud(xy(-2.37, 1.87))
        gaze = DashedVMobject(Line(xy(2.80, 1.06), xy(-1.75, 1.74)), num_dashes=14)
        gaze.set_stroke(WHITE, 3.2)
        tip = Polygon(xy(-1.90, 1.77), xy(-1.67, 1.82), xy(-1.70, 1.64),
                      color=WHITE, fill_opacity=1, stroke_width=0)
        no_sun = Circle(radius=0.65, color=RED, stroke_width=6,
                        fill_color=RED, fill_opacity=0.35).move_to(xy(-4.95, 1.68))
        slash = Line(no_sun.get_center() + xy(-0.39, 0.39),
                     no_sun.get_center() + xy(0.39, -0.39), color=RED, stroke_width=5)
        warning = label("avoid Sun", -4.88, 3.40, TEXT)
        self.at("check sky or cloud")
        self.play(FadeIn(patch), run_time=0.53)
        self.play(Create(gaze), FadeIn(tip), run_time=0.61)
        self.at("away from the sun")
        self.play(Create(no_sun), Create(slash), run_time=0.67)
        self.play(FadeIn(warning), run_time=0.28)
        self.at("never straight at it")
        self.play(no_sun.animate.set_fill(RED, opacity=0.64), run_time=1.14)
        self.at("log clock time")
        time_note = label("clock time", 3.14, 3.42)
        self.play(FadeOut(warning, no_sun, slash, gaze, tip), FadeIn(time_note),
                  time.animate.set_value(0.94), run_time=0.61)
        self.at("skylight")
        sky_note = label("sky light", -3.27, 3.42)
        self.play(swap(time_note, sky_note), sky.animate.set_value(0.42), run_time=0.54)
        self.at("indoor light")
        self.add(lamp_light)
        inside_note = label("indoor light", 0.56, 3.42, AMBER)
        self.play(FadeOut(patch), swap(sky_note, inside_note),
                  indoor.animate.set_value(1), run_time=0.93)
        self.at("add body clues")
        clues = label("body clues: seen/heard", 2.77, 3.42)
        self.play(swap(inside_note, clues), posture.animate.set_value(0.04), run_time=0.74)
        self.play(posture.animate.set_value(0.39), run_time=0.55)
        self.at("like yawning")
        self.play(posture.animate.set_value(0.95), yawn.animate.set_value(1),
                  run_time=1.05)
        self.play(yawn.animate.set_value(0), run_time=0.70)
        self.finish()


def swatch(words, color, x, edge=None):
    patch = panel(2.34, 0.55, xy(x, 2.95), color, edge)
    text = label(words, x, 2.23, TEXT)
    return VGroup(patch, text)


def column_outline(index):
    outline = RoundedRectangle(width=2.48, height=3.66, corner_radius=0.16,
                               color=TEAL, stroke_width=4)
    return outline.move_to(xy(CELL_X[index], np.mean(ROW_Y)))


class S09StackStrips(SpokenScene):
    def construct(self):
        home = room(ValueTracker(0.42), ValueTracker(0.95), ValueTracker(0.94),
                    folded=ValueTracker(0), live=False)
        home.frame[-1].become(lock_badge(WINDOW + xy(0.18, -0.29), bright=True))
        observations = VGroup(adult(xy(5.32, 0.30)), lamp(ROOM_LAMP),
                              label("body clues: seen/heard", 2.77, 3.42))
        compact, large = strips(compact=True), strips()
        days, times = strips_headers()
        self.add(home, observations, compact, tag())
        self.at("each day color four blocks")
        self.play(FadeOut(observations), run_time=0.25)
        self.play(FadeOut(home, compact[1], compact[2]), Transform(compact[0], large[0]),
                  run_time=1.45)
        self.play(FadeIn(days[0]), run_time=0.52)
        for index, phrase in enumerate(("morning", "afternoon", "evening", "night")):
            self.at(phrase)
            self.play(FadeIn(times[index], shift=UP * 0.08),
                      compact[0][index].animate.set_stroke(TEAL, width=3.5),
                      run_time=0.32)
        key = (
            swatch("wide-awake, active", YELLOW, -3.88),
            swatch("calm, steady", GREEN, 0),
            swatch("dark, sleepy", NIGHT, 3.88, NIGHT_EDGE),
        )
        for i, (phrase, color) in enumerate((("yellow shows wide awake", YELLOW),
                                              ("green shows calm", GREEN),
                                              ("dark blue shows", NIGHT))):
            self.at(phrase)
            key[i][0].set_fill(PAPER, opacity=1)
            self.play(GrowFromEdge(key[i][0], LEFT),
                      compact[0][i].animate.set_stroke(PAPER_EDGE, width=2.4),
                      run_time=0.47)
            self.play(key[i][0].animate.set_fill(color, opacity=1), run_time=0.57)
            self.play(FadeIn(key[i][1]), run_time=0.46)
        self.at("stack the three strips")
        self.play(FadeOut(VGroup(*key)), compact[0][3].animate.set_stroke(PAPER_EDGE, width=2.4),
                  run_time=0.43)
        self.play(FadeIn(large[1], shift=RIGHT * 0.57), FadeIn(days[1]),
                  run_time=0.70)
        self.play(FadeIn(large[2], shift=RIGHT * 0.57), FadeIn(days[2]), run_time=0.72)
        self.at("compare colors straight down")
        guide = column_outline(0)
        tracer = Dot(xy(CELL_X[0], ROW_Y[0]), radius=0.10, color=TEAL)
        self.play(Create(guide), run_time=0.59)
        self.play(FadeIn(tracer), run_time=0.20)
        self.play(tracer.animate.move_to(xy(CELL_X[0], ROW_Y[2])), run_time=1.30, rate_func=linear)
        self.play(FadeOut(tracer), run_time=0.22)
        self.finish()


def bowl(at):
    base = Arc(radius=0.43, start_angle=PI, angle=PI, color=TEXT,
               stroke_width=3, fill_color=PAPER_EDGE, fill_opacity=1).move_arc_center_to(at)
    base.close_path()
    return VGroup(base, Ellipse(width=0.86, height=0.20, color=TEXT, fill_color="#705C4F",
                                fill_opacity=1, stroke_width=2.5).move_to(at))


# Illustrative bands use the lesson's color key. The variation makes the schematic
# a comparison of time blocks without inventing measured times.
EXAMPLE_COLORS = (
    (YELLOW, GREEN, NIGHT, NIGHT),
    (YELLOW, YELLOW, NIGHT, NIGHT),
    (YELLOW, GREEN, NIGHT, NIGHT),
)


class S10WhatLogShows(SpokenScene):
    def construct(self):
        rows = strips()
        days, times = strips_headers()
        guide = column_outline(0)
        heading = label("What can shape patterns", -0.28, 3.44, TEXT, 33)
        xs = (-4.02, -1.31, 1.40, 4.11)
        icon_y = 2.68
        turn, schedule = ValueTracker(0), ValueTracker(0.18)
        inner = always_redraw(lambda: ring(xy(xs[0], icon_y), 0.37, turn.get_value()))
        sunlight = Dot(xy(xs[1], icon_y), radius=0.29, color=YELLOW)
        meals = bowl(xy(xs[2], icon_y + 0.14))
        routine = always_redraw(lambda: clock_face(xy(xs[3], icon_y), 0.37, schedule.get_value()))
        captions = [label(words, x, 1.98, color) for words, x, color in zip(
            ("inner rhythm", "light", "meals", "routines"), xs, (TEAL, YELLOW, TEXT, TEXT)
        )]
        icons = (inner, sunlight, meals, routine)
        self.add(rows, days, times, guide, tag())
        self.at("keep one limit")
        self.play(FadeOut(guide), FadeIn(heading), run_time=0.82)
        self.at("repeating bands")
        similar_days = (EXAMPLE_COLORS[0],) * 3
        self.play(LaggedStart(*[
            AnimationGroup(*(cell.animate.set_fill(color, 1) for cell, color in zip(row, colors)))
            for row, colors in zip(rows, similar_days)
        ], lag_ratio=0.36), run_time=1.29)
        for icon, note, phrase in zip(icons, captions, (
            "inner circadian rhythm", "working with light", "meals", "daily routines"
        )):
            self.at(phrase)
            self.play(FadeIn(icon), run_time=0.30)
            self.play(FadeIn(note), run_time=0.36)
        self.play(turn.animate.set_value(0.61), schedule.animate.set_value(0.51),
                  run_time=0.83, rate_func=linear)
        self.at("a home log cannot separate")
        bracket = VGroup(Line(xy(xs[0], 1.65), xy(xs[-1], 1.65)),
                         Line(xy(xs[0], 1.65), xy(xs[0], 1.77)),
                         Line(xy(xs[-1], 1.65), xy(xs[-1], 1.77))).set_stroke(TEAL, 3)
        self.play(Create(bracket), run_time=1.12)
        column = column_outline(2)
        self.play(Create(column), run_time=0.92)
        self.at("because routines vary")
        self.play(schedule.animate.set_value(1.03),
                  rows[1][1].animate.set_fill(EXAMPLE_COLORS[1][1], opacity=1),
                  run_time=1.55, rate_func=linear)
        self.at("explores everyday timing")
        takeaway = caption("everyday timing, not health", size=31, y=-3.19)
        self.play(FadeOut(bracket, heading), FadeIn(takeaway), run_time=0.66)
        self.play(column.animate.move_to(column_outline(3)), run_time=1.03)
        self.at("setting bedtimes or checking health")
        self.play(FadeOut(column), LaggedStart(*(FadeOut(m) for m in (*icons, *captions)),
                                              lag_ratio=0.10), run_time=1.81)
        self.finish()


class S11Handoff(SpokenScene):
    def construct(self):
        phase, posture, time, lit = (ValueTracker(v) for v in (0.28, 0.45, 0.24, 0))
        home = room(phase, posture, time)
        light = always_redraw(lambda: lamp(ROOM_LAMP, lit.get_value()))
        old = strips(colors=EXAMPLE_COLORS)
        days, times = strips_headers()
        takeaway = caption("everyday timing, not health", size=31, y=-3.19)
        mark = tag()
        self.add(old, days, times, takeaway, mark)
        self.at("before logging")
        blank = strips(compact=True)
        self.play(FadeOut(days, times, takeaway), run_time=0.31)
        self.play(Transform(old, blank), run_time=0.60)
        old.set_z_index(1, family=True)
        self.play(FadeIn(home), run_time=0.70)
        question = boxed_label("wake times?", color=TEXT, size=29).move_to(xy(4.55, 2.05))
        self.at("wake times")
        self.play(time.animate.set_value(0.64), FadeIn(question), run_time=0.89)
        quiet = boxed_label("quiet days?", color=TEXT, size=29).move_to(xy(5.05, 0.85))
        self.at("quiet days")
        self.play(swap(question, quiet), posture.animate.set_value(0.67), run_time=0.70)
        evening = boxed_label("evening lamps?", color=AMBER, size=26, pad=0.08).move_to(xy(-1.73, -1.18))
        self.at("evening lamps")
        self.add(light)
        self.play(swap(quiet, evening), lit.animate.set_value(1),
                  phase.animate.set_value(1), run_time=1.55)
        cycles = always_redraw(lambda: room_rhythms(time.get_value()))
        self.at("earth's spin brings")
        self.play(FadeOut(evening, light), phase.animate.set_value(2),
                  time.animate.set_value(1.25), run_time=1.87, rate_func=linear)
        self.at("most living things")
        self.play(FadeIn(cycles), phase.animate.set_value(3), posture.animate.set_value(0.95),
                  time.animate.set_value(1.95), run_time=2.68, rate_func=linear)
        self.at("three days at the window")
        self.play(FadeOut(cycles), run_time=0.37)
        for row in old:
            self.play(row.animate.set_fill(PAPER_EDGE, opacity=1), run_time=0.37)
            self.play(row.animate.set_fill(PAPER, opacity=1), run_time=0.47)
        self.finish()


class S12End(EndCard):
    LINE = "Where day and night repeat, most living things follow daily patterns."
