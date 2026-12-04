"""Optogenetics, from a light-sensitive membrane protein to a causal test.

Color map from the reference film: blue and yellow for light, green for
electrical activity, red for warming, purple for opsins, teal for chloride,
grey for structure, and gold for questions and study labels.
"""
from bp_parts import *

PURPLE = "#B58CD9"
CELL = "#3C5367"
TISSUE = "#344352"
SCREEN = "#263445"
EDGE = "#62738A"
SOURCE_X = -3.42
MEMBRANE_Y = 0.65
THRESHOLD = 0.55
QUESTION = "What if spikes drop?"
PLOT_BOX = (1.0, 6.13, -1.54, 1.70)

def at_xy(x, y):
    return np.array([x, y, 0.0])

def rect(x, y, w, h, fill, edge=None, radius=0.16):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, fill_color=fill,
        fill_opacity=1, stroke_color=edge or fill, stroke_width=2 if edge else 0,
    ).move_to(at_xy(x, y))

def line_path(points, color, width):
    path = VMobject(stroke_color=color, stroke_width=width)
    return path.set_points_smoothly([at_xy(x, y) for x, y in points])

def neuron():
    """The soma, dendrites and axon used in every view of the same cell."""
    axon = line_path(
        [(-3.45, -1.28), (-2.74, -1.84), (-1.62, -1.95), (-0.64, -1.77), (0.04, -2.12)],
        CELL, 16,
    )
    branches = VGroup(
        line_path([(-4.75, -0.22), (-5.55, 0.28), (-6.1, 0.93)], EDGE, 10),
        line_path([(-5.25, 0.08), (-5.37, 0.90), (-5.04, 1.70)], EDGE, 8),
        line_path([(-5.43, 0.23), (-5.89, 0.18), (-6.28, 0.35)], EDGE, 7),
        line_path([(-4.8, -0.73), (-5.46, -1.04), (-6.08, -1.72)], EDGE, 10),
        line_path([(-5.44, -1.08), (-5.99, -1.13), (-6.31, -0.98)], EDGE, 7),
        line_path([(-5.45, -1.06), (-5.24, -1.97), (-5.68, -2.65)], EDGE, 8),
        line_path([(-1.06, -1.84), (-0.48, -1.43), (-0.10, -1.40)], CELL, 9),
    )
    soma = line_path(
        [(-3.42, MEMBRANE_Y), (-2.51, 0.43), (-2.06, -0.43), (-2.58, -1.37),
         (-3.58, -1.65), (-4.70, -1.30), (-5.01, -0.47), (-4.53, 0.30),
         (-3.42, MEMBRANE_Y)], GREY, 4,
    ).set_fill(CELL, 1)
    soma.close_path()
    return VGroup(branches, axon, soma), axon

def smaller_cell(x, y, scale):
    cell, _ = neuron()
    cell.scale(scale).move_to(at_xy(x, y))
    return cell

def tissue():
    field = rect(-3.10, -0.30, 6.82, 5.00, TISSUE, EDGE, radius=0.46)
    return VGroup(field, smaller_cell(-1.59, 1.00, 0.36),
                  smaller_cell(-5.13, 1.43, 0.30))

def culture_dish():
    return rect(-3.11, -0.34, 6.88, 5.36, TISSUE, EDGE, radius=0.85).set_stroke(width=5)

def optical_source():
    body = rect(SOURCE_X, 2.55, 1.00, 0.57, SCREEN, GREY)
    lens = rect(SOURCE_X, 2.25, 0.61, 0.13, GREY, radius=0.05)
    return VGroup(body, lens)

def light_cone(clock, drive, color=BLUE, wide=False, *, bottom=None):
    spread = 2.56 if wide else 1.14
    if bottom is None:
        bottom = -2.72 if wide else 0.18
    cone = Polygon(
        at_xy(SOURCE_X - 0.28, 2.20), at_xy(SOURCE_X + 0.28, 2.20),
        at_xy(SOURCE_X + spread, bottom), at_xy(SOURCE_X - spread, bottom),
        stroke_width=0, fill_color=color,
    )

    def illuminate(m):
        m.set_fill(opacity=0.31 * drive(clock.get_value()))

    illuminate(cone)
    return cone.add_updater(illuminate)


def beam_cue(t, start, end):
    return np.clip(min((t - start) / 0.16, (end - t) / 0.22), 0, 1)


def protein(kind="gate", open_amount=0):
    if kind == "pump":
        outer = rect(SOURCE_X, MEMBRANE_Y, 0.92, 0.81, PURPLE, radius=0.22)
        pore = rect(SOURCE_X, MEMBRANE_Y, 0.48, 0.58, BG, radius=0.12)
        return VGroup(outer, pore)
    left = rect(SOURCE_X - 0.22 - open_amount, MEMBRANE_Y, 0.39, 0.81, PURPLE)
    right = left.copy().move_to(at_xy(SOURCE_X + 0.22 + open_amount, MEMBRANE_Y))
    return VGroup(left, right)

