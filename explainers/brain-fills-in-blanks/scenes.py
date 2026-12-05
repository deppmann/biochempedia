"""Schematic teaching film timed to the supplied Kokoro narration.

Colour map: CYAN/BLUE = incoming light, receptors and their signals.
GREY = eye, retina, nerve and brain. CORAL/RED = receptor-free blind spot.
GOLD = context and expectations. GREEN = cylinder and measuring tools.
White = card stock and perceived image. Black = printed ink.
"""
from bp_parts import *
from bp_style import EndCard

PAPER = "#F8F9F6"
INK = "#10151C"
SLATE = "#333D4C"
NERVE = "#AEB9C9"
CYAN, CORAL = BLUE, RED

CARD_FAR, CARD_NEAR = -5.05, -3.47
EYE_Y, RX, RY = 0.45, 1.63, 2.14
LENS = np.array([-1.24, EYE_Y, 0])
DOT_DX, DOT_DY = 0.63, 0.77
QUESTION = "Which gives more light?"


def point(x, y):
    return np.array([x, y, 0.0])


def plate(width, height, center, fill, border, radius=0.15):
    return RoundedRectangle(
        width=width, height=height, corner_radius=radius, stroke_color=border,
        stroke_width=2.6, fill_color=fill, fill_opacity=1,
    ).move_to(center)


def marks(x, y, spread=0.64, lift=DOT_DY, scale=1):
    cross_at = point(x - spread, y)
    arm = 0.19 * scale
    cross = VGroup(*[
        Line(cross_at - axis * arm, cross_at + axis * arm, color=INK, stroke_width=5 * scale)
        for axis in (RIGHT, UP)
    ])
    dot = Dot(point(x + spread, y + lift), radius=0.135 * scale, color=INK)
    return VGroup(cross, dot)


def stimulus_card(x=CARD_FAR):
    card = plate(2.62, 4.80, point(x, EYE_Y), PAPER, GREY)
    ink = marks(x, EYE_Y, spread=DOT_DX)
    group = VGroup(card, ink)
    group.paper, group.cross, group.dot = card, *ink
    return group


def perceived_view(state="filled", enlarged=False):
    y = -1.46
    panel = plate(3.20, 2.44, point(4.56, y), PAPER, NERVE)
    ink = marks(4.56, y - 0.18, spread=0.62, lift=0.52, scale=0.90)
    result = VGroup(panel, ink[0])
    result.cross, result.dot = ink
    if state == "dot":
        result.add(result.dot)
    if enlarged:
        result.scale(1.15, about_point=panel.get_center())
    return result


def retina_pt(theta, fraction=1):
    return point(fraction * RX * np.cos(theta), EYE_Y + fraction * RY * np.sin(theta))


def dot_intercept(card_x):
    """Intersect the inverted ray through the lens centre with the rear retina ellipse."""
    m = -DOT_DY / (LENS[0] - card_x - DOT_DX)
    a = 1 / (0.91 * RX) ** 2 + m ** 2 / (0.91 * RY) ** 2
    b = -2 * m ** 2 * LENS[0] / (0.91 * RY) ** 2
    c = (m * LENS[0] / (0.91 * RY)) ** 2 - 1
    x = (-b + np.sqrt(b * b - 4 * a * c)) / (2 * a)
    return point(x, EYE_Y + m * (x - LENS[0]))


BLIND_POINT = dot_intercept(CARD_NEAR)
BLIND_ANGLE = np.arctan2((BLIND_POINT[1] - EYE_Y) / RY, BLIND_POINT[0] / RX)


def retina_arc(start, end, fraction, color, width):
    angles = np.linspace(start, end, max(5, int(abs(end - start) / 0.025)))
    return path_line([retina_pt(t, fraction) for t in angles], color=color, width=width)


def retinal_band(start, end):
    angles = np.linspace(start, end, 55)
    vertices = [retina_pt(t, 0.96) for t in angles]
    vertices += [retina_pt(t, 0.83) for t in reversed(angles)]
    return Polygon(*vertices, stroke_width=0, fill_color=NERVE, fill_opacity=1)


def path_line(vertices, color=CYAN, width=4.5, opacity=1):
    line = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
    return line.set_points_as_corners(vertices)


