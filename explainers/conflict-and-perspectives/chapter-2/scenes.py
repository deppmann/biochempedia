"""Listening to Solve, Not to Win — chapter two of Handling Conflict and Seeing Other Perspectives.

Color map shared with chapter one: blue Jordan / first partner, amber Sam /
second partner, muted grey hidden information, red arousal and blame, teal
calm and perspective, green shared plans. Gold is reserved for named needs.
The gauge and experiments are schematic. Speech shapes carry meaning through
the same conversation space from missed messages to a checked interpretation.
"""

from bp_parts import *

AMBER = "#F5D547"
HALL = "#283344"
HALL_EDGE = "#3B495C"
LEFT_SEAT = -4.65
RIGHT_SEAT = 3.45
MIDDLE = -0.60
CALM = 0.22
HEATED = 0.79
LESSON_TITLE = "Handling Conflict and Seeing Other Perspectives"
FILM_TITLE = "Listening to Solve, Not to Win"
PREDICTION = "What’s missing from their demands?"


def p(x, y):
    return np.array([x, y, 0.0])


def stage():
    """The overhead hallway becomes the floor of the conversation diagram."""
    floor = RoundedRectangle(
        width=10.92, height=5.27, corner_radius=0.34,
        fill_color=HALL, fill_opacity=1, stroke_width=0,
    ).move_to(p(-0.52, 0))
    walls = VGroup(*(
        Line(p(-5.65, y), p(4.60, y), stroke_color=HALL_EDGE, stroke_width=3)
        for y in (-2.61, 2.61)
    ))
    return VGroup(floor, walls).set_z_index(-5)


def student(x, color, facing, y=-0.64, size=1.0):
    """An overhead student dot with shoulders and a direction of attention."""
    shoulders = Ellipse(width=1.70, height=0.84, stroke_width=2,
                        stroke_color=color, fill_color=color, fill_opacity=0.30)
    shoulders.move_to(p(0, -0.35))
    head = Circle(radius=0.62, stroke_width=3, stroke_color=color,
                  fill_color=color, fill_opacity=0.88)
    head.move_to(p(0, 0.18))
    sight = Dot(p(0.31 * facing, 0.22), radius=0.074, color=BG)
    person = VGroup(shoulders, head, sight).scale(size).move_to(p(x, y))
    person.sight = sight
    return person


def arousal_gauge(level):
    """The reference film's vertical fill gauge, with a schematic color scale."""
    x, bottom, height, width = 5.83, -2.61, 4.84, 0.60
    frame = RoundedRectangle(
        width=width, height=height, corner_radius=0.12,
        stroke_color=GREY, stroke_width=2.5, fill_color=HALL, fill_opacity=1,
    ).move_to(p(x, bottom + height / 2))
    def ink():
        value = np.clip(level.get_value(), 0.02, 1.0)
        h = value * (height - 0.16)
        color = interpolate_color(ManimColor(TEAL), ManimColor(RED),
                                  np.clip((value - CALM) / (HEATED - CALM), 0, 1))
        return RoundedRectangle(
            width=width - 0.14, height=h, corner_radius=0.075,
            fill_color=color, fill_opacity=1, stroke_width=0,
        ).move_to(p(x, bottom + 0.08 + h / 2))

    label = T("arousal", 28, TEXT).next_to(frame, UP, buff=0.22)
    return VGroup(frame, always_redraw(ink), label)


def conversation(level=CALM):
    tracker = ValueTracker(level)
    return stage(), student(LEFT_SEAT, BLUE, 1), student(RIGHT_SEAT, AMBER, -1), arousal_gauge(tracker), tracker


def schematic():
    return scope_tag("schematic", size=28)


def message(color, center, scale=1.0):
    """The same long-and-short strokes identify an original and its paraphrase."""
    bubble = RoundedRectangle(
        width=1.52, height=0.82, corner_radius=0.17,
        fill_color=color, fill_opacity=0.33, stroke_color=color, stroke_width=4,
    )
    strokes = VGroup(
        Line(p(-0.45, 0.13), p(0.43, 0.13), color=color, stroke_width=5),
        Line(p(-0.45, -0.13), p(0.20, -0.13), color=color, stroke_width=5),
    )
    return VGroup(bubble, strokes).scale(scale).move_to(center)


def arrow(start, end, color, width=6):
    return Arrow(start, end, buff=0, color=color, stroke_width=width,
                 max_tip_length_to_length_ratio=0.22, tip_length=0.23)


def path_strength(path, opacity):
    # Open curves have no fill. Only their strokes and arrowheads carry ink.
    path.set_stroke(opacity=opacity)
    path.tip.set_fill(opacity=opacity)
    return path


def highlight_path(path, opacity=1):
    return Transform(path, path_strength(path.copy(), opacity))


