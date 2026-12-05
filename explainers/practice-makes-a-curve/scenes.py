"""Overhead tracing activity for Practice Makes a Curve.

Color map: slate tabletop, white master paper and vellum, tan tape, charcoal
track walls, teal start, gold finish, blue practice traces and graph, amber
elapsed time, coral wall contacts, purple usually-used hand. Ink on paper uses
darker shades of the same concept colors.
"""

import numpy as np

from bp_parts import *
from bp_style import EndCard


PAPER = "#FAF8F0"
PAPER_EDGE = "#B9C7CE"
INK = "#202B38"
TAN = "#DDB77B"
AMBER = "#FFBD62"
PURPLE = "#A888E0"
BLUE_INK = "#116783"
TEAL_INK = "#15616A"
AMBER_INK = "#855317"
CORAL_INK = "#AB3930"
PURPLE_INK = "#6845A2"
AXIS_INK = "#52646D"

# The worked example in the lesson, in seconds. Alternate schematic curves
# rearrange the example's times, reflect their drops, or repeat a sample time.
TIMES = (28, 19, 15, 16, 13, 12)
EARLY = tuple(sorted(TIMES, reverse=True))
LATER = tuple(EARLY[0] + EARLY[-1] - t for t in reversed(EARLY))
FLAT = TIMES[:3] + (TIMES[2], TIMES[2], TIMES[-1])

CORNERS = (
    (-4.83, -0.58), (-2.67, -0.58), (-0.05, 0.91),
    (2.57, -0.92), (4.83, -0.92),
)
NEW_CORNERS = (
    ((-4.83, -0.58), (-2.04, -0.58), (0.33, 0.38), (2.91, -0.92), (4.83, -0.92)),
    ((-4.83, -0.58), (-3.26, -0.58), (-0.93, 0.56), (1.78, -0.92), (4.83, -0.92)),
    ((-4.83, -0.58), (-3.0, -0.58), (-0.22, 0.06), (1.93, -0.92), (4.83, -0.92)),
)
HALF_WIDTH = 0.37
FULL_CENTER = np.array([0., -0.25, 0.])
METRICS_CENTER = np.array([0., -0.42, 0.])
PAIR_CENTER = np.array([-3.36, -0.48, 0.])
PAIR_SCALE = 0.49


def at_xy(x, y):
    return np.array([x, y, 0.])


def text_at(s, x, y, size=30, color=TEXT, **kwargs):
    return T(s, size, color, **kwargs).move_to(at_xy(x, y))


def stroke(points, color, width, opacity=1):
    return VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity).set_points_as_corners(points)


def wall_edges(corners):
    """Parallel walls, joined by miters to retain a constant track width."""
    points = np.asarray(corners, dtype=float)
    segments = np.diff(points, axis=0)
    unit = segments / np.linalg.norm(segments, axis=1)[:, None]
    normals = np.column_stack((-unit[:, 1], unit[:, 0]))
    middle = (normals[:-1] + normals[1:]) / (1 + (normals[:-1] * normals[1:]).sum(axis=1)[:, None])
    offsets = HALF_WIDTH * np.vstack([normals[0], middle, normals[-1]])
    return points + offsets, points - offsets


def paper_layers(width, height, center, color=PAPER):
    shadow = Rectangle(width=width, height=height, stroke_width=0,
                       fill_color="#080C12", fill_opacity=0.76).move_to(center + at_xy(0.09, -0.09))
    sheet = Rectangle(width=width, height=height, stroke_color=PAPER_EDGE, stroke_width=1.3,
                      fill_color=color, fill_opacity=1).move_to(center)
    return VGroup(shadow, sheet)


def tabletop(center=FULL_CENTER, scale=1, corners=CORNERS, taped=True, overlay=True,
             labels=False, height=5.28, reveal=True):
    """Master sheet and equipment coordinates shared by all tracing scenes."""
    width = 11.72
    to_scene = lambda p: center + scale * at_xy(*p)
    paper = paper_layers(width * scale, height * scale, center)
    tapes = VGroup()
    for x, y, angle in [(-5.17, 1, -0.61), (5.17, 1, 0.61),
                        (-5.17, -1, 0.61), (5.17, -1, -0.61)]:
        tape = RoundedRectangle(width=1.03 * scale, height=0.37 * scale,
                                corner_radius=0.035 * scale, stroke_width=0,
                                fill_color=TAN, fill_opacity=0.96)
        tapes.add(tape.rotate(angle).move_to(to_scene((x, y * (height / 2 - 0.60)))))
    edges = wall_edges(corners)
    walls = VGroup(*[stroke([to_scene(p) for p in edge], INK, 5.8 * scale) for edge in edges])
    start = Circle(radius=0.25 * scale, stroke_color=TEAL_INK, stroke_width=2.6 * scale,
                   fill_color=TEAL, fill_opacity=0.82).move_to(to_scene(corners[0]))
    star = Star(n=5, outer_radius=0.30 * scale, inner_radius=0.14 * scale,
                stroke_color=AMBER_INK, stroke_width=2.5 * scale,
                fill_color=GOLD, fill_opacity=1).move_to(to_scene(corners[-1]))
    marks = VGroup(start, star)
    names = VGroup()
    if labels:
        names.add(place_label(T("START", 28, TEAL_INK, weight=BOLD), start, dirs=(UP,), buff=0.36),
                  place_label(T("FINISH", 28, AMBER_INK, weight=BOLD), star, dirs=(UP,), buff=0.36))
    vellum = Rectangle(width=(width - 0.18) * scale, height=(height - 0.18) * scale,
                       stroke_color="#8DA9B7", stroke_width=1.1, stroke_opacity=0.76,
                       fill_color="#FFFFFF", fill_opacity=0.15).move_to(center)
    world = VGroup(paper)
    if reveal:
        world.add(walls, marks)
    if overlay:
        world.add(vellum)
    if taped:
        world.add(tapes)
    world.add(names)
    world.walls, world.marks, world.vellum, world.tapes = walls, marks, vellum, tapes
    world.start, world.star, world.names = start, star, names
    world.project, world.edges, world.corners = to_scene, edges, corners
    return world