def eye_picture():
    shell = Ellipse(width=2 * RX, height=2 * RY, color=GREY, stroke_width=4.5,
                    fill_color=SLATE, fill_opacity=1).move_to(point(0, EYE_Y))
    lens = Ellipse(width=0.39, height=1.65, color=NERVE, stroke_width=2.8,
                  fill_color=GREY, fill_opacity=0.35).move_to(LENS)
    retina = retina_arc(-1.25, 1.19, 0.94, NERVE, 5.5)
    angles = [t for t in np.arange(-1.15, 1.16, 0.115) if abs(t - BLIND_ANGLE) > 0.19]
    receptors = VGroup(*[Dot(retina_pt(t, 0.86), radius=0.062, color=CYAN) for t in angles])
    exit_point = retina_pt(BLIND_ANGLE, 1.01)
    nerve_end = exit_point + point(0.95, -0.29)
    bundle = []
    for theta, offset in ((0.94, 0.16), (0.41, 0.06), (-0.15, -0.06), (-1.12, -0.16)):
        fiber = retina_arc(theta, BLIND_ANGLE, 0.97, GREY, 2.3)
        fiber.add_line_to(nerve_end + UP * offset)
        bundle.append(fiber)
    patch = retina_arc(BLIND_ANGLE - 0.13, BLIND_ANGLE + 0.13, 0.91, CORAL, 8)
    eye = VGroup(shell, lens, retina, receptors, VGroup(*bundle), patch)
    eye.shell, eye.lens, eye.retina, eye.receptors, eye.nerve, eye.patch = eye
    return eye


def brain_picture():
    center = point(4.40, 1.42)
    # Overlapping lobes are unioned for a single, anatomically unlocalized silhouette.
    lobes = [
        Ellipse(width=w, height=h).move_to(center + point(x, y))
        for x, y, w, h in ((-0.52, 0.04, 2.02, 1.68), (0.34, 0.18, 1.93, 1.82),
                           (0.87, -0.16, 1.32, 1.23), (-0.25, -0.46, 1.46, 0.93))
    ]
    silhouette = Union(*lobes, stroke_color=GREY, stroke_width=4,
                       fill_color=SLATE, fill_opacity=1)
    return silhouette


def cable(eye, color=GREY, opacity=1, width=4.5):
    start = eye.nerve[1].get_end()
    return CubicBezier(start, point(2.62, -1.10), point(2.04, 0.76), point(3.51, 1.32),
                       stroke_color=color, stroke_width=width, stroke_opacity=opacity)


def nearby_receptor(eye):
    return min(eye.receptors, key=lambda d: np.linalg.norm(d.get_center() - BLIND_POINT)).get_center()


def receptor_ray(eye):
    receptor = nearby_receptor(eye)
    x = -4.8
    y = EYE_Y - (receptor[1] - EYE_Y) * (LENS[0] - x) / (receptor[0] - LENS[0])
    return path_line([point(x, y), LENS, receptor], width=5.5)


def neural_signal(eye):
    route = cable(eye, color=CYAN, width=8)
    entry = path_line([nearby_receptor(eye), route.get_start()], width=8)
    end = route.get_end()
    delivery = path_line([end, point(3.84, 1.42)], width=8)
    return VGroup(entry, route, delivery)


def brain_world(eye):
    return VGroup(cable(eye), brain_picture())


def eye_rays(x, include_cross=False):
    dot = path_line([point(x + DOT_DX, EYE_Y + DOT_DY), LENS, dot_intercept(x)])
    if include_cross:
        cross = path_line([point(x - DOT_DX, EYE_Y), LENS, retina_pt(0, 0.91)], opacity=0.60)
        return VGroup(cross, dot)
    return VGroup(dot)


def carry_card(track, include_cross=False):
    card = stimulus_card(track.get_value())
    add_rays = always_redraw(lambda: eye_rays(track.get_value(), include_cross))
    card.add_updater(lambda m: m.set_x(track.get_value()))
    return card, add_rays


def closed_eye():
    center = point(-4.97, -2.77)
    lid = plate(1.80, 0.86, center, SLATE, GREY)
    left, right = center + LEFT * 0.49, center + RIGHT * 0.49
    lower = ArcBetweenPoints(left, right, angle=0.73, color=TEXT, stroke_width=3)
    upper = ArcBetweenPoints(left, right, angle=-0.73, color=TEXT, stroke_width=3)
    pupil = Dot(center, radius=0.13, color=GREY)
    return lid, lower, upper, pupil


def locator(center, color=CYAN, radius=0.32):
    return Circle(radius=radius, stroke_color=color, stroke_width=4).move_to(center)


def diagram_tag():
    return scope_tag(size=28, color=TEXT)


def flash(path, width, color=CYAN, time_width=0.53):
    return ShowPassingFlash(path.copy().set_stroke(color=color, width=width), time_width=time_width)