def missed_paths(opacity=1):
    blue = CurvedArrow(p(-3.85, -0.12), p(4.47, 1.48), angle=-0.49,
                       color=BLUE, stroke_width=6, tip_length=0.24)
    amber = CurvedArrow(p(2.60, -1.14), p(-5.58, -1.40), angle=-0.35,
                        color=AMBER, stroke_width=6, tip_length=0.24)
    return VGroup(path_strength(blue, opacity), path_strength(amber, opacity))


def hook_needs():
    label = T("unspoken need", 24, TEXT)
    base = RoundedRectangle(width=label.width + 0.30, height=0.59, corner_radius=0.25)
    lobes = [Ellipse(width=0.64, height=0.52).move_to(p(x, y))
             for x, y in ((-0.60, 0.13), (0.02, 0.19), (0.62, 0.13))]
    cloud = Union(base, *lobes, stroke_color=GREY, stroke_width=2,
                  fill_color=GREY, fill_opacity=0.26)
    left = VGroup(cloud, label.move_to(p(0, 0.03))).move_to(p(LEFT_SEAT + 0.25, -2.02))
    return VGroup(left, left.copy().move_to(p(RIGHT_SEAT - 0.25, -2.02)))


def needs(inset=0, y=-2.02):
    return VGroup(
        chip("enter data", GOLD, size=30).move_to(p(LEFT_SEAT + inset, y)),
        chip("draft labels", GOLD, size=30).move_to(p(RIGHT_SEAT - inset, y)),
    )


def heading(text, color=TEXT):
    return question_card(text, y=3.30, size=36, color=color, max_w=11.50).question


def blame_loop(phase=0):
    arcs = VGroup()
    for offset in (0, TAU / 3, 2 * TAU / 3):
        arc = Arc(radius=1.79, start_angle=phase + offset, angle=-1.64,
                  arc_center=p(MIDDLE, 0.07), color=RED, stroke_width=10)
        arc.add_tip(tip_length=0.25)
        arcs.add(arc)
    return arcs


def listening_arc():
    return Arc(radius=1.94, start_angle=PI * 1.04, angle=PI * 0.92,
               arc_center=p(MIDDLE, 0.04), color=TEAL, stroke_width=8)


def check_signal():
    ring = Circle(radius=0.43, color=TEAL, stroke_width=4, fill_color=TEAL, fill_opacity=0.90)
    return VGroup(ring, T("?", 45, BG).move_to(ring))


def restatement_card():
    badge = boxed_label("paraphrase", TEAL, size=34, pad=0.29, fill_opacity=0.17)
    badge[1].set_color(TEXT)
    return badge.move_to(p(-4.16, 1.50))


def listening_result():
    return (
        listening_arc(),
        message(AMBER, p(2.46, 0.81)),
        restatement_card(),
        check_signal().move_to(p(1.45, 1.82)),
        T("check meaning", 30, TEAL).move_to(p(MIDDLE, 3.13)),
    )


def routine(center=p(MIDDLE, 0.03), radius=1.95, dim=False):
    """One clockwise route, with a gap separating each of the four moves."""
    colors = (TEAL, TEAL, TEAL, GREEN)
    route = VGroup()
    for i, color in enumerate(colors):
        segment = Arc(radius=radius, start_angle=PI * (0.47 - 0.5 * i),
                      angle=-PI * 0.41, arc_center=center, color=color, stroke_width=8)
        segment.add_tip(tip_length=0.22)
        route.add(path_strength(segment, 0.37 if dim else 1))
    return route


def shared_routine():
    """The closing route encloses both partners and the shared plan."""
    left, right, bottom, top = -5.76, 4.72, -2.43, 2.35
    mid_x, mid_y = (left + right) / 2, (bottom + top) / 2
    radius, gap = 0.48, 0.15
    corners = (
        (p(right, mid_y - gap), p(right - radius, bottom + radius), 0,
         p(mid_x + gap, bottom), TEAL),
        (p(mid_x - gap, bottom), p(left + radius, bottom + radius), -PI / 2,
         p(left, mid_y - gap), TEAL),
        (p(left, mid_y + gap), p(left + radius, top - radius), PI,
         p(mid_x - gap, top), TEAL),
        (p(mid_x + gap, top), p(right - radius, top - radius), PI / 2,
         p(right, mid_y + gap), GREEN),
    )
    route = VGroup()
    for start, center, angle, end, color in corners:
        corner = Arc(radius=radius, start_angle=angle, angle=-PI / 2, arc_center=center)
        entry = Line(start, corner.get_start())
        # Manim shortens the shaft when adding a tip. Shorten only the exit line.
        exit_line = Line(corner.get_end(), end, color=color)
        exit_line.add_tip(tip_length=0.23, tip_width=0.22)
        segment = TipableVMobject(color=color, stroke_width=8)
        segment.set_points(np.concatenate((entry.points, corner.points, exit_line.points)))
        segment.tip = exit_line.tip
        segment.add(segment.tip)
        route.add(path_strength(segment, 0.54))
    return route


