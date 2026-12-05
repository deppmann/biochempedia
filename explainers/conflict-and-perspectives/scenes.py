"""Two Views, One Hallway, paced to the supplied Kokoro narration."""

from bp_parts import *

# BLUE: Jordan. GOLD (amber): Sam. GREY: hidden information.
# RED: blame and elevated arousal. TEAL: calming and perspective.
# GREEN is reserved for workable plans, which this chapter does not show.
AMBER = GOLD
SLATE = "#101821"
FLOOR = "#2A4356"
WALL = "#1D3040"
RAIL = "#61798B"

JORDAN = np.array([-3.85, 0.42, 0])
SAM = np.array([1.92, -0.64, 0])
REST = 0.18
ALERT = 0.91
CLUE_DARK = "#263542"
CLUE_LIT = "#617582"
QUESTION = "First story: person or situation?"
PAPER_LOCATIONS = (
    (-2.32, -0.54, -0.33), (-1.72, -0.26, 0.35), (-1.25, -0.65, -0.21),
    (-2.05, -1.00, 0.30), (-2.77, -0.85, 0.13),
)


def xy(x, y):
    return np.array([x, y, 0.0])


def heading(text, color=TEXT, size=40):
    return fit_text(text, max_w=11.3, size=size, color=color, min_size=32).move_to(xy(-0.75, 3.29))


def hall_floor():
    deck = Rectangle(width=9.88, height=5.72, stroke_width=0, fill_color=FLOOR,
                     fill_opacity=1).move_to(xy(-1.32, 0))
    walls = VGroup()
    for side in (-1, 1):
        walls.add(Rectangle(width=9.88, height=0.33, stroke_width=0, fill_color=WALL,
                            fill_opacity=1).move_to(xy(-1.32, side * 2.69)))
        walls.add(Line(xy(-6.26, side * 2.51), xy(3.62, side * 2.51),
                       stroke_color=RAIL, stroke_width=2.5))
        for i, x in enumerate((-5.8, -4.35, -2.12, -0.82, 0.79, 2.80)):
            walls.add(Dot(xy(x + 0.15 * side, side * 2.69), radius=0.048 + 0.012 * (i % 2),
                          color=GREY, fill_opacity=0.45, stroke_width=0))
    return VGroup(deck, walls).set_z_index(-10)


def pupil(angle):
    return Polygon(xy(0.31, 0), xy(0.03, 0.15), xy(0.03, -0.15), stroke_width=0,
                   fill_color=SLATE, fill_opacity=1).rotate(angle, about_point=ORIGIN)


def scowl(color=SLATE):
    return VGroup(
        Line(xy(-0.21, 0.12), xy(-0.055, 0.06), color=color, stroke_width=3.5),
        Line(xy(0.055, 0.06), xy(0.21, 0.12), color=color, stroke_width=3.5),
        ArcBetweenPoints(xy(-0.13, -0.15), xy(0.13, -0.15), angle=-1.2,
                         color=color, stroke_width=3.5),
    )


def student(name, color, position, angle):
    rim = Circle(radius=0.47, stroke_color=color, stroke_width=2, stroke_opacity=0.7)
    head = Circle(radius=0.38, stroke_width=0, fill_color=color, fill_opacity=1)
    face = pupil(angle)
    body = VGroup(rim, head, face).shift(position).set_z_index(3)
    label = place_label(T(name, 33, color, weight=BOLD), body, dirs=(DOWN,), buff=0.33)
    label.set_z_index(4)
    token = VGroup(body, label)
    token.body, token.face, token.label = body, face, label
    return token


def papers_on_floor():
    return VGroup(*[
        RoundedRectangle(corner_radius=0.018, width=0.28, height=0.38, stroke_width=0,
                         fill_color=TEXT, fill_opacity=0.94).rotate(angle).move_to(xy(x, y))
        for x, y, angle in PAPER_LOCATIONS
    ]).set_z_index(1)


