"""Two Eyes, One Aim. Positions and sight fields are schematic.

Cream: heads, hands and objects. Slate and grey: table, wall and eye cover.
Yellow: incoming light. Green: nerve signals. Blue: left eye and its view.
Orange: right eye and its view. Teal: shared vision and the brain's depth cue.
"""

from bp_parts import *
from bp_style import EndCard

CREAM = "#F3DEBD"
ORANGE = "#F2A65A"
SLATE = "#2B374A"
SLATE_FOCUS = "#40566E"
WALL = "#586678"
SKIN = "#51453F"
PAPER = "#E9DCC6"
HAND_FILL = "#B99A7B"
VIEWS = (BLUE, ORANGE)
TABLE_LEFT = -2.425


def xy(x, y):
    return np.array([x, y, 0.0])


def outline(start, segments, stroke, fill, width=3, opacity=1):
    shape = VMobject(stroke_color=stroke, stroke_width=width, fill_color=fill, fill_opacity=opacity)
    shape.start_new_path(xy(*start))
    for handle_a, handle_b, end in segments:
        shape.add_cubic_bezier_curve_to(xy(*handle_a), xy(*handle_b), xy(*end))
    return shape.close_path()


def side_eye(color):
    lens = Ellipse(width=0.53, height=0.40, color=color, stroke_width=3,
                   fill_color=BG, fill_opacity=1)
    iris = Dot(xy(0.12, 0), radius=0.105, color=color)
    return VGroup(lens, iris)


def head():
    profile = outline((1.37, 0), [
        ((1.35, 0.2), (0.96, 0.26), (0.99, 0.52)),
        ((1.38, 1.77), (0.20, 2.14), (-0.50, 1.89)),
        ((-2.02, 1.52), (-2.02, -1.52), (-0.50, -1.89)),
        ((0.20, -2.14), (1.38, -1.77), (0.99, -0.52)),
        ((0.96, -0.26), (1.35, -0.2), (1.37, 0)),
    ], CREAM, SKIN)
    eyes = VGroup(side_eye(BLUE).move_to(xy(1.01, 0.78)),
                  side_eye(ORANGE).move_to(xy(1.01, -0.78)))
    brain = outline((0.51, 0), [
        ((0.76, 0.33), (0.43, 0.73), (0.10, 0.65)),
        ((-0.08, 0.94), (-0.49, 0.82), (-0.62, 0.58)),
        ((-1.03, 0.64), (-1.20, 0.29), (-1.03, 0)),
        ((-1.20, -0.29), (-1.03, -0.64), (-0.62, -0.58)),
        ((-0.49, -0.82), (-0.08, -0.94), (0.10, -0.65)),
        ((0.43, -0.73), (0.76, -0.33), (0.51, 0)),
    ], TEAL, TEAL, opacity=0.43)
    fold = CubicBezier(xy(-0.98, 0), xy(-0.48, 0.16), xy(0.02, -0.16), xy(0.50, 0),
                       color=TEAL, stroke_width=2)
    layers = VGroup(*[
        Arc(radius=0.20, start_angle=2.2, angle=1.88, arc_center=eye.get_center(),
            color=YELLOW, stroke_width=4) for eye in eyes
    ])
    brain_shape = VGroup(brain, fold).scale(1.15)
    return VGroup(profile, eyes, brain_shape, layers)


def vessel(paper=False):
    color = PAPER if paper else CREAM
    rim = Circle(radius=0.84, color=color, stroke_width=4,
                 fill_color=SKIN if paper else "#60696D", fill_opacity=1)
    inside = Circle(radius=0.66, color=color, stroke_width=2,
                    fill_color="#373135" if paper else "#46565F", fill_opacity=1)
    base = Circle(radius=0.37, color=color, stroke_width=1.5, stroke_opacity=0.55)
    return VGroup(rim, inside, base)


def hand(color=CREAM, fill=HAND_FILL):
    return outline((-1.18, -0.24), [
        ((-0.77, -0.28), (-0.34, -0.42), (0.06, -0.32)),
        ((0.46, -0.24), (1.01, -0.18), (1.06, -0.04)),
        ((1.12, 0.08), (0.92, 0.12), (0.66, 0.10)),
        ((0.51, 0.09), (0.31, 0.08), (0.21, 0.09)),
        ((0.38, 0.22), (0.64, 0.37), (0.52, 0.48)),
        ((0.37, 0.59), (0.06, 0.43), (-0.19, 0.33)),
        ((-0.46, 0.21), (-0.86, 0.27), (-1.18, 0.28)),
        ((-1.25, 0.15), (-1.25, -0.10), (-1.18, -0.24)),
    ], color, fill)


def scope():
    return scope_tag(size=28, color=TEXT)


def tabletop(close=False, paper=False):
    """The same head, glass and wall in every overhead beat, at two camera scales."""
    surface = RoundedRectangle(width=8.75, height=5.60, corner_radius=0.32,
                               stroke_color=WALL, stroke_width=2, fill_color=SLATE,
                               fill_opacity=1)
    surface.move_to(xy(TABLE_LEFT + surface.width / 2, 0.12)).set_z_index(-5)
    wall = Line(xy(6.01, -2.48), xy(6.01, 2.72), color=WALL, stroke_width=15).set_z_index(-4)
    observer = head().shift(xy(-4.12, 0.12))
    target = vessel(paper).move_to(xy(2.03, 0.12))
    if close:
        observer.scale(1.16, about_point=xy(-4.12, 0.12)).shift(RIGHT * 0.22)
        target.scale(1.16).shift(LEFT * 0.28)
    face, eyes, brain, layers = observer
    return surface, wall, face, eyes, brain, layers, target


