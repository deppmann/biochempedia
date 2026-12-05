"""A light-switch reach becomes a top-down card game in the same warm-slate world."""
from bp_parts import *
from bp_style import EndCard

# Colour map: slate-brown surfaces, YELLOW/GOLD cue, TEAL switch/cup, white cards,
# coral hands, BLUE practiced route, GREEN new instruction, RED slip marker.
SLATE = "#423738"
EDGE = "#74615D"
RECESS = "#282327"
CORAL = "#F39B85"
CORAL_LIGHT = "#FFC1A7"
PAPER = "#FFF4E7"
CARD_EDGE = "#C8B5A1"
CUP_INNER = "#174A53"
CUP_LIP = "#82D9D5"
INK = "#624115"

TITLE = "How Cues and Practice Shape a Move"
LESSON = "Breaking a Tiny Habit"
QUESTION = "Lasting habit or fresh move?"
CARDS_PER_ROUND = 12
STAR = np.array([-3.72, -0.15, 0])
STACK = np.array([0., -0.15, 0])
CUP = np.array([3.72, -0.15, 0])
HAND_READY = STACK + DOWN * 0.37
PREDICT_HAND = HAND_READY + RIGHT * 0.37 + UP * 0.05
REACH_START = np.array([-0.65, -0.53, 0])
OLD_TOUCH = STAR + DOWN * 0.19
WATCH = np.array([5.29, -1.30, 0])


def point(x, y):
    return np.array([x, y, 0.])


def heading(text, color=TEXT, size=37):
    return fit_text(text, max_w=11.55, size=size, min_size=28, color=color).move_to(point(0, 3.24))


def surface():
    shadow = RoundedRectangle(width=12.7, height=5.48, corner_radius=0.32,
                              fill_color=RECESS, fill_opacity=1, stroke_width=0)
    shadow.move_to(point(0, -0.13))
    top = RoundedRectangle(width=12.7, height=5.48, corner_radius=0.32,
                           fill_color=SLATE, fill_opacity=1, stroke_color=EDGE, stroke_width=2.5)
    top.move_to(point(0, 0.10))
    return VGroup(shadow, top).set_z_index(-10)


def curve_path(start, control1, control2, end):
    return CubicBezier(start, control1, control2, end)


def guide(path, color, opacity=1):
    dashes = DashedVMobject(path, num_dashes=max(5, round(path.get_arc_length() / 0.29)),
                             dashed_ratio=0.52)
    dashes.set_stroke(color, 5, opacity)
    end, before = path.point_from_proportion(1), path.point_from_proportion(0.96)
    vector = normalize(end - before)
    tip = Triangle(stroke_width=0, fill_color=color, fill_opacity=opacity).scale(0.157)
    tip.rotate(angle_of_vector(vector) - PI / 2).move_to(end - 0.11 * vector)
    return VGroup(dashes, tip).set_z_index(2)


def reach_path():
    return curve_path(REACH_START, point(-1.55, -0.64), point(-2.83, 0.14), OLD_TOUCH)


def direct_guide():
    return guide(Line(point(1.20, -0.15), point(2.61, -0.15)), GREEN)


def hand_icon(touch, scale=1):
    """The index tip is the anchor, shared by the pointing and card-carrying poses."""
    contour = VMobject(stroke_color="#97554F", stroke_width=2.5, fill_color=CORAL, fill_opacity=1)
    contour.start_new_path(point(0, 0))
    segments = (
        ((0.14, 0.01), (0.21, -0.12), (0.21, -0.26)),
        ((0.21, -0.44), (0.20, -0.63), (0.21, -0.80)),
        ((0.29, -0.68), (0.47, -0.68), (0.50, -0.83)),
        ((0.64, -0.73), (0.78, -0.83), (0.79, -0.95)),
        ((0.95, -0.88), (1.07, -1.02), (1.06, -1.15)),
        ((1.06, -1.45), (0.84, -1.67), (0.84, -1.94)),
        ((0.84, -2.06), (0.22, -2.06), (0.22, -1.94)),
        ((0.23, -1.70), (0.06, -1.63), (-0.11, -1.44)),
        ((-0.31, -1.24), (-0.44, -1.04), (-0.37, -0.94)),
        ((-0.30, -0.82), (-0.15, -0.87), (-0.02, -1.00)),
        ((0.00, -0.68), (-0.17, -0.31), (-0.15, -0.16)),
        ((-0.15, -0.05), (-0.09, 0.00), (0, 0)),
    )
    for controls in segments:
        contour.add_cubic_bezier_curve_to(*(point(*xy) for xy in controls))
    nail = RoundedRectangle(width=0.17, height=0.23, corner_radius=0.08,
                            stroke_width=0, fill_color=CORAL_LIGHT, fill_opacity=1)
    nail.move_to(point(0.028, -0.19))
    crease = ArcBetweenPoints(point(0.18, -1.15), point(0.41, -1.41), angle=-0.47)
    crease.set_stroke("#BB6A5C", 2.5)
    return VGroup(contour, nail, crease).scale(scale, about_point=ORIGIN).shift(touch).set_z_index(5)


