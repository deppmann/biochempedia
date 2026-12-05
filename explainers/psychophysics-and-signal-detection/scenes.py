"""Psychophysics and Sensory Thresholds — one sensory test bench.

Colour map: GOLD for the physical stimulus or increment, BLUE for the
baseline or background, TEAL for neural response, TEXT for decisions and
cutoffs, and GREY for equipment and axes. All traces are schematic.
"""

from math import erf, exp, pi, sin, sqrt

from bp_parts import *
from bp_style import EndCard


SLATE = "#253B50"
TRAY = "#1C2938"
SCREEN = "#141D2B"
EDGE = "#49647C"
PAPER = "#A1BDC9"
SKIN = "#B57F72"
SKIN_LIGHT = "#E0A49A"
BAG = "#355675"
BAG_LIGHT = "#577D9E"
LEFT_BAY = (-3.25, 0.0)
MONITOR = (3.25, 0.0)
BENCH_BASE = -2.53
BAR_ORIGIN = 0.80
GRAM_SCALE = 0.012
WEBER_FRACTION = 0.05
PREDICT_OPTIONS = ("Coin alone?", "Starting load too?")
PREDICT_PROMPT = "What would you weigh?"
PREDICT_CHIPS = (3.25, -0.32, 0)


def point(x, y):
    return np.array([x, y, 0.0])


def panel(w, h, x, y, fill=SLATE, edge=EDGE, radius=0.18, stroke=2.6):
    return RoundedRectangle(width=w, height=h, corner_radius=radius,
                            fill_color=fill, fill_opacity=1,
                            stroke_color=edge, stroke_width=stroke).move_to(point(x, y))


def segment(x0, y0, x1, y1, color=EDGE, width=3):
    return Line(point(x0, y0), point(x1, y1), color=color, stroke_width=width)


def label(words, x, y, size=32, color=TEXT):
    return T(words, size, color).move_to(point(x, y))


def bench(full=False, dim=False):
    """The same tray, deck and upright instrument bezel throughout."""
    tray_width, tray_x = (12.7, 0) if full else (6.25, LEFT_BAY[0])
    tray = panel(tray_width, 5.64 if full else 4.95, tray_x, -0.04,
                 fill="#141E2C" if dim else TRAY, edge="#354C62")
    ledge = panel(12.7, 0.32, 0, -2.96 if full else -2.62, fill=SLATE, radius=0.11)
    return VGroup(tray, ledge)


def monitor():
    x, y = MONITOR
    return VGroup(
        panel(6.17, 5.11, x, y, fill=SLATE, radius=0.24),
        panel(5.88, 4.80, x, y, fill=SCREEN, edge="#354C62", radius=0.13),
    )


def schematic():
    return scope_tag(size=28, color=TEXT)


def envelope(x, y, width=3.5):
    body = panel(3.5, 2.02, 0, 0, fill=PAPER, edge="#D4E4E9")
    flap = Polygon(point(-1.58, 0.82), point(0, -0.24), point(1.58, 0.82),
                   color="#698A9E", stroke_width=3,
                   fill_color="#BDD2DB", fill_opacity=1)
    folds = VGroup(segment(-1.55, -0.81, -0.60, -0.16, "#698A9E", 2),
                   segment(1.55, -0.81, 0.60, -0.16, "#698A9E", 2))
    return VGroup(body, folds, flap).set_width(width).move_to(point(x, y))


def backpack(x, y, width=3.2):
    handle = panel(0.88, 0.53, 0, 1.51, TRAY, BAG_LIGHT, radius=0.19, stroke=5)
    body = panel(3.2, 2.96, 0, -0.12, BAG, BAG_LIGHT, radius=0.50, stroke=3.5)
    shoulders = VGroup(
        panel(0.37, 2.36, -1.50, -0.27, SLATE, EDGE, radius=0.15),
        panel(0.37, 2.36, 1.50, -0.27, SLATE, EDGE, radius=0.15),
    )
    pocket = panel(2.14, 1.20, 0, -0.71, BAG_LIGHT, "#7899B0", radius=0.22)
    zip_line = segment(-0.92, -0.35, 0.92, -0.35, "#B6CBD7", 2.5)
    main_zip = ArcBetweenPoints(point(-1.27, 0.63), point(1.27, 0.63), angle=-0.61)
    main_zip.set_stroke("#7899B0", width=3)
    return VGroup(shoulders, handle, body, main_zip, pocket, zip_line).set_width(width).move_to(point(x, y))


def coin(x, y, diameter=0.69):
    metal = Circle(radius=0.5, color="#EACA78", fill_color=GOLD, fill_opacity=1, stroke_width=4)
    rim = Circle(radius=0.38, color="#A57423", stroke_width=2.5)
    stamp = Ellipse(width=0.36, height=0.48, stroke_width=0, fill_color="#F0D58F", fill_opacity=1)
    return VGroup(metal, rim, stamp).set_width(diameter).move_to(point(x, y))


def grip(x, y, width=1.47):
    """A simple pinching hand with an independently compressible thumb."""
    cuff = panel(0.66, 0.76, -0.10, 0.63, BAG_LIGHT, "#7899B0", 0.12)
    palm = panel(0.99, 0.86, -0.10, 0.16, SKIN, SKIN_LIGHT, 0.27)
    finger = ArcBetweenPoints(point(0.14, 0.34), point(0.42, -0.34), angle=-1.7)
    finger.set_stroke(SKIN_LIGHT, width=14)
    thumb = panel(0.34, 0.56, -0.43, -0.30, SKIN_LIGHT, SKIN_LIGHT, 0.16)
    shape = VGroup(cuff, palm, finger, thumb).set_width(width).move_to(point(x, y))
    shape.thumb = thumb
    return shape


