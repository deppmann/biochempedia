"""Chapter 2 of When the Brain Fills in the Blanks.

Colour map: BLUE (cyan) for original speech and auditory signals, RED (coral)
for the noise and conflicting lip cues, GREY for anatomy and apparatus, TEXT
for perceived words and listener reports, GOLD for context and attention.
The waveforms are computed schematics; the bars and endpoints use lesson data.
"""

from bp_parts import *
from bp_style import EndCard
from pathlib import Path
from runpy import run_path
from types import SimpleNamespace


CYAN, CORAL = BLUE, RED
PAPER, INK = "#F8F9F6", "#10151C"
SLATE, NERVE = "#333D4C", "#AEB9C9"
WAVE_FIELD = "#233C47"
REPORT_FIELD, CUT_FIELD = "#343744", "#54373E"
GAP_LEFT, GAP_RIGHT = 0.30, 0.46
CHOICES = ("ba-ba", "ga-ga", "third sound")
QUESTION = "What did they report?"


def p(x, y):
    return np.array((x, y, 0.0))


def panel(width, height, center, edge=GREY, surface=SLATE):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.19,
        stroke_color=edge, stroke_width=2.4,
        fill_color=surface, fill_opacity=1,
    ).move_to(center)


def schematic():
    return scope_tag(size=28, color=TEXT)


def closed_curve(points, edge, fill, width=3):
    curve = VMobject(stroke_color=edge, stroke_width=width, fill_color=fill, fill_opacity=1)
    curve.set_points_smoothly([p(*xy) for xy in [*points, points[0]]])
    return curve


def contour(points, color=GREY, width=3):
    curve = VMobject(stroke_color=color, stroke_width=width)
    curve.set_points_smoothly([p(*xy) for xy in points])
    return curve


def brain(center, width):
    """One neutral silhouette, with no localization of the perceptual effect."""
    lobes = [
        Ellipse(width=w, height=h).move_to(p(x, y))
        for x, y, w, h in ((-0.52, 0.04, 2.02, 1.68), (0.34, 0.18, 1.93, 1.82),
                           (0.87, -0.16, 1.32, 1.23), (-0.25, -0.46, 1.46, 0.93))
    ]
    return Union(*lobes, stroke_color=GREY, stroke_width=4,
                 fill_color=SLATE, fill_opacity=1).set_width(width).move_to(center)


def eye(center, width):
    """Compact eye icon on the lip track."""
    rim = closed_curve([(-1.0, 0), (-0.50, 0.43), (0, 0.55), (0.50, 0.43), (1.0, 0),
                        (0.50, -0.43), (0, -0.55), (-0.50, -0.43)], GREY, SLATE, 4.5)
    iris = Circle(radius=0.37, stroke_color=GREY, stroke_width=5, fill_color=GREY, fill_opacity=0.4)
    pupil = Dot(radius=0.15, color=TEXT)
    return VGroup(rim, iris, pupil).set_width(width).move_to(center)


def ear(center, height):
    outline = closed_curve(
        [(-0.48, -0.09), (-0.59, 0.39), (-0.43, 0.78), (-0.02, 0.91), (0.39, 0.75),
         (0.53, 0.43), (0.42, 0.03), (0.18, -0.34), (0.02, -0.69), (-0.25, -0.78),
         (-0.42, -0.57), (-0.30, -0.34)],
        GREY, SLATE, 4.5,
    )
    fold = contour([(-0.29, 0.32), (-0.18, 0.61), (0.10, 0.61), (0.29, 0.40),
                    (0.19, 0.14), (-0.08, -0.03), (0.03, -0.19), (-0.13, -0.40)], GREY, 4.5)
    return VGroup(outline, fold).set_height(height).move_to(center)


def card_callback():
    """Use Chapter 1's original card and cross-section for the visual callback."""
    chapter_one = run_path(str(Path(__file__).resolve().parents[1] / "scenes.py"))
    card_x = chapter_one["CARD_NEAR"]
    card = chapter_one["stimulus_card"](card_x)
    sight = chapter_one["eye_picture"]()
    rays = chapter_one["eye_rays"](card_x, include_cross=True)
    view = chapter_one["perceived_view"]("cross", tall=True)
    return card, sight, rays, view


def courier(start, end, color):
    """A cue reaches its receptor or the edge of the brain on a fixed path."""
    return Arrow(start, end, buff=0, color=color, stroke_width=4.5,
                 max_tip_length_to_length_ratio=0.26)


def emphasize(shape, color, run_time=1.5, width=12):
    return ShowPassingFlash(shape.copy().set_stroke(color, width=width), time_width=0.72,
                            run_time=run_time)


def speech(t):
    # A voiced signal with a changing envelope; no measured audio is claimed.
    envelope = 0.28 + 0.49 * np.sin(3.7 * PI * t + 0.32) ** 2
    return envelope * (0.78 * np.sin(32 * PI * t) + 0.22 * np.sin(62 * PI * t + 0.4))


def cough(t):
    fraction = (t - GAP_LEFT) / (GAP_RIGHT - GAP_LEFT)
    envelope = np.sin(PI * fraction) ** 0.70
    return envelope * (0.61 * np.sin(20 * PI * fraction) +
                       0.33 * np.sin(31 * PI * fraction + 0.7) +
                       0.19 * np.sin(49 * PI * fraction + 1.1))


def tone(t):
    fraction = (t - GAP_LEFT) / (GAP_RIGHT - GAP_LEFT)
    return 0.74 * np.sin(10 * PI * fraction)


def wave_plot(x0, x1, y, amplitude):
    return Plot((x0, x1, y - amplitude, y + amplitude), (0, 1), (-1.2, 1.2))


