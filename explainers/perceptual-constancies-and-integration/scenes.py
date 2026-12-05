"""A single hallway seen as a scene, a retinal image and a sequence of stills."""

from bp_parts import *
from bp_style import EndCard

# Gold: the walker. Blue: the door, its trim and the sign strokes.
# Slate: the near pillar. Neutral greys: the hallway. White: traced visual cues.
SLATE = "#49586F"
SLATE_LIGHT = "#66768F"
WALL = "#8697AD"
WALL_SHADE = "#526078"
FLOOR = "#313A4C"
CEILING = "#283244"
SEAM = "#65738B"
DOOR = "#245675"
DOOR_INSET = "#2F6B8D"
PAPER = "#EDF4F7"
SIGN_INK = "#2587B3"
GOLD_SHADE = "#AB752D"
GOLD_LIGHT = "#F4C66A"
W, H = 12.86, 5.78
FOCAL = 11.5
BACK = 12.0
DOOR_X = 2.25
STANDING = 0.32
OCCLUDED = -1.34
HOOK_EYE = 0.28
TITLE_EYE = 0.39
MOTION_EYE = 1.06
STEP_START = OCCLUDED
STEP_END = 0.98


def xy(x, y):
    return np.array([x, y, 0.0])


def solid(points, color):
    return Polygon(*points, stroke_width=0, fill_color=color, fill_opacity=1)


def block(width, height, color, x=0, y=0):
    return Rectangle(width=width, height=height, stroke_width=0,
                     fill_color=color, fill_opacity=1).move_to(xy(x, y))


def trace(points, color=TEXT, width=4):
    return VMobject().set_points_as_corners(points).set_stroke(color, width)


def frame(color=SEAM, width=W + 0.14, height=H + 0.14):
    return RoundedRectangle(width=width, height=height, corner_radius=0.12,
                            stroke_color=color, stroke_width=2.6)


def heading(words, size=43):
    return fit_text(words, max_w=11.7, size=size, min_size=28, weight=BOLD).move_to(UP * 3.42)


def crop(points):
    """Clip projected faces and seams to the picture window."""
    for axis, bound, sign in ((0, -W / 2, 1), (0, W / 2, -1),
                              (1, -H / 2, 1), (1, H / 2, -1)):
        clipped = []
        if not points:
            break
        previous = points[-1]
        for point in points:
            inside = sign * (point[axis] - bound) >= 0
            was_inside = sign * (previous[axis] - bound) >= 0
            if inside != was_inside:
                t = (bound - previous[axis]) / (point[axis] - previous[axis])
                clipped.append(interpolate(previous, point, t))
            if inside:
                clipped.append(point)
            previous = point
        points = clipped
    return points


def face(project, corners, color):
    points = crop([project(*point) for point in corners])
    return solid(points, color) if len(points) >= 3 else VGroup()


def floor_lines(project):
    """Two longitudinal seams run along parallel lines in world coordinates."""
    def strip(x0, x1, z0, z1, color):
        return face(project, [(x0, 0, z0), (x1, 0, z0), (x1, 0, z1), (x0, 0, z1)], color)

    rows = VGroup(*[strip(-4.25, 4.25, z, z + 0.045, SEAM)
                    for z in (3.2, 4.05, 5.15, 6.55, 8.35, 10.35)])
    seams = VGroup(strip(-1.42, -1.37, 2.4, BACK, SEAM),
                   strip(1.37, 1.42, 2.4, BACK, SEAM))
    return VGroup(rows, seams)


def corner_strokes(place):
    return VGroup(*[
        trace([place(sx * 0.33, sy), place(sx, sy), place(sx, sy * 0.33)], SIGN_INK, 8)
        for sx, sy in ((-1, 1), (1, 1), (1, -1), (-1, -1))
    ])


def sign_on_door(project):
    def at(x, y):
        return project(DOOR_X + x * 0.42, 2.18 + y * 0.30, BACK)

    backing = solid([at(-1, -1), at(1, -1), at(1, 1), at(-1, 1)], PAPER)
    strokes = corner_strokes(lambda x, y: at(x * 0.73, y * 0.67)).set_stroke(width=1.5)
    return VGroup(backing, strokes)


