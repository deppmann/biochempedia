"""The Air Is a Tub.

COLOR MAP
TEAL: carbon dioxide in the air and its measured level
GREEN: photosynthesis (out); ORANGE: respiration (in)
BROWN: decomposition (in); RED: burning fossil fuels (in)
OCEAN_BLUE: exchange with the ocean; WATER_BLUE: water
GREY: glass, axes and other neutral marks
"""
from bp_parts import *
from bp_style import EndCard

ORANGE = "#F29E4C"
BROWN = "#A8825A"
OCEAN_BLUE = "#356C9A"
WATER_BLUE = "#65C7E8"

MONTHS = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")
MLO_2025 = np.array([426.65, 427.09, 428.15, 429.64, 430.51, 429.61,
                     427.87, 425.48, 424.37, 424.87, 426.46, 427.49])
MAY_1958 = 317.51
# Every May monthly mean at Mauna Loa, 1958 to 2025 (NOAA GML, co2_mm_mlo.txt)
MAYS = np.array([317.51, 318.29, 320.03, 320.58, 321.02, 322.24, 322.25, 322.17, 324.08, 325.00, 325.57, 327.38, 328.08, 328.93, 330.07, 332.48, 333.19, 333.95, 334.72, 336.93, 338.02, 339.24, 341.45, 343.04, 344.77, 346.14, 347.78, 349.28, 350.52, 352.15, 354.35, 355.95, 357.38, 359.23, 359.71, 360.30, 361.78, 363.83, 365.25, 366.77, 369.56, 371.12, 371.75, 374.03, 375.93, 378.78, 380.80, 382.64, 385.22, 386.78, 388.78, 390.36, 393.21, 394.41, 396.93, 400.02, 401.96, 404.15, 407.90, 409.89, 411.44, 414.86, 417.28, 419.09, 420.97, 424.00, 426.90, 430.51])
YEARS = np.arange(1958, 2026)
SOURCE = "data: NOAA and Scripps, Mauna Loa"
PREDICTION = "Is August the lowest month?"
QUESTION_CARD = dict(y=-3.24, size=38, left=-2.18, max_w=7.8)
P = lambda x, y: np.array([x, y, 0.0])


def monthly(month):
    return np.interp(month, np.arange(1, 13), MLO_2025)


def label(words, x, y, size=32, color=TEXT, **kwargs):
    return T(words, size, color, **kwargs).move_to(P(x, y))


def panel(x, y, width, height, color=GREY, fill="#303c49"):
    return RoundedRectangle(width=width, height=height, corner_radius=0.18,
                            stroke_color=color, stroke_width=2.5,
                            fill_color=fill, fill_opacity=1).move_to(P(x, y))


def course_wave(box):
    # The falling and rising part of the measured year, with no invented intermediate observations.
    plot = Plot(box, (5, 12), (424, 431))
    return plot, plot.curve(monthly, color=TEAL, width=8, n=71)


def volcano_station():
    sea = Polygon(P(-6.45, -0.78), P(-0.92, -0.78), P(-0.92, -2.52), P(-6.45, -2.52),
                  stroke_width=0, fill_color=OCEAN_BLUE, fill_opacity=1)
    island = Polygon(P(-6.37, -1.33), P(-5.79, -0.52), P(-5.15, 0.01),
                     P(-4.54, 0.85), P(-4.07, 1.72), P(-3.48, 1.72),
                     P(-3.03, 1.04), P(-2.44, 0.54), P(-1.55, -1.33),
                     fill_color="#59666d", fill_opacity=1, stroke_color=GREY, stroke_width=3)
    flank = Polygon(P(-5.79, -0.52), P(-4.07, 1.72), P(-3.81, 0.92), P(-4.07, 0.26),
                    P(-3.52, -1.32), P(-6.37, -1.32),
                    stroke_width=0, fill_color="#444e58", fill_opacity=1)
    walls = Rectangle(width=0.61, height=0.36, stroke_color=TEXT,
                      fill_color=BG, fill_opacity=1).move_to(P(-3.72, 1.91))
    roof = Polygon(P(-4.10, 2.09), P(-3.72, 2.39), P(-3.34, 2.09),
                   color=TEXT, fill_color=TEXT, fill_opacity=1)
    window = Square(side_length=0.12, stroke_width=0, fill_color=TEAL,
                    fill_opacity=1).move_to(P(-3.72, 1.90))
    return VGroup(sea, island, flank), VGroup(walls, roof, window)


def ppm_grid():
    """One pixel per molecule. A 20 by 20 teal patch contains exactly 400 of the million."""
    gray = np.empty((1000, 1000, 3), dtype=np.uint8)
    gray[:] = (99, 112, 121)
    gray[::2, ::2] = (145, 157, 165)
    y, x = 380, 660
    teal = gray.copy()
    teal[y:y + 20, x:x + 20] = (63, 184, 192)
    return gray, teal, x, y


def molecule_image(rgb):
    return ImageMobject(rgb).set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"])


def grid_picture(rgb):
    return molecule_image(rgb).set_height(5.5).move_to(P(-3.18, -0.02))


def air_tub(level, cx=-4.7, width=3.30, base=386, per=0.16):
    """A single schematic level drives the liquid surface, marker and ppm readout."""
    bottom, rim = -2.02, 2.60
    left, right = cx - width / 2, cx + width / 2
    glass = panel(cx, (bottom + rim) / 2, width, rim - bottom, "#93a7b6", "#344656")
    rim_line = Line(P(left + 0.17, rim - 0.18), P(right - 0.17, rim - 0.18),
                    color="#b7c7d1", stroke_width=2)
    inner_bottom = bottom + 0.16

    def surface():
        return -1.36 + (level.get_value() - base) * per

    def liquid():
        top = surface()
        return Rectangle(width=width - 0.33, height=top - inner_bottom, stroke_width=0,
                         fill_color="#26717a", fill_opacity=1).move_to(P(cx, (top + inner_bottom) / 2))

    fill = always_redraw(liquid)
    marker = always_redraw(lambda: Line(P(left + 0.16, surface()), P(right - 0.16, surface()),
                                        color=TEAL, stroke_width=8))
    air = label("air", cx, 3.06, 42, weight=BOLD)
    readout = counter("{:.0f} ppm", level, P(cx, -2.50), size=34, color=TEAL)
    return VGroup(glass, rim_line, fill, marker, air, readout)


