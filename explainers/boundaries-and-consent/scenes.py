"""One hallway schematic for words, cues, and everyday boundaries.

BLUE marks words, GOLD wordless cues, TEAL checks, GREEN boundaries and clear
permission, RED pressure or an invalid inference. People and sensory signals
use the house white, with a light grey floor track.
"""

from bp_parts import *
from bp_style import EndCard, SpokenScene, TitleCard

FLOOR = -2.43
LEFT_PERSON = -3.63
RIGHT_PERSON = 3.63
CLOSE = 2.72
PASSING = 2.97
LEAN = 0.11
FLOOR_FILL = "#343D49"
FLOOR_EDGE = "#AEB7C5"
PORTRAIT_FILL = "#303845"


def point(x, y):
    return np.array([x, y, 0.0])


def ink_line(start, end, color=TEXT, width=5):
    return Line(point(*start), point(*end), color=color, stroke_width=width).set_cap_style(CapStyleType.ROUND)


def solid(vertices, color=TEXT):
    return Polygon(*[point(*v) for v in vertices], stroke_width=0, fill_color=color, fill_opacity=1)


def figure(x, facing, *, lean=0, pose="rest", square=False):
    """Build a pose with a fixed point on the same floor track."""
    def local(u, v):
        return (u * facing, v)

    def limb(points, width):
        return VGroup(*[
            ink_line(local(*a), local(*b), width=width)
            for a, b in zip(points, points[1:])
        ])

    step = 0.41 if pose in ("step", "passing") else 0
    legs = VGroup(
        limb([(-0.31, 1.94), (-0.49, 1.04), (-0.64 - step, 0.12)], 28),
        limb([(0.31, 1.94), (0.46, 1.0), (0.57 + step, 0.12)], 28),
        limb([(-0.73 - step, 0.11), (-0.42 - step, 0.11)], 22),
        limb([(0.54 + step, 0.11), (0.88 + step, 0.11)], 22),
    )
    body = solid([local(*v) for v in [
        (-0.82, 3.59), (-0.48, 3.83), (0.48, 3.83), (0.82, 3.59),
        (0.57, 1.83), (0.36, 1.69), (-0.36, 1.69), (-0.57, 1.83),
    ]])
    neck = RoundedRectangle(width=0.49, height=0.59, corner_radius=0.12,
                            stroke_width=0, fill_color=TEXT, fill_opacity=1).move_to(point(0, 3.91))
    if square:
        head = RoundedRectangle(width=1.23, height=1.35, corner_radius=0.43,
                                stroke_width=0, fill_color=TEXT, fill_opacity=1)
    else:
        head = Ellipse(width=1.21, height=1.38, stroke_width=0, fill_color=TEXT, fill_opacity=1)
    head.move_to(point(0, 4.45))
    eye_x = -0.29 if pose == "away" else 0.27
    eyes = VGroup(Dot(point(*local(eye_x, 4.57)), radius=0.07, color=BG))
    if pose == "focus":
        eyes.add(Dot(point(*local(-0.17, 4.57)), radius=0.07, color=BG))

    outer = [(-0.67, 3.51), (-1.04, 2.77), (-0.93, 2.02)]
    inner = [(0.67, 3.51), (1.04, 2.77), (0.94, 2.03)]
    if pose == "greet":
        inner = [(0.66, 3.53), (1.29, 3.80), (2.45, 4.30)]
    elif pose in ("gesture", "ask"):
        inner = [(0.70, 3.54), (1.12, 2.91), (1.53, 3.25)]
    elif pose == "books":
        inner = [(0.70, 3.55), (1.10, 2.83), (1.36, 2.51)]
    elif pose == "shrug":
        outer = [(-0.72, 3.52), (-1.18, 2.97), (-1.48, 3.48)]
        inner = [(0.72, 3.52), (1.18, 2.97), (1.48, 3.48)]
    arms = VGroup(limb(outer, 24), limb(inner, 24))
    upper_body = VGroup(body, arms, neck, head, eyes)
    upper_body.rotate(lean * facing, about_point=point(0, 1.88))
    person = VGroup(legs, body, arms, neck, head, eyes).shift(point(x, FLOOR))
    person.head = VGroup(head, eyes)
    return person


def boundary(x, width=3.53):
    return Ellipse(width=width, height=0.95, color=GREEN, stroke_width=5,
                   fill_color=GREEN, fill_opacity=0.19).move_to(point(x, FLOOR + 0.05)).set_z_index(-1)


def hallway(*, ax=LEFT_PERSON, bx=RIGHT_PERSON, a_pose="rest", b_pose="rest",
            lean=0, a_ring=True, b_ring=False, ring_width=3.53):
    """The floor, figures, and personal limits share landmarks across cuts."""
    ground = Rectangle(width=13.07, height=1.19, stroke_width=0,
                       fill_color=FLOOR_FILL, fill_opacity=1).move_to(point(0, FLOOR - 0.595))
    track = ink_line((-6.52, FLOOR), (6.52, FLOOR), FLOOR_EDGE, 3.5)
    a = figure(ax, 1, lean=lean, pose=a_pose)
    b = figure(bx, -1, pose=b_pose, square=True)
    ring = boundary(ax, ring_width)
    other_ring = boundary(bx)
    stage = VGroup(ground, track).set_z_index(-2)
    tag = scope_tag(size=28, color=TEXT).shift(LEFT * 0.18)
    parts = [stage, ring] if a_ring else [stage]
    if b_ring:
        parts.append(other_ring)
    parts.extend((a, b, tag))
    world = VGroup(*parts)
    world.stage, world.ring, world.other_ring = stage, ring, other_ring
    world.a, world.b, world.tag = a, b, tag
    return world


