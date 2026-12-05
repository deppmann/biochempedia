"""One folio of schematic evidence for psychosis, dissociation and personality disorders."""

from bp_parts import *

# Colour map from the house palette and the reference film.
# BLUE: reality testing and voices. GOLD: integration. VIOLET: personality patterns.
# GREEN: dopamine, its receptors and pathway. TEXT: evidence and neutral anatomy.
VIOLET = "#A888E0"
PAPER = "#303944"
ANATOMY = "#424E5B"
NEUTRAL = "#B6C1CF"
DARK = "#202833"
CENTER = 0.45
ROOM_AT = (-2.05, -0.22)
VOICE_AT = (-2.05, 0.88)
HAND_AT = (2.95, -0.28)
BRAIN_AT = (0.35, 0.06)
BRAIN_SCALE = 1.33
STRIATUM = (-0.66, 0.23)
DEPLETED_STRIATUM_FILL = "#304437"
DEPLETED_STRIATUM_RIM = "#779776"
MIDBRAIN = (0.60, -0.60)
MAP_Y = -0.38
PIN_AT = (0.18, -0.37)
MAP_EYE_AT = (1.90, 0.40)
QUESTION = "Which experiences mattered?"
QUESTION_CARD = dict(y=2.67, color=TEXT, size=40)
OCCUPANCY_LEFT, OCCUPANCY_RIGHT = -4.7, 5.42


def point(x, y):
    return np.array([x, y, 0.0])


def label(words, x=CENTER, y=2.57, color=TEXT, size=36, max_w=9.8):
    return fit_text(words, size=size, color=color, min_size=28, max_w=max_w, weight=SEMIBOLD).move_to(point(x, y))


def panel(width, height, x, y, fill, rim=NEUTRAL, stroke=2, radius=0.14):
    return RoundedRectangle(
        width=width, height=height, corner_radius=radius,
        stroke_color=rim, stroke_width=stroke, fill_color=fill, fill_opacity=1,
    ).move_to(point(x, y))


def line(a, b, color=NEUTRAL, width=3):
    return Line(point(*a), point(*b), color=color, stroke_width=width)


def outline(start, segments, color=TEXT, width=3.5, fill=None):
    drawing = VMobject(
        stroke_color=color, stroke_width=width,
        fill_color=fill or color, fill_opacity=1 if fill else 0,
    )
    drawing.start_new_path(point(*start))
    for a, b, end in segments:
        drawing.add_cubic_bezier_curve_to(point(*a), point(*b), point(*end))
    if fill:
        drawing.close_path()
    return drawing


def eye():
    lid = outline((-0.84, 0), [
        ((-0.45, 0.59), (0.45, 0.59), (0.84, 0)),
        ((0.45, -0.59), (-0.45, -0.59), (-0.84, 0)),
    ], BLUE, fill=DARK)
    iris = Circle(radius=0.22, color=BLUE, fill_color=BLUE, fill_opacity=1)
    pupil = Dot(radius=0.077, color=DARK)
    return VGroup(lid, iris, pupil)


def link_tile(x=0):
    tile = panel(1.70, 1.60, x, 0, "#4D4536", GOLD, stroke=4, radius=0.27)
    center = Circle(radius=0.25, fill_color=GOLD, fill_opacity=1, stroke_width=0).move_to(point(x, 0))
    return VGroup(tile, center)


def pattern_tile():
    tile = panel(1.52, 1.55, 0, 0, "#453950", VIOLET, stroke=3.5, radius=0.20)
    rungs = VGroup(*(line((-0.39, y), (0.39, y), VIOLET, 6) for y in (0.29, 0, -0.29)))
    return VGroup(tile, rungs)


def folio():
    """Fixed light table, paper and the three indexed tabs."""
    edge = panel(12.73, 6.72, -0.02, -0.02, DARK, "#BFC8D3", radius=0.20)
    sheet = panel(11.47, 6.34, CENTER, -0.02, PAPER, "#8392A1", radius=0.11)
    emblems = VGroup(
        eye().set_width(0.65).move_to(point(-5.91, 1.82)),
        VGroup(link_tile(-0.55), link_tile(0.55)).set_width(0.64).move_to(point(-5.91, 0)),
        pattern_tile().set_width(0.58).move_to(point(-5.91, -1.82)),
    )
    tabs = VGroup(*(
        panel(0.91, 1.29, -5.91, y, DARK, tone, stroke=2.6, radius=0.15)
        for y, tone in zip((1.82, 0, -1.82), (BLUE, GOLD, VIOLET))
    ))
    return VGroup(edge, sheet, tabs, emblems)


def room(at=ROOM_AT):
    wall = Polygon(
        point(-2.38, 1.55), point(1.29, 1.55), point(2.40, 0.85),
        point(2.40, -1.78), point(-2.38, -1.78),
        fill_color=ANATOMY, fill_opacity=1, stroke_color=NEUTRAL, stroke_width=4,
    )
    floor = Polygon(
        point(-2.38, -1.78), point(2.40, -1.78), point(2.40, -0.98),
        point(1.29, -0.54), point(-2.38, -0.54),
        fill_color=DARK, fill_opacity=1, stroke_color=NEUTRAL, stroke_width=2.5,
    )
    corner = line((1.29, 1.55), (1.29, -0.54), NEUTRAL, 2.5)
    door = panel(0.83, 1.48, -1.42, -0.22, DARK, NEUTRAL, radius=0.025)
    window = panel(1.29, 0.84, 0.26, 0.48, PAPER, NEUTRAL, radius=0.055)
    cross = VGroup(line((-0.38, 0.48), (0.90, 0.48)), line((0.26, 0.07), (0.26, 0.90)))
    return VGroup(wall, floor, corner, door, window, cross).move_to(point(*at))


def ribbon(at=VOICE_AT, amplitude=0.76, span=1.87):
    """Schematic sound ribbon with a tapered, analytic envelope."""
    x = np.linspace(-1, 1, 121)
    envelope = (1 - x**2) ** 1.4
    y = amplitude * envelope * np.sin(3.7 * PI * x)
    thickness = 0.06 + 0.14 * envelope

    def band(offset, weight, fill):
        upper = [point(a * span, b + offset + t * weight) for a, b, t in zip(x, y, thickness)]
        lower = [point(a * span, b + offset - t * weight) for a, b, t in zip(x, y, thickness)]
        return VMobject(stroke_width=0, fill_color=fill, fill_opacity=1).set_points_as_corners(
            [*upper, *reversed(lower), upper[0]]
        )

    return VGroup(band(-0.18, 1.63, "#337A91"), band(0, 1, BLUE)).move_to(point(*at))


