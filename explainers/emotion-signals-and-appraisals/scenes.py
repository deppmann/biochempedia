"""The same student and body signals, seen in different situations."""
from bp_parts import *
from bp_style import EndCard

# Reference palette: white structure, orange arousal, teal appraisal,
# gold inner feeling, and the house light blue for outward expression.
AROUSAL = ORANGE
APPRAISAL = TEAL
FEELING = GOLD
EXPRESSION = BLUE
AROUSED_CLOTHING = "#865748"
ROOM = "#233247"
SCENERY = "#3C506A"
CLOTHING = "#3B4C64"
FACE = "#324157"

HEAD = np.array([0.0, 1.81, 0.0])
HEART = np.array([-0.24, 0.22, 0.0])
LEFT_PALM = np.array([-1.98, -0.64, 0.0])
RIGHT_PALM = LEFT_PALM * np.array([-1, 1, 1])
LENS = HEAD + UP * 0.13
GAUGE = np.array([-4.75, -0.38, 0.0])
CHOICES = ("excited", "angry", "afraid")


def p(x, y):
    return np.array([x, y, 0.0])


def outline(start, curves, color=TEXT, width=3.5, fill=BG, opacity=0):
    shape = VMobject(stroke_color=color, stroke_width=width, fill_color=fill, fill_opacity=opacity)
    shape.start_new_path(p(*start))
    for a, b, c in curves:
        shape.add_cubic_bezier_curve_to(p(*a), p(*b), p(*c))
    return shape


def window():
    return RoundedRectangle(
        width=12.7, height=5.68, corner_radius=0.28, color=SCENERY,
        stroke_width=2, fill_color=ROOM, fill_opacity=1,
    ).move_to(p(0, -0.03)).set_z_index(-5)


def scenery(kind):
    """Set pieces share the same scene window and floor line."""
    floor = Line(p(-5.98, -2.36), p(5.98, -2.36), color=SCENERY, stroke_width=2)
    if kind == "classroom":
        board = RoundedRectangle(
            width=5.4, height=1.75, corner_radius=0.13, color=SCENERY,
            fill_color="#2A4050", fill_opacity=1, stroke_width=2,
        ).move_to(p(0, 0.62))
        rail = Line(p(-2.70, -0.36), p(2.70, -0.36), color=SCENERY, stroke_width=2.6)
        lectern = Polygon(
            p(-5.55, -0.38), p(-3.23, -0.38), p(-3.57, -0.82),
            p(-3.74, -2.36), p(-5.04, -2.36), p(-5.22, -0.82),
            color=SCENERY, stroke_width=2, fill_color="#2C3E53", fill_opacity=1,
        )
        return VGroup(floor, board, rail, lectern).set_z_index(-4)
    if kind == "gym":
        scoreboard = RoundedRectangle(
            width=3.22, height=1.43, corner_radius=0.16, color=SCENERY,
            fill_color="#182631", fill_opacity=1, stroke_width=2,
        ).move_to(p(-4.26, 1.55))
        lights = VGroup(*[
            RoundedRectangle(width=0.79, height=0.36, corner_radius=0.07,
                             stroke_width=0, fill_color=SCENERY, fill_opacity=1)
            .move_to(p(x, 1.63))
            for x in (-4.90, -3.62)
        ])
        markings = ArcBetweenPoints(p(2.51, -2.36), p(5.32, -2.36), angle=-0.85, color=SCENERY)
        return VGroup(floor, scoreboard, lights, markings).set_z_index(-4)
    if kind == "track":
        lane = Polygon(p(-5.98, -2.38), p(5.98, -2.38), p(5.98, -1.03),
                       p(-5.98, -1.03), stroke_width=0, fill_color="#4C4352", fill_opacity=1)
        track = VGroup(
            lane,
            *[Line(p(-5.98, y), p(5.98, y), color=SCENERY, stroke_width=2)
              for y in (-2.38, -1.93, -1.48, -1.03)],
            *[Line(p(3.3 + i * 0.47, -2.38 + i * 0.45),
                   p(3.55 + i * 0.47, -1.93 + i * 0.45), color=GREY, stroke_width=3)
              for i in range(3)]
        )
        return track.set_z_index(-4)
    return VGroup()


def curtain():
    return RoundedRectangle(
        width=12.61, height=5.59, corner_radius=0.25, stroke_width=0,
        fill_color="#20293A", fill_opacity=1,
    ).move_to(p(0, -0.03)).set_z_index(-3)


def head():
    return Ellipse(width=1.60, height=1.75, color=TEXT, stroke_width=4.0,
                   fill_color=FACE, fill_opacity=1).move_to(HEAD)


