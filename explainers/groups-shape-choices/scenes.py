"""Why Groups Pull Your Choices, a schematic of one student's decisions."""

from bp_parts import *
from bp_style import EndCard

# GOLD individual/senses, BLUE peers, GREEN direct evidence/helpful norms,
# TEAL informational clues, RED fitting-in pressure/errors, TEXT/GREY equipment.
SLATE = "#29384A"
PANEL = "#223042"
PAPER = "#E8EAF0"
INK = "#1A2533"
LESSON_TITLE = "How Groups Shape Individual Choices"
FILM_TITLE = "Why Groups Pull Your Choices"
CONTROL_ERRORS = 0.7
GROUP_ERRORS = 36.8
STUDENTS, NO_ERRORS = 123, 29
SOME_ERRORS = STUDENTS - NO_ERRORS
QUESTION = "Most answers: wrong or right?"


def p(x, y):
    return np.array([x, y, 0.0])


def plate(x, y, w, h, fill=PANEL, edge=None, radius=0.22):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, fill_color=fill, fill_opacity=1,
        stroke_color=edge or fill, stroke_width=2.5 if edge else 0,
    ).move_to(p(x, y))


def path(points, color, width=4):
    return VMobject(stroke_color=color, stroke_width=width).set_points_smoothly([p(*xy) for xy in points])


def heading(words, color=TEXT):
    return fit_text(words, size=36, color=color, max_w=10.7).move_to(p(-0.25, 3.27))


def stage_floor():
    return Polygon(p(-6.45, -2.83), p(6.45, -2.83), p(5.45, -0.66), p(-5.45, -0.66),
                   fill_color=SLATE, fill_opacity=1, stroke_width=0).set_z_index(-2)


def figure(x, y, color=BLUE, seated=False, scale=1):
    head = Dot(p(0, 0.65), radius=0.24, color=color)
    shirt = plate(0, 0.12, 0.70, 0.66, color, radius=0.24)
    if seated:
        legs = VGroup(Line(p(0.09, -0.14), p(0.53, -0.3)),
                      Line(p(0.53, -0.3), p(0.53, -0.56)))
        chair = VGroup(Line(p(-0.44, 0.18), p(-0.44, -0.57)),
                       Line(p(-0.44, -0.27), p(0.13, -0.27)),
                       Line(p(0.13, -0.27), p(0.13, -0.57))).set_stroke(GREY, 4)
    else:
        legs = VGroup(Line(p(-0.12, -0.14), p(-0.23, -0.65)),
                      Line(p(0.12, -0.14), p(0.27, -0.65)))
        chair = VGroup()
    legs.set_stroke(color, 7)
    person = VGroup(chair, legs, shirt, head)
    person.head = head
    return person.scale(scale).shift(p(x, y))


def classroom_people(five=True):
    seats = [(-5.55, 0.83), (-4.38, 0.92), (-3.19, 0.82), (-5.3, -0.62), (-4.05, -0.69)]
    if not five:
        seats = [(-5.55, 0.83), (-4.38, 0.92), (-3.19, 0.82)]
    return VGroup(*(figure(x, y, seated=True) for x, y in seats))


def student():
    return figure(-2.56, -1.79, GOLD, seated=True, scale=1.29)


def line_card(matched=False):
    board = plate(2.72, 0.20, 6.10, 5.25, PAPER, edge=GREY, radius=0.26)
    target_title = T("Target", 29, INK, weight=BOLD).move_to(p(0.97, 1.8))
    target = Line(p(0.97, -1.04), p(0.97, 0.78), color=INK, stroke_width=9)
    rule = Line(p(2.13, -1.62), p(2.13, 2.04), color=GREY, stroke_width=2)
    comps = VGroup()
    for letter, x, h in [("A", 3.02, 1.04), ("B", 4.00, 1.82), ("C", 4.98, 2.44)]:
        col = "#3A7533" if matched and letter == "B" else INK
        line = Line(p(x, -1.04), p(x, -1.04 + h), color=col, stroke_width=9)
        letter = T(letter, 32, col, weight=BOLD).move_to(p(x, -1.67))
        comps.add(VGroup(line, letter))
    card = VGroup(board, target_title, target, rule, comps)
    card.comparisons = comps
    return card


def speech_bundle(count):
    # Adjacent trails leave the group and meet at A, on the line side of the letter.
    return VGroup(*(path([(-2.49 + 0.16 * i, 1.73 - 0.20 * i),
                          (-1.42, 1.89 - 0.12 * i), (0.08, 1.20 + 0.07 * i),
                          (1.91, 0.66 + 0.035 * i), (2.92, 0.02 + 0.05 * i)], BLUE, 3.7)
                    for i in range(count)))


def lunch_people():
    return VGroup(*(figure(x, y, scale=1.08) for x, y in
                    [(-4.8, -1.05), (-3.18, -0.68), (-1.56, -0.31), (0.06, 0.06), (1.68, 0.43)]))


def lunch_counter():
    return VGroup(plate(4.48, 0.39, 2.85, 2.46, SLATE, edge=GREY),
                  Line(p(3.12, 1.22), p(5.84, 1.22), color=GREY, stroke_width=4),
                  plate(4.46, 1.75, 1.62, 0.25, GREY, radius=0.08))


def quiet_waves(strength):
    return VGroup(*(Arc(radius=r, start_angle=-0.48, angle=0.96, arc_center=p(2.01, 2.06),
                        color=BLUE, stroke_width=13)
                    for r in ([0.34, 0.67, 1.02] if strength == 3 else [0.34])))


