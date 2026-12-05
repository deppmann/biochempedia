"""Pulse and Gap: How Neurons Signal.

Colour map: GREY body and cell outlines, GOLD excitation and electrical
signals, RED inhibition, WHITE myelin, TEAL chemical messengers, BLUE
receptors and PURPLE glia and clearance machinery.
"""

from bp_parts import *
from bp_style import EndCard

PURPLE = "#A888E0"
CELL = "#354250"
BODY_FILL = "#465363"
INNER = "#435464"
PAUSE_SECONDS = 4.5
QUESTION = "Pulse height: taller or same?"
QUESTION_STYLE = {"y": 3.23, "size": 38, "max_w": 11.4, "left": -3.75}


def point(x, y):
    return np.array([x, y, 0.0])


def path(coords, color=GREY, width=4, fill=None):
    """Smooth anatomical contour or route through scene-space landmarks."""
    shape = VMobject(stroke_color=color, stroke_width=width)
    shape.set_points_smoothly([point(x, y) for x, y in coords])
    if fill:
        shape.set_fill(fill, opacity=1)
    shape.set_cap_style(CapStyleType.ROUND)
    return shape


def tube(coords, width, color=GREY, fill=CELL):
    # Two coincident strokes give the process a visible boundary.
    return VGroup(path(coords, color, width), path(coords, fill, width - 4))


def label(text, x, y, color=TEXT, size=32):
    return T(text, size=size, color=color).move_to(point(x, y)).set_z_index(5)


def schematic():
    return scope_tag(size=28, color=TEXT).shift(LEFT * 0.16 + UP * 0.06).set_z_index(5)


def packet(route, scene, seconds, color=GOLD, radius=0.15):
    """A finite traveling highlight that stops at the end of its route."""
    light = VGroup(
        Dot(route.get_start(), radius=radius + 0.43, color=color).set_opacity(0.30),
        Dot(route.get_start(), radius=radius + 0.23, color=color).set_opacity(0.62),
        Dot(route.get_start(), radius=radius + 0.06, color=color),
    ).set_z_index(4)
    scene.add(light)
    scene.play(MoveAlongPath(light, route, rate_func=linear), run_time=seconds)
    scene.remove(light)


def desk_world():
    torso = path([(-6.27, -3.12), (-6.21, 0.01), (-5.76, 0.92), (-4.72, 1.33),
                  (-4.02, 1.36), (-3.68, 0.62), (-4.01, -0.81), (-3.30, -3.12),
                  (-4.64, -3.26), (-6.27, -3.12)], fill=BODY_FILL)
    head = path([(-4.93, 0.87), (-5.25, 1.67), (-5.00, 2.61), (-4.15, 2.96),
                 (-3.30, 2.70), (-3.03, 2.13), (-2.76, 1.75), (-3.05, 1.58),
                 (-3.13, 1.13), (-3.82, 1.01), (-4.03, 0.60), (-4.93, 0.87)],
                fill=BODY_FILL)
    eye = Dot(point(-3.34, 2.13), radius=0.085, color=TEXT)
    desk = Polygon(point(-1.15, -0.98), point(2.61, -0.98), point(2.44, -1.38),
                   point(1.98, -1.38), point(1.98, -3.22), point(1.42, -3.22),
                   point(1.42, -1.38), point(-1.15, -1.38), color=GREY,
                   stroke_width=3, fill_color=CELL, fill_opacity=1)
    return VGroup(desk, torso, head, eye)


def arm(reaching=False, closed=False):
    if reaching:
        coords = [(-4.58, 0.39), (-3.14, 0.05), (-1.85, 0.49), (-0.43, 0.70),
                  (0.76, 0.43), (1.99, -0.06), (2.81, -0.87)]
    else:
        coords = [(-4.58, 0.39), (-3.91, -0.47), (-3.20, -1.38),
                  (-2.03, -1.21), (-1.23, -0.69)]
    wrist = np.array([*coords[-1], 0])
    hand = Ellipse(width=0.62, height=0.39, color=GREY, stroke_width=3,
                   fill_color=BODY_FILL, fill_opacity=1).rotate(-0.2).move_to(wrist)
    fingers = VGroup()
    for offset in (0.13, -0.04):
        tip = wrist + point(0.37 if closed else 0.54, offset - (0.15 if closed else 0))
        fingers.add(Line(wrist + point(0.14, offset), tip, color=GREY, stroke_width=5))
    return VGroup(tube(coords, 27, fill=BODY_FILL), hand, fingers)


def notebook():
    cover = RoundedRectangle(width=1.38, height=0.91, corner_radius=0.08,
                             color=TEXT, stroke_width=3, fill_color="#626777", fill_opacity=1)
    seam = Line(point(-0.48, -0.43), point(-0.48, 0.43), color=TEXT, stroke_width=3)
    edges = Line(point(-0.35, -0.31), point(0.53, -0.31), color=TEXT, stroke_width=2)
    return VGroup(cover, seam, edges).rotate(0.14).move_to(point(2.31, -0.44))


def eye_route():
    return path([(-3.35, 2.12), (-3.85, 2.46), (-4.36, 2.00), (-4.32, 1.23),
                 (-4.25, 0.62), (-3.10, 0.06), (-1.80, 0.50), (-0.40, 0.70),
                 (0.75, 0.43), (1.99, -0.06), (3.02, -0.87)], GOLD, 15)


