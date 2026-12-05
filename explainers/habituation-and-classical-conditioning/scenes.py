"""The kitchenette and its tabletop demonstration share one counter.

Colour map: amber (the repeated fan cue), blue/cyan (the predictive cue),
gold (food), green (attention, hunger and saliva), violet (the setting).
Blue, green and violet use the reference film's palette.
"""

from bp_parts import *

AMBER = "#F5AC59"
CYAN = BLUE
VIOLET = "#A888E0"
COUNTER = "#39344D"
SHADOW = "#252236"
SKIN = "#E9AC86"
HAIR = "#392D42"
COAT = "#AC806D"
FAN_HUB = np.array([-4.47, 1.08, 0])
STUDENT_PIVOT = np.array([-0.19, -0.10, 0])
FOOD_SPOT = np.array([1.53, -1.19, 0])
DROP_SPOT = np.array([-0.97, -0.27, 0])
HUNGER_SPOT = np.array([1.83, -0.05, 0])
QUESTION = "Could the listener turn\ntoward a new pitch?"
LAB_PIVOT = np.array([4.38, -0.57, 0])


def pt(x, y):
    return np.array([x, y, 0.0])


def rect(w, h, x, y, fill, edge=None, rounding=0.15):
    return RoundedRectangle(
        width=w, height=h, corner_radius=rounding, fill_color=fill,
        fill_opacity=1, stroke_color=edge or fill, stroke_width=2.4 if edge else 0,
    ).move_to(pt(x, y))


def ellipse(w, h, x, y, fill, edge=None):
    return Ellipse(
        width=w, height=h, fill_color=fill, fill_opacity=1,
        stroke_color=edge or fill, stroke_width=2.4 if edge else 0,
    ).move_to(pt(x, y))


def shape(points, fill, edge=None):
    return Polygon(
        *(pt(*p) for p in points), fill_color=fill, fill_opacity=1,
        stroke_color=edge or fill, stroke_width=2.4 if edge else 0,
    )


def path(points, color, width=5, closed=False, fill=None):
    line = VMobject(stroke_color=color, stroke_width=width)
    line.set_points_smoothly([pt(*p) for p in points])
    if closed:
        line.close_path()
    if fill:
        line.set_fill(fill, opacity=1)
    return line


def counter_stage():
    """Fixed counter profile and the unobstructed band for labels underneath."""
    wall = rect(13.32, 4.95, 0, 0.78, "#242036")
    front = rect(13.32, 1.92, 0, -2.59, COUNTER)
    lip = rect(13.32, 0.20, 0, -1.65, "#75648D", rounding=0.09)
    return VGroup(wall, front, lip)


def fan():
    """The housing stays fixed. Only the fan's actual rotor spins."""
    x, y, _ = FAN_HUB
    stem = rect(0.40, 1.72, x, -0.73, "#80563B", AMBER)
    base = ellipse(2.58, 0.36, x, -1.46, "#B37B49", AMBER)
    shell = Circle(radius=2.02, color=AMBER, stroke_width=6,
                   fill_color="#624330", fill_opacity=1).move_to(FAN_HUB)
    inner = Circle(radius=1.80, color="#A36F45", stroke_width=3,
                    fill_color="#36283A", fill_opacity=1).move_to(FAN_HUB)
    blade = path(
        [(x + .12, y + .12), (x + .34, y + 1.37), (x + .92, y + 1.47),
         (x + 1.11, y + 1.07), (x + .76, y + .51), (x + .12, y + .12)],
        AMBER, width=2, closed=True, fill="#D88B4D",
    )
    rotor = VGroup(*(blade.copy().rotate(i * TAU / 3, about_point=FAN_HUB) for i in range(3)))
    hub = ellipse(.68, .68, x, y, AMBER, "#FFE0A7")
    grille = VGroup(*(Arc(radius=r, start_angle=0, angle=TAU, arc_center=FAN_HUB,
                          color="#B78561", stroke_width=1.4).set_stroke(opacity=.47)
                      for r in (1.01, 1.39, 1.66)))
    result = VGroup(stem, base, shell, inner, rotor, grille, hub)
    result.rotor = rotor
    return result


def fan_turn(fan_picture):
    """One blade advances to the next blade's position during a narrated hum."""
    return Rotate(fan_picture.rotor, angle=-TAU / 3, about_point=FAN_HUB, rate_func=linear)


def student_head(facing=RIGHT):
    """Three head poses with the same order of facial landmarks."""
    neck = rect(.53, .85, -.27, .03, "#C88971")
    hair = ellipse(1.93, 2.25, -.29, 1.28, HAIR, "#876889")
    if np.array_equal(facing, RIGHT):
        outline = [(-.94, 1.55), (-.48, 2.12), (.22, 2.07), (.56, 1.52),
                   (.64, 1.18), (.88, .88), (.64, .72), (.60, .41), (.22, .22),
                   (-.44, .31), (-.84, .74), (-.94, 1.55)]
        eyes = ((-.55, 0), (.41, 1))
        mouth_x = .55
    elif np.array_equal(facing, LEFT):
        outline = [(-.96, 1.55), (-.64, 2.07), (.06, 2.12), (.49, 1.55),
                   (.49, 1.18), (.47, .85), (.40, .74), (.03, .31), (-.65, .22),
                   (-1.06, .41), (-1.34, .88), (-.96, 1.55)]
        eyes = ((-.90, 1), (.10, 0))
        mouth_x = -1.04
    else:
        outline = [(-1.00, 1.58), (-.60, 2.11), (.04, 2.12), (.52, 1.62),
                   (.59, 1.25), (.59, .91), (.51, .65), (.29, .37), (-.21, .23),
                   (-.65, .35), (-.94, .79), (-1.00, 1.58)]
        eyes = ((-.57, 1), (.19, 1))
        mouth_x = -.19
    face = path(outline, SKIN, width=0, closed=True, fill=SKIN)
    fringe = path(
        [(-1.16, 1.08), (-1.12, 1.95), (-.63, 2.38), (.12, 2.30), (.56, 1.82),
         (.08, 1.82), (-.54, 1.49), (-.80, .87), (-1.16, 1.08)],
        HAIR, width=0, closed=True, fill=HAIR,
    )
    left_ear = ellipse(.36, .51, -.72, .94, "#D18E76", SKIN)
    right_ear = ellipse(.36, .51, .38, .94, "#D18E76", SKIN)
    if np.array_equal(facing, LEFT):
        fringe.rotate(-.14).shift(LEFT * .16)
        left_ear.set_opacity(0)
    else:
        right_ear.set_opacity(0)
    eye_marks = VGroup(*(ellipse(.16, .20, x, 1.25, HAIR).set_opacity(opacity)
                         for x, opacity in eyes))
    mouth = path([(mouth_x - .09, .58), (mouth_x, .56), (mouth_x + .09, .58)], HAIR, 2)
    return VGroup(neck, hair, face, fringe, left_ear, right_ear, eye_marks, mouth)


