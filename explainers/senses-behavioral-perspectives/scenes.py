"""A theater slot, from the light it reflects to the hand that fits a card."""

from bp_parts import *
from bp_style import EndCard

# The reference film's gold, blue and purple identify input, neural relay and
# perception. Mint identifies guided action. Slate is the theater and visitor.
CYAN = BLUE
VIOLET = "#A888E0"
MINT = "#83DCB8"
SLATE = "#4F637A"
DARK_SLATE = "#253548"
DEEP_SLATE = "#192536"
EDGE = "#8399AC"
WARM_METAL = "#AD8653"
SLOT_WALL = "#435368"
SLOT_ANGLE = 31 * DEGREES
SLOT_CENTER = np.array([2.65, 0.05, 0])
CARD_CENTER = np.array([-1.72, 0.05, 0])
WRIST = np.array([-0.52, -0.33, 0])


def p(x, y):
    return np.array([x, y, 0.0])


def shape(vertices, fill, edge=None, width=2):
    return Polygon(
        *(p(x, y) for x, y in vertices),
        fill_color=fill, fill_opacity=1, stroke_color=edge or fill, stroke_width=width,
    )


def stroke(points, color=EDGE, width=4, curved=False):
    line = VMobject(stroke_color=color, stroke_width=width)
    coordinates = [p(x, y) for x, y in points]
    if curved:
        line.set_points_smoothly(coordinates)
    else:
        line.set_points_as_corners(coordinates)
    return line


def oval(x, y, width, height, fill, edge=None, weight=2):
    return Ellipse(
        width=width, height=height, fill_color=fill, fill_opacity=1,
        stroke_color=edge or fill, stroke_width=weight,
    ).move_to(p(x, y))


def label(text, x, y, color=TEXT, size=34):
    return T(text, size, color, weight=MEDIUM).move_to(p(x, y))


def schematic():
    return scope_tag(size=28, color=TEXT).shift(LEFT * 0.18).set_z_index(4)


def metal_slot(soft=False):
    metal, lip = ("#718090", "#9AA5B1") if soft else (WARM_METAL, "#EAC47F")
    mount = RoundedRectangle(
        width=4.22, height=1.12, corner_radius=0.27, fill_color=metal,
        fill_opacity=1, stroke_color=lip, stroke_width=2.8,
    )
    opening = RoundedRectangle(
        width=3.45, height=0.36 if not soft else 0.44, corner_radius=0.15,
        fill_color=BG, fill_opacity=1, stroke_color=DARK_SLATE, stroke_width=2,
    )
    return VGroup(mount, opening).rotate(SLOT_ANGLE)


def wall_plate():
    panel = shape(
        [(-0.38, 2.5), (5.9, 2.5), (5.9, -2.48), (-0.38, -2.48)],
        SLOT_WALL, EDGE, 2.6,
    )
    bevel = stroke([(-0.22, -2.31), (-0.22, 2.33), (5.73, 2.33)], "#61758A", 2)
    return VGroup(panel, bevel, metal_slot().move_to(SLOT_CENTER))


def card_face(color=GOLD):
    face = shape(
        [(-1.41, 0.66), (-1.26, 0.815), (1.26, 0.815), (1.41, 0.66),
         (1.41, -0.66), (1.26, -0.815), (-1.26, -0.815), (-1.41, -0.66)],
        color,
    )
    return VGroup(face, Line(p(-1.13, 0.57), p(1.13, 0.57), color=TEXT, stroke_width=2.5))


def fingertips(color=EDGE, closed=True):
    top = 0.26 if closed else 0.62
    return stroke(
        [(-0.34, -0.31), (-0.64, -0.02), (-0.68, top), (-0.43, top + 0.02)],
        color, 17, curved=True,
    )


def card_and_hand(angle=0, card_color=GOLD, hand_color=SLATE):
    face = card_face(card_color).move_to(CARD_CENTER)
    palm = shape(
        [(-0.13, -0.32), (-0.51, 0.34), (-0.97, 0.44), (-1.15, 0.28),
         (-0.90, 0.02), (-1.15, -0.09), (-1.21, -0.40), (-0.82, -0.76),
         (-0.38, -0.8), (0.13, -0.72)],
        hand_color, EDGE,
    )
    grip = VGroup(face, palm).rotate(angle, about_point=WRIST)
    return grip


def visitor():
    body = shape(
        [(-6.22, -3.34), (-6.22, -1.5), (-5.65, -0.79), (-4.56, -0.18),
         (-3.85, -0.60), (-3.25, -1.5), (-2.95, -3.34)],
        DARK_SLATE,
    )
    head = shape(
        [(-5.77, 1.9), (-5.12, 2.32), (-4.38, 2.27), (-3.96, 1.95),
         (-3.74, 1.31), (-3.35, 0.94), (-3.72, 0.8), (-3.77, 0.48),
         (-4.23, 0.34), (-4.56, -0.28), (-5.29, -0.11), (-5.65, 0.71)],
        SLATE, EDGE,
    )
    eye = oval(-4.02, 1.21, 0.23, 0.13, TEXT)
    return VGroup(body, head, eye)


