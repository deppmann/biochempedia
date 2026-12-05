"""Teaching film on forgetting curves and spaced practice."""
from bp_parts import *

# Colour map: GOLD = memory/savings, BLUE = study effort, RED = cramming,
# TEAL = spaced review, GREY = axes/forgotten terms, TEXT = time marker/labels.
FIELD = "#273347"
PAPER = "#2B384C"
FORGOTTEN = "#667286"
LESSON_TITLE = "Forgetting Curves and What Makes Practice Stick"
FILM_TITLE = "Why Newly Studied Material Often Fades Fast and Spacing Helps"

# Ebbinghaus's reported savings (hours, percent), as given in the lesson.
MEASUREMENTS = (
    (1 / 3, 58.2), (1, 44.2), (9, 35.8), (24, 33.7),
    (48, 27.8), (144, 25.4), (744, 21.1),
)
EARLY = MEASUREMENTS[:2]
LATE = MEASUREMENTS[4:6]
QUESTION = "Bigger or smaller drop?"
COMPARISON_HEADING_Y = 3.05


def point(x, y):
    return np.array([x, y, 0.0])


def panel(width, height, x, y, color=FIELD, border=None):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.22,
        fill_color=color, fill_opacity=1,
        stroke_color=border or color, stroke_width=2 if border else 0,
    ).move_to(point(x, y))


def terms_card(kind="science", faded=False):
    """One study card. The marks are list texture, with one mark per term."""
    syllables = kind == "syllables"
    color = BLUE if syllables else GOLD
    card = panel(7.2, 4.85, 0, 0.44, PAPER, color)
    head = T("Made-up syllables" if syllables else "Science terms", 38, color, weight=BOLD)
    head.move_to(point(0, 2.16))
    lengths = (1.55, 1.93, 1.38, 2.05, 1.72)
    fade_order = (0, 12, 6, 18, 3, 15, 9, 11, 5, 17)
    marks = VGroup()
    for i in range(20):
        column, row = divmod(i, 5)
        width = lengths[(i + (2 * column if syllables else column)) % 5] * 0.72
        left = -3.13 + 1.65 * column
        ink = FORGOTTEN if faded and i in fade_order else color
        mark = RoundedRectangle(
            width=width, height=0.31, corner_radius=0.11,
            fill_color=ink, fill_opacity=0.84, stroke_width=0,
        ).move_to(point(left + width / 2, 1.43 - 0.64 * row))
        marks.add(mark)
    return VGroup(card, head, marks), marks, fade_order


def story_timeline(at_end=False, learning=False):
    y = -2.64
    left, right = point(-4.85, y), point(3.48, y)
    rail = Line(left, right, color=GREY, stroke_width=4)
    for end in (left, right):
        rail.add(Line(end + UP * 0.10, end + DOWN * 0.10, color=GREY, stroke_width=3))
    marker = Dot(right if at_end else left, radius=0.115, color=WHITE)
    if learning:
        labels = VGroup(T("Learning", 30).move_to(point(-4.85, -3.23)))
    else:
        labels = VGroup(
            T("Thursday night", 30).move_to(point(-4.85, -3.22)),
            T("Next Friday", 30).move_to(point(3.48, -3.22)),
        )
    return rail, marker, labels, scope_tag(size=28, color=TEXT)


def dim_terms(marks, indices, count=10):
    return LaggedStart(
        *[marks[i].animate.set_fill(FORGOTTEN) for i in indices[:count]],
        lag_ratio=0.13,
    )


def bracket(left, right, y, color=TEXT, cap=0.13, stroke=4):
    return VGroup(
        Line(point(left, y), point(right, y), color=color, stroke_width=stroke),
        Line(point(left, y - cap), point(left, y + cap), color=color, stroke_width=stroke),
        Line(point(right, y - cap), point(right, y + cap), color=color, stroke_width=stroke),
    )


def effort_bars(fraction=0.5, saved=True, aligned=False):
    first_y, second_y = 0.72, -1.05
    x0, width = -4.85, 9.7
    height = 0.99

    def bar(left, length, y, color):
        return Rectangle(width=length, height=height, stroke_width=0,
                         fill_color=color, fill_opacity=0.89).move_to(point(left + length / 2, y))

    first = bar(x0, width, first_y, BLUE)
    saved_width = width * (1 - fraction)
    saving = bar(x0 + width - saved_width, saved_width, first_y, GOLD) if saved else VGroup()
    relearn_width = width * fraction
    relearn_x = x0 if aligned else -relearn_width / 2
    relearn = bar(relearn_x, relearn_width, second_y, BLUE)
    names = VGroup(
        T("First effort", 33, BLUE).move_to(point(x0, 1.49), aligned_edge=LEFT),
        T("Relearning effort", 33, BLUE).move_to(point(x0, -0.27), aligned_edge=LEFT),
    )
    return first, relearn, saving, names


def savings_plot(kind):
    """Stable plot geometry. Each comparison panel maps 0–100% to the same height."""
    if kind == "full":
        box, xr, xt = (-5.55, 5.63, -2.45, 2.61), (0, 1.1), [(1/3, "20 min"), (1, "1 hr")]
        background = panel(13.12, 6.46, 0, 0.15)
    elif kind == "early":
        box, xr, xt = (-5.65, -0.76, -1.85, 1.99), (0, 1.1), [(1/3, "20 min"), (1, "1 hr")]
        background = panel(6.54, 5.15, -3.35, 0.13)
    elif kind == "late":
        box, xr, xt = (0.97, 5.92, -1.85, 1.99), (32, 156), [(48, "Day 2"), (144, "Day 6")]
        background = panel(6.48, 5.15, 3.34, 0.13)
    else:
        box, xr, xt = (0.97, 5.92, -1.85, 1.99), (0, 144), [(48, "Day 2"), (144, "Day 6")]
        background = panel(6.48, 5.15, 3.34, 0.13)
    plot = Plot(box=box, xr=xr, yr=(0, 100), xticks=xt,
                yticks=[0, 50, 100], size=28)
    plot.tick_labels.set_color(TEXT)
    plot_label = T("Savings %", 31).move_to(
        point(box[0] + 0.07, box[3] + 0.35), aligned_edge=LEFT)
    guides = VGroup(*[Line(plot.pt(xr[0], v), plot.pt(xr[1], v),
                           stroke_color=GREY, stroke_width=1.5, stroke_opacity=0.44)
                      for v in (50, 100)])
    world = VGroup(background, guides, plot, plot_label)
    if kind == "full":
        world.add(T("Wait time", 30).move_to(point(0, -3.47)))
    return plot, world


