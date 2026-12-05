"""A tabletop theatre for remembering, source judgments, and memory dysfunction.

COLOUR MAP: amber (GOLD) = stored details, cyan (BLUE) = present cues,
violet (#A888E0) = later input or rivals, ivory (TEXT) = the report window.
Red remains the umbrella's colour and marks interrupted routes in the model.
"""
from bp_parts import *
from bp_style import EndCard
from manim.utils.rate_functions import ease_out_cubic

AMBER, CYAN, VIOLET, IVORY = GOLD, BLUE, "#A888E0", TEXT
MATTE, PAPER, RAIL = "#31444E", "#303543", "#485262"
PARK, GRASS, SKY = "#82A997", "#537C70", "#456A7E"
LEFT_X, RIGHT_X = -3.55, 2.80
CARD_Y = 0.45
QUESTION = "Who told the joke?"
QUESTION_STYLE = dict(y=-2.87, size=37, color=IVORY)


def point(x, y):
    return np.array([x, y, 0.0])


def plate(w, h, color, *, outline=None, roundness=0.17, opacity=1):
    return RoundedRectangle(
        width=w, height=h, corner_radius=roundness,
        fill_color=color, fill_opacity=opacity,
        stroke_color=outline or color, stroke_width=2.4 if outline else 0,
    )


def shape(points, color):
    return Polygon(*[point(x, y) for x, y in points], stroke_width=0,
                   fill_color=color, fill_opacity=1)


def ink_line(start, end, color=IVORY, width=4):
    return Line(point(*start), point(*end), stroke_color=color, stroke_width=width)


def dot(x, y, radius, color):
    return Dot(point(x, y), radius=radius, color=color)


def icon(kind, color=IVORY):
    """Letterless illustrations used on the scenery and on theatre cards."""
    if kind == "umbrella":
        rim = Arc(radius=0.72, start_angle=0, angle=PI, color=RED, stroke_width=0)
        canopy = VMobject(fill_color=RED, fill_opacity=1, stroke_width=0)
        canopy.set_points(rim.get_points()).add_line_to(rim.get_start())
        handle = VMobject(stroke_color=IVORY, stroke_width=5, fill_opacity=0)
        handle.set_points_as_corners([point(0, 0.03), point(0, -0.48)])
        handle.add_cubic_bezier_curve_to(point(0, -0.83), point(0.37, -0.81), point(0.37, -0.54))
        ribs = VGroup(ink_line((0, 0.60), (-0.28, 0.12), "#FFD3C8", 2.5),
                      ink_line((0, 0.60), (0.28, 0.12), "#FFD3C8", 2.5))
        return VGroup(handle, canopy, ribs)
    if kind == "picnic":
        return VGroup(
            shape([(-0.81, -0.53), (0.81, -0.53), (0.55, 0.04), (-0.53, 0.04)], "#EAB987"),
            shape([(-0.64, -0.38), (0.69, -0.38), (0.60, -0.19), (-0.61, -0.19)], "#B86D57"),
            shape([(-0.26, -0.53), (0.01, -0.53), (0.07, 0.04), (-0.14, 0.04)], "#B86D57"),
            Arc(radius=0.25, angle=PI, arc_center=point(0.28, 0.31), color=IVORY, stroke_width=4),
            plate(0.71, 0.34, "#BA7F50", roundness=0.09).move_to(point(0.28, 0.19)),
        )
    if kind == "speech":
        return VGroup(plate(1.46, 0.83, color),
                      shape([(-0.48, -0.36), (-0.39, -0.64), (-0.14, -0.36)], color),
                      *[dot(x, 0, 0.061, BG) for x in (-0.31, 0, 0.31)])
    if kind == "eye":
        return VGroup(ArcBetweenPoints(point(-0.74, 0), point(0.74, 0), angle=-1.5, color=color, stroke_width=5),
                      ArcBetweenPoints(point(-0.74, 0), point(0.74, 0), angle=1.5, color=color, stroke_width=5),
                      dot(0, 0, 0.21, color), dot(0.06, 0.06, 0.058, BG))
    if kind == "person":
        return VGroup(dot(0, 0.37, 0.30, color),
                      plate(1.12, 0.72, color, roundness=0.31).move_to(point(0, -0.34)))
    if kind == "crash":
        def car(facing):
            silhouette = shape([(-0.49, -0.22), (0.49, -0.22), (0.49, 0.02),
                                (0.28, 0.11), (0.09, 0.33), (-0.34, 0.33),
                                (-0.47, 0.13)], color)
            return VGroup(silhouette, dot(-0.26, -0.22, 0.11, BG),
                          dot(0.26, -0.22, 0.11, BG)).stretch(facing, 0)
        left = car(1).rotate(-0.13).shift(LEFT * 0.56)
        right = car(-1).rotate(0.13).shift(RIGHT * 0.56)
        spark = VGroup(ink_line((0, 0.32), (0.09, 0.65), IVORY, 4),
                       ink_line((-0.12, 0.38), (-0.26, 0.54), IVORY, 4),
                       ink_line((0.15, 0.31), (0.33, 0.47), IVORY, 4))
        return VGroup(left, right, spark)
    if kind == "book":
        return VGroup(shape([(-0.75, 0.51), (-0.12, 0.39), (0, 0.22), (0, -0.57), (-0.75, -0.39)], color),
                      shape([(0.75, 0.51), (0.12, 0.39), (0, 0.22), (0, -0.57), (0.75, -0.39)], color),
                      ink_line((0, 0.28), (0, -0.52), BG, 4))
    if kind == "pencil":
        pencil = VGroup(plate(0.26, 1.16, color, roundness=0.06).move_to(UP * 0.11),
                        shape([(-0.13, -0.46), (0.13, -0.46), (0, -0.76)], color))
        return pencil.rotate(-0.57, about_point=point(0, -0.76))
    if kind == "office":
        return VGroup(plate(1.35, 0.89, color), plate(1.08, 0.62, BG),
                      ink_line((0, -0.42), (0, -0.70), color, 7),
                      ink_line((-0.45, -0.71), (0.45, -0.71), color, 7))
    if kind == "hospital":
        return VGroup(plate(1.57, 0.33, color).move_to(DOWN * 0.14),
                      ink_line((-0.80, -0.56), (-0.80, 0.46), color, 7),
                      ink_line((0.74, -0.56), (0.74, 0.09), color, 7),
                      dot(-0.48, 0.14, 0.20, color),
                      plate(0.94, 0.40, color, roundness=0.12).move_to(point(0.23, 0.10)))
    if kind == "reasoning":
        return VGroup(ink_line((-0.47, -0.39), (0, 0.39), color, 5),
                      ink_line((0, 0.39), (0.47, -0.39), color, 5),
                      *[dot(x, y, 0.17, color) for x, y in [(-0.47, -0.39), (0, 0.39), (0.47, -0.39)]])
    if kind == "daily":
        return VGroup(shape([(-0.75, 0.02), (0, 0.64), (0.75, 0.02),
                             (0.54, 0.02), (0.54, -0.57), (-0.54, -0.57), (-0.54, 0.02)], color),
                      plate(0.27, 0.46, BG, roundness=0.04).move_to(DOWN * 0.35))
    if kind == "detail":
        return VGroup(RegularPolygon(4, radius=0.41, fill_color=color,
                                     fill_opacity=1, stroke_width=0).shift(LEFT * 0.39),
                      dot(0.40, -0.22, 0.26, color), dot(0.33, 0.43, 0.13, color))
    raise ValueError(f"Unknown theatre illustration: {kind}")