def oak(leafy):
    x = -0.45
    bark = Polygon(P(x - 0.49, -1.91), P(x + 0.47, -1.91), P(x + 0.23, -1.42),
                   P(x + 0.12, 0.28), P(x - 0.19, 0.58), P(x - 0.27, -1.43),
                   stroke_color="#a07759", stroke_width=3, fill_color="#76533d", fill_opacity=1)
    branches = VGroup(*[Line(P(x + a, y), P(x + b, z), color="#a07759", stroke_width=w)
                        for a, y, b, z, w in [(0, -0.75, -0.9, 0.3, 9),
                                             (0.01, -0.39, 0.95, 0.58, 10),
                                             (0, 0.12, 0.32, 1.22, 6),
                                             (-0.54, -0.05, -1.02, 0.68, 5)]])
    foliage = VGroup()
    for dx, dy, w, h, shade in [(-0.74, 0.35, 1.50, 1.13, "#436e49"),
                                 (0.78, 0.45, 1.54, 1.17, "#416d4a"),
                                 (-0.38, 1.01, 1.50, 1.14, "#527f50"),
                                 (0.42, 1.07, 1.41, 1.18, "#4a774d"),
                                 (0.01, 0.38, 1.66, 1.31, "#5b8651")]:
        foliage.add(Ellipse(width=w, height=h, color=GREEN, stroke_width=2,
                            fill_color=shade, fill_opacity=1).move_to(P(x + dx, dy)))
    trunk = VGroup(bark, branches)
    return VGroup(trunk, foliage) if leafy else VGroup(trunk), foliage


def deer():
    coat = "#bd8767"
    body = Ellipse(width=1.32, height=0.64, color=coat, fill_opacity=1).move_to(P(2.18, -1.20))
    neck = Polygon(P(2.47, -1.35), P(2.65, -1.24), P(2.91, -0.67), P(2.69, -0.55),
                   color=coat, fill_opacity=1)
    head = Ellipse(width=0.60, height=0.37, color=coat, fill_opacity=1).move_to(P(2.94, -0.62))
    ears = VGroup(*[Ellipse(width=0.12, height=0.34, color=coat, fill_opacity=1).rotate(a).move_to(P(x, -0.37))
                    for x, a in [(2.78, 0.43), (2.91, -0.28)]])
    legs = VGroup(*[Line(P(x, -1.38), P(x - 0.08, -1.89), stroke_width=6, color=coat)
                    for x in (1.86, 2.03, 2.47, 2.61)])
    return VGroup(legs, body, neck, ears, head, Dot(P(3.01, -0.58), radius=0.045, color=BG))


def rotting_log():
    base = RoundedRectangle(width=1.57, height=0.65, corner_radius=0.22,
                            color="#a07860", fill_color="#704e3d", fill_opacity=1).move_to(P(4.77, -1.58))
    end = Ellipse(width=0.47, height=0.63, color="#ba8c69", fill_color="#947154",
                  fill_opacity=1).move_to(P(5.36, -1.58))
    ring = Ellipse(width=0.23, height=0.37, stroke_width=2,
                   color="#654a3a").move_to(end)
    return VGroup(base, end, ring)


def fungi():
    return VGroup(*[VGroup(Line(P(x, y), P(x, y + 0.21), color="#d8b594", stroke_width=4),
                           AnnularSector(inner_radius=0, outer_radius=r, angle=PI,
                                         color=BROWN, fill_opacity=1, stroke_width=0).shift(P(x, y + 0.18)))
                    for x, y, r in [(4.27, -1.32, 0.17), (4.60, -1.25, 0.23), (4.95, -1.29, 0.15)]])


def yard_world(level, leafy=True):
    """Same tub, tree, deer and log coordinates throughout the yard sequence."""
    ground = Polygon(P(-2.77, -1.91), P(6.40, -1.91), P(6.40, -2.68), P(-2.77, -2.68),
                     stroke_width=0, fill_color="#655340", fill_opacity=1)
    sod = Line(P(-2.77, -1.91), P(6.40, -1.91), color="#8b8663", stroke_width=5)
    tub = air_tub(level)
    tree, leaves = oak(leafy)
    animal, log = deer(), rotting_log()
    earth = VGroup(ground, sod)
    return tub, earth, tree, leaves, animal, log


def yard_scene(level, leafy=True):
    tub, ground, tree, leaves, animal, log = yard_world(level, leafy)
    return VGroup(tub, ground, tree, animal, log), leaves


def model_tag():
    return label("model (schematic)", -4.70, -3.18, 28)


def flow_path(points, color, width):
    route = CubicBezier(*(P(*xy) for xy in points), color=color, stroke_width=width)
    direction = route.get_end() - route.point_from_proportion(0.94)
    tip = Triangle(stroke_width=0, fill_color=color, fill_opacity=1).scale(0.22 + width * 0.009)
    tip.rotate(angle_of_vector(direction) - PI / 2)
    tip.shift(route.get_end() - tip.get_vertices()[0])
    return VGroup(route, tip)


def photo_arrow(width=10):
    return flow_path([(-2.98, 0.67), (-2.64, 0.66), (-2.23, 0.40), (-1.71, 0.33)], GREEN, width)


def oak_respiration(width=9):
    return flow_path([(-1.38, 1.20), (-1.56, 1.65), (-2.20, 1.73), (-2.97, 1.69)], ORANGE, width)


