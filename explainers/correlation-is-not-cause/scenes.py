"""One Data Board for the observation, the possible causes, and the survey.

GOLD: positive correlation. TEAL: negative correlation. SLATE: no correlation.
RED: third variable. PURPLE: reverse direction. BLUE: fair experiment.
The lesson describes qualitative patterns, so the normalized example points are
schematic. The trend arrows and prediction ranges are fitted to those points.
"""

from bp_parts import *
from bp_style import EndCard

PURPLE = "#A888E0"
SLATE = GREY
PANEL = "#171f2b"
PLOT_FIELD = "#27374b"
TILE = "#202b3c"
EDGE = "#4a5c76"
MUTED = "#a9b8ca"
LEFT_X = -4.14
TILE_Y = (0.58, -1.92)
PLOT_BOX = (-0.89, 6.17, -2.23, 1.92)
HOOK = "Does ice cream cause swimming?"
PREDICT = "Could cause point backward?"
PHONE_LEVELS = (0.79, 0.28)

ICE = (("cone", "ice cream\nsales"), ("wave", "pool\ncrowds"))
COATS = (("thermometer", "outdoor\ntemperature"), ("coat", "winter coat\nsales"))
STREET = (("house", "street\nnumbers"), ("quiz", "quiz\nscores"))
FACTORS = (("factor", "Factor A"), ("factor", "Factor B"))
LIGHT = (("switch", "switch"), ("bulb", "light"))
SHOES = (("shoe", "shoe size"), ("book", "reading\nspeed"))
PHONE = (("phone", "late-night\nphone"), ("moon", "sleep\nhours"))
TOWN = (("bench", "park\nbenches"), ("headphones", "audiobook\ncheckouts"))

AXES = {
    ICE: ("ice cream sales", "pool crowds"),
    COATS: ("outdoor temperature", "winter coat sales"),
    STREET: ("street numbers", "quiz scores"),
    FACTORS: ("Factor A", "Factor B"),
    SHOES: ("shoe size", "reading speed"),
    PHONE: ("late-night phone time", "sleep hours"),
    TOWN: ("park benches", "audiobook checkouts"),
}

# Each pattern uses the same x coordinates, so changing a relationship shows
# the change in y without shifting the axes or shuffling the observations.
RNG = np.random.default_rng(621)
X = np.linspace(0.07, 0.93, 28)
RESIDUALS = RNG.uniform(-0.135, 0.135, len(X))
UP_Y = 0.13 + 0.74 * X + RESIDUALS
DOWN_Y = 1 - UP_Y
FLAT_Y = np.concatenate([RNG.permutation([0.13, 0.25, 0.37, 0.50, 0.63, 0.75, 0.87])
                         for _ in range(4)]) + RNG.uniform(-0.04, 0.04, len(X))
PATTERNS = {"up": (UP_Y, GOLD), "down": (DOWN_Y, TEAL), "none": (FLAT_Y, SLATE)}
FITS = {key: np.polyfit(X, y, 1) for key, (y, _) in PATTERNS.items()}


def prediction_pair(pattern, x):
    slope, intercept = FITS[pattern]
    return x, slope * x + intercept


def pt(x, y):
    return np.array([x, y, 0.])


def path(points, color=TEXT, width=4):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        [pt(x, y) for x, y in points]
    )


def filled_poly(points, color, fill=0.32):
    return Polygon(*(pt(x, y) for x, y in points), color=color, stroke_width=3,
                   fill_color=color, fill_opacity=fill)


def card(width, height, center, fill=PANEL, stroke=EDGE, stroke_width=2):
    return RoundedRectangle(width=width, height=height, corner_radius=0.17,
                            fill_color=fill, fill_opacity=1,
                            stroke_color=stroke, stroke_width=stroke_width).move_to(center)


