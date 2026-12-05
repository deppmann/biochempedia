"""Four Theories of Emotion, in a carried corridor and waiting room.

Color map follows the lesson's visual script: white for event and context, gold
for arousal, teal for appraisal, violet for feeling, and coral for expression.
All paths are schematic. The three numerical readouts are the lesson's study means.
"""

from bp_parts import *
from bp_style import EndCard


EVENT = WHITE
AROUSAL = GOLD
APPRAISAL = TEAL
APPRAISAL_TEXT = "#86EBEE"
FEELING = "#A888E0"
EXPRESSION = RED
WALL = "#252E42"
ARCH = "#343F58"
ARCH_LIGHT = "#526481"
FLOOR = "#20283A"
JACKET = "#435571"
FACE = "#637693"
HAIR = "#28334A"
CARD_INK = "#171E2C"

HEART_XY = (0.38, -1.63)
FEELING_XY = (0.57, 2.18)
BRAIN_XY = (0.39, 1.36)
APPRAISAL_XY = (-3.91, 0.3)
QUESTION = "Which pair tests warnings?"
GROUPS = ("Adrenaline, warned", "Adrenaline, unwarned", "Salt water")


def xy(x, y):
    return np.array([x, y, 0.0])


def slab(width, height, x, y, color, radius=0.0):
    if radius:
        shape = RoundedRectangle(width=width, height=height, corner_radius=radius)
    else:
        shape = Rectangle(width=width, height=height)
    return shape.set_stroke(width=0).set_fill(color, 1).move_to(xy(x, y))


def region(vertices, color):
    return Polygon(*(xy(*p) for p in vertices), stroke_width=0, fill_color=color, fill_opacity=1)


def corridor(waiting=False):
    """The doorway and floor seam register the match cut between rooms."""
    floor = region(
        [(-6.62, -2.38), (6.62, -2.38), (6.62, -3.55), (-6.62, -3.55)], FLOOR,
    )
    bay = slab(4.33, 4.89, -4.44, 0.06, WALL)
    door = VGroup(
        slab(1.98, 4.56, 5.55, -0.08, WALL),
        slab(1.67, 4.34, 5.55, -0.21, ARCH_LIGHT),
        slab(1.39, 4.20, 5.50, -0.28, ARCH),
        slab(0.07, 0.28, 5.99, -0.46, "#B2B9C6", 0.03),
    )
    if waiting:
        setting = VGroup(
            slab(3.80, 4.25, -4.54, -0.07, ARCH),
            slab(3.52, 0.17, -4.54, -1.98, ARCH_LIGHT),
            slab(3.53, 0.14, -4.54, 1.88, ARCH_LIGHT),
        )
    else:
        # Solid treads describe the stairwell with the reading area clear above.
        stairs = [(-6.59, -2.38), (-6.59, 1.02), (-5.79, 1.02)]
        for step in range(5):
            x = -5.79 + 0.50 * step
            y = 1.02 - 0.55 * (step + 1)
            stairs.extend([(x, y), (x + 0.50, y)])
        stairs.extend([(-2.77, -1.73), (-2.77, -2.38)])
        setting = VGroup(region(stairs, ARCH_LIGHT))
    return VGroup(floor, bay, setting, door).set_z_index(-10)


def book(position, angle, width, thickness=0.25):
    cover = slab(width, thickness, 0, 0, EVENT, 0.04)
    pages = slab(width * 0.77, thickness * 0.47, width * 0.06, 0, "#A4AEC0", 0.025)
    spine = slab(width * 0.13, thickness, -width * 0.39, 0, "#CCD5E5", 0.03)
    return VGroup(cover, pages, spine).rotate(angle).move_to(xy(*position))


BOOK_FRAMES = {
    "stack": (((-4.89, 1.28), 0.13), ((-4.87, 1.53), -0.12), ((-4.71, 1.82), -0.38)),
    "falling": (((-5.16, 0.62), 0.25), ((-4.47, 0.48), -0.50), ((-3.98, 0.73), -0.79)),
    "impact": (((-5.24, -2.38), 0.12), ((-4.19, -2.34), -0.13), ((-3.09, -2.14), -0.32)),
    "skid": (((-5.39, -2.43), 0.00), ((-4.12, -2.37), 0.06), ((-3.11, -2.32), -0.14)),
    "floor": (((-5.39, -2.43), 0.00), ((-4.12, -2.37), 0.06), ((-3.02, -2.36), -0.07)),
    "settled": (((-5.39, -2.43), 0.00), ((-4.12, -2.37), 0.06), ((-2.88, -2.41), 0.00)),
}


def books(frame="settled"):
    widths = (1.24, 1.06, 0.84)
    return VGroup(*(book(pos, angle, width) for (pos, angle), width in zip(BOOK_FRAMES[frame], widths)))


def impact_mark():
    origin = xy(-4.25, -2.19)
    return VGroup(*(Line(origin + 0.22 * d, origin + 0.54 * d, color=EVENT, stroke_width=3)
                    for d in (UL, UP, UR)))


def shoulders(tense=False):
    height = 0.22 if tense else 0.0
    left = CubicBezier(xy(-1.74, -0.97 + height), xy(-1.25, -0.54 + height),
                       xy(-0.82, -0.45 + height), xy(-0.39, -0.43 + height))
    right = CubicBezier(xy(1.17, -0.43 + height), xy(1.62, -0.45 + height),
                        xy(2.16, -0.55 + height), xy(2.57, -0.97 + height))
    return VGroup(left, right).set_stroke(EXPRESSION if tense else FACE, width=6 if tense else 4)


