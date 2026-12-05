"""The cue-to-routine diagram and the study timeline from the lesson."""

from bp_parts import *
from bp_style import EndCard

# House palette from the reference film. Amber distinguishes the cue from the gold payoff.
AMBER = "#F0A652"  # cue and recurring setting
# TEAL: routine; GOLD: reward; BLUE: automaticity and study data; RED: myth and hurdles.
# GREY: unlinked goal; TEXT: neutral text.

CUE = np.array([-4.55, 0.35, 0])
ROUTINE = np.array([1.40, 0.35, 0])
GAUGE_X = 5.02
WALK_STUDY_END_LEVEL = 0.76
NODE_RADIUS = 1.73
TRACK_Y = 0.35
PACK = np.array([0.85, -2.49, 0])
MYTH_HOME = np.array([-1.57, 2.48, 0])
LESSON_TITLE = "Habit Loops and Setting a Realistic Goal"
FILM_TITLE = "How Habits Stick and How Long They Take"
QUESTION = "When is it more automatic?"
OPTIONS = ("Lunch", "After dinner")


def point(x, y):
    return np.array([x, y, 0.0])


def rounded(w, h, color, fill=0.24, stroke=3, radius=0.20):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, stroke_color=color,
        stroke_width=stroke, fill_color=color, fill_opacity=fill,
    )


def couch_icon():
    back = rounded(2.05, 0.88, AMBER, fill=0.35).move_to(UP * 0.38)
    seat = rounded(2.34, 0.61, AMBER, fill=0.46).move_to(DOWN * 0.32)
    arms = VGroup(*[
        rounded(0.46, 0.70, AMBER, fill=0.72).move_to(point(x, -0.15))
        for x in (-1.04, 1.04)
    ])
    legs = VGroup(*[
        Line(point(x, -0.63), point(x, -0.82), color=AMBER, stroke_width=6)
        for x in (-0.83, 0.83)
    ])
    seam = Line(point(0, 0.08), point(0, 0.66), color=AMBER, stroke_width=2)
    return VGroup(back, seam, legs, seat, arms)


def phone_icon():
    body = rounded(1.32, 2.64, TEAL, fill=0.24, stroke=4, radius=0.22)
    screen = rounded(1.06, 1.88, TEAL, fill=0.13, stroke=1.4, radius=0.13).move_to(UP * 0.02)
    speaker = Line(LEFT * 0.16, RIGHT * 0.16, stroke_width=3, color=TEAL).shift(UP * 1.13)
    button = Dot(DOWN * 1.16, radius=0.053, color=TEAL)
    return VGroup(body, screen, speaker, button)


def phone_feed(offset=0):
    """Clip scrolling blocks at the screen edges, preserving the frame around the display."""
    blocks = VGroup()
    for i in range(-4, 5):
        y = (i - offset) * 0.55
        lo, hi = max(-0.77, y - 0.205), min(0.81, y + 0.205)
        if hi > lo:
            width = (0.81, 0.54, 0.71)[i % 3]
            blocks.add(Rectangle(
                width=width, height=hi - lo, stroke_width=0,
                fill_color=TEAL, fill_opacity=(0.68, 0.47, 0.84)[i % 3],
            ).move_to(ROUTINE + point(-0.405 + width / 2, (lo + hi) / 2)))
    return blocks


def plate_icon():
    rim = Circle(radius=0.78, color=AMBER, stroke_width=5, fill_color=AMBER, fill_opacity=0.26)
    well = Circle(radius=0.53, color=AMBER, stroke_width=2.5)
    fork = VGroup(Line(point(-1.06, -0.57), point(-1.06, 0.28), color=AMBER, stroke_width=4))
    for x in (-1.17, -1.06, -0.95):
        fork.add(Line(point(x, 0.25), point(x, 0.58), color=AMBER, stroke_width=3))
    knife = Line(point(1.06, -0.57), point(1.06, 0.58), color=AMBER, stroke_width=6)
    return VGroup(rim, well, fork, knife)


