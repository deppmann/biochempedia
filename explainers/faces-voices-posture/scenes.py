"""Faces, Voices and Posture Clues, animated against the locked Kokoro narration."""

from bp_parts import *
from bp_style import EndCard

# Color map: GOLD face, BLUE voice, GREEN posture, PURPLE context,
# CREAM activity materials, TEAL verbal check-ins. Slate is the room and clothing.
PURPLE = "#A888E0"
CREAM = "#F4DDB2"
ROOM = "#252D3C"
ROOM_EDGE = "#46536B"
PANEL = "#35425A"
PANEL_PURPLE = "#47365F"
SHIRT = "#556A87"
SHIRT_EDGE = "#A9BCD2"
SKIN = "#B38D76"
SKIN_LIT = "#C8A181"
HAIR = "#332C3D"
INK = "#221E2C"
TITLE = "More Than a Face: Four Clues"
LESSON = "Faces, Voices and Posture Clues"

BEHIND = -4
ACTOR = 2
PROP = 5
TEXT_LAYER = 8


def pt(x, y):
    return np.array([x, y, 0.0])


def curve(start, segments, color, width=3, fill=None, opacity=1):
    """A piece of the schematic, drawn with cubic segments."""
    shape = VMobject(stroke_color=color, stroke_width=width)
    shape.start_new_path(pt(*start))
    for c1, c2, end in segments:
        shape.add_cubic_bezier_curve_to(pt(*c1), pt(*c2), pt(*end))
    if fill is not None:
        shape.close_path().set_fill(fill, opacity=opacity)
    return shape


def box(w, h, at, fill, edge=None, radius=0.16):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius,
        stroke_color=edge or fill, stroke_width=2 if edge else 0,
        fill_color=fill, fill_opacity=1,
    ).move_to(pt(*at))


def label(words, x, y, color=TEXT, size=32, width=3.12):
    return fit_text(words, max_w=width, size=size, min_size=28, color=color,
                    weight=SEMIBOLD, max_lines=3).move_to(pt(x, y)).set_z_index(TEXT_LAYER)


def room(context=False, lit=False):
    """The permanent room and its framed context panel."""
    shell = box(12.72, 6.4, (0, 0), ROOM, radius=0.27)
    edge = box(6.16, 5.69, (0, 0), "#76659A" if context else ROOM_EDGE)
    fill = ("#695080" if lit else PANEL_PURPLE) if context else PANEL
    inset = box(6.04, 5.57, (0, 0), fill)
    return VGroup(shell, edge, inset).set_z_index(BEHIND)


def shoulders(pose="neutral", green=False):
    """One body, with shoulder, elbow, and wrist landmarks for each posture."""
    # left shoulder, left elbow, left wrist, right shoulder, right elbow, right wrist
    landmarks = {
        "neutral": [(-1.18, -0.17), (-1.93, -1.27), (-1.46, -2.34),
                    (1.18, -0.17), (1.93, -1.27), (1.46, -2.34)],
        "slump": [(-1.19, -0.71), (-1.74, -1.60), (-1.38, -2.66),
                  (1.19, -0.71), (1.74, -1.60), (1.38, -2.66)],
        "lift": [(-1.20, -0.27), (-2.03, -1.13), (-1.76, -0.65),
                 (1.06, -0.43), (1.99, -1.26), (1.78, -0.78)],
        "lean": [(-1.05, -0.38), (-1.84, -1.27), (-1.48, -0.74),
                 (1.38, -0.16), (2.18, -1.17), (2.00, -0.62)],
        "reach": [(-1.04, -0.29), (-1.89, -1.19), (-1.60, -0.55),
                  (1.39, -0.09), (2.22, -1.10), (2.15, -0.44)],
    }
    left, le, lw, right, re, rw = [pt(*p) for p in landmarks[pose]]
    fill, edge = ("#476451", GREEN) if green else (SHIRT, SHIRT_EDGE)
    torso = curve(
        (-0.46, 0.02),
        [
            ((-0.70, left[1] + 0.14), (-1.00, left[1] + 0.14), tuple(left[:2])),
            ((-1.52, left[1] - 0.32), (-1.46, -1.84), (-1.31, -2.62)),
            ((-0.53, -2.77), (0.62, -2.77), (1.31, -2.62)),
            ((1.48, -1.85), (1.62, right[1] - 0.41), tuple(right[:2])),
            ((0.93, right[1] + 0.15), (0.69, right[1] + 0.16), (0.46, 0.02)),
            ((0.14, -0.38), (-0.18, -0.38), (-0.46, 0.02)),
        ], edge, 3, fill,
    )
    arms = VGroup()
    for shoulder, elbow, wrist in ((left, le, lw), (right, re, rw)):
        arm = VMobject().set_points_smoothly([shoulder, elbow, wrist])
        outline = arm.copy().set_stroke(edge, width=32)
        sleeve = arm.set_stroke(fill, width=26)
        outline.set_cap_style(CapStyleType.ROUND)
        sleeve.set_cap_style(CapStyleType.ROUND)
        hand = Circle(radius=0.168, stroke_color=INK, stroke_width=2,
                      fill_color=SKIN_LIT, fill_opacity=1).move_to(wrist)
        arms.add(VGroup(outline, sleeve, hand))
    seam = curve((-0.46, -0.02), [((-0.30, -0.40), (0.31, -0.40), (0.46, -0.02))],
                 edge, 2.5)
    return VGroup(torso, arms, seam).set_z_index(ACTOR)