def hand(at=HAND_AT, flex=0.0):
    """One hand silhouette, with the fingertip positions changing as the fingers flex."""
    d = flex
    shape = outline((1.02, -1.70), [
        ((0.68, -1.50), (0.65, -1.11), (0.25, -0.95)),
        ((-0.10, -0.85), (-0.92, -0.68), (-1.50, -0.19)),
        ((-1.82, 0.12), (-1.59, 0.41), (-1.24 + d, 0.18 - 0.36*d)),
        ((-0.89 + d, -0.04), (-0.58, -0.13), (-0.38, -0.10)),
        ((-0.77 + d, 0.46), (-1.59 + d, 1.29 - d), (-1.25 + d, 1.40 - d)),
        ((-1.06 + d, 1.52 - d), (-0.64, 0.97 - 0.45*d), (-0.21, 0.45)),
        ((-0.36 + d, 0.98), (-0.70 + d, 1.66 - d), (-0.37 + d, 1.68 - d)),
        ((-0.12 + d, 1.74 - d), (0.00, 1.01), (0.18, 0.47)),
        ((0.26 + d, 0.94), (0.14 + d, 1.55 - d), (0.45 + d, 1.42 - d)),
        ((0.63 + d, 1.33 - d), (0.49 + d, 0.61), (0.53, 0.28)),
        ((0.69, 0.61), (0.76 + d, 1.05 - d), (0.96 + d, 0.87 - d)),
        ((1.10 + d, 0.72 - d), (0.97, 0.26), (0.99, -0.21)),
        ((1.08, -0.63), (1.39, -0.90), (1.64, -1.14)),
        ((1.52, -1.37), (1.29, -1.61), (1.02, -1.70)),
    ], TEXT, 4, ANATOMY)
    crease = outline((-0.34, -0.14), [
        ((0.04, -0.24), (0.25, -0.47), (0.36, -0.72)),
    ], NEUTRAL, 2.6)
    return VGroup(shape, crease).shift(point(*at))


def receptor(at=(CENTER, 0.12), size=1):
    """Docking cup and separate block, sharing their geometry between the two scenes."""
    cup = outline((-1.02, 0.61), [
        ((-1.02, -0.20), (-0.69, -0.86), (0, -0.86)),
        ((0.69, -0.86), (1.02, -0.20), (1.02, 0.61)),
        ((0.87, 0.61), (0.73, 0.61), (0.58, 0.61)),
        ((0.58, -0.02), (0.40, -0.41), (0, -0.41)),
        ((-0.40, -0.41), (-0.58, -0.02), (-0.58, 0.61)),
        ((-0.73, 0.61), (-0.87, 0.61), (-1.02, 0.61)),
    ], GREEN, 4, "#49714A")
    block = panel(1.0, 0.60, 0.13, 0.58, TEXT, TEXT, radius=0.10)
    for mob in (cup, block):
        mob.scale(size, about_point=ORIGIN).shift(point(*at))
    return cup, block


def task_card(at=(-0.25, -0.42)):
    paper = panel(2.35, 2.76, 0, 0, "#3F4A56", TEXT, stroke=3.2, radius=0.16)
    mark = VGroup()
    for y in (0.65, 0, -0.65):
        mark.add(Square(side_length=0.25, color=NEUTRAL, stroke_width=2.2).move_to(point(-0.67, y)))
        mark.add(line((-0.38, y), (0.71, y), NEUTRAL, 3))
    return VGroup(paper, mark).move_to(point(*at))


def evidence_slip(words, x, y, width=3.85, height=2.26):
    slip = boxed_label(words, TEXT, size=34, min_size=28, box=(width, height), pad=0.24)
    slip.box.set_fill(ANATOMY, 1)
    return slip.move_to(point(x, y))


class S00Hook(SpokenScene):
    def construct(self):
        table = folio()
        empty = room()
        voice = ribbon()
        paused = hand()
        cup, block = receptor((4.43, 1.98), 0.81)
        self.add(table, empty, voice, paused)
        self.at("quiet voices")
        self.play(Transform(voice, ribbon(amplitude=0.48, span=1.63)), run_time=1.35)
        self.at("in schizophrenia")
        self.play(Transform(voice, ribbon()), run_time=1.22)
        self.at("come from outside")
        self.play(voice.animate.shift(UP * 0.32), run_time=0.82)
        self.at("nobody is speaking")
        self.play(voice.animate.move_to(point(-1.25, 1.96)), empty.animate.shift(DOWN * 0.28), run_time=1.20)
        self.at("blocking one type")
        self.play(Create(cup), run_time=0.82)
        self.at("receptor for dopamine")
        self.play(FadeIn(block, shift=DOWN * 0.44), run_time=0.92)
        self.at("can help quiet")
        self.play(Transform(voice, ribbon((-1.25, 1.96), 0.30, 1.27)), run_time=1.47)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Psychosis, Dissociation and Personality Disorders"
    LESSON = "Schizophrenia-Spectrum, Dissociative and Personality Disorders"

    def construct(self):
        empty = room((-2.05, -0.65)).scale(0.83)
        voice = ribbon((-2.05, 0.05), 0.30, 1.25)
        paused = hand((2.95, -0.82)).scale(0.86)
        title_text = self.TITLE.replace(" and ", "\nand ")
        title = fit_text(title_text, size=51, min_size=38, max_w=10.24, font=TITLE_FONT).move_to(point(CENTER, 2.04))
        self.add(folio(), empty, voice, paused)
        self.play(FadeIn(title, shift=UP * 0.17), run_time=0.38)
        self.wait(1.25)
        self.play(FadeOut(title, shift=UP * 0.13), run_time=0.37)