def arousal_gauge(level):
    """Qualitative level. The film gives no calibrated arousal measurements."""
    center = xy(6.15, 0)
    track = RoundedRectangle(corner_radius=0.24, width=0.90, height=5.14,
                             stroke_width=2, stroke_color=RAIL, fill_color=WALL,
                             fill_opacity=1).move_to(center)
    bottom = center + DOWN * 2.44

    def fill():
        fraction = level.get_value()
        heat = np.clip((fraction - 0.31) / 0.48, 0, 1)
        height = 4.88 * fraction
        return RoundedRectangle(
            corner_radius=0.20, width=0.69, height=height, stroke_width=0,
            fill_color=interpolate_color(ManimColor(TEAL), ManimColor(RED), heat),
            fill_opacity=1,
        ).move_to(bottom + UP * height / 2)

    value = always_redraw(fill)
    return VGroup(track, value)


def hallway(scene, level=REST):
    """Keep both students, the floor, and the gauge at the same landmarks on every cut."""
    scene.camera.background_color = ManimColor(SLATE)
    floor = hall_floor()
    jordan = student("Jordan", BLUE, JORDAN, -0.3)
    sam = student("Sam", AMBER, SAM, 0.30)
    papers = papers_on_floor()
    tracker = ValueTracker(level)
    meter = arousal_gauge(tracker)
    tag = scope_tag(size=24, color=TEXT)
    scene.add(floor, papers, jordan, sam, meter, tag)
    return floor, jordan, sam, papers, meter, tracker


def gauge_label(text="Bodily arousal", color=TEXT):
    return T(text, 29, color, weight=BOLD).move_to(xy(5.12, -2.88))


def missing_clue():
    panel = RoundedRectangle(corner_radius=0.22, width=1.94, height=1.72,
                             stroke_width=0, fill_color=CLUE_DARK,
                             fill_opacity=1).move_to(xy(4.66, 1.08))
    mark = T("?", 65, TEXT, weight=BOLD).move_to(xy(4.66, 1.10))
    label = VGroup(T("Missing", 29), T("clue", 29)).arrange(DOWN, buff=0.10).move_to(xy(4.66, -0.33))
    clue = VGroup(panel, mark, label).set_z_index(2)
    clue.panel, clue.mark = panel, mark
    return clue


def route(*points):
    return CubicBezier(*[xy(x, y) for x, y in points])


def dots_on(path, color, count=29, radius=0.059, opacity=1):
    return VGroup(*[Dot(path.point_from_proportion(t), radius=radius, color=color,
                       fill_opacity=opacity, stroke_width=0)
                    for t in np.linspace(0, 1, count)])


def dotted_perspective(opacity=0.95):
    path = route((-3.49, 0.77), (-2.1, 2.28), (0.83, 2.39), (1.76, -0.12))
    return dots_on(path, TEAL, radius=0.086, opacity=opacity).set_z_index(1)


def sightline(point, angle, color, length=4.15, spread=0.35, opacity=0.21):
    far = []
    for ray in np.linspace(angle - spread, angle + spread, 19):
        dx, dy = np.cos(ray), np.sin(ray)
        end_x = 3.60 if dx > 0 else -6.24
        end_y = 2.46 if dy > 0 else -2.46
        to_wall_x = (end_x - point[0]) / dx if abs(dx) > 1e-8 else np.inf
        to_wall_y = (end_y - point[1]) / dy if abs(dy) > 1e-8 else np.inf
        distance = min(length, to_wall_x, to_wall_y)
        far.append(point + distance * xy(dx, dy))
    return Polygon(point, *far, stroke_width=0, fill_color=color, fill_opacity=opacity).set_z_index(-2)


def sightlines():
    jordan = sightline(JORDAN, -0.25, BLUE, length=3.9)
    sam = sightline(SAM, 2.64, AMBER, length=4.15)
    return jordan, sam


def story_labels():
    return (
        boxed_label("Shoved me", BLUE, size=34, pad=0.22, fill_opacity=0.13).move_to(xy(-3.90, 1.75)),
        boxed_label("Glared at me", AMBER, size=34, pad=0.22, fill_opacity=0.13).move_to(xy(1.46, 1.06)),
    )


