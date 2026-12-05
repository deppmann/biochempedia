"""Emotion Networks and Social Context.

Color map: TEXT white for events and setting, GOLD for bodily arousal,
TEAL for appraisal, violet for felt emotion, and coral for expression.
The corridor, cast, and books keep their landmarks across the crash replay.
"""
from bp_parts import *

CORAL = RED
VIOLET = "#A888E0"
WALL = "#222C3C"
RECESS = "#182230"
FLOOR = "#344256"
STAIR = "#3F4E62"
TRIM = "#556378"
SILHOUETTE = "#253248"
JACKET = "#43556F"
PROFILE = "#34465F"

config.background_color = BG


def p(x, y):
    return np.array([x, y, 0.0])


def shape(start, *segments, fill=None, stroke=None, width=3, opacity=1):
    """A diagram outline, drawn with straight segments and cubic controls."""
    art = VMobject(fill_color=fill or BG, fill_opacity=opacity if fill else 0,
                   stroke_color=stroke or BG, stroke_width=width if stroke else 0)
    art.start_new_path(p(*start))
    for segment in segments:
        if len(segment) == 2:
            art.add_line_to(p(*segment))
        else:
            art.add_cubic_bezier_curve_to(p(*segment[:2]), p(*segment[2:4]), p(*segment[4:]))
    if fill:
        art.close_path()
    return art


def rect(w, h, x, y, color, opacity=1):
    return Rectangle(width=w, height=h, stroke_width=0, fill_color=color,
                     fill_opacity=opacity).move_to(p(x, y))


def window(w, h, x, y, color=TEXT, fill=RECESS):
    return RoundedRectangle(width=w, height=h, corner_radius=0.18, stroke_width=2.8,
                            stroke_color=color, fill_color=fill or BG,
                            fill_opacity=1 if fill else 0).move_to(p(x, y))


def corridor():
    """Campus corridor stage, with the stairwell landing behind the book stack."""
    wall = rect(13.5, 6.9, 0, 0.1, WALL)
    left_alcove = shape((-6.75, 3.55), (-4.45, 2.57), (-4.45, -1.24),
                         (-6.75, -2.78), fill=RECESS)
    back = rect(4.28, 4.73, 3.75, 0.78, RECESS)
    door = shape((1.54, -1.58), (1.54, 3.20), (5.92, 3.20),
                 (6.20, 3.45), (1.30, 3.45), (1.30, -1.78), fill=PROFILE)
    floor = shape((-6.75, -2.36), (-4.43, -1.02), (5.80, -1.02),
                  (6.75, -1.60), (6.75, -3.44), (-6.75, -3.44), fill=FLOOR)
    landing = shape((1.55, -1.58), (5.90, -1.58), (6.75, -2.18),
                    (2.30, -2.18), fill=PROFILE)
    stairs = VGroup(*[
        shape((2.62 + 0.48 * i, -1.08 + 0.42 * i),
              (5.89, -1.08 + 0.42 * i), (5.89, -0.78 + 0.42 * i),
              (2.89 + 0.48 * i, -0.78 + 0.42 * i), fill=STAIR)
        for i in range(6)
    ])
    rail = shape((3.02, 0.0), (5.89, 1.55), (5.89, 1.66),
                 (3.02, 0.11), fill=TRIM)
    left_light = rect(1.48, 0.17, -4.77, 2.92, TRIM)
    ceiling = rect(4.61, 0.10, -1.85, 3.50, PROFILE)
    floor_edge = shape((-6.65, -3.33), (-2.9, -2.16), (-2.70, -2.16),
                       (-6.32, -3.33), fill=JACKET)
    return VGroup(wall, left_alcove, back, door, floor, landing, stairs, rail,
                  left_light, ceiling, floor_edge).set_z_index(-5)


def heart_icon(center, height=0.91):
    heart = shape((0, -0.50), (-0.34, -0.23, -0.78, 0.10, -0.60, 0.40),
                  (-0.44, 0.69, -0.12, 0.61, 0, 0.37),
                  (0.12, 0.61, 0.44, 0.69, 0.60, 0.40),
                  (0.78, 0.10, 0.34, -0.23, 0, -0.50), fill=GOLD)
    return heart.set_height(height).move_to(center)


def heartbeat(heart, seconds, beats):
    """Show a change in beat spacing, with no clock or numeric rate."""
    start = heart.copy()

    def contract(mob, alpha):
        strength = np.sin(PI * beats * alpha) ** 4
        mob.become(start.copy().scale(1 + 0.36 * strength))

    return UpdateFromAlphaFunc(heart, contract, run_time=seconds, rate_func=linear)


def eyes(center, mood, gaze=0, scale=1):
    openings = {"wide": 0.51, "neutral": 0.30, "soft": 0.22,
                "fear": 0.43, "surprise": 0.52}
    color = CORAL
    pair = VGroup()
    for x in (-0.37, 0.37):
        white = Ellipse(width=0.57, height=openings[mood], stroke_width=3,
                        stroke_color=color, fill_color=RECESS, fill_opacity=1).move_to(p(x, 0))
        pupil = Dot(p(x + gaze * 0.095, -0.015), radius=0.082, color=color)
        pair.add(white, pupil)
    return pair.scale(scale).move_to(center)


def mouth(center, mood, scale=1):
    if mood == "smile":
        art = shape((-0.38, 0.10), (-0.18, -0.19, 0.18, -0.19, 0.38, 0.10),
                    stroke=CORAL, width=5)
    elif mood == "fear":
        art = shape((-0.35, 0.02), (-0.20, 0.14, 0.20, 0.14, 0.35, 0.02),
                    (0.24, -0.18, -0.24, -0.18, -0.35, 0.02),
                    fill=RECESS, stroke=CORAL, width=4)
    elif mood == "surprise":
        art = Ellipse(width=0.41, height=0.30, color=CORAL, stroke_width=4)
    else:
        art = Line(p(-0.25, 0), p(0.25, 0), color=CORAL, stroke_width=4)
    return art.scale(scale).move_to(center)


