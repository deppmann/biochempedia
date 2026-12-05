"""From One Day to One Year.

BLUE: light and day length. RED: warmth. Pale slate: winter cold.
Indigo: soil moisture. GOLD: inner timing. GREEN: biological responses.
Neutral slate: dial faces, tracks, and diagram structure.
"""
from bp_parts import *


CENTER = np.array([0.0, 0.12, 0.0])
YEAR_R = 3.29
INNER_R = 2.04
DAILY_R = 2.94
FACE = "#28394D"
INNER_FACE = "#263449"
NIGHT = "#172338"
TRACK = "#43576F"
LIGHT = "#32687C"
MOIST_SOIL = "#474672"
COLD_FILL = "#697D9A"
COLD_HIGHLIGHT = "#8093B4"
COLD_TEXT = "#B7C8E4"
WARM_FILL = "#A64643"

TREE_AT = np.array([-4.92, 0.5, 0.0])
NORTH_AT = np.array([4.94, 1.39, 0.0])
SOUTH_AT = np.array([4.94, -0.37, 0.0])
HOG_AT = np.array([4.94, -1.83, 0.0])
OWL_AT = np.array([-4.91, 0.0, 0.0])
SQUIRREL_AT = np.array([4.91, 0.0, 0.0])
START_DAY = 142
OPENING_DAY = 250
TITLE_DAY = 260
SUMMER_DAY = 217
FALL_DAY = 289
WINTER_DAY = 328
QUESTION = "VANISH OR\nCONTINUE?"
QUESTION_ACTIVE = "#65512D"
CARD = {"size": 38, "max_w": 3.75, "y": 1.98, "left": 3.64}


def radial(angle):
    return np.array([np.cos(angle), np.sin(angle), 0.0])


def date_angle(day):
    return PI / 2 - TAU * (day - 1) / 365


def year_point(day, radius):
    return CENTER + radius * radial(date_angle(day))


def label(text, x, y, color=TEXT, size=30):
    return T(text, size, color, weight=SEMIBOLD).move_to([x, y, 0])


def sector(inner, outer, start, span, color, opacity=1):
    # AnnularSector is built around the origin, even for a partial arc.
    return AnnularSector(inner_radius=inner, outer_radius=outer,
                         start_angle=start, angle=span, stroke_width=0,
                         fill_color=color, fill_opacity=opacity).shift(CENTER)


def face(radius, color):
    return Circle(radius, stroke_color=TRACK, stroke_width=2.4,
                  fill_color=color, fill_opacity=1).move_to(CENTER)


def ticks(radius, count, start=PI / 2, major=3):
    return VGroup(*[
        Line(CENTER + (radius - (0.15 if i % major == 0 else 0.08)) * radial(a),
             CENTER + radius * radial(a), stroke_width=2.3, color=GREY)
        for i, a in enumerate(start - TAU * np.arange(count) / count)
    ])


def year_face():
    """The seasonal instrument shares a fixed date geometry in every wide view."""
    return VGroup(face(YEAR_R, FACE), ticks(3.24, 24, major=6)).set_z_index(-1)


def day_face(radius=DAILY_R):
    return VGroup(face(radius, INNER_FACE), ticks(radius - 0.04, 24, major=6))


def day_band(radius=DAILY_R, phase=0):
    inside, outside = radius * 0.64, radius * 0.92
    dark = sector(inside, outside, 0, TAU, NIGHT)
    lit = sector(inside, outside, phase - PI / 2, PI, LIGHT)
    edge = Arc(radius=outside - 0.025, start_angle=phase - PI / 2, angle=PI,
               arc_center=CENTER, color=BLUE, stroke_width=5)
    return VGroup(dark, lit, edge)


def day_hours():
    return M("24 h", 32, TEXT).move_to(CENTER)


def rhythm(radius=DAILY_R, phase=0):
    """A clock-face schematic of one activity peak in each daily cycle."""
    def point(angle):
        distance = radius * (0.52 + 0.082 * np.cos(angle))
        return CENTER + distance * radial(angle + phase)

    wave = VMobject(color=GOLD, stroke_width=7)
    wave.set_points_smoothly([point(a) for a in np.linspace(0, TAU, 49)])
    peak = Dot(point(0), radius=0.15 if radius == DAILY_R else 0.105, color=GOLD)
    return VGroup(wave, peak)


def day_length(day):
    """Relative day length from the lesson's YearDial.astro model."""
    return 0.5 + 0.5 * np.cos(TAU * (day - 172) / 365)


def air_temperature(day):
    """Baseline average temperature from YearDial.astro, in relative units."""
    degrees = 11.5 - 13.5 * np.cos(TAU * (day - 20) / 365)
    return np.clip((degrees + 3) / 32, 0, 1)


def year_cues(day):
    """Read the two model values at the same date, as lengths on annular scales."""
    end = date_angle(day)
    spans = (0.16 + 1.65 * day_length(day), 0.16 + 1.65 * air_temperature(day))
    light = sector(2.68, 2.91, end, spans[0], BLUE)
    temperature = sector(2.99, 3.21, end, spans[1], RED)
    cursor = Line(year_point(day, 2.60), year_point(day, 3.26),
                  color=TEXT, stroke_width=4)
    return VGroup(light, temperature, cursor)