def branch_arrow(path, color, thickness, trail_width):
    tip_end = path.get_end()
    tip_start = path.point_from_proportion(0.93)
    tip = Arrow(tip_start, tip_end, buff=0, color=color, stroke_width=thickness,
                tip_length=0.20, max_tip_length_to_length_ratio=0.8)
    trail = path.copy().set_stroke(color, width=trail_width, opacity=0.48)
    path.set_stroke(color, width=thickness)
    return VGroup(trail, path, tip)


def explanations(blame_width=5.0, choices=False):
    blame_path = route((-3.35, 0.30), (-1.83, 0.10), (0.22, -1.00), (1.34, -0.65))
    check_path = route((-3.42, 0.76), (-1.85, 2.12), (1.56, 1.66), (3.59, 1.12))
    blame = branch_arrow(blame_path, RED, blame_width, 28 + 8 * (blame_width - 5))
    check = branch_arrow(check_path, TEAL, 5, 36)
    # Labels sit outside the paths and stay put as the branches gain emphasis.
    person = T("blame person", 32, TEXT).move_to(xy(-0.51, -1.83))
    situation = T("check situation", 32, TEXT).move_to(xy(-0.08, 2.16))
    if choices:
        for label, color in ((person, RED), (situation, TEAL)):
            circle = Circle(radius=0.14, color=color, stroke_width=3.5)
            circle.next_to(label, LEFT, buff=0.18)
            label.add(circle).set_z_index(2)
    return blame, check, person, situation


def choice_backings(labels):
    return VGroup(*[
        RoundedRectangle(corner_radius=0.12, width=label.width + 0.43, height=0.63,
                         stroke_width=0, fill_color=SLATE, fill_opacity=1).move_to(label)
        for label in labels
    ]).set_z_index(1)


def predict_card():
    return question_card(QUESTION, y=3.29, color=TEXT, size=42, max_w=11.5)


def alert_frame(scene, choices=True):
    world = hallway(scene, ALERT)
    clue = missing_clue()
    branches = explanations(choices=choices)
    meter_label = gauge_label()
    scene.add(clue, meter_label, *branches)
    if choices:
        scene.add(choice_backings(branches[2:]))
    return world, clue, branches


def pressure_rings(center):
    return VGroup(*[Arc(radius=r, start_angle=0.05, angle=PI - 0.10, arc_center=center,
                        color=RED, stroke_width=w)
                    for r, w in ((0.74, 12), (1.15, 10), (1.59, 8))])


def tension_brackets(inset=0.95):
    pairs = VGroup()
    for side in (-1, 1):
        x = JORDAN[0] + side * inset
        y = JORDAN[1]
        pairs.add(VMobject(stroke_color=RED, stroke_width=6).set_points_as_corners(
            [xy(x - side * 0.16, y + 0.37), xy(x, y + 0.37),
             xy(x, y - 0.37), xy(x - side * 0.16, y - 0.37)]
        ))
    return pairs