def theatre():
    """Rebuild the rail, scenic bay, and report window at their fixed landmarks."""
    scenery = plate(4.68, 4.22, MATTE, outline=RAIL).move_to(point(LEFT_X, CARD_Y))
    window = plate(6.64, 4.55, PAPER, outline=IVORY, roundness=0.21).move_to(point(RIGHT_X, CARD_Y))
    inset = plate(6.19, 4.09, MATTE, outline=RAIL).move_to(window)
    rail = plate(12.22, 0.32, RAIL, roundness=0.12).move_to(point(0.1, -2.07))
    edge = ink_line((-5.77, -2.03), (5.97, -2.03), GREY, 2)
    return VGroup(scenery, window, inset, rail, edge).set_z_index(-4)


def setting(kind):
    """Interchangeable scenery, always seated in the same bay."""
    if kind == "picnic":
        backdrop = plate(4.33, 3.86, SKY)
        hill = shape([(-2.09, -1.81), (-2.09, -0.36), (-1.38, -0.05), (-0.57, -0.38),
                      (0.31, 0.15), (1.14, -0.09), (2.09, 0.24), (2.09, -1.81)], GRASS)
        trunk = ink_line((-1.31, -0.52), (-1.31, 0.96), "#C28D67", 10)
        crown = VGroup(dot(-1.31, 0.96, 0.51, PARK), dot(-1.62, 0.67, 0.35, PARK),
                       dot(-0.99, 0.78, 0.38, PARK))
        picnic = icon("picnic").scale(1.39).move_to(point(0.43, -0.73))
        scene = VGroup(backdrop, hill, trunk, crown, picnic)
    else:
        fills = {"speech": "#3D4666", "crash": "#444D61", "hospital": "#365565"}
        scene = VGroup(plate(4.33, 3.86, fills[kind]), icon(kind, IVORY).scale(1.79).move_to(ORIGIN))
    return scene.move_to(point(LEFT_X, CARD_Y))


def ticket(kind, color, x, y=CARD_Y, *, w=2.27, h=2.27):
    """A single information card. Keep the drawing and its carrier together."""
    faces = {AMBER: "#645B3C", CYAN: "#34596A", VIOLET: "#5B4E77"}
    body = plate(w, h, faces[color], outline=color)
    # A letterless tab in the same colour shows which kind of information this is.
    tab = plate(0.56, 0.10, color, roundness=0.04).move_to(point(0, h / 2 - 0.25))
    drawing = icon(kind, color if kind != "umbrella" else IVORY)
    fit(drawing, max_w=w - 0.44, max_h=h - 0.62)
    drawing.move_to(point(0, -0.12))
    return VGroup(body, tab, drawing).move_to(point(x, y))


def report_title(text):
    return fit_text(text, max_w=5.75, size=34, min_size=28, color=IVORY,
                    weight=BOLD).move_to(point(RIGHT_X, 1.96))


def heading(text, color=IVORY):
    return fit_text(text, max_w=9.7, size=38, min_size=30, color=color,
                    weight=BOLD).move_to(point(-0.5, 3.20))


def cue(text, x, y, color=CYAN):
    return boxed_label(text, color, size=30, min_size=28, pad=0.17).move_to(point(x, y))


def schematic():
    return scope_tag("Schematic", size=28, color=IVORY)