def overhead(scene, world, brain=False):
    surface, wall, face, eyes, brain_shape, _, target = world
    scene.add(surface, wall, face, eyes, target, scope())
    if brain:
        scene.add(brain_shape)


def eye_cover(eye):
    cover = hand(TEXT, GREY).scale(0.72).rotate(PI).move_to(eye.get_center() + xy(0.48, -0.08))
    return cover.set_fill(opacity=0.94).set_z_index(2)


def reaching_hand(target, lifted=False):
    rest = hand().move_to(xy(-1.04, -1.91)).rotate(0.27)
    if lifted:
        rest.shift(target.get_left() + xy(-0.05, -0.18) - rest.get_right())
    return rest


def ray(source, target, color, width=3):
    return Line(source, target, color=color, stroke_width=width)


def sightlines(eyes, target):
    return VGroup(*[ray(eye.get_right(), target.get_left() + vertical * 0.18, color, 16)
                    for eye, color, vertical in zip(eyes, VIEWS, (UP, DOWN))])


def light_paths(eyes, target):
    return [ray(target.get_left() + vertical * 0.20, eye.get_center() + LEFT * 0.11, YELLOW)
            for eye, vertical in zip(eyes, (UP, DOWN))]


def nerve_paths(eyes, brain):
    return [CubicBezier(eye.get_center() + LEFT * 0.19,
                        eye.get_center() + LEFT * 0.49,
                        brain.get_center() + RIGHT * 0.71 + vertical * 0.40,
                        brain.get_center() + vertical * 0.24, color=GREEN, stroke_width=2.5)
            for eye, vertical in zip(eyes, (UP, DOWN))]


def packets(paths, color, seconds, radius=0.14):
    """Send brief, staggered packets along each route for the narrated beat."""
    streams = []
    for path in paths:
        pulses = []
        for _ in range(3):
            dot = Dot(path.get_start(), radius=radius, color=color).set_z_index(3)
            pulses.append(Succession(
                FadeIn(dot, run_time=0.12),
                MoveAlongPath(dot, path, rate_func=linear, run_time=0.9),
                FadeOut(dot, run_time=0.16),
            ))
        streams.append(LaggedStart(*pulses, lag_ratio=0.58, rate_func=linear))
    flashes = [ShowPassingFlash(path.copy().set_stroke(color, width=38, opacity=0.86),
                                time_width=0.63, run_time=2.16)
               for path in paths]
    return AnimationGroup(*streams, *flashes, lag_ratio=0.14, run_time=seconds, rate_func=linear)


def rim_glint(target):
    return Arc(radius=target.width / 2, start_angle=2.21, angle=1.05,
               arc_center=target.get_center(), color=YELLOW, stroke_width=5)


def rim_focus(target, color=CREAM):
    r = target.width / 2
    return Annulus(inner_radius=r * 0.67, outer_radius=r, fill_color=color,
                   fill_opacity=0.87, stroke_width=0).move_to(target)


def gap_marker(face, target, y):
    start = xy(max(face.get_right()[0] + 0.18, TABLE_LEFT + 0.13), y)
    finish = xy(target.get_left()[0] - 0.18, y)
    band = RoundedRectangle(width=finish[0] - start[0], height=0.51, corner_radius=0.08,
                            stroke_width=0, fill_color=TEAL, fill_opacity=0.72).move_to((start + finish) / 2)
    return VGroup(band, DashedLine(start, finish, dash_length=0.18, color=TEXT, stroke_width=6),
                  *[Line(p + DOWN * 0.28, p + UP * 0.28, color=TEAL, stroke_width=7)
                    for p in (start, finish)])


def depth_bar(face, target, y=0.12):
    x1 = max(face.get_right()[0] + 0.16, TABLE_LEFT + 0.13)
    x2 = target.get_left()[0] - 0.17
    return RoundedRectangle(width=x2 - x1, height=0.52, corner_radius=0.085,
                            stroke_color=TEAL, stroke_width=3, fill_color=TEAL,
                            fill_opacity=0.78).move_to(xy((x1 + x2) / 2, y))


def clue_badge():
    return boxed_label("More than one clue", color=TEAL, size=33, pad=0.21,
                       fill_opacity=0.31).move_to(xy(-0.90, -3.25))