class S02ThreeFunctions(SpokenScene):
    def construct(self):
        table = folio()
        empty = room()
        voice = ribbon((-1.25, 1.38), 0.57, 1.87)
        check = eye().set_width(2.62).move_to(point(3.02, 0.65))
        check_label = place_label(label("Reality testing", color=BLUE), check, dirs=(DOWN,), buff=0.38)
        self.add(table, empty, voice)
        self.at("a perception")
        self.play(Transform(voice, ribbon()), run_time=1.55)
        self.at("clear evidence")
        self.play(empty.animate.set_stroke(TEXT, width=3.7), run_time=1.65)
        self.at("psychosis impairs")
        self.play(TransformFromCopy(table[3][0], check), run_time=0.76)
        self.at("reality testing")
        self.play(FadeIn(check_label), run_time=0.54)
        self.at("check perceptions")
        self.play(check.animate.shift(LEFT * 0.29), run_time=1.35)
        self.at("shared reality", lead=-0.60)
        self.play(FadeOut(check_label), run_time=0.23)
        self.play(FadeOut(VGroup(empty, voice, check), target_position=table[3][0], scale=0.18),
                  rate_func=linear, run_time=1.16)

        left, middle, right = (link_tile(x) for x in (-1.66, CENTER, 2.56))
        left_bridge = Line(left.get_right(), middle.get_left(), color=GOLD, stroke_width=11)
        right_bridge = Line(middle.get_right(), right.get_left(), color=GOLD, stroke_width=11)
        links = VGroup(left_bridge, right_bridge, left, middle, right)
        integration = label("Dissociation", color=GOLD)
        self.at("in dissociation")
        self.play(TransformFromCopy(table[3][1], links), run_time=1.07)
        self.play(FadeIn(integration), run_time=0.46)
        self.at("memory identity")
        self.play(links.animate.scale(1.16), run_time=1.15)
        self.at("stop fitting together")
        self.play(FadeOut(right_bridge), right.animate.shift(RIGHT * 0.86 + DOWN * 0.36), run_time=1.33)
        self.play(FadeOut(integration), run_time=0.22)
        self.play(FadeOut(links, target_position=table[3][1]), run_time=0.44)

        places = (-2.27, CENTER, 3.17)
        tiles = [pattern_tile().set_width(1.83).move_to(point(x, 0.18)) for x in places]
        contexts = [label(name, x, -1.20, VIOLET, 31) for name, x in zip(("Work", "Family", "Friends"), places)]
        personality = label("Personality patterns", color=VIOLET)
        self.at("personality disorders")
        self.play(TransformFromCopy(table[3][2], tiles[0]), run_time=0.75)
        self.play(FadeIn(personality), run_time=0.46)
        self.at("rigid patterns")
        self.play(FadeIn(contexts[0]), run_time=0.50)
        self.at("across situations")
        self.play(TransformFromCopy(tiles[0], tiles[1]), FadeIn(contexts[1]), run_time=0.75)
        self.at("and years")
        self.play(TransformFromCopy(tiles[1], tiles[2]), FadeIn(contexts[2]), run_time=0.90)
        self.finish()


class S03SymptomPatterns(SpokenScene):
    def construct(self):
        table = folio()
        empty = room()
        voice = ribbon()
        term = label("Hallucination", 2.72, 0.80, BLUE)
        positive = caption("Positive: added experience", size=34, color=BLUE, y=-2.69)
        negative = caption("Negative: reduced function", size=34, y=-2.69)
        self.add(table, empty, voice)
        self.at("a hallucination")
        self.play(FadeIn(term), run_time=0.52)
        self.at("without an outside stimulus")
        self.play(voice.animate.shift(UP * 0.36), run_time=1.16)
        self.at("hearing that voice")
        self.play(Transform(voice, ribbon((-2.05, 1.24), 0.88, 1.87)), run_time=1.27)
        self.at("a positive symptom")
        self.play(FadeIn(positive), run_time=0.62)
        self.at("adds an experience")
        self.play(voice.animate.shift(RIGHT * 0.38 + UP * 0.19), run_time=1.23)
        self.play(FadeOut(term), FadeOut(VGroup(empty, voice), target_position=table[3][0], scale=0.18),
                  run_time=0.79)

        belief = panel(3.17, 2.0, -1.47, 0.31, "#2D5262", BLUE, stroke=4, radius=0.18)
        seal = eye().set_width(1.31).move_to(belief)
        belief_mark = VGroup(belief, seal).set_z_index(2)
        contrary = panel(3.08, 2.09, 0.38, -0.16, ANATOMY, TEXT, stroke=3, radius=0.14)
        evidence = VGroup(contrary, line((0.54, 0.30), (1.54, 0.30), TEXT, 3),
                          line((0.54, -0.17), (1.33, -0.17), TEXT, 3))
        delusion = label("Delusion", 2.98, 1.28, BLUE)
        self.at("a fixed false belief")
        self.play(FadeIn(belief_mark, shift=RIGHT * 0.46), run_time=0.91)
        self.at("called a delusion")
        self.play(FadeIn(delusion), run_time=0.60)
        self.at("another positive symptom")
        self.play(FadeIn(evidence, shift=LEFT * 1.66), run_time=1.42)
        self.play(FadeOut(delusion), FadeOut(VGroup(belief_mark, evidence), target_position=table[3][0], scale=0.18),
                  run_time=0.63)

        paused, daily = hand(), task_card()
        self.at("negative symptoms")
        self.play(swap(positive, negative, 0.76), FadeIn(paused), run_time=0.76)
        self.at("something usually there")
        self.play(FadeIn(daily, shift=RIGHT * 1.16), run_time=1.17)
        self.at("drive to start")
        self.play(paused.animate.shift(LEFT * 0.26), rate_func=linear, run_time=2.10)
        self.finish()


def street_map(dimmed=False):
    paper_tone = "#27313D" if dimmed else "#3A4653"
    paper = panel(8.45, 4.62, CENTER, MAP_Y, paper_tone, NEUTRAL, stroke=2.8, radius=0.18)
    streets = VGroup(
        *(line((x, -2.42), (x, 1.66), "#8393A3", 3) for x in (-2.83, -1.73, -0.60, 0.95, 2.14, 3.53)),
        *(line((-3.47, y), (4.37, y), "#8393A3", 3) for y in (-1.82, -0.87, 0.10, 1.10)),
        line((-3.48, -2.30), (4.34, 1.55), NEUTRAL, 8),
    )
    return VGroup(paper, streets.set_stroke(opacity=0.62 if dimmed else 1))