def banner(text, color=TEXT, *, size=36, y=3.13):
    return fit_text(text, max_w=10.5, size=size, color=color, min_size=28, max_lines=1).move_to(point(0, y))


def word_tile(label=None, at=(0, 0.66)):
    if label:
        message = chip(label, BLUE, size=31, fill_opacity=0.18)
    else:
        box = RoundedRectangle(width=2.42, height=1.18, corner_radius=0.18,
                               color=BLUE, stroke_width=3.5, fill_color=BLUE, fill_opacity=0.43)
        lines = VGroup(ink_line((-0.79, 0.21), (0.81, 0.21), BLUE, 7),
                       ink_line((-0.79, -0.21), (0.39, -0.21), BLUE, 7))
        message = VGroup(box, lines)
    return message.move_to(point(*at))


def check_mark(color, width=0.64):
    mark = VMobject(color=color, stroke_width=8).set_points_as_corners([
        point(-0.30, 0), point(-0.08, -0.20), point(0.35, 0.25),
    ])
    return mark.set_cap_style(CapStyleType.ROUND).scale_to_fit_width(width)


def cross_mark(color=RED, size=0.57):
    mark = VGroup(ink_line((-0.28, -0.28), (0.28, 0.28), color, 7),
                  ink_line((-0.28, 0.28), (0.28, -0.28), color, 7))
    return mark.scale_to_fit_width(size)


def arrow_path(start, end, color, angle=0.5, width=5):
    path = ArcBetweenPoints(point(*start), point(*end), angle=angle, color=color, stroke_width=width)
    direction = path.get_end() - path.point_from_proportion(0.95)
    unit = direction / np.linalg.norm(direction)
    back = path.get_end() - 0.24 * unit
    normal = np.array([-unit[1], unit[0], 0])
    tip = solid([(p[0], p[1]) for p in (path.get_end(), back + 0.13 * normal, back - 0.13 * normal)], color)
    return VGroup(path, tip)


def exchange(direction, color, *, y=1.69, bend=0.67):
    return arrow_path((-2.02 * direction, y), (2.02 * direction, y), color, bend, width=9)


def check_exchange():
    return exchange(1, TEAL, y=-0.48, bend=-0.78)


def direct_exchange():
    return exchange(-1, TEAL, y=0.78, bend=-0.62)


def draw_arrow(arrow):
    return Succession(Create(arrow[0], run_time=0.86), FadeIn(arrow[1], run_time=0.14))


def trace(arrow, color):
    token = Dot(arrow[0].get_start(), radius=0.25, color=color)
    return Succession(FadeIn(token, run_time=0.11), MoveAlongPath(token, arrow[0], run_time=0.76),
                      FadeOut(token, run_time=0.13))


def lean_cue():
    return arrow_path((-4.76, 0.61), (-5.94, 1.22), GOLD, angle=-0.38, width=7)


def tone_rings(at, color=GOLD, facing=-1):
    return VGroup(*[
        Arc(radius=r, start_angle=-0.66 if facing == 1 else PI - 0.66, angle=1.32,
            arc_center=point(*at), color=color, stroke_width=5)
        for r in (0.27, 0.51, 0.77)
    ])


def floor_spacing():
    left, right, height = -2.10, 1.80, -1.83
    return VGroup(ink_line((left, height), (right, height), GOLD, 5),
                  ink_line((left, height - 0.17), (left, height + 0.17), GOLD, 5),
                  ink_line((right, height - 0.17), (right, height + 0.17), GOLD, 5))


def books():
    stack = VGroup()
    for i, tilt in enumerate((-0.12, -0.035, 0.045)):
        volume = RoundedRectangle(width=1.22, height=0.25, corner_radius=0.05, color=BG,
                                  stroke_width=2.5, fill_color=TEXT, fill_opacity=1)
        volume.rotate(tilt).move_to(point(-2.72, 0.16 + 0.24 * i))
        stack.add(volume)
    return stack


def headphones(x):
    arch = Arc(radius=0.69, start_angle=0.0, angle=PI, arc_center=point(x, 2.05),
               color=TEXT, stroke_width=7)
    cups = VGroup(*[
        RoundedRectangle(width=0.24, height=0.49, corner_radius=0.1, stroke_color=BG,
                         stroke_width=3, fill_color=TEXT, fill_opacity=1).move_to(point(x + offset, 1.99))
        for offset in (-0.65, 0.65)
    ])
    return VGroup(arch, cups)


def prediction_card():
    card = question_card("Is the high-five enough?", ("○  yes", "○  no"),
                         y=3.13, size=46, chip_size=37)
    card.question.set_x(0)
    card.chips.move_to(point(0, 1.89))
    return card


def passing_hall():
    return hallway(bx=PASSING, lean=LEAN, a_pose="books", b_pose="passing")


def opening_message():
    return word_tile()