class S00Hook(SpokenScene):
    def construct(self):
        world = tabletop()
        overhead(self, world)
        _, _, face, _, _, _, glass = world
        reach = reaching_hand(glass)
        touch = reaching_hand(glass, lifted=True)
        self.at("reaching for a glass")
        self.play(FadeIn(reach), run_time=0.45)
        self.play(reach.animate.shift(xy(0.65, 0.38)), run_time=2.55)

        self.at("how does your brain")
        gap = gap_marker(face, glass, 0.40)
        question = place_label(T("?", 64, TEAL), gap, dirs=(UP,), buff=0.22)
        self.play(GrowFromEdge(gap, LEFT), run_time=0.82)
        self.play(GrowFromCenter(question), run_time=0.48)
        self.play(ShowPassingFlash(rim_glint(glass), time_width=0.7), run_time=1.35)

        self.at("your eyes never touch")
        self.play(FadeOut(question), FadeOut(gap), run_time=0.40)
        self.play(Transform(reach, touch), run_time=3.35, rate_func=smooth)
        self.at("right at the rim", lead=0)
        rim = rim_focus(glass)
        self.play(FadeIn(rim), run_time=0.45)
        self.play(FadeOut(rim), run_time=0.73)
        self.at("relies on that same")
        gap = gap_marker(face, glass, 0.92)
        self.play(GrowFromEdge(gap, LEFT), run_time=1.03)
        self.play(FadeOut(gap), run_time=0.68)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Two Eyes, One Aim"
    TITLE = "Two Eyes, One Aim"

    def construct(self):
        world = tabletop()
        overhead(self, world)
        glass = world[-1]
        self.add(reaching_hand(glass, lifted=True))
        title = T(self.TITLE, 48, font=TITLE_FONT).move_to(xy(1.45, 2.24))
        self.play(FadeIn(title), run_time=0.48)
        self.play(ShowPassingFlash(rim_glint(glass), time_width=0.75), run_time=1.10)
        self.play(FadeOut(title), run_time=0.42)


class S02LightToBrain(SpokenScene):
    def construct(self):
        world = tabletop()
        overhead(self, world)
        _, _, face, eyes, brain, _, glass = world
        close = tabletop(close=True)
        layers = close[5]
        reach = reaching_hand(glass, lifted=True)
        self.add(reach)
        self.at("vision begins")
        self.play(Transform(face, close[2]), Transform(eyes, close[3]), Transform(glass, close[6]),
                  FadeOut(reach, shift=xy(-0.60, -0.30)), run_time=2.4)
        brain = close[4]

        self.at("light bounces off")
        paths = light_paths(eyes, glass)
        self.play(ShowPassingFlash(rim_glint(glass), time_width=0.8), run_time=0.65)
        self.play(LaggedStart(*[FadeIn(p.set_stroke(opacity=0.56)) for p in paths], lag_ratio=0.22),
                  run_time=0.45)
        self.play(packets(paths, YELLOW, 2.10, radius=0.16))
        self.at("light sensing layer")
        sensing = T("Light-sensing layer", 30, YELLOW).move_to(xy(-3.90, 3.29))
        eyes.set_z_index(2)
        layers.set_z_index(3)
        glows = VGroup(*[Circle(radius=0.42, fill_color=YELLOW, fill_opacity=0.76, stroke_width=0)
                         .move_to(eye.get_center() + LEFT * 0.21).set_z_index(1) for eye in eyes])
        self.play(LaggedStart(*[Create(arc.set_stroke(width=9)) for arc in layers], lag_ratio=0.19),
                  FadeIn(glows), run_time=0.80)
        self.play(FadeIn(sensing), run_time=0.42)

        self.at("signals then travel")
        paths_in = nerve_paths(eyes, brain)
        self.play(FadeOut(glows), *[FadeOut(p) for p in paths], run_time=0.39)
        self.play(*[Create(p) for p in paths_in], run_time=0.52)
        self.play(packets(paths_in, GREEN, 1.55), FadeIn(brain, run_time=0.8), run_time=1.55)
        self.at("using visual clues")
        depth = depth_bar(face, glass)
        self.play(FadeOut(sensing), FadeOut(layers), *[FadeOut(p) for p in paths_in], run_time=0.45)
        self.play(GrowFromEdge(depth, LEFT), run_time=4.75, rate_func=linear)
        self.at("that ability is")
        name = caption("Depth perception", size=33, color=TEAL)
        self.play(FadeIn(name), run_time=0.65)
        self.finish()


def projection(eye, target, focal):
    """Horizontal pinhole projection relative to a fixed seam on the far wall."""
    wall_seam = xy(6.01, 0.12)
    slope = lambda p: (p[1] - eye[1]) / (p[0] - eye[0])
    return -focal * (slope(target) - slope(wall_seam))


def glass_profile():
    body = Polygon(xy(-0.72, 0.76), xy(-0.49, -0.81), xy(0.49, -0.81), xy(0.72, 0.76),
                   color=CREAM, stroke_width=3.4, fill_color="#5F6D7B", fill_opacity=1)
    top = Ellipse(width=1.44, height=0.34, color=CREAM, stroke_width=3.4,
                  fill_color="#455463", fill_opacity=1).move_to(xy(0, 0.76))
    base = ArcBetweenPoints(xy(-0.49, -0.62), xy(0.49, -0.62), angle=0.42, color=CREAM,
                            stroke_width=1.7)
    return VGroup(body, top, base)


def wall_view(x, y, width, h):
    surface = Rectangle(width=width, height=h, stroke_width=0, fill_color=SLATE,
                        fill_opacity=1).move_to(xy(x, y)).set_z_index(-4)
    seam = Line(xy(x, y - h / 2), xy(x, y + h / 2), color=WALL, stroke_width=5).set_z_index(-3)
    return VGroup(surface, seam)