def icon(kind, color):
    """Simple line-and-fill pictograms drawn on the same one-unit canvas."""
    def line(a, b, width=4):
        return Line(pt(*a), pt(*b), color=color, stroke_width=width)

    def circle(radius, center=(0, 0), fill=0.20):
        return Circle(radius=radius, color=color, stroke_width=3.5,
                      fill_color=color, fill_opacity=fill).move_to(pt(*center))

    def rect(w, h, center=(0, 0), fill=0.12):
        return RoundedRectangle(width=w, height=h, corner_radius=0.07,
                                color=color, stroke_width=3.5, fill_color=color,
                                fill_opacity=fill).move_to(pt(*center))

    if kind == "cone":
        shapes = [filled_poly([(-.34, .08), (.34, .08), (0, -.53)], color),
                  circle(.36, (0, .21), .88)]
    elif kind == "wave":
        waves = [VMobject(stroke_color=color, stroke_width=5).set_points_smoothly(
            [pt(x, y + off) for x, y in [(-.48, 0), (-.24, .14), (0, 0), (.24, -.14), (.48, 0)]])
                 for off in (-.26, 0, .26)]
        shapes = [*waves]
    elif kind == "thermometer":
        shapes = [rect(.29, .72, (0, .12)), circle(.23, (0, -.30), .9),
                  line((0, -.26), (0, .28), 6),
                  *[line((.25, y), (.40, y), 2) for y in (.05, .24, .43)]]
    elif kind == "coat":
        shapes = [filled_poly([(-.18, .46), (-.42, .33), (-.55, -.24), (-.32, -.34),
                               (-.24, -.07), (-.24, -.44), (.24, -.44), (.24, -.07),
                               (.32, -.34), (.55, -.24), (.42, .33), (.18, .46),
                               (0, .27)], color),
                  line((0, .27), (0, -.42), 3)]
    elif kind == "house":
        shapes = [rect(.78, .54, (0, -.13)),
                  path([(-.49, .12), (0, .50), (.49, .12)], color),
                  VGroup(*[line((x, -.18), (x, .01), 3) for x in (-.20, 0, .20)])]
    elif kind in ("quiz", "clipboard"):
        shapes = [rect(.72, .94), *[line((-.06, y), (.23, y), 3) for y in (-.22, 0, .22)]]
        shapes += [path([(-.27, y), (-.21, y - .06), (-.13, y + .055)], color, 3)
                   for y in (-.22, 0, .22)]
        if kind == "clipboard":
            shapes.append(rect(.34, .17, (0, .46), .9))
    elif kind == "factor":
        shapes = [rect(.71, .71, fill=.34), circle(.14, fill=.72)]
    elif kind == "switch":
        shapes = [rect(.76, .92), circle(.095, (0, -.21), .9)]
    elif kind == "bulb":
        shapes = [circle(.33, (0, .15), .28),
                  path([(-.15, -.11), (-.15, -.30), (.15, -.30), (.15, -.11)], color, 3),
                  line((-.12, -.40), (.12, -.40), 3)]
    elif kind == "sun":
        shapes = [circle(.27, fill=.92),
                  *[Line(.35 * rotate_vector(RIGHT, a), .5 * rotate_vector(RIGHT, a),
                         color=color, stroke_width=3.5) for a in np.arange(8) * TAU / 8]]
    elif kind == "calendar":
        shapes = [rect(.85, .74, (0, -.04)), line((-.41, .13), (.41, .13), 3),
                  line((-.22, .22), (-.22, .42), 4), line((.22, .22), (.22, .42), 4),
                  *[circle(.038, (x, y), 1) for x in (-.22, 0, .22) for y in (-.23, -.06)]]
    elif kind == "shoe":
        shapes = [filled_poly([(-.49, -.30), (-.49, .25), (-.27, .25), (-.12, .03),
                               (.29, -.04), (.47, -.15), (.50, -.30)], color),
                  line((-.47, -.18), (.47, -.18), 3),
                  line((-.11, -.03), (-.02, .08), 2), line((.04, -.06), (.13, .05), 2)]
    elif kind == "book":
        shapes = [filled_poly([(-.50, .32), (-.22, .32), (0, .16), (0, -.36),
                               (-.22, -.24), (-.50, -.24)], color),
                  filled_poly([(.50, .32), (.22, .32), (0, .16), (0, -.36),
                               (.22, -.24), (.50, -.24)], color)]
    elif kind == "phone":
        shapes = [rect(.60, 1.00, fill=.32), rect(.42, .67, (0, .055), .28),
                  line((-.08, -.38), (.08, -.38), 3)]
    elif kind == "moon":
        a, b = pt(.24, .46), pt(.28, -.40)
        crescent = VMobject(color=color, stroke_width=3, fill_color=color, fill_opacity=.75)
        crescent.append_points(ArcBetweenPoints(a, b, angle=2.55).points)
        crescent.append_points(ArcBetweenPoints(b, a, angle=-1.40).points)
        shapes = [crescent]
    elif kind == "eye":
        a, b = pt(-.47, 0), pt(.47, 0)
        shapes = [ArcBetweenPoints(a, b, angle=1.25, color=color, stroke_width=4),
                  ArcBetweenPoints(b, a, angle=1.25, color=color, stroke_width=4), circle(.15, fill=.80)]
    elif kind == "bench":
        shapes = [rect(.91, .20, (0, .25), .55), rect(1.03, .13, (0, -.06), .50),
                  line((-.33, -.12), (-.40, -.36)), line((.33, -.12), (.40, -.36))]
    elif kind == "headphones":
        shapes = [Arc(radius=.38, start_angle=0, angle=PI, color=color, stroke_width=5),
                  rect(.21, .39, (-.38, -.14), .6), rect(.21, .39, (.38, -.14), .6)]
    else:
        raise ValueError(f"Unknown pictogram {kind!r}")
    return VGroup(*shapes)


class FactorTile:
    def __init__(self, y, spec, level, color, meters):
        self.y = y
        self.frame = card(3.88, 1.46, pt(LEFT_X, y), fill=TILE)
        self.picture = self.make_icon(spec, color)
        self.label = self.make_label(spec)
        self.level = ValueTracker(level)
        self.track = card(.34, 1.05, pt(-2.45, y), fill=BG, stroke=EDGE)
        self.meter_color = color
        self.fill = always_redraw(lambda: self.level_fill(self.meter_color))
        self.meter = VGroup(self.track, self.fill)
        if not meters:
            self.meter.set_opacity(0)
            self.fill.suspend_updating()

    def level_fill(self, color):
        height = .92 * self.level.get_value()
        return RoundedRectangle(width=.21, height=height, corner_radius=min(.08, height / 2),
                                stroke_width=0, fill_color=color, fill_opacity=1).move_to(
            pt(-2.45, self.y - .46 + height / 2))

    def make_icon(self, spec, color):
        return fit(icon(spec[0], color), max_w=.98, max_h=1.03).move_to(pt(-5.49, self.y))

    def make_label(self, spec):
        return T(spec[1], 28, weight=SEMIBOLD).move_to(pt(-3.82, self.y))

    def change(self, spec, color):
        new_label = self.make_label(spec)
        animation = AnimationGroup(Transform(self.picture, self.make_icon(spec, color)),
                                   swap(self.label, new_label, run_time=1))
        self.label = new_label
        return animation

    def tone(self, color, strength=0.28):
        return self.frame.animate.set_fill(interpolate_color(ManimColor(TILE), ManimColor(color), strength))