class S00Hook(SpokenScene, TitleCard):
    LESSON = "Handling Conflict and Seeing Other Perspectives"
    TITLE = "Two Views, One Hallway"

    def construct(self):
        _, jordan, sam, papers, _, _ = hallway(self)
        opening = heading("Same hall. Opposite stories. Why?")
        impact_j = xy(-3.98, 0.42)
        impact_s = xy(-3.48, -0.37)
        jordan.shift(xy(-5.16, 0.70) - JORDAN)
        jordan.label.next_to(jordan.body, UP, buff=0.17)
        sam.shift(xy(-3.33, -1.32) - SAM)
        settled = [paper.get_center().copy() for paper in papers]
        for i, paper in enumerate(papers):
            paper.move_to(xy(-4.55 + 0.060 * i, 0.93 + 0.035 * i))
        self.add(opening)
        self.at("two students")
        self.play(jordan.animate.shift(impact_j - jordan.body.get_center()),
                  sam.animate.shift(impact_s - sam.body.get_center()),
                  papers.animate.shift(xy(1.16, -0.28)), run_time=0.86)
        self.at("bump in one hallway")
        scatter = [paper.animate.move_to(end) for paper, end in zip(papers, settled)]
        self.play(LaggedStart(*scatter, lag_ratio=0.17),
                  jordan.animate.shift(JORDAN - impact_j),
                  sam.animate.shift(xy(-2.79, -0.63) - impact_s), run_time=2.15)
        self.at("walk away sure")
        self.play(sam.animate.shift(xy(-0.38, -0.63) - sam.body.get_center()), run_time=2.25)
        self.play(FadeOut(opening), FadeOut(jordan.label), run_time=0.45)
        jordan.label.next_to(jordan.body, DOWN, buff=0.33)
        self.play(FadeIn(jordan.label), run_time=0.38)
        jordan_view = sightline(JORDAN, -0.60, BLUE, length=3.36, spread=0.46, opacity=0.46)
        self.at("Jordan sees scattered papers")
        self.play(Rotate(jordan.face, -0.35, about_point=JORDAN), FadeIn(jordan_view), run_time=1.48)
        self.at("Sam leaving")
        self.play(sam.animate.shift(SAM - sam.body.get_center()), run_time=1.55)
        self.at("Sam notices")
        sam_view = sightline(SAM, 2.85, AMBER, length=5.87, spread=0.15, opacity=0.55)
        self.play(Rotate(sam.face, 2.55, about_point=SAM), FadeIn(sam_view), FadeOut(jordan_view),
                  run_time=1.22)
        self.at("scowl but misses")
        face = scowl().shift(JORDAN).set_z_index(3)
        self.play(ReplacementTransform(jordan.face, face), run_time=0.67)
        self.at("misses the papers")
        self.play(Rotate(sam.face, -2.55, about_point=SAM), FadeOut(sam_view), run_time=1.42)
        left, right = story_labels()
        self.at("split one shared second")
        self.play(FadeIn(left, shift=UP * 0.13), run_time=0.88)
        self.at("two opposite stories")
        self.play(FadeIn(right, shift=UP * 0.13), run_time=0.82)
        self.finish()


class S01Title(TitleCard):
    LESSON = S00Hook.LESSON
    TITLE = S00Hook.TITLE

    def construct(self):
        _, jordan, _, _, _, _ = hallway(self)
        jordan.body.remove(jordan.face)
        jordan.body.add(scowl().shift(JORDAN).set_z_index(3))
        left, right = story_labels()
        title = T(self.TITLE, 48, font=TITLE_FONT).move_to(xy(-0.75, 3.29))
        self.add(left, right, title)
        self.play(FadeOut(left), FadeOut(right), run_time=0.65)
        self.wait(0.75)
        self.play(FadeOut(title), run_time=0.60)


class S02Sightlines(SpokenScene):
    def construct(self):
        _, jordan, sam, papers, _, _ = hallway(self)
        jordan_cone, sam_cone = sightlines()
        self.at("sensory clues")
        self.play(FadeIn(jordan_cone), run_time=1.65)
        self.at("eyes and ears")
        self.play(Transform(jordan_cone, sightline(JORDAN, -0.51, BLUE, length=3.9, opacity=0.34)),
                  Rotate(jordan.face, -0.21, about_point=JORDAN),
                  papers.animate.set_fill(opacity=1), run_time=3.10)
        self.at("standing in different spots")
        self.play(FadeIn(sam_cone), Rotate(sam.face, 2.34, about_point=SAM), run_time=0.96)
        self.play(Transform(sam_cone, sightline(SAM, 2.57, AMBER, opacity=0.32)),
                  Transform(jordan_cone, sightlines()[0]),
                  Rotate(jordan.face, 0.26, about_point=JORDAN), run_time=2.90)
        marker = missing_clue()
        self.at("your brain uses")
        self.play(FadeIn(marker), run_time=0.88)
        self.at("what you expect")
        self.play(Transform(sam_cone, sightlines()[1]),
                  marker.panel.animate.set_fill(CLUE_LIT), run_time=0.74)
        self.at("fill in missing details")
        guess = dots_on(route((3.97, 0.54), (3.98, 1.46), (4.20, 1.95), (5.29, 1.46)),
                        BLUE, count=12, radius=0.05).set_z_index(2)
        self.play(LaggedStart(*[FadeIn(dot) for dot in guess], lag_ratio=0.22),
                  marker.panel.animate.set_fill(CLUE_DARK), run_time=1.57)
        self.finish()