def student():
    """Seated student, with a head that can orient independently of the torso."""
    chair = rect(1.83, 1.48, -.47, -.84, "#3C3051", "#776599", .25)
    torso = path(
        [(-1.32, -1.56), (-1.14, -.76), (-.79, -.40), (-.35, -.27),
         (.19, -.43), (.64, -.85), (.81, -1.56), (-1.32, -1.56)],
        "#C4A8ED", width=3, closed=True, fill="#785BA7",
    )
    arm = path([(-.82, -.83), (-.74, -1.43), (.09, -1.46), (.76, -1.45)],
               "#AB8ED6", 15)
    hand = ellipse(.53, .24, .82, -1.42, SKIN)
    head = student_head()
    body = VGroup(chair, torso, arm, hand)
    return VGroup(body, head), head


def microwave(other=False):
    """Both faces occupy the same opening and keep the same chime origin."""
    body = rect(3.85, 4.57, 4.62, .67, "#33314A", "#AE9AC8", .25)
    feet = VGroup(rect(.48, .15, 3.20, -1.54, "#706381", rounding=.05),
                  rect(.48, .15, 6.05, -1.54, "#706381", rounding=.05))
    trim = rect(2.76, 3.64, 4.19, .72, "#585070" if other else "#47405D", rounding=.21)
    window = rect(2.33, 2.49, 4.16, .94, "#25273D", "#8580A7", .24 if other else .17)
    inset = rect(1.94, 1.97, 4.16, .94, "#30334F", rounding=.16)
    handle = rect(1.40, .16, 4.16, -.69, "#B3A7CB", rounding=.06)
    control = rect(.58, 3.64, 5.97, .72, "#25273D", rounding=.12)
    lamp = rect(.36, .18, 5.97, 1.98, "#365D72", CYAN, .06)
    if other:
        buttons = VGroup(*(rect(.30, .15, 5.97, y, "#767799", rounding=.06)
                           for y in (1.41, 1.03, .65, .27)))
    else:
        buttons = VGroup(ellipse(.37, .37, 5.97, 1.30, "#767799", "#AAA5C7"),
                         *(ellipse(.15, .15, 5.97, y, "#767799") for y in (.77, .42, .07)))
    face = VGroup(trim, window, inset, handle, control, lamp, buttons)
    oven = VGroup(feet, body, face)
    oven.face = face
    return oven


def plate():
    x, y, _ = FOOD_SPOT
    return VGroup(ellipse(1.98, .57, x, y, "#615775", "#BBA8D5"),
                  ellipse(1.55, .34, x, y + .03, "#39344D", "#827293"))


def food(dog_food=False):
    x, y, _ = FOOD_SPOT
    if dog_food:
        return VGroup(*(ellipse(w, h, x + dx, y + dy, c, "#FFD06C")
                        for dx, dy, w, h, c in [
                            (-.48, .32, .70, .43, GOLD), (.08, .39, .85, .53, "#BB8741"),
                            (.42, .30, .63, .44, GOLD), (-.17, .21, .82, .40, GOLD),
                        ]))
    return VGroup(
        ellipse(1.37, .30, x, y + .04, "#A97A38"),
        rect(1.30, .23, x, y + .20, "#DDB147", rounding=.11),
        path([(x - .67, y + .32), (x - .41, y + .67), (x, y + .73),
              (x + .42, y + .64), (x + .66, y + .31), (x - .67, y + .32)],
             "#FFE199", 2, closed=True, fill=GOLD),
    )


def kitchen(with_plate=False, other=False):
    fan_picture = fan()
    person, head = student()
    appliance = microwave(other)
    dish = plate() if with_plate else VGroup()
    return counter_stage(), fan_picture, person, head, appliance, dish


def hum(high=False):
    """Identical strokes on each trial. Only the spacing changes with pitch."""
    gap = .18 if high else .48
    return VGroup(*(Arc(radius=.56, start_angle=-.76, angle=1.52,
                       arc_center=pt(-2.73 + (i - 1) * gap, 1.16),
                       color=AMBER, stroke_width=5) for i in range(3)))


def chime(other=False):
    if other:
        return VGroup(*(path([(x + .22, 1.70 + i * .17), (x - .09, 1.33),
                              (x + .15, .97 - i * .18)], CYAN, 8)
                        for i, x in enumerate((2.45, 2.08, 1.69))))
    return VGroup(*(Arc(radius=.56 + i * .23, start_angle=PI - .78, angle=1.56,
                        arc_center=pt(3.09 - i * .20, 1.33),
                        color=CYAN, stroke_width=8) for i in range(3)))


