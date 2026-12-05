"""How a Memory Gets Built, drawn as a schematic memory workshop."""

from bp_parts import *

# Colour map (shared with the reference film where the concepts allow).
# BLUE: sensory signals and ungrouped items. GOLD: attention and retrieval cues.
# TEAL: working memory. PURPLE: long-term storage and familiar patterns.
# GREEN: meaningful chunks and accurate links. RED: distractions and unchecked errors.
PURPLE = "#A888E0"
UNVERIFIED = "#EBD9AA"
TRAY_FILL = "#163B42"
TRAY_ACTIVE = "#226477"
TRAY_REST = "#16282D"
WEB_FILL = "#342A4D"
WEB_ACTIVE = "#564477"
WEB_REST = "#272036"
CHOICE_READY = "#555D71"
DIGITS = "583162947"
TITLE = "How a Memory Gets Built"
LESSON = "How Memories Are Built and Rebuilt"
PREDICTION = "Unchecked own words: always helpful?"
RECALL_ROUTES = (0, 1, 2)


def point(x, y):
    return np.array([x, y, 0.0])


def panel(width, height, color, fill, center, radius=0.26):
    return RoundedRectangle(
        width=width, height=height, corner_radius=radius, stroke_color=color,
        stroke_width=2.7, fill_color=fill, fill_opacity=1,
    ).move_to(center)


def text_at(text, x, y, color=TEXT, size=30):
    return T(text, size, color, weight=MEDIUM).move_to(point(x, y))


def schematic():
    return scope_tag(size=28, color=TEXT)


def tray():
    body = panel(5.76, 3.72, TEAL, TRAY_FILL, point(-3.18, -0.68), 0.34)
    left, right = body.get_left()[0], body.get_right()[0]
    lip = VMobject().set_points_as_corners([
        point(left + 0.26, -2.10), point(left + 0.52, -2.25),
        point(right - 0.52, -2.25), point(right - 0.26, -2.10),
    ]).set_stroke(TEAL, 2.2, opacity=0.7)
    return VGroup(body, lip)


def tray_label():
    return text_at("working memory", -3.18, 1.55, TEAL, 32)


def storage_label(text="long-term memory"):
    return text_at(text, 3.18, 2.15, PURPLE, 32)


def token(digit, position):
    box = panel(0.53, 0.60, BLUE, "#184761", position, 0.11).set_z_index(3)
    label = M(digit, 28, TEXT).move_to(box).set_z_index(4)
    return VGroup(box, label)


def locker_code():
    positions = [
        (-5.24, 0.34), (-3.86, 0.53), (-2.59, 0.33), (-1.28, 0.52),
        (-4.75, -0.55), (-3.30, -0.45), (-1.91, -0.45),
        (-4.15, -1.48), (-2.65, -1.39),
    ]
    return VGroup(*(token(digit, point(*p)) for digit, p in zip(DIGITS, positions)))


def encoded_tokens():
    return VGroup(*(token(d, point(x, y)) for d, x, y in zip(
        DIGITS, (-5.05, -3.88, -2.66, -1.34), (-0.71, -0.58, -0.76, -0.57),
    )))


def memory_node(center, radius, bright=False):
    shade = PURPLE if bright else "#665185"
    rim = Circle(radius=radius, color=PURPLE, stroke_width=2.4, fill_color=shade, fill_opacity=1)
    core = Circle(radius=radius * 0.31, stroke_width=0, fill_color=TEXT if bright else PURPLE, fill_opacity=1)
    return VGroup(rim, core).move_to(center)


def thread(start, end, color, bend=0, width=5, margin=0.32):
    delta = end - start
    direction = delta / np.linalg.norm(delta)
    normal = point(-direction[1], direction[0])
    first, last = start + margin * direction, end - margin * direction
    reach = (last - first) * 0.33
    return CubicBezier(first, first + reach + normal * bend, last - reach + normal * bend, last,
                       color=color, stroke_width=width)


class MemoryWeb(VGroup):
    """The same hub and stored nodes in the workshop and in the prediction close-up."""

    def __init__(self, close=False, bright=False):
        super().__init__()
        center = point(0.82, 0.03) if close else point(3.18, 0.03)
        spread = 1.35 if close else 1.0
        self.hub_at = center + point(0, -0.17)
        self.sites = [
            center + point(-1.71 * spread, 1.23), center + point(1.67 * spread, 1.24),
            center + point(1.73 * spread, -1.42), center + point(-1.51 * spread, -1.55),
            center + point(0.02, -1.77),
        ]
        self.panel = panel(7.64 if close else 5.66, 5.26, PURPLE, WEB_FILL, center, 0.36)
        self.mesh = VGroup(*(thread(self.sites[a], self.sites[b], "#776398", bend, 3.8, 0.23)
                              for a, b, bend in ((0, 1, -0.23), (1, 2, 0.30), (2, 4, 0.24),
                                                 (4, 3, -0.24), (3, 0, -0.31), (1, 4, 0.22))))
        self.nodes = VGroup(*(memory_node(p, r) for p, r in zip(self.sites, (0.31, 0.36, 0.33, 0.34, 0.24))))
        self.hub = memory_node(self.hub_at, 0.53 if close else 0.46, bright)
        self.add(self.panel, self.mesh, self.nodes, self.hub)

    def route(self, index, color=GREEN, width=6):
        bend = (0.29, 0.10, -0.29, -0.11, 0.13)[index]
        return thread(self.sites[index], self.hub_at, color, bend, width, 0.39)