def wide_day(phase=0):
    return VGroup(day_face(INNER_R), day_band(INNER_R, phase))


def solid_ellipse(w, h, color=GREEN, opacity=0.85):
    return Ellipse(width=w, height=h, stroke_color=color, stroke_width=2.5,
                   fill_color=color, fill_opacity=opacity)


def monarch(height=1.05):
    """Paired forewings and hindwings around a slender body."""
    left = VGroup(
        solid_ellipse(0.91, 0.58).rotate(-0.47).shift([-0.43, 0.18, 0]),
        solid_ellipse(0.66, 0.44, opacity=0.57).rotate(0.42).shift([-0.34, -0.21, 0]),
    )
    right = left.copy().flip(UP, about_point=ORIGIN)
    body = solid_ellipse(0.12, 0.79)
    antennae = VGroup(
        Line([0, 0.32, 0], [-0.17, 0.50, 0], color=GREEN, stroke_width=2.5),
        Line([0, 0.32, 0], [0.17, 0.50, 0], color=GREEN, stroke_width=2.5),
    )
    return VGroup(left, right, body, antennae).set_height(height)


def twig(height=1.60, opened=False):
    """A cherry twig with the same stem and bud base in both states."""
    stem = Line([-0.49, -0.55, 0], [0.25, 0.32, 0], color=GREEN, stroke_width=7)
    fork = Line([-0.20, -0.21, 0], [-0.42, 0.14, 0], color=GREEN, stroke_width=5)
    small = solid_ellipse(0.20, 0.32).rotate(0.50).move_to([-0.43, 0.22, 0])
    tip = solid_ellipse(0.31, 0.52, opacity=0.64).rotate(-0.43).move_to([0.31, 0.50, 0])
    petals = VGroup(*[
        solid_ellipse(0.32, 0.19, opacity=0.83).rotate(a).move_to(
            np.array([0.37, 0.54, 0]) + 0.22 * radial(a))
        for a in np.linspace(0, TAU, 6)[:-1]
    ])
    petals.add(Dot([0.37, 0.54, 0], radius=0.105, color=TEXT))
    if opened:
        tip.set_opacity(0)
    else:
        petals.set_opacity(0)
    return VGroup(stem, fork, small, tip, petals).scale(height / 1.36).move_to(ORIGIN)


def groundhog(height=0.91):
    body = solid_ellipse(1.48, 0.71, opacity=0.62)
    head = solid_ellipse(0.65, 0.59).move_to([0.59, 0.23, 0])
    ear = solid_ellipse(0.18, 0.19).move_to([0.44, 0.51, 0])
    tail = solid_ellipse(0.53, 0.24).rotate(-0.23).move_to([-0.77, -0.11, 0])
    eye = Dot([0.71, 0.30, 0], radius=0.045, color=BG)
    feet = VGroup(*[solid_ellipse(0.36, 0.17).move_to([x, -0.33, 0])
                    for x in (-0.43, 0.47)])
    return VGroup(tail, feet, body, head, ear, eye).set_height(height)


def owl():
    body = solid_ellipse(1.10, 1.38, opacity=0.62)
    head = solid_ellipse(1.05, 0.83).move_to([0, 0.49, 0])
    brows = Polygon([-0.52, 0.52, 0], [-0.50, 0.99, 0], [-0.16, 0.73, 0],
                    [0.16, 0.73, 0], [0.50, 0.99, 0], [0.52, 0.52, 0],
                    stroke_width=0, fill_color=GREEN, fill_opacity=1)
    eyes = VGroup(*[
        VGroup(Dot([x, 0.48, 0], 0.17, color=TEXT),
               Dot([x, 0.48, 0], 0.069, color=BG))
        for x in (-0.22, 0.22)
    ])
    beak = Triangle(stroke_width=0, fill_color=BG, fill_opacity=1)
    beak.scale(0.11).rotate(PI).move_to([0, 0.25, 0])
    return VGroup(body, brows, head, eyes, beak).move_to(OWL_AT)


def squirrel():
    tail = solid_ellipse(0.76, 1.31, opacity=0.69).rotate(0.23).move_to([-0.53, 0.33, 0])
    body = solid_ellipse(0.92, 0.69).move_to([0, -0.18, 0])
    head = solid_ellipse(0.53, 0.52).move_to([0.42, 0.17, 0])
    ear = solid_ellipse(0.19, 0.34).rotate(0.28).move_to([0.30, 0.45, 0])
    eye = Dot([0.53, 0.24, 0], 0.045, color=BG)
    return VGroup(tail, body, ear, head, eye).move_to(SQUIRREL_AT)


def arrow(start, end, color, width=5):
    return Arrow(start, end, color=color, buff=0, stroke_width=width,
                 tip_length=0.22, max_tip_length_to_length_ratio=0.30)


def cue_key():
    return VGroup(label("DAY LENGTH", -4.92, 2.67, BLUE),
                  label("AIR TEMPERATURE", 4.87, 2.67, RED))


def opening_life():
    return VGroup(twig(opened=True).move_to(TREE_AT), monarch().move_to(NORTH_AT),
                  groundhog().move_to(HOG_AT))


def daily_animals():
    return VGroup(owl(), squirrel())