def synapse():
    """Close view of the same left-to-right junction, used across four scenes."""
    sender = path([(-6.36, -0.79), (-5.19, -0.87), (-4.70, -1.73),
                   (-3.49, -2.64), (-2.04, -2.35), (-1.22, -1.21), (-1.10, 0.02),
                   (-1.22, 1.18), (-1.92, 2.26), (-3.59, 2.57), (-4.77, 1.55),
                   (-5.22, 0.77), (-6.36, 0.75), (-6.42, 0.0), (-6.36, -0.79)],
                  fill=CELL)
    receiver = path([(6.35, 1.90), (5.66, 2.39), (4.50, 2.50), (3.67, 2.00),
                     (2.45, 1.93), (1.46, 1.38), (1.15, 0.36), (1.18, -0.70),
                     (1.64, -1.69), (2.68, -2.19), (3.83, -1.97), (4.79, -2.39),
                     (5.87, -2.23), (6.34, -1.70), (6.35, 1.90)], fill=CELL)
    left_interior = path([(-5.58, 0.34), (-4.92, 0.35), (-4.35, 1.38), (-3.50, 1.95),
                          (-2.45, 1.72), (-1.77, 0.75), (-1.79, -0.77), (-2.46, -1.82),
                          (-3.55, -1.99), (-4.45, -1.31), (-4.93, -0.40), (-5.58, -0.38),
                          (-5.58, 0.34)], width=0, fill=INNER)
    right_interior = path([(5.82, 1.32), (4.97, 1.83), (3.83, 1.44), (2.86, 1.30),
                           (1.95, 0.82), (1.78, -0.27), (2.14, -1.21), (3.18, -1.49),
                           (4.00, -1.45), (5.25, -1.75), (5.82, -1.26), (5.82, 1.32)],
                          width=0, fill=INNER)
    return VGroup(sender, receiver, left_interior, right_interior)


def neuron_parts():
    dendrites = VGroup(
        tube([(-3.98, 0.37), (-4.86, 1.19), (-5.38, 2.12), (-5.70, 2.61)], 19),
        tube([(-5.34, 2.07), (-6.18, 2.28), (-6.44, 2.71)], 9),
        tube([(-4.94, 1.31), (-5.62, 1.12), (-6.36, 1.55)], 13),
        tube([(-4.18, -0.06), (-5.05, 0.16), (-6.31, 0.32)], 15),
        tube([(-4.01, -0.45), (-4.85, -1.15), (-5.40, -2.14), (-5.83, -2.63)], 19),
        tube([(-5.35, -2.02), (-6.04, -2.05), (-6.43, -2.47)], 9),
        tube([(-4.91, -1.27), (-5.74, -1.03), (-6.36, -1.34)], 13),
    )
    soma = path([(-4.44, 0.03), (-4.19, 1.13), (-3.22, 1.57), (-2.28, 1.24),
                 (-1.59, 0.50), (-0.97, 0.21), (-0.95, -0.20), (-1.79, -0.54),
                 (-2.55, -1.47), (-3.53, -1.50), (-4.29, -0.94), (-4.44, 0.03)],
                fill=INNER)
    axon = tube([(-1.17, 0), (0.62, 0), (2.48, 0), (4.25, 0)], 22)
    tips = VGroup(
        tube([(3.70, 0), (4.28, 0.1), (4.65, 0.97), (5.13, 1.35)], 18),
        tube([(4.04, 0), (4.67, 0.03), (5.19, 0.03)], 15),
        tube([(3.80, 0), (4.25, -0.16), (4.70, -1.02), (5.17, -1.40)], 18),
        *[Dot(point(5.11, y), radius=0.19, fill_color=INNER, color=GREY, stroke_width=3)
          for y in (1.35, 0.03, -1.40)],
    )
    next_cell = VGroup(
        tube([(6.45, 0), (5.97, 0.02), (5.71, 0.26)], 17),
        tube([(6.40, 0.05), (6.16, 1.15), (5.74, 1.49)], 15),
        tube([(6.40, -0.05), (6.18, -1.07), (5.74, -1.53)], 15),
    )
    return dendrites, soma, axon, tips, next_cell


def neuron():
    dendrites, soma, axon, tips, next_cell = neuron_parts()
    return VGroup(dendrites, axon, soma, tips, next_cell)


def glial_cell(x, y):
    return path([(x - 0.66, y), (x - 0.40, y + 0.33), (x - 0.03, y + 0.47),
                 (x + 0.38, y + 0.38), (x + 0.67, y + 0.14), (x + 0.59, y - 0.18),
                 (x + 0.03, y - 0.46), (x - 0.42, y - 0.34), (x - 0.66, y)],
                PURPLE, 4, "#473B61")


def close_neuron():
    """The soma and axon entrance used in the threshold and prediction beats."""
    dendrites = VGroup(
        tube([(-3.60, 1.13), (-4.75, 1.56), (-5.33, 2.13), (-6.47, 2.49)], 22),
        tube([(-4.73, 1.54), (-5.52, 1.32), (-6.47, 1.50)], 14),
        tube([(-3.75, 0.07), (-5.02, 0.46), (-6.47, 0.22)], 24),
        tube([(-3.68, -0.78), (-4.57, -1.31), (-5.38, -2.35), (-6.44, -2.59)], 22),
        tube([(-4.79, -1.57), (-5.56, -1.42), (-6.42, -1.76)], 14),
    )
    soma = path([(-4.43, -0.22), (-4.04, 1.43), (-2.75, 2.45), (-0.99, 2.34),
                 (0.12, 1.64), (1.00, 1.12), (2.08, 0.78), (2.12, -0.78),
                 (0.32, -1.36), (-0.76, -2.32), (-2.45, -2.61), (-3.92, -1.85),
                 (-4.43, -0.22)], fill=INNER)
    axon = VGroup(
        RoundedRectangle(width=5.25, height=1.54, corner_radius=0.62, color=GREY,
                         stroke_width=4, fill_color=CELL, fill_opacity=1).move_to(point(3.72, 0)),
        path([(1.34, -0.01), (3.22, -0.01), (4.73, -0.01), (6.11, -0.01)], color=GREY, width=2),
    )
    return VGroup(dendrites, axon, soma)