class S00Hook(SpokenScene):
    def construct(self):
        world = hallway()
        question = banner("Same step, different reaction?", GOLD, size=41)
        lean = lean_cue()
        self.add(world, question)
        self.at("one step closer")
        self.play(Transform(world.b, figure(CLOSE + 0.27, -1, pose="step", square=True)), run_time=1.05)
        self.at("feel friendly")
        self.play(Transform(world.b, figure(CLOSE, -1, square=True)), run_time=1.30)
        self.at("yet uncomfortable")
        self.play(Transform(world.a, figure(LEFT_PERSON, 1, lean=LEAN)), draw_arrow(lean), run_time=1.45)
        self.at("a brief text")
        tile = opening_message()
        self.play(FadeOut(question, run_time=0.45), FadeOut(lean, run_time=1.48),
                  FadeIn(tile, shift=RIGHT * 1.16, scale=0.55, run_time=1.48))
        self.at("reading opposite meanings")
        doubt = T("?", 55, RED, weight=BOLD).move_to(point(0, 1.75))
        self.play(GrowFromCenter(doubt), run_time=0.67)
        self.at("Everyday choices")
        self.play(Transform(world.a, figure(LEFT_PERSON, 1)), run_time=1.05)
        self.at("stop guessing")
        reply = arrow_path((1.45, -0.10), (-1.85, -0.10), TEAL, -0.50, width=9)
        self.play(FadeOut(doubt), draw_arrow(reply), run_time=0.84)
        self.wait(0.80)
        self.play(FadeOut(reply), run_time=0.28)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Words, Cues, and Everyday Boundaries"
    LESSON = "Communication, Boundaries and Consent"

    def construct(self):
        world = hallway(bx=CLOSE)
        title = T(self.TITLE, 46, TEXT, font=TITLE_FONT).move_to(point(0, 3.11))
        self.add(world, opening_message())
        self.play(FadeIn(title), run_time=0.40)
        self.wait(1.25)
        self.play(FadeOut(title), run_time=0.35)


def sensory_head():
    contour = VMobject(stroke_color=TEXT, stroke_width=4, fill_color=PORTRAIT_FILL, fill_opacity=1)
    contour.set_points_smoothly([
        point(-4.50, -2.22), point(-4.57, -1.44), point(-5.29, -0.43),
        point(-5.42, 1.24), point(-4.51, 2.44), point(-2.47, 2.44),
        point(-1.52, 1.48), point(-1.30, 0.63), point(-0.83, -0.02),
        point(-1.38, -0.33), point(-1.47, -1.34), point(-2.52, -1.63),
        point(-2.70, -2.22),
    ])
    contour.close_path()
    return contour


def ear_icon():
    ear = Arc(radius=0.41, start_angle=-1.10, angle=5.64, color=TEXT, stroke_width=6)
    inner = Arc(radius=0.22, start_angle=-1.43, angle=4.86, color=TEXT, stroke_width=4)
    return VGroup(ear, inner).stretch(1.28, 1).move_to(point(-3.28, -0.76))


def eye_icon():
    at = point(-1.91, 0.62)
    shell = VGroup(ArcBetweenPoints(at + LEFT * 0.38, at + RIGHT * 0.38, angle=-1.20, color=TEXT, stroke_width=5),
                   ArcBetweenPoints(at + LEFT * 0.38, at + RIGHT * 0.38, angle=1.20, color=TEXT, stroke_width=5))
    return VGroup(shell, Dot(at + RIGHT * 0.09, radius=0.105, color=TEXT))


def brain_icon():
    outer = VMobject(stroke_color=TEXT, stroke_width=5, fill_color=TEXT, fill_opacity=0.14)
    outer.set_points_smoothly([point(*v) for v in [
        (-4.58, 1.10), (-4.66, 1.54), (-4.38, 1.94), (-3.94, 2.00),
        (-3.65, 2.09), (-3.25, 2.02), (-2.95, 1.77), (-2.82, 1.36),
        (-3.10, 1.04), (-3.48, 0.92), (-3.95, 0.92), (-4.26, 0.92), (-4.58, 1.10),
    ]])
    outer.close_path()
    folds = VGroup(
        ArcBetweenPoints(point(-4.32, 1.81), point(-4.04, 1.20), angle=1.4, color=TEXT, stroke_width=3),
        ArcBetweenPoints(point(-3.69, 1.90), point(-3.50, 1.23), angle=-1.2, color=TEXT, stroke_width=3),
        ArcBetweenPoints(point(-3.14, 1.76), point(-3.17, 1.28), angle=1.24, color=TEXT, stroke_width=3),
    )
    return VGroup(outer, folds)


def sensory_labels():
    return (
        T("Ear receptors", 33, TEXT).move_to(point(3.40, -0.40)),
        T("Eye receptors", 33, TEXT).move_to(point(3.40, 1.20)),
        T("Context and memory", 35, TEXT).move_to(point(-3.15, 3.06)),
    )


def sensory_paths():
    waves = tone_rings((-2.02, -0.84), TEXT)
    rays = VGroup(*[
        ink_line((1.57, y + 0.19), (-1.54, end_y), TEXT, 3.4)
        for y, end_y in [(0.44, 0.52), (0.67, 0.62), (0.90, 0.72)]
    ])
    via_ear = arrow_path((-3.40, -0.22), (-3.89, 0.82), TEXT, angle=0.69, width=4)
    via_eye = arrow_path((-2.30, 0.69), (-2.96, 1.03), TEXT, angle=-0.44, width=4)
    return waves, rays, via_ear, via_eye


