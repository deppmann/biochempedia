"""How Your Brain Builds a Steady World.

BLUE: incoming signals and retinal images. GOLD: organization and depth cues.
TEAL: perceived objects. PURPLE: prior knowledge. GREY: the school environment.
The diagrams are schematic. Hallway size changes use the same perspective
projection for the walking friend and both lockers.
"""

from bp_parts import *
from bp_style import EndCard

PURPLE = "#A888E0"
WALL = "#444C5C"
WALL_LIT = "#535E70"
FLOOR = "#303744"
CEILING = "#252C3A"
BOARD = "#18232D"
TRIM = "#77869A"
INK = "#144E52"
PAPER = "#F3F0E8"
VANISH = np.array([1.25, 0.42, 0])
PORTAL = (0.05, 2.64, -0.88, 1.96)
EYE_POS = (-4.22, -1.42)
BOARD_POS = (-3.7, 0.96)


def point(x, y):
    return np.array([x, y, 0.0])


def poly(vertices, fill, stroke=None, width=2):
    return Polygon(*(point(*p) for p in vertices), fill_color=fill, fill_opacity=1,
                   stroke_color=stroke or fill, stroke_width=width if stroke else 0)


def slab(w, h, x, y, fill, stroke=None, radius=0):
    shape = RoundedRectangle(corner_radius=radius, width=w, height=h) if radius else Rectangle(width=w, height=h)
    return shape.set_fill(fill, 1).set_stroke(stroke or fill, 2 if stroke else 0).move_to(point(x, y))


def rule(start, end, color=TRIM, width=2):
    return Line(point(*start), point(*end), color=color, stroke_width=width)


def bezier(start, handle_a, handle_b, end, color, width):
    line = VMobject()
    line.set_points(np.array([point(*p) for p in (start, handle_a, handle_b, end)]))
    return line.set_stroke(color, width)


def head(text, color=GOLD, size=38):
    return T(text, size, color, weight=SEMIBOLD).move_to(point(-0.35, 3.29))


def noticeboard(expanded=False):
    x, y = (0.0, -0.03) if expanded else BOARD_POS
    w, h = (12.9, 5.5) if expanded else (2.85, 1.62)
    return slab(w, h, x, y, BOARD, TRIM, radius=0.12)


def hallway(with_board=True, with_door=True):
    """Architectural surfaces share a single vanishing point and portal."""
    left, right, bottom, top = PORTAL
    scene = VGroup(
        poly([(-6.55, 2.74), (6.55, 2.74), (right, top), (left, top)], CEILING),
        poly([(-6.55, -2.74), (left, bottom), (right, bottom), (6.55, -2.74)], FLOOR),
        poly([(-6.55, -2.74), (-6.55, 2.74), (left, top), (left, bottom)], WALL_LIT),
        poly([(right, bottom), (right, top), (6.55, 2.74), (6.55, -2.74)], WALL),
        slab(right - left, top - bottom, (left + right) / 2, (top + bottom) / 2, "#B2BCC8"),
        poly([(left, bottom), (left, 0.2), (right, 0.2), (right, bottom)], "#8D9BA9"),
        slab(1.90, 0.95, 1.34, 1.20, "#D9DFE5", "#E4E9EE"),
        rule((1.34, 0.72), (1.34, 1.66), "#9CAAB7"),
        rule((0.41, 1.21), (2.27, 1.21), "#9CAAB7"),
        poly([(-1.83, 2.48), (1.65, 2.48), (1.65, 2.26), (-1.20, 2.26)], "#AAB7C7"),
        poly([(2.04, 2.18), (2.04, 2.07), (0.44, 2.07), (0.15, 2.18)], "#AAB7C7"),
        poly([(3.45, -1.27), (3.45, 1.66), (5.54, 2.0), (5.54, -2.29)], "#262D38", TRIM),
    )
    if with_door:
        scene.add(poly([(3.68, -1.31), (3.68, 1.44), (5.27, 1.71), (5.27, -2.04)], "#687789"),
                  rule((4.62, -0.66), (4.97, -0.75), TEXT, 3))
    if with_board:
        scene.add(noticeboard())
    for y, start, end in [(-2.28, -4.9, 5.56), (-1.78, -3.12, 4.49), (-1.37, -1.69, 3.64), (-1.08, -0.68, 3.03)]:
        scene.add(rule((start, y), (end, y), "#586475"))
    return scene


def person(height, feet, phase=0, color=TEAL, wave=None, outline=False):
    """Profile-free figure, with feet and arms alternating as the friend walks."""
    step = 0.34 * np.sin(phase)
    limbs = [
        ((-0.10, 0.43), (-0.1 - step * 0.54, 0.21), (-0.11 - step, 0.02 + max(0, step * 0.30))),
        ((0.10, 0.43), (0.1 + step * 0.52, 0.22), (0.12 + step, 0.02 + max(0, -step * 0.30))),
        ((-0.13, 0.72), (-0.24, 0.61), (-0.23 + step * 0.39, 0.46)),
        ((0.13, 0.72), (0.27, 0.59 if wave is None else 0.77),
         (0.26 - step * 0.39, 0.45) if wave is None else (0.31 + 0.08 * np.sin(wave), 0.94)),
    ]
    figure = VGroup()
    width = max(3.6, min(16, 6.9 * height))
    for a, b, c in limbs:
        limb = VMobject().set_points_as_corners([point(*v) for v in (a, b, c)])
        figure.add(limb.set_stroke(color, max(3.0, width * 0.66) if outline else width))
    torso = slab(0.35, 0.37, 0, 0.596, BG if outline else color, color if outline else None, radius=0.09)
    skull = Circle(radius=0.129, color=color, stroke_width=3.2 if outline else 0,
                   fill_color=color, fill_opacity=0 if outline else 1).move_to(point(0, 0.887))
    figure.add(torso, skull)
    figure.scale(height, about_point=ORIGIN).shift(point(*feet))
    return figure


def perspective(distance, image_point):
    return VANISH + (point(*image_point) - VANISH) / distance


def walking_friend(depth, stride):
    feet = perspective(depth, (-0.46, -2.43))
    return person(4.08 / depth, feet[:2], stride)


