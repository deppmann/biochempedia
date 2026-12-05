"""Words, Perception and Pathways on one dark teaching surface.

Colour map, shared with the companion chapter: TEAL for incoming language
forms and word labels, GOLD for meaning, CORAL for speech output, TEXT
for neutral instructions and timing, GREY for the schematic scaffolds.
Only the experimental shade samples use the blues below.
"""

from bp_parts import *

CORAL = "#FC6255"
LIGHT_BLUE = "#649DEA"
OTHER_LIGHT = "#87B7F0"
DARK_BLUE = "#315E9E"
BRAIN_FILL = "#2B3B4B"
BRAIN_FOLD = "#4B6071"
INACTIVE_VENTRAL_OPACITY = 0.28

LESSON_TITLE = "Language Structure, Acquisition and Neural Pathways"
HOOK_TITLE = "Can words change seeing?"
PREDICT = "Which step got faster?"
CHOICE_X = 2.18
CHOICE_Y = -1.61
SAMPLE_Y = 1.14
TRIAL_SIDE = 2.36
TIMER_CENTER = np.array([4.81, 0.63, 0])


def at_xy(x, y):
    return np.array([x, y, 0.0])


def heading(text, color=TEXT, size=38, x=0, y=3.27):
    return T(text, size, color).move_to(at_xy(x, y))


def shade(color, x, y, side=TRIAL_SIDE):
    return Square(
        side_length=side, fill_color=color, fill_opacity=1,
        stroke_color=TEXT, stroke_opacity=0.42, stroke_width=1.8,
    ).move_to(at_xy(x, y))


def opening_shades():
    return shade(LIGHT_BLUE, -2.67, -0.04, 4.7), shade(DARK_BLUE, 2.67, -0.04, 4.7)


def trial_choices(other=DARK_BLUE):
    return shade(LIGHT_BLUE, -CHOICE_X, CHOICE_Y), shade(other, CHOICE_X, CHOICE_Y)


def trial(other=DARK_BLUE):
    left, right = trial_choices(other)
    sample = shade(LIGHT_BLUE, 0, SAMPLE_Y)
    return left, right, sample


def word_tile(text, x, y, width=None, size=32):
    return boxed_label(
        text, TEAL, size=size, box=(width, 0.70) if width else None,
        pad=0.19, min_size=28, fill_opacity=0.16,
    ).move_to(at_xy(x, y))


def schematic():
    return scope_tag(size=28, color=TEXT)


def timer_rim():
    return Circle(radius=0.78, color=TEXT, stroke_width=4).move_to(TIMER_CENTER)


def timer_interval():
    return Arc(
        radius=0.78, start_angle=PI / 2, angle=-TAU, arc_center=TIMER_CENTER,
        stroke_color=TEXT, stroke_width=30,
    )


def keypress():
    return RoundedRectangle(
        corner_radius=0.12, width=1.04, height=0.66, color=TEXT,
        stroke_width=3, fill_color=TEXT, fill_opacity=0,
    ).move_to(at_xy(4.81, CHOICE_Y))


def response_tile(choice):
    return choice.copy().set_z_index(2)


def approach_sample(response, sample):
    """Lift the chosen shade out of its slot and bring it toward the reference."""
    return response.animate.scale(0.40).move_to(sample.get_bottom() + DOWN * 0.64)


def predict_question():
    return question_card(PREDICT, y=3.26, color=TEXT, size=40, left=-2.95)


def memory_grid():
    cells = VGroup(*[
        Square(
            side_length=0.48, stroke_color=TEXT, stroke_width=3,
            fill_color=TEXT, fill_opacity=0.88 if (row, col) in {(0, 2), (1, 0), (2, 1)} else 0.06,
        ).move_to(at_xy((col - 1) * 0.61, (1 - row) * 0.61))
        for row in range(3) for col in range(3)
    ])
    cells.move_to(at_xy(4.72, 0.83))
    label = place_label(T("remember grid", 30), cells, dirs=(UP,), buff=0.23)
    return VGroup(cells, label)