def picnic_window():
    return ticket("picnic", AMBER, 1.35), ticket("umbrella", VIOLET, 4.28)


def joke_window():
    stage, backdrop = theatre(), setting("speech")
    joke = ticket("speech", AMBER, 1.40)
    slot = plate(2.27, 2.27, BG, outline=GREY).move_to(point(4.26, CARD_Y))
    return stage, backdrop, joke, slot


def source_ports():
    return tuple(
        VGroup(ticket(kind, CYAN, x, -0.51, w=1.65, h=1.14),
               T(label, 28, CYAN).move_to(point(x, -1.34)))
        for kind, label, x in (("speech", "told", 1.20), ("eye", "saw", 4.39))
    )


def speed_questions():
    labels = ("Speed question · verb A", "Speed question · verb B", "No speed question")
    return VGroup(*[boxed_label(label, VIOLET, size=30, min_size=28, box=(5.60, 0.71),
                               fill_opacity=0.19).move_to(point(RIGHT_X, y))
                    for label, y in zip(labels, (1.50, 0.44, -0.62))])


def report_sheets():
    """Identical backs preserve the distinction between reports and their content."""
    return VGroup(*[VGroup(plate(2.49, 2.31, fill, outline=IVORY),
                           plate(1.18, 0.11, IVORY, roundness=0.04).shift(UP * 0.70),
                           plate(1.18, 0.11, GREY, roundness=0.04).shift(UP * 0.42))
                    .move_to(point(x, 0.19))
                    for x, fill in [(3.40, "#596172"), (2.80, "#646D7E"), (2.20, "#727C8D")]])


def study_outcome():
    return theatre(), setting("crash"), cue("One week later", LEFT_X, -1.09), report_title("Later report"), report_sheets()


def support(active=True):
    """Connected blocks below the rail represent unspecified memory circuits."""
    color = CYAN if active else VIOLET
    link = ink_line((-0.99, 0), (0.99, 0), GREY, 4)
    nodes = [plate(0.47, 0.30, color, roundness=0.10).move_to(point(x, y))
             for x, y in [(-0.99, 0), (0, 0.13 if active else -0.19), (0.99, 0)]]
    return VGroup(link, *nodes).move_to(point(LEFT_X, -2.91))


def route_model():
    """The same two paths recur across the clinical examples. Neither is a scale."""
    bay = plate(4.33, 3.86, "#3C4F5B").move_to(point(LEFT_X, CARD_Y))
    y_top, y_bottom = 1.11, -0.35
    incoming = Arrow(point(-5.23, y_top), point(-3.17, y_top), buff=0,
                     color=CYAN, stroke_width=5, max_tip_length_to_length_ratio=0.13)
    outgoing = Arrow(point(-4.10, y_bottom), point(-1.78, y_bottom), buff=0,
                     color=CYAN, stroke_width=5, max_tip_length_to_length_ratio=0.13)
    storage = VGroup(plate(1.17, 2.76, PAPER, outline=IVORY),
                     *[plate(0.42, 0.16, AMBER, roundness=0.06).move_to(point(0, y))
                       for y in [-0.88, 0, 0.88]]).move_to(point(LEFT_X, CARD_Y))
    return VGroup(bay, storage, incoming, outgoing)


def route_card(kind, x, y):
    card = ticket(kind, AMBER, x, y, w=0.96, h=0.94)
    card[1].set_width(0.27)
    return card


def stop_gate(x, y):
    return plate(0.14, 0.83, RED, roundness=0.06).move_to(point(x, y))


def new_event_route():
    return route_card("picnic", -4.64, 1.11), stop_gate(-4.02, 1.11)


def motor_practice():
    """A pencil and trace that follow a single practice shape."""
    sheet = plate(5.40, 2.63, "#65798B", outline=IVORY).move_to(point(RIGHT_X, 0.11))
    path = VMobject(stroke_color=BG, stroke_width=10, fill_opacity=0)
    path.set_points_smoothly([point(0.72, -0.93), point(1.38, 0.14), point(2.12, 0.29),
                              point(2.86, -0.35), point(3.50, -0.92), point(4.36, -0.11)])
    pencil = icon("pencil", AMBER)
    hand = VGroup(plate(0.52, 0.29, "#EAB987", roundness=0.13).move_to(point(0.33, 0.04)),
                  plate(0.22, 0.35, "#EAB987", roundness=0.10).rotate(-0.69).move_to(point(0.15, -0.08)))
    pen_and_hand = VGroup(pencil, hand).scale(0.84)
    # The point of the pencil, rather than its centre, tracks the path.
    tip = np.array([pencil[1].get_vertices()[2][0], pencil[1].get_vertices()[2][1], 0])
    pen_and_hand.shift(path.get_start() - tip)
    return sheet, path, pen_and_hand


def draw_practice(path, pencil):
    start = pencil.get_center().copy()
    return AnimationGroup(Create(path, rate_func=linear), UpdateFromAlphaFunc(
        pencil, lambda p, alpha: p.move_to(start + path.point_from_proportion(alpha) - path.get_start()),
        rate_func=linear), rate_func=linear)