def eye_shape(width=3.85, height=2.1, color=BLUE):
    w, h = width / 2, height / 2
    border = VMobject()
    border.set_points(np.array([point(-w, 0), point(-0.60 * w, h * 1.38), point(0.60 * w, h * 1.38), point(w, 0),
                                point(w, 0), point(0.60 * w, -h * 1.38), point(-0.60 * w, -h * 1.38), point(-w, 0)]))
    return border.set_fill("#121A24", 1).set_stroke(color, 3.2)


def retina_inset(depth=1.0, stride=0):
    x, y = EYE_POS
    eye = eye_shape(4.45, 2.38).move_to(point(x, y))
    posterior = Arc(radius=0.96, start_angle=2.30, angle=1.68, arc_center=point(x - 0.46, y),
                    color=BLUE, stroke_width=4)
    height = 2.12 / depth
    image = person(height, (x + 0.24, y - height / 2), stride, BLUE, outline=True)
    return VGroup(eye, posterior, image)


def signal_train(start, end, phase, color=BLUE, count=4, spread=0.43, width=8):
    path = point(*end) - point(*start)
    bearing = angle_of_vector(path)
    train = VGroup()
    for n in range(count):
        progress = (phase + n / count) % 1
        opacity = min(1, 7 * progress, 7 * (1 - progress))
        pos = point(*start) + path * progress
        arc = Arc(radius=spread, start_angle=-0.82, angle=1.64, color=color, stroke_width=width)
        train.add(arc.rotate(bearing).move_arc_center_to(pos).set_stroke(opacity=opacity))
    return train


def walk_view(depth, phase):
    return VGroup(walking_friend(depth, 16 * phase), retina_inset(depth, 16 * phase),
                  signal_train((-0.58, -0.14), (-2.13, -1.43), phase, spread=0.47))


class S00Hook(SpokenScene):
    def construct(self):
        depth, phase = ValueTracker(1.01), ValueTracker(0)
        sight = always_redraw(lambda: walk_view(depth.get_value(), phase.get_value()))
        question = head("Why does everything look steady?", size=42)
        self.add(hallway(), sight, scope_tag(size=28))
        self.at("watch a friend")
        self.play(depth.animate.set_value(1.33), phase.animate.set_value(1.10), run_time=3.05, rate_func=linear)
        self.play(FadeIn(question), run_time=0.80)
        self.at("on the back")
        self.play(depth.animate.set_value(1.84), phase.animate.set_value(2.15), run_time=4.45, rate_func=linear)
        self.at("why does the room")
        self.play(depth.animate.set_value(2.55), phase.animate.set_value(3.45), run_time=4.25, rate_func=linear)
        self.finish()


class S01Title(TitleCard):
    TITLE = "How Your Brain Builds a Steady World"
    LESSON = "Attention and Perceptual Organization"

    def construct(self):
        depth, phase = ValueTracker(2.55), ValueTracker(3.45)
        self.add(hallway(), always_redraw(lambda: walk_view(depth.get_value(), phase.get_value())), scope_tag(size=28))
        title = fit_text(self.TITLE, max_w=12.3, size=48, min_size=35, font=TITLE_FONT).move_to(point(-0.35, 3.30))
        self.add(title)
        self.play(depth.animate.set_value(2.79), phase.animate.set_value(4.07),
                  run_time=self.narration_s, rate_func=linear)


def mechanism_backdrop():
    return slab(12.88, 5.44, 0, -0.01, BOARD, TRIM, radius=0.14)


def camera_icon():
    return VGroup(
        slab(2.15, 1.35, 0, 0.1, WALL, TRIM, radius=0.16),
        poly([(1.07, 0.36), (1.86, 0.76), (1.86, -0.56), (1.07, -0.17)], WALL, TRIM),
        Circle(0.29, color=GREY, stroke_width=3).move_to(point(-0.2, 0.1)),
    )


def ear_icon(x, y):
    rim = bezier((-0.43, -0.14), (-1.00, 1.15), (0.85, 1.42), (0.75, 0.39), BLUE, 5)
    lobe = bezier((0.75, 0.39), (0.72, -0.22), (0.12, -0.21), (0.01, -0.60), BLUE, 5)
    base = bezier((0.01, -0.60), (-0.17, -1.17), (-0.72, -0.77), (-0.55, -0.43), BLUE, 5)
    inner = bezier((-0.27, 0.15), (-0.54, 0.82), (0.59, 0.76), (0.38, 0.21), BLUE, 3.5)
    return VGroup(rim, lobe, base, inner).shift(point(x, y))


def processing_lens(x, y):
    circle = Circle(1.10, stroke_width=4.5, color=GOLD, fill_color="#493C25", fill_opacity=1)
    folds = VGroup(
        bezier((-0.05, 0.71), (-0.76, 0.82), (-0.82, 0.14), (-0.54, 0.10), GOLD, 3.5),
        bezier((-0.54, 0.10), (-0.90, -0.21), (-0.50, -0.61), (-0.05, -0.55), GOLD, 3.5),
        bezier((0.05, 0.71), (0.76, 0.82), (0.82, 0.14), (0.54, 0.10), GOLD, 3.5),
        bezier((0.54, 0.10), (0.90, -0.21), (0.50, -0.61), (0.05, -0.55), GOLD, 3.5),
        rule((0, -0.50), (0, 0.61), GOLD, 3.5),
    )
    return VGroup(circle, folds).shift(point(x, y))


