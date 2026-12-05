"""Testing Sleep Loss, Dreams, and Evening Light.

Colour map: GREY brain and instrumentation, GOLD SCN and clock, BLUE sleep
pressure, PURPLE pineal and melatonin, TEAL NREM, ORANGE REM, RED lapses and
bright screens, GREEN dim print and measured evidence. TEXT is neutral.
"""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

from bp_parts import *
from bp_style import EndCard


# Load the preceding chapter's picture builders so anatomical and time landmarks align.
chapter_one_spec = spec_from_file_location(
    "sleep_chapter_one", Path(__file__).resolve().parent.parent / "scenes.py"
)
chapter_one = module_from_spec(chapter_one_spec)
chapter_one_spec.loader.exec_module(chapter_one)

PURPLE = chapter_one.PURPLE
ORANGE = chapter_one.ORANGE
TIMER_AT = (3.25, 0.95, 0)
PRINT_TIME, READER_TIME = 21 * 60 + 1, 22 * 60 + 31
PRINT_SD, READER_SD = 49, 42
DELAY = READER_TIME - PRINT_TIME
PREDICT_TEXT = "Easy to disprove?"
PREDICT_CHOICES = ("easily", "almost never")


def label(text, x, y, color=TEXT, size=32, **kwargs):
    return T(text, size, color, **kwargs).move_to([x, y, 0])


def plate(w, h, at=ORIGIN, color=GREY, fill=0.25, radius=0.20):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, stroke_color=color,
        stroke_width=2.8, fill_color=color, fill_opacity=fill,
    ).move_to(at)


def polyline(points, color=GREY, width=3):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        [[x, y, 0] for x, y in points]
    )


def brain(sleeping=True):
    """The Chapter 1 head, now with both timing structures visible."""
    head = chapter_one.head_picture(sleeping=sleeping)
    path, scn, _ = chapter_one.optic_picture()
    pineal = Dot([-3.79, 2.38, 0], radius=0.13, color=PURPLE)
    scalp = chapter_one.scalp_sensors()
    return VGroup(head, scn, pineal), scn, pineal, path, scalp


def night_bar():
    """The same schematic cycles that close Chapter 1, in the same coordinates."""
    divider, arcs = chapter_one.night_picture(center_y=-1.58, scale=0.95)
    return VGroup(divider, *arcs)


def short_night():
    track = night_bar()
    divider = Line(track[0].get_start(), [track[2].get_right()[0], track[0].get_y(), 0],
                   color=GREY, stroke_width=2.3)
    return VGroup(divider, track[1], track[2])


def reaction_timer():
    x, y, _ = TIMER_AT
    outer = plate(5.38, 3.74, TIMER_AT, GREY, 0.37)
    screen = plate(4.70, 2.28, (x, y + 0.33, 0), RED, 0.13)
    button = plate(1.42, 0.43, (x, y - 1.30, 0), GREY, 0.54, radius=0.17)
    flash = Circle(radius=0.65, fill_color=TEXT, fill_opacity=1, stroke_width=7, stroke_color=RED)
    flash.move_to([x, y + 0.33, 0])
    return VGroup(outer, screen, button), button, flash


def wave(x0, x1, y, color=ORANGE, rem=True):
    """Synthetic EEG exemplar. Frequencies and amplitudes are illustrative."""
    plot = Plot((x0, x1, y - 0.57, y + 0.57), (0, 1), (-1, 1))
    if rem:
        def signal(t):
            return (0.38 * np.sin(TAU * 11 * t) + 0.25 * np.sin(TAU * 17 * t + 0.5)
                    + 0.17 * np.sin(TAU * 5 * t + 0.8))
    else:
        def signal(t):
            return 0.84 * np.sin(TAU * 2.1 * t) + 0.10 * np.sin(TAU * 5 * t)
    return plot.curve(signal, color=color, width=5, n=240)


def recording():
    return plate(6.28, 2.12, (3.26, 0.79, 0), ORANGE, 0.26), wave(0.53, 5.99, 0.82)


def slots():
    return VGroup(*[plate(3.60, 0.63, (x, -2.05, 0), GREY, 0.24) for x in (-4, 0, 4)])


def chase_icon():
    # A runner and a pursuing silhouette read as a chase at a glance.
    runner = VGroup(
        Dot([0.48, 0.64, 0], radius=0.17, color=TEXT),
        polyline([(0.48, 0.42), (0.22, -0.10), (0.68, -0.28), (0.86, -0.61)], TEXT, 5),
        polyline([(0.23, -0.10), (-0.02, -0.46), (-0.36, -0.58)], TEXT, 5),
        polyline([(0.38, 0.29), (0.69, 0.12), (0.87, 0.33)], TEXT, 5),
        polyline([(0.35, 0.27), (0.00, 0.26), (-0.17, 0.06)], TEXT, 5),
    )
    shadow = Polygon([-0.8, -0.55, 0], [-1.06, 0.29, 0], [-0.75, 0.69, 0], [-0.53, 0.46, 0],
                     [-0.26, 0.64, 0], [-0.33, 0.21, 0], [-0.53, -0.55, 0],
                     stroke_color=GREY, fill_color=GREY, fill_opacity=0.75)
    eyes = VGroup(Dot([-0.72, 0.26, 0], radius=0.042, color=BG),
                  Dot([-0.51, 0.26, 0], radius=0.042, color=BG))
    return VGroup(shadow, eyes, runner)


def wish_icon():
    heart = VMobject(stroke_color=TEXT, stroke_width=3, fill_color=TEXT, fill_opacity=0.9)
    heart.start_new_path([0, -0.68, 0])
    heart.add_cubic_bezier_curve_to([-1.64, 0.34, 0], [-0.68, 1.21, 0], [0, 0.51, 0])
    heart.add_cubic_bezier_curve_to([0.68, 1.21, 0], [1.64, 0.34, 0], [0, -0.68, 0])
    heart.close_path()
    return heart


