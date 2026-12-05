"""Chapter two: extend the living-room habit loop into a plan and a fair test.

Colour map: AMBER = cues, TEAL = existing routines and walking, GOLD = rewards,
BLUE = automaticity and study data, RED = wishes and hurdles, GREEN = planned
actions and backups. Areas and tracks without a scale are schematic.
"""
from bp_parts import *

AMBER = "#F2AB5B"
FLOOR = "#253141"
BLUE_PANEL = "#243a4a"
GREEN_PANEL = "#23382e"
CUE_FILL = "#573925"
ROUTINE_FILL = "#1d4349"
PLAN_FILL = "#304727"
WISH_FILL = "#4d292c"
WISH_HIGHLIGHT = "#703438"
PRACTICED_BLUE = "#4287a5"
DIM_BLUE = "#315c72"

COUCH_AT = np.array([-4.5, -0.38, 0])
PHONE_AT = np.array([2.3, -0.38, 0])
CHARGER_AT = np.array([5.25, -0.38, 0])
WISH_AT = np.array([-2.75, 2.24, 0])
PLAN_Y = 0.66
EVENING_Y = -2.54
ROW_Y = (1.21, -0.94)
QUESTION = "What did the test tell us?"
CHOICES = ("Walking felt automatic", "More walks completed")
CARD_STYLE = dict(y=-3.30, color=TEXT, size=35, chip_size=32)


def pt(x, y):
    return np.array([x, y, 0])


def plate(w, h, color, fill, at, radius=0.22, stroke=2.5):
    return RoundedRectangle(
        corner_radius=radius, width=w, height=h, stroke_color=color,
        stroke_width=stroke, fill_color=fill, fill_opacity=1,
    ).move_to(at)


def couch():
    ring = Circle(radius=1.46, color=AMBER, stroke_width=3.2, fill_color=CUE_FILL, fill_opacity=1)
    back = plate(1.93, 0.95, AMBER, "#986139", pt(0, 0.19), radius=0.26)
    seat = plate(2.31, 0.50, AMBER, "#bb8151", pt(0, -0.33), radius=0.15)
    seam = Line(pt(0, -0.48), pt(0, -0.10), color=CUE_FILL, stroke_width=2)
    arms = VGroup(*(plate(0.43, 0.72, AMBER, CUE_FILL, pt(x, -0.17), radius=0.15)
                    for x in (-1.03, 1.03)))
    feet = VGroup(*(Line(pt(x, -0.53), pt(x, -0.78), color=AMBER, stroke_width=5)
                    for x in (-0.81, 0.81)))
    return VGroup(ring, back, feet, seat, seam, arms).move_to(COUCH_AT)


def phone(at):
    shell = plate(1.55, 2.61, TEAL, ROUTINE_FILL, ORIGIN, radius=0.24, stroke=4)
    screen = plate(1.20, 1.89, TEAL, BG, pt(0, 0.03), radius=0.10, stroke=1.4)
    speaker = Line(pt(-0.22, 1.12), pt(0.22, 1.12), color=TEAL, stroke_width=3)
    home = Line(pt(-0.20, -1.08), pt(0.20, -1.08), color=TEAL, stroke_width=3)
    feed = VGroup(*(plate(0.89, 0.26, TEAL, ROUTINE_FILL, pt(0, y), radius=0.085, stroke=1.4)
                    for y in (0.55, 0.08, -0.39)))
    return VGroup(shell, screen, speaker, home, feed).move_to(at)


def wish_bubble(at=WISH_AT):
    wish = boxed_label("Study more", RED, size=35, pad=0.34, stroke=2, fill_opacity=1)
    wish.box.set_fill(WISH_FILL)
    return wish.move_to(at)


def track(start, end, width=0.41, fill=DIM_BLUE):
    length = np.linalg.norm(end - start)
    lane = plate(length, width, BLUE, fill, ORIGIN, radius=min(width / 2, length / 2), stroke=1.6)
    return lane.rotate(angle_of_vector(end - start)).move_to((start + end) / 2)


def room(at=PHONE_AT):
    """Shared room landmarks; charging moves only the phone and the reach path."""
    floor = plate(12.6, 1.93, FLOOR, FLOOR, pt(0, -2.0), radius=0.20, stroke=0).set_z_index(-3)
    sofa, handset = couch(), phone(at)
    lane = track(pt(-2.88, COUCH_AT[1]), pt(at[0] - 0.93, at[1]))
    return VGroup(floor, lane, sofa, handset)