def facial_features(expression="neutral", gold=True):
    """The same brows, lids and mouth at successive expression states."""
    lid, inner_brow, outer_brow, mouth_mid, mouth_end = {
        "neutral": (0.105, 1.82, 1.81, 0.88, 0.89),
        "eyes narrowed": (0.035, 1.82, 1.81, 0.88, 0.89),
        "squint": (0.035, 1.68, 1.85, 0.88, 0.89),
        "pull": (0.040, 1.67, 1.83, 0.81, 0.94),
        "wide": (0.190, 1.97, 1.89, 0.82, 0.89),
        "smile": (0.078, 1.83, 1.84, 0.73, 0.96),
        "unsure": (0.072, 1.86, 1.89, 0.80, 0.93),
    }[expression]
    color = GOLD if gold else INK
    eyes, brows = VGroup(), VGroup()
    for side in (-1, 1):
        x, y = side * 0.47, 1.48
        eye = curve(
            (x - 0.27, y),
            [((x - 0.13, y + lid), (x + 0.13, y + lid), (x + 0.27, y)),
             ((x + 0.11, y - lid), (x - 0.12, y - lid), (x - 0.27, y))],
            color, 3.8, "#F8D98B" if gold else CREAM,
        )
        pupil = Ellipse(width=0.115, height=min(0.19, 1.45 * lid),
                        stroke_width=0, fill_color=INK, fill_opacity=1).move_to(pt(x, y))
        brow = curve(
            (side * 0.19, inner_brow),
            [((side * 0.38, inner_brow + 0.09), (side * 0.62, outer_brow + 0.07),
              (side * 0.79, outer_brow))],
            color, 6.3,
        )
        brow.set_cap_style(CapStyleType.ROUND)
        eyes.add(VGroup(eye, pupil))
        brows.add(brow)
    mouth = curve((-0.28, mouth_end),
                  [((-0.14, mouth_mid), (0.14, mouth_mid), (0.28, mouth_end))],
                  color, 4.5)
    mouth.set_cap_style(CapStyleType.ROUND)
    return VGroup(eyes, brows, mouth).set_z_index(ACTOR + 1)


def head(expression, gold):
    neck = box(0.94, 0.90, (0, 0.10), SKIN, INK)
    ears = VGroup(*[
        Ellipse(width=0.42, height=0.58, stroke_color=INK, stroke_width=2.5,
                fill_color=SKIN, fill_opacity=1).move_to(pt(side * 1.07, 1.28))
        for side in (-1, 1)
    ])
    outline = curve(
        (0, 2.60),
        [
            ((-0.79, 2.61), (-1.21, 2.20), (-1.13, 1.35)),
            ((-1.11, 0.63), (-0.62, 0.27), (0, 0.27)),
            ((0.62, 0.27), (1.11, 0.63), (1.13, 1.35)),
            ((1.21, 2.20), (0.79, 2.61), (0, 2.60)),
        ], GOLD if gold else INK, 3.2, SKIN_LIT if gold else SKIN,
    )
    hair = curve(
        (-1.14, 1.66),
        [
            ((-1.42, 2.23), (-0.91, 2.74), (-0.15, 2.66)),
            ((0.24, 2.83), (1.10, 2.59), (1.16, 2.08)),
            ((1.23, 1.88), (1.16, 1.73), (1.12, 1.63)),
            ((0.94, 1.81), (0.83, 2.03), (0.69, 2.18)),
            ((0.34, 1.97), (-0.12, 1.98), (-0.38, 2.23)),
            ((-0.59, 1.96), (-0.94, 1.87), (-1.14, 1.66)),
        ], INK, 2.1, HAIR,
    )
    nose = curve((0.02, 1.40), [((0.01, 1.26), (-0.15, 1.14), (0.08, 1.14))],
                 "#63483D", 3)
    features = facial_features(expression, gold)
    face = VGroup(ears, outline, hair, nose).set_z_index(ACTOR)
    return neck.set_z_index(ACTOR - 1), face, features


def figure(expression="neutral", gold=True, pose="neutral", green=False):
    neck, face, features = head(expression, gold)
    body = shoulders(pose, green)
    actor = VGroup(neck, body, face, features)
    actor.neck, actor.body, actor.face, actor.features = neck, body, face, features
    return actor


def establish(scene, *, context=False, **person):
    backdrop, actor = room(context), figure(**person)
    scene.add(backdrop, actor, scope_tag(size=28, color=TEXT).set_z_index(TEXT_LAYER))
    return backdrop, actor


def face_change(actor, expression, gold=True):
    _, face, features = head(expression, gold)
    return AnimationGroup(Transform(actor.face, face), Transform(actor.features, features))


def sound(force=0.58, x=4.56, y=0.84):
    """Schematic sound wave with fixed spacing and a variable amplitude."""
    half_width = 1.31
    points = [
        pt(x + half_width * u, y + force * np.cos(PI * u / 2) ** 2 * np.sin(3 * PI * u))
        for u in np.linspace(-1, 1, 65)
    ]
    wave = VMobject(stroke_color=BLUE, stroke_width=10).set_points_smoothly(points)
    return wave.set_z_index(PROP)


def folder(x=0, y=1.43):
    cover = box(3.19, 2.64, (x, y), CREAM, "#A98666", radius=0.17)
    tab = box(0.94, 0.27, (x - 0.91, y + 1.24), CREAM, radius=0.09)
    fold = Line(pt(x - 1.34, y - 1.00), pt(x + 1.34, y - 1.00),
                stroke_width=2.6, color="#A98666")
    return VGroup(tab, cover, fold).set_z_index(PROP)


def posture_question():
    question = question_card("Posture alone: still a clue?", y=3.34, color=TEXT,
                             size=38).shift(RIGHT * 0.5)
    markers = VGroup(*[
        Circle(radius=0.53, stroke_color=TEXT, stroke_width=3,
               fill_color="#C9D1DF", fill_opacity=0.95).move_to(pt(x, 1.86))
        for x in (3.98, 5.23)
    ])
    return question.set_z_index(TEXT_LAYER), markers.set_z_index(PROP)


def posture_test(pose):
    return figure("neutral", gold=False, pose=pose, green=True), folder(), sound(force=0)


def check_bubble():
    bubble = boxed_label("ask in\nclear words", TEAL, size=31, pad=0.22,
                         fill_opacity=0.32, stroke=3.2)
    bubble.move_to(pt(4.62, -0.64)).set_z_index(TEXT_LAYER)
    return bubble