def response(position, hunger=False, strength=1):
    x, y, _ = position
    if hunger:
        ink = path(
            [(x - .12, y + .31), (x - .08, y + .09), (x + .10, y + .13),
             (x + .29, y + .15), (x + .35, y - .11), (x + .12, y - .34),
             (x - .19, y - .30), (x - .27, y - .11), (x - .13, y -.02)],
            GREEN, width=5,
        )
    else:
        ink = VGroup(
            path([(x + .30, y + .26), (x + .03, y + .20), (x - .20, y + .02)], GREEN, 5),
            Line(pt(x - .20, y + .02), pt(x - .18, y + .20), color=GREEN, stroke_width=5),
            Line(pt(x - .20, y + .02), pt(x - .01, y + .03), color=GREEN, stroke_width=5),
        )
    if hunger:
        ring = Circle(radius=.63, color=GREEN, stroke_width=4,
                      fill_color="#365B41", fill_opacity=1).move_to(position)
        return VGroup(ring, ink).scale(.49 + .51 * strength).set_opacity(.40 + .60 * strength)
    ring = Circle(radius=.54, color=GREEN, stroke_width=3, fill_color="#1D322C", fill_opacity=1).move_to(position)
    return VGroup(ring, ink).scale(.65 + .35 * strength).set_opacity(strength)


def attention(strength=1):
    return response(pt(-1.70, -.29), strength=strength)


def hunger(strength=1):
    return response(HUNGER_SPOT, hunger=True, strength=strength)


def orient(head, degrees, time):
    """Turn toward the fan on the left or lean toward the microwave on the right."""
    if degrees <= 6:
        return Rotate(head, angle=degrees * DEGREES, about_point=STUDENT_PIVOT,
                      rate_func=there_and_back, run_time=time)
    front = student_head(ORIGIN)
    if degrees < 15:
        return Transform(head, front, rate_func=there_and_back, run_time=time)
    return Succession(Transform(head, front), Transform(head, student_head(LEFT)),
                      Transform(head, front.copy()), Transform(head, head.copy()),
                      run_time=time)


def ear_model():
    x, y = 4.28, .85
    card = rect(4.08, 3.78, x, y, "#302942", "#78648F", .30)
    ear = path(
        [(2.89, .39), (2.68, 1.30), (3.06, 2.13), (3.76, 2.12), (4.02, 1.62),
         (3.86, .99), (3.57, .67), (3.46, .16), (3.07, .20), (2.89, .39)],
        TEXT, 5,
    )
    fold = path([(3.03, 1.21), (3.23, 1.74), (3.62, 1.70),
                 (3.61, 1.33), (3.30, 1.19), (3.30, .80)], VIOLET, 4)
    traces = VGroup(*(path([(4.01, 1.18), (4.66, 1.18), (5.06, h), (5.48, h)], "#89789E", 3)
                      for h in (1.93, 1.16, .39)))
    nodes = VGroup(*(ellipse(.29, .29, 5.55, h, "#655777", TEXT) for h in (1.93, 1.16, .39)))
    return VGroup(card, ear, fold, traces, nodes), nodes


def muscle_model():
    card = rect(4.08, 3.78, 4.28, .85, "#302942", "#78648F", .30)
    profile = path([(3.59, 2.16), (4.04, 2.07), (4.22, 1.55), (4.53, 1.30),
                    (4.36, 1.11), (4.29, .85), (3.96, .80), (4.06, .24),
                    (4.69, -.17)], TEXT, 5)
    base = path([(3.59, 2.16), (3.28, 1.76), (3.32, 1.19),
                 (3.58, .78), (3.56, .17), (3.05, -.17)], TEXT, 5)
    fibers = VGroup(*(path([(3.53 + dx, .89), (3.77 + dx, .45), (3.88 + dx, -.03)], GREEN, 5)
                      for dx in (-.13, 0, .13)))
    return VGroup(card, profile, base, fibers), fibers


def pitch_card():
    return question_card(QUESTION, y=-2.55, size=46, color=TEXT).shift(RIGHT * .5)


def pitch_tag(sound):
    return place_label(T("schematic", 28, TEXT), sound, dirs=(UP,), buff=.83).shift(RIGHT * .43)


def pitch_label(high):
    label = "New pitch" if high else "Original pitch"
    return boxed_label(label, color=AMBER, size=39, box=(3.65, .85),
                       fill_opacity=.42).move_to(pt(3.65, .95))


def droplet(position=DROP_SPOT, scale=1):
    return path(
        [(0, .41), (.17, .14), (.24, -.05), (.17, -.24), (0, -.30),
         (-.17, -.24), (-.24, -.05), (-.16, .15), (0, .41)],
        "#C8F3AA", width=2, closed=True, fill=GREEN,
    ).scale(scale).move_to(position)


def dog():
    """Large right-facing dog, open cheek area above the saliva drop."""
    body = ellipse(3.54, 2.38, -4.25, -.45, "#866175", "#BC919C")
    chest = path(
        [(-4.48, -.19), (-4.09, .55), (-3.41, .78), (-2.86, .39),
         (-2.62, -1.58), (-4.31, -1.58), (-4.48, -.19)],
        "#D5AA97", 2, closed=True, fill="#A87773",
    )
    leg = rect(.72, 1.02, -3.25, -1.08, "#C09280", "#E3BB9F", .24)
    head = path(
        [(-4.92, .83), (-4.74, 1.93), (-3.95, 2.55), (-3.07, 2.36),
         (-2.58, 1.82), (-2.04, 1.38), (-1.40, 1.22), (-1.36, .74),
         (-1.79, .46), (-2.72, .45), (-3.24, .04), (-4.41, .15), (-4.92, .83)],
        "#E1B5A2", 3, closed=True, fill=COAT,
    )
    patch = ellipse(1.60, .74, -2.17, .87, "#D7A695")
    ear = path(
        [(-4.69, 2.04), (-4.04, 2.34), (-3.91, 1.69), (-4.12, .78),
         (-4.61, .63), (-4.92, 1.08), (-4.69, 2.04)],
        "#C0A0A2", 3, closed=True, fill="#675169",
    )
    nose = ellipse(.53, .38, -1.51, 1.10, SHADOW)
    eye = ellipse(.19, .23, -2.92, 1.65, SHADOW)
    mouth = path([(-1.51, .76), (-1.91, .64), (-2.43, .63)], "#694A60", 3)
    return VGroup(body, chest, leg, head, patch, ear, eye, nose, mouth)