def forearm(end=WRIST, color=SLATE):
    return stroke(
        [(-4.32, -1.21), (-3.57, -2.01), (-2.62, -1.87),
         (end[0] - 0.7, end[1] - 0.49), (end[0] + 0.18, end[1] - 0.23)],
        color, 30, curved=True,
    )


def entrance():
    architecture = shape(
        [(-6.7, -3.52), (-6.7, 2.68), (6.65, 2.68), (6.65, -3.52)],
        DEEP_SLATE,
    )
    return VGroup(architecture, wall_plate(), visitor())


def signal(path, color=CYAN, width=18, span=0.24):
    """A single packet traverses the named anatomical route."""
    return ShowPassingFlash(path.copy().set_stroke(color, width), time_width=span, rate_func=linear)


def rim_highlight(slot):
    return slot[0].animate(rate_func=there_and_back).set_stroke(YELLOW, 7).set_fill("#BF9B64")


def flash_cell(cell, color=CYAN):
    return Indicate(cell, color=color, scale_factor=1.06, rate_func=there_and_back)


class S00Hook(SpokenScene):
    def construct(self):
        approach_start = LEFT * 0.8 + DOWN * 0.44
        card = card_and_hand(-0.028).shift(approach_start)
        arm = forearm(WRIST + approach_start)
        theater = entrance()
        self.add(theater, arm, card)
        self.at("can you fit")
        self.play(Transform(card, card_and_hand()), Transform(arm, forearm()), run_time=2.65)
        self.at("at the theater entrance")
        self.play(rim_highlight(theater[1][2]), run_time=1.55)
        self.at("a hand holds")
        advance = RIGHT * 0.64 + DOWN * 0.16
        self.play(Transform(card, card_and_hand(-0.028).shift(advance)),
                  Transform(arm, forearm(WRIST + advance)), run_time=2.2)
        self.at("judging its angle")
        self.play(rim_highlight(theater[1][2]), run_time=0.88)
        self.at("turning your wrist")
        self.play(Transform(card, card_and_hand()), Transform(arm, forearm()), run_time=2.1)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Vision, Hearing and the Other Senses: Behavioral Perspectives"
    TITLE = "How Vision Guides Recognition and Action"

    def construct(self):
        card = card_and_hand()
        title = fit_text(self.TITLE, max_w=12.1, size=49, min_size=39, font=TITLE_FONT)
        title.move_to(p(0, 3.15))
        self.add(entrance(), forearm(), card, title)
        self.play(Rotate(card, 0.027, about_point=WRIST), run_time=1)
        self.play(Rotate(card, -0.027, about_point=WRIST), run_time=1)


def eye_section():
    globe = oval(0.55, 0.05, 8.65, 5.1, DARK_SLATE, EDGE, 3)
    front = stroke([(-2.88, 1.63), (-3.69, 0.83), (-3.96, 0.05),
                    (-3.69, -0.73), (-2.88, -1.53)], "#92C6DB", 12, curved=True)
    iris = VGroup(
        stroke([(-2.4, 1.75), (-2.83, 1.06), (-2.9, 0.32)], "#779BAC", 13, curved=True),
        stroke([(-2.4, -1.65), (-2.83, -0.96), (-2.9, -0.22)], "#779BAC", 13, curved=True),
    )
    lens = oval(-1.94, 0.05, 0.76, 2.42, "#688399", "#ABD5DF", 3)
    retina = stroke([(2.97, 1.88), (4.12, 1.32), (4.64, 0.58), (4.74, 0.05),
                     (4.64, -0.48), (4.12, -1.22), (2.97, -1.78)], "#D09397", 13, curved=True)
    return VGroup(globe, front, iris, lens, retina), front, iris, lens, retina


class S02LightToSignal(SpokenScene):
    def construct(self):
        theater = VGroup(entrance(), forearm(), card_and_hand())
        eye, cornea, iris, lens, retina = eye_section()
        origin = stroke([(2.35, 0.66), (-0.15, 0.89), (-4.02, 1.21)], GOLD, 7)
        tag = schematic()
        self.add(theater)
        self.at("start with light")
        self.play(signal(origin, GOLD, 16, 0.35), run_time=1.45)
        self.at("entering your eye")
        self.play(FadeOut(theater), run_time=0.32)
        self.play(FadeIn(eye), FadeIn(tag), run_time=0.68)

        incoming = VGroup(*(
            stroke([(-6.15, 0.05 + offset), (-3.9, 0.05 + offset)], GOLD, 5)
            for offset in (-0.44, 0, 0.44)
        ))
        through = VGroup(*(
            stroke([(-3.9, 0.05 + offset), (-2.9, 0.05 + 0.45 * offset),
                    (-1.94, 0.05 + 1.18 * offset)], GOLD, 5)
            for offset in (-0.44, 0, 0.44)
        ))
        focus = VGroup(*(
            stroke([(-1.94, 0.05 + 1.18 * offset), (4.72, 0.05)], GOLD, 5)
            for offset in (-0.44, 0, 0.44)
        ))
        self.at("light passes through")
        self.play(*[Create(ray) for ray in incoming], run_time=0.85)
        self.at("clear cornea")
        current = label("Cornea", -4.73, 2.34)
        self.play(FadeIn(current), flash_cell(cornea, GOLD), run_time=0.65)
        self.at("pupil opening")
        next_label = label("Pupil", -3.57, -2.89)
        self.play(swap(current, next_label, 0.55), *[Create(ray) for ray in through], run_time=1.35)
        self.at("the lens")
        current = label("Lens", -1.49, 2.96)
        self.play(swap(next_label, current, 0.52), flash_cell(lens, GOLD), run_time=0.72)
        self.play(*[Create(ray) for ray in focus], run_time=0.9)
        self.at("onto the retina")
        next_label = label("Retina", 4.18, 2.47)
        self.play(swap(current, next_label, 0.7), flash_cell(retina, GOLD), run_time=0.75)
        self.at("cells turn light")
        outward = stroke([(4.74, 0.05), (5.32, 0.05), (5.75, -0.42), (6.29, -0.42)], CYAN, 5)
        self.play(
            FadeOut(incoming), FadeOut(through), FadeOut(focus),
            LaggedStart(Create(outward), signal(outward), lag_ratio=0.42), run_time=1.8,
        )
        self.finish()