def hook_loads():
    return envelope(-3.05, -1.42, 4.0), backpack(3.23, -0.69, 3.53)


def lift(scene, load, hand, seconds, amount=0.55, compress=False):
    if compress:
        scene.play(hand.thumb.animate.stretch(0.78, 1), run_time=seconds * 0.22)
    motion = VGroup(load, hand)
    scene.play(motion.animate.shift(UP * amount),
               rate_func=there_and_back, run_time=seconds * (0.78 if compress else 1))
    if compress:
        hand.thumb.stretch(1 / 0.78, 1)


class S00Hook(SpokenScene):
    def construct(self):
        envelope_load, pack = hook_loads()
        token = coin(-2.36, 1.62, 0.90)
        hand = grip(-4.15, 0.38)
        question = label("Same coin, different feel?", 0, 3.17, 46)
        self.add(bench(full=True), envelope_load, pack, token, hand, question)

        self.at("why does the same")
        lift(self, envelope_load, hand, 2.45, amount=0.62)
        self.at("drop it into")
        self.play(token.animate.move_to(point(-2.36, -0.88)), run_time=0.90)
        self.play(FadeOut(token, shift=DOWN * 0.22), run_time=0.24)
        self.at("then into a heavy")
        self.play(Indicate(pack[5], color=TEXT, scale_factor=1), run_time=1.14)

        self.at("you feel the envelope", lead=0)
        heavier = label("Feels heavier", -3.06, 2.45, 35)
        self.play(FadeIn(heavier), run_time=0.28)
        lift(self, envelope_load, hand, 1.48, amount=0.62, compress=True)
        self.play(FadeOut(heavier), FadeOut(question), run_time=0.30)
        token.move_to(point(-2.36, 0.40))
        self.play(FadeIn(token, shift=UP * 0.66), run_time=0.29)
        self.at("the backpack feels", lead=0.38)
        self.play(hand.animate.move_to(point(3.24, 1.35)),
                  token.animate.move_to(point(3.95, 1.58)), run_time=0.34)
        same = label("Feels the same", 3.23, 3.17, 35)
        self.play(FadeIn(same), FadeOut(token, shift=DOWN * 0.72), run_time=0.32)
        lift(self, pack, hand, 1.08, amount=0.23)
        self.at("the coin hasn't changed")
        self.play(FadeOut(same), run_time=0.43)
        token.move_to(point(4.11, 1.53))
        self.play(FadeIn(token, shift=UP * 0.43), run_time=0.48)
        self.play(token.animate.move_to(point(0.25, 0.10)), run_time=0.95)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Psychophysics and Sensory Thresholds"
    LESSON = "Psychophysics and Signal Detection Theory"

    def construct(self):
        envelope_load, pack = hook_loads()
        token = coin(0.25, 0.10, 0.90)
        hand = grip(3.24, 1.35)
        self.add(bench(full=True), envelope_load, pack, token, hand)
        title = T(self.TITLE, 51, font=TITLE_FONT).move_to(point(0, 3.23))
        fit(title, max_w=12.5)
        self.play(FadeIn(title), hand.animate.shift(RIGHT * 0.21),
                  token.animate.move_to(point(-0.60, -0.80)), run_time=0.65)
        self.play(FadeOut(hand, shift=RIGHT * 0.36), run_time=0.46)
        self.wait(self.narration_s - self.elapsed())


def skin_sample(x=-3.24, y=-0.63, width=4.9, height=2.55):
    body = panel(width, height, x, y, SKIN, SKIN_LIGHT, radius=0.48, stroke=4)
    ridge = segment(x - width * 0.38, y + height * 0.29,
                    x + width * 0.38, y + height * 0.29, "#D69485", 4)
    return VGroup(body, ridge)


def receptor():
    tip = skin_sample(y=-0.54)
    input_pad = panel(2.65, 0.65, -3.24, 1.43, GOLD, "#EBCD80", radius=0.20)
    ending = Ellipse(width=0.74, height=0.95, fill_color=TEAL,
                     fill_opacity=0.65, stroke_color="#80DAD9", stroke_width=4)
    ending.move_to(point(-3.24, -0.31))
    nerve = CubicBezier(point(-3.24, -0.77), point(-2.97, -1.78),
                        point(-1.16, -1.24), point(-1.05, -1.37))
    nerve.set_stroke(TEAL, width=7)
    return tip, input_pad, ending, nerve


def pulse_value(t, events, base=0.0):
    """Illustrative action-potential trace made of narrow, biphasic pulses."""
    for time in events:
        peak = exp(-((t - time) / 0.018) ** 2)
        after = exp(-((t - time - 0.032) / 0.014) ** 2)
        base += 0.91 * peak - 0.15 * after
    return base


def fired_trace(events, baseline=-1.00, x0=0, x1=1, height=2.20):
    # The same display coordinates are used every time it shows a receptor trace.
    plot = Plot(box=(0.70, 5.80, baseline, baseline + height), xr=(0, 1), yr=(0, 1))
    return plot.curve(lambda t: pulse_value(t, events, 0.19),
                      x0=x0, x1=x1, color=TEAL, width=6, n=320)