def shade_strip():
    shades = (DARK_BLUE, "#4275B1", "#5289CE", LIGHT_BLUE, OTHER_LIGHT)
    return VGroup(*[shade(color, (i - 2) * 2.08, 0.17, 2.07).stretch(1.42, 1)
                    for i, color in enumerate(shades)])


def statement(text, center, width, color=TEXT, size=34):
    label = boxed_label(
        text, color, size=size, box=(width, 0.80), min_size=28, pad=0.14,
        fill_opacity=0.36, stroke=2,
    ).move_to(center)
    label.label.set_color(TEXT)
    return label


class S00Hook(SpokenScene):
    def construct(self):
        left, right = opening_shades()
        question = heading(HOOK_TITLE, size=43)
        self.add(left, right, question)

        self.at("Can words change", lead=0.55)
        self.play(
            left.animate.shift(LEFT * 0.18),
            right.animate.shift(RIGHT * 0.18), run_time=1.15,
        )
        self.at("Look at two shades", lead=0.35)
        self.play(
            left.animate.set_stroke(opacity=0.85),
            right.animate.set_stroke(opacity=0.85), run_time=1.10,
        )
        english = heading("English", size=38)
        blue = word_tile("blue", 0, -3.11, width=7.2, size=34)
        self.at("English has one", lead=0.55)
        self.play(swap(question, english, run_time=0.75))
        self.play(FadeIn(blue, shift=UP * 0.24), run_time=1.12)

        russian = heading("Russian", size=38)
        light = word_tile("light blue", -2.85, -3.11, width=3.52, size=34)
        dark = word_tile("dark blue", 2.85, -3.11, width=3.52, size=34)
        self.at("Russian uses separate", lead=0.52)
        self.play(
            swap(english, russian, run_time=0.90),
            FadeOut(blue, shift=DOWN * 0.25), run_time=0.9,
        )
        self.at("basic terms for light", lead=0.35)
        self.play(FadeIn(light, shift=RIGHT * 0.72), run_time=0.94)
        self.at("and dark blue", lead=0.30)
        self.play(FadeIn(dark, shift=LEFT * 0.72), run_time=0.94)
        self.at("Would that help", lead=0.25)
        self.play(swap(russian, heading("Would names help you match?", size=41), run_time=0.95))
        self.finish()


class S00Title(TitleCard):
    LESSON = LESSON_TITLE
    TITLE = "Words, Perception and Pathways"

    def construct(self):
        left, right = opening_shades()
        left.shift(LEFT * 0.18).set_stroke(opacity=0.85)
        right.shift(RIGHT * 0.18).set_stroke(opacity=0.85)
        self.add(left, right)
        lesson = heading(self.LESSON.upper(), size=28, y=3.36)
        title = T(self.TITLE, 54, font=TITLE_FONT).move_to(at_xy(0, 2.45))
        rule = Line(at_xy(-1.15, 1.76), at_xy(1.15, 1.76), color=GOLD, stroke_width=4)
        left_slot, right_slot = trial_choices()
        self.play(
            Transform(left, left_slot), Transform(right, right_slot),
            FadeIn(lesson), FadeIn(title), GrowFromCenter(rule),
            run_time=1.18,
        )
        self.wait(0.56)
        self.play(FadeOut(VGroup(lesson, title, rule)), run_time=0.27)


class S01MatchingTrial(SpokenScene):
    def construct(self):
        left, right, sample = trial()
        tag = schematic()
        self.add(left, right, tag)
        self.at("researchers showed three", lead=0.52)
        self.play(FadeIn(sample, shift=DOWN * 0.24), run_time=0.96)

        key = keypress()
        match = response_tile(left)
        self.at("which bottom square", lead=0.25)
        self.add(match)
        self.play(FadeIn(key), approach_sample(match, sample), run_time=1.05)
        self.play(key.animate.set_fill(opacity=1), FadeOut(match), run_time=0.62)

        light = word_tile("light blue", -CHOICE_X, -3.28, size=28)
        dark = word_tile("dark blue", CHOICE_X, -3.28, size=28)
        self.at("The two choices", lead=0.32)
        self.play(FadeOut(key), FadeIn(light), FadeIn(dark), run_time=0.76)
        within = word_tile("light blue", CHOICE_X, -3.28, size=28)
        self.at("or share one", lead=0.25)
        self.play(
            right.animate.set_fill(OTHER_LIGHT), swap(dark, within, run_time=1.05),
            run_time=1.05,
        )

        self.at("With no extra task", lead=0.25)
        self.play(FadeOut(light), FadeOut(within), run_time=0.56)
        self.at("Russian speakers matched", lead=0.33)
        self.play(right.animate.set_fill(DARK_BLUE), run_time=1.05)
        self.at("faster when the names", lead=0.18)
        self.play(FadeIn(heading("Across categories: faster", size=42), shift=UP * 0.16), run_time=1.15)
        self.finish()