def interpolate(data, x):
    return np.interp(x, [v[0] for v in data], [v[1] for v in data])


def measured_segment(plot, data, width=7):
    def savings(x):
        return interpolate(data, x)

    return plot.curve(savings, x0=data[0][0], x1=data[-1][0], color=GOLD, width=width, n=2)


def strip(left, right, y, color, height=0.24, opacity=0.64):
    return Rectangle(width=right - left, height=height, stroke_width=0,
                     fill_color=color, fill_opacity=opacity).move_to(point((left + right) / 2, y))


def measured_column(plot, datum, width=0.44, opacity=0.52):
    """Project the data point from the wait-time axis as its value is read."""
    x, y = plot.pt(*datum)[:2]
    return strip(x - width / 2, x + width / 2, (plot.y0 + y) / 2,
                 GOLD, y - plot.y0, opacity)


def drop_range(plot, data, opacity=0.32):
    first, second = [plot.pt(*datum) for datum in data]
    return strip(first[0], second[0], (first[1] + second[1]) / 2,
                 GOLD, height=first[1] - second[1], opacity=opacity)


def savings_level(plot, datum):
    """A temporary horizontal guide back to the percentage scale."""
    return strip(plot.x0, plot.x1, plot.pt(*datum)[1], GOLD, height=0.29, opacity=0.75)



def sample_dot(plot, datum, radius=0.105):
    return Dot(plot.pt(*datum), radius=radius, color=GOLD)


def measurement(plot, datum, offset=UP * 0.57):
    dot = sample_dot(plot, datum)
    label = T(f"{datum[1]:.1f}%", 33, GOLD, weight=BOLD).move_to(dot.get_center() + offset)
    return dot, label


def early_graph():
    plot, frame = savings_plot("full")
    guide = measured_segment(plot, EARLY)
    first = measurement(plot, EARLY[0], UP * 0.54)
    second = measurement(plot, EARLY[1], UP * 1.05 + LEFT * 0.14)
    formula = M("58.2 − 44.2 = 14.0 pts", 34, GOLD).move_to(point(0.15, 2.09))
    return plot, frame, guide, first, second, formula


def comparison():
    early, early_world = savings_plot("early")
    late, late_world = savings_plot("late")
    early_points = VGroup(*[sample_dot(early, v) for v in EARLY])
    early_line = measured_segment(early, EARLY)
    duration = T("About 40 min", 29).move_to(point(-3.10, -2.78))
    early_drop = T("14 points", 35, GOLD, weight=BOLD).move_to(point(-3.10, COMPARISON_HEADING_Y))
    later_span = bracket(late.pt(48, 0)[0], late.pt(144, 0)[0], -2.62)
    days = T("4 days", 29).move_to(point(3.42, -3.17))
    return early, late, early_world, late_world, early_points, early_line, duration, early_drop, later_span, days


def predict_card():
    return question_card(QUESTION, left=-5.74, size=34, y=-3.28)


def blank_interval(late):
    """Mark the full time interval without suggesting either savings value."""
    x_start, x_end = late.pt(48, 0)[0], late.pt(144, 0)[0]
    band = strip(x_start, x_end, (late.y0 + late.y1) / 2, "#D5D7DC",
                 height=late.y1 - late.y0 - 0.12, opacity=0.32)
    guides = VGroup(*[
        DashedLine(late.pt(day, 0) + UP * 0.10, late.pt(day, 100) + DOWN * 0.15,
                   dash_length=0.15, color=GREY, stroke_width=2, stroke_opacity=0.48)
        for day in (48, 144)
    ])
    guides.set_z_index(1)
    return VGroup(band, guides)


def comparison_result():
    early, late, left, right, dots, guide, duration, drop, span, days = comparison()
    first = measurement(late, LATE[0], UP * 0.50 + RIGHT * 0.47)
    second = measurement(late, LATE[1], UP * 0.60 + LEFT * 0.42)
    late_line = measured_segment(late, LATE)
    result = M("27.8 − 25.4 = 2.4 pts", 30, GOLD).move_to(point(3.30, COMPARISON_HEADING_Y))
    return (early, late, left, right, dots, guide, duration, drop, span, days,
            first, second, late_line, result)


def six_day_plot():
    plot, frame = savings_plot("days")
    data = MEASUREMENTS[:6]
    path = VGroup(*[measured_segment(plot, (a, b)) for a, b in zip(data, data[1:])])
    dots = VGroup(*[sample_dot(plot, v, radius=0.067) for v in data])
    heading = T("Through day 6", 32).move_to(point(3.30, COMPARISON_HEADING_Y))
    axis_label = T("Wait time (days)", 28).move_to(point(3.32, -2.78))
    return plot, frame, path, dots, heading, axis_label


def replication_charts():
    """Unnumbered schematic profiles based on the lesson's observed shape and endpoint ordering."""
    e = Plot(box=(-5.55, -0.66, -2.10, 2.24), xr=(0, 1), yr=(0, 1))
    d = Plot(box=(0.96, 5.85, -2.10, 2.24), xr=(0, 1), yr=(0, 1))
    panels = TwoPanel("Ebbinghaus", "Dros, 2015", top=3.22, bottom=-2.48,
                      colors=(TEXT, TEXT), size=33)
    for frame in (panels.left_frame, panels.right_frame):
        frame.set_fill(FIELD, 1).set_stroke(GREY, 2, 0.55)
    back = VGroup(panels.left_frame, panels.right_frame)
    labels = VGroup(panels.left_head, panels.right_head)
    # Warping unnumbered time opens the early portion. Dros's qualitative offset
    # is drawn schematically because the lesson supplies no Dros measurements.
    x = np.log1p(np.array([t for t, _ in MEASUREMENTS])) / np.log1p(MEASUREMENTS[-1][0])
    y = np.array([v for _, v in MEASUREMENTS]) / 70

    def ebb(t):
        return np.interp(t, x, y)

    def dros(t):
        return ebb(t) - 0.09 * t**3

    e_curve = e.curve(ebb, x0=x[0], color=GOLD, width=7)
    d_curve = d.curve(dros, x0=x[0], color=GOLD, width=7)
    return back, e, d, labels, e_curve, d_curve, dros, x[0]