class S02SensationPerception(SpokenScene):
    def construct(self):
        room = hallway()
        far_friend = walking_friend(2.79, 16 * 4.07)
        inset = retina_inset(2.79, 16 * 4.07)
        eye = eye_shape(2.45, 1.4).move_to(point(-3.41, 1.21))
        pupil = Circle(0.26, color=BLUE, stroke_width=3.5).move_to(eye)
        receiver = VGroup(eye, pupil)
        stage, cam = mechanism_backdrop(), camera_icon().scale(1.65).shift(RIGHT * 1.5)
        speaker = ear_icon(-3.43, -0.96)
        self.add(room, far_friend, inset, scope_tag(size=28))
        self.at("your eyes do")
        self.play(FadeIn(stage), Transform(inset, receiver), run_time=1.23)
        self.bring_to_front(inset)
        self.play(GrowFromCenter(cam), run_time=1.55)
        self.at("video camera")
        self.play(FadeOut(cam, shift=RIGHT * 0.60), run_time=1.48)
        self.at("sensory receptors")
        light_value, sound_value = ValueTracker(0), ValueTracker(0)
        light = always_redraw(lambda: signal_train((-6.0, 1.21), (-4.69, 1.21), light_value.get_value(), spread=0.41, width=12))
        sound = always_redraw(lambda: signal_train((-6.0, -0.96), (-4.09, -0.96), sound_value.get_value(), spread=0.55, width=12))
        self.add(light)
        self.play(light_value.animate.set_value(1.23), run_time=2.76, rate_func=linear)
        self.at("air vibrations")
        self.play(FadeIn(speaker), light_value.animate.set_value(1.63), run_time=0.6)
        self.add(sound)
        self.play(sound_value.animate.set_value(0.92), light_value.animate.set_value(2.50), run_time=2.36, rate_func=linear)
        raw = caption("raw sensory signals", color=BLUE, size=32).move_to(point(-3.80, -3.18))
        self.play(FadeIn(raw), run_time=0.46)
        self.at("how your brain")
        lens = processing_lens(0.45, 0.04)
        bridge = VGroup(
            bezier((-2.00, 1.21), (-0.93, 1.21), (-1.44, 0.55), (-0.57, 0.51), GOLD, 5),
            bezier((-2.34, -0.96), (-1.00, -0.96), (-1.38, -0.47), (-0.60, -0.43), GOLD, 5),
        )
        self.play(Create(bridge), run_time=1.10)
        self.play(GrowFromCenter(lens), run_time=0.91)
        perception = place_label(T("perception", 34, GOLD), lens, dirs=(DOWN,), buff=0.39)
        self.play(FadeIn(perception), run_time=0.45)
        self.at("into a meaningful")
        output = Arrow(point(1.68, 0.04), point(2.53, 0.04), buff=0, color=GOLD, stroke_width=5)
        figure = person(3.86, (4.07, -1.93))
        self.play(GrowArrow(output), run_time=0.43)
        self.play(DrawBorderThenFill(figure), run_time=1.12)
        self.finish()


def feature_strokes():
    return VGroup(rule((-4.50, -1.88), (-3.75, -1.34), BLUE, 19),
                  rule((-3.56, -1.93), (-3.58, -1.23), BLUE, 19),
                  rule((-2.70, -1.28), (-2.22, -1.86), BLUE, 19))


def unfamiliar_letter():
    return VGroup(rule((-4.38, 0.72), (-3.38, 1.58), BLUE, 19),
                  rule((-3.38, 0.35), (-3.38, 1.58), BLUE, 19),
                  rule((-3.38, 1.58), (-2.40, 0.72), BLUE, 19))


def sentence(messy):
    lead = T("I packed my", 34, TEXT).move_to(point(2.68, 0.93))
    end = T("for school.", 34, TEXT).move_to(point(2.68, -1.35))
    word = T("notebook", 51, BLUE, font="Bradley Hand", weight=BOLD).move_to(point(2.68, -0.16))
    if messy:
        for i, letter in enumerate(word):
            letter.rotate((-1) ** i * (0.24 + 0.05 * (i % 3)))
            letter.shift(UP * (0.07 * ((i % 3) - 1)))
    return VGroup(lead, end), word


class S03TwoDirections(SpokenScene):
    def construct(self):
        room = hallway(with_board=False)
        board = noticeboard()
        panels = TwoPanel("bottom-up features", "top-down context", colors=(BLUE, PURPLE),
                          top=2.54, bottom=-2.55, gap=0.54, width=12.42, size=31)
        self.add(room, board)
        self.at("two directions")
        self.play(Transform(board, noticeboard(expanded=True)), run_time=1.50)
        self.play(FadeIn(panels.left_frame), FadeIn(panels.right_frame), run_time=0.63)
        strokes, letter = feature_strokes(), unfamiliar_letter()
        self.play(LaggedStart(*(Create(stroke) for stroke in strokes), lag_ratio=0.26), run_time=1.65)
        self.at("bottom up processing")
        self.play(FadeIn(panels.left_head), run_time=0.64)
        arrow = Arrow(point(-5.27, -1.7), point(-5.27, 1.15), buff=0, stroke_width=5, color=BLUE)
        self.play(GrowArrow(arrow), strokes.animate.shift(UP * 0.62), run_time=1.85)
        self.at("tracing straight lines")
        self.play(Transform(strokes, letter), run_time=2.95)
        surrounding, messy = sentence(messy=True)
        context = Arrow(point(5.23, 1.56), point(5.23, -0.35), buff=0, color=PURPLE, stroke_width=5)
        self.at("top down processing")
        self.play(FadeIn(messy), run_time=0.82)
        self.play(GrowArrow(context), FadeIn(panels.right_head), run_time=1.22)
        self.at("and context")
        self.play(FadeIn(surrounding), run_time=0.88)
        self.at("messy handwritten word")
        _, clear = sentence(messy=False)
        self.play(Transform(messy, clear), run_time=1.68)
        self.finish()


def board_world():
    return VGroup(hallway(with_board=False), noticeboard(expanded=True))


def dot_pairs():
    centers = [-3.75, 0, 3.75]
    return VGroup(*(Dot(point(x + offset, -0.02), radius=0.32, color=BLUE)
                    for x in centers for offset in (-0.49, 0.49)))


def jersey(x, y, color):
    shirt = poly([(-0.31, 0.73), (-0.76, 0.53), (-0.98, 0.06), (-0.58, -0.12),
                  (-0.47, 0.12), (-0.47, -0.68), (0.47, -0.68), (0.47, 0.12),
                  (0.58, -0.12), (0.98, 0.06), (0.76, 0.53), (0.31, 0.73),
                  (0.20, 0.51), (-0.20, 0.51)], color)
    return shirt.shift(point(x, y))


def jerseys(sorted_colors=False):
    locations = [(-2.8, 0.86), (-2.8, -0.89), (0, 0.86), (0, -0.89), (2.8, 0.86), (2.8, -0.89)]
    permutation = (0, 2, 4, 1, 3, 5) if sorted_colors else (0, 1, 2, 3, 4, 5)
    return VGroup(*(jersey(*locations[p], color) for p, color in zip(permutation, [TEAL, TEAL, TEAL, GOLD, GOLD, GOLD])))


