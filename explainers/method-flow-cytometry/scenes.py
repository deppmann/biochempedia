"""Flow cytometry: follow a fluorescent tag from the cell to the count."""

from bp_parts import *
from bp_style import EndCard

# Reference palette: BLUE apparatus, GREY structure and dim cells,
# GREEN correct selection, RED unwanted counts, ORANGE missed targets.
# The script specifies cyan fluorescence, so use the reference TEAL family for tags.
SLATE = "#29303C"
PANEL = "#414E60"
CYAN = "#55D9E6"
DIM = "#8B93A1"
CELL_FILL = "#8293A7"
TAG = "#45AEC2"
BEAM = "#C9F7FC"
ORANGE = "#F29E4C"

LASER_X = -1.05
FLOW_Y = -0.35
DIM_COUNTS = {1: 4, 2: 11, 3: 5}
BRIGHT_COUNTS = {6: 5, 7: 15, 8: 10}
OVERLAP_DIM = {1: 3, 2: 10, 3: 15, 4: 8, 5: 4}
OVERLAP_BRIGHT = {4: 2, 5: 4, 6: 8, 7: 10, 8: 5}
GATE_A, GATE_B = 4, 6
GOAL = "Keep dim untagged cells\nout of the count"
QUESTION = "Dividing line at A or B?"


def point(x, y):
    return np.array([x, y, 0.0])


def label(words, x, y, size=32, color=TEXT):
    return T(words, size, color).move_to(point(x, y))


def heading(words, x=3.28, y=2.59, size=34):
    return fit_text(words, max_w=5.89, size=size, min_size=28, max_lines=1).move_to(point(x, y))


def histogram_heading(words):
    return heading(words).align_to(point(6.08, 0), RIGHT)


def card():
    return RoundedRectangle(width=6.35, height=5.85, corner_radius=0.22,
                            fill_color=PANEL, fill_opacity=1, stroke_width=0).move_to(point(3.28, -0.02))


def tag_shape(radius):
    tag = Triangle(color=TAG, stroke_width=0, fill_opacity=1)
    return tag.set_height(radius * 0.56).rotate(-15 * DEGREES)


class SampleCell(VGroup):
    """A flat matched marker and tag. Only the illuminated cell emits cyan."""

    def __init__(self, radius, marker=False, tagged=False):
        super().__init__()
        self.radius = radius
        self.tagged = tagged
        self.body = Circle(radius=radius, stroke_color=DIM, stroke_width=2.5,
                           fill_color=CELL_FILL, fill_opacity=1)
        self.add(self.body)
        self.marker = Triangle(color=DIM, fill_opacity=1, stroke_width=0)
        self.marker.set_height(radius * 0.64).rotate(-15 * DEGREES)
        self.marker.move_to(self.marker_position())
        if marker:
            self.add(self.marker)
        self.tag = tag_shape(radius).move_to(self.marker_position())
        if tagged:
            self.add(self.tag)
        self.rim = Circle(radius=1.12 * radius, stroke_color=CYAN, stroke_width=3)
        self.rim.set_stroke(opacity=0)
        self.add(self.rim)

    def marker_position(self):
        return self.body.get_center() + self.radius * point(0.70, 0.66)

    def expose(self, level, visibility=1):
        self.body.set_fill(interpolate_color(ManimColor(CELL_FILL), ManimColor(CYAN), level), visibility)
        self.body.set_stroke(DIM if level == 0 else BEAM, opacity=visibility)
        self.marker.set_fill(opacity=visibility)
        self.tag.set_fill(opacity=visibility)
        self.rim.set_stroke(opacity=level * visibility)


def laser(x=LASER_X, y=FLOW_Y, half_height=1.47):
    return Line(point(x, y - half_height), point(x, y + half_height),
                color=BEAM, stroke_width=3)


def paused_stream():
    """The shared arrangement for the title and the return to the opening image."""
    beam = laser(half_height=1.72)
    cells = VGroup()
    for x, tagged in [(-5.75, False), (-4.24, True), (-2.64, False), (LASER_X, True),
                      (0.62, False), (2.26, True), (3.95, False), (5.62, True)]:
        cell = SampleCell(0.41, tagged, tagged).shift(point(x, FLOW_Y))
        cell.expose(float(x == LASER_X))
        cells.add(cell)
    return beam, cells