def shoulder_line(center, tension, scale=1):
    high = 0.27 if tension else 0
    return shape((-1.52, -0.29 + high), (-1.32, 0.12 + high, -1.12, 0.20 + high, -0.74, 0.19),
                 stroke=CORAL, width=5).append_vectorized_mobject(
        shape((0.74, 0.19), (1.12, 0.20 + high, 1.32, 0.12 + high, 1.52, -0.29 + high),
              stroke=CORAL, width=5)).scale(scale).move_to(center)


def person(x, y, scale=1, mood="neutral", gaze=0, braced=False, show_heart=False, observer=False):
    """The same cast silhouette and facial landmarks in wide and close views."""
    jacket = shape((-1.72, -2.73), (-1.79, -1.97, -1.70, -0.88, -1.40, -0.42),
                   (-1.19, -0.09, -0.72, 0.00, -0.46, 0.10), (-0.46, 0.62),
                   (0.46, 0.62), (0.46, 0.10), (0.72, 0.00, 1.19, -0.09, 1.40, -0.42),
                   (1.70, -0.88, 1.79, -1.97, 1.72, -2.73), fill=PROFILE if observer else JACKET)
    shirt = shape((-0.65, -0.06), (-0.31, -0.31), (0.31, -0.31), (0.65, -0.06),
                  (0.93, -2.73), (-0.93, -2.73), fill=SILHOUETTE)
    head = shape((-1.02, 1.23), (-1.14, 2.10, -0.68, 2.58, -0.03, 2.58),
                 (0.67, 2.58, 1.10, 2.13, 1.03, 1.28),
                 (0.99, 0.68, 0.48, 0.34, 0, 0.33),
                 (-0.52, 0.35, -0.96, 0.68, -1.02, 1.23),
                 fill=PROFILE, stroke=TRIM, width=3)
    hair = shape((-1.05, 1.65), (-1.13, 2.22, -0.63, 2.64, -0.05, 2.64),
                 (0.70, 2.67, 1.16, 2.17, 1.05, 1.65),
                 (0.67, 1.81, 0.42, 2.11, 0.30, 2.20),
                 (0.06, 1.92, -0.59, 1.67, -1.05, 1.65), fill=SILHOUETTE)
    expression = eyes(p(0, 1.39), mood, gaze)
    lips = mouth(p(0, 0.82), mood if mood in ("fear", "surprise", "smile") else "neutral")
    shoulders = shoulder_line(p(0, -0.25 + 0.15 * braced), braced)
    body = VGroup(jacket, shirt, head, hair, expression, lips)
    if not observer:
        body.add(shoulders)
    if show_heart:
        heart = heart_icon(p(-0.43, -0.97))
        body.add(heart)
        body.heart = heart
    body.scale(scale, about_point=ORIGIN).shift(p(x, y))
    body.head, body.hair = head, hair
    body.eyes, body.mouth, body.shoulders = expression, lips, shoulders
    return body


def turn_head(person_art, direction, mood, scale, seconds):
    """Turn the face toward a cue, leaving the body planted on its mark."""
    shift = RIGHT * direction * 0.35 * scale
    return AnimationGroup(
        person_art.head.animate.stretch(0.90, 0).shift(shift * 0.55),
        person_art.hair.animate.stretch(0.90, 0).shift(shift * 0.55),
        Transform(person_art.eyes, eyes(person_art.eyes.get_center() + shift, mood, direction, scale * 0.94)),
        person_art.mouth.animate.shift(shift * 0.73),
        run_time=seconds,
    )


def books(airborne=False):
    """Three books on the same stairwell landing, including their settled angles."""
    stack = VGroup()
    layout = [(3.63, -2.56, -6), (4.15, -2.30, 8), (3.43, -2.03, -14)]
    if airborne:
        layout = [(3.38, 0.76, -33), (4.12, 0.08, 24), (3.66, 1.34, -57)]
    for x, y, angle in layout:
        cover = RoundedRectangle(width=1.43, height=0.39, corner_radius=0.06,
                                 fill_color=TEXT, fill_opacity=1, stroke_width=0)
        pages = rect(1.23, 0.20, 0.02, 0, GREY)
        spine = rect(0.13, 0.34, -0.56, 0, TEXT)
        stack.add(VGroup(cover, pages, spine).rotate(angle * DEGREES).move_to(p(x, y)))
    return stack


def crash_stage(braced=True):
    scenery = corridor()
    stack = books()
    student = person(-0.66, -0.16, 1.08, "wide" if braced else "soft",
                     gaze=-1 if braced else 1, braced=braced, show_heart=True)
    classmate = person(-4.44, -0.84, 0.64, gaze=1, observer=True)
    return scenery, stack, student, classmate


def alarm(center, size=0.79):
    blob = shape((0, -0.54), (-0.38, -0.50, -0.74, -0.28, -0.67, 0.11),
                 (-0.62, 0.44, -0.24, 0.66, 0.08, 0.57),
                 (0.46, 0.63, 0.71, 0.30, 0.66, -0.06),
                 (0.62, -0.42, 0.28, -0.57, 0, -0.54),
                 fill=VIOLET, stroke=VIOLET, opacity=0.63)
    return blob.set_height(size).move_to(center)


def head_map():
    """A schematic side view of the student's head and upper torso."""
    torso = shape((-4.89, -3.24), (-4.77, -1.92, -4.54, -0.21, -3.48, 0.01),
                  (-3.27, 0.13), (-2.03, 0.02),
                  (-1.15, -0.26, -0.70, -1.48, -0.72, -3.24),
                  fill=PROFILE, stroke=TRIM)
    head = shape((-3.40, -0.04), (-3.53, 0.38, -4.08, 0.53, -4.19, 1.30),
                 (-4.37, 2.35, -3.60, 3.12, -2.60, 3.05),
                 (-1.65, 3.03, -1.03, 2.51, -1.10, 1.81),
                 (-1.08, 1.58, -0.93, 1.38, -0.74, 1.16), (-1.11, 1.05),
                 (-1.12, 0.82), (-1.24, 0.76), (-1.18, 0.58),
                 (-1.30, 0.36, -1.57, 0.41, -1.87, 0.40), (-2.00, -0.34),
                 (-2.54, -0.55, -3.23, -0.37, -3.40, -0.04), fill=SILHOUETTE, stroke=TRIM)
    brain = shape((-3.61, 1.20), (-4.08, 1.80, -3.50, 2.80, -2.83, 2.73),
                  (-2.27, 2.87, -1.48, 2.46, -1.40, 1.86),
                  (-1.34, 1.42, -1.76, 1.24, -2.19, 1.16),
                  (-2.44, 0.90, -3.21, 0.87, -3.61, 1.20), fill=JACKET)
    return VGroup(torso, head, brain)