def prediction_question(active=True):
    card = question_card(QUESTION, **CARD)
    back = RoundedRectangle(width=card.width + 0.54, height=card.height + 0.56,
                            corner_radius=0.15, stroke_width=0,
                            fill_color=QUESTION_ACTIVE if active else "#403322",
                            fill_opacity=1).move_to(card)
    return VGroup(back, card)


def dark_world():
    return VGroup(day_face(), day_band()[0], day_hours(), rhythm(), daily_animals())


class S01Hook(SpokenScene):
    def construct(self):
        year = year_face()
        day = wide_day(-PI)
        date = ValueTracker(START_DAY)
        bands = always_redraw(lambda: year_cues(date.get_value()))
        life = opening_life()
        tree, butterfly, hog = life
        bud = twig().move_to(TREE_AT)
        butterfly.shift(DOWN * 0.58)
        question = label("Timing without\na calendar?", -4.93, 2.34, TEXT, 35)
        self.add(year, day, bud, butterfly, hog)

        self.at("without a calendar")
        self.play(FadeIn(question), run_time=0.8)
        self.at("Watch one dial")
        self.play(FadeOut(question),
                  Rotate(day[1][1:], PI / 2, about_point=CENTER), run_time=2.8)
        self.at("blue light band turns")
        self.play(Rotate(day[1][1:], PI / 2, about_point=CENTER),
                  run_time=2.2, rate_func=linear)
        self.at("red temperature band")
        self.add(bands)
        self.play(date.animate.set_value(OPENING_DAY), run_time=3.35, rate_func=linear)
        self.at("living things change")
        self.play(Transform(bud, tree), butterfly.animate.move_to(NORTH_AT),
                  run_time=1.80, rate_func=smooth)
        self.finish()


class S02Title(TitleCard):
    LESSON = "Daily and Seasonal Rhythms"
    TITLE = "From One Day to One Year"

    def construct(self):
        day = wide_day()
        date = ValueTracker(OPENING_DAY)
        bands = always_redraw(lambda: year_cues(date.get_value()))
        first_line, second_line = self.TITLE.split(" to ", 1)
        title = VGroup(T(first_line, 44, TEXT, font=TITLE_FONT),
                       T(f"to {second_line}", 44, TEXT, font=TITLE_FONT)).arrange(DOWN, buff=0.10)
        words = VGroup(T(self.LESSON, 28, BLUE), title)
        words.arrange(DOWN, buff=0.22)
        plate = RoundedRectangle(width=words.width + 0.74, height=words.height + 0.57,
                                 corner_radius=0.12, stroke_width=0,
                                 fill_color=BG, fill_opacity=1)
        self.add(year_face(), day, bands, opening_life())
        self.add(plate.set_z_index(3), words.set_z_index(4))
        self.play(Rotate(day[1][1:], PI / 2, about_point=CENTER),
                  date.animate.set_value(TITLE_DAY), run_time=self.narration_s, rate_func=linear)


class S03Daily(SpokenScene):
    def construct(self):
        year, bands, life = year_face(), year_cues(TITLE_DAY), opening_life()
        day = wide_day(PI / 2)
        lights = label("LIGHT AND DARK", 4.83, 2.59, BLUE)
        clock = label("INNER RHYTHM", -4.79, 2.59, GOLD)
        wave = rhythm(phase=-PI / 2)
        ow, sq = daily_animals()
        ow_name = place_label(label("Owl · night", 0, 0, GREEN), ow, dirs=(DOWN,), buff=0.30)
        sq_name = place_label(label("Squirrel · day", 0, 0, GREEN), sq, dirs=(DOWN,), buff=0.30)
        self.add(year, day, bands, life)

        self.at("Start with the inner dial")
        self.play(FadeOut(year), FadeOut(bands), FadeOut(life),
                  Transform(day[0], day_face()),
                  Transform(day[1], day_band(phase=PI / 2)), run_time=1.9)
        self.at("circadian rhythm")
        self.play(Create(wave[0]), run_time=1.35)
        self.play(FadeIn(wave[1]), FadeIn(day_hours()), FadeIn(clock), run_time=0.58)
        self.at("Light and darkness")
        self.play(Rotate(wave, PI / 2, about_point=CENTER),
                  Rotate(day[1][1:], -PI / 2, about_point=CENTER),
                  run_time=2.2, rate_func=linear)
        self.play(FadeIn(lights), run_time=0.42)
        self.at("Many owls")
        self.play(FadeIn(ow, shift=UP * 0.4), run_time=1.2)
        self.play(FadeIn(ow_name), run_time=0.50)
        self.at("Tree squirrels")
        self.play(FadeIn(sq, shift=UP * 0.4), run_time=1.2)
        self.play(FadeIn(sq_name), run_time=0.50)
        self.at("Yet the rhythm")
        self.play(Rotate(wave, TAU, about_point=CENTER), run_time=2.9, rate_func=linear)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        face_bg, dark, hours, wave, animals = dark_world()
        _, lit, edge = day_band()
        lights = label("LIGHT AND DARK", 4.83, 2.59, BLUE)
        clock = label("INNER RHYTHM", -4.79, 2.59, GOLD)
        animals_names = VGroup(*[
            place_label(label(text, 0, 0, GREEN), animal, dirs=(DOWN,), buff=0.30)
            for text, animal in zip(("Owl · night", "Squirrel · day"), animals)
        ])
        question = prediction_question(active=False)
        self.add(face_bg, dark, lit, edge, hours, wave, animals, lights, clock, animals_names)

        self.at("Here is your prediction")
        self.play(FadeOut(animals_names), FadeOut(clock), run_time=1.2)
        self.at("blue light band disappears")
        self.play(FadeOut(lit), FadeOut(edge), FadeOut(lights), run_time=2.7)
        self.at("Will the gold")
        self.play(FadeIn(question[0]), run_time=0.64)
        self.at("vanish at once")
        self.play(FadeIn(question[1]), run_time=0.83)
        self.at("Watch the gold marker")
        spot = Circle(radius=0.76, stroke_width=0,
                      fill_color="#876639", fill_opacity=1).move_to(wave[1])
        halo = Circle(radius=0.25, color=GOLD, stroke_width=4).move_to(wave[1])
        wave.set_z_index(1)
        self.play(FadeIn(spot), FadeIn(halo), run_time=0.64)
        self.play(halo.animate.scale(1.24).set_stroke(opacity=0.55), run_time=1.45)
        self.at("Choose before")
        self.play(FadeOut(spot), FadeOut(halo),
                  question[0].animate.set_fill(QUESTION_ACTIVE), run_time=2.07)
        self.finish()