def speech_track(x=-3.20, y=0.14, width=6.26, height=4.82, separated=False):
    """Fixed landmarks on the recorded track, including the original /s/ slot."""
    frame = panel(width, height, p(x, y), edge=CYAN, surface=WAVE_FIELD)
    x0, x1 = x - width / 2 + 0.34, x + width / 2 - 0.34
    original_y = y - height * 0.14 if separated else y
    signal_h = height * (0.24 if separated else 0.46)
    plot = wave_plot(x0, x1, original_y, signal_h)
    noise_y = y + height * 0.12 if separated else y
    noise = wave_plot(x0, x1, noise_y, signal_h)
    a, b = plot.pt(GAP_LEFT, 0)[0], plot.pt(GAP_RIGHT, 0)[0]
    window = Rectangle(width=b - a, height=height - 0.59, stroke_width=0,
                       fill_color=CUT_FIELD, fill_opacity=1).move_to(p((a + b) / 2, y))
    edges = VGroup(*[
        Line(p(k, y - height / 2 + 0.29), p(k, y + height / 2 - 0.29),
             color=CORAL, stroke_width=2.5) for k in (a, b)
    ])
    before = plot.curve(speech, 0, GAP_LEFT - 0.020, color=CYAN, width=5, n=134)
    original = plot.curve(speech, GAP_LEFT - 0.020, GAP_RIGHT + 0.020, color=CYAN, width=5, n=108)
    after = plot.curve(speech, GAP_RIGHT + 0.020, 1, color=CYAN, width=5, n=225)
    return SimpleNamespace(
        frame=frame, slot=VGroup(window, edges), slot_edge=edges,
        before=before, original=original, after=after,
        cough=noise.curve(cough, GAP_LEFT, GAP_RIGHT, color=CORAL, width=4, n=138),
        tone=plot.curve(tone, GAP_LEFT, GAP_RIGHT, color=CORAL, width=5, n=112),
    )


def track_picture(track, insert=None, cut=True):
    middle = (track.original,) if not cut else (track.slot,)
    if insert is not None:
        middle = (*middle, insert)
    return VGroup(track.frame, *middle, track.before, track.after)


def hook_world(insert=False, with_ear=False):
    track = speech_track()
    wave = track_picture(track, track.cough if insert else None)
    head = brain(p(4.09, 1.22), 3.45)
    out = panel(4.65, 1.96, p(3.62, -1.38), edge=NERVE, surface=PAPER)
    mark = T("?", 69, INK, weight=BOLD).move_to(out)
    organ = ear(p(1.03, 1.23), 2.02)
    to_ear = courier(track.frame.get_right() + p(0.08, 0.55),
                     organ.get_left() + p(-0.05, -0.22), CYAN)
    to_brain = courier(organ.get_right() + p(0.12, 0.04),
                       head.get_left() + p(-0.08, 0.04), CYAN)
    return SimpleNamespace(track=track, wave=wave, head=head, out=out, mark=mark, ear=organ,
                           to_ear=to_ear, to_brain=to_brain,
                           organ_picture=(organ, to_ear, to_brain) if with_ear else ())


def word_report():
    frame = panel(5.75, 4.82, p(3.45, 0.14), edge=NERVE, surface=PAPER)
    heading = T("Listener report", 32, INK).move_to(p(3.45, 1.55))
    tile = panel(4.82, 1.14, p(3.45, 0.10), edge=SLATE, surface=BG)
    pieces = VGroup(T("legi", 52, TEXT), T("s", 52, INK), T("latures", 52, TEXT))
    pieces.arrange(RIGHT, buff=0.08, aligned_edge=DOWN).move_to(p(3.45, 0.12))
    # Align the pieces on their shared lowercase baseline; the g has a descender.
    pieces[0].shift(DOWN * 0.10)
    missing = Line(pieces[1].get_left() + DOWN * 0.33,
                   pieces[1].get_right() + DOWN * 0.33, color=GOLD, stroke_width=5)
    highlight = RoundedRectangle(width=pieces[1].width + 0.12, height=0.60,
                                 corner_radius=0.10, stroke_width=0,
                                 fill_color=GOLD, fill_opacity=1).move_to(pieces[1])
    return SimpleNamespace(frame=frame, heading=heading, tile=tile, word=pieces,
                           missing=missing, highlight=highlight)


def lip_shape(center, variant=0, width=0.77):
    height = (0.25, 0.51, 0.37)[variant]
    rim = closed_curve([(-0.50, 0), (-0.26, height * 0.39), (0, height * 0.48),
                        (0.28, height * 0.37), (0.50, 0), (0.23, -height * 0.46),
                        (0, -height * 0.50), (-0.24, -height * 0.39)],
                       CORAL, CUT_FIELD, width=4)
    return rim.set_width(width).move_to(center)


def speaker(center, height, variant=0, facing=1):
    brow = closed_curve(
        [(-0.76, -1.08), (-0.75, -0.56), (-0.94, -0.21), (-0.97, 0.34), (-0.75, 0.80),
         (-0.34, 1.03), (0.15, 0.99), (0.48, 0.71), (0.58, 0.34),
         (0.78, 0.08), (0.61, -0.07), (0.60, -0.48), (0.34, -0.73), (0.10, -0.76),
         (0.17, -1.12), (-0.24, -1.24)],
        GREY, SLATE, 4,
    )
    hair = contour([(-0.87, 0.33), (-0.68, 0.55), (-0.35, 0.59), (-0.13, 0.83),
                    (0.22, 0.92)], GREY, 4.5)
    pupil = Dot(p(0.37, 0.37), radius=0.065, color=TEXT)
    lips = lip_shape(p(0.44, -0.29), variant, width=0.33)
    head = VGroup(brow, hair, pupil, lips).set_height(height)
    if facing < 0:
        head.flip(UP)
    head.move_to(center)
    head.lips = lips
    return head