def ribbon(start, end, color=BLUE, width=5, rise=0.12):
    gap = end - start
    lift = UP * rise
    return CubicBezier(start, start + gap / 3 + lift, start + gap * 2 / 3 + lift, end,
                       color=color, stroke_width=width)


def signal_pulse(color=BLUE, faint=False, radius=0.28):
    glow = Circle(radius=radius, stroke_width=0, fill_color=color, fill_opacity=0.38 if faint else 0.78)
    core = Dot(radius=radius * 0.43, color=color if faint else TEXT)
    return VGroup(glow, core)


def send(path, color=BLUE, run_time=1.6, faint=False, radius=0.31):
    bead = signal_pulse(color, faint, radius).move_to(path.get_start())
    return Succession(FadeIn(bead, run_time=0.14),
                      MoveAlongPath(bead, path, run_time=run_time, rate_func=linear),
                      FadeOut(bead, run_time=0.2))


def light_node(scene, node, duration=1.15):
    halo = Circle(radius=node.width / 2 + 0.39, color=PURPLE, stroke_width=10,
                  fill_color=PURPLE, fill_opacity=0.58).move_to(node).set_z_index(1)
    node.set_z_index(2)
    scene.play(FadeIn(halo, scale=0.60, run_time=duration * 0.43))
    scene.play(FadeOut(halo, scale=1.16, run_time=duration * 0.57))


def spill(scene, tiles, duration=2.1):
    falling = []
    for tile in sorted(tiles, key=lambda tile: tile.get_y()):
        box, digit = tile
        falling.append(Succession(
            FadeOut(digit, run_time=0.26),
            box.animate(run_time=0.76).shift(point(0.24, -2.77 - box.get_y())).set_opacity(0),
        ))
    scene.play(LaggedStart(*falling, lag_ratio=0.22), run_time=duration)
    scene.remove(*tiles)


def eye_icon():
    p = point(-5.28, 0.40)
    a, b = p + LEFT * 0.46, p + RIGHT * 0.46
    return VGroup(ArcBetweenPoints(a, b, angle=-1.35, color=BLUE, stroke_width=4.5),
                  ArcBetweenPoints(a, b, angle=1.35, color=BLUE, stroke_width=4.5),
                  Dot(p, radius=0.145, color=BLUE))


def ear_icon():
    p = point(-5.26, -1.10)
    outer = VMobject(color=BLUE, stroke_width=4.5).set_points_smoothly([
        p + point(-0.37, 0.05), p + point(-0.26, 0.38), p + point(0.17, 0.44),
        p + point(0.35, 0.19), p + point(0.23, -0.06), p + point(0.06, -0.25),
        p + point(-0.08, -0.40), p + point(-0.27, -0.29),
    ])
    inner = Arc(radius=0.17, start_angle=-0.2, angle=2.9, color=BLUE, stroke_width=4).move_arc_center_to(p + UP * 0.12)
    return VGroup(outer, inner)


def attention_gate(center):
    ring = RoundedRectangle(width=0.61, height=1.03, corner_radius=0.22,
                            stroke_color=GOLD, stroke_width=5, fill_color=GOLD, fill_opacity=0.23)
    return ring.move_to(center)


def calendar(center):
    box = panel(1.22, 1.25, PURPLE, "#49385F", center, 0.15)
    head = Line(box.get_left() + point(0.07, 0.26), box.get_right() + point(-0.07, 0.26),
                color=PURPLE, stroke_width=3)
    rings = VGroup(*(Line(center + point(x, 0.54), center + point(x, 0.81),
                          color=PURPLE, stroke_width=5) for x in (-0.26, 0.26)))
    page = Dot(center + point(-0.24, -0.17), radius=0.18, color=PURPLE)
    return VGroup(box, head, rings, page)


def clock(center):
    rim = Circle(radius=0.64, stroke_width=4, color=TEAL, fill_color=TRAY_FILL,
                 fill_opacity=1).move_to(center)
    ticks = VGroup(*(Line(center + 0.50 * d, center + 0.57 * d, color=TEAL, stroke_width=3)
                     for d in (UP, DOWN, LEFT, RIGHT)))
    hand = Line(center, center + UP * 0.38, color=TEXT, stroke_width=4)
    return VGroup(rim, ticks, hand)


CHUNK_ROWS = (
    (DIGITS[:2], -3.57, 0.52, (-5.17, -1.49)),
    (DIGITS[2:6], -3.23, -0.56, (-5.31, -4.0, -2.47, -1.05)),
    (DIGITS[6:], -3.13, -1.63, (-5.17, -3.59, -1.12)),
)