def flashing_gate(clock, light):
    gate = protein().set_z_index(2)

    def respond(m):
        gap = 0.22 + 0.26 * intervals(clock.get_value(), light)
        m[0].move_to(at_xy(SOURCE_X - gap, MEMBRANE_Y))
        m[1].move_to(at_xy(SOURCE_X + gap, MEMBRANE_Y))

    respond(gate)
    return gate.add_updater(respond)

def membrane_view():
    cytoplasm = Polygon(at_xy(-6.34, -2.64), at_xy(-0.50, -2.64),
                         at_xy(-0.50, MEMBRANE_Y), at_xy(-6.34, MEMBRANE_Y),
                         stroke_width=0, fill_color=CELL, fill_opacity=1)
    membrane = VGroup(
        rect(-5.12, MEMBRANE_Y, 2.43, 0.51, EDGE, radius=0.12),
        rect(-1.72, MEMBRANE_Y, 2.43, 0.51, EDGE, radius=0.12),
    )
    return VGroup(cytoplasm, membrane)

def gene_tile():
    return boxed_label("Gene", color=TEXT, size=30, fill_opacity=0.13).move_to(at_xy(-3.56, -0.23))

def ions(clock, start, negative=False):
    """Qualitative ion flow. Charge signs are geometric icons inside badges."""
    badges = VGroup()
    for i in range(6):
        color = TEAL if negative else TEXT
        disk = Circle(radius=0.205, fill_color=SCREEN, fill_opacity=1,
                      stroke_color=color, stroke_width=2.5)
        sign = VGroup(Line(LEFT * 0.088, RIGHT * 0.088, stroke_width=4, color=color))
        if not negative:
            sign.add(Line(DOWN * 0.088, UP * 0.088, stroke_width=4, color=color))
        badge = VGroup(disk, sign)

        def drift(m, index=i):
            age = clock.get_value() - start - index * 0.61
            phase = np.clip(age / 3.66, 0, 1)
            x = SOURCE_X + 1.05 * np.sin(index * 2.4) * (1 - phase) ** 6
            m.move_to(at_xy(x, 1.89 - 4.04 * phase))
            m.set_opacity(min(1, 13 * phase, 10 * (1 - phase)))

        drift(badge)
        badges.add(badge.add_updater(drift))
    return badges

def spike(t):
    """Normalized, schematic action potential: fast rise, fall and small undershoot."""
    age = np.maximum(t, 0)
    activation = (age / 0.103) ** 2 * np.exp(2 * (1 - age / 0.103))
    recovery = 0.13 * np.exp(-((age - 0.44) / 0.15) ** 2)
    return np.where(t >= 0, activation - recovery, 0)

def ramp(t, start, tau=0.48):
    return 1 - np.exp(-np.maximum(t - start, 0) / tau)

def intervals(t, spans):
    return sum(
        (np.asarray((t >= start) & (t < end), dtype=float) for start, end in spans), np.zeros_like(t, dtype=float)
    ).clip(0, 1)

def screen():
    return rect(3.58, 0.04, 5.88, 5.40, SCREEN, radius=0.28)

def axon_pulse(clock, axon, starts):
    glow = VGroup(Dot(radius=0.21, color=GREEN, fill_opacity=0.23),
                  Dot(radius=0.105, color=GREEN))

    def propagate(m):
        phase = clock.get_value() - max((t for t in starts if t <= clock.get_value()), default=-10)
        amount = np.clip(phase / 0.9, 0, 1)
        m.move_to(axon.point_from_proportion(amount))
        m[0].set_opacity(0.28 * np.sin(PI * amount))
        m[1].set_opacity(np.sin(PI * amount))

    propagate(glow)
    return glow.add_updater(propagate)

def mouse():
    tail = line_path([(-3.50, -1.54), (-4.39, -2.33), (-5.47, -2.05), (-6.34, -1.83)], GREY, 7)
    body = Ellipse(width=4.30, height=3.30, stroke_color=GREY, stroke_width=3,
                   fill_color=CELL, fill_opacity=1).rotate(0.14).move_to(at_xy(-3.92, -0.64))
    ear = Circle(radius=0.59, color=GREY, stroke_width=3, fill_color=CELL,
                 fill_opacity=1).move_to(at_xy(-2.82, 1.16))
    head = line_path([(-3.44, -0.66), (-3.35, 0.33), (-2.82, 0.88), (-2.05, 0.85),
                      (-1.58, 0.41), (-0.76, 0.06), (-1.19, -0.46), (-2.09, -0.77),
                      (-3.44, -0.66)], GREY, 3).set_fill(CELL, 1)
    head.close_path()
    foot = line_path([(-3.48, -1.93), (-2.99, -2.26), (-2.37, -2.26)], GREY, 7)
    eye = Dot(at_xy(-1.71, 0.31), radius=0.08, color=TEXT)
    brain = Ellipse(width=1.13, height=0.58, stroke_color=PURPLE, stroke_width=2,
                    fill_color=PURPLE, fill_opacity=0.47).move_to(at_xy(-2.56, 0.36))
    return VGroup(tail, body, ear, head, foot, eye, brain)


