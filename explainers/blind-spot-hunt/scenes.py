"""A carried top-down schematic for The Hidden Gap in Every Eye."""

from bp_parts import *

# Colour map from the house palette: GOLD light, TEAL light-sensing tissue,
# BLUE nerves and electrical signals, CORAL blind spot, PURPLE brain and its view.
CORAL = RED
PURPLE = "#A888E0"
EYE_WALL = "#7394A3"
EYE_FILL = "#213F50"
EYE_INTERIOR = "#192E3B"
EYE_HIGHLIGHT = "#2B4E5E"
NERVE_FILL = "#28617D"
BRAIN_FILL = "#503F73"
PAPER = "#FAF8F2"
INK = "#20232C"

HORIZON_Y = 2.57
HORIZON_WIDTH = 12.65
CLOSE_CENTER = np.array([0.90, -0.06, 0.0])
STAR_AT = np.array([CLOSE_CENTER[0], HORIZON_Y, 0.0])
TRIANGLE_AT = STAR_AT + RIGHT * 2.35
TURN = -np.arctan2(TRIANGLE_AT[0] - CLOSE_CENTER[0], HORIZON_Y - CLOSE_CENTER[1])
TURNED_BLIND_AT = TRIANGLE_AT + (TRIANGLE_AT - STAR_AT)
BRAIN_ENTRY = np.array([0.82, -2.28, 0.0])
QUESTION = "Hidden or visible?"
QUESTION_STYLE = {"size": 44, "y": -2.87, "left": -5.70, "color": TEXT}
FILLING_LABEL_AT = np.array([-4.66, -2.62, 0.0])
QUESTION_BLUE = "#456A81"
LIT_STRIP = ("#694E95", "#8664B3", PURPLE)


def point(x, y):
    return np.array([x, y, 0.0])


def schematic():
    return scope_tag(size=28, color=TEXT)


def horizon(center=point(0, HORIZON_Y), width=HORIZON_WIDTH, height=1.03, perceived=False):
    """The same warm landscape in the field of view and in the brain's picture."""
    sky, far, near = (
        ("#40315B", "#624B86", "#886AB1") if perceived
        else ("#453344", "#77504F", "#A76E55")
    )
    strip = RoundedRectangle(corner_radius=height * 0.18, width=width, height=height,
                             stroke_width=0, fill_color=sky, fill_opacity=1).move_to(center)

    def ridge(profile, shade, base, inset):
        def p(x, y):
            return center + point(x * width, y * height)

        return Polygon(*(p(x * (1 - 2 * inset), y) for x, y in profile),
                       p(0.5 - inset, base), p(-0.5 + inset, base),
                       stroke_width=0, fill_color=shade, fill_opacity=1)

    far_ridge = ridge([(-0.5, -0.03), (-0.37, 0.13), (-0.26, 0.02), (-0.10, 0.34),
                      (0.01, 0.13), (0.19, 0.23), (0.37, 0.05), (0.50, 0.10)],
                     far, -0.38, 0.018)
    near_ridge = ridge([(-0.5, -0.22), (-0.32, -0.08), (-0.16, -0.18), (0.03, -0.04),
                       (0.19, -0.13), (0.34, 0.02), (0.5, -0.13)],
                      near, -0.39, 0.02)
    return VGroup(strip, far_ridge, near_ridge)


def eye_cutaway(center, scale, side=1, turn=0.0):
    """Schematic optics in eye coordinates, including an intact wall behind the nasal exit."""
    def local(x, y):
        return center + rotate_vector(point(side * x, y) * scale, turn)

    def ellipse_point(degrees, factor=1.0):
        a = degrees * DEGREES
        return local(1.72 * factor * np.cos(a), 1.34 * factor * np.sin(a))

    def retina_arc(start, end, color, width):
        arc = VMobject(stroke_color=color, stroke_width=width * scale)
        arc.set_points_smoothly([ellipse_point(a) for a in np.linspace(start, end, 32)])
        return arc

    def ellipse(w, h, y, fill, stroke, line_width):
        return Ellipse(width=w * scale, height=h * scale, fill_color=fill, fill_opacity=1,
                       stroke_color=stroke, stroke_width=line_width * scale
                       ).rotate(turn).move_to(local(0, y))

    wall = ellipse(3.86, 3.06, 0, EYE_FILL, EYE_WALL, 2.7).set_z_index(2)
    interior = ellipse(3.49, 2.74, 0, EYE_INTERIOR, EYE_FILL, 1).set_z_index(3)
    lens = ellipse(1.24, 0.43, 0.88, "#426679", "#91BAC8", 2.4).set_z_index(4)
    lining = VGroup(retina_arc(-165, -130, TEAL, 6), retina_arc(-114, -15, TEAL, 6)
                    ).set_z_index(4)
    ticks = VGroup(*[
        Line(ellipse_point(a, 0.88), ellipse_point(a, 0.985), color=TEAL,
             stroke_width=2.9 * scale)
        for a in (-161, -151, -141, -110, -100, -90, -80, -70, -60, -50, -40, -30, -20)
    ]).set_z_index(5)
    exit_arc = retina_arc(-130, -114, CORAL, 8).set_z_index(5)
    eye = VGroup(wall, interior, lens, lining, ticks, exit_arc)
    eye.wall, eye.interior, eye.lining = wall, interior, lining
    eye.ticks, eye.exit_arc = ticks, exit_arc
    eye.center_point, eye.lens_point = center, local(0, 0.88)
    eye.exit_point = ellipse_point(-122)
    eye.nerve_root = local(1.88 * np.cos(-122 * DEGREES), 1.49 * np.sin(-122 * DEGREES))
    eye.focus = ellipse_point(-90, 0.91)
    eye.cell_points = [ellipse_point(a, 0.91) for a in (-100, -90, -80)]
    return eye