class S04GestaltGrouping(SpokenScene):
    def construct(self):
        stage = board_world()
        patches = dot_pairs()
        paper = slab(8.2, 3.45, 0, -0.10, PAPER)
        print_text = T("SCHOOL", 104, INK, weight=BOLD).move_to(paper)
        gestalt = head("Gestalt")
        whole = head("Gestalt: whole forms")
        self.add(stage)
        self.at("to turn patches")
        self.play(LaggedStart(*(GrowFromCenter(dot) for dot in patches), lag_ratio=0.16), run_time=1.9)
        enclosure = RoundedRectangle(corner_radius=0.35, width=9.3, height=1.65,
                                     color=GOLD, stroke_width=4).move_to(patches)
        self.at("follows grouping rules")
        self.play(Create(enclosure), run_time=1.30)
        self.at("called gestalt principles")
        self.play(FadeIn(gestalt), run_time=0.75)
        self.at("gestalt means")
        self.play(swap(gestalt, whole, 0.76))
        self.play(FadeOut(patches), FadeOut(enclosure), FadeIn(paper), run_time=1.11)
        self.at("figure ground")
        self.play(FadeIn(print_text), run_time=0.54)
        fig_label = caption("figure-ground", 32, GOLD)
        bounds = SurroundingRectangle(print_text, buff=0.34, color=GOLD, corner_radius=0.13, stroke_width=6)
        self.at("separates an object")
        self.play(Create(bounds), run_time=2.00)
        self.at("dark print")
        self.play(FadeIn(fig_label), run_time=0.58)
        self.at("white page", lead=-0.72)
        self.play(FadeOut(VGroup(paper, print_text, bounds, fig_label)), run_time=0.62)
        self.play(FadeIn(patches), run_time=0.48)
        self.at("proximity groups")
        pairs = VGroup(*(RoundedRectangle(corner_radius=0.31, width=2.40, height=1.37, color=GOLD,
                                           stroke_width=4).move_to(point(x, -0.02)) for x in (-3.75, 0, 3.75)))
        self.play(LaggedStart(*(Create(pair) for pair in pairs), lag_ratio=0.31), run_time=1.38)
        proximity = caption("proximity", 32, GOLD)
        self.play(FadeIn(proximity), run_time=0.41)
        self.at("similarity groups players")
        similarity = caption("similarity", 32, GOLD)
        uniform = jerseys()
        self.play(FadeOut(pairs), Transform(patches, uniform), FadeOut(proximity), run_time=0.84)
        self.play(Transform(patches, jerseys(sorted_colors=True)), run_time=1.22)
        self.play(FadeIn(similarity), run_time=0.51)
        self.finish()


def ribbons():
    return VGroup(
        bezier((-5.08, -1.46), (-1.0, -1.86), (0.87, 2.01), (5.08, 1.51), TEAL, 29),
        bezier((-5.08, 1.51), (-0.88, 1.93), (0.98, -1.91), (5.08, -1.46), "#2A8995", 29),
    )


def incoming_summary():
    center = point(0.66, 0.11)
    ring = Circle(1.69, color=GOLD, stroke_width=6, fill_opacity=1, fill_color="#2B281E").move_to(center)
    figure = person(2.55, (0.66, -1.16))
    context = VGroup(
        Arrow(point(5.18, 1.36), point(2.28, 0.72), color=PURPLE, buff=0, stroke_width=5),
        Arrow(point(5.18, -0.99), point(2.30, -0.46), color=PURPLE, buff=0, stroke_width=5),
    )
    return ring, figure, context


class S05GestaltAndIdea(SpokenScene):
    def construct(self):
        room, board = hallway(with_board=False), noticeboard(expanded=True)
        uniforms = jerseys(sorted_colors=True)
        gestalt, similarity = head("Gestalt: whole forms"), caption("similarity", 32, GOLD)
        self.add(room, board, uniforms, gestalt, similarity)
        self.at("continuity favors")
        paths = ribbons()
        self.play(FadeOut(similarity), FadeOut(uniforms), Create(paths), run_time=1.35)
        trace = VGroup(*(curve.copy().set_stroke(GOLD, 5) for curve in paths))
        self.play(Create(trace[0]), run_time=1.12)
        self.at("crossing ribbons")
        continuity = caption("continuity", 32, GOLD)
        self.play(Create(trace[1]), FadeIn(continuity), run_time=1.52)
        ring = Circle(1.92, color=BLUE, stroke_width=9).shift(DOWN * 0.10)
        dashes = DashedVMobject(ring, num_dashes=12, dashed_ratio=0.59)
        outline = Circle(1.92, color=GOLD, stroke_width=6, stroke_opacity=0.78).move_to(ring)
        self.at("closure makes")
        rounding = ring.copy().set_stroke(TEAL, 19)
        self.play(FadeOut(trace), FadeOut(continuity), FadeOut(paths[1]),
                  Transform(paths[0], rounding), run_time=0.68)
        self.play(FadeOut(paths[0]), FadeIn(dashes), run_time=0.57)
        self.at("one complete ring")
        self.play(Create(outline), run_time=1.27)
        closure = caption("closure", 32, GOLD)
        self.play(FadeIn(closure), run_time=0.61)
        self.at("perception is")
        self.play(Transform(board, noticeboard()),
                  FadeOut(VGroup(gestalt, dashes, outline, closure)), run_time=1.25)
        result, friend, context = incoming_summary()
        self.at("your brain builds")
        self.play(GrowFromCenter(result), run_time=1.22)
        phase = ValueTracker(0)
        waves = always_redraw(lambda: signal_train((-5.36, 0.11), (-1.19, 0.11), phase.get_value(), spread=0.58))
        self.at("incoming features")
        self.add(waves)
        self.play(phase.animate.set_value(0.44), run_time=1.27, rate_func=linear)
        self.at("prior experience")
        caption_rule = head("built, not recorded")
        self.play(LaggedStart(*(GrowArrow(arrow) for arrow in context), lag_ratio=0.18),
                  phase.animate.set_value(0.82), run_time=0.7)
        self.play(FadeIn(friend), FadeIn(caption_rule), phase.animate.set_value(1.22), run_time=0.98)
        self.finish()