def heading(label, x=0.92, y=3.22, color=TEXT, max_w=4.82):
    text = fit_text(label, max_w=max_w, size=35, min_size=28,
                    color=color, weight=BOLD, max_lines=2)
    return text.move_to(at_xy(x, y), aligned_edge=LEFT)


def scope():
    return scope_tag("Schematic", size=28, color=TEXT)


def clock_at(start=0):
    clock = ValueTracker(start)
    clock.add_updater(lambda m, dt: m.increment_value(dt))
    return clock


def voltage(t, spikes=(), level=None):
    """Normalized model signal on a unitless schematic plot."""
    baseline = 0.24 if level is None else level(t)
    noise = 0.010 * np.sin(5.2 * t) + 0.006 * np.sin(9.1 * t + 1.6)
    amplitude = np.minimum(0.59, 0.94 - baseline)
    return baseline + noise + amplitude * sum((spike(t - onset) for onset in spikes), np.zeros_like(t))


def recording_axes(bounds=PLOT_BOX, time_range=(0, 1)):
    plot = Plot(box=bounds, xr=time_range, yr=(0, 1), color=EDGE, stroke=2)
    plot.axes.remove(plot.axes[1])
    for t in np.linspace(*time_range, 9):
        plot.ticks.add(Line(plot.pt(t, 0), plot.pt(t, 0.045), color=EDGE, stroke_width=2))
    return plot


def recording(clock, signal, *, bounds=PLOT_BOX, light=(), color=BLUE,
              threshold=False, origin=0, time_range):
    """Reveal voltage and light history on aligned, fixed time axes."""
    plot = recording_axes(bounds, time_range)
    group = VGroup(plot)
    if threshold:
        group.add(plot.hline(THRESHOLD, color=GREY))

    first, last = time_range
    curve = plot.curve(signal, color=GREEN, width=5, n=int((last - first) * 60) + 1)
    trace = curve.copy()

    def reveal_trace(m):
        fraction = np.clip((clock.get_value() - origin - first) / (last - first), 0, 1)
        m.pointwise_become_partial(curve, 0, fraction)

    reveal_trace(trace)
    group.add(trace.add_updater(reveal_trace))
    if light:
        track_y = plot.y0 - 0.40
        group.add(Line(at_xy(plot.x0, track_y), at_xy(plot.x1, track_y), color=EDGE, stroke_width=2))
        for start, end in light:
            start, end = max(first, start), min(last, end)
            if end <= start:
                continue
            mark = Line(LEFT, RIGHT, color=color, stroke_width=9)
            x = plot.pt(start, 0)[0]

            def reveal_light(m, start=start, end=end, x=x):
                now = np.clip(clock.get_value() - origin, start, end)
                right = max(x + 0.001, plot.pt(now, 0)[0])
                m.put_start_and_end_on(at_xy(x, track_y), at_xy(right, track_y))
                m.set_stroke(opacity=min(1, (now - start) * 20))

            reveal_light(mark)
            group.add(mark.add_updater(reveal_light))
    return group


def blank_recording():
    return VGroup(screen(), recording_axes())


def predict_card():
    lines = QUESTION.replace(" spikes", "\nspikes")
    return question_card(lines, y=0.39, size=48, color=TEXT, left=1.62, max_w=4.43)


def lit_tissue():
    cell, _ = neuron()
    source = optical_source()
    source[1].set_fill(YELLOW)
    return VGroup(tissue(), cell, source)


def trial_name(with_opsin):
    label = "With the opsin" if with_opsin else "Without the opsin"
    return heading(label, x=-6.20)


def guideline_signal(light_start):
    spikes = tuple(np.arange(-7.7, light_start - 0.22, 1.18))
    return spikes + tuple(light_start + delta for delta in (0.55, 3.7, 7.4, 11.5, 15.5))


class OptogeneticsScene(SpokenScene):
    def start(self, time=0):
        clock = clock_at(time)
        self.add(clock, scope())
        return clock

    def recording(self, clock, signal, *, history=3.5, origin=0, until=None, **kwargs):
        end = self.narration_s if until is None else until
        return recording(clock, signal, origin=origin, time_range=(-history, end - origin), **kwargs)


class S01Hook(OptogeneticsScene, TitleCard):
    TITLE = "What Can a Flash Make a Neuron Do?"
    LESSON = "Optogenetics"

    def construct(self):
        clock = self.start()
        flash = self.t_of("the flash above") - 0.12
        light = ((flash, flash + 0.58),)
        spikes = (flash + 0.15,)
        cell, axon = neuron()
        self.add(cell, light_cone(clock, lambda t: intervals(t, light)),
                 optical_source(), screen(), self.recording(clock, lambda t: voltage(t, spikes), history=1.5),
                 axon_pulse(clock, axon, spikes))
        self.at("watch the flash", lead=0)
        title = caption(self.TITLE, size=42, y=-3.23)
        method = heading(self.LESSON, x=-6.18, color=GOLD)
        self.play(FadeIn(title), FadeIn(method), run_time=0.24)
        self.at("and the electrical", lead=0.45)
        self.play(FadeOut(title), FadeOut(method), run_time=0.24)
        self.at("electrical recording")
        read = heading("Electrical recording")
        self.play(FadeIn(read), run_time=0.40)
        self.at("sharp peak is")
        self.play(swap(read, heading("Spike", color=GREEN)), run_time=0.54)
        self.finish()


