"""Clinical Alarms and How They Persist, staged on one schematic case panel.

Colour map: GOLD/amber = cue or exposure, RED/coral = alarm or symptom,
BLUE = action or time devoted to it, TEAL = safety or support, ivory = case.
The ribbons and schedule strips are qualitative illustrations.
"""
from bp_parts import *
from bp_style import EndCard


AMBER, CORAL = GOLD, RED
IVORY = "#E8DCC6"
PAPER_EDGE = "#CDBFA6"
PAPER_LIGHT = "#F5ECD9"
INK = "#222733"
SLATE = "#28333F"
SLATE_LIGHT = "#364451"
SMOKY = "#667688"
ALARM_FOLD = "#C64B48"
PANEL_X, PANEL_Y = -2.45, -0.24
LOCK_AT = np.array([-1.12, -0.17, 0])
CUE_AT = np.array([4.30, 0.43, 0])
ACTION_REST = np.array([1.97, -1.64, 0])
ACTION_LOCK = LOCK_AT + [0.24, -0.26, 0]
QUESTION = "What set off each alarm?"
SYMPTOM_SCHEDULE_AT = np.array([2.10, 0.20, 0])


def point(x, y):
    return np.array([x, y, 0.0])


def tile(w, h, at, color, radius=0.16):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, stroke_width=0,
        fill_color=color, fill_opacity=1,
    ).move_to(at)


def silhouette_outline(start, segments, color):
    outline = VMobject(stroke_width=0, fill_color=color, fill_opacity=1)
    outline.start_new_path(point(*start))
    for handle_a, handle_b, end in segments:
        outline.add_cubic_bezier_curve_to(point(*handle_a), point(*handle_b), point(*end))
    outline.close_path()
    return outline


def case_panel(kind="door"):
    """Rebuild the same work surface, in closing, train, case, or highway form."""
    middle = point(PANEL_X, PANEL_Y)
    if kind == "highway":
        shadow = tile(10.40, 5.40, point(0.12, -0.41), "#090B10", 0.35)
        base = tile(10.40, 5.40, point(0, -0.24), IVORY, 0.35)
        top = tile(9.94, 4.94, point(0, -0.24), SLATE, 0.22)
        return VGroup(shadow, base, top)

    shadow = tile(4.80, 5.82, middle + [0.13, -0.15, 0], "#090B10", 0.24)
    base = tile(4.80, 5.82, middle, PAPER_EDGE, 0.24)
    top = tile(4.56, 5.59, middle + [-0.04, 0.06, 0], IVORY, 0.19)
    if kind == "case":
        mat = tile(4.12, 5.12, middle + [-0.04, 0.06, 0], PAPER_LIGHT, 0.14)
        return VGroup(shadow, base, top, mat)
    if kind == "train":
        gate = tile(4.10, 5.01, middle + [0, 0.02, 0], SLATE, 0.13)
        floor = tile(3.90, 0.32, middle + [0, -2.25, 0], SMOKY, 0.07)
        return VGroup(shadow, base, top, gate, floor)

    def inset(y, height):
        return VGroup(
            tile(3.10, height, point(-2.67, y), PAPER_EDGE, 0.11),
            tile(2.94, height - 0.16, point(-2.70, y + 0.02), PAPER_LIGHT, 0.08),
        )

    return VGroup(shadow, base, top, inset(1.31, 1.67), inset(-1.61, 1.82))


def train_leaves(opened=False):
    leaves = VGroup()
    for side in (-1, 1):
        x = PANEL_X + 0.99 * side
        width = 0.60 if opened else 1.94
        if opened:
            x = PANEL_X + 1.72 * side
        leaf = tile(width, 4.71, point(x, -0.19), IVORY, 0.10)
        glass = tile(width - 0.26, 1.67, point(x, 0.89), SLATE_LIGHT, 0.12)
        foot = tile(width - 0.18, 0.13, point(x, -2.25), PAPER_EDGE, 0.04)
        leaves.add(VGroup(leaf, glass, foot))
    return leaves


def lock(turned=0):
    back = Circle(radius=0.62, stroke_width=0, fill_color=INK, fill_opacity=1).move_to(LOCK_AT)
    face = Circle(radius=0.53, stroke_width=0, fill_color=AMBER, fill_opacity=1).move_to(LOCK_AT)
    grip = tile(0.23, 0.65, LOCK_AT, INK, 0.11).rotate(turned, about_point=LOCK_AT)
    glint = tile(0.09, 0.43, LOCK_AT + [-0.03, 0.025, 0], PAPER_LIGHT, 0.04)
    glint.rotate(turned, about_point=LOCK_AT)
    return VGroup(back, face, VGroup(grip, glint))


def checking_hand(at=ACTION_REST):
    hand = silhouette_outline(
        (1.16, -0.92),
        [
            ((0.89, -0.81), (0.54, -0.70), (0.31, -0.53)),
            ((0.03, -0.37), (-0.34, -0.15), (-0.21, 0.02)),
            ((-0.13, 0.12), (0.10, -0.06), (0.31, -0.15)),
            ((0.15, 0.00), (-0.08, 0.18), (-0.15, 0.32)),
            ((-0.25, 0.48), (-0.08, 0.59), (0.06, 0.46)),
            ((0.27, 0.27), (0.43, 0.08), (0.59, 0.00)),
            ((0.75, 0.18), (0.98, 0.02), (1.07, -0.14)),
            ((1.22, -0.32), (1.39, -0.40), (1.55, -0.45)),
            ((1.42, -0.63), (1.32, -0.82), (1.16, -0.92)),
        ],
        BLUE,
    )
    cuff = tile(0.52, 0.64, point(1.42, -0.70), SLATE_LIGHT, 0.08).rotate(-0.66)
    seam = Line(point(1.25, -0.91), point(1.56, -0.48), color=BLUE, stroke_width=3)
    return VGroup(hand, cuff, seam).shift(at)