class S02SensesAndChannels(SpokenScene):
    def construct(self):
        world = hallway(bx=CLOSE)
        tile = opening_message()
        self.add(world, tile)
        self.at("talk pairs two")
        speech = arrow_path((1.84, 2.30), (-2.02, 2.30), BLUE, 0.67, width=9)
        self.play(draw_arrow(speech), run_time=1.75)
        self.at("Spoken or written")
        waves = tone_rings((1.85, 1.65), TEXT)
        self.play(Create(waves), tile.animate.move_to(point(-0.82, -0.86)), run_time=1.48)
        self.at("verbal communication")
        verbal = banner("Verbal communication", BLUE)
        self.play(FadeOut(tile), FadeIn(verbal), run_time=0.62)
        self.at("Tone posture")
        tone = tone_rings((1.85, 1.65))
        self.play(FadeOut(verbal), FadeOut(speech), ReplacementTransform(waves, tone), run_time=0.83)
        self.at("gestures and spacing")
        arc = arrow_path((0.84, 0.10), (0.64, 1.18), GOLD, -0.35)
        floor_spacing_marker = floor_spacing()
        self.play(Transform(world.b, figure(CLOSE, -1, pose="gesture", square=True)), draw_arrow(arc),
                  Create(floor_spacing_marker), run_time=1.10)
        self.at("nonverbal cues")
        label = banner("Nonverbal cues", GOLD)
        self.play(FadeIn(label), run_time=0.52)

        self.at("Inner ear receptors", lead=0.75)
        head_seed = world.a.head[0].copy()
        self.add(head_seed)
        portrait = sensory_head()
        self.play(ReplacementTransform(head_seed, portrait), FadeOut(world.a), FadeOut(world.b),
                  FadeOut(world.ring), FadeOut(tone), FadeOut(arc), FadeOut(floor_spacing_marker), FadeOut(label),
                  run_time=1.02)
        ear, eye, brain = ear_icon(), eye_icon(), brain_icon()
        ear_label, eye_label, context = sensory_labels()
        waves, rays, via_ear, via_eye = sensory_paths()
        waves.shift(RIGHT * 0.84)
        self.play(Create(ear), FadeIn(ear_label), run_time=0.77)
        self.at("speech vibrations")
        self.play(LaggedStart(*[Create(w) for w in waves], lag_ratio=0.44), run_time=0.63)
        self.play(waves.animate.shift(LEFT * 0.84), run_time=0.76)
        self.at("while eye receptors")
        self.play(Create(eye), FadeIn(eye_label), run_time=0.82)
        self.at("respond to light")
        self.play(LaggedStart(*[Create(ray) for ray in rays], lag_ratio=0.33), run_time=1.33)
        self.at("Nerves carry both")
        self.play(draw_arrow(via_ear), draw_arrow(via_eye), run_time=1.37)
        self.at("the brain")
        self.play(Create(brain), run_time=0.95)
        self.at("context and memory")
        self.play(FadeIn(context), trace(via_ear, TEXT), trace(via_eye, TEXT),
                  brain[0].animate.set_fill(TEXT, opacity=0.52), run_time=2.08)
        self.finish()


def thought_pair():
    results = VGroup()
    for p, direction in [((-1.04, 1.56), 1), ((1.04, 1.56), -1)]:
        disk = Circle(radius=0.47, color=RED, stroke_width=3, fill_color=RED, fill_opacity=0.13).move_to(point(*p))
        sign = arrow_path((-0.23 * direction, 0), (0.23 * direction, 0), RED, 0, 5).move_to(point(*p))
        results.add(VGroup(disk, sign))
    return results


def expression(at, style):
    x, y = at
    specs = ((1.15, 1.20, 0.75), (1.35, 1.04, 0), (1.04, 1.33, -0.82))
    width, height, bend = specs[style]
    outline = Ellipse(width=width, height=height, stroke_color=GOLD, stroke_width=4,
                      fill_color=GOLD, fill_opacity=0.32).move_to(point(x, y))
    eyes = VGroup(*[Dot(point(x + dx, y + 0.19), radius=0.055, color=GOLD) for dx in (-0.23, 0.23)])
    mouth = ArcBetweenPoints(point(x - 0.22, y - 0.13), point(x + 0.22, y - 0.13),
                             angle=bend, color=GOLD, stroke_width=4)
    return VGroup(outline, eyes, mouth)


class S03MissingCues(SpokenScene):
    def construct(self):
        world = hallway(bx=CLOSE, b_pose="gesture")
        portrait, ear, eye, brain = sensory_head(), ear_icon(), eye_icon(), brain_icon()
        brain[0].set_fill(TEXT, opacity=0.52)
        senses = VGroup(ear, eye, brain, *sensory_labels(), *sensory_paths())
        self.add(world.stage, world.tag, portrait, senses)
        self.at("brain combines both")
        self.play(brain[0].animate.set_fill(TEXT, opacity=0.19),
                  trace(senses[-2], TEXT), trace(senses[-1], TEXT), run_time=1.38)
        self.at("missing one channel")
        head_seed = world.a.head[0].copy()
        self.play(FadeOut(senses), run_time=0.32)
        self.play(ReplacementTransform(portrait, head_seed),
                  FadeIn(world.a), FadeIn(world.b), FadeIn(world.ring), run_time=1.18)
        self.remove(head_seed)
        divider = VGroup(*[DashedLine(point(0, low), point(0, high), color=GREY,
                                     stroke_width=3.5, dash_length=0.19)
                           for low, high in ((-2.07, -0.93), (0.23, 1.89), (2.75, 2.98))])
        tones = tone_rings((1.85, 1.65))
        posture = arrow_path((3.78, -0.63), (4.64, -0.15), GOLD, 0.39)
        self.add(tones, posture)
        self.at("Written texts keep")
        written = chip("written words", BLUE, size=28, fill_opacity=0.18).move_to(point(-0.45, -0.35))
        self.play(Create(divider), FadeIn(written, shift=LEFT * 0.35), run_time=1.31)
        self.at("but leave out")
        self.play(FadeOut(tones), FadeOut(posture), Transform(world.b, figure(CLOSE, -1, square=True)), run_time=1.45)
        self.at("posture")
        thoughts = thought_pair()
        doubt = T("?", 42, RED, weight=BOLD).move_to(point(0, 2.35))
        self.play(GrowFromCenter(thoughts[0]), GrowFromCenter(thoughts[1]), FadeIn(doubt), run_time=0.95)
        self.at("Even face -to -face")
        self.play(FadeOut(divider), FadeOut(written), FadeOut(thoughts), run_time=1.05)
        self.at("facial expressions")
        face = expression((0, 0.76), 0).scale(1.90)
        self.play(GrowFromCenter(face), run_time=0.85)
        self.at("vary widely")
        self.play(Transform(face, expression((0, 0.76), 1).scale(1.90)), run_time=1.21)
        self.at("people and situations")
        self.play(Transform(face, expression((0, 0.76), 2).scale(1.90)), run_time=1.17)
        self.at("cues alone")
        self.play(FadeOut(face), FadeOut(doubt), run_time=1.05)
        self.finish()