WISH_AT = (0.94, 0.53, 0)
CHASE_AT = (4.58, 0.53, 0)


def dream_card(icon, at, color=ORANGE):
    return VGroup(plate(2.85, 2.91, at, color, 0.31), icon.move_to(at))


def dream_lens():
    lens = Ellipse(width=2.24, height=1.99, stroke_width=6, color=GREY).move_to(CHASE_AT)
    handle = Line(lens.point_at_angle(-PI / 4), lens.point_at_angle(-PI / 4) + [0.35, -0.38, 0],
                  color=GREY, stroke_width=7)
    return VGroup(lens, handle)


def wish_title():
    return label("wish-fulfillment", -4, -2.05, ORANGE, 28)


def predict_card():
    card = question_card(PREDICT_TEXT, PREDICT_CHOICES, size=39, chip_size=32, y=-3.22)
    for choice in card.chips:
        choice[0].set_fill(GREY, opacity=0.95)
        choice[1].set_color(BG)
    card.background = SurroundingRectangle(
        VGroup(card.question, card.chips), buff=0.22,
        stroke_width=0, fill_color=GREY, fill_opacity=0.33,
    ).stretch_to_fit_width(7.5).set_z_index(-1)
    card.add(card.background)
    return card


def predict_world():
    profile, *_ = brain()
    return VGroup(profile, dream_card(wish_icon(), WISH_AT), dream_card(chase_icon(), CHASE_AT),
                  dream_lens(), label("hidden symbol", CHASE_AT[0], 2.35, TEXT, 30),
                  label("wish?", CHASE_AT[0], -1.25, TEXT, 31), scope_tag())


def tablet(at, scale=1, color=RED, phone=False):
    body = plate(1.80 if not phone else 1.27, 2.02, ORIGIN, color, 0.22, radius=0.18)
    pane = plate(1.47 if not phone else 0.97, 1.57, (0, 0.07, 0), color, 0.72, radius=0.09)
    words = VGroup(*[Line([-0.36, y, 0], [x, y, 0], color=TEXT, stroke_width=2.8)
                     for x, y in [(0.41, 0.39), (0.28, 0.18), (0.37, -0.03), (0.10, -0.24)]])
    return VGroup(body, pane, words).scale(scale).move_to(at)


def book(at, scale=1):
    left_page = Polygon([-1.14, 0.63, 0], [-0.70, 0.72, 0], [0, 0.49, 0], [0, -0.78, 0],
                        [-0.65, -0.57, 0], [-1.14, -0.69, 0], color=GREEN,
                        stroke_width=3, fill_color=GREEN, fill_opacity=0.40)
    right_page = left_page.copy().flip(UP, about_point=ORIGIN)
    rules = VGroup(*[Line([0.23, y, 0], [0.89, y + 0.13, 0], color=GREEN, stroke_width=3)
                     for y in (0.22, -0.06, -0.34)])
    return VGroup(left_page, right_page, rules, rules.copy().flip(UP, about_point=ORIGIN)).scale(scale).move_to(at)


def bell(at):
    dome = Arc(radius=0.77, start_angle=0, angle=PI, color=GOLD, stroke_width=6)
    dome.set_fill(GOLD, opacity=0.44)
    lip = Line([-0.9, 0, 0], [0.9, 0, 0], color=GOLD, stroke_width=8)
    clapper = Dot([0, -0.24, 0], radius=0.13, color=GOLD)
    return VGroup(dome, lip, clapper).move_to(at)


def document_icon(at, with_note=False):
    doc = plate(2.15, 2.18, at, GREY, 0.42, radius=0.09)
    x, y, _ = at
    lines = VGroup(*[Line([x - 0.67, y + dy, 0], [x + end, y + dy, 0], color=TEXT, stroke_width=3)
                     for end, dy in [(0.65, 0.50), (0.50, 0.16), (0.65, -0.18), (0.25, -0.52)]])
    if with_note:
        lines.set_color(GREEN)
    return VGroup(doc, lines)


def person_icon(color=TEXT):
    return VGroup(
        Dot([0, 0.45, 0], radius=0.21, color=color),
        Arc(radius=0.45, start_angle=0, angle=PI, arc_center=[0, -0.34, 0],
            stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=0.88),
    )


class S00LinkAndHook(SpokenScene):
    def construct(self):
        profile, scn, _, _, _ = brain()
        timer, _, flash = reaction_timer()
        track = night_bar()
        sky = chapter_one.sky_picture("dusk")
        self.add(profile, sky, track, scope_tag())
        self.at("two timers")
        pressure_clock = Circle(radius=0.23, color=BLUE, stroke_width=5).move_to([-2.11, -0.43, 0])
        hand = Line(pressure_clock.get_center(), pressure_clock.get_center() + 0.17 * UP,
                    color=BLUE, stroke_width=3)
        self.play(Create(pressure_clock), Create(hand), scn.animate.set_stroke(width=9), run_time=0.70)
        self.play(Rotate(hand, -PI * 0.75, about_point=pressure_clock.get_center()), run_time=1.26)
        self.at("would you notice")
        q = label("?", 3.25, 1.28, GOLD, 105, weight=BOLD)
        self.play(FadeOut(sky), DrawBorderThenFill(timer[0]), FadeIn(timer[1:]), run_time=0.82)
        self.play(GrowFromCenter(q), run_time=1.40)
        self.at("after a short night")
        short = short_night()
        self.play(Transform(track[0], short[0]),
                  LaggedStart(*[FadeOut(cycle) for cycle in reversed(track[3:])], lag_ratio=0.35),
                  FadeOut(pressure_clock), FadeOut(hand), scn.animate.set_stroke(width=4), run_time=1.24)
        self.at("reaction timer")
        timer_label = label("Reaction timer", 3.25, 3.14, TEXT, 31)
        self.play(FadeIn(timer_label), run_time=0.42)
        self.at("try to catch")
        self.play(q.animate.set_x(4.69), run_time=0.53)
        self.at("every flash")
        self.play(FadeIn(flash), run_time=0.20)
        self.play(FadeOut(flash), FadeOut(q), run_time=0.32)
        self.at("on the screen")
        self.play(Succession(FadeIn(flash, run_time=0.16), FadeOut(flash, run_time=0.32)))
        self.finish()