class DataBoard:
    """The board, axes, tile positions and plot coordinates are shared by every scene."""
    def __init__(self, pair, pattern="up", levels=(.68, .65), meters=False):
        _, color = PATTERNS[pattern]
        self.panels = VGroup(card(4.93, 6.03, pt(LEFT_X, -.27)),
                             card(7.94, 6.03, pt(2.56, -.27)),
                             card(7.24, 4.34, pt(2.64, -.15), fill=PLOT_FIELD,
                                  stroke_width=0))
        self.tiles = tuple(FactorTile(y, spec, level, color, meters)
                           for y, spec, level in zip(TILE_Y, pair, levels))
        self.plot = Plot(box=PLOT_BOX, xr=(0, 1), yr=(0, 1), color=MUTED, stroke=3.5)
        self.grid = VGroup(*[Line(self.plot.pt(0, y), self.plot.pt(1, y),
                                 color=EDGE, stroke_width=1.3) for y in (.2, .4, .6, .8)],
                           *[Line(self.plot.pt(x, 0), self.plot.pt(x, 1),
                                  color=EDGE, stroke_width=1.3) for x in (.2, .4, .6, .8)])
        self.labels = self.axis_labels(pair)
        self.schematic = scope_tag(size=28, color=MUTED).move_to(pt(5.42, -3.02))
        self.dots = self.cloud(pattern)

    def axis_labels(self, pair):
        x, y = AXES[pair]
        return VGroup(T(x, 29, TEXT).move_to(pt(2.49, -2.62)),
                      T(y, 29, TEXT).move_to(pt(-.90, 2.27), aligned_edge=LEFT))

    def cloud(self, pattern):
        values, color = PATTERNS[pattern]
        return VGroup(*[Dot(self.plot.pt(x, y), radius=.062, color=color)
                        for x, y in zip(X, values)])

    def objects(self, dots=True):
        tiles = [obj for tile in self.tiles for obj in (tile.frame, tile.picture, tile.label, tile.meter)]
        return [self.panels, self.grid, self.plot, self.labels, self.schematic, *tiles,
                *([self.dots] if dots else [])]

    def change(self, pair, pattern, dots=True):
        labels = self.axis_labels(pair)
        color = PATTERNS[pattern][1]
        animations = [*(tile.change(spec, color) for tile, spec in zip(self.tiles, pair)),
                      swap(self.labels, labels, run_time=1)]
        if dots:
            animations.append(Transform(self.dots, self.cloud(pattern)))
        self.labels = labels
        return AnimationGroup(*animations)

    def set_levels(self, values):
        return AnimationGroup(*(tile.level.animate.set_value(v) for tile, v in zip(self.tiles, values)))

    def trend(self, pattern):
        m, b = FITS[pattern]
        return Arrow(self.plot.pt(.12, m * .12 + b), self.plot.pt(.92, m * .92 + b),
                     buff=0, color=PATTERNS[pattern][1], stroke_width=5, tip_length=.21).set_z_index(1)

    def spread(self, pattern):
        """The central residual band around the fitted trend."""
        data, color = PATTERNS[pattern]
        slope, intercept = FITS[pattern]
        error = np.quantile(np.abs(data - (slope * X + intercept)), .85)
        x = X[[0, -1]]
        y = slope * x + intercept
        limits = np.clip([y - error, y + error], .01, .99)
        return Polygon(self.plot.pt(x[0], limits[0, 0]), self.plot.pt(x[1], limits[0, 1]),
                       self.plot.pt(x[1], limits[1, 1]), self.plot.pt(x[0], limits[1, 0]),
                       stroke_width=0, fill_color=color, fill_opacity=.23)

    def scatter_ranges(self):
        """Compare the score ranges at the low and high street numbers."""
        groups = (slice(0, 7), slice(-7, None))
        areas = VGroup()
        for group in groups:
            lo = self.plot.pt(X[group].min() - .022, FLAT_Y[group].min() - .022)
            hi = self.plot.pt(X[group].max() + .022, FLAT_Y[group].max() + .022)
            areas.add(Rectangle(width=hi[0] - lo[0], height=hi[1] - lo[1],
                                stroke_width=0, fill_color=SLATE, fill_opacity=.36).move_to((lo + hi) / 2))
        return areas

    def highlight_point(self, tracker, pattern):
        m, b = FITS[pattern]
        return self.plot.dot(tracker.get_value, lambda: m * tracker.get_value() + b,
                             color=TEXT, ring=PATTERNS[pattern][1], radius=.115).set_z_index(2)


def top_question(text):
    return question_card(text, y=3.36, size=40, color=TEXT).question


def plot_tag(text, color):
    return boxed_label(text, color, size=29, min_size=28, pad=.18,
                       fill_opacity=.31).move_to(pt(5.75, 3.38), aligned_edge=RIGHT)


def left_heading(text, color=TEXT, size=32):
    return T(text, size, color, weight=SEMIBOLD).move_to(pt(LEFT_X, 2.07))


def prediction_cursor(board, tracker, pattern):
    slope, intercept = FITS[pattern]
    data, color = PATTERNS[pattern]
    half_range = np.quantile(np.abs(data - (slope * X + intercept)), .85)

    def lines():
        x = tracker.get_value()
        y = slope * x + intercept
        a, b = np.clip([y - half_range, y + half_range], 0, 1)
        horizontal = DashedLine(board.plot.pt(0, y), board.plot.pt(x, y),
                                color=MUTED, stroke_width=3.5, dash_length=.105)
        vertical = DashedLine(board.plot.pt(x, 0), board.plot.pt(x, y),
                              color=TEXT, stroke_width=3.5, dash_length=.105)
        range_bar = Line(board.plot.pt(x, a), board.plot.pt(x, b), color=color, stroke_width=13)
        caps = VGroup(*(Line(board.plot.pt(x - .033, end), board.plot.pt(x + .033, end),
                             color=color, stroke_width=4) for end in (a, b)))
        return VGroup(horizontal, vertical, range_bar, caps).set_z_index(1)

    return VGroup(always_redraw(lines), board.highlight_point(tracker, pattern))


