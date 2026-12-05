"""Reading a Sleep Experiment, chapter two of Sleep and the Daily Clock.

Colour map from chapter one: GOLD light and eye signals, TEAL daily clock,
ORANGE sleep pressure, PURPLE melatonin, GREEN alertness, and slate for the
bedroom and head. CORAL identifies screen reading and BLUE identifies print.
"""
import importlib.util
from pathlib import Path

from bp_parts import *
from bp_style import EndCard
from layout_check import Checker

# Share the actual drawings and melatonin model with chapter one.
chapter_spec = importlib.util.spec_from_file_location(
    "sleep_chapter_one", Path(__file__).resolve().parent.parent / "scenes.py"
)
chapter_one = importlib.util.module_from_spec(chapter_spec)
chapter_spec.loader.exec_module(chapter_one)

ORANGE = chapter_one.ORANGE
PURPLE = chapter_one.PURPLE
CORAL = chapter_one.CORAL
SLATE = chapter_one.SLATE
SLATE_DARK = chapter_one.SLATE_DARK
SLATE_LIGHT = chapter_one.SLATE_LIGHT
INK = chapter_one.INK
PURPLE_FILL = chapter_one.PURPLE_FILL
DAY = chapter_one.DAY

point = chapter_one.point
head_world = chapter_one.head_world
brain_clock = chapter_one.brain_clock
paper_book = chapter_one.paper_book
schematic = chapter_one.schematic

LANE_X = -3.00
LANE_Y = (1.35, -0.90)
GAUGE_X = 3.70
QUESTION = "Next morning: equal or groggier?"
CHOICES = ("equally alert", "groggier")


def label(text, x, y, color=TEXT, size=30):
    return T(text, size, color).move_to(point(x, y))


def panel(center, width, height, color=SLATE_LIGHT, fill=SLATE_DARK):
    return RoundedRectangle(
        corner_radius=0.18, width=width, height=height, stroke_color=color,
        stroke_width=3, fill_color=fill, fill_opacity=1,
    ).move_to(center)


def bedroom_bed():
    mattress = panel(point(-3.43, -2.64), 5.42, 0.79)
    bedhead = panel(point(-6.12, -2.45), 0.19, 1.37)
    pillow = panel(point(-5.30, -2.12), 1.30, 0.36, SLATE_LIGHT, SLATE)
    return VGroup(mattress, bedhead, pillow)


def phone(lit=True, center=(-5.88, -0.38, 0)):
    device = chapter_one.tablet(center=center, lit=lit)
    device[0].set_stroke(CORAL, width=4)
    return device


def bedside(asleep=False, lit=True):
    return bedroom_bed(), head_world(asleep=asleep), phone(lit)


def melatonin_axes(box=(1.10, 6.02, -2.11, 2.26), ticks=True):
    return Plot(
        box=box, xr=(10, DAY), yr=(0, 1),
        xticks=[(10, "Evening"), (24, "Night")] if ticks else [],
        stroke=2.5, size=28,
    )


def melatonin_curve(axes, light=0, end=DAY, opacity=1):
    fn = lambda hour: chapter_one.melatonin(hour, evening_light=light)
    trace = axes.curve(fn, x1=end, color=PURPLE, width=6, n=72, opacity=opacity)
    shade = Polygon(
        axes.pt(10, 0), *trace.get_start_anchors(), trace.get_end(), axes.pt(end, 0),
        stroke_width=0, fill_color=PURPLE_FILL, fill_opacity=0.88 * opacity,
    )
    return VGroup(shade, trace)


def opening_result(phase, light):
    axes = melatonin_axes()
    curve = always_redraw(lambda: melatonin_curve(axes, light.get_value()))
    bed, head, device = bedside()
    clock = brain_clock(phase, head.clock_at)
    return bed, head, device, clock, axes, curve


def bell(center):
    outline = ArcBetweenPoints(point(-0.40, -0.18), point(0.40, -0.18), angle=-PI,
                               color=CORAL, stroke_width=6)
    lip = Line(point(-0.42, -0.19), point(0.42, -0.19), color=CORAL, stroke_width=5)
    clapper = Dot(point(0, -0.33), radius=0.08, color=CORAL)
    return VGroup(outline, lip, clapper).move_to(center)


def alert_path(device, head):
    start = device.get_right() + UP * 0.23
    end = head.eye_at + point(-0.43, 0.97)
    return CubicBezier(start, start + point(0.72, 1.20), end + point(-0.53, 0.74), end,
                       stroke_color=CORAL, stroke_width=5)


def phone_light_path(head):
    return CubicBezier(
        point(-5.53, -0.57), point(-4.58, -0.51), point(-4.84, -0.15),
        head.eye_at + LEFT * 0.42, stroke_color=GOLD, stroke_width=5,
    )