def paper_stack(count, x, y):
    cards = VGroup()
    for index in range(count):
        card = box(1.38, 1.00, (0, 0), CREAM, "#AE8A65", radius=0.10)
        card.rotate((index - (count - 1) / 2) * 0.22)
        card.shift(pt(x + (index - (count - 1) / 2) * 0.27, y + index * 0.07))
        cards.add(card)
    return cards.set_z_index(PROP)


def observation_sheet():
    page = box(1.65, 1.87, (4.39, 0.22), CREAM, "#AE8A65", radius=0.10)
    rules = VGroup(*[
        Line(pt(3.91, y), pt(4.92, y), color="#896A55", stroke_width=2.3)
        for y in (0.69, 0.35, 0.01, -0.33)
    ])
    return VGroup(page, rules).set_z_index(PROP)


class S00Hook(SpokenScene, TitleCard):
    """Spoken opening of the two-part title beat."""

    LESSON = LESSON
    TITLE = TITLE

    def construct(self):
        backdrop, actor = establish(self, gold=False)
        self.at("watch that silent face")
        self.play(face_change(actor, "neutral"), run_time=1.5)

        question = label("face alone?", -4.69, 0.24, GOLD, size=38)
        mark = label("?", -4.69, 1.32, GOLD, size=73)
        self.at("can one face tell")
        self.play(FadeIn(question), GrowFromCenter(mark), run_time=1.42)

        narrowed = facial_features("eyes narrowed")
        self.at("narrow their eyes")
        self.play(Transform(actor.features[0], narrowed[0]), run_time=0.77)
        squint = facial_features("squint")
        self.at("scrunch their brows")
        self.play(Transform(actor.features, squint), run_time=0.72)
        likeness = VGroup(*head("squint", True)[1:])
        likeness[0][1].set_fill("#E2AE71")
        zoom = 1.23
        likeness.scale(zoom, about_point=pt(0, 0.82))
        self.play(Transform(actor.face, likeness[0]), Transform(actor.features, likeness[1]),
                  run_time=1.67)

        self.at("even that clear look")
        self.play(face_change(actor, "squint"),
                  Indicate(mark, color="#F4D081", scale_factor=1.15), run_time=2.24)
        self.finish()


class S01Title(TitleCard):
    LESSON = LESSON
    TITLE = TITLE

    def construct(self):
        establish(self, expression="squint")
        title_words = self.TITLE.replace(" a Face:", "\na Face:").replace(" Clues", "\nClues")
        lesson_words = self.LESSON.replace(" and ", "\nand ").replace(" Clues", "\nClues")
        title = label(title_words, 4.67, 1.17, size=34, width=2.75)
        lesson = label(lesson_words, 4.67, -0.71, CREAM, size=28, width=2.75)
        rule = Line(pt(3.47, 0.22), pt(5.86, 0.22), color=GOLD, stroke_width=3)
        self.play(FadeIn(title, shift=UP * 0.10), Create(rule), FadeIn(lesson),
                  run_time=0.56)
        self.wait(1.05)
        self.play(FadeOut(title), FadeOut(rule), FadeOut(lesson), run_time=0.38)
        self.finish()


def muscle_arm():
    upper = pt(-5.39, 1.15)
    elbow = pt(-4.72, -0.27)
    wrist = pt(-3.53, 0.43)
    limb = VMobject().set_points_smoothly([upper, elbow, wrist])
    outline = limb.copy().set_stroke(GREEN, 32).set_cap_style(CapStyleType.ROUND)
    fill = limb.copy().set_stroke("#456354", 25).set_cap_style(CapStyleType.ROUND)
    bones = VGroup(Line(upper, elbow, color=CREAM, stroke_width=7),
                   Line(elbow, wrist, color=CREAM, stroke_width=7))
    band = curve((-5.35, 1.12),
                 [((-4.91, 1.18), (-4.42, 0.63), (-3.87, 0.25)),
                  ((-4.31, 0.37), (-4.54, 0.32), (-5.35, 1.12))],
                 GREEN, 2.8, GREEN)
    return VGroup(outline, fill, bones, band).set_z_index(PROP)


def facial_bands(features, contracted=False):
    eyes, brows, mouth = features
    brow_bands, lid_bands, mouth_bands = VGroup(), VGroup(), VGroup()
    for side, brow, eye, corner, lid_position in zip(
        (-1, 1), brows, eyes, (mouth.get_start(), mouth.get_end()), (0.07, 0.43)
    ):
        for bands, x, y, end in (
            (brow_bands, 0.35, 2.18, brow.point_from_proportion(0.65)),
            (lid_bands, 0.93, 1.57, eye[0].point_from_proportion(lid_position)),
            (mouth_bands, 0.88, 0.99, corner),
        ):
            start = pt(side * x, y)
            if contracted:
                start = interpolate(start, end, 0.27)
            band = Line(start, end, stroke_width=14, color=GOLD)
            band.set_cap_style(CapStyleType.ROUND)
            tether = Dot(end, radius=0.077, color="#FFE6AC")
            bands.add(VGroup(band, tether))
    return close_face(VGroup(brow_bands, lid_bands, mouth_bands)).set_z_index(ACTOR + 2)


def close_face(diagram):
    return diagram.scale(2.14, about_point=pt(0, 1.42)).shift(DOWN * 1.23)