class S00Hook(SpokenScene):
    def construct(self):
        floor, people, learner, card = stage_floor(), classroom_people(), student(), line_card(matched=True)
        self.add(floor, people, learner, card, scope_tag(size=28, color=TEXT))
        arcs = speech_bundle(5)
        self.at("classmates name")
        self.play(LaggedStart(*(Create(arc) for arc in arcs), lag_ratio=0.24), run_time=2.4)
        question = T("?", 75, RED, weight=BOLD).move_to(p(-1.48, -0.43))
        self.at("why can a crowd")
        self.play(GrowFromCenter(question), run_time=1.11)
        self.at("spoken answer")
        look = path([(-1.98, -1.04), (-0.82, -1.34), (0.78, -1.08)], GREEN, 4)
        self.play(Create(look), run_time=1.7)
        self.at("school cafeteria")
        line, counter_top = lunch_people(), lunch_counter()
        queue_step = p(0.25, 0.075)
        line.shift(-queue_step)
        self.play(FadeOut(card), FadeOut(arcs), FadeOut(question), FadeOut(look), run_time=0.48)
        self.play(ReplacementTransform(people, line), FadeIn(counter_top),
                  learner.animate.scale(0.9).shift(LEFT * 3.5 + DOWN * 0.45), run_time=1.55)
        self.at("quiet down")
        waves = quiet_waves(3)
        self.play(LaggedStart(*(Create(w) for w in waves), lag_ratio=0.3), run_time=0.68)
        self.play(FadeOut(waves[2], scale=0.69), FadeOut(waves[1], scale=0.82), run_time=1.43)
        self.at("invisible steers crowds")
        lane = path([(-5.32, -2.23), (-2.5, -1.88), (0.7, -0.98), (2.72, -0.51)], GREEN, 5)
        self.play(Create(lane), FadeOut(waves[0]),
                  LaggedStart(*(f.animate.shift(queue_step) for f in reversed(line)), lag_ratio=0.27),
                  run_time=2.12)
        self.play(FadeOut(learner), FadeOut(lane), run_time=0.65)
        self.finish()


class S01Title(TitleCard):
    LESSON = LESSON_TITLE
    TITLE = FILM_TITLE

    def construct(self):
        self.add(stage_floor(), lunch_people(), lunch_counter(), scope_tag(size=28, color=TEXT))
        panel = plate(-0.2, 2.80, 11.85, 1.55, BG, edge=SLATE)
        title = fit_text(self.TITLE, size=50, font=TITLE_FONT, max_w=11.0).move_to(p(-0.20, 3.10))
        lesson = T(self.LESSON, 28, TEXT).move_to(p(-0.20, 2.48))
        self.play(FadeIn(panel), run_time=0.25)
        self.play(FadeIn(title, shift=UP * 0.12), FadeIn(lesson), run_time=0.32)
        self.wait(0.85)
        self.play(FadeOut(title), FadeOut(lesson), run_time=0.25)
        self.play(FadeOut(panel), run_time=0.25)


def books():
    covers = VGroup()
    for x, y, w, col in [(-3.6, -1.32, 3.47, "#4D7842"), (-3.5, -0.57, 3.1, "#669454"),
                          (-3.74, 0.17, 2.75, GREEN)]:
        covers.add(VGroup(plate(x, y, w, 0.63, col, radius=0.10),
                          Line(p(x - w / 2 + 0.23, y - 0.13), p(x + w / 2 - 0.23, y - 0.13),
                               color=PAPER, stroke_width=3)))
    return covers


def safety_gate():
    posts = VGroup(*(plate(x, 0.17, 0.25, 2.45, GREY, radius=0.09) for x in [2.35, 3.95]))
    board = plate(3.15, 0.84, 2.04, 0.56, RED, radius=0.10)
    stripes = VGroup(*(Line(p(x, 0.64), p(x + 0.31, 1.04), color=INK, stroke_width=5)
                       for x in [2.34, 2.99, 3.64]))
    return VGroup(posts, board, stripes)


class S02GroupNorms(SpokenScene):
    def construct(self):
        floor, line, register = stage_floor(), lunch_people(), lunch_counter()
        self.add(floor, line, register, scope_tag(size=28, color=TEXT))
        self.at("unwritten shared rule")
        self.play(LaggedStart(*(f.animate.shift(p(0.30, 0.085)) for f in reversed(line)), lag_ratio=0.25),
                  run_time=2.65)
        norm = heading("group norm", BLUE)
        self.at("group norm")
        self.play(FadeIn(norm), run_time=0.52)
        self.at("rules can guide choices")
        panels = TwoPanel("helpful norm", "unhelpful norm", colors=(GREEN, RED),
                          top=2.54, bottom=-2.28, size=32)
        panels.left_frame.set_fill(PANEL, opacity=1)
        panels.right_frame.set_fill(PANEL, opacity=1)
        stack, gate = books(), safety_gate()
        self.play(FadeOut(line), FadeOut(register), Create(panels.left_frame), run_time=0.57)
        self.play(LaggedStart(*(FadeIn(b, shift=UP * 0.21) for b in stack), lag_ratio=0.28), run_time=1.1)
        self.at("or unhelpful ways")
        self.play(Create(panels.right_frame), FadeIn(gate), run_time=1.2)
        friends = VGroup(figure(-5.68, 0.55, scale=0.75), figure(-1.39, 0.43, scale=0.75))
        self.at("friends studying together")
        self.play(FadeIn(friends), run_time=0.62)
        self.at("a helpful norm")
        self.play(FadeIn(panels.left_head), run_time=0.54)
        runners = VGroup(*(figure(x, -1.69, scale=0.47) for x in [0.87, 1.46, 2.05]))
        self.at("a crowd rushing")
        self.play(FadeIn(runners), run_time=0.70)
        self.at("past a safety check")
        self.play(LaggedStart(*(f.animate.shift(RIGHT * 3.50) for f in reversed(runners)),
                              lag_ratio=0.29), run_time=1.92, rate_func=linear)
        self.at("an unhelpful one")
        self.play(FadeIn(panels.right_head), run_time=0.52)
        self.finish()