def deer_respiration():
    return flow_path([(2.83, -0.11), (2.42, 2.20), (-0.69, 2.61), (-2.97, 2.13)], ORANGE, 9)


def decomposition_arrow(width=9):
    return flow_path([(4.81, -0.80), (4.18, 2.07), (-0.16, 2.70), (-2.97, 2.15)], BROWN, width)


def show_flow(arrow, seconds):
    return Succession(Create(arrow[0], run_time=seconds * 0.8),
                      GrowFromPoint(arrow[1], arrow[0].get_end(), run_time=seconds * 0.2))


def passing_flow(arrow, color, seconds):
    return ShowPassingFlash(arrow[0].copy().set_stroke(color, width=arrow[0].get_stroke_width() + 11),
                            time_width=0.40, run_time=seconds, rate_func=linear)


def furnace(x=5.28, y=-1.91):
    block = Polygon(P(x - 0.88, y), P(x + 0.80, y), P(x + 0.80, y + 0.85),
                    P(x + 0.12, y + 0.85), P(x + 0.12, y + 1.62), P(x - 0.25, y + 1.62),
                    P(x - 0.28, y + 0.65), P(x - 0.88, y + 0.65),
                    color="#998b87", fill_color="#5f5353", fill_opacity=1)
    windows = VGroup(*[Rectangle(width=0.21, height=0.19, stroke_width=0,
                                  fill_color=RED, fill_opacity=1).move_to(P(x + dx, y + 0.37))
                       for dx in (-0.64, -0.28, 0.10, 0.46)])
    return VGroup(block, windows)


def balance(tilt, center=(4.98, 1.84), width=2.48):
    x, y = center
    half = width / 2
    beam = Line(P(x - half, y + tilt), P(x + half, y - tilt), color=TEXT, stroke_width=6)
    stand = Polygon(P(x, y + 0.02), P(x - 0.45, y - 0.73), P(x + 0.45, y - 0.73),
                    fill_color="#6d7c89", color="#b3bfca", fill_opacity=1, stroke_width=2)
    out = label("out", x - half + 0.18, y + tilt + 0.47, 29, GREEN, weight=BOLD)
    incoming = label("in", x + half - 0.18, y - tilt + 0.47, 29, ORANGE, weight=BOLD)
    return VGroup(stand, beam, out, incoming)


def month_strip(names):
    positions = np.linspace(-1.92, 4.15, len(names))
    labels = VGroup(*[label(name, x, -3.15, 29) for x, name in zip(positions, names)])
    cursor_index = ValueTracker(0)
    cursor = always_redraw(lambda: Line(P(positions[0] + cursor_index.get_value() - 0.28, -3.54),
                                        P(positions[0] + cursor_index.get_value() + 0.28, -3.54),
                                        color=TEAL, stroke_width=7))
    return labels, cursor, cursor_index


def record_curve(plot, first_month, last_month):
    return plot.curve(monthly, first_month, last_month, color=TEAL, width=7,
                      n=last_month - first_month + 1).set_z_index(2)


def record_dot(plot, month):
    return Dot(plot.pt(month, monthly(month)), color=TEAL, radius=0.083).set_z_index(2)


def record_panel(box=(-1.45, 6.10, -1.78, 1.32), compact=False, last_month=12):
    """Axes, monthly points and straight joins are all mapped from the lesson table."""
    tick_months = (1, 5, 9, 12) if compact else (1, 5, 7, 9, 12)
    months = [(i, MONTHS[i - 1]) for i in tick_months]
    plot = Plot(box, (1, 12), (423, 432), xticks=months,
                yticks=[(424, "424"), (427, "427"), (430, "430")],
                color="#b8c6d2", size=28, stroke=2.4)
    curve = record_curve(plot, 1, last_month)
    dots = VGroup(*(record_dot(plot, month) for month in range(1, last_month + 1))).set_z_index(2)
    return plot, curve, dots


def data_world(value=407):
    level = ValueTracker(value)
    tub = air_tub(level)
    tag = model_tag()
    frame = panel(2.04, 0.43, 9.15, 5.66)
    divider = Line(P(-2.66, -2.61), P(-2.66, 3.15), color=GREY, stroke_width=2)
    chart, curve, dots = record_panel(last_month=8)
    title = label("2025  |  CO₂ (ppm)", 1.88, 2.76, 34, weight=BOLD)
    source = label(SOURCE, 1.88, 2.21, 28)
    return level, tub, tag, VGroup(frame, divider, chart, title, source), chart, curve, dots


def drop_note():
    change = monthly(8) - monthly(7)
    amount = f"{change:.2f}".replace("-", "−")
    return VGroup(label(f"Largest monthly drop: {amount} ppm", 1.96, 1.72, 28, GOLD, weight=BOLD),
                  label("July to August", 1.96, 1.24, 28, GOLD))


def august_focus(chart):
    height = chart.y1 - chart.y0 - 0.52
    return Rectangle(width=0.82, height=height, fill_color="#786142", fill_opacity=0.9,
                     stroke_width=0).move_to(chart.pt(8, 423) + UP * (height / 2 + 0.13)).set_z_index(1)


def trace_fill(chart, start, stop):
    points = [chart.pt(x, monthly(x)) for x in np.linspace(start, stop, 52)]
    return Polygon(chart.pt(start, chart.yr[0]), *points, chart.pt(stop, chart.yr[0]),
                   stroke_width=0, fill_color="#356e77", fill_opacity=1)


def drop_segment(chart):
    return chart.curve(monthly, 7, 8, color=GOLD, width=12, n=3).set_z_index(3)


def prediction_backdrop():
    _, tub, tag, panel_group, chart, curve, dots = data_world()
    return VGroup(tub, tag, panel_group, curve, dots, drop_segment(chart), drop_note(), august_focus(chart))


LONG = dict(base=304, per=0.0265)  # tub scale that holds 1958 (318 ppm) and 2025 (431 ppm)