def face(shocked=False, looking=False):
    eyes = VGroup()
    gaze = -0.11 if looking else 0.055
    for x in (0.02, 0.80):
        eye = Ellipse(width=0.39, height=0.29 if shocked else 0.17, stroke_width=0,
                      fill_opacity=1, fill_color=EXPRESSION if shocked else "#BFCADB").move_to(xy(x, 0.98))
        pupil = Dot(xy(x + gaze, 0.98), radius=0.061, color=HAIR)
        eyes.add(eye, pupil)
    mouth = Ellipse(width=0.28, height=0.16 if shocked else 0.055,
                    stroke_width=0, fill_opacity=1, fill_color=HAIR).move_to(xy(0.40 + gaze, 0.51))
    features = VGroup(eyes, mouth)
    if looking:
        features.shift(LEFT * 0.30)
    return features


def student(shocked=False, looking=False):
    """The same silhouette and fixed landmarks in the corridor and study room."""
    torso = VMobject(stroke_width=0, fill_color=JACKET, fill_opacity=1)
    torso.start_new_path(xy(-2.17, -2.78))
    torso.add_cubic_bezier_curve_to(xy(-2.08, -1.13), xy(-1.79, -0.48), xy(-0.48, -0.40))
    torso.add_line_to(xy(1.20, -0.40))
    torso.add_cubic_bezier_curve_to(xy(2.51, -0.51), xy(2.86, -1.12), xy(2.93, -2.78))
    torso.close_path()
    neck = slab(0.96, 0.96, 0.39, -0.19, FACE, 0.2)
    head = RoundedRectangle(width=2.52, height=2.70, corner_radius=0.91, stroke_width=0,
                            fill_color=FACE, fill_opacity=1).move_to(xy(0.39, 1.35))
    ears = VGroup(*[Ellipse(width=0.34, height=0.56, fill_color=FACE, fill_opacity=1,
                            stroke_width=0).move_to(xy(x, 0.99)) for x in (-0.85, 1.63)])
    fringe = VMobject(stroke_width=0, fill_color=HAIR, fill_opacity=1)
    fringe.start_new_path(xy(-0.86, 1.44))
    fringe.add_cubic_bezier_curve_to(xy(-1.08, 2.46), xy(-0.39, 2.91), xy(0.43, 2.76))
    fringe.add_cubic_bezier_curve_to(xy(1.31, 2.92), xy(1.85, 2.34), xy(1.65, 1.44))
    fringe.add_cubic_bezier_curve_to(xy(1.24, 1.99), xy(0.76, 1.92), xy(0.54, 2.33))
    fringe.add_cubic_bezier_curve_to(xy(0.22, 1.94), xy(-0.36, 1.91), xy(-0.86, 1.44))
    fringe.close_path()
    if looking:
        VGroup(head, ears, fringe).shift(LEFT * 0.30)
    body = VGroup(torso, neck, head, ears, fringe)
    return body, shoulders(shocked), face(shocked, looking)


def heart(x=HEART_XY[0], y=HEART_XY[1], size=1.56):
    """An icon of a beating heart, with no implied heart-rate measurement."""
    shape = VMobject(stroke_width=0, fill_color=AROUSAL, fill_opacity=1)
    shape.start_new_path(xy(0, -0.54))
    shape.add_cubic_bezier_curve_to(xy(-0.16, -0.39), xy(-0.65, -0.09), xy(-0.65, 0.24))
    shape.add_cubic_bezier_curve_to(xy(-0.65, 0.57), xy(-0.22, 0.70), xy(0, 0.37))
    shape.add_cubic_bezier_curve_to(xy(0.22, 0.70), xy(0.65, 0.57), xy(0.65, 0.24))
    shape.add_cubic_bezier_curve_to(xy(0.65, -0.09), xy(0.16, -0.39), xy(0, -0.54))
    return shape.set_width(size).move_to(xy(x, y)).set_z_index(2)


def beats(icon, seconds, count, amplitude=0.50):
    """Contraction and release only during beats about the heart."""
    def contract(mob, alpha):
        strength = np.sin(PI * ((count * alpha) % 1.0)) ** 1.6
        expansion = base.copy().scale(1 + amplitude * strength)
        color = interpolate_color(ManimColor(AROUSAL), ManimColor("#F8D875"), strength)
        expansion.set_fill(color)
        mob.become(expansion)
    base = icon.copy()
    return UpdateFromAlphaFunc(icon, contract, run_time=seconds, rate_func=linear)


def heading(text):
    return T(text, 43, TEXT, font=TITLE_FONT).move_to(xy(-6.18, 3.20), aligned_edge=LEFT).set_z_index(6)


def schematic():
    return scope_tag("Schematic", size=28, color=TEXT).set_z_index(6)


def darken_label(chip, color=CARD_INK):
    chip.box.set_fill(color, 1)
    return chip


def emotion(word="Fear"):
    chip = boxed_label(word, FEELING, size=33, pad=0.18, stroke=3)
    return darken_label(chip, "#332650").move_to(xy(*FEELING_XY)).set_z_index(5)