def check_turn(scene, latch, hand, reach=0.75, turn=0.55, withdraw=0.95):
    scene.play(hand.animate.shift(ACTION_LOCK - ACTION_REST), run_time=reach)
    scene.play(Rotate(latch[2], angle=-0.86, about_point=LOCK_AT), run_time=turn)
    scene.play(hand.animate.shift(ACTION_REST - ACTION_LOCK), run_time=withdraw)


def ribbon(at, width=1.68, height=3.42, color=CORAL, turned=0):
    """A broad folded ribbon, with no axis or measured units."""
    front = silhouette_outline(
        (-0.46, -0.48),
        [
            ((-0.22, -0.43), (0.32, -0.30), (0.19, -0.10)),
            ((0.10, 0.04), (-0.51, 0.14), (-0.29, 0.35)),
            ((-0.18, 0.47), (0.16, 0.50), (0.49, 0.50)),
            ((0.34, 0.39), (0.30, 0.36), (0.46, 0.26)),
            ((0.24, 0.26), (0.02, 0.26), (0.03, 0.15)),
            ((0.08, 0.05), (0.49, 0.01), (0.48, -0.16)),
            ((0.45, -0.39), (-0.11, -0.52), (-0.46, -0.48)),
        ],
        color,
    )
    fold = silhouette_outline(
        (-0.32, 0.26),
        [
            ((-0.20, 0.16), (-0.06, 0.15), (0.03, 0.15)),
            ((0.05, 0.09), (0.19, 0.05), (0.29, 0.01)),
            ((-0.02, 0.00), (-0.37, 0.14), (-0.32, 0.26)),
        ],
        ALARM_FOLD if color == CORAL else "#25888F",
    )
    return (
        VGroup(front, fold).stretch_to_fit_width(width).stretch_to_fit_height(height)
        .rotate(turned).move_to(at)
    )


def alarm(width=1.65, height=3.35, at=point(2.78, 0.40)):
    return ribbon(at, width, height)


def right_label(text, color=TEXT, y=-2.47):
    return caption(text, size=32, color=color, y=y).set_x(3.44)


def heading(text):
    return fit_text(text, size=39, min_size=32, max_w=10.8).move_to(point(0, 3.27))


def schematic():
    return scope_tag(size=28, color=TEXT)


def card(at, icon=None, w=1.90, h=2.43, color=AMBER):
    back = tile(w, h, at + [0.04, -0.06, 0], INK)
    surface = tile(w, h, at, color)
    mark = tile(0.44, 0.08, at + [-(w / 2 - 0.39), h / 2 - 0.30, 0], INK, 0.04)
    if icon is None:
        return VGroup(back, surface, mark)
    return VGroup(back, surface, mark, icon.move_to(at))


def worry_fan(count):
    fan = VGroup()
    for x, y, angle in [(-3.54, 0.05, 0.26), (-2.52, 0.34, 0.05), (-1.47, 0.08, -0.24)][:count]:
        fan.add(card(point(x, y)).rotate(angle))
    return fan


def thought_icon():
    bubble = tile(1.17, 0.72, ORIGIN, INK, 0.32)
    dots = VGroup(*(Dot(point(x, 0), radius=0.075, color=AMBER) for x in [-0.30, 0, 0.30]))
    tail = VGroup(Dot(point(-0.38, -0.44), radius=0.09, color=INK),
                  Dot(point(-0.54, -0.59), radius=0.058, color=INK))
    return VGroup(bubble, dots, tail)


def event_icon():
    return Polygon(
        point(-0.04, 0.71), point(-0.53, -0.08), point(-0.10, -0.08),
        point(-0.19, -0.74), point(0.51, 0.21), point(0.10, 0.21),
        stroke_width=0, fill_color=INK, fill_opacity=1,
    )


def torso(emphasized=False):
    shape = silhouette_outline(
        (-1.21, -1.65),
        [
            ((-1.21, -0.81), (-1.48, 0.15), (-1.43, 0.81)),
            ((-1.37, 1.26), (-0.77, 1.31), (-0.43, 1.57)),
            ((-0.35, 1.66), (-0.37, 1.91), (-0.36, 2.10)),
            ((-0.12, 2.05), (0.12, 2.05), (0.36, 2.10)),
            ((0.37, 1.91), (0.35, 1.66), (0.43, 1.57)),
            ((0.77, 1.31), (1.37, 1.26), (1.43, 0.81)),
            ((1.48, 0.15), (1.21, -0.81), (1.21, -1.65)),
            ((0.65, -1.83), (-0.65, -1.83), (-1.21, -1.65)),
        ],
        SLATE,
    ).move_to(point(PANEL_X, -0.16))
    at = point(-2.30, 0.20)
    marker = Dot(at, radius=0.22, color=CORAL)
    ring = Circle(radius=0.34, color=CORAL, stroke_width=3).move_to(at)
    highlight = Circle(radius=0.59, fill_color=CORAL, fill_opacity=0.26, stroke_width=0).move_to(at)
    if emphasized:
        ring.scale(1.44)
        return VGroup(shape, VGroup(highlight, ring, marker))
    return VGroup(shape, VGroup(ring, marker))


def schedule(at, width=2.52, open_blocks=2):
    base = tile(width, 0.58, at, SLATE_LIGHT, 0.10)
    segment_width = (width - 0.30) / 4
    blocks = VGroup()
    for i in range(4):
        x = at[0] + (i - 1.5) * segment_width
        blocks.add(tile(segment_width - 0.06, 0.33, point(x, at[1]),
                        BLUE if i < open_blocks else SMOKY, 0.035))
    return VGroup(base, blocks)


def calendar():
    at = point(2.98, 0.36)
    backing = tile(4.38, 3.05, at, SLATE_LIGHT, 0.22)
    spine = tile(4.06, 0.32, at + [0, 1.05, 0], BLUE, 0.08)
    rows = VGroup(*(schedule(at + [0, y, 0], width=4.05, open_blocks=0) for y in [0.49, -0.15, -0.79]))
    return VGroup(backing, spine, rows)