def steps_icon():
    pair = VGroup()
    for x, y, angle in ((-0.48, -0.43, -0.32), (0.48, 0.43, 0.32)):
        sole = Ellipse(width=0.53, height=1.04, color=TEAL, stroke_width=3,
                       fill_color=TEAL, fill_opacity=0.72).rotate(angle).move_to(point(x, y))
        heel = Ellipse(width=0.43, height=0.39, color=TEAL, stroke_width=2,
                       fill_color=TEAL, fill_opacity=0.44).rotate(angle).next_to(sole, DOWN, buff=0.10)
        pair.add(VGroup(sole, heel))
    return pair.move_to(ORIGIN)


def backpack_icon(color=GREY):
    strap = Arc(radius=0.19, start_angle=0, angle=PI, color=color, stroke_width=4).shift(UP * 0.54)
    case = rounded(1.02, 1.14, color, fill=0.38, radius=0.28)
    pouch = rounded(0.68, 0.39, color, fill=0.29, radius=0.10).shift(DOWN * 0.26)
    zip_line = Line(point(-0.23, -0.18), point(0.23, -0.18), color=color, stroke_width=2.5)
    return VGroup(strap, case, pouch, zip_line).move_to(PACK)


def node_shell(center, color):
    return Circle(radius=NODE_RADIUS, color=color, stroke_width=3.2,
                  fill_color=color, fill_opacity=0.28).move_to(center)


def routine_track(width=8):
    return Line(CUE + RIGHT * (NODE_RADIUS + 0.12), ROUTINE + LEFT * (NODE_RADIUS + 0.12),
                color=BLUE, stroke_width=width)


def reward_track():
    start = ROUTINE + point(-0.82, -1.62)
    end = CUE + point(0.82, -1.62)
    return CubicBezier(start, point(0.41, -3.18), point(-3.57, -3.18), end,
                       stroke_color=GOLD, stroke_width=7)


def habit_picture(example="phone", strength=8):
    """Matched positions for the evening loop and the study's walk example."""
    cue_shell = node_shell(CUE, AMBER)
    routine_shell = node_shell(ROUTINE, TEAL)
    cue_glyph = (couch_icon() if example == "phone" else plate_icon()).move_to(CUE)
    routine_glyph = (phone_icon() if example == "phone" else steps_icon()).move_to(ROUTINE)
    cue = VGroup(cue_shell, cue_glyph)
    action = VGroup(routine_shell, routine_glyph)
    return cue, action, routine_track(strength)


def evening():
    cue, action, link = habit_picture()
    return VGroup(cue, action, link, phone_feed()), backpack_icon().fade(0.58)


def schematic():
    return scope_tag(size=28, color=TEXT)


def myth_badge(center):
    return boxed_label("21 days?", color=RED, size=38, pad=0.25, fill_opacity=0.24).move_to(center)


def signal(path, color=BLUE, seconds=0.9, radius=0.22):
    """A single activation travels along the cue link or reward return."""
    bead = Dot(path.get_start(), radius=radius, color=color).set_z_index(4)
    return Succession(
        FadeIn(bead, run_time=0.10),
        MoveAlongPath(bead, path, run_time=seconds - 0.20, rate_func=linear),
        FadeOut(bead, run_time=0.10),
    )


def scroll(feed, seconds=1.6):
    return UpdateFromAlphaFunc(feed, lambda mob, a: mob.become(phone_feed(-3 * a)),
                               rate_func=linear, run_time=seconds)


def activate_phone(action, feed, seconds, glow=0.56):
    return AnimationGroup(action[0].animate.set_fill(TEAL, glow), scroll(feed, seconds),
                          run_time=seconds)


def strength_gauge(level):
    """Schematic level: bar only, with no numerical scale or measured values."""
    shell = rounded(2.44, 4.47, BLUE, fill=0.26, radius=0.27).move_to(point(GAUGE_X, 0.30))
    label = place_label(T("Automaticity", 30, BLUE), shell, dirs=(UP,), buff=0.26)
    bottom = -1.66
    fill = always_redraw(lambda: Rectangle(
        width=1.93, height=3.91 * level.get_value(), stroke_width=0,
        fill_color=BLUE, fill_opacity=0.66,
    ).move_to(point(GAUGE_X, bottom + 3.91 * level.get_value() / 2)))
    return shell, fill, label


def divided_study_board():
    return rounded(9.23, 1.72, BLUE, fill=0.28).move_to(point(-1.57, -2.48))