SESSION_WIDTH = 1.15
REVIEW_STARTS = (-4.95, -2.02, 0.91, 3.84)
PACKED_STARTS = tuple(REVIEW_STARTS[0] + SESSION_WIDTH * i for i in range(4))
WEEK_Y = -1.55


def session(left, y, duration=15, color=TEAL):
    width = SESSION_WIDTH * duration / 15
    return Rectangle(width=width, height=0.83, stroke_width=0, fill_color=color,
                     fill_opacity=0.9).move_to(point(left + width / 2, y))


def week_timeline(packed=False, label="Spaced practice"):
    field = panel(12.20, 5.35, 0, 0.08)
    y = -2.20
    timeline = bracket(-4.95, 4.99, y, GREY)
    week = T("One week", 30).move_to(point(0, -2.87))
    tag = scope_tag(size=28, color=TEXT)
    mass = session(REVIEW_STARTS[0], 0.98, duration=60, color=RED)
    mass_label = T("Massed: 60 min", 34, RED, weight=BOLD)
    mass_label.move_to(point(-4.95, 1.77), aligned_edge=LEFT)
    starts = PACKED_STARTS if packed else REVIEW_STARTS
    reviews = VGroup(*[session(x, WEEK_Y) for x in starts])
    distributed = T(label, 34, TEAL, weight=BOLD)
    distributed.move_to(point(-4.95, -0.73), aligned_edge=LEFT)
    return field, timeline, week, tag, mass, mass_label, reviews, distributed


def spread_sessions(reviews, packed=False):
    starts = PACKED_STARTS if packed else REVIEW_STARTS
    return AnimationGroup(*[block.animate.set_x(left + SESSION_WIDTH / 2)
                            for block, left in zip(reviews, starts)])


WEEK_END = REVIEW_STARTS[-1] + SESSION_WIDTH
FIRST_BREAK = (REVIEW_STARTS[0] + SESSION_WIDTH + REVIEW_STARTS[1]) / 2


def week_marker(x):
    elapsed = strip(REVIEW_STARTS[0], max(REVIEW_STARTS[0] + 0.01, x),
                    -2.20, WHITE, height=0.18, opacity=0.78)
    cursor = strip(x - 0.12, x + 0.12, -1.66, WHITE, height=1.08, opacity=0.95)
    return VGroup(elapsed, cursor, Dot(point(x, -2.20), radius=0.14, color=WHITE))


# Both estimates use a test seven days after the fixed last review.
DAY_WIDTH = 0.89
LAST_REVIEW = -1.30
TEST_X = LAST_REVIEW + 7 * DAY_WIDTH
UPPER_Y = 0.91
LOWER_Y = -1.35


def gap_block(x, y):
    return RoundedRectangle(width=0.72, height=1.05, corner_radius=0.13, stroke_width=0,
                            fill_color=TEAL, fill_opacity=0.92).move_to(point(x, y))


def gap_calendar():
    field = panel(12.20, 5.40, 0, 0.06)
    title = T("Estimated best gaps", 37, weight=BOLD).move_to(point(0, 3.26))
    tag = scope_tag(size=28, color=TEXT)
    test_line = Line(point(TEST_X, -1.85), point(TEST_X, 1.85), color=WHITE,
                     stroke_width=3, stroke_opacity=0.7)
    test_label = T("Test in 1 week", 30).move_to(point(TEST_X - 0.55, 2.20))
    review_label = T("Last review", 30, TEAL).move_to(point(LAST_REVIEW, 2.20))
    test_span = strip(LAST_REVIEW + 0.39, TEST_X - 0.12, 1.65, TEXT,
                      height=0.22, opacity=0.76)
    return field, title, tag, test_line, test_label, review_label, test_span


def gap_lane(days, y, heading):
    left = LAST_REVIEW - DAY_WIDTH * days
    line = Line(point(-5, y), point(-0.25, y), color=GREY, stroke_width=3)
    first = gap_block(left, y)
    last = gap_block(LAST_REVIEW, y)
    test_point = Dot(point(TEST_X, y), radius=0.09, color=WHITE)
    number = T(f"≈{days:g} days", 31, TEAL, weight=BOLD)
    number.move_to(point((left + LAST_REVIEW) / 2, y - 1.02))
    label = T(heading, 30).move_to(point(0.12, y), aligned_edge=LEFT)
    span = strip(left, LAST_REVIEW, y - 0.70, TEAL, height=0.19, opacity=0.9)
    return line, first, last, test_point, number, label, span


def gap_world():
    return (gap_calendar(), gap_lane(1.6, UPPER_Y, "Multiple choice"),
            gap_lane(3, LOWER_Y, "Answers from memory"))


def gap_limit():
    note = boxed_label("No direct repeat cited", TEXT, 32, fill_opacity=0.21, pad=0.24)
    return note.move_to(point(-0.75, -3.22))




def opening_picture(at_end=False):
    """The same study card and dates open the film and return at the close."""
    card, marks, order = terms_card(faded=at_end)
    rail, marker, dates, tag = story_timeline(at_end=at_end)
    return card, marks, order, rail, marker, dates, tag


class S00Hook(SpokenScene):
    def construct(self):
        card, marks, order, rail, marker, dates, tag = opening_picture()
        self.add(card, rail, marker, dates, tag)
        self.at("why do fresh memories")
        self.play(marker.animate.move_to(rail.get_end()), dim_terms(marks, order),
                  run_time=2.36, rate_func=linear)
        self.at("on thursday night")
        self.play(marker.animate.move_to(rail.get_start()),
                  LaggedStart(*[marks[i].animate.set_fill(GOLD) for i in order], lag_ratio=0.08),
                  run_time=1.45)
        self.at("highlighted science terms")
        self.play(marks.animate.set_fill(opacity=1), run_time=1.2)
        self.at("by the next friday's test")
        self.play(marker.animate.move_to(rail.get_end()), run_time=1.86, rate_func=linear)
        self.at("half feel like strangers")
        self.play(dim_terms(marks, order), run_time=1.27)
        self.finish()