def straight_link(x, color=TEXT, backward=False, dashed=False):
    top, bottom = pt(x, -.28), pt(x, -1.06)
    start, end = (bottom, top) if backward else (top, bottom)
    if dashed:
        arrow = DashedLine(start, end, color=color, stroke_width=4.5, dash_length=.12)
        return arrow.add_tip(tip_length=.17, tip_width=.18)
    return Arrow(start, end, color=color, buff=0, stroke_width=6, tip_length=.20)


def hook_board(levels=(.33, .29)):
    return DataBoard(ICE, levels=levels, meters=True)


def phone_board(question=False):
    board = DataBoard(PHONE, "down", levels=PHONE_LEVELS, meters=True)
    if question:
        for tile in board.tiles:
            tile.frame.set_fill(interpolate_color(ManimColor(TILE), ManimColor(SLATE), .60))
    return board


def opposing_links():
    return (straight_link(-4.82, SLATE, dashed=True),
            straight_link(-3.45, PURPLE, backward=True, dashed=True),
            T("?", 34, TEXT, weight=BOLD).move_to(pt(LEFT_X, -.68)))


def phone_question():
    label = top_question(PREDICT)
    backing = card(label.width + .66, .71, label.get_center(),
                   fill="#383f4e", stroke=SLATE)
    return VGroup(backing, label)


def third_node(kind, label):
    center = pt(-5.29, 2.12)
    disk = Circle(radius=.43, color=RED, stroke_width=3, fill_color=RED,
                  fill_opacity=.24).move_to(center)
    picture = fit(icon(kind, RED), max_w=.52, max_h=.52).move_to(center)
    name = T(label, 29, RED, weight=SEMIBOLD).move_to(pt(-3.44, 2.08))
    return VGroup(disk, picture), name


def routed_arrow(points, color):
    return VGroup(path(points[:-1], color, 4.5),
                  Arrow(pt(*points[-2]), pt(*points[-1]), color=color, buff=0,
                        stroke_width=4.5, tip_length=.14))


def third_links():
    upper = Arrow(pt(-5.29, 1.61), pt(-5.29, 1.40), buff=0,
                  color=RED, stroke_width=5, tip_length=.11)
    # The lower path runs through the gutter, around the first measurement.
    lower = routed_arrow([(-4.93, 1.76), (-4.58, 1.49), (-1.87, 1.49), (-1.87, -1.92),
                          (-2.08, -1.92)], RED)
    return upper, lower


def practice_route():
    practice = boxed_label("extra reading practice", RED, size=28, min_size=28, pad=.08,
                           fill_opacity=.08).move_to(pt(-4.25, -.67))
    first = routed_arrow([(-4.93, 1.76), (-4.58, 1.49), (-1.87, 1.49), (-1.87, -.67),
                          (practice.get_right()[0] + .08, -.67)], RED)
    second = Arrow(pt(-5.49, practice.get_bottom()[1] - .05), pt(-5.49, -1.14),
                   color=RED, buff=0, stroke_width=4.5, tip_length=.09,
                   max_tip_length_to_length_ratio=.6, max_stroke_width_to_length_ratio=25)
    return practice, first, second


class S00Hook(SpokenScene):
    def construct(self):
        board = hook_board((.21, .18))
        question = top_question(HOOK)
        self.add(*board.objects(dots=False), question, *board.dots[:3])
        self.at("ice cream lines")
        self.play(board.set_levels((.81, .76)),
                  *(tile.tone(GOLD, .32) for tile in board.tiles),
                  LaggedStart(*(GrowFromCenter(d) for d in board.dots[3:]), lag_ratio=.14),
                  run_time=4.15)
        board.dots = VGroup(*board.dots)
        self.add(board.dots)

        self.at("does buying")
        left, right = board.tiles
        self.play(left.tone(GOLD, .37), run_time=.75)
        self.play(right.tone(GOLD, .37), run_time=.75)
        self.play(left.tone(GOLD, 0), right.tone(GOLD, 0), run_time=1.35)

        self.at("cool fall weather")
        wind = VGroup(*[VMobject(stroke_color=BLUE, stroke_width=4).set_points_smoothly(
            [pt(x, y + dy) for x, y in [(-5.47, 1.94), (-4.91, 2.08), (-4.18, 2.02),
                                       (-3.63, 2.11), (-3.21, 2.29)]])
                        for dy in (-.23, 0, .23)])
        self.play(LaggedStart(*(Create(w) for w in wind), lag_ratio=.16),
                  left.tone(SLATE, .44), right.tone(SLATE, .44), run_time=1.0)
        self.at("both shrink")
        focus = ValueTracker(.77)
        marker = board.highlight_point(focus, "up")
        self.play(FadeIn(marker), FadeOut(wind), run_time=.38)
        self.play(board.set_levels((.33, .29)), focus.animate.set_value(.23),
                  left.tone(SLATE, 0), right.tone(SLATE, 0), run_time=1.88, rate_func=smooth)

        self.at("moving together")
        self.play(FadeOut(marker), left.tone(GOLD, .20), right.tone(GOLD, .20), run_time=1.18)
        self.at("yet looks")
        self.play(left.tone(GOLD, 0), right.tone(GOLD, 0), run_time=1.2)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Correlation Is Not Cause"
    TITLE = "Moving Together Is Not Cause"

    def construct(self):
        board = hook_board()
        title = T(self.TITLE, 47, TEXT, font=TITLE_FONT).move_to(pt(-.36, 3.41))
        lesson = T(self.LESSON, 28, GOLD).move_to(pt(LEFT_X, 2.07))
        self.add(*board.objects(), title)
        self.play(board.set_levels((.49, .43)), FadeIn(lesson), run_time=.75)
        self.wait(self.narration_s - self.elapsed())


