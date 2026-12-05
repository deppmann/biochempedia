"""Changing Cues and Reading Phone Logs.

Colour map: TEAL homework, WHITE place marker, GOLD limited attention and
the median highlight, ORANGE phone and alerts, PURPLE feed, RED autoplay,
BLUE recorded data, GREEN cue changes and fair tests.
"""
from bp_parts import *

ORANGE = "#FF862F"
PURPLE = "#A888E0"
DESK_FILL = "#253644"
LOG_FILL = "#203B4E"
PHONE_FILL = "#423026"
GREEN_FILL = "#2C4739"
INK = "#15212D"

LESSON_TITLE = "Screens, Algorithms and Attention"
CHAPTER_TITLE = "Changing Cues and Reading Phone Logs"
SORT_VALUES = (1, 2, 2, 3, 12)
SCHOOL_SHARE = 23
OVERNIGHT_SHARE = 5

NEAR_PHONE = (4.45, -0.58, 0)
SETTINGS_PHONE = (2.65, -0.58, 0)
FAR_PHONE = (5.08, -0.58, 0)
LOG_PHONE = (-3.8, -0.12, 0)


def panel(w, h, where, color, fill, radius=0.2):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius,
        stroke_color=color, stroke_width=2.5,
        fill_color=fill, fill_opacity=1,
    ).move_to(where)


def desk_surface():
    return panel(12.55, 4.85, (0, -0.50, 0), GREY, DESK_FILL)


def task_track(index=3):
    tiles = VGroup(*[
        panel(0.68, 0.93, (-5.48 + 0.86 * i, -0.36, 0), TEAL, "#28545C", 0.13)
        for i in range(7)
    ])
    marker = Dot(tiles[index].get_center(), radius=0.16, color=WHITE)
    name = T("Steps 1 to 7", 30, TEAL).move_to((-2.90, -1.25, 0))
    return tiles, marker, name


def attention_bar(task_share=0.84):
    """A schematic allocation, with the fill clipped geometrically to the rail."""
    width = 6.15
    rail = panel(width, 0.40, (-1.1, 2.30, 0), GOLD, INK, 0.12)
    fill_w = (width - 0.24) * task_share
    fill = RoundedRectangle(
        width=fill_w, height=0.21, corner_radius=0.09, stroke_width=0,
        fill_color=GOLD, fill_opacity=0.88,
    ).move_to(rail.get_left() + RIGHT * (0.12 + fill_w / 2))
    label = T("Limited attention", 28, GOLD).move_to((-1.1, 2.83, 0))
    return rail, fill, label


def phone(where=NEAR_PHONE, height=4.05, color=ORANGE, back=False):
    w = 0.54 * height
    body_fill = PHONE_FILL if color == ORANGE else LOG_FILL
    body = panel(w, height, where, color, body_fill, 0.21)
    if back:
        camera = Dot(body.get_corner(UL) + RIGHT * 0.38 + DOWN * 0.38,
                     radius=0.13, color=color)
        return VGroup(body, camera)
    screen = panel(w - 0.30, height - 0.66, where, color, INK, 0.12)
    screen.set_stroke(opacity=0.40)
    speaker = Line(LEFT * 0.19, RIGHT * 0.19, color=color, stroke_width=3)
    speaker.move_to(body.get_top() + DOWN * 0.17)
    return VGroup(body, screen, speaker)


def bell(where, color=GREEN, scale=1.0, muted=False):
    dome = Arc(radius=0.43, start_angle=0, angle=PI, color=color, stroke_width=6)
    skirt = VMobject(stroke_color=color, stroke_width=6).set_points_as_corners(
        [(-0.43, 0, 0), (-0.53, -0.24, 0), (0.53, -0.24, 0), (0.43, 0, 0)]
    )
    clapper = Dot((0, -0.41, 0), radius=0.075, color=color)
    icon = VGroup(dome, skirt, clapper)
    if muted:
        icon.add(Line((-0.70, 0.57, 0), (0.70, -0.55, 0), color=color, stroke_width=6))
    return icon.scale(scale).move_to(where)


def toggle(where, enabled=False):
    color = GREEN if enabled else GREY
    rail = panel(1.05, 0.48, where, color, GREEN_FILL if enabled else INK, 0.22)
    knob = Dot(rail.get_center() + RIGHT * (0.27 if enabled else -0.27),
               radius=0.15, color=color)
    return VGroup(rail, knob)


def feed(where=NEAR_PHONE):
    cards = VGroup(*[
        panel(1.44, 0.72, np.array(where) + UP * y, PURPLE, "#392D54", 0.11)
        for y in (0.82, 0.0, -0.82)
    ])
    play_symbol = Triangle(color=RED, fill_opacity=1, stroke_width=0)
    play_symbol.scale(0.16).rotate(-PI / 2).move_to(cards[1])
    return VGroup(cards, play_symbol)


def waves(where, color=ORANGE, radii=(0.43, 0.75, 1.05)):
    return VGroup(*[
        Arc(radius=r, start_angle=0.73 * PI, angle=0.54 * PI,
            arc_center=where, color=color, stroke_width=4)
        for r in radii
    ])


def log_bars(where, scale=1.0):
    """A log pictogram. These are record rows, each with the same width."""
    rows = VGroup(*[
        panel(1.24, 0.16, (0, y, 0), BLUE, BLUE, 0.07)
        for y in (0.33, 0, -0.33)
    ])
    return rows.scale(scale).move_to(where)