class S05Pause(PredictPause):
    QUESTION = QUESTION
    CARD = CARD
    RING_AT = (5.0, -2.05, 0)
    SECONDS = 4.5

    def backdrop(self):
        return dark_world()

    def construct(self):
        # Hold the dial and marker at the exact prediction frame.
        ring, run = countdown(self.SECONDS, center=self.RING_AT, radius=0.98)
        ring[0].set_fill(opacity=0)
        self.add(self.backdrop(), prediction_question(), ring)
        self.play(run, rate_func=lambda alpha: 1 - alpha)


class S06Reveal(SpokenScene):
    def construct(self):
        face_bg, dark, hours, wave, animals = dark_world()
        question = prediction_question()
        self.add(face_bg, dark, hours, wave, animals, question)
        timing = label("INNER\nTIMING", -4.89, 2.05, GOLD, 35)
        in_step = label("KEPT IN\nSTEP", 4.86, 2.05, BLUE, 35)

        self.at("In many animals")
        self.play(FadeOut(question), run_time=0.70)
        self.at("keeps circling")
        self.play(Rotate(wave, TAU, about_point=CENTER), run_time=2.55, rate_func=linear)
        self.at("some timing")
        self.play(Rotate(wave, PI, about_point=CENTER), run_time=2.6, rate_func=linear)
        self.play(FadeIn(timing), run_time=0.48)
        self.at("Outside light")
        _, lit, edge = day_band(phase=PI + 0.64)
        self.play(FadeIn(lit), FadeIn(edge), run_time=1.21)
        self.bring_to_front(wave, hours, animals)
        self.at("inner rhythm lined up")
        self.play(Rotate(wave, 0.64, about_point=CENTER), run_time=1.8)
        self.play(FadeIn(in_step), run_time=0.49)
        self.at("work together")
        self.play(Rotate(wave, PI - 0.64, about_point=CENTER),
                  Rotate(VGroup(lit, edge), PI - 0.64, about_point=CENTER),
                  run_time=1.65, rate_func=linear)
        self.finish()


BASE = np.array([0.75, -1.28, 0.0])


def shoot_center(s, curvature):
    return BASE + np.array([(np.cos(curvature * s) - 1) / curvature,
                            np.sin(curvature * s) / curvature, 0])


def shoot_cells(curvature, lit_length=2.95):
    """Arc geometry keeps lit-side length fixed as shaded cells lengthen."""
    half_width = 0.39
    length = lit_length / (1 - curvature * half_width)

    def edge(s, side):
        angle = curvature * s
        return shoot_center(s, curvature) + side * half_width * radial(angle)

    rows = VGroup()
    for s0, s1 in zip(np.linspace(0, length, 6)[:-1], np.linspace(0, length, 6)[1:]):
        for side, fill in ((-1, 0.39), (1, 0.81)):
            rows.add(Polygon(edge(s0, 0), edge(s0, side), edge(s1, side), edge(s1, 0),
                             stroke_color=GREEN, stroke_width=2.8, fill_color=GREEN,
                             fill_opacity=fill))
    top = shoot_center(length, curvature)
    leaves = VGroup(*[
        solid_ellipse(1.15, 0.48).rotate(side * 0.49)
        .shift(np.array([side * 0.49, 0.23, 0]))
        for side in (-1, 1)
    ])
    leaves.rotate(length * curvature, about_point=ORIGIN).shift(top)
    return VGroup(rows, leaves)


def lamp():
    lens = RoundedRectangle(width=1.12, height=0.65, corner_radius=0.14,
                            stroke_color=BLUE, stroke_width=4,
                            fill_color=BLUE, fill_opacity=1)
    beam = Polygon([0.55, -0.16, 0], [1.96, -0.42, 0], [1.96, 0.42, 0],
                   [0.55, 0.16, 0], stroke_width=0, fill_color=LIGHT, fill_opacity=1)
    rays = VGroup(*[
        Line([0.56, 0, 0], [1.65, dy, 0], stroke_width=3, color=BLUE)
        for dy in (-0.23, 0, 0.23)
    ])
    return VGroup(beam, rays, lens)