def rider(at):
    head = Dot(point(0.08, 1.09), radius=0.33, color=BLUE)
    body = silhouette_outline(
        (-0.42, -0.48),
        [
            ((-0.47, -0.09), (-0.52, 0.42), (-0.21, 0.63)),
            ((0.04, 0.84), (0.34, 0.64), (0.38, 0.33)),
            ((0.41, 0.11), (0.37, -0.24), (0.33, -0.48)),
            ((0.10, -0.54), (-0.19, -0.54), (-0.42, -0.48)),
        ],
        BLUE,
    )
    legs = VGroup(
        tile(0.23, 0.94, point(-0.23, -0.82), BLUE, 0.11),
        tile(0.23, 0.94, point(0.17, -0.82), BLUE, 0.11),
    )
    arm = Line(point(0.13, 0.43), point(0.45, -0.09), color=INK, stroke_width=7)
    return VGroup(legs, body, arm, head).move_to(at)


def riders_at_stop():
    first = rider(point(4.28, -0.51))
    second = rider(point(1.41, -0.51))
    first_alarm = alarm(1.12, 2.85, point(5.40, -0.14))
    second_alarm = alarm(1.12, 2.85, point(2.54, -0.14))
    return VGroup(first, first_alarm), VGroup(second, second_alarm)


def prediction_card():
    return question_card(QUESTION, y=3.21, size=43, color=TEXT).set_x(0)


def eyes_icon():
    eyes = VGroup()
    for x in [-0.46, 0.46]:
        eye = Ellipse(width=0.72, height=0.44, stroke_width=0, fill_color=INK, fill_opacity=1)
        eye.move_to(point(x, 0))
        iris = Dot(point(x + 0.07, 0), radius=0.13, color=PAPER_LIGHT)
        pupil = Dot(point(x + 0.10, 0), radius=0.065, color=INK)
        eyes.add(VGroup(eye, iris, pupil))
    return eyes


def escape_icon():
    opening = tile(0.61, 0.99, point(-0.41, 0), INK, 0.07)
    door = Polygon(point(-0.64, -0.44), point(-0.29, -0.32),
                   point(-0.29, 0.32), point(-0.64, 0.45),
                   fill_color=PAPER_LIGHT, fill_opacity=1, stroke_width=0)
    help_badge = Circle(radius=0.38, stroke_width=0, fill_color=TEAL, fill_opacity=1).move_to(point(0.49, 0))
    cross = VGroup(tile(0.44, 0.12, help_badge.get_center(), INK, 0.04),
                   tile(0.12, 0.44, help_badge.get_center(), INK, 0.04))
    return VGroup(opening, door, help_badge, cross)


def heartbeat_icon():
    pulse_points = [(-0.81, 0), (-0.48, 0), (-0.28, 0.23), (-0.15, -0.31),
                    (0.05, 0.49), (0.19, 0), (0.40, 0), (0.54, 0), (0.82, 0)]
    waveform = VMobject(stroke_color=INK, stroke_width=6)
    waveform.set_points_as_corners([point(*p) for p in pulse_points])
    return waveform


def road():
    start = point(-4.06, -1.52)
    joining = CubicBezier(start, point(-1.96, -1.52),
                          point(-1.54, 0.50), point(1.36, 0.50))
    exit_lane = CubicBezier(start, point(-3.43, -1.51),
                            point(-2.80, -1.68), point(-2.29, -2.14))
    main = tile(9.47, 1.77, point(0, 0.94), SMOKY, 0.07)
    lane_markings = VGroup(*(Line(point(x, 0.96), point(x + 0.34, 0.96), color=SLATE, stroke_width=5)
                             for x in np.arange(-4.43, 4.34, 0.76)))
    strip = joining.copy().set_stroke(AMBER, width=68)
    exit_strip = exit_lane.copy().set_stroke(SMOKY, width=70)
    entry = Line(point(-4.61, -1.52), start, color=AMBER, stroke_width=68)
    return VGroup(main, lane_markings, exit_strip, strip, entry), joining, exit_lane


def car(at):
    shell = tile(1.46, 0.76, at, BLUE, 0.18)
    glass = tile(0.42, 0.58, at + [0.15, 0, 0], INK, 0.09)
    rear = tile(0.15, 0.43, at + [-0.46, 0, 0], SLATE_LIGHT, 0.06)
    lights = VGroup(*(tile(0.13, 0.13, at + [0.55, y, 0], PAPER_LIGHT, 0.04) for y in [-0.20, 0.20]))
    return VGroup(shell, glass, rear, lights)


def drive(car_icon, route):
    start = route.get_start()

    def follow(mob, alpha):
        here = route.point_from_proportion(alpha)
        before = route.point_from_proportion(max(0, alpha - 0.006))
        after = route.point_from_proportion(min(1, alpha + 0.006))
        dx, dy = (after - before)[:2]
        mob.become(car(start).rotate(np.arctan2(dy, dx)).move_to(here))

    return UpdateFromAlphaFunc(car_icon, follow)


def genetic_tabs():
    tabs = VGroup()
    for i, offset in enumerate([0.10, -0.14, 0.05, 0.16, -0.08]):
        at = point(PANEL_X + (i - 2) * 0.75, 0.27 + offset)
        tab = card(at, w=0.65, h=1.60, color=IVORY)
        dash = tile(0.20, 0.13, at + [0.04, -0.28, 0], AMBER, 0.035)
        tabs.add(VGroup(tab, dash))
    return tabs