class S02ChooseCells(OptogeneticsScene):
    def construct(self):
        clock = self.start()
        cell, _ = neuron()
        trace = self.recording(clock, voltage, history=1.5)
        self.add(cell, optical_source(), screen(), trace)
        self.at("its target", lead=0.50)
        other = smaller_cell(-1.26, 1.24, 0.35)
        self.play(FadeIn(other, shift=LEFT * 0.22), run_time=0.65)
        self.at("from a gene", lead=0.26)
        gene = gene_tile()
        self.play(FadeIn(gene, shift=RIGHT * 0.48), run_time=0.58)
        self.at("give selected neurons")
        selected = heading("Selected neuron", x=-6.20)
        self.play(FadeIn(selected), run_time=0.44)
        self.at("a light sensitive protein", lead=0.14)
        gate = protein().move_to(at_xy(SOURCE_X, -0.99))
        self.play(GrowFromCenter(gate), run_time=0.92)
        self.at("called an opsin")
        label = heading("Opsin", color=PURPLE)
        self.play(FadeIn(label), run_time=0.38)
        self.at("those neurons make")
        self.play(FadeOut(gene), run_time=0.29)
        self.play(gate.animate.move_to(at_xy(SOURCE_X, MEMBRANE_Y)), run_time=1.16)
        self.at("which sits in", lead=0.43)
        patch = membrane_view().set_z_index(-1)
        self.play(FadeOut(cell), FadeOut(other), FadeOut(selected), FadeIn(patch), run_time=1.05)
        self.at("the cell's thin boundary")
        self.play(swap(label, heading("Cell membrane")), run_time=0.52)
        self.finish()


class S03OpenChannel(OptogeneticsScene):
    def construct(self):
        clock = self.start()
        on = self.t_of("under blue light") - 0.30
        off = self.t_of("when it opens")
        influx = self.t_of("particles with a") - 0.40
        level = lambda t: 0.24 + 0.27 * ramp(t, influx + 1.12, 3.0)
        gate = protein()
        old = heading("Cell membrane")
        self.add(membrane_view(), optical_source(), gate, screen(),
                 self.recording(clock, lambda t: voltage(t, level=level), history=1.5), old)
        self.at("channel rhodopsin 2", lead=0.34)
        name = heading("Channelrhodopsin-2", color=PURPLE)
        self.play(swap(old, name), run_time=0.57)
        self.at("that opens under", lead=0)
        cone = light_cone(clock, lambda t: beam_cue(t, on, off))
        self.add(cone.set_z_index(1))
        gate.set_z_index(2)
        self.play(Transform(gate, protein(open_amount=0.26).set_z_index(2)), run_time=1.00)
        self.at("when it opens")
        self.add(ions(clock, influx).set_z_index(3))
        self.at("charged particles are")
        charge = heading("Positive ions")
        self.play(swap(name, charge), run_time=0.50)
        self.at("inside less negative")
        rising = heading("Voltage rises", color=GREEN)
        self.play(swap(charge, rising), run_time=0.54)
        self.at("closer to firing")
        self.finish()


class S04Fire(OptogeneticsScene):
    def construct(self):
        clock = self.start()
        first = self.t_of("a spike shoots") - 0.14
        repeat = self.t_of("flash after flash") - 0.11
        flashes = tuple(repeat + delta for delta in (0, 1.9, 3.8, 5.7))
        light = ((-10, first + 0.26),) + tuple((t, t + 0.38) for t in flashes)
        spikes = (first,) + tuple(t + 0.15 for t in flashes)
        level = lambda t: 0.24 + (0.265 + 0.065 * ramp(t, 0.08, 1.25)) * (1 - ramp(t, first + 0.12, 0.18))
        cell, axon = neuron()
        gate = flashing_gate(clock, light)
        patch = membrane_view()
        cone = light_cone(clock, lambda t: intervals(t, light)).set_z_index(1)
        self.add(patch, cone, optical_source(), gate, screen(),
                 self.recording(clock, lambda t: voltage(t, spikes, level), light=light, threshold=True))
        self.at("voltage reaches")
        threshold = heading("Firing threshold", y=2.22)
        self.play(FadeIn(threshold), run_time=0.46)
        self.at("needed to fire", lead=0.56)
        self.play(FadeOut(patch), FadeIn(cell), run_time=1.01)
        self.add(axon_pulse(clock, axon, spikes).set_z_index(3))
        self.at("flash after flash")
        name = heading("Light and spikes")
        self.play(FadeIn(name), run_time=0.40)
        self.at("the recording tells")
        self.finish()


