"""Selective Attention and Awareness, staged at one café window table.

Colour map: teal = the attended input or goal; purple = competing input;
gold-orange = the unexpected event; ivory = people, props, responses and text.
"""

from bp_parts import *
from bp_style import EndCard

PURPLE = "#A888E0"
AMBER = "#F4AA50"
IVORY = "#F4E8D1"
WALL = "#353448"
GLASS = "#213748"
PAVEMENT = "#51596C"
WOOD = "#625250"
WOOD_EDGE = "#352E38"
TABLE_INSET = "#302A34"
LINE = "#807587"


def point(x, y):
    return np.array([x, y, 0.0])


def rect(w, h, x, y, fill, edge=None, radius=0, opacity=1, stroke=2.5):
    shape = RoundedRectangle(width=w, height=h, corner_radius=radius) if radius else Rectangle(width=w, height=h)
    shape.set_fill(fill, opacity).set_stroke(edge or fill, stroke if edge else 0)
    return shape.move_to(point(x, y))


def polygon(vertices, fill, edge=None, stroke=2.5):
    return Polygon(*(point(*v) for v in vertices), fill_color=fill, fill_opacity=1,
                   stroke_color=edge or fill, stroke_width=stroke if edge else 0)


def line(a, b, color, width=4):
    return Line(point(*a), point(*b), color=color, stroke_width=width)


def circle(radius, x, y, fill, edge=None, stroke=3):
    return Circle(radius=radius, fill_color=fill, fill_opacity=1, stroke_color=edge or fill,
                  stroke_width=stroke if edge else 0).move_to(point(x, y))


def heading(text, color=IVORY):
    return T(text, 41, color, font=TITLE_FONT).move_to(point(0, 3.21))


def schematic():
    return scope_tag(size=28, color=IVORY).shift(LEFT * 0.24 + UP * 0.03)


def waveform(width, x, y, color, amplitude=0.24, cycles=3, phase=0):
    """A schematic tone, with an envelope so it ends on the center line."""
    t = np.linspace(0, 1, 145)
    values = amplitude * np.sin(PI * t) ** 0.55 * np.sin(TAU * cycles * t + phase)
    wave = VMobject(stroke_color=color, stroke_width=4.3)
    wave.set_points_as_corners([point(x + width * (u - 0.5), y + v) for u, v in zip(t, values)])
    return wave


def signal(color, x, y, width, height=0.89, amplitude=0.23, cycles=3, phase=0):
    strip = rect(width, height, x, y, color, radius=min(0.19, height * 0.32))
    return VGroup(strip, waveform(width - 0.25, x, y, TABLE_INSET, amplitude, cycles, phase)).set_z_index(3)


def turn_wave(scene, wave, color, width, x, y, length, cycles=3, amplitude=0.24):
    """Move speech within its current path for the duration of a voiced input."""
    scene.play(UpdateFromAlphaFunc(wave, lambda m, a: m.become(
        waveform(width, x, y, color, amplitude, cycles, TAU * a))), run_time=length, rate_func=linear)


def goal(w, h, x, y):
    return rect(w, h, x, y, TEAL, TEAL, 0.31, opacity=0.055, stroke=4)


def phone(active=False):
    frame = rect(0.53, 0.83, 0, 0, GLASS, TEAL if active else IVORY, 0.10, stroke=4 if active else 2.5)
    message = VGroup(*[line((-0.14, y), (end, y), TEAL if active else IVORY, 2.4)
                       for y, end in [(0.18, 0.13), (0.06, 0.07), (-0.09, 0.13), (-0.21, 0.02)]])
    return VGroup(frame, message)


def walker(x, stride=0, active=False):
    """Side view of the same phone user on both visits to the pavement."""
    coat = "#718D9F"
    back_leg = VGroup(line((-0.13, -1.64), (-0.17 - stride, -2.84), "#34495E", 24),
                      line((-0.36 - stride, -2.89), (-0.04 - stride, -2.89), IVORY, 8))
    front_leg = VGroup(line((0.16, -1.59), (0.24 + stride, -2.88), "#40576B", 26),
                       line((0.08 + stride, -2.92), (0.50 + stride, -2.92), IVORY, 8))
    torso = rect(0.92, 1.61, -0.08, -1.11, coat, radius=0.30)
    head = circle(0.43, 0, 0.11, IVORY)
    hair = Arc(radius=0.44, start_angle=0.28, angle=2.94, arc_center=point(0, 0.13),
               stroke_color=WOOD_EDGE, stroke_width=9)
    hand = VGroup(line((0.19, -0.70), (0.51, -1.06), coat, 20),
                  line((0.51, -1.06), (0.88, -0.75), coat, 17), circle(0.11, 0.88, -0.75, IVORY))
    handset = phone(active).rotate(-0.21).move_to(point(1.02, -0.53))
    eye = circle(0.033, 0.24, 0.066, WOOD_EDGE)
    return VGroup(back_leg, front_leg, torso, head, hair, eye, hand, handset).shift(RIGHT * x).set_z_index(4)


def walk_past(scene, person, start, end, length, active):
    scene.play(UpdateFromAlphaFunc(person, lambda m, a: m.become(
        walker(interpolate(start, end, a), 0.31 * np.sin(5 * PI * a), active))),
        run_time=length, rate_func=linear)