def video_frame(center=p(-3.17, 0.13), variant=0, facing=1):
    frame = panel(5.92, 4.82, center, edge=GREY, surface=REPORT_FIELD)
    picture = panel(5.31, 3.68, center + UP * 0.27, edge=GREY, surface=WAVE_FIELD)
    head = speaker(center + UP * 0.31, 3.16, variant, facing)
    control = Line(center + p(-2.17, -1.91), center + p(2.17, -1.91),
                   color=GREY, stroke_width=3)
    playhead = Dot(control.get_start(), radius=0.075, color=TEXT)
    return SimpleNamespace(frame=frame, picture=picture, head=head, control=control,
                           playhead=playhead, group=VGroup(frame, picture, head, control, playhead))


def input_world():
    """The fixed visual and auditory routes used through the McGurk sequence."""
    face_frame = panel(2.35, 1.95, p(-5.10, 1.34), edge=CORAL, surface=REPORT_FIELD)
    face = speaker(p(-5.10, 1.35), 1.70)
    sound_frame = panel(2.35, 1.95, p(-5.10, -1.39), edge=CYAN, surface=WAVE_FIELD)
    plot = wave_plot(-6.06, -4.14, -1.39, 0.92)

    def repeated_syllables(t):
        return (0.26 + 0.67 * np.sin(TAU * t) ** 2) * np.sin(24 * PI * t)

    sound = plot.curve(repeated_syllables, color=CYAN, width=4)
    sight = eye(p(-2.70, 1.34), 1.31)
    hearing = ear(p(-2.70, -1.39), 1.48)
    head = brain(p(-0.27, 0.02), 2.71)
    visual_in = courier(p(-3.83, 1.34), p(-3.43, 1.34), CORAL)
    audio_in = courier(p(-3.83, -1.39), p(-3.19, -1.39), CYAN)
    visual_out = courier(p(-1.93, 1.28), p(-1.39, 0.52), CORAL)
    audio_out = courier(p(-2.18, -1.38), p(-1.34, -0.48), CYAN)
    lip_label = T("lips: ga-ga", 31, CORAL).move_to(p(-5.10, 2.83))
    audio_label = T("audio: ba-ba", 31, CYAN).move_to(p(-5.10, -2.89))
    return SimpleNamespace(
        face_frame=face_frame, face=face, sound_frame=sound_frame, sound=sound, eye=sight,
        ear=hearing, brain=head, visual_in=visual_in, audio_in=audio_in, visual_out=visual_out,
        audio_out=audio_out, lip_label=lip_label, audio_label=audio_label,
        visual=VGroup(face_frame, face, visual_in, sight, visual_out, lip_label),
        auditory=VGroup(sound_frame, sound, audio_in, hearing, audio_out, audio_label),
    )


def prediction():
    inputs = input_world()
    frame = panel(5.14, 4.65, p(3.81, 0.02), edge=NERVE, surface=PAPER)
    q = question_card(QUESTION, y=1.06, color=INK, size=36, max_w=4.61)
    q.question.set_x(3.81)
    q.chips = VGroup(*[boxed_label(choice, TEXT, 28, pad=0.12) for choice in CHOICES])
    for option in q.chips:
        option.box.set_stroke(SLATE).set_fill(SLATE, opacity=1).stretch_to_fit_height(1.02)
    q.chips.arrange(RIGHT, buff=0.12).move_to(p(3.81, -0.36))
    q.add(q.chips)
    return inputs, frame, q


def underline(item, color=GOLD, buff=0.14):
    return Line(item.get_corner(DL) + DOWN * buff, item.get_corner(DR) + DOWN * buff,
                color=color, stroke_width=5)


def cohort():
    label = counter("{:.0f} students", ValueTracker(20), p(3.45, 1.47), size=40,
                    mono=False).clear_updaters()
    dots = VGroup(*[
        Dot(p(3.45 + (col - 2) * 0.61, 0.43 - row * 0.54), radius=0.115, color=TEXT)
        for row in range(4) for col in range(5)
    ])
    return label, dots


class S00LinkAndHook(SpokenScene):
    def construct(self):
        world = hook_world()
        self.add(world.wave, world.head, world.out, schematic())
        self.at("your brain")
        self.play(FadeIn(world.mark), run_time=1.15)
        self.at("can a cough")
        self.play(Create(world.track.cough), run_time=1.42)
        self.at("clues around the gap")
        card, sight, light, view = card_callback()
        self.play(FadeOut(world.track.cough), FadeOut(world.wave), FadeOut(world.head),
                  FadeOut(world.out), FadeOut(world.mark), run_time=0.43)
        self.play(FadeIn(card), FadeIn(sight), run_time=0.67)
        self.at("the card look whole")
        self.play(Create(light), run_time=0.76)
        self.play(FadeIn(view), run_time=0.58)
        self.at("listen as noise")
        world = hook_world(insert=True, with_ear=True)
        self.play(FadeOut(card), FadeOut(sight), FadeOut(light), FadeOut(view), run_time=0.38)
        self.play(FadeIn(world.track.frame), FadeIn(world.track.slot), FadeIn(world.head),
                  FadeIn(world.ear), FadeIn(world.out), FadeIn(world.mark), run_time=0.48)
        self.play(Create(world.track.before), Create(world.track.after), run_time=0.76)
        self.at("a speech sound")
        self.play(Create(world.track.cough), GrowArrow(world.to_ear), GrowArrow(world.to_brain),
                  run_time=1.12)
        self.finish()


