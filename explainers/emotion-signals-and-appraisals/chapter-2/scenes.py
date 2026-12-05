"""Chapter 2: the same facial clue can have several explanations."""

import importlib.util
from pathlib import Path

from bp_parts import *
from bp_style import EndCard, TitleCard

# COLOR MAP: chapter 1's white silhouette, orange arousal, teal appraisal,
# gold inner feeling, and light blue expression. Purple is context; green is display rules.
_reference_spec = importlib.util.spec_from_file_location(
    "chapter_one", Path(__file__).resolve().parent.parent / "scenes.py"
)
chapter_one = importlib.util.module_from_spec(_reference_spec)
_reference_spec.loader.exec_module(chapter_one)

AROUSAL = chapter_one.AROUSAL
APPRAISAL = chapter_one.APPRAISAL
FEELING = chapter_one.FEELING
EXPRESSION = chapter_one.EXPRESSION
CONTEXT = "#C29AEC"
DISPLAY = GREEN
FACE = chapter_one.FACE
CLOTHING = chapter_one.CLOTHING
ROOM = chapter_one.ROOM
SCENERY = chapter_one.SCENERY
p = chapter_one.p
PHOTO_FILL = "#283B50"
PHOTO_ACTIVE = "#587891"
PHOTO_READING = "#4D6078"

TITLE = "Reading Faces: Context and Display Rules"
LESSON = "Emotions as Body Signals and Appraisals"
PREDICTION = "One fixed face per emotion?"
PHOTO_TITLE = "1971 forced-choice test"
BAR_X = 3.80
BAR_WIDTH = 4.37
PORTRAIT_X = -0.65
DRIVER_X = -2.63
CHANCE = 1 / 3
SCOWL_SHARE = 25 / 100


def stage():
    return chapter_one.window(), scope_tag(size=28, color=TEXT)


def heading(text, color=TEXT, size=38):
    return fit_text(text, max_w=11.6, size=size, min_size=28).move_to(p(0, 3.30))


def panel(w, h, x, y, color, fill=ROOM, stroke=3):
    return RoundedRectangle(
        width=w, height=h, corner_radius=0.17, stroke_color=color, stroke_width=stroke,
        fill_color=fill, fill_opacity=1,
    ).move_to(p(x, y))


def features(center, scale=1, expression="frown"):
    """All portraits use the same facial geometry and change only their expression."""

    def point(x, y):
        return center + scale * p(x, y)

    squeezed = expression in ("squint", "frown")
    brows = VGroup()
    eyes = VGroup()
    for side in (-1, 1):
        x = side * 0.84
        outer, inner = (0.86, 0.59) if squeezed else (0.80, 0.80)
        brows.add(ArcBetweenPoints(
            point(x + side * 0.35, outer), point(x - side * 0.35, inner),
            angle=side * 0.26, color=EXPRESSION, stroke_width=5,
        ))
        y = 0.27 if squeezed else 0.32
        eyes.add(VGroup(
            Ellipse(width=0.68 * scale, height=(0.19 if squeezed else 0.34) * scale,
                    color=EXPRESSION, stroke_width=4).move_to(point(x, y)),
            Dot(point(x, y), radius=0.082 * scale, color=EXPRESSION),
        ))
    if expression == "cheer":
        mouth = Ellipse(width=1.16 * scale, height=0.71 * scale, color=EXPRESSION,
                        stroke_width=4, fill_color=EXPRESSION, fill_opacity=0.45)
        mouth.move_to(point(0, -0.62))
    else:
        angle = {"rest": 0.13, "squint": 0.13, "frown": -0.86, "smile": 0.87}[expression]
        mouth = ArcBetweenPoints(point(-0.56, -0.65), point(0.56, -0.65),
                                 angle=angle, color=EXPRESSION, stroke_width=5)
    return VGroup(brows, eyes, mouth)


def close_face(x=0, y=0, height=5.28, expression="squint"):
    head = Ellipse(width=height * 4.4 / 4.92, height=height, color=TEXT,
                   fill_color=FACE, fill_opacity=1, stroke_width=4).move_to(p(x, y))
    return VGroup(head, features(head.get_center(), height / 4.92, expression))


def student(x, scale=0.91, y=0, expression="frown", head_height=None):
    torso, collar, head = chapter_one.student()
    picture = VGroup(torso, collar, head).scale(scale).shift(p(x, y))
    if head_height is not None:
        head.scale_to_fit_height(head_height).move_to(p(x, 1.06))
    expression_scale = head.height / 4.92
    return VGroup(picture, features(head.get_center(), expression_scale, expression))


def court():
    """The outdoor court, with its sun and rays kept clear of the portrait."""
    sky = RoundedRectangle(width=12.44, height=5.45, corner_radius=0.23,
                           stroke_width=0, color="#425972", fill_opacity=1)
    sky.move_to(p(0, -0.03))
    surface = Polygon(p(-6.15, -1.01), p(6.15, -1.01), p(6.15, -2.58), p(-6.15, -2.58),
                      stroke_width=0, fill_color="#66565D", fill_opacity=1)
    markings = VGroup(
        Line(p(-6.05, -1.50), p(6.05, -1.50), color="#C1AEB4", stroke_width=3),
        Line(p(-5.70, -2.45), p(-3.54, -1.05), color="#C1AEB4", stroke_width=3),
        Line(p(5.70, -2.45), p(3.54, -1.05), color="#C1AEB4", stroke_width=3),
    )
    sun = sunburst(p(-4.55, 1.19), 0.62)
    return VGroup(sky, surface, markings, sun).set_z_index(-4)


