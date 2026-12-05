"""Chapter 2 of How Memories Are Built and Rebuilt, timed to the supplied audio.

Memory Workshop colours: BLUE sensory signals, GOLD attention and retrieval
cues, TEAL working space, PURPLE long-term storage, GREEN prior knowledge and
accurate links, RED misleading details, errors and the video-camera myth.
"""

from bp_parts import *
from bp_style import EndCard

PURPLE = "#A888E0"
# Interior and active colours shared with Chapter 1's Memory Workshop.
TRAY_FILL = "#163B42"
TRAY_ACTIVE = "#226477"
WEB_FILL = "#342A4D"
WEB_ACTIVE = "#564477"
CAMERA_FILL = "#47252E"
LESSON = "How Memories Are Built and Rebuilt"
TITLE = "Rebuilt, Not Replayed"
HOOK = "Same crash, different memories?"
PREDICTION = "Changed answer, changed memory?"
CHOICES = ("yes", "unsure from answer alone")
SURVEY = (63.0, 47.6)


def point(x, y):
    return np.array([x, y, 0.0])


def heading(text, color=TEXT, size=40):
    return T(text, size, color).move_to(point(0, 3.14))


def schematic():
    return scope_tag(size=28, color=TEXT)


def surface(width, height, center, color=TEAL, ink=0.23, stroke=3):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.22, stroke_color=color,
        stroke_width=stroke, fill_color=color, fill_opacity=ink,
    ).move_to(center)


def workbench():
    """The same open TEAL tray under each reconstruction and recall example."""
    tray = surface(12.0, 4.65, point(0, -0.18)).set_fill(TRAY_FILL, opacity=1)
    rim = VMobject(color=TEAL, stroke_width=2.7, stroke_opacity=0.75).set_points_as_corners([
        point(-5.60, -2.10), point(-5.35, -2.28), point(5.35, -2.28), point(5.60, -2.10),
    ])
    return VGroup(tray, rim)


def car(color):
    body = RoundedRectangle(
        width=0.95, height=0.33, corner_radius=0.095,
        stroke_width=0, fill_color=color, fill_opacity=1,
    )
    roof = Polygon(
        point(-0.33, 0.13), point(-0.14, 0.35), point(0.22, 0.35), point(0.37, 0.13),
        stroke_width=0, fill_color=color, fill_opacity=1,
    )
    wheels = [Dot(point(x, -0.18), radius=0.10, color=BG) for x in (-0.27, 0.27)]
    return VGroup(body, roof, *wheels)


def traffic(center, width, variant="event"):
    """One schematic clip, or one reconstruction of its two car fragments."""
    is_event = variant == "event"
    color = BLUE if is_event else PURPLE
    card = surface(3.60, 2.30, ORIGIN, color, ink=0.24)
    road = VGroup(
        Line(point(-1.53, -0.69), point(1.53, -0.69), stroke_width=3, color=color),
        DashedLine(point(-1.53, -0.19), point(1.53, -0.19),
                   stroke_width=2, color=color, dash_length=0.16),
        Line(point(-1.53, 0.66), point(1.53, 0.66), stroke_width=3, color=color),
    ).set_opacity(0.4)
    left = car(color).move_to(point(-0.80, 0.11))
    right = car(color).flip(UP).move_to(point(0.80, 0.12))
    if variant == "second":
        right.rotate(-PI / 7).shift(UP * 0.18)
    impact = Star(n=7, outer_radius=0.28, inner_radius=0.12, color=RED,
                  stroke_width=0, fill_opacity=1).move_to(point(0.03, 0.12))
    picture = VGroup(card, road, left, right, impact).scale(width / 3.60).move_to(center)
    picture.cars = VGroup(left, right)
    picture.impact = impact
    picture.card = card
    picture.road = road
    return picture


def web(center):
    """Chapter 1's hub, five peripheral nodes, and curved threads in a compact view."""
    offsets = [(-1.71, 1.23), (1.67, 1.24), (1.73, -1.42), (-1.51, -1.55), (0.02, -1.77)]
    nodes = VGroup()
    positions = [center + point(x * 0.68, y * 0.29 + 0.10) for x, y in offsets]
    hub = center + DOWN * 0.05
    for i, c in enumerate([*positions, hub]):
        radius = (0.11, 0.13, 0.12, 0.12, 0.085, 0.17)[i]
        shell = Circle(radius=radius, stroke_color=PURPLE, stroke_width=2.4,
                       fill_color=PURPLE if i == 5 else "#665185", fill_opacity=1).move_to(c)
        core = Dot(c, radius=radius * 0.31, color=TEXT if i == 5 else PURPLE)
        nodes.add(VGroup(shell, core))

    links = VGroup(*[
        ArcBetweenPoints(positions[a], positions[b], angle=bend, color="#776398", stroke_width=3.0)
        for a, b, bend in [(0, 1, 0.32), (1, 2, -0.20), (2, 4, -0.16),
                           (4, 3, 0.17), (3, 0, -0.21), (1, 4, -0.12)]
    ])
    layer = surface(3.25, 1.30, center, PURPLE, stroke=2.7).set_fill(WEB_FILL, opacity=1)
    picture = VGroup(layer, links, nodes)
    picture.layer = layer
    return picture