class S02FaceMuscles(SpokenScene):
    def construct(self):
        _, actor = establish(self, expression="squint")
        self.at("to see why")
        self.play(actor.animate.scale(1.22, about_point=ORIGIN), run_time=2.20)

        arm = muscle_arm()
        arm_label = label("body muscle\npulls bone", -4.80, -1.28, GREEN)
        self.at("most muscles", lead=0.65)
        self.play(FadeIn(arm), run_time=0.81)
        self.at("pull on bones")
        pull = Arrow(pt(-4.42, 0.92), pt(-4.92, 1.34), buff=0, color=CREAM,
                     stroke_width=5, max_tip_length_to_length_ratio=0.36).set_z_index(PROP + 1)
        self.play(GrowArrow(pull), FadeIn(arm_label), run_time=1.09)

        _, closer, features = head("squint", True)
        bands = facial_bands(features)
        skin_label = label("facial muscle\npulls skin", 4.67, 0.44, GOLD)
        self.at("many facial muscles", lead=0.52)
        self.play(FadeOut(arm), FadeOut(pull), FadeOut(arm_label),
                  FadeOut(actor.neck), FadeOut(actor.body),
                  Transform(actor.face, close_face(closer)),
                  Transform(actor.features, close_face(features)), run_time=1.06)
        self.play(FadeIn(bands), run_time=0.70)
        self.at("attach to skin")
        self.play(FadeIn(skin_label), LaggedStart(*[Indicate(tether, color=CREAM, scale_factor=1.75)
                   for pair in bands for _, tether in pair], lag_ratio=0.17), run_time=1.88)

        new_features = facial_features("pull")
        short = facial_bands(new_features, contracted=True)
        close_face(new_features)
        self.at("pulling skin moves")
        tension = actor.face.copy()
        tension[1].set_fill("#E9B678")
        self.play(Transform(actor.face, tension), Transform(bands[0], short[0]),
                  Transform(actor.features[1], new_features[1]), run_time=1.70)
        self.at("eyelids and mouths")
        self.play(Transform(bands[1], short[1]), Transform(bands[2], short[2]),
                  Transform(actor.features[0], new_features[0]),
                  Transform(actor.features[2], new_features[2]), run_time=1.42)
        self.at("those same movements")
        _, neutral, eyes = head("neutral", True)
        self.play(FadeOut(bands), FadeOut(skin_label),
                  Transform(actor.face, close_face(neutral)), Transform(actor.features, close_face(eyes)),
                  run_time=2.15)
        self.finish()


def sunlight(strength=1.0):
    rays = VGroup()
    for offset, opacity in ((0.0, 0.48), (0.55, 0.36), (1.10, 0.29)):
        ray = Polygon(pt(-2.95, 2.48 - offset), pt(-2.56, 2.54 - offset),
                      pt(2.95, -0.22 - offset), pt(2.95, -0.66 - offset),
                      stroke_width=0, fill_color=GOLD, fill_opacity=min(0.9, opacity * strength))
        rays.add(ray)
    return rays.set_z_index(BEHIND + 1)


class S03FaceOverlap(SpokenScene):
    def construct(self):
        backdrop, actor = establish(self, expression="neutral")
        self.remove(actor.neck, actor.body)
        close_face(actor.face)
        close_face(actor.features)
        rays = sunlight()
        self.at("someone might narrow")
        self.play(face_change(actor, "neutral"), FadeIn(actor.neck), FadeIn(actor.body),
                  FadeIn(rays, shift=DOWN * 0.22), run_time=1.21)
        self.at("scrunch their brows")
        self.play(Transform(actor.features, facial_features("squint")), run_time=1.23)
        sun_label = label("bright sunlight", -4.73, 1.19, GOLD)
        self.at("bright sunlight")
        self.play(FadeIn(sun_label), run_time=0.75)

        self.at("start by noticing")
        noticed = actor.face.copy()
        noticed[1].set_fill("#DBAB79")
        self.play(Transform(actor.face, noticed), Transform(rays, sunlight(1.64)),
                  LaggedStart(Indicate(actor.features[0], color="#FFE2A2", scale_factor=1.14),
                              Indicate(actor.features[1], color="#FFE2A2", scale_factor=1.15),
                              lag_ratio=0.65), run_time=2.14)

        sheet = observation_sheet()
        card = paper_stack(1, 4.97, -0.36).rotate(-0.19)
        self.at("in the game")
        self.play(FadeOut(sun_label), FadeIn(sheet, shift=UP * 0.35),
                  face_change(actor, "squint"), Transform(rays, sunlight()), run_time=1.04)
        self.at("note the clue")
        check = VMobject(stroke_color="#694E45", stroke_width=4).set_points_as_corners(
            [pt(3.64, 0.66), pt(3.72, 0.58), pt(3.84, 0.77)]).set_z_index(PROP + 1)
        self.play(Create(check), run_time=0.78)
        self.at("check their guess")
        self.play(FadeIn(card, shift=UP * 0.33), run_time=1.13)
        self.finish()


def vocal_cutaway():
    """A side-facing airway on the same head and chest landmarks."""
    profile = curve(
        (-0.55, -0.16),
        [
            ((-0.56, 0.27), (-0.71, 0.58), (-0.87, 0.94)),
            ((-1.30, 1.63), (-1.05, 2.47), (-0.29, 2.61)),
            ((0.48, 2.78), (0.88, 2.34), (0.95, 1.83)),
            ((1.08, 1.61), (1.39, 1.47), (1.31, 1.38)),
            ((1.18, 1.30), (0.92, 1.36), (1.05, 1.19)),
            ((1.20, 1.10), (1.18, 0.96), (1.00, 0.95)),
            ((1.10, 0.65), (0.91, 0.49), (0.51, 0.47)),
            ((0.32, 0.38), (0.37, 0.03), (0.41, -0.18)),
            ((0.15, -0.34), (-0.28, -0.34), (-0.55, -0.16)),
        ], BLUE, 3.4, "#354A60",
    ).set_z_index(ACTOR + 1)
    lungs = VGroup(*[
        Ellipse(width=0.96, height=1.52, stroke_color=BLUE, stroke_width=2.5,
                fill_color="#396F82", fill_opacity=1).rotate(side * -0.23)
        .move_to(pt(side * 0.64, -1.51))
        for side in (-1, 1)
    ]).set_z_index(ACTOR + 1)
    airway = curve(
        (0, -1.20),
        [((0.08, -0.77), (-0.01, -0.16), (-0.04, 0.35)),
         ((-0.09, 0.64), (-0.15, 0.83), (0.02, 1.01))],
        "#5AA9C3", 15,
    ).set_z_index(ACTOR + 1)
    return VGroup(profile, lungs, airway)


