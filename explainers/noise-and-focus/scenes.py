"""Many Sounds, One Focus.

Colour map: BLUE is steady sound, RED (coral) is competing speech,
GOLD is a salient cue, TEAL is the chosen voice or task. Grey is furniture;
warm neutral tones are the listener. Wave envelopes are schematic, with no
quantitative scale or implied recording.
"""

from bp_parts import *
from layout_check import Checker


WALL = "#1B2636"
FLOOR = "#2D3B4E"
TABLE = "#ADBCC9"
TABLE_FRONT = "#697F94"
PAPER = "#F4F7FA"
INK = "#192838"
SKIN = "#EAB891"
HAIR = "#533C3A"
SHIRT = "#748CA9"

FAN = np.array([-5.0, 1.04, 0])
RADIO = np.array([4.93, 0.94, 0])
TIMER = np.array([3.65, 2.13, 0])
HEAD = np.array([0.0, 1.12, 0])
VOICE = np.array([3.48, -0.05, 0])
PAGE = np.array([0.0, -1.60, 0])
NAMES = "own name"


def point(x, y):
    return np.array([x, y, 0.0])


def slab(width, height, center, color, radius=0.12):
    return RoundedRectangle(
        width=width, height=height, corner_radius=radius, stroke_width=0,
        fill_color=color, fill_opacity=1,
    ).move_to(center)


def oval(width, height, center, color):
    return Ellipse(width=width, height=height, stroke_width=0,
                   fill_color=color, fill_opacity=1).move_to(center)


def line(start, end, color, width=4):
    return Line(start, end, stroke_width=width, color=color).set_cap_style(CapStyleType.ROUND)


def listener():
    shirt = slab(1.86, 1.34, point(0, -0.14), SHIRT, 0.47)
    neck = slab(0.52, 0.59, point(0, 0.47), SKIN)
    hair = oval(1.49, 1.55, HEAD + UP * 0.13, HAIR)
    face = oval(1.29, 1.38, HEAD + DOWN * 0.08, SKIN)
    ears = VGroup(*[oval(0.30, 0.41, HEAD + side * 0.62, SKIN) for side in (LEFT, RIGHT)])
    fringe = ArcBetweenPoints(point(-0.61, 1.47), point(0.52, 1.61), angle=-0.67)
    fringe.set_stroke(HAIR, 12).set_cap_style(CapStyleType.ROUND)
    eyes = VGroup(*[Dot(HEAD + side * 0.22 + DOWN * 0.08, radius=0.047, color=INK)
                    for side in (LEFT, RIGHT)])
    smile = ArcBetweenPoints(point(-0.12, 0.84), point(0.12, 0.84), angle=1.12)
    smile.set_stroke(HAIR, 2.5)
    return VGroup(shirt, neck, hair, ears, face, fringe, eyes, smile).set_z_index(4)


def fan_blades():
    blades = VGroup()
    for angle in (0, TAU / 3, 2 * TAU / 3):
        blade = oval(0.27, 0.61, FAN + UP * 0.33, BLUE)
        blade.rotate(-0.32, about_point=FAN + UP * 0.33)
        blades.add(blade.rotate(angle, about_point=FAN))
    return blades.set_z_index(3)


def radio_unit():
    cabinet = slab(1.46, 0.84, RADIO, "#603C45")
    grille = VGroup(*[line(RADIO + point(-0.48, dy), RADIO + point(0.04, dy), RED, 2.8)
                      for dy in (-0.20, -0.07, 0.06, 0.19)])
    knob = Dot(RADIO + point(0.40, 0.08), radius=0.14, color=RED)
    antenna = line(RADIO + point(0.35, 0.38), RADIO + point(0.62, 0.72), RED, 2.7)
    return VGroup(cabinet, grille, knob, antenna).set_z_index(3)


def voice_figure():
    body = slab(0.92, 0.58, VOICE + DOWN * 0.18, "#22616D", 0.24)
    head = oval(0.56, 0.59, VOICE + UP * 0.39, TEAL)
    mouth = ArcBetweenPoints(VOICE + point(-0.20, 0.31), VOICE + point(-0.04, 0.31), angle=0.85)
    mouth.set_stroke(INK, 2.5)
    return VGroup(body, head, mouth).set_z_index(6)


