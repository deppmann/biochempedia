"""Calcium imaging, synchronized to the supplied word timings."""
from bp_parts import *

# Reference palette: yellow electrical activity; green sensor light;
# blue-gray cell outlines and optics. Script overrides: orange calcium,
# pale blue-gray water. Yellow also denotes the incident retina stimulus.
ORANGE = "#F29E4C"
WATER = "#BACEDC"
CELL_FILL = "#3B5961"
FIELD = "#2D4149"
BARREL = "#385D4D"
ARM = "#B58CD9"
LOW_GLOW = 0.24
HOOK_GLOW = 1.36
HIGH_GLOW = 1.48
FIRST = 1.15
SECOND = 2.05
MASK_TIME = 1.75
END_TIME = 6.0
PEAK_DELAY = np.log(1.22 / 0.24) / (1 / 0.24 - 1 / 1.22)
QUESTION = "Back to zero, or still bright?"
CELL_CENTER = (-4.85, -0.15)


def p(x, y):
    return np.array([x, y, 0.0])


def label(text, x, y, color=TEXT, size=32):
    return T(text, size, color).move_to(p(x, y))


def schematic():
    return scope_tag("schematic", color=TEXT, size=24).set_y(-3.53)


def panel(width, height, at, color=FIELD, stroke_color=GREY, stroke_width=2):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.18,
        fill_color=color, fill_opacity=1, stroke_color=stroke_color,
        stroke_width=stroke_width,
    ).move_to(at)


GLOW_LAYERS = ((1, 0.16), (0.78, 0.20), (0.57, 0.29), (0.36, 0.42), (0.17, 0.72))


def lamp(radius, strength):
    disks = VGroup(*[
        Circle(radius=radius * scale, stroke_width=0, fill_color=GREEN)
        for scale, _ in GLOW_LAYERS
    ])
    set_glow(disks, strength)
    return disks


def set_glow(disks, strength):
    for disk, (_, opacity) in zip(disks, GLOW_LAYERS):
        disk.set_fill(opacity=min(1, strength * opacity))


def glow_change(disks, start, end):
    return UpdateFromAlphaFunc(disks, lambda mob, a: set_glow(mob, interpolate(start, end, a)))


def cell_light(cell, strength):
    set_glow(cell[1], strength)
    signal = np.clip((strength - LOW_GLOW) / 1.2, 0, 1)
    cell[0].set_fill(interpolate_color(ManimColor(CELL_FILL), ManimColor(GREEN), signal * 0.91))


def cell_change(cell, start, end):
    return UpdateFromAlphaFunc(cell, lambda mob, a: cell_light(mob, interpolate(start, end, a)))


def neuron(at, scale=1, strength=LOW_GLOW, angle=0):
    """Reference soma silhouette used in the field, zoom, and microscope."""
    outline = VMobject(stroke_color=GREY, stroke_width=3.5,
                       fill_color=CELL_FILL, fill_opacity=1)
    outline.set_points_smoothly([p(*xy) for xy in (
        (-0.52, 0.55), (-0.83, 1.04), (-1.20, 1.35), (-0.81, 1.20),
        (-0.25, 0.76), (0.18, 0.79), (0.36, 1.23), (0.55, 1.65),
        (0.48, 1.12), (0.58, 0.69), (0.87, 0.46), (1.37, 0.50),
        (1.02, 0.30), (0.76, 0.00), (0.54, -0.55), (0.36, -1.26),
        (0.46, -1.87), (0.24, -1.47), (0.12, -0.77), (-0.31, -0.64),
        (-0.66, -0.45), (-1.12, -0.62), (-1.42, -0.89), (-1.19, -0.53),
        (-0.71, -0.22), (-0.70, 0.20), (-0.52, 0.55),
    )])
    outline.rotate(angle, about_point=ORIGIN)
    cell = VGroup(outline, lamp(0.65, strength)).scale(scale, about_point=ORIGIN).shift(p(*at))
    cell_light(cell, strength)
    return cell