class S01Title(TitleCard):
    LESSON = "Sleep, Dreams and Circadian Rhythms"
    TITLE = "Testing Sleep Loss, Dreams, and Evening Light"

    def construct(self):
        profile, *_ = brain()
        timer, _, _ = reaction_timer()
        track = short_night()
        self.add(profile.fade(0.90), timer.fade(0.90), track, scope_tag())
        first, second = self.TITLE.split(", and ")
        title = VGroup(T(first + ",", 55, font=TITLE_FONT), T("and " + second, 55, font=TITLE_FONT))
        title.arrange(DOWN, buff=0.19).move_to([0, 0.57, 0])
        lesson = label(self.LESSON.upper(), 0, -0.85, TEXT, 27)
        backing = Rectangle(width=11.6, height=3.63, stroke_width=0, fill_color=BG, fill_opacity=1).move_to([0, 0.42, 0])
        rule = Line([-1.10, -0.58, 0], [1.10, -0.58, 0], color=GOLD, stroke_width=4)
        self.add(backing, title, lesson, rule)
        self.play(*[cycle[:2].animate.set_fill(opacity=0.95) for cycle in track[1:]], run_time=0.56)
        self.wait(self.narration_s - self.elapsed())


class S02SleepDeprivation(SpokenScene):
    def construct(self):
        profile, *_ = brain()
        timer, button, flash = reaction_timer()
        track = short_night()
        tag = scope_tag()
        timer_label = label("Reaction timer", 3.25, 3.14, TEXT, 31)
        self.add(profile, timer, track, tag, timer_label)
        self.at("getting less sleep")
        missing = night_bar()[3:]
        for cycle in missing:
            cycle[0].set_fill(TEAL, opacity=0.07)
            cycle[1].set_fill(ORANGE, opacity=0.07)
            cycle[2].set_stroke(GREY, width=2, opacity=0.40)
        self.play(FadeIn(missing), run_time=1.15)
        self.at("is sleep deprivation")
        deprivation = label("Sleep deprivation", -4.72, -0.54, BLUE, 32)
        self.play(FadeIn(deprivation), run_time=0.55)
        self.at("a flash prompts")
        self.play(FadeOut(deprivation), FadeOut(missing), FadeIn(flash), run_time=0.42)
        self.at("button press")
        self.play(button.animate.set_fill(TEXT, opacity=0.92), FadeOut(flash), run_time=0.38)
        self.play(button.animate.set_fill(GREY, opacity=0.54), run_time=0.55)
        self.at("very slow responses")
        self.play(Succession(FadeIn(flash, run_time=0.20), FadeOut(flash, run_time=0.30)))
        lapse_ring = Circle(radius=0.66, color=RED, stroke_width=6).move_to(flash)
        self.play(Create(lapse_ring), run_time=1.16)
        self.at("attention lapses")
        lapse = label("Attention lapse", 3.25, 3.14, RED, 33)
        self.play(swap(timer_label, lapse, run_time=0.66), timer[1].animate.set_fill(RED, opacity=0.48))
        self.at("people also rate")
        gauge_value = ValueTracker(0.08)
        gauge = dial(gauge_value, (3.25, 0.02, 0), radius=2.02,
                     label="Felt sleepiness", color=BLUE, fmt=" ")
        self.play(FadeOut(timer), FadeOut(lapse_ring), FadeOut(lapse), run_time=0.36)
        self.play(FadeIn(gauge), run_time=0.43)
        self.play(gauge_value.animate.set_value(0.62), run_time=2.03)
        self.at("after a week")
        days = Plot((-5.82, 5.92, -2.04, 1.51), (0, 10), (0, 1))
        start_line = days.hline(0.85, color=GREY)
        baseline = label("Starting attention", -3.99, 1.36, TEXT, 28)
        short = label("7 short nights", -1.71, -2.60, TEAL, 30)
        recovery = label("2–3 recovery nights", 4.25, -2.60, BLUE, 30)
        self.play(FadeOut(profile), FadeOut(gauge), FadeOut(track), FadeIn(start_line),
                  FadeIn(baseline), run_time=0.38)
        # This is an illustrative trajectory, not a fitted attention score.
        attention = np.array([0.85, 0.79, 0.70, 0.60, 0.48, 0.40, 0.31, 0.24, 0.44, 0.54, 0.60])
        blocks = VGroup(*[
            Rectangle(width=1.03, height=0.68 if i < 7 else 1.16, stroke_width=0,
                      fill_color=TEAL if i < 7 else BLUE, fill_opacity=0.39).move_to(
                days.pt(i + 0.5, 0) + UP * (0.34 if i < 7 else 0.58)
            ) for i in range(10)
        ])
        early = days.curve(lambda t: np.interp(t, np.arange(11), attention), 0, 7, RED, width=7)
        later = days.curve(lambda t: np.interp(t, np.arange(11), attention), 7, 10, RED, width=7)
        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.15) for b in blocks[:7]], lag_ratio=0.18),
                  Create(early), FadeIn(short), run_time=1.52)
        self.at("may still lag")
        self.play(FadeIn(recovery), LaggedStart(*[FadeIn(b) for b in blocks[7:]], lag_ratio=0.42),
                  Create(later), run_time=1.10)
        gap = DashedLine(days.pt(10, attention[-1]), days.pt(10, 0.85), color=GOLD)
        lag = label("May still lag", 4.65, 1.38, GOLD, 32)
        self.play(Create(gap), FadeIn(lag), run_time=0.60)
        self.finish()