def doorway():
    frame = VGroup(
        Polygon(point(4.88, -2.48), point(6.12, -2.48), point(6.12, 2.47), point(4.88, 2.47),
                stroke_width=0, fill_color=RECESS, fill_opacity=1),
        VMobject(stroke_color=EDGE, stroke_width=12).set_points_as_corners(
            [point(4.88, -2.46), point(4.88, 2.47), point(6.12, 2.47)]),
        Line(point(5.15, -2.46), point(5.15, 2.24), stroke_color="#574747", stroke_width=4),
    )
    old = RoundedRectangle(width=1.18, height=1.70, corner_radius=0.15, stroke_width=5,
                           stroke_color=YELLOW, fill_opacity=0).move_to(STAR)
    plate = RoundedRectangle(width=1.18, height=1.70, corner_radius=0.15, stroke_width=3,
                             stroke_color=CUP_LIP, fill_color=TEAL, fill_opacity=1).move_to(CUP)
    rocker = RoundedRectangle(width=0.44, height=0.77, corner_radius=0.095, stroke_width=0,
                              fill_color=CUP_INNER, fill_opacity=1).move_to(CUP)
    toggle = RoundedRectangle(width=0.35, height=0.37, corner_radius=0.067, stroke_width=0,
                              fill_color=CUP_LIP, fill_opacity=1).move_to(CUP + UP * 0.13)
    return surface(), frame, old, VGroup(plate, rocker, toggle)


def star_note():
    edge = RoundedRectangle(width=1.89, height=1.89, corner_radius=0.10, stroke_width=0,
                             fill_color="#8E672A", fill_opacity=1).move_to(STAR + DOWN * 0.075)
    paper = RoundedRectangle(width=1.89, height=1.89, corner_radius=0.10, stroke_width=0,
                              fill_color=YELLOW, fill_opacity=1).move_to(STAR)
    angles = PI / 2 + np.arange(10) * TAU / 10
    radii = np.tile([0.73, 0.31], 5)
    glyph = Polygon(*(STAR + point(r * np.cos(a), r * np.sin(a)) for r, a in zip(radii, angles)),
                    stroke_width=3, stroke_color=INK, fill_color=GOLD, fill_opacity=1)
    return VGroup(edge, paper, glyph)


def plastic_cup():
    shadow = Circle(radius=1.10, stroke_width=0, fill_color=RECESS, fill_opacity=1)
    shadow.move_to(CUP + DOWN * 0.12)
    body = Circle(radius=1.10, stroke_width=3, stroke_color=CUP_LIP, fill_color=TEAL, fill_opacity=1)
    body.move_to(CUP)
    inner = Circle(radius=0.84, stroke_width=2, stroke_color="#257C87",
                   fill_color=CUP_INNER, fill_opacity=1).move_to(CUP)
    base = Circle(radius=0.47, stroke_width=2, stroke_color="#246574",
                  fill_color="#205A63", fill_opacity=1).move_to(CUP + DOWN * 0.10)
    glint = Arc(radius=1.035, start_angle=PI / 3, angle=PI / 2, arc_center=CUP,
                stroke_color=CUP_LIP, stroke_width=6)
    return VGroup(shadow, body, inner, base, glint)


def index_card(center, width=1.78, height=1.16):
    return RoundedRectangle(width=width, height=height, corner_radius=0.075, stroke_width=2.5,
                            stroke_color=CARD_EDGE, fill_color=PAPER, fill_opacity=1).move_to(center)


def card_stack():
    return VGroup(*(index_card(STACK + point(0.015, -0.020) * i)
                    for i in range(CARDS_PER_ROUND - 1, -1, -1)))


def fixed_spots():
    return VGroup(*(RoundedRectangle(width=w, height=0.18, corner_radius=0.035,
                                     stroke_width=0, fill_color=GREY, fill_opacity=0.9)
                    .move_to(point(x, -1.39)) for x, w in [(0, 1.24), (3.72, 1.24)]))


def tabletop():
    return surface(), fixed_spots(), star_note(), card_stack(), plastic_cup()


def measure_between(left, right):
    y = 1.63
    bracket = VGroup(Line(point(left, y), point(right, y), color=TEXT, stroke_width=2.5))
    for x in (left, right):
        bracket.add(Line(point(x, y - 0.13), point(x, y + 0.13), color=TEXT, stroke_width=2.5))
    label = place_label(T("about 15 cm", 29, TEXT), bracket, dirs=(UP,), buff=0.20)
    return bracket, label


def position_hand(hand, anchor, target):
    return hand.animate.shift(target - anchor)


def carried_card():
    return index_card(HAND_READY + UP * 0.45, width=1.18, height=0.76).set_z_index(4)


CARD_OFFSET = UP * 0.37
TAP = STAR - CARD_OFFSET
RELEASE = CUP - CARD_OFFSET
RIM_TAP = CUP + point(-1.02, 0.58) - CARD_OFFSET
FAST_PRACTICE = 2.45