def walker(at, arm=0, stride=0, phone=False, weight=0):
    """Build the same cut-paper figure in local coordinates for every view."""
    def shape(points, color):
        clipped = crop([at(*p) for p in points])
        return solid(clipped, color) if len(clipped) >= 3 else VGroup()

    def sleeve_point(x, y):
        return (x + arm * (1.96 - y) * 0.56, y - arm * (1.96 - y) * 0.48)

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
                 sleeve_point(-.68, 1.36), sleeve_point(-.59, 1.25)]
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
    figure = VGroup(legs, body, fold, head, hair)
    if phone:
        figure.add(shape([(.33, 1.89), (.46, 1.76), (.56, 1.77), (.55, 2.26),
                          (.45, 2.39), (.46, 2.51), (.53, 2.53), (.69, 2.36),
                          (.76, 1.73), (.65, 1.55), (.48, 1.56)], GOLD_LIGHT))
        figure.add(shape([(.49, 2.35), (.39, 2.69), (.49, 2.73), (.60, 2.38)], CEILING))
    upper = body_edge[10:18] + head_edge[-2::-1] + body_edge[19:20] + left_edge
    lower = body_edge[4:8] + [(-.34 + hip, 1.13), (left_shoe - .15, .14),
                             (left_shoe - .18, .03), (left_shoe + .11, .03),
                             (.06 + hip, .77), (right_shoe - .14, 0),
                             (right_shoe + .19, 0), (right_shoe + .2, .05),
                             (right_shoe + .11, .14), (.35 + hip, 1.13)] + body_edge[10:11]
    figure.sleeve = trace([at(*p) for p in left_edge], width=9)
    figure.right_sleeve = trace([at(*p) for p in body_edge[11:17]], width=8)
    figure.contour = VGroup(trace([at(*p) for p in upper], width=7),
                            trace([at(*p) for p in lower], width=7))
    return figure


def hallway(*, eye=0., anchor=0., zoom=1., focus=(0., 0.), tilt=0.,
            person=STANDING, arm=0., stride=0., phone=False, weight=0.):
    """Fixed geometry, pinhole projection, and depth-ordered opaque faces.

    The door plane is the registration plane when anchor is 1. An eye
    displacement then separates near features without moving the door.
    """
    def project(x, y, z):
        return xy(zoom * (FOCAL * ((x - eye) / z + anchor * eye / BACK) - focus[0]),
                  zoom * (0.45 + tilt + FOCAL * (y - 2.13) / z - focus[1]))

    left, right, near, ceiling = -4.25, 4.25, 2.4, 4.55
    walls = VGroup(
        block(W, H, WALL_SHADE),
        face(project, [(left, 0, BACK), (right, 0, BACK), (right, ceiling, BACK), (left, ceiling, BACK)], WALL),
        face(project, [(left, 0, near), (left, 0, BACK), (left, ceiling, BACK), (left, ceiling, near)], WALL_SHADE),
        face(project, [(right, 0, near), (right, 0, BACK), (right, ceiling, BACK), (right, ceiling, near)], '#67798F'),
        face(project, [(left, ceiling, near), (right, ceiling, near), (right, ceiling, BACK), (left, ceiling, BACK)], CEILING),
        face(project, [(left, 0, near), (right, 0, near), (right, 0, BACK), (left, 0, BACK)], FLOOR),
        floor_lines(project),
    )

    def door_rect(x1, x2, y1, y2, color):
        return face(project, [(DOOR_X + x1, y1, BACK), (DOOR_X + x2, y1, BACK),
                              (DOOR_X + x2, y2, BACK), (DOOR_X + x1, y2, BACK)], color)

    door = VGroup(door_rect(-.99, .99, 0, 3.32, DOOR),
                  door_rect(-.68, .68, .28, 2.98, DOOR_INSET),
                  door_rect(.52, .71, 1.25, 1.30, BLUE), sign_on_door(project))
    figure = walker(lambda x, y: project(person + x + weight * .055 * y, y, 8.5),
                    arm=arm, stride=stride, phone=phone, weight=weight)
    # Draw one pillar silhouette last so it occludes the figure without a stripe at its edge.
    p_left, p_right, p_near, p_far = -1.80, -.83, 4.65, 5.23
    pillar = face(project, [(p_left, 0, p_near), (p_right, 0, p_near), (p_right, 0, p_far),
                            (p_right, ceiling, p_far), (p_right, ceiling, p_near),
                            (p_left, ceiling, p_near)], SLATE)
    picture = VGroup(walls, door, figure, pillar)
    picture.seams = walls[-1][1]
    picture.walker = figure
    picture.pillar_x = project(p_right, 1, p_far)[0]
    picture.door_x = project(DOOR_X, 0, BACK)[0]
    return picture