def student():
    """One upright silhouette, with room for chest, shoulders and palm cues."""
    torso = outline(
        (-0.42, 1.11),
        [
            ((-0.44, 0.91), (-0.68, 0.82), (-1.03, 0.76)),
            ((-1.53, 0.69), (-1.71, 0.21), (-1.85, -0.16)),
            ((-1.94, -0.32), (-2.07, -0.31), (-2.23, -0.39)),
            ((-2.63, -0.57), (-2.36, -0.96), (-2.03, -1.01)),
            ((-1.75, -1.09), (-1.50, -0.88), (-1.23, -0.71)),
            ((-1.21, -1.22), (-1.05, -2.02), (-0.97, -2.61)),
            ((-0.41, -2.61), (0.41, -2.61), (0.97, -2.61)),
            ((1.05, -2.02), (1.21, -1.22), (1.23, -0.71)),
            ((1.50, -0.88), (1.75, -1.09), (2.03, -1.01)),
            ((2.36, -0.96), (2.63, -0.57), (2.23, -0.39)),
            ((2.07, -0.31), (1.94, -0.32), (1.85, -0.16)),
            ((1.71, 0.21), (1.53, 0.69), (1.03, 0.76)),
            ((0.68, 0.82), (0.44, 0.91), (0.42, 1.11)),
            ((0.18, 1.11), (-0.18, 1.11), (-0.42, 1.11)),
        ],
        width=4.0, fill=CLOTHING, opacity=1,
    )
    collar = ArcBetweenPoints(p(-0.42, 0.82), p(0.42, 0.82), angle=0.85,
                              color=SCENERY, stroke_width=2.4)
    return torso, collar, head()


def world(kind="classroom"):
    return window(), scenery(kind), student(), scope_tag(size=28, color=TEXT)


def heart():
    return outline(
        (0, 0.11),
        [
            ((-0.16, 0.34), (-0.43, 0.10), (-0.29, -0.07)),
            ((-0.22, -0.17), (-0.10, -0.27), (0, -0.33)),
            ((0.10, -0.27), (0.22, -0.17), (0.29, -0.07)),
            ((0.43, 0.10), (0.16, 0.34), (0, 0.11)),
        ], AROUSAL, 3, AROUSAL, 0.88,
    ).move_to(HEART)


def lungs():
    left = outline(
        (-0.38, 0.44),
        [((-0.64, 0.33), (-0.84, -0.04), (-0.84, -0.40)),
         ((-0.84, -0.59), (-0.58, -0.57), (-0.36, -0.45))],
        AROUSAL, 6,
    )
    right = outline(
        (0.34, 0.44),
        [((0.62, 0.34), (0.84, -0.04), (0.84, -0.40)),
         ((0.84, -0.59), (0.55, -0.57), (0.32, -0.45))],
        AROUSAL, 6,
    )
    return VGroup(left, right)


def shoulders():
    def mark(x, y, direction):
        return VGroup(*[
            Line(p(x, y) + d, p(x + direction * 0.18, y + 0.13) + d,
                 color=AROUSAL, stroke_width=4)
            for d in (ORIGIN, p(direction * 0.17, -0.14))
        ])
    return VGroup(mark(-1.03, 0.51, -1), mark(1.03, 0.51, 1))


def damp_palms():
    def drop(at, scale):
        return outline(
            (0, 0.14),
            [((-0.05, 0.05), (-0.15, -0.02), (-0.08, -0.10)),
             ((-0.04, -0.16), (0.04, -0.16), (0.08, -0.10)),
             ((0.15, -0.02), (0.05, 0.05), (0, 0.14))],
            AROUSAL, 0, AROUSAL, 1,
        ).scale(scale).move_to(at)
    return VGroup(*[
        drop(center + offset * direction, scale)
        for center, direction in ((LEFT_PALM, RIGHT), (RIGHT_PALM, LEFT))
        for offset, scale in ((0.0, 0.80), (0.21, 0.61))
    ])


def body_signals():
    return tuple(icon.set_z_index(2) for icon in (heart(), lungs(), shoulders(), damp_palms()))


def beats(shape, count, scale=1.22):
    """A finite set of contractions or breaths, with the same resting shape."""
    resting = shape.copy()
    return UpdateFromAlphaFunc(
        shape, lambda m, a: m.become(
            resting.copy().scale(1 + (scale - 1) * np.sin(np.pi * count * a) ** 2)
        ), rate_func=linear,
    )


def arousal_gauge(level):
    """Reference film's bottom-anchored gauge, with a qualitative scale."""
    tracker = ValueTracker(level)
    frame = RoundedRectangle(
        width=1.02, height=3.50, corner_radius=0.14, stroke_width=2.8,
        stroke_color=AROUSAL, fill_color=BG, fill_opacity=1,
    ).move_to(GAUGE)
    base = frame.get_bottom() + UP * 0.085
    frame.signal = 0

    def fill():
        height = 3.33 * tracker.get_value()
        return RoundedRectangle(
            width=0.85, height=height, corner_radius=min(0.11, height / 2),
            stroke_width=0, fill_color=interpolate_color(ManimColor(AROUSAL), WHITE, 0.69 * frame.signal),
            fill_opacity=0.88 + 0.12 * frame.signal,
        ).move_to(base + UP * height / 2)

    interior = always_redraw(fill)
    label = place_label(T("bodily arousal", 30, AROUSAL), frame, dirs=(UP,), buff=0.22)
    return tracker, frame, interior, label