def study_timeline():
    plot = Plot(box=(-5.82, 2.67, -2.47, -1.90), xr=(0, 84), yr=(0, 1), color=BLUE, stroke=4)
    title = T("84 days of tracking", 34, BLUE).move_to(point(-1.57, -1.94))
    ticks = VGroup(*[
        Line(plot.pt(day, 0), plot.pt(day, 0) + DOWN * 0.30, color=BLUE, stroke_width=4)
        for day in (0, 3, 7, 12, 16, 21, 28, 31, 38, 41, 47, 53, 57, 65, 67, 75, 80, 84)
    ])
    return divided_study_board(), plot.axes[0], title, ticks


def table_icon():
    top = rounded(3.28, 0.42, AMBER, fill=0.72, radius=0.17).shift(UP * 0.50)
    legs = VGroup(*[
        rounded(0.31, 1.42, AMBER, fill=0.44, radius=0.10).move_to(point(x, -0.38))
        for x in (-1.16, 1.16)
    ])
    return VGroup(legs, top)


def water_glass():
    outline = Polygon(point(-0.78, 1.08), point(0.78, 1.08), point(0.53, -1.10), point(-0.53, -1.10),
                      color=TEAL, stroke_width=4.5, fill_color=TEAL, fill_opacity=0.24)
    water = Polygon(point(-0.59, 0.18), point(0.59, 0.18), point(0.45, -0.98), point(-0.45, -0.98),
                    color=TEAL, stroke_width=0, fill_color=TEAL, fill_opacity=0.72)
    return VGroup(outline, water).shift(UP * 0.50)


def lunch_picture():
    panels = TwoPanel(*OPTIONS, colors=(AMBER, AMBER), width=12.8, gap=2.9,
                      top=3.06, bottom=-1.53, size=36)
    panels.left_frame.set_fill(AMBER, 0.32)
    panels.right_frame.set_fill(AMBER, 0.32)
    left = panels.put(table_icon(), "left")
    right = panels.put(table_icon(), "right")
    card = question_card(QUESTION, OPTIONS, y=-3.36, color=TEXT, size=36, chip_size=30)
    card.shift(RIGHT * 0.5)
    return panels, left, right, water_glass(), card


class S00Hook(SpokenScene):
    def construct(self):
        cue, action, link = habit_picture()
        feed = phone_feed()
        bag = backpack_icon().fade(0.58)
        badge = myth_badge(MYTH_HOME)
        self.add(cue, action, schematic())
        self.at("why did your hand")
        self.play(Create(link), run_time=0.36)
        self.add(feed)
        self.play(Succession(signal(link, AMBER, 0.95), scroll(feed, 1.68)))
        self.at("you sat on")
        self.play(cue[0].animate.set_fill(AMBER, 0.44), run_time=0.65)
        self.at("planning to pack")
        self.play(FadeIn(bag), cue[0].animate.set_fill(AMBER, 0.28), run_time=0.85)
        self.at("suddenly your thumb")
        self.play(Succession(signal(link, AMBER, 0.55), activate_phone(action, feed, 2.22)))
        self.at("and do new habits")
        self.play(FadeIn(badge.box), run_time=0.54)
        self.at("in 21 days")
        self.play(FadeIn(badge.label), run_time=0.38)
        self.finish()


class S01Title(TitleCard):
    LESSON = LESSON_TITLE
    TITLE = FILM_TITLE

    def construct(self):
        world, bag = evening()
        world[1][0].set_fill(TEAL, 0.56)
        badge = myth_badge(MYTH_HOME)
        title = fit_text(self.TITLE, max_w=10.7, size=44, min_size=36,
                         font=TITLE_FONT).move_to(point(0, 3.33))
        lesson = T(self.LESSON, 28, TEXT).move_to(point(-3.15, -3.30))
        self.add(world, bag, badge, schematic())
        self.play(FadeIn(title), FadeIn(lesson), signal(world[2], AMBER, 0.8), run_time=0.80)
        self.play(activate_phone(world[1], world[3], 1.16, glow=0.28))