def shared_resource():
    return VGroup(*(
        RoundedRectangle(width=1.65, height=0.32, corner_radius=0.07,
                         stroke_width=2.5, stroke_color=GREEN, fill_color=GREEN,
                         fill_opacity=0.23).move_to(p(MIDDLE, y))
        for y in (-0.46, -0.01, 0.44)
    ))


def tablet(center=p(MIDDLE, 0.16)):
    case = RoundedRectangle(width=1.85, height=1.30, corner_radius=0.20,
                            stroke_color=GREEN, stroke_width=4, fill_color=BG, fill_opacity=1)
    screen = RoundedRectangle(width=1.51, height=0.97, corner_radius=0.10,
                              stroke_width=0, fill_color=GREEN, fill_opacity=0.33)
    return VGroup(case, screen).move_to(center)


def tablet_demands():
    return VGroup(arrow(p(-3.77, 0.27), p(-1.76, 0.16), BLUE, 8),
                  arrow(p(2.59, 0.27), p(0.57, 0.16), AMBER, 8))


def demand_label():
    return T("Need it now!", 36).move_to(p(MIDDLE, 1.47))


def hidden_partners():
    def cover(x):
        door = RoundedRectangle(width=1.86, height=0.79, corner_radius=0.17,
                                color=GREY, stroke_width=3, fill_color=GREY, fill_opacity=0.70)
        return VGroup(door, T("?", 34, TEXT).move_to(door)).move_to(p(x, -2.02))

    return VGroup(cover(LEFT_SEAT), cover(RIGHT_SEAT))


def prediction_card():
    return heading(PREDICTION, GOLD)


def scope_panels():
    return TwoPanel("safe everyday clashes", "Unsafe situation", colors=(TEAL, RED),
                    top=2.76, bottom=-3.00, gap=0.52, width=12.55, size=32)


def safe_flow(panels, dim=False):
    center, _, _ = panels.area("left")
    ring = routine(center, radius=1.84, dim=dim)
    return center, ring, shared_resource().scale(0.76).move_to(center)


def safety_shield():
    return Polygon(p(-0.54, 0.48), p(0.54, 0.48), p(0.47, -0.15),
                   p(0, -0.54), p(-0.47, -0.15), stroke_color=RED, stroke_width=5,
                   fill_color=RED, fill_opacity=0.28).move_to(p(3.2675, 1.27))


def boundary():
    return Line(p(0, -2.91), p(0, 2.68), color=GREY, stroke_width=3.0)


def step_away():
    return arrow(p(3.2675, 0.57), p(3.2675, -0.63), RED, 8)


def trusted_adult():
    person = student(3.2675, TEXT, 1, y=-1.44, size=0.86)
    label = place_label(T("trusted adult", 32), person, dirs=(DOWN,), buff=0.25)
    return person, label


class S00LinkAndQuestion(SpokenScene, TitleCard):
    LESSON = LESSON_TITLE
    TITLE = FILM_TITLE

    def construct(self):
        floor, blue, amber, gauge, level = conversation(HEATED)
        self.add(floor, blue, amber, gauge, schematic(),
                 heading("Calm voices, still stuck. Why?"))
        paths = missed_paths()
        self.at("we cool down")
        self.play(level.animate.set_value(CALM), run_time=3.15)
        self.at("once both sides")
        self.play(Create(paths[0]), run_time=2.22)
        self.at("classmates still talk")
        self.play(Create(paths[1]), run_time=2.36)
        self.at("calm voices help")
        self.play(*(highlight_path(path, 0.84) for path in paths), run_time=0.76)
        self.at("unspoken needs stay hidden")
        clouds = hook_needs()
        self.play(FadeIn(clouds[0]), run_time=0.81)
        self.play(FadeIn(clouds[1]), run_time=1.04)
        self.at("build a fair plan")
        self.play(*(highlight_path(path, 0.65) for path in paths), run_time=0.72)
        self.finish()


class S01Title(TitleCard):
    LESSON = LESSON_TITLE
    TITLE = FILM_TITLE

    def construct(self):
        floor, blue, amber, gauge, _ = conversation()
        self.add(floor, blue, amber, gauge, schematic(),
                 missed_paths(0.65), hook_needs())
        title = T(self.TITLE, size=53, font=TITLE_FONT).move_to(p(MIDDLE, 3.26))
        self.play(FadeIn(title), run_time=self.beat(0.22))
        self.wait(self.beat(0.69))
        self.play(FadeOut(title), run_time=self.beat(0.09))