def hook_row():
    return (
        traffic(point(-4.15, 0.88), 3.55),
        traffic(point(0, 0.88), 3.55, "first"),
        traffic(point(4.15, 0.88), 3.55, "second"),
    )


def different_detail(target):
    """Frame the changed car and put its question mark above the recall card."""
    focus = Ellipse(width=target.width + 0.37, height=target.height + 0.25,
                    color=GOLD, stroke_width=5).move_to(target)
    mark = T("?", 49, GOLD).move_to(point(4.96, 2.51))
    return focus, mark


def workshop_flow():
    gate = VGroup(
        surface(0.39, 0.69, point(-3.60, -0.88), GOLD, ink=0.23, stroke=4),
        T("attention", 30, GOLD, weight=MEDIUM).move_to(point(-3.60, -1.67)),
    )
    tray = VGroup(
        surface(2.62, 0.85, point(-0.65, -1.00), TEAL).set_fill(TRAY_FILL, opacity=1),
        T("workspace", 30, TEAL, weight=MEDIUM).move_to(point(-0.65, -1.88)),
    )
    memory = VGroup(
        web(point(3.73, -1.16)),
        T("long-term memory", 30, PURPLE, weight=MEDIUM).move_to(point(3.73, -2.14)),
    )
    return gate, tray, memory


def calendar(center, height=0.67):
    box = surface(1.52, height, center, GOLD, ink=0.17)
    cover = VGroup(*[
        Line(box.get_top() + point(x, 0.055), box.get_top() + point(x, -0.075), color=GOLD, stroke_width=4)
        for x in (-0.40, 0.40)
    ])
    label = T("1 week", 28, GOLD).move_to(center)
    return VGroup(box, cover, label)


def camera(center, width=2.85):
    body = surface(2.0, 1.40, point(-0.25, 0), RED).set_fill(CAMERA_FILL, opacity=1)
    lens = Polygon(point(0.74, 0.28), point(1.43, 0.65), point(1.43, -0.65), point(0.74, -0.28),
                   color=RED, fill_color=CAMERA_FILL, fill_opacity=1, stroke_width=3)
    mark = VGroup(body, lens).set_width(width).move_to(center)
    return mark


def strike(camera_icon):
    c = camera_icon.get_center()
    w, h = camera_icon.width * 0.51, camera_icon.height * 0.70
    return VGroup(*[
        Line(c + point(-w, y), c + point(w, -y), color=RED, stroke_width=8)
        for y in (-h, h)
    ])


def survey_world():
    plot = Plot(
        box=(-5.12, 2.43, -2.17, 2.13), xr=(0, 2), yr=(0, 100),
        yticks=[(0, "0%"), (25, "25%"), (50, "50%"), (75, "75%"), (100, "100%")],
        size=28, color=TEXT,
    )
    bars = []
    labels = []
    for x, value, belief in zip((0.53, 1.50), SURVEY, ("Video camera", "Never changes")):
        edge = plot.pt(x, 0)
        top = plot.pt(x, value)
        height = top[1] - edge[1]
        bars.append(surface(2.38, height, (edge + top) / 2, RED, ink=0.51))
        labels.append(T(f"{belief}: {value:.1f}%", 28, TEXT).next_to(top, UP, buff=0.23))
    return plot, bars, labels, heading("2011 U.S. adult survey"), camera(point(4.43, 0.42))


def fragment(center, color=PURPLE, orientation=1):
    tile = surface(1.22, 0.90, ORIGIN, color, ink=0.30)
    motif = VGroup(
        Line(point(-0.34, -0.17), point(0.15, -0.17), color=color, stroke_width=4),
        Line(point(0.15, -0.17), point(0.35, 0.19), color=color, stroke_width=4),
        Dot(point(-0.10, 0.18), radius=0.08, color=color),
    ).flip(UP if orientation > 0 else RIGHT)
    return VGroup(tile, motif).move_to(center)


def pieces(center):
    offsets = [(-1.20, 0.50), (0.00, -0.36), (1.20, 0.50)]
    return VGroup(*[fragment(center + point(x, y), orientation=(-1) ** i)
                    for i, (x, y) in enumerate(offsets)])