def retinal_layer():
    upper = [(-6.1, -0.5), (-4.5, -0.65), (-2.6, -0.94), (-1.15, -1.23),
             (0, -1.78), (1.15, -1.23), (2.6, -0.94), (4.5, -0.65), (6.1, -0.5)]
    top = stroke(upper, "#D09397", 8, curved=True)
    bottom = stroke([(-6.1, -2.34), (-3.2, -2.5), (0, -2.64), (3.2, -2.5), (6.1, -2.34)],
                    "#8C626F", 3, curved=True)
    cross_section = VMobject(fill_color="#674955", fill_opacity=1, stroke_width=0)
    cross_section.set_points_as_corners([
        *(top.point_from_proportion(i / 60) for i in range(61)),
        *(bottom.point_from_proportion(i / 60) for i in range(60, -1, -1)),
        top.get_start(),
    ])
    return VGroup(cross_section, bottom, top)


def photoreceptor(x, y, height, width, fill, tapered):
    top_w = width * (0.46 if tapered else 1)
    body = shape(
        [(-width * 0.5, 0), (-width * 0.48, height * 0.27), (-top_w / 2, height),
         (top_w / 2, height), (width * 0.48, height * 0.27), (width * 0.5, 0)],
        fill, EDGE, 1.5,
    ).shift(p(x, y))
    return body


def rod_cone_field():
    cones = VGroup(*(
        photoreceptor(x, y, 1.45, 0.31, "#AE7485", True)
        for x, y in [(-0.78, -1.38), (-0.39, -1.64), (0, -1.78), (0.39, -1.64), (0.78, -1.38)]
    ))
    rods = VGroup(*(
        photoreceptor(sign * x, y, 1.95, 0.31, SLATE, False)
        for sign in (-1, 1)
        for x, y in [(2.03, -1.04), (2.63, -0.94), (3.23, -0.83),
                     (3.83, -0.74), (4.43, -0.66), (5.03, -0.59)]
    ))
    return cones, rods


class S03RodsAndCones(SpokenScene):
    def construct(self):
        eye, *_ = eye_section()
        layer = retinal_layer()
        cones, rods = rod_cone_field()
        tag = schematic()
        self.add(eye, tag)
        self.at("in bright light")
        self.play(FadeOut(eye), run_time=0.28)
        self.play(FadeIn(layer), FadeIn(rods), FadeIn(cones), run_time=0.56)
        rays = VGroup(*(stroke([(x, 2.82), (x, 0.27)], GOLD, 6) for x in (-0.76, 0, 0.76)))
        self.play(*[Create(ray) for ray in rays], run_time=0.55)
        self.at("cones give you")
        cones_label = label("Cones", 2.7, 2.30, GOLD)
        self.play(FadeIn(cones_label), cones.animate.set_fill(WARM_METAL), run_time=1.1)
        self.at("packed into the fovea")
        fovea = label("Fovea", 0, -3.11)
        self.play(FadeOut(cones_label), FadeIn(fovea), run_time=0.48)
        self.play(
            LaggedStart(*[flash_cell(cell, YELLOW) for cell in cones], lag_ratio=0.4),
            run_time=2.75,
        )
        self.at("in dim light")
        self.play(FadeOut(fovea), rays.animate.set_stroke("#615A4E", 3),
                  cones.animate.set_fill("#694D5B"), run_time=0.95)
        self.at("rods in the outer retina")
        rods_label = label("Rods", -3.65, 2.27, CYAN)
        self.play(rods.animate.set_fill("#739DB5"), FadeIn(rods_label), run_time=0.8)
        soft_slot = metal_slot(soft=True).scale(0.78).move_to(p(3.72, 2.45))
        self.at("with less detail")
        self.play(FadeIn(soft_slot), run_time=1.05)
        self.play(FadeOut(rays), run_time=0.4)
        self.finish()


def opponent_swatches(colors, title):
    first, second = (
        oval(x, 0.55, 2.38, 3.28, color, "#A3AFBE", 3)
        for x, color in zip((-0.45, 0.45), colors)
    )
    name = label(title, 0, -2.27, TEXT, 40)
    return first, second, name