def plan(at, alternate=False, color=BLUE):
    bars = VGroup(*[
        RoundedRectangle(width=w, height=0.16, corner_radius=0.07,
                         stroke_width=0, fill_color=color, fill_opacity=1)
        .move_to(point(-0.41 + w / 2, 0.35 - 0.34 * i))
        for i, w in enumerate((0.85, 0.40, 0.65) if alternate else (0.40, 0.85, 0.65))
    ])
    card = RoundedRectangle(width=1.21, height=1.36, corner_radius=0.16,
                            color=color, stroke_width=3, fill_color=color, fill_opacity=0.34)
    return VGroup(card, bars).scale(1.16).move_to(point(*at))


class S04ActiveListening(SpokenScene):
    def construct(self):
        world = hallway(bx=CLOSE)
        self.add(world)
        self.at("careful listening")
        message = exchange(-1, BLUE, y=1.66, bend=0.66)
        self.play(draw_arrow(message), run_time=1.38)
        self.at("active listening")
        sent = plan((1.0, 0.38))
        self.play(FadeIn(sent), run_time=0.32)
        self.play(sent.animate.move_to(point(-0.89, 0.38)), run_time=1.48)
        self.at("Staying quiet")
        quiet = chip("Quiet only", TEXT, size=31).move_to(point(0, 3.02))
        intended = plan((0.74, 0.53))
        heard = plan((-0.89, 0.53), alternate=True, color=RED)
        self.play(FadeIn(quiet), FadeIn(intended, shift=RIGHT * 0.34), FadeOut(sent), run_time=1.25)
        self.at("never checks")
        self.play(FadeIn(heard, shift=LEFT * 0.37), run_time=1.33)
        self.at("Instead focus fully")
        self.play(FadeOut(quiet), Transform(world.a, figure(LEFT_PERSON, 1, pose="focus")), run_time=1.44)
        self.at("restate the main point")
        response = check_exchange().shift(DOWN * 0.37)
        self.play(draw_arrow(response), run_time=1.91)
        self.at("ask if you got it right")
        echo = plan((0.89, -1.08), alternate=True, color=TEAL).scale(0.71)
        echo.move_to(point(-0.86, -1.18))
        self.play(FadeIn(echo), run_time=0.34)
        self.play(echo.animate.move_to(point(0.86, -1.18)), run_time=1.13)
        self.play(FadeOut(echo), run_time=0.29)
        self.at("A paraphrase check")
        label = banner("Paraphrase check", TEAL)
        self.play(FadeIn(label), trace(message, BLUE), run_time=1.24)
        self.at("catch mix -ups")
        self.play(Transform(heard, plan((-0.89, 0.53), color=TEAL)),
                  Transform(intended, plan((0.74, 0.53), color=TEAL)), run_time=0.80)
        self.at("acts on a guess")
        self.play(FadeOut(message), run_time=0.70)
        self.wait(self.narration_s - self.elapsed())
        self.play(FadeOut(heard), FadeOut(intended), FadeOut(label), run_time=0.33)
        self.finish()


def space_bar():
    desk_edge = RoundedRectangle(width=2.52, height=0.90, corner_radius=0.12, color=GREEN,
                                 stroke_width=3, fill_color=GREEN, fill_opacity=0.32)
    span = floor_spacing().stretch(0.46, 0).set_color(GREEN).move_to(ORIGIN)
    return VGroup(desk_edge, span).move_to(point(-0.87, -1.10))


def sketchbook():
    cover = RoundedRectangle(width=1.47, height=1.75, corner_radius=0.14, color=GREEN,
                             stroke_width=5, fill_color=FLOOR_FILL, fill_opacity=1)
    spine = ink_line((-0.47, -0.63), (-0.47, 0.63), GREEN, 5)
    paper = ink_line((-0.33, -0.62), (0.51, -0.62), TEXT, 3)
    return VGroup(cover, spine, paper).move_to(point(-1.11, -0.76))