def sample_trace(world, contacts=(), rush=False, wobble=0.055):
    """Polyline between the walls with optional exact contacts or corner cuts."""
    upper, lower = world.edges
    corners = np.asarray(world.corners)
    start, finish = corners[0, 0], corners[-1, 0]
    anchors = tuple(x for x, side in contacts)
    xs = np.unique(np.r_[np.linspace(start, finish, 150), corners[:, 0],
                         upper[:, 0], lower[:, 0], anchors])
    xs = xs[(xs >= start) & (xs <= finish)]
    mid = np.interp(xs, corners[:, 0], corners[:, 1])
    top = np.interp(xs, upper[:, 0], upper[:, 1])
    bottom = np.interp(xs, lower[:, 0], lower[:, 1])
    fraction = (xs - start) / (finish - start)
    ys = mid + wobble * np.sin(24 * fraction) * np.sin(PI * fraction)
    for x, side in contacts:
        weight = np.maximum(1 - abs(xs - x) / 0.70, 0)
        wall = top if side > 0 else bottom
        target = wall if not rush else wall + side * 0.22
        ys = (1 - weight) * ys + weight * target
    return np.array([world.project((x, y)) for x, y in zip(xs, ys)])


def crayon(color=BLUE, dark=BLUE_INK, scale=1):
    tip = Polygon(ORIGIN, at_xy(0.28, 0.13), at_xy(0.28, -0.13),
                  stroke_width=0, fill_color=dark, fill_opacity=1)
    barrel = RoundedRectangle(width=1.06, height=0.30, corner_radius=0.045,
                              stroke_color=dark, stroke_width=2, fill_color=color, fill_opacity=1)
    barrel.move_to(at_xy(0.79, 0))
    wrapper = Rectangle(width=0.65, height=0.26, stroke_width=0,
                        fill_color=dark, fill_opacity=0.72).move_to(at_xy(0.79, 0))
    stripes = VGroup(*[Line(at_xy(x, -0.10), at_xy(x, 0.10), color=color, stroke_width=2)
                       for x in (0.51, 1.07)])
    return VGroup(tip, barrel, wrapper, stripes).rotate(-2.04, about_point=ORIGIN).scale(scale * 0.84, about_point=ORIGIN)


def trace_run(world, color=BLUE, dark=BLUE_INK, scale=1, contacts=(), rush=False, wobble=0.055,
              initial=0):
    """A pencil tip and newly drawn ink indexed by the same track-distance fraction."""
    points = sample_trace(world, contacts, rush, wobble)
    lengths = np.r_[0, np.cumsum(np.linalg.norm(np.diff(points, axis=0), axis=1))]
    distances = lengths / lengths[-1]
    progress = ValueTracker(initial)
    tool = crayon(color, dark, scale)
    ink = VMobject(stroke_color=dark, stroke_width=5 * scale)

    def tip(progress_value):
        return np.array([np.interp(progress_value, distances, points[:, i]) for i in range(3)])

    def draw(mob):
        p = progress.get_value()
        if p > 1e-6:
            mob.set_points_as_corners([*points[distances < p], tip(p)])

    ink.add_updater(draw, call_updater=True)
    tool.add_updater(lambda mob: mob.shift(tip(progress.get_value()) - mob[0].get_vertices()[0]),
                     call_updater=True)
    if rush:
        # Compare the trace to each wall and locate every intersection, including re-entry.
        events = []
        for edge in world.edges:
            projected = np.array([world.project(point) for point in edge])
            gap = points[:, 1] - np.interp(points[:, 0], projected[:, 0], projected[:, 1])
            for i in np.flatnonzero((gap[:-1] > 0) != (gap[1:] > 0)):
                f = gap[i] / (gap[i] - gap[i + 1])
                distance = distances[i] + f * (distances[i + 1] - distances[i])
                events.append((distance, tip(distance)))
        events.sort(key=lambda event: event[0])
        hits, hit_points = map(list, zip(*events))
    else:
        hit_points = [points[np.argmin(abs(points[:, 0] - world.project((x, 0))[0]))] for x, _ in contacts]
        hits = [float(np.interp(point[0], points[:, 0], distances)) for point in hit_points]
    return progress, ink, tool, hits, hit_points


def trace_focus(target, color):
    return Circle(radius=0.87, stroke_width=0, fill_color=color, fill_opacity=0.48).move_to(
        target.get_center() + DOWN * 0.31)


def track_tint(world, color, opacity):
    edges = [*world.edges[0], *reversed(world.edges[1])]
    return Polygon(*[world.project(point) for point in edges], stroke_width=0,
                   fill_color=color, fill_opacity=opacity)


def timer_ring(center, progress, radius=0.43, dark=False):
    base = Circle(radius=radius, stroke_color=AXIS_INK if dark else GREY,
                  stroke_width=3, stroke_opacity=0.56).move_to(center)
    arc = always_redraw(lambda: Arc(radius=radius, start_angle=PI / 2,
                                    angle=-TAU * max(0.001, min(0.999, progress.get_value())),
                                    arc_center=center, stroke_color=AMBER_INK if dark else AMBER,
                                    stroke_width=6))
    return VGroup(base, arc)


def hook_world(progress):
    world = tabletop(labels=True)
    path = sample_trace(world, wobble=0.10)
    fraction = np.linspace(0, 1, len(path))

    def tip():
        return np.array([np.interp(progress.get_value(), fraction, path[:, i]) for i in range(3)])

    ink = always_redraw(lambda: stroke(
        [*path[fraction < progress.get_value()], tip(), tip() + RIGHT * 0.0001], BLUE_INK, 5))
    return world, ink, tip