class S02Transduction(SpokenScene):
    def construct(self):
        skin, pressure, ending, nerve = receptor()
        self.add(bench(), monitor(), skin, pressure, ending, nerve)
        self.at("to feel that change")
        self.play(pressure.animate.shift(DOWN * 0.25),
                  ending.animate.stretch(0.72, 1), run_time=1.30)
        receptor_name = label("Receptor", -3.24, -2.16, 30)
        self.play(FadeIn(receptor_name), run_time=0.46)
        self.at("receptors turn physical")
        self.play(pressure.animate.stretch(0.70, 1, about_edge=DOWN).shift(DOWN * 0.10),
                  ending.animate.stretch(0.73, 1).set_fill(TEAL, opacity=1),
                  run_time=1.18)
        pressure_name = label("Pressure", -3.24, 2.03, 32, GOLD)
        self.play(FadeIn(pressure_name), run_time=0.46)
        self.at("into electrical signals", lead=0.38)
        signal = fired_trace([0.18, 0.37, 0.57, 0.75, 0.86])
        electrical = label("Electrical signals", 3.25, 1.91, 34, TEAL)
        self.add(schematic())
        spike = Dot(nerve.get_start(), radius=0.14, color="#81DEDD")
        self.play(MoveAlongPath(spike, nerve), run_time=0.67)
        self.remove(spike)
        self.play(Create(signal), run_time=1.52)
        self.play(FadeIn(electrical), run_time=0.50)

        self.at("that conversion is called")
        conversion = caption("Transduction", size=44, color=TEXT, y=-3.28).move_to(point(-3.24, -3.28))
        self.play(FadeIn(conversion), run_time=0.78)
        self.at("most sensory pathways")
        path_y = -0.05
        hub = point(2.19, path_y)
        cortex = point(4.69, path_y)
        track = VGroup(segment(0.72, path_y, 1.91, path_y, TEAL, 6),
                       segment(2.45, path_y, 4.36, path_y, TEAL, 6))
        self.play(FadeOut(electrical), FadeOut(conversion), run_time=0.43)
        self.play(Transform(signal, segment(0.72, path_y, 4.69, path_y, TEAL, 6)), run_time=0.74)
        heading = label("Most sensory pathways", 3.25, 1.76, 32)
        hub_node = Circle(radius=0.26, color=TEAL, fill_color=SCREEN, fill_opacity=1).move_to(hub)
        brain_node = Circle(radius=0.33, color=TEAL, fill_color=SCREEN, fill_opacity=1).move_to(cortex)
        self.remove(signal)
        self.add(track)
        self.play(FadeIn(heading), FadeIn(hub_node), FadeIn(brain_node), run_time=0.58)
        impulse = Dot(point(0.72, path_y), radius=0.12, color=TEAL)
        self.add(impulse)
        self.play(impulse.animate.move_to(hub), rate_func=linear, run_time=1.47)
        self.at("the thalamus before")
        thalamus = place_label(T("Thalamus", 30), hub_node, dirs=(UP,), buff=0.31)
        self.play(FadeIn(thalamus), run_time=0.45)
        self.play(impulse.animate.move_to(cortex), rate_func=linear, run_time=1.13)
        self.at("sensory cortex")
        sensory = place_label(T("Sensory cortex", 30), brain_node, dirs=(DOWN,), buff=0.31)
        self.play(FadeIn(sensory), brain_node.animate.set_fill(TEAL, opacity=0.56), run_time=0.60)
        self.finish()


def phone(x=-3.25, y=-0.12, height=4.70):
    case = panel(2.55, 4.70, 0, 0, fill=SLATE, edge="#7899B0", radius=0.38, stroke=4)
    screen = panel(2.25, 4.12, 0, -0.07, fill="#263044", edge="#49647C", radius=0.25)
    earpiece = segment(-0.22, 2.19, 0.22, 2.19, PAPER, width=4)
    home = segment(-0.28, -2.24, 0.28, -2.24, PAPER, width=4)
    p = VGroup(case, screen, earpiece, home).set_height(height).move_to(point(x, y))
    p.screen = screen
    return p


def eye():
    x, y = -2.52, -0.43
    contour = VMobject(fill_color=PAPER, fill_opacity=1, stroke_color="#CBDCE1", stroke_width=4)
    contour.start_new_path(point(x - 1.57, y))
    contour.add_cubic_bezier_curve_to(point(x - 0.82, y + 1.28), point(x + 0.80, y + 1.28), point(x + 1.57, y))
    contour.add_cubic_bezier_curve_to(point(x + 0.80, y - 1.28), point(x - 0.82, y - 1.28), point(x - 1.57, y))
    return VGroup(contour, Dot(point(x, y), radius=0.68, color=BLUE),
                  Dot(point(x, y), radius=0.37, color=SCREEN))


def nose():
    side = VMobject(stroke_color=SKIN_LIGHT, stroke_width=5, fill_color=SKIN, fill_opacity=1)
    side.start_new_path(point(-2.15, 1.38))
    side.add_cubic_bezier_curve_to(point(-3.05, 1.34), point(-3.16, 0.36), point(-3.52, -0.12))
    side.add_cubic_bezier_curve_to(point(-4.40, -0.94), point(-3.57, -1.27), point(-3.11, -1.00))
    side.add_cubic_bezier_curve_to(point(-2.70, -1.18), point(-2.43, -1.63), point(-2.13, -1.78))
    side.add_line_to(point(-1.43, -1.66))
    side.add_line_to(point(-1.43, 1.38))
    side.close_path()
    nostril = ArcBetweenPoints(point(-3.53, -0.92), point(-2.91, -0.99), angle=-1.13)
    nostril.set_stroke(SCREEN, width=6)
    return VGroup(side, nostril)


def rays(x, y, color=GOLD):
    return VGroup(*(segment(x + offset, y, x + offset, y - 0.54, color, 7)
                    for offset in (-0.65, 0, 0.65)))