def sunburst(center, radius):
    sun = Circle(radius=radius, stroke_color="#FFE0A5", stroke_width=3,
                 fill_color="#F0BA70", fill_opacity=1).move_to(center)
    rays = VGroup(*[
        Line(center + (radius + 0.15) * p(np.cos(a), np.sin(a)),
             center + (radius + 0.48) * p(np.cos(a), np.sin(a)),
             color="#FFE0A5", stroke_width=4.5)
        for a in np.arange(8) * TAU / 8
    ])
    return VGroup(sun, rays)


def chapter_gauge():
    _, border, fill, _ = chapter_one.arousal_gauge(0.66)
    fill.clear_updaters()
    return VGroup(border, fill).scale(0.85).move_to(p(-4.35, 0.02))


def chapter_lens():
    return chapter_one.lens().scale(1.55).move_to(p(4.30, 0.23))


def question_mark(x, y, size=108):
    return T("?", size, FEELING, font=TITLE_FONT).move_to(p(x, y))


def notebook():
    pages = VGroup(
        Polygon(p(-1.48, 0.78), p(-0.98, 0.88), p(0, 0.59), p(0, -0.91),
                p(-0.97, -0.65), p(-1.48, -0.82),
                color=CONTEXT, stroke_width=3, fill_color="#635481", fill_opacity=1),
        Polygon(p(0, 0.59), p(0.98, 0.88), p(1.48, 0.78), p(1.48, -0.82),
                p(0.97, -0.65), p(0, -0.91),
                color=CONTEXT, stroke_width=3, fill_color="#635481", fill_opacity=1),
    )
    rows = VGroup(*[
        Line(p(x - 0.27, y), p(x + 0.25, y - 0.08), color=TEXT, stroke_width=3)
        for x in (-0.77, 0.77) for y in (0.34, 0.04, -0.26)
    ])
    return VGroup(pages, rows).move_to(p(-4.41, 0.15))


def backpack():
    straps = VGroup(*[
        RoundedRectangle(width=0.53, height=2.24, corner_radius=0.22,
                         color=CONTEXT, stroke_width=5).rotate(side * 0.28)
        .move_to(p(side * 0.94, 0.11)) for side in (-1, 1)
    ])
    bag = panel(1.42, 2.17, 0, 0, CONTEXT, "#645581")
    pocket = panel(1.05, 0.74, 0, -0.46, CONTEXT, "#85739D")
    handle = ArcBetweenPoints(p(-0.34, 1.06), p(0.34, 1.06), angle=-1.32,
                              color=CONTEXT, stroke_width=5)
    return VGroup(straps, bag, pocket, handle).move_to(p(-4.42, 0.10))


def setting_label(text):
    return fit_text(text, max_w=3.65, size=32, min_size=28, color=CONTEXT).move_to(p(4.33, 0.05))


def story_card(x=0, y=1.26):
    cover = panel(2.37, 1.48, x, y, TEXT, "#4D6078")
    lines = VGroup(*[
        Line(p(x - 0.79, y + offset), p(x + end, y + offset), color=TEXT, stroke_width=3.3)
        for offset, end in ((0.34, 0.78), (0, 0.78), (-0.34, 0.30))
    ])
    return VGroup(cover, lines)


def photo_tile(x, y, expression, width=2.15, height=2.04, face_height=1.55):
    frame = panel(width, height, x, y, EXPRESSION, PHOTO_FILL).set_z_index(-1)
    portrait = close_face(x, y, height=face_height, expression=expression)
    return VGroup(frame, portrait)


def photo_menu():
    return VGroup(*[photo_tile(x, -1.33, face) for x, face in
                    zip((-2.71, 0, 2.71), ("smile", "frown", "rest"))])


def story_links(story, tiles):
    """Reading the prompt presents three choices with equal status."""
    origin = story[0].get_bottom() + DOWN * 0.12
    return VGroup(*[
        Line(origin, tile[0].get_top() + UP * 0.14, color=EXPRESSION, stroke_width=5)
        for tile in tiles
    ])


def pass_to_photos(story, tiles, run_time):
    return LaggedStart(
        *(ShowPassingFlash(line, time_width=0.65) for line in story_links(story, tiles)),
        lag_ratio=0.20, run_time=run_time,
    )


def photo_highlight(tile, active=True):
    color, fill, width = (TEXT, PHOTO_ACTIVE, 6) if active else (EXPRESSION, PHOTO_FILL, 3)
    return tile[0].animate.set_fill(fill).set_stroke(color, width=width)


def proportion_track(x, y, width, height=0.77):
    return panel(width, height, x, y, EXPRESSION, "#364F66", stroke=3.2)


def proportion_fill(track, share):
    """The filled rectangle occupies exactly the stated share of the track interior."""
    inset = 0.065
    width = (track.width - 2 * inset) * share
    return Rectangle(width=width, height=track.height - 2 * inset,
                     stroke_width=0, fill_color=EXPRESSION, fill_opacity=1).move_to(
        track.get_left() + RIGHT * (inset + width / 2)
    )