class S05GuidingIdeaAndBoundaries(SpokenScene):
    def construct(self):
        world = hallway(bx=CLOSE, a_pose="focus")
        response = check_exchange().shift(DOWN * 0.37)
        self.add(world, response)
        self.at("clear messages")
        speech = word_tile("Clear words", at=(0, 1.19))
        self.play(FadeIn(speech, shift=LEFT * 0.50), run_time=1.22)
        self.at("careful listening")
        self.play(trace(response, TEAL), run_time=1.34)
        self.at("respected boundaries")
        self.play(Transform(world.ring, boundary(LEFT_PERSON, 4.10).set_fill(opacity=0.40)), run_time=1.40)
        self.at("coordinate without guessing")
        confirm = check_mark(TEAL, 0.79).move_to(point(0, 0.32))
        self.play(Create(confirm), run_time=1.10)
        self.at("A boundary is")
        label = caption("Personal boundary", size=31, color=TEXT, y=-3.34).set_x(LEFT_PERSON)
        self.play(FadeOut(response), FadeOut(confirm), FadeOut(speech), FadeIn(label), run_time=1.18)
        self.at("space belongings time")
        limits = boxed_label("Space · belongings\nTime · privacy", color=GREEN, size=28,
                             pad=0.27, fill_opacity=0.26).move_to(point(-0.45, 2.55))
        limits.label.set_color(TEXT)
        self.play(FadeIn(limits), world.ring.animate.set_stroke(width=9).set_fill(opacity=0.61), run_time=2.05)
        self.at("or privacy")
        self.play(world.ring.animate.set_stroke(width=5).set_fill(opacity=0.19), run_time=1.00)
        self.at("Wanting arms length")
        spacing = space_bar()
        space_label = banner("Space", GREEN).set_x(-0.65)
        self.play(Create(spacing), FadeOut(limits), run_time=0.66)
        self.play(FadeIn(space_label), run_time=0.47)
        self.at("keeping a sketchbook")
        notebook = sketchbook()
        private_label = banner("Belongings and privacy", GREEN)
        self.play(ReplacementTransform(spacing, notebook), swap(space_label, private_label), run_time=1.35)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        world = hallway(bx=CLOSE, a_pose="focus", ring_width=4.10)
        notebook = sketchbook()
        private_label = banner("Belongings and privacy", GREEN)
        boundary_label = caption("Personal boundary", size=31, color=TEXT, y=-3.34).set_x(LEFT_PERSON)
        self.add(world, notebook, private_label, boundary_label)
        self.at("Personal limits can change")
        self.play(Transform(world.a, figure(-2.45, 1)),
                  Transform(world.b, figure(2.45, -1, pose="step", square=True)),
                  Transform(world.ring, boundary(-2.45)), FadeOut(notebook), FadeOut(private_label),
                  FadeOut(boundary_label), run_time=1.68)
        self.at("a teammate enjoys")
        self.play(Transform(world.a, figure(-2.45, 1, pose="greet")),
                  Transform(world.b, figure(2.45, -1, pose="greet", square=True)), run_time=1.46)
        self.at("right after a win")
        self.play(Transform(world.a, figure(-2.45, 1)),
                  Transform(world.b, figure(2.45, -1, square=True)), run_time=1.18)

        self.at("Minutes later")
        self.play(Transform(world.a, figure(LEFT_PERSON, 1, pose="books")),
                  Transform(world.b, figure(PASSING + 0.36, -1, pose="step", square=True)),
                  Transform(world.ring, boundary(LEFT_PERSON)), run_time=1.08)
        stack = books()
        self.at("carrying books")
        self.play(FadeIn(stack, shift=UP * 0.19), run_time=0.49)
        self.at("lean away")
        cue = lean_cue()
        self.play(Transform(world.a, figure(LEFT_PERSON, 1, lean=LEAN, pose="books")),
                  draw_arrow(cue), run_time=1.24)

        self.at("Does that earlier")
        card = prediction_card()
        self.play(FadeIn(card.question), run_time=0.72)
        self.at("whether stepping close")
        self.play(FadeIn(card.chips[0]), FadeIn(card.chips[1]),
                  Transform(world.b, figure(PASSING + 0.32, -1, pose="passing", square=True)), run_time=1.23)
        self.at("fits their boundary")
        self.play(Transform(world.b, figure(PASSING, -1, pose="passing", square=True)),
                  run_time=2.14, rate_func=linear)
        self.finish()


class S07PredictPause(NarratedScene):
    def construct(self):
        self.add(passing_hall(), books(), lean_cue(), prediction_card())
        self.wait(self.narration_s)


class S08Reveal(SpokenScene):
    def construct(self):
        world = passing_hall()
        stack, cue, card = books(), lean_cue(), prediction_card()
        yes, no = card.chips
        self.add(world, stack, cue, card)
        self.at("No")
        selected = chip("●  no", TEAL, size=37, fill_opacity=0.60).move_to(no.get_center())
        selected[1].set_color(TEXT)
        self.remove(no)
        self.add(selected)
        self.play(Transform(world.b, figure(PASSING + 0.50, -1, pose="step", square=True)),
                  run_time=0.73, rate_func=linear)
        self.at("Boundaries shift")
        self.play(Transform(world.b, figure(RIGHT_PERSON, -1, square=True)), run_time=1.44)
        self.at("the moment")
        self.play(FadeOut(card.question), FadeOut(yes), FadeOut(selected), run_time=0.67)
        self.at("Wordless cues")
        self.play(cue[0].animate.set_stroke(width=10), run_time=1.12)
        self.at("wearing headphones")
        headset = headphones(LEFT_PERSON)
        self.play(ReplacementTransform(stack, headset), FadeOut(cue),
                  Transform(world.a, figure(LEFT_PERSON, 1, pose="away")), run_time=1.24)
        self.at("signal a limit")
        halo = Arc(radius=0.89, start_angle=0.28, angle=2.57, color=GOLD, stroke_width=6,
                   arc_center=point(LEFT_PERSON, 2.05))
        self.play(Create(halo), world.ring.animate.set_fill(opacity=0.44), run_time=1.22)
        self.at("cues can still be misread")
        doubt = boxed_label("?", color=RED, size=88, pad=0.46,
                            fill_opacity=0.32).move_to(point(0, 1.79))
        self.play(FadeIn(doubt), FadeOut(halo), world.ring.animate.set_fill(opacity=0.19), run_time=1.09)
        self.at("checking directly")
        question = direct_exchange()
        self.play(FadeOut(doubt), FadeOut(headset), draw_arrow(question),
                  Transform(world.a, figure(LEFT_PERSON, 1)),
                  Transform(world.b, figure(RIGHT_PERSON, -1, pose="ask", square=True)), run_time=1.19)
        lab = banner("Ask directly", TEAL)
        self.play(FadeIn(lab), run_time=0.63)
        self.finish()