def paired_views(eyes, glass):
    panels = TwoPanel("Left eye", "Right eye", colors=VIEWS, top=2.92, bottom=-2.64, size=34)
    walls, images = VGroup(), VGroup()
    for side, eye in zip(("left", "right"), eyes):
        center, width, height = panels.area(side)
        walls.add(wall_view(*center[:2], width, height))
        displacement = projection(eye.get_center(), glass.get_center(), focal=7.5)
        images.add(glass_profile().scale(1.60).move_to(center + RIGHT * displacement))
    return panels, walls, images


class S03TwoAngles(SpokenScene):
    def construct(self):
        world = tabletop(close=True)
        overhead(self, world, brain=True)
        surface, wall, face, eyes, brain, _, glass = world
        depth = depth_bar(face, glass)
        name = caption("Depth perception", size=33, color=TEAL)
        self.add(depth, name)
        self.at("eye spacing gives")
        self.play(FadeOut(depth), FadeOut(name), FadeOut(brain), run_time=0.55)
        x = eyes.get_right()[0] + 0.25
        low, high = xy(x, eyes[1].get_y()), xy(x, eyes[0].get_y())
        spacing = VGroup(Line(low, high, color=TEXT, stroke_width=12),
                         *[Line(p, p + LEFT * 0.18, color=TEXT, stroke_width=6) for p in (low, high)])
        self.play(Create(spacing), run_time=1.65)
        self.at("a few centimeters")
        distance = T("A few centimeters", 30).move_to(xy(0.10, 1.65))
        self.play(FadeIn(distance, run_time=0.45),
                  AnimationGroup(*eye_emphasis(eyes), lag_ratio=0.32, run_time=1.26))
        self.at("each eye views", lead=0.6)
        self.play(FadeOut(distance), FadeOut(spacing), run_time=0.40)

        self.at("each eye views")
        lines = sightlines(eyes, glass)
        self.play(LaggedStart(*[Create(line) for line in lines], lag_ratio=0.42), run_time=1.60)
        self.at("slightly different angle")
        self.play(*[ShowPassingFlash(line.copy().set_stroke(width=22), time_width=0.65)
                    for line in lines], run_time=1.25)
        self.at("that small difference", lead=0.37)
        panels, walls, images = paired_views(eyes, glass)
        frames = VGroup(panels.left_frame, panels.right_frame)
        headings = VGroup(panels.left_head, panels.right_head)
        self.play(FadeOut(surface), FadeOut(wall), FadeOut(face), FadeOut(eyes), FadeOut(lines),
                  ReplacementTransform(glass, images), FadeIn(frames), FadeIn(walls), run_time=0.88)
        self.play(FadeIn(headings), run_time=0.31)
        self.at("is binocular disparity")
        label = caption("Binocular disparity", size=33, color=TEAL)
        self.play(FadeIn(label), run_time=0.64)
        self.at("comparing both views")
        _, _, _, _, _, _, glass = tabletop(close=True)
        self.play(FadeOut(headings), FadeOut(label), run_time=0.25)
        self.play(FadeOut(frames), FadeOut(walls), ReplacementTransform(images, glass),
                  FadeIn(surface), FadeIn(wall), FadeIn(face), FadeIn(eyes), FadeIn(lines), run_time=0.86)
        self.play(FadeIn(brain), run_time=0.40)
        self.play(packets(nerve_paths(eyes, brain), GREEN, 1.10))
        self.at("distance clue for aiming", lead=0.38)
        reach = reaching_hand(glass)
        self.add(reach)
        self.play(Transform(reach, reaching_hand(glass, lifted=True)), run_time=1.48)
        self.finish()


class S04GuidingIdea(SpokenScene):
    def construct(self):
        world = tabletop(close=True)
        overhead(self, world, brain=True)
        _, _, face, eyes, brain, _, glass = world
        reach = reaching_hand(glass, lifted=True)
        left, right = sightlines(eyes, glass)
        self.add(reach, left, right)
        full = tabletop()
        full_left, full_right = sightlines(full[3], full[-1])
        cover = eye_cover(full[3][1])
        self.at("now cup one hand")
        self.play(Transform(face, full[2]), Transform(eyes, full[3]), Transform(brain, full[4]),
                  Transform(glass, full[-1]), Transform(left, full_left), Transform(right, full_right),
                  FadeOut(reach), run_time=1.0)
        self.play(FadeIn(cover, shift=DOWN * 1.01), run_time=2.1)
        self.at("covering that eye")
        self.play(Uncreate(right.reverse_direction()), run_time=2.05)
        self.at("leaving just one view")
        open_view = left.copy().set_stroke(interpolate_color(ManimColor(BLUE), ManimColor(TEXT), 0.38),
                                           width=34)
        self.play(ShowPassingFlash(open_view, time_width=0.72), run_time=1.65)
        light = light_paths(eyes, glass)[0]
        nerve = nerve_paths(eyes, brain)[0]
        self.at("yet depth perception")
        self.play(packets([light], YELLOW, 1.55, radius=0.23))
        self.play(packets([nerve], GREEN, 1.32), brain[0].animate.set_fill(opacity=0.75), run_time=1.32)
        self.at("the only clue")
        clue = clue_badge()
        self.play(FadeIn(clue), run_time=0.6)
        self.at("eyes catch light")
        rim = rim_focus(glass, YELLOW)
        self.play(FadeIn(rim), run_time=0.36)
        self.play(packets([light], YELLOW, 1.20, radius=0.25), FadeOut(rim), run_time=1.20)
        self.at("brain uses clues")
        self.play(packets([nerve], GREEN, 1.0, radius=0.19))
        self.at("judge distance", lead=0.17)
        self.play(GrowFromEdge(depth_bar(face, glass, y=-0.05), LEFT), run_time=1.0)
        self.finish()