def region(x, y):
    return Circle(radius=0.20, color=TEXT, stroke_width=3, fill_color=GREY,
                  fill_opacity=0.55).move_to(p(x, y))


def schematic():
    return scope_tag("Schematic", size=28, color=TEXT).shift(UP * 0.10 + LEFT * 0.09)


def nerve_path():
    return shape((-2.26, 1.12), (-2.35, 0.70, -2.41, 0.07, -2.46, -0.24),
                 (-2.55, -0.80, -2.74, -1.08, -3.02, -1.44), stroke=GREY, width=9)


def signal(path, color, seconds):
    dot = Dot(path.get_start(), radius=0.16, color=color)
    return dot, MoveAlongPath(dot, path, run_time=seconds, rate_func=linear)


def staircase(center):
    steps = [(-1.47, -0.86), (-0.64, -0.86), (-0.64, -0.34), (0.03, -0.34),
             (0.03, 0.18), (0.71, 0.18), (0.71, 0.70), (1.48, 0.70)]
    risers = shape(*steps, (1.48, -1.32), (-1.47, -1.32), fill=TRIM)
    stairs = shape(*steps, stroke=TEXT, width=5)
    rail = Line(p(-1.37, -0.05), p(1.25, 1.35), color=GREY, stroke_width=3)
    return VGroup(risers, stairs, rail).move_to(center)


def shoe(center):
    return shape((-0.46, -0.16), (0.57, -0.16), (0.62, 0.02, 0.49, 0.14, 0.25, 0.13),
                 (0, 0.16), (-0.17, 0.54), (-0.53, 0.47), fill=TEXT).move_to(center)


def hand(center, color=TEXT, height=1.53):
    art = shape((-0.28, -0.65), (-0.33, -0.29), (-0.63, 0.06), (-0.56, 0.23),
                (-0.44, 0.30, -0.30, 0.14, -0.22, 0.09), (-0.23, 0.70),
                (-0.17, 0.86, -0.05, 0.86, 0, 0.70), (0.03, 0.28), (0.09, 0.79),
                (0.12, 0.98, 0.27, 0.95, 0.29, 0.79), (0.29, 0.27), (0.36, 0.63),
                (0.39, 0.79, 0.52, 0.74, 0.53, 0.59), (0.51, 0.19),
                (0.58, 0.42), (0.67, 0.53, 0.75, 0.44, 0.73, 0.29),
                (0.67, -0.18, 0.61, -0.49, 0.45, -0.65),
                fill=PROFILE, stroke=color, width=4)
    return art.set_height(height).move_to(center)


def stomach(center):
    return shape((-0.38, 0.68), (-0.17, 0.68), (-0.17, 0.47, -0.05, 0.43, 0.07, 0.52),
                 (0.48, 0.82, 0.86, 0.47, 0.78, 0.04),
                 (0.71, -0.40, 0.29, -0.65, -0.18, -0.56),
                 (-0.39, -0.53, -0.46, -0.59, -0.52, -0.73), (-0.72, -0.64),
                 (-0.64, -0.31, -0.37, -0.28, -0.19, -0.23),
                 (0.03, -0.13, -0.13, 0.04, -0.28, 0.16),
                 (-0.42, 0.27, -0.47, 0.51, -0.38, 0.68),
                 fill="#8B6B3F", stroke=GOLD, width=5).move_to(center)


class S00WideEyes(SpokenScene):
    def construct(self):
        scenery, settled, _, classmate = crash_stage()
        falling = books(airborne=True)
        student = person(-0.66, -0.16, 1.08, "neutral", show_heart=True)
        self.add(scenery, falling, student)

        self.at("Emotion links body")
        self.play(heartbeat(student.heart, 2.8, 3))
        self.at("Can eyes reveal")
        self.play(Transform(student.eyes, eyes(student.eyes.get_center(), "neutral", 1, 1.08)),
                  falling.animate.shift(DOWN * 0.25).rotate(-0.12), run_time=1.45)
        self.at("student flinches")
        raised = person(-0.66, -0.16, 1.08, braced=True)
        self.play(Transform(falling, settled), Transform(student.shoulders, raised.shoulders),
                  heartbeat(student.heart, 1.65, 3), run_time=1.65)
        self.at("Their eyes widen")
        self.play(Transform(student.eyes, eyes(student.eyes.get_center(), "wide", -1, 1.08)),
                  run_time=1.2)
        self.at("A classmate sees")
        self.play(FadeIn(classmate, shift=RIGHT * 0.78), run_time=1.35)
        self.at("before seeing the fallen")
        _, seen_student = classmate_view()
        self.remove(classmate, falling, student)
        self.add(seen_student)
        self.at("Start with what")
        close = seen_student.copy().scale(1.16, about_point=p(0.78, 0.30)).shift(UP * 0.18)
        self.play(Transform(seen_student, close), run_time=1.42)
        self.play(heartbeat(seen_student.heart, 1.27, 2))
        self.finish()