class S02PredictTimer(SpokenScene):
    def construct(self):
        left, right, sample = trial()
        tag = schematic()
        finding = heading("Across categories: faster", size=42)
        rim, interval, key = timer_rim(), timer_interval(), keypress()
        self.add(left, right, sample, tag, finding)
        self.at("A match takes", lead=0)
        self.play(FadeOut(finding), Create(rim), run_time=1.22)

        self.at("You see the squares", lead=0.27)
        response = response_tile(left).scale(0.40).move_to(sample.get_bottom() + DOWN * 0.64)
        self.play(
            Create(interval, rate_func=linear),
            Succession(
                sample.animate(run_time=0.82).set_stroke(opacity=1, width=27),
                AnimationGroup(FadeIn(response), FadeIn(key), run_time=1.66),
                AnimationGroup(key.animate.set_fill(opacity=1), FadeOut(response), run_time=0.79),
            ),
            run_time=3.27,
        )

        self.at("The researchers time", lead=0.24)
        self.play(interval.animate.set_stroke(width=46), run_time=1.35)
        self.at("If a match is", lead=0.28)
        self.play(FadeOut(interval), FadeOut(key), run_time=0.91)
        self.at("can that timer", lead=0.33)
        self.play(FadeIn(predict_question(), shift=UP * 0.18), run_time=1.12)
        self.at("sped up", lead=-0.80)
        self.play(sample.animate.set_stroke(opacity=0.42, width=1.8), run_time=0.26)
        self.finish()


class S03PredictHold(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*trial(), schematic(), timer_rim(), predict_question())
        self.wait(4.5)


class S04Interference(SpokenScene):
    def construct(self):
        left, right, sample = trial()
        tag = schematic()
        rim, interval, question = timer_rim(), timer_interval(), predict_question()
        self.add(left, right, sample, tag, rim, question)

        self.at("The timer gives", lead=0)
        self.play(FadeOut(question, run_time=0.23), Create(interval, rate_func=linear, run_time=1.79))
        self.at("To test whether words", lead=0.33)
        self.play(FadeOut(rim), FadeOut(interval), run_time=1.14)

        digits = statement("rehearse digits", at_xy(4.66, 0.65), 3.42, color=TEAL, size=32)
        digits.box.stretch(1.43, 1)
        self.at("added a second task", lead=0.68)
        self.play(FadeIn(digits, shift=RIGHT * 0.55), run_time=1.68)
        self.at("kept digits in mind", lead=0.22)
        self.play(digits.box.animate.set_fill(opacity=0.68), run_time=1.12)

        grid = memory_grid()
        self.at("remembered a grid", lead=0.35)
        self.play(swap(digits, grid, run_time=1.16))
        self.at("Comparing the tasks", lead=0.15)
        self.play(swap(grid, digits, run_time=1.15))
        self.at("speed difference specifically", lead=0.18)
        self.play(swap(digits, grid, run_time=1.08))
        self.finish()