def threshold():
    edge = DashedLine(point(-3.43, 0.37), point(-0.42, 0.37), color=TEXT,
                      stroke_width=3, dash_length=0.16).set_z_index(2)
    return VGroup(edge, label("threshold", -2.14, 1.82))


def input_bar(x, height):
    return Rectangle(width=1.00, height=height, stroke_width=0,
                     fill_color=GOLD, fill_opacity=0.95
                     ).move_to(point(x, -1.68 + height / 2))


def live_input(x, tracker):
    return always_redraw(lambda: input_bar(x, tracker.get_value()))


def output_lanes(fill=CELL):
    """Two like-for-like schematic views of the same axon entrance."""
    return VGroup(*[RoundedRectangle(width=5.27, height=1.60, corner_radius=0.48,
                                    color=GREY, stroke_width=3, fill_color=fill, fill_opacity=1
                                    ).move_to(point(3.53, y)) for y in (1.11, -1.11)]).set_z_index(-1)


def prediction_base(fill="#52687B"):
    picture = close_neuron()
    picture.remove(picture[1])
    return VGroup(output_lanes(fill), picture, threshold())


def pulse_marker(x, y):
    """A schematic magnitude marker, with no voltage or time axis."""
    return RoundedRectangle(width=0.79, height=1.15, corner_radius=0.27,
                            stroke_width=0, fill_color=GOLD, fill_opacity=1
                            ).move_to(point(x, y))


def uncertain_pulses():
    outlines = VGroup()
    for y in (1.11, -1.11):
        outline = DashedVMobject(RoundedRectangle(width=1.37, height=1.15, corner_radius=0.32,
                                                   color=TEXT, stroke_width=5).move_to(point(3.37, y)),
                                  num_dashes=12, dashed_ratio=0.63)
        outlines.add(outline, label("?", 3.37, y, TEXT, 42))
    return outlines


def predicted_world(fill="#52687B"):
    return VGroup(prediction_base(fill), input_bar(-2.82, 2.28), input_bar(-1.40, 3.10),
                  uncertain_pulses(), schematic())


def sleeves():
    return VGroup(*[RoundedRectangle(width=1.09, height=0.93, corner_radius=0.25,
                                    color=WHITE, stroke_width=2, fill_color=WHITE, fill_opacity=0.96
                                    ).move_to(point(x, 0)) for x in (-0.22, 1.10, 2.42, 3.69)])


def receptor(x=1.31, y=0):
    return path([(x - 0.18, y + 0.27), (x + 0.10, y + 0.21), (x + 0.23, y),
                 (x + 0.10, y - 0.21), (x - 0.18, y - 0.27)], BLUE, 9)


def messengers(coords):
    return VGroup(*[Dot(point(x, y), radius=0.20, color=TEAL) for x, y in coords])


GAP_DOTS = [(-0.65, 0.42), (-0.36, -0.27), (-0.10, 0.76), (0.21, -0.56), (0.47, 0.12)]


class S00Hook(SpokenScene):
    def construct(self):
        room, limb, book = desk_world(), arm(), notebook()
        tag = schematic()
        self.add(room, limb, book, tag)
        self.at("how does a fast")
        start = path([(-3.35, 2.12), (-3.85, 2.46), (-4.36, 2.00), (-4.32, 1.23),
                      (-4.25, 0.62), (-3.74, -0.68), (-2.93, -1.34), (-1.23, -0.69)], GOLD, 14)
        self.play(Create(start), run_time=1.22)
        self.at("cross empty space")
        junction = synapse()
        self.play(FadeOut(VGroup(room, limb, book, start), scale=1.04),
                  FadeIn(junction, scale=0.82), run_time=0.55)
        packet(path([(-5.83, 0), (-3.75, 0.17), (-2.41, 0.07), (-1.40, 0.02)]),
               self, 1.22)
        self.at("a notebook slips", lead=0.40)
        self.play(FadeOut(junction, scale=0.91), FadeIn(VGroup(room, limb, book)), run_time=0.46)
        self.play(book.animate.shift(RIGHT * 0.71 + DOWN * 0.44).rotate(-0.33), run_time=1.55)
        self.at("your hand snaps")
        self.play(Transform(limb, arm(reaching=True)),
                  book.animate.shift(DOWN * 1.01 + RIGHT * 0.12).rotate(-0.36), run_time=1.16)
        self.at("fraction of a second")
        self.play(book.animate.shift(DOWN * 0.18 + RIGHT * 0.10).rotate(-0.14), run_time=1.05)
        self.at("signals race")
        route = eye_route()
        self.play(Create(route), run_time=1.60, rate_func=linear)
        packet(route, self, 0.90)
        self.at("yet most nerve")
        self.play(FadeOut(VGroup(room, limb, book, route), scale=1.03),
                  FadeIn(junction, scale=0.82), run_time=0.60)
        packet(path([(-5.74, 0.04), (-3.81, 0.13), (-2.45, 0.08), (-1.40, 0.02)]),
               self, 1.43)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Neurons, Synapses and Brain Organization"
    TITLE = "Pulse and Gap: How Neurons Signal"

    def construct(self):
        self.add(synapse(), schematic())
        title = T(self.TITLE, size=45, font=TITLE_FONT).move_to(point(-0.12, 3.24))
        self.play(FadeIn(title), run_time=0.32)
        self.wait(1.41)
        self.play(FadeOut(title), run_time=0.27)