def root_curve(turn):
    """Schematic direction of new root growth into the wetter patch."""
    main = VMobject(color=GREEN, stroke_width=11)
    main.set_points_smoothly([
        BASE + np.array([-turn * s * s, -1.50 * s, 0])
        for s in np.linspace(0, 1, 21)
    ])
    return main


class S07Tropism(SpokenScene):
    def construct(self):
        face_bg, dark, hours, wave, animals = dark_world()
        light = day_band()[1:]
        boundary = face_bg[0]
        self.add(boundary, face_bg[1], dark, light, hours, wave, animals)
        shoot = shoot_cells(0.0001, lit_length=2.02)
        name = label("TROPISM", 0, 3.52, GREEN, 36)
        soil = RoundedRectangle(width=11.3, height=1.66, corner_radius=0.21,
                                stroke_width=0, fill_color=FACE, fill_opacity=1)
        soil.move_to([0, -2.11, 0])
        tag = scope_tag("schematic", 28, TEXT)
        straight_root = root_curve(0.04)

        self.at("Not every response")
        self.play(FadeOut(VGroup(dark, hours, wave, animals, light, face_bg[1])), run_time=0.4)
        self.play(ReplacementTransform(boundary, shoot), FadeIn(soil), run_time=1.4)
        self.bring_to_front(shoot)
        self.play(Create(straight_root), FadeIn(tag), run_time=0.73)
        self.at("A tropism")
        self.play(FadeIn(name), run_time=0.61)
        self.at("plant growth")
        self.play(Transform(shoot, shoot_cells(0.015)), run_time=2.13)

        self.at("Light moves")
        lamp_icon = lamp().scale(0.68, about_point=ORIGIN)
        aim = np.array([0.60, 1.17, 0.0])

        def aim_lamp(mob, progress):
            across = 1 - 2 * progress
            position = np.array([0.40 + 4.55 * across, 2.84 - 1.51 * across**2, 0.0])
            angle = angle_of_vector(aim - position)
            mob.become(lamp_icon.copy().rotate(angle, about_point=ORIGIN).shift(position))

        source = lamp_icon.copy()
        aim_lamp(source, 0)
        self.add(source)
        self.bring_to_front(shoot)
        self.play(UpdateFromAlphaFunc(source, aim_lamp), run_time=2.55)
        lit = label("LIT SIDE", -2.66, -0.41, BLUE)
        shade = label("SHADED SIDE", 3.62, -0.41, GREEN)
        self.at("Cells lengthen more")
        self.play(Transform(shoot, shoot_cells(0.072)), run_time=1.17)
        self.play(FadeIn(lit), FadeIn(shade), run_time=0.46)
        self.at("new growth bends")
        self.play(Transform(shoot, shoot_cells(0.23)), run_time=2.35)

        self.at("Roots can also curve")
        wet = RoundedRectangle(width=4.15, height=1.20, corner_radius=0.16,
                               stroke_width=0, fill_color=MOIST_SOIL, fill_opacity=1)
        wet.move_to([-2.75, -2.22, 0])
        wetter = label("WETTER SOIL", -3.22, -2.33, TEXT)
        self.play(FadeOut(lit), FadeOut(shade), FadeOut(source),
                  FadeIn(wet), FadeIn(wetter), run_time=0.68)
        self.bring_to_front(straight_root)
        self.play(Transform(straight_root, root_curve(2.09)), run_time=1.42)
        self.finish()


def hog_bar(tracker):
    """Qualitative body temperature, with the biological response in green."""
    width = 2.28
    center = np.array([HOG_AT[0], -2.68, 0])
    track = RoundedRectangle(width=width, height=0.48, corner_radius=0.12,
                             stroke_color=TRACK, stroke_width=2,
                             fill_color=INNER_FACE, fill_opacity=1).move_to(center)
    left = center + LEFT * (width / 2 - 0.06)

    def fill():
        w = (width - 0.12) * tracker.get_value()
        return RoundedRectangle(width=w, height=0.36, corner_radius=0.055,
                                stroke_width=0, fill_color=GREEN,
                                fill_opacity=1).move_to(left + RIGHT * w / 2)

    return VGroup(track, always_redraw(fill))


def response_labels():
    return VGroup(label("DORMANCY", TREE_AT[0], -0.75, GREEN),
                  label("MIGRATION", NORTH_AT[0], 1.24, GREEN),
                  label("HIBERNATION", HOG_AT[0], -1.16, GREEN))


def seasonal_life(migrated=False):
    return VGroup(twig(opened=not migrated).move_to(TREE_AT),
                  monarch().move_to(SOUTH_AT if migrated else NORTH_AT),
                  groundhog().move_to(HOG_AT))


def migration_arrow():
    return arrow(NORTH_AT + LEFT * 1.35, SOUTH_AT + LEFT * 1.35, GREEN)


def autumn_leaves():
    return VGroup(*[
        solid_ellipse(0.27, 0.49, opacity=0.82).rotate(angle).move_to([x, y, 0])
        for x, y, angle in [(-5.78, 0.91, -0.5), (-4.42, 1.32, 0.16), (-4.10, 0.44, 0.58)]
    ])