def display_pair(scene, colors, title, duration):
    a, b, name = opponent_swatches(colors, title)
    scene.play(FadeIn(a), FadeIn(b), run_time=0.2)
    scene.play(
        a.animate.shift(LEFT * 1.1), b.animate.shift(RIGHT * 1.1), FadeIn(name),
        run_time=duration,
    )
    return VGroup(a, b, name)


class S04ColorComparisons(SpokenScene):
    def construct(self):
        layer = retinal_layer()
        cone_types = (
            ("Short", -2.8, 3.05, 1.27, "#8EBFFC", 0.24, 0.13),
            ("Medium", 0, 3.5, 1.34, "#68CFB8", 0.52, 0.17),
            ("Long", 2.8, 2.93, 1.43, "#F4A978", 0.69, 0.19),
        )
        cells = VGroup(*(
            photoreceptor(x, -1.46 if x else -1.76, height, width, color, True)
            for _, x, height, width, color, _, _ in cone_types
        ))
        names = VGroup(*(label(name, x, -3.02, color, 30)
                         for name, x, _, _, color, _, _ in cone_types))
        self.add(layer, cells, schematic())
        self.at("three kinds of cones")
        wave_x = np.linspace(-5.4, 5.4, 125)
        wave = stroke([(x, 2.54 + 0.22 * np.sin(2.8 * x)) for x in wave_x], GOLD, 7)
        self.play(Create(wave), FadeIn(names), run_time=0.94)
        rays = [stroke([(x, 2.42), (x, 1.7)], GOLD, 5) for x in (-2.8, 0, 2.8)]
        self.play(*[Create(ray) for ray in rays], run_time=0.48)
        plot = Plot(box=(-5.25, 5.25, 2.0, 3.45), xr=(0, 1), yr=(0, 1))
        # Normalized schematic curves show overlap without implying measured values.
        curves = VGroup(*(plot.curve(lambda x: np.exp(-0.5 * ((x - peak) / spread) ** 2),
                                     color=color, width=5)
                          for _, _, _, _, color, peak, spread in cone_types))
        wavelength = label("Wavelength →", 4.83, 1.57, size=28)
        self.at("overlapping wavelengths", lead=1.0)
        self.play(FadeOut(VGroup(wave, *rays)), run_time=0.2)
        self.play(FadeIn(plot), FadeIn(wavelength), *[Create(curve) for curve in curves], run_time=0.53)
        first_signals = [stroke([(x, 1.25), (x, y)], CYAN, 7) for x, y in
                         [(-2.8, 0.26), (0, -1.5), (2.8, -0.6)]]
        self.play(*[signal(route, width=w, span=0.78) for route, w in
                    zip(first_signals, (15, 30, 22))], run_time=1.6)
        self.at("comparing cone activity")
        self.play(*[Create(route) for route in first_signals], FadeOut(VGroup(plot, curves, wavelength)),
                  run_time=1.15)
        converge = [stroke([(x, y), (x * 0.57, -1.92), (0, -2.18)], CYAN, 5, curved=True)
                    for x, y in [(-2.8, 0.26), (0, -1.5), (2.8, -0.6)]]
        self.play(*[signal(route, width=18) for route in converge], run_time=1.75)
        self.at("then neurons")
        rail = VGroup(
            Arrow(p(0, 0.55), p(-3.59, 0.55), buff=0, color=VIOLET, stroke_width=5),
            Arrow(p(0, 0.55), p(3.59, 0.55), buff=0, color=VIOLET, stroke_width=5),
        )
        band = oval(0, 0.55, 8.35, 4.6, DARK_SLATE, EDGE, 2.5).set_z_index(-1)
        self.play(FadeIn(band), FadeOut(cells), FadeOut(layer),
                  FadeOut(VGroup(names, *first_signals)), run_time=1.05)
        self.at("three opposing pairs")
        self.play(*[GrowArrow(arrow) for arrow in rail], run_time=1.14)
        self.at("red against green")
        pair = display_pair(self, ("#DC3341", "#219655"), "Red and green", 0.56)
        self.at("blue against yellow")
        self.play(FadeOut(pair), run_time=0.17)
        pair = display_pair(self, ("#2F5BCF", "#F6DB3D"), "Blue and yellow", 0.53)
        self.at("black against white")
        self.play(FadeOut(pair), run_time=0.17)
        display_pair(self, ("#050608", "#F9FAFB"), "Black and white", 0.65)
        self.finish()


def overhead():
    skull = oval(0, -0.66, 8.04, 5.14, DARK_SLATE, EDGE, 3)
    nose = shape([(-0.42, 1.63), (0, 2.19), (0.42, 1.63)], DARK_SLATE)
    stage = VGroup(*(
        shape([(x - 1.8, 3.24), (x + 1.8, 3.24), (x + 1.8, 2.55), (x - 1.8, 2.55)],
              WARM_METAL, "#D4B184")
        for x in (-1.89, 1.89)
    ))
    eyes = VGroup(*(oval(x, 1.32, 1.12, 0.66, "#829EAD", TEXT, 2) for x in (-2.12, 2.12)))
    eye_lining = VGroup(*(
        stroke([(x - 0.43, 1.22), (x, 1.02), (x + 0.43, 1.22)], "#D09397", 5, curved=True)
        for x in (-2.12, 2.12)
    ))
    hemispheres = VGroup(*(
        oval(x, -1.62, 3.07, 2.57, SLATE, "#647D93", 2) for x in (-1.62, 1.62)
    ))
    relays = VGroup(*(oval(x, -1.35, 0.48, 0.32, "#95ABBC") for x in (-1.70, 1.70)))
    cortex = VGroup(*(oval(x, -2.61, 0.77, 0.36, "#83A8B9") for x in (-1.88, 1.88)))
    head = VGroup(nose, skull, stage, hemispheres, eyes, eye_lining, relays, cortex)
    return head, hemispheres, relays, cortex