def rebuild_parts(ready=False):
    parts = (
        pieces(point(-3.58, -0.45)),
        fragment(point(-0.15, 0.13), GREEN, -1),
        fragment(point(2.76, 0.13), GOLD),
    )
    if ready:
        purple, _, gold = parts
        purple[0].shift(RIGHT * 0.18)
        purple[2].shift(LEFT * 0.18)
        gold[0].set_fill(GOLD, opacity=0.64)
    return parts


def source_labels():
    return (
        T("stored pieces", 30, PURPLE).move_to(point(-3.58, -1.66)),
        T("prior knowledge", 30, GREEN).move_to(point(-0.15, -1.66)),
        T("cue", 30, GOLD).move_to(point(2.76, -1.66)),
    )


def report(center, color=PURPLE, detail=False):
    body = surface(2.80, 1.66, ORIGIN, color, ink=0.23)
    tail = Polygon(point(-0.78, -0.84), point(-0.28, -0.84), point(-0.78, -1.12),
                   color=color, fill_color=color, fill_opacity=0.38, stroke_width=2.5)
    marks = VGroup(*[
        Line(point(-0.96, y), point(x, y), color=color, stroke_width=6)
        for y, x in [(0.43, 0.76), (0.03, 0.93), (-0.37, 0.46)]
    ])
    picture = VGroup(body, tail, marks).shift(center)
    mark = RoundedRectangle(width=1.36, height=0.25, corner_radius=0.08,
                            stroke_width=0, fill_color=RED, fill_opacity=1)
    mark.move_to(center + point(0.25, -0.37))
    picture.add(mark).scale(1.20, about_point=center)
    if not detail:
        picture.remove(mark)
    picture.detail, picture.body, picture.marks = mark, body, marks
    return picture


def misleading_tag():
    return boxed_label("misleading detail", RED, size=30, pad=0.15,
                       fill_opacity=0.12).move_to(point(3.74, -1.76))


def recall_example(detail=True):
    return workbench(), pieces(point(-3.45, -0.33)), report(point(4.10, 0.36), detail=detail)


def predict_picture():
    outer = workbench()
    memory = web(point(-4.15, -0.26))
    question = T("?", 66, PURPLE).move_to(point(-4.15, 1.22))
    bubble = report(point(4.10, 0.36), detail=True)
    return outer, memory, question, bubble, misleading_tag()


def predict_card():
    q = question_card(PREDICTION, y=3.10, color=GOLD, size=40)
    q.question.set_x(0)
    rows = VGroup()
    for text, y, height in [(CHOICES[0], 0.40, 0.74), (CHOICES[1].replace(" answer", "\nanswer"), -0.75, 1.20)]:
        backing = surface(3.55, height, point(-0.31, y), TEXT, ink=0.22, stroke=0)
        ring = Circle(radius=0.13, color=TEXT, stroke_width=3).move_to(point(-1.66, y))
        label = T(text, 30, TEXT).next_to(ring, RIGHT, buff=0.20)
        rows.add(VGroup(backing, ring, label))
    return q, rows


def qualitative_dial(tracker, center, color):
    gauge = dial(tracker, center=center, radius=1.54, color=color, fmt="{:.0f}")
    gauge.remove(gauge[3])  # the narration gives direction, without a speed or percentage
    return gauge


def skater(color):
    torso = Line(point(-0.20, 0.25), point(0.14, 0.83), color=color, stroke_width=13)
    head = Dot(point(0.30, 1.04), radius=0.21, color=color)
    arms = VMobject(color=color, stroke_width=8).set_points_as_corners([
        point(0.04, 0.68), point(0.47, 0.45), point(0.75, 0.57),
    ])
    legs = VGroup(*[
        VMobject(color=color, stroke_width=9).set_points_as_corners([point(-0.20, 0.28), knee, foot])
        for knee, foot in [(point(-0.61, -0.03), point(-0.80, -0.52)),
                           (point(0.23, -0.08), point(0.09, -0.53))]
    ])
    blades = VGroup(*[Line(point(x - 0.15, -0.58), point(x + 0.26, -0.58),
                           color=TEXT, stroke_width=4) for x in (-0.80, 0.09)])
    return VGroup(torso, head, arms, legs, blades)


def hockey():
    center = point(-3.38, 0.10)
    rink = surface(4.55, 3.18, center, BLUE, ink=0.20)
    stripe = Line(center + DOWN * 1.33, center + UP * 1.33, color=BLUE, stroke_width=2, stroke_opacity=0.48)
    left = skater(BLUE).move_to(center + LEFT * 1.16)
    right = skater(TEXT).flip(UP).move_to(center + RIGHT * 1.15)
    collision = Star(n=6, outer_radius=0.29, inner_radius=0.12, color=RED,
                     fill_opacity=1, stroke_width=0).move_to(center + UP * 0.40)
    return rink, stripe, left, right, collision