def phone_paths_key():
    cards = VGroup()
    for word, y, color in (("Light", 1.15, GOLD), ("Alerts", -0.77, CORAL)):
        frame = panel(point(3.59, y), 4.10, 1.29, color)
        frame.set_fill(color, opacity=0.27)
        cards.add(VGroup(frame, label(word, 3.59, y, TEXT, 40)))
    return cards


def sample_drop(center):
    drop = chapter_one.bezier(
        (0, 0.18),
        [((0.07, 0.07), (0.16, 0.00), (0.16, -0.07)),
         ((0.16, -0.25), (-0.16, -0.25), (-0.16, -0.07)),
         ((-0.16, 0.00), (-0.07, 0.07), (0, 0.18))],
        stroke_width=0, fill_color=PURPLE, fill_opacity=1,
    )
    return drop.move_to(center)


def reading_icon(index, center):
    if index == 0:
        return phone(center=center)
    book = paper_book(center).scale(0.88)
    book[0].set_stroke(BLUE, width=4)
    lamp = chapter_one.lamp().scale(0.28).move_to(center + point(0.96, 0.19))
    lamp[0].set_fill(opacity=0.14)
    return VGroup(book, lamp)


def reading_lane(index, detail=True):
    y = LANE_Y[index]
    text_x = -2.35
    color = (CORAL, BLUE)[index]
    frame = panel(point(LANE_X, y), 6.50, 1.98, color)
    word = ("Screen", "Book")[index]
    text = label(word, text_x, y + (0.31 if detail else 0), color, 36)
    device = reading_icon(index, point(-5.10, y)).scale(0.75)
    group = VGroup(frame, text, device)
    group.frame, group.heading = frame, text
    if detail:
        group.add(label("about 4 hours", text_x, y - 0.35))
    return group


def lock_icon(center):
    hasp = Arc(radius=0.14, angle=PI, arc_center=center + UP * 0.045,
               color=TEAL, stroke_width=3)
    body = RoundedRectangle(
        width=0.40, height=0.23, corner_radius=0.045, color=TEAL,
        stroke_width=2.5, fill_color=TEAL, fill_opacity=1,
    ).move_to(center + DOWN * 0.065)
    return VGroup(hasp, body)


def sleep_schedule(active=False):
    track = panel(point(LANE_X, -2.73), 6.50, 0.81, TEAL, INK)
    if active:
        track.set_fill(chapter_one.TEAL_FILL, opacity=1)
    time = label("10:00 p.m. to 6:00 a.m.", -2.83, -2.73, TEAL if not active else TEXT, 31)
    return VGroup(track, lock_icon(point(-5.50, -2.73)), time)


def lab_profile(phase):
    head = head_world(zoom=0.76, dark=True)
    offset = point(5.78, 1.05)
    head.shift(offset)
    clock = brain_clock(phase, head.clock_at + offset, radius=0.62)
    return VGroup(head, clock)


def timing_readout(name, color, y):
    return Readout([(name, lambda: "—", "{}", color)], at=point(GAUGE_X, y),
                   size=28, pad=0.19, color=color)


def timing_measurements():
    return VGroup(timing_readout("Melatonin start", PURPLE, -1.77),
                  timing_readout("Sleep latency", ORANGE, -2.62))


def result_lane(index):
    color = (CORAL, BLUE)[index]
    y = LANE_Y[index]
    frame = panel(point(LANE_X, y), 6.50, 1.98, color)
    name = label(("Screen", "Book")[index], -5.13, y + 0.49, color, 31)
    return VGroup(frame, name)


def alertness_gauge(index, level):
    y = LANE_Y[index]
    base = panel(point(GAUGE_X, y), 4.50, 0.88, (CORAL, BLUE)[index], SLATE_DARK)

    def fill():
        width = 4.14 * level.get_value()
        if width < 0.01:
            return VMobject()
        return RoundedRectangle(
            corner_radius=min(0.14, width / 2), width=width, height=0.57,
            stroke_width=0, fill_color=GREEN, fill_opacity=1,
        ).move_to(point(GAUGE_X - 2.07 + width / 2, y))

    return VGroup(base, always_redraw(fill))


def morning_card():
    card = question_card(
        QUESTION, CHOICES, y=3.06, size=42, max_w=12, chip_size=32,
        chips_at=point(GAUGE_X, -2.61),
    )
    for choice in card.chips:
        choice[0].stretch_to_fit_width(max(2.60, choice[1].width + 0.47)).stretch_to_fit_height(0.76)
        choice[0].set_fill(SLATE_LIGHT, opacity=0.68)
    card.chips.arrange(RIGHT, buff=0.28).move_to(point(GAUGE_X, -2.60))
    return card


def similar_sleep():
    return label("Similar total sleep time", LANE_X, -3.48, TEXT, 28)