def move_picture(scene, picture, draw, seconds, rate=smooth):
    """Animate only the requested change to the camera, person or stimulus."""
    scene.play(UpdateFromAlphaFunc(picture, lambda mob, a: mob.become(draw(a))),
               run_time=seconds, rate_func=rate)


def bordered_hall(**kwargs):
    return VGroup(hallway(**kwargs), frame())


class S00Hook(SpokenScene):
    def construct(self):
        picture = hallway()
        self.add(picture)
        self.at("look deep")
        move_picture(self, picture, lambda a: hallway(eye=.17 * a), 1.55)
        self.at("a person stands")
        move_picture(self, picture, lambda a: hallway(eye=.17 + .11 * a, weight=a), 2.18)
        self.at("each retina")
        retinal = frame()
        self.play(Create(retinal), run_time=2.00)
        self.at("receives a flat image")
        label = heading("Retinal image")
        self.play(FadeIn(label), run_time=.48)
        self.at("yet the pillar")
        edge_x = hallway(eye=HOOK_EYE, weight=1).pillar_x
        edge = trace([xy(edge_x, 2.3), xy(edge_x, -2.55)], width=8)
        self.play(Create(edge), run_time=.88)
        self.play(FadeOut(edge), run_time=.32)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Objects, Depth and Motion"
    LESSON = "Perceptual Organization and Multisensory Integration"

    def construct(self):
        picture = hallway(eye=HOOK_EYE, weight=1)
        title = heading(self.TITLE, size=47)
        lesson = caption(self.LESSON, size=28, y=-3.44).set_x(0)
        self.add(picture, title, lesson)
        move_picture(self, picture, lambda a: hallway(eye=HOOK_EYE + .11 * a, weight=1 - a), 1.72)
        self.wait(.28)


class S02BottomUp(SpokenScene):
    def construct(self):
        picture = hallway(eye=TITLE_EYE)
        self.add(picture)

        def close(a=1., arm=0.):
            return hallway(eye=TITLE_EYE, zoom=1 + .51 * a, focus=(-.64 * a, -.57 * a), arm=arm)

        def sleeve_detail(a=1., arm=1.2):
            return hallway(eye=TITLE_EYE, zoom=1.51 + .72 * a,
                           focus=(-.64 - .05 * a, -.57 + .64 * a), arm=arm)

        self.at("first vision")
        move_picture(self, picture, close, 3.3)
        self.at("the change in light")
        move_picture(self, picture, lambda a: sleeve_detail(a, 1.2 * a), 2.0)
        self.at("marks an edge", lead=.72)
        edge = sleeve_detail().walker.sleeve
        self.play(Create(edge), run_time=1.05)
        self.at("an edge", lead=0)
        self.play(FadeOut(edge), run_time=.18)
        move_picture(self, picture, lambda a: sleeve_detail(1 - a), .89)
        self.at("building a shape")
        contour = close(1, 1.2).walker.contour
        bottom_up = heading("Bottom-up processing")
        self.play(Create(contour, run_time=1.25), FadeIn(bottom_up, run_time=.45))
        self.at("separating the person")
        self.play(FadeOut(contour), run_time=.38)
        self.play(swap(bottom_up, heading("Figure-ground grouping"), run_time=.64),
                  UpdateFromAlphaFunc(picture, lambda m, a: m.become(close(1 - a, 1.2 * (1 - a))),
                                      run_time=2.02))
        self.finish()