def map_pin():
    pin = outline((0, -0.56), [
        ((-0.22, -0.20), (-0.46, 0.10), (-0.46, 0.39)),
        ((-0.46, 1.02), (0.46, 1.03), (0.46, 0.39)),
        ((0.46, 0.10), (0.22, -0.20), (0, -0.56)),
    ], TEXT, 3.1, TEXT)
    hole = Dot(point(0, 0.40), radius=0.145, color=DARK)
    return VGroup(pin, hole).scale(1.24, about_point=ORIGIN).shift(point(*PIN_AT))


def map_eye():
    return eye().set_width(1.60).move_to(point(*MAP_EYE_AT))


def map_scope():
    return scope_tag("Schematic", size=28, color=TEXT).move_to(point(4.87, -2.92))


def map_question():
    card = question_card(QUESTION, **QUESTION_CARD)
    return card.shift(RIGHT * (CENTER + 0.5))


def mapped_question(dimmed=True):
    return VGroup(street_map(dimmed), map_scope(), map_pin(), map_eye(), map_question())


class S04PredictMap(SpokenScene):
    def construct(self):
        self.add(folio())
        daily = task_card()
        paused = hand().shift(LEFT * 0.26)
        previous = caption("Negative: reduced function", size=34, y=-2.69)
        self.add(daily, paused, previous)
        self.at("naming the pattern")
        self.play(FadeOut(previous), FadeOut(daily), FadeOut(paused), run_time=0.43)

        streets, scope, address, check, question = mapped_question(dimmed=False)
        self.at("leaves open")
        self.play(FadeIn(streets, shift=UP * 0.66), run_time=0.85)
        self.at("city living")
        self.play(FadeIn(scope), FadeIn(address, shift=DOWN * 0.52), run_time=0.85)
        self.at("an association")
        self.play(FadeIn(check, shift=LEFT * 1.90), run_time=1.34)
        self.at("the two occur together")
        self.play(Indicate(VGroup(address, check), scale_factor=1.17, color=BLUE),
                  streets[0].animate.set_fill("#4D5B69", 1), run_time=1.16)
        self.at("which experiences")
        self.play(FadeIn(question, shift=UP * 0.23), run_time=1.70)
        self.at("raise the risk", lead=-0.64)
        dimmed = street_map(dimmed=True)
        self.play(Transform(streets, dimmed), rate_func=linear, run_time=0.93)
        self.finish()


class S05PredictPause(NarratedScene):
    def construct(self):
        self.add(folio(), mapped_question())
        self.wait(self.narration_s)


def risk_shapes():
    centers = (-2.08, CENTER, 2.98)
    discs = VGroup(*(
        Ellipse(width=3.08, height=4.23, stroke_color=NEUTRAL, stroke_width=3.5,
                fill_color=ANATOMY, fill_opacity=0.61).move_to(point(x, 0.04))
        for x in centers
    ))
    titles = VGroup(*(
        label(name, x, 0.04, size=36, max_w=2.16)
        for name, x in zip(("Genes", "Brain", "Environment"), (-2.08, CENTER, 3.25))
    ))
    return discs, titles


def dna_marks():
    positions = [
        (-3.5, 0.50), (-3.03, 0.38), (-2.44, 0.56), (-2.04, 0.35),
        (-1.49, 0.55), (-1.11, 0.38), (-0.38, 0.50), (0.30, 0.39),
        (0.76, 0.51), (1.36, 0.36), (1.88, 0.51), (2.52, 0.37),
        (2.95, 0.52), (3.57, 0.38), (4.20, 0.51),
    ]
    strip = panel(8.76, 1.40, CENTER, 0.41, DARK, NEUTRAL, radius=0.16)
    marks = VGroup(*(
        RoundedRectangle(width=0.19, height=0.39 + 0.06 * (i % 3), corner_radius=0.06,
                         stroke_width=0, fill_color=TEXT if i % 4 == 1 else NEUTRAL, fill_opacity=1)
        .rotate((-1) ** i * 0.23).move_to(point(x, y))
        for i, (x, y) in enumerate(positions)
    ))
    return strip, marks


def neuron_cell(flip=False):
    soma = outline((-0.85, 0.12), [
        ((-1.02, 0.71), (-0.47, 1.10), (0.15, 0.72)),
        ((0.50, 0.54), (0.55, 0.26), (0.91, 0.12)),
        ((0.56, -0.07), (0.50, -0.43), (0.15, -0.66)),
        ((-0.53, -1.07), (-1.02, -0.65), (-0.85, 0.12)),
    ], NEUTRAL, 3.5, ANATOMY)
    routes = [
        ((-0.62, 0.59), [((-0.91, 0.80), (-0.88, 1.35), (-1.36, 1.52))]),
        ((-0.72, -0.46), [((-1.11, -0.57), (-1.05, -1.33), (-1.49, -1.52))]),
        ((-0.84, 0.08), [((-1.27, 0.25), (-1.56, 0.45), (-1.97, 0.40))]),
        ((0.87, 0.12), [((1.31, 0.12), (1.49, 0.12), (1.96, 0.12))]),
        ((1.55, 0.12), [((1.70, 0.23), (1.70, 0.57), (1.93, 0.64))]),
        ((1.55, 0.12), [((1.74, -0.08), (1.67, -0.52), (1.91, -0.55))]),
    ]
    branches = VGroup(*(outline(start, parts, NEUTRAL, 3.5) for start, parts in routes))
    nucleus = Ellipse(width=0.42, height=0.51, stroke_color=NEUTRAL, stroke_width=2.4,
                      fill_color=PAPER, fill_opacity=1).move_to(point(-0.23, 0.07))
    cell = VGroup(branches, soma, nucleus)
    if flip:
        cell.flip(axis=UP, about_point=ORIGIN)
    return cell


def synapse(sender_fill=ANATOMY):
    """Shared schematic showing a sending and receiving cell across a gap."""
    sender = neuron_cell().shift(point(-2.04, -0.13))
    sender[1].set_fill(sender_fill, 1)
    return VGroup(sender, neuron_cell(flip=True).shift(point(2.94, -0.13)))


def signal(color=GREEN, count=3):
    sites = [(0.10, 0.13), (0.43, -0.20), (0.03, -0.61), (0.52, 0.52), (0.72, 0.10), (0.82, -0.52)]
    return VGroup(*(Dot(point(*xy), radius=0.133, color=color) for xy in sites[:count]))