def open_chip(chip, seconds):
    return Succession(GrowFromCenter(chip.box, run_time=0.65 * seconds),
                      FadeIn(chip.label, run_time=0.35 * seconds))


def appraisal(word):
    return darken_label(boxed_label(word, APPRAISAL, size=32, box=(2.60, 0.79),
                                    pad=0.16, stroke=3)).move_to(xy(*APPRAISAL_XY)).set_z_index(5)


def attention_frame(on_books=True):
    if on_books:
        center, width, height = xy(-4.19, -2.35), 3.63, 0.92
    else:
        center, width, height = xy(-3.85, 0.44), 1.80, 0.77
    return RoundedRectangle(width=width, height=height, corner_radius=0.12, stroke_width=4,
                            stroke_color=APPRAISAL, fill_color=APPRAISAL,
                            fill_opacity=0.30).move_to(center).set_z_index(3)


def signal(points, color):
    """A routed, directional schematic connection."""
    coords = [xy(*point) for point in points]
    stem = VMobject(stroke_color=color, stroke_width=5).set_points_as_corners(coords[:-1])
    tip = Arrow(coords[-2], coords[-1], buff=0, color=color, stroke_width=5, tip_length=0.21,
                max_stroke_width_to_length_ratio=18)
    return VGroup(stem, tip).set_z_index(3)


def body_feedback():
    return signal([(1.15, -1.64), (1.84, -1.64), (1.84, 1.40), (1.56, 1.76), (1.04, 1.83)], AROUSAL)


def parallel_signals():
    up = signal([BRAIN_XY, (0.39, 1.60), (0.57, 1.82)], FEELING)
    down = signal([BRAIN_XY, (0.39, 0.76), (0.88, 0.62), (0.88, -0.62), (0.57, -0.99)], AROUSAL)
    return up, down


def appraisal_outputs():
    up = signal([(-2.50, 0.45), (-1.68, 0.66), (-1.41, 1.81), (-0.19, 2.09)], FEELING)
    down = signal([(-2.50, 0.11), (-1.72, -0.16), (-1.51, -1.57), (-0.40, -1.57)], AROUSAL)
    return up, down


def paired_signals():
    gold = signal([(-0.38, -1.64), (-1.85, -1.64), (-1.85, -0.40), (-1.70, 0.30)], AROUSAL)
    teal = signal([(-2.50, 0.30), (-2.14, 0.30), (-1.86, 0.30)], APPRAISAL)
    joined = signal([(-1.60, 0.38), (-1.38, 1.79), (-0.24, 2.08)], FEELING)
    return gold, teal, joined


def replay_impact(scene, stack, seconds, landing="settled"):
    # In the replays the event has already been introduced, so its fall is quick.
    scene.play(Transform(stack, books("impact")), run_time=seconds, rate_func=rush_into)
    mark = impact_mark()
    scene.play(Transform(stack, books(landing)), ShowPassingFlash(mark, time_width=0.9), run_time=0.40)


class S00Crash(SpokenScene, MovingCameraScene):
    def construct(self):
        body, raised, eyes = student()
        stack = books("stack")
        pulse_icon = heart()
        self.add(corridor(), body, raised, eyes, stack)
        self.camera.frame.save_state().scale(1.075)
        self.at("falling books", lead=0.6)
        self.play(Transform(stack, books("falling")), run_time=2.0, rate_func=rush_into)
        self.at("a crash behind", lead=0.68)
        replay_impact(self, stack, 0.57, landing="skid")
        self.at("your heart pounding", lead=0.60)
        self.play(GrowFromCenter(pulse_icon), self.camera.frame.animate.restore(), run_time=0.43)
        self.play(beats(pulse_icon, 1.65, 3))
        self.at("your shoulders tense", lead=0.28)
        self.play(Transform(raised, shoulders(True)), beats(pulse_icon, 1.10, 2))
        self.at("your eyes widen", lead=0.15)
        self.play(Transform(eyes, face(True)), beats(pulse_icon, 1.12, 2))
        self.at("you turn and see", lead=0.28)
        turned_body, _, turned_face = student(True, True)
        self.play(Transform(body, turned_body), Transform(eyes, turned_face), run_time=1.13)
        self.at("books on the floor")
        self.play(Transform(stack, books("floor")), run_time=0.68)
        self.at("what gave that jolt")
        self.play(beats(pulse_icon, 1.77, 3))
        self.finish()


class S01Title(TitleCard):
    LESSON = "Emotion"
    TITLE = "Four Theories of Emotion"

    def construct(self):
        body, raised, eyes = student(True, True)
        stack, pulse_icon = books("floor"), heart()
        self.add(corridor(), body, raised, eyes, stack, pulse_icon)
        # This title is an overlay on the hook's last frame.
        self.play(FadeIn(heading(self.TITLE)), run_time=0.35)
        self.play(Transform(stack, books()), beats(pulse_icon, 1.15, 1))
        self.wait(self.narration_s - self.elapsed())