def street_sign():
    legs = VGroup(line((-4.30, -2.54), (-4.65, -3.02), AMBER, 10),
                  line((-2.59, -2.55), (-2.31, -3.02), AMBER, 10))
    board = polygon([(-4.56, -2.77), (-2.19, -2.77), (-2.63, 0.68), (-4.14, 0.68)], AMBER, IVORY, 3)
    face = polygon([(-4.20, -2.36), (-2.57, -2.36), (-2.85, 0.30), (-3.93, 0.30)], "#492F31")
    cup = VGroup(rect(0.57, 0.37, -3.45, -0.99, IVORY, radius=0.10),
                 Arc(radius=0.15, start_angle=-PI / 2, angle=PI, arc_center=point(-3.18, -0.97),
                     stroke_color=IVORY, stroke_width=4),
                 line((-3.85, -1.31), (-2.98, -1.31), AMBER, 4),
                 line((-3.61, -0.56), (-3.56, -0.38), AMBER, 3),
                 line((-3.37, -0.56), (-3.31, -0.38), AMBER, 3))
    return VGroup(legs, board, face, cup).set_z_index(6)


def seated(x, facing, coat):
    body = rect(1.05, 1.12, x, -0.23, coat, radius=0.26)
    head = circle(0.37, x, 0.65, IVORY)
    hair = Arc(radius=0.37, start_angle=0.15, angle=2.77, arc_center=point(x, 0.71),
               stroke_color=WOOD_EDGE, stroke_width=8)
    eye = circle(0.028, x + 0.16 * facing, 0.66, WOOD_EDGE)
    arm = VGroup(line((x + 0.10 * facing, -0.29), (x + 0.54 * facing, -0.52), coat, 15),
                 circle(0.10, x + 0.54 * facing, -0.52, IVORY))
    return VGroup(body, head, hair, eye, arm)


def cafe_shell():
    """Fixed front elevation. The doorway, window and sign keep their landmarks."""
    facade = rect(13.45, 6.8, 0, -0.20, WALL, radius=0.20)
    pavement = rect(13.45, 1.1, 0, -3.05, PAVEMENT)
    window = polygon([(-2.72, -1.79), (4.74, -1.79), (4.74, 2.55), (-2.72, 2.55)], GLASS, LINE, 4)
    lintel = rect(7.29, 0.62, 1.01, 2.18, "#58677B")
    door = polygon([(-5.03, -2.62), (-3.01, -2.62), (-3.01, 2.46), (-5.03, 2.46)], GLASS, LINE, 4)
    latch = rect(0.13, 0.57, -3.34, -0.07, IVORY, radius=0.05)
    sill = rect(7.66, 0.21, 1.01, -1.73, PAVEMENT, radius=0.07)
    curb = line((-6.70, -3.58), (6.70, -3.58), LINE, 3)
    return VGroup(facade, pavement, window, lintel, door, latch, sill, curb, street_sign())


def cafe_table(close=False):
    """The window table and the two people heard through the window."""
    table = VGroup(rect(0.23, 0.96, 1.19, -1.21, WOOD_EDGE),
                   rect(2.65, 0.29, 1.19, -0.74, WOOD, IVORY, 0.1, stroke=2))
    people = VGroup(seated(-0.26, 1, "#6D8994"), seated(2.63, -1, "#8B778D"))
    group = VGroup(people, table).set_z_index(2)
    return group.scale(1.63, about_point=point(1.19, -0.70)) if close else group


def cafe_speech(close=False):
    if close:
        return (signal(TEAL, 1.22, 1.05, 2.85, 0.62, 0.22, 2.2),
                signal(PURPLE, 3.63, 1.96, 1.56, 0.54, 0.18, 2.4))
    story = waveform(1.83, 1.21, 0.63, TEAL, amplitude=0.20, cycles=2.2).set_z_index(3)
    hum = waveform(1.42, 3.57, 1.43, PURPLE, amplitude=0.18, cycles=2.5).set_z_index(3)
    return story, hum


def tabletop():
    """The same wood surface becomes the space for the café demonstrations."""
    rim = polygon([(-6.54, -2.96), (6.54, -2.96), (6.28, 2.77), (-6.28, 2.77)], WOOD_EDGE)
    face = polygon([(-6.52, -2.68), (6.52, -2.68), (6.26, 2.77), (-6.26, 2.77)], WOOD)
    edge = line((-6.25, 2.74), (6.25, 2.74), "#AD8D75", 3.1)
    return VGroup(rim, face, edge)


def priority_strip(color, y):
    return signal(color, -0.66, y, 8.03, 0.89, 0.28)


def divided_inputs():
    road = VGroup(rect(0.12, 1.14, -2.56, 0.35, IVORY),
                  polygon([(-3.86, 0.62), (-2.00, 0.62), (-1.48, 1.12),
                           (-2.00, 1.62), (-3.86, 1.62)], GLASS, IVORY, 3))
    voice = VGroup(Arc(radius=0.76, start_angle=-0.55, angle=3.96, arc_center=point(1.95, -0.89),
                       stroke_width=4, stroke_color=PURPLE),
                   waveform(3.72, 2.86, -0.89, PURPLE, amplitude=0.30, cycles=4))
    return road.set_z_index(3), voice.set_z_index(3)