def far_marker():
    return RoundedRectangle(width=0.36, height=0.48, corner_radius=0.09, stroke_color=CREAM,
                            stroke_width=2.7, fill_color=SKIN, fill_opacity=1)


def single_view(eye, glass, marker):
    frame = RoundedRectangle(width=12.74, height=5.60, corner_radius=0.24,
                             color=BLUE, stroke_width=2.5).move_to(xy(0, 0.13))
    wall = wall_view(0, -0.13, 12.16, 4.40)
    heading = T("Open left eye", 34, BLUE).move_to(xy(0, 2.46))
    near_image = glass_profile().scale(1.45)
    far_image = far_marker().scale(1.70)
    near_image.move_to(xy(projection(eye, glass, focal=13), -0.57))
    far_image.move_to(xy(projection(eye, marker, focal=13), 1.38))
    return VGroup(frame, wall, heading), near_image, far_image


def shifting_view():
    world = tabletop()
    eye = world[3][0].get_center()
    glass = world[-1].get_center()
    marker = xy(4.62, 0.79)
    return eye, glass, marker


class S05ChangingAngles(SpokenScene):
    def construct(self):
        world = tabletop()
        overhead(self, world, brain=True)
        surface, wall, face, eyes, brain, _, glass = world
        cover = eye_cover(eyes[1])
        left = sightlines(eyes, glass)[0]
        brain[0].set_fill(opacity=0.75)
        clue = clue_badge()
        depth = depth_bar(face, glass, y=-0.05)
        self.add(cover, left, clue, depth)
        eye, target, marker = shifting_view()
        marker_on_table = far_marker().move_to(marker)
        self.at("watch what one")
        self.play(FadeOut(clue), FadeOut(brain), FadeOut(depth), FadeIn(marker_on_table), run_time=0.58)
        lean = ValueTracker(0)
        observer = VGroup(face, eyes, cover)
        self.add(observer)
        home = observer.get_center().copy()
        observer.add_updater(lambda m: m.move_to(home + UP * lean.get_value()))
        left.add_updater(lambda m: m.put_start_and_end_on(eyes[0].get_right(), glass.get_left() + UP * 0.18))
        self.at("when your head moves", lead=0.35)
        self.play(lean.animate.set_value(-0.55), run_time=2.15)
        self.at("leaning slowly side to side")
        self.play(lean.animate.set_value(0.57), run_time=2.72)
        observer.clear_updaters()
        left.clear_updaters()
        self.at("changing angles", lead=0.36)
        panel, near, far = single_view(eye + UP * lean.get_value(), target, marker)
        self.play(FadeOut(surface), FadeOut(wall), FadeOut(observer), FadeOut(left),
                  FadeIn(panel), ReplacementTransform(glass, near),
                  ReplacementTransform(marker_on_table, far), run_time=1.0)
        def bind_image(image, landmark):
            image.add_updater(lambda m: m.set_x(projection(eye + UP * lean.get_value(), landmark, focal=13)))
        bind_image(near, target)
        bind_image(far, marker)
        self.at("nearer objects seem")
        self.play(lean.animate.set_value(-0.67), run_time=4.15, rate_func=smooth)
        self.at("that faster shift")
        label = caption("Changing angles", size=33, color=BLUE)
        self.play(FadeIn(label), run_time=0.48)
        self.play(lean.animate.set_value(0), run_time=3.0, rate_func=smooth)
        self.finish()


def intersect(subject, boundary):
    """Clip a convex polygon against the counterclockwise edges of another."""
    result = list(subject)
    for a, b in zip(boundary, np.roll(boundary, -1, axis=0)):
        if not result:
            break
        side = b - a
        def offset(p):
            return side[0] * (p[1] - a[1]) - side[1] * (p[0] - a[0])
        vertices, result = result, []
        previous = vertices[-1]
        for current in vertices:
            old, new = offset(previous), offset(current)
            if (old >= 0) != (new >= 0):
                result.append(previous + (current - previous) * old / (old - new))
            if new >= 0:
                result.append(current)
            previous = current
    return result


def fields(eyes, directions, spread, radius, vertical_scale, window):
    """Circular sight sectors, clipped to the drawing area, and their intersection."""
    left, right, bottom, top = window
    boundary = np.array([xy(left, bottom), xy(right, bottom), xy(right, top), xy(left, top)])
    sectors = []
    for eye, heading in zip(eyes, directions):
        origin = eye.get_center()
        angles = np.deg2rad(np.linspace(heading - spread, heading + spread, 39))
        fan = [origin, *[origin + radius * xy(np.cos(a), vertical_scale * np.sin(a)) for a in angles]]
        sectors.append(intersect(fan, boundary))
    cones = [Polygon(*sector, stroke_color=color, stroke_width=2.2, stroke_opacity=0.78,
                     fill_color=color, fill_opacity=0.29).set_z_index(-2)
             for sector, color in zip(sectors, VIEWS)]
    if spread > 90:
        # Wide fans wrap behind the eyes. Clip to the front to get convex polygons for the shared view.
        front = max(eye.get_x() for eye in eyes)
        front_window = np.array([xy(front, bottom), xy(right, bottom), xy(right, top), xy(front, top)])
        sectors = [intersect(sector, front_window) for sector in sectors]
    overlap = Polygon(*intersect(sectors[0], sectors[1]), stroke_color=TEAL, stroke_width=2.6,
                      fill_color=TEAL, fill_opacity=0.61).set_z_index(-1)
    return (*cones, overlap)