class S01Title(TitleCard):
    LESSON = LESSON_TITLE
    TITLE = FILM_TITLE

    def construct(self):
        _, _, _, rail, marker, dates, tag = opening_picture(at_end=True)
        plaque = panel(12.7, 2.06, 0, 0.44, PAPER, GOLD)
        title = T(self.TITLE.replace(" Often", "\nOften"),
                  53, WHITE, font=TITLE_FONT, line_spacing=0.8).move_to(plaque)
        self.add(plaque, title, rail, marker, dates, tag)
        self.wait(2)


def learning_card():
    card, _, _ = terms_card("syllables")
    return card.shift(LEFT * 0.50)


class S02EbbinghausSetup(SpokenScene):
    def construct(self):
        card, _, _, rail, marker, dates, tag = opening_picture(at_end=True)
        syllables, _, _ = terms_card("syllables")
        learning = story_timeline(learning=True)[2]
        name = T("Hermann Ebbinghaus · 1885", 33, weight=BOLD).move_to(point(0, 3.35))
        self.add(card, rail, marker, dates, tag)
        self.at("how could you measure")
        self.play(marker.animate.move_to(rail.get_start()), FadeOut(dates),
                  run_time=2.24, rate_func=linear)
        self.at("in 1885")
        self.play(FadeIn(name), run_time=0.75)
        self.at("published his memory")
        self.play(Transform(card[0], syllables[0]), FadeOut(card[1]),
                  LaggedStart(*[Transform(a, b) for a, b in zip(card[2], syllables[2])],
                              lag_ratio=0.09),
                  run_time=2.30)
        self.at("he learned made up")
        self.play(FadeIn(syllables[1]), run_time=0.65)
        self.at("sounds like parts")
        self.play(LaggedStart(*[mark.animate.set_fill(opacity=1) for mark in card[2]],
                              lag_ratio=0.12), run_time=1.15)
        bubble = boxed_label("Familiar\nmeaning", TEXT, 29, box=(2.25, 1.25), fill_opacity=0.10)
        bubble.move_to(point(5.20, 0.60))
        slash = Line(point(4.39, 0.22), point(6.01, 0.98), color=RED, stroke_width=7)
        # The single deliberate strike-through signifies that meaning cannot provide a cue.
        slash.layout_ok = "covered"
        self.at("so familiar meanings")
        self.play(FadeOut(name), FadeIn(bubble), run_time=0.48)
        self.at("could not help")
        self.play(Create(slash), run_time=0.68)
        self.at("him guess", lead=-0.16)
        self.play(FadeOut(bubble), FadeOut(slash), FadeIn(learning),
                  VGroup(card[0], card[2], syllables[1]).animate.shift(LEFT * 0.50),
                  run_time=0.68)
        self.play(card[2].animate.set_fill(opacity=0.84), run_time=0.23)
        self.finish()


def savings_example():
    return caption("½ ÷ 1 = 50% savings", size=36, color=GOLD, y=-2.48).set_x(0)


def worked_effort(aligned=False):
    first, relearn, saved, names = effort_bars(aligned=aligned)
    schematic = scope_tag(size=28, color=TEXT)
    return VGroup(first, relearn, saved, names, savings_example(), schematic)


def effort_brackets():
    return VGroup(bracket(-4.85, 0, -1.76, BLUE),
                  bracket(-4.85, 4.85, 2.03, BLUE),
                  bracket(0, 4.85, 2.53, GOLD))


class S03SavingsMethod(SpokenScene):
    def construct(self):
        card = learning_card()
        rail, marker, learning, tag = story_timeline(learning=True)
        center = point(-5.46, 0.32)
        clock = Circle(radius=0.69, color=BLUE, stroke_width=3).move_to(center)
        hand = Line(center, center + UP * 0.53, color=BLUE, stroke_width=5)
        self.add(card, rail, marker, learning, tag)
        self.at("he weighted")
        self.play(FadeIn(clock), FadeIn(hand), run_time=0.44)
        elapsed = strip(rail.get_start()[0], rail.get_end()[0], rail.get_y(),
                        BLUE, height=0.19, opacity=0.78)
        self.play(GrowFromEdge(elapsed, LEFT), marker.animate.move_to(rail.get_end()),
                  Rotate(hand, angle=-1.5 * PI, about_point=center),
                  run_time=2.82, rate_func=linear)
        self.bring_to_front(marker)
        gap = bracket(-4.85, 3.48, -2.25, BLUE)
        interval = T("Retention interval", 34, BLUE).move_to(point(0, 3.34))
        self.at("that weight is")
        self.play(Create(gap), run_time=0.66)
        self.at("retention interval")
        self.play(FadeIn(interval), run_time=0.5)

        first, relearn, _, names = effort_bars(1, saved=False)
        self.at("savings measures", lead=0.58)
        self.play(FadeOut(VGroup(card[1], card[2], rail, marker, learning, gap,
                                 interval, clock, hand, elapsed)), run_time=0.46)
        self.play(ReplacementTransform(card[0], first), run_time=0.85)
        self.play(GrowFromEdge(relearn, LEFT), run_time=0.78)
        self.play(FadeIn(names), run_time=0.53)

        # Anchor the formula parts so the arithmetic builds without the first term shifting.
        subtract = M("first − relearning", 34).move_to(point(-1.44, 2.68))
        saved_term = M("= saved", 34, GOLD).next_to(subtract, RIGHT, buff=0.28)
        self.at("subtract relearning effort")
        self.play(Write(subtract), relearn.animate.set_fill(opacity=0.58), run_time=1.18)
        self.at("from first effort")
        self.play(Write(saved_term), relearn.animate.set_fill(opacity=0.89), run_time=0.88)

        division = M("saved ÷ first", 34).move_to(point(-2.84, 2.68))
        multiplier = M("× 100", 34).next_to(division, RIGHT, buff=0.33)
        percent = M("= savings %", 34, GOLD).next_to(multiplier, RIGHT, buff=0.28)
        self.at("divide saved effort")
        self.play(swap(VGroup(subtract, saved_term), division, run_time=1.27))
        self.at("then multiply by")
        self.play(Write(multiplier), run_time=1.10)
        self.play(FadeIn(percent), run_time=0.5)

        _, half, saved, _, example, _ = worked_effort()
        self.at("half the tries saved")
        self.play(Transform(relearn, half), GrowFromEdge(saved, RIGHT), run_time=1.34)
        example_input = T("½ ÷ 1", 36, GOLD).move_to(point(-1.46, -2.48))
        self.at("divided by one whole")
        self.play(FadeOut(VGroup(division, multiplier, percent)),
                  FadeIn(example_input), run_time=0.7)
        self.at("gives 50")
        self.play(swap(example_input, example, run_time=0.75))
        self.finish()