class S05ScopeOfLabels(SpokenScene):
    def construct(self):
        left, right, sample = trial()
        tag = schematic()
        grid = memory_grid()
        self.add(left, right, sample, tag, grid)

        strip = shade_strip()
        later = heading("Later test", size=37, y=3.37)
        earlier = statement("Across categories: faster", at_xy(0, -2.30), 6.35, size=36)
        result = statement("No reliable speed boost", at_xy(0, -2.30), 6.35, color=TEAL, size=38)
        contested = statement("Contested", at_xy(0, 2.30), 3.80, size=40)

        self.at("One later test", lead=0)
        self.play(
            FadeOut(grid), FadeOut(sample), FadeIn(later),
            Transform(left, strip[3]), Transform(right, strip[0]),
            run_time=0.83,
        )
        self.play(FadeIn(VGroup(strip[1], strip[2], strip[4])), FadeIn(earlier), run_time=0.40)
        self.at("no reliable speed boost", lead=0.15)
        self.play(swap(earlier, result, run_time=1.15))
        self.at("the effect remains contested", lead=0.21)
        self.play(FadeIn(contested), run_time=1.20)

        tick = Line(at_xy(-1.04, 1.85), at_xy(-1.04, 2.35), color=TEXT, stroke_width=8)
        self.at("The boundary also", lead=0.34)
        self.play(FadeOut(later), FadeOut(contested), FadeOut(result), run_time=0.50)
        self.play(GrowFromCenter(tick), run_time=0.40)
        self.at("shifted with which shades", lead=0.26)
        self.play(
            tick.animate.shift(RIGHT * 2.08),
            strip[1].animate.set_fill(DARK_BLUE),
            strip[2].animate.set_fill(LIGHT_BLUE),
            run_time=2.38,
        )

        self.at("English speakers could", lead=0.53)
        left_slot, right_slot, sample = trial()
        self.play(
            FadeOut(VGroup(strip[1], strip[2], strip[4], tick)),
            Transform(left, left_slot), Transform(right, right_slot),
            FadeIn(sample), run_time=1.22,
        )
        match = response_tile(left)
        self.at("match the shades accurately", lead=0.35)
        self.add(match)
        self.play(approach_sample(match, sample), run_time=0.79)
        self.play(
            match.animate.scale(1.0 / 0.40).move_to(sample),
            sample.animate.set_stroke(opacity=0.94), run_time=0.76,
        )
        self.remove(match)
        sample.set_stroke(opacity=0.42)
        blue = word_tile("blue", 0, -3.27, size=34)
        self.at("with one basic word", lead=0.08)
        self.play(FadeIn(blue, shift=UP * 0.20), run_time=1.10)

        finding = heading("Words may nudge judgments", size=38)
        self.at("Word categories may", lead=0.34)
        self.play(FadeIn(finding, shift=UP * 0.20), run_time=1.28)
        self.at("called linguistic relativity", lead=0.46)
        self.play(swap(finding, heading("Linguistic relativity", color=TEAL, size=41), run_time=1.28))
        self.finish()


# A diagram of the lateral view, anterior at left. The paths are schematic
# connections, with no axes, magnitudes or implied limits of anatomical regions.
ORIGIN = (1.63, -0.44)
MOUTH_AT = at_xy(-3.36, 0.72)
OTHER_SIDE = at_xy(-0.24, 0.51)


def outline(start, segments, color, width, fill_opacity=0, fill_color=None):
    path = VMobject()
    path.start_new_path(at_xy(*start))
    for a, b, end in segments:
        path.add_cubic_bezier_curve_to(at_xy(*a), at_xy(*b), at_xy(*end))
    path.set_stroke(color, width=width)
    path.set_fill(fill_color or color, opacity=fill_opacity)
    return path