def tile_bracket(tiles):
    y = -2.51
    left = tiles.get_left()[0]
    right = tiles.get_right()[0]
    return VMobject(stroke_color=EXPRESSION, stroke_width=3.3).set_points_as_corners(
        [p(left, y + 0.12), p(left, y), p(right, y), p(right, y + 0.12)]
    )


def result_badge():
    return boxed_label("Above chance in\nmost comparisons", EXPRESSION, size=32,
                       min_size=28, pad=0.24, fill_opacity=0.19).move_to(p(3.68, 0.12))


def matching_thumbnail():
    board = panel(2.88, 2.42, -4.53, 0, "#657990", "#26364A").set_z_index(-2)
    card = story_card().scale(0.48).move_to(p(-4.53, 0.48)).set_opacity(0.63)
    photos = photo_menu().scale(0.32).move_to(p(-4.53, -0.51)).set_opacity(0.63)
    year = T("1971 photo test", 28, TEXT).move_to(p(-4.53, -1.74))
    return VGroup(board, card, photos, year)


def prediction_world():
    """The predict scene, its silent hold, and the reveal share this layout."""
    window, tag = stage()
    thumbnail = matching_thumbnail()
    face = close_face(PORTRAIT_X, 0.05, 4.78, "frown")
    track = proportion_track(BAR_X, -0.08, BAR_WIDTH, height=0.98)
    bar_label = T("Scowl during anger (%)", 30, TEXT).move_to(p(BAR_X, 1.25))
    ends = VGroup(
        T("0%", 28, EXPRESSION).move_to(p(track.get_left()[0] + 0.25, -0.91)),
        T("100%", 28, EXPRESSION).move_to(p(track.get_right()[0] - 0.40, -0.91)),
    )
    question = question_card(PREDICTION, y=3.31, color=FEELING, size=39).question.set_x(0)
    return window, tag, thumbnail, face, track, bar_label, ends, question


def context_outline():
    frame = chapter_one.window()
    return frame.set_stroke(CONTEXT, width=5).set_fill(opacity=0).set_z_index(0)


def flat_tire_scene():
    """The rear sidewall is compressed against the road."""
    x, y = 2.51, -0.17
    car = Polygon(
        p(x - 2.27, y - 0.46), p(x - 2.27, y + 0.24),
        p(x - 1.61, y + 0.43), p(x - 1.07, y + 1.09),
        p(x + 0.67, y + 1.09), p(x + 1.30, y + 0.44),
        p(x + 2.24, y + 0.22), p(x + 2.24, y - 0.46),
        color=CONTEXT, stroke_width=4, fill_color="#5A4C78", fill_opacity=1,
    )
    glass = Polygon(
        p(x - 1.24, y + 0.45), p(x - 0.94, y + 0.88), p(x + 0.58, y + 0.88),
        p(x + 0.99, y + 0.45), stroke_color=CONTEXT, stroke_width=2.5,
        fill_color="#333C56", fill_opacity=1,
    )
    road = Line(p(x - 2.38, y - 0.97), p(x + 2.36, y - 0.97),
                color=CONTEXT, stroke_width=3)
    rear = chapter_one.outline(
        (-0.51, 0), [((-0.51, 0.64), (0.51, 0.64), (0.51, 0)),
                     ((0.51, -0.19), (0.40, -0.39), (0.24, -0.47)),
                     ((0.09, -0.47), (-0.13, -0.47), (-0.34, -0.47)),
                     ((-0.48, -0.39), (-0.51, -0.15), (-0.51, 0))],
        CONTEXT, 4, BG, 1,
    ).shift(p(x + 1.23, y - 0.50))
    front = Circle(radius=0.49, color=CONTEXT, stroke_width=4, fill_color=BG,
                   fill_opacity=1).move_to(p(x - 1.23, y - 0.48))
    hubs = VGroup(*[Dot(p(x + side * 1.23, y - 0.46), radius=0.18, color=CONTEXT)
                    for side in (-1, 1)])
    return VGroup(road, car, glass, front, rear, hubs), rear


def posture_icon():
    head = Ellipse(width=0.87, height=1.09, color=CONTEXT, fill_color="#5A4C78",
                   fill_opacity=1, stroke_width=4).rotate(-0.28).move_to(p(3.12, 0.59))
    shoulders = chapter_one.outline(
        (0.82, -1.14),
        [((1.00, -0.29), (1.51, 0.40), (2.07, 0.43)),
         ((2.51, 0.45), (2.47, -0.17), (3.28, -0.20)),
         ((3.79, -0.22), (4.22, -0.55), (4.50, -1.14))],
        CONTEXT, 7,
    )
    return VGroup(head, shoulders)


def voice_icon():
    origin = p(2.18, -0.06)
    return VGroup(*[
        Arc(radius=r, start_angle=-0.78, angle=1.56, arc_center=origin,
            color=CONTEXT, stroke_width=6)
        for r in (0.54, 1.02, 1.50, 1.98)
    ]).set_x(2.65)