def neuron_field(strength=LOW_GLOW):
    return VGroup(*[
        neuron((x, y), scale, strength if i == 0 else LOW_GLOW, angle)
        for i, (x, y, scale, angle) in enumerate((
            (-0.15, 0.42, 1.23, 0.03),
            (-4.9, 1.24, 0.86, 0.30), (-2.73, 0.12, 0.72, -0.31),
            (2.83, 0.84, 0.91, 0.31), (5.13, -0.98, 0.94, -0.36),
            (-3.94, -1.98, 0.80, -0.68),
        ))
    ])


class S01Hook(SpokenScene, TitleCard):
    # The script places the title over its spoken hook.
    TITLE = "Calcium Imaging: Watching Neurons Fire"
    LESSON = "Calcium imaging, photometry and optical recording of activity"

    @classmethod
    def title_label(cls):
        return T(cls.TITLE, 43, WHITE, font=TITLE_FONT).move_to(p(-0.37, 3.28))

    def construct(self):
        cells = neuron_field()
        title = self.title_label()
        tag = schematic()
        self.add(cells)
        self.at("calcium imaging tracks")
        self.play(AnimationGroup(
            FadeIn(title, run_time=0.22),
            cell_change(cells[0], LOW_GLOW, 0.66).set_run_time(3.5).set_rate_func(linear),
        ))
        self.at("through calcium driven")
        self.play(cell_change(cells[0], 0.66, 1.17), run_time=2.38, rate_func=linear)
        self.at("schematic shows")
        self.play(FadeIn(tag), cell_change(cells[0], 1.17, HOOK_GLOW), run_time=0.54, rate_func=linear)
        self.finish()


class S01bTitle(TitleCard):
    LESSON = "Calcium imaging, photometry and optical recording of activity"
    TITLE = "Calcium Imaging: Watching Neurons Fire"


def dot_cluster(positions, color, radius=0.10):
    return VGroup(*[Dot(p(x, y), radius=radius, color=color) for x, y in positions])


class S02Calcium(SpokenScene):
    def construct(self):
        cells = neuron_field(HOOK_GLOW)
        cell = cells[0]
        self.add(*cells, schematic())
        self.at("start with living neurons")
        self.play(*[FadeOut(other) for other in cells[1:]],
                  Transform(cell, neuron((0, 0.12), 1.91, LOW_GLOW)), run_time=3.6, rate_func=linear)
        flash = cell[0].copy().set_stroke(YELLOW, width=12).set_fill(YELLOW, opacity=0.42)
        ions = dot_cluster(((-0.57, 0.70), (-0.18, 1.06), (0.35, 0.83),
                            (0.66, 0.38), (-0.24, 0.29), (0.25, 0.12)), ORANGE, 0.17)
        self.at("when a neuron fires")
        self.play(Create(flash), run_time=0.46)
        self.play(LaggedStart(*[GrowFromCenter(dot) for dot in ions], lag_ratio=0.47),
                  flash.animate.set_stroke(width=4, opacity=0.56).set_fill(opacity=0.07), run_time=3.0)
        self.at("a spike")
        spike = place_label(T("Spike", 36, YELLOW), cell, dirs=(LEFT,), buff=0.60)
        self.play(FadeIn(spike), FadeOut(flash), run_time=0.5)
        self.at("firing raises calcium")
        calcium = label("Calcium", 3.62, 0.75, ORANGE, 36)
        self.play(FadeOut(spike), FadeIn(calcium), run_time=0.45)
        # Calcium stays in the soma after the electrical flash is gone.
        self.play(ions.animate.shift(p(0.09, -0.49)).scale(1.31),
                  cell_change(cell, LOW_GLOW, 0.56), run_time=3.7)
        self.finish()