def word_tab(x, y, width=0.90):
    tab = rect(width, 0.62, x, y, IVORY, radius=0.12)
    mark = line((x - width * 0.26, y), (x + width * 0.26, y), WOOD, 3)
    return VGroup(tab, mark).set_z_index(4)


def word_row(x=0.0, y=-1.68):
    return VGroup(*(word_tab(x + i * 1.10, y) for i in (-1, 0, 1)))


def response_plate(x, y):
    return rect(3.49, 0.97, x, y, TEAL, radius=0.16).set_z_index(3)


def headphones(x=0, y=0.26):
    band = Arc(radius=1.68, start_angle=0, angle=PI, arc_center=point(x, y),
               stroke_width=20, stroke_color=IVORY)
    liner = Arc(radius=1.49, start_angle=0.14, angle=PI - 0.28, arc_center=point(x, y),
                stroke_width=7, stroke_color=LINE)
    left = rect(0.81, 1.67, x - 1.70, y - 0.32, GLASS, TEAL, 0.29, stroke=4)
    right = rect(0.81, 1.67, x + 1.70, y - 0.32, GLASS, PURPLE, 0.29, stroke=4)
    pads = VGroup(rect(0.32, 1.39, x - 1.21, y - 0.32, IVORY, radius=0.14),
                  rect(0.32, 1.39, x + 1.21, y - 0.32, IVORY, radius=0.14))
    return VGroup(band, liner, left, right, pads).set_z_index(5)


def ear_waves(x=0, y=0.26, ignored=PURPLE, cycles=3):
    return (signal(TEAL, x - 3.72, y - 0.32, 3.10, 0.72, cycles=2.8),
            signal(ignored, x + 3.72, y - 0.32, 3.10, 0.72, cycles=cycles))


PHYSICAL = -3.65
MEANING = 1.19
EARLY_GATE = -1.27
LATE_GATE = 3.58
RESPONSE = 5.02
TOP_LANE = 0.86
BOTTOM_LANE = -0.86
WEAK_PURPLE = "#8875A7"


def stage(x, width, label):
    box = rect(width, 3.97, x, 0, TABLE_INSET, "#A99084", 0.19, stroke=2.8)
    title = T(label, 30, IVORY, weight=BOLD).move_to(point(x, 1.57))
    return VGroup(box, title)


def tracks():
    return VGroup(*(line((-6.04, y), (6.04, y), "#A89AA1", 2.5).set_opacity(0.42)
                    for y in (TOP_LANE, BOTTOM_LANE))).set_z_index(2)


def stages():
    return stage(PHYSICAL, 3.72, "Physical features"), stage(MEANING, 3.47, "Meaning")


def shutter(x, state="early", emphasis=False, marked=False):
    color = AMBER if emphasis or marked else IVORY
    rail = rect(0.28, 1.82, x, -0.66, WOOD_EDGE, color, 0.10, stroke=2.5)
    panel = rect(0.96 if marked else 0.61, 1.34 if marked else 0.84, x, BOTTOM_LANE,
                 AMBER if marked else "#55465B", color, 0.12, stroke=3)
    if state == "dimmer":
        knob = circle(0.25, x, BOTTOM_LANE, WOOD_EDGE, color)
        tick = line((x, BOTTOM_LANE), (x - 0.13, BOTTOM_LANE + 0.10), color, 4)
        return VGroup(rail, knob, tick).set_z_index(6)
    bars = VGroup(*(line((x - 0.18, BOTTOM_LANE + dy), (x + 0.18, BOTTOM_LANE + dy), WOOD_EDGE if marked else color, 2.4)
                    for dy in (-0.19, 0, 0.19)))
    return VGroup(rail, panel, bars).set_z_index(6)


def filter_streams(state):
    """Canonical terminal positions for each model, used at the next scene boundary."""
    attended = signal(TEAL, RESPONSE, TOP_LANE, 1.62)
    if state == "early":
        ignored = signal(PURPLE, -2.64, BOTTOM_LANE, 1.63)
    elif state == "attenuation":
        ignored = signal(WEAK_PURPLE, MEANING, BOTTOM_LANE, 1.62, 0.34, 0.085)
    else:
        ignored = signal(PURPLE, 2.03, BOTTOM_LANE, 1.61)
    return attended, ignored


def filter_picture(state):
    physical, meaning = stages()
    rail = tracks()
    gate = shutter(LATE_GATE if state == "late" else EARLY_GATE,
                   "dimmer" if state == "attenuation" else state)
    attended, ignored = filter_streams(state)
    return physical, meaning, rail, gate, attended, ignored


def prediction_picture():
    headset = headphones(-0.63, 0.24)
    story, _ = ear_waves(-0.63, 0.24)
    # The weather input ends at its cup, while the response uses its own clear path.
    weather = signal(PURPLE, 2.48, -0.08, 2.14, 0.99, cycles=2.7)
    response = word_row(4.68, TOP_LANE)
    return headset, story, weather, response


def prediction_question():
    question = question_card("Was meaning analyzed?", y=-2.23, left=1.24, max_w=4.80, size=34, color=IVORY)
    backing = rect(question.width + 0.54, 0.70, question.get_x(), -2.23, TABLE_INSET, radius=0.17)
    return VGroup(backing, question)