def chart_plot():
    """Both the control and the threshold exercise use these exact coordinates."""
    plot = Plot((0.52, 6.08, -1.90, 1.75), (0, 10), (0, 18),
                xlabel="Brightness", ylabel="Number of cells",
                label_size=28, color=TEXT)
    plot.add(label("Dim", 0.94, -2.23, 28), label("Bright", 5.65, -2.23, 28))
    return plot


def bar(plot, bin_index, count, color, offset=0, width=0.86):
    """As in the reference histogram, size each bar between its bin edges."""
    baseline = plot.pt(bin_index + 0.5 + offset, 0)
    top = plot.pt(bin_index + 0.5 + offset, count)
    return Rectangle(width=plot.pt(width, 0)[0] - plot.pt(0, 0)[0],
                     height=max(0.001, top[1] - baseline[1]), stroke_width=0,
                     fill_color=color, fill_opacity=float(count > 0)).move_to((baseline + top) / 2)


def bars(plot, counts, color, split=0):
    width = 0.43 if split else 0.86
    return VGroup(*(bar(plot, index, count, color, split * 0.24, width)
                    for index, count in counts.items()))


def crossings(counts, start, period, tagged):
    """Schedule exactly the events represented by the schematic histogram."""
    remaining = counts.copy()
    bins = []
    while any(remaining.values()):
        for index in remaining:
            if remaining[index]:
                bins.append(index)
                remaining[index] -= 1
    return [(start + i * period, tagged, index) for i, index in enumerate(bins)]


def stream(clock, events, start_x=-5.9, stop_x=-0.48, radius=0.35, speed=5.4,
           x=LASER_X, y=FLOW_Y):
    """Drive the cell position and its brief laser flash from the crossing time."""
    right_edge = stop_x if isinstance(stop_x, ValueTracker) else ValueTracker(stop_x)
    cells = VGroup()
    for when, tagged, _ in events:
        cell = SampleCell(radius, tagged, tagged)

        def update(m, when=when, tagged=tagged):
            center = x + speed * (clock.get_value() - when)
            edge = right_edge.get_value()
            visibility = np.clip(min(center - start_x, edge - center) / 0.26, 0, 1)
            m.shift(point(np.clip(center, start_x, edge), y) - m.body.get_center())
            light = max(0, 1 - abs(center - x) / (radius * 0.90)) if tagged else 0
            m.expose(light, visibility)

        cell.add_updater(update, call_updater=True)
        cells.add(cell)
    return cells


def live_bars(plot, clock, events):
    group = VGroup()
    for index in sorted({index for _, _, index in events}):
        times = np.array([when for when, _, b in events if b == index])
        color = CYAN if index in BRIGHT_COUNTS else DIM
        rect = bar(plot, index, 0, color)

        def update(m, times=times, index=index, color=color):
            count = np.clip((clock.get_value() - times + 0.045) / 0.15, 0, 1).sum()
            baseline = plot.pt(index + 0.5, 0)
            height = max(0.001, plot.pt(index + 0.5, count)[1] - baseline[1])
            m.stretch_to_fit_height(height)
            m.move_to(baseline + UP * height / 2)
            m.set_fill(color, opacity=min(1, count * 4))

        rect.add_updater(update, call_updater=True)
        group.add(rect)
    return group


def range_tint(plot, start, end, color, opacity=0.25):
    """A filled region behind the bars shows which brightness bins are involved."""
    lower = plot.pt(start, 0) + UP * 0.045
    upper = plot.pt(end, 16.25)
    return Rectangle(width=upper[0] - lower[0], height=upper[1] - lower[1],
                     stroke_width=0, fill_color=color, fill_opacity=opacity).move_to((lower + upper) / 2)


def gate(plot, x, name, color=TEXT):
    lower = plot.pt(x, 0) + UP * 0.10
    upper = plot.pt(x, 16.4)
    line = DashedLine(upper, lower, color=color, stroke_width=3, dash_length=0.10)
    text = T(name, 31, color).next_to(upper, UP, buff=0.11)
    return VGroup(line, text)