def send_signal(scene, lane, target, seconds):
    """The cue travels down the habit track, then the target responds."""
    start = lane.get_left() + RIGHT * 0.54
    end = lane.get_right() + LEFT * 0.54
    signal = plate(1.04, 0.29, BLUE, BLUE, start, radius=0.13, stroke=0)
    scene.play(FadeIn(signal), run_time=0.17)
    scene.play(signal.animate.move_to(end), run_time=seconds - 0.90, rate_func=linear)
    scene.play(FadeOut(signal), target.animate.set_fill(TEAL, opacity=0.95), run_time=0.32)
    scene.play(target.animate.set_fill(BG, opacity=1), run_time=0.41)


def daily_plan(cue="Daily cue", action="Small action"):
    """Both scenes share the same plan card and slots."""
    frame = plate(11.8, 5.35, GREEN, GREEN_PANEL, pt(0, -0.05), radius=0.27).set_z_index(-2)
    head = T("If-then plan", 43, GREEN, weight=BOLD).move_to(pt(0, 1.72))
    left = boxed_label(cue, AMBER, size=34, box=(4.15, 1.26), min_size=28, fill_opacity=1)
    left.box.set_fill(CUE_FILL)
    left.move_to(pt(-3.13, PLAN_Y))
    right = boxed_label(action, GREEN, size=34, box=(4.15, 1.26), min_size=28, fill_opacity=1)
    right.box.set_fill(PLAN_FILL)
    right.move_to(pt(3.13, PLAN_Y))
    link = Arrow(pt(-0.89, PLAN_Y), pt(0.9, PLAN_Y), buff=0, color=BLUE, stroke_width=7)
    return frame, head, left, right, link


def plan_backup():
    label = boxed_label("Backup: stretch indoors", GREEN, size=32, pad=0.29, fill_opacity=1)
    label.box.set_fill(PLAN_FILL)
    label.move_to(pt(1.58, -1.48))
    bend = CubicBezier(pt(-3.13, -0.10), pt(-3.13, -1.48), pt(-2.40, -1.48),
                       label.get_left() + LEFT * 0.15, color=GREEN, stroke_width=6)
    return VGroup(bend, label)


def rain_cloud():
    drops = VGroup(*(Line(pt(x, -0.33), pt(x - 0.14, -0.61), color=RED, stroke_width=4)
                     for x in (-0.46, -0.07, 0.32)))
    cloud = Union(
        Circle(radius=0.35).shift(LEFT * 0.39),
        Circle(radius=0.47).shift(UP * 0.12),
        Circle(radius=0.34).shift(RIGHT * 0.42),
        fill_color=WISH_FILL, fill_opacity=1, stroke_color=RED, stroke_width=3,
    )
    return VGroup(cloud, drops).move_to(pt(-3.95, -1.36))


def weekly_adjustment():
    cycle = Arc(radius=0.36, start_angle=0.05, angle=5.05, arc_center=pt(-4.03, -1.26),
                color=GREEN, stroke_width=4).add_tip(tip_length=0.15)
    label = T("Adjust weekly", 30, GREEN).next_to(cycle, DOWN, buff=0.15)
    return VGroup(cycle, label)


def evening_plan():
    left = boxed_label("Clear dinner", AMBER, size=33, box=(3.05, 1.00), min_size=28, fill_opacity=1)
    right = boxed_label("Pack backpack", GREEN, size=33, box=(3.15, 1.00), min_size=28, fill_opacity=1)
    left.box.set_fill(CUE_FILL)
    right.box.set_fill(PLAN_FILL)
    left.move_to(pt(-4.20, EVENING_Y))
    right.move_to(pt(4.18, EVENING_Y))
    lane = track(left.get_right() + RIGHT * 0.17, right.get_left() + LEFT * 0.17, 0.30)
    return lane, left, right


def summary_axis():
    return Plot(box=(-5.9, 5.9, -2.64, 0), xr=(0, 1), yr=(0, 1), color=BLUE, stroke=4).axes[0]