class S03PerspectiveAndBias(SpokenScene):
    def construct(self):
        _, jordan, sam, papers, _, _ = hallway(self)
        jordan.face.rotate(0.05, about_point=JORDAN)
        sam.face.rotate(2.34, about_point=SAM)
        jordan_restored = jordan.body.copy()
        jordan_restored[2].rotate(-0.05, about_point=JORDAN)
        sam_restored = sam.body.copy()
        sam_restored[2].rotate(-2.34, about_point=SAM)
        clue = missing_clue()
        jordan_cone, sam_cone = sightlines()
        arc = dotted_perspective()
        self.add(clue, jordan_cone, sam_cone)
        self.at("stepping mentally")
        self.play(LaggedStart(*[FadeIn(dot) for dot in arc], lag_ratio=0.17),
                  Transform(jordan_cone, sightline(JORDAN, -0.25, BLUE, length=3.9, opacity=0.06)),
                  Transform(sam_cone, sightline(SAM, 2.89, AMBER, length=5.60, opacity=0.37)),
                  run_time=3.4)
        self.at("is perspective")
        label = heading("Perspective-taking", TEAL)
        self.play(FadeIn(label),
                  Transform(sam_cone, sightline(SAM, 2.67, AMBER, length=5.7,
                                                spread=0.28, opacity=0.59)), run_time=1.55)
        self.at("ego centric bias")
        bias = heading("Egocentric bias", BLUE)
        self.play(swap(label, bias, run_time=1.02))
        self.at("starting from your own view")
        self.play(Transform(jordan_cone, sightline(JORDAN, -0.29, BLUE, length=4.8,
                                                   spread=0.48, opacity=0.51)),
                  Transform(sam_cone, sightline(SAM, 2.64, AMBER, length=3.8, opacity=0.13)),
                  run_time=2.2)
        self.at("takes effort to overcome")
        self.play(Transform(sam_cone, sightline(SAM, 2.68, AMBER, length=4.45, opacity=0.31)),
                  run_time=2.55)
        self.play(FadeOut(bias), FadeOut(jordan_cone), FadeOut(sam_cone), FadeOut(arc),
                  FadeOut(jordan.label), FadeOut(sam.label), FadeOut(papers),
                  run_time=0.63)

        self.at("knowing a text")
        panels = TwoPanel("Sender", "Receiver", colors=(BLUE, AMBER),
                          top=2.15, bottom=-1.76, width=8.65, gap=0.47)
        panels.shift(LEFT * 1.32)
        chat = [boxed_label("Nice job!", TEXT, size=34, pad=0.20, fill_opacity=0.10)
                .move_to(xy(x, 0.16)) for x in (-3.60, 0.96)]
        joke = T("Joke!", 36, BLUE, weight=BOLD).move_to(xy(-3.60, -0.87))
        unknown = T("?", 43, TEXT, weight=BOLD).move_to(xy(0.96, -0.87))
        self.play(ReplacementTransform(jordan.body, panels.left_frame),
                  ReplacementTransform(sam.body, panels.right_frame),
                  FadeOut(clue), run_time=0.72)
        self.play(FadeIn(panels.left_head), FadeIn(panels.right_head),
                  FadeIn(chat[0]), FadeIn(chat[1]), run_time=0.56)
        self.at("you may assume")
        self.play(FadeIn(joke), run_time=0.50)
        self.at("your friend reads it")
        self.play(FadeIn(unknown), run_time=0.51)
        self.wait(1.0)
        # Begin the fade after the final words of the example.
        self.at("way too", lead=-0.75)
        self.play(FadeOut(panels.left_head), FadeOut(panels.right_head),
                  FadeOut(chat[0]), FadeOut(chat[1]), FadeOut(joke), FadeOut(unknown),
                  run_time=0.25)
        self.play(ReplacementTransform(panels.left_frame, jordan_restored),
                  ReplacementTransform(panels.right_frame, sam_restored),
                  FadeIn(papers), FadeIn(clue), run_time=0.33)
        self.play(FadeIn(jordan.label), FadeIn(sam.label), run_time=0.17)
        self.finish()