def prediction(levels=None):
    levels = levels or (ValueTracker(0), ValueTracker(0))
    gauges = VGroup(*(alertness_gauge(i, level) for i, level in enumerate(levels)))
    sun = chapter_one.solar_symbol().scale(1.06).move_to(point(5.48, 2.38))
    return (VGroup(reading_lane(0, detail=False), reading_lane(1, detail=False)),
            sleep_schedule(active=True), similar_sleep(), gauges, sun, morning_card())


def followup_rows():
    entries = [
        ("✓", "Melatonin lower", PURPLE),
        ("✓", "Clock shifted later", TEAL),
        ("✓", "Later chosen bedtime", TEAL),
        ("✓", "Morning groggier", GREEN),
        ("?", "Sleep latency unclear", GREY),
    ]
    return Ledger(entries, top_left=(1.46, 1.30), row_h=0.76,
                  key_w=0.70, width=4.70, size=29)


class S00LinkAndHook(SpokenScene, TitleCard):
    LESSON = "Sleep and the Daily Clock"
    TITLE = "Reading a Sleep Experiment"

    def construct(self):
        phase = ValueTracker(17)
        light = ValueTracker(0)
        bed, head, device, clock, axes, curve = opening_result(phase, light)
        question = label("?", -5.77, 1.83, GOLD, 94)
        beam = chapter_one.light_rays(device.get_right() + LEFT * 0.11, head.eye_at)
        _, eye_path = chapter_one.receptor_path(head)
        reference = melatonin_curve(axes, opacity=0.27).set_z_index(-1)
        device[1].set_fill(GOLD, opacity=0.46)
        tag = schematic()
        self.add(bed, head, device, question, tag)
        self.at("is screen light")
        self.play(Indicate(question, color=GOLD, scale_factor=1.15), run_time=1.35)
        self.at("late night phone")
        self.play(FadeIn(beam), device[1].animate.set_fill(GOLD, opacity=0.93), run_time=1.42)
        self.at("daily light sets")
        self.play(Create(eye_path), run_time=0.55)
        self.play(FadeIn(clock), chapter_one.traveling_signal(eye_path, GOLD, count=3, run_time=1.23),
                  phase.animate.set_value(19), run_time=1.25)
        self.at("bright evening light")
        self.play(FadeOut(eye_path), FadeIn(axes), FadeIn(curve), run_time=0.64)
        self.add(reference)
        self.play(light.animate.set_value(1), run_time=1.60)
        self.at("nighttime signal")
        hormone = label("Melatonin", 3.60, 2.59, PURPLE, 34)
        self.play(FadeIn(hormone), run_time=0.58)
        self.at("everyday habits tangle")
        self.play(FadeOut(beam), FadeOut(hormone), FadeOut(reference), run_time=0.68)
        self.at("scientists test light")
        self.play(Indicate(question, color=GOLD, scale_factor=1.22), run_time=1.28)
        self.finish()


class S01Title(TitleCard):
    LESSON = S00LinkAndHook.LESSON
    TITLE = S00LinkAndHook.TITLE

    def construct(self):
        phase = ValueTracker(19)
        bed, head, device, clock, axes, curve = opening_result(phase, ValueTracker(1))
        question = label("?", -5.77, 1.83, GOLD, 94)
        title = T(self.TITLE.replace("Sleep ", "Sleep\n"), 48, font=TITLE_FONT,
                  line_spacing=0.95).move_to(point(3.66, 1.72))
        rule = Line(point(2.45, 0.72), point(4.87, 0.72), color=GOLD, stroke_width=4)
        self.add(bed, head, device, clock, axes, curve, question, schematic(), title)
        self.play(GrowFromCenter(rule), phase.animate.set_value(19.85),
                  Indicate(question, scale_factor=1.06, color=GOLD),
                  run_time=1.8)
        self.wait(0.2)