class S02HabitLoop(SpokenScene):
    def construct(self):
        cue, action, link = habit_picture()
        feed = phone_feed()
        cue_label = place_label(T("Cue: couch", 34, AMBER), cue, dirs=(UP,), buff=0.26)
        action_label = place_label(T("Routine: phone", 34, TEAL), action, dirs=(UP,), buff=0.26)
        payoff = reward_track()
        payoff_label = T("Reward: quick payoff", 32, GOLD).move_to(point(-1.57, -3.19))
        link_label = T("Habit link", 31, BLUE).move_to(point(-1.57, 1.10))
        self.add(cue, action, link, feed, schematic())
        self.at("a cue is")
        self.play(FadeIn(cue_label), cue[0].animate.set_fill(AMBER, 0.40), run_time=0.9)
        self.at("sitting on the couch")
        self.play(cue[0].animate.set_fill(AMBER, 0.28), run_time=0.7)
        self.at("the routine is")
        self.play(FadeIn(action_label), run_time=0.52)
        self.at("grabbing the phone")
        self.play(activate_phone(action, feed, 1.48))
        self.at("a habit is")
        self.play(link.animate.set_stroke(width=12), action[0].animate.set_fill(TEAL, 0.28),
                  run_time=1.15)
        self.at("learned through practice")
        self.play(signal(link, AMBER, 0.96), FadeIn(link_label), run_time=0.96)
        self.at("a reward is", lead=0.85)
        self.play(Create(payoff), FadeOut(link_label), run_time=1.28)
        self.at("quick payoff")
        self.play(FadeIn(payoff_label), run_time=0.54)
        self.at("like entertainment")
        self.play(activate_phone(action, feed, 0.92))
        self.at("builds early repetition")
        self.play(signal(payoff, GOLD, 1.54), action[0].animate.set_fill(TEAL, 0.28),
                  cue[0].animate.set_fill(AMBER, 0.42), run_time=1.54)
        self.finish()


class S03Automaticity(SpokenScene):
    def construct(self):
        cue, action, link = habit_picture(strength=12)
        cue[0].set_fill(AMBER, 0.42)
        feed = phone_feed()
        payoff = reward_track()
        level = ValueTracker(0.07)
        shell, fill, label = strength_gauge(level)
        self.add(cue, action, link, feed, payoff, schematic())
        self.at("repeating that loop")
        self.play(FadeIn(shell), FadeIn(fill), signal(link, AMBER, 0.92),
                  cue[0].animate.set_fill(AMBER, 0.28))
        self.at("builds automaticity")
        self.play(FadeIn(label), signal(payoff, GOLD, 1.6), level.animate.set_value(0.25), run_time=1.6)
        self.at("that means an action")
        self.play(Succession(signal(link, AMBER, 0.72), scroll(feed, 1.15)),
                  level.animate.set_value(0.46), link.animate.set_stroke(width=18), run_time=1.8)
        self.at("without deciding each step")
        self.play(Succession(signal(link, AMBER, 0.62), activate_phone(action, feed, 2.35)),
                  level.animate.set_value(0.60), link.animate.set_stroke(width=21), run_time=3.1)
        self.at("early rewards help")
        self.play(signal(payoff, GOLD, 2.05), level.animate.set_value(0.73),
                  action[0].animate.set_fill(TEAL, 0.28), payoff.animate.set_stroke(width=12),
                  run_time=2.05)
        self.at("the link grows strong")
        self.play(link.animate.set_stroke(width=25), level.animate.set_value(0.94), run_time=1.33)
        self.at("the queue alone")
        self.play(signal(link, AMBER, 0.89))
        self.at("launch the routine")
        self.play(activate_phone(action, feed, 0.86))
        self.at("without a fresh payoff")
        dashes = DashedVMobject(reward_track(), num_dashes=22, dashed_ratio=0.48).set_opacity(0.33)
        self.play(FadeOut(payoff), FadeIn(dashes), run_time=0.73)
        self.finish()