def paper_sheet():
    sheet = slab(2.86, 1.36, PAGE, PAPER)
    positions = [(-0.97, 0.31), (-0.41, -0.26), (0.24, 0.29), (0.92, -0.21)]
    numbers = VGroup(*[M(str(n), 29, INK).move_to(PAGE + point(x, y))
                       for n, (x, y) in enumerate(positions, 1)])
    return VGroup(sheet, numbers).set_z_index(5)


def pencil():
    tip = PAGE + point(-0.97, 0.04)
    shaft = line(tip + point(-0.16, -0.12), tip + point(-0.68, -0.51), "#A65B39", 11)
    nib = Polygon(tip, tip + point(-0.18, -0.065), tip + point(-0.11, -0.17),
                  stroke_width=0, fill_color=INK, fill_opacity=1)
    return VGroup(shaft, nib).set_z_index(6)


def focus(target=PAGE, spread=None):
    origin = HEAD + point(0.49, -0.43)
    if spread is None:
        spread = 0.94 if np.array_equal(target, PAGE) else 0.54
    delta = target - origin
    perpendicular = np.array([-delta[1], delta[0], 0]) / np.linalg.norm(delta)
    return Polygon(origin, target + perpendicular * spread, target - perpendicular * spread,
                   stroke_color=TEAL, stroke_width=3.2, stroke_opacity=0.91,
                   fill_color=TEAL, fill_opacity=0.34).set_z_index(4.5)


class Kitchen:
    """The same room, sources, child and tabletop in every scene."""

    def __init__(self):
        wall = slab(12.65, 5.73, point(0, -0.17), WALL, 0.24)
        floor = slab(12.35, 0.91, point(0, -2.46), FLOOR, 0.16)
        counter_body = slab(11.94, 0.81, point(0, 0.13), "#314357")
        counter_top = slab(12.04, 0.15, point(0, 0.56), "#566B7F", 0.07)
        shelf = slab(2.12, 0.13, TIMER + DOWN * 0.48, "#566B7F", 0.06)
        apron = slab(9.55, 1.07, point(0, -2.33), TABLE_FRONT, 0.18)
        surface = slab(10.10, 1.56, point(0, -1.55), TABLE, 0.24)
        legs = VGroup(slab(0.31, 0.57, point(-4.26, -2.72), TABLE_FRONT),
                      slab(0.31, 0.57, point(4.26, -2.72), TABLE_FRONT))
        self.room = VGroup(wall, floor, counter_body, counter_top, shelf, legs, apron)
        self.table = surface.set_z_index(2)
        self.child = listener()
        self.page = paper_sheet()

        self.blades = fan_blades()
        shroud = Circle(radius=0.78, color=BLUE, stroke_width=3.5,
                        fill_color="#254657", fill_opacity=1).move_to(FAN)
        stand = slab(0.69, 0.13, FAN + DOWN * 0.79, BLUE, 0.06)
        hub = Dot(FAN, radius=0.105, color=TEXT)
        self.fan = VGroup(stand, shroud, self.blades, hub).set_z_index(3)
        self.radio = radio_unit()

        case = slab(1.06, 0.73, TIMER, "#745A30", 0.19)
        face = Circle(radius=0.28, fill_color="#253348", fill_opacity=1, stroke_color=GOLD,
                      stroke_width=3).move_to(TIMER)
        hand = line(TIMER, TIMER + point(0.10, 0.14), GOLD, 3.5)
        self.timer = VGroup(case, face, hand).set_z_index(3)
        self.voice = voice_figure()

    def mount(self, scene, *, page=False, speaker=False, spinning=False, paper_focus=False):
        scene.add(self.room, self.table, self.child, self.fan, self.radio, self.timer)
        if page:
            scene.add(self.page)
        if speaker:
            scene.add(self.voice)
        if spinning:
            self.spin()
        if paper_focus:
            scene.add(focus())

    def spin(self):
        self.blades.add_updater(lambda blades, dt: blades.rotate(-2.15 * dt, about_point=FAN))

    def stop(self):
        self.blades.clear_updaters()