class S03Receptors(SpokenScene):
    def construct(self):
        _, pressure, _, _ = receptor()
        skin = skin_sample()
        self.add(bench(), monitor(), schematic())
        self.at("different inputs call")
        self.play(FadeIn(skin), FadeIn(pressure, shift=DOWN * 0.38), run_time=1.27)
        self.at("pressure and vibration")
        self.play(pressure.animate.shift(DOWN * 0.74), run_time=0.68)
        input_name = label("Pressure and vibration", -3.24, 2.03, 32, GOLD)
        self.play(FadeIn(input_name), run_time=0.42)
        self.at("activate mechanoreceptors")
        name = label("Mechanoreceptors", 3.25, 1.90, 36)
        trace = fired_trace([0.23, 0.34, 0.47, 0.56, 0.67, 0.77])
        self.play(FadeIn(name), Create(trace), run_time=1.26)
        self.play(pressure.animate.shift(UP * 0.08), rate_func=there_and_back, run_time=0.43)
        self.play(FadeOut(VGroup(input_name, name, trace, pressure, skin)), run_time=0.45)

        self.at("light activates", lead=0.42)
        eye_inset, source = eye(), phone(-5.14, -0.37, height=2.92)
        self.play(FadeIn(VGroup(eye_inset, source)), run_time=0.24)
        beam = VGroup(*(segment(-4.40, -0.42 + j * 0.19, -3.15, -0.42 + j * 0.07, GOLD, 4)
                        for j in (-1, 0, 1))).set_z_index(1)
        self.play(Create(beam), source.screen.animate.set_fill(GOLD, opacity=0.55), run_time=0.45)
        self.at("photoreceptors")
        input_name = label("Light", -3.24, 2.03, 32, GOLD)
        name = label("Photoreceptors", 3.25, 1.90, 36)
        trace = fired_trace([0.33, 0.54, 0.69])
        self.play(FadeIn(name), FadeIn(input_name), Create(trace), run_time=0.87)
        self.play(FadeOut(VGroup(input_name, name, trace, beam, source, eye_inset)), run_time=0.34)

        self.at("odor chemicals", lead=0.40)
        nose_inset = nose()
        odor = VGroup(*(Dot(point(x, y), radius=0.095, color=GOLD)
                        for x, y in [(-5.54, -1.25), (-5.11, -1.63), (-5.78, -1.76), (-4.90, -1.16)]))
        self.play(FadeIn(nose_inset), FadeIn(odor), run_time=0.32)
        self.play(odor.animate.shift(RIGHT * 1.50 + UP * 0.45), run_time=0.72)
        self.at("activate chemoreceptors")
        input_name = label("Odor chemicals", -3.24, 2.03, 32, GOLD)
        name = label("Chemoreceptors", 3.25, 1.90, 36)
        trace = fired_trace([0.38, 0.64, 0.83])
        self.play(FadeIn(input_name), FadeIn(name), Create(trace), run_time=1.57)
        self.at("warming and cooling", lead=0.65)
        self.play(FadeOut(VGroup(input_name, name, trace, odor, nose_inset)), run_time=0.38)

        skin = skin_sample()
        input_name = label("Warming and cooling", -3.24, 2.03, 32, GOLD)
        name = label("Thermoreceptors", 3.25, 1.90, 36)
        warm = rays(-3.24, 1.35)
        cool = rays(-3.24, 0.91, color="#C0E5FF")
        self.play(FadeIn(skin), FadeIn(input_name), FadeIn(name), run_time=0.22)
        self.play(FadeIn(warm, shift=DOWN * 0.48), run_time=0.43)
        self.at("cooling activate", lead=0.08)
        self.play(FadeOut(warm, shift=DOWN * 0.25), run_time=0.14)
        ending = Ellipse(width=0.74, height=0.52, color=TEAL, stroke_width=4,
                         fill_color=TEAL, fill_opacity=0.72).move_to(point(-3.24, -0.43))
        events = [0.27, 0.60, 0.77]
        first_pulse = fired_trace(events, x1=0.42)
        later_pulses = fired_trace(events, x0=0.42)
        self.play(FadeIn(cool, shift=UP * 0.44), GrowFromCenter(ending),
                  Create(first_pulse), run_time=0.37)
        self.at("activate thermoreceptors", lead=0)
        self.play(Create(later_pulses), cool.animate.shift(UP * 0.36), run_time=0.98)

        self.at("no susceptors signal", lead=0)
        hazard = Polygon(point(-3.81, 1.35), point(-2.67, 1.35), point(-3.24, 0.32),
                         color=GOLD, fill_color=GOLD, fill_opacity=0.85, stroke_width=3)
        self.play(FadeOut(VGroup(input_name, name, first_pulse, later_pulses, cool, ending)),
                  FadeIn(hazard, shift=DOWN * 0.41), run_time=0.39)
        name = label("Nociceptors", 3.25, 1.90, 36)
        trace = fired_trace([0.18, 0.30, 0.40, 0.47, 0.60, 0.69, 0.78])
        self.play(FadeIn(name), Create(trace), run_time=1.34)
        self.at("tissue damage")
        self.play(FadeIn(label("Threatened tissue", -3.24, 2.03, 32, GOLD)), run_time=0.58)
        self.finish()


def watch_hand():
    hand = VGroup(
        skin_sample(-3.24, -0.10, 4.97, 2.61),
        panel(0.98, 2.08, -3.48, -0.10, BAG, BAG_LIGHT, radius=0.18),
    )
    band = hand[1]
    case = panel(1.28, 1.33, -3.48, 0.04, SLATE, PAPER, radius=0.30, stroke=4)
    face = Circle(radius=0.47, color=BLUE, fill_color=SCREEN, fill_opacity=1).move_to(case)
    hands = VGroup(segment(-3.48, 0.04, -3.48, 0.33, TEXT, 3),
                   segment(-3.48, 0.04, -3.26, -0.14, TEXT, 3))
    strap = VGroup(band, case, face, hands)
    pressure = segment(-3.98, -1.29, -2.99, -1.29, GOLD, 6)
    return hand[0], strap, pressure