def closed_eye(eye):
    center = eye.center_point
    lid = eye.wall.copy().set_fill("#252D37").set_stroke("#586775", width=2.3)
    lid.set_z_index(6)
    a, b = center + LEFT * 1.2, center + RIGHT * 1.2
    fold = CubicBezier(a, a + point(0.55, -0.48), b + point(-0.55, -0.48), b,
                       stroke_color=EYE_WALL, stroke_width=3).set_z_index(7)
    return VGroup(lid, fold)


def optic_nerve(eye, entry):
    root = eye.nerve_root
    outward = normalize(root - eye.center_point)
    # Keep both handles clear of the eyewall as the cable bends toward the brain.
    departure = root + outward * 0.68 + DOWN * 0.30
    approach = entry + outward * 0.55 + UP * 0.26
    path = CubicBezier(root, departure, approach, entry)
    cable = path.copy().set_stroke(NERVE_FILL, width=19).set_z_index(1)
    core = path.copy().set_stroke(BLUE, width=3.6).set_z_index(1)
    return VGroup(cable, core), path


def brain_with_view():
    """A simplified two-lobed brain with the continuous scene strip inset."""
    center = point(0, -2.54)
    lobes = VGroup(*[
        Ellipse(width=3.48, height=1.85, stroke_color=PURPLE, stroke_width=2.3,
                fill_color=BRAIN_FILL, fill_opacity=1).move_to(center + RIGHT * x)
        for x in (-0.99, 0.99)
    ]).set_z_index(0)
    strip = horizon(center + DOWN * 0.07, width=4.38, height=0.88, perceived=True)
    strip.set_z_index(2)
    return lobes, strip


def wide_world():
    left = eye_cutaway(point(-3.63, 0.32), 0.94, side=-1)
    right = eye_cutaway(point(3.63, 0.32), 0.94)
    left_cable, left_path = optic_nerve(left, BRAIN_ENTRY * point(-1, 1))
    right_cable, right_path = optic_nerve(right, BRAIN_ENTRY)
    brain, strip = brain_with_view()
    return left, right, left_cable, right_cable, left_path, right_path, brain, strip


def close_world(turn=0.0):
    eye = eye_cutaway(CLOSE_CENTER, 1.12, turn=turn)
    cable, path = optic_nerve(eye, BRAIN_ENTRY)
    brain, strip = brain_with_view()
    return eye, cable, path, brain, strip


def light_ray(source, eye, landing, width=4.3, opacity=0.90):
    ray = VMobject(stroke_color=GOLD, stroke_width=width, stroke_opacity=opacity)
    return ray.set_points_as_corners([source, eye.lens_point, landing]).set_z_index(7)


def travelling_packet(path, color, seconds, width=42, length=0.65, opacity=0.72):
    """A finite light or signal packet travels along its own path, then clears."""
    packet = path.copy().set_stroke(color, width=width).set_z_index(8)
    packet.set_cap_style(CapStyleType.ROUND)

    def update(mob, alpha):
        tail = interpolate(-length, 1.0, alpha)
        head = tail + length
        mob.pointwise_become_partial(path, max(0.0, tail), min(1.0, head))
        mob.set_stroke(opacity=opacity * min(1.0, 8 * alpha, 8 * (1 - alpha)))

    return UpdateFromAlphaFunc(packet, update, run_time=seconds, rate_func=linear, remover=True)


def draw_ray(ray, seconds):
    return AnimationGroup(Create(ray), travelling_packet(ray, GOLD, seconds), run_time=seconds)


def show_sensing(eye, seconds=1.5):
    return AnimationGroup(
        eye.interior.animate.set_fill("#246060"),
        eye.lining.animate.set_stroke(TEAL, width=10),
        run_time=seconds,
    )


def restore_eye(eye, seconds=0.6):
    return AnimationGroup(
        eye.interior.animate.set_fill(EYE_INTERIOR),
        eye.lining.animate.set_stroke(TEAL, width=6.72),
        run_time=seconds,
    )