def timeline(ordered=False):
    """Schematic lengths illustrate rank ordering without assigning times or a scale."""
    axis = summary_axis().shift(UP * 1.75)
    panel = plate(11.88, 3.62, DIM_BLUE, BLUE_PANEL, pt(0, 0.57),
                  radius=0.23, stroke=1.7).set_z_index(-2)
    xs = np.linspace(-4.69, 4.69, 7)
    heights = (1.18, 0.49, 1.90, 1.40, 0.76, 2.20, 1.03)
    order = np.argsort(heights)
    columns = VGroup(*(plate(0.52, height, BLUE, BLUE if ordered else DIM_BLUE,
                             pt(x, -0.73 + height / 2), radius=0.14, stroke=1.8)
                       for x, height in zip(xs, sorted(heights) if ordered else heights)))
    bases = VGroup(*(Dot(pt(x, -1.47), radius=0.145, color=TEXT) for x in xs))
    formula = VGroup(T("Mean =", 39), T("total", 39, BLUE), T("÷", 39),
                     T("count", 39, TEXT if ordered else BLUE))
    formula.arrange(RIGHT, buff=0.28).move_to(pt(0, -2.26))
    return axis, panel, columns, xs, order, bases, formula


def study_cards():
    panels = TwoPanel("Daily routines", "Healthy eating", colors=(BLUE, BLUE),
                      top=1.90, bottom=-1.80, gap=0.56, width=11.8, size=37)
    panels.left_frame.set_fill(BLUE_PANEL, opacity=1)
    panels.right_frame.set_fill(BLUE_PANEL, opacity=1)
    heading = T("Adult studies", 43, TEXT, weight=BOLD).move_to(pt(0, 2.70))
    values = VGroup(*(
        VGroup(T("Median:", 30, BLUE), T(f"{days} days", 65, TEXT, weight=BOLD)).arrange(DOWN, buff=0.28)
        for days in (66, 59)
    ))
    panels.put(values[0], "left")
    panels.put(values[1], "right")
    return panels, heading, values


def walk_icon(at):
    tile = plate(1.92, 1.74, TEAL, ROUTINE_FILL, ORIGIN, radius=0.26)
    head = Circle(radius=0.13, color=TEAL, fill_opacity=1).move_to(pt(0.05, 0.48))
    limbs = VGroup(*(VMobject(color=TEAL, stroke_width=6).set_points_as_corners(points) for points in (
        [pt(0.03, 0.27), pt(-0.10, -0.11), pt(-0.36, -0.52)],
        [pt(-0.10, -0.11), pt(0.20, -0.21), pt(0.38, -0.57)],
        [pt(-0.27, -0.01), pt(0.03, 0.24), pt(0.25, 0.03), pt(0.40, 0.08)],
    )))
    return VGroup(tile, head, limbs).move_to(at)


def group_label(name, y):
    return T(name, 31, TEXT, weight=BOLD).move_to(pt(-5.94, y), aligned_edge=LEFT)


def test_tracks():
    lanes, starts, walks, names = VGroup(), VGroup(), VGroup(), VGroup()
    for color, fill, y in zip((RED, AMBER), (WISH_FILL, CUE_FILL), ROW_Y):
        starts.add(plate(3.66, 1.17, color, fill, pt(-3.92, y - 0.25)))
        lanes.add(track(pt(-1.91, y - 0.25), pt(3.67, y - 0.25), fill=DIM_BLUE))
        walks.add(walk_icon(pt(4.80, y - 0.25)))
    for name, y in zip(("Comparison group", "If-then group"), ROW_Y):
        names.add(group_label(name, y + 0.72))
    words = VGroup(T("General goal", 35, RED), T("Daily cue", 35, AMBER))
    for word, box in zip(words, starts):
        word.move_to(box)
    return lanes, starts, walks, names, words


def walking_checklist():
    """Return both group plates first, followed by the 28 day tiles in row order."""
    strips = VGroup(*(plate(11.9, 1.59, DIM_BLUE, BLUE_PANEL, pt(0, y),
                            radius=0.20, stroke=1.7).set_z_index(-3) for y in ROW_Y))
    labels, checks = VGroup(), VGroup()
    done = ({0, 2, 5, 8, 11}, {0, 1, 3, 4, 6, 7, 9, 11, 13})
    for name, y, finished in zip(("Comparison group", "If-then group"), ROW_Y, done):
        labels.add(group_label(name, y + 0.44).shift(RIGHT * 0.33).set_z_index(1))
        row = VGroup()
        for day, x in enumerate(np.linspace(-5.34, 5.34, 14)):
            tile = plate(0.62, 0.60, DIM_BLUE, BG, pt(x, y - 0.25),
                         radius=0.10, stroke=1.6).set_z_index(-1)
            strips.add(tile)
            if day in finished:
                active = tile.copy().set_z_index(0).set_fill(ROUTINE_FILL).set_stroke(TEAL)
                mark = VMobject(color=TEAL, stroke_width=4).set_points_as_corners([
                    pt(x - 0.15, y - 0.27), pt(x - 0.04, y - 0.38), pt(x + 0.17, y - 0.11),
                ]).set_z_index(2)
                row.add(VGroup(active, mark))
        checks.add(row)
    return strips, labels, checks