def consent_gate(opened):
    color = GREEN if opened else RED
    left, right, bottom, top = -0.92, 0.92, -1.56, 0.46
    posts = VGroup(ink_line((left, bottom), (left, top), color, 10),
                   ink_line((right, bottom), (right, top), color, 10))
    edge = (0.50, -0.45) if opened else (right, -0.43)
    door = VGroup(ink_line((left, -0.43), edge, color, 8),
                  ink_line((left, -0.96), (edge[0], edge[1] - 0.54), color, 8))
    if opened:
        door.stretch(0.54, 0, about_point=point(left, -0.43)).shift(UP * 0.10)
    mark = check_mark(color, 0.78) if opened else cross_mark(color, 0.68)
    panels = VGroup(*[solid([(left, y - 0.09), (edge[0], edge[1] + y + 0.43 - 0.09),
                            (edge[0], edge[1] + y + 0.43 + 0.09), (left, y + 0.09)], color)
                      for y in (-0.43, -0.96)])
    if opened:
        panels.stretch(0.54, 0, about_point=point(left, -0.43)).shift(UP * 0.10)
    return VGroup(posts, panels, door, mark.move_to(point(0, 0.90))).stretch(1.38, 0)


class S09ConsentRules(SpokenScene):
    def construct(self):
        world = hallway(b_pose="ask")
        question = direct_exchange()
        ask = banner("Ask directly", TEAL)
        self.add(world, question, ask)
        self.at("Checking directly")
        permission_tile = word_tile(at=(1.70, -1.24)).scale(0.80)
        self.play(FadeIn(permission_tile), run_time=0.38)
        self.play(permission_tile.animate.move_to(point(-1.17, -1.24)), run_time=1.23)
        self.at("everyday consent")
        consent = banner("Everyday consent", TEAL)
        self.play(swap(ask, consent), FadeOut(permission_tile), run_time=0.77)
        self.at("Consent is clear")
        self.play(Transform(world.a, figure(LEFT_PERSON, 1, pose="focus")),
                  world.ring.animate.set_fill(opacity=0.45), run_time=0.60)
        self.at("freely given permission", lead=0.68)
        reply = exchange(1, GREEN, y=-0.50, bend=-0.65)
        freely = boxed_label("Freely given", color=GREEN, size=35,
                             pad=0.27, fill_opacity=0.31).move_to(point(0, 2.02))
        self.play(FadeIn(freely, run_time=0.35), draw_arrow(reply),
                  world.ring.animate(run_time=1.0).set_fill(opacity=0.19))
        self.at("specific action and scope", lead=0.05)
        action = chip("What action?", TEAL, size=30).move_to(point(0, 2.02))
        self.play(swap(freely, action), run_time=1.10)
        self.at("Scope means what")
        when = chip("When?", TEAL, size=30).move_to(point(0, -1.63))
        self.play(FadeIn(when, scale=0.55), trace(question, TEAL), run_time=1.58)

        self.at("Wait for a clear yes", lead=0.40)
        gate = consent_gate(True)
        clear = banner("Clear yes", GREEN, size=40)
        self.play(FadeOut(reply), FadeOut(question), FadeOut(action), FadeOut(when),
                  FadeIn(gate), swap(consent, clear), run_time=0.45)
        self.at("silence", lead=0)
        silence = banner("Silence is not yes", RED, size=40)
        barred = consent_gate(False)
        self.play(FadeOut(clear), run_time=0.20)
        self.play(ReplacementTransform(gate, barred), FadeIn(silence), run_time=0.45)
        self.at("looking away")
        self.play(Transform(world.a, figure(LEFT_PERSON, 1, lean=0.07, pose="away")), run_time=0.72)
        self.at("a shrug")
        self.play(Transform(world.a, figure(LEFT_PERSON, 1, pose="shrug")), run_time=0.94)
        self.finish()


def calculator():
    case = RoundedRectangle(width=1.38, height=1.77, corner_radius=0.16, color=TEXT,
                            stroke_width=4, fill_color=FLOOR_FILL, fill_opacity=1)
    display = RoundedRectangle(width=0.93, height=0.28, corner_radius=0.05,
                               color=TEXT, stroke_width=2.5, fill_color=BG, fill_opacity=1).move_to(UP * 0.49)
    keys = VGroup(*[Dot(point(0.36 * col, 0.06 - row * 0.29), radius=0.062, color=TEXT)
                    for col in (-1, 0, 1) for row in range(3)])
    return VGroup(case, display, keys).move_to(point(-1.65, -0.83))


def calendar_page():
    cover = RoundedRectangle(width=1.10, height=1.17, corner_radius=0.11, color=TEXT,
                             stroke_width=4, fill_color=FLOOR_FILL, fill_opacity=1)
    header = ink_line((-0.54, 0.21), (0.54, 0.21), TEXT, 3)
    tabs = VGroup(ink_line((-0.27, 0.41), (-0.27, 0.69), TEXT, 5),
                  ink_line((0.27, 0.41), (0.27, 0.69), TEXT, 5))
    days = VGroup(*[Dot(point(col * 0.24, 0.01 - 0.25 * row), radius=0.046, color=TEXT)
                    for col in (-1, 0, 1) for row in range(2)])
    return VGroup(cover, header, tabs, days).move_to(point(1.32, -0.42))