def scene_strip_light(strip, seconds):
    return AnimationGroup(*(layer.animate.set_fill(color) for layer, color in zip(strip, LIT_STRIP)),
                          run_time=seconds)


def emphasize_area(target, seconds, color=CORAL, opacity=0.55):
    """A local highlight on the scene, with the original view still visible underneath."""
    width = min(2.22, 2 * (HORIZON_WIDTH / 2 - 0.14 - target.get_x()))
    area = Ellipse(width=width, height=0.90, stroke_width=0,
                   fill_color=color, fill_opacity=opacity).move_to(target)
    area.set_z_index(1)
    return FadeIn(area, rate_func=there_and_back, remover=True, run_time=seconds)


def mark_nerve_exit(eye, seconds):
    """The wall stays intact while a local wash singles out the nerve exit."""
    tangent = eye.exit_arc.get_end() - eye.exit_arc.get_start()
    area = Ellipse(width=1.0, height=0.34, stroke_width=0, fill_color=CORAL, fill_opacity=0.46)
    area.rotate(angle_of_vector(tangent)).move_to(eye.exit_point).set_z_index(4)
    return FadeIn(area, rate_func=there_and_back, remover=True, run_time=seconds)


def signal_from(eye, nerve, source=None):
    """The schematic route from a working retinal cell into the same cable."""
    start = eye.focus if source is None else source
    toward_exit = normalize(eye.exit_point - start)
    retinal = CubicBezier(start, start + toward_exit * 0.37, eye.exit_point,
                          eye.nerve_root).set_z_index(7)
    path = retinal.copy()
    path.append_vectorized_mobject(nerve)
    return retinal, path


def active_cells(eye):
    return VGroup(*[
        Dot(p, radius=0.086, color=TEAL).set_z_index(8) for p in eye.cell_points
    ])


def arrival(at, color, radius=0.22):
    ring = Circle(radius=radius * 2.4, stroke_width=0, fill_color=color,
                  fill_opacity=0.63).move_to(at).set_z_index(6)
    return FadeIn(ring, scale=0.24, rate_func=there_and_back, remover=True)


def target_star():
    return Star(n=4, outer_radius=0.22, inner_radius=0.071, stroke_width=0,
                fill_color=WHITE, fill_opacity=1).move_to(STAR_AT).set_z_index(9)


def blind_outline(at=TRIANGLE_AT):
    return Ellipse(width=0.86, height=0.67, stroke_color=CORAL, stroke_width=4.2
                   ).move_to(at).set_z_index(9)


def triangle_target():
    return Triangle(stroke_width=0, fill_color=GOLD, fill_opacity=1
                    ).scale_to_fit_height(0.32).move_to(TRIANGLE_AT).set_z_index(9)


def gaze_line(eye, target):
    a = target + normalize(eye.lens_point - target) * 0.28
    b = eye.lens_point + normalize(target - eye.lens_point) * 0.16
    return DashedLine(a, b, dash_length=0.1, dashed_ratio=0.55, color=TEXT,
                      stroke_width=2.1, stroke_opacity=0.72).set_z_index(6)


def turn_arrow():
    a = STAR_AT + point(0.30, 0.91)
    b = TRIANGLE_AT + point(-0.60, 0.55)
    arrow = CurvedArrow(a, b, angle=TURN, color=TEXT, stroke_width=7, tip_length=0.26)
    return arrow.set_z_index(7), ArcBetweenPoints(a, b, angle=TURN)


def prediction_objects(eye):
    triangle = triangle_target()
    ray = light_ray(TRIANGLE_AT, eye, eye.exit_point, opacity=0.76)
    return triangle, ray, *turn_arrow()


def prediction_question():
    question = question_card(QUESTION, **QUESTION_STYLE)
    panel = RoundedRectangle(width=5.98, height=0.98, corner_radius=0.16,
                             stroke_width=0, fill_color=QUESTION_BLUE, fill_opacity=1)
    panel.move_to(point(-3.03, QUESTION_STYLE["y"]))
    return VGroup(panel, question)


def index_card(center, width):
    card = RoundedRectangle(width=width, height=width * 3 / 5, corner_radius=0.12,
                            fill_color=PAPER, fill_opacity=1, stroke_color="#AAA7A5",
                            stroke_width=2).move_to(center).set_z_index(10)
    return card


def activity_cards(width=3.6, y=-0.05):
    x = width / 2 + 0.24
    return index_card(point(-x, y), width), index_card(point(x, y), width)