class S00Hook(SpokenScene):
    def construct(self):
        track = ValueTracker(CARD_FAR)
        card = stimulus_card()
        eye = eye_picture()
        self.add(card, eye, diagram_tag())

        self.at("why does this dot")
        ring = locator(card.dot.get_center(), radius=0.32)
        self.play(card.animate.scale(1.13, about_point=card.dot.get_center()),
                  Create(ring), run_time=1.37)
        self.play(FadeOut(ring), run_time=0.46)

        self.at("its ink stays")
        lid, lower, upper, pupil = closed_eye()
        inset = VGroup(lid, lower, upper, pupil).scale(1.43)
        self.play(card.animate.scale(1 / 1.13, about_point=card.dot.get_center()),
                  FadeIn(inset), run_time=0.73)
        self.play(Transform(upper, lower.copy()), FadeOut(pupil), run_time=0.80)

        self.at("every healthy eye")
        self.play(FadeOut(VGroup(lid, lower, upper)), eye.patch.animate.set_stroke(width=20),
                  eye.shell.animate.set_fill("#495665"), run_time=1.43)
        self.at("zero light sensors")
        self.play(eye.patch.animate.set_stroke(width=8), eye.shell.animate.set_fill(SLATE), run_time=1.49)

        self.at("watch what happens")
        incoming = eye_rays(CARD_FAR)[0]
        self.play(Create(incoming), run_time=1.09)
        self.remove(incoming, card)
        card, rays = carry_card(track)
        self.add(card, rays)
        self.at("light from the dot")
        self.play(track.animate.set_value(CARD_NEAR), run_time=2.69)
        self.play(flash(eye.patch, 17, CORAL, 0.68), run_time=0.80)
        self.finish()


class S01Title(TitleCard):
    LESSON = "When the Brain Fills in the Blanks"
    TITLE = "How Your Brain Completes What You See"

    def construct(self):
        eye = eye_picture()
        ray = eye_rays(CARD_NEAR)[0]
        heading = fit_text(self.TITLE, size=42, min_size=36, font=TITLE_FONT,
                           max_w=12.4).move_to(UP * 3.33)
        self.add(stimulus_card(CARD_NEAR), eye, ray, heading, diagram_tag())
        self.play(flash(ray, 9), eye.patch.animate.set_stroke(width=13), run_time=1.2)
        self.play(eye.patch.animate.set_stroke(width=8), run_time=0.8)


class S02RetinaBlindspot(SpokenScene):
    def construct(self):
        eye = eye_picture()
        card = stimulus_card(CARD_NEAR)
        ray = eye_rays(CARD_NEAR)
        self.add(card, eye, ray, diagram_tag())

        def zoom(picture):
            return picture.scale(1.37, about_point=point(0, EYE_Y)).shift(point(-1.44, -0.22))

        self.at("at the back")
        self.play(FadeOut(card), FadeOut(ray), Transform(eye, zoom(eye_picture())), run_time=0.94)
        retina, receptors, nerve, patch = eye.retina, eye.receptors, eye.nerve, eye.patch
        tissue = zoom(retinal_band(-1.25, 1.19)).set_fill(NERVE, opacity=0.45)
        self.play(FadeIn(tissue), retina.animate.set_stroke(TEXT, width=8.5), run_time=0.48)
        self.bring_to_front(retina, receptors, nerve, patch)

        self.at("the retina")
        retina_name = place_label(T("retina", 35), retina, dirs=(RIGHT,), buff=0.65)
        self.play(FadeIn(retina_name), run_time=0.43)
        self.at("a thin layer")
        self.play(flash(retina, 15, TEXT), run_time=2.18)

        self.at("it contains sensory")
        self.play(FadeOut(retina_name), FadeOut(tissue), retina.animate.set_stroke(NERVE, width=5.5),
                  run_time=0.45)
        self.play(LaggedStart(*[d.animate.scale(1.5) for d in receptors], lag_ratio=0.09), run_time=1.18)
        self.at("cells that detect")
        receptor_name = place_label(T("light receptors", 33, CYAN), receptors, dirs=(RIGHT,), buff=0.61)
        self.play(FadeIn(receptor_name), run_time=0.44)
        light = VGroup(*[
            Line(eye.lens.get_center(), receptors[j].get_center(), color=CYAN, stroke_width=5.5)
            for j in (2, 8)
        ])
        self.play(LaggedStart(*[flash(ray, 13) for ray in light], lag_ratio=0.45),
                  LaggedStart(*[d.animate.set_fill("#C0F7FF") for d in receptors], lag_ratio=0.10),
                  run_time=1.99)

        self.at("nerve fibers gather")
        self.play(FadeOut(receptor_name), receptors.animate.set_color(CYAN), run_time=0.40)
        self.play(LaggedStart(*[flash(fiber, 15, NERVE) for fiber in nerve], lag_ratio=0.23),
                  nerve.animate.set_stroke(NERVE, width=5.5),
                  eye.shell.animate.set_fill("#242C38"), run_time=1.83)
        self.at("the optic nerve")
        nerve_name = T("optic nerve", 33).move_to(point(3.40, -2.32))
        self.play(FadeIn(nerve_name), run_time=0.42)
        self.play(flash(nerve[1], 15, TEXT), run_time=1.23)

        self.at("that exit zone")
        self.play(FadeOut(nerve_name), patch.animate.set_stroke(width=24),
                  eye.shell.animate.set_fill("#465361"), run_time=0.86)
        self.at("the blind spot")
        blind_name = T("blind spot: zero sensors", 32, CORAL).move_to(point(3.63, -0.88))
        self.play(FadeIn(blind_name), run_time=0.47)
        self.at("a patch with zero")
        self.play(patch.animate.set_stroke(width=11), eye.shell.animate.set_fill(SLATE), run_time=0.85)
        self.play(FadeOut(blind_name), run_time=0.28)
        self.play(Transform(eye, eye_picture()), run_time=1.15)
        self.finish()