def brain_shape():
    outline = path([(0.8, -2.26), (-0.18, -1.79), (-0.13, -0.88), (-0.9, -0.32),
                    (-1.22, 0.6), (-0.78, 1.63), (0.12, 2.25), (1.40, 2.55), (2.83, 2.36),
                    (3.98, 1.67), (4.51, 0.76), (4.53, -0.17), (4.04, -0.99), (3.21, -1.38),
                    (2.16, -1.45), (1.58, -1.88), (0.8, -2.26)], GOLD, 4)
    outline.set_fill(SLATE, opacity=1)
    return outline


def sensory_organs():
    eye = VGroup(
        ArcBetweenPoints(p(-5.07, 1.1), p(-3.23, 1.1), angle=-1.4, color=GOLD, stroke_width=5),
        ArcBetweenPoints(p(-5.07, 1.1), p(-3.23, 1.1), angle=1.4, color=GOLD, stroke_width=5),
        Circle(radius=0.29, color=GOLD, stroke_width=4).move_to(p(-4.15, 1.1)),
    )
    ear = path([(-4.76, -1.24), (-4.84, -0.60), (-4.44, -0.33), (-3.94, -0.44), (-3.73, -0.90),
                (-3.92, -1.28), (-4.15, -1.6), (-4.26, -1.95), (-4.61, -2.02), (-4.7, -1.73),
                (-4.40, -1.40), (-4.23, -1.02), (-4.44, -0.83)], GOLD, 5)
    return eye, ear


def signal_trip(scene, route, color, duration, count=3):
    signals = VGroup(*(Dot(route.get_start(), radius=0.105, color=color) for _ in range(count)))
    scene.play(LaggedStart(*(Succession(MoveAlongPath(dot, route, rate_func=linear),
                                        FadeOut(dot, run_time=0.18)) for dot in signals),
                            lag_ratio=0.23), run_time=duration)
    scene.remove(*signals)


class S03SensesToBrain(SpokenScene):
    def construct(self):
        learner = student()
        self.add(learner, scope_tag(size=28, color=TEXT))
        brain = brain_shape()
        self.at("your nervous system")
        self.play(ReplacementTransform(learner.head.copy(), brain), FadeOut(learner), run_time=1.58)
        eye, ear = sensory_organs()
        self.at("those scenes into choices")
        eye_cell = plate(-4.37, 1.12, 3.07, 1.45, SLATE, edge=GOLD)
        ear_cell = plate(-4.37, -1.17, 3.07, 2.14, SLATE, edge=GOLD)
        self.play(FadeIn(eye_cell), Create(eye), run_time=1.55)
        self.at("parts of your eyes")
        self.play(FadeIn(ear_cell), Create(ear), run_time=1.27)
        receptors = VGroup(Dot(p(-4.15, 1.10), radius=0.105, color=GOLD),
                           Dot(p(-4.43, -0.88), radius=0.105, color=GOLD))
        receptor_label = T("sensory receptors", 31, GOLD).move_to(p(-4.44, 2.43))
        receptor_patch = VGroup(Circle(radius=0.35, color=GOLD, stroke_width=5).move_to(receptors[0]),
                                Circle(radius=0.27, color=GOLD, stroke_width=5).move_to(receptors[1]))
        self.at("called sensory receptors")
        self.play(FadeIn(receptors), Create(receptor_patch), run_time=0.50)
        self.play(FadeIn(receptor_label), run_time=0.52)
        light = VGroup(*(Line(p(-6.47, y + 0.18), p(-5.27, 1.10 + (y - 1.1) * 0.4),
                              color=GOLD, stroke_width=13) for y in [0.53, 1.10, 1.67]))
        sound = VGroup(*(Arc(radius=r, start_angle=-0.75, angle=1.5, arc_center=p(-6.20, -1.12),
                             color=GOLD, stroke_width=12) for r in [0.32, 0.63, 0.98]))
        self.at("light and sound")
        self.play(LaggedStart(Create(light), Create(sound), lag_ratio=0.45), run_time=2.12)
        nerves = VGroup(
            path([(-3.22, 1.10), (-2.51, 0.98), (-1.85, 0.30), (-0.55, 0.24)], GOLD, 8),
            path([(-3.79, -1.08), (-2.74, -1.13), (-1.80, -0.52), (-0.47, -0.38)], GOLD, 8),
        )
        self.at("nerves carry them")
        self.play(Create(nerves), FadeOut(light), FadeOut(sound), run_time=0.67)
        self.play(AnimationGroup(*(MoveAlongPath(Dot(n.get_start(), radius=0.25, color=GOLD, z_index=2),
                                                   n, remover=True) for n in nerves)), run_time=1.61)
        self.at("brain weighs")
        self.play(FadeOut(nerves), FadeOut(receptor_label), FadeOut(receptor_patch),
                  FadeOut(eye_cell), FadeOut(ear_cell), run_time=0.43)
        streams = []
        stream_edge = 1.48 + 3.85 / 2
        for words, col, y, width in [("direct observations", GREEN, 1.38, 3.85),
                                     ("social cues", BLUE, 0.48, 3.40),
                                     ("stored memories", TEXT, -0.43, 3.40)]:
            backing = plate(stream_edge - width / 2, y, width, 0.70, "#364A61", radius=0.13)
            label = T(words, 28, col).move_to(backing)
            route = CubicBezier(p(stream_edge + 0.15, y), p(3.84, y), p(3.97, 0.02), p(4.1, 0.02),
                                color=col, stroke_width=5)
            streams.append((label, route, backing))
        self.at("weighs what you see")
        self.play(FadeIn(streams[0][2]), FadeIn(streams[0][0]), Create(streams[0][1]), run_time=0.78)
        self.at("social cues from others")
        self.play(FadeIn(streams[1][2]), FadeIn(streams[1][0]), Create(streams[1][1]), run_time=0.64)
        signal_trip(self, streams[1][1], BLUE, 1.6, count=2)
        self.at("and memories")
        self.play(FadeIn(streams[2][2]), FadeIn(streams[2][0]), Create(streams[2][1]), run_time=0.6)
        self.at("guiding your choice")
        arrow = Arrow(p(4.59, 0.02), p(6.37, 0.02), color=GOLD, buff=0.06, stroke_width=11)
        output = plate(5.60, 0.02, 1.74, 1.10, "#614D2B", radius=0.22)
        self.play(FadeIn(output, shift=RIGHT * 0.14), GrowArrow(arrow), run_time=1.02)
        self.finish()


