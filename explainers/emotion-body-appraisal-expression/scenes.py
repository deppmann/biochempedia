"""Body, Meaning, and Emotion. All physiological motion is schematic.

To reproduce the draft, stage a three-second silent lead-in on each narrated
WAV after the hook and add three seconds to its duration and word timings.
Render with that staged audio directory and the original script.
"""
from bp_parts import *
from bp_style import EndCard

# House palette: amber arousal, blue appraisal, teal expression, violet feeling,
# slate setting. Skin and clothes are neutral illustration colors.
AMBER = GOLD
VIOLET = "#A888E0"
SLATE = "#596D83"
WALL = "#202B3B"
STEEL = "#36485D"
EDGE = "#7188A0"
INK = "#172333"
SKIN = "#DBC2B1"
SHADE = "#B79688"
COAT = "#8294AC"
COAT_DARK = "#52647D"
BOARD = "#192438"
SCORED_PANEL = "#392C53"
COMPARED_PANELS = "#55446E"
SETUP_BOARD_X = 2.22
PREDICT_BOARD_X = .92
RESULT_BOARD_X = 1.33


def p(x, y):
    return np.array((x, y, 0.0))


def shape(start, *segments, color=SLATE, stroke=0, fill=1, close=True):
    """An illustrated silhouette, specified by endpoints or cubic controls."""
    path = VMobject()
    path.start_new_path(p(*start))
    for segment in segments:
        if len(segment) == 2:
            path.add_line_to(p(*segment))
        else:
            path.add_cubic_bezier_curve_to(*(p(*segment[i:i + 2]) for i in (0, 2, 4)))
    if close:
        path.close_path()
    return path.set_fill(color, fill).set_stroke(color, stroke)


def line(start, end, color=EDGE, width=2):
    return Line(p(*start), p(*end), color=color, stroke_width=width)


def plate(w, h, x, y, fill, edge=None, radius=0.14):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, fill_color=fill, fill_opacity=1,
        stroke_color=edge or fill, stroke_width=2 if edge else 0,
    ).move_to(p(x, y))


def locker_leaf(open_amount=0):
    """Front plane of the same locker, foreshortened about its left hinge."""
    x, y = -5.91, -2.90
    w = 2.62 * (1 - 0.72 * open_amount)
    dy = 0.17 * open_amount

    def face(u, v):
        return x + w * u, y + 5.70 * v + dy * u

    faceplate = shape(face(0, 0), face(1, 0), face(1, 1), face(0, 1), color=SLATE)
    bevel = shape(face(.04, .02), face(.96, .02), face(.96, .98), face(.04, .98), color=STEEL)
    vents = VGroup(*(line(face(.19, v), face(.67, v), EDGE, 2.6) for v in (.13, .16, .19, .81, .84, .87)))
    handle = line(face(.84, .47), face(.84, .56), EDGE, 6)
    return VGroup(faceplate, bevel, vents, handle)


def setting(room=False):
    """Slate hallway with an adjoining waiting room and a shared doorway."""
    matte = plate(13.38, 7.08, 0, 0, WALL, radius=.21)
    floor = shape((-6.66, -3.50), (6.66, -3.50), (6.66, -2.81), (-6.66, -2.81), color="#2B394D")
    rail = line((-6.61, -2.79), (6.61, -2.79), "#3D5067", 3)
    jamb = shape((-6.04, -3.06), (-3.14, -3.06), (-3.14, 3.01), (-6.04, 3.01), color=SLATE)
    recess = shape((-5.97, -2.98), (-3.21, -2.98), (-3.21, 2.92), (-5.97, 2.92), color=INK)
    doorway = VGroup(jamb, recess)
    if room:
        wall = plate(2.62, 5.70, -4.60, -.05, "#34455A", radius=.07)
        seat = plate(1.43, .20, -5.20, -2.02, STEEL, EDGE, .08)
        return VGroup(matte, floor, rail, doorway, wall, seat)
    neighbor = plate(.58, 5.7, -6.33, -.05, STEEL, EDGE, .055)
    vents = VGroup(*(line((-6.50, y), (-6.17, y), EDGE, 2) for y in (1.65, 1.83, 2.01)))
    return VGroup(matte, floor, rail, doorway, neighbor, vents)


def head(pose="stiff", skin=SKIN, shade=SHADE, hair=INK):
    """One profile redrawn for startle, turn and recognition."""
    turning = pose == "turn"
    smiling = pose in ("smile", "laugh")
    outline = shape(
        (-.67, 1.12), (-1.03, 1.37, -1.16, 2.03, -1.09, 2.37),
        (-.98, 2.94, -.42, 3.25, .12, 3.14),
        (.70, 3.10, .96, 2.74, .95, 2.30),
        (1.19 if not turning else 1.07, 1.86), (.98, 1.74),
        (.98, 1.66, .98, 1.57, .97, 1.49),
        (.91, 1.25, .75, 1.13, .48, 1.11),
        (.41, .79), (-.58, .75), (-.67, 1.12), color=skin,
    )
    hairline = shape(
        (-.71, 1.29), (-1.19, 1.61, -1.28, 2.27, -1.05, 2.72),
        (-.89, 3.19, -.31, 3.40, .14, 3.27),
        (.51, 3.25, .86, 3.02, .98, 2.68),
        (.64, 2.64, .27, 2.54, -.04, 2.80),
        (-.03, 2.57, -.30, 2.37, -.59, 2.31),
        (-.59, 2.02), (-.79, 1.81), (-.71, 1.29), color=hair,
    )
    ear = Ellipse(width=.31, height=.44, fill_color=shade, fill_opacity=1, stroke_width=0).move_to(p(-.53, 1.96))
    eye = Ellipse(width=.35, height=.20 if pose == "stiff" else .13,
                  fill_color=WHITE, fill_opacity=1, stroke_width=0).move_to(p(.67, 2.17))
    pupil = Dot(p(.74 if not turning else .62, 2.17), radius=.062, color=INK)
    brow = shape((.42, 2.43), (.57, 2.48, .75, 2.49, .87, 2.41),
                 color=hair, fill=0, stroke=4, close=False)
    if smiling:
        mouth = shape((.46, 1.63), (.61, 1.49, .80, 1.50, .93, 1.67),
                      (.84, 1.33 if pose == "laugh" else 1.42, .60, 1.34, .46, 1.63), color=INK)
    else:
        mouth = shape((.62, 1.53), (.69, 1.56, .81, 1.56, .90, 1.53),
                      (.79, 1.51, .72, 1.51, .62, 1.53), color=INK)
    g = VGroup(outline, hairline, ear, eye, pupil, brow, mouth)
    g.mouth = mouth
    return g