class S02BlameLoop(SpokenScene):
    def construct(self):
        floor, blue, amber, gauge, level = conversation()
        old_arrows = missed_paths(0.65)
        old_needs = hook_needs()
        self.add(floor, blue, amber, gauge, schematic(), old_arrows, old_needs)
        self.at("after cooling down")
        self.play(FadeOut(old_arrows), FadeOut(old_needs), run_time=0.75)
        self.at("talk can slip")
        speech = message(AMBER, p(2.35, 0.94), scale=1.16)
        self.play(FadeIn(speech, scale=0.60), run_time=0.65)
        self.play(speech.animate.move_to(p(-1.24, 0.94)), run_time=2.30,
                  rate_func=linear)
        self.at("many people think")
        reply = message(BLUE, p(-3.55, 1.85), scale=1.16)
        self.play(GrowFromCenter(reply), run_time=1.48)
        self.at("staying silent")
        self.play(reply.animate.move_to(p(-4.64, 1.34)).set_color(GREY), run_time=1.44)
        self.at("your turn to talk")
        self.play(reply[0].animate.set_fill(GREY, 0.93),
                  reply[1].animate.set_color(BG), run_time=1.18)
        self.at("waiting silently")
        turn = CurvedArrow(p(-3.73, 1.91), p(-5.52, 1.91), angle=PI * 0.71,
                           color=GREY, stroke_width=8, tip_length=0.20)
        self.play(Create(turn), run_time=1.18)
        self.at("plan a comeback")
        comeback = T("planning comeback", 30).move_to(p(-4.22, 3.13))
        self.play(FadeIn(comeback), run_time=0.67)
        self.at("misunderstandings unchecked")
        self.play(speech.animate.move_to(p(-2.42, 0.61)).set_opacity(0.35), run_time=1.76)
        self.at("both sides can fall")
        self.play(FadeOut(reply), FadeOut(turn), FadeOut(speech), FadeOut(comeback), run_time=0.34)
        loop = blame_loop()
        self.play(Create(loop), run_time=0.87)
        self.at("blame loop")
        loop_title = T("blame loop", 32, RED).move_to(p(MIDDLE, 3.13))
        self.play(FadeIn(loop_title), run_time=0.30)
        action = T("accuse", 36, RED).move_to(p(MIDDLE, 0.07))
        self.at("they accuse")
        self.play(FadeIn(action), Rotate(loop, -0.26, about_point=p(MIDDLE, 0.07)),
                  level.animate.set_value(0.40), run_time=0.75)
        for phrase, word, angle, height, seconds in (
            ("defend", "defend", -0.42, 0.56, 0.69),
            ("raise voices", "raise voice", -0.77, HEATED, 0.84),
        ):
            self.at(phrase)
            next_action = T(word, 36, RED).move_to(p(MIDDLE, 0.07))
            self.play(swap(action, next_action, seconds),
                      Rotate(loop, angle, about_point=p(MIDDLE, 0.07)),
                      level.animate.set_value(height), run_time=seconds)
            action = next_action
        self.finish()


class S03ActiveListening(SpokenScene):
    def construct(self):
        floor, blue, amber, gauge, _ = conversation(HEATED)
        loop = blame_loop(-1.45)
        loop_title = T("blame loop", 32, RED).move_to(p(MIDDLE, 3.13))
        action = T("raise voice", 36, RED).move_to(p(MIDDLE, 0.07))
        self.add(floor, blue, amber, gauge, schematic(), loop, loop_title, action)
        self.at("break that loop")
        arc, original, restatement, check, check_label = listening_result()
        self.play(FadeOut(action), FadeOut(loop_title), loop.animate.set_color(TEAL), run_time=0.41)
        self.play(ReplacementTransform(loop, arc), run_time=0.87)
        active = T("active listening", 37, TEAL).move_to(p(MIDDLE, 3.13))
        self.at("active listening", lead=0)
        self.play(FadeIn(active), run_time=0.58)
        self.at("the word active")
        self.play(FadeIn(original, shift=LEFT * 0.52), run_time=1.22)
        self.at("more than sit quietly")
        focus = CurvedArrow(p(-3.70, 0.02), p(1.49, 0.81), angle=-0.72,
                            color=TEAL, stroke_width=7, tip_length=0.22)
        self.play(FadeOut(active), Create(focus), run_time=1.68)
        self.at("focus on the speaker")
        reply = original.copy()
        self.add(reply)
        self.play(FadeOut(focus), reply.animate.move_to(restatement), run_time=1.40)
        self.at("then paraphrase")
        self.play(reply.animate.set_color(TEAL).scale(1.24), run_time=0.82)
        self.at("you restate their main point")
        self.play(ReplacementTransform(reply, restatement[0]), run_time=0.62)
        self.play(FadeIn(restatement[1]), run_time=0.54)
        self.at("your own words")
        self.play(restatement[0].animate.set_fill(TEAL, opacity=0.63), run_time=1.29)
        self.at("next ask a question")
        target = check.get_center()
        start = p(-1.94, 1.72)
        check.move_to(start)
        self.play(FadeIn(check), run_time=0.34)
        self.play(MoveAlongPath(check, ArcBetweenPoints(start, target, angle=-0.55)),
                  run_time=1.44)
        self.at("check what they meant")
        self.play(FadeIn(check_label), original[0].animate.set_fill(AMBER, 0.52), run_time=0.75)
        self.finish()