def head_profile():
    profile = silhouette_outline(
        (-0.97, -1.57),
        [
            ((-0.75, -1.24), (-0.88, -0.84), (-1.13, -0.49)),
            ((-1.78, 0.65), (-1.16, 1.88), (-0.06, 1.97)),
            ((1.00, 2.02), (1.37, 1.39), (1.32, 0.71)),
            ((1.38, 0.48), (1.58, 0.13), (1.63, -0.01)),
            ((1.64, -0.14), (1.45, -0.21), (1.22, -0.24)),
            ((1.18, -0.43), (1.28, -0.68), (1.13, -0.82)),
            ((0.95, -1.05), (0.60, -0.98), (0.46, -0.97)),
            ((0.42, -1.11), (0.44, -1.47), (0.65, -1.68)),
            ((0.17, -1.86), (-0.45, -1.77), (-0.97, -1.57)),
        ],
        SLATE,
    ).move_to(point(PANEL_X, -0.12))
    inner = Ellipse(width=2.02, height=1.58, fill_color=SLATE_LIGHT, fill_opacity=1, stroke_width=0)
    inner.move_to(point(-2.63, 0.61))
    marker = Dot(point(-2.16, 0.21), radius=0.17, color=CORAL)
    return VGroup(profile, inner), marker


class S00Hook(SpokenScene):
    def construct(self):
        panel, latch = case_panel(), lock()
        hand = checking_hand()
        question = fit_text("Why can checking\ntake hours?", size=45, min_size=35,
                            max_w=5.35, color=TEXT).move_to(point(3.30, 0.61))
        self.add(panel, latch, schematic())
        self.at("Same lock")
        self.play(latch[2].animate.rotate(0.13, about_point=LOCK_AT), run_time=0.82)
        self.at("Why can checking")
        self.play(FadeIn(question, shift=UP * 0.10), run_time=0.67)
        self.at("One student")
        self.play(FadeOut(question), FadeIn(hand, shift=DR * 0.34), run_time=0.47)
        check_turn(self, latch, hand, reach=0.68, turn=0.54, withdraw=1.45)
        self.play(FadeOut(hand, shift=DR * 0.50), run_time=0.52)
        self.at("Another keeps checking")
        self.play(Rotate(latch[2], angle=0.73, about_point=LOCK_AT), run_time=0.34)
        self.play(FadeIn(hand, shift=DR * 0.36), run_time=0.35)
        dread = alarm(0.57, 1.75)
        self.at("dread climbs")
        self.play(FadeIn(dread), hand.animate.shift(ACTION_LOCK - ACTION_REST), run_time=0.66)
        self.play(Rotate(latch[2], angle=-0.86, about_point=LOCK_AT),
                  Transform(dread, alarm(1.66, 3.30)), run_time=0.85)
        self.at("the whole pattern")
        self.play(hand.animate.shift(ACTION_REST - ACTION_LOCK), run_time=0.87)
        whole = right_label("Whole pattern", y=2.55)
        self.play(FadeIn(whole), run_time=0.52)
        self.at("distress it causes")
        self.play(Transform(dread, alarm(2.34, 3.45)), run_time=1.16)
        self.at("disrupts daily life")
        strip = schedule(point(3.63, -1.58), width=2.28)
        self.play(FadeIn(strip, shift=RIGHT * 0.26), run_time=0.43)
        self.play(strip.animate.shift(RIGHT * 0.81), run_time=0.79)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Clinical Alarms and How They Persist"
    LESSON = "Anxiety, Obsessive-Compulsive, Trauma and Somatic Disorders"

    def construct(self):
        panel, latch = case_panel(), lock(-0.86)
        hand = checking_hand()
        subject, continuation = self.TITLE.split(" and ", 1)
        title = VGroup(T(subject, 46, font=TITLE_FONT), T(f"and {continuation}", 46, font=TITLE_FONT))
        title.arrange(DOWN, aligned_edge=LEFT, buff=0.19)
        fit(title, max_w=6.05).move_to(point(3.32, 0.62))
        self.add(panel, latch, hand)
        self.play(FadeIn(title, shift=UP * 0.08), hand.animate.shift(DOWN * 0.90 + RIGHT * 0.48),
                  Rotate(latch[2], angle=0.16, about_point=LOCK_AT), run_time=0.64)
        self.remove(hand)
        self.wait(self.narration_s - self.elapsed())


class S02FearWorryAndRituals(SpokenScene):
    def construct(self):
        panel, latch = case_panel(), lock(-0.70)
        self.add(panel, latch)
        self.at("What sets off")
        self.play(latch.animate.stretch_to_fit_width(0.12).shift(RIGHT * 0.88), run_time=0.74)
        self.remove(latch)
        fan = worry_fan(3)
        self.play(FadeIn(fan[0], shift=UP * 0.68), run_time=0.86)
        self.at("Anxiety disorders")
        anxiety = heading("Anxiety disorders")
        self.play(FadeIn(anxiety), run_time=0.45)
        dread = alarm(1.1, 2.94, point(-2.48, -0.24)).rotate(-0.62)
        self.at("persistent excessive")
        self.play(FadeIn(dread), FadeIn(fan[1], shift=RIGHT * 0.58), run_time=1.45)
        self.at("In generalized anxiety")
        self.play(FadeIn(fan[2], shift=RIGHT * 0.66), run_time=1.35)
        worries = right_label("Everyday worries", AMBER, y=0.75)
        self.at("everyday worries")
        self.play(FadeIn(worries), run_time=0.40)
        self.play(Transform(dread, alarm(1.66, 3.8, point(-2.54, -0.24)).rotate(-0.70)), run_time=1.71)

        thought = card(CUE_AT, thought_icon(), w=2.25, h=2.67)
        ocd = heading("Obsessive-compulsive disorder")
        self.at("In obsessive compulsive")
        self.play(FadeOut(fan[0]), FadeOut(fan[1]), FadeOut(fan[2]), FadeOut(dread), FadeOut(worries),
                  swap(anxiety, ocd, 0.89), run_time=0.89)
        self.play(FadeIn(thought, shift=RIGHT * 0.95), run_time=0.82)
        self.at("obsessions are recurrent")
        self.play(FadeOut(thought, shift=RIGHT * 0.90), run_time=0.55)
        self.play(FadeIn(thought, shift=RIGHT * 0.90), run_time=0.83)
        self.at("unwanted thoughts")
        self.play(thought.animate.rotate(-0.11).shift(LEFT * 0.53), run_time=1.04)
        ob = right_label("Obsessions", AMBER)
        self.play(FadeIn(ob), run_time=0.4)

        self.at("Compulsions are repetitive")
        latch = lock()
        hand = checking_hand()
        self.play(FadeOut(ob), FadeOut(thought, shift=RIGHT * 0.70), FadeIn(latch), run_time=0.46)
        self.play(FadeIn(hand, shift=DR * 0.27), run_time=0.37)
        check_turn(self, latch, hand, reach=0.61, turn=0.57, withdraw=0.68)
        self.at("feels driven to")
        self.play(hand.animate.shift(ACTION_LOCK - ACTION_REST), run_time=0.79)
        self.play(Rotate(latch[2], angle=0.86, about_point=LOCK_AT), run_time=0.56)
        self.finish()