def metronome():
    x, y, _ = LAB_PIVOT
    shell = shape([(x - 1.32, -1.50), (x - .69, 2.58), (x + .69, 2.58),
                   (x + 1.32, -1.50)], "#30485E", CYAN)
    face = shape([(x - .94, -.92), (x - .49, 2.24), (x + .49, 2.24),
                   (x + .94, -.92)], "#212E47", "#547A97")
    base = rect(2.80, .25, x, -1.47, "#577D99", CYAN, .11)
    ticks = VGroup(*(Line(pt(x - .22, h), pt(x + .22, h), color="#608CA0", stroke_width=2)
                      for h in np.linspace(-.04, 1.98, 8)))
    arm = VGroup(
        Line(LAB_PIVOT, pt(x, 2.18), color=CYAN, stroke_width=10),
        rect(.61, .44, x, 1.40, CYAN, "#D1F7FF", .08),
    )
    pivot = ellipse(.33, .33, x, y, CYAN)
    return VGroup(shell, face, base, ticks, arm, pivot), arm


def tick():
    return VGroup(*(Arc(radius=.30 + .15 * i, start_angle=PI - .60, angle=1.20,
                       arc_center=pt(3.36 - i * .14, 1.65), color=CYAN, stroke_width=5)
                    for i in range(3)))


def lab():
    timer, arm = metronome()
    bowl = VGroup(
        ellipse(1.81, .47, FOOD_SPOT[0], FOOD_SPOT[1] - .19, SHADOW),
        path([(.69, -1.04), (.90, -1.43), (1.53, -1.55), (2.18, -1.42),
              (2.37, -1.04), (.69, -1.04)], "#C5B1E0", 2, closed=True, fill="#75608E"),
        ellipse(1.68, .46, FOOD_SPOT[0], -1.00, "#453952", "#C5B1E0"),
    )
    return dog(), timer, arm, bowl


def term(words, x=0, y=-2.61, color=TEXT, size=37):
    return T(words, size=size, color=color, weight=BOLD).move_to(pt(x, y))


def appetite_label(name, mark, size=36):
    return boxed_label(name, color=GREEN, size=size, fill_opacity=.28).move_to(pt(mark.get_x(), -2.66))


def pair_trial(scene, meal, duration=1.85):
    """Show a single cyan tick, then food, without leaving a ghost cue."""
    scene.play(Succession(FadeIn(cue := tick()), FadeOut(cue), lag_ratio=1),
               run_time=duration * .38)
    scene.play(FadeIn(meal, shift=RIGHT * .32), run_time=duration * .40)
    scene.play(FadeOut(meal), run_time=duration * .22)


class S00Hook(SpokenScene):
    def construct(self):
        stage, fan_picture, person, head, oven, _ = kitchen()
        audio_cue = hum()
        mark = attention()
        self.add(stage, fan_picture, person, oven, audio_cue, mark)
        self.at("Why ignore")
        self.play(Transform(mark, attention(.33)), orient(head, 12, 1.25), run_time=1.25)
        self.at("react to chime")
        self.play(FadeOut(mark), FadeIn(prompt_chime := chime()), run_time=.41)
        self.play(FadeOut(prompt_chime), FadeIn(prompt_hunger := hunger(.78)), run_time=.67)
        self.at("In a dorm room")
        self.play(FadeOut(prompt_hunger), run_time=.40)
        self.at("fan's hum soon")
        self.play(fan_turn(fan_picture), FadeIn(mark := attention(.77)),
                  orient(head, 8, .94), run_time=.94)
        self.play(Transform(mark, attention(.25)), run_time=1.15)
        self.at("A microwave chime")
        self.play(FadeOut(mark), run_time=.28)
        ring = chime()
        self.play(LaggedStart(*(Create(arc) for arc in ring), lag_ratio=.23), run_time=.83)
        self.at("feel hungry")
        self.play(FadeIn(ready := hunger(), scale=.68), run_time=.70)
        self.play(FadeOut(ring), run_time=.35)
        self.at("Both reactions change")
        self.play(FadeOut(ready), run_time=.65)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Habituation and Classical Conditioning"
    TITLE = "Habituation and Classical Conditioning"

    def construct(self):
        stage, fan_picture, person, _, oven, _ = kitchen()
        title = fit_text(self.TITLE, max_w=11.2, size=51, min_size=40,
                         max_lines=1, font=TITLE_FONT).move_to(pt(0, -2.55))
        self.add(stage, fan_picture, person, oven, hum(), title)
        self.wait(1.73)
        self.play(FadeOut(title), run_time=.26)