class S04Adaptation(SpokenScene):
    def construct(self):
        skin, strap, pressure = watch_hand()
        self.add(bench(), monitor(), skin, schematic())
        events = [0.055, 0.110, 0.170, 0.240, 0.335, 0.487, 0.762, 0.814, 0.873, 0.942]
        self.at("a receptor's response")
        self.play(Create(fired_trace(events, x1=0.20)), run_time=2.47)
        self.at("the input holds steady")
        self.play(Create(fired_trace(events, x0=0.20, x1=0.31)), run_time=1.70)
        self.at("think of the pressure")
        self.play(FadeIn(strap, shift=DOWN * 0.22), run_time=1.20)
        self.play(Create(pressure), run_time=0.59)
        response = Ellipse(width=1.72, height=0.77, stroke_width=4, color=TEAL,
                           fill_color=TEAL, fill_opacity=0.63).move_to(point(-1.97, -0.32))
        self.play(GrowFromCenter(response), run_time=0.61)
        self.at("as you wear it")
        self.play(Create(fired_trace(events, x0=0.31, x1=0.51)),
                  response.animate.scale(0.69).set_opacity(0.70), run_time=2.58)
        self.at("sensory adaptation")
        title = label("Sensory adaptation", 3.25, 1.91, 36)
        self.play(FadeIn(title), run_time=0.68)
        self.play(Create(fired_trace(events, x0=0.51, x1=0.73)),
                  response.animate.scale(0.55).set_opacity(0.25), run_time=3.14)
        self.at("a sudden tug")
        self.play(strap.animate.shift(UP * 0.24), pressure.animate.shift(UP * 0.24),
                  rate_func=there_and_back, run_time=0.61)
        self.play(Create(fired_trace(events, x0=0.73)),
                  response.animate(rate_func=there_and_back).scale(1.75).set_opacity(0.8),
                  run_time=1.65)
        self.finish()


def psychometric(intensity):
    """Normal-noise detection model, centered at 50%; scale is illustrative."""
    return 0.5 * (1 + erf((intensity - 0.51) / (sqrt(2) * 0.15)))


def detection_plot():
    plot = Plot(box=(1.04, 5.91, -1.19, 1.63), xr=(0, 1), yr=(0, 1),
                xlabel="Flash intensity", ylabel="Share detected", label_size=28, color=TEXT)
    plot.xlabel.set_y(-2.13)
    return plot


def threshold_guides(plot):
    knee = plot.pt(0.51, 0.5)
    horizontal = DashedLine(plot.pt(0, 0.5), knee, dash_length=0.11, color=TEXT, stroke_width=3)
    vertical = DashedLine(plot.pt(0.51, 0), knee, dash_length=0.11, color=TEXT, stroke_width=3)
    percent = label("50%", 1.64, knee[1] + 0.33, 28)
    name = label("Absolute threshold", knee[0], -1.58, 30)
    return VGroup(horizontal, vertical, percent, name)


def flash(source, opacity=0.88, duration=0.62):
    return source.screen.animate(run_time=duration, rate_func=there_and_back).set_fill(GOLD, opacity=opacity)


class S05AbsoluteThreshold(SpokenScene):
    def construct(self):
        source = phone()
        plot = detection_plot()
        self.add(bench(dim=True), monitor(), source)
        self.at("how do we measure")
        self.play(Create(plot.axes), run_time=1.52)
        self.at("psychophysics measures")
        tag = schematic()
        self.play(FadeIn(tag), run_time=0.35)
        self.at("physical stimuli")
        self.play(flash(source, opacity=0.72, duration=0.68))
        self.play(FadeIn(plot.xlabel), run_time=0.52)
        self.at("to what people detect")
        intensity = 0.17
        self.play(FadeIn(plot.ylabel), Create(plot.curve(psychometric, x1=intensity, width=7)), run_time=1.35)
        self.at("in a dark room", lead=0)
        dark = source.screen.get_fill_color()
        flashes = ((0.28, 0.40), (0.51, 0.66), (0.74, 0.94))
        dots = VGroup()
        for next_intensity, strength in flashes:
            bright = interpolate_color(dark, ManimColor(GOLD), strength)
            trace = plot.curve(psychometric, x0=intensity, x1=next_intensity, width=7)
            dot = Dot(plot.pt(next_intensity, psychometric(next_intensity)), radius=0.10, color=GOLD)
            dots.add(dot)
            self.play(source.screen.animate.set_fill(bright), Create(trace), run_time=0.43)
            self.play(source.screen.animate.set_fill(dark), FadeIn(dot), run_time=0.54)
            self.wait(0.07)
            intensity = next_intensity
        self.at("the dimmest flash", lead=0)
        self.play(Create(plot.curve(psychometric, x0=intensity, width=7)), run_time=0.90)
        self.at("on half the trials", lead=0)
        horizontal, vertical, percent, name = threshold_guides(plot)
        self.play(Create(horizontal), FadeOut(dots), run_time=0.52)
        self.play(Create(vertical), FadeIn(percent), run_time=0.61)
        self.at("absolute threshold")
        self.play(FadeIn(name), run_time=0.61)
        self.finish()