class S01Title(TitleCard):
    LESSON = "When the Brain Fills in the Blanks"
    TITLE = "Sound, Sight, and Filling In Speech"

    def construct(self):
        world = hook_world(insert=True, with_ear=True)
        title = fit_text(self.TITLE, size=51, min_size=43, max_w=11.85,
                         font=TITLE_FONT, max_lines=1).move_to(p(-0.25, 3.16))
        self.add(world.wave, world.head, world.out, world.mark, *world.organ_picture, schematic())
        self.play(FadeIn(title), run_time=0.30)
        self.play(emphasize(world.track.after, CYAN, 1.50, width=9),
                  emphasize(world.to_ear, CYAN, 1.50, width=7),
                  world.track.cough.animate(rate_func=there_and_back).set_stroke(width=6),
                  run_time=1.50)
        self.finish()


class S02WarrenDesign(SpokenScene):
    def construct(self):
        track = speech_track()
        self.add(track.frame, schematic())
        study = panel(5.75, 4.82, p(3.45, 0.14), edge=GREY)
        year = T("1970", 70, TEXT, weight=BOLD).move_to(p(3.45, 1.06))
        author = T("Richard Warren", 37, TEXT).move_to(p(3.45, -0.34))
        self.at("in 1970")
        self.play(FadeIn(study), Create(track.before), run_time=0.75)
        self.play(Write(year), run_time=1.13)
        self.at("psychologist richard warren")
        self.play(FadeIn(author), run_time=0.73)
        self.at("recorded a sentence")
        self.play(Create(track.original), Create(track.after), run_time=1.68)
        word = T("legislatures", 58, TEXT, t2c={"[4:5]": CYAN}).move_to(p(3.45, 0.43))
        self.at("word legislatures")
        self.play(swap(VGroup(year, author), word, run_time=0.83))
        word_rule = underline(word, CYAN)
        self.play(Create(word_rule), run_time=0.88)
        self.at("he cut out")
        removed = T("legislatures", 58, TEXT, t2c={"[4:5]": CORAL}).move_to(word)
        self.play(FadeOut(track.original), FadeIn(track.slot), swap(word, removed),
                  run_time=1.05)
        duration = boxed_label("0.12 seconds", CORAL, 32, fill_opacity=0.12).move_to(p(3.45, -0.85))
        self.at("just twelve hundredths")
        self.play(FadeIn(duration), run_time=0.58)
        self.play(LaggedStart(*[Create(edge.copy().set_stroke(CORAL, width=5))
                                for edge in track.slot_edge], lag_ratio=0.25), run_time=1.0)
        count, dots = cohort()
        self.at("twenty students")
        self.play(FadeOut(removed), FadeOut(duration), FadeOut(word_rule), run_time=0.36)
        self.play(FadeIn(count), LaggedStart(*map(FadeIn, dots), lag_ratio=0.065), run_time=0.86)
        cough_label = T("cough replaces s", 29, CORAL).move_to(p(3.45, -1.93))
        self.at("loud cough")
        self.play(Create(track.cough), run_time=0.78)
        self.play(FadeIn(cough_label), run_time=0.45)
        self.at("twenty others")
        self.play(FadeOut(track.cough), FadeOut(cough_label), FadeOut(dots), FadeOut(count),
                  run_time=0.34)
        count, dots = cohort()
        tone_label = T("tone replaces s", 29, CORAL).move_to(cough_label)
        self.at("heard a tone")
        self.play(Create(track.tone), FadeIn(count),
                  LaggedStart(*map(FadeIn, dots), lag_ratio=0.065), run_time=0.96)
        self.play(FadeIn(tone_label), run_time=0.42)
        self.at("one steady pitch")
        self.play(emphasize(track.tone, CORAL, 1.04, width=9))
        self.finish()


def result_row(name, count, y):
    group_size = 20
    fraction = count / group_size
    frame = panel(12.52, 1.72, p(0, y))
    label = T(name, 36, CORAL, weight=BOLD).move_to(p(-4.94, y))
    terms = VGroup(M(str(count), 36), M(f"÷ {group_size}", 36), M("× 100", 36))
    terms.arrange(RIGHT, buff=0.25).move_to(p(-1.88, y))
    bar_width = 3.32
    rail = panel(bar_width, 0.62, p(2.68, y), surface=BG)
    fill_width = (bar_width - 0.16) * fraction
    fill = RoundedRectangle(width=fill_width, height=0.46, corner_radius=0.12,
                            stroke_width=0, fill_color=GOLD, fill_opacity=1)
    fill.move_to(rail.get_left() + RIGHT * (0.08 + fill_width / 2))
    result = M(f"{fraction:.0%}", 38, GOLD).move_to(p(5.14, y))
    return SimpleNamespace(frame=frame, label=label, terms=terms, rail=rail, fill=fill,
                           result=result)