def prediction(right_index=1, timer_value=0.32):
    panels = TwoPanel("one taped track", "new track each try", colors=(TEAL, AMBER),
                      top=1.56, bottom=-2.65, gap=0.40, width=12.72, size=34)
    left_center = panels.area("left")[0] + UP * 0.17
    right_center = panels.area("right")[0] + UP * 0.17
    left = tabletop(left_center, 0.46, height=4.72)
    right = tabletop(right_center, 0.46, corners=NEW_CORNERS[right_index], taped=False, height=4.72)
    timer = ValueTracker(timer_value)
    ring = timer_ring(at_xy(right_center[0], -2.27), timer, radius=0.24)
    question = question_card("New track: proof of practice?", ("Yes", "No"),
                             y=3.04, color=TEXT, size=43, chip_size=29)
    question.question.set_x(0)
    question.chips.move_to(at_xy(0, 2.20))
    choice_ground = RoundedRectangle(width=5.7, height=0.65, corner_radius=0.14,
                                     stroke_width=0, fill_color="#394A5E", fill_opacity=1)
    question.add_to_back(choice_ground.move_to(at_xy(0, 2.20)))
    question.choice_ground = choice_ground
    return panels, left, right, timer, ring, question


def timer_and_touches(seconds, touches, ring_progress):
    ring = timer_ring(at_xy(-3.88, 2.72), ring_progress)
    time_box = Readout([("seconds", seconds.get_value, "{:4.1f}", AMBER)],
                       at=at_xy(-1.05, 2.72), size=30, widest=[15.0], color=AMBER)
    touch_box = Readout([("wall touches", touches.get_value, "{:.0f}", RED)],
                        at=at_xy(3.88, 2.72), size=30, widest=[9], color=RED)
    return ring, time_box, touch_box


def slip_pips(points, scale=1):
    return VGroup(*[Dot(p, radius=0.09 * scale, color=CORAL_INK,
                         stroke_color=PAPER, stroke_width=1.9) for p in points])


def sheet_stack():
    """Six offset traced sheets, ready to fan out before plotting."""
    stack = VGroup()
    for index in range(6):
        center = at_xy(-5.61 + 0.028 * index, 2.51 + 0.052 * index)
        page = Rectangle(width=1.24, height=0.70, stroke_color=PAPER_EDGE, stroke_width=1.6,
                         fill_color=PAPER, fill_opacity=1).move_to(center)
        mini = [center + at_xy(0.111 * x, -0.17 + 0.09 * y) for x, y in CORNERS]
        stack.add(VGroup(page, stroke(mini, BLUE_INK, 2.5)))
    return stack


def graph_paper(compact=False):
    if compact:
        return paper_layers(6.16, 5.36, at_xy(3.38, -0.15))
    return paper_layers(11.72, 5.70, at_xy(0, -0.08))


def practice_plot(compact=False):
    """Shared plot coordinates through the shape, transfer, and scope beats."""
    if compact:
        box = (0.97, 6.14, -1.64, 1.66)
        domain = (0.62, 8.10)
        x_label = ""
    else:
        box = (-4.49, 5.14, -1.95, 2.03)
        domain = (0.60, 6.24)
        x_label = "Tries 1 to 6"
    plot = Plot(box, xr=domain, yr=(0, 30), xticks=range(1, 7),
                yticks=(0, 5, 10, 15, 20, 25, 30),
                xlabel=x_label, ylabel="seconds", color=AXIS_INK, size=28, label_size=29)
    plot.axes[0].set_color(BLUE_INK)
    plot.axes[1].set_color(AMBER_INK)
    plot.ylabel.set_color(AMBER_INK).shift(RIGHT * 0.27 + UP * 0.075)
    if plot.xlabel is not None:
        plot.xlabel.set_color(BLUE_INK)
    return plot


def plot_series(plot, values=TIMES):
    """Join the six observed or schematic data points in try order."""
    xs = range(1, len(values) + 1)
    route = plot.curve(lambda x: np.interp(x, xs, values), x0=1, x1=len(values),
                       color=BLUE_INK, width=5.5, n=len(values))
    dots = VGroup(*[Dot(plot.pt(x, y), radius=0.083, color=BLUE_INK) for x, y in zip(xs, values)])
    return route, dots


def plot_guide(plot, tracker, width=0.74):
    """Tint the current try column to connect its position with the time above."""
    height = plot.y1 - plot.y0 - 0.18
    return always_redraw(lambda: Rectangle(
        width=width, height=height, stroke_width=0, fill_color=BLUE_INK, fill_opacity=0.22,
    ).move_to(at_xy(max(plot.x0 + width / 2 + 0.13, plot.pt(tracker.get_value(), 0)[0]),
                    plot.y0 + 0.10 + height / 2)).set_z_index(0))


def plot_fill(plot, values, tries, color=BLUE_INK):
    """A translucent area behind the part of the curve being discussed."""
    points = [plot.pt(x, time) for x, time in zip(tries, values)]
    return Polygon(points[0] * [1, 0, 1] + UP * (plot.y0 + 0.10), *points,
                   points[-1] * [1, 0, 1] + UP * (plot.y0 + 0.10),
                   stroke_width=0, fill_color=color, fill_opacity=0.20)


def practice_label(s):
    return text_at(s, 3.65, 2.39, 33, BLUE_INK, weight=BOLD)


def paired_world():
    table = tabletop(PAIR_CENTER, PAIR_SCALE)
    graph = graph_paper(compact=True)
    plot = practice_plot(compact=True)
    curve, dots = plot_series(plot)
    return table, graph, plot, curve, dots


def separate_slot(plot):
    x = plot.pt(7.30, 0)[0]
    marker = text_at("?", x, -1.99, 36, PURPLE_INK, weight=BOLD)
    label = text_at("usually-used try", 4.98, -2.56, 28, PURPLE_INK)
    return VGroup(marker, label)


def paired_measurements():
    time = Readout([("seconds", lambda: "—", "{}", AMBER)],
                   at=at_xy(-3.36, -2.28), size=28, pad=0.19, color=AMBER)
    wall = Readout([("wall touches", lambda: "—", "{}", RED)],
                   at=at_xy(-3.36, -3.03), size=28, pad=0.19, color=RED)
    return time, wall