def torso(color=COAT):
    body = shape(
        (-.58, .93), (-.70, .62), (-1.14, .51),
        (-1.78, .38, -2.04, -.09, -2.02, -.99),
        (-1.90, -3.20), (1.79, -3.20), (1.95, -.96),
        (2.02, -.22, 1.65, .26, 1.12, .49), (.49, .69), (.43, .93),
        (.23, .61, -.22, .61, -.58, .93), color=color,
    )
    side = shape((-1.91, -3.18), (-2.00, -.79),
                 (-2.00, -.08, -1.81, .25, -1.46, .35), (-1.34, -3.18), color=COAT_DARK)
    neck = shape((-.70, .64), (-.41, .32, .22, .18, .73, .59), (.48, .70),
                 (.29, .48, -.31, .50, -.58, .84), color=COAT_DARK)
    seam = shape((1.39, -3.12), (1.30, -2.06, 1.49, -1.16, 1.58, -.84),
                 color=COAT_DARK, stroke=2.5, fill=0, close=False)
    return VGroup(body, side, neck, seam)


def student(pose="stiff", x=-.58, y=0, scale=1, seated=False, role="student"):
    actors = {
        "student": (COAT, SKIN, SHADE, INK),
        "helper": ("#63728E", "#D5AE96", "#A98173", "#564451"),
        "teammate": ("#647E95", "#B49180", "#906D61", "#2B2737"),
    }
    coat, skin, shade, hair = actors[role]
    body = torso(coat)
    face = head(pose, skin, shade, hair)
    g = VGroup(body, face)
    if seated:
        body.stretch(.59, 1, about_point=p(0, .78))
        g.stretch(.68, 0, about_point=p(0, .78))
        thigh = shape((-.95, -1.03), (-.22, -.97, .64, -.71, 1.41, -.96),
                      (1.85, -1.12, 1.87, -1.35, 1.62, -1.72), (1.20, -2.56),
                      (.53, -2.56), (.86, -1.65), (-.92, -1.65), color=COAT_DARK)
        g.add_to_back(thigh)
    g.scale(scale, about_point=ORIGIN).shift(p(x, y))
    g.body, g.head = body, face
    return g


def hallway(open_amount=0, pose="stiff"):
    scenery, door, person = setting(), locker_leaf(open_amount), student(pose)
    return scenery, door, person


def heart_icon(at=(-.66, -1.26), size=1):
    h = shape(
        (0, -.56), (-.17, -.40, -.69, -.04, -.69, .29),
        (-.69, .60, -.32, .74, 0, .43), (.32, .74, .69, .60, .69, .29),
        (.69, -.04, .17, -.40, 0, -.56), color=AMBER,
    ).scale(size).move_to(p(*at))
    shine = shape((-.47, .33), (-.42, .50, -.25, .53, -.16, .43),
                  color="#F4D184", stroke=2.8, fill=0, close=False)
    shine.scale(size, about_point=ORIGIN).shift(h.get_center())
    return VGroup(h, shine).set_z_index(4)