def predict_card():
    return question_card(QUESTION, CHOICES, **CARD_STYLE)


class S00LinkAndHook(SpokenScene):
    def construct(self):
        floor, lane, sofa, handset = room()
        wish = wish_bubble()
        tag = scope_tag(size=28)
        self.add(floor, lane, sofa, handset, wish.box, tag)
        self.at("vague wish")
        self.play(FadeIn(wish.label), run_time=0.42)
        self.at("old habit")
        send_signal(self, lane, handset[1], 1.54)
        self.at("Last time")
        self.play(Indicate(sofa[0], color=AMBER, scale_factor=1.06), run_time=1.43)
        self.at("practicing an action")
        send_signal(self, lane, handset[1], 2.04)
        self.at("helps it run")
        self.play(handset[4].animate.shift(UP * 0.21),
                  lane.animate.set_fill(PRACTICED_BLUE), run_time=1.13)
        self.play(handset[4].animate.shift(DOWN * 0.21), run_time=0.56)
        self.at("What turns a wish")
        mark = T("?", 134, RED, weight=BOLD).next_to(wish, RIGHT, buff=0.45)
        self.play(Write(mark), wish.box.animate.set_fill(WISH_HIGHLIGHT), run_time=1.40)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Habit Loops and Setting a Realistic Goal"
    TITLE = "Turning a Goal into a Habit Plan"

    def construct(self):
        floor, lane, sofa, handset = room()
        floor.stretch_to_fit_height(2.30, about_edge=UP)
        wish = wish_bubble()
        wish.box.set_fill(WISH_HIGHLIGHT)
        lane.set_fill(PRACTICED_BLUE)
        lesson = T(self.LESSON, 28, GREY)
        title = fit_text(self.TITLE, max_w=11.4, size=51, min_size=40, font=TITLE_FONT)
        words = VGroup(lesson, title).arrange(DOWN, buff=0.18).move_to(pt(0, -2.51))
        tag = scope_tag(size=28).shift(DOWN * 0.29)
        self.add(floor, lane, sofa, handset, wish, tag)
        self.play(FadeIn(words), run_time=0.22)
        send_signal(self, lane, handset[1], 1.51)
        self.wait(self.narration_s - self.elapsed())


class S02VagueVsIfthen(SpokenScene):
    def construct(self):
        floor, lane, sofa, handset = room()
        wish = wish_bubble()
        wish.box.set_fill(WISH_HIGHLIGHT)
        lane.set_fill(PRACTICED_BLUE)
        tag = scope_tag(size=28)
        self.add(floor, lane, sofa, handset, wish, tag)
        self.at("names no trigger")
        self.play(wish.box.animate.set_fill(WISH_FILL).set_stroke(opacity=0.64), run_time=1.34)
        self.at("no exact action")
        self.play(wish.box.animate.set_fill(BG).set_stroke(opacity=0.38), run_time=1.19)
        self.at("On busy days")
        center = pt(2.6, 2.23)
        clock = Circle(radius=0.67, color=RED, stroke_width=3, fill_color=WISH_FILL, fill_opacity=1).move_to(center)
        short = Line(center, center + RIGHT * 0.26 + UP * 0.21, color=RED, stroke_width=5)
        hand = Line(center, center + UP * 0.51, color=TEXT, stroke_width=4)
        self.play(FadeIn(clock), FadeIn(short), FadeIn(hand), run_time=0.37)
        self.play(Rotate(hand, -TAU * 2, about_point=center), FadeOut(wish.label),
                  wish.box.animate.set_fill(BG).set_stroke(opacity=0.28), run_time=1.35, rate_func=linear)
        self.at("fire old loops")
        send_signal(self, lane, handset[1], 2.04)
        self.at("Link one reliable")
        frame, head, left, right, link = daily_plan()
        self.play(FadeOut(VGroup(floor, lane, sofa, handset, clock, short, hand, tag)),
                  ReplacementTransform(wish.box, frame), run_time=0.80)
        self.play(FadeIn(left.box), run_time=0.31)
        self.play(FadeIn(left.label), run_time=0.40)
        self.at("one small checkable")
        self.play(GrowArrow(link), FadeIn(right.box), run_time=0.84)
        self.play(FadeIn(right.label), run_time=0.44)
        self.at("makes this link")
        self.play(left.box.animate.set_fill("#85562e"), link.animate.set_color(TEXT),
                  right.box.animate.set_fill("#587745"), right.label.animate.set_color(TEXT), run_time=0.54)
        self.play(left.box.animate.set_fill(CUE_FILL), link.animate.set_color(BLUE),
                  right.box.animate.set_fill(PLAN_FILL), right.label.animate.set_color(GREEN), run_time=0.54)
        self.at("called an if then")
        self.play(FadeIn(head), run_time=0.60)
        self.finish()