class S04Myth(SpokenScene):
    def construct(self):
        gauge = VGroup(*strength_gauge(ValueTracker(0.94)))
        cue, action, link = habit_picture(strength=25)
        action[0].set_fill(TEAL, 0.56)
        world = VGroup(cue, action, link, phone_feed(-3),
                       DashedVMobject(reward_track(), num_dashes=22, dashed_ratio=0.48).set_opacity(0.33))
        badge = myth_badge(MYTH_HOME)
        note = rounded(6.72, 3.8, RED, fill=0.265, radius=0.30).move_to(point(-1.65, 0.12))
        badge_center = point(-1.65, 1.00)
        heading = T("1960 surgery note", 34, TEXT).move_to(point(-1.65, -1.35))
        adjustment = VGroup(T("Adjusting to a", 30, TEXT), T("changed appearance", 30, TEXT))
        adjustment.arrange(DOWN, buff=0.18).move_to(point(-1.65, -0.15))
        self.add(world, gauge, schematic(), badge)
        self.at("where did the 21")
        self.play(FadeOut(world), FadeOut(gauge), run_time=0.55)
        self.play(badge.animate.move_to(badge_center), run_time=0.70)
        self.at("not from a habit")
        self.play(FadeIn(note), run_time=1.16)
        self.bring_to_front(badge)
        self.at("in 1960")
        self.play(FadeIn(heading), run_time=0.58)
        self.at("a plastic surgeon")
        self.play(note.animate.set_fill(RED, 0.34), run_time=1.35)
        self.at("patients averaged about")
        self.play(badge.box.animate.set_fill(BG, 0.87).set_stroke(width=6), run_time=1.08)
        self.at("adjust to a changed")
        self.play(FadeIn(adjustment), note.animate.set_fill(RED, 0.46), run_time=0.77)
        self.at("popular advice stretched")
        self.play(FadeOut(heading), FadeOut(adjustment), FadeOut(badge.label), run_time=0.38)
        stretched = Line(point(-6.25, 0.0), point(2.95, 0.0), color=RED, stroke_width=7)
        self.play(ReplacementTransform(badge.box, stretched),
                  note.animate.stretch_to_fit_width(9.72).set_fill(RED, 0.28), run_time=1.16)
        reference = DashedLine(stretched.get_start(), stretched.get_end(), color=RED,
                               stroke_width=5, dash_length=0.23)
        myth = place_label(T("21-day myth", 34, RED), reference, dirs=(UP,), buff=0.37)
        self.play(ReplacementTransform(stretched, reference), FadeIn(myth), run_time=0.76)
        self.finish()


class S05LallyStudy(SpokenScene):
    def construct(self):
        level = ValueTracker(0.10)
        gauge = VGroup(*strength_gauge(level))
        cue, action, link = habit_picture("walk")
        study = T("Lally, 2010", 32, BLUE).move_to(point(-1.55, 0.28))
        adults = T("96 adults enrolled", 46, BLUE).move_to(point(-1.55, 1.20))
        headline = rounded(8.58, 3.44, BLUE, fill=0.28, radius=0.28).move_to(point(-1.55, 0.94))
        cue_name = place_label(T("After dinner", 32, AMBER), cue, dirs=(UP,), buff=0.25)
        walk_name = place_label(T("Daily walk", 32, TEAL), action, dirs=(UP,), buff=0.25)
        board, axis, day_label, ticks = study_timeline()
        self.add(schematic())
        self.at("lally's team enrolled")
        self.play(FadeIn(headline), run_time=0.72)
        self.at("96 adults")
        self.play(FadeIn(adults), run_time=0.48)
        self.play(FadeIn(study), run_time=0.40)
        self.at("each person picked")
        self.play(FadeOut(adults), FadeOut(study), FadeOut(headline), run_time=0.55)
        self.play(FadeIn(cue[0]), FadeIn(action[0]), run_time=0.82)
        self.at("activity routine")
        self.play(FadeIn(cue[1]), FadeIn(action[1]), run_time=0.66)
        self.at("an after dinner walk")
        self.play(FadeIn(cue_name), FadeIn(walk_name), FadeIn(gauge), run_time=0.72)
        self.at("repeat it in one setting")
        self.play(Create(link), cue[0].animate.set_fill(AMBER, 0.50), run_time=0.54)
        self.play(signal(link, AMBER, 0.78), action[0].animate.set_fill(TEAL, 0.48), run_time=0.78)
        self.at("84 days")
        self.play(FadeIn(board), Create(axis), run_time=0.54)
        self.play(FadeIn(day_label), run_time=0.40)
        self.at("rate how automatic")
        self.play(LaggedStart(*[GrowFromPoint(t, t.get_start()) for t in ticks], lag_ratio=0.21),
                  level.animate.set_value(WALK_STUDY_END_LEVEL), run_time=2.18)
        self.finish()