class SoundWave(VMobject):
    """A smooth steady ribbon or moving speech packets, computed from analytic envelopes."""

    def __init__(self, kind, opacity=1, moving=True):
        super().__init__(stroke_width=0, fill_color={"steady": BLUE, "radio": RED, "voice": TEAL}[kind],
                         fill_opacity=opacity)
        self.kind = kind
        self.phase = 0
        lo, hi = (-4.25, 4.23) if kind == "steady" else (0.69, 4.31 if kind == "radio" else 3.38)
        self.x = np.linspace(lo, hi, 111)
        self.set_z_index(2 if kind == "voice" else 1)
        self.flow(0)
        if moving:
            self.add_updater(lambda ribbon, dt: ribbon.flow(dt))

    def flow(self, dt):
        self.phase += dt
        x = self.x
        t = self.phase
        edge = np.clip(np.minimum(x - x[0], x[-1] - x) / 0.33, 0, 1)
        if self.kind == "steady":
            phase = 3.3 * (x - t * 1.25)
            mid = 1.04 + 0.105 * np.sin(phase)
            half = (0.095 + 0.05 * (1 + np.cos(phase)) / 2) * edge
        else:
            phase = 5.4 * (x + t * (1.32 if self.kind == "radio" else 1.02))
            envelope = (0.28 + 0.72 * (0.5 + 0.5 * np.sin(phase * 0.42)) ** 2)
            if self.kind == "radio":
                mid = 1.12 + 0.58 * envelope * np.sin(phase) + 0.13 * np.sin(phase * 2)
            else:
                mid = 0.85 - 0.13 * (x - 1.4) + 0.33 * envelope * np.sin(phase + 1.8)
            half = (0.082 + 0.145 * envelope) * edge
        top = np.column_stack((x, mid + half, np.zeros_like(x)))
        bottom = np.column_stack((x[::-1], (mid - half)[::-1], np.zeros_like(x)))
        self.set_points_as_corners(np.vstack((top, bottom, top[:1])))
        return self


def named_source(text, source, color):
    return place_label(T(text, 30, color), source, dirs=(UP,), buff=0.19).set_z_index(8)


def sound_label(text, x, color, y=2.39):
    return T(text, 32, color, weight=BOLD).move_to(point(x, y)).set_z_index(8)


def ear_icon(center):
    outline = VMobject(stroke_color=TEXT, stroke_width=6)
    outline.set_points_smoothly([
        point(-0.30, 0.03), point(-0.30, 0.40), point(0.02, 0.55), point(0.34, 0.33),
        point(0.33, -0.02), point(0.11, -0.26), point(0.05, -0.46), point(-0.19, -0.43),
    ])
    inner = ArcBetweenPoints(point(-0.11, 0.10), point(0.17, 0.15), angle=-2.5)
    inner.set_stroke(TEXT, 4)
    return VGroup(outline, inner).move_to(center).set_z_index(6)


def open_eye(center):
    corner_l, corner_r = center + LEFT * 0.55, center + RIGHT * 0.55
    top = ArcBetweenPoints(corner_l, corner_r, angle=-1.26).set_stroke(TEXT, 5)
    bottom = ArcBetweenPoints(corner_l, corner_r, angle=1.22).set_stroke(TEXT, 5)
    return VGroup(top, bottom, Dot(center, radius=0.11, color=TEXT)).set_z_index(6)


def beep(scene, *, duration=1.20, reaction=None):
    """One travelling schematic pulse, with the same initial amplitude on replay."""
    ring = Circle(radius=0.39, stroke_width=8, color=GOLD, fill_color=GOLD,
                  fill_opacity=0.12).move_to(TIMER).set_z_index(5)
    scene.play(FadeIn(ring, scale=0.52), run_time=0.20)
    travel = ring.animate.move_to(HEAD + point(0.68, 0.09)).scale(1.45).set_stroke(opacity=0.35)
    motion = AnimationGroup(travel, reaction, lag_ratio=0.63) if reaction else travel
    scene.play(motion, run_time=duration - 0.40, rate_func=linear)
    scene.play(FadeOut(ring), run_time=0.20)


def prediction():
    card = question_card("Sudden beep: fade or pull?", ("fades back", "pulls focus"),
                         y=3.56, color=GOLD, size=34, chip_size=26)
    card.question.set_x(0)
    chip_height = max(label.height for _, label in card.chips) + 0.13
    markers = VGroup()
    for option in card.chips:
        box, _ = option
        box.stretch_to_fit_height(chip_height)
        marker = Circle(radius=0.11, stroke_color=TEXT, stroke_width=2.6)
        markers.add(marker.next_to(option, LEFT, buff=0.15))
    choices = VGroup(*[VGroup(marker, option) for marker, option in zip(markers, card.chips)])
    choices.arrange(RIGHT, buff=0.46).move_to(point(0, 3.02))
    return card.question, choices, markers[1]