def top_eye(x, y, angle=0, lit=True):
    globe = Circle(0.92, fill_color="#243746", fill_opacity=1, color=TRIM, stroke_width=3)
    lens = Ellipse(width=0.5, height=0.28, color=BLUE, stroke_width=3,
                   fill_color=BLUE, fill_opacity=0.30).move_to(point(0, 0.66))
    retina = Arc(radius=0.74, start_angle=PI + 0.40, angle=PI - 0.80, color=BLUE, stroke_width=6,
                 stroke_opacity=1 if lit else 0)
    return VGroup(globe, lens, retina).rotate(angle, about_point=ORIGIN).shift(point(x, y))


def notebook(x, y, scale=1):
    cover = slab(1.09, 1.38, 0, 0, "#2D8B91", TEAL, radius=0.06)
    spine = rule((-0.34, 0.64), (-0.34, -0.64), "#A6E5E3", 2.6)
    lines = VGroup(*(rule((-0.16, dy), (0.33, dy), "#A6E5E3", 2.25) for dy in (0.25, 0.04, -0.17)))
    return VGroup(cover, spine, lines).scale(scale).move_to(point(x, y))


def notebook_sight_lines(eyes, book):
    x, bottom, _ = book.get_bottom()
    return VGroup(*(rule(eye[1].get_center()[:2], (x + offset, bottom), BLUE, 3.5)
                    for eye, offset in zip(eyes, (-0.22, 0.22))))


def overhead():
    stage = mechanism_backdrop()
    axis = VGroup(
        poly([(-3.40, 2.67), (3.40, 2.67), (4.95, -2.71), (-4.95, -2.71)], "#293745"),
        poly([(-3.40, 2.67), (-2.88, 2.67), (-4.19, -2.71), (-4.95, -2.71)], WALL_LIT),
        poly([(2.88, 2.67), (3.40, 2.67), (4.95, -2.71), (4.19, -2.71)], WALL_LIT),
        slab(2.45, 0.22, 0, 2.18, "#A2AEBB"),
    )
    return VGroup(stage, axis)


def view_down_hall():
    """The far passage is the same in both views; the near book shifts against it."""
    return VGroup(
        poly([(-2.60, -1.72), (-0.78, -0.52), (0.78, -0.52), (2.60, -1.72)], FLOOR),
        poly([(-2.60, -1.72), (-2.60, 1.68), (-0.78, 0.82), (-0.78, -0.52)], WALL_LIT),
        poly([(2.60, -1.72), (2.60, 1.68), (0.78, 0.82), (0.78, -0.52)], WALL),
        poly([(-2.60, 1.68), (-0.78, 0.82), (0.78, 0.82), (2.60, 1.68)], CEILING),
        slab(1.56, 1.34, 0, 0.15, "#ADB8C3"),
    )


class S06BinocularDepth(SpokenScene):
    def construct(self):
        ring, figure, context = incoming_summary()
        room, stage = hallway(), overhead()
        prior = head("built, not recorded")
        rays = signal_train((-5.36, 0.11), (-1.19, 0.11), 1.22, spread=0.58)
        self.add(room, ring, figure, context, prior, rays)
        self.at("light forms")
        self.play(FadeOut(VGroup(prior, ring, figure, context, rays)), FadeIn(stage), run_time=0.68)
        eye_x, eye_y = 2.46, -1.30
        eyes = VGroup(*(top_eye(x, eye_y) for x in (-eye_x, eye_x)))
        for eye in eyes:
            eye[2].set_stroke(opacity=0)
        scope = scope_tag(size=28)
        self.play(FadeIn(eyes), FadeIn(scope), run_time=0.62)
        beams = VGroup(*(Arrow(point(x, 0.83), point(x, -0.49), buff=0, color=BLUE, stroke_width=4.8)
                         for x in (-eye_x, eye_x)))
        self.play(LaggedStart(*(GrowArrow(ray) for ray in beams), lag_ratio=0.16), run_time=0.71)
        self.at("on your retina")
        retinas = VGroup(*(eye[2] for eye in eyes))
        self.play(LaggedStart(*(arc.animate.set_stroke(opacity=1) for arc in retinas), lag_ratio=0.42), run_time=1.52)
        retina_label = head("retina: 2D image", BLUE)
        self.play(FadeIn(retina_label), run_time=0.64)
        self.at("at the back")
        inner_rays = VGroup(*(rule((x, -0.56), (x, -1.99), BLUE, 5) for x in (-eye_x, eye_x)))
        self.play(LaggedStart(*(Create(ray) for ray in inner_rays), lag_ratio=0.20), run_time=1.46)
        self.at("depth cues help")
        book = notebook(0, 1.06).set_z_index(1)
        self.play(FadeOut(VGroup(beams, inner_rays, retina_label)), FadeIn(book), run_time=0.79)
        sight = notebook_sight_lines(eyes, book)
        self.play(LaggedStart(*(Create(ray) for ray in sight), lag_ratio=0.27), run_time=1.62)
        self.at("eyes sit apart")
        compare = TwoPanel("left eye", "right eye", colors=(BLUE, BLUE), top=2.70, bottom=-2.72, size=31)
        behind = mechanism_backdrop().set_z_index(1)
        compare.set_z_index(1)
        views = VGroup(*(compare.put(view_down_hall(), side) for side in ("left", "right"))).set_z_index(2)
        books = VGroup(*(notebook(v.get_x() + offset, -0.68, 1.20)
                         for v, offset in zip(views, (1.07, -1.07)))).set_z_index(3)
        self.play(FadeIn(behind), FadeIn(compare), FadeIn(views), run_time=1.38)
        self.at("slightly different views")
        self.play(LaggedStart(*(GrowFromCenter(item) for item in books), lag_ratio=0.56), run_time=1.41)
        reticles = VGroup(*(SurroundingRectangle(item, buff=0.19, color=GOLD, stroke_width=4.5) for item in books))
        reticles.set_z_index(4)
        self.at("comparing them")
        self.play(LaggedStart(*(Create(mark) for mark in reticles), lag_ratio=0.24), run_time=0.96)
        disparity = head("binocular disparity")
        self.at("binocular disparity")
        self.play(FadeIn(disparity), run_time=0.59)
        self.at("how far your eyes")
        self.play(FadeOut(VGroup(behind, compare, views, books, reticles, disparity)), run_time=0.69)
        angle = 0.81
        marks = VGroup(*(Arc(radius=1.15, start_angle=PI / 2, angle=sign * angle,
                              arc_center=point(x, eye_y), color=GOLD, stroke_width=6)
                         for x, sign in [(-eye_x, -1), (eye_x, 1)]))
        left, right = eyes
        self.play(Rotate(left, -angle, about_point=point(-eye_x, eye_y)),
                  Rotate(right, angle, about_point=point(eye_x, eye_y)),
                  UpdateFromFunc(sight, lambda rays: rays.become(notebook_sight_lines(eyes, book))),
                  Create(marks), run_time=2.0)
        self.at("called convergence")
        self.play(FadeIn(head("convergence")), run_time=0.59)
        self.finish()