class S02EverydayTangle(SpokenScene):
    def construct(self):
        bed, head, device = bedside(asleep=True)
        head[0].set_fill(SLATE_DARK)
        head.brain.set_fill("#35475F")
        clock = brain_clock(ValueTracker(19.85), head.clock_at)
        beam = chapter_one.light_rays(device.get_right() + LEFT * 0.11, head.eye_at)
        muted = phone(lit=False)
        ring = bell(point(-5.84, 1.36))
        alert = alert_path(device, head)
        light_path = phone_light_path(head)
        key = phone_paths_key()
        key[0][0].set_fill(GOLD, opacity=0.43)
        key[1][0].set_fill(CORAL, opacity=0.43)
        device[1].set_fill(GOLD, opacity=0.52)
        self.add(bed, head, device, clock, schematic())
        self.at("bright light is")
        self.play(FadeIn(beam), device[1].animate.set_fill(GOLD, opacity=0.93), run_time=0.76)
        self.play(FadeIn(key[0]), run_time=0.81)
        self.at("take nighttime alerts")
        self.play(FadeOut(beam), Transform(device, muted), FadeIn(ring), run_time=0.78)
        self.play(FadeIn(key[1]), Indicate(ring, color=CORAL, scale_factor=1.22), run_time=1.14)
        self.at("phone can interrupt")
        self.play(Create(alert), run_time=1.13)
        self.at("by waking someone")
        awake = head_world()
        self.play(ReplacementTransform(head[2], awake[2]), head[0].animate.set_fill(SLATE),
                  head.brain.animate.set_fill(awake.brain.get_fill_color()), run_time=1.15)
        self.at("already fallen asleep")
        self.play(key[1][0].animate.set_fill(CORAL, opacity=0.61), run_time=1.10)
        self.at("mostly find small links")
        self.play(ReplacementTransform(ring, light_path),
                  key[0][0].animate.set_fill(GOLD, opacity=0.27),
                  key[1][0].animate.set_fill(CORAL, opacity=0.27), run_time=1.38)
        self.finish()


class S03MeasuringSleep(SpokenScene):
    def construct(self):
        bed, head, device = bedside(lit=False)
        phase = ValueTracker(19.85)
        clock = brain_clock(phase, head.clock_at)
        alert = alert_path(device, head)
        light_path = phone_light_path(head)
        key = phone_paths_key()
        dim_lamp = chapter_one.lamp().scale(0.38).move_to(point(-5.73, 1.31))
        lamp_off = chapter_one.lamp(lit=False).scale(0.38).move_to(point(-5.73, 1.31))
        timer = ValueTracker(0)
        timer_center = point(2.90, -1.88)
        timer_box = panel(point(2.90, -1.84), 3.58, 2.83, SLATE_LIGHT)
        elapsed_sector = always_redraw(lambda: Sector(
            radius=1.14, start_angle=PI, angle=-PI * max(0.001, timer.get_value()),
            arc_center=timer_center, fill_color=ORANGE, fill_opacity=0.51, stroke_width=0,
        ))
        clock_face = dial(timer, center=timer_center, radius=1.22,
                          label="", color=ORANGE, fmt="{:.0f} min", scale=15, size=35)
        timer_label = label("Sleep latency", 2.90, -2.85, ORANGE, 32)
        axes = melatonin_axes(box=(1.04, 6.10, 0.12, 2.39), ticks=False)
        trace_hour = ValueTracker(10.05)
        trace = always_redraw(lambda: melatonin_curve(axes, end=trace_hour.get_value()))
        self.add(bed, head, device, clock, alert, light_path, key, schematic())
        self.at("to track timing")
        self.play(FadeOut(VGroup(alert, light_path, device, key)), run_time=0.68)
        self.play(FadeIn(timer_box), run_time=0.75)
        self.play(FadeIn(dim_lamp), FadeIn(clock_face), run_time=1.32)
        self.add(elapsed_sector)
        self.bring_to_front(clock_face)
        self.at("sleep latency is")
        self.play(FadeIn(timer_label), timer_box.animate.set_fill("#3B363C"), run_time=0.82)
        self.at("fall asleep after")
        self.play(Indicate(clock_face[0], color=ORANGE, scale_factor=1), run_time=0.77)
        self.at("lights go out")
        self.play(Transform(dim_lamp, lamp_off),
                  head[0].animate.set_fill(SLATE_DARK),
                  head.brain.animate.set_fill("#35475F"), run_time=0.87)
        self.at("minutes awake means")
        self.play(timer.animate.set_value(1), run_time=1.62, rate_func=linear)
        self.play(ReplacementTransform(head[2], head_world(asleep=True)[2]), run_time=0.68)
        self.at("in dim light")
        plot_field = panel(point(3.55, 1.51), 5.58, 3.09, SLATE_DARK, INK)
        self.play(FadeIn(plot_field), FadeIn(axes), run_time=0.63)
        self.add(trace)
        self.at("saliva or blood")
        hours = [13, 16.5, 20, 23.5]
        drops = [
            sample_drop(axes.pt(h, chapter_one.melatonin(h)) + UP * 0.32)
            for h in hours
        ]
        self.play(LaggedStart(*(FadeIn(d) for d in drops[:2]), lag_ratio=0.58),
                  trace_hour.animate.set_value(17), run_time=1.69, rate_func=linear)
        self.at("melatonin starts rising")
        hormone = label("Dim-light melatonin", 3.59, 2.71, PURPLE, 32)
        self.play(FadeIn(hormone), LaggedStart(*(FadeIn(d) for d in drops[2:]), lag_ratio=0.72),
                  trace_hour.animate.set_value(DAY), run_time=2.02, rate_func=linear)
        self.at("that rise marks")
        start = axes.pt(16.5, chapter_one.melatonin(16.5))
        base = point(start[0], 0.26)
        pin = DashedLine(start, base, color=TEAL, stroke_width=4, dash_length=0.10)
        link = DashedLine(base, point(head.clock_at[0] + 0.81, head.clock_at[1]),
                          color=TEAL, stroke_width=3, dash_length=0.14)
        clock_ring = Circle(radius=0.81, color=TEAL, stroke_width=4).move_to(head.clock_at)
        self.play(Create(pin), run_time=0.42)
        self.play(Create(link), run_time=0.88)
        self.play(Create(clock_ring), phase.animate.set_value(21), run_time=0.73)
        self.finish()