def prediction_room(scene, *, moving):
    room = Kitchen()
    room.mount(scene, page=True, spinning=moving)
    hum = SoundWave("steady", opacity=0.49, moving=moving)
    scene.add(hum)
    return room, hum


def level_indicator():
    level = ValueTracker(0.47)
    center = point(3.26, -1.53)
    plate = slab(3.28, 1.40, center, WALL)
    track_at = center + UP * 0.09
    track = slab(1.90, 0.18, track_at, "#455568", 0.08)

    def fill():
        width = 1.88 * level.get_value()
        return slab(width, 0.14, track.get_left() + RIGHT * (width / 2 + 0.01),
                    TEXT, 0.06)

    tag = T("schematic", 24, TEXT).move_to(center + DOWN * 0.30)
    return VGroup(plate, track, always_redraw(fill), tag).set_z_index(6)


def pacing_indicator():
    center = point(3.29, -1.60)
    plate = slab(3.15, 1.18, center, WALL)
    slower = T("slower?", 28, TEXT).move_to(center + LEFT * 0.78 + UP * 0.22)
    same = T("same?", 28, TEXT).move_to(center + RIGHT * 0.79 + UP * 0.22)
    pointer = Triangle(stroke_width=0, fill_color=TEAL, fill_opacity=1).scale(0.13)
    pointer.move_to(center + DOWN * 0.23)
    return VGroup(plate, slower, same).set_z_index(6), pointer.set_z_index(7)


def baseline_timer(progress):
    center = point(3.25, -1.54)
    plate = slab(3.17, 1.36, center, WALL)
    track = slab(2.75, 0.53, center + DOWN * 0.24, "#243043")

    def fill():
        width = 0.21 + 2.46 * progress.get_value()
        return slab(width, 0.47, track.get_left() + RIGHT * (0.04 + width / 2),
                    GOLD, 0.10)

    label = T("quiet baseline", 30, TEXT).move_to(center + UP * 0.28)
    return VGroup(plate, track, always_redraw(fill), label).set_z_index(6)


def walking_icon():
    hip = point(2.35, -1.50)
    head = Dot(hip + point(0.1, 0.56), radius=0.125, color=INK)
    chest = hip + point(0.08, 0.38)
    stride = VGroup(head, line(hip, chest, INK), line(chest, hip + point(0.33, 0.15), INK),
                    line(chest, hip + point(-0.20, 0.21), INK),
                    line(hip, hip + point(-0.23, -0.31), INK),
                    line(hip, hip + point(0.24, -0.29), INK))
    sidewalk = line(point(2.15, -1.83), point(4.85, -1.83), GOLD, 4)
    return stride.set_z_index(7), sidewalk.set_z_index(6)


def room_speaker():
    center = point(3.44, -1.58)
    body = slab(0.86, 0.77, center, "#35495E", 0.19)
    grille = VGroup(*[line(center + point(-0.23, y), center + point(0.23, y), TEXT, 2)
                      for y in (-0.16, -0.04, 0.08)])
    arcs = VGroup(*[Arc(radius=r, start_angle=-0.72, angle=1.44, arc_center=center + RIGHT * 0.28,
                        stroke_color=TEAL, stroke_width=4) for r in (0.35, 0.56, 0.77)])
    return VGroup(body, grille).set_z_index(6), arcs.set_z_index(6)


def no_headphones():
    c = point(-3.35, -1.32)
    band = Arc(radius=0.36, start_angle=0, angle=PI, arc_center=c, stroke_color=INK, stroke_width=5)
    cups = VGroup(*[slab(0.18, 0.29, c + d * 0.35 + DOWN * 0.13, INK, 0.06)
                    for d in (LEFT, RIGHT)])
    cross = line(c + point(-0.45, -0.32), c + point(0.40, 0.42), RED, 5)
    mark = VGroup(band, cups, cross).set_z_index(6)
    label = T("no headphones", 28, INK).next_to(mark, DOWN, buff=0.11).set_z_index(6)
    return VGroup(mark, label)