class S03FillingIn(SpokenScene):
    def construct(self):
        eye = eye_picture()
        track = ValueTracker(CARD_FAR)
        card, rays = carry_card(track, include_cross=True)
        view = perceived_view("dot")
        self.add(eye, diagram_tag())

        self.at("hold the card")
        self.play(FadeIn(card, shift=RIGHT * 0.46), run_time=1.14)
        view_name = place_label(T("Right-eye view", 28), view, dirs=(UP,), buff=0.30)
        self.play(FadeIn(view), run_time=0.62)
        self.play(FadeIn(view_name), run_time=0.37)

        self.at("close your left eye")
        lid, lower, upper, pupil = closed_eye()
        self.play(FadeIn(VGroup(lid, lower, upper, pupil).scale(1.43)), run_time=0.36)
        self.play(Transform(upper, lower.copy()), FadeOut(pupil), run_time=0.63)
        self.at("keep your right eye")
        cross_ray, dot_ray = eye_rays(CARD_FAR, True)
        gaze = locator(card.cross.get_center(), radius=0.32)
        self.play(FadeOut(VGroup(lid, lower, upper)), Create(gaze),
                  eye.lens.animate.set_fill(NERVE, opacity=0.65), run_time=0.66)
        self.play(Create(cross_ray), run_time=1.21)

        self.at("slowly bring the card")
        self.play(Create(dot_ray), FadeOut(gaze),
                  eye.lens.animate.set_fill(GREY, opacity=0.35), run_time=0.60)
        self.remove(cross_ray, dot_ray)
        self.add(rays)
        self.play(track.animate.set_value(CARD_NEAR), run_time=2.46)

        self.at("the dot's light triggers")
        self.play(flash(rays[1], 11), eye.patch.animate.set_stroke(width=16),
                  eye.shell.animate.set_fill("#475362"), run_time=1.03)
        no_signal = T("No signal", 30, CORAL).move_to(point(0.96, -2.19))
        self.play(FadeIn(no_signal), run_time=0.34)
        self.at("the dot seems")
        self.play(FadeOut(view.dot), FadeOut(view_name), eye.patch.animate.set_stroke(width=8),
                  eye.shell.animate.set_fill(SLATE), run_time=0.83)
        view.remove(view.dot)

        self.at("your brain fills in")
        self.play(FadeOut(no_signal), FadeIn(brain_world(eye)),
                  Transform(view, perceived_view(enlarged=True)), run_time=1.27)
        self.at("perceptual filling in")
        self.play(FadeIn(filling_label()), run_time=0.53)
        self.finish()


def filling_label():
    return caption("perceptual filling-in", size=29, y=-3.08).set_x(0.94)


def perception_picture():
    eye = eye_picture()
    return VGroup(eye, brain_world(eye), perceived_view(enlarged=True))