class S02Habituation(SpokenScene):
    def construct(self):
        stage, fan_picture, person, head, oven, _ = kitchen()
        sound = hum()
        self.add(stage, fan_picture, person, oven, sound)
        self.at("The fan shows")
        self.play(fan_turn(fan_picture), FadeIn(mark := attention()),
                  orient(head, 19, .92), run_time=.92)
        self.at("a weaker response to")
        self.play(FadeIn(name := term("Habituation", color=GREEN)),
                  Transform(mark, attention(.60)), orient(head, 11, 1.0),
                  Indicate(sound, color=AMBER, scale_factor=1.06), run_time=1.0)
        self.at("one repeated cue")
        self.play(Transform(mark, attention(.25)), orient(head, 3, .88),
                  Indicate(sound, color=AMBER, scale_factor=1.06), run_time=.88)
        self.at("response alone")
        self.play(FadeOut(name), FadeOut(mark), FadeOut(oven), run_time=.58)
        ear, nodes = ear_model()
        self.at("other explanations")
        self.play(FadeIn(ear), run_time=.78)
        model = T("schematic", size=32, color=TEXT).move_to(pt(4.28, -.55)).set_z_index(1)
        self.at("In sensory adaptation")
        self.play(FadeIn(sensory := term("Sensory adaptation", x=4.28, size=33)),
                  FadeIn(model), run_time=.47)
        self.at("receptors fire less")
        traces = ear[3]
        self.play(ear[0].animate.set_fill("#604534"), nodes.animate.set_fill(AMBER),
                  traces.animate.set_stroke(AMBER, width=6), run_time=.30)
        self.play(ear[0].animate.set_fill("#302942"),
                  nodes[0].animate.set_fill("#655777"), nodes[2].animate.set_fill("#655777"),
                  traces[0].animate.set_stroke("#89789E", width=3),
                  traces[2].animate.set_stroke("#89789E", width=3), run_time=.48)
        self.at("during steady input")
        self.play(nodes[1].animate.set_fill("#655777"),
                  traces[1].animate.set_stroke("#89789E", width=3), run_time=.70)
        muscle, fibers = muscle_model()
        self.at("With motor fatigue")
        self.play(FadeOut(sensory), FadeOut(ear), FadeOut(model), run_time=.23)
        self.play(FadeIn(muscle), run_time=.40)
        self.play(FadeIn(motor := term("Motor fatigue", x=4.28, size=33)), FadeIn(model),
                  run_time=.35)
        self.at("tired muscles")
        self.play(fibers.animate.stretch(1.44, 0), run_time=.58)
        self.at("respond less")
        self.play(fibers.animate.stretch(.75, 0), run_time=.63)
        self.play(FadeOut(motor), FadeOut(muscle), FadeOut(model), run_time=.32)
        self.finish()


class S03PredictPitch(SpokenScene):
    def construct(self):
        stage, fan_picture, person, _, _, _ = kitchen()
        sound = hum()
        self.add(stage, fan_picture, person, sound)
        self.at("Try changing")
        schematic = pitch_tag(sound)
        high_pitch = pitch_label(high=True)
        self.play(Transform(sound, hum(high=True)), FadeIn(schematic),
                  FadeIn(high_pitch), run_time=.82)
        self.at("That tests stimulus specificity")
        self.play(FadeIn(label := term("Stimulus specificity", color=AMBER)), run_time=.62)
        self.at("the original sound")
        low_pitch = pitch_label(high=False)
        self.play(Transform(sound, hum()), swap(high_pitch, low_pitch, run_time=.58))
        self.at("adapted to that pitch")
        self.play(Indicate(sound, color="#FFD18E", scale_factor=1), run_time=.50)
        self.at("Could the listener")
        self.play(FadeOut(label), FadeOut(low_pitch), run_time=.26)
        self.play(FadeIn(pitch_card()), run_time=.66)
        self.at("a new pitch")
        self.play(Transform(sound, hum(high=True)), run_time=.44)
        self.wait(.53)
        self.play(FadeIn(high_pitch), run_time=.55)
        self.finish()


class S04PredictHold(Scene):
    def construct(self):
        self.camera.background_color = BG
        stage, fan_picture, person, _, _, _ = kitchen()
        sound = hum(high=True)
        schematic = pitch_tag(sound)
        self.add(stage, fan_picture, person, sound, schematic, pitch_card(), pitch_label(high=True))
        self.wait(4.5)


class S05TestControls(SpokenScene):
    def construct(self):
        stage, fan_picture, person, head, _, _ = kitchen()
        sound = hum(high=True)
        tag = pitch_tag(sound)
        self.add(stage, fan_picture, person, sound, tag, q := pitch_card(), pitch := pitch_label(high=True))
        self.at("Yes")
        self.play(FadeOut(q), FadeOut(pitch), run_time=.28)
        self.play(FadeIn(mark := attention()), orient(head, 22, 1.24), run_time=1.24)
        ear, nodes = ear_model()
        self.at("a different pitch")
        self.play(FadeIn(ear), FadeOut(mark), Transform(sound, hum()), run_time=.60)
        self.play(nodes[0].animate.set_fill(AMBER), nodes[1].animate.set_fill(AMBER), run_time=.62)
        self.at("partly different hearing channels")
        self.play(nodes[0].animate.set_fill("#655777"), nodes[2].animate.set_fill(AMBER),
                  Transform(sound, hum(high=True)), run_time=.91)
        self.at("So turning argues")
        self.play(FadeIn(mark := attention(.85)), orient(head, 18, 1.65), run_time=1.65)
        self.at("adapted ears")
        self.play(Indicate(nodes[1], color=AMBER, scale_factor=1.22), run_time=.76)
        self.play(FadeOut(ear), FadeOut(tag), Transform(sound, hum()), run_time=.65)
        self.play(Transform(mark, attention(.19)), orient(head, 3, .62), run_time=.62)
        self.at("A separate novel cue")
        novel = VGroup(*(path([(x + .48, 2.15), (x - .12, 1.89), (x + .12, 1.73),
                               (x - .47, 1.48)], TEXT, 5) for x in (5.64, 4.77, 3.90)))
        self.play(FadeOut(mark), LaggedStart(*(Create(stroke) for stroke in novel), lag_ratio=.26),
                  run_time=1.12)
        self.play(FadeOut(novel), run_time=.53)
        self.at("bring back the response")
        self.play(Indicate(sound, color=AMBER, scale_factor=1.09), run_time=.72)
        self.play(FadeIn(mark := attention()), orient(head, 22, 1.76), run_time=1.76)
        self.at("That's dishabituation")
        self.play(FadeIn(name := term("Dishabituation", x=mark.get_x(), color=GREEN)), run_time=.60)
        self.at("It supports habituation")
        self.play(FadeOut(mark), swap(name, term("Check overall alertness"), run_time=.46))
        control_panel = rect(4.85, 2.26, 3.70, .60, "#3E3655", "#78648F", .22)
        outcome_panel = rect(2.28, 1.72, 2.58, .60, "#36334A", rounding=.15)
        control_cue = VGroup(
            *(Line(pt(5.03, .95) + direction * .20, pt(5.03, .95) + direction * .46,
                   color=TEXT, stroke_width=5) for direction in (UL, LEFT, DL)),
            T("Other cue", size=31).move_to(pt(4.87, .07)),
        )
        flat_response = Line(pt(1.94, .95), pt(3.22, .95), color=GREEN, stroke_width=5)
        self.play(FadeIn(control_panel), FadeIn(outcome_panel), FadeIn(control_cue),
                  Create(flat_response), run_time=.35)
        self.at("raise responding in general")
        self.play(outcome_panel.animate.set_fill("#365B41"),
                  FadeIn(T("No increase", size=31, color=GREEN).move_to(pt(2.58, .07))),
                  run_time=.42)
        self.finish()