def gauge_emphasis(frame, count=1):
    def highlight(mob, alpha):
        mob.signal = np.sin(np.pi * count * alpha) ** 2
        mob.set_stroke(width=2.8 + 3.2 * mob.signal)

    return UpdateFromAlphaFunc(
        frame, highlight, rate_func=linear,
    )


def heading(text, color=TEXT):
    return T(text, 38, color, weight=BOLD).move_to(p(0, 3.32))


def hook_question():
    question = T("Nervous or excited?", 36, FEELING).move_to(p(3.92, 1.85))
    mark = T("?", 120, FEELING, font=TITLE_FONT).move_to(p(3.68, 0.27))
    return question, mark


def classroom_title():
    return fit_text("Same Racing Heart, Different Feelings", max_w=11.9, size=46,
                    min_size=36, font=TITLE_FONT).move_to(p(-0.18, 3.31))


def parts_badges():
    badges = [
        boxed_label(text, color, size=32, min_size=28, fill_opacity=0.13).move_to(p(x, y))
        for text, color, x, y in (
            ("body changes", AROUSAL, -4.17, 1.22),
            ("judgment", APPRAISAL, 4.03, 1.22),
            ("inner feeling", FEELING, -4.17, -1.45),
            ("outward actions", EXPRESSION, 4.03, -1.45),
        )
    ]
    for badge in badges:
        badge.label.set_color(WHITE)
    return badges


def smile():
    return ArcBetweenPoints(HEAD + p(-0.28, -0.22), HEAD + p(0.28, -0.22),
                            angle=1.02, color=EXPRESSION, stroke_width=5.0)


def slots():
    return VGroup(*[
        boxed_label(text, FEELING, size=35, box=(3.19, 0.94), min_size=28,
                    stroke=5.4, fill_opacity=0).move_to(p(4.10, y))
        for text, y in zip(CHOICES, (1.35, 0.07, -1.21))
    ])


def predict_question():
    return question_card("Body signals alone: which feeling?", y=3.34, left=-4.85,
                         color=FEELING, size=37).question


def lens():
    glass = Ellipse(width=1.10, height=0.68, color=APPRAISAL, stroke_width=3.1,
                    fill_color=APPRAISAL, fill_opacity=0.22).move_to(LENS)
    highlight = ArcBetweenPoints(LENS + p(-0.34, 0.04), LENS + p(-0.09, 0.21),
                                 angle=-0.5, color=APPRAISAL, stroke_width=3)
    return VGroup(glass, highlight).set_z_index(2)


def lens_label():
    return heading("Appraisal", APPRAISAL)


def stream(start, bend_a, bend_b, end, color, width=7):
    return outline(start, [(bend_a, bend_b, end)], color=color, width=width)


def signal_paths():
    """Two cues enter the same location where the feeling is shown."""
    orange = stream((-0.38, -0.11), (0.22, -0.91), (0.93, -1.20), (2.42, -0.70), AROUSAL, 13)
    teal = stream((0.44, 1.77), (1.22, 1.22), (0.93, -0.08), (2.42, -0.70), APPRAISAL, 13)
    return orange, teal


def feeling_badge(text, y=-0.73):
    return boxed_label(text, FEELING, size=33, fill_opacity=0.17).move_to(p(4.30, y))


def falling_book():
    cover = RoundedRectangle(width=0.88, height=0.66, corner_radius=0.06, color=TEXT,
                             stroke_width=2.4, fill_color=SCENERY, fill_opacity=1)
    spine = Line(p(-0.28, -0.31), p(-0.28, 0.31), color=TEXT, stroke_width=2)
    page = Line(p(-0.16, -0.18), p(0.35, -0.18), color=TEXT, stroke_width=2)
    return VGroup(cover, spine, page).rotate(-0.36).move_to(p(4.27, 1.86))


def cue_glow(center, width, height, color, opacity=0.45):
    """Light up the area involved in a named body or appraisal cue."""
    return Ellipse(width=width, height=height, stroke_width=0, fill_color=color,
                   fill_opacity=opacity).move_to(center).set_z_index(1)