def observer_eyes():
    eyes = VGroup()
    for x in (-5.15, -2.65):
        shell = eye_shape(2.04, 1.16).set_fill("#687E91", 1).move_to(point(x, -1.72))
        center = Circle(0.29, color=BLUE, stroke_width=3, fill_color=BLUE, fill_opacity=1).move_to(shell)
        pupil = Dot(radius=0.11, color=BG).move_to(shell)
        eyes.add(VGroup(shell, center, pupil))
    return eyes


def eye_cover():
    return slab(2.11, 1.24, -5.15, -1.72, "#151D29", GREY, radius=0.18)


def prediction_card():
    card = question_card("One eye closed: depth gone?", ["○   flat wall", "○   still has depth"],
                         y=3.30, size=42, chip_size=31)
    for option in card.chips:
        option[0].set_fill("#3A4453", 1)
    card.chips.next_to(point(-0.50, -2.83), DOWN, buff=0)
    return card


class S07PredictOneEye(SpokenScene):
    def construct(self):
        room, stage = hallway(), overhead()
        eyes = observer_eyes()
        overhead_eyes = VGroup(top_eye(-2.46, -1.30, -0.81), top_eye(2.46, -1.30, 0.81))
        convergence = head("convergence")
        scope = scope_tag(size=28)
        arcs = VGroup(*(Arc(radius=1.15, start_angle=PI / 2, angle=sign * 0.81,
                            arc_center=point(x, -1.30), color=GOLD, stroke_width=6)
                       for x, sign in [(-2.46, -1), (2.46, 1)]))
        book = notebook(0, 1.06).set_z_index(1)
        sight = notebook_sight_lines(overhead_eyes, book)
        self.add(room, stage, overhead_eyes, sight, arcs, book, convergence, scope)
        self.at("now imagine covering")
        self.play(FadeOut(VGroup(stage, overhead_eyes, sight, arcs, book, convergence)), FadeIn(eyes), run_time=1.22)
        cover = eye_cover().shift(UP * 1.05)
        self.play(FadeIn(cover), run_time=0.56)
        self.at("looking down that same")
        left_pupil, right_pupil = (eye[2].get_center()[:2] for eye in eyes)
        beams = VGroup(
            bezier((1.01, 0.50), (-0.9, 0.40), (-3.55, -0.45), left_pupil, BLUE, 14),
            bezier((1.75, 0.50), (1.00, 0.40), (-1.65, -0.38), right_pupil, BLUE, 14),
        )
        self.play(LaggedStart(*(Create(ray) for ray in beams), lag_ratio=0.26),
                  cover.animate.shift(DOWN * 0.55), run_time=2.84)
        self.at("those cues need")
        self.play(cover.animate.shift(DOWN * 0.50), Uncreate(beams[0]), run_time=2.16)
        self.play(Uncreate(beams[1]), run_time=1.38)
        self.at("without them")
        card = prediction_card()
        self.play(FadeIn(card.question), run_time=1.03)
        self.play(FadeIn(card.chips[0]), run_time=1.14)
        self.at("or can one eye")
        self.play(FadeIn(card.chips[1]), run_time=3.05, rate_func=linear)
        self.finish()


class S08PredictPause(NarratedScene):
    def construct(self):
        self.add(hallway(), observer_eyes(), eye_cover(), scope_tag(size=28), prediction_card())
        self.wait(self.narration_s)


def locker(distance, foreground_x):
    feet = perspective(distance, (foreground_x, -2.57))
    panel = slab(1.65, 3.50, 0, 1.75, "#296F76", TEAL, radius=0.08)
    inset = slab(1.28, 3.12, 0, 1.75, "#35878E", "#59B9BD", radius=0.06)
    vents = VGroup(*(rule((-0.36, y), (0.36, y), "#B9E4E2", 3.5) for y in (2.97, 2.77, 2.57)))
    handle = rule((0.37, 1.92), (0.37, 1.42), "#B9E4E2", 4)
    return VGroup(panel, inset, vents, handle).scale(1 / distance, about_point=ORIGIN).shift(feet)


def window_view():
    background = slab(11.84, 4.72, 0, 0, "#ABBBC9", GREY)
    hills = VGroup(
        poly([(-3.9, -1.39), (-2.67, 0.01), (-1.69, 0.98), (-0.87, 1.25), (0.05, 0.83),
              (1.23, -0.34), (2.98, -1.39)], "#597B89"),
        poly([(-1.13, -1.39), (0.35, -0.75), (1.85, 0.67), (2.47, 0.92), (3.29, 0.54),
              (4.61, -0.69), (5.42, -1.39)], "#416571"),
    )
    land = slab(11.83, 0.98, 0, -1.87, "#8295A0")
    poles = VGroup(*(VGroup(slab(0.16, 4.18, x, 0, "#2C3949"),
                             slab(0.77, 0.14, x + 0.30, 1.72, "#2C3949"))
                     for x in (-0.45, 2.12, 4.70)))
    trim = RoundedRectangle(corner_radius=0.13, width=11.92, height=4.80,
                            color=TRIM, stroke_width=5)
    return background, hills, land, poles, trim