class S03TraumaAndBodilySymptoms(SpokenScene):
    def construct(self):
        panel = case_panel()
        latch, hand = lock(), checking_hand(ACTION_LOCK)
        prior = heading("Obsessive-compulsive disorder")
        self.add(panel, latch, hand, prior)
        self.at("The alarm can")
        self.play(FadeOut(hand, shift=DR * 0.36), FadeOut(latch), FadeOut(prior),
                  Transform(panel, case_panel("case").stretch(0.81, 0, about_point=point(-4.84, PANEL_Y))),
                  run_time=0.57)
        self.play(Transform(panel, case_panel("case")), run_time=0.46)
        notch = tile(0.1, 1.35, point(-2.94, 0.18), PAPER_EDGE, 0.045)
        event = card(point(-2.26, 0.17), event_icon(), w=1.84, h=2.58)
        self.add(notch)
        self.at("follow trauma or", lead=0.42)
        self.play(FadeIn(event, shift=LEFT * 1.24), run_time=0.92)
        dread = alarm(0.70, 1.65, point(3.0, 0.36))
        self.play(FadeIn(dread), run_time=0.53)
        trauma = heading("Trauma and stress")
        self.play(FadeIn(trauma), run_time=0.53)
        self.at("That link defines")
        self.play(Transform(dread, alarm(2.16, 3.78, point(3.0, 0.36))), run_time=2.70)

        body = torso()
        self.at("means bodily", lead=1.42)
        self.play(FadeOut(trauma), FadeOut(notch), FadeOut(dread),
                  ReplacementTransform(event, body[0]), run_time=0.79)
        self.play(FadeIn(body[1]), run_time=0.48)
        self.at("symptom disorder involves", lead=0.35)
        somatic = heading("Somatic symptom disorder")
        self.play(FadeIn(somatic), run_time=0.48)
        self.at("distressing physical symptoms")
        highlight, ring, _ = torso(emphasized=True)[1]
        self.add(highlight)
        highlight.set_z_index(1)
        body[1].set_z_index(2)
        self.play(GrowFromCenter(highlight), Transform(body[1][0], ring), run_time=1.81)
        self.at("Thoughts anxiety or")
        strip = schedule(SYMPTOM_SCHEDULE_AT + DOWN * 1.08)
        self.play(FadeIn(strip, shift=RIGHT * 0.30), run_time=0.61)
        self.at("time devoted to")
        self.play(strip.animate.move_to(SYMPTOM_SCHEDULE_AT), run_time=1.58)
        self.at("excessive and persistent")
        self.play(Transform(strip, schedule(SYMPTOM_SCHEDULE_AT, 3.18, 4)), run_time=1.57)
        self.finish()


class S03bClinicalThreshold(SpokenScene):
    def construct(self):
        panel, body = case_panel("case"), torso(emphasized=True)
        strip = schedule(SYMPTOM_SCHEDULE_AT, 3.18, 4)
        somatic = heading("Somatic symptom disorder")
        self.add(panel, body, strip, somatic)
        self.at("A diagnosis depends")
        criteria = heading("Diagnostic criteria")
        self.play(FadeOut(body), swap(somatic, criteria, 1.09), run_time=1.09)
        self.at("its own criteria")
        self.play(strip.animate.move_to(point(2.98, 0.86)), run_time=1.40)
        self.at("Many include", lead=0)
        cal = calendar()
        duration = right_label("Minimum duration")
        self.add(duration)
        self.play(ReplacementTransform(strip, cal), run_time=1.43)
        self.at("Obsessive compulsive disorder")
        self.remove(duration)
        latch = lock()
        ocd = heading("Obsessive-compulsive disorder")
        self.play(FadeIn(latch), Transform(panel, case_panel()),
                  swap(criteria, ocd, 0.91), run_time=0.91)
        self.at("no minimum duration")
        no_min = right_label("No minimum duration")
        self.play(cal.animate.stretch_to_fit_height(0.22), FadeIn(no_min), run_time=0.78)
        self.remove(cal)

        self.at("take up substantial")
        strip = schedule(point(3.04, 0.40), width=1.55, open_blocks=1)
        time = right_label("Substantial time", BLUE)
        self.play(FadeIn(strip), swap(no_min, time, 0.55), run_time=0.55)
        self.play(Transform(strip, schedule(point(3.04, 0.40), width=4.64, open_blocks=4)), run_time=0.87)
        self.at("significant distress")
        dread = alarm(0.70, 1.83, point(3.12, 0.34))
        distress = right_label("Significant distress", CORAL)
        self.play(FadeOut(strip), FadeIn(dread), swap(time, distress, 0.43), run_time=0.43)
        self.play(Transform(dread, alarm(2.30, 3.73, point(3.12, 0.34))), run_time=0.87)
        self.at("disrupt daily life")
        base = tile(3.40, 0.90, point(2.78, 0.40), INK, 0.14)
        daily = schedule(point(2.78, 0.40), width=3.12, open_blocks=3)
        disruption = right_label("Disrupts daily life", BLUE)
        self.play(FadeOut(dread), FadeIn(base), FadeIn(daily),
                  swap(distress, disruption, 0.46), run_time=0.46)
        self.play(daily.animate.shift(RIGHT * 1.46), run_time=0.91)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        panel, latch, old_label = case_panel(), lock(), heading("Obsessive-compulsive disorder")
        self.add(panel, latch, old_label,
                 tile(3.40, 0.90, point(2.78, 0.40), INK, 0.14),
                 schedule(point(4.24, 0.40), width=3.12, open_blocks=3),
                 right_label("Disrupts daily life", BLUE))
        leaves = train_leaves()
        self.at("Now the door")
        old_items = self.mobjects[2:].copy()
        self.play(panel.animate.shift(LEFT * 0.21), FadeOut(latch), *[FadeOut(mob) for mob in old_items], run_time=0.60)
        self.play(Transform(panel, case_panel("train")), FadeIn(leaves, shift=LEFT * 0.17), run_time=0.80)

        first, second = riders_at_stop()
        first_in = rider(point(-3.13, -0.67)).scale(0.77)
        second_in = rider(point(-1.85, -0.67)).scale(0.77)
        first_in.set_z_index(1)
        second_in.set_z_index(1)
        self.at("Two riders tense")
        self.play(FadeIn(first_in, shift=LEFT * 0.47), run_time=0.53)
        self.play(FadeIn(second_in, shift=LEFT * 0.33), run_time=0.44)
        early_ribbons = [alarm(0.32, 1.22, point(-2.61, -0.40)),
                         alarm(0.32, 1.22, point(-1.29, -0.40))]
        self.play(*[FadeIn(r) for r in early_ribbons], run_time=0.40)
        self.at("get off at")
        self.play(Transform(leaves, train_leaves(opened=True)), run_time=0.48)
        self.play(Transform(first_in, first[0]), Transform(early_ribbons[0], first[1].copy().scale(0.54)),
                  run_time=0.79)
        self.play(Transform(second_in, second[0]), Transform(early_ribbons[1], second[1].copy().scale(0.54)),
                  run_time=0.78)
        self.at("What would you ask")
        self.play(FadeIn(prediction_card()), run_time=0.57)
        self.at("what set off their", lead=0)
        self.play(Transform(early_ribbons[0], first[1]), Transform(early_ribbons[1], second[1]),
                  run_time=2.33, rate_func=linear)
        self.finish()