def hemisphere():
    profile = outline(
        (4.01, -0.73),
        [
            ((4.63, -0.31), (4.61, 0.66), (4.13, 1.17)),
            ((3.84, 1.70), (3.49, 1.85), (3.04, 1.98)),
            ((2.48, 2.62), (1.74, 2.78), (1.11, 2.64)),
            ((0.42, 3.08), (-0.63, 2.97), (-1.26, 2.65)),
            ((-2.06, 2.77), (-2.76, 2.43), (-3.27, 2.03)),
            ((-4.17, 1.91), (-4.76, 1.10), (-4.81, 0.41)),
            ((-5.00, -0.46), (-4.50, -1.31), (-3.80, -1.41)),
            ((-3.58, -1.97), (-2.89, -2.26), (-2.31, -2.12)),
            ((-1.54, -2.57), (-0.70, -2.55), (0.09, -2.36)),
            ((0.66, -2.55), (1.62, -2.55), (2.11, -2.19)),
            ((2.81, -2.19), (3.64, -1.70), (4.01, -0.73)),
        ],
        GREY, 3.6, 1, BRAIN_FILL,
    )
    folds = VGroup(
        outline((-4.30, 0.06), [((-3.79, -0.27), (-3.34, -0.41), (-2.82, -0.30)),
                               ((-2.03, -0.14), (-1.44, -0.34), (-0.86, -0.54))],
                BRAIN_FOLD, 2.2),
        outline((-1.37, 2.58), [((-1.40, 2.26), (-0.97, 2.03), (-1.23, 1.73)),
                                ((-1.44, 1.29), (-1.44, 0.93), (-1.20, 0.66))],
                BRAIN_FOLD, 2.2),
        outline((2.20, 2.21), [((2.09, 1.86), (2.77, 1.56), (2.95, 1.37)),
                              ((3.19, 1.12), (3.32, 0.89), (3.43, 0.53))],
                BRAIN_FOLD, 2.2),
    )
    return VGroup(profile, folds).set_z_index(-2)


def incoming():
    return Dot(at_xy(*ORIGIN), radius=0.15, color=TEAL, stroke_color=BG, stroke_width=3).set_z_index(2)


def ventral_path():
    return outline(
        ORIGIN,
        [((1.09, -0.94), (0.73, -1.14), (0.20, -1.25)),
         ((-0.58, -1.49), (-1.65, -1.42), (-2.54, -1.43))],
        GOLD, 15,
    )


def dorsal_path():
    return outline(
        ORIGIN,
        [((1.38, 0.53), (0.80, 1.59), (-0.21, 1.71)),
         ((-1.05, 1.85), (-2.22, 1.35), (-2.78, 0.79))],
        CORAL, 16,
    )


def first_branches():
    branches = VGroup()
    for path in (ventral_path(), dorsal_path()):
        branches.add(path.copy().pointwise_become_partial(path, 0, 0.28).set_stroke(GREY, width=3.7))
    return branches


def mouth(opening=0.18):
    lips = outline(
        (-0.52, 0), [((-0.26, opening), (0.21, opening), (0.52, 0)),
                     ((0.23, -opening), (-0.27, -opening), (-0.52, 0))],
        CORAL, 5.2, fill_opacity=0.42,
    )
    return lips.move_to(MOUTH_AT)


def route_token(color=TEAL):
    return RoundedRectangle(
        corner_radius=0.10, width=0.73, height=0.44, stroke_color=BG,
        stroke_width=2.8, fill_color=color, fill_opacity=1,
    ).set_z_index(2)


def left_view():
    return statement("Left hemisphere", at_xy(2.60, 3.24), 3.56, size=33)


def ventral_label():
    return caption("Ventral stream", size=36, color=GOLD).move_to(at_xy(-2.72, -3.11))


def dorsal_label():
    return statement("Dorsal stream", at_xy(-3.00, 3.34), 3.65, color=CORAL, size=35)


def sound_label(brain):
    # Outside the brain so the input and both routes stay unobstructed.
    return place_label(T("Speech sounds", 32, TEAL), brain, dirs=(UP,), buff=0.23).set_x(2.18)


def far_side(brain, ventral):
    projected = ventral.copy().pointwise_become_partial(ventral, 0, 0.93)
    return brain[0].copy().shift(OTHER_SIDE), projected.shift(OTHER_SIDE)


def bilateral_label():
    return heading("Largely bilateral", GOLD, size=37, x=-3.82, y=3.49)


def aphasia_label():
    return statement("Aphasia", at_xy(0, 3.43), 3.55, size=40)


def cortical_area(center, width, height, color, opacity):
    return Ellipse(
        width=width, height=height, stroke_width=0,
        fill_color=color, fill_opacity=opacity,
    ).move_to(center).set_z_index(-1)