def field_paths(side):
    """Both retinas route a visual half to the hemisphere across from that half."""
    landing_inner = (side * 1.83, 1.11)
    landing_outer = (-side * 2.41, 1.11)
    return VGroup(*(
        stroke([(1.89 * side, 2.57), (0.56 * x, 1.98), (x, y)], GOLD, 13)
        for x, y in (landing_inner, landing_outer)
    ))


def nerve_paths(destination):
    side = destination
    nasal = stroke(
        [(-side * 1.83, 1.11), (-side * 1.23, 0.35), (0, -0.28),
         (side * 1.06, -0.77), (side * 1.70, -1.35)],
        curved=True,
    )
    temporal = stroke(
        [(side * 2.41, 1.11), (side * 2.05, 0.39), (side * 1.11, -0.37),
         (side * 1.3, -0.94), (side * 1.70, -1.35)],
        curved=True,
    )
    back = stroke([(side * 1.7, -1.35), (side * 2.32, -1.9), (side * 1.88, -2.61)], curved=True)
    return nasal, temporal, back


def thalamus_label(relay):
    side = np.sign(relay.get_x())
    name = label("Thalamus", side * 5.21, -0.72, TEXT, 30)
    leader = stroke([(side * 3.98, -0.72), (side * 3.28, -0.72), (side * 1.94, -1.35)],
                    "#A3BBCA", 2.8)
    return VGroup(name, leader)


class S05SignalsCross(SpokenScene):
    def construct(self):
        head, hemispheres, relays, cortex = overhead()
        self.add(head, schematic())
        first_rays, second_rays = field_paths(1), field_paths(-1)
        left = nerve_paths(-1)
        right = nerve_paths(1)
        starts = [stroke([tuple(n.get_start()[:2]), tuple(n.point_from_proportion(0.38)[:2])],
                         "#79ADB9", 15) for n in (*left[:2], *right[:2])]
        self.at("signals leave each eye")
        self.play(*[Create(a) for a in starts], run_time=1.5)
        self.play(*[signal(s, width=36, span=0.74) for s in starts], run_time=1.6)
        self.at("the two nerves meet")
        crossing = VGroup(*(n.copy().set_stroke("#6794A8", 15) for n in (left[0], right[0])))
        chiasm = VGroup(label("Optic chiasm", 0, 1.12, TEXT, 32),
                        stroke([(0, 0.84), (0, -0.12)], "#A3BBCA", 2.8))
        self.play(FadeOut(VGroup(*starts)), *[Create(n) for n in crossing], run_time=1.55)
        self.at("optic chiasm")
        self.play(FadeIn(chiasm), run_time=0.45)
        self.at("fibers from the inner retina")
        self.play(*(signal(n, width=38, span=0.65) for n in (left[0], right[0])), run_time=2.28)
        self.at("outer fibers stay")
        dashed = VGroup(*(DashedVMobject(n, num_dashes=11, dashed_ratio=0.56)
                          .set_stroke("#86BEC9", 11) for n in (left[1], right[1])))
        self.play(FadeOut(chiasm), *[Create(n) for n in dashed], run_time=0.8)
        self.play(*[Create(n) for n in first_rays], run_time=0.65)
        self.play(signal(left[0], width=32), signal(left[1], width=32), run_time=0.68)
        self.play(flash_cell(relays[0]), run_time=0.32)
        self.play(signal(left[2], width=26, span=0.42), run_time=0.48)
        self.play(flash_cell(cortex[0]), run_time=0.32)
        self.at("left half light lands")
        half = label("Left half", -5.25, 2.9, GOLD, 32)
        self.play(FadeOut(first_rays), run_time=0.22)
        self.play(Create(second_rays[0]), FadeIn(half), head[2][0].animate.set_fill(GOLD), run_time=1.72)
        self.at("the right eye's outer retina")
        self.play(Create(second_rays[1]), run_time=1.35)
        self.play(signal(second_rays[0], YELLOW, 30, 0.58),
                  signal(second_rays[1], YELLOW, 30, 0.58), run_time=1.1)
        self.at("so that half", lead=0.28)
        self.play(*[FadeIn(thalamus_label(relay)) for relay in relays], run_time=0.38)
        self.at("reaches the right hemisphere")
        right_hemi = label("Right\nhemisphere", 5.25, -1.83, CYAN, 31)
        final_route = right[2].copy().set_stroke("#86BEC9", 6)
        self.play(FadeIn(right_hemi), signal(right[0], width=36, span=0.64),
                  signal(right[1], width=36, span=0.64), run_time=1.12)
        self.at("via the thalamus")
        self.play(relays[1].animate.set_fill(CYAN), run_time=0.38)
        self.at("thalamus", lead=0.32)
        self.play(Create(final_route), signal(right[2], span=0.42), run_time=0.64)
        self.play(relays[1].animate.set_fill("#95ABBC"),
                  hemispheres[1].animate.set_fill("#63879A"),
                  cortex[1].animate.set_fill(CYAN), run_time=0.42)
        self.finish()