class S06MedianMath(SpokenScene):
    def construct(self):
        cue, action, link = habit_picture("walk")
        cue[0].set_fill(AMBER, 0.50)
        action[0].set_fill(TEAL, 0.48)
        gauge = VGroup(*strength_gauge(ValueTracker(WALK_STUDY_END_LEVEL)))
        cue_name = place_label(T("After dinner", 32, AMBER), cue, dirs=(UP,), buff=0.25)
        walk_name = place_label(T("Daily walk", 32, TEAL), action, dirs=(UP,), buff=0.25)
        before = VGroup(cue, action, link, gauge, cue_name, walk_name, *study_timeline())
        field = rounded(12.38, 5.06, BLUE, fill=0.278, radius=0.28).move_to(point(0, 0.34))
        title = T("39 estimated times", 40, BLUE).move_to(point(0, 2.12))
        rng = np.random.default_rng(39)
        locations = [point(x, y) for y in (0.94, 0.12, -0.70) for x in np.linspace(-5.53, 5.53, 13)]
        permutation = rng.permutation(39)
        dots = VGroup(*[Dot(locations[i], radius=0.105, color=BLUE) for i in permutation])
        ranked = [point(x, 0.19) for x in np.linspace(-5.61, 5.61, 39)]
        shortest = T("Shortest", 30, TEXT).move_to(point(-4.9, -0.82))
        longest = T("Longest", 30, TEXT).move_to(point(4.9, -0.82))
        ring = Circle(radius=0.165, color=GOLD, stroke_width=3.5).move_to(ranked[19])
        median = boxed_label("Median: 66 days", BLUE, size=44, fill_opacity=0.23).move_to(point(0, -1.13))
        self.add(before, schematic())
        self.at("for 39 adults")
        self.wait(0.28)
        self.remove(before)
        self.add(field)
        self.at("daily scores formed")
        self.play(LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.12), run_time=2.45)
        self.at("researchers estimated habit times")
        self.play(FadeIn(title), run_time=0.62)
        self.at("from those curves")
        self.play(LaggedStart(*[d.animate.set_color(TEXT) for d in dots], lag_ratio=0.09),
                  run_time=1.75)
        self.at("order those times")
        self.play(LaggedStart(*[d.animate.move_to(p).set_color(BLUE) for d, p in zip(dots, ranked)],
                              lag_ratio=0.035), run_time=1.72)
        self.play(FadeIn(shortest), FadeIn(longest), run_time=0.60)
        self.at("the middle value")
        self.play(Create(ring), run_time=0.74)
        self.at("66 days")
        self.play(FadeIn(median), run_time=0.66)
        self.at("repeating an action")
        self.play(FadeOut(VGroup(field, title, dots, shortest, longest, ring, median)), run_time=0.30)
        cue, action, link = habit_picture()
        feed = phone_feed()
        self.play(FadeIn(cue), FadeIn(action), FadeIn(feed), Create(link), run_time=0.53)
        self.at("after the same cue")
        self.play(Succession(signal(link, AMBER, 0.76), scroll(feed, 2.26)),
                  link.animate.set_stroke(width=24), run_time=3.02)
        self.finish()


def estimate_plot():
    return Plot(box=(-5.94, 5.94, -1.83, 2.51), xr=(0, 270), yr=(0, 1),
                xlabel="Days", color=BLUE, label_size=33, stroke=4)