def synapse_scope():
    return scope_tag("Schematic", size=28, color=TEXT).move_to(point(4.87, -2.92))


class S06Risk(SpokenScene):
    def construct(self):
        self.add(folio())
        streets, scope, address, check, question = mapped_question()
        self.add(streets, scope, address, check, question)
        city = evidence_slip("City living", -1.79, -0.12)
        trauma = evidence_slip("Childhood trauma", 2.70, -0.12)
        associate = label("Associated with psychosis", size=38)
        self.at("an address alone", lead=0)
        self.play(FadeOut(VGroup(scope, check, question)), FadeOut(address, target_position=city),
                  ReplacementTransform(streets, city.box), run_time=1.38)
        self.play(FadeIn(city.label), run_time=0.51)
        self.at("childhood trauma")
        self.play(FadeIn(trauma, shift=LEFT * 0.92), run_time=0.93)
        self.at("associated with psychosis")
        self.play(FadeIn(associate), run_time=0.64)
        self.at("psychosis dissociation")
        self.play(FadeOut(associate), FadeOut(city.label), FadeOut(trauma.label), run_time=0.48)
        self.play(city.box.animate.stretch(0.11, dim=1), trauma.box.animate.stretch(0.11, dim=1), run_time=0.69)
        self.play(city.box.animate.stretch(1 / 0.11, dim=1).set_fill("#596A7B", 1),
                  trauma.box.animate.stretch(1 / 0.11, dim=1).set_fill("#596A7B", 1), run_time=0.72)

        discs, names = risk_shapes()
        self.at("reflect interacting")
        self.play(FadeOut(city.box), FadeOut(trauma.box), run_time=0.29)
        self.play(LaggedStart(*(FadeIn(d, shift=0.32 * (i - 1) * LEFT) for i, d in enumerate(discs)),
                              lag_ratio=0.22), run_time=1.06)
        self.at("genetic brain", lead=0)
        self.play(FadeIn(names[0]), run_time=0.55)
        self.at("brain and environmental")
        self.play(FadeIn(names[1]), run_time=0.51)
        self.at("environmental risks")
        self.play(FadeIn(names[2]), run_time=0.68)

        strip, marks = dna_marks()
        gene = label("DNA differences", color=TEXT)
        self.at("in schizophrenia")
        self.play(*(FadeOut(name) for name in names), run_time=0.37)
        self.play(FadeOut(discs[1]), FadeOut(discs[2]), ReplacementTransform(discs[0], strip), run_time=1.00)
        self.at("many dna differences")
        self.play(FadeIn(gene), run_time=0.43)
        self.play(LaggedStart(*(GrowFromCenter(m) for m in marks), lag_ratio=0.115), run_time=2.01)

        cells, tag = synapse(), synapse_scope()
        self.at("some implicated genes")
        folded = panel(8.76, 0.26, CENTER, 0.41, DARK)
        self.play(FadeOut(VGroup(gene, marks)), ReplacementTransform(strip, folded), run_time=0.85)
        self.play(FadeOut(folded), FadeIn(cells, shift=UP * 0.24), run_time=1.06)
        self.at("neurons signal")
        self.play(FadeIn(tag), run_time=0.32)
        dots = signal(TEXT)
        self.play(LaggedStart(*(FadeIn(d, shift=RIGHT * 0.9) for d in dots), lag_ratio=0.26),
                  cells[0][1].animate.set_fill("#76889B", 1), run_time=1.68)
        self.finish()


def brain_profile(at=BRAIN_AT, scale=BRAIN_SCALE, depleted=False):
    """Fixed lateral outline. The green target lies inside the neutral anatomy."""
    cerebellum = outline((1.24, -0.82), [
        ((1.93, -0.72), (2.31, -0.99), (2.15, -1.42)),
        ((2.05, -1.82), (1.26, -1.84), (0.92, -1.53)),
        ((0.70, -1.26), (0.83, -1.02), (1.24, -0.82)),
    ], NEUTRAL, 3.5, "#394654")
    stem = outline((0.48, -0.69), [
        ((0.83, -0.62), (1.03, -0.85), (1.00, -1.29)),
        ((0.95, -1.62), (0.80, -1.81), (0.77, -2.02)),
        ((0.60, -2.08), (0.36, -2.02), (0.24, -1.89)),
        ((0.40, -1.48), (0.30, -1.16), (0.48, -0.69)),
    ], NEUTRAL, 3.5, ANATOMY)
    hemisphere = outline((-2.73, 0.42), [
        ((-2.81, 1.10), (-2.48, 1.60), (-1.83, 1.78)),
        ((-1.28, 2.04), (-0.67, 1.96), (-0.18, 1.95)),
        ((0.26, 2.08), (1.09, 1.96), (1.43, 1.66)),
        ((2.05, 1.62), (2.53, 1.15), (2.55, 0.68)),
        ((2.83, 0.39), (2.76, -0.35), (2.26, -0.55)),
        ((2.01, -0.84), (1.56, -0.91), (1.19, -0.82)),
        ((0.81, -1.06), (0.41, -0.91), (0.10, -0.80)),
        ((-0.27, -0.81), (-0.57, -0.97), (-1.07, -0.82)),
        ((-1.45, -0.80), (-1.60, -0.58), (-1.85, -0.56)),
        ((-2.42, -0.60), (-2.86, -0.22), (-2.73, 0.42)),
    ], TEXT, 4, ANATOMY)
    folds = VGroup(*(
        outline(start, curves, "#9CACBD", 2.4) for start, curves in [
            ((-2.32, 0.78), [((-1.95, 1.36), (-1.11, 1.49), (-0.63, 1.23))]),
            ((-0.15, 1.54), [((0.45, 1.62), (0.97, 1.45), (1.29, 1.08))]),
            ((0.16, 0.99), [((0.76, 1.07), (1.12, 0.66), (1.52, 0.82)),
                           ((1.79, 0.95), (2.05, 0.92), (2.19, 0.61))]),
            ((-2.19, 0.29), [((-2.01, 0.51), (-1.78, 0.63), (-1.60, 0.63))]),
            ((-1.99, -0.19), [((-1.64, -0.32), (-1.36, -0.26), (-1.16, -0.46))]),
            ((0.89, 0.25), [((1.31, 0.42), (1.78, 0.08), (2.12, 0.20))]),
            ((0.93, -0.33), [((1.38, -0.58), (1.79, -0.40), (1.99, -0.21))]),
            ((1.02, -1.24), [((1.35, -1.05), (1.81, -1.15), (2.01, -1.30))]),
            ((1.13, -1.52), [((1.38, -1.36), (1.75, -1.45), (1.95, -1.52))]),
        ]
    ))
    anatomy = VGroup(stem, cerebellum, hemisphere, folds)
    target = Ellipse(width=1.23, height=0.76, color=GREEN, fill_color="#5C8450", fill_opacity=1, stroke_width=3.8)
    if depleted:
        target.set_fill(DEPLETED_STRIATUM_FILL).set_stroke(DEPLETED_STRIATUM_RIM)
    target.rotate(-0.22).move_to(point(*STRIATUM))
    return VGroup(anatomy, target).scale(scale, about_point=ORIGIN).shift(point(*at))


