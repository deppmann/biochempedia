"""One hallway, from a changing retinal outline to a changing speech percept.

Color map: BLUE door and trim; GOLD walker and visible speech; TEAL recorded
sound; TEXT reported percepts and teaching annotations; slate and gray hallway.
"""

from bp_parts import *
from bp_style import EndCard

SLATE = "#49586F"
SLATE_LIGHT = "#66768F"
WALL = "#8697AD"
WALL_SHADE = "#526078"
FLOOR = "#313A4C"
CEILING = "#283244"
METAL = "#65738B"
SCREEN = CEILING
INK = "#17202D"
DOOR_FILL = "#245675"
DOOR_INSET = "#2F6B8D"
GOLD_SHADE = "#AB752D"
GOLD_LIGHT = "#F4C66A"
DOOR_CLOSED = 0.0
DOOR_OPEN = 0.94
WIDE_SCREEN = (-2.60, 0.75, 5.05, 3.55)
CLOSE_SCREEN = (0.0, 0.18, 11.8, 6.18)
STUDY_SCREEN = (0.0, 0.75, 11.8, 5.0)
QUESTION = "Will it stay rectangular?"


def p(x, y):
    return np.array([x, y, 0.0])


def polygon(points, fill, edge=None, width=0):
    return Polygon(*points, fill_color=fill, fill_opacity=1,
                   stroke_color=edge or fill, stroke_width=width)


def plane(w, h, x, y, fill, edge=None, width=0):
    return Rectangle(width=w, height=h, fill_color=fill, fill_opacity=1,
                     stroke_color=edge or fill, stroke_width=width).move_to(p(x, y))


def segment(a, b, color=TEXT, width=3):
    return Line(a, b, color=color, stroke_width=width)


def hallway(light=0.5, tiled=True):
    """Fixed wall, pillar and tiled floor. Only the illumination can change."""
    warm = light < 0.5
    amount = 2 * abs(light - 0.5)
    wall_base = interpolate_color(ManimColor("#9E8B7F"), ManimColor(WALL), 0.5)
    floor_base = interpolate_color(ManimColor("#4C4350"), ManimColor(FLOOR), 0.5)
    wall = interpolate_color(wall_base, ManimColor("#BD9477" if warm else "#7896B9"), amount)
    ground = interpolate_color(floor_base, ManimColor("#59494B" if warm else "#364661"), amount)
    tiles = VGroup(
        plane(13.5, 5.45, 0, 0.90, wall),
        polygon([p(-6.75, 3.625), p(-4.91, 3.625), p(-4.91, -1.83),
                 p(-6.75, -2.48)], WALL_SHADE),
        polygon([p(6.75, 3.625), p(5.89, 3.625), p(5.89, -1.83),
                 p(6.75, -2.45)], WALL_SHADE),
        polygon([p(-6.75, -1.83), p(6.75, -1.83), p(6.75, -3.74),
                 p(-6.75, -3.74)], ground),
        plane(13.5, 0.12, 0, -1.80, METAL),
    )
    if tiled:
        for y in [-3.48, -2.77, -2.26]:
            tiles.add(segment(p(-6.74, y), p(6.74, y), "#79808A", 1.8))
        for x in [-6.45, -3.9, -1.3, 1.3, 3.9, 6.45]:
            tiles.add(segment(p(x, -3.73), p(3.25 + 0.30 * (x - 3.25), -1.87),
                              "#79808A", 1.7))
    pillar = VGroup(
        plane(0.52, 6.82, -6.49, 0.22, SLATE),
        polygon([p(-6.23, 3.63), p(-5.98, 3.42), p(-5.98, -2.94),
                 p(-6.23, -3.19)], SLATE_LIGHT),
    )
    return VGroup(tiles, pillar)


def door_points(angle):
    """Pinhole projection of a rigid leaf rotating away about its right edge."""
    hinge_x, eye_y, viewing_distance = 5.35, 0.36, 6.3

    def project(offset, height):
        depth = offset * np.sin(angle)
        scale = viewing_distance / (viewing_distance + depth)
        x = hinge_x - offset * np.cos(angle)
        return p(3.42 + (x - 3.42) * scale, eye_y + (height - eye_y) * scale)

    return [project(3.9, 2.48), project(0, 2.48),
            project(0, -1.90), project(3.9, -1.90)]


def doorway():
    trim = plane(4.17, 4.68, 3.40, 0.29, "#152338", BLUE, 4)
    floor = polygon([p(1.49, -1.47), p(4.0, -1.47), p(5.31, -1.99),
                     p(1.49, -1.99)], "#394755")
    return VGroup(trim, floor)


def leaf(angle=DOOR_CLOSED, light=0.5):
    a, b, c, d = door_points(angle)
    face = interpolate_color(ManimColor("#365572"), ManimColor(DOOR_FILL), light)
    rail = interpolate_color(ManimColor("#456985"), ManimColor(DOOR_INSET), light)
    handle_at = interpolate(interpolate(a, d, 0.52), interpolate(b, c, 0.52), 0.15)
    # The inset panel uses points on the same projected surface as the rim.
    margin = 0.10
    top_l, top_r = interpolate(a, b, margin), interpolate(b, a, margin)
    bot_l, bot_r = interpolate(d, c, margin), interpolate(c, d, margin)
    inset = polygon([interpolate(top_l, bot_l, 0.14), interpolate(top_r, bot_r, 0.14),
                     interpolate(top_r, bot_r, 0.83), interpolate(top_l, bot_l, 0.83)],
                    rail)
    return VGroup(polygon([a, b, c, d], face, BLUE, 3.2), inset,
                  Dot(handle_at, radius=0.075, color=TEXT),
                  segment(handle_at, handle_at + RIGHT * 0.21, TEXT, 4))