class S06BridgeToBrain(SpokenScene):
    def construct(self):
        left, right, sample = trial()
        tag = schematic()
        blue = word_tile("blue", 0, -3.27, size=34)
        idea = heading("Linguistic relativity", color=TEAL, size=41)
        self.add(left, right, sample, tag, blue, idea)

        self.at("Words may aid", lead=0)
        self.play(FadeOut(idea), FadeOut(left, shift=LEFT * 0.75), FadeOut(right, shift=RIGHT * 0.75), run_time=1.30)
        brain = hemisphere()
        brain[0].set_stroke(opacity=0)
        self.at("interacting brain pathways", lead=0.40)
        self.play(
            FadeIn(brain[0], shift=UP * 0.35), FadeOut(sample, shift=UP * 0.48), FadeOut(blue), run_time=1.34,
        )
        self.play(brain[0].animate.set_stroke(opacity=1), FadeIn(brain[1]), run_time=1.18)
        self.at("and understand those", lead=0.20)
        self.play(FadeIn(incoming()), run_time=0.78)

        self.at("Brain injury can reveal", lead=0.26)
        injury = affected_region().scale(0.80).shift(at_xy(-1.03, 0.10))
        injury.set_fill(TEXT, opacity=0.34).set_stroke(opacity=0.55)
        self.play(FadeIn(injury), run_time=1.32)

        branches = first_branches()
        self.at("Difficulty producing or", lead=0.34)
        self.play(FadeOut(injury, run_time=0.60), Create(branches[0], run_time=1.45))
        self.play(Create(branches[1]), run_time=1.60)
        self.at("is called aphasia", lead=0.33)
        self.play(FadeIn(aphasia_label()), run_time=1.03)
        self.finish()


class S07MeaningRoute(SpokenScene):
    def construct(self):
        brain, sound, branches = hemisphere(), incoming(), first_branches()
        tag = schematic()
        name = aphasia_label()
        self.add(brain, sound, branches, tag, name)

        self.at("start where the back", lead=0.44)
        posterior = sound_label(brain)
        auditory_area = cortical_area(at_xy(*ORIGIN), 2.36, 1.73, TEAL, 0.26)
        self.play(swap(name, posterior, run_time=1.16), FadeIn(auditory_area), run_time=1.16)
        self.at("recognizes speech sounds", lead=0.25)
        self.play(auditory_area.animate.set_fill(opacity=0.50), run_time=1.40)

        ventral = ventral_path()
        self.at("The lower", lead=0.55)
        self.play(
            FadeOut(posterior), FadeOut(auditory_area), FadeOut(branches[0]), Create(ventral), run_time=1.55,
        )
        token = route_token().move_to(ventral.get_start())
        meaning = boxed_label("Meaning", GOLD, size=31, box=(2.30, 0.64), pad=0.14, fill_opacity=0.32)
        meaning.move_to(at_xy(-2.66, -0.86))
        self.play(MoveAlongPath(token, ventral), run_time=1.18, rate_func=linear)
        self.play(FadeOut(token), FadeIn(meaning), run_time=0.85)

        label = ventral_label()
        self.at("called the ventral", lead=0.42)
        self.play(FadeIn(label, shift=UP * 0.15), run_time=1.01)
        self.at("It draws on both", lead=0.38)
        far_brain, far_ventral = far_side(brain, ventral)
        self.add(far_brain)
        self.bring_to_back(far_brain)
        far_brain.shift(-OTHER_SIDE)
        self.play(far_brain.animate.shift(OTHER_SIDE), FadeOut(meaning), run_time=1.30)
        self.play(Create(far_ventral), run_time=1.31)
        self.at("described as largely", lead=0.28)
        self.play(FadeIn(bilateral_label()), run_time=1.12)
        self.finish()