class S00Hook(SpokenScene):
    def construct(self):
        progress = ValueTracker(0.002)
        world, ink, tip = hook_world(progress)
        tool = crayon()
        tool.shift(tip() + at_xy(-1.33, 0.96))
        timer = ValueTracker(0.04)
        ring = timer_ring(at_xy(4.16, 1.36), timer, dark=True)
        world[0][1].set_fill("#DCE5E8")
        sheen = world.vellum.copy().set_fill(PAPER, opacity=0.34)
        self.add(world, scope_tag(size=28))
        self.at("why can")
        self.play(tool.animate.shift(at_xy(1.33, -0.96)),
                  FadeIn(sheen, shift=at_xy(-0.13, 0.09), remover=True),
                  world[0][1].animate.set_fill(PAPER), run_time=3.20)
        self.at("put a crayon")
        self.add(ink)
        follow = lambda m: m.shift(tip() - m[0].get_vertices()[0])
        tool.add_updater(follow)
        focus = trace_focus(world.start, TEAL_INK)
        self.play(FadeIn(ring), FadeIn(focus), progress.animate.set_value(0.105),
                  timer.animate.set_value(0.22), run_time=2.4, rate_func=linear)
        self.play(FadeOut(focus), run_time=0.35)
        self.at("their less used hand")
        label = text_at("less-used hand", -2.2, 1.59, 35, BLUE_INK, weight=BOLD)
        self.play(FadeIn(label), progress.animate.set_value(0.129),
                  timer.animate.set_value(0.38), run_time=1.7, rate_func=linear)
        self.at("six short tries")
        self.play(progress.animate.set_value(0.208), timer.animate.set_value(0.69),
                  run_time=3.15, rate_func=linear)
        self.at("and dots")
        self.play(FadeOut(label), progress.animate.set_value(0.22), timer.animate.set_value(0.73),
                  run_time=0.5, rate_func=linear)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Seeing Practice on a Curve"
    LESSON = "Practice Makes a Curve"

    def construct(self):
        progress = ValueTracker(0.22)
        world, ink, tip = hook_world(progress)
        tool = crayon()
        tool.add_updater(lambda m: m.shift(tip() - m[0].get_vertices()[0]), call_updater=True)
        timer = ValueTracker(0.73)
        ring = timer_ring(at_xy(4.16, 1.36), timer, dark=True)
        title = T(self.TITLE, 53, TEXT, font=TITLE_FONT)
        lesson = T(self.LESSON, 28, BLUE)
        lettering = VGroup(title, lesson).arrange(DOWN, buff=0.15)
        panel = RoundedRectangle(width=lettering.width + 0.75, height=lettering.height + 0.36,
                                 corner_radius=0.15, stroke_width=0, fill_color=BG, fill_opacity=1)
        lockup = VGroup(panel, lettering).move_to(at_xy(-0.18, 2.95))
        self.add(world, ink, tool, ring, lockup, scope_tag(size=28))
        self.play(progress.animate.set_value(0.27), timer.animate.set_value(0.89),
                  run_time=2, rate_func=linear)


class S02SetupWorld(SpokenScene):
    def construct(self):
        world = tabletop(taped=False, overlay=False, labels=True, reveal=False)
        names = world.names
        world.remove(names)
        ruler_blank = RoundedRectangle(width=1.76, height=0.39, corner_radius=0.045,
                                       stroke_color=AMBER_INK, stroke_width=2,
                                       fill_color=TAN, fill_opacity=1)
        ruler_blank.add(*[Line(at_xy(x, 0.18), at_xy(x, 0.04 if i % 2 == 0 else 0.10),
                               color=AMBER_INK, stroke_width=2)
                          for i, x in enumerate(np.linspace(-0.74, 0.74, 9))])
        wall_points = [[world.project(point) for point in edge] for edge in world.edges]

        def ruler_for_segment(points, segment):
            start, end = points[segment:segment + 2]
            dx, dy, _ = end - start
            angle = np.arctan2(dy, dx)
            below = at_xy(np.sin(angle), -np.cos(angle))
            return ruler_blank.copy().rotate(angle).move_to((start + end) / 2 + 0.25 * below)

        ruler = ruler_for_segment(wall_points[0], 0)
        marker_angle = 0.93
        body = RoundedRectangle(width=1.45, height=0.29, corner_radius=0.10,
                                stroke_color=AXIS_INK, stroke_width=1.3,
                                fill_color=INK, fill_opacity=1).move_to(at_xy(0.83, 0))
        nib = Polygon(ORIGIN, at_xy(0.24, 0.115), at_xy(0.24, -0.115),
                      stroke_width=0, fill_color=INK, fill_opacity=1)
        marker = VGroup(nib, body).rotate(marker_angle, about_point=ORIGIN)
        marker.shift(wall_points[0][0]).set_z_index(1)

        low = world.walls[1].get_start()[1]
        high = world.walls[0].get_start()[1]
        bracket = VGroup(Line(at_xy(-3.27, low), at_xy(-3.27, high), color=TEAL_INK),
                         *[Line(at_xy(-3.4, y), at_xy(-3.14, y), color=TEAL_INK) for y in (low, high)])
        width = text_at("about 2 cm wide", -3.40, 1.07, 30, INK)

        def draw_wall(wall, points, show_width=False):
            path = wall.copy()
            progress = ValueTracker(0)

            def advance_wall(line):
                line.pointwise_become_partial(path, 0, progress.get_value())
                marker.shift(line.get_end() - nib.get_vertices()[0])

            wall.add_updater(advance_wall, call_updater=True)
            self.add(wall)
            segments = len(points) - 1
            for segment in range(segments):
                if segment:
                    self.play(Transform(ruler, ruler_for_segment(points, segment)), run_time=0.13)
                # Each straight segment occupies one equal interval of the wall path.
                animations = [progress.animate.set_value((segment + 1) / segments)]
                if show_width and segment == 1:
                    animations.extend((Create(bracket), FadeIn(width)))
                self.play(*animations, run_time=0.26, rate_func=linear)
            wall.clear_updaters()

        self.at("before calling")
        self.add(world, scope_tag(size=28))
        self.play(FadeIn(ruler, shift=DOWN * 0.2), FadeIn(marker), run_time=1.45)
        self.at("draw one bold track", lead=0.50)
        draw_wall(world.walls[0], wall_points[0])
        self.at("about two centimeters", lead=0.25)
        self.play(marker.animate.shift(wall_points[1][0] - nib.get_vertices()[0]),
                  Transform(ruler, ruler_for_segment(wall_points[1], 0)), run_time=0.20)
        draw_wall(world.walls[1], wall_points[1], show_width=True)
        self.at("with three corners")
        self.play(FadeOut(ruler), GrowFromCenter(world.start), GrowFromCenter(world.star),
                  marker.animate.move_to(at_xy(2.76, 1.06)), run_time=0.55)
        self.play(FadeIn(names), run_time=0.25)
        self.at("cap and store")
        cap = RoundedRectangle(width=0.39, height=0.33, corner_radius=0.06, stroke_width=0,
                               fill_color=GREY, fill_opacity=1).rotate(marker_angle).move_to(nib).set_z_index(1)
        self.play(FadeOut(bracket), FadeOut(width), FadeIn(cap, shift=at_xy(-0.33, -0.25)), run_time=0.62)
        stored = text_at("marker stored away", 0, 1.86, 30, INK)
        self.at("out of reach")
        self.play(FadeOut(VGroup(marker, cap), shift=at_xy(3.82, 0.60)), FadeIn(stored), run_time=1.25)
        self.at("tape the sheet")
        self.play(FadeOut(stored), LaggedStart(*[FadeIn(t, scale=1.18) for t in world.tapes],
                                              lag_ratio=0.30), run_time=1.22)
        self.at("under thin white paper", lead=0.10)
        self.play(FadeIn(world.vellum, shift=at_xy(-0.26, 0.20)), run_time=1.75)
        self.at("stay beside your child")
        self.play(Indicate(world.vellum, color=TEAL, scale_factor=1), run_time=0.95)
        self.finish()