class S04GuidingIdea(SpokenScene):
    def construct(self):
        eye, brain, view = perception_picture()
        card = stimulus_card(CARD_NEAR)
        rays = eye_rays(CARD_NEAR, True)
        label = filling_label()
        self.add(card, eye, rays, brain, view, label, diagram_tag())

        self.at("perception is how")
        self.play(FadeOut(card), FadeOut(rays), FadeOut(label), run_time=1.28)
        self.at("turns signals into")
        placeholder = view.copy().set_opacity(0.30)
        self.play(Transform(view, placeholder), run_time=1.82)

        self.at("receptors turn light")
        light = receptor_ray(eye)
        start = nearby_receptor(eye)
        receptor = locator(start, radius=0.15)
        self.play(flash(light, 15), eye.shell.animate.set_fill("#466172"), run_time=1.03)
        self.play(Create(receptor), run_time=0.41)

        self.at("that sensory pathways")
        signal = neural_signal(eye)
        self.play(FadeOut(receptor), eye.shell.animate.set_fill(SLATE),
                  LaggedStart(*[Create(section) for section in signal], lag_ratio=0.48), run_time=2.74)
        self.at("to your brain")
        self.play(brain[1].animate.set_fill("#487188"), run_time=1.31)

        self.at("bottom up processing")
        bottom = T("bottom-up processing", 32, CYAN).move_to(point(-2.68, -2.61))
        self.play(FadeIn(bottom), run_time=0.41)
        self.play(LaggedStart(*[flash(section, 17) for section in signal], lag_ratio=0.48),
                  brain[1].animate.set_fill(SLATE), run_time=1.84)

        self.at("interpreting signals")
        self.play(FadeOut(bottom), run_time=0.37)
        # The overlay covers the whole silhouette and has no anatomical location.
        context = brain[1].copy().set_stroke(GOLD, width=4).set_fill(GOLD, opacity=0.51)
        self.play(FadeIn(context), run_time=1.97)
        self.at("top down processing")
        top = T("top-down processing", 32, GOLD).move_to(point(3.82, 2.88))
        self.play(FadeIn(top), run_time=0.44)
        self.play(context.animate.set_fill(GOLD, opacity=0.68), run_time=1.25)

        self.at("your brain builds")
        self.play(FadeOut(top), run_time=0.26)
        self.play(LaggedStart(*[flash(section, 15) for section in signal], lag_ratio=0.48), run_time=1.13)
        self.play(FadeOut(context), FadeOut(signal), Transform(view, perceived_view(enlarged=True)),
                  run_time=1.34)
        self.finish()


BOARD_ORIGIN = point(-6.35, -2.48)
BOARD_COLUMNS = 6
BOARD_SHEAR = 0.31
BOARD_RISE = 0.79
TILE_A = (1, 4)
TILE_B = (3, 3)
SAME_GRAY = 112


def board_point(u, v):
    return BOARD_ORIGIN + point(u + BOARD_SHEAR * v, BOARD_RISE * v)


def tile_center(tile):
    return board_point(tile[0] + 0.5, tile[1] + 0.5)


def checker_surface(shadow=True):
    """Draw the checker plane and its soft shadow as one flat RGBA image."""
    width = BOARD_COLUMNS * (1 + BOARD_SHEAR)
    height = BOARD_COLUMNS * BOARD_RISE
    xx, yy = np.meshgrid(np.linspace(0, width, 945), np.linspace(height, 0, 569))
    v = yy / BOARD_RISE
    u = xx - BOARD_SHEAR * v
    col, row = np.floor(u).astype(int), np.floor(v).astype(int)
    inside = (col >= 0) & (col < BOARD_COLUMNS) & (row >= 0) & (row < BOARD_COLUMNS)
    gray = np.where((col + row) % 2 == 0, 201.0, SAME_GRAY)
    if shadow:
        # Distance along and across the projected cylinder shadow in board coordinates.
        du, dv = u - 4.78, v - 5.02
        along = -0.62 * du - 0.78 * dv
        across = np.abs(0.78 * du - 0.62 * dv)

        def soften(x):
            x = np.clip(x, 0, 1)
            return x * x * (3 - 2 * x)

        length = soften((along + 0.52) / 0.50) * soften((5.45 - along) / 0.75)
        edge = soften((1.29 - across) / 0.43)
        gray *= 1 - (1 - SAME_GRAY / 201) * length * edge
        for a, b in (TILE_A, TILE_B):
            gray[(col == a) & (row == b)] = SAME_GRAY

    rgb = np.round(gray).astype(np.uint8)
    rgba = np.stack((rgb, rgb, rgb, np.where(inside, 255, 0).astype(np.uint8)), axis=-1)
    board = ImageMobject(rgba)
    board.stretch_to_fit_width(width).stretch_to_fit_height(height)
    return board.move_to(BOARD_ORIGIN + point(width / 2, height / 2))


def cylinder_picture():
    base = board_point(4.78, 5.02)
    width, height, rim = 1.31, 1.47, 0.42
    dark_green = "#3D6945"
    bottom = Ellipse(width=width, height=rim, stroke_width=0, fill_color=dark_green,
                     fill_opacity=1).move_to(base)
    side = Rectangle(width=width, height=height, stroke_width=0, fill_color=dark_green,
                     fill_opacity=1).move_to(base + UP * height / 2)
    highlight = Rectangle(width=0.38, height=height, stroke_width=0, fill_color=GREEN,
                          fill_opacity=0.22).move_to(side.get_center() + LEFT * 0.25)
    top = Ellipse(width=width, height=rim, stroke_color="#C4E6AE", stroke_width=2,
                  fill_color=GREEN, fill_opacity=1).move_to(base + UP * height)
    return VGroup(bottom, side, highlight, top)