class S00Hook(SpokenScene):
    def construct(self):
        panel, room, person, tag = world()
        question, mark = hook_question()
        h, breath, _, palms = body_signals()
        chest = cue_glow(p(0, -0.09), 2.30, 1.44, BG, opacity=0.76)
        chest.set_stroke(AROUSAL, width=2.6, opacity=0.65)
        hands = VGroup(*(cue_glow(center, 0.74, 0.46, BG, opacity=0.70)
                         for center in (LEFT_PALM, RIGHT_PALM)))
        self.add(panel, room, *person, tag)
        self.at("how does your brain")
        self.play(FadeIn(question), GrowFromCenter(mark), run_time=0.85)
        self.at("your name is next")
        self.play(Indicate(room[3], color=GREY, scale_factor=1), run_time=2.25)
        self.at("your heart pounds", lead=0.5)
        self.play(DrawBorderThenFill(h), FadeIn(chest),
                  person[0].animate.set_fill(AROUSED_CLOTHING), run_time=0.36)
        self.play(beats(h, 2), run_time=0.66)
        self.at("your breathing speeds", lead=0.36)
        self.play(Create(breath), chest.animate.stretch(1.17, 0), run_time=0.45)
        self.play(beats(breath, 2, 1.10), run_time=0.85)
        self.at("your palms grow damp", lead=0.32)
        self.play(LaggedStart(*(GrowFromCenter(d) for d in palms), lag_ratio=0.43),
                  FadeIn(hands), FadeOut(chest), run_time=1.26)
        self.at("those same body changes")
        self.play(beats(h, 3), beats(breath, 2, 1.10), FadeOut(hands), run_time=2.2)
        self.at("championship game", lead=0.57)
        self.play(FadeOut(room), run_time=0.34)
        self.play(FadeIn(scenery("gym")), beats(h, 3), beats(breath, 2, 1.10),
                  person[0].animate.set_fill(CLOTHING), run_time=1.32)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Same Racing Heart, Different Feelings"
    LESSON = "Emotions as Body Signals and Appraisals"

    def construct(self):
        panel, room, person, tag = world("gym")
        h, breath, _, palms = body_signals()
        self.add(panel, room, *person, tag, h, breath, palms, *hook_question())
        title = classroom_title()
        self.play(FadeIn(title, rate_func=squish_rate_func(smooth, 0, 0.21)),
                  beats(h, 3), beats(breath, 2, 1.08), run_time=2.0)


class S02MeetEmotion(SpokenScene):
    def construct(self):
        panel, room, person, tag = world("gym")
        h, breath, _, palms = body_signals()
        question, mark = hook_question()
        title = classroom_title()
        body, judgment, feeling, outward = parts_badges()
        self.add(panel, room, *person, tag, h, breath, palms, question, mark, title)
        self.at("to answer that")
        self.play(FadeOut(VGroup(question, mark, title)), run_time=1.0)
        self.at("what an emotion")
        self.play(Indicate(person[0], color=WHITE, scale_factor=1), run_time=1.50)
        self.at("an emotion is a short")
        self.play(FadeOut(room), run_time=0.74)
        self.at("four connected parts")
        self.play(FadeIn(VGroup(*(badge.box for badge in (body, judgment, feeling, outward)))),
                  run_time=1.55)
        self.at("body changes", lead=0.45)
        self.play(FadeIn(body.label), body.box.animate.set_fill(opacity=0.49),
                  beats(h, 2), beats(breath, 1, 1.1), run_time=1.35)
        self.at("a judgment of", lead=0.44)
        glass = lens()
        self.play(FadeIn(judgment.label), judgment.box.animate.set_fill(opacity=0.52),
                  FadeIn(glass), FadeOut(VGroup(h, breath, palms)), run_time=0.70)
        self.at("inner feeling", lead=0.42)
        inside = cue_glow(p(0, -0.21), 1.85, 1.52, FEELING)
        self.play(FadeIn(feeling.label), feeling.box.animate.set_fill(opacity=0.49),
                  FadeOut(glass), GrowFromCenter(inside), run_time=0.92)
        self.at("outward actions", lead=0.47)
        self.play(FadeIn(outward.label), outward.box.animate.set_fill(opacity=0.50),
                  FadeOut(inside), run_time=1.15)
        self.at("smiling after a win", lead=0.25)
        self.play(Create(smile()), run_time=1.46)
        self.finish()