def card_marks(card, striped=False):
    s = card.width / 12.7
    cross_x = -0.40 * card.width
    cross_center = card.get_center() + RIGHT * cross_x
    cross = VGroup(*[
        Line(cross_center - d * s / 2, cross_center + d * s / 2,
             color=INK, stroke_width=5.1)
        for d in (RIGHT, UP)
    ]).set_z_index(11)
    dot_center = cross_center + RIGHT * (7.5 * s)
    if not striped:
        return cross, Dot(dot_center, radius=0.50 * s, color=INK).set_z_index(11)

    def stripe_segment(left, right):
        return Rectangle(height=s, width=right - left, stroke_width=0,
                         fill_color=TEAL, fill_opacity=1).move_to(
                             point((left + right) / 2, cross_center[1])).set_z_index(11)

    stripe = VGroup(stripe_segment(cross_center[0] + 0.95 * s, dot_center[0] - 0.75 * s),
                    stripe_segment(dot_center[0] + 0.75 * s, card.get_right()[0] - 0.04))
    return cross, stripe


def observation_materials():
    sheet = index_card(point(-0.55, -2.34), 2.1).rotate(PI / 2).set_z_index(12)
    a, b = point(1.72, -1.76), point(0.53, -2.48)
    axis = normalize(b - a)
    normal = rotate_vector(axis, PI / 2) * 0.086
    pencil = Polygon(a + normal, a - normal, b - normal, b + normal,
                     stroke_width=0, fill_color=GOLD, fill_opacity=1)
    tip = Polygon(b - normal, b + normal, b + axis * 0.22,
                  stroke_width=0, fill_color="#D2A877", fill_opacity=1)
    lead = Polygon(b + axis * 0.14 - normal * 0.36, b + axis * 0.14 + normal * 0.36,
                   b + axis * 0.22, stroke_width=0, fill_color=INK, fill_opacity=1)
    return sheet, VGroup(pencil, tip, lead).set_z_index(13)


def wide_rays(left, right):
    return [
        light_ray(point(eye.center_point[0] + delta, HORIZON_Y), eye, landing, width=3.5)
        for eye in (left, right)
        for delta, landing in ((-0.36, eye.cell_points[0]), (0.36, eye.cell_points[2]))
    ]


class S00Hook(SpokenScene):
    def construct(self):
        left, right, lc, rc, _, _, brain, strip = wide_world()
        sky = horizon()
        tag = schematic()
        mark = T("?", 64, CORAL, weight=BOLD).move_to(point(6.12, 0.60))
        mark.set_z_index(9)
        left.exit_arc.set_stroke(opacity=0)
        right.exit_arc.set_stroke(opacity=0)
        self.add(sky, brain, strip, lc, rc, left, right, tag)

        rays = wide_rays(left, right)
        self.at("where does your eye")
        self.play(FadeIn(mark), run_time=0.42)
        self.play(draw_ray(rays[0], 1.39), draw_ray(rays[2], 1.39),
                  mark.animate.set_color("#FF9786"), run_time=1.39)
        self.at("every human eye")
        self.play(right.exit_arc.animate.set_stroke(opacity=1), mark_nerve_exit(right, 1.10))
        self.at("a tiny patch")
        self.play(left.exit_arc.animate.set_stroke(opacity=1), mark_nerve_exit(left, 1.67),
                  draw_ray(rays[1], 1.67), draw_ray(rays[3], 1.67))

        self.at("so why does")
        self.play(scene_strip_light(strip, 1.34))
        self.at("smooth and unbroken")
        self.play(FadeOut(mark), strip.animate.become(brain_with_view()[1]), run_time=1.72)
        self.at("to find out")
        self.play(*(travelling_packet(r, GOLD, 1.80) for r in rays))
        self.at("and trace how")
        self.play(*(travelling_packet(r, GOLD, 1.21) for r in rays))
        self.finish()


class S01Title(TitleCard):
    TITLE = "The Hidden Gap in Every Eye"
    LESSON = "The Blind Spot Hunt"

    def construct(self):
        left, right, lc, rc, lp, rp, brain, strip = wide_world()
        rays = wide_rays(left, right)
        line_one, line_two = self.TITLE.split(" in ", 1)
        title = VGroup(T(line_one, 38, font=TITLE_FONT),
                       T("in " + line_two, 38, font=TITLE_FONT))
        title.arrange(DOWN, buff=0.16).move_to(point(0, 0.93)).set_z_index(9)
        self.add(horizon(), brain, strip, lc, rc, left, right, *rays, schematic())
        self.play(FadeIn(title, run_time=0.38),
                  travelling_packet(rays[0], GOLD, 1.8),
                  travelling_packet(rays[3], GOLD, 1.8),
                  travelling_packet(lp, BLUE, 1.8),
                  travelling_packet(rp, BLUE, 1.8))