class S03WarrenResult(SpokenScene):
    def construct(self):
        formula = panel(12.52, 4.82, p(0, 0.14), edge=TEXT, surface=REPORT_FIELD)
        terms = VGroup(T("(intact reports", 47, INK), T("÷", 47, GOLD),
                       T("group size)", 47, INK), T("× 100", 47, INK))
        terms.arrange(RIGHT, buff=0.44).move_to(p(0, 0.11))
        tiles = [
            panel(term.width + 0.30, 1.18, term.get_center(), edge=shade, surface=shade)
            for term, shade in zip((terms[0], terms[2], terms[3]), (PAPER, PAPER, GOLD))
        ]
        cough = result_row("Cough", 19, 0.28)
        tone_case = result_row("Tone", 20, -1.72)
        self.at("to get the percentage")
        self.add(schematic())
        self.play(FadeIn(formula), run_time=0.44)
        self.at("divide the number")
        self.play(FadeIn(tiles[0], rate_func=linear), FadeIn(terms[0]), run_time=0.42)
        self.at("by the number who listened")
        self.play(FadeIn(tiles[1], rate_func=linear), FadeIn(terms[2]), Write(terms[1]),
                  run_time=0.42)
        self.at("multiply by 100")
        self.play(FadeIn(tiles[2], rate_func=linear), FadeIn(terms[3]), run_time=0.46)
        compact_frame = panel(12.52, 1.52, p(0, 2.20), edge=TEXT, surface=REPORT_FIELD)
        compact_formula = T("(intact reports ÷ group size) × 100", 39, TEXT).move_to(compact_frame)
        self.at("with the cough", lead=0.62)
        self.play(FadeOut(VGroup(*tiles, terms)), run_time=0.27)
        self.play(Transform(formula, compact_frame), run_time=0.37)
        self.play(FadeIn(compact_formula), FadeIn(cough.frame), FadeIn(cough.label),
                  run_time=0.50)
        self.at("19 out of")
        self.play(FadeIn(cough.terms[0]), run_time=0.32)
        self.at("out of 20")
        self.play(Write(cough.terms[1]), run_time=0.60)
        self.at("reported hearing every sound")
        self.play(Write(cough.terms[2]), FadeIn(cough.rail), run_time=1.32)
        self.at("that's 95", lead=0.45)
        self.play(GrowFromEdge(cough.fill, LEFT), FadeIn(cough.result), run_time=0.50)
        self.at("with the tone")
        self.play(FadeIn(tone_case.frame), FadeIn(tone_case.label), run_time=0.74)
        self.at("20 out of 20 reported")
        self.play(FadeIn(tone_case.terms[0]), run_time=0.50)
        self.play(Write(tone_case.terms[1]), run_time=0.49)
        self.at("reported an intact word")
        self.play(Write(tone_case.terms[2]), FadeIn(tone_case.rail), run_time=1.34)
        self.at("that's 100", lead=0.35)
        self.play(GrowFromEdge(tone_case.fill, LEFT), FadeIn(tone_case.result), run_time=0.50)
        self.finish()


class S04RestorationAndIdea(SpokenScene):
    def construct(self):
        track, report = speech_track(), word_report()
        waveform = track_picture(track)
        self.add(waveform, report.frame, report.heading, schematic())
        self.at("knowing the word")
        self.play(FadeIn(report.tile, rate_func=linear), run_time=0.44)
        self.play(Write(report.word[0]), run_time=0.63)
        self.play(Create(report.missing), Write(report.word[2]), run_time=0.99)
        self.at("which sound fits")
        self.play(report.tile.animate(rate_func=there_and_back).set_fill("#5F492F"),
                  emphasize(report.missing, GOLD, 1.14, width=9), run_time=1.14)
        self.at("when noise could have covered")
        self.play(Create(track.cough), run_time=1.84)
        self.at("can fill it in")
        self.play(FadeOut(report.missing), FadeIn(report.highlight), Write(report.word[1]),
                  run_time=0.83)
        name = T("phonemic restoration", 34, INK).move_to(p(3.45, -1.19))
        self.at("phonemic restoration")
        self.play(FadeIn(name), run_time=0.80)
        self.play(emphasize(report.highlight.copy().set_fill(opacity=0), GOLD, 1.48, width=5))
        compare = TwoPanel("Noise replaces sound", "Noise over speech",
                           colors=(CORAL, CORAL), top=2.62, bottom=-2.51,
                           width=12.64, size=35)
        for frame in (compare.left_frame, compare.right_frame):
            frame.set_fill(REPORT_FIELD, opacity=1)
        left = speech_track(x=-3.26, y=0.55, width=5.49, height=1.94, separated=True)
        right = speech_track(x=3.26, y=0.55, width=5.49, height=1.94, separated=True)
        left_wave = track_picture(left)
        right_wave = track_picture(right)
        left_result = boxed_label("Sound heard", INK, 33, box=(3.1, 0.90),
                                  min_size=28).move_to(p(-3.26, -1.36))
        left_result.box.set_stroke(NERVE).set_fill(PAPER, opacity=1)
        right_result = left_result.copy().set_x(3.26)
        self.at("later tests compared")
        self.play(*map(FadeOut, [waveform, track.cough, report.frame, report.heading,
                                report.tile, report.word, report.highlight, name]),
                  run_time=0.42)
        self.play(FadeIn(compare.left_frame), FadeIn(left_wave), run_time=0.57)
        self.at("noise replacing a sound")
        self.play(Create(left.cough), FadeIn(compare.left_head), run_time=0.95)
        self.play(FadeIn(compare.right_frame), FadeIn(right_wave), Create(right.original),
                  run_time=0.76)
        self.at("noise covering one still there")
        self.play(Create(right.cough), FadeIn(compare.right_head), run_time=1.51)
        self.at("listeners could hear")
        self.play(FadeIn(left_result), run_time=0.73)
        self.at("either way")
        self.play(FadeIn(right_result), run_time=0.70)
        self.finish()