def sensor(x):
    """Flat cartoon of the barrel opening, arm, and partner strip."""
    barrel = Polygon(*[p(x + dx, y) for dx, y in (
        (1.06, 0.35), (1.06, 1.05), (0.65, 1.40), (-1.36, 1.40),
        (-1.81, 0.96), (-1.81, -1.02), (-1.36, -1.46), (0.65, -1.46),
        (1.06, -1.12), (1.06, -0.39), (0.60, -0.39), (0.60, -0.99),
        (-1.35, -0.99), (-1.35, 0.93), (0.60, 0.93), (0.60, 0.35),
    )], stroke_width=2.5, stroke_color=GREEN, fill_color=BARREL, fill_opacity=1)
    core = lamp(0.94, 0.72).move_to(p(x - 0.52, -0.03))
    arm = VMobject(stroke_color=ARM, stroke_width=15).set_points_smoothly([
        p(x + 0.69, 1.29), p(x + 1.26, 1.43), p(x + 1.78, 1.28), p(x + 2.03, 1.03),
    ])
    strip = RoundedRectangle(width=0.24, height=0.65, corner_radius=0.12,
                             fill_color=TEXT, fill_opacity=1, stroke_width=0).move_to(p(x + 1.12, 0.01))
    return VGroup(barrel, core, arm, strip)


def water_cluster(x):
    return dot_cluster(((x, 0.17), (x + 0.26, -0.14), (x + 0.54, 0.08)), WATER, 0.135)


class S03Sensor(SpokenScene):
    def construct(self):
        layout = TwoPanel("Low calcium", "More calcium", colors=(GREY, GREEN),
                          top=2.82, bottom=-2.88, width=12.65, gap=0.45, size=34)
        left_x, right_x = [layout.area(side)[0][0] for side in ("left", "right")]
        low, high = sensor(left_x), sensor(right_x)
        low_water = water_cluster(left_x + 1.58)
        water_label = label("Water", left_x + 1.25, -1.87, WATER)
        calcium = dot_cluster(((right_x + 1.51, 0.36), (right_x + 1.82, 0.50),
                               (right_x + 2.05, 0.24)), ORANGE, 0.155)
        calcium_label = label("Calcium", right_x + 1.25, -1.87, ORANGE)
        high_water = water_cluster(right_x + 1.84).shift(DOWN * 0.48)
        excluded = label("Water", right_x + 1.77, -1.15, WATER)
        name = label("GCaMP", right_x, -2.29, GREEN, 38)
        self.add(schematic(), layout[0], low)
        self.at("at low calcium")
        self.play(FadeIn(layout[1]), run_time=0.46)
        self.at("an open gap")
        self.play(Indicate(low[0], color="#C1EAAF", scale_factor=1.10), run_time=1.7)
        self.at("water reaches its")
        self.play(FadeIn(low_water), FadeIn(water_label), run_time=0.42)
        self.play(low_water.animate.shift(LEFT * 2.38),
                  glow_change(low[1], 0.72, 0.32), low[0].animate.set_fill("#263F36"),
                  run_time=3.2, rate_func=linear)
        self.at("when there's more calcium")
        self.play(FadeIn(layout[2]), FadeIn(high), run_time=0.7)
        self.play(FadeIn(layout[3]), run_time=0.42)
        self.at("some of it sticks")
        self.play(FadeIn(calcium), FadeIn(calcium_label), run_time=0.46)
        self.play(calcium.animate.shift(p(-0.12, 0.81)),
                  high[2].animate.set_stroke(width=23), run_time=2.65)
        self.at("the arm wraps")
        x = right_x
        wrapped = VMobject(stroke_color=ARM, stroke_width=16).set_points_smoothly([
            p(x + 0.69, 1.29), p(x + 1.37, 0.91), p(x + 1.48, 0.30),
            p(x + 1.36, -0.37), p(x + 0.94, -0.45), p(x + 0.82, -0.04),
            p(x + 1.04, 0.30),
        ])
        self.play(FadeOut(calcium_label), Transform(high[2], wrapped),
                  calcium.animate.shift(p(-0.43, -0.85)), run_time=2.76)
        self.at("shutting water out")
        self.play(FadeIn(high_water), FadeIn(excluded), run_time=0.38)
        self.play(high_water.animate.shift(RIGHT * 0.30), run_time=0.55)
        self.at("so the sensor brightens")
        self.play(glow_change(high[1], 0.72, 1.55),
                  high[0].animate.set_fill(GREEN).set_stroke("#D1F6BC", width=5), run_time=2.25)
        self.at("called gcamp")
        self.play(FadeIn(name), run_time=0.45)
        self.finish()