class S02RetinaAndSignals(SpokenScene):
    def construct(self):
        left, right, lc, rc, _, _, brain, strip = wide_world()
        eye, cable, nerve, _, _ = close_world()
        sky, tag = horizon(), schematic()
        self.add(sky, brain, strip, lc, rc, left, right, tag)
        self.at("inside the eye")
        self.play(ReplacementTransform(right, eye), ReplacementTransform(rc, cable),
                  FadeOut(left), FadeOut(lc), FadeOut(strip), run_time=1.35)

        rays = [light_ray(point(eye.center_point[0] + dx, HORIZON_Y), eye, eye.focus)
                for dx in (-0.64, 0, 0.64)]
        self.at("light comes to")
        self.play(LaggedStart(*(draw_ray(r, 1.55) for r in rays), lag_ratio=0.29), run_time=2.15)
        self.at("the back of")
        self.play(arrival(eye.focus, GOLD, radius=0.35), run_time=1.30)
        retina = T("retina", 34, TEAL).move_to(point(4.37, -0.84))
        self.at("that's the retina")
        self.play(FadeIn(retina), show_sensing(eye, 1.25))

        self.at("its light sensing")
        cells = active_cells(eye)
        self.play(FadeOut(retina), LaggedStart(*(FadeIn(d) for d in cells), lag_ratio=0.35),
                  *(travelling_packet(r, GOLD, 1.14) for r in rays), run_time=1.14)
        self.at("turn light into")
        local_signal, full_signal = signal_from(eye, nerve)
        signal_label = boxed_label("electrical signals", TEXT, size=34, stroke=0,
                                   fill_opacity=1).move_to(point(-3.60, -0.92))
        signal_label.box.set_fill("#2E5971")
        self.play(travelling_packet(local_signal, BLUE, 1.30), FadeIn(signal_label),
                  run_time=1.30)
        optic = boxed_label("optic nerve", TEXT, size=34, stroke=0,
                            fill_opacity=1).move_to(point(-2.98, -1.12))
        optic.box.set_fill("#2E5971")
        self.at("a nerve cable")
        self.play(cable[0].animate.set_stroke(BLUE, width=33), restore_eye(eye, 0.80),
                  run_time=0.80)
        self.at("called the optic")
        self.play(swap(signal_label, optic, run_time=0.65))
        self.at("carries those signals")
        self.play(travelling_packet(full_signal, BLUE, 1.78, width=12),
                  run_time=1.78)
        self.play(FadeOut(optic), FadeOut(cells), *(FadeOut(r) for r in rays),
                  cable[0].animate.set_stroke(NERVE_FILL, width=23), restore_eye(eye), run_time=0.60)
        self.finish()


class S03TheBlindSpot(SpokenScene):
    def construct(self):
        eye, cable, nerve, brain, _ = close_world()
        cable[0].set_stroke(width=23)
        self.add(horizon(), brain, cable, eye, schematic())
        self.at("that nerve cable")
        self.play(travelling_packet(nerve, BLUE, 2.4, width=28))

        self.at("where the optic")
        self.play(cable[0].animate.set_stroke(width=19),
                  eye.exit_arc.animate.set_stroke(width=13), mark_nerve_exit(eye, 1.95))
        self.at("no light sensing")
        label = boxed_label("no light-sensing cells", TEXT, size=32, stroke=0, fill_opacity=1)
        label.box.set_fill("#633F4E")
        label.next_to(eye.wall, LEFT, buff=0.35).set_y(-0.90)
        self.play(FadeIn(label), run_time=0.52)
        ray = light_ray(TRIANGLE_AT, eye, eye.exit_point)
        self.at("light still lands")
        self.play(draw_ray(ray, 1.25))
        self.at("yet nothing detects")
        self.play(arrival(eye.exit_point, GOLD, radius=0.35), run_time=1.62)

        outline = blind_outline()
        self.at("that leaves a")
        self.play(FadeOut(label), run_time=0.41)
        self.play(Create(outline), emphasize_area(outline, 2.02))
        self.at("where it misses")
        self.play(travelling_packet(ray, GOLD, 1.38))
        self.at("that's the blind")
        blind_label = place_label(T("blind spot", 34, CORAL), outline, dirs=(DOWN,), buff=0.26).shift(RIGHT * 0.52)
        self.play(FadeIn(blind_label), FadeOut(brain),
                  eye.exit_arc.animate.set_stroke(width=8.96), run_time=0.66)
        self.finish()


