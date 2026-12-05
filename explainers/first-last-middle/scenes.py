"""A tabletop schematic for the three spoken-list recall rounds."""

from bp_parts import *
from bp_style import EndCard, TitleCard


# Color map: GREEN = beginning, ORANGE = middle, BLUE = end, GOLD = sound and time.
# Neutral tiles represent unnamed words. Their brightness is schematic.
SLATE = "#283444"
WELL = "#192332"
PAPER = "#C6D1DC"
FADING_TILE = "#8193A8"
MUTED_TILE = "#53657A"
EMPTY_TILE = "#344457"
TALLY_SLATE = "#344256"
ZONE_COLORS = (GREEN, ORANGE, BLUE)
PITCH = 0.94
TRACK_Y = -0.01
TRACK_H = 2.74
PREDICT_QUESTION = "Heard longest ago: fade first?"
PREDICT_OPTIONS = ("Yes", "Not necessarily")
FILM_TITLE = "Which Words Stick in a Spoken List?"
LESSON_TITLE = "Which Words Stick?"


def point(x, y):
    return np.array([x, y, 0.0])


def tabletop():
    surface = RoundedRectangle(
        corner_radius=0.32, width=13.26, height=6.86,
        stroke_width=0, fill_color=SLATE, fill_opacity=1,
    ).move_to(DOWN * 0.12)
    return VGroup(surface, scope_tag(size=28, color=TEXT))


def tile_face(width=0.59, height=1.29, color=PAPER):
    return RoundedRectangle(
        corner_radius=0.10, width=width, height=height, stroke_width=0,
        fill_color=color, fill_opacity=1,
    )