def brain_point(local, at=BRAIN_AT, scale=BRAIN_SCALE):
    return point(*at) + scale * point(*local)


def pathway(at=BRAIN_AT, scale=BRAIN_SCALE, depleted=False):
    """Original projection and a broken outline at its focal midbrain source."""
    source = brain_point(MIDBRAIN, at, scale)
    target = brain_point(STRIATUM, at, scale)
    route = VMobject(stroke_color=GREEN, stroke_width=3.8, stroke_opacity=0.40 if depleted else 1)
    route.start_new_path(source)
    route.add_cubic_bezier_curve_to(
        brain_point((0.51, -0.17), at, scale), brain_point((-0.02, -0.36), at, scale), target
    )
    site = Circle(radius=0.45 * scale, stroke_color=GREEN, stroke_width=3.4, fill_color=DARK, fill_opacity=1)
    site.move_to(source)
    if depleted:
        marker = DashedVMobject(site, num_dashes=8, dashed_ratio=0.48)
    else:
        site.set_fill("#709865", 1)
        marker = VGroup(site, *(
            Dot(source + point(x, y) * scale, radius=0.084 * scale, color=TEXT)
            for x, y in ((-0.11, 0), (0.06, 0.14), (0.12, -0.10))
        ))
    return route, marker


def striatal_inset(sender_fill=ANATOMY):
    plate = panel(8.84, 4.31, CENTER, -0.02, DARK, GREEN, stroke=3.1, radius=0.19)
    return plate, synapse(sender_fill), signal(), label("Some striatal regions", color=GREEN), synapse_scope()


class S07Striatum(SpokenScene):
    def construct(self):
        cells, tag, dots = synapse("#76889B"), synapse_scope(), signal(TEXT)
        self.add(folio(), cells, tag, dots)
        self.at("dopamine is one part")
        self.play(Transform(dots, signal()), cells[0][1].animate.set_fill("#678657", 1), run_time=1.10)
        self.at("signaling picture")
        self.play(dots.animate.shift(RIGHT * 0.49), cells[1][1].animate.set_fill("#6E8E67", 1), run_time=0.87)
        brain = brain_profile()
        brain[1].set_fill("#3D5B40", 1)
        self.play(FadeOut(VGroup(cells, dots), scale=0.8), FadeIn(brain), run_time=0.97)

        label_x = -0.85
        name = label("Striatum", label_x, -1.60, GREEN, max_w=2.21)
        motion = label("Movement", label_x, -2.20, size=31, max_w=2.38)
        learning = label("Learning", label_x, -2.76, size=31, max_w=2.38)
        leader = Line(brain[1].get_bottom() + UP * 0.04, name.get_top() + UP * 0.13,
                      color=GREEN, stroke_width=3)
        self.at("the striatum is")
        self.play(Create(leader), FadeIn(name), run_time=0.63)
        self.at("a deep brain region")
        self.play(brain[1].animate.set_fill(GREEN, 1).set_stroke(GREEN, 5.0), run_time=1.20)
        self.at("movement and learning")
        self.play(FadeIn(motion), run_time=0.55)
        self.play(FadeIn(learning), run_time=0.57)

        plate, inset_cells, small_signal, inset_label, _ = striatal_inset()
        self.at("brain scans found")
        self.play(FadeOut(VGroup(motion, learning, name, leader)),
                  brain[0][2].animate.set_fill("#2B3B4B", 1), run_time=1.18)
        self.at("in some parts")
        self.play(ReplacementTransform(brain[1], plate), FadeOut(brain[0]), run_time=1.35)
        self.play(FadeIn(inset_cells), run_time=0.77)
        self.at("in schizophrenia")
        self.play(FadeIn(inset_label), run_time=0.63)
        self.at("sending neurons there")
        self.play(LaggedStart(*(FadeIn(d, shift=RIGHT * 0.78) for d in small_signal), lag_ratio=0.3),
                  inset_cells[0][1].animate.set_fill("#52774D", 1), run_time=1.13)
        self.at("released more dopamine")
        more = signal(count=6)
        self.play(LaggedStart(*(FadeIn(d, shift=RIGHT * 0.89) for d in more[3:]), lag_ratio=0.34),
                  inset_cells[0][1].animate.set_fill("#8DAE70", 1), run_time=1.51)
        self.finish()


def occupancy_x(percent):
    return OCCUPANCY_LEFT + (OCCUPANCY_RIGHT - OCCUPANCY_LEFT) * percent / 100


def occupancy_scale():
    y = -0.70
    bar = panel(OCCUPANCY_RIGHT - OCCUPANCY_LEFT, 0.42, occupancy_x(50), y, DARK, NEUTRAL,
                stroke=2.8, radius=0.07)
    ticks = VGroup(*(line((occupancy_x(p), y - 0.21), (occupancy_x(p), y - 0.37), NEUTRAL, 2.4)
                     for p in (0, 25, 50, 75, 100)))
    numbers = VGroup(*(label(f"{p}%", occupancy_x(p), -1.40, size=28) for p in (0, 25, 50, 75, 100)))
    title = label("D₂ receptor occupancy", occupancy_x(50), -2.17, GREEN, 34)
    return bar, ticks, numbers, title