class S06SharedZone(SpokenScene):
    def construct(self):
        eye, target, marker = shifting_view()
        panel, near, far = single_view(eye, target, marker)
        label = caption("Changing angles", size=33, color=BLUE)
        self.add(panel, near, far, label, scope())
        surface, wall, face, eyes, _, _, glass = tabletop()
        cover = eye_cover(eyes[1])
        back_marker = far_marker().move_to(marker)
        self.at("now lift the hand")
        self.play(FadeOut(panel), FadeOut(label), FadeIn(surface), FadeIn(wall), FadeIn(face), FadeIn(eyes),
                  FadeIn(cover), ReplacementTransform(near, glass),
                  ReplacementTransform(far, back_marker), run_time=0.85)
        self.play(FadeOut(cover, shift=xy(-0.20, -1.05)), FadeOut(back_marker), run_time=1.75)

        left, right, shared = fields(eyes, (11, -11), 47, 9, 0.80, (-2.8, 5.77, -2.18, 2.31))
        self.at("human eyes face forward")
        self.play(LaggedStart(GrowFromPoint(left, eyes[0].get_center()),
                              GrowFromPoint(right, eyes[1].get_center()), lag_ratio=0.45), run_time=1.92)
        self.at("their two views overlap")
        self.play(FadeIn(shared), run_time=1.18)
        shared_name = caption("Both eyes see", size=33, color=TEAL)
        self.play(FadeIn(shared_name), run_time=0.62)

        self.at("in that shared front")
        lines = sightlines(eyes, glass)
        self.play(LaggedStart(*[Create(line) for line in lines], lag_ratio=0.42),
                  shared.animate.set_fill(opacity=0.83), run_time=2.48)
        self.at("see an object at once")
        rim = rim_focus(glass)
        self.play(FadeIn(rim), run_time=0.62)
        self.play(FadeOut(rim), run_time=0.90)
        self.at("not every mammal")
        self.play(FadeOut(surface), FadeOut(wall), FadeOut(glass), FadeOut(left), FadeOut(right),
                  FadeOut(shared), FadeOut(lines), FadeOut(shared_name), run_time=1.60)
        self.finish()


def animal_face(kind):
    if kind == "cat":
        skull = outline((1.15, 0), [
            ((1.04, 0.33), (0.83, 0.59), (0.42, 0.68)),
            ((0.09, 0.91), (-0.22, 0.61), (-0.89, 1.23)),
            ((-0.99, 1.22), (-0.98, 0.77), (-0.89, 0.49)),
            ((-1.23, 0.13), (-1.23, -0.13), (-0.89, -0.49)),
            ((-0.98, -0.77), (-0.99, -1.22), (-0.89, -1.23)),
            ((-0.22, -0.61), (0.09, -0.91), (0.42, -0.68)),
            ((0.83, -0.59), (1.04, -0.33), (1.15, 0)),
        ], CREAM, SKIN)
        eyes = VGroup(*[side_eye(c).scale(0.82).move_to(xy(0.60, 0.40 * sign))
                        for sign, c in zip((1, -1), VIEWS)])
        animal = VGroup(skull, eyes)
    else:
        ears = VGroup(*[Ellipse(width=1.87, height=0.43, color=CREAM, stroke_width=2.7,
                                fill_color=SKIN, fill_opacity=1).rotate(-sign * 0.36)
                        .move_to(xy(-1.22, 0.63 * sign)) for sign in (1, -1)])
        skull = outline((1.11, 0), [
            ((0.98, 0.45), (0.56, 0.59), (0.20, 0.67)),
            ((-1.25, 0.93), (-1.25, -0.93), (0.20, -0.67)),
            ((0.56, -0.59), (0.98, -0.45), (1.11, 0)),
        ], CREAM, SKIN)
        eyes = VGroup(*[side_eye(c).scale(0.82).rotate(sign * 1.18).move_to(xy(0.17, 0.65 * sign))
                        for sign, c in zip((1, -1), VIEWS)])
        animal = VGroup(ears, skull, eyes)
    return animal, eyes


def comparison():
    animals, eye_pairs, labels, rows = VGroup(), [], VGroup(), VGroup()
    for kind, y, detail in (("cat", 1.48, "Forward eyes"), ("rabbit", -1.38, "Side eyes")):
        animal, eyes = animal_face(kind)
        if kind == "rabbit":
            animal.scale(0.80, about_point=ORIGIN).shift(xy(-1.10, y))
        else:
            animal.shift(xy(-1.65, y))
        animals.add(animal)
        eye_pairs.append(eyes)
        label = VGroup(T(kind.title(), 40, CREAM, font=TITLE_FONT), T(detail, 28, TEXT))
        label.arrange(DOWN, buff=0.15, aligned_edge=LEFT).move_to(xy(-6.07, y), aligned_edge=LEFT)
        labels.add(label)
        rows.add(RoundedRectangle(width=12.80, height=2.65, corner_radius=0.23,
                                  stroke_color=WALL, stroke_width=2, fill_color=SLATE,
                                  fill_opacity=1).move_to(xy(0, y)).set_z_index(-5))
    return rows, animals, eye_pairs, labels