def move_card(scene, hand, card, start, target, seconds, path=None):
    """Move the card and the hand holding it along the same route."""
    if path is None:
        scene.play(position_hand(hand, start, target), card.animate.shift(target - start),
                   run_time=seconds)
        return
    grip = VGroup(hand, card)
    scene.remove(hand, card)
    scene.add(grip)
    scene.play(MoveAlongPath(grip, path.copy().shift(grip.get_center() - start)),
               run_time=seconds)
    scene.remove(grip)
    scene.add(hand, card)


def card_drop(scene, hand, card, anchor, seconds):
    inside = CUP + DOWN * 0.13
    scene.play(card.animate.scale(0.62).move_to(inside).set_opacity(0),
               run_time=seconds * 0.49)
    scene.remove(card)
    scene.play(position_hand(hand, anchor, HAND_READY), run_time=seconds * 0.51)


def practice_motion_paths():
    left = curve_path(HAND_READY, point(-1.45, 0.25), point(-2.85, 0.33), TAP)
    across = curve_path(TAP, point(-2.55, 1.74), point(2.37, 1.74), RELEASE)
    return left, across


def practice_guide(opacity=1, return_only=False):
    left, across = practice_motion_paths()
    paths = [left.get_subcurve(0.28, 0.75)]
    if not return_only:
        paths.append(across.get_subcurve(0.20, 0.80))
    return VGroup(*(guide(path.shift(CARD_OFFSET), BLUE, opacity) for path in paths))


def pick_card(scene, stack, seconds=0.25):
    if len(stack):
        stack.remove(stack[-1])
    card = index_card(STACK, width=1.42, height=0.94).set_z_index(4)
    scene.play(FadeIn(card, shift=DOWN * 0.17), run_time=seconds)
    return card


def show_delivery(scene, hand, stack, seconds, rim=False):
    card = pick_card(scene, stack, seconds * 0.16)
    target = RIM_TAP if rim else RELEASE
    move_card(scene, hand, card, HAND_READY, target, seconds * 0.48)
    if rim:
        # The card touches the near edge before entering the opening.
        scene.wait(seconds * 0.10)
    card_drop(scene, hand, card, target, seconds * (0.26 if rim else 0.36))


def practice_round(scene, stack, hand, seconds):
    """Compress a full stack into a time-lapse of representative tap-and-drop trips."""
    left, across = practice_motion_paths()
    card = index_card(STACK, width=1.42, height=0.94).set_z_index(4)
    hand_center = hand.get_center().copy()
    sheets = list(stack)
    trips = 3
    moving = VGroup(stack, hand, card)
    scene.remove(stack, hand)
    scene.add(moving)

    def advance(_, alpha):
        progress = alpha * trips
        phase = progress % 1
        if alpha >= 1:
            at, visible = HAND_READY, 0
        elif phase < 0.32:
            at, visible = left.point_from_proportion(phase / 0.32), 1
        elif phase < 0.41:
            at, visible = TAP, 1
        elif phase < 0.79:
            at, visible = across.point_from_proportion((phase - 0.41) / 0.38), 1
        else:
            at, visible = interpolate(RELEASE, HAND_READY, (phase - 0.79) / 0.21), 0
        hand.move_to(hand_center + at - HAND_READY)
        card.move_to(at + CARD_OFFSET).set_opacity(visible)
        completed = int(progress + 0.21)
        remaining = len(sheets) - round(len(sheets) * completed / trips)
        for i, sheet in enumerate(sheets):
            sheet.set_opacity(i < remaining)

    scene.play(UpdateFromAlphaFunc(moving, advance), run_time=seconds, rate_func=linear)
    scene.remove(moving)
    scene.add(hand)


def restack(scene, stack, seconds):
    gathered = stack.copy().scale(0.60).move_to(CUP)
    scene.play(FadeIn(gathered), run_time=seconds * 0.25)
    scene.play(ReplacementTransform(gathered, stack), run_time=seconds * 0.75)


def taps_badge():
    return boxed_label("24 taps", BLUE, size=32, fill_opacity=0.20).move_to(point(STAR[0], -2.06))


def prediction_question():
    left, right = QUESTION.split(" or ")
    clauses = VGroup(question_card(left, color=YELLOW, size=42),
                     question_card(f"or {right}", color=YELLOW, size=42))
    clauses.arrange(RIGHT, buff=0.19, aligned_edge=UP).move_to(point(0, 1.96))
    panel = SurroundingRectangle(clauses, buff=0.30, corner_radius=0.16,
                                 stroke_width=2, stroke_color="#A38043", fill_color="#75582F",
                                 fill_opacity=1).stretch_to_fit_height(1.16).set_z_index(-1)
    return panel, *clauses


def prediction_world():
    return VGroup(*tabletop(), hand_icon(PREDICT_HAND, 0.91), taps_badge())


def slip_mark(at):
    return Circle(radius=0.23, stroke_color=RED, stroke_width=6, fill_opacity=0).move_to(at).set_z_index(7)