class S03PredictFairTest(SpokenScene):
    def construct(self):
        panels, left, right, timer, ring, question = prediction(right_index=0, timer_value=0.70)
        full = tabletop()
        names = tabletop(labels=True).names
        self.add(full, names, scope_tag(size=28))
        self.at("trace over one")
        self.play(FadeOut(names), run_time=0.35)
        self.play(ReplacementTransform(full, left), run_time=1.12)
        self.play(FadeIn(panels.left_frame), FadeIn(panels.left_head), run_time=0.48)
        self.at("drawing a fresh track")
        self.play(FadeIn(panels.right_frame), FadeIn(panels.right_head), FadeIn(right),
                  run_time=1.13)
        self.at("suppose every try")
        left_sheet = left.vellum.copy().set_fill("#DCEBF1", opacity=0.65)
        self.play(FadeIn(left_sheet, shift=UP * 0.43), FadeIn(ring), run_time=0.72)
        self.play(FadeOut(left_sheet), run_time=0.47)
        self.at("newly drawn zigzag")
        revised = tabletop(panels.area("right")[0] + UP * 0.17, 0.46, corners=NEW_CORNERS[1],
                           taped=False, height=4.72)
        self.play(Transform(right.walls, revised.walls), FadeIn(right.vellum.copy(), shift=UP * 0.20, remover=True),
                  run_time=1.16)
        self.at("takes less time")
        self.play(timer.animate.set_value(0.32), run_time=1.42)
        self.at("does that smaller number")
        self.play(FadeIn(question.question), run_time=0.63)
        self.at("the hand moved", lead=-1.56)
        self.play(FadeIn(question.choice_ground), FadeIn(question.chips), run_time=0.16)
        self.finish()


class S04PredictPause(Scene):
    def construct(self):
        config.background_color = BG
        self.camera.background_color = BG
        panels, left, right, _, ring, question = prediction()
        self.add(panels, left, right, ring, question, scope_tag(size=28))
        self.wait(4.5)


class S05RevealFairTest(SpokenScene):
    def construct(self):
        panels, left, right, timer, ring, question = prediction()
        tag = scope_tag(size=28)
        self.add(panels, left, right, ring, question, tag)
        self.at("now")
        no = question.chips[1]
        self.play(no[0].animate.set_stroke(RED).set_fill(RED, opacity=0.21),
                  no[1].animate.set_color(RED),
                  right[0][1].animate.set_fill("#CFB9BF"), run_time=0.50)
        self.at("when the track changes")
        easier = tabletop(panels.area("right")[0] + UP * 0.17, 0.46, corners=NEW_CORNERS[2],
                          taped=False, height=4.72)
        self.play(Transform(right.walls, easier.walls), right[0][1].animate.set_fill("#F2E8DF"), run_time=1.45)
        self.at("an easier path")
        p, ink, tool, _, _ = trace_run(easier, scale=0.47, wobble=0)
        corridor = track_tint(easier, AMBER_INK, 0.32)
        self.add(ink, tool)
        self.play(p.animate.set_value(1), timer.animate.set_value(0.12), FadeIn(corridor),
                  run_time=2.25, rate_func=linear)
        self.at("instead of practice")
        center = easier.project(easier.corners[2])
        x = VGroup(*[Line(center + at_xy(-0.35, -d * 0.35), center + at_xy(0.35, d * 0.35),
                          color=RED, stroke_width=7) for d in (1, -1)])
        self.play(Create(x), FadeOut(tool), run_time=0.63)
        self.play(FadeOut(VGroup(right, ink, ring, panels.right_frame, panels.right_head, corridor, x, question)),
                  run_time=0.72)
        self.at("keeping one tape track")
        full = tabletop(labels=False)
        self.play(FadeOut(panels.left_frame), FadeOut(panels.left_head), run_time=0.38)
        self.play(ReplacementTransform(left, full), run_time=0.97)
        self.at("under every sheet")
        self.play(FadeIn(full.vellum.copy(), shift=UP * 0.25, remover=True), run_time=0.79)
        self.at("a fair test")
        fair = text_at("fair test", -2.7, 1.42, 36, TEAL_INK, weight=BOLD)
        self.play(FadeIn(fair, scale=1.08), run_time=0.55)
        self.at("repeating that exact path")
        p, ink, tool, _, _ = trace_run(full, wobble=0.045)
        self.add(ink, tool)
        self.play(p.animate.set_value(1), run_time=5.15, rate_func=linear)
        tool.clear_updaters()
        self.at("and steering")
        self.play(FadeOut(fair), FadeOut(tool), run_time=0.61)
        self.finish()