def comparison_plot(box, compact=False):
    plot = Plot(box, (1958, 2025), (305, 447), yticks=[(320, "320"), (370, "370"), (420, "420")],
                size=28, color="#b8c6d2", stroke=2.4)
    first, last = plot.pt(1958, MAY_1958), plot.pt(2025, monthly(5))
    bracket = VMobject(stroke_color=TEAL, stroke_width=7).set_points_as_corners([plot.pt(y, v) for y, v in zip(YEARS, MAYS)])
    may_1958 = Dot(first, color=TEAL, radius=0.12)
    may_2025 = Dot(last, color=TEAL, radius=0.12)
    if compact:
        old = label("May 1958", first[0] + 1.02, first[1] + 1.24, 28)
        new = label("May 2025", last[0] - 1.62, last[1] - 0.40, 28)
    else:
        old = label(f"May 1958:\n{MAY_1958:.2f} ppm", first[0], first[1] + 1.12, 30)
        old.align_to(first + RIGHT * 0.15, LEFT)
        new = label(f"May 2025: {monthly(5):.2f} ppm", last[0] - 1.60, last[1] + 0.45, 30)
    return plot, bracket, may_1958, may_2025, old, new


class S00Title(TitleCard):
    TITLE = "The Air Is a Tub"
    LESSON = "The Carbon and Water Cycles"

    def construct(self):
        title = T(self.TITLE, 60, font=TITLE_FONT).move_to(P(0, 1.00))
        lesson = label(self.LESSON.upper(), 0, 2.03, 28)
        _, wave = course_wave((-5.93, 5.93, -2.47, -0.02))
        source = label(SOURCE, 0, -3.17, 28)
        self.add(lesson, title, source)
        self.play(Create(wave), run_time=2.60, rate_func=linear)
        self.finish()


class S01Hook(SpokenScene):
    def construct(self):
        island, station = volcano_station()
        frame = panel(2.78, 0.04, 6.98, 5.18)
        chart, _ = course_wave((-0.21, 5.76, -1.48, 1.84))
        falling = chart.curve(monthly, 5, 9, color=TEAL, width=9, n=41)
        rising = chart.curve(monthly, 9, 12, color=TEAL, width=9, n=31)
        lead = Line(P(-3.28, 1.85), chart.pt(5, monthly(5)), color=TEAL, stroke_width=3)
        source = label(SOURCE, 2.78, -2.09, 28)
        question = question_card("Down in summer… back up?", y=-3.23, size=36)
        mauna = label("Mauna Loa, Hawaii", -3.71, -1.86, 32, weight=BOLD)
        measured = label("Measured since 1958", 2.80, 2.08, 36, weight=BOLD)
        month = ValueTracker(5)
        area = always_redraw(lambda: trace_fill(chart, 5, max(5.001, month.get_value())))
        self.add(island, station, frame, source, area)
        self.at("carbon dioxide in the air")
        self.play(Create(lead), Create(falling), month.animate.set_value(9),
                  run_time=2.52, rate_func=linear)
        self.at("pushes it back up")
        self.play(Create(rising), FadeIn(question), month.animate.set_value(12),
                  run_time=2.28, rate_func=linear)
        self.at("Hawaiian volcano")
        self.play(Indicate(station, color=TEAL, scale_factor=1.16), run_time=1.2)
        self.at("Mauna Loa")
        self.play(FadeIn(mauna), run_time=0.55)
        self.at("watched it happen")
        self.play(FadeIn(measured), run_time=1.24)
        self.finish()


class S02Ppm(SpokenScene):
    def construct(self):
        gray, teal, x, y = ppm_grid()
        grid = grid_picture(gray)
        colored = grid_picture(teal)
        edge = Square(side_length=5.59, color=GREY, stroke_width=3).move_to(grid)
        ppm = label("Parts per million", 3.22, 2.10, 39, weight=BOLD)
        inset = molecule_image(teal[y - 21:y + 41, x - 21:x + 41]).set_height(2.83).move_to(P(3.21, 0.20))
        ring = Square(side_length=0.41, color=TEAL, stroke_width=4).move_to(
            grid.get_corner(UL) + P((x + 10) * grid.width / 1000, -(y + 10) * grid.height / 1000))
        frame = SurroundingRectangle(inset, buff=0.08, color=TEAL, stroke_width=4)
        leader = Line(ring.get_right() + RIGHT * 0.08, frame.get_left() + LEFT * 0.08,
                      color=TEAL, stroke_width=3)
        fraction = VGroup(T("400 ppm =", 48, TEAL, weight=BOLD),
                          T("400 in every 1,000,000", 33), T("molecules of air", 32))
        fraction.arrange(DOWN, buff=0.24).move_to(P(3.22, -2.45))
        self.add(edge)
        self.play(FadeIn(grid), run_time=1.58)
        self.at("parts per million")
        self.play(FadeIn(ppm), run_time=0.66)
        self.at("400 parts per million means")
        self.play(FadeIn(colored), FadeIn(ring), FadeIn(fraction[0], shift=UP * 0.10), run_time=0.94)
        self.remove(grid)
        self.at("carbon dioxide molecules")
        self.play(Create(leader), GrowFromPoint(frame, ring.get_center()),
                  FadeIn(inset, target_position=ring.get_center()), run_time=1.9)
        self.at("in every million")
        self.play(FadeIn(VGroup(*fraction[1:])), run_time=1.14)
        self.at("only a tiny part")
        dimmed = teal[y - 21:y + 41, x - 21:x + 41].copy()
        dimmed[:] = (44, 55, 62)
        dimmed[21:41, 21:41] = (63, 184, 192)
        isolated = molecule_image(dimmed).set_height(inset.height).move_to(inset)
        lit = Square(side_length=20 / 62 * inset.width, color=TEAL, stroke_width=4).move_to(inset)
        self.play(FadeIn(isolated), Indicate(lit, color=TEAL, scale_factor=1.12), run_time=1.2)
        self.remove(inset)
        self.finish()