def slot_edge(angle=0):
    """A magnified section of the slot lip, reduced to one oriented edge."""
    panel = oval(-3.2, 0.28, 5.38, 4.85, DARK_SLATE, EDGE, 3)
    edge = shape(
        [(-3.48, -1.57), (-2.93, -1.57), (-2.93, 2.13), (-3.48, 2.13)],
        WARM_METAL, "#F1CD87", 3,
    ).rotate(angle, about_point=p(-3.2, 0.28))
    return panel, edge


def cortical_neuron():
    center = p(2.38, 0.27)
    field = oval(2.74, 0.28, 5.38, 4.85, DARK_SLATE, EDGE, 3)
    dendrites = VGroup(*(
        stroke(vertices, "#79ACBC", 8, curved=True) for vertices in (
            [(2.08, 0.67), (1.46, 1.03), (1.30, 1.71)],
            [(1.55, 0.98), (1.0, 0.83), (0.62, 1.12)],
            [(2.04, -0.12), (1.52, -0.6), (0.9, -0.59)],
            [(1.54, -0.58), (1.4, -1.23), (1.05, -1.53)],
            [(2.48, 0.78), (2.64, 1.25), (3.08, 1.57)],
            [(2.39, -0.42), (2.57, -0.82), (2.99, -1.16)],
        )
    ))
    soma = oval(*center[:2], 1.79, 1.76, "#456E82", "#8CC6D3", 4)
    axon = stroke([(2.98, 0.31), (3.57, 0.61), (4.17, 0.56), (4.81, 0.28)],
                  "#79ACBC", 8, curved=True)
    return VGroup(field, dendrites, soma, axon), soma, axon


def firing(soma, axon, count):
    return Succession(*(
        AnimationGroup(
            soma.animate(rate_func=there_and_back).set_fill("#C1FCFF").set_stroke(TEXT, 7),
            signal(axon, width=26, span=0.5),
        )
        for _ in range(count)
    ))


EDGE_TILT = -34 * DEGREES


def edge_question():
    card = question_card("Still fire as strongly?", y=-3.01, color=TEXT, size=42)
    border = SurroundingRectangle(
        card.question, buff=0.22, corner_radius=0.16, color=EDGE, stroke_width=2,
        fill_color="#364B60", fill_opacity=1,
    )
    return VGroup(border, card)


class S06PredictEdge(SpokenScene):
    def construct(self):
        head, _, _, cortex = overhead()
        _, _, relay = nerve_paths(1)
        tag = schematic()
        self.add(head, tag)
        self.at("those signals reach")
        self.play(signal(relay, span=0.5), cortex[1].animate.set_fill(CYAN), run_time=1.15)
        region = label("Primary visual\ncortex", 5.3, -2.24, CYAN, 31)
        self.at("primary visual cortex")
        self.play(FadeIn(region), run_time=0.55)
        self.at("neurons detect features")
        self.play(FadeOut(region), FadeOut(head), run_time=0.48)
        panel, edge = slot_edge()
        neuron, soma, axon = cortical_neuron()
        self.play(FadeIn(panel), FadeIn(neuron), run_time=0.75)
        self.play(GrowFromCenter(edge), run_time=0.62)
        self.at("imagine a neuron")
        self.play(firing(soma, axon, 5), run_time=3.05)
        self.at("that edge turns diagonal")
        self.play(Rotate(edge, EDGE_TILT, about_point=p(-3.2, 0.28)), run_time=1.12)
        self.at("fire as strongly", lead=0)
        self.play(FadeIn(edge_question(), shift=DOWN * 0.24), run_time=2.13, rate_func=linear)
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*slot_edge(EDGE_TILT), cortical_neuron()[0], schematic(), edge_question())
        self.wait(4.5)