class S02NeuronParts(SpokenScene):
    def construct(self):
        junction = synapse()
        dendrites, soma, axon, tips, next_cell = neuron_parts()
        world = VGroup(dendrites, axon, soma, tips, next_cell)
        self.add(junction, schematic())
        self.at("that relay runs")
        self.play(FadeOut(junction, scale=0.79), FadeIn(world, scale=0.95), run_time=0.87)
        self.at("that receive process")
        incoming = path([(-6.27, 0.32), (-4.80, 0.17), (-3.93, 0.02)], GOLD, 18)
        processing = soma.copy().set_fill("#79633B", opacity=1).set_stroke(GOLD, 5)
        outgoing = path([(-1.12, 0.0), (2.49, 0.0), (4.16, 0.0), (5.14, 0.03)], GOLD, 18)
        self.play(Create(incoming), run_time=0.76)
        self.at("process and send")
        self.play(FadeIn(processing), FadeOut(incoming), run_time=0.53)
        self.play(Create(outgoing), run_time=1.02)
        self.play(FadeOut(VGroup(processing, outgoing)), run_time=0.69)
        self.at("nearby glial cells", lead=0.72)
        glia = VGroup(glial_cell(-1.52, -2.07), glial_cell(1.33, 1.33).scale(1.23))
        self.play(FadeIn(glia), run_time=0.61)
        glia_label = label("glial cells", 3.42, 1.34, PURPLE)
        self.play(FadeIn(glia_label), run_time=0.42)
        self.at("on a typical")
        self.play(FadeOut(VGroup(glia, glia_label)), run_time=0.62)
        self.at("branching arms", lead=0.53)
        inputs = VGroup(
            path([(-6.30, 1.52), (-5.62, 1.15), (-4.88, 1.24), (-4.04, 0.40)], GOLD, 12),
            path([(-6.30, -1.34), (-5.74, -1.04), (-4.94, -1.20), (-4.04, -0.46)], GOLD, 12),
        )
        self.play(LaggedStart(*[Create(track, rate_func=linear) for track in inputs], lag_ratio=0.34),
                  run_time=1.17)
        self.at("called dendrites")
        part = label("dendrites", -4.38, 2.95)
        self.play(FadeIn(part), run_time=0.45)
        self.at("gather incoming messages")
        packet(inputs[0], self, 1.25)
        self.play(*[FadeOut(track) for track in inputs], run_time=0.70)
        self.at("the cell body", lead=0.51)
        center = soma.copy().set_fill(GOLD, opacity=0.46).set_stroke(GOLD, 5)
        self.play(FadeIn(center), run_time=0.50)
        next_label = label("cell body", -2.81, -2.00)
        self.play(swap(part, next_label, run_time=0.52))
        self.at("adds them up")
        packet(path([(-4.07, 0.37), (-3.57, 0.18), (-3.12, 0.0)]), self, 1.06)
        self.at("a long fiber")
        axon_line = Line(point(-1.36, 0), point(3.83, 0), color=GOLD, stroke_width=15)
        self.play(FadeOut(center), Create(axon_line, rate_func=linear), run_time=1.04)
        self.at("called an axon")
        axon_label = label("axon", 0.92, 0.64)
        self.play(swap(next_label, axon_label, run_time=0.58))
        self.at("carries signals")
        self.play(FadeOut(axon_line), run_time=0.39)
        packet(path([(-1.08, 0), (1.40, 0), (3.78, 0), (5.13, 0.03)]), self, 1.08)
        self.at("tips called axon")
        tip_label = label("axon terminals", 4.62, 2.09)
        self.play(swap(axon_label, tip_label, run_time=0.53))
        self.finish()