class S03SavingsVisual(NarratedScene):
    def construct(self):
        picture = worked_effort()
        aligned = worked_effort(aligned=True)
        short, full, part = effort_brackets()
        self.add(picture)
        self.play(Transform(picture[1], aligned[1]), run_time=2.1)
        self.play(Create(short), run_time=1.1)
        self.play(Create(full), run_time=1.5)
        self.play(Create(part), run_time=1.5)
        self.play(Indicate(picture[4], color=YELLOW, scale_factor=1.04), run_time=1.55)
        self.finish()


class S04SteepEarlyDrop(SpokenScene):
    def construct(self):
        previous = worked_effort(aligned=True)
        brackets = effort_brackets()
        self.add(previous, brackets)
        plot, frame, guide, first, second, result = early_graph()
        bar = previous[2]
        self.at("graph savings by wait time")
        self.play(FadeOut(VGroup(brackets, *[m for m in previous if m is not bar])),
                  run_time=0.65)
        self.play(ReplacementTransform(bar, frame[0]), Create(plot.axes), run_time=1.22)
        self.play(Create(frame[1]), Create(plot.ticks), run_time=0.98)
        self.play(FadeIn(VGroup(plot.tick_labels, frame[3], frame[4])), run_time=0.68)
        self.add(frame)

        rule = boxed_label("earlier − later = drop", TEXT, 34, pad=0.21, fill_opacity=0.18)
        rule.move_to(result)
        self.at("subtract later savings")
        self.play(GrowFromCenter(rule.box), run_time=0.65)
        self.play(Write(rule.label), run_time=1.35)

        first_column, second_column = [measured_column(plot, datum) for datum in EARLY]
        self.at("at 20 minutes")
        self.play(GrowFromEdge(first_column, DOWN), run_time=1.4)
        self.at("58 .2")
        self.play(GrowFromCenter(first[0]), FadeIn(first[1]), run_time=0.72)
        self.at("at 1 hour")
        self.play(GrowFromEdge(second_column, DOWN), run_time=1.0)
        self.at("44 .2")
        self.play(GrowFromCenter(second[0]), FadeIn(second[1]), run_time=0.62)
        self.play(Create(guide), run_time=1.13)

        subtraction = M("58.2 − 44.2", 34).move_to(point(-1.42, 2.09))
        self.at("58 .2 minus")
        self.play(FadeOut(first_column), FadeOut(second_column),
                  swap(rule, subtraction, run_time=1.12))
        self.at("gives 14 percentage points")
        drop = drop_range(plot, EARLY).set_z_index(1)
        for mark in (guide, first[0], second[0]):
            mark.set_z_index(2)
        self.play(swap(subtraction, result, run_time=1.17), GrowFromEdge(drop, UP),
                  run_time=1.46)
        self.finish()


def early_result():
    plot, chart, guide, first, second, result = early_graph()
    drop = drop_range(plot, EARLY).set_z_index(1)
    for mark in (guide, first[0], second[0]):
        mark.set_z_index(2)
    return plot, chart, guide, first, second, result, drop


class S05PredictCurve(SpokenScene):
    def construct(self):
        old_plot, old, old_line, p1, p2, result, drop_range = early_result()
        early, late, left, right, dots, guide, duration, drop, span, days = comparison()
        self.add(old, drop_range, old_line, *p1, *p2, result)
        self.at("that is 14 points")
        self.play(FadeOut(VGroup(p1[1], p2[1], result, drop_range,
                                 old_plot.tick_labels, old[3], old[4])), run_time=0.34)
        self.play(ReplacementTransform(old[0], left[0]), ReplacementTransform(old[1], left[1]),
                  ReplacementTransform(old_plot.axes, early.axes), ReplacementTransform(old_plot.ticks, early.ticks),
                  ReplacementTransform(old_line, guide),
                  ReplacementTransform(p1[0], dots[0]), ReplacementTransform(p2[0], dots[1]),
                  FadeIn(drop), run_time=0.82)
        self.at("in about 40 minutes")
        self.play(FadeIn(VGroup(early.tick_labels, left[3], duration)), run_time=0.70)

        self.at("now compare the savings")
        self.play(FadeIn(right[0]), Create(late.axes), run_time=0.98)
        self.play(Create(right[1]), Create(late.ticks), run_time=0.86)
        self.play(FadeIn(VGroup(late.tick_labels, right[3])), run_time=0.65)
        band, guides = blank_interval(late)
        self.play(Create(guides, lag_ratio=0), run_time=0.8)
        self.at("6 minus 2 gives")
        expression = M("6 − 2", 29).move_to(point(2.64, -3.17))
        equality = M("= 4 days", 29).next_to(expression, RIGHT, buff=0.19)
        self.play(Create(span), Write(expression), run_time=0.90)
        self.at("4 days", lead=0.2)
        self.play(Write(equality), run_time=0.75)
        self.play(swap(VGroup(expression, equality), days, run_time=0.75))
        self.at("will the drop be")
        band.set_fill(opacity=0.18)
        initial_band = band.copy()
        initial_band.stretch_to_fit_width(0.01).align_to(band, LEFT)
        self.add(initial_band)
        self.play(FadeIn(predict_card(), run_time=0.68),
                  ReplacementTransform(initial_band, band, run_time=3.55, rate_func=linear),
                  Indicate(span, color=GOLD, scale_factor=1.01, run_time=1.05))
        self.play(band.animate.set_fill(opacity=0.32), run_time=0.39, rate_func=linear)
        self.finish()