def chunks():
    # The original digits keep their order as they move into three different-sized groups.
    units = VGroup()
    for content, x, y, _ in CHUNK_ROWS:
        spacing = 0.66
        first = x - (len(content) - 1) * spacing / 2
        digits = VGroup(*(token(d, point(first + i * spacing, y)) for i, d in enumerate(content)))
        shell = panel(len(content) * spacing + 0.13, 0.88, GREEN, "#254B38", point(x, y), 0.19)
        shell.set_z_index(2)
        units.add(VGroup(shell, digits))
    return units


def prediction_card():
    card = question_card(PREDICTION, y=3.15, color=TEXT, size=37, max_w=11.0)
    card.question.set_x(0)
    marks = VGroup()
    for phrase, y in (("yes", 0.52), ("not always", -0.49)):
        empty = Circle(radius=0.18, color=TEXT, stroke_width=3.0).move_to(point(-6.04, y))
        label = place_label(T(phrase, 34, TEXT), empty, dirs=(RIGHT,), buff=0.25)
        tile = panel(3.48, 0.80, GREY, CHOICE_READY, point(-4.93, y), 0.18)
        marks.add(VGroup(tile, empty, label))
    return card, marks


def prediction_web(linked=True):
    web = MemoryWeb(close=True, bright=True)
    links = VGroup(*(web.route(i, UNVERIFIED, width=12) for i in RECALL_ROUTES))
    if linked:
        web.add(links)
    return web, links


def crooked_link(web):
    start = web.sites[0] + point(0.31, -0.19)
    end = web.hub_at + point(-0.47, 0.29)
    return VMobject(color=RED, stroke_width=21).set_points_as_corners([
        start, point(-0.57, 0.98), point(-0.86, 0.36), point(-0.08, 0.74), end,
    ])


def notebook():
    c = point(-4.72, -0.43)
    cover = panel(2.04, 2.42, TEXT, "#222B3A", c, 0.15)
    binding = Line(c + point(-0.73, -1.09), c + point(-0.73, 1.09), color=GREY, stroke_width=3)
    lines = VGroup(*(Line(c + point(-0.47, y), c + point(0.75, y), color=GREY, stroke_width=3)
                     for y in (0.77, -0.54, -0.81)))
    example = ribbon(c + point(-0.42, -0.25), c + point(0.67, 0.44), TEXT, 5, 0.06)
    return VGroup(cover, binding, lines, example)


def camera_icon():
    c = point(3.0, -0.22)
    box = panel(1.32, 0.93, RED, "#47252E", c, 0.15)
    lens = Polygon(c + point(0.66, 0.17), c + point(1.13, 0.36), c + point(1.13, -0.36),
                   c + point(0.66, -0.17), color=RED, stroke_width=3, fill_color="#47252E", fill_opacity=1)
    return VGroup(box, lens)


class S00Hook(SpokenScene):
    def construct(self):
        work = tray()
        web = MemoryWeb(bright=True)
        digits = locker_code()
        question = question_card("Why does one last?", y=3.19, color=TEXT, size=41)
        question.question.set_x(0)
        code_label = text_at("new locker code", -3.18, 1.58, BLUE, 32)
        song = storage_label("old song chorus")
        work[0].set_fill(TRAY_ACTIVE)
        self.add(work, web, digits, question, code_label, song, schematic())

        self.at("you can forget")
        self.play(LaggedStart(*(d.animate.shift(point(0.08 * (-1) ** i, -0.34))
                                for i, d in enumerate(digits)), lag_ratio=0.14), run_time=1.9)
        self.at("locker code in")
        spill(self, digits, duration=1.86)
        self.play(work[0].animate.set_fill(TRAY_REST), run_time=0.86)

        self.at("yet you still know")
        chorus_ring = Circle(radius=0.81, color=PURPLE, stroke_width=7,
                             fill_color="#6D5493", fill_opacity=1).move_to(web.hub).set_z_index(1)
        web.hub.set_z_index(2)
        self.play(FadeIn(chorus_ring, scale=0.52), web.panel.animate.set_fill(WEB_ACTIVE), run_time=1.55)
        self.at("have not heard")
        self.play(chorus_ring.animate.scale(1.18).set_fill("#795BA4"), run_time=1.35)

        self.at("why does one")
        contrast = text_at("?", -0.13, 1.99, GOLD, 70)
        self.play(Write(contrast), web.panel.animate.set_fill(WEB_FILL), run_time=1.15)
        self.at("while another lasts")
        self.play(chorus_ring.animate.scale(1 / 1.18).set_fill("#8B6DBB"), run_time=1.72)
        self.finish()


class S01Title(TitleCard):
    TITLE = TITLE
    LESSON = LESSON

    def construct(self):
        work, web = tray(), MemoryWeb(bright=True)
        title = T(self.TITLE, 53, TEXT, font=TITLE_FONT).move_to(point(0, 3.21))
        lesson = caption(self.LESSON, size=28, color=TEXT, y=-3.16).set_x(-2.85)
        route = ribbon(point(-5.61, 0.20), point(-1.58, 0.20), BLUE, 2.4)
        self.add(work, web, title, lesson, schematic())
        self.play(send(route, run_time=1.66))