def prediction_card():
    q = question_card("Wider shared front view?", ["Cat", "Rabbit"], y=3.34, left=-6.07,
                      size=36, chip_size=32, max_w=7.0, color=TEXT)
    for box, _ in q.chips:
        box.stretch_to_fit_width(box.width + 0.68).stretch_to_fit_height(box.height + 0.06)
        box.set_fill(GREY, opacity=0.75)
    q.chips.arrange(RIGHT, buff=0.32).move_to(xy(2.87, 3.33))
    return q


def eye_emphasis(eyes):
    emphasis = []
    for eye, color in zip(eyes, VIEWS):
        halo = Circle(radius=0.46, color=color, stroke_width=4.5, fill_color=color,
                      fill_opacity=0.68).move_to(eye).set_z_index(1)
        eye.set_z_index(2)
        emphasis.append(AnimationGroup(Indicate(eye, color=color, scale_factor=1.22),
                                       Succession(GrowFromCenter(halo), FadeOut(halo))))
    return emphasis


class S07Predict(SpokenScene):
    def construct(self):
        world = tabletop()
        _, _, profile, human_eyes, _, _, _ = world
        self.add(profile, human_eyes, scope())
        rows, animals, eye_pairs, labels = comparison()
        self.at("compare a cat")
        self.play(ReplacementTransform(VGroup(profile, human_eyes), animals[0]),
                  FadeIn(rows[0]), run_time=1.12)
        self.at("and a rabbit", lead=0.10)
        self.play(FadeIn(animals[1]), FadeIn(rows[1]), run_time=1.08)
        self.at("a cat's eyes face")
        self.play(AnimationGroup(*eye_emphasis(eye_pairs[0]), lag_ratio=0.36),
                  rows[0].animate.set_fill(SLATE_FOCUS), run_time=1.92)
        self.play(FadeIn(labels[0]), run_time=0.52)
        self.at("a rabbit's eyes sit")
        self.play(AnimationGroup(*eye_emphasis(eye_pairs[1]), lag_ratio=0.45),
                  rows[0].animate.set_fill(SLATE), rows[1].animate.set_fill(SLATE_FOCUS), run_time=2.05)
        self.play(FadeIn(labels[1]), run_time=0.52)
        self.at("which animal generally")
        question = prediction_card()
        self.play(FadeIn(question.question), rows[1].animate.set_fill(SLATE), run_time=0.82)
        self.at("see at once", lead=-0.29)
        self.play(FadeIn(question.chips, rate_func=linear), run_time=1.33)
        self.finish()


class S08PredictPause(NarratedScene):
    def construct(self):
        rows, animals, _, labels = comparison()
        self.add(rows, animals, labels, prediction_card(), scope())
        self.wait(self.narration_s)


def mammal_fields(eyes, kind):
    if kind == "cat":
        return fields(eyes, (8, -8), 58, 7.25, 0.41, (-3.84, 6.11, 0.30, 2.65))
    return fields(eyes, (85, -85), 95, 7.25, 0.70, (-4.25, 6.11, -2.55, -0.20))


class S09RevealTradeoff(SpokenScene):
    def construct(self):
        rows, animals, eye_pairs, labels = comparison()
        question = prediction_card()
        self.add(rows, animals, labels, question, scope())
        self.at("generally the cat")
        rows[0].set_fill(SLATE_FOCUS)
        picked = question.chips[0]
        focus = Ellipse(width=3.12, height=2.25, stroke_width=0, fill_color=TEAL,
                        fill_opacity=0.47).move_to(animals[0]).set_z_index(-3)
        self.play(FadeIn(focus), picked[0].animate.set_fill(TEAL, opacity=0.92).set_stroke(TEAL),
                  picked[1].animate.set_color(BG), run_time=0.62)
        self.at("across mammals")
        self.play(FadeOut(question), FadeOut(focus), rows[0].animate.set_fill(SLATE), run_time=0.52)
        self.at("eye placement is linked")
        self.play(AnimationGroup(*(eye_emphasis(eye_pairs[0]) + eye_emphasis(eye_pairs[1])),
                                 lag_ratio=0.43), run_time=2.65)

        self.at("forward facing eyes")
        cat_left, cat_right, cat_both = mammal_fields(eye_pairs[0], "cat")
        self.play(LaggedStart(GrowFromPoint(cat_left, eye_pairs[0][0].get_center()),
                              GrowFromPoint(cat_right, eye_pairs[0][1].get_center()),
                              lag_ratio=0.56), run_time=3.50)
        self.at("a wider shared front")
        wide = caption("Wider shared front", size=33, color=TEAL)
        self.play(FadeIn(cat_both), run_time=1.14)
        self.play(FadeIn(wide), run_time=0.53)

        self.at("side facing eyes")
        self.play(FadeOut(cat_both), FadeOut(cat_left), FadeOut(cat_right), FadeOut(wide), run_time=0.58)
        rabbit_left, rabbit_right, rabbit_both = mammal_fields(eye_pairs[1], "rabbit")
        self.play(LaggedStart(GrowFromPoint(rabbit_left, eye_pairs[1][0].get_center()),
                              GrowFromPoint(rabbit_right, eye_pairs[1][1].get_center()),
                              lag_ratio=0.45), run_time=3.02)
        self.add(rabbit_left, rabbit_right)
        self.at("a wider side and back")
        self.play(*[cone.animate(rate_func=there_and_back).set_fill(opacity=0.56)
                    for cone in (rabbit_left, rabbit_right)], run_time=2.0)
        self.at("both eyes share")
        narrow = caption("Smaller shared front", size=33, color=TEAL)
        self.play(FadeIn(rabbit_both), run_time=0.96)
        self.play(FadeIn(narrow), run_time=0.48)
        self.finish()