class S06PredictPause(PredictPause):
    QUESTION = QUESTION
    SECONDS = 4.5

    def backdrop(self):
        _, late, *picture = comparison()
        return VGroup(*picture, blank_interval(late))

    def construct(self):
        self.add(self.backdrop(), predict_card())
        self.wait(self.SECONDS)


class S07Reveal(SpokenScene):
    def construct(self):
        (early, late, left, right, dots, guide, duration, drop, span, days,
         first, second, late_line, result) = comparison_result()
        question = predict_card()
        focus = blank_interval(late)
        self.add(left, right, dots, guide, duration, drop, span, days, focus, question)
        answer = T("Smaller", 35, GOLD, weight=BOLD).move_to(result)
        self.at("smaller")
        self.play(FadeOut(question, run_time=0.38),
                  FadeOut(focus, run_time=0.32, rate_func=linear),
                  FadeIn(answer, run_time=0.69))
        first_column, second_column = [
            measured_column(late, datum, width=0.84, opacity=0.77) for datum in LATE
        ]
        self.at("day two savings")
        self.play(GrowFromEdge(first_column, DOWN), run_time=1.25)
        first_level, second_level = [savings_level(late, datum) for datum in LATE]
        self.at("27 .8 percent")
        self.play(GrowFromEdge(first_level, RIGHT), GrowFromCenter(first[0]),
                  FadeIn(first[1]), run_time=0.88)
        self.at("day six savings")
        self.play(FadeOut(first_level), GrowFromEdge(second_column, DOWN), run_time=1.20)
        self.at("25 .4 percent")
        self.play(GrowFromEdge(second_level, RIGHT), GrowFromCenter(second[0]),
                  FadeIn(second[1]), run_time=0.80)
        self.play(FadeOut(second_level), run_time=0.40)
        self.play(Create(late_line), run_time=0.80)
        self.bring_to_front(first[0], second[0])

        expression = M("27.8 − 25.4", 30).move_to(point(2.18, COMPARISON_HEADING_Y))
        self.at("27 .8 minus")
        self.play(swap(answer, expression, run_time=1.34),
                  FadeOut(first_column), FadeOut(second_column))
        self.at("gives just 2")
        early_span, late_span = drop_range(early, EARLY, 0.66), drop_range(late, LATE, 0.66)
        early_trace = measured_segment(early, EARLY, width=11).set_z_index(2)
        late_trace = measured_segment(late, LATE, width=11).set_z_index(2)
        self.play(swap(expression, result, run_time=1.05), GrowFromEdge(early_span, UP),
                  Create(early_trace), run_time=1.05)
        self.play(GrowFromEdge(late_span, UP), Create(late_trace), run_time=1.05)
        self.play(FadeOut(VGroup(early_span, late_span, early_trace, late_trace)), run_time=0.48)
        self.finish()


def six_day_marker(plot, datum):
    return sample_dot(plot, datum, radius=0.13).set_stroke(TEXT, 3)


class S07CurveVisual(NarratedScene):
    def construct(self):
        (_, _, left, right, early_dots, early_line, duration, drop, span, days,
         first, second, late_line, result) = comparison_result()
        plot, frame, path, dots, heading, axis_label = six_day_plot()
        self.add(left, early_dots, early_line, duration, drop,
                 right, span, days, *first, *second, late_line, result)
        self.play(FadeOut(VGroup(span, days, *first, *second, late_line, result,
                                 right[2].tick_labels)), run_time=0.62)
        self.play(ReplacementTransform(right[0], frame[0]),
                  ReplacementTransform(right[1], frame[1]),
                  ReplacementTransform(right[2].axes, plot.axes),
                  ReplacementTransform(right[2].ticks, plot.ticks),
                  FadeIn(heading), FadeIn(axis_label), run_time=0.88)
        self.add(plot.tick_labels)
        data = MEASUREMENTS[:6]
        marker = six_day_marker(plot, data[0])
        elapsed = always_redraw(lambda: strip(
            plot.x0, max(plot.x0 + 0.01, marker.get_x()), plot.y0 + 0.22,
            GOLD, height=0.36, opacity=0.92))
        self.add(elapsed, dots[0], marker)
        for datum, segment, dot, seconds in zip(data[1:], path, dots[1:], (0.57, 0.83, 0.96, 1.18, 2.00)):
            self.play(Create(segment), marker.animate.move_to(plot.pt(*datum)),
                      run_time=seconds, rate_func=linear)
            self.add(dot)
            self.bring_to_front(marker)
        elapsed.clear_updaters()
        self.play(FadeOut(elapsed), run_time=0.48)
        self.finish()