class S03GuidingIdeaDreams(SpokenScene):
    def construct(self):
        profile, _, _, _, sensors = brain()
        timer, _, flash = reaction_timer()
        tag = scope_tag()
        self.add(profile, tag)
        self.at("across sleep science")
        self.play(LaggedStart(*[GrowFromCenter(s) for s in sensors], lag_ratio=0.22), run_time=1.40)
        self.at("controlled measurements")
        self.play(FadeIn(timer), run_time=0.60)
        verification = caption("Controlled measurements", size=34, color=GOLD)
        self.play(FadeIn(verification), GrowFromCenter(flash), run_time=0.66)
        self.play(FadeOut(flash), run_time=0.35)
        self.at("test claims")
        sleep_lab_bell = bell([3.25, 0.65, 0]).scale(1.65)
        meter_value = ValueTracker(0.03)
        light_meter = dial(meter_value, (3.25, 0, 0), radius=1.82, label="Light meter", color=GOLD, fmt=" ")
        self.play(FadeOut(timer), run_time=0.38)
        self.play(GrowFromCenter(sleep_lab_bell), run_time=0.70)
        self.at("and light")
        self.play(FadeOut(sleep_lab_bell), run_time=0.36)
        self.add(light_meter)
        self.play(meter_value.animate.set_value(0.73), run_time=1.42)
        self.at("consider dreaming")
        screen, eeg = recording()
        self.play(FadeOut(light_meter), FadeOut(verification), FadeIn(screen), run_time=0.72)
        story = dream_card(chase_icon(), (3.26, 2.52, 0))
        story.scale(0.42)
        self.at("vivid stories")
        self.play(FadeIn(story, shift=UP * 0.18), run_time=1.13)
        self.at("brain waves")
        self.play(Create(eeg, rate_func=linear), run_time=1.16)
        self.at("rapid eye movement")
        lid = ArcBetweenPoints([0.88, -0.76, 0], [2.91, -0.76, 0], angle=-0.84, color=GREY, stroke_width=4)
        eye_dot = Dot([1.12, -0.63, 0], radius=0.13, color=ORANGE)
        self.play(Create(lid), GrowFromCenter(eye_dot), run_time=0.38)
        self.play(Succession(eye_dot.animate(run_time=0.34).set_x(2.68),
                             eye_dot.animate(run_time=0.38).set_x(1.52),
                             eye_dot.animate(run_time=0.32).set_x(2.48)))
        rem = label("REM sleep", 4.26, -0.82, ORANGE, 34)
        self.at("rem sleep")
        self.play(FadeIn(rem), run_time=0.55)
        self.at("different dream theories")
        frames = slots()
        self.play(FadeOut(screen), FadeOut(eeg), FadeOut(story), FadeOut(lid),
                  FadeOut(eye_dot), FadeOut(rem), FadeOut(sensors),
                  LaggedStart(*[FadeIn(f, shift=UP * 0.15) for f in frames], lag_ratio=0.44), run_time=1.93)
        self.finish()


class S04PredictWishFulfillment(SpokenScene):
    def construct(self):
        profile, *_ = brain()
        frames = slots()
        tag = scope_tag()
        wish = dream_card(wish_icon(), WISH_AT)
        chase = dream_card(chase_icon(), CHASE_AT)
        self.add(profile, frames, tag)
        self.at("a dream story")
        self.play(FadeIn(wish, shift=RIGHT * 0.62), run_time=1.14)
        self.at("disguise a wish")
        self.play(wish[0].animate.set_fill(ORANGE, opacity=0.49), run_time=0.78)
        self.at("that's the idea")
        self.play(wish[0].animate.set_fill(ORANGE, opacity=0.31), run_time=0.65)
        self.at("wish fulfillment theory")
        name = wish_title()
        self.play(FadeIn(name), frames[0].animate.set_stroke(ORANGE, width=4), run_time=0.78)
        self.at("it could treat")
        self.play(FadeIn(chase, shift=RIGHT * 1.1), run_time=1.28)
        self.at("as a symbol")
        lens = dream_lens()
        lens_name = label("hidden symbol", CHASE_AT[0], 2.35, TEXT, 30)
        self.play(FadeIn(lens, shift=LEFT * 0.72 + UP * 0.14), run_time=0.62)
        self.play(FadeIn(lens_name), run_time=0.52)
        wish_guess = label("wish?", CHASE_AT[0], -1.25, TEXT, 31)
        self.at("for such a wish")
        self.play(FadeIn(wish_guess), run_time=0.45)
        self.at("could dream evidence")
        self.play(FadeOut(frames), FadeOut(name), run_time=0.50)
        q = predict_card()
        self.play(FadeIn(q.question), run_time=0.75)
        self.at("prove that explanation")
        self.play(FadeIn(q.chips[0]), run_time=0.58)
        self.at("almost never")
        self.play(FadeIn(q.chips[1]), run_time=0.69)
        self.wait(self.narration_s - 0.02 - self.elapsed())
        self.play(FadeIn(q.background), run_time=0.32, rate_func=linear)
        self.finish()


class S05PredictPause(NarratedScene):
    def construct(self):
        self.add(predict_world(), predict_card())
        self.wait(self.narration_s)