class S00Hook(SpokenScene):
    def construct(self):
        shell, table = cafe_shell(), cafe_table()
        person = walker(-1.99)
        self.add(shell, table, person)
        self.at("miss that bright sign")
        walk_past(self, person, -1.99, -0.40, 2.37, active=False)
        self.at("inside this cafe")
        story, hum = cafe_speech(close=True)
        self.play(FadeOut(person, shift=RIGHT * 0.45), Transform(table, cafe_table(close=True)), run_time=1.44)
        self.at("friend's story", lead=0.48)
        self.play(FadeIn(story, shift=LEFT * 0.40), run_time=1.05)
        self.at("other voices blur")
        self.play(FadeIn(hum, shift=RIGHT * 0.34), run_time=1.43)
        self.at("outside your eyes")
        person = walker(-1.88, active=True)
        self.play(FadeIn(person), FadeOut(story), FadeOut(hum), Transform(table, cafe_table()), run_time=0.68)
        self.at("eyes are on a text")
        walk_past(self, person, -1.88, 4.47, 2.81, active=True)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Selective Attention and Awareness"
    LESSON = "Selective and Divided Attention"

    def construct(self):
        shell, table = cafe_shell(), cafe_table()
        story, hum = cafe_speech()
        self.add(shell, table)
        # The title sits over the table, with a matte to preserve type contrast.
        title = T(self.TITLE, 43, IVORY, font=TITLE_FONT).move_to(point(0, 3.05))
        matte = rect(title.width + 0.56, 0.69, 0, 3.05, BG, radius=0.14).set_z_index(7)
        title.set_z_index(8)
        self.play(FadeIn(matte), FadeIn(title), Create(story), Create(hum), run_time=0.42)
        self.wait(1.26)
        self.play(FadeOut(title), FadeOut(matte), run_time=0.32)


class S02Priority(SpokenScene):
    def construct(self):
        shell, table = cafe_shell(), cafe_table()
        story, hum = cafe_speech()
        surface = tabletop()
        top = priority_strip(TEAL, 0.86)
        bottom = priority_strip(PURPLE, -0.86)
        self.add(shell, table, story, hum)
        self.at("both moments start")
        self.play(FadeOut(shell), FadeOut(table), FadeIn(surface), run_time=0.8)
        self.at("more sights and sounds")
        self.play(ReplacementTransform(story, top), ReplacementTransform(hum, bottom), run_time=2.1)
        self.play(FadeIn(schematic()), run_time=0.35)
        selected = goal(8.43, 1.26, -0.66, 0.86)
        response = word_tab(4.92, 0.86, 1.27)
        self.at("giving one stream priority", lead=0.85)
        self.play(Create(selected), run_time=0.65)
        self.play(FadeIn(response, shift=LEFT * 0.50), run_time=1.27)
        self.at("is selective attention")
        label = heading("Selective attention", TEAL)
        self.play(FadeIn(label), run_time=0.40)
        self.at("divided attention means")
        next_label = heading("Divided attention", TEAL)
        self.play(swap(label, next_label, 0.75), FadeOut(response), run_time=0.75)
        self.at("sharing limited processing capacity")
        sign, speech = divided_inputs()
        self.play(ReplacementTransform(top, sign), ReplacementTransform(bottom, speech),
                  Transform(selected, goal(9.65, 4.35, 0, 0)), run_time=2.60)
        self.at("reading a street sign")
        self.play(Indicate(sign, color=IVORY, scale_factor=1.10), run_time=1.20)
        self.at("answering a complicated question")
        turn_wave(self, speech[1], PURPLE, 3.72, 2.86, -0.89, 1.67, cycles=4, amplitude=0.30)
        self.finish()


class S03Headphones(SpokenScene):
    def construct(self):
        sign, speech = divided_inputs()
        outline = goal(9.65, 4.35, 0, 0)
        old_label = heading("Divided attention", TEAL)
        headset = headphones()
        self.add(tabletop(), schematic(), sign, speech, outline, old_label)
        self.at("to see what selection leaves out")
        self.play(FadeOut(old_label), FadeOut(outline), run_time=0.60)
        self.at("put on headphones", lead=1.15)
        self.play(FadeIn(headset, shift=DOWN * 0.27), FadeOut(sign), FadeOut(speech), run_time=1.75)
        self.at("two messages play at once")
        story, weather = ear_waves()
        self.play(FadeIn(story, shift=LEFT * 0.88), FadeIn(weather, shift=RIGHT * 0.88), run_time=2.50)
        self.at("dichotic listening")
        label = heading("Dichotic listening")
        self.play(FadeIn(label), run_time=0.50)
        self.at("repeat one message aloud")
        tabs = word_row()
        self.play(LaggedStart(*(FadeIn(tab, shift=point(tab.get_x() + 1.60, -1.25))
                                for tab in tabs), lag_ratio=0.58), run_time=2.72)
        self.at("this is called shadowing")
        shadow = heading("Shadowing")
        self.play(swap(label, shadow, 0.85), FadeIn(response_plate(0, -1.68)), run_time=0.85)
        self.at("listeners recall almost nothing")
        _, quiet = ear_waves(ignored=WEAK_PURPLE)
        self.play(Transform(weather, quiet.stretch(0.56, 1)), run_time=2.80)
        self.finish()