def timeline_icon():
    arrow = Arrow(p(0.66, -0.16), p(4.75, -0.16), buff=0, color=CONTEXT,
                  stroke_width=5, max_tip_length_to_length_ratio=0.085)
    return VGroup(arrow, *[Dot(p(x, -0.16), radius=0.14, color=CONTEXT)
                           for x in (1.10, 2.45, 3.80)])


def context_label(text):
    return T(text, 32, CONTEXT).move_to(p(2.55, -1.77))


def display_world(left_expression="rest", right_expression="rest", levels=(0.48, 0.48)):
    frames = TwoPanel("Quiet ceremony", "Pep rally", colors=(DISPLAY, DISPLAY),
                      top=2.81, bottom=-2.87, gap=0.34, width=12.7, size=32)
    for frame in (frames.left_frame, frames.right_frame):
        frame.set_z_index(-2)
    portraits, glows, trackers, gauges = [], [], [], []
    for x, expression, level in zip((-4.03, 2.49), (left_expression, right_expression), levels):
        body = student(x, scale=0.68, y=-0.42, expression=expression, head_height=1.82)
        glow = VGroup(*[
            Circle(radius=radius, stroke_width=0, fill_color=FEELING, fill_opacity=opacity)
            .move_to(p(x, -0.58))
            for radius, opacity in ((0.55, 0.13), (0.42, 0.25), (0.29, 0.94))
        ])
        tracker = ValueTracker(level)
        gauge = dial(tracker, center=p(x + 2.60, -0.66), radius=0.69, color=DISPLAY)
        gauge.remove(gauge[3])  # The dials show relative strength without measured percentages.
        portraits.append(body)
        glows.append(glow)
        trackers.append(tracker)
        gauges.append(gauge)
    return frames, portraits, glows, trackers, gauges


def display_ring():
    return Ellipse(width=5.23, height=5.36, color=DISPLAY, stroke_width=5).move_to(p(DRIVER_X, 0))


def handoff_body_photo():
    frame = panel(2.59, 3.91, 0, -0.13, EXPRESSION, "#283B50")
    torso, collar, _ = chapter_one.student()
    bust = VGroup(torso, collar).scale(0.44).move_to(p(0, -0.18))
    return VGroup(frame, bust)


class S00LinkAndHook(SpokenScene):
    def construct(self):
        frame, tag = stage()
        face = close_face(expression="rest")
        gauge, lens = chapter_gauge(), chapter_lens()
        outdoors = court()
        query = T("Angry, or\nsomething else?", 32, FEELING,
                  line_spacing=0.76).move_to(p(4.31, -0.40))
        mark = question_mark(4.30, 0.84)
        self.add(frame, tag, face, gauge, lens)
        self.at("body clues")
        self.play(Indicate(gauge, color=AROUSAL, scale_factor=1.035),
                  Indicate(lens, color=APPRAISAL, scale_factor=1.045), run_time=0.94)
        self.play(FadeOut(gauge), FadeOut(lens), run_time=0.47)
        self.play(FadeIn(outdoors), run_time=0.73)
        self.at("can a face", lead=1.22)
        squint = features(face[0].get_center(), 5.28 / 4.92, "squint")
        self.play(Transform(face[1], squint), run_time=0.49)
        self.play(FadeIn(mark), FadeIn(query), run_time=0.46)
        self.at("teammate leaving", lead=0.30)
        self.play(FadeOut(mark), FadeOut(query), run_time=0.43)
        sun = outdoors[-1]
        self.play(sun[0].animate.set_fill("#FFDB9B"),
                  sun[1].animate.set_stroke(width=7), outdoors[0].animate.set_fill("#5C778A"),
                  run_time=1.11)
        self.at("lowered brows", lead=0.30)
        self.play(Indicate(face[1][0], color=WHITE, scale_factor=1),
                  face[0].animate.set_fill("#536F8C"), run_time=0.90)
        self.at("narrowed eyes", lead=0.18)
        self.play(Indicate(face[1][1], color=WHITE, scale_factor=1),
                  face[0].animate.set_fill(FACE), run_time=1.17)
        self.at("notice what's happening")
        border = context_outline()
        self.play(Create(border), run_time=1.45)
        self.at("their face", lead=0.40)
        self.play(FadeOut(border), sun[0].animate.set_fill("#F0BA70"),
                  sun[1].animate.set_stroke(width=4.5), outdoors[0].animate.set_fill("#425972"),
                  run_time=0.92)
        self.finish()


class S01Title(TitleCard):
    LESSON = LESSON
    TITLE = TITLE

    def construct(self):
        frame, tag = stage()
        face = close_face()
        outside = court()
        title = fit_text(self.TITLE, max_w=11.7, size=43, min_size=33, font=TITLE_FONT)
        title.move_to(p(0, 3.30))
        self.add(frame, outside, face, tag, title)
        self.wait(self.narration_s)