def vocal_folds(gap=0.08):
    bands = VGroup(*[
        Line(pt(-0.04 + side * gap, 0.35), pt(-0.04 + side * (gap + 0.29), 0.43),
             color=BLUE, stroke_width=8).set_cap_style(CapStyleType.ROUND)
        for side in (-1, 1)
    ])
    return bands.set_z_index(PROP)


def airflow(from_side, end=0.39):
    return curve((from_side * 0.64, -1.71),
                 [((from_side * 0.59, -1.27), (0.30 * from_side, -1.03), (0, -1.02)),
                  ((0.02, -0.63), (0.02, -0.10), (-0.04, end))],
                 BLUE, 1)


def air_dots(scene, seconds):
    """A rising packet on each side, only while the narration traces airflow."""
    trips = []
    for index, side in enumerate((-1, 1, -1, 1, -1, 1)):
        path = airflow(side)
        dot = Dot(path.get_start(), radius=0.12 + (index % 2) * 0.022,
                  color="#B9EEFA").set_z_index(PROP - 1)
        trips.append(Succession(FadeIn(dot, run_time=0.15),
                                MoveAlongPath(dot, path, rate_func=linear, run_time=0.72),
                                FadeOut(dot, run_time=0.18)))
    scene.play(LaggedStart(*trips, lag_ratio=0.24), run_time=seconds)


def sound_paths():
    mouth = curve((-0.04, 0.42),
                  [((-0.11, 0.81), (-0.08, 1.02), (0.44, 1.07)),
                   ((0.71, 1.08), (0.85, 1.03), (1.12, 1.10))],
                  BLUE, 5.2)
    nose = curve((-0.08, 0.80),
                 [((-0.14, 1.11), (0.09, 1.48), (0.41, 1.51)),
                  ((0.72, 1.55), (0.84, 1.48), (1.23, 1.43))],
                 BLUE, 5.2)
    return VGroup(mouth, nose).set_z_index(PROP - 1)


def throat_hand():
    hand = curve(
        (2.00, -0.79),
        [
            ((1.69, -0.75), (1.49, -0.52), (1.30, -0.30)),
            ((1.14, -0.14), (0.70, 0.05), (0.46, 0.14)),
            ((0.30, 0.21), (0.39, 0.37), (0.57, 0.33)),
            ((0.76, 0.28), (0.96, 0.20), (1.09, 0.16)),
            ((0.91, 0.26), (0.66, 0.34), (0.50, 0.45)),
            ((0.39, 0.54), (0.46, 0.67), (0.64, 0.61)),
            ((1.02, 0.49), (1.41, 0.39), (1.57, 0.11)),
            ((1.71, -0.12), (1.98, -0.21), (2.17, -0.31)),
            ((2.22, -0.58), (2.11, -0.73), (2.00, -0.79)),
        ], INK, 2.6, SKIN_LIT,
    )
    return hand.set_z_index(PROP)


def fold_detail(gap=0.08):
    throat = box(2.26, 1.46, (-4.63, 0.93), "#294E65", BLUE)
    bands = vocal_folds(gap).scale(1.75).move_to(throat)
    bands.set_stroke(width=14)
    return VGroup(throat, bands).set_z_index(PROP)


class S04VoiceMechanism(SpokenScene):
    def construct(self):
        _, actor = establish(self, expression="squint")
        self.at("next comes a second clue")
        cutaway = vocal_cutaway()
        self.play(FadeOut(actor.neck), FadeOut(actor.face), FadeOut(actor.features),
                  DrawBorderThenFill(cutaway), run_time=2.74)

        self.at("air from the lungs")
        lungs_lit = cutaway[1].copy().set_fill("#5CA7B9")
        self.play(Transform(cutaway[1], lungs_lit), run_time=0.74)
        self.at("vibrates the vocal folds", lead=0.31)
        folds = vocal_folds()
        self.play(FadeIn(folds), run_time=0.42)
        air_dots(self, 1.15)

        folds_label = place_label(label("vocal folds", -4.65, 0.45, BLUE),
                                 actor, dirs=(LEFT,), buff=0.47)
        folds_label.move_to(pt(-4.63, -0.29))
        self.at("two small bands")
        detail = fold_detail()
        self.play(FadeIn(detail, scale=0.84), run_time=0.58)
        self.play(FadeIn(folds_label), run_time=0.36)
        open_bands = fold_detail(0.25)
        self.play(Transform(folds, vocal_folds(0.23)), Transform(detail[1], open_bands[1]),
                  rate_func=lambda t: 0.5 - 0.5 * np.cos(8 * PI * t), run_time=1.76)

        channels = sound_paths()
        wave = sound()
        mouth_label = label("mouth\nand nose", 4.65, 1.92, BLUE, width=2.4)
        self.at("your mouth and nose", lead=0.58)
        resonant = cutaway[0].copy().set_fill("#456D85")
        self.play(FadeOut(detail), Transform(cutaway[0], resonant),
                  LaggedStart(Create(channels[0]), Create(channels[1]), lag_ratio=0.33),
                  run_time=1.28)
        self.at("then shape that sound")
        self.play(swap(folds_label, mouth_label, run_time=1.08), Create(wave),
                  run_time=1.37)

        fingers = throat_hand()
        self.at("two fingers", lead=0.32)
        self.play(FadeOut(mouth_label), FadeIn(fingers, shift=LEFT * 0.47),
                  run_time=1.62)
        self.at("while humming", lead=0.37)
        rings = VGroup(*[
            Arc(radius=r, start_angle=1.95, angle=2.38, arc_center=pt(0.39, 0.38),
                color=BLUE, stroke_width=3.3).set_z_index(PROP - 1)
            for r in (0.34, 0.51, 0.68)
        ])
        self.play(LaggedStart(*[Create(ring) for ring in rings], lag_ratio=0.30),
                  Transform(wave, sound(0.78)), run_time=1.23)
        rest = vocal_cutaway()
        self.play(FadeOut(fingers), FadeOut(rings), Transform(wave, sound()),
                  Transform(cutaway[0], rest[0]), Transform(cutaway[1], rest[1]), run_time=0.73)
        self.finish()