def screen(box):
    x, y, w, h = box
    return VGroup(
        RoundedRectangle(width=w, height=h, corner_radius=0.14, fill_color=SCREEN,
                         fill_opacity=1, stroke_color=SLATE_LIGHT, stroke_width=3).move_to(p(x, y)),
        plane(w - 0.22, h - 0.22, x, y, SCREEN),
    )


def wall_label(text, size, center):
    label = boxed_label(text, color=TEXT, size=size).move_to(center)
    label.box.set_fill(INK, opacity=1).set_stroke(width=0)
    return label


def oval(w, h, x, y, color, angle=0):
    return Ellipse(width=w, height=h, stroke_width=0, fill_color=color,
                   fill_opacity=1).rotate(angle).move_to(p(x, y))


def portrait(variant=0):
    """Bust artwork with the mouth anchored at the same point in each portrait."""
    skin, shade, hair = [
        ("#DBAD59", "#B77A40", "#59402E"),
        ("#BD833F", "#A26737", "#312B30"),
        ("#E4B974", "#BC884B", "#795239"),
    ][variant]
    shirt = ["#BA8537", "#76511F", "#E8B552"][variant]
    shoulders = Polygon(p(-2.04, -1.48), p(-1.88, -0.94), p(-0.59, -0.57),
                        p(0.61, -0.57), p(1.88, -0.94), p(2.04, -1.48),
                        fill_color=shirt, fill_opacity=1, stroke_width=0)
    neck = plane(0.75, 0.56, 0, -0.61, shade)
    collar = polygon([p(-0.48, -0.67), p(0, -0.97), p(0.48, -0.67),
                      p(0.32, -1.05), p(0, -1.20), p(-0.32, -1.05)], "#6F522D")
    head = oval(2.04, 2.01, 0, 0.56, skin)
    ears = VGroup(oval(0.28, 0.47, -0.99, 0.47, shade), oval(0.28, 0.47, 0.99, 0.47, shade))
    hairline = [
        [(-1.04, 0.72), (-1.05, 1.17), (-0.63, 1.56), (0.32, 1.69), (0.94, 1.39),
         (1.06, 0.82), (0.82, 1.10), (0.19, 1.08), (-0.41, 1.28), (-0.79, 1.11)],
        [(-1.05, 0.77), (-1.08, 1.24), (-0.83, 1.57), (-0.23, 1.70), (0.65, 1.63),
         (1.02, 1.29), (1.05, 0.76), (0.81, 1.06), (0.66, 1.27), (-0.68, 1.24)],
        [(-1.06, 0.55), (-1.12, 1.16), (-0.86, 1.55), (-0.31, 1.71), (0.49, 1.66),
         (0.98, 1.40), (1.10, 0.55), (0.83, 0.82), (0.62, 1.20), (0.00, 1.10), (-0.66, 1.28)]
    ][variant]
    features = VGroup(
        oval(0.20, 0.12, -0.41, 0.70, INK), oval(0.20, 0.12, 0.41, 0.70, INK),
        oval(0.34, 0.08, -0.41, 0.88, hair, 0.12), oval(0.34, 0.08, 0.41, 0.88, hair, -0.12),
        polygon([p(-0.045, 0.62), p(-0.17, 0.21), p(0.13, 0.24)], shade),
    )
    return VGroup(shoulders, neck, collar, ears, head,
                  polygon([p(*xy) for xy in hairline], hair), features)


def lips(opening):
    outer = oval(0.91 - 0.10 * opening, 0.17 + 0.38 * opening, 0, -0.12, "#975639")
    inside = oval(0.72 - 0.09 * opening, 0.045 + 0.33 * opening, 0, -0.12, "#301F29")
    return VGroup(outer, inside)


def bust(center, scale, variant=0):
    face = portrait(variant).scale(scale, about_point=ORIGIN).shift(center)
    mouth = lips(0).scale(scale, about_point=ORIGIN).shift(center)
    return face, mouth


def articulate(phase, center, scale):
    """Two silent openings per illustrative clip, with a closed rest between clips."""
    def frame():
        cycle = phase.get_value() % 1
        opening = sum(np.exp(-((cycle - t) / 0.093) ** 2) for t in (0.25, 0.69))
        return lips(opening).scale(scale, about_point=ORIGIN).shift(center)

    return always_redraw(frame)


def wave(center, width=4.4, height=0.46):
    """Illustrative two-burst signal with a computed envelope, independent of the audio."""
    t = np.linspace(0, 1, 260)
    envelope = (np.exp(-((t - 0.25) / 0.12) ** 2)
                + 0.87 * np.exp(-((t - 0.69) / 0.115) ** 2))
    carrier = 0.73 * np.sin(2 * PI * 23 * t) + 0.27 * np.sin(2 * PI * 37 * t)
    trace = VMobject(stroke_color=TEAL, stroke_width=3.5)
    return trace.set_points_as_corners([center + p((x - 0.5) * width, height * y)
                                        for x, y in zip(t, envelope * carrier)])