class S00Hook(SpokenScene):
    def construct(self):
        stage, backdrop = theatre(), setting("picnic")
        event, umbrella = picnic_window()
        clue = ticket("speech", CYAN, -0.01, -2.93, w=1.62, h=1.09)
        violet = umbrella.copy().move_to(point(-2.67, 0.75))
        carrier, tab, drawing = violet
        event_onstage = event.copy().shift(LEFT * 0.32)
        self.add(stage, backdrop, event_onstage)
        self.at("help bring memories", lead=0.65)
        self.play(FadeIn(clue, shift=RIGHT * 0.8),
                  event_onstage.animate.move_to(event), run_time=2.44)
        self.at("can they change")
        puzzle = question_card("Can cues change what returns?", y=3.19, color=IVORY, size=37)
        self.play(FadeIn(puzzle, shift=UP * 0.15), run_time=1.15)
        self.at("friend mentions", lead=0.3)
        self.play(FadeIn(VGroup(carrier, tab), shift=UP * 0.53), run_time=0.66)
        self.play(DrawBorderThenFill(drawing), run_time=2.22)
        self.at("you can picture", lead=0.65)
        self.play(FadeOut(puzzle), violet.animate(path_arc=-0.19).move_to(umbrella), run_time=2.05)
        self.at("it was never there", lead=0.25)
        self.play(FadeOut(clue, shift=LEFT * 0.46), run_time=1.01)
        self.finish()


class S01Title(TitleCard):
    TITLE = "How Remembering Can Go Wrong"
    LESSON = "Retrieval, Forgetting, Reconstruction and Memory Dysfunction"

    def construct(self):
        title = T(self.TITLE, 44, IVORY, font=TITLE_FONT).move_to(point(-0.30, 3.20))
        lesson = T(self.LESSON, 28, IVORY).move_to(point(0, -2.93))
        self.add(theatre(), setting("picnic"), *picnic_window(), title, lesson)
        self.wait(2)


class S02Umbrella(SpokenScene):
    def construct(self):
        stage, backdrop = theatre(), setting("picnic")
        event, umbrella = picnic_window()
        event.shift(LEFT * 0.32)
        clue = ticket("speech", CYAN, -0.02, -2.92, w=1.62, h=1.09)
        umbrella.set_z_index(-1)
        report_umbrella = umbrella.copy()
        umbrella.move_to(point(-2.42, CARD_Y)).fade(0.32)
        self.add(stage, backdrop.set_z_index(-2))
        self.at("recall pieces")
        self.play(FadeIn(event, shift=UP * 0.46), run_time=1.40)
        self.play(event.animate.shift(RIGHT * 0.32), run_time=1.78)
        self.at("the clues you have", lead=0.5)
        self.play(FadeIn(clue, shift=RIGHT * 0.68), run_time=1.71)
        self.at("words can supply", lead=0.65)
        self.play(FadeIn(umbrella, shift=RIGHT * 0.51), run_time=1.05)
        self.play(umbrella.animate(path_arc=0.24).move_to(point(4.28, CARD_Y)), run_time=2.90)
        self.at("memory distortion", lead=0.20)
        self.play(FadeOut(clue, shift=LEFT * 0.40),
                  FadeIn(heading("Misinformation effect"), shift=UP * 0.17), run_time=0.92)
        self.at("after misleading information", lead=0.10)
        self.play(Transform(umbrella, report_umbrella), run_time=1.52)
        self.finish()


class S03Predict(SpokenScene):
    def construct(self):
        stage, speech, joke, slot = joke_window()
        backdrop = setting("picnic")
        event, umbrella = picnic_window()
        title = heading("Misinformation effect")
        self.add(stage, backdrop, event, umbrella, title)
        self.at("try a joke")
        self.play(FadeOut(title), FadeOut(event, shift=LEFT * 0.43),
                  FadeOut(umbrella, shift=RIGHT * 0.43), run_time=0.62)
        self.play(ReplacementTransform(backdrop, speech), run_time=1.37)
        self.at("you can repeat", lead=0.75)
        self.play(FadeIn(joke, shift=RIGHT * 1.55), run_time=2.31)
        self.at("does that tell you", lead=0.2)
        self.play(FadeIn(question_card(QUESTION, **QUESTION_STYLE), shift=UP * 0.17), run_time=1.04)
        self.at("who told it", lead=-1.23)
        self.add(slot)
        self.finish()


class S04PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*joke_window(), question_card(QUESTION, **QUESTION_STYLE))
        self.wait(4.5)


class S05Source(SpokenScene):
    def construct(self):
        stage, backdrop, joke, slot = joke_window()
        question = question_card(QUESTION, **QUESTION_STYLE)
        friend = ticket("person", CYAN, 4.26)
        tag = schematic()
        caption_source = heading("Source monitoring")
        speech, eye = source_ports()
        clues = report_title("Familiarity · vividness").shift(UP * 0.19)
        umbrella = ticket("umbrella", VIOLET, 1.20, 0.98, w=2.15, h=1.63)
        umbrella[0].set_fill(VIOLET, opacity=0.73)
        self.add(stage, backdrop, joke, slot, question)
        self.at("you might retell")
        self.wait(1 / 15)
        self.remove(question, slot)
        self.play(FadeIn(friend, shift=RIGHT * 1.45), run_time=2.01)
        friend_name = place_label(T("The friend", 29, CYAN), friend, dirs=(DOWN,), buff=0.19)
        self.play(FadeIn(friend_name), run_time=0.65)
        self.at("judging where a memory")
        self.play(FadeIn(caption_source, shift=UP * 0.14), run_time=1.50)
        self.at("we infer the source", lead=0.55)
        self.play(FadeOut(joke), FadeOut(friend), FadeOut(friend_name),
                  ReplacementTransform(backdrop, setting("picnic")), run_time=1.53)
        self.play(FadeIn(speech, shift=RIGHT * 0.35),
                  FadeIn(eye, shift=LEFT * 0.35), FadeIn(tag), run_time=0.88)
        self.at("like familiarity", lead=0.15)
        self.play(FadeIn(clues), run_time=0.60)
        self.at("detail from the conversation", lead=0.66)
        self.play(FadeIn(umbrella, shift=UP * 0.39), run_time=0.68)
        self.at("may feel like", lead=0.5)
        self.play(umbrella.animate(path_arc=0.13).move_to(point(4.39, 0.98)), run_time=1.30)
        self.finish()