class S04ChangDesign(SpokenScene):
    def construct(self):
        profile = lab_profile(ValueTracker(21))
        screen = reading_lane(0)
        book = reading_lane(1)
        cohort = VGroup(*(Dot(radius=0.17, color=TEXT) for _ in range(12)))
        cohort.arrange_in_grid(rows=3, cols=4, buff=(0.41, 0.34)).move_to(point(LANE_X, 0.72))
        adults = label("12 healthy young adults", LANE_X, -0.65, TEXT, 34)
        count = label("5 evenings per setup", LANE_X, 3.03, TEXT, 34)
        schedule = sleep_schedule()
        fixed = label("8-hour schedule fixed", LANE_X, -3.48, TEAL, 28)
        measures = timing_measurements()
        self.add(profile, schematic())
        self.at("in one lab study")
        self.play(FadeIn(cohort, lag_ratio=0.095), run_time=1.73)
        self.at("healthy young adults")
        self.play(FadeIn(adults), run_time=0.70)
        self.at("completed two five")
        self.play(FadeOut(VGroup(adults, cohort)), run_time=0.53)
        self.play(Create(screen.frame), Create(book.frame), run_time=1.10)
        self.play(FadeIn(count), run_time=0.55)
        self.at("they read a bright")
        self.play(FadeIn(screen[2]), run_time=0.53)
        glow = SurroundingRectangle(screen[2], color=GOLD, buff=0.11,
                                    corner_radius=0.18, stroke_width=4)
        self.play(Create(glow), run_time=0.38)
        self.at("for about four hours")
        self.play(FadeOut(glow), FadeIn(VGroup(screen.heading, screen[3])), run_time=1.12)
        self.at("in the other")
        self.play(FadeIn(book[2]), run_time=1.22)
        self.at("printed book in")
        self.play(FadeIn(VGroup(book.heading, book[3])), run_time=0.96)
        self.at("both kept reading time")
        self.play(FadeIn(schedule[0]), FadeIn(schedule[2]), run_time=1.10)
        self.at("schedule fixed")
        self.play(FadeIn(schedule[1]), FadeIn(fixed), FadeIn(measures), run_time=1.12)
        self.finish()