class S03FourSteps(SpokenScene):
    def construct(self):
        frame, head, left, right, link = daily_plan()
        _, _, cue, action, _ = daily_plan("Hang up backpack", "Walk 15 minutes")
        backup = plan_backup()
        self.add(frame, head, left, right, link)
        self.at("spotting a moment")
        self.play(left.box.animate.set_fill("#85562e"), FadeOut(right.label), run_time=1.12)
        self.at("every day")
        self.play(left.box.animate.set_fill(CUE_FILL), run_time=0.87)
        self.at("Pick one small")
        self.play(right.box.animate.set_fill("#486638"), run_time=1.28)
        self.at("walking 15 minutes")
        action.label.set_color(TEXT)
        self.play(FadeIn(action.label), right.box.animate.set_fill("#587745"), run_time=0.84)
        self.at("hanging up your backpack")
        self.play(swap(left.label, cue.label), left.box.animate.set_fill("#85562e"),
                  right.box.animate.set_fill(PLAN_FILL), action.label.animate.set_color(GREEN), run_time=0.86)
        self.play(left.box.animate.set_fill(CUE_FILL), run_time=0.62)
        self.at("Aim for four")
        frequency = T("4 days a week", 35, GREEN, weight=BOLD).move_to(pt(0, -1.76))
        days = VGroup(*(plate(0.66, 0.66, GREEN, PLAN_FILL, pt(x, -0.94), radius=0.13)
                        for x in np.linspace(-2.85, 2.85, 7)))
        self.play(FadeIn(days), run_time=0.41)
        self.play(FadeIn(frequency), LaggedStart(*(day.animate.set_fill(GREEN) for day in days[::2]),
                                                 lag_ratio=0.33), run_time=1.36)
        self.at("Add a backup")
        self.play(FadeOut(VGroup(frequency, days)), run_time=0.44)
        self.play(Create(backup[0]), run_time=1.14)
        self.at("stretching indoors")
        self.play(FadeIn(backup[1]), run_time=0.67)
        self.at("if it rains")
        rain = rain_cloud()
        self.play(FadeIn(rain), run_time=0.55)
        self.at("adjust weekly")
        cycle, label = weekly_adjustment()
        self.play(FadeOut(rain), run_time=0.27)
        self.play(Create(cycle), FadeIn(label), run_time=0.65)
        self.finish()


class S04GuidingIdeaAndReshape(SpokenScene):
    def construct(self):
        frame, head, cue, action, link = daily_plan("Hang up backpack", "Walk 15 minutes")
        backup = plan_backup()
        adjustment = weekly_adjustment()
        self.add(frame, head, cue, action, link, backup, adjustment)
        self.at("Clear cues")
        self.play(cue.box.animate.set_fill("#85562e"), FadeOut(adjustment), run_time=0.9)
        self.at("small actions")
        self.play(cue.box.animate.set_fill(CUE_FILL), action.box.animate.set_fill("#486638"), run_time=0.85)
        self.at("backup plans")
        self.play(action.box.animate.set_fill(PLAN_FILL), backup[1].box.animate.set_fill("#486638"), run_time=0.76)
        self.at("the habit loop")
        self.play(link.animate.set_color(TEXT), backup[1].box.animate.set_fill(PLAN_FILL), run_time=0.68)
        self.play(link.animate.set_color(BLUE), run_time=0.55)
        self.at("To reshape an old habit")
        floor, lane, sofa, handset = room()
        wish = wish_bubble()
        self.play(FadeOut(VGroup(head, cue, action, link, backup)), run_time=0.34)
        self.play(ReplacementTransform(frame, floor), FadeIn(VGroup(lane, sofa, handset, scope_tag(size=28))),
                  FadeIn(wish), run_time=0.84)
        self.at("wishing harder")
        self.play(FadeOut(wish), run_time=1.43)
        self.at("its cue stays")
        send_signal(self, lane, handset[1], 1.76)
        self.at("Charge your phone")
        _, distant_lane, _, distant_phone = room(CHARGER_AT)
        self.play(Transform(handset, distant_phone), Transform(lane, distant_lane), run_time=2.56)
        self.at("Practice paking")
        new_lane, dinner, pack = evening_plan()
        self.play(FadeIn(VGroup(dinner.box, pack.box)), Create(new_lane), run_time=1.36)
        self.play(FadeIn(pack.label), run_time=0.38)
        self.at("clearing dinner")
        self.play(FadeIn(dinner.label), new_lane.animate.set_fill(DIM_BLUE), run_time=0.62)
        self.finish()