class S00LinkAndHook(SpokenScene):
    def construct(self):
        clip, first, second = hook_row()
        question = heading(HOOK, GOLD)
        gate, tray, memory = workshop_flow()
        self.add(clip, first, second, question, gate, tray, memory, schematic())

        self.at("attention filters")
        signal = VGroup(*[
            Dot(point(-4.16 + x, -0.37 - y), radius=0.094, color=BLUE)
            for x, y in [(-0.30, 0.0), (0.05, 0.0), (0.38, 0.0)]
        ])
        self.play(FadeIn(signal), clip.card.animate.set_fill(BLUE, opacity=0.45), run_time=0.47)
        self.play(signal.animate.move_to(point(-3.98, -0.88)), run_time=0.80)
        accepted = signal[2]
        self.play(signal[0].animate.set_opacity(0.14), signal[1].animate.set_opacity(0.14),
                  accepted.animate.set_color(GOLD), Indicate(gate[0], color=GOLD), run_time=0.72)
        self.at("small workspace")
        self.play(accepted.animate.move_to(point(-0.65, -1.00)).set_color(BLUE),
                  tray[0].animate.set_fill(TRAY_ACTIVE), run_time=1.42)
        self.at("build lasting memories")
        self.play(accepted.animate.move_to(point(2.48, -1.30)).set_color(PURPLE),
                  tray[0].animate.set_fill(TRAY_FILL),
                  memory[0].layer.animate.set_fill(WEB_ACTIVE), run_time=1.65)
        self.remove(signal)

        self.at("two people can watch")
        self.play(FadeOut(first), FadeOut(second), clip.card.animate.set_fill(BLUE, opacity=0.24), run_time=0.44)
        self.at("four second crash")
        self.play(clip.cars[0].animate.shift(RIGHT * 0.24),
                  clip.cars[1].animate.shift(LEFT * 0.24),
                  Indicate(clip.impact, color=RED, scale_factor=1.24), run_time=1.12)
        self.at("recall different details")
        self.play(FadeIn(first, shift=UP * 0.26),
                  memory[0].layer.animate.set_fill(WEB_FILL), run_time=1.05)
        self.at("week later")
        week = calendar(point(0.04, 2.48), height=0.58)
        self.play(FadeIn(week, shift=UP * 0.07), FadeIn(second, shift=UP * 0.44), run_time=1.20)
        self.at("saved a video recording")
        focus, mark = different_detail(second.cars[1])
        self.play(FadeOut(week), Create(focus),
                  second.card.animate.set_fill(PURPLE, opacity=0.47), run_time=0.94)
        self.at("how could that happen")
        self.play(FadeIn(mark), second.card.animate.set_fill(PURPLE, opacity=0.24), run_time=0.84)
        self.finish()


class S01Title(TitleCard):
    LESSON = LESSON
    TITLE = TITLE

    def construct(self):
        clip, first, second = hook_row()
        gate, tray, memory = workshop_flow()
        clip.cars[0].shift(RIGHT * 0.24)
        clip.cars[1].shift(LEFT * 0.24)
        self.add(clip, first, second, gate, tray, memory, *different_detail(second.cars[1]), schematic())
        title = T(self.TITLE, 53, TEXT, font=TITLE_FONT).move_to(point(0, 3.21))
        self.play(FadeIn(title), run_time=0.32)
        self.wait(self.narration_s - self.elapsed())


class S02VideoMyth(SpokenScene):
    def construct(self):
        _, first, second = hook_row()
        plot, bars, labels, survey, recorder = survey_world()
        self.add(first, second)
        study_camera = recorder.copy().scale(1.64).move_to(point(3.48, 0.55))
        self.at("many people picture")
        self.play(FadeOut(first), FadeOut(second), GrowFromCenter(study_camera), run_time=1.55)
        self.at("records events accurately")
        recorded = traffic(point(-2.85, 0.45), 5.70)
        self.play(FadeIn(recorded, shift=RIGHT * 0.68), run_time=1.66)

        self.at("a survey published")
        self.play(FadeOut(recorded), ReplacementTransform(study_camera, recorder), run_time=0.63)
        self.play(Create(plot.axes), FadeIn(plot.ticks, plot.tick_labels), run_time=0.64)
        self.at("2011 found")
        self.play(FadeIn(survey), run_time=0.20)
        self.at("63 percent", lead=1.1)
        self.play(GrowFromEdge(bars[0], DOWN), run_time=1.0)
        self.play(FadeIn(labels[0]), run_time=0.20)
        self.at("almost half")
        self.play(GrowFromEdge(bars[1], DOWN), run_time=1.75)
        self.play(FadeIn(labels[1]), run_time=0.55)
        self.at("stay permanent")
        self.play(bars[1].animate.set_fill(RED, opacity=0.87), run_time=1.64)
        self.finish()