class S06Study(SpokenScene):
    def construct(self):
        stage, crash, week, later, sheets = study_outcome()
        backdrop = setting("picnic")
        title = heading("Loftus and Palmer")
        crash_card = ticket("crash", AMBER, RIGHT_X, 0.44, w=3.70, h=2.91)
        groups = speed_questions()
        self.add(stage, backdrop)
        self.at("loftus and palmer")
        self.play(ReplacementTransform(backdrop, crash), run_time=2.31)
        self.play(FadeIn(title, shift=UP * 0.15), run_time=0.92)
        self.at("wording changes", lead=0.12)
        self.play(FadeIn(crash_card, shift=RIGHT * 1.63), run_time=3.06)
        self.at("viewers watched", lead=0.14)
        self.play(crash_card.animate.shift(RIGHT * 0.40), run_time=1.39)
        self.at("two groups got", lead=0.46)
        self.play(FadeOut(crash_card, shift=LEFT * 0.54), run_time=0.61)
        self.play(FadeIn(groups[0], shift=RIGHT * 0.18), run_time=1.24)
        self.at("different verbs", lead=0.36)
        self.play(FadeIn(groups[1], shift=RIGHT * 0.18), run_time=1.33)
        self.at("a third group", lead=0.34)
        self.play(FadeIn(groups[2], shift=RIGHT * 0.18), run_time=1.57)
        self.at("a week later", lead=0.43)
        self.play(FadeOut(groups), FadeOut(title), run_time=0.67)
        self.play(FadeIn(week, shift=RIGHT * 0.65), run_time=1.05)
        self.at("answered yes or no", lead=0.24)
        self.play(FadeIn(later), FadeIn(sheets[1], shift=UP * 0.55), run_time=1.82)
        self.at("reports varied", lead=0.80)
        self.play(FadeIn(sheets[0], shift=RIGHT * 0.58),
                  FadeIn(sheets[2], shift=LEFT * 0.58), run_time=2.17)
        self.finish()


class S07StudyMotion(NarratedScene):
    def construct(self):
        stage, crash, week, later, sheets = study_outcome()
        crash_card = ticket("crash", AMBER, LEFT_X, 0.56, w=2.48, h=2.37)
        speed = cue("Speed question", RIGHT_X, 0.50, VIOLET)
        self.add(stage, crash, week, later, sheets)
        self.play(FadeOut(week), FadeOut(sheets, shift=DOWN * 0.27), FadeOut(later),
                  FadeIn(crash_card, shift=RIGHT * 0.43), run_time=1.40)
        self.play(FadeIn(speed), crash_card.animate.move_to(point(-0.29, 0.56)), run_time=2.73)
        self.play(FadeOut(speed, shift=RIGHT * 0.28), FadeOut(crash_card, shift=RIGHT * 0.48), run_time=1.26)
        self.play(FadeIn(week, shift=RIGHT * 0.70), run_time=1.23)
        week_copy = ticket("speech", CYAN, -3.60, -0.14, w=1.64, h=1.34)
        self.play(FadeIn(week_copy), run_time=0.56)
        self.play(week_copy.animate.move_to(point(RIGHT_X, 0.20)), run_time=2.41)
        self.play(FadeOut(week_copy), FadeIn(later), FadeIn(sheets[1], shift=UP * 0.75), run_time=1.24)
        self.play(FadeIn(sheets[0], shift=RIGHT * 0.58), FadeIn(sheets[2], shift=LEFT * 0.58), run_time=1.15)
        self.play(sheets.animate.stretch(1.14, 1).shift(UP * 0.13), run_time=1.80)