def desk_world(index=3, quiet=False, distant=False):
    track, marker, name = task_track(index)
    rail, level, attention = attention_bar()
    where = FAR_PHONE if distant else NEAR_PHONE
    handset = phone(where)
    screen = bell(where, GREEN, 0.73, muted=True) if quiet else feed(where)
    return (desk_surface(), track, marker, name, rail, level, attention, handset, screen)


def schematic():
    return scope_tag(size=28, color=TEXT)


def opening_world():
    controls = hook_switch(active=True)
    chart = log_bars((1.55, 0.55, 0), 1.35)
    return desk_world(), controls, chart


def hook_switch(active, focus=True):
    at = (1.52, -1.49, 0)
    case = panel(2.48, 1.55, at, GREEN, "#376349" if focus else "#233D33")
    return VGroup(case, toggle(at, enabled=active).scale(1.35))


class S00LinkAndHook(SpokenScene, TitleCard):
    LESSON = LESSON_TITLE
    TITLE = CHAPTER_TITLE

    def construct(self):
        world, controls, chart = opening_world()
        _, track, marker, _, _, level, _, handset, _ = world
        question = question_card("How can you cut distractions?", y=-3.29, size=34).question
        title = fit_text(self.TITLE, size=36, min_size=30, max_w=12, font=TITLE_FONT)
        title.move_to((0, 3.47, 0))
        initial = hook_switch(active=False, focus=False)
        self.add(*world, initial, question, title, schematic())

        self.at("we saw", lead=0)
        self.play(marker.animate.move_to(track[4]), run_time=0.68)
        cue = waves(handset.get_left() + LEFT * 0.10 + UP * 0.72)
        self.at("alerts pull focus", lead=0.25)
        self.play(LaggedStart(*[Create(arc) for arc in cue], lag_ratio=0.4),
                  Transform(level, attention_bar(0.56)[1]), run_time=0.85)
        self.play(FadeOut(cue), FadeOut(title), run_time=0.38)
        self.at("how can you cut", lead=0.20)
        self.play(Transform(initial, controls),
                  Transform(level, attention_bar()[1]), run_time=1.26)
        self.at("without relying", lead=0.04)
        self.play(marker.animate.move_to(track[5]), run_time=1.3)
        self.at("and what can real", lead=0.35)
        self.play(FadeOut(question), run_time=0.35)
        self.play(LaggedStart(*[GrowFromEdge(row, LEFT) for row in chart], lag_ratio=0.72),
                  run_time=2.35)
        self.finish()


class S01Title(TitleCard):
    LESSON = LESSON_TITLE
    TITLE = CHAPTER_TITLE

    def construct(self):
        world, controls, chart = opening_world()
        _, track, marker, *_ = world
        marker.move_to(track[5])
        title = fit_text(self.TITLE, size=38, min_size=32, max_w=12, font=TITLE_FONT)
        title.move_to((0, 3.47, 0))
        lesson = T(self.LESSON, 28, TEXT).move_to((-0.65, -3.31, 0))
        self.add(*world, controls, chart, title, lesson, schematic())
        self.wait(2.0)


def sensory_glyphs():
    """Sound arcs, a vibration zigzag and a light flash inside the phone."""
    x, y, _ = SETTINGS_PHONE
    sound = VGroup(*[
        Arc(radius=r, start_angle=-0.32 * PI, angle=0.64 * PI,
            arc_center=(x - 0.25, y + 1.02, 0), color=ORANGE, stroke_width=4)
        for r in (0.20, 0.36, 0.52)
    ])
    buzz = VMobject(stroke_color=ORANGE, stroke_width=4).set_points_as_corners(
        [(x + a, y + b, 0) for a, b in
         [(-0.51, 0), (-0.30, 0.22), (-0.10, -0.22), (0.10, 0.22), (0.30, -0.22), (0.51, 0)]]
    )
    light = VGroup(*[
        Line((x + np.cos(t) * 0.14, y - 1.02 + np.sin(t) * 0.14, 0),
             (x + np.cos(t) * 0.42, y - 1.02 + np.sin(t) * 0.42, 0),
             color=ORANGE, stroke_width=4)
        for t in np.linspace(0, TAU, 8, endpoint=False)
    ])
    return sound, buzz, light


def across_room():
    return T("Across the room", 28, TEXT).move_to((2.85, -3.30, 0))


def stopping_signal():
    background = panel(5.0, 2.91, (-2.8, -0.51, 0), GREEN, "#355840")
    symbol = bell((-2.8, -0.11, 0), GREEN, 1.42)
    label = place_label(T("Signal to stop", 32, GREEN), symbol,
                        dirs=(DOWN,), buff=0.38)
    return background, symbol, label