def rim_highlight():
    return Arc(radius=1.10, start_angle=PI * 0.68, angle=PI * 0.30, arc_center=CUP,
               stroke_color=GREEN, stroke_width=9).set_z_index(3)


def pocket_icon(center):
    outline = [(-0.58, 0.43), (0.58, 0.43), (0.51, -0.39), (0, -0.62), (-0.51, -0.39)]
    return Polygon(*(center + point(*xy) for xy in outline), stroke_width=3,
                   stroke_color=GREY, fill_color=RECESS, fill_opacity=1).set_z_index(3)


def stopwatch():
    rim = Circle(radius=0.35, stroke_width=3, stroke_color=TEXT, fill_color=RECESS, fill_opacity=1)
    cap = RoundedRectangle(width=0.22, height=0.13, corner_radius=0.035, stroke_width=0,
                           fill_color=TEXT, fill_opacity=1).move_to(UP * 0.41)
    needle = Line(ORIGIN, point(0.11, 0.15), color=GOLD, stroke_width=4)
    return VGroup(rim, cap, needle).move_to(WATCH).set_z_index(6)


def reach(scene, hand, seconds):
    scene.play(MoveAlongPath(hand, reach_path().shift(hand.get_center() - REACH_START)),
               run_time=seconds, rate_func=rush_into)


class S00Hook(SpokenScene, TitleCard):
    LESSON = LESSON
    TITLE = TITLE

    def construct(self):
        wall, door, old, switch = doorway()
        hand = hand_icon(REACH_START)
        route = guide(reach_path(), BLUE)
        old_label = place_label(T("Old switch spot", 30, YELLOW), old, dirs=(UP,), buff=0.25)
        new_label = place_label(T("New switch", 30, CUP_LIP), switch, dirs=(UP,), buff=0.25)
        self.add(wall, door, old, switch, hand, scope_tag(size=28, color=TEXT))
        self.at("why reach")
        self.play(Create(route), run_time=0.38)
        reach(self, hand, 0.67)
        self.play(FadeIn(old_label), run_time=0.36)
        self.at("reach for a light switch")
        self.play(FadeIn(new_label), run_time=0.53)
        self.at("moved last week")
        self.play(switch[0].animate.set_stroke(CUP_LIP, 9), run_time=0.83, rate_func=there_and_back)
        self.at("your hand still shoots", lead=0.28)
        self.play(position_hand(hand, OLD_TOUCH, REACH_START), run_time=0.52)
        reach(self, hand, 0.72)
        self.at("you know it moved")
        self.play(switch[0].animate.set_stroke(CUP_LIP, 8), run_time=0.73, rate_func=there_and_back)
        self.play(FadeOut(old_label), FadeOut(new_label), run_time=0.35)
        self.finish()


class S01Title(TitleCard):
    LESSON = LESSON
    TITLE = TITLE

    def construct(self):
        hand = hand_icon(OLD_TOUCH)
        title = fit_text(self.TITLE, max_w=11.0, size=53, min_size=34, font=TITLE_FONT,
                         color=TEXT).move_to(point(0, 3.30))
        self.add(*doorway(), hand, guide(reach_path(), BLUE), scope_tag(size=28, color=TEXT))
        self.play(FadeIn(title), position_hand(hand, OLD_TOUCH, REACH_START), run_time=0.75)
        self.wait(1.25)


class S02HabitAndCue(SpokenScene):
    def construct(self):
        wall, door, old, switch = doorway()
        hand = hand_icon(REACH_START)
        route = guide(reach_path(), BLUE)
        tag = scope_tag(size=28, color=TEXT)
        habit = heading("Habit: quick practiced action", BLUE)
        cue = heading("Cue: kicks off a move", YELLOW)
        self.add(wall, door, old, switch, hand, route, tag)
        self.at("two ideas explain")
        self.play(route[0].animate.set_stroke(BLUE, 8), run_time=0.68)
        reach(self, hand, 0.72)
        self.at("a habit is")
        self.play(FadeIn(habit), run_time=0.46)
        self.at("starts quickly")
        self.play(position_hand(hand, OLD_TOUCH, REACH_START), run_time=0.74)
        reach(self, hand, 0.58)
        self.at("a cue is")
        self.play(FadeOut(route), FadeOut(hand), FadeOut(habit),
                  door[1].animate.set_stroke(GOLD, 11), run_time=0.65)
        self.play(FadeIn(cue), run_time=0.45)
        self.at("doorway", lead=-0.68)
        self.play(AnimationGroup(FadeOut(door), FadeOut(cue), FadeOut(tag),
                                 ReplacementTransform(old, star_note()),
                                 ReplacementTransform(switch, plastic_cup()), run_time=0.48),
                  Succession(Wait(0.27), FadeIn(card_stack(), shift=DOWN * 0.27, run_time=0.38)))
        self.finish()