class S02PositiveCorrelation(SpokenScene):
    def construct(self):
        board = hook_board((.49, .43))
        self.add(*board.objects())
        left, right = board.tiles
        self.at("a correlation")
        self.play(board.set_levels((.21, .18)), board.dots.animate.set_opacity(.20), run_time=.84)
        # Each marked pair leaves the board as one observation at (x, y).
        for i, cue in zip((3, 11, 21), ("steady pattern", "two measurements", "change together")):
            self.at(cue)
            board.dots[i].set_opacity(0)
            self.play(board.set_levels((X[i], UP_Y[i])), left.tone(GOLD, .24), right.tone(GOLD, .24),
                      run_time=.40)
            token = Dot(pt(-2.05, -.65), radius=.135, color=GOLD).set_z_index(2)
            self.play(Transform(token, board.dots[i].copy().set_opacity(1).set_z_index(2)), run_time=.48)
            board.dots[i].set_opacity(1)
            self.remove(token)

        self.at("helps you predict")
        tracker = ValueTracker(.24)
        cursor = prediction_cursor(board, tracker, "up")
        self.play(FadeIn(cursor), board.dots.animate.set_opacity(1),
                  board.set_levels(prediction_pair("up", .24)),
                  left.tone(GOLD, 0), right.tone(GOLD, 0), run_time=.45)
        self.play(tracker.animate.set_value(.78), board.set_levels(prediction_pair("up", .78)),
                  run_time=2.65, rate_func=smooth)

        self.at("when both rise")
        self.play(FadeOut(cursor), board.set_levels((.31, .29)), run_time=.72)
        self.at("ice cream sales")
        self.play(board.set_levels((.80, .74)), left.tone(GOLD, .35), right.tone(GOLD, .35),
                  run_time=2.22)
        self.at("plotted dots")
        trend = board.trend("up")
        self.play(FadeIn(board.spread("up")), GrowArrow(trend), left.tone(GOLD, 0), right.tone(GOLD, 0),
                  run_time=1.85)
        self.at("positive correlation", lead=.48)
        self.play(FadeIn(plot_tag("positive correlation", GOLD)), run_time=1.42)
        self.finish()


class S03NegativeAndNone(SpokenScene):
    def construct(self):
        board = hook_board((.80, .74))
        trend = board.trend("up")
        tag = plot_tag("positive correlation", GOLD)
        band = board.spread("up")
        self.add(*board.objects(), band, trend, tag)
        self.at("sometimes one measurement")
        self.play(FadeOut(tag), FadeOut(trend), FadeOut(band), run_time=.36)
        for tile in board.tiles:
            tile.meter_color = TEAL
        self.play(board.change(COATS, "down"), board.set_levels((.28, .77)), run_time=2.40)

        self.at("in a made -up log")
        self.play(*(tile.tone(TEAL, .24) for tile in board.tiles), run_time=.55)

        self.at("winter coat")
        self.play(board.set_levels((.82, .21)), board.tiles[0].tone(TEAL, .47),
                  board.tiles[1].tone(TEAL, 0), run_time=3.16)
        self.at("a negative correlation")
        down_arrow = board.trend("down")
        negative = plot_tag("negative correlation", TEAL)
        self.play(GrowArrow(down_arrow), board.tiles[0].tone(TEAL, 0), run_time=.77)
        self.play(FadeIn(negative), run_time=.66)

        self.at("opposite directions")
        opposite = left_heading("opposite directions", TEAL)
        self.play(FadeIn(opposite), FadeOut(down_arrow), run_time=.47)
        tracker = ValueTracker(.25)
        cursor = prediction_cursor(board, tracker, "down")
        self.play(FadeIn(cursor), board.set_levels(prediction_pair("down", .25)), run_time=.40)
        self.play(tracker.animate.set_value(.81), board.set_levels(prediction_pair("down", .81)),
                  run_time=2.75)

        self.at("made -up street numbers")
        self.play(FadeOut(cursor), FadeOut(opposite), FadeOut(negative), FadeOut(board.dots),
                  *(FadeOut(tile.meter) for tile in board.tiles), run_time=.38)
        # Change the variable names first, then let the dot cloud lose its slope.
        self.play(board.change(STREET, "none", dots=False), run_time=1.28)
        self.at("scatter without")
        board.dots = board.cloud("none")
        self.play(LaggedStart(*(GrowFromCenter(d) for d in board.dots), lag_ratio=.09), run_time=1.52)
        ranges = board.scatter_ranges()
        self.play(LaggedStart(*(FadeIn(area) for area in ranges), lag_ratio=.50), run_time=1.15)
        self.at("showing no correlation")
        self.play(FadeIn(plot_tag("no correlation", SLATE)), run_time=.77)
        self.finish()