def square_mark(tile, name):
    is_a = tile == TILE_A
    col, row = tile
    edge = board_point(col + 0.5, row + int(is_a))
    offset = point(0, 0.59 if is_a else -0.62)
    lab = boxed_label(name, color=TEXT, size=28, min_size=28, pad=0.145, fill_opacity=1, stroke=1.5)
    lab.box.set_fill(INK)
    lab.move_to(edge + offset)
    start = lab.get_bottom() if is_a else lab.get_top()
    target = board_point(col + 0.5, row + (0.82 if is_a else 0.18))
    leader = Line(start, target, color=TEXT, stroke_width=3,
                  background_stroke_color=INK, background_stroke_width=6)
    return VGroup(leader, lab)


def checker_picture(marked=True):
    picture = Group(checker_surface(), cylinder_picture())
    if marked:
        picture.add(square_mark(TILE_A, "Square A"), square_mark(TILE_B, "Square B"))
    return picture


def meter_pose(tile=None):
    """A light meter with a left-facing pickup and a blank display."""
    center = {
        None: point(5.30, 1.66), TILE_A: point(4.54, 2.23), TILE_B: point(3.64, 1.26),
    }[tile]
    housing = plate(1.62, 0.90, ORIGIN, "#578661", GREEN, radius=0.19)
    display = plate(0.81, 0.40, point(0.20, 0.04), INK, "#9BCF90", radius=0.06)
    pickup = plate(0.34, 0.39, point(-0.90, 0), "#435F4A", GREEN, radius=0.07)
    aperture = Line(point(-1.075, -0.12), point(-1.075, 0.12), stroke_color=TEXT, stroke_width=2.3)
    meter = VGroup(housing, display, pickup, aperture).scale(1.13, about_point=ORIGIN)
    if tile is not None:
        dx, dy, _ = center - tile_center(tile)
        meter.rotate(np.arctan2(dy, dx), about_point=ORIGIN)
    return meter.shift(center)


def meter_light(meter, tile, width=4):
    center = tile_center(tile)
    aperture = meter[3].get_center()
    direction = aperture - center
    dv = direction[1] / BOARD_RISE
    du = direction[0] - BOARD_SHEAR * dv
    edge = center + direction * (0.5 / max(abs(du), abs(dv)))
    return Line(edge, aperture, stroke_color=CYAN, stroke_width=width)


def meter_question():
    return question_card(QUESTION, size=33, left=-5.9, y=-3.15)


def reading_panel():
    center_x = 4.34
    shell = plate(3.76, 2.86, point(center_x, -0.96), SLATE, GREY)
    heading = T("same gray light", 29, TEXT).move_to(point(center_x, -0.01))
    baseline = Line(point(3.12, -1.86), point(5.56, -1.86), color=NERVE, stroke_width=2.6)
    labels = VGroup(*[T(letter, 28, TEXT).move_to(point(x, -2.10))
                      for letter, x in zip("AB", (3.77, 4.91))])
    panel = VGroup(shell, heading, baseline, labels)
    bars = VGroup(*[Rectangle(width=0.62, height=1.19, stroke_width=0, fill_color=CYAN,
                              fill_opacity=1).move_to(point(x, -1.265))
                    for x in (3.77, 4.91)])
    return panel, bars


class S05CheckerSetup(SpokenScene):
    def construct(self):
        diagram = perception_picture()
        target = small_perception_picture()
        plane = checker_surface(shadow=False)
        shadow, cylinder = checker_picture(marked=False)
        self.add(diagram, diagram_tag())

        self.at("now compare what")
        self.play(Transform(diagram, target), run_time=1.42)
        self.play(FadeIn(plane, shift=RIGHT * 0.30), run_time=1.36)
        self.at("checker shadow picture")
        cylinder.set_z_index(2)
        self.play(FadeIn(cylinder, shift=DOWN * 0.33), run_time=1.20)
        self.at("casts a soft shadow")
        self.play(FadeIn(shadow), run_time=2.17)
        self.remove(plane)

        self.at("square a is")
        leader_a, label_a = square_mark(TILE_A, "Square A")
        self.play(FadeIn(label_a), Create(leader_a), run_time=0.60)

        self.at("square b is")
        leader_b, label_b = square_mark(TILE_B, "Square B")
        self.play(FadeIn(label_b), Create(leader_b), run_time=0.60)
        self.finish()


def small_perception_picture():
    return perception_picture().scale(0.51).move_to(point(4.19, 0.08))


def prediction_picture():
    return Group(checker_picture(), meter_pose(), meter_question(), diagram_tag())