class S02SignalsEncoding(SpokenScene):
    def construct(self):
        work, web = tray(), MemoryWeb(bright=True)
        eye, ear = eye_icon(), ear_icon()
        top = ribbon(point(-4.66, 0.40), point(-0.92, 0.36), BLUE, 15)
        bottom = ribbon(point(-4.66, -1.06), point(-0.92, -1.02), BLUE, 15, -0.10)
        signal_label = text_at("sensory signals", -3.18, 1.57, BLUE, 32)
        web.panel.set_fill(WEB_REST)
        self.add(work, web, schematic())

        self.at("sensory receptors")
        self.play(Create(eye), work[0].animate.set_fill(TRAY_ACTIVE), run_time=1.0)
        self.at("eyes and ears")
        self.play(Create(ear), run_time=0.85)
        self.at("detect light and sound")
        incoming_light = ribbon(point(-6.40, 0.40), point(-5.81, 0.40))
        incoming_sound = ribbon(point(-6.40, -1.08), point(-5.78, -1.08), rise=-0.14)
        halos = VGroup(*(Circle(radius=0.64, stroke_width=0, fill_color=BLUE, fill_opacity=0.38)
                         .move_to(icon) for icon in (eye, ear)))
        eye.set_z_index(2)
        ear.set_z_index(2)
        self.play(LaggedStart(send(incoming_light, run_time=0.70, radius=0.38),
                              send(incoming_sound, run_time=0.88, radius=0.38), lag_ratio=0.45),
                  LaggedStart(*(FadeIn(h, scale=0.60) for h in halos), lag_ratio=0.35),
                  work[0].animate.set_fill("#1B4759"))
        self.at("send nerve signals")
        self.play(LaggedStart(Create(top), Create(bottom), lag_ratio=0.35),
                  FadeOut(halos), run_time=1.0)
        self.play(FadeIn(signal_label), LaggedStart(send(top, run_time=1.3), send(bottom, run_time=1.25),
                                                   lag_ratio=0.24))
        self.at("Attention guides")
        gate = attention_gate(point(-2.54, 0.46))
        attention = text_at("attention", -3.18, 1.57, GOLD, 32)
        self.play(GrowFromCenter(gate), swap(signal_label, attention, run_time=0.85))
        self.play(send(top, color=BLUE, run_time=2.28, radius=0.47),
                  top.animate.set_stroke(width=28), work[0].animate.set_fill(TRAY_FILL))
        self.at("unattended ones")
        weak = text_at("weak traces", -3.18, -2.97, BLUE, 30)
        self.play(bottom.animate.set_stroke(width=2.5, opacity=0.38), run_time=0.52)
        self.play(FadeIn(weak), send(bottom, run_time=1.85, faint=True, radius=0.41))
        self.at("Turning signals into")
        encoded = encoded_tokens()
        self.play(FadeOut(VGroup(eye, ear, top, bottom, weak, gate, attention)), run_time=0.47)
        pulses = VGroup(*(signal_pulse().move_to(tile) for tile in encoded))
        self.play(LaggedStart(*(GrowFromCenter(p) for p in pulses), lag_ratio=0.18),
                  work[0].animate.set_fill(TRAY_ACTIVE), run_time=0.62)
        self.play(LaggedStart(*(ReplacementTransform(p, tile) for p, tile in zip(pulses, encoded)),
                              lag_ratio=0.22), run_time=0.94)
        self.at("called encoding")
        self.play(FadeIn(text_at("encoding", -3.18, 1.57, BLUE, 32)),
                  work[0].animate.set_fill(TRAY_FILL), run_time=0.65)
        self.finish()


class S03WorkingMemory(SpokenScene):
    def construct(self):
        work, web, digits = tray(), MemoryWeb(bright=True), encoded_tokens()
        label = tray_label()
        web.panel.set_fill(WEB_REST)
        self.add(work, web, digits, schematic())

        self.at("working memory is")
        self.play(FadeIn(label), work[0].animate.set_fill(TRAY_ACTIVE), run_time=1.04)
        self.at("holds information briefly")
        self.play(LaggedStart(*(d.animate.shift(UP * (0.35 + (i % 2) * 0.09))
                                for i, d in enumerate(digits)), lag_ratio=0.23),
                  work[0].animate.set_fill(TRAY_FILL), run_time=2.5)
        self.at("in tests without grouping")
        span = VMobject(color=TEAL, stroke_width=4.0).set_points_as_corners([
            point(-5.54, 0.19), point(-5.54, 0.59), point(-0.88, 0.59), point(-0.88, 0.19),
        ])
        area = RoundedRectangle(width=4.85, height=1.27, corner_radius=0.27, stroke_width=0,
                                fill_color=TRAY_ACTIVE, fill_opacity=1).move_to(point(-3.19, -0.32))
        self.play(Create(span), FadeIn(area, scale=0.52), run_time=2.0)
        self.at("roughly three to five")
        quantity = text_at("roughly 3 to 5 items", -3.18, -1.51, TEXT, 31)
        self.play(FadeIn(quantity), run_time=0.65)
        self.at("though limits vary")
        self.play(span.animate.stretch(0.89, 0), area.animate.stretch(0.89, 0).set_fill("#266F80"),
                  run_time=1.53)

        self.at("distractions and competing thoughts")
        flash = Star(n=9, outer_radius=0.43, inner_radius=0.24, color=RED, stroke_width=4,
                     fill_color=RED, fill_opacity=0.55).move_to(point(-0.92, 0.47))
        distraction = text_at("distraction", -3.18, -1.74, RED, 32)
        self.play(GrowFromCenter(flash), FadeOut(span), FadeOut(area), swap(quantity, distraction),
                  work[0].animate.set_fill("#483342"), run_time=0.85)
        self.play(flash.animate.shift(LEFT * 0.74), digits[2].animate.shift(point(0.0, -0.64)),
                  digits[3].animate.shift(point(-0.21, -0.95)), run_time=1.05)
        self.at("crowd loose digits out")
        self.play(FadeOut(flash), FadeOut(distraction), run_time=0.55)
        spill(self, [digits[2], digits[3]], duration=1.42)
        self.play(work[0].animate.set_fill(TRAY_REST), run_time=0.53)

        self.at("scientists still debate")
        timer = clock(point(-1.68, -0.36))
        uncertainty = text_at("?", -0.77, -0.02, TEXT, 37)
        debate = text_at("time alone debated", -2.56, -1.54, TEXT, 31)
        self.play(DrawBorderThenFill(timer[0]), Create(timer[1:]), FadeIn(uncertainty), run_time=0.98)
        self.play(FadeIn(debate), Rotate(timer[2], angle=-1.45, about_point=timer[0].get_center()), run_time=1.20)
        self.finish()