class S03TableSetup(SpokenScene):
    def construct(self):
        board, tape, note, stack, cup = tabletop()
        self.add(board, note, stack, cup)
        self.at("you can watch")
        self.play(FadeOut(stack, shift=DOWN * 0.65), FadeOut(cup, shift=RIGHT * 0.75),
                  note.animate.shift(LEFT * 0.52), run_time=1.05)
        self.at("stack 12 cards", lead=0.88)
        self.play(FadeIn(stack, shift=DOWN * 0.75), run_time=0.67)
        count = T("12 cards", 34, PAPER).move_to(point(0, 1.96))
        self.play(FadeIn(count), run_time=0.37)
        self.at("with a bright star", lead=0.54)
        left_bracket, left_label = measure_between(STAR[0], STACK[0])
        self.play(FadeOut(count), note.animate.shift(RIGHT * 0.52), run_time=0.61)
        self.at("about 15 cm left")
        self.play(Create(left_bracket), FadeIn(left_label), run_time=0.60)
        self.at("set a plastic cup", lead=0.79)
        self.play(FadeOut(left_bracket), FadeOut(left_label), FadeIn(cup, shift=RIGHT * 0.75), run_time=0.74)
        right_bracket, right_label = measure_between(STACK[0], CUP[0])
        self.at("about 15 cm right")
        self.play(Create(right_bracket), FadeIn(right_label), run_time=0.58)
        warning = T("No glass or ceramic", 30, PAPER).move_to(point(2.0, 2.04))
        self.at("never glass or ceramic")
        self.play(FadeOut(right_bracket), swap(right_label, warning, run_time=0.72), run_time=0.72)
        self.play(cup[2].animate.set_fill("#489999"), cup[3].animate.set_fill("#40858D"), run_time=0.67)
        self.at("fixed spots")
        self.play(FadeOut(warning), cup[2].animate.set_fill(CUP_INNER),
                  cup[3].animate.set_fill("#205A63"), run_time=0.42)
        self.play(LaggedStart(*(GrowFromCenter(strip) for strip in tape), lag_ratio=0.48), run_time=1.04)
        self.play(*(strip.animate.set_fill(TEXT) for strip in tape), run_time=0.72, rate_func=there_and_back)
        self.finish()


class S04PracticeRounds(SpokenScene):
    def construct(self):
        board, tape, note, stack, cup = tabletop()
        hand = hand_icon(HAND_READY, 0.91)
        route = practice_guide()
        left, across = practice_motion_paths()
        self.add(board, tape, note, stack, cup)
        self.at("pick up a card")
        self.play(FadeIn(hand, shift=DOWN * 0.27), run_time=0.43)
        card = pick_card(self, stack, 0.5)
        self.play(card.animate.shift(UP * 0.18), run_time=0.35)
        self.at("tap it on the star")
        self.play(Create(route[0]), run_time=0.26)
        move_card(self, hand, card, HAND_READY, TAP, 0.62, left)
        self.play(note[2].animate.set_stroke(INK, 8), run_time=0.26, rate_func=there_and_back)
        self.at("drop it into the cup")
        self.play(Create(route[1]), run_time=0.23)
        move_card(self, hand, card, TAP, RELEASE, 0.81, across)
        card_drop(self, hand, card, RELEASE, 0.69)
        self.at("finish the stack")
        self.play(FadeOut(route[0]), FadeOut(route[1]), run_time=0.28)
        practice_round(self, stack, hand, 0.95)
        stack = card_stack()
        self.at("restack and repeat", lead=0.05)
        restack(self, stack, 0.67)
        practice_round(self, stack, hand, 1.50)
        terms = VGroup(boxed_label("12", PAPER, size=44, box=(1.45, 0.92), fill_opacity=0.26),
                       boxed_label("+ 12", PAPER, size=44, box=(2.0, 0.92), fill_opacity=0.26),
                       boxed_label("= 24 taps", BLUE, size=44, box=(3.45, 0.92), fill_opacity=0.34))
        terms.arrange(RIGHT, buff=0.25).move_to(point(0, 1.99))
        self.at("12 taps plus", lead=0.05)
        self.play(FadeIn(terms[0]), run_time=0.26)
        self.at("plus 12 more")
        self.play(FadeIn(terms[1]), run_time=0.32)
        self.at("make 24 star")
        self.play(FadeIn(terms[2]), run_time=0.55)
        self.at("over time")
        self.play(FadeOut(VGroup(*terms)), run_time=0.43)
        route = practice_guide()
        self.play(Create(route), run_time=0.54)
        self.at("repeating one move", lead=0.31)
        # Replay the practiced sequence as the narrator connects it to the cue.
        replay = carried_card().move_to(STACK)
        self.play(FadeIn(replay), run_time=0.19)
        move_card(self, hand, replay, HAND_READY, TAP, 0.83, left)
        self.at("beside a cue")
        self.play(note[2].animate.set_stroke(INK, 8), run_time=0.42, rate_func=there_and_back)
        self.at("can train your hand")
        move_card(self, hand, replay, TAP, RELEASE, 1.62, across)
        card_drop(self, hand, replay, RELEASE, 0.83)
        self.finish()