class S01Title(TitleCard):
    LESSON = "Emotion"
    TITLE = "Emotion Networks and Social Context"

    def construct(self):
        scenery, stack, student, classmate = crash_stage()
        book = stack[-1]
        stop = book.copy()
        book.shift(RIGHT * 0.20 + UP * 0.08).rotate(-0.10)
        title = fit_text(self.TITLE, max_w=11.3, size=48, min_size=34,
                         font=TITLE_FONT).move_to(p(-0.25, 3.07))
        scrim = SurroundingRectangle(title, buff=0.16, stroke_width=0,
                                     fill_color=BG, fill_opacity=0.95)
        self.add(scenery, stack, student, classmate, scrim, title)
        self.play(Transform(book, stop), run_time=0.62)
        self.play(Transform(classmate.eyes, eyes(classmate.eyes.get_center(), "neutral", 1, 0.64)),
                  run_time=0.70)
        self.wait(max(0.07, self.narration_s - self.elapsed()))


class S02BrainNetwork(SpokenScene):
    def construct(self):
        anatomy = head_map()
        amygdala = region(-2.39, 1.43).scale(1.28)
        hippocampus = region(-3.23, 1.24).scale(1.28)
        relay = shape((3.10, 0.83), (1.10, 1.67, -0.96, 1.89, -2.39, 1.43),
                      stroke=TEXT, width=7)
        crash = VGroup(*[
            Arc(radius=r, start_angle=-0.77, angle=1.54, arc_center=p(3.25, 0.83),
                color=TEXT, stroke_width=10).rotate(PI, about_point=p(3.25, 0.83))
            for r in (0.37, 0.72, 1.08)
        ])
        heart = heart_icon(p(-3.04, -1.66), 1.10)
        self.add(corridor(), anatomy, schematic())

        self.at("Several brain regions")
        self.play(FadeIn(amygdala), FadeIn(hippocampus), run_time=0.95)
        self.at("respond to the crash", lead=0.36)
        self.play(Create(crash), run_time=0.88)
        dot, travel = signal(relay, TEXT, 1.35)
        self.play(travel, Create(relay), run_time=1.35)
        self.remove(dot)
        self.at("The amygdala")
        name = T("Amygdala", 34).move_to(p(0.05, 2.37))
        leader = Line(p(-2.28, 1.66), name.get_left() + LEFT * 0.14,
                      color=TEXT, stroke_width=2)
        self.play(FadeIn(name), Create(leader), amygdala.animate.set_fill(TEXT, 0.9),
                  run_time=1.25)
        self.at("helps start a fast")
        self.play(FadeIn(heart), FadeOut(crash), FadeOut(relay), run_time=0.58)
        self.play(heartbeat(heart, 1.93, 4))

        self.at("Places can also")
        self.play(FadeOut(name), FadeOut(leader), FadeOut(amygdala), FadeOut(heart), run_time=0.58)
        memory = window(4.65, 4.30, 3.17, 0.27)
        steps = staircase(p(3.17, 0.26))
        self.play(FadeIn(memory), run_time=0.58)
        self.play(FadeIn(steps, shift=UP * 0.46), run_time=1.00)
        self.at("The hippocampus")
        name = T("Hippocampus", 31).move_to(p(-4.57, 3.25))
        leader = Line(p(-3.30, 1.49), name.get_bottom() + p(0.83, -0.12),
                      color=TEXT, stroke_width=2)
        association = shape((-2.98, 1.26), (-1.74, 0.81, -0.38, 0.65, 0.85, 0.77),
                            stroke=TEXT, width=8)
        self.play(FadeIn(name), Create(leader), hippocampus.animate.set_fill(TEXT, 0.9),
                  Create(association), run_time=1.48)
        self.at("a stairwell can")
        foot = shoe(p(3.66, 1.22))
        self.play(FadeIn(foot, shift=DOWN * 0.23), run_time=0.82)
        self.at("where you slipped")
        self.play(foot.animate.rotate(-0.60).shift(LEFT * 0.79 + DOWN * 0.57),
                  run_time=1.03, rate_func=rush_into)
        self.finish()


class S03AutonomicBranches(SpokenScene):
    def construct(self):
        anatomy = head_map()
        hypo = region(-2.26, 1.12)
        nerve = nerve_path().set_stroke(GREY, 14)
        heart = heart_icon(p(-3.04, -1.77), 1.10)
        hypo_name = T("Hypothalamus", 31).move_to(p(-5.18, 0.29))
        leader = Line(hypo_name.get_right() + RIGHT * 0.13, p(-2.43, 1.01),
                      color=TEXT, stroke_width=2)
        nerve_name = T("Autonomic nerves", 31).move_to(p(2.58, 1.31))
        self.add(corridor(), anatomy, hypo, schematic())

        self.at("The hypothalamus", lead=0)
        self.play(FadeIn(hypo_name), Create(leader), run_time=0.7)
        self.at("carries signals")
        self.play(Create(nerve), anatomy[0].animate.set_fill(JACKET), run_time=1.32)
        self.at("through nerves that")
        dot, travel = signal(nerve, TEXT, 2.35)
        self.play(travel)
        self.remove(dot)
        self.play(FadeIn(heart), run_time=0.7)
        self.at("autonomic nervous system")
        self.play(swap(hypo_name, nerve_name), FadeOut(leader), nerve.animate.set_stroke(TEXT, 14),
                  run_time=1.65)

        self.at("sympathetic branch")
        sympathetic = T("Sympathetic", 36, GOLD).move_to(p(2.58, 1.31))
        dot, travel = signal(nerve, GOLD, 1.15)
        self.play(swap(nerve_name, sympathetic), travel, run_time=1.15)
        self.remove(dot)
        self.at("speeds the heart")
        palm = hand(p(2.66, -0.75), GOLD, 2.47).set_fill("#8B6B3F")
        self.play(heartbeat(heart, 1.16, 2))
        self.at("activates palm sweat")
        self.play(FadeIn(palm), heartbeat(heart, 0.76, 1), run_time=0.76)
        sweat = VGroup(*[
            shape((0, 0.25), (0.11, 0.07, 0.23, -0.04, 0.14, -0.17),
                  (0.02, -0.30, -0.17, -0.18, -0.15, -0.05), (0, 0.25), fill=GOLD).move_to(p(x, y))
            for x, y in [(2.48, -0.69), (3.54, -0.33), (3.34, -1.20)]
        ])
        self.play(LaggedStart(*[GrowFromCenter(drop) for drop in sweat], lag_ratio=0.24),
                  heartbeat(heart, 1.26, 2), run_time=1.26)
        self.at("Its parasympathetic", lead=0.54)
        self.play(FadeOut(sweat), FadeOut(palm), FadeOut(sympathetic), run_time=0.49)
        parasympathetic = T("Parasympathetic", 36, GOLD).move_to(p(2.58, 1.31))
        dot, travel = signal(nerve, GOLD, 1.24)
        self.play(FadeIn(parasympathetic), travel, run_time=1.24)
        self.remove(dot)
        self.at("slows the heart")
        gut = stomach(p(2.72, -0.69)).set_height(2.32)
        self.play(heartbeat(heart, 1.30, 1))
        self.at("supports digestion")
        self.play(FadeIn(gut), run_time=0.55)
        self.play(gut.animate.stretch(0.89, 0), rate_func=there_and_back, run_time=1.38)
        self.finish()