class S08Evidence(SpokenScene):
    def construct(self):
        stage, crash, week, later, sheets = study_outcome()
        sheets.stretch(1.14, 1).shift(UP * 0.13)
        slip = report_title("Yes or no?")
        detail = ticket("detail", AMBER, RIGHT_X, 0.52)
        bubble, eye = source_ports()
        source = ticket("detail", AMBER, 1.20, 1.01, w=1.61, h=1.31)
        choices = VGroup(cue("No", 1.28, 0.38, IVORY), cue("Yes", 4.30, 0.38, IVORY))
        no_marker = Circle(radius=0.18, color=GREY, stroke_width=3).move_to(point(1.28, -0.53))
        marker = dot(RIGHT_X, -0.79, 0.18, VIOLET)
        stored = ticket("picnic", AMBER, 1.36)
        present = ticket("speech", CYAN, 4.27)
        base = support()
        circuit_label = T("Memory circuits", 30, IVORY).move_to(point(-0.48, -2.91))
        self.add(stage, crash, week, later, sheets)
        self.at("yes or no answer", lead=0.46)
        self.play(FadeOut(week), FadeOut(sheets), swap(later, slip), run_time=1.29)
        self.play(FadeIn(detail, shift=RIGHT * 0.89), run_time=1.45)
        self.at("remember a changed detail", lead=1.26)
        changed = icon("detail", VIOLET).rotate(PI / 2).move_to(detail[2])
        self.play(Transform(detail[2], changed), run_time=1.79)
        self.at("mistake where it came", lead=0.51)
        self.play(FadeOut(detail), run_time=0.38)
        self.play(FadeIn(bubble), FadeIn(eye), FadeIn(source, shift=RIGHT * 0.33), run_time=0.56)
        self.play(source.animate.move_to(point(4.39, 1.01)), run_time=1.55)
        self.at("the wording might", lead=0.55)
        self.play(FadeOut(bubble), FadeOut(eye), FadeOut(source), run_time=0.32)
        self.play(FadeIn(choices), FadeIn(no_marker), FadeIn(marker), run_time=0.48)
        self.play(marker.animate.move_to(point(4.30, -0.38)),
                  rate_func=ease_out_cubic, run_time=1.26)
        self.at("remembering depends on", lead=0.41)
        self.play(FadeOut(choices), FadeOut(no_marker), FadeOut(marker), FadeOut(slip), run_time=0.58)
        self.play(ReplacementTransform(crash, setting("picnic")),
                  FadeIn(stored, shift=RIGHT * 0.76), run_time=1.67)
        self.at("present cues", lead=0.65)
        self.play(FadeIn(present, shift=LEFT * 0.69), run_time=0.98)
        self.at("brain circuits that help", lead=0.47)
        self.play(FadeIn(base, shift=UP * 0.43), run_time=1.45)
        self.play(FadeIn(circuit_label), FadeIn(schematic()), run_time=0.81)
        self.finish()


class S09Aging(SpokenScene):
    def construct(self):
        stage, backdrop, base = theatre(), setting("picnic"), support()
        stored = ticket("picnic", AMBER, 1.36)
        present = ticket("speech", CYAN, 4.27)
        circuits = T("Memory circuits", 30, IVORY).move_to(point(-0.48, -2.91))
        path = route_model()
        tag = schematic()
        aging = heading("Healthy aging")
        event = ticket("picnic", AMBER, 2.87, 0.38, w=2.66, h=2.43)
        book = ticket("book", AMBER, 2.87, 0.38, w=2.66, h=2.43)
        skill = ticket("pencil", AMBER, 2.87, 0.38, w=2.66, h=2.43)
        event_label = report_title("Recent events")
        knowledge = report_title("General knowledge")
        skills = report_title("Practiced skills")
        self.add(stage, backdrop, base, circuits, stored, present, tag)
        self.at("those circuits support")
        self.play(FadeOut(circuits), FadeOut(stored), FadeOut(present),
                  ReplacementTransform(backdrop, path), run_time=2.27)
        self.at("in healthy aging", lead=0.57)
        self.play(FadeIn(aging, shift=UP * 0.14), run_time=0.75)
        self.play(FadeIn(event, shift=RIGHT * 0.78), run_time=0.94)
        self.at("recall of new events", lead=0.37)
        self.play(FadeIn(event_label, run_time=0.65),
                  event.animate(run_time=4.42, rate_func=linear).fade(0.45))
        self.at("vocabulary and general", lead=0.10)
        self.play(FadeOut(event, shift=RIGHT * 0.48), FadeOut(event_label), run_time=0.52)
        self.play(FadeIn(book, shift=RIGHT * 1.59), run_time=1.57)
        self.play(FadeIn(knowledge), run_time=0.63)
        self.at("practiced skills also", lead=0.61)
        self.play(FadeOut(book, shift=RIGHT * 0.48), FadeOut(knowledge), run_time=0.52)
        self.play(FadeIn(skill, shift=RIGHT * 1.59), run_time=1.88)
        self.play(FadeIn(skills), run_time=0.65)
        self.finish()


class S10Amnesia(SpokenScene):
    def construct(self):
        stage, route, base, tag = theatre(), route_model(), support(), schematic()
        healthy = heading("Healthy aging")
        skill = ticket("pencil", AMBER, 2.87, 0.38, w=2.66, h=2.43)
        skills = report_title("Practiced skills")
        formation = heading("Anterograde amnesia")
        retrieval = heading("Retrograde amnesia")
        new_label = report_title("Form new memories")
        older_label = report_title("Retrieve older memories")
        event, entry_gate = new_event_route()
        fresh = route_card("picnic", -5.04, 1.11)
        old = route_card("office", LEFT_X, -0.35)
        exit_gate = stop_gate(-2.11, -0.35)
        brain = heading("Medial temporal lobes")
        sheet, path, pencil = motor_practice()
        practice_label = report_title("Motor skill learning")
        event_label = T("New events", 30, AMBER).move_to(point(LEFT_X, -1.13))
        large_event = ticket("picnic", AMBER, 2.19, 0.39, w=2.92, h=2.56)
        report_gate = stop_gate(3.96, 0.39)
        self.add(stage, route, base, tag, healthy, skill, skills)
        self.at("injury can make")
        self.play(FadeOut(healthy), FadeOut(skill), FadeOut(skills), run_time=0.72)
        self.play(FadeIn(fresh, shift=RIGHT * 0.46), run_time=1.35)
        self.at("amnesia impairs forming", lead=1.26)
        self.play(FadeIn(entry_gate), FadeIn(formation), run_time=0.72)
        self.play(fresh.animate.move_to(event), run_time=1.54, rate_func=ease_out_cubic)
        self.at("forming new memories", lead=0.14)
        self.play(FadeIn(new_label, shift=UP * 0.25), run_time=1.25)
        self.at("retrograde amnesia", lead=0.35)
        self.play(swap(formation, retrieval), FadeOut(fresh), FadeOut(entry_gate),
                  FadeOut(new_label), run_time=0.86)
        self.play(FadeIn(old), FadeIn(exit_gate), run_time=0.64)
        self.at("retrieving memories from", lead=0.64)
        self.play(old.animate.move_to(point(-2.75, -0.35)), run_time=2.03, rate_func=ease_out_cubic)
        self.play(FadeIn(older_label, shift=UP * 0.25), run_time=0.96)
        self.at("extensive surgery on", lead=0.60)
        self.play(FadeOut(old), FadeOut(older_label), FadeOut(exit_gate),
                  FadeOut(retrieval), run_time=0.72)
        self.play(FadeIn(brain), FadeIn(entry_gate), run_time=1.06)
        self.at("can severely impair", lead=0.90)
        self.play(FadeIn(event, shift=RIGHT * 0.40), FadeIn(large_event, shift=RIGHT * 0.82),
                  FadeIn(report_gate), run_time=0.88)
        self.play(large_event.animate.shift(RIGHT * 0.19), FadeIn(event_label), run_time=1.27,
                  rate_func=ease_out_cubic)
        self.at("motor skill learning", lead=0.81)
        self.remove(large_event, report_gate)
        self.add(sheet)
        self.play(FadeIn(practice_label), FadeIn(pencil, shift=RIGHT * 0.14), run_time=0.50)
        self.play(draw_practice(path, pencil), run_time=1.82)
        self.finish()