class S02Components(SpokenScene):
    def construct(self):
        body, raised, eyes = student(True, True)
        pulse_icon = heart()
        self.add(corridor(), body, raised, eyes, books(), pulse_icon)
        self.at("the pounding heart")
        self.play(beats(pulse_icon, 1.06, 2))
        arousal = darken_label(boxed_label("Bodily arousal", AROUSAL, size=32))
        place_label(arousal, pulse_icon, dirs=(RIGHT,), buff=1.08)
        self.at("bodily arousal")
        self.play(FadeIn(arousal), beats(pulse_icon, 1.70, 3))
        self.at("checking what the noise")
        frame = attention_frame(False)
        self.play(FadeOut(arousal), Create(frame), run_time=0.55)
        self.play(Transform(frame, attention_frame()), run_time=1.87)
        self.at("or appraisal", lead=0.16)
        app = T("Appraisal", 34, APPRAISAL_TEXT).move_to(xy(-4.18, -0.96))
        self.play(FadeIn(app), run_time=0.54)
        self.at("wide eyes and", lead=0.53)
        self.play(FadeOut(frame), FadeOut(app), Transform(eyes, face(looking=True)), run_time=0.42)
        self.play(Transform(eyes, face(True, True)), Transform(raised, shoulders(False)), run_time=0.55)
        self.play(Transform(raised, shoulders(True)), run_time=0.60)
        self.at("outward expression")
        express_label = VGroup(T("Outward", 32, EXPRESSION), T("expression", 32, EXPRESSION))
        express_label.arrange(DOWN, buff=0.10).move_to(xy(3.06, 0.50))
        express_box = slab(express_label.width + 0.40, express_label.height + 0.35,
                           3.06, 0.50, CARD_INK, 0.14).set_stroke(EXPRESSION, width=2.5)
        express = VGroup(express_box, express_label)
        self.play(FadeIn(express), run_time=0.53)
        self.at("fear is what", lead=0.48)
        self.play(FadeOut(express), run_time=0.25)
        self.play(open_chip(emotion(), 1.65))
        self.finish()


class S03JamesLange(SpokenScene):
    def construct(self):
        body, raised, eyes = student()
        stack = books("stack")
        pulse_icon, felt, feedback = heart(), emotion(), body_feedback()
        self.add(corridor(), body, raised, eyes, stack)
        self.at("what the crash does", lead=0.70)
        replay_impact(self, stack, 1.33)
        self.at("your pulse races", lead=0.40)
        self.play(GrowFromCenter(pulse_icon), run_time=0.31)
        self.play(beats(pulse_icon, 1.21, 2))
        self.at("your shoulders tense", lead=0.13)
        self.play(Transform(raised, shoulders(True)), beats(pulse_icon, 1.45, 3))
        self.at("james' lange theory")
        name = heading("James-Lange")
        tag = schematic()
        self.play(FadeIn(name), FadeIn(tag), run_time=0.55)
        self.at("sensing those bodily changes", lead=0.23)
        self.play(Create(feedback), beats(pulse_icon, 1.75, 3), run_time=1.75)
        self.at("you experience as fear", lead=0.12)
        self.play(open_chip(felt, 1.15))
        self.at("cannon and bard")
        self.play(Uncreate(feedback), FadeOut(felt), Transform(raised, shoulders()), run_time=1.15)
        self.at("different route from")
        self.play(FadeOut(name), FadeOut(tag), FadeOut(pulse_icon),
                  Transform(stack, books("stack")), run_time=1.14)
        self.finish()


class S04CannonBard(SpokenScene):
    def construct(self):
        body, raised, eyes = student()
        stack = books("stack")
        core = Dot(xy(*BRAIN_XY), radius=0.16, color=EVENT).set_z_index(4)
        up, down = parallel_signals()
        felt, pulse_icon = emotion(), heart()
        felt.box.set_fill(FEELING, 1)
        felt.label.set_color(CARD_INK)
        self.add(corridor(), body, raised, eyes, stack)
        self.at("in cannon barred")
        self.play(FadeIn(heading("Cannon-Bard")), FadeIn(schematic()), run_time=0.35)
        replay_impact(self, stack, 0.78)
        self.at("circuits deep in")
        self.play(GrowFromCenter(core), run_time=0.85)
        self.at("two signals at once")
        self.play(Indicate(core, color=EVENT, scale_factor=1.35), run_time=0.70)
        self.at("one goes up")
        self.play(Create(up), run_time=0.52)
        self.play(open_chip(felt, 0.68))
        self.at("the other goes down")
        self.play(Create(down), run_time=0.48)
        self.play(GrowFromCenter(pulse_icon), run_time=0.31)
        self.at("speed your heart")
        self.play(beats(pulse_icon, 1.42, 3))
        self.at("that gives the feeling")
        self.play(beats(pulse_icon, 2.25, 4))
        self.at("a common start")
        self.play(Indicate(core, color=EVENT, scale_factor=1.70), run_time=0.65)
        self.play(FadeOut(VGroup(up, down, felt, pulse_icon, core)), run_time=0.53)
        self.finish()