class S06RevealTestableTheories(SpokenScene):
    def construct(self):
        world = predict_world()
        q = predict_card()
        q.background.set_fill(GREY, opacity=0.19)
        self.add(world, q)
        self.at("it leaves few predictions")
        answer = boxed_label("almost never", GREEN, size=30).move_to(q.chips[1])
        reason = label("Few testable predictions", -0.5, -3.22, GREEN, 38)
        self.play(swap(q.chips[1], answer), swap(q.question, reason),
                  world[2][0].animate.set_fill(ORANGE, opacity=0.12), run_time=0.80, rate_func=linear)
        self.at("because almost any detail")
        self.play(world[3].animate.shift(LEFT * (CHASE_AT[0] - WISH_AT[0])),
                  world[1][0].animate.set_fill(ORANGE, opacity=0.48),
                  world[2][0].animate.set_fill(ORANGE, opacity=0.31),
                  FadeOut(world[4]), FadeOut(world[5]), run_time=1.85)
        self.at("become a symbol")
        left_symbol = label("hidden symbol", WISH_AT[0], 2.35, TEXT, 30)
        self.play(FadeIn(left_symbol), run_time=0.63)
        self.at("activation synthesis")
        self.play(FadeOut(world[1]), FadeOut(world[3]), FadeOut(left_symbol),
                  FadeOut(q.chips[0]), FadeOut(answer), FadeOut(reason), FadeOut(q.background), run_time=0.40)
        activation = label("Activation-synthesis", 0, -2.55, ORANGE, 41)
        self.play(FadeIn(activation), run_time=0.55)
        self.at("possible bursts")
        burst_form = VGroup(*[Circle(radius=r, color=ORANGE, stroke_width=5, fill_color=ORANGE, fill_opacity=0.24).move_to(p)
                              for r, p in [(0.43, [-4.19, 2.40, 0]), (0.34, [-3.33, 2.69, 0]),
                                           (0.29, [-2.69, 2.10, 0])]])
        self.play(LaggedStart(*[GrowFromCenter(b) for b in burst_form], lag_ratio=0.50), run_time=1.40)
        link = DashedVMobject(Arrow([-1.00, 0.53, 0], [2.94, 0.53, 0], buff=0,
                                    color=ORANGE, stroke_width=5), num_dashes=13)
        link_text = place_label(T("possible link", 30, ORANGE), link, dirs=(UP,), buff=0.23)
        self.play(Create(link), run_time=0.79)
        self.play(FadeIn(link_text), run_time=0.48)
        self.at("continuity accounts")
        continuity = label("Continuity", 0, -2.55, ORANGE, 41)
        self.play(FadeOut(world[0]), FadeOut(world[2]), FadeOut(burst_form), FadeOut(link),
                  FadeOut(link_text), swap(activation, continuity), run_time=0.75)
        comparison = TwoPanel("Waking concern", "Dream report", colors=(GREY, ORANGE),
                              top=2.78, bottom=-1.88)
        comparison.left_frame.set_fill(GREY, opacity=0.33)
        comparison.left_head.set_color(TEXT)
        comparison.right_frame.set_fill(ORANGE, opacity=0.23)
        self.play(FadeIn(comparison.left_frame), FadeIn(comparison.left_head), run_time=0.55)
        self.at("waking concerns")
        note = T("♪", 88, TEXT, font="Menlo")
        audition = VGroup(note, T("Music audition", 36)).arrange(DOWN, buff=0.28)
        comparison.put(audition, "left")
        self.play(GrowFromCenter(audition), run_time=1.02)
        self.at("in dreams")
        self.play(FadeIn(comparison.right_frame), FadeIn(comparison.right_head),
                  run_time=0.72)
        dream = document_icon(comparison.area("right")[0], with_note=True)
        self.play(FadeIn(dream, shift=UP * 0.25), run_time=1.12)
        self.at("researchers find them")
        matching = note.copy().set_color(GREEN).move_to(dream).shift(RIGHT * 1.89)
        self.play(GrowFromCenter(matching), run_time=1.04)
        self.finish()


def nightly_marks(x0, x1, y, color, count=5, height=0.64):
    gap = 0.12
    w = (x1 - x0 - (count - 1) * gap) / count
    return VGroup(*[plate(w, height, (x0 + w / 2 + i * (w + gap), y, 0),
                         color, 0.58, radius=0.08) for i in range(count)])


class S07CrossoverExperiment(SpokenScene):
    def construct(self):
        profile, scn, _, path, _ = brain(sleeping=False)
        tag = scope_tag()
        e_reader = tablet((1.84, 1.85, 0), 0.79)
        e_reader[1].set_fill(RED, opacity=0.20)
        print_book = book((4.70, 1.85, 0), 0.78)
        sky = chapter_one.sky_picture("dim", shutter=True).shift(UP * 0.35)
        self.add(profile, sky, tag)
        self.at("also test evening light")
        self.play(FadeIn(e_reader, shift=UP * 0.20), run_time=0.62)
        self.play(FadeIn(print_book, shift=UP * 0.20), run_time=0.63)
        self.play(Create(path), scn.animate.set_fill(GOLD, opacity=0.65), run_time=0.70)
        self.at("in 2015")
        year = label("2015", -4.08, -2.25, TEXT, 38)
        self.play(FadeIn(year), run_time=0.59)
        self.at("12 healthy young adults")
        cohort = VGroup(person_icon(GOLD).scale(0.78), T("12 adults", 33, GOLD))
        cohort.arrange(RIGHT, buff=0.18).move_to([3.37, -0.01, 0])
        self.play(FadeIn(cohort, shift=UP * 0.06), run_time=0.96)
        self.at("both five evening routines")
        first = nightly_marks(0.15, 2.60, -1.38, RED, height=0.60)
        second = nightly_marks(4.12, 6.56, -1.38, GREEN, height=0.60)
        fork = VGroup(polyline([(3.37, -0.48), (3.37, -0.69), (1.38, -0.69), (1.38, -0.96)]),
                      polyline([(3.37, -0.69), (5.34, -0.69), (5.34, -0.96)]))
        self.play(Create(fork), run_time=0.76)
        self.play(LaggedStart(*[FadeIn(VGroup(a, b)) for a, b in zip(first, second)],
                              lag_ratio=0.30), run_time=1.65)
        self.at("their own comparison")
        self.play(fork.animate.set_stroke(GOLD, width=6),
                  first.animate.set_fill(RED, opacity=0.93), second.animate.set_fill(GREEN, opacity=0.93),
                  run_time=1.55)
        self.at("crossover design")
        name = label("Within-subjects\ncrossover", -3.60, -2.52, TEXT, 34, line_spacing=0.82)
        self.play(swap(year, name), fork.animate.set_stroke(GREY, width=3), run_time=0.90)
        self.at("read four evening hours")
        hours = label("6–10 p.m.", 3.28, 2.97, GOLD, 30)
        self.play(FadeIn(hours), run_time=0.48)
        self.at("max brightness")
        rays = chapter_one.light_to_eye()
        self.play(e_reader[1].animate.set_fill(RED, opacity=1),
                  Create(rays.set_color(RED).set_stroke(width=4)), run_time=0.85)
        self.at("with a book")
        self.play(print_book[:2].animate.set_fill(GREEN, opacity=0.61),
                  rays.animate.set_stroke(GREEN, width=2.2), run_time=0.82)
        self.play(FadeOut(rays), run_time=0.44)
        self.at("both scheduled eight hours")
        sleep_window_y = -2.60
        sleep_window = VGroup(*[plate(2.45, 0.66, (x, sleep_window_y, 0), BLUE, 0.40) for x in (1.38, 5.34)])
        times = VGroup(*[label("10 pm–6 am", x, sleep_window_y, TEXT, 29) for x in (1.38, 5.34)])
        bed = label("Time in bed", 3.36, -1.99, BLUE, 29)
        self.play(GrowFromCenter(sleep_window[0]), GrowFromCenter(sleep_window[1]), run_time=0.57)
        self.play(FadeIn(times), FadeIn(bed), run_time=0.46)
        self.finish()