class S08Seasons(SpokenScene):
    def construct(self):
        year, day = year_face(), wide_day()
        date = ValueTracker(SUMMER_DAY)
        bands = always_redraw(lambda: year_cues(date.get_value()))
        key = cue_key()
        tree, butterfly, hog = seasonal_life()
        dormancy, migration, hibernation = response_labels()
        hog_temp = ValueTracker(0.97)
        meter = hog_bar(hog_temp)
        temp_title = label("BODY TEMPERATURE", 4.76, -3.15, TEXT, 28)
        tag = scope_tag("schematic", 28, TEXT).move_to([-4.94, -3.31, 0])
        fall = label("FALL", 0, -0.32, TEXT, 36)

        focused = day_face()
        old_band = day_band()
        self.add(focused, old_band)
        self.at("widen back to the year")
        self.play(Transform(focused, day[0]), Transform(old_band, day[1]),
                  FadeIn(year), run_time=1.24)
        self.remove(focused, old_band)
        self.add(day, bands)
        self.play(FadeIn(key), run_time=0.50)
        self.at("Shorter days")
        self.play(date.animate.set_value(263), run_time=3.85, rate_func=linear)
        self.play(FadeIn(fall), run_time=0.38)
        self.at("Monarchs migrate")
        route = migration_arrow()
        self.add(butterfly)
        self.play(GrowArrow(route), butterfly.animate.move_to(SOUTH_AT),
                  run_time=1.44)
        self.play(FadeOut(route), FadeIn(migration), run_time=0.45)
        self.at("Tree buds become dormant")
        self.add(tree)
        self.play(Transform(tree, twig().move_to(TREE_AT)), run_time=1.21)
        self.play(FadeIn(dormancy), run_time=0.42)
        self.at("Groundhogs hibernate")
        self.play(FadeIn(hog), FadeIn(meter), run_time=0.77)
        self.at("lowering body temperature")
        self.play(FadeIn(hibernation), FadeIn(temp_title), FadeIn(tag),
                  hog_temp.animate.set_value(0.15), run_time=2.99)
        self.at("Deciduous trees")
        leaves = autumn_leaves()
        self.play(FadeOut(dormancy), FadeIn(leaves), run_time=0.62)
        self.at("drop leaves")
        self.play(LaggedStart(*[
            leaf.animate.shift([dx, -2.71 + 0.22 * i, 0]).rotate(0.8 - i * 0.44)
            for i, (leaf, dx) in enumerate(zip(leaves, (-0.33, -0.23, 0.47)))
        ], lag_ratio=0.20), date.animate.set_value(FALL_DAY), run_time=2.10)
        self.play(FadeOut(leaves), FadeIn(dormancy), run_time=0.45)
        self.finish()


def rewarm_label():
    return T("COOL AND REWARM", 28, GREEN, font="Avenir Next Condensed",
             weight=SEMIBOLD).move_to([HOG_AT[0], -1.10, 0])


def winter_highlight():
    return sector(2.1, 3.24, date_angle(406), date_angle(318) - date_angle(406),
                  TRACK).set_z_index(-0.5)


def response_focus(point, height=1.56):
    return Ellipse(width=2.74, height=height, stroke_width=0,
                   fill_color="#385033", fill_opacity=1).move_to(point).set_z_index(-0.25)


class S09Survival(SpokenScene):
    def construct(self):
        year, day = year_face(), wide_day()
        date = ValueTracker(FALL_DAY)
        bands = always_redraw(lambda: year_cues(date.get_value()))
        key = cue_key()
        tree, butterfly, hog = seasonal_life(migrated=True)
        dormancy, migration, hibernation = response_labels()
        hog_temp = ValueTracker(0.15)
        meter = hog_bar(hog_temp)
        temp_title = label("BODY TEMPERATURE", 4.76, -3.15, TEXT, 28)
        tag = scope_tag("schematic", 28, TEXT).move_to([-4.94, -3.31, 0])
        fall = label("FALL", 0, -0.32, TEXT, 36)
        winter = label("WINTER", 0, -0.32, TEXT, 36)
        self.add(year, day, bands, key, tree, butterfly, hog, dormancy, migration,
                 hibernation, meter, temp_title, tag, fall)

        self.at("These responses")
        self.play(date.animate.set_value(WINTER_DAY), swap(fall, winter), run_time=2.65)
        winter_sector = winter_highlight()
        self.add(winter_sector)
        self.at("Migration changes place")
        route = migration_arrow()
        move = label("MOVE", NORTH_AT[0], 1.24, GREEN)
        self.play(GrowArrow(route), swap(migration, move), run_time=1.42)
        self.at("Dormancy slows growth")
        pause_growth = label("PAUSE GROWTH", -5.03, -0.75, GREEN)
        bud_focus = response_focus(TREE_AT)
        self.play(FadeIn(bud_focus), swap(dormancy, pause_growth), run_time=0.92)
        self.at("while life continues")
        alive = Circle(radius=0.24, color=GREEN, stroke_width=5)
        alive.move_to(tree[3].get_center())
        self.play(FadeIn(alive, scale=0.75), run_time=0.67)
        self.play(alive.animate.scale(1.21).set_stroke(opacity=0.45), run_time=1.20)
        self.at("Hibernation is animal dormancy")
        cool_rewarm = rewarm_label()
        hog_focus = response_focus(HOG_AT, height=1.0)
        self.play(FadeOut(alive), FadeOut(bud_focus), FadeIn(hog_focus),
                  swap(hibernation, cool_rewarm), run_time=1.62)
        self.at("not one unbroken sleep")
        # Bring attention to the low baseline before showing the brief warming.
        track = meter[0]
        self.play(track.animate.set_stroke(RED, width=3.6), run_time=0.92)
        self.at("briefly warm")
        self.play(hog_temp.animate.set_value(0.60),
                  hog_focus.animate.set_fill("#B77A57"),
                  track.animate.set_fill(WARM_FILL), run_time=1.10)
        self.at("then cool again")
        self.play(hog_temp.animate.set_value(0.15),
                  hog_focus.animate.set_fill("#385033"),
                  track.animate.set_fill(INNER_FACE), run_time=1.49)
        self.at("Each response helps")
        self.play(track.animate.set_stroke(TRACK, width=2),
                  FadeOut(route), FadeOut(bands), FadeOut(hog_focus),
                  FadeOut(key), run_time=1.7)
        self.finish()