class S03BodilyArousal(SpokenScene):
    def construct(self):
        panel, _, person, tag = world()
        body, judgment, feeling, outward = parts_badges()
        for badge, opacity in zip((body, judgment, feeling, outward), (0.49, 0.52, 0.49, 0.50)):
            badge.box.set_fill(opacity=opacity)
        grin = smile()
        h, breath, tension, palms = body_signals()
        level, frame, fill, label = arousal_gauge(0.17)
        self.add(panel, *person, tag, body, judgment, feeling, outward, grin)
        self.at("begin with the body changes")
        self.play(FadeOut(VGroup(judgment, feeling, outward, grin)),
                  Indicate(body.box, color=AROUSAL, scale_factor=1), run_time=1.30)
        self.at("scientists call bodily arousal")
        self.play(FadeOut(body), run_time=0.40)
        self.play(FadeIn(frame), FadeIn(fill), run_time=0.55)
        self.play(FadeIn(label), run_time=0.52)
        self.at("means physical shifts")
        self.play(person[0].animate.set_fill(AROUSED_CLOTHING), run_time=1.34)
        self.at("faster heartbeat", lead=0.48)
        self.play(DrawBorderThenFill(h), run_time=0.36)
        self.play(beats(h, 2), level.animate.set_value(0.30), run_time=1.0)
        self.at("quick breathing", lead=0.35)
        self.play(Create(breath), run_time=0.36)
        self.play(beats(breath, 1, 1.10), level.animate.set_value(0.45), run_time=0.67)
        self.at("tense muscles", lead=0.35)
        self.play(Create(tension), level.animate.set_value(0.59), run_time=0.87)
        self.at("damp palms", lead=0.39)
        self.play(LaggedStart(*(GrowFromCenter(d) for d in palms), lag_ratio=0.29),
                  level.animate.set_value(0.72), run_time=1.13)
        self.at("those shifts ready your body")
        link = stream((-1.10, -1.13), (-2.05, -1.53), (-3.12, -1.23), (-4.28, -0.81),
                      AROUSAL, width=5)
        self.play(ShowPassingFlash(link, time_width=0.65), level.animate.set_value(0.87),
                  person[0].animate.set_fill(CLOTHING),
                  run_time=2.25)
        self.at("getting set before", lead=0.53)
        self.play(Create(scenery("track")), run_time=1.56)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        panel, track, person, tag = world("track")
        level, frame, fill, label = arousal_gauge(0.87)
        h, breath, tension, palms = body_signals()
        drape, question, options = curtain(), predict_question(), slots()
        self.add(panel, track, *person, tag, frame, fill, label, h, breath, tension, palms)
        self.at("now test a common belief")
        self.play(gauge_emphasis(frame), run_time=2.32)
        self.at("cover the scene", lead=0.38)
        self.play(GrowFromEdge(drape, LEFT), run_time=1.90)
        self.at("show only the orange")
        self.play(FadeOut(VGroup(h, breath, tension, palms)), gauge_emphasis(frame), run_time=2.05)
        self.at("heart pounding")
        self.play(gauge_emphasis(frame, 2), run_time=0.78)
        self.at("breathing fast")
        self.play(gauge_emphasis(frame), run_time=0.82)
        self.at("muscles tense")
        self.play(gauge_emphasis(frame), run_time=0.69)
        self.at("palms damp")
        self.play(gauge_emphasis(frame), run_time=0.92)
        self.at("can those body signals", lead=0.40)
        self.play(FadeIn(question), run_time=1.25)
        self.at("student feels excited", lead=0.34)
        self.play(Create(options[0].box), FadeIn(options[0].label), run_time=0.75)
        self.at("angry", lead=0.32)
        self.play(Create(options[1].box), FadeIn(options[1].label), run_time=0.67)
        self.at("or afraid", lead=0.28)
        self.play(Create(options[2].box, rate_func=linear), FadeIn(options[2].label),
                  gauge_emphasis(frame), run_time=1.70)
        self.finish()


def prediction_world():
    panel, _, person, tag = world()
    _, frame, fill, label = arousal_gauge(0.87)
    return (panel, curtain(), *person, tag, frame, fill, label, predict_question(), slots())


class S05PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*prediction_world())
        self.wait(float(os.environ["KX_DURATION"]))


class S06Reveal(SpokenScene):
    def construct(self):
        *picture, frame, fill, label, _, options = prediction_world()
        self.add(*picture, frame, fill, label, heading("Several feelings can fit"), options)
        self.at("now")
        self.play(gauge_emphasis(frame), run_time=0.78)
        self.at("a pounding heart")
        self.play(gauge_emphasis(frame, 3), run_time=2.55)
        self.at("yet bodily arousal")
        self.play(gauge_emphasis(frame), run_time=3.32)
        self.at("the same fast pulse")
        self.play(gauge_emphasis(frame, 3), run_time=2.52)
        self.at("across excitement", lead=0.18)
        self.play(options[0].box.animate.set_stroke(width=7.1), run_time=0.78)
        self.at("anger", lead=0.2)
        self.play(options[1].box.animate.set_stroke(width=7.1), run_time=0.61)
        self.at("and fear", lead=0.12)
        self.play(options[2].box.animate.set_stroke(width=7.1), run_time=0.88)
        self.at("body signals alone")
        self.play(gauge_emphasis(frame), run_time=2.47)
        self.finish()