class S03SumThreshold(SpokenScene):
    def construct(self):
        wide, world = neuron(), close_neuron()
        self.add(wide, schematic())
        self.at("incoming messages")
        self.play(FadeOut(wide, scale=1.03), FadeIn(world, scale=0.80), run_time=0.76)
        up = path([(-6.36, 2.44), (-5.33, 2.13), (-4.75, 1.56), (-3.67, 1.16)], GOLD, 11)
        down = path([(-6.36, -2.57), (-5.38, -2.35), (-4.57, -1.31), (-3.78, -0.83)], RED, 11)
        self.at("pull in opposite")
        self.play(Create(up), Create(down), run_time=1.42)
        level = ValueTracker(0.67)
        bar = live_input(-2.14, level)
        self.add(bar)
        self.at("go signals nudge")
        go = label("go", -5.42, 2.86, GOLD)
        self.play(FadeIn(go), run_time=0.35)
        self.play(level.animate.set_value(1.11), run_time=0.62)
        self.play(level.animate.set_value(1.84), run_time=1.12)
        self.at("stop signals hold")
        stop = label("stop", -5.51, -2.96, RED)
        self.play(swap(go, stop, run_time=0.50), FadeOut(up))
        self.play(level.animate.set_value(0.70), run_time=1.28)
        self.at("the cell body adds")
        soma = world[2]
        self.play(FadeOut(VGroup(down, stop)), level.animate.set_value(1.28),
                  soma.animate.set_fill("#596A7C"), run_time=1.26)
        self.at("competing inputs together")
        self.play(level.animate.set_value(1.84), soma.animate.set_fill(INNER), run_time=1.22)
        limit = threshold()
        self.at("the total crosses", lead=0.58)
        self.play(Create(limit[0]), run_time=0.73)
        self.play(level.animate.set_value(2.01), run_time=0.91)
        self.at("point called threshold", lead=0.10)
        self.play(FadeIn(limit[1]), run_time=0.49)
        self.at("the neuron fire")
        self.play(level.animate.set_value(2.28), run_time=0.55)
        packet(path([(0.18, 0.08), (1.52, 0.02), (3.40, 0), (5.55, 0)]), self, 0.73)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        old = close_neuron()
        old_bar = input_bar(-2.14, 2.28)
        self.add(old, old_bar, threshold(), schematic())
        self.at("now compare two")
        self.play(FadeOut(old[1]), run_time=0.39)
        lanes = output_lanes()
        self.play(FadeIn(lanes), old_bar.animate.move_to(input_bar(-2.82, 2.28)), run_time=1.02)
        second_level = ValueTracker(0.68)
        second = live_input(-1.40, second_level)
        self.play(FadeIn(second), run_time=0.45)
        self.at("one barely crosses")
        self.play(old_bar.animate.set_fill(YELLOW, opacity=1), run_time=0.76)
        self.play(old_bar.animate.set_fill(GOLD, opacity=0.95), run_time=1.00)
        self.at("the other crosses")
        self.play(second_level.animate.set_value(3.10), run_time=2.23)
        self.at("will the pulse")
        unknown = uncertain_pulses()
        self.play(FadeIn(unknown[:2]), lanes[0].animate.set_fill("#52687B"), run_time=1.24)
        self.at("taller for the stronger")
        self.play(FadeIn(question_card(QUESTION, **QUESTION_STYLE)), run_time=1.28)
        self.at("or the same height", lead=0)
        self.play(FadeIn(unknown[2:]), run_time=0.64)
        self.play(lanes[1].animate.set_fill("#52687B"), run_time=1.14, rate_func=linear)
        self.finish()


class S05PredictPause(NarratedScene):
    def construct(self):
        # Use the question card without the PredictPause countdown: the whole
        # frame holds still for the supplied thinking beat.
        self.add(predicted_world(), question_card(QUESTION, **QUESTION_STYLE))
        self.wait(PAUSE_SECONDS)


class S06RevealAp(SpokenScene):
    def construct(self):
        world = predicted_world("#6E5835")
        question = question_card(QUESTION, **QUESTION_STYLE)
        answer = label("Same height", -0.40, 3.23, GOLD, 38)
        self.add(*world, question)
        self.at("the same height")
        self.play(swap(question, answer, run_time=0.80), FadeOut(world[3]))
        pulses = VGroup(*[pulse_marker(1.34, y) for y in (1.11, -1.11)]).set_z_index(3)
        self.at("crossing threshold", lead=0.42)
        self.play(FadeIn(pulses), run_time=0.40)
        self.play(pulses.animate.shift(RIGHT * 2.37), run_time=0.95, rate_func=linear)
        self.at("action potential")
        name = label("action potential", 3.38, 2.30, GOLD)
        self.play(FadeIn(name), run_time=0.46)
        self.at("an all or none electrical")
        self.play(pulses.animate.shift(RIGHT * 1.72), run_time=1.77, rate_func=linear)
        self.at("flipping a light switch", lead=0.48)
        housing = RoundedRectangle(width=2.19, height=0.83, corner_radius=0.39,
                                   stroke_color=GREY, fill_color=CELL, fill_opacity=1
                                   ).move_to(point(1.76, -2.70))
        knob = Dot(point(1.15, -2.70), radius=0.31, color=GREY)
        on = label("ON", 3.49, -2.70, GOLD)
        self.play(FadeIn(VGroup(housing, knob)), FadeOut(VGroup(answer, name, pulses)), run_time=0.45)
        self.at("completely on")
        self.play(knob.animate.shift(RIGHT * 1.23).set_color(GOLD), FadeIn(on), run_time=0.77)
        self.at("ions charged particles")
        membrane = RoundedRectangle(width=12.10, height=2.91, corner_radius=1.14,
                                     color=GREY, stroke_width=5, fill_color=INNER, fill_opacity=1)
        lumen = RoundedRectangle(width=11.40, height=1.92, corner_radius=0.76,
                                  stroke_width=0, fill_color=CELL, fill_opacity=1)
        detail = VGroup(membrane, lumen)
        self.play(FadeOut(VGroup(housing, knob, on, *world[:3], world[4])),
                  FadeIn(detail, scale=0.90), run_time=0.71)
        sodium = label("sodium", -2.03, 3.00)
        potassium = label("potassium", 1.88, -3.00)
        inside = Arrow(point(-2.03, 2.39), point(-2.03, 0.44), buff=0, color=TEXT,
                       stroke_width=13, max_tip_length_to_length_ratio=0.22)
        outside = Arrow(point(1.88, -0.42), point(1.88, -2.39), buff=0, color=TEXT,
                        stroke_width=13, max_tip_length_to_length_ratio=0.22)
        incoming_ions = VGroup(*(Dot(point(x, y), radius=0.18, color=TEXT)
                                 for x, y in [(-2.32, 2.13), (-1.76, 2.08), (-2.02, 2.36)]))
        outgoing_ions = VGroup(*(Dot(point(x, y), radius=0.18, color=TEXT)
                                 for x, y in [(1.55, -0.43), (2.20, -0.37), (1.87, -0.63)]))
        self.at("of sodium", lead=0.46)
        self.play(FadeIn(incoming_ions), GrowArrow(inside), run_time=0.46)
        self.play(FadeIn(sodium), run_time=0.30)
        self.at("and potassium", lead=0.33)
        self.play(FadeIn(outgoing_ions), GrowArrow(outside), run_time=0.37)
        self.play(FadeIn(potassium), run_time=0.32)
        self.at("cross the axon's")
        self.play(incoming_ions.animate.shift(DOWN * 1.78),
                  membrane.animate.set_fill("#637487"), run_time=1.18)
        self.play(outgoing_ions.animate.shift(DOWN * 1.66),
                  membrane.animate.set_fill(INNER), run_time=1.19)
        self.at("their movement keeps")
        self.play(FadeOut(VGroup(incoming_ions, outgoing_ions, inside, outside, sodium, potassium)),
                  run_time=0.36)
        pulse = pulse_marker(-5.01, 0)
        self.add(pulse)
        self.play(pulse.animate.shift(RIGHT * 10.03), run_time=1.62, rate_func=linear)
        self.play(FadeOut(VGroup(pulse, detail)), FadeIn(neuron(), scale=0.96), run_time=0.56)
        self.finish()