class S05MeanVsMedianMath(SpokenScene):
    def construct(self):
        floor, old_lane, sofa, handset = room(CHARGER_AT)
        link, dinner, pack = evening_plan()
        tag = scope_tag(size=28)
        self.add(floor, old_lane, sofa, handset, link, dinner, pack, tag)
        self.at("how long a new routine")
        self.play(FadeOut(VGroup(old_lane, sofa, handset)), run_time=0.76)
        self.at("might take")
        self.play(FadeOut(VGroup(dinner, pack)), run_time=0.58)
        axis, panel, columns, xs, order, bases, formula = timeline()
        self.at("summarize habit timelines")
        self.play(ReplacementTransform(link, axis), ReplacementTransform(floor, panel), run_time=1.07)
        self.play(LaggedStart(*(GrowFromEdge(col, DOWN) for col in columns), lag_ratio=0.14),
                  run_time=1.38)
        self.at("times in order")
        self.play(*(columns[j].animate.set_x(x) for x, j in zip(xs, order)), run_time=2.13)
        middle = columns[order[len(order) // 2]]
        self.at("middle value")
        halo = Ellipse(width=1.02, height=1.72, color=BLUE, stroke_width=4).move_to(middle)
        self.play(Create(halo), middle.animate.set_fill(BLUE), run_time=0.85)
        self.at("the median")
        median = place_label(T("Median", 32, BLUE, weight=BOLD), halo, dirs=(UP,), buff=0.21)
        self.play(FadeIn(median), run_time=0.58)
        self.at("For the mean")
        self.play(FadeOut(VGroup(halo, median)), FadeIn(formula[0]), middle.animate.set_fill(DIM_BLUE), run_time=0.63)
        self.at("add up all")
        self.play(FadeIn(formula[1]), LaggedStart(*(columns[i].animate.set_fill(BLUE) for i in order), lag_ratio=0.25),
                  run_time=1.72)
        self.at("divide that total")
        self.play(FadeIn(VGroup(formula[2], formula[3])), run_time=0.62)
        self.at("how many times")
        # Isolate the same-sized bases to emphasize one contribution per marker.
        self.play(LaggedStart(*(GrowFromCenter(dot) for dot in bases), lag_ratio=0.15),
                  formula[3].animate.set_color(TEXT), run_time=1.37)
        self.finish()


class S06WhyMeanShifts(SpokenScene):
    def construct(self):
        panels, heading, values = study_cards()
        axis, panel, columns, _, _, bases, formula = timeline(ordered=True)
        self.add(axis, panel, columns, bases, formula, scope_tag(size=28))
        self.at("In one study")
        self.play(FadeOut(formula), run_time=0.25)
        self.play(FadeOut(VGroup(panel, columns, bases)), Transform(axis, summary_axis()),
                  GrowFromEdge(panels.left_frame, LEFT), run_time=0.81)
        self.play(FadeIn(heading), run_time=0.39)
        self.at("daily routines")
        self.play(FadeIn(panels.left_head), panels.left_frame.animate.set_fill("#30516a"), run_time=0.86)
        self.at("the median estimate")
        self.play(FadeIn(values[0][0]), run_time=0.58)
        self.at("66 days")
        self.play(FadeIn(values[0][1], shift=UP * 0.13), run_time=0.73)
        self.at("In an adult")
        self.play(FadeIn(panels.right_frame), panels.left_frame.animate.set_fill(BLUE_PANEL), run_time=0.59)
        self.at("healthy eating")
        self.play(FadeIn(panels.right_head), run_time=0.53)
        self.play(FadeIn(values[1][0]), run_time=0.42)
        self.at("was 59")
        self.play(FadeIn(values[1][1], shift=UP * 0.13), run_time=0.77)
        self.at("Both medians")
        self.play(panels.left_frame.animate.set_fill("#30516a"),
                  panels.right_frame.animate.set_fill("#30516a"), run_time=0.95)
        self.at("around two months")
        approx = T("Around two months", 34, BLUE, weight=BOLD).move_to(pt(0, -2.27))
        self.play(FadeIn(approx), run_time=0.68)
        self.at("rough time scale")
        self.play(panels.left_frame.animate.set_fill(BLUE_PANEL),
                  panels.right_frame.animate.set_fill(BLUE_PANEL), run_time=1.56)
        self.at("Your routine may")
        varies = T("Individual times vary", 34, TEXT).move_to(approx)
        self.play(swap(approx, varies, run_time=1.15))
        self.finish()


class S07FairTest(SpokenScene):
    def construct(self):
        panels, heading, values = study_cards()
        axis = summary_axis()
        varies = T("Individual times vary", 34, TEXT).move_to(pt(0, -2.27))
        tag = scope_tag(size=28)
        self.add(panels, heading, values, axis, varies, tag)
        frame, plan_head, cue, action, link = daily_plan()
        plan = VGroup(frame, plan_head, cue, action, link)
        self.at("scientists check")
        self.play(FadeOut(VGroup(panels, heading, values, axis, varies)), run_time=0.46)
        self.play(FadeIn(frame), run_time=0.30)
        self.at("an if then plan")
        self.play(FadeIn(VGroup(plan_head, cue, action, link)), run_time=0.75)
        self.at("fair two group test")
        lanes, starts, walks, names, words = test_tracks()
        self.play(FadeOut(plan), run_time=0.37)
        # One common starting line divides into the two comparison tracks.
        upper, lower = axis.copy(), axis
        self.add(upper, lower)
        self.play(ReplacementTransform(upper, lanes[0]), ReplacementTransform(lower, lanes[1]),
                  FadeIn(walks), run_time=1.37)
        self.at("Randomly split volunteers")
        self.play(LaggedStart(*(FadeIn(name) for name in names), lag_ratio=0.35), run_time=1.33)
        self.at("sharing one goal")
        shared = T("Same goal, schedule, checklist", 40, TEXT, weight=BOLD).move_to(pt(0, 2.90))
        self.play(FadeIn(shared), run_time=0.56)
        self.play(*(icon[0].animate.set_fill("#2b5960") for icon in walks), run_time=1.12)
        self.at("Change only one thing")
        self.play(FadeOut(shared), FadeIn(starts), run_time=0.94)
        self.at("the planning strategy")
        self.play(FadeIn(words), *(icon[0].animate.set_fill(ROUTINE_FILL) for icon in walks),
                  run_time=0.62)
        self.play(starts[0].animate.set_fill("#773839"), starts[1].animate.set_fill("#85562e"), run_time=0.69)
        self.at("which group follows through")
        self.play(starts[0].animate.set_fill(WISH_FILL), starts[1].animate.set_fill(CUE_FILL),
                  lanes.animate.set_fill(BLUE), run_time=0.99)
        self.play(lanes.animate.set_fill(DIM_BLUE), run_time=0.58)
        self.finish()


class S08Predict(SpokenScene):
    def construct(self):
        lanes, starts, walks, names, words = test_tracks()
        tag = scope_tag(size=28)
        self.add(lanes, starts, walks, names, words, tag)
        self.at("fair two week test")
        heading = T("Two-week test", 39, TEXT, weight=BOLD).move_to(pt(0, 2.70))
        self.play(FadeIn(heading), run_time=0.50)
        self.at("compares those groups")
        self.play(FadeOut(VGroup(starts, walks, words, names)), run_time=0.42)
        strips, labels, checks = walking_checklist()
        self.play(FadeOut(lanes), FadeIn(strips), run_time=0.65)
        self.play(FadeIn(labels), run_time=0.45)
        self.at("group completes more")
        self.play(LaggedStart(*(FadeIn(mark) for mark in checks[0]), lag_ratio=0.16), run_time=0.72)
        self.play(LaggedStart(*(FadeIn(mark) for mark in checks[1]), lag_ratio=0.16), run_time=1.34)
        self.at("Does that result")
        card = predict_card()
        self.play(FadeOut(heading), FadeIn(card.question), run_time=0.56)
        self.at("walking felt automatic")
        self.play(FadeIn(card.chips[0]), run_time=0.70)
        self.at("or just which group")
        self.play(FadeIn(card.chips[1]), run_time=0.76)
        self.at("followed through more")
        self.play(strips[0].animate.set_fill("#345873"), strips[1].animate.set_fill("#345873"), run_time=0.77)
        self.play(strips[0].animate.set_fill(BLUE_PANEL), strips[1].animate.set_fill(BLUE_PANEL),
                  run_time=1.51, rate_func=linear)
        self.finish()


class S09PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*walking_checklist(), scope_tag(size=28), predict_card())
        self.wait(4.5)


class S10Reveal(SpokenScene):
    def construct(self):
        strips, labels, checks = walking_checklist()
        tag = scope_tag(size=28)
        card = predict_card()
        answer = card.chips[1]
        self.add(strips, labels, checks, tag, card)
        self.at("We know which group")
        self.play(answer[0].animate.set_fill(PLAN_FILL, opacity=1).set_stroke(GREEN),
                  answer[1].animate.set_color(GREEN), strips[1].animate.set_fill("#34685f"),
                  run_time=0.50, rate_func=linear)
        self.at("checklist counts")
        for row, duration in zip(checks, (1.03, 1.40)):
            self.play(LaggedStart(*(
                AnimationGroup(tile.animate.set_fill("#39777d"), mark.animate.set_color(TEXT))
                for tile, mark in row
            ), lag_ratio=0.18), run_time=duration)
        self.at("It never asks")
        self.play(FadeOut(card.chips[0]), *(
            AnimationGroup(tile.animate.set_fill(ROUTINE_FILL), mark.animate.set_color(TEAL))
            for row in checks for tile, mark in row
        ), run_time=1.12)
        self.play(FadeOut(card.question), run_time=0.60)
        self.at("Comparing completed days")
        self.play(strips[0].animate.set_fill("#30516a"), run_time=1.10)
        self.play(strips[1].animate.set_fill("#30516a"), run_time=1.10)
        self.at("helps people follow through")
        self.play(strips[0].animate.set_fill(BLUE_PANEL), strips[1].animate.set_fill("#294b49"),
                  run_time=1.18)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        strips, labels, checks = walking_checklist()
        strips[1].set_fill("#294b49")
        card = predict_card()
        answer = card.chips[1]
        answer[0].set_fill(PLAN_FILL, opacity=1).set_stroke(GREEN)
        answer[1].set_color(GREEN)
        tag = scope_tag(size=28)
        self.add(strips, labels, checks, tag, answer)

        floor, old_lane, sofa, handset = room(CHARGER_AT)
        wish = wish_bubble()
        wish.box.set_stroke(opacity=0.52)
        self.at("Wishes can fade")
        self.play(FadeOut(VGroup(labels, checks, answer, *strips[2:])), run_time=0.40)
        self.play(ReplacementTransform(strips[0], old_lane), ReplacementTransform(strips[1], floor),
                  FadeIn(sofa), FadeIn(handset), FadeIn(wish), run_time=1.15)
        self.at("because they give")
        self.play(FadeOut(wish), run_time=1.46)
        self.at("Pair one small action")
        lane, dinner, pack = evening_plan()
        self.play(FadeIn(pack.box), run_time=0.59)
        self.play(FadeIn(pack.label), run_time=0.51)
        self.at("steady daily cue")
        self.play(FadeIn(dinner.box), GrowFromEdge(lane, LEFT), run_time=0.65)
        self.play(FadeIn(dinner.label), run_time=0.45)
        self.at("a backup plan")
        backup = ArcBetweenPoints(pt(-2.49, -2.15), pt(2.44, -2.15), angle=-0.51, color=GREEN, stroke_width=4.5)
        name = T("Backup", 30, GREEN).move_to(pt(0, -1.47))
        self.play(Create(backup), run_time=0.77)
        self.play(FadeIn(name), run_time=0.42)
        self.at("give your new routine")
        thick = track(lane.get_left(), lane.get_right(), 0.50, DIM_BLUE)
        self.play(Transform(lane, thick), run_time=0.66)
        signal = plate(1.04, 0.34, BLUE, BLUE, lane.get_left() + RIGHT * 0.53, radius=0.16, stroke=0)
        for _ in range(2):
            signal.move_to(lane.get_left() + RIGHT * 0.53)
            self.play(FadeIn(signal), run_time=0.12)
            self.play(signal.animate.move_to(lane.get_right() + LEFT * 0.53),
                      run_time=0.83, rate_func=linear)
            self.play(FadeOut(signal), pack.box.animate.set_fill("#486638"), run_time=0.21)
            self.play(pack.box.animate.set_fill(PLAN_FILL), run_time=0.20)
        self.finish()


class S12End(EndCard):
    LINE = "Clear cues and backup plans make routines easier to repeat."