def threshold(percent, tone):
    x = occupancy_x(percent)
    post = line((x, -0.87), (x, -0.20), tone, 4)
    number = label(f"{percent}%", x, 0.12, tone, 32)
    width = OCCUPANCY_RIGHT - x
    tail = Rectangle(width=width - 0.08, height=0.20, stroke_width=0, fill_color=tone, fill_opacity=0.87)
    tail.move_to(point(x + width / 2 - 0.02, -0.70))
    return post, number, tail


def quiet_voice(at):
    return ribbon(at, amplitude=0.26, span=1.14)


class S08Occupancy(SpokenScene):
    def construct(self):
        plate, cells, _, region_name, tag = striatal_inset("#8DAE70")
        dots = signal(count=6)
        self.add(folio(), plate, cells, dots, region_name, tag)
        bar, ticks, scale, axis_title = occupancy_scale()
        cup, drug = receptor((CENTER, 1.02), 1.15)
        study = label("Scans during haloperidol treatment", size=38)
        formula = label("Blocked ÷ total × 100", y=2.70, size=40)
        self.play(FadeOut(VGroup(cells, dots, region_name)), ReplacementTransform(plate, bar), run_time=1.23)
        self.play(Create(ticks), FadeIn(scale), Create(cup), run_time=0.91)
        self.at("scans during haloperidol")
        self.play(FadeIn(study), run_time=0.80)
        self.at("measured striatal occupancy")
        self.play(FadeIn(axis_title), run_time=0.78)
        self.at("to find occupancy")
        self.play(FadeOut(study), run_time=0.55)
        self.at("divide blocked")
        self.play(FadeIn(formula), FadeIn(drug, shift=LEFT * 0.62), run_time=1.20)
        self.at("receptors by the total")
        self.play(drug.animate.shift(DOWN * 0.27 + LEFT * 0.14), run_time=1.27)
        self.at("express it as a percent")
        self.play(Indicate(axis_title, color=GREEN, scale_factor=1.035), run_time=1.06)
        self.play(FadeOut(VGroup(formula, cup, drug)), run_time=0.64)

        first_post, first_number, first_tail = threshold(65, BLUE)
        second_post, second_number, second_tail = threshold(78, TEXT)
        voice = ribbon((3.49, 1.32), amplitude=0.60, span=1.43)
        relief = label("Relief more likely", 3.07, 2.63, BLUE, 35, max_w=4.34)
        self.at("above 65%")
        self.play(Create(first_post), FadeIn(first_number), run_time=0.68)
        self.play(GrowFromEdge(first_tail, LEFT), run_time=0.76)
        self.at("positive symptom relief")
        self.play(FadeIn(voice), run_time=0.45)
        self.play(Transform(voice, quiet_voice((3.49, 1.32))), FadeIn(relief), run_time=1.10)
        stiff = hand((4.25, 1.03)).scale(0.61)
        tight = hand((4.25, 1.03), flex=0.42).scale(0.61)
        stiffness = label("Stiffness more likely", 3.18, 2.63, TEXT, 35, max_w=4.66)
        self.at("above 78%", lead=0.62)
        self.play(FadeOut(VGroup(voice, relief)), run_time=0.36)
        self.play(FadeOut(first_tail), Create(second_post), FadeIn(second_number), run_time=0.58)
        self.play(GrowFromEdge(second_tail, LEFT), run_time=0.66)
        self.at("stiffness and tremor")
        self.play(FadeIn(stiff), run_time=0.36)
        self.play(Transform(stiff, tight), FadeIn(stiffness), run_time=0.69)

        def tremor(mob, alpha):
            offset = 0.051 * np.sin(9 * TAU * alpha) * np.sin(PI * alpha)
            mob.move_to(tight.get_center() + RIGHT * offset)

        self.play(UpdateFromAlphaFunc(stiff, tremor), run_time=1.14)
        self.finish()


def outcomes():
    folio_inset = panel(8.84, 4.31, CENTER, -0.02, DARK, GREEN, stroke=3.1, radius=0.19)
    return (
        folio_inset,
        quiet_voice((-1.85, 0.29)).scale(1.13),
        hand((2.58, 0.07), flex=0.42).scale(0.82),
        label("Some striatal regions", color=GREEN),
    )


class S09ParkinsonsPathway(SpokenScene):
    def construct(self):
        plate, voice, stiff, region_name = outcomes()
        self.add(folio(), plate, voice, stiff, region_name, synapse_scope())
        self.at("blocking dopamine receptors")
        self.play(plate.animate.set_stroke(width=5.3), run_time=1.32)
        self.at("both relief and stiffness")
        self.play(Transform(voice, quiet_voice((-1.85, 0.29)).scale(0.93)),
                  Transform(stiff, hand((2.58, 0.07), flex=0.51).scale(0.82)), run_time=1.38)

        brain = brain_profile()
        route, source = pathway()
        parkinsons = label("Parkinson’s disease", -2.93, -1.64, size=34, max_w=4.24)
        normal = label("Normal pathway", -2.93, -1.64, size=34, max_w=4.24)
        source_name = label("Midbrain dopamine\nneurons", -2.93, -2.50, GREEN, 30, max_w=4.00)
        loss_name = label("Loss of midbrain\ndopamine neurons", -2.93, -1.94, size=34, max_w=4.24)
        self.at("dopamine also matters")
        self.play(FadeOut(VGroup(plate, voice, stiff, region_name)), run_time=0.60)
        self.play(FadeIn(brain), run_time=1.10)
        self.at("parkinson's disease")
        self.play(FadeIn(parkinsons), run_time=0.58)
        self.play(GrowFromCenter(source), Create(route), run_time=1.52)
        self.at("there movement symptoms", lead=0.55)
        self.play(FadeIn(source_name), run_time=0.65)

        faded_route, gap = pathway(depleted=True)
        target = brain[1]
        self.at("movement symptoms that respond")
        self.play(FadeOut(source), FadeIn(gap), route.animate.set_stroke(opacity=0.70),
                  target.animate.set_fill(DEPLETED_STRIATUM_FILL).set_stroke(DEPLETED_STRIATUM_RIM), run_time=0.78)
        self.at("loss of midbrain")
        self.play(FadeOut(VGroup(parkinsons, source_name)), Transform(route, faded_route), run_time=0.37)
        self.play(FadeIn(loss_name), run_time=0.51)

        self.at("those neurons normally", lead=0.35)
        self.play(FadeOut(gap), FadeOut(loss_name), run_time=0.27)
        self.play(FadeIn(source), FadeIn(VGroup(normal, source_name)),
                  route.animate.set_stroke(opacity=1), run_time=0.46)
        self.at("normally send", lead=0.25)
        signal_path = route.get_subcurve(0.27, 1)
        dots = [Dot(signal_path.get_start(), radius=0.133, color=GREEN) for _ in range(3)]
        self.play(LaggedStart(*(Succession(
            FadeIn(dot, run_time=0.12),
            MoveAlongPath(dot, signal_path, run_time=0.95, rate_func=linear),
            FadeOut(dot, run_time=0.14),
        ) for dot in dots), lag_ratio=0.30, run_time=1.85))
        self.at("the striatum")
        self.play(target.animate.set_fill(GREEN).set_stroke(GREEN), run_time=0.49)
        self.finish()