class S04LongTermGuiding(SpokenScene):
    def construct(self):
        work, web = tray(), MemoryWeb()
        label = tray_label()
        digits = encoded_tokens()
        self.add(work, web.panel, label, digits[:2].shift(UP * 0.39), schematic())

        self.at("brain's vast storage system")
        self.play(LaggedStart(Create(web.mesh), FadeIn(web.nodes), FadeIn(web.hub), lag_ratio=0.25),
                  web.panel.animate.set_fill(WEB_ACTIVE), run_time=1.75)
        self.at("long term memory")
        self.play(FadeIn(storage_label()), run_time=0.50)
        self.at("holds information for")
        page = calendar(point(4.87, -0.20))
        self.play(FadeOut(digits[:2]), run_time=0.24)
        self.play(FadeIn(page, shift=UP * 0.12), run_time=0.38)
        self.at("for days months")
        self.play(Transform(web.hub, memory_node(web.hub_at, 0.66, True)),
                  page[3].animate.shift(RIGHT * 0.48),
                  page[0].animate.set_fill("#775892"), run_time=1.89)

        self.at("working memory often helps")
        study = token("5", point(-2.6, -0.53))
        self.play(FadeOut(page), FadeIn(study), work[0].animate.set_fill(TRAY_ACTIVE), run_time=0.45)
        study_path = ribbon(study.get_center(), web.hub_at + LEFT * 0.68, BLUE, rise=0.22)
        self.play(FadeOut(study), run_time=0.25)
        self.play(send(study_path, run_time=1.36, radius=0.49),
                  work[0].animate.set_fill(TRAY_FILL))
        self.at("though not every lasting")
        bypass = ribbon(point(-5.40, 2.29), web.sites[0] + UP * 0.36, PURPLE, 13, rise=0.26)
        hedge = text_at("workspace not always needed", -2.85, -3.06, TEXT, 29)
        self.play(Create(bypass), FadeIn(hedge), run_time=0.82)
        self.play(send(bypass, PURPLE, run_time=1.04, radius=0.44),
                  web.panel.animate.set_fill(WEB_FILL))
        self.play(Transform(web.nodes[0], memory_node(web.sites[0], 0.45, True)), run_time=0.53)

        self.at("attention guides encoding")
        gate = attention_gate(point(-4.79, -0.51))
        path = ribbon(point(-5.75, -0.51), point(-2.50, -0.51), GOLD, rise=0.0)
        self.play(FadeOut(VGroup(bypass, hedge)), GrowFromCenter(gate), run_time=0.45)
        self.play(send(path, GOLD, run_time=1.07, radius=0.45), work[0].animate.set_fill(TRAY_ACTIVE))
        self.at("small workspace often helps")
        packet = token("5", path.get_end())
        self.play(GrowFromCenter(packet), run_time=0.45)
        into_web = ribbon(packet.get_center(), web.hub_at + LEFT * 0.68, BLUE, rise=0.25)
        self.play(FadeOut(packet), run_time=0.24)
        self.play(send(into_web, run_time=0.86, radius=0.45))
        self.at("build lasting long term")
        self.play(web.panel.animate.set_fill(WEB_ACTIVE), work[0].animate.set_fill(TRAY_FILL), run_time=1.50)
        self.finish()