def trail():
    return VGroup(
        path([(-5.1, -2.38), (-3.42, -1.63), (-1.33, -0.54), (1.40, 0.70), (4.9, 2.45)], SLATE, 64),
        path([(-1.33, -0.54), (1.45, -0.91), (3.22, -1.58), (5.08, -2.14)], SLATE, 64),
    )


def ruler_scene():
    case = plate(1.18, 0.57, 9.33, 1.19, PAPER, edge=GREY)
    ticks = VGroup(*(Line(p(x, 0.06), p(x, 0.57 if i % 5 == 0 else 0.38), color=INK, stroke_width=3)
                     for i, x in enumerate(np.linspace(-3.12, 5.48, 31))))
    true_mark = Line(p(3.47, 0.2), p(3.47, 0.95), color="#3A7533", stroke_width=10)
    return VGroup(case, ticks, true_mark)


def ruler_people():
    peers = VGroup(*(figure(x, -1.94, scale=0.88) for x in [-4.91, -3.86, -2.83]))
    learner = figure(0.42, -1.93, GOLD, scale=1.1)
    return peers, learner


class S04TwoInfluences(SpokenScene):
    def construct(self):
        floor = stage_floor()
        learner = student()
        crowd = classroom_people(five=False)
        self.add(floor, learner, crowd, scope_tag(size=28, color=TEXT))
        self.at("changing your answer")
        signals = VGroup(*(path([(x, 0.64), (x + 0.37, 0.37), (-2.08, -0.68)], BLUE, 4)
                           for x in [-5.08, -3.96, -2.80]))
        peer_answer = plate(3.70, 1.38, 3.83, 0.87, BLUE, radius=0.18)
        own_answer = plate(3.70, -1.07, 2.13, 0.87, GOLD, radius=0.18)
        self.play(FadeIn(own_answer), run_time=0.48)
        self.play(FadeIn(peer_answer), run_time=0.60)
        self.at("match a group")
        self.play(LaggedStart(*(Create(s) for s in signals), lag_ratio=0.22),
                  own_answer.animate.stretch_to_fit_width(peer_answer.width).set_fill(BLUE),
                  run_time=1.40)
        label = heading("conformity")
        self.at("is conformity")
        self.play(FadeIn(label), FadeOut(signals), run_time=0.69)
        self.at("unmarked trail fork")
        fork = trail()
        walkers = VGroup(*(figure(x, y, scale=0.76) for x, y in [(-2.8, -0.79), (-1.59, -0.19), (-0.39, 0.42)]))
        hiker = figure(-4.62, -1.75, GOLD, scale=1.04)
        self.play(FadeOut(crowd), FadeOut(learner), FadeOut(floor), FadeOut(peer_answer), FadeOut(own_answer), run_time=0.32)
        self.play(FadeIn(fork), FadeIn(walkers), FadeIn(hiker), run_time=0.68)
        self.at("following walkers")
        self.play(LaggedStart(*(w.animate.shift(p(1.74, 0.84)) for w in reversed(walkers)),
                              lag_ratio=0.18), run_time=1.12)
        clue = Arrow(p(-2.65, -1.81), p(1.73, 0.12), color=TEAL, stroke_width=9, buff=0.09)
        info_label = caption("informational influence", 34, TEAL, y=-3.24)
        self.at("informational influence")
        self.play(GrowArrow(clue), run_time=0.52)
        self.play(FadeIn(info_label), run_time=0.55)
        self.at("using others for clues")
        self.play(hiker.animate.shift(p(2.27, 1.11)), run_time=1.82)
        self.at("agreeing with peers")
        self.play(FadeOut(fork), FadeOut(walkers), FadeOut(hiker), FadeOut(clue), FadeOut(info_label),
                  run_time=0.42)
        ruler = ruler_scene()
        peers, learner = ruler_people()
        self.play(FadeIn(ruler), FadeIn(peers), FadeIn(learner), run_time=0.70)
        self.at("wrong ruler mark")
        wrong = Line(p(-0.56, 0.19), p(-0.56, 0.94), color=RED, stroke_width=10)
        points = VGroup(*(Arrow(p(x + 0.43, -0.88), p(-0.58, -0.08), color=BLUE,
                                buff=0.06, stroke_width=4, max_tip_length_to_length_ratio=0.08)
                          for x in [-4.91, -3.86, -2.83]))
        self.play(LaggedStart(*(GrowArrow(a) for a in points), FadeIn(wrong), lag_ratio=0.15),
                  run_time=1.25)
        self.at("just to fit in")
        pressure = path([(-2.27, -1.33), (-1.35, -1.57), (-0.48, -1.45), (-0.22, -1.02)], RED, 8)
        spoken = chip("spoken: wrong mark", RED, 31).move_to(p(-0.4, 2.02))
        self.play(Create(pressure), run_time=0.75)
        self.play(FadeIn(spoken, shift=LEFT * 0.6), run_time=0.51)
        normative = caption("normative influence", 34, RED, y=-3.24)
        self.at("normative influence")
        self.play(FadeIn(normative), run_time=0.56)
        self.at("out loud need")
        private = chip("private: true mark", GREEN, 31).move_to(p(4.0, 2.02))
        self.play(FadeIn(private), run_time=0.67)
        self.at("private belief")
        self.play(Indicate(ruler[2], color=GREEN, scale_factor=1.10), run_time=0.86)
        self.finish()