def side_view():
    head = shape(
        [(-5.72, -2.33), (-5.28, -1.48), (-5.66, -0.42), (-5.56, 1.39),
         (-4.49, 2.54), (-2.37, 2.98), (-0.59, 2.78), (0.69, 2.08),
         (1.24, 1.17), (1.97, 0.57), (1.38, 0.35), (1.43, -0.32),
         (0.74, -0.58), (0.60, -1.13), (-0.79, -1.28), (-1.4, -2.8)],
        DARK_SLATE, EDGE, 3,
    )
    brain = oval(-2.28, 0.71, 5.91, 3.99, SLATE, "#768B9F", 3)
    folds = VGroup(*(
        stroke(vertices, "#687F96", 3, curved=True) for vertices in (
            [(-4.45, 1.7), (-3.69, 1.77), (-3.26, 2.25), (-2.61, 2.39)],
            [(-2.67, 1.76), (-2.39, 2.02), (-1.75, 1.97), (-1.37, 2.39)],
            [(-1.5, 1.74), (-1.09, 1.47), (-0.44, 1.56), (-0.05, 1.14)],
            [(-4.36, -0.10), (-3.74, 0.07), (-3.41, -0.12), (-2.65, -0.08)],
            [(-1.73, -0.72), (-0.99, -0.65), (-0.51, -0.32), (0.24, -0.24)],
        )
    ))
    eye = oval(0.96, 0.98, 0.3, 0.15, TEXT)
    run_in = stroke([(-4.91, -0.16), (-4.64, 0.1), (-4.37, 0.31)], CYAN, 10, curved=True)
    hub = Dot(p(-4.37, 0.31), radius=0.15, color=CYAN)
    dorsal = stroke([(-4.37, 0.31), (-3.82, 1.15), (-3.04, 1.49), (-1.38, 1.73)], MINT, 9, curved=True)
    ventral = stroke([(-4.37, 0.31), (-3.59, -0.47), (-2.59, -0.9), (-1.06, -0.86)],
                     VIOLET, 9, curved=True)
    return VGroup(head, brain, folds, eye), run_in, hub, dorsal, ventral


def recognized_card():
    return card_face(VIOLET).scale(0.78).move_to(p(4.54, -1.86))


def grip_example(closed=True):
    card = card_face(GOLD).scale(0.68).move_to(p(4.87, 1.0))
    fingers = fingertips(MINT, closed=closed).move_to(p(4.13 if closed else 3.53, 0.92))
    hand = stroke(
        [(3.07, 0.08), (3.67, 0.31), (4.00 if closed else 3.48, 0.62)],
        MINT, 24, curved=True,
    )
    return card, VGroup(hand, fingers)


class S08TwoRoutes(SpokenScene):
    def construct(self):
        panel, edge = slot_edge(EDGE_TILT)
        neuron, soma, axon = cortical_neuron()
        tag = schematic()
        self.add(panel, edge, neuron, tag)
        self.at("it fires less strongly")
        self.play(
            soma.animate(rate_func=there_and_back).set_fill("#6FA0B4").set_stroke("#8CC6D3", 3),
            signal(axon, color="#A0CBD7", width=8, span=0.25),
            run_time=1.04,
        )
        self.at("responds best to a vertical edge")
        self.play(Rotate(edge, -EDGE_TILT, about_point=p(-3.2, 0.28)), run_time=0.7)
        self.play(firing(soma, axon, 4), run_time=1.8)
        self.at("from features like edges")
        head, run_in, hub, dorsal, ventral = side_view()
        self.play(FadeOut(panel), FadeOut(edge), FadeOut(neuron), run_time=0.45)
        self.play(FadeIn(head), Create(run_in), run_time=1.03)
        self.at("signals split into pathways")
        self.play(FadeIn(hub), Create(dorsal), Create(ventral), run_time=2.12)
        self.at("recognition and action")
        self.play(signal(dorsal, MINT, 42, 0.64), signal(ventral, VIOLET, 42, 0.64), run_time=1.45)
        self.at("the ventral stream")
        ventral_name = label("Ventral stream", 4.25, -0.8, VIOLET, 37)
        self.play(FadeIn(ventral_name), signal(ventral, VIOLET, 44, 0.65), run_time=0.85)
        card = recognized_card()
        self.at("recognize objects")
        self.play(DrawBorderThenFill(card), signal(dorsal, MINT, 22), run_time=1.72)
        self.at("the dorsal stream")
        dorsal_name = label("Dorsal stream", 4.21, 2.52, MINT, 37)
        self.play(FadeIn(dorsal_name), signal(dorsal, MINT, 23), run_time=0.86)
        action_card, reaching = grip_example(closed=False)
        _, grasping = grip_example()
        self.at("such as reaching")
        self.play(FadeIn(action_card), FadeIn(reaching, shift=LEFT * 0.3), run_time=0.69)
        self.play(Transform(reaching, grasping), signal(dorsal, MINT, 23),
                  signal(ventral, VIOLET, 23), run_time=1.22)
        self.finish()


class S09TestTheSameSlot(SpokenScene):
    def construct(self):
        head, run_in, hub, dorsal, ventral = side_view()
        tag = schematic()
        theater = entrance()
        patient = label("Patient D.F.", -3.81, 2.96, TEXT, 36)
        self.add(theater, tag)
        self.at("the same slot")
        self.play(FadeIn(patient), rim_highlight(theater[1][2]), run_time=1.5)
        self.at("a brain injury damaged")
        self.play(FadeOut(theater), run_time=0.32)
        inset = VGroup(head, run_in, hub, dorsal, ventral).scale(0.88).shift(RIGHT * 1.25)
        route_names = VGroup(label("Dorsal", 3.61, 1.58, MINT),
                             label("Ventral", 3.61, -0.87, VIOLET))
        self.play(FadeIn(inset), FadeIn(route_names), run_time=0.74)
        lesion = oval(*ventral.point_from_proportion(0.8)[:2], 1.12, 0.78,
                      "#D28C9D", "#F6B5C0", 4)
        self.at("ventral stream and other areas")
        self.play(GrowFromCenter(lesion), run_time=0.95)
        self.at("she could see brightness")
        self.play(FadeOut(inset), FadeOut(lesion), FadeOut(route_names), run_time=0.4)
        self.play(FadeIn(theater), run_time=0.55)
        arm, grip = forearm(), card_and_hand()
        self.at("trouble recognizing shapes")
        self.play(FadeIn(arm), FadeIn(grip, shift=LEFT * 0.57), run_time=1.45)
        self.finish()