class S05PredictHabit(SpokenScene):
    def construct(self):
        board, tape, note, stack, cup = tabletop()
        hand = hand_icon(HAND_READY, 0.91)
        route = practice_guide()
        badge = taps_badge()
        self.add(board, tape, note, cup, hand, route)
        self.at("tapped that bright star")
        self.play(note[2].animate.set_stroke(INK, 8), run_time=0.64, rate_func=there_and_back)
        self.at("24 times across")
        self.play(FadeIn(badge), FadeOut(route), run_time=0.54)
        self.at("across two quick rounds")
        restack(self, stack, 1.49)
        self.at("pause before the rule")
        self.play(position_hand(hand, HAND_READY, PREDICT_HAND), run_time=0.93)
        panel, left, right = prediction_question()
        self.at("did those two rounds")
        self.play(FadeIn(left, shift=UP * 0.14), run_time=0.69)
        self.at("or only a freshly")
        self.play(FadeIn(right, shift=UP * 0.14), run_time=0.76)
        self.at("freshly practiced move", lead=-0.90)
        self.play(FadeIn(panel), run_time=1.35, rate_func=linear)
        self.finish()


class S06PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(prediction_world(), *prediction_question())
        self.wait(4.5)


class S07RevealGradual(SpokenScene):
    def construct(self):
        board, tape, note, stack, cup = tabletop()
        hand = hand_icon(PREDICT_HAND, 0.91)
        props = VGroup(tape, note, stack, cup, hand)
        question = VGroup(*prediction_question())
        fresh = heading("Fresh move", BLUE, 43)
        badge = taps_badge()
        self.add(board, props, badge, question)
        self.at("only a freshly practiced")
        self.play(FadeOut(question), FadeOut(badge), run_time=0.14, rate_func=linear)
        self.play(FadeIn(fresh), run_time=0.44)
        self.at("real habits usually grow")
        plot = Plot(box=(-5.22, 5.35, -1.86, 2.07), xr=(0, 3 * CARDS_PER_ROUND), yr=(0, 1),
                    xlabel="Repeated practice", ylabel="How automatic", color=TEXT, label_size=30)
        title = heading("Habits grow gradually", TEXT, 39)
        tag = scope_tag(size=28, color=TEXT)

        # The lesson gives 12 repetitions per round and a qualitative trend.
        # Model a fixed share of the possible gain for each repetition; the
        # three rates illustrate a range, with no inferred strength or timeline.
        def growth(repetitions, rate=1):
            return 1 - (1 - rate / CARDS_PER_ROUND) ** repetitions

        trace = plot.curve(growth, color=BLUE, width=8)
        self.play(FadeOut(props), FadeOut(fresh), board[1].animate.set_fill(RECESS), run_time=0.43)
        self.play(FadeIn(plot), FadeIn(title), FadeIn(tag), run_time=0.44)
        self.play(Create(trace), run_time=3.73, rate_func=linear)
        self.at("how long they take")
        repeats = np.linspace(0, plot.xr[1], 60)
        vertices = [plot.pt(n, growth(n, 1.7)) for n in repeats]
        vertices += [plot.pt(n, growth(n, 0.45)) for n in reversed(repeats)]
        band = Polygon(*vertices, stroke_width=0, fill_color=BLUE, fill_opacity=0.32).set_z_index(-1)
        variation = T("Timing varies widely", 32, TEXT).move_to(point(3.19, -0.99))
        self.play(FadeIn(band), run_time=1.18)
        self.play(FadeIn(variation), run_time=0.49)
        self.at("two short rounds")
        self.play(FadeOut(VGroup(plot, trace, band, title, tag, variation)), run_time=0.52)
        hand.shift(HAND_READY - PREDICT_HAND)
        self.play(FadeIn(props), board[1].animate.set_fill(SLATE), run_time=0.73)
        self.at("yet they create")
        card = pick_card(self, stack, 0.20)
        left, across = practice_motion_paths()
        move_card(self, hand, card, HAND_READY, TAP, 0.67, left)
        self.at("a fresh move to test")
        route = practice_guide(return_only=True)
        self.play(Create(route), FadeIn(heading("Fresh move to test", BLUE)), run_time=0.37)
        move_card(self, hand, card, TAP, RELEASE, 0.82, across)
        card_drop(self, hand, card, RELEASE, 0.85)
        self.play(ReplacementTransform(stack, card_stack()), run_time=0.27)
        self.finish()