class S05Appraisal(SpokenScene):
    def construct(self):
        body, raised, eyes = student()
        stack, pulse_icon = books(), heart()
        frame = attention_frame()
        danger, harmless = appraisal("Dangerous"), appraisal("Harmless")
        fear, calm = emotion(), emotion("Calm")
        self.add(corridor(), body, raised, eyes, stack)
        self.at("the theories disagree")
        self.play(Transform(stack, books("stack")), run_time=1.55, rate_func=smooth)
        self.at("bodily arousal and")
        self.play(GrowFromCenter(pulse_icon), run_time=0.43)
        self.play(beats(pulse_icon, 0.99, 2))
        self.at("interpretation lead to")
        self.play(Create(frame), run_time=1.18)
        self.at("to a feeling")
        self.play(open_chip(fear, 0.65))
        self.play(FadeOut(VGroup(pulse_icon, frame, fear)), run_time=0.79)
        self.at("cognitive appraisal theory")
        self.play(FadeIn(heading("Cognitive appraisal")), FadeIn(schematic()), run_time=0.35)
        replay_impact(self, stack, 0.75)
        self.at("meaning first")
        tracker = attention_frame()
        self.play(Create(tracker), run_time=0.60)
        self.play(Transform(tracker, attention_frame(False)), run_time=1.20)
        self.at("the noise dangerous", lead=0.35)
        self.play(swap(tracker, danger, run_time=0.70))
        self.at("brings fear and")
        up, down = appraisal_outputs()
        self.play(Create(up), Create(down), run_time=0.50)
        self.play(open_chip(fear, 0.40), GrowFromCenter(pulse_icon, run_time=0.40))
        self.at("racing heart", lead=0.17)
        self.play(beats(pulse_icon, 1.15, 2))
        self.play(FadeOut(VGroup(up, down, fear, pulse_icon)), run_time=0.75)
        self.at("judging it harmless", lead=0.35)
        self.play(swap(danger, harmless, run_time=0.58))
        up, down = appraisal_outputs()
        self.play(Create(up), Create(down), run_time=0.42)
        self.at("leave you calm")
        self.play(open_chip(calm, 0.36), GrowFromCenter(pulse_icon, run_time=0.36))
        self.play(beats(pulse_icon, 0.82, 1, amplitude=0.10))
        self.finish()


def injection_card():
    icon = VGroup(
        RoundedRectangle(width=0.90, height=0.26, corner_radius=0.04, stroke_width=3,
                         stroke_color=EVENT).shift(LEFT * 0.05),
        Line(xy(-0.51, 0), xy(-0.88, 0), color=EVENT, stroke_width=3),
        Line(xy(-0.88, -0.20), xy(-0.88, 0.20), color=EVENT, stroke_width=3),
        Line(xy(0.41, 0), xy(0.90, 0), color=EVENT, stroke_width=2),
    ).rotate(PI / 8).move_to(xy(-4.36, 0.24))
    card = darken_label(boxed_label("Adrenaline", EVENT, size=34, box=(3.0, 0.73), pad=0.19))
    card.move_to(xy(-4.36, -0.61))
    return VGroup(icon, card).set_z_index(4)


class S06TwoFactor(SpokenScene):
    def construct(self):
        room = corridor()
        body, raised, eyes = student()
        stack, pulse_icon = books(), heart()
        name, tag = heading("Two-factor"), schematic()
        frame, meaning, fear = attention_frame(), appraisal("Danger"), emotion()
        self.add(room, body, raised, eyes, stack)
        self.at("two factor theory")
        self.play(FadeIn(name), FadeIn(tag), run_time=0.60)
        self.at("pairs bodily arousal")
        self.play(GrowFromCenter(pulse_icon), run_time=0.50)
        self.play(beats(pulse_icon, 1.55, 3))
        self.at("a label drawn")
        self.play(Create(attention := attention_frame(False)), run_time=0.48)
        self.play(Transform(attention, frame), run_time=1.36)
        self.at("erasing heart supplies")
        self.play(beats(pulse_icon, 2.36, 4))
        self.at("you read danger")
        self.play(Transform(attention, attention_frame(False)), run_time=0.62)
        self.play(swap(attention, meaning, run_time=0.70))
        self.at("and that interpretation")
        gold, teal, joined = paired_signals()
        self.play(Create(gold), Create(teal), run_time=0.90)
        self.play(Create(joined), run_time=0.70)
        self.at("into fear")
        self.play(open_chip(fear, 0.66))
        self.at("to test that idea")
        self.play(FadeOut(VGroup(stack, name, tag, meaning, fear, gold, teal, joined)), run_time=0.58)
        self.play(ReplacementTransform(room, corridor(waiting=True)), run_time=1.10)
        self.at("gave students adrenaline", lead=0.16)
        shot = injection_card()
        self.play(FadeIn(shot, shift=RIGHT * 0.4), run_time=0.80)
        self.at("which speeds the heart")
        self.play(beats(pulse_icon, 1.65, 4))
        self.finish()