class S04EarlySelection(SpokenScene):
    def construct(self):
        headset = headphones()
        story, weather = ear_waves(ignored=WEAK_PURPLE)
        weather.stretch(0.56, 1)
        tabs = word_row()
        plate, label = response_plate(0, -1.68), heading("Shadowing")
        self.add(tabletop(), schematic(), headset, story, weather, plate, tabs, label)
        self.at("yet listeners readily notice")
        self.play(FadeOut(plate), FadeOut(tabs), FadeOut(label), run_time=0.7)
        self.at("ignored voice changes pitch", lead=0.55)
        _, high = ear_waves(cycles=7)
        self.play(Transform(weather, high), run_time=1.03)
        self.at("pitch is a physical feature")
        physical, meaning = stages()
        top = signal(TEAL, -4.64, TOP_LANE, 1.65)
        bottom = signal(PURPLE, -4.64, BOTTOM_LANE, 1.65, cycles=7)
        self.play(FadeOut(headset, shift=RIGHT * 0.6), ReplacementTransform(story, top),
                  ReplacementTransform(weather, bottom), FadeIn(physical), FadeIn(tracks()), run_time=2.08)
        self.at("early selection model")
        label = heading("Early selection")
        self.play(FadeIn(label), FadeIn(meaning), run_time=0.52)
        self.at("a strict filter", lead=0.56)
        gate = shutter(EARLY_GATE)
        self.play(GrowFromEdge(gate, DOWN), run_time=0.67)
        self.at("checks features like pitch")
        self.play(top.animate.move_to(point(-2.64, TOP_LANE)), bottom.animate.move_to(point(-2.64, BOTTOM_LANE)),
                  run_time=2.21, rate_func=linear)
        self.at("only the attended message")
        final, _ = filter_streams("early")
        self.play(top.animate.move_to(point(MEANING, TOP_LANE)), run_time=2.18, rate_func=linear)
        self.at("its words understood")
        self.play(Transform(top, final), run_time=1.13)
        self.play(Transform(bottom, filter_streams("early")[1]), run_time=0.43)
        self.finish()


class S05Attenuation(SpokenScene):
    def construct(self):
        physical, meaning, rail, gate, teal, purple = filter_picture("early")
        label = heading("Early selection")
        self.add(tabletop(), schematic(), physical, meaning, rail, gate, teal, purple, label)
        self.at("the attenuation model")
        dimmer = shutter(EARLY_GATE, "dimmer")
        new_label = heading("Attenuation")
        self.play(Transform(gate, dimmer), swap(label, new_label, 0.83), run_time=0.83)
        self.at("turns the ignored message down")
        weak = filter_streams("attenuation")[1]
        self.play(Transform(purple, weak), teal.animate.shift(RIGHT * 0.61), run_time=2.66, rate_func=linear)
        self.at("your own name", lead=0.44)
        lower_track = rail[1]
        self.play(FadeOut(lower_track), run_time=0.24)
        name = boxed_label("Your name", PURPLE, size=30, pad=0.18, fill_opacity=1).set_z_index(8)
        name.label.set_color(TABLE_INSET)
        name.move_to(point(-4.18, BOTTOM_LANE))
        self.play(FadeIn(name), run_time=0.33)
        self.at("can still get through")
        weak_ahead = signal(WEAK_PURPLE, 2.49, BOTTOM_LANE, 0.60, 0.34, 0.085, cycles=1)
        self.play(name.animate.move_to(point(0.82, BOTTOM_LANE)), Transform(purple, weak_ahead),
                  run_time=1.28, rate_func=linear)
        self.at("an important")
        breakthrough = boxed_label("May get through", IVORY, size=30, pad=0.14, stroke=0, fill_opacity=1)
        breakthrough.box.set_fill(TABLE_INSET)
        breakthrough.move_to(point(4.69, -1.44))
        self.play(FadeIn(breakthrough), run_time=0.52)
        self.at("limited processing capacity")
        self.play(FadeOut(name), FadeOut(breakthrough), run_time=0.50)
        self.play(FadeIn(lower_track), Transform(purple, weak), run_time=0.33)
        incoming = signal(TEAL, -4.64, TOP_LANE, 1.55)
        self.play(FadeIn(incoming), run_time=0.36)
        self.at("prioritizing one goal")
        self.play(incoming.animate.move_to(point(3.32, TOP_LANE)), run_time=2.95, rate_func=linear)
        self.at("out of awareness")
        self.play(FadeOut(incoming, shift=RIGHT * 0.45), teal.animate.move_to(point(RESPONSE, TOP_LANE)), run_time=0.65)
        self.finish()