class S07AppraisalAndGuidingIdea(SpokenScene):
    def construct(self):
        *picture, frame, fill, label, _, options = prediction_world()
        for option in options:
            option.box.set_stroke(width=7.1)
        cover = picture[1]
        old_heading = heading("Several feelings can fit")
        glass, appraisal = lens(), lens_label()
        track = scenery("track")
        self.add(*picture, track, frame, fill, label, old_heading, options)
        self.at("so how does your brain")
        raised = cover.copy().stretch(0.001, 1, about_edge=UP).set_fill(opacity=0)
        self.play(FadeOut(VGroup(options, old_heading)), run_time=0.52)
        self.play(Transform(cover, raised, remover=True), run_time=1.62)
        self.at("it uses appraisal", lead=0.47)
        focus = cue_glow(LENS, 1.43, 1.02, APPRAISAL, 0.55)
        self.play(DrawBorderThenFill(glass), GrowFromCenter(focus), run_time=0.60)
        self.play(FadeIn(appraisal), run_time=0.58)
        self.at("quick judgment")
        self.play(FadeOut(focus), run_time=1.68)
        goals = boxed_label("Goals", APPRAISAL, size=34, box=(2.4, 0.82), fill_opacity=0.33)
        safety = boxed_label("Safety", APPRAISAL, size=34, box=(2.4, 0.82), fill_opacity=0.33)
        goals.label.set_color(WHITE)
        safety.label.set_color(WHITE)
        goals.move_to(p(4.13, 1.30))
        safety.move_to(p(4.13, -0.08))
        self.at("for your goals", lead=0.47)
        self.play(FadeIn(goals), run_time=0.66)
        self.at("or safety", lead=0.24)
        self.play(FadeIn(safety), run_time=0.55)
        rays = [
            stream((5.32, y), (3.20, y), (1.57, 1.10 + offset), (0.49, 1.68 + offset),
                   APPRAISAL, 16)
            for y, offset in ((1.37, 0.33), (0.84, 0.22), (0.31, 0.11), (-0.22, 0))
        ]
        self.at("your brain blends")
        self.play(FadeOut(VGroup(goals, safety, track)), run_time=0.60)
        self.at("nerve messages from", lead=0.43)
        self.play(*(ShowPassingFlash(ray, time_width=0.85) for ray in rays), run_time=2.03)
        thought = VGroup(
            Ellipse(width=1.38, height=0.98, color=APPRAISAL, fill_color=APPRAISAL, fill_opacity=0.78)
            .move_to(p(-3.30, 0.83)),
            Dot(p(-2.47, 0.96), radius=0.12, color=APPRAISAL),
            Dot(p(-2.17, 1.09), radius=0.08, color=APPRAISAL),
        )
        memory = VGroup(*[RoundedRectangle(width=1.36, height=0.96, corner_radius=0.08,
                                           color=APPRAISAL, stroke_width=3, fill_color=APPRAISAL,
                                           fill_opacity=0.76).move_to(p(x, y))
                          for x, y in ((-3.06, 0.02), (-3.25, 0.25), (-3.44, 0.48))])
        self.at("internal thoughts", lead=0.43)
        self.play(FadeIn(thought), run_time=0.44)
        self.play(FadeOut(thought, target_position=LENS, scale=0.20), run_time=0.72)
        self.at("and memories", lead=0.38)
        self.play(Create(memory), run_time=0.57)
        self.play(FadeOut(memory, target_position=LENS, scale=0.14), run_time=1.14)
        orange, teal = signal_paths()
        glow = Dot(p(2.43, -0.70), radius=0.26, color=FEELING)
        self.at("emotions combine bodily", lead=0.24)
        self.play(Create(orange), FadeOut(VGroup(frame, fill, label)), run_time=1.52)
        fill.suspend_updating()
        self.at("with how the brain")
        self.play(Create(teal), run_time=1.30)
        self.play(GrowFromCenter(glow), FadeIn(feeling_badge("inner feeling")), run_time=0.62)
        self.finish()