def playful_actor(lean=0.0):
    """A seated study partner. Only the actor's upper body and hands lean."""
    chair = VGroup(
        slab(0.20, 2.42, -5.60, -0.66, "#71809B", 0.06),
        slab(1.86, 0.23, -4.76, -1.61, "#71809B", 0.08),
        slab(0.15, 0.96, -5.48, -2.06, "#526481", 0.04),
        slab(0.15, 0.96, -4.10, -2.06, "#526481", 0.04),
    )
    legs = VGroup(
        region([(-5.25, -1.18), (-4.34, -1.19), (-3.82, -1.53), (-4.05, -1.87),
                (-5.10, -1.67)], HAIR),
        region([(-4.36, -1.51), (-3.89, -1.48), (-3.63, -2.42), (-4.07, -2.49)], HAIR),
        slab(0.71, 0.18, -3.86, -2.49, "#7685A2", 0.07),
    )
    shirt = slab(1.08, 1.52, -4.87, -0.72, "#677997", 0.32)
    head = slab(1.29, 1.39, -4.88, 0.64, "#9DADC7", 0.53)
    hair = slab(1.28, 0.52, -4.91, 1.17, HAIR, 0.24)
    expression = VGroup(
        Dot(xy(-4.92, 0.64), radius=0.062, color=HAIR),
        Dot(xy(-4.57, 0.65), radius=0.062, color=HAIR),
        ArcBetweenPoints(xy(-4.96, 0.44), xy(-4.56, 0.43), angle=1.18,
                         stroke_color=HAIR, stroke_width=4),
    )
    arm = VGroup(
        Line(xy(-4.47, -0.37), xy(-4.08, -0.66), stroke_width=19, color="#677997"),
        Line(xy(-4.08, -0.66), xy(-3.63, -0.43 + 0.63 * lean),
             stroke_width=16, color="#9DADC7"),
        Dot(xy(-3.61, -0.43 + 0.63 * lean), radius=0.15, color="#9DADC7"),
    )
    upper = VGroup(shirt, head, hair, expression, arm).rotate(-0.23 * lean, about_point=xy(-4.87, -1.29))
    return VGroup(chair, legs, upper)


def group_chip(index, x=1.70):
    y = 1.52 - 1.43 * index
    tile = darken_label(boxed_label(GROUPS[index], EVENT, size=30, box=(4.76, 1.20),
                                  pad=0.19, stroke=2.5, min_size=28), ARCH)
    tile.move_to(xy(x, y))
    if index < 2:
        tile.label.shift(UP * 0.18)
        tile.add(heart(x, y - 0.29, 0.35))
    return tile.set_z_index(5)


def prediction():
    card = question_card(QUESTION, y=-3.13, size=37, color=EVENT)
    card.question.set_x(1.70)
    plate = slab(7.43, 0.82, 1.70, -3.13, ARCH, 0.16)
    return VGroup(plate, card.question).set_z_index(6)


class S07Predict(SpokenScene):
    def construct(self):
        body, raised, eyes = student()
        pupil = VGroup(body, raised, eyes, heart())
        actor = playful_actor()
        warned, unwarned, saline = (group_chip(i, x=0.92) for i in range(3))
        shot = injection_card()
        self.add(corridor(waiting=True), pupil, shot)
        self.at("in one room")
        self.play(FadeOut(shot), run_time=0.27)
        self.play(FadeIn(actor), run_time=0.38)
        self.at("a playful actor", lead=0.17)
        self.play(Transform(actor, playful_actor(0.85)), run_time=1.64)
        self.at("some students got")
        self.play(FadeOut(pupil), run_time=0.48)
        self.play(FadeIn(warned, shift=LEFT * 0.34), run_time=1.32)
        self.at("others got adrenaline")
        self.play(FadeIn(unwarned, shift=LEFT * 0.34), run_time=0.93)
        self.at("a third group")
        self.play(FadeIn(saline, shift=LEFT * 0.34), run_time=1.27)
        self.at("which groups isolate", lead=0.45)
        self.play(FadeIn(prediction()), run_time=0.45)
        self.at("isolate what the warning")
        # Align all three choices over the prompt without singling out the answer.
        self.play(*(tile.animate.set_x(1.70) for tile in (warned, unwarned, saline)),
                  run_time=2.63, rate_func=linear)
        self.finish()