class S05GuidingIdeaMcgurk(SpokenScene):
    def construct(self):
        world = input_world()
        report = panel(5.14, 4.65, p(3.81, 0.02), edge=NERVE, surface=PAPER)
        clue = boxed_label("legislatures", INK, 36).move_to(p(3.81, 0.62))
        clue.box.set_fill(GOLD, opacity=1)
        self.add(world.eye, world.ear, world.brain, report, schematic())
        self.at("can use words")
        self.play(FadeIn(clue), run_time=0.69)
        self.at("and faces")
        self.play(FadeIn(world.face_frame), FadeIn(world.face), run_time=0.81)
        self.play(GrowArrow(world.visual_in), GrowArrow(world.visual_out), run_time=1.55)
        self.at("the effect can vary")
        uncertainty = T("?", 104, INK, weight=BOLD).move_to(p(3.81, -0.53))
        self.play(FadeOut(clue), run_time=0.33)
        self.play(FadeIn(uncertainty), run_time=0.49)
        self.at("what faces add")
        original_lips = world.face.lips
        open_lips = lip_shape(original_lips.get_center(), 1, original_lips.width)
        # Bring the video into focus as the experiment turns to what faces add.
        world.face_frame.set_fill("#DE9993", opacity=1)
        self.play(Transform(original_lips, open_lips, rate_func=there_and_back),
                  run_time=1.18)
        self.at("mcgurk and macdonald")
        names = T("McGurk and MacDonald", 32, INK).move_to(p(3.81, 1.30))
        self.play(FadeIn(names), run_time=0.80)
        self.at("mismatched sound and video")
        self.play(FadeIn(world.sound_frame), run_time=0.54)
        self.play(Create(world.sound), run_time=0.98)
        self.at("in 1976")
        year = T("1976", 37, INK).move_to(p(3.81, 0.61))
        self.play(FadeIn(year), run_time=0.65)
        self.at("the audio played")
        self.play(FadeOut(names), FadeOut(year),
                  world.face_frame.animate.set_fill(REPORT_FIELD),
                  GrowArrow(world.audio_in), GrowArrow(world.audio_out),
                  world.sound_frame.animate.set_fill("#315968"), run_time=0.62)
        self.at("baba")
        self.play(FadeIn(world.audio_label), run_time=0.51)
        self.at("the lips shaped gaga")
        self.play(FadeIn(world.lip_label), world.sound_frame.animate.set_fill(WAVE_FIELD),
                  world.face_frame.animate.set_fill(CUT_FIELD), run_time=0.42)
        self.play(Transform(original_lips, open_lips, rate_func=there_and_back),
                  world.face_frame.animate.set_fill(REPORT_FIELD), run_time=0.68)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        world, frame, q = prediction()
        uncertainty = T("?", 104, INK, weight=BOLD).move_to(p(3.81, -0.53))
        self.add(world.visual, world.auditory, world.brain, frame, uncertainty, schematic())
        self.at("one sound reaches your ears")
        self.play(world.sound_frame.animate.set_fill("#315968", opacity=1), run_time=0.36)
        self.play(emphasize(world.sound, CYAN, 1.16, width=9),
                  emphasize(world.audio_out, CYAN, 1.16, width=8))
        self.at("while the lips")
        self.play(world.sound_frame.animate.set_fill(WAVE_FIELD, opacity=1),
                  world.face_frame.animate.set_fill(CUT_FIELD, opacity=1), run_time=0.40)
        self.play(emphasize(world.visual_in, CORAL, 1.12, width=8),
                  emphasize(world.visual_out, CORAL, 1.12, width=8))
        self.play(world.face_frame.animate.set_fill(REPORT_FIELD, opacity=1), run_time=0.36)
        self.at("what do you think")
        self.play(swap(uncertainty, q.question, run_time=0.88))
        self.at("report baba")
        self.play(FadeIn(q.chips[0]), run_time=0.55)
        self.at("gaga")
        self.play(FadeIn(q.chips[1]), run_time=0.49)
        self.at("or a third sound", lead=-0.25)
        self.play(FadeIn(q.chips[2]), run_time=1.40, rate_func=linear)
        self.finish()


class S07PredictPause(NarratedScene):
    def construct(self):
        world, frame, q = prediction()
        self.add(world.visual, world.auditory, world.brain, frame, q, schematic())
        self.wait(self.narration_s)


class S08McgurkReveal(SpokenScene):
    def construct(self):
        world, frame, q = prediction()
        self.add(world.visual, world.auditory, world.brain, frame, q, schematic())
        answer = q.chips[2]
        reported = T("Reported: da-da", 40, INK, weight=BOLD).move_to(p(3.81, 1.20))
        self.at("a third sound")
        self.play(answer[0].animate.set_stroke(INK, width=3).set_fill(GOLD, opacity=1),
                  answer[1].animate.set_color(INK), run_time=0.34)
        self.play(swap(q, reported, run_time=1.42))
        date = T("1976 adult test", 31, INK).move_to(p(3.81, -1.17))
        self.at("in that test")
        self.play(FadeIn(date, shift=UP * 0.10), run_time=0.56)
        number = boxed_label("98%", INK, 69, pad=0.15, stroke=0).move_to(p(3.81, -0.12))
        number.box.set_fill(GOLD, opacity=1)
        self.at("98")
        self.play(FadeIn(number.box), Write(number.label), run_time=1.30)
        self.at("reported hearing dada")
        self.play(Create(underline(reported), rate_func=there_and_back), run_time=1.55)
        self.at("the audio still played")
        self.play(world.sound_frame.animate.set_fill("#457182"), run_time=0.35)
        self.play(emphasize(world.sound, CYAN, 1.37, width=8),
                  emphasize(world.audio_out, CYAN, 1.37, width=7))
        self.at("conflicting lip movements")
        self.play(world.sound_frame.animate.set_fill(WAVE_FIELD),
                  world.face_frame.animate.set_fill("#70464A"), run_time=0.39)
        self.play(emphasize(world.visual_in, CORAL, 1.16, width=8),
                  emphasize(world.visual_out, CORAL, 1.16, width=8))
        self.at("people report")
        self.play(world.face_frame.animate.set_fill(REPORT_FIELD),
                  frame.animate(rate_func=there_and_back).set_stroke(GOLD, width=5),
                  run_time=0.65)
        self.at("the mcgurk effect")
        term = boxed_label("McGurk effect", INK, 35, pad=0.15, stroke=0).move_to(p(2.24, -3.00))
        term.box.set_fill(GOLD, opacity=1)
        self.play(FadeIn(term, rate_func=linear), run_time=0.38)
        self.at("researchers still debate")
        heard = T("Heard", 36, TEXT).move_to(p(2.49, -0.63))
        chosen = T("chosen?", 36, TEXT).move_to(p(4.99, -0.63))
        or_label = T("or", 32, INK).move_to(p(3.65, -0.63))
        hearing_case = panel(1.76, 1.62, heard.get_center())
        choice_case = panel(2.02, 1.62, chosen.get_center())
        self.play(FadeOut(term), FadeOut(date), FadeOut(number), run_time=0.35)
        self.play(FadeIn(hearing_case, rate_func=linear), FadeIn(choice_case, rate_func=linear),
                  FadeIn(VGroup(heard, or_label, chosen)), run_time=0.43)
        self.at("what someone heard")
        self.play(hearing_case.animate.set_fill(GOLD), heard.animate.set_color(INK),
                  run_time=0.26)
        self.at("how they chose")
        self.play(hearing_case.animate.set_fill(SLATE), heard.animate.set_color(TEXT),
                  choice_case.animate.set_fill(GOLD), chosen.animate.set_color(INK),
                  run_time=0.29)
        self.play(choice_case.animate.set_fill(SLATE), chosen.animate.set_color(TEXT),
                  run_time=0.76)
        self.finish()