class S11RoutesMotion(NarratedScene):
    def construct(self):
        stage, route, base, tag = theatre(), route_model(), support(), schematic()
        event, gate = new_event_route()
        event_label = T("New events", 30, AMBER).move_to(point(LEFT_X, -1.13))
        practice_label = report_title("Motor skill learning")
        brain = heading("Medial temporal lobes")
        sheet, path, pencil = motor_practice()
        pencil.shift(path.get_end() - path.get_start())
        large_event = ticket("picnic", AMBER, 2.38, 0.39, w=2.92, h=2.56)
        report_gate = stop_gate(3.96, 0.39)
        self.add(stage, route, base, tag, event, gate, event_label, brain, sheet, practice_label, path, pencil)
        self.wait(0.60)
        self.remove(sheet, path, pencil, practice_label)
        self.play(FadeIn(large_event, shift=RIGHT * 0.67), FadeIn(report_gate), run_time=0.78)
        self.play(event.animate.shift(LEFT * 0.50), large_event.animate.shift(LEFT * 0.65), run_time=1.28)
        self.play(event.animate.shift(RIGHT * 0.50), large_event.animate.shift(RIGHT * 0.65),
                  run_time=1.64, rate_func=ease_out_cubic)
        self.remove(large_event, report_gate)
        sheet, trace, pencil = motor_practice()
        self.add(sheet, practice_label)
        self.play(FadeIn(pencil, shift=RIGHT * 0.38), run_time=0.57)
        self.play(draw_practice(trace, pencil), run_time=3.43)
        self.wait(0.60)
        self.remove(sheet, trace, pencil, practice_label, brain)
        self.play(FadeIn(large_event, shift=RIGHT * 0.64), run_time=0.86)
        self.play(FadeOut(gate), FadeOut(event_label), event.animate.move_to(point(LEFT_X, 1.11)),
                  large_event.animate.move_to(point(2.41, 0.56)), run_time=1.77)
        self.play(large_event.animate.move_to(point(1.52, 0.56)), run_time=2.20)


class S12Alzheimers(SpokenScene):
    def construct(self):
        stage, model, base, tag = theatre(), route_model(), support(), schematic()
        title = heading("Alzheimer’s disease")
        old = route_card("picnic", -3.55, 1.11)
        event = ticket("picnic", AMBER, 1.52, 0.56, w=2.92, h=2.56)
        label = report_title("Recent events").shift(UP * 0.19)
        early = cue("Often starts here", RIGHT_X, -1.18, AMBER)
        _, entry_gate = new_event_route()
        report_gate = stop_gate(3.53, 0.56)
        labels = [report_title(name) for name in ("Language", "Reasoning", "Daily function")]
        other_cards = [ticket(kind, AMBER, x, 0.39, w=1.67, h=1.79)
                       for kind, x in zip(("speech", "reasoning", "daily"), (0.95, 2.79, 4.63))]
        later_gates = [stop_gate(x + 0.49, -0.70).rotate(PI / 2)
                       for x in (0.95, 2.79, 4.63)]
        self.add(stage, model, base, tag, old, event)
        self.at("the pattern can change")
        self.play(old.animate.shift(LEFT * 1.10), run_time=2.18)
        self.at("alzheimer's disease progresses", lead=0.39)
        self.play(FadeIn(title, shift=UP * 0.11), FadeIn(entry_gate), run_time=1.18)
        self.play(event.animate.shift(RIGHT * 0.25), run_time=1.53)
        self.at("most often first", lead=0.36)
        self.play(FadeIn(label), FadeIn(early), run_time=1.25)
        self.at("trouble", lead=0.32)
        self.play(old.animate.shift(RIGHT * 0.31), run_time=1.15, rate_func=ease_out_cubic)
        self.at("retrieving memories", lead=0.40)
        self.play(FadeIn(report_gate), event.animate.shift(RIGHT * 0.15), run_time=1.76)
        self.at("later impairment can spread", lead=0.27)
        self.play(FadeOut(report_gate), FadeOut(event), FadeOut(early), FadeOut(label), run_time=0.59)
        self.play(FadeIn(other_cards[0], shift=UP * 0.52), run_time=0.84)
        self.at("language reasoning", lead=0.15)
        self.play(FadeIn(labels[0]), FadeIn(later_gates[0]), run_time=0.38)
        self.at("reasoning", lead=0.62)
        self.play(swap(labels[0], labels[1]), FadeIn(other_cards[1], shift=UP * 0.52),
                  FadeIn(later_gates[1]), run_time=0.88)
        self.at("daily function", lead=0.29)
        self.play(swap(labels[1], labels[2]), FadeIn(other_cards[2], shift=UP * 0.52),
                  FadeIn(later_gates[2]), run_time=1.22)
        self.finish()