def speech_panel():
    panel = RoundedRectangle(width=5.64, height=2.84, corner_radius=.16, stroke_color=SEAM,
                             stroke_width=2.7, fill_color=CEILING, fill_opacity=1).move_to(xy(-3.22, .95))

    def sounds(x, heights, color):
        return VGroup(*[RoundedRectangle(width=.15, height=1.4 * h, corner_radius=.068,
                                         stroke_width=0, fill_color=color, fill_opacity=1)
                        .move_to(xy(x + .20 * i, .95)) for i, h in enumerate(heights)])

    first = sounds(-5.5, (.33, .75, 1.08, .53, .35), TEXT)
    fragment = sounds(-3.95, (.64, .27, .41), BLUE)
    slot = RoundedRectangle(width=1.47, height=1.45, corner_radius=.09, stroke_color=SEAM,
                            stroke_width=3.5, fill_color=DOOR, fill_opacity=0).move_to(xy(-3.4, .95))
    last = sounds(-2.39, (.31, .76, 1.00, .52, .35, .62, .29), TEXT)
    brackets = VGroup(trace([xy(-5.55, .34), xy(-5.55, .14), xy(-4.66, .14), xy(-4.36, .47)], BLUE, 3),
                      trace([xy(-1.10, .34), xy(-1.10, .14), xy(-2.03, .14), xy(-2.44, .47)], BLUE, 5))
    candidate = sounds(-3.35, (.63, .98, .36, .71), BLUE)
    return panel, first, fragment, slot, last, brackets, candidate


class S03TopDown(SpokenScene):
    def construct(self):
        picture = hallway(eye=TITLE_EYE)
        self.add(picture)
        self.at("context helps interpret")
        move_picture(self, picture, lambda a: hallway(eye=TITLE_EYE, zoom=1 + .22 * a,
                                                        focus=(-1.05 * a, -.34 * a), arm=.22 * a), 2.45)
        panel, first, fragment, slot, last, brackets, candidate = speech_panel()
        self.at("on a crackly phone", lead=.62)
        self.play(Transform(picture, hallway(eye=TITLE_EYE, zoom=1.22,
                                             focus=(-1.05, -.34), arm=.22, phone=True)), run_time=.65)
        self.play(FadeIn(panel), LaggedStart(*[GrowFromCenter(bar) for bar in first], lag_ratio=.17),
                  run_time=1.48)
        self.at("only part of a word")
        self.play(Create(slot), LaggedStart(*[GrowFromCenter(bar) for bar in fragment], lag_ratio=.25),
                  run_time=1.35)
        self.at("the rest of the sentence")
        self.play(LaggedStart(*[GrowFromCenter(bar) for bar in last], lag_ratio=.17), run_time=1.35)
        self.at("which word fits", lead=.62)
        self.play(Create(brackets), slot.animate.set_fill(opacity=.66), run_time=1.9)
        self.at("using knowledge and expectations")
        self.play(LaggedStart(*[GrowFromCenter(bar) for bar in candidate], lag_ratio=.28),
                  slot.animate.set_stroke(BLUE, 5.0).set_fill(DOOR_INSET, opacity=.95), run_time=2.2)
        self.at("top down processing")
        self.play(FadeIn(heading("Top-down processing")), run_time=.55)
        self.finish()


def sign_view(skew=0., scale=1.):
    """The blue door cropped around its sign, with the near left corner emphasized."""
    def project(x, y):
        depth = 1 + .22 * skew * x
        return xy(scale * (3.85 * x / depth + .10 * skew),
                  scale * (2.22 * y + .30 * skew * x) / depth - .12)

    def corners(u, v):
        return [project(-u, -v), project(u, -v), project(u, v), project(-u, v)]

    door = VGroup(block(W, H, DOOR), block(11.65, H, DOOR_INSET))
    mounting = solid(crop(corners(1.05, 1.05)), DOOR)
    plaque = solid(crop(corners(1., 1.)), PAPER)
    strokes = corner_strokes(lambda x, y: project(x * .80, y * .77))
    return VGroup(door, mounting, plaque, strokes)


def prediction():
    banner = block(10.0, .73, DOOR_INSET, y=3.42)
    words = question_card("What shape do you see?", y=3.43, color=TEXT, size=49).set_x(0)
    return VGroup(banner, words)