def endpoint_example(score):
    frame = panel(12.50, 4.82, p(0, 0.12), edge=TEXT, surface=REPORT_FIELD)
    sums = M(f"({score}% + … + {score}%)", 48, TEXT)
    divisor = M("÷ 12", 48, TEXT)
    answer = M(f"= {score}%", 48, GOLD)
    VGroup(sums, divisor, answer).arrange(RIGHT, buff=0.35).move_to(p(0, 0.65))
    x0, x1 = sums.get_left()[0] + 0.16, sums.get_right()[0] - 0.16
    y = -0.48
    bracket = VMobject(stroke_color=GOLD, stroke_width=3.5).set_points_as_corners(
        [p(x0, y + 0.14), p(x0, y), p(x1, y), p(x1, y + 0.14)]
    )
    tally = VGroup(*[
        Line(p(x, y - 0.28), p(x, y - 0.50), color=GOLD, stroke_width=4)
        for x in np.linspace(x0 + 0.07, x1 - 0.07, 12)
    ])
    caption_label = T("12 video scores", 31, GOLD).move_to(p((x0 + x1) / 2, -1.50))
    return SimpleNamespace(frame=frame, sums=sums, divisor=divisor, answer=answer,
                           bracket=bracket, tally=tally, label=caption_label)


def average_scale():
    frame = panel(12.50, 4.82, p(0, 0.12), edge=TEXT, surface=REPORT_FIELD)
    heading = T("Average across 12 videos", 38, TEXT).move_to(p(0, 1.50))
    rail = Line(p(-4.55, 0.18), p(4.55, 0.18), color=GREY, stroke_width=8)
    ticks = VGroup(*[
        Line(p(x, -0.02), p(x, 0.38), color=TEXT, stroke_width=4)
        for x in (-4.55, 4.55)
    ])
    values = VGroup(*[
        M(f"{value}%", 47, TEXT).move_to(p(x, -0.68))
        for x, value in ((-4.55, 0), (4.55, 100))
    ])
    picture = VGroup(frame, heading, rail, ticks, values)
    return SimpleNamespace(frame=frame, heading=heading, rail=rail, ticks=ticks, values=values,
                           picture=picture)


class S092015Spread(SpokenScene):
    def construct(self):
        movie = video_frame()
        frame = panel(5.75, 4.82, p(3.45, 0.14), edge=TEXT, surface=REPORT_FIELD)
        year = T("2015", 76, TEXT, weight=BOLD).move_to(p(3.45, 1.01))
        participants = VGroup(T("165", 39, TEXT), T("English-speaking adults", 34, TEXT))
        participants.arrange(DOWN, buff=0.14).move_to(p(3.45, -0.53))
        self.add(movie.frame, frame, schematic())
        self.at("one test in")
        self.play(FadeIn(movie.picture), FadeIn(movie.head), FadeIn(movie.control),
                  FadeIn(movie.playhead), run_time=0.89)
        self.at("2015 included")
        self.play(Write(year), run_time=1.05)
        self.at("165 english speaking adults")
        self.play(Write(participants), run_time=1.75)
        indicator = boxed_label("One viewer", TEXT, 32, fill_opacity=0.12).move_to(p(3.45, 1.14))
        rate = boxed_label("Illusion report rate", GOLD, 32, fill_opacity=0.13).move_to(p(3.45, -0.44))
        self.at("each video score")
        self.play(swap(VGroup(year, participants), indicator, run_time=0.95))
        self.play(movie.playhead.animate(rate_func=linear).move_to(movie.control.get_end()),
                  Transform(movie.head.lips, lip_shape(movie.head.lips.get_center(), 1,
                                                       movie.head.lips.width),
                            rate_func=there_and_back), run_time=1.68)
        self.at("reported the illusion")
        self.play(FadeIn(rate), run_time=1.09)
        self.at("to find that person's average")
        self.play(FadeOut(rate), run_time=0.47)
        thumbnails = VGroup(*[
            RoundedRectangle(width=0.42, height=0.31, corner_radius=0.06,
                             fill_color=WAVE_FIELD, fill_opacity=1,
                             stroke_color=CYAN, stroke_width=2.2)
            for _ in range(12)
        ]).arrange_in_grid(rows=3, cols=4, buff=(0.14, 0.15)).move_to(p(-3.17, 0.01))
        video_count = T("12 videos", 35, TEXT).move_to(p(-3.17, 1.49))
        numerator = T("Sum of video scores", 36, TEXT).move_to(p(3.45, 0.83))
        rule = Line(p(1.37, 0.13), p(5.53, 0.13), color=GOLD, stroke_width=4)
        denom = M("12", 43, TEXT).move_to(p(3.45, -0.62))
        self.at("add their 12 video scores")
        self.play(FadeOut(VGroup(movie.head, movie.control, movie.playhead, indicator)),
                  run_time=0.39)
        self.play(FadeIn(video_count), LaggedStart(*map(FadeIn, thumbnails), lag_ratio=0.09),
                  Write(numerator), run_time=1.05)
        self.at("divide by 12")
        self.play(Create(rule), Write(denom), run_time=1.04)

        zero, full = endpoint_example(0), endpoint_example(100)
        self.at("12 zeroes")
        self.remove(movie.frame, movie.picture, thumbnails, video_count, frame, numerator, rule, denom)
        self.add(zero.frame)
        self.play(FadeIn(zero.sums), FadeIn(zero.divisor), Create(zero.bracket),
                  LaggedStart(*map(FadeIn, zero.tally), lag_ratio=0.055), FadeIn(zero.label),
                  run_time=1.02)
        self.at("average 0")
        self.play(Write(zero.answer), run_time=0.54)
        self.at("12 scores of 100")
        self.play(FadeOut(VGroup(zero.sums, zero.divisor, zero.bracket, zero.tally,
                                 zero.label, zero.answer)), run_time=0.42)
        self.at("of 100")
        self.play(Write(full.sums), FadeIn(full.divisor), Create(full.bracket),
                  LaggedStart(*map(FadeIn, full.tally), lag_ratio=0.055), FadeIn(full.label),
                  run_time=1.08)
        self.at("average 100")
        self.play(Write(full.answer), run_time=0.80)
        self.wait(1.11)
        self.clear()
        self.add(average_scale().picture, schematic())
        self.finish()