class S06TwoProcesses(SpokenScene):
    def construct(self):
        stage, fan_picture, person, head, oven, dish = kitchen(with_plate=True)
        sound = hum()
        self.add(stage, fan_picture, person, oven, sound)
        self.at("Hebituation weakens")
        self.play(fan_turn(fan_picture), FadeIn(mark := attention()),
                  orient(head, 13, 1.08), run_time=1.08)
        self.play(Transform(mark, attention(.28)), run_time=1.20)
        self.at("while classical conditioning")
        self.play(FadeOut(mark), FadeIn(dish), run_time=.45)
        self.play(Create(call := chime().scale(1.4, about_point=pt(3.09, 1.33))), run_time=.86)
        self.at("links a cue")
        self.play(FadeIn(ready := hunger(), scale=.70), FadeOut(call), run_time=.64)
        self.at("a meaningful outcome")
        self.play(FadeIn(snack := food(), shift=LEFT * .28), run_time=.66)
        pup, metro, arm, bowl = lab()
        self.at("In Pavlov's lab")
        self.play(FadeOut(VGroup(fan_picture, person, oven, sound, dish, ready, snack)),
                  FadeIn(VGroup(pup, metro, bowl), shift=UP * .35), run_time=.78)
        self.play(FadeIn(lab_name := term("Pavlov’s lab", x=-4.20, y=-2.53)), run_time=.33)
        self.at("food naturally")
        meal = food(dog_food=True)
        self.play(FadeIn(meal, shift=LEFT * .38), run_time=.55)
        self.at("dog salivate")
        self.play(GrowFromPoint(drop := droplet(), pt(-1.52, .63)), run_time=.94)
        self.at("At first the metronome's")
        self.play(FadeOut(VGroup(meal, drop, lab_name)), run_time=.54)
        self.at("ticking drew no saliva")
        self.play(Rotate(arm, angle=.20, about_point=LAB_PIVOT),
                  Succession(Create(click := tick()), FadeOut(click)), run_time=1.26)
        self.at("Pairing the ticking")
        self.play(Succession(Create(click := tick()), FadeOut(click)), run_time=.77)
        self.at("with food gave")
        self.play(FadeIn(meal, shift=LEFT * .39), run_time=.70)
        self.finish()


class S07Acquisition(SpokenScene):
    def construct(self):
        pup, metro, _, bowl = lab()
        meal = food(dog_food=True)
        self.add(counter_stage(), pup, metro, bowl, meal)
        self.at("The food is")
        self.play(FadeIn(food_label := term("Unconditioned stimulus", x=1.52, y=-2.24, color=GOLD)),
                  run_time=.56)
        self.at("Salivating to food")
        self.play(GrowFromPoint(drop := droplet(pt(-.93, -.57), scale=2.1), pt(-1.52, .63)),
                  run_time=.80)
        self.at("unconditioned response")
        drop_label = place_label(T("Unconditioned\nresponse", 32, GREEN, weight=BOLD),
                                 drop, dirs=(UP,), buff=.41).set_x(.65)
        self.play(FadeIn(drop_label), run_time=.60)
        self.at("Learning the link")
        self.play(FadeOut(VGroup(food_label, drop_label, meal, drop)), run_time=.34)
        self.at("between ticking and food")
        self.play(FadeIn(learning := term("Acquisition", color=CYAN)), run_time=.34)
        pair_trial(self, meal, 1.43)
        self.at("called acquisition", lead=0)
        pair_trial(self, meal, 1.15)
        self.at("The metronome then")
        self.play(FadeOut(learning), run_time=.37)
        self.play(Create(click := tick()), run_time=.75)
        self.at("the conditioned stimulus")
        self.play(FadeIn(term("Conditioned stimulus", x=3.64, y=-2.27, color=CYAN)),
                  FadeOut(click), run_time=.57)
        self.at("Drooling at the ticking alone")
        self.play(Succession(Create(click := tick()), FadeOut(click)), run_time=.60)
        drop = droplet()
        drop_label = place_label(T("Conditioned\nresponse", 32, GREEN, weight=BOLD),
                                 drop, dirs=(UP,), buff=.40).set_x(.60)
        self.play(GrowFromPoint(drop, pt(-1.52, .63)), FadeIn(drop_label), run_time=.48)
        self.finish()