class S04Predict(SpokenScene):
    def construct(self):
        picture = hallway(eye=TITLE_EYE, zoom=1.22, focus=(-1.05, -.34), arm=.22, phone=True)
        self.add(picture)
        self.at("the arrangement of features")
        move_picture(self, picture, lambda a: hallway(eye=TITLE_EYE, zoom=1.22 + .12 * a,
                                                       focus=(-1.05 + 1.85 * a, -.34 + .63 * a),
                                                       arm=.22 * (1 - a), phone=a < .6), 2.5)
        self.at("take the blue sign", lead=.60)
        sign = sign_view(1)
        self.play(FadeOut(picture), FadeIn(sign), run_time=.62)
        self.at("its border is made", lead=.80)
        move_picture(self, sign, lambda a: sign_view(1 - a), 2.35)
        self.at("what shape if any")
        banner, words = prediction()
        banner.set_fill(opacity=0)
        self.add(banner)
        self.play(FadeIn(words), run_time=.68)
        self.at("form for you", lead=0)
        self.play(banner.animate.set_fill(opacity=1), run_time=1.64, rate_func=linear)
        self.finish()


class S05PredictHold(Scene):
    def construct(self):
        config.background_color = BG
        self.camera.background_color = BG
        self.add(sign_view(), prediction())
        self.wait(4.5)


def gap_bridges():
    return VGroup(*[VGroup(trace([xy(*p), xy(*q)], DOOR, 17),
                           trace([xy(*p), xy(*q)], WHITE, 7)) for p, q in (
        ((-1.0164, 1.5894), (1.0164, 1.5894)),
        ((3.08, .4441), (3.08, -.6841)),
        ((1.0164, -1.8294), (-1.0164, -1.8294)),
        ((-3.08, -.6841), (-3.08, .4441)),
    )])


class S06Closure(SpokenScene):
    def construct(self):
        sign = sign_view()
        self.add(sign)
        gaps = gap_bridges()
        closure = heading("Closure")
        self.at("vision groups the strokes", lead=1.16)
        self.play(LaggedStart(*[Create(line) for line in gaps], lag_ratio=.13, run_time=1.34),
                  FadeIn(closure, run_time=.54))
        self.at("completes the small gaps")
        self.play(LaggedStart(*[FadeOut(line) for line in gaps], lag_ratio=.3), run_time=1.74)
        self.at("one of the gestalt", lead=.30)
        gestalt = heading("Gestalt grouping")
        self.play(swap(closure, gestalt, run_time=.60))
        self.at("perception combines sensory")
        self.play(FadeOut(gestalt), run_time=.30)

        # Hold the features in close-up, then reveal the hallway as context is named.
        self.at("with context")
        sign_center = (FOCAL * DOOR_X / BACK, .45 + FOCAL * (2.18 - 2.13) / BACK)

        def sign_in_hall(a):
            zoom = interpolate(1.38, 1., a)
            focus = tuple(coord * (1 - 1 / zoom) for coord in sign_center)
            return hallway(zoom=zoom, focus=focus)

        close = sign_in_hall(0)
        self.remove(sign)
        self.add(close)
        move_picture(self, close, sign_in_hall, 1.85)
        self.finish()


class S07DepthWithOneEye(SpokenScene):
    def construct(self):
        picture = hallway()
        self.add(picture)
        self.at("to place the person")
        move_picture(self, picture, lambda a: hallway(person=interpolate(STANDING, OCCLUDED, a),
                                                       stride=.72 * np.sin(TAU * a)), 4.34)
        self.at("so it looks closer")
        edge_x = hallway(person=OCCLUDED).pillar_x
        overlap_y = hallway(person=OCCLUDED).walker.get_center()[1]
        edge = trace([xy(edge_x, overlap_y - 1.50), xy(edge_x, overlap_y + 1.55)], width=10)
        self.play(Create(edge), run_time=1.65)
        self.at("that's inner position")
        interposition = heading("Interposition")
        self.play(FadeIn(interposition), run_time=.52)
        self.at("parallel floor", lead=.72)
        self.play(FadeOut(edge), FadeOut(interposition), run_time=.38)
        move_picture(self, picture, lambda a: hallway(tilt=.61 * a, person=OCCLUDED), 1.05)
        seams = hallway(tilt=.61, person=OCCLUDED).seams.copy().set_fill(TEXT)
        # Keep the floor trace behind the same figure and pillar as the original seams.
        self.add(seams.set_opacity(0))
        self.bring_to_front(picture[2], picture[3])
        self.at("seemed to meet")
        self.play(seams.animate.set_fill(TEXT, opacity=1), run_time=1.57)
        self.at("that's linear perspective")
        perspective = heading("Linear perspective")
        self.play(FadeIn(perspective), run_time=.47)
        self.play(FadeOut(seams), run_time=.65)
        self.at("both work with one eye")
        self.play(FadeOut(perspective), run_time=.28)
        self.play(Create(frame()), run_time=1.46)
        self.at("monocular depth cues")
        self.play(FadeIn(heading("Monocular depth cues")), run_time=.48)
        self.finish()