class S05PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(case_panel("train"), train_leaves(opened=True), *riders_at_stop(), prediction_card())
        self.wait(4.5)


class S06RevealAndRule(SpokenScene):
    def construct(self):
        panel = case_panel("train")
        leaves = train_leaves(opened=True)
        first, second = riders_at_stop()
        question = prediction_card()
        self.add(panel, leaves, first, second, question)
        position = point(1.08, -0.48)
        ribbon_position = point(2.11, -0.05)
        self.at("Ask what each")
        self.play(FadeOut(question), FadeOut(second),
                  first[0].animate.move_to(position), first[1].animate.move_to(ribbon_position),
                  run_time=1.20)
        eyes = card(CUE_AT, eyes_icon(), w=2.25, h=2.74)
        self.at("One fear is", lead=0.64)
        self.play(FadeIn(eyes, shift=RIGHT * 1.12), run_time=0.79)
        judged = right_label("Being judged", AMBER)
        self.at("being judged")
        self.play(FadeIn(judged), run_time=0.48)

        self.at("The other fear", lead=0.52)
        self.play(FadeOut(first), FadeOut(eyes), FadeOut(judged), run_time=0.55)
        second = VGroup(rider(position), alarm(0.83, 2.10, ribbon_position))
        doorway = card(CUE_AT, escape_icon(), w=2.25, h=2.74)
        self.play(FadeIn(second, shift=LEFT * 0.40), run_time=0.65)
        self.play(FadeIn(doorway, shift=RIGHT * 1.10), run_time=0.72)
        cannot = right_label("Unable to escape\nor get help", AMBER)
        self.at("escape or get help")
        self.play(FadeIn(cannot), run_time=0.55)

        focused = second.copy()
        first_at_stop, second_at_stop = riders_at_stop()
        judged_at_stop = T("Being judged", 30, AMBER).move_to(point(5.06, -2.59))
        cannot_at_stop = T("Unable to escape\nor get help", 30, AMBER).move_to(point(1.91, -2.59))
        self.at("The same action", lead=0.85)
        self.play(FadeOut(doorway), FadeOut(cannot), run_time=0.28)
        self.play(FadeIn(first_at_stop, shift=LEFT * 0.65), Transform(second, second_at_stop),
                  FadeIn(judged_at_stop), FadeIn(cannot_at_stop), run_time=0.51)
        self.at("understand a clinical")
        self.play(FadeOut(first_at_stop), FadeOut(judged_at_stop), FadeOut(cannot_at_stop),
                  Transform(second, focused), FadeIn(doorway), run_time=0.58)

        self.at("what triggers it")
        trigger = heading("Trigger")
        self.play(doorway.animate.shift(LEFT * 0.57), FadeIn(trigger), run_time=0.79)
        self.at("whether it meets criteria")
        blank = card(CUE_AT + LEFT * 0.57, w=2.25, h=2.74, color=IVORY)
        criteria = heading("Criteria")
        self.play(ReplacementTransform(doorway, blank), swap(trigger, criteria, 0.72), run_time=0.72)
        self.at("what keeps it going")
        persists = heading("What keeps it going?")
        curled = ribbon(ribbon_position, 1.07, 1.96, turned=0.34)
        self.play(Transform(second[1], curled), swap(criteria, persists, 0.89), run_time=0.89)
        self.finish()