class S03Reconstruction(SpokenScene):
    def construct(self):
        plot, bars, labels, survey, recorder = survey_world()
        board = workbench()
        bars[1].set_fill(RED, opacity=0.87)
        self.add(plot, *bars, *labels, survey, recorder)
        self.at("vivid memories")
        self.play(FadeOut(plot, *bars, *labels, survey), run_time=1.05)
        self.at("video camera belief")
        self.play(recorder.animate.scale(1.60).move_to(point(0, 0.36)), run_time=1.74)
        self.at("yet decades")
        cross = strike(recorder)
        self.play(Create(cross), run_time=0.58)
        forbidden = VGroup(recorder, cross)
        self.play(forbidden.animate.scale(0.35).move_to(point(-4.62, 2.91)), run_time=0.62)
        self.play(GrowFromCenter(board), FadeIn(schematic()), run_time=0.95)
        self.at("remembering rebuilds")
        tiles = pieces(point(-3.95, -0.26))
        self.play(LaggedStart(*[FadeIn(tile, shift=RIGHT * 0.48) for tile in tiles], lag_ratio=0.25),
                  run_time=1.15)
        rebuilt = traffic(point(2.21, -0.14), 4.62, "first")
        self.play(FadeIn(rebuilt.card, rebuilt.road), run_time=0.68)
        self.at("that rebuilding is called")
        self.play(
            ReplacementTransform(tiles[0], rebuilt.cars[0]),
            ReplacementTransform(tiles[1], rebuilt.cars[1]),
            ReplacementTransform(tiles[2], rebuilt.impact),
            run_time=1.35,
        )
        self.at("reconstruction")
        label = heading("reconstruction", TEAL)
        self.play(FadeIn(label), run_time=0.53)
        self.at("never replays")
        self.play(FadeOut(forbidden), rebuilt.card.animate.set_fill(PURPLE, opacity=0.49), run_time=1.40)
        self.finish()


class S04PriorKnowledge(SpokenScene):
    def construct(self):
        board = workbench()
        old = traffic(point(2.21, -0.14), 4.62, "first")
        old.card.set_fill(PURPLE, opacity=0.49)
        self.add(board, old, schematic())
        self.at("familiar links")
        stack = VGroup(*[
            boxed_label(word, PURPLE, size=30, box=(1.72, 0.68)).move_to(point(-4.6, 0.17))
            for word in ("fork", "plate", "napkin", "bowl", "cup", "knife")
        ])
        slots = [point(x, y) for y in (0.75, -0.54) for x in (-4.47, -2.54, -0.61)]
        # Bring the first card out of the stack, then deal the others one at a time.
        self.play(FadeOut(old), FadeIn(stack[0]), run_time=0.60)
        self.play(stack[0].animate.move_to(slots[0]), run_time=0.48)
        self.play(LaggedStart(*[
            FadeIn(card.move_to(slot), shift=DOWN * 0.27) for card, slot in zip(stack[1:], slots[1:])
        ], lag_ratio=0.35), run_time=2.20)
        self.at("spoon can come")
        spoon_center = point(4.00, 0.55)
        spoon_label = T("spoon?", 32, TEXT).move_to(spoon_center)
        spoon_box = DashedVMobject(surface(2.90, 1.23, spoon_center, GREEN, ink=0), num_dashes=24)
        spoon_back = surface(2.90, 1.23, spoon_center, GREEN, ink=0.38, stroke=0)
        spoon = VGroup(spoon_back, spoon_box, spoon_label)
        self.play(FadeIn(spoon, shift=UP * 0.52), run_time=1.38)
        self.at("one try cannot prove")
        self.play(spoon.animate.shift(LEFT * 1.18), run_time=1.03)
        self.at("fits a table setting")
        setting = T("table settings", 30, GREEN).move_to(point(2.82, -0.94))
        green_links = VGroup(*[
            Line(point(2.82, -0.18), point(x, -0.53), color=GREEN, stroke_width=3)
            for x in (1.94, 2.82, 3.70)
        ])
        self.play(Create(green_links), run_time=0.65)
        self.play(FadeIn(setting), run_time=0.65)

        self.at("when you remember")
        purple, green, gold = rebuild_parts()
        stored, prior, cue = source_labels()
        self.play(FadeOut(stack, spoon, green_links, setting), run_time=0.54)
        self.play(FadeIn(purple, shift=RIGHT * 0.40), run_time=0.64)
        self.at("stored pieces together")
        self.play(FadeIn(stored),
                  purple[0].animate.shift(RIGHT * 0.18), purple[2].animate.shift(LEFT * 0.18),
                  run_time=0.63)
        self.at("with what you know")
        self.play(FadeIn(green, shift=LEFT * 0.36), FadeIn(prior), run_time=0.95)
        self.at("hints around you")
        gold[0].set_fill(GOLD, opacity=0.64)
        self.play(FadeIn(gold, shift=LEFT * 1.60), run_time=1.35)
        self.at("called cues")
        self.play(FadeIn(cue), run_time=0.55)
        self.finish()