def onset_plot():
    """Chang et al. (2015), doi:10.1073/pnas.1418490112, n=11 for these means."""
    plot = Plot((-3.45, 6.04, -2.12, 1.66), (20 * 60, 23 * 60 + 30), (0, 3),
                xticks=[(1200, "8 pm"), (1260, "9 pm"), (1320, "10 pm"), (1380, "11 pm")],
                xlabel="Evening clock time", size=28, label_size=29)
    plot.remove(plot.axes)
    plot.add(plot.axes[0])
    p_pt = plot.pt(PRINT_TIME, 2.52)
    r_pt = plot.pt(READER_TIME, 0.98)
    rows = VGroup(
        plate(12.50, 1.25, (0, p_pt[1] + 0.06, 0), GREEN, 0.29),
        plate(12.50, 1.49, (0, r_pt[1] - 0.06, 0), RED, 0.29),
    )
    headings = VGroup(label("Print", -4.92, p_pt[1], GREEN, 35),
                      label("E-reader", -4.92, r_pt[1], RED, 35))
    dots = VGroup(Dot(p_pt, radius=0.14, color=GREEN, stroke_color=TEXT, stroke_width=3),
                  Dot(r_pt, radius=0.14, color=RED, stroke_color=TEXT, stroke_width=3))
    times = VGroup(label("9:01 pm", p_pt[0], p_pt[1] + 0.37, GREEN, 30),
                   label("10:31 pm", r_pt[0], r_pt[1] - 0.43, RED, 30))
    cohort = label("Melatonin onset  ·  11 measured", -3.65, 2.17, PURPLE, 31)
    return plot, rows, headings, dots, times, cohort


def subtraction_head():
    reader = boxed_label("10:31 pm", RED, size=42, box=(3.72, 0.85), pad=0.15, fill_opacity=0.46)
    printed = boxed_label("9:01 pm", GREEN, size=42, box=(3.72, 0.85), pad=0.15, fill_opacity=0.51)
    reader.move_to([-2.18, 3.04, 0]).label.set_color(TEXT)
    printed.move_to([2.18, 3.04, 0]).label.set_color(TEXT)
    return VGroup(reader, label("−", 0, 3.04, TEXT, 46), printed)


def onset_shift(dots):
    y = (dots[0].get_y() + dots[1].get_y()) / 2 - 0.16
    x0, x1 = dots[0].get_x(), dots[1].get_x()
    left, right = [x0, y, 0], [x1, y, 0]
    arrow = Arrow(left, right, color=GOLD, buff=0, stroke_width=6, tip_length=0.19)
    drops = VGroup(
        DashedLine(dots[0].get_center() + DOWN * 0.17, left + UP * 0.10, color=GOLD, dash_length=0.085),
        DashedLine(right + DOWN * 0.10, dots[1].get_center() + UP * 0.17, color=GOLD, dash_length=0.085),
    )
    result = label(f"{DELAY} minutes later", (x0 + x1) / 2, y + 0.26, GOLD, 33)
    return VGroup(arrow, drops, result)