class S05Silence(OptogeneticsScene):
    def construct(self):
        clock = self.start()
        light_on = self.t_of("yellow light") - 0.22
        beam_off = self.t_of("that negative charge")
        light = ((light_on, 26),)
        spikes = tuple(np.arange(-7.0, light_on - 0.27, 1.36))
        influx = self.t_of("move negative") - 0.39
        level = lambda t: 0.24 - 0.11 * ramp(t, influx + 1.12, 0.89)
        cell, axon = neuron()
        gate = protein().set_z_index(2)
        patch = membrane_view()
        pulses = axon_pulse(clock, axon, spikes)
        self.add(cell, optical_source(), gate, screen(),
                 self.recording(clock, lambda t: voltage(t, spikes, level), light=light, color=YELLOW,
                                history=6, threshold=True),
                 heading("Firing threshold", y=2.22), pulses)
        self.at("a different opsin")
        self.play(FadeOut(cell), FadeOut(pulses), FadeIn(patch),
                  Transform(gate, protein("pump").set_z_index(2)), run_time=1.20)
        self.at("halorhodopsin is", lead=0.36)
        name = heading("Halorhodopsin", color=PURPLE)
        self.play(FadeIn(name), run_time=0.48)
        self.at("uses yellow light")
        self.add(light_cone(clock, lambda t: beam_cue(t, light_on, beam_off), YELLOW).set_z_index(1))
        self.add(ions(clock, influx, negative=True).set_z_index(3))
        self.at("negative chloride ions")
        charge = heading("Chloride ions", color=TEAL)
        self.play(swap(name, charge), run_time=0.60)
        self.at("voltage below firing")
        quiet = heading("Below threshold", color=GREEN)
        self.play(swap(charge, quiet), run_time=0.62)
        self.at("stop spikes while")
        self.finish()


class S06GuidingIdea(OptogeneticsScene):
    def construct(self):
        clock = self.start()
        on = self.t_of("the beam reaches") - 0.14
        beam_off = self.t_of("spikes on your recording")
        light = ((on, 40),)
        spikes = guideline_signal(on)
        cell, axon = neuron()
        field = tissue().set_z_index(-1)
        gene = gene_tile()
        source = optical_source()
        self.add(cell, source, screen(),
                 self.recording(clock, lambda t: voltage(t, spikes), light=light, color=YELLOW),
                 axon_pulse(clock, axon, spikes))
        self.at("the gene choosing")
        self.play(FadeIn(gene, shift=RIGHT * 0.3), run_time=0.72)
        self.at("light choosing the moment")
        gate = protein("pump")
        self.play(FadeOut(gene), FadeIn(gate, shift=UP * 0.38), run_time=0.86)
        self.at("test what their activity")
        rule = caption("Choose the cells and the moment", size=35)
        self.play(FadeIn(rule), run_time=0.55)
        self.at("but the beam", lead=0.38)
        self.play(FadeIn(field, scale=0.94), FadeOut(rule), run_time=0.68)
        self.add(light_cone(clock, lambda t: beam_cue(t, on, beam_off), YELLOW, wide=True))
        source[1].set_fill(YELLOW)
        self.bring_to_front(gate)
        self.at("spikes on your recording")
        self.play(FadeIn(trial_name(with_opsin=True)), run_time=0.48)
        self.finish()


class S07Predict(OptogeneticsScene):
    def construct(self):
        start = 15.35
        clock = self.start(start)
        light_start = 7.26
        stage = lit_tissue()
        old = trial_name(with_opsin=True)
        new = trial_name(with_opsin=False)
        gate = protein("pump")
        trace = self.recording(clock, lambda t: voltage(t, guideline_signal(light_start)),
                               light=((light_start, 40),), color=YELLOW, until=start)
        self.add(stage, gate, screen(), trace, old)
        self.at("keep the light the same")
        self.play(FadeOut(trace), run_time=0.72)
        self.add(recording_axes())
        self.at("tissue without the opsin")
        self.play(FadeOut(gate), swap(old, new), run_time=0.76)
        self.at("what would fewer spikes")
        self.play(FadeIn(predict_card()), run_time=0.44)
        self.finish()


class S08Think(Scene):
    def construct(self):
        self.camera.background_color = BG
        clock = clock_at(24.35)
        self.add(clock, scope(), lit_tissue(), trial_name(with_opsin=False),
                 blank_recording(), predict_card())
        self.wait(4.5)