class S02ManyCauses(SpokenScene):
    def construct(self):
        frame, tag = stage()
        outside, face = court(), close_face()
        assumption = boxed_label("One feeling?", FEELING, size=32, min_size=28,
                                 box=(3.40, 1.37), fill_opacity=0.30).move_to(p(4.29, 0))
        self.add(frame, tag, outside, face)
        self.at("many people treat")
        self.play(FadeOut(outside), run_time=1.32)
        self.at("a direct label", lead=0.28)
        self.play(FadeIn(assumption), run_time=0.75)
        self.at("the exact same", lead=0.30)
        self.play(FadeOut(assumption), run_time=0.50)
        brackets = VGroup(*[
            Polygon(p(side * 1.78, 2.06), p(side * 2.63, 2.06), p(side * 2.63, -2.06),
                    p(side * 1.78, -2.06), p(side * 1.78, -1.86), p(side * 2.43, -1.86),
                    p(side * 2.43, 1.86), p(side * 1.78, 1.86), stroke_width=0,
                    fill_color=EXPRESSION, fill_opacity=0.70)
            for side in (-1, 1)
        ])
        self.play(GrowFromEdge(brackets, UP), run_time=1.55)
        self.at("fit several moments")
        self.play(FadeOut(brackets), run_time=0.89)
        sun = sunburst(p(-4.40, 0.22), 0.80)
        glare = setting_label("bright glare")
        self.at("bright glare", lead=0.82)
        self.play(DrawBorderThenFill(sun[0]), Create(sun[1]), run_time=0.49)
        self.play(FadeIn(glare), run_time=0.22)
        book, math = notebook(), setting_label("hard math focus")
        self.at("hard math", lead=0.48)
        self.play(swap(sun, book, 0.41), swap(glare, math, 0.42))
        pack, lifting = backpack(), setting_label("lifting a heavy pack")
        self.at("lifting a heavy", lead=0.57)
        self.play(FadeOut(book), FadeOut(math), run_time=0.21)
        self.play(FadeIn(pack, shift=UP * 0.43), run_time=0.46)
        self.play(FadeIn(lifting), run_time=0.30)
        self.at("causes shape", lead=0.38)
        self.play(FadeOut(pack), FadeOut(lifting), run_time=0.42)
        settings = VGroup(
            sunburst(p(-4.40, 1.40), 0.39).scale(0.86),
            notebook().scale(0.49).move_to(p(-4.40, 0.01)),
            backpack().scale(0.44).move_to(p(-4.40, -1.49)),
        )
        self.play(LaggedStart(*(FadeIn(icon) for icon in settings), lag_ratio=0.43),
                  Create(brackets), run_time=1.65)
        self.finish()


class S031971Setup(SpokenScene):
    def construct(self):
        frame, tag = stage()
        face = close_face()
        menu = photo_menu()
        story = story_card()
        title = heading("Forced-choice test")
        dated = heading(PHOTO_TITLE)
        self.add(frame, tag, face)
        self.at("to test facial")
        self.play(ReplacementTransform(face, menu[1]), run_time=2.31)
        self.at("pick one answer", lead=0.68)
        self.play(LaggedStart(FadeIn(menu[0]), FadeIn(menu[2]), lag_ratio=0.40), run_time=1.12)
        self.play(photo_highlight(menu[1]), run_time=0.45)
        self.at("that's a forced", lead=0.23)
        self.play(FadeIn(title), photo_highlight(menu[1], False), run_time=0.74)
        self.at("study published", lead=0.25)
        location_panel = panel(5.60, 1.62, 0, 1.24, SCENERY, "#394E65")
        self.play(swap(title, dated, 1.06), FadeIn(location_panel))
        location = T("South Fore community\nPapua New Guinea", 31, TEXT,
                     line_spacing=0.77).move_to(p(0, 1.25))
        self.at("research with", lead=0.25)
        self.play(FadeIn(location), location_panel.animate.set_fill(PHOTO_READING), run_time=1.05)
        self.at("translators read", lead=0.62)
        self.play(FadeOut(VGroup(location_panel, location)), run_time=0.37)
        self.play(FadeIn(story, shift=DOWN * 0.13), run_time=0.56)
        self.play(pass_to_photos(story, menu, 1.38))
        badge = boxed_label("6 emotions", EXPRESSION, size=31, pad=0.21)
        badge.move_to(p(4.38, 1.22))
        self.at("six emotions", lead=0.13)
        self.play(FadeIn(badge), run_time=0.63)
        self.finish()