class S03Tub(SpokenScene):
    def construct(self):
        level = ValueTracker(392)
        tub, earth, tree, _, animal, log = yard_world(level)
        grid = grid_picture(ppm_grid()[1])
        self.add(grid)
        self.at("way to think about it")
        self.play(grid.animate.set_height(1.78).move_to(P(-4.70, 1.08)), run_time=1.78)
        self.at("Picture the air")
        self.play(FadeIn(VGroup(tub[0], tub[1])), run_time=0.66)
        self.play(grid.animate.set_height(0.35).move_to(P(-4.70, -1.33)), run_time=1.06)
        self.play(FadeOut(grid), FadeIn(tub[2]), FadeIn(tub[4]), run_time=0.75)
        self.at("marker on the side")
        self.play(FadeIn(tub[3]), run_time=0.24)
        self.play(level.animate.set_value(400), run_time=1.78)
        self.at("parts per million")
        self.play(FadeIn(tub[5]), FadeIn(model_tag()),
                  LaggedStart(FadeIn(earth), FadeIn(tree), FadeIn(animal), FadeIn(log), lag_ratio=0.18),
                  run_time=1.48)
        self.finish()


class S04Out(SpokenScene):
    def construct(self):
        level = ValueTracker(400)
        world, leaves = yard_scene(level)
        resting_leaves = leaves.copy()
        self.add(world, model_tag())
        drain = photo_arrow(13)
        photosynthesis = label("photosynthesis", 0.20, 2.69, 33, GREEN, weight=BOLD)
        sugar = VGroup(*[Square(side_length=0.26, color=GOLD, fill_color=GOLD, fill_opacity=0.82)
                         .move_to(P(x, y)) for x, y in [(-0.91, 0.38), (-0.32, 0.83), (0.27, 0.51)]])
        self.at("process drains the tub")
        self.play(show_flow(drain, 1.62), level.animate.set_value(397.8), run_time=1.62)
        self.at("Photosynthesis takes")
        self.play(FadeIn(photosynthesis), run_time=0.55)
        self.at("carbon dioxide out")
        self.play(passing_flow(drain, "#c6f3a6", 2.05), level.animate.set_value(396),
                  leaves.animate.set_fill("#7bac62"), run_time=2.05)
        self.at("oak in a Virginia yard")
        yard = label("Virginia yard", 3.93, -2.27, 31)
        self.play(FadeIn(yard), run_time=0.92)
        self.at("builds that carbon")
        self.play(LaggedStart(*[GrowFromCenter(cube) for cube in sugar], lag_ratio=0.50),
                  Transform(leaves, resting_leaves), run_time=2.05)
        self.finish()


class S05In(SpokenScene):
    def construct(self):
        level = ValueTracker(396)
        tub, earth, tree, _, animal, log = yard_world(level)
        self.add(tub, earth, tree, animal, log, model_tag())
        oak_flow, animal_flow = oak_respiration(), deer_respiration()
        resp = label("respiration", 2.78, 2.78, 31, ORANGE, weight=BOLD)
        sun = Circle(radius=0.29, color=YELLOW, fill_opacity=1).move_to(P(5.22, 1.43))
        moon = VGroup(Circle(radius=0.29, color=TEXT, fill_opacity=1).move_to(sun),
                      Circle(radius=0.255, stroke_width=0, fill_color=BG, fill_opacity=1)
                      .move_to(sun.get_center() + P(0.12, 0.09)))
        decomp = decomposition_arrow()
        decomp_text = label("decomposition", 3.86, 2.79, 32, BROWN, weight=BOLD)
        mushrooms = fungi()
        burner = furnace()
        burn = flow_path([(5.25, -0.12), (5.06, 2.53), (-0.47, 2.68), (-2.97, 2.14)], RED, 12)
        burn_text = label("burning", 4.34, 2.80, 32, RED, weight=BOLD)
        sea = panel(3.45, -1.75, 5.64, 1.80, OCEAN_BLUE, "#284e70")
        surface = Line(P(0.80, -1.17), P(6.10, -1.17), color=WATER_BLUE, stroke_width=4)
        ocean_text = label("ocean", 3.38, -1.82, 34, TEXT, weight=BOLD)
        ocean_in = flow_path([(0.87, -0.62), (-0.97, -0.37), (-1.89, 0.13), (-2.96, 0.15)], OCEAN_BLUE, 12)
        ocean_out = flow_path([(-2.96, -0.40), (-1.78, -0.40), (-0.87, -0.84), (0.90, -0.87)], OCEAN_BLUE, 12)
        self.at("Other processes fill it")
        self.play(level.animate.set_value(397.3), run_time=1.85)
        self.at("oak and the deer", lead=0.5)
        self.play(show_flow(oak_flow, 0.74), show_flow(animal_flow, 0.88), run_time=0.88)
        self.at("both respire")
        self.play(FadeIn(resp), run_time=0.44)
        self.at("day and night")
        self.play(Succession(FadeIn(sun, run_time=0.42), swap(sun, moon, run_time=1.03)),
                  level.animate.set_value(400), run_time=1.45)
        self.play(FadeOut(VGroup(*oak_flow, *animal_flow, resp, moon)), run_time=0.45)
        self.at("Decomposers in the rotting")
        self.play(FadeIn(mushrooms), show_flow(decomp, 1.22), run_time=1.22)
        self.at("log do too")
        self.play(FadeIn(decomp_text), level.animate.set_value(402), run_time=1.24)
        self.play(FadeOut(VGroup(*decomp, decomp_text, mushrooms, log)), run_time=0.34)
        self.at("Burning fuel adds", lead=0.42)
        self.play(FadeIn(burner), show_flow(burn, 0.82), level.animate.set_value(404), run_time=0.82)
        self.play(FadeIn(burn_text), run_time=0.27)
        self.at("and the ocean", lead=0.48)
        self.play(FadeOut(VGroup(*burn, burn_text, burner, tree, animal, earth)), run_time=0.39)
        self.at("the ocean takes")
        self.play(FadeIn(VGroup(sea, surface)), FadeIn(ocean_text),
                  show_flow(ocean_out, 1.15), level.animate.set_value(403), run_time=1.15)
        self.at("gives some back")
        self.play(show_flow(ocean_in, 0.96), level.animate.set_value(404), run_time=0.96)
        self.finish()