class S04SharedNeedsAndIdea(SpokenScene):
    def construct(self):
        floor, blue, amber, gauge, level = conversation(HEATED)
        arc, original, restatement, check, check_label = listening_result()
        original[0].set_fill(AMBER, 0.52)
        restatement[0].set_fill(TEAL, 0.63)
        self.add(floor, blue, amber, gauge, schematic(), arc, original, *restatement, check, check_label)
        self.at("clear up mismatched stories")
        self.play(check.animate.move_to(p(2.18, 1.92)),
                  original[0].animate.set_fill(AMBER, 0.72), run_time=1.37)
        self.at("still need a plan")
        self.play(FadeOut(original), FadeOut(restatement), FadeOut(check), FadeOut(check_label),
                  run_time=0.64)
        resource = shared_resource()
        self.play(GrowFromCenter(resource), run_time=1.32)
        self.at("clashes involve limited")
        limited = T("limited supply", 32, GREEN).move_to(p(MIDDLE, 3.13))
        self.play(FadeIn(limited), run_time=0.60)
        self.at("limited time")
        face = Circle(radius=1.00, color=GREEN, stroke_width=5, fill_color=GREEN,
                      fill_opacity=0.73).move_to(p(MIDDLE, -0.01))
        hands = VGroup(Line(p(MIDDLE, -0.01), p(MIDDLE, 0.59)),
                       Line(p(MIDDLE, -0.01), p(MIDDLE + 0.52, -0.01))).set_stroke(BG, width=6)
        self.play(ReplacementTransform(resource, face), Create(hands), run_time=1.06)
        self.at("space or supplies")
        space = Square(side_length=1.87, color=GREEN, stroke_width=6,
                       fill_color=BG, fill_opacity=0.93).move_to(face)
        self.play(ReplacementTransform(face, space), FadeOut(hands), run_time=0.50)
        self.at("supplies")
        resource = shared_resource()
        for bar in resource:
            bar.set_fill(GREEN, 0.83)
        self.play(ReplacementTransform(space, resource), run_time=0.79)
        self.at("one winner and")
        winlose = T("win / lose", 29, TEXT).set_opacity(0.85).move_to(p(MIDDLE, -2.14))
        self.play(FadeIn(winlose), *(bar.animate.set_fill(GREEN, 0.16) for bar in resource),
                  run_time=0.45)
        # The X stays beside the rejected framing so the words remain readable.
        x = winlose.get_left()[0] - 0.28
        cross = VGroup(Line(p(x - 0.13, -2.01), p(x + 0.13, -2.27), color=RED, stroke_width=4),
                       Line(p(x - 0.13, -2.27), p(x + 0.13, -2.01), color=RED, stroke_width=4))
        self.play(Create(cross), run_time=0.42)
        self.wait(0.8)
        self.play(FadeOut(winlose), FadeOut(cross), run_time=0.55)
        self.at("everyday disagreements shrink")
        ring = routine()
        self.play(ReplacementTransform(arc, ring[0]), FadeOut(limited),
                  *(bar.animate.set_fill(GREEN, 0.83) for bar in resource), run_time=1.20)
        labels = ("pause", "paraphrase", "name needs", "test plan")
        cues = ("people slow down", "listen to check meaning", "share main needs", "test fair plans")
        prior = None
        for step, (label, cue) in enumerate(zip(labels, cues)):
            self.at(cue)
            current = T(label, 33, GREEN if step == 3 else TEAL).move_to(p(MIDDLE, -3.09))
            if prior is None:
                self.play(FadeIn(current), level.animate.set_value(CALM), run_time=1.25)
            else:
                self.play(swap(prior, current, run_time=0.74), Create(ring[step]), run_time=0.74)
            prior = current
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        floor, blue, amber, gauge, _ = conversation()
        resource, ring = shared_resource(), routine()
        for bar in resource:
            bar.set_fill(GREEN, 0.83)
        end_label = T("test plan", 33, GREEN).move_to(p(MIDDLE, -3.09))
        self.add(floor, blue, amber, gauge, schematic(), resource, ring, end_label)
        self.at("test that idea")
        self.play(FadeOut(ring), FadeOut(end_label), run_time=1.78)
        self.at("sharing one tablet")
        slate = tablet()
        self.play(ReplacementTransform(resource, slate), run_time=1.12)
        self.at("before class ends")
        # The illuminated screen keeps the single device in view as the deadline is named.
        self.play(slate[1].animate.set_fill(GREEN, 0.83), run_time=1.57)
        self.at("both stay polite")
        left, right = hidden_partners()
        for cover in (left, right):
            cover[0].set_fill(GREY, 0.20)
            cover[1].set_opacity(0.40)
        self.play(FadeIn(left), FadeIn(right), run_time=1.08)
        self.at("each only repeats")
        blue_demand, amber_demand = tablet_demands()
        self.play(GrowArrow(blue_demand), run_time=0.95)
        self.play(GrowArrow(amber_demand), run_time=0.85)
        self.at("i need the tablet")
        self.play(FadeIn(demand_label()), slate[1].animate.set_fill(GREEN, 0.16), run_time=0.82)
        self.at("what do they still need")
        self.play(FadeIn(prediction_card()), run_time=0.95)
        self.at("before they can plan")
        self.play(slate[1].animate.set_fill(GREEN, 0.48), run_time=0.83)
        self.at("can plan", lead=-0.84)
        self.play(*(cover[0].animate.set_fill(GREY, 0.70) for cover in (left, right)),
                  *(cover[1].animate.set_opacity(1) for cover in (left, right)),
                  run_time=0.65)
        self.finish()