class S09MonocularReveal(SpokenScene):
    def construct(self):
        room, eyes, cover, card = hallway(), observer_eyes(), eye_cover(), prediction_card()
        scope = scope_tag(size=28)
        self.add(room, eyes, cover, card, scope)
        answer = chip("✓   still has depth", GOLD, 31, pad=0.22, fill_opacity=1).move_to(card.chips[1])
        answer[1].set_color(BG)
        self.at("one eye can")
        self.remove(card.chips[1])
        self.add(answer)
        self.at("those one eye signals")
        title = head("monocular cues: one eye")
        self.play(FadeOut(VGroup(card.chips[0], answer, eyes, cover)), swap(card.question, title, 0.94), run_time=0.94)
        self.at("are called monocular")
        front = locker(1.05, 3.60)
        self.play(FadeIn(front, shift=RIGHT * 0.36), run_time=1.64)
        self.at("a nearer locker")
        front_edge = front[0].get_right()[0]
        doorway_edge = rule((front_edge + 0.08, -1.95), (front_edge + 0.08, 1.0), GOLD, 5)
        overlap = caption("overlap", 32, GOLD)
        self.play(Create(doorway_edge), run_time=0.82)
        self.at("overlaps a doorway")
        self.play(FadeIn(overlap), run_time=0.55)
        self.wait(1.0)
        self.play(FadeOut(doorway_edge), FadeOut(front), FadeOut(overlap), run_time=0.82)
        self.at("parallel hallway walls")
        left_x, right_x, floor_y, _ = PORTAL
        rear_wall_scale = (right_x - left_x) / 13.1
        meeting_point = ((left_x + 6.55 * rear_wall_scale) / (1 - rear_wall_scale),
                         (floor_y + 2.74 * rear_wall_scale) / (1 - rear_wall_scale))
        guides = VGroup(*(rule(source, meeting_point, GOLD, 5)
                          for source in ((-6.55, -2.74), (6.55, -2.74))))
        self.play(LaggedStart(*(Create(line) for line in guides), lag_ratio=0.21), run_time=2.23)
        self.at("linear perspective")
        linear_label = caption("linear perspective", 32, GOLD)
        focus = Circle(radius=0.19, color=GOLD, stroke_width=4).move_to(point(*meeting_point))
        self.play(Create(focus), FadeIn(linear_label), run_time=0.74)
        self.wait(0.8)
        self.play(FadeOut(VGroup(focus, guides, linear_label)), run_time=0.66)
        self.at("of 2")
        near, far = locker(1.11, -1.12), locker(2.76, 4.12)
        self.play(LaggedStart(FadeIn(near), FadeIn(far), lag_ratio=0.32), run_time=1.45)
        self.at("the smaller image")
        sizes = VGroup(*(Brace(item, direction=direction, color=GOLD, buff=0.13)
                         for item, direction in [(near, LEFT), (far, RIGHT)]))
        self.play(LaggedStart(*(GrowFromCenter(brace) for brace in sizes), lag_ratio=0.36), run_time=1.22)
        relative = caption("relative size", 32, GOLD)
        self.play(FadeIn(relative), run_time=0.69)
        self.at("as you move")
        bg, hills, land, poles, trim = window_view()
        self.play(FadeOut(VGroup(near, far, sizes, relative)), FadeIn(VGroup(bg, hills, land, poles, trim)), run_time=0.81)
        self.at("nearby poles pass")
        parallax = caption("motion parallax", 32, GOLD)
        self.play(poles.animate.shift(LEFT * 4.54), hills.animate.shift(LEFT * 0.54), FadeIn(parallax),
                  run_time=2.94, rate_func=linear)
        self.finish()


def height_indicator():
    return VGroup(rule((4.53, 1.34), (4.53, -2.26), TEAL, 8),
                  rule((4.17, 1.34), (4.89, 1.34), TEAL, 5),
                  rule((4.17, -2.26), (4.89, -2.26), TEAL, 5))


def depth_indicator(distance):
    a = perspective(1.11, (-0.46, -2.43)) + point(0.13, -0.28)
    b = perspective(distance, (-0.46, -2.43)) + point(0.13, -0.28)
    start, end = a[:2], b[:2]
    return VGroup(rule(start, end, GOLD, 5),
                  rule((a[0] - 0.25, a[1]), (a[0] + 0.25, a[1]), GOLD, 5),
                  rule((b[0] - 0.25, b[1]), (b[0] + 0.25, b[1]), GOLD, 5))


DESK_CORNERS = [(-5.35, -2.55), (-5.35, 2.31), (5.35, 2.31), (5.35, -2.55)]
SHEET_CORNERS = [(-2.68, -1.78), (-1.87, 1.84), (2.69, 1.84), (1.88, -1.78)]


def paper_desk():
    return VGroup(poly(DESK_CORNERS, "#929EAB"), poly(SHEET_CORNERS, PAPER))


def cloud_shadow(edge):
    """Clip the moving edge of one shadow against both surfaces."""
    shaded = VGroup()
    for vertices, color in [(DESK_CORNERS, "#4F5D70"), (SHEET_CORNERS, "#AFB8C4")]:
        clipped = []
        for a, b in zip(vertices[-1:] + vertices[:-1], vertices):
            a_side, b_side = a[0] + 0.36 * a[1] - edge, b[0] + 0.36 * b[1] - edge
            if a_side * b_side < 0:
                clipped.append(tuple(interpolate(np.array(a), np.array(b), a_side / (a_side - b_side))))
            if b_side <= 0:
                clipped.append(b)
        if len(clipped) >= 3:
            shaded.add(poly(clipped, color))
    return shaded


class S10PerceptualConstancy(SpokenScene):
    def construct(self):
        room = hallway()
        depth, phase = ValueTracker(1.01), ValueTracker(0.12)
        view = always_redraw(lambda: walk_view(depth.get_value(), phase.get_value()))
        scope = scope_tag(size=28)
        self.add(room, view, scope)
        self.at("your brain can")
        self.play(depth.animate.set_value(1.35), phase.animate.set_value(1.53), run_time=3.82, rate_func=linear)
        measure = always_redraw(lambda: depth_indicator(depth.get_value()))
        self.add(measure)
        self.at("perceptual constancy means")
        badge = head("perceptual constancy")
        height = height_indicator()
        self.play(FadeIn(badge), Create(height), depth.animate.set_value(1.49), phase.animate.set_value(1.88), run_time=1.27)
        self.play(depth.animate.set_value(1.86), phase.animate.set_value(3.28), run_time=4.59, rate_func=linear)
        self.at("as your friend walks")
        self.play(depth.animate.set_value(2.12), phase.animate.set_value(4.04), run_time=1.65, rate_func=linear)
        self.at("depth cues keep")
        size_label = caption("size constancy", 32, GOLD).move_to(point(2.82, -3.16))
        self.play(FadeIn(size_label), depth.animate.set_value(2.43), phase.animate.set_value(4.85),
                  run_time=1.84, rate_func=linear)
        self.at("their image shrinks")
        self.play(depth.animate.set_value(2.82), phase.animate.set_value(5.68), run_time=1.47, rate_func=linear)
        view.clear_updaters()
        measure.clear_updaters()
        study = paper_desk()
        self.play(FadeOut(VGroup(view, measure, height, size_label)), FadeIn(study), run_time=0.80)
        self.at("shaded paper")
        edge = ValueTracker(-5.55)
        shadow = always_redraw(lambda: cloud_shadow(edge.get_value()))
        self.add(shadow)
        self.play(edge.animate.set_value(0.1), run_time=0.66, rate_func=linear)
        self.at("still looks white")
        paper_trace = study[1].copy().set_fill(opacity=0).set_stroke(GOLD, 4)
        self.play(edge.animate.set_value(5.9), Create(paper_trace), FadeIn(caption("still looks white", 32, GOLD)),
                  run_time=1.48, rate_func=linear)
        self.finish()