def measuring_tube():
    return VGroup(
        rect(.57, 1.44, -2.62, -.31, "#293745", "#B8C7DC", .19),
        ellipse(.56, .17, -2.62, .43, "#1D2939", "#B8C7DC"),
        *(Line(pt(-2.85, y), pt(-2.72, y), color="#97ABC2", stroke_width=2)
          for y in (.10, -.16, -.42, -.68)),
    )


def stopwatch():
    pivot = pt(-.87, .10)
    clock = VGroup(
        rect(.38, .22, -.87, 1.14, "#6F6587", TEXT, .06),
        Circle(radius=.94, color=TEXT, stroke_width=5,
               fill_color="#554A76", fill_opacity=1).move_to(pivot),
        *(Line(pivot + .66 * rotate_vector(UP, i * PI / 2),
               pivot + .78 * rotate_vector(UP, i * PI / 2), color=TEXT, stroke_width=4)
          for i in range(4)),
    )
    hand = Line(pivot, pivot + UP * .57, color=GREEN, stroke_width=6)
    return VGroup(clock, hand), hand, pivot


def trial_readout():
    """Two selected records, with space to reveal each measure separately."""
    panels = TwoPanel("First trial\nwithout food", "Last trial\nbefore rest",
                      colors=(VIOLET, VIOLET), top=2.53, bottom=-1.32,
                      width=7.60, gap=.21, size=31).shift(RIGHT * .31)
    left_x = panels.left_frame.get_x()
    right_x = panels.right_frame.get_x()
    for label in (panels[1], panels[3]):
        label.set_y(1.89)
    tiles = VGroup(*(rect(3.12, .98, x, y, "#2D3844", rounding=.13)
                     for y in (.66, -.51) for x in (left_x, right_x)))
    headings = VGroup(*(term(name, x=x, y=y, size=28)
                        for x in (left_x, right_x)
                        for name, y in (("Drops", .97), ("Latency", -.20))))
    drops = VGroup(M("10", 53, GREEN).move_to(pt(left_x, .41)),
                   M("3", 53, GREEN).move_to(pt(right_x, .41)))
    latencies = VGroup(M("3 s", 50, GREEN).move_to(pt(left_x, -.72)),
                       M("13 s", 50, GREEN).move_to(pt(right_x, -.72)))
    return VGroup(panels, tiles, headings), tiles, drops, latencies


class S08ExtinctionReadouts(SpokenScene):
    def construct(self):
        pup, metro, arm, bowl = lab()
        drop = droplet()
        self.add(counter_stage(), pup, metro, bowl, drop)
        self.at("When the ticking repeats")
        self.play(FadeOut(bowl), Create(click := tick()),
                  Rotate(arm, angle=.20, about_point=LAB_PIVOT), run_time=.73)
        self.at("without food")
        self.play(FadeOut(click), Transform(drop, droplet(scale=.70)), run_time=.65)
        self.at("the learned response weakens")
        self.play(Succession(Create(click := tick()), FadeOut(click)),
                  Transform(drop, droplet(scale=.36)), run_time=1.44)
        self.at("That's extinction")
        self.play(FadeIn(name := term("Extinction", color=GREEN)), FadeOut(drop), run_time=.32)
        self.at("Pavlov counted")
        tube = measuring_tube()
        tally = ValueTracker(0)
        number = counter("{:.0f}", tally, pt(-2.62, -1.31), 32, GREEN)
        self.play(FadeOut(name), pup.animate.scale(.84).move_to(pt(-4.62, .23)),
                  FadeIn(tube, shift=UP * .23), FadeIn(number), run_time=.58)
        self.at("and timed")
        clock, hand, pivot = stopwatch()
        self.play(GrowFromCenter(clock), run_time=.49)
        self.at("sound to first drop")
        illustrative_drop = droplet(pt(-2.62, -.77), scale=.39)
        self.play(
            Rotate(hand, angle=-1.85, about_point=pivot, rate_func=linear),
            Succession(Create(click := tick()), FadeOut(click),
                       FadeIn(illustrative_drop, shift=DOWN * .72)),
            run_time=1.13,
        )
        tally.set_value(1)
        self.at("weight is latency", lead=.38)
        self.play(FadeIn(latency := term("Latency", x=-.87, y=-1.19, color=GREEN, size=32)),
                  Indicate(clock[1], color=GREEN, scale_factor=1), run_time=.50)
        self.play(FadeOut(VGroup(tube, number, illustrative_drop, clock, latency)), run_time=.43)
        readout, tiles, drops, times = trial_readout()
        # Only this composition reframes the dog and pendulum, to make both records readable.
        smaller_metro, smaller_arm = metronome()
        smaller_arm.rotate(.20, about_point=LAB_PIVOT)
        smaller_metro.scale(.83, about_point=LAB_PIVOT).shift(pt(1.09, -.14))
        self.play(pup.animate.scale(.69).move_to(pt(-4.92, .03)),
                  ReplacementTransform(metro, smaller_metro), run_time=.44)
        self.play(FadeIn(readout), run_time=.49)
        self.at("Drops fell overall")
        self.play(FadeIn(drops[0], shift=UP * .14), tiles[0].animate.set_fill("#3B5C49"),
                  run_time=.28)
        self.play(FadeIn(drops[1], shift=UP * .14), tiles[1].animate.set_fill("#3B5C49"),
                  run_time=.26)
        self.at("Latency generally rose")
        self.play(FadeIn(times[0], shift=UP * .14), tiles[2].animate.set_fill("#3B5C49"),
                  run_time=.27)
        self.play(FadeIn(times[1], shift=UP * .14), tiles[3].animate.set_fill("#3B5C49"),
                  run_time=.28)
        self.finish()