def trial_inset():
    """Equal flashes with varied background, and their schematic combined response."""
    xs = (0.17, 0.42, 0.68, 0.89)
    noise = lambda t: 0.48 + 0.13 * sin(2 * pi * (5.1 * t + 0.1)) + 0.10 * sin(2 * pi * 11.3 * t)
    response = lambda t: noise(t) + sum(0.41 * exp(-((t - x) / 0.026) ** 2) for x in xs)
    noise_panel = Plot(box=(0.86, 5.62, -0.23, 0.53), xr=(0, 1), yr=(0, 1))
    response_panel = Plot(box=(0.86, 5.62, -1.93, -0.88), xr=(0, 1), yr=(0, 1.25))
    stimulus = VGroup(*(panel(0.23, 0.40, noise_panel.pt(x, 0)[0], 1.29, GOLD, GOLD, 0.05) for x in xs))
    noise_name = label("Background activity", 3.25, 0.64, 28, BLUE)
    response_name = label("Neural response", 3.25, -0.57, 28, TEAL)
    return (stimulus, noise_name, response_name,
            noise_panel.curve(noise, color=BLUE, width=5),
            response_panel.curve(response, color=TEAL, width=5))


class S06Noise(SpokenScene):
    def construct(self):
        source = phone()
        plot = detection_plot()
        curve = plot.curve(psychometric, color=TEXT, width=7)
        guides = threshold_guides(plot)
        display = VGroup(plot, curve, guides)
        self.add(bench(dim=True), monitor(), source, display, schematic())
        self.at("what you notice")
        self.play(flash(source, 0.57, 1.36))
        self.at("what it has to stand")
        self.play(FadeOut(display), run_time=0.65)
        flashes, noise_name, neural_name, background, neural = trial_inset()
        self.play(LaggedStart(*(GrowFromCenter(f) for f in flashes), lag_ratio=0.26), run_time=1.05)
        self.at("background activity")
        self.play(FadeIn(noise_name), Create(background), run_time=1.66)
        self.at("signals in your nervous", lead=0.08)
        self.play(FadeIn(neural_name), Create(neural), run_time=2.60)
        self.at("across trials")
        inset = VGroup(flashes, noise_name, neural_name, background, neural)
        self.play(FadeOut(inset), run_time=0.64)
        self.play(FadeIn(display), run_time=0.69)

        self.at("flashes get brighter", lead=0.36)
        intensity = ValueTracker(0.16)
        dot = plot.dot(intensity.get_value, lambda: psychometric(intensity.get_value()), color=TEXT, ring=GOLD)
        self.add(dot)
        for end, strength, duration in ((0.34, 0.40, 1.15), (0.51, 0.65, 2.45), (0.89, 0.94, 2.00)):
            self.play(intensity.animate(rate_func=linear).set_value(end),
                      flash(source, strength, duration), run_time=duration)
        self.finish()


def scale_platform():
    return panel(5.62, 0.32, -3.25, -2.24, SLATE, "#7899B0", radius=0.11, stroke=3.5)


def small_loads():
    return envelope(-4.70, -1.31, 2.62), backpack(-1.79, -0.80, 2.38)


def prediction_bench():
    envelope_load, pack = small_loads()
    hand, token = grip(-3.20, 0.92, 1.16), coin(-3.20, 0.31)
    blank = boxed_label("—", box=(3.08, 0.83), color=BLUE, size=44,
                        min_size=28, fill_opacity=0.10).move_to(point(3.25, 1.42))
    return VGroup(bench(), monitor(), scale_platform()), envelope_load, pack, hand, token, blank


def prediction_question():
    return question_card(PREDICT_PROMPT, PREDICT_OPTIONS, chips_at=PREDICT_CHIPS,
                         size=34, chip_size=30, y=-3.23, color=TEXT)


class S07Predict(SpokenScene):
    def construct(self):
        deck, envelope_load, pack, hand, token, blank = prediction_bench()
        hand_ready, coin_ready = hand.get_center(), token.get_center()
        self.add(deck, envelope_load, pack)
        hand.move_to(point(-4.74, 0.24))
        self.at("both loads are already")
        self.play(FadeIn(hand, shift=DOWN * 0.35), run_time=0.42)
        lift(self, envelope_load, hand, 1.10, amount=0.52)
        self.play(hand.animate.move_to(point(-1.81, 1.03)), run_time=0.65)
        lift(self, pack, hand, 1.16, amount=0.39)
        self.at("now we're testing")
        threshold = caption("Difference threshold", color=TEXT, size=36, y=-3.23)
        self.play(hand.animate.move_to(point(-4.31, 0.61)), FadeIn(blank),
                  FadeIn(threshold, run_time=0.30), run_time=0.62)
        self.at("the smallest weight change")
        token.move_to(point(-4.31, 0.00))
        self.play(FadeIn(token, shift=DOWN * 0.30), run_time=0.85)
        self.play(VGroup(hand, token).animate.shift(UP * 0.88 + RIGHT * 0.30), run_time=2.29)
        self.at("to estimate it")
        card = prediction_question()
        self.play(swap(threshold, card.question), run_time=0.67)
        self.at("just the coin")
        self.play(FadeIn(card.chips[0]), run_time=0.48)
        self.at("the starting load too")
        self.play(FadeIn(card.chips[1]), hand.animate.move_to(hand_ready),
                  token.animate.move_to(coin_ready), run_time=2.13, rate_func=linear)
        self.finish()


class S08Think(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*prediction_bench(), prediction_question())
        self.wait(float(os.environ.get("KX_DURATION", "4.5")))


def load_bar(length, y, color, x=BAR_ORIGIN):
    return Rectangle(width=length, height=0.72, stroke_width=0,
                     fill_color=color, fill_opacity=1).move_to(point(x + length / 2, y))


def comparison_bar(baseline, increment, y):
    return VGroup(load_bar(baseline, y, BLUE),
                  load_bar(increment, y, GOLD, x=BAR_ORIGIN + baseline))