def stereo_picture(panels, side, eye, anchor=0., tilt=.61):
    picture = hallway(eye=eye, anchor=anchor, tilt=tilt, person=OCCLUDED)
    panels.put(picture, side)
    picture.stretch(1.17, 1).shift(UP * .26)
    return picture


class S08DepthWithTwoEyes(SpokenScene):
    def construct(self):
        single = bordered_hall(tilt=.61, person=OCCLUDED)
        mono = heading("Monocular depth cues")
        self.add(single, mono)
        panels = TwoPanel("Left eye", "Right eye", colors=(TEXT, TEXT),
                          top=2.90, bottom=-2.9, gap=.46, width=12.9, size=33)
        left = stereo_picture(panels, "left", 0)
        right = stereo_picture(panels, "right", 0)
        self.at("two eyes give")
        self.play(FadeOut(mono), run_time=.3)
        self.play(FadeOut(single), run_time=.35)
        self.play(FadeIn(panels), FadeIn(left, shift=RIGHT * .55),
                  FadeIn(right, shift=LEFT * .55), run_time=1.02)
        self.at("each eye sees the hallway")
        self.play(UpdateFromAlphaFunc(left, lambda m, a: m.become(stereo_picture(panels, 'left', -.48 * a))),
                  UpdateFromAlphaFunc(right, lambda m, a: m.become(stereo_picture(panels, 'right', .48 * a))),
                  run_time=2.77)
        self.at("the pillar shifts sideways")
        self.play(UpdateFromAlphaFunc(left, lambda m, a: m.become(stereo_picture(panels, 'left', -.48, a))),
                  UpdateFromAlphaFunc(right, lambda m, a: m.become(stereo_picture(panels, 'right', .48, a))),
                  run_time=2.93)
        # Relative separation from the same reference feature, the registered blue door.
        rulers = VGroup()
        scale = left.width / W
        for side, eye in (("left", -.48), ("right", .48)):
            center = panels.area(side)[0][0]
            near = center + scale * hallway(eye=eye, anchor=1).pillar_x
            far = center + scale * FOCAL * DOOR_X / BACK
            y = -2.25
            rulers.add(VGroup(trace([xy(near, y), xy(far, y)], TEXT, 3),
                              trace([xy(near, y - .14), xy(near, y + .14)], SLATE_LIGHT, 6),
                              trace([xy(far, y - .14), xy(far, y + .14)], BLUE, 6)))
        self.at("that offset is called")
        self.play(LaggedStart(*[Create(rule) for rule in rulers], lag_ratio=.23), run_time=1.18)
        self.at("retinal disparity")
        disparity = heading("Retinal disparity")
        self.play(FadeIn(disparity), run_time=.46)
        self.at("combining the offset views")
        self.play(FadeOut(disparity), FadeOut(rulers), FadeOut(panels), run_time=.45)
        self.play(left.animate.shift(RIGHT * 1.12), right.animate.shift(LEFT * 1.12), run_time=1.01)
        self.play(FadeOut(left), FadeOut(right), FadeIn(hallway(person=OCCLUDED)), run_time=.73)
        self.at("called stereopsis")
        self.play(FadeIn(heading("Stereopsis")), run_time=.56)
        self.finish()


def step_pose(a):
    return interpolate(STEP_START, STEP_END, a), .81 * np.sin(3 * PI * a)


def stepping_hall(a, eye=MOTION_EYE):
    x, stride = step_pose(a)
    return hallway(eye=eye, person=x, stride=stride, arm=.25 * abs(stride))