class S05Chunking(SpokenScene):
    def construct(self):
        work, web = tray(), MemoryWeb(bright=True)
        loose = VGroup(*(VGroup(*(token(d, point(x, y)) for d, x in zip(content, positions)))
                         for content, _, y, positions in CHUNK_ROWS))
        label = tray_label()
        self.add(work, web, label, schematic())
        self.at("small workspace handle")
        self.play(LaggedStart(*(FadeIn(row, shift=DOWN * 0.23) for row in loose),
                              lag_ratio=0.35), work[0].animate.set_fill(TRAY_ACTIVE), run_time=2.4)

        self.at("chunking groups'")
        trio = chunks()
        self.play(LaggedStart(*(Indicate(digit[0], color=BLUE, scale_factor=1.11)
                                for row in loose for digit in row), lag_ratio=0.15),
                  work[0].animate.set_fill(TRAY_FILL), run_time=1.95)
        self.at("using familiar patterns")
        pattern_name = storage_label("familiar patterns")
        outlines = VGroup(*(RoundedRectangle(width=u[0].width, height=0.87, corner_radius=0.19,
                                               color=PURPLE, stroke_width=5).move_to(point(x, y))
                            for u, (x, y) in zip(trio, ((2.12, 0.46), (3.85, -0.40), (3.28, -1.47)))))
        self.play(LaggedStart(*(Create(frame) for frame in outlines), lag_ratio=0.24),
                  FadeIn(pattern_name), web.panel.animate.set_fill(WEB_ACTIVE), run_time=1.15)
        templates = [
            ribbon(frame.get_center(), point(-0.58, y), PURPLE, rise=0.32)
            for frame, (_, _, y, _) in zip(outlines, CHUNK_ROWS)
        ]
        self.play(FadeOut(outlines),
                  LaggedStart(*(send(path, PURPLE, run_time=0.93, radius=0.41) for path in templates),
                              lag_ratio=0.32), run_time=1.85)

        self.at("fewer units lighten")
        chunk_name = text_at("chunking", -3.18, 1.55, GREEN, 34)
        compress = [LaggedStart(
            AnimationGroup(*(digit.animate.move_to(target) for digit, target in zip(row, unit[1]))),
            FadeIn(unit[0]), lag_ratio=0.84,
        ) for row, unit in zip(loose, trio)]
        self.play(swap(label, chunk_name), FadeOut(pattern_name),
                  LaggedStart(*compress, lag_ratio=0.24), web.panel.animate.set_fill(WEB_FILL),
                  work[0].animate.set_fill(TRAY_REST), run_time=2.1)

        self.at("chunk size and structure")
        spread = []
        reset = []
        for row, unit, factor in zip(loose, trio, (1.52, 1.44, 1.58)):
            shell = unit[0]
            center = shell.get_center()
            spread.append(shell.animate.stretch(factor, 0))
            for digit, original in zip(row, unit[1]):
                delta = digit.get_center() - center
                spread.append(digit.animate.move_to(center + delta * factor))
                reset.append((digit, original.get_center()))
        self.play(*spread, work[0].animate.set_fill(TRAY_ACTIVE), run_time=2.36)
        self.at("identical fixed slots")
        self.play(*(unit[0].animate.stretch(1 / factor, 0) for unit, factor in zip(trio, (1.52, 1.44, 1.58))),
                  *(digit.animate.move_to(original) for digit, original in reset),
                  work[0].animate.set_fill(TRAY_FILL), run_time=1.64)
        self.finish()


class S06Elaboration(SpokenScene):
    def construct(self):
        work, web, trio = tray(), MemoryWeb(bright=True), chunks()
        chunk_label = text_at("chunking", -3.18, 1.55, GREEN, 34)
        self.add(work, web, trio, chunk_label, schematic())

        self.at("items fit in")
        self.play(LaggedStart(*(Indicate(unit[0], color=GREEN, scale_factor=1.065) for unit in trio),
                              lag_ratio=0.29), work[0].animate.set_fill(TRAY_ACTIVE), run_time=2.2)
        self.at("helps ideas stick")
        idea = trio[0]
        self.play(idea.animate.move_to(point(-1.23, 0.53)), work[0].animate.set_fill(TRAY_FILL), run_time=1.55)

        self.at("Elaboration connects new information")
        route = ribbon(idea.get_center(), web.hub_at + LEFT * 0.44, GREEN, rise=0.25)
        label = text_at("elaboration", 3.18, 3.05, GREEN, 34)
        self.play(FadeOut(idea), FadeOut(chunk_label), run_time=0.29)
        self.play(send(route, GREEN, run_time=1.43, radius=0.47), FadeIn(label),
                  web.panel.animate.set_fill(WEB_ACTIVE))
        self.at("what you already know")
        routes = VGroup(*(web.route(i, width=13) for i in RECALL_ROUTES))
        self.play(Create(routes[0].reverse_direction()), run_time=1.55)

        self.at("asking how and why")
        how, why = [boxed_label(word, color=GREEN, size=28, fill_opacity=1)
                    for word in ("how?", "why?")]
        # The words travel above the node threads, with clear space around the chips.
        how.set_color(TEXT)
        why.set_color(TEXT)
        for tag in (how, why):
            tag.box.set_fill("#284638", opacity=1).set_stroke(GREEN, width=2.5)
        how.move_to(point(2.31, 2.19))
        why.move_to(point(3.92, 2.19))
        self.play(FadeIn(how), run_time=0.35)
        self.play(how.animate.shift(LEFT * 0.79),
                  Transform(web.nodes[0], memory_node(web.sites[0], 0.45, True)),
                  web.panel.animate.set_fill(WEB_FILL), run_time=0.79)
        self.play(FadeOut(how), FadeIn(why), Create(routes[1].reverse_direction()), run_time=0.68)
        self.play(why.animate.shift(RIGHT * 0.86),
                  Transform(web.nodes[1], memory_node(web.sites[1], 0.45, True)),
                  web.panel.animate.set_fill(WEB_ACTIVE), run_time=0.93)
        self.play(FadeOut(why), run_time=0.38)
        self.at("weave richer links")
        self.play(Create(routes[2].reverse_direction()), web.panel.animate.set_fill(WEB_FILL), run_time=1.90)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        web, links = prediction_web(linked=False)
        card, marks = prediction_card()
        self.add(web, schematic())

        self.at("now test that idea")
        light_node(self, web.hub, duration=1.68)
        self.at("suppose you explain")
        self.play(LaggedStart(*(Create(l.reverse_direction()) for l in links), lag_ratio=0.43),
                  web.panel.animate.set_fill(WEB_ACTIVE), run_time=4.0)
        self.at("does that explanation guarantee")
        self.play(FadeIn(card), web.panel.animate.set_fill(WEB_FILL), run_time=1.14)
        self.at("even without checking")
        for option in marks:
            option[0].set_fill("#222431")
        self.play(LaggedStart(*(FadeIn(m, shift=UP * 0.20) for m in marks), lag_ratio=0.64),
                  run_time=1.25, rate_func=linear)
        self.at("your work")
        self.play(*(option[0].animate.set_fill(CHOICE_READY) for option in marks),
                  run_time=1.27, rate_func=rate_functions.ease_in_expo)
        self.finish()