def insertion_pose():
    advance = RIGHT * 3.44 + DOWN * 0.66
    grip = card_and_hand(SLOT_ANGLE).shift(advance)
    delta = SLOT_CENTER - grip[0].get_center()
    edge_on = grip[0].rotate(-SLOT_ANGLE).stretch(0.18, 1).rotate(SLOT_ANGLE).shift(delta)
    hand = grip[1].shift(delta)
    return edge_on, hand, WRIST + advance + delta


def card_in_slot():
    card, _, _ = insertion_pose()
    return card.scale(0.66).set_color("#CCA34E")


def withdrawal():
    _, hand, wrist = insertion_pose()
    retreat = LEFT * 2.68 + DOWN * 0.56
    return hand.shift(retreat), forearm(wrist + retreat)


class S10FitTheCard(SpokenScene):
    def construct(self):
        arm, grip = forearm(), card_and_hand()
        self.add(entrance(), arm, grip, schematic())
        self.at("turn a card to match")
        match = label("Match by sight", -3.85, 3.10, VIOLET, 35)
        self.play(FadeIn(match), Rotate(grip, -23 * DEGREES, about_point=WRIST), run_time=1.78)
        self.at("couldn't reliably line up")
        self.play(Rotate(grip, 17 * DEGREES, about_point=WRIST), run_time=1.5)
        self.at("asked to insert it", lead=0.45)
        fit_task = label("Fit the card", -3.85, 3.10, MINT, 35)
        self.play(swap(match, fit_task, 0.82), Rotate(grip, 6 * DEGREES, about_point=WRIST), run_time=0.87)
        self.at("wrist turned accurately")
        aligned, reaching, endpoint = insertion_pose()
        self.play(Rotate(grip, SLOT_ANGLE, about_point=WRIST), run_time=0.8)
        self.play(
            Transform(grip[0], aligned), Transform(grip[1], reaching),
            Transform(arm, forearm(endpoint)), run_time=1.65,
        )
        self.at("that case shows")
        self.play(Transform(grip[0], card_in_slot()), run_time=0.85)
        self.at("same sight can guide")
        withdrawn, bent_arm = withdrawal()
        self.play(Transform(grip[1], withdrawn), Transform(arm, bent_arm), run_time=2.22)
        self.at("when judging it is hard")
        self.play(FadeOut(fit_task), run_time=0.48)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        head, run_in, hub, dorsal, ventral = side_view()
        theater = entrance()
        still = card_in_slot()
        hand, arm = withdrawal()
        self.add(theater, arm, still, hand, schematic())
        self.at("guiding the wrist")
        ray = stroke([(2.35, 0.66), (-0.15, 0.89), (-4.02, 1.21)], GOLD, 7)
        self.play(signal(ray, GOLD, 30, 0.55), run_time=1.35)
        self.at("came apart")
        self.play(FadeOut(VGroup(theater, arm, still, hand)), FadeIn(head), Create(run_in), run_time=0.72)
        self.at("recognition and action")
        self.play(GrowFromCenter(hub), Create(dorsal), Create(ventral), run_time=0.98)
        dorsal_name = label("Dorsal stream – action", 3.93, 2.52, MINT, 31)
        ventral_name = label("Ventral stream – recognition", 3.93, -1.98, VIOLET, 31)
        self.at("used separate streams", lead=0.28)
        self.play(FadeIn(dorsal_name), FadeIn(ventral_name), run_time=0.46)
        self.at("the case supports")
        self.play(dorsal.animate.set_stroke("#B6F7DC", 30),
                  ventral.animate.set_stroke("#CEBAFE", 30), run_time=0.6)
        self.play(signal(dorsal, MINT, 34, 0.48), signal(ventral, VIOLET, 34, 0.48), run_time=1.1)
        self.play(dorsal.animate.set_stroke(MINT, 9),
                  ventral.animate.set_stroke(VIOLET, 9), run_time=0.6)
        self.at("later tests found")
        card, open_hand = grip_example(closed=False)
        _, closed_hand = grip_example()
        self.play(FadeIn(card), signal(dorsal, MINT, 25), run_time=1.48)
        self.at("grasping still beat her judging")
        grasping = boxed_label("Grasping", MINT, size=30, pad=0.16).move_to(p(4.85, -0.39))
        judging = boxed_label("Judging", VIOLET, size=30, pad=0.16).move_to(p(4.85, -1.19))
        self.play(FadeIn(open_hand, shift=LEFT * 0.65), FadeIn(grasping), run_time=0.52)
        self.at("beat her judging")
        self.play(FadeIn(judging), run_time=0.38)
        self.at("sensitive to touch feedback")
        touch = label("Touch feedback", 4.45, -2.61, size=28)
        self.play(Transform(open_hand, closed_hand), FadeIn(touch), run_time=1.4)
        self.finish()


class S12End(EndCard):
    LINE = "Vision splits signals into pathways for recognition and action."