class S09Motion(SpokenScene):
    def construct(self):
        picture = hallway(person=OCCLUDED)
        final_view = hallway(eye=MOTION_EYE, person=OCCLUDED)
        distances = VGroup(*[
            Arrow(xy(start, -3.22), xy(end, -3.22), buff=0, color=color,
                  stroke_width=5, max_tip_length_to_length_ratio=.21)
            for start, end, color in ((picture.pillar_x, final_view.pillar_x, SLATE_LIGHT),
                                      (picture.door_x, final_view.door_x, BLUE))
        ])
        self.add(picture)
        self.at("the nearby pillar", lead=.65)
        pass_time = self.t_of("distant door") + .45 - self.elapsed()
        move_picture(self, picture, lambda a: hallway(eye=MOTION_EYE * a, person=OCCLUDED), pass_time, linear)
        self.at("that speed difference")
        self.play(Create(distances), run_time=.68)
        self.at("even with one eye")
        retinal = frame(color=TEXT).set_stroke(width=4.5)
        self.play(FadeIn(retinal), run_time=.55)
        self.at("it's called motion parallax")
        parallax = heading("Motion parallax")
        self.play(FadeIn(parallax), run_time=.58)
        self.at("when the person steps", lead=.45)
        self.play(FadeOut(parallax), FadeOut(distances), FadeOut(retinal), run_time=.34)
        # The eye is fixed through the step. Only the figure's world position changes.
        move_picture(self, picture, lambda a: stepping_hall(.58 * a), 2.12)
        self.at("that's real motion")
        self.play(FadeIn(heading("Real motion")),
                  UpdateFromAlphaFunc(picture, lambda m, a: m.become(stepping_hall(.58 + .42 * a))),
                  run_time=2.64)
        self.finish()


SCREEN_SCALE = .89


def screen():
    wall = block(W, H + .1, WALL_SHADE)
    case = RoundedRectangle(width=W * SCREEN_SCALE + .38, height=H * SCREEN_SCALE + .34,
                            corner_radius=.14, stroke_color=SLATE_LIGHT, stroke_width=3,
                            fill_color=CEILING, fill_opacity=1).shift(DOWN * .06)
    return VGroup(wall, case)


def on_screen(picture):
    return picture.scale(SCREEN_SCALE, about_point=ORIGIN).shift(DOWN * .06)


def film_poses(scene, view, positions, hold):
    """Cut among discrete poses, with each source picture held for a fixed interval."""
    for position in positions:
        view.become(on_screen(stepping_hall(position)))
        scene.wait(hold)


class S10ApparentMotion(SpokenScene):
    def construct(self):
        view = stepping_hall(1)
        self.add(view)
        self.at("a screen can show")
        mount = screen()
        self.bring_to_back(mount)
        self.play(Transform(view, on_screen(stepping_hall(1))), run_time=1.33)
        schematic = scope_tag("Schematic", size=29, color=TEXT).move_to(xy(5.4, -3.41))
        self.at("using separate still pictures")
        self.play(FadeIn(schematic), run_time=.35)
        film_poses(self, view, (0, .4, .73, 1), .57)
        self.at("play them quickly")
        film_poses(self, view, np.linspace(0, 1, 19), 2 / 15)
        self.at("across the screen")
        self.wait(.4)
        self.at("that's apparent motion")
        apparent = heading("Apparent motion")
        self.play(swap(schematic, apparent, run_time=.66))
        film_poses(self, view, np.linspace(0, 1, 13), 2 / 15)
        self.at("in beta movement")
        self.play(swap(apparent, heading("Beta movement"), run_time=.63))
        self.at("still pictures make one")
        film_poses(self, view, np.linspace(0, 1, 19), 2 / 15)
        self.finish()


def floor_close(eye=0.):
    """Parallel tile seams viewed with a fixed downward tilt from the screen camera."""
    def project(x, y, z):
        return xy((x - eye) * 13.4 / z, 3.94 - (3.12 - y) * 13.4 / z)

    edges = (2.4, 4.75, 6.15, 8.0, 10.5, 15., 23., 48.)
    tiles = VGroup()
    for i, (near, far) in enumerate(zip(edges[:-1], edges[1:])):
        for j, (left, right) in enumerate(zip((-24., -1.40, 1.40), (-1.40, 1.40, 24.))):
            tiles.add(face(project, [(left, 0, near), (right, 0, near),
                                     (right, 0, far), (left, 0, far)],
                           ('#435169', '#708097')[(i + j) % 2]))
    return VGroup(block(W, H, FLOOR), tiles)