def solo_desk():
    learner = figure(3.26, -0.43, GOLD, seated=True, scale=1.60)
    top = plate(4.52, -0.42, 2.77, 0.21, GREY, radius=0.07)
    legs = VGroup(*(plate(x, -1.08, 0.13, 1.25, GREY, radius=0.06) for x in [3.80, 5.65]))
    page = Polygon(p(3.76, -0.30), p(5.08, -0.30), p(5.40, 0.25), p(4.09, 0.25),
                   fill_color=PAPER, fill_opacity=1, stroke_width=0)
    return VGroup(learner, legs, top, page)


class S05GuidingAndAsch(SpokenScene):
    def construct(self):
        ruler = ruler_scene()
        peers, learner = ruler_people()
        self.add(ruler, peers, learner, scope_tag(size=28, color=TEXT))
        takeaway = heading("clues or fitting in")
        self.at("groups pull choices")
        self.play(FadeIn(takeaway), run_time=0.75)
        self.at("social cues")
        cue_marks = VGroup(*(Dot(p(x, -0.53), radius=0.15, color=BLUE) for x in [-4.91, -3.86, -2.83]))
        self.play(LaggedStart(*(GrowFromCenter(mark) for mark in cue_marks), lag_ratio=0.42),
                  run_time=1.12)
        self.at("either for clues")
        evidence, belonging = chip("clues", TEAL, 30), chip("fit in", RED, 30)
        evidence.move_to(p(3.46, 1.96))
        belonging.move_to(p(-0.56, 1.96))
        self.play(FadeIn(evidence), run_time=0.72)
        self.at("to fit in")
        self.play(FadeIn(belonging), run_time=0.67)
        self.at("in 1956")
        floor, card, seats, focal = stage_floor(), line_card(), classroom_people(five=False), student()
        self.play(FadeOut(ruler), FadeOut(takeaway), FadeOut(evidence), FadeOut(belonging), FadeOut(cue_marks), run_time=0.48)
        self.play(ReplacementTransform(peers, seats), ReplacementTransform(learner, focal),
                  FadeIn(floor), FadeIn(card), run_time=1.33)
        self.at("solomon ash tested")
        title = heading("Asch 1956")
        self.play(FadeIn(title), run_time=0.64)
        self.at("unanimous pressure")
        pressure_band = plate(-4.39, 0.96, 3.56, 2.09, "#354E64").set_z_index(-1)
        self.play(FadeIn(pressure_band), run_time=0.62)
        self.at("where everyone agrees")
        arcs = speech_bundle(4)
        self.play(LaggedStart(*(Create(s) for s in arcs[:2]), lag_ratio=0.35), run_time=1.24)
        self.at("obvious lines")
        matches = VGroup(*(plate(x, -0.13, 0.70, 2.27, "#A9D39C", radius=0.14)
                           for x in (0.97, 4.00)))
        card[2].set_z_index(2)
        card.comparisons[1][0].set_z_index(2)
        self.play(FadeIn(matches), run_time=0.56)
        self.play(FadeOut(matches), run_time=0.61)
        self.at("12 critical trials")
        confed = T("confederates", 29, BLUE).move_to(p(-4.46, 2.44))
        repeated_answer = plate(3.02, -0.03, 1.16, 2.73, "#79ACBF", radius=0.16)
        card.comparisons[0][0].set_z_index(2)
        arcs.set_z_index(3)
        self.play(FadeIn(repeated_answer), Create(arcs[2]), run_time=1.23)
        self.at("called confederates")
        self.play(FadeIn(confed), run_time=0.50)
        self.at("all named the same")
        turn = plate(-2.50, -1.71, 1.75, 1.92, "#735B32", radius=0.25).set_z_index(-1)
        self.play(FadeIn(turn), run_time=0.61)
        self.play(FadeOut(turn), Create(arcs[3]), run_time=0.96)
        self.at("the control group")
        desk = solo_desk()
        self.play(FadeOut(card), FadeOut(arcs), FadeOut(pressure_band), FadeOut(repeated_answer), run_time=0.40)
        self.play(FadeIn(desk), run_time=0.55)
        control = T("control group", 32, GOLD).move_to(p(4.35, 2.04))
        self.play(FadeIn(control), run_time=0.55)
        self.at("wrote answers privately")
        mark = path([(4.13, -0.02), (4.52, -0.02), (4.90, -0.02)], INK, 4)
        pencil = Line(p(4.13, -0.02), p(3.97, 0.43), color=GOLD, stroke_width=6)
        self.add(pencil)
        self.play(Create(mark), pencil.animate.shift(RIGHT * 0.77), run_time=1.77)
        self.finish()