class S05PostEventCues(SpokenScene):
    def construct(self):
        board = workbench()
        purple, green, gold = rebuild_parts(ready=True)
        labels = source_labels()
        self.add(board, purple, green, gold, *labels, schematic())
        self.at("words heard after")
        clip = traffic(point(-2.64, 0.24), 4.55)
        self.play(FadeOut(purple, green, gold, *labels), run_time=0.57)
        self.play(FadeIn(clip), run_time=0.80)
        spoken = fragment(point(2.62, -0.12), GOLD).scale(1.67)
        spoken[0].set_fill(GOLD, opacity=0.57)
        self.at("enter the rebuild")
        self.play(FadeIn(spoken, shift=LEFT * 1.55), run_time=1.48)
        self.at("in 1974")
        study = heading("Loftus and Palmer, 1974", size=38)
        self.play(FadeOut(spoken), FadeIn(study), clip.card.animate.set_fill(BLUE, opacity=0.43), run_time=0.91)
        self.at("palmer showed")
        self.play(clip.cars[0].animate.shift(RIGHT * 0.35),
                  clip.cars[1].animate.shift(LEFT * 0.35), run_time=1.45)
        self.at("seven brief accident clips")
        self.play(Indicate(clip.impact, color=RED, scale_factor=1.33), run_time=1.14)
        self.at("changing one verb")
        self.play(FadeOut(clip), run_time=0.38)
        milder = boxed_label("milder verb", GOLD, 30).move_to(point(-2.92, -1.57))
        stronger = boxed_label("stronger verb", RED, 30).move_to(point(2.92, -1.57))
        self.play(FadeIn(milder, shift=LEFT * 0.63), run_time=0.62)
        self.at("speed question")
        low = ValueTracker(0.08)
        high = ValueTracker(0.43)
        gauge1 = qualitative_dial(low, point(-2.92, -0.51), GOLD)
        gauge2 = qualitative_dial(high, point(2.92, -0.51), RED)
        name = T("average speed guess", 34, TEXT).move_to(point(0, 1.68))
        self.play(FadeIn(gauge1, name), run_time=0.35)
        self.play(low.animate.set_value(0.43), run_time=1.20)
        self.at("stronger verbs")
        self.play(FadeIn(stronger, shift=LEFT * 0.62), run_time=0.54)
        self.at("higher average estimates", lead=1.00)
        self.play(FadeIn(gauge2), run_time=0.35)
        self.play(high.animate.set_value(0.81), run_time=0.75)
        self.finish()