class S07LearningTheAlarm(SpokenScene):
    def construct(self):
        panel, leaves = case_panel("train"), train_leaves(opened=True)
        position = point(1.08, -0.48)
        second = VGroup(rider(position), ribbon(point(2.11, -0.05), 1.07, 1.96, turned=0.34))
        imagined = card(CUE_AT + LEFT * 0.57, w=2.25, h=2.74, color=IVORY)
        prior = heading("What keeps it going?")
        self.add(panel, leaves, second, imagined, prior)
        self.at("To see how")
        self.play(FadeOut(second), FadeOut(imagined), FadeOut(prior),
                  Transform(leaves, train_leaves()), run_time=0.69)
        self.at("how an alarm")
        panic = alarm(1.35, 2.66)
        panic_label = right_label("Panic", CORAL)
        self.play(GrowFromPoint(panic, point(2.62, -1.25)), FadeIn(panic_label), run_time=0.65)
        self.at("a sudden rush")
        self.play(Transform(panic, alarm(2.45, 3.90)), run_time=1.03)

        on_door = point(PANEL_X, -0.02)
        self.at("through that pairing")
        self.play(Transform(panic, alarm(1.62, 3.34, on_door)), FadeOut(panic_label), run_time=0.60)
        self.play(VGroup(panel, leaves, panic).animate.shift(LEFT * 1.14), run_time=0.49)
        self.remove(panic)
        self.play(VGroup(panel, leaves).animate.shift(RIGHT * 1.14), run_time=0.49)
        warning = heading("Learned warning").set_color(AMBER).set_x(PANEL_X)
        self.play(GrowFromPoint(panic.move_to(on_door), on_door), FadeIn(warning), run_time=0.50)

        self.at("interprets a sensation", lead=0.52)
        heartbeat = card(CUE_AT, heartbeat_icon(), w=2.36, h=2.35)
        self.play(panic.animate.scale(0.65).move_to(point(1.42, 0.43)),
                  FadeIn(heartbeat, shift=RIGHT * 0.89), run_time=0.90)
        self.at("amplify the alarm")
        self.play(Transform(panic, alarm(1.66, 3.85, point(1.42, 0.43))),
                  FadeOut(warning), run_time=1.57)
        self.at("A skipped heartbeat")
        heartbeat_label = right_label("Skipped heartbeat", AMBER)
        self.play(FadeIn(heartbeat_label), run_time=0.45)
        self.at("feel like a catastrophe")
        self.play(heartbeat.animate.rotate(-0.12).scale(1.12),
                  Transform(panic, alarm(2.33, 4.02, point(1.42, 0.43))), run_time=1.25)
        self.finish()


class S08ReliefAndRepetition(SpokenScene):
    def construct(self):
        panel, latch = case_panel(), lock()
        dread = alarm(2.33, 4.02, point(1.42, 0.43))
        hand = checking_hand()
        self.add(panel, latch, dread, schematic())
        self.at("When the alarm")
        self.play(Transform(dread, alarm(2.59, 4.15)), run_time=1.70)
        self.at("escape or a ritual", lead=0.40)
        self.play(FadeIn(hand, shift=DR * 0.35), run_time=0.40)
        self.play(hand.animate.shift(ACTION_LOCK - ACTION_REST), run_time=0.75)
        self.play(Rotate(latch[2], angle=-0.86, about_point=LOCK_AT), run_time=0.48)
        self.at("quick relief")
        self.play(Transform(dread, alarm(0.44, 0.87, point(2.78, -0.12))), run_time=1.2)

        self.at("Quick relief can")
        self.play(hand.animate.shift(ACTION_REST - ACTION_LOCK),
                  Rotate(latch[2], angle=0.86, about_point=LOCK_AT), run_time=0.91)
        self.play(Transform(dread, alarm(1.75, 3.18)), run_time=1.10)
        self.at("more likely next")
        self.play(hand.animate.shift(ACTION_LOCK - ACTION_REST), run_time=0.75)
        self.play(Rotate(latch[2], angle=-0.86, about_point=LOCK_AT),
                  Transform(dread, alarm(0.57, 1.06, point(2.78, -0.03))), run_time=0.99)
        self.at("That's negative reinforcement")
        name = heading("Negative reinforcement")
        self.play(FadeIn(name), run_time=0.62)
        self.play(hand.animate.shift(ACTION_REST - ACTION_LOCK), run_time=1.39)

        self.at("Negative means")
        neg = right_label("Distress goes down", CORAL, y=2.42)
        self.play(Transform(dread, alarm(1.78, 3.22)),
                  Rotate(latch[2], angle=0.86, about_point=LOCK_AT),
                  hand.animate.shift(ACTION_LOCK - ACTION_REST), run_time=1.26)
        self.at("takes away distress")
        self.play(Rotate(latch[2], angle=-0.86, about_point=LOCK_AT),
                  Transform(dread, alarm(0.42, 0.73, point(2.78, -0.12))), FadeIn(neg), run_time=1.20)

        self.at("Reinforcement means")
        rep = right_label("More likely to repeat", BLUE, y=2.42)
        self.play(hand.animate.shift(ACTION_REST - ACTION_LOCK),
                  Rotate(latch[2], angle=0.86, about_point=LOCK_AT),
                  swap(neg, rep, 1.04), run_time=1.04)
        self.at("the action becomes")
        self.play(hand.animate.shift(ACTION_LOCK - ACTION_REST), run_time=1.03)
        self.play(Rotate(latch[2], angle=-0.86, about_point=LOCK_AT), run_time=0.65)
        self.finish()


def memory_ribbons():
    old = ribbon(point(2.95, -2.03), 2.98, 0.51)
    safe = ribbon(point(2.95, -1.23), 2.98, 0.51, color=TEAL)
    return old, safe


def memory_labels(old, safe):
    return (place_label(T("Fear memory", 28, CORAL), old, dirs=(LEFT,), buff=0.30),
            place_label(T("Safety memory", 28, TEAL), safe, dirs=(LEFT,), buff=0.30))


def completed_merge():
    return CubicBezier(point(1.36, 0.50), point(2.24, 0.50), point(3.22, 0.52), point(4.03, 0.52))