def trial_chart():
    return Plot(box=(-5.19, 5.95, -2.21, 2.52), xr=(0, 11.14), yr=(0, 100),
                yticks=[(0, "0%"), (100, "100%")], size=28, color=TEXT)


def bar_segment(chart, x, width, low, high, color):
    bottom, top = chart.pt(x, low), chart.pt(x, high)
    return Rectangle(width=width, height=top[1] - bottom[1], fill_color=color, fill_opacity=1,
                     stroke_width=0).move_to((bottom + top) * 0.5)


def control_bar(chart):
    x, width = 2.21, 1.54
    well = bar_segment(chart, x, width, 0, 100, SLATE)
    errors = bar_segment(chart, x, width, 0, CONTROL_ERRORS, RED)
    number = T("0.7% wrong", 29, TEXT).move_to(p(-2.98, -1.63))
    name = T("Control", 29, TEXT).move_to(p(-2.98, -2.91))
    return well, errors, number, name


def trial_backdrop():
    return plate(-0.06, 0.15, 12.70, 5.49, fill="#202C3B").set_z_index(-2)


def pressure_bar(chart):
    x, width = 5.85, 2.62
    well = bar_segment(chart, x, width, 0, 100, SLATE)
    errors = bar_segment(chart, x, width, 0, GROUP_ERRORS, RED)
    correct = bar_segment(chart, x, width, GROUP_ERRORS, 100, GREEN)
    label = T("Unanimous pressure", 29, TEXT).move_to(p(0.66, -2.91))
    number = T("36.8% errors", 31, RED).move_to(p(3.91, -1.62))
    return well, errors, correct, label, number


def influence_chips():
    return (chip("clues", TEAL, 31).move_to(p(3.92, 1.86)),
            chip("fitting in", RED, 31).move_to(p(3.92, 0.79)))


def prediction_card():
    q = question_card(QUESTION, y=3.30, size=38, max_w=11.1, color=GOLD)
    q.question.move_to(p(-0.25, 3.30))
    wrong = chip("mostly wrong", RED, 34, pad=0.34, fill_opacity=0).move_to(p(2.81, 0.88))
    right = chip("mostly right", GREEN, 34, pad=0.34, fill_opacity=0).move_to(p(2.81, -0.57))
    for choice in (wrong, right):
        choice[0].set_stroke(width=6)
    return q, wrong, right


class S06Predict(SpokenScene):
    def construct(self):
        chart = trial_chart()
        outer = trial_backdrop()
        descriptor = heading("Critical-trial errors")
        desk = solo_desk()
        self.add(outer, chart, desk, descriptor)
        name = T("37 control students", 31, GOLD).move_to(p(3.60, 1.94))
        self.at("37 control students")
        self.play(FadeIn(name), run_time=0.74)
        well, errors, number, control = control_bar(chart)
        self.at("0 .7")
        self.play(FadeOut(desk), FadeOut(name), FadeIn(well), run_time=0.64)
        self.play(FadeIn(errors), FadeIn(number), FadeIn(control), run_time=0.73)
        self.at("12 trials")
        trials = T("12 critical trials", 30, TEXT).move_to(p(-2.98, 1.71))
        self.play(FadeIn(trials), run_time=0.65)
        self.at("the match was easy")
        card = line_card(matched=True)
        card.comparisons[1][0].set_stroke(width=13)
        card_picture = VGroup(card[0], card[2], card.comparisons[1][0])
        card_picture.scale(0.52).move_to(p(2.80, 0.14))
        self.play(FadeIn(card_picture), run_time=0.45)
        self.at("with group pressure")
        q, wrong, right = prediction_card()
        self.play(FadeOut(card_picture), FadeOut(trials), swap(descriptor, q, run_time=0.74),
                  run_time=0.74)
        wrong.shift(LEFT * 0.94)
        right.shift(LEFT * 0.94)
        self.at("answers wrong")
        self.play(FadeIn(wrong, shift=UP * 0.16), run_time=0.61)
        self.at("or still right")
        self.play(FadeIn(right, shift=UP * 0.45), run_time=0.77)
        self.play(wrong.animate.shift(RIGHT * 0.94), right.animate.shift(RIGHT * 0.94),
                  rate_func=linear, run_time=1.33)
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        chart = trial_chart()
        self.add(trial_backdrop(), chart, *control_bar(chart), *prediction_card())
        self.wait(4.5)


class S08Reveal(SpokenScene):
    def construct(self):
        chart = trial_chart()
        q, wrong, right = prediction_card()
        self.add(trial_backdrop(), chart, *control_bar(chart), q, wrong, right)
        self.at("most were still right")
        self.play(right[0].animate.set_fill("#31583D", opacity=1), FadeOut(wrong),
                  rate_func=linear, run_time=0.40)
        self.at("with unanimous pressure")
        x, width = 5.85, 2.62
        well, _, correct, group, number = pressure_bar(chart)
        self.play(FadeOut(right), swap(q, heading("Critical-trial errors"), run_time=0.62),
                  run_time=0.62)
        self.play(FadeIn(well), FadeIn(group), run_time=0.75)
        rate = ValueTracker(0.015)
        errors = always_redraw(lambda: bar_segment(chart, x, width, 0, rate.get_value(), RED))
        self.at("36 .8")
        self.add(errors)
        self.play(rate.animate.set_value(GROUP_ERRORS), rate_func=linear, run_time=1.82)
        self.play(FadeIn(number), run_time=0.47)
        self.at("below 50")
        half = chart.hline(50, color=TEXT)
        half_label = T("50% halfway", 29, TEXT).move_to(p(3.91, 0.49))
        comparison = boxed_label("36.8% < 50%", color=GOLD, size=34,
                                 box=(3.50, 1.06), min_size=28,
                                 fill_opacity=0.29).move_to(p(3.93, 1.63))
        self.play(Create(half), FadeIn(half_label), FadeIn(comparison), run_time=0.83)
        self.at("more answers were right")
        self.play(GrowFromEdge(correct, DOWN), run_time=1.98)
        self.bring_to_front(half)
        self.at("both influences can act")
        self.play(FadeOut(comparison), FadeOut(half_label), run_time=0.41)
        clues, fitting = influence_chips()
        self.play(LaggedStart(FadeIn(clues, shift=LEFT * 0.2), FadeIn(fitting, shift=LEFT * 0.2),
                              lag_ratio=0.67), run_time=1.58)
        self.finish()