class S04GuidingIdea(SpokenScene):
    def construct(self):
        board = DataBoard(STREET, "none")
        none = plot_tag("no correlation", SLATE)
        ranges = board.scatter_ranges()
        self.add(*board.objects(), ranges, none)
        self.at("linked dots")
        self.play(FadeOut(none), FadeOut(ranges), board.change(FACTORS, "up"), run_time=1.48)
        arrow = straight_link(-4.71)
        cause = T("causation?", 29, TEXT).move_to(pt(-3.47, -.67))
        self.at("assume causation")
        self.play(GrowArrow(arrow), run_time=.58)
        self.play(FadeIn(cause), run_time=.50)
        self.at("changing one factor")
        self.play(board.tiles[0].tone(GOLD, .43), run_time=.82)
        self.play(board.tiles[1].tone(GOLD, .43), run_time=1.16)

        self.at("through steps in between")
        lever_pivot = pt(-5.49, TILE_Y[0] - .20)
        lever = Line(lever_pivot, lever_pivot + pt(.25, .30), stroke_width=7, color=GOLD)
        relay = VGroup(*(Dot(pt(-5.49, y), radius=.089, color=EDGE) for y in (-.46, -.84)))
        replacements = [tile.change(spec, GOLD) for tile, spec in zip(board.tiles, LIGHT)]
        self.play(FadeOut(arrow), FadeOut(cause), *replacements,
                  *(tile.tone(GOLD, 0) for tile in board.tiles), run_time=1.0)
        self.play(FadeIn(lever), LaggedStart(*(GrowFromCenter(d) for d in relay), lag_ratio=.5),
                  run_time=.60)
        self.at("flipping a switch")
        self.play(Rotate(lever, -.77, about_point=lever_pivot), run_time=.68)
        self.play(LaggedStart(*(d.animate.set_color(GOLD).scale(1.43) for d in relay), lag_ratio=.75),
                  run_time=.63)
        self.at("on a light", lead=.07)
        bulb = board.tiles[1].picture
        rays = VGroup(*[Line(bulb.get_center() + rotate_vector(RIGHT, a) * .45,
                             bulb.get_center() + rotate_vector(RIGHT, a) * .54,
                             color=GOLD, stroke_width=4)
                        for a in (0, PI / 4, PI / 2, 3 * PI / 4, PI)])
        self.play(board.tiles[1].tone(GOLD, .56), Create(rays), run_time=.73)

        self.at("two measurements changing")
        self.play(FadeOut(lever), FadeOut(relay), FadeOut(rays), board.change(FACTORS, "up", dots=False),
                  board.tiles[1].tone(GOLD, 0), run_time=1.05)
        trend = board.trend("up")
        self.play(GrowArrow(trend), run_time=1.0)
        self.at("a pattern to predict")
        self.play(FadeIn(plot_tag("pattern to predict", GOLD)), run_time=.65)
        self.at("not proof")
        proof, slash = proof_stamp()
        self.play(FadeIn(proof), run_time=.47)
        self.play(Create(slash), run_time=.55)
        self.finish()


def proof_stamp():
    proof = boxed_label("proof", TEXT, size=38, min_size=28, box=(3.72, .82),
                        pad=.16).move_to(pt(LEFT_X, 2.06))
    proof.box.set_fill("#643f43", opacity=1).set_stroke(RED)
    slash = Line(proof.label.get_left() + pt(-.16, -.15),
                 proof.label.get_right() + pt(.16, .15), color=RED, stroke_width=7)
    slash.layout_ok = "covered"  # The stroke intentionally crosses “proof”.
    return proof, slash


class S05ThirdVariable(SpokenScene):
    def construct(self):
        board = DataBoard(FACTORS)
        tag = plot_tag("pattern to predict", GOLD)
        trend = board.trend("up")
        proof, slash = proof_stamp()
        self.add(*board.objects(), tag, trend, proof, slash)
        self.at("three rivals")
        old_arrow = straight_link(LEFT_X, MUTED)
        self.play(GrowArrow(old_arrow), FadeOut(tag), FadeOut(proof), FadeOut(slash), run_time=.90)
        self.play(FadeOut(trend), run_time=.83)

        self.at("first is a third variable", lead=.45)
        node, name = third_node("factor", "third variable")
        self.play(FadeIn(node, shift=DOWN * .17), FadeOut(old_arrow), run_time=.75)
        self.play(FadeIn(name), run_time=.67)
        self.at("one separate factor")
        upper, lower = third_links()
        self.play(Create(upper), board.tiles[0].tone(RED, .52), run_time=.86)
        self.play(Create(lower), run_time=1.10)
        self.play(board.tiles[1].tone(RED, .52), run_time=.86)

        self.at("summer heat", lead=.32)
        sun, heat = third_node("sun", "summer heat")
        self.play(Transform(node, sun), swap(name, heat), board.change(ICE, "up", dots=False),
                  *(tile.tone(GOLD, 0) for tile in board.tiles), run_time=1.23)
        self.at("heat lifts ice cream", lead=-.92)
        self.play(board.tiles[0].tone(GOLD, .43), board.tiles[1].tone(GOLD, .43),
                  run_time=1.42)

        self.at("in made -up data")
        grade = left_heading("Grades 2–8", MUTED, 28).move_to(pt(LEFT_X, -2.97))
        age, age_name = third_node("calendar", "age")
        self.play(*(FadeOut(m) for m in (node, heat, upper, lower)), run_time=.43)
        self.play(FadeIn(grade), board.change(SHOES, "up", dots=False),
                  *(tile.tone(GOLD, 0) for tile in board.tiles), run_time=1.30)
        self.at("larger shoes")
        self.play(board.tiles[0].tone(GOLD, .33), run_time=.74)
        self.play(board.tiles[1].tone(GOLD, .33), run_time=1.02)
        self.at("older students")
        self.play(FadeIn(age), FadeOut(grade), run_time=.50)
        self.play(FadeIn(age_name), GrowArrow(upper), board.tiles[0].tone(RED, .22), run_time=1.07)
        self.at("practice that speeds reading")
        practice, first, second = practice_route()
        self.play(Create(first), FadeIn(practice), run_time=.78)
        self.play(Create(second), board.tiles[1].tone(RED, .22), run_time=.67)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        board = DataBoard(SHOES)
        age, name = third_node("calendar", "age")
        upper, _ = third_links()
        practice, first, second = practice_route()
        for tile in board.tiles:
            tile.frame.set_fill(interpolate_color(ManimColor(TILE), ManimColor(RED), .22))
        self.add(*board.objects(), age, name, upper, practice, first, second)
        self.at("now check another link")
        self.play(*(FadeOut(m) for m in (age, name, upper, practice, first, second)), run_time=.61)
        self.play(*(tile.tone(TEAL, 0) for tile in board.tiles), run_time=.79)

        self.at("in a made -up seventh grade class", lead=.46)
        self.play(FadeOut(board.dots), run_time=.40)
        self.play(board.change(PHONE, "down", dots=False), run_time=1.19)
        for tile, value in zip(board.tiles, (.27, .79)):
            tile.level.set_value(value)
            tile.track.set_opacity(1, family=False).set_stroke(EDGE, opacity=1)
            tile.meter_color = TEAL
            tile.fill.resume_updating()
            tile.fill.update(0)
            self.remove(tile.meter)
        self.play(*(FadeIn(t.meter) for t in board.tiles), run_time=.57)
        self.at("more late night phone time")
        board.dots = board.cloud("down")
        self.play(LaggedStart(*(GrowFromCenter(d) for d in board.dots), lag_ratio=.13),
                  board.set_levels(PHONE_LEVELS), board.tiles[0].tone(TEAL, .41),
                  run_time=2.91)

        forward, backward, mark = opposing_links()
        self.at("suppose someone claims")
        self.play(Create(forward), board.tiles[0].tone(TEAL, 0), board.tiles[1].tone(TEAL, .38),
                  run_time=1.55)
        self.at("must phone use")
        self.play(FadeIn(mark), FadeIn(phone_question()), run_time=1.15)
        self.at("point the other way", lead=0)
        self.play(Create(backward), run_time=1.20)
        self.play(*(tile.tone(SLATE, .60) for tile in board.tiles), run_time=.72, rate_func=linear)
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*phone_board(question=True).objects(), *opposing_links(), phone_question())
        self.wait(float(os.environ.get("KX_DURATION", "4.5")))