class S06Predict(SpokenScene):
    def construct(self):
        board, idle_meter, question, tag = prediction_picture()
        diagram = small_perception_picture()
        self.add(board, diagram, tag)

        self.at("square b can look")
        self.play(FadeOut(diagram), run_time=1.48)
        self.at("now imagine pointing")
        meter = meter_pose(TILE_A)
        self.play(FadeIn(meter, shift=LEFT * 0.55), run_time=0.93)
        self.play(Transform(meter, meter_pose(TILE_B)), run_time=1.95)

        self.at("that tool measures")
        light = meter_light(meter, TILE_B, width=23)
        self.play(Create(light), meter[0].animate.set_fill(GREEN), run_time=1.27)
        self.play(FadeOut(light), meter[0].animate.set_fill("#578661"), run_time=0.94)
        self.at("which square will")
        self.play(FadeIn(question), Transform(meter, meter_pose(TILE_A)), run_time=1.98)
        self.at("or will the meter")
        self.play(Transform(meter, meter_pose(TILE_B)), run_time=1.58)
        self.at("for both")
        self.play(Transform(meter, idle_meter), run_time=1.65, rate_func=linear)
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.camera.init_background()
        self.add(prediction_picture())
        self.wait(4.5)


class S08Reveal(SpokenScene):
    def construct(self):
        board, meter, question, tag = prediction_picture()
        panel, bars = reading_panel()
        self.add(board, meter, question, tag)

        self.at("the readings match")
        self.play(FadeOut(question), FadeIn(VGroup(panel[0], panel[2], panel[3])),
                  Transform(meter, meter_pose(TILE_A)), run_time=0.32)
        self.play(GrowFromEdge(bars[0], DOWN),
                  flash(meter_light(meter, TILE_A), 10), run_time=0.26)
        self.play(Transform(meter, meter_pose(TILE_B)), run_time=0.32)
        self.play(GrowFromEdge(bars[1], DOWN), flash(meter_light(meter, TILE_B), 10), run_time=0.26)

        self.at("both squares send")
        self.play(FadeIn(panel[1]), run_time=0.53)
        self.play(bars.animate.set_fill("#B8EDF7"), panel[0].animate.set_fill("#415C6A"), run_time=1.29)

        self.at("even though they can")
        self.play(bars.animate.set_fill(CYAN), panel[0].animate.set_fill(SLATE), run_time=1.13)

        self.at("the meter reads")
        self.play(Transform(meter, meter_pose(TILE_A)), run_time=1.12)
        self.play(flash(meter_light(meter, TILE_A), 12), run_time=1.26)

        self.at("you see the whole")
        self.play(FadeOut(meter), FadeOut(panel), FadeOut(bars), run_time=1.41)
        self.at("researchers still debate")
        self.play(FadeOut(board[2]), FadeOut(board[3]), run_time=0.83)
        self.finish()


SHAFT_HALF = 3.55
LINE_LEVELS = (1.59, -0.53)


def line_card():
    return plate(11.68, 5.86, point(-0.09, 0.13), PAPER, GREY, radius=0.28)


def shaft(y):
    return Line(point(-SHAFT_HALF, y), point(SHAFT_HALF, y), color=INK, stroke_width=9)


def fins(y, inward):
    lines = VGroup()
    for side in (-1, 1):
        vertex = point(side * SHAFT_HALF, y)
        dx = side * (1.14 if inward else -1.14)
        for dy in (-0.57, 0.57):
            lines.add(Line(vertex + point(dx, dy), vertex, color=INK, stroke_width=10))
    return lines


def ruler(y):
    body = plate(7.63, 0.72, point(0, y), "#D1E9BA", "#4F8548", radius=0.08)
    ticks = VGroup()
    for step in range(13):
        x = -SHAFT_HALF + 2 * SHAFT_HALF * step / 12
        length = 0.19 if step % 2 == 0 else 0.10
        ticks.add(Line(point(x, y + 0.29), point(x, y + 0.29 - length),
                       color="#243929", stroke_width=2.8 if step in (0, 12) else 1.8))
    zero = T("0", 28, INK).move_to(point(-SHAFT_HALF + 0.03, y - 0.10))
    return VGroup(body, ticks, zero)


def arrow_card():
    shafts = VGroup(*[shaft(y) for y in LINE_LEVELS])
    arrowheads = VGroup(fins(LINE_LEVELS[0], True), fins(LINE_LEVELS[1], False))
    return VGroup(line_card(), shafts, arrowheads)


RULER_UPPER = LINE_LEVELS[0] - 1.0
RULER_LOWER = LINE_LEVELS[1] - 1.0


def ruler_measure():
    return T("6 cm", 31, INK).move_to(point(SHAFT_HALF, RULER_LOWER - 0.75))