class S09MatchedControl(OptogeneticsScene):
    def construct(self):
        clock = self.start()
        on = -3.55
        light = ((on, 35),)
        before = (-8.0, -6.95, -5.9, -4.85, -3.80)
        control_spikes = before + (-1.9, 1.7, 5.15, 8.55, 12.3, 16.15)
        opsin_spikes = before + (-1.15, 4.5, 10.7, 16.6)
        control = lambda t: voltage(t, control_spikes)
        opsin = lambda t: voltage(t, opsin_spikes)
        stage = lit_tissue()
        case = trial_name(with_opsin=False)
        panel, axes = blank_recording()
        question = predict_card()
        self.add(stage, case, panel, axes, question)
        self.at("fewer spikes without")
        self.play(FadeOut(question), run_time=0.30)
        self.remove(axes)
        trace = self.recording(clock, control, light=light, color=YELLOW, history=6)
        self.add(trace)
        self.at("light alone can")
        result = heading("Light can change firing")
        self.play(FadeIn(result), run_time=0.45)
        self.at("continuous light")
        evidence = heading("Owen, Liu & Kreitzer", color=GOLD)
        self.play(swap(result, evidence), run_time=0.55)
        self.at("light can warm tissue")
        halo = Ellipse(width=4.65, height=3.0, stroke_width=0,
                       fill_color=RED, fill_opacity=0.24).move_to(at_xy(-3.42, -0.95))
        self.play(FadeIn(halo), FadeOut(evidence), run_time=0.72)
        self.at("compare recordings", lead=0.13)
        self.play(FadeOut(trace), FadeOut(case), FadeOut(halo), run_time=0.30)
        origin = clock.get_value() - 1.7
        top = self.recording(clock, control, bounds=(1.0, 6.13, 0.70, 1.82),
                             light=light, color=YELLOW, origin=origin, history=7.3)
        bottom = self.recording(clock, opsin, bounds=(1.0, 6.13, -1.82, -0.70),
                                light=light, color=YELLOW, origin=origin, history=7.3)
        self.add(top, bottom)
        self.play(FadeIn(heading("Without opsin", y=2.20)),
                  FadeIn(heading("With opsin", y=-0.32)),
                  FadeIn(heading("Matched light", color=YELLOW)), run_time=0.49)
        self.finish()


class S10CheckFiring(OptogeneticsScene):
    def construct(self):
        clock = self.start()
        on = self.t_of("while the light") - 0.08
        switch = self.t_of("keep recording") - 0.10
        off = self.t_of("ending silencing") + 0.34
        blue = ((on, switch),)
        yellow = ((-4.25, off - switch),)
        high = lambda t: 0.24 + 0.49 * ramp(t, on, 1.93)
        low = lambda t: 0.24 - 0.11 * (ramp(t, -4.25, 0.55) - ramp(t, off - switch, 0.31))
        cell, axon = neuron()
        gate = protein().set_z_index(2)
        spikes = tuple(on + d for d in (0.20, 1.14, 2.18))
        excited = self.recording(clock, lambda t: voltage(t, spikes, high), light=blue, until=switch)
        cone = light_cone(clock, lambda t: intervals(t, blue)).set_z_index(1)
        pulse_train = axon_pulse(clock, axon, spikes)
        self.add(cell, optical_source(), screen(), gate, cone, excited, pulse_train)
        self.at("check how the selected")
        name = heading("Check the recording")
        self.play(FadeIn(name), run_time=0.44)
        self.at("while the light")
        excitation = heading("Sustained excitation", color=BLUE)
        self.play(swap(name, excitation),
                  Transform(gate, protein(open_amount=0.26).set_z_index(2)), run_time=0.74)
        self.at("voltage too high")
        high_label = heading("Voltage stays high", color=GREEN)
        self.play(swap(excitation, high_label), run_time=0.52)
        self.at("keep recording", lead=0.42)
        self.play(FadeOut(excited), FadeOut(high_label), run_time=0.33)
        self.remove(cone, pulse_train)
        self.play(Transform(gate, protein("pump").set_z_index(2)), run_time=0.51)
        rebound = tuple(off + d for d in (0.15, 0.80, 1.45, 2.27))
        spike_times = (-6.65, -5.55, -4.52) + tuple(t - switch for t in rebound)
        self.add(light_cone(clock, lambda t: intervals(t - switch, yellow), YELLOW).set_z_index(1),
                 self.recording(clock, lambda t: voltage(t, spike_times, low), light=yellow,
                                color=YELLOW, origin=switch, history=6.8),
                 axon_pulse(clock, axon, rebound))
        silencing = heading("Silencing trial", color=YELLOW)
        self.play(FadeIn(silencing), run_time=0.42)
        self.at("rebound firing")
        self.play(swap(silencing, heading("Rebound firing", color=GREEN)), run_time=0.52)
        self.finish()


class S11FollowFlashes(OptogeneticsScene):
    def construct(self):
        clock = self.start()
        result = self.t_of("the cells fired")
        flashes = tuple(result + d for d in (0.0, 1.10, 2.25, 3.38))
        light = tuple((t, t + 0.28) for t in flashes)
        spikes = tuple(t + 0.11 for t in flashes)
        cell, axon = neuron()
        dish = culture_dish().set_z_index(-2)
        self.add(cell, optical_source(), screen(),
                 self.recording(clock, lambda t: voltage(t, spikes), light=light, history=1.5))
        self.at("edward boyden")
        date = heading("Boyden et al. · 2005", color=GOLD)
        self.play(FadeIn(date), run_time=0.59)
        self.at("brain cells grown", lead=0.56)
        self.play(FadeIn(dish, scale=0.52), run_time=1.60)
        self.at("in culture")
        culture = heading("Culture dish")
        self.play(swap(date, culture), run_time=0.44)
        self.at("hippocampal neurons")
        label = heading("Hippocampal neurons")
        self.play(swap(culture, label), run_time=0.57)
        self.at("the gene for")
        gene = gene_tile()
        self.play(FadeIn(gene, shift=RIGHT * 0.30), run_time=0.53)
        self.at("channel rhodopsin 2")
        gate = protein().set_z_index(2)
        self.play(FadeOut(gene), FadeIn(gate, shift=UP * 0.36), run_time=0.63)
        self.at("2 the cells", lead=0.05)
        self.remove(gate)
        self.add(flashing_gate(clock, light),
                 light_cone(clock, lambda t: intervals(t, light)).set_z_index(1),
                 axon_pulse(clock, axon, spikes))
        self.at("fired in step")
        self.play(swap(label, heading("Light and spikes")), run_time=0.49)
        self.finish()