def calcium_response(t, spikes=(FIRST,)):
    """Reference's normalized two-exponential kernel, summed for nearby spikes."""
    rise, decay = 0.24, 1.22
    normalizer = np.exp(-PEAK_DELAY / decay) - np.exp(-PEAK_DELAY / rise)
    return sum(
        (np.exp(-(t - spike) / decay) - np.exp(-(t - spike) / rise)) / normalizer
        for spike in spikes if t > spike
    )


def overlap(t):
    return calcium_response(t, (FIRST, SECOND))


def electrical(t, spikes):
    return max(np.exp(-0.5 * ((t - spike) / 0.045) ** 2) for spike in spikes)


def sweep(scene, tracker, stop, seconds):
    scene.play(tracker.animate.set_value(stop), run_time=seconds, rate_func=linear)


def lens():
    x = CELL_CENTER[0]
    return VGroup(
        panel(1.2, 0.64, p(x, 2.40), color="#536774", stroke_width=3),
        Ellipse(width=1.10, height=0.24, fill_color=FIELD, fill_opacity=1,
                stroke_color=GREY, stroke_width=3).move_to(p(x, 2.07)),
    )


def microscope(strength=LOW_GLOW):
    cell = neuron(CELL_CENTER, 0.91, strength)
    return cell, lens()


def graph_board(left, right, center_y, height):
    return panel(right - left, height, p((left + right) / 2, center_y), stroke_width=0)


def optical_plot(left, bottom=-2.44, top=0.08):
    plot = Plot(box=(left, 6.08, bottom - 0.23, top), xr=(0, END_TIME),
                yr=(-0.15, 1.75), color=GREY, stroke=2.6)
    return plot


def zero_mark(plot):
    return T("0", 30).next_to(plot.pt(0, 0), LEFT, buff=0.16)


def time_label(plot):
    return label("Time (seconds)", (plot.x0 + plot.x1) / 2, -3.05, TEXT, 31)


def scope_cells():
    return VGroup(*[
        neuron((x, y), s, angle=a) for x, y, s, a in (
            (-5.88, 0.92, 0.46, -0.40), (-3.81, 0.71, 0.43, 0.45),
            (-5.92, -1.78, 0.47, -0.52), (-3.69, -1.79, 0.47, 0.75),
        )
    ])


def response_area(plot, fn, start, end):
    """Shading shows the changing height of the sensor trace above baseline."""
    end = max(end, start + 0.0001)
    samples = [plot.pt(t, fn(t)) for t in np.linspace(start, end, 95)]
    return Polygon(plot.pt(start, 0), *samples, plot.pt(end, 0),
                   color=GREEN, fill_opacity=0.50, stroke_width=0)


def live_area(plot, fn, tracker, start=FIRST):
    return always_redraw(lambda: response_area(plot, fn, start, tracker.get_value()))


class S04Trace(SpokenScene):
    def construct(self):
        cell, objective = microscope()
        neighbors = scope_cells()
        plot = optical_plot(-2.46, top=2.32)
        board = graph_board(-3.14, 6.43, -0.07, 5.52)
        baseline = plot.hline(0)
        y_name = label("Brightness change", -2.88, 0.81, GREEN, 30).rotate(PI / 2)
        zero = zero_mark(plot)
        x_name = time_label(plot)
        time = ValueTracker(FIRST)
        trace = plot.live_curve(calcium_response, time, color=GREEN, width=7)
        self.add(cell, neighbors, objective, board, plot, baseline, trace, schematic())
        self.at("as one cell brightens")
        cell.add_updater(lambda mob: cell_light(mob, LOW_GLOW + 1.12 * calcium_response(time.get_value())))
        self.add(live_area(plot, calcium_response, time))
        self.bring_to_front(trace)
        sweep(self, time, FIRST + PEAK_DELAY, 3.85)
        self.at("as the cell dims")
        sweep(self, time, 2.7, 3.55)
        self.at("time in seconds")
        self.play(FadeIn(x_name), time.animate.set_value(3.5), run_time=3.15, rate_func=linear)
        self.at("zero marks the")
        self.play(FadeIn(zero), time.animate.set_value(4.65), run_time=2.85, rate_func=linear)
        self.at("up the side")
        self.play(FadeIn(y_name), time.animate.set_value(END_TIME), run_time=2.12, rate_func=linear)
        self.at("how far light rises")
        measure = response_area(plot, calcium_response, FIRST, FIRST + PEAK_DELAY + 0.6)
        measure.set_fill(GREEN, opacity=0.90)
        self.play(FadeIn(measure, scale=0.96), run_time=0.9)
        self.play(FadeOut(measure), run_time=1.25)
        self.finish()