class S04Attribution(SpokenScene):
    def construct(self):
        _, jordan, _, _, _, _ = hallway(self)
        clue = missing_clue()
        self.add(clue)
        blame, check, person, situation = explanations()
        self.at("when something frustrating")
        cone = sightline(JORDAN, -0.46, BLUE, length=3.55, spread=0.46, opacity=0.49)
        self.play(FadeIn(cone), Rotate(jordan.face, -0.32, about_point=JORDAN), run_time=1.67)
        self.at("build an attribution")
        self.play(FadeOut(cone), run_time=0.79)
        self.play(FadeIn(heading("Attribution")), run_time=0.62)
        self.at("explanation for why")
        fork = VGroup(*[branch[1].copy().set_stroke(GREY, width=46, opacity=0.72)
                        for branch in (blame, check)])
        self.play(Create(fork), run_time=2.52)
        self.at("one kind blames")
        self.play(Create(blame), FadeOut(fork[0]), run_time=1.44)
        self.at("calling Sam rude")
        self.play(FadeIn(person), run_time=0.57)
        self.at("another points")
        self.play(Create(check), FadeOut(fork[1]), run_time=0.92)
        self.at("the situation")
        self.play(FadeIn(situation), run_time=0.54)
        self.at("faces alone")
        face = VGroup(Circle(radius=0.88, color=BLUE, stroke_width=4, fill_opacity=1,
                             fill_color=BLUE), scowl().scale(2.37)).move_to(xy(-5.36, -1.48))
        self.play(GrowFromCenter(face), run_time=1.57)
        self.at("weak clues")
        weak = T("Weak clue?", 32, TEXT).move_to(xy(-3.30, -2.07))
        self.play(FadeIn(weak), run_time=0.67)
        self.at("actually intends")
        self.play(FadeOut(face), FadeOut(weak), run_time=0.96)
        self.finish()