def arousal(person=None, heart=None, cycles=3):
    """An actual breath or schematic heartbeat for the duration of the narrated beat."""
    moves = []
    if person is not None:
        chest = person.body
        chest_base = chest.copy()
        anchor = chest.get_bottom().copy()

        def breathe(mob, alpha):
            breath = np.sin(PI * (alpha * max(1, cycles // 2))) ** 2
            mob.become(chest_base).stretch(1 + .10 * breath, 1, about_point=anchor)
            mob.stretch(1 + .07 * breath, 0, about_point=anchor)

        moves.append(UpdateFromAlphaFunc(chest, breathe, rate_func=linear))
    if heart is not None:
        heart_base = heart.copy()

        def beat_heart(mob, alpha):
            beat = np.sin(PI * alpha * cycles) ** 4
            mob.become(heart_base).scale(1 + .29 * beat)

        moves.append(UpdateFromAlphaFunc(heart, beat_heart, rate_func=linear))
    return AnimationGroup(*moves)


def bang_marks():
    return VGroup(
        shape((-3.12, 2.48), (-2.82, 2.75), (-2.84, 2.99), (-2.54, 3.17),
              color=EDGE, stroke=4, fill=0, close=False),
        line((-3.03, 1.95), (-2.58, 2.06), EDGE, 3.5),
        line((-3.05, 1.53), (-2.68, 1.37), EDGE, 3),
    )


def slam(scene, door, duration=.60):
    marks = bang_marks()
    scene.play(Transform(door, locker_leaf()), run_time=duration, rate_func=rush_into)
    scene.play(Create(marks), run_time=.22)
    scene.play(FadeOut(marks), run_time=.40)


def expression_trace():
    face = shape((.15, 2.49), (.46, 2.43, .53, 2.23, .56, 2.09),
                 (.83, 1.81), (.63, 1.67), (.62, 1.30, .47, 1.11, .26, 1.04),
                 color=TEAL, fill=0, stroke=4, close=False)
    shoulder = shape((-.99, .67), (-1.54, .67, -2.21, .47, -2.42, -.23),
                     color=TEAL, fill=0, stroke=5, close=False)
    return VGroup(face, shoulder).set_z_index(5)


def clue_window(kind="door", x=4.38, y=1.51, scale=1):
    frame = plate(3.76, 2.70, x, y, BOARD, BLUE)
    if kind == "door":
        image = locker_leaf().scale(.29).move_to(p(x, y + .26))
    else:
        image = head("smile", skin="#B49180", shade="#906D61", hair="#2B2737")
        image.scale(.6).move_to(p(x, y + .20))
    group = VGroup(frame, image)
    group.scale(scale, about_point=p(x, y)).set_z_index(6)
    group.image = image
    return group


def clue_label(text="Possible danger"):
    return T(text, 28, BLUE, weight=SEMIBOLD).move_to(p(4.38, .50)).set_z_index(7)


def brain_window():
    """Side-on schematic brain. The forehead is on the right."""
    x, y = 4.38, 1.46
    frame = plate(3.88, 3.04, x, y, BOARD, BLUE)
    brain = shape(
        (-1.25, -.17), (-1.45, .12, -1.31, .46, -1.07, .53),
        (-1.12, .82, -.80, .98, -.55, .87),
        (-.37, 1.15, -.02, 1.16, .24, 1.02),
        (.57, 1.13, .92, .96, .99, .75),
        (1.28, .69, 1.38, .35, 1.25, .14),
        (1.34, -.08, 1.08, -.33, .84, -.32),
        (.49, -.47, .02, -.30, -.35, -.41),
        (-.78, -.53, -1.13, -.41, -1.25, -.17), color="#506B86",
    )
    folds = VGroup(
        shape((-.96, .49), (-.75, .40, -.60, .66, -.60, .78),
              color=BLUE, stroke=2, fill=0, close=False),
        shape((-.38, .22), (-.32, .47, .21, .22, .33, .65),
              color=BLUE, stroke=2, fill=0, close=False),
        shape((.76, .13), (.63, .29, .73, .47, .99, .45),
              color=BLUE, stroke=2, fill=0, close=False),
    )
    figure = VGroup(brain, folds).shift(p(x, y + .12))
    return VGroup(frame, figure).set_z_index(6)


def brain_point(front=False):
    return Dot(p(5.39, 1.99) if front else p(4.09, 1.31), radius=.12, color=BLUE).set_z_index(8)


def nerve_picture():
    """Autonomic paths contained in the torso, with no origin assigned to a brain point."""
    lung = shape(
        (-.86, -.48), (-1.25, -.46, -1.56, -1.13, -1.50, -1.77),
        (-1.47, -2.14, -1.17, -2.18, -.87, -2.07),
        (-.53, -1.97, -.48, -1.73, -.50, -1.41), (-.50, -.88),
        (-.54, -.64, -.57, -.43, -.86, -.48), color="#B29970",
    )
    right = lung.copy().flip(UP, about_point=p(-.58, 0))
    organs = VGroup(lung, right).set_opacity(.50)
    nerves = VGroup(
        shape((-.62, -.18), (-.61, -.60, -1.22, -.66, -1.21, -1.47),
              color=AMBER, stroke=5, fill=0, close=False),
        shape((-.62, -.18), (-.54, -.56, .04, -.72, .05, -1.49),
              color=AMBER, stroke=5, fill=0, close=False),
        shape((-.62, -.34), (-.61, -.48, -.50, -.69, -.58, -.98),
              color=AMBER, stroke=5, fill=0, close=False),
    ).set_z_index(3)
    return organs, nerves


def right_label(text, color, y=-.54):
    return fit_text(text, max_w=4.35, size=32, min_size=28, color=color,
                    weight=SEMIBOLD, max_lines=2).move_to(p(4.25, y)).set_z_index(7)


def theory_name(text):
    return T(text, 30, TEXT, weight=SEMIBOLD).move_to(p(-4.79, 3.36))


def schematic():
    return scope_tag(size=28, color=TEXT)


def fear():
    return boxed_label("Fear", VIOLET, size=36, min_size=28, pad=.22,
                       fill_opacity=.20).move_to(p(4.20, -1.93)).set_z_index(8)


def route(*points, color=BLUE):
    """Diagram arrow with an optional elbow and a clear gap to the label."""
    if len(points) == 2:
        return Arrow(p(*points[0]), p(*points[1]), buff=0, color=color, stroke_width=4,
                     max_tip_length_to_length_ratio=.15).set_z_index(5)
    return VGroup(
        *(line(a, b, color, 3.7) for a, b in zip(points[:-2], points[1:-1])),
        route(*points[-2:], color=color),
    ).set_z_index(5)


class S00Hook(SpokenScene):
    def construct(self):
        bg, door, person = hallway(.86, "turn")
        self.add(bg, door, person)
        self.at("what turns")
        slam(self, door, 1.35)
        self.at("locker door bangs")
        # The shoulder reaction is held until its own narration cue.
        self.play(Indicate(door[3], scale_factor=1.12, color=EDGE), run_time=.62)
        self.at("shoulders jump")
        self.play(person.animate.shift(UP * .20), rate_func=there_and_back, run_time=.65)
        self.at("breath quickens")
        self.play(arousal(person, cycles=2), run_time=.72)
        self.at("face freezes")
        self.play(Transform(person.head, student().head), run_time=.42)
        self.play(arousal(person, cycles=4), run_time=1.63)
        heart = heart_icon()
        self.at("heart pounding", lead=.55)
        self.play(GrowFromCenter(heart), run_time=.38)
        self.play(arousal(person, heart, cycles=5), run_time=3.35)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Emotion: Body, Appraisal and Expression"
    TITLE = "Body, Meaning, and Emotion"

    def construct(self):
        bg, door, person = hallway()
        heart = heart_icon()
        banner = plate(4.36, 1.80, 4.35, .68, INK, SLATE)
        title = fit_text(self.TITLE, max_w=3.95, size=43, min_size=36, font=TITLE_FONT)
        title.move_to(banner)
        card = VGroup(banner, title).set_z_index(9)
        self.add(bg, door, person, heart)
        self.play(FadeIn(card), Transform(person.head, student("turn").head), run_time=.50)
        self.play(arousal(person, heart, cycles=2), run_time=1.03)
        self.play(FadeOut(card), run_time=.40)


class S02Parts(SpokenScene):
    def construct(self):
        bg, door, person = hallway(pose="turn")
        heart, clue = heart_icon(), clue_window()
        body_label = right_label("Bodily arousal", AMBER, -2.22)
        appraisal = clue_label("Cognitive appraisal")
        trace = expression_trace()
        expression = right_label("Expression", TEAL, -.80)
        self.add(bg, door, person, heart)
        self.at("that pounding heart", lead=2.7)
        self.play(arousal(person, heart, cycles=7), run_time=4.48)
        self.at("bodily arousal")
        self.play(FadeIn(body_label), arousal(person, heart, cycles=2), run_time=1.10)
        self.at("judging what the bang", lead=.90)
        self.play(FadeIn(clue, shift=LEFT * .88), run_time=1.06)
        self.at("cognitive appraisal")
        self.play(FadeIn(appraisal), clue.image.animate.scale(1.10), run_time=1.06)
        self.at("frozen face", lead=.40)
        self.play(Create(trace), run_time=1.06)
        self.at("part of expression")
        self.play(FadeIn(expression), run_time=.53)
        self.at("along with posture")
        self.play(FadeOut(trace[0]), person.body.animate.stretch(1.095, 1, about_point=person.body.get_bottom()),
                  trace[1].animate.shift(UP * .24), run_time=.80)
        self.at("tone of voice")
        self.play(FadeOut(trace[1]), Transform(person.body, student("turn").body),
                  FadeOut(expression), run_time=.95)
        self.finish()


class S03BodyAlarm(SpokenScene):
    def construct(self):
        bg, door, person = hallway(pose="turn")
        heart, brain, point = heart_icon(), brain_window(), brain_point()
        label = T("Amygdala", 30, BLUE, weight=SEMIBOLD).move_to(p(4.38, .34)).set_z_index(9)
        clue = clue_window(x=4.38, y=-1.38, scale=.83)
        organs, nerves = nerve_picture()
        scope = schematic()
        autonomic = right_label("Autonomic nervous\nsystem", AMBER)
        sympathetic = right_label("Sympathetic branch", AMBER)
        self.add(bg, door, person, heart)
        self.at("the amygdala", lead=2.85)
        self.play(person.animate.scale(1.07).shift(DOWN * .09), run_time=.95)
        self.play(FadeIn(brain, shift=LEFT * .12), run_time=.77)
        self.play(GrowFromCenter(point), run_time=.43)
        self.at("the amygdala")
        self.play(FadeIn(label), run_time=.55)
        self.at("flags possible threats")
        self.play(FadeIn(clue), run_time=.68)
        self.at("reacts to the bang")
        glow = Circle(radius=.45, color=BLUE, stroke_width=5).move_to(point).set_z_index(9)
        self.play(Create(glow), run_time=.24)
        self.play(FadeOut(glow), run_time=.28)
        self.play(FadeOut(clue), run_time=.42)
        self.at("nerves that regulate organs", lead=.48)
        self.play(FadeOut(brain), FadeOut(label), FadeOut(point), run_time=.47)
        self.play(FadeIn(organs), Create(nerves), FadeIn(scope), run_time=2.05)
        self.at("autonomic nervous system")
        self.play(FadeIn(autonomic), arousal(person, heart, cycles=2), run_time=1.30)
        self.at("sympathetic branch")
        self.play(swap(autonomic, sympathetic, .70))
        self.at("speeds your heart", lead=.15)
        self.play(arousal(person, heart, cycles=6), run_time=2.55)
        self.finish()


class S04ContextAndCalm(SpokenScene):
    def construct(self):
        bg, door, person = hallway(pose="turn")
        person.scale(1.07).shift(DOWN * .09)
        heart = heart_icon()
        organs, nerves = nerve_picture()
        scope = schematic()
        sympathetic = right_label("Sympathetic branch", AMBER)
        para = right_label("Parasympathetic branch", AMBER, -.95)
        brain, point = brain_window(), brain_point(front=True)
        prefrontal = T("Prefrontal cortex", 30, BLUE, weight=SEMIBOLD).move_to(p(4.38, .34)).set_z_index(9)
        clue = clue_window(x=4.38, y=-1.55, scale=.83)
        self.add(bg, door, person, organs, nerves, heart, scope, sympathetic)
        self.at("those body changes", lead=2.7)
        self.play(arousal(person, heart, cycles=7), run_time=4.65)
        self.at("wider response")
        self.play(FadeOut(sympathetic), FadeOut(nerves), FadeOut(organs), FadeOut(scope), run_time=.54)
        self.play(FadeIn(clue), run_time=.72)
        self.play(FadeIn(brain, shift=LEFT * .12), run_time=.54)
        self.play(GrowFromCenter(point), run_time=.38)
        self.at("prefrontal cortex", lead=.06)
        self.play(FadeIn(prefrontal), run_time=.66)
        self.at("weighs clues", lead=.55)
        self.play(clue.image.animate.scale(1.17).set_color_by_gradient(SLATE, EDGE), run_time=1.30)
        self.at("helps regulate")
        self.play(FadeOut(clue), FadeOut(brain), FadeOut(point), FadeOut(prefrontal), run_time=.70)
        self.play(FadeIn(organs), Create(nerves), FadeIn(scope), run_time=1.58)
        self.at("parasympathetic branch")
        self.play(FadeIn(para), run_time=.63)
        self.play(arousal(person, heart, cycles=3), run_time=2.20)
        self.at("slows the heart", lead=.09)
        self.play(arousal(person, heart, cycles=2), run_time=3.30)
        self.finish()


class S05BodyThenFeeling(SpokenScene):
    def construct(self):
        bg, door, person = hallway(pose="turn")
        person.scale(1.07).shift(DOWN * .09)
        heart, emotion = heart_icon(), fear()
        organs, nerves = nerve_picture()
        scope = schematic()
        para = right_label("Parasympathetic branch", AMBER, -.95)
        james, cannon = theory_name("James–Lange"), theory_name("Cannon–Bard")
        sense = boxed_label("Sense body changes", AMBER, size=28).move_to(p(4.20, 1.16)).set_z_index(8)
        sense_arrow = route((.15, -1.16), (2.41, -.11), (3.31, .69), color=AMBER)
        sense_fear = route((4.20, .69), (4.20, -1.42), color=VIOLET)
        head_heart = route((-1.48, 1.68), (-2.02, .91), (-2.02, -1.18), (-1.45, -1.21), color=AMBER)
        head_fear = route((.66, 1.81), (2.84, 1.30), (3.84, -1.42), color=VIOLET)
        self.add(bg, door, person, organs, nerves, heart, para, scope)
        self.at("but when does", lead=2.85)
        self.play(FadeOut(organs), FadeOut(nerves), FadeOut(heart), FadeOut(para), run_time=.61)
        self.play(Transform(person, student("turn")), Transform(door, locker_leaf(.76)), run_time=1.16)
        self.at("that scare become")
        slam(self, door, .64)
        self.at("lange theory", lead=.60)
        self.play(FadeIn(james), run_time=.55)
        self.at("heart pounds", lead=.50)
        self.play(GrowFromCenter(heart), run_time=.35)
        self.play(arousal(person, heart, cycles=2), run_time=.90)
        self.at("sense that change", lead=.22)
        self.play(Create(sense_arrow), run_time=.69)
        self.play(FadeIn(sense), run_time=.48)
        self.at("perception produces fear")
        self.play(Create(sense_fear), run_time=.72)
        self.play(FadeIn(emotion), run_time=.43)
        self.at("cannon bard theory", lead=1.0)
        self.play(FadeOut(heart), FadeOut(sense_arrow), FadeOut(sense), FadeOut(sense_fear),
                  FadeOut(emotion), Transform(door, locker_leaf(.76)), run_time=.60)
        self.play(swap(james, cannon, .62))
        slam(self, door, .48)
        self.at("two independent responses")
        self.play(Create(head_heart), Create(head_fear), run_time=1.62)
        self.at("arrive together", lead=.45)
        self.play(FadeIn(heart), FadeIn(emotion), run_time=.31)
        self.play(arousal(person, heart, cycles=3), run_time=1.38)
        self.finish()


class S06TwoFactor(SpokenScene):
    def construct(self):
        bg, door, person = hallway(pose="turn")
        heart, emotion, clue = heart_icon(), fear(), clue_window()
        danger = clue_label()
        cannon, two = theory_name("Cannon–Bard"), theory_name("Two-factor theory")
        head_heart = route((-1.48, 1.68), (-2.02, .91), (-2.02, -1.18), (-1.45, -1.21), color=AMBER)
        head_fear = route((.66, 1.81), (2.84, 1.30), (3.84, -1.42), color=VIOLET)
        heart_fear = route((.17, -1.29), (1.69, -1.29), (3.28, -1.87), color=AMBER)
        clue_fear = route((4.38, .06), (4.38, -1.42))
        self.add(bg, door, person, schematic(), cannon, heart, emotion, head_heart, head_fear)
        self.play(FadeOut(head_heart), FadeOut(head_fear), FadeOut(heart), FadeOut(emotion),
                  FadeOut(cannon), Transform(door, locker_leaf(.83)), run_time=1.12)
        self.play(FadeIn(two), run_time=.66)
        self.at("two factor theory", lead=.70)
        slam(self, door, .57)
        self.at("pounding heart", lead=.74)
        self.play(GrowFromCenter(heart), run_time=.45)
        self.play(arousal(person, heart, cycles=5), run_time=2.55)
        self.at("requires both")
        self.play(Create(heart_fear), arousal(person, heart, cycles=2), run_time=1.30)
        self.at("a label that explains", lead=.55)
        self.play(FadeIn(clue, shift=LEFT * .16), run_time=.88)
        self.play(arousal(person, heart, cycles=4), run_time=2.02)
        self.at("sign of danger", lead=.28)
        self.play(FadeIn(danger), run_time=.44)
        self.play(Create(clue_fear), run_time=.67)
        self.play(FadeIn(emotion), run_time=.40)
        self.finish()


class S07AppraisalFirst(SpokenScene):
    def construct(self):
        bg, door, person = hallway(pose="turn")
        heart, emotion, clue = heart_icon(), fear(), clue_window()
        danger, trace = clue_label(), expression_trace()
        two, model = theory_name("Two-factor theory"), theory_name("Appraisal models")
        old_heart = route((.17, -1.29), (1.69, -1.29), (3.28, -1.87), color=AMBER)
        down = route((4.38, .06), (4.38, -1.42))
        to_heart = route((3.05, .12), (1.82, -.58), (.15, -1.17))
        self.add(bg, door, person, schematic(), two, heart, emotion, clue, danger, old_heart, down)
        self.play(FadeOut(old_heart), FadeOut(down), FadeOut(heart), FadeOut(emotion), FadeOut(danger),
                  FadeOut(clue), FadeOut(two), Transform(door, locker_leaf(.78)), run_time=1.07)
        self.play(FadeIn(model), run_time=.67)
        self.at("appraisal models", lead=.86)
        slam(self, door, .53)
        self.at("what the bang means", lead=.58)
        self.play(FadeIn(clue, shift=LEFT * .13), run_time=1.06)
        self.at("as a threat", lead=.56)
        self.play(FadeIn(danger), run_time=.62)
        self.at("shape both")
        self.play(Create(to_heart), Create(down), run_time=.95)
        self.play(FadeIn(heart), FadeIn(emotion), run_time=.39)
        self.play(arousal(person, heart, cycles=3), run_time=1.75)
        self.at("emotions link", lead=.38)
        self.play(FadeOut(to_heart), FadeOut(down), FadeOut(model), run_time=.57)
        self.play(arousal(person, heart, cycles=2), run_time=1.39)
        self.at("appraisal and expression")
        self.play(Create(trace), person.body.animate.stretch(1.095, 1, about_point=person.body.get_bottom()),
                  run_time=1.12)
        self.at("theories disagree")
        self.play(FadeOut(trace), FadeOut(emotion), Transform(person.body, student("turn").body),
                  run_time=1.17)
        self.finish()


def experiment_panels():
    panels = TwoPanel("Epinephrine", "Saline placebo", colors=(AMBER, TEXT),
                      top=1.32, bottom=-1.50, gap=.32, width=7.24, size=30)
    VGroup(panels.left_head, panels.right_head).shift(UP * .12)
    for frame in (panels.left_frame, panels.right_frame):
        frame.set_stroke("#64778E", 2).set_fill("#2A3952", opacity=.55)
    return panels


def clipboard(x=SETUP_BOARD_X):
    """Build the experiment at the same size, for the setup, prediction and reveal."""
    back = plate(7.98, 5.22, 0, .02, STEEL)
    sheet = plate(7.74, 5.01, 0, .02, BOARD)
    clasp = plate(1.47, .28, 0, 2.59, SLATE, radius=.12)
    base = VGroup(back, sheet, clasp)
    panels = experiment_panels()
    heading = T("Schachter & Singer", 35, TEXT, weight=SEMIBOLD).move_to(p(0, 1.96))
    detail = VGroup(T("No side effects", 28, AMBER), T("expected", 28, AMBER))
    detail.arrange(DOWN, buff=.12).next_to(panels.left_head, DOWN, buff=.12)
    left = plate(2.55, .90, -1.89, -.76, "#24344C", radius=.11)
    right = plate(2.55, .90, 1.89, -.76, "#24344C", radius=.11)
    fields = VGroup(left, right)
    contents = VGroup(base, panels, heading, detail, fields).shift(p(x, 0)).set_z_index(10)
    contents.base, contents.panels, contents.heading = base, panels, heading
    contents.detail, contents.fields = detail, fields
    return contents


def prompt(x=PREDICT_BOARD_X):
    return question_card("Which scores higher?", y=1.96, color=BLUE, size=37).move_to(p(x, 1.96)).set_z_index(11)


def score_title(x=RESULT_BOARD_X):
    return T("Happiness − irritation", 35, TEXT, weight=SEMIBOLD).move_to(p(x, 1.96)).set_z_index(11)


def score_label(value, field):
    return M(value, 46, VIOLET).move_to(field).set_z_index(12)


def result_bracket(x=RESULT_BOARD_X):
    return shape((x - 2.70, -1.63), (x - 2.70, -1.79), (x + 2.70, -1.79),
                 (x + 2.70, -1.63), color=VIOLET, stroke=3.2, fill=0, close=False).set_z_index(11)


def result_label(x=RESULT_BOARD_X):
    return T("No reliable difference", 29, VIOLET, weight=SEMIBOLD).move_to(p(x, -2.14)).set_z_index(11)


def waiting_student():
    return student("turn", x=-5.49, y=-1.02, scale=.55, seated=True).set_z_index(2)


def place_helper(mob):
    """Place the helper and gesture trace clear of the clipboard's leftmost edge."""
    return mob.scale(.75, about_point=p(-2.68, -.86)).shift(p(-1.58, .38))


def helper(raised=False):
    """The helper raises a bent arm toward the participant and leans into the gesture."""
    person = student("smile", x=-2.68, y=-.86, scale=.68, role="helper")
    person.head.flip(UP, about_point=p(-2.68, 0))
    shoulder = (-3.20, -.58)
    elbow, hand = ((-3.81, .03), (-3.68, .88)) if raised else ((-3.45, -1.10), (-3.33, -1.54))
    sleeve = line(shoulder, elbow, "#63728E", 22)
    forearm = line(elbow, hand, "#D5AE96", 13)
    palm = Ellipse(width=.24, height=.33, color="#D5AE96", fill_opacity=1, stroke_width=0).move_to(p(*hand))
    arm = VGroup(sleeve, forearm, palm)
    person.add(arm)
    if raised:
        person.head.rotate(.12, about_point=person.head.get_bottom()).shift(UP * .11 + LEFT * .12)
        person.body.stretch(1.07, 1, about_point=person.body.get_bottom())
    return place_helper(person).set_z_index(1)


def gesture_trace():
    arc = shape((-3.84, .45), (-3.91, .73, -3.87, 1.00, -3.72, 1.14),
                color=TEAL, stroke=5, fill=0, close=False)
    return place_helper(arc).set_z_index(4)


def comparison():
    """Exact end frame of the question, held through the silent clip."""
    room, seated, actor = setting(room=True), waiting_student(), helper()
    board = clipboard(PREDICT_BOARD_X)
    board.remove(board.heading)
    return room, seated, actor, board, prompt()


class S08TestSetup(SpokenScene):
    def construct(self):
        bg, door, person = hallway(pose="turn")
        heart, clue, danger = heart_icon(), clue_window(), clue_label()
        scope = schematic()
        self.add(bg, door, person, heart, clue, danger, scope)
        room, seated = setting(room=True), waiting_student()
        board = clipboard()
        left, right = board.panels.left_head, board.panels.right_head
        left_frame, right_frame = board.panels.left_frame, board.panels.right_frame
        shot_heart = heart_icon((.33, -.67), .61).set_z_index(12)
        self.at("could a room", lead=2.84)
        self.play(FadeOut(clue), FadeOut(danger), FadeOut(scope), FadeOut(heart),
                  Transform(door, locker_leaf(.91)), run_time=.95)
        self.play(FadeOut(door, shift=LEFT * .22), FadeOut(bg), FadeIn(room),
                  FadeOut(person, shift=LEFT * .6), FadeIn(seated, shift=RIGHT * .4), run_time=1.25)
        self.at("interpret arousal", lead=-.62)
        self.play(FadeIn(board.base, shift=RIGHT * .45), run_time=1.13)
        self.at("and singer tested", lead=.88)
        self.play(FadeIn(board.heading), run_time=.53)
        self.at("college men")
        self.play(seated.head.animate.rotate(.13, about_point=seated.head.get_bottom()),
                  rate_func=there_and_back, run_time=1.04)
        self.at("got epinephrine", lead=.64)
        self.play(Create(left_frame), run_time=.72)
        self.play(FadeIn(left), run_time=.48)
        self.at("speed the heart", lead=.57)
        self.play(GrowFromCenter(shot_heart), run_time=.43)
        self.play(arousal(heart=shot_heart, cycles=4), run_time=1.42)
        self.at("others got", lead=.41)
        self.play(FadeOut(shot_heart), Create(right_frame), run_time=.65)
        self.play(FadeIn(right), run_time=.63)
        self.finish()


class S09Predict(SpokenScene):
    def construct(self):
        room, seated = setting(room=True), waiting_student()
        actor, raised, trace = helper(), helper(raised=True), gesture_trace()
        entrance = RIGHT * 1.02
        actor.shift(-entrance)
        board = clipboard()
        self.add(room, seated, board.base, board.panels, board.heading)
        self.at("a helper", lead=2.82)
        self.play(FadeIn(actor, shift=RIGHT * .3), run_time=.43)
        self.play(actor.animate.shift(entrance), run_time=1.63)
        self.at("acts playful", lead=.86)
        self.play(Transform(actor, raised), Create(trace), run_time=1.03)
        self.play(FadeOut(trace), Transform(actor, helper()), run_time=1.10)
        self.at("students getting epinephrine", lead=.43)
        self.play(board.panels.left_frame.animate.set_fill("#57637C", opacity=.64), run_time=.85)
        self.at("to expect no", lead=.91)
        self.play(FadeIn(board.detail), run_time=1.02)
        self.at("if the hormone", lead=.63)
        self.play(FadeIn(board.fields, shift=UP * .22),
                  board.panels.left_frame.animate.set_fill("#2A3952", opacity=.55), run_time=1.05)
        self.at("how should their scores", lead=.58)
        self.play(FadeOut(board.heading), run_time=.31)
        question = prompt(SETUP_BOARD_X)
        self.play(FadeIn(question), run_time=.48)
        shown = VGroup(board.base, board.panels, board.detail, board.fields, question)
        self.play(shown.animate.shift(RIGHT * (PREDICT_BOARD_X - SETUP_BOARD_X)),
                  run_time=self.narration_s - self.elapsed() + .32,
                  rate_func=linear)
        self.finish()


class S10PredictPause(NarratedScene):
    """The script specifies a still 4.5-second prediction hold."""
    def construct(self):
        self.add(*comparison())
        self.wait(4.5)


class S11PlaceboResult(SpokenScene):
    def construct(self):
        room, seated, actor, board, question = comparison()
        self.add(room, seated, actor, board, question)
        self.at("the score subtracts", lead=3.0)
        self.play(board.animate.shift(RIGHT * (RESULT_BOARD_X - PREDICT_BOARD_X)), FadeOut(question), run_time=.62)
        left, right = board.fields
        left_panel, right_panel = board.panels.left_frame, board.panels.right_frame
        title = score_title()
        self.at("score subtracts irritation", lead=1.55)
        self.play(Write(title), run_time=1.75)
        self.at("irritation from happiness")
        self.play(left_panel.animate.set_fill("#52647D", opacity=.76),
                  right_panel.animate.set_fill("#52647D", opacity=.76), run_time=1.20)
        self.at("epinephrine group", lead=.35)
        self.play(right_panel.animate.set_fill("#2A3952", opacity=.55),
                  left.animate.set_fill("#42395F"), run_time=1.00)
        self.at("averaged 1 78", lead=.02)
        self.play(FadeIn(score_label("1.78", left), shift=UP * .11),
                  left_panel.animate.set_fill(SCORED_PANEL, opacity=.95), run_time=.60)
        self.at("placebo group", lead=.50)
        self.play(right_panel.animate.set_fill("#52647D", opacity=.76),
                  right.animate.set_fill("#42395F"), run_time=1.10)
        self.at("1 61", lead=.02)
        self.play(FadeIn(score_label("1.61", right), shift=UP * .11),
                  right_panel.animate.set_fill(SCORED_PANEL, opacity=.95), run_time=.60)
        self.at("no reliable difference", lead=.48)
        self.play(Create(result_bracket()),
                  left_panel.animate.set_fill(COMPARED_PANELS, opacity=.95),
                  right_panel.animate.set_fill(COMPARED_PANELS, opacity=.95),
                  run_time=1.05)
        self.play(FadeIn(result_label()), run_time=.57)
        self.finish()


class S12RepeatAndReturn(SpokenScene):
    def construct(self):
        room, seated, actor, board, _ = comparison()
        board.shift(RIGHT * (RESULT_BOARD_X - PREDICT_BOARD_X))
        left, right = board.fields
        for field in (left, right):
            field.set_fill("#42395F")
        for panel in (board.panels.left_frame, board.panels.right_frame):
            panel.set_fill(COMPARED_PANELS, opacity=.95)
        old_content = VGroup(board.panels, board.detail, board.fields, score_label("1.78", left),
                             score_label("1.61", right), score_title(), result_bracket(), result_label())
        self.add(room, seated, actor, board.base, old_content)
        repeated = T("Playful setup repeated", 36, TEXT, weight=SEMIBOLD).move_to(p(SETUP_BOARD_X, 1.52)).set_z_index(12)
        finding = T("No boost over placebo", 44, VIOLET, weight=SEMIBOLD).move_to(p(SETUP_BOARD_X, -.12)).set_z_index(12)
        page = board.base[1]
        blank = page.copy()
        self.at("a later study", lead=2.88)
        self.play(FadeOut(old_content), run_time=.64)
        self.play(page.animate.stretch(.04, 0), run_time=.64, rate_func=rush_into)
        self.play(Transform(page, blank), run_time=.55)
        self.play(board.base.animate.shift(RIGHT * (SETUP_BOARD_X - RESULT_BOARD_X)), run_time=.90)
        self.at("tested that comparison", lead=.60)
        self.play(FadeIn(repeated), run_time=.77)
        self.at("a playful helper", lead=.53)
        self.play(Transform(actor, helper(raised=True)), run_time=.82)
        self.play(Transform(actor, helper()), run_time=.77)
        self.at("no happiness boost")
        self.play(FadeIn(finding, shift=UP * .14), run_time=1.02)
        self.at("back at the locker", lead=1.0)
        self.play(FadeOut(repeated), FadeOut(finding), FadeOut(board.base, shift=RIGHT * .35), run_time=.57)
        bg, door, person = hallway(0, "turn")
        teammate = student("smile", x=-3.20, y=-.37, scale=.67, role="teammate")
        self.remove(room, seated, actor)
        self.add(bg, door, person)
        self.play(Transform(door, locker_leaf(.52)), run_time=.83)
        looking = student("turn").head.flip(UP, about_point=p(-.58, 0))
        laughing = student("laugh").head.flip(UP, about_point=p(-.58, 0))
        clue = clue_window()
        face_clue = clue_window(kind="face")
        self.at("you laugh", lead=.62)
        self.play(Transform(person.head, looking), FadeIn(teammate, shift=RIGHT * .25), run_time=.65)
        self.play(Transform(person.head, laughing), FadeIn(clue), run_time=.62)
        self.at("see your teammate")
        self.play(swap(clue.image, face_clue.image, run_time=.70))
        self.at("your body readies")
        self.play(arousal(person, cycles=2), run_time=1.35)
        self.at("what you make of the bang")
        smiling = student("smile").head.flip(UP, about_point=p(-.58, 0))
        self.play(Transform(person.head, smiling), run_time=1.18)
        self.finish()


class S13End(EndCard):
    LINE = "Body changes, interpretations, and expressions work together in emotion."