class S08RuleFlipAndSlip(SpokenScene):
    def construct(self):
        board, tape, note, stack, cup = tabletop()
        hand = hand_icon(HAND_READY, 0.91)
        old_rule = practice_guide(return_only=True)
        old_title = heading("Fresh move to test", BLUE)
        new_rule = direct_guide()
        rule_label = heading("New rule: skip star", GREEN)
        slip_label = heading("One slip per card", RED, 41)
        self.add(board, tape, note, stack, cup, hand, old_rule, old_title)
        self.at("the rule flips")
        self.play(FadeOut(old_rule), FadeOut(old_title), run_time=0.33)
        self.play(Create(new_rule), run_time=0.46)
        self.play(FadeIn(rule_label), run_time=0.42)
        self.at("count one slip")
        self.play(FadeOut(new_rule), swap(rule_label, slip_label, run_time=0.60), run_time=0.60)
        card = carried_card().move_to(STACK)
        self.play(FadeIn(card), run_time=0.22)
        self.at("that taps the star's spot")
        move_card(self, hand, card, HAND_READY, TAP, 0.71)
        hit = slip_mark(STAR + LEFT * 0.80)
        self.play(Create(hit), run_time=0.24)
        self.play(FadeOut(hit), position_hand(hand, TAP, HAND_READY), card.animate.move_to(STACK), run_time=0.47)
        self.at("twitches toward it")
        twitch = HAND_READY + LEFT * 0.52
        move_card(self, hand, card, HAND_READY, twitch, 0.26)
        hit = slip_mark(twitch + point(-0.40, 0.58))
        self.play(FadeIn(hit), run_time=0.24)
        self.play(FadeOut(hit), position_hand(hand, twitch, HAND_READY), card.animate.move_to(STACK), run_time=0.50)
        self.at("pauses heading toward it")
        stall = HAND_READY + point(-1.72, 0.26)
        move_card(self, hand, card, HAND_READY, stall, 0.55)
        hit = slip_mark(stall + point(-0.42, 0.66))
        self.play(FadeIn(hit), run_time=0.27)
        self.wait(0.53)
        self.play(FadeOut(hit), position_hand(hand, stall, HAND_READY), card.animate.move_to(STACK), run_time=0.63)
        self.at("keep the star in sight")
        self.play(FadeOut(card), swap(slip_label, rule_label, run_time=0.73), Create(new_rule), run_time=0.73)
        self.at("move each card straight")
        show_delivery(self, hand, stack, 1.50)
        self.finish()


class S09ThreeWays(SpokenScene):
    def construct(self):
        board, tape, note, stack, cup = tabletop()
        stack.remove(stack[-1])
        hand = hand_icon(HAND_READY, 0.91)
        direct = direct_guide()
        rule = heading("New rule: skip star", GREEN)
        watch = heading("1: Watch closely", GREEN)
        hidden = heading("2: Hide the cue", GREEN)
        rim_label = heading("3: Tap cup rim", GREEN)
        pocket_center = point(-5.50, -0.10)
        pocket = pocket_icon(pocket_center)
        self.add(board, tape, note, stack, cup, hand, direct, rule)
        self.at("this game tests")
        last_card = index_card(CUP).scale(0.62)
        self.play(FadeIn(last_card), run_time=0.25)
        self.play(last_card.animate.scale(1 / 0.62).move_to(STACK), run_time=0.94)
        self.remove(stack, last_card)
        stack = card_stack()
        self.add(stack)
        intro = heading("Three ways to test", TEXT)
        self.play(swap(rule, intro, run_time=0.62))
        self.at("watch closely beside", lead=0.45)
        self.play(swap(intro, watch, run_time=0.56))
        show_delivery(self, hand, stack, 1.40)

        self.at("practice star taps again")
        practice = practice_guide()
        self.play(FadeOut(watch), FadeOut(direct), run_time=0.32)
        full = card_stack()
        self.play(ReplacementTransform(stack, full), Create(practice), run_time=0.78)
        practice_round(self, full, hand, FAST_PRACTICE)
        stack = card_stack()
        restack(self, stack, 0.75)
        self.at("hide the star")
        self.play(FadeOut(practice), FadeIn(pocket), run_time=0.30)
        self.play(note.animate.scale(0.46).move_to(pocket_center + DOWN * 0.24).set_opacity(0),
                  run_time=0.67)
        self.remove(note)
        self.play(FadeIn(hidden), Create(direct), run_time=0.42)
        show_delivery(self, hand, stack, 0.95)

        # Refresh while the star is visible, then introduce the third test.
        self.at("in the third test", lead=0.49)
        note = star_note()
        practice = practice_guide()
        full = card_stack()
        self.play(FadeOut(hidden), FadeOut(pocket), FadeOut(direct), FadeIn(note),
                  ReplacementTransform(stack, full), Create(practice), run_time=0.39)
        practice_round(self, full, hand, 0.86)
        stack = card_stack()
        self.play(FadeOut(practice), FadeIn(stack), run_time=0.23)
        self.at("tap the cup's edge", lead=0.35)
        rim = rim_highlight()
        self.play(LaggedStart(Create(rim), FadeIn(rim_label), lag_ratio=0.42), run_time=0.40)
        show_delivery(self, hand, stack, 1.20, rim=True)
        self.finish()