class S04Context(SpokenScene):
    def construct(self):
        scenery, stack, student, classmate = crash_stage()
        anatomy = head_map()
        nerve = nerve_path().set_stroke(TEXT, 9)
        heart = heart_icon(p(-3.04, -1.77), 1.10)
        self.add(scenery, anatomy, nerve, heart)

        self.at("Sympathetic signals")
        self.play(heartbeat(heart, 1.14, 2))
        self.at("prepare the body")
        self.play(FadeOut(anatomy), FadeOut(nerve), FadeOut(heart), run_time=0.43)
        self.add(stack, classmate, student)
        self.play(heartbeat(student.heart, 1.48, 2))
        inside = alarm(p(0.04, -1.80), 1.43).set_fill(VIOLET, 0.91)
        self.at("Brain and body")
        self.play(GrowFromCenter(inside), run_time=1.82)
        self.at("the setting helps")
        gaze = shape((-3.77, 0.01), (-1.57, 0.56), (-1.57, 1.77), (-3.77, 0.18),
                     fill=TEXT, opacity=0.52).set_z_index(-1)
        self.play(FadeIn(gaze), run_time=1.75)
        self.at("You spot the fallen")
        self.play(FadeOut(gaze), turn_head(student, 1, "wide", 1.08, 0.86), run_time=0.86)
        appraisal = window(2.93, 1.49, 3.79, -2.27, TEAL, fill=None)
        appraisal.set_fill(TEAL, 0.31).set_z_index(-1)
        safe = place_label(T("Safe", 36, TEAL), appraisal, dirs=(UP,), buff=0.21)
        self.at("judge the noise safe", lead=0.52)
        self.play(FadeIn(appraisal), FadeIn(safe), run_time=0.32)
        relaxed = person(-0.66, -0.16, 1.08, "soft")
        self.at("the alarm eases")
        self.play(inside.animate.scale(0.38).set_fill(VIOLET, 0.4),
                  Transform(student.shoulders, relaxed.shoulders),
                  heartbeat(student.heart, 1.24, 1), run_time=1.24)
        self.at("your shoulders relax")
        self.play(Transform(student.eyes, eyes(student.eyes.get_center(), "soft", 1, 1.08)),
                  run_time=1.24)
        self.finish()


class S05Reappraisal(SpokenScene):
    def construct(self):
        scenery = corridor()
        student = person(-0.66, -0.16, 1.08, "neutral", gaze=-1)
        classmate = person(-4.49, -0.84, 0.64, gaze=0, observer=True)
        wave = hand(p(-2.32, 0.35), CORAL, 1.04)
        frame = window(3.24, 4.15, 3.82, -0.74, TEAL, fill=None).set_z_index(-2)
        snub = T("Snub?", 36, TEAL).move_to(p(3.82, 1.84))
        irritation = alarm(p(-0.65, -1.45), 1.30)
        self.add(scenery, student, classmate)

        self.at("rethink an event")
        self.play(FadeIn(wave, shift=UP * 0.65), run_time=1.25)
        self.at("classmate walks past", lead=0.32)
        # Use one pass so the change in interpretation cannot change the event.
        classmate.set_z_index(-1)
        self.play(classmate.animate.shift(RIGHT * 8.31),
                  Transform(student.eyes, eyes(student.eyes.get_center(), "neutral", 1, 1.08)),
                  run_time=1.81)
        self.play(Create(frame), run_time=0.55)
        self.play(FadeIn(snub), GrowFromCenter(irritation), run_time=0.60)

        self.at("The front of your brain")
        map_panel = head_map()
        marker = region(-1.68, 2.13)
        frontal = T("Prefrontal cortex", 34).move_to(p(2.83, 2.16))
        schem = schematic()
        self.play(FadeOut(wave), FadeOut(student), FadeOut(classmate), FadeOut(frame),
                  FadeOut(snub), FadeOut(irritation), run_time=0.43)
        self.play(FadeIn(map_panel), FadeIn(marker), FadeIn(schem), run_time=0.68)
        self.at("prefrontal cortex")
        self.play(FadeIn(frontal), run_time=0.71)
        self.at("helps you reconsider")
        self.play(marker.animate.set_fill(TEAL, 0.95).set_stroke(TEAL, 4), run_time=1.1)
        self.play(FadeOut(map_panel), FadeOut(marker), FadeOut(schem), FadeOut(frontal), run_time=0.46)
        self.add(student, classmate, frame, snub, irritation)
        self.at("Maybe an exam")
        exam = T("Exam distraction?", 36, TEAL).move_to(snub)
        self.play(swap(snub, exam, run_time=1.46), frame.animate.set_fill(TEAL, 0.29),
                  run_time=1.46)
        self.at("deliberate change in meaning")
        self.play(frame.animate.set_stroke(TEAL, 5.2).set_fill(TEAL, 0.13),
                  irritation.animate.scale(0.85), run_time=1.12)
        self.at("cognitive reappraisal")
        term = boxed_label("Cognitive reappraisal", TEAL, size=31, pad=0.24,
                           fill_opacity=0.12).move_to(p(-3.65, 2.74))
        term.box.set_fill(RECESS, 1)
        self.play(FadeIn(term), run_time=0.85)
        self.at("can ease irritation")
        self.play(irritation.animate.scale(0.49).set_fill(VIOLET, 0.36), run_time=1.46)
        self.finish()