def ball_of_paper():
    points = [(0.01, 0.38), (0.28, 0.27), (0.38, 0.04), (0.29, -0.29), (0.05, -0.39),
              (-0.24, -0.28), (-0.38, -0.06), (-0.26, 0.24)]
    edge = Polygon(*[xy(*p) for p in points], stroke_color=CREAM, stroke_width=2.9,
                   fill_color=PAPER, fill_opacity=1)
    crease_a = VMobject(stroke_color=SKIN, stroke_width=1.9).set_points_as_corners(
        [xy(-0.26, 0.24), xy(-0.02, 0.08), xy(0.12, -0.20), xy(0.29, -0.29)])
    crease_b = VMobject(stroke_color=SKIN, stroke_width=1.9).set_points_as_corners(
        [xy(0.28, 0.27), xy(0.14, 0.10), xy(-0.02, 0.08), xy(-0.17, -0.12)])
    return VGroup(edge, crease_a, crease_b).set_z_index(2)


def ruler_picture():
    ruler = RoundedRectangle(width=3.57, height=0.42, corner_radius=0.07, stroke_color=CREAM,
                             stroke_width=2.4, fill_color=SKIN, fill_opacity=1).move_to(xy(3.47, -1.71))
    marks = VGroup(*[Line(xy(x, -1.55), xy(x, -1.55 - (0.18 if i % 5 == 0 else 0.10)),
                          color=CREAM, stroke_width=1.25)
                     for i, x in enumerate(np.linspace(1.89, 5.05, 21))])
    return VGroup(ruler, marks)


class S10ActivityAndReturn(SpokenScene):
    def construct(self):
        rows, animals, eye_pairs, labels = comparison()
        rabbit_fields = mammal_fields(eye_pairs[1], "rabbit")
        label = caption("Smaller shared front", size=33, color=TEAL)
        self.add(rows, animals, labels, *rabbit_fields, label, scope())
        surface, wall, face, eyes, brain, _, cup = tabletop(paper=True)
        self.at("at a flat table")
        self.play(FadeOut(labels), FadeOut(label), run_time=0.25)
        self.play(FadeOut(rows), *[FadeOut(f) for f in rabbit_fields],
                  FadeIn(surface), FadeIn(wall),
                  ReplacementTransform(animals, VGroup(face, eyes)), run_time=1.08)
        adult_hand = hand().rotate(PI + 0.50).move_to(xy(4.62, 1.98))
        self.at("stay beside your child", lead=0.15)
        self.play(FadeIn(adult_hand), run_time=1.16)
        self.at("use sturdy plastic")
        tape = Rectangle(width=2.18, height=0.41, stroke_width=0, fill_color=CREAM,
                         fill_opacity=0.43).move_to(cup).rotate(0.30).set_z_index(-1)
        self.play(FadeIn(tape), FadeIn(cup), run_time=1.25)
        self.at("a soft paper ball")
        ball = ball_of_paper().move_to(adult_hand.get_left() + xy(-0.03, 0.02))
        self.play(FadeIn(ball), run_time=0.51)
        self.at("and a ruler")
        ruler = ruler_picture()
        self.play(FadeIn(ruler), run_time=0.70)
        move = VGroup(adult_hand, ball)
        self.at("predict before each try")
        self.play(move.animate.shift(xy(-0.82, -0.32)), run_time=1.82)
        self.at("change one viewing rule")
        cover = eye_cover(eyes[1])
        self.play(FadeIn(cover, shift=UP * 0.54), run_time=1.01)
        self.play(FadeOut(cover, shift=DOWN * 0.56), run_time=0.80)

        self.at("your eyes gather light")
        cup_paths = light_paths(eyes, cup)
        ball_path = ray(ball.get_left(), eyes[0].get_center(), YELLOW)
        self.play(packets([*cup_paths, ball_path], YELLOW, 1.60))
        self.at("your brain reads")
        brain[0].set_fill(opacity=0.75)
        self.play(FadeIn(brain), packets(nerve_paths(eyes, brain), GREEN, 1.60), run_time=1.60)
        self.at("what sits near or far", lead=0.50)
        lines = sightlines(eyes, cup)
        self.play(LaggedStart(*[Create(line) for line in lines], lag_ratio=0.32), run_time=1.48)
        self.finish()


class S11End(EndCard):
    LINE = "Eyes catch light, and the brain uses clues to judge distance."