class S06LateSelection(SpokenScene):
    def construct(self):
        physical, meaning, rail, gate, teal, purple = filter_picture("attenuation")
        old_label = heading("Attenuation")
        self.add(tabletop(), schematic(), physical, meaning, rail, gate, teal, purple, old_label)
        label = heading("Late selection")
        self.at("the late selection model")
        self.play(swap(old_label, label, 0.8), Transform(gate, shutter(EARLY_GATE)), run_time=0.80)
        self.at("moves the gate")
        self.play(gate.animate.shift(RIGHT * (LATE_GATE - EARLY_GATE)), FadeOut(teal), FadeOut(purple),
                  run_time=1.74)
        self.at("both messages are analyzed")
        teal = signal(TEAL, -4.64, TOP_LANE, 1.62)
        purple = signal(PURPLE, -4.64, BOTTOM_LANE, 1.61)
        self.play(FadeIn(teal), FadeIn(purple), run_time=0.37)
        self.play(teal.animate.move_to(point(MEANING, TOP_LANE)),
                  purple.animate.move_to(point(MEANING, BOTTOM_LANE)), run_time=2.42, rate_func=linear)
        self.at("only the relevant message")
        final_teal, final_purple = filter_streams("late")
        tabs = word_row(4.94, TOP_LANE)
        self.play(Transform(teal, final_teal), Transform(purple, final_purple), run_time=2.31, rate_func=linear)
        self.at("awareness and response")
        plate = response_plate(4.94, TOP_LANE)
        self.play(FadeOut(teal), FadeIn(plate),
                  LaggedStart(*(FadeIn(tab, shift=RIGHT * 0.30) for tab in tabs), lag_ratio=0.33), run_time=1.20)
        self.at("the point where the ignored message")
        blocked = signal(PURPLE, 2.39, BOTTOM_LANE, 0.92, 0.89, cycles=3)
        self.play(Transform(gate, shutter(LATE_GATE, emphasis=True)), Transform(purple, blocked), run_time=1.70)
        self.at("is the bottleneck")
        bottleneck = T("Bottleneck", 30, IVORY).move_to(point(LATE_GATE, -2.28))
        self.play(FadeIn(bottleneck), Transform(gate, shutter(LATE_GATE, marked=True)), run_time=0.58)
        self.at("the models put it")
        former = shutter(EARLY_GATE).set_opacity(0.58)
        self.play(FadeIn(former), Transform(purple, final_purple), run_time=0.77)
        self.play(FadeOut(former), FadeOut(bottleneck), Transform(gate, shutter(LATE_GATE)), run_time=1.17)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        physical, meaning, rail, gate, _, purple = filter_picture("late")
        previous_response = VGroup(response_plate(4.94, TOP_LANE), word_row(4.94, TOP_LANE))
        headset, story, weather, response = prediction_picture()
        self.add(tabletop(), schematic(), heading("Late selection"), physical, meaning, rail, gate,
                 purple, previous_response)
        self.at("try that late gate")
        self.play(FadeOut(physical, shift=RIGHT * 0.63), FadeOut(meaning, shift=LEFT * 0.70),
                  FadeOut(rail), FadeOut(purple), FadeOut(previous_response), run_time=0.84)
        self.play(FadeIn(headset), run_time=1.15)
        gate.set_z_index(1)
        self.at("the listener repeats the story")
        self.play(Create(story), run_time=1.12)
        self.play(LaggedStart(*(FadeIn(tab, shift=RIGHT * 0.26) for tab in response), lag_ratio=0.30), run_time=1.23)
        self.at("the weather report plays")
        weather.shift(RIGHT * 2.91)
        self.play(FadeIn(weather), run_time=1.07)
        self.at("the listener says nothing")
        self.play(weather.animate.shift(LEFT * 1.41), run_time=2.61, rate_func=linear)
        self.at("were the ignored words analyzed")
        self.play(FadeIn(prediction_question()), run_time=0.48)
        self.play(weather.animate.shift(LEFT * 1.50), run_time=2.85, rate_func=rate_functions.ease_in_quad)
        self.finish()


class S08PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(tabletop(), schematic(), heading("Late selection"), shutter(LATE_GATE, "late").set_z_index(1),
                 *prediction_picture(), prediction_question())
        self.wait(4.5)


class S09Reveal(SpokenScene):
    def construct(self):
        headset, story, weather, response = prediction_picture()
        question = prediction_question()
        physical, meaning, rail, gate, _, _ = filter_picture("late")
        label = heading("Late selection")
        self.add(tabletop(), schematic(), label, gate.set_z_index(1), headset, story, weather, response, question)
        self.at("yes")
        self.play(FadeOut(question), FadeOut(headset, shift=UP * 0.55), run_time=0.50)
        teal = signal(TEAL, -4.64, TOP_LANE, 1.62)
        purple = signal(PURPLE, -4.64, BOTTOM_LANE, 1.61)
        self.play(ReplacementTransform(story, teal), ReplacementTransform(weather, purple), run_time=1.63)
        self.at("under late selection")
        self.play(FadeIn(rail), FadeIn(physical, shift=LEFT * 0.49), FadeIn(meaning, shift=RIGHT * 0.43), run_time=1.02)
        gate.set_z_index(6)
        self.at("the weather report is analyzed")
        self.play(teal.animate.move_to(point(MEANING, TOP_LANE)), purple.animate.move_to(point(MEANING, BOTTOM_LANE)),
                  run_time=2.63, rate_func=linear)
        self.at("it loses out")
        self.play(Transform(purple, filter_streams("late")[1]), Transform(gate, shutter(LATE_GATE, emphasis=True)),
                  teal.animate.move_to(point(3.17, TOP_LANE)), run_time=1.44, rate_func=linear)
        self.at("selects a response")
        self.play(FadeOut(teal, shift=RIGHT * 1.01), run_time=1.18)
        self.at("what they repeat")
        self.play(GrowFromEdge(response_plate(4.68, TOP_LANE), LEFT), run_time=1.34)
        self.at("it leaves open how much")
        self.play(Transform(gate, shutter(LATE_GATE)),
                  purple.animate.set_opacity(0.38), FadeOut(meaning), run_time=2.13)
        self.finish()