class S06RunAndMeasure(SpokenScene):
    def construct(self):
        world = tabletop(labels=True)
        self.add(world, scope_tag(size=28))
        self.at("now run six tries")
        measurement_world = tabletop(METRICS_CENTER, labels=True, height=4.86)
        self.play(ReplacementTransform(world, measurement_world), run_time=1.45)
        world = measurement_world
        p, ink, tool, hits, points = trace_run(world, contacts=((-1.81, 1), (1.28, -1)))
        seconds, count, ring_fraction = ValueTracker(0), ValueTracker(0), ValueTracker(0.001)
        ring, time_box, touch_box = timer_and_touches(seconds, count, ring_fraction)
        self.at("less used hand")
        self.play(FadeIn(tool, shift=LEFT * 0.4), run_time=0.63)
        self.at("start circle")
        start_focus = trace_focus(world.start, TEAL_INK)
        self.play(FadeIn(start_focus), Indicate(world.start, color=TEAL, scale_factor=1.48), run_time=0.66)
        self.at("finished star")
        finish_focus = trace_focus(world.star, AMBER_INK)
        self.play(FadeOut(start_focus), FadeIn(finish_focus),
                  Indicate(world.star, color=YELLOW, scale_factor=1.33), run_time=0.75)
        self.at("time from")
        self.play(FadeIn(ring), FadeIn(time_box), FadeIn(touch_box), FadeOut(finish_focus), run_time=0.35)
        self.at("go to the star", lead=0)
        self.add(ink)
        self.play(p.animate.set_value(hits[0]), seconds.animate.set_value(2.2),
                  ring_fraction.animate.set_value(0.34), run_time=2.2, rate_func=linear)
        pips = slip_pips(points)
        self.at("count each wall", lead=0.15)
        count.set_value(1)
        self.play(GrowFromCenter(pips[0]), p.animate.set_value(hits[1]),
                  seconds.animate.set_value(3.7), ring_fraction.animate.set_value(0.57),
                  run_time=1.50, rate_func=linear)
        count.set_value(2)
        self.play(GrowFromCenter(pips[1]), p.animate.set_value(1), seconds.animate.set_value(5.0),
                  ring_fraction.animate.set_value(0.77), run_time=1.30, rate_func=linear)
        ink.clear_updaters()
        tool.clear_updaters()
        self.at("record seconds")
        self.play(FadeOut(tool), Indicate(time_box.box, color=AMBER, scale_factor=1.04), run_time=0.65)
        self.play(Indicate(touch_box.box, color=RED, scale_factor=1.04), run_time=0.67)
        self.at("between tries")
        traced = VGroup(ink, pips, world.vellum)
        self.play(FadeOut(time_box), FadeOut(touch_box), FadeOut(ring), run_time=0.33)
        self.play(FadeOut(traced, shift=at_xy(-0.21, 0.14), scale=0.86), run_time=0.57)
        self.at("rest 15 seconds")
        rest, run = countdown(2.5, center=at_xy(3.90, 2.71), radius=0.38, color=AMBER)
        label = place_label(T("15 s rest", 31, AMBER), rest, dirs=(LEFT,), buff=0.28)
        rest[0].set_fill(opacity=0)
        stack = sheet_stack()
        self.add(rest, label)
        self.play(run, Succession(Wait(0.55), FadeIn(world.vellum, shift=at_xy(-0.20, 0.16), run_time=1.05),
                                  FadeIn(stack, shift=UP * 0.12, run_time=0.90)))
        self.finish()


class S07SpeedVsSteady(SpokenScene):
    def construct(self):
        world = tabletop(METRICS_CENTER, labels=True, height=4.86)
        tag = scope_tag(size=28)
        self.add(world, tag)
        seconds, touches, clock = ValueTracker(0), ValueTracker(0), ValueTracker(0.001)
        ring, time_box, touch_box = timer_and_touches(seconds, touches, clock)
        stack = sheet_stack()
        self.at("why record both")
        self.play(FadeIn(stack, shift=DOWN * 0.16), FadeIn(ring), FadeIn(time_box), FadeIn(touch_box),
                  run_time=0.66)
        base = text_at("reference try", 0, 1.42, 34, BLUE_INK, weight=BOLD)
        self.play(FadeIn(base), run_time=0.38)
        p, ink, tool, _, _ = trace_run(world, wobble=0.060)
        self.add(ink, tool)
        self.play(p.animate.set_value(1), seconds.animate.set_value(6.0),
                  clock.animate.set_value(0.83), run_time=6.05, rate_func=linear)
        ink.clear_updaters()
        tool.clear_updaters()
        self.at("show steadiness")
        angle = PI / 2 - TAU * 0.83
        direction = at_xy(np.cos(angle), np.sin(angle))
        reference_tick = Line(at_xy(-3.88, 2.72) + direction * 0.46,
                              at_xy(-3.88, 2.72) + direction * 0.63, color=AMBER,
                              stroke_width=3, stroke_opacity=0.80)
        self.play(FadeOut(tool), Create(reference_tick), run_time=0.54)
        self.at("racing often cuts", lead=0.68)
        self.play(FadeOut(VGroup(ink, base)), run_time=0.34)
        seconds.set_value(0)
        clock.set_value(0.001)
        rushing = text_at("rushed try", 0, 1.42, 34, BLUE_INK, weight=BOLD)
        self.play(FadeIn(rushing), run_time=0.31)
        p, ink, tool, hits, points = trace_run(world, contacts=((-2.55, 1), (0.06, -1)),
                                              rush=True, wobble=0)
        pips = slip_pips(points)
        self.add(ink, tool)
        past = 0
        for index, fraction in enumerate([*hits, 1.0]):
            duration = 3.2 * (fraction - past)
            self.play(p.animate.set_value(fraction), seconds.animate.set_value(3.2 * fraction),
                      clock.animate.set_value(0.41 * fraction), run_time=duration, rate_func=linear)
            if index < len(hits):
                touches.set_value(index + 1)
                self.add(pips[index])
            past = fraction
        tool.clear_updaters()
        ink.clear_updaters()
        self.remove(tool)
        self.at("a shorter time")
        self.play(FadeOut(VGroup(ink, pips, rushing)), run_time=0.37)
        seconds.set_value(0)
        touches.set_value(0)
        clock.set_value(0.001)
        quicker = text_at("faster, still steady", 0, 1.42, 34, BLUE_INK, weight=BOLD)
        self.play(FadeIn(quicker), run_time=0.34)
        p, ink, tool, _, _ = trace_run(world, wobble=0.025)
        self.add(ink, tool)
        self.play(p.animate.set_value(1), seconds.animate.set_value(4.0),
                  clock.animate.set_value(0.60), run_time=4.0, rate_func=linear)
        self.at("without losing steadiness")
        self.play(Indicate(touch_box.box, color=RED, scale_factor=1.045), FadeOut(tool), run_time=0.67)
        self.finish()