class S08RevealReverse(SpokenScene):
    def construct(self):
        board = phone_board(question=True)
        question = phone_question()
        forward, backward, mark = opposing_links()
        self.add(*board.objects(), forward, backward, mark, question)

        self.at("the arrow could point")
        reverse_solid = straight_link(-3.45, PURPLE, backward=True)
        self.remove(question)
        self.play(FadeOut(mark), FadeOut(backward), forward.animate.set_opacity(.33),
                  board.tiles[1].tone(PURPLE, 0), run_time=.48)
        self.play(GrowArrow(reverse_solid), board.tiles[0].tone(PURPLE, .27), run_time=1.55)

        self.at("second rival")
        label = left_heading("reverse direction", PURPLE)
        self.play(FadeIn(label), run_time=1.05)
        self.at("cause runs backward")
        self.play(board.tiles[1].tone(PURPLE, .30), run_time=.55)
        self.play(board.tiles[0].tone(PURPLE, .48), board.tiles[1].tone(PURPLE, 0), run_time=1.72)

        self.at("late night scrolling")
        forward_solid = straight_link(-4.82, TEXT)
        self.play(FadeOut(forward), reverse_solid.animate.set_opacity(.32),
                  board.tiles[0].tone(TEAL, .33), run_time=.40)
        self.play(GrowArrow(forward_solid), board.tiles[1].picture.animate.set_opacity(.46),
                  board.set_levels((.91, .15)), run_time=2.05)

        self.at("feeling wide awake")
        eye = icon("eye", PURPLE).move_to(board.tiles[1].picture)
        self.play(forward_solid.animate.set_opacity(.32), reverse_solid.animate.set_opacity(1),
                  Transform(board.tiles[1].picture, eye), board.tiles[1].tone(PURPLE, .42),
                  run_time=1.38)
        self.at("lead a student to grab")
        self.play(board.tiles[0].tone(PURPLE, .48), board.set_levels((.96, .15)), run_time=1.63)

        self.at("a survey measuring")
        clip = icon("clipboard", TEXT).set_height(.57).move_to(pt(LEFT_X, -.67))
        survey = left_heading("one-time survey")
        self.play(swap(label, survey), FadeIn(clip), board.set_levels(PHONE_LEVELS),
                  Transform(board.tiles[1].picture, board.tiles[1].make_icon(PHONE[1], TEAL)),
                  *(tile.tone(PURPLE, 0) for tile in board.tiles), run_time=1.16)
        self.at("can't settle which")
        forward_dash, reverse_dash, mark = opposing_links()
        self.play(FadeOut(clip), FadeOut(forward_solid), FadeOut(reverse_solid), run_time=.38)
        self.play(FadeIn(mark), Create(forward_dash), Create(reverse_dash), run_time=1.07)
        self.finish()


def list_strip(y, values, color=MUTED):
    """A compact schematic list read left-to-right in the same five slots."""
    fill = "#4b402b" if color == GOLD else "#35465e"
    backing = card(3.30, .36, pt(LEFT_X, y), fill=fill, stroke=EDGE)
    bars = VGroup(*[Line(pt(-5.35 + .61 * i, y - .105), pt(-5.35 + .61 * i, y - .105 + value * .24),
                         color=color, stroke_width=8) for i, value in enumerate(values)])
    return VGroup(backing, bars)