class S07Projections(SpokenScene):
    def construct(self):
        axis = estimate_plot()
        field = rounded(12.52, 5.58, BLUE, fill=0.266, radius=0.25).move_to(point(0, 0.06))
        x0, x84, x1 = [axis.pt(day, 0)[0] for day in (18, 84, 254)]
        top = 1.29
        extent = Line(point(x0, top), point(x1, top), color=BLUE, stroke_width=8)
        ends = VGroup(*[Line(point(x, top - 0.22), point(x, top + 0.22), color=BLUE, stroke_width=5)
                        for x in (x0, x1)])
        range_label = T("Estimated range", 39, BLUE).move_to(point(-0.25, 2.16))
        low_day, high_day = [
            T(str(day), 33, TEXT).move_to(point(x, -2.23))
            for x, day in ((x0, 18), (x1, 254))
        ]
        marker = Line(point(x84, -1.83), point(x84, 1.55), color=TEXT, stroke_width=4.5)
        tracking = T("Tracking ends", 30, TEXT).move_to(point(-3.84, 0.22))
        day84 = T("84", 33, TEXT).move_to(point(x84, -2.23))
        projected = Rectangle(width=x1 - x84, height=2.77, stroke_width=0,
                              fill_color=BLUE, fill_opacity=0.30).move_to(point((x1 + x84) / 2, -0.22))
        projected_label = T("Projected", 37, BLUE).move_to(point((x1 + x84) / 2, 0.22))
        summary_box = rounded(11.35, 5.65, BLUE, fill=0.272, radius=0.3).move_to(point(0, 0.12))
        year = T("2024 review", 31, BLUE).move_to(point(0, 2.19))
        studies = T("20 adult health-habit studies", 41, BLUE).move_to(point(0, 1.34))
        blocks = VGroup(*[rounded(0.63, 0.43, BLUE, fill=0.72, stroke=1.5, radius=0.09)
                          for _ in range(20)]).arrange_in_grid(2, 10, buff=(0.26, 0.22)).move_to(point(0, 0.05))
        variation = T("Wide variation", 43, TEXT).move_to(point(0, -1.28))
        limit = T("No single schedule for students", 37, TEXT).move_to(point(0, -1.45))
        self.add(field)
        self.at("individual estimates ranged")
        self.play(Create(axis.axes[0]), FadeIn(axis.xlabel), run_time=0.97)
        self.play(FadeIn(range_label), run_time=0.62)
        self.at("18 to 254")
        self.play(Create(ends[0]), FadeIn(low_day), run_time=0.50)
        self.play(Create(extent), run_time=1.12, rate_func=linear)
        self.play(Create(ends[1]), FadeIn(high_day), run_time=0.46)
        self.at("tracking stopped", lead=0.45)
        self.play(Create(marker), FadeIn(tracking), run_time=0.75)
        self.at("84 days")
        self.play(FadeIn(day84), run_time=0.48)
        self.at("came from extending")
        self.play(GrowFromEdge(projected, LEFT), run_time=2.03, rate_func=linear)
        self.bring_to_front(marker, extent, ends)
        self.at("past the last rating")
        self.play(FadeIn(projected_label), run_time=0.54)
        self.at("a 2024 review")
        self.play(FadeOut(VGroup(field, axis.axes[0], axis.xlabel, extent, ends, range_label, low_day,
                                 high_day, marker, tracking, day84, projected, projected_label)), run_time=0.48)
        self.play(FadeIn(summary_box), FadeIn(year), run_time=0.73)
        self.at("20 adult health habit studies")
        self.play(FadeIn(studies), LaggedStart(*[GrowFromCenter(b) for b in blocks], lag_ratio=0.078),
                  run_time=2.27)
        self.at("wide variation")
        self.play(FadeIn(variation), run_time=0.66)
        self.at("adult data cannot promise")
        self.play(swap(variation, limit, run_time=1.2))
        self.finish()


class S08Predict(SpokenScene):
    def construct(self):
        panels, left, right, water, card = lunch_picture()
        self.add(panels.left_frame)
        self.at("picture an adult")
        self.play(FadeIn(left), run_time=1.25)
        self.at("drinking water with")
        self.play(DrawBorderThenFill(water), run_time=0.85)
        self.at("with lunch every day")
        self.play(FadeIn(panels.left_head), run_time=0.59)
        self.at("now picture the same")
        self.play(FadeIn(panels.right_frame), run_time=0.83)
        self.at("sitting down at")
        self.play(TransformFromCopy(left, right), run_time=1.28)
        self.at("after dinner")
        self.play(FadeIn(panels.right_head), run_time=0.64)
        self.at("when would reaching")
        self.play(FadeIn(card.question), panels.left_frame.animate.set_fill(AMBER, 0.14),
                  panels.right_frame.animate.set_fill(AMBER, 0.14), run_time=0.84)
        self.at("at lunch or")
        self.play(FadeIn(card.chips[0]), run_time=0.37)
        self.at("or after dinner")
        self.play(FadeIn(card.chips[1]), panels.left_frame.animate.set_fill(AMBER, 0.32),
                  panels.right_frame.animate.set_fill(AMBER, 0.32),
                  run_time=1.93, rate_func=linear)
        self.finish()