def classmate_view():
    """Classmate's angle: the student's silhouette occludes the landing."""
    return corridor(), person(0.78, -0.11, 1.13, "wide", gaze=-1,
                              braced=True, show_heart=True)


def prediction():
    card = question_card("What explains the jump?", ("Look at face", "Check sound"),
                         y=-3.04, color=TEXT, size=37, chip_size=29, chips_at=p(-4.23, 0))
    card.chips[0].move_to(p(-4.08, 1.61))
    card.chips[1].move_to(p(-4.08, -1.57))
    fork = p(-5.33, 0.03)
    branch = VGroup(
        Line(p(-5.88, 0.03), fork, color=TEXT, stroke_width=4),
        Arrow(fork, card.chips[0].get_bottom() + DOWN * 0.17, color=TEXT, stroke_width=4,
              buff=0, max_tip_length_to_length_ratio=0.15),
        Arrow(fork, card.chips[1].get_top() + UP * 0.17, color=TEXT, stroke_width=4,
              buff=0, max_tip_length_to_length_ratio=0.15),
    )
    card.question.set_x(-3.30)
    back = window(card.question.width + 0.50, 0.82, -3.30, -3.04, TEXT,
                  fill="#516581")
    prompt = VGroup(back, card.question)
    card.remove(card.question)
    return branch, card, prompt


class S06Predict(SpokenScene):
    def construct(self):
        scenery, student = classmate_view()
        branch, card, prompt = prediction()
        view = student.copy()
        student.scale(0.88, about_point=p(0.78, -3.16))
        self.add(scenery, student)

        self.at("stand where the")
        self.play(Transform(student, view), run_time=2.40)
        self.at("student's wide eyes")
        inspection = view.copy().scale(1.13, about_point=p(0.78, -0.65))
        self.play(Transform(student, inspection), run_time=1.15)
        self.at("before you saw the books")
        self.play(Transform(student, view), run_time=1.95)
        self.at("look at the face")
        self.play(Create(branch[0]), GrowArrow(branch[1]), FadeIn(card.chips[0]), run_time=0.95)
        self.at("turn toward the sound")
        self.play(GrowArrow(branch[2]), FadeIn(card.chips[1]), run_time=0.95)
        self.at("Which would better", lead=0.49)
        prompt[0].set_fill(RECESS)
        self.play(FadeIn(prompt), run_time=0.70)
        self.at("why the student jumped")
        self.play(prompt[0].animate.set_fill("#516581"), heartbeat(student.heart, 2.12, 2),
                  rate_func=rush_into, run_time=2.12)
        self.finish()


class S07Think(NarratedScene):
    def construct(self):
        branch, card, prompt = prediction()
        self.add(*classmate_view(), branch, card, prompt)
        self.wait(self.narration_s)


def study_window():
    return window(12.06, 5.17, 0, 0.13)


def study_portrait(x, mood, y=0.16):
    board = window(1.98, 2.36, x, y, TEXT, fill=PROFILE)
    head = Ellipse(width=1.35, height=1.55, stroke_color=TRIM, stroke_width=3,
                   fill_color=SILHOUETTE, fill_opacity=1).move_to(p(x, y + 0.13))
    pair = eyes(p(x, y + 0.29), mood, scale=0.75)
    lips = mouth(p(x, y - 0.16), mood, scale=0.72)
    portrait = VGroup(board, head, pair, lips)
    if mood in ("fear", "surprise"):
        inner_lift = 0.04 if mood == "fear" else 0
        for side in (-1, 1):
            brow = shape((x + side * 0.44, y + 0.55),
                         (x + side * 0.37, y + 0.66,
                          x + side * 0.20, y + 0.66 + inner_lift,
                          x + side * 0.12, y + 0.55 + inner_lift),
                         stroke=CORAL, width=4)
            portrait.add(brow)
    return portrait


def story_card():
    board = window(2.23, 2.36, -4.38, 0.16, TEXT, fill=PROFILE)
    strokes = VGroup(*[
        Line(p(-5.02, y), p(-5.02 + width, y), color=TEXT, stroke_width=4)
        for y, width in [(0.34, 1.28), (0.04, 1.07), (-0.26, 1.28), (-0.56, 0.66)]
    ])
    return VGroup(board, strokes)


def pointing_hand(center):
    return shape((-0.32, -0.70), (-0.48, -0.15), (-0.53, 0.04, -0.46, 0.17, -0.33, 0.06),
                 (-0.22, -0.13), (-0.22, 0.56), (-0.19, 0.80, 0.02, 0.80, 0.03, 0.57),
                 (0.03, 0.10), (0.14, 0.18, 0.36, 0.08, 0.43, -0.07),
                 (0.54, -0.22, 0.38, -0.60, 0.29, -0.70),
                 fill=PROFILE, stroke=TEXT, width=4).set_height(1.11).move_to(center)