class S09Coincidence(SpokenScene):
    def construct(self):
        board = phone_board()
        survey = left_heading("one-time survey")
        links = opposing_links()
        self.add(*board.objects(), *links, survey)
        self.at("a third rival")
        self.play(FadeOut(survey), FadeOut(board.dots), *(FadeOut(m) for m in links),
                  *(FadeOut(t.meter) for t in board.tiles), run_time=.50)
        self.play(board.change(FACTORS, "up", dots=False), run_time=.83)
        no_arrow = T("coincidence: no arrow", 28, TEXT, weight=SEMIBOLD).move_to(pt(LEFT_X, -.67))
        self.play(FadeIn(no_arrow), run_time=.69)
        self.at("two measurements move together")
        board.dots = board.cloud("up")
        self.play(LaggedStart(*(FadeIn(d) for d in board.dots), lag_ratio=.045), run_time=1.32)
        self.add(board.dots)

        self.at("the more unrelated lists")
        rows = (list_strip(2.42, (.70, .27, .87, .35, .62)),
                list_strip(1.98, (.36, .95, .42, .73, .29)),
                list_strip(1.54, (.82, .25, .75, .39, .52)))
        self.play(LaggedStart(*(FadeIn(row, shift=RIGHT * .15) for row in rows), lag_ratio=.45),
                  run_time=1.75)
        self.at("more chances you have")
        matched = (list_strip(2.42, (.19, .38, .51, .66, .91), GOLD),
                   list_strip(1.98, (.18, .25, .47, .62, .84), GOLD))
        self.play(Transform(rows[0], matched[0]), Transform(rows[1], matched[1]),
                  FadeOut(rows[2]), run_time=1.70)

        self.at("in a made -up town")
        self.play(board.change(TOWN, "up", dots=False), run_time=1.32)
        self.at("park benches and")
        self.play(board.tiles[0].tone(GOLD, .37), run_time=.78)
        self.play(board.tiles[1].tone(GOLD, .37), run_time=.82)
        self.at("both increase")
        self.play(FadeOut(rows[0]), FadeOut(rows[1]), run_time=.43)
        years = T("5 years", 28, MUTED).move_to(pt(LEFT_X, 1.94))
        timeline = Line(pt(-5.45, 2.31), pt(-2.84, 2.31), color=EDGE, stroke_width=5)
        progress = Line(timeline.get_start(), timeline.get_end(), color=GOLD, stroke_width=6)
        self.add(timeline)
        self.play(Create(progress), FadeIn(years), run_time=1.42)

        self.at("neither event drives")
        self.play(*(tile.tone(GOLD, 0) for tile in board.tiles), run_time=1.38)
        self.finish()


def dense_survey(board):
    """Eight cohorts of schematic observations. Batch each into one vector path."""
    rng = np.random.default_rng(128)
    slope, intercept = FITS["up"]
    template = Dot(radius=.023).points
    groups = []
    for _ in range(8):
        x = rng.uniform(.038, .962, 300)
        y = np.clip(slope * x + intercept + rng.normal(0, .115, len(x)), .036, .965)
        centers = np.array([board.plot.pt(a, b) for a, b in zip(x, y)])
        dots = VMobject(stroke_width=0, fill_color=GOLD, fill_opacity=.47)
        dots.set_points((centers[:, None, :] + template).reshape(-1, 3))
        groups.append(dots)
    return groups


def experiment_gate():
    label = boxed_label("fair experiment", BLUE, size=32, min_size=28, box=(3.25, .65),
                        fill_opacity=.19).move_to(pt(LEFT_X, -.91))
    # The open gate sits above the label so its stroke stays out of the text.
    frame = path([(-5.03, -.26), (-5.03, 1.14), (-3.25, 1.14), (-3.25, -.26)], BLUE, 6)
    hinge = Line(pt(-5.03, 1.11), pt(-5.03, -.23), color=BLUE, stroke_width=3)
    door = filled_poly([(-5.03, 1.11), (-4.38, .89), (-4.38, -.15), (-5.03, -.23)], BLUE, .42)
    return frame, VGroup(hinge, door), label


class S10ReturnAndHandoff(SpokenScene):
    def construct(self):
        board = DataBoard(TOWN)
        no_arrow = T("coincidence: no arrow", 28, TEXT, weight=SEMIBOLD).move_to(pt(LEFT_X, -.67))
        years = T("5 years", 28, MUTED).move_to(pt(LEFT_X, 1.94))
        timeline = Line(pt(-5.45, 2.31), pt(-2.84, 2.31), color=GOLD, stroke_width=6)
        self.add(*board.objects(), no_arrow, years, timeline)
        self.at("linked patterns")
        trend = board.trend("up")
        self.play(FadeOut(years), FadeOut(timeline), FadeOut(no_arrow), GrowArrow(trend),
                  run_time=1.23)
        prediction = plot_tag("pattern to predict", GOLD)
        self.play(FadeIn(prediction), run_time=.81)
        self.at("never automatic proof")
        generic = board.axis_labels(FACTORS)
        self.play(swap(board.labels, generic), FadeOut(trend),
                  *(FadeOut(m) for tile in board.tiles
                    for m in (tile.frame, tile.picture, tile.label, tile.meter)),
                  run_time=1.46)
        board.labels = generic

        self.at("always check")
        badges = [boxed_label(name, color, size=31, min_size=28, box=(3.72, .74), fill_opacity=.16
                              ).move_to(pt(LEFT_X, y))
                  for name, color, y in [("✓  third variable", RED, 1.40),
                                         ("✓  reverse direction", PURPLE, .20),
                                         ("✓  coincidence", SLATE, -1.0)]]
        self.play(DrawBorderThenFill(badges[0]), run_time=1.30)
        self.at("reverse direction")
        self.play(DrawBorderThenFill(badges[1]), run_time=.74)
        self.at("coincidence first")
        self.play(DrawBorderThenFill(badges[2]), run_time=1.01)

        self.at("what if a survey")
        crowd = dense_survey(board)
        self.play(FadeOut(prediction), *(FadeOut(b) for b in badges), run_time=.91)
        self.at("thousands of students")
        self.play(LaggedStart(*(FadeIn(group) for group in crowd[:5]), lag_ratio=.43),
                  run_time=2.22)
        self.at("we look at a huge survey")
        self.play(LaggedStart(*(FadeIn(group) for group in crowd[5:]), lag_ratio=.35),
                  FadeIn(plot_tag("huge survey", GOLD)), run_time=1.60)
        self.at("fair experiments")
        frame, door, label = experiment_gate()
        self.play(Create(frame), run_time=.54)
        self.play(FadeIn(door), FadeIn(label), run_time=1.18)
        self.finish()


class S11End(EndCard):
    LINE = "Correlation shows a pattern to predict, not proof of cause."