def walker(feet, scale=1, stride=0, weight=0):
    """Build the same cut-paper figure in local coordinates for every view."""
    def shape(points, color):
        return polygon([feet + scale * p(*point) for point in points], color)

    hip = weight * 0.065
    left_shoe = -0.27 - stride * 0.30
    right_shoe = 0.28 + stride * 0.32
    legs = VGroup(
        shape([(-0.34 + hip, 1.13), (0.35 + hip, 1.13), (right_shoe + .11, .14),
               (right_shoe + .20, .05), (right_shoe + .19, 0), (right_shoe - .14, 0),
               (0.06 + hip, .77), (left_shoe + .11, .03), (left_shoe - .18, .03),
               (left_shoe - .15, .14)], GOLD_SHADE),
        shape([(0.02 + hip, 1.1), (0.34 + hip, 1.1), (right_shoe + .11, .14),
               (right_shoe + .2, .06), (right_shoe + .17, .01), (right_shoe - .13, .01)], GOLD),
    )
    left_edge = [(-.36, 1.99), (-.50, 1.91), (-.60, 1.73),
                 (-.68, 1.36), (-.59, 1.25)]
    body_edge = left_edge + [(-.44, 1.30), (-.34, 1.62), (-.39, 1.13),
                             (-.22 + hip, 1.05), (.34 + hip, 1.07), (.42, 1.20),
                             (.36, 1.68), (.47, 1.44), (.62, 1.30), (.73, 1.38),
                             (.61, 1.57), (.52, 1.86), (.37, 1.99), (.15, 2.09),
                             (-.13, 2.09), left_edge[0]]
    body = shape(body_edge, GOLD)
    fold = shape([(-.36, 1.96), (-.25, 1.9), (-.18, 1.18), (-.22 + hip, 1.05),
                  (-.39, 1.13), (-.34, 1.62), (-.44, 1.30), *left_edge[-1::-1]], GOLD_SHADE)
    head_edge = [(-.14, 2.04), (-.15, 2.18), (-.27, 2.29), (-.26, 2.57), (-.14, 2.70),
                 (.10, 2.73), (.25, 2.65), (.31, 2.52), (.37, 2.43), (.29, 2.38),
                 (.27, 2.23), (.15, 2.18), (.17, 2.05), (-.14, 2.04)]
    head = shape(head_edge, GOLD_LIGHT)
    hair = shape([(-.27, 2.29), (-.32, 2.46), (-.27, 2.64), (-.14, 2.73),
                  (.1, 2.76), (.25, 2.66), (.27, 2.57), (.06, 2.62),
                  (-.12, 2.57), (-.11, 2.35)], GOLD_SHADE)
    return VGroup(legs, body, fold, head, hair)

def wide_world(angle=DOOR_CLOSED):
    return hallway(), doorway(), leaf(angle), screen(WIDE_SCREEN)


def eye_frame():
    return RoundedRectangle(width=5.50, height=4.96, corner_radius=0.10,
                            fill_color=INK, fill_opacity=1, stroke_color=METAL,
                            stroke_width=2.5).move_to(p(-2.69, 0.02))


def retinal_outline(angle, opacity=0.60):
    corners = door_points(angle)
    points = [p(-2.69 + (v[0] - 3.40) * 0.83, 0.28 + (v[1] - 0.29) * 0.83) for v in corners]
    return Polygon(*points, stroke_color=TEXT, stroke_width=4, fill_color=BLUE, fill_opacity=opacity)


def retinal_title():
    return T("Retinal image", 30).move_to(p(-2.69, -2.02))


def prediction():
    card = question_card(QUESTION, y=3.14, size=36, color=TEXT)
    return card.shift(RIGHT * 0.5)


def predict_world():
    return (*wide_world(), walker(p(-5.79, -3.20), 1.06))


class S00Hook(SpokenScene):
    def construct(self):
        hall, trim, door, mount = wide_world()
        close = (-1.55, 0.15, 9.55, 6.45)
        monitor = screen(close)
        center, scale = p(-2.05, 0.0), 1.9
        end_center, end_scale = p(-2.60, 0.72), 0.93
        face, _ = bust(center, scale)
        phase = ValueTracker(0)
        mouth = articulate(phase, center, scale)
        self.add(hall, trim, door, monitor, face, mouth)
        self.at("vision uses context")
        self.play(phase.animate.set_value(1), run_time=2.8, rate_func=linear)
        self.at("can watching lips")
        signal = wave(p(3.80, 0.18), 4.10, 0.68)
        self.play(Create(signal), phase.animate.set_value(2), run_time=2.65, rate_func=linear)
        self.at("look closely")
        self.play(phase.animate.set_value(3), run_time=2.25, rate_func=linear)
        self.at("the blue door")
        mouth.clear_updaters()
        final_face, final_mouth = bust(end_center, end_scale)
        self.play(Transform(monitor, mount), Transform(face, final_face),
                  Transform(mouth, final_mouth), FadeOut(signal), run_time=2.45)
        self.at("handles changing signals")
        edge = segment(p(5.35, -1.89), p(5.35, 2.48), BLUE, 6)
        self.play(Create(edge), run_time=1.45)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Constancies, Illusions and Combining Senses"
    LESSON = "Perceptual Organization, Constancies and Multisensory Integration"

    def construct(self):
        hall, trim, door, monitor = wide_world()
        face, mouth = bust(p(-2.60, 0.72), 0.93)
        self.add(hall, trim, door, monitor, face, mouth)
        first, second = self.TITLE.split(" and ", 1)
        title = VGroup(T(first, 49, font=TITLE_FONT, weight=BOLD),
                       T("and " + second, 49, font=TITLE_FONT, weight=BOLD))
        title.arrange(DOWN, buff=0.17).move_to(p(0, 0.41))
        rule = segment(p(-1.12, -0.57), p(1.12, -0.57), GOLD, 4)
        wash = plane(12.2, 2.18, 0, 0.24, "#141B27")
        self.play(FadeIn(wash), run_time=0.30)
        self.play(FadeIn(title), GrowFromCenter(rule), run_time=0.60)
        self.wait(0.75)
        self.play(FadeOut(title), FadeOut(rule), run_time=0.20)
        self.play(FadeOut(wash), run_time=0.12)