class S06PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        floor, blue, amber, gauge, _ = conversation()
        slate = tablet()
        slate[1].set_fill(GREEN, 0.48)
        self.add(floor, blue, amber, gauge, schematic(), slate, hidden_partners(),
                 tablet_demands(), demand_label(), prediction_card())
        from layout_check import Checker

        check = Checker(self)
        check.sample()
        self.wait(4.5)
        check.sample()
        check.flush()


class S07RevealCompromise(SpokenScene):
    def construct(self):
        floor, blue, amber, gauge, _ = conversation()
        slate = tablet()
        slate[1].set_fill(GREEN, 0.48)
        covers, arrows, demand, question = hidden_partners(), tablet_demands(), demand_label(), prediction_card()
        left_need, right_need = needs()
        self.add(floor, blue, amber, gauge, schematic(), slate, covers, arrows, demand, question)
        self.at("asking reveals why")
        self.remove(question, demand, arrows)
        ask = check_signal().move_to(p(MIDDLE, 1.33))
        self.play(FadeIn(ask), run_time=0.56)
        self.at("why each wants")
        first_ask = CubicBezier(p(MIDDLE, 1.33), p(-1.83, 1.38), p(-3.22, 1.44), p(-3.29, -0.72))
        self.play(MoveAlongPath(ask, first_ask), run_time=1.73)
        self.at("to enter data")
        self.play(FadeOut(covers[0], shift=DOWN * 0.28), run_time=0.43)
        second_ask = CubicBezier(p(-3.29, -0.72), p(-2.21, -1.71), p(1.16, -1.71), p(2.10, -0.73))
        self.play(FadeIn(left_need), MoveAlongPath(ask, second_ask), run_time=1.05)
        self.at("to draft labels")
        self.play(FadeOut(ask), FadeOut(covers[1], shift=DOWN * 0.28), run_time=0.43)
        self.play(FadeIn(right_need), run_time=0.55)
        self.at("that opens a compromise")
        compromise = heading("compromise", GREEN)
        self.play(FadeIn(compromise), slate[1].animate.set_fill(GREEN, 0.37), run_time=1.2)
        self.at("adjusted plan where")
        # Mark the two turns as one route before moving the single shared device.
        route = VGroup(arrow(p(-1.75, 0.50), p(-3.56, 1.53), GREEN, 11),
                       arrow(p(0.55, 0.50), p(2.32, 1.53), GREEN, 11))
        self.play(slate.animate.shift(UP * 0.66), run_time=0.96)
        self.play(GrowArrow(route[0]), run_time=0.73)
        self.play(GrowArrow(route[1]), run_time=0.73)
        self.at("one enters data")
        self.play(FadeOut(route), FadeOut(compromise), run_time=0.30)
        self.play(slate.animate.move_to(p(LEFT_SEAT, 1.25)), run_time=0.86)
        self.at("10 minutes")
        time = T("10 minutes", 34, GREEN).move_to(p(LEFT_SEAT, 2.26))
        self.play(FadeIn(time), run_time=0.53)
        self.at("the other drafts")
        draft = message(GOLD, p(RIGHT_SEAT, 1.25))
        self.play(Create(draft), run_time=1.19)
        self.at("takes the tablet")
        self.play(FadeOut(time), FadeOut(draft), run_time=0.30)
        self.play(slate.animate.move_to(p(RIGHT_SEAT, 1.25)), run_time=1.09)
        self.finish()