class S07Myelin(SpokenScene):
    def construct(self):
        world = neuron()
        person = VGroup(desk_world()[1:], arm(reaching=True))
        self.add(world, schematic())
        self.at("your arm is long")
        self.play(FadeOut(world, scale=0.84), FadeIn(person, scale=1.035), run_time=0.85)
        axon_in_arm = path([(-4.23, 1.04), (-4.34, 0.46), (-3.10, 0.07), (-1.80, 0.49),
                            (-0.42, 0.68), (0.75, 0.43), (1.99, -0.06), (3.02, -0.87)], TEXT, 14)
        self.at("one nerve fiber")
        self.play(Create(axon_in_arm, rate_func=linear), run_time=2.24)
        self.at("from neck to fingertips")
        packet(axon_in_arm, self, 1.26, color=TEXT, radius=0.11)
        self.at("many axons wear", lead=0.87)
        self.play(FadeOut(VGroup(person, axon_in_arm), scale=1.05), FadeIn(world, scale=0.85),
                  run_time=0.53)
        coat = sleeves()
        self.play(LaggedStart(*[GrowFromCenter(piece) for piece in coat], lag_ratio=0.41),
                  run_time=0.80)
        self.at("wear myelin")
        name = label("myelin", 1.73, 0.91, WHITE)
        self.play(FadeIn(name), run_time=0.59)
        self.at("fatty insulating coat")
        self.play(LaggedStart(*[Indicate(piece, color=GREY, scale_factor=1.05)
                               for piece in coat], lag_ratio=0.28), run_time=1.68)
        self.at("that insulation speeds")
        self.play(FadeOut(name), run_time=0.36)
        fast_route = path([(-1.76, 0), (-0.65, 0), (0.42, 0), (1.76, 0), (3.06, 0),
                           (4.30, 0), (5.11, 0.03)], GOLD, 24).set_z_index(4)
        self.play(Create(fast_route, rate_func=linear), run_time=0.92)
        self.play(FadeOut(fast_route), run_time=0.46)
        self.at("commands reach your hand")
        branch_route = path([(-1.39, 0), (0.61, 0), (2.51, 0), (4.25, 0.11), (4.65, 0.97),
                             (5.11, 1.35)], GOLD, 24).set_z_index(4)
        self.play(Create(branch_route, rate_func=linear), run_time=1.25)
        self.play(FadeOut(branch_route), run_time=0.49)
        self.finish()


class S08SynapseRelease(SpokenScene):
    def construct(self):
        wide = VGroup(neuron(), sleeves())
        close = synapse()
        self.add(wide, schematic())
        self.at("at most junctions")
        packet(path([(-0.22, 0), (2.14, 0), (4.24, 0.12), (4.67, 0.98), (5.11, 1.35)]),
               self, 1.38, radius=0.17)
        self.at("neurons turn an")
        self.play(FadeOut(wide, scale=1.035), FadeIn(close, scale=0.78), run_time=0.72)
        packet(Line(point(-5.99, 0.03), point(-1.38, 0.03)), self, 1.17, radius=0.19)
        self.at("a chemical message")
        example = messengers([(-0.80, 0.11), (-0.70, -0.42), (-0.68, 0.68)])
        self.play(FadeIn(example), run_time=0.39)
        self.play(example.animate.shift(RIGHT * 1.34), run_time=1.77, rate_func=linear)
        self.at("that microscopic gap")
        bracket = VGroup(Line(point(-1.08, 1.99), point(1.06, 1.99), color=TEXT, stroke_width=7),
                         *[Line(point(x, 1.80), point(x, 2.17), color=TEXT, stroke_width=7)
                           for x in (-1.08, 1.06)])
        self.play(FadeOut(example), Create(bracket), run_time=1.47)
        self.at("is a synapse")
        gap_label = place_label(T("synapse", 34, TEXT), bracket, dirs=(UP,), buff=0.26).set_z_index(5)
        self.play(FadeIn(gap_label), run_time=0.55)
        self.at("when the pulse hits")
        self.play(FadeOut(VGroup(bracket, gap_label)), run_time=0.35)
        packet(Line(point(-5.87, 0), point(-1.39, 0.0)), self, 1.69, radius=0.19)
        self.at("tiny sacs", lead=0.55)
        sacs = VGroup(*[Circle(radius=0.33, color=TEXT, stroke_width=5,
                                fill_color=TEAL, fill_opacity=0.44).move_to(point(x, y))
                        for x, y in [(-2.50, 0.63), (-2.40, 0), (-2.52, -0.67)]])
        self.play(FadeIn(sacs), run_time=0.53)
        self.play(sacs.animate.shift(RIGHT * 1.04), run_time=0.74)
        self.at("release chemical messengers")
        opened = VGroup(*[Arc(start_angle=0.53, angle=TAU - 1.06, radius=0.32,
                              color=TEXT, stroke_width=5).move_arc_center_to(sac.get_center())
                          for sac in sacs])
        dots = messengers([(-1.52, 0.63), (-1.47, 0.05), (-1.46, -0.10), (-1.55, -0.60), (-1.53, 0.75)])
        self.play(Transform(sacs, opened), FadeIn(dots), run_time=0.55)
        self.play(*[dot.animate.move_to(point(x, y)) for dot, (x, y) in zip(dots, GAP_DOTS)],
                  run_time=0.72)
        self.at("called neurotransmitters")
        self.play(FadeIn(label("neurotransmitters", 0, 2.91, TEAL)), FadeOut(sacs), run_time=0.66)
        self.finish()