class S02Predict(SpokenScene):
    def construct(self):
        hall, trim, door, _, person = predict_world()
        self.add(hall, trim, door, person)
        frame = eye_frame()
        outline = retinal_outline(DOOR_CLOSED, opacity=0)
        label = retinal_title()
        self.at("you're facing")
        rim = Polygon(*door_points(DOOR_CLOSED), color=BLUE, stroke_width=6)
        self.play(Create(rim), run_time=2.25)
        self.at("the flat image")
        self.play(FadeOut(rim), FadeIn(frame), run_time=1.2)
        self.play(Create(outline), run_time=1.45)
        self.play(FadeIn(label), run_time=0.55)
        self.at("keep your viewpoint fixed")
        # Compare the viewer-facing outline with its matching flat projection.
        physical_rim = Polygon(*door_points(DOOR_CLOSED), color=TEXT, stroke_width=12)
        image_rim = outline.copy().set_stroke(TEXT, width=12)
        self.play(Create(physical_rim), run_time=1.28)
        self.play(Create(image_rim), run_time=1.48)
        self.play(FadeOut(physical_rim), FadeOut(image_rim), run_time=0.55)
        self.at("will that flat image")
        self.play(FadeIn(prediction()), run_time=0.75)
        self.at("rectangular outline")
        self.play(outline.animate.set_fill(BLUE, opacity=0.60), run_time=2.20,
                  rate_func=rate_functions.ease_in_cubic)
        self.finish()


class S03PredictHold(NarratedScene):
    def construct(self):
        hall, trim, door, _, person = predict_world()
        frame = eye_frame()
        self.add(hall, trim, door, person, frame, retinal_outline(DOOR_CLOSED),
                 retinal_title(), prediction())
        self.wait(self.narration_s)


class S04ShapeAndSize(SpokenScene):
    def construct(self):
        hall, trim, _, _, person = predict_world()
        angle = ValueTracker(DOOR_CLOSED)
        door = always_redraw(lambda: leaf(angle.get_value()))
        outline = always_redraw(lambda: retinal_outline(angle.get_value()))
        frame = eye_frame()
        image_label, question = retinal_title(), prediction()
        self.add(hall, trim, door, person, frame, outline, image_label, question)
        self.at("the outline becomes")
        self.remove(question)
        self.play(angle.animate.set_value(DOOR_OPEN * 0.78), run_time=2.92,
                  rate_func=rush_from)
        self.at("cues to the door's tilt")
        door_points_now = door_points(angle.get_value())
        edges = VGroup(segment(door_points_now[1], door_points_now[0], TEXT, 5),
                       segment(door_points_now[2], door_points_now[3], TEXT, 5))
        self.play(Create(edges), run_time=0.85)
        self.play(FadeOut(edges), run_time=0.36)
        self.play(angle.animate.set_value(DOOR_OPEN), run_time=1.85)
        self.at("shape constancy")
        shape = wall_label("Shape constancy", 32, p(3.4, 3.08))
        self.play(FadeIn(shape), run_time=0.48)
        self.at("the person walks away")
        door.clear_updaters()
        outline.clear_updaters()
        self.play(FadeOut(frame), FadeOut(outline), FadeOut(image_label),
                  FadeOut(shape), run_time=0.42)
        distance = ValueTracker(0)

        def walk_frame():
            d = distance.get_value()
            return walker(p(-5.79 + 5.20 * d, -3.20 + 1.33 * d), 1.06 / (1 + 0.57 * d),
                          stride=0.94 * np.sin(8 * PI * d / 0.92))

        self.remove(person)
        moving = always_redraw(walk_frame)
        self.add(moving)
        self.play(distance.animate.set_value(0.43), run_time=3.55, rate_func=linear)
        self.at("distance cues explain")
        self.play(distance.animate.set_value(0.92), run_time=5.32, rate_func=linear)
        self.at("size constancy", lead=0.50)
        size = wall_label("Size constancy", 32, p(-1.85, 2.66))
        self.play(FadeIn(size), run_time=0.36)
        self.finish()


def checkerboard():
    """Grayscale board shaded with a soft-edged cast shadow in board coordinates."""
    tile = 1.08
    cols, rows = 9, 5
    width, height = cols * tile, rows * tile
    center_y = -0.48
    xx, yy = np.meshgrid(np.linspace(-width / 2, width / 2, 720, endpoint=False),
                         np.linspace(height / 2, -height / 2, 400, endpoint=False))
    row = np.minimum(rows - 1, ((height / 2 - yy) / tile).astype(int))
    col = ((xx + width / 2) / tile).astype(int)
    level = np.where((row + col) % 2 == 0, 141, 220)
    # Shadow runs from the foot of the cylinder toward the lower-left corner.
    board_y = yy + center_y
    shadow_center = 0.67 * xx - 1.20
    across = np.abs(board_y - shadow_center)
    across = np.clip((1.35 - across) / 0.26, 0, 1)
    taper = np.clip((xx + 4.75) / 0.53, 0, 1)
    shade = across * across * (3 - 2 * across) * taper
    def checks(gray):
        rgb = np.repeat(np.rint(gray).astype(np.uint8)[..., None], 3, axis=2)
        image = ImageMobject(rgb).stretch_to_fit_width(width).stretch_to_fit_height(height)
        return image.move_to(p(0, center_y))

    board = checks(level)
    shadow = checks(level - 79 * shade)
    board_rim = plane(width + 0.16, height + 0.16, 0, center_y, "#313844")
    cylinder = VGroup(
        oval(1.35, 0.46, 3.60, 1.28, "#484B50"),
        plane(1.35, 0.88, 3.60, 1.73, "#67696D"),
        plane(0.30, 0.88, 3.29, 1.73, "#7A7C7E"),
        plane(0.22, 0.88, 4.13, 1.73, "#56595C"),
        oval(1.35, 0.44, 3.60, 2.18, "#A0A0A0"),
    )
    return Group(board_rim, board, shadow, cylinder), shadow