class S06Rule(SpokenScene):
    def construct(self):
        level = ValueTracker(404)
        self.add(air_tub(level), model_tag())

        def lanes(in_width, out_width):
            def shaft(x0, x1, y, thickness, color):
                sign = np.sign(x1 - x0)
                shoulder = x1 - sign * 0.54
                return Polygon(P(x0, y - thickness / 2), P(shoulder, y - thickness / 2),
                               P(shoulder, y - thickness * 0.91), P(x1, y),
                               P(shoulder, y + thickness * 0.91), P(shoulder, y + thickness / 2),
                               P(x0, y + thickness / 2), fill_color=color, fill_opacity=1,
                               stroke_width=0)
            return (shaft(5.94, -2.96, 1.16, in_width, ORANGE),
                    shaft(-2.96, 5.94, -0.70, out_width, GREEN))

        incoming, outgoing = lanes(0.48, 0.48)
        big_in, small_out = lanes(0.89, 0.25)
        small_in, big_out = lanes(0.25, 0.89)
        rise = label("in > out   ·   level rises", 1.67, 2.82, 43, weight=BOLD)
        fall = label("out > in   ·   level falls", 1.67, 2.82, 43, weight=BOLD)
        incoming_label = label("in", 4.35, 1.96, 34, ORANGE, weight=BOLD)
        outgoing_label = label("out", 4.35, -1.63, 34, GREEN, weight=BOLD)
        self.at("Now the rule")
        self.play(GrowFromPoint(incoming, P(5.94, 1.16)), GrowFromPoint(outgoing, P(-2.96, -0.70)),
                  run_time=1.31)
        self.play(FadeIn(incoming_label), FadeIn(outgoing_label), run_time=0.53)
        self.at("level goes up")
        self.play(Transform(incoming, big_in), Transform(outgoing, small_out), FadeIn(rise),
                  level.animate.set_value(409), run_time=2.57)
        self.at("goes down only")
        self.play(Transform(incoming, small_in), Transform(outgoing, big_out),
                  swap(rise, fall, 0.86), level.animate.set_value(401), run_time=2.85)
        self.finish()


class S07Summer(SpokenScene):
    def construct(self):
        level = ValueTracker(401)
        world, leaves = yard_scene(level, leafy=False)
        names, cursor, time = month_strip(("Apr", "May", "Jun", "Jul", "Aug"))
        photo, resp, decomp = photo_arrow(5), oak_respiration(5), decomposition_arrow(5)
        fulcrum = balance(0)
        self.add(world, model_tag(), names, cursor)
        self.at("Watch one year")
        self.play(show_flow(photo, 1.50), run_time=1.50)
        self.at("In spring")
        self.play(LaggedStart(*[GrowFromPoint(leaf, P(-0.4, -0.18)) for leaf in leaves],
                              lag_ratio=0.27), run_time=1.91)
        self.at("photosynthesis speeds up")
        self.play(Transform(VGroup(*photo), photo_arrow(28)), run_time=1.47)
        self.at("oak still respires")
        self.play(show_flow(resp, 0.90), run_time=0.90)
        self.at("log still rots")
        self.play(show_flow(decomp, 1.07), run_time=1.07)
        self.play(Transform(VGroup(*resp), oak_respiration(11)),
                  Transform(VGroup(*decomp), decomposition_arrow(10)), run_time=0.70)
        self.at("out beats in")
        self.play(FadeIn(fulcrum), run_time=0.38)
        self.play(Transform(fulcrum, balance(-0.29)), run_time=0.68)
        self.at("tub's level falls")
        self.play(level.animate.set_value(393), time.animate.set_value(6.07),
                  run_time=2.70, rate_func=linear)
        self.finish()


class S08Fall(SpokenScene):
    def construct(self):
        level = ValueTracker(393)
        world, leaves = yard_scene(level)
        photo, resp, decomp = photo_arrow(28), oak_respiration(11), decomposition_arrow(10)
        fulcrum = balance(-0.29)
        names, cursor, time = month_strip(("Oct", "Nov", "Dec", "Jan", "Feb", "Mar", "Apr"))
        self.add(world, model_tag(), names, cursor, photo, resp, decomp, fulcrum)
        self.at("In fall")
        self.play(Transform(photo, photo_arrow(4)), run_time=1.81)
        self.at("oak drops its leaves")
        fallen = VGroup(*[leaf.copy().stretch_to_fit_width(0.54).stretch_to_fit_height(0.19)
                          .rotate(angle).set_fill(BROWN, 1).set_stroke("#bf995f", 2)
                          .move_to(P(x, y))
                          for leaf, x, y, angle in zip(leaves, [4.15, 4.51, 4.85, 5.14, 5.36],
                                                      [-1.24, -1.28, -1.23, -1.28, -1.21],
                                                      [-0.17, 0.17, -0.24, 0.30, -0.20])])
        self.play(LaggedStart(*[Transform(a, b, path_arc=-0.42) for a, b in zip(leaves, fallen)],
                              lag_ratio=0.20), run_time=2.32)
        self.at("Respiration and decomposition")
        self.play(Transform(resp, oak_respiration(8)), Transform(decomp, decomposition_arrow(7)), run_time=0.78)
        self.play(passing_flow(resp, "#ffd29c", 1.85), passing_flow(decomp, "#e5bc8d", 1.85))
        self.at("beats out")
        self.play(Transform(fulcrum, balance(0.29)), run_time=0.74)
        self.at("level rises through")
        self.play(level.animate.set_value(407), time.animate.set_value(6.07),
                  run_time=3.05, rate_func=linear)
        self.finish()