class S08PredictPause(NarratedScene):
    """Deliberate still hold using the exact previous frame."""

    def construct(self):
        web, _ = prediction_web()
        card, marks = prediction_card()
        self.add(web, card, marks, schematic())
        self.wait(self.narration_s)


class S09Reveal(SpokenScene):
    def construct(self):
        web, links = prediction_web()
        card, marks = prediction_card()
        self.add(web, card, marks, schematic())

        self.at("not always")
        marks[1][0].set_fill("#453114").set_stroke(GOLD)
        marks[1][1:].set_color(GOLD)
        selected = Dot(marks[1][1].get_center(), radius=0.10, color=GOLD)
        self.play(GrowFromCenter(selected), run_time=0.74)
        self.at("learning science reviews")
        self.play(FadeOut(marks[0]), web.panel.animate.set_fill(WEB_ACTIVE), run_time=1.13)
        self.at("boost learning in every")
        self.play(FadeOut(card), FadeOut(marks[1]), FadeOut(selected),
                  web.panel.animate.set_fill(WEB_REST), run_time=1.24)

        self.at("poor or wrong explanations")
        bad = crooked_link(web)
        self.play(Transform(links[0], bad), web.panel.animate.set_fill("#472940"), run_time=1.63)
        self.at("actually hurt learning")
        error = text_at("error sticks", -4.68, 0.75, RED, 32)
        self.play(FadeIn(error), ShowPassingFlash(bad.copy().set_stroke(width=31), time_width=0.58), run_time=1.28)
        self.at("errors can stick")
        self.play(web.panel.animate.set_fill("#693649"), web.hub[0].animate.set_fill("#A5546C"),
                  run_time=1.25)

        self.at("checking your own")
        notes = notebook()
        check_notes = text_at("check reliable\nnotes", -4.74, 1.63, TEXT, 29)
        self.play(FadeOut(error), run_time=0.26)
        self.play(DrawBorderThenFill(notes[0]), run_time=0.62)
        self.play(Create(notes[1:]), FadeIn(check_notes), notes[0].animate.set_fill("#3A4A60"), run_time=0.86)
        self.at("against reliable notes")
        self.play(ShowPassingFlash(notes[3].copy().set_stroke(GOLD, 9), time_width=0.55), run_time=0.76)
        corrected = web.route(0, GREEN, width=15)
        self.play(Transform(links[0], corrected), web.panel.animate.set_fill(WEB_FILL),
                  web.hub[0].animate.set_fill(PURPLE), run_time=1.12)
        self.at("help catch errors")
        accurate = text_at("accurate link", 0.82, 3.09, GREEN, 34)
        self.play(FadeIn(accurate), run_time=0.68)
        self.finish()