class S06MisinformationEffect(SpokenScene):
    def construct(self):
        board, held, bubble = recall_example(detail=False)
        scene = traffic(point(-3.22, 0.14), 4.55)
        self.add(board, scene, schematic())
        self.at("later wording shift recall")
        self.play(ReplacementTransform(scene, held), run_time=1.61)
        self.at("second experiment asked")
        week = calendar(point(0, 2.91))
        self.play(FadeIn(week, shift=UP * 0.12), FadeIn(bubble.body, bubble[1], shift=UP * 0.27),
                  run_time=1.22)
        self.at("a week later")
        self.play(LaggedStart(*[Create(mark) for mark in bubble.marks], lag_ratio=0.24), run_time=1.22)
        self.at("misleading detail can")
        red = misleading_tag()
        self.play(FadeIn(red, shift=LEFT * 0.38), run_time=1.02)
        self.at("part of the event")
        new_detail = fragment(point(-1.02, -0.66), RED).scale(1.29)
        new_detail[0].set_fill(RED, opacity=0.68)
        self.play(FadeIn(new_detail, shift=LEFT * 1.32), run_time=1.20)
        self.at("change a later report")
        self.play(ReplacementTransform(new_detail, bubble.detail), run_time=1.72)
        self.at("confirm this pattern")
        self.play(FadeOut(week), bubble.body.animate.set_fill(PURPLE, opacity=0.48), run_time=1.05)
        self.at("misinformation effect")
        self.play(FadeIn(heading("misinformation effect", RED)),
                  bubble.body.animate.set_fill(PURPLE, opacity=0.23), run_time=0.82)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        board, memory, unknown, bubble, red = predict_picture()
        _, held, _ = recall_example()
        self.add(board, held, bubble, red, schematic())
        self.at("now test that idea")
        self.play(FadeOut(red, bubble), run_time=0.62)
        q, options = predict_card()
        self.at("whole group watches")
        event = traffic(point(-3.95, -0.20), 3.61)
        self.play(ReplacementTransform(held, event), FadeIn(q), run_time=1.24)
        self.play(ReplacementTransform(event, memory), run_time=1.11)
        self.at("hears a misleading detail")
        bubble.remove(bubble.detail)
        self.play(FadeIn(red, shift=LEFT * 0.38), FadeIn(bubble, shift=UP * 0.27), run_time=1.20)
        self.at("someone's answer changes")
        self.play(FadeIn(bubble.detail), bubble.body.animate.set_fill(PURPLE, opacity=0.53), run_time=1.22)
        self.at("can that answer alone")
        self.play(bubble.body.animate.set_fill(PURPLE, opacity=0.23),
                  memory.layer.animate.set_fill(WEB_ACTIVE), run_time=1.12)
        self.at("stored memory changed")
        self.play(FadeIn(unknown), memory.layer.animate.set_fill(WEB_FILL), run_time=0.62)
        self.play(FadeIn(options[0]), run_time=0.69)
        self.play(FadeIn(options[1], shift=LEFT * 0.87), run_time=1.02, rate_func=linear)
        self.finish()


class S08PredictPause(PredictPause):
    """Hold the exact question frame for the supplied silent clip."""
    def construct(self):
        self.add(*predict_picture(), *predict_card(), schematic())
        self.wait(self.narration_s)


class S09RevealAndLimits(SpokenScene):
    def construct(self):
        board, memory, unknown, bubble, red = predict_picture()
        q, options = predict_card()
        self.add(board, memory, unknown, bubble, red, q, options, schematic())
        self.at("the report alone")
        self.play(options[1][0].animate.set_fill(GOLD, opacity=0.52),
                  options[1][1].animate.set_stroke(GOLD, width=4).set_fill(GOLD, opacity=0.85),
                  options[1][2].animate.set_color(TEXT), run_time=0.64)
        self.at("many people still answer")
        self.play(FadeOut(memory, unknown, bubble, q, options), run_time=0.62)
        accurate = report(point(-2.66, 0.33), color=GREEN)
        self.play(FadeIn(accurate, shift=UP * 0.25), run_time=0.82)
        a_label = T("accurate answer", 33, GREEN).move_to(point(-2.66, -1.45))
        self.play(FadeIn(a_label), run_time=0.66)
        self.at("without leading words")
        self.play(FadeOut(red), run_time=0.68)
        self.at("recall mistakes still happen")
        mistake = report(point(2.66, 0.33), color=RED)
        self.play(FadeIn(mistake, shift=UP * 0.25), run_time=1.05)
        m_label = T("mistake", 33, RED).move_to(point(2.66, -1.45))
        self.play(FadeIn(m_label), run_time=0.58)

        self.at("scientists still debate")
        debate = heading("still debated", GOLD)
        sockets = VGroup(*[
            surface(3.20, 2.47, point(x, 0.10), PURPLE, ink=0.13)
            for x in (-3.96, 0, 3.96)
        ])
        self.play(FadeOut(a_label, m_label), run_time=0.31)
        self.play(ReplacementTransform(accurate, sockets[0]), FadeIn(sockets[1]),
                  ReplacementTransform(mistake, sockets[2]), FadeIn(debate), run_time=1.50)
        for socket, (phrase, x, title) in zip(sockets, [
            ("might change storage", -3.96, "storage changed?"),
            ("make the original", 0, "harder to reach?"),
            ("change only the report", 3.96, "report changed?"),
        ]):
            self.at(phrase)
            mark = T("?", 62, TEXT).move_to(point(x, 0.51))
            label = T(title, 30, TEXT).move_to(point(x, -1.65))
            self.play(FadeIn(mark, scale=0.68), socket.animate.set_fill(PURPLE, opacity=0.38), run_time=0.56)
            self.play(FadeIn(label), run_time=0.48)
        self.finish()