def recordings(left):
    """Aligned electrical and optical tracks, with the same time domain and landmarks."""
    lower = optical_plot(left)
    upper = Plot(box=(left, 6.08, 0.84, 2.18), xr=(0, END_TIME), yr=(0, 1.16),
                 color=GREY, stroke=2.6)
    mapping = (left + 6.08) / 2
    electrical_axes = VGroup(graph_board(left - 0.28, 6.44, 1.67, 2.03), upper,
                             label("Electrical recording", mapping, 2.35, YELLOW, 33))
    optical_axes = VGroup(graph_board(left - 0.52, 6.44, -1.08, 3.30), lower,
                          lower.hline(0), zero_mark(lower), time_label(lower),
                          label("Brightness change", 3.72, 0.26, GREEN, 33))
    return upper, lower, electrical_axes, optical_axes


def recording_tip():
    x, y = CELL_CENTER
    return VGroup(
        Line(p(x + 1.90, y + 1.33), p(x + 0.99, y + 0.52), stroke_color=GREY, stroke_width=10),
        Line(p(x + 0.99, y + 0.52), p(x + 0.68, y + 0.30), stroke_color=YELLOW, stroke_width=4),
    )


def guide(upper, lower, time):
    x = upper.pt(time, 0)[0]
    return DashedLine(p(x, upper.y0 - 0.05), p(x, lower.pt(0, 0)[1]),
                      dash_length=0.13, color=TEXT, stroke_width=2, stroke_opacity=0.48)


class S05Control(SpokenScene):
    def construct(self):
        upper, lower, electric_axes, optical_axes = recordings(-2.46)
        cell, objective = microscope(0.33)
        carried = optical_plot(-2.46, top=2.32)
        previous = VGroup(response_area(carried, calcium_response, FIRST, END_TIME),
                          carried.curve(calcium_response, color=GREEN, width=7))
        smaller = VGroup(response_area(lower, calcium_response, FIRST, END_TIME),
                         lower.curve(calcium_response, color=GREEN, width=7))
        self.add(cell, objective, schematic(), optical_axes[0], previous)
        self.at("this glow tracks calcium")
        self.play(Transform(previous, smaller), FadeIn(VGroup(*optical_axes[1:3])),
                  FadeIn(VGroup(*optical_axes[3:])), cell_change(cell, 0.33, HIGH_GLOW),
                  run_time=2.1)
        light_time = ValueTracker(0.45)
        optical = lower.live_curve(calcium_response, light_time, color=GREEN, width=7)
        self.play(FadeOut(previous), FadeIn(optical),
                  cell_change(cell, HIGH_GLOW, LOW_GLOW), run_time=1.6)
        self.at("to check the glow")
        self.play(FadeIn(recording_tip(), shift=DL * 0.25), run_time=1.16)
        sweep(self, light_time, FIRST - 0.19, 2.85)
        self.at("the yellow line")
        clock = ValueTracker(0.45)
        electric = upper.live_curve(lambda t: electrical(t, (FIRST,)), clock, color=YELLOW, width=8)
        electric_axes[0].set_fill("#494A35")
        self.play(FadeIn(VGroup(*electric_axes, electric)), run_time=0.65)
        sweep(self, clock, FIRST - 0.33, 2.0)
        self.at("it shows the spikes")
        self.play(clock.animate.set_value(FIRST - 0.14), light_time.animate.set_value(FIRST),
                  electric_axes[0].animate.set_fill(FIELD), run_time=3.66, rate_func=linear)
        self.at("one confirmed isolated spike")
        sweep(self, clock, FIRST + 0.14, 1.42)
        spike_label = label("Isolated spike", 0.91, 1.63, YELLOW, 31)
        self.play(FadeIn(spike_label), Create(guide(upper, lower, FIRST)), run_time=0.42)
        self.at("one green rise")
        cell.add_updater(lambda mob: cell_light(mob, LOW_GLOW + 1.22 * calcium_response(light_time.get_value())))
        self.add(live_area(lower, calcium_response, light_time))
        self.bring_to_front(optical)
        sweep(self, light_time, FIRST + PEAK_DELAY, 0.85)
        self.play(light_time.animate.set_value(4.25), clock.animate.set_value(END_TIME),
                  run_time=2.38, rate_func=linear)
        self.at("this check applies")
        self.finish()