class S04OuterSideAndIdea(SpokenScene):
    def construct(self):
        eye, cable, nerve, brain, strip = close_world()
        outline, star = blind_outline(), target_star()
        label = place_label(T("blind spot", 34, CORAL), outline, dirs=(DOWN,), buff=0.26).shift(RIGHT * 0.52)
        blind_ray = light_ray(TRIANGLE_AT, eye, eye.exit_point)
        self.add(horizon(), cable, eye, outline, blind_ray, label, schematic())
        self.at("where does that")
        self.play(FadeOut(blind_ray), FadeOut(label), run_time=0.72)
        self.play(FadeIn(star), emphasize_area(star, 1.06, color=TEXT))
        gaze = gaze_line(eye, STAR_AT)
        self.play(Create(gaze), run_time=0.95)

        self.at("for your right eye")
        self.play(Indicate(outline, scale_factor=1.08, color=CORAL), emphasize_area(outline, 2.15),
                  eye.interior.animate(rate_func=there_and_back).set_fill(EYE_HIGHLIGHT),
                  run_time=2.15)
        ray = light_ray(STAR_AT, eye, eye.focus)
        self.at("the light sensing cells")
        self.play(draw_ray(ray, 0.92))
        cells = active_cells(eye)
        self.play(LaggedStart(*(FadeIn(d) for d in cells), lag_ratio=0.2), run_time=0.42)
        _, signal = signal_from(eye, nerve)
        self.at("send signals from")
        self.play(travelling_packet(signal, BLUE, 2.38), FadeIn(brain, run_time=1.22),
                  show_sensing(eye, 1.25))

        self.at("eyes catch light")
        self.play(travelling_packet(ray, GOLD, 0.95), run_time=0.95)
        self.at("the brain builds")
        self.play(FadeIn(strip), travelling_packet(signal, BLUE, 1.30), restore_eye(eye),
                  run_time=1.30)
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        eye, cable, _, brain, strip = close_world()
        star, outline = target_star(), blind_outline()
        gaze = gaze_line(eye, STAR_AT)
        star_ray = light_ray(STAR_AT, eye, eye.focus)
        cells = active_cells(eye)
        triangle, ray, arrow, turn_path = prediction_objects(eye)
        self.add(horizon(), eye, cable, brain, strip, star, gaze, outline, star_ray, cells, schematic())
        self.at("now imagine looking")
        self.play(FadeOut(strip), FadeOut(brain), FadeOut(cable),
                  FadeOut(star_ray), FadeOut(cells), run_time=1.22)
        self.at("straight ahead with")
        self.play(travelling_packet(gaze, TEXT, 1.65, width=21, opacity=0.70),
                  eye.interior.animate.set_fill("#246060"),
                  run_time=1.65, rate_func=there_and_back)

        self.at("a triangle sits")
        self.play(FadeIn(triangle), run_time=0.70)
        self.at("sits to the right")
        self.play(draw_ray(ray, 2.72))
        self.at("suppose you turn")
        self.play(Create(arrow), travelling_packet(turn_path, TEXT, 2.05, width=16),
                  emphasize_area(triangle, 2.05, color=GOLD, opacity=0.78),
                  run_time=2.05)
        self.at("come into view", lead=0)
        self.play(FadeIn(prediction_question()), rate_func=linear, run_time=1.6)
        self.finish()


class S06PredictPause(PredictPause):
    QUESTION = QUESTION
    CARD = QUESTION_STYLE
    SECONDS = 4.5

    def construct(self):
        eye, _, _, _, _ = close_world()
        triangle, ray, arrow, _ = prediction_objects(eye)
        self.add(horizon(), eye, target_star(), gaze_line(eye, STAR_AT),
                 blind_outline(), triangle, ray, arrow, prediction_question(), schematic())
        self.wait(self.SECONDS)


class S07Reveal(SpokenScene):
    def construct(self):
        eye, cable, _, _, _ = close_world()
        turned, turned_cable, turned_nerve, brain, _ = close_world(TURN)
        outline, star = blind_outline(), target_star()
        triangle, missed, arrow, _ = prediction_objects(eye)
        gaze = gaze_line(eye, STAR_AT)
        visible = boxed_label("Visible", TEXT, size=44, box=(2.89, 0.98), stroke=0,
                              fill_opacity=1).move_to(point(-4.57, QUESTION_STYLE["y"]))
        visible.box.set_fill("#2F7A7B")
        self.add(horizon(), eye, star, gaze, outline, triangle, missed, arrow, visible, schematic())
        self.at("the gap in")
        self.play(eye.exit_arc.animate.set_stroke(width=13), mark_nerve_exit(eye, 0.78))
        self.play(FadeOut(arrow), FadeOut(missed), FadeOut(gaze), FadeIn(cable), run_time=0.62)

        self.at("moves with the eye")
        self.play(Rotate(eye, TURN, about_point=CLOSE_CENTER),
                  Transform(cable, turned_cable),
                  outline.animate.move_to(TURNED_BLIND_AT), run_time=2.25)
        self.remove(eye)
        self.add(turned)
        aimed = gaze_line(turned, TRIANGLE_AT)
        self.play(Create(aimed), run_time=0.57)

        ray = light_ray(TRIANGLE_AT, turned, turned.focus)
        self.at("now light from")
        self.play(draw_ray(ray, 1.88))
        self.at("on working cells")
        cells = active_cells(turned)
        self.play(LaggedStart(*(FadeIn(d) for d in cells), lag_ratio=0.23), run_time=0.61)
        _, signal = signal_from(turned, turned_nerve)
        self.at("which sends signals")
        self.play(FadeIn(brain), travelling_packet(signal, BLUE, 2.32, width=12),
                  show_sensing(turned, 1.15))

        self.at("the blind spot stays")
        self.play(FadeOut(visible), restore_eye(turned),
                  Indicate(outline, color=CORAL, scale_factor=1.09),
                  emphasize_area(outline, 1.24), run_time=1.24)
        self.at("where you look")
        self.play(ShowPassingFlash(aimed.copy().set_stroke(TEXT, width=4.5),
                                   time_width=0.65),
                  emphasize_area(triangle, 1.18, color=GOLD), run_time=1.18)
        self.finish()