class S05ArousalAndIdea(SpokenScene):
    def construct(self):
        _, _, _, _, _, level = hallway(self)
        clue = missing_clue()
        blame, check, person, situation = explanations()
        arc = dotted_perspective()
        trace = route((-3.49, 0.77), (-2.1, 2.28), (0.83, 2.39), (1.76, -0.12))
        trace.set_stroke(TEAL, width=47, opacity=0.62).set_z_index(-1)
        self.add(clue, blame, check, person, situation)
        self.at("angry feelings")
        self.play(FadeOut(person), FadeOut(situation), FadeOut(blame), FadeOut(check),
                  run_time=0.52)
        self.play(FadeIn(arc), FadeIn(trace), run_time=1.03)
        self.at("a sharp clash")
        alarm = Sector(radius=1.57, start_angle=0.02, angle=PI - 0.04,
                       stroke_width=0, fill_color=RED, fill_opacity=0.58,
                       arc_center=JORDAN).set_z_index(0)
        self.play(GrowFromPoint(alarm, JORDAN), level.animate.set_value(0.47), run_time=2.70)
        self.at("raising heart rate")
        rings = pressure_rings(JORDAN)
        beats = [Succession(Create(ring, run_time=0.26), FadeOut(ring, run_time=0.21))
                 for ring in rings]
        self.play(LaggedStart(*beats, lag_ratio=0.65), FadeOut(alarm), level.animate.set_value(0.61),
                  run_time=1.30)
        self.at("muscle tension")
        brackets = tension_brackets()
        self.play(FadeIn(brackets), run_time=0.40)
        self.play(Transform(brackets, tension_brackets(0.60)), level.animate.set_value(0.70),
                  run_time=1.35)
        self.at("revved up body")
        self.play(FadeOut(brackets), level.animate.set_value(0.79), run_time=1.25)
        self.at("bodily arousal")
        self.play(FadeIn(gauge_label()), run_time=0.64)
        self.at("can make perspective")
        self.play(arc.animate.set_fill(opacity=0.32), level.animate.set_value(0.83), FadeOut(trace),
                  run_time=1.98)
        self.at("rely on one viewpoint")
        narrow = sightline(JORDAN, -0.21, BLUE, length=4.65, spread=0.28, opacity=0.52)
        self.play(FadeIn(narrow), run_time=1.60)
        self.at("react while upset")
        self.play(Create(blame), run_time=1.28)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        _, _, _, _, _, level = hallway(self, 0.83)
        clue = missing_clue()
        self.add(gauge_label(), clue)
        blame, check, person, situation = explanations(choices=True)
        narrow = sightline(JORDAN, -0.21, BLUE, length=4.65, spread=0.28, opacity=0.52)
        last_blame = explanations()[0]
        self.add(narrow, dotted_perspective(0.32), last_blame)
        self.at("watch both pieces")
        self.play(FadeOut(narrow), FadeOut(last_blame), run_time=2.08)
        self.at("Jordan misses a clue")
        self.play(clue.panel.animate.set_fill(CLUE_LIT), run_time=1.40)
        self.at("Jordan's bodily arousal")
        self.play(level.animate.set_value(0.99), clue.panel.animate.set_fill(CLUE_DARK),
                  run_time=1.17)
        self.play(level.animate.set_value(ALERT), run_time=1.10)
        self.at("what might Jordan do first")
        self.play(FadeIn(predict_card()), run_time=0.65)
        self.at("blame Sam")
        self.play(Create(blame), FadeIn(person), run_time=1.17)
        self.at("look for a clue")
        self.play(Create(check), run_time=1.40)
        self.play(FadeIn(situation), run_time=0.45)
        self.play(FadeIn(choice_backings((person, situation))), run_time=1.01)
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        from layout_check import Checker

        alert_frame(self)
        self.add(dotted_perspective(0.32), predict_card())
        checker = Checker(self)
        checker.sample()
        self.wait(4.5)
        checker.flush()


class S08Reveal(SpokenScene):
    def construct(self):
        world, clue, (blame, check, person, situation) = alert_frame(self)
        level = world[-1]
        cool_arc = dotted_perspective(0.32)
        self.add(cool_arc)
        # The spoken answer starts on a cut from the held question.
        blame.become(explanations(12.0)[0])
        self.at("Jordan might blame")
        self.play(Transform(blame, explanations(13.0)[0]), run_time=1.40)
        self.at("your own view")
        cone = sightline(JORDAN, -0.15, BLUE, length=4.75, spread=0.30, opacity=0.34)
        self.play(FadeIn(cone), run_time=1.35)
        self.play(Transform(cone, sightline(JORDAN, -0.21, BLUE, length=4.8,
                                            spread=0.39, opacity=0.59)), run_time=1.40)
        self.at("what stays hidden")
        self.play(clue.panel.animate.set_fill(CLUE_LIT), run_time=1.32)
        self.at("without situational clues")
        self.play(clue.panel.animate.set_fill(CLUE_DARK), run_time=1.44)
        self.at("blaming Sam feels obvious")
        self.play(Transform(blame, explanations(14.0)[0]),
                  Transform(cone, sightline(JORDAN, -0.24, BLUE, length=4.85,
                                             spread=0.48, opacity=0.59)),
                  run_time=1.68)
        self.at("high arousal keeps")
        self.play(level.animate.set_value(0.99),
                  Transform(cone, sightline(JORDAN, -0.23, BLUE, length=4.85,
                                             spread=0.35, opacity=0.66)),
                  run_time=1.78)
        self.at("even harder to imagine")
        self.play(cool_arc.animate.set_fill(opacity=0.14), level.animate.set_value(ALERT),
                  Transform(cone, sightline(JORDAN, -0.21, BLUE, length=4.8,
                                             spread=0.27, opacity=0.56)),
                  run_time=2.16)
        self.finish()