class S08ReadingFaces(SpokenScene):
    def construct(self):
        scenery, student = classmate_view()
        branch, card, prompt = prediction()
        self.add(scenery, student, branch, card, prompt)

        self.at("Turn toward the sound")
        self.play(FadeOut(card), FadeOut(prompt), FadeOut(branch[0]), FadeOut(branch[1]), run_time=0.30)
        self.play(Rotate(branch[2], angle=0.55, about_point=branch[2].get_start()), run_time=0.70)
        self.remove(branch[2], student)
        _, stack, student, _ = crash_stage()
        self.add(student)
        self.play(FadeIn(stack, shift=LEFT * 0.4), run_time=0.9)
        self.at("The books tell")
        source = window(2.95, 1.58, 3.79, -2.27, TEXT, fill=None)
        self.play(Create(source), run_time=1.46)
        self.at("In studies of faces")
        board = study_window()
        story = story_card()
        portraits = VGroup(*[study_portrait(x, mood) for x, mood in
                             [(-1.65, "neutral"), (0.95, "soft"), (3.55, "surprise")]])
        self.play(FadeOut(student), FadeOut(stack), ReplacementTransform(source, board),
                  FadeIn(story), run_time=1.20)
        self.at("the answer choices matter")
        self.play(LaggedStart(*[FadeIn(face, shift=UP * 0.23) for face in portraits], lag_ratio=0.23),
                  run_time=1.69)
        self.add(schematic())

        self.at("adults in Papua")
        story_label = T("Story", 31).move_to(p(-4.38, 1.91))
        self.play(FadeIn(story_label), run_time=0.72)
        self.at("matched photos to stories")
        finger = pointing_hand(p(0.95, -1.69))
        self.play(FadeIn(finger, shift=UP * 0.51),
                  story[0].animate.set_fill(TRIM).set_stroke(TEXT, 6), run_time=0.65)
        self.play(finger.animate.shift(UP * 0.39),
                  portraits[1][0].animate.set_fill(TRIM).set_stroke(TEXT, 7), run_time=1.05)
        self.at("usually did better")
        result = T("Better than guessing", 32).move_to(p(0.75, -1.92))
        self.play(FadeOut(finger), run_time=0.45)
        self.play(FadeIn(result), run_time=1.08)

        self.at("Fear matches were", lead=0.64)
        self.play(FadeOut(result), FadeOut(portraits),
                  story[0].animate.set_fill(PROFILE).set_stroke(TEXT, 2.8), run_time=0.45)
        fear_trial = VGroup(*[study_portrait(x, mood) for x, mood in
                              [(-1.65, "fear"), (0.95, "surprise"), (3.55, "neutral")]])
        self.play(FadeIn(fear_trial), run_time=0.52)
        fear = T("Fear", 31, CORAL).move_to(p(-1.65, 1.91))
        surprise = T("Surprise", 31, CORAL).move_to(p(0.95, 1.91))
        finger = pointing_hand(p(-0.38, -1.70))
        self.play(FadeIn(fear), FadeIn(finger), run_time=0.48)
        self.at("when surprise was")
        self.play(FadeIn(surprise), finger.animate.shift(RIGHT * 0.46), run_time=0.76)
        self.play(FadeOut(finger, shift=DOWN * 0.40), run_time=0.40)
        result = T("Fear matches unreliable", 32).move_to(p(0.75, -1.92))
        fear_board, surprise_board = (portrait[0] for portrait in fear_trial[:2])
        comparison = DoubleArrow(fear_board.get_right(), surprise_board.get_left(),
                                 buff=0.08, color=CORAL, stroke_width=5,
                                 tip_length=0.13, max_tip_length_to_length_ratio=0.30)
        self.play(FadeIn(result), FadeIn(comparison),
                  fear_board.animate.set_stroke(CORAL, width=5),
                  surprise_board.animate.set_stroke(CORAL, width=5), run_time=0.62)
        self.finish()


def gift_box():
    box = window(1.74, 1.04, 0, -1.54, TEXT, fill=TRIM)
    ribbon = rect(0.26, 1.03, 0, -1.54, TEXT)
    lid = VGroup(window(1.90, 0.37, 0, -0.94, TEXT, fill=TRIM),
                 rect(0.26, 0.35, 0, -0.94, TEXT),
                 Ellipse(width=0.57, height=0.24, color=TEXT, stroke_width=3).rotate(-0.49).move_to(p(-0.23, -0.65)),
                 Ellipse(width=0.57, height=0.24, color=TEXT, stroke_width=3).rotate(0.49).move_to(p(0.23, -0.65)))
    return VGroup(box, ribbon), lid


def gift_window():
    return window(11.82, 5.71, 0, 0.08)


class S09DisplayRules(SpokenScene):
    def construct(self):
        board = study_window()
        cards = VGroup(*[study_portrait(x, mood) for x, mood in
                         [(-1.65, "fear"), (0.95, "surprise"), (3.55, "neutral")]])
        student = person(-3.32, 0.02, 0.86, "neutral", gaze=1)
        family = person(3.36, -0.42, 0.70, "neutral", gaze=-1, observer=True)
        gift, lid = gift_box()
        self.add(corridor(), board, cards)

        self.at("A face can also")
        self.play(Transform(board, gift_window()), FadeOut(cards[0], shift=RIGHT * 0.40),
                  FadeOut(cards[1], shift=LEFT * 0.62), FadeOut(cards[2], shift=LEFT * 1.1),
                  FadeIn(student, shift=LEFT * 0.38), run_time=1.48)
        self.at("chooses to show")
        self.play(Transform(student.eyes, eyes(student.eyes.get_center() + DOWN * 0.07, "neutral", 1, 0.86)),
                  run_time=1.15)
        self.at("Imagine opening")
        self.play(FadeIn(gift), FadeIn(lid), run_time=0.65)
        self.play(lid.animate.shift(UP * 0.67 + RIGHT * 0.34).rotate(-0.27), run_time=1.12)
        self.at("in front of family")
        self.play(FadeIn(family, shift=LEFT * 0.40), run_time=1.12)

        self.at("smile politely")
        self.play(Transform(student.mouth, mouth(student.mouth.get_center(), "smile", 0.86)), run_time=0.98)
        self.at("feeling disappointed")
        disappoint = alarm(p(-3.31, -1.13), 0.84)
        feeling = T("Disappointment", 28, VIOLET).move_to(p(-3.31, -2.05))
        self.play(GrowFromCenter(disappoint), run_time=0.82)
        self.play(FadeIn(feeling), run_time=0.75)

        self.at("Cultural display rules")
        rules = T("Display rules", 37).move_to(p(0, 2.36))
        self.play(FadeIn(rules), run_time=0.85)
        self.at("when where and how")
        gaze = Arrow(p(-2.71, 1.03), p(2.56, 0.64), color=TEXT, stroke_width=9, buff=0)
        self.play(turn_head(student, 1, "soft", 0.86, 1.60),
                  GrowArrow(gaze), family[0].animate.set_fill(JACKET), run_time=1.60)
        self.play(FadeOut(gaze), run_time=0.82)
        self.finish()