class S09Receptors(SpokenScene):
    def construct(self):
        close = synapse()
        dots = messengers(GAP_DOTS)
        name = label("neurotransmitters", 0, 2.91, TEAL)
        dock = receptor()
        self.add(close, dots, name, schematic())
        self.at("a chemical message")
        self.play(FadeOut(name), FadeIn(dock), run_time=0.55)
        bound = dots[-1]
        dock_target = point(1.24, 0)
        self.play(bound.animate.move_to(dock_target),
                  *[dot.animate.shift(RIGHT * 0.30) for dot in dots[:-1]], run_time=1.20)
        neutral = Ellipse(width=3.50, height=2.42, color=GREY, stroke_width=3,
                          fill_color="#596D7F", fill_opacity=1).move_to(point(3.69, 0))
        self.play(GrowFromCenter(neutral), run_time=1.40)
        self.at("think back to the go")
        go = label("go", 3.06, 0.04, GOLD, 36)
        stop = label("stop", 4.32, 0.04, RED, 36)
        self.play(FadeIn(go), neutral.animate.set_fill("#526170"), run_time=0.62)
        self.at("and stop signals")
        self.play(FadeIn(stop), neutral.animate.set_fill(INNER), run_time=0.68)
        self.at("some messages make")
        self.play(FadeOut(VGroup(go, stop, neutral)), bound.animate.move_to(point(0.45, 0.12)),
                  run_time=0.50)
        self.play(bound.animate.move_to(dock_target), run_time=0.62)
        gold_effect = Ellipse(width=3.50, height=2.42, stroke_color=GOLD, stroke_width=4,
                              fill_color="#876321", fill_opacity=1).move_to(point(3.69, 0))
        self.play(GrowFromCenter(gold_effect), run_time=0.53)
        go = label("go", 3.69, 0.02, TEXT, 37)
        self.play(FadeIn(go), run_time=0.50)
        self.at("likely to fire")
        self.play(gold_effect.animate.set_fill("#AD7F25"), run_time=0.75)
        self.at("others hold", lead=0.71)
        self.play(FadeOut(VGroup(gold_effect, go)), bound.animate.move_to(point(0.45, 0.12)),
                  run_time=0.43)
        self.play(bound.animate.move_to(dock_target), run_time=0.41)
        red_effect = Ellipse(width=3.50, height=2.42, stroke_color=RED, stroke_width=4,
                             fill_color="#8F423E", fill_opacity=1).move_to(point(3.69, 0))
        self.play(FadeIn(red_effect), FadeIn(label("stop", 3.69, 0.02, TEXT, 37)), run_time=0.58)
        self.finish()


class S10Clearance(SpokenScene):
    def construct(self):
        close, dock = synapse(), receptor()
        dots = messengers(GAP_DOTS)
        self.add(close, dock, dots, schematic())
        self.at("the chemical handoff")
        self.play(dots.animate.shift(UP * 0.40), run_time=2.51, rate_func=linear)
        self.at("each neurotransmitter clears")
        self.play(*[dot.animate.shift(point(dx, dy)) for dot, (dx, dy) in
                    zip(dots, [(-0.13, 0.35), (-0.25, -0.15), (0.36, 0.17), (0.11, -0.12), (0.24, 0.19)])],
                  run_time=2.16, rate_func=linear)
        self.at("its own mix of three")
        routes = label("Three clearance routes", 0, 2.98)
        self.play(FadeIn(routes), run_time=0.53)
        self.at("molecules drift away")
        self.play(FadeOut(routes), run_time=0.38)
        diffusion = label("diffusion", 2.56, 3.00, TEAL)
        self.play(FadeIn(diffusion),
                  *[FadeOut(dot, shift=point(dx, dy)) for dot, (dx, dy) in
                    zip(dots, [(-0.18, 1.55), (-0.33, 1.66), (0.48, 1.37), (-0.45, 1.21), (0.26, 1.57)])],
                  run_time=1.45, rate_func=linear)
        self.at("or enzymes act")
        block = RoundedRectangle(width=1.16, height=1.40, corner_radius=0.15,
                                 color=PURPLE, fill_color="#473B61", fill_opacity=1).move_to(point(0, 0.44))
        enzyme = label("enzyme", 0, 2.89, PURPLE)
        arriving = messengers([(-0.75, 0.90), (0.68, 0.45), (-0.67, -0.09)])
        self.play(FadeOut(diffusion), run_time=0.24)
        self.play(FadeIn(VGroup(block, enzyme, arriving)), run_time=0.53)
        self.play(*[dot.animate.move_to(point(x, y)) for dot, (x, y) in
                    zip(arriving, [(-0.57, 0.82), (0.57, 0.46), (-0.57, 0.08)])], run_time=0.74)
        self.at("break them down")
        fragments = VGroup(*[Square(side_length=0.18, stroke_width=0, fill_color=TEAL, fill_opacity=0.62
                                    ).rotate(0.43).move_to(point(x, y))
                             for x, y in [(-0.77, 0.89), (-0.88, 0.54), (0.80, 0.60),
                                          (0.75, 0.27), (-0.77, -0.15), (-0.51, -0.44)]]).set_z_index(3)
        self.play(FadeOut(arriving), FadeIn(fragments), run_time=0.42)
        self.wait(0.50)
        self.play(FadeOut(VGroup(fragments, block, enzyme)), run_time=0.66)
        self.at("reuptake pumps")
        glia = glial_cell(0.51, -2.54).scale(1.43).set_z_index(1)
        pump_a = receptor(-1.12, -0.04).rotate(PI).set_color(PURPLE)
        pump_b = receptor(0.44, -2.03).rotate(-PI / 2).set_color(PURPLE).set_z_index(2)
        reuptake = label("reuptake", 0, 2.89, PURPLE)
        dots = messengers([(-0.33, 0.10), (0.30, -0.67), (0.59, -1.06)]).set_z_index(3)
        self.play(FadeIn(VGroup(pump_a, reuptake, dots)), run_time=0.56)
        self.at("pull molecules into")
        self.play(MoveAlongPath(dots[0], path([(-0.33, 0.1), (-1.10, -0.04), (-1.78, -0.12)])),
                  pump_a.animate.set_stroke(width=15),
                  run_time=1.39, rate_func=linear)
        self.at("or nearby glial")
        self.play(FadeIn(VGroup(glia, pump_b)), run_time=0.53)
        self.play(*[dot.animate.move_to(point(x, y)) for dot, (x, y) in
                    zip(dots[1:], [(0.36, -2.54), (0.59, -2.68)])], run_time=0.88)
        self.wait(0.60)
        self.play(FadeOut(VGroup(dots, glia, pump_a, pump_b, reuptake, dock)), run_time=0.41)
        self.finish()