def check_marks(center, radius=0.59, color=TEXT):
    corners = VGroup()
    for sx, sy in [(-1, -1), (-1, 1), (1, -1), (1, 1)]:
        corner = center + p(sx * radius, sy * radius)
        corners.add(VMobject(stroke_color=color, stroke_width=8).set_points_as_corners(
            [corner - p(sx * 0.39, 0), corner, corner - p(0, sy * 0.39)]))
    return corners


class S05LightAndColor(SpokenScene):
    def construct(self):
        hall, trim, door = hallway(), doorway(), leaf(DOOR_OPEN)
        board, shadow = checkerboard()
        self.add(hall, trim, door)
        self.at("lighting changes")
        self.play(FadeIn(board, scale=0.72, shift=DOWN * 0.40), run_time=2.45)
        self.at("these two checks")
        equal = wall_label("Equal light to eye", 39, p(0, 3.14))
        a, b = p(-3.24, 0.60), p(1.08, -0.48)
        arrows = VGroup(Arrow(p(-2.47, 2.53), a + UP * 0.36, buff=0, color=TEXT, stroke_width=3.6),
                        Arrow(p(1.10, 2.53), b + UP * 0.36, buff=0, color=TEXT, stroke_width=3.6))
        self.play(GrowArrow(arrows[0]), FadeIn(equal), run_time=0.70)
        self.play(GrowArrow(arrows[1]), run_time=0.81)
        self.at("the shadow and nearby checks")
        shade_area = check_marks(b, 0.54)
        direct_area = check_marks(a, 0.54, INK)
        self.play(FadeOut(equal), FadeOut(arrows[0]), FadeOut(arrows[1]),
                  Create(shade_area), Create(direct_area), run_time=0.8)
        self.at("less light falls", lead=0.85)
        incoming = wall_label("Less light in shadow", 39, equal.get_center())
        self.play(FadeIn(incoming), run_time=0.42)
        # Lift the cast shadow once to reveal the two checked surfaces under equal lighting.
        self.play(shadow.animate.set_opacity(0.45), run_time=2.05, rate_func=linear)
        self.at("it reflects a larger share")
        reflects = wall_label("Reflects a larger share", 39, equal.get_center())
        self.play(swap(incoming, reflects),
                  shadow.animate.set_opacity(0), run_time=1.95, rate_func=linear)
        self.at("lightness constancy")
        lightness = wall_label("Lightness constancy", 39, equal.get_center())
        self.play(swap(reflects, lightness, run_time=0.72))
        self.play(FadeOut(direct_area), FadeOut(shade_area), run_time=0.45)
        self.at("color constancy", lead=0.9)
        self.play(FadeOut(lightness), FadeOut(board, scale=0.87, shift=DOWN * 0.45),
                  Transform(hall, hallway(0)), run_time=0.66)
        color = wall_label("Color constancy", 32, p(3.4, 3.19))
        self.play(FadeIn(color), run_time=0.42)
        self.at("the door look blue")
        self.play(Transform(hall, hallway(1)), run_time=2.65)
        self.finish()


def illusion():
    """Both shafts span exactly the same x coordinates throughout the demonstration."""
    half = 2.65
    ys = (1.06, -1.02)
    shafts = VGroup(*[segment(p(-half, y), p(half, y), TEXT, 8) for y in ys])
    fins = VGroup()
    for y, direction in zip(ys, [1, -1]):
        for side in [-1, 1]:
            x = side * half
            wing_x = x + direction * side * 0.94
            fins.add(VMobject(stroke_color=TEXT, stroke_width=8).set_points_as_corners(
                [p(wing_x, y + 0.67), p(x, y), p(wing_x, y - 0.67)]))
    return shafts, fins


def corner_backdrop():
    """Room planes that share exactly the vertices of the fins and shafts."""
    faces = VGroup()
    for y, direction, shades in [(1.06, 1, ("#526D83", "#384B65")),
                                 (-1.02, -1, ("#35485F", "#4C667D"))]:
        left, right = -2.65 - direction * 0.94, 2.65 + direction * 0.94
        top = [p(-2.65, y), p(2.65, y), p(right, y + 0.67), p(left, y + 0.67)]
        bottom = [p(-2.65, y), p(2.65, y), p(right, y - 0.67), p(left, y - 0.67)]
        faces.add(polygon(top, shades[0]), polygon(bottom, shades[1]),
                  segment(top[2], top[3], METAL, 2), segment(bottom[2], bottom[3], METAL, 2))
    return faces


def drawing_screen():
    return hallway(), screen(CLOSE_SCREEN)