class S08SpeechRoute(SpokenScene):
    def construct(self):
        brain, sound, branches = hemisphere(), incoming(), first_branches()
        ventral = ventral_path()
        far_brain, far_ventral = far_side(brain, ventral)
        lower_label, tag = ventral_label(), schematic()
        bilateral = bilateral_label()
        self.add(far_brain, brain, branches[1], ventral, far_ventral, sound, lower_label, tag, bilateral)

        self.at("The upper route", lead=0)
        self.play(
            FadeOut(far_ventral), FadeOut(far_brain, shift=-OTHER_SIDE), FadeOut(bilateral),
            FadeOut(lower_label), ventral.animate.set_stroke(opacity=INACTIVE_VENTRAL_OPACITY),
            run_time=0.83,
        )
        dorsal = dorsal_path()
        self.play(FadeOut(branches[1]), Create(dorsal), run_time=1.56)
        lips = mouth()
        self.play(GrowFromCenter(lips), run_time=0.84)
        self.at("It's called the dorsal", lead=0.16)
        self.play(FadeIn(dorsal_label()), run_time=0.48)

        token = route_token().move_to(dorsal.get_start())
        parietal = heading("Parietal cortex", CORAL, size=33, x=2.60, y=3.24)
        frontal = heading("Frontal cortex", CORAL, size=33, x=2.60, y=3.24)
        parietal_area = cortical_area(at_xy(0.36, 1.45), 2.42, 1.59, CORAL, 0.54)
        frontal_area = cortical_area(at_xy(-2.70, 0.69), 2.60, 1.83, CORAL, 0.54)
        first = dorsal.copy().pointwise_become_partial(dorsal, 0, 0.50)
        second = dorsal.copy().pointwise_become_partial(dorsal, 0.50, 1)
        self.at("curves through parietal", lead=0.32)
        self.play(
            FadeIn(parietal, run_time=1.08),
            FadeIn(parietal_area),
            MoveAlongPath(token, first, rate_func=linear), run_time=1.44,
        )
        self.at("toward frontal regions", lead=0.28)
        self.play(
            swap(parietal, frontal, run_time=1.08),
            FadeOut(parietal_area), FadeIn(frontal_area),
            MoveAlongPath(token, second, rate_func=linear), run_time=1.44,
        )
        self.play(FadeOut(token), Transform(lips, mouth(0.63)), run_time=0.85)

        self.at("This route relies", lead=0.20)
        self.play(FadeOut(frontal), FadeOut(frontal_area), run_time=1.00)
        self.at("the left side", lead=0.10)
        self.play(FadeIn(left_view()), run_time=1.40)
        self.finish()
        # Keep the original scene boundary when the draft is muxed with narration.
        self.wait(1 / config.frame_rate)


class S09Specialization(SpokenScene):
    def construct(self):
        brain, sound = hemisphere(), incoming()
        dorsal, ventral = dorsal_path(), ventral_path()
        ventral.set_stroke(opacity=INACTIVE_VENTRAL_OPACITY)
        lips = mouth(0.63)
        label, hemi, tag = dorsal_label(), left_view(), schematic()
        self.add(brain, ventral, dorsal, sound, lips, label, hemi, tag)

        self.at("Greater reliance on", lead=0)
        output = route_token(CORAL).move_to(MOUTH_AT)
        self.play(FadeOut(label), FadeIn(output), run_time=0.68)
        self.play(output.animate.shift(LEFT * 1.20), Transform(lips, mouth()), run_time=1.5)
        self.play(FadeOut(output), run_time=0.62)
        term = statement("Lateralization", at_xy(-3.00, 3.34), 3.65, color=CORAL, size=36)
        self.at("called lateralization", lead=0.54)
        self.play(FadeIn(term), run_time=1.17)

        self.at("Most people rely", lead=0.30)
        articulation_area = cortical_area(at_xy(-2.84, 0.71), 2.54, 1.70, CORAL, 0.51)
        self.play(FadeOut(term), dorsal.animate.set_stroke(width=23), run_time=1.02)
        self.at("for speech including", lead=0.55)
        token = route_token().move_to(dorsal.get_start())
        self.play(FadeIn(articulation_area, run_time=0.88), MoveAlongPath(token, dorsal, rate_func=linear, run_time=2.56))
        self.play(FadeOut(token), Transform(lips, mouth(0.63)), run_time=0.75)

        self.at("Handedness shifts the odds", lead=0.31)
        self.play(
            dorsal.animate.set_stroke(width=16), Transform(lips, mouth()),
            FadeOut(articulation_area), run_time=1.48,
        )
        self.at("Meanwhile the lower", lead=0.10)
        self.play(
            FadeOut(hemi), FadeIn(ventral_label()),
            ventral.animate.set_stroke(opacity=1), run_time=0.50,
        )
        far_brain, far_ventral = far_side(brain, ventral)
        far_brain.shift(-OTHER_SIDE)
        self.add(far_brain)
        self.bring_to_back(far_brain)
        self.play(far_brain.animate.shift(OTHER_SIDE), run_time=0.88)
        self.play(Create(far_ventral), run_time=0.82)
        meaning_signal = route_token(GOLD).move_to(far_ventral.get_start())
        speech_signal = route_token(CORAL).move_to(dorsal.get_start())
        self.play(
            MoveAlongPath(meaning_signal, far_ventral, rate_func=linear),
            MoveAlongPath(speech_signal, dorsal, rate_func=linear), run_time=1.54,
        )
        self.play(FadeOut(meaning_signal), FadeOut(speech_signal), Transform(lips, mouth(0.32)), run_time=0.56)
        self.finish()