def wide_recordings():
    return recordings(-5.54)


def two_spikes(upper):
    return upper.curve(lambda t: electrical(t, (FIRST, SECOND)), color=YELLOW, width=6, n=430)


def prediction_mask(lower):
    left = lower.pt(MASK_TIME, 0)[0]
    right = 6.23
    return VGroup(
        panel(right - left, 2.30, p((left + right) / 2, -1.22),
              color="#1B242E", stroke_color=GOLD, stroke_width=2),
        label("?", (left + right) / 2, -1.17, GOLD, 55),
    )


def prediction_prompt():
    return question_card(QUESTION, y=3.30, size=37)


def prediction_frame():
    upper, lower, electric, optical = wide_recordings()
    first = lower.curve(calcium_response, x1=MASK_TIME, color=GREEN, width=7)
    first = VGroup(response_area(lower, calcium_response, FIRST, MASK_TIME), first)
    mask = prediction_mask(lower)
    mask[0].set_fill("#514833")
    return (electric, optical, two_spikes(upper), first, mask,
            guide(upper, lower, SECOND), prediction_prompt(), schematic())


class S06Predict(SpokenScene):
    def construct(self):
        upper, lower, electric, optical = wide_recordings()
        clock = ValueTracker(0.35)
        light_time = ValueTracker(FIRST)
        live_spikes = upper.live_curve(lambda t: electrical(t, (FIRST, SECOND)), clock,
                                      color=YELLOW, width=6)
        partial = VGroup(live_area(lower, calcium_response, light_time),
                         lower.live_curve(calcium_response, light_time, color=GREEN, width=7))
        mask = prediction_mask(lower)
        marker = guide(upper, lower, SECOND)
        self.add(electric, optical, live_spikes, partial, schematic())
        self.at("now this cell fires")
        sweep(self, clock, FIRST + 0.12, 1.48)
        self.play(clock.animate.set_value(SECOND + 0.16),
                  light_time.animate.set_value(FIRST + PEAK_DELAY), run_time=1.27, rate_func=linear)
        self.play(FadeIn(marker), clock.animate.set_value(END_TIME),
                  light_time.animate.set_value(MASK_TIME - 0.045), run_time=1.35, rate_func=linear)
        self.remove(live_spikes)
        self.add(two_spikes(upper))
        self.at("we mask the green trace")
        self.play(GrowFromEdge(mask[0], RIGHT), run_time=2.65)
        self.play(FadeIn(mask[1]), run_time=0.43)
        self.bring_to_front(marker)
        self.at("watch how slowly")
        sweep(self, light_time, MASK_TIME, 2.65)
        self.at("when the second spike hits")
        electrical_focus = upper.curve(lambda t: electrical(t, (SECOND,)), x0=SECOND - 0.17,
                                       x1=SECOND + 0.17, color=YELLOW, width=13)
        self.play(Create(electrical_focus), electric[0].animate.set_fill("#494A35"), run_time=1.28)
        self.at("will the glow return")
        self.play(FadeIn(prediction_prompt()), FadeOut(electrical_focus),
                  electric[0].animate.set_fill(FIELD), run_time=1.42)
        self.at("stay bright")
        self.play(mask[0].animate.set_fill("#514833"), run_time=3.37, rate_func=linear)
        self.finish()