class S08MelatoninMath(SpokenScene):
    def construct(self):
        profile, _, pineal, _, _ = brain()
        schematic = scope_tag()
        threshold_plot = Plot((0.01, 6.13, -2.15, 1.92), (0, 1), (0, 1))
        dark = plate(6.63, 4.32, (3.02, -0.10, 0), PURPLE, 0.24)
        self.add(profile, dark, schematic)
        self.at("melatonin is a hormone")
        self.play(pineal.animate.set_stroke(width=9), Create(threshold_plot), run_time=1.30)
        hormone = label("Melatonin", 3.02, 2.48, PURPLE, 42)
        self.play(FadeIn(hormone), run_time=0.55)
        self.at("signals the body's night")
        night = label("Body’s night", 3.02, -2.59, PURPLE, 32)
        rising = lambda t: 0.13 + 0.76 / (1 + np.exp(-11 * (t - 0.51)))
        onset = 0.51 + np.log((0.50 - 0.13) / (0.13 + 0.76 - 0.50)) / 11
        early = threshold_plot.curve(rising, 0, onset * 0.75, PURPLE, width=8)
        self.play(Create(early), FadeIn(night), run_time=1.72)
        self.at("researchers timed")
        threshold = threshold_plot.hline(0.50)
        criterion = label("Set level", 5.04, 0.18, TEXT, 30)
        self.play(Create(threshold), run_time=0.61)
        self.play(FadeIn(criterion), run_time=0.40)
        self.at("rose above a set level")
        late = threshold_plot.curve(rising, onset * 0.75, 1, PURPLE, width=8)
        self.play(Create(late, rate_func=linear), run_time=1.65)
        crossing = Dot(threshold_plot.pt(onset, 0.50), radius=0.15, color=PURPLE,
                       stroke_color=TEXT, stroke_width=3)
        self.play(GrowFromCenter(crossing), run_time=0.35)
        self.at("subtract the print average")
        plot, rows, headings, dots, times, cohort = onset_plot()
        formula = label("e-reader onset  −  print onset", 0, 3.03, TEXT, 43)
        self.play(FadeOut(profile), FadeOut(dark), FadeOut(schematic), FadeOut(threshold_plot),
                  FadeOut(hormone), FadeOut(night), FadeOut(early), FadeOut(late), FadeOut(threshold),
                  FadeOut(criterion), FadeOut(crossing), run_time=0.34)
        self.play(FadeIn(rows), FadeIn(headings), FadeIn(plot), FadeIn(cohort), run_time=0.43)
        self.play(GrowFromCenter(dots[0]), FadeIn(times[0]), run_time=0.39)
        self.at("from the e reader average")
        self.play(GrowFromCenter(dots[1]), FadeIn(times[1]), run_time=0.62)
        self.at("to find the shift")
        self.play(FadeIn(formula), run_time=0.59)
        self.at("1031 p")
        subtraction = subtraction_head()
        self.play(FadeOut(formula), run_time=0.27)
        self.play(FadeIn(subtraction[0]), run_time=0.50)
        self.at("minus 901")
        self.play(FadeIn(subtraction[1]), FadeIn(subtraction[2]), run_time=0.75)
        self.at("average melatonin onset")
        marks = onset_shift(dots)
        self.play(Create(marks[1]), GrowArrow(marks[0]),
                  rows[0].animate.set_fill(GREEN, opacity=0.36),
                  rows[1].animate.set_fill(RED, opacity=0.36), run_time=1.18)
        self.at("minutes later")
        self.play(FadeIn(marks[2]), run_time=0.54)
        self.finish()


def sd_bar(plot, dot, mean, spread, row, color):
    a, b = plot.pt(mean - spread, row), plot.pt(mean + spread, row)
    height = 0.13 * UP
    band = Rectangle(width=b[0] - a[0], height=0.37, stroke_width=0,
                     fill_color=color, fill_opacity=0.56).move_to((a + b) / 2)
    bar = VGroup(band, Line(a, b, color=color, stroke_width=6),
                 Line(a - height, a + height, color=color, stroke_width=4),
                 Line(b - height, b + height, color=color, stroke_width=4))
    bar.set_z_index(1)
    dot.set_z_index(2)
    return bar


class S09LimitsAndScope(SpokenScene):
    def construct(self):
        plot, rows, headings, dots, times, cohort = onset_plot()
        formula = subtraction_head()
        marks = onset_shift(dots)
        rows[0].set_fill(GREEN, opacity=0.36)
        rows[1].set_fill(RED, opacity=0.36)
        self.add(rows, headings, plot, cohort, dots, times, formula, marks)
        self.at("standard deviations")
        header = label("Spread within each routine", 0, 3.03, TEXT, 43)
        self.play(FadeOut(marks), swap(formula, header),
                  rows[0].animate.set_fill(GREEN, opacity=0.29),
                  rows[1].animate.set_fill(RED, opacity=0.29), run_time=0.88)
        green = sd_bar(plot, dots[0], PRINT_TIME, PRINT_SD, 2.52, GREEN)
        red = sd_bar(plot, dots[1], READER_TIME, READER_SD, 0.98, RED)
        g_sd = label("±49 min", 1.00, 0.72, GREEN, 30)
        r_sd = label("±42 min", 3.46, -0.43, RED, 30)
        self.at("how widely scores")
        self.play(GrowFromCenter(green), run_time=1.08)
        self.play(FadeIn(g_sd), run_time=0.52)
        self.at("around each routine's average")
        self.play(GrowFromCenter(red), run_time=1.48)
        self.play(FadeIn(r_sd), run_time=0.52)
        self.at("variation within each routine")
        self.play(rows[0].animate.set_fill(GREEN, opacity=0.11),
                  rows[1].animate.set_fill(RED, opacity=0.11),
                  green[0].animate.set_fill(GREEN, opacity=0.77),
                  red[0].animate.set_fill(RED, opacity=0.77), run_time=1.12)
        self.at("not each")
        self.play(FadeOut(VGroup(rows, headings, plot, cohort, dots, times, header, green, red, g_sd, r_sd)),
                  run_time=0.25)
        pair = plate(10.82, 3.88, (0, 0, 0), GREY, 0.38)
        individual = VGroup(person_icon(GOLD), T("One person", 39, GOLD)).arrange(RIGHT, buff=0.22)
        individual.move_to([0, 2.48, 0])
        a, b = [-2.98, 0.38, 0], [2.20, 0.38, 0]
        pair_dots = VGroup(Dot(a, radius=0.21, color=GREEN), Dot(b, radius=0.21, color=RED))
        pair_names = VGroup(label("Print", a[0], 1.12, GREEN), label("E-reader", b[0], 1.12, RED))
        span = polyline([(a[0], -0.10), (a[0], -0.63), (b[0], -0.63), (b[0], -0.10)], GOLD, 4)
        pair_shift = label("Paired shift", -0.39, -1.23, GOLD, 35)
        tag = scope_tag()
        self.at("each person's paired shift")
        self.play(FadeIn(pair), FadeIn(individual), FadeIn(pair_names), FadeIn(pair_dots),
                  Create(span), FadeIn(pair_shift), FadeIn(tag), run_time=0.56)
        self.at("one follow up")
        panels = TwoPanel("Bright daytime light", "Shorter evening reading", colors=(GOLD, GREY),
                          top=2.81, bottom=-1.76)
        self.remove(pair, individual, pair_names, pair_dots, span, pair_shift, tag)
        self.add(panels)
        self.at("no melatonin or sleep differences")
        outcome = caption("Follow-up: no melatonin or sleep differences", size=34)
        tablet_icon = tablet((1.35, 0, 0))
        book_icon = book((4.75, 0, 0))
        reading = panels.put(VGroup(tablet_icon, book_icon), "right")
        self.play(FadeIn(outcome), FadeIn(reading), run_time=0.86)
        self.at("shorter reading")
        self.play(tablet_icon[1].animate.set_fill(RED, opacity=0.96),
                  book_icon[:2].animate.set_fill(GREEN, opacity=0.64), run_time=0.65)
        self.at("bright daytime light")
        sun = Circle(radius=0.73, stroke_color=GOLD, fill_color=GOLD, fill_opacity=0.85)
        rays = VGroup(*[Line(a * 0.88, a * 1.21, color=GOLD, stroke_width=5)
                       for a in [rotate_vector(RIGHT, th) for th in np.arange(8) * TAU / 8]])
        daylight = panels.put(VGroup(sun, rays), "left")
        self.play(GrowFromCenter(daylight), run_time=1.12)
        self.at("the original protocol")
        original = TwoPanel("Original protocol", "Brief phone use", colors=(RED, GREY),
                            top=2.81, bottom=-2.35)
        self.play(FadeOut(panels), FadeOut(outcome), FadeOut(reading), FadeOut(daylight), run_time=0.37)
        self.play(FadeIn(original), run_time=0.58)
        device = tablet((-3.31, 0.43, 0), 1.11)
        nights = nightly_marks(-5.44, -1.18, -1.37, RED, height=0.51)
        self.play(FadeIn(device), LaggedStart(*[FadeIn(n) for n in nights], lag_ratio=0.22), run_time=1.03)
        self.at("from brief phone use")
        phone = tablet((2.58, 0.07, 0), 1.19, GREY, phone=True)
        question = label("?", 4.36, 0.11, GOLD, 97, weight=BOLD)
        self.play(FadeIn(phone), GrowFromCenter(question), run_time=0.95)
        self.finish()