def mouse_brain():
    return at_xy(-2.56, 0.36)


def mouse_neuron():
    cell, _ = neuron()
    return cell.scale(0.14).move_to(mouse_brain())


def fibre_path():
    return line_path([(-5.42, 2.49), (-4.03, 2.47), (-2.56, 1.85), (-2.56, 0.58)], GREY, 8)


def optical_fibre(clock, flashes):
    wire = fibre_path()
    point = Dot(wire.get_start(), radius=0.12, color=BLUE)
    halo = Ellipse(width=0.97, height=0.51, stroke_width=0, fill_color=BLUE).move_to(mouse_brain())

    def carry_light(m):
        t = clock.get_value()
        age = t - max((s for s in flashes if s <= t), default=-10)
        progress = np.clip(age / 0.47, 0, 1)
        point.move_to(wire.point_from_proportion(progress))
        point.set_opacity(np.sin(PI * progress))
        strength = max(0, 1 - abs(age - 0.50) / 0.24)
        halo.set_fill(opacity=0.59 * strength)

    fibre = VGroup(wire, point, halo)
    carry_light(fibre)
    return fibre.add_updater(carry_light)


def sleep_states():
    sleep = boxed_label("Sleep", color=TEXT, size=34, box=(2.34, 0.70)).move_to(at_xy(3.57, 1.38))
    wake = boxed_label("Waking", color=GOLD, size=34, box=(2.34, 0.70)).move_to(at_xy(3.57, -1.48))
    start = sleep.get_bottom() + DOWN * 0.17
    stop = wake.get_top() + UP * 0.17
    arrow = Arrow(start, stop, buff=0, color=GOLD, stroke_width=3.5, tip_length=0.13)
    return sleep, wake, arrow


def waking_arrows(clock, arrow, onset):
    heads = VGroup()
    for delay in (0, 0.25, 0.50):
        head = Triangle(stroke_width=0, fill_color=GOLD, fill_opacity=1)
        head.scale(0.18).rotate(PI)

        def move(m, delay=delay):
            fraction = np.clip((clock.get_value() - onset - delay) / 1.15, 0, 1)
            m.move_to(arrow.point_from_proportion(fraction))
            m.set_fill(opacity=np.clip(10 * min(fraction, 1 - fraction), 0, 1))

        move(head)
        heads.add(head.add_updater(move))
    return heads


class S12Wake(OptogeneticsScene):
    def construct(self):
        clock = self.start()
        animal = mouse()
        animal[5].set_opacity(0)
        lid = Line(at_xy(-1.82, 0.31), at_xy(-1.60, 0.31), color=TEXT, stroke_width=3.2)
        active = mouse_neuron()
        cultured, _ = neuron()
        dish = culture_dish().set_z_index(-2)
        source = optical_source()
        cell = VGroup(cultured, protein())
        self.add(dish, source, cell)
        self.at("certain neurons wake")
        self.play(FadeOut(dish), FadeOut(source), FadeIn(animal), FadeIn(lid),
                  Transform(cell, VGroup(active, VectorizedPoint(mouse_brain()))), run_time=1.64)
        self.at("and colleagues gave")
        study = heading("Adamantidis et al. · 2007", color=GOLD)
        self.play(FadeIn(study), FadeIn(screen()), run_time=0.56)
        detail, _ = neuron()
        detail.scale(0.72).move_to(at_xy(3.48, -0.34))
        self.at("mouse hypocretin neurons", lead=0.48)
        self.play(TransformFromCopy(active, detail), run_time=1.17)
        self.at("neurons the channel")
        neuron_label = heading("Hypocretin neurons", x=1.04, y=2.16)
        tile = gene_tile().move_to(at_xy(3.48, -0.42))
        self.play(FadeIn(neuron_label), FadeIn(tile, shift=RIGHT * 0.32), run_time=0.49)
        self.at("2 gene")
        gate = protein().scale(0.72)
        gate.move_to(detail[2].get_top() + DOWN * 0.005)
        self.play(FadeOut(tile), FadeIn(gate, shift=UP * 0.40), run_time=0.72)
        self.at("light through a fiber", lead=0.20)
        flash = self.t_of("through a fiber") - 0.06
        flashes = (flash, flash + 0.74, flash + 1.48)
        self.add(optical_fibre(clock, flashes))
        self.play(FadeOut(detail), FadeOut(gate), FadeOut(neuron_label), run_time=0.38)
        sleep, wake, arrow = sleep_states()
        self.play(FadeIn(sleep), FadeIn(wake), run_time=0.52)
        self.at("activated the cells")
        self.play(GrowArrow(arrow), run_time=0.44)
        self.at("making waking more")
        onset = clock.get_value()
        self.add(waking_arrows(clock, arrow, onset))
        self.play(FadeOut(lid), animal[5].animate.set_opacity(1),
                  wake.box.animate.set_fill(GOLD, opacity=0.34), run_time=0.65)
        self.finish()