class S041971ChanceAndResults(SpokenScene):
    def construct(self):
        frame, tag = stage()
        menu, story, title = photo_menu(), story_card(), heading(PHOTO_TITLE)
        badge = boxed_label("6 emotions", EXPRESSION, size=31, pad=0.21).move_to(p(4.38, 1.22))
        self.add(frame, tag, title, story, *menu, badge)
        self.at("adults chose")
        self.play(pass_to_photos(story, menu, 2.30))
        self.at("one expected match", lead=0.08)
        self.play(photo_highlight(menu[1]), run_time=0.74)
        self.play(FadeOut(story), FadeOut(badge), run_time=0.56)
        one = M("1", 55, TEXT).move_to(p(0, 1.95))
        line = Line(p(-0.35, 1.48), p(0.35, 1.48), color=TEXT, stroke_width=3)
        three = M("3", 55, TEXT).move_to(p(0, 0.99))
        fraction = VGroup(one, line, three).set_x(-0.10)
        bracket = tile_bracket(menu)
        self.at("one divided by", lead=0.37)
        self.play(FadeIn(one), Create(line),
                  menu[1][0].animate.set_fill("#7194AE"), run_time=0.59)
        self.at("three is about", lead=0.45)
        self.play(Create(bracket), FadeIn(three), run_time=0.30)
        track = proportion_track(-2.78, -0.48, 6.12, height=1.16)
        fill = proportion_fill(track, CHANCE)
        formula = T("1/3 ≈ 33% chance", 42, EXPRESSION).move_to(p(-2.78, 0.70))
        self.at("33 percent", lead=0.23)
        self.play(FadeOut(bracket), ReplacementTransform(VGroup(*menu), track), run_time=0.54)
        self.play(GrowFromEdge(fill, LEFT), FadeIn(formula), run_time=0.50)
        self.at("random guessing rate", lead=0)
        self.play(FadeOut(fraction, run_time=0.30),
                  Indicate(fill, color=WHITE, scale_factor=1, run_time=1.45))
        result = result_badge()
        self.at("beat chance in", lead=0.30)
        self.play(DrawBorderThenFill(result.box), run_time=0.66)
        self.play(FadeIn(result.label), run_time=0.79)
        self.at("picked the expected", lead=0.72)
        menu = photo_menu()
        self.play(FadeOut(VGroup(track, fill, formula, result)), run_time=0.58)
        self.play(FadeIn(story), FadeIn(menu), run_time=0.62)
        self.play(pass_to_photos(story, menu, 1.83))
        self.play(photo_highlight(menu[1]), run_time=0.86)
        self.at("test measured choices", lead=0.55)
        self.play(photo_highlight(menu[1], False), run_time=0.70)
        self.play(story[0].animate.set_fill("#8394A8"), pass_to_photos(story, menu, 0.99), run_time=0.99)
        self.play(story[0].animate.set_fill(PHOTO_READING), run_time=0.62)
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        frame, tag, thumb, face, bar, label, ends, question = prediction_world()
        menu, story = photo_menu(), story_card()
        title = heading(PHOTO_TITLE)
        result = boxed_label("Above chance in\nmost comparisons", EXPRESSION, size=28,
                             min_size=28, pad=0.21, fill_opacity=0.19).move_to(p(4.45, 1.11))
        self.add(frame, tag, title, story, menu)
        self.at("adults beat chance")
        self.play(pass_to_photos(story, menu, 1.26))
        self.play(FadeIn(result), run_time=1.22)
        self.at("that 1971 photo", lead=0.31)
        self.play(LaggedStart(*[Indicate(tile[0], color=PHOTO_ACTIVE, scale_factor=1)
                              for tile in menu], lag_ratio=0.41), run_time=1.72)
        self.at("here is a puzzle", lead=0.38)
        self.play(FadeOut(result), FadeOut(title), run_time=0.55)
        self.play(ReplacementTransform(VGroup(story, menu), thumb), run_time=1.22)
        rest = close_face(PORTRAIT_X, 0.05, 4.78, "rest")
        squint = close_face(PORTRAIT_X, 0.05, 4.78, "squint")
        self.play(FadeIn(rest), run_time=0.57)
        self.at("does that mean", lead=0.26)
        self.play(FadeIn(question), run_time=0.77)
        self.at("one fixed face", lead=0.20)
        self.play(GrowFromEdge(bar, LEFT), run_time=1.10)
        self.play(FadeIn(ends), run_time=0.61)
        self.at("people usually scowl", lead=0.68)
        self.play(FadeIn(label), rest[0].animate.set_fill("#6387A8"), run_time=0.79)
        self.at("frowning with lowered", lead=0.57)
        self.play(Transform(rest[1][2], face[1][2]), run_time=0.60)
        self.at("lowered brows", lead=0.25)
        self.play(Transform(rest[1][0], face[1][0]), Transform(rest[1][1], squint[1][1]),
                  run_time=0.86)
        self.at("when angry", lead=0.23)
        self.play(rest[0].animate.set_fill(FACE), run_time=1.75, rate_func=linear)
        self.finish()


class S06PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*prediction_world())
        self.wait(float(os.environ["KX_DURATION"]))