class S05ChangResults(SpokenScene):
    def construct(self):
        profile, measures = lab_profile(ValueTracker(21)), timing_measurements()
        screen, book = reading_lane(0), reading_lane(1)
        schedule = sleep_schedule()
        fixed = label("8-hour schedule fixed", LANE_X, -3.48, TEAL, 28)
        count = label("5 evenings per setup", LANE_X, 3.03, TEXT, 34)
        sample = label("11 adults", LANE_X, 3.03, TEXT, 34)
        screen_result, book_result = result_lane(0), result_lane(1)
        self.add(profile, measures, screen, book, schedule, fixed, count, schematic())
        self.at("across 11 adults")
        self.play(swap(count, sample), FadeOut(VGroup(screen[1], screen[2], screen[3],
                                                     book[1], book[2], book[3])),
                  FadeOut(measures), run_time=0.78)
        self.play(FadeIn(screen_result[1]), FadeIn(book_result[1]), run_time=0.58)
        night_name = label("Night 5", -3.73, 0.67, TEXT, 28)
        ref_name = label("Next evening", -1.27, 0.67, TEXT, 28)
        floor = 0.96
        # The screen result is 55.1% lower than its own dim-light reference.
        screen_level = 1 - 0.551
        night = Rectangle(width=1.32, height=1.14 * screen_level, stroke_width=0,
                          fill_color=PURPLE, fill_opacity=1)
        night.move_to(point(-3.73, floor + night.height / 2))
        ref = Rectangle(width=1.32, height=1.14, color=PURPLE, stroke_width=3,
                        fill_color=PURPLE, fill_opacity=0.64)
        ref.move_to(point(-1.27, floor + ref.height / 2))
        self.at("melatonin was lower")
        hormone = label("Evening melatonin", GAUGE_X, -1.89, PURPLE, 32)
        self.play(GrowFromEdge(night, DOWN), FadeIn(night_name), FadeIn(hormone), run_time=1.36)
        self.at("dim light the next")
        self.play(GrowFromEdge(ref, DOWN), FadeIn(ref_name), run_time=1.44)
        self.at("the same comparison")
        categories = label("Night 5  /  Next evening", -2.08, -0.56, PURPLE, 29)
        self.play(FadeIn(categories), run_time=0.86)
        self.at("no clear drop")
        note = label("No clear drop", -2.08, -1.24, TEXT, 34)
        self.play(FadeIn(note), book.frame.animate.set_fill("#35394F", opacity=1),
                  run_time=1.16)
        self.at("a fair comparison")
        self.play(FadeOut(VGroup(night, ref, night_name, ref_name, categories, note, sample, fixed, hormone)),
                  book.frame.animate.set_fill(SLATE_DARK, opacity=1), run_time=0.80)
        self.play(FadeIn(measures[0]), run_time=1.10)
        self.at("under the conditions")
        self.play(FadeIn(measures[1]), run_time=1.42)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        lanes, schedule, total, gauges, sun, card = prediction()
        old_schedule = sleep_schedule()
        old_names = VGroup(result_lane(0)[1], result_lane(1)[1])
        profile, measures = lab_profile(ValueTracker(21)), timing_measurements()
        self.add(*(lane.frame for lane in lanes), old_names, old_schedule, profile, measures, schematic())
        self.at("now test your intuition")
        self.play(FadeOut(VGroup(profile, measures, old_names)), run_time=0.70)
        self.play(FadeIn(VGroup(*(m for lane in lanes for m in lane[1:]))), run_time=1.15)
        self.at("both sleep windows")
        self.play(Transform(old_schedule[0], schedule[0]),
                  old_schedule[2].animate.set_color(TEXT), run_time=1.28)
        self.at("10 p m")
        self.play(Indicate(old_schedule[1], color=TEXT, scale_factor=1), run_time=1.42)
        self.at("total sleep time")
        self.play(FadeIn(total), run_time=0.77)
        self.play(LaggedStart(*(Create(g[0]) for g in gauges), lag_ratio=0.62), run_time=2.20)
        self.at("after the glowing screen")
        self.play(FadeIn(sun, shift=DOWN * 0.20), run_time=0.80)
        self.at("did adults feel")
        self.play(FadeIn(card.question), run_time=0.74)
        self.at("equally alert the")
        self.play(FadeIn(card.chips[0]), run_time=0.62)
        self.at("or groggier")
        option_box, option_word = card.chips[1]
        self.play(FadeIn(option_box, run_time=2.07, rate_func=lambda t: t ** 4),
                  FadeIn(option_word, run_time=0.54))
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*prediction(), schematic())
        checker = Checker(self)
        checker.sample()
        self.wait(4.5)
        checker.flush()


class S08Reveal(SpokenScene):
    def construct(self):
        levels = [ValueTracker(0), ValueTracker(0)]
        lanes, schedule, total, gauges, sun, card = prediction(levels)
        report = label("Reported morning alertness", GAUGE_X, 3.04, GREEN, 34)
        tag = schematic()
        card.chips[1][0].set_stroke(CORAL).set_fill(CORAL, opacity=1)
        card.chips[1][1].set_color(INK)
        self.add(lanes, schedule, total, gauges, sun, card, tag)
        self.at("grogier after the")
        self.play(levels[0].animate.set_value(0.35), levels[1].animate.set_value(0.78),
                  run_time=1.70, rate_func=linear)
        self.at("that was their report")
        self.play(swap(card.question, report), FadeOut(card.chips), run_time=0.70)
        self.at("total sleep time was")
        self.play(Indicate(schedule[0], color=TEAL, scale_factor=1), run_time=1.63)
        self.at("felt less sleepy")
        night_frame = panel(point(GAUGE_X, 0.28), 4.70, 3.60, CORAL)
        moon = chapter_one.lunar_symbol().scale(2.0).move_to(point(GAUGE_X, 0.88))
        bedtime = label("Less sleepy\nat bedtime", GAUGE_X, -0.67, CORAL, 34)
        night = VGroup(night_frame, moon, bedtime)
        self.play(FadeOut(VGroup(gauges, sun, report)), run_time=0.45)
        self.play(FadeIn(night), run_time=1.24)
        self.at("yet struggled more")
        lower = SurroundingRectangle(gauges[0][0], color=GREEN, corner_radius=0.20,
                                     buff=0.11, stroke_width=4)
        self.play(FadeOut(night), run_time=0.43)
        self.play(FadeIn(VGroup(gauges, sun, report)), Create(lower), run_time=1.82)
        self.finish()