UPDATED = 4.42
STEP_BACK = 4.47


class S10ScopeAndUpdates(SpokenScene):
    def construct(self):
        world = hallway(a_pose="shrug", b_pose="ask")
        gate = consent_gate(False)
        silence = banner("Silence is not yes", RED, size=40)
        self.add(world, gate, silence)
        self.at("matches the scope")
        scope = banner("Match the scope", TEAL)
        self.play(FadeOut(gate), swap(silence, scope),
                  Transform(world.a, figure(LEFT_PERSON, 1)), run_time=1.37)
        self.at("allows updates")
        bookend = exchange(-1, TEAL, y=1.28, bend=-0.45)
        self.play(draw_arrow(bookend), run_time=1.30)

        self.at("borrow a calculator")
        device = calculator()
        self.play(FadeOut(bookend), FadeIn(device, shift=UP * 0.27), run_time=0.74)
        self.at("once")
        today = chip("Today only", GREEN, size=31).move_to(point(0.50, 1.16))
        self.play(FadeIn(today), run_time=0.60)
        self.at("does not cover")
        calendar = calendar_page()
        self.play(FadeIn(calendar, shift=UP * 0.25), run_time=0.69)
        self.at("next week")
        blocked = cross_mark(RED, 0.80).move_to(point(-0.20, -0.55))
        next_week = chip("Next week", TEXT, size=31).move_to(point(0.50, 1.16))
        self.play(Rotate(calendar, angle=-0.18, rate_func=there_and_back), swap(today, next_week),
                  FadeIn(blocked), run_time=1.04)
        self.at("ongoing permission")
        ongoing = banner("Ask about ongoing use", TEAL, size=33)
        self.play(swap(scope, ongoing), run_time=1.27)

        self.at("And people can update")
        update = banner("Allow updates", TEAL, size=39)
        self.play(FadeOut(device), FadeOut(calendar), FadeOut(next_week), FadeOut(blocked),
                  swap(ongoing, update), run_time=0.66)
        self.at("update their choice")
        limit = chip("No", BLUE, size=32).move_to(point(0, 1.20))
        self.play(FadeIn(limit, shift=RIGHT * 0.31), run_time=0.86)
        self.at("accept they're no calmly")
        self.play(Transform(world.ring, boundary(LEFT_PERSON, UPDATED)),
                  Transform(world.b, figure(STEP_BACK, -1, square=True)), run_time=1.30)
        self.at("without pushing")
        self.play(FadeOut(update), FadeOut(limit), run_time=0.75)
        self.finish()


class S11ReturnAndHandoff(SpokenScene):
    def construct(self):
        world = hallway(bx=STEP_BACK, ring_width=UPDATED)
        self.add(world)
        self.at("clear words")
        tile = word_tile(at=(0, 1.33))
        self.play(FadeIn(tile, shift=LEFT * 0.55), run_time=0.55)
        self.at("with cues")
        cue = tone_rings((2.79, 1.63))
        self.play(Create(cue), run_time=0.70)
        self.at("checking meaning aloud")
        response = check_exchange()
        self.play(draw_arrow(response), run_time=1.33)
        self.at("asking permission")
        request = direct_exchange().shift(DOWN * 0.21)
        self.play(draw_arrow(request), run_time=1.28)
        self.at("replace guesswork")
        checked = plan((1.0, -1.23), color=TEAL).scale(0.88)
        self.play(FadeIn(checked, shift=RIGHT * 0.65), FadeOut(request), run_time=1.41)

        self.at("Boundaries work both ways")
        self.play(Transform(world.b, figure(RIGHT_PERSON, -1, square=True)),
                  Transform(world.ring, boundary(LEFT_PERSON)), FadeOut(checked), run_time=1.25)
        self.at("for space")
        world.other_ring.move_to(point(RIGHT_PERSON, FLOOR + 0.05))
        self.play(Create(world.other_ring), run_time=1.05)
        self.at("belongings and privacy")
        self.play(world.ring.animate.set_fill(opacity=0.29),
                  world.other_ring.animate.set_fill(opacity=0.29), run_time=1.73)
        self.at("Next how can you")
        self.play(FadeOut(tile), FadeOut(response), FadeOut(cue), run_time=0.84)
        self.at("limit under pressure")
        pressure = solid([(4.84, 0.73), (5.45, 0.14), (5.45, 0.48), (6.18, 0.48),
                          (6.18, 0.98), (5.45, 0.98), (5.45, 1.32)], RED).set_opacity(0.79)
        self.play(FadeIn(pressure, shift=LEFT * 0.42), run_time=1.14)
        self.at("personal space differ")
        baseline = ink_line((-4.25, -3.15), (4.25, -3.15), FLOOR_EDGE, 4)
        ticks = [ink_line((i * 0.46, -3.14), (i * 0.46, -2.72 if i % 3 == 0 else -2.90),
                          FLOOR_EDGE, 4) for i in range(-9, 10)]
        self.play(Create(baseline), LaggedStart(*[Create(tick) for tick in ticks], lag_ratio=0.10),
                  run_time=1.80)
        self.finish()


class S12End(EndCard):
    LINE = "Clear words, active listening, and consent reduce guesswork about boundaries."