class S10RetrievalCues(SpokenScene):
    def construct(self):
        work, web = tray(), MemoryWeb(bright=True)
        routes = VGroup(*(web.route(i, width=13) for i in RECALL_ROUTES))
        self.add(work, web, routes, schematic())
        return_path = ribbon(web.hub_at + DOWN * 0.46, point(-3.18, -0.61), TEAL, 16, rise=-0.32)
        first = ribbon(point(0.61, 1.52), web.sites[0] + LEFT * 0.31, GOLD, 15, rise=0.11)
        second = ribbon(point(5.68, 1.93), web.sites[1] + RIGHT * 0.22 + UP * 0.21, GOLD, 15, rise=0.07)
        retrieval = text_at("retrieval", -3.18, 1.55, TEAL, 34)

        self.at("those accurate links")
        self.play(ShowPassingFlash(routes[0].copy().set_stroke(width=23), time_width=0.8),
                  web.panel.animate.set_fill(WEB_ACTIVE), run_time=1.66)
        self.at("pull stored information back")
        memory = memory_node(return_path.get_start(), 0.38, True)
        self.play(Create(return_path), FadeIn(retrieval), run_time=0.86)
        self.play(MoveAlongPath(memory, return_path), work[0].animate.set_fill(TRAY_ACTIVE),
                  web.panel.animate.set_fill(WEB_FILL), run_time=1.78)

        self.at("retrieval depends on a cue")
        cue = text_at("cue", -0.12, 1.98, GOLD, 33)
        self.play(FadeIn(cue), Create(first), run_time=0.69)
        self.play(send(first, GOLD, run_time=1.31, radius=0.43), work[0].animate.set_fill(TRAY_FILL))
        self.at("detail that triggers")
        self.play(send(routes[0], GOLD, run_time=1.33, radius=0.53),
                  web.panel.animate.set_fill(WEB_ACTIVE))
        self.play(FadeOut(first), FadeOut(cue), run_time=0.47)

        self.at("richer links give")
        cue_right = text_at("cue", 5.23, 2.93, GOLD, 32)
        self.play(FadeIn(cue_right), Create(second), run_time=0.50)
        self.play(Succession(send(second, GOLD, run_time=0.40, radius=0.42),
                             send(routes[1], GOLD, run_time=0.72, radius=0.48)),
                  web.panel.animate.set_fill(WEB_FILL))
        self.at("unlock a memory")
        self.play(ShowPassingFlash(return_path.copy().set_stroke(GOLD, 19), time_width=0.75),
                  work[0].animate.set_fill(TRAY_ACTIVE), run_time=1.53)
        self.finish()


class S11ReturnHandoff(SpokenScene):
    def construct(self):
        work, web, digits = tray(), MemoryWeb(bright=True), locker_code()
        routes = VGroup(*(web.route(i, width=13) for i in RECALL_ROUTES))
        self.add(work, web, routes, schematic())
        code = text_at("new locker code", -3.18, 1.55, BLUE, 32)
        song = storage_label("old song chorus")
        self.at("answers our opening puzzle")
        self.play(FadeIn(code), FadeIn(song),
                  LaggedStart(*(FadeIn(tile, shift=DOWN * 0.32) for tile in digits), lag_ratio=0.19),
                  work[0].animate.set_fill(TRAY_ACTIVE), run_time=2.5)
        self.at("loose locker code")
        spill(self, digits, duration=1.84)
        self.play(work[0].animate.set_fill(TRAY_REST), run_time=0.81)

        self.at("familiar song carries")
        self.play(FadeOut(code), send(routes[0], GOLD, run_time=1.40, radius=0.48),
                  web.panel.animate.set_fill(WEB_ACTIVE), run_time=1.78)
        self.play(send(routes[1], GOLD, run_time=1.06, radius=0.48))

        self.at("filtered signals")
        gate = attention_gate(point(-5.06, 0.34))
        lane = ribbon(point(-5.74, 0.34), point(-4.02, 0.34), GOLD, rise=0)
        self.play(FadeIn(gate), work[0].animate.set_fill(TRAY_ACTIVE), run_time=0.41)
        self.play(send(lane, BLUE, run_time=0.74, radius=0.45))
        self.at("meaningful groups")
        packed = chunks()[0]
        self.play(FadeOut(gate), run_time=0.22)
        self.play(FadeIn(packed, shift=UP * 0.20), run_time=0.52)
        self.at("accurate links")
        self.play(LaggedStart(*(ShowPassingFlash(l.copy().set_stroke(GREEN, 24), time_width=0.61)
                               for l in routes), lag_ratio=0.37),
                  web.panel.animate.set_fill(WEB_FILL), run_time=0.91)
        self.play(FadeOut(packed), run_time=0.36)
        return_paths = [
            ribbon(web.hub_at + DOWN * 0.44, point(x, y), PURPLE, rise=offset)
            for x, y, offset in ((-4.39, -0.24, -0.20), (-3.48, -0.56, -0.51), (-2.54, -0.26, -0.72))
        ]
        pieces = VGroup(*(memory_node(path.get_start(), 0.31, True) for path in return_paths))
        self.at("help build lasting memories")
        self.play(LaggedStart(*(MoveAlongPath(piece, path) for piece, path in zip(pieces, return_paths)),
                              lag_ratio=0.39), work[0].animate.set_fill(TRAY_FILL), run_time=1.85)
        self.at("yet recalling one")
        self.play(pieces[0].animate.shift(point(0.35, -0.12)),
                  pieces[1].animate.shift(point(-0.02, 0.18)),
                  pieces[2].animate.shift(point(-0.40, -0.10)), run_time=1.21)
        self.at("simple video replay")
        camera = camera_icon().scale(1.27).move_to(point(-1.53, -1.51))
        question = text_at("?", -0.87, -0.49, RED, 40)
        self.play(DrawBorderThenFill(camera), Write(question),
                  web.panel.animate.set_fill(WEB_REST), run_time=1.19)
        self.finish()


class S12End(EndCard):
    LINE = "Attention, meaningful chunks, and accurate links\nhelp signals become lasting memories."