class S09FollowupStudy(SpokenScene):
    def construct(self):
        phase = ValueTracker(21)
        head = head_world(dark=True)
        clock = brain_clock(phase, head.clock_at)
        tablet = phone()
        pane = panel(point(3.60, -0.04), 5.44, 5.15, SLATE_LIGHT)
        heading = label("Tablet follow-up", 3.60, 2.06, TEXT, 38)
        ledger = followup_rows()
        highlights = VGroup(*(
            panel(point(3.70, 1.30 - 0.76 * i), 5.02, 0.57, color)
            .set_stroke(width=0).set_fill(color, opacity=0.28)
            for i, color in enumerate((PURPLE, TEAL, TEAL, GREEN, GREY))
        ))
        tag = schematic()
        self.add(head, clock, tag)
        self.at("one study alone")
        self.play(FadeIn(pane), run_time=1.40)
        self.at("small tablet follow up")
        self.play(FadeIn(tablet), FadeIn(heading), run_time=1.20)
        self.at("lower melatonin")
        self.play(FadeIn(highlights[0]), ledger.reveal(0), run_time=0.87)
        self.at("later clock timing")
        self.play(FadeIn(highlights[1]), ledger.reveal(1),
                  phase.animate.set_value(22.6), run_time=1.12)
        self.at("later chosen bedtimes")
        self.play(FadeIn(highlights[2]), ledger.reveal(2), run_time=1.04)
        self.at("lower morning alertness")
        self.play(FadeIn(highlights[3]), ledger.reveal(3), run_time=1.12)
        self.at("yet sleep latency")
        self.play(FadeIn(highlights[4]), ledger.reveal(4), run_time=0.90)
        self.at("not clearly differ")
        self.play(Indicate(ledger.rows[4][0], color=TEXT, scale_factor=1.12), run_time=0.85)
        self.finish()


def variation_picture():
    axes = Plot(box=(-6.23, -0.64, -2.46, 2.04), xr=(0, 9), yr=(-2.3, 2.3), stroke=2.5)
    # Illustrative deviations around a schematic mean. No study participant data.
    deviations = [-1.08, 0.94, -0.51, 1.43, 0.24, -1.54, 0.66, -0.14]
    deviations = np.array(deviations) - np.mean(deviations)
    dots = VGroup(*(Dot(axes.pt(i, 0), radius=0.15, color=GREEN) for i in range(1, 9)))
    spread = VGroup(*(Dot(axes.pt(i, dv), radius=0.15, color=GREEN)
                      for i, dv in enumerate(deviations, 1)))
    mean_line = axes.hline(0, color=GREEN, dashed=False)
    bar = RoundedRectangle(width=5.15, height=0.73, corner_radius=0.16,
                           stroke_width=0, fill_color=GREEN, fill_opacity=1).move_to(axes.pt(4.5, 0))
    return axes, bar, mean_line, dots, spread


class S10LabLimits(SpokenScene):
    def construct(self):
        axes, bar, mean, dots, spread = variation_picture()
        tag = schematic()
        average = label("Group average", -3.43, 2.70, GREEN, 36)
        vary = label("People vary", -3.43, 2.70, GREEN, 36)
        head = lab_profile(ValueTracker(22.6))
        self.add(axes, head, tag)
        self.at("lab limits matter")
        self.play(GrowFromCenter(bar), run_time=1.35)
        self.play(FadeIn(average), run_time=0.70)
        self.at("group averages hide")
        self.play(ReplacementTransform(bar, mean), FadeIn(dots), run_time=0.78)
        self.at("variation from person")
        self.play(Transform(dots, spread), swap(average, vary), run_time=1.75)
        self.at("adults read on")
        comparison = TwoPanel("Sleep lab", "Home bedroom", colors=(CORAL, SLATE_LIGHT),
                              top=2.72, bottom=-2.68, size=34)
        comparison.right_head.set_color(TEXT)
        for frame in (comparison.left_frame, comparison.right_frame):
            frame.set_fill(SLATE_DARK, opacity=1).set_stroke(width=4)
        screen = phone(center=point(-3.26, 0.53)).scale(1.28)
        home = VGroup(bedroom_bed(), head_world(asleep=True, dark=True), phone(lit=False))
        home.scale(0.57).move_to(point(3.22, 0.28))
        dose = label("About 4 hours nightly", -3.30, -1.07, GOLD, 31)
        nights = VGroup(*(RoundedRectangle(
            width=0.65, height=0.34, corner_radius=0.08, color=CORAL,
            fill_color=CORAL, fill_opacity=0.53, stroke_width=2,
        ) for _ in range(5))).arrange(RIGHT, buff=0.14).move_to(point(-3.30, -1.65))
        count = label("12 adults · 5 evenings", -3.30, -2.22, TEXT, 29)
        short = label("Brief home use", 3.27, -1.68, TEXT, 33)
        self.play(FadeOut(vary), run_time=0.34)
        self.play(FadeOut(VGroup(axes, mean, dots)), FadeIn(comparison.left_frame),
                  FadeIn(comparison.left_head), FadeIn(screen), run_time=1.08)
        self.at("about four hours")
        self.play(FadeIn(dose), run_time=1.13)
        self.at("for five evenings")
        self.play(LaggedStart(*(GrowFromCenter(n) for n in nights), lag_ratio=0.62),
                  FadeIn(count), run_time=1.80)
        self.at("that setup cannot")
        self.play(FadeOut(head), run_time=0.43)
        self.at("cannot predict brief")
        self.play(FadeIn(comparison.right_frame), FadeIn(comparison.right_head),
                  FadeIn(home), FadeIn(short), run_time=0.80)
        self.finish()