class S05VoiceToPosture(SpokenScene):
    def construct(self):
        _, actor = establish(self, gold=False)
        cutaway, folds, channels = vocal_cutaway(), vocal_folds(), sound_paths()
        wave = sound()
        self.remove(actor.neck, actor.face, actor.features)
        self.add(cutaway, folds, channels, wave)

        self.at("loudness is one voice clue")
        self.play(FadeOut(cutaway), FadeOut(folds), FadeOut(channels),
                  FadeIn(actor.neck), FadeIn(actor.face), FadeIn(actor.features),
                  Transform(wave, sound(0.82)),
                  run_time=1.65)
        loudness = label("loudness", 4.61, 2.35, BLUE, size=38)
        self.play(FadeIn(loudness), run_time=0.58)

        self.at("listen for how loud")
        self.play(Transform(wave, sound(1.03)), run_time=1.03)
        self.at("or soft the voice")
        self.play(Transform(wave, sound(0.29)), run_time=1.45)

        self.at("now bring in a third clue")
        self.play(FadeOut(loudness), Transform(wave, sound(0.24)),
                  Transform(actor.body, shoulders(green=True)), run_time=1.53)
        posture = label("posture", -4.68, -0.73, GREEN, size=39)
        self.at("posture meaning how")
        self.play(FadeIn(posture), run_time=0.62)
        self.at("their shoulders back")
        held_pose = shoulders("reach", green=True)
        held_pose[0].set_fill("#6A876A")
        self.play(Transform(actor.body, held_pose), run_time=1.81)
        self.at("let us test")
        self.play(Transform(actor.body, shoulders(green=True)), FadeOut(posture),
                  run_time=1.33)
        self.finish()


class S06PredictPosture(SpokenScene):
    def construct(self):
        _, actor = establish(self, gold=False, green=True)
        wave = sound(0.24)
        cover = folder()
        folder_label = label("stiff folder", -4.68, 1.25, CREAM)
        self.add(wave)
        self.at("slide a folder")
        self.play(FadeIn(cover, shift=RIGHT * 2.70), run_time=1.54)
        self.play(FadeIn(folder_label), run_time=0.61)

        self.at("silence the voice")
        self.play(Transform(wave, sound(0)), run_time=1.12)

        self.at("watch only the shoulders")
        evidence = shoulders(green=True)
        evidence[0].set_fill("#64836B")
        self.play(FadeOut(folder_label), Transform(actor.body, evidence), run_time=1.54)
        self.at("slumped low")
        self.play(Transform(actor.body, shoulders("slump", green=True)), run_time=1.06)
        self.at("bouncy and leaning forward")
        self.play(Succession(Transform(actor.body, shoulders("lift", green=True)),
                             Transform(actor.body, shoulders("reach", green=True)),
                             Transform(actor.body, shoulders("lean", green=True))),
                  run_time=2.35)

        question, markers = posture_question()
        self.at("without a face or voice")
        self.play(FadeIn(question, shift=UP * 0.10), run_time=0.80)
        self.at("can posture alone")
        self.play(DrawBorderThenFill(markers[0]), run_time=0.92)
        self.at("still send a clue", lead=0.09)
        marker_outline = markers[1].copy().set_fill(opacity=0)
        self.play(Create(marker_outline), run_time=1.73)
        self.remove(marker_outline)
        self.add(markers[1])
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(room(), *posture_test("lean"), *posture_question(),
                 scope_tag(size=28, color=TEXT).set_z_index(TEXT_LAYER))
        self.wait(4.5)


def screened_pose(pose):
    cover = folder(y=0.95).scale(0.72, about_point=pt(0, 0.22))
    return VGroup(shoulders(pose, green=True), cover)


class S08RevealAndGuidingIdea(SpokenScene):
    def construct(self):
        backdrop = room()
        actor, cover, muted = posture_test("lean")
        question, markers = posture_question()
        self.add(backdrop, actor, cover, muted, question, markers,
                 scope_tag(size=28, color=TEXT).set_z_index(TEXT_LAYER))
        self.at("yes a clue")
        yes = markers[0].copy().set_stroke(GREEN, 4).set_fill("#41674D", opacity=1)
        energy_shirt = actor.body[0].copy().set_fill("#789870")
        self.play(Transform(markers[0], yes), Transform(actor.body[0], energy_shirt),
                  rate_func=linear, run_time=0.20)
        energy = label("a clue about energy", -4.65, 0.69, GREEN)
        self.play(FadeIn(energy), run_time=0.75)

        panels = TwoPanel("suggests low energy", "suggests high energy",
                          colors=(GREEN, GREEN), top=2.76, bottom=-2.73,
                          width=11.93, size=32).set_z_index(BEHIND + 1)
        low, high = screened_pose("slump"), screened_pose("lean")
        panels.put(low, "left")
        panels.put(high, "right")
        self.at("slumped shoulders suggest", lead=0.53)
        self.play(FadeOut(energy), FadeOut(question), FadeOut(markers), FadeOut(muted),
                  FadeOut(actor), FadeOut(cover), FadeOut(backdrop[1]), FadeOut(backdrop[2]),
                  run_time=0.48)
        self.play(FadeIn(panels.left_frame), FadeIn(low, shift=DOWN * 0.34), run_time=0.79)
        self.play(FadeIn(panels.left_head), run_time=0.61)
        self.at("bouncy leaning arms", lead=0.53)
        lifted = panels.put(screened_pose("lift"), "right")
        self.play(FadeIn(panels.right_frame), FadeIn(lifted), run_time=0.78)
        self.play(Transform(lifted, high), FadeIn(panels.right_head), run_time=1.53)

        self.at("to see what those movements")
        self.play(FadeOut(panels.left_head), FadeOut(panels.right_head), run_time=0.35)
        self.play(FadeOut(panels.left_frame), FadeOut(panels.right_frame),
                  FadeOut(low), FadeOut(lifted), FadeIn(actor), FadeIn(cover),
                  FadeIn(backdrop[1]), FadeIn(backdrop[2]), run_time=0.93)
        self.add(backdrop)
        self.at("add context")
        self.play(FadeOut(cover, shift=DOWN * 1.35), Transform(backdrop, room(context=True)),
                  Transform(actor.body, shoulders(green=True)), run_time=1.52)
        context_label = label("context", -4.65, 1.43, PURPLE, size=38)
        self.at("the surrounding situation")
        self.play(FadeIn(context_label), run_time=0.65)
        rays = sunlight()
        self.at("what just happened")
        self.play(FadeIn(rays, shift=RIGHT * 0.25), run_time=1.54)

        self.at("faces voices posture")
        wave = sound()
        guiding_label = label("four clues\ntogether", -4.69, 0.44, TEXT, size=38)
        self.play(Succession(face_change(actor, "neutral"), Create(wave),
                             Indicate(actor.body[2], color="#C9EEAF", scale_factor=1.12)),
                  run_time=1.75)
        self.at("work together as clues")
        self.play(swap(context_label, guiding_label, run_time=1.20), run_time=1.20)
        self.at("because no single clue")
        self.play(Transform(wave, sound(0.73)), FadeOut(rays, shift=LEFT * 0.18),
                  run_time=1.97)
        self.finish()