class S09LearningSafety(SpokenScene):
    def construct(self):
        panel, latch, hand = case_panel(), lock(-0.86), checking_hand(ACTION_LOCK)
        old_dread = alarm(0.42, 0.73, point(2.78, -0.12))
        last = [latch, hand, old_dread, heading("Negative reinforcement"),
                right_label("More likely to repeat", BLUE, y=2.42), schematic()]
        self.add(panel, *last)
        roadway, joining, exit_lane = road()
        self.at("Escaping a feared")
        self.play(*[FadeOut(mob) for mob in last],
                  Transform(panel, case_panel("highway").stretch(0.76, 1)), run_time=0.66)
        self.play(Transform(panel, case_panel("highway")), FadeIn(roadway), run_time=0.72)
        vehicle = car(joining.get_start())
        self.play(FadeIn(vehicle, shift=RIGHT * 0.14), run_time=0.41)

        self.at("means missing a")
        self.play(drive(vehicle, exit_lane), run_time=2.43)
        self.play(FadeOut(vehicle, shift=DOWN * 0.19), run_time=0.57)

        ending = completed_merge()
        checks = []
        self.at("With repeated safe contact", lead=0.26)
        for x in (2.13, 3.02, 3.91):
            vehicle = car(joining.get_start())
            check = VMobject(stroke_color=TEAL, stroke_width=7)
            check.set_points_as_corners([point(x - 0.20, -1.30), point(x - 0.05, -1.46),
                                         point(x + 0.23, -1.13)])
            self.play(FadeIn(vehicle), run_time=0.13)
            self.play(drive(vehicle, joining), run_time=1.15, rate_func=linear)
            self.play(drive(vehicle, ending), run_time=0.55, rate_func=linear)
            self.play(FadeOut(vehicle), Create(check), run_time=0.15)
            checks.append(check)

        self.at("That's fear extinction")
        extinction = heading("Fear extinction")
        self.play(FadeIn(extinction), run_time=0.38)
        old, safe = memory_ribbons()
        self.at("new safety memory")
        self.play(FadeOut(VGroup(*checks)), GrowFromPoint(safe, safe.get_left()), run_time=0.75)
        old_label, safe_label = memory_labels(old, safe)
        self.play(FadeIn(safe_label), run_time=0.42)
        self.at("old fear memory")
        self.play(FadeIn(old), FadeIn(old_label), run_time=0.58)
        self.finish()


class S10VulnerabilityAndReturn(SpokenScene):
    def construct(self):
        panel = case_panel("highway")
        roadway, _, _ = road()
        old, safe = memory_ribbons()
        prior = [roadway, old, safe, heading("Fear extinction"),
                 *memory_labels(old, safe)]
        self.add(panel, *prior)
        self.at("Learning interacts")
        self.play(*[FadeOut(mob) for mob in prior],
                  Transform(panel, case_panel("case").stretch(0.77, 0)),
                  run_time=0.83)
        self.play(Transform(panel, case_panel("case")), run_time=0.43)
        tabs = genetic_tabs()
        self.at("with vulnerability")
        self.play(FadeIn(tabs, shift=UP * 0.56), run_time=1.17)
        self.at("Many small genetic differences")
        genes = right_label("Many small\ngenetic effects", y=-1.83)
        self.play(FadeIn(genes), run_time=0.54)
        self.play(tabs.animate.arrange(RIGHT, buff=0.09).move_to(point(PANEL_X, -0.44)), run_time=1.74)

        self.at("In anxiety disorders")
        brain, amygdala = head_profile()
        self.play(FadeOut(genes), ReplacementTransform(tabs, brain), run_time=0.71)
        self.play(FadeIn(amygdala), run_time=0.27)
        label = T("Amygdala", 30, INK).move_to(point(PANEL_X, -2.38))
        self.play(FadeIn(label), run_time=0.43)
        cue = card(point(4.42, -0.16), event_icon(), w=1.85, h=2.35)
        self.at("often reacts")
        self.play(FadeIn(cue, shift=RIGHT * 0.57), run_time=0.55)
        dread = ribbon(point(0.28, 0.58), 4.85, 0.92)
        self.play(GrowFromPoint(dread, amygdala.get_center()), run_time=1.01)
        self.at("threat cues")
        self.play(Transform(dread, ribbon(point(0.44, 0.69), 5.17, 1.23)), run_time=1.32)

        self.at("At the lock")
        latch, hand = lock(), checking_hand()
        self.play(FadeOut(cue), FadeOut(brain), FadeOut(amygdala), FadeOut(label),
                  Transform(panel, case_panel()), FadeIn(latch),
                  Transform(dread, alarm(2.2, 3.44)), run_time=0.62)
        self.play(FadeIn(hand, shift=DR * 0.22), run_time=0.23)
        self.at("brief relief")
        self.play(hand.animate.shift(ACTION_LOCK - ACTION_REST), run_time=0.48)
        self.play(Rotate(latch[2], angle=-0.86, about_point=LOCK_AT),
                  Transform(dread, alarm(0.60, 0.92, point(2.78, -0.14))), run_time=0.69)
        self.play(hand.animate.shift(ACTION_REST - ACTION_LOCK), run_time=0.39)
        self.at("repeated checking")
        self.play(hand.animate.shift(ACTION_LOCK - ACTION_REST),
                  Transform(dread, alarm(1.75, 3.12)), run_time=0.91)
        self.play(Rotate(latch[2], angle=0.86, about_point=LOCK_AT), run_time=0.54)

        self.at("Whether that's a disorder")
        self.play(FadeOut(hand, shift=DR * 0.70), run_time=0.69)
        whole = heading("Whole pattern")
        self.at("the whole pattern")
        strip = schedule(point(3.31, -1.76), width=3.15, open_blocks=3)
        self.play(FadeIn(whole), FadeIn(strip, shift=LEFT * 0.39), run_time=0.84)
        self.at("diagnostic criteria")
        self.play(Transform(panel, case_panel("case")), run_time=0.83)
        self.finish()


class S11End(EndCard):
    LINE = "Check the pattern, then ask what keeps the alarm active."