class S06IllusionHypothesis(SpokenScene):
    def construct(self):
        hall, trim, door = hallway(1), doorway(), leaf(DOOR_OPEN)
        monitor = screen(CLOSE_SCREEN)
        shafts, fins = illusion()
        self.add(hall, trim, door)
        self.at("context can also distort")
        self.play(FadeIn(monitor, scale=0.8), run_time=0.85)
        guides = VGroup(*[DashedLine(p(x, -1.94), p(x, 1.96), dash_length=0.14,
                                     color="#A6B9D0", stroke_width=7) for x in [-2.65, 2.65]])
        self.play(Create(shafts[0]), run_time=0.70)
        self.play(Create(shafts[1]), run_time=0.78)
        self.at("these equal lines", lead=0.67)
        self.play(Create(guides), run_time=0.64)
        self.at("lines can look", lead=0.65)
        self.play(FadeOut(guides), run_time=0.34)
        self.play(LaggedStart(*[Create(f) for f in fins], lag_ratio=0.14), run_time=1.18)
        self.at("opposite directions", lead=0.75)
        outward = boxed_label("Fins out", size=30, color=TEXT).move_to(p(4.46, 1.06))
        inward = boxed_label("Fins in", size=30, color=TEXT).move_to(p(4.46, -1.02))
        self.play(FadeIn(outward), run_time=0.38)
        self.play(FadeIn(inward), run_time=0.38)
        self.at("one proposal", lead=0.55)
        self.play(FadeOut(outward), FadeOut(inward), run_time=0.30)
        proposed = T("Proposed corner reading", 32).move_to(p(0, 2.57))
        rooms = corner_backdrop()
        self.bring_to_front(shafts[0], shafts[1], *fins)
        self.play(FadeIn(proposed), run_time=0.55)
        upper, lower = rooms[:4], rooms[4:]
        shafts.set_z_index(1)
        fins.set_z_index(1)
        self.play(FadeIn(upper), run_time=1.48)
        self.play(FadeIn(lower), run_time=1.50)
        self.at("read the fins")
        self.play(fins.animate.set_stroke(color=GOLD, width=11),
                  upper[0].animate.set_fill("#688396"),
                  lower[1].animate.set_fill("#688396"), run_time=1.12)
        self.at("the suggested depth")
        self.play(FadeOut(upper), FadeOut(lower), FadeOut(proposed),
                  fins.animate.set_stroke(color=TEXT, width=8), run_time=2.50)
        self.finish()


def tracing_hand():
    """A side-view hand with the tip of the leading index finger at the origin."""
    skin = "#E0B46E"
    sleeve = polygon([p(-1.88, -1.35), p(-1.27, -0.63), p(-0.75, -1.12),
                      p(-1.40, -1.76)], GOLD)
    hand = polygon([p(-1.30, -0.68), p(-0.95, -0.37), p(-0.75, -0.07), p(-0.13, 0.04),
                    p(0.02, -0.01), p(-0.04, -0.13), p(-0.53, -0.26), p(-0.40, -0.38),
                    p(-0.49, -0.58), p(-0.82, -0.89), p(-0.98, -1.14)], skin)
    crease = segment(p(-0.55, -0.27), p(-0.81, -0.54), "#AE7B47", 2)
    return VGroup(sleeve, hand, crease).scale(1.10, about_point=ORIGIN)


class S07TestTheHypothesis(SpokenScene):
    def construct(self):
        self.add(*drawing_screen())
        shafts, fins = illusion()
        self.add(shafts, fins)
        name = T("Müller-Lyer illusion", 32).move_to(p(0, 2.57))
        self.at("similar length distortions")
        self.play(FadeIn(name), run_time=0.63)
        self.at("through touch")
        raised = VGroup(shafts.copy(), fins.copy()).set_color("#8695A9").set_stroke(width=8)
        raised.shift(DOWN * 0.08)
        self.add(raised)
        self.bring_to_front(shafts, fins)
        hand = tracing_hand().scale(0.58, about_point=ORIGIN).shift(p(-1.2, 1.06))
        self.play(FadeIn(hand), run_time=0.36)
        self.at("blind from birth", lead=0.9)
        touch = T("Touch only, blind from birth", 32).move_to(name)
        self.play(swap(name, touch, run_time=0.65),
                  hand.animate(run_time=2.4, rate_func=linear).shift(RIGHT * 2.95))
        self.at("that challenges the idea")
        lower_hand = tracing_hand().scale(0.58, about_point=ORIGIN)
        lower_hand.flip(UP, about_point=ORIGIN).shift(p(0.42, -1.02))
        self.play(FadeOut(hand), run_time=0.30)
        self.play(FadeIn(lower_hand), run_time=0.34)
        self.play(lower_hand.animate.shift(LEFT * 1.87), run_time=2.85, rate_func=linear)
        self.at("perception uses context")
        self.play(FadeOut(lower_hand), FadeOut(touch), shafts.animate.set_stroke(color=GOLD),
                  run_time=1.18)
        self.at("including signals from different senses")
        self.play(FadeOut(shafts), FadeOut(fins), FadeOut(raised), run_time=0.78)
        face, _ = bust(p(-2.57, 0.15), 1.52)
        phase = ValueTracker(0)
        mouth = articulate(phase, p(-2.57, 0.15), 1.52)
        self.at("in speech", lead=1.0)
        self.play(FadeIn(face), FadeIn(mouth), run_time=1.10)
        self.at("moving lips")
        self.play(phase.animate.set_value(1), run_time=1.12, rate_func=linear)
        self.finish()


CLIP_CENTER = p(-3.08, 0.88)
CLIP_SCALE = 1.26
CLIP_WAVE = p(2.72, -0.04)
CLIP_RESULT = p(1.80, -1.04)