def alga():
    body = Ellipse(width=3.15, height=2.66, fill_color="#355747", fill_opacity=1,
                   stroke_color=GREEN, stroke_width=4).move_to(at_xy(SOURCE_X, MEMBRANE_Y - 1.20))
    inner = Ellipse(width=2.31, height=1.67, fill_color=GREEN, fill_opacity=0.13,
                    stroke_width=0).move_to(body.get_center() + DOWN * 0.19)
    return VGroup(body, inner)


def flagella(clock, body, start, end):
    def tails():
        out = VGroup()
        phase = (np.clip(clock.get_value(), start, end) - start) * 7.3
        for side in (-1, 1):
            root = body[0].get_top() + RIGHT * side * 0.41 + DOWN * 0.14
            s = np.linspace(0, 1, 28)
            x = side * (0.72 * s + 0.29 * s * np.sin(7.7 * s - phase))
            y = 1.08 * s + 0.17 * s * np.cos(8.0 * s - phase)
            out.add(VMobject(stroke_color=GREEN, stroke_width=4).set_points_smoothly(
                [root + at_xy(px, py) for px, py in zip(x, y)]
            ))
        return out

    return always_redraw(tails)


class S12bNobel(OptogeneticsScene):
    def construct(self):
        clock = self.start()
        animal = mouse()
        active = mouse_neuron()
        fibre = fibre_path()
        gate = protein().scale(0.21).move_to(mouse_brain() + UP * 0.09)
        cell = alga().shift(DOWN * 0.91)
        self.add(animal, active, fibre, gate)
        self.at("came from")
        source = optical_source()
        self.play(FadeOut(animal), FadeOut(active), FadeOut(fibre), FadeIn(source),
                  Transform(gate, protein().shift(DOWN * 0.91)), FadeIn(cell, scale=0.65),
                  run_time=1.20)
        swim_end = self.t_of("its discovery and use") - 0.10
        swim_start = self.t_of("swims toward light") - 0.28
        self.add(flagella(clock, cell, swim_start, swim_end))
        self.at("a single", lead=0.56)
        gate.set_z_index(2)
        label = heading("Chlamydomonas", x=-6.26, color=GREEN)
        self.play(FadeIn(label), run_time=0.45)
        self.at("green alga", lead=0.04)
        self.play(FadeIn(heading("Single-celled green alga", x=-6.26, y=-3.26, max_w=5.64)),
                  run_time=0.48)
        self.at("swims toward light", lead=0.28)
        self.add(light_cone(clock, lambda t: beam_cue(t, swim_start, swim_end), bottom=-0.38).set_z_index(1))
        self.play(Transform(gate, protein(open_amount=0.26).shift(DOWN * 0.91).set_z_index(2)),
                  run_time=0.45)
        organism = VGroup(cell, gate)
        self.play(organism.animate.shift(UP * 0.83), run_time=2.00, rate_func=smooth)
        self.at("its discovery and use", lead=0.10)
        restored, _ = neuron()
        restored_gate = protein(open_amount=0.26)
        pair = VGroup(restored, restored_gate).scale(0.76).move_to(at_xy(3.17, -0.33))
        self.play(FadeIn(pair, shift=UP * 0.36), run_time=1.20)
        self.at("2026 nobel prize", lead=0.17)
        prize = T("2026 Nobel Prize", size=50, color=GOLD, font=TITLE_FONT).move_to(at_xy(3.11, 2.54))
        field = T("Physiology or Medicine", size=30).next_to(prize, DOWN, buff=0.18)
        self.play(FadeIn(prize), run_time=0.63)
        self.at("in physiology or medicine")
        self.play(FadeIn(field), run_time=0.51)
        self.at("peter hedgeman", lead=0.15)
        names = VGroup(*[T(name, size=30) for name in
                         ("Peter Hegemann", "Georg Nagel", "Karl Deisseroth")])
        names.arrange(DOWN, buff=0.12).move_to(at_xy(3.21, -2.52))
        self.play(FadeIn(names[0]), run_time=0.40)
        self.at("jorg nagel", lead=0.16)
        self.play(FadeIn(names[1]), run_time=0.39)
        self.at("karl dieseroth", lead=0.16)
        self.play(FadeIn(names[2]), run_time=0.39)
        self.finish()


class S13End(EndCard):
    LINE = "Light controls chosen cells to test what their activity causes."