class S07Think(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*prediction_frame())
        self.wait(float(os.environ["KX_DURATION"]))


def glow_trace(lower):
    return VGroup(response_area(lower, overlap, FIRST, END_TIME),
                  lower.curve(overlap, color=GREEN, width=7))


def follow_response(scene, plot, fn, start, end, seconds):
    clock = ValueTracker(start)
    area = always_redraw(lambda: response_area(
        plot, fn, max(FIRST, clock.get_value() - 0.83), clock.get_value()
    ).set_fill(GREEN, opacity=0.84))
    scene.add(area)
    sweep(scene, clock, end, seconds)
    scene.remove(area)


def emphasis(plot, fn, start, end, color, width=14):
    return plot.curve(fn, x0=start, x1=end, color=color, width=width, opacity=0.68, n=180)


class S08Reveal(SpokenScene):
    def construct(self):
        electric, optical, spikes, partial, mask, marker, prompt, tag = prediction_frame()
        upper, lower, *_ = wide_recordings()
        self.add(electric, optical, spikes, partial, mask, marker, prompt, tag)
        time = ValueTracker(MASK_TIME)
        rest = lower.live_curve(overlap, time, color=GREEN, width=7, x0=MASK_TIME)
        self.at("now you can see")
        self.play(FadeOut(mask), FadeOut(prompt), run_time=0.38, rate_func=linear)
        self.add(rest)
        self.add(live_area(lower, overlap, time, start=MASK_TIME))
        self.bring_to_front(rest, marker)
        sweep(self, time, SECOND + PEAK_DELAY + 0.15, 0.99)
        name = label("Responses overlap", 2.63, -0.51, GREEN)
        self.at("responses overlap")
        self.play(FadeIn(name), time.animate.set_value(3.56), run_time=1.5)
        self.at("if you pick still bright")
        sweep(self, time, 4.95, 3.17)
        self.at("the first glow stayed")
        remaining = Line(lower.pt(SECOND - 0.07, 0), lower.pt(SECOND - 0.07, overlap(SECOND - 0.07)),
                         stroke_color=GREEN, stroke_width=11, stroke_opacity=0.70)
        leftover = response_area(lower, calcium_response, FIRST, SECOND - 0.07).set_fill(GREEN, opacity=0.87)
        self.play(GrowFromEdge(remaining, DOWN), FadeIn(leftover),
                  time.animate.set_value(END_TIME), run_time=1.58)
        self.at("the second response stacked")
        stack = response_area(lower, overlap, SECOND, SECOND + PEAK_DELAY + 0.42).set_fill(GREEN, opacity=0.87)
        self.play(FadeOut(VGroup(remaining, leftover)), GrowFromEdge(stack, LEFT), run_time=2.2)
        self.play(FadeOut(stack), run_time=0.85)
        self.at("the two electrical spikes")
        highlights = VGroup(*[
            emphasis(upper, lambda t: electrical(t, (FIRST, SECOND)),
                     spike - 0.11, spike + 0.11, YELLOW) for spike in (FIRST, SECOND)
        ])
        self.play(FadeIn(highlights), electric[0].animate.set_fill("#494A35"), run_time=0.83)
        self.play(FadeOut(highlights), electric[0].animate.set_fill(FIELD), run_time=1.72)
        self.at("the glow fades slowly")
        follow_response(self, lower, overlap, SECOND + PEAK_DELAY + 0.12, 5.85, 2.24)
        self.finish()