def court():
    screen = rect(12.02, 5.49, 0, -0.16, GLASS, IVORY, 0.18, stroke=4)
    floor = polygon([(-5.96, -2.83), (5.96, -2.83), (5.96, -0.84), (-5.96, -0.84)], "#73605B")
    center = line((0, -0.85), (0, -2.76), "#A89380", 2.5)
    line_mark = Ellipse(width=2.73, height=0.63, stroke_color="#A89380", stroke_width=2.5)
    line_mark.move_to(point(0, -1.62))
    return VGroup(screen, floor, center, line_mark)


def player(x, facing):
    body_x = x + 0.08 * facing
    legs = VGroup(line((x - 0.18, -0.72), (x - 0.46, -1.62), "#34445B", 20),
                  line((x + 0.18, -0.72), (x + 0.44, -1.62), "#34445B", 20),
                  line((x - 0.62, -1.63), (x - 0.34, -1.63), IVORY, 6),
                  line((x + 0.30, -1.63), (x + 0.60, -1.63), IVORY, 6))
    jersey = polygon([(x - 0.41, -0.76), (x + 0.41, -0.76), (x + 0.49, 0.48),
                      (x + 0.24, 0.65), (x - 0.24, 0.65), (x - 0.49, 0.48)], IVORY)
    collar = Arc(radius=0.19, start_angle=PI, angle=PI, arc_center=point(x, 0.65),
                 stroke_color="#718D9F", stroke_width=3)
    arms = VGroup(line((body_x + 0.32 * facing, 0.36), (body_x + 0.84 * facing, 1.02), IVORY, 14),
                  line((body_x - 0.29 * facing, 0.30), (body_x + 0.48 * facing, 0.74), "#CFBBA8", 13))
    return VGroup(legs, jersey, collar, arms, circle(0.34, x, 1.00, IVORY)).set_z_index(3)


def basketball(x, y):
    ball = circle(0.26, x, y, "#A77255", IVORY, 2)
    seams = VGroup(line((x - 0.195, y - 0.16), (x + 0.195, y + 0.16), WOOD_EDGE, 2),
                   Arc(radius=0.24, start_angle=0.56, angle=2.02, arc_center=point(x + 0.03, y - 0.15),
                       stroke_color=WOOD_EDGE, stroke_width=2))
    return VGroup(ball, seams).set_z_index(4)


def pass_ball(scene, ball, start, end, length):
    scene.play(UpdateFromAlphaFunc(ball, lambda m, a: m.become(
        basketball(interpolate(start, end, a), 1.06 + 0.91 * 4 * a * (1 - a)))),
        run_time=length, rate_func=linear)


def umbrella_carrier(x, stride=0):
    """Distinct, plainly visible unexpected figure in front of the pass task."""
    coat = "#6C6676"
    legs = VGroup(line((-0.12, -1.49), (-0.27 - stride, -2.50), IVORY, 12),
                  line((0.19, -1.49), (0.33 + stride, -2.50), IVORY, 12))
    torso = rect(0.85, 1.08, 0, -1.08, coat, AMBER, 0.24, stroke=3.8)
    head = circle(0.29, 0.09, -0.23, IVORY, AMBER, 3)
    shaft = line((0.39, 0.78), (0.26, -0.99), IVORY, 4)
    arm = line((0.21, -0.77), (0.46, -0.53), IVORY, 11)
    dome = Arc(radius=1.05, start_angle=0, angle=PI, arc_center=point(0.40, 0.74),
               stroke_color=AMBER, stroke_width=5, fill_color=IVORY, fill_opacity=1)
    brim = line((-0.65, 0.74), (1.45, 0.74), AMBER, 5)
    ribs = VGroup(line((0.36, 1.72), (-0.13, 0.76), "#A69384", 2.2),
                  line((0.46, 1.72), (0.95, 0.76), "#A69384", 2.2))
    return VGroup(legs, torso, head, shaft, arm, dome, brim, ribs).shift(RIGHT * x).set_z_index(7)


NOTICED = 54
MISSED = 100 - NOTICED


def study_bar():
    width = 9.65
    left = -width / 2
    noticed_width = width * NOTICED / 100
    missed_width = width * MISSED / 100
    return (rect(width, 0.96, 0, 1.27, WOOD_EDGE),
            rect(noticed_width, 0.96, left + noticed_width / 2, 1.27, IVORY),
            rect(missed_width, 0.96, left + noticed_width + missed_width / 2, 1.27, AMBER))


def study_numbers():
    """Pooled noticing reported in the lesson; calculate its complement."""
    number = M(f"{NOTICED}%", 69, IVORY)
    verb = T("noticed", 39, IVORY)
    VGroup(number, verb).arrange(RIGHT, buff=0.34).move_to(point(0, -0.14))
    terms = VGroup(M("100%", 57, IVORY), M("−", 57, IVORY), M(f"{NOTICED}%", 57, IVORY),
                   M("=", 57, IVORY), T("missed", 41, AMBER)).arrange(RIGHT, buff=0.31).move_to(point(0, -0.14))
    result = M(f"{MISSED}%", 65, AMBER).move_to(terms[-1])
    result_label = T("Missed", 33, IVORY).next_to(result, DOWN, buff=0.30)
    return number, verb, terms, result, result_label