class S08PracticeCurve(SpokenScene):
    def construct(self):
        paper = graph_paper()
        plot = practice_plot()
        curve, dots = plot_series(plot)
        stack = sheet_stack()
        self.add(paper, stack, scope_tag(size=28))
        self.at("put try 1 to 6")
        try_labels = VGroup(*plot.tick_labels[:6])
        scale_labels = VGroup(*plot.tick_labels[6:])
        ticks_x = VGroup(*plot.ticks[:6])
        ticks_y = VGroup(*plot.ticks[6:])
        self.play(Create(plot.axes[0]),
                  LaggedStart(*[page.animate.move_to(at_xy(plot.pt(i, 0)[0], 0.57))
                                for i, page in enumerate(stack, 1)], lag_ratio=0.09),
                  run_time=1.08)
        sheet_numbers = VGroup(*[text_at(str(i), plot.pt(i, 0)[0], 0.72, 28, INK)
                                 for i in range(1, 7)])
        self.play(FadeIn(sheet_numbers), run_time=0.27)
        self.play(FadeOut(stack), FadeOut(sheet_numbers), FadeIn(try_labels), FadeIn(ticks_x),
                  FadeIn(plot.xlabel), run_time=0.76)
        self.at("evenly spaced numbers", lead=0.35)
        self.play(Create(plot.axes[1]),
                  LaggedStart(*[AnimationGroup(Create(tick), FadeIn(number))
                                for tick, number in zip(ticks_y, scale_labels)], lag_ratio=0.12),
                  run_time=1.40)
        self.at("for seconds up the side")
        self.play(FadeIn(plot.ylabel), run_time=0.63)
        self.at("place each dot")
        mark = ValueTracker(1)
        guide = plot_guide(plot, mark)
        self.add(guide)
        self.play(LaggedStart(*[GrowFromCenter(dot) for dot in dots], lag_ratio=0.24),
                  mark.animate.set_value(6), run_time=2.12, rate_func=linear)
        self.remove(guide)
        self.at("connect the dots")
        sweep = ValueTracker(1)
        guide = plot_guide(plot, sweep)
        self.add(guide)
        self.play(Create(curve), sweep.animate.set_value(6), run_time=1.80, rate_func=linear)
        self.remove(guide)
        self.at("that graph is")
        title = practice_label("practice curve")
        self.play(FadeIn(title), run_time=0.61)
        self.at("fair repeated tries")
        tracer = ValueTracker(1.0)
        cursor = plot.dot(tracer.get_value, lambda: np.interp(tracer.get_value(), range(1, 7), TIMES),
                          color=BLUE_INK, ring=BLUE, radius=0.125)
        guide = plot_guide(plot, tracer)
        self.add(guide, cursor)
        self.play(tracer.animate.set_value(6), run_time=2.84, rate_func=linear)
        self.remove(guide, cursor)
        self.at("speed and steadiness")
        self.play(Indicate(plot.ylabel, color=AMBER_INK, scale_factor=1.14), run_time=0.91)
        self.finish()


class S09RealCurveShapes(SpokenScene):
    def construct(self):
        plot = practice_plot()
        route, dots = plot_series(plot)
        title = practice_label("practice curve")
        self.add(graph_paper(), plot, route, dots, title, scope_tag(size=28))
        self.at("rarely form a straight line")
        straight = DashedLine(plot.pt(1, TIMES[0]), plot.pt(6, TIMES[-1]),
                              color=AXIS_INK, stroke_width=3.3, stroke_opacity=0.69, dash_length=0.18)
        self.play(Create(straight), FadeIn(plot_fill(plot, (TIMES[0], TIMES[-1]), tries=(1, 6), color=AXIS_INK), remover=True), run_time=0.84)
        self.play(FadeOut(straight), FadeOut(title), run_time=1.06)
        self.at("early drops", lead=0.65)
        for label, data, duration in [("early drop", EARLY, 0.91), ("later drop", LATER, 0.77),
                                      ("flat stretch", FLAT, 1.11)]:
            if label != "early drop":
                self.at("later drops" if label == "later drop" else "flat stretches", lead=0.23)
            new_route, new_dots = plot_series(plot, data)
            new_title = practice_label(label)
            transition = FadeIn(new_title) if label == "early drop" else swap(title, new_title, run_time=duration)
            window = {"early drop": (1, 3), "later drop": (4, 6), "flat stretch": (3, 5)}[label]
            highlight = plot_fill(plot, data[window[0] - 1:window[1]], tries=range(window[0], window[1] + 1))
            self.play(Transform(route, new_route), Transform(dots, new_dots), transition,
                      FadeIn(highlight, remover=True), run_time=duration)
            title = new_title
        self.at("small upward bumps")
        bump = practice_label("normal bump")
        new_route, new_dots = plot_series(plot)
        self.play(Transform(route, new_route), Transform(dots, new_dots), swap(title, bump, run_time=1.05),
                  run_time=1.05)
        rise = Line(plot.pt(3, TIMES[2]), plot.pt(4, TIMES[3]), color=AMBER_INK, stroke_width=6)
        bump_area = plot_fill(plot, TIMES[2:4], tries=(3, 4), color=AMBER_INK)
        self.play(Create(rise), FadeIn(bump_area), run_time=0.64)
        self.at("a corner slip")
        sample = tabletop(at_xy(3.71, 1.26), scale=0.23, height=3.40, taped=False, overlay=False)
        p, slip, _, hits, hit_points = trace_run(sample, scale=0.59, contacts=((-0.58, 1),), wobble=0.03)
        self.play(FadeIn(sample), run_time=0.42)
        self.add(slip)
        self.play(p.animate.set_value(hits[0]), run_time=0.82, rate_func=linear)
        pip = slip_pips(hit_points)[0]
        self.play(GrowFromCenter(pip), p.animate.set_value(1), run_time=0.82, rate_func=linear)
        self.at("slow one try")
        self.play(FadeOut(VGroup(sample, slip, pip)), FadeOut(rise), FadeOut(bump), FadeOut(bump_area), run_time=0.96)
        self.finish()