def affected_region():
    return outline(
        (-2.54, 0.98),
        [((-2.09, 1.72), (-1.23, 2.07), (-0.56, 1.90)),
         ((0.23, 1.80), (1.18, 1.41), (1.17, 0.60)),
         ((1.54, -0.02), (0.80, -0.52), (0.79, -1.26)),
         ((0.60, -1.97), (-0.36, -2.19), (-1.25, -1.78)),
         ((-1.96, -1.61), (-2.53, -0.91), (-2.46, -0.50)),
         ((-2.36, 0.02), (-2.76, 0.51), (-2.54, 0.98))],
        TEXT, 2.7, fill_opacity=0.29,
    ).set_z_index(-1)


class S10Return(SpokenScene):
    def construct(self):
        brain, sound = hemisphere(), incoming()
        dorsal, ventral = dorsal_path(), ventral_path()
        far_brain, far_ventral = far_side(brain, ventral)
        lips, tag = mouth(0.32), schematic()
        self.add(far_brain, brain, ventral, far_ventral, dorsal, sound, lips, tag)

        labels = VGroup(*(
            statement(word, at_xy(x, -3.02), 2.30, size=31)
            for word, x in (("speak", -2.60), ("understand", 0), ("repeat", 2.60))
        ))
        rail_y = labels.get_bottom()[1] - 0.16
        rail = Line(at_xy(-3.82, rail_y), at_xy(3.82, rail_y), color=TEXT, stroke_width=2.4)
        self.at("Clinicians check", lead=0)
        self.play(
            FadeOut(far_brain, shift=-OTHER_SIDE), FadeOut(far_ventral),
            FadeIn(labels[0]), Create(rail), run_time=1.10,
        )
        self.at("speaking understanding", lead=0)
        self.play(FadeIn(labels[1]), run_time=1.13)
        self.at("and repetition separately", lead=0.23)
        self.play(FadeIn(labels[2]), run_time=1.02)
        self.at("Extensive damage", lead=0.54)
        self.play(FadeOut(labels), FadeOut(rail), run_time=0.64)
        region = affected_region()
        self.play(FadeIn(left_view()), FadeIn(region), run_time=1.58)

        self.at("severely impair both", lead=0.27)
        self.play(
            dorsal.animate.set_stroke(opacity=0.40),
            ventral.animate.set_stroke(opacity=0.40),
            Transform(lips, mouth(0.11)), run_time=1.93,
        )
        self.at("called global aphasia", lead=0.42)
        diagnosis = statement("Global aphasia", at_xy(-2.99, 3.27), 4.23, size=38)
        self.play(FadeIn(diagnosis), run_time=1.25)

        self.at("depend on which stretches", lead=0.41)
        signals = []
        for path, color in ((dorsal, CORAL), (ventral, GOLD)):
            partial = path.copy().pointwise_become_partial(path, 0, 0.39)
            marker = route_token(color).move_to(path.get_start())
            signals.append((marker, partial))
        self.play(
            *(MoveAlongPath(marker, partial, rate_func=linear) for marker, partial in signals),
            run_time=1.70,
        )
        self.play(FadeOut(region), *(FadeOut(marker) for marker, _ in signals), run_time=1.05)
        self.finish()


class S11End(EndCard):
    LINE = "Words may nudge judgments,\nwhile brain pathways support understanding and speech."