class S00Hook(SpokenScene):
    def construct(self):
        room = Kitchen()
        room.mount(self, spinning=True)
        self.add(scope_tag(size=28, color=TEXT))
        hum = SoundWave("steady", opacity=0.78)
        talk = SoundWave("radio", opacity=0.88)
        fan_name = named_source("fan", room.fan, BLUE)
        radio_name = named_source("radio", room.radio, RED)
        timer_name = named_source("timer", room.timer, GOLD)

        self.at("a fan hums")
        self.play(FadeIn(hum), run_time=0.60)
        self.play(FadeIn(fan_name), FadeIn(talk), run_time=0.43)
        self.at("radio talks")
        self.play(FadeIn(radio_name), run_time=0.48)
        self.at("does every background")
        question = T("?", 82, TEAL, weight=BOLD).move_to(point(0.02, 2.40)).set_z_index(8)
        self.play(GrowFromCenter(question), run_time=1.12)
        self.at("steady noise speech")
        self.play(hum.animate.set_fill(opacity=0.97), talk.animate.set_fill(opacity=1), run_time=1.12)
        self.at("sudden beeps")
        self.play(FadeIn(timer_name), run_time=0.38)
        beep(self)
        self.at("yet focus still")
        beam = focus()
        self.play(FadeOut(question), FadeIn(room.page), GrowFromPoint(beam, HEAD), run_time=0.77)
        self.play(FadeOut(fan_name), FadeOut(radio_name), FadeOut(timer_name), run_time=0.45)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Noise and Focus"
    TITLE = "Many Sounds, One Focus"

    def construct(self):
        room = Kitchen()
        room.mount(self, page=True, spinning=True, paper_focus=True)
        self.add(SoundWave("steady"), SoundWave("radio"), scope_tag(size=28, color=TEXT))
        title = T(self.TITLE, 49, TEXT, font=TITLE_FONT).move_to(point(0, 3.32)).set_z_index(8)
        self.play(FadeIn(title, shift=UP * 0.10), run_time=0.32)
        self.wait(self.narration_s - 0.32)


class S02SelectiveAttention(SpokenScene):
    def construct(self):
        room = Kitchen()
        room.mount(self, page=True, spinning=True)
        hum, talk = SoundWave("steady", 0.67), SoundWave("radio", 0.77)
        beam = focus()
        self.add(hum, talk, beam)

        eye_center = point(-2.35, 1.76)
        eye, ear = open_eye(eye_center), ear_icon(point(1.51, 1.52))
        lid = ArcBetweenPoints(eye_center + LEFT * 0.55, eye_center + RIGHT * 0.55, angle=0.95)
        lid.set_stroke(TEXT, 6).set_z_index(6)
        self.at("eyes have lids")
        self.play(FadeIn(eye), run_time=0.48)
        self.play(ReplacementTransform(eye, lid), run_time=0.46)
        self.at("but ears do")
        self.play(FadeOut(lid), Create(ear), run_time=0.78)
        self.at("ears stay open")
        label = sound_label("ears stay open", -2.24, TEXT, y=2.35)
        self.play(FadeIn(label), run_time=0.55)
        self.at("catch nearby sound")
        self.play(hum.animate.set_fill(opacity=1), talk.animate.set_fill(opacity=1), run_time=1.42)
        self.at("choosing one job")
        self.play(FadeOut(ear), FadeOut(label), FadeIn(room.voice), run_time=0.68)
        self.at("voice while other")
        self.play(Transform(beam, focus(VOICE)), hum.animate.set_fill(opacity=0.43),
                  talk.animate.set_fill(opacity=0.43), run_time=1.06)
        self.at("selective attention")
        title = sound_label("selective attention", 0, TEAL, y=3.16)
        self.play(FadeIn(title), run_time=0.62)
        self.at("following a friend's")
        self.play(FadeIn(SoundWave("voice")), run_time=0.82)
        self.finish()


class S03SteadySound(SpokenScene):
    def construct(self):
        room = Kitchen()
        room.mount(self, page=True, speaker=True, spinning=True)
        hum, talk, voice = SoundWave("steady", 0.43), SoundWave("radio", 0.43), SoundWave("voice")
        self.add(hum, talk, voice, focus(VOICE))

        self.at("as sounds reach")
        self.play(voice.animate.set_fill(opacity=0.28), run_time=1.50)
        self.at("their patterns matter")
        self.play(FadeOut(talk), FadeOut(voice), run_time=1.2)
        self.at("start with a steady")
        self.play(hum.animate.set_fill(opacity=1), run_time=1.05)
        steady = sound_label("steady sound", -2.61, BLUE)
        self.at("humming fan")
        self.play(FadeIn(steady), run_time=0.56)
        self.at("because it stays")
        self.play(hum.animate.set_fill(opacity=0.78), run_time=1.66)
        self.at("attention often tunes")
        self.play(hum.animate.set_fill(opacity=0.49), FadeOut(steady), run_time=1.58)
        self.at("against that flat")
        voice = SoundWave("voice")
        self.play(FadeIn(voice), run_time=1.02)
        self.at("voice can stand")
        self.play(FadeIn(sound_label("one voice", 1.76, TEAL, y=2.35)), run_time=0.57)
        self.finish()