def yearly_clock(phase=0, radius=2.46):
    ring = Arc(radius=radius, start_angle=phase - TAU + 0.36, angle=TAU - 0.36,
               arc_center=CENTER, color=GOLD, stroke_width=9)
    marker = Dot(CENTER + radial(phase) * radius, radius=0.16, color=GOLD)
    return VGroup(ring, marker)


def bird(center):
    silhouette = Polygon(
        [-0.63, 0.16, 0], [-0.18, 0.31, 0], [0.05, 0.13, 0],
        [0.42, 0.37, 0], [0.68, 0.38, 0], [0.32, 0.02, 0],
        [0.58, -0.04, 0], [0.32, -0.15, 0], [-0.31, -0.12, 0],
        stroke_width=0, fill_color=GREEN, fill_opacity=1)
    return silhouette.move_to(center)


class S10Clocks(SpokenScene):
    def construct(self):
        year, day, winter_sector = year_face(), wide_day(), winter_highlight()
        clock = yearly_clock(phase=PI / 2)
        clock_name = label("INNER YEARLY\nTIMING", -4.86, 2.27, GOLD, 32)
        daylight = label("FIXED DAY LENGTH", 4.85, 2.40, BLUE, 28)
        cycles = label("EATING AND\nWEIGHT CYCLES", 5.09, 0.12, GREEN, 28)
        winter = label("WINTER", 0, -0.32, TEXT, 36)
        tree, butterfly, hog = seasonal_life(migrated=True)
        move = label("MOVE", NORTH_AT[0], 1.24, GREEN)
        pause_growth = label("PAUSE GROWTH", -5.03, -0.75, GREEN)
        cool_rewarm = rewarm_label()
        meter = hog_bar(ValueTracker(0.15))
        temp_title = label("BODY TEMPERATURE", 4.76, -3.15, TEXT, 28)
        tag = scope_tag("schematic", 28, TEXT).move_to([-4.94, -3.31, 0])
        self.add(year, winter_sector, day, winter, tree, butterfly, hog, move,
                 pause_growth, cool_rewarm, meter, temp_title, tag)

        self.at("Outside cues")
        self.play(FadeOut(VGroup(winter_sector, winter, tree, butterfly, hog, move,
                                  pause_growth, cool_rewarm, meter, temp_title, tag)),
                  run_time=1.6)
        self.at("Some animals also")
        self.play(Create(clock[0]), run_time=1.70)
        self.play(FadeIn(clock[1]), FadeIn(clock_name), run_time=0.57)
        self.at("day length held steady")
        steady = sector(2.70, 2.91, -0.7, 1.25, BLUE)
        self.play(FadeIn(steady), FadeIn(daylight), run_time=1.1)
        self.at("groundhog eating")
        hog = groundhog(1.43).move_to([4.88, -1.50, 0])
        self.play(FadeIn(hog), FadeIn(cycles),
                  Rotate(clock, TAU * 2, about_point=CENTER),
                  run_time=4.15, rate_func=linear)
        self.at("seasonal behaviors are inherited")
        inherited = label("INHERITED TIMING", -4.86, 2.27, GREEN, 31)
        self.play(FadeOut(hog), FadeOut(cycles), FadeOut(steady), FadeOut(daylight),
                  swap(clock_name, inherited), run_time=0.9)
        young = monarch(1.05).move_to([-4.85, 0.92, 0])
        south = arrow([-3.78, 0.89, 0], [-3.78, -1.56, 0], GREEN)
        self.play(FadeIn(young), run_time=0.5)
        self.at("monarch can fly south")
        self.play(GrowArrow(south), young.animate.move_to([-4.85, -1.28, 0]),
                  run_time=1.95)
        self.at("some animals do learn")
        learned = label("SOME ROUTES\nARE LEARNED", 4.88, 2.10, GREEN, 30)
        birds = VGroup(bird([4.41, -1.47, 0]), bird([5.53, -0.94, 0]))
        self.play(FadeIn(learned), FadeIn(birds), run_time=0.45)
        self.play(birds.animate.shift(UP * 1.95), run_time=1.34)
        self.finish()


def temperature_sector(start, end, color):
    return sector(2.25, 3.21, date_angle(end), date_angle(start) - date_angle(end),
                  color)