class S09Record(SpokenScene):
    def construct(self):
        _, tub, tag, chart_frame, chart, curve, dots = data_world()
        self.add(tub, tag)
        time = ValueTracker(1)
        cursor = chart.dot(time.get_value, lambda: monthly(time.get_value()), color=GOLD, ring=TEXT).set_z_index(4)
        note = label("Measures the air, not each flow", 2.01, -3.20, 30)
        may = label(f"May 2025: {monthly(5):.2f} ppm", 2.20, 1.66, 32, GOLD, weight=BOLD)
        self.at("Real air shows")
        self.play(FadeIn(chart_frame, shift=LEFT * 0.12), run_time=1.55)
        self.at("line beside the tub")
        shade = chart_frame[0]
        self.play(Create(curve), LaggedStart(*[GrowFromCenter(dot) for dot in dots], lag_ratio=0.52),
                  shade.animate.set_fill("#3e515d"), run_time=4.30, rate_func=linear)
        self.at("station measures the air")
        self.play(FadeIn(note), shade.animate.set_fill("#4b6270"), run_time=1.1)
        self.at("highest month is May")
        time.set_value(5)
        self.play(FadeIn(cursor), FadeIn(may), run_time=1.05)
        self.at("the level falls all summer")
        self.play(time.animate.set_value(8), FadeOut(may), FadeOut(note),
                  shade.animate.set_fill("#303c49"), run_time=2.46, rate_func=linear)
        self.play(FadeOut(cursor), run_time=0.23)
        self.finish()


class S10Predict(SpokenScene):
    def construct(self):
        _, tub, tag, chart_frame, chart, curve, dots = data_world()
        self.add(tub, tag, chart_frame, curve, dots)
        focus = drop_segment(chart)
        self.at("From July to August")
        self.play(Create(focus), run_time=1.76, rate_func=linear)
        self.at("monthly average dropped")
        self.play(FadeIn(drop_note()), run_time=1.35)
        self.at("is August the lowest")
        question = question_card(PREDICTION, **QUESTION_CARD)
        self.play(FadeIn(question), run_time=0.87)
        self.at("Pause and decide")
        self.play(FadeIn(august_focus(chart)), run_time=1.22)
        self.finish()


class S11Pause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(prediction_backdrop(), question_card(PREDICTION, **QUESTION_CARD))
        ring, run = countdown(5, center=P(6.06, -3.10), radius=0.51)
        ring[0].set_stroke(width=21)
        ring[1].add_updater(lambda arc: arc.set_stroke(width=27))
        self.add(ring)
        self.play(run)


class S12Reveal(SpokenScene):
    def construct(self):
        level, tub, tag, chart_frame, chart, curve, dots = data_world()
        focus, drop = drop_segment(chart), drop_note()
        question = question_card(PREDICTION, **QUESTION_CARD)
        august = august_focus(chart)
        self.add(tub, tag, chart_frame, curve, dots, focus, drop, question, august)
        time = ValueTracker(8)
        cursor = chart.dot(time.get_value, lambda: monthly(time.get_value()), color=GOLD, ring=TEXT).set_z_index(4)
        september = label(f"September 2025: {monthly(9):.2f} ppm (lowest)", 2.00, 1.66, 31, GOLD, weight=BOLD)
        october = label(f"October: {monthly(10):.2f} ppm", 2.00, 1.66, 31, GOLD, weight=BOLD)
        self.play(FadeOut(question), FadeOut(drop), FadeOut(focus), FadeOut(august), FadeIn(cursor), run_time=0.82)
        self.at("average kept falling")
        self.play(time.animate.set_value(9), Create(record_curve(chart, 8, 9)),
                  run_time=1.43, rate_func=linear)
        self.add(record_dot(chart, 9))
        self.at("into September", lead=0)
        self.play(FadeIn(september), run_time=0.45)
        self.at("In October")
        self.play(time.animate(rate_func=linear).set_value(10),
                  Create(record_curve(chart, 9, 10), rate_func=linear),
                  swap(september, october, 1.12), run_time=1.22)
        self.add(record_dot(chart, 10))
        self.at("higher again", lead=0)
        for month in (11, 12):
            self.play(Create(record_curve(chart, month - 1, month), run_time=0.43, rate_func=linear))
            self.play(GrowFromCenter(record_dot(chart, month), run_time=0.20))
        self.at("tub keeps draining")
        balance_center = (-4.70, 1.11)
        fulcrum = balance(-0.24, center=balance_center, width=2.18)
        model = label("Model (schematic): level stops falling when out no longer beats in",
                      -0.80, -3.23, 28)
        self.play(level.animate.set_value(396), run_time=1.28, rate_func=rush_from)
        self.play(FadeIn(fulcrum), level.animate.set_value(393), run_time=0.66)
        self.at("the bottom comes")
        self.play(Transform(fulcrum, balance(0, center=balance_center, width=2.18)),
                  swap(tag, model, 0.62), run_time=0.73)
        self.play(Transform(fulcrum, balance(0.24, center=balance_center, width=2.18)),
                  level.animate.set_value(396), run_time=1.25)
        self.finish()