def lunch_table(x, y, size):
    people = VGroup(*(person(0.76, (px, py), color=TRIM)
                      for px, py in [(-0.58, 0.24), (0.02, 0.37), (0.58, 0.25)]))
    table = Ellipse(width=1.93, height=0.65, fill_color=WALL_LIT, fill_opacity=1, color=TRIM, stroke_width=1.5)
    near = VGroup(*(person(0.78, (px, -0.48), color=WALL)
                    for px in (-0.65, 0.65)))
    return VGroup(people, table, near).scale(size, about_point=ORIGIN).shift(point(x, y))


def cafeteria_tables():
    return VGroup(lunch_table(0.61, 0.79, 0.42), lunch_table(1.64, 0.76, 0.48),
                  lunch_table(2.14, 0.08, 0.46), lunch_table(0.67, -0.22, 0.48))


def classroom_door(theta):
    """Project the swinging outer edge around the fixed vertical hinge."""
    hinge_bottom, hinge_top = (5.27, -2.04), (5.27, 1.71)
    foreshorten = np.cos(theta)
    depth = np.sin(theta)
    x = hinge_bottom[0] - 1.59 * foreshorten
    lower = hinge_bottom[1] + 0.73 * foreshorten + 0.84 * depth
    upper = hinge_top[1] - 0.27 * foreshorten + 0.20 * depth
    handle_x = interpolate(x, hinge_bottom[0], 0.35)
    return VGroup(poly([hinge_bottom, hinge_top, (x, upper), (x, lower)], "#687789", TRIM),
                  rule((handle_x, lower + 0.76), (handle_x + 0.33 * foreshorten, lower + 0.70), TEXT, 4.2))


def cafeteria_interior():
    """The same four tables after looking through the far opening."""
    room = VGroup(
        slab(12.88, 5.43, 0, 0, "#73808F", TRIM, radius=0.10),
        slab(12.82, 2.19, 0, -1.59, "#404B5B"),
        slab(9.0, 2.36, 0, 1.35, "#A8B5C4"),
        slab(8.68, 2.04, 0, 1.35, "#CBD6DE"),
        rule((0, 0.24), (0, 2.36), "#A8B5C4", 5),
    )
    tables = VGroup(lunch_table(-3.32, 1.04, 1.21), lunch_table(2.61, 0.99, 1.44),
                    lunch_table(4.29, -1.19, 1.64), lunch_table(-3.27, -1.40, 1.70))
    return room, tables


class S11Handoff(SpokenScene):
    def construct(self):
        room, scope = hallway(), scope_tag(size=28)
        depth, phase = ValueTracker(2.82), ValueTracker(5.68)
        incoming = always_redraw(lambda: walk_view(depth.get_value(), phase.get_value()))
        self.add(room, incoming, scope)
        self.at("your eyes deliver")
        self.play(phase.animate.set_value(6.90), depth.animate.set_value(3.12), run_time=3.02, rate_func=linear)
        self.at("yet your brain constructs")
        tables = cafeteria_tables()
        wave = ValueTracker(0)
        friend = always_redraw(lambda: person(1.70, (1.18, -0.70), wave=wave.get_value()))
        incoming.clear_updaters()
        self.play(FadeOut(incoming), FadeIn(tables), run_time=1.16)
        self.add(friend)
        self.play(wave.animate.set_value(TAU * 1.5), run_time=2.61, rate_func=linear)
        friend.clear_updaters()
        self.at("next test your")
        angle = ValueTracker(0)
        door = always_redraw(lambda: classroom_door(angle.get_value()))
        self.remove(room)
        room, board = hallway(with_board=False, with_door=False), noticeboard()
        self.add(room, board, tables, friend, door)
        self.play(angle.animate.set_value(0.54), run_time=2.39)
        self.at("classroom door")
        question = T("?", 77, GOLD, weight=BOLD).move_to(point(5.95, 0.37))
        self.play(angle.animate.set_value(1.12), run_time=1.30)
        self.play(FadeIn(question), run_time=0.55)
        self.at("then see what happens")
        inside, seats = cafeteria_interior()
        enlarged_friend = person(3.25, (0.17, -1.73), wave=TAU * 1.5)
        door.clear_updaters()
        self.play(FadeOut(VGroup(question, door, tables, board)), FadeIn(inside), run_time=0.81)
        self.bring_to_front(friend)
        self.play(Transform(friend, enlarged_friend), FadeIn(seats), run_time=1.00)
        sound = ValueTracker(0)
        voices = VGroup()
        for x, y in [(-3.38, 0.94), (2.84, 0.81), (4.47, -0.80), (-3.17, -1.48)]:
            waves = always_redraw(lambda x=x, y=y: signal_train((x, y), (x + 0.24, min(y + 1.8, 1.90)),
                                                               sound.get_value() * (0.96 + x * 0.035),
                                                               count=3, spread=0.68, width=12))
            voices.add(waves)
        self.at("sights and voices")
        self.add(voices)
        self.play(sound.animate.set_value(2.08), run_time=3.55, rate_func=linear)
        self.finish()


class S12End(EndCard):
    LINE = "Your brain turns shifting sensory signals into a steady perceived world."