class S09Limit(SpokenScene):
    def construct(self):
        upper, lower, electric, optical = wide_recordings()
        electrical_track = VGroup(electric, two_spikes(upper))
        marker = guide(upper, lower, SECOND)
        name = label("Responses overlap", 2.63, -0.51, GREEN)
        trace = glow_trace(lower)
        self.add(electrical_track, optical, marker, trace, name, schematic())
        self.at("if we hide")
        self.play(FadeOut(electrical_track), FadeOut(marker), FadeOut(name), run_time=0.77)
        self.at("the brightness trace alone")
        limit = label("Brightness trace alone: spike count unclear", 0.45, 1.22, GREEN, 36)
        self.play(FadeIn(limit), run_time=0.65)
        follow_response(self, lower, overlap, FIRST, 5.72, 3.75)
        self.at("bring the yellow track")
        self.play(FadeOut(limit), run_time=0.42)
        self.play(FadeIn(electrical_track), FadeIn(marker), run_time=1.65)
        self.at("when glow fades slowly")
        follow_response(self, lower, overlap, FIRST, 4.05, 5.55)
        self.at("one bright swell")
        self.finish()


RETINA_LAYOUT = ((-3.90, 1.27), (-0.26, 1.22), (3.40, 1.23),
                 (-3.35, -1.31), (0.29, -1.32), (3.95, -1.25))
RETINA_PATTERNS = (0, 1, 0, 1, 0, 1)


class S10Retina(SpokenScene):
    def construct(self):
        cells = VGroup(*[
            neuron(at, 0.76, angle=0.33 * (-1) ** i)
            for i, at in enumerate(RETINA_LAYOUT)
        ])
        stimulus = RoundedRectangle(width=0.36, height=4.15, corner_radius=0.10,
                                    stroke_color=YELLOW, stroke_width=2,
                                    fill_color=YELLOW, fill_opacity=0.88).move_to(p(-6.03, -0.04))
        source = T("Baden and colleagues, 2016", 28).move_to(p(-6.32, -3.51), aligned_edge=LEFT)
        retina = label("Mouse retina", 0, 3.32, TEXT, 37)
        light = label("Light", -5.84, 2.53, YELLOW, 30)
        self.add(schematic())
        self.at("even without spike counts")
        self.play(LaggedStart(*[FadeIn(cell) for cell in cells], lag_ratio=0.28), run_time=2.4)
        self.at("which cells brighten")
        self.play(*[cell_change(cells[i], LOW_GLOW, 0.85) for i in (0, 2, 4)], run_time=1.62)
        self.play(*[cell_change(cells[i], 0.85, LOW_GLOW) for i in (0, 2, 4)], run_time=1.35)
        self.at("in 2016")
        self.play(FadeIn(source), run_time=0.74)
        self.at("used it in")
        self.play(cells.animate.scale(1.12), run_time=2.93)
        self.at("mouse retina")
        self.play(FadeIn(retina), cells.animate.shift(RIGHT * 0.40), run_time=0.7)
        self.at("some cells brightened")
        self.play(FadeOut(retina), run_time=0.73)
        self.at("to light", lead=0)
        self.play(FadeIn(stimulus), FadeIn(light), run_time=0.30)
        self.play(*[cell_change(cells[i], LOW_GLOW, 1.55) for i in (0, 2, 4)], run_time=1.38)
        self.at("others responded differently")
        self.play(stimulus.animate.set_fill(opacity=0.17),
                  *[cell_change(cells[i], 1.55, 0.52) for i in (0, 2, 4)],
                  *[cell_change(cells[i], LOW_GLOW, 1.42) for i in (1, 3, 5)], run_time=2.55)
        self.at("matching those responses")
        outlines = VGroup(*[
            cell[0].copy().set_fill(opacity=0).set_stroke((GREEN, WATER)[kind], width=5)
            for cell, kind in zip(cells, RETINA_PATTERNS)
        ])
        self.play(FadeOut(stimulus), FadeOut(light), FadeOut(source),
                  cells.animate.shift(UP * 0.38), run_time=0.65)
        outlines.shift(UP * 0.38)
        self.play(LaggedStart(*[Create(outlines[i]) for i in (0, 2, 4, 1, 3, 5)],
                              lag_ratio=0.22), run_time=1.85)
        self.at("at least 32 groups")
        self.play(FadeIn(label("At least 32 output-cell groups", 0.1, -3.39, GREEN, 37)),
                  run_time=0.56)
        self.finish()


class S11End(EndCard):
    LINE = "Calcium imaging tracks activity through sensor glow, not exact spike counts."