class S08TwoEyesOverlap(SpokenScene):
    def construct(self):
        turned, cable, _, brain, _ = close_world(TURN)
        left, right, lc, rc, _, _, wide_brain, _ = wide_world()
        triangle, outline = triangle_target(), blind_outline(TURNED_BLIND_AT)
        ray = light_ray(TRIANGLE_AT, turned, turned.focus)
        gaze, star, cells = gaze_line(turned, TRIANGLE_AT), target_star(), active_cells(turned)
        self.add(horizon(), turned, cable, brain, star, gaze, triangle, outline, ray, cells,
                 schematic())
        self.at("where you look changes")
        self.play(Indicate(outline, color=CORAL, scale_factor=1.08),
                  travelling_packet(ray, GOLD, 1.44, width=28), run_time=1.44)
        self.at("which part of")
        self.play(ReplacementTransform(turned, right), ReplacementTransform(cable, rc),
                  ReplacementTransform(brain, wide_brain), FadeIn(left), FadeIn(lc),
                  FadeOut(triangle), FadeOut(outline), FadeOut(gaze), FadeOut(star),
                  FadeOut(ray), FadeOut(cells), run_time=2.45)

        card = index_card(point(0, 2.51), 3.36)
        self.at("for another test")
        self.play(FadeOut(wide_brain), FadeOut(lc), FadeOut(rc),
                  FadeIn(card, shift=UP * 0.24), run_time=1.20)
        lid = closed_eye(left)
        self.at("compare one eye")
        self.play(FadeIn(lid), run_time=0.53)
        self.at("with two")
        self.play(FadeOut(lid), run_time=0.62)
        self.at("you change just")
        self.play(left.interior.animate.set_fill("#246060"),
                  rate_func=there_and_back, run_time=1.55)
        self.finish()


def filling_in_view(right):
    center = point(5.50, HORIZON_Y)
    gap = blind_outline(center)
    flank_rays = [
        light_ray(center + RIGHT * dx, right, right.ticks[i].get_center(), width=4.2)
        for dx, i in ((-0.76, 4), (0.67, 1))
    ]
    return gap, flank_rays


class S09PerceptualFillingIn(SpokenScene):
    def construct(self):
        left, right, _, rc, _, rp, brain, strip = wide_world()
        card = index_card(point(0, 2.51), 3.36)
        lid = closed_eye(left)
        sky, tag = horizon(), schematic()
        gap, rays = filling_in_view(right)
        self.add(sky, left, right, card, tag)
        self.at("even with one eye")
        self.play(FadeOut(card), FadeIn(lid), run_time=1.25)
        self.at("the gap can be")
        self.play(Create(gap), run_time=1.21)

        self.at("the brain uses")
        self.play(FadeIn(brain), FadeIn(rc), run_time=0.86)
        self.at("sees around the gap")
        self.play(LaggedStart(*(draw_ray(r, 1.05) for r in rays), lag_ratio=0.36), run_time=1.42)
        _, signal = signal_from(right, rp, source=right.ticks[4].get_center())
        self.at("so the missing patch")
        self.play(travelling_packet(signal, BLUE, 1.86))
        self.play(FadeIn(strip), run_time=0.94)

        filling = T("perceptual\nfilling-in", 34, PURPLE).move_to(FILLING_LABEL_AT)
        self.at("is called perceptual")
        self.play(FadeIn(filling), run_time=0.55)
        self.play(scene_strip_light(strip, 1.36))
        unknown = T("How does it\nhappen?", 34, TEXT).move_to(filling)
        self.at("how the brain")
        self.play(swap(filling, unknown, run_time=0.93))
        self.finish()


def comparison_view(center, gap_dx, gap_scale):
    scene_center = center + UP * 1.18
    scene = horizon(scene_center, width=5.83, height=1.2)
    gap = blind_outline(scene_center + RIGHT * gap_dx).scale(gap_scale)
    star = Star(n=4, outer_radius=0.18, inner_radius=0.06, stroke_width=0,
                fill_color=WHITE, fill_opacity=1).move_to(scene_center).set_z_index(9)
    eye = eye_cutaway(center + DOWN * 1.08, 0.86)
    return VGroup(scene, star, gap, eye), gap