class S04TalkingVoice(SpokenScene):
    def construct(self):
        room = Kitchen()
        room.mount(self, page=True, speaker=True, spinning=True)
        hum, voice = SoundWave("steady", 0.49), SoundWave("voice")
        beam = focus(VOICE)
        title = sound_label("one voice", 1.76, TEAL, y=2.35)
        self.add(hum, voice, beam, title)

        self.at("now swap that")
        gauge = level_indicator()
        self.play(FadeOut(title), FadeIn(gauge), run_time=0.52)
        self.at("that steady hum")
        room.stop()
        radio = SoundWave("radio", 0.90)
        self.play(ReplacementTransform(hum, radio), run_time=1.25)
        self.at("same gentle volume")
        same = sound_label("same gentle volume", 0, TEXT, y=3.16)
        self.play(FadeIn(same), run_time=0.69)
        self.at("overlapping speech")
        self.play(FadeOut(gauge), FadeOut(same), radio.animate.set_fill(opacity=1), run_time=0.75)
        overlap = sound_label("overlapping voices", 0, TEXT, y=3.16)
        self.at("can cover words")
        self.play(FadeIn(overlap), voice.animate.set_fill(opacity=0.64), run_time=0.83)
        self.at("pull on attention")
        self.play(Transform(beam, focus(VOICE * 0.82 + RADIO * 0.18)), run_time=0.74)
        self.at("harder to separate")
        self.play(voice.animate.set_fill(opacity=0.82), run_time=1.30)
        self.at("ears catch many")
        self.play(FadeOut(overlap), run_time=0.59)
        self.at("focus picks 1 target")
        self.play(Transform(beam, focus(VOICE)), voice.animate.set_fill(opacity=1), run_time=1.13)
        self.at("sounds compete unequally")
        self.play(radio.animate.set_fill(opacity=0.90), run_time=0.96)
        self.finish()


class S05VisibleTask(SpokenScene):
    def construct(self):
        room = Kitchen()
        room.mount(self, page=True, speaker=True)
        radio, voice = SoundWave("radio", 0.90), SoundWave("voice")
        beam = focus(VOICE)
        self.add(radio, voice, beam)

        self.at("competition also depends")
        self.play(FadeOut(voice), FadeOut(room.voice), Transform(beam, focus()), run_time=1.36)
        self.at("numbers stay visible")
        pen = pencil().shift(LEFT * 0.30)
        self.play(FadeIn(pen, shift=RIGHT * 0.13), run_time=0.56)
        self.at("your child does")
        self.play(pen.animate.shift(RIGHT * 0.30), run_time=1.40)
        self.at("path stays in sight")
        label = sound_label("path stays in sight", 0, TEAL, y=-3.39)
        self.play(FadeIn(label), run_time=0.56)
        self.at("a talking voice")
        indicator, marker = pacing_indicator()
        self.play(FadeIn(indicator), FadeIn(marker), run_time=0.52)
        self.at("may or may")
        center = marker.get_center()
        self.play(marker.animate.move_to(center + LEFT * 0.53), run_time=0.42)
        self.play(marker.animate.move_to(center + RIGHT * 0.53), run_time=0.67)
        self.play(marker.animate.move_to(center), run_time=0.46)
        self.play(FadeOut(indicator), FadeOut(marker), FadeOut(label), FadeOut(pen), run_time=0.55)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        room = Kitchen()
        room.mount(self, page=True)
        radio = SoundWave("radio", 0.90)
        beam = focus()
        self.add(radio, beam)

        self.at("focus settling back")
        hum = SoundWave("steady", 0.49)
        self.play(FadeOut(radio), run_time=0.75)
        self.at("the steady fan")
        room.spin()
        self.play(FadeIn(hum), run_time=1.06)
        self.at("a kitchen timer")
        highlight = Circle(radius=0.61, stroke_color=GOLD, stroke_width=5).move_to(TIMER).set_z_index(5)
        self.play(Create(highlight), run_time=0.62)
        self.at("gives 1 sharp")
        self.play(FadeOut(highlight), run_time=0.30)
        self.at("sharp beep")
        beep(self)
        self.play(FadeOut(beam), run_time=0.37)
        question, choices, _ = prediction()
        self.at("will that sudden")
        self.play(FadeIn(question), run_time=0.65)
        self.at("fade like the fan")
        self.play(FadeIn(choices[0]), run_time=0.53)
        self.at("or can it pull")
        self.play(FadeIn(choices[1]), run_time=0.58)
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        prediction_room(self, moving=False)
        question, choices, _ = prediction()
        self.add(question, choices)
        check = Checker(self)
        check.sample()
        self.wait(4.5)
        check.sample()
        check.flush()