class S08SafetyScope(SpokenScene):
    def construct(self):
        floor, blue, amber, gauge, _ = conversation()
        prior = VGroup(blue, amber, gauge, schematic(), needs(), tablet(p(RIGHT_SEAT, 1.25)))
        self.add(floor, prior)
        self.at("put those four moves")
        self.play(FadeOut(prior), FadeOut(floor), run_time=0.61)
        panels = scope_panels()
        left_center, ring, shared = safe_flow(panels)
        self.play(Create(panels.left_frame), run_time=0.97)
        previous = None
        for step, (cue, label) in enumerate((
            ("pause", "pause"), ("paraphrase", "paraphrase"),
            ("name needs", "name needs"), ("test a compromise", "test a\ncompromise"),
        )):
            self.at(cue)
            current = T(label, 31, GREEN if step == 3 else TEAL).move_to(left_center)
            change = FadeIn(current) if previous is None else swap(previous, current, run_time=0.49)
            self.play(change, Create(ring[step]), run_time=0.49)
            previous = current
        self.at("this loop fits everyday")
        self.play(FadeOut(previous), FadeIn(panels.left_head),
                  panels.left_frame.animate.set_fill(TEAL, 0.17), run_time=1.53)
        self.at("with peers teammates")
        self.play(GrowFromCenter(shared), run_time=2.18)
        self.at("both sides are safe")
        self.play(panels.left_frame.animate.set_stroke(width=5), run_time=0.87)
        self.at("when you feel unsafe")
        shield = safety_shield()
        divider = boundary()
        self.play(Create(divider), Create(panels.right_frame), GrowFromCenter(shield), run_time=0.67)
        self.play(FadeIn(panels.right_head), run_time=0.42)
        self.at("step away")
        exit_arrow = step_away()
        self.play(GrowArrow(exit_arrow), run_time=1.31)
        self.at("a trusted adult")
        adult, adult_label = trusted_adult()
        self.play(FadeIn(adult, scale=0.73), run_time=0.75)
        self.play(FadeIn(adult_label), run_time=0.79)
        self.at("help you decide")
        self.play(panels.right_frame.animate.set_fill(RED, 0.16), run_time=1.18)
        self.finish()


def shelf():
    """The player-facing side of a four-by-four shelf with opaque backs in some cells."""
    cx, cy, unit = MIDDLE, 0.11, 1.11
    contain = RoundedRectangle(width=4 * unit + 0.14, height=4 * unit + 0.14,
                               corner_radius=0.08, stroke_width=0,
                               fill_color=BG, fill_opacity=1).move_to(p(cx, cy))
    backs, rails = VGroup(), VGroup()

    def cell(row, col):
        return p(cx + (col - 1.5) * unit, cy + (1.5 - row) * unit)

    for row, col in ((0, 1), (1, 3), (2, 1), (3, 0), (3, 2)):
        backs.add(Square(side_length=unit - 0.04, stroke_width=0,
                         fill_color=GREY, fill_opacity=0.68).move_to(cell(row, col)))
    for i in range(5):
        vx, hy = cx + (i - 2) * unit, cy + (i - 2) * unit
        rails.add(Line(p(vx, cy - 2 * unit), p(vx, cy + 2 * unit), color=GREY, stroke_width=4))
        rails.add(Line(p(cx - 2 * unit, hy), p(cx + 2 * unit, hy), color=GREY, stroke_width=4))
    possible = Circle(radius=0.27, color=BLUE, stroke_width=3, fill_color=BLUE, fill_opacity=0.67)
    distractor = possible.copy().scale(0.71).move_to(cell(2, 1))
    items = VGroup(possible.move_to(cell(2, 0)), distractor,
                   Square(side_length=0.46, color=AMBER, fill_opacity=0.54).move_to(cell(0, 2)),
                   Triangle(color=GREEN, fill_opacity=0.52).scale(0.26).move_to(cell(3, 3)))
    return VGroup(contain, backs, rails), items, distractor


def divider_test():
    surface = Ellipse(width=6.1, height=4.5, stroke_color=GREY, stroke_width=3,
                      fill_color=BG, fill_opacity=0.72).move_to(p(MIDDLE, 0.11))
    partition = Polygon(p(-0.77, -1.82), p(-0.44, -1.62), p(-0.44, 2.03), p(-0.77, 1.80),
                        color=GREY, stroke_width=3, fill_color=GREY, fill_opacity=0.90)
    left, right = VGroup(), VGroup()
    for group, offset in ((left, -1.42), (right, 1.42)):
        for x, y, color in ((-0.26, 0.47, BLUE), (0.32, -0.25, AMBER), (-0.26, -0.72, GREEN)):
            block = Square(side_length=0.45, color=color, stroke_width=2,
                           fill_color=color, fill_opacity=0.73)
            group.add(block.move_to(p(MIDDLE + offset + x, y)))
    return VGroup(surface, partition), left, right