def study_world():
    return hallway(tiled=False), screen(STUDY_SCREEN)


def playback_signal(center=CLIP_WAVE):
    return wave(center, width=4.40, height=0.55)


class S08Mcgurk(SpokenScene):
    def construct(self):
        hall, monitor = drawing_screen()
        phase = ValueTracker(0)
        face, _ = bust(p(-2.57, 0.15), 1.52)
        mouth = articulate(phase, p(-2.57, 0.15), 1.52)
        self.add(hall, monitor, face, mouth)
        self.at("played a recording", lead=0.85)
        mouth.clear_updaters()
        study_face, rest = bust(CLIP_CENTER, CLIP_SCALE)
        self.play(Transform(monitor, screen(STUDY_SCREEN)), Transform(face, study_face),
                  Transform(mouth, rest), run_time=0.65)
        self.remove(mouth)
        mouth = articulate(phase, CLIP_CENTER, CLIP_SCALE)
        self.add(mouth)
        recording = T("Recording: ba-ba", 31, TEAL).move_to(p(2.72, 1.34))
        lips_label = T("Lips: ga-ga", 31, GOLD).move_to(p(-3.08, -1.25))
        result = boxed_label("Heard: da-da", size=34, color=TEXT).move_to(CLIP_RESULT)
        signal = playback_signal()
        self.play(Create(signal), FadeIn(recording), run_time=1.34)
        self.at("while the lips formed")
        self.play(phase.animate.set_value(1), FadeIn(lips_label), run_time=2.1, rate_func=linear)
        self.at("reported hearing")
        self.play(FadeIn(result), run_time=1.00)
        self.at("a blend absent")
        self.remove(signal)
        self.play(Create(signal), phase.animate.set_value(2), run_time=2.86, rate_func=linear)
        self.at("mcgurk effect")
        effect = boxed_label("McGurk effect", size=34, color=TEXT).move_to(result)
        self.play(swap(result, effect, run_time=0.85))
        self.at("what you see")
        self.remove(signal)
        self.play(Create(signal), phase.animate.set_value(3), run_time=2.64, rate_func=linear)
        self.finish()


def listener(variant, center):
    face, mouth = bust(center, 1.34, variant)
    return VGroup(face, mouth)


class S09Variability(SpokenScene):
    def construct(self):
        self.add(*study_world())
        phase = ValueTracker(0)
        face, _ = bust(CLIP_CENTER, CLIP_SCALE)
        mouth = articulate(phase, CLIP_CENTER, CLIP_SCALE)
        signal = playback_signal()
        effect = boxed_label("McGurk effect", size=34, color=TEXT).move_to(CLIP_RESULT)
        rec = T("Recording: ba-ba", 31, TEAL).move_to(p(2.72, 1.34))
        lip = T("Lips: ga-ga", 31, GOLD).move_to(p(-3.08, -1.25))
        self.add(face, mouth, signal, effect, rec, lip)
        self.at("how often people report")
        self.play(FadeOut(effect), FadeOut(rec), FadeOut(lip),
                  phase.animate.set_value(1), run_time=1.78, rate_func=linear)
        self.at("that blend varies")
        next_face, _ = bust(CLIP_CENTER, CLIP_SCALE, 1)
        self.play(Transform(face, next_face), run_time=1.60)
        self.at("researchers tested")
        adults = boxed_label("360 adults", size=39, color=TEXT, fill_opacity=0.23).move_to(p(2.72, 1.30))
        self.play(FadeIn(adults), phase.animate.set_value(2), run_time=1.92)
        self.at("20 clips")
        clips = boxed_label("20 clips", size=39, color=TEXT, fill_opacity=0.23).move_to(adults)
        next_face, _ = bust(CLIP_CENTER, CLIP_SCALE, 2)
        self.play(swap(adults, clips), Transform(face, next_face), run_time=1.32)
        self.at("reports varied")
        clip_x = (1.28, 2.72, 4.16)
        baseline = -0.99
        reports = T("Blend reports by clip", 31).move_to(p(2.72, 1.65))
        schematic = T("Schematic", 28).move_to(p(2.72, -1.34))
        bars = VGroup(*[plane(0.66, h, x, baseline + h / 2, TEXT)
                        for x, h in zip(clip_x, (0.62, 1.70, 1.10))])
        self.play(FadeOut(clips), FadeOut(signal), run_time=0.26)
        self.play(FadeIn(reports), FadeIn(schematic),
                  LaggedStart(*[GrowFromEdge(bar, DOWN) for bar in bars], lag_ratio=0.28),
                  run_time=1.10)
        self.at("with the listener")
        mouth.clear_updaters()
        person = VGroup(face, mouth)
        self.play(Transform(person, listener(1, p(-3.08, 0.51))), run_time=0.44)
        other_bars = [plane(0.66, h, x, baseline + h / 2, TEXT)
                      for x, h in zip(clip_x, (1.42, 0.65, 1.72))]
        self.play(Transform(person, listener(2, p(-3.08, 0.51))),
                  *[Transform(bar, new_bar) for bar, new_bar in zip(bars, other_bars)],
                  run_time=0.88)
        initial = boxed_label("Initial test", color=TEXT, size=34,
                              fill_opacity=0.25).move_to(p(-3.75, 0.40))
        year = boxed_label("One year later", color=TEXT, size=34,
                           fill_opacity=0.25).move_to(p(3.75, 0.40))
        self.at("a year later", lead=0.48)
        self.play(FadeOut(reports), FadeOut(schematic), FadeOut(bars),
                  Transform(person, listener(2, p(0, 0.45))), run_time=0.48)
        self.play(FadeIn(initial), run_time=0.40)
        self.play(FadeIn(year), run_time=0.72)
        initial_report = boxed_label("Often reported blend", color=TEXT, size=28,
                                     fill_opacity=1).move_to(p(-3.75, -0.50))
        initial_report.label.set_color(INK)
        later_report = initial_report.copy().set_x(3.75)
        self.at("often reported the blend")
        self.play(FadeIn(initial_report), run_time=0.58)
        self.at("report it often again", lead=0.65)
        self.play(FadeIn(later_report), run_time=0.72)
        self.finish()