def student_grid():
    return VGroup(*(Dot(p(-5.91 + 0.53 * (i % 12), 2.31 - 0.45 * (i // 12)),
                        radius=0.166, color=GOLD) for i in range(STUDENTS)))


def grid_panel():
    return plate(-2.99, 0.12, 6.76, 5.46, SLATE).set_z_index(-2)


def error_rings(grid):
    return VGroup(*(Circle(radius=0.204, color=RED, stroke_width=3.1).move_to(d)
                    for d in grid[NO_ERRORS:]))


def formula_piece(words, x, y, color=TEXT):
    return M(words, 34, color).move_to(p(x, y))


class S09IndividualSpread(SpokenScene):
    def construct(self):
        chart = trial_chart()
        old_background = trial_backdrop()
        old = VGroup(chart, *control_bar(chart), *pressure_bar(chart),
                     chart.hline(50, color=TEXT), heading("Critical-trial errors"), *influence_chips())
        self.add(old_background, old)
        panel, grid = grid_panel(), student_grid()
        title = heading("One dot per student")
        self.at("count students instead")
        self.play(FadeOut(old), run_time=0.26)
        self.play(ReplacementTransform(old_background, panel), GrowFromCenter(grid[0]), FadeIn(title), run_time=0.50)
        self.at("123 male")
        rows = [grid[1:12], *(grid[i:i + 12] for i in range(12, STUDENTS, 12))]
        self.play(LaggedStart(*(FadeIn(row, shift=UP * 0.11) for row in rows), lag_ratio=0.19), run_time=2.35)
        total = T("123 students", 37, GOLD).move_to(p(3.24, 1.88))
        self.play(FadeIn(total), run_time=0.51)
        self.at("made zero errors")
        first = grid[:NO_ERRORS]
        selected = VGroup(plate(-3.00, 2.08, 6.30, 0.87, "#38523C", radius=0.13),
                          plate(-4.85, 1.41, 2.60, 0.43, "#38523C", radius=0.13)).set_z_index(-1)
        self.play(FadeIn(selected), LaggedStart(*(d.animate.set_color(GREEN) for d in first),
                                               lag_ratio=0.042), run_time=1.50)
        zero = T("Zero critical-trial errors", 29, GREEN).move_to(p(3.24, 0.89))
        self.play(FadeIn(zero), run_time=0.54)
        self.at("29 divided by")
        calc = plate(3.34, -0.19, 5.33, 1.05, "#2F423B").set_z_index(-1)
        numerator = formula_piece(str(NO_ERRORS), 1.34, -0.19, GREEN)
        self.play(FadeIn(calc), FadeIn(numerator, shift=UP * 0.12), run_time=0.69)
        self.at("123 is about 24%")
        divisor = formula_piece(f"/ {STUDENTS}", 2.82, -0.19)
        self.play(FadeIn(divisor), calc.animate.set_fill("#394746"), run_time=0.73)
        self.at("about 24%")
        zero_result = formula_piece(f"≈ {NO_ERRORS / STUDENTS:.0%}", 4.72, -0.19, GREEN)
        self.play(FadeIn(zero_result, shift=UP * 0.14), calc.animate.set_fill("#364B38"), run_time=0.30)
        self.at("subtract 29 from", lead=0)
        self.play(FadeOut(numerator), FadeOut(divisor), FadeOut(zero_result), FadeOut(zero),
                  calc.animate.set_fill("#3B3B49"), run_time=0.41)
        subtraction = formula_piece(str(STUDENTS), 1.46, -0.19)
        subtract = formula_piece(f"− {NO_ERRORS}", 2.87, -0.19, GREEN)
        self.play(FadeIn(subtraction, shift=UP * 0.18), run_time=0.56)
        self.at("29 from 123")
        self.play(FadeIn(subtract), FadeOut(selected), run_time=1.02)
        self.at("get 94")
        remainder = formula_piece(f"= {SOME_ERRORS}", 4.72, -0.19, RED)
        rings = error_rings(grid)
        self.play(AnimationGroup(
            FadeIn(remainder, run_time=0.35),
            LaggedStart(*(FadeIn(rings[i:i + 10]) for i in range(0, SOME_ERRORS, 10)),
                        lag_ratio=0.15, run_time=1.56),
        ))
        self.at("94 divided by")
        n = formula_piece(str(SOME_ERRORS), 1.34, -0.19, RED)
        self.play(FadeOut(subtraction), FadeOut(subtract), FadeOut(remainder),
                  calc.animate.set_fill("#50383E"), run_time=0.29)
        self.play(FadeIn(n), run_time=0.50)
        self.at("123 is about 76")
        d = formula_piece(f"/ {STUDENTS}", 2.82, -0.19)
        self.play(FadeIn(d), panel.animate.set_fill("#364B5D"), run_time=0.82)
        self.at("about 76")
        result = formula_piece(f"≈ {SOME_ERRORS / STUDENTS:.0%}", 4.72, -0.19, RED)
        self.play(FadeIn(result, shift=UP * 0.14), calc.animate.set_fill("#593D43"),
                  panel.animate.set_fill(SLATE), run_time=0.86)
        self.at("at least one error")
        once = T("One or more critical-trial errors", 28, RED).move_to(p(3.31, 0.90))
        self.play(FadeIn(once), run_time=0.59)
        self.finish()


def study_constellation():
    rng = np.random.default_rng(1956)
    points = VGroup()
    for i in range(133):
        row, col = divmod(i, 14)
        x = -5.81 + 0.45 * col + rng.uniform(-0.105, 0.105)
        y = 2.21 - 0.46 * row + rng.uniform(-0.105, 0.105)
        points.add(Dot(p(x, y), radius=0.10, color=BLUE))
    return points


class S10ScopeAndHandoff(SpokenScene):
    def construct(self):
        scope = scope_tag(size=28, color=TEXT)
        current_grid = student_grid()
        current_grid[:NO_ERRORS].set_color(GREEN)
        old_panel = grid_panel()
        rings = error_rings(current_grid)
        self.add(old_panel, current_grid, rings, scope)
        self.at("a review of")
        tray = plate(-2.95, 0.18, 6.78, 5.42, SLATE).set_z_index(-2)
        stars = study_constellation()
        self.play(ReplacementTransform(old_panel, tray), ReplacementTransform(current_grid, stars),
                  FadeOut(rings), run_time=0.90)
        self.at("133 studies")
        count = T("133 studies", 38, BLUE).move_to(p(3.07, 1.77))
        self.play(FadeIn(count), run_time=0.85)
        self.at("17 countries")
        countries = T("17 countries", 38, BLUE).move_to(p(3.07, 0.95))
        self.play(FadeIn(countries), run_time=0.80)
        self.at("found a pull")
        arrow = Arrow(p(1.30, -0.07), p(4.86, -0.07), color=BLUE, buff=0.04, stroke_width=10)
        self.play(GrowArrow(arrow), run_time=1.24)
        self.at("unanimous groups")
        recurring = plate(-2.95, 0.18, 6.28, 4.82, "#344E63", radius=0.20).set_z_index(-1)
        self.play(FadeIn(recurring), run_time=0.90)
        self.at("2023 swiss study")
        swiss = Dot(p(1.54, -1.26), radius=0.21, color=TEAL)
        self.play(GrowFromCenter(swiss), run_time=0.54)
        swiss_label = T("2023 Swiss study", 30, TEAL).move_to(p(3.74, -1.26))
        self.play(FadeIn(swiss_label), run_time=0.69)
        self.at("rates still vary")
        self.play(FadeOut(stars), FadeOut(recurring), FadeOut(count), FadeOut(countries), FadeOut(arrow),
                  FadeOut(swiss), FadeOut(swiss_label), run_time=0.50)
        variation = heading("Rates vary across cultures and decades")
        bars = VGroup(*(Rectangle(width=0.64, height=h, stroke_width=0, fill_color=BLUE, fill_opacity=1)
                        .move_to(p(x, -1.89 + h / 2))
                        for x, h in [(-5.37, 1.46), (-4.14, 3.6), (-2.91, 2.40), (-1.68, 3.06), (-0.45, 1.88)]))
        self.play(LaggedStart(*(GrowFromEdge(bar, DOWN) for bar in bars), lag_ratio=0.30), run_time=1.86)
        self.play(FadeIn(variation), run_time=0.56)
        self.at("lab tests do not predict")
        screen = T("Lab results", 38, BLUE).move_to(p(2.94, 1.21))
        limit = T("Everyday choices", 35, GOLD).move_to(p(2.94, -1.02))
        unequal = T("≠", 52, RED, weight=BOLD).move_to(p(2.94, 0.10))
        self.play(FadeIn(screen), FadeIn(limit), run_time=0.52)
        self.at("do not predict")
        self.play(FadeIn(unequal), run_time=0.45)
        self.at("crowds pull choices")
        self.play(FadeOut(tray), FadeOut(bars), FadeOut(variation), FadeOut(screen), FadeOut(limit),
                  FadeOut(unequal), run_time=0.35)
        card, learner, floor, peers = line_card(matched=True), student(), stage_floor(), classroom_people()
        self.play(FadeIn(card), FadeIn(learner), FadeIn(floor), FadeIn(peers), run_time=0.45)
        self.at("through clues or belonging")
        evidence = Arrow(p(-2.32, 1.74), p(0.29, 1.07), color=TEAL, buff=0.08, stroke_width=7)
        pressure = path([(-3.48, -0.37), (-2.64, -0.22), (-1.74, -0.40), (-1.10, -0.75)], RED, 7)
        self.play(LaggedStart(GrowArrow(evidence), Create(pressure), lag_ratio=0.6), run_time=1.30)
        self.at("your judgment still weighs in")
        look = path([(-1.98, -1.04), (-0.82, -1.34), (0.78, -1.08)], GREEN, 5)
        question = T("?", 48, GOLD, weight=BOLD).move_to(p(-1.42, 0.60))
        self.play(FadeOut(evidence), FadeOut(pressure), Create(look), FadeIn(question), run_time=1.02)
        self.finish()


class S11End(EndCard):
    LINE = "Groups pull choices through useful clues or pressure to fit in."