class S08ReplicationAndLimits(SpokenScene):
    def construct(self):
        _, _, left, _, early_dots, early_line, duration, drop, _, _ = comparison()
        plot, frame, path, dots, heading, axis_label = six_day_plot()
        marker = six_day_marker(plot, MEASUREMENTS[5])
        back, ebb_axes, dros_axes, labels, ebb_curve, dros_curve, dros, first = replication_charts()
        tag = scope_tag(size=28, color=TEXT)
        self.add(left, early_dots, early_line, duration, drop,
                 frame, path, dots, heading, axis_label, marker)
        self.at("in 2015")
        self.play(FadeOut(VGroup(left[2].tick_labels, left[3], duration, drop, early_dots,
                                 plot.tick_labels, frame[3], dots, heading, axis_label, marker)),
                  run_time=0.55)
        self.play(ReplacementTransform(left[0], back[0]), ReplacementTransform(frame[0], back[1]),
                  ReplacementTransform(left[2].axes, ebb_axes.axes),
                  ReplacementTransform(plot.axes, dros_axes.axes),
                  FadeOut(VGroup(left[1], frame[1], left[2].ticks, plot.ticks, path)),
                  ReplacementTransform(early_line, ebb_curve), run_time=1.35)
        self.at("repeated the method")
        self.play(FadeIn(labels), FadeIn(tag), run_time=0.82)

        hours = T("About 70 hours", 35, BLUE, weight=BOLD).move_to(point(3.44, 0.97))
        work = strip(1.83, 5.07, 0.25, BLUE, height=0.39, opacity=0.86)
        self.at("spent about 70 hours")
        self.play(GrowFromEdge(work, LEFT), run_time=1.02)
        self.play(FadeIn(hours), run_time=0.55)
        self.play(work.animate.set_fill(opacity=0.99), run_time=0.92)
        self.at("his curve fell fast")
        self.play(FadeOut(hours), FadeOut(work), run_time=0.48)
        tracer = ValueTracker(first)
        live = dros_axes.live_curve(dros, tracer, x0=first, color=GOLD, width=7)
        dot = dros_axes.dot(tracer.get_value, lambda: dros(tracer.get_value()), color=GOLD,
                            ring=TEXT, radius=0.14)
        self.add(live, dot)
        self.play(tracer.animate.set_value(1), run_time=2.65, rate_func=linear)
        self.remove(live, dot)
        self.add(dros_curve)

        day_labels = VGroup(T("Day 31", 30).move_to(point(-0.98, -2.88)),
                            T("Day 31", 30).move_to(point(5.50, -2.88)))
        end = VGroup(Dot(ebb_curve.get_end(), radius=0.125, color=GOLD),
                     Dot(dros_curve.get_end(), radius=0.125, color=GOLD))
        self.at("day 31 savings")
        self.play(FadeIn(day_labels), GrowFromCenter(end[0]), run_time=0.68)
        self.at("trailed ebbing houses")
        self.play(GrowFromCenter(end[1]), run_time=0.65)
        self.play(Indicate(end[1], color=YELLOW, scale_factor=1.3), run_time=0.85)

        adults = T("One adult per curve", 34).move_to(point(0, 3.32))
        card, _, _ = terms_card("syllables")
        self.at("each curve tracked")
        self.play(FadeOut(VGroup(ebb_axes, dros_axes, labels, ebb_curve, dros_curve, day_labels, end, tag)),
                  run_time=0.46)
        self.play(ReplacementTransform(back, card[0]), run_time=0.59)
        self.play(FadeIn(adults), run_time=0.42)
        self.at("learning made up syllables")
        self.play(LaggedStart(*[FadeIn(row) for row in card[2]], lag_ratio=0.09), run_time=1.13)
        self.play(FadeIn(card[1]), run_time=0.44)

        concepts, _, _ = terms_card()
        self.at("school concepts have meaning")
        self.play(FadeOut(adults), FadeOut(card[1]), run_time=0.45)
        self.play(Transform(card[0], concepts[0]), Transform(card[2], concepts[2]), run_time=1.39)
        self.play(FadeIn(concepts[1]), run_time=0.62)
        self.finish()


def equal_minutes():
    return M("4 × 15 = 60 min", 34, TEAL).move_to(point(2.75, 0.18))


class S09MassedVsDistributed(SpokenScene):
    def construct(self):
        card, _, _ = terms_card()
        field, timeline, week, tag, mass, mass_label, reviews, distributed = week_timeline(
            packed=True, label="Distributed: 4 × 15 min")
        spaced = week_timeline()[-1]
        self.add(card)
        self.at("can study timing help")
        self.play(FadeOut(VGroup(card[1], card[2])), run_time=0.42)
        self.play(ReplacementTransform(card[0], field), Create(timeline), run_time=1.04)
        self.play(FadeIn(week), FadeIn(tag), run_time=0.86)

        self.at("cramming 60 minutes")
        self.play(FadeIn(mass, shift=RIGHT * 0.95), run_time=1.25)
        self.at("masked practice")
        self.play(FadeIn(mass_label), run_time=0.76)
        full = session(REVIEW_STARTS[0], WEEK_Y, duration=60, color=BLUE)
        self.at("distributed practice spreads")
        self.play(GrowFromEdge(full, LEFT), run_time=1.38)
        self.at("the same study time")
        self.play(ReplacementTransform(full, reviews), run_time=0.74)
        self.at("across shorter sessions")
        self.play(spread_sessions(reviews), run_time=1.50)
        self.play(FadeIn(distributed), run_time=0.68)
        self.at("spaced practice")
        self.play(swap(distributed, spaced, run_time=0.66))
        self.play(Indicate(reviews, color="#79D7DA", scale_factor=1.012), run_time=0.91)

        result = equal_minutes()
        pieces = M("4 × 15", 34, TEAL).move_to(point(1.52, 0.18))
        self.at("4 times 15")
        self.play(Write(pieces), run_time=0.77)
        self.at("makes 60")
        self.play(swap(pieces, result, run_time=0.83))
        self.finish()


class S09SpacingEvidence(SpokenScene):
    def construct(self):
        field, timeline, week, tag, mass, mass_label, reviews, spaced = week_timeline()
        picture = VGroup(field, timeline, week, tag, mass, mass_label, reviews, spaced)
        total = equal_minutes()
        self.add(picture, total)
        self.at("a review of 317")
        self.play(spread_sessions(reviews, packed=True), FadeOut(total), run_time=1.06)
        count = T("317 experiments", 35, weight=BOLD).move_to(point(3.35, 1.18))
        words = T("Memory for verbal material", 29).move_to(point(3.32, 0.42))
        self.at("317 experiments", lead=-0.1)
        self.play(FadeIn(count), run_time=0.80)
        self.at("examined memory for")
        self.play(spread_sessions(reviews), run_time=1.10)
        self.play(FadeIn(words), run_time=0.73)
        result = T("Spacing helped on later tests", 35, TEAL, weight=BOLD)
        result.move_to(point(0, 3.28))
        self.at("on later tests")
        self.play(FadeOut(count), FadeOut(words), run_time=0.65)
        self.at("spacing beat cramming")
        self.play(FadeIn(result), Indicate(reviews, color="#93EAEB", scale_factor=1.026), run_time=1.68)

        _, graph, guide, first, second, _ = early_graph()
        self.at("new memories of what")
        self.play(FadeOut(result), FadeOut(picture), FadeIn(graph), run_time=0.62)
        self.add(first[0])
        self.play(Create(guide), GrowFromCenter(second[0]), run_time=1.87)
        self.at("and spaced practice")
        self.play(FadeOut(VGroup(graph, guide, first[0], second[0])),
                  FadeIn(VGroup(field, timeline, week, tag, mass, mass_label)), run_time=0.61)
        self.play(LaggedStart(*[GrowFromEdge(block, LEFT) for block in reviews],
                              lag_ratio=0.43), run_time=2.26)
        self.play(FadeIn(spaced), run_time=0.57)
        self.finish()