class S09ElaboratePreview(SpokenScene):
    def construct(self):
        floor, blue, amber, _, _ = conversation()
        panels = scope_panels()
        panels.left_frame.set_fill(TEAL, 0.17).set_stroke(width=5)
        panels.right_frame.set_fill(RED, 0.16)
        _, ring, shared = safe_flow(panels)
        contents = VGroup(panels.left_head, panels.right_head, ring, shared,
                          safety_shield(), step_away(), *trusted_adult())
        frames = VGroup(panels.left_frame, panels.right_frame, boundary())
        self.add(frames, contents)
        self.at("people still start")
        self.play(FadeOut(contents), run_time=0.50)
        grid, items, distractor = shelf()
        self.at("from their own view")
        blue.sight.shift(LEFT * 0.47)
        amber.sight.shift(RIGHT * 0.47)
        self.play(ReplacementTransform(frames, grid[0]), FadeIn(floor),
                  FadeIn(blue), FadeIn(amber), FadeIn(schematic()), run_time=1.52)
        self.at("next in the text")
        self.play(FadeIn(grid[1]), Create(grid[2]), run_time=2.22)
        self.at("4x4 shelf puzzle")
        self.play(FadeIn(items), blue.sight.animate.shift(RIGHT * 0.47),
                  amber.sight.animate.shift(LEFT * 0.47), run_time=0.91)
        player = place_label(T("player", 29, BLUE), blue, dirs=(DOWN,), buff=0.22)
        director = place_label(T("director", 29, AMBER), amber, dirs=(DOWN,), buff=0.22)
        self.at("outside an argument")
        self.play(FadeIn(player), FadeIn(director), run_time=1.07)
        self.at("on some trials")
        solid = grid[1][2]
        back_label = T("solid back", 30, TEXT).move_to(p(3.40, 1.44))
        other_backs = [back.animate.set_fill(GREY, 0.32) for back in grid[1] if back is not solid]
        self.play(solid.animate.set_fill(GREY, 1), *other_backs, FadeIn(back_label), run_time=1.23)
        self.at("looks right only from")
        target_ring = Square(side_length=0.92, color=BLUE, stroke_width=6).move_to(distractor)
        glance = Polygon(p(-3.91, -0.57), p(-0.92, 0.19), p(-0.92, -1.38),
                         stroke_width=0, fill_color=BLUE, fill_opacity=0.35)
        glance.set_z_index(1)
        items.set_z_index(2)
        target_ring.set_z_index(3)
        self.play(Create(target_ring), GrowFromPoint(glance, p(-3.91, -0.57)), run_time=1.28)
        self.at("as a distractor")
        label = T("own-view distractor", 31, BLUE).move_to(p(MIDDLE, -2.93))
        self.play(FadeIn(label), FadeOut(glance), solid.animate.set_fill(BLUE, 0.74),
                  distractor.animate.set_fill(BLUE, 0.99), run_time=1.39)
        self.at("then plan a fair divider test")
        table, left, right = divider_test()
        self.play(FadeOut(label), FadeOut(target_ring), FadeOut(player), FadeOut(director),
                  FadeOut(items), FadeOut(back_label), run_time=0.40)
        self.play(ReplacementTransform(grid, table), run_time=1.04)
        self.play(FadeIn(left, shift=RIGHT * 0.35), FadeIn(right, shift=LEFT * 0.35), run_time=1.07)
        self.finish()


class S10ReturnClose(SpokenScene):
    def construct(self):
        floor, blue, amber, gauge, _ = conversation()
        table, left, right = divider_test()
        from_test = VGroup(table, left, right)
        self.add(floor, blue, amber, schematic(), from_test)
        self.at("even calm minds")
        self.play(FadeOut(from_test), FadeIn(gauge), run_time=1.10)
        self.at("start from their own spot")
        blue_side = message(BLUE, p(-3.71, 1.02))
        amber_side = message(AMBER, p(2.56, 1.02))
        self.play(FadeIn(blue_side, scale=0.68), FadeIn(amber_side, scale=0.68), run_time=1.45)
        self.at("ask what the other person needs")
        check = check_signal().move_to(p(-2.55, 1.52))
        self.play(FadeIn(check), FadeOut(blue_side), run_time=0.54)
        self.play(check.animate.move_to(p(1.39, 1.52)), run_time=1.65, rate_func=linear)
        self.at("listening to understand")
        self.play(FadeOut(check), FadeOut(amber_side), run_time=0.50)
        ring = shared_routine()
        self.play(Create(ring), run_time=1.25)
        self.at("uncover what each side needs")
        left_need, right_need = needs(inset=0.25, y=-1.88)
        self.play(FadeIn(left_need), highlight_path(ring[1]), run_time=0.71)
        self.play(FadeIn(right_need), highlight_path(ring[0]), run_time=0.71)
        self.at("that gives both people")
        self.play(highlight_path(ring[2]), run_time=1.30)
        self.at("starting point for a workable plan")
        plan = shared_resource()
        self.play(GrowFromCenter(plan), highlight_path(ring[3]), run_time=0.99)
        plan_label = T("shared plan", 32, GREEN).move_to(p(MIDDLE, -3.09))
        self.play(FadeIn(plan_label), run_time=0.79)
        self.finish()


class S11End(EndCard):
    LINE = "Listen to check meaning, share needs, and build fair compromises."