class S08SameArousalTwoAppraisals(SpokenScene):
    def construct(self):
        panel, _, person, tag = world()
        glass, appraisal = lens(), lens_label()
        level, frame, fill, label = arousal_gauge(0.38)
        orange, teal = signal_paths()
        glow = Dot(p(2.43, -0.70), radius=0.26, color=FEELING)
        inner = feeling_badge("inner feeling")
        h, _, tension, _ = body_signals()
        self.add(panel, *person, tag, glass, appraisal, orange, teal, glow, inner)
        self.at("watch appraisal steer")
        self.play(FadeOut(VGroup(orange, teal, glow, inner)), run_time=0.65)
        self.play(FadeIn(VGroup(frame, fill, label)), run_time=1.04)

        sound = VGroup(*[
            Arc(radius=r, start_angle=-0.53, angle=1.06, arc_center=p(-3.31, 0.80),
                color=TEXT, stroke_width=4)
            for r in (0.23, 0.43, 0.68)
        ])
        self.at("a sudden bang", lead=0.45)
        self.play(LaggedStart(*(Create(arc) for arc in sound), lag_ratio=0.4), run_time=1.00)
        self.play(FadeOut(sound, shift=RIGHT * 1.2), run_time=0.60)
        self.at("your heart jump", lead=0.39)
        self.play(DrawBorderThenFill(h), level.animate.set_value(0.84), run_time=0.55)
        self.play(beats(h, 2), run_time=0.66)
        self.at("muscles tense", lead=0.2)
        self.play(Create(tension), person[0].animate.set_fill(AROUSED_CLOTHING), run_time=0.76)

        branch = stream((0.50, 1.87), (1.51, 1.68), (1.39, 0.70), (2.57, 0.70), APPRAISAL, 4)
        danger = boxed_label("real danger", APPRAISAL, size=32).move_to(p(4.28, 0.70))
        safe = boxed_label("seems safe", APPRAISAL, size=32).move_to(p(4.28, 0.70))
        rising = feeling_badge("fear can rise")
        easing = feeling_badge("fear can ease")
        down = Arrow(p(4.28, 0.23), p(4.28, -0.27), buff=0, color=FEELING,
                     stroke_width=3, max_tip_length_to_length_ratio=0.33)
        self.at("judging that bang", lead=0.31)
        self.play(Create(branch), run_time=0.92)
        self.play(FadeIn(danger), run_time=0.54)
        self.at("can feed fear", lead=0.22)
        self.play(GrowArrow(down), run_time=0.42)
        self.play(FadeIn(rising), run_time=0.76)
        self.at("a dropped book", lead=0.35)
        self.play(FadeOut(VGroup(danger, rising, down)), run_time=0.30)
        book = falling_book()
        self.play(FadeIn(book, shift=DOWN * 0.61), run_time=0.65)
        self.play(FadeIn(safe), run_time=0.66)
        self.at("so fear can ease", lead=0.20)
        self.play(GrowArrow(down), run_time=0.40)
        self.play(FadeIn(easing), run_time=1.03)
        self.at("body changes and appraisal")
        order = heading("Order can vary")
        self.play(FadeOut(VGroup(branch, safe, easing, book, down, h, tension)),
                  person[0].animate.set_fill(CLOTHING), run_time=0.41)
        self.play(swap(appraisal, order), run_time=0.55)
        self.play(gauge_emphasis(frame), run_time=0.62)
        self.play(Indicate(glass[0], color=APPRAISAL, scale_factor=1.12), run_time=0.65)
        self.at("in different orders", lead=0.46)
        self.play(Indicate(glass[0], color=APPRAISAL, scale_factor=1.12), run_time=0.61)
        self.play(gauge_emphasis(frame), run_time=0.87)
        self.finish()


class S09WhatShapesAppraisal(SpokenScene):
    def construct(self):
        panel, _, person, tag = world()
        glass, order = lens(), heading("Order can vary")
        appraisal = lens_label()
        level, frame, fill, label = arousal_gauge(0.84)
        self.add(panel, *person, tag, frame, fill, label, glass, order)
        self.at("not every brain judges")
        self.play(swap(order, appraisal), run_time=0.75)
        self.play(glass[0].animate.set_fill(opacity=0.4), run_time=1.65)
        self.play(FadeOut(VGroup(frame, fill, label)), run_time=0.55)
        fill.suspend_updating()
        factors = [
            boxed_label(text, APPRAISAL, size=30, corner_radius=0.30).move_to(p(x, y))
            for text, x, y in (
                ("past experience", -3.99, 0.83), ("knowledge", 3.94, 1.15),
                ("culture", 3.94, -0.38),
            )
        ]
        for phrase, badge in zip(("past experience", "knowledge", "and culture"), factors):
            self.at(phrase, lead=0.46)
            self.play(FadeIn(badge), run_time=0.39)
        self.at("all shape each appraisal", lead=0.07)
        for badge, direction in zip(factors, (RIGHT, LEFT, LEFT)):
            ring = Circle(radius=0.18, color=APPRAISAL, stroke_width=3)
            ring.next_to(badge, direction, buff=0.19)
            self.add(ring)
            self.play(FadeOut(ring, target_position=LENS, scale=0.22), run_time=0.62)
        self.at("return to waiting")
        self.play(FadeOut(VGroup(*factors)), run_time=0.51)
        self.play(Create(scenery("classroom")), run_time=1.24)
        self.at("that pounding heart", lead=0.40)
        level, frame, fill, label = arousal_gauge(0.87)
        h, _, _, palms = body_signals()
        self.play(FadeIn(VGroup(frame, fill, label)), DrawBorderThenFill(h), run_time=0.64)
        self.play(beats(h, 2), run_time=0.82)
        self.at("those damp palms", lead=0.36)
        self.play(LaggedStart(*(GrowFromCenter(d) for d in palms), lag_ratio=0.35), run_time=0.92)
        nerves, excitement = feeling_badge("nerves", 0.72), feeling_badge("excitement", -0.77)
        self.at("fit nerves", lead=0.29)
        self.play(glass.animate.rotate(0.12, about_point=LENS), FadeIn(nerves), run_time=0.65)
        self.at("or excitement", lead=0.18)
        self.play(glass.animate.rotate(-0.23, about_point=LENS), FadeIn(excitement), run_time=0.75)
        self.at("your brain's judgment")
        self.play(glass.animate.rotate(0.11, about_point=LENS), run_time=1.14)
        self.finish()