def rule_formula():
    return fit_text("Change = fraction × baseline", max_w=5.24, size=32,
                    min_size=28, max_lines=1).move_to(point(3.25, 1.78))


def scale_deck():
    return VGroup(bench(), monitor(), scale_platform())


def weight(x, y, w, h):
    body = panel(w, h, x, y, BAG, "#91ABC0", radius=0.23, stroke=4)
    handle = panel(w * 0.46, 0.51, x, y + h / 2 + 0.13, SLATE, "#91ABC0", radius=0.17)
    glint = segment(x - 0.35 * w, y + 0.27 * h, x + 0.35 * w, y + 0.27 * h, BAG_LIGHT, 4)
    return VGroup(handle, body, glint)


class S09WeberRule(SpokenScene):
    def construct(self):
        deck, envelope_load, pack, hand, token, blank = prediction_bench()
        options = prediction_question()
        self.add(deck, envelope_load, pack, hand, token, blank, options)
        self.at("weigh the starting load")
        clear = [FadeOut(m, run_time=0.54) for m in (options, blank, hand, token, pack)]
        self.play(*clear, envelope_load.animate(run_time=1.68, rate_func=linear).move_to(point(-3.25, -1.31)))
        self.at("weber's law", lead=0.97)
        law = label("Weber’s law", 3.25, 1.91, 38)
        small = comparison_bar(2.03, 0.30, 0.50)
        large = comparison_bar(4.06, 0.60, -0.86)
        baseline_name = label("Starting intensity", 2.27, 1.23, 28, BLUE)
        increment_name = label("Just-noticeable\nchange", 4.68, 0.50, 28, GOLD)
        self.add(schematic())
        self.play(GrowFromEdge(small[0], LEFT), GrowFromEdge(large[0], LEFT),
                  FadeIn(law), run_time=0.60)
        self.play(GrowFromEdge(small[1], LEFT), GrowFromEdge(large[1], LEFT),
                  FadeIn(baseline_name), FadeIn(increment_name), run_time=1.54)
        self.at("roughly a fixed fraction")
        pack = backpack(-3.25, -0.65, 2.87)
        self.play(FadeOut(envelope_load, shift=LEFT * 0.53), run_time=0.58)
        self.play(FadeIn(pack, shift=DOWN * 0.46), run_time=1.12)
        self.at("that fraction depends")
        variation = boxed_label("Varies by sense and task", color=BLUE, size=29,
                                pad=0.19, fill_opacity=0.29).move_to(point(3.25, -1.84))
        self.play(FadeIn(variation), FadeOut(baseline_name), FadeOut(increment_name), run_time=0.79)
        self.at("multiply that intensity")
        formula = rule_formula()
        self.play(swap(law, formula), FadeOut(variation), run_time=0.98)
        self.play(Indicate(large[0], color=BLUE, scale_factor=1.03), run_time=0.83)
        self.at("get the change you need")
        self.play(Indicate(large[1], color="#E8BC55", scale_factor=1.17), run_time=1.08)
        self.finish()


def equation_row(baseline_grams):
    """Keep the fraction, multiplication and result at a common left edge."""
    change = baseline_grams * WEBER_FRACTION
    operands = VGroup(M("0.05", 32), M(f"× {baseline_grams} g", 32),
                      M(f"= {change:g} g", 32, GOLD)).arrange(RIGHT, buff=0.21)
    return operands.move_to(point(0.83, 1.92), aligned_edge=LEFT)


def worked_bar(grams, y):
    return comparison_bar(grams * GRAM_SCALE, grams * WEBER_FRACTION * GRAM_SCALE, y)


def worked_fraction():
    return boxed_label("0.05", color=TEXT, size=32, pad=0.20,
                       fill_opacity=0.14).move_to(point(3.25, 1.86))


class S10WeberCalculation(SpokenScene):
    def construct(self):
        pack = backpack(-3.25, -0.65, 2.87)
        formula = rule_formula()
        proportional = VGroup(comparison_bar(2.03, 0.30, 0.50), comparison_bar(4.06, 0.60, -0.86))
        self.add(scale_deck(), pack, formula, proportional, schematic())
        self.at("made up weight test")
        light = weight(-3.25, -1.16, 2.27, 1.78)
        heavy = weight(-3.25, -0.64, 3.77, 2.81)
        scenario = label("Made-up weight test", -3.25, 2.04, 36)
        self.play(ReplacementTransform(pack, light), FadeOut(proportional), run_time=1.09)
        self.play(FadeIn(scenario), run_time=0.46)
        self.at("fraction is 0 .05")
        first = equation_row(100)
        second = equation_row(400)
        self.play(swap(formula, first[0]), run_time=1.10)

        small = worked_bar(100, 0.32)
        large = worked_bar(400, -1.09)
        first_result = boxed_label("5 g", GOLD, size=30, pad=0.15, fill_opacity=0.24)
        first_result.next_to(small[1], RIGHT, buff=0.23)
        second_result = boxed_label("20 g", GOLD, size=30, pad=0.15, fill_opacity=0.24)
        second_result.next_to(large[1], DOWN, buff=0.14).align_to(large[1], RIGHT)
        self.at("100 grams")
        self.play(FadeIn(first[1]), GrowFromEdge(small[0], LEFT), run_time=0.90)
        self.at("get 5 grams")
        self.play(FadeIn(first[2]), run_time=0.47)
        self.play(GrowFromEdge(small[1], LEFT), FadeIn(first_result), run_time=0.73)
        self.at("multiply it by 400", lead=0.16)
        self.play(FadeOut(first[1]), FadeOut(first[2]), run_time=0.27)
        self.play(ReplacementTransform(light, heavy), run_time=0.53)
        self.at("400 grams")
        self.play(FadeIn(second[1]), GrowFromEdge(large[0], LEFT), run_time=1.15)
        self.at("get 20 grams")
        self.play(FadeIn(second[2]), run_time=0.47)
        self.play(GrowFromEdge(large[1], LEFT), FadeIn(second_result), run_time=0.86)
        self.at("the same fraction", lead=0.38)
        self.play(FadeOut(first[0]), FadeOut(second[1]), FadeOut(second[2]), run_time=0.26)
        self.play(FadeIn(worked_fraction()), run_time=0.38)
        self.at("added weights", lead=-0.64)
        self.play(FadeOut(first_result), FadeOut(second_result), run_time=0.41)
        self.finish()