class S11ReturnHandoff(SpokenScene):
    def construct(self):
        close, wide = synapse(), neuron()
        room, limb, book = desk_world(), arm(), notebook()
        # The signal runs over the arm tube, and the fingers reach over the cover.
        limb.set_z_index(4)
        limb[0].set_z_index(1)
        book.set_z_index(3)
        tag = schematic()
        self.add(close, tag)
        self.at("back at your desk")
        self.play(FadeOut(close, scale=0.80), FadeIn(wide, scale=1.035), run_time=0.91)
        self.play(FadeOut(wide, scale=0.82), FadeIn(VGroup(room, limb, book), scale=1.03), run_time=0.61)
        self.at("electrical pulses travel")
        self.play(book.animate.shift(RIGHT * 0.53 + DOWN * 0.14).rotate(-0.27), run_time=0.62)
        route_a = path([(-3.35, 2.12), (-3.85, 2.46), (-4.36, 2.00), (-4.32, 1.23)], GOLD, 15)
        self.play(Create(route_a), run_time=1.45, rate_func=linear)
        self.at("chemical messages cross")
        transfer = messengers([(-4.30, 1.20), (-4.34, 1.23), (-4.24, 1.24)])
        self.play(FadeIn(transfer), run_time=0.35)
        self.play(transfer.animate.shift(DOWN * 0.28), run_time=0.85, rate_func=linear)
        self.play(FadeOut(transfer), book.animate.shift(DOWN * 0.30).rotate(-0.18), run_time=1.03)
        self.at("that rapid chain")
        shoulder_signal = path([(-4.28, 0.94), (-4.43, 0.65), (-4.58, 0.39)], GOLD, 15)
        route_b = limb[0][1].copy().set_stroke(GOLD, 15).set_z_index(2)
        self.play(Create(shoulder_signal), run_time=0.20, rate_func=linear)
        self.play(Create(route_b), run_time=0.63, rate_func=linear)
        reaching = arm(reaching=True)
        wrist_signal = reaching[0][1].copy().set_stroke(GOLD, 15)
        wrist_signal.put_start_and_end_on(wrist_signal.get_start(), point(2.75, -0.85))
        self.play(Transform(limb, reaching), Transform(route_b, wrist_signal),
                  book.animate.move_to(point(3.29, -1.22)).rotate(-0.47), run_time=0.69)
        self.at("catch the falling notebook")
        self.play(Transform(limb, arm(reaching=True, closed=True)), book.animate.shift(LEFT * 0.19).rotate(-0.10),
                  run_time=0.64)
        self.at("next how do billions")
        self.play(FadeOut(VGroup(route_a, shoulder_signal, route_b)), run_time=0.31)
        brain = path([(-4.93, 2.09), (-4.78, 2.49), (-4.38, 2.70), (-3.89, 2.62),
                      (-3.57, 2.37), (-3.69, 2.11), (-3.97, 1.97), (-4.44, 1.95), (-4.93, 2.09)],
                     TEXT, 3, "#6D7E91")
        cord = path([(-4.61, 1.98), (-4.81, 1.53), (-5.08, 0.67), (-5.30, -0.47),
                     (-5.19, -1.68)], TEXT, 14)
        self.play(FadeIn(brain), run_time=0.73)
        self.play(Create(cord), run_time=1.04)
        self.at("brain and body")
        self.play(FadeIn(label("?", -3.05, 3.25, GOLD, 45)), run_time=0.65)
        self.finish()


class S12End(EndCard):
    LINE = "At most synapses, electrical pulses trigger chemical messages across gaps."