def endpoint_guides(level, scale_y):
    return VGroup(*[
        DashedLine(point(x, level - 0.09), point(x, scale_y + 0.36), color="#457443",
                   dash_length=0.11, stroke_width=3)
        for x in (-SHAFT_HALF, SHAFT_HALF)
    ])


class S09ArrowLines(SpokenScene):
    def construct(self):
        board = checker_picture(marked=False)
        front = stimulus_card()
        back, shafts, arrowheads = arrow_card()
        self.add(board, diagram_tag())

        self.at("surrounding shapes can")
        self.play(FadeOut(board), FadeIn(front), run_time=1.16)
        self.play(front.animate.stretch(0.035, 0).move_to(point(-0.09, 0.13)), run_time=0.76)
        self.remove(front)
        back_and_shafts = VGroup(back, shafts)
        edge = back_and_shafts.copy().stretch(0.02, 0)
        self.add(edge)
        self.play(Transform(edge, back_and_shafts), run_time=1.28)
        self.remove(edge)
        self.add(back_and_shafts)

        self.at("look at the lines")
        self.play(LaggedStart(*[flash(line, 35, "#358D98", 0.68) for line in shafts], lag_ratio=0.45),
                  run_time=1.96)
        self.at("each has arrowheads")
        self.play(LaggedStart(*[Create(fin) for fin in arrowheads[0]], lag_ratio=0.22), run_time=1.50)
        self.at("pointing in or out")
        self.play(LaggedStart(*[Create(fin) for fin in arrowheads[1]], lag_ratio=0.22), run_time=1.62)

        self.at("the center lines")
        self.play(LaggedStart(*[flash(line, 39, "#358D98", 0.86) for line in shafts], lag_ratio=0.50),
                  run_time=2.14)

        self.at("line up a ruler")
        scale = ruler(RULER_UPPER)
        upper_guides = endpoint_guides(LINE_LEVELS[0], RULER_UPPER)
        lower_guides = endpoint_guides(LINE_LEVELS[1], RULER_LOWER)
        self.play(FadeIn(scale, shift=LEFT * 0.92), run_time=1.10)
        self.play(Create(upper_guides), run_time=0.48)
        self.at("both center lines")
        self.play(FadeOut(upper_guides), run_time=0.20)
        self.play(scale.animate.shift(DOWN * (LINE_LEVELS[0] - LINE_LEVELS[1])), run_time=0.82)
        self.play(Create(lower_guides), run_time=0.30)
        self.at("6 cm")
        self.play(FadeIn(ruler_measure()), run_time=0.48)
        self.finish()


class S10ReturnHandoff(SpokenScene):
    def construct(self):
        back = arrow_card()
        scale = ruler(RULER_LOWER)
        measure = ruler_measure()
        guides = endpoint_guides(LINE_LEVELS[1], RULER_LOWER)
        self.add(back, scale, guides, measure, diagram_tag())

        self.at("the card and checkerboard")
        eye, brain, _ = perception_picture()
        view = perceived_view("dot")
        track = ValueTracker(CARD_FAR)
        card, rays = carry_card(track, include_cross=True)
        self.play(FadeOut(VGroup(scale, guides, measure)), run_time=0.32)
        self.remove(back)
        self.add(card, eye)
        self.play(FadeIn(brain), run_time=0.87)
        self.at("what the eye picks")
        incoming = eye_rays(CARD_FAR, True)
        self.play(Create(incoming), run_time=1.12)
        self.at("what you experience")
        self.play(FadeIn(view), run_time=0.99)

        self.at("a signal can be missing", lead=0.54)
        self.remove(incoming)
        self.add(rays)
        self.play(track.animate.set_value(CARD_NEAR), run_time=0.96)
        self.play(FadeOut(view.dot), flash(eye.patch, 16, CORAL), run_time=0.73)

        self.at("or it can stay the same")
        self.play(FadeOut(Group(card, eye, brain, view, rays)), run_time=0.33, rate_func=linear)
        board = checker_picture()
        panel, bars = reading_panel()
        self.add(board)
        self.play(FadeIn(panel), GrowFromEdge(bars[0], DOWN), GrowFromEdge(bars[1], DOWN), run_time=1.20)

        self.at("to see what clues")
        final_card = stimulus_card()
        self.play(FadeOut(board[2]), FadeOut(board[3]), run_time=0.32)
        self.remove(board[0], board[1], panel, *bars)
        self.add(final_card)
        self.at("try the card checks")
        self.play(final_card.animate.scale(1.25).move_to(point(0, 0.17)), run_time=1.35)
        self.finish()


class S11End(EndCard):
    LINE = "Your brain combines incoming visual signals with surrounding clues to shape sight."