def window_dividers():
    mullions = VGroup(
        Line(pt(-2.79, 2.38), pt(-2.79, -1.91), color=PURPLE, stroke_width=3),
        Line(pt(-2.79, 2.38), pt(2.79, 2.38), color=PURPLE, stroke_width=3),
        Line(pt(2.79, 2.38), pt(2.79, -1.91), color=PURPLE, stroke_width=3),
        Line(pt(-2.79, -1.91), pt(2.79, -1.91), color=PURPLE, stroke_width=3),
        Line(pt(-2.79, 0.22), pt(2.79, 0.22), color=PURPLE, stroke_width=2.6),
    )
    return mullions.set_stroke(opacity=0.51).set_z_index(BEHIND + 1)


def portrait(x, expression, tint):
    _, silhouette, features = head(expression, True)
    silhouette[1].set_fill(tint)
    picture = VGroup(silhouette, features).scale(0.89).move_to(pt(x, 0.66))
    rim = Circle(radius=1.35, stroke_color=GOLD, stroke_width=2.5,
                 stroke_opacity=0.64, fill_color="#41394B", fill_opacity=1)
    rim.move_to(picture).set_z_index(BEHIND + 2)
    return VGroup(rim, picture)


class S09ContextAndVariation(SpokenScene):
    def construct(self):
        backdrop, actor = establish(self, context=True, green=True)
        wave = sound(0.73)
        four = label("four clues\ntogether", -4.69, 0.44, TEXT, size=38)
        self.add(wave, four)

        self.at("context shapes what")
        sun = sunlight()
        self.play(FadeOut(wave), FadeOut(four), FadeIn(sun, shift=DOWN * 0.26),
                  run_time=1.25)
        window = window_dividers()
        self.at("a look seems to mean")
        self.play(Transform(actor.features, facial_features("squint")),
                  FadeOut(sun), Create(window), run_time=1.40)

        disagreement = question_card("People disagree", y=3.56, color=PURPLE,
                                     size=34).shift(RIGHT * 0.5).set_z_index(TEXT_LAYER)
        left = portrait(-4.65, "squint", "#BA9073")
        right = portrait(4.65, "wide", "#D1A27F")
        self.at("people disagree")
        self.play(FadeIn(left, shift=UP * 0.22),
                  FadeIn(right, shift=UP * 0.22), run_time=1.15)
        self.play(FadeIn(disagreement), run_time=0.65)
        self.at("the same specific feelings")
        alt = portrait(4.65, "squint", "#D1A27F")
        self.play(Transform(right, alt), Transform(backdrop, room(context=True, lit=True)),
                  run_time=1.47)
        self.at("facial movements vary")
        variability = label("varies across people", -4.65, -1.22, GOLD)
        self.play(swap(disagreement, variability, run_time=1.03),
                  Transform(left, portrait(-4.65, "wide", "#DFAB71")),
                  face_change(actor, "wide"), run_time=1.39)
        self.at("situations and cultures")
        self.play(FadeOut(window), FadeIn(sun, shift=RIGHT * 0.32),
                  Transform(backdrop, room(context=True)),
                  Transform(right, portrait(4.65, "smile", "#D1A27F")), run_time=1.40)

        self.at("people also smile", lead=0.49)
        self.play(FadeOut(variability), FadeOut(left), FadeOut(right),
                  FadeOut(sun), Transform(actor.features, facial_features("smile")),
                  run_time=0.97)
        polite = chip("polite?", GOLD, size=32).move_to(pt(-4.69, 0.60)).set_z_index(TEXT_LAYER)
        unsure = chip("unsure?", GOLD, size=32).move_to(pt(4.65, 0.60)).set_z_index(TEXT_LAYER)
        self.at("polite or unsure")
        self.play(LaggedStart(FadeIn(polite), FadeIn(unsure), lag_ratio=0.63),
                  run_time=1.14)
        self.finish()


def calm_voice():
    """Evenly spaced blue packets for slow, calm speech."""
    pulses = VGroup()
    for x in (3.66, 4.57, 5.48):
        pulse = curve((x - 0.28, 0.75),
                      [((x - 0.17, 0.75), (x - 0.11, 0.75), (x - 0.08, 0.97)),
                       ((x - 0.03, 1.30), (x + 0.02, 1.30), (x + 0.07, 0.94)),
                       ((x + 0.11, 0.65), (x + 0.22, 0.75), (x + 0.28, 0.75))],
                      BLUE, 5)
        pulses.add(pulse)
    return pulses.set_z_index(PROP)