class S08RevealAndCues(SpokenScene):
    def construct(self):
        room, hum = prediction_room(self, moving=True)
        question, choices, answer = prediction()
        self.add(question, choices)

        self.at("it can pull focus")
        choice_box, choice_text = choices[1][1]
        answer.set_fill(GOLD, opacity=1).set_stroke(GOLD, width=3)
        choice_box.set_fill(GOLD, opacity=1).set_stroke(GOLD)
        choice_text.set_fill(INK)
        self.wait(1.8)
        self.at("a sharp new sound", lead=1.20)
        self.play(FadeOut(question), FadeOut(choices[0]), FadeOut(choices[1]), run_time=0.48)
        beam = focus()
        self.play(FadeIn(beam), run_time=0.52)
        self.at("a sharp new sound")
        beep(self, duration=1.26, reaction=Transform(beam, focus(TIMER, spread=0.40)))
        self.play(Transform(beam, focus()), run_time=1.24)
        self.at("repetition can weaken")
        beep(self, duration=1.26, reaction=Transform(beam, focus(PAGE * 0.82 + TIMER * 0.18)))
        self.play(Transform(beam, focus()), run_time=1.04)
        self.at("a sound you recognize")
        room.stop()
        talk = SoundWave("radio", 0.90)
        self.play(FadeOut(hum), FadeIn(talk), run_time=0.74)
        self.at("like your own")
        self.name_pulse()
        self.at("also pull focus")
        self.play(Transform(beam, focus(RADIO, spread=0.42)), run_time=0.48)
        self.play(Transform(beam, focus()), run_time=1.39)
        self.at("deep focus does")
        self.name_pulse()
        self.finish()

    def name_pulse(self):
        marker = boxed_label(NAMES, GOLD, size=29, fill_opacity=0.90).set_z_index(8)
        marker.box.set_fill(WALL, opacity=1)
        marker.move_to(point(4.42, 3.12))
        cue = oval(0.50, 0.22, point(4.27, 1.08), GOLD).set_z_index(3)
        route = ArcBetweenPoints(cue.get_center(), HEAD + RIGHT * 0.71, angle=-0.32)
        self.play(FadeIn(marker), FadeIn(cue), run_time=0.25)
        self.play(marker.animate.move_to(point(1.25, 3.12)), MoveAlongPath(cue, route),
                  run_time=0.76, rate_func=linear)
        self.play(FadeOut(marker), FadeOut(cue), run_time=0.24)


class S09RemovingCompetingSound(SpokenScene):
    def construct(self):
        room = Kitchen()
        room.mount(self, page=True)
        talk = SoundWave("radio", 0.90)
        beam = focus()
        self.add(talk, beam)

        self.at("since sounds keep")
        ear = ear_icon(point(1.47, 1.85))
        self.play(Create(ear), run_time=1.16)
        self.at("open ears")
        self.play(Indicate(ear, color=GOLD, scale_factor=1.08), run_time=0.88)
        self.at("nearby talking can still")
        self.play(talk.animate.set_fill(opacity=1), run_time=1.15)
        self.at("you follow another")
        voice = SoundWave("voice", 0.91)
        self.play(FadeOut(ear), FadeIn(room.voice), Transform(beam, focus(VOICE)), run_time=0.74)
        self.play(FadeIn(voice), run_time=0.53)
        self.at("with both voices")
        self.play(voice.animate.set_fill(opacity=0.71), run_time=1.33)
        self.at("has 2 voices")
        self.play(voice.animate.set_fill(opacity=0.90), run_time=1.22)
        self.at("some words may")
        packet = oval(0.46, 0.24, point(3.25, 0.45), TEAL).set_stroke(TEXT, 3).set_z_index(5)
        self.play(FadeIn(packet), run_time=0.27)
        self.play(MoveAlongPath(packet, ArcBetweenPoints(point(3.25, 0.45), point(0.64, 0.97),
                                                       angle=-0.23)), run_time=1.42, rate_func=linear)
        self.play(FadeOut(packet), run_time=0.32)
        self.finish()