def audience(center, count=2):
    profiles = VGroup()
    for i in range(count):
        x = (i - (count - 1) / 2) * 0.46
        hair = Dot(p(x, 0.30), radius=0.145, color=TEXT)
        shoulders = shape((x - 0.20, -0.13), (x - 0.18, 0.23, x + 0.18, 0.23, x + 0.20, -0.13),
                          fill=TEXT)
        profiles.add(VGroup(shoulders, hair))
    return profiles.move_to(center)


def sadness_band(x, y, solid):
    """Qualitative extent and center for a group. Coordinates have no units."""
    band = RoundedRectangle(width=6.75, height=1.25, corner_radius=0.6, color=CORAL,
                            stroke_width=2.8 if solid else 1.9,
                            fill_color=CORAL, fill_opacity=0.29 if solid else 0.22)
    band.move_to(p(x, y))
    marker_y = y + (0.31 if solid else -0.31)
    middle = Line(p(x, marker_y - 0.15), p(x, marker_y + 0.15), color=CORAL,
                  stroke_width=9 if solid else 6)
    return VGroup(band, middle)


class S10GenderAndAudience(SpokenScene):
    def construct(self):
        board = gift_window()
        family = person(3.36, -0.42, 0.70, "neutral", gaze=-1, observer=True)
        small_audience = audience(p(4.64, 1.70))
        self.add(corridor(), board, family)

        self.at("Learning what each")
        self.play(FadeIn(small_audience, shift=UP * 0.2), run_time=1.17)
        self.at("part of gender socialization")
        self.play(FadeOut(family), run_time=0.85)
        socialization = T("Gender socialization", 37).move_to(p(-0.58, 0.08))
        self.play(FadeIn(socialization), run_time=0.96)
        self.at("In many Western samples")
        self.play(FadeOut(socialization), run_time=0.51)
        heading = T("Sadness displayed", 35).move_to(p(0, 2.18))
        scope = T("Schematic", 28).move_to(p(4.36, -2.25))
        self.play(FadeIn(heading), FadeIn(scope), run_time=0.72)
        self.at("women and girls show")
        women = sadness_band(0.35, 0.45, True)
        men = sadness_band(-0.35, -0.04, False)
        women_label = T("Women and girls", 29, CORAL).move_to(p(-0.48, 1.45))
        men_label = T("Men and boys", 29, CORAL).move_to(p(-0.48, -1.08))
        self.play(GrowFromCenter(women), run_time=0.72)
        self.play(FadeIn(women_label), run_time=0.47)
        self.at("slightly more sadness")
        self.play(GrowFromCenter(men), run_time=0.78)
        self.play(FadeIn(men_label), run_time=0.55)
        self.at("The groups overlap")
        # The translucent fills share a region. Mark that shared region once.
        shared = window(5.98, 0.69, 0, 0.205, CORAL, fill=None)
        shared.set_stroke(CORAL, 1.75, opacity=0.8)
        self.play(Create(shared), run_time=1.72)
        self.play(FadeOut(shared), run_time=0.52)
        self.at("Audience and setting")
        wide_audience = audience(p(4.64, 1.70), 3)
        self.play(ReplacementTransform(small_audience, wide_audience), run_time=1.10)
        self.at("erase or reverse", lead=0.32)
        self.play(women.animate.shift(LEFT * 0.35), men.animate.shift(RIGHT * 0.35), run_time=0.48)
        self.at("reverse those differences", lead=0.15)
        self.play(women.animate.shift(LEFT * 0.43), men.animate.shift(RIGHT * 0.43), run_time=0.50)
        self.wait(0.70)
        self.play(FadeOut(women), FadeOut(men), FadeOut(women_label), FadeOut(men_label),
                  FadeOut(heading), FadeOut(scope), FadeOut(wide_audience), run_time=0.63)
        self.play(FadeOut(board), run_time=0.43)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        scenery, close = classmate_view()
        self.add(scenery, close)

        self.at("Wide eyes can hint")
        self.play(Transform(close.eyes, eyes(close.eyes.get_center(), "wide", -0.35, 1.13)),
                  run_time=1.39)
        self.at("The fallen books")
        _, stack, student, classmate = crash_stage()
        self.remove(close)
        self.add(student, classmate)
        self.play(FadeIn(stack, shift=LEFT * 0.42), run_time=1.20)
        self.at("classmate understand")
        gaze = Arrow(p(-3.76, 0.00), p(-1.73, 0.95), color=TEXT, stroke_width=7, buff=0)
        self.play(GrowArrow(gaze), run_time=1.18)
        self.play(turn_head(student, 1, "soft", 1.08, 1.07))

        self.at("Inside the student")
        safe = window(2.93, 1.49, 3.79, -2.27, TEAL, fill=None).set_z_index(-1)
        relaxed = person(-0.66, -0.16, 1.08, "soft")
        self.play(heartbeat(student.heart, 1.26, 2), FadeOut(gaze, run_time=0.5))
        self.at("heart slows as")
        self.play(heartbeat(student.heart, 1.28, 1),
                  Transform(student.shoulders, relaxed.shoulders), run_time=1.28)
        self.at("noise makes sense")
        safe.set_fill(TEAL, 0.31)
        self.play(FadeIn(safe), run_time=0.82)
        self.at("To read the response")
        context = window(8.60, 6.52, 1.65, -0.16, TEAL, fill=None).set_z_index(-1)
        self.play(Transform(safe, context), run_time=1.82)
        self.at("back in their setting")
        whole_gaze = Arrow(p(-3.77, 0.00), p(-2.82, 0.15), color=TEXT, stroke_width=4,
                           buff=0, max_tip_length_to_length_ratio=0.20)
        self.play(GrowArrow(whole_gaze), run_time=0.73)
        self.finish()


class S12End(EndCard):
    LINE = "Emotion links body, judgment and expression; read each in context."