def direction_mark(x, direction):
    y = 3.42
    tip = x + .56 * direction
    return VGroup(trace([xy(x - .48 * direction, y), xy(tip, y)], TEXT, 10),
                  trace([xy(tip - .29 * direction, y + .22), xy(tip, y),
                         xy(tip - .29 * direction, y - .22)], TEXT, 10))


class S11MotionAftereffect(SpokenScene):
    def construct(self):
        view = on_screen(stepping_hall(1))
        self.add(screen(), view)
        self.at("motion can even seem")
        move_picture(self, view, lambda a: on_screen(hallway(eye=MOTION_EYE, tilt=2.16 * a,
                                                              person=STEP_END)), 1.38)
        floor = on_screen(floor_close(-.58))
        self.play(FadeOut(view), FadeIn(floor), run_time=.42)
        move_picture(self, floor, lambda a: on_screen(floor_close(-.58 + .58 * a)), 1.62)
        self.at("channels for opposite directions")
        left, right = direction_mark(-.91, -1), direction_mark(.91, 1)
        self.play(Create(left), Create(right), run_time=1.26)
        self.at("normally balance")
        self.wait(.32)
        self.at("prolonged motion one way")
        prolonged = caption("After prolonged viewing", size=32, y=-3.42).set_x(0)
        self.play(FadeIn(prolonged), run_time=.64)
        self.play(UpdateFromAlphaFunc(floor, lambda m, a: m.become(on_screen(floor_close(1.58 * a)))),
                  left.animate.set_stroke(opacity=.22), run_time=3.28, rate_func=linear)
        self.at("a still surface")
        self.play(FadeOut(left), FadeOut(right), FadeOut(prolonged), run_time=.47)
        drift = heading("Apparent drift")
        # The original floor stays fixed. Only contrast on the same seam changes.
        seam = trace([xy(-.38, -2.60), xy(-.07, 2.54)], TEXT, width=16).set_stroke(opacity=.65)
        self.at("can then seem to drift")
        self.play(FadeIn(seam), FadeIn(drift), run_time=.86)
        self.play(seam.animate.set_stroke(opacity=.14), run_time=.76)
        self.at("that's a motion after effect")
        self.play(swap(drift, heading("Motion aftereffect"), run_time=.78))
        self.play(seam.animate.set_stroke(opacity=.50), run_time=.46)
        self.play(FadeOut(seam), run_time=.76)
        self.finish()


class S12Return(SpokenScene):
    def construct(self):
        screen_view = VGroup(screen(), on_screen(floor_close(1.58)))
        picture = hallway(eye=.25, person=OCCLUDED + .19)
        self.add(screen_view, heading("Motion aftereffect"))
        self.at("look back down the hallway")
        self.play(FadeOut(*self.mobjects), FadeIn(picture), run_time=.87)
        move_picture(self, picture, lambda a: hallway(eye=.25 - .25 * a, person=OCCLUDED + .19 + .24 * a,
                                                        arm=.76 * a), 1.67)
        self.at("the edges belong")
        edge = hallway(person=OCCLUDED + .43, arm=.76).walker.right_sleeve
        self.play(Create(edge), run_time=1.22)
        self.play(FadeOut(edge), run_time=.71)
        self.at("overlap and shifting viewpoints")
        move_picture(self, picture, lambda a: hallway(eye=.42 * a,
                                                       person=OCCLUDED + .43 + .83 * a,
                                                       arm=.76 * (1 - a), stride=.55 * np.sin(PI * a)), 2.77)
        self.at("and successive views")
        move_picture(self, picture, lambda a: hallway(eye=.42, person=OCCLUDED + 1.26 + .85 * a,
                                                       stride=.68 * np.sin(PI * a)), 2.13)
        self.finish()


class S13End(EndCard):
    LINE = "Vision uses features and context to see objects, depth and motion."