class S09DeEscalation(SpokenScene):
    def construct(self):
        _, _, _, _, _, level = hallway(self, ALERT)
        clue = missing_clue()
        arc = dotted_perspective(0.14)
        cone = sightline(JORDAN, -0.21, BLUE, length=4.8, spread=0.27, opacity=0.56)
        blame, _, person, _ = explanations(14.0)
        meter_label = gauge_label()
        self.add(clue, arc, cone, blame, person, meter_label)
        self.at("handling a clash well")
        calm = Arc(radius=0.92, start_angle=0.03, angle=PI - 0.06, arc_center=JORDAN,
                   color=TEAL, stroke_width=18)
        self.play(Create(calm), run_time=1.77)
        self.at("with de escalation")
        self.play(swap(meter_label, gauge_label("De-escalation", TEAL), run_time=1.02))
        self.at("lowering emotional heat")
        self.play(level.animate.set_value(0.51),
                  calm.animate.scale(1.55, about_point=JORDAN).set_stroke(width=11),
                  Transform(blame, explanations(5.0)[0]), run_time=2.85)
        self.at("before trying to talk")
        self.play(FadeOut(person), FadeOut(blame), FadeOut(cone), run_time=1.36)
        self.at("calming habits")
        self.play(level.animate.set_value(0.25), arc.animate.set_fill(opacity=0.64),
                  FadeOut(calm), run_time=2.85)
        self.at("one review compared")
        # One count at a time, with no implied comparison between unlike units.
        self.play(arc.animate.set_fill(opacity=0.88), level.animate.set_value(REST), run_time=1.72)
        studies = heading("154 studies", size=47)
        people = heading("Over 10,000 people", size=47)
        self.at("154 studies")
        self.play(FadeIn(studies), run_time=0.64)
        self.at("over 10 000 people")
        self.play(swap(studies, people, run_time=0.78))
        self.at("on average calming")
        self.play(FadeOut(people), run_time=0.52)
        average = heading("On average", TEAL)
        self.play(FadeIn(average), run_time=0.54)
        self.at("lowered arousal")
        down = Arrow(xy(-3.89, -1.03), xy(-3.89, -2.29), buff=0,
                     color=TEAL, stroke_width=16, tip_length=0.34)
        self.play(GrowArrow(down), run_time=0.89)
        self.at("reduced anger")
        self.play(FadeIn(T("Anger and aggression", 36, TEXT).move_to(xy(-1.10, -1.90))),
                  run_time=0.82)
        self.finish()


class S10ReturnAndHandoff(SpokenScene):
    def construct(self):
        _, jordan, sam, _, _, level = hallway(self)
        clue = missing_clue()
        arc = dotted_perspective(0.35)
        narrow = sightline(JORDAN, -0.21, BLUE, length=4.8, spread=0.32, opacity=0.48)
        self.add(clue, arc, narrow, gauge_label())
        self.at("clash can snowball")
        self.play(Transform(narrow, sightline(JORDAN, -0.27, BLUE, length=4.8,
                                               spread=0.16, opacity=0.68)),
                  level.animate.set_value(ALERT), run_time=3.0)
        self.at("cooling down first")
        self.play(FadeOut(narrow), arc.animate.set_fill(opacity=0.79),
                  level.animate.set_value(REST), run_time=1.65)
        self.at("look past your own spot")
        other_side = sightline(SAM, 2.85, AMBER, length=5.75, spread=0.15, opacity=0.53)
        self.play(Rotate(sam.face, 2.55, about_point=SAM),
                  Rotate(jordan.face, 0.11, about_point=JORDAN), FadeIn(other_side),
                  run_time=1.70)
        self.at("uncover what Jordan missed")
        self.play(clue.panel.animate.set_fill(CLUE_LIT), FadeOut(other_side), run_time=2.10)
        self.at("then test venting")
        prompt = caption("Does venting help?", size=38, y=-3.33)
        self.play(FadeIn(prompt), clue.panel.animate.set_fill(CLUE_DARK), run_time=1.56)
        self.finish()


class S11End(EndCard):
    LINE = "Cool down before trusting one view of a clash."