class S13Korsakoff(SpokenScene):
    def construct(self):
        stage, model, base, tag = theatre(), route_model(), support(), schematic()
        title = heading("Korsakoff’s syndrome")
        vitamin = cue("Thiamine (vitamin B1)", RIGHT_X, 0.61)
        shortage = cue("Severe thiamine deficiency", RIGHT_X, 0.61, VIOLET)
        circuits = T("Deep memory circuits", 30, IVORY).move_to(point(-0.02, -2.91))
        impaired = support(active=False)
        new, gate_in = new_event_route()
        old = route_card("office", LEFT_X, -0.35)
        gate_out = stop_gate(-2.11, -0.35)
        memo = ticket("office", AMBER, 1.34, 0.39, w=2.33, h=2.33)
        skill = ticket("pencil", AMBER, 4.26, 0.39, w=2.33, h=2.33)
        spared = report_title("May be spared")
        self.add(stage, model, base, tag)
        self.at("thiamine is vitamin")
        self.play(FadeIn(vitamin, shift=RIGHT * 0.86), run_time=1.56)
        self.at("in korsakov syndrome", lead=0.54)
        self.play(FadeIn(title, shift=UP * 0.12), run_time=1.06)
        self.at("severe thiamine deficiency", lead=1.26)
        self.play(swap(vitamin, shortage), ReplacementTransform(base, impaired),
                  FadeIn(circuits), run_time=0.85)
        self.at("injures deep memory", lead=0.12)
        self.play(shortage.animate.move_to(point(RIGHT_X, -1.06)), run_time=1.52)
        self.at("both forming new memories", lead=0.49)
        self.play(FadeIn(gate_in), FadeIn(new, shift=RIGHT * 0.45), run_time=1.63)
        self.at("retrieving old ones", lead=0.51)
        self.play(FadeIn(old), FadeIn(gate_out), run_time=0.68)
        self.play(old.animate.move_to(point(-2.76, -0.35)), run_time=1.49, rate_func=ease_out_cubic)
        self.at("some distant memories", lead=0.77)
        self.play(FadeOut(shortage), FadeOut(circuits), FadeOut(new), FadeOut(old), run_time=0.48)
        self.play(FadeIn(memo, shift=RIGHT * 0.73), run_time=1.17)
        self.at("simpler skills", lead=0.54)
        self.play(FadeIn(skill, shift=RIGHT * 0.66), run_time=0.97)
        self.play(FadeIn(spared), run_time=0.77)
        self.finish()


class S14Return(SpokenScene):
    def construct(self):
        stage, hospital, base, tag = theatre(), setting("hospital"), support(), schematic()
        office = ticket("office", AMBER, -2.64, 0.42, w=2.27, h=2.23).set_z_index(1)
        date = cue("This morning", RIGHT_X, -1.19, IVORY)
        later = heading("Confabulation")
        picnic = setting("picnic")
        picnic_card, umbrella = picnic_window()
        speech = ticket("speech", CYAN, LEFT_X, -0.44, w=1.60, h=1.33)
        self.add(stage, hospital, base, tag)
        self.at("been hospitalized all week", lead=0.81)
        self.play(FadeIn(office, shift=RIGHT * 0.55), run_time=1.65)
        self.at("might sincerely remember", lead=0.55)
        self.play(office.animate.move_to(point(RIGHT_X, CARD_Y)), run_time=2.59, path_arc=0.15)
        self.at("that morning", lead=0.26)
        self.play(FadeIn(date, shift=RIGHT * 1.19), run_time=1.29)
        self.at("this kind of memory error", lead=0.10)
        self.play(ReplacementTransform(base, support(active=False)), run_time=1.54)
        self.at("called confabulation", lead=0.46)
        self.play(FadeIn(later, shift=UP * 0.18), run_time=1.05)
        self.at("can occur in", lead=0.15)
        self.play(FadeOut(office, shift=RIGHT * 0.43), FadeOut(date), FadeOut(later), run_time=0.94)
        self.play(ReplacementTransform(hospital, picnic), run_time=1.38)
        self.at("a detail may feel real", lead=0.61)
        self.play(FadeIn(picnic_card), FadeIn(umbrella, shift=LEFT * 0.39), run_time=1.16)
        self.at("its source or timing", lead=0.83)
        self.play(FadeIn(speech), FadeOut(picnic_card), run_time=0.55)
        self.play(umbrella.animate.move_to(point(LEFT_X, 0.75)).scale(0.69), run_time=2.23, path_arc=-0.18)
        self.finish()


class S15End(EndCard):
    LINE = "Remembering depends on the clues and circuits that rebuild the past."