class S09PredictPause(NarratedScene):
    def construct(self):
        self.add(*lunch_picture())
        self.wait(self.narration_s)


class S10Reveal(SpokenScene):
    def construct(self):
        panels, left, right, water, card = lunch_picture()
        link = Line(point(panels.left_frame.get_right()[0] + 0.08, 0.51),
                    point(water.get_left()[0] - 0.10, 0.51), color=BLUE, stroke_width=8)
        # Inset the pulse's center so the bead clears the highlighted panel border.
        pulse_path = Line(link.get_start() + RIGHT * 0.13, link.get_end())
        practice = T("Practiced at lunch", 33, BLUE).move_to(point(-3.71, -2.45))
        self.add(panels, left, right, water, card)
        self.at("at lunch")
        self.play(FadeOut(card), panels.left_frame.animate.set_fill(AMBER, 0.48).set_stroke(width=5),
                  panels.left_head.animate.set_color(TEXT), run_time=0.34, rate_func=linear)
        self.at("that's when the adult")
        self.play(FadeIn(practice), panels.left_frame.animate.set_fill(AMBER, 0.65),
                  run_time=1.05)
        self.at("has practiced reaching")
        self.play(Create(link), run_time=0.52)
        self.play(Succession(signal(pulse_path, BLUE, 0.70, radius=0.16),
                             water[1].animate(run_time=0.45).set_fill(TEAL, 1.0),
                             water[1].animate(run_time=0.55).set_fill(TEAL, 0.72)))
        self.at("the table looks the same")
        self.play(FadeOut(link), FadeOut(practice),
                  panels.left_frame.animate.set_fill(AMBER, 0.30), run_time=0.81)
        self.at("the time is different")
        self.play(panels.right_head.animate.set_color(TEXT), run_time=0.77)
        self.at("practice at lunch")
        self.play(Create(link), panels.left_frame.animate.set_fill(AMBER, 0.54), run_time=0.68)
        self.play(signal(pulse_path, BLUE, 0.85, radius=0.16),
                  link.animate.set_stroke(width=10), run_time=0.85)
        self.play(signal(pulse_path, BLUE, 0.72, radius=0.16),
                  link.animate.set_stroke(width=12), run_time=0.72)
        self.at("bring on the routine")
        self.play(Succession(signal(pulse_path, BLUE, 0.62, radius=0.16),
                             water[1].animate(run_time=0.45).set_fill(TEAL, 1.0)),
                  water[0].animate.set_fill(TEAL, 0.58), run_time=1.1)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        world, bag = evening()
        cue, action, link, feed = world
        link.set_stroke(width=24)
        dinner = VGroup(Circle(radius=0.67, color=AMBER, stroke_width=3, fill_color=AMBER,
                               fill_opacity=0.30), plate_icon().scale(0.43)).move_to(point(-4.55, -2.48))
        planned = DashedLine(point(-3.74, -2.48), point(0.20, -2.48), color=AMBER,
                             stroke_width=5, dash_length=0.17).set_opacity(0.65)
        unknown = place_label(T("?", 40, AMBER, weight=BOLD), planned, dirs=(UP,), buff=0.18)
        self.add(cue, action, feed, bag, schematic())
        self.at("sitting on the couch")
        self.play(Create(link), cue[0].animate.set_fill(AMBER, 0.53), run_time=0.50)
        self.play(Succession(signal(link, BLUE, 0.68), activate_phone(action, feed, 1.64)))
        self.at("practice linked that")
        self.play(Succession(signal(link, BLUE, 1.17), scroll(feed, 1.53)),
                  cue[0].animate.set_fill(AMBER, 0.34), link.animate.set_stroke(width=27),
                  run_time=2.70)
        self.at("next see how clear cues")
        self.play(FadeIn(dinner), Transform(bag, backpack_icon().fade(0.22)), run_time=1.15)
        self.at("and backup plans")
        self.play(Create(planned), run_time=1.42, rate_func=linear)
        self.at("a goal you actually pick")
        self.play(FadeIn(unknown, scale=0.8), Transform(bag, backpack_icon(TEAL)),
                  run_time=0.93)
        self.finish()


class S12End(EndCard):
    LINE = "Repeating an action after the same cue helps it become automatic."