def facial_features(face):
    center = face.get_center()
    brows = VGroup(*[
        ArcBetweenPoints(center + p(x - 0.31, 0.80), center + p(x + 0.31, 0.80),
                         angle=-0.28, color=EXPRESSION, stroke_width=5)
        for x in (-0.83, 0.83)
    ])
    eyes = VGroup(*[
        VGroup(Ellipse(width=0.64, height=0.31, color=EXPRESSION, stroke_width=4)
               .move_to(center + p(x, 0.30)),
               Dot(center + p(x, 0.30), radius=0.081, color=EXPRESSION))
        for x in (-0.83, 0.83)
    ])
    mouth = ArcBetweenPoints(center + p(-0.48, -0.62), center + p(0.48, -0.62),
                             angle=0.13, color=EXPRESSION, stroke_width=5)
    return brows, eyes, mouth


class S10ReturnAndHandoff(SpokenScene):
    def construct(self):
        panel, room, person, tag = world()
        torso, collar, face = person
        h, _, _, palms = body_signals()
        glass, appraisal = lens(), lens_label()
        glass[0].set_fill(opacity=0.4)
        _, frame, fill, label = arousal_gauge(0.87)
        nerves, excitement = feeling_badge("nerves", 0.72), feeling_badge("excitement", -0.77)
        self.add(panel, room, *person, tag, glass, appraisal, h, palms, frame, fill, label,
                 nerves, excitement)
        orange, teal = signal_paths()
        self.at("emotions pair body signals")
        self.play(FadeOut(VGroup(nerves, excitement, appraisal, frame, fill, label)), run_time=0.52)
        fill.suspend_updating()
        self.play(Create(orange), run_time=1.12)
        self.at("with your brain's appraisal")
        self.play(Create(teal), run_time=1.03)
        halo = VGroup(torso, face).copy().set_fill(FEELING, opacity=0.36)
        halo.set_stroke(FEELING, width=9, opacity=0.67).set_z_index(1)
        self.play(FadeIn(halo), FadeOut(VGroup(orange, teal)), run_time=1.31)
        self.at("this whole body view")
        scope = caption("Everyday whole-body view", color=TEXT, size=31, y=3.32).set_x(0)
        self.play(FadeIn(scope), run_time=1.11)
        self.at("leaving nerve cell")
        self.play(FadeOut(scope), FadeOut(halo), run_time=1.65)
        self.at("outward expressions", lead=0.48)
        close = Ellipse(width=4.40, height=4.92, color=TEXT, stroke_width=4,
                        fill_color=FACE, fill_opacity=1).move_to(p(0, -0.04))
        mid = close.copy().scale(0.74).move_to(p(0, 0.47))
        brows, eyes, mouth = facial_features(close)
        features = VGroup(brows, eyes, mouth)
        features.scale(0.74, about_point=close.get_center()).shift(mid.get_center() - close.get_center())
        self.play(Transform(face, mid), FadeOut(VGroup(room, torso, collar, h, palms, glass)),
                  run_time=1.52)
        self.play(Create(brows), run_time=0.63)
        self.play(FadeIn(eyes), run_time=0.59)
        self.play(Create(mouth), run_time=0.71)
        self.at("someone sees your face")
        self.play(Transform(face, close),
                  features.animate.scale(1 / 0.74, about_point=mid.get_center())
                  .shift(close.get_center() - mid.get_center()),
                  run_time=2.10)
        self.at("can one expression alone", lead=0.37)
        disc = Circle(radius=0.94, color=FEELING, stroke_width=3.5,
                      fill_color=FEELING, fill_opacity=0.32).move_to(p(4.04, 0.43))
        mark = T("?", 109, FEELING, font=TITLE_FONT).move_to(disc)
        self.play(GrowFromCenter(disc), run_time=0.76)
        self.play(FadeIn(mark), run_time=0.94)
        self.finish()


class S11End(EndCard):
    LINE = "Emotions pair body signals with your brain's appraisal."