def preview_table():
    x0, x1 = 0.63, 6.50
    frame = panel(point((x0 + x1) / 2, 0.05), x1 - x0, 4.10)
    headings = VGroup(
        label("Book", 2.57, 1.44, BLUE, 28),
        label("Screen", 3.75, 1.44, CORAL, 28),
        label("Difference", 5.49, 1.44, TEXT, 28),
    )
    rules = VGroup(*(Line(point(x0 + 0.18, y), point(x1 - 0.18, y),
                          color=SLATE_LIGHT, stroke_width=2) for y in (1.03, -0.22)))
    rows = VGroup(
        label("Clock\ntiming", 1.37, 0.42, TEAL, 29),
        label("Sleep\nlatency", 1.37, -0.88, ORANGE, 29),
    )
    slots = VGroup(*(
        panel(point(x, y), w, 0.49, SLATE_LIGHT, INK)
        for y in (0.42, -0.88)
        for x, w in [(2.57, 0.86), (3.75, 1.00), (5.49, 1.41)]
    ))
    return frame, headings, rules, rows, slots


def clipboard(center):
    page = panel(center, 0.69, 0.85, TEAL, INK)
    clip = RoundedRectangle(width=0.36, height=0.16, corner_radius=0.055,
                            stroke_width=0, fill_color=TEAL, fill_opacity=1)
    clip.move_to(center + UP * 0.39)
    lines = VGroup(*(Line(center + point(-0.19, y), center + point(0.19, y),
                          color=TEAL, stroke_width=2.8) for y in (0.10, -0.08, -0.26)))
    return VGroup(page, clip, lines)


class S11ReturnHandoff(SpokenScene):
    def construct(self):
        lanes = VGroup(reading_lane(0, detail=False), reading_lane(1, detail=False))
        schedule = sleep_schedule(active=True)
        phase = ValueTracker(21)
        clock = brain_clock(phase, point(3.70, 1.55), radius=0.85)
        axes = melatonin_axes(box=(1.17, 6.02, -2.40, 0.29))
        hour = ValueTracker(10.05)
        wave = always_redraw(lambda: melatonin_curve(axes, end=hour.get_value()))
        tag = schematic()
        frame, headings, rules, rows, slots = preview_table()
        plan = clipboard(point(4.72, -2.70))
        plan_words = label("Plan a fair test", 2.83, -2.70, TEAL, 30)
        self.add(*(lane.frame for lane in lanes), tag)
        self.at("strong sleep evidence")
        self.play(LaggedStart(*(FadeIn(VGroup(*lane[1:])) for lane in lanes), lag_ratio=0.48),
                  run_time=2.32)
        self.at("and honest limits")
        self.play(FadeIn(schedule), run_time=1.10)
        self.at("a lab result")
        self.play(FadeIn(clock), Create(axes.axes), FadeIn(axes.tick_labels), run_time=1.12)
        self.add(axes.ticks, wave)
        self.play(hour.animate.set_value(20), phase.animate.set_value(22.5),
                  run_time=1.20, rate_func=linear)
        self.at("conditions the researchers")
        self.play(Indicate(schedule[0], color=TEAL, scale_factor=1),
                  hour.animate.set_value(DAY), run_time=1.42)
        self.at("next read the")
        self.play(FadeOut(VGroup(axes, wave, clock)), run_time=0.42)
        self.play(FadeIn(frame), Create(rules), FadeIn(headings), run_time=0.84)
        self.play(LaggedStart(FadeIn(rows[0]), FadeIn(VGroup(*slots[:3])),
                              FadeIn(rows[1]), FadeIn(VGroup(*slots[3:])), lag_ratio=0.28),
                  run_time=1.28)
        self.at("plan a fair test")
        self.play(DrawBorderThenFill(plan[0]), FadeIn(plan[1]), Create(plan[2]), run_time=0.80)
        self.play(FadeIn(plan_words), run_time=0.66)
        self.finish()


class S12End(EndCard):
    LINE = "Fair comparisons show what evening screens can do under tested conditions."