class S10NormalFeature(SpokenScene):
    def construct(self):
        left, right, lc, rc, _, _, brain, strip = wide_world()
        sky, tag = horizon(), schematic()
        old_gap, rays = filling_in_view(right)
        lid = closed_eye(left)
        unknown = T("How does it\nhappen?", 34, TEXT).move_to(FILLING_LABEL_AT)
        for layer, color in zip(strip, LIT_STRIP):
            layer.set_fill(color)
        other, other_gap = comparison_view(point(-3.18, 0.88), 1.58, 0.80)
        original, original_gap = comparison_view(point(3.18, 0.88), 1.76, 1.0)
        self.add(sky, left, right, lid, rc, brain, strip, old_gap, *rays, unknown, tag)
        self.at("blind spot size")
        self.play(FadeOut(unknown), FadeOut(rc), FadeOut(brain), FadeOut(strip),
                  FadeOut(lid), *(FadeOut(r) for r in rays), run_time=0.65)
        self.play(FadeOut(sky), FadeOut(old_gap), FadeOut(left), FadeOut(right),
                  FadeIn(original), FadeIn(other), run_time=1.12)

        heading = caption("Different people", 34, TEXT, y=-1.99).set_x(0)
        self.at("vary among people")
        self.play(FadeIn(heading), run_time=0.55)
        self.at("every human eye")
        self.play(Indicate(original_gap, color=CORAL, scale_factor=1.07),
                  Indicate(other_gap, color=CORAL, scale_factor=1.07),
                  emphasize_area(original_gap, 1.80), emphasize_area(other_gap, 1.80),
                  other[3].interior.animate.set_fill(EYE_HIGHLIGHT),
                  original[3].interior.animate.set_fill(EYE_HIGHLIGHT),
                  run_time=1.80)
        self.at("finding yours shows")
        self.play(FadeOut(heading), other[3].interior.animate.set_fill(EYE_INTERIOR),
                  original[3].interior.animate.set_fill(EYE_INTERIOR), run_time=0.46)
        self.play(mark_nerve_exit(other[3], 2.20), mark_nerve_exit(original[3], 2.20))

        self.at("this activity is")
        left, right, lc, rc, _, _, brain, strip = wide_world()
        self.play(FadeOut(other), FadeOut(original), FadeIn(horizon()), FadeIn(left), FadeIn(right),
                  FadeIn(lc), FadeIn(rc), FadeIn(brain), FadeIn(strip), run_time=1.74)
        cards = activity_cards()
        self.at("two index cards")
        self.play(FadeIn(cards[0], shift=DOWN * 0.33), run_time=0.82)
        self.play(FadeIn(cards[1], shift=DOWN * 0.33), run_time=0.82)
        self.at("you and your child")
        first, second = activity_cards(width=4.2)
        self.play(Transform(cards[0], first), Transform(cards[1], second), run_time=1.33)
        self.finish()


class S11Handoff(SpokenScene):
    def construct(self):
        left, right, lc, rc, lp, rp, brain, strip = wide_world()
        sky, tag = horizon(), schematic()
        anatomy = VGroup(sky, brain, strip, lc, rc, left, right, tag)
        plain, striped = activity_cards(width=4.2)
        self.add(anatomy, plain, striped)
        self.at("predict first as")
        textless_plain, textless_striped = activity_cards(width=5.45, y=0.30)
        self.play(FadeOut(anatomy), Transform(plain, textless_plain),
                  Transform(striped, textless_striped), run_time=1.24)
        cross1, dot = card_marks(plain)
        cross2, stripe = card_marks(striped, striped=True)
        self.at("compare one eye")
        self.play(Create(cross1), FadeIn(dot), run_time=1.03)
        self.at("switch eyes")
        self.play(Create(cross2), run_time=0.85)
        self.at("a broken colored stripe")
        self.play(FadeIn(stripe), run_time=0.80)

        self.at("write or draw")
        cards = VGroup(plain, striped, cross1, dot, cross2, stripe)
        self.play(cards.animate.scale(4.8 / plain.width).set_y(1.15), run_time=0.50)
        sheet, pencil = observation_materials()
        self.play(LaggedStart(FadeIn(sheet, shift=UP * 0.28), FadeIn(pencil, shift=UP * 0.20),
                              lag_ratio=0.50, run_time=1.24))
        self.at("those cards help")
        self.play(FadeOut(VGroup(cards, sheet, pencil)),
                  FadeIn(anatomy), run_time=1.14)
        rays = wide_rays(left, right)
        self.at("what the eyes pick")
        self.play(LaggedStart(*(draw_ray(r, 0.95) for r in rays), lag_ratio=0.16), run_time=1.12)
        self.at("and what the brain")
        self.play(travelling_packet(signal_from(left, lp)[1], BLUE, 1.25),
                  travelling_packet(signal_from(right, rp)[1], BLUE, 1.25), run_time=1.25)
        self.finish()


class S12End(EndCard):
    LINE = "The brain builds a picture from what your eyes catch."