class S10HomeActivityBaseline(SpokenScene):
    def construct(self):
        room = Kitchen()
        room.mount(self, page=True, speaker=True)
        talk, voice, beam = SoundWave("radio"), SoundWave("voice"), focus(VOICE)
        self.add(talk, voice, beam)
        self.at("next you and")
        self.play(FadeOut(talk), FadeOut(voice), FadeOut(room.voice), Transform(beam, focus()), run_time=1.34)

        timer_value = ValueTracker(0)
        bar = baseline_timer(timer_value)
        self.at("start in quiet")
        self.play(FadeIn(bar), run_time=0.75)
        self.at("a measurement to compare")
        self.play(timer_value.animate.set_value(0.84), run_time=2.72, rate_func=linear)
        self.at("timing a walk")
        stride, sidewalk = walking_icon()
        self.play(FadeOut(bar), run_time=0.30)
        self.play(FadeIn(stride), Create(sidewalk), run_time=0.44)
        self.play(stride.animate.shift(RIGHT * 2.10), run_time=1.00, rate_func=linear)
        self.play(FadeOut(stride), FadeOut(sidewalk), run_time=0.26)
        self.add(bar)
        self.play(timer_value.animate.set_value(1), run_time=0.41, rate_func=linear)
        self.at("gentle room volume")
        speaker, arcs = room_speaker()
        self.play(FadeOut(bar), run_time=0.31)
        self.play(FadeIn(speaker), LaggedStart(*[Create(a) for a in arcs], lag_ratio=0.40),
                  run_time=0.77)
        self.at("with no headphones")
        headphones = no_headphones()
        self.play(FadeIn(headphones), run_time=0.54)
        self.at("so you can talk")
        self.play(FadeOut(speaker), FadeOut(arcs), FadeIn(room.voice), run_time=0.61)
        self.play(Transform(beam, focus(VOICE)), FadeIn(SoundWave("voice")), run_time=1.14)
        self.play(FadeOut(headphones), run_time=0.35)
        self.finish()


class S11ScopeAndReturn(SpokenScene):
    def construct(self):
        room = Kitchen()
        room.mount(self, page=True, speaker=True)
        beam = focus(VOICE)
        voice = SoundWave("voice")
        pen = pencil().shift(LEFT * 0.16)
        self.add(beam, voice)

        self.at("keep the exploration")
        self.play(FadeOut(voice), FadeOut(room.voice), Transform(beam, focus()), run_time=0.63)
        self.play(FadeIn(pen, shift=RIGHT * 0.15), run_time=0.56)
        self.play(pen.animate.shift(RIGHT * 0.16), run_time=1.12)
        self.at("this home game")
        room.spin()
        hum = SoundWave("steady", 0.42)
        talk = SoundWave("radio", 0.47)
        self.play(FadeIn(hum), run_time=0.75)
        self.at("background sounds compete")
        self.play(FadeIn(talk), run_time=0.90)
        self.at("it does not measure")
        scope = caption("attention game only", 30, TEXT, y=-3.42).set_x(-3.78).set_z_index(8)
        self.play(FadeIn(scope), run_time=0.58)
        self.at("because ears stay open")
        self.play(FadeOut(scope), run_time=0.30)
        beep(self, duration=1.26)
        self.at("following 1 target")
        self.play(Transform(beam, focus(PAGE, spread=1.16)), run_time=0.94)
        self.at("what else competes")
        self.play(hum.animate.set_fill(opacity=0.31), talk.animate.set_fill(opacity=0.33),
                  room.room.animate.set_opacity(0.60), run_time=1.19)
        self.finish()


class S12End(EndCard):
    LINE = "Ears catch nearby sounds, yet not all noise pulls focus equally."