class S08Think(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(corridor(waiting=True), playful_actor(0.85), *(group_chip(i) for i in range(3)), prediction())
        self.wait(4.5)


RESULT_LEFT = -1.36
RESULT_RIGHT = 2.39
RESULT_CENTER = (RESULT_LEFT + RESULT_RIGHT) / 2
RESULT_Y = 0.33
RESULT_WIDTH = 3.52
RESULT_HEIGHT = 2.19


def score_plate(x, color=ARCH):
    return slab(RESULT_WIDTH, RESULT_HEIGHT, x, RESULT_Y, color, 0.22).set_z_index(3)


def score_header(word, x):
    lines = VGroup(*(T(line, 31, EVENT) for line in word.splitlines())).arrange(DOWN, buff=0.09)
    return lines.move_to(xy(x, 0.87)).set_z_index(5)


def score_value(value, x):
    return M(value, size=52, color=EVENT).move_to(xy(x, -0.23)).set_z_index(5)


def score_border(x, color=EVENT):
    return RoundedRectangle(width=RESULT_WIDTH, height=RESULT_HEIGHT, corner_radius=0.22, stroke_width=3,
                            stroke_color=color).move_to(xy(x, RESULT_Y)).set_z_index(4)


def score_formula():
    terms = VGroup(*[T(term, 33, EVENT) for term in ("Score =", "Happiness", "−", "Irritation")])
    return terms.arrange(RIGHT, buff=0.20).move_to(xy(RESULT_CENTER, 2.43)).set_z_index(5)


def comparison_bracket(text):
    bracket = VMobject(stroke_color=EVENT, stroke_width=3).set_points_as_corners(
        [xy(RESULT_LEFT, -0.99), xy(RESULT_LEFT, -1.20), xy(RESULT_RIGHT, -1.20), xy(RESULT_RIGHT, -0.99)]
    ).set_z_index(5)
    label = T(text, 31, TEXT).move_to(xy(RESULT_CENTER, -1.70)).set_z_index(5)
    return bracket, label


class S09WarningResult(SpokenScene):
    def construct(self):
        actor = playful_actor(0.85)
        warned, unwarned, saline = (group_chip(i) for i in range(3))
        ques = prediction()
        left, right = score_plate(RESULT_LEFT), score_plate(RESULT_RIGHT)
        h_left = score_header("Adrenaline\nwarned", RESULT_LEFT)
        h_right = score_header("Adrenaline\nunwarned", RESULT_RIGHT)
        p_left, p_right = heart(RESULT_LEFT, -0.23, 0.55), heart(RESULT_RIGHT, -0.23, 0.55)
        p_left.set_z_index(5)
        p_right.set_z_index(5)
        self.add(corridor(waiting=True), actor, warned, unwarned, saline, ques)
        self.at("compare the two")
        self.play(FadeOut(saline, shift=DOWN * 0.30), FadeOut(ques, shift=RIGHT * 0.32),
                  run_time=0.52)
        self.play(FadeOut(warned.label), FadeOut(unwarned.label), FadeOut(warned[2]), FadeOut(unwarned[2]),
                  run_time=0.35)
        self.play(ReplacementTransform(warned.box, left), ReplacementTransform(unwarned.box, right),
                  run_time=1.11)
        self.play(FadeIn(h_left), FadeIn(h_right), GrowFromCenter(p_left), GrowFromCenter(p_right),
                  run_time=0.53)
        self.at("both got the drug")
        self.play(beats(p_left, 1.68, 3), beats(p_right, 1.68, 3))
        self.at("only the warned group")
        border = score_border(RESULT_LEFT, APPRAISAL)
        warning = T("Expect jitters", 36, APPRAISAL_TEXT).next_to(left, UP, buff=0.22).set_z_index(5)
        self.play(Create(border), FadeIn(warning), left.animate.set_fill("#2D6170"), run_time=0.90)
        self.at("to expect jitters")
        self.play(beats(p_left, 1.31, 3), beats(p_right, 1.31, 3))
        self.play(FadeOut(warning), FadeOut(border), left.animate.set_fill(ARCH), run_time=0.57)
        self.at("the score was")
        start, happiness, minus, irritation = score_formula()
        self.play(FadeIn(start), FadeOut(p_left), FadeOut(p_right), run_time=0.48)
        self.at("happiness minus")
        self.play(FadeIn(happiness), run_time=0.35)
        self.at("minus irritation")
        self.play(FadeIn(minus), run_time=0.32)
        self.at("irritation")
        self.play(FadeIn(irritation), run_time=0.43)
        self.at("warned group averaged")
        left_border = score_border(RESULT_LEFT)
        self.play(Create(left_border), run_time=0.82)
        mean_left = score_value("0.98", RESULT_LEFT)
        self.at("0 .98", lead=0.13)
        self.play(FadeIn(mean_left, shift=UP * 0.14), run_time=0.59)
        self.at("the unwarned group")
        self.play(FadeOut(left_border), run_time=0.35)
        right_border = score_border(RESULT_RIGHT)
        self.play(Create(right_border), right.animate.set_fill("#536583"), run_time=1.44)
        mean_right = score_value("1.78", RESULT_RIGHT)
        self.at("1 .78", lead=0.17)
        self.play(FadeIn(mean_right, shift=UP * 0.14), run_time=0.63)
        self.play(FadeOut(right_border), right.animate.set_fill(ARCH), run_time=0.62)
        self.at("significant means")
        bracket, gap = comparison_bracket("Statistically significant gap")
        self.play(Create(bracket), run_time=0.83)
        self.at("that gap would")
        self.play(FadeIn(gap), left.animate.set_fill("#536583"), right.animate.set_fill("#536583"),
                  run_time=0.59)
        self.at("rarely arise")
        self.play(left.animate.set_fill(ARCH), right.animate.set_fill(ARCH), run_time=0.60)
        self.finish()


class S10PlaceboResult(SpokenScene):
    def construct(self):
        actor = playful_actor(0.85)
        left, right = score_plate(RESULT_LEFT), score_plate(RESULT_RIGHT)
        warned = score_header("Adrenaline\nwarned", RESULT_LEFT)
        unwarned = score_header("Adrenaline\nunwarned", RESULT_RIGHT)
        mean_left, mean_right = score_value("0.98", RESULT_LEFT), score_value("1.78", RESULT_RIGHT)
        old_bracket, old_gap = comparison_bracket("Statistically significant gap")
        formula = score_formula()
        self.add(corridor(waiting=True), actor, left, right, warned, unwarned,
                 mean_left, mean_right, old_bracket, old_gap, formula)
        self.at("now compare the")
        self.play(FadeOut(VGroup(left, warned, mean_left, old_bracket, old_gap), shift=DOWN * 0.18),
                  run_time=0.85)
        salt, header_salt = score_plate(RESULT_LEFT), score_header("Salt water", RESULT_LEFT)
        self.at("the salt water", lead=0.41)
        self.play(FadeIn(VGroup(salt, header_salt), shift=DOWN * 0.18), run_time=0.76)
        self.at("called the placebo")
        placebo = score_header("Placebo", RESULT_LEFT)
        self.play(swap(header_salt, placebo, run_time=0.78))
        self.at("its average was")
        border = score_border(RESULT_LEFT)
        self.play(Create(border), run_time=0.70)
        self.at("1 .61")
        new_mean = score_value("1.61", RESULT_LEFT)
        self.play(FadeIn(new_mean, shift=UP * 0.14), run_time=0.65)
        self.play(FadeOut(border), run_time=0.46)
        self.at("the gap was not")
        bracket, gap = comparison_bracket("No statistically significant gap")
        self.play(Create(bracket), run_time=0.85)
        self.at("not statistically significant")
        self.play(FadeIn(gap), run_time=0.70)
        self.at("in the playful room")
        self.play(Transform(actor, playful_actor(0.96)), run_time=1.54)
        self.at("placebo comparison gave")
        self.play(Indicate(new_mean, color=EVENT, scale_factor=1.13),
                  Indicate(mean_right, color=EVENT, scale_factor=1.13), run_time=1.39)
        self.at("unexplained adrenaline raised")
        self.play(Indicate(gap, color=EVENT, scale_factor=1.04), run_time=1.50)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        room, actor = corridor(waiting=True), playful_actor(0.96)
        left, right = score_plate(RESULT_LEFT), score_plate(RESULT_RIGHT)
        happiness = VGroup(score_plate(RESULT_LEFT, "#392C50"),
                           T("Happiness", 34, FEELING).move_to(xy(RESULT_LEFT, 0.87)).set_z_index(5),
                           T("No increase", 31, TEXT).move_to(xy(RESULT_LEFT, -0.23)).set_z_index(5))
        negative = VGroup(score_plate(RESULT_RIGHT, "#392C50"),
                          T("Negative feelings", 28, FEELING).move_to(xy(RESULT_RIGHT, 0.87)).set_z_index(5),
                          T("Signs of a tilt", 31, TEXT).move_to(xy(RESULT_RIGHT, -0.23)).set_z_index(5))
        prior = VGroup(score_header("Placebo", RESULT_LEFT), score_header("Adrenaline\nunwarned", RESULT_RIGHT),
                       score_value("1.61", RESULT_LEFT), score_value("1.78", RESULT_RIGHT),
                       score_formula(), *comparison_bracket("No statistically significant gap"))
        self.add(room, actor, left, right, prior)
        self.at("studies found")
        self.play(FadeOut(VGroup(left, right, prior)), run_time=0.36)
        self.at("found no added", lead=0.04)
        self.play(FadeIn(happiness), run_time=0.51)
        self.at("negative feelings")
        self.play(FadeIn(negative), run_time=0.63)
        self.at("researchers disputed how")
        caveat = darken_label(boxed_label("Procedures disputed", EVENT, size=30, pad=0.16))
        caveat.move_to(xy(RESULT_CENTER, -1.38)).set_z_index(5)
        self.play(FadeIn(caveat, shift=UP * 0.12), run_time=0.67)
        self.at("back at the crash")
        self.play(FadeOut(VGroup(actor, happiness, negative, caveat)), run_time=0.40)
        self.play(ReplacementTransform(room, corridor()), run_time=0.62)
        body, raised, eyes = student(True, True)
        stack = books("impact")
        self.play(FadeIn(VGroup(body, raised, eyes, stack)), run_time=0.44)
        self.play(Transform(stack, books()), run_time=0.70)
        self.at("the theories point to")
        pulse_icon, fear, tag = heart(), emotion(), schematic()
        front, _, front_eyes = student(True, False)
        self.play(FadeIn(tag), GrowFromCenter(pulse_icon), Transform(body, front),
                  Transform(eyes, front_eyes), run_time=0.46)
        self.at("body feedback")
        feedback = body_feedback()
        self.play(Create(feedback), run_time=0.62)
        self.play(open_chip(fear, 0.27))
        self.play(FadeOut(VGroup(pulse_icon, feedback, fear)), run_time=0.18)
        self.at("parallel brain signals")
        core = Dot(xy(*BRAIN_XY), radius=0.16, color=EVENT).set_z_index(4)
        up, down = parallel_signals()
        self.play(FadeIn(core), run_time=0.20)
        self.play(Create(up), Create(down), run_time=0.62)
        self.play(open_chip(fear, 0.31), GrowFromCenter(pulse_icon, run_time=0.31))
        self.play(FadeOut(VGroup(core, up, down, fear, pulse_icon)), run_time=0.25)
        self.at("judging danger")
        danger = appraisal("Danger")
        up, down = appraisal_outputs()
        self.play(open_chip(danger, 0.23))
        self.play(Create(up), Create(down), run_time=0.35)
        self.play(FadeIn(fear), FadeIn(pulse_icon), run_time=0.25)
        self.play(FadeOut(VGroup(up, down, danger, fear, pulse_icon)), run_time=0.21)
        self.at("arousal paired with")
        gold, teal, joined = paired_signals()
        self.play(FadeIn(pulse_icon), FadeIn(danger), run_time=0.24)
        self.play(Create(gold), Create(teal), run_time=0.44)
        self.play(Create(joined), run_time=0.45)
        self.play(FadeIn(fear), run_time=0.38)
        self.finish()


class S12End(EndCard):
    LINE = "Emotion theories draw different paths from events to feelings."