class S10AcquiredSkill(SpokenScene):
    def construct(self):
        full_paper = graph_paper()
        full_plot = practice_plot()
        full_route, full_dots = plot_series(full_plot)
        table, graph, plot, route, dots = paired_world()
        self.add(full_paper, full_plot, full_route, full_dots, scope_tag(size=28))
        self.at("tracing neatly")
        full_text = VGroup(full_plot.tick_labels, full_plot.xlabel, full_plot.ylabel)
        self.play(FadeOut(full_text), run_time=0.42)
        self.play(ReplacementTransform(full_paper, graph),
                  ReplacementTransform(full_plot.axes, plot.axes),
                  ReplacementTransform(full_plot.ticks, plot.ticks),
                  ReplacementTransform(full_route, route), ReplacementTransform(full_dots, dots),
                  FadeIn(table, shift=LEFT * 0.48), run_time=1.05)
        self.play(FadeIn(plot.tick_labels), FadeIn(plot.ylabel), run_time=0.39)
        self.at("acquired skill")
        title = text_at("acquired skill", -3.36, 1.37, 38, TEAL, weight=BOLD)
        self.play(FadeIn(title), run_time=0.49)
        self.at("built through practice")
        p, practice, tool, _, _ = trace_run(table, scale=0.65, wobble=0.028)
        self.add(practice, tool)
        self.play(p.animate.set_value(1), run_time=2.52, rate_func=linear)
        practice.clear_updaters()
        tool.clear_updaters()
        self.at("after try 6")
        self.play(FadeOut(VGroup(title, practice, tool, table.vellum), shift=LEFT * 0.28), run_time=0.61)
        self.play(FadeIn(table.vellum, shift=at_xy(-0.30, 0.20)), run_time=0.61)
        self.at("switch to the hand")
        p, usual, tool, _, _ = trace_run(table, color=PURPLE, dark=PURPLE_INK, scale=0.72, wobble=0.038)
        hand = text_at("usually-used hand", -3.36, 1.37, 34, PURPLE, weight=BOLD)
        self.play(FadeIn(hand), FadeIn(tool, shift=at_xy(-0.40, 0.22)), run_time=0.82)
        self.at("time one trace")
        time, wall = paired_measurements()
        elapsed = ValueTracker(0.001)
        ring = timer_ring(at_xy(-5.45, -2.29), elapsed, radius=0.33)
        self.play(FadeIn(time), FadeIn(wall), FadeIn(ring), run_time=0.35)
        self.add(usual)
        self.play(p.animate.set_value(1), elapsed.animate.set_value(0.55), run_time=3.7, rate_func=linear)
        usual.clear_updaters()
        tool.clear_updaters()
        self.at("plot its time separately")
        self.play(FadeOut(VGroup(hand, tool, ring)), run_time=0.41)
        self.play(FadeIn(separate_slot(plot), shift=UP * 0.1), run_time=0.87)
        self.finish()


class S11ScopeAndReturn(SpokenScene):
    def construct(self):
        table, graph, plot, route, dots = paired_world()
        usual = stroke(sample_trace(table, wobble=0.038), PURPLE_INK, 5 * 0.72)
        time, wall = paired_measurements()
        slot = separate_slot(plot)
        self.add(table, graph, plot, route, dots, slot, usual, time, wall, scope_tag(size=28))
        self.at("an honest limit")
        border = RoundedRectangle(width=6.27, height=5.46, corner_radius=0.17, stroke_color=AMBER,
                                  stroke_width=3.5).move_to(at_xy(3.38, -0.15))
        self.play(Create(border), run_time=1.10)
        self.at("one 25 -minute sitting")
        today = text_at("one sitting today", 1.62, 3.05, 30, AMBER, weight=BOLD)
        self.play(FadeIn(today), run_time=0.62)
        self.at("changes during practice")
        cursor = ValueTracker(1)
        dot = plot.dot(cursor.get_value, lambda: np.interp(cursor.get_value(), range(1, 7), TIMES),
                       color=BLUE_INK, ring=BLUE, radius=0.12)
        guide = plot_guide(plot, cursor, width=0.68)
        self.add(guide, dot)
        self.play(cursor.animate.set_value(6), run_time=1.65, rate_func=linear)
        self.remove(guide, dot)
        self.at("whether they last days later")
        later = DashedVMobject(RoundedRectangle(width=2.36, height=0.62, corner_radius=0.12,
                                                stroke_color=GREY, stroke_width=2.0).move_to(at_xy(4.80, 3.04)),
                                 num_dashes=23)
        later_label = text_at("days later: ?", 4.80, 3.04, 28, TEXT)
        self.play(Create(later), FadeIn(later_label), run_time=0.88)
        self.at("keep the track fair")
        master = track_tint(table, GOLD, 0.33)
        self.play(LaggedStart(*[Indicate(tape, color=GOLD, scale_factor=1.09) for tape in table.tapes],
                              lag_ratio=0.09), FadeIn(master), run_time=0.86)
        self.at("watch both numbers")
        self.play(FadeOut(master), Indicate(plot.axes[1], color=AMBER, scale_factor=1),
                  time.box.animate.set_fill("#533B23"), wall.box.animate.set_fill("#512830"), run_time=0.95)
        self.at("let the curve show")
        outline = plot.curve(lambda x: np.interp(x, range(1, 7), TIMES), x0=1, x1=6, n=6,
                             color=BLUE, width=3.1)
        fill = plot_fill(plot, TIMES, tries=range(1, 7))
        self.play(Create(outline), FadeIn(fill), run_time=1.42, rate_func=linear)
        self.play(FadeOut(outline), FadeOut(fill), run_time=0.68)
        self.finish()


class S12End(EndCard):
    LINE = "Repeated fair tries reveal how practice can change speed and steadiness."