class S072019ReviewAndGuidingIdea(SpokenScene):
    def construct(self):
        frame, tag, thumb, face, bar, label, ends, question = prediction_world()
        thumb[0].set_fill(PHOTO_READING)
        self.add(frame, tag, thumb, face, bar, label, ends, question)
        self.at("now")
        self.play(FadeOut(question), run_time=0.48)
        self.at("matching photos", lead=0.62)
        self.play(thumb[0].animate.set_stroke(EXPRESSION, width=4.5),
                  pass_to_photos(thumb[1], thumb[2], 1.40), run_time=1.40)
        self.at("making faces", lead=0.38)
        self.play(FadeOut(thumb), Indicate(face[1], color=WHITE, scale_factor=1), run_time=1.34)
        review = heading("2019 review")
        findings = heading("2019 review: over 1,000 findings")
        self.at("2019 review", lead=0.27)
        self.play(FadeIn(review), run_time=0.76)
        self.at("checked over", lead=0.10)
        self.play(swap(review, findings, 1.08))
        self.at("on average", lead=0.24)
        self.play(bar.animate.set_stroke(EXPRESSION, width=5.2).set_fill("#54708B"), run_time=1.22)
        fill = proportion_fill(bar, SCOWL_SHARE)
        percent = T("about 25%", 31, EXPRESSION).move_to(p(2.75, 0.72))
        self.at("about 25", lead=0.20)
        self.play(GrowFromEdge(fill, LEFT), bar.animate.set_fill("#293C50"), run_time=0.76)
        self.play(FadeIn(percent), run_time=0.47)
        arithmetic_panel = panel(4.83, 1.02, BAR_X, -1.79, SCENERY, "#3C536B")
        numerator, denominator, quarter = equation = VGroup(
            M("25 ÷", 40, TEXT), M("100", 40, TEXT), M("= 1/4", 40, EXPRESSION)
        ).arrange(RIGHT, buff=0.24).move_to(p(BAR_X, -1.79))
        self.at("25 divided by", lead=0.33)
        self.play(FadeIn(arithmetic_panel), run_time=0.35)
        self.play(FadeIn(numerator), run_time=0.41)
        self.at("100 is one", lead=0.20)
        self.play(FadeIn(denominator), run_time=0.44)
        self.at("one -quarter", lead=0.22)
        partitions = VGroup(*[
            Line(p(x, -0.47), p(x, 0.31), color=TEXT, stroke_width=2.5)
            for x in (bar.get_left()[0] + 0.065 + fraction * (bar.width - 0.13)
                      for fraction in (0.5, 0.75))
        ])
        self.play(FadeIn(quarter), Create(partitions),
                  arithmetic_panel.animate.set_fill("#506981"), run_time=0.78)
        remainder = T("no scowl", 31, TEXT).move_to(p(4.90, 0.72))
        self.at("anger can look", lead=0.38)
        self.play(FadeIn(remainder), FadeOut(partitions), bar.animate.set_fill("#394F68"), run_time=0.70)
        boundary = face[0].copy().scale(1.075).set_fill(opacity=0).set_stroke(EXPRESSION, width=4)
        self.at("one face alone", lead=0.35)
        self.play(FadeOut(VGroup(bar, label, ends, fill, percent, arithmetic_panel,
                                 equation, remainder, findings)),
                  run_time=0.47)
        self.play(Create(boundary), run_time=1.10)
        self.at("reliably reveal", lead=0.25)
        self.play(FadeOut(boundary), run_time=1.30)
        self.finish()


class S08Context(SpokenScene):
    def construct(self):
        frame, tag = stage()
        face = close_face(PORTRAIT_X, 0.05, 4.78, "frown")
        person = student(DRIVER_X)
        context_frame = context_outline()
        self.add(frame, tag, face)
        self.at("if a lone")
        self.play(Transform(face[0], person[0][2]), Transform(face[1], person[1]),
                  FadeIn(person[0][0]), FadeIn(person[0][1]), run_time=2.42)
        self.at("surrounding clues", lead=1.13)
        self.play(Create(context_frame), run_time=1.40)
        self.play(FadeIn(heading("Context", CONTEXT)), run_time=0.59)
        car, rear = flat_tire_scene()
        posture, voice, timeline = posture_icon(), voice_icon(), timeline_icon()
        cues = [
            ("the scene", car, "scene", 0.64),
            ("posture", posture, "posture", 0.52),
            ("voice tone", voice, "voice tone", 0.51),
            ("recent events", timeline, "recent events", 0.46),
        ]
        active = None
        for cue, icon, name, lead in cues:
            self.at(cue, lead=lead)
            word = context_label(name)
            if active is None:
                self.play(FadeIn(icon), FadeIn(word), run_time=0.25)
            else:
                self.play(FadeOut(active, rate_func=squish_rate_func(smooth, 0, 0.5)),
                          FadeIn(icon),
                          FadeIn(word, rate_func=squish_rate_func(smooth, 0.5, 1)), run_time=0.25)
            active = VGroup(icon, word)
        self.at("around a person", lead=0.04)
        self.play(ShowPassingFlash(timeline[0].copy().set_stroke(WHITE, width=7),
                                   time_width=0.55), run_time=0.95)
        self.at("think of a frowning", lead=0.23)
        self.play(FadeOut(active), Indicate(face[1][2], color=WHITE, scale_factor=1), run_time=0.84)
        self.at("beside a flat", lead=0.45)
        self.play(FadeIn(car, shift=LEFT * 0.29), run_time=0.80)
        mark = question_mark(5.35, -0.54, size=90)
        self.play(FadeIn(mark), run_time=0.43)
        self.at("helps explain", lead=0.19)
        self.play(rear.animate.set_stroke(WHITE, width=5.0),
                  context_frame.animate.set_stroke(width=6.2), run_time=0.92)
        self.finish()