class S10ContextMatters(SpokenScene):
    def construct(self):
        board = workbench()
        crash = traffic(point(-3.38, 0.10), 4.55)
        self.add(board, crash, schematic())
        self.at("wording shifts")
        self.play(Indicate(crash.impact, color=RED, scale_factor=1.28), run_time=1.32)
        self.at("depend on context")
        rink, stripe, left, right, collision = hockey()
        self.play(ReplacementTransform(crash.card, rink),
                  ReplacementTransform(crash.road, stripe),
                  ReplacementTransform(crash.cars[0], left),
                  ReplacementTransform(crash.cars[1], right),
                  FadeOut(crash.impact), run_time=1.65)
        self.at("2017 hockey collision")
        study = heading("2017 hockey study")
        self.play(FadeIn(study), run_time=0.60)
        self.play(left.animate.shift(RIGHT * 0.30), right.animate.shift(LEFT * 0.30), run_time=1.78)
        self.play(GrowFromCenter(collision), run_time=0.57)

        for phrase, text, x, color in [
            ("as contact", "contact", 0.08, GOLD),
            ("bump", "bump", 2.04, GOLD),
            ("or smash", "smash", 4.00, RED),
        ]:
            self.at(phrase)
            token = boxed_label(text, color, 30, box=(1.74, 0.78)).move_to(point(x, 0.50))
            self.play(FadeIn(token, shift=DOWN * 0.68), run_time=0.55)

        self.at("no clear differences")
        grouping = Line(point(-0.72, -0.13), point(4.77, -0.13), color=GOLD, stroke_width=3)
        result = T("no reliable difference", 33, GOLD).move_to(point(2.04, 1.54))
        self.play(Create(grouping), FadeIn(result), run_time=0.83)
        for phrase, title, y in [
            ("skating speed", "skating speed", -0.54),
            ("player intentions", "player intentions", -1.10),
            ("how the hit turned out", "outcome of the hit", -1.66),
        ]:
            self.at(phrase)
            self.play(FadeIn(T(title, 30, TEXT).move_to(point(2.04, y))), run_time=0.63)
        self.finish()


def blank_data():
    """Empty outlines with no scale, so the film leaves the lesson's result open."""
    group = VGroup()
    for x in (1.80, 3.40, 5.00):
        center = point(x, -0.62)
        box = DashedVMobject(surface(1.21, 1.95, center, GOLD, ink=0, stroke=5), num_dashes=18)
        mark = T("?", 70, GOLD).move_to(center)
        group.add(VGroup(box, mark))
    return group


class S11ReturnAndHandoff(SpokenScene):
    def construct(self):
        board = workbench()
        camera_icon = camera(point(0, 0.12), 4.20)
        cross = strike(camera_icon)
        self.add(board, camera_icon, schematic())
        self.at("never replays")
        self.play(Create(cross), run_time=0.92)
        obsolete = VGroup(camera_icon, cross)
        self.play(obsolete.animate.scale(0.40).move_to(point(-4.62, 2.91)), run_time=1.14)

        purple, green, gold = rebuild_parts()
        self.at("reassembles stored fragments")
        self.play(FadeIn(purple, shift=RIGHT * 0.45), FadeOut(obsolete), run_time=1.03)
        self.at("using prior knowledge")
        self.play(FadeIn(green, shift=LEFT * 0.52), run_time=1.03)
        self.at("and later cues")
        self.play(FadeIn(gold, shift=LEFT * 0.72), run_time=0.70)
        rebuilt = traffic(point(-3.08, -0.18), 4.92, "first")
        self.play(ReplacementTransform(purple[0], rebuilt.cars[0]),
                  ReplacementTransform(purple[1], rebuilt.cars[1]),
                  ReplacementTransform(VGroup(purple[2], green, gold), rebuilt.impact),
                  FadeIn(rebuilt.card, rebuilt.road), run_time=1.28)
        self.bring_to_front(rebuilt.cars, rebuilt.impact)

        self.at("broken glass counts")
        unknown = blank_data()
        self.play(LaggedStart(*[Create(item[0].set_z_index(2)) for item in unknown], lag_ratio=0.26), run_time=1.46)
        data_label = T("broken-glass data", 34, GOLD).move_to(point(3.40, 1.12)).set_z_index(2)
        self.play(FadeIn(data_label), run_time=0.65)
        self.at("compare what the groups")
        data_display = surface(4.75, 3.40, point(3.40, -0.18), PURPLE, ink=0, stroke=0).set_z_index(1)
        self.add(data_display)
        self.play(data_display.animate.set_fill(PURPLE, opacity=0.34),
                  LaggedStart(*[FadeIn(item[1].set_z_index(2), scale=0.72) for item in unknown], lag_ratio=0.26),
                  run_time=1.54)
        self.at("plan a fair memory test")
        self.play(FadeIn(heading("A fair memory test", size=38)), run_time=0.7)
        self.finish()


class S12End(EndCard):
    LINE = "Remembering rebuilds events from stored pieces and cues, not video replay."