class WordTrack(VGroup):
    """Twelve blank tiles. Each half can move without changing its zone colors."""

    def __init__(self, *, separated=True, split=False, compact=False, colors=None):
        super().__init__()
        self.tiles = []
        colors = [PAPER] * 12 if colors is None else colors
        for index, color in enumerate(colors):
            zone = ZONE_COLORS[index // 4]
            backing = Rectangle(
                width=PITCH + 0.008, height=TRACK_H,
                stroke_width=0, fill_color=zone, fill_opacity=0.44,
            )
            edge = Rectangle(
                width=PITCH + 0.008, height=0.09,
                stroke_width=0, fill_color=zone, fill_opacity=1,
            ).align_to(backing, DOWN)
            well = RoundedRectangle(
                corner_radius=0.16, width=0.76, height=1.73,
                stroke_width=0, fill_color=WELL, fill_opacity=0.93,
            )
            tile = tile_face(height=1.43, color=color)
            bay = VGroup(backing, edge, well, tile)
            bay.move_to(point(self.slot_x(index, separated, split), TRACK_Y))
            self.add(bay)
            self.tiles.append(tile)
        if compact:
            self.stretch(0.80, 1).set_y(-0.55)

    @staticmethod
    def slot_x(index, separated=True, split=False):
        zone_gap = (index // 4 - 1) * (0.19 if separated else 0.026)
        half_gap = (0.35 if index >= 6 else -0.35) if split else 0
        return (index - 5.5) * PITCH + zone_gap + half_gap

    def position(self, *, separated=True, split=False, compact=False):
        """Target only the track. The surface, timer and document anchors stay put."""
        return WordTrack(
            separated=separated, split=split, compact=compact,
            colors=[tile.get_fill_color() for tile in self.tiles],
        )


def recolor(track, indices, color):
    return AnimationGroup(*(track.tiles[i].animate.set_fill(color) for i in indices))


def waveform():
    xs = np.linspace(-0.37, 0.37, 41)
    ys = 0.17 * np.sin(xs * 25) * np.exp(-21 * xs**2)
    return VMobject(stroke_color=GOLD, stroke_width=4.5).set_points_smoothly(
        [point(x, y) for x, y in zip(xs, ys)]
    )


def sweep(track, indices=range(12), *, settle=PAPER, wave=False, seconds=2.4):
    """Read the selected slots at equal intervals and let each tile settle."""
    indices = list(indices)
    beats = LaggedStart(*(
        Succession(
            track.tiles[i].animate(run_time=0.48, rate_func=linear).set_fill(GOLD),
            track.tiles[i].animate(run_time=0.52).set_fill(settle),
        )
        for i in indices
    ), lag_ratio=0.76)
    if not wave:
        return AnimationGroup(beats, run_time=seconds)
    first, last = (track.tiles[i].get_center() for i in (indices[0], indices[-1]))
    lift = UP * (track.get_height() * 0.404)
    signal = waveform().move_to(first + lift)
    travel = Succession(
        FadeIn(signal, run_time=0.045),
        signal.animate(run_time=0.91, rate_func=linear).move_to(last + lift),
        FadeOut(signal, run_time=0.045),
        run_time=beats.run_time,
    )
    return AnimationGroup(beats, travel, run_time=seconds)


def tally_strip(round_number):
    return tally_grid((round_number,))


def tally_grid(round_numbers=(1, 2, 3)):
    """A blank observation sheet, with the same three columns in every round."""
    y_top = -1.92 if len(round_numbers) == 3 else -2.22
    row_h = 0.55
    paper = RoundedRectangle(
        corner_radius=0.16, width=9.52, height=0.82 + (len(round_numbers) - 1) * row_h,
        stroke_color=GREY, stroke_width=1.4, fill_color=TALLY_SLATE, fill_opacity=1,
    ).move_to(point(-0.65, y_top - (len(round_numbers) - 1) * row_h / 2))
    ledger = Ledger(
        [(f"Round {i}", "? / 4", TEXT) for i in round_numbers],
        top_left=(-4.96, y_top), row_h=row_h, key_w=2.35, width=8.7, size=28,
    )
    for index, row in enumerate(ledger.rows):
        y = y_top - index * row_h
        row.submobjects[1] = VGroup(*(
            M("? / 4", 28, color).move_to(point(x, y))
            for x, color in zip((-1.88, 0.55, 2.98), ZONE_COLORS)
        ))
    row_rules = [
        Line(point(-5.18, y_top - (i + 0.5) * row_h), point(3.86, y_top - (i + 0.5) * row_h),
             stroke_width=1.2, color=GREY).set_opacity(0.52)
        for i in range(len(round_numbers) - 1)
    ]
    return VGroup(paper, *row_rules, *ledger.rows)


def predict_track():
    return WordTrack(colors=[PAPER] * 4 + [MUTED_TILE] * 8)


def predict_prompt():
    card = question_card(PREDICT_QUESTION, PREDICT_OPTIONS, y=2.95, size=44, chip_size=31)
    card.question.set_x(0)
    for choice in card.chips:
        choice[0].stretch(1.18, 0).stretch(1.10, 1).set_fill(WELL, opacity=1)
    card.chips.arrange(RIGHT, buff=0.46).move_to(point(0, 2.02))
    return card


def memory_tray():
    center = point(0, 1.70)
    rim = RoundedRectangle(
        corner_radius=0.24, width=5.60, height=1.65,
        stroke_color=GOLD, stroke_width=4, fill_color=WELL, fill_opacity=1,
    ).move_to(center)
    inset = RoundedRectangle(
        corner_radius=0.15, width=5.26, height=1.31,
        stroke_color=GOLD, stroke_width=1.4, stroke_opacity=0.39,
    ).move_to(center)
    return VGroup(rim, inset)


def memory_label(tray):
    return place_label(T("short-term memory", 43, GOLD, weight=BOLD), tray,
                       dirs=(UP,), buff=0.13)


def camera_outline():
    center = point(-4.56, 2.14)
    body = RoundedRectangle(
        corner_radius=0.16, width=1.68, height=1.06, color=TEXT,
        stroke_width=3.8, fill_color=WELL, fill_opacity=1,
    )
    lens = Polygon(point(0.84, 0.21), point(1.34, 0.48), point(1.34, -0.48),
                   point(0.84, -0.21), color=TEXT, stroke_width=3.8,
                   fill_color=WELL, fill_opacity=1)
    return VGroup(body, lens).move_to(center)


def memory_pulses(track, tray):
    arrivals = []
    for i, tile in enumerate(track.tiles):
        source = point(tile.get_x(), track.get_top()[1] + 0.40)
        target = tray.get_center() + point((i % 4 - 1.5) * 0.55, ((i % 3) - 1) * 0.16)
        pulse = tile_face(width=0.58, height=0.68, color=GOLD).move_to(source)
        arrivals.append(Succession(
            FadeIn(pulse, run_time=0.14),
            MoveAlongPath(pulse, ArcBetweenPoints(source, target, angle=0.33 * (1 if i < 6 else -1)),
                          run_time=0.79, rate_func=smooth),
            FadeOut(pulse, run_time=0.37),
        ))
    return AnimationGroup(
        LaggedStart(*arrivals, lag_ratio=0.15),
        sweep(track, seconds=2.75),
        run_time=2.75,
    )


def equation(parts, *, center, size=38, gap=0.20):
    return VGroup(*(M(token, size, color) for token, color in parts)).arrange(
        RIGHT, buff=gap
    ).move_to(center)


def assemble(parts, seconds):
    return LaggedStart(*(FadeIn(part, shift=UP * 0.055) for part in parts),
                       lag_ratio=0.64, run_time=seconds)


def hidden_list():
    center = point(-4.35, 2.60)
    paper = Polygon(point(-0.51, -0.57), point(0.51, -0.57), point(0.51, 0.22),
                    point(0.21, 0.52), point(-0.51, 0.52),
                    stroke_color=PAPER, stroke_width=2.7,
                    fill_color=TALLY_SLATE, fill_opacity=1)
    fold = Polygon(point(0.21, 0.52), point(0.21, 0.22), point(0.51, 0.22),
                   stroke_width=0, fill_color=PAPER, fill_opacity=1)
    icon = VGroup(paper, fold).move_to(center + LEFT * 0.82)
    label = T("hidden lists", 31).next_to(icon, RIGHT, buff=0.26)
    return VGroup(icon, label)


def timer_face(tracker, label, *, counting):
    center = point(4.50, 2.34) if counting else point(4.55, 2.55)
    radius = 0.80 if counting else 0.56
    face = Circle(radius, color=GOLD, stroke_width=2.8, stroke_opacity=0.40,
                  fill_color=WELL, fill_opacity=1).move_to(center)

    def progress():
        turn = tracker.get_value() / 20 if counting else tracker.get_value() % 1
        return Arc(
            radius=radius, start_angle=PI / 2, angle=-TAU * max(0.001, turn),
            arc_center=center, stroke_color=GOLD, stroke_width=6,
        )

    ring = always_redraw(progress)
    if counting:
        def seconds_elapsed():
            # The filled arc and the count advance from the same elapsed time.
            angle = -TAU * max(0.001, tracker.get_value() / 20)
            return AnnularSector(
                inner_radius=0.46, outer_radius=radius - 0.035, start_angle=PI / 2,
                angle=angle, arc_center=center, stroke_width=0,
                fill_color=GOLD, fill_opacity=0.83,
            )
        content = VGroup(always_redraw(seconds_elapsed),
                         counter("{:.0f}", tracker, center, size=43, color=TEXT))
        name = place_label(T(label, 32, TEXT), face, dirs=(LEFT,), buff=0.26)
    else:
        def hand():
            angle = PI / 2 - TAU * (tracker.get_value() % 1)
            return Line(center, center + point(np.cos(angle), np.sin(angle)) * 0.36,
                        color=GOLD, stroke_width=3.4)
        content = always_redraw(hand)
        name = place_label(T(label, 28, TEXT), face, dirs=(DOWN,), buff=0.13)
    return VGroup(face, ring, content, name)


def guiding_symbols():
    centers = (-3.80, 0, 3.80)
    spot = VGroup(*(
        tile_face(width=0.30, height=0.51, color=color)
        for color in ZONE_COLORS
    )).arrange(RIGHT, buff=0.12)
    spot[1].set_stroke(GOLD, width=2.5)
    counting = VGroup(
        Circle(0.27, stroke_color=GOLD, stroke_width=3),
        Line(ORIGIN, UP * 0.15, color=GOLD, stroke_width=3),
        Line(ORIGIN, DR * 0.115, color=GOLD, stroke_width=3),
    )
    split = VGroup(*(
        VGroup(*(tile_face(width=0.14, height=0.49, color=color) for color in group))
        .arrange(RIGHT, buff=0.045)
        for group in ((GREEN, GREEN, ORANGE), (ORANGE, BLUE, BLUE))
    )).arrange(RIGHT, buff=0.20)
    icons = []
    for icon, title, x in zip((spot, counting, split), ("spot", "counting pause", "split"), centers):
        icon.move_to(point(x, 2.65))
        icons.append(VGroup(icon, T(title, 30).move_to(point(x, 1.97))))
    return VGroup(*icons)


def recall_arrow(x):
    arrow = Arrow(point(x, -2.11), point(x, -1.50), buff=0, color=GOLD,
                  stroke_width=5, max_tip_length_to_length_ratio=0.35)
    return VGroup(arrow, T("recall", 30, GOLD).move_to(point(x, -2.40)))


def clipboard():
    body = RoundedRectangle(corner_radius=0.13, width=0.79, height=1.00,
                            stroke_color=GOLD, stroke_width=3, fill_color=WELL, fill_opacity=1)
    clasp = RoundedRectangle(corner_radius=0.07, width=0.34, height=0.17,
                             stroke_width=0, fill_color=GOLD, fill_opacity=1)
    clasp.move_to(body.get_top())
    check = VMobject(stroke_color=GOLD, stroke_width=4).set_points_as_corners(
        [point(-0.20, -0.01), point(-0.055, -0.17), point(0.21, 0.15)]
    )
    return VGroup(body, clasp, check).move_to(point(-3.14, -2.26))


def supplies():
    sheet = RoundedRectangle(
        corner_radius=0.08, width=1.19, height=1.25, stroke_width=0,
        fill_color=PAPER, fill_opacity=1,
    ).rotate(-0.13).move_to(point(-4.25, 2.44))
    pencil = VGroup(
        RoundedRectangle(corner_radius=0.045, width=0.17, height=0.95,
                         stroke_width=0, fill_color=GOLD, fill_opacity=1),
        Triangle(stroke_width=0, fill_color=PAPER, fill_opacity=1).scale(0.10).rotate(PI),
    ).arrange(DOWN, buff=0).rotate(-0.62).move_to(point(-3.63, 2.38))
    markers = VGroup(*(
        VGroup(
            tile_face(width=0.25, height=0.93, color=color),
            tile_face(width=0.25, height=0.18, color=PAPER).shift(UP * 0.38),
        ).rotate(angle)
        for color, angle in zip(ZONE_COLORS, (0.15, 0, -0.15))
    )).arrange(RIGHT, buff=0.17).move_to(point(0, 2.44))
    timer = VGroup(
        Circle(0.51, stroke_color=GOLD, stroke_width=3.5, fill_color=WELL, fill_opacity=1),
        Line(ORIGIN, UP * 0.28, stroke_color=GOLD, stroke_width=3.4),
        Line(ORIGIN, DR * 0.15, stroke_color=GOLD, stroke_width=3.4),
        RoundedRectangle(corner_radius=0.04, width=0.28, height=0.15,
                         stroke_width=0, fill_color=GOLD, fill_opacity=1).shift(UP * 0.59),
    ).move_to(point(4.55, 2.48))
    return sheet, pencil, markers, timer


class S00Hook(SpokenScene):
    def construct(self):
        track = WordTrack(separated=False, colors=[EMPTY_TILE] * 12)
        self.add(tabletop(), track)
        self.at("Hear 12 everyday words")
        self.play(sweep(track, wave=True, seconds=2.80))

        question = T("Why do some stick?", 49, weight=BOLD).move_to(point(0, 2.54))
        self.at("Why do some stick")
        self.play(FadeIn(question, shift=UP * 0.14), run_time=0.55)
        self.at("while others vanish")
        self.play(LaggedStart(*(
            track.tiles[i].animate.set_fill(FADING_TILE) for i in (1, 3, 4, 5, 6, 9, 10)
        ), lag_ratio=0.20), run_time=1.35)

        self.at("some words may slip away")
        self.play(recolor(track, (1, 3, 5, 9), EMPTY_TILE), run_time=1.45)
        self.at("A playful table game")
        self.play(FadeOut(question), run_time=0.55)
        self.play(sweep(track, wave=True, seconds=2.92))
        self.finish()


class S01Title(TitleCard):
    TITLE = FILM_TITLE
    LESSON = LESSON_TITLE

    def construct(self):
        track = WordTrack(separated=False)
        title = fit_text(self.TITLE, size=43, min_size=38, max_w=11.8, font=TITLE_FONT)
        title.move_to(point(0, 2.53))
        self.add(tabletop(), track, title)
        self.play(sweep(track, wave=True, seconds=self.narration_s))


class S02ShortTermMemory(SpokenScene):
    def construct(self):
        track = WordTrack(separated=False)
        camera = camera_outline()
        tray = memory_tray()
        self.add(tabletop(), track)
        self.at("Hearing clearly")
        self.play(Transform(track, track.position(separated=False, compact=True)),
                  FadeIn(camera, shift=UP * 0.15), run_time=1.05)

        self.at("not record speech")
        slash = Line(camera.get_corner(DL) + DL * 0.08, camera.get_corner(UR) + UR * 0.08,
                     color=RED, stroke_width=6)
        self.play(Create(slash), run_time=0.65)
        self.at("a video camera", lead=0)
        self.play(FadeOut(camera), FadeOut(slash), run_time=0.72)

        self.at("To say words back")
        self.play(FadeIn(tray, shift=UP * 0.21), run_time=1.15)
        preview = tile_face(width=1.12, height=0.98, color=GOLD)
        preview.move_to(point(0, 0.96))
        self.at("briefly hold")
        self.play(FadeIn(preview), run_time=0.32)
        self.play(preview.animate.move_to(tray), run_time=0.83)
        label = memory_label(tray)
        self.at("short term memory")
        self.play(FadeIn(label), FadeOut(preview), run_time=0.58)
        room = boxed_label("room number", size=37, pad=0.26).move_to(tray)
        room.box.set_fill("#806127", opacity=1).set_stroke(GOLD, width=3)
        room.box.move_to(point(0, 1.02))
        self.at("a friend's room number")
        self.play(FadeIn(room.box), run_time=0.35)
        self.play(room.box.animate.move_to(tray), run_time=0.72)
        self.play(FadeIn(room.label), run_time=0.32)
        self.at("down the hall", lead=-0.45)
        self.play(FadeOut(room), run_time=0.67)

        self.at("Twelve spoken words")
        self.play(memory_pulses(track, tray))
        self.finish()


class S03SpotAndSetup(SpokenScene):
    def construct(self):
        track = WordTrack(separated=False, compact=True)
        tray = memory_tray()
        memory = memory_label(tray)
        self.add(tabletop(), track, tray, memory)
        self.at("say the words back")
        self.play(FadeOut(tray, shift=UP * 0.22), FadeOut(memory),
                  Transform(track, track.position(separated=False)), run_time=1.18)

        self.at("where they were")
        self.play(sweep(track, seconds=2.15))
        effect = T("Serial position effect", 45, weight=BOLD).move_to(point(0, 2.81))
        self.at("serial position effect")
        self.play(FadeIn(effect, shift=UP * 0.11), run_time=0.65)

        self.at("You divide twelve")
        self.play(Transform(track, track.position()), run_time=1.02)
        zone_labels = VGroup(*(
            T(label, 32, color, weight=BOLD).move_to(point(x, 1.90))
            for label, x, color in zip(
                ("1 to 4: beginning", "5 to 8: middle", "9 to 12: end"),
                (-3.95, 0, 3.95), ZONE_COLORS
            )
        ))
        self.at("three equal zones")
        self.play(assemble(zone_labels, 1.18))

        digits = VGroup(*(
            M(token, 43, color).move_to(point(x, -2.17))
            for token, x, color in (
                ("4", -3.95, GREEN), ("+", -1.96, TEXT), ("4", 0, ORANGE),
                ("+", 1.96, TEXT), ("4", 3.95, BLUE), ("= 12", 5.40, TEXT),
            )
        ))
        self.at("Four plus four plus")
        self.play(assemble(digits, 1.84))
        self.finish()


class S04SteadyPace(SpokenScene):
    def construct(self):
        track = WordTrack()
        self.add(tabletop(), track)
        paper = hidden_list()
        self.at("Keep the lists hidden")
        self.play(FadeIn(paper, shift=LEFT * 0.43), run_time=0.86)

        pace = ValueTracker(0)
        ring = timer_face(pace, "1 word / 2 s", counting=False)
        self.at("use an even voice")
        self.play(FadeIn(ring), recolor(track, range(12), MUTED_TILE), run_time=0.73)
        formula = equation((("12", TEXT), ("×", TEXT), ("2 s", GOLD), ("≈", TEXT), ("24 s", GOLD)),
                           center=point(-3.27, 2.58), size=35, gap=0.16)
        self.at("for a fair test")
        read_time = 10.22
        show_formula_at = self.t_of("Twelve words times") - 0.20 - self.elapsed()
        self.play(
            sweep(track, wave=True, seconds=read_time),
            pace.animate(run_time=read_time, rate_func=linear).set_value(12),
            Succession(Wait(show_formula_at), FadeOut(paper, run_time=0.30),
                       assemble(formula, 3.32)),
        )

        self.at("In round one")
        for part in ring:
            part.clear_updaters()
        self.play(FadeOut(formula), FadeOut(ring), run_time=0.56)
        tally = tally_strip(1)
        self.at("recalls right away")
        self.play(FadeIn(tally, shift=UP * 0.25), run_time=0.82)
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        track = WordTrack()
        tally = tally_strip(1)
        card = predict_prompt()
        self.add(tabletop(), track, tally)
        self.at("test a common guess")
        self.play(FadeOut(tally), recolor(track, range(12), MUTED_TILE), run_time=1.09)

        self.at("Words one to four")
        self.play(sweep(track, range(4), wave=True, seconds=2.32))
        self.at("eight more words")
        self.play(sweep(track, range(4, 12), settle=MUTED_TILE, wave=True, seconds=2.68))

        self.at("Since those earliest words")
        self.play(FadeIn(card.question, shift=UP * 0.12), run_time=0.87)
        self.at("must they disappear first")
        self.play(FadeIn(card.chips[0], shift=UP * 0.15), run_time=0.94)
        self.play(FadeIn(card.chips[1], shift=UP * 0.21), run_time=1.42)
        self.finish()


class S06PredictPause(PredictPause):
    """Recreate the exact unanswered frame for the intentional thinking hold."""

    def construct(self):
        self.add(tabletop(), predict_track(), predict_prompt())
        self.wait(self.narration_s)


class S07RevealAndGuidingIdea(SpokenScene):
    def construct(self):
        track = predict_track()
        card = predict_prompt()
        self.add(tabletop(), track, card)
        self.at("Not necessarily")
        self.play(card.chips[1][0].animate.set_fill("#466F3B", 1).set_stroke(GREEN, 4),
                  run_time=0.63)
        self.at("When the first words arrive", lead=0.8)
        self.play(FadeOut(card), run_time=0.65)

        self.at("When the first words arrive")
        self.play(recolor(track, range(12), EMPTY_TILE), run_time=0.31)
        self.play(sweep(track, range(4), seconds=1.52))
        fewer = T("fewer words competing", 40, GREEN).move_to(point(0, 2.65))
        self.at("fewer other words compete")
        self.play(FadeIn(fewer), run_time=0.65)

        self.at("early words do not always")
        self.play(sweep(track, range(4, 12), settle=MUTED_TILE, seconds=2.32))
        varies = T("counts vary widely", 36, GREEN).move_to(point(-3.70, 2.59))
        self.at("beginning counts vary")
        self.play(swap(fewer, varies, run_time=0.79),
                  recolor(track, (1, 3), MUTED_TILE))
        self.play(recolor(track, (0, 3), PAPER), run_time=0.70)

        icons = guiding_symbols()
        self.at("List spot")
        self.play(FadeOut(varies), run_time=0.30)
        self.play(FadeIn(icons[0], shift=UP * 0.20), run_time=0.47)
        self.at("counting pauses")
        self.play(FadeIn(icons[1], shift=UP * 0.20), run_time=0.59)
        self.at("shorter sets")
        self.play(FadeIn(icons[2], shift=UP * 0.20), recolor(track, range(12), PAPER),
                  run_time=1.02)
        self.finish()


class S08Round2Pause(SpokenScene):
    def construct(self):
        track = WordTrack()
        icons = guiding_symbols()
        self.add(tabletop(), track, icons)
        self.at("Next")
        self.play(FadeOut(icons), recolor(track, range(12), EMPTY_TILE), run_time=0.71)
        badge = boxed_label("Round 2", color=TEXT, size=32, fill_opacity=0.10).move_to(point(-4.55, 2.57))
        self.at("round two tests")
        self.play(FadeIn(badge, shift=RIGHT * 0.20), run_time=0.49)
        self.at("a fresh 12 word list")
        self.play(sweep(track, wave=True, seconds=4.65))

        timer_value = ValueTracker(0)
        timer = timer_face(timer_value, "20 s counting", counting=True)
        self.at("your child counts aloud")
        self.play(FadeIn(timer), run_time=0.44)
        self.play(timer_value.animate(rate_func=linear).set_value(20), run_time=5.79)

        self.at("At the beep")
        for part in timer.get_family():
            part.clear_updaters()
        self.play(timer[0].animate.set_stroke(GOLD, 6, opacity=1), run_time=0.16)
        self.play(FadeOut(timer), run_time=0.39)
        self.at("says back remembered words")
        self.play(FadeIn(tally_strip(2), shift=UP * 0.25), run_time=1.13)
        self.finish()


class S09Round3Split(SpokenScene):
    def construct(self):
        track = WordTrack()
        badge = boxed_label("Round 2", color=TEXT, size=32, fill_opacity=0.10).move_to(point(-4.55, 2.57))
        tally = tally_strip(2)
        self.add(tabletop(), track, badge, tally)
        next_badge = boxed_label("Round 3", color=TEXT, size=32, fill_opacity=0.10).move_to(badge)
        self.at("Round 3 breaks")
        self.play(swap(badge, next_badge, run_time=0.75), FadeOut(tally),
                  recolor(track, range(12), EMPTY_TILE), run_time=0.75)
        self.at("third 12 word list")
        self.play(Transform(track, track.position(split=True)), run_time=2.23)

        formula = equation((("6", TEXT), ("+", GOLD), ("6", TEXT), ("=", GOLD), ("12", TEXT)),
                           center=point(0, -2.35), size=52)
        left_set = Line(point(-5.38, -1.71), point(-0.68, -1.71), color=GOLD, stroke_width=7)
        right_set = Line(point(0.68, -1.71), point(5.38, -1.71), color=GOLD, stroke_width=7)
        self.at("6 plus 6 equals 12")
        self.play(LaggedStart(
            AnimationGroup(Create(left_set), recolor(track, range(6), MUTED_TILE)),
            AnimationGroup(Create(right_set), recolor(track, range(6, 12), MUTED_TILE)),
            lag_ratio=0.55, run_time=1.53,
        ), assemble(formula, 1.53))

        self.at("Your child recalls")
        self.play(FadeOut(formula), FadeOut(left_set), FadeOut(right_set), run_time=0.30)
        self.play(sweep(track, range(6), seconds=1.00))
        arrow = recall_arrow(0)
        self.at("after word 6")
        self.play(FadeIn(arrow, shift=UP * 0.08), run_time=0.48)

        self.at("then hears six more words")
        self.play(sweep(track, range(6, 12), seconds=1.45))
        self.at("recalls again")
        self.play(Transform(arrow, recall_arrow(6.04)), run_time=0.61)

        self.at("keep the same three color zones")
        self.play(FadeOut(arrow), FadeOut(next_badge), run_time=0.46)
        grid = tally_grid()
        self.play(FadeIn(grid, shift=UP * 0.18), run_time=0.89)
        self.finish()


class S10ObservationNotGrade(SpokenScene):
    def construct(self):
        track = WordTrack(split=True)
        grid = tally_grid()
        self.add(tabletop(), track, grid)
        self.at("Expect surprises")
        self.play(Transform(track, track.position()), run_time=1.64)

        self.at("a general pattern")
        self.play(LaggedStart(
            recolor(track, (1, 3, 5, 7, 10), MUTED_TILE),
            recolor(track, (0, 4, 8, 11), MUTED_TILE),
            lag_ratio=0.73,
        ), run_time=1.30)
        self.at("a strict rule")
        self.play(recolor(track, range(12), PAPER), run_time=0.98)

        highlight = track.tiles[5]
        spark = Star(n=4, outer_radius=0.20, inner_radius=0.065,
                     fill_color=GOLD, fill_opacity=1, stroke_width=0)
        spark.move_to(highlight.get_top() + UP * 0.36)
        self.at("A familiar thought")
        self.play(highlight.animate.set_fill(GOLD), GrowFromCenter(spark), run_time=0.79)
        self.at("one word stick", lead=0)
        self.play(spark.animate.set_opacity(0.62), run_time=0.48)

        ghost_outline = DashedVMobject(
            tile_face(width=0.96, height=1.38).set_fill(opacity=0).set_stroke(PAPER, 4),
            num_dashes=13,
        )
        ghost = VGroup(tile_face(width=0.80, height=1.21).set_fill(PAPER, 0.72),
                       ghost_outline).move_to(point(1.33, 2.22))
        self.at("may pull in a related word")
        self.play(FadeIn(ghost, shift=LEFT * 0.34), FadeOut(spark), run_time=0.78)
        self.at("Leave any word from outside")
        self.play(ghost.animate.move_to(point(5.35, 2.22)), run_time=1.76)
        self.play(FadeOut(ghost, shift=RIGHT * 0.38), highlight.animate.set_fill(PAPER), run_time=0.71)

        icon = clipboard()
        rule = caption("observation, not a score", size=38, y=-2.26).set_x(0.98)
        self.at("Treat every tally")
        self.play(FadeOut(grid), run_time=0.41)
        self.play(FadeIn(icon, shift=UP * 0.17), run_time=0.64)
        self.at("playful observation")
        self.play(FadeIn(rule, shift=UP * 0.08), run_time=0.63)
        self.finish()


class S11ReturnAndHandoff(SpokenScene):
    def construct(self):
        track = WordTrack()
        sheet, pencil, markers, timer = supplies()
        self.add(tabletop(), track)
        self.at("gather paper")
        self.play(FadeIn(sheet, shift=DOWN * 0.22), run_time=0.63)
        self.at("a pencil")
        self.play(FadeIn(pencil, shift=DOWN * 0.19), run_time=0.63)
        self.at("three colored markers")
        self.play(assemble(markers, 0.85))
        self.at("and a timer")
        self.play(FadeIn(timer, shift=DOWN * 0.22), run_time=0.58)

        self.at("Predict together")
        self.play(FadeOut(sheet), FadeOut(pencil), FadeOut(markers), run_time=0.48)
        predict = T("Predict before each round", 40, weight=BOLD).move_to(point(-1.03, 2.58))
        grid = tally_grid()
        self.play(FadeIn(predict, shift=UP * 0.12), run_time=0.54)
        self.play(FadeIn(grid, shift=UP * 0.19), run_time=0.83)

        self.at("Where a word lands")
        self.play(FadeOut(predict), FadeOut(grid), run_time=0.43)
        self.play(sweep(track, wave=True, seconds=1.22))
        self.at("a counting break")
        self.play(Rotate(timer[1], -TAU, about_point=timer[0].get_center(), rate_func=linear),
                  run_time=0.88)
        self.at("smaller groups")
        self.play(Transform(track, track.position(split=True)), run_time=1.55)

        self.at("Let your tallies show")
        self.play(FadeOut(timer), FadeIn(tally_grid(), shift=UP * 0.19), run_time=0.89)
        self.play(recolor(track, (0, 3, 5, 8, 11), GOLD), run_time=0.76)
        self.finish()


class S12End(EndCard):
    LINE = "List spot, counting pauses, and shorter sets can change what sticks."