class S11Refine(SpokenScene):
    def construct(self):
        year, day = year_face(), wide_day()
        bud = twig(1.03).move_to(year_point(307, 2.57))
        cursor = ValueTracker(307)
        cold = temperature_sector(307, 408, COLD_FILL)
        warm = temperature_sector(408, 468, WARM_FILL)
        cold_name = label("WINTER COLD", -4.88, 2.15, COLD_TEXT, 31)
        warm_name = label("LATER WARMTH", 4.90, 2.13, RED, 31)
        compare = twig(1.60).move_to([4.56, -0.25, 0])
        question = label("?", 5.73, 0.26, TEXT, 49)
        warm_alone = label("WARM DAY ALONE", 4.82, -1.56, RED, 28)
        self.add(year, day)
        self.at("Species combine cues differently")
        self.play(FadeIn(bud), run_time=1.01)
        bud.add_updater(lambda mob: mob.move_to(year_point(cursor.get_value(), 2.57)))

        self.at("Many tree buds")
        self.play(FadeIn(cold), run_time=0.64)
        self.bring_to_front(bud)
        self.at("winter cold")
        self.play(cursor.animate.set_value(405), FadeIn(cold_name),
                  run_time=1.43, rate_func=linear)
        self.at("later warmth")
        self.play(FadeIn(warm), run_time=0.34)
        self.bring_to_front(bud)
        self.play(cursor.animate.set_value(467), FadeIn(warm_name),
                  run_time=1.15, rate_func=linear)
        bud.clear_updaters()
        self.play(Transform(bud, twig(1.06, opened=True).move_to(bud)), run_time=0.75)

        self.at("order of cues")
        order = label("COLD FIRST", -4.88, 2.15, COLD_TEXT, 31)
        self.play(swap(cold_name, order), run_time=0.93)
        self.at("one warm day")
        warm_case = RoundedRectangle(width=2.81, height=1.88, corner_radius=0.17,
                                     stroke_width=0, fill_color=WARM_FILL,
                                     fill_opacity=1).move_to([4.86, -0.25, 0])
        self.play(FadeIn(warm_case), FadeIn(compare), FadeIn(warm_alone), run_time=1.2)
        self.at("not a universal")
        self.play(FadeIn(question), run_time=0.67)
        self.at("response depends")
        bloom_focus = Circle(radius=0.31, color=GREEN, stroke_width=4)
        bloom_focus.move_to(bud[4][-1])
        self.play(cold.animate.set_fill(COLD_HIGHLIGHT), warm.animate.set_fill("#C05A4E"),
                  run_time=1.28)
        self.play(FadeIn(bloom_focus), run_time=0.68)
        self.finish()


def radial_link(angle, start, end, color):
    return arrow(CENTER + start * radial(angle), CENTER + end * radial(angle), color, 4.5)


class S12Rule(SpokenScene):
    def construct(self):
        year, day = year_face(), wide_day()
        date = ValueTracker(START_DAY)
        bands = always_redraw(lambda: year_cues(date.get_value()))
        annual = yearly_clock(radius=2.35)
        daily = rhythm(INNER_R)
        timings = label("INNER RHYTHMS", -4.86, 2.56, GOLD, 30)
        cues = label("OUTSIDE CUES", 4.86, 2.56, BLUE, 30)
        tree, butterfly, hog = opening_life()
        cue_to_bud = radial_link(PI - 0.08, 3.01, 4.14, RED)
        cue_to_flight = radial_link(0.27, INNER_R * 0.91, 4.03, BLUE)
        clock_to_hog = radial_link(-0.36, 2.35, 4.03, GOLD)

        self.add(year, day)
        self.at("two kinds of timing")
        self.play(FadeIn(bands), FadeIn(annual), FadeIn(daily), run_time=2.32)
        self.at("Gold inner rhythms")
        self.play(Rotate(annual, PI * 0.6, about_point=CENTER),
                  Rotate(daily, TAU, about_point=CENTER),
                  run_time=2.14, rate_func=linear)
        self.play(FadeIn(timings), run_time=0.54)
        self.at("Blue and red cues")
        self.play(date.animate.set_value(286), FadeIn(cues),
                  Rotate(day[1][1:], TAU, about_point=CENTER),
                  run_time=2.90, rate_func=linear)

        self.at("No single cue")
        self.play(GrowArrow(cue_to_bud), FadeIn(tree), run_time=0.84)
        self.play(GrowArrow(cue_to_flight), FadeIn(butterfly), run_time=0.86)
        self.play(GrowArrow(clock_to_hog), FadeIn(hog), run_time=0.86)
        self.at("Across days and seasons")
        self.play(FadeOut(cue_to_bud), FadeOut(cue_to_flight), FadeOut(clock_to_hog),
                  Rotate(annual, PI * 0.3, about_point=CENTER),
                  Rotate(daily, TAU, about_point=CENTER),
                  Rotate(day[1][1:], TAU, about_point=CENTER),
                  date.animate.set_value(WINTER_DAY), run_time=1.94, rate_func=linear)
        self.at("useful response arrives")
        self.play(butterfly.animate.move_to(SOUTH_AT),
                  Transform(tree, twig().move_to(TREE_AT)), run_time=1.70)
        self.finish()


class S13End(EndCard):
    LINE = "Inner rhythms and environmental cues together\ntime daily and seasonal responses."