class S10MismatchAndAsk(SpokenScene):
    def construct(self):
        backdrop, actor = establish(self, context=True, expression="smile", green=True)
        mismatch = label("clues disagree", -4.68, 1.18, TEXT, size=36)
        self.at("clues can even disagree")
        self.play(FadeIn(mismatch, shift=UP * 0.12), run_time=0.82)

        self.at("wide eyes")
        face_alert = actor.face.copy()
        face_alert[1].set_fill("#E0AF75")
        self.play(Transform(actor.face, face_alert),
                  Transform(actor.features, facial_features("wide")), run_time=0.91)
        self.at("relaxed shoulders")
        resting = shoulders(green=True)
        resting[0].set_fill("#6A876A")
        self.play(Transform(actor.body, resting), run_time=0.90)
        waves = calm_voice()
        self.at("a slow calm voice")
        self.play(LaggedStart(*[Create(p) for p in waves], lag_ratio=0.60),
                  run_time=1.95)

        mark = label("?", -4.68, 0.03, GOLD, size=76)
        self.at("because single clues overlap")
        self.play(GrowFromCenter(mark), Transform(actor.body, shoulders()),
                  run_time=1.42)
        self.at("missing a guess")
        self.play(face_change(actor, "wide", gold=False),
                  Transform(actor.body, resting), run_time=1.65)
        self.at("reading clues means guessing")
        self.play(FadeOut(mismatch), face_change(actor, "wide"),
                  mark.animate.set_color(TEXT).scale(0.86), run_time=1.80)

        self.at("checking the scene")
        window = window_dividers()
        self.play(Create(window), Transform(backdrop, room(context=True, lit=True)),
                  run_time=0.91)
        ask = check_bubble()
        self.at("asking in clear words")
        self.play(FadeOut(waves), FadeIn(ask, shift=UP * 0.24),
                  mark.animate.scale(0.72), run_time=1.68)
        self.finish()


def tabletop():
    return box(11.97, 2.72, (0, -1.51), "#493F49", "#876E74",
               radius=0.25).set_z_index(ACTOR + 2)


def trial_frame(x, paired=False):
    if paired:
        return VGroup(*[
            box(1.09, 1.30, (x + offset, -1.10), "#443D52", PURPLE, radius=0.12)
            for offset in (-0.63, 0.63)
        ]).set_z_index(PROP)
    return box(2.38, 1.30, (x, -1.10), "#443D52", CREAM, radius=0.13).set_z_index(PROP)


class S11Handoff(SpokenScene):
    def construct(self):
        backdrop, actor = establish(self, context=True, expression="wide", green=True)
        self.remove(backdrop)
        backdrop = room(context=True, lit=True)
        self.add(backdrop)
        actor.body[0].set_fill("#6A876A")
        window = window_dividers()
        mark = label("?", -4.68, 0.03, TEXT, size=47)
        ask = check_bubble()
        self.add(window, mark, ask)
        self.at("use face voice body")
        voice = calm_voice()
        remembered_face = actor.face.copy()
        remembered_face[1].set_fill("#E8B775")
        self.play(Transform(actor.face, remembered_face), run_time=0.81)
        self.at("voice body and scene")
        self.play(Succession(LaggedStart(*[Create(p) for p in voice], lag_ratio=0.26),
                             Indicate(actor.body[2], color="#AFD889", scale_factor=1.12)),
                  run_time=0.86)
        self.at("scene to form a guess")
        self.play(Transform(backdrop, room(context=True)),
                  face_change(actor, "wide"), run_time=0.95)
        self.at("clear words to check")
        self.play(FadeOut(mark), Indicate(ask.box, color="#71D9D8", scale_factor=1.03),
                  run_time=1.22)

        table = tabletop()
        self.at("now try it indoors")
        self.play(FadeOut(voice), FadeOut(ask), run_time=0.34)
        dimmed = actor.copy()
        backdrop_ink = ManimColor(PANEL_PURPLE)
        for piece in dimmed.family_members_with_points():
            piece.set_fill(interpolate_color(piece.get_fill_color(), backdrop_ink, 0.42),
                           family=False)
            piece.set_stroke(interpolate_color(piece.get_stroke_color(), backdrop_ink, 0.42),
                             family=False)
        self.play(FadeIn(table, shift=UP * 0.44), Transform(actor, dimmed), run_time=0.84)

        cards = paper_stack(4, -4.14, -1.20)
        card_label = label("four cue cards", -4.14, -2.26, CREAM)
        self.at("four acted cue cards")
        self.play(FadeIn(cards, shift=UP * 0.33), run_time=0.85)
        self.play(FadeIn(card_label), run_time=0.41)

        strip = box(2.16, 0.80, (0, -1.13), CREAM, "#AE8A65",
                    radius=0.12).set_z_index(PROP)
        rule = Line(pt(-0.68, -1.13), pt(0.68, -1.13),
                    color="#967657", stroke_width=3).set_z_index(PROP + 1)
        strip = VGroup(strip, rule)
        strip_label = label("one plain sentence", 0, -2.26, CREAM)
        self.at("one plain sentence")
        self.play(FadeIn(strip, shift=UP * 0.33), run_time=0.66)
        self.play(FadeIn(strip_label), run_time=0.39)

        stiff_folder = folder(4.14, -1.11).scale(0.48)
        folder_label = label("stiff folder", 4.14, -2.26, CREAM)
        self.at("a stiff folder")
        self.play(FadeIn(stiff_folder, shift=UP * 0.30), run_time=0.73)
        self.play(FadeIn(folder_label), run_time=0.43)

        self.at("test each clue alone")
        single = label("each clue alone", -4.14, -2.26, CREAM)
        self.play(Transform(cards, trial_frame(-4.14)), swap(card_label, single, run_time=0.91),
                  run_time=1.18)
        self.at("all three together")
        together = label("all three together", 0, -2.26, CREAM)
        self.play(Transform(strip, trial_frame(0)), swap(strip_label, together, run_time=0.90),
                  run_time=1.02)
        self.at("one face in two scenes")
        two = label("one face in\ntwo scenes", 4.14, -2.32, PURPLE, size=30, width=2.8)
        self.play(Transform(stiff_folder, trial_frame(4.14, paired=True)),
                  swap(folder_label, two, run_time=1.04), run_time=1.42)
        self.finish()


class S12End(EndCard):
    LINE = "Faces, voices, posture, and context give clues, not mind-reading."