class S10ReturnHandoff(SpokenScene):
    def construct(self):
        scale = average_scale()
        self.add(scale.picture, schematic())
        self.at("across those 12 videos")
        self.play(emphasize(underline(scale.heading), GOLD, 1.42, width=7))
        ends = VGroup(*[
            panel(2.35, 0.91, value.get_center(), edge=NERVE, surface=SLATE)
            for value in scale.values
        ])
        self.remove(scale.picture)
        self.add(scale.frame, scale.heading, scale.rail, scale.ticks, scale.values)
        for tile, value in zip(ends, scale.values):
            tile.set_z_index(1)
            value.set_z_index(2)
        self.at("averages reached both ends")
        self.play(FadeIn(ends, rate_func=linear), run_time=0.37)
        self.play(emphasize(scale.rail, TEXT, 1.20, width=12))
        test = T("2015 test", 32, TEXT).move_to(p(0, -1.60))
        self.at("in the 2015 test")
        self.play(FadeIn(test), run_time=0.81)
        never = T("Never reported", 31, TEXT).move_to(p(-4.55, -1.61))
        always = T("Always reported", 31, TEXT).move_to(p(4.55, -1.61))
        self.at("adults always reported")
        self.play(ends[1].animate.set_fill(GOLD), scale.values[1].animate.set_color(INK),
                  FadeIn(always), run_time=0.35)
        self.at("some never did")
        self.play(ends[0].animate.set_fill(GOLD), scale.values[0].animate.set_color(INK),
                  FadeIn(never), run_time=0.35)
        self.at("the video and answer format")
        movie = video_frame(variant=1)
        self.play(FadeOut(VGroup(scale.frame, scale.heading, scale.rail, scale.ticks,
                                 scale.values, ends, test, always, never)), run_time=0.42)
        self.play(FadeIn(movie.group), run_time=0.59)
        alt = video_frame(variant=2, facing=-1)
        self.play(movie.playhead.animate(rate_func=linear).move_to(movie.control.get_right()),
                  run_time=0.80)
        self.at("shifted how often")
        self.play(swap(movie.head, alt.head, run_time=0.75),
                  movie.playhead.animate.move_to(movie.control.get_left()))
        self.play(movie.playhead.animate(rate_func=linear).move_to(movie.control.get_right()),
                  run_time=1.26)
        self.at("in a separate test")
        format_frame = panel(5.75, 4.82, p(3.45, 0.14), edge=TEXT, surface=REPORT_FIELD)
        self.play(FadeIn(format_frame), run_time=0.74)
        self.at("typed answers")
        type_label = T("Type a sound", 37, TEXT).move_to(p(3.45, 1.42))
        entry = panel(3.98, 1.06, p(3.45, -0.13), edge=GREY, surface=BG)
        cursor = Line(p(1.78, -0.43), p(1.78, 0.17), color=TEXT, stroke_width=4)
        self.play(FadeIn(type_label), Create(entry), run_time=0.73)
        self.play(Create(cursor), run_time=0.70)
        self.at("chose from a list")
        pick = T("Pick from a list", 37, TEXT).move_to(type_label)
        options = VGroup(*[
            VGroup(
                Circle(0.10, color=GREY, stroke_width=3.5).move_to(p(1.91, y)),
                Line(p(2.28, y), p(4.65, y), color=GREY, stroke_width=6),
            )
            for y in (0.37, -0.28, -0.93)
        ])
        self.play(swap(VGroup(type_label, entry, cursor), pick, run_time=0.71))
        self.play(LaggedStart(*map(FadeIn, options), lag_ratio=0.19), run_time=0.72)
        self.at("site can shift")
        world = input_world()
        self.clear()
        self.add(world.face_frame, world.face, world.eye, world.sound_frame,
                 world.sound, world.ear, world.brain, schematic())
        self.play(GrowArrow(world.visual_in), GrowArrow(world.visual_out),
                  GrowArrow(world.audio_in), GrowArrow(world.audio_out), run_time=1.20)
        self.at("predict what silence")
        closing = hook_world()
        self.clear()
        self.add(closing.wave, closing.head, closing.out, schematic())
        self.play(FadeIn(closing.mark), run_time=0.39)
        self.finish()


class S11End(EndCard):
    LINE = "Brains combine sound, context, and sight, yet illusions vary across people."