class S01Hook(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        cluster = VGroup()
        for x, y, tagged in [(-5.38, 1.16, False), (-3.59, 1.43, True),
                             (-4.45, -0.30, False), (-2.62, -0.22, True),
                             (-5.35, -1.71, True), (-3.34, -1.79, False)]:
            cluster.add(SampleCell(0.70, tagged, tagged).shift(point(x, y)))
        question = label("How do you count\njust one kind?", 2.80, 0.31, 52)
        for cell in cluster:
            cell.scale(0.88)
        self.add(cluster)
        self.at("a blood or tissue")
        self.play(LaggedStart(*(cell.animate.scale(1 / 0.88) for cell in cluster), lag_ratio=0.12), run_time=1.42)
        self.at("how do you count")
        self.play(FadeIn(question), run_time=0.53)
        self.at("flow cytometry", lead=0.58)
        self.play(FadeOut(question), run_time=0.28)
        beam = laser(half_height=1.72)
        cluster.submobjects.sort(key=lambda cell: cell.body.get_x())
        targets = [-5.73, -4.46, -3.17, -1.89, -0.57, 0.71]
        self.play(Create(beam), *(cell.animate.scale(0.59).move_to(point(x, FLOW_Y))
                                  for cell, x in zip(cluster, targets)), run_time=1.15)

        def move_group(group, alpha):
            for cell, start in zip(group, targets):
                x = start + alpha * 4.05
                cell.shift(point(x, FLOW_Y) - cell.body.get_center())
                level = max(0, 1 - abs(x - LASER_X) / 0.32) if cell.tagged else 0
                cell.expose(level)

        self.at("count glowing cells", lead=0.52)
        self.play(UpdateFromAlphaFunc(cluster, move_group), rate_func=linear, run_time=2.24)
        self.finish()


class S02Title(TitleCard):
    LESSON = "Flow cytometry and cell sorting"
    TITLE = "Flow Cytometry"

    def construct(self):
        self.camera.background_color = SLATE
        self.add(*paused_stream())
        title = T(self.TITLE, size=63, font=TITLE_FONT).move_to(point(0, 2.26))
        self.play(FadeIn(title), run_time=0.35)
        self.wait(1.8)
        self.play(FadeOut(title), run_time=0.35)


class S03Tagging(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        centers = [(-5.15, 1.23), (-2.78, 1.23), (-5.15, -1.19), (-2.78, -1.19)]
        cells = VGroup(*(SampleCell(0.89, marker=i in (0, 3)).shift(point(x, y))
                         for i, (x, y) in enumerate(centers)))
        for cell in cells:
            cell.scale(0.84)
        self.add(cells)
        self.play(*(cell.animate.scale(1 / 0.84) for cell in cells), run_time=0.84)
        tags = [tag_shape(0.95).move_to(point(0.45, 1.9)),
                tag_shape(0.95).move_to(point(0.82, -0.48))]
        self.at("add a tag")
        self.play(FadeIn(tags[0]), run_time=0.7)
        self.play(FadeIn(tags[1]), run_time=0.7)
        self.at("our example drawing", lead=0.58)
        self.play(tags[0].animate.move_to(cells[0].marker_position()),
                  cells[0].body.animate.set_fill("#C1CBD6"), run_time=2.2)
        self.play(tags[1].animate.move_to(cells[3].marker_position()),
                  cells[3].body.animate.set_fill("#C1CBD6"), run_time=1.65)
        for i, tag in zip((0, 3), tags):
            self.remove(tag)
            cell = cells[i]
            cell.tagged = True
            cell.tag.move_to(cell.marker_position())
            cell.add(cell.tag)
        self.at("in this drawing", lead=0.38)
        beam = laser(half_height=1.69)
        lane = [-6.25, -2.89, -5.13, -4.01]
        # Set the spacing within each row before bringing the rows together.
        self.play(Create(beam), *(cell.animate.scale(0.52).shift(RIGHT * (x - cell.body.get_x()))
                                  for cell, x in zip(cells, lane)), run_time=0.62)
        self.play(*(cell.animate.shift(UP * (FLOW_Y - cell.body.get_y())) for cell in cells), run_time=0.58)
        starts = [cell.body.get_x() for cell in cells]
        duration = 4.55
        distance = LASER_X - starts[0]
        tag_time = (self.t_of("glow cyan") - self.elapsed()) / duration
        dim_time = (self.t_of("untagged cells") - self.elapsed()) / duration
        tag_crossing = (LASER_X - starts[3]) / distance
        dim_crossing = (LASER_X - starts[2]) / distance

        def pass_laser(group, alpha):
            progress = np.interp(alpha, [0, tag_time, dim_time, 1], [0, tag_crossing, dim_crossing, 1])
            for cell, start in zip(group, starts):
                x = start + distance * progress
                cell.shift(point(x, FLOW_Y) - cell.body.get_center())
                light = max(0, 1 - abs(x - LASER_X) / 0.44) if cell.tagged else 0
                cell.expose(light)

        self.play(UpdateFromAlphaFunc(cells, pass_laser), run_time=duration, rate_func=linear)
        self.at("tag that glows")
        example = cells[0]
        self.play(FadeOut(VGroup(*cells[1:]), shift=RIGHT * 0.28), run_time=0.74)
        example.expose(1)
        tag_label = place_label(T("Fluorescent tag", 34, CYAN), example,
                                dirs=(RIGHT,), buff=0.68)
        self.play(FadeIn(tag_label), run_time=0.6)
        self.finish()


class S04Histogram(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        clock = ValueTracker(0)
        clock.add_updater(lambda tracker, dt: tracker.increment_value(dt))
        plot = chart_plot()
        count_events = crossings(DIM_COUNTS, 8.70, 0.29, False)
        count_events += crossings(BRIGHT_COUNTS, 16.77, 0.217, True)
        demo = [(0.68 + i * 0.65, i in (1, 4, 6, 9, 11), None) for i in range(12)]
        edge = ValueTracker(5.9)
        self.add(laser(), clock, edge, stream(clock, demo + count_events, stop_x=edge))
        self.at("each measurement", lead=0.65)
        self.play(edge.animate.set_value(-0.48), run_time=0.45)
        self.play(FadeIn(card()), FadeIn(plot), run_time=0.45)
        self.add(live_bars(plot, clock, count_events))

        # During the introductory waits the stream advances on the scene clock.
        self.at("dim cells stack")
        self.at("bright cells form")
        self.at("is a histogram", lead=0.45)
        title = histogram_heading("Histogram (schematic)")
        self.play(FadeIn(title), run_time=0.65)
        self.finish()


class S05Control(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        clock = ValueTracker(0)
        clock.add_updater(lambda tracker, dt: tracker.increment_value(dt))
        plot = chart_plot()
        dim_events = crossings(DIM_COUNTS, 1.05, 0.308, False)
        old_bars = VGroup(bars(plot, DIM_COUNTS, DIM), bars(plot, BRIGHT_COUNTS, CYAN))
        old_title = histogram_heading("Histogram (schematic)")
        self.add(laser(), card(), plot, old_bars, old_title, clock, stream(clock, dim_events))
        self.at("before counting")
        self.play(FadeOut(old_bars), FadeOut(old_title), run_time=0.52)
        self.add(live_bars(plot, clock, dim_events))
        self.at("one peak on the left", lead=0.31)
        self.play(FadeIn(histogram_heading("Dim peak (schematic)")), run_time=0.62)
        self.finish()


class S06Tally(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        clock = ValueTracker(0)
        clock.add_updater(lambda tracker, dt: tracker.increment_value(dt))
        events = [(0.24 + i * 0.36, i >= 5 and i % 3 != 0, None) for i in range(36)]
        beam = laser()
        flow = stream(clock, events, radius=0.44, speed=5.0)
        plot = chart_plot()
        dim = bars(plot, DIM_COUNTS, DIM)
        bright = bars(plot, BRIGHT_COUNTS, CYAN)
        control_title = histogram_heading("Dim peak (schematic)")
        self.add(clock, beam, flow, card(), plot, dim, control_title)
        self.at("bring back the", lead=0.45)
        self.play(FadeOut(control_title), run_time=0.30)
        self.play(LaggedStart(*(GrowFromEdge(rect, DOWN) for rect in bright), lag_ratio=0.18),
                  FadeIn(histogram_heading("Tagged sample (schematic)")), run_time=2.0)
        self.at("compare them with")
        dim_label = label("Dim peak", -3.35, 1.53, 34)
        self.play(FadeIn(dim_label), *(rect.animate.set_fill("#C1C9D6") for rect in dim), run_time=0.7)
        self.at("drop a dividing line", lead=0.38)
        divider = gate(plot, 5.15, "")
        divider.remove(divider[1])
        gate_label = label("Dividing line", -3.35, 1.53, 34)
        self.play(Create(divider), FadeOut(dim_label), *(rect.animate.set_fill(DIM) for rect in dim), run_time=0.83)
        self.play(FadeIn(gate_label), run_time=0.6)
        self.at("add the cell counts")
        accepted = range_tint(plot, 5.15, 9.85, CYAN, 0.34).set_z_index(1)
        plot.set_z_index(2)
        divider.set_z_index(2)
        bright.set_z_index(3)
        self.play(FadeOut(gate_label), GrowFromEdge(accepted, LEFT),
                  *(rect.animate.set_fill("#A0F6FF") for rect in bright), run_time=0.75)
        self.play(FadeOut(beam), FadeOut(flow), run_time=0.40)
        counts = [T(str(count), size=35, color=TEXT).next_to(plot.pt(idx + 0.5, count), UP, buff=0.13)
                  for idx, count in BRIGHT_COUNTS.items()]
        values = VGroup(label("5", -5.30, -0.07, 52), label("15", -3.36, -0.07, 52),
                        label("10", -1.42, -0.07, 52))
        signs = VGroup(label("+", -4.34, -0.07, 38), label("+", -2.39, -0.07, 38))
        counts_group = VGroup(*(VGroup(
            SurroundingRectangle(text, corner_radius=0.045, buff=0.052,
                                 fill_color=SLATE, fill_opacity=1, stroke_width=0),
            text) for text in counts)).set_z_index(4)
        focus = range_tint(plot, 6.03, 6.97, BEAM, 0.46).set_z_index(1)
        step = plot.pt(1, 0) - plot.pt(0, 0)
        self.at("those three bars hold")
        self.play(FadeOut(accepted), FadeIn(focus), FadeIn(counts_group[0]),
                  bright[0].animate.set_fill(BEAM), run_time=0.55)
        self.at("15 and 10", lead=0.12)
        self.play(FadeIn(counts_group[1]), focus.animate.shift(step),
                  bright[1].animate.set_fill(BEAM), bright[0].animate.set_fill(CYAN), run_time=0.43)
        self.at("10 cells", lead=0.12)
        self.play(FadeIn(counts_group[2]), focus.animate.shift(step),
                  bright[2].animate.set_fill(BEAM), bright[1].animate.set_fill(CYAN), run_time=0.48)
        self.at("plus 15 plus", lead=0.56)
        self.play(FadeOut(focus), GrowFromEdge(accepted, LEFT),
                  LaggedStart(*(FadeIn(part) for part in (values[0], signs[0], values[1], signs[1], values[2])),
                              lag_ratio=0.20), run_time=1.25)
        self.at("equals 30")
        self.play(FadeIn(label("= 30 bright cells", -3.35, -1.12, 49, CYAN),
                         shift=UP * 0.12), run_time=0.60)
        self.finish()


def overlap_world():
    plot = chart_plot()
    dim = bars(plot, OVERLAP_DIM, DIM, split=-1)
    bright = bars(plot, OVERLAP_BRIGHT, CYAN, split=1)
    title = heading("Overlapping peaks (schematic)")
    a = gate(plot, GATE_A, "A")
    b = gate(plot, GATE_B, "B")
    plot.set_z_index(2)
    dim.set_z_index(3)
    bright.set_z_index(3)
    a.set_z_index(4)
    b.set_z_index(4)
    return card(), plot, dim, bright, title, a, b


def predict_labels():
    goal = label(GOAL, -3.35, 0.43, 36)
    question = question_card(QUESTION, y=-1.04, left=-6.22, max_w=5.72, size=32, color="#FFE09B")
    return goal, question


class S07PredictQ(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        panel, plot, dim, bright, title, a, b = overlap_world()
        goal, question = predict_labels()
        self.add(panel, plot, dim)
        self.at("in this drawing")
        self.play(*(GrowFromEdge(rect, DOWN) for rect in bright), run_time=1.65)
        self.play(FadeIn(title), run_time=0.53)
        self.at("keep dim untagged", lead=0.48)
        self.play(FadeIn(goal), run_time=0.68)
        self.at("place the dividing line", lead=0.6)
        self.play(FadeIn(question), Create(a[0]), FadeIn(a[1]), Create(b[0]), FadeIn(b[1]), run_time=0.86)
        self.finish()


class S08PredictPause(NarratedScene):
    """Give both candidate lines the same brief neutral highlight."""

    def construct(self):
        self.camera.background_color = SLATE
        panel, plot, dim, bright, title, a, b = overlap_world()
        self.add(panel, plot, dim, bright, title, a, b, *predict_labels())
        self.wait(0.80)
        halos = VGroup(*(range_tint(plot, boundary - 0.43, boundary + 0.43, BEAM, 0.44)
                         for boundary in (GATE_A, GATE_B))).set_z_index(1)
        self.play(FadeIn(halos), run_time=0.55)
        self.wait(0.80)
        self.play(FadeOut(halos), run_time=0.55)
        self.wait(self.narration_s - self.elapsed())


class S09PredictReveal(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        panel, plot, dim, bright, title, a, b = overlap_world()
        goal, question = predict_labels()
        overlap_note = label("Overlap prevents\na clean split", -3.35, 0.43, 40)
        self.add(panel, plot, dim, bright, title, a, b, goal, question)
        self.at("the overlap makes", lead=0.5)
        overlap = range_tint(plot, 4.0, 6.0, "#BECBE1", 0.38).set_z_index(1)
        self.play(swap(goal, overlap_note, run_time=0.85), FadeOut(question),
                  FadeIn(overlap), run_time=0.85)
        self.at("if you chose b")
        accepted_b = range_tint(plot, GATE_B, 9.85, GREEN, 0.44).set_z_index(1)
        self.play(b.animate.set_color(GREEN), FadeOut(overlap),
                  GrowFromEdge(accepted_b, LEFT), run_time=0.60)
        self.at("line b keeps")
        kept = list(bright)[2:]
        self.play(accepted_b.animate.set_fill(GREEN, opacity=0.70),
                  *(rect.animate.set_fill("#A0F6FF") for rect in kept), run_time=0.73)
        self.at("but misses dimmer")
        missed_note = label("Target cells missed", -3.35, -1.03, 36, ORANGE)
        missed = range_tint(plot, 4.44, GATE_B, ORANGE, 0.42).set_z_index(1)
        self.play(bright[0].animate.set_fill(ORANGE), bright[1].animate.set_fill(ORANGE), FadeIn(missed),
                  *(rect.animate.set_fill(CYAN) for rect in kept), FadeIn(missed_note), run_time=0.8)
        self.at("line a is tempting")
        accepted_a = range_tint(plot, GATE_A, 9.85, GREEN, 0.44).set_z_index(1)
        self.play(a.animate.set_color(GREEN), b.animate.set_color(TEXT), FadeOut(missed_note),
                  FadeOut(missed), ReplacementTransform(accepted_b, accepted_a),
                  bright[0].animate.set_fill(CYAN), bright[1].animate.set_fill(CYAN), run_time=0.8)
        self.at("it catches more")
        self.play(accepted_a.animate.set_fill(GREEN, opacity=0.68),
                  *(rect.animate.set_fill("#A0F6FF") for rect in bright), run_time=0.7)
        self.at("some dim cells")
        counted = label("Dim cells counted", -3.35, -1.03, 36, RED)
        contamination = range_tint(plot, 4, 6, RED, 0.57).set_z_index(2)
        self.play(dim[-2].animate.set_fill(RED), dim[-1].animate.set_fill(RED), FadeIn(contamination),
                  FadeIn(counted), run_time=0.9)
        self.finish()


def comparison():
    """Ordinal comparison from the narrated finding, with no numeric scale."""
    panel = card().set_z_index(-1)
    title = heading("Dan and colleagues · 2021", size=30)
    subtitle = label("Memory B cells that\nbound spike antigen", 3.28, 1.84, 29)
    axes = VMobject(color=TEXT, stroke_width=3).set_points_as_corners(
        [point(0.95, 1.11), point(0.95, -1.79), point(5.61, -1.79)])
    columns = VGroup()
    for x, height in [(2.06, 1.16), (4.48, 2.46)]:
        columns.add(Rectangle(width=1.31, height=height, stroke_width=0,
                              fill_color=CYAN, fill_opacity=1).move_to(point(x, -1.79 + height / 2)))
    times = VGroup(label("1 month", 2.06, -2.19, 29), label("6 months", 4.48, -2.19, 29))
    scale_note = label("Schematic", 3.28, -2.65, 28)
    more = label("More at 6 months", 4.37, 1.16, 29, BEAM)
    return VGroup(panel, title, subtitle, axes, times, scale_note), columns, more


class S10ExampleDan(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        clock = ValueTracker(0)
        clock.add_updater(lambda tracker, dt: tracker.increment_value(dt))
        events = [(0.28 + i * 0.45 + (i % 3) * 0.045, i >= 34 and i % 3 != 0, None)
                  for i in range(62)]
        beam = laser()
        edge = ValueTracker(5.9)
        flow = stream(clock, events, stop_x=edge, radius=0.54, speed=4.72)
        panel, columns, more = comparison()
        title = panel[1]
        title_position = title.get_center()
        title.move_to(point(0, 2.59))
        self.add(clock, edge, beam, flow)
        self.at("2021 dan", lead=0)
        self.play(FadeIn(title), run_time=0.65)
        self.at("memory b cells")
        memory = label("Memory B cells", -3.22, 1.53, 40)
        self.play(FadeIn(memory), run_time=0.68)
        self.at("used fluorescent spike")
        tag_label = label("Fluorescent spike\nantigen", -3.28, -1.75, 34, CYAN)
        tag = tag_shape(0.86).next_to(tag_label, LEFT, buff=0.25)
        self.play(FadeIn(tag), FadeIn(tag_label), run_time=0.62)
        self.at("bound the spike", lead=0)
        self.play(edge.animate.set_value(-0.48), memory.animate.shift(UP * 0.72),
                  title.animate.move_to(title_position), run_time=0.88)
        self.at("they found more", lead=0.2)
        self.play(FadeIn(VGroup(panel[0], *panel[2:])), FadeOut(tag), FadeOut(tag_label),
                  *(GrowFromEdge(column, DOWN) for column in columns), run_time=1.13)
        self.at("six months than", lead=0.07)
        self.play(FadeIn(more), run_time=0.55)
        self.finish()


class S11Limit(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        clock = ValueTracker(0)
        clock.add_updater(lambda tracker, dt: tracker.increment_value(dt))
        panel, columns, more = comparison()
        chart = VGroup(panel, columns, more)
        events = [(0.32 + i * 0.45 + (i % 3) * 0.045, i % 3 != 0, None) for i in range(21)]
        beam = laser()
        flow = stream(clock, events, radius=0.54, speed=4.72)
        memory = label("Memory B cells", -3.22, 2.25, 40)
        self.add(clock, beam, flow, chart, memory)
        self.at("counts the tagged")
        scope = label("Counts the tagged cells\nit can pick out", -3.22, 2.18, 34)
        self.play(swap(memory, scope, run_time=0.95),
                  Indicate(columns, color=BEAM, scale_factor=1.015), run_time=0.95)
        self.at("still counting memory")
        limit = label("Not a measure of protection", 0, 3.34, 39)
        self.play(FadeIn(limit), FadeOut(scope), panel[0].animate.set_fill("#394656"),
                  columns.animate.set_fill("#3A9BAA"), run_time=0.78)
        self.at("measure of protection", lead=-0.38)
        self.play(FadeOut(chart), FadeOut(limit), FadeOut(flow), run_time=0.57)
        _, end_cells = paused_stream()
        self.play(FadeIn(end_cells), beam.animate.become(laser(half_height=1.72)), run_time=0.45)
        self.finish()


class S12End(EndCard):
    LINE = "Tag cells to glow and count them one by one."