class S13Climb(SpokenScene):
    def construct(self):
        level = ValueTracker(MAY_1958)
        self.add(air_tub(level, **LONG), model_tag())
        ground = panel(2.02, -1.08, 8.42, 1.90, "#998164", "#5a493a")
        seam = Polygon(P(-1.86, -0.74), P(-0.22, -0.64), P(1.37, -0.99), P(2.84, -0.78),
                       P(5.96, -1.16), P(5.96, -1.48), P(2.78, -1.27), P(1.26, -1.45),
                       P(-0.26, -1.09), P(-1.86, -1.19), color="#8e7f76",
                       fill_color="#26272d", fill_opacity=1, stroke_width=3)
        coal = label("Old carbon", 0.04, -1.70, 31, weight=BOLD)
        burner = furnace(x=3.25, y=-0.12)
        burn = flow_path([(3.28, 1.69), (2.52, 2.81), (-1.60, 2.64), (-2.96, 1.67)], RED, 8)
        wider = flow_path([(3.28, 1.69), (2.52, 2.81), (-1.60, 2.64), (-2.96, 1.67)], RED, 22)
        timeline = Plot((-1.79, 5.78, -2.62, -2.56), (1958, 2025), (0, 1),
                        xticks=[1958, 1980, 2000, 2025], size=28, color=TEXT)
        decade = ValueTracker(1958)
        level.add_updater(lambda m: m.set_value(np.interp(decade.get_value(), YEARS, MAYS)))
        self.add(decade, level)
        cursor = always_redraw(lambda: Dot(timeline.pt(decade.get_value(), 0), color=TEAL, radius=0.11))
        fulcrum = balance(0, center=(0.45, 0.84), width=2.15)
        self.at("step back to many")
        self.play(FadeIn(ground), Create(timeline), FadeIn(cursor), run_time=1.71)
        self.at("Burning coal")
        self.play(FadeIn(burner), show_flow(burn, 1.84), run_time=1.84)
        self.at("old carbon from")
        self.play(FadeIn(seam), FadeIn(coal), run_time=1.41)
        self.at("Each year")
        self.play(FadeIn(fulcrum), run_time=0.45)
        self.play(Transform(VGroup(*burn), wider), Transform(fulcrum, balance(0.15, center=(0.45, 0.84), width=2.15)),
                  decade.animate.set_value(2025), run_time=2.62, rate_func=linear)
        self.finish()


class S14Same(SpokenScene):
    def construct(self):
        level = ValueTracker(monthly(5))
        self.add(air_tub(level, **LONG), model_tag())
        frame = panel(1.98, 0.38, 9.04, 5.98)
        plot, bracket, first, last, first_text, last_text = comparison_plot((-1.36, 5.46, -2.04, 1.65))
        title = label("Same month: the climb", 1.94, 2.87, 36, weight=BOLD)
        scope = label("Every May, 1958 to 2025  ·  CO₂ (ppm)", 1.72, -3.12, 30)
        y_may = plot.pt(2025, monthly(5))[1]
        y_sep = plot.pt(2025, monthly(9))[1]
        x_2025 = plot.x1
        swing_x = x_2025 + 0.41
        swing = VMobject(stroke_color=GREY, stroke_width=5).set_points_as_corners(
            [P(x_2025 + 0.08, y_may), P(swing_x, y_may),
             P(swing_x, y_sep), P(x_2025 + 0.08, y_sep)]
        )
        sep = Dot(plot.pt(2025, monthly(9)), color=GREY, radius=0.09).set_z_index(1)
        zoom_note = label("2025 yearly swing", 4.2, -1.05, 33, weight=BOLD)
        zoom_values = label(f"May {monthly(5):.2f}  →  Sep {monthly(9):.2f}", 3.85, -1.58, 28)
        zoom_labels = VGroup(zoom_note, zoom_values)
        leader = Line(P(5.3, -0.8), sep.get_bottom() + DOWN * 0.03,
                      color=GREY, stroke_width=2.5)
        self.at("whole record climbs")
        self.play(FadeIn(frame), FadeIn(plot), FadeIn(scope), run_time=1.61)
        self.at("see the climb")
        self.play(FadeIn(first), FadeIn(first_text), run_time=0.77)
        self.at("compare the same month")
        self.play(Create(bracket), run_time=2.14, rate_func=linear)
        self.at("May with May")
        self.play(FadeIn(last), FadeIn(last_text), FadeIn(title), run_time=0.89)
        self.at("May against September")
        self.play(Create(swing), GrowFromCenter(sep), FadeIn(zoom_note), run_time=1.12)
        self.play(FadeIn(zoom_values), Create(leader), run_time=0.64)
        self.finish()


class S15Recap(SpokenScene):
    def construct(self):
        level = ValueTracker(monthly(5))
        tub = air_tub(level, cx=0, width=2.52, **LONG)
        tag = label("schematic", 0, -3.17, 28)
        panes = TwoPanel("Yearly swing", "Long climb", top=2.89, bottom=-2.72, gap=2.96, width=13.0)
        for frame in (panes.left_frame, panes.right_frame):
            frame.set_fill("#303c49", 1)
        panes.right_head.set_color(TEAL)
        data, curve, dots = record_panel((-5.48, -2.10, -1.15, 1.61), compact=True)
        comparison, bracket, first, last, old, new = comparison_plot((2.48, 6.10, -1.43, 1.61), compact=True)
        source = label("data: NOAA and Scripps,\nMauna Loa", -4.10, -3.27, 28)
        plants = label("Plants: out beats in,\nthen in beats out", -4.1, -2.24, 28, TEXT, weight=BOLD)
        fuel = label("Mostly burning:\na little more in each year", 3.98, -2.22, 28, RED, weight=BOLD)
        self.add(tub, tag)
        self.at("One tub")
        self.play(FadeIn(panes), FadeIn(data), FadeIn(comparison), run_time=1.70)
        self.at("yearly swing comes from")
        self.play(Create(curve), LaggedStart(*[GrowFromCenter(dot) for dot in dots], lag_ratio=0.40),
                  FadeIn(source), run_time=3.26, rate_func=linear)
        self.at("then less")
        self.play(FadeIn(plants), run_time=0.83)
        self.at("long climb comes", lead=0.42)
        self.play(Create(bracket), FadeIn(first), FadeIn(last), FadeIn(old), FadeIn(new), run_time=1.10)
        self.at("mostly from burning")
        self.play(FadeIn(fuel), run_time=0.68)
        self.finish()


class S16End(EndCard):
    LINE = "The level moves only when in and out are unequal."