class S02ChangeCues(SpokenScene):
    def construct(self):
        world, shortcut, chart = opening_world()
        _, track, marker, name, _, level, _, handset, screen = world
        marker.move_to(track[5])
        self.add(*world, shortcut, chart, schematic())
        clip_card = screen[0][1]
        self.at("what you watch")
        self.play(clip_card.animate.set_stroke(PURPLE, width=6), run_time=0.58)
        rows = (0.62, -0.52, -1.66)
        controls = panel(5.15, 3.95, (-3.03, -0.52, 0), GREEN, GREEN_FILL)
        toggles = [toggle((-1.36, y, 0)) for y in rows]
        labels = VGroup()
        sound, buzz, light = sensory_glyphs()
        self.at("which features run")
        self.play(FadeOut(track), FadeOut(marker), FadeOut(name),
                  FadeOut(shortcut), FadeOut(chart), FadeOut(screen), run_time=0.46)
        self.play(handset.animate.move_to(SETTINGS_PHONE), FadeIn(controls),
                  *[FadeIn(item) for item in toggles], run_time=0.94)
        self.at("your study space", lead=0.1)
        self.play(Create(sound), Create(buzz), Create(light), run_time=0.90)
        for phrase, wording, widget, glyph in zip(
            ("alert sounds", "vibrations", "screen flashes"),
            ("No sound", "No buzz", "No flash"),
            toggles, (sound, buzz, light),
        ):
            self.at(phrase, lead=0.24)
            label = T(wording, 32, TEXT).move_to((-4.94, widget.get_y(), 0), aligned_edge=LEFT)
            self.play(Transform(widget, toggle(widget.get_center(), enabled=True)),
                      FadeOut(glyph), FadeIn(label), run_time=0.45)
            labels.add(label)
        quiet = bell(SETTINGS_PHONE, GREEN, 0.73, muted=True)
        self.at("prevents competing cues", lead=0.1)
        self.play(Create(quiet), Transform(level, attention_bar(0.94)[1]), run_time=1.34)
        self.at("moving the phone away", lead=0.3)
        self.play(FadeOut(controls), FadeOut(labels), *[FadeOut(w) for w in toggles],
                  handset.animate.move_to(FAR_PHONE), quiet.animate.move_to(FAR_PHONE),
                  run_time=1.55)
        far_label = across_room()
        self.play(FadeIn(far_label), run_time=0.45)

        origin = (-2.8, -0.45, 0)
        ring = Arc(radius=0.78, start_angle=0.13, angle=TAU - 0.44,
                   arc_center=origin, color=RED, stroke_width=7)
        tip = Triangle(color=RED, fill_opacity=1, stroke_width=0)
        tip.scale(0.17).rotate(PI * 0.4).move_to(ring.get_end())
        autoplay = VGroup(ring, tip)
        player = panel(5.0, 2.91, (-2.8, -0.51, 0), RED, "#593943")
        self.at("turning off automatic playback", lead=0.31)
        self.play(FadeIn(player), run_time=0.56)
        self.play(Create(ring), GrowFromCenter(tip), run_time=0.8)
        autoplay_off = Line(autoplay.get_corner(UL) + UL * 0.12,
                            autoplay.get_corner(DR) + DR * 0.12, color=RED, stroke_width=6)
        self.play(Create(autoplay_off), autoplay.animate.set_stroke(opacity=0.4),
                  run_time=0.6)
        timer_panel, timer, signal = stopping_signal()
        self.at("setting a timer", lead=0.28)
        self.play(FadeOut(autoplay), FadeOut(autoplay_off),
                  ReplacementTransform(player, timer_panel), run_time=0.55)
        self.play(Create(timer), run_time=0.88)
        self.at("clear signal to stop", lead=0.12)
        self.play(FadeIn(signal), run_time=0.47)
        self.finish()


def log_board():
    return panel(12.55, 5.68, (0, 0.0, 0), BLUE, LOG_FILL)


def board_heading(words, color=BLUE):
    return T(words, 35, color).move_to((0, 3.30, 0))