class S10FairLimitsAndSwap(SpokenScene):
    def construct(self):
        board, tape, note, stack, cup = tabletop()
        stack.remove(stack[-1])
        child = hand_icon(HAND_READY, 0.91)
        props = VGroup(tape, note, stack, cup, child)
        rim = rim_highlight()
        third = heading("3: Tap cup rim", GREEN)
        self.add(board, props, rim, third)
        xs = (-3.55, 0, 3.55)
        bottom = -1.66
        baseline = Line(point(-5.25, bottom), point(5.25, bottom), color=TEXT, stroke_width=2.5)
        labels = VGroup(*(T(str(i), 34, TEXT).move_to(point(x, -2.17)) for i, x in enumerate(xs, 1)))
        tag = scope_tag(size=28, color=TEXT)

        # These silhouettes use permutations of the lesson's sample counts.
        # There are no count ticks, and every option changes rank.
        def bar(x, level):
            height = (level + 1) * 0.93
            return RoundedRectangle(width=2.00, height=height, corner_radius=0.10, stroke_width=3,
                                    stroke_color=BLUE, fill_color="#28758B", fill_opacity=1).move_to(
                                        point(x, bottom + height / 2))

        bars = VGroup(*(bar(x, 0) for x in xs))
        self.at("after all three tests")
        self.play(FadeOut(props), FadeOut(rim), FadeOut(third),
                  board[1].animate.set_fill(RECESS), run_time=0.59)
        self.play(FadeIn(baseline), FadeIn(bars), FadeIn(labels), FadeIn(tag), run_time=0.47)
        self.at("one table game")
        self.play(*(Transform(b, bar(x, n)) for b, x, n in zip(bars, xs, (3, 0, 1))), run_time=1.47)
        self.at("which option works best")
        self.play(*(Transform(b, bar(x, n)) for b, x, n in zip(bars, xs, (1, 3, 0))), run_time=1.72)
        self.at("counts vary across players")
        variation = heading("Varies across players", TEXT, 39)
        self.play(FadeIn(variation, run_time=0.35),
                  *(Transform(b, bar(x, n), run_time=1.58) for b, x, n in zip(bars, xs, (0, 1, 3))))
        self.at("later rounds can feel")
        self.play(FadeOut(baseline), FadeOut(labels), FadeOut(bars), FadeOut(tag), FadeOut(variation),
                  run_time=0.33)
        direct = direct_guide()
        self.play(board[1].animate.set_fill(SLATE), FadeIn(props), Create(direct), run_time=0.42)
        show_delivery(self, child, stack, 1.20)
        self.at("extra practice skipping")
        show_delivery(self, child, stack, 1.42)
        full = card_stack()
        self.play(ReplacementTransform(stack, full), run_time=0.55)
        self.at("swapping seats")
        adult_start = point(-2.27, -0.44)
        child_watch = WATCH + point(-0.43, 0.55)
        adult = hand_icon(adult_start, 1.02)
        clock = stopwatch()
        self.play(FadeIn(clock), position_hand(child, HAND_READY, child_watch), run_time=0.88)
        self.play(FadeIn(adult), run_time=0.25)
        self.play(position_hand(adult, adult_start, HAND_READY), run_time=0.58)
        self.at("an adult try the switch")
        self.play(FadeIn(heading("Swap seats", CORAL)), run_time=0.46)
        self.at("whether you slip")
        self.play(clock[-1].animate.rotate(-PI * 0.65, about_point=clock[-1].get_start()),
                  run_time=1.70, rate_func=linear)
        self.finish()


class S11ReturnAndHandoff(SpokenScene):
    def construct(self):
        board, tape, note, stack, cup = tabletop()
        hand = hand_icon(HAND_READY, 1.02)
        child = hand_icon(WATCH + point(-0.43, 0.55), 0.91)
        clock = stopwatch()
        clock[-1].rotate(-PI * 0.65, about_point=clock[-1].get_start())
        direct = direct_guide()
        title = heading("Swap seats", CORAL)
        self.add(board, tape, note, stack, cup, hand, child, clock, title, direct)
        self.at("even a clean round")
        self.play(FadeOut(child), FadeOut(clock), FadeOut(title), run_time=0.23)
        show_delivery(self, hand, stack, 1.02)
        self.at("does not erase")
        memory = practice_guide(0.55, return_only=True)
        self.play(Create(memory), run_time=1.12)
        self.at("replacing a move")
        show_delivery(self, hand, stack, 1.30)
        show_delivery(self, hand, stack, 1.10)
        self.at("what sits beside your hand")
        self.play(FadeOut(direct), note[2].animate.set_stroke(INK, 8), run_time=0.72)
        self.at("what you repeat")
        self.play(note[2].animate.set_stroke(INK, 3), run_time=0.36)
        show_delivery(self, hand, stack, 1.30)
        self.at("set up the table")
        self.play(FadeOut(memory), FadeOut(hand, shift=DOWN * 0.15), run_time=0.50)
        restacked = card_stack()
        self.play(ReplacementTransform(stack, restacked), run_time=0.64)
        self.at("predict before each test")
        invitation = boxed_label("Predict and count", YELLOW, size=35, fill_opacity=0.19).move_to(point(0, 1.96))
        self.play(FadeIn(invitation), run_time=0.80)
        self.finish()


class S12End(EndCard):
    LINE = "Doing the same move beside one cue can build a habit."