class S09SpontaneousRecovery(SpokenScene):
    def construct(self):
        stage, _, person, head, oven, dish = kitchen(with_plate=True)
        self.add(stage, person, oven, dish)
        self.at("Extinction can leave")
        self.play(Create(call := chime()), run_time=1.13)
        self.play(FadeIn(mark := hunger(.48), scale=.48), FadeOut(call), run_time=1.18)
        exposure = boxed_label("Chime without food", color=CYAN, size=38,
                               fill_opacity=.30).move_to(pt(1.80, -2.58))
        self.play(FadeIn(exposure), run_time=.62)
        self.at("Learning that the cue")
        self.play(Create(call := chime()), FadeOut(exposure), run_time=1.14)
        self.at("without food suppresses")
        weaker = boxed_label("Hunger weakens", color=GREEN, size=38,
                             fill_opacity=.30).move_to(pt(1.80, -2.58))
        self.play(FadeOut(call), Transform(mark, hunger(.12)), FadeIn(weaker), run_time=1.62)
        self.at("After a quiet break")
        self.play(FadeOut(mark), FadeOut(weaker), run_time=.43)
        pause = boxed_label("Quiet break", color=VIOLET, size=38, fill_opacity=.24).move_to(pt(0, -2.54))
        self.play(FadeIn(pause), FadeIn(model := scope_tag(size=28, color=TEXT)), run_time=.55)
        self.at("suppression can weaken")
        self.play(orient(head, -5, 1.68), run_time=1.68)
        self.at("When some of the response")
        self.play(FadeOut(pause), run_time=.28)
        self.play(Create(call := chime()), run_time=.87)
        self.at("returns without new pairings")
        self.play(FadeOut(call), FadeIn(mark := hunger(.78), scale=.46),
                  orient(head, -11, 1.53), run_time=1.53)
        self.at("that's spontaneous recovery")
        self.play(FadeIn(appetite_label("Spontaneous recovery", mark)), run_time=.69)
        self.finish()


def microwave_trial(scene, other, meal=None, strength=1, length=1.45):
    """Show the chime before hunger or food. A stranger's chime has no meal."""
    call = chime(other)
    scene.play(Create(call), run_time=length * .39)
    mark = hunger(strength)
    scene.play(FadeOut(call), FadeIn(mark, scale=.7), run_time=length * .38)
    if meal is not None:
        scene.play(FadeIn(meal, shift=LEFT * .25), run_time=length * .23)
    return mark


def switch_face(scene, oven, other, time):
    """Slide the changed controls and door into the original microwave opening."""
    next_face = microwave(other).face
    scene.play(oven.face.animate.shift(LEFT * .16).set_opacity(0), run_time=time * .37)
    oven.face.become(next_face.copy().shift(LEFT * .17)).set_opacity(0)
    scene.play(Transform(oven.face, next_face), run_time=time * .63)


class S10SimilarChimes(SpokenScene):
    def construct(self):
        stage, _, person, _, oven, dish = kitchen(with_plate=True)
        self.add(stage, person, dish, oven)
        self.at("The learned response")
        mark = microwave_trial(self, False, strength=.78, length=2.40)
        self.at("sounds like the original cue")
        original = boxed_label("Original chime", color=CYAN, size=36,
                               fill_opacity=.29).move_to(pt(4.48, -2.54))
        self.play(FadeIn(original), FadeOut(mark), run_time=.52)
        self.at("A stranger's microwave")
        self.play(FadeOut(original), run_time=.24)
        switch_face(self, oven, True, .85)
        self.at("with a similar chime")
        mark = microwave_trial(self, True, strength=.78, length=2.28)
        self.at("This is stimulus generalization")
        self.play(FadeIn(general := appetite_label("Stimulus generalization", mark)), run_time=.64)
        self.at("When only your own chime")
        self.play(FadeOut(VGroup(general, mark)), FadeIn(scope_tag(size=28, color=TEXT)),
                  run_time=.29)
        switch_face(self, oven, False, .56)
        meal = food()
        mark = microwave_trial(self, False, meal=meal, length=1.42)
        self.at("you can learn to respond")
        self.play(FadeOut(VGroup(meal, mark)), run_time=.24)
        switch_face(self, oven, True, .48)
        self.play(Create(call := chime(other=True)), run_time=.42)
        self.at("selectively")
        self.play(FadeOut(call), FadeIn(mark := hunger(.19), scale=1.38), run_time=.63)
        self.at("That's stimulus discrimination")
        self.play(FadeIn(appetite_label("Stimulus discrimination", mark)), run_time=.58)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        stage, fan_picture, person, head, oven, dish = kitchen(with_plate=True)
        self.add(stage, person, oven, dish)
        self.at("Back at the counter")
        self.play(FadeIn(fan_picture, shift=LEFT * .19), run_time=.71)
        self.at("fan is still humming")
        sound = hum()
        self.play(fan_turn(fan_picture), Create(sound), run_time=.70)
        self.play(FadeIn(mark := attention(.79)), orient(head, 12, .95), run_time=.95)
        self.at("As the harmless hum repeats")
        self.play(Indicate(sound, color=AMBER, scale_factor=1.07),
                  Transform(mark, attention(.49)), orient(head, 6, 1.38), run_time=1.38)
        self.at("give it less attention")
        self.play(FadeOut(mark, scale=.75), run_time=1.34)
        self.at("The chime draws")
        self.play(Create(call := chime()), run_time=.70)
        self.play(FadeIn(hunger(), scale=.62), FadeOut(call), run_time=.91)
        self.at("become a cue")
        self.play(Create(call := chime()), run_time=.78)
        self.play(FadeOut(call), run_time=.47)
        self.at("ready for food")
        self.play(FadeIn(food(), shift=LEFT * .46), run_time=.76)
        self.finish()


class S12End(EndCard):
    LINE = "Harmless repetition weakens responses, and predictive pairings build new ones."