class S10ReturnHandoff(SpokenScene):
    def construct(self):
        profile, scn, pineal, _, _ = brain()
        track = night_bar()
        tag = scope_tag()
        self.add(profile, track, tag)
        evidence = label("Measured evidence", 3.13, 2.35, GREEN, 43)
        self.at("measured evidence")
        self.play(FadeIn(evidence), run_time=0.70)
        self.at("tests sleep")
        self.play(LaggedStart(*[cycle[:2].animate.set_fill(opacity=1) for cycle in track[1:]], lag_ratio=0.14), run_time=1.18)
        self.at("dream and light")
        self.play(scn.animate.set_stroke(width=8), pineal.animate.set_stroke(width=8), run_time=0.65)
        small = plate(5.80, 1.73, (3.10, 0.64, 0), PURPLE, 0.30)
        left = Dot([1.42, 0.65, 0], color=PURPLE, radius=0.18)
        right = Dot([4.72, 0.65, 0], color=PURPLE, radius=0.18)
        shift = Arrow(left.get_right() + RIGHT * 0.13, right.get_left() + LEFT * 0.13, buff=0,
                      color=GOLD, stroke_width=5)
        onset_name = label("Melatonin onset", 3.10, 1.10, PURPLE, 31)
        self.play(FadeIn(small), GrowFromCenter(left), run_time=0.53)
        self.play(GrowArrow(shift), GrowFromCenter(right), FadeIn(onset_name), run_time=1.34)
        self.at("two open questions")
        self.play(FadeOut(evidence), FadeOut(small), FadeOut(left), FadeOut(right),
                  FadeOut(shift), FadeOut(onset_name), run_time=0.48)
        top = plate(6.15, 2.03, (3.22, 1.77, 0), TEAL, 0.29)
        bottom = plate(6.15, 1.52, (3.22, -0.10, 0), GREY, 0.28)
        self.play(DrawBorderThenFill(top), run_time=1.21)
        self.play(DrawBorderThenFill(bottom), run_time=1.18)
        self.at("non rem sleep lacks")
        teal = wave(0.79, 5.63, 1.42, color=TEAL, rem=False)
        self.play(Create(teal, rate_func=linear),
                  *[cycle[0].animate.set_fill(TEAL, opacity=0.66) for cycle in track[1:]],
                  *[cycle[1].animate.set_fill(ORANGE, opacity=0.16) for cycle in track[1:]],
                  run_time=2.22)
        self.at("what would people report")
        recall = label("NREM dream recall?", 3.22, 2.33, TEXT, 35)
        self.play(FadeIn(recall, shift=UP * 0.17), top.animate.set_fill(TEAL, opacity=0.48),
                  run_time=1.48)
        self.at("which stages might change")
        stages = label("Which stage might change?", 3.22, 0.17, TEXT, 31)
        self.play(FadeIn(stages, shift=UP * 0.17),
                  *[cycle[:2].animate.set_fill(opacity=1) for cycle in track[1:]],
                  run_time=1.33)
        self.at("evening e reader use")
        reader = tablet((3.22, -0.46, 0), scale=0.30)
        self.play(FadeIn(reader), run_time=0.75)
        self.finish()


class S11End(EndCard):
    LINE = "Measurements put sleep, dream, and light claims to the test."