def sorted_times():
    bars, labels = VGroup(), VGroup()
    baseline = -1.96
    for i, hours in enumerate(SORT_VALUES):
        x = (i - len(SORT_VALUES) // 2) * 2.10
        h = 4.28 * hours / max(SORT_VALUES)
        bar = Rectangle(width=1.36, height=h, stroke_width=0,
                        fill_color=BLUE, fill_opacity=0.85)
        bars.add(bar.move_to((x, baseline + h / 2, 0)))
        labels.add(T(f"{hours} h", 31).move_to((x, -2.38, 0)))
    line = Line((-5.35, baseline, 0), (5.35, baseline, 0), color=GREY, stroke_width=2)
    return bars, labels, line


def median_time():
    bars, labels, line = sorted_times()
    middle = len(SORT_VALUES) // 2
    bars[middle].set_fill(GOLD, opacity=0.95)
    labels[middle] = T(f"Median = {SORT_VALUES[middle]} h", 30, GOLD).move_to(labels[middle])
    return bars, labels, line


class S03MedianMath(SpokenScene):
    def construct(self):
        desk = desk_surface()
        rail, level, attention = attention_bar(0.94)
        handset = phone(FAR_PHONE)
        muted = bell(FAR_PHONE, GREEN, 0.73, muted=True)
        distance = across_room()
        timer_panel, timer, signal = stopping_signal()
        tag = schematic()
        self.add(desk, rail, level, attention, handset, muted, distance, timer_panel, timer, signal, tag)
        self.at("memory misses quick checks", lead=0)
        self.play(FadeOut(timer_panel), FadeOut(timer), FadeOut(signal),
                  FadeOut(distance), FadeOut(muted), run_time=0.67)
        self.play(Transform(handset, phone(FAR_PHONE, color=BLUE)), run_time=0.85)
        self.at("apps record phone use", lead=0.2)
        record = log_bars((2.90, -0.45, 0), 0.9)
        self.play(LaggedStart(*[FadeIn(row, shift=LEFT * 0.9) for row in record], lag_ratio=0.54),
                  run_time=1.33)
        self.play(Transform(desk, log_board()), FadeOut(handset), FadeOut(record),
                  FadeOut(rail), FadeOut(level), FadeOut(attention), FadeOut(tag), run_time=0.9)

        bars, labels, baseline = sorted_times()
        slots = VGroup(*[
            panel(1.42, 0.57, (label.get_x(), label.get_y(), 0), BLUE, "#2A5368", 0.12)
            for label in labels
        ])
        title = board_heading("Sort, find the middle")
        self.at("median is the middle", lead=0.55)
        self.play(Create(baseline), FadeIn(slots[0]), run_time=0.68)
        self.play(LaggedStart(*[FadeIn(slot) for slot in slots[1:]], lag_ratio=0.62),
                  run_time=1.72)
        self.at("sort numbers from lowest", lead=0.02)
        self.play(FadeIn(title), run_time=0.63)
        direction = Arrow((-4.9, 0.32, 0), (4.9, 0.32, 0), buff=0, color=BLUE,
                          stroke_width=20, tip_length=0.45)
        low = place_label(T("Lowest", 30, BLUE), direction, dirs=(UP,), buff=0.30)
        high = T("Highest", 30, BLUE).move_to((4.08, low.get_y(), 0))
        low.set_x(-4.08)
        self.play(GrowArrow(direction), FadeIn(low), FadeIn(high), run_time=1.12)
        self.at("five made -up times", lead=0.2)
        example = T("Made-up times", 28, TEXT).move_to((-3.75, 1.99, 0))
        self.play(FadeOut(direction), FadeOut(low), FadeOut(high), FadeIn(example), run_time=0.53)
        # These five word onsets are closer than one normal Manim animation.
        # Give each value its own cue, and build upward from the common zero.
        counts = ("1 2 2", "2 2 3", "2 3 and", "3 and 12", "12 hours")
        for i, phrase in enumerate(counts):
            self.at(phrase, lead=0)
            self.remove(slots[i])
            self.play(GrowFromEdge(bars[i], DOWN), FadeIn(labels[i]), run_time=0.20 if i < 4 else 0.72)
        self.at("third bar is in the middle", lead=0.21)
        highlight = median_time()
        self.play(Transform(bars[2], highlight[0][2]), FadeOut(example), run_time=0.58)
        self.at("median is 2 hours", lead=0.25)
        self.play(swap(labels[2], highlight[1][2], run_time=0.65))
        self.finish()


def log_handset():
    return phone(LOG_PHONE, height=4.55, color=BLUE)


def stat(words, y=0.68, x=1.87, size=42, color=TEXT):
    return fit_text(words, max_w=6.5, size=size, min_size=28, color=color).move_to((x, y, 0))


def reading_panel(y=0.02, height=3.55, fill="#32596D"):
    return panel(6.5, height, (1.87, y, 0), BLUE, fill)


def share_bar():
    width = 10.88
    x = -width / 2
    segments = VGroup()
    for share, color in ((SCHOOL_SHARE, BLUE), (OVERNIGHT_SHARE, BLUE),
                         (100 - SCHOOL_SHARE - OVERNIGHT_SHARE, GREY)):
        length = width * share / 100
        rect = Rectangle(width=length - 0.035, height=1.35, stroke_width=0,
                         fill_color=color, fill_opacity=0.34)
        segments.add(rect.move_to((x + length / 2, 0.3, 0)))
        x += length
    return segments


def notification_shares():
    bars = share_bar()
    bars[0].set_fill(BLUE, opacity=0.57)
    bars[1].set_fill(BLUE, opacity=0.93)
    school = T("23%", 34, BLUE).next_to(bars[0], UP, buff=0.30)
    overnight = T("5%", 34, BLUE).next_to(bars[1], UP, buff=0.30)
    window = T("School nights, midnight–5am", 35).move_to((0, -1.15, 0))
    return bars, school, overnight, window


class S04RealLogs(SpokenScene):
    def construct(self):
        sorted_bars, times, baseline = median_time()
        board = log_board()
        old_title = board_heading("Sort, find the middle")
        self.add(board, *sorted_bars, *times, baseline, old_title)
        title = board_heading("2023 · Android logs")
        handset = log_handset()
        day_strip = VGroup(*[
            panel(0.49, 0.91, (-0.74 + i * 0.66, 0.11, 0), BLUE, "#315F73", 0.10)
            for i in range(9)
        ])
        day_count = stat("9 full days", 1.24)
        self.at("2023 report", lead=0.30)
        self.play(FadeOut(sorted_bars), FadeOut(times), FadeOut(baseline),
                  swap(old_title, title, run_time=0.70), run_time=0.70)
        self.play(FadeIn(handset), run_time=0.60)
        self.at("logged nine full days", lead=0.24)
        self.play(LaggedStart(*[GrowFromEdge(day, DOWN) for day in day_strip], lag_ratio=0.56),
                  run_time=2.1)
        self.play(FadeIn(day_count), run_time=0.47)

        recruited = stat("203 U.S. youth", 0.7, size=48)
        age = stat("Ages 11–17", -0.65, size=34, color=BLUE)
        record = reading_panel()
        age_band = panel(5.95, 1.06, (1.87, -0.65, 0), BLUE, "#233E50", 0.14)
        self.at("it tracked 203", lead=0.34)
        self.play(FadeOut(day_strip), FadeOut(day_count), run_time=0.43)
        self.play(FadeIn(record), run_time=0.61)
        self.play(FadeIn(recruited, shift=UP * 0.14), run_time=0.56)
        self.at("youth ages 11", lead=0.07)
        self.play(GrowFromEdge(age_band, LEFT), run_time=0.67)
        self.play(FadeIn(age), run_time=0.38)

        sample = stat("199 youth", 0.95, size=35, color=BLUE)
        number = stat("237", -0.12, size=75)
        measure = stat("daily alerts (median)", -1.32, size=35)
        alert = bell(LOG_PHONE, BLUE, 0.9)
        self.at("among 199 youth", lead=0.42)
        self.play(FadeOut(recruited), FadeOut(age), FadeOut(age_band), run_time=0.45)
        self.play(FadeIn(sample), Create(alert), record.animate.set_fill("#274658"), run_time=0.9)
        self.at("237 daily alerts", lead=0.2)
        self.play(FadeIn(number, shift=UP * 0.18), run_time=0.8)
        self.play(FadeIn(measure), run_time=0.58)

        segments = share_bar()
        final_segments, school, overnight, window = notification_shares()
        first_window = T("School days, 8am–3pm", 35).move_to(window)
        share_title = board_heading("Share of daily alerts")
        self.at("23 percent arrived", lead=0.92)
        self.play(FadeOut(handset), FadeOut(alert), FadeOut(sample), FadeOut(number),
                  FadeOut(measure), FadeOut(record), swap(title, share_title, run_time=0.70),
                  run_time=0.70)
        self.play(FadeIn(segments), run_time=0.29)
        self.play(segments[0].animate.set_fill(BLUE, opacity=0.93), FadeIn(school), run_time=0.55)
        self.at("during school hours", lead=0.16)
        self.play(FadeIn(first_window), run_time=0.44)
        self.at("5 percent overnight", lead=0.17)
        self.play(Transform(segments[0], final_segments[0]), Transform(segments[1], final_segments[1]),
                  FadeIn(overnight),
                  swap(first_window, window, run_time=0.72), run_time=0.72)
        self.finish()


def duration_readings():
    return tuple(
        VGroup(reading_panel(y, 0.86, fill), stat(words, y, size=size, color=color))
        for y, fill, words, size, color in (
            (1.12, "#32596D", "Nearly 4.5 h daily median", 38, TEXT),
            (-0.04, "#2D4F63", "A few minutes", 36, BLUE),
            (-1.15, "#2D4F63", "Over 16 h", 36, BLUE),
        )
    )


class S04bUseTimes(SpokenScene):
    def construct(self):
        segments, school, overnight, window = notification_shares()
        board = log_board()
        title = board_heading("Share of daily alerts")
        handset = log_handset()
        use_title = board_heading("Phone use")
        school_panel = reading_panel()
        school_users = stat("187 school-hours users", 0.83, size=40)
        phone_rows = log_bars(LOG_PHONE, 0.93)
        self.add(board, title, segments, school, overnight, window)
        self.at("among the 187", lead=0)
        self.play(FadeOut(segments), FadeOut(school), FadeOut(overnight), FadeOut(window),
                  swap(title, use_title, run_time=0.70), run_time=0.70)
        self.play(FadeIn(handset), FadeIn(school_panel), run_time=0.63)
        self.play(FadeIn(school_users), run_time=0.45)
        self.at("used their phone during school", lead=0.14)
        self.play(LaggedStart(*[GrowFromEdge(row, LEFT) for row in phone_rows], lag_ratio=0.65),
                  run_time=1.18)
        self.at("school hours the median", lead=0.12)
        self.play(handset[1].animate.set_fill("#315972"), run_time=0.86)
        school_median = stat("43 min median", -0.52, size=49, color=BLUE)
        self.at("43 minutes", lead=0.19)
        self.play(FadeIn(school_median, shift=UP * 0.14), run_time=0.88)

        daily, low, high = duration_readings()
        self.at("median daily use", lead=0.28)
        self.play(FadeOut(school_users), FadeOut(school_median),
                  handset[1].animate.set_fill(INK), run_time=0.44)
        self.play(ReplacementTransform(school_panel, daily[0]), run_time=0.8)
        self.at("4 .5 hours", lead=0.24)
        self.play(FadeIn(daily[1]), run_time=0.54)
        self.at("individual daily averages", lead=0.1)
        self.play(phone_rows[0].animate.set_fill(BLUE, opacity=0.38).shift(UP * 0.55),
                  phone_rows[2].animate.set_fill(BLUE, opacity=0.38).shift(DOWN * 0.55),
                  FadeIn(low[0]), FadeIn(high[0]), run_time=1.37)
        self.at("a few minutes", lead=0.23)
        self.play(FadeIn(low[1]), run_time=0.67)
        self.at("over 16 hours", lead=0.24)
        self.play(FadeIn(high[1]), run_time=0.62)
        self.finish()


def fair_scale(where):
    x, y, _ = where
    post = Line((x, y - 0.90, 0), (x, y + 0.6, 0), color=GREEN, stroke_width=5)
    base = Line((x - 0.59, y - 0.90, 0), (x + 0.59, y - 0.90, 0),
                color=GREEN, stroke_width=6)
    beam = Line((x - 1.03, y + 0.51, 0), (x + 1.03, y + 0.51, 0),
                color=GREEN, stroke_width=5)
    pans = VGroup(*[
        VMobject(stroke_color=GREEN, stroke_width=4).set_points_as_corners(
            [(x + dx, y + 0.50, 0), (x + dx - 0.34, y - 0.28, 0),
             (x + dx + 0.34, y - 0.28, 0), (x + dx, y + 0.50, 0)]
        )
        for dx in (-0.85, 0.85)
    ])
    return VGroup(post, base, beam, pans)


class S05ScopeAndCore(SpokenScene):
    def construct(self):
        board = log_board()
        title = board_heading("Phone use")
        handset = log_handset()
        rows = log_bars(LOG_PHONE, 0.93)
        rows[0].set_fill(BLUE, opacity=0.38).shift(UP * 0.55)
        rows[2].set_fill(BLUE, opacity=0.38).shift(DOWN * 0.55)
        daily, low, high = duration_readings()
        self.add(board, title, handset, rows, daily, low, high)
        limits = board_heading("Sample limits")
        self.at("keep the sample limits", lead=0)
        self.play(FadeOut(daily), FadeOut(low), FadeOut(high), swap(title, limits, run_time=0.84),
                  handset.animate.set_opacity(0.74), rows.animate.set_opacity(0.58),
                  run_time=0.84)
        badges = [
            boxed_label(words, TEXT, size=31, box=(5.7, 0.88)).move_to((1.78, y, 0))
            for words, y in (("Android only", 1.36), ("Not all U.S. youth", 0.05),
                             ("Needs another check", -1.26))
        ]
        for phrase, badge in zip(("this android group", "did not represent all", "need checking in another"), badges):
            badge.box.set_fill("#385E76", opacity=1).set_stroke(BLUE)
            self.at(phrase, lead=0.28)
            self.play(GrowFromEdge(badge[0], LEFT), run_time=0.72)
            self.play(FadeIn(badge[1]), run_time=0.50)

        log_title = board_heading("From logs to a fair test")
        control = toggle((-0.15, 0.08, 0))
        control_label = T("Change a cue", 31, GREEN).move_to((-0.15, -1.34, 0))
        scale = fair_scale((3.65, 0.08, 0))
        scale_label = T("Fair test", 31, GREEN).move_to((3.65, -1.34, 0))
        self.at("phone logs can help", lead=0.29)
        self.play(*[FadeOut(VGroup(*badge)) for badge in badges],
                  swap(limits, log_title, run_time=0.58),
                  Transform(handset, log_handset()), Transform(rows, log_bars(LOG_PHONE, 0.93)),
                  run_time=0.66)
        self.play(FadeIn(control), run_time=0.43)
        self.at("choose a queue to change", lead=0.23)
        self.play(Transform(control, toggle(control.get_center(), enabled=True)),
                  FadeIn(control_label), run_time=0.91)
        self.at("a fair test checks", lead=0.35)
        self.play(Create(scale), run_time=1.08)
        self.play(FadeIn(scale_label), run_time=0.64)
        self.finish()


def predict_world():
    desk = desk_surface()
    handset = phone((-3.85, 0.18, 0), height=3.25)
    mute = bell(handset.get_center(), GREEN, 0.81, muted=True)
    display = panel(5.55, 3.25, (2.48, 0.18, 0), BLUE, LOG_FILL)
    heading = T("Phone log", 31, BLUE).move_to((2.48, 1.12, 0))
    blank_rows = VGroup(*[
        Line((0.66, y, 0), (4.30, y, 0), color=BLUE, stroke_width=3).set_opacity(0.44)
        for y in (0.55, -0.05, -0.65, -1.06)
    ])
    question = question_card("Can it log missed alerts?", ("Yes", "No"), y=-2.55, size=34, chip_size=28)
    question.band = panel(8.55, 0.62, question.question.get_center(), GOLD, "#68512B", 0.12)
    question.add_to_back(question.band)
    for i, answer in enumerate(("Yes", "No")):
        question.chips[i] = boxed_label(answer, TEXT, size=31, min_size=28,
                                       box=(2.55, 0.67), fill_opacity=0.24)
    question.chips.arrange(RIGHT, buff=0.37).move_to((-0.5, -3.37, 0))
    return desk, handset, mute, display, heading, blank_rows, question


class S06Predict(SpokenScene):
    def construct(self):
        desk, handset, mute, display, heading, rows, q = predict_world()
        self.add(desk, handset)
        self.at("phone set to silent", lead=0.23)
        self.play(Create(mute), run_time=1.0)
        self.at("do homework", lead=0.11)
        self.play(FadeIn(display), Create(rows), run_time=1.26)
        self.at("if a message arrives", lead=0.18)
        self.play(FadeIn(heading), run_time=0.56)
        self.at("can the app log", lead=0.31)
        self.play(GrowFromEdge(q.band, LEFT), run_time=0.56)
        self.play(FadeIn(q.question), run_time=0.56)
        # The choices appear together at the entrance to the thinking hold.
        self.at("miss it", lead=-1.22)
        self.add(q.chips)
        self.finish()


class S07PredictPause(NarratedScene):
    def construct(self):
        self.add(*predict_world())
        self.wait(self.narration_s)


def eye(where):
    upper = ArcBetweenPoints(LEFT * 1.05, RIGHT * 1.05, angle=-1.35,
                             color=BLUE, stroke_width=5)
    lower = ArcBetweenPoints(LEFT * 1.05, RIGHT * 1.05, angle=1.35,
                             color=BLUE, stroke_width=5)
    pupil = Dot(radius=0.18, color=BLUE)
    return VGroup(upper, lower, pupil).move_to(where)


def lock(where):
    shackle = Arc(radius=0.23, start_angle=0, angle=PI, color=BLUE, stroke_width=4)
    block = panel(0.62, 0.52, (0, -0.20, 0), BLUE, LOG_FILL, 0.1)
    keyhole = Dot(block.get_center(), radius=0.065, color=BLUE)
    return VGroup(shackle, block, keyhole).move_to(where)


def observed_record():
    badge = boxed_label("No changes made", TEXT, size=30, box=(3.90, 0.79))
    badge.box.set_stroke(BLUE).set_fill("#385E76", opacity=1)
    return badge.move_to((-2.82, -1.75, 0))


def observation_result():
    pattern = boxed_label("Pattern", BLUE, size=34).move_to((-2.65, -2.36, 0))
    cause = boxed_label("Cause", GREY, size=34, fill_opacity=0.04).move_to((2.65, -2.36, 0))
    cause.box.set_stroke(opacity=0.65)
    cause.label.set_opacity(0.88)
    middle = (pattern.get_center() + cause.get_center()) / 2
    blocked_link = VGroup(
        Line(middle + LEFT * 1.15, middle + LEFT * 0.30, color=GREY, stroke_width=4),
        Arrow(middle + RIGHT * 0.30, middle + RIGHT * 1.15, buff=0,
              color=GREY, stroke_width=4, tip_length=0.18),
        Line(middle + UL * 0.15, middle + DR * 0.15, color=RED, stroke_width=5),
        Line(middle + DL * 0.15, middle + UR * 0.15, color=RED, stroke_width=5),
    )
    highlights = VGroup(*[
        Rectangle(width=4.38, height=0.34, fill_color="#477892", fill_opacity=1,
                  stroke_width=0).move_to((2.48, y, 0))
        for y in (0.22, -0.36, -0.84)
    ])
    return pattern, cause, blocked_link, highlights


def recorded_alert():
    return Dot((1.05, 0.23, 0), radius=0.13, color=ORANGE).set_z_index(1)


class S08RevealLimits(SpokenScene):
    def construct(self):
        desk, handset, mute, display, heading, rows, q = predict_world()
        self.add(desk, handset, mute, display, heading, rows, q)
        yes = q.chips[0]
        self.at("yes", lead=0)
        yes[0].set_stroke(BLUE).set_fill(BLUE, opacity=0.31)
        yes[1].set_color(BLUE)
        display.set_fill("#294F65")

        dot = recorded_alert().move_to((-3.0, 0.27, 0))
        delivered = T("Delivered", 30, ORANGE).move_to((2.57, 0.24, 0))
        self.at("a muted alert", lead=0.16)
        self.play(FadeOut(q), GrowFromCenter(dot), run_time=0.58)
        self.at("even when a log counts it", lead=0.36)
        self.play(dot.animate.move_to((1.05, 0.23, 0)), run_time=0.78)
        self.play(FadeIn(delivered), run_time=0.54)

        watch = eye((-3.25, 0.43, 0))
        observed = board_heading("Observational log")
        badge = observed_record()
        locked = lock((-5.37, -1.75, 0))
        self.at("these logs are observational", lead=0.22)
        self.play(FadeOut(handset), FadeOut(mute), FadeOut(delivered), run_time=0.46)
        self.play(Create(watch), run_time=0.79)
        self.play(FadeIn(observed), run_time=0.52)
        self.at("researchers recorded what happened", lead=0.24)
        self.play(Indicate(rows, color=BLUE, scale_factor=1, run_time=1.25))
        self.at("without changing anything", lead=0.07)
        self.play(Create(locked), GrowFromEdge(badge[0], LEFT), run_time=0.77)
        self.play(FadeIn(badge[1]), run_time=0.40)

        pattern, cause, blocked_link, highlights = observation_result()
        self.at("show real patterns", lead=0.22)
        self.play(FadeOut(locked), FadeOut(badge), run_time=0.37)
        self.play(LaggedStart(*[GrowFromEdge(row, LEFT) for row in highlights], lag_ratio=0.49),
                  FadeIn(pattern), run_time=1.1)
        self.at("cannot prove cause and effect", lead=0.25)
        self.play(FadeIn(cause), FadeIn(blocked_link), run_time=0.71)
        self.finish()


def trials():
    comparison = TwoPanel("Setup A", "Setup B", colors=(GREEN, GREEN),
                          top=2.48, bottom=-2.45, width=12.55, size=35)
    comparison.left_frame.set_fill(GREEN_FILL, opacity=1)
    comparison.right_frame.set_fill(GREEN_FILL, opacity=1)
    trial_rows, tallies = [], []
    for side in ("left", "right"):
        x = comparison.area(side)[0][0]
        xs = (x - 1.48, x, x + 1.48)
        trial_rows.append(VGroup(*[Circle(radius=0.43, color=GREEN, stroke_width=4,
                                          fill_color=GREEN, fill_opacity=0.20).move_to((p, 0.36, 0))
                                 for p in xs]))
        tallies.append(VGroup(*[Line((p, -0.55, 0), (p, -1.10, 0),
                                    color=BLUE, stroke_width=7)
                               for p in (xs[0], xs[2])]))
    return comparison, trial_rows, tallies


class S09FairTest(SpokenScene):
    def construct(self):
        header = board_heading("Fair test", GREEN)
        comparison, trial_rows, tallies = trials()
        tag = schematic()
        desk, _, _, display, log_heading, rows, _ = predict_world()
        display.set_fill("#294F65")
        pattern, cause, blocked_link, highlights = observation_result()
        log_picture = VGroup(display, rows, highlights, recorded_alert(), eye((-3.25, 0.43, 0)))
        log_labels = VGroup(log_heading, board_heading("Observational log"), pattern, cause, blocked_link)
        self.add(desk, log_picture, log_labels)
        self.at("to check whether a setup", lead=0)
        self.play(FadeOut(log_labels), run_time=0.53)
        self.play(ReplacementTransform(desk, comparison.left_frame),
                  FadeOut(log_picture), FadeIn(comparison.right_frame), run_time=0.92)
        self.play(FadeIn(comparison.left_head), FadeIn(comparison.right_head), run_time=0.53)
        self.at("need a fair test", lead=0.24)
        self.play(FadeIn(header), run_time=0.79)
        self.add(tag)
        self.at("try both setups several times", lead=0.3)
        self.play(LaggedStart(*[
            AnimationGroup(GrowFromCenter(a), GrowFromCenter(b))
            for a, b in zip(*trial_rows)
        ], lag_ratio=0.66), run_time=1.90)
        mistakes = caption("Same kind of mistakes", 31, BLUE, y=-3.28)
        self.at("count the same kind of mistakes", lead=0.24)
        self.play(LaggedStart(*[Create(mark) for marks in tallies for mark in marks], lag_ratio=0.43),
                  FadeIn(mistakes), run_time=1.69)

        desk = desk_surface()
        face_down = phone((2.76, -0.49, 0), height=4.0, back=True)
        mute = bell((-2.12, 0.25, 0), GREEN, 0.95, muted=True)
        research = boxed_label("Small, mixed results", GREEN, size=33, fill_opacity=0.19)
        research.move_to((-2.14, -1.21, 0))
        self.at("what about a silent", lead=0.19)
        self.play(FadeOut(VGroup(comparison.left_head, comparison.right_head, *trial_rows,
                                *tallies, header, mistakes)), run_time=0.37)
        self.play(ReplacementTransform(comparison.left_frame, desk),
                  FadeOut(comparison.right_frame), FadeIn(face_down), run_time=0.58)
        self.at("face -down phone", lead=0.19)
        self.play(Create(mute), run_time=1.08)
        self.at("research reviews find small mixed results", lead=0.12)
        self.play(Create(research[0]), run_time=0.35)
        self.play(FadeIn(research[1]), run_time=0.35)
        self.finish()


class S10ReturnAndHandoff(SpokenScene):
    def construct(self):
        desk, track, marker, name, rail, level, attention, handset, screen = desk_world(2)
        self.add(desk, track, marker, name, rail, level, attention, handset, screen, schematic())
        self.at("do not lean on willpower", lead=0)
        self.play(marker.animate.move_to(track[3]), track[3].animate.set_fill("#3D7780"), run_time=1.35)
        self.at("devices pull focus", lead=0.19)
        brief_alert = waves(handset.get_left() + LEFT * 0.02, radii=(0.28, 0.48, 0.68))
        self.play(Transform(level, attention_bar(0.56)[1]),
                  LaggedStart(*[Create(arc) for arc in brief_alert], lag_ratio=0.4),
                  handset[1].animate.set_fill("#553425"), run_time=0.92)
        self.play(FadeOut(brief_alert), run_time=0.5)

        control = hook_switch(active=False, focus=False).move_to((1.90, 0.84, 0))
        enabled = hook_switch(active=True).move_to(control)
        muted = bell(FAR_PHONE, GREEN, 0.73, muted=True)
        marks = log_bars((2.30, -1.03, 0), 1.25)
        self.at("shape your cues", lead=0.40)
        self.play(FadeIn(control), FadeOut(screen), run_time=0.36)
        self.play(Transform(control, enabled), Transform(handset, phone(FAR_PHONE)),
                  Transform(level, attention_bar()[1]), run_time=0.80)
        self.at("logs with their limits", lead=0.23)
        self.play(Create(muted),
                  LaggedStart(*[GrowFromEdge(row, LEFT) for row in marks], lag_ratio=0.48),
                  run_time=1.28)

        plan = boxed_label("Plan your test", TEXT, size=31, box=(4.95, 1.38))
        plan.box.set_fill("#3B654A", opacity=1).set_stroke(GREEN)
        plan.move_to((-3.02, -1.91, 0))
        plan.label.shift(UP * 0.25)
        table = boxed_label("9-day table", TEXT, size=30, box=(3.25, 0.91))
        table.box.set_fill("#325D74", opacity=1).set_stroke(BLUE)
        table.move_to((1.93, -2.15, 0))
        self.at("test changes fairly", lead=0.18)
        self.play(FadeOut(name), run_time=0.29)
        self.play(GrowFromEdge(plan[0], LEFT), run_time=0.76)
        self.play(FadeIn(plan[1]), run_time=0.54)
        self.at("inspect the full nine -day table", lead=0.20)
        self.play(GrowFromEdge(table[0], UP), run_time=0.86)
        self.play(FadeIn(table[1]), run_time=0.61)
        self.at("design a fair test", lead=0.19)
        hint = T("?     ?", 33, GREEN).move_to((-3.02, -2.18, 0))
        self.play(FadeIn(hint), run_time=0.79)
        self.finish()


class S11End(EndCard):
    LINE = "Use logs to pick cues and fair tests to check changes."