def answer_field():
    box = RoundedRectangle(width=5.8, height=0.73, corner_radius=0.12, stroke_color=GREY,
                           stroke_width=2.5, fill_color=TEXT, fill_opacity=1)
    box.move_to(p(0, -2.94))
    cursor = segment(p(-2.57, -3.14), p(-2.57, -2.74), INK, 2.5)
    return box, cursor


class S10AnswerFormat(SpokenScene):
    def construct(self):
        hall, monitor = study_world()
        # Solid floor strip for the response controls, clear of the tiled seams.
        controls = plane(11.8, 1.74, 0, -2.66, "#273340")
        self.add(hall, monitor, controls)
        phase = ValueTracker(0)
        face, _ = bust(CLIP_CENTER, CLIP_SCALE)
        mouth = articulate(phase, CLIP_CENTER, CLIP_SCALE)
        signal = playback_signal()
        self.add(face, mouth)
        self.at("even with the same clips")
        self.play(Create(signal), phase.animate.set_value(1), run_time=1.85, rate_func=linear)
        self.at("people answer matters")
        field, cursor = answer_field()
        self.play(Create(field), run_time=1.70)
        self.at("typing any syllable")
        typing = T("Type any syllable", 30).move_to(p(0, -2.24))
        self.play(FadeIn(cursor), FadeIn(typing), run_time=0.67)
        self.at("choosing among three buttons")
        choose = T("Choose a syllable", 30).move_to(typing)
        buttons = VGroup(*[boxed_label(label, size=30, color=TEXT, box=(1.72, 0.73))
                           for label in ["ba", "ga", "da/tha"]])
        buttons.arrange(RIGHT, buff=0.22).move_to(field)
        outlines = VGroup(*[button[0] for button in buttons])
        self.play(FadeOut(cursor), FadeOut(typing), run_time=0.27)
        self.play(ReplacementTransform(field, outlines), run_time=0.72)
        self.play(FadeIn(choose), LaggedStart(*[FadeIn(button[1]) for button in buttons],
                                             lag_ratio=0.45), run_time=1.16)
        self.at("the format changed")
        self.play(FadeOut(outlines), FadeOut(choose), *[FadeOut(button[1]) for button in buttons],
                  run_time=0.42)
        response = boxed_label("Reported answer", size=32, color=TEXT).move_to(p(-2.90, -2.68))
        response[0].set_fill(TEXT, opacity=1)
        response[1].set_color(INK)
        baseline = -2.91
        # The lesson's reported fusion proportions, with no rates printed on screen.
        comparisons = [(1.30, 0.42, "Typed"), (3.84, 0.69, "Buttons")]
        bars = VGroup(*[plane(0.83, 1.45 * rate, x, baseline + 1.45 * rate / 2, TEXT)
                        for x, rate, _ in comparisons])
        formats = VGroup(*[T(label, 28).move_to(p(x, -3.25)) for x, _, label in comparisons])
        self.play(FadeIn(response), FadeIn(formats), run_time=0.52)
        self.at("how often people reported")
        self.play(LaggedStart(*[GrowFromEdge(bar, DOWN) for bar in bars], lag_ratio=0.45),
                  run_time=2.40)
        self.at("what listeners hear")
        self.remove(signal)
        self.play(Create(signal), phase.animate.set_value(2), run_time=2.79, rate_func=linear)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        hall, trim, _, monitor = wide_world(DOOR_OPEN)
        angle = ValueTracker(DOOR_OPEN)
        door = always_redraw(lambda: leaf(angle.get_value()))
        face, mouth = bust(p(-2.60, 0.72), 0.93)
        self.add(hall, trim, door, monitor, face, mouth)
        self.at("back at the door")
        self.play(angle.animate.set_value(1.08), run_time=2.05)
        self.at("recognize the same shape")
        a, b, c, d = door_points(1.08)
        outline = Polygon(a, b, c, d, stroke_color=TEXT, stroke_width=4, fill_opacity=0)
        self.play(Create(outline), run_time=1.20)
        self.play(FadeOut(outline), run_time=0.45)
        self.at("on the screen")
        face_close, mouth_close = bust(p(-2.5, 0.19), 1.61)
        self.play(Transform(monitor, screen(CLOSE_SCREEN)), Transform(face, face_close),
                  Transform(mouth, mouth_close), run_time=1.14)
        self.at("sight and sound")
        phase = ValueTracker(0)
        self.remove(mouth)
        mouth = articulate(phase, p(-2.5, 0.19), 1.61)
        self.add(mouth)
        signal = wave(p(2.58, 0.28), 4.55, 0.71)
        self.play(Create(signal), phase.animate.set_value(1), run_time=1.35, rate_func=linear)
        self.at("the syllable can change")
        self.play(phase.animate.set_value(2), run_time=1.47, rate_func=linear)
        self.finish()


class S12End(EndCard):
    LINE = "Perception uses context to keep objects stable and combine senses."