class S10Basketball(SpokenScene):
    def construct(self):
        surface = tabletop()
        physical, _, rail, gate, _, purple = filter_picture("late")
        purple.set_opacity(0.38)
        response = VGroup(response_plate(4.68, TOP_LANE), prediction_picture()[-1])
        previous_label = heading("Late selection")
        stage_frame = court()
        self.add(surface, schematic(), physical, rail, gate, purple, response, previous_label)
        self.at("now test awareness through sight")
        self.play(FadeOut(physical), FadeOut(gate), FadeOut(purple),
                  FadeOut(response), FadeOut(previous_label), run_time=0.50)
        self.play(ReplacementTransform(rail, stage_frame), run_time=0.85)
        team = VGroup(player(-3.89, 1), player(3.89, -1))
        ball = basketball(-2.94, 1.06)
        self.play(FadeIn(team), FadeIn(ball), run_time=0.73)
        self.at("viewers count one team's")
        outline = goal(10.48, 4.48, 0, 0.08).set_z_index(2)
        self.play(Create(outline), run_time=0.55)
        pass_ball(self, ball, -2.94, 2.94, 2.36)
        self.at("an unexpected figure")
        figure = umbrella_carrier(-4.68)
        self.play(FadeIn(figure, shift=RIGHT * 0.44), run_time=0.34)
        self.play(AnimationGroup(
            UpdateFromAlphaFunc(figure, lambda m, a: m.become(
                umbrella_carrier(interpolate(-4.68, 4.43, a), 0.24 * np.sin(TAU * 3 * a)))),
            UpdateFromAlphaFunc(ball, lambda m, a: m.become(
                basketball(interpolate(2.94, -2.94, a), 1.06 + 0.91 * 4 * a * (1 - a)))),
            lag_ratio=0), run_time=4.04, rate_func=linear)
        self.at("across the study")
        self.play(FadeOut(outline), FadeOut(team), FadeOut(ball), FadeOut(figure),
                  Transform(stage_frame, rect(12.02, 5.49, 0, -0.16, GLASS, IVORY, 0.18, stroke=4)),
                  run_time=0.77)
        self.at("54 % noticed")
        number, verb, terms, result, result_label = study_numbers()
        bar_track, noticed_bar, missed_bar = study_bar()
        self.play(FadeIn(number, shift=UP * 0.21), FadeIn(bar_track), GrowFromEdge(noticed_bar, LEFT), run_time=0.69)
        self.at("noticed it")
        self.play(FadeIn(verb), run_time=0.42)
        self.at("subtract that from")
        self.play(FadeOut(verb), run_time=0.35)
        self.at("100 % to find")
        self.play(Transform(number, terms[2]), run_time=0.32)
        self.play(FadeIn(VGroup(terms[0], terms[1], terms[3], terms[4])), run_time=0.85)
        self.at("46 % missed")
        self.play(swap(terms[4], result, 0.84), GrowFromEdge(missed_bar, LEFT), run_time=0.84)
        self.play(FadeIn(result_label), run_time=0.44)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        surface = tabletop()
        tag = schematic()
        screen = rect(12.02, 5.49, 0, -0.16, GLASS, IVORY, 0.18, stroke=4)
        _, _, terms, result, result_label = study_numbers()
        equation = VGroup(terms[0], terms[1], terms[2], terms[3], result, result_label)
        bar = VGroup(*study_bar())
        self.add(surface, tag, screen, bar, equation)
        shell, table = cafe_shell(), cafe_table()
        self.at("missing a visible event")
        self.play(FadeOut(equation), FadeOut(tag), FadeOut(bar), run_time=0.42)
        self.play(FadeOut(surface), FadeOut(screen), FadeIn(shell), FadeIn(table), run_time=0.85)
        self.at("another task holds your focus")
        person = walker(-1.83, active=True)
        self.play(FadeIn(person, shift=RIGHT * 0.33), run_time=0.58)
        label = T("Inattentional blindness", 38, IVORY, font=TITLE_FONT).move_to(point(-0.43, 2.87))
        matte = rect(label.width + 0.52, 0.54, 0, 0, BG, radius=0.12).move_to(label).set_z_index(7)
        label.set_z_index(8)
        self.at("inattentional blindness")
        self.play(FadeIn(matte), FadeIn(label), run_time=0.60)
        self.at("that explains the sign")
        self.play(Indicate(shell[-1], color=AMBER, scale_factor=1.06),
                  FadeOut(person, shift=RIGHT * 0.65), run_time=1.53)
        self.at("friend's story gets priority")
        story, _ = cafe_speech()
        self.play(FadeOut(label), FadeOut(matte), Create(story), run_time=1.54)
        self.at("at the café table")
        turn_wave(self, story, TEAL, 1.83, 1.21, 0.63, 1.61, cycles=2.2, amplitude=0.20)
        self.at("on the sidewalk")
        person = walker(-1.88, active=True)
        self.play(FadeOut(story), FadeIn(person), run_time=0.72)
        self.at("the text gets priority")
        walk_past(self, person, -1.88, 4.47, 3.35, active=True)
        self.finish()


class S12End(EndCard):
    LINE = "Focusing on one goal can leave other things unnoticed."