class S09ScheduleVisual(NarratedScene):
    def construct(self):
        picture = week_timeline()
        reviews = picture[-2]
        self.add(*picture)
        self.play(spread_sessions(reviews, packed=True), run_time=1.65)
        self.play(spread_sessions(reviews), run_time=1.85)
        time = ValueTracker(REVIEW_STARTS[0])
        marker = always_redraw(lambda: week_marker(time.get_value()))
        self.add(marker)
        self.play(time.animate.set_value(WEEK_END), run_time=2.77, rate_func=linear)
        self.play(time.animate.set_value(FIRST_BREAK), run_time=1.39, rate_func=linear)
        self.finish()


class S10GapEstimates(SpokenScene):
    def construct(self):
        prior = VGroup(*week_timeline(), week_marker(FIRST_BREAK))
        base, upper, lower = gap_world()
        field, title, tag, test_line, test_label, review_label, test_span = base
        rail, first, last, test_dot, value, mode, span = upper
        rail2, first2, last2, test_dot2, value2, mode2, span2 = lower
        moving_first = gap_block(LAST_REVIEW - DAY_WIDTH * 2.55, UPPER_Y)
        self.add(prior)
        self.at("how wide should the break")
        self.play(FadeOut(VGroup(*prior[1:])), ReplacementTransform(prior[0], field), run_time=0.86)
        self.play(Create(rail), run_time=0.66)
        self.play(FadeIn(moving_first), FadeIn(last), FadeIn(tag), run_time=0.65)
        adults = T("1,354 adults online", 37, weight=BOLD).move_to(title)
        online = T("Online study", 37, weight=BOLD).move_to(title)
        self.at("an online study tested")
        self.play(FadeIn(online), run_time=1.05)
        self.at("1 ,354 adults")
        self.play(swap(online, adults, run_time=1.18))

        self.at("for a test a week")
        self.play(GrowFromEdge(test_span, LEFT), run_time=0.94)
        self.play(Create(test_line), GrowFromCenter(test_dot), run_time=0.65)
        self.play(FadeIn(test_label), FadeIn(review_label), run_time=0.65)
        self.at("the estimated best")
        self.play(swap(adults, title, run_time=0.68))
        self.at("multiple choice gap")
        self.play(FadeIn(mode), run_time=0.59)
        self.play(ReplacementTransform(moving_first, first), run_time=0.94)
        self.at("1 .6 days")
        self.play(GrowFromEdge(span, RIGHT), run_time=0.63)
        self.play(FadeIn(value), run_time=0.6)
        self.at("for answers from memory")
        moving_first2 = gap_block(first.get_x(), LOWER_Y)
        self.play(Create(rail2), FadeIn(last2), FadeIn(test_dot2), FadeIn(moving_first2),
                  run_time=0.45)
        self.play(FadeIn(mode2), run_time=0.4)
        self.play(ReplacementTransform(moving_first2, first2), run_time=0.67)
        self.at("about three days")
        self.play(GrowFromEdge(span2, RIGHT), run_time=0.61)
        self.play(FadeIn(value2), run_time=0.61)
        self.at("report no direct repeat")
        self.play(FadeIn(gap_limit(), shift=UP * 0.12), run_time=0.78)
        self.at("at those gaps")
        self.play(Indicate(VGroup(span, span2), color="#8DDDE0", scale_factor=1.008), run_time=1.09)
        self.finish()


class S10GapVisual(NarratedScene):
    def construct(self):
        base, upper, lower = gap_world()
        limit = gap_limit()
        self.add(*base, *upper, *lower, limit)
        self.play(FadeOut(limit), run_time=0.43)
        for rail, first, last, test_dot, value, mode, span in (upper, lower):
            position = first.get_center()
            self.play(FadeOut(span), FadeOut(value), run_time=0.32)
            self.play(first.animate.set_x(LAST_REVIEW - 0.72), run_time=0.72)
            self.play(first.animate.move_to(position), run_time=1.39)
            self.play(GrowFromEdge(span, RIGHT), FadeIn(value), run_time=0.94)
        self.finish()


class S11ReturnAndHandoff(SpokenScene):
    def construct(self):
        card, marks, order, rail, marker, dates, tag = opening_picture()
        self.add(card, rail, marker, dates, tag)
        self.at("back to those science terms")
        self.play(LaggedStart(*[mark.animate.set_fill(opacity=1) for mark in marks], lag_ratio=0.06),
                  run_time=1.67)
        self.at("familiar words can fade")
        self.play(marker.animate.move_to(rail.get_end()), dim_terms(marks, order),
                  run_time=1.89, rate_func=linear)

        field, timeline, week, _, mass, _, reviews, spaced = week_timeline(packed=True)
        self.at("spread your reviews", lead=0.42)
        self.play(FadeOut(VGroup(card[1], card[2], rail, marker, dates)), run_time=0.32)
        self.play(ReplacementTransform(card[0], field),
                  FadeIn(timeline), FadeIn(week), FadeIn(mass), run_time=0.47)
        self.play(ReplacementTransform(mass, reviews), run_time=0.38)
        self.at("across days to give")
        self.play(spread_sessions(reviews), run_time=2.12)
        self.play(FadeIn(spaced), run_time=0.55)

        focus = panel(5.60, 3.68, 0, 0.24, TEAL)
        self.at("next what should you do")
        reviews[0].set_z_index(2)
        focus.set_z_index(2)
        spaced.set_z_index(3)
        self.play(FadeOut(VGroup(field, timeline, week, tag, *reviews[1:])),
                  FadeOut(spaced, rate_func=squish_rate_func(smooth, 0, 0.18)),
                  ReplacementTransform(reviews[0], focus), run_time=1.16)
        self.at("during each review")
        question = T("?", 75, BG, weight=BOLD).move_to(focus).set_z_index(3)
        self.play(FadeIn(question), run_time=0.64)
        self.finish()


class S12End(EndCard):
    LINE = "Spaced reviews generally help you remember what you study longer than cramming."