class S11Limits(SpokenScene):
    def construct(self):
        heavy = weight(-3.25, -0.64, 3.77, 2.81)
        small, large = worked_bar(100, 0.32), worked_bar(400, -1.09)
        fraction = worked_fraction()
        scenario = label("Made-up weight test", -3.25, 2.04, 36)
        self.add(scale_deck(), heavy, small, large, fraction, scenario, schematic())
        self.at("that proportional rule")
        self.play(FadeOut(fraction), FadeOut(scenario), run_time=0.61)
        length = ValueTracker(4.80)
        low = always_redraw(lambda: comparison_bar(length.get_value(),
                                                    max(0.24, length.get_value() * WEBER_FRACTION), -0.10))
        self.play(FadeOut(small), VGroup(*large).animate.shift(UP * 0.99), run_time=0.80)
        self.remove(*large)
        self.add(low)

        self.at("near the absolute threshold")
        light = weight(-3.25, -1.42, 1.95, 1.28)
        floor = panel(2.04, 1.77, 1.80, -0.10, SCREEN, "#385D7C", radius=0.13, stroke=2)
        self.play(ReplacementTransform(heavy, light), length.animate.set_value(1.60), run_time=1.82)
        self.at("neural noise sets a floor")
        self.add(floor)
        self.bring_to_front(low)
        floor_name = label("Noise floor", 1.80, 1.38, 32, BLUE)
        self.play(floor.animate.set_fill("#365F86"), FadeIn(floor_name), run_time=0.89)
        self.at("the required fraction rises")
        near_threshold = weight(-3.25, -1.65, 1.11, 0.82)
        self.play(length.animate.set_value(0.56), ReplacementTransform(light, near_threshold), run_time=2.36)
        self.at("at very high", lead=0.63)
        low.clear_updaters()
        high = weight(-3.25, -0.43, 4.39, 3.25)
        wide_bar = load_bar(4.83, -0.10, BLUE)
        self.play(FadeOut(floor_name), FadeOut(floor), FadeOut(low[1]), run_time=0.32)
        end = label("Varies by sense", 3.25, 1.38, 34)
        self.play(ReplacementTransform(near_threshold, high), ReplacementTransform(low[0], wide_bar),
                  FadeIn(end, run_time=0.36),
                  run_time=1.43)
        self.finish()


class S12Return(SpokenScene):
    def construct(self):
        high = weight(-3.25, -0.43, 4.39, 3.25)
        wide = load_bar(4.83, -0.10, BLUE)
        old_label = label("Varies by sense", 3.25, 1.38, 34)
        self.add(scale_deck(), high, wide, old_label, schematic())
        envelope_load, pack = small_loads()
        token = coin(-4.71, 0.62)
        hand = grip(-4.75, 0.22, 1.16)
        short = comparison_bar(1.28, 0.43, -0.10)
        long = comparison_bar(4.12, 0.43, -0.10)
        self.at("the coin is a large")
        self.play(ReplacementTransform(high, envelope_load), FadeOut(old_label),
                  ReplacementTransform(wide, short[0]), FadeIn(token), run_time=0.90)
        self.play(token.animate.shift(DOWN * 0.61), run_time=0.45)
        self.play(FadeOut(token, shift=DOWN * 0.29), FadeIn(hand),
                  GrowFromEdge(short[1], LEFT), run_time=0.40)
        light_name = label("Light envelope", 3.25, 1.38, 34)
        self.play(FadeIn(light_name), run_time=0.32)
        lift(self, envelope_load, hand, 1.19, amount=0.55)
        self.at("but a tiny fraction")
        self.play(FadeOut(light_name), FadeIn(pack, shift=DOWN * 0.29), FadeOut(short[1]), run_time=0.36)
        token.move_to(point(-4.70, -0.25))
        self.play(FadeIn(token, shift=UP * 0.36), run_time=0.26)
        self.play(token.animate.move_to(point(-1.56, 0.70)),
                  hand.animate.move_to(point(-1.80, 1.01)),
                  ReplacementTransform(short[0], long[0]), run_time=0.72)
        self.play(FadeOut(token, shift=DOWN * 0.52), GrowFromEdge(long[1], LEFT), run_time=0.42)
        heavy_name = label("Heavy backpack", 3.25, 1.38, 34)
        self.play(FadeIn(heavy_name), run_time=0.43)
        lift(self, pack, hand, 1.18, amount=0.38)
        self.at("to understand what you notice")
        token.move_to(point(-1.52, 0.69))
        self.play(FadeIn(token, shift=UP * 0.36), run_time=0.51)
        self.play(token.animate.move_to(point(-3.16, 0.52)), run_time=0.95)
        self.at("look at what the stimulus")
        self.play(token.animate.move_to(point(-3.16, -1.57)), FadeOut(hand), FadeOut(heavy_name), run_time=1.17)
        self.finish()


class S13End(EndCard):
    LINE = "What you notice depends on\nwhat the stimulus must stand out against."