def stem_cluster():
    return VGroup(*(
        Circle(radius=r, color=GREEN, stroke_width=2.6, fill_color="#527851", fill_opacity=1).move_to(point(x, y))
        for x, y, r in ((-4.40, -0.64, 0.28), (-3.88, -0.82, 0.31), (-4.37, -1.20, 0.29))
    ))


def graft_cluster():
    return VGroup(*(
        Ellipse(width=0.42, height=0.64, color=GREEN, stroke_width=2.6, fill_color="#527851", fill_opacity=1)
        .rotate(angle).move_to(point(x, y))
        for x, y, angle in ((-4.39, -0.55, -0.50), (-3.87, -0.82, 0.36), (-4.38, -1.22, 0.69))
    ))


def tracer_points():
    x, y, _ = brain_point(STRIATUM)
    return VGroup(*(
        Dot(point(x + a, y + b), radius=0.060, color=TEXT)
        for a, b in ((-0.43, 0.08), (-0.28, 0.23), (-0.24, -0.05), (-0.05, 0.07),
                     (-0.03, -0.25), (0.16, 0.22), (0.23, 0.01), (0.39, -0.12), (0.49, 0.08))
    ))


class S10GraftEvidence(SpokenScene):
    def construct(self):
        brain = brain_profile(depleted=True)
        route, gap = pathway(depleted=True)
        tag = synapse_scope()
        self.add(folio(), brain, tag, route, gap)
        tray = panel(2.00, 1.81, -4.15, -0.85, DARK, NEUTRAL, radius=0.17)
        stems = stem_cluster()
        stem_name = label("Stem cells", -4.15, -2.10, GREEN, 30, max_w=2.19)
        graft_name = T("Immature\ndopamine cells", 28, GREEN, line_spacing=0.72, weight=SEMIBOLD)
        graft_name.move_to(point(-3.86, -2.37))
        self.at("early studies tested")
        self.play(FadeIn(tray), FadeIn(stems), FadeIn(stem_name), run_time=0.71)
        self.at("tested replacement")
        self.play(Transform(stems, graft_cluster()), swap(stem_name, graft_name, 1.22), run_time=1.22)
        self.at("by placing immature")
        self.play(stems.animate.scale(0.62).move_to(brain_point(STRIATUM)),
                  FadeOut(VGroup(tray, graft_name)), run_time=1.60)
        self.at("in the striatum")
        self.play(brain[1].animate(rate_func=there_and_back).set_stroke(width=6), run_time=1.02)

        read = brain_profile()
        read[0][2].set_fill("#283746", 1).set_stroke("#AAB7C5", 3.5)
        read[0][3].set_stroke("#677B8C", 2.2)
        read[1].set_fill("#3C6551", 1)
        tracer = tracer_points()
        uptake = label("Higher tracer uptake", -2.81, -1.92, TEXT, 31, max_w=4.16)
        self.at("the striatum took")
        self.play(FadeOut(VGroup(route, gap, stems)), ReplacementTransform(brain, read), run_time=0.91)
        self.at("took up more tracer", lead=0)
        self.play(LaggedStart(*(GrowFromCenter(d) for d in tracer), lag_ratio=0.10), run_time=1.10)
        self.play(FadeIn(uptake), run_time=0.58)
        self.at("the scan detects")
        self.play(tracer.animate.scale(1.09), run_time=0.94)

        trials = evidence_slip("Randomized trials needed", CENTER, -0.10, width=7.43, height=3.45)
        self.at("randomized trials")
        self.play(FadeOut(VGroup(read, uptake, tracer, tag)), run_time=0.69)
        self.play(FadeIn(trials, shift=UP * 1.15), run_time=1.40)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        table = folio()
        voice = ribbon((-2.36, 0.36), amplitude=0.79, span=1.72)
        paused = hand((3.12, -0.02))
        daily = task_card((0.59, -0.94)).scale(0.74)
        self.add(table, voice, paused, daily)
        self.at("an added voice")
        self.play(Transform(voice, ribbon((-2.36, 0.36), amplitude=0.99, span=1.79)), run_time=1.23)
        self.at("reduced drive")
        self.play(paused.animate.shift(LEFT * 0.28), run_time=1.30)
        scale = 0.89
        at = (2.96, -0.08)
        brain = brain_profile(at, scale, depleted=True)
        route, gap = pathway(at, scale, depleted=True)
        plate, cells, dots, _, tag = striatal_inset()
        inset = VGroup(plate, cells, dots).scale(0.59).move_to(point(-2.51, -0.07))
        picture = VGroup(brain, route, gap)
        signaling = label("Signaling change", -2.51, 1.91, GREEN, 33)
        loss = label("Cell loss", 2.64, 2.24, GREEN, 33)
        self.at("a change in signaling", lead=0.52)
        self.play(FadeOut(voice), run_time=0.26)
        self.play(FadeOut(VGroup(paused, daily)), FadeIn(inset, shift=RIGHT * 0.48), run_time=0.87)
        self.play(FadeIn(signaling), run_time=0.38)
        self.at("a loss of cells")
        self.play(FadeIn(picture, shift=LEFT * 0.36), FadeIn(tag), run_time=0.93)
        self.play(FadeIn(loss), run_time=0.38)
        self.at("let what changed")
        self.play(cells[0][1].animate.set_fill(GREEN, 1),
                  cells[0][0].animate.set_stroke(GREEN, width=5.2),
                  gap.animate.set_stroke(width=7.5), run_time=1.25)
        self.finish()


class S12End(EndCard):
    LINE = "Start with the function affected, then weigh the evidence."