class S09DisplayRules(SpokenScene):
    def construct(self):
        frame, tag = stage()
        person, context_frame = student(DRIVER_X), context_outline().set_stroke(width=6.2)
        car, rear = flat_tire_scene()
        rear.set_stroke(WHITE, width=5)
        mark = question_mark(5.35, -0.54, size=90)
        context = heading("Context", CONTEXT)
        frames, people, glows, strength, gauges = display_world()
        self.add(frame, tag, person, context_frame, car, mark, context)
        self.at("culture shapes")
        self.play(FadeOut(VGroup(car, mark, context)), run_time=0.58)
        split_frames = VGroup(frames.left_frame, frames.right_frame).set_z_index(-2)
        self.play(ReplacementTransform(context_frame, split_frames),
                  ReplacementTransform(person, people[0]), run_time=1.53)
        self.remove(split_frames)
        self.add(frames.left_frame, frames.right_frame)
        self.play(FadeIn(people[1]), run_time=0.66)
        title = heading("Display rules", DISPLAY)
        self.at("display rules", lead=0.38)
        self.play(FadeIn(title), run_time=0.66)
        self.at("guidelines for", lead=0.25)
        self.play(FadeIn(glows[0]), FadeIn(glows[1]), run_time=0.76)
        self.at("how strongly", lead=0.53)
        self.play(FadeIn(gauges[0]), run_time=0.57)
        self.play(FadeIn(gauges[1]), run_time=0.57)
        self.at("in public", lead=0.12)
        self.play(*(w.animate.set_fill("#334D54", opacity=1)
                    for w in (frames.left_frame, frames.right_frame)), run_time=0.96)
        left_mouth = people[0][1][2]
        left_head = people[0][0][2]
        smile = features(left_head.get_center(), left_head.height / 4.92, "smile")[2]
        rest = left_mouth.copy()
        self.at("hold back laughter", lead=0.69)
        self.play(Transform(left_mouth, smile), run_time=0.52)
        self.play(Transform(left_mouth, rest), strength[0].animate.set_value(0.12), run_time=0.91)
        self.at("quiet ceremony", lead=0.25)
        self.play(FadeIn(frames.left_head), frames.left_frame.animate.set_fill("#2B3C48"), run_time=0.78)
        right_mouth = people[1][1][2]
        right_head = people[1][0][2]
        cheer = features(right_head.get_center(), right_head.height / 4.92, "cheer")[2]
        self.at("cheer openly", lead=0.28)
        self.play(Transform(right_mouth, cheer), strength[1].animate.set_value(0.90), run_time=1.18)
        self.at("pep rally", lead=0.17)
        self.play(FadeIn(frames.right_head), frames.right_frame.animate.set_fill("#426058"), run_time=0.78)
        self.at("the same feeling", lead=0.36)
        self.play(*(Indicate(glow[-1], color="#FFE4A7", scale_factor=1.12) for glow in glows),
                  run_time=1.04)
        self.at("look different", lead=0.17)
        self.play(left_mouth.animate.set_stroke(width=6), right_mouth.animate.set_stroke(width=6),
                  run_time=0.81)
        self.finish()


class S10ReturnAndHandoff(SpokenScene):
    def construct(self):
        frame, tag = stage()
        panels, people, glows, _, gauges = display_world("rest", "cheer", (0.12, 0.90))
        panels.left_frame.set_fill("#2B3C48", opacity=1)
        panels.right_frame.set_fill("#426058", opacity=1)
        for person in people:
            person[1][2].set_stroke(width=6)
        for gauge in gauges:
            gauge.clear_updaters(recursive=True)
        carried = heading("Display rules", DISPLAY)
        self.add(frame, tag, panels.left_frame, panels.right_frame, *people, *glows, *gauges,
                 panels.left_head, panels.right_head, carried)
        driver = student(DRIVER_X)
        outer = context_outline()
        ring = display_ring()
        context = T("Context", 36, CONTEXT).move_to(p(2.51, 3.30))
        rules = T("Display rules", 36, DISPLAY).move_to(p(DRIVER_X, 3.30))
        self.at("use context")
        self.play(FadeOut(VGroup(*glows, *gauges, panels.left_head, panels.right_head, carried)),
                  FadeOut(people[1]), run_time=0.55)
        self.play(ReplacementTransform(panels.left_frame, outer),
                  ReplacementTransform(panels.right_frame, ring),
                  ReplacementTransform(people[0], driver), run_time=1.14)
        self.play(FadeIn(context), FadeIn(rules), run_time=0.66)
        self.at("facial clues", lead=0.25)
        self.play(Indicate(driver[1][2], color=WHITE, scale_factor=1), run_time=0.99)
        car, rear = flat_tire_scene()
        self.at("a flat tire", lead=0.59)
        self.play(FadeIn(car, shift=LEFT * 0.28), run_time=0.76)
        self.at("together give", lead=0.06)
        self.play(rear.animate.set_stroke(WHITE, width=5),
                  outer.animate.set_stroke(width=6), run_time=1.42)
        self.at("next examine", lead=0.10)
        self.play(FadeOut(VGroup(car, outer, ring, context, rules)), run_time=0.60)
        photo = photo_tile(-3.42, -0.13, "frown", width=2.59, height=3.91, face_height=2.62)
        body_photo = handoff_body_photo()
        blank = panel(2.59, 3.91, 3.42, -0.13, CONTEXT, "#3D3A52")
        self.play(FadeOut(VGroup(*driver[0][:2])), FadeIn(photo[0]),
                  ReplacementTransform(VGroup(driver[0][2], driver[1]), photo[1]), run_time=0.94)
        self.at("with body photos", lead=0.53)
        self.play(FadeIn(body_photo), run_time=0.78)
        self.at("plan your own", lead=0.30)
        self.play(DrawBorderThenFill(blank), run_time=0.82)
        self.finish()


class S11End(EndCard):
    LINE = "Use context and display rules to interpret facial clues."
